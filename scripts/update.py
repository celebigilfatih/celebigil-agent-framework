"""User-level CAF release client with a managed Windows helper."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import plistlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

if os.name == "nt":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import caf_windows
    sys.path.pop(0)
else:
    import fcntl

REPO = "celebigilfatih/celebigil-agent-framework"
REPO_ID = 1495872355
WORKFLOW = ".github/workflows/validate.yml"
JOBS = {f"validate ({os_name}-latest, {py})"
        for os_name in ("ubuntu", "macos", "windows") for py in ("3.11", "3.14")}
CLIENT = ".codex/caf/update.py"
LABEL = "com.celebigil.caf.update"
INTERVAL = 6 * 3600


class Stop(Exception):
    """A short, non-sensitive status safe for the local history."""


def require(condition, message):
    if not condition:
        raise Stop(message)


def version(text):
    require(isinstance(text, str) and re.fullmatch(r"(?:0|[1-9][0-9]{0,8})(?:\.(?:0|[1-9][0-9]{0,8})){2}", text),
            "Geçersiz kararlı sürüm")
    return tuple(map(int, text.split(".")))


def local(home, rel):
    require(not Path(rel).anchor and ":" not in rel, "Geçersiz dosya yolu")
    path = home
    for part in Path(rel).parts:
        require(part not in ("/", ".."), "Geçersiz dosya yolu")
        path /= part
        linked = caf_windows.linked(path) if os.name == "nt" else path.is_symlink()
        require(not linked, "Bağlantılı dosya korunuyor")
    return path


def installed(home):
    manifest = local(home, ".codex/caf/manifest.json")
    require(manifest.is_file(), "Kişisel CAF kurulumu bulunamadı")
    state = json.loads(manifest.read_bytes())
    require(state["scope"] == "user" and CLIENT in state["files"], "Önce CAF 1.3.0 kurulmalı")
    version(state["version"])
    for rel, sha in state["files"].items():
        require(rel.startswith((".codex/caf/", ".codex/agents/", ".agents/skills/")), "Geçersiz manifest")
        p = local(home, rel)
        require(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == sha,
                "Yerel CAF dosyası değişmiş. Kurulum önizlemesini inceleyin.")
    return state["version"]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise Stop("GitHub yönlendirmesi reddedildi")


def api(path):
    request = urllib.request.Request(f"https://api.github.com/repos/{REPO}/{path}",
                                     headers={"Accept": "application/vnd.github+json", "User-Agent": "CAF-Updater"})
    try:
        with urllib.request.build_opener(NoRedirect).open(request, timeout=20) as resp:
            return json.loads(resp.read(2_000_000))
    except urllib.error.HTTPError as exc:
        raise Stop(f"GitHub HTTP {exc.code}. Sonraki kontrolde yeniden denenecek.") from None
    except (OSError, TimeoutError):
        raise Stop("GitHub erişilemiyor. Sonraki kontrolde yeniden denenecek.") from None


def candidate(current):
    release = api("releases/latest")
    tag = stable_tag(release)
    new, old = version(tag[1:]), version(current)
    require(new[0] <= old[0], f"{tag} için açık ana sürüm onayı ve elle kurulum gerekiyor")
    if new <= old:
        return None
    return tag, verify_release(release, tag)


def stable_tag(release):
    tag = release["tag_name"]
    require(release["draft"] is False and release["prerelease"] is False and
            release["published_at"] and tag.startswith("v"), "Yayın kararlı değil")
    version(tag[1:])
    return tag


def verify_release(release, tag):
    ref = api("git/ref/tags/" + tag)
    sha = ref["object"]["sha"]
    require(ref["ref"] == "refs/tags/" + tag and ref["object"]["type"] == "commit" and
            re.fullmatch("[0-9a-f]{40}", sha) and
            [line for line in release["body"].splitlines() if line.startswith("CAF-Commit:")] ==
            ["CAF-Commit: " + sha], "Yayın ve etiket eşleşmiyor")
    runs = api(f"actions/workflows/validate.yml/runs?event=push&branch=main&head_sha={sha}&per_page=1")
    require(runs["workflow_runs"], "Bu commit için CI kanıtı yok")
    run = runs["workflow_runs"][0]
    require(run["head_repository"]["id"] == REPO_ID and run["head_sha"] == sha and
            run["event"] == "push" and run["head_branch"] == "main" and run["path"] == WORKFLOW and
            run["status"] == "completed" and run["conclusion"] == "success",
            "main doğrulaması eksik veya başarısız")
    jobs = api(f"actions/runs/{int(run['id'])}/jobs?filter=latest&per_page=100")["jobs"]
    require({j["name"] for j in jobs if j["head_sha"] == sha and j["conclusion"] == "success"} >= JOBS,
            "Windows, macOS ve Linux test matrisi eksik")
    return sha


def verify_source(root):
    current = (root / "VERSION").read_text().strip()
    version(current)
    tag = "v" + current
    release = api("releases/tags/" + tag)
    require(stable_tag(release) == tag, "Sürüm etiketi uyuşmuyor")
    sha = verify_release(release, tag)
    head = run(["git", "rev-parse", "HEAD"], cwd=root, error="Git commit okunamadı")
    require(head.stdout.strip() == sha.encode(), "Kaynak ve yayın farklı")
    status = run(["git", "status", "--porcelain", "--untracked-files=no"], cwd=root,
                 error="Kaynak durumu okunamadı")
    require(not status.stdout, "Kaynak dosyalarda yerel değişiklik var")
    print(f"{tag} · {sha} · GitHub yayını ve test matrisi doğrulandı")


def run(command, *, env=None, cwd=None, timeout=90, error, allow_failure=False):
    try:
        result = subprocess.run(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                                capture_output=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        raise Stop(error) from None
    require(allow_failure or result.returncode == 0, error)
    return result


def clean_env(home):
    env = {"HOME": str(home), "PATH": "/usr/bin:/bin:/opt/homebrew/bin:/usr/local/bin",
            "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_ALLOW_PROTOCOL": "https", "GIT_TERMINAL_PROMPT": "0",
            "CAF_PYTHON": sys.executable}
    if os.name == "nt":
        for key in ("SystemRoot", "WINDIR", "COMSPEC", "TEMP", "TMP", "PATHEXT", "PATH"):
            if key in os.environ:
                env[key] = os.environ[key]
        env.update(USERPROFILE=str(home), GIT_CONFIG_GLOBAL="/dev/null",
                   NoDefaultCurrentDirectoryInExePath="1")
    return env


def checkout(root, tag, sha):
    # Do not use the developer's checkout, hooks, Git filters or credentials.
    def git(*args):
        return run(["git", "-c", "core.hooksPath=/dev/null", "-c", "core.autocrlf=false", *args],
                   cwd=root, env=clean_env(root), error="GitHub kaynağı indirilemedi").stdout

    git("init", "--quiet", "--template=")
    git("fetch", "--depth=1", "--no-tags", f"https://github.com/{REPO}.git", "refs/tags/" + tag)
    require(git("rev-parse", "FETCH_HEAD").strip() == sha.encode(), "İndirilen commit etiketten farklı")
    entries = git("ls-tree", "-rz", sha).split(b"\0")
    require(all(e.startswith((b"100644 blob ", b"100755 blob ")) for e in entries if e),
            "Kaynakta bağlantı veya alt modül var")
    git("checkout", "--detach", sha)
    require((root / "VERSION").read_text().strip() == tag[1:], "VERSION ve etiket farklı")


def stage(root, home, apply):
    cli = [sys.executable, "-I", "-B", "-X", "utf8", "scripts/caf.py"]
    with tempfile.TemporaryDirectory() as isolated:
        run([*cli, "validate"], cwd=root,
            env=clean_env(isolated), timeout=300, error="Sürüm testleri başarısız")
    command = [*cli, "global"]
    run([*command, "--dry-run"], cwd=root, env=clean_env(home),
        error="Kurulum önizlemesi başarısız. Yerel dosyaları ve yedeği kontrol edin.")
    if apply:
        # The installer verifies all files and the backup inside its rollback boundary.
        run([*command, "--apply"], cwd=root, env=clean_env(home), timeout=None,
            error="Kurulum tamamlanamadı. Dosyaları ve kurtarma yedeğini kontrol edin.")


def update(home, write):
    current = installed(home)
    target = candidate(current)
    if not target:
        return f"CAF {current} · Daha yeni kararlı sürüm yok."
    tag, sha = target
    with tempfile.TemporaryDirectory(prefix="caf-release-") as directory:
        root = Path(directory)
        checkout(root, tag, sha)
        stage(root, home, write)
    if write:
        require(installed(home) == tag[1:], "Kurulu sürüm yeniden kontrol edilmeli")
    action = "kuruldu" if write else "önizleme başarılı"
    return f"CAF {current} → {tag} · {sha} · {action}"


def schedules(home):
    command = [sys.executable, "-I", "-B", str(home / CLIENT), "auto"]
    if sys.platform == "darwin":
        plist = {"Label": LABEL, "ProgramArguments": command,
                 "RunAtLoad": True, "StartInterval": INTERVAL}
        return {local(home, f"Library/LaunchAgents/{LABEL}.plist"): plistlib.dumps(plist)}
    require(sys.platform == "linux", "Otomatik kontrol için macOS veya Linux gerekiyor")
    require(not os.environ.get("XDG_CONFIG_HOME") or Path(os.environ["XDG_CONFIG_HOME"]) == home / ".config",
            "Standart systemd kullanıcı dizini gerekiyor")
    folder = local(home, ".config/systemd/user")

    def quote(arg):
        require(not any(ord(c) < 32 for c in arg), "Geçersiz zamanlayıcı yolu")
        return '"' + arg.replace('\\', '\\\\').replace('"', '\\"').replace('%', '%%').replace('$', '$$') + '"'

    service = ("[Unit]\nDescription=CAF update\n[Service]\nType=oneshot\nExecStart=" +
               " ".join(map(quote, command)) + "\n")
    timer = ("[Unit]\nDescription=CAF update timer\n[Timer]\nOnStartupSec=1min\n"
             f"OnUnitActiveSec={INTERVAL}s\n[Install]\nWantedBy=timers.target\n")
    return {local(folder, LABEL + ".service"): service.encode(), local(folder, LABEL + ".timer"): timer.encode()}


def manager(action, files):
    if sys.platform == "darwin":
        domain = f"gui/{os.getuid()}"
        args = {"status": ["print", f"{domain}/{LABEL}"],
                "enable": ["bootstrap", domain, str(next(iter(files)))],
                "disable": ["bootout", f"{domain}/{LABEL}"]}
        command = ["launchctl", *args[action]]
    else:
        if action == "enable":
            run(["systemctl", "--user", "daemon-reload"], error="systemd kullanıcı oturumu erişilemiyor")
        options = ["is-active", "--quiet"] if action == "status" else [action, "--now"]
        command = ["systemctl", "--user", *options, LABEL + ".timer"]
    return run(command, timeout=20, error="Zamanlayıcı işlemi başarısız",
               allow_failure=action == "status").returncode == 0


def schedule(home, action):
    if sys.platform == "win32":
        if action == "enable":
            installed(home)
        try:
            active = caf_windows.schedule(home, home / CLIENT, action)
            if action != "status":
                active = caf_windows.schedule(home, home / CLIENT, "status")
                require(active == (action == "enable"), "Windows görev durumu doğrulanamadı")
        except subprocess.TimeoutExpired as exc:
            raise Stop("Windows zamanlayıcı işlemi zaman aşımına uğradı") from exc
        except OSError as exc:
            raise Stop(str(exc) if exc.errno is None else "Windows görevi doğrulanamadı") from exc
        return "Otomatik kontrol etkin · oturum açılışı ve 6 saatte bir" if active else "Otomatik kontrol kapalı"
    files = schedules(home)
    present = [p for p in files if p.exists()]
    if action == "status":
        if not present:
            return "Otomatik kontrol kapalı"
        return "Otomatik kontrol etkin" if manager("status", files) else "Zamanlayıcı etkin değil"
    require(all(p.is_file() and p.read_bytes() == files[p] for p in present),
            "Zamanlayıcı dosyası farklı. Yerel ayar korunuyor.")
    if action == "disable" and not present:
        return "Otomatik kontrol kapalı"
    active = manager("status", files)
    if action == "disable":
        if active or sys.platform == "linux":
            manager("disable", files)
        for p in present:
            p.unlink()
        return "Otomatik kontrol kapatıldı"
    installed(home)
    require(not active or len(present) == len(files), "Aynı adlı bir zamanlayıcı var")
    created = []
    try:
        for p, data in files.items():
            if p not in present:
                p.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
                with p.open("xb") as stream:
                    created.append(p)
                    stream.write(data)
        if not active:
            manager("enable", files)
    except (Stop, OSError):
        for p in created:
            if p.read_bytes() == files[p]:
                p.unlink()
        raise
    require(manager("status", files), "Zamanlayıcı etkinliği doğrulanamadı")
    return "Otomatik kontrol etkin · oturum açılışı ve 6 saatte bir"


def history(home, message):
    path = local(home, ".codex/caf/update.log")
    line = f"{datetime.now(timezone.utc).isoformat(timespec='seconds')} {message}\n"
    with path.open("a+", encoding="utf-8") as log:
        log.write(line)
        if log.tell() > 65536:
            log.seek(0)
            lines = log.readlines()[-100:]
            log.seek(0)
            log.truncate()
            log.writelines(lines)


def notify(message):
    if os.name == "nt":
        return  # Record the failure in update.log and the task's exit status.
    if sys.platform == "darwin":
        command = ["osascript", "-e", 'display notification "Güncelleme durumunu kontrol edin." with title "CAF"']
    elif shutil.which("notify-send"):
        command = ["notify-send", "CAF", message]
    else:
        return
    try:
        run(command, timeout=5, error="Bildirim gönderilemedi")
    except Stop:
        pass


@contextmanager
def update_lock(directory):
    if os.name == "nt":
        with caf_windows.exclusive(directory):
            yield
        return
    fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield
    finally:
        os.close(fd)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["check", "apply", "auto", "status", "enable", "disable", "verify-release"])
    action = parser.parse_args().action
    home = Path.home().resolve()
    os.umask(0o077)
    if action == "verify-release":
        verify_source(Path(__file__).resolve().parents[1])
        return
    directory = local(home, ".codex/caf")
    require(Path(os.environ.get("CODEX_HOME") or home / ".codex").resolve() == home / ".codex",
            "Yalnızca standart kişisel Codex dizini destekleniyor")
    require(directory.is_dir(), "Önce kişisel CAF kurulumunu tamamlayın")
    if action in ("enable", "disable"):
        print(schedule(home, action))
        return
    if action == "status":
        print(schedule(home, "status"))
        log = local(home, ".codex/caf/update.log")
        if log.is_file() and log.stat().st_size:
            print(log.read_text(encoding="utf-8").splitlines()[-1])
        print("Kurulu CAF", installed(home))
        state = json.loads((directory / "manifest.json").read_bytes())
        print("Son yedek", home / ".codex/caf-backups" / state["backup"])
        return
    try:
        with update_lock(directory):
            try:
                message = update(home, action != "check")
            except (Stop, OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
                message = str(exc) if isinstance(exc, Stop) else "Dosya veya GitHub yanıtı doğrulanamadı"
                if action != "check":
                    history(home, "Durduruldu · " + message)
                if action == "auto" and not message.startswith("GitHub "):
                    notify(message)
                raise Stop(message) from None
            if action != "check":
                history(home, message)
            if action != "auto":
                print(message)
    except BlockingIOError:
        raise Stop("Başka bir CAF kontrolü çalışıyor") from None


if __name__ == "__main__":
    try:
        main()
    except Stop as error:
        sys.exit(f"CAF · {error}")
    except (OSError, ValueError, KeyError, TypeError):
        sys.exit("CAF · Dosya veya hizmet denetlenemedi")

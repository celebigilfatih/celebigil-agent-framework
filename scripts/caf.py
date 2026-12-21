"""Project and personal CAF distribution. Python 3.11+, standard library."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import tomllib

if os.name == "nt":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import caf_windows
    sys.path.pop(0)
else:
    import fcntl

ROOT = Path(__file__).resolve().parents[1]
AGENTS = ".codex/agents"
SKILLS = ".agents/skills"
STATE = ".caf/manifest.json"
START = b"<!-- CAF:BEGIN -->"
END = b"<!-- CAF:END -->"
SPECIALISTS = ("backend", "frontend", "database")
ROLES = ("architect", "design", "engineering", "security", "qa", "devops", *SPECIALISTS)
SPECIALIST_FILES = {f"{AGENTS}/caf_{role}.toml" for role in SPECIALISTS}
WORKFLOWS = "init update ui-audit ui-redesign ui-polish feature debug security release-review".split()
PROFILES = "generic pozitif-os pozitifikir-web mecra infrascope threatscope pozitif-intelligence".split()
GUIDES = "engineering design security deployment testing".split()
TEMPLATES = "PLANS.md TASK.md ADR.md".split()
TASK_STATUSES = {"COMPLETED AND VERIFIED", "IMPLEMENTED BUT UNVERIFIED",
                 "PARTIALLY COMPLETED", "BLOCKED"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def linked(path):
    return caf_windows.linked(path) if os.name == "nt" else path.is_symlink()


def checked(root, rel):
    """Only static inventory paths and explicit names from the directory listing."""
    require(not Path(rel).anchor and ":" not in rel, f"Geçersiz yol {rel}")
    path = root
    for part in Path(rel).parts:
        require(part not in ("..", "/"), f"Geçersiz yol {rel}")
        path = path / part
        require(not linked(path), f"Sembolik bağlantı desteklenmiyor {path}")
    return path


def read(root, rel):
    path = checked(root, rel)
    if not path.exists():
        return None
    require(path.is_file(), f"Normal dosya bekleniyor {path}")
    return path.read_bytes()


def source(rel):
    data = read(ROOT, rel)
    require(data and data.strip(), f"Kaynak eksik veya boş {rel}")
    return data.decode("utf-8")


def toml(data, rel):
    try:
        return tomllib.loads(data.decode("utf-8"))
    except (UnicodeError, tomllib.TOMLDecodeError):
        raise ValueError(f"TOML okunamadı {rel}") from None


def quoted(line, key):
    # CAF uses the JSON double-quoted string subset of YAML for free text.
    prefix = key + ": "
    require(line.startswith(prefix + '"'), f"Geçersiz YAML alanı {key}")
    value = json.loads(line[len(prefix):])
    require(isinstance(value, str) and value.strip() and "\n" not in value,
            f"Boş ya da çok satırlı alan {key}")
    return value


def validate_skill(name):
    base = f"{SKILLS}/{name}"
    lines = source(f"{base}/SKILL.md").splitlines()
    require(len(lines) >= 5 and lines[0] == lines[3] == "---"
            and lines[1] == f"name: {name}" and any(s.strip() for s in lines[4:]),
            f"Beceri başlığı veya içeriği geçersiz {name}")
    desc = quoted(lines[2], "description")
    require(len(desc) <= 1024 and not re.search("[<>]", desc), f"Geçersiz açıklama {name}")
    ui = source(f"{base}/agents/openai.yaml").splitlines()
    require(len(ui) == 4 and ui[0] == "interface:", f"Arayüz bilgisi geçersiz {name}")
    quoted(ui[1], "  display_name")
    short = quoted(ui[2], "  short_description")
    prompt = quoted(ui[3], "  default_prompt")
    require(25 <= len(short) <= 64 and prompt.startswith("$" + name + " "),
            f"Beceri çağrısı veya kısa açıklama geçersiz {name}")


def validate():
    version = source("VERSION").strip()
    require(re.fullmatch(r"\d+\.\d+\.\d+", version), "Geçersiz VERSION")
    for role in ROLES:
        name = f"caf_{role}"
        agent = tomllib.loads(source(f"{AGENTS}/{name}.toml"))
        require(set(agent) == {"name", "description", "developer_instructions"}
                and agent["name"] == name
                and all(isinstance(v, str) and v.strip() for v in agent.values()),
                f"Ajan tanımı geçersiz {name}")
    names = {"caf-" + w for w in WORKFLOWS}
    for name in sorted(names):
        validate_skill(name)
    feature = f"{SKILLS}/caf-feature/SKILL.md"
    expected = {f"caf_{role}" for role in ROLES}
    for rel in ("AGENTS.md", "templates/AGENTS.md", "templates/GLOBAL.md", "standards/engineering.md", feature):
        actual = set(re.findall(r"\bcaf_\w+\b", source(rel)))
        require(actual == expected, f"Ajan yönlendirmesi uyuşmuyor · {rel} · {sorted(actual ^ expected)}")
    for rel in ("templates/AGENTS.md", "templates/GLOBAL.md", "standards/testing.md", feature):
        content = source(rel)
        if rel == "standards/testing.md":
            checks = content.partition("## Feature verification")[2].partition("\n## ")[0]
            require(re.findall(r"^(\d+)\. \S", checks, re.MULTILINE) == list("12345678"),
                    "Tamamlanma standardında sekiz sıralı kontrol bekleniyor")
        for status in TASK_STATUSES:
            require(f"`{status}`" in content, f"Eksik görev durumu {status} · {rel}")
        require("Ground the reason in observed facts" in content
                and "exact uppercase status alone on the last line" in content,
                f"Gerekçe veya son satır kuralı eksik · {rel}")
    for rel in ["AGENTS.md", "scripts/update.py",
                "scripts/caf_windows.py",
                "scripts/update.sh", "scripts/auto-update.sh", "scripts/enable-auto-update.sh",
                "scripts/disable-auto-update.sh", "scripts/update-status.sh",
                *(f"profiles/{p}.md" for p in PROFILES),
                *(f"standards/{g}.md" for g in GUIDES),
                *(f"templates/{t}" for t in TEMPLATES)]:
        source(rel)
    require(tomllib.loads(source("templates/config.example.toml")) ==
            {"agents": {"max_concurrent_threads_per_session": 3}}, "Örnek yapılandırma geçersiz")
    cases = json.loads(source("evals/scenarios.json"))
    require(len(cases) == len(names) and {c["skill"] for c in cases} == names,
            "Her beceri için bir değerlendirme senaryosu gerekiyor")
    for case in cases:
        require(case["profile"] in PROFILES and case["fixture"] and case["prompt"]
                and isinstance(case["checks"], list) and len(case["checks"]) >= 3
                and all(case["checks"]), f"Geçersiz senaryo {case['skill']}")
        if case["skill"] == "caf-feature":
            outcomes = case.get("outcomes")
            require(isinstance(outcomes, dict) and set(outcomes) == TASK_STATUSES
                    and all(isinstance(v, str) and v.strip() for v in outcomes.values()),
                    "caf-feature görev durumları eksik veya geçersiz")
    return version


def payload(profile):
    files = {f"{AGENTS}/caf_{role}.toml" for role in ROLES}
    files.update(f"{SKILLS}/caf-{w}/{file}" for w in WORKFLOWS
                 for file in ("SKILL.md", "agents/openai.yaml"))
    result = {rel: source(rel).encode() for rel in sorted(files)}
    for folder, names in (("standards", [g + ".md" for g in GUIDES]), ("templates", TEMPLATES)):
        for name in names:
            result[f".caf/{folder}/{name}"] = source(f"{folder}/{name}").encode()
    result[".caf/profile.md"] = source(f"profiles/{profile}.md").encode()
    return result


def preflight(root, files):
    config = read(root, ".codex/config.toml")
    if config is not None:
        cfg = toml(config, ".codex/config.toml")
        agents = cfg.get("agents", {})
        require(isinstance(agents, dict), "Geçersiz [agents] tablosu")
        require(agents.get("enabled") is not False, "Projede alt ajanlar kapalı. Ayarı gözden geçirin.")
        require(not any("caf_" + r in agents for r in ROLES), "Yinelenen [agents] tanımı")
        require(cfg.get("skills", {}).get("include_instructions") is not False,
                "Projede beceri talimatları kapalı.")
        for item in cfg.get("skills", {}).get("config", []):
            if item.get("enabled") is False:
                require(not any(f"caf-{w}" in Path(item.get("path", "")).parts for w in WORKFLOWS),
                        "Projede bir CAF becerisi kapalı.")
    for path in checked(root, AGENTS).glob("*.toml"):
        rel = path.relative_to(root).as_posix()
        if rel not in files:
            name = toml(read(root, rel), rel).get("name")
            require(name not in {"caf_" + r for r in ROLES}, f"Ajan adı çakışması {rel}")
    for folder in checked(root, SKILLS).glob("*"):
        if folder.name in {"caf-" + w for w in WORKFLOWS} or not folder.is_dir():
            continue
        # Other skills can use links. Never follow them outside the target.
        if linked(folder) or linked(folder / "SKILL.md"):
            print(f"Uyarı, bağlı beceri adı denetlenmedi {folder.name}")
            continue
        data = read(root, f"{SKILLS}/{folder.name}/SKILL.md")
        if data:
            head = data.decode().split("---", 2)
            if len(head) == 3:
                match = re.search(r"""(?m)^name:[ \t]*['"]?([\w-]+)""", head[1])
                require(not match or match[1] not in {"caf-" + w for w in WORKFLOWS},
                        f"Beceri adı çakışması {folder.name}")


def instructions(root, previous, template="templates/AGENTS.md"):
    rel = "AGENTS.override.md" if read(root, "AGENTS.override.md") else "AGENTS.md"
    original = read(root, rel)
    data = original or b""
    data.decode("utf-8")
    nl = b"\r\n" if b"\r\n" in data else b"\n"
    body = source(template).strip().encode().replace(b"\n", nl)
    block = nl.join((START, body, END))
    if previous:
        require(previous["instructions"] == rel, "Etkin talimat dosyası değişmiş")
        require(data.count(START) == data.count(END) == 1 and data.index(START) < data.index(END),
                f"CAF işaretleri değişmiş {rel}")
        left, rest = data.split(START)
        saved, right = rest.split(END)
        require(digest(START + saved + END) == previous["block_sha256"],
                f"Yerel CAF bloğu değişmiş {rel}")
        updated = left + block + right
    else:
        require(START not in data and END not in data, f"Sahipsiz CAF bloğu {rel}")
        updated = data + (nl * 2 if data else b"") + block + nl
    if len(updated) > 32768:
        print(f"Uyarı, {rel} varsayılan talimat okuma sınırını aşıyor.")
    return rel, original, updated, digest(block)


def check_backup(root):
    base = checked(root, ".caf/backups")
    ignore = read(root, ".caf/backups/.gitignore")
    require(ignore in (None, b"*\n"), "Yedek dizininin .gitignore kuralını kontrol edin")
    return base, ignore


def atomic(path, data, mode):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        try:
            tmp.write(data)
            if os.name != "nt":
                os.fchmod(tmp.fileno(), mode)
            tmp.close()
            if os.name == "nt":
                caf_windows.replace(tmp.name, path)
            else:
                os.replace(tmp.name, path)
        finally:
            Path(tmp.name).unlink(missing_ok=True)


def apply(root, changes, *, personal=False, verify=None):
    existing = {rel: (old, stat.S_IMODE((root / rel).stat().st_mode))
                for rel, (old, _) in changes.items() if old is not None}
    if existing and not personal:
        base, ignore = check_backup(root)
        base.mkdir(parents=True, exist_ok=True, mode=0o700)
        if ignore is None:
            atomic(base / ".gitignore", b"*\n", 0o600)
        backup = Path(tempfile.mkdtemp(prefix="caf-", dir=base))
        if os.name == "nt":
            caf_windows.protect_backup(backup)
        for rel, (old, mode) in existing.items():
            atomic(backup / rel, old, mode)
        print(f"Yedek {backup}")
    written = []
    try:
        for rel, (old, new) in changes.items():
            require(read(root, rel) == old, f"İşlem sırasında değişti {rel}")
            if new is None:
                (root / rel).unlink()
            else:
                mode = existing[rel][1] if rel in existing else (0o600 if personal else 0o644)
                atomic(root / rel, new, mode)
            written.append(rel)
            require(read(root, rel) == new, f"Yazma doğrulaması başarısız {rel}")
        if verify:
            verify()
    except (Exception, KeyboardInterrupt):
        for rel in reversed(written):
            if read(root, rel) != changes[rel][1]:
                print(f"Elle kontrol gerekli {rel}", file=sys.stderr)
            elif rel in existing:
                atomic(root / rel, *existing[rel])
            else:
                (root / rel).unlink()
        raise


def distribute(args, version):
    root = args.target.expanduser().resolve(strict=True)
    require(root.is_dir() and root != root.parent and root not in (ROOT, Path.home().resolve())
            and root.name not in (".codex", ".agents", ".git", ".caf")
            and ROOT not in root.parents and root not in ROOT.parents, "Ayrı bir proje dizini seçin")
    raw = read(root, STATE)
    previous = None
    if args.command == "sync":
        require(raw is not None, "CAF kurulu değil. Önce install.sh çalıştırın.")
        previous = json.loads(raw)
        require(isinstance(previous, dict) and previous.get("format") == 1 and
                previous.get("profile") in PROFILES and isinstance(previous.get("files"), dict),
                "Geçersiz CAF manifesti")
        require(re.fullmatch(r"\d+\.\d+\.\d+", previous["version"])
                and all(re.fullmatch("[0-9a-f]{64}", h) for h in previous["files"].values()),
                "Geçersiz sürüm veya dosya özeti")
        require(tuple(map(int, previous["version"].split("."))) <= tuple(map(int, version.split("."))),
                "Sürüm düşürme desteklenmiyor")
    else:
        require(raw is None, "CAF zaten kurulu. sync.sh kullanın.")
    profile = args.profile or (previous["profile"] if previous else "generic")
    files = payload(profile)
    preflight(root, files)
    if previous:
        require(not (previous["files"].keys() - files.keys()), "Kaldırılmış dosyalar için elle geçiş gerekiyor")
    hashes = {rel: digest(data) for rel, data in files.items()}
    changes = {}
    conflicts = []
    for rel, data in files.items():
        old = read(root, rel)
        expected = previous["files"].get(rel) if previous else None
        if expected is not None:
            if old is None or digest(old) != expected:
                conflicts.append(rel)
        elif old is not None:
            conflicts.append(rel)
        if old != data:
            changes[rel] = (old, data)
    require(not conflicts, "Dosya çakışması, önce elle uzlaştırın\n" + "\n".join(conflicts))
    rel, old, updated, block = instructions(root, previous)
    if old != updated:
        changes[rel] = (old, updated)
    state = dict(format=1, version=version, profile=profile, instructions=rel,
                 block_sha256=block, files=hashes)
    encoded = (json.dumps(state, indent=2, sort_keys=True) + "\n").encode()
    if encoded != raw:
        changes[STATE] = (raw, encoded)
    if any(old is not None for old, _ in changes.values()):
        check_backup(root)
    print(f"CAF {version} · {root} · {profile}")
    if not changes:
        print("Değişiklik yok.")
        return
    for rel, (old, _) in changes.items():
        print("+" if old is None else "~", rel)
    if args.apply:
        apply(root, changes)
        print(f"{len(changes)} dosya yazıldı ve doğrulandı.")
    else:
        print("Önizleme tamamlandı. Yazmak için --apply ekleyin.")


PERSONAL_STATE = ".codex/caf/manifest.json"
BACKUPS = ".codex/caf-backups"
CONFIG = ".codex/config.toml"


def encoded_json(obj):
    return (json.dumps(obj, sort_keys=True, indent=2) + "\n").encode()


def snapshot(home, original):
    """Write and verify the entire before-image before touching active files."""
    base = checked(home, BACKUPS)
    base.mkdir(mode=0o700, parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ-")
    folder = Path(tempfile.mkdtemp(dir=base, prefix=stamp))
    if os.name == "nt":
        caf_windows.protect_backup(folder)
    index = {}
    for rel, old in original.items():
        index[rel] = digest(old) if old is not None else None
        if old is not None:
            atomic(folder / rel, old, 0o600)
            require(read(folder, rel) == old, f"Yedek doğrulanamadı {rel}")
    raw = encoded_json(index)
    atomic(folder / "snapshot.json", raw, 0o600)
    require(read(folder, "snapshot.json") == raw, "Yedek listesi doğrulanamadı")
    print(f"Doğrulanmış özel yedek {folder}")
    return folder.name, digest(raw)


def previous_files(home, state, paths):
    name = state["backup"]
    require(re.fullmatch(r"[0-9]{8}T[0-9]{6}Z-[A-Za-z0-9_-]+", name), "Geçersiz yedek adı")
    folder = checked(home, f"{BACKUPS}/{name}")
    raw = read(folder, "snapshot.json")
    require(raw and digest(raw) == state["snapshot_sha256"], "Yedek listesi değişmiş")
    index = json.loads(raw)
    require(set(index) == set(paths), "Yedek kapsamı değişmiş")
    result = {}
    for rel in paths:
        data = read(folder, rel)
        require((digest(data) if data is not None else None) == index[rel],
                f"Yedek doğrulanamadı {rel}")
        result[rel] = data
    return result


def personal_payload(version):
    files = {rel.replace(".caf/", ".codex/caf/", 1): data
             for rel, data in payload("generic").items() if rel != ".caf/profile.md"}
    # Historical inventories are also needed when restoring a previous snapshot.
    if version in ("1.1.0", "1.2.0", "1.3.0", "1.4.0", "1.5.0", "1.5.1"):
        for path in SPECIALIST_FILES:
            del files[path]
    if version in ("1.1.0", "1.2.0"):
        for name in (["init", "update"] if version == "1.1.0" else ["update"]):
            for rel in ("SKILL.md", "agents/openai.yaml"):
                del files[f"{SKILLS}/caf-{name}/{rel}"]
    else:
        files[".codex/caf/update.py"] = source("scripts/update.py").encode()
        if os.name == "nt" and version != "1.3.0":
            files[".codex/caf/caf_windows.py"] = source("scripts/caf_windows.py").encode()
    return files


def personal_install(home, version, write, restore):
    codex = checked(home, ".codex")
    require(codex.is_dir() and home != ROOT, "Mevcut bir kişisel Codex dizini gerekiyor")
    cfg_bytes = read(home, CONFIG)
    cfg = toml(cfg_bytes or b"", CONFIG)
    print(f"CAF {version} · {home} · model ayarı korunur")
    files = personal_payload(version)
    raw = read(home, PERSONAL_STATE)
    state = json.loads(raw) if raw is not None else None
    if raw is not None:
        require(isinstance(state, dict) and state.get("scope") == "user"
                and isinstance(state.get("files"), dict), "Kişisel CAF manifesti uyumsuz")
        expected = set(personal_payload(state["version"]))
        require(set(state["files"]) == expected, "Kişisel CAF manifesti uyumsuz")
    else:
        require(not restore, "Geri alınacak CAF kurulumu bulunamadı")
    if not restore:
        preflight(home, files)
    guide, original, updated, block = instructions(codex, state, "templates/GLOBAL.md")
    rel = f".codex/{guide}"
    before = {p: read(home, p) for p in (state["files"] if restore else files)}
    for path, data in before.items():
        if state and path in state["files"]:
            require(data is not None and digest(data) == state["files"][path],
                    f"Yönetilen dosya değişmiş {path}")
        else:
            require(data is None, f"Mevcut dosya korunuyor {path}")
    before.update({rel: original, PERSONAL_STATE: raw, CONFIG: cfg_bytes})
    checked(home, BACKUPS)
    if restore:
        require(digest(original) == state["guide_sha256"],
                "Yerel talimatlar değişmiş. Önce yedekle karşılaştırın.")
        desired = previous_files(home, state, before)
        del desired[CONFIG]  # CAF never changes the model, permissions or MCP configuration.
    else:
        require(len(updated) <= cfg.get("project_doc_max_bytes", 32768),
                "Talimat dosyası okuma sınırını aşıyor")
        if state:
            require(tuple(map(int, state["version"].split("."))) <= tuple(map(int, version.split("."))),
                    "Sürüm düşürme desteklenmiyor")
            previous_files(home, state, [*state["files"], rel, PERSONAL_STATE, CONFIG])
        desired = dict(files)
        desired[rel] = updated
        if state and state["version"] == version and all(before[p] == data for p, data in desired.items()):
            print("Kurulum ve son yedek doğrulandı. Değişiklik yok.")
            return
    changes = {p: (before[p], data) for p, data in desired.items() if before[p] != data}
    for p, (old, new) in changes.items():
        print("-" if new is None else "+" if old is None else "~", p)
    if not restore:
        print("~" if state else "+", PERSONAL_STATE)
    if not write:
        print("Önizleme tamamlandı. Yazmak için --apply ekleyin.")
        return
    name, checksum = snapshot(home, before)
    if not restore:
        manifest = dict(scope="user", version=version, instructions=guide,
                        block_sha256=block, guide_sha256=digest(updated),
                        files={p: digest(data) for p, data in files.items()},
                        backup=name, snapshot_sha256=checksum)
        changes[PERSONAL_STATE] = (raw, encoded_json(manifest))
    require(all(read(home, p) == data for p, data in before.items()), "Kurulum sırasında dosya değişti")

    def verify():
        for path, data in desired.items():
            require(read(home, path) == data, f"Son kontrol başarısız {path}")
        if not restore:
            require(read(home, PERSONAL_STATE) == encoded_json(manifest), "Manifest değişti")
            previous_files(home, manifest, before)

    apply(home, changes, personal=True, verify=verify)
    print(f"{len(changes)} dosya işlemi doğrulandı. config.toml korunuyor.")


@contextmanager
def install_lock(directory):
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
    parser = argparse.ArgumentParser(description="Celebigil Agent Framework")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("validate", help="Kaynakları ve dağıtım testlerini doğrula")
    personal = commands.add_parser("global", help="Kişisel Codex kurulumunu yönet")
    personal.add_argument("--restore", action="store_true", help="Son CAF kurulumunu geri al")
    mode = personal.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="Değişiklikleri uygula")
    mode.add_argument("--dry-run", action="store_true", help="Yalnızca göster (varsayılan)")
    for op in ("install", "sync"):
        cmd = commands.add_parser(op)
        cmd.add_argument("target", type=Path, help="Mevcut proje kökü")
        cmd.add_argument("--profile", choices=PROFILES)
        mode = cmd.add_mutually_exclusive_group()
        mode.add_argument("--apply", action="store_true", help="Değişiklikleri uygula")
        mode.add_argument("--dry-run", action="store_true", help="Yalnızca göster (varsayılan)")
    args = parser.parse_args()
    version = validate()
    if args.command == "validate":
        if os.name != "nt":
            for script in sorted((ROOT / "scripts").glob("*.sh")):
                subprocess.run(["sh", "-n", script], check=True)
        print(f"CAF {version} · {len(ROLES)} ajan, {len(WORKFLOWS)} beceri, "
              f"{len(PROFILES)} profil ve senaryolar doğrulandı.", flush=True)
        for test in ("test_caf.py", "test_update.py", "test_outcomes.py"):
            subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", ROOT / "tests" / test], check=True)
    elif args.command == "global":
        home = Path.home().resolve()
        require(Path(os.environ.get("CODEX_HOME") or home / ".codex").resolve() == home / ".codex",
                "Bu kurucu yalnızca standart ~/.codex dizinini destekliyor.")
        with install_lock(checked(home, ".codex")):
            personal_install(home, version, args.apply, args.restore)
    else:
        distribute(args, version)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.CalledProcessError) as exc:
        sys.exit(f"CAF işlemi durdu. {exc}")

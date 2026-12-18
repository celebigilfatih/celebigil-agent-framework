"""Disposable, offline Task Scheduler integration test for Windows CI only."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]


def check(condition, message):
    if not condition:
        raise SystemExit(message)


if os.name != "nt" or os.environ.get("GITHUB_ACTIONS") != "true":
    raise SystemExit("Yalnızca Windows CI ortamında çalıştırın.")

sys.path.insert(0, str(ROOT / "scripts"))
import caf_windows
sys.path.pop(0)

with tempfile.TemporaryDirectory(prefix="CAF test ") as directory:
    home = Path(directory).resolve() / "örnek kullanıcı"
    (home / ".codex").mkdir(parents=True)
    env = dict(os.environ, USERPROFILE=str(home), HOME=str(home), CODEX_HOME=str(home / ".codex"))
    command = [sys.executable, "-I", "-B", "-X", "utf8"]
    subprocess.run([*command, ROOT / "scripts/caf.py", "global", "--apply"], env=env, check=True)
    updater = home / ".codex/caf/update.py"
    # Substitute a local release response only in this fixture so a task run
    # exercises the installed auto handler without depending on GitHub.
    source = updater.read_text(encoding="utf-8")
    data = source.replace('release = api("releases/latest")',
                          'release = dict(tag_name="v" + current, published_at="test", draft=False, prerelease=False)')
    check(source != data, "Fixture could not replace the network call")
    # Task Scheduler uses the account's real profile. Restrict this copy to
    # the disposable profile before invoking any updater command.
    home_line = "home = Path.home().resolve()"
    check(data.count(home_line) == 1, "Unexpected home lookup")
    data = data.replace(home_line, "home = Path(__file__).resolve().parents[2]")
    updater.write_bytes(data.encode("utf-8"))
    manifest = updater.parent / "manifest.json"
    state = json.loads(manifest.read_bytes())
    state["files"][".codex/caf/update.py"] = hashlib.sha256(updater.read_bytes()).hexdigest()
    manifest.write_text(json.dumps(state), encoding="utf-8")

    def invoke(action):
        return subprocess.run([*command, updater, action], env=env, check=True,
                              stdout=subprocess.PIPE, encoding="utf-8").stdout

    name = caf_windows.task_name(home)
    check("kapalı" in invoke("status"), "Disposable task already exists")
    try:
        invoke("enable")
        invoke("enable")
        check("etkin" in invoke("status"), "Registration failed")
        subprocess.run([caf_windows.SYSTEM / "schtasks.exe", "/Run", "/TN", name], check=True)
        log = updater.parent / "update.log"
        for _ in range(30):
            if log.exists() and "Daha yeni kararlı sürüm yok" in log.read_text(encoding="utf-8"):
                break
            time.sleep(1)
        else:
            subprocess.run([caf_windows.SYSTEM / "schtasks.exe", "/Query", "/TN", name, "/V", "/FO", "LIST"])
            raise SystemExit("No successful scheduled run")
    finally:
        invoke("disable")
    check("kapalı" in invoke("status"), "Disposable task still registered")
    print("Windows Task Scheduler registration, execution and removal passed.")

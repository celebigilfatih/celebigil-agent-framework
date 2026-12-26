"""Optional live CLI parser check in a disposable CAF-only project. No model turns."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import sys
import shutil

ROOT = Path(__file__).resolve().parents[1]


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def check_delivery_prompt(prompt, standard):
    template = "GLOBAL.md" if standard.startswith("~") else "AGENTS.md"
    text = "\n".join(item.get("text", "") for message in json.loads(prompt)
                     for item in message.get("content", []) if isinstance(item, dict))
    check((ROOT / "templates" / template).read_text(encoding="utf-8").strip() in text,
          "Dokuz ajanı içeren varsayılan yönlendirme metni eksik")
    check(all(name in text for name in ("PROJECT_BOOT.md", ".caf/current-state.md",
                                         ".caf/session-handoff.md", "reported", "verified")),
          "Proje hafızası kuralları eksik")
    check("Ground the reason in observed facts" in prompt and
          "exact uppercase status alone on the last line" in prompt, "Gerekçe veya son satır kuralı eksik")
    check(standard in prompt and all(status in prompt for status in (
        "COMPLETED AND VERIFIED", "IMPLEMENTED BUT UNVERIFIED", "PARTIALLY COMPLETED", "BLOCKED")),
        "Tamamlanma standardı veya görev durumları bağlamda eksik")
    print(f"{standard} başvurusu ve dört görev durumu bağlamda bulundu.")


with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp).resolve()
    project, home = base / "pilot", base / ".codex"
    home.mkdir()
    project.mkdir()
    env = dict(os.environ, HOME=str(base), USERPROFILE=str(base), CODEX_HOME=str(home))
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", ROOT / "scripts/caf.py", "install", project, "--profile", "pozitif-os", "--apply"],
                   stdout=subprocess.DEVNULL, check=True, env=env)
    (home / "config.toml").write_text(f'[projects.{json.dumps(str(project))}]\ntrust_level = "trusted"\n')
    (project / ".codex/config.toml").write_bytes((ROOT / "templates/config.example.toml").read_bytes())

    def codex(*args):
        return subprocess.run([shutil.which("codex") or "codex", *args], cwd=project, env=env, capture_output=True,
                              input="", text=True, encoding="utf-8", check=True, timeout=15)

    print(codex("--version").stdout.strip())
    prompt = codex("debug", "prompt-input").stdout
    def discovered(path):
        return path.as_posix().casefold() in prompt.replace(chr(92), "/").casefold()

    skills = list((project / ".agents/skills").glob("caf-*"))
    check(len(skills) == 9 and all(s.name in prompt for s in skills)
          and all(discovered(s / "SKILL.md") for s in skills), "Eksik beceri")
    check("Celebigil Agent Framework" in prompt, "Talimat bloğu bulunamadı")
    check_delivery_prompt(prompt, ".caf/standards/testing.md")
    print("Talimat bloğu ve dokuz beceri Codex bağlamında bulundu.")

    def parse():
        return codex("app-server", "--strict-config", "--stdio").stderr

    agents = list((project / ".codex/agents").glob("*.toml"))
    logs = parse()
    check(len(agents) == 9 and not any(a.name in logs for a in agents)
          and "until the project is trusted" not in logs, "Ajan veya yapılandırma yükleme uyarısı")
    # Negative control proves the CLI actually scans each file in the valid run.
    for agent in agents:
        agent.write_text("invalid")
    diagnostics = parse()
    check(all(a.name in diagnostics for a in agents), "CLI tüm deneme hatalarını bildirmedi")
    for agent in agents:
        agent.write_bytes((ROOT / ".codex/agents" / agent.name).read_bytes())
    print("Örnek ayar ve dokuz ajan kabul edildi. Dokuz bozuk deneme kopyası da saptandı.")


    # A different directory without project-scoped CAF files must see the user layer.
    pilot = project
    project = base / "empty"
    project.mkdir()
    subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", ROOT / "scripts/caf.py", "global", "--apply"], stdout=subprocess.DEVNULL,
                   check=True, env=env)
    prompt = codex("debug", "prompt-input").stdout
    check("personal development defaults" in prompt, "Kişisel talimat bulunamadı")
    check_delivery_prompt(prompt, "~/.codex/caf/standards/testing.md")
    check(all(discovered(base / ".agents/skills" / s.name / "SKILL.md") for s in skills),
          "Kişisel beceri bulunamadı")
    agents = list((home / "agents").glob("*.toml"))
    logs = parse()
    check(len(agents) == 9 and not any(a.name in logs for a in agents), "Kişisel ajan hatası")

    # Both layers are now installed. Disable only the pilot's duplicate paths.
    project = pilot
    prompt = codex("debug", "prompt-input").stdout
    personal = [base / ".agents/skills" / s.name / "SKILL.md" for s in skills]
    copies = [s / "SKILL.md" for s in skills]
    check(all(discovered(p) for p in personal + copies), "İki beceri kapsamı birlikte bulunamadı")
    with (home / "config.toml").open("a", encoding="utf-8") as config:
        for path in copies:
            config.write(f'\n[[skills.config]]\npath = {json.dumps(str(path))}\nenabled = false\n')
    prompt = codex("debug", "prompt-input").stdout
    check(all(discovered(p) for p in personal) and not any(discovered(p) for p in copies),
          "Yinelenen proje becerileri ayrı tutulamadı")
    print("Dokuz becerinin yalnızca kişisel kopyaları Codex bağlamında kaldı.")
    project = base / "empty"
    for agent in agents:
        agent.write_text("invalid")
    diagnostics = parse()
    check(all(a.name in diagnostics for a in agents), "Kişisel ajan taraması doğrulanamadı")
    print("Proje dışında kişisel talimat, dokuz beceri ve dokuz ajan doğrulandı.")

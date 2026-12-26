"""Integration tests use temporary projects only."""
from contextlib import redirect_stdout
from io import StringIO
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("caf", ROOT / "scripts/caf.py")
caf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(caf)


def check_delivery_rules(test, root, guide, resources):
    instructions = (root / guide).read_text(encoding="utf-8")
    for role in caf.ROLES:
        test.assertIn(f"`caf_{role}`", instructions)
    test.assertIn(f"{resources}/standards/testing.md", instructions)
    standard = (root / resources / "standards/testing.md").read_text(encoding="utf-8")
    for status in ("COMPLETED AND VERIFIED", "IMPLEMENTED BUT UNVERIFIED",
                   "PARTIALLY COMPLETED", "BLOCKED"):
        test.assertIn(status, instructions)
        test.assertIn(status, standard)


def cli_command(op):
    if os.name == "nt":
        return [sys.executable, "-I", "-B", "-X", "utf8", ROOT / "scripts/caf.py", op]
    return [ROOT / "scripts" / (op + ".sh")]


class Distribution(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / "örnek proje"
        self.root.mkdir()

    def cli(self, *flags, op="install", ok=True):
        p = subprocess.run([*cli_command(op), self.root, *flags],
                           cwd=self.root.parent, text=True, capture_output=True,
                           env=dict(os.environ, CAF_PYTHON=sys.executable))
        self.assertEqual(p.returncode == 0, ok, p.stdout + p.stderr)
        return p.stdout if ok else p.stderr

    def put(self, name, data):
        file = self.root / name
        file.parent.mkdir(exist_ok=True, parents=True)
        file.write_bytes(data)
        return file

    def snapshot(self):
        return {p.relative_to(self.root): p.read_bytes() if p.is_file() else None
                for p in self.root.rglob("*")}

    def test_preview_never_writes(self):
        for flags in ((), ("--dry-run",), ("--apply", "--dry-run")):
            self.cli(*flags, ok=len(flags) < 2)
            self.assertFalse(self.snapshot())

    def test_default_routing_inventory(self):
        original = caf.source
        for path in ("templates/AGENTS.md", "templates/GLOBAL.md"):
            for alias in ("caf_architecture", "caf_ops", "caf_shared", ""):
                text = original(path)
                modified = text + " " + alias if alias else text.replace("caf_architect", "")
                with self.subTest(path=path, alias=alias), patch.object(
                    caf, "source", lambda rel: modified if rel == path else original(rel)
                ), self.assertRaisesRegex(ValueError, "yönlendirmesi"):
                    caf.validate()

    def test_installed_payload_and_noop(self):
        self.cli("--apply", "--profile", "pozitif-os")
        check_delivery_rules(self, self.root, "AGENTS.md", ".caf")
        state = json.loads((self.root / caf.STATE).read_bytes())
        self.assertEqual(state["version"], (ROOT / "VERSION").read_text().strip())
        self.assertEqual(state["profile"], "pozitif-os")
        self.assertEqual(len(state["files"]), 36)
        self.assertEqual(len(list((self.root / caf.AGENTS).glob("*.toml"))), 9)
        self.assertEqual(len(list((self.root / caf.SKILLS).glob("*/SKILL.md"))), 9)
        self.assertIn(".agents/skills/caf-init/SKILL.md", state["files"])
        for rel, expected in state["files"].items():
            self.assertEqual(caf.digest((self.root / rel).read_bytes()), expected)
        self.assertFalse((self.root / ".codex/config.toml").exists())
        before = self.snapshot()
        self.assertIn("Değişiklik yok", self.cli("--apply", op="sync"))
        self.cli("--apply", ok=False)
        self.assertEqual(before, self.snapshot())

    def test_project_instructions_and_config_survive(self):
        original = b"# Project\r\nDo local checks.\r\n"
        guide = self.put("AGENTS.md", original)
        guide.chmod(0o640)
        config = self.put(".codex/config.toml", b"[agents]\nmax_concurrent_threads_per_session = 2\n")
        self.cli("--apply")
        self.assertTrue(guide.read_bytes().startswith(original))
        if os.name != "nt":
            self.assertEqual(guide.stat().st_mode & 0o777, 0o640)
        self.assertNotIn(b"\n", guide.read_bytes().replace(b"\r\n", b""))
        self.assertEqual(next(self.root.glob(".caf/backups/*/AGENTS.md")).read_bytes(), original)
        self.assertTrue(config.read_bytes().endswith(b" = 2\n"))
        guide.write_bytes(b"first\r\n" + guide.read_bytes() + b"last\r\n")
        before = guide.read_bytes()
        self.cli("--apply", op="sync")
        self.assertEqual(guide.read_bytes(), before)

    def test_override_takes_precedence(self):
        normal = self.put("AGENTS.md", b"normal")
        override = self.put("AGENTS.override.md", b"override")
        self.cli("--apply")
        self.assertEqual(normal.read_bytes(), b"normal")
        self.assertIn(caf.START, override.read_bytes())
        override.write_bytes(b"")
        self.cli("--apply", op="sync", ok=False)
        self.assertEqual(normal.read_bytes(), b"normal")

    def test_profile_switch_and_backup(self):
        self.cli("--apply")
        before = self.snapshot()
        self.cli("--profile", "mecra", "--dry-run", op="sync")
        self.assertEqual(before, self.snapshot())
        self.cli("--profile", "mecra", "--apply", op="sync")
        self.assertEqual((self.root / ".caf/profile.md").read_bytes(), (ROOT / "profiles/mecra.md").read_bytes())
        backup = next(self.root.glob(".caf/backups/*/.caf/profile.md"))
        self.assertEqual(backup.read_bytes(), before[Path(".caf/profile.md")])
        self.assertIn("Değişiklik yok", self.cli(op="sync"))

    def test_upgrade_from_previous_release(self):
        self.cli("--apply")
        manifest = self.root / caf.STATE
        rel = ".caf/standards/design.md"
        old = b"previous design rules"
        self.put(rel, old)
        state = json.loads(manifest.read_bytes())
        state["version"] = "0.9.0"
        state["files"][rel] = caf.digest(old)
        guide = self.root / "AGENTS.md"
        block = caf.START + b"\nold\n" + caf.END
        guide.write_bytes(b"first\n" + block + b"\nlast")
        state["block_sha256"] = caf.digest(block)
        manifest.write_text(json.dumps(state))
        self.cli("--apply", op="sync")
        self.assertEqual((self.root / rel).read_bytes(), (ROOT / "standards/design.md").read_bytes())
        self.assertTrue(guide.read_bytes().startswith(b"first\n" + caf.START))
        self.assertTrue(guide.read_bytes().endswith(caf.END + b"\nlast"))
        self.assertNotIn(block, guide.read_bytes())
        self.assertIn("Değişiklik yok", self.cli(op="sync"))

    def test_sync_adds_init_to_110(self):
        self.cli("--apply", "--profile", "mecra")
        manifest = self.root / caf.STATE
        state = json.loads(manifest.read_bytes())
        state["version"] = "1.1.0"
        for name in ("SKILL.md", "agents/openai.yaml"):
            rel = f"{caf.SKILLS}/caf-init/{name}"
            del state["files"][rel]
            (self.root / rel).unlink()
        manifest.write_bytes(caf.encoded_json(state))
        self.assertIn("caf-init", self.cli("--apply", op="sync"))
        self.assertEqual(json.loads(manifest.read_bytes())["profile"], "mecra")
        self.assertIn("Değişiklik yok", self.cli(op="sync"))

    def test_existing_files_not_adopted(self):
        self.put(".codex/agents/caf_qa.toml", b"original")
        before = self.snapshot()
        self.assertIn("caf_qa", self.cli("--apply", ok=False))
        self.assertEqual(before, self.snapshot())

    def test_specialists_sync_and_collision(self):
        self.put("AGENTS.md", b"keep project rules\n")
        self.cli("--apply", "--profile", "mecra")
        manifest = self.root / caf.STATE
        state = json.loads(manifest.read_bytes())
        state["version"] = "1.5.1"
        for path in caf.SPECIALIST_FILES:
            del state["files"][path]
            (self.root / path).unlink()
        manifest.write_bytes(caf.encoded_json(state))
        for path in sorted(caf.SPECIALIST_FILES):
            custom = self.put(path, b'name = "local"')
            before = self.snapshot()
            self.cli("--apply", op="sync", ok=False)
            self.assertEqual(before, self.snapshot())
            custom.unlink()
        self.cli("--apply", op="sync")
        self.assertEqual(json.loads(manifest.read_bytes())["profile"], "mecra")
        self.assertTrue((self.root / "AGENTS.md").read_bytes().startswith(b"keep project rules\n"))
        for path in caf.SPECIALIST_FILES:
            self.assertEqual((self.root / path).read_bytes(), (ROOT / path).read_bytes())
        self.assertIn("Değişiklik yok", self.cli(op="sync"))

    def test_specialist_names_and_routing(self):
        expected = {"caf_backend", "caf_frontend", "caf_database"}
        self.assertEqual({Path(p).stem for p in caf.SPECIALIST_FILES}, expected)
        for name in expected:
            for path, content in [(".codex/config.toml", f"[agents.{name}]\n"),
                                  (".codex/agents/other.toml", f'name = "{name}"')]:
                file = self.put(path, content.encode())
                before = self.snapshot()
                self.cli("--apply", ok=False)
                self.assertEqual(before, self.snapshot())
                file.unlink()
            for rel in ["templates/GLOBAL.md", "templates/AGENTS.md", "standards/engineering.md",
                        ".agents/skills/caf-feature/SKILL.md", ".codex/agents/caf_engineering.toml"]:
                self.assertIn(name, caf.source(rel))

    def test_local_changes_block_entire_sync(self):
        self.cli("--apply")
        self.put(".caf/standards/testing.md", b"custom")
        (self.root / ".codex/agents/caf_qa.toml").unlink()
        before = self.snapshot()
        msg = self.cli("--apply", "--profile", "mecra", op="sync", ok=False)
        self.assertIn("testing.md", msg)
        self.assertIn("caf_qa", msg)
        self.assertEqual(before, self.snapshot())

    def test_tampered_block(self):
        self.cli("--apply")
        guide = self.root / "AGENTS.md"
        guide.write_bytes(guide.read_bytes().replace(caf.START, caf.START + b"local"))
        before = self.snapshot()
        self.cli("--apply", op="sync", ok=False)
        self.assertEqual(before, self.snapshot())

    def test_conflicting_config_and_duplicate_names(self):
        for name, data in [
            (".codex/config.toml", b"[agents]\nenabled=false"),
            (".codex/config.toml", b"not toml"),
            (".codex/config.toml", b'[[skills.config]]\npath=".agents/skills/caf-debug/SKILL.md"\nenabled=false'),
            (".codex/agents/other.toml", b'name="caf_design"'),
            (".agents/skills/other/SKILL.md", b'---\nname: "caf-debug"\n---\n'),
            ("AGENTS.md", caf.START),
        ]:
            with self.subTest(name=name):
                path = self.put(name, data)
                before = self.snapshot()
                self.cli("--apply", ok=False)
                self.assertEqual(before, self.snapshot())
                path.unlink()

    def test_symlink_to_external_path_is_rejected(self):
        out = self.root.parent / "outside"
        out.mkdir()
        link = self.root / ".agents"
        if os.name == "nt":
            subprocess.run([os.environ["COMSPEC"], "/d", "/c", "mklink", "/J", link, out],
                           capture_output=True, check=True)
        else:
            link.symlink_to(out, target_is_directory=True)
        self.cli("--apply", ok=False)
        self.assertFalse(list(out.iterdir()))
        self.assertFalse((self.root / ".codex").exists())

    def test_backup_path_checked_during_preview(self):
        self.put("AGENTS.md", b"original")
        self.put(".caf/backups/.gitignore", b"unrelated")
        before = self.snapshot()
        for flag in ("--dry-run", "--apply"):
            self.assertIn(".gitignore", self.cli(flag, ok=False))
            self.assertEqual(before, self.snapshot())

    def test_all_profiles_match_sources(self):
        self.cli("--apply")
        for profile in caf.PROFILES:
            with self.subTest(profile=profile):
                self.cli("--apply", "--profile", profile, op="sync")
                self.assertEqual((self.root / ".caf/profile.md").read_bytes(),
                                 (ROOT / f"profiles/{profile}.md").read_bytes())
        before = self.snapshot()
        self.cli("--profile", "../other", "--apply", op="sync", ok=False)
        self.assertEqual(before, self.snapshot())

    def test_sync_without_install_and_downgrade(self):
        self.cli("--apply", op="sync", ok=False)
        self.cli("--apply")
        state = json.loads((self.root / caf.STATE).read_bytes())
        state["version"] = "100.0.0"
        self.put(caf.STATE, json.dumps(state).encode())
        before = self.snapshot()
        self.cli("--apply", op="sync", ok=False)
        self.assertEqual(before, self.snapshot())

    def test_rollback_on_write_error(self):
        self.put("AGENTS.md", b"original")
        old_atomic = caf.atomic

        def fail(path, data, mode):
            if path.name == "fail":
                raise OSError("simulated write failure")
            old_atomic(path, data, mode)

        changes = {"AGENTS.md": (b"original", b"new"), "added": (None, b"added"), "fail": (None, b"x")}
        with patch.object(caf, "atomic", fail), self.assertRaises(OSError):
            caf.apply(self.root, changes)
        self.assertEqual((self.root / "AGENTS.md").read_bytes(), b"original")
        self.assertFalse((self.root / "added").exists())
        self.assertFalse((self.root / "fail").exists())

    def test_metadata_validation_fails_closed(self):
        original = caf.source
        for suffix in ("caf_design.toml", "SKILL.md", "openai.yaml", "scenarios.json"):
            with self.subTest(suffix=suffix):
                def corrupt(rel):
                    return "invalid" if rel.endswith(suffix) else original(rel)
                with patch.object(caf, "source", corrupt), self.assertRaises(ValueError):
                    caf.validate()

    def test_skill_menu_rejects_wrong_command_or_translation(self):
        original = caf.source
        path = f"{caf.SKILLS}/caf-ui-polish/agents/openai.yaml"
        for title in ("CAF · Görsel iyileştirme", "$caf-ui-audit · Görsel iyileştirme",
                      "$caf-ui-polish", "$caf-ui-polish · Hata giderme"):
            lines = original(path).splitlines()
            lines[1] = f'  display_name: "{title}"'
            with self.subTest(title=title), patch.object(
                caf, "source", lambda rel: "\n".join(lines) if rel == path else original(rel)
            ), self.assertRaisesRegex(ValueError, "menü adı geçersiz caf-ui-polish"):
                caf.validate()

    def test_automatic_delegation_rejects_missing_guards_and_wrong_agents(self):
        original = caf.source
        base = f"{caf.SKILLS}/caf-ui-polish"
        for file, term, replacement in (
            ("SKILL.md", "parent must spawn", "parent may suggest"),
            ("SKILL.md", "user opt-outs", ""),
            ("SKILL.md", "Subagents must not delegate further.", ""),
            ("SKILL.md", "caf_frontend", "caf_backend"),
            ("SKILL.md", "caf_qa", "caf_tester"),
            ("agents/openai.yaml", "Gerekli CAF alt ajanlarını çalıştır.", ""),
        ):
            path = f"{base}/{file}"
            changed = original(path).replace(term, replacement)
            with self.subTest(term=term), patch.object(
                caf, "source", lambda rel: changed if rel == path else original(rel)
            ), self.assertRaisesRegex(ValueError, "caf-ui-polish"):
                caf.validate()

    def test_incomplete_delivery_rules_rejected(self):
        source = caf.source
        standard = "standards/testing.md"
        incomplete = "\n".join(line for line in source(standard).splitlines() if not line.startswith("5. "))
        with patch.object(caf, "source", lambda rel: incomplete if rel == standard else source(rel)):
            with self.assertRaisesRegex(ValueError, "sekiz"):
                caf.validate()
        for path in ("templates/GLOBAL.md", "templates/AGENTS.md", "standards/testing.md",
                     f"{caf.SKILLS}/caf-feature/SKILL.md", "evals/scenarios.json"):
            with self.subTest(path=path):
                def omit_status(rel):
                    data = source(rel)
                    return data.replace("IMPLEMENTED BUT UNVERIFIED", "DONE") if rel == path else data
                with patch.object(caf, "source", omit_status), self.assertRaisesRegex(ValueError, "durum"):
                    caf.validate()
            if path == "evals/scenarios.json":
                continue
            for phrase in ("Ground the reason in observed facts", "exact uppercase status alone on the last line"):
                with self.subTest(path=path, phrase=phrase):
                    altered = source(path).replace(phrase, "")
                    with patch.object(caf, "source", lambda rel: altered if rel == path else source(rel)):
                        with self.assertRaisesRegex(ValueError, "Gerekçe"):
                            caf.validate()


class GlobalInstallation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        self.codex = self.home / ".codex"
        self.codex.mkdir()
        self.cfg = self.codex / "config.toml"
        self.cfg.write_bytes(b'model = "gpt-6.3-astra"\nmodel_reasoning_effort = "high"\n[mcp_servers.test]\ncommand = "example"\n')
        self.guide = self.codex / "AGENTS.md"
        self.guide.write_bytes(b"Disk and backup rules\r\n")
        self.state = self.home / caf.PERSONAL_STATE

    def run_global(self, *args, ok=True):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home), CODEX_HOME=str(self.codex), CAF_PYTHON=sys.executable)
        result = subprocess.run([*cli_command("global"), *args], cwd=self.home,
                                env=env, text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result.stdout

    def test_skill_menu_disabled_paths_are_scoped(self):
        config = self.cfg.read_bytes()
        skill = Path(caf.SKILLS) / "caf-debug/SKILL.md"
        for selector in (f'path = {json.dumps(str(self.home / skill))}', 'name = "caf-debug"'):
            self.cfg.write_bytes(config + f'[[skills.config]]\n{selector}\nenabled = false\n'.encode())
            self.run_global("--apply", ok=False)
            self.assertFalse(self.state.exists())
            self.assertFalse((self.home / skill).exists())

        other = self.home / "repo" / skill
        other.parent.mkdir(parents=True)
        other.write_bytes(b"project copy")
        scoped = config + f'[[skills.config]]\npath = {json.dumps(str(other))}\nenabled = false\n'.encode()
        self.cfg.write_bytes(scoped)
        self.run_global("--apply")
        self.assertEqual((self.home / skill).read_bytes(), (ROOT / skill).read_bytes())
        self.assertEqual(other.read_bytes(), b"project copy")
        self.assertEqual(self.cfg.read_bytes(), scoped)
        self.assertIn("Değişiklik yok", self.run_global("--dry-run"))

    def test_global_roundtrip(self):
        config = self.cfg.read_bytes()
        guide = self.guide.read_bytes()
        self.run_global()
        self.assertEqual(len(list(self.home.rglob("*"))), 3)
        self.run_global("--apply")
        check_delivery_rules(self, self.home, ".codex/AGENTS.md", ".codex/caf")
        self.assertTrue(self.guide.read_bytes().startswith(guide))
        self.assertEqual(self.cfg.read_bytes(), config)
        manifest = json.loads(self.state.read_bytes())
        backup = self.home / caf.BACKUPS / manifest["backup"]
        if os.name == "nt":
            result = subprocess.run([caf.caf_windows.SYSTEM / "icacls.exe", backup],
                                    capture_output=True, check=True)
            self.assertIn(b"(OI)(CI)(F)", result.stdout)
            self.assertNotIn(b"(I)", result.stdout)
        else:
            self.assertEqual(backup.stat().st_mode & 0o777, 0o700)
            self.assertEqual((backup / caf.CONFIG).stat().st_mode & 0o777, 0o600)
        self.assertEqual((backup / caf.CONFIG).read_bytes(), config)
        self.assertEqual((backup / ".codex/AGENTS.md").read_bytes(), guide)
        self.assertEqual(len(manifest["files"]), 37 if os.name == "nt" else 36)
        self.assertIn("Değişiklik yok", self.run_global("--apply"))
        self.assertEqual(len(list(backup.parent.iterdir())), 1)
        self.cfg.write_bytes(config + b"# new setting\n")
        self.run_global("--restore")
        self.assertTrue(self.state.exists())
        self.run_global("--restore", "--apply")
        self.assertEqual(self.guide.read_bytes(), guide)
        self.assertEqual(self.cfg.read_bytes(), config + b"# new setting\n")
        self.assertFalse(self.state.exists())
        self.assertFalse(any((self.home / f).exists() for f in manifest["files"]))

    def install_110(self):
        source = caf.source

        def old_source(rel):
            if rel == "templates/GLOBAL.md":
                return "Previous personal defaults"
            return source(rel)

        with patch.object(caf, "source", old_source):
            caf.personal_install(self.home, "1.1.0", True, False)
        self.assertEqual(len(json.loads(self.state.read_bytes())["files"]), 28)

    def test_global_init_upgrade_and_restore(self):
        original = self.guide.read_bytes()
        self.install_110()
        state = self.state.read_bytes()
        guide = self.guide.read_bytes()
        config = self.cfg.read_bytes()
        skill = self.home / caf.SKILLS / "caf-init"
        self.assertIn("caf-init", self.run_global("--dry-run"))
        self.assertFalse(skill.exists())
        self.assertEqual(self.state.read_bytes(), state)
        self.run_global("--apply")
        self.assertNotEqual(self.guide.read_bytes(), guide)
        for name in ("SKILL.md", "agents/openai.yaml"):
            self.assertEqual((skill / name).read_bytes(), (ROOT / caf.SKILLS / "caf-init" / name).read_bytes())
        self.assertIn("Değişiklik yok", self.run_global("--apply"))
        self.run_global("--restore", "--apply")
        self.assertEqual(self.state.read_bytes(), state)
        self.assertEqual(self.guide.read_bytes(), guide)
        self.assertFalse((skill / "SKILL.md").exists())
        self.assertFalse((skill / "agents/openai.yaml").exists())
        self.run_global("--restore", "--apply")
        self.assertEqual(self.guide.read_bytes(), original)
        self.assertEqual(self.cfg.read_bytes(), config)

    def test_global_init_upgrade_preserves_existing_skill(self):
        self.install_110()
        state = self.state.read_bytes()
        skill = self.home / caf.SKILLS / "caf-init" / "SKILL.md"
        skill.parent.mkdir()
        skill.write_bytes(b"local")
        self.run_global("--apply", ok=False)
        self.assertEqual(skill.read_bytes(), b"local")
        self.assertFalse((skill.parent / "agents").exists())
        self.assertEqual(self.state.read_bytes(), state)

    def test_global_init_upgrade_checks_legacy_backup(self):
        self.install_110()
        state = self.state.read_bytes()
        backup = self.home / caf.BACKUPS / json.loads(state)["backup"]
        (backup / ".codex/AGENTS.md").write_bytes(b"changed")
        self.run_global("--apply", ok=False)
        self.assertEqual(self.state.read_bytes(), state)
        self.assertFalse((self.home / caf.SKILLS / "caf-init").exists())

    def test_global_incomplete_manifest_rejected(self):
        self.run_global("--apply")
        state = json.loads(self.state.read_bytes())
        for name in ("SKILL.md", "agents/openai.yaml"):
            rel = f"{caf.SKILLS}/caf-init/{name}"
            del state["files"][rel]
            (self.home / rel).unlink()
        self.state.write_bytes(caf.encoded_json(state))
        self.run_global("--apply", ok=False)
        self.assertFalse((self.home / rel).exists())

    def test_151_personal_upgrade_collision_and_rollback(self):
        with redirect_stdout(StringIO()):
            caf.personal_install(self.home, "1.5.1", True, False)
        old = self.state.read_bytes()
        self.assertEqual(len(json.loads(old)["files"]), 34 if os.name == "nt" else 33)
        self.assertEqual(len(list((self.codex / "agents").glob("caf_*.toml"))), 6)
        config = self.cfg.read_bytes()
        local = self.home / ".codex/agents/caf_database.toml"
        local.write_bytes(b"custom")
        self.run_global("--apply", ok=False)
        self.assertEqual(local.read_bytes(), b"custom")
        self.assertEqual(self.state.read_bytes(), old)
        local.unlink()
        self.run_global("--apply")
        self.assertEqual(self.cfg.read_bytes(), config)
        for path in caf.SPECIALIST_FILES:
            self.assertEqual((self.home / path).read_bytes(), (ROOT / path).read_bytes())
        current = self.state.read_bytes()
        broken = json.loads(current)
        del broken["files"][".codex/agents/caf_database.toml"]
        self.state.write_bytes(caf.encoded_json(broken))
        self.run_global("--apply", ok=False)
        self.state.write_bytes(current)
        self.run_global("--restore", "--apply")
        self.assertEqual(self.state.read_bytes(), old)
        self.assertFalse(any((self.home / path).exists() for path in caf.SPECIALIST_FILES))

    def test_global_override_and_local_edits(self):
        override = self.codex / "AGENTS.override.md"
        override.write_bytes(b"custom")
        self.run_global("--apply")
        self.assertIn(caf.START, override.read_bytes())
        self.assertNotIn(caf.START, self.guide.read_bytes())
        override.write_bytes(override.read_bytes() + b"local")
        self.run_global("--restore", "--apply", ok=False)
        self.assertTrue(override.read_bytes().endswith(b"local"))
        agent = self.codex / "agents/caf_qa.toml"
        agent.write_bytes(b"custom")
        self.run_global("--apply", ok=False)
        self.assertEqual(agent.read_bytes(), b"custom")

    def test_global_backup_tampering(self):
        self.run_global("--apply")
        folder = self.home / caf.BACKUPS / json.loads(self.state.read_bytes())["backup"]
        (folder / ".codex/AGENTS.md").write_bytes(b"changed")
        self.run_global("--restore", "--apply", ok=False)
        self.assertTrue(self.state.exists())
        self.assertIn(caf.START, self.guide.read_bytes())

    def test_global_conflict(self):
        skill = self.home / ".agents/skills/caf-debug/SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_bytes(b"existing")
        self.run_global("--apply", ok=False)
        self.assertEqual(skill.read_bytes(), b"existing")
        self.assertFalse(self.state.exists())
        self.assertFalse((self.home / caf.BACKUPS).exists())

    def test_global_no_write_on_backup_failure(self):
        with patch.object(caf, "snapshot", side_effect=OSError("simulated")), self.assertRaises(OSError):
            caf.personal_install(self.home, "1.0.0", True, False)
        self.assertFalse(self.state.exists())
        self.assertNotIn(caf.START, self.guide.read_bytes())
        self.assertFalse((self.home / ".agents").exists())


if __name__ == "__main__":
    with redirect_stdout(StringIO()):
        unittest.main(verbosity=2)

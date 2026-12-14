"""Integration tests use temporary projects only."""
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


class Distribution(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / "örnek proje"
        self.root.mkdir()

    def cli(self, *flags, op="install", ok=True):
        p = subprocess.run([ROOT / "scripts" / (op + ".sh"), self.root, *flags],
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

    def test_installed_payload_and_noop(self):
        self.cli("--apply", "--profile", "pozitif-os")
        state = json.loads((self.root / caf.STATE).read_bytes())
        self.assertEqual(state["version"], (ROOT / "VERSION").read_text().strip())
        self.assertEqual(state["profile"], "pozitif-os")
        self.assertEqual(len(state["files"]), 29)
        self.assertEqual(len(list((self.root / caf.AGENTS).glob("*.toml"))), 6)
        self.assertEqual(len(list((self.root / caf.SKILLS).glob("*/SKILL.md"))), 7)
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

    def test_existing_files_not_adopted(self):
        self.put(".codex/agents/caf_qa.toml", b"original")
        before = self.snapshot()
        self.assertIn("caf_qa", self.cli("--apply", ok=False))
        self.assertEqual(before, self.snapshot())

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
        (self.root / ".agents").symlink_to(out, target_is_directory=True)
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


if __name__ == "__main__":
    unittest.main(verbosity=2)

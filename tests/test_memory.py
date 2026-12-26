"""Offline, disposable project tests for project-owned CAF memory."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Memory(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve() / "örnek çalışma"
        self.root.mkdir()

    def run_cli(self, *flags, op="memory", ok=True):
        command = [sys.executable, "-I", "-B", "-X", "utf8", ROOT / "scripts/caf.py", op,
                   self.root, *flags]
        result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def contents(self):
        return {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}

    def test_preview_and_no_overwrite(self):
        self.run_cli()
        self.run_cli("--dry-run")
        self.run_cli("--apply", "--check", ok=False)
        self.assertFalse(self.contents())
        for name in ["docs/CHANGELOG.md", "docs/ROADMAP.md", ".caf/profile.md", "PROJECT_BOOT.md",
                     "AGENTS.override.md", "AGENTS.md"]:
            path = self.root / name
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(b"Local rules\r\n")
        self.run_cli("--apply")
        self.assertFalse((self.root / "CHANGELOG.md").exists())
        self.assertEqual((self.root / "AGENTS.md").read_bytes(), b"Local rules\r\n")
        self.assertIn(b"Local rules\r\n", (self.root / "AGENTS.override.md").read_bytes())
        self.assertEqual((self.root / ".caf/profile.md").read_bytes(), b"Local rules\r\n")
        self.assertEqual((self.root / "PROJECT_BOOT.md").read_bytes(), b"Local rules\r\n")
        self.assertEqual((self.root / "docs/ROADMAP.md").read_bytes(), b"Local rules\r\n")
        before = self.contents()
        self.assertIn("Değişiklik yok", self.run_cli("--apply"))
        self.assertEqual(before, self.contents())

    def test_sync_keeps_handoff(self):
        self.run_cli("--apply", op="install")
        self.run_cli("--apply")
        handoff = self.root / ".caf/session-handoff.md"
        handoff.write_text("Yerel devir", encoding="utf-8")
        self.run_cli("--apply", "--profile", "mecra", op="sync")
        self.assertEqual(handoff.read_text(encoding="utf-8"), "Yerel devir")
        self.assertIn("PROJECT_BOOT.md", (self.root / "AGENTS.md").read_text(encoding="utf-8"))

    def test_unfilled_or_conflicting_evidence(self):
        self.run_cli("--check", ok=False)
        self.run_cli("--apply")
        self.run_cli("--check", ok=False)
        state = self.root / ".caf/current-state.md"
        handoff = self.root / ".caf/session-handoff.md"
        revision = "<!-- CAF:revision unversioned -->\n"
        handoff.write_text(revision + "Sonraki adım, kaydı karşılaştır.", encoding="utf-8")
        row = "| import | remote | reported | 2026-12-26 | Kullanıcı | Aktarım yapıldı. |\n"
        local = "| import | demo | verified | 2026-12-26 | Yerel kontrol | Demo açık. |\n"
        for invalid in (row + row, row.replace("reported", "done"), row.replace("12-26", "02-30"),
                        row.replace("Kullanıcı", ""), row.replace("remote", "")):
            state.write_text(revision + invalid, encoding="utf-8")
            self.run_cli("--check", ok=False)
        state.write_text(revision + row + local, encoding="utf-8")
        before = self.contents()
        self.assertIn("reported=1", self.run_cli("--check"))
        self.assertEqual(before, self.contents())
        handoff.write_text(revision.replace("unversioned", "a"*40) + "Farklı sürüm", encoding="utf-8")
        self.run_cli("--check", ok=False)

    @unittest.skipIf(os.name == "nt", "Windows links can require developer mode")
    def test_link_refused_before_writes(self):
        outside = self.root.parent / "outside"
        outside.mkdir()
        (self.root / ".caf").symlink_to(outside)
        self.run_cli("--apply", ok=False)
        self.assertFalse(self.contents())
        self.assertFalse(list(outside.iterdir()))

    def test_ambiguous_sources_and_broken_markers_abort(self):
        (self.root / "docs").mkdir()
        second = self.root / "docs/CHANGELOG.md"
        second.write_bytes(b"second")
        (self.root / "CHANGELOG.md").write_bytes(b"first")
        before = self.contents()
        self.run_cli("--apply", ok=False)
        self.assertEqual(self.contents(), before)
        second.unlink()
        (self.root / "AGENTS.md").write_bytes(b"<!-- CAF:BEGIN -->")
        before = self.contents()
        self.run_cli("--apply", ok=False)
        self.assertEqual(self.contents(), before)

    def test_stale_branch_and_nonexistent_revision(self):
        # Use a real, isolated local Git history without any network or user repository edits.
        # The updater runs validation with only HTTPS transport allowed and a shallow checkout.
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                   GIT_ALLOW_PROTOCOL="https", GIT_TERMINAL_PROMPT="0")

        def git(*args):
            return subprocess.check_output(["git", "-c", "user.name=CAF Test", "-c",
                                            "user.email=caf@example.invalid", *args],
                                           cwd=self.root, env=env).decode().strip()

        git("init", "--quiet", "--template=")
        self.run_cli("--apply")
        for value in ("first", "second"):
            (self.root / "example.txt").write_text(value, encoding="utf-8")
            git("add", "--", "example.txt")
            git("commit", "-qm", value, "--no-gpg-sign")
        current, previous = git("rev-list", "--max-count=2", "HEAD").splitlines()
        cases = [("0"*40, False), ("unversioned", False), (current, True), (previous, False)]
        for rev, ok in cases:
            marker = f"<!-- CAF:revision {rev} -->\n"
            (self.root / ".caf/current-state.md").write_text(
                marker + "| check | demo | pending | 2026-12-26 | test | incele |\n", encoding="utf-8")
            (self.root / ".caf/session-handoff.md").write_text(marker + "Açık test", encoding="utf-8")
            self.run_cli("--check", ok=ok)

    def test_managed_block_and_profile_preserved(self):
        self.run_cli("--apply", op="install")
        before = self.contents()
        self.run_cli("--apply")
        for key, value in before.items():
            self.assertEqual(value, self.contents()[key], key)


if __name__ == "__main__":
    unittest.main()

"""Network-free tests. No user services or real Codex files are modified."""
from contextlib import redirect_stdout
from io import StringIO
import importlib.util
import json
import os
from pathlib import Path
import plistlib
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"scripts/{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


caf = load("caf")
client = load("update")
SHA = "d" * 40


class Releases(unittest.TestCase):
    def setUp(self):
        self.release = dict(tag_name="v1.4.1", draft=False, prerelease=False,
                            published_at="2026-12-18", body=f"Notes\nCAF-Commit: {SHA}\n")
        self.ref = dict(ref="refs/tags/v1.4.1", object=dict(type="commit", sha=SHA))
        self.run_data = dict(head_repository={"id": client.REPO_ID}, head_sha=SHA, event="push",
                             head_branch="main", path=client.WORKFLOW, status="completed",
                             conclusion="success", id=43)
        self.jobs = [dict(name=name, head_sha=SHA, conclusion="success") for name in client.JOBS]

    def attempt(self):
        with patch.object(client, "api", side_effect=[self.release, self.ref,
                          {"workflow_runs": [self.run_data]}, {"jobs": self.jobs}]):
            return client.candidate("1.3.0")

    def test_stable_release_and_no_downgrade(self):
        self.assertEqual(self.attempt(), ("v1.4.1", SHA))
        for tag in ("v1.3.0", "v1.2.9"):
            self.release["tag_name"] = tag
            self.assertIsNone(self.attempt())

    def test_major_and_unstable_are_not_automatic(self):
        for tag in ("v2.0.0", "v1.4.1-beta", "v01.4.1", "main", "v1.4.1/other"):
            self.release["tag_name"] = tag
            with self.subTest(tag=tag), self.assertRaises(client.Stop):
                self.attempt()

    def test_mismatched_release_or_ci(self):
        for obj, attr, value in [
            (self.release, "prerelease", True), (self.release, "draft", True),
            (self.release, "body", "CAF-Commit: " + "a"*40),
            (self.ref["object"], "type", "tag"), (self.ref, "ref", "refs/tags/v1.4.2"),
            (self.run_data, "head_sha", "e"*40), (self.run_data, "head_branch", "test"),
            (self.run_data, "head_repository", {"id": 1}), (self.run_data, "event", "pull_request"),
            (self.run_data, "conclusion", "failure"), (self.run_data, "status", "in_progress"),
            (self.jobs[0], "conclusion", "skipped"), (self.jobs[0], "head_sha", "e"*40),
        ]:
            with self.subTest(attr=attr), patch.dict(obj, {attr: value}), self.assertRaises(client.Stop):
                self.attempt()
        self.jobs = [j for j in self.jobs if "windows" not in j["name"]]
        with self.assertRaises(client.Stop):
            self.attempt()

    def test_no_ci_evidence(self):
        with patch.object(client, "api", side_effect=[self.release, self.ref, {"workflow_runs": []}]):
            with self.assertRaises(client.Stop):
                client.candidate("1.3.0")

    def test_changed_tag_blocks_checkout(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(client, "run", return_value=subprocess.CompletedProcess([], 0, b"wrong")) as git:
                with self.assertRaises(client.Stop):
                    client.checkout(Path(tmp), "v1.4.1", SHA)
                self.assertEqual(len(git.call_args_list), 3)

    def test_bootstrap_requires_matching_clean_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "VERSION").write_text("1.4.1\n")
            for head, dirty in [(SHA, ""), ("a"*40, ""), (SHA, " M scripts/update.py")]:
                replies = [self.release, self.ref, {"workflow_runs": [self.run_data]}, {"jobs": self.jobs}]
                git = [subprocess.CompletedProcess([], 0, s.encode()) for s in (head, dirty)]
                with patch.object(client, "api", side_effect=replies), patch.object(client, "run", side_effect=git):
                    if head == SHA and not dirty:
                        client.verify_source(root)
                    else:
                        with self.assertRaises(client.Stop):
                            client.verify_source(root)


class Installation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve() / "demo project"
        (self.home / ".codex").mkdir(parents=True)
        (self.home / caf.CONFIG).write_text("# preserve\n")
        (self.home / ".codex/AGENTS.md").write_text("project rules\n")
        self.state = self.home / caf.PERSONAL_STATE
        self.version = caf.validate()

    def files(self):
        return {p.relative_to(self.home): p.read_bytes() for p in self.home.rglob("*")
                if p.is_file() and "caf-backups" not in p.parts}

    def install(self, version=None):
        caf.personal_install(self.home, version or self.version, True, False)

    def test_130_to_current(self):
        self.install("1.3.0")
        before = self.files()
        self.install()
        self.assertEqual(client.installed(self.home), self.version)
        caf.personal_install(self.home, self.version, True, True)
        self.assertEqual(before, self.files())

    def test_140_delivery_rules_and_restore(self):
        source = caf.source

        def old_source(path):
            if path in ("templates/GLOBAL.md", "standards/testing.md", ".agents/skills/caf-feature/SKILL.md"):
                return "Earlier delivery instructions"
            return source(path)

        with patch.object(caf, "source", old_source):
            self.install("1.4.0")
        before = self.files()
        self.install()
        self.assertEqual(client.installed(self.home), self.version)
        for path in (".codex/AGENTS.md", ".codex/caf/standards/testing.md", ".agents/skills/caf-feature/SKILL.md"):
            text = (self.home / path).read_text(encoding="utf-8")
            for status in caf.TASK_STATUSES:
                self.assertIn(status, text)
        self.assertEqual((self.home / caf.CONFIG).read_bytes(), before[Path(caf.CONFIG)])
        caf.personal_install(self.home, self.version, True, True)
        self.assertEqual(before, self.files())

    def test_150_already_patched_upgrade_and_restore(self):
        # A locally patched 1.5.0 can already have the entire new payload.
        self.install("1.5.0")
        before = self.files()
        self.install()
        self.assertEqual(client.installed(self.home), self.version)
        after = self.files()
        self.assertEqual(set(after), set(before))
        self.assertEqual({p for p in before if before[p] != after[p]}, {Path(caf.PERSONAL_STATE)})
        self.install()
        self.assertEqual(after, self.files())
        caf.personal_install(self.home, self.version, True, True)
        self.assertEqual(before, self.files())

    def test_windows_schedule_and_conflict(self):
        self.install()
        with patch.object(sys, "platform", "win32"), patch.object(client, "caf_windows", create=True) as win:
            win.linked.return_value = False
            win.schedule.side_effect = [True, True, True, False, False, OSError("conflict")]
            self.assertIn("etkin", client.schedule(self.home, "enable"))
            self.assertIn("etkin", client.schedule(self.home, "status"))
            self.assertIn("kapalı", client.schedule(self.home, "disable"))
            with self.assertRaises(client.Stop):
                client.schedule(self.home, "enable")

    def test_120_upgrade_restore_and_noop(self):
        self.install("1.2.0")
        before = self.files()
        self.assertEqual(len(json.loads(self.state.read_bytes())["files"]), 30)
        self.install()
        self.assertEqual(client.installed(self.home), self.version)
        self.assertIn("caf-update", (self.home / ".agents/skills/caf-update/SKILL.md").read_text())
        current = self.files()
        self.install()
        self.assertEqual(current, self.files())
        caf.personal_install(self.home, self.version, True, True)
        self.assertEqual(before, self.files())

    def test_post_write_check_rolls_back_every_change(self):
        self.install("1.2.0")
        before = self.files()
        original = caf.previous_files

        def fail(home, state, paths):
            if state["version"] == self.version:
                raise ValueError("post-install failure")
            return original(home, state, paths)
        with patch.object(caf, "previous_files", fail), self.assertRaisesRegex(ValueError, "post-install"):
            self.install()
        self.assertEqual(before, self.files())

    def test_local_edit_protected_before_download(self):
        self.install()
        (self.home / client.CLIENT).write_text("local change")
        before = self.files()
        with patch.object(client, "api") as api, self.assertRaises(client.Stop):
            client.update(self.home, True)
        api.assert_not_called()
        self.assertEqual(before, self.files())

    def test_failed_candidate_tests_block_application(self):
        self.install("1.4.0")
        before = self.files()
        with patch.object(client, "candidate", return_value=("v" + self.version, SHA)), \
                patch.object(client, "checkout"), \
                patch.object(client, "run", side_effect=client.Stop("failure")) as command, \
                self.assertRaises(client.Stop):
            client.update(self.home, True)
        command.assert_called_once()
        self.assertEqual(before, self.files())

    def test_release_preview_apply_and_recheck(self):
        self.install("1.4.0")
        before = self.files()
        original = client.run

        def checkout(root, tag, sha):
            for folder in ("scripts", ".agents/skills", ".codex/agents", "profiles",
                           "templates", "evals", "standards"):
                shutil.copytree(ROOT / folder, root / folder)
            shutil.copyfile(ROOT / "AGENTS.md", root / "AGENTS.md")
            (root / "VERSION").write_text(tag[1:] + "\n")
            with (root / "scripts/update.py").open("a") as f:
                f.write("# next release\n")

        def run(command, **options):
            if command[-1] == "validate":  # Avoid recursively starting this suite.
                self.assertNotEqual(options["env"]["HOME"], str(self.home))
                return
            return original(command, **options)

        with patch.object(client, "candidate", side_effect=[("v" + self.version, SHA)]*2 + [None]), \
                patch.object(client, "checkout", checkout), patch.object(client, "run", run):
            client.update(self.home, False)
            self.assertEqual(before, self.files())
            client.update(self.home, True)
            self.assertEqual(client.installed(self.home), self.version)
            self.assertTrue((self.home / client.CLIENT).read_text().endswith("# next release\n"))
            upgraded = self.files()
            client.update(self.home, True)
            self.assertEqual(upgraded, self.files())

    def test_schedules_and_disable(self):
        self.install()
        for platform in ("linux", "darwin"):
            with self.subTest(platform=platform), patch.object(sys, "platform", platform), \
                    patch.dict(os.environ, {"XDG_CONFIG_HOME": ""}), \
                    patch.object(client, "manager", side_effect=[False, True, True, True, True, True, True]):
                client.schedule(self.home, "enable")
                files = client.schedules(self.home)
                if platform == "darwin":
                    settings = plistlib.loads(next(iter(files)).read_bytes())
                    self.assertEqual(settings["StartInterval"], 21600)
                    self.assertTrue(settings["RunAtLoad"])
                    self.assertEqual(settings["ProgramArguments"][-2:], [str(self.home / client.CLIENT), "auto"])
                else:
                    service, timer = files
                    self.assertIn("OnUnitActiveSec=21600s", timer.read_text())
                    self.assertIn("OnStartupSec=", timer.read_text())
                    escaped = str(self.home / client.CLIENT).replace("\\", "\\\\")
                    self.assertIn(f'"{escaped}"', service.read_text())
                client.schedule(self.home, "enable")
                client.schedule(self.home, "disable")
                self.assertFalse(any(p.exists() for p in files))

    def test_schedule_registration_failure_and_local_conflict(self):
        self.install()
        with patch.object(sys, "platform", "darwin"), patch.object(client, "manager",
                side_effect=[False, client.Stop("failed")]):
            path = next(iter(client.schedules(self.home)))
            with self.assertRaises(client.Stop):
                client.schedule(self.home, "enable")
            self.assertFalse(path.exists())
            path.write_bytes(b"local")
            for action in ("enable", "disable"):
                with self.assertRaises(client.Stop):
                    client.schedule(self.home, action)
                self.assertEqual(path.read_bytes(), b"local")

    def test_network_failure_and_private_log_rotation(self):
        self.install()
        with patch.object(client.urllib.request, "build_opener") as opener:
            opener.return_value.open.side_effect = TimeoutError("sensitive diagnostics")
            with self.assertRaises(client.Stop) as exc:
                client.api("releases/latest")
            self.assertNotIn("sensitive", str(exc.exception))
        log = self.home / ".codex/caf/update.log"
        log.write_text("eski\n" * 15000)
        client.history(self.home, "yeni")
        self.assertLess(log.stat().st_size, 65536)
        self.assertTrue(log.read_text().endswith("yeni\n"))

    def test_offline_and_lock(self):
        self.install()
        with patch.dict(os.environ, {"HOME": str(self.home), "USERPROFILE": str(self.home), "CODEX_HOME": str(self.home / ".codex")}), \
                patch.object(sys, "argv", ["update.py", "auto"]), \
                patch.object(client, "api", side_effect=client.Stop("GitHub offline")) as api:
            with client.update_lock(self.home / ".codex/caf"), self.assertRaises(client.Stop):
                client.main()
            api.assert_not_called()
            with self.assertRaises(client.Stop):
                client.main()
            log = self.home / ".codex/caf/update.log"
            self.assertIn("GitHub offline", log.read_text())
            if os.name != "nt":
                self.assertEqual(log.stat().st_mode & 0o777, 0o600)
            self.assertEqual(client.installed(self.home), self.version)


if __name__ == "__main__":
    with redirect_stdout(StringIO()):
        unittest.main(verbosity=2)

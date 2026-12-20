"""Public synthetic fixtures. Never point the installer at a real profile."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import install


class InstallTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.target = self.root / "host" / "skills"
        self.source = self.root / "source"
        self.skill = self.make(self.source, "demo", "new")
        self.old = self.make(self.target, "demo", "edited")
        self.args = ["--target", str(self.target), "--packs", "core"]
        environment = patch.object(install, "detect_environment", return_value=dict(
            python="3", node=None, neo_running=False, pymupdf=False))
        environment.start()
        self.addCleanup(environment.stop)
        packs = patch.dict(install.PACKS["core"], {"dir": self.source})
        packs.start()
        self.addCleanup(packs.stop)

    def make(self, parent, name, text):
        folder = parent / name
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text(f"---\nname: {name}\ndescription: Example\n---\n{text}", encoding="utf-8")
        return folder

    def cli(self, *args):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return install.main(list(args))

    def test_yes_does_not_overwrite_customizations(self):
        before = (self.old / "SKILL.md").read_bytes()
        self.assertNotEqual(0, self.cli(*self.args, "--yes"))
        self.assertEqual(before, (self.old / "SKILL.md").read_bytes())

    def put(self):
        self.assertEqual(0, self.cli(*self.args, "--replace", "demo"))
        return next(self.target.parent.glob(".skillspindle-backups/*/install_manifest.json"))

    def test_rollback_preserves_edits_and_preflights_entire_batch(self):
        self.make(self.source, "extra", "additional")
        manifest = self.put()
        (self.old / "local.txt").write_text("keep")
        self.assertNotEqual(0, self.cli("--uninstall", str(manifest)))
        self.assertTrue((self.target / "extra").exists())
        self.assertTrue((self.old / "local.txt").exists())

    def test_missing_backup_never_retires_live_copy(self):
        path = self.put()
        (path.parent / "old/demo").rename(path.parent / "missing")
        self.assertNotEqual(0, self.cli("--uninstall", str(path)))
        self.assertIn("new", (self.old / "SKILL.md").read_text())

    def test_rollback_dry_run_and_repeat(self):
        self.make(self.source, "extra", "additional")
        path = self.put()
        self.assertEqual(0, self.cli("--uninstall", str(path), "--dry-run"))
        self.assertTrue((self.target / "extra").exists())
        for _ in range(2):
            self.assertEqual(0, self.cli("--uninstall", str(path)))
            self.assertIn("edited", (self.old / "SKILL.md").read_text())
            self.assertFalse((self.target / "extra").exists())

    def test_failed_swap_recovers_prior_entries(self):
        from scripts import transactions as tx
        self.make(self.source, "extra", "additional")
        rename = Path.rename

        def fail_one(src, dst):
            if src.parent.name == "new" and src.name == "extra":
                raise OSError("simulated interruption")
            return rename(src, dst)

        with patch.object(Path, "rename", fail_one), self.assertRaises(OSError):
            tx.apply([tx.Source(self.skill, "core"), tx.Source(self.source / "extra", "external")],
                     self.target, ["demo"])
        self.assertIn("edited", (self.old / "SKILL.md").read_text())
        self.assertFalse((self.target / "extra").exists())

    def test_interrupted_between_moves(self):
        path = self.put()
        self.old.rename(path.parent / "new/demo")
        self.assertEqual(0, self.cli("--uninstall", str(path)))
        self.assertIn("edited", (self.old / "SKILL.md").read_text())

    def test_duplicate_or_escaping_plan_rejected(self):
        self.assertNotEqual(0, self.cli(*self.args, "--packs", "core,core", "--replace", "demo"))
        path = self.put()
        data = json.loads(path.read_text())
        data["skills"][0]["name"] = "../outside"
        path.write_text(json.dumps(data))
        self.assertNotEqual(0, self.cli("--uninstall", str(path)))
        self.assertIn("new", (self.old / "SKILL.md").read_text())

    def test_bundled_and_upstream_share_a_manifest(self):
        import subprocess
        checkout = self.target.parent / ".skillspindle-upstream/sample"
        self.make(checkout / "skills", "widget", "external")
        self.make(self.target, "widget", "prior")
        def git(*args):
            return subprocess.check_output(["git", "-C", str(checkout), *args], text=True).strip()
        git("init", "-q")
        git("remote", "add", "origin", "https://example.org/sample.git")
        git("add", "skills")
        git("-c", "user.name=Test", "-c", "user.email=test@example.org",
            "-c", "commit.gpgsign=false", "commit", "-qm", "Fixture")
        sha = git("rev-parse", "HEAD")
        pack = dict(repo="https://example.org/sample.git", skill_globs=["skills/*/SKILL.md"])
        args = [*self.args, "--clone-upstream", "sample", "--install-upstream",
                "--replace", "demo", "--replace", "widget", "--pin"]
        with patch.dict(install.UPSTREAM_PACKS, {"sample": pack}):
            self.assertNotEqual(0, self.cli(*args, "sample=" + "0" * 40))
            self.assertEqual(0, self.cli(*args, "sample=" + sha))
        path = next(self.target.parent.glob(".skillspindle-backups/*/install_manifest.json"))
        self.assertEqual([s["revision"] for s in json.loads(path.read_text())["skills"]], ["", sha])
        self.assertEqual(0, self.cli("--uninstall", str(path)))
        self.assertIn("prior", (self.target / "widget/SKILL.md").read_text())

    def test_no_implicit_packs_and_repeat_skips(self):
        env = dict(node=None, python="3", neo_running=True, pymupdf=False)
        target = self.root / "clean"
        with patch.object(install, "detect_environment", return_value=env):
            self.assertEqual(0, self.cli("--target", str(target), "--yes", "--dry-run"))
            self.assertFalse(target.exists())
            for _ in range(2):
                self.assertEqual(0, self.cli("--target", str(target), "--yes"))
            self.assertEqual(["demo"], [p.name for p in target.iterdir()])
            self.assertEqual(1, len(list(target.parent.glob(".skillspindle-backups/*"))))

    def test_doctor_reports_disk_policy_without_installing(self):
        adapter = self.old / "agents"
        adapter.mkdir()
        (adapter / "openai.yaml").write_text("policy:\n  allow_implicit_invocation: false\n")
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = install.main(["--target", str(self.target), "--doctor", "--json"])
        self.assertEqual(0, code)
        report = json.loads(output.getvalue())
        self.assertEqual(report["skills"][0]["invocation"], "manual-only")
        self.assertFalse((self.target.parent / ".skillspindle-backups").exists())

    def test_named_replace_cannot_silently_relax_manual_policy(self):
        adapter = self.old / "agents"
        adapter.mkdir()
        (adapter / "openai.yaml").write_text("policy:\n  allow_implicit_invocation: false\n")
        self.assertNotEqual(0, self.cli(*self.args, "--replace", "demo"))
        self.assertTrue((adapter / "openai.yaml").exists())

    def test_doctor_detects_conflicts_between_explicit_roots(self):
        import runpy
        doctor = runpy.run_path(str(install.REPO_ROOT / "skills/task-skill-router/scripts/doctor.py"))
        adapter = self.old / "agents"
        adapter.mkdir()
        (adapter / "openai.yaml").write_text("policy:\n  allow_implicit_invocation: false\n")
        report = doctor["inventory"]([self.source, self.target, self.target])
        self.assertEqual(report["distinct"], 1)
        self.assertEqual(len(report["skills"]), 2)
        self.assertEqual(report["duplicates"], {"demo": "policy conflict"})

    def test_invalid_target_skill_and_incomplete_install(self):
        (self.old / "SKILL.md").rename(self.old / "unrelated")
        self.assertNotEqual(0, self.cli(*self.args, "--replace", "demo"))
        self.assertTrue((self.old / "unrelated").exists())

    def test_keep_bundled_tdd_when_extended_pack_also_provides_it(self):
        self.make(self.source, "tdd", "bundled")
        extra = self.make(self.root / "external", "tdd", "external")
        with patch.object(install, "upstream_sources", return_value=[
                install.tx.Source(extra, "mattpocock-skills", "a"*40)]):
            self.assertEqual(0, self.cli(*self.args, "--replace", "demo",
                                         "--clone-upstream", "mattpocock-skills", "--install-upstream"))
        self.assertIn("bundled", (self.target / "tdd/SKILL.md").read_text())

    def test_unrecognized_policy_cannot_be_replaced(self):
        adapter = self.old / "agents"
        adapter.mkdir()
        (adapter / "openai.yaml").write_text("policy: {allow_implicit_invocation: false}\n")
        self.assertNotEqual(0, self.cli(*self.args, "--replace", "demo"))
        self.assertTrue((adapter / "openai.yaml").is_file())

    def test_legacy_manifest_refused(self):
        path = self.put()
        path.write_text(json.dumps({"skills": ["demo"]}))
        self.assertNotEqual(0, self.cli("--uninstall", str(path)))
        self.assertIn("new", (self.old / "SKILL.md").read_text())

    def test_all_packs_reinstall_and_rollback(self):
        target = self.root / "sandbox" / "skills"
        args = ["--target", str(target), "--packs", ",".join(install.PACKS)]
        with patch.dict(install.PACKS["core"], {"dir": install.REPO_ROOT / "skills"}):
            self.assertEqual(0, self.cli(*args, "--dry-run"))
            self.assertFalse(target.parent.exists())
            self.assertEqual(0, self.cli(*args))
            self.assertEqual(len(list(target.glob("*/SKILL.md"))), 44)
            self.assertEqual(0, self.cli(*args))
            manifest, = target.parent.glob(".skillspindle-backups/*/install_manifest.json")
            self.assertEqual(0, self.cli("--uninstall", str(manifest)))
            self.assertEqual([], list(target.iterdir()))

    def test_restore_through_equivalent_parent_path(self):
        manifest = self.put()
        alias = self.target / ".." / manifest.relative_to(self.target.parent)
        self.assertTrue(alias.samefile(manifest))
        self.assertEqual(0, self.cli("--uninstall", str(alias)))
        self.assertIn("edited", (self.old / "SKILL.md").read_text())

    def test_wrong_backup_parent_rejected(self):
        import shutil
        manifest = self.put()
        other = self.root / "other" / ".skillspindle-backups" / manifest.parent.name
        shutil.copytree(manifest.parent, other)
        self.assertNotEqual(0, self.cli("--uninstall", str(other / manifest.name)))
        self.assertIn("new", (self.old / "SKILL.md").read_text())

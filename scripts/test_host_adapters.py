"""Offline adapter/link tests, no AI calls or customer project installation."""
import copy
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from build_host_context import ROOT, collect_markdown, render_context, write_context
from install_skills import SKILLS, plan_install, create_link


class NativeHostTests(unittest.TestCase):
    def setUp(self):
        # Keep isolated temp paths; do not recursively delete computed Windows directories.
        self.project = Path(tempfile.mkdtemp(prefix="lifecycle-native-test-"))

    def test_all_hosts_have_expected_destinations_and_preview_has_no_writes(self):
        for host, folders in {"codex": {".agents"}, "claude": {".claude"},
                              "opencode": {".opencode"}, "gemini": {".gemini"},
                              "both": {".agents", ".claude"},
                              "all": {".agents", ".claude", ".opencode", ".gemini"}}.items():
            with self.subTest(host=host):
                plan = plan_install(ROOT, self.project, host)
                self.assertEqual(len(plan), 11 * len(folders))
                self.assertEqual({Path(e["destination"]).relative_to(self.project).parts[0] for e in plan}, folders)
                self.assertTrue(all(e["action"] == "create_link" for e in plan))
        self.assertEqual(list(self.project.iterdir()), [])

    def test_real_new_host_links_are_idempotent_with_spaces_and_unicode(self):
        for host in ("opencode", "gemini"):
            project = self.project / (host + " project \u0111\u00edch")
            project.mkdir()
            first = plan_install(ROOT, project, host)[0]
            destination = Path(first["destination"])
            create_link(Path(first["source"]), destination)
            self.assertEqual(destination.resolve(), Path(first["source"]).resolve())
            again = plan_install(ROOT, project, host)
            self.assertEqual(again[0]["action"], "already_linked")
            self.assertTrue((destination / "SKILL.md").is_file())

    def test_collision_preflight_never_overwrites_or_partially_installs(self):
        collision = self.project / ".opencode" / "skills" / SKILLS[-1]
        collision.mkdir(parents=True)
        marker = collision / "user.txt"
        marker.write_text("keep", encoding="utf-8")
        with self.assertRaises(ValueError):
            plan_install(ROOT, self.project, "opencode")
        self.assertEqual(marker.read_text(encoding="utf-8"), "keep")
        self.assertFalse((collision.parent / SKILLS[0]).exists())

    def test_linked_destination_parent_and_non_native_host_rejected(self):
        elsewhere = self.project / "elsewhere"
        elsewhere.mkdir()
        create_link(elsewhere, self.project / ".gemini")
        with self.assertRaises(ValueError):
            plan_install(ROOT, self.project, "gemini")
        for host in ("ollama", "aider", "invented"):
            with self.assertRaises(ValueError):
                plan_install(ROOT, self.project, host)

    def test_cli_preview_leaves_project_untouched(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts/install_skills.py"),
                                 "--project", str(self.project), "--host", "all"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(list(self.project.iterdir()), [])


class ContextTests(unittest.TestCase):
    def setUp(self):
        self.temp = Path(tempfile.mkdtemp(prefix="lifecycle-context-test-"))

    def test_every_stage_bundles_only_its_own_skill_and_resolves_references(self):
        for skill in SKILLS:
            with self.subTest(skill=skill):
                docs = collect_markdown(ROOT, skill)
                names = [name for name, _ in docs]
                self.assertEqual(names[0], skill + "/SKILL.md")
                self.assertEqual(len(names), len(set(names)))
                self.assertEqual([name for name in names if name.endswith("/SKILL.md")], [skill + "/SKILL.md"])
                self.assertIn("software-lifecycle/references/progression-and-excel.md", names)
                if skill in {"software-architecture", "software-detail-design", "software-coding"}:
                    self.assertIn("software-lifecycle/references/engineering-coding-standards.md", names)
                self.assertNotIn("software-lifecycle/references/multi-host-guide.md", names)
                output = self.temp / (skill + ".md")
                write_context(ROOT, skill, output)
                with output.open(encoding="utf-8") as stream:
                    text = stream.read()
                self.assertIn("SOURCE: " + names[0], text)
                self.assertIn("Ollama", text)

    def test_overwrite_protection_and_explicit_refresh(self):
        path = self.temp / "generated.md"
        path.write_text("old", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            write_context(ROOT, "software-coding", path)
        self.assertEqual(path.read_text(), "old")
        write_context(ROOT, "software-coding", path, replace=True)
        self.assertTrue(path.read_text(encoding="utf-8").startswith("# Portable"))

    def test_cannot_replace_authoritative_skill_or_write_non_markdown(self):
        entry = ROOT / "software-coding/SKILL.md"
        before = entry.read_bytes()
        with self.assertRaises(ValueError):
            write_context(ROOT, "software-coding", entry, replace=True)
        self.assertEqual(entry.read_bytes(), before)
        with self.assertRaises(ValueError):
            write_context(ROOT, "software-coding", self.temp / "state.json")

    def fixture_root(self):
        entry = self.temp / "software-coding/SKILL.md"
        entry.parent.mkdir()
        entry.write_text("# Test", encoding="utf-8")
        refs = self.temp / "software-lifecycle/references"
        refs.mkdir(parents=True)
        for name in ("stage-execution.md", "state-and-approvals.md", "stage-contracts.md", "progression-and-excel.md"):
            (refs / name).write_text("# Fixture", encoding="utf-8")
        return entry

    def test_cycle_is_deduplicated_and_external_urls_are_not_fetched(self):
        entry = self.fixture_root()
        entry.write_text("[self](SKILL.md) [external](https://example.invalid/doc.md)", encoding="utf-8")
        docs = collect_markdown(self.temp, "software-coding")
        self.assertEqual(len(docs), 5)

    def test_missing_reference_preserves_existing_output(self):
        entry = self.fixture_root()
        entry.write_text("[missing](references/not-found.md)", encoding="utf-8")
        output = self.temp / "generated.md"
        output.write_text("keep", encoding="utf-8")
        with self.assertRaises(ValueError):
            write_context(self.temp, "software-coding", output, replace=True)
        self.assertEqual(output.read_text(), "keep")

    def test_path_escape_rejected_before_writing(self):
        entry = self.fixture_root()
        entry.write_text("[escape](../../outside.md)", encoding="utf-8")
        with self.assertRaises(ValueError):
            collect_markdown(self.temp, "software-coding")

    def test_cli_export_has_ascii_machine_output_and_utf8_document(self):
        output = self.temp / "context \u0111\u00edch.md"
        result = subprocess.run([sys.executable, str(ROOT / "scripts/build_host_context.py"),
                                 "--skill", "software-coding", "--output", str(output)],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(output.is_file())
        self.assertIn("software-coding", result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)

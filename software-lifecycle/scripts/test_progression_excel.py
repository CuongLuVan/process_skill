"""Policy boundary and real OOXML package tests; fixtures are not project results."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from progression import STAGES, evaluate
from export_excel_report import export_workbook, NS, REL, PKG, TYPES


def clean(stage="requirement"):
    return {
        "schema_version": 1, "project_id": "test-fixture-only", "run_id": "run-fixture-1",
        "generated_at": "fixture-time-not-real-run", "summary": "Dữ liệu kiểm thử — không phải dự án thật",
        "stage": stage, "version": 1, "stage_status": "awaiting_approval",
        "execution_mode": "pipeline", "progression_policy": "stop_on_issue", "operation_mode": "execute",
        "baseline_valid": True, "output_ready": True, "confirmation_required": False,
        "policy_authorization": {"reference": "fixture-chat", "evidence": "fixture-authorization"},
        "human_confirmation": {}, "checks": [{"id": "C1", "name": "fixture-check", "required": True,
          "status": "PASS", "evidence": "fixture/evidence.txt", "reason": ""}],
        "issues": [], "artifacts": [], "traceability": [],
    }


def issue(status="open", severity="Minor"):
    return {"id": "I1", "title": "Cần xác nhận dữ liệu", "severity": severity, "status": status,
            "evidence": "fixture/source.md", "impact": "Chưa xác định", "recommendation": "Hỏi người dùng",
            "resolution": ""}


class PolicyTests(unittest.TestCase):
    def test_clean_chain_recommends_exact_next_stage(self):
        for position, stage in enumerate(STAGES[:-2]):
            with self.subTest(stage=stage):
                r = clean(stage)
                before = copy.deepcopy(r)
                d = evaluate(r)
                self.assertEqual((d["action"], d["next_stage"], d["basis"]),
                                 ("CONTINUE", STAGES[position + 1], "policy_auto"))
                self.assertEqual(r, before)

    def test_all_unresolved_severities_stop(self):
        for severity in ("Critical", "Major", "Minor", "Observation", "Question"):
            for status in ("open", "needs_clarification", "accepted_exception"):
                r = clean()
                r["issues"] = [issue(status, severity)]
                self.assertEqual(evaluate(r)["action"], "STOP_ISSUES")

    def test_closed_issue_needs_resolution_and_evidence(self):
        for status in ("resolved", "not_reproduced"):
            r = clean()
            r["issues"] = [issue(status)]
            self.assertEqual(evaluate(r)["action"], "STOP_ISSUES")
            r["issues"][0]["resolution"] = "fixture: verified against source"
            self.assertEqual(evaluate(r)["action"], "CONTINUE")
            r["issues"][0]["evidence"] = ""
            self.assertEqual(evaluate(r)["action"], "STOP_ISSUES")

    def test_missing_baseline_output_checks_or_authorization_stops(self):
        for key, value in (("baseline_valid", False), ("output_ready", False),
                           ("checks", []), ("policy_authorization", {})):
            r = clean()
            r[key] = value
            self.assertEqual(evaluate(r)["action"], "STOP_ISSUES")
        r = clean()
        r["checks"][0]["required"] = False
        self.assertEqual(evaluate(r)["action"], "STOP_ISSUES")

    def test_check_failures_missing_evidence_and_na(self):
        for status in ("FAIL", "BLOCKED", "NOT_RUN", "NOT_APPLICABLE"):
            r = clean()
            r["checks"][0]["status"] = status
            self.assertEqual(evaluate(r)["action"], "STOP_ISSUES")
        r = clean()
        r["checks"][0]["evidence"] = ""
        self.assertEqual(evaluate(r)["action"], "STOP_ISSUES")
        extra = {"id": "C2", "name": "optional", "required": False,
                 "status": "NOT_APPLICABLE", "evidence": "", "reason": "outside scope"}
        r = clean()
        r["checks"].append(extra)
        self.assertEqual(evaluate(r)["action"], "CONTINUE")
        for status in ("FAIL", "BLOCKED", "NOT_RUN"):
            extra["status"] = status
            self.assertEqual(evaluate(r)["action"], "STOP_ISSUES")

    def test_uat_and_handover_always_require_matching_human_confirmation(self):
        for stage in ("uat", "handover"):
            r = clean(stage)
            self.assertEqual(evaluate(r)["action"], "WAIT_HUMAN")
            r["human_confirmation"] = {"confirmed": True, "stage": stage, "version": 2,
                                       "actor": "fixture-human", "reference": "fixture-chat", "evidence": "fixture"}
            self.assertEqual(evaluate(r)["action"], "WAIT_HUMAN")
            r["human_confirmation"]["version"] = True
            self.assertEqual(evaluate(r)["action"], "WAIT_HUMAN")
            r["human_confirmation"]["version"] = 1
            d = evaluate(r)
            self.assertEqual(d["basis"], "human")
            self.assertEqual(d["action"], "CONTINUE" if stage == "uat" else "COMPLETE")
            r["issues"] = [issue()]
            self.assertEqual(evaluate(r)["action"], "STOP_ISSUES")

    def test_technical_question_requires_human(self):
        r = clean("architecture")
        r["confirmation_required"] = True
        self.assertEqual(evaluate(r)["action"], "WAIT_HUMAN")

    def test_scoped_modes_and_manual_do_not_auto_advance(self):
        r = clean()
        r["execution_mode"] = "single_stage"
        self.assertEqual(evaluate(r)["action"], "STOP_SINGLE_STAGE")
        self.assertIsNone(evaluate(r)["next_stage"])
        for mode in ("plan_only", "run_only", "review_only"):
            r = clean()
            r["operation_mode"] = mode
            self.assertEqual(evaluate(r)["action"], "REPORT_ONLY")
        r = clean()
        r["progression_policy"] = "manual"
        self.assertEqual(evaluate(r)["action"], "WAIT_APPROVAL")

    def test_malformed_and_template_reports(self):
        for bad in ([], None, "bad"):
            with self.assertRaises(ValueError):
                evaluate(bad)
        for key, value in (("stage", "deployment"), ("version", True), ("baseline_valid", "true")):
            r = clean()
            r[key] = value
            with self.assertRaises(ValueError):
                evaluate(r)
        r = clean()
        r["checks"].append(copy.deepcopy(r["checks"][0]))
        with self.assertRaises(ValueError):
            evaluate(r)
        r = clean()
        r["is_template"] = True
        self.assertEqual(evaluate(r)["action"], "STOP_ISSUES")


class WorkbookTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Retain the isolated temp directory: no recursive deletion of computed Windows paths.
        cls.folder = Path(tempfile.mkdtemp(prefix="lifecycle-excel-tests-"))

    def destination(self):
        return self.folder / (self.id().split(".")[-1] + ".xlsx")

    def test_package_relationships_seven_sheets_unicode_and_literal_formula(self):
        r = clean()
        r["summary"] = '=HYPERLINK("https://example.invalid", "Dữ liệu khách hàng")'
        path = self.destination()
        before = copy.deepcopy(r)
        export_workbook([r], path)
        self.assertEqual(r, before)
        with ZipFile(path) as z:
            self.assertIsNone(z.testzip())
            parsed = {n: ET.fromstring(z.read(n)) for n in z.namelist()}
            workbook = parsed["xl/workbook.xml"]
            sheets = workbook.findall(f"{{{NS}}}sheets/{{{NS}}}sheet")
            self.assertEqual([s.attrib["name"] for s in sheets],
                ["Summary", "Stages", "Issues", "Checks", "Artifacts", "Traceability", "Decisions"])
            relations = {r.attrib["Id"]: r.attrib["Target"]
                         for r in parsed["xl/_rels/workbook.xml.rels"].findall(f"{{{PKG}}}Relationship")}
            overrides = {o.attrib["PartName"].lstrip("/")
                         for o in parsed["[Content_Types].xml"].findall(f"{{{TYPES}}}Override")}
            for sheet in sheets:
                target = "xl/" + relations[sheet.attrib[f"{{{REL}}}id"]]
                self.assertIn(target, parsed)
                self.assertIn(target, overrides)
            for root in parsed.values():
                self.assertEqual(root.findall(f".//{{{NS}}}f"), [])
            summary = parsed["xl/worksheets/sheet1.xml"]
            self.assertIn(r["summary"], [t.text for t in summary.findall(f".//{{{NS}}}t")])
            stages = parsed["xl/worksheets/sheet2.xml"].findall(f"{{{NS}}}sheetData/{{{NS}}}row")
            self.assertEqual(len(stages), 11)
            issue_text = " ".join(t.text or "" for t in parsed["xl/worksheets/sheet3.xml"].findall(f".//{{{NS}}}t"))
            self.assertIn("Không ghi nhận issue", issue_text)

    def test_history_preserves_issues_and_latest_stage(self):
        old = clean()
        old["issues"] = [issue()]
        new = clean("specification")
        new["run_id"] = "run-fixture-2"
        path = self.destination()
        export_workbook([old, new], path)
        with ZipFile(path) as z:
            text = z.read("xl/worksheets/sheet3.xml").decode("utf-8")
            self.assertIn("Cần xác nhận dữ liệu", text)
            self.assertIn("Minor", text)
            self.assertIn("run-fixture-2", text)

    def test_reject_mixed_projects_and_duplicate_runs(self):
        r = clean()
        with self.assertRaises(ValueError):
            export_workbook([r, copy.deepcopy(r)], self.destination())
        other = clean("specification")
        other["project_id"] = "another-project"
        with self.assertRaises(ValueError):
            export_workbook([r, other], self.destination())
        self.assertFalse(self.destination().exists())

    def test_no_overwrite_snapshot_and_atomic_rolling_replace(self):
        path = self.destination()
        r = clean()
        export_workbook([r], path)
        original = path.read_bytes()
        r["summary"] = "Changed fixture"
        with self.assertRaises(FileExistsError):
            export_workbook([r], path)
        self.assertEqual(path.read_bytes(), original)
        export_workbook([r], path, replace=True)
        self.assertNotEqual(path.read_bytes(), original)
        with ZipFile(path) as z:
            self.assertIsNone(z.testzip())

    def test_invalid_data_does_not_damage_existing_report(self):
        path = self.destination()
        r = clean()
        export_workbook([r], path)
        original = path.read_bytes()
        for invalid in ("x" * 32768, "invalid\x01data"):
            r["summary"] = invalid
            with self.assertRaises(ValueError):
                export_workbook([r], path, replace=True)
            self.assertEqual(path.read_bytes(), original)

    def test_cli_real_template_and_invalid_input(self):
        script = Path(__file__).with_name("export_excel_report.py")
        template = script.parent.parent / "assets" / "stage-report-template.json"
        result = subprocess.run([sys.executable, str(script), "--input", str(template),
                                 "--output", str(self.destination())], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["recommendation"]["action"], "STOP_ISSUES")
        malformed = self.folder / "invalid.json"
        malformed.write_text("[]", encoding="utf-8")
        result = subprocess.run([sys.executable, str(script), "--input", str(malformed),
                                 "--output", str(self.folder / "invalid.xlsx")], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.folder / "invalid.xlsx").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)

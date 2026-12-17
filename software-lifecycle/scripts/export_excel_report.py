"""Create an .xlsx progress/issue report using only Python's standard library.

No state/approval mutation, formulas, macros, network calls or external packages.
"""

import argparse
import json
import os
from pathlib import Path
import tempfile
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED

from progression import STAGES, evaluate, outstanding_issues, validate_report

NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG = "http://schemas.openxmlformats.org/package/2006/relationships"
TYPES = "http://schemas.openxmlformats.org/package/2006/content-types"
XMLSPACE = "{http://www.w3.org/XML/1998/namespace}space"
ET.register_namespace("", NS)
ET.register_namespace("r", REL)


def xml(node):
    return ET.tostring(node, encoding="utf-8", xml_declaration=True)


def cell_text(value):
    if value is None:
        value = ""
    if isinstance(value, (dict, list)):
        value = json.dumps(value, ensure_ascii=False)
    value = str(value)
    if len(value.encode("utf-16-le")) // 2 > 32767:
        raise ValueError("Cell exceeds Excel limit; keep full evidence in a file and use its path")
    if any(ord(ch) < 32 and ch not in "\t\n\r" for ch in value):
        raise ValueError("Invalid XML control character in report data")
    return value


def col_name(number):
    name = ""
    while number:
        number, remainder = divmod(number - 1, 26)
        name = chr(65 + remainder) + name
    return name


def worksheet(rows):
    if not rows or len(rows) > 1048576 or max(map(len, rows)) > 16384:
        raise ValueError("Invalid worksheet dimensions")
    root = ET.Element(f"{{{NS}}}worksheet")
    last = f"{col_name(max(map(len, rows)))}{len(rows)}"
    ET.SubElement(root, f"{{{NS}}}dimension", ref=f"A1:{last}")
    views = ET.SubElement(root, f"{{{NS}}}sheetViews")
    view = ET.SubElement(views, f"{{{NS}}}sheetView", workbookViewId="0")
    ET.SubElement(view, f"{{{NS}}}pane", ySplit="1", topLeftCell="A2", activePane="bottomLeft", state="frozen")
    ET.SubElement(view, f"{{{NS}}}selection", pane="bottomLeft", activeCell="A2", sqref="A2")
    columns = ET.SubElement(root, f"{{{NS}}}cols")
    for number in range(1, max(map(len, rows)) + 1):
        ET.SubElement(columns, f"{{{NS}}}col", min=str(number), max=str(number), width="28", customWidth="1")
    data = ET.SubElement(root, f"{{{NS}}}sheetData")
    for index, row in enumerate(rows, 1):
        record = ET.SubElement(data, f"{{{NS}}}row", r=str(index))
        for number, value in enumerate(row, 1):
            text = cell_text(value)
            style = "1" if index == 1 else "0"
            if index > 1 and text in {"PASS", "CONTINUE", "COMPLETE", "approved"}:
                style = "2"
            elif index > 1 and text in {"FAIL", "BLOCKED", "STOP_ISSUES", "blocked", "invalidated"}:
                style = "3"
            elif index > 1 and text in {"NOT_RUN", "WAIT_HUMAN", "WAIT_APPROVAL", "awaiting_approval"}:
                style = "4"
            cell = ET.SubElement(record, f"{{{NS}}}c", r=f"{col_name(number)}{index}", t="inlineStr", s=style)
            inline = ET.SubElement(cell, f"{{{NS}}}is")
            ET.SubElement(inline, f"{{{NS}}}t", {XMLSPACE: "preserve"}).text = text
    ET.SubElement(root, f"{{{NS}}}autoFilter", ref=f"A1:{last}")
    return xml(root)


def styles():
    root = ET.Element(f"{{{NS}}}styleSheet")
    fonts = ET.SubElement(root, f"{{{NS}}}fonts", count="2")
    for bold in (False, True):
        font = ET.SubElement(fonts, f"{{{NS}}}font")
        ET.SubElement(font, f"{{{NS}}}sz", val="11")
        ET.SubElement(font, f"{{{NS}}}name", val="Calibri")
        if bold:
            ET.SubElement(font, f"{{{NS}}}b")
            ET.SubElement(font, f"{{{NS}}}color", rgb="FFFFFFFF")
    fills = ET.SubElement(root, f"{{{NS}}}fills", count="6")
    for pattern, color in (("none", None), ("gray125", None), ("solid", "FF163653"),
                           ("solid", "FFE2F0D9"), ("solid", "FFFCE4D6"), ("solid", "FFFFF2CC")):
        fill = ET.SubElement(fills, f"{{{NS}}}fill")
        p = ET.SubElement(fill, f"{{{NS}}}patternFill", patternType=pattern)
        if color:
            ET.SubElement(p, f"{{{NS}}}fgColor", rgb=color)
            ET.SubElement(p, f"{{{NS}}}bgColor", indexed="64")
    borders = ET.SubElement(root, f"{{{NS}}}borders", count="1")
    border = ET.SubElement(borders, f"{{{NS}}}border")
    for side in ("left", "right", "top", "bottom", "diagonal"):
        ET.SubElement(border, f"{{{NS}}}{side}")
    base = ET.SubElement(root, f"{{{NS}}}cellStyleXfs", count="1")
    ET.SubElement(base, f"{{{NS}}}xf", numFmtId="0", fontId="0", fillId="0", borderId="0")
    formats = ET.SubElement(root, f"{{{NS}}}cellXfs", count="5")
    for font, fill in ((0, 0), (1, 2), (0, 3), (0, 4), (0, 5)):
        x = ET.SubElement(formats, f"{{{NS}}}xf", numFmtId="0", fontId=str(font), fillId=str(fill),
                          borderId="0", xfId="0", applyAlignment="1", applyFill="1", applyFont="1")
        ET.SubElement(x, f"{{{NS}}}alignment", vertical="top", wrapText="1")
    cell_styles = ET.SubElement(root, f"{{{NS}}}cellStyles", count="1")
    ET.SubElement(cell_styles, f"{{{NS}}}cellStyle", name="Normal", xfId="0", builtinId="0")
    return xml(root)


def report_sheets(reports):
    if not reports:
        raise ValueError("At least one report is required")
    for report in reports:
        validate_report(report)
    current = reports[-1]
    for report in reports:
        if report["project_id"] != current["project_id"]:
            raise ValueError("History must belong to the same project")
        if report.get("workflow_mode", "full") != current.get("workflow_mode", "full"):
            raise ValueError("Keep basic and full workflow histories in separate workbooks")
    keys = [(r["stage"], r["run_id"]) for r in reports]
    if len(keys) != len(set(keys)):
        raise ValueError("Duplicate stage/run_id in history")
    decision = evaluate(current)
    summary = [["Nội dung", "Giá trị"], ["Dự án", current["project_id"]],
               ["Run", current["run_id"]], ["Giai đoạn", current["stage"]], ["Phiên bản", current["version"]],
               ["Thời điểm từ nguồn", current["generated_at"]], ["Tóm tắt", current["summary"]],
               ["Phạm vi", current["operation_mode"]], ["Chế độ", current["execution_mode"]],
               ["Chính sách", current["progression_policy"]], ["Đề xuất hành động", decision["action"]],
               ["Workflow mode", current.get("workflow_mode", "full")],
               ["Basic scope", current.get("basic_brief", "")],
               ["AI test strategy", current.get("test_strategy", {})],
               ["Bước kế tiếp dự kiến", decision["next_stage"]], ["Cơ sở đủ điều kiện", decision["basis"]],
               ["Vấn đề còn cần xử lý", len(outstanding_issues(current))],
               ["Lý do / cần người dùng xử lý", "\n".join(decision["reasons"])],
               ["Lưu ý", "Đề xuất từ dữ liệu đã ghi, không phải công cụ tự duyệt. AI phải xác minh nguồn/evidence và XLSX trước chuyển bước."],
               ["Template?", current.get("is_template", False)]]
    stages = [["Giai đoạn", "Version", "Trạng thái đã ghi", "Đề xuất", "Run", "Issue còn mở", "Thời điểm", "Tóm tắt"]]
    latest = {}
    for r in reports:
        latest[r["stage"]] = r
    for stage in STAGES:
        if current.get("workflow_mode", "full") == "basic" and stage != "coding":
            stages.append([stage, "", "not_applicable", "", "", "", "", "Ngoài phạm vi basic; chưa thực hiện/duyệt"])
            continue
        r = latest.get(stage)
        stages.append([stage, r["version"], r["stage_status"], evaluate(r)["action"], r["run_id"],
                       len(outstanding_issues(r)), r["generated_at"], r["summary"]] if r else
                      [stage, "", "not_started", "", "", "", "", "Chưa có báo cáo trong nguồn đầu vào"])
    issues = [["Stage", "Run", "Issue ID", "Mức độ", "Trạng thái", "Vấn đề", "Evidence", "Ảnh hưởng", "Đề xuất", "Giải quyết"]]
    checks = [["Stage", "Run", "Check ID", "Kiểm tra", "Bắt buộc", "Kết quả", "Evidence", "Lý do"]]
    artifacts = [["Stage", "Run", "Artifact ID", "Đường dẫn", "Version", "SHA-256/digest", "Trạng thái"]]
    trace = [["Stage", "Run", "Requirement", "Spec/AC", "Architecture", "Detail Design", "Code", "Test/UAT", "Ghi chú"]]
    decisions = [["Stage", "Run", "Đề xuất", "Bước tiếp", "Cơ sở", "Lý do", "Ủy quyền policy", "Xác nhận người dùng đã ghi"]]
    for r in reports:
        for i in r["issues"]:
            issues.append([r["stage"], r["run_id"]] + [i.get(k, "") for k in ("id", "severity", "status", "title", "evidence", "impact", "recommendation", "resolution")])
        if not r["issues"]:
            message = ("Mẫu: chưa rà soát hoặc chạy kiểm tra dự án" if r.get("is_template", False)
                       else "Không ghi nhận issue trong phạm vi đã rà soát; xem Checks và Decisions")
            issues.append([r["stage"], r["run_id"], "", "INFO", "", message, "", "", "", ""])
        for c in r["checks"]:
            checks.append([r["stage"], r["run_id"]] + [c.get(k, "") for k in ("id", "name", "required", "status", "evidence", "reason")])
        for a in r["artifacts"]:
            artifacts.append([r["stage"], r["run_id"]] + [a.get(k, "") for k in ("id", "path", "version", "sha256", "status")])
        for t in r["traceability"]:
            trace.append([r["stage"], r["run_id"]] + [t.get(k, "") for k in ("requirement", "spec_ac", "architecture", "detail_design", "code", "test_uat", "notes")])
        d = evaluate(r)
        decisions.append([r["stage"], r["run_id"], d["action"], d["next_stage"], d["basis"], "\n".join(d["reasons"]), r["policy_authorization"], r["human_confirmation"]])
    return [("Summary", summary), ("Stages", stages), ("Issues", issues), ("Checks", checks),
            ("Artifacts", artifacts), ("Traceability", trace), ("Decisions", decisions)]


def export_workbook(reports, output, replace=False):
    sheets = report_sheets(reports)
    output = Path(output)
    if output.suffix.lower() != ".xlsx":
        raise ValueError("Output must have .xlsx extension")
    if output.exists() and not replace:
        raise FileExistsError("Output exists; use a new path or explicit --replace for the rolling report")
    # Construct all XML before touching output; malformed/oversized data cannot destroy an older report.
    parts = {f"xl/worksheets/sheet{index}.xml": worksheet(rows) for index, (_, rows) in enumerate(sheets, 1)}
    workbook = ET.Element(f"{{{NS}}}workbook")
    views = ET.SubElement(workbook, f"{{{NS}}}bookViews")
    ET.SubElement(views, f"{{{NS}}}workbookView", activeTab="0")
    sheet_list = ET.SubElement(workbook, f"{{{NS}}}sheets")
    relationships = ET.Element(f"{{{PKG}}}Relationships")
    types = ET.Element(f"{{{TYPES}}}Types")
    ET.SubElement(types, f"{{{TYPES}}}Default", Extension="rels", ContentType="application/vnd.openxmlformats-package.relationships+xml")
    ET.SubElement(types, f"{{{TYPES}}}Default", Extension="xml", ContentType="application/xml")
    overrides = [("/xl/workbook.xml", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"),
                 ("/xl/styles.xml", "application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml")]
    for index, (name, _) in enumerate(sheets, 1):
        ET.SubElement(sheet_list, f"{{{NS}}}sheet", name=name, sheetId=str(index), attrib={f"{{{REL}}}id": f"rId{index}"})
        ET.SubElement(relationships, f"{{{PKG}}}Relationship", Id=f"rId{index}", Type=REL + "/worksheet", Target=f"worksheets/sheet{index}.xml")
        overrides.append((f"/xl/worksheets/sheet{index}.xml", "application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"))
    ET.SubElement(relationships, f"{{{PKG}}}Relationship", Id="rIdStyles", Type=REL + "/styles", Target="styles.xml")
    for name, content_type in overrides:
        ET.SubElement(types, f"{{{TYPES}}}Override", PartName=name, ContentType=content_type)
    root_rels = ET.Element(f"{{{PKG}}}Relationships")
    ET.SubElement(root_rels, f"{{{PKG}}}Relationship", Id="rId1", Type=REL + "/officeDocument", Target="xl/workbook.xml")
    parts.update({"xl/workbook.xml": xml(workbook), "xl/styles.xml": styles(),
                  "xl/_rels/workbook.xml.rels": xml(relationships), "_rels/.rels": xml(root_rels), "[Content_Types].xml": xml(types)})
    output.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".xlsx-", suffix=".tmp", dir=output.parent)
    os.close(fd)
    try:
        with ZipFile(temporary, "w", ZIP_DEFLATED) as z:
            for name, data in parts.items():
                z.writestr(name, data)
        with ZipFile(temporary) as z:
            if z.testzip():
                raise ValueError("Invalid workbook ZIP")
            for name in z.namelist():
                ET.fromstring(z.read(name))
        if replace:
            os.replace(temporary, output)
        else:
            # Exclusive create protects a snapshot that appeared after the initial existence check.
            with output.open("xb") as final:
                final.write(Path(temporary).read_bytes())
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    return evaluate(reports[-1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="Current verified stage report JSON")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--history", nargs="*", type=Path, default=[], help="Earlier reports, explicitly ordered oldest to newest")
    parser.add_argument("--replace", action="store_true", help="Only for the rolling workbook outside approval manifests")
    args = parser.parse_args()
    paths = args.history + [args.input]
    if any(p.resolve() == args.output.resolve() for p in paths):
        raise ValueError("Output cannot replace a source JSON")
    reports = [json.loads(p.read_text(encoding="utf-8")) for p in paths]
    decision = export_workbook(reports, args.output, args.replace)
    # ASCII JSON remains readable by tools on Windows consoles using legacy code pages.
    print(json.dumps({"workbook": str(args.output), "recommendation": decision}, ensure_ascii=True))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError) as exc:
        raise SystemExit(f"ERROR: {exc}")

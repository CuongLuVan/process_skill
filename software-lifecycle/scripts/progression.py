"""Conservative stage decision from recorded evidence, never an approval writer.

The calling AI must verify file hashes, baselines and authority against real
artifacts and trusted interactions. This module cannot verify those facts.
"""

STAGES = (
    "requirement", "specification", "architecture", "detail-design", "coding",
    "unit-test", "integration-test", "system-test", "uat", "handover",
)
STATES = {"not_started", "in_progress", "awaiting_approval", "approved",
          "changes_requested", "blocked", "invalidated"}
ISSUE_STATES = {"open", "needs_clarification", "resolved", "accepted_exception", "not_reproduced"}


def validate_report(report):
    if not isinstance(report, dict):
        raise ValueError("Report must be an object")
    if report.get("schema_version") != 1:
        raise ValueError("schema_version must be 1")
    for key in ("project_id", "run_id", "generated_at", "summary"):
        if not isinstance(report.get(key), str) or not report[key].strip():
            raise ValueError(f"{key} must be a non-empty string")
    if report.get("stage") not in STAGES:
        raise ValueError("Unknown stage")
    mode = report.get("workflow_mode", "full")
    if mode not in {"full", "basic"}:
        raise ValueError("workflow_mode must be full or basic")
    if mode == "basic":
        if report["stage"] != "coding":
            raise ValueError("Basic workflow has only the coding stage")
        if not isinstance(report.get("basic_authorization"), dict):
            raise ValueError("basic_authorization must be an object")
        if not isinstance(report.get("basic_brief"), str):
            raise ValueError("basic_brief must be a string")
        strategy = report.get("test_strategy")
        if not isinstance(strategy, dict) or strategy.get("decision") not in {"selected", "no_tests"}:
            raise ValueError("Basic workflow needs an explicit test strategy")
        if not isinstance(strategy.get("reason"), str) or not strategy["reason"].strip():
            raise ValueError("Test strategy needs a reason")
        ids = strategy.get("check_ids")
        if (not isinstance(ids, list) or any(not isinstance(i, str) or not i.strip() for i in ids)
                or len(ids) != len(set(ids))):
            raise ValueError("Test strategy check_ids must be unique strings")
        if (strategy["decision"] == "selected" and not ids) or (strategy["decision"] == "no_tests" and ids):
            raise ValueError("check_ids must match test strategy decision")
    if type(report.get("version")) is not int or report["version"] < 1:
        raise ValueError("version must be a positive integer")
    if report.get("execution_mode") not in {"pipeline", "single_stage"}:
        raise ValueError("Invalid execution_mode")
    if report.get("progression_policy") not in {"manual", "stop_on_issue"}:
        raise ValueError("Invalid progression_policy")
    if report.get("operation_mode") not in {"execute", "plan_only", "run_only", "review_only"}:
        raise ValueError("Invalid operation_mode")
    if report.get("stage_status") not in STATES:
        raise ValueError("Invalid stage_status")
    for key in ("baseline_valid", "output_ready", "confirmation_required"):
        if type(report.get(key)) is not bool:
            raise ValueError(f"{key} must be a boolean verified by the calling AI")
    for key in ("checks", "issues", "artifacts", "traceability"):
        if not isinstance(report.get(key), list):
            raise ValueError(f"{key} must be a list")
        if any(not isinstance(row, dict) for row in report[key]):
            raise ValueError(f"{key} rows must be objects")
    for collection in ("checks", "issues"):
        ids = [row.get("id") for row in report[collection]]
        if any(not isinstance(x, str) or not x.strip() for x in ids) or len(ids) != len(set(ids)):
            raise ValueError(f"Missing or duplicate {collection} ID")
    for check in report["checks"]:
        if check.get("status") not in {"PASS", "FAIL", "BLOCKED", "NOT_RUN", "NOT_APPLICABLE"}:
            raise ValueError("Unknown check status")
        if type(check.get("required")) is not bool:
            raise ValueError("Check required flag must be boolean")
        for key in ("name", "evidence", "reason"):
            if not isinstance(check.get(key), str):
                raise ValueError(f"Check {key} must be a string")
    for issue in report["issues"]:
        if issue.get("status") not in ISSUE_STATES:
            raise ValueError("Unknown issue status")
        for key in ("title", "severity", "evidence", "impact", "recommendation", "resolution"):
            if not isinstance(issue.get(key), str):
                raise ValueError(f"Issue {key} must be a string")
    for key in ("policy_authorization", "human_confirmation"):
        if not isinstance(report.get(key), dict):
            raise ValueError(f"{key} must be an object")
    return report


def outstanding_issues(report):
    return [i for i in report["issues"]
            if i["status"] not in {"resolved", "not_reproduced"}
            or not i["resolution"].strip() or not i["evidence"].strip()]


def human_confirmed(report):
    confirmation = report["human_confirmation"]
    return (
        confirmation.get("confirmed") is True
        and confirmation.get("stage") == report["stage"]
        and type(confirmation.get("version")) is int
        and confirmation.get("version") == report["version"]
        and all(isinstance(confirmation.get(k), str) and confirmation[k].strip()
                for k in ("actor", "reference", "evidence"))
    )


def evaluate(report):
    validate_report(report)
    result = {"action": "STOP_ISSUES", "reasons": [], "next_stage": None, "basis": None}
    reasons = result["reasons"]
    if report.get("is_template", False):
        reasons.append("TEMPLATE: chưa thực thi dự án; không chuyển bước")
        return result
    if report["operation_mode"] != "execute":
        result["action"] = "REPORT_ONLY"
        reasons.append("Phạm vi hiện tại chỉ lập kế hoạch, chạy lại hoặc review; không tự chuyển bước")
        return result
    if report["progression_policy"] == "manual":
        result["action"] = "WAIT_APPROVAL"
        reasons.append("Duyệt thủ công theo quy trình hiện có; công cụ không tự ghi approval")
        return result
    authorization = report["policy_authorization"]
    if not all(isinstance(authorization.get(k), str) and authorization[k].strip()
               for k in ("reference", "evidence")):
        reasons.append("Chưa có bằng chứng người dùng cho phép chính sách stop_on_issue")
    if not report["baseline_valid"]:
        reasons.append("Baseline chưa được xác minh còn hiệu lực và nhất quán")
    if not report["output_ready"]:
        reasons.append("Đầu ra chưa hoàn chỉnh hoặc chưa được kiểm tra")
    if report.get("workflow_mode", "full") == "basic":
        basic_auth = report["basic_authorization"]
        if not all(isinstance(basic_auth.get(k), str) and basic_auth[k].strip()
                   for k in ("reference", "evidence")):
            reasons.append("Basic mode needs actual user authorization")
        if not report["basic_brief"].strip():
            reasons.append("Basic scope and acceptance criteria are missing")
        checks_by_id = {c["id"]: c for c in report["checks"]}
        for check_id in report["test_strategy"]["check_ids"]:
            if check_id not in checks_by_id or not checks_by_id[check_id]["required"]:
                reasons.append(f"Selected check must exist and be required: {check_id}")
    if not report["checks"] or not any(c["required"] for c in report["checks"]):
        reasons.append("Chưa có danh sách kiểm tra bắt buộc thực sự của giai đoạn")
    for check in report["checks"]:
        if check["status"] == "PASS":
            if not check["evidence"].strip():
                reasons.append(f"{check['id']}: PASS chưa có bằng chứng")
        elif check["status"] == "NOT_APPLICABLE" and not check["required"] and check["reason"].strip():
            continue
        else:
            reasons.append(f"{check['id']}: {check['status']} — {check['reason']}")
    for issue in outstanding_issues(report):
        reasons.append(f"{issue['id']}: {issue['severity']} / {issue['status']} — {issue['title']}")
    if reasons:
        return result
    needs_human = report["stage"] in {"uat", "handover"} or report["confirmation_required"]
    if needs_human and not human_confirmed(report):
        result["action"] = "WAIT_HUMAN"
        reasons.append("Cần xác nhận thật của người có thẩm quyền cho đúng stage/version")
        return result
    result["basis"] = "human" if needs_human else "policy_auto"
    if report["execution_mode"] == "single_stage":
        result["action"] = "STOP_SINGLE_STAGE"
        reasons.append("Hoàn thành kiểm tra phạm vi một giai đoạn; không gọi bước khác")
    elif report.get("workflow_mode", "full") == "basic":
        result["action"] = "COMPLETE"
        reasons.append("Basic coding scope only; no formal design/test/UAT/handover stages asserted")
    elif report["stage"] == "handover":
        result["action"] = "COMPLETE"
        reasons.append("Đủ điều kiện đề nghị hoàn tất sau khi đối chiếu xác nhận bàn giao thật")
    else:
        result["action"] = "CONTINUE"
        result["next_stage"] = STAGES[STAGES.index(report["stage"]) + 1]
        reasons.append("Không còn vấn đề/câu hỏi; kiểm tra bắt buộc đạt và có bằng chứng")
    return result

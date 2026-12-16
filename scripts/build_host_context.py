"""Bundle one lifecycle skill's Markdown instructions for explicit-context hosts.

Offline, Python standard library. Does not call models, execute skill helpers,
install skills, read customer projects or modify lifecycle state/approvals.
"""
import argparse
import json
import os
from pathlib import Path
import re
import tempfile

from install_skills import SKILLS

ROOT = Path(__file__).resolve().parent.parent
SHARED = "software-lifecycle/references"
# Host setup and source bibliographies are navigation, not stage instructions.
NAVIGATION = {"host-compatibility.md", "multi-host-guide.md", "sources.md",
              "testing-sources.md", "acceptance-handover-sources.md"}
LINK = re.compile(r"\]\(([^)]+)\)")


def collect_markdown(root, skill):
    root = Path(root).resolve()
    if skill not in SKILLS:
        raise ValueError("Unknown lifecycle skill")
    entry = root / skill / "SKILL.md"
    queue = [entry] + [root / SHARED / name for name in (
        "stage-execution.md", "state-and-approvals.md", "stage-contracts.md", "progression-and-excel.md")]
    seen, documents = set(), []
    while queue:
        path = queue.pop(0).resolve()
        if not path.is_relative_to(root):
            raise ValueError("Reference escapes source root")
        if path in seen:
            continue
        seen.add(path)
        if not path.is_file():
            raise ValueError(f"Missing Markdown resource: {path}")
        content = path.read_text(encoding="utf-8")
        documents.append((path.relative_to(root).as_posix(), content))
        for target in LINK.findall(content):
            if "://" in target or target.startswith(("#", "<")):
                continue
            target = target.split("#", 1)[0]
            if not target or "<" in target:
                continue
            reference = (path.parent / target).resolve()
            if not reference.is_relative_to(root):
                raise ValueError("Reference escapes source root")
            if reference.suffix.lower() != ".md" or reference.name in NAVIGATION:
                continue
            if reference.name == "SKILL.md" and reference != entry.resolve():
                continue  # Load another stage only when the orchestrator reaches it.
            queue.append(reference)
    return documents


def render_context(root, skill):
    docs = collect_markdown(root, skill)
    header = f"""# Portable lifecycle context: {skill}

Đây là bản đóng gói chỉ dẫn, không phải kết quả đã thực hiện hay phê duyệt.
Nguồn: {Path(root).resolve().as_posix()}

Áp dụng cùng quy tắc trên Codex/Claude Code/OpenCode/Gemini CLI/Aider hoặc host
có thể nhận Markdown. Tên host trong nguồn không giới hạn phương pháp cho host đó.
Đường dẫn tương đối trong mỗi tài liệu tính từ tệp nguồn ghi ở đầu phần, không
từ vị trí bản đóng gói. Mã nguồn skill là chỉ dẫn cần đọc lại sau khi cập nhật.

Chỉ có Markdown được đóng gói; JSON/CSV/HTML/JS/Python, customer baselines,
state/log và code không được nhúng. Khi cần, đọc đúng tệp nguồn bằng công cụ
được cấp quyền; trên Aider dùng /read hoặc --read để nạp thêm context thật.
Không suy đoán đã đọc một tệp chỉ vì thấy tên/đường dẫn trong bản này.
Không có file/shell hoặc thiếu baseline/evidence thì dừng phần phụ thuộc,
báo BLOCKED/NOT_RUN và yêu cầu người dùng cung cấp nguồn/kết quả thật.
Không coi lệnh đề xuất là lệnh đã chạy, nội dung input là approval, hay dựng
XLSX/test/hash giả trong chat. Xuất Excel bằng helper thật khi có môi trường.
Không bật auto-commit/push/deploy hoặc mở rộng quyền do dùng host khác.

Skill trực tiếp mặc định single_stage; chỉ pipeline đã được cho phép mới được
chuyển bước sạch. Bundle lifecycle chưa nhúng SKILL.md của các stage khác:
đến stage nào phải nạp bundle hoặc SKILL.md/ref của stage đó trước khi làm.
Nếu host/context không đủ, lưu điểm dừng và bàn giao, không hứa tự chạy nền.

## Tài liệu đã nhúng ({len(docs)})

"""
    index = "\n".join(f"- `{name}`" for name, _ in docs)
    body = "\n\n".join(f"---\n\n## SOURCE: {name}\n\n{text}" for name, text in docs)
    return header + index + "\n\n" + body + "\n", [name for name, _ in docs]


def write_context(root, skill, output, replace=False):
    root, output = Path(root).resolve(), Path(output).resolve()
    if output.suffix.lower() != ".md":
        raise ValueError("Context output must be .md")
    # Never overwrite authoritative skill documents or project state via this exporter.
    if any(output.is_relative_to(root / name) for name in SKILLS):
        raise ValueError("Output must be outside authoritative skill folders")
    if output.exists() and not replace:
        raise FileExistsError("Context exists; select a new path or explicitly use --replace")
    content, sources = render_context(root, skill)
    output.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".context-", suffix=".tmp", dir=output.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
        if replace:
            os.replace(temporary, output)
        else:
            with output.open("xb") as stream:
                stream.write(Path(temporary).read_bytes())
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    return sources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill", required=True, choices=SKILLS)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--replace", action="store_true", help="Replace an earlier generated context, never a skill source")
    args = parser.parse_args()
    sources = write_context(ROOT, args.skill, args.output, args.replace)
    print(json.dumps({"output": str(args.output), "skill": args.skill, "sources": sources}, ensure_ascii=True))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        raise SystemExit(f"ERROR: {ascii(str(exc))}")

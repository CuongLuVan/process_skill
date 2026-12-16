# Báo cáo review thiết kế — Architecture hoặc Detail Design

> Mẫu chưa điền; mode=review_only không tự sửa nguồn/state hoặc chuyển bước. Báo cáo hybrid gồm Markdown và HTML/CSS từ cùng model.

## Phạm vi và bằng chứng

Workspace hiện tại; project_id nếu có; stage; review-id; phiên bản/hash thiết kế; baseline Requirement/Specification (và Architecture cho DD); nguồn đã đọc/chưa đọc; nguồn skill thực dùng. Nếu chưa đủ baseline, ghi đây là review draft chưa đủ điều kiện cho đầu ra chính thức.

## Kết quả rà soát

Đối chiếu [Software Engineering Coding Standards](../../software-lifecycle/references/engineering-coding-standards.md) và lồng [ma trận SE-01…SE-10](../../software-lifecycle/assets/engineering-standards-review-template.md) theo đúng stage: kiến trúc/convention kế thừa, SOLID/DRY/KISS/YAGNI, pattern/DI vừa đủ, security/performance, test intent, lint/static analysis dự kiến, documentation. Ghi thay đổi file/lý do, tác động tương thích và rủi ro; kết quả review thiết kế không phải test runtime PASS. Liên kết checks/evidence vào Excel dù không có phát hiện.

| Nhóm kiểm tra | Kết quả trong phạm vi | Bằng chứng hoặc giới hạn |
| --- | --- | --- |

Các nhóm phù hợp: baseline, truy vết, component/dependency, runtime/failure, NFR, dữ liệu/giao diện, quyền, rủi ro, đồng bộ Markdown/model/HTML. Không coi heading đầy đủ là đủ chất lượng thiết kế.

## Vấn đề

| Issue ID | Severity | Refs | Vị trí/bằng chứng | Ảnh hưởng | Đề xuất/câu hỏi | Chặn bước tiếp? Vì sao? | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- | --- |

Tổng hợp số vấn đề theo danh sách thực. Kiểm tra lại sau sửa giữ cùng ID và ghi baseline/bằng chứng mới; thiếu quyền kiểm tra không được gọi resolved. Ngoại lệ cần xác nhận thực.

## Kết luận và bước đề nghị

Nêu phạm vi, giới hạn, điểm chặn và hành động cần người dùng quyết định. Không có phát hiện không đồng nghĩa được duyệt hoặc tests của sản phẩm đã đạt. Chưa sửa tài liệu nguồn trong review-only.

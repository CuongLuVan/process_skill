# Detail Design — phạm vi thực

> Mẫu chưa điền. Kế thừa Requirement, Specification và Architecture đã duyệt; không tự đổi nghiệp vụ/ranh giới kiến trúc. Chỉ tạo những hợp đồng/sơ đồ liên quan.

## Metadata và baseline

project_id; stage=detail-design; version; status; skill_sources thực dùng.

| Stage | Version | Manifest path | SHA-256 thực | Approval event đã đối chiếu | Còn hiệu lực? |
| --- | --- | --- | --- | --- | --- |

Phải có Requirement, Specification và Architecture. Ghi điểm chặn nếu thiếu/đã mất hiệu lực.

## Module và trách nhiệm

| DD ID | ARCH/SPEC/REQ/AC | Module/interface | Trách nhiệm | Input/output | Phụ thuộc | View ID |
| --- | --- | --- | --- | --- | --- | --- |

## Hợp đồng và xử lý

Đặc tả interface hoặc API theo stack/toolchain thực: schema/type, validation, quyền, success/error, timeout/retry/idempotency và compatibility khi liên quan. Với HTTP có thể dùng OpenAPI; không coi graph JSON là hợp đồng API hợp lệ.

Ghi pseudocode/sequence/state cho luồng quan trọng và biên/lỗi. Dữ kiện chưa biết phải là câu hỏi, không tự tạo quy tắc mới. Pseudocode chưa phải mã nguồn triển khai.

## Dữ liệu và đồng thời

| Thực thể/schema | Khóa/ràng buộc | Sở hữu/vòng đời | Transaction/concurrency | Migration/compatibility | DD/SPEC liên quan |
| --- | --- | --- | --- | --- | --- |

Giới hạn, lỗi, rollback/compensation và dữ liệu cũ khi có thay đổi. Không thêm cơ chế vận hành/infra trái Architecture đã duyệt.

## Giao diện người dùng — khi thuộc Spec

Màn hình/trạng thái, thao tác, lỗi/validation, focus/accessibility và liên kết API/quy tắc; wireframe HTML/CSS nếu cần, ghi rõ mockup và dữ liệu mẫu. Không coi wireframe là sản phẩm đã coding/test hoàn tất.

## Kiểm chứng và bàn giao

| REQ/NFR/SPEC/AC | ARCH | DD/contract/view | Test intent dự kiến | Điều cần xác minh |
| --- | --- | --- | --- | --- |

Ghi báo cáo vấn đề, cờ chặn Coding, các quyết định còn mở, thay đổi so với bản trước, giới hạn kiểm tra. Đặt report.md/report.html/model/hợp đồng/wireframe thuộc phạm vi trong cùng manifest phiên bản. Chờ duyệt Detail Design trước Coding.

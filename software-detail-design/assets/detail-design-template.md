# Detail Design — phạm vi thực

> Mẫu chưa điền. Kế thừa Requirement, Specification và Architecture đã duyệt; không tự đổi nghiệp vụ/ranh giới kiến trúc. Chỉ tạo những hợp đồng/sơ đồ liên quan.

## Metadata và baseline

project_id; stage=detail-design; version; status; skill_sources thực dùng.

| Stage | Version | Manifest path | SHA-256 thực | Approval event đã đối chiếu | Còn hiệu lực? |
| --- | --- | --- | --- | --- | --- |

Phải có Requirement, Specification và Architecture. Ghi điểm chặn nếu thiếu/đã mất hiệu lực.

## Module và trách nhiệm

Áp dụng [SE-01…SE-10](../../software-lifecycle/references/engineering-coding-standards.md), ghi [ma trận rà soát](../../software-lifecycle/assets/engineering-standards-review-template.md) trong deliverable/report. Nêu convention kế thừa, ranh giới tầng/module, SOLID/DRY/KISS/YAGNI, pattern/abstraction cần hoặc không cần và cách injection/wiring/lifecycle của dependency. Nếu lệch Architecture đã duyệt, ghi tác động và xử lý baseline trước; không tự thêm tầng/cấu trúc mới.

| DD ID | ARCH/SPEC/REQ/AC | Module/interface | Trách nhiệm | Input/output | Phụ thuộc | View ID |
| --- | --- | --- | --- | --- | --- | --- |

## Hợp đồng và xử lý

Đặc tả interface hoặc API theo stack/toolchain thực: schema/type, validation, quyền, success/error, timeout/retry/idempotency và compatibility khi liên quan. Với HTTP có thể dùng OpenAPI; không coi graph JSON là hợp đồng API hợp lệ.

Ghi pseudocode/sequence/state cho luồng quan trọng và biên/lỗi. Dữ kiện chưa biết phải là câu hỏi, không tự tạo quy tắc mới. Pseudocode chưa phải mã nguồn triển khai.

Chỉ rõ vị trí validation tại trust boundary, kiểm quyền hành động/tài nguyên, response/log không lộ dữ liệu nhạy cảm; trách nhiệm hàm/module và xử lý lỗi để Coding giữ Clean Code. Xác định resource bounds/query/pagination và cách đo CPU/RAM/DB/response time theo NFR, không tuyên bố đã tối ưu khi chưa đo.

## Dữ liệu và đồng thời

| Thực thể/schema | Khóa/ràng buộc | Sở hữu/vòng đời | Transaction/concurrency | Migration/compatibility | DD/SPEC liên quan |
| --- | --- | --- | --- | --- | --- |

Giới hạn, lỗi, rollback/compensation và dữ liệu cũ khi có thay đổi. Không thêm cơ chế vận hành/infra trái Architecture đã duyệt.

## Giao diện người dùng — khi thuộc Spec

Màn hình/trạng thái, thao tác, lỗi/validation, focus/accessibility và liên kết API/quy tắc; wireframe HTML/CSS nếu cần, ghi rõ mockup và dữ liệu mẫu. Không coi wireframe là sản phẩm đã coding/test hoàn tất.

## Kiểm chứng và bàn giao

Nêu Unit/Integration/E2E test intent theo ảnh hưởng và AC, kiểm tra regression/tương thích; vị trí suite, config lint/static analysis hiện có và điều kiện thực thi. Tài liệu hóa API/module/quyết định bị ảnh hưởng, danh mục file thiết kế thực thêm/sửa/xóa, lý do và rủi ro. Đây là thiết kế kiểm chứng, không phải kết quả chạy test.

| REQ/NFR/SPEC/AC | ARCH | DD/contract/view | Test intent dự kiến | Điều cần xác minh |
| --- | --- | --- | --- | --- |

Ghi báo cáo vấn đề, cờ chặn Coding, các quyết định còn mở, thay đổi so với bản trước, giới hạn kiểm tra. Đặt report.md/report.html/model/hợp đồng/wireframe thuộc phạm vi trong cùng manifest phiên bản. Chờ duyệt Detail Design trước Coding.

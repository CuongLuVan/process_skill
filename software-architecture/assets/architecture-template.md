# Architecture Design — phạm vi thực

> Mẫu chưa điền. Chỉ điền từ baseline thật; không tạo phê duyệt hoặc kết quả đo giả. Chọn phần/sơ đồ có giá trị cho dự án, không ép mọi hệ thống dùng cùng pattern.

## Metadata và đầu vào đã duyệt

project_id; stage=architecture; version; status; skill_sources thực dùng.

| Stage | Version | Manifest path | SHA-256 thực | Approval event đã đối chiếu | Còn hiệu lực? |
| --- | --- | --- | --- | --- | --- |

Phải có Requirement và Specification. Ghi phần chưa truy cập được và điểm chặn.

## Mục tiêu và architectural drivers

REQ/NFR/SPEC/AC trọng yếu, phạm vi trong/ngoài, ràng buộc và chất lượng cần đáp ứng. Không biến giả định thành quyết định đã duyệt.

## Hiện trạng và Software Engineering Coding Standards

Ghi kiến trúc/convention/module tương tự đã khảo sát (đường dẫn), phần kế thừa và thay đổi dự kiến. Áp dụng [SE-01…SE-10](../../software-lifecycle/references/engineering-coding-standards.md) với [ma trận rà soát](../../software-lifecycle/assets/engineering-standards-review-template.md) trong report hiện có: MVC/phân lớp/module/SoC phù hợp, SOLID/DRY/KISS/YAGNI, pattern/DI, security/performance, chiến lược test/lint/static analysis và documentation. Kết quả review thiết kế không phải runtime test PASS.

Mỗi thay đổi cấu trúc có lý do, phương án đơn giản hơn, ảnh hưởng chức năng/caller/API/data/config/test, kế hoạch tương thích/chuyển đổi và baseline/quyết định. Không thêm pattern/abstraction không cần. Ghi danh mục file thực thêm/sửa/xóa và lý do, rủi ro còn tồn.

## Cấu trúc và tương tác

| ARCH ID | Thành phần/ranh giới | Trách nhiệm | Giao tiếp/phụ thuộc | REQ/SPEC/NFR/AC | Diagram/view ID |
| --- | --- | --- | --- | --- | --- |

Context/container, runtime/deployment và mức component nếu cần; mô tả giao tiếp, data ownership, ranh giới tin cậy và failure path. View phải có cùng node/edge ID với model chuẩn.

## Quyết định và phương án

| ADR ID | Vấn đề/driver | Phương án | Đề xuất và lý do | Hệ quả/rủi ro | Trạng thái quyết định |
| --- | --- | --- | --- | --- | --- |

Tách proposed với accepted theo phê duyệt thật, không đặt quyết định tự động accepted vì AI chọn một phương án.

## Chất lượng và vận hành

| NFR/AC nguồn | Điều kiện/kích thích | Thành phần | Phản ứng mong đợi | Ngưỡng đã duyệt | Cách kiểm chứng dự kiến |
| --- | --- | --- | --- | --- | --- |

Phần liên quan: dữ liệu, bảo mật/quyền, resilience, observability, vận hành và chi phí. Ước lượng ghi cơ sở/giả định; chưa đo thì không khẳng định đã đạt.

## Truy vết, vấn đề và bàn giao

REQ/SPEC/AC → ARCH/ADR/view; open questions; report issue ID và cờ chặn Detail Design; diff so với bản trước; nội dung chưa xác minh; vị trí report.md/report.html/model và manifest. Chờ duyệt Architecture, chưa tạo Detail Design chính thức.

# Coding — kế hoạch, tiến độ và báo cáo

> Mẫu chưa điền. Không phải báo cáo dự án thực hoặc bằng chứng phê duyệt. Rút gọn theo phạm vi, không bịa công cụ/lệnh, số test, người duyệt hoặc kết quả.

## Metadata và baseline kế thừa

project_id hiện có; stage=coding; version; trạng thái giai đoạn; source_root; skill_sources thực dùng; revision/code snapshot ban đầu và cuối.

| Stage đầu vào | Version | Manifest path | SHA-256 thực | Approval event đã kiểm tra | Input baseline khớp chuỗi? | Còn hiệu lực? |
| --- | --- | --- | --- | --- | --- | --- |

Phải có Requirement, Specification, Architecture, Detail Design. Nêu thiếu/mâu thuẫn và phần bị chặn trước khi triển khai; không điền “approved” thay bằng chứng.

## Phạm vi và thay đổi cục bộ có trước

Phạm vi được giao, ngoài phạm vi, convention/stack và các thay đổi đang có của người dùng cần giữ. Các quyết định chưa đủ từ thiết kế và cách xử lý.

## Hạng mục triển khai

| Work ID | REQ/NFR/SPEC/AC/ARCH/DD | Nội dung | File/module dự kiến/thực tế | Phụ thuộc | Kiểm chứng dự kiến | Tiến độ thực tế |
| --- | --- | --- | --- | --- | --- | --- |

planned/in_progress/implemented/verified/blocked là tiến độ, không phải phê duyệt. Không ghi verified khi chỉ có code mà chưa đủ kiểm tra cho điều đang tuyên bố.

## Mã nguồn và truy vết

| REQ/NFR | SPEC/AC | ARCH | DD | File/symbol thực | Added/modified/deleted | Bằng chứng kiểm tra |
| --- | --- | --- | --- | --- | --- | --- |

Nêu config/dependency/lockfile/migration/test liên quan; diff/revision và artifact xóa. Không chỉ liệt kê code được Git track mà bỏ untracked thuộc phạm vi. Không nhân bản repo hoặc đưa secrets vào hồ sơ.

## Kiểm chứng thực tế

| Check ID | Snapshot/revision | Working directory / môi trường | Lệnh/công cụ thực | Thời điểm thực | Exit code | PASS/FAIL/BLOCKED/NOT_RUN | Log/bằng chứng | Giới hạn |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Chỉ điền kết quả thật. Build/lint/type/contract/test/smoke là kiểm tra khác nhau. Nếu code sửa sau lệnh chạy, ghi kiểm tra lại cần thiết; không coi test trong Coding là đã duyệt giai đoạn Unit Test.

## Review, vấn đề và giới hạn

Issue ID/bằng chứng, ảnh hưởng, đề xuất, cờ chặn Unit Test gate và lý do; phần chưa xác minh/ngoại lệ đã được chấp nhận thực; thay đổi baseline/phê duyệt bước sau bị ảnh hưởng nếu sửa code cũ.

## Hướng dẫn build/chạy và trình duyệt

Lệnh thực, cấu hình mẫu không bí mật, migration nếu có và môi trường cần thiết; phân biệt hướng dẫn với hành động đã thực hiện. Vị trí manifest/code snapshot/diff. Chờ câu `Duyệt coding vN của <project-id>`; không tự commit/push/deploy hoặc chuyển Unit Test trong single_stage.

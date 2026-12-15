# Kế hoạch kiểm thử — Unit / Integration / System

> Mẫu chưa điền; chọn stage thực, xóa hướng dẫn không liên quan. Không phải kết quả chạy hoặc phê duyệt.

## Phạm vi và metadata

project_id hiện có; stage; version; chế độ author-and-run/plan-only/run-only/review-only; nguồn skill thực dùng; scope trong/ngoài; ưu tiên theo rủi ro và tiêu chí vào/ra đã thống nhất.

## Baseline kế thừa

| Stage | Version | Manifest/hash thực | Approval event đối chiếu | Chuỗi input nhất quán? | Còn hiệu lực? |
| --- | --- | --- | --- | --- | --- |

Requirement/Specification/Architecture/Detail Design/Coding; thêm Unit Test cho IT và Unit+IT cho System Test. Candidate code/build thực và thay đổi chưa commit nếu có.

## Chiến lược và truy vết

| Test ID | REQ/NFR | SPEC/AC | ARCH/DD | Đối tượng/ranh giới | Kỹ thuật/loại test | Thực/mô phỏng | Ưu tiên |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Môi trường và dữ liệu

Runtime/framework/tool version, cấu hình không bí mật, endpoint/test namespace/DB/image digest khi liên quan; dữ liệu/seed/clock/timezone; setup/readiness/timeout; tài nguyên run sở hữu, cleanup và quyền; phần khác môi trường mục tiêu. Không ghi credentials thật.

## Thực thi và evidence

Suite/filter/lệnh thực; working directory; log/report/trace/screenshot/coverage cần thu; số liệu dự kiến chỉ là kế hoạch, chưa ghi actual/PASS. Chọn cách kiểm chứng NFR theo ngưỡng/điều kiện đã duyệt. Ghi cách xử lý setup fail/flaky/retry và các điểm chặn.

## Trình duyệt

Vị trí case/report/manifest; câu hỏi và ngoại lệ cần xác nhận; không tự duyệt hoặc chuyển bước từ kế hoạch chưa chạy.

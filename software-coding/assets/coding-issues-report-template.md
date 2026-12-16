# Báo cáo vấn đề Coding

> Mẫu chưa điền. Review-only không tự sửa nguồn/state/phê duyệt. Nội dung chưa kiểm chứng phải mang nhãn nghi vấn hoặc chưa xác minh.

## Phạm vi

Workspace hiện tại; project_id nếu có; review-id; code revision/hash/diff; baseline Requirement/Spec/Architecture/DD; tệp/nguồn đã đọc và phần chưa truy cập; review tĩnh hay có chạy lệnh; giới hạn; báo cáo trước nếu có.

## Kết quả kiểm tra và phát hiện

Đối chiếu [SE-01…SE-10](../../software-lifecycle/references/engineering-coding-standards.md), lồng [ma trận tiêu chuẩn](../../software-lifecycle/assets/engineering-standards-review-template.md) và phân biệt review tĩnh với test đã chạy. Ghi issue có căn cứ về phạm vi/tương thích, code trùng lặp/complexity, DI/pattern, validation/quyền/lỗi/secrets, performance, Unit/Integration/E2E, Lint/Static Analysis/warnings và tài liệu. Báo cả kết quả sạch trong Excel; không tự chạy lệnh/sửa nguồn ngoài quyền của review-only.

| Issue ID | Nhóm / Severity | REQ/SPEC/AC/ARCH/DD | Vị trí và bằng chứng thực | Ảnh hưởng | Đề xuất/cách xác minh | Chặn Unit Test gate? Vì sao? | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- | --- |

Cờ chặn nghĩa là chưa đủ điều kiện duyệt Coding, không cấm chạy test cần cho chẩn đoán/sửa lỗi. Phân biệt lỗi đã tái hiện với nghi vấn đọc mã. Không ghi log có bí mật/dữ liệu thật nhạy cảm.

## Kiểm tra lại sau sửa

| Issue ID | Trạng thái trước | Trạng thái mới | Revision mới | Bằng chứng còn tồn/đã sửa/tái xuất hiện/chưa xác minh |
| --- | --- | --- | --- | --- |

## Tổng hợp và bước đề nghị

Số vấn đề thực tế theo severity/trạng thái; phần chưa kiểm chứng; câu hỏi/đề xuất/ngoại lệ cần xác nhận. Không có phát hiện không đồng nghĩa đã qua Unit/IT/System/UAT hoặc được người dùng duyệt. Dừng ở report trong review-only.

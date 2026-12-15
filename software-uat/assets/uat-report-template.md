# Báo cáo kết quả UAT

> Mẫu chưa điền. Chưa có actual/evidence thì chưa có kết quả; report của AI không tự là nghiệm thu khách hàng.

## Phạm vi và định danh

project_id; report version/run-id; candidate/build/digest; baseline đã đối chiếu; suite/scenario version/hash; môi trường/dữ liệu; người thực hiện hoặc nguồn cung cấp evidence thực; nguồn skill; phần chưa xác minh.

## Kết quả theo kịch bản

| UAT ID | REQ/SPEC/AC | Vai trò/điều kiện | Expected | Actual | PASS/FAIL/BLOCKED/NOT_RUN | Evidence/nguồn/thời điểm | Issue |
| --- | --- | --- | --- | --- | --- | --- | --- |

Tổng hợp số case thực trong scope và phần chưa chạy; giữ các lần retry/retest, không chỉ lấy lần cuối. Mức đáp ứng tiêu chí nghiệp vụ tách khỏi kết quả kỹ thuật của các cổng trước.

## Lỗi, giới hạn và retest

| Issue ID | Candidate/case | Bằng chứng | Ảnh hưởng/severity | Đề xuất | Chặn nghiệm thu? Vì sao? | Trạng thái / evidence retest |
| --- | --- | --- | --- | --- | --- | --- |

Phạm vi chưa kiểm tra, dữ liệu/môi trường khác mục tiêu, nguyên nhân chưa chứng minh và ngoại lệ cần quyết định. Không sửa trạng thái test lỗi thành PASS vì được chấp nhận rủi ro.

## Trình nghiệm thu

Liên kết biên bản dự thảo và manifest đúng bản; nêu câu hỏi/điều kiện còn mở và trạng thái lifecycle phù hợp. Chưa có xác nhận hợp lệ thì decision=pending, chưa approved. Không tự bàn giao hoặc deploy.

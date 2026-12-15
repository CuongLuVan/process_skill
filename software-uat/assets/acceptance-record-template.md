# Biên bản nghiệm thu UAT — dự thảo

> Không điền tên/chữ ký/quyết định dự kiến như đã xảy ra. Mẫu này không phải xác nhận của khách hàng. Chỉ ghi sự kiện thực; quyết định cuối ghi vào approval log ngoài snapshot khi thích hợp.

## Bản và phạm vi được trình

- Project / UAT version:
- Candidate/build/digest/config:
- Scope trong/ngoài và REQ/SPEC/AC:
- Report/scenario/evidence/manifest path/hash đã đối chiếu:
- Kết quả còn FAIL/BLOCKED/NOT_RUN và giới hạn:

## Chủ thể và quyết định

- Người/vai trò có quyền quyết định, nguồn xác định quyền thực:
- Decision: pending / accepted / accepted_with_conditions / rejected — chỉ chọn theo xác nhận thật:
- Phạm vi được chấp nhận/từ chối và lý do:
- Nguồn xác nhận/nguyên văn liên quan, thời điểm thật nếu có:
- Approval event liên kết sau khi ghi nhận, không bịa ID:

## Ngoại lệ và điều kiện nếu có

| Issue/condition ID | Nội dung/rủi ro | Phạm vi cho phép | Việc theo dõi | Người phụ trách/hạn nếu đã thống nhất | Xác nhận thực |
| --- | --- | --- | --- | --- | --- |

Ngoại lệ không đổi test lỗi thành PASS hoặc tự miễn tiêu chí bắt buộc. Chưa có quyết định thì để pending; đủ điều kiện trình có thể awaiting_approval, thiếu kết quả/thẩm quyền/điểm chặn thì blocked. Nghiệm thu UAT không đồng nghĩa nhận bàn giao hoặc quyền go-live.

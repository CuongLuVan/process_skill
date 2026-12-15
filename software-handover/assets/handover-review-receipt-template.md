# Review và xác nhận bàn giao — dự thảo

> Không tự điền chữ ký, tên, thời điểm hoặc quyết định của người nhận. Review-only không sửa nguồn/state hoặc tự gửi gói ra ngoài.

## Phạm vi review

project_id nếu có; handover version; package/manifest/hash thực; candidate nghiệm thu; inventory/tài liệu đã đọc; phần chưa truy cập; nguồn hướng dẫn skill và giới hạn.

## Phát hiện

| Issue ID | Artifact/baseline | Vị trí/evidence | Ảnh hưởng/severity | Đề xuất | Blocks completion? Vì sao? | Trạng thái/retest |
| --- | --- | --- | --- | --- | --- | --- |

Phân biệt missing, inaccessible và not_checked. Không phát hiện vấn đề chỉ nghĩa trong scope đã review. Lỗi/ngoại lệ test giữ nguyên trạng thái thật.

## Sự kiện tiếp nhận thực

| Sự kiện | Người/vai trò thực | Scope/version/hash | Nguồn xác nhận/thời điểm thực | Giới hạn/điều kiện |
| --- | --- | --- | --- | --- |

Ghi đúng sự kiện xảy ra: nhận file, mở/đọc, kiểm build/chạy, tiếp nhận trách nhiệm hoặc duyệt Handover. Không suy ra sự kiện sau từ sự kiện trước. Nếu chưa có xác nhận thì ghi pending, không bịa bằng chứng.

## Trình duyệt và kết luận

Điểm chặn, ngoại lệ/việc theo dõi có xác nhận thật, người có quyền chấp nhận gói và câu duyệt đúng version. Quyết định cuối ghi approval event append-only ngoài snapshot; không sửa gói đã đóng để chèn nhãn approved. Chỉ approved và không còn blocker mới completed, không đồng nghĩa go-live/production đã triển khai.

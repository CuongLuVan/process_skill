# Specification — tên phạm vi/tính năng

> Mẫu chưa điền. Rút gọn phần không liên quan, không điền giả định thành dữ kiện đã xác nhận. Đây là đầu ra giai đoạn Specification, chưa phải Architecture, kế hoạch coding hay kết quả test.

## Metadata và baseline

- project_id hiện có:
- stage: specification
- version / status:
- Requirement đầu vào và bằng chứng duyệt còn hiệu lực:
- input_baselines / đường dẫn / SHA-256 thực:
- skill_name: software-specification
- skill_path / skill_sources:
- Repo URL nếu thực sự biết, đã loại thông tin xác thực:

## Mục tiêu và phạm vi

Mục tiêu, lý do, trong/ngoài phạm vi và ràng buộc đã thống nhất. Spec gọn có thể gộp mục này với tiêu chí thành công nhưng không bỏ baseline/truy vết.

## Tiêu chí thành công

| ID hiện có hoặc mới | Kết quả quan sát/đo được | Điều kiện/ngưỡng đã thống nhất | REQ/NFR liên quan | Cách kiểm chứng dự kiến |
| --- | --- | --- | --- | --- |

## Đặc tả hành vi

| SPEC ID | REQ/NFR nguồn | Actor | Điều kiện trước | Hành vi/nghĩa vụ | Kết quả sau | Luồng thay thế/lỗi |
| --- | --- | --- | --- | --- | --- | --- |

Thêm user scenario/story, lý do ưu tiên, quy tắc và bảng chuyển trạng thái chỉ khi cần. Với nghĩa vụ bắt buộc/cấm/khuyến nghị/tùy chọn, giữ từ ngữ nhất quán với yêu cầu gốc.

## Tiêu chí nghiệm thu

| AC ID | SPEC ID và REQ/NFR | Given / điều kiện | When / sự kiện | Then / expected result | Thành công/biên/lỗi |
| --- | --- | --- | --- | --- | --- |

Tái sử dụng AC hiện có khi cùng nội dung; ghi quan hệ chi tiết hóa nếu tạo AC mới. Đây là kịch bản chưa thực thi, không tự điền PASS.

## Dữ liệu, giao diện và tương thích — khi liên quan

Thực thể/thuộc tính logic, quy tắc/validation, đầu vào/đầu ra thành công/lỗi cần để hiểu hành vi; tham chiếu hợp đồng hiện có. Nêu tác động tới người dùng/giao diện/dữ liệu cũ. Không tự thiết kế bảng/index DB, stack, route API mới hoặc module/thuật toán ở đây.

## NFR và chiến lược kiểm chứng

| NFR nguồn | Nghĩa vụ/ngưỡng giữ theo baseline | Điều kiện/đơn vị | SPEC/AC liên quan | Loại bằng chứng và bước test dự kiến |
| --- | --- | --- | --- | --- |

Nếu phần này không liên quan, nêu lý do; nếu thiếu ngưỡng quan trọng, ghi câu hỏi chặn. Không gọi lệnh chưa tồn tại hoặc test chưa chạy là bằng chứng thực tế.

## Ràng buộc, giả định, rủi ro và câu hỏi

| ID | Loại | Nội dung/nguồn | SPEC/AC bị ảnh hưởng | Cần xác nhận gì? | Chặn Architecture? Vì sao? | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- |

## Truy vết và kết quả rà soát

| REQ/NFR | SPEC | AC/tiêu chí thành công | Phạm vi hoặc lý do không áp dụng |
| --- | --- | --- | --- |

Ghi kiểm tra đã thực hiện, báo cáo vấn đề nếu có, điểm chặn, thay đổi so với bản trước và đường dẫn manifest. Chưa điền phê duyệt hoặc chữ ký khi chưa có xác nhận thật. Dừng ở cổng duyệt Specification.

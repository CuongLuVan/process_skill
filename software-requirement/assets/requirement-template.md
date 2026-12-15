# Requirement — tên dự án

> Mẫu điền theo dự án, không phải kết quả đã xác nhận. Xóa hướng dẫn sau khi điền; ghi câu hỏi/giới hạn thay vì bịa dữ kiện. Nguồn phương pháp và giấy phép: [sources](../references/sources.md) trong bộ skill; khi sao chép mẫu ra hồ sơ dự án, thay liên kết này bằng URL nguồn phù hợp hoặc metadata nguồn skill, không giữ đường dẫn tương đối đã mất hiệu lực.

## Metadata

- project_id:
- stage: requirement
- version:
- status:
- input_baselines / nguồn tài liệu:
- skill_name: software-requirement
- skill_path:
- skill_sources: đường dẫn và SHA-256 của hướng dẫn thực sự dùng

## Vấn đề, mục tiêu và phạm vi

Mô tả vấn đề, kết quả cần đạt và cách đánh giá thành công. Ghi rõ trong phạm vi/ngoài phạm vi, ràng buộc, phụ thuộc và thuật ngữ.

## Stakeholder và hiện trạng

| Vai trò | Nhu cầu/bị ảnh hưởng | Người đại diện nếu biết | Quyền quyết định/xác nhận |
| --- | --- | --- | --- |

AS-IS/TO-BE nếu thay quy trình hiện hữu; nêu thông tin quan sát thực và suy luận riêng.

## Danh sách yêu cầu

| ID | Mô tả một nghĩa vụ | Mục tiêu/nguồn | Ưu tiên | AC liên quan | Phụ thuộc | Trạng thái xác nhận |
| --- | --- | --- | --- | --- | --- | --- |

NFR bổ sung chỉ tiêu, đơn vị, điều kiện đo và cách kiểm chứng. Ngưỡng chưa thống nhất phải có câu hỏi tương ứng. Không thay các quy tắc nghiệp vụ bằng quyết định kỹ thuật.

## Tiêu chí nghiệm thu

| AC ID | REQ/NFR | Điều kiện ban đầu | Sự kiện/thao tác | Kết quả quan sát được | Thành công/ngoại lệ |
| --- | --- | --- | --- | --- | --- |

Nếu hữu ích, thêm kịch bản Given/When/Then; ghi “chưa thực thi”, không điền PASS.

## Giả định, câu hỏi và quyết định

| ID | Loại | Nội dung | Yêu cầu bị ảnh hưởng | Chặn Spec? | Người trả lời nếu biết | Nguồn/kết luận |
| --- | --- | --- | --- | --- | --- | --- |

## Backlog khi được yêu cầu

| Epic/Feature/Story ID | Nhu cầu nghiệp vụ | REQ/NFR | AC | Ưu tiên |
| --- | --- | --- | --- | --- |

Không điền technical task, story point hoặc thời hạn không có cơ sở.

## Kết quả rà soát và phê duyệt

Ghi phần đã kiểm tra, thiếu sót/điểm chặn, khác biệt so với bản trước và bước sau bị ảnh hưởng. Ghi vị trí manifest. Chờ câu duyệt đúng project_id/version; chưa điền tên/chữ ký hoặc trạng thái approved khi chưa có bằng chứng.

Nếu có vấn đề cần theo dõi, đính kèm báo cáo vấn đề Requirement: Issue ID, vị trí/bằng chứng, mức độ, ảnh hưởng, đề xuất/câu hỏi, cờ chặn Spec và trạng thái. Ghi đường dẫn báo cáo thực sau khi tạo, đưa vào manifest cùng phiên bản. Không coi báo cáo review là bằng chứng khách hàng đã phê duyệt.

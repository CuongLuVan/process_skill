# Rà soát và báo cáo vấn đề Requirement

Áp dụng trong repo hiện tại, dùng dữ liệu đã có hoặc tài liệu được người dùng chỉ rõ. Đây là chế độ review của software-requirement, không phải khởi tạo một dự án phần mềm mới.

## Chọn đầu vào và phạm vi

1. Đọc quy định repo; tìm tài liệu Requirement thực, AC, NFR, glossary, nguồn khách hàng và báo cáo cũ liên quan. Nếu có hồ sơ lifecycle, dùng project_id/baseline hiện có. Không tự tạo project_id hay state chỉ để chạy review.
2. Nếu có nhiều bộ Requirement không thể chọn từ ngữ cảnh, hỏi chọn bộ trước khi ghi báo cáo. Nếu không có tài liệu thực, báo thiếu đầu vào; chỉ hướng dẫn nguồn cần cung cấp. Không điền mẫu bằng một dự án minh họa rồi báo đó là kết quả rà soát.
3. Ghi rõ những tệp/phiên bản đã đọc, phạm vi chưa đọc và tài liệu tham chiếu không có quyền truy cập. Đường dẫn, mục/ID, dòng khi có và SHA-256 thực giúp gắn kết luận với đúng baseline. Không bịa hash, nguồn hay câu khách hàng đã nói.
4. Chỉ dùng phát hiện có bằng chứng. Tách “thiếu thông tin cần hỏi” khỏi “mâu thuẫn đã chứng minh”. Không coi một nội dung không tìm thấy trong phạm vi đã đọc là chắc chắn không tồn tại ở mọi nơi.

## Các nhóm vấn đề

| Nhóm | Dấu hiệu cần kiểm tra |
| --- | --- |
| Mơ hồ | Từ nhiều nghĩa, điều kiện/kết quả không rõ, thuật ngữ chưa định nghĩa |
| Thiếu nội dung | Thiếu actor, quyền, trạng thái, luồng ngoại lệ hoặc quy tắc cần để hiểu yêu cầu |
| Mâu thuẫn | Hai nội dung đưa ra kết quả hoặc ràng buộc không thể đồng thời đúng trong cùng điều kiện |
| Không kiểm chứng được | AC thiếu expected result; NFR có tính từ định tính nhưng chưa có chỉ tiêu/điều kiện kiểm chứng |
| Thiếu nguồn/xác nhận | Yêu cầu không rõ xuất xứ hoặc giả định được viết như quyết định đã thống nhất |
| Trùng lặp | Nhiều yêu cầu cùng nghĩa nhưng khó xác định bản chuẩn, có nguy cơ sửa lệch |
| Thiếu truy vết | Mục tiêu/REQ/NFR/AC không nối được; khi review bước đầu không yêu cầu code/test tương lai đã tồn tại |
| Phạm vi/phụ thuộc | Yêu cầu vượt phạm vi, phụ thuộc chưa xác nhận hoặc hạn chế khả thi chưa được làm rõ |

Không bắt mọi nhóm đều có lỗi. Không thêm nghĩa vụ pháp lý, stack hay con số tùy ý để tạo phát hiện.

## Nội dung mỗi phát hiện

Giữ mã ổn định `REQ-ISSUE-001` hoặc mã có sẵn trong dự án. Mỗi vấn đề gồm loại, mức độ, baseline, REQ/NFR/AC liên quan, vị trí/bằng chứng, giải thích ảnh hưởng, câu hỏi/đề xuất sửa, chặn Spec hay không kèm lý do, trạng thái và người xử lý nếu thực sự được cung cấp. Đề xuất không phải quyết định đã duyệt.

Mức độ và cờ chặn là hai thuộc tính riêng:

- Critical: ảnh hưởng nghiêm trọng tới mục tiêu trọng yếu hoặc ràng buộc bắt buộc đã xác nhận; cần nêu bằng chứng, không dùng mức này cho mọi chỗ thiếu.
- Major: thiếu/mâu thuẫn làm thay đổi đáng kể hành vi hoặc ngăn viết Spec đúng.
- Minor: lỗi cục bộ, không làm thay đổi cách hiểu quan trọng của phạm vi hiện tại.
- Observation: khuyến nghị hoặc điều cần xác nhận, chưa đủ bằng chứng là lỗi.

`blocks_spec=true` chỉ khi chưa thể viết/duyệt Spec đúng cho phạm vi liên quan; giải thích điều kiện mở chặn. Không suy ra cờ này chỉ từ tên severity. Một câu hỏi có thể chặn dù chưa phải lỗi được xác nhận.

Trạng thái vấn đề: open, needs_clarification, resolved, accepted_exception, not_reproduced. Giữ ID qua các lần review; dùng ID mới cho vấn đề khác, không tái sử dụng ID đã đóng. Ngoại lệ chỉ accepted_exception khi có xác nhận rõ của người dùng cùng phạm vi/rủi ro; không tự coi đó là đã sửa. Chưa có người phụ trách thì để unassigned, không giao việc hoặc nhắn cho người khác.

## Lưu báo cáo và đối chiếu lần trước

Dùng [mẫu báo cáo](../assets/requirement-issues-report-template.md), chỉ điền dữ kiện có thật. Nếu chỉ yêu cầu trả lời trong chat thì báo cáo trong chat. Nếu cần lưu tệp:

- Có hồ sơ lifecycle: lưu tại `<lifecycle-root>/requirement/reviews/<review-id>/report.md`.
- Chưa có hồ sơ lifecycle: dùng thư mục review hiện có của repo; nếu chưa có, lưu `docs/requirements/reviews/<review-id>/report.md` trong repo hiện tại. Không tạo state, approvals hay scaffold dự án mới.
- Review-id là định danh duy nhất; giữ báo cáo cũ, không ghi đè lần trước. Chỉ tạo thư mục khi có yêu cầu thực hiện/lưu review và có đầu vào thực.
- Khi báo cáo là đầu ra kèm một bản Requirement đang được tạo/sửa, đặt cùng phiên bản và liệt kê trong manifest của bản đó thay vì sửa snapshot đã duyệt.

Tóm tắt số vấn đề theo mức độ/trạng thái từ danh sách thực. Nếu không tìm thấy vấn đề, viết “Không phát hiện vấn đề trong phạm vi đã rà soát”, nêu hạn chế; không suy ra Requirement hoàn chỉnh hoặc đã được duyệt. Nếu có điểm chặn thì chỉ kết luận “Chưa đủ căn cứ chuyển Spec trong phạm vi được rà soát”.

Khi review lại, đọc báo cáo cũ và baseline mới, giữ nguyên phát hiện lịch sử; ghi trạng thái hiện tại cùng bằng chứng và thay đổi. Nếu vấn đề tái xuất hiện, mở lại cùng ID và ghi lần tái xuất hiện. Nếu không đọc được nguồn để kiểm tra, giữ trạng thái trước và ghi chưa xác minh; không đổi thành resolved/not_reproduced do thiếu quyền hoặc thiếu tệp. Báo cáo không thay thế chạy test, không tự duyệt Requirement hoặc tự sửa phê duyệt cũ.

Trong chế độ chỉ report, không sửa tài liệu nguồn, code, state, approvals hay tự thực hiện đề xuất. Nếu người dùng giao cả sửa và review lại, tạo bản Requirement mới, xử lý tác động theo quy tắc chung rồi lập báo cáo mới để chờ duyệt.

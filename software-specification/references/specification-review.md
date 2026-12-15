# Rà soát và report vấn đề Specification

## Phạm vi

Review trong repo hiện tại bằng Spec, Requirement, AC và nguồn liên quan thực sự đọc được. Dùng [mẫu báo cáo](../assets/specification-issues-report-template.md). Chế độ chỉ report không sửa Spec, Requirement, state, approvals, code hoặc tự chuyển Architecture. Không bắt buộc đầu vào review là bản đã duyệt; phải ghi tình trạng/baseline và giới hạn nếu chưa đủ nguồn.

Nếu chỉ có skill/mẫu chưa điền thì báo chưa có Spec thực để review, không tự tạo dự án hoặc coi placeholder trong mẫu là lỗi khách hàng. Nếu chưa có Requirement hoặc bằng chứng duyệt, có thể nhận xét chất lượng bản nháp nhưng không kết luận truy vết đầy đủ hay cho phép chuyển bước.

## Checklist theo phạm vi thực

| Nội dung | Câu hỏi kiểm tra |
| --- | --- |
| Baseline | Spec dùng Requirement nào, phiên bản/hash nào, còn phê duyệt hợp lệ không? |
| Mục tiêu/phạm vi | Mục tiêu và kết quả quan sát được rõ chưa? Có hành vi tự mở rộng/ngoài phạm vi không? |
| Truy vết | Mỗi REQ/NFR có SPEC/AC? Mỗi SPEC/AC có nguồn? Có liên kết sai hoặc mục mồ côi không? |
| Hành vi | Actor, điều kiện, kết quả và quy tắc có nhất quán giữa các luồng/trạng thái không? |
| AC | Có expected result kiểm chứng được, bao gồm nhánh lỗi/biên liên quan không? |
| NFR | Ngưỡng/đơn vị/điều kiện/cách kiểm chứng rõ và không bị thay đổi trái baseline? |
| Dữ liệu/giao diện | Các khái niệm và hợp đồng cần để hiểu hành vi đủ rõ, thành công/lỗi nhất quán? |
| Tương thích | Thay đổi có xét hành vi/giao diện/dữ liệu cũ thuộc phạm vi không? |
| Giả định/câu hỏi | Có quyết định quan trọng bị giấu như giả định hoặc câu hỏi chặn chưa xử lý không? |
| Ranh giới giai đoạn | Có tự chọn kiến trúc/triển khai hoặc trình kết quả test chưa thực thi không? |

Checklist là kiểm tra nội dung, không chỉ sự tồn tại của heading. Với phần không liên quan, ghi not_applicable/lý do thay vì báo thiếu. Không đòi code/test của các bước tương lai đã tồn tại. Không khẳng định kiểm tra tự động nếu chỉ đọc bằng AI; script nguồn chưa được cài/chạy không phải công cụ đã sử dụng.

## Ghi phát hiện và xử lý lại

Mỗi phát hiện có mã ổn định `SPEC-ISSUE-001` hoặc mã dự án hiện có, loại, severity, REQ/NFR/SPEC/AC liên quan, vị trí/bằng chứng, baseline, ảnh hưởng, đề xuất/câu hỏi, trạng thái và `blocks_architecture` kèm lý do. Với mâu thuẫn, nêu các vị trí xung đột cụ thể; với thiếu thông tin, nêu phạm vi đã đọc và điều cần xác nhận, không coi đó là mâu thuẫn được chứng minh.

Severity: Critical cho ảnh hưởng nghiêm trọng tới mục tiêu/ràng buộc trọng yếu có bằng chứng; Major cho sai/thiếu có thể làm thiết kế sai; Minor cho vấn đề cục bộ không đổi nghĩa quan trọng; Observation cho khuyến nghị hoặc điều chưa đủ bằng chứng là lỗi. Cờ chặn là quyết định riêng dựa trên việc có thể thiết kế đúng trong phạm vi hay chưa, không tự suy ra từ tên severity.

Trạng thái: open, needs_clarification, resolved, accepted_exception, not_reproduced. Chỉ resolved sau kiểm tra bản sửa; giữ ID khi cùng vấn đề tồn tại/tái xuất hiện. Thiếu nguồn/quyền để kiểm tra thì ghi chưa xác minh, không đóng vấn đề. accepted_exception cần xác nhận thực về phạm vi/rủi ro, không phải đã sửa và không tự làm thay đổi phê duyệt giai đoạn. Không bịa người phụ trách hoặc gửi thông báo bên ngoài.

## Nơi lưu và kết luận

Nếu người dùng chỉ cần trả lời chat, báo cáo tại chat. Khi lưu, dùng đường dẫn review đã có; mặc định `<lifecycle-root>/specification/reviews/<review-id>/report.md` nếu có hồ sơ. Chưa có hồ sơ thì dùng `docs/specifications/reviews/<review-id>/report.md` trong repo hiện tại, không tạo project_id/state mới chỉ để review. Review-id duy nhất; giữ báo cáo cũ.

Nếu kết quả review đi kèm Spec đang được tạo/sửa, lưu trong cùng thư mục phiên bản và manifest. Review độc lập không sửa snapshot đã duyệt. Báo cáo lại sau sửa phải ghi baseline mới và so sánh Issue ID; không dùng kết luận cũ cho nội dung đã thay đổi.

Tóm tắt số vấn đề từ danh sách thực, các điểm chặn và việc cần xác nhận. Không phát hiện vấn đề chỉ có nghĩa trong phạm vi đã đọc; không chứng minh toàn hệ thống đúng hoặc tài liệu được người dùng duyệt. Khi được giao cả sửa và review lại, tạo bản Spec mới, đánh giá tác động và chờ duyệt như quy tắc chung; không tự sửa Requirement đầu vào để tránh điểm chặn.

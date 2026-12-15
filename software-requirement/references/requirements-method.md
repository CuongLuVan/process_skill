# Phân tích Requirement trong quy trình hiện tại

Tài liệu phương pháp được điều chỉnh và viết lại bằng tiếng Việt cho bộ skill này. Nguồn, thay đổi và giấy phép CC BY-SA 4.0: [sources.md](sources.md). Không yêu cầu cài các repository nguồn.

## Khai thác và xác nhận

Đọc bối cảnh trước, xác định câu hỏi chưa có đáp án thay vì đưa một bảng phỏng vấn chung cho mọi dự án. Giữ phân biệt giữa phát biểu khách hàng, nhận định rút ra và đề xuất của AI. Tóm tắt điều đã hiểu để người dùng sửa; sự đồng ý với một ý tưởng không thay phê duyệt toàn bộ Requirement.

Chọn kỹ thuật theo thông tin thiếu: hỏi đại diện người dùng về công việc thực, xem mẫu biểu/dữ liệu đã ẩn thông tin nhạy cảm, đọc tài liệu hiện có, hoặc walkthrough một tình huống nghiệp vụ. Chỉ ghi kết quả phỏng vấn/quan sát khi thực sự diễn ra. Không tự liên hệ stakeholder bên ngoài.

Nếu thay quy trình hiện có, AS-IS ghi ai làm gì, đầu vào/đầu ra và điểm khó; TO-BE ghi thay đổi mong muốn. Không coi cách hệ thống hiện tại hoạt động là yêu cầu đã được khách hàng xác nhận.

## Phân tích và tổ chức

Tách chức năng REQ, chất lượng NFR, quy tắc nghiệp vụ và ràng buộc. Dùng quy ước mã hiện có nếu dự án đã có; không đổi mã hoặc tạo thêm một hệ mã cạnh tranh. Bổ sung stakeholder bị ảnh hưởng, người quyết định và bên xác nhận nghiệm thu khi có thông tin thật.

Mỗi REQ/NFR lưu tối thiểu: id, mô tả, mục tiêu/lý do, nguồn, ưu tiên, tiêu chí AC, phụ thuộc và trạng thái xác nhận. Một câu chứa nhiều nghĩa vụ độc lập nên tách để có thể xác nhận và kiểm tra riêng. Nêu rõ những trường hợp không thuộc phạm vi.

Với “nhanh”, “dễ dùng”, “ổn định”: cần chỉ tiêu, đơn vị, điều kiện và cách kiểm chứng. Nếu chưa có con số khách hàng chấp nhận, ghi đề xuất và câu hỏi chặn; không tự biến đề xuất thành yêu cầu đã thống nhất. Chỉ phân tích nhóm NFR có liên quan: hiệu năng, khả dụng, quyền truy cập, bảo mật, lưu trữ dữ liệu, khả năng tiếp cận hoặc vận hành. Không tự gán nghĩa vụ pháp lý theo quốc gia của một ví dụ nguồn.

Đánh giá khả thi từ ràng buộc thật: thời gian, ngân sách, hệ thống phụ thuộc và dữ liệu. Không bịa ước lượng hay cho rằng AI đã xác minh tích hợp chỉ vì đọc tài liệu. Chưa rõ khả thi thì nêu điều cần khảo sát; không tự chạy spike/coding trước các cổng duyệt.

## Diễn đạt và tiêu chí nghiệm thu

Giữ ngôn ngữ nghiệp vụ dễ đọc. EARS là lựa chọn khi câu yêu cầu cần chỉ rõ ngữ cảnh: hành vi luôn áp dụng, sự kiện kích hoạt, trạng thái đang duy trì, tình huống không mong muốn, hoặc tính năng tùy chọn. Không ép mọi câu vào mẫu EARS.

Ví dụ tự tạo, chưa phải dữ kiện của dự án: “Khi thủ kho xác nhận hủy một phiếu còn ở trạng thái nháp, hệ thống phải chuyển phiếu sang trạng thái đã hủy.” Cần hỏi riêng quyền hủy và quy tắc cho trạng thái khác nếu nguồn chưa quy định; không suy ra chúng từ ví dụ.

AC có mã riêng và liên kết REQ/NFR. Có thể dùng Given/When/Then cho tình huống: điều kiện ban đầu, thao tác/sự kiện, kết quả quan sát được. Bao gồm thành công và ngoại lệ liên quan nhưng không thiết kế toàn bộ suite Unit/IT/System/UAT ở bước này. Nội dung Gherkin là tiêu chí dự kiến, không chứng minh test PASS.

Nếu cần backlog, Epic/Feature/User Story phải nối về REQ/AC. Backlog biểu diễn cách chia phạm vi, không thay thế tài liệu yêu cầu. Mức chi tiết phù hợp đợt triển khai gần; không bắt mọi dự án phải dùng Scrum, story point hay công cụ quản lý cụ thể.

## Rà soát trước duyệt

Khi cần lập báo cáo vấn đề hoặc kiểm tra lại sau sửa, áp dụng [requirement-review.md](requirement-review.md). Chế độ chỉ report giữ nguyên tài liệu nguồn và trạng thái phê duyệt; mỗi phát hiện phải gắn với baseline và bằng chứng cụ thể.

- Mỗi mục tiêu trong phạm vi đã có yêu cầu tương ứng hoặc lý do chưa xử lý.
- Mỗi REQ/NFR có nguồn, nghĩa vụ rõ và tiêu chí quan sát/đo được; đề xuất vẫn được gắn nhãn.
- Vai trò, trạng thái dữ liệu, luồng thành công/ngoại lệ không mâu thuẫn giữa các yêu cầu.
- Câu hỏi chưa trả lời có mức chặn, người trả lời nếu biết và liên kết yêu cầu bị ảnh hưởng; không giấu bằng chữ TBD trong một bản được gọi là hoàn chỉnh.
- Phạm vi ngoài, phụ thuộc, giới hạn và quyết định khách hàng được ghi nhận; không có tên người duyệt hoặc xác nhận bịa đặt.

Có thể sửa nhiều vòng trước khi trình. Duyệt Requirement chỉ xác lập đầu vào cho Spec; không đồng nghĩa duyệt đặc tả/kiến trúc chưa tồn tại. Áp dụng phiên bản, manifest và đánh giá tác động theo quy tắc chung khi chạy lại.

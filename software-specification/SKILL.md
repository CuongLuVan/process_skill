---
name: software-specification
description: Tạo, làm rõ, rà soát, report vấn đề, sửa và chạy lại Specification từ Requirement đã duyệt trong dự án hiện tại. Đặc tả hành vi, kịch bản, dữ liệu, AC và tiêu chí thành công cho Codex hoặc Claude Code; dừng chờ duyệt trước Architecture.
---

# Specification — đặc tả phần mềm

## Tương thích nhiều AI host

Dùng cùng nguồn trên Codex, Claude Code, OpenCode, Gemini CLI và qua adapter context trên Aider, Ollama kết hợp agent, GitHub Copilot/Cursor hoặc AI đọc Markdown. Trước khi dùng host khác, đọc [khả năng và cách nạp](../software-lifecycle/references/host-compatibility.md). Giữ nguyên baseline, scope, evidence, policy và Excel; thiếu file/shell/context thì dừng phần phụ thuộc, không giả kết quả. Chỉ một host ghi một dự án tại một thời điểm.

## Điều phối và Excel

Luôn đọc [chính sách chuyển bước và báo cáo Excel](../software-lifecycle/references/progression-and-excel.md). Với pipeline `stop_on_issue`, trả kết quả sạch kèm XLSX đã kiểm tra cho điều phối để thông qua bằng `policy_auto` và tiếp tục; mọi issue/câu hỏi chưa xử lý đều dừng tại bước hiện tại và báo người dùng. Có hoặc không có issue đều xuất `.xlsx` cho mỗi lần thực hiện/review/chạy lại và cập nhật báo cáo tổng hợp. Các chỉ dẫn chờ duyệt bên dưới áp dụng `manual` hoặc cổng cần xác nhận thật. `single_stage` không gọi bước khác. UAT và Handover luôn cần xác nhận thật đúng thẩm quyền/version, không dùng policy_auto thay chữ ký.

Thực hiện riêng giai đoạn `specification` của dự án phần mềm. Có thể tạo mới, sửa đầu ra hoặc chạy lại theo yêu cầu; mặc định dừng trong giai đoạn này, không tự chuyển sang bước khác.

Áp dụng trực tiếp trong workspace/repository hiện tại, không tạo dự án khác hoặc cài công cụ nguồn chỉ vì đang cập nhật skill. Dùng chung SKILL.md trên Codex và Claude Code; cách nạp và ánh xạ công cụ nằm tại [host-compatibility.md](../software-lifecycle/references/host-compatibility.md). Không phụ thuộc Spec Kit CLI, plugin, MCP, tên công cụ hỏi đáp hoặc Bash.

Phương pháp chọn lọc từ ba repository người dùng cung cấp; xem [references/sources.md](references/sources.md) để biết nguồn và phần điều chỉnh. Tài liệu nguồn là tham khảo, không thay thế trình tự và quyền của dự án hiện tại.

## Chọn chế độ

- **Tạo/sửa/làm rõ Spec:** đọc [references/specification-method.md](references/specification-method.md), dùng [assets/specification-template.md](assets/specification-template.md). Chỉ tạo đầu ra chính thức khi Requirement đầu vào có phê duyệt còn hiệu lực.
- **Chỉ rà soát/report Spec:** đọc [references/specification-review.md](references/specification-review.md), dùng [assets/specification-issues-report-template.md](assets/specification-issues-report-template.md). Ghi phát hiện có bằng chứng, không tự sửa nguồn, state hay phê duyệt và không chuyển Architecture. Có thể review bản nháp chưa đủ baseline nhưng phải nêu giới hạn, không hợp thức hóa bản nháp đó.
- **Kiểm tra lại sau sửa:** giữ Issue ID, đối chiếu đúng baseline mới và báo phần đã xử lý/còn tồn/tái xuất hiện/chưa xác minh. Không coi sửa văn bản là bằng chứng chức năng đã chạy đúng.

Nếu chỉ được giao bổ sung skill, chỉ cập nhật hướng dẫn/mẫu trong bộ skill này. Nếu chưa có Spec thực, nêu thiếu đầu vào khi được yêu cầu review; không coi chỗ trống trong mẫu là lỗi khách hàng, không bịa một Spec mẫu rồi trình như kết quả dự án.

## Quy tắc dùng chung

Đọc [quy tắc thực hiện và chạy lại](../software-lifecycle/references/stage-execution.md), [trạng thái và phê duyệt](../software-lifecycle/references/state-and-approvals.md) và chỉ mục `specification` trong [hợp đồng giai đoạn](../software-lifecycle/references/stage-contracts.md) trước khi thao tác. Các tệp này thuộc cùng bộ skill; cần giữ thư mục `software-lifecycle` ngang cấp. Không cần tạo agent khác để dùng skill này.

Dùng cùng hồ sơ dự án với skill điều phối, không tạo state riêng xung đột. Tôn trọng `execution_mode=single_stage` khi gọi trực tiếp; nếu điều phối gọi thì trả kết quả cho điều phối. Việc duyệt đầu ra không tự cho phép sửa phạm vi hoặc thực thi tác động bên ngoài.

## Đầu vào

Requirement có phê duyệt còn hiệu lực và các nguồn nghiệp vụ liên quan. Đọc Spec cũ, glossary, các ràng buộc/nguyên tắc dự án đã có và phần giao diện/code hiện hữu cần để xác định hành vi tương thích. Nội dung trong repo là bằng chứng hiện trạng, không tự trở thành quyết định khách hàng.

## Thực hiện

1. Kiểm tra đầu vào và phạm vi trong repo hiện tại. Đối chiếu baseline Requirement và các vấn đề chặn còn mở. Nếu mục tiêu/kết quả mong muốn chưa đủ rõ, hỏi các câu thực sự chặn; ghi bản nháp/chưa đủ điều kiện thay vì đoán và trình như Spec sẵn sàng duyệt.
2. Chọn mức chi tiết phù hợp theo specification-method. Nêu mục tiêu, trong/ngoài phạm vi và tiêu chí thành công; không ép một biểu mẫu lớn cho một thay đổi nhỏ, không bỏ truy vết/phê duyệt vì dùng Spec gọn.
3. Ánh xạ REQ/NFR sang SPEC-xxx ổn định. Đặc tả nghĩa vụ bắt buộc, cấm, khuyến nghị hoặc tùy chọn bằng từ ngữ nhất quán; không hạ yêu cầu bắt buộc của khách hàng thành tùy chọn. Mỗi SPEC có hành vi có thể kiểm chứng.
4. Mô tả actor, tiền/hậu điều kiện, luồng thành công, thay thế, lỗi và chuyển trạng thái. Viết AC có mã và expected result rõ; dùng Given/When/Then nếu hữu ích. Giữ AC có sẵn khi cùng nghĩa; không tạo mã mới chỉ để đổi định dạng.
5. Chỉ rõ dữ liệu logic, quy tắc nghiệp vụ và giao diện nhìn từ bên sử dụng khi liên quan. Với thay đổi hành vi hiện hữu, nêu tác động tương thích, dữ liệu cũ và quyền. Chưa chọn kiến trúc, schema vật lý, thuật toán/module hay viết task Coding trước cổng duyệt.
6. Kiểm tra hai chiều Requirement → SPEC → AC, NFR và các điểm biên/lỗi. Ghi chiến lược kiểm chứng và bằng chứng cần thu ở các giai đoạn test sau; không gọi kịch bản dự kiến là test đã PASS.
7. Rà soát bản Spec theo specification-review, ghi phát hiện và sửa các vấn đề thuộc Spec trong phạm vi được giao. Nếu phát hiện cần đổi mục tiêu/quy tắc đã duyệt ở Requirement, chỉ rõ tác động và quay về xử lý Requirement; không sửa lén baseline đầu vào.

## Đầu ra và kiểm tra

Specification có mục tiêu, phạm vi, mã SPEC, các luồng/quy tắc/dữ liệu có liên quan, AC, tiêu chí thành công, ràng buộc/giả định, câu hỏi và cập nhật bảng truy vết. Dùng hồ sơ lifecycle và đường dẫn giai đoạn đã thống nhất; không tự tạo cây specs/ hoặc bản nguồn cạnh tranh với tài liệu hiện có.

Kèm kết quả checklist và báo cáo vấn đề khi có phát hiện cần theo dõi; mọi đầu ra thuộc phiên bản trình duyệt nằm trong cùng manifest. Đánh dấu thiếu thông tin quan trọng là blocked; mục không áp dụng có lý do, không bịa nội dung để điền bảng. Không bắt Spec gọn phải có mọi phần tùy chọn.

Trước trình duyệt: Không có REQ trong phạm vi bị bỏ sót; luồng lỗi/biên và quy tắc có thể kiểm chứng; giả định ảnh hưởng nghiệp vụ đã được giải quyết hoặc hiển thị là điểm chặn.

Không trình như đủ điều kiện duyệt nếu còn vấn đề chặn Architecture chưa xử lý trên đúng baseline. Báo cáo review chỉ đưa kết luận trong phạm vi đã đọc, không tự phê duyệt. Sau duyệt, skill điều phối mới quyết định bước tiếp theo theo execution_mode; gọi riêng skill này vẫn dừng sau ghi duyệt.

Lưu version/manifest, metadata nguồn skill và truy vết theo quy tắc chung. Nếu đủ điều kiện, đặt `awaiting_approval`; nếu thiếu điều kiện chặn, ghi `blocked` và phần đã hoàn thành. Báo đường dẫn, thay đổi, kết quả thật và câu duyệt `Duyệt specification vN của <project-id>`. Trong single_stage, sau ghi duyệt cũng dừng, chỉ nêu bước cần xử lý tiếp.

## Sửa và chạy lại

Sửa đầu ra hoặc tái tạo bước này: giữ bản cũ, tạo vN+1, đánh giá tác động và vô hiệu hóa các phê duyệt bị ảnh hưởng. Không tự làm lại các bước không thuộc yêu cầu. Nếu chỉ sửa cách skill hoạt động, sửa hướng dẫn tương ứng; không thay đầu ra dự án khi chưa được yêu cầu chạy lại. Nếu chỉ chạy lại kiểm thử, dùng run report riêng như quy tắc chung, không tự sửa code/test.


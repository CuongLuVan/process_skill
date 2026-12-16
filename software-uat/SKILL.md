---
name: software-uat
description: Lập kế hoạch, hỗ trợ thực hiện, review/report và chạy lại UAT từ baseline đã duyệt trong repo hiện tại. Truy vết tiêu chí nghiệp vụ, ghi evidence và quyết định nghiệm thu thật; dùng Codex/Claude Code, không tự ký hoặc chuyển Handover.
---

# UAT — kiểm thử chấp nhận người dùng

## Tương thích nhiều AI host

Dùng cùng nguồn trên Codex, Claude Code, OpenCode, Gemini CLI và qua adapter context trên Aider, Ollama kết hợp agent, GitHub Copilot/Cursor hoặc AI đọc Markdown. Trước khi dùng host khác, đọc [khả năng và cách nạp](../software-lifecycle/references/host-compatibility.md). Giữ nguyên baseline, scope, evidence, policy và Excel; thiếu file/shell/context thì dừng phần phụ thuộc, không giả kết quả. Chỉ một host ghi một dự án tại một thời điểm.

## Điều phối và Excel

Luôn đọc [chính sách chuyển bước và báo cáo Excel](../software-lifecycle/references/progression-and-excel.md). Với pipeline `stop_on_issue`, trả kết quả sạch kèm XLSX đã kiểm tra cho điều phối để thông qua bằng `policy_auto` và tiếp tục; mọi issue/câu hỏi chưa xử lý đều dừng tại bước hiện tại và báo người dùng. Có hoặc không có issue đều xuất `.xlsx` cho mỗi lần thực hiện/review/chạy lại và cập nhật báo cáo tổng hợp. Các chỉ dẫn chờ duyệt bên dưới áp dụng `manual` hoặc cổng cần xác nhận thật. `single_stage` không gọi bước khác. UAT và Handover luôn cần xác nhận thật đúng thẩm quyền/version, không dùng policy_auto thay chữ ký.

Thực hiện riêng giai đoạn `uat` của dự án phần mềm. Có thể tạo mới, sửa đầu ra hoặc chạy lại theo yêu cầu; mặc định dừng trong giai đoạn này, không tự chuyển sang bước khác.

Đọc [uat-workflow.md](references/uat-workflow.md) và [nguồn tham khảo](../software-lifecycle/references/acceptance-handover-sources.md). Dùng chung SKILL.md trên Codex CLI/IDE và Claude Code; không bắt trình duyệt/plugin/framework cụ thể. Chỉ sửa skill thì không tạo dự án, chạy UAT hoặc ghi xác nhận khách hàng giả.

## Chế độ và mẫu

- Lập kế hoạch/kịch bản: [uat-plan-template.md](assets/uat-plan-template.md), [uat-scenarios-template.csv](assets/uat-scenarios-template.csv); phần chưa chạy là NOT_RUN.
- Hỗ trợ thực hiện hoặc tiếp nhận kết quả thật: [uat-report-template.md](assets/uat-report-template.md), bằng chứng theo [testing-reporting.md](../software-lifecycle/references/testing-reporting.md); không nhầm automation của AI với xác nhận nghiệp vụ.
- Chuẩn bị/ghi nhận nghiệm thu: [acceptance-record-template.md](assets/acceptance-record-template.md), chỉ ghi quyết định khi có thẩm quyền/bằng chứng thực.
- Review/report-only: đọc nguồn và kết quả hiện có, báo vấn đề có bằng chứng; không sửa code, tiêu chí, state/phê duyệt hoặc chạy thao tác có tác động chưa được giao. Rerun kiểm tra đúng candidate và giữ lịch sử.

## Quy tắc dùng chung

Đọc [quy tắc thực hiện và chạy lại](../software-lifecycle/references/stage-execution.md), [trạng thái và phê duyệt](../software-lifecycle/references/state-and-approvals.md) và chỉ mục `uat` trong [hợp đồng giai đoạn](../software-lifecycle/references/stage-contracts.md) trước khi thao tác. Các tệp này thuộc cùng bộ skill; cần giữ thư mục `software-lifecycle` ngang cấp. Không cần tạo agent khác để dùng skill này.

Dùng cùng hồ sơ dự án với skill điều phối, không tạo state riêng xung đột. Tôn trọng `execution_mode=single_stage` khi gọi trực tiếp; nếu điều phối gọi thì trả kết quả cho điều phối. Việc duyệt đầu ra không tự cho phép sửa phạm vi hoặc thực thi tác động bên ngoài.

## Đầu vào

Requirement, Specification, Architecture, Detail Design, Coding, Unit Test, Integration Test và System Test đã duyệt còn hiệu lực trên candidate phù hợp; tiêu chí/phạm vi nghiệm thu và đại diện người dùng/người có quyền quyết định theo thông tin thật. Kiểm manifest/hash/approval event và chuỗi input_baselines, không ghép các nhãn approved của các phiên bản không nhất quán. Thiếu đầu vào thì blocked phần chính thức; kế hoạch hoặc review draft không thay cổng duyệt.

## Thực hiện

1. Chuyển tiêu chí nghiệm thu thành UAT-xxx bằng ngôn ngữ nghiệp vụ: vai trò, điều kiện, dữ liệu, bước làm và expected result.
2. Chuẩn bị hướng dẫn thực hiện và mẫu ghi actual/evidence/issue; để trống phần chưa thực hiện, không điền PASS dự kiến thành kết quả.
3. Hỗ trợ thực thi trong môi trường được phép hoặc tiếp nhận bằng chứng người dùng cung cấp, ghi rõ nguồn; không bịa thao tác hoặc kết quả khách hàng.
4. Tổng hợp lỗi/ngoại lệ và phạm vi đã nghiệm thu. Chỉ ghi tên/vai trò người nghiệm thu có trong thông tin thực; bản biên bản chưa xác nhận phải mang trạng thái dự thảo.
5. Tách actual test result khỏi quyết định nghiệm thu: pending, accepted, accepted_with_conditions hoặc rejected theo xác nhận thật. Các giá trị này là quyết định nghiệp vụ, không thay các trạng thái lifecycle. Thiếu kết quả bắt buộc/thẩm quyền hoặc còn điểm chặn thì blocked; đủ kết quả để trình nhưng đang chờ quyết định thì awaiting_approval, chưa approved.
6. Xác nhận phải chỉ đúng candidate/version, phạm vi, kết quả và ngoại lệ liên quan. AI/người chạy test không mặc nhiên là người có quyền nghiệm thu. Không coi “OK” mơ hồ, biên bản mẫu, screenshot hoặc System Test PASS là xác nhận của khách hàng.
7. Khi có phản hồi/lỗi, giữ UAT ID/defect ID và bằng chứng, đánh giá tác động tới các cổng trước. Không tự sửa expected result hoặc code để làm kết quả xanh trong chế độ chỉ chạy/review; thay candidate thì retest và xử lý duyệt lại phần bị tác động.

## Đầu ra và kiểm tra

Kịch bản UAT, kết quả và lỗi, biên bản dự thảo/xác nhận thực, mapping tới tiêu chí nghiệm thu.

Trước trình duyệt: Có actual result và bằng chứng thực cho phạm vi nghiệm thu, danh sách vấn đề/giới hạn và người có quyền quyết định được xác định. Chỉ ghi approved sau xác nhận hợp lệ đúng bản/phạm vi; AI không thay khách hàng ký hoặc coi test script là nghiệm thu.

Plan/scenario/report/biên bản dự thảo và evidence cần duyệt nằm trong manifest đúng phiên bản; quyết định cuối ghi append-only theo cơ chế approval của bộ skill, không sửa snapshot đã đóng để chèn chữ ký giả. Ngoại lệ giữ nguyên trạng thái test chưa đạt, ghi phạm vi/rủi ro/điều kiện và xác nhận thật. UAT được duyệt không tự là đã bàn giao hoặc cho phép deploy.

Lưu version/manifest, metadata nguồn skill và truy vết theo quy tắc chung. Nếu đủ điều kiện, đặt `awaiting_approval`; nếu thiếu điều kiện chặn, ghi `blocked` và phần đã hoàn thành. Báo đường dẫn, thay đổi, kết quả thật và câu duyệt `Duyệt uat vN của <project-id>`. Trong single_stage, sau ghi duyệt cũng dừng, chỉ nêu bước cần xử lý tiếp.

## Sửa và chạy lại

Sửa đầu ra hoặc tái tạo bước này: giữ bản cũ, tạo vN+1, đánh giá tác động và vô hiệu hóa các phê duyệt bị ảnh hưởng. Không tự làm lại các bước không thuộc yêu cầu. Nếu chỉ sửa cách skill hoạt động, sửa hướng dẫn tương ứng; không thay đầu ra dự án khi chưa được yêu cầu chạy lại. Nếu chỉ chạy lại kiểm thử, dùng run report riêng như quy tắc chung, không tự sửa code/test.


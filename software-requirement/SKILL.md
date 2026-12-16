---
name: software-requirement
description: Tạo, rà soát, báo cáo vấn đề, sửa và chạy lại Requirement trong dự án hiện tại; phát hiện yêu cầu mơ hồ, thiếu, mâu thuẫn, thiếu AC/NFR hoặc truy vết. Dùng trên Codex và Claude Code; hỗ trợ chế độ chỉ report, dừng chờ duyệt trước Spec.
license: CC-BY-SA-4.0
---

# Requirement — yêu cầu khách hàng

## Tương thích nhiều AI host

Dùng cùng nguồn trên Codex, Claude Code, OpenCode, Gemini CLI và qua adapter context trên Aider, Ollama kết hợp agent, GitHub Copilot/Cursor hoặc AI đọc Markdown. Trước khi dùng host khác, đọc [khả năng và cách nạp](../software-lifecycle/references/host-compatibility.md). Giữ nguyên baseline, scope, evidence, policy và Excel; thiếu file/shell/context thì dừng phần phụ thuộc, không giả kết quả. Chỉ một host ghi một dự án tại một thời điểm.

## Điều phối và Excel

Luôn đọc [chính sách chuyển bước và báo cáo Excel](../software-lifecycle/references/progression-and-excel.md). Với pipeline `stop_on_issue`, trả kết quả sạch kèm XLSX đã kiểm tra cho điều phối để thông qua bằng `policy_auto` và tiếp tục; mọi issue/câu hỏi chưa xử lý đều dừng tại bước hiện tại và báo người dùng. Có hoặc không có issue đều xuất `.xlsx` cho mỗi lần thực hiện/review/chạy lại và cập nhật báo cáo tổng hợp. Các chỉ dẫn chờ duyệt bên dưới áp dụng `manual` hoặc cổng cần xác nhận thật. `single_stage` không gọi bước khác. UAT và Handover luôn cần xác nhận thật đúng thẩm quyền/version, không dùng policy_auto thay chữ ký.

Thực hiện riêng giai đoạn `requirement` của dự án phần mềm. Có thể tạo mới, sửa đầu ra hoặc chạy lại theo yêu cầu; mặc định dừng trong giai đoạn này, không tự chuyển sang bước khác.

## Phạm vi và chế độ báo cáo

Mặc định áp dụng trong workspace/repository hiện tại hoặc hồ sơ được người dùng chỉ rõ bên trong đó. “Bổ sung/sửa skill” nghĩa là cập nhật bộ skill hiện có, không khởi tạo dự án khách hàng, sao chép repo hoặc cài sang dự án khác. Chỉ đổi đích khi người dùng yêu cầu rõ.

- **Tạo hoặc sửa Requirement:** dùng quy trình bên dưới cùng quy tắc trạng thái/phê duyệt chung.
- **Chỉ rà soát/report vấn đề Requirement:** đọc [references/requirement-review.md](references/requirement-review.md), dùng [assets/requirement-issues-report-template.md](assets/requirement-issues-report-template.md), tạo báo cáo có bằng chứng và đề xuất xử lý. Không tự sửa tài liệu nguồn, state hay phê duyệt, không chuyển sang Spec.
- **Kiểm tra lại sau sửa:** đối chiếu cùng mã vấn đề, phiên bản và bằng chứng mới; phân biệt đã sửa, còn tồn, tái xuất hiện hoặc chưa xác minh. Chỉ kết luận đã giải quyết khi kiểm tra được.

Nếu người dùng chỉ yêu cầu bổ sung khả năng report cho skill, chỉ sửa hướng dẫn/mẫu tại đây; không tự tạo một báo cáo khách hàng. Nếu repo chỉ chứa skill và mẫu chưa điền, nêu chưa có Requirement thực để rà soát; không coi chỗ trống của mẫu là lỗi của dự án.

Skill dùng chung trên Codex và Claude Code, không phụ thuộc plugin, MCP, câu lệnh shell Bash hoặc một tên công cụ hỏi đáp cụ thể. Đọc [hỗ trợ các nền tảng](../software-lifecycle/references/host-compatibility.md) khi cần cách gọi/nạp skill. Phương pháp đã được điều chỉnh từ hai nguồn theo yêu cầu người dùng; nguồn và phạm vi giấy phép nằm tại [references/sources.md](references/sources.md).

## Quy tắc dùng chung

Đọc [quy tắc thực hiện và chạy lại](../software-lifecycle/references/stage-execution.md), [trạng thái và phê duyệt](../software-lifecycle/references/state-and-approvals.md) và chỉ mục `requirement` trong [hợp đồng giai đoạn](../software-lifecycle/references/stage-contracts.md) trước khi thao tác. Các tệp này thuộc cùng bộ skill; cần giữ thư mục `software-lifecycle` ngang cấp. Không cần tạo agent khác để dùng skill này.

Dùng cùng hồ sơ dự án với skill điều phối, không tạo state riêng xung đột. Tôn trọng `execution_mode=single_stage` khi gọi trực tiếp; nếu điều phối gọi thì trả kết quả cho điều phối. Việc duyệt đầu ra không tự cho phép sửa phạm vi hoặc thực thi tác động bên ngoài.

## Đầu vào

Tài liệu/trao đổi khách hàng, mô tả hiện trạng, mục tiêu và ràng buộc đã biết. Đây là bước đầu, không yêu cầu baseline của bước trước.

## Thực hiện

Đọc [references/requirements-method.md](references/requirements-method.md) khi thực hiện bước này; dùng [assets/requirement-template.md](assets/requirement-template.md) làm mẫu đầu ra và rút gọn theo quy mô thực tế, không chép phần hướng dẫn như dữ kiện dự án.

1. Đọc bối cảnh sẵn có trước khi hỏi: tài liệu khách hàng, yêu cầu cũ và phần repo liên quan. Ghi nguồn và hiện trạng; tôn trọng cấu trúc hồ sơ hiện có, không tự di chuyển tài liệu hoặc tạo một hệ thống backlog song song.
2. Làm rõ vấn đề, kết quả mong đợi, người sử dụng, người quyết định và phạm vi. Với vấn đề chưa rõ, hỏi câu có ảnh hưởng lớn nhất trước; nhóm câu độc lập ngắn khi thuận tiện. Không hỏi lại điều nguồn tin đã trả lời. Ghi AS-IS/TO-BE khi thay đổi quy trình nghiệp vụ.
3. Phân tích nhu cầu, ràng buộc, tính khả thi và xung đột. Nếu có nhiều phạm vi nghiệp vụ hợp lý, nêu lựa chọn và hệ quả để khách hàng quyết định; chưa chọn stack hay thiết kế kiến trúc. Đề xuất ngưỡng/chỉ tiêu dưới dạng chờ xác nhận, không giả làm cam kết khách hàng.
4. Tạo REQ/NFR và tiêu chí AC có mã ổn định, liên kết nguồn và mục tiêu. Mỗi yêu cầu diễn đạt một nghĩa vụ có thể kiểm chứng. Chỉ dùng EARS/Gherkin khi giúp loại bỏ mơ hồ; ghi đây là kịch bản nghiệp vụ, chưa phải test đã thực thi.
5. Khi người dùng cần backlog, nhóm Epic/Feature/User Story với REQ và AC tương ứng. Ưu tiên phạm vi gần; không tạo technical task, story point hoặc deadline giả, không tạo đầu ra Coding/Detail Design sớm.
6. Rà soát tính đúng, đầy đủ trong phạm vi, nhất quán và kiểm chứng được. Đối chiếu mục tiêu, nguồn, luồng thành công/ngoại lệ, quyền và NFR. Trình mâu thuẫn/câu hỏi chặn cùng bản Requirement; sửa rồi duyệt đúng phiên bản. Các vòng khai thác và xác nhận nằm trong giai đoạn Requirement, không tự vượt cổng duyệt.

## Đầu ra và kiểm tra

Tài liệu Requirement gồm mục tiêu, phạm vi, stakeholder, REQ/NFR, AC, nguồn, giả định/câu hỏi, quyết định và truy vết ban đầu; thêm AS-IS/TO-BE, backlog hoặc Gherkin khi phù hợp. Chia tệp chỉ khi có ích; tất cả đầu ra cần duyệt nằm trong cùng manifest.

Trước trình duyệt: Phạm vi và tiêu chí nghiệm thu đủ rõ để viết Spec; mọi câu hỏi quan trọng có trạng thái; không đưa quyết định triển khai chưa duyệt vào yêu cầu như một sự thật.

Khi tạo/sửa đầu ra Requirement, bổ sung báo cáo vấn đề nếu phát hiện vấn đề cần theo dõi; báo cáo đi cùng manifest của phiên bản được trình. Kiểm tra các báo cáo rà soát hiện có áp dụng đúng baseline, không trình như sẵn sàng duyệt khi còn vấn đề chặn chưa xử lý. Một báo cáo riêng không tự sửa trạng thái phê duyệt; khi người dùng yêu cầu khắc phục hoặc quy trình xử lý baseline đã thay đổi, áp dụng đánh giá tác động và duyệt lại như quy tắc chung.

Lưu version/manifest, metadata nguồn skill và truy vết theo quy tắc chung. Nếu đủ điều kiện, đặt `awaiting_approval`; nếu thiếu điều kiện chặn, ghi `blocked` và phần đã hoàn thành. Báo đường dẫn, thay đổi, kết quả thật và câu duyệt `Duyệt requirement vN của <project-id>`. Trong single_stage, sau ghi duyệt cũng dừng, chỉ nêu bước cần xử lý tiếp.

## Sửa và chạy lại

Sửa đầu ra hoặc tái tạo bước này: giữ bản cũ, tạo vN+1, đánh giá tác động và vô hiệu hóa các phê duyệt bị ảnh hưởng. Không tự làm lại các bước không thuộc yêu cầu. Nếu chỉ sửa cách skill hoạt động, sửa hướng dẫn tương ứng; không thay đầu ra dự án khi chưa được yêu cầu chạy lại. Nếu chỉ chạy lại kiểm thử, dùng run report riêng như quy tắc chung, không tự sửa code/test.


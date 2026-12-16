---
name: software-architecture
description: Thiết kế, review, report và chạy lại Architecture từ Requirement/Specification đã duyệt trong repo hiện tại. Tạo báo cáo Markdown + HTML/CSS, sơ đồ JSON chỉnh bằng mã và trực quan; dùng chung Codex/Claude Code, chờ duyệt trước Detail Design.
---

# Architecture Design — thiết kế kiến trúc

## Tương thích nhiều AI host

Dùng cùng nguồn trên Codex, Claude Code, OpenCode, Gemini CLI và qua adapter context trên Aider, Ollama kết hợp agent, GitHub Copilot/Cursor hoặc AI đọc Markdown. Trước khi dùng host khác, đọc [khả năng và cách nạp](../software-lifecycle/references/host-compatibility.md). Giữ nguyên baseline, scope, evidence, policy và Excel; thiếu file/shell/context thì dừng phần phụ thuộc, không giả kết quả. Chỉ một host ghi một dự án tại một thời điểm.

## Software Engineering Coding Standards

Trước phân tích/thiết kế/review, đọc [tiêu chuẩn kỹ thuật chung](../software-lifecycle/references/engineering-coding-standards.md), áp dụng phần Architecture và [ma trận rà soát](../software-lifecycle/assets/engineering-standards-review-template.md). Kế thừa kiến trúc/convention hiện tại; xác định MVC/phân lớp/module/SoC phù hợp, SOLID/DRY/KISS/YAGNI, pattern/DI có căn cứ, security/performance, chiến lược Unit/Integration/E2E và lint/static analysis. Không ép một pattern hoặc đổi cấu trúc hệ thống trước đánh giá tác động và xử lý baseline. Báo thay đổi, lý do, kết quả review, rủi ro trong Markdown/HTML và Excel; không coi chiến lược test là test đã chạy.

## Điều phối và Excel

Luôn đọc [chính sách chuyển bước và báo cáo Excel](../software-lifecycle/references/progression-and-excel.md). Với pipeline `stop_on_issue`, trả kết quả sạch kèm XLSX đã kiểm tra cho điều phối để thông qua bằng `policy_auto` và tiếp tục; mọi issue/câu hỏi chưa xử lý đều dừng tại bước hiện tại và báo người dùng. Có hoặc không có issue đều xuất `.xlsx` cho mỗi lần thực hiện/review/chạy lại và cập nhật báo cáo tổng hợp. Các chỉ dẫn chờ duyệt bên dưới áp dụng `manual` hoặc cổng cần xác nhận thật. `single_stage` không gọi bước khác. UAT và Handover luôn cần xác nhận thật đúng thẩm quyền/version, không dùng policy_auto thay chữ ký.

Thực hiện riêng giai đoạn `architecture` của dự án phần mềm. Có thể tạo mới, sửa đầu ra hoặc chạy lại theo yêu cầu; mặc định dừng trong giai đoạn này, không tự chuyển sang bước khác.

Mặc định báo cáo hybrid (Markdown + HTML/CSS offline), chỉnh sơ đồ both (JSON code + trực quan SVG), dùng cùng nguồn cho Codex CLI/IDE và Claude Code. Đây là cập nhật/thực hiện skill trong repo hiện tại; không tự tạo dự án khác, cài global, triển khai sản phẩm hay giả lập nhiều agent. Đọc [design-workflow.md](references/design-workflow.md) cho đầu vào/phê duyệt/report và [sources.md](references/sources.md) cho nguồn GitHub/tài liệu primary đã chọn lọc.

## Chế độ

- Tạo/sửa Architecture: dùng [architecture-template.md](assets/architecture-template.md) và [adr-template.md](assets/adr-template.md) khi có quyết định quan trọng.
- Chỉ review/report: dùng [design-review-template.md](assets/design-review-template.md); có thể review bản nháp nhưng không sửa nguồn/state hoặc coi baseline chưa duyệt là hợp lệ.
- Sửa sơ đồ bằng mã/trực quan và tạo gói hybrid: đọc [model-and-viewer.md](references/model-and-viewer.md), dùng [design-viewer.html](assets/design-viewer.html), [model mẫu](assets/design-model-template.json) và [build-report.cjs](scripts/build-report.cjs). Không tự tạo model dự án từ mẫu trống khi chưa có dự án/đầu vào thực.

## Quy tắc dùng chung

Đọc [quy tắc thực hiện và chạy lại](../software-lifecycle/references/stage-execution.md), [trạng thái và phê duyệt](../software-lifecycle/references/state-and-approvals.md) và chỉ mục `architecture` trong [hợp đồng giai đoạn](../software-lifecycle/references/stage-contracts.md) trước khi thao tác. Các tệp này thuộc cùng bộ skill; cần giữ thư mục `software-lifecycle` ngang cấp. Không cần tạo agent khác để dùng skill này.

Dùng cùng hồ sơ dự án với skill điều phối, không tạo state riêng xung đột. Tôn trọng `execution_mode=single_stage` khi gọi trực tiếp; nếu điều phối gọi thì trả kết quả cho điều phối. Việc duyệt đầu ra không tự cho phép sửa phạm vi hoặc thực thi tác động bên ngoài.

## Đầu vào

Spec, Requirement và các ràng buộc công nghệ/vận hành đã duyệt; cấu trúc hệ thống hiện có nếu có.

## Thực hiện

1. Xác định bối cảnh, ranh giới hệ thống, thành phần, trách nhiệm và hợp đồng giao tiếp ở mức kiến trúc; gán ARCH-xxx.
2. Mô tả luồng dữ liệu, lưu trữ, ranh giới tin cậy và triển khai dự kiến; dùng sơ đồ Mermaid khi giúp hiểu tương tác.
3. Đánh giá phương án phù hợp phạm vi và NFR; ghi quyết định, lý do, trade-off và hệ quả. Tận dụng kiến trúc hiện có khi thích hợp.
4. Chỉ rõ cách thiết kế đáp ứng NFR và các rủi ro/chưa biết cần xác minh. Phân biệt đề xuất công nghệ với lựa chọn đã được chấp nhận.

5. Lập baseline table bằng manifest/hash/approval event thật của Requirement và Spec, kiểm tra còn hiệu lực. Chọn góc nhìn context/container, component/runtime/deployment khi cần; sơ đồ phải nối REQ/NFR/SPEC/AC với ARCH và quyết định liên quan. Không gọi đồ thị vẽ hộp chung là đầy đủ mô hình C4/UML nếu thiếu semantics cần thiết.
6. Ghi quality scenario theo nguồn NFR: kích thích/điều kiện, thành phần bị tác động, phản ứng và ngưỡng kiểm chứng; nêu kế hoạch kiểm chứng, không bịa phép đo. Phân tích các ràng buộc có liên quan về dữ liệu, quyền, failure, vận hành và chi phí; so sánh phương án thực có lý do, không tự mở rộng phạm vi.
7. Tạo deliverable.md, model và gói report hybrid nhất quán. Đối chiếu danh mục node/cạnh và refs với tài liệu; HTML/CSS là công cụ báo cáo, chưa phải Coding của sản phẩm. Ghi vấn đề có bằng chứng và cờ chặn Detail Design, đánh giá lại trước trình duyệt.

## Đầu ra và kiểm tra

Tài liệu kiến trúc, sơ đồ, quyết định thiết kế và mapping REQ/SPEC → ARCH.

Bao gồm report.md/report.html và CSS/JS/model của báo cáo theo design-workflow; mọi artifact cần duyệt thuộc manifest cùng phiên bản. Sửa trực quan chỉ sinh draft, AI phải xem diff, đối chiếu baseline và tạo phiên bản mới, không nhận phê duyệt qua nút trên HTML. Có điểm chặn thì blocked, chưa awaiting_approval.

Trước trình duyệt: Thành phần có trách nhiệm rõ, giao tiếp nhất quán, quyết định quan trọng có căn cứ, đủ đầu vào cho Detail Design; không coding trước cổng duyệt.

Lưu version/manifest, metadata nguồn skill và truy vết theo quy tắc chung. Nếu đủ điều kiện, đặt `awaiting_approval`; nếu thiếu điều kiện chặn, ghi `blocked` và phần đã hoàn thành. Báo đường dẫn, thay đổi, kết quả thật và câu duyệt `Duyệt architecture vN của <project-id>`. Trong single_stage, sau ghi duyệt cũng dừng, chỉ nêu bước cần xử lý tiếp.

## Sửa và chạy lại

Sửa đầu ra hoặc tái tạo bước này: giữ bản cũ, tạo vN+1, đánh giá tác động và vô hiệu hóa các phê duyệt bị ảnh hưởng. Không tự làm lại các bước không thuộc yêu cầu. Nếu chỉ sửa cách skill hoạt động, sửa hướng dẫn tương ứng; không thay đầu ra dự án khi chưa được yêu cầu chạy lại. Nếu chỉ chạy lại kiểm thử, dùng run report riêng như quy tắc chung, không tự sửa code/test.


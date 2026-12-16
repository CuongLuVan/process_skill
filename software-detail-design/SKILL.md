---
name: software-detail-design
description: Thiết kế, review, report và chạy lại Detail Design từ Requirement, Specification và Architecture đã duyệt. Chi tiết module/API/dữ liệu/luồng, báo cáo Markdown + HTML/CSS và sơ đồ sửa bằng mã/trực quan; cùng nguồn cho Codex/Claude Code, chờ duyệt trước Coding.
---

# Detail Design — thiết kế chi tiết

## Tương thích nhiều AI host

Dùng cùng nguồn trên Codex, Claude Code, OpenCode, Gemini CLI và qua adapter context trên Aider, Ollama kết hợp agent, GitHub Copilot/Cursor hoặc AI đọc Markdown. Trước khi dùng host khác, đọc [khả năng và cách nạp](../software-lifecycle/references/host-compatibility.md). Giữ nguyên baseline, scope, evidence, policy và Excel; thiếu file/shell/context thì dừng phần phụ thuộc, không giả kết quả. Chỉ một host ghi một dự án tại một thời điểm.

## Software Engineering Coding Standards

Trước phân tích/thiết kế/review, đọc [tiêu chuẩn kỹ thuật chung](../software-lifecycle/references/engineering-coding-standards.md), áp dụng phần Detail Design và [ma trận rà soát](../software-lifecycle/assets/engineering-standards-review-template.md). Kế thừa Architecture/convention đã duyệt; thể hiện responsibility, contract, DI/dependency boundary, SOLID/DRY/KISS/YAGNI và pattern vừa đủ. Chi tiết validation/quyền/lỗi/dữ liệu nhạy cảm, CPU/RAM/DB/response time, tương thích, Unit/Integration/E2E test intent và lint/static analysis dự kiến. Không thêm abstraction hoặc đổi kiến trúc ngầm; báo file/lý do/review/rủi ro trong Markdown/HTML và Excel, chưa tuyên bố code/test đã chạy.

## Điều phối và Excel

Luôn đọc [chính sách chuyển bước và báo cáo Excel](../software-lifecycle/references/progression-and-excel.md). Với pipeline `stop_on_issue`, trả kết quả sạch kèm XLSX đã kiểm tra cho điều phối để thông qua bằng `policy_auto` và tiếp tục; mọi issue/câu hỏi chưa xử lý đều dừng tại bước hiện tại và báo người dùng. Có hoặc không có issue đều xuất `.xlsx` cho mỗi lần thực hiện/review/chạy lại và cập nhật báo cáo tổng hợp. Các chỉ dẫn chờ duyệt bên dưới áp dụng `manual` hoặc cổng cần xác nhận thật. `single_stage` không gọi bước khác. UAT và Handover luôn cần xác nhận thật đúng thẩm quyền/version, không dùng policy_auto thay chữ ký.

Thực hiện riêng giai đoạn `detail-design` của dự án phần mềm. Có thể tạo mới, sửa đầu ra hoặc chạy lại theo yêu cầu; mặc định dừng trong giai đoạn này, không tự chuyển sang bước khác.

Mặc định hybrid report (Markdown + HTML/CSS offline) và both diagram editing (JSON + trực quan SVG). Thực hiện trên cùng repo và baseline hiện tại, dùng được với Codex CLI/IDE và Claude Code. Đọc [quy trình thiết kế dùng chung](../software-architecture/references/design-workflow.md), [model/viewer](../software-architecture/references/model-and-viewer.md) và [nguồn tham khảo](../software-architecture/references/sources.md). Cần giữ software-architecture và software-lifecycle ngang cấp, không nhân bản viewer thành nguồn cạnh tranh.

## Chế độ

- Tạo/sửa Detail Design: dùng [detail-design-template.md](assets/detail-design-template.md). Thiếu Architecture đã duyệt là điểm chặn, dù Requirement và Spec đã duyệt.
- Chỉ review/report: dùng [mẫu report](../software-architecture/assets/design-review-template.md), thay stage/Issue ID phù hợp; không sửa nguồn, state hoặc phê duyệt.
- Sửa sơ đồ: dùng cùng [viewer offline](../software-architecture/assets/design-viewer.html) và [builder](../software-architecture/scripts/build-report.cjs), model.stage=detail-design với đầy đủ baseline. Nhập model/export draft không phải duyệt.

## Quy tắc dùng chung

Đọc [quy tắc thực hiện và chạy lại](../software-lifecycle/references/stage-execution.md), [trạng thái và phê duyệt](../software-lifecycle/references/state-and-approvals.md) và chỉ mục `detail-design` trong [hợp đồng giai đoạn](../software-lifecycle/references/stage-contracts.md) trước khi thao tác. Các tệp này thuộc cùng bộ skill; cần giữ thư mục `software-lifecycle` ngang cấp. Không cần tạo agent khác để dùng skill này.

Dùng cùng hồ sơ dự án với skill điều phối, không tạo state riêng xung đột. Tôn trọng `execution_mode=single_stage` khi gọi trực tiếp; nếu điều phối gọi thì trả kết quả cho điều phối. Việc duyệt đầu ra không tự cho phép sửa phạm vi hoặc thực thi tác động bên ngoài.

## Đầu vào

Requirement, Specification, Architecture và các quyết định liên quan đã duyệt còn hiệu lực; interface/schema hiện hữu. Đọc và xác minh manifest/hash/approval event thực của cả ba baseline, không chỉ đọc nhãn approved. Nếu đổi ranh giới/đặc tính kiến trúc, quay về Architecture; đổi nghiệp vụ thì quay về Requirement/Spec tương ứng.

## Thực hiện

1. Phân rã ARCH/SPEC thành DD-xxx cho module, class/function khi phù hợp, giữ ranh giới kiến trúc đã duyệt.
2. Mô tả hợp đồng API/interface: input/output, validation, error, auth và idempotency khi liên quan.
3. Thiết kế schema, ràng buộc, migration, transaction/concurrency và thuật toán cho logic trọng yếu; nêu tác động tương thích.
4. Viết luồng xử lý/pseudocode khi cần để loại bỏ quyết định nghiệp vụ mơ hồ; xác định các điểm kiểm thử và trường hợp biên.

5. Với HTTP API, đặc tả request/response/error/auth, validation, semantics, idempotency và versioning khi liên quan; có thể dùng OpenAPI phiên bản toolchain dự án hỗ trợ. Không bắt mọi dự án dùng HTTP hoặc tự nâng chuẩn. Với module nội bộ, mô tả interface/type và dependency boundary tương ứng. Ví dụ phải khớp schema và Spec; nêu công cụ kiểm tra nào thực sự đã chạy.
6. Với dữ liệu, chỉ rõ khóa/ràng buộc, sở hữu, transaction, concurrency, vòng đời và thay đổi dữ liệu cũ trong phạm vi. Với luồng lỗi, chỉ rõ timeout/retry/rollback/compensation khi thiết kế có; không mặc định bật retry cho thao tác không idempotent. Ghi pseudocode/sequence/state/data view đủ để coding theo hành vi đã duyệt, không triển khai business code trước cổng Coding.
7. Nếu Spec có UI, mô tả màn hình/trạng thái, validation, focus/accessibility và mapping thao tác tới API/quy tắc; có thể tạo wireframe HTML/CSS khi cần, ghi mockup và hành vi chưa triển khai. Mẫu report HTML không tự thay thiết kế màn hình sản phẩm.
8. Lập REQ/NFR/SPEC/AC → ARCH → DD → module/contract/view/test-intent. Tạo deliverable, model và report hybrid nhất quán; report vấn đề có bằng chứng, cờ chặn Coding. Reviewer kiểm tra đủ đầu vào, hợp đồng, phụ thuộc, dữ liệu, biên/lỗi và khả năng kiểm chứng, không suy ra tests đã PASS từ sơ đồ.

## Đầu ra và kiểm tra

Thiết kế chi tiết, hợp đồng API/schema/thuật toán và mapping SPEC/ARCH → DD.

Kèm report.md/report.html, CSS/JS/model và hợp đồng/wireframe thực sự thuộc phạm vi; đưa mọi artifact cần duyệt vào manifest. Sửa mã hay sơ đồ trực quan tạo draft để AI đối chiếu, đánh giá tác động và tạo phiên bản mới. Không tự khôi phục phê duyệt cũ, không gọi nhiều agent khi chưa được phép và không tự chuyển Coding khi chạy single_stage.

Trước trình duyệt: Coding có thể thực hiện mà không tự đặt thêm quy tắc nghiệp vụ quan trọng; hợp đồng và xử lý lỗi nhất quán với baseline; phần không áp dụng có lý do.

Lưu version/manifest, metadata nguồn skill và truy vết theo quy tắc chung. Nếu đủ điều kiện, đặt `awaiting_approval`; nếu thiếu điều kiện chặn, ghi `blocked` và phần đã hoàn thành. Báo đường dẫn, thay đổi, kết quả thật và câu duyệt `Duyệt detail-design vN của <project-id>`. Trong single_stage, sau ghi duyệt cũng dừng, chỉ nêu bước cần xử lý tiếp.

## Sửa và chạy lại

Sửa đầu ra hoặc tái tạo bước này: giữ bản cũ, tạo vN+1, đánh giá tác động và vô hiệu hóa các phê duyệt bị ảnh hưởng. Không tự làm lại các bước không thuộc yêu cầu. Nếu chỉ sửa cách skill hoạt động, sửa hướng dẫn tương ứng; không thay đầu ra dự án khi chưa được yêu cầu chạy lại. Nếu chỉ chạy lại kiểm thử, dùng run report riêng như quy tắc chung, không tự sửa code/test.


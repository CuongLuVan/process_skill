---
name: software-integration-test
description: Thiết kế, viết, chạy, review và report Integration Test từ Requirement/Spec/Architecture/Detail Design, Coding và Unit Test đã duyệt. Kiểm ranh giới thật, contract, dữ liệu, lỗi và rerun; cùng nguồn Codex/Claude Code, chờ duyệt trước System Test.
---

# Integration Test — kiểm thử tích hợp

## Tương thích nhiều AI host

Dùng cùng nguồn trên Codex, Claude Code, OpenCode, Gemini CLI và qua adapter context trên Aider, Ollama kết hợp agent, GitHub Copilot/Cursor hoặc AI đọc Markdown. Trước khi dùng host khác, đọc [khả năng và cách nạp](../software-lifecycle/references/host-compatibility.md). Giữ nguyên baseline, scope, evidence, policy và Excel; thiếu file/shell/context thì dừng phần phụ thuộc, không giả kết quả. Chỉ một host ghi một dự án tại một thời điểm.

## Điều phối và Excel

Luôn đọc [chính sách chuyển bước và báo cáo Excel](../software-lifecycle/references/progression-and-excel.md). Với pipeline `stop_on_issue`, trả kết quả sạch kèm XLSX đã kiểm tra cho điều phối để thông qua bằng `policy_auto` và tiếp tục; mọi issue/câu hỏi chưa xử lý đều dừng tại bước hiện tại và báo người dùng. Có hoặc không có issue đều xuất `.xlsx` cho mỗi lần thực hiện/review/chạy lại và cập nhật báo cáo tổng hợp. Các chỉ dẫn chờ duyệt bên dưới áp dụng `manual` hoặc cổng cần xác nhận thật. `single_stage` không gọi bước khác. UAT và Handover luôn cần xác nhận thật đúng thẩm quyền/version, không dùng policy_auto thay chữ ký.

Thực hiện riêng giai đoạn `integration-test` của dự án phần mềm. Có thể tạo mới, sửa đầu ra hoặc chạy lại theo yêu cầu; mặc định dừng trong giai đoạn này, không tự chuyển sang bước khác.

Đọc [testing-workflow](../software-lifecycle/references/testing-workflow.md), [reporting](../software-lifecycle/references/testing-reporting.md) và [integration-test-method](references/integration-test-method.md). [Nguồn GitHub và tài liệu primary](../software-lifecycle/references/testing-sources.md). Dùng công cụ/stack có sẵn, không bắt cài Testcontainers/Pact hoặc tạo dự án khác.

## Chế độ và mẫu

Hỗ trợ viết-và-chạy, plan-only, run-only, review-only và resume/rerun. Dùng [test plan](../software-lifecycle/assets/test-plan-template.md), [case CSV](../software-lifecycle/assets/test-cases-template.csv), [test report](../software-lifecycle/assets/test-report-template.md), [defect report](../software-lifecycle/assets/defect-report-template.md). Chế độ chỉ report không sửa nguồn/state; run-only không tự đổi suite/code/expected/config.

## Quy tắc dùng chung

Đọc [quy tắc thực hiện và chạy lại](../software-lifecycle/references/stage-execution.md), [trạng thái và phê duyệt](../software-lifecycle/references/state-and-approvals.md) và chỉ mục `integration-test` trong [hợp đồng giai đoạn](../software-lifecycle/references/stage-contracts.md) trước khi thao tác. Các tệp này thuộc cùng bộ skill; cần giữ thư mục `software-lifecycle` ngang cấp. Không cần tạo agent khác để dùng skill này.

Dùng cùng hồ sơ dự án với skill điều phối, không tạo state riêng xung đột. Tôn trọng `execution_mode=single_stage` khi gọi trực tiếp; nếu điều phối gọi thì trả kết quả cho điều phối. Việc duyệt đầu ra không tự cho phép sửa phạm vi hoặc thực thi tác động bên ngoài.

## Đầu vào

Requirement, Specification, Architecture, Detail Design, Coding và Unit Test đã duyệt còn hiệu lực và nhất quán; hợp đồng tích hợp, candidate các thành phần, môi trường/quyền test. Kiểm tra manifest/hash/approval chain và phiên bản/digest thực. Thiếu service/quyền hoặc code khác baseline thì nêu điểm chặn; không tự dùng mock để đạt cổng IT.

## Thực hiện

1. Lập IT-xxx cho ranh giới thực cần kiểm chứng: API, DB, queue, service hoặc module theo kiến trúc; không tự thêm phụ thuộc không tồn tại.
2. Chuẩn bị dữ liệu, setup/cleanup và cấu hình test trong môi trường cho phép; không chạy kiểm thử phá hủy trên dữ liệu thật khi chưa được phép.
3. Kiểm chứng serialization, dữ liệu, lỗi và retry/timeout/idempotency khi hợp đồng có; đối chiếu cả phía gọi và nhận.
4. Thực thi nếu đủ môi trường; ghi phiên bản dịch vụ/dependency, revision, lệnh, log và kết quả. Mock chỉ chứng minh phần mô phỏng, không thay giao tiếp thực cần thiết.
5. Nếu thiếu service/account/network, chuẩn bị phần độc lập và ghi BLOCKED/NOT_RUN cụ thể; không trình IT PASS dựa trên suy luận.

6. Lập ma trận ranh giới consumer/provider, protocol/schema, dữ liệu/state, version, endpoint test và thực/mô phỏng. Phân biệt schema validation, contract test và giao tiếp thực; kết quả một loại chỉ chứng minh phạm vi đó, không thay toàn bộ tích hợp.
7. Kiểm migration/transaction/rollback và trạng thái lưu khi phạm vi có DB; queue/webhook/callback cần tương quan sự kiện, thời hạn chờ hữu hạn và test dữ liệu riêng. Retry/idempotency/ordering chỉ theo hợp đồng đã duyệt; không tự đưa fault injection vào môi trường dùng chung.
8. Ghi setup/readiness/cleanup và raw outcomes; giữ log từng lần retry/flaky, không coi container bật thành công hoặc endpoint trả 200 là đủ nếu nội dung/state sai. Kiểm cả tác động thành công/lỗi theo AC.

## Đầu ra và kiểm tra

Mã/kịch bản IT, dữ liệu test an toàn, report, lỗi và truy vết tới hợp đồng thành phần.

Kèm kế hoạch/case, snapshot suite và candidate, môi trường thực/mô phỏng, raw evidence, defect/cờ chặn System Test. Tất cả artifact cần duyệt trong manifest cùng version. Thiếu kiểm chứng giao tiếp thực thuộc scope thì blocked phần đó, không awaiting_approval dựa trên report mock xanh.

Trước trình duyệt: Các giao tiếp thuộc phạm vi có bằng chứng đúng môi trường; giới hạn mock rõ; lỗi tích hợp chặn đã xử lý; không tự ký duyệt kết quả.

Lưu version/manifest, metadata nguồn skill và truy vết theo quy tắc chung. Nếu đủ điều kiện, đặt `awaiting_approval`; nếu thiếu điều kiện chặn, ghi `blocked` và phần đã hoàn thành. Báo đường dẫn, thay đổi, kết quả thật và câu duyệt `Duyệt integration-test vN của <project-id>`. Trong single_stage, sau ghi duyệt cũng dừng, chỉ nêu bước cần xử lý tiếp.

## Sửa và chạy lại

Sửa đầu ra hoặc tái tạo bước này: giữ bản cũ, tạo vN+1, đánh giá tác động và vô hiệu hóa các phê duyệt bị ảnh hưởng. Không tự làm lại các bước không thuộc yêu cầu. Nếu chỉ sửa cách skill hoạt động, sửa hướng dẫn tương ứng; không thay đầu ra dự án khi chưa được yêu cầu chạy lại. Nếu chỉ chạy lại kiểm thử, dùng run report riêng như quy tắc chung, không tự sửa code/test.


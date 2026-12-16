---
name: software-unit-test
description: Thiết kế, viết, chạy, review và report Unit Test từ Requirement, Specification, Architecture, Detail Design và Coding đã duyệt. Cô lập logic, truy vết AC, quản lý evidence/rerun; dùng Codex/Claude Code và chờ duyệt trước Integration Test.
---

# Unit Test — kiểm thử đơn vị

## Tương thích nhiều AI host

Dùng cùng nguồn trên Codex, Claude Code, OpenCode, Gemini CLI và qua adapter context trên Aider, Ollama kết hợp agent, GitHub Copilot/Cursor hoặc AI đọc Markdown. Trước khi dùng host khác, đọc [khả năng và cách nạp](../software-lifecycle/references/host-compatibility.md). Giữ nguyên baseline, scope, evidence, policy và Excel; thiếu file/shell/context thì dừng phần phụ thuộc, không giả kết quả. Chỉ một host ghi một dự án tại một thời điểm.

## Điều phối và Excel

Luôn đọc [chính sách chuyển bước và báo cáo Excel](../software-lifecycle/references/progression-and-excel.md). Với pipeline `stop_on_issue`, trả kết quả sạch kèm XLSX đã kiểm tra cho điều phối để thông qua bằng `policy_auto` và tiếp tục; mọi issue/câu hỏi chưa xử lý đều dừng tại bước hiện tại và báo người dùng. Có hoặc không có issue đều xuất `.xlsx` cho mỗi lần thực hiện/review/chạy lại và cập nhật báo cáo tổng hợp. Các chỉ dẫn chờ duyệt bên dưới áp dụng `manual` hoặc cổng cần xác nhận thật. `single_stage` không gọi bước khác. UAT và Handover luôn cần xác nhận thật đúng thẩm quyền/version, không dùng policy_auto thay chữ ký.

Thực hiện riêng giai đoạn `unit-test` của dự án phần mềm. Có thể tạo mới, sửa đầu ra hoặc chạy lại theo yêu cầu; mặc định dừng trong giai đoạn này, không tự chuyển sang bước khác.

Đọc [testing-workflow](../software-lifecycle/references/testing-workflow.md), [reporting](../software-lifecycle/references/testing-reporting.md) và [unit-test-method](references/unit-test-method.md) trước khi thực hiện. [Nguồn GitHub và tài liệu primary](../software-lifecycle/references/testing-sources.md). Chỉ sửa bộ skill thì không tạo test suite/report dự án giả hoặc cài công cụ khác.

## Chế độ và mẫu

Hỗ trợ viết-và-chạy, chỉ lập kế hoạch/viết test, run-only, review-only và resume/rerun theo workflow chung. Dùng [test plan](../software-lifecycle/assets/test-plan-template.md), [case CSV](../software-lifecycle/assets/test-cases-template.csv), [test report](../software-lifecycle/assets/test-report-template.md), [defect report](../software-lifecycle/assets/defect-report-template.md). Giữ cùng repo/hồ sơ, không tự sửa sản phẩm trong run-only/review-only.

## Quy tắc dùng chung

Đọc [quy tắc thực hiện và chạy lại](../software-lifecycle/references/stage-execution.md), [trạng thái và phê duyệt](../software-lifecycle/references/state-and-approvals.md) và chỉ mục `unit-test` trong [hợp đồng giai đoạn](../software-lifecycle/references/stage-contracts.md) trước khi thao tác. Các tệp này thuộc cùng bộ skill; cần giữ thư mục `software-lifecycle` ngang cấp. Không cần tạo agent khác để dùng skill này.

Dùng cùng hồ sơ dự án với skill điều phối, không tạo state riêng xung đột. Tôn trọng `execution_mode=single_stage` khi gọi trực tiếp; nếu điều phối gọi thì trả kết quả cho điều phối. Việc duyệt đầu ra không tự cho phép sửa phạm vi hoặc thực thi tác động bên ngoài.

## Đầu vào

Requirement, Specification, Architecture, Detail Design và Coding đã duyệt còn hiệu lực; framework và suite hiện có. Đối chiếu manifest/hash/approval event và chuỗi input_baselines, code snapshot thực cùng các thay đổi chưa commit. Thiếu/mâu thuẫn đầu vào thì blocked phần chính thức; chỉ chạy diagnostic khi được yêu cầu, không coi diagnostic là vượt cổng.

## Thực hiện

1. Xác định đơn vị và logic cần kiểm chứng theo yêu cầu/thiết kế, tập trung hành vi quan trọng, lỗi và biên; gán UT-xxx.
2. Viết/cập nhật test và fixture có kiểm soát, mock đúng ranh giới; tránh test chỉ lặp lại cách triển khai hoặc tạo assertion không chứng minh hành vi.
3. Nếu yêu cầu chỉ chạy lại test, dùng suite hiện hữu và quy tắc test run chung; không tự sửa code/test.
4. Thực thi bằng công cụ hiện có, ghi kết quả PASS/FAIL/BLOCKED/NOT_RUN, revision, lệnh và log. Chỉ báo coverage nếu có phép đo thực; không tự đặt ngưỡng chưa thống nhất.
5. Với FAIL, phân biệt lỗi code, test hay đầu vào thiết kế; sửa trong phạm vi cho phép và áp dụng quy tắc vô hiệu hóa/dừng ở cổng sớm nhất bị ảnh hưởng.

6. Oracle lấy từ Spec/AC/thiết kế đã duyệt, không sao chép thuật toán code để tính expected. Dùng fixture, parameterization, clock/random control khi có ý nghĩa; không ép TDD hoặc coverage cố định cho mọi dự án.
7. Kiểm tra không vô tình chạy DB/service/mạng thật trong test được gọi là unit. Fake/mock chỉ ở ranh giới phù hợp, test phải gọi logic thật thuộc unit; không mock chính đối tượng cần chứng minh. Ghi rõ phần không được kiểm chứng thay vì gọi đó là Integration/System Test.
8. Đối chiếu test collection, assertions, exit code và raw status; skip/xfail/zero tests hoặc flaky sau retry không tự là PASS. Tách số case và số lần thử, ghi coverage chỉ khi có report thật.

## Đầu ra và kiểm tra

Test code, danh sách UT, fixture, report/run report và truy vết tới code/REQ/SPEC/DD.

Kế hoạch/case/report/evidence và snapshot suite/code/môi trường theo quy tắc chung; report phải nêu baseline Requirement/Spec/Architecture/DD/Coding đã đối chiếu. Issue có cờ chặn Integration Test kèm lý do. Chỉ đủ evidence và không còn điểm chặn mới awaiting_approval; test mới được viết chưa chạy vẫn NOT_RUN.

Trước trình duyệt: Các hành vi trong phạm vi có kiểm chứng thực; không coi suite được viết là đã chạy; lỗi chặn và phần chưa chạy không bị giấu; không tự đổi code ngoài phạm vi.

Lưu version/manifest, metadata nguồn skill và truy vết theo quy tắc chung. Nếu đủ điều kiện, đặt `awaiting_approval`; nếu thiếu điều kiện chặn, ghi `blocked` và phần đã hoàn thành. Báo đường dẫn, thay đổi, kết quả thật và câu duyệt `Duyệt unit-test vN của <project-id>`. Trong single_stage, sau ghi duyệt cũng dừng, chỉ nêu bước cần xử lý tiếp.

## Sửa và chạy lại

Sửa đầu ra hoặc tái tạo bước này: giữ bản cũ, tạo vN+1, đánh giá tác động và vô hiệu hóa các phê duyệt bị ảnh hưởng. Không tự làm lại các bước không thuộc yêu cầu. Nếu chỉ sửa cách skill hoạt động, sửa hướng dẫn tương ứng; không thay đầu ra dự án khi chưa được yêu cầu chạy lại. Nếu chỉ chạy lại kiểm thử, dùng run report riêng như quy tắc chung, không tự sửa code/test.


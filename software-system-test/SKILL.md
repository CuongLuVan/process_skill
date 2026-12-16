---
name: software-system-test
description: Thiết kế, chạy, review và report System Test trên bản hệ thống truy vết về Requirement/Spec/Architecture/Detail Design, Coding, Unit và Integration đã duyệt. Kiểm luồng nghiệp vụ/NFR, evidence và hồi quy; cùng nguồn Codex/Claude Code, chờ duyệt trước UAT.
---

# System Test — kiểm thử hệ thống

## Tương thích nhiều AI host

Dùng cùng nguồn trên Codex, Claude Code, OpenCode, Gemini CLI và qua adapter context trên Aider, Ollama kết hợp agent, GitHub Copilot/Cursor hoặc AI đọc Markdown. Trước khi dùng host khác, đọc [khả năng và cách nạp](../software-lifecycle/references/host-compatibility.md). Giữ nguyên baseline, scope, evidence, policy và Excel; thiếu file/shell/context thì dừng phần phụ thuộc, không giả kết quả. Chỉ một host ghi một dự án tại một thời điểm.

## Điều phối và Excel

Luôn đọc [chính sách chuyển bước và báo cáo Excel](../software-lifecycle/references/progression-and-excel.md). Với pipeline `stop_on_issue`, trả kết quả sạch kèm XLSX đã kiểm tra cho điều phối để thông qua bằng `policy_auto` và tiếp tục; mọi issue/câu hỏi chưa xử lý đều dừng tại bước hiện tại và báo người dùng. Có hoặc không có issue đều xuất `.xlsx` cho mỗi lần thực hiện/review/chạy lại và cập nhật báo cáo tổng hợp. Các chỉ dẫn chờ duyệt bên dưới áp dụng `manual` hoặc cổng cần xác nhận thật. `single_stage` không gọi bước khác. UAT và Handover luôn cần xác nhận thật đúng thẩm quyền/version, không dùng policy_auto thay chữ ký.

Thực hiện riêng giai đoạn `system-test` của dự án phần mềm. Có thể tạo mới, sửa đầu ra hoặc chạy lại theo yêu cầu; mặc định dừng trong giai đoạn này, không tự chuyển sang bước khác.

Đọc [testing-workflow](../software-lifecycle/references/testing-workflow.md), [reporting](../software-lifecycle/references/testing-reporting.md) và [system-test-method](references/system-test-method.md). [Nguồn GitHub và tài liệu primary](../software-lifecycle/references/testing-sources.md). Dùng cùng nguồn cho Codex/Claude Code; không bắt mọi sản phẩm có UI/Playwright hay tự triển khai môi trường khác.

## Chế độ và mẫu

Hỗ trợ viết-và-chạy, plan-only, run-only, review-only và resume/rerun. Dùng [test plan](../software-lifecycle/assets/test-plan-template.md), [case CSV](../software-lifecycle/assets/test-cases-template.csv), [test report](../software-lifecycle/assets/test-report-template.md), [defect report](../software-lifecycle/assets/defect-report-template.md). Chỉ được yêu cầu thiết kế bộ skill thì chỉ sửa hướng dẫn/mẫu, không tạo test/report khách hàng.

## Quy tắc dùng chung

Đọc [quy tắc thực hiện và chạy lại](../software-lifecycle/references/stage-execution.md), [trạng thái và phê duyệt](../software-lifecycle/references/state-and-approvals.md) và chỉ mục `system-test` trong [hợp đồng giai đoạn](../software-lifecycle/references/stage-contracts.md) trước khi thao tác. Các tệp này thuộc cùng bộ skill; cần giữ thư mục `software-lifecycle` ngang cấp. Không cần tạo agent khác để dùng skill này.

Dùng cùng hồ sơ dự án với skill điều phối, không tạo state riêng xung đột. Tôn trọng `execution_mode=single_stage` khi gọi trực tiếp; nếu điều phối gọi thì trả kết quả cho điều phối. Việc duyệt đầu ra không tự cho phép sửa phạm vi hoặc thực thi tác động bên ngoài.

## Đầu vào

Requirement, Specification, Architecture, Detail Design, Coding, Unit Test và Integration Test đã duyệt còn hiệu lực; bản hệ thống/build có định danh và truy vết đúng chuỗi đó, môi trường/dữ liệu đại diện. Kiểm manifest/hash/approval và candidate thực, không tin mỗi nhãn build latest. Thiếu điều kiện chính thức thì blocked; diagnostic khi được yêu cầu không tự đủ cổng System Test.

## Thực hiện

1. Xác định ST-xxx cho luồng nghiệp vụ đầu cuối, vai trò và trạng thái liên quan; bao gồm hồi quy cho thay đổi đã thực hiện.
2. Ánh xạ các NFR đến phép kiểm có ngưỡng đã được thống nhất; security/performance/compatibility chỉ thực hiện phần thuộc phạm vi.
3. Chuẩn bị dữ liệu/môi trường phù hợp; ghi khác biệt so với môi trường mục tiêu và giới hạn của kết luận.
4. Chạy kịch bản và thu bằng chứng thực, ghi revision, môi trường, lệnh/công cụ, expected/actual và lỗi. Không suy diễn tải/độ an toàn từ một smoke test.
5. Nếu lỗi cần sửa ở thiết kế/code, lập tác động và quay về cổng liên quan; lần test lại phải gắn đúng revision mới.

6. Phạm vi system có thể kiểm qua UI/API/CLI/job theo sản phẩm thật, không đồng nhất System Test với mọi case chạy trên trình duyệt. Lập ma trận role/state/config/platform khi yêu cầu có liên quan; ưu tiên đường nghiệp vụ và hồi quy theo rủi ro, không tạo tổ hợp vô hạn.
7. Với UI, kiểm hành vi người dùng, locator ổn định và trạng thái sẵn sàng; cô lập session/data, thu trace/log/screenshot phù hợp. Mock bên thứ ba ghi rõ phạm vi, không gọi hành trình mock là giao tiếp hệ thống thật đã được xác minh đầy đủ.
8. Với NFR, dùng chỉ tiêu/điều kiện/workload đã duyệt; ghi công cụ, mẫu đo và môi trường. Không suy diễn an toàn/khả năng chịu tải từ smoke test, không tự chạy tải lớn/security scan/fault injection trên hệ thống không thuộc quyền.
9. Tách kết luận kỹ thuật System Test khỏi xác nhận nghiệp vụ của khách hàng. Không tự đóng vai người dùng để ký UAT hoặc đặt project completed sau một report System Test xanh.

## Đầu ra và kiểm tra

Kịch bản/mã ST, dữ liệu, report/run report, danh sách lỗi/giới hạn và mapping về REQ/SPEC/NFR.

Kèm candidate, baseline chain, kế hoạch/case, kết quả từng scope, NFR report đo thực khi có, defect và cờ chặn UAT. Phần không chạy hoặc khác môi trường mục tiêu phải hiển thị. Giữ manifest/version/evidence thật; không tự đổi FAIL/BLOCKED thành PASS để chuyển bước.

Trước trình duyệt: Yêu cầu trong phạm vi có bằng chứng end-to-end/NFR phù hợp; ngưỡng được kiểm bằng phép đo thực; mọi FAIL/BLOCKED/NOT_RUN được nêu rõ.

Lưu version/manifest, metadata nguồn skill và truy vết theo quy tắc chung. Nếu đủ điều kiện, đặt `awaiting_approval`; nếu thiếu điều kiện chặn, ghi `blocked` và phần đã hoàn thành. Báo đường dẫn, thay đổi, kết quả thật và câu duyệt `Duyệt system-test vN của <project-id>`. Trong single_stage, sau ghi duyệt cũng dừng, chỉ nêu bước cần xử lý tiếp.

## Sửa và chạy lại

Sửa đầu ra hoặc tái tạo bước này: giữ bản cũ, tạo vN+1, đánh giá tác động và vô hiệu hóa các phê duyệt bị ảnh hưởng. Không tự làm lại các bước không thuộc yêu cầu. Nếu chỉ sửa cách skill hoạt động, sửa hướng dẫn tương ứng; không thay đầu ra dự án khi chưa được yêu cầu chạy lại. Nếu chỉ chạy lại kiểm thử, dùng run report riêng như quy tắc chung, không tự sửa code/test.


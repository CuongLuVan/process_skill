---
name: software-coding
description: Triển khai, sửa, review và report Coding trong repo hiện tại từ chuỗi Requirement/Spec/Design đã duyệt ở chế độ full hoặc từ ý tưởng và scope được cho phép ở chế độ basic. Kiểm chứng thực, AI chọn test phù hợp, hỗ trợ nhiều host và báo cáo Excel.
---

# Coding — triển khai mã nguồn

## Coding từ ý tưởng — chế độ cơ bản

Khi người dùng chọn chế độ cơ bản/từ ý tưởng đến coding, đọc [basic-workflow.md](../software-lifecycle/references/basic-workflow.md) và dùng `workflow_mode=basic`. Nhận ý tưởng + scope/tiêu chí ngắn và repo hiện tại, triển khai ngay khi đủ rõ; không đòi bốn tài liệu/baseline full, không tạo Architecture/Detail Design/ADR/sơ đồ hay Requirement/Spec riêng. AI tự chọn loại/mức test và có cần viết test mới hay không theo thay đổi, ghi lý do và evidence; không bắt đủ Unit/IT/E2E hoặc stage test riêng. Vẫn kiểm tra code, giữ convention/security/compatibility và kiểm tra repo bắt buộc. Báo file/lý do/kết quả/rủi ro cùng Excel. Các yêu cầu đủ baseline thiết kế và cổng Unit Test dưới đây chỉ áp dụng full; thiếu mode mặc định full, không tự hạ mode để vượt điểm chặn.

## Tương thích nhiều AI host

Dùng cùng nguồn trên Codex, Claude Code, OpenCode, Gemini CLI và qua adapter context trên Aider, Ollama kết hợp agent, GitHub Copilot/Cursor hoặc AI đọc Markdown. Trước khi dùng host khác, đọc [khả năng và cách nạp](../software-lifecycle/references/host-compatibility.md). Giữ nguyên baseline, scope, evidence, policy và Excel; thiếu file/shell/context thì dừng phần phụ thuộc, không giả kết quả. Chỉ một host ghi một dự án tại một thời điểm.

## Software Engineering Coding Standards

Trước triển khai/review, đọc [tiêu chuẩn kỹ thuật chung](../software-lifecycle/references/engineering-coding-standards.md), áp dụng phần Coding và [ma trận rà soát](../software-lifecycle/assets/engineering-standards-review-template.md). Giữ kiến trúc/convention và baseline đã duyệt; áp dụng SOLID/DRY/KISS/YAGNI, Clean Code, DI và pattern phù hợp, không tạo abstraction/code trùng lặp hoặc sửa ngoài phạm vi. Kiểm chứng validation/quyền/lỗi/secrets, performance và tương thích chức năng hiện có. Sau coding bắt buộc chạy test phù hợp (Unit/Integration/E2E theo ảnh hưởng), Lint/Static Analysis theo toolchain và xử lý cảnh báo quan trọng; thiếu evidence/môi trường phải báo BLOCKED/NOT_RUN, không vượt cổng. Cập nhật tài liệu và báo tệp thêm/sửa/xóa, lý do, kết quả test và rủi ro trong report/Excel.

## Điều phối và Excel

Luôn đọc [chính sách chuyển bước và báo cáo Excel](../software-lifecycle/references/progression-and-excel.md). Với pipeline `stop_on_issue`, trả kết quả sạch kèm XLSX đã kiểm tra cho điều phối để thông qua bằng `policy_auto` và tiếp tục; mọi issue/câu hỏi chưa xử lý đều dừng tại bước hiện tại và báo người dùng. Có hoặc không có issue đều xuất `.xlsx` cho mỗi lần thực hiện/review/chạy lại và cập nhật báo cáo tổng hợp. Các chỉ dẫn chờ duyệt bên dưới áp dụng `manual` hoặc cổng cần xác nhận thật. `single_stage` không gọi bước khác. UAT và Handover luôn cần xác nhận thật đúng thẩm quyền/version, không dùng policy_auto thay chữ ký.

Thực hiện riêng giai đoạn `coding` của dự án phần mềm. Có thể tạo mới, sửa đầu ra hoặc chạy lại theo yêu cầu; mặc định dừng trong giai đoạn này, không tự chuyển sang bước khác.

Đây là skill trong bộ hiện có, dùng chung cho Codex CLI/IDE và Claude Code theo [host-compatibility.md](../software-lifecycle/references/host-compatibility.md). Không tạo dự án khác, tự cài global, đổi stack hoặc nhập workflow/plugin của nguồn tham khảo. Khi chỉ được yêu cầu sửa skill, chỉ cập nhật hướng dẫn/mẫu; không tự viết mã sản phẩm hoặc tạo phê duyệt khách hàng. [Nguồn đã đọc và phần điều chỉnh](references/sources.md).

## Chọn chế độ

- **Triển khai/sửa/chạy lại Coding:** đọc [coding-workflow.md](references/coding-workflow.md), dùng [mẫu kế hoạch và báo cáo Coding](assets/coding-report-template.md). Kiểm tra đầy đủ đầu vào trước khi sửa mã sản phẩm.
- **Chỉ review/report:** đọc [coding-review.md](references/coding-review.md), dùng [mẫu báo cáo vấn đề](assets/coding-issues-report-template.md). Không tự sửa code, config, lockfile, trạng thái hoặc phê duyệt. Nếu cần chạy lệnh kiểm tra có tác động tạo file/chạy dịch vụ, dùng phạm vi được phép và báo rõ; review đọc mã không đồng nghĩa đã chạy build/test.
- **Tiếp tục sau gián đoạn:** đọc hồ sơ, diff, hạng mục và bằng chứng hiện có; đối chiếu baseline/code hiện tại rồi chỉ tiếp tục phần còn thiếu. Không làm lại toàn bộ hoặc coi checklist được đánh dấu là bằng chứng hoàn tất.

## Quy tắc dùng chung

Đọc [quy tắc thực hiện và chạy lại](../software-lifecycle/references/stage-execution.md), [trạng thái và phê duyệt](../software-lifecycle/references/state-and-approvals.md) và chỉ mục `coding` trong [hợp đồng giai đoạn](../software-lifecycle/references/stage-contracts.md) trước khi thao tác. Các tệp này thuộc cùng bộ skill; cần giữ thư mục `software-lifecycle` ngang cấp. Không cần tạo agent khác để dùng skill này.

Dùng cùng hồ sơ dự án với skill điều phối, không tạo state riêng xung đột. Tôn trọng `execution_mode=single_stage` khi gọi trực tiếp; nếu điều phối gọi thì trả kết quả cho điều phối. Việc duyệt đầu ra không tự cho phép sửa phạm vi hoặc thực thi tác động bên ngoài.

## Đầu vào

Phải có **Requirement, Specification, Architecture và Detail Design đã duyệt còn hiệu lực**, cùng repository, quy định code, công cụ build và cấu hình môi trường thực có. “Design đã duyệt” bao gồm cả Architecture và Detail Design theo luồng bộ skill này.

Đối chiếu manifest, SHA-256, approval event và input_baselines của từng bước; bốn nhãn approved độc lập chưa đủ nếu Spec/Design vẫn tham chiếu bản yêu cầu cũ. Nếu thiếu, mất hiệu lực hoặc mâu thuẫn chuỗi đầu vào thì ghi blocked, nêu bước cần duyệt lại và không sửa mã sản phẩm. Đọc/xác định phạm vi, đặt câu hỏi hoặc review chẩn đoán được yêu cầu vẫn có thể thực hiện mà không hợp thức hóa baseline.

## Thực hiện

1. Đọc quy định và code liên quan, ghi trạng thái ban đầu, phạm vi thay đổi cục bộ có sẵn và baseline đầu vào đã xác minh. Không ghi đè việc đang làm của người dùng, không tự reset/clean hoặc chuyển branch để làm repo trông sạch.
2. Chuyển DD thành hạng mục triển khai nhỏ vừa đủ, có đường dẫn dự kiến, phụ thuộc, REQ/SPEC/AC/ARCH/DD nguồn và kiểm tra phù hợp. Đây là phân rã công việc trong Coding, không phải tạo một giai đoạn duyệt mới hay hỏi duyệt lại từng thao tác đã nằm trong phạm vi.
3. Thực hiện theo phụ thuộc trong repo/stack đã được chọn; ưu tiên thay đổi tập trung, dùng convention/module sẵn có. Tạo mã thực và nối đầy đủ luồng cần thiết, không dùng hardcode/mock/TODO để giả chức năng hoàn chỉnh. Test fixture có chủ đích phải được phân biệt với đường chạy production.
4. Triển khai hợp đồng, validation, quyền, xử lý lỗi, dữ liệu/transaction, UI và tương thích theo thiết kế khi liên quan. Không tự đổi API/schema/nghiệp vụ hoặc kiến trúc để xử lý trở ngại; nêu tác động và quay về đúng bước thiết kế nếu cần.
5. Cập nhật cấu hình mẫu, dependency/lockfile, migration và tài liệu build/chạy khi phạm vi cần. Không đưa bí mật vào mã/log/báo cáo, không tự nâng toàn bộ dependency hoặc chạy migration trên dữ liệu thật. Đọc và kiểm tra các script build/package trước khi thực thi, không suy ra quyền publish/deploy từ tên “build”.
6. Chạy các kiểm tra thích hợp theo công cụ hiện có: build, type/lint, contract/schema, test hồi quy liên quan, smoke hoặc kiểm tra UI khi thay đổi cần. Bổ sung test có giá trị cho hành vi thay đổi/lỗi khi phù hợp quy định dự án; không viết test chỉ để đủ số lượng. Ghi lệnh/môi trường/revision/exit code/log thật, phân biệt PASS/FAIL/BLOCKED/NOT_RUN.
7. Khi lỗi, tái hiện và tìm bằng chứng nguyên nhân rồi sửa phần liên quan; không sửa thử ngẫu nhiên, tắt check hoặc hạ tiêu chí để báo đạt. Chạy lại kiểm tra bị ảnh hưởng sau bản sửa; không lấy kết quả trước sửa để chứng minh revision mới đúng.
8. Tự review theo coding-review, đối chiếu REQ/SPEC/AC → ARCH → DD → code/config/migration → bằng chứng. Cập nhật truy vết và báo cáo, snapshot code thực rồi trình duyệt Coding. Chưa tuyên bố vượt cổng Unit Test chỉ vì đã chạy một bộ test trong Coding.

## Đầu ra và kiểm tra

Mã nguồn tại vị trí chuẩn của repo; báo cáo Coding, hướng dẫn chạy, danh mục tệp và mapping DD → code.

Báo cáo gồm bảng baseline kế thừa, tiến độ hạng mục, file thực đổi/thêm/xóa, code revision/diff, kết quả lệnh, vấn đề/giới hạn và hướng dẫn chạy trong phạm vi. Không tạo bản sao toàn bộ repo. Manifest phải nhận diện code/config/lockfile/migration/test liên quan và các artifact bị xóa, không chỉ hash báo cáo; loại bí mật/cache/build output khỏi hồ sơ nếu không phải artifact bàn giao đã thống nhất. Chi tiết snapshot nằm trong coding-workflow.

Trước trình duyệt: Đủ chức năng trong phạm vi, không có mã giả đóng vai chức năng hoàn chỉnh; build/kiểm tra phù hợp có bằng chứng hoặc điểm chặn rõ; manifest bao gồm code/config thực được trình.

Điểm chặn còn mở hoặc thiếu bằng chứng bắt buộc thì blocked, chưa awaiting_approval. Giới hạn kiểm tra chỉ được chấp nhận khi người dùng xác nhận rõ phạm vi/rủi ro theo quy tắc ngoại lệ, giữ nguyên trạng thái check chưa chạy/không đạt. Không tự commit/push/merge/release/deploy hoặc chạy kiểm thử phá hủy ngoài phạm vi được phép.

Lưu version/manifest, metadata nguồn skill và truy vết theo quy tắc chung. Nếu đủ điều kiện, đặt `awaiting_approval`; nếu thiếu điều kiện chặn, ghi `blocked` và phần đã hoàn thành. Báo đường dẫn, thay đổi, kết quả thật và câu duyệt `Duyệt coding vN của <project-id>`. Trong single_stage, sau ghi duyệt cũng dừng, chỉ nêu bước cần xử lý tiếp.

## Sửa và chạy lại

Sửa đầu ra hoặc tái tạo bước này: giữ bản cũ, tạo vN+1, đánh giá tác động và vô hiệu hóa các phê duyệt bị ảnh hưởng. Không tự làm lại các bước không thuộc yêu cầu. Nếu chỉ sửa cách skill hoạt động, sửa hướng dẫn tương ứng; không thay đầu ra dự án khi chưa được yêu cầu chạy lại. Nếu chỉ chạy lại kiểm thử, dùng run report riêng như quy tắc chung, không tự sửa code/test.


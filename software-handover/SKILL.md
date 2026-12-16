---
name: software-handover
description: Chuẩn bị, review/report và cập nhật gói Handover sau UAT đã duyệt: kiểm kê phiên bản/hash, tài liệu chạy/sử dụng/vận hành, lỗi còn tồn và xác nhận nhận bàn giao. Dùng Codex/Claude Code trong repo hiện tại, không tự release/deploy hoặc đóng dự án trước duyệt.
---

# Handover — tổng kết bàn giao

## Tương thích nhiều AI host

Dùng cùng nguồn trên Codex, Claude Code, OpenCode, Gemini CLI và qua adapter context trên Aider, Ollama kết hợp agent, GitHub Copilot/Cursor hoặc AI đọc Markdown. Trước khi dùng host khác, đọc [khả năng và cách nạp](../software-lifecycle/references/host-compatibility.md). Giữ nguyên baseline, scope, evidence, policy và Excel; thiếu file/shell/context thì dừng phần phụ thuộc, không giả kết quả. Chỉ một host ghi một dự án tại một thời điểm.

## Điều phối và Excel

Luôn đọc [chính sách chuyển bước và báo cáo Excel](../software-lifecycle/references/progression-and-excel.md). Với pipeline `stop_on_issue`, trả kết quả sạch kèm XLSX đã kiểm tra cho điều phối để thông qua bằng `policy_auto` và tiếp tục; mọi issue/câu hỏi chưa xử lý đều dừng tại bước hiện tại và báo người dùng. Có hoặc không có issue đều xuất `.xlsx` cho mỗi lần thực hiện/review/chạy lại và cập nhật báo cáo tổng hợp. Các chỉ dẫn chờ duyệt bên dưới áp dụng `manual` hoặc cổng cần xác nhận thật. `single_stage` không gọi bước khác. UAT và Handover luôn cần xác nhận thật đúng thẩm quyền/version, không dùng policy_auto thay chữ ký.

Thực hiện riêng giai đoạn `handover` của dự án phần mềm. Có thể tạo mới, sửa đầu ra hoặc chạy lại theo yêu cầu; mặc định dừng trong giai đoạn này, không tự chuyển sang bước khác.

Đọc [handover-workflow.md](references/handover-workflow.md) và [nguồn tham khảo](../software-lifecycle/references/acceptance-handover-sources.md). Dùng chung Codex CLI/IDE và Claude Code, giữ cấu trúc repo và hồ sơ hiện có. Không ép tạo README/AGENTS/CLAUDE mới, sao chép toàn repo, thu toàn bộ chat hoặc cài plugin nguồn.

## Chế độ và mẫu

- Chuẩn bị/cập nhật gói bàn giao: [handover-package-template.md](assets/handover-package-template.md), [artifact-inventory-template.csv](assets/artifact-inventory-template.csv).
- Hướng dẫn tiếp nhận theo phạm vi: [receiver-guide-template.md](assets/receiver-guide-template.md).
- Review/report vấn đề và xác nhận tiếp nhận: [handover-review-receipt-template.md](assets/handover-review-receipt-template.md). Review-only không sửa nguồn, state/phê duyệt, tải/gửi tài liệu bên ngoài hoặc tự thực hiện deploy/migration.
- Tiếp tục/rerun: đọc phiên bản, manifest và phần đã kiểm tra; cập nhật đúng phạm vi, không ghi đè gói đã duyệt hoặc tự coi người nhận đã xác nhận.

## Quy tắc dùng chung

Đọc [quy tắc thực hiện và chạy lại](../software-lifecycle/references/stage-execution.md), [trạng thái và phê duyệt](../software-lifecycle/references/state-and-approvals.md) và chỉ mục `handover` trong [hợp đồng giai đoạn](../software-lifecycle/references/stage-contracts.md) trước khi thao tác. Các tệp này thuộc cùng bộ skill; cần giữ thư mục `software-lifecycle` ngang cấp. Không cần tạo agent khác để dùng skill này.

Dùng cùng hồ sơ dự án với skill điều phối, không tạo state riêng xung đột. Tôn trọng `execution_mode=single_stage` khi gọi trực tiếp; nếu điều phối gọi thì trả kết quả cho điều phối. Việc duyệt đầu ra không tự cho phép sửa phạm vi hoặc thực thi tác động bên ngoài.

## Đầu vào

Requirement, Specification, Architecture, Detail Design, Coding, Unit/Integration/System Test và UAT đã duyệt còn hiệu lực, cùng phạm vi bàn giao đã thống nhất. Kiểm manifest/hash/approval chain, candidate đã nghiệm thu, quyết định UAT và điều kiện/ngoại lệ còn liên quan. Không bàn giao một build khác hoặc dùng nghiệm thu cũ cho nội dung mới mà chưa đánh giá tác động/duyệt lại.

## Thực hiện

1. Kiểm kê tài liệu, revision code, cấu hình mẫu, migration và hướng dẫn thuộc phạm vi; dùng đường dẫn thực, không sao chép bí mật.
2. Tổng hợp bằng chứng kiểm thử, phê duyệt, lỗi/ngoại lệ đã chấp nhận và giới hạn còn lại; không đổi trạng thái test để làm báo cáo đẹp.
3. Chuẩn bị hướng dẫn cài/chạy/sử dụng/vận hành phù hợp phạm vi; phân biệt hướng dẫn triển khai với hành động triển khai.
4. Đối chiếu mọi liên kết/checksum/baseline và checklist bàn giao. Nếu đầu vào mất hiệu lực, ghi chặn thay vì tuyên bố dự án hoàn tất.
5. Chỉ sau người dùng duyệt đúng gói bàn giao và không còn điểm chặn mới đặt project_status=completed; không tự release/deploy.

6. Lập inventory có artifact ID, loại, nguồn/phiên bản/path/hash, quan hệ tới baseline và tình trạng truy cập/kiểm tra. Phân biệt tệp không có, không đọc được và chưa kiểm tra; nguồn mutable chỉ ghi latest không đủ nhận diện bản bàn giao.
7. Hướng dẫn tiếp nhận có điều kiện/công cụ/cấu hình không bí mật, lệnh build/chạy/kiểm tra đã biết, thao tác thường gặp, giới hạn và xử lý sự cố trong phạm vi. Ghi riêng lệnh đã chạy và hướng dẫn chưa xác minh; không tuyên bố reproducible chỉ từ một bản mô tả.
8. Nếu vận hành thuộc scope, bàn giao đầu mối/trách nhiệm thực có, thông tin monitoring/runbook/backup-restore/rollback hoặc đường dẫn tài liệu tương ứng; kiểm tra thực chỉ trong quyền/môi trường cho phép. Không tự chuyển credentials, quyền sở hữu dịch vụ, on-call hoặc cam kết hỗ trợ chưa được thống nhất.
9. Xác nhận nhận file, xác nhận hiểu/có thể vận hành, quyết định nghiệm thu UAT và quyền go-live là các sự kiện khác nhau. Chỉ ghi sự kiện nào có bằng chứng; người nhận tải gói không tự là đã duyệt Handover.

## Đầu ra và kiểm tra

Chỉ mục bàn giao, hướng dẫn trong phạm vi, tổng hợp test/approval/issues và checklist chờ duyệt.

Trước trình duyệt: Tệp truy cập được, đúng phiên bản, hướng dẫn và giới hạn đủ rõ; bằng chứng UAT/phê duyệt hợp lệ; chưa đóng dự án trước khi duyệt.

Không còn điểm chặn trong phạm vi bàn giao và người có quyền chấp nhận đúng gói/version mới ghi approved và project completed theo quy tắc chung. Completed chỉ nói phạm vi dự án đã được duyệt bàn giao, không chứng minh production đã triển khai hoặc mọi nghĩa vụ hỗ trợ tương lai đã kết thúc. Giữ báo cáo test/lỗi/ngoại lệ đúng trạng thái, không đổi FAIL thành PASS trong bản tổng kết.

Lưu version/manifest, metadata nguồn skill và truy vết theo quy tắc chung. Nếu đủ điều kiện, đặt `awaiting_approval`; nếu thiếu điều kiện chặn, ghi `blocked` và phần đã hoàn thành. Báo đường dẫn, thay đổi, kết quả thật và câu duyệt `Duyệt handover vN của <project-id>`. Trong single_stage, sau ghi duyệt cũng dừng, chỉ nêu bước cần xử lý tiếp.

## Sửa và chạy lại

Sửa đầu ra hoặc tái tạo bước này: giữ bản cũ, tạo vN+1, đánh giá tác động và vô hiệu hóa các phê duyệt bị ảnh hưởng. Không tự làm lại các bước không thuộc yêu cầu. Nếu chỉ sửa cách skill hoạt động, sửa hướng dẫn tương ứng; không thay đầu ra dự án khi chưa được yêu cầu chạy lại. Nếu chỉ chạy lại kiểm thử, dùng run report riêng như quy tắc chung, không tự sửa code/test.


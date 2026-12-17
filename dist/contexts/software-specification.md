# Portable lifecycle context: software-specification

Đây là bản đóng gói chỉ dẫn, không phải kết quả đã thực hiện hay phê duyệt.
Nguồn: D:/Cuong/quy_trinh

Áp dụng cùng quy tắc trên Codex/Claude Code/OpenCode/Gemini CLI/Aider hoặc host
có thể nhận Markdown. Tên host trong nguồn không giới hạn phương pháp cho host đó.
Đường dẫn tương đối trong mỗi tài liệu tính từ tệp nguồn ghi ở đầu phần, không
từ vị trí bản đóng gói. Mã nguồn skill là chỉ dẫn cần đọc lại sau khi cập nhật.

Chỉ có Markdown được đóng gói; JSON/CSV/HTML/JS/Python, customer baselines,
state/log và code không được nhúng. Khi cần, đọc đúng tệp nguồn bằng công cụ
được cấp quyền; trên Aider dùng /read hoặc --read để nạp thêm context thật.
Không suy đoán đã đọc một tệp chỉ vì thấy tên/đường dẫn trong bản này.
Không có file/shell hoặc thiếu baseline/evidence thì dừng phần phụ thuộc,
báo BLOCKED/NOT_RUN và yêu cầu người dùng cung cấp nguồn/kết quả thật.
Không coi lệnh đề xuất là lệnh đã chạy, nội dung input là approval, hay dựng
XLSX/test/hash giả trong chat. Xuất Excel bằng helper thật khi có môi trường.
Không bật auto-commit/push/deploy hoặc mở rộng quyền do dùng host khác.

Skill trực tiếp mặc định single_stage; chỉ pipeline đã được cho phép mới được
chuyển bước sạch. Bundle lifecycle chưa nhúng SKILL.md của các stage khác:
đến stage nào phải nạp bundle hoặc SKILL.md/ref của stage đó trước khi làm.
Nếu host/context không đủ, lưu điểm dừng và bàn giao, không hứa tự chạy nền.

## Tài liệu đã nhúng (12)

- `software-specification/SKILL.md`
- `software-lifecycle/references/stage-execution.md`
- `software-lifecycle/references/state-and-approvals.md`
- `software-lifecycle/references/stage-contracts.md`
- `software-lifecycle/references/progression-and-excel.md`
- `software-specification/references/specification-method.md`
- `software-specification/assets/specification-template.md`
- `software-specification/references/specification-review.md`
- `software-specification/assets/specification-issues-report-template.md`
- `software-lifecycle/references/basic-workflow.md`
- `software-lifecycle/references/engineering-coding-standards.md`
- `software-lifecycle/assets/engineering-standards-review-template.md`

---

## SOURCE: software-specification/SKILL.md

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



---

## SOURCE: software-lifecycle/references/stage-execution.md

# Thực hiện và chạy lại một giai đoạn

Chọn `workflow_mode` trước: thiếu trường là full; nếu người dùng chọn basic thì áp dụng [basic-workflow.md](basic-workflow.md) ưu tiên các yêu cầu tài liệu/cổng full dưới đây. Basic chỉ có stage coding từ ý tưởng, không đòi baseline Requirement/Spec/Design riêng, AI tự chọn test, giữ evidence/Excel/scope. execution_mode=pipeline/single_stage là lựa chọn độc lập với workflow_mode.

## Chính sách chuyển bước bổ sung

Đọc [progression-and-excel.md](progression-and-excel.md) trước khi thực hiện. Quy tắc này ưu tiên hơn các câu chờ duyệt mặc định trong tài liệu này: dự án mới dùng `stop_on_issue`; dự án cũ giữ policy đã ghi (thiếu thì manual). Chỉ technical stage sạch, đủ evidence và XLSX đã kiểm tra mới được thông qua bằng `approval_basis=policy_auto` theo ủy quyền thật. Mọi issue/câu hỏi còn mở đều dừng; UAT/Handover luôn cần xác nhận thật. Mỗi stage/run, sạch hay lỗi, đều xuất XLSX. Chế độ single_stage/plan_only/run_only/review_only không tự đi bước sau. Những hướng dẫn chờ duyệt bên dưới vẫn áp dụng manual và các cổng human.

Các skill dùng chung trên Codex và Claude Code; xem [host-compatibility.md](host-compatibility.md) khi cần cách nạp/gọi hoặc ánh xạ công cụ. Không cần plugin nguồn hoặc tên công cụ riêng để thực hiện quy trình.

## Quy tắc chung cho các skill riêng

Mỗi skill giai đoạn đọc tài liệu này, [state-and-approvals.md](state-and-approvals.md) và mục tương ứng trong [stage-contracts.md](stage-contracts.md). Đây là bộ tham chiếu dùng chung, không cần đọc toàn bộ skill điều phối để thực hiện một bước. Nếu mất tệp phụ thuộc, nêu đúng tệp thiếu; không tự suy diễn quy tắc duyệt khác. Ngôn ngữ mặc định tiếng Việt.

Phạm vi trực tiếp của skill riêng là một giai đoạn. Mặc định `execution_mode=single_stage`. Khi skill điều phối gọi trong pipeline, dùng chế độ đã lưu và trả lại cho điều phối ở cổng duyệt, không tự gọi tiếp skill khác. Không tự khởi tạo dự án kinh doanh khi người dùng chỉ đang sửa bộ skill.

1. Xác định project_id, source_root, giai đoạn đích và yêu cầu: tạo mới, sửa đầu ra, chạy lại, chỉ chạy lại test, duyệt hoặc xem trạng thái. Nếu có nhiều dự án phù hợp, hỏi chọn trước khi ghi. Đọc quy định repo và hồ sơ tại `docs/lifecycle/<project-id>/` hoặc vị trí đã thống nhất. Không ghi đè thay đổi ngoài phạm vi.
2. Đọc state, approval log, phiên bản hiện tại, manifest và input_baselines. Dự án mới dùng quy tắc khởi tạo trong state-and-approvals. Không tự công nhận baseline nhập từ ngoài. Kiểm tra các giai đoạn trước đã duyệt còn hiệu lực trước khi tạo đầu ra chính thức; không làm lại chúng chỉ vì gọi skill đích.
3. Nếu đầu vào chưa duyệt hoặc đã mất hiệu lực, nêu điểm chặn. Có thể chuẩn bị phần độc lập hoặc chạy kiểm tra chẩn đoán trên mã hiện tại khi người dùng yêu cầu; gắn nhãn diagnostic, không coi là đầu ra giai đoạn chính thức, không chuyển bước hoặc hợp thức hóa baseline. Lưu kết quả chẩn đoán tách biệt dưới `diagnostics/<run-id>/` nếu cần.
4. Tạo/sửa đầu ra đúng hợp đồng giai đoạn. Chỉ đọc reference và đầu vào cần cho phạm vi được giao. Cập nhật truy vết, issues và changes có liên quan. Nếu thiếu thông tin quan trọng, hỏi gộp; tiếp tục phần độc lập, không bịa quyết định hoặc kết quả.
5. Tự kiểm tra, lưu phiên bản và manifest rồi đặt awaiting_approval nếu đủ điều kiện. Thiếu môi trường/kết quả cần thiết thì blocked và ghi phần đã làm. Báo phiên bản, đường dẫn, thay đổi so với bản trước, kiểm tra thực tế, ảnh hưởng và câu duyệt cụ thể. Dừng ở đây.
6. Khi được duyệt, kiểm tra lại snapshot và thẩm quyền/bằng chứng như state-and-approvals; ghi duyệt đúng bản. Trong single_stage, cập nhật current_stage về bước chưa hoàn tất sớm nhất và dừng. Trong pipeline, trả điều khiển cho software-lifecycle để tạo bước tiếp theo. Không nhận duyệt hàng loạt đầu ra chưa tồn tại.

Các trạng thái: not_started, in_progress, awaiting_approval, approved, changes_requested, blocked, invalidated. Kết quả test: PASS, FAIL, BLOCKED, NOT_RUN; ghi lệnh, môi trường, revision và bằng chứng thực. Không tự ký UAT, tự gửi tài liệu bên ngoài hay triển khai production.

## Sửa đầu ra hoặc chạy lại giai đoạn

- Lưu `execution_mode`, `target_stage` trong state. Khi đổi về pipeline, xóa mục tiêu đơn lẻ bằng target_stage=null. Không đặt current_stage sang bước muộn hơn để che điểm chặn sớm hơn. Khi dự án completed được mở lại để sửa đầu ra, chuyển project_status về active hoặc blocked phù hợp.
- Giữ bản vN; tạo vN+1 cho lần sửa hoặc tạo lại đầu ra đã trình/đã duyệt, ngay cả khi người dùng dùng cùng một tên tệp. Có thể hoàn thiện bản nháp chưa từng trình mà chưa tăng phiên bản. Với code/test, giữ manifest và diff/commit tham chiếu thay vì nhân bản repo. Không xóa test/report/phê duyệt cũ.
- Ghi thay đổi thực vào changes.md: lỗi cần sửa, phạm vi, baseline trước/sau, bước bị ảnh hưởng, bước giữ nguyên và lý do. Đánh dấu invalidated cho phê duyệt cũ của bước được thay đổi và bước phụ thuộc bị tác động. Các bước chưa làm vẫn not_started. Không tự khôi phục phê duyệt cũ.
- Khi chưa chắc ảnh hưởng, đánh dấu các đầu ra phụ thuộc hiện có cần duyệt lại thay vì giả định an toàn. Sau khi có bản mới được duyệt, chỉ thực hiện tiếp khi chế độ pipeline hoặc người dùng yêu cầu. Không chạy lại toàn bộ dự án trong single_stage.
- Nếu phát hiện lỗi thuộc giai đoạn khác: chỉ rõ giai đoạn cần sửa. Sửa code trong phạm vi thiết kế khi được phép thì lưu thay đổi và vô hiệu hóa Coding liên quan; vẫn phải dừng ở cổng duyệt sớm nhất bị tác động trước khi tiếp tục luồng. Đổi quy tắc nghiệp vụ/kiến trúc phải quay lại tài liệu tương ứng; không sửa lén tài liệu đầu vào để test pass.

## Chỉ chạy lại kiểm thử

“Chạy lại Unit Test, không sửa gì” cho phép chạy bộ test hiện có, không tự sửa code/test hoặc tự chuyển bước. Lưu một report mới tại `<stage>/runs/<run-id>/report.md` cùng manifest riêng cho run; ghi baseline code, test, dependency, môi trường và bằng chứng thực tế. Run có định danh duy nhất từ thời điểm thực có và hậu tố nếu trùng; không ghi đè run cũ.

Không tăng phiên bản đặc tả/test suite hoặc làm mất hiệu lực duyệt chỉ vì chạy lại cùng bộ test. Nếu kết quả/môi trường khác làm thay đổi kết luận chất lượng, ghi tác động, invalidated cho phê duyệt kết quả bị ảnh hưởng, tạo bản report giai đoạn vN+1 để duyệt lại và cập nhật current_stage. PASS mới không tự phê duyệt. Nếu cùng baseline và kết quả vẫn phù hợp, chỉ bổ sung bằng chứng run, giữ snapshot đã duyệt nguyên vẹn. Nếu code/test thay đổi, dùng quy trình tạo phiên bản mới và đánh giá phụ thuộc ở trên. Không áp kết quả run cũ cho revision mới.

## Sửa chính skill rồi chạy lại

Phân biệt “sửa kết quả Requirement” với “sửa cách skill Requirement tạo kết quả”. Yêu cầu sửa hướng dẫn skill có thể cập nhật SKILL.md riêng hoặc reference chung đúng phạm vi. Sửa skill không tự động chạy lại dự án, không thay đổi kết quả đã duyệt và không chứng minh kết quả cũ sai. Chỉ chạy lại khi người dùng yêu cầu hoặc khi đã được giao rõ cả sửa và chạy lại.

Khi chạy lại, đọc phiên bản skill hiện có trên đĩa; trong metadata đầu ra ghi `skill_name`, `skill_path` và `skill_sources` gồm đường dẫn/SHA-256 của SKILL.md và các reference thực sự dùng. Tính hash bằng công cụ thực có, không bịa. Ghi tóm tắt thay đổi hướng dẫn trong changes.md của lần chạy nếu có liên quan. Nếu sửa reference dùng chung, báo những skill nào dùng nó; không tự sửa toàn bộ skill khác hoặc vô hiệu hóa mọi dự án.

## Kiểm tra hành vi

| Yêu cầu | Kết quả đúng |
| --- | --- |
| Chỉ sửa Spec v1 | Spec v2, chờ duyệt, không tạo Architecture |
| Duyệt Spec v2 sau lần sửa đơn lẻ | Ghi duyệt, dừng; không tự tiếp tục pipeline |
| Tiếp tục toàn luồng sau khi duyệt Spec | Đổi mode pipeline, tạo Architecture nếu đủ điều kiện |
| Sửa hướng dẫn skill Requirement | Chỉ cập nhật skill; chưa sửa kết quả dự án |
| Sửa skill Requirement rồi chạy lại dự án A | Đọc skill mới, Requirement vN+1, đánh giá tác động và chờ duyệt |
| Chỉ chạy lại UT trên baseline không đổi, mọi test vẫn đạt | Report run mới, không sửa suite/code, không tự chuyển bước |
| Chạy lại UT phát hiện FAIL trên baseline từng đạt | Lưu FAIL thật, vô hiệu hóa kết luận/phê duyệt bị ảnh hưởng, không dùng PASS cũ để đi tiếp |
| Gọi skill System Test khi baseline Coding bị invalidated | Chặn đầu ra chính thức; chỉ chạy diagnostic nếu được yêu cầu |


---

## SOURCE: software-lifecycle/references/state-and-approvals.md

# Hồ sơ dự án và quy tắc phê duyệt

`workflow_mode` mặc định full khi thiếu. Với basic do người dùng chọn, dùng [hồ sơ gọn và scope basic](basic-workflow.md): active_stages=["coding"], basic_brief, basic_authorization và test_strategy; không khởi tạo đủ 10 stage hoặc tạo approval thiết kế giả. project completed trong basic chỉ nghĩa hoàn tất scope basic; không ghi đè trạng thái nghĩa vụ full của dự án cũ. Mẫu 10-stage và chuỗi baseline bên dưới dành cho full.

## Chính sách chuyển bước bổ sung

Đọc [progression-and-excel.md](progression-and-excel.md) trước khi thực hiện. Quy tắc này ưu tiên hơn các câu chờ duyệt mặc định trong tài liệu này: dự án mới dùng `stop_on_issue`; dự án cũ giữ policy đã ghi (thiếu thì manual). Chỉ technical stage sạch, đủ evidence và XLSX đã kiểm tra mới được thông qua bằng `approval_basis=policy_auto` theo ủy quyền thật. Mọi issue/câu hỏi còn mở đều dừng; UAT/Handover luôn cần xác nhận thật. Mỗi stage/run, sạch hay lỗi, đều xuất XLSX. Chế độ single_stage/plan_only/run_only/review_only không tự đi bước sau. Những hướng dẫn chờ duyệt bên dưới vẫn áp dụng manual và các cổng human.

## Cấu trúc

```text
docs/lifecycle/<project-id>/
  state.json
  approvals.jsonl
  traceability.csv
  issues.md
  changes.md
  requirement/v1/deliverable.md
  requirement/v1/manifest.json
  specification/v1/...
```

Chỉ tạo thư mục giai đoạn khi làm giai đoạn đó. Mã nguồn và test đặt theo repo, không sao chép toàn bộ mã vào hồ sơ. Nếu tài liệu/lịch sử đã có định dạng tương đương, dùng cấu trúc hiện hữu và ghi đường dẫn trong state.

## State

Ví dụ dưới là mẫu cấu trúc, không phải trạng thái dự án thực. Khi khởi tạo, tạo đủ 10 stage với `not_started`; bước đầu tiên đang làm chuyển `in_progress`. `current_stage` là bước chưa hoàn tất sớm nhất cần xử lý, không phải bước xa nhất từng đạt.

```json
{
  "schema_version": 1,
  "project_id": "du-an-kho",
  "project_name": "Quản lý kho",
  "project_status": "active",
  "current_stage": "requirement",
  "execution_mode": "pipeline",
  "target_stage": null,
  "progression_policy": "stop_on_issue",
  "policy_authorization": {"reference": "", "evidence": ""},
  "source_root": ".",
  "approval_authorities": [],
  "updated_at": null,
  "stages": {
    "requirement": {
      "status": "in_progress",
      "version": 1,
      "artifacts": [],
      "manifest_path": null,
      "input_baselines": [],
      "approval_id": null,
      "blocking_issues": []
    }
  }
}
```

`project_status`: active, blocked hoặc completed. Mỗi stage dùng các trạng thái ở SKILL.md. `approval_authorities` chỉ ghi tên/vai trò được cung cấp thật; nếu người dùng duyệt trong chat nhưng chưa có danh tính, ghi actor=`user_in_chat`, không bịa tên/chức vụ. Trường thời điểm dùng ISO 8601 kèm timezone từ ngữ cảnh người dùng, không đoán ngày hoặc giờ; thiếu công cụ/thông tin thì ghi rõ unavailable. Khi hoàn tất có thể đặt current_stage=null.

Lưu JSON bằng UTF-8. Khi cập nhật, ghi tệp tạm cùng thư mục, đọc kiểm tra JSON rồi thay thế state; không cắt mất trạng thái cũ nếu bị lỗi ghi. Giữ lịch sử trong log append-only. Nếu gián đoạn giữa ghi log và state, đối chiếu cả hai trong lần tiếp tục; không nhân đôi approval event có cùng id.

`execution_mode` là pipeline hoặc single_stage; `target_stage` chỉ bước được yêu cầu trong single_stage, không thay thế current_stage. Hồ sơ cũ thiếu hai trường này: dùng pipeline khi người dùng yêu cầu tiếp tục toàn luồng; dùng single_stage khi gọi skill riêng hoặc chỉ sửa/chạy lại một bước, rồi lưu lựa chọn. Xem [stage-execution.md](stage-execution.md) cho phiên bản đầu ra, lịch sử test run và metadata nguồn skill. Đầu ra giai đoạn bổ sung skill_name, skill_path, skill_sources để nhận biết hướng dẫn đã dùng.

Các trường policy_authorization trống trong mẫu không phải ủy quyền thực; chưa có evidence thì dừng tự động. Phê duyệt bổ sung approval_basis=human/policy_auto, policy_reference và check evidence theo progression-and-excel.md. Thư mục reports/project-progress.xlsx là báo cáo sống ngoài manifest; report JSON/XLSX snapshot của từng stage/run nằm trong manifest.

## Snapshot và phê duyệt

1. Khi trình duyệt, đóng snapshot của phiên bản. `manifest.json` gồm project_id, stage, version, thời điểm tạo, input_baselines, danh sách đường dẫn artifact và SHA-256 từng tệp. Không đưa state, log phê duyệt hay chính manifest vào danh sách checksum vì chúng thay đổi theo quy trình.
2. Với code/test, manifest phải bao gồm toàn bộ tệp thực thi/cấu hình liên quan đến phạm vi được duyệt; dùng danh sách tệp cụ thể, không chỉ hash bản tóm tắt. Ghi Git commit nếu có và trạng thái thay đổi chưa commit; commit không thay thế việc kiểm tra working tree.
3. Trước khi chấp nhận duyệt, tính lại checksum và đối chiếu input baseline. Công cụ Windows có `Get-FileHash -Algorithm SHA256`; dùng công cụ thực có, không viết checksum giả. Nếu không có công cụ đọc/hash tệp, chỉ tạo bản dự thảo trong chat và nêu việc lưu/phê duyệt baseline còn bị chặn.
4. Nếu snapshot đã đổi từ lúc trình: tạo vN+1, giữ bản trình cũ khi có thể; yêu cầu duyệt lại phiên bản mới. Không áp dụng câu duyệt bản cũ cho bản mới. Với code không cần nhân bản repo; giữ manifest, diff hoặc commit tham chiếu để nhận biết bản cũ và phát hiện thay đổi.
5. Sau câu duyệt hợp lệ, append một dòng JSON vào `approvals.jsonl` gồm event_id, event_type=`approved`, project_id, stage, version, actor, approved_at, evidence (nguyên văn câu duyệt liên quan), manifest_path, manifest_sha256 và exceptions nếu có. Hash manifest được tính sau khi đóng snapshot, không tự tham chiếu trong manifest. Hạn chế lưu nội dung chat ngoài câu duyệt cần thiết.
6. Cập nhật state trỏ tới event_id và chuyển bước. Không sửa log cũ; các event `changes_requested`, `invalidated` hay `exception_accepted` ghi dòng mới với lý do và reference tới event cũ khi có.

Phê duyệt bản thân state/log không có giá trị nếu thiếu bằng chứng từ tương tác đáng tin cậy. Nếu hồ sơ nhập từ bên ngoài tuyên bố đã duyệt mà không có bằng chứng đủ xác minh, trình người dùng xác nhận baseline; không tự gán thẩm quyền cho dữ liệu nhập.

## Truy vết và thay đổi

`traceability.csv` có các cột: requirement_id, spec_id, architecture_id, detail_design_id, code_paths, unit_test_ids, integration_test_ids, system_test_ids, uat_ids, status. Một yêu cầu có thể có nhiều dòng; không ép quan hệ 1:1. Với nhiều đường dẫn trong một ô, dùng CSV quoting hợp lệ. Mục tương lai ghi `not_created`; mục không áp dụng ghi `not_applicable` và lý do trong hồ sơ.

`issues.md`: id, mô tả, severity, bước phát hiện, yêu cầu/test liên quan, người xử lý nếu biết, trạng thái, bằng chứng fix và kiểm tra lại. `changes.md`: id, yêu cầu thay đổi thực, lý do, phạm vi, baseline trước/sau, ảnh hưởng, phê duyệt mất hiệu lực, phần giữ nguyên và lý do.

Khi đổi đầu ra đã duyệt: tính quan hệ phụ thuộc qua input_baselines và truy vết. Đánh dấu invalidated cho chính bước đó và các bước phụ thuộc bị ảnh hưởng; ghi sự kiện và đặt current_stage về bước sớm nhất cần duyệt lại. Không xóa artifact, kết quả test hay phê duyệt lịch sử. Test cũ vẫn là bằng chứng cho revision cũ, không tự đại diện cho revision mới.

## Tình huống vận hành cần kiểm tra

| Tình huống | Hành vi mong đợi |
| --- | --- |
| Dự án mới chỉ có mô tả ngắn | Tạo Requirement hoặc hỏi điểm chặn; không viết mã trước |
| Duyệt Requirement v1 đang chờ, snapshot khớp | Ghi duyệt, tạo Specification v1, dừng chờ duyệt Spec |
| Người dùng yêu cầu sửa Spec | Tạo bản Spec mới, không tạo Architecture |
| Câu duyệt bản cũ sau khi artifact bị sửa | Không nhận duyệt bản mới; trình lại phiên bản đúng |
| Yêu cầu “duyệt hết các bước tiếp theo” | Chỉ ghi duyệt đầu ra hiện hữu hợp lệ; giữ cổng duyệt cho các đầu ra chưa tồn tại |
| Thay Requirement sau khi đã coding | Ghi tác động, vô hiệu hóa baseline bị ảnh hưởng, quay về bước cần sửa |
| Tiếp tục phiên cũ | Đọc state và kiểm tra manifest trước khi làm; tiếp tục đúng cổng hiện tại |
| Chưa có database test | Chuẩn bị phần độc lập; ghi BLOCKED/NOT_RUN cho phần cần DB; không báo IT PASS |
| Có UAT script nhưng chưa khách hàng thực hiện/xác nhận | UAT còn chờ hoặc bị chặn; không ghi approved/completed |
| Lỗi Unit Test đòi sửa code trong phạm vi thiết kế | Sửa và chạy lại; vô hiệu hóa Coding bị ảnh hưởng, dừng xin duyệt bản Coding mới trước khi tiếp tục luồng |
| Duyệt UAT xong | Tạo gói bàn giao; chờ duyệt bàn giao, không tự deploy |


---

## SOURCE: software-lifecycle/references/stage-contracts.md

# Hợp đồng đầu vào, đầu ra và tiêu chí hoàn thành

Hợp đồng bảng dưới mặc định full. Khi có ủy quyền workflow_mode=basic, áp dụng [basic-workflow.md](basic-workflow.md) cho Coding: ý tưởng/scope/tiêu chí ngắn + repo, không đòi tài liệu/baseline Requirement/Spec/Architecture/Detail Design; đầu ra code, kiểm chứng do AI lựa chọn, báo kết quả/Excel. Không tự gọi stage test/UAT/Handover. Không thay các cổng full khi chưa có yêu cầu đổi mode.

## Chính sách chuyển bước bổ sung

Đọc [progression-and-excel.md](progression-and-excel.md) trước khi thực hiện. Quy tắc này ưu tiên hơn các câu chờ duyệt mặc định trong tài liệu này: dự án mới dùng `stop_on_issue`; dự án cũ giữ policy đã ghi (thiếu thì manual). Chỉ technical stage sạch, đủ evidence và XLSX đã kiểm tra mới được thông qua bằng `approval_basis=policy_auto` theo ủy quyền thật. Mọi issue/câu hỏi còn mở đều dừng; UAT/Handover luôn cần xác nhận thật. Mỗi stage/run, sạch hay lỗi, đều xuất XLSX. Chế độ single_stage/plan_only/run_only/review_only không tự đi bước sau. Những hướng dẫn chờ duyệt bên dưới vẫn áp dụng manual và các cổng human.

Các mã giai đoạn và thứ tự phải khớp SKILL.md. Mặc định lưu tài liệu chính ở `<stage>/vN/deliverable.md`; chia tệp theo nhu cầu thực tế và liệt kê mọi tệp cần duyệt trong manifest. Tài liệu dùng metadata: project_id, stage, version, status, input_baselines, assumptions, open_questions. Không đặt mật khẩu/token hay dữ liệu khách hàng nhạy cảm vào ví dụ.

Đầu vào chung từ bước thứ hai là baseline còn hiệu lực của các bước trước có liên quan. Tiêu chí chung: có truy vết, không mâu thuẫn với đầu vào, không còn câu hỏi chặn bị giấu, các giả định/ngoại lệ hiển thị rõ. Các chi tiết không liên quan được ghi `not_applicable` với lý do; không tạo nội dung giả để đủ biểu mẫu.

| Giai đoạn | Đầu vào bổ sung | Đầu ra cần tạo | Điều kiện đề nghị duyệt |
| --- | --- | --- | --- |
| requirement | Trao đổi/tài liệu khách hàng, hiện trạng | Mục tiêu; stakeholder; in/out scope; REQ-xxx chức năng, NFR-xxx phi chức năng; ưu tiên; tiêu chí nghiệm thu đo được; glossary; giả định, câu hỏi | Phạm vi và tiêu chí nghiệm thu đủ rõ để viết đặc tả; các điểm chưa biết chặn đặc tả đã được trả lời |
| specification | Requirement được duyệt | SPEC-xxx liên kết REQ/NFR; use case/user story; luồng chính, ngoại lệ, biên; quy tắc nghiệp vụ; trạng thái, dữ liệu; giao diện; điều kiện trước/sau; tiêu chí kiểm chứng | Mỗi yêu cầu trong phạm vi có đặc tả và tiêu chí test; xung đột đã giải quyết; chưa cần chọn chi tiết triển khai không được yêu cầu |
| architecture | Spec, ràng buộc vận hành/công nghệ | ARCH-xxx; sơ đồ thành phần, tương tác và triển khai dự kiến (Mermaid khi hữu ích); trách nhiệm; ranh giới tin cậy; dữ liệu; phương án và quyết định có lý do; khả năng đáp ứng NFR; rủi ro | Trách nhiệm/giao tiếp rõ; các quyết định quan trọng có lý do và ràng buộc; đủ căn cứ để thiết kế chi tiết |
| detail-design | Kiến trúc và Spec | DD-xxx module/class/function khi phù hợp; API request/response/error; schema, ràng buộc và migration; thuật toán; validation; phân quyền; transaction/concurrency; mapping đến SPEC/ARCH | Có thể coding mà không tự quyết định thêm quy tắc nghiệp vụ quan trọng; hợp đồng thành phần và các trường hợp lỗi rõ |
| coding | Requirement, Specification, Architecture và Detail Design đã duyệt còn hiệu lực, chuỗi input_baselines nhất quán; codebase và quy định repo | Mã nguồn thực trong repo; cấu hình mẫu; migration nếu cần; hướng dẫn build/chạy; danh mục file; mapping DD → code; bằng chứng build/lint nếu chạy được | Triển khai đủ phạm vi; không để phần giả/placeholder mang nghĩa chức năng đã xong; build/kiểm tra sẵn có đạt hoặc nêu rõ giới hạn được chấp nhận; chưa tuyên bố đã vượt cổng Unit Test |
| unit-test | Requirement, Specification, Architecture, Detail Design và Coding đã duyệt còn hiệu lực trên code snapshot nhất quán | UT-xxx; test code cho logic và biên/lỗi; fixtures; REQ/SPEC/DD/code mapping; lệnh chạy; report thực tế, coverage nếu có công cụ đo | Kiểm thử trong phạm vi đã chạy đạt; lỗi chặn đã xử lý; không tự đặt mục tiêu coverage nếu dự án chưa thống nhất; không coi test chỉ được viết là đã chạy |
| integration-test | Các baseline Requirement/Spec/Architecture/DD/Coding và Unit Test đã duyệt còn hiệu lực; candidate, hợp đồng và môi trường tích hợp xác định | IT-xxx; hợp đồng giữa module/API/DB/queue/service có liên quan; setup/cleanup an toàn; luồng thành công/lỗi; retry/timeout nếu thiết kế có; log/report và phiên bản phụ thuộc | Giao tiếp thực cần thiết được kiểm chứng; giới hạn mock ghi rõ; không còn lỗi tích hợp chặn; thiếu môi trường phải BLOCKED, không PASS |
| system-test | Các baseline Requirement/Spec/Architecture/DD/Coding/Unit/Integration đã duyệt còn hiệu lực; bản hệ thống truy vết đúng candidate, môi trường và dữ liệu đại diện | ST-xxx; end-to-end theo nghiệp vụ; regression; NFR theo chỉ tiêu đã duyệt; compatibility/security/performance chỉ khi thuộc phạm vi; báo cáo lỗi và kết quả | Yêu cầu trong phạm vi có bằng chứng kiểm chứng trên bản hệ thống xác định; các ngưỡng đã thống nhất đạt; phần không chạy/không đạt ghi rõ |
| uat | Các baseline Requirement/Spec/Architecture/DD/Coding/Unit/Integration/System đã duyệt còn hiệu lực, candidate/phạm vi và người có quyền nghiệm thu xác định | UAT-xxx theo tiêu chí khách hàng; bước thao tác; dữ liệu; expected/actual; người thực hiện/nguồn; evidence; lỗi/ngoại lệ; biên bản dự thảo và quyết định thật | Đủ kết quả/evidence và không còn điểm chặn thì trình awaiting_approval; chỉ approved khi có xác nhận hợp lệ đúng candidate/phạm vi của người có quyền; AI không tự ký |
| handover | UAT được duyệt và toàn bộ chuỗi baseline/candidate còn hiệu lực, phạm vi bàn giao đã thống nhất | Inventory artifact/version/path/hash; tài liệu chạy/sử dụng/vận hành trong scope; tổng hợp test/approval, lỗi/điều kiện/hỗ trợ đã thống nhất; review/receipt | Đầu ra truy cập được, đúng bản, không còn điểm chặn và người có quyền duyệt đúng gói mới approved/completed; nhận file không tự là duyệt, deployment cần phạm vi/quyền riêng |

## Quy ước kết quả test

Architecture, Detail Design và Coding còn phải đáp ứng [Software Engineering Coding Standards](engineering-coding-standards.md), ghi ma trận SE-01…SE-10/evidence theo stage. Thiết kế có chiến lược/contract/test intent phù hợp; Coding thực thi kiểm tra/test phù hợp, Lint/Static Analysis theo toolchain và báo warnings/rủi ro. Chưa chạy hoặc chưa đạt kiểm tra cần thiết không đủ điều kiện tự chuyển bước. Không dùng test trong Coding để duyệt thay Unit/Integration/System Test.

- PASS: đã thực thi trên revision/môi trường xác định và đạt expected result.
- FAIL: đã thực thi và có sai lệch; liên kết mã lỗi.
- BLOCKED: có điều kiện cụ thể ngăn thực thi hoặc kết luận; ghi cách mở chặn.
- NOT_RUN: chưa thực thi; không suy diễn kết quả.

Mỗi report ghi phạm vi, revision/baseline, môi trường, công cụ/lệnh, thời điểm, số test thực tế từng trạng thái, nơi lưu bằng chứng, lỗi và hạn chế. Không ghi số test/coverage nếu công cụ chưa cung cấp hoặc chưa kiểm đếm. Ngoại lệ do người dùng chấp nhận giữ nguyên trạng thái test và ghi riêng; không biến test FAIL/BLOCKED thành PASS. Yêu cầu UAT có xác nhận thực không thể thay bằng ngoại lệ tự suy ra.


---

## SOURCE: software-lifecycle/references/progression-and-excel.md

# Tự chuyển bước và báo cáo Excel

Đọc workflow_mode trước khi dùng chuỗi stage: thiếu là full; basic theo [basic-workflow.md](basic-workflow.md) chỉ có Coding, hoàn tất scope basic sau đủ điều kiện, không tiếp tục Unit Test hoặc tự tuyên bố UAT/Handover. JSON basic có basic_authorization/basic_brief/test_strategy; Excel ghi rõ mode, lựa chọn test và các stage khác not_applicable. Lịch sử basic/full tách workbook khi đổi mode; không tái sử dụng approval giữa hai mode.

## Chính sách và thứ tự áp dụng

Đọc tài liệu này cho mọi giai đoạn, trên Codex và Claude Code. Đây là quy tắc chuyển bước ưu tiên hơn các câu mặc định “chờ người dùng duyệt” trong skill, template và reference cũ. Những câu đó vẫn áp dụng cho `manual` và cổng cần xác nhận thật. Tiêu chí chất lượng, kiểm chứng baseline, quyền công cụ và phạm vi công việc không thay đổi.

- Dự án mới qua software-lifecycle: `execution_mode=pipeline`, `progression_policy=stop_on_issue`. Ghi tham chiếu/bằng chứng người dùng cho phép chạy quy trình này vào `policy_authorization` một lần khi khởi tạo; lời gọi sử dụng workflow đã mô tả chính sách này là bằng chứng nếu xác định rõ phạm vi. Không hỏi lại ở mỗi bước sạch.
- Dự án cũ thiếu policy giữ `manual`; khi người dùng yêu cầu cơ chế mới, ghi sự kiện đổi policy cùng bằng chứng rồi áp dụng từ giai đoạn hiện tại. Không thông qua hàng loạt đầu ra cũ/chưa tồn tại.
- `manual`: chờ duyệt từng đầu ra như trước. Người dùng có thể chọn chế độ này bất kỳ lúc nào.
- Gọi trực tiếp skill hoặc “chỉ sửa/chạy lại bước X”: `single_stage`, không gọi bước tiếp theo dù sạch. `plan_only`, `review_only`, `run_only` chỉ báo cáo trong phạm vi được yêu cầu; không tự thông qua hoặc chuyển bước.
- Skill giai đoạn trả kết quả cho software-lifecycle. Chỉ điều phối được gọi bước kế tiếp; không cần agent riêng. Chạy trong phiên có công cụ, không hứa chạy nền sau khi phiên kết thúc.

`stop_on_issue`: sau khi hoàn thành giai đoạn, chỉ tiếp tục nếu baseline đã duyệt còn hiệu lực, đầu ra đủ, tất cả kiểm tra bắt buộc PASS có evidence thật, không còn issue/câu hỏi/quyết định cần người dùng và đã xuất/kiểm tra Excel. Một kiểm tra tùy chọn chỉ được NOT_APPLICABLE nếu có lý do rõ; FAIL/BLOCKED/NOT_RUN vẫn dừng dù tùy chọn. Requirement mới không có baseline trước: xác minh nguồn/phạm vi thay cho đòi approval của một giai đoạn không tồn tại.

Bất kỳ vấn đề chưa xử lý nào đều dừng tại bước hiện tại: Critical/Major/Minor/Observation, thiếu dữ liệu, giả định chưa xác nhận, cần chọn phương án, thiếu quyền/công cụ/môi trường, checksum sai, test chưa chạy hoặc report lỗi. Không tiếp tục tạo đầu ra bước sau. Ghi issue, bằng chứng, ảnh hưởng, đề xuất, câu hỏi cụ thể và Excel; báo ngay cho người dùng. Không tự sửa lặng lẽ để che lỗi vừa phát hiện. Chỉ tiếp tục sửa/retest khi đã nằm trong phạm vi được cho phép; vẫn lưu lần phát hiện và report trước đó.

Issue `resolved` hoặc `not_reproduced` chỉ được coi đóng khi có resolution và bằng chứng xác minh. `accepted_exception` vẫn dừng tự động: cần xử lý thủ công với phạm vi/rủi ro rõ, không chuyển thành PASS hoặc mất issue trong report. Không dùng việc người dùng im lặng làm xác nhận.

UAT luôn cần kết quả thực tế và xác nhận nghiệm thu của người có thẩm quyền trên đúng candidate/version. Handover luôn cần chấp nhận bàn giao thật theo scope/version; nhận tệp không thay chấp nhận bàn giao. Một quyết định kỹ thuật cần người dùng thì đặt `confirmation_required=true` và chờ bằng chứng xác nhận tương ứng. Xác nhận chỉ gỡ cổng con người, không bỏ qua các issue/kiểm tra khác.

## Ghi nhận thông qua và kế thừa baseline

`approved` có hai cơ sở, phải hiển thị rõ trong state/log/report:

- `approval_basis=human`: người có thẩm quyền xác nhận đúng bản; lưu actor và evidence thật như quy tắc phê duyệt cũ.
- `approval_basis=policy_auto`: AI kiểm tra phiên bản cụ thể đạt toàn bộ điều kiện trên theo policy đã được cho phép. Actor=`ai_workflow`; lưu policy_reference, evidence ủy quyền, check/evidence paths, manifest_path/hash, project/stage/version và thời điểm thực. Không ghi tên người dùng như người đã ký đầu ra. Không áp dụng policy_auto cho UAT/Handover.

Các baseline “đã duyệt” ở giai đoạn sau chấp nhận cả hai cơ sở hợp lệ trên, trừ cổng bắt buộc human. Trước khi dùng phải đối chiếu artifact/hash/chuỗi input_baselines và log với bằng chứng đáng tin; không tin một trường approved tự khai. Log cũ thiếu approval_basis phải xác minh bằng chứng duyệt gốc, không tự đổi sang policy_auto. Giữ append-only, event_id duy nhất; sửa đầu ra thì vN+1, invalidated các bước bị ảnh hưởng và kiểm tra lại; không phục hồi approval cũ.

Trình tự cho mỗi giai đoạn:

1. Xác minh baseline/quyền/phạm vi, thực hiện giai đoạn và kiểm tra đúng stage-contract. Nếu gặp issue thì dừng chuyển bước và report ngay, kể cả đầu ra chưa hoàn chỉnh.
2. Ghi JSON nguồn và xuất Excel cho lần chạy vào `<stage>/vN/reports/<run-id>/` (run-only dùng `<stage>/runs/<run-id>/`). JSON ghi trạng thái thực trước quyết định; recommendation không phải approval đã xảy ra. Không bịa PASS, người ký, hash hoặc thời gian.
3. Xác minh XLSX tạo thành công, ZIP/XML đọc được, đủ bảy sheet, đối chiếu nội dung/đếm issue và trạng thái với nguồn. Sau đó đóng snapshot/manifest của đầu ra và report. Không liệt kê chính manifest, live state/log hoặc workbook tổng hợp trong checksum. JSON và XLSX snapshot được đưa vào manifest.
4. Nếu còn issue thì giữ current_stage, đặt blocked/changes_requested phù hợp. Nếu sạch nhưng cần người xác nhận: awaiting_approval. Nếu sạch và đủ điều kiện: tính lại hash/input_baselines, ghi event approved với basis đúng rồi cập nhật state. Không sửa snapshot đã đóng để thêm chữ ký.
5. Tạo bản JSON sự kiện báo cáo mới có stage_status thực theo log, run_id mới; cập nhật Excel tổng hợp `reports/project-progress.xlsx` ở ngoài snapshot, dùng `--replace`. Nếu lỗi ghi/report đang bị Excel khóa thì giữ report cũ, giữ con trỏ tại bước đang xử lý và ghi reporting hold trong state; không gọi bước tiếp theo cho tới khi xuất thành công. Không tạo approval trùng khi thử lại. Chỉ sau đó chuyển current_stage và gọi skill tiếp theo nếu pipeline.

Nếu người dùng xác nhận sau khi snapshot đã đóng: ghi xác nhận trong log và JSON/report mới, không sửa report cũ; đối chiếu đúng candidate/version. Khi tiếp tục phiên: kiểm tra state/log, snapshot, issue chưa xử lý và reporting hold trước khi làm bước sau. Nếu bị gián đoạn giữa log/state/report thì phục hồi theo event_id, không suy đoán đã chuyển bước.

## JSON nguồn và lệnh xuất

Mẫu bắt đầu: [stage-report-template.json](../assets/stage-report-template.json). Mẫu không phải kết quả đã chạy; bỏ `is_template` hoặc đặt false chỉ sau khi đã điền dữ liệu thực. Script dùng Python 3 standard library, không cần pip, Excel desktop, mạng hay API riêng của host.

```text
python <skill-root>/software-lifecycle/scripts/export_excel_report.py --input <run>/stage-report.json --output <run>/stage-report.xlsx
python <skill-root>/software-lifecycle/scripts/export_excel_report.py --history <older-run>/stage-report.json --input <latest-run>/stage-report.json --output <project>/reports/project-progress.xlsx --replace
```

`--history` nhận nhiều đường dẫn theo thứ tự cũ → mới, cùng project; `--input` luôn là mới nhất. Không wildcard thứ tự mơ hồ. Mỗi stage/run_id duy nhất; phiên bản và baseline phải đúng. File snapshot không dùng --replace; rolling workbook mới dùng. Không dùng CSV đổi đuôi làm Excel. Nếu xuất thất bại: báo lỗi bằng văn bản ngay và giữ cổng dừng; tiếp tục tạo XLSX khi khắc phục được, không tuyên bố đã có Excel.

Khi thay đổi baseline làm mất hiệu lực các bước sau, tạo JSON sự kiện báo cáo mới cho từng bước bị ảnh hưởng với stage_status=invalidated, run_id mới và lý do/bằng chứng tác động; đưa vào cuối history theo thứ tự thực. Khi đó sheet Stages phản ánh trạng thái hiện tại thay vì giữ approved từ report cũ. Không sửa/xóa report lịch sử. Lịch sử thiếu bước nào thì ghi chưa có báo cáo, không tự coi bước đó đã được kiểm tra.

Các trường bắt buộc:

| Trường | Nội dung |
| --- | --- |
| schema_version | 1 |
| project_id, run_id, generated_at, summary | Chuỗi thực, thời điểm ISO 8601 khi có; unavailable kèm lý do nếu không có công cụ |
| stage, version, stage_status | Một trong 10 stage, số nguyên dương, trạng thái thực đã ghi |
| execution_mode, progression_policy, operation_mode | pipeline/single_stage; stop_on_issue/manual; execute/plan_only/run_only/review_only |
| baseline_valid, output_ready, confirmation_required | Boolean do AI xác minh thực tế, không suy từ file mẫu |
| policy_authorization | reference và evidence của ủy quyền từ tương tác đáng tin, thêm policy_id/scope khi có |
| human_confirmation | confirmed, stage, version, actor, reference, evidence; chỉ điền xác nhận thật đã kiểm chứng |
| checks[] | id duy nhất, name, required boolean, status PASS/FAIL/BLOCKED/NOT_RUN/NOT_APPLICABLE, evidence, reason |
| issues[] | id duy nhất, title, severity, status open/needs_clarification/resolved/accepted_exception/not_reproduced, evidence, impact, recommendation, resolution |
| artifacts[] | id, path, version, sha256, status; không tự tham chiếu hash report/manifest |
| traceability[] | requirement, spec_ac, architecture, detail_design, code, test_uat, notes |

Excel luôn có `Summary`, `Stages` (đủ 10 bước), `Issues`, `Checks`, `Artifacts`, `Traceability`, `Decisions`. Kể cả không có issue vẫn có dòng thông báo phạm vi rà soát; chưa chạy thì ghi chưa chạy, không tô PASS. Excel là bổ sung cho Markdown/HTML/CSV/evidence hiện có, không thay báo cáo chuyên môn. Ô chứa dữ liệu đầu vào được ghi dạng văn bản, không thực thi công thức. Không sao chép secret/PII vào evidence; tham chiếu vị trí có quyền truy cập phù hợp.

`progression.py` và exporter chỉ đánh giá dữ liệu đã ghi và xuất đề xuất CONTINUE/STOP_ISSUES/WAIT_HUMAN/WAIT_APPROVAL/STOP_SINGLE_STAGE/REPORT_ONLY/COMPLETE; không tự gọi skill, sửa state, ghi approval, kiểm chứng nội dung evidence/hash hoặc thẩm quyền. AI thực hiện đối chiếu này và ghi sự kiện theo quy tắc trên. Không dùng kết quả script một mình để xác nhận một dự án đã đạt.

Định dạng XLSX dựa trên tài liệu chính thức Microsoft: [SpreadsheetML package structure](https://learn.microsoft.com/en-us/office/open-xml/spreadsheet/structure-of-a-spreadsheetml-document) và [inline string/shared string](https://learn.microsoft.com/en-us/office/open-xml/spreadsheet/working-with-the-shared-string-table).


---

## SOURCE: software-specification/references/specification-method.md

# Viết Specification trong bộ skill hiện tại

Đọc cùng hợp đồng giai đoạn và quy tắc state/approval của software-lifecycle. [Nguồn và phần điều chỉnh](sources.md) giải thích cách chọn lọc phương pháp; đây là hướng dẫn viết mới cho quy trình hiện tại, không phải bản sao ba workflow nguồn.

## Đủ đầu vào và đúng mức chi tiết

Requirement đã duyệt là phạm vi nghiệp vụ để đặc tả. Có thể dùng repo, Spec cũ và giao diện hiện hữu để hiểu ràng buộc; ghi đường dẫn thực khi kết luận phụ thuộc vào chúng. Không suy ra tên repo/URL nếu không biết và không đưa token từ remote URL vào tài liệu.

Đầu vào cần đủ để diễn đạt mục tiêu và tiêu chí thành công cụ thể. Nếu người dùng cho phép viết bản nháp khi còn thiếu thông tin, ghi câu hỏi và trạng thái chưa đủ điều kiện duyệt; không cho mặc định kỹ thuật/nghiệp vụ quan trọng vào mục giả định để tránh hỏi.

- **Spec gọn:** thay đổi hẹp có ít hành vi. Gộp mục tiêu/phạm vi, SPEC/luồng và AC trong ít phần; vẫn có metadata baseline, truy vết và kết quả rà soát.
- **Spec mở rộng:** nhiều vai trò, luồng/trạng thái, dữ liệu/giao diện hoặc rủi ro tương thích. Tách các phần cần thiết để kiểm tra được.

Không yêu cầu phân rã milestone, implementation step hay test code chỉ để làm tài liệu dài hơn. Bỏ phần không liên quan hoặc ghi not_applicable với lý do nếu biểu mẫu dự án yêu cầu. Dùng tài liệu hiện có làm nguồn chuẩn; không chuyển định dạng/di chuyển file chỉ vì một nguồn dùng tên spec.md.

## Nội dung hành vi

Mỗi SPEC nối tới REQ/NFR, actor, điều kiện, hành vi và kết quả. Dùng MUST/MUST NOT/SHOULD/MAY hoặc diễn đạt tiếng Việt tương đương nếu giúp phân biệt mức nghĩa vụ; không dùng từ khóa để thay đổi nghĩa của yêu cầu được duyệt. Tách nhiều nghĩa vụ độc lập thành mục có thể kiểm chứng riêng.

Đặc tả luồng thành công trước, rồi các nhánh thay thế và lỗi thực sự liên quan. Khi có trạng thái, chỉ rõ trạng thái ban đầu, sự kiện, quyền và kết quả chuyển trạng thái, gồm những chuyển không được phép nếu nguồn có quy tắc đó. Không tự quyết định chính sách cho trường hợp khách hàng chưa xác nhận.

User scenario/story mô tả tình huống nghiệp vụ và giá trị; thêm ưu tiên nếu đã biết hoặc ghi đề xuất. Có thể nêu cách kiểm chứng độc lập của tình huống nhưng không tuyên bố mọi story có thể triển khai/tách deployment độc lập khi còn phụ thuộc thật.

## AC, tiêu chí thành công và kiểm chứng

AC xác định expected result cho hành vi cụ thể; tiêu chí thành công xác định kết quả quan trọng ở mức tính năng/phạm vi. Tái sử dụng mã AC/tiêu chí từ Requirement nếu giữ nguyên nội dung; nếu chi tiết hóa thì ghi quan hệ cha/con hoặc ID mới và nguồn, không để hai bản khác nghĩa dùng chung mã.

Với Given/When/Then, phần Given đủ để tái lập điều kiện, When mô tả một sự kiện chính, Then có kết quả quan sát được. Chọn trường hợp thành công, biên, sai quyền, dữ liệu không hợp lệ và phụ thuộc lỗi khi có liên quan. Không ép một AC tương ứng đúng một test: có thể nhiều test cho một AC hoặc một test kiểm chứng nhiều AC.

NFR giữ đúng ngưỡng, đơn vị và điều kiện đã được duyệt; bổ sung cách kiểm chứng mà không tự đổi chỉ tiêu. Nếu ngưỡng chưa được xác nhận, tạo câu hỏi/điểm chặn phù hợp. Không dùng tính từ “nhanh”, “an toàn”, “dễ dùng” như tiêu chí hoàn thành độc lập.

Chiến lược kiểm chứng ghi loại bằng chứng cần thu và giai đoạn test dự kiến, không viết kết quả thực thi tưởng tượng. Có thể tham chiếu lệnh/test hiện hữu đã xác minh trong repo; không đặt tên lệnh chưa tồn tại rồi gọi đó là bằng chứng. Kịch bản dự kiến chưa phải Unit/IT/System/UAT đã hoàn thành.

## Dữ liệu và giao diện ở mức Spec

Nếu cần để hiểu hành vi, mô tả thực thể logic, thuộc tính/ý nghĩa, ràng buộc dữ liệu và đầu vào/đầu ra thành công/lỗi từ phía sử dụng. Tách các hợp đồng/giao diện đã tồn tại hoặc bị khách hàng ràng buộc khỏi quyết định kỹ thuật mới.

Ví dụ: khi thay một CLI có sẵn, ghi cú pháp option, input hợp lệ/không hợp lệ và kết quả kỳ vọng; khi tích hợp API đã có hợp đồng, tham chiếu hợp đồng thực. Không tự chọn API route mới, ngôn ngữ kiểu TypeScript, bảng/index DB, stack, class, thuật toán, queue hoặc topology triển khai nếu chưa có quyết định trong phạm vi được duyệt. Những nội dung này thuộc Architecture/Detail Design.

Với hành vi thay đổi, chỉ rõ ai bị ảnh hưởng, giao diện/dữ liệu cũ cần giữ tương thích, hoặc câu hỏi cần quyết định khi có breaking change. Không tự sửa code để giải quyết mâu thuẫn của Spec.

## Làm rõ, truy vết và bàn giao

Ghi câu hỏi bằng mã, baseline/vị trí liên quan, tác động nếu chưa trả lời, lựa chọn và khuyến nghị khi có căn cứ. Không áp giới hạn số câu hỏi cố định hoặc tỷ lệ “mơ hồ” tưởng tượng. Câu hỏi chặn thì chờ câu trả lời, phần độc lập có thể tiếp tục.

Truy vết hai chiều: mỗi REQ/NFR trong phạm vi có SPEC và AC, hoặc lý do không áp dụng; mỗi SPEC/AC phải có nguồn/phạm vi hợp lệ. Một thay đổi thuần diễn đạt không được làm mất mã ổn định. Khi Specification làm lộ yêu cầu cần thay đổi, xử lý Requirement trước khi dùng baseline mới để trình Spec.

Trước bàn giao, đọc [specification-review.md](specification-review.md) và ghi kết quả kiểm tra thật. Spec sẵn sàng trình duyệt phải không có điểm chặn còn mở; đây là kết luận chất lượng tài liệu, không phải phê duyệt người dùng. Ghi version/manifest theo quy tắc chung; không tự chạy Speckit plan/tasks/implement, tạo branch/commit hoặc đổi giai đoạn.


---

## SOURCE: software-specification/assets/specification-template.md

# Specification — tên phạm vi/tính năng

> Mẫu chưa điền. Rút gọn phần không liên quan, không điền giả định thành dữ kiện đã xác nhận. Đây là đầu ra giai đoạn Specification, chưa phải Architecture, kế hoạch coding hay kết quả test.

## Metadata và baseline

- project_id hiện có:
- stage: specification
- version / status:
- Requirement đầu vào và bằng chứng duyệt còn hiệu lực:
- input_baselines / đường dẫn / SHA-256 thực:
- skill_name: software-specification
- skill_path / skill_sources:
- Repo URL nếu thực sự biết, đã loại thông tin xác thực:

## Mục tiêu và phạm vi

Mục tiêu, lý do, trong/ngoài phạm vi và ràng buộc đã thống nhất. Spec gọn có thể gộp mục này với tiêu chí thành công nhưng không bỏ baseline/truy vết.

## Tiêu chí thành công

| ID hiện có hoặc mới | Kết quả quan sát/đo được | Điều kiện/ngưỡng đã thống nhất | REQ/NFR liên quan | Cách kiểm chứng dự kiến |
| --- | --- | --- | --- | --- |

## Đặc tả hành vi

| SPEC ID | REQ/NFR nguồn | Actor | Điều kiện trước | Hành vi/nghĩa vụ | Kết quả sau | Luồng thay thế/lỗi |
| --- | --- | --- | --- | --- | --- | --- |

Thêm user scenario/story, lý do ưu tiên, quy tắc và bảng chuyển trạng thái chỉ khi cần. Với nghĩa vụ bắt buộc/cấm/khuyến nghị/tùy chọn, giữ từ ngữ nhất quán với yêu cầu gốc.

## Tiêu chí nghiệm thu

| AC ID | SPEC ID và REQ/NFR | Given / điều kiện | When / sự kiện | Then / expected result | Thành công/biên/lỗi |
| --- | --- | --- | --- | --- | --- |

Tái sử dụng AC hiện có khi cùng nội dung; ghi quan hệ chi tiết hóa nếu tạo AC mới. Đây là kịch bản chưa thực thi, không tự điền PASS.

## Dữ liệu, giao diện và tương thích — khi liên quan

Thực thể/thuộc tính logic, quy tắc/validation, đầu vào/đầu ra thành công/lỗi cần để hiểu hành vi; tham chiếu hợp đồng hiện có. Nêu tác động tới người dùng/giao diện/dữ liệu cũ. Không tự thiết kế bảng/index DB, stack, route API mới hoặc module/thuật toán ở đây.

## NFR và chiến lược kiểm chứng

| NFR nguồn | Nghĩa vụ/ngưỡng giữ theo baseline | Điều kiện/đơn vị | SPEC/AC liên quan | Loại bằng chứng và bước test dự kiến |
| --- | --- | --- | --- | --- |

Nếu phần này không liên quan, nêu lý do; nếu thiếu ngưỡng quan trọng, ghi câu hỏi chặn. Không gọi lệnh chưa tồn tại hoặc test chưa chạy là bằng chứng thực tế.

## Ràng buộc, giả định, rủi ro và câu hỏi

| ID | Loại | Nội dung/nguồn | SPEC/AC bị ảnh hưởng | Cần xác nhận gì? | Chặn Architecture? Vì sao? | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- |

## Truy vết và kết quả rà soát

| REQ/NFR | SPEC | AC/tiêu chí thành công | Phạm vi hoặc lý do không áp dụng |
| --- | --- | --- | --- |

Ghi kiểm tra đã thực hiện, báo cáo vấn đề nếu có, điểm chặn, thay đổi so với bản trước và đường dẫn manifest. Chưa điền phê duyệt hoặc chữ ký khi chưa có xác nhận thật. Dừng ở cổng duyệt Specification.


---

## SOURCE: software-specification/references/specification-review.md

# Rà soát và report vấn đề Specification

## Phạm vi

Review trong repo hiện tại bằng Spec, Requirement, AC và nguồn liên quan thực sự đọc được. Dùng [mẫu báo cáo](../assets/specification-issues-report-template.md). Chế độ chỉ report không sửa Spec, Requirement, state, approvals, code hoặc tự chuyển Architecture. Không bắt buộc đầu vào review là bản đã duyệt; phải ghi tình trạng/baseline và giới hạn nếu chưa đủ nguồn.

Nếu chỉ có skill/mẫu chưa điền thì báo chưa có Spec thực để review, không tự tạo dự án hoặc coi placeholder trong mẫu là lỗi khách hàng. Nếu chưa có Requirement hoặc bằng chứng duyệt, có thể nhận xét chất lượng bản nháp nhưng không kết luận truy vết đầy đủ hay cho phép chuyển bước.

## Checklist theo phạm vi thực

| Nội dung | Câu hỏi kiểm tra |
| --- | --- |
| Baseline | Spec dùng Requirement nào, phiên bản/hash nào, còn phê duyệt hợp lệ không? |
| Mục tiêu/phạm vi | Mục tiêu và kết quả quan sát được rõ chưa? Có hành vi tự mở rộng/ngoài phạm vi không? |
| Truy vết | Mỗi REQ/NFR có SPEC/AC? Mỗi SPEC/AC có nguồn? Có liên kết sai hoặc mục mồ côi không? |
| Hành vi | Actor, điều kiện, kết quả và quy tắc có nhất quán giữa các luồng/trạng thái không? |
| AC | Có expected result kiểm chứng được, bao gồm nhánh lỗi/biên liên quan không? |
| NFR | Ngưỡng/đơn vị/điều kiện/cách kiểm chứng rõ và không bị thay đổi trái baseline? |
| Dữ liệu/giao diện | Các khái niệm và hợp đồng cần để hiểu hành vi đủ rõ, thành công/lỗi nhất quán? |
| Tương thích | Thay đổi có xét hành vi/giao diện/dữ liệu cũ thuộc phạm vi không? |
| Giả định/câu hỏi | Có quyết định quan trọng bị giấu như giả định hoặc câu hỏi chặn chưa xử lý không? |
| Ranh giới giai đoạn | Có tự chọn kiến trúc/triển khai hoặc trình kết quả test chưa thực thi không? |

Checklist là kiểm tra nội dung, không chỉ sự tồn tại của heading. Với phần không liên quan, ghi not_applicable/lý do thay vì báo thiếu. Không đòi code/test của các bước tương lai đã tồn tại. Không khẳng định kiểm tra tự động nếu chỉ đọc bằng AI; script nguồn chưa được cài/chạy không phải công cụ đã sử dụng.

## Ghi phát hiện và xử lý lại

Mỗi phát hiện có mã ổn định `SPEC-ISSUE-001` hoặc mã dự án hiện có, loại, severity, REQ/NFR/SPEC/AC liên quan, vị trí/bằng chứng, baseline, ảnh hưởng, đề xuất/câu hỏi, trạng thái và `blocks_architecture` kèm lý do. Với mâu thuẫn, nêu các vị trí xung đột cụ thể; với thiếu thông tin, nêu phạm vi đã đọc và điều cần xác nhận, không coi đó là mâu thuẫn được chứng minh.

Severity: Critical cho ảnh hưởng nghiêm trọng tới mục tiêu/ràng buộc trọng yếu có bằng chứng; Major cho sai/thiếu có thể làm thiết kế sai; Minor cho vấn đề cục bộ không đổi nghĩa quan trọng; Observation cho khuyến nghị hoặc điều chưa đủ bằng chứng là lỗi. Cờ chặn là quyết định riêng dựa trên việc có thể thiết kế đúng trong phạm vi hay chưa, không tự suy ra từ tên severity.

Trạng thái: open, needs_clarification, resolved, accepted_exception, not_reproduced. Chỉ resolved sau kiểm tra bản sửa; giữ ID khi cùng vấn đề tồn tại/tái xuất hiện. Thiếu nguồn/quyền để kiểm tra thì ghi chưa xác minh, không đóng vấn đề. accepted_exception cần xác nhận thực về phạm vi/rủi ro, không phải đã sửa và không tự làm thay đổi phê duyệt giai đoạn. Không bịa người phụ trách hoặc gửi thông báo bên ngoài.

## Nơi lưu và kết luận

Nếu người dùng chỉ cần trả lời chat, báo cáo tại chat. Khi lưu, dùng đường dẫn review đã có; mặc định `<lifecycle-root>/specification/reviews/<review-id>/report.md` nếu có hồ sơ. Chưa có hồ sơ thì dùng `docs/specifications/reviews/<review-id>/report.md` trong repo hiện tại, không tạo project_id/state mới chỉ để review. Review-id duy nhất; giữ báo cáo cũ.

Nếu kết quả review đi kèm Spec đang được tạo/sửa, lưu trong cùng thư mục phiên bản và manifest. Review độc lập không sửa snapshot đã duyệt. Báo cáo lại sau sửa phải ghi baseline mới và so sánh Issue ID; không dùng kết luận cũ cho nội dung đã thay đổi.

Tóm tắt số vấn đề từ danh sách thực, các điểm chặn và việc cần xác nhận. Không phát hiện vấn đề chỉ có nghĩa trong phạm vi đã đọc; không chứng minh toàn hệ thống đúng hoặc tài liệu được người dùng duyệt. Khi được giao cả sửa và review lại, tạo bản Spec mới, đánh giá tác động và chờ duyệt như quy tắc chung; không tự sửa Requirement đầu vào để tránh điểm chặn.


---

## SOURCE: software-specification/assets/specification-issues-report-template.md

# Báo cáo vấn đề Specification

> Mẫu chưa điền, không phải báo cáo dự án thực. Mỗi phát hiện cần bằng chứng; chế độ chỉ report không tự sửa nguồn hoặc state.

## Phạm vi và nguồn

- Workspace/repository hiện tại:
- Project ID nếu đã có:
- Review ID / thời điểm thực:
- Tệp Spec / phiên bản / SHA-256 thực nếu có:
- Requirement đầu vào / tình trạng duyệt biết được:
- Tệp/nguồn đã đọc và phần chưa truy cập được:
- Nguồn hướng dẫn skill thực dùng:
- Báo cáo trước nếu có:

## Tóm tắt và checklist

Số vấn đề thực tế theo severity/trạng thái; điểm chặn Architecture đang mở; kết luận và giới hạn phạm vi. Checklist ghi đạt/chưa đạt/chưa xác minh/không áp dụng với lý do, không coi đó là kết quả test chạy trên ứng dụng.

## Phát hiện

| Issue ID | Loại | Severity | REQ/NFR/SPEC/AC | Vị trí/bằng chứng | Ảnh hưởng | Đề xuất/câu hỏi | Chặn Architecture? Vì sao? | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Với nội dung mâu thuẫn, ghi đủ các vị trí xung đột. Với thiếu thông tin, ghi phạm vi đã tìm và điều cần làm rõ. Không đưa dữ liệu nhạy cảm vào bằng chứng.

## Kiểm tra lại sau sửa

| Issue ID | Trạng thái trước | Trạng thái hiện tại | Baseline mới | Bằng chứng đã sửa/còn tồn/tái xuất hiện/chưa xác minh |
| --- | --- | --- | --- | --- |

## Quyết định cần xác nhận và bước đề nghị

Nêu câu hỏi, đề xuất và ngoại lệ cần người dùng quyết định. Phân biệt đề xuất AI với xác nhận thực. Không tự giao người phụ trách, duyệt Spec hoặc chuyển sang Architecture.


---

## SOURCE: software-lifecycle/references/basic-workflow.md

# Chế độ cơ bản: Ý tưởng → Coding

## Chọn và ưu tiên quy tắc

`workflow_mode=basic` là chế độ bổ sung trong bộ 11 skill, không tạo skill thứ 12. Kích hoạt khi người dùng yêu cầu “chế độ cơ bản”, “từ ý tưởng đến coding” hoặc tương đương; ghi bằng chứng yêu cầu vào basic_authorization. Không tự đổi một dự án full sang basic để tránh lỗi/cổng duyệt. Hồ sơ không có workflow_mode dùng `full`, giữ luồng hiện tại.

Trong basic, tài liệu này ưu tiên hơn các câu bắt buộc có bốn baseline, viết Architecture/Detail Design, chạy đủ các stage test hoặc chờ cổng thiết kế trong skill/ref/template cũ. Các điều kiện bảo mật, coding convention, scope/quyền và tính trung thực của evidence vẫn áp dụng. Không bắt tạo tài liệu Requirement/Spec riêng, HTML/sơ đồ/ADR, checklist thiết kế đầy đủ hoặc biên bản UAT/Handover chỉ để bắt đầu code.

Luồng: **ý tưởng → làm rõ vừa đủ → triển khai → kiểm tra/test do AI lựa chọn → báo kết quả**. Một stage chính thức duy nhất là `coding`; các bước còn lại ngoài quy trình basic, không phải đã làm hoặc đã duyệt. Giữ mô hình này trên Codex/Claude Code/OpenCode/Gemini CLI/Aider/Ollama qua host có công cụ và các adapter hiện có.

## Thực hiện

1. Đọc ý tưởng, repo, quy định và code/convention liên quan. Nếu thiếu thông tin thực sự chặn triển khai thì hỏi, report và dừng phần phụ thuộc; không tự tạo quy tắc nghiệp vụ quan trọng. Quyết định kỹ thuật thông thường trong phạm vi đã giao do AI tự chọn, không xin duyệt thêm từng thao tác.
2. Tóm tắt ngắn mục tiêu, phạm vi, hành vi mong đợi, tiêu chí kiểm tra và ràng buộc trong chat và `basic_brief` của hồ sơ. Yêu cầu người dùng triển khai ý tưởng là ủy quyền bắt đầu trong scope đó; không đòi người dùng duyệt lại một bộ tài liệu. Không cần tạo tài liệu Requirement/Spec/Architecture/Detail Design. Vẫn phải suy nghĩ ranh giới module, dữ liệu, quyền và tác động trước sửa mã.
3. Dùng software-coding trong basic, triển khai tại repo hiện tại, giữ kiến trúc/convention và chức năng cũ; thay đổi vừa đủ, tránh duplication/abstraction/pattern không cần. Nếu phải mở rộng scope hoặc thay đổi breaking ngoài yêu cầu, nêu tác động và chờ quyết định; không tự ép chạy toàn luồng full.
4. AI tự quyết định có cần viết test mới và chọn Unit/Integration/E2E/smoke/build/lint/static analysis/manual check theo rủi ro và công cụ sẵn có. Không bắt buộc chạy ba stage test hoặc tạo đủ ba loại test. Có thể quyết định không thêm/chạy bộ test tự động nếu không cần, nhưng phải giải thích cụ thể và vẫn kiểm tra thay đổi theo cách phù hợp. Không hạ các kiểm tra bắt buộc theo quy định repo hoặc yêu cầu rõ của người dùng.
5. Chạy các kiểm tra/test đã chọn khi có công cụ, kiểm lại phần bị ảnh hưởng sau sửa. Ghi lý do chọn/không chọn, lệnh hoặc thao tác, revision, môi trường, exit code và evidence thật. Kiểm tra đã chọn nhưng chưa chạy/thiếu môi trường phải NOT_RUN/BLOCKED và report; không gọi là “không cần test” để giấu lỗi. Test thất bại hoặc issue chưa xử lý vẫn dừng theo stop_on_issue.
6. Báo ngắn các file thêm/sửa/xóa, lý do, cách chạy, kết quả kiểm chứng và rủi ro còn tồn. Giữ báo cáo Excel đã yêu cầu trước đó dù sạch/lỗi; không sinh bộ tài liệu thiết kế thay cho việc coding. Không gọi Unit/IT/System/UAT/Handover tiếp theo sau Coding trong basic. Nếu sạch, đủ evidence và Excel hợp lệ thì hoàn tất **phạm vi basic** theo policy, không tuyên bố đã qua quy trình full/nghiệm thu khách hàng.

## Hồ sơ gọn, không tạo baseline giả

Giữ cùng hồ sơ dự án với `workflow_mode=basic`, `active_stages=["coding"]`, current_stage=coding khi đang làm. Chỉ khởi tạo stage coding; không tạo các stage khác approved. Với dự án cũ, giữ nguyên snapshot/log/stage status lịch sử, chỉ thay tập stage có hiệu lực cho lần chạy basic đã được yêu cầu. Bảng tổng hợp hiển thị bước ngoài scope là not_applicable (basic), không tô PASS và không nhận approval.

Ghi `basic_authorization={reference,evidence}` từ yêu cầu thật; `basic_brief` là chuỗi mô tả scope/tiêu chí ngắn, không phải tài liệu thiết kế. Có thể giữ phiên bản/hash của state snapshot đầu vào và nguồn ý tưởng/convention trong input_baselines; live state không hash vào chính nó. `baseline_valid=true` chỉ khi ý tưởng/scope được cho phép, code hiện tại và quy định/đầu vào liên quan đã được đối chiếu, không có mâu thuẫn cần quyết định. Không dựng manifest/approval Requirement/Spec/Design hoặc ghi chúng not_created như một yêu cầu phải hoàn thiện sau.

Truy vết basic: ý tưởng/tiêu chí → file/symbol → kiểm chứng; các cột tài liệu không áp dụng ghi not_applicable với lý do basic. Chỉ giữ state/log và snapshot/manifest code/report tối thiểu để tiếp tục/sửa lại; không buộc issues.md/changes.md/traceability.csv riêng nếu chưa có và cùng nội dung đã nằm trong state/report. Snapshot vẫn bất biến, sửa code thì bản mới, không ghi đè lịch sử.

`test_strategy` trong report JSON:

- `decision="selected"`, `reason` giải thích lựa chọn và `check_ids` là danh sách ID kiểm tra/test được chọn, không rỗng. Những check đó phải có trong checks, required=true và evidence thực; chưa đạt thì chưa hoàn tất.
- `decision="no_tests"`, `reason` nêu vì sao không cần bộ test tự động cho scope này, `check_ids=[]`. Vẫn có ít nhất một check bắt buộc phù hợp (ví dụ review diff + kiểm tra thủ công có evidence); không dùng quyết định này bỏ kiểm tra repo bắt buộc hoặc sửa lỗi hành vi đáng kể mà không đánh giá rủi ro.

Report giữ schema cũ, bổ sung workflow_mode, basic_authorization, basic_brief và test_strategy. Mẫu: [basic-report-template.json](../assets/basic-report-template.json). Exporter dùng đúng lệnh hiện có, hiển thị mode/brief/test strategy và các stage không áp dụng; helper chỉ đề xuất, không tự xác thực nguồn hoặc ghi state/approval. BASIC COMPLETE nghĩa đủ điều kiện đề nghị hoàn tất scope coding, không phải UAT hay go-live.

`execution_mode` độc lập với workflow_mode: pipeline basic không có stage sau Coding; single_stage cũng không gọi bước khác. manual vẫn chờ duyệt kết quả coding; stop_on_issue được policy_auto khi đủ điều kiện và có ủy quyền. Ghi event cùng workflow_mode=basic và phạm vi, cập nhật project_status=completed chỉ khi các điều kiện của scope basic/Excel đều đạt, không còn reporting hold. Với dự án full đã có các nghĩa vụ khác chưa hoàn tất, chỉ đánh dấu basic task hoàn thành; không dùng completed của basic task để ghi đè trạng thái hoàn thành full.

Đổi basic ↔ full phải có yêu cầu rõ, ghi event mode_changed và ảnh hưởng, không áp approval của mode này cho mode khác. Không trộn report history hai mode trong cùng workbook; giữ workbook lịch sử, tạo report tổng hợp theo mode với liên kết về báo cáo cũ. Chuyển sang full: kiểm kê code đã có và thực hiện baseline/cổng còn thiếu, không đánh dấu thiết kế/test cũ là đã duyệt vì code đã chạy.

## Cách gọi

“Đọc software-lifecycle/SKILL.md. Chạy chế độ cơ bản từ ý tưởng sau: […]. Làm rõ vừa đủ rồi coding ngay trong project này, không tạo tài liệu Architecture/Detail Design. Test do AI tự quyết định, báo lý do và kết quả thực, xuất Excel; có vấn đề cần tôi quyết định thì dừng.”

Hoặc “Đọc software-coding/SKILL.md. Dùng workflow_mode=basic để triển khai ý tưởng […]; không chạy các bước thiết kế/tài liệu riêng.” Nạp cùng context trên host khác; không có file/shell thì phần thực thi bị chặn như trước. Việc sửa bộ skill này không tự bắt đầu dự án từ ý tưởng minh họa.


---

## SOURCE: software-lifecycle/references/engineering-coding-standards.md

# Software Engineering Coding Standards

Khi workflow_mode=basic đã được người dùng chọn, [basic-workflow.md](basic-workflow.md) ưu tiên yêu cầu tài liệu/cổng full: không tạo bộ Architecture/Detail Design, ma trận tài liệu thiết kế hoặc stage test riêng. Vẫn áp dụng chất lượng code, scope/security/convention/compatibility; AI tự chọn test/kiểm tra theo rủi ro và quy định repo, ghi lý do/evidence ngắn trong report/Excel. Không ép đủ Unit/IT/E2E cho mọi thay đổi hoặc coi không chạy test là đã PASS.

Áp dụng cùng một hợp đồng cho Codex CLI/IDE và Claude Code khi phân tích hiện trạng, thiết kế Architecture/Detail Design, coding và review các bước này. Đọc trước khi quyết định cấu trúc hoặc sửa mã. Kế thừa Requirement → Specification → Architecture → Detail Design đã duyệt theo từng stage; tiêu chuẩn này không tự thay baseline hoặc mở rộng quyền/phạm vi.

## Nguyên tắc bắt buộc

1. Đọc quy định repo áp dụng, kiến trúc, coding convention, config lint/type/static analysis, API/schema, test và module tương tự trước khi đề xuất hoặc triển khai. Ghi đường dẫn bằng chứng; ưu tiên tái sử dụng cấu trúc và convention hiện tại.
2. Không tự ý đổi cấu trúc hệ thống, stack, public contract hoặc dependency boundary. Nếu cần đổi: ghi lý do, phương án, tác động đến chức năng hiện có, caller/API/schema/dữ liệu/config/dependency/test và kế hoạch chuyển đổi/rollback phù hợp; quay về đúng stage bị ảnh hưởng theo quy tắc baseline/phê duyệt. Không sửa ngược thiết kế để hợp thức hóa code.
3. Giữ thay đổi trong yêu cầu; không refactor/format/nâng dependency hoặc sửa thành phần không liên quan. Giữ thay đổi cục bộ của người dùng. Nếu convention cũ xung đột yêu cầu bảo mật/chất lượng bắt buộc, report xung đột và đề xuất thay đổi tập trung, không sao chép lỗi chỉ để giống mã cũ.
4. Không tạo abstraction, tầng trung gian hoặc Design Pattern không cần thiết. Không thêm code trùng lặp cho cùng quy tắc/hành vi: tìm và dùng lại implementation hiện có; nếu cần gom logic, giới hạn ở phần liên quan và kiểm tra tác động. Không gộp các đoạn trông giống nhau nhưng mang quy tắc nghiệp vụ khác chỉ để DRY.
5. Mọi thay đổi phải giữ tương thích với chức năng hiện có trong phạm vi ảnh hưởng. Chứng minh qua so sánh contract, dữ liệu và regression phù hợp; không cam kết “không ảnh hưởng” chỉ vì diff nhỏ. Thay đổi breaking có chủ đích phải được xác định trong baseline được duyệt và có phương án tương thích/chuyển đổi rõ.
6. Sau khi lập trình, bắt buộc kiểm tra và chạy test phù hợp trên revision cuối; sửa tiếp thì chạy lại phần bị ảnh hưởng. Thiếu quyền/công cụ/môi trường hoặc test chưa chạy là BLOCKED/NOT_RUN, không phải PASS. Không tự bỏ test hoặc tắt check để tiếp tục.
7. Báo rõ tệp thêm/sửa/xóa, lý do từng thay đổi, REQ/SPEC/ARCH/DD nguồn, kết quả kiểm chứng và rủi ro còn tồn. Kết quả phải liên kết evidence thực; không bảo đảm tuyệt đối rằng việc dùng skill làm sản phẩm tự đạt chuẩn.

## Mười nhóm tiêu chuẩn

| ID | Nhóm | Quy tắc thực hiện và bằng chứng cần có |
| --- | --- | --- |
| SE-01 | Architecture | Xác định MVC, Layered Architecture, Modular Design và Separation of Concerns đang/được dùng ở đâu. Với MVC, phân biệt vai trò model/view/controller; với phân lớp, ghi trách nhiệm và chiều phụ thuộc; với module, ghi interface, ownership và giới hạn truy cập. Không ép hệ thống CLI/library/event-driven dùng MVC hoặc đồng thời thêm mọi kiểu kiến trúc. Giữ convention đã duyệt; phần không phù hợp phải có lý do theo đặc tính hệ thống. Bằng chứng: sơ đồ, module/path và quyết định kiến trúc. |
| SE-02 | SOLID, DRY, KISS, YAGNI | Trách nhiệm rõ (SRP); mở rộng theo nhu cầu có thật, không sửa lan truyền thiếu kiểm soát (OCP); implementation giữ đúng contract của abstraction (LSP); interface vừa đủ cho consumer (ISP); logic mức cao phụ thuộc contract phù hợp (DIP). Dùng SOLID theo ngôn ngữ/framework, không bắt code thủ tục/hàm thuần sinh class/interface. Tái sử dụng logic, giải pháp đơn giản, không làm tính năng/abstraction dự phòng chưa được yêu cầu. Bằng chứng: trách nhiệm, contract, call path và lý do tách/gộp. |
| SE-03 | Design Patterns | Chỉ chọn pattern giải quyết vấn đề nghiệp vụ/kỹ thuật cụ thể trong scope. Ghi vấn đề, giải pháp đơn giản hơn đã cân nhắc, pattern hoặc quyết định không dùng, lợi ích, chi phí và ảnh hưởng. Không thêm Factory/Repository/Strategy/Observer hoặc pattern khác chỉ vì checklist có tên; không mặc định phải tạo ADR cho lựa chọn nhỏ. |
| SE-04 | Clean Code | Tên biến/hàm/module diễn đạt ý nghĩa nghiệp vụ, theo ngôn ngữ và convention; hàm có trách nhiệm rõ, luồng dễ đọc, xử lý lỗi tường minh. Hạn chế hàm quá dài, nesting và logic phức tạp bằng phân rã có ý nghĩa; dùng ngưỡng lint/complexity của dự án khi có, không bịa giới hạn số dòng chung. Comment giải thích lý do/ràng buộc, không lặp lại code; không để dead code, stub hoặc TODO đóng vai chức năng đã xong. |
| SE-05 | Dependency Management / DI | Dùng Dependency Injection tại boundary có dependency để caller/composition root/framework cung cấp implementation/config qua constructor, tham số hoặc cơ chế DI hiện hữu. Hạn chế coupling, dependency cycle và khởi tạo hạ tầng ẩn trong business logic; tách I/O để kiểm thử được. Không thêm DI container/framework cho hàm thuần hoặc dependency đơn giản không cần; ghi cách wiring/lifecycle và lý do phần không áp dụng. Dependency package mới phải cần thiết, tương thích, giới hạn phạm vi; giữ lockfile theo công cụ dự án. |
| SE-06 | Security | Validate kiểu/định dạng/giới hạn dữ liệu tại trust boundary phía server hoặc boundary thực thi; client validation không thay validation đó. Kiểm quyền hành động và tài nguyên theo user/tenant đúng scope, không chỉ ẩn UI. Xử lý lỗi an toàn, không lộ stack/secrets/PII; secret đi qua cơ chế cấu hình được phép. Với DB/input không tin cậy, dùng parameterization/escaping hoặc encoding đúng ngữ cảnh theo framework. Xác định trường hợp từ chối/unauthorized/invalid input và test thích hợp; không log dữ liệu nhạy cảm. |
| SE-07 | Performance | Xem xét CPU, RAM, database/I/O và thời gian phản hồi theo workload/NFR đã duyệt. Tránh công việc lặp thừa, truy vấn N+1, đọc toàn bộ tập dữ liệu không giới hạn hoặc giữ tài nguyên không cần thiết trong phần thay đổi. Thiết kế query/index/pagination/batch/cache chỉ khi có căn cứ và đúng semantics. Đặt cách đo và ngưỡng từ yêu cầu; ghi giả định nếu chưa có số liệu. Đo trước/sau khi tối ưu hoặc khi phạm vi yêu cầu; không khẳng định tối ưu chỉ từ đọc mã, không thêm cache/concurrency làm đổi tính đúng đắn vì suy đoán. |
| SE-08 | Testing | Xác định Unit Test cho logic/biên/lỗi, Integration Test cho boundary/module/API/DB và E2E Test cho luồng người dùng/hệ thống quan trọng phù hợp thay đổi. Dùng suite/framework sẵn có, liên kết AC và regression; test hành vi quan sát được, không mock chính logic cần chứng minh. Sau coding chạy kiểm tra/test phù hợp và ghi command/revision/environment/exit code/log. E2E không nhất thiết UI: CLI/API có thể phù hợp hệ thống. Test không áp dụng phải có lý do phạm vi thật; thiếu môi trường không phải không áp dụng. |
| SE-09 | Code Quality | Chạy Lint và Static Analysis phù hợp toolchain/repo (type check, analyzer và công cụ security/code analysis nếu scope yêu cầu). Ghi riêng mỗi check; build không thay lint/analyzer/test. Xử lý cảnh báo quan trọng liên quan thay đổi, phân biệt cảnh báo mới với tồn tại trước bằng evidence. Không tắt rule, thêm suppression, hạ severity hoặc loại tệp để che lỗi; suppression thực sự cần thiết phải có căn cứ theo quy định repo và hiển thị rủi ro. Thiếu công cụ bắt buộc thì BLOCKED; không tự thêm một toolchain khác để đủ checklist. |
| SE-10 | Documentation | Cập nhật kiến trúc/sơ đồ, API/interface/schema, module responsibilities, hướng dẫn build/chạy/config và quyết định kỹ thuật khi thay đổi tác động tới chúng. ADR cho quyết định quan trọng; dùng hình thức ghi quyết định hiện có nếu tương đương. Tài liệu phải khớp code/contract/baseline cuối, chỉ rõ assumption/giới hạn và liên kết REQ/SPEC/ARCH/DD, test/evidence. Không tạo tài liệu hình thức không liên quan hoặc chứa secret. |

## Đầu ra theo giai đoạn

**Architecture:** khảo sát cấu trúc/convention hiện tại và chỉ ra phần kế thừa; thể hiện trách nhiệm, tầng/module, trust boundary và chiều phụ thuộc trên tài liệu/sơ đồ. Đánh giá pattern, SOLID/DI ở mức kiến trúc; xác định security/performance drivers, chiến lược Unit/Integration/E2E, static analysis dự kiến và quyết định cần ghi. Ghi tác động/compatibility của thay đổi cấu trúc; không viết mã nghiệp vụ hoặc tuyên bố tests đã chạy chỉ vì có chiến lược kiểm thử.

**Detail Design:** kế thừa các quyết định đã duyệt, chi tiết contract, module/function/class phù hợp, dependency injection/wiring, validation/quyền/lỗi, query/transaction/resource bounds. Định nghĩa test cases/intent cho biên, lỗi, tương thích và luồng E2E phù hợp; xác định vị trí test/lint/analyzer sẵn có và điều kiện thực thi. Khi thiết kế cần thay kiến trúc, report và quay về Architecture, không tự đổi ngầm.

**Coding:** triển khai đúng thiết kế/convention, hạn chế diff, dùng lại logic và nối đầy đủ DI/contract. Kiểm tra tương thích API/data/caller và chạy lint, static analysis, test phù hợp trên bản cuối; cập nhật tài liệu và báo cáo tệp/lý do/kết quả/rủi ro. Chạy Unit/Integration/E2E trong Coding để kiểm chứng phần thay đổi không tự duyệt các stage Unit Test, Integration Test, System Test. E2E chính thức được truy vết ở System Test theo hợp đồng hiện có, không sinh stage mới hoặc bỏ cổng kiểm thử.

Với review-only: chỉ đánh giá code/tài liệu trong scope, ghi nhận bằng chứng hoặc thiếu bằng chứng; không tự sửa hoặc chạy lệnh ngoài quyền đã cho. Không tuyên bố đã đáp ứng kiểm thử từ review tĩnh. Với plan-only: xác định kế hoạch/tiêu chí, không gán PASS cho test thực thi tương lai.

## Checklist và cổng chuyển bước

Dùng [mẫu rà soát tiêu chuẩn](../assets/engineering-standards-review-template.md) trong deliverable hoặc report hiện có, không cần tạo hệ báo cáo song song. Mỗi SE-01…SE-10 có kết luận theo **đúng giai đoạn** và evidence cụ thể; tách thành check con nếu một nhóm có nhiều kiểm chứng bắt buộc. Architecture/Detail Design PASS chỉ nghĩa nội dung thiết kế đã được rà soát đủ; không phải code/test runtime PASS.

Đưa checks vào JSON/Excel theo [progression-and-excel.md](progression-and-excel.md), ví dụ id=`SE-08-IT`, name mô tả việc kiểm tra thực, required theo scope, status và evidence/reason thật. Không gom nhiều check chưa đạt dưới một SE-08 PASS. Giữ đủ nội dung rà soát trong Markdown/HTML hiện có và dẫn đường dẫn từ Excel. Baseline/manifest phải nhận diện reference tiêu chuẩn này trong skill_sources nếu đã dùng.

Chỉ `NOT_APPLICABLE` khi thật sự ngoài phạm vi/không có đối tượng kiểm tra, có reason cụ thể, required=false theo hợp đồng của stage. Không dùng NOT_APPLICABLE cho test hoặc công cụ cần thiết nhưng chưa chạy/chưa có môi trường; phải NOT_RUN/BLOCKED. Không bắt mỗi stage chạy cùng bộ công cụ: thiết kế review kế hoạch/contract, Coding kiểm chứng code thực.

Mọi issue chưa xử lý/cảnh báo cần xử lý, kiểm tra bắt buộc chưa đạt hoặc thiếu evidence đều được report theo scope; với stop_on_issue, dừng bước hiện tại và xuất Excel kể cả Minor/Observation. Không tự chấp nhận rủi ro, không lược issue để đi tiếp. Báo ngay phần cần người dùng quyết định và điều kiện tiếp tục; ngoại lệ giữ nguyên kết quả kiểm tra thực và dùng quy tắc phê duyệt hiện có.


---

## SOURCE: software-lifecycle/assets/engineering-standards-review-template.md

# Rà soát Software Engineering Coding Standards

> Mẫu chưa điền. Áp dụng cho Architecture / Detail Design / Coding / review tương ứng trên Codex hoặc Claude Code. Kết luận theo giai đoạn thực; không dùng kế hoạch hoặc review thiết kế thay test đã chạy.

## Phạm vi và kế thừa

project_id nếu có; stage/mode/version; baseline và code revision/hash thực; Requirement/Spec/Architecture/DD nguồn phù hợp stage; quy định/convention/config hiện có đã đọc (đường dẫn); phần giữ nguyên; thay đổi cục bộ có trước; phạm vi chưa truy cập được.

## Ma trận tiêu chuẩn

| Check ID | Nhóm | Phạm vi / áp dụng thế nào | Bắt buộc? | PASS/FAIL/BLOCKED/NOT_RUN/NOT_APPLICABLE | Evidence file/symbol/decision/log thực | Lý do / Issue ID / rủi ro |
| --- | --- | --- | --- | --- | --- | --- |
| SE-01 | MVC / Layered / Modular / SoC | | | | | |
| SE-02 | SOLID / DRY / KISS / YAGNI | | | | | |
| SE-03 | Design Patterns phù hợp | | | | | |
| SE-04 | Clean Code | | | | | |
| SE-05 | DI / dependency / coupling | | | | | |
| SE-06 | Validation / quyền / lỗi / dữ liệu nhạy cảm | | | | | |
| SE-07 | CPU / RAM / DB / response time | | | | | |
| SE-08 | Unit / Integration / E2E / regression | | | | | |
| SE-09 | Lint / Static Analysis / warnings | | | | | |
| SE-10 | Architecture / API / module / decisions docs | | | | | |

Tách nhóm thành check con khi cần (SE-08-UT, SE-08-IT, SE-08-E2E, SE-09-LINT, SE-09-STATIC…) để giữ kết quả riêng. Chỉ ghi NOT_APPLICABLE khi có lý do thật và không bắt buộc; thiếu môi trường là BLOCKED/NOT_RUN. Ghi tên công cụ/lệnh tìm được thật, không điền lệnh mẫu thành evidence.

## Pattern / abstraction / thay đổi cấu trúc

| Vấn đề và REQ/SPEC/ARCH/DD nguồn | Hiện trạng và phương án đơn giản | Pattern/DI/abstraction dùng lại hoặc chọn | Vì sao cần / không cần | Contract/caller/data/config/test bị ảnh hưởng | Compatibility / migration / rollback khi cần | Quyết định / baseline |
| --- | --- | --- | --- | --- | --- | --- |

## Tệp đã thay đổi và lý do

| File/path/symbol | Thêm/sửa/xóa | Lý do / yêu cầu nguồn | Ảnh hưởng chức năng hiện có | Kiểm chứng / tài liệu liên quan |
| --- | --- | --- | --- | --- |

## Kiểm chứng và rủi ro còn tồn

| Check/test ID / AC | Unit/Integration/E2E/Lint/Static/contract/performance/design-review | Revision / môi trường / thư mục | Lệnh hoặc thao tác review thực | Thời điểm / exit code khi có | Trạng thái thực | Log/evidence | Giới hạn / Issue ID |
| --- | --- | --- | --- | --- | --- | --- | --- |

Phân biệt kế hoạch kiểm chứng với thực thi. Nêu warnings mới/cũ, kết quả regression/tương thích trong phạm vi, phần chưa chạy, rủi ro còn tồn, câu hỏi cần xác nhận và điều kiện tiếp tục. Có hoặc không có issue đều liên kết workbook Excel đã kiểm tra; giữ cổng dừng/chuyển bước theo policy, không tự thông qua stage kiểm thử sau chỉ nhờ report này.


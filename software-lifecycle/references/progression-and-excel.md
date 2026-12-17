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

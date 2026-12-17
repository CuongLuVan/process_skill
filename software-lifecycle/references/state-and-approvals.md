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

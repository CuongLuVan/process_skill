# Bằng chứng, defect và lịch sử test run

## Chính sách chuyển bước bổ sung

Đọc [progression-and-excel.md](progression-and-excel.md) trước khi thực hiện. Quy tắc này ưu tiên hơn các câu chờ duyệt mặc định trong tài liệu này: dự án mới dùng `stop_on_issue`; dự án cũ giữ policy đã ghi (thiếu thì manual). Chỉ technical stage sạch, đủ evidence và XLSX đã kiểm tra mới được thông qua bằng `approval_basis=policy_auto` theo ủy quyền thật. Mọi issue/câu hỏi còn mở đều dừng; UAT/Handover luôn cần xác nhận thật. Mỗi stage/run, sạch hay lỗi, đều xuất XLSX. Chế độ single_stage/plan_only/run_only/review_only không tự đi bước sau. Những hướng dẫn chờ duyệt bên dưới vẫn áp dụng manual và các cổng human.

## Định danh và truy vết

Ghi project_id hiện có, stage, suite version/hash, code/build candidate (commit + working tree hoặc image/artifact digest), input baseline/approval và môi trường/config/dependency version. Commit riêng không chứng minh code chưa commit giống bản đã duyệt. Report phải trỏ đúng tập test được thực thi và scope được chọn, không dùng kết quả một file test để kết luận toàn suite.

Mỗi case gồm ID, REQ/NFR/SPEC/AC/ARCH/DD, mục đích, ưu tiên, preconditions, dữ liệu, bước/entrypoint, expected result, ranh giới thật/mô phỏng và evidence cần thu. Kết quả run thêm actual, thời điểm thực, runner ID, trạng thái, defect ID và log. Không điền actual dự kiến từ expected; case chưa chạy giữ actual/evidence chưa có.

## Trạng thái và số liệu

| Trạng thái chuẩn | Khi sử dụng |
| --- | --- |
| PASS | Đã thực thi phần kiểm chứng cần thiết trên candidate/môi trường xác định, actual khớp expected |
| FAIL | Đã thực thi và kiểm chứng không đạt expected hoặc điều kiện bắt buộc của test thất bại |
| BLOCKED | Có điều kiện cụ thể ngăn thực thi/kết luận, ví dụ setup service không sẵn sàng, thiếu credential đúng môi trường |
| NOT_RUN | Chưa thực thi trong phạm vi dự kiến, không có kết quả để kết luận |

Giữ nguyên trạng thái thô của runner (skip/deselected/xfail/xpass/retried/flaky/error) cùng lý do và quy tắc ánh xạ. Không cộng skip/xfail vào PASS; skip do thiếu môi trường có thể BLOCKED, case được chọn nhưng chưa chạy là NOT_RUN. Deselected nằm ngoài phạm vi run thì báo riêng, không âm thầm loại khỏi kế hoạch tổng. XPASS cần xem lại expected-failure và bằng chứng trước kết luận, không tự đóng lỗi. Mất log/exit code hoặc report không đáng tin thì ghi chưa xác minh, không suy đoán PASS.

Runner exit 0 không đủ nếu không collect/execute case dự kiến. Đối chiếu danh sách, số test thực, assertions và phạm vi. Setup/runtime/teardown error cần phân loại và ghi tác động, không che dưới một tóm tắt xanh. Flaky test hoặc chỉ thành công sau retry phải giữ các lần thất bại và điều kiện retry; không chỉ lấy lần cuối để tuyên bố đã hết lỗi.

Thống kê theo case ID duy nhất trong scope, số lần thử ghi riêng. Tổng PASS+FAIL+BLOCKED+NOT_RUN phải khớp số case trong scope; phần ngoài phạm vi/không áp dụng nêu riêng. Nếu chưa có đủ dữ liệu runner thì ghi chưa tổng hợp được thay vì bịa con số. Pass rate nếu dùng phải nói rõ mẫu số và phần chưa chạy; không gọi 100% khi mẫu số chỉ bỏ hết case đang lỗi/chặn.

Code coverage chỉ báo khi có phép đo thực, công cụ/scope và report gắn đúng candidate. Không lấy coverage cao để chứng minh đầy đủ yêu cầu hoặc toàn hệ thống đúng. Không tự đặt ngưỡng chất lượng, hiệu năng hay lỗi chấp nhận được nếu dự án chưa thống nhất.

## Run history và version

Đầu ra stage mới/sửa: `<lifecycle-root>/<stage>/vN/` gồm plan/case/report, manifest, đường dẫn test và evidence cần duyệt. Run-only: `<stage>/runs/<run-id>/report.md` cùng manifest/evidence của run, không ghi đè lần trước. Chọn run-id duy nhất theo thời điểm thực và hậu tố nếu cần. Test code ở repo; không nhân bản toàn bộ codebase.

Snapshot phải tách code sản phẩm, test/fixture/config thực dùng và môi trường. Với chỉ chạy lại cùng baseline/suite, giữ suite version và lưu run mới. Nếu code/test/môi trường hoặc kết luận chất lượng thay đổi, đánh giá tác động; tạo bản report/giai đoạn mới khi cần duyệt lại, không tự tái duyệt. Kết quả cũ vẫn có giá trị lịch sử cho candidate cũ, không tự áp cho candidate mới.

Trong review/report-only chưa có hồ sơ lifecycle, dùng thư mục review hiện có; nếu cần lưu mà chưa có thì `docs/test-reviews/<stage>/<review-id>/report.md` trong repo hiện tại, không tạo state/project_id giả. Nếu chỉ được hỏi trong chat thì trả ở chat. Không thấy vấn đề chỉ nghĩa trong phạm vi review, không phải test PASS hoặc approval.

## Defect và kiểm tra lại

Defect ID ổn định theo stage hoặc quy ước dự án; ghi case/run, refs, môi trường/candidate, preconditions/data, bước tái hiện, expected/actual, bằng chứng, severity, priority nếu có, blocks_next và lý do, giả thuyết/nguồn nguyên nhân, hướng xử lý. Giữ Critical/Major/Minor/Observation dựa trên tác động thật; severity không tự xác định priority hay cờ chặn.

Trạng thái issue: open, needs_clarification, resolved, accepted_exception, not_reproduced. Chỉ resolved sau evidence kiểm tra đúng bản sửa, giữ ID khi tái xuất hiện. Chưa kiểm tra được vì thiếu quyền/môi trường thì ghi chưa xác minh, không đóng. Ngoại lệ phải có người dùng xác nhận phạm vi/rủi ro, không coi là đã fix hoặc đổi test FAIL thành PASS. Không bịa người phụ trách hoặc gửi ticket/thông báo bên ngoài khi chưa được giao.

Kết luận tách: trạng thái test run, mức đáp ứng yêu cầu trong scope và điều kiện đề nghị duyệt giai đoạn. Báo cáo đạt kỹ thuật không tự thay phê duyệt của người dùng và không phải chứng nhận bảo mật, hiệu năng hoặc UAT.

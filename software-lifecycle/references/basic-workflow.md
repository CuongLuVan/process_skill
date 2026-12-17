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

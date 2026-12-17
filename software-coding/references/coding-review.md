# Review và báo cáo vấn đề Coding

Đối chiếu workflow_mode: [basic](../../software-lifecycle/references/basic-workflow.md) review theo ý tưởng/scope/tiêu chí đã được yêu cầu, code hiện tại, convention và chiến lược kiểm tra do AI chọn; không tạo issue chỉ vì thiếu bộ tài liệu/baseline full hoặc không có đủ ba loại test khi không cần. Issue thiếu kiểm chứng cần thiết/lỗi thật vẫn giữ nguyên và report trong Excel. Review-only vẫn không sửa/chuyển bước.

## Chế độ chỉ review

Đọc code/diff/config liên quan trong repo hiện tại và baseline khách hàng thực có. Dùng [mẫu report](../assets/coding-issues-report-template.md). Chưa có code/baseline thì báo thiếu đầu vào, không tạo dự án minh họa hoặc coi chính skill/mẫu báo cáo là sản phẩm cần code review.

Review-only không sửa code, config, lockfile, tài liệu nguồn, state hoặc approvals. Chạy build/test có thể tạo artifact hoặc thay môi trường; chỉ chạy phần được yêu cầu/cho phép, nêu công cụ và tác động cần thiết. Nếu chỉ đọc mã, kết luận là review tĩnh, chưa phải test PASS. Có thể review chẩn đoán code chưa đủ baseline, nhưng không xác nhận nó đúng với thiết kế đã duyệt hoặc cho phép chuyển bước.

## Kiểm tra nội dung

Đọc [Software Engineering Coding Standards](../../software-lifecycle/references/engineering-coding-standards.md) và dùng [ma trận SE-01…SE-10](../../software-lifecycle/assets/engineering-standards-review-template.md) trong report. Kiểm kế thừa kiến trúc/convention, MVC/phân lớp/module/SoC khi phù hợp, SOLID/DRY/KISS/YAGNI, Clean Code, DI/pattern có lý do, security, performance, Unit/Integration/E2E, Lint/Static Analysis/warnings và documentation. Không kết luận vi phạm chỉ vì thiếu MVC/DI container/pattern khi không phù hợp hệ thống; phải có ảnh hưởng hoặc convention/yêu cầu cụ thể. Thiếu bằng chứng kiểm tra quan trọng là thiếu bằng chứng, không phải đã đạt.

| Nhóm | Điều cần đối chiếu |
| --- | --- |
| Kế thừa | Requirement/Spec/Architecture/DD còn hiệu lực và tham chiếu cùng chuỗi đầu vào? |
| Phạm vi/truy vết | Hạng mục/code có nguồn DD/SPEC/REQ/AC? Có hành vi ngoài phạm vi hoặc yêu cầu bị bỏ sót? |
| Hành vi | Happy path/biên/lỗi theo thiết kế? Có stub/hardcode/mock đang giả chức năng production? |
| Hợp đồng | API/interface/error/auth/versioning và hành vi tương thích có khớp thiết kế? |
| Dữ liệu | Validation, ràng buộc, migration, transaction/concurrency theo thiết kế và có kiểm chứng phù hợp? |
| UI | Nếu thuộc phạm vi: thao tác/trạng thái/validation/quyền, responsive và accessibility đã quy định? |
| Chất lượng code | Phụ thuộc, độ phức tạp, tính nhất quán và khả năng bảo trì phù hợp repo; tránh overengineering? |
| Kiểm chứng | Lệnh thật, revision đúng, kết quả có log/exit code; tests có kiểm hành vi đáng tin thay vì assertion hình thức? |
| Vận hành/an toàn | Config không lộ secrets, log phù hợp, dependency đúng phạm vi, không tự publish/deploy hoặc dùng dữ liệu thật trái quyền? |
| Bàn giao | Report, file/diff/manifest và tài liệu build/chạy đồng nhất, phần chưa làm nêu rõ? |

Áp dụng nhóm phù hợp; không tạo lỗi chỉ vì thiếu một pattern/framework không được yêu cầu. Vấn đề style cá nhân không phải điểm chặn nếu không vi phạm convention/ràng buộc dự án. Không tự biến review thành audit toàn hệ thống.

## Phát hiện có bằng chứng

Issue ID ổn định `CODE-ISSUE-001` hoặc mã dự án đang dùng. Mỗi mục có baseline/revision, REQ/SPEC/AC/ARCH/DD liên quan, đường dẫn/vị trí, bằng chứng, ảnh hưởng, đề xuất, severity, trạng thái và `blocks_unit_test_gate` kèm lý do. Cờ chặn nghĩa là chưa đủ điều kiện duyệt Coding để chuyển cổng Unit Test; không ngăn chạy test chẩn đoán/hồi quy cần cho việc sửa code.

Severity Critical/Major/Minor/Observation dựa trên tác động có chứng cứ; phân biệt lỗi tái hiện với nghi vấn từ đọc mã. Chưa chứng minh nguyên nhân thì ghi giả thuyết/cách xác minh, không viết như sự thật. Không tiết lộ secrets trong trích dẫn log hoặc diff.

Trạng thái open, needs_clarification, resolved, accepted_exception, not_reproduced. Giữ ID qua các lần review, ghi tái xuất hiện nếu lỗi trở lại. Chỉ resolved khi kiểm tra được bản sửa và bằng chứng phù hợp; thiếu nguồn/quyền/môi trường thì chưa xác minh, không tự đóng. Ngoại lệ cần xác nhận thực về phạm vi/rủi ro, không đồng nghĩa đã sửa hoặc tự duyệt Coding.

## Lưu và kết luận

Nếu người dùng chỉ cần chat thì trả báo cáo trong chat. Nếu cần lưu, dùng vị trí review hiện có; mặc định `<lifecycle-root>/coding/reviews/<review-id>/report.md`. Chưa có hồ sơ lifecycle thì `docs/coding-reviews/<review-id>/report.md` trong repo hiện tại, không tạo project_id/state mới chỉ để review. Giữ báo cáo cũ và dùng review-id duy nhất; không sửa snapshot đã duyệt.

Nếu review đi kèm lần triển khai/sửa Coding, lưu report cùng phiên bản trình duyệt và manifest. Chạy lại sau sửa phải đối chiếu revision mới, cùng Issue ID và evidence mới, không lấy review của bản trước để kết luận bản mới đúng.

Tổng hợp số vấn đề từ danh sách thực, giới hạn và điểm chặn. Không phát hiện vấn đề chỉ có nghĩa trong phạm vi đã đọc, không chứng minh toàn sản phẩm an toàn/đúng hoặc đã qua Unit Test. Chỉ sửa nếu người dùng đã giao thêm sửa; áp dụng phiên bản/baseline/tác động trong coding-workflow trước khi tiếp tục luồng.

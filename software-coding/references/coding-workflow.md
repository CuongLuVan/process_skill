# Triển khai Coding từ chuỗi baseline đã duyệt

Nếu workflow_mode=basic được người dùng chọn, đọc [basic-workflow.md](../../software-lifecycle/references/basic-workflow.md) trước: ưu tiên hợp đồng ý tưởng → coding, không bắt tạo/duyệt Requirement/Spec/Architecture/Detail Design hoặc bộ report thiết kế. AI tự chọn kiểm chứng/test, report gọn cùng Excel và kết thúc tại Coding. Chuỗi bốn baseline và cổng kế tiếp bên dưới áp dụng full.

Áp dụng [Software Engineering Coding Standards](../../software-lifecycle/references/engineering-coding-standards.md) từ khảo sát repo đến triển khai/review/báo cáo. Dùng ma trận SE-01…SE-10 trong mẫu report; bắt buộc kiểm chứng và chạy test phù hợp sau coding, Lint/Static Analysis theo toolchain, báo tệp/lý do/kết quả/rủi ro và giữ tương thích. [Policy chuyển bước/Excel](../../software-lifecycle/references/progression-and-excel.md) có ưu tiên đối với các câu chờ duyệt mặc định bên dưới: issue hoặc check chưa đạt thì dừng, không tự vượt cổng bằng report thiếu evidence.

## 1. Kiểm tra kế thừa trước khi sửa mã

Đọc state, approvals.jsonl, manifest và đầu ra Requirement → Specification → Architecture → Detail Design của project_id hiện có. Dùng cơ chế trong software-lifecycle, không tạo state hay hệ phê duyệt song song.

Mỗi baseline ghi stage, version, manifest_path, SHA-256 thực, approval_id và kết quả đối chiếu. Kiểm tra checksum artifact và manifest vẫn khớp snapshot, approval event có bằng chứng nguồn đáng tin và chưa bị invalidated. Đối chiếu input_baselines/truy vết xuyên chuỗi: ví dụ Spec v1 dựa Requirement v1 không tự trở thành phù hợp với Requirement v2 chỉ vì cả hai từng được duyệt. Dùng đúng tổ hợp đã duyệt cho phạm vi, không chọn “bản mới nhất” của từng file một cách độc lập.

Nếu tài liệu ngoài repo tuyên bố đã duyệt mà không có bằng chứng đủ kiểm chứng, nêu thiếu và yêu cầu xác nhận baseline; không bịa người/thời điểm duyệt. Nếu các artifact đã thay đổi, dừng triển khai mới, báo bước cần xử lý, không tự cập nhật hash để giữ nhãn approved.

Chỉ có HTML report/sơ đồ hoặc bản mockup đã chỉnh trong viewer chưa đủ để thay baseline thiết kế. Phải có nội dung contract/schema/module liên quan và phiên bản đã được người dùng duyệt trong hồ sơ. Không tự sửa ngược tài liệu để phù hợp mã muốn viết.

## 2. Chuẩn bị công việc trong repo hiện tại

Đọc AGENTS.md/CLAUDE.md/quy định áp dụng nếu có, config/package/lockfile, code và test liên quan. Ghi repo revision khi có Git và thay đổi cục bộ có trước; không đưa remote URL có token vào báo cáo. Với repo không Git, dùng danh mục tệp, hash và diff/backup có kiểm soát trong phạm vi, không tự khởi tạo Git chỉ để có commit.

Tạo bảng hạng mục có mã ổn định, REQ/NFR/SPEC/AC/ARCH/DD nguồn, phần cần triển khai, file/module dự kiến, phụ thuộc và cách kiểm chứng. Ưu tiên lát chức năng có thể xem xét và kiểm tra được; không buộc số dòng/số hạng mục/số commit cố định. Có kế hoạch triển khai phù hợp từ thiết kế thì dùng lại, không viết bản cạnh tranh hoặc nhập tasks.md của tool khác như yêu cầu bắt buộc.

Hạng mục có thể dùng planned, in_progress, implemented, verified, blocked để theo dõi công việc; đây không phải trạng thái phê duyệt giai đoạn. verified nghĩa là có kiểm tra thực phù hợp cho phần được mô tả, không chứng minh toàn sản phẩm đã nghiệm thu. Trạng thái hạng mục/checklist phải khớp code và bằng chứng thực, không dựa vào lời báo hoàn tất của AI.

## 3. Thực hiện thay đổi

Làm trong stack và ranh giới đã duyệt, tránh refactor/format lớn không liên quan. Giữ convention, interface, validation và semantics thống nhất với thiết kế; xác định điểm nối UI/API/service/DB thực cần hoàn thành theo phạm vi. Không để API luôn trả thành công, dữ liệu hardcode hoặc stub chiếm vai trò chức năng production đã xong.

Với UI, hiện thực trạng thái và hành vi đã duyệt, responsive/accessibility khi thuộc yêu cầu. Với API/module, giữ input/output/error/auth và tương thích. Với dữ liệu, giữ ràng buộc, migration, transaction và xử lý đồng thời đã thiết kế. Không thêm retry vô hạn hoặc retry thao tác chưa có idempotency theo suy đoán.

Chỉ thêm dependency khi cần cho thiết kế/phạm vi và phù hợp quy định dự án; kiểm tra công cụ/phiên bản từ nguồn chính thức nếu chưa rõ. Không đoán API thư viện hay tự nâng toàn bộ lockfile. Giữ config mẫu không bí mật; không log token, thông tin định danh nhạy cảm hoặc sao chép dữ liệu thật vào fixture. Áp dụng các biện pháp an toàn tương ứng với thiết kế/rủi ro thực, không biến mọi thay đổi thành dự án audit riêng.

Nếu việc code đòi đổi hành vi nghiệp vụ/hợp đồng/kiến trúc quan trọng, báo câu hỏi cụ thể, căn cứ và ảnh hưởng, quay lại giai đoạn tương ứng. Có thể tiếp tục phần độc lập không dựa vào quyết định chưa có; không âm thầm làm vượt phạm vi.

## 4. Kiểm chứng và sửa lỗi

Chọn lệnh từ script/config/tài liệu thật trong repo, không bịa tên lệnh. Đọc tác động của chúng, tránh tự publish, deploy, sửa dữ liệu thật hoặc tạo dịch vụ không thuộc phạm vi. Ghi working directory, tool/runtime, môi trường đã ẩn bí mật, revision hoặc snapshot code, lệnh, thời điểm thực, exit code và log.

Build, lint, type check, contract validation và test chứng minh các điều khác nhau; một check đạt không thay kết luận của check khác. Chạy các kiểm tra phù hợp với thay đổi và quy định bắt buộc; không tự chạy test phá hủy, thêm framework hoặc đặt mục tiêu coverage chưa thống nhất. Với lỗi hành vi đáng kể, thêm test hồi quy khi có ý nghĩa và chạy kiểm chứng trong phạm vi; với thay đổi tài liệu/format nhỏ, không ép viết test sao chép implementation.

Khi dự án dùng TDD, tuân theo quy trình dự án và ghi bằng chứng phù hợp. Viết/chạy test hỗ trợ Coding không tự duyệt giai đoạn Unit Test. Sau khi Coding được duyệt, Unit Test vẫn có trách nhiệm tạo/xác minh bộ test và báo cáo đầy đủ theo hợp đồng riêng.

Phân biệt PASS, FAIL, BLOCKED, NOT_RUN. Thiếu dependency/quyền/môi trường thì chuẩn bị phần độc lập, ghi điều kiện mở chặn. Không chuyển test lỗi thành PASS bằng cách skip/tắt check hay thay expected result trái Spec. Với lỗi không tái hiện được, ghi điều đã thử và giới hạn, không tự kết luận đã fix.

Đọc lỗi/log, đối chiếu thay đổi và đường đi dữ liệu, lập giả thuyết có bằng chứng rồi sửa tập trung. Nếu nhiều lần sửa vẫn không thu hẹp nguyên nhân, dừng phần phụ thuộc, nêu dữ kiện/câu hỏi thay vì lặp thao tác mù quáng. Kiểm tra lại sau thay đổi; không lặp/broaden toàn bộ suite nếu không có thay đổi hoặc quan ngại mới cần giải quyết.

## 5. Snapshot, báo cáo và duyệt

Dùng [mẫu Coding](../assets/coding-report-template.md), lưu dưới `<lifecycle-root>/coding/vN/` theo cấu trúc đã thống nhất. Mã nguồn/test vẫn ở vị trí chuẩn trong repo. Ghi đường dẫn truy vết thật, diff và snapshot các tệp liên quan, bao gồm untracked có chủ đích, config, dependency/lockfile và migration. Nếu có file bị xóa, liệt kê trạng thái deleted và hash/nguồn snapshot trước nếu có; không tạo tệp rỗng để thay cho việc xóa.

Theo state-and-approvals: danh sách artifact cụ thể và SHA-256 của tệp tồn tại, commit nếu có và thay đổi chưa commit; không lấy commit làm bằng chứng working tree sạch. Tệp thêm/sửa/xóa phải nhận diện được từ danh mục và diff, không hash mỗi report. Không chứa secrets, cache hay dependency tải về trong manifest nếu chúng không phải phần bàn giao. Giữ đủ định danh phiên bản dependency/môi trường để hiểu kết quả kiểm tra.

Trước duyệt lại, so sánh code hiện tại với snapshot được trình. Code đổi sau khi trình thì cần bản mới và kiểm tra phù hợp, không áp câu duyệt bản cũ cho bản mới. Giữ log phê duyệt, report và evidence cũ; code không cần nhân bản repo. Sửa Coding đã duyệt có thể làm mất hiệu lực kết quả Unit/IT/System/UAT liên quan, đánh giá theo truy vết thực, không tự tái duyệt.

Chỉ awaiting_approval khi đủ phạm vi, đầu vào hợp lệ, không còn điểm chặn và bằng chứng bắt buộc có thật hoặc ngoại lệ được chấp nhận rõ theo quy tắc chung. Ngoại lệ giữ nguyên kết quả FAIL/BLOCKED/NOT_RUN, không đổi thành PASS. Báo câu `Duyệt coding vN của <project-id>` và dừng. Trong single_stage, ghi duyệt xong vẫn dừng; pipeline do software-lifecycle xử lý bước sau.

Không tự commit/push/merge/release/deploy chỉ vì code đã xong. Hướng dẫn chạy/migration là tài liệu, không tự cấp quyền thực thi trên hệ thống thật.

## Tình huống vận hành cần đối chiếu

| Tình huống | Hành vi yêu cầu |
| --- | --- |
| Spec và Architecture được duyệt nhưng thiếu Detail Design | Báo blocked trước sửa mã sản phẩm, chỉ ra baseline cần bổ sung |
| Bốn bước đều từng duyệt nhưng DD dựa trên Spec cũ bị invalidated | Không ghép bốn nhãn approved để đi tiếp; xử lý chuỗi đầu vào trước |
| File thiết kế đổi sau lúc trình duyệt | Không nhận phê duyệt bản cũ cho nội dung mới; trình đúng phiên bản |
| Coding còn build FAIL | Ghi lỗi và điều tra nguyên nhân, không tắt check hoặc tự chuyển Unit Test |
| Thiếu môi trường kiểm tra bắt buộc | Ghi BLOCKED/NOT_RUN và điều kiện mở chặn, không bịa PASS |
| Code cục bộ người dùng có sẵn khi tiếp tục | Đọc và giữ thay đổi, đối chiếu phần được giao trước sửa, không reset/clean |
| Test hồi quy trong Coding đã chạy đạt | Báo đúng kết quả; Unit Test vẫn chưa được duyệt chỉ từ bằng chứng này |
| Chỉ review Coding chưa đủ baseline | Review chẩn đoán có giới hạn, không sửa nguồn/state hoặc tuyên bố phù hợp baseline đã duyệt |
| Sửa code đã được duyệt và có test giai đoạn sau | Tạo Coding version mới, đánh giá mất hiệu lực các phê duyệt/kết quả bị ảnh hưởng |

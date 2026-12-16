# Quy trình thiết kế dùng chung Architecture / Detail Design

Trước khảo sát/thiết kế/review, áp dụng [Software Engineering Coding Standards](../../software-lifecycle/references/engineering-coding-standards.md) theo phần Architecture/Detail Design và [ma trận SE-01…SE-10](../../software-lifecycle/assets/engineering-standards-review-template.md). Thể hiện phần kế thừa convention/kiến trúc, pattern/DI có căn cứ, security/performance/test/quality/documentation và ảnh hưởng tương thích; không tự đổi cấu trúc hoặc coi kế hoạch test là kết quả runtime. Đưa ma trận vào deliverable/report, liên kết trong report hybrid và checks/evidence Excel; không tạo model/sơ đồ mâu thuẫn với tài liệu. [Policy chuyển bước/Excel](../../software-lifecycle/references/progression-and-excel.md) ưu tiên với chỉ dẫn chờ duyệt mặc định.

## Đầu vào và điểm dừng

Thực hiện tại repo hiện tại, đọc quy tắc state/approval và stage-execution của software-lifecycle. Architecture cần Requirement và Specification đã duyệt còn hiệu lực; Detail Design cần thêm Architecture đã duyệt còn hiệu lực. Đối chiếu nội dung manifest, SHA-256 và approval event, không chỉ tin vào chữ approved trong một tệp JSON. Mỗi baseline ghi stage, version, manifest_path, manifest_sha256 và approval_id. Ghi version dưới dạng chuỗi (ví dụ v2).

Nếu thiếu đầu vào hoặc có thay đổi ngoài baseline, dừng phần đầu ra chính thức, ghi điểm chặn; chỉ chuẩn bị câu hỏi/phần độc lập. Không tự ký, tái tạo phê duyệt, sửa Requirement/Spec để hợp thức hóa thiết kế hoặc bỏ qua Architecture bằng cách gọi thẳng Detail Design. Chỉ cập nhật skill thì không tạo hồ sơ dự án khách hàng hay bản thiết kế giả.

Tạo/sửa trong phạm vi được giao, đọc nội dung hiện có trước, giữ mã ARCH/DD và thuật ngữ ổn định. Mỗi quyết định có căn cứ từ REQ/NFR/SPEC/AC; ghi giả định và câu hỏi riêng. Thiết kế phù hợp quy mô, không mặc định microservices, DDD hoặc một stack cho mọi dự án.

## Hybrid report

Mỗi gói thiết kế gồm deliverable.md theo mẫu giai đoạn, design-model.json và báo cáo sinh từ model: report.md, report.html, design-viewer.css, design-viewer.js. Báo cáo phải có đầy đủ phần quyết định, truy vết, rủi ro/giới hạn và phát hiện trong phạm vi thực; HTML không thay thế tài liệu hợp đồng kỹ thuật chi tiết. Nếu nội dung chỉ có trong deliverable.md, tham chiếu rõ đường dẫn thực và không tuyên bố model chứa toàn bộ chi tiết đó.

Model là nguồn chuẩn của sơ đồ và phần báo cáo có cấu trúc được đưa vào viewer. Sections/diagrams/issues phải đồng nghĩa với deliverable.md. Khi sửa model, cập nhật tài liệu bị ảnh hưởng rồi tạo lại các bản sinh; không sửa riêng HTML làm nguồn thiết kế thứ hai. Markdown sinh từ model chứa danh mục node/cạnh và báo cáo; có thể bổ sung sơ đồ Mermaid dạng chỉ xuất khi dự án cần, không hứa chuyển đổi hai chiều Mermaid tùy ý.

Đặt gói dưới `<lifecycle-root>/<stage>/vN/` hoặc cấu trúc dự án đã thống nhất, đưa tất cả tài liệu/model/HTML/CSS/JS/hợp đồng vào manifest. Không sửa snapshot đã trình hoặc được duyệt. Mọi bản sinh mang nhãn DRAFT để tránh nhầm thao tác trong trình duyệt với phê duyệt; trạng thái duyệt thật chỉ nằm trong hồ sơ và log có bằng chứng.

## Both — sửa sơ đồ bằng mã và trực quan

Đọc [model-and-viewer.md](model-and-viewer.md). Chỉnh mã JSON rồi áp dụng hoặc kéo/thêm/xóa node/cạnh, sửa nhãn và refs trong viewer; hai chế độ dùng cùng model. Zoom/pan là trạng thái hiển thị, không thay quyết định kiến trúc. Có thể sửa bằng trường tọa độ khi không dùng chuột. Các view là đồ thị node/cạnh có nhãn; không gọi đây là đầy đủ trình biên tập UML/ER/sequence chuyên dụng.

HTML/CSS phục vụ báo cáo thiết kế. Khi cần thiết kế màn hình của sản phẩm, Detail Design có thể thêm wireframe HTML/CSS theo Spec đã duyệt, ghi rõ mockup, dữ liệu giả và hành vi chưa triển khai; không coi đó là Coding hoàn tất hoặc tự xây sản phẩm vượt phạm vi.

Trình duyệt không ghi thẳng repo/state, không có nút duyệt. Người dùng xuất model draft, chuyển tệp về repo; AI kiểm tra schema và baseline, xem thay đổi node/cạnh/refs, cập nhật version và đánh giá tác động trước khi tạo gói mới. Kể cả chỉ đổi layout của artifact được duyệt, cần snapshot/version tương ứng; không xóa lịch sử. Thay ngữ nghĩa phụ thuộc thì vô hiệu hóa các phê duyệt bị ảnh hưởng theo quy tắc chung.

## Rà soát và báo cáo vấn đề

Tạo báo cáo mới khi phát hiện thiếu, mâu thuẫn hoặc rủi ro cần xử lý. Mỗi Issue ID ổn định (ARCH-ISSUE hoặc DD-ISSUE) có baseline, refs, vị trí/bằng chứng, severity, ảnh hưởng, đề xuất và blocks_next kèm lý do trong evidence; blocks_next chỉ bước Detail Design hoặc Coding tùy stage. Dùng open, needs_clarification, resolved, accepted_exception, not_reproduced; Critical/Major/Minor/Observation tùy tác động có chứng cứ, không gán severity theo phỏng đoán.

Review-only có thể đọc bản nháp và báo thiếu baseline, nhưng không sửa nguồn/state/approval, không tuyên bố đủ điều kiện chuyển bước. Có thể trả Markdown và HTML report tại đường dẫn review hiện có trong repo; chưa có hồ sơ thì dùng docs/design-reviews/<review-id>/, không tạo project_id giả. Model review chưa đủ baseline dùng is_template=true và --template-preview để xuất viewer, ghi tiêu đề/phần giới hạn rõ đây là review draft, không phải thiết kế chính thức.

Không có phát hiện chỉ nghĩa trong phạm vi đã đọc. Khi chạy lại, giữ Issue ID, kiểm tra baseline mới và bằng chứng sửa trước khi resolved; thiếu quyền/tệp là chưa xác minh, không tự đóng. Ngoại lệ cần xác nhận thực và giữ rủi ro hiển thị. Không bịa số đo hiệu năng, kết quả test, xác nhận người dùng hay tính đúng của hợp đồng từ kiểm tra cú pháp.

## Hoàn thành và hỗ trợ host

Tự kiểm tra baseline, truy vết, tính nhất quán giữa tài liệu/sơ đồ/hợp đồng, report và manifest; không còn điểm chặn trước khi awaiting_approval. Sau duyệt, chỉ điều phối mới xử lý bước tiếp theo theo execution_mode; single_stage vẫn dừng. Sửa lỗi ở đầu vào thì quay về đúng giai đoạn, không tự làm lại cả pipeline.

Dùng cùng SKILL.md trên Codex CLI/IDE và Claude Code, công cụ file/shell thực có và quyền hiện tại. Không cần plugin/MCP hoặc nhiều agent để thực hiện skill. Có thể tự rà soát theo vai trò kiến trúc, dữ liệu/hợp đồng và chất lượng tuần tự; chỉ dùng agent phụ khi người dùng/quy định áp dụng cho phép, không ghi một review tuần tự là review độc lập bởi nhiều agent. Không đổi cấu hình host, cài global hay gửi dữ liệu ra ngoài.

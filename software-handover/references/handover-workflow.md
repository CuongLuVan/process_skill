# Handover đúng phiên bản và đúng phạm vi

## Xác minh đầu vào

Đọc scope bàn giao, state, approval chain và candidate từ Requirement/Specification/Architecture/Detail Design/Coding/Unit/Integration/System/UAT còn hiệu lực. Đối chiếu manifest/artifact/hash và input_baselines xuyên chuỗi. Với UAT, xem phạm vi/candidate thật được chấp nhận, ngoại lệ/điều kiện và evidence người có quyền; không dùng test PASS thay quyết định nghiệm thu.

Nếu chưa có UAT approved hợp lệ hoặc candidate đã đổi, chỉ chuẩn bị checklist/phần độc lập và ghi blocked cho gói chính thức. Review chẩn đoán có thể đọc tài liệu không đủ baseline nhưng phải nêu giới hạn. Chỉ sửa skill thì không tự tạo gói bàn giao khách hàng, xuất chat hoặc gom cả máy người dùng thành archive.

## Kiểm kê artifact

Dùng [inventory](../assets/artifact-inventory-template.csv). Mỗi artifact cần ID/loại, nguồn/path, version/candidate, SHA-256 hoặc định danh immutable thích hợp, baseline/approval liên quan, nơi nhận dự kiến và trạng thái đã kiểm tra. Phân biệt checked_present, checked_missing, inaccessible, not_checked, not_applicable (kèm lý do); không đánh dấu bàn giao xong khi chỉ thấy một đường dẫn.

Chọn artifact thuộc scope: mã nguồn/revision hoặc gói build; dependency/lockfile và cấu hình mẫu; tài liệu Requirement/Spec/Design; hợp đồng/migration; kết quả test/UAT; hướng dẫn; known issues và điều kiện được chấp nhận. Không bắt mọi dự án phải có mọi loại. Không tạo hash giả cho nguồn remote hoặc tự truy cập/tải tài nguyên ngoài quyền; nguồn mutable phải có version/snapshot/digest hoặc báo giới hạn.

Giữ cấu trúc repo và tài liệu chuẩn hiện có; không viết README/AGENTS/CLAUDE hay một bộ design khác chỉ vì source tham khảo dùng tên đó. Không sao chép secrets, dữ liệu khách hàng thật nhạy cảm, credentials, cache, thư viện tải về hoặc toàn transcript chat theo mặc định. Chỉ ghi cơ chế quản lý/truy cập secrets phù hợp và người/nhóm chịu trách nhiệm nếu thực có, không đưa giá trị bí mật vào gói.

Tạo archive chỉ khi thuộc yêu cầu bàn giao. Dùng danh sách tệp rõ ràng, tránh gom toàn workspace theo wildcard. Kiểm đọc/giải nén/danh mục/hash trong phạm vi cho phép, không tự upload, gửi email hoặc publish. Nếu chỉ cung cấp đường dẫn/repo revision thay archive, kiểm khả năng tiếp cận trong quyền hiện có và nêu phần người nhận còn phải xác nhận; không bịa họ đã truy cập được.

## Tài liệu cho người tiếp nhận

Dùng [receiver guide](../assets/receiver-guide-template.md). Chọn tài liệu theo nhu cầu thật: quick start, thao tác theo nhiệm vụ, reference cấu hình/interface và giải thích quyết định trọng yếu. Dùng nguồn đã duyệt hoặc hướng dẫn thực, không đoán command/path/runtime/version. Ghi rõ “đã chạy xác minh” và “hướng dẫn chưa thực thi” cùng evidence/giới hạn.

Đầu mối/trách nhiệm, phạm vi hỗ trợ, training hoặc quy trình nhận sự cố chỉ ghi khi đã biết/được thống nhất. Attendance buổi training không tự là nghiệm thu vận hành. Nếu thiếu thông tin thật thì nêu câu hỏi hoặc chưa được chỉ định, không giao người hoặc cam kết SLA/warranty/due date thay họ.

Nếu bàn giao vận hành nằm trong scope: dẫn tới config/dependency/environment, startup/shutdown, health check, monitoring/log, incident/troubleshooting, backup/restore/migration/rollback và quyền cần thiết. Điều nào không áp dụng ghi lý do. Đây là checklist tài liệu theo bối cảnh, không là quyền thực thi trên production. Restore/rollback/migration test, chuyển tài khoản, thay on-call hoặc deploy cần quyền/phạm vi thực; nếu chưa được giao thì chỉ ghi hướng dẫn/chưa xác minh.

## Review và xác nhận nhận bàn giao

Kiểm gói so scope/candidate đã nghiệm thu, inventory và hash, đường dẫn, hướng dẫn, test evidence, lỗi còn tồn, ngoại lệ/điều kiện theo dõi và trách nhiệm đã xác nhận. Mỗi HANDOVER-ISSUE có baseline/vị trí/evidence, tác động, severity, đề xuất, blocks_completion và lý do, trạng thái. Giữ ID khi sửa/review lại; thiếu evidence không tự resolved. Số liệu lấy từ danh sách thật, không đổi test lỗi thành PASS trong tổng kết.

Phân biệt các sự kiện: nhận được tệp, kiểm tra có thể mở, kiểm chứng build/chạy, tiếp nhận trách nhiệm, phê duyệt giai đoạn, go-live. Không suy ra sự kiện sau từ sự kiện trước. [Mẫu review/receipt](../assets/handover-review-receipt-template.md) ghi nguồn xác nhận và giới hạn, không điền tên/chữ ký/thời điểm dự kiến như sự thật.

Đủ artifact/evidence theo scope và không còn blocker thì awaiting_approval. Khi người có quyền chấp nhận đúng gói/version, ghi approval event và approved rồi project_status=completed theo state-and-approvals. Một câu xác nhận rõ có thể thực hiện cả receipt/approval nếu đủ ý và thẩm quyền; không bắt thêm chữ ký trùng lặp. Nếu chỉ “đã tải file”, chưa đủ ý duyệt thì chỉ ghi receipt đó, không completed.

Completed không đồng nghĩa production đã chạy, mọi dịch vụ được chuyển quyền hoặc nghĩa vụ tương lai đã hết. Ngoại lệ phải có xác nhận thật về phạm vi/rủi ro, giữ nguyên lỗi/giới hạn và việc theo dõi; không đóng dự án khi vẫn còn blocker trong scope được duyệt. Không tự đặt legal/compliance signoff hoặc cam kết hỗ trợ không có trong hợp đồng/phạm vi.

## Snapshot và thay đổi sau bàn giao

Gói và draft receipt/report lưu `<lifecycle-root>/handover/vN/`; manifest chứa artifact cụ thể và hash, tham chiếu các baseline đã duyệt. Không hash state/log approval đang thay đổi, chính manifest hoặc event phê duyệt Handover sắp ghi vào một vòng tự tham chiếu. Quyết định cuối lưu append-only bên ngoài snapshot rồi state trỏ tới event đó, không sửa tệp đã đóng chỉ để gắn nhãn approved.

Đổi gói sau khi trình/duyệt tạo vN+1 và giữ gói/log cũ. Thay tài liệu thuần túy vẫn cần snapshot mới nếu artifact đã được duyệt thay đổi; thay code/candidate/tiêu chí nghiệm thu phải đánh giá lại các cổng bị tác động, không chỉ duyệt lại inventory để che lỗi UAT cũ. Mở lại dự án đã completed khi cần sửa thì cập nhật trạng thái active/blocked theo thực tế và chờ duyệt lại phần liên quan.

Review-only không sửa code, tài liệu nguồn, state/approval hoặc tự thực thi hành động vận hành. Nếu chưa có hồ sơ lifecycle, lưu report tại thư mục review hiện có hoặc docs/handover-reviews/<review-id>/ khi được yêu cầu lưu, không tạo state/project_id giả. Dùng cùng nguồn Codex/Claude Code và quyền công cụ hiện tại, không cần plugin nguồn, nhiều agent hoặc dịch vụ bên ngoài.

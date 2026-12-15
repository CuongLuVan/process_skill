# UAT từ tiêu chí nghiệp vụ đến quyết định nghiệm thu

## Kế thừa và chuẩn bị

Đối chiếu Requirement/SPEC/AC/NFR, Architecture, Detail Design, Coding và các kết quả Unit/Integration/System đã duyệt với candidate UAT thật. Ghi manifest/hash/approval event và input_baselines, phiên bản build/image/config/data không bí mật. Đầu vào mất hiệu lực, chưa xác minh hoặc thay candidate thì chặn phần UAT chính thức và nêu bước cần xử lý, không dùng chữ approved trong file ngoài làm đủ bằng chứng.

Chọn scope nghiệm thu, các vai trò sử dụng, ngôn ngữ nghiệp vụ, tiêu chí vào/ra và người có quyền quyết định từ thông tin đã có. Người có quyền có thể được xác nhận qua chat hiện tại hoặc nguồn được cung cấp; không cần tự thu thêm dữ liệu định danh nhạy cảm, nhưng không bịa chức danh/tên hay suy ra mọi người chạy test đều có quyền ký. Nếu đại diện chưa rõ, chuẩn bị phần độc lập và hỏi đúng điều còn thiếu.

Chỉ lập kế hoạch thì dừng ở plan/case draft, không bắt người dùng ký sớm hoặc tự đổi stage thành approved. Review-only có thể đọc bản nháp thiếu baseline nhưng phải ghi giới hạn, không hợp thức hóa thiếu phê duyệt. Không tạo một dự án minh họa để thay dữ liệu khách hàng chưa có.

## Kịch bản hướng nghiệp vụ

Từ tiêu chí nghiệm thu đã duyệt tạo UAT ID ổn định, nối REQ/NFR/SPEC/AC/ARCH/DD và hành trình người dùng. Mỗi case có vai trò, điều kiện, dữ liệu, bước thao tác, expected result và evidence cần thu; dữ kiện chưa chạy không điền actual/PASS. Bổ sung luồng lỗi/quyền/trạng thái hoặc trải nghiệm sử dụng khi nằm trong phạm vi, không tự tạo tiêu chí mới chỉ vì reviewer muốn.

Không chỉ nhìn implementation để suy ra ý định khách hàng. Dùng UI/API/CLI/quy trình thật theo sản phẩm, không ép một browser, framework, port hoặc helper GitHub cụ thể. Tính năng không có UI vẫn có thể có kịch bản chấp nhận phù hợp. System Test có thể cung cấp evidence kỹ thuật nhưng không thay xác nhận nhu cầu nghiệp vụ.

Chuẩn bị tài khoản/role, dữ liệu mẫu đã ẩn thông tin nhạy cảm, môi trường và hướng dẫn người dùng. Xác định tác động của thao tác như gửi thông báo, thanh toán, xóa/đổi dữ liệu trước khi thực thi; chỉ chạy trong quyền/sandbox đúng đã xác minh. Không tự gửi email/mời người tham gia hoặc gọi dịch vụ bên ngoài chỉ vì kế hoạch có stakeholder.

## Thực hiện và tiếp nhận evidence

AI có thể hướng dẫn, hỗ trợ thao tác hoặc chạy tự động khi được giao; ghi rõ người thực hiện/nguồn evidence, môi trường, candidate và thời điểm thật. Kết quả do AI chạy là evidence thực thi nếu đáng tin, không là chữ ký của khách hàng. Với evidence người dùng cung cấp, nêu nguồn và phần đã/không thể đối chiếu, không khẳng định AI đã trực tiếp thao tác.

Ghi expected/actual và PASS/FAIL/BLOCKED/NOT_RUN theo [testing-reporting](../../software-lifecycle/references/testing-reporting.md). Đối chiếu case trong scope, phần chưa chạy, raw status và các lần thử. Ảnh/trace/log nên thể hiện điều kiện, thao tác và kết quả cần chứng minh, ẩn token/dữ liệu nhạy cảm; ảnh màn hình đầu không đủ kết luận toàn luồng.

Lỗi có UAT issue/defect ID, bước tái hiện, candidate, impact/severity, cờ chặn nghiệm thu và lý do, đề xuất và trạng thái. Chưa rõ nguyên nhân thì ghi giả thuyết, không kết luận lỗi sản phẩm chỉ từ một screenshot thiếu context. Không tự sửa code/expected trong run-only hoặc review-only; sửa được giao thì quay đúng Coding/Design, version/đánh giá ảnh hưởng/duyệt lại và retest trên candidate mới.

## Quyết định nghiệp vụ và lifecycle

Tách **kết quả test** khỏi **quyết định chấp nhận** và **trạng thái giai đoạn**:

| Quyết định nghiệp vụ | Ý nghĩa và cách ghi |
| --- | --- |
| pending | Chưa có quyết định; không tự điền accepted từ test PASS |
| accepted | Người có quyền xác nhận chấp nhận đúng candidate và scope với evidence thực |
| accepted_with_conditions | Có xác nhận rõ ngoại lệ/điều kiện trong phạm vi được phép, rủi ro/việc theo dõi và người phụ trách nếu được chỉ định |
| rejected | Có quyết định từ chối thật; ghi lý do, phạm vi và việc cần xử lý |

Các giá trị trên không thay not_started/in_progress/awaiting_approval/approved/changes_requested/blocked/invalidated của state. Đủ kết quả, scope, evidence và nội dung trình duyệt nhưng quyết định còn pending thì awaiting_approval. Thiếu kết quả bắt buộc, authority hoặc còn blocker chưa được xử lý thì blocked. Chỉ ghi approved khi quyết định accepted hoặc accepted_with_conditions hợp lệ, không còn điểm chặn theo tiêu chí đã duyệt và có bằng chứng người dùng thực.

Điều kiện chấp nhận không tự biến FAIL/BLOCKED/NOT_RUN thành PASS hoặc tự miễn tiêu chí bắt buộc chưa được thay đổi/duyệt lại. Ghi riêng rủi ro, điều kiện theo dõi, chủ thể xác nhận và nguồn câu xác nhận đúng version. Không dùng im lặng, timeout, “OK” mơ hồ hoặc biên bản trống làm quyết định.

Nếu một câu xác nhận đủ rõ cả candidate/scope/version/authority và ý chấp nhận giai đoạn, có thể dùng chính sự kiện đó làm approval, không bắt ký thêm lần thứ hai. Nếu chỉ xác nhận một case hoặc nhận được file thì không suy ra nghiệm thu toàn scope. AI không ký thay hoặc đưa lời xác nhận dự kiến vào biên bản như đã diễn ra.

## Hồ sơ, retest và bàn giao bước sau

Plan/scenario/report và biên bản dự thảo lưu trong `<lifecycle-root>/uat/vN/` hoặc cấu trúc đã thống nhất, evidence cần duyệt trong manifest. Quyết định cuối ghi append-only vào approvals theo state-and-approvals, có liên kết gói đã trình; state/log sống và chính manifest không tham gia vòng tự hash. Không sửa snapshot đã đóng chỉ để thay chữ draft thành approved hay chèn chữ ký sau duyệt.

Rerun cùng suite/candidate lưu run riêng và giữ evidence cũ. Sửa case, tiêu chí hoặc candidate thì đánh giá version và mất hiệu lực phần liên quan; không tự áp nghiệm thu cũ. Đọc lại trên phiên mới từ state/log/manifest trước khi tiếp tục.

Được duyệt UAT mới là đầu vào Handover; không tự bàn giao, đóng dự án, commit/push hoặc deploy. Trong single_stage, ghi duyệt rồi dừng; chỉ điều phối chuyển bước khi pipeline cho phép. Nếu chỉ review/report chưa có hồ sơ, lưu theo thư mục review hiện có hoặc docs/uat-reviews/<review-id>/ khi cần, không tạo project_id/state giả.

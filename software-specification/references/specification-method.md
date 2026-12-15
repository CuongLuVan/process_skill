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

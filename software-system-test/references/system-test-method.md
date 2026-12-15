# Chiến lược System Test

Kế thừa workflow/reporting chung tại software-lifecycle. Đối tượng là bản hệ thống tích hợp có candidate cụ thể: service/image/build/config/data version phù hợp, không chỉ một module hoặc một browser page. System Test kiểm tính đáp ứng Spec/NFR trong phạm vi kỹ thuật; UAT vẫn cần người có thẩm quyền xác nhận riêng.

## Phạm vi dựa trên nghiệp vụ và rủi ro

Từ REQ/NFR/SPEC/AC, lập ST ID cho hành trình đầu cuối, role/permission, trạng thái, dữ liệu và luồng lỗi/khôi phục thực sự liên quan. Thêm regression cho thay đổi và phạm vi chịu tác động có căn cứ. Chọn tổ hợp thiết bị/browser/locale/timezone/config khi yêu cầu có, không tự tạo mọi tổ hợp hoặc bỏ phần khó mà không báo.

Thực thi qua UI/API/CLI/job hoặc kết hợp theo sản phẩm thật. Không bắt mọi hệ thống có browser UI và không coi mọi test chạy browser là System Test đầy đủ. Luồng nên có dữ liệu/điều kiện/expected cho cả kết quả người dùng thấy và hậu quả hệ thống quan trọng được cho phép quan sát.

## UI và tương tác

Nếu có UI, dùng selector ổn định theo vai trò/nhãn/test-id đã thống nhất, kiểm hành vi người dùng thay vì CSS/private implementation. Cô lập session/cookies/storage và dữ liệu để tránh test phụ thuộc thứ tự; không chia sẻ credential thật trong artifact.

Chờ trạng thái sẵn sàng/điều kiện mong muốn với timeout hữu hạn; không mặc định networkidle cho ứng dụng polling/WebSocket hoặc dùng fixed sleep để che lỗi. Thu DOM/log/trace/screenshot khi chúng giúp chứng minh hành động/kết quả hoặc chẩn đoán. Ảnh trang mở thành công không chứng minh submit, phân quyền hoặc backend đã đúng.

Third-party sandbox hoặc mock có giới hạn; nếu mock thì ghi chính xác phạm vi được mô phỏng và nội dung không được xác minh. Không gọi ứng dụng mock-backend là full-system integration đã đạt. Không kiểm dịch vụ công cộng bên ngoài phạm vi kiểm soát/quyền.

## NFR trong phạm vi đã duyệt

Mỗi NFR cần ngưỡng, đơn vị, workload/dataset, môi trường và cách đo có căn cứ. Performance cần dữ liệu đo và chỉ số được yêu cầu, không suy luận từ vài thao tác smoke; accessibility/compatibility/security/reliability áp dụng đúng yêu cầu và công cụ có sẵn, không tuyên bố được chứng nhận từ một lần scan.

Không tự chạy tải lớn, phá hủy, fault injection hoặc security test trên production hay hệ thống chưa được phép. Nếu môi trường test khác mục tiêu, nêu khác biệt và giới hạn kết luận; thiếu môi trường/đo lường là BLOCKED/NOT_RUN phần đó thay vì đề xuất ngưỡng dễ hơn để đạt.

## Lỗi, retest và kết luận

Defect có case, candidate, expected/actual, reproduction/evidence, severity, ảnh hưởng và cờ chặn UAT có lý do. Không đoán nguyên nhân thuộc frontend/backend/design trước khi có chứng cứ. Nếu sửa sản phẩm/thiết kế, quay đúng giai đoạn, đánh giá phê duyệt bị tác động và chạy retest/regression cần thiết trên candidate mới.

Ghi tất cả raw outcomes và retry/flaky, phần chưa chạy và điểm chặn. Không lấy bản hệ thống khác hoặc test lần trước để kết luận bản hiện tại. System Test chỉ awaiting_approval khi đủ evidence và điều kiện giai đoạn; người dùng duyệt System Test xong mới chuyển UAT theo execution_mode, không tự ký nghiệm thu hoặc đặt completed.

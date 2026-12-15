# Chiến lược Unit Test

Kế thừa workflow/reporting chung tại software-lifecycle. Unit được xác định theo ranh giới logic và convention repo; không bắt mọi unit là một function hay một class. Giữ business logic thật bên trong đối tượng kiểm thử, kiểm soát dependency bên ngoài khi cần. Nếu case phải chạy DB/service/mạng thật để kết luận giao tiếp, phân loại/phạm vi đó là integration thay vì đếm như bằng chứng cô lập đơn vị.

## Thiết kế test có giá trị

1. Chọn hành vi/logic quan trọng từ SPEC/AC/DD và code thực, bao gồm trường hợp thành công, dữ liệu rỗng/biên/sai, nhánh lỗi, quyền và state khi thuộc unit. Gán UT ID ổn định, ghi file/symbol entrypoint và expected result lấy từ tài liệu đã duyệt.
2. Tách arrange, act, assert rõ; dùng assertion kiểm kết quả/trạng thái/side effect đúng contract. Không chỉ assert mock được gọi nếu yêu cầu thực là đúng kết quả nghiệp vụ. Không kiểm private detail làm test vỡ chỉ vì refactor giữ nguyên hành vi.
3. Parameterize khi giúp diễn đạt các lớp/biên khác nhau, không tăng số test bằng đầu vào tương đương vô ích. Property-based/metamorphic test chỉ khi có invariant có căn cứ và công cụ phù hợp; giữ seed/counterexample để tái hiện lỗi.
4. Fixture nhỏ, dữ liệu tổng hợp và scope có kiểm soát, tránh shared mutable state/order dependency. Clock/random/timezone/locale được cố định hoặc truyền vào khi ảnh hưởng hành vi. Test async có await/timeout rõ, không để promise/task lỗi bị bỏ qua.
5. Mock/fake ở boundary được thiết kế: clock, repository, external client hoặc tương đương khi phù hợp. Không mock chính logic cần chứng minh; fake phải phản ánh phần contract đang kiểm và ghi giới hạn, không coi fake repository là bằng chứng tương thích DB thật.

Ưu tiên framework/test suite hiện có; khi cần framework API chưa rõ, đọc tài liệu chính thức theo phiên bản. Không ép Python/pytest, mock library, mutation tool hoặc TDD cho mọi stack. Test scaffold chưa có assertion thực vẫn chưa là test hoàn chỉnh.

## Chạy và đánh giá

Xác minh runner collect đúng test dự kiến, filter không vô tình bỏ hành vi cần kiểm. Ghi suite/code snapshot, lệnh/môi trường, raw report, exit code và lỗi. Test passes vì expectation trùng implementation, assertion không chạy hoặc exception bị nuốt phải được nêu như vấn đề, không báo AC đã được chứng minh.

Coverage đo mức code được thực thi theo công cụ/scope, không chứng minh mọi yêu cầu đúng. Chỉ dùng ngưỡng được dự án thống nhất; chỉ thêm test khi có giá trị để kiểm hành vi/rủi ro, không viết test phản chiếu implementation để đạt phần trăm. Với bug đáng kể, test hồi quy phải thể hiện điều kiện tái hiện và expected theo Spec; không yêu cầu hoàn tác mã đã duyệt trên working tree của người dùng chỉ để trình diễn RED-GREEN.

Nếu FAIL do sản phẩm, lập defect và quay Coding theo phạm vi được giao; run-only không tự sửa code/test. Nếu test oracle sai, chỉ sửa theo nguồn đã duyệt và lưu version/evidence; không đổi expected theo bug. Thiếu baseline Coding hay chỉ có test code chưa chạy thì chưa đủ điều kiện duyệt Unit Test. Báo cáo Unit Test có thể đề nghị chuyển Integration Test, không tự duyệt hoặc thực hiện giai đoạn đó trong single_stage.

# Quy trình dùng chung Unit / Integration / System Test

## Chính sách chuyển bước bổ sung

Đọc [progression-and-excel.md](progression-and-excel.md) trước khi thực hiện. Quy tắc này ưu tiên hơn các câu chờ duyệt mặc định trong tài liệu này: dự án mới dùng `stop_on_issue`; dự án cũ giữ policy đã ghi (thiếu thì manual). Chỉ technical stage sạch, đủ evidence và XLSX đã kiểm tra mới được thông qua bằng `approval_basis=policy_auto` theo ủy quyền thật. Mọi issue/câu hỏi còn mở đều dừng; UAT/Handover luôn cần xác nhận thật. Mỗi stage/run, sạch hay lỗi, đều xuất XLSX. Chế độ single_stage/plan_only/run_only/review_only không tự đi bước sau. Những hướng dẫn chờ duyệt bên dưới vẫn áp dụng manual và các cổng human.

Đọc cùng stage-execution, state-and-approvals và mục stage-contracts tương ứng. Áp dụng trong repo hiện tại, dùng cùng nguồn cho Codex CLI/IDE và Claude Code. Chỉ bổ sung skill thì không tạo dự án, test suite hoặc report khách hàng giả. [Nguồn và phần chọn lọc](testing-sources.md); [quy tắc bằng chứng/report](testing-reporting.md).

## Đầu vào kế thừa và cổng kiểm thử

Mọi cấp phải đọc Requirement, Specification, Architecture và Detail Design đã duyệt còn hiệu lực. Ghi stage/version/manifest path/SHA-256/approval event và đối chiếu cả input_baselines xuyên chuỗi. Các nhãn approved riêng rẽ chưa đủ nếu design dựa trên Spec cũ bị vô hiệu hóa. Code/build được test phải khớp baseline Coding, không dùng nhãn latest thay định danh thật.

| Stage | Điều kiện bổ sung cho đầu ra chính thức | Bước sau cần duyệt |
| --- | --- | --- |
| unit-test | Coding đã duyệt cho code snapshot tương ứng | Integration Test |
| integration-test | Coding và Unit Test đã duyệt, còn phù hợp với candidate tích hợp; hợp đồng/phụ thuộc/môi trường thực xác định | System Test |
| system-test | Coding, Unit Test và Integration Test đã duyệt, bản hệ thống/build thực có truy vết về candidate đó | UAT |

Đọc manifest, checksum và bằng chứng phê duyệt, không tự tin vào nhãn approved trong một file nhập ngoài. Thiếu quyền hoặc nguồn thì báo chưa xác minh và blocked phần chính thức; không bịa approval/hash. Kết quả cổng trước cho revision cũ không tự đại diện revision mới. Với nhiều service, ghi candidate bằng tập revision/image digest/config của các thành phần liên quan thay vì một commit không mô tả toàn hệ thống.

Có thể lập câu hỏi/phần độc lập hoặc chạy diagnostic khi được yêu cầu dù thiếu cổng trước; gắn nhãn rõ, không dùng diagnostic để tự chuyển bước. Không tự sửa Requirement/Spec/Design hoặc cập nhật hash nhằm giữ hiệu lực duyệt.

## Chế độ thực hiện

- **Thiết kế/viết và chạy test:** xác minh đầu vào, lập kế hoạch/case, tạo hoặc sửa test trong cấu trúc repo, chuẩn bị dữ liệu và chạy nếu đủ điều kiện. Dừng ở cổng duyệt của stage hiện tại.
- **Chỉ lập kế hoạch/viết test:** thực hiện phần được giao, ghi NOT_RUN cho case chưa chạy, không trình như stage đã đủ điều kiện hoàn tất.
- **Run-only:** chỉ chạy suite/kịch bản hiện có, không tự sửa code sản phẩm, test, fixture, expected result, config hay baseline. Chỉ tạo evidence/report run trong phạm vi; ghi rõ artifact do công cụ sinh.
- **Review/report-only:** đọc suite, dữ liệu, kế hoạch và bằng chứng có sẵn; không chạy test có tác động hoặc sửa nguồn/state/approval khi chưa được giao. Nhận xét tĩnh không là bằng chứng đã PASS.
- **Resume/rerun:** đối chiếu baseline, suite và môi trường hiện tại với lần trước; giữ lịch sử, chỉ chạy lại phần cần thiết theo phạm vi và tác động thật.

Không mở rộng sang dự án khác, bắt mọi stack dùng một framework, cài global/plugin/MCP hoặc gọi agent phụ khi chưa được phép. Dùng công cụ/shell/quyền hiện có; nếu cần dùng API framework chưa rõ thì đọc tài liệu chính thức đúng phiên bản dự án, không đoán cú pháp.

## Phân tích và thiết kế case

Từ REQ/NFR/SPEC/AC/ARCH/DD và rủi ro trong phạm vi, xác định điều kiện cần kiểm chứng, đối tượng, expected result và loại bằng chứng. Mã UT/IT/ST ổn định; tận dụng suite/case có sẵn, không đổi mã để làm số lượng đẹp hơn. Nhiều test có thể chứng minh một AC và một test có thể liên quan nhiều AC, không ép 1:1.

Chọn phân lớp tương đương, giá trị biên, bảng quyết định, trạng thái, luồng thành công/lỗi hoặc tính chất bất biến khi phù hợp. Không tạo tổ hợp vô hạn, test phản chiếu implementation, assertion luôn đúng hoặc coverage mục tiêu tự đặt. Case phải thất bại khi hành vi được kiểm chứng sai; không dùng cùng thuật toán/code sản phẩm để tính expected result rồi coi đó là oracle độc lập.

Kế hoạch có phạm vi trong/ngoài, mức ưu tiên, tiêu chí vào/ra theo baseline, dữ liệu/môi trường, thực/mô phỏng, lệnh chạy, evidence, cleanup và điểm chặn. NFR lấy ngưỡng/đơn vị/điều kiện từ nguồn đã duyệt; chưa rõ thì hỏi, không chọn con số để dễ PASS. Phần không áp dụng có lý do, không coi là test PASS.

## Môi trường, dữ liệu và thực thi

Đọc script/config và tác động trước khi chạy. Xác định đúng môi trường, endpoint/test tenant/schema/queue, dữ liệu tổng hợp hoặc đã ẩn thông tin nhạy cảm, tài nguyên do run sở hữu và cách dọn dẹp. Không suy ra một endpoint là sandbox chỉ vì tên chứa test. Không tự chạy tải lớn, fault injection, thao tác phá hủy hoặc gọi dịch vụ bên ngoài không được phép.

Thiết kế fixture/test độc lập khi phù hợp, kiểm soát clock/random seed/timezone khi liên quan và ghi điều kiện tái lập. Với integration/system cần bất đồng bộ, dùng tín hiệu readiness/điều kiện hoàn thành và timeout hữu hạn, không sleep tùy ý hoặc chờ mạng im lặng vô hạn. Dùng dữ liệu và tài nguyên riêng cho mỗi run/test để tránh chạy song song làm lệch kết quả.

Setup thất bại phải ghi nguyên nhân, case chưa chạy là BLOCKED hoặc NOT_RUN theo quy tắc report. Cleanup chỉ tài nguyên do test/run tạo và nằm trong phạm vi được kiểm chứng; không xóa dữ liệu dùng chung theo wildcard. Ghi cleanup lỗi và ảnh hưởng. Chỉ dừng process/container/server do phiên chạy tạo hoặc đã được giao quản lý.

Thu stdout/stderr, exit code, kết quả runner và evidence phù hợp, không ghi secrets/cookies/token vào report/trace được chia sẻ. So expected với actual; test chạy mà không có assertion/kiểm chứng có ý nghĩa không được gọi là đạt yêu cầu. Screenshot đơn lẻ không chứng minh các tương tác hoặc backend đúng.

## Lỗi và thay đổi sau test

Phân loại nguyên nhân có căn cứ: sản phẩm, test/oracle, dữ liệu, cấu hình, môi trường hoặc đầu vào thiết kế; chưa rõ thì ghi giả thuyết và cách kiểm chứng. Không mặc định mọi FAIL là bug sản phẩm, cũng không tự sửa expected result theo hành vi sai của code.

Nếu được giao sửa test, giữ truy vết và version suite; nếu được giao sửa sản phẩm trong phạm vi design đã duyệt, cập nhật Coding và vô hiệu hóa các phê duyệt bị ảnh hưởng. Có thể chạy lại test để chứng minh bản sửa nhưng không tiếp tục luồng qua cổng sớm nhất cần duyệt lại. Đổi nghiệp vụ/thiết kế phải quay lại tài liệu tương ứng, không sửa lén baseline trong test. Run-only/review-only không tự thực hiện các sửa này.

Tệp test/fixture mới thuộc stage test có thể có suite snapshot riêng nếu không đổi artifact đầu vào đã được duyệt. Nếu sửa một tệp đã nằm trong manifest Coding hoặc cổng trước, snapshot đó không còn khớp dù thay đổi chỉ ở test; phải xử lý phiên bản/tác động/duyệt lại theo quy tắc chung, không sửa checksum để giữ nhãn approved. Test setup đổi dependency/config tác động sản phẩm cần đánh giá Coding tương ứng. Không dùng bằng chứng của suite cũ để kết luận suite mới được kiểm chứng.

## Review, báo cáo và chuyển bước

Đối chiếu baseline/truy vết, chất lượng oracle, giới hạn mock, dữ liệu/môi trường, kết quả thô và tổng hợp, lỗi, cleanup và phần chưa chạy. Lưu test code tại vị trí repo; hồ sơ/report/model evidence theo stage và version đã thống nhất. Các mẫu dùng chung tại assets/test-plan-template.md, test-cases-template.csv, test-report-template.md, defect-report-template.md thuộc software-lifecycle.

Mọi check bắt buộc có evidence thực và không còn điểm chặn mới awaiting_approval. Ngoại lệ chỉ khi có xác nhận rõ theo quy tắc chung, giữ nguyên trạng thái test không đạt/chưa chạy, không đổi thành PASS. AI không tự duyệt kết quả. single_stage dừng sau stage; pipeline do software-lifecycle chuyển bước sau câu duyệt hợp lệ. System Test đã duyệt chưa đồng nghĩa khách hàng nghiệm thu UAT.

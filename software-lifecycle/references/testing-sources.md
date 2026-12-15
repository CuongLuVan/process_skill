# Nguồn cho Unit / Integration / System Test

Đối chiếu 2026-12-15. Nhánh main/stable có thể thay đổi, không phải snapshot khóa commit. Hướng dẫn và mẫu được viết mới cho quy trình trong repo này, không nhúng helper/script/test code hoặc sao chép nguyên biểu mẫu nguồn.

## GitHub skills đã đọc

- [obra/superpowers — test-driven-development](https://github.com/obra/superpowers/blob/main/skills/test-driven-development/SKILL.md) và [verification-before-completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md): test cần kiểm hành vi và kết luận cần bằng chứng chạy. Điều chỉnh: TDD theo chính sách dự án, không bắt hoàn tác mã sản phẩm hoặc vượt cổng Coding để diễn lại RED-GREEN; không coi test trong Coding là đã duyệt Unit Test. Nguồn Superpowers công bố MIT.
- [wshobson/agents — python-testing-patterns](https://github.com/wshobson/agents/blob/main/plugins/python-development/skills/python-testing-patterns/SKILL.md): bố cục Arrange/Act/Assert, fixture, cô lập và parameterization khi liên quan. Điều chỉnh: không ép mọi stack dùng pytest hoặc tự đặt ngưỡng coverage theo ví dụ.
- [anthropics/skills — webapp-testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md): quan sát trạng thái trang và thu evidence trước/sau tương tác. Điều chỉnh: không sao chép helper hoặc ép Python/Playwright, fixed sleep hay networkidle cho mọi app. Điều kiện chờ dựa trên hành vi và readiness thực; giấy phép cụ thể của skill nguồn nằm tại LICENSE.txt ở repository đó, không đóng gói lại nội dung/helper nguồn.

## Tài liệu primary đã đọc

- [ISTQB CTFL](https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/): tham khảo phân biệt cấp/loại kiểm thử, thiết kế test, quản lý cấu hình và defect/report theo bối cảnh. Không tuyên bố bộ skill hoặc người dùng được chứng nhận ISTQB.
- [pytest fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html): setup/teardown và dữ liệu độc lập cho dự án Python khi phù hợp; không bắt cài plugin.
- [Testcontainers guide](https://testcontainers.com/guides/getting-started-with-testcontainers-for-java/): ví dụ kiểm thử với dependency thật trong môi trường cô lập. Áp dụng ý tưởng tương ứng stack có sẵn; không tự cài Docker/Testcontainers hoặc tải image khi chưa đủ công cụ/quyền.
- [Pact documentation](https://docs.pact.io/): phân biệt consumer/provider contract với chỉ kiểm schema. Không coi contract test là bằng chứng mọi giao tiếp/môi trường hoặc nghiệp vụ end-to-end đã đạt.
- [Playwright best practices](https://playwright.dev/docs/best-practices): kiểm hành vi nhìn thấy bởi người dùng, cô lập trạng thái và chọn tương tác ổn định. Mock bên thứ ba cần ghi giới hạn; không dùng mock để khẳng định tích hợp thực đã được kiểm chứng.

## Phần được giữ theo yêu cầu người dùng

Mọi test stage kế thừa Requirement, Specification, Architecture và Detail Design đã duyệt, cùng code/các cổng trước hợp lệ. Phân biệt test design/implementation/execution/report/approval; kết quả mock và code coverage có giới hạn; run history và baseline không bị thay thế bằng một trạng thái xanh. Dùng cùng SKILL.md cho Codex/Claude Code, không nhập plugin/hook hoặc tự tạo dự án khác. Không áp giấy phép nguồn lên dữ liệu/mã riêng khách hàng hoặc tuyên bố tác giả nguồn chứng thực bộ này.

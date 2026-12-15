# Nguồn cho UAT và Handover

Đối chiếu ngày 2026-12-15. URL main có thể thay đổi; không phải snapshot khóa commit. Hướng dẫn/mẫu trong bộ skill này được viết mới cho repo hiện tại, không nhúng code/helper hay sao chép nguyên văn biểu mẫu nguồn.

## GitHub skills

- [Ovid — UAT skill trên GitHub Gist](https://gist.github.com/Ovid/e456ec12b9255068ca4d9f9eda345683): tham khảo kế hoạch theo hành vi người dùng, expected/actual, evidence và retest theo phạm vi ảnh hưởng. Điều chỉnh: lấy Requirement/Spec đã duyệt làm nguồn nghiệp vụ, không suy ý định từ diff đơn thuần; không ép Chrome/port 5173, gọi skill fix khác hoặc tự coi AI test là xác nhận khách hàng. Không suy ra quyền sao chép/tái cấp phép từ việc gist công khai; không nhập code/văn bản mẫu nguồn.
- [BigLeverVentures/project-handoff-skill](https://github.com/BigLeverVentures/project-handoff-skill/blob/main/SKILL.md): tham khảo kiểm kê evidence và tài liệu để người nhận hiểu, chạy và duy trì công việc; đánh dấu phần không kiểm tra thay vì bỏ qua im lặng. Điều chỉnh: dùng tài liệu hiện có và manifest theo lifecycle, không tự ghi README/AGENTS, thu chat hoặc thay comment convention. Nguồn SKILL.md ghi MIT; không đóng gói lại nội dung nguồn.

## Tài liệu primary

- [ISTQB Acceptance Testing](https://istqb.org/certifications/certified-tester-acceptance-testing/): đối chiếu tiêu chí nghiệp vụ, phối hợp business/product owner và tester, test design và chấp nhận sản phẩm. Không tuyên bố skill/người dùng được chứng nhận ISTQB.
- [Google SRE — Production Services Best Practices](https://sre.google/sre-book/service-best-practices/): tham khảo kiểm tra cấu hình, khả năng quan sát và tính thận trọng của thay đổi vận hành. Chỉ thêm tài liệu/runbook thuộc scope bàn giao, không biến bàn giao thành quyền rollout hoặc auto rollback production.
- [Diátaxis](https://diataxis.fr/), Daniele Procida: phân biệt nhu cầu học, làm theo nhiệm vụ, tra cứu và hiểu lý do khi tổ chức tài liệu người nhận. Không ép mọi gói có đủ mọi loại tài liệu hoặc sao chép template nguồn.

## Điều chỉnh theo quy trình người dùng

UAT kế thừa Requirement/Specification/Architecture/Detail Design/Coding/Unit/Integration/System đã duyệt còn hiệu lực; Handover kế thừa thêm nghiệm thu UAT. Kết quả test, quyết định nghiệp vụ, receipt bàn giao, approval giai đoạn và quyền go-live là các điều riêng. Mẫu không là bằng chứng; AI không ký thay hoặc tự completed. Chọn cơ chế ghi nhận thuận tiện từ nguồn xác nhận thực, không bịa yêu cầu ký pháp lý hoặc thêm phê duyệt trùng lặp. Dùng chung Codex/Claude Code, version/manifest/approval log hiện có. Không áp giấy phép nguồn lên code/hồ sơ khách hàng hoặc tuyên bố tác giả nguồn chứng thực bộ này.

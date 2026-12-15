# Nguồn cho software-coding

Đối chiếu ngày 2026-12-15 theo yêu cầu người dùng. Nguồn main có thể thay đổi, không phải snapshot khóa commit. Hướng dẫn/mẫu được viết mới cho bộ skill hiện tại, không nhúng code, hooks hoặc sao chép nguyên văn workflow nguồn.

## GitHub Agent Skills

- [obra/superpowers — executing-plans](https://github.com/obra/superpowers/blob/main/skills/executing-plans/SKILL.md): đọc và kiểm tra kế hoạch trước khi thực hiện, xử lý công việc theo phụ thuộc và báo điểm chặn. Điều chỉnh: dùng kế hoạch/hồ sơ hiện có, không ép worktree, subagent, quy trình Git hay cổng duyệt mới cho từng thao tác nhỏ.
- [verification-before-completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md): kết luận dựa trên bằng chứng kiểm tra, không dùng lint để tuyên bố build/test đã đạt. Điều chỉnh: chọn kiểm tra phù hợp với thay đổi, không chạy lại vô ích hoặc coi việc thực thi check là phê duyệt khách hàng.
- [systematic-debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md): tái hiện, điều tra nguyên nhân và kiểm chứng bản sửa. Không nhập lệnh debug có thể lộ dữ liệu/bí mật hoặc ngưỡng thử lại cố định của nguồn. Superpowers công bố [MIT](https://github.com/obra/superpowers/blob/main/LICENSE), Jesse Vincent và cộng tác viên.
- [github/spec-kit — implement](https://github.com/github/spec-kit/blob/main/templates/commands/implement.md): đọc đầu vào triển khai, xem trạng thái các điều kiện tiên quyết và thứ tự công việc. Điều chỉnh: kế thừa bốn baseline có phê duyệt thật, không bắt cài CLI, đổi cấu trúc repo, tạo branch/hooks hay tin checklist thay cho code/evidence. Nguồn công bố [MIT](https://github.com/github/spec-kit/blob/main/LICENSE), GitHub, Inc.

## Tài liệu primary

- [Google Engineering Practices — Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html): thay đổi tập trung, dễ hiểu/review; không sao chép ngưỡng số dòng hay ép mọi dự án cùng cách chia commit.
- [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html): review thiết kế, hành vi, độ phức tạp, test và tài liệu; dùng tiêu chuẩn repo hiện tại, không áp style sở thích như điểm chặn.
- [NIST Secure Software Development Framework](https://csrc.nist.gov/Projects/ssdf): cân nhắc bảo vệ phần mềm, giảm rủi ro lỗ hổng và xử lý nguyên nhân theo bối cảnh. Bộ này chỉ tham khảo thực hành tương ứng trong phạm vi Coding, không chứng nhận tuân thủ SSDF hoặc tự mở một dự án audit.

## Phần riêng của bộ skill này

Chuỗi Requirement → Specification → Architecture → Detail Design phải được duyệt và còn hiệu lực trước triển khai; diff/manifest, truy vết code, report, phiên bản và cổng Coding → Unit Test dùng quy tắc software-lifecycle hiện có. Coding có thể có test hỗ trợ thay đổi nhưng không thay phê duyệt giai đoạn Unit Test. Codex/Claude Code dùng cùng SKILL.md và cơ chế công cụ host, không cần cài các repository nguồn. Không tự áp giấy phép nguồn lên mã nguồn/hồ sơ riêng của khách hàng hoặc tuyên bố tác giả nguồn chứng thực bộ skill này.

# Nguồn tham khảo và điều chỉnh

Đối chiếu ngày 2026-12-14 theo yêu cầu người dùng. Các URL nhánh main có thể thay đổi; đây không phải một bản sao được khóa theo commit, không tuyên bố đồng bộ mọi cập nhật upstream.

## Requirements Engineering

- Tác giả/đơn vị xuất bản: seekdevcore và các cộng tác viên của [sk-requirements-engineering-theskill](https://github.com/seekdevcore/sk-requirements-engineering-theskill).
- Đã đọc [SKILL.md](https://github.com/seekdevcore/sk-requirements-engineering-theskill/blob/main/SKILL.md) và [Requirements Engineering Fundamentals](https://github.com/seekdevcore/sk-requirements-engineering-theskill/blob/main/references/01-fundamentos.md). Upstream ghi nhận tài liệu học phần IFPB ERS của Prof. Dr. Juliana Dantas Ribeiro Viana de Medeiros cùng các tài liệu nền tảng được liệt kê tại nguồn.
- Chọn lọc: khai thác/phân tích/xác nhận/quản lý thay đổi; stakeholder, FR/NFR, EARS tùy chọn, AC/backlog và truy vết.
- Điều chỉnh: diễn đạt tiếng Việt; giữ mã REQ/NFR và hồ sơ lifecycle hiện có; không ép đổi cấu trúc dự án, cài MCP, dùng OpenProject hoặc lập toàn bộ backlog trước Spec.
- [Giấy phép nguồn](https://github.com/seekdevcore/sk-requirements-engineering-theskill/blob/main/LICENSE): [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

SKILL.md của software-requirement, requirements-method.md, mẫu requirement-template.md và bản ghi nguồn này được cung cấp theo CC BY-SA 4.0 cho phần điều chỉnh phương pháp. Có thay đổi và diễn giải, không phải bản dịch nguyên văn hay sản phẩm được tác giả nguồn chứng thực. Thông báo này không tự áp giấy phép lên mã nguồn hoặc tài liệu riêng tư của dự án khách hàng. Các phần sẵn có khác của bộ skill không bị đổi giấy phép bởi bản ghi này.

## Superpowers

- [obra/superpowers](https://github.com/obra/superpowers), Jesse Vincent và cộng tác viên; [brainstorming/SKILL.md](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md).
- Chọn lọc ý tưởng: đọc bối cảnh trước khi hỏi, làm rõ mục tiêu và những quyết định còn mở, cân nhắc phương án có ý nghĩa, xác nhận trước khi triển khai.
- Điều chỉnh: chỉ làm rõ phương án/phạm vi nghiệp vụ trong Requirement; Architecture và Coding vẫn ở giai đoạn riêng. Không nhập hooks, lệnh plugin, quy tắc bắt buộc dùng agent hoặc cơ chế chuyển tự động sang writing-plans.
- [Giấy phép nguồn MIT](https://github.com/obra/superpowers/blob/main/LICENSE), Copyright (c) 2025 Jesse Vincent. Bộ skill này tham khảo phương pháp bằng diễn đạt riêng, không nhúng mã nguồn hoặc sao chép nguyên văn tài liệu của Superpowers.

## Tài liệu hỗ trợ nền tảng

- [OpenAI: Build skills](https://learn.chatgpt.com/docs/build-skills): SKILL.md, name/description, agents/openai.yaml và vị trí nạp skill Codex.
- [Claude Code: Extend Claude with skills](https://code.claude.com/docs/en/skills): SKILL.md và vị trí nạp skill, cách gọi /skill-name.

Không cần truy cập Internet lại cho mỗi lần làm Requirement; chỉ tra nguồn khi cần cập nhật phương pháp hoặc xác minh thông tin thực tế có thể thay đổi.

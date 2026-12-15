# Codex và Claude Code

Bộ 11 skill dùng cùng SKILL.md theo định dạng name/description và tham chiếu tương đối giữa các thư mục ngang cấp. Các hướng dẫn thực thi độc lập với nhà cung cấp mô hình. Phần Codex có agents/openai.yaml làm metadata tùy chọn; Claude Code thực hiện theo SKILL.md, không cần metadata đó.

| Nội dung | Codex CLI / IDE | Claude Code |
| --- | --- | --- |
| Thư mục trong dự án | .agents/skills/<skill-name>/ | .claude/skills/<skill-name>/ |
| Gọi Requirement sau khi nạp | $software-requirement | /software-requirement |
| Gọi Specification sau khi nạp | $software-specification | /software-specification |
| Gọi Coding sau khi nạp | $software-coding | /software-coding |
| Gọi Unit Test sau khi nạp | $software-unit-test | /software-unit-test |
| Gọi Integration Test sau khi nạp | $software-integration-test | /software-integration-test |
| Gọi System Test sau khi nạp | $software-system-test | /software-system-test |
| Gọi UAT sau khi nạp | $software-uat | /software-uat |
| Gọi Handover sau khi nạp | $software-handover | /software-handover |
| Gọi điều phối | $software-lifecycle | /software-lifecycle |
| Hỏi điều chưa biết | Công cụ hỏi đáp có sẵn hoặc câu hỏi trong chat | Công cụ hỏi đáp có sẵn hoặc câu hỏi trong chat |
| Đọc/ghi/chạy/hash | Công cụ file/shell có quyền hiện tại | Công cụ file/shell có quyền hiện tại |

Trong hướng dẫn dùng chung, “hỏi người dùng” là hành động theo ý nghĩa, không phải yêu cầu tên công cụ AskUserQuestion hay request_user_input. Nếu không có công cụ phù hợp, hỏi ngắn trong chat và tiếp tục phần độc lập. Dùng shell thực có; không ép Bash trên Windows. Nếu không thể lưu/hash/chạy test, nêu giới hạn thay vì bịa bằng chứng.

Không dùng biến thay thế riêng như $ARGUMENTS, không bắt buộc hooks, MCP, plugin Superpowers hoặc subagent. Mọi quyền truy cập vẫn do host quyết định. Hồ sơ state/approval và điểm dừng giống nhau trên cả hai host.

Các skill phụ thuộc nhau qua đường dẫn ngang cấp. Cài đủ cả bộ hoặc ít nhất skill giai đoạn và software-lifecycle nếu chỉ dùng một bước; để điều phối đủ quy trình phải có đủ 11 skill. Installer của bộ này liên kết đủ cả bộ để giữ đúng tham chiếu và dùng chung nguồn khi chỉnh sửa.

Hai host phải làm tuần tự trên cùng project_id. Không để Codex và Claude Code đồng thời ghi state, mã hoặc cùng một phiên bản đầu ra; trước khi đổi host, lưu xong hồ sơ rồi để host mới đọc/kiểm tra baseline. Skill không cung cấp cơ chế khóa hay hợp nhất hai phiên làm việc song song.

Định dạng tương thích không có nghĩa đã thực thi end-to-end trên mọi phiên bản host. Kiểm tra nạp skill trong môi trường thực; nếu không thấy, mở lại phiên và kiểm tra vị trí/quyền truy cập.

Nguồn chính thức đối chiếu 2026-12-14: [OpenAI](https://learn.chatgpt.com/docs/build-skills), [Claude Code](https://code.claude.com/docs/en/skills). Hỗ trợ ở đây nhắm tới Codex CLI/IDE và Claude Code; không tự cấu hình Claude Desktop/claude.ai hay cài MCP server.

## Excel và chuyển bước

Cả Codex và Claude Code đọc [progression-and-excel.md](progression-and-excel.md) và chạy scripts/export_excel_report.py bằng Python 3 standard library. Không cần pip hoặc Excel desktop. Dùng công cụ thực có để xác minh evidence/hash/quyền; exporter chỉ tạo đề xuất và XLSX, không tự cập nhật state hoặc gọi skill.

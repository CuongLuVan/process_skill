# Nguồn tham khảo cho software-specification

Đã đối chiếu ngày 2026-12-14 theo yêu cầu người dùng. Các URL main có thể thay đổi, không phải snapshot được khóa theo commit. Hướng dẫn và mẫu trong skill này được viết lại để phục vụ quy trình hiện có; không nhúng mã, script hay sao chép nguyên văn các mẫu nguồn.

## GitHub Spec Kit

- [Repository github/spec-kit](https://github.com/github/spec-kit).
- Đã đọc [README](https://github.com/github/spec-kit/blob/main/README.md), [spec-template](https://github.com/github/spec-kit/blob/main/templates/spec-template.md) và [specify command](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md).
- Chọn lọc: đặc tả trước triển khai, kịch bản người dùng, làm rõ điểm chưa biết, AC và tiêu chí thành công đo được.
- Điều chỉnh: dùng hồ sơ lifecycle và Requirement đã duyệt; không tạo cấu trúc specs/ mới, constitution mới, branch, hooks hoặc tự chuyển sang plan/tasks/implement. Giữ các giai đoạn Architecture/Detail Design riêng.
- [Giấy phép nguồn MIT](https://github.com/github/spec-kit/blob/main/LICENSE), Copyright GitHub, Inc.

## Spec-Driven Workflow

- [engineering/skills/spec-driven-workflow](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/skills/spec-driven-workflow), Alireza Rezvani và cộng tác viên.
- Đã đọc [SKILL.md](https://github.com/alirezarezvani/claude-skills/blob/main/engineering/skills/spec-driven-workflow/SKILL.md).
- Chọn lọc: diễn đạt nghĩa vụ rõ, liên kết yêu cầu và AC, rà soát NFR/biên/lỗi và phạm vi ngoài.
- Điều chỉnh: không bắt buộc API TypeScript/schema triển khai cho mọi Spec; không áp ngưỡng phần trăm mơ hồ hay quy tắc một AC tương ứng đúng một test. Không nhập script generator/validator/extractor hoặc tuyên bố đã chạy chúng.
- [Giấy phép nguồn MIT](https://github.com/alirezarezvani/claude-skills/blob/main/LICENSE), Copyright (c) 2025 Alireza Rezvani.

## CoreSourceAI Spec Writer

- [skills/spec-writer](https://github.com/coresource-ai/skills/tree/main/skills/spec-writer), CoreSourceAI và cộng tác viên.
- Đã đọc [SKILL.md](https://github.com/coresource-ai/skills/blob/main/skills/spec-writer/SKILL.md) và [README repository](https://github.com/coresource-ai/skills/blob/main/README.md).
- Chọn lọc: làm rõ mục tiêu/kết quả kiểm chứng được trước khi viết, giữ Spec gọn, thêm ràng buộc/rủi ro/câu hỏi khi liên quan, dùng cùng tài liệu cho nhiều agent.
- Điều chỉnh: vẫn cần baseline/truy vết/phê duyệt theo quy trình này, không coi hai heading là đủ cho mọi dự án. Lưu tài liệu theo hồ sơ đã thống nhất thay vì chỉ in stdout; không nhập phần kế hoạch implementation vào bước Spec.
- Repository công bố [Apache-2.0](https://github.com/coresource-ai/skills/blob/main/LICENSE); xem thêm [NOTICE](https://github.com/coresource-ai/skills/blob/main/NOTICE) tại nguồn. Không đóng gói lại mã/plugin/mẫu của repository.

## Phạm vi hỗ trợ

Giữ chuẩn SKILL.md/name/description chung, agents/openai.yaml chỉ là metadata Codex. Tái sử dụng [hướng dẫn host của bộ skill](../../software-lifecycle/references/host-compatibility.md); không cài ba công cụ nguồn hoặc yêu cầu kết nối mạng cho mỗi lần tạo Spec. Đây không phải sản phẩm được các tác giả nguồn chứng thực. Bản ghi nguồn này không đổi giấy phép của các phần sẵn có hoặc áp giấy phép nguồn lên dữ liệu riêng của khách hàng.

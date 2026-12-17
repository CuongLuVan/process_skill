# Hướng dẫn gọi chế độ Software Basic

**Basic là chế độ `workflow_mode=basic` của skill `software-lifecycle` hoặc `software-coding`.** Đây là tệp hướng dẫn sử dụng, không phải skill mới tên `software-basic`; không gọi `$software-basic` hoặc `/software-basic`.

Luồng thực hiện: **Ý tưởng → Làm rõ vừa đủ → Coding → AI chọn kiểm tra/test → Báo kết quả và Excel.**

Không yêu cầu viết tài liệu Requirement/Specification, Architecture hoặc Detail Design riêng. AI vẫn khảo sát repo, giữ coding convention, bảo mật và tương thích chức năng hiện có. AI tự quyết định có cần viết test mới và chọn kiểm tra nào phù hợp, ghi lý do cùng kết quả thực. Các kiểm tra bắt buộc của dự án vẫn phải được giữ.

## 1. Gọi trên Codex

Mở dự án cần triển khai trong Codex. Khi bộ skill đã được nạp, **dán câu sau vào chat Codex**, thay phần trong ngoặc vuông:

```text
$software-lifecycle Dùng workflow_mode=basic, execution_mode=pipeline để triển khai ý tưởng: [mô tả ý tưởng của bạn]. Làm rõ vừa đủ rồi coding trong dự án hiện tại. Không tạo tài liệu Requirement/Spec/Architecture/Detail Design riêng. AI tự quyết định test, báo lý do và kết quả thực, file thay đổi và rủi ro, xuất Excel. Có vấn đề cần tôi quyết định thì dừng. Không tự commit/push/deploy.
```

## 2. Gọi trên Claude Code

Mở Claude Code tại dự án đích. Khi bộ skill đã được nạp, **dán vào chat Claude Code**:

```text
/software-lifecycle Dùng workflow_mode=basic, execution_mode=pipeline để triển khai ý tưởng: [mô tả ý tưởng của bạn]. Làm rõ vừa đủ rồi coding trong dự án hiện tại. Không tạo tài liệu Requirement/Spec/Architecture/Detail Design riêng. AI tự quyết định test, báo lý do và kết quả thực, file thay đổi và rủi ro, xuất Excel. Có vấn đề cần tôi quyết định thì dừng. Không tự commit/push/deploy.
```

Hai câu trên là nội dung chat AI, **không phải lệnh PowerShell/terminal**.

## 3. Gọi trên OpenCode hoặc Gemini CLI

Sau khi host nhận diện bộ skill, **gửi trong chat của host**:

```text
Nạp skill software-lifecycle. Chạy workflow_mode=basic, execution_mode=pipeline cho ý tưởng: [mô tả ý tưởng của bạn]. Làm rõ vừa đủ rồi coding trong dự án hiện tại, không tạo tài liệu Requirement/Spec/Architecture/Detail Design riêng. AI tự quyết định test, báo lý do/kết quả thực, file thay đổi và rủi ro, xuất Excel. Có vấn đề cần tôi quyết định thì dừng. Không tự commit/push/deploy.
```

Không dùng cú pháp `$software-lifecycle` hoặc `/software-lifecycle` như một lệnh mặc định trên mọi host.

## 4. Gọi bằng đường dẫn khi chưa nạp skill

Nếu AI có quyền đọc bộ nguồn tại `D:/Cuong/quy_trinh`, **gửi trong chat AI**:

```text
Đọc D:/Cuong/quy_trinh/software-lifecycle/SKILL.md và các reference cần thiết. Dùng workflow_mode=basic, execution_mode=pipeline cho dự án đang mở. Ý tưởng: [mô tả ý tưởng của bạn]. Làm rõ vừa đủ rồi coding, không tạo tài liệu Requirement/Spec/Architecture/Detail Design riêng. AI tự quyết định test, báo lý do/kết quả thực, file thay đổi và rủi ro, xuất Excel. Có vấn đề cần tôi quyết định thì dừng. Không tự commit/push/deploy.
```

Thay đường dẫn nếu chuyển bộ skill sang nơi khác. Nếu AI không đọc được nguồn bên ngoài workspace, cần liên kết/sao chép bộ skill hoặc cung cấp context theo [hướng dẫn đa nền tảng](huong-dan-da-nen-tang.txt). Chỉ gửi một đường dẫn không đồng nghĩa AI đã đọc được tệp.

## 5. Gọi Coding trực tiếp với chế độ Basic

Khi muốn dùng thẳng skill Coding, **gửi trong chat**:

Codex:

```text
$software-coding Dùng workflow_mode=basic để triển khai ý tưởng: [mô tả ý tưởng]. Không yêu cầu tài liệu thiết kế riêng. AI tự chọn kiểm tra/test phù hợp, báo lý do/kết quả thực và Excel. Chỉ xử lý phạm vi được yêu cầu, có vấn đề cần tôi quyết định thì dừng.
```

Claude Code:

```text
/software-coding Dùng workflow_mode=basic để triển khai ý tưởng: [mô tả ý tưởng]. Không yêu cầu tài liệu thiết kế riêng. AI tự chọn kiểm tra/test phù hợp, báo lý do/kết quả thực và Excel. Chỉ xử lý phạm vi được yêu cầu, có vấn đề cần tôi quyết định thì dừng.
```

Gọi trực tiếp Coding mặc định xử lý một stage (`single_stage`), không gọi các bước khác.

## 6. Aider, Ollama và IDE AI khác

Với Aider, tạo context bằng **lệnh terminal**:

```text
python "D:/Cuong/quy_trinh/scripts/build_host_context.py" --skill software-coding --output "D:/Cuong/quy_trinh/dist/contexts/software-coding.md" --replace
```

Sau đó, từ terminal tại **dự án đích**, khởi động Aider với context:

```text
aider --no-auto-commits --no-dirty-commits --no-gitignore --read "D:/Cuong/quy_trinh/dist/contexts/software-coding.md"
```

Nếu dự án chưa có Git và không muốn khởi tạo Git, thêm `--no-git`. Nạp code/đầu vào cần thiết theo phạm vi thực; xem hướng dẫn đa nền tảng để phân biệt tệp chỉ đọc với tệp được phép sửa.

**Gửi trong chat Aider**:

```text
Áp dụng context software-coding vừa nạp với workflow_mode=basic. Ý tưởng: [mô tả ý tưởng]. Làm rõ vừa đủ rồi coding trong repo này, không tạo tài liệu thiết kế riêng. AI tự quyết định test và báo lý do/kết quả thực, file đã đổi, rủi ro và Excel. Có vấn đề cần tôi quyết định thì dừng; không tự commit/push/deploy.
```

- **Ollama qua Aider:** dùng cùng context và prompt; thêm `--model ollama_chat/MODEL_DA_CO` khi khởi động Aider, thay `MODEL_DA_CO` bằng ID model đã được cấu hình thực tế.
- **Ollama qua OpenCode:** dùng prompt ở mục 3 sau khi backend đã được thiết lập.
- **GitHub Copilot/Cursor/IDE AI khác:** cho agent đọc nguồn ở mục 4 hoặc context Coding, rồi yêu cầu `workflow_mode=basic` trong chat.

Ollama chat hoặc AI thiếu quyền file/shell chỉ soạn/review phần được cung cấp; không tự chạy repo, test, hash hoặc xuất Excel thật. Phần cần công cụ phải được báo thiếu, không giả kết quả.

## 7. Ví dụ ý tưởng hoàn chỉnh

Ví dụ **gửi trong chat Codex**, sau khi nạp skill:

```text
$software-lifecycle Dùng workflow_mode=basic cho ý tưởng sau:

Tạo ứng dụng quản lý công việc cá nhân trong dự án hiện tại.
- Thêm, sửa và xóa công việc.
- Mỗi việc có tiêu đề, mô tả, hạn hoàn thành và trạng thái.
- Lọc theo trạng thái và tìm theo tiêu đề.
- Dữ liệu vẫn còn sau khi mở lại ứng dụng.
- Ưu tiên stack, kiến trúc và convention đang có của repo.

Làm rõ vừa đủ rồi coding, không viết tài liệu Requirement/Spec/Architecture/Detail Design riêng. AI tự quyết định test phù hợp và báo lý do/kết quả thực. Báo file đã đổi, cách chạy, rủi ro và Excel. Có vấn đề cần tôi quyết định thì dừng; không tự commit/push/deploy.
```

Trên Claude Code thay `$software-lifecycle` bằng `/software-lifecycle`; trên OpenCode/Gemini CLI thay bằng “Nạp skill software-lifecycle”. Đây chỉ là ví dụ câu gọi, không khởi tạo dự án cho tới khi người dùng gửi yêu cầu triển khai thực tế.

## 8. Tiếp tục hoặc sửa sau khi chạy

**Tiếp tục sau khi đã trả lời câu hỏi/giải quyết điểm chặn:**

```text
Tiếp tục dự án [project_id/đường dẫn] với workflow_mode=basic từ trạng thái hiện tại. Đọc lại hồ sơ, kiểm tra code và vấn đề còn mở trước khi làm. Không tạo bộ tài liệu thiết kế hoặc chuyển sang full.
```

**Sửa riêng một chức năng:**

```text
Dùng software-coding với workflow_mode=basic, execution_mode=single_stage. Chỉ sửa [nội dung] trong dự án [đường dẫn]. Giữ thay đổi khác, tự chọn kiểm tra/test phù hợp, báo kết quả và Excel; không mở rộng phạm vi.
```

Không chỉ định mode thì quy trình vẫn mặc định `full`. Basic kết thúc ở phạm vi Coding; không tự gọi các stage Unit/Integration/System Test, UAT hoặc Handover riêng, không tuyên bố đã nghiệm thu hay triển khai production. Có vấn đề chưa xử lý thì vẫn dừng và report theo policy hiện có.

## Tài liệu liên quan

- [Quy tắc vận hành Basic](software-lifecycle/references/basic-workflow.md)
- [Skill điều phối](software-lifecycle/SKILL.md)
- [Skill Coding](software-coding/SKILL.md)
- [Hướng dẫn Codex/Claude và các host khác](huong-dan-codex-claude.txt)
- [Hướng dẫn đa nền tảng](huong-dan-da-nen-tang.txt)

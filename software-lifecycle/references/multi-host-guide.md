# Hướng dẫn bộ 11 skill đa nền tảng

Ngoài full 10 stage, cùng 11 skill có [chế độ basic từ ý tưởng đến Coding](basic-workflow.md): không tạo Architecture/Detail Design hoặc tài liệu Requirement/Spec riêng; AI tự chọn test, vẫn báo evidence/Excel. Gọi lifecycle hoặc coding với workflow_mode=basic, không cần cài skill thứ 12. Cùng chế độ này dùng được trên mọi host/adapter bên dưới khi có công cụ cần thiết.

## Bộ skill dùng chung

Dùng một nguồn cho Codex/Claude Code/OpenCode/Gemini CLI và adapter tệp/prompt cho Aider, Ollama qua agent, GitHub Copilot/Cursor hoặc AI nhận Markdown. Tên host cũ trong chỉ dẫn chuyên môn không giới hạn phương pháp cho riêng hãng đó. Mọi host phải thực hiện đúng phạm vi/quyền và bằng chứng thực.

| Skill | Công việc / baseline kế thừa |
| --- | --- |
| software-lifecycle | Điều phối 10 stage, state/log/truy vết/issue/version/Excel và cổng chuyển bước |
| software-requirement | Thu thập, phân tích, viết/review và report yêu cầu khách hàng từ nguồn thật |
| software-specification | Đặc tả hành vi, AC, dữ liệu, biên/lỗi và NFR từ Requirement đã duyệt |
| software-architecture | Kiến trúc/ADR/phụ thuộc/chất lượng từ Requirement + Spec đã duyệt; hybrid report/sơ đồ tương tác, SE-01…SE-10 |
| software-detail-design | Module/API/schema/thuật toán/DI/test intent từ Requirement + Spec + Architecture đã duyệt; hybrid report/sơ đồ, SE-01…SE-10 |
| software-coding | Code/config/migration/docs theo scope từ Requirement + Spec + cả hai Design đã duyệt; kiểm chứng/test/lint/static analysis, SE-01…SE-10 |
| software-unit-test | Unit Test/evidence/report, kế thừa chuỗi đến Coding đã duyệt |
| software-integration-test | Kiểm boundary tích hợp thật, kế thừa chuỗi đến Unit Test đã duyệt |
| software-system-test | System/E2E/regression/NFR theo scope, kế thừa chuỗi đến Integration Test đã duyệt |
| software-uat | Test nghiệp vụ/evidence và nghiệm thu thật của người có quyền, kế thừa chuỗi đến System Test đã duyệt |
| software-handover | Inventory/docs/receipt và chấp nhận bàn giao thật, kế thừa thêm UAT; không tự deploy |

Gọi trực tiếp skill mặc định single_stage. Pipeline do software-lifecycle điều phối; bước kỹ thuật sạch được policy_auto theo ủy quyền thực đã ghi, mọi issue/câu hỏi/check cần thiết chưa đạt hoặc Excel chưa xuất được đều dừng. UAT/Handover cần human evidence thật. Không hứa chạy nền sau khi phiên kết thúc.

## Installer native

Từ thư mục bộ skill, Python 3.9+, thay placeholder dự án bằng đường dẫn thật:

```text
python scripts/install_skills.py --project "D:/duong-dan/du-an" --host opencode
python scripts/install_skills.py --project "D:/duong-dan/du-an" --host opencode --apply
python scripts/install_skills.py --project "D:/duong-dan/du-an" --host gemini --apply
```

Không có --apply thì chỉ preview. codex → .agents/skills; claude → .claude/skills; opencode → .opencode/skills; gemini → .gemini/skills; both vẫn chỉ Codex + Claude; all → bốn vị trí. Windows junction/Linux-macOS symlink trỏ cùng nguồn, không tải host/model, sửa config hoặc ghi đè xung đột. Không tự ghi .aider.conf.yml/opencode.json/GEMINI.md/AGENTS.md. Giữ đủ 11 thư mục ngang cấp và vị trí nguồn ổn định.

OpenCode/Gemini CLI cũng đọc .agents/skills theo tài liệu hiện tại; nếu nguồn đã được nhận diện thì không cần liên kết thêm. Tránh nhiều bản khác nội dung cùng ID; --host all tạo cùng nguồn tại bốn vị trí, không tạo bốn bản chỉnh sửa riêng. Khi host chọn sai nguồn, kiểm tra discovery/precedence và đường dẫn thực, không tự xóa skill hiện có.

Codex gọi `$software-coding`, Claude Code gọi `/software-coding`. OpenCode: “Nạp skill software-coding và thực hiện […]”. Gemini CLI: `/skills list`, `/skills reload` khi cần rồi yêu cầu dùng skill theo tên. Không gán slash command riêng của host này cho host khác. Đến stage nào nạp chỉ dẫn stage đó.

## Adapter context: Aider, IDE và chat

Sinh context một skill, gồm SKILL.md cùng reference/template Markdown cần thiết:

```text
python scripts/build_host_context.py --skill software-coding --output "dist/contexts/software-coding.md"
python scripts/build_host_context.py --skill software-lifecycle --output "dist/contexts/software-lifecycle.md"
```

Script không gọi AI, chạy test/helper, đọc dự án khách hàng, cập nhật state/approval hay cài host. Không ghi đè mặc định; --replace chỉ làm mới context đã sinh, không được xuất vào nguồn skill. Context ghi source path của từng phần; đường dẫn tương đối tính từ source đó. Sau sửa nguồn phải sinh lại. JSON/CSV/HTML/JS/Python và project code/baseline/evidence không được nhúng: phải đọc hoặc cung cấp riêng khi cần. Bundle lifecycle không nhúng SKILL.md của 10 stage khác; đến bước mới nạp stage/context tương ứng.

Aider: khởi động trong dự án đích và dùng đường dẫn context thật, ví dụ nguồn bộ skill ở D:/Cuong/quy_trinh:

```text
aider --no-auto-commits --no-dirty-commits --no-gitignore --read "D:/Cuong/quy_trinh/dist/contexts/software-coding.md"
```

Nếu repo chưa có Git và không muốn khởi tạo, thêm --no-git. Chọn provider/model theo cấu hình thực, không bịa ID/API key. Dùng `/read <path>` để nạp thêm baseline/ref/template/data cần thiết, `/add <path>` cho file code/output được phép sửa. Tệp read-only không tự trở thành editable; repo map không chứng minh đã đọc nội dung. Không tự thêm mọi file trong repo vào phạm vi sửa.

Khi cần hash/test/XLSX, thực thi lệnh được phép hoặc để người dùng `/run <command>` và đưa log/exit code/revision thật vào context. Model không mặc nhiên thực thi helper chỉ vì thấy tên tệp. Nếu không chạy được, báo BLOCKED/NOT_RUN và điều kiện mở chặn. Không tuyên bố pipeline đã chạy tự động khi còn cần người dùng nạp tệp/chạy lệnh. Đến stage tiếp thì nạp context stage đó cùng baseline hợp lệ; nếu thiếu context thì lưu checkpoint và dừng phần phụ thuộc.

GitHub Copilot, Cursor, IDE AI khác: agent có công cụ đọc file context hoặc SKILL.md + refs theo đường dẫn trong workspace; nếu chỉ chat thì đính kèm/cung cấp nội dung cần thiết và kiểm tra nó có trong context. Bộ này hỗ trợ adapter tệp/prompt, không tự cài cấu hình/discovery riêng hoặc khẳng định mọi phiên bản IDE có cùng syntax/công cụ.

## Ollama qua agent

Ollama là lựa chọn model backend trong hướng dẫn này. Kết hợp OpenCode/Aider hoặc host có file/shell để thực thi workflow. Không coi `ollama run` chat riêng là runner tự đọc repo/chạy test/ghi approval.

Sau khi người dùng đã cài/chọn cấu hình host và Ollama phù hợp, tài liệu Ollama cung cấp:

```text
ollama launch opencode
```

Lệnh có thể cấu hình/khởi chạy host; người dùng chủ động thiết lập môi trường, installer skill không gọi nó. Nạp skill OpenCode như trên. Chọn model hỗ trợ công cụ/context đáp ứng host theo [tài liệu Ollama/OpenCode](https://docs.ollama.com/integrations/opencode), không mặc định mọi model chạy được. Không tự pull model, đổi context/server/endpoint hoặc lưu credentials chỉ vì dùng skill.

Aider với model đã có trên Ollama, thay MODEL_DA_CO bằng ID thực:

```text
aider --model ollama_chat/MODEL_DA_CO --no-auto-commits --no-dirty-commits --no-gitignore --read "D:/Cuong/quy_trinh/dist/contexts/software-coding.md"
```

Context vượt khả năng model thì thu hẹp đúng stage/phần liên quan và lưu checkpoint, không bỏ evidence/approval. Backend có thể local/cloud tùy cấu hình thực, không mặc định dữ liệu ở lại máy vì có tên Ollama.

Với Ollama chat hoặc AI chat không có công cụ: context + đầu vào thật cho phép soạn/review/phân tích. Phần cần repo/hash/test/XLSX bị chặn đến khi có runner/người dùng cung cấp evidence thật; bảng/CSV trong chat không thay file Excel .xlsx đã xuất và kiểm tra.

## Prompt và chuyển host

```text
Đọc software-lifecycle/SKILL.md hoặc context của skill từ bộ nguồn hiện tại.
Dự án: [path/project_id thật]. Đầu vào: [nguồn thực].
Chạy pipeline stop_on_issue trong scope đã cho phép: bước sạch thì tiếp tục,
có issue/câu hỏi/cần xác nhận hoặc thiếu evidence/công cụ thì dừng bước hiện tại.
Mọi stage/run phải có Excel thật; giữ baseline/version/log và tiêu chuẩn kỹ thuật.
UAT/Handover cần xác nhận người có thẩm quyền. Không tự commit/push/deploy.
Chỉ báo hành động và kết quả thực sự đã thực hiện.
```

Sửa riêng: “Chỉ sửa/chạy lại [stage], execution_mode=single_stage; giữ bản cũ, đánh giá tác động, không chuyển bước.” Prompt không phải bằng chứng đã chạy dự án.

Một host ghi một dự án tại một thời điểm. Trước đổi host, lưu output/state/log/manifest/issues/report và điểm dừng; host mới đọc lại scope, policy/ủy quyền, current_stage, version/candidate/input_baselines, approval evidence/hash và reporting hold. Không dựng state riêng theo hãng, tự phục hồi approval từ chat hoặc chạy hai host đồng thời.

## Nguồn và kiểm chứng

Đối chiếu 2026-12-16: [OpenCode skills](https://opencode.ai/docs/skills/), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/), [Aider conventions](https://aider.chat/docs/usage/conventions.html), [Aider options](https://aider.chat/docs/config/options.html), [Aider commands](https://aider.chat/docs/usage/commands.html), [Aider Ollama](https://aider.chat/docs/llms/ollama.html), [Ollama OpenCode](https://docs.ollama.com/integrations/opencode).

Kiểm thử helper/định dạng không chứng minh end-to-end trên mọi host/model. Kiểm tra discovery/context/quyền và một giai đoạn có evidence tại môi trường thật trước khi dùng cả pipeline. Skill là hướng dẫn AI, không phải scheduler hay chứng nhận chất lượng. Không tự cài/nâng host/model để thực hiện việc chỉ sửa bộ skill.

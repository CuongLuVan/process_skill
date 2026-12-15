# Nguồn cho Architecture Design và Detail Design

Đối chiếu 2026-12-14. Chỉ tham khảo phương pháp và viết hướng dẫn/mã viewer riêng cho repo này, không nhúng script hoặc sao chép nguyên mẫu nguồn. URL main/latest có thể thay đổi, không phải snapshot khóa commit.

- [wshobson/agents — architecture-patterns](https://github.com/wshobson/agents/blob/main/plugins/backend-development/skills/architecture-patterns/SKILL.md): cân nhắc ranh giới module, hướng phụ thuộc, ports/adapters và bounded contexts. Không ép áp dụng Clean/Hexagonal/DDD hoặc tạo microservice khi không có lý do từ yêu cầu. Không nhập test/code mẫu của nguồn.
- [C4 model — Diagrams](https://c4model.com/diagrams), Simon Brown: phân biệt context/container/component với các view hỗ trợ; chọn mức có giá trị thay vì bắt vẽ đủ mọi tầng. Website ghi CC BY 4.0; bộ này không sao chép hình ảnh/ký pháp mẫu.
- [arc42 overview](https://arc42.org/overview/) và [Quality Requirements](https://docs.arc42.org/section-10/), Peter Hruschka/Gernot Starke: dùng góc nhìn cấu trúc/runtime/deployment, rủi ro và quality scenario đo được làm danh sách cân nhắc. Không sao chép bố cục đầy đủ hay biểu mẫu nguồn; không bắt đủ 12 phần. Nguồn ghi CC BY-SA 4.0.
- [MADR](https://adr.github.io/madr/), cộng đồng adr/madr: ghi một quyết định, bối cảnh, phương án, lý do và hệ quả; dùng ADR của dự án nếu đã có. Nguồn công bố MIT OR CC0; không sao chép nguyên template.
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html), OpenAPI Initiative/Linux Foundation: đặc tả HTTP API khi dự án thực sự dùng HTTP; chọn phiên bản tương thích toolchain đã duyệt, không tự nâng theo latest. Tham chiếu cấu trúc hợp đồng, không coi viewer/JSON graph là validator OpenAPI.

Skill nguồn trên GitHub chỉ là tham khảo, không phải căn cứ tự cấp quyền hoặc thay cổng duyệt. Các phần thiết kế được viết mới cho các yêu cầu của người dùng: baseline đã duyệt, hybrid report, chỉnh JSON + trực quan, báo cáo vấn đề và cùng nguồn Codex/Claude Code. Không tuyên bố các tác giả nguồn chứng thực bộ skill này hoặc áp giấy phép nguồn lên hồ sơ/mã riêng của khách hàng.

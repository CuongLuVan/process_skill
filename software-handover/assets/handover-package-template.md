# Gói bàn giao — phạm vi thực

> Mẫu chưa điền. Chỉ liệt kê artifact thật đã kiểm tra; không coi gói dự thảo là người nhận đã duyệt.

## Metadata và phạm vi

project_id; stage=handover; version/status; nguồn skill thực dùng; phạm vi bàn giao, người/đơn vị nhận nếu đã biết; ngoài phạm vi và phương thức nhận đã thống nhất.

## Baseline và candidate

| Stage | Version/candidate | Manifest/hash thực | Approval event đối chiếu | Input chain khớp/còn hiệu lực? |
| --- | --- | --- | --- | --- |

Requirement/Spec/Architecture/Detail Design/Coding/Unit/Integration/System/UAT. Ghi quyết định nghiệm thu UAT, phạm vi và điều kiện liên quan. Không dùng build khác với bản được chấp nhận.

## Inventory và kiểm tra gói

Đường dẫn inventory thực; artifact/code revision/build/config mẫu/dependency/migration/tài liệu/evidence trong scope. Ghi phần checked_present/checked_missing/inaccessible/not_checked/not_applicable kèm lý do. Manifest không chứa state/log sống, chính nó hoặc approval event tương lai tạo vòng tự hash.

## Hướng dẫn tiếp nhận

Liên kết quick start, how-to/reference/giải thích quyết định theo nhu cầu, bước build/chạy và kiểm tra, vận hành/troubleshooting khi thuộc scope. Lệnh đã kiểm chứng có evidence; lệnh chưa chạy phải ghi giới hạn. Không ghi giá trị secrets/credential vào gói.

## Lỗi còn tồn, điều kiện và hỗ trợ

Issue/known limitation; kết quả test nguyên trạng; ngoại lệ UAT; công việc còn theo dõi; chủ thể/trách nhiệm/hạn/SLA chỉ khi thật sự đã thống nhất. Chưa biết thì ghi chưa xác nhận, không tự cam kết.

## Review và trình bàn giao

Report vấn đề/điểm chặn, receipt dự thảo, vị trí gói/manifest đúng bản. Chờ người có quyền duyệt đúng version trước completed. Không tự upload, gửi tài liệu ra ngoài, chuyển quyền dịch vụ hoặc deploy.

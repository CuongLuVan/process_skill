# Kế hoạch UAT — phạm vi thực

> Mẫu chưa điền. Đây là kế hoạch, không phải bằng chứng thực hiện hoặc quyết định nghiệm thu.

## Metadata và baseline

project_id; stage=uat; version/status; chế độ plan/assist-execution/collect-results/review-only/rerun; nguồn skill thực dùng.

| Stage | Version | Manifest/hash thực | Approval event đối chiếu | Candidate/input chain khớp? | Còn hiệu lực? |
| --- | --- | --- | --- | --- | --- |

Requirement/Specification/Architecture/Detail Design/Coding/Unit/Integration/System và candidate UAT thực. Ghi điểm chặn nếu thiếu bằng chứng.

## Mục tiêu nghiệp vụ và phạm vi

Nhu cầu/vai trò sử dụng, trong/ngoài phạm vi, REQ/SPEC/AC/NFR liên quan; tiêu chí vào/ra và phần phải được người dùng xác nhận. Không thay đổi tiêu chí gốc để phù hợp code hiện tại.

## Người tham gia và quyền quyết định

| Vai trò | Tên/nguồn nếu thật sự biết | Phạm vi thực hiện | Quyền chấp nhận đã xác nhận ở đâu? |
| --- | --- | --- | --- |

AI hỗ trợ thực thi không tự là người có quyền ký nghiệm thu. Không tự mời, gửi email hoặc giao trách nhiệm ngoài phạm vi.

## Môi trường, dữ liệu và thực hiện

Candidate/build/config, URL hoặc entrypoint thực, role/account test, dữ liệu không nhạy cảm, readiness, quyền thao tác và cleanup tài nguyên test; thời gian thực hiện chỉ ghi nếu đã thống nhất. Thao tác có tác động bên ngoài phải có scope/quyền phù hợp.

## Kịch bản, evidence và xử lý vấn đề

Danh mục UAT ID; expected và bằng chứng cần thu; actual/status chưa điền trước chạy. Cách ghi nguồn người thực hiện, lỗi, retest và phạm vi regression. Điểm chặn/điều kiện còn mở và mẫu report/biên bản dự thảo sẽ dùng.

# Báo cáo kiểm thử — stage thực

> Mẫu chưa điền, không phải kết quả. PASS/FAIL/BLOCKED/NOT_RUN chỉ theo evidence thực. Bảng trống không có nghĩa không có lỗi.

## Metadata và baseline

project_id nếu có; stage; report version; run-id; suite/filter/hash; thời điểm thực; candidate code/build/image digest; môi trường/config/dependency; baseline/approval chain đã đối chiếu; nguồn skill thực dùng; phần chưa xác minh.

## Thực thi

| Check/run | Lệnh/công cụ thật | Working directory / môi trường | Exit code | Log/report raw | Setup/cleanup và giới hạn |
| --- | --- | --- | --- | --- | --- |

## Kết quả case

| Test ID / runner ID | REQ/SPEC/AC/ARCH/DD | Expected | Actual | Trạng thái chuẩn | Trạng thái raw/retry | Evidence | Defect |
| --- | --- | --- | --- | --- | --- | --- | --- |

Giữ skip/xfail/xpass/flaky và các lần thử; không biến exit 0 không chạy test thành PASS. Nội dung quá dài có thể tham chiếu case CSV/raw report thực.

## Tổng hợp và coverage

Số case duy nhất trong scope; PASS/FAIL/BLOCKED/NOT_RUN; ngoài scope/deselected/không áp dụng với lý do; lần thử riêng; pass rate nếu có kèm mẫu số. Chỉ ghi coverage/số đo NFR khi có report/công cụ/scope/candidate thực, không tự đặt ngưỡng.

## Vấn đề, retest và kết luận

Defect/issue, severity, cờ chặn bước sau, ảnh hưởng và phần chưa chạy; so sánh lần trước trên đúng baseline; exception được xác nhận thực nếu có. Tách kết luận run, mức đáp ứng yêu cầu và điều kiện đề nghị duyệt. Chưa có bằng chứng đầy đủ thì blocked; không tự phê duyệt hoặc chuyển bước, System Test không thay UAT.

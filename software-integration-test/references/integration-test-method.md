# Chiến lược Integration Test

Kế thừa workflow/reporting chung tại software-lifecycle. Đích kiểm thử là tương tác ở ranh giới thành phần thật trong phạm vi đã duyệt, không chỉ logic một unit hoặc toàn hành trình người dùng. Ranh giới có thể là module, DB, HTTP, message, filesystem hoặc dịch vụ theo kiến trúc thực.

## Ma trận tích hợp

Mỗi IT ID ghi consumer/provider, protocol/hợp đồng, version/revision, input/output/state, REQ/SPEC/AC/ARCH/DD và thực/mô phỏng ở từng phía. Phân biệt:

- Schema validation: cấu trúc đúng schema, chưa chứng minh hành vi consumer/provider cùng đúng.
- Consumer/provider contract: những tương tác đã được các phía xác minh theo contract, chưa chứng minh mọi deployment/network/data operation.
- Giao tiếp thực: các thành phần được chạy và kiểm actual data/state trong môi trường xác định, với giới hạn cấu hình/phụ thuộc được ghi rõ.

Có thể phối hợp các loại theo scope, không lấy một schema check hoặc stub response để báo tất cả boundary đã đạt.

## Môi trường và dữ liệu

Dùng test service/sandbox/container hoặc namespace cô lập đã được phép, với phiên bản phù hợp môi trường mục tiêu và hợp đồng. Testcontainers là lựa chọn khi stack/runtime hiện có hỗ trợ, không phải yêu cầu cài mới. Ghi image digest/service version, migration/schema/config và readiness thật; container start không tự nghĩa service ready hoặc data schema đúng.

Data/tenant/topic/queue/file path riêng cho run, có seed/setup và cleanup tài nguyên sở hữu. Không dùng credential production hoặc xóa dữ liệu dùng chung chỉ vì đó là cách làm test dễ hơn. Shared environment cần ghi ảnh hưởng song song và cơ chế cô lập phù hợp. Thiếu quyền/network/DB thì BLOCKED phần cần nó; có thể hoàn thiện case/test phần độc lập, không thay dependency thật bằng mock rồi giữ kết luận không đổi.

## Nội dung kiểm chứng

- HTTP/RPC/module: request/response, serialization, validation, auth/error semantics và tương thích version theo contract.
- DB: ghi/đọc dữ liệu qua thành phần thật, constraint, migration, transaction/rollback và concurrency trong phạm vi.
- Message/webhook/job: publish/consume/callback, correlation, hoàn thành theo timeout, duplicate/retry/ordering khi hợp đồng quy định.
- Failure path: timeout, dependency unavailable, malformed response và recovery theo thiết kế; chỉ tạo lỗi/fault trong môi trường được phép.

Không tự áp tiêu chí exactly-once, ordering hay retry idempotent nếu chưa được thiết kế. Chờ điều kiện/state hữu hạn, không sleep cố định để che race. Kiểm payload và hậu quả nghiệp vụ/data, không chỉ HTTP 200 hoặc mock call count.

Ghi evidence từ cả phía gọi/nhận hoặc dữ liệu quan sát đủ để kết luận boundary; redact secrets và dữ liệu nhạy cảm. Setup/teardown thất bại và flaky/retry phải hiển thị. Khi code hoặc config sản phẩm đổi, đánh giá mất hiệu lực Coding/UT và đầu ra phụ thuộc, không dùng UT cũ để tự tiếp tục. Báo cáo IT chờ người dùng duyệt trước System Test.

# Model JSON và báo cáo tương tác

Assets dùng chung ở software-architecture/assets/; Detail Design tham chiếu cùng nguồn thay vì nhân bản viewer. Mở [design-viewer.html](../assets/design-viewer.html) trực tiếp bằng trình duyệt, không cần mạng/server. Model trống mặc định là template, không phải dự án khách hàng. Nhập JSON hoặc sửa trong textarea; bấm áp dụng trước khi sửa trực quan/xuất. Viewer không fetch dữ liệu từ repo khi mở bằng file://.

## Cấu trúc schema_version=1

- is_template: boolean; true cho template/preview/review draft chưa đủ baseline; không tự đổi thành false để vượt cổng duyệt.
- project_id: chuỗi, dùng ID thực hiện có; stage: architecture hoặc detail-design; version: số nguyên dương; title: chuỗi.
- baselines: mảng đối tượng stage, version, manifest_path, manifest_sha256, approval_id (đều chuỗi). Đây là metadata để AI kiểm chứng, không tự chứng minh phê duyệt.
- sections: mảng {id, title, body, refs: []}. body là văn bản thuần, không HTML. Ghi phương án/quyết định, chất lượng, truy vết, hợp đồng hoặc đường dẫn tài liệu chi tiết trong phần tương ứng.
- issues: mảng {id, severity, status, evidence, recommendation, blocks_next: boolean, refs: []}. evidence ghi vị trí, ảnh hưởng và lý do chặn.
- diagrams: mảng {id, title, kind, nodes: [], edges: []}. kind là nhãn view: context, container, component, deployment, runtime, data hoặc tên phù hợp; renderer chung là đồ thị có hướng, không diễn giải đầy đủ ký pháp UML/C4.
- node: {id, label, kind, description, x, y, refs: []}. Tọa độ hữu hạn trong [-100000,100000].
- edge: {id, from, to, label, refs: []}. from/to tham chiếu ID node trong cùng view.

ID gồm chữ ASCII/số/_/- tối đa 100 ký tự, không trùng trong từng danh sách. refs là mã REQ/NFR/SPEC/AC/ARCH/DD/ADR hoặc đường dẫn nguồn được kiểm chứng bởi AI, không phải link tùy ý được viewer tự truy cập. Unknown properties được giữ khi nhập/xuất nhưng không tự hiển thị; không coi đó là nội dung đã được rà soát. Giới hạn nhập 2 MB, 1000 mục/mảng cấp cao, mỗi view 500 node/2000 cạnh.

## Sinh gói hybrid

Từ thư mục bộ skill, cần Node.js 18+ có sẵn (gồm các script kiểm tra đi kèm):

```text
node software-architecture/scripts/build-report.cjs --input path/to/design-model.json --output path/to/new-report-directory
```

Thư mục output phải mới hoặc rỗng để không ghi đè snapshot. Với mẫu trống, thêm --template-preview; chỉ tạo preview khi được yêu cầu, không biến template thành dự án thực. Script kiểm tra cấu trúc/metadata baseline, không đọc hội thoại, không xác minh chữ ký duyệt, không đọc/ghi lifecycle state. AI phải đối chiếu log, manifest, checksum và phê duyệt trước khi sử dụng đầu ra giai đoạn chính thức. Không có Node thì giữ bản nháp, có thể dùng viewer nhập JSON thủ công và xuất Markdown; báo rõ phần sinh gói/chạy kiểm tra chưa thực hiện, không tự cài dependency.

Đầu ra gồm report.html (model nhúng, mở offline), CSS, JS, model và report.md. Viewer cho phép chọn view, pan/zoom, chọn node/cạnh xem refs, kéo node, nhập tọa độ/nhãn/refs, thêm view/node/cạnh, xóa node (kèm cạnh nối) hoặc cạnh. Text section, baseline, issue và loại view có thể sửa bằng JSON. Không tự thêm quyết định/hành vi từ việc kéo sơ đồ.

Xuất JSON để giữ đầy đủ model, Markdown cho tất cả section/view/issue, SVG cho view đang chọn. Print/PDF chỉ in view đang chọn và các vấn đề đang lọc; dùng Markdown hoặc report.html + model để bàn giao đầy đủ, không gọi bản in một view là toàn bộ sơ đồ. SVG không giữ khả năng sửa hai chiều đầy đủ; nhập lại bằng JSON. Viewer không có autosave; xuất trước khi đóng/nhập bản khác. Giữ full label/description trong JSON, nhãn trên node được rút gọn khi quá dài.

Chỉ chọn diagram mới hoặc sửa JSON khi đã lưu thay đổi cần giữ. Không tải CSS/script từ CDN, không gửi model đi đâu. Chuỗi nhập được hiển thị bằng textContent hoặc SVG text, không chèn thành HTML thực thi. Không nhúng bí mật/dữ liệu khách hàng thật vào model ví dụ hoặc báo cáo chia sẻ.

# B2 — Áp dụng bảng màu theo vai trò

Ngày: 05/11/2026. Kết quả: **hoàn thành B2**.

## Thay đổi

Áp dụng các màu B1 cho nền trang, chữ, công thức, tiêu đề, đầu trang/số trang, KeyPoint, Links, Objectives, ví dụ, chú giải, Method, Summary, bài tập và Review. Kiến thức dùng nền xanh nhạt; giải thích dùng vàng nhạt và chữ nâu đậm. Không còn chữ trắng nhỏ trên cam sáng trong các thành phần mặc định của gói.

Tên màu cũ và giá trị HEX vẫn giữ để tài liệu chỉ định tường minh tiếp tục dùng được. Review mặc định dùng teal; `reviewcolor` được đưa vào nơi sử dụng để điều khiển tiêu đề/số/huy hiệu Review, đã kiểm tra với tím. Challenge và dấu cấm máy tính giữ màu riêng; hình học, font, kích thước, khoảng cách, lớp hộp và các điểm ngắt không được chỉnh trong B2.

Đã đồng bộ cả 8 phần mô-đun với gói đơn tệp. Một số chú thích mô tả màu trong mã được cập nhật sau lượt biên dịch cuối; chỉ thay chú thích, không đổi lệnh thực thi.

## Kết quả kiểm tra

- Components và pagination ổn định sau 3 lượt LuaLaTeX; số trang vẫn **9 và 20**.
- Cả 29 trang giữ nguyên văn bản và tọa độ từng từ so với A4: chỉ đổi màu, không đổi bố cục. Xem [layout-comparison.json](layout-comparison.json).
- Đã xem toàn bộ ảnh tổng quan màu/xám và các trang chi tiết 2/5 của mẫu. Trang stress mở chương vẫn thể hiện lỗi chồng chữ vốn có; lỗi đó dành cho D1/D3/D5.
- 11 cặp chữ/nền mặc định được kiểm tra đều đạt ít nhất 4,5:1 theo RGB; Method nâu/vàng đạt 8,34:1. Xem [contrast.json](contrast.json).
- Không có lỗi/tràn hộp/cảnh báo tham chiếu mới trong nhật ký cuối; còn hai cảnh báo nền unicode-math/mathtools mỗi tài liệu như A2.
- [module-sync.json](module-sync.json): mã thực thi các phần mô-đun khớp gói đơn tệp khi bỏ chú thích và phần bao gói.
- Tùy chọn `reviewcolor=cpPurple` biên dịch được và màu tiêu đề được xác nhận từ PDF; đã xem ảnh kiểm tra.
- `sample.pdf` tại gốc đã được biên dịch lại, 9 trang, tham chiếu ổn định và khớp ảnh/văn bản tài liệu components của B2. Xem [sample-and-option-check.json](sample-and-option-check.json).

## Vấn đề nền

**Q05 đã xử lý ở cấu hình mặc định:** thay chữ trắng trên cam bằng các cặp chữ/nền rõ hơn, có số đo và ảnh màu/xám. Q01–Q04 chưa xử lý trong B2. Không thay đổi hoặc ghi đè các mốc A1/A4.

Màu tùy chỉnh do người dùng chỉ định cần kiểm tra tương phản riêng. Chưa kiểm tra bản in thật, CMYK hoặc các cỡ chữ mới của B3–B5.

## Bằng chứng

- `components/components.pdf`, `pagination/pagination.pdf`: bản thử hệ màu mới.
- `components/color/`, `components/gray/`, `pagination/color/`, `pagination/gray/`: toàn bộ 29 trang màu/xám 144 dpi.
- `contact-*.png` trong từng thư mục tài liệu: ảnh tổng quan đã xem.
- `sample-page-02.png`, `sample-page-05.png`: ảnh chi tiết của PDF mẫu cập nhật.
- `review-color.tex`, `review-color.pdf`, `review-color.png`: phép thử tùy chọn Review.
- `build-result.json`: các lượt chạy, cảnh báo và mã băm đầu vào tại thời điểm biên dịch.

Bảng sử dụng màu hiện tại: [COLOR-ROLES.md](../../COLOR-ROLES.md).

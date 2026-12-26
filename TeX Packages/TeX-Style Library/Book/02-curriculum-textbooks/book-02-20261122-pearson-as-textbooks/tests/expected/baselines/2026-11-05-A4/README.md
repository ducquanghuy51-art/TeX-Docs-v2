# A4 — Mốc chất lượng trước thiết kế lại

Ngày: 05/11/2026. Nguồn: bản biên dịch A3 đã ổn định, không biên dịch lại hoặc sửa thiết kế trong A4.

- Hai PDF giữ nguyên byte từ A3: `components/components.pdf` (9 trang), `pagination/pagination.pdf` (20 trang).
- **29 ảnh màu + 29 ảnh xám**, kết xuất PyMuPDF ở **144 dpi**; 8 bảng ảnh tổng quan và 16 ảnh cặp trang.
- Cặp trang theo thứ tự sách: trang 1 ở phải; 2–3, 4–5…; trang chẵn cuối của pagination ở trái, trang đối diện trắng. Khoảng 24 px giữa hai trang là khoảng cách trình bày ảnh, không phải kích thước gáy sách.
- Nguồn gói, lớp, mô-đun, nguồn thử, trích đoạn và công cụ chụp mốc được lưu trong `source/`.
- Nhật ký cuối được chọn theo lượt cuối trong `build-result.json`, không theo tên nhật ký có số lớn nhất còn sót từ lần chạy cũ.
- Không tạo PDF mới; các tệp PDF trong hồ sơ chỉ là bản sao nguyên byte của kết quả A3.

## Tìm bằng chứng

- [Danh mục từng trang màu, xám và cặp trang](gallery.md).
- [Bảng kiểm A4 và danh sách vấn đề](quality-review.md).
- `inventory.json`: khổ trang, độ phân giải ảnh, mã băm văn bản từng trang và các trang có nhãn continued.
- `diagnostics.json`: hai cảnh báo nền mỗi tài liệu, 0 Overfull/Underfull, 0 ký tự thiếu, không có tham chiếu chưa xác định hoặc yêu cầu chạy lại ở nhật ký cuối.
- `manifest.json`: mã băm và kích thước các tệp dữ liệu/ảnh/nguồn được chụp bởi công cụ; không tự băm chính manifest.
- `verification.json`: đối chiếu nguyên vẹn bản sao và xác nhận nguồn dự án/A1/A3 không đổi.

## Giới hạn

Đã xem ảnh tổng quan màu/xám toàn bộ 29 trang, các trang chi tiết nêu trong bảng vấn đề và các cặp trang nối ví dụ. Không có kiểm tra bản in vật lý. Ảnh xám là chuyển RGB sang độ sáng bằng Pillow, không mô phỏng ICC, CMYK hoặc giấy/mực cụ thể.

Mốc này cố ý giữ các lỗi sẵn có: tiêu đề mục dài căn chưa đúng; tiêu đề mở chương bị Objectives che; câu Review bị chia giữa hai cột; trang chèn trống còn đầu trang; chữ trắng trên cam sáng có tương phản thấp. Chúng không được sửa hoặc che đi khi lập mốc.

Giữ nguyên thư mục này khi làm các bước B–F. Bảng theo dõi đang dùng nằm tại [tests/visual/README.md](../../tests/visual/README.md); bản nhận xét A4 tại `quality-review.md` là bản lưu cố định của thời điểm chụp mốc.

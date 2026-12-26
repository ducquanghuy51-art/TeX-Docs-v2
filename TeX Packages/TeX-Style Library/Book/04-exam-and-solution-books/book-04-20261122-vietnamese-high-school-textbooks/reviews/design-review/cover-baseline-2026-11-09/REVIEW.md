# Bước 1 — Bộ bìa đối chiếu

Ngày 09/11/2026. Chọn 11 PDF. Bìa thường lấy từ bản đã kiểm tra điều hướng. Chín mẫu chuyên biệt được biên dịch lại từ gói hiện tại qua ba lượt. Số dưới đây là vị trí trang PDF tính từ 1.

| Tình huống | Tệp mẫu và trang | Vị trí cần đối chiếu |
| --- | --- | --- |
| Bìa thường 19×27 cm và A4 | main, a4 · 1–3 và 26 | Bìa trước 1, trang tên sách 2, xuất bản 3, bìa sau 26. Lấy khối TOÁN / THPT, trục lề trái, tên bộ sách, năm và đồ thị làm mốc. |
| Tên dài trên hai khổ | cover-long, cover-long-a4 · 1–4 | Bìa trước 1, trang tên sách 2, xuất bản 3, bìa sau 4. So điểm ngắt tên và khoảng tới tên phụ, đồ thị, khối tác giả. |
| Tên dài ở bản in A4 | cover-long-a4-print · 1, 3, 4, 6 | Tương ứng bìa trước, trang tên, thông tin xuất bản và bìa sau. Trang 2 và 5 là trang trắng. So mức độ nổi của tiêu đề và đồ thị trên nền sáng. |
| Nhiều thông tin | cover-dense, cover-crowded · 1–4 | So nhãn tập, tên, phụ đề và danh sách tác giả. Hai mẫu có 12 và 16 tác giả minh họa. Kiểm tra cả chân bìa trước và trang xuất bản. |
| Bìa trải hai khổ | jacket, jacket-a4 · 1 | Bìa sau ở trái, gáy ở giữa, bìa trước ở phải. Gáy 12 mm, tràn lề 3 mm mỗi cạnh. Toàn trang lần lượt 398×276 mm và 438×303 mm. |
| Bìa trải tên dài bản in | jacket-long-print · 1 | So tên và đồ thị trên nền sáng, chữ dọc trên gáy 12 mm. Toàn trang 398×276 mm. |
| Gáy mỏng | jacket-thin · 1 | Gáy 6 mm, toàn trang 392×276 mm. Chữ gáy được ẩn theo quy tắc hiện hành. Giữ mẫu này để đối chiếu khi chỉnh gáy. |

## Điểm cần soi ở bước sau

- **Bố cục chung.** Bìa thường cho thấy trục lề trái, thứ tự tên chính–tên phụ và đồ thị là những dấu hiệu ổn định trên hai khổ. Lấy chúng làm mốc khi so bản tinh chỉnh.
- **Tên dài và thông tin dày.** Trên ảnh thu nhỏ, bìa dày thông tin có khối chữ kéo xuống gần đồ thị hơn bìa thường. Kiểm tra từng khối ở tỷ lệ thật để phân biệt vấn đề ngắt dòng của tên dài với khoảng cách giữa các khối. Ảnh thu nhỏ chỉ dùng để định vị.
- **Gáy và đường cắt.** Bốn mẫu bìa trải có vùng cắt lùi 3 mm từ mép ngoài. Gáy 6 mm không có dòng chữ thử, phù hợp với thiết kế hiện tại. Việc đọc chữ gáy, màu in và vị trí sau khi gấp còn cần bản giấy.

[Ảnh xem nhanh](contact-sheet.png) xếp theo bảng từ trái sang phải. Hàng trên là main, a4, cover-long, cover-long-a4, cover-long-a4-print, cover-dense. Hàng dưới là cover-crowded, jacket, jacket-a4, jacket-long-print, jacket-thin. Mỗi cặp trang là bìa trước và bìa sau. Bìa trải xuất hiện dưới dạng một trang.

[Bản đồ PDF](cover-map.json) lưu đường dẫn, SHA-256, vùng trang/cắt/tràn lề và hộp chữ theo mm từ góc trên trái. Dùng PDF gốc để đối chiếu dấu, khoảng trắng và trục căn. Bước này không sửa thiết kế hoặc gói và chưa có bản in giấy.

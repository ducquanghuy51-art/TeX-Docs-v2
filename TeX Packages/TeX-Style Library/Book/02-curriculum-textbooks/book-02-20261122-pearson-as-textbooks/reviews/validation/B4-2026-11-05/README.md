# B4 — Hồ sơ so sánh ba cỡ chữ

Ngày: 05/11/2026. Đã hoàn thành B4; chưa thực hiện B5.

[Báo cáo so sánh và đánh giá](../../B4-SIZE-COMPARISON.md).

| Hồ sơ | Components | Pagination | Typography |
|---|---|---|---|
| 10,5 TeX pt | [10 trang](10p5/components/components.pdf) | [20 trang](10p5/pagination/pagination.pdf) | [1 trang](10p5/typography/typography.pdf) |
| 11 TeX pt | [11 trang](11/components/components.pdf) | [20 trang](11/pagination/pagination.pdf) | [1 trang](11/typography/typography.pdf) |
| 12 TeX pt | [11 trang](12/components/components.pdf) | [20 trang](12/pagination/pagination.pdf) | [1 trang](12/typography/typography.pdf) |

Tất cả đều cùng nội dung, khổ và lề; xác nhận được cỡ chữ thực tế. Mỗi bản ổn định sau 3 lượt. Không có Overfull hoặc thiếu ký tự; 11 pt có một Underfull trong thẻ context (cùng đoạn xuất hiện ở components và pagination). Hai cảnh báo nền unicode-math/mathtools vẫn có.

- `build-result.json`: hồ sơ các lượt, mã băm đầu vào và xác nhận không đổi đầu vào sản xuất.
- `comparison.json`: số trang, vị trí các khối, dòng của đoạn chung, số đo chữ, geometry và cảnh báo.
- `reading-comparison.png`: chữ/công thức ở cùng tỷ lệ 144 dpi; khung cắt giống nhau cho ba bản.
- Mỗi thư mục tài liệu chứa `driver.tex`, PDF, `.aux`, `.log`, `.fls`, nhật ký từng lượt, ảnh toàn trang màu 120 dpi và ảnh tổng quan màu/xám.

Các bản giữ lỗi thiết kế hiện tại và các điểm ngắt không đẹp để đánh giá trung thực. Không phải ba bản đã chỉnh sửa riêng để xuất bản. Cảnh báo tràn bằng 0 không loại trừ lỗi overlay ở tiêu đề mở chương hoặc đầu trang Summary đi trước nội dung; xem báo cáo.

Trong B4 không sửa gói, mô-đun, nguồn mẫu hoặc PDF mẫu chính. Chưa kiểm tra bản in thật và chưa chọn cỡ mặc định B5.

# B3 — Chuẩn hóa các vai trò chữ

Ngày: 05/11/2026. Kết quả: **hoàn thành B3**.

## Thay đổi

- Thân bài mặc định chuyển từ Termes sang sans Heros. `\normalfont` cũng trở về họ sans mặc định mới.
- Khai báo 5 lệnh vai trò tại core và áp dụng tại các thành phần: `\cpBodyFont`, `\cpHeadingFont`, `\cpLabelFont`, `\cpAnnotationFont`, `\cpNavigationFont`.
- Giữ bộ chữ toán Termes Math và cơ chế dự phòng hiện có; không chuyển công thức sang sans. Roman tường minh vẫn dùng Termes.
- Giữ cỡ thân bài mặc định 10 pt, cỡ chữ từng thành phần, giãn dòng, màu B2, khổ/lề và hình học hộp. Cỡ 10,5/11/12 pt sẽ được so sánh riêng ở B4.
- Đồng bộ 8 phần mô-đun với gói đơn tệp. Chưa thực hiện C1 hoặc chỉnh bố cục mở chương.

Bảng vai trò và giới hạn: [FONT-ROLES.md](../../FONT-ROLES.md).

## Kiểm tra bộ chữ thực tế

Tạo thêm `tests/visual/typography.tex`. Kiểm tra từ các span của PDF xác nhận:

| Trường hợp | Font thực tế |
|---|---|
| Chữ thường, diễn giải, chú giải, điều hướng | TeX Gyre Heros Regular |
| Chữ đậm và nhãn | TeX Gyre Heros Bold |
| Chữ nghiêng và `\emph` | TeX Gyre Heros Italic |
| Đậm nghiêng | TeX Gyre Heros BoldItalic |
| Roman tường minh | TeX Gyre Termes Regular |
| Ký hiệu toán, phân số, căn, tổng, tích phân | Có TeX Gyre Termes Math trong PDF, giữ cấu hình toán gốc |

Các kiểu roman/bold roman của bộ toán theo cấu hình unicode-math hiện có vẫn được giữ; không đồng nhất toàn bộ font xuất hiện bên trong công thức với một font duy nhất.

## Kết quả bộ thử

- Components **9 trang**, pagination **20 trang**, typography **1 trang**.
- Lần chạy sạch đầu tiên của cả ba tài liệu ổn định sau 3 lượt LuaLaTeX. Sau khi chuẩn hóa cách gọi vai trò tiêu đề chương/Review mà không đổi trọng lượng, lần xác nhận cuối dùng lại tham chiếu và ổn định sau 2 lượt mỗi tài liệu. Dùng `build-result.json` để xác định nhật ký cuối, không lấy số tệp lớn nhất còn sót từ lần chạy trước.
- Không có lỗi biên dịch, tràn hộp, thiếu ký tự hoặc thay font bất đắc dĩ được cảnh báo ở lượt cuối. Mỗi tài liệu vẫn có hai cảnh báo nền unicode-math/mathtools như A2.
- Đã xem ảnh tổng quan màu/xám của hai tài liệu chính, trang kiểm tra typography và trang 2 của PDF mẫu cập nhật.
- P01 chuyển nguyên Example sang trang 2; P02 có phần tiếp tục; P03 giữ chú giải đầu nhiều dòng; P04 chuyển nguyên Summary ngắn sang trang 7.
- P05 vẫn đủ **35 mục liên tục**. Điểm ngắt bên trong thay đổi: bản B3 có mục 1–21 ở trang 8, mục 22–35 ở trang 9; bản trước có 1–22 rồi 23–35. Đây là tác động của metric chữ mới, không bị ép lại theo mốc cũ.
- P08 vẫn có Example kéo dài qua trang 14–15; các chương sau có section 2.1/3.1, Example 1 và Exercise 2A/3A. Các tham chiếu cuối đúng `1.1, 2.1, 3.1.`.
- Q01–Q04 vẫn mở; Q05 đã xử lý ở B2 được giữ. Không có thay đổi hình học nhằm che các lỗi sẵn có.
- `sample.pdf` tại gốc đã cập nhật, 9 trang, ổn định sau 2 lượt; khớp văn bản và ảnh kết xuất 144 dpi với components của B3. Bản PDF trước B3 được giữ trong `before/sample.pdf`.

## Tệp bằng chứng

- [font-evidence.json](font-evidence.json): font thực tế, kết quả 9 phép kiểm tra kiểu chữ, vị trí ca thử và dãy số Summary.
- [module-sync.json](module-sync.json): 8 phần mô-đun khớp gói đơn tệp khi bỏ phần bao gói và chú thích.
- [build-result.json](build-result.json): lượt biên dịch, cảnh báo, mã băm nguồn.
- [sample-build.json](sample-build.json), [sample-match.json](sample-match.json): PDF mẫu chính đã ổn định và khớp bản thử.
- `components/`, `pagination/`, `typography/`: PDF, nhật ký, ảnh màu/xám và ảnh tổng quan.
- `final-source-sha256.json`: mã băm mã nguồn và PDF mẫu sau B3.

Chưa thực hiện kiểm tra bản in thật, so sánh cỡ chữ B4, hoặc kiểm chứng lại XeLaTeX/pdfLaTeX và các nhánh thiếu font. Giữ nguyên các mốc A1/A4 và bằng chứng B2.

# A2 — Nhật ký biên dịch nền

Ngày thực hiện: 05/11/2026. Kết quả: **đạt**.

## Nguồn và cách chạy

Đã sao chép 11 tệp nguồn hiện tại vào thư mục kiểm tra riêng này: gói, lớp tài liệu, 8 mô-đun và `sample.tex`. SHA-256 của chúng khớp bản mốc A1 trước khi chạy. Không mang tệp `.aux` cũ sang: lượt đầu bắt đầu từ trạng thái sạch.

Biên dịch bằng LuaHBTeX 1.22.0, TeX Live 2025, định dạng LuaLaTeX; tùy chọn `-interaction=nonstopmode -halt-on-error -file-line-error -recorder`. Trình chạy `run-a2.py` dùng thư mục này làm thư mục làm việc, chạy tối đa 5 lượt và dừng khi tệp tham chiếu không đổi đồng thời nhật ký không còn yêu cầu chạy lại.

| Lượt | Mã thoát | Yêu cầu chạy lại | Tham chiếu ổn định |
|---|---|---|---|
| 1 | 0 | Có | Chưa |
| 2 | 0 | Có | Chưa |
| 3 | 0 | Không | Có: SHA-256 của `sample.aux` bằng lượt 2 |

Thông báo chạy lại ở hai lượt đầu là một phần của quá trình ổn định nhãn/vị trí, không phải cảnh báo tồn tại ở bản cuối.

## Cảnh báo nền cần theo dõi

Nhật ký cuối có **2 cảnh báo của `unicode-math` liên quan `mathtools`**:

1. `\overbracket` và `\underbracket` dùng định nghĩa của `mathtools`; `unicode-math` gợi ý `\Uoverbracket` / `\Uunderbracket` nếu muốn định nghĩa của mình.
2. `unicode-math` ghi đè `\dblcolon`, `\coloneqq`, `\Coloneqq`, `\eqqcolon`; các lệnh dấu hai chấm khác không bị ghi đè có thể có hình thức không nhất quán nếu dùng chung.

Đây là cảnh báo nền của bộ gói hiện tại, chưa phải lỗi phát sinh do thiết kế lại. Không sửa hoặc tắt cảnh báo trong A2. Khi nội dung mới dùng các toán tử này, cần kiểm tra trực tiếp hình thức và ý nghĩa mong muốn.

Nhật ký cuối không có lỗi biên dịch, `Overfull`, `Underfull`, thiếu ký tự, tham chiếu chưa xác định hoặc yêu cầu biên dịch lại.

## Đối chiếu với A1

- PDF tái tạo: **9 trang**, cùng bản mốc A1.
- Văn bản trích xuất của cả 9 trang khớp theo từng trang.
- Ảnh kết xuất RGB của cả 9 trang khớp từng pixel với A1 tại **100,8 dpi** bằng cùng trình kết xuất PyMuPDF. Đây là đối chiếu kết xuất ở độ phân giải nêu trên, không phải tuyên bố hai PDF giống nhau từng byte.
- Đã xem ảnh tổng quan 9 trang để kiểm tra kết quả tái tạo. Đây chưa phải vòng đánh giá chi tiết thẩm mỹ A4 hoặc kiểm tra bản in thật.
- Kiểm tra SHA-256 sau khi chạy xác nhận toàn bộ nguồn và PDF tại thư mục dự án vẫn khớp A1. Bản mốc A1 không bị thay đổi.

## Tệp bằng chứng

- [PDF tái tạo](sample.pdf).
- [Nhật ký cuối](pass-3.log), [đầu ra trình biên dịch](pass-3.console.txt).
- [Kết quả các lượt và mã băm tham chiếu](build-result.json).
- [Đối chiếu từng trang với A1](pdf-comparison.json).
- [Ảnh tổng quan](contact-sheet.png).
- `pass-1.*`, `pass-2.*`, `pass-3.*`: lưu nhật ký, tham chiếu và danh sách tệp truy cập theo từng lượt.
- `input-manifest.json`: thông tin nguồn A1 dùng để xác nhận đầu vào.

Chưa thực hiện A3/A4 và chưa áp dụng C1 trong bước này.

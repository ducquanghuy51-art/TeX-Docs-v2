# Checklist duyệt mắt trên bản render (plan-002, Step 0.3)

Dùng cho cổng kiểm tra (QG) cuối mỗi phase. Render bằng `tools/render_pages.py`, đo bằng `tools/measure_pdf.py`, rồi đánh dấu từng mục cho **từng trang**. Một mục "không đạt" nghĩa là phase chưa xong.

| # | Mục | Câu hỏi | Đạt? |
|---|---|---|---|
| 1 | Bố cục | Cột chính/lề đúng bên theo trang lẻ/chẵn? Khối full-width thẳng mép với lưới? | |
| 2 | Màu | Có cặp màu chọi nhau, hoặc chữ khó đọc trên nền? | |
| 3 | Chữ | Phân cấp tiêu đề → nội dung → ghi chú đọc ra trong 3 giây? Không ngắt từ xấu, không khoảng trắng giãn bất thường? | |
| 4 | Hộp | Cùng ngôn ngữ (góc vuông, nét, thanh tiêu đề)? | |
| 5 | Hình | Mũi tên nối đúng đuôi–đầu? Nhãn không cắt thân mũi tên? | |
| 6 | Tràn lề | `measure_pdf.py` không báo chữ ngoài lề? Không có hình ra ngoài trang? | |
| 7 | Khối bất thường | Không có khối đen/đặc ngoài ý muốn, không có vùng trống lớn vô cớ? | |
| 8 | Độ đọc nhãn | Mọi nhãn trong hình ≥ 5.5pt ở kích thước in (Summary) hoặc ≥ 7pt (hình khác)? | |
| 9 | Nhất quán | Tiêu đề, khoảng cách, màu cùng thang với các trang khác? | |
| 10 | Cảm giác tổng thể | Sạch, đáng tin, có điểm nhấn thị giác? Ghi chú tự do. | |

**Quy tắc:** mục 6, 7, 8 phải có số đo từ `measure_pdf.py` đính kèm; không chỉ nhìn bằng mắt.

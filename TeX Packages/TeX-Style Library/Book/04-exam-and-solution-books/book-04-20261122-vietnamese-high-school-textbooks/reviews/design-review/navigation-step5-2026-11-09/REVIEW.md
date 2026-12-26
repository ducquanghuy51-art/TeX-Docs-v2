# Bước 5 — Kiểm tra từng tuyến điều hướng

Ngày 09/11/2026. Đối chiếu với Bước 4.

- Trong mục lục, bỏ liên kết phủ cả dòng. Tên đề vẫn dẫn đến phần tương ứng của dòng. Các nhãn Đề, Đáp án và Lời giải có vùng bấm riêng, mỗi nhãn mở đúng phần của đúng đề. Mô tả phụ là chữ thường trong mục lục.
- Chừa chỗ cho tiêu đề lời giải trước khi đặt dấu trang, liên kết và dấu đầu trang. Trường hợp A4 cho thấy đích Lời giải Đề 01 chuyển từ PDF 15 sang PDF 16, nơi tiêu đề thực sự xuất hiện.
- Ở main, tuyến Đề 01 mở PDF 7, 15, 16. Tuyến Đề 02 mở PDF 12, rồi hai vị trí khác nhau trên PDF 19. Nhãn hiển thị trong mục lục dùng số trang in của sách.
- Trang hai đề giữ các đích Mục lục, Đề 01, Đáp án 01, Đề 02 và Đáp án 02. Mẫu không mục lục chỉ hiện các đích còn lại. Mẫu đề độc lập chỉ hiện Đề bài. Hai bản keyonly không có đích Lời giải. Bản in không có menu chân trang.

[Kiểm tra](verify-routes.py) đọc vùng liên kết và đối chiếu đích theo đề và vai trò. [Kết quả](routes.json) ghi 88 nút Đề/Đáp án/Lời giải trong mục lục và 270 vùng bấm chân trang trên 10 biến thể. Các vùng bấm chân trang nằm trong trang, không chồng nhau và không lấn số trang. Văn bản bản đọc tuyến tính khớp Bước 4 khi đối chiếu bằng Poppler ở chế độ mặc định và raw sau chuẩn hóa khoảng trắng. Đây là kiểm tra PDF và trích xuất văn bản.

Mười biến thể biên dịch qua ba lượt. Ba bản chính giữ 26, 34 và 25 trang. Sáu bản có mẫu Bước 4 tương ứng giữ số trang, dữ liệu đề/đáp án và cấp dấu trang. Đích A4 kể trên là thay đổi trang duy nhất trong cây dấu trang của sáu bản này. Gói một tệp đã được tạo lại. [Ảnh trước và sau](before-after.png), bản trước bên trái.

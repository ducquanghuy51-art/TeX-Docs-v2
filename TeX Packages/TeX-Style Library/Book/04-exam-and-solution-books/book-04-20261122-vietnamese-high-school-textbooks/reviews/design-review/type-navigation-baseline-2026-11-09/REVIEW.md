# Bộ trang đối chiếu — Chữ, công thức, phân cấp và điều hướng

Chốt ngày 09/11/2026. Bộ đối chiếu gồm 64 trang từ 10 PDF. Chín PDF dùng bản đã lưu sau Bước 6. Mẫu legacy được biên dịch riêng ba lượt từ nguồn hiện tại. Số dưới đây là vị trí trang PDF tính từ 1, kể cả bìa và trang trắng. Khi so sánh bản sau, tìm lại theo đề, phần và câu vì vị trí trang có thể dịch chuyển.

## Các trang cần mở trước

| Nhóm | Mẫu và vị trí trang PDF | Vị trí cần soi |
| --- | --- | --- |
| Mục lục và mở đề | main 4, 6–7 · print 5, 7, 9 · reading 4, 6–7 · a4 4, 7 | Phần 01 → Đề 01 → phần trắc nghiệm. So tiêu đề, mã đề, cỡ chữ phụ, số trang hiển thị và đích bấm. |
| Chữ, phương án và toán trong dòng | main 7–9 · print 9–11 · reading 7–10 · a4 7–9 · print-a4 9–10 | Đề 01, đặc biệt Câu 11 trắc nghiệm và đoạn chuyển sang Đúng/Sai. Xem điểm xuống dòng, trục căn của phương án, dấu tiếng Việt và chỉ số. |
| Hệ phương trình và lời giải nhiều tầng | main 13, 19–20 · print 16, 25–26 · reading 12, 18–19 · a4 13, 19–20 · print-a4 16 | Đề 02, tự luận Câu 5–6. Trên trang lời giải, đối chiếu đoạn chuyển từ phần hai cột sang tự luận toàn chiều rộng và khoảng quanh công thức Cauchy–Schwarz. |
| Phần đáp án chuyển sang lời giải | main 14–18 · print 17, 19–20 · reading 13–17 | Đề 01, từ trang mở Phần 02 qua bảng đáp án đến lời giải. Theo dõi tiêu đề chạy và nhãn Câu 3 (tiếp) ở main 18 và reading 17. |
| Mẫu kiểm tra ký hiệu toán | main 22–23 · reading 22 · a4 23 · legacy-math 22–23 | Sổ tay có hệ, vectơ, phân số nội dòng, căn lồng, chỉ số và tích phân. Dùng cùng biểu thức để so bản chuẩn và legacy. |
| Trang hai đề | navigation-proof 1, 3–6 | Trang 5 chuyển từ lời giải Đề 01 sang đáp án Đề 02. So tiêu đề chạy, mã đề, nhãn menu và đích từng vùng bấm. |
| Nhãn giáo viên | navigation-proof-teacher 3 | Câu 1–4 có nhãn NB, TH, VD, VDC và nguồn. So độ nổi của số câu, mức độ và nguồn trên cùng hàng. |
| Biến thể thiếu phần | navigation-minimal 1 · keyonly 4, 13, 15 | Bản đề độc lập chỉ có mục Đề bài. Bản có bảng đáp án nhưng không có lời giải kiểm tra việc ẩn mục Lời giải. |

## Điểm đã ghi nhận

- **Xuống dòng quanh công thức**. Ở Câu 11 trắc nghiệm Đề 01, cụm công thức đường thẳng và câu hỏi dồn phần cuối sang dòng kế ở bản 19×27 cm. So main 8, print 10 và reading 9 với a4 8 trước khi quyết định sửa tại câu hay chỉnh một quy tắc chung. Chưa xem đây là lỗi tràn.
- **Vùng bấm trong mục lục**. Tại main 4, cụm số trang Đề, Đáp án và Lời giải thuộc một vùng bấm của dòng. Ở dòng Đề 01 thuộc Phần 1, vùng này dẫn đến PDF 7. Ở dòng cùng đề thuộc Phần 2, vùng này dẫn đến PDF 15. Đưa vào bước kiểm tra điều hướng vì ba nhãn có thể gợi kỳ vọng về ba đích riêng.
- **Đường đi làm mốc**. Trong main, dấu trang Mục lục ở PDF 4. Đề bài, Đáp án, Lời giải của Đề 01 lần lượt ở PDF 7, 15, 16. Với Đề 02, Đề bài ở PDF 12, còn Đáp án và Lời giải có đích trên cùng PDF 19. Khi kiểm tra đích, so tên đích cùng với số trang.
- **Trang hai đề**. Chân trang navigation-proof 5 có Mục lục → 1, Đề 01 → 2, Đáp án 01 → 4, Đề 02 → 3, Đáp án 02 → 5. Đây là mốc cần giữ khi sửa chữ hoặc phân cấp.

[Ảnh xem nhanh](contact-sheet.png) có thứ tự trái sang phải, trên xuống dưới là main 4, 8, 20 · print 10, reading 9, a4 23 · navigation-proof 5, navigation-proof-teacher 3, legacy-math 23. Ảnh dùng để định vị. Dùng PDF nguồn khi so chữ và công thức ở cùng tỷ lệ.

[Bản đồ trang](page-map.json) lưu tệp nguồn và SHA-256, số trang, kích thước, dấu trang, dòng chữ và tọa độ, cùng vùng bấm và đích trên từng trang chọn. Tọa độ tính theo điểm PDF từ góc trên trái. Văn bản trích xuất dùng để tìm và đối chiếu dòng. Ký hiệu toán, khoảng trắng và thứ tự đọc cần kiểm tra thêm trên PDF khi đánh giá từng trường hợp.

Không thay đổi gói hoặc nội dung sách ở bước này. Chưa đánh giá chất lượng bản giấy.

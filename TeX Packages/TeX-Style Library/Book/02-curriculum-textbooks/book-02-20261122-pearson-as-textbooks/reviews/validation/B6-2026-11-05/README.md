# B6 — Hệ khoảng cách và hình học

Hoàn thành ngày 05/11/2026. Cấu hình tập trung ở core, áp dụng cho bảy mô-đun thành phần và gói đơn tệp được dựng lại. Hướng dẫn: [SPACING-GEOMETRY.md](../../SPACING-GEOMETRY.md).

## Kiểm chứng

- Components 11 trang, pagination 20 trang, typography 1 trang; tất cả ổn định sau 3 lượt biên dịch sạch, lượt xác nhận sau cùng dùng lại tham chiếu ổn định sau 2 lượt.
- Mẫu chính 11 trang, ổn định sau một lượt dùng lại tham chiếu B5. Bản trước được giữ trong `before.pdf`.
- Cùng kích thước trang, từ, thứ tự từ và trang chứa từ so với B5. Sai lệch tọa độ lớn nhất khoảng 0,00101 điểm PDF, dưới ngưỡng kiểm tra 0,002.
- Components và mẫu chính khớp toàn bộ pixel 120 dpi. Bộ stress chỉ khác 33 pixel ở trang 14 và 22 pixel ở trang 20; các trang khác khớp hoàn toàn. Đây là sai số làm tròn từ biểu thức kích thước tương đương, không tuyên bố khớp pixel tuyệt đối toàn bộ bộ thử.
- Không có Overfull hoặc thiếu ký tự mới. Giữ Underfull badness 1024 ở context và hai cảnh báo unicode-math/mathtools đã có từ B5. Các lỗi bố cục Q01–Q04, S01–S05 vẫn thuộc các bước sau.
- Đã render các trang mẫu 2, 5, 9, 10; xem trực tiếp trang 5 để kiểm tra nhịp hàng giải và đường nối. Đối chiếu ảnh toàn bộ bộ thử nằm trong `comparison-to-B5.json`.

## Chạy lại

`python tests/visual/build.py --out validation/B6-2026-11-05 --documents components pagination typography`

`python validation/B6-2026-11-05/update-sample.py`

`python validation/B6-2026-11-05/verify.py`

`build-result.json`, `sample-build.json` lưu kết quả biên dịch; `comparison-to-B5.json` lưu từng trang, độ lệch tọa độ và số pixel khác. Bộ đối chiếu dùng PyMuPDF và NumPy. Đây là kiểm tra bảo toàn bố cục khi gom thông số, không thay thế đánh giá nghệ thuật ở các bước C–E.

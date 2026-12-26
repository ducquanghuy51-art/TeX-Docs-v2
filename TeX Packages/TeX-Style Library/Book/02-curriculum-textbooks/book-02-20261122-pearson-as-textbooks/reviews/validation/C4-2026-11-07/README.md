# C4 — Phân biệt chú thích theo vai trò

Hoàn thành ngày **07/11/2026**. [Quy chuẩn và cách dùng](../../CALLOUT-ROLES.md).

## Kết quả thiết kế

Notation dùng nền giấy/nét trái nhẹ; Watch out dùng tam giác chấm than/nét trái đậm/nền vàng; Hint dùng mũi tên và tiêu đề nghiêng trên nền vàng; Problem-solving dùng nền giấy/nét trái đứt. Cả bốn có nhãn chữ bên trong thay cho cùng một kiểu nhãn nổi. Không thêm họ màu mới.

Nguồn mô-đun và gói đơn tệp đã đồng bộ. Bỏ phần chừa nhãn nổi riêng cho các nhãn mặc định; nhãn tùy chọn vẫn dùng kiểu chung cũ. Nội dung sách, API môi trường, chiều rộng và chế độ đặt giữ nguyên.

## Kiểm chứng

| Kiểm tra | Kết quả |
|---|---|
| Components / pagination / typography | 11 / 20 / 1 trang |
| Bộ tiêu đề / nhãn / kiến thức | 6 / 1 / 4 trang |
| Bộ callout mới | 3 trang, đủ 10 mốc nội dung, nhãn tùy chọn, hộp trần, đặt độc lập/cạnh câu hỏi/thả nổi |
| Bản mẫu chính | 11 trang, bằng số trang trước C4 |
| Biên dịch | Tất cả bộ thử và mẫu chính ổn định sau 3 lượt |
| Dấu hiệu trong PDF thực | Hint dùng Heros Italic; dấu chấm than có mặt; nét đứt chiến lược có trong dữ liệu hình vẽ |
| Hồi quy C1 | Căn dòng tiếp, ngắt chủ động, hai ca sát đáy, nhãn và tên ngắn mục lục đạt |
| Hồi quy C3 | Cùng nền kiến thức; đủ 32 mục KeyPoint qua trang 3–4, không mất nội dung |
| Chẩn đoán | Không Overfull mới; bộ callout không Overfull/Underfull. Giữ Underfull context 1024, hai cảnh báo unicode-math/mathtools và bốn Overfull mục lục S06 của bộ C1 |

Đã xem trang so sánh bốn loại ở bản màu và xám, trang đặt cạnh câu hỏi/nhãn tùy chọn, trang thả nổi và trang 2 mẫu chính. Tam giác cảnh báo, tiêu đề Hint nghiêng và nét đứt vẫn thấy ở bản xám; Notation không cạnh tranh bằng một mảng nền vàng. Các ảnh mẫu chính trang 2/6/9 được lưu cùng bản xám.

Không coi ảnh xám là bản in thử. Chưa kiểm tra XeLaTeX/pdfLaTeX hoặc mọi chiều rộng tùy ý. Callout vẫn không ngắt nội bộ qua trang; S04 về cảnh báo tách khỏi đoạn nguồn vẫn mở. Q02–Q04 và các vấn đề S01–S06 khác giữ theo kế hoạch; C4 không thay hình học mở chương, Review hoặc cơ chế tiếp tục ví dụ.

## Tệp bằng chứng

- `callout-checks.json`: 10 mốc, nhãn, font nghiêng, ký hiệu và nét đứt từ PDF thực.
- `heading-checks.json`, `knowledge-checks.json`: hồi quy C1/C3.
- `build-result.json`, `sample-build.json`: ổn định tham chiếu và nhật ký cuối.
- `callouts-page-*.png`, `callouts-page-*-gray.png`: bộ thử màu/xám 120 dpi.
- `sample-page-*.png`, `sample-before-page-02.png`: bản mẫu sau/trước. `before.pdf` giữ bản C3 trước chỉnh sửa.

## Chạy lại

`python tests/visual/build.py --out validation/C4-2026-11-07 --documents components pagination typography section-headings labels knowledge callouts`

`python validation/C4-2026-11-07/update-sample.py`

`python validation/C4-2026-11-07/check-callouts.py`

`python validation/C4-2026-11-07/check-headings.py`

`python validation/C4-2026-11-07/check-knowledge.py`

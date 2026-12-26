# C3 — Làm nhẹ KeyPoint và Links

Hoàn thành ngày 05/11/2026. [Thiết kế và cách dùng](../../KNOWLEDGE-PANELS.md).

## Thay đổi

- Dùng một kiểu chung cho nền xanh nhạt và nét trái nhẹ. KeyPoint bỏ cặp đường ngang xanh; Links bỏ khung bo tròn và nhãn nổi. Giữ nội dung làm điểm nhấn bằng chữ/công thức.
- Chữ “Links” nằm trong hộp, nên bỏ phần chừa nửa pill ở chế độ độc lập, thả nổi và cạnh nội dung. Các callout khác giữ thiết kế C2, dành cho C4.
- Giữ API KeyPoint, Links, khóa tùy chọn, chiều rộng và các cách đặt. Không đổi màu nền kiến thức toàn cục hoặc thiết kế Summary/Objectives.
- Dựng lại `pearson-cp1.sty` từ mô-đun; không sửa nội dung sách hay các bản mốc.

## Xác nhận cuối

| Kiểm tra | Kết quả |
|---|---|
| Components / pagination / typography | 11 / 20 / 1 trang |
| Section headings / labels | 6 / 1 trang; kiểm tra hồi quy C1 đạt |
| Knowledge mới | 4 trang; KeyPoint, Links độc lập, Links cạnh câu hỏi, Links thả nổi, khóa tùy chọn |
| KeyPoint dài | 32 mục đủ và đúng thứ tự; ngắt giữa trang 3–4; không mất KEND |
| Nền trong PDF | Cả ba panel ở trang thử đầu dùng RGB 237/245/247 |
| Mẫu chính | 11 trang, giữ số trang từ C2 |
| Ổn định tham chiếu | Bộ thử và mẫu chính ổn định sau 2 lượt xác nhận cuối dùng lại tham chiếu; bộ thử sạch ban đầu 3 lượt |
| Chẩn đoán | Không Overfull mới; bộ knowledge không Overfull/Underfull. Giữ Underfull context 1024, hai cảnh báo unicode-math/mathtools và bốn Overfull mục lục S06 trong bộ C1 |

Đã xem trang 2 mẫu chính ở bản màu; trang thử đầu ở bản xám; trang Links thả nổi và trang cuối KeyPoint dài ở bản màu. Nhóm kiến thức nhận ra được bằng nền, bố cục và chữ; đường viền không còn bao quanh hoặc cạnh tranh với công thức. Ảnh màu/xám và trước/sau được lưu để đối chiếu.

Các lỗi Q02–Q04, S01–S06 vẫn thuộc các bước sau. Q01 tiếp tục đạt trên bộ C1. Chưa kiểm tra bản in thật hoặc các trình biên dịch khác. Không suy rộng phép thử KeyPoint dài thành hỗ trợ Links dài qua trang.

## Bằng chứng và chạy lại

- `knowledge-checks.json`: đủ nội dung thử, 32 mục, trang ngắt, nền PDF và số trang.
- `heading-checks.json`: căn tiêu đề/ca sát đáy/nhãn và tham chiếu không bị hồi quy.
- `build-result.json`, `sample-build.json`: nhật ký lượt cuối và tham chiếu ổn định.
- `sample-before-page-02.png`, `sample-page-02.png`, `sample-page-02-gray.png`: đối chiếu mẫu chính.
- `knowledge-page-*.png`, `knowledge-gray.png`: các cách đặt và KeyPoint tiếp trang.
- `before.pdf`: mẫu chính C2 trước khi chỉnh.

`python tests/visual/build.py --out validation/C3-2026-11-05 --documents components pagination typography section-headings labels knowledge`

`python validation/C3-2026-11-05/update-sample.py`

`python validation/C3-2026-11-05/check-knowledge.py`

`python validation/C3-2026-11-05/check-headings.py`

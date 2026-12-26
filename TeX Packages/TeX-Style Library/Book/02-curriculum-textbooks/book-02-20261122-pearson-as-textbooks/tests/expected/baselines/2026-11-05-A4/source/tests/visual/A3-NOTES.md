# A3 — Bộ tài liệu thử trước khi thiết kế lại

Ngày: 05/11/2026. Đã tạo và biên dịch dùng được. Chưa sửa gói hoặc triển khai A4.

## Hai tài liệu chính

- `components.tex`: dùng toàn bộ nội dung thật của `sample.tex` qua bản trích lưu `fixtures/sample-body.tex`; giữ nguyên cả chương mở đầu, 6 ví dụ, 3 bộ bài tập, Mixed exercise, Summary và Review có ma trận. Không rút gọn đề hoặc lời giải. Bản thử hiện tại có 9 trang và khớp văn bản, ảnh kết xuất của `sample.pdf` tại 72 dpi.
- `pagination.tex`: các tình huống có chủ đích, không phải chương sách để xuất bản. Khoảng trắng lớn, các đoạn lặp và một trang chẵn gần trống được dùng để kích hoạt điểm ngắt hoặc phát sinh từ `cleardoublepage`.

`fixtures/shared-content.tex` lưu các trích đoạn thật để dùng lại. `fixtures/provenance.json` ghi SHA-256 của nguồn, các tệp trích, số dòng trong mẫu và những điều chỉnh phục vụ thử nghiệm. Nhãn gốc `ex:surds` được bỏ khỏi trích đoạn lặp để tránh nhãn trùng; các biểu thức toán được giữ.

## Các tình huống đã có

| Ca | Nội dung | Điều cần quan sát |
|---|---|---|
| P01 | Ví dụ căn số âm đặt khi chỉ còn khoảng 32 mm | Nhãn, đề và lời giải không bị chia thành hai trang |
| P02 | Ví dụ giải phương trình bằng hai Method, còn khoảng 100 mm | Phần đầu ở trang trước, Method tiếp theo và nhãn continued ở trang sau |
| P03 | Ba lời giải thích thật của ví dụ nhân số phức được ghép vào một chú giải đầu nhiều dòng | Đo đúng chiều cao hàng đầu, không tách chú giải khỏi phép tính |
| P04 | Đầy đủ 7 mục Summary khi cuối trang chỉ còn khoảng 28 mm | Summary chuyển nguyên khối sang trang sau |
| P05 | 7 mục Summary thật lặp 5 lần, tổng 35 mục | Ngắt nhiều trang, nhãn tiếp tục, số mục không mất hoặc lặp |
| P06 | Tiêu đề mục dài, mục không đánh số, tiểu mục và đoạn thật | Giữ tiêu đề cùng đoạn đầu; quan sát trục căn của dòng thứ hai |
| P07 | Bài 3 cột, 2 cột, công thức dài và toàn bộ Review ma trận | Kiểm tra bề rộng, huy hiệu P/E/E-P, điểm số và ngắt hai cột |
| P08 | Hai Method thật lặp 3 lần trong cùng một ví dụ | Ngắt bên trong lời giải; tên Method và bước đầu; vị trí đường nối ở trang tiếp tục |
| P09 | Hai lần mở chương liên tiếp, tiêu đề dài và Objectives dài | Không va chạm; bộ đếm chương, mục, ví dụ và Exercise đặt lại đúng |

P09 nằm trong phần cuối của `pagination.tex` và được đánh dấu bằng chú thích nguồn, không chèn nhãn ca thử vào chính trang mở chương. Tiêu đề dài ở P06/P09 là văn bản thử được ghép từ chủ đề và các mục tiêu học tập của mẫu, không giả làm tiêu đề xuất bản gốc. P03 rút riêng một phép nhân có kết quả thật và ghép các lời giải thích tương ứng để thử độ cao chú giải.

## Chạy lại

Từ thư mục gốc dự án:

```powershell
python tests/visual/build.py --out validation/A3-2026-11-05
```

Trình chạy biên dịch LuaLaTeX tối đa 5 lượt cho mỗi tài liệu, dừng khi mã băm tệp tham chiếu không đổi và không còn yêu cầu chạy lại. PDF, `.aux`, `.log`, `.fls` và đầu ra từng lượt nằm trong thư mục kết quả riêng. Không ghi đè `sample.pdf` và không biên dịch trong bản mốc A1.

Để lưu một lượt kiểm tra mới sau thay đổi gói, đổi `--out` sang thư mục mới. Chạy lại cùng thư mục sẽ cập nhật kết quả và các nhật ký cùng tên; `build-result.json` chỉ rõ các lượt của lần chạy mới nhất.

Không tự động cập nhật các trích đoạn khi sửa gói. Chỉ khi chủ động thay nội dung thử theo `sample.tex`, chạy:

```powershell
python tests/visual/prepare-fixtures.py
```

Lệnh này cập nhật các bản trích và provenance; khi đó cần tạo lại mốc so sánh nội dung, không dùng mốc cũ để kết luận lỗi thiết kế.

## Kết quả A3 và giới hạn

- Bản kiểm tra cuối: `components.pdf` 9 trang; `pagination.pdf` 20 trang. Đây là số trang quan sát ở bản hiện tại, không phải tiêu chí phải giữ sau thiết kế lại.
- Hai tài liệu đều ổn định tham chiếu. Không có lỗi biên dịch, Overfull/Underfull, thiếu ký tự hoặc tham chiếu chưa xác định ở nhật ký cuối. Hai cảnh báo nền `unicode-math`/`mathtools` vẫn có như A2.
- Đã xem ảnh tổng quan toàn bộ hai tài liệu và ảnh chi tiết các tình huống chính. Không suy ra chất lượng thẩm mỹ chỉ từ nhật ký sạch.
- P06 cho thấy dòng thứ hai của tiêu đề mục bắt đầu dưới nhãn số, chưa thẳng hàng với tên mục: đầu vào cho C1.
- P09 cho thấy tiêu đề mở chương dài bị vùng Objectives chồng lên/che nội dung: đầu vào cho D1/D3/D5. Giữ lỗi này trong bộ thử để sau này xác nhận đã sửa, không rút ngắn tên hoặc đổi khoảng cách của gói để che lỗi trong A3.
- Trang 16 của bản stress có đầu trang và số trang nhưng không có nội dung thân: phát sinh từ mở chương ở trang lẻ, không phải dữ liệu thử bị mất.
- Chưa kiểm tra bản in thật hoặc các trình biên dịch khác. A4 sẽ lập bảng theo dõi chất lượng và bộ ảnh mốc chính thức.

Bằng chứng và PDF nằm trong [kết quả A3](../../validation/A3-2026-11-05/README.md).

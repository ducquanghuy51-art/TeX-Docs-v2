# Kết quả xác nhận bộ thử A3

Ngày: 05/11/2026. Gói và `sample.tex`/`sample.pdf` tại gốc dự án không thay đổi: SHA-256 vẫn khớp bản mốc A1.

## Tài liệu và nhật ký

- [components.pdf](components/components.pdf): 9 trang; toàn bộ nội dung mẫu. Văn bản và ảnh kết xuất tại 72 dpi khớp mẫu gốc theo từng trang.
- [pagination.pdf](pagination/pagination.pdf): 20 trang; các tình huống thử có chủ đích.
- [build-result.json](build-result.json): lượt chạy, độ ổn định tham chiếu, cảnh báo cuối và mã băm đầu vào.
- [coverage-observations.json](coverage-observations.json): số trang, vị trí ca thử, nhãn tiếp tục, dãy số Summary và xác nhận nguồn không đổi.
- Trong từng thư mục có ảnh tổng quan `contact-*.png`; `pagination/detail-*.png` là ảnh chi tiết đã xem. Các lỗi thiết kế được tái hiện có chủ đích, không phải PDF mẫu đã sửa.

Lần chạy cuối: components ổn định sau 2 lượt (dùng lại tệp tham chiếu của lần chạy trước); pagination sau 3 lượt. Lần chạy sạch đầu tiên của cả hai tài liệu đều cần 3 lượt. Nhật ký được đánh số theo lần chạy hiện tại; dựa vào `build-result.json` để xác định lượt cuối hợp lệ, không dựa vào tệp có số lớn nhất còn lưu từ lượt chạy trước.

## Quan sát cụ thể ở phiên bản hiện tại

| Ca | Trang | Quan sát |
|---|---|---|
| P01 | 1–2 | Nhãn ca ở trang 1; toàn bộ Example 1 chuyển sang trang 2 |
| P02 | 3–4 | Đề và Method 1 ở trang 3; nhãn Example 2 continued và Method 2 ở trang 4 |
| P03 | 5 | Đề, phép tính và chú giải đầu nhiều dòng ở cùng trang |
| P04 | 6–7 | Summary 7 mục chuyển nguyên khối sang trang 7 |
| P05 | 8–9 | Có nhãn tiếp tục; xác nhận các số mục 1–35 liên tục |
| P06 | 10–11 | Tiêu đề chuyển sang trang 11 cùng đoạn đầu; dòng tiếp của tên mục chưa căn theo tên |
| P07 | 12–13 | Bài tập nhiều cột và công thức rộng trang 12; Review ma trận trang 13 |
| P08 | 14–15 | Example 4 kéo dài sang trang 15, có nhãn tiếp tục |
| P09 | 17–20 | Mở chương 2/3 trang 17/19; mục 2.1/3.1, Example 1 và Exercise 2A/3A được đặt lại đúng |

Tham chiếu cuối tài liệu hiện ra `1.1, 2.1, 3.1.`. Trang 16 là trang chẵn được chèn bởi `cleardoublepage`, vẫn mang đầu trang và số trang theo cách gói hiện tại xử lý.

**Lỗi nguồn được bộ thử phát hiện:** ở trang 17 và 19, tiêu đề chương nhiều dòng đụng vùng Objectives; ở trang 11, dòng thứ hai của tiêu đề mục chưa thẳng hàng với tên mục. Không sửa các lỗi này trong A3. Chúng là mục tiêu đối chiếu cho các bước thiết kế sau.

Hai cảnh báo nền unicode-math/mathtools vẫn có. Không có cảnh báo tràn hộp hoặc lỗi tham chiếu ở nhật ký cuối; điều này không loại trừ va chạm hình ảnh do overlay như ở trang mở chương.

Hướng dẫn nguồn và chạy lại: [A3-NOTES.md](../../tests/visual/A3-NOTES.md).

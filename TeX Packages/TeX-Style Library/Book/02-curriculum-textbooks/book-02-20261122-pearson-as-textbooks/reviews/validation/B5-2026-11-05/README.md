# B5 — Triển khai mặc định 11 pt

Ngày: 05/11/2026. Kết quả: **hoàn thành B5**.

## Thay đổi

- Core có `fontsize` mặc định 11, hỗ trợ 10/10.5/11/12 và báo lỗi khi giá trị không hợp lệ.
- Cùng thang chữ/giãn dòng chính xác của B4, áp dụng muộn trước nội dung để giữ độ thụt em đã khởi tạo ở các thành phần. Không tải lớp thử B4 vào gói.
- `.cls` nhận các alias 10pt/10.5pt/11pt/12pt và chuyển đúng sang khóa gói; tùy chọn sau cùng thắng.
- Core mô-đun và phần core trong gói đơn tệp đồng bộ. Các phần mô-đun còn lại được kiểm tra đồng bộ mã thực thi, không đổi hình học.
- Điều chỉnh công cụ B4 để hồ sơ thử không bị mặc định mới ghi đè.
- Cập nhật `sample.pdf` thành 11 trang. Bản trước B5 được giữ tại `before/sample.pdf`.

Hướng dẫn: [FONT-SIZE-OPTIONS.md](../../FONT-SIZE-OPTIONS.md).

## Xác nhận

| Kiểm tra | Kết quả |
|---|---|
| Components / pagination / typography | 11 / 20 / 1 trang; tham chiếu ổn định |
| So với hồ sơ B4 11 pt | Khớp văn bản và từng pixel 120 dpi ở toàn bộ 32 trang |
| `.sty` so với `.cls`, mẫu đầy đủ | Cùng 11 trang; khớp văn bản và từng pixel 120 dpi |
| Ma trận tùy chọn | 19 trường hợp đạt: mặc định, 4 cỡ, alias lớp, thứ tự tùy chọn, lớp nền, A4/Review và hai trường hợp lỗi mong đợi |
| Đo cỡ thực tế | Đúng thân bài, leading, small, footnotesize; không có khóa cỡ bị truyền sai hoặc tùy chọn toàn cục bị bỏ quên |
| Công cụ thử B4 | Hồ sơ 10,5 pt vẫn chọn đúng cỡ thực tế, độc lập mặc định 11 |
| PDF mẫu chính | 11 trang, ổn định sau 3 lượt, khớp văn bản/ảnh với components B5 |
| Bản mốc A4 | Kiểm tra mã băm, giữ nguyên |

Lượt xác nhận cuối của ba tài liệu thử dùng lại tham chiếu và ổn định sau 2 lượt. Có nhật ký từ lượt chạy trước trong thư mục; `build-result.json` xác định các lượt của lần chạy cuối. Mẫu chính ở gốc chạy đến ổn định riêng bằng `update-sample.py`.

Đã xem ảnh chi tiết trang 2, 5, 9 và 10 của PDF mẫu chính. Toàn bộ ảnh mặc định khớp bản B4 11 pt đã xem ở bước trước; không coi việc chọn mặc định là đã sửa các lỗi bố cục của hồ sơ đó.

## Đánh đổi và vấn đề còn lại

- Chọn 11 pt để cân bằng khả năng đọc và mật độ theo B4; không ép giữ 9 trang của bản 10 pt.
- Giữ một Underfull badness 1024 trong context mở chương ở components và đoạn tương ứng trong pagination (S01). Không Overfull, thiếu ký tự hoặc cảnh báo font mới. Hai cảnh báo nền unicode-math/mathtools vẫn tồn tại mỗi tài liệu.
- Q01–Q04 và S01–S04 chưa được sửa: tiêu đề dài, va chạm mở chương, ngắt Review, trang trống có đầu trang, header Summary đi sớm, ví dụ/cảnh báo ngắt chưa đẹp vẫn thuộc các bước tương ứng. Q05 về tương phản đã sửa ở B2 được giữ.
- Khi xem chi tiết trang 9 ở 11 pt, thấy khoảng trắng nội bộ và đường chia ngang trong Challenge. B5 khớp ảnh B4 nên đây không phải sai khác do cơ chế mới; ghi nhận bổ sung **S05**, xử lý cùng Challenge ở E3. Không đổi nội dung hoặc cấu trúc hộp để che hiện tượng trong B5.
- Cùng số trang không có nghĩa các lớp nền khác nhau có cùng glue danh sách/display. Đã chứng minh tính tương đương của hai đường nạp chuẩn; không mở rộng kết luận cho mọi lớp LaTeX.
- Chưa kiểm tra bản in thật hoặc chạy lại XeLaTeX/pdfLaTeX.

## Tệp bằng chứng

- [comparison-to-B4.json](comparison-to-B4.json): tương đương bản 11 pt đã thử.
- [entry-point-parity.json](entry-point-parity.json): `.cls`/`.sty` khớp PDF đầy đủ; đo hồ sơ thử 10,5.
- [options/results.json](options/results.json): 19 trường hợp tùy chọn và bản lớp đầy đủ.
- [module-sync.json](module-sync.json): đồng bộ các phần mô-đun.
- [build-result.json](build-result.json), [sample-build.json](sample-build.json), [sample-match.json](sample-match.json): biên dịch và đối chiếu mẫu chính.
- `sample-page-02.png`, `sample-page-05.png`, `sample-page-09.png`, `sample-page-10.png`: ảnh chi tiết đã xem.
- `final-source-sha256.json`: mã băm các tệp sản xuất sau B5.

Chạy kiểm tra bộ thử: `python tests/visual/build.py --out validation/<dot-moi> --documents components pagination typography`.

Chạy ma trận tùy chọn: `python tests/visual/check-size-options.py`. Công cụ này ghi vào thư mục options của B5; các biên dịch giá trị 13 cố ý thất bại và được tính là đạt nếu nhận đúng thông báo lỗi.

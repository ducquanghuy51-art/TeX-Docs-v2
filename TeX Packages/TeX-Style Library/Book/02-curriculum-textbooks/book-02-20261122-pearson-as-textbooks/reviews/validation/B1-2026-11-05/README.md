# B1 — Khai báo hệ màu theo vai trò

Ngày: 05/11/2026. Kết quả: **hoàn thành B1**, chưa áp dụng B2.

## Thay đổi

Thêm 7 màu theo vai trò trong `pearson-cp1.sty` và `modules/cp-core.sty`: `cpPaper`, `cpText`, `cpTextMuted`, `cpStructure`, `cpKnowledgeFill`, `cpExplanationFill`, `cpExplanationText`.

Hai khối khai báo đã được xác nhận giống nhau. Các tên màu cũ giữ nguyên giá trị; chưa đổi nơi sử dụng, kiểu hộp, font, tùy chọn hoặc cơ chế ngắt trang. Không alias toàn cục tên cũ sang tên mới vì một số màu cũ phục vụ nhiều chức năng khác nhau.

Bảng vai trò, giá trị HEX và nơi dự kiến sử dụng: [COLOR-ROLES.md](../../COLOR-ROLES.md).

## Xác nhận

- Bộ thử `components` và `pagination` đều biên dịch thành công, ổn định sau 3 lượt LuaLaTeX.
- Số trang vẫn là 9 và 20.
- Toàn bộ **29 trang** khớp văn bản và từng pixel ảnh kết xuất với mốc A4 tại **144 dpi** bằng cùng trình kết xuất PyMuPDF.
- Chỉ còn hai cảnh báo nền unicode-math/mathtools trong mỗi tài liệu; không có lỗi mới trong nhật ký cuối.
- Các hạn chế Q01–Q05 giữ nguyên; B1 không sửa hoặc đóng các vấn đề đó.

Bằng chứng: [build-result.json](build-result.json), [comparison-to-A4.json](comparison-to-A4.json) và nhật ký từng tài liệu trong các thư mục con. PDF ở đây chỉ phục vụ xác nhận đầu ra chưa đổi, không thay thế `sample.pdf` tại gốc dự án.

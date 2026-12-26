# Nhật ký thay đổi `olympiadbook.sty`

## v2.1 — 2026-11-09

Chi tiết từng lỗi và cách kiểm chứng: `DanhGia_olympiadbook_2026-11-09_0952.md`, `DanhGiaLai_olympiadbook_2026-11-09_1223.md`.

### Tuỳ chọn mới

`bleed`, `cropmarks`, `screen`, `mathmacros`, `auxdir`, `fullref`. Khoá mới của `examset`: `tenngan`/`shorttitle`.

### Sửa lỗi nội dung

- `[` ở đầu lời giải không còn bị coi là tiêu đề.
- `similarprob` giữ đúng tiêu đề và đáp số ở mọi chế độ.
- `mode=examonly` không còn lộ lời giải đặt ngoài `problem`.
- Liên kết tới bài toán đúng trang.
- `table`/`figure` trong đề và trong các hộp không còn làm mất nội dung; được đặt tại chỗ.

### In ấn

- TrimBox/BleedBox, phần tràn lề, dấu xén.
- `print=true` có tác dụng cả khi `xcolor` đã nạp trước.
- Tăng tương phản khi in xám.
- PDF có `/Lang`.

### Thiết kế

- Khoảng cách từ đúng trên bìa và trang Phần; tên sách tự giảm cỡ cho vừa bìa; tên Phần ngắt dòng cân đối.
- Mục lục mỗi đề một dòng.
- `font=pagella` đồng bộ chữ và toán trên XeTeX/LuaTeX.
- Đầu trang đúng ở `examstart=flow`; `examstart=right` áp dụng cả Phần 2; lớp `oneside` có bố cục riêng.

### Chịu lỗi

- Kiểm tra giá trị tuỳ chọn, độ khó, điểm, `tongdiem`, độ dài; kiểm tra ngữ cảnh sử dụng.
- Thông báo tập trung trong một bảng, theo `lang`.
- Nhận `diem=1,5`, `tongdiem=20,5` không cần ngoặc.
- Lệnh và định lý do người dùng tự định nghĩa được ưu tiên.

### Bảo trì

- Tài liệu `HuongDan_olympiadbook.md`, bộ kiểm thử `tests/run_tests.py`.
- Dọn mã, thống nhất tên expl3.

### Thay đổi có thể ảnh hưởng tài liệu đã viết

- `[…]` làm tiêu đề phải nằm trên dòng `\begin{solution}`.
- `problem` ngoài `examset`, lồng `examset` hoặc `problem` báo lỗi.
- `table`/`figure` trong đề và các hộp không còn trôi.
- `bleed`, `binding` chỉ nhận độ dài không âm với đơn vị tuyệt đối.
- `font=pagella` nạp `unicode-math` và dùng TeX Gyre Heros.
- `examstart=right` tạo thêm trang trắng ở Phần 2 để lời giải mở ở trang lẻ.

## v2.0 — 2026-10-30

Bản gốc (Master Edition).

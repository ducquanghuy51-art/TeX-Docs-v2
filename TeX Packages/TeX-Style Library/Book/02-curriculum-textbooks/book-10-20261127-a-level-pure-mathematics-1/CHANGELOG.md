# Changelog

Tất cả các thay đổi đáng chú ý của dự án được ghi nhận tại đây.

## [Unreleased]
- Khởi tạo từ `_template-book-project`.

## 2026-11-27: bản dựng M1–M7

- **M1:** khung lớp, option, token (SSOT), font và hiệu chuẩn, Lua.
- **M2:** khổ giấy, lề gương, header, tab, hộp PDF.
- **M3:** văn xuôi, tiêu đề mục, trang mở chương.
- **M4:** toán, công thức hiển thị, phân số, hình vẽ.
- **M5:** Prerequisite, Explore, Worked Example, Key Point, ghi chú lề.
- **M6:** Exercise, Review, Cross-topic, Checklist.
- **M7:** mục lục, khung tiền/hậu truyện, vá xung đột, lớp phủ gỡ lỗi, demo 13 trang, hồi quy.

Lỗi sửa muộn: `\apmsectionbefore` không có tác dụng trong nhóm (M3, sửa ở M6); ảnh mặc định ở chương đầu và bookmark chương không số (M3, sửa ở M7).

Chưa đạt: so pixel dưới 5% trên mọi trang demo ([DoD.md](DoD.md)).

## 2026-11-27: chỉnh chỗ lệch

- **Lớp:** thêm móc chỉnh tay `\apmfirstbase`, `\apmsolskip`, `\apmanswer[thêm]` (mặc định không đổi gì).
- **Demo:** chỉnh khoảng dọc, vị trí ghi chú; ép chữ một câu; thêm hai hình; chừa trống thay cho chữ bị lược. Số trang dưới 5% pixel: 6/13 → 11/13.

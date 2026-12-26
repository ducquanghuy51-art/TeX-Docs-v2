# ĐẶC TẢ GIAO DIỆN LỆNH THỐNG NHẤT (`UNIFIED-API-SPEC` v1.0) — PHƯƠNG ÁN A

> Tài liệu này quy định bộ lệnh & môi trường dùng chung (`\Book...` / `Book...`) theo **Phương án A (Adapter Module trong từng gói)**. Khi đã nạp gói/lớp bất kỳ có tích hợp module `*-unified-api.sty`, người soạn thảo có thể viết phần thân tài liệu hoàn toàn giống nhau và đổi giao diện sách chỉ bằng dòng khai báo đầu file.

---

## 1. Nguyên tắc thiết kế

1. **Tương thích kép (`pdfLaTeX` & `LuaLaTeX`):** Viết bằng `expl3` / `l3keys` / `xparse` chuẩn LaTeX2e hiện đại.
2. **Không phá vỡ API gốc:** Mọi lệnh cũ của từng gói (`\stchapter`, `\cpChapterOpener`, `\chapterimage`, `\topic`,...) giữ nguyên 100%.
3. **Giao diện `key=value` thống nhất:** Tham số mở rộng luôn đi qua `[key=val,...]` để mọi adapter xử lý an toàn (bỏ qua key không áp dụng cho gói đó).
4. **Khối nhiều đoạn là môi trường:** Mọi thành phần có nội dung dài (`BookObjectives`, `BookConcept`, `BookExample`, `BookSolution`, `BookExercise`, `BookSummary`) đều là môi trường `\begin{...}...\end{...}`.

---

## 2. Danh mục 12 Lệnh & Môi trường Chuẩn (v1.0)

| # | Tên chuẩn | Kiểu | Tham số & Key chuẩn | Chức năng |
| :-: | :--- | :---: | :--- | :--- |
| 1 | `\BookSetup{<kv>}` | Lệnh | `title`, `subtitle`, `author`, `year`, `theme` | Thiết lập metadata và cấu hình chung cho tài liệu |
| 2 | `\BookTitlePage[<kv>]{<tiêu đề>}` | Lệnh | `subtitle`, `author`, `year` | Tạo trang bìa / trang tựa đầu sách (tự lấy từ `\BookSetup` nếu không truyền) |
| 3 | `\BookChapter[<kv>]{<tiêu đề>}` | Lệnh | `number`, `short`, `intro`, `summary`, `image` | Mở chương / chủ đề mới (tự tăng số chương nếu bỏ trống `number`) |
| 4 | `\BookSection[<kv>]{<tiêu đề>}` | Lệnh | `number`, `short`, `intro` | Tiêu đề mục lớn trong chương + đoạn dẫn tùy chọn |
| 5 | `BookObjectives` + `\BookItem{<nội dung>}` | Môi trường | `[title=...]` | Danh sách mục tiêu / chuẩn đầu ra / syllabus |
| 6 | `BookConcept` | Môi trường | `[title=..., kind=definition\|theorem\|keypoint]` | Khối định nghĩa, định lý hoặc kiến thức trọng tâm |
| 7 | `BookExample` | Môi trường | `[title=...]` | Khối ví dụ mẫu (Worked Example) |
| 8 | `BookSolution` | Môi trường | `[title=...]` | Lời giải đặt bên trong hoặc ngay sau `BookExample` / bài toán |
| 9 | `BookExercise` + `\BookQuestion{<đề>}` | Môi trường | `[title=..., lead=...]` | Tập bài tập cuối mục / cuối chương |
| 10 | `\BookNote[<kv>]{<nội dung>}` | Lệnh | `title`, `kind=note\|tip\|warning` | Ghi chú lề, mẹo giải nhanh hoặc lưu ý |
| 11 | `BookSummary` | Môi trường | `[title=...]` | Khối tổng kết / ôn tập cuối chương |
| 12 | `\BookPrintSolutions` | Lệnh | *(không tham số)* | Xuất lời giải gom về cuối (no-op an toàn nếu gói in lời giải tại chỗ) |

---

## 3. Trạng thái triển khai thử nghiệm (Pilot 3 gói)

| Dự án | Gói / Lớp | Engine | Module Adapter | File thử nghiệm chung |
| :--- | :--- | :--- | :--- | :--- |
| `book-01` | `stewartvn.sty` | `pdfLaTeX` | [stewartvn-unified-api.sty](01-university-stem-textbooks/book-01-20261122-stewart-textbooks/src/modules/stewartvn-unified-api.sty) | [unified-demo.tex](01-university-stem-textbooks/book-01-20261122-stewart-textbooks/examples/unified-demo.tex) |
| `book-09` | `calcet.cls` | `LuaLaTeX` | [calcet-unified-api.sty](01-university-stem-textbooks/book-09-20261126-calculus-early-transcendental/src/modules/calcet-unified-api.sty) | [unified-demo.tex](01-university-stem-textbooks/book-09-20261126-calculus-early-transcendental/examples/unified-demo.tex) |
| `book-14` | `igcsebook.cls` | `LuaLaTeX` | [igm-unified-api.sty](02-curriculum-textbooks/book-14-20261128-igcsebook/src/modules/igm-unified-api.sty) | [unified-demo.tex](02-curriculum-textbooks/book-14-20261128-igcsebook/examples/unified-demo.tex) |

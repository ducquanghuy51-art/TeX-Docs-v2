# B3 — Vai trò chữ của Pearson CP1

Ngày: 05/11/2026. Khai báo tại `cp-core`, đồng bộ trong gói đơn tệp và các mô-đun.

**Cập nhật B5:** thân bài mặc định hiện là 11 TeX pt, leading 13,2 pt; các cấp chữ tương đối theo hồ sơ B4. Phần ghi “không đổi cỡ trong B3” dưới đây mô tả riêng bước B3. Cách dùng và các lựa chọn cỡ hiện tại: [FONT-SIZE-OPTIONS.md](FONT-SIZE-OPTIONS.md).

## Hệ chữ

| Vai trò | Lệnh | Họ chữ / độ đậm | Nơi dùng |
|---|---|---|---|
| Diễn giải | `\cpBodyFont` | Sans, giữ độ đậm/nghiêng hiện hành | Nội dung diễn giải, Objectives và thẻ mở chương |
| Tiêu đề | `\cpHeadingFont` | Sans đậm | Tên mục, tiểu mục, số chương; tên chương và tên Review dùng thêm `\mdseries` để giữ trọng lượng thường như trước |
| Nhãn | `\cpLabelFont` | Sans đậm | Example, Exercise, Method, số câu/phần, huy hiệu và số mục Summary |
| Chú giải | `\cpAnnotationFont` | Sans, giữ độ đậm/nghiêng hiện hành | Các callout và giải thích từng bước |
| Điều hướng | `\cpNavigationFont` | Sans, thêm đậm/nghiêng theo cấp thông tin | Đầu trang, liên kết, tham chiếu trang, điểm số phụ và hướng dẫn không dùng máy tính |
| Toán | Cấu hình font toán hiện có | TeX Gyre Termes Math trên LuaLaTeX/XeLaTeX nếu có | Ký hiệu, công thức, căn, phân số, tổng, tích phân và các kiểu toán được gói cung cấp |

Thân bài mặc định đổi sang `\sfdefault`, tức TeX Gyre Heros trên hệ Unicode hiện tại. Vì vậy văn bản không cần bọc từng đoạn bằng `\cpBodyFont`. Khi LaTeX dùng `\normalfont`, nó cũng quay về họ sans mặc định mới.

Các lệnh vai trò chỉ chọn họ chữ và, với tiêu đề/nhãn, độ đậm. **Không đổi cỡ chữ hoặc giãn dòng trong B3.** Các mức `\small`, `\footnotesize`, `\Large` và các cỡ tiêu đề cố định đang có vẫn được giữ. B4 mới so sánh các cỡ thân bài 10,5/11/12 pt.

## Đậm, nghiêng và chữ toán

- `\textbf{...}` dùng Heros Bold; `\textit{...}` và `\emph{...}` dùng Heros Italic; tổ hợp đậm/nghiêng dùng Heros BoldItalic.
- Công thức không bị đổi thành `\mathsf`. Không thêm `\boldmath` vào toàn bộ tiêu đề hoặc nội dung đậm.
- Giữ TeX Gyre Termes làm họ roman để `\rmfamily`/`\textrm` tường minh vẫn hoạt động. Những thành phần roman/bold roman được unicode-math sử dụng theo cấu hình hiện có vẫn được giữ; không tuyên bố mọi glyph bên trong biểu thức đều xuất phát từ một tệp font duy nhất.
- Không đổi ngữ nghĩa `\mathrm`, `\mathbf`, `\text`, các toán tử hoặc cách tác giả viết công thức trong B3.

## Phông dự phòng

Giữ cơ chế hiện có: nếu thiếu Heros thì dùng Latin Modern Sans; nếu thiếu Termes Math thì dùng Latin Modern Math. Nhánh pdfLaTeX tiếp tục dùng Helvetica cho sans và bộ toán newtx. Kết quả B3 đã xác nhận bằng LuaLaTeX trên máy hiện tại; chưa kiểm chứng lại XeLaTeX/pdfLaTeX hoặc giả lập môi trường thiếu font.

## Phạm vi

B3 áp dụng vai trò chữ tại các nơi dùng, không chỉ khai báo lệnh chưa được sử dụng. Không thay màu B2, lề, khổ, viền, số cột, tham số ngắt Example/Summary hoặc kích thước nhãn. Việc đổi metric từ Termes sang Heros có thể làm thay đổi xuống dòng và điểm ngắt; phải kiểm tra lại bộ thử, không cố ép kết quả giống ảnh cũ.

Tài liệu kiểm tra riêng: `tests/visual/typography.tex`, gồm chữ thường, đậm, nghiêng, đậm nghiêng, nhấn mạnh, các vai trò, roman tường minh, ma trận và công thức. Font được kiểm tra từ các span văn bản trong PDF, không chỉ từ tên font cài trên máy.


## Vai trò nhãn C2

Ba vai trò chữ nhãn được tách từ \cpLabelFont: \cpStructureLabelFont giữ cấp thân bài, \cpSecondaryLabelFont và \cpQuestionBadgeFont dùng footnotesize. Xem [BADGE-ROLES.md](BADGE-ROLES.md) cho cách áp dụng và tương thích tên lệnh.

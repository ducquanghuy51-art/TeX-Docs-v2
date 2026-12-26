# visual-qa — đối chiếu Phần IV (đo trên `tests/baseline/*.pdf`, XeLaTeX)

Quy ước: **Đạt** = đã đo bằng `check-m3.py`/`pdfinfo`/`pdffonts` trong milestone liên quan; **Chưa đo** = cần PDF mẫu gốc hoặc ảnh chồng 600 dpi (không có trong sandbox).

## IV.1 — Checklist

| STT | Hạng mục | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Khổ trang & lề | Đạt | `pdfinfo`: 612×738; recto 63,3→565,4, verso 47,1→549,3 (đo ở t6/t7) |
| 2 | Cột chính / vùng trái | Đạt | x₀ 206,7 recto / 190,6 verso (M2–M3) |
| 3 | Nhịp baseline | Đạt | thân 12; bài tập 11,4 (đích 11,45), giữa bài 13,4 (13,45); đầu trang 67,0 (M2) |
| 4 | Màu (≤3 %) | Chưa đo | token COL-01..23 khai báo CMYK; chưa lấy mẫu pixel |
| 5 | Header/footer | Đạt | header 42,9; folio 709,8 (t-all) |
| 6 | Phân cấp tiêu đề | Đạt (M3) | |
| 7 | Bộ đếm | Đạt | `0.1`, `0.1.1`, `(n)`, `Figure Ex-1` reset theo khối (GR-25) |
| 8 | Hộp, kẻ, góc | Đạt một phần | Focus: viền hở, thanh nhãn 99,6×12,95; chưa ảnh chồng 600 dpi |
| 9 | Bảng, hình, toán | Đạt (M6) | 19,3/19,4/7,2; hàng 17,2/12,0 |
| 10 | Bài tập & Review | Đạt một phần | heading b=69,0; nhóm +24,0 (ước lượng); số hang +11,8; Making Connections dải x −16,6→631,4, y 79,9→472,5, chữ đầu 94,9 = đỉnh dải + 15,0 |
| 11 | TOC | Đạt (M4) | |
| 12 | Print vs screen | Chưa đo | tùy chọn `print/screen` có từ M1; chưa mở 2 PDF đối chiếu CMYK/RGB |
| 13 | Phông | Đạt | `pdffonts`: mọi phông nhúng, 0 Type 3; ✔ và ■ vẽ bằng TikZ/rule |
| 14 | Z-order mở chương | Đạt (M3) | |

## Warning/Overfull có kiểm soát

| STT | Nội dung | Lý do |
|---|---|---|
| 1 | `calcet-fonts`: Termes Math thiếu → LM Math | sandbox thiếu phông; cài Termes Math trên máy đích |
| 2 | `calcet-floats`: margin figure pushed above the page bottom | hình lề sát đáy được đẩy lên (chủ ý, t6-floats, t-all) |
| 3 | Overfull 16,76 pt trong `focusonconcepts` | `\hfuzz=17bp` cục bộ: tcolorbox đo lại dòng đầu có số treo; đã xem ảnh, không tràn thật |

## Hard cases M7

| STT | Case | Kết quả |
|---|---|---|
| 1 | Focus ngắt qua cột rồi qua trang | Đạt: cạnh bên liền, cạnh trên/dưới chỉ ở đầu/cuối (`t7-hard`) |
| 2 | Answers khi Exercise Set sát đáy | Đạt: Answers sang trang kế (keo 36,2 plus 32); chưa thử đúng khoảng keo co |
| 3 | Bài có hình chiếm cột | Đạt (`t7-exercises`, Figure Ex-1, `\needspace`) |
| 4 | Making Connections dày | Một phần: có cảnh báo khi vượt dải (chưa thử 392,6 đầy) |
| 5 | `solutions=off` | Đạt (`t7-hard-off`: không có Answers) |
| 6 | `oneside` | Đạt (`t7-hard-off`) |

## Chưa kiểm chứng

- **LuaLaTeX**: sandbox thiếu `lualatex-math.sty` và phông; `latexmk -lualatex t-all.tex` chưa chạy được.
- `tests/check-hardcode.sh`: còn 67 dòng chứa hằng số có đơn vị ngoài `calcet-tokens.sty` (nhiều nhất `calcet-exercises.sty` 15, `calcet-boxes.sty` 9); chưa chuyển hết sang token.

# MASTER SPEC + SCL v1 — PHẦN 1/N
**Nguồn:** Calculus Early Transcendentals 10e — Preface (vii–viii), Supplements (ix–x), Acknowledgments (xi–xii)
**Đích:** bộ `.cls`/`.sty` LaTeX (XeLaTeX/LuaLaTeX)
**Quy ước:** `[EXACT]` đọc/đo trực tiếp · `[ESTIMATED]` suy ra, kèm mốc · `[HYPOTHESIS]` chưa đủ bằng chứng (→ Watchlist).
**Đơn vị:** gốc là `bp` (1/72 in); cỡ chữ theo `pt` TeX (1 bp = 1,00375 pt). Tọa độ tính từ góc trên-trái của khổ cắt (TrimBox). "STT" = số thứ tự dòng trong mỗi bảng để tham chiếu ở các phần sau.

---

## A. MASTER TOC

| STT | Mục | Nhóm | Điền ở |
|---|---|---|---|
| 1 | M1 | Khổ trang, lề, lưới, chế độ in | P1 ✔ |
| 2 | M2 | Màu `COL-*` | P1 ✔ |
| 3 | M3 | Typography `TYP-*` | P1 ✔ |
| 4 | M4 | Nét & hình học `STR-*` | P1 ✔ |
| 5 | M5 | Khung trang: slug, header, footer, folio | P1 ✔ |
| 6 | M6 | Mở đầu chương/mục, heading các cấp | P1 ✔ (một phần) |
| 7 | M7 | Đoạn văn, danh sách, run-in, liên kết | P1 ✔ |
| 8 | M8 | Khối đặc biệt: định nghĩa/định lý/ví dụ/cảnh báo/margin note | Phần 2+ |
| 9 | M9 | Công thức, đánh số, chứng minh | Phần 2+ |
| 10 | M10 | Hình, đồ thị, bảng, caption | Phần 2+ |
| 11 | M11 | Bài tập, Quick Check, Focus on Concepts | Phần 2+ |
| 12 | M12 | Mục lục, chỉ mục, phụ lục, đáp án | Phần 2+ |
| 13 | M13 | Ngắt trang, bộ đếm, tham chiếu chéo | Tích lũy |

---

## B. GIẢI PHẪU CHI TIẾT PHẦN 1

### Lớp 1 — Khổ trang, lề & hệ lưới

**1.1 Khổ trang và chế độ in**

| STT | Thông số | Giá trị | Trạng thái |
|---|---|---|---|
| 1 | TrimBox | 612 × 738 bp = 8,5 × 10,25 in | [EXACT] |
| 2 | MediaBox gốc | 720 × 846 bp (slug + dấu cắt ngoài khổ cắt, 54 bp mỗi cạnh) | [EXACT] |
| 3 | Chế độ in | 2 mặt (`twoside`) | [EXACT] |
| 4 | Vị trí mở mục | Mục mới luôn ở trang lẻ (vii, ix, xi); mỗi mục 2 trang; trang cuối mục để trống phần dưới → nhất quán `openright` | [EXACT] |
| 5 | Đánh số trang | La Mã chữ thường, liên tục (vii–xii) | [EXACT] |

**1.2 Khối chữ và lề (đơn vị bp)**

| STT | Loại trang | x₀ khối chữ | x₁ khối chữ | Lề trong | Lề ngoài | Trạng thái |
|---|---|---|---|---|---|---|
| 1 | Lẻ / recto (vii, ix, xi) | 63,3 | 565,4 | 63,3 (trái) | 46,6 | [EXACT] |
| 2 | Chẵn / verso (viii, x, xii) | 47,1 | 549,3 | 62,7 (phải) | 47,1 | [EXACT] |
| 3 | Suy ra: `\textwidth` | 502,2 bp ≈ 504 pt (7 in) | | | | [ESTIMATED] (63,3 + 504 + 47 ≈ 614,3 pt) |
| 4 | Suy ra: lề trong / ngoài | ≈ 63 pt / ≈ 47 pt | | | | [ESTIMATED] |
| 5 | Dịch ngang recto↔verso | 16,1 bp | | | | [EXACT] |

**1.3 Cột chính và vùng trống bên trái**

| STT | Thông số | Giá trị | Trạng thái |
|---|---|---|---|
| 1 | Cột chính văn xuôi | 358,7 bp ≈ 360 pt (5 in); x₀ = 206,7 (recto) / 190,6 (verso) | [EXACT] |
| 2 | Vùng trống trái cột chính | 143,5 bp ≈ 144 pt (2 in) | [EXACT] |
| 3 | Chiều của vùng trống | **Luôn bên trái ở cả recto lẫn verso** (không đảo theo trang) | [EXACT] |
| 4 | Thành phần rộng toàn khối (504 pt) | Khối 3 cột trang xi–xii, đoạn cảm ơn cuối trang xii, tiêu đề phụ trang xi, section heading trang vii | [EXACT] |
| 5 | Margin note thật | Chưa xuất hiện trong 6 trang (Preface nói có) | → WL-09 |

**1.4 Nhịp dòng và khoảng cách**

| STT | Thông số | Giá trị | Trạng thái |
|---|---|---|---|
| 1 | Thân bài | 10/12 pt; baseline cách nhau 12,0 bp; canh đều; hyphenation bật | [EXACT] |
| 2 | `\parindent` | ≈ 11,4 bp (x = 218,1 so với 206,7; ≈ 1,14 em) | [ESTIMATED] |
| 3 | Preface, Acknowledgments | Thụt đầu dòng, `\parskip` = 0 | [EXACT] |
| 4 | Run-in (Preface, trang viii) | 12 pt giữa các đoạn (23,9 bp giữa hai baseline) | [EXACT] |
| 5 | Supplements | Không thụt đầu dòng, `\parskip` ≈ 6 pt (17,9–18,0 bp giữa baseline) | [EXACT] |
| 6 | Dòng "Volume I / Volume II" | Liền nhau (11,9–12,0), cách đoạn trước/sau 6 pt | [EXACT] |

**1.5 Mốc dọc (từ mép trên khổ cắt)**

| STT | Phần tử | Baseline (bp) | Trạng thái |
|---|---|---|---|
| 1 | Running head (verso) | 42,9 | [EXACT] |
| 2 | Dòng thân đầu trang tiếp | 67,0 | [EXACT] |
| 3 | Tiêu đề mở mục | 128,8 | [EXACT] |
| 4 | Dòng thân đầu (Preface, Ack) | 179,0 | [EXACT] |
| 5 | Dòng thân đầu (Supplements) | 185,0 (lệch +6 = `\parskip` Supplements) | [EXACT]; giải thích [HYPOTHESIS] → WL-14 |
| 6 | Folio chân trang mở mục | 719,0 (cách đáy 19,0) | [EXACT] |
| 7 | Baseline thân cuối trang đầy (vii) | 693,8 | [EXACT] |
| 8 | Đỉnh hộp chữ | ≈ 59,2 (baseline 67,0 − ascender 7,8) | [ESTIMATED] |
| 9 | Đáy hộp chữ | ≥ 693,8; chưa chốt `\textheight` | → WL-04 |

### Lớp 2 — Design Tokens

**2.1 Màu**

| STT | ID | CMYK (PDF) | HEX render | Vai trò | Phạm vi |
|---|---|---|---|---|---|
| 1 | COL-01 | 0 / .9 / .9 / .3 [EXACT] | ≈ #B1221F [ESTIMATED] (mẫu pixel khối đỏ) | Đỏ nhấn | Khối mở mục, ô vuông section |
| 2 | COL-02 | 1 / .4 / 0 / 0 [EXACT] | ≈ #127BCA [ESTIMATED] (mẫu pixel PREFACE) | Xanh dương tiêu đề | Tiêu đề mở mục, section heading, tiêu đề phụ Ack |
| 3 | COL-03 | 1 / 0 / .3 / 0 [EXACT] | ≈ #00ABBF [ESTIMATED] (mẫu pixel "Flexibility") | Xanh ngọc | Run-in head Preface |
| 4 | COL-04 | 0 / 0 / 0 / 1 [EXACT] | ≈ #231F20 [ESTIMATED] | Đen chữ thân | Văn bản chính |
| 5 | COL-05 | Gray 0 [EXACT] | #000000 | Đen thuần | Đường kẻ; một số run chữ (bullet, header) |

Ghi chú: chữ thân trộn K100 CMYK và gray 0; coi là sản phẩm quy trình in → dùng một màu đen [HYPOTHESIS]. Màu registration (1,1,1,1) chỉ dùng cho slug/dấu cắt, không thuộc thiết kế.

**2.2 Typography**

| STT | ID | Phông / kiểu | Cỡ / giãn dòng | Màu | Ghi chú |
|---|---|---|---|---|---|
| 1 | TYP-BODY | Times-Roman | 10/12 pt [EXACT] | COL-04 | Canh đều, hyphenation |
| 2 | TYP-IT | Times-Italic | 10 pt | như BODY | Tên sách/sản phẩm (*Calculus*, *WileyPLUS*), phần mềm, đơn vị |
| 3 | TYP-BF | Times-Bold | 10 pt | như BODY | Từ khóa dẫn trong câu/bullet |
| 4 | TYP-BI | Times-BoldItalic | 12 pt [EXACT] | COL-04 | Sub-heading "WileyPLUS" trang x |
| 5 | TYP-OPEN | Formata-Regular, HOA | 27 pt [EXACT] | COL-02 | Tiêu đề mở mục, baseline 128,8 |
| 6 | TYP-SEC | Formata-Medium, HOA | 13,5 pt [EXACT] | COL-02 | Section heading |
| 7 | TYP-RUNIN | Formata-Medium, Title Case | 11 pt [EXACT] | COL-03 | Run-in head |
| 8 | TYP-SUBH | Formata-Medium, Title Case | 10,5 pt [EXACT] | ≈ COL-02 [ESTIMATED] | Tiêu đề phụ trang xi |
| 9 | TYP-LIST | Times-Roman (tên) + Times-Italic (đơn vị) | 8,5/11 pt [EXACT] | COL-04 | Danh sách reviewer, ragged-right |
| 10 | TYP-HEAD | Formata-Bold (folio) + Formata-Medium (tên mục) | 9 pt [EXACT] | COL-05 | Running head trang chẵn |
| 11 | TYP-FOLIO | Formata-Medium | 9 pt [EXACT] | COL-05 | Folio chân trang mở mục |
| 12 | TYP-BUL | Times-Roman "•" | 12 pt [EXACT] | COL-05 | Bullet (1,2× thân bài) |
| 13 | TYP-MATH | MTMI (MathTime Italic) | 10 pt | đen | ε, δ; dấu "/" trong URL |

Họ phông: Serif = Times; Sans = Formata (Berthold, thương mại); Math = MathTime; Mono = chưa xuất hiện.

**2.3 Nét & hình học**

| STT | ID | Thông số | Trạng thái |
|---|---|---|---|
| 1 | STR-01 | Đường kẻ section: 0,996 bp ≈ 1 pt, liền, COL-05, x từ −12,1 đến 640,7 (tràn mép 12,1 bp mỗi bên) | [EXACT] |
| 2 | STR-02 | Khối đỏ mở mục: 71,7 × 107,6 bp (≈ 72 × 108 pt = 1 × 1,5 in); x = 206,7→278,5; y = −10,7→96,9 (tràn lên trên 10,7 bp); không viền, không bo góc | [EXACT] |
| 3 | STR-03 | Ô vuông đỏ đầu section: 23,9 × 23,9 bp (≈ 24 pt); x = 63,2→87,2; y = baseline−14,0 → baseline+9,9 | [EXACT] |
| 4 | STR-04 | Dấu cắt: 0,398 bp, màu registration, dài 18 bp, cách khổ cắt 17,3 bp | [EXACT], không thuộc thiết kế |

### Lớp 3 — Thành phần (`CMP-*`)

| STT | ID | Thành phần | Cấu tạo trực quan | Quy tắc & hành vi | Gợi ý LaTeX |
|---|---|---|---|---|---|
| 1 | CMP-01 | Slug in ấn | Times 10 pt, y ≈ −27 (ngoài khổ cắt): "September 30, 2011 17:46 fpref Sheet number 1 Page number vii cyan magenta yellow black"; bốn chữ cuối tô đúng màu CMYK | Mã proof nhà in. **Bỏ qua, không tái tạo** | — |
| 2 | CMP-02 | Running head (chỉ trang chẵn) | Baseline 42,9; folio La Mã Formata-Bold 9 pt tại x = 47,1 (lề ngoài), cách 10,0 bp, rồi tên mục Formata-Medium 9 pt; không đường kẻ, không số bên phải | "viii Preface", "x Supplements", "xii Acknowledgments". Trang chẵn không có footer. Header trang lẻ không phải mở mục chưa thấy → WL-01 | `fancyhdr`: `\fancyhead[LE]{\textbf{\thepage}\hspace{10bp}\leftmark}` |
| 3 | CMP-03 | Folio chân trang mở mục | Formata-Medium 9 pt, baseline 719,0 (cách đáy 19,0 bp), canh phải tại lề ngoài x₁ = 565,4 | Chỉ ở trang mở mục (vii, ix, xi); các trang này không có header | `\fancypagestyle{plain}` override |
| 4 | CMP-04 | Mở đầu mục | (1) Khối đỏ STR-02, mép trái = cột chính (206,7), tràn lên trên; (2) tiêu đề TYP-OPEN cùng mép trái, baseline 128,8 (cách đáy khối đỏ 31,9 bp); (3) thân bài | Tiêu đề HOA, 1 dòng (ACKNOWLEDGMENTS rộng 261,2 bp < 358,7). Tiêu đề → dòng thân: 50,2 bp (Preface/Ack), 56,2 bp (Supplements) → [HYPOTHESIS] skip sau tiêu đề không triệt tiêu `\parskip`. Tiêu đề 2 dòng → WL-02 | `titlesec` + `tikz` overlay (`remember picture, overlay`, `current page`) hoặc `eso-pic` |
| 5 | CMP-05 | Section heading (ô vuông + đường kẻ tràn lề) | Ô vuông STR-03 x = 63,2→87,2; chữ TYP-SEC bắt đầu x = 93,1 (cách ô vuông 5,9 bp); đường kẻ STR-01 ở y = baseline + 5,4; **ô vuông vẽ đè lên đường kẻ** (kẻ vẽ trước) | Cách đoạn trước ≈ 38,7–39,8 bp (baseline→baseline); cách nội dung sau 29,9 bp. Bắt đầu ở lề trong khối chữ (63,2), không thụt theo cột chính. Trang chẵn → WL-03 | `titlesec` + `tikz`; `\titlespacing*{\section}{0pt}{39bp}{...}` |
| 6 | CMP-06 | Đoạn run-in head | TYP-RUNIN màu COL-03; cách chữ thân ≈ 1 em (9,8–10,0 bp); thân chạy liền; không thụt đầu dòng (x = 206,7) | Các đoạn cách nhau 12 pt. Title Case, giới từ/liên từ viết thường | `titlesec` run-in hoặc macro `\runin{}` |
| 7 | CMP-07 | Danh sách bullet | Bullet TYP-BUL x = 206,1; chữ x = 218,7 (`\leftmargin` ≈ 12 bp); dòng tiếp cùng x = 218,7; `\itemsep` ≈ 3 pt (14,9–15,0 bp giữa baseline) | Đoạn dẫn trước danh sách cách bullet đầu 12 pt. Canh đều. Từ khóa dẫn đầu mục dùng TYP-BF, dấu phẩy/chấm sau từ khóa dùng chữ thường | `enumitem`: `leftmargin=12bp, itemsep=3pt, topsep=12pt, parsep=0pt` |
| 8 | CMP-08 | Khối 3 cột reviewer | Tiêu đề phụ TYP-SUBH x = 63,3; đường kẻ STR-01 ngay dưới (baseline + 5,5; tiêu đề 1: baseline 236,4, kẻ 241,9; tiêu đề 2: baseline 535,9, kẻ 541,4); không ô vuông. Ba cột x₀ = 63,3 / 234,4 / 406,0 (bước 171,2); bề rộng cột ≈ 159,7; `\columnsep` ≈ 11,5 [ESTIMATED] | Mục "Họ tên, *Đơn vị*" (tên Roman, đơn vị Italic); ragged-right, không hyphenation; dòng tiếp thụt 11,9 bp; không khoảng giữa các mục (11 bp liên tục); đọc cột dọc. Trang chẵn dịch 16,1 bp sang trái. Cân cột → WL-05 | `multicol`; `\hangindent=12pt \hangafter=1` |
| 9 | CMP-09 | Sub-heading "WileyPLUS" (trang x) | TYP-BI 12 pt đen, baseline 67,0 (= dòng đầu trang tiếp); dòng thân kế tiếp 79,0 (cách 12) | Heading cấp thấp, không đánh số, không màu. Khoảng trên khi không ở đầu trang → WL-06 | `\subsection*` tùy biến |
| 10 | CMP-10 | Đoạn cảm ơn cuối (trang xii) | Times 10/12, canh đều, toàn khối 504 pt (47,1→549,3), **không thụt đầu dòng**; cách danh sách ≈ 27,5 bp [ESTIMATED] | Có chữ nghiêng *WileyPLUS* | `\noindent` |
| 11 | CMP-11 | Dòng "Volume … ISBN: …" | Dòng riêng, không thụt, canh trái ragged, không gạch nối cuối dòng | Ngắt dòng cứng, parskip 0 giữa hai dòng liền nhau | `\\` + `\raggedright` |

### Lớp 4 — Vi chi tiết Typography

| STT | Chi tiết | Trạng thái |
|---|---|---|
| 1 | Ngoặc kép cong “ ”, nháy cong ’ | [EXACT] |
| 2 | Gạch em (—) không khoảng trắng hai bên ("success—we"); gạch nối "-" trong "built-in", "step-by-step" | [EXACT] |
| 3 | Ligature fi/fl dùng thật (gợi ý `Ligatures=TeX` trong fontspec) | [EXACT] |
| 4 | Khoảng trắng sau dấu chấm câu rộng hơn khoảng thường (`\nonfrenchspacing`) | [EXACT] |
| 5 | Toán nội dòng "ε-δ" dùng MathTime Italic; công thức hiển thị chưa có | [EXACT] → WL-07 |
| 6 | Dấu "/" trong URL lấy từ MTMI, có khoảng nhỏ hai bên, cho phép ngắt dòng sau "/" (gợi ý `\Urlmuskip` hoặc `xurl` + `\hskip 0.1em`) | [EXACT] |
| 7 | "*WileyPLUS*:" — chữ nghiêng, dấu ":" Roman; "ISBN:" dấu hai chấm sát chữ | [EXACT] |
| 8 | Bullet tròn đặc 12 pt, canh theo baseline thân bài | [EXACT] |
| 9 | Hyphen cứng ngắt đúng chỗ ("instructor-/selecting") | [EXACT] |
| 10 | Folio La Mã chữ thường | [EXACT] |

### Lớp 5 — Quy tắc ẩn & ngoại lệ

| STT | Quan sát | Xử lý khi dựng cls | Trạng thái |
|---|---|---|---|
| 1 | Dòng thân đầu trang mở mục lệch 6 bp (Supplements 185,0 vs 179,0) | Giữ `\parskip` sau tiêu đề không triệt tiêu | [EXACT]; nguyên nhân [HYPOTHESIS] |
| 2 | Bold không nhất quán: "**The Student Study Guide**" đậm cả "The"; "The **Student Solutions Manual**", "The **Instructor's Manual**" chỉ đậm phần tên | Coi là lỗi bản gốc; macro `\keyterm{}` chỉ đậm phần tên | [EXACT] |
| 3 | Trang x có MediaBox = TrimBox, không slug/dấu cắt | Sản phẩm ghép file, bỏ qua | [EXACT] |
| 4 | Hai loại đen (K100 CMYK và gray 0) trộn lẫn | Dùng một đen duy nhất | [EXACT]; ý đồ [HYPOTHESIS] |
| 5 | Run-in màu COL-03 chỉ ở Preface; Supplements dùng bold Times đen | Màu nhấn phụ thuộc loại khối | [EXACT] |
| 6 | Trang chẵn không footer; trang mở mục không header | Dùng hai page style khác nhau | [EXACT] |
| 7 | Vùng trống 2 in bên trái cột chính trống ở mọi trang | Chưa thấy margin note | [EXACT] |

---

## C. SỔ CÁI NHẤT QUÁN — SCL v1

### C1. Token & Component Registry

| STT | ID | Tên | Thông số cốt lõi đã chốt | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| 1 | GEO-01 | Khổ trang | 612×738 bp (8,5×10,25 in), 2 mặt, openright | [EXACT] | P1 |
| 2 | GEO-02 | Khối chữ | 504 pt (≈502,2 bp); lề trong ≈63 pt, ngoài ≈47 pt; dịch 16,1 bp recto↔verso | [EXACT]/[ESTIMATED] | P1 |
| 3 | GEO-03 | Cột chính | 360 pt (358,7 bp); vùng trống trái 144 pt; không đảo theo chẵn/lẻ | [EXACT] | P1 |
| 4 | GEO-04 | Lưới dọc | Baseline 12 pt; dòng đầu trang tiếp 67,0; header 42,9; folio mở mục 719,0 | [EXACT] | P1 |
| 5 | COL-01 | Đỏ | CMYK 0/.9/.9/.3 ≈ #B1221F | [EXACT]/[ESTIMATED] | P1 |
| 6 | COL-02 | Xanh dương | CMYK 1/.4/0/0 ≈ #127BCA | [EXACT]/[ESTIMATED] | P1 |
| 7 | COL-03 | Xanh ngọc | CMYK 1/0/.3/0 ≈ #00ABBF | [EXACT]/[ESTIMATED] | P1 |
| 8 | COL-04 | Đen thân | CMYK 0/0/0/1 ≈ #231F20 | [EXACT]/[ESTIMATED] | P1 |
| 9 | COL-05 | Đen thuần | Gray 0 = #000000 | [EXACT] | P1 |
| 10 | TYP-BODY | Thân | Times 10/12, canh đều, hyphenation | [EXACT] | P1 |
| 11 | TYP-OPEN | Tiêu đề mở mục | Formata-Regular 27 pt HOA, COL-02, baseline 128,8 | [EXACT] | P1 |
| 12 | TYP-SEC | Section | Formata-Medium 13,5 pt HOA, COL-02 | [EXACT] | P1 |
| 13 | TYP-RUNIN | Run-in | Formata-Medium 11 pt, COL-03, cách chữ 1 em | [EXACT] | P1 |
| 14 | TYP-SUBH | Tiêu đề phụ | Formata-Medium 10,5 pt, ≈COL-02 | [EXACT]/[ESTIMATED] | P1 |
| 15 | TYP-BI | Sub-heading | Times-BoldItalic 12 pt, đen | [EXACT] | P1 |
| 16 | TYP-LIST | Danh sách tên | Times 8,5/11; tên Roman, đơn vị Italic; ragged-right | [EXACT] | P1 |
| 17 | TYP-HEAD | Header | Formata-Bold 9 (folio) + Medium 9 (tên), cách 10 bp | [EXACT] | P1 |
| 18 | TYP-FOLIO | Folio chân | Formata-Medium 9 pt | [EXACT] | P1 |
| 19 | TYP-BUL | Bullet | Times "•" 12 pt | [EXACT] | P1 |
| 20 | TYP-MATH | Toán | MathTime Italic (MTMI) 10 pt | [EXACT] | P1 |
| 21 | STR-01 | Đường kẻ section | 0,996 bp, #000, tràn mép 12,1 bp mỗi bên | [EXACT] | P1 |
| 22 | STR-02 | Khối đỏ mở mục | 71,7×107,6 bp, tràn trên 10,7 bp, x₀ = 206,7 | [EXACT] | P1 |
| 23 | STR-03 | Ô vuông section | 23,9×23,9 bp, x = 63,2, vẽ đè lên đường kẻ | [EXACT] | P1 |
| 24 | CMP-01 | Slug in ấn | Bỏ qua | [EXACT] | P1 |
| 25 | CMP-02 | Running head chẵn | Folio bold + tên mục, outer-left, baseline 42,9 | [EXACT] | P1 |
| 26 | CMP-03 | Folio mở mục | Outer-right, baseline 719,0, không header | [EXACT] | P1 |
| 27 | CMP-04 | Mở mục | Khối đỏ → tiêu đề → thân | [EXACT] | P1 |
| 28 | CMP-05 | Section heading | Ô vuông + chữ + kẻ tràn lề; 39 bp trước, 29,9 bp sau | [EXACT] | P1 |
| 29 | CMP-06 | Đoạn run-in | Run-in + 1 em + thân; 12 pt giữa các đoạn | [EXACT] | P1 |
| 30 | CMP-07 | Bullet list | leftmargin 12 bp, itemsep 3 pt, topsep 12 pt | [EXACT] | P1 |
| 31 | CMP-08 | Khối 3 cột reviewer | Cột x₀ 63,3/234,4/406,0; hanging 11,9; bước 171,2 | [EXACT]/[ESTIMATED] | P1 |
| 32 | CMP-09 | Sub-heading WileyPLUS | TYP-BI, baseline = dòng đầu trang | [EXACT] | P1 |
| 33 | CMP-10 | Đoạn cảm ơn cuối | Toàn khối 504 pt, không thụt đầu dòng | [EXACT] | P1 |
| 34 | CMP-11 | Dòng ISBN | Ngắt dòng cứng, parskip 0, ragged | [EXACT] | P1 |

### C2. Global Rules

| STT | ID | Quy tắc toàn cục |
|---|---|---|
| 1 | GR-01 | Ngôn ngữ nguồn: tiếng Anh; chữ thân canh đều, hyphenation bật |
| 2 | GR-02 | Đơn vị gốc `bp`; cỡ chữ theo `pt` TeX (1 bp = 1,00375 pt) |
| 3 | GR-03 | Chế độ 2 mặt; mục mới bắt đầu trang lẻ |
| 4 | GR-04 | Folio La Mã chữ thường; trang mở mục có folio chân ở lề ngoài, trang chẵn có header ở lề ngoài |
| 5 | GR-05 | Màu nhấn: đỏ (khối), xanh dương (tiêu đề), xanh ngọc (run-in), in bằng CMYK |
| 6 | GR-06 | Mọi đường kẻ section tràn hai mép khổ cắt; ô vuông đỏ đè lên đường kẻ |
| 7 | GR-07 | Khoảng cách: dòng 12 pt; 12 pt giữa đoạn run-in; 6 pt giữa đoạn Supplements; 3 pt giữa bullet |
| 8 | GR-08 | Ligature fi/fl bật; khoảng trắng sau câu rộng hơn (không `\frenchspacing`) |
| 9 | GR-09 | Slug và dấu cắt không phải thiết kế, loại bỏ |
| 10 | GR-10 | Toolchain gợi ý: XeLaTeX/LuaLaTeX; `geometry`, `fancyhdr`, `titlesec`, `enumitem`, `tikz`, `multicol`; Times → TeX Gyre Termes; Formata (thương mại) cần phông thay thế → WL-08 |

### C3. Watchlist

| STT | ID | Cần kiểm chứng ở Phần 2..N |
|---|---|---|
| 1 | WL-01 | Header/footer của trang lẻ không phải trang mở mục (giả thuyết: folio ở lề ngoài phải, tên mục bên cạnh) |
| 2 | WL-02 | Tiêu đề mở mục 2 dòng (căn lề, khoảng cách tới thân bài) |
| 3 | WL-03 | Section heading trên trang chẵn (ô vuông và đường kẻ có dịch 16,1 bp theo khối chữ không) |
| 4 | WL-04 | `\textheight` thật: cần trang đầy; kiểm tra lề dưới |
| 5 | WL-05 | Quy tắc cân cột trong khối 3 cột (cân bằng hay đổ tuần tự) |
| 6 | WL-06 | Sub-heading TYP-BI khi không ở đầu trang: khoảng trên/dưới |
| 7 | WL-07 | Công thức hiển thị: đánh số, căn lề, `\abovedisplayskip`, phông MathTime thay thế |
| 8 | WL-08 | Phông Formata: tìm phông thay thế mã nguồn mở, so khớp độ rộng ("PREFACE" 106,0 bp ở 27 pt) |
| 9 | WL-09 | Margin notes thật: chiều rộng ≈ 144 − 11,5 ≈ 132 pt [HYPOTHESIS] |
| 10 | WL-10 | Bộ đếm chương/mục/công thức/hình: reset theo chương hay liên tục |
| 11 | WL-11 | Hộp định lý/định nghĩa/ví dụ: nền, viền, thanh nhấn, ngắt trang |
| 12 | WL-12 | Dấu kết chứng minh, ký hiệu toán đặc thù, caption hình/bảng |
| 13 | WL-13 | Run-in COL-03 có dùng ngoài Preface không; "đen thuần" so với K100 |
| 14 | WL-14 | Dòng thân đầu mở mục lệch 6 bp (giả thuyết `\parskip`) — kiểm chứng ở mở chương có parskip khác |

---

## D. GIỚI HẠN CỦA PHẦN 1

- HEX là màu đo từ ảnh render, không phải giá trị gốc; **CMYK mới là giá trị đáng tin**.
- Chưa có trang đầy, công thức, hình, hộp hay margin note nào, nên `\textheight` và toàn bộ M8–M12 chờ các phần sau.

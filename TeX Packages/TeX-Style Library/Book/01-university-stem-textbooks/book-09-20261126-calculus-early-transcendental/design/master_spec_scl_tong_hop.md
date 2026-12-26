# MASTER SPEC + SCL — TỔNG HỢP PHẦN 1–7
**Sách:** Calculus: Early Transcendentals, 10th Edition (phân tích đảo ngược để dựng `.cls`/`.sty` XeLaTeX/LuaLaTeX).
**Cách đọc:** các phần xếp theo thứ tự gửi; Phần 1 là nền (Master Spec + SCL v1), Phần 2–7 là các bản delta (SCL v2–v7). Quy tắc áp dụng: nếu hai phần mâu thuẫn, **phần sau thắng**; Phần 5 đã được đính chính ở Phần 7. Watchlist còn hiệu lực nằm ở mục C2 của **Phần 7**.

## Mục lục

1. [Phần 1 — Preface, Supplements, Acknowledgments](#phan-1)
2. [Phần 2 — TOC](#phan-2)
3. [Phần 3 — Chapter, Section, Subsection](#phan-3)
4. [Phần 4 — Figure, Table, Example, Technology Mastery, Box](#phan-4)
5. [Phần 5 — Quick Check, Exercise Set, Focus on Concepts](#phan-5)
6. [Phần 6 — Biography Box](#phan-6)
7. [Phần 7 — Chapter Review Exercises, Chapter Making Connections](#phan-7)

---

<a id="phan-1"></a>

# ══════ PHẦN 1 — PREFACE, SUPPLEMENTS, ACKNOWLEDGMENTS ══════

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

---

<a id="phan-2"></a>

# ══════ PHẦN 2 — TOC ══════

# DELTA AUDIT + SCL v2 — PHẦN 2/N
**Nguồn:** Calculus Early Transcendentals 10e — Contents (xiii–xvii, 5 trang)
**Chế độ:** Incremental Delta Auditor (chỉ ghi phần mới/tinh chỉnh/nâng cấp/mâu thuẫn so với Phần 1; xem `master_spec_scl_phan1.md`).
**Quy ước:** `[EXACT]` · `[ESTIMATED]` · `[HYPOTHESIS]`; thẻ phép toán `[NEW]` `[REFINED]` `[PROMOTED]` `[CONFLICT]`. Đơn vị `bp`, tọa độ từ góc trên-trái khổ cắt (612×738 bp). "STT" = số thứ tự dòng trong mỗi bảng.
**Loại trang trong Phần 2:** xiii = lẻ mở mục; xiv, xvi = chẵn; xv, xvii = lẻ tiếp theo.

---

## A. Giải mã Watchlist từ lượt trước

| STT | ID | Kết quả | Trạng thái |
|---|---|---|---|
| 1 | WL-01 | Header trang lẻ tiếp theo (xv, xvii) = "Contents  xv", canh phải tại x₁ = 565,4, baseline 42,9; tên mục Formata-Medium 9 + folio Formata-Bold 9, cách 10,0 bp. Đối xứng gương của trang chẵn | `[RESOLVED]` |
| 2 | WL-02 | Tiêu đề mở mục 2 dòng: chưa gặp ("CONTENTS" 1 dòng) | `[OPEN]` |
| 3 | WL-03 | Heading có ô vuông + kẻ trên trang chẵn: dịch trọn 16,1 bp cùng khối chữ (ô vuông 154,8 so với 170,8; kẻ bắt đầu 142,8 so với 158,9; chữ 190,6 so với 206,7) | `[RESOLVED]` |
| 4 | WL-04 | `\textheight`: trang đầy nhất ở đây kết thúc baseline ≈ 679, thấp hơn mốc 693,8 của Phần 1 | `[OPEN]` |
| 5 | WL-05 | Cân cột nhiều cột: TOC không có cột | `[OPEN]` |
| 6 | WL-06 | `TYP-BI` giữa trang: không gặp | `[OPEN]` |
| 7 | WL-07 | Công thức hiển thị: không gặp | `[OPEN]` |
| 8 | WL-08 | Phông Formata: có thêm mẫu đo (B.2) nhưng chưa chốt phông thay thế | `[OPEN]` (đã bổ sung dữ liệu) |
| 9 | WL-09 | Margin note thật: không gặp; vùng trống 2 in bên trái cột chính vẫn trống ở cả 5 trang | `[OPEN]` |
| 10 | WL-10 | Chương đánh số bắt đầu từ 0; mục dạng `chương.mục`, hai chữ số ("5.10", "9.10", "10.1"); chưa có hành vi reset | `[OPEN]` (đã có dữ liệu định dạng) |
| 11 | WL-11 | Hộp định lý/ví dụ: không gặp | `[OPEN]` |
| 12 | WL-12 | Dấu kết chứng minh/caption: không gặp | `[OPEN]` |
| 13 | WL-13 | COL-03 (xanh ngọc) không dùng trong TOC; đen thân vẫn trộn K100 và gray 0 (B.1) | `[OPEN]` (đã bổ sung dữ liệu) |
| 14 | WL-14 | Dòng thân đầu mở mục: TOC mở bằng kẻ + ô vuông, không có dòng thân → không kiểm chứng được | `[OPEN]` |

---

## B. Nhật ký Delta

### B.1 — M2 Màu & M4 Nét

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` `COL-06` | Trắng, gray 1 = #FFFFFF. Dùng cho chữ số chương trong ô vuông đỏ. `[EXACT]` |
| 2 | `[REFINED]` `COL-01` | Dùng thêm cho: số mục (0.1, 4.2…), chữ cái phụ lục (A–L), dòng "ANSWERS TO ODD-NUMBERED EXERCISES"/"INDEX" |
| 3 | `[REFINED]` `COL-02` | Dùng thêm cho: tiêu đề chương TOC, tiêu đề phụ lục, tên web appendix/project |
| 4 | `[REFINED]` `COL-04`/`COL-05` | Quy luật trộn đen rõ hơn: tiêu đề mục (Formata-Regular 10 pt) và số trang mục (9 pt) là K100 (CMYK 0/0/0/1); số trang chương (11 pt) và tên khối "APPENDICES", "WEB APPENDICES", "WEB PROJECTS" là gray 0. Vẫn nên gộp thành một đen |
| 5 | `[PROMOTED]` `STR-01` | Độ dày 1,0 bp (Phần 1 đo 0,996): cùng một nét ~1 pt. `ESTIMATED -> EXACT` |
| 6 | `[CONFLICT]` → `[NEW]` `STR-05` | Đường kẻ TOC khác đường kẻ heading Phần 1. Phần 1 (`STR-01`, recto): x = −12,1 → 640,7 (tràn cả hai mép). TOC: recto x = 158,9 → 643,1; verso x = 142,8 → 627,0. Chiều dài cố định 484,2 bp, neo trái = cột chính − 47,8 bp, phần phải tràn khỏi mép phải khổ cắt (+31,1 recto, +15,0 verso). *Nguyên nhân:* hai kiểu kẻ thuộc hai loại thành phần (heading mục ở lề trong khối chữ so với hàng chương trong mục lục), không phải lỗi. *Quy tắc tổng quát:* `STR-01` = kẻ tràn 2 mép dùng cho `CMP-05`; `STR-05` = kẻ neo trái theo cột dùng cho `CMP-12`. `[EXACT]`; lý do tràn phải ở verso là `[HYPOTHESIS]` → WL-15 |
| 7 | `[REFINED]` `STR-03` | Ô vuông đỏ 23,9×23,9 bp là token chung: Phần 1 (heading mục, x = 63,2) và TOC (x = 170,8 recto / 154,8 verso). Vị trí dọc khác nhau (xem `CMP-12`) |
| 8 | `[NEW]` `STR-06` | Hai ô icon 23,9–24,7 bp: (a) nền đỏ `COL-01` + icon chuột máy tính vẽ vector (7 đường cong), x = 170,7→194,6, y = 252,1→276,0; (b) ảnh raster JPEG CMYK 52×50 px (≈ 152×150 ppi), 24,7×23,9 bp, tại x = 170,6, y = 494,9; hình mặt trời mọc, không nền đỏ. `[EXACT]` kích thước/vị trí; nội dung icon cần trích ảnh gốc hoặc vẽ TikZ gần đúng |

### B.2 — M3 Typography
Họ Formata nay có thêm **Formata-Light** và **Formata-Italic** (ngoài Regular, Medium, Bold). TOC không dùng Times (chỉ Formata + MTMI).

| STT | Thẻ | ID | Thông số | Ghi chú |
|---|---|---|---|---|
| 1 | `[NEW]` | `TYP-TOCCH` | Formata-Medium 12 pt, HOA, `COL-02`; số chương trong ô: Formata-Medium 14 pt, `COL-06`, canh giữa ô (1 chữ số x = 178,7–186,9; 2 chữ số x = 175,0–190,7; tâm ≈ 182,8) | Baseline tiêu đề = kẻ + 14,9; baseline số = tiêu đề − 0,5. Số trang chương: Formata-Medium 11 pt, gray 0, cách tiêu đề 9,9–10,0 bp |
| 2 | `[NEW]` | `TYP-TOCSEC` | Số mục: Formata-Medium 10 pt `COL-01`; tiêu đề: Formata-Regular 10 pt `COL-04`, Title Case; số trang: Formata-Medium 9 pt `COL-04`, cách tiêu đề 7,0 bp. Giãn dòng 13,95 bp ≈ 14 pt | Số mục → tiêu đề: khoảng cố định 7,7 bp sau số (không phải tab cột): "0.1" tiêu đề x = 228,5; "7.7" x = 227,3; "9.10" x = 233,9 |
| 3 | `[NEW]` | `TYP-TOCAPP` | Chữ cái phụ lục: Formata-Medium 12 pt `COL-01`, x = 206,7; tiêu đề: Formata-Medium 12 pt HOA `COL-02`, x = 224,7 (cố định, 18,0 từ lề cột); số trang: Formata-Medium 11 pt K100, cách tiêu đề 8,4 bp. Tiêu đề 2 dòng: pitch 13,9 | Dòng thứ hai thụt tại x = 224,7 |
| 4 | `[NEW]` | `TYP-TOCLT` | Formata-Light 12 pt HOA `COL-01` ("ANSWERS TO ODD-NUMBERED EXERCISES", "INDEX"); số trang Formata-Medium 11 pt (A45, I-1) | Khác `TYP-TOCAPP`: nét mảnh, không chữ cái đầu |
| 5 | `[NEW]` | `TYP-TOCBLK` | Formata-Medium 12 pt đen (gray 0): "APPENDICES", "WEB APPENDICES (online only)", "WEB PROJECTS: Expanding the Calculus Horizon (online only)"; phần "(online only)" và "Expanding the Calculus Horizon" không HOA | Tiêu đề khối, khác màu `COL-02` của tiêu đề chương |
| 6 | `[NEW]` | `TYP-TOCDESC` | Formata-Regular 10/12 pt đen + Formata-Italic 10 pt cho *WileyPLUS*; dấu "/" trong URL lấy từ MTMI (`TYP-MATH`) | Dòng URL x₁ = 583,9, vượt lề phải khối chữ 18,5 bp (overfull có chủ đích hoặc URL không ngắt được) |
| 7 | `[REFINED]` | `TYP-OPEN` | "CONTENTS" cùng thông số (Formata-Regular 27 pt, baseline 128,8, x = 206,7); rộng 130,6 bp | Mẫu cho WL-08 |
| 8 | `[REFINED]` | `TYP-HEAD`/`TYP-FOLIO` | Mẫu độ rộng Formata-Medium 12 pt: "APPENDICES" = 71,3 bp; "TRIGONOMETRY REVIEW" = 137,5 bp | Dùng để so khớp phông thay thế (WL-08) |

### B.3 — M1 Hình học

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[PROMOTED]` GEO-02/03 | Cả 3 loại trang xác nhận: recto cột chính x₀ = 206,7; verso x₀ = 190,6; dịch 16,1. Vùng trống 2 in bên trái vẫn trống. Nhận định "không đảo theo chẵn/lẻ": `ESTIMATED -> EXACT` |
| 2 | `[NEW]` GEO-05 | Độ rộng dòng TOC ≈ x₁ khối chữ (565,4 recto / 549,3 verso). Bằng chứng: tiêu đề "9.10 … Modeling with / Taylor Series 678" và "10.1 … Arc Length for / Parametric Curves 692" bị ngắt vì không đủ chỗ cho "từ + số trang"; dòng dài nhất không bị ngắt kết thúc ở x = 546 (mục 11.1). `[HYPOTHESIS]` (khoảng giới hạn 546–576 bp) → WL-16 |
| 3 | `[NEW]` | Ngắt dòng tiêu đề: dòng sau thụt đúng vị trí tiêu đề của dòng trước (hanging theo chữ, không theo số); số trang gắn liền cuối dòng cuối. Mục 4.3 ngắt dù còn chỗ → có thể ngắt tay. `[EXACT]`/`[HYPOTHESIS]` |
| 4 | `[REFINED]` GEO-04 | Dòng đầu trang tiếp luôn ở baseline 67,0 (xv: mục 7.7 tại 67,0); kẻ đầu trang tiếp ở y = 62,7, ô vuông trên cùng y = 60,3; baseline số chương = 77,1. Trang mở mục: kẻ đầu tiên y = 227,5 (cách baseline tiêu đề CONTENTS 98,7) |

### B.4 — M5 Khung trang

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[REFINED]` `CMP-02` | Biến thể trang lẻ tiếp theo: header canh phải x₁ = 565,4, thứ tự tên mục rồi folio ("Contents  xv"); không footer. (Trang chẵn ở Phần 1: folio rồi tên mục, canh trái.) Quy tắc tổng quát: folio luôn ở góc ngoài, tên mục kề bên trong |
| 2 | `[PROMOTED]` `CMP-03` | Trang xiii (mở mục, lẻ): folio chân trang canh phải, baseline 719,0, Formata-Medium 9. `HYPOTHESIS -> EXACT` |
| 3 | `[PROMOTED]` GR-03 | Mục Contents bắt đầu trang lẻ (xiii) ngay sau Acknowledgments (kết thúc xii). Xác nhận `openright`. `HYPOTHESIS -> EXACT` |
| 4 | `[REFINED]` `CMP-01` | Slug TOC: "September 30, 2011 18:19 ftoc Sheet number 1–5 Page number xiii–xvii". Vẫn bỏ qua |

### B.5 — M6/M7 Thành phần mới

| STT | Thẻ | ID | Mô tả |
|---|---|---|---|
| 1 | `[NEW]` | `CMP-12` | **Hàng chương TOC.** *Cấu tạo (dọc):* kẻ `STR-05` ở y = R; ô vuông `STR-03` từ R − 2,4 đến R + 21,5 (kẻ chạm gần đỉnh ô, khác `CMP-05` có kẻ gần đáy); số chương `TYP-TOCCH` trắng canh giữa ô; tiêu đề chương tại x = col₀ (206,7 recto / 190,6 verso), baseline R + 14,9; khoảng ô → chữ = 12,0 (194,7 → 206,7). *Hành vi:* tiêu đề 2 dòng: dòng sau cùng x với dòng đầu (không thụt), pitch 14,0, số trang ở cuối dòng cuối (chương 6, 8). Mục đầu tiên dưới hàng chương: baseline = baseline tiêu đề + 15,0 (14,9 nếu 1 dòng). *Gợi ý:* `titlesec`/`titletoc` + `tikz` overlay, hoặc `tocloft` với `\cftchapfont`, `\cftchapaftersnum`; ô vuông bằng TikZ `\node[fill=COL-01]` |
| 2 | `[NEW]` | `CMP-13` | **Mục TOC (chương.mục).** Số mục đỏ + khoảng 7,7 bp + tiêu đề + 7,0 bp + số trang; không chấm dẫn, số trang không canh phải mà theo ngay sau chữ. Pitch 13,95 bp; không khoảng cách giữa các mục. Mục ngắt dòng: dòng 2 thụt tại x tiêu đề, pitch 11,9–12,0 (4.3: 120,5 → 132,4; 9.10: 377,6 → 389,6). *Gợi ý:* `titletoc` (`\titlecontents`) với nhãn đỏ tự giãn theo độ rộng số, `\contentslabel`, hoặc `tocloft` với `\cftsecnumwidth` tự động, `\cftsecleader` rỗng |
| 3 | `[NEW]` | `CMP-14` | **Mục phụ lục (A–D).** Chữ cái đỏ `TYP-TOCAPP` + tiêu đề xanh HOA tại x = 224,7 + số trang dạng "A1". Pitch 20,9–21,0 giữa các mục 1 dòng. Khối mở bằng `CMP-12` biến thể: ô vuông chứa chữ "A" (trắng), tiêu đề "APPENDICES" đen `TYP-TOCBLK` |
| 4 | `[NEW]` | `CMP-15` | **Answers / Index.** `TYP-TOCLT` đỏ nét Light HOA tại x = 206,7 (không chữ cái đầu), số trang cách 10,0; cách mục D 30,9; hai dòng cách nhau 20,9 |
| 5 | `[NEW]` | `CMP-16` | **Khối web (Web Appendices, Web Projects).** Kẻ `STR-05` + icon `STR-06` thay ô số; tiêu đề đen `TYP-TOCBLK` tại baseline kẻ + 14,9; đoạn mô tả `TYP-TOCDESC` 2 dòng (pitch 12,0); mục web appendix = chữ cái đỏ + tiêu đề xanh HOA như `CMP-14` (E–L, pitch 20,9); mục web project = chỉ tiêu đề xanh HOA tại x = 224,7, không chữ cái, không số trang |
| 6 | `[REFINED]` | `CMP-05` | Không đổi. Lưu ý `CMP-12` là biến thể kẻ ở trên chữ (kẻ → ô vuông → chữ), `CMP-05` kẻ ở dưới chữ |

### B.6 — M13 Quy tắc ngắt trang & khoảng cách

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` | Chương có thể tách qua trang giữa các mục: chương 7 (7.1–7.6 ở xiv; 7.7–7.8 ở xv). Trang tiếp tục không lặp hàng chương, không "(continued)". `[EXACT]` |
| 2 | `[NEW]` | Khoảng từ baseline mục cuối đến kẻ chương kế tiếp không cố định: 20,6 / 22,1 / 23,0 / 23,1 / 27,0 bp trên các mẫu đo; baseline chương kế = kẻ + 14,9 (hằng). Danh nghĩa ≈ 23 bp. `[HYPOTHESIS]` keo dọc co giãn → WL-17 |
| 3 | `[NEW]` | Trang xvi kết thúc ở chương 15 (baseline cuối ≈ 658, `[ESTIMATED]` từ ảnh render); khối phụ lục sang trang xvii dù còn chỗ trống ≈ 36 bp tính tới mốc 693,8. `[HYPOTHESIS]`: khối phụ lục buộc sang trang mới hoặc cần chỗ cho kẻ + ít nhất một mục (`\needspace`) → WL-18 |
| 4 | `[NEW]` | Không chấm dẫn, không kẻ ngang giữa các mục; chỉ có kẻ trên mỗi chương/khối. `[EXACT]` |

### B.7 — Vi chi tiết Typography (Lớp 4)

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` | Dấu chấm phẩy ";" ngăn các cụm trong tiêu đề ("Inverse Functions; Inverse Trigonometric Functions"), không khoảng trắng đặc biệt |
| 2 | `[NEW]` | "L’Hôpital’s Rule" dùng ô có dấu mũ và nháy cong ’; "Stokes’ Theorem" (nháy kết thúc không có s) |
| 3 | `[NEW]` | Số trang phụ lục dạng "A1", "A13", "I-1": chữ + số liền, gạch nối ngắn trong "I-1", không khoảng trắng |
| 4 | `[NEW]` | Tiêu đề chương HOA toàn bộ kể cả từ nối; tiêu đề mục Title Case, từ nối viết thường |
| 5 | `[NEW]` | Ligature "ﬁ" xuất hiện cả trong phông Sans (Formata): "Infinity", "Infinite" |

### B.8 — Ngoại lệ (Lớp 5)

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[CONFLICT]` | "ANSWERS…" và "INDEX" dùng Light + đỏ, trong khi phụ lục A–D dùng Medium + chữ cái đỏ / tiêu đề xanh. *Nguyên nhân:* thiết kế có chủ đích, phân biệt "phụ lục có nội dung" và "phần cuối sách" (không số phụ lục). *Quy tắc:* mục không có chữ cái nhận dạng dùng `TYP-TOCLT` |
| 2 | `[CONFLICT]` | Màu tiêu đề khối: "APPENDICES" và "WEB …" đen; tiêu đề chương xanh. *Nguyên nhân:* khối không phải chương đánh số, là nhóm nên chữ đen để tách khỏi hệ chương. *Quy tắc tổng quát:* **xanh = đơn vị liệt kê có tiêu đề riêng; đen = nhóm/nhãn; đỏ = số/chữ cái nhận dạng** |
| 3 | `[NEW]` | Mục web appendix/project không có số trang vì chỉ tải trực tuyến |
| 4 | `[NEW]` | Dòng "Available for download at …" dùng chữ Sans thường (không phải Times) và chạy rộng hơn khối chữ 18,5 bp |

---

## C. Đồng bộ SCL v2

### C1. Bảng Cập nhật Registry (chỉ dòng mới/sửa so với SCL v1)

| STT | Thao tác | ID | Thông số cốt lõi cập nhật | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| 1 | NEW | COL-06 | Trắng gray 1 (#FFFFFF), chữ số trong ô vuông đỏ | [EXACT] | P2 |
| 2 | REFINED | COL-01 | Dùng thêm: số mục TOC, chữ cái phụ lục, dòng Answers/Index | [EXACT] | P2 |
| 3 | REFINED | COL-02 | Dùng thêm: tiêu đề chương/phụ lục/web TOC | [EXACT] | P2 |
| 4 | REFINED | COL-04/05 | Mục K100; tiêu đề khối và số trang chương gray 0 | [EXACT] | P2 |
| 5 | PROMOTED | STR-01 | 1,0 bp (ESTIMATED -> EXACT) | [EXACT] | P2 |
| 6 | CONFLICT | STR-01 vs STR-05 | Kẻ tràn 2 mép (heading mục) khác kẻ neo trái 484,2 bp (TOC) → tách 2 token | [EXACT] | P1+P2 |
| 7 | NEW | STR-05 | Kẻ TOC: 1,0 bp, recto x = 158,9→643,1, verso x = 142,8→627,0 (484,2 bp) | [EXACT] | P2 |
| 8 | REFINED | STR-03 | Ô vuông 23,9 dùng chung cho heading mục và hàng chương TOC | [EXACT] | P2 |
| 9 | NEW | STR-06 | Icon 23,9–24,7 bp: chuột vector (nền đỏ), mặt trời mọc raster JPEG CMYK 52×50 px | [EXACT] | P2 |
| 10 | NEW | TYP-TOCCH | Formata-Medium 12 pt HOA `COL-02`; số chương 14 pt trắng; số trang 11 pt | [EXACT] | P2 |
| 11 | NEW | TYP-TOCSEC | Số mục Medium 10 `COL-01`; tiêu đề Regular 10 K100; số trang Medium 9; pitch 13,95 | [EXACT] | P2 |
| 12 | NEW | TYP-TOCAPP | Chữ cái Medium 12 `COL-01` x = 206,7; tiêu đề Medium 12 HOA `COL-02` x = 224,7 | [EXACT] | P2 |
| 13 | NEW | TYP-TOCLT | Formata-Light 12 HOA `COL-01` (Answers/Index) | [EXACT] | P2 |
| 14 | NEW | TYP-TOCBLK | Formata-Medium 12 đen (APPENDICES, WEB …) | [EXACT] | P2 |
| 15 | NEW | TYP-TOCDESC | Formata-Regular 10/12 + Italic; "/" từ MTMI | [EXACT] | P2 |
| 16 | REFINED | TYP-OPEN | "CONTENTS" rộng 130,6 bp (mẫu cho phông thay thế) | [EXACT] | P2 |
| 17 | REFINED | CMP-02 | Biến thể recto tiếp theo: tên mục → folio, canh phải x₁ = 565,4, cách 10,0 | [EXACT] | P2 |
| 18 | PROMOTED | CMP-03 | Folio chân trang mở mục lẻ (HYPOTHESIS -> EXACT) | [EXACT] | P2 |
| 19 | PROMOTED | GR-03 | Mục sau Ack. bắt đầu trang lẻ (HYPOTHESIS -> EXACT) | [EXACT] | P2 |
| 20 | REFINED | GEO-04 | Trang tiếp: kẻ 62,7; ô vuông 60,3; mục đầu baseline 67,0; trang mở mục: kẻ đầu 227,5 | [EXACT] | P2 |
| 21 | NEW | GEO-05 | Độ rộng dòng TOC ≈ x₁ khối chữ (565,4/549,3); hanging theo vị trí tiêu đề | [HYPOTHESIS] | P2 |
| 22 | NEW | CMP-12 | Hàng chương: kẻ → ô vuông (R−2,4→R+21,5) → số trắng → tiêu đề tại col₀, baseline R + 14,9 | [EXACT] | P2 |
| 23 | NEW | CMP-13 | Mục `chương.mục`: số đỏ + 7,7 bp + tiêu đề + 7,0 bp + số trang (không leader, không canh phải); pitch 13,95 | [EXACT] | P2 |
| 24 | NEW | CMP-14 | Mục phụ lục A–D: chữ cái + tiêu đề x = 224,7 + số trang "A1"; pitch 20,9 | [EXACT] | P2 |
| 25 | NEW | CMP-15 | Answers/Index: Light đỏ; cách D 30,9; pitch 20,9 | [EXACT] | P2 |
| 26 | NEW | CMP-16 | Khối web: kẻ + icon + tiêu đề đen + mô tả 2 dòng + mục E–L/projects | [EXACT] | P2 |
| 27 | NEW | GR-11 | Xanh = đơn vị liệt kê có tiêu đề riêng; đen = nhóm/nhãn; đỏ = số/chữ cái nhận dạng. Chương đánh số từ 0, mục `chương.mục` | [EXACT] | P2 |
| 28 | NEW | GR-12 | Chương TOC có thể tách trang giữa các mục, không lặp tiêu đề, không "continued" | [EXACT] | P2 |
| 29 | NEW | GR-13 | Khoảng mục cuối → kẻ chương kế = keo co giãn (20,6–27,0, danh nghĩa 23) | [HYPOTHESIS] | P2 |

### C2. Watchlist cập nhật cho Phần 3
Đã bỏ `WL-01`, `WL-03` (RESOLVED).

| STT | ID | Nội dung | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Tiêu đề mở mục 2 dòng | OPEN |
| 2 | WL-04 | `\textheight` thật (cần trang đầy) | OPEN |
| 3 | WL-05 | Cân cột nhiều cột | OPEN |
| 4 | WL-06 | `TYP-BI` giữa trang | OPEN |
| 5 | WL-07 | Công thức hiển thị: đánh số, `\abovedisplayskip`, MathTime thay thế | OPEN |
| 6 | WL-08 | Phông Formata thay thế; mẫu đo: "CONTENTS" 27 pt = 130,6 bp; "APPENDICES" 12 pt Medium = 71,3 bp; "TRIGONOMETRY REVIEW" 12 pt Medium = 137,5 bp | OPEN |
| 7 | WL-09 | Margin note thật (vùng 144 pt) | OPEN |
| 8 | WL-10 | Hành vi bộ đếm (reset theo chương?); chương bắt đầu từ 0 | OPEN |
| 9 | WL-11 | Hộp định lý/ví dụ | OPEN |
| 10 | WL-12 | Dấu kết chứng minh, caption | OPEN |
| 11 | WL-13 | COL-03 ở phần thân (chỉ thấy ở Preface); hợp nhất K100 và gray 0 | OPEN |
| 12 | WL-14 | Dòng thân đầu sau tiêu đề mở mục (lệch 6 bp) | OPEN |
| 13 | WL-15 | Kẻ `STR-05` trên verso tràn 15,0 bp ra mép trong: tràn thật hay hệ quả neo trái? | OPEN (mới) |
| 14 | WL-16 | Độ rộng dòng TOC (546–576 bp): xác nhận bằng mục dài khác | OPEN (mới) |
| 15 | WL-17 | Keo dọc co giãn giữa các chương trong TOC: giá trị nominal và giới hạn | OPEN (mới) |
| 16 | WL-18 | Quy tắc buộc khối "APPENDICES" sang trang mới (`\needspace`?) | OPEN (mới) |
| 17 | WL-19 | Icon `STR-06`: trích ảnh/vector gốc hay vẽ lại; kiểm tra icon khác ở phần thân (VD icon "Technology Exercises") | OPEN (mới) |
| 18 | WL-20 | TOC chi tiết có xuất hiện lại ở nơi khác (VD đầu chương) với kiểu `CMP-12` khác? | OPEN (mới) |

---

## D. Giới hạn của Phần 2
- Với riêng TOC, mọi khoảng cách, x, baseline và màu CMYK đều đủ để dựng lại; còn thiếu phông Formata thay thế (WL-08) và hai icon (WL-19).
- `GEO-05` (độ rộng dòng TOC) và `GR-13` (keo dọc giữa chương) là suy luận từ ví dụ ngắt dòng và các mẫu đo, chưa phải số đo trực tiếp.

---

<a id="phan-3"></a>

# ══════ PHẦN 3 — CHAPTER, SECTION, SUBSECTION ══════

# DELTA AUDIT + SCL v3 — PHẦN 3/N
**Nguồn:** Calculus Early Transcendentals 10e — trang mở Chương 0 ("Before Calculus"), mục 0.1 Functions, tiểu mục "Definition of a Function" (trang 1, 1 trang PDF, lẻ/recto)
**Chế độ:** Incremental Delta Auditor (chỉ ghi phần mới/tinh chỉnh/nâng cấp/mâu thuẫn so với Phần 1 và 2; xem `master_spec_scl_phan1.md`, `master_spec_scl_phan2.md`).
**Quy ước:** `[EXACT]` · `[ESTIMATED]` · `[HYPOTHESIS]`; thẻ `[NEW]` `[REFINED]` `[PROMOTED]` `[CONFLICT]`. Đơn vị `bp`, tọa độ từ góc trên-trái khổ cắt (612×738 bp). "STT" = số thứ tự dòng trong mỗi bảng.
**Giới hạn:** chỉ 1 trang, nên chưa có trang chẵn, chưa có định lý/ví dụ/công thức/hình có caption, chưa có đánh số lặp. Slug: "August 31, 2011 19:31 C00 Sheet number 1 Page number 1" (tệp `C00`; bỏ qua).

---

## A. Giải mã Watchlist từ lượt trước

| STT | ID | Kết quả | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Tiêu đề mở chương "BEFORE CALCULUS" 1 dòng; chưa có tiêu đề 2 dòng | `[OPEN]` |
| 2 | WL-04 | Dòng chữ cuối trang này ở baseline 680,1 (bullet), folio 709,8; chưa có trang đầy | `[OPEN]` |
| 3 | WL-05 | Cân cột nhiều cột: không gặp | `[OPEN]` |
| 4 | WL-06 | `TYP-BI` giữa trang: không có heading cấp này; chỉ thấy cỡ chữ Bold-Italic 10 pt dùng làm nhấn mạnh trong hộp định nghĩa | `[OPEN]` |
| 5 | WL-07 | Công thức hiển thị: chưa có; chỉ có toán nội dòng MTMI ($x$, $y$) trong thân bài và hộp | `[OPEN]` |
| 6 | WL-08 | Thêm mẫu đo phông (B.2); chưa chốt phông thay thế | `[OPEN]` (bổ sung dữ liệu) |
| 7 | WL-09 | Có khối chữ nghiêng ở vùng trống bên trái (B.5, `CMP-18`): rộng ≈ 131,9 bp (63,3 → 195,2), cách cột chính 11,5 bp. Khớp ước lượng ≈ 132 pt | `[OPEN]` (HYPOTHESIS -> ESTIMATED; chưa thấy margin note dạng hộp/cảnh báo thật) |
| 8 | WL-10 | Đánh số: mục `0.1`; mục con `0.1.1` (chương.mục.mục-con) cho Definition. Chưa có `0.1.2` để biết bộ đếm chung hay riêng theo loại hộp | `[OPEN]` (bổ sung định dạng) |
| 9 | WL-11 | Hộp định nghĩa đã thấy (`CMP-23`); chưa có định lý, ví dụ, cảnh báo | `[OPEN]` (một phần) |
| 10 | WL-12 | Dấu kết chứng minh/caption hình: chưa có chứng minh; chỉ có credit ảnh 6 pt | `[OPEN]` |
| 11 | WL-13 | Thân bài Times là K100; chữ trong hộp vàng và ghi chú nghiêng là gray 0; thêm 3 màu mới (B.1) | `[OPEN]` (bổ sung dữ liệu) |
| 12 | WL-14 | Khoảng từ heading đến dòng đầu: 23,9 bp (đoạn dẫn nghiêng, mục 0.1); 11,9 bp (thân bài sau heading tiểu mục). Không có "dòng thân đầu sau tiêu đề mở mục" | `[OPEN]` (bổ sung dữ liệu) |
| 13 | WL-15 | Kẻ TOC: không gặp | `[OPEN]` |
| 14 | WL-16 | Độ rộng dòng TOC: không gặp | `[OPEN]` |
| 15 | WL-17 | Keo dọc giữa chương trong TOC: không gặp | `[OPEN]` |
| 16 | WL-18 | Buộc khối phụ lục sang trang mới: không gặp | `[OPEN]` |
| 17 | WL-19 | Icon: trang này dùng ảnh chụp (JPEG 400×375 px), không có icon nhỏ | `[OPEN]` |
| 18 | WL-20 | Mục lục mini ở đầu chương: **Chương 0 không có**, chỉ có hộp tóm tắt (`CMP-19`) | `[RESOLVED]` (cho Chương 0; chương khác chưa kiểm chứng) |

---

## B. Nhật ký Delta

### B.1 — M2 Màu & M4 Nét

| STT | Thẻ | ID | Phát hiện |
|---|---|---|---|
| 1 | `[NEW]` | `COL-07` | Xanh ngọc-lục CMYK 0,7/0/0,3/0 ≈ #4DC3BB (mẫu pixel). Dùng cho ô vuông heading tiểu mục. `[EXACT]` CMYK; HEX `[ESTIMATED]` |
| 2 | `[NEW]` | `COL-08` | Vàng nhạt CMYK 0/0,02/0,15/0 ≈ #FFF8D7 (mẫu pixel). Nền hộp tóm tắt chương. `[EXACT]`/`[ESTIMATED]` |
| 3 | `[NEW]` | `COL-09` | Xám K30 = CMYK 0/0/0/0,3 ≈ #BDBCBC (mẫu pixel). Viền hộp định nghĩa. `[EXACT]`/`[ESTIMATED]` |
| 4 | `[REFINED]` | `COL-01` | Dùng thêm: thanh dọc mép phải, khối số chương, ô vuông số mục, đường kẻ mảnh đóng đoạn dẫn. Vẫn CMYK 0/.9/.9/.3 ≈ #B1221F |
| 5 | `[REFINED]` | `COL-02` | Dùng thêm: tên chương, tên mục, tên tiểu mục, nhãn hộp định nghĩa (số + "DEFINITION") |
| 6 | `[REFINED]` | `COL-06` | Dùng thêm: số chương (60 pt), số mục (11 pt) trong ô đỏ |
| 7 | `[REFINED]` | `COL-04`/`COL-05` | Thân bài Times, đoạn dẫn nghiêng, hộp định nghĩa = K100; chữ hộp vàng (Formata 8 pt), ghi chú nghiêng 9 pt, bullet 12 pt = gray 0; chữ credit ảnh 6 pt = K100 |
| 8 | `[REFINED]` | `STR-01` | Kẻ heading chương/mục: 1,0 bp, K100; trái bắt đầu x = −12,5 (kẻ chương) và −11,5 (kẻ mục), phải kết thúc 649,1 và 648,1. Biến thiên ±1 bp; coi là tràn mép (bleed) cả hai phía. Mốc phải 640,7 (Phần 1) → 648–649 (Phần 3): khoảng 640–649 `[EXACT]`, nguyên nhân chưa rõ → WL-30 |
| 9 | `[NEW]` | `STR-07` | Kẻ mảnh đóng đoạn dẫn: 1,0 bp `COL-01`, x = 206,7 → 565,4 (đúng bề rộng cột chính 358,7), y = 492,8 (cách baseline dòng cuối đoạn dẫn 8,5 bp) |
| 10 | `[NEW]` | `STR-08` | Viền hộp định nghĩa: 1,0 bp `COL-09`, không nền, góc vuông; x = 206,7 → 565,4; y = 577,6 → 611,2 (cao 33,6) |
| 11 | `[NEW]` | `STR-09` | Ô vuông tiểu mục: 7,0 × 7,0 bp `COL-07`; x = 194,8 → 201,8; y = 510,2 → 517,2 (đáy trùng baseline heading, nhô vào vùng trống trái, cách chữ 4,9 bp) |
| 12 | `[NEW]` | `STR-10` | Thanh đỏ dọc mép phải: `COL-01`, rộng 47,82 bp, x = 600,4 → 648,2 (bắt đầu cách mép phải khổ cắt 11,6 bp, phần còn lại tràn mép), y = −18,6 → 755,4 (tràn cả đầu và đáy trang, cao 774 bp) |
| 12 | `[NEW]` | `STR-11` | Hình chữ nhật vàng: `COL-08`, x = 206,7 → 649,1 (tràn mép phải), y = 251,3 → 353,3 (cao 102,0); vẽ **đè lên** thanh đỏ |
| 13 | `[REFINED]` | `STR-02` | Khối đỏ số chương: cùng kích thước 71,7 × 107,6 bp nhưng x = **266,5 → 338,3**, y = −11,7 → 95,9 (lệch +59,8 theo x và −1,0 theo y so với trang mở mục tiền phần). Xem `[CONFLICT]` B.3 |

### B.2 — M3 Typography

| STT | Thẻ | ID | Thông số | Ghi chú |
|---|---|---|---|---|
| 1 | `[NEW]` | `TYP-CHNUM` | Formata-**Light 60 pt**, `COL-06`, baseline 78,0; canh giữa khối đỏ (glyph "0" x = 284,9–319,8, tâm 302,35; khối tâm 302,4). Đáy khối cách baseline 17,9 | Cỡ lớn nhất đo được |
| 2 | `[REFINED]` | `TYP-OPEN` | Dùng lại cho tên chương: Formata-Regular 27 pt `COL-02`, baseline **126,9** (tiền phần: 128,8), x = 265,0 (khối đỏ x₀ = 266,5). Mẫu độ rộng: "BEFORE CALCULUS" = 232,1 bp (BEFORE 96,4 + CALCULUS 127,8, cách từ 7,9) | Cho WL-08 |
| 3 | `[NEW]` | `TYP-SUMM` | Formata-Regular **8/12 pt** (pitch 11,95), gray 0, ragged-right, x = 218,7 (đệm trái 12,0 so với mép hộp 206,7); dòng đầu cách đỉnh hộp 18,3, dòng cuối cách đáy hộp 12,0 | Dùng trong hộp vàng |
| 4 | `[NEW]` | `TYP-MNOTE` | Times-**Italic 9/12 pt** (pitch 11,95), gray 0, ragged-right, x = 63,3, rộng ≈ 131,9; baseline đầu 270,0 (hộp vàng: 269,6) | Ghi chú ở vùng trống trái |
| 5 | `[NEW]` | `TYP-CAPT` | Times-Roman **6 pt** K100, x = 63,1, baseline 238,1 (đáy ảnh 230,0 + 8,1) | Credit ảnh "© Arco Images/Alamy" |
| 6 | `[NEW]` | `TYP-SECNUM` | Formata-Medium **11 pt**, `COL-06`, trong ô vuông `STR-03` (số "0.1": x = 67,5–83,0, baseline 436,5) | Cùng baseline với tên mục |
| 7 | `[REFINED]` | `TYP-SEC` | Xác nhận trên trang chính văn: Formata-Medium 13,5 pt HOA `COL-02`, x = 93,1, baseline 436,5. Mẫu: "FUNCTIONS" = 73,5 bp | `PROMOTED` độ rộng |
| 8 | `[NEW]` | `TYP-INTRO` | Times-**Italic 10/12 pt**, K100, canh đều, x = 206,7→565,4 | Đoạn dẫn đầu mục |
| 9 | `[NEW]` | `TYP-SUBSEC` | Formata-Medium **9,5 pt**, HOA, `COL-02`, x = 206,7, baseline 517,2. Mẫu: "DEFINITION OF A FUNCTION" = 125,3 bp | Heading tiểu mục |
| 10 | `[NEW]` | `TYP-DEFLBL` | Số nhãn: Times-**Bold 10 pt** `COL-02` (x = 213,7); từ nhãn: Times-**BoldSC** (small caps đậm thật) 10 pt `COL-02` ("definition" nhập chữ thường, hiển thị small caps; x = 243,6–292,8); khoảng cách số → nhãn = 10,0; nhãn → chữ = 10,0 | Dùng cho `CMP-23` |
| 11 | `[REFINED]` | `TYP-BI` | Times-BoldItalic 10 pt dùng làm nhấn mạnh trong hộp ("y is a function of x"); x, y trong đoạn nhấn đậm nghiêng | Chưa thấy cỡ 12 pt ở trang này |
| 12 | `[REFINED]` | `TYP-IT` | Từ định nghĩa trong thân bài: *function* nghiêng, không đậm | |
| 13 | `[REFINED]` | `TYP-MATH` | MTMI 10 pt cho biến $x$, $y$ nội dòng; không thấy khoảng đệm đặc biệt quanh biến | |
| 14 | `[REFINED]` | `TYP-FOLIO` | Số trang **Ả Rập** "1" Formata-**Bold** 9 pt, canh phải x₁ = 565,4, baseline **709,8**. Xem `[CONFLICT]` B.3 | |
| 15 | `[REFINED]` | `TYP-BUL` | Bullet 12 pt, x = 206,7 và 360,4 (2 cột); chữ x = 219,9 và 373,5 | |

### B.3 — M1 Hình học, Mở chương & `[CONFLICT]`

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[CONFLICT]` | **Vị trí khối đỏ và tiêu đề so với trang mở mục tiền phần (`CMP-04`).** Tiền phần: khối đỏ x₀ = 206,7 (trùng cột chính), baseline tiêu đề 128,8, mép trên −10,7. Chương: x₀ = 266,5, baseline 126,9, mép trên −11,7, và số chương 60 pt nằm trong khối. *Nguyên nhân:* hai loại thành phần khác nhau (mở mục tiền phần so với mở chương chính văn), không phải lỗi; offset +59,8 bp ≈ 60 pt. *Quy tắc tổng quát:* `CMP-04` = mở mục tiền phần (khối đỏ trống); `CMP-17` = mở chương (khối đỏ chứa số). Lý do neo 266,5 chưa rõ → `[HYPOTHESIS]` (cột chính + 60 pt) → WL-23 |
| 2 | `[CONFLICT]` | **Folio chân trang** (`CMP-03`): tiền phần = Formata-Medium 9 pt, baseline 719,0. Trang mở chương này = Formata-**Bold** 9 pt, baseline **709,8** (cao hơn 9,2 bp). *Nguyên nhân:* chưa rõ — khả năng cao là kiểu trang mở chương của phần chính văn (đánh số Ả Rập) có chân trang riêng; `[HYPOTHESIS]`. *Quy tắc tạm:* `CMP-03` có hai biến thể: `CMP-03a` (tiền phần: Medium, 719,0) và `CMP-03b` (chính văn mở chương: Bold, 709,8) → WL-21 |
| 3 | `[CONFLICT]` | **Khoảng từ heading mục đến nội dung** (`CMP-05`): Preface 29,9 bp (baseline→baseline). Ở đây 23,9 bp (baseline tên mục 436,5 → baseline đoạn dẫn nghiêng 460,4). *Nguyên nhân:* phần tử kế tiếp khác loại (đoạn dẫn nghiêng so với bullet/run-in) → keo khác nhau, thiết kế có chủ đích. *Quy tắc:* khoảng sau heading mục phụ thuộc loại phần tử sau nó (29,9 trước bullet/run-in của Preface; 23,9 trước đoạn dẫn của chương) |
| 4 | `[PROMOTED]` GEO-03 | Vùng trống 144 pt bên trái cột chính có nội dung thật: ghi chú nghiêng `CMP-18` ở x = 63,3 và ảnh x = 63,3 → 255,3 (ảnh vươn ra khỏi vùng trống tới x = 255,3). Cột chính 206,7 → 565,4 xác nhận trên trang chính văn. `HYPOTHESIS -> EXACT` rằng vùng trống bắt đầu ở x = 63,3 (lề trong recto) |
| 5 | `[PROMOTED]` GR-07 | Bullet `\itemsep` 3 pt (baseline 665,1 → 680,1 = 15,0) và `\topsep` 12 pt (641,2 → 665,1 = 23,9). `[EXACT]` xác nhận lần hai |
| 6 | `[REFINED]` GEO-04 | Mốc dọc trang mở chương (bp): kẻ đầu 83,7; baseline số chương 78,0; baseline tên chương 126,9; ảnh 50,0 → 230,0; credit 238,1; hộp vàng 251,3 → 353,3; kẻ mục 442,0; baseline tên mục 436,5; baseline đoạn dẫn đầu 460,4; kẻ đỏ mảnh 492,8; baseline heading tiểu mục 517,2; baseline thân đầu 529,1 (heading + 11,9); folio 709,8 |

### B.4 — Z-order (thứ tự vẽ) trang mở chương `[EXACT]` (đọc từ thứ tự toán tử PDF)

| STT | Lớp (dưới → trên) | Phần tử |
|---|---|---|
| 1 | 1 | Thanh đỏ dọc mép phải `STR-10` |
| 2 | 2 | Kẻ chương y = 83,7 (vẽ **trên** thanh đỏ, nên thấy nét kẻ trên thanh) |
| 3 | 3 | Khối đỏ số chương `STR-02` (che kẻ) |
| 4 | 4 | Hộp vàng `STR-11` (che thanh đỏ trong khoảng y 251,3 → 353,3 và tràn ra mép phải) |
| 5 | 5 | Kẻ mục y = 442,0 (vẽ trên thanh đỏ), rồi ô vuông số mục `STR-03` (che kẻ) |
| 6 | 6 | Ảnh (che kẻ chương ở x 63,3 → 255,3) |

### B.5 — M6/M7 Thành phần mới

| STT | Thẻ | ID | Mô tả |
|---|---|---|---|
| 1 | `[NEW]` | `CMP-17` | **Mở chương.** (a) thanh đỏ dọc `STR-10`; (b) kẻ ngang y = 83,7, K100, tràn hai mép; (c) khối đỏ `STR-02` x = 266,5 → 338,3 chứa số chương `TYP-CHNUM`; (d) tên chương `TYP-OPEN` `COL-02` dưới khối đỏ, baseline 126,9, bắt đầu ngang mép trái khối (±1,5); (e) ảnh đầu chương CMYK JPEG 400×375 px (150 ppi) = 192 × 180 bp (2,667 × 2,5 in) tại x = 63,3, y = 50,0 → 230,0, mép trái ảnh = lề trong khối chữ; (f) credit `TYP-CAPT`; (g) ghi chú nghiêng `CMP-18` bên trái và hộp tóm tắt `CMP-19` bên phải ở cùng độ cao; (h) heading mục 0.1 ngay sau; (i) folio chân trang `CMP-03b`; không header. *Gợi ý:* `\chapter` tùy biến bằng TikZ overlay (`remember picture, overlay`, `current page`) + `eso-pic`; `adjustbox`/`tikz` cho ảnh; `\ClearShipoutPicture` ở trang mở chương |
| 2 | `[NEW]` | `CMP-18` | **Ghi chú nghiêng vùng trống trái.** `TYP-MNOTE` ragged-right, rộng ≈ 131,9 (63,3 → 195,2), pitch 11,95; baseline đầu căn với hộp tóm tắt (270,0 so với 269,6). Đây là ghi chú cạnh (sidenote) đầu tiên thấy được; dạng "epigraph" của chương, không có khung. *Gợi ý:* `marginnote`/`sidenotes` với `\reversemarginpar` cố định bên trái (không mirror theo chẵn/lẻ), hoặc `\parbox` đặt bằng TikZ |
| 3 | `[NEW]` | `CMP-19` | **Hộp tóm tắt chương.** `STR-11` nền `COL-08`, tràn mép phải; chữ `TYP-SUMM`, đệm trái 12,0, ragged-right, 7 dòng; dòng đầu cách đỉnh 18,3, dòng cuối cách đáy 12,0 (đệm trên/dưới không đối xứng vì căn theo baseline). Không viền. *Gợi ý:* `tcolorbox` với `enhanced, frame hidden, colback=COL-08, sharp corners`, hoặc `\fcolorbox` + `\hspace` ra bleed qua TikZ overlay |
| 4 | `[REFINED]` | `CMP-05` | Biến thể **có số trong ô vuông**: ô vuông `STR-03` (x = 63,2 → 87,2; y = 422,5 → 446,4) chứa số mục `TYP-SECNUM`; chữ `TYP-SEC` bắt đầu x = 93,1; kẻ y = 442,0 (baseline + 5,5): hình học ô-kẻ giống hệt Phần 1 (kẻ cách đỉnh ô 19,5, cách đáy ô 4,4). Ô vuông vẽ đè lên kẻ |
| 5 | `[NEW]` | `CMP-21` | **Đoạn dẫn đầu mục + kẻ đóng.** `TYP-INTRO` 3 dòng, canh đều, x = 206,7 → 565,4, baseline đầu 460,4 (cách heading 23,9); kẻ mảnh `STR-07` đỏ cách baseline dòng cuối 8,5 bp (y = 492,8), dài bằng cột chính |
| 6 | `[NEW]` | `CMP-22` | **Heading tiểu mục.** Ô vuông `STR-09` + `TYP-SUBSEC`. Ô vuông nằm trong vùng trống trái (x = 194,8 → 201,8), đáy trùng baseline. Baseline heading cách kẻ đỏ `STR-07` 24,4; thân bài bắt đầu ngay dòng kế (11,9, không thêm khoảng). Hành vi khi heading dài 2 dòng hoặc ở giữa trang chưa rõ → WL-25 |
| 7 | `[NEW]` | `CMP-23` | **Hộp định nghĩa.** Viền `STR-08` (1,0 bp K30, không nền, góc vuông) x = 206,7 → 565,4, cao 33,6 cho 2 dòng. Nội dung: số `0.1.1` (Bold, `COL-02`, x = 213,7, đệm trái 7,0) + nhãn small-caps đậm "DEFINITION" + chữ thân Times-Roman 10 pt chảy liền sau nhãn; dòng sau bắt đầu x = 213,7 (không thụt treo). Baseline đầu cách đỉnh hộp 13,2; baseline cuối cách đáy hộp 8,4 (đệm ≈ 6 bp quanh chữ `[ESTIMATED]`). Khoảng cách: đoạn trước (baseline 565,0) → đỉnh hộp 12,6; đáy hộp (611,2) → baseline đoạn sau (641,2) 30,0. Số `0.1.1` = chương.mục.thứ-tự-mục-con. *Gợi ý:* `tcolorbox` (`breakable`, `colframe=COL-09`, `colback=white`, `boxrule=1bp`, `sharp corners`, `left=7bp`, `top/bottom≈6bp`) kèm `\newcounter{defn}[section]` hiển thị `\thesection.\thedefn` và `\bfseries\scshape` cho nhãn (hoặc `\textsc{}` với phông có small caps đậm); ngắt trang giữa hộp chưa kiểm chứng → WL-26 |
| 8 | `[REFINED]` | `CMP-07` | Biến thể **bullet 2 cột**: cột 2 bắt đầu x = 360,4 (cách cột 1 153,7 bp); hai cột cùng baseline, cùng `\itemsep` 3 pt; thứ tự đọc theo hàng (cột 1: "Numerically by tables", "Algebraically by formulas"; cột 2: "Geometrically by graphs", "Verbally"). *Gợi ý:* `multicol` 2 cột hoặc `enumitem` + `multicols` |
| 9 | `[REFINED]` | `CMP-03` | Tách `CMP-03a` (tiền phần) và `CMP-03b` (mở chương chính văn); xem B.3 mục 2 |
| 10 | `[REFINED]` | `CMP-06` | Thân bài sau heading tiểu mục và đoạn "Four common methods…" **không thụt đầu dòng** (x = 206,7): đoạn đầu sau heading và đoạn đầu sau hộp đều flush-left |

### B.6 — Vi chi tiết & ngoại lệ (Lớp 4–5)

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` | Chữ "(see p. xx)" xuất hiện trong đoạn thân: tham chiếu trang chưa điền (placeholder của bản proof). Không tái tạo; dùng `\pageref` thật |
| 2 | `[NEW]` | Từ vừa định nghĩa in nghiêng ("the term *function*"), không có khoảng trắng đệm trước chữ nghiêng ("term" và "function" dính nhau: khoảng nhỏ do kerning, không có `\/` thừa) |
| 3 | `[NEW]` | Nhãn hộp định nghĩa dùng small caps **đậm thật** (Times-BoldSC, phông riêng), không phải chữ hoa thu nhỏ giả |
| 4 | `[NEW]` | Số mục 0.1 / 0.1.1 dùng dấu chấm, không có chữ "Section"/"Definition" thêm; chương không hiển thị chữ "Chapter" (chỉ có số lớn) |
| 5 | `[NEW]` | Chương và mục mở đầu bằng số 0 (chương 0): `\setcounter{chapter}{-1}` hoặc dùng `\chapter` + `\renewcommand{\thechapter}{\arabic{chapter}}` với bộ đếm khởi tạo −1 |
| 6 | `[REFINED]` | Ngày slug khác TOC ("August 31, 2011 19:31", tệp `C00`): mỗi chương một tệp `Cnn` (đoán `[HYPOTHESIS]`) |
| 7 | `[REFINED]` | Trộn đen K100/gray 0 vẫn còn (xem B.1 mục 7); khuyến nghị vẫn là một đen duy nhất |

---

## C. Đồng bộ SCL v3

### C1. Bảng Cập nhật Registry (chỉ dòng mới/sửa so với SCL v2)

| STT | Thao tác | ID | Thông số cốt lõi cập nhật | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| 1 | NEW | COL-07 | Xanh ngọc-lục CMYK .7/0/.3/0 ≈ #4DC3BB (ô vuông tiểu mục) | [EXACT]/[ESTIMATED] | P3 |
| 2 | NEW | COL-08 | Vàng nhạt CMYK 0/.02/.15/0 ≈ #FFF8D7 (hộp tóm tắt chương) | [EXACT]/[ESTIMATED] | P3 |
| 3 | NEW | COL-09 | Xám K30 CMYK 0/0/0/.3 ≈ #BDBCBC (viền hộp định nghĩa) | [EXACT]/[ESTIMATED] | P3 |
| 4 | REFINED | COL-01/02/06 | Phạm vi dùng thêm: thanh dọc, số chương/mục, kẻ mảnh; nhãn hộp; số trong ô đỏ | [EXACT] | P3 |
| 5 | REFINED | COL-04/05 | Thân/hộp định nghĩa K100; chữ hộp vàng, ghi chú nghiêng, bullet gray 0 | [EXACT] | P3 |
| 6 | REFINED | STR-01 | Bleed phải 640–649; trái −12,5/−11,5; 1,0 bp | [EXACT] | P3 |
| 7 | REFINED | STR-02 | Chương: x = 266,5→338,3; y = −11,7→95,9 (khác tiền phần 206,7; −10,7) | [EXACT] | P3 |
| 8 | NEW | STR-07 | Kẻ đỏ mảnh 1,0 bp x = 206,7→565,4, y = 492,8 (baseline cuối đoạn dẫn + 8,5) | [EXACT] | P3 |
| 9 | NEW | STR-08 | Viền hộp 1,0 bp COL-09, góc vuông, không nền | [EXACT] | P3 |
| 10 | NEW | STR-09 | Ô vuông tiểu mục 7,0×7,0 COL-07 tại x = 194,8; đáy = baseline | [EXACT] | P3 |
| 11 | NEW | STR-10 | Thanh đỏ dọc x = 600,4→648,2; y = −18,6→755,4 | [EXACT] | P3 |
| 12 | NEW | STR-11 | Vàng x = 206,7→649,1; y = 251,3→353,3; đè lên thanh đỏ | [EXACT] | P3 |
| 13 | NEW | TYP-CHNUM | Formata-Light 60 pt COL-06, baseline 78,0, canh giữa khối đỏ | [EXACT] | P3 |
| 14 | REFINED | TYP-OPEN | Dùng cho tên chương: baseline 126,9; x = 265,0; "BEFORE CALCULUS" rộng 232,1 | [EXACT] | P3 |
| 15 | NEW | TYP-SUMM | Formata-Regular 8/12 gray 0, ragged-right, đệm trái 12,0 | [EXACT] | P3 |
| 16 | NEW | TYP-MNOTE | Times-Italic 9/12 gray 0, ragged-right, rộng ≈ 131,9, x = 63,3 | [EXACT]/[ESTIMATED] | P3 |
| 17 | NEW | TYP-CAPT | Times-Roman 6 pt K100 (credit ảnh), baseline = đáy ảnh + 8,1 | [EXACT] | P3 |
| 18 | NEW | TYP-SECNUM | Formata-Medium 11 pt COL-06 trong ô vuông, cùng baseline với tên mục | [EXACT] | P3 |
| 19 | REFINED | TYP-SEC | Xác nhận trên chính văn; "FUNCTIONS" rộng 73,5 | [EXACT] | P3 |
| 20 | NEW | TYP-INTRO | Times-Italic 10/12 K100 canh đều | [EXACT] | P3 |
| 21 | NEW | TYP-SUBSEC | Formata-Medium 9,5 pt HOA COL-02; "DEFINITION OF A FUNCTION" rộng 125,3 | [EXACT] | P3 |
| 22 | NEW | TYP-DEFLBL | Số Times-Bold 10 COL-02; nhãn Times-BoldSC 10 COL-02; cách 10,0 / 10,0 | [EXACT] | P3 |
| 23 | REFINED | TYP-FOLIO | Ả Rập, Formata-Bold 9 pt, baseline 709,8 (chính văn mở chương) | [EXACT] | P3 |
| 24 | REFINED | TYP-BI | Dùng 10 pt cho nhấn mạnh trong hộp định nghĩa | [EXACT] | P3 |
| 25 | CONFLICT | CMP-03 | Tách 03a (tiền phần, Medium, 719,0) và 03b (chính văn mở chương, Bold, 709,8); nguyên nhân HYPOTHESIS | [EXACT]/[HYPOTHESIS] | P1+P3 |
| 26 | CONFLICT | CMP-04 vs CMP-17 | Mở mục tiền phần khác mở chương: khối đỏ x 206,7 so với 266,5; chứa số; có thanh đỏ, ảnh, hộp tóm tắt | [EXACT] | P1+P3 |
| 27 | CONFLICT | CMP-05 | Khoảng sau heading phụ thuộc phần tử kế (29,9 / 23,9) | [EXACT] | P1+P3 |
| 28 | REFINED | CMP-05 | Biến thể có số trong ô vuông; hình học ô-kẻ như Phần 1 | [EXACT] | P3 |
| 29 | REFINED | CMP-07 | Biến thể bullet 2 cột (cột 2 x = 360,4) | [EXACT] | P3 |
| 30 | REFINED | CMP-06 | Đoạn đầu sau heading tiểu mục/hộp: không thụt đầu dòng | [EXACT] | P3 |
| 31 | NEW | CMP-17 | Mở chương (thanh đỏ, kẻ, khối đỏ+số, tên, ảnh 192×180 bp, credit, ghi chú, hộp tóm tắt, folio 03b) | [EXACT] | P3 |
| 32 | NEW | CMP-18 | Ghi chú nghiêng cạnh vùng trống trái | [EXACT]/[ESTIMATED] | P3 |
| 33 | NEW | CMP-19 | Hộp tóm tắt chương (nền COL-08, tràn mép phải) | [EXACT] | P3 |
| 34 | NEW | CMP-21 | Đoạn dẫn đầu mục + kẻ đỏ mảnh đóng | [EXACT] | P3 |
| 35 | NEW | CMP-22 | Heading tiểu mục: ô vuông COL-07 + chữ xanh HOA 9,5 pt | [EXACT] | P3 |
| 36 | NEW | CMP-23 | Hộp định nghĩa: viền K30, nhãn `0.1.1 DEFINITION`, đệm trái 7,0, cao 33,6 cho 2 dòng | [EXACT]/[ESTIMATED] | P3 |
| 37 | PROMOTED | GEO-03 | Vùng trống trái có nội dung từ x = 63,3 (HYPOTHESIS -> EXACT) | [EXACT] | P3 |
| 38 | PROMOTED | GR-07 | `\itemsep` 3 pt, `\topsep` 12 pt xác nhận lần 2 | [EXACT] | P3 |
| 39 | NEW | GR-14 | Chương đánh số từ 0 (số lớn, không chữ "Chapter"); mục `chương.mục`; mục con `chương.mục.thứ-tự` | [EXACT] | P3 |
| 40 | NEW | GR-15 | Khoảng sau heading phụ thuộc loại phần tử kế (23,9 trước đoạn dẫn; 29,9 trước bullet/run-in; 11,9 từ heading tiểu mục đến thân) | [EXACT] | P3 |
| 41 | NEW | GR-16 | Z-order trang mở chương: thanh đỏ → kẻ → khối đỏ → hộp vàng → kẻ mục + ô số → ảnh | [EXACT] | P3 |

### C2. Watchlist cập nhật cho Phần 4
Đã bỏ `WL-20` (RESOLVED). Các mục còn OPEN giữ nguyên số; mục mới đánh tiếp từ `WL-21`.

| STT | ID | Nội dung | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Tiêu đề mở chương/mục 2 dòng | OPEN |
| 2 | WL-04 | `\textheight` thật (chưa có trang đầy; trang này chữ cuối ở 680,1) | OPEN |
| 3 | WL-05 | Cân cột nhiều cột | OPEN |
| 4 | WL-06 | `TYP-BI` 12 pt giữa trang (heading cấp thấp hơn tiểu mục) | OPEN |
| 5 | WL-07 | Công thức hiển thị: đánh số, `\abovedisplayskip`, MathTime thay thế | OPEN |
| 6 | WL-08 | Phông Formata thay thế; mẫu: "CONTENTS" 27 pt = 130,6; "BEFORE CALCULUS" 27 pt = 232,1; "FUNCTIONS" 13,5 pt = 73,5; "DEFINITION OF A FUNCTION" 9,5 pt = 125,3; "APPENDICES" 12 pt = 71,3 | OPEN |
| 7 | WL-09 | Margin note dạng hộp/cảnh báo thật (`CMP-18` mới là ghi chú nghiêng, chiều rộng ≈ 131,9 ESTIMATED) | OPEN |
| 8 | WL-10 | Hành vi bộ đếm: `0.1.1` có reset theo mục, chung hay riêng theo loại (Theorem, Example…) | OPEN |
| 9 | WL-11 | Hộp định lý, ví dụ, cảnh báo: màu nhãn, viền, nền, ngắt trang | OPEN |
| 10 | WL-12 | Dấu kết chứng minh, caption hình/bảng, ký hiệu toán đặc thù | OPEN |
| 11 | WL-13 | Hợp nhất K100 và gray 0; COL-03 chỉ thấy ở Preface | OPEN |
| 12 | WL-14 | Dòng thân đầu sau tiêu đề mở mục (lệch 6 bp) và khoảng sau heading theo loại phần tử | OPEN |
| 13 | WL-15 | Kẻ `STR-05` verso tràn 15,0 bp ra mép trong | OPEN |
| 14 | WL-16 | Độ rộng dòng TOC | OPEN |
| 15 | WL-17 | Keo dọc giữa các chương trong TOC | OPEN |
| 16 | WL-18 | Quy tắc buộc khối phụ lục sang trang mới | OPEN |
| 17 | WL-19 | Icon `STR-06` (chuột, mặt trời mọc) và icon "Technology Exercises" | OPEN |
| 18 | WL-21 | Folio chính văn: `CMP-03b` (Bold, 709,8) chỉ ở mở chương hay mọi trang? Header/footer trang chẵn và lẻ tiếp theo trong chính văn (số Ả Rập) | OPEN (mới) |
| 19 | WL-22 | Mở chương trên trang **chẵn**: thanh đỏ ở mép nào, khối đỏ x₀, vị trí ảnh, hộp vàng tràn mép nào | OPEN (mới) |
| 20 | WL-23 | Quy tắc neo khối đỏ chương x = 266,5 (giả thuyết cột chính + 60 pt); có đổi theo chương không | OPEN (mới) |
| 21 | WL-24 | Các nhãn hộp khác (THEOREM, EXAMPLE, WARNING, NOTE…): kiểu nhãn, màu, viền, bộ đếm chung hay riêng | OPEN (mới) |
| 22 | WL-25 | Heading tiểu mục khi dài 2 dòng, khi nằm giữa trang (khoảng trên), khi đứng sau hộp | OPEN (mới) |
| 23 | WL-26 | Hộp định nghĩa: đệm phải, nhiều đoạn, ngắt trang giữa hộp | OPEN (mới) |
| 24 | WL-27 | Ghi chú cạnh `CMP-18` so với "Margin Notes and Warnings" ở thân sách (hộp? icon? màu?) | OPEN (mới) |
| 25 | WL-28 | Hộp tóm tắt chương: chiều cao thay đổi theo chương; thanh đỏ và ảnh ở chương khác (ảnh thay đổi kích thước?) | OPEN (mới) |
| 26 | WL-29 | Quy tắc bullet 2 cột (cột 2 tại x = 360,4): cố định hay tính theo nội dung | OPEN (mới) |
| 27 | WL-30 | Nguyên nhân bleed phải của `STR-01` biến thiên 640–649 | OPEN (mới) |

---

## D. Giới hạn của Phần 3
- Chỉ có 1 trang chương/mục/tiểu mục: các hành vi (đếm lại, ngắt trang giữa hộp, heading 2 dòng, trang chẵn) vẫn là giả thuyết.
- Hai mốc suy luận cần kiểm chứng: lý do neo khối đỏ x = 266,5 (`WL-23`) và lý do folio ở 709,8 (`WL-21`).
- Ảnh đầu chương (Arco Images/Alamy) là ảnh bản quyền; bản dựng chỉ cần ô giữ chỗ cùng kích thước 192×180 bp.

---

<a id="phan-4"></a>

# ══════ PHẦN 4 — FIGURE, TABLE, EXAMPLE, TECHNOLOGY MASTERY, BOX ══════

# DELTA AUDIT + SCL v4 — PHẦN 4/N
**Nguồn:** Calculus Early Transcendentals 10e — Figure, Table, Example, Technology Mastery, Box. 5 trang liên tiếp của mục 1.1 (trang sách 68–72): 68 = chẵn/verso, 69 = lẻ/recto, 70 = chẵn, 71 = lẻ, 72 = chẵn.
**Chế độ:** Incremental Delta Auditor (chỉ ghi phần mới/tinh chỉnh/nâng cấp/mâu thuẫn so với Phần 1–3; xem `master_spec_scl_phan1.md`, `_phan2.md`, `_phan3.md`).
**Quy ước:** `[EXACT]` · `[ESTIMATED]` · `[HYPOTHESIS]`; thẻ `[NEW]` `[REFINED]` `[PROMOTED]` `[CONFLICT]`. Đơn vị `bp`, tọa độ từ góc trên-trái khổ cắt (612×738 bp); x trang chẵn = x trang lẻ − 16,1. "STT" = số thứ tự dòng trong mỗi bảng.
**Slug (bỏ qua):** "August 31, 2011 19:37 C01 Sheet number 2–6 Page number 68–72" (tệp `C01` = Chương 1).
**Ghi chú đo:** hình vẽ là vector (không phải ảnh), chỉ có 1 ảnh raster (Mandelbrot). Đổ bóng hình nêm hồng ở hình 1.1.4 là ~230 đường cong mảnh nối nhau mô phỏng gradient.

---

## A. Giải mã Watchlist từ lượt trước

| STT | ID | Kết quả | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Chưa có tiêu đề mục/chương 2 dòng (heading tiểu mục đều 1 dòng) | `[OPEN]` |
| 2 | WL-04 | Dòng chữ cuối trang đầy (trang 68) ở baseline **694,0**; đáy khung hộp định nghĩa trang 72 ở y = **695,3**. Cùng mốc 693,8 của Phần 1. `\textheight` ≈ 694,0 − 59,2 + 4,2 = **639 bp ≈ 641 pt** (đỉnh hộp chữ 59,2 từ baseline đầu 67,0; 4,2 = chiều sâu dòng 10/12) | `[RESOLVED]` (`[ESTIMATED]`) |
| 3 | WL-05 | Cân cột nhiều cột: không gặp | `[OPEN]` |
| 4 | WL-06 | Heading cấp thấp hơn tiểu mục (dạng `TYP-BI` 12 pt): không gặp. Times-BoldItalic chỉ thấy cỡ 10 (thuật ngữ in đậm nghiêng) và 11 ("Solution.") | `[OPEN]` |
| 5 | WL-07 | Công thức hiển thị đã xuất hiện (15 công thức đánh số): căn giữa cột, số công thức canh phải. Khoảng cách trên/dưới đo được (B.5, `CMP-28`). Phông toán: MTMI (chữ), MTSYN (ký hiệu), MTEX (ngoặc lớn), MathematicalPi, TechTimesTrig, Symbol | `[RESOLVED]` (phần định dạng); phông thay thế → WL-35 |
| 6 | WL-08 | Thêm mẫu độ rộng; chưa chốt phông Formata thay thế | `[OPEN]` |
| 7 | WL-09 | Vùng trống trái chứa: hình, chú thích hình, hộp ghi chú xanh lá, hộp Technology Mastery, bảng 1.1.2, ảnh có credit. Bề rộng phần tử cạnh = **131,5–131,9 bp** (hộp 63,3→194,8; ảnh 63,2→195,1). Margin note là **hộp**, không phải chữ trần | `[RESOLVED]` |
| 8 | WL-10 | Định dạng đánh số: hình `1.1.n`, bảng `1.1.n`, định nghĩa `1.1.n`, ví dụ `n` (số nguyên), công thức `(n)` liên tục đến (15) trong mục 1.1. Reset ở ranh giới mục/chương: chưa kiểm chứng | `[OPEN]` (đã có định dạng) |
| 9 | WL-11 | Hộp định nghĩa nhiều đoạn có công thức bên trong đã thấy (`CMP-23` refined); khối Example và 2 loại hộp bên lề đã thấy. Định lý, cảnh báo, "Focus on Concepts": chưa | `[OPEN]` |
| 10 | WL-12 | Dấu kết ví dụ là tam giác đỏ ◀; dấu kết chứng minh vẫn chưa thấy. Caption bảng/hình đã có | `[OPEN]` (một phần) |
| 11 | WL-13 | Thân Times = K100; chữ hộp bên lề, nhãn hình, bảng, hộp, số hiệu hình/bảng = gray 0 hoặc K100 lẫn lộn (B.1) | `[OPEN]` |
| 12 | WL-14 | Đoạn đầu sau heading tiểu mục: baseline +12,0 (không thêm khoảng); đoạn sau display: không thụt | `[OPEN]` (bổ sung) |
| 13 | WL-15 | Kẻ TOC verso: không gặp | `[OPEN]` |
| 14 | WL-16 | Độ rộng dòng TOC: không gặp | `[OPEN]` |
| 15 | WL-17 | Keo dọc TOC: không gặp | `[OPEN]` |
| 16 | WL-18 | Buộc khối phụ lục sang trang mới: không gặp | `[OPEN]` |
| 17 | WL-19 | Icon `STR-06`/icon "Technology Exercises": không gặp; tam giác ▲▶◀ là vector đơn giản (`STR-17`) | `[OPEN]` |
| 18 | WL-21 | Header trang chính văn: verso = "**folio  Chapter 1 / Limits and Continuity**" (canh trái); recto = "**1.1 Limits (An Intuitive Approach)  folio**" (canh phải). Không có footer ở các trang tiếp theo (`CMP-03b` chỉ ở mở chương) | `[RESOLVED]` |
| 19 | WL-22 | Mở chương trên trang chẵn: không gặp | `[OPEN]` |
| 20 | WL-23 | Neo khối đỏ chương 266,5: không gặp | `[OPEN]` |
| 21 | WL-24 | Nhãn hộp khác (THEOREM, WARNING…): không gặp; chỉ DEFINITION | `[OPEN]` |
| 22 | WL-25 | Heading tiểu mục giữa trang: baseline cách dòng cuối đoạn trước ≈ 30 bp (2,5 dòng) rồi thân bài +12,0; chưa có heading 2 dòng | `[OPEN]` (một phần) |
| 23 | WL-26 | Hộp định nghĩa: có 2 đoạn + công thức trong hộp (đã thấy); chưa có ngắt trang giữa hộp | `[OPEN]` |
| 24 | WL-27 | Margin note: là hộp xanh lá có thanh xanh dương trên (`CMP-31`) và hộp vàng "Technology Mastery" (`CMP-32`) | `[RESOLVED]` |
| 25 | WL-28 | Hộp tóm tắt chương: không gặp | `[OPEN]` |
| 26 | WL-29 | Bullet 2 cột: không gặp | `[OPEN]` |
| 27 | WL-30 | Bleed phải kẻ: không gặp | `[OPEN]` |

---

## B. Nhật ký Delta

### B.1 — M2 Màu & M4 Nét

| STT | Thẻ | ID | Phát hiện |
|---|---|---|---|
| 1 | `[NEW]` | `COL-10` | Xanh dương đường cong CMYK .7/.2/0/0. Nét 1,12 bp (đường chính), 0,3 bp (viền chấm). HEX chưa lấy mẫu `[EXACT]` CMYK |
| 2 | `[NEW]` | `COL-11` | Tím cát tuyến CMYK .3/.7/0/0 (đường 0,75 bp) |
| 3 | `[NEW]` | `COL-12` | Cam-đỏ đường gióng CMYK 0/.8/.6/0 (0,6 bp, nét đứt); biến thể 0,05/.8/.6/0 cho cung đánh dấu |
| 4 | `[NEW]` | `COL-13` | Xanh nhạt tô vùng diện tích CMYK .1/0/0/.1 ≈ #CFE8F2 (mẫu pixel) |
| 5 | `[NEW]` | `COL-14` | Xanh nhạt ô tiêu đề bảng CMYK .2/.1/0/0 ≈ #CCDCF3 (mẫu pixel) |
| 6 | `[NEW]` | `COL-15` | Vàng nhạt hộp Technology Mastery CMYK 0/0/.2/0 ≈ #FFFCCC (mẫu pixel). Khác `COL-08` (0/.02/.15/0) |
| 7 | `[NEW]` | `COL-16` | Xanh lá nhạt hộp ghi chú bên lề CMYK .1/0/.1/0 ≈ #E6F6E5 (mẫu pixel) |
| 8 | `[REFINED]` | `COL-03` | Xanh ngọc (1/0/.3/0 ≈ #00ABBF) dùng cho tam giác ▲▶ trước số hiệu hình |
| 9 | `[REFINED]` | `COL-07` | Xanh ngọc-lục (.7/0/.3/0) dùng thêm cho mũi tên "tiến về" trong hình; ô vuông tiểu mục giống Phần 3 |
| 10 | `[REFINED]` | `COL-01` | Dùng thêm: nhãn "Example n", tam giác ▶ và ◀, "Solution.", kẻ mảnh trên nhãn ví dụ |
| 11 | `[REFINED]` | `COL-02` | Dùng thêm: lưới/viền bảng (0,5 bp), thanh trên hộp bên lề (2,0 bp), tiêu đề "TECHNOLOGY MASTERY" |
| 12 | `[REFINED]` | `COL-09` | Xám K30 dùng thêm cho viền hộp chú thích trong hình (0,75 bp) |
| 13 | `[REFINED]` | `COL-04`/`COL-05` | Quy luật đen: thân/công thức/số hiệu hình K100 ở nửa đầu trang, gray 0 ở nửa sau cùng trang (hộp, "Table 1.1.x", caption); đây là sản phẩm in, vẫn đề xuất một đen duy nhất |

**Nét & hình học mới**

| STT | Thẻ | ID | Thông số |
|---|---|---|---|
| 1 | `[NEW]` | `STR-12` | Trục tọa độ: 0,5 bp K100, đầu mũi tên đặc K100; nhãn trục Times-Italic 7,5 |
| 2 | `[NEW]` | `STR-13` | Đường cong hàm số: 1,12 bp `COL-10`; điểm đánh dấu: chấm tròn đặc `COL-10` ø ≈ 3 bp viền 0,3 bp |
| 3 | `[NEW]` | `STR-14` | Lưới bảng: 0,5 bp `COL-02`, viền ngoài cùng nét |
| 4 | `[NEW]` | `STR-15` | Đường gióng nét đứt: 0,6 bp `COL-12`; mũi tên "Left side/Right side": 0,6 bp `COL-12` + đầu mũi tên đặc (y = 471,8 trang 70) |
| 5 | `[NEW]` | `STR-16` | Thanh trên hộp bên lề: 1,99 bp `COL-02`, dài 131,5; cách đỉnh hộp **2,0–2,1 bp** (khoảng trắng) |
| 6 | `[NEW]` | `STR-17` | Tam giác nhãn: 5,8 × 5,8 bp đặc. `COL-03` (▲ số hiệu hình, ▶ số hiệu hình đặt bên); `COL-01` (▶ trước "Example", ◀ kết ví dụ) |
| 7 | `[NEW]` | `STR-18` | Hộp chú thích trong hình (VD "As x approaches 0…"): viền 0,75 bp `COL-09`, không nền, x = 328,9→439,4; y = 574,2→599,4 (trang 71) |
| 8 | `[NEW]` | `STR-19` | Kẻ mảnh trên nhãn ví dụ: 0,5 bp `COL-01`, dài đúng chiều rộng chữ "Example n" + 0,1 (60,4 bp), cách baseline nhãn **12,0** (12,5 ở đầu trang) |

### B.2 — M3 Typography

| STT | Thẻ | ID | Thông số |
|---|---|---|---|
| 1 | `[NEW]` | `TYP-FIGCAP` | Số hiệu hình: Times-Bold 8 pt, gray 0/K100, "Figure 1.1.2" (chỉ số, không lời giải thích, trừ hình bên lề có chú thích riêng); đi sau tam giác `STR-17` cách 1,7 bp (tam giác x = 47,1→52,9; chữ từ 55) |
| 2 | `[NEW]` | `TYP-FIGLBL` | Nhãn trong hình: Times-Italic 7,5 (nhãn trục x, y); Times-Italic 8 (điểm P, Q, a, b; hàm y = f(x)); Times-Roman 9 + Times-Italic 9 (nhãn tiểu hình "(a)", "(b)", "(c)"); Times-Roman 6/6,5/7,5 (chỉ số, số mũ, số vạch); **TradeGothic 7,5** (chú thích "Tangent line", "Secant line", "Left side", "Right side", hộp chú thích) |
| 3 | `[NEW]` | `TYP-EXLBL` | "Example n": Formata-Medium 10 pt `COL-01`, đứng sau tam giác ▶ `COL-01` cách 5,6; phần đề bài tiếp ngay (Times-Roman 10) cách 10,0 |
| 4 | `[NEW]` | `TYP-SOL` | "Solution.": Times-**BoldItalic 11 pt** `COL-01`; lời giải tiếp ngay cách 10,0 (9,5 ở trang lẻ) |
| 5 | `[NEW]` | `TYP-TBLCAP` | Tiêu đề bảng: Times-Bold 9 pt, gray 0, "Table 1.1.1"; canh **giữa** theo bề rộng bảng; baseline cách đỉnh bảng 6,5–6,7 bp |
| 6 | `[NEW]` | `TYP-TBL` | Ô bảng: Times-Roman 9 pt (bảng 1.1.1, 1.1.2, 1.1.3), Times-Roman 8 pt (bảng rộng 1.1.8); tên biến "x", "f(x)" Times-Italic; "(radians)" Times-RomanSC 9 |
| 7 | `[NEW]` | `TYP-MBOX` | Hộp bên lề: Formata-Regular **7/10 pt** gray 0, canh trái, chữ nghiêng Formata-Italic 7; toán MTMI 8 pt. Đệm trái 5,9 (chữ x = 53 trên hộp 47,1) |
| 8 | `[NEW]` | `TYP-TMHEAD` | "TECHNOLOGY MASTERY": Formata-**Bold 7,5 pt** HOA `COL-02`, x = 63,3 (lề trong), baseline cách thanh xanh 5,5 bp phía trên (b = 163; thanh y = 168,5) |
| 9 | `[REFINED]` | `TYP-CAPT` | Credit ảnh 6 pt dùng lại ("© James Oakley/Alamy" tại baseline 640, đáy ảnh 631,9 + 8,1 — đúng như Phần 3) |
| 10 | `[NEW]` | `TYP-MCAPT` | Chú thích ảnh bên lề: Times-Italic 8 pt, pitch ≈ 9,5, ragged-right; thuật ngữ in Times-BoldItalic 8 ("Mandelbrot Set"); đoạn đầu cách credit 11 bp |
| 11 | `[NEW]` | `TYP-EQN` | Công thức hiển thị Times/MTMI 10 pt, **căn giữa** cột chính; số công thức "(n)" Times-Roman 10 canh phải tại mép phải cột (549,3 verso / 565,4 recto) cùng baseline trục công thức |
| 12 | `[NEW]` | `TYP-RUNHEAD` | Running head chính văn: Formata-Medium 9 (tên) + Formata-Bold 9 (folio), baseline 42,9; verso: folio x = 47,1, tên "Chapter 1 / Limits and Continuity" x = 67,6; recto: tên "1.1 Limits (An Intuitive Approach)" x₁ = 545, folio x₁ = 565,4; khoảng cách tên-folio 10,0 |
| 13 | `[REFINED]` | `TYP-BI` | Times-BoldItalic 10 pt cho thuật ngữ mới ("secant line", "tangent line", "two-sided limit", "one-sided limit"); thuật ngữ nhẹ hơn dùng Times-Italic ("tangent", "limiting position", "right", "left") |
| 14 | `[REFINED]` | `TYP-MATH` | Bổ sung: MTSYN (=, −, →, ≠, ≈), MTEX (ngoặc nhọn lớn của hàm từng khúc), MathematicalPi (dấu 3 chấm dọc trong bảng), TechTimesTrig (tên hàm lượng giác/lim trong công thức), Symbol (=, − trong nhãn hình); chỉ số Times-Roman 7, số mũ Times-Roman 7 |

Phông mới trong tệp: Formata-Italic (đã có từ TOC), **TradeGothic**, **Symbol**, **MTSYN**, **MTEX**, **MathematicalPi-Three**, **TechTimesTrig**, **Times-RomanSC**.

### B.3 — M1 Hình học & mốc vị trí

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[PROMOTED]` GEO-03 | Vùng trống trái = **vùng phần tử bên lề**: rộng **131,5–131,9 bp** (63,3→194,8 recto; 47,1→178,7 verso); cách cột chính 11,5. `ESTIMATED -> EXACT` |
| 2 | `[PROMOTED]` GEO-04 | Dòng đầu trang tiếp ở baseline 67,0 (xác nhận 4 trang: heading tiểu mục trang 68 và 70, hộp ví dụ ở 73,0 trang 71 vì kẻ trên nhãn ở 60,5) |
| 3 | `[REFINED]` GEO-04 | Mốc dọc: header 42,9; đoạn đầu trang 79,0 (sau heading 67,0); dòng cuối trang đầy 694,0 |
| 4 | `[NEW]` | **Vị trí hình**: (a) hình nhỏ đặt trong vùng bên lề, số hiệu hình **bên dưới** với tam giác ▲; (b) hình rộng (trải qua cột chính, vài hình trải qua cả vùng bên lề) có số hiệu hình **bên trái/góc dưới trái** hình với ▶ (hình 1.1.4: số hiệu x = 138→179 canh phải vào mép vùng bên lề 178,7; hình 1.1.10: số hiệu x = 206,7→259, baseline 600 cạnh dưới hình); (c) hình/bảng rộng toàn khối (trang 70, hình 1.1.8) có số hiệu ▲ ở góc dưới trái x = 47,1 (lề trong khối chữ). Quy tắc dịch trang chẵn/lẻ: cùng x tương đối với khối chữ `[HYPOTHESIS]` → WL-31 |
| 5 | `[NEW]` | **Hình nhỏ bên lề**: rộng ≤ 131,9 bp; hình 1.1.2/1.1.3/1.1.5/1.1.6 đều nằm trong vùng này, đỉnh hình thẳng hàng với dòng chữ gần nhất (VD hình 1.1.5 cao 64,8→218) |
| 6 | `[REFINED]` GR-07 | Khoảng giữa hình-thân: các dòng thân kế tiếp không đổi pitch 12,0; hình dạng phao (float) không chen vào khoảng parskip |
| 7 | `[NEW]` | Thụt đầu dòng: **có** (x = 202 trang chẵn / 218 trang lẻ, `\parindent` ≈ 11,4) cho đoạn thứ 2 trở đi sau một đoạn văn; **không** thụt cho đoạn đầu sau heading, sau công thức hiển thị, sau hộp, sau ví dụ/bảng/hình |

### B.4 — `[CONFLICT]`

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[CONFLICT]` | **Chữ ký tiêu đề tiểu mục bị đẩy lên đầu trang:** Phần 3 (trang mở chương) heading tiểu mục có kẻ đỏ mảnh phía trên (`STR-07`) và khoảng 24,4; trong 5 trang này heading tiểu mục **không có** kẻ đỏ mảnh phía trên; baseline cách đoạn trước ≈ 30 bp (giữa trang) hoặc đầu trang 67,0. *Nguyên nhân:* kẻ đỏ mảnh `STR-07` thuộc **đoạn dẫn đầu mục** (`CMP-21`), không thuộc heading tiểu mục. *Quy tắc tổng quát:* `STR-07` chỉ đi kèm `CMP-21`; heading tiểu mục `CMP-22` đứng độc lập |
| 2 | `[CONFLICT]` | **Thân thuật ngữ ở Phần 3** ("*function*" nghiêng) so với 5 trang này (đậm nghiêng "**secant line**", "**tangent line**", "**two-sided limit**"). *Nguyên nhân:* thiết kế có chủ đích: Times-Italic = từ mới thông thường hoặc ý nhấn; Times-BoldItalic = thuật ngữ chính được định nghĩa ngay tại đó. *Quy tắc:* macro `\term{}` (BoldItalic) cho thuật ngữ chính, `\emph{}` (Italic) cho nhấn mạnh |
| 3 | `[CONFLICT]` | **Folio chân trang `CMP-03b`**: Phần 3 giả thuyết có thể có ở mọi trang chính văn; 5 trang này **không có footer**. *Kết luận:* `CMP-03b` chỉ ở trang mở chương; trang tiếp theo dùng header (`CMP-24`) |
| 4 | `[CONFLICT]` | **Màu vàng nhạt**: `COL-08` (0/.02/.15/0, hộp tóm tắt chương) và `COL-15` (0/0/.2/0, hộp Technology Mastery) là hai màu khác nhau; sai khác nhỏ nhưng khác loại thành phần. Giữ 2 token riêng |

### B.5 — M6/M7/M8/M10 Thành phần mới

| STT | Thẻ | ID | Mô tả |
|---|---|---|---|
| 1 | `[REFINED]` | `CMP-02` → `CMP-24` | **Running head chính văn** (xem `TYP-RUNHEAD`): verso "folio  Chapter n / Tên chương" canh trái; recto "n.m Tên mục  folio" canh phải; không đường kẻ, không footer. Tách `CMP-24` cho chính văn; `CMP-02` giữ cho tiền phần. *Gợi ý:* `fancyhdr`: `\fancyhead[LE]{\textbf{\thepage}\hspace{10bp}Chapter \thechapter\ / \leftmark}`, `\fancyhead[RO]{\rightmark\hspace{10bp}\textbf{\thepage}}`; trang mở chương dùng `\thispagestyle{plain}` kiểu `CMP-03b` |
| 2 | `[NEW]` | `CMP-25` | **Hình bên lề.** Hình vector trong vùng ≤ 131,9 bp, số hiệu ▲ ở bên dưới (`TYP-FIGCAP`), căn trái tại mép vùng bên lề. *Gợi ý:* `marginfigure` (tufte-latex/sidenotes) hoặc `\marginpar` với `\captionsetup`; tam giác bằng TikZ `\node[isosceles triangle, fill=COL-03]` |
| 3 | `[NEW]` | `CMP-26` | **Hình rộng.** Hình trải qua cột chính (có thể lấn vào vùng bên lề); tiểu hình có nhãn "(a)", "(b)" Times 9 canh giữa dưới từng tiểu hình; số hiệu ▶/▲ ở bên trái/góc dưới trái theo B.3 mục 4; không có chú thích dài. *Gợi ý:* `figure*`/`wrapfigure` + `subcaption` tùy biến, hoặc TikZ picture nhúng |
| 4 | `[NEW]` | `CMP-27` | **Khối Example.** (1) kẻ mảnh `STR-19` trên nhãn; (2) tam giác ▶ `STR-17` + "Example n" `TYP-EXLBL`; (3) đề bài chạy liền sau nhãn trên cùng dòng, dòng sau về cột trái (không thụt treo); (4) "Solution." `TYP-SOL` ở đầu đoạn mới cách đề bài 12 pt (1 dòng trống: baseline 471 → 495 = 24,0), lời giải chạy liền sau; (5) kết ví dụ bằng tam giác ◀ `COL-01` 5,8 bp đặt **liền sau chữ cuối dòng cuối** (cách ≈ 6 bp, không canh phải) — dòng cuối cùng của khối có thể là công thức hiển thị, khi đó ◀ cuối đoạn văn kế tiếp. Không có khung, không nền, ngắt trang tự do. Bộ đếm ví dụ: Example 1, 2, 3 (số nguyên) `[EXACT]`; reset theo mục `[HYPOTHESIS]` → WL-10. *Gợi ý:* `\newenvironment{example}` + `\newcounter{example}[section]`, ◀ bằng `\hfill`-less `\raisebox` TikZ |
| 5 | `[NEW]` | `CMP-28` | **Công thức hiển thị có số.** Căn giữa cột chính; số `(n)` canh phải (x₁ = 549,3 verso / 565,4 recto) cùng baseline với trục công thức; khoảng cách: sau dòng cuối ngắn không chạm công thức: **8,0 bp** (baseline→baseline, ví dụ 519 → 527); sau dòng dài hoặc công thức cao (phân số): **26,0 bp** (text baseline 560 → trục 586); dưới công thức: 21,0 bp (1 dòng) đến 24,0 bp (phân số cao, 586 → 610); đoạn sau công thức **không thụt**. Công thức nhiều phần ngăn bằng khoảng trắng đều ("f(x) → L    as    x → a": cách 12 bp quanh "as"). *Gợi ý:* `amsmath` `equation`/`gather` + `\tag`; `\abovedisplayshortskip=8bp`, `\abovedisplayskip=12bp plus 3bp minus 9bp` (`[ESTIMATED]`), `\belowdisplayskip` tương ứng; `leqno` tắt (số bên phải) |
| 6 | `[NEW]` | `CMP-29` | **Bảng rộng hai hàng.** Viền và lưới 0,5 bp `COL-02`; ô tiêu đề cột đầu ("x", "f(x)") và ô trống giữa tô `COL-14`; cao 34,3–34,4 bp = 2 hàng × 17,2; chữ ô Times 9 (bảng 1.1.1) hoặc 8 (bảng 1.1.8) canh giữa; tiêu đề `TYP-TBLCAP` canh giữa trên bảng 6,5 bp. Bảng 1.1.8 trải qua toàn khối chữ: x = 48,7→548,9 (verso), cột "x → 2" ở giữa tô `COL-14`; chú thích "Left side / Right side" `TYP-FIGLBL` TradeGothic 7,5 canh giữa dưới mỗi nửa, kèm mũi tên `STR-15` chỉ về ô giữa (y = 471,8). Bảng 1.1.1: x = 135.6→565,1 (recto), y = 271,7→306,0. *Gợi ý:* `tabularx`/`array` + `\arrayrulecolor`, `\cellcolor`; tiêu đề ngoài bảng bằng `\captionof` canh giữa |
| 7 | `[NEW]` | `CMP-30` | **Bảng ba đường kẻ ngang (mở).** Tiêu đề `TYP-TBLCAP`; kẻ trên/kẻ dưới tiêu đề cột/kẻ dưới đều 0,5 bp `COL-02`; không kẻ dọc; Times 9; hàng 12,0 bp (bảng 1.1.3: 188, 200, 212, 224, 236); dấu "⋮" ba chấm dọc ở cuối cột (pitch 6,0). Bảng 1.1.3: x = 130,1→305,3 (rộng 175,2); bảng 1.1.2 nằm trong vùng bên lề x ≈ 71,8→185,6 (ngoài kích thước vùng bên lề 131,9 do chiều rộng thật; `[ESTIMATED]` từ ảnh). Cột tiêu đề hai dòng ("x" trên, "(RADIANS)" Times-RomanSC 9 dưới). *Gợi ý:* `booktabs` với `\toprule \midrule \bottomrule` màu `COL-02`, `\heavyrulewidth=0.5bp` |
| 8 | `[NEW]` | `CMP-31` | **Hộp ghi chú bên lề** (margin note kiểu hộp). Hộp x = 63,3→194,8 (recto) / 47,1→178,7 (verso), rộng 131,5; nền `COL-16`; **thanh xanh `STR-16` trên** (1,99 bp `COL-02`, cách đỉnh hộp 2,0–2,1); chữ `TYP-MBOX` Formata 7/10 gray 0; đệm trái 5,9; baseline đầu cách đỉnh hộp ≈ 11,5, baseline cuối cách đáy ≈ 6,5 (chiều cao = 10 × (số dòng − 1) + 18, `[ESTIMATED]`: hộp 2 dòng cao 27,5; 6 dòng 67,45); không viền. Neo ngang dòng văn tham chiếu (đỉnh hộp thẳng hàng với đỉnh hộp định nghĩa ở trang 72; đáy thẳng hàng ở trang 70) `[HYPOTHESIS]` → WL-27b. *Gợi ý:* `tcolorbox` `enhanced, frame hidden, colback=COL-16, top=…`, thanh trên bằng `overlay`; đặt bằng `marginnote`/`\marginpar` |
| 9 | `[NEW]` | `CMP-32` | **Technology Mastery.** Giống `CMP-31` nhưng nền `COL-15` (vàng), có **tiêu đề "TECHNOLOGY MASTERY"** `TYP-TMHEAD` phía trên thanh xanh (baseline cách thanh 5,5). Hộp trang 71: x = 63,3→194,8; y = 171,5→250,4 (cao 78,9, 7 dòng); thanh y = 168,5 (167,5→169,5); tiêu đề b = 163. *Gợi ý:* dùng `CMP-31` với tùy chọn `colback` và `title` |
| 10 | `[NEW]` | `CMP-33` | **Ảnh bên lề có credit + chú thích.** Ảnh Mandelbrot: JPEG CMYK 275×229 px (150 ppi) = 131,9 × 109,8 bp tại x = 63,2→195,1, y = 522,1→631,9 (trang 69); credit `TYP-CAPT` baseline 640 (đáy + 8,1); chú thích `TYP-MCAPT` bắt đầu baseline 651 (credit + 11) pitch ≈ 9,5, 5 dòng; chú thích nghiêng, thuật ngữ đậm nghiêng. Ảnh là bản quyền; dùng khung giữ chỗ 131,9×109,8 bp |
| 11 | `[REFINED]` | `CMP-23` | **Hộp định nghĩa nhiều đoạn có công thức.** Trang 70: x = 190,6→549,3, y = 537,2→683,6 (cao 146,4); trang 72: y = 523,9→695,3 (cao 171,4). Nhãn "1.1.1 LIMITS (AN INFORMAL VIEW)": số `TYP-DEFLBL` Times-Bold 10 `COL-02`, nhãn Times-BoldSC 10 `COL-02`, tiêu đề phụ trong ngoặc cũng small caps; nội dung gồm 2–3 đoạn và 1–2 công thức đánh số căn giữa trong hộp (số `(6)`, `(14)`, `(15)` canh phải sát đệm phải 7,0 bp `[ESTIMATED]`). Viền 1,0 bp `COL-09`, không nền. Đệm trái 7,0 như Phần 3 |
| 12 | `[REFINED]` | `CMP-22` | Heading tiểu mục giữa trang: baseline cách dòng cuối đoạn trước ≈ 30,0 bp, thân +12,0 (ô vuông `STR-09` nhô vào vùng trống). Trang đầu trang: baseline 67,0; không còn kẻ đỏ mảnh phía trên (xem B.4 mục 1) |
| 13 | `[REFINED]` | `CMP-06` | Bổ sung quy tắc thụt đầu dòng (B.3 mục 7) |

### B.6 — Vi chi tiết (Lớp 4–5)

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` | Tham chiếu chéo là chữ trần: "Figure 1.1.3a", "Table 1.1.1", "Formula (2)", "(Web Appendix G)", "(see p. xx)"; chữ cái tiểu hình nghiêng ("1.1.3*a*"); không có siêu liên kết màu |
| 2 | `[NEW]` | Biến toán nội dòng MTMI, chỉ số "tan", "sec" dùng Times-Roman 7 (không nghiêng) |
| 3 | `[NEW]` | Dấu "±" và "→" trong bảng dùng Times/MTSYN; số thập phân không canh dấu chấm (căn giữa ô) |
| 4 | `[NEW]` | Hàm từng khúc dùng ngoặc nhọn lớn MTEX, canh theo trục công thức |
| 5 | `[NEW]` | Hình có "gradient" hồng ở hình 1.1.4 là ~230 đường cong nối: dựng lại bằng `tikz` `left color/right color` hoặc shading `axis` |
| 6 | `[NEW]` | Mũi tên "tiến về" nhỏ (`COL-07`) trên trục x của hình 1.1.8, 1.1.9, 1.1.10 ("x → 2 ← x") với chữ "x" nghiêng ở hai đầu |
| 7 | `[NEW]` | Từ chạy liền không khoảng trắng đặc biệt trước chữ nghiêng ("term *function*") |

---

## C. Đồng bộ SCL v4

### C1. Bảng Cập nhật Registry (chỉ dòng mới/sửa so với SCL v3)

| STT | Thao tác | ID | Thông số cốt lõi cập nhật | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| 1 | NEW | COL-10 | CMYK .7/.2/0/0 (đường cong hàm, 1,12 bp) | [EXACT] | P4 |
| 2 | NEW | COL-11 | CMYK .3/.7/0/0 (cát tuyến) | [EXACT] | P4 |
| 3 | NEW | COL-12 | CMYK 0/.8/.6/0 (đường gióng đứt 0,6 bp; mũi tên Left/Right side) | [EXACT] | P4 |
| 4 | NEW | COL-13 | CMYK .1/0/0/.1 ≈ #CFE8F2 (vùng diện tích) | [EXACT]/[ESTIMATED] | P4 |
| 5 | NEW | COL-14 | CMYK .2/.1/0/0 ≈ #CCDCF3 (ô tiêu đề bảng) | [EXACT]/[ESTIMATED] | P4 |
| 6 | NEW | COL-15 | CMYK 0/0/.2/0 ≈ #FFFCCC (hộp Technology Mastery) | [EXACT]/[ESTIMATED] | P4 |
| 7 | NEW | COL-16 | CMYK .1/0/.1/0 ≈ #E6F6E5 (hộp ghi chú bên lề) | [EXACT]/[ESTIMATED] | P4 |
| 8 | REFINED | COL-01/02/03/07/09 | Phạm vi dùng thêm (nhãn Example, ◀▶, lưới bảng, thanh hộp, tam giác hình, mũi tên, hộp chú thích) | [EXACT] | P4 |
| 9 | NEW | STR-12 | Trục 0,5 bp K100 + đầu mũi tên đặc | [EXACT] | P4 |
| 10 | NEW | STR-13 | Đường cong 1,12 bp COL-10; chấm đánh dấu ø≈3 | [EXACT]/[ESTIMATED] | P4 |
| 11 | NEW | STR-14 | Lưới bảng 0,5 bp COL-02 | [EXACT] | P4 |
| 12 | NEW | STR-15 | Gióng đứt 0,6 bp COL-12; mũi tên Left/Right side | [EXACT] | P4 |
| 13 | NEW | STR-16 | Thanh trên hộp bên lề 1,99 bp COL-02, dài 131,5, cách đỉnh hộp 2,0–2,1 | [EXACT] | P4 |
| 14 | NEW | STR-17 | Tam giác 5,8×5,8 bp: COL-03 (▲▶ hình), COL-01 (▶ ví dụ, ◀ kết) | [EXACT] | P4 |
| 15 | NEW | STR-18 | Hộp chú thích trong hình: 0,75 bp COL-09 | [EXACT] | P4 |
| 16 | NEW | STR-19 | Kẻ mảnh trên nhãn ví dụ 0,5 bp COL-01, dài bằng chữ "Example n"; cách baseline 12,0 | [EXACT] | P4 |
| 17 | NEW | TYP-FIGCAP | Times-Bold 8 (số hiệu hình) sau tam giác 1,7 | [EXACT] | P4 |
| 18 | NEW | TYP-FIGLBL | Nhãn hình: Times-Italic 7,5/8, Times 9 "(a)", TradeGothic 7,5 | [EXACT] | P4 |
| 19 | NEW | TYP-EXLBL | Formata-Medium 10 COL-01 + ▶ cách 5,6; đề bài cách 10,0 | [EXACT] | P4 |
| 20 | NEW | TYP-SOL | Times-BoldItalic 11 COL-01 "Solution." | [EXACT] | P4 |
| 21 | NEW | TYP-TBLCAP | Times-Bold 9 canh giữa, cách bảng 6,5 | [EXACT] | P4 |
| 22 | NEW | TYP-TBL | Times 9 (hoặc 8); italic cho biến; Times-RomanSC 9 | [EXACT] | P4 |
| 23 | NEW | TYP-MBOX | Formata-Regular 7/10 gray 0; MTMI 8; đệm trái 5,9 | [EXACT] | P4 |
| 24 | NEW | TYP-TMHEAD | Formata-Bold 7,5 HOA COL-02; cách thanh 5,5 | [EXACT] | P4 |
| 25 | NEW | TYP-MCAPT | Times-Italic 8, pitch ≈9,5; thuật ngữ BoldItalic | [EXACT]/[ESTIMATED] | P4 |
| 26 | NEW | TYP-EQN | Công thức 10 pt căn giữa; số "(n)" canh phải | [EXACT] | P4 |
| 27 | NEW | TYP-RUNHEAD | Header chính văn: verso folio+"Chapter n / Tên"; recto "n.m Tên"+folio | [EXACT] | P4 |
| 28 | REFINED | TYP-BI | BoldItalic 10 = thuật ngữ chính; Italic = nhấn mạnh | [EXACT] | P4 |
| 29 | REFINED | TYP-MATH | Thêm MTSYN, MTEX, MathematicalPi, TechTimesTrig, Symbol | [EXACT] | P4 |
| 30 | REFINED | TYP-CAPT | Credit 6 pt dùng lại cho ảnh bên lề | [EXACT] | P4 |
| 31 | PROMOTED | GEO-03 | Vùng bên lề rộng 131,5–131,9 bp (ESTIMATED → EXACT) | [EXACT] | P4 |
| 32 | PROMOTED | WL-04 | Đáy hộp chữ baseline 694,0 / hộp 695,3; `\textheight` ≈ 639 bp | [ESTIMATED] | P4 |
| 33 | REFINED | GEO-04 | Dòng đầu trang tiếp 67,0 (hộp ví dụ 73,0) ; đoạn sau heading +12,0 | [EXACT] | P4 |
| 34 | CONFLICT | STR-07 vs CMP-22 | Kẻ đỏ mảnh thuộc CMP-21 (đoạn dẫn), không thuộc heading tiểu mục | [EXACT] | P3+P4 |
| 35 | CONFLICT | TYP-IT vs TYP-BI | Italic = nhấn mạnh/từ mới nhẹ; BoldItalic = thuật ngữ chính | [EXACT] | P3+P4 |
| 36 | CONFLICT | CMP-03b | Folio chân chỉ ở trang mở chương; trang tiếp theo dùng CMP-24 | [EXACT] | P3+P4 |
| 37 | CONFLICT | COL-08 vs COL-15 | Hai vàng nhạt khác loại thành phần: giữ 2 token | [EXACT] | P3+P4 |
| 38 | REFINED | CMP-02 → CMP-24 | Header chính văn tách CMP-24 | [EXACT] | P4 |
| 39 | NEW | CMP-25 | Hình bên lề (≤131,9 bp, ▲ dưới) | [EXACT] | P4 |
| 40 | NEW | CMP-26 | Hình rộng; số hiệu ▶/▲ ở góc dưới trái | [EXACT]/[HYPOTHESIS] | P4 |
| 41 | NEW | CMP-27 | Khối Example (kẻ mảnh, ▶ nhãn, Solution., ◀ kết); không khung | [EXACT] | P4 |
| 42 | NEW | CMP-28 | Công thức hiển thị: skip 8,0/26,0 trên; 21,0–24,0 dưới; không thụt đoạn sau | [EXACT] | P4 |
| 43 | NEW | CMP-29 | Bảng rộng 2 hàng, lưới COL-02, ô COL-14, "Left/Right side" | [EXACT] | P4 |
| 44 | NEW | CMP-30 | Bảng 3 đường kẻ ngang COL-02, Times 9, hàng 12,0 | [EXACT] | P4 |
| 45 | NEW | CMP-31 | Hộp ghi chú bên lề xanh lá + thanh xanh trên | [EXACT] | P4 |
| 46 | NEW | CMP-32 | Technology Mastery (vàng COL-15 + tiêu đề trên thanh) | [EXACT] | P4 |
| 47 | NEW | CMP-33 | Ảnh bên lề 131,9×109,8 bp + credit + chú thích nghiêng | [EXACT] | P4 |
| 48 | REFINED | CMP-23 | Hộp định nghĩa nhiều đoạn có công thức bên trong | [EXACT]/[ESTIMATED] | P4 |
| 49 | REFINED | CMP-22 | Heading tiểu mục giữa trang cách 30,0; không kẻ trên | [EXACT]/[ESTIMATED] | P4 |
| 50 | REFINED | CMP-06 | Thụt đầu dòng: có (đoạn thứ 2+), không (sau heading/display/hộp/ví dụ) | [EXACT] | P4 |
| 51 | NEW | GR-17 | Đánh số: hình `c.s.n`, bảng `c.s.n`, định nghĩa `c.s.n`, ví dụ `n`, công thức `(n)` liên tục trong mục; reset ở ranh giới → WL-10 | [EXACT]/[HYPOTHESIS] | P4 |
| 52 | NEW | GR-18 | Dấu tam giác: ▲▶ xanh ngọc cho hình; ▶ đỏ mở ví dụ; ◀ đỏ kết ví dụ | [EXACT] | P4 |

### C2. Watchlist cập nhật cho Phần 5
Đã bỏ các mục RESOLVED: `WL-04`, `WL-07`, `WL-09`, `WL-21`, `WL-27`.

| STT | ID | Nội dung | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Tiêu đề chương/mục/tiểu mục 2 dòng | OPEN |
| 2 | WL-05 | Cân cột nhiều cột | OPEN |
| 3 | WL-06 | Heading cấp dưới tiểu mục (dạng TYP-BI 12 pt) | OPEN |
| 4 | WL-08 | Phông Formata thay thế; mẫu: "CONTENTS" 27 pt = 130,6; "BEFORE CALCULUS" 27 pt = 232,1; "FUNCTIONS" 13,5 = 73,5; "DEFINITION OF A FUNCTION" 9,5 = 125,3; "TECHNOLOGY MASTERY" 7,5 Bold = 101 (63→164) | OPEN |
| 5 | WL-10 | Reset bộ đếm ở ranh giới mục/chương (ví dụ, công thức, hình, bảng, định nghĩa) | OPEN |
| 6 | WL-11 | Hộp định lý, cảnh báo, "Focus on Concepts", ghi chú khác | OPEN |
| 7 | WL-12 | Dấu kết chứng minh; ký hiệu toán đặc thù; caption hình có lời chú thích (ngoài hình bên lề) | OPEN |
| 8 | WL-13 | Hợp nhất K100/gray 0; COL-03 xuất hiện ở thân sách chính | OPEN |
| 9 | WL-14 | Lệch 6 bp dòng đầu sau tiêu đề mở mục; heading sau heading | OPEN |
| 10 | WL-15 | Kẻ STR-05 verso tràn 15,0 bp ra gáy | OPEN |
| 11 | WL-16 | Độ rộng dòng TOC | OPEN |
| 12 | WL-17 | Keo dọc co giãn giữa các chương trong TOC | OPEN |
| 13 | WL-18 | Buộc khối phụ lục sang trang mới | OPEN |
| 14 | WL-19 | Icon STR-06; icon "Technology Exercises" | OPEN |
| 15 | WL-22 | Mở chương trên trang chẵn (thanh đỏ, khối đỏ, ảnh, hộp vàng tràn mép nào) | OPEN |
| 16 | WL-23 | Neo khối đỏ chương x = 266,5 | OPEN |
| 17 | WL-24 | Các nhãn hộp khác (THEOREM, WARNING, NOTE…): kiểu nhãn, màu, bộ đếm | OPEN |
| 18 | WL-25 | Heading tiểu mục 2 dòng; khoảng trên khi đứng sau hộp/hình | OPEN |
| 19 | WL-26 | Hộp định nghĩa: ngắt trang giữa hộp; đệm phải chính xác | OPEN |
| 20 | WL-28 | Hộp tóm tắt chương thay đổi theo chương; ảnh đầu chương | OPEN |
| 21 | WL-29 | Bullet 2 cột (cột 2 tại x = 360,4) | OPEN |
| 22 | WL-30 | Bleed phải của STR-01 biến thiên 640–649 | OPEN |
| 23 | WL-31 | Quy tắc đặt số hiệu hình ▲ (dưới) / ▶ (bên trái) và x tương đối trang chẵn/lẻ | OPEN (mới) |
| 24 | WL-32 | Dựng lại hình vector (gradient hồng nhiều đường cong; mũi tên; cung đánh dấu) bằng TikZ | OPEN (mới) |
| 25 | WL-33 | Kiểm chứng giá trị `\abovedisplayskip`/`\abovedisplayshortskip` trên nhiều ví dụ công thức | OPEN (mới) |
| 26 | WL-34 | Đệm phải hộp định nghĩa/ví dụ; vị trí số công thức bên trong hộp; hình ◀ khi ví dụ kết thúc bằng công thức | OPEN (mới) |
| 27 | WL-35 | Phông toán thay thế: MTMI/MTSYN/MTEX/MathematicalPi/TechTimesTrig/Symbol → STIX/newtx/mathtools | OPEN (mới) |
| 28 | WL-27b | Quy tắc neo hộp bên lề với dòng văn tham chiếu (top-align hay bottom-align) | OPEN (mới) |
| 29 | WL-36 | Hộp "Why are we requiring…" khi nhiều hộp bên lề xếp chồng trong một trang | OPEN (mới) |

---

## D. Giới hạn của Phần 4
- 5 trang đại diện, vẫn thiếu: định lý, chứng minh (dấu kết), cảnh báo, bài tập (Quick Check, Focus on Concepts, Technology Exercises), hình có chú thích dài, bảng 3 cột, "Historical note".
- Hình vector chỉ đo màu/nét/phông; tọa độ chi tiết từng đường cong không được ghi (đủ để dựng lại bằng TikZ, cần dữ liệu từ PDF nguồn nếu muốn sát từng điểm).
- Phần ghi `[ESTIMATED]` chủ yếu là đệm hộp bên lề (từ chiều cao hộp và baseline) và `\textheight`; không có số đo trực tiếp.

---

<a id="phan-5"></a>

# ══════ PHẦN 5 — QUICK CHECK, EXERCISE SET, FOCUS ON CONCEPTS ══════

# DELTA AUDIT + SCL v5 — PHẦN 5/N
**Nguồn:** Calculus Early Transcendentals 10e — Quick Check, Exercise Set, Focus on Concepts. 4 trang liên tiếp của mục 1.1 (trang sách 76–79): 76 = chẵn/verso, 77 = lẻ/recto, 78 = chẵn, 79 = lẻ. Khóa slug: "Sheet number 10–13" (= trang − 66, khớp Phần 4: 68–72 ↔ sheet 2–6).
**Chế độ:** Incremental Delta Auditor (chỉ delta so với Phần 1–4; xem `master_spec_scl_phan1..4.md`).
**Quy ước:** `[EXACT]` · `[ESTIMATED]` · `[HYPOTHESIS]`; thẻ `[NEW]` `[REFINED]` `[PROMOTED]` `[CONFLICT]`. Đơn vị bp; tọa độ từ góc trên-trái khổ cắt (612×738 bp); x trang chẵn = x trang lẻ − 16,2. "STT" = số thứ tự dòng trong mỗi bảng. Baseline = 846 − matrix_f − 54.
**Phương pháp:** pdfplumber (chars, lines, rects, curves), pdftoppm 110 dpi, đọc CMYK trực tiếp từ nội dung PDF. Hình là vector (không có ảnh raster).

---

## A. Giải mã Watchlist từ lượt trước (SCL v4, 29 mục)

| STT | ID | Kết quả | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Không có tiêu đề 2 dòng trong 4 trang | `[OPEN]` |
| 2 | WL-05 | Có **hai cột** thật ở phần bài tập: cột rộng **239,1–239,4 bp**, khe **23,9 bp** (504 = 2×240 + 24). Dòng chảy tuần tự (cột 1 đầy rồi sang cột 2), **không cân cột**: cuối cột lệch (trang 77 cột 1 kết ở b=662, cột 2 kết ở b=624…). Một bài (bài 4 của Quick Check) **bị cắt giữa hai cột** | `[RESOLVED]` |
| 3 | WL-06 | Không gặp heading cấp dưới tiểu mục. Nhãn run-in kiểu "17–20 True–False", "Writing" là loại khác (`TYP-EXRANGE`, `TYP-WRITING`) | `[OPEN]` |
| 4 | WL-08 | Thêm mẫu Formata cho tên khối: "EXERCISE SET 1.1" Medium 10 = 80,0 bp (63→143); "QUICK CHECK EXERCISES 1.1" Medium 10 = 134 (63→197); "QUICK CHECK ANSWERS 1.1" Medium 10 = 131 (79→210); "FOCUS ON CONCEPTS" Bold 7,5 (có giãn chữ) = 90 (68→158); "Graphing Utility" Regular 8 = 55; "CAS" Regular 8 = 14. Phông thay thế vẫn chưa chốt | `[OPEN]` |
| 5 | WL-10 | Quy luật đánh số: bài tập **liên tục 1–35** xuyên mọi nhóm (kể cả Focus on Concepts, Writing); hình bài tập `Figure Ex-n` và bảng `Table Ex-n` mang **số của bài tập** (không phải bộ đếm hình); Example liên tục trong mục ("Example 8"); hình văn bản `1.1.17`, `1.1.18` tiếp nối. Reset ở ranh giới mục/chương: chưa gặp | `[OPEN]` (thu hẹp) |
| 6 | WL-11 | Đã gặp **Focus on Concepts** (`CMP-39`). Định lý, cảnh báo, Historical Note: chưa gặp | `[OPEN]` (thu hẹp) |
| 7 | WL-12 | Dấu kết ví dụ ◀ đo thêm: cách chữ cuối **6,0 bp** (3 mẫu). Dấu kết chứng minh, ký hiệu toán đặc thù: chưa gặp. Dấu kết nhóm bài tập là ■ (`TYP-ENDMARK`) | `[OPEN]` (thu hẹp) |
| 8 | WL-13 | Hai kiểu đen K100 (0/0/0/1) và gray 0 xen kẽ **trong cùng một dòng** (VD "11–12 (i) Complete…" K100, số "1." gray 0). Kết luận: đó là artefact xuất bản, không phải thiết kế. Đề xuất một đen duy nhất `COL-04` | `[RESOLVED]` (quyết định thiết kế, `[HYPOTHESIS]`) |
| 9 | WL-14 | Đoạn đầu sau heading: không gặp thêm | `[OPEN]` |
| 10 | WL-15 | Kẻ STR-05 verso: không gặp | `[OPEN]` |
| 11 | WL-16 | Độ rộng dòng TOC: không gặp | `[OPEN]` |
| 12 | WL-17 | Keo dọc TOC: không gặp | `[OPEN]` |
| 13 | WL-18 | Phụ lục sang trang mới: không gặp | `[OPEN]` |
| 14 | WL-19 | Phần "icon Technology Exercises" đã gặp: **icon Graphing Utility** và **icon CAS** (`STR-24`, `CMP-40`). Phần `STR-06` (icon tiền phần) chưa gặp lại | `[RESOLVED]` (một nửa); phần còn lại → WL-19b |
| 15 | WL-22 | Mở chương trên trang chẵn: không gặp | `[OPEN]` |
| 16 | WL-23 | Neo khối đỏ chương 266,5: không gặp | `[OPEN]` |
| 17 | WL-24 | Nhãn hộp mới gặp: "QUICK CHECK EXERCISES", "EXERCISE SET", "FOCUS ON CONCEPTS", "Writing", "True–False". THEOREM/WARNING/NOTE: chưa | `[OPEN]` (thu hẹp) |
| 18 | WL-25 | Không gặp heading tiểu mục 2 dòng | `[OPEN]` |
| 19 | WL-26 | Hộp định nghĩa ngắt trang: không gặp. Nhưng **Focus on Concepts ngắt trang/cột** đã gặp (`STR-21`) | `[OPEN]` (thu hẹp) |
| 20 | WL-28 | Hộp tóm tắt chương: không gặp | `[OPEN]` |
| 21 | WL-29 | Bullet 2 cột: không gặp | `[OPEN]` |
| 22 | WL-30 | Bleed phải của STR-01: không gặp | `[OPEN]` |
| 23 | WL-31 | **Quy tắc tam giác nhãn hình:** mũi tam giác **luôn chỉ vào hình**; vị trí = cạnh còn trống: ▲ khi chú thích nằm dưới hình, ◀ khi nằm bên phải hình, ▶ khi nằm bên trái hình. Màu tam giác theo màu nhấn của khối chứa (B.4 mục 4) | `[RESOLVED]` |
| 24 | WL-32 | Dựng lại hình vector: không đo thêm | `[OPEN]` |
| 25 | WL-33 | Khoảng cách công thức hiển thị chưa có thêm đo lường mới ngoài **Solution → công thức = +17,7 bp** (B.2 mục 10) | `[OPEN]` |
| 26 | WL-34 | Ví dụ kết thúc bằng công thức: không gặp (Example 8 kết thúc bằng văn bản) | `[OPEN]` |
| 27 | WL-35 | Phông toán: thêm MathematicalPi-One, MathematicalPiOneOblique, NewCenturySchlbk-Italic, Helvetica-Bold | `[OPEN]` |
| 28 | WL-27b | Neo hộp bên lề: không gặp hộp bên lề mới. Hình 1.1.18 (panel lưới) nằm vùng trái, đỉnh cách dòng ví dụ… chưa kết luận | `[OPEN]` |
| 29 | WL-36 | Hộp bên lề xếp chồng: không gặp | `[OPEN]` |

---

## B. Nhật ký Delta

### B.1 — M2 Màu & M4 Nét

| STT | Thẻ | ID | Phát hiện |
|---|---|---|---|
| 1 | `[NEW]` | `COL-17` | Xám K40 CMYK 0/0/0/.4: lưới và viền khung hình 1.1.18 (0,5 bp) |
| 2 | `[NEW]` | `COL-18` | Xám K50 CMYK 0/0/0/.5: lưới trong các hình bài tập (0,5 bp) |
| 3 | `[NEW]` | `COL-19` | Xanh ngọc nhạt CMYK .5/0/.15/0: dấu kết nhóm bài tập ■ (ZapfDingbats 8) |
| 4 | `[NEW]` | `COL-20` | Vàng CMYK 0/.1/.3/0: nền icon Graphing Utility |
| 5 | `[NEW]` | `COL-21` | Xanh nhạt CMYK .2/0/.1/0: nền icon CAS |
| 6 | `[PROMOTED]` | `COL-14` | CMYK đọc trực tiếp = **.2/.08/0/0** (Phần 4 ghi .2/.1/0/0 từ mẫu pixel). Cập nhật thông số chính xác hơn; dùng cho ô tiêu đề bảng bài tập (`Table Ex-11/12`) |
| 7 | `[PROMOTED]` | `COL-16` | CMYK .1/0/.1/0 xác nhận từ nội dung PDF; dùng thêm làm **nền panel đồ thị** (`CMP-41`) |
| 8 | `[REFINED]` | `COL-02` | Dùng thêm: tiêu đề + thanh Quick Check/Answers, ✔, số đáp án, ◀ Figure Ex-4 |
| 9 | `[REFINED]` | `COL-03` | Dùng thêm: tiêu đề Exercise Set + thanh, nhãn dải bài ("1–10"), "Writing", khung/thanh nhãn Focus, tam giác ▲◀ ở hình bài tập, nhãn icon |
| 10 | `[REFINED]` | `COL-01` | Dùng thêm: "Solution (a) and (b)." (nhiều nhãn trong một ví dụ) |
| 11 | `[REFINED]` | `COL-06` | Trắng (gray 1): chữ "FOCUS ON CONCEPTS" trên thanh nhãn |

| STT | Thẻ | ID | Thông số nét |
|---|---|---|---|
| 1 | `[NEW]` | `STR-20` | **Thanh tiêu đề khối bài tập:** 1,99 bp, dài trọn khối chữ (47,1→549,3 verso; 63,3→565,4 recto), nằm ở **baseline tiêu đề + 7,0** (Quick Check b=494 → y=501,1; Answers b=660 → 666,9; Exercise Set b=69,0 → 76,0). Màu: `COL-02` (Quick Check, Answers), `COL-03` (Exercise Set). Là cùng kiểu 1,99 bp với `STR-16` nhưng dài trọn khối |
| 2 | `[NEW]` | `STR-21` | **Viền Focus on Concepts:** 0,5 bp `COL-03`, không nền; x 63,5→302,1 (rộng 238,6); cạnh trên y=300,2 (chỉ ở đầu khối); **hai cạnh bên chạy liền qua điểm ngắt cột** (y 300,5→596,4 ở cột 1; y 60,5→195,0 ở cột 2); cạnh dưới (y=194,8; x 326,3→565,4) chỉ ở cuối khối. Khối **hở** ở chỗ ngắt, nối tiếp sang cột kế |
| 3 | `[NEW]` | `STR-22` | **Thanh nhãn Focus:** nét dày 12,95 bp `COL-03`, x 63,3→162,9 (rộng 99,6), tâm y=302,5 (dải 296,0→309,0); chữ `TYP-FOCUSLBL` baseline 305,0 (đáy thanh = baseline + 4,0) |
| 4 | `[NEW]` | `STR-23` | **Panel đồ thị:** nền `COL-16`; lưới 0,5 bp `COL-18` (hình bài tập: bước **6,78 bp**; hình 1.1.18: bước **14,84 bp** với viền `COL-17` 0,5 bp); trục đen 0,5 bp. Chi tiết bố trí: `CMP-41` |
| 5 | `[NEW]` | `STR-24` | **Icon công nghệ:** ô vuông **8,8 × 9,0 bp**, viền gray 0 0,5 bp, nền `COL-20` (Graphing Utility, có đường cong vẽ trong) hoặc `COL-21` (CAS, chữ "C" Helvetica-Bold 6 pt) |
| 6 | `[NEW]` | `STR-25` | **Ô trống điền vào:** gạch chân 0,5 bp gray 0, dài **35,9 bp** (cố định), đặt sát baseline (y = baseline − 0,25). Dùng trong Quick Check (13 mẫu) |
| 7 | `[REFINED]` | `STR-17` | Tam giác nhãn 5,8×5,8: thêm hướng ◀ (hình ở bên trái) và màu theo khối (`COL-02` trong Quick Check, `COL-03` trong Exercise/văn bản). Vị trí ◀ cuối ví dụ: **cách chữ cuối 6,0 bp** (3 mẫu: 449,4→455,4; 381,8→387,8; 553,5→559,5; mẫu Example 8 là 7,7) |
| 8 | `[REFINED]` | `STR-14` | Lưới bảng: bảng bài tập `Table Ex-11/12` dùng cùng 0,5 bp `COL-02`; hàng tiêu đề + cột đầu tô `COL-14` |

### B.2 — M3 Typography

| STT | Thẻ | ID | Thông số |
|---|---|---|---|
| 1 | `[NEW]` | `TYP-QCHEAD` | Tiêu đề Quick Check: dấu ✔ ZapfDingbats **19 pt** `COL-02` (x=lề khối, rộng 16), + chữ HOA Formata-Medium **10 pt** `COL-02` (x = lề + 16,0), + chú dẫn "(See page 79 for answers.)" Formata-Regular 8 / Formata-Italic 8 `COL-02`, cách tiêu đề 15,0 bp, cùng baseline |
| 2 | `[NEW]` | `TYP-EXSETHEAD` | "EXERCISE SET 1.1": Formata-Medium 10 `COL-03`, HOA, baseline = đỉnh chữ trang + 2,0 (b=69,0 so với b=67,0 của heading tiểu mục) ; legend icon: icon cách tiêu đề 20,3, nhãn Formata-Regular 8 `COL-03` cách icon 3,9; icon thứ hai cách nhãn trước 14,4 |
| 3 | `[NEW]` | `TYP-EXRANGE` | Nhãn dải bài: Formata-Medium **9 pt** `COL-03` ("1–10", "11–12", "17–20 True–False", "21–26", "27–30"), cách nội dung 5,0 bp; kết nhóm bằng ■ `TYP-ENDMARK` cách chữ cuối 8,0 |
| 4 | `[NEW]` | `TYP-EXBODY` | Thân bài tập: Times-Roman **9,5 pt / pitch 11,45 bp (≈11,5 pt)**, canh đều hai bên; giữa hai bài: **+2,0 bp** (554,36 → 567,81 = 13,45) |
| 5 | `[NEW]` | `TYP-EXNUM` | Số bài: Times-Bold 9,5, **canh phải tại lề cột + 11,8** (VD "1." x68→75 trong cột x63,3); số hai chữ số bắt đầu sát lề cột ("10." x47→59, "13." x310→322); chữ bài bắt đầu tại **lề cột + 16,7** |
| 6 | `[NEW]` | `TYP-EXPART` | Phần con (a)(b)(c)(d): Times-Roman 9,5, x = lề cột + 16,7; lưới 2 cột (cột 2 tại lề cột + 129,7, ví dụ "(b)" x193 và x346); pitch dòng 15,0 bp (có chỉ số dưới); mục (i)(ii)(iii): x = lề cột + 21,7 đến + 22,0 |
| 7 | `[NEW]` | `TYP-WRITING` | "Writing": Formata-Medium 9 `COL-03`, nằm ngay sau số bài (+5,0) trên cùng dòng |
| 8 | `[NEW]` | `TYP-FOCUSLBL` | "FOCUS ON CONCEPTS": Formata-Bold 7,5 trắng `COL-06`, HOA, **có giãn chữ** (90 bp cho 17 ký tự), x=lề thanh + 4,7 |
| 9 | `[NEW]` | `TYP-ANS` | Đáp án Quick Check: số "n." Times-Bold 9,5 `COL-02`, nội dung Times-Roman 9,5 (MTMI cho biến), **một dòng, canh trái, không giãn đều**; các mục cách nhau **11,8–12,0 bp** (khoảng trắng cố định). *Đính chính ở Phần 7: bản đầu ghi sai là canh đều trọn khối* |
| 10 | `[NEW]` | `TYP-ENDMARK` | ■ ZapfDingbats 8 pt `COL-19`, kết đoạn mô tả nhóm bài |
| 11 | `[REFINED]` | `TYP-FIGCAP` | Số hiệu hình/bảng của bài tập: "Figure Ex-n", "Table Ex-n" Times-Bold 8, n = số bài; tam giác theo `STR-17` |
| 12 | `[REFINED]` | `TYP-SOL` | "Solution (a) and (b)." : chữ "Solution" Times-BoldItalic 11 `COL-01`, ngoặc Times-Bold 11 thẳng, chữ cái phần Times-BoldItalic. Ví dụ nhiều phần có nhiều nhãn Solution; **pitch giữa các nhãn = 33,3 bp** khi mỗi nhãn kèm 1 công thức; công thức hiển thị **cách nhãn +17,7 bp** |
| 13 | `[REFINED]` | `TYP-EXLBL` | Lưới phần con của đề ví dụ: bốn cột, bước **72,0 bp** (x 211,5 / 283,2 / 355,4 / ≈427), pitch dòng 16,2 bp; "Example 8" cách nội dung 10,0 |
| 14 | `[REFINED]` | `TYP-MATH` | Chỉ số dưới giới hạn trong bài tập: MTMI/MTSYN **6,6 pt**; dấu ± và ∓ phía trên giới hạn MTSYN **4,8 pt**; "lim" Times-Roman 9,5. Thêm phông: MathematicalPi-One (phép ≈), MathematicalPiOneOblique, NewCenturySchlbk-Italic 7 ("v" trên trục hình), Helvetica-Bold 6 ("C" trong icon) |
| 15 | `[REFINED]` | `TYP-FIGLBL` | Nhãn trục xoay "Mass", "Length", "Speed": TradeGothic 8 |

### B.3 — M1 Hình học & vị trí

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` | **Hai cột bài tập:** cột 1 = lề trái khối → +239,1/239,4; cột 2 bắt đầu tại **lề + 263,0** (recto: 326,3→565,4; verso: 310,1→549,3); khe **23,9 bp**. Chiếm trọn khối chữ 504 (không còn vùng trái 144 như thân bài) |
| 2 | `[NEW]` | **Thứ tự khối cuối mục:** (1) văn bản/ví dụ → (2) Quick Check Exercises (tiêu đề cách dòng cuối ví dụ **26,0**: b=468 → 494) → (3) Exercise Set bắt đầu trên trang kế (đầu trang, b=69,0) → (4) Quick Check Answers **đặt sau nội dung Exercise Set** (không neo đáy; đính chính ở Phần 7) (tiêu đề b=660, thanh y=666,9, dòng đáp án b=686) |
| 3 | `[NEW]` | Dòng đầu danh sách sau thanh tiêu đề: **thanh + 18,9–19,1** (501,1 → 520,0; 666,9 → 686,0); riêng Exercise Set đoạn mô tả đầu cách thanh 18,2 (76,0 → 94,2) |
| 4 | `[NEW]` | Bài đầu tiên sau đoạn mô tả nhóm: cách **+15,0 bp** (117,1 → 132,1) |
| 5 | `[NEW]` | **Icon** treo ngoài cột: cạnh phải icon = lề cột − 3,9 (verso: x34,4→43,2 cạnh cột 47,1) hoặc − 4,3 (cột 2 recto: x313,2→322,0 cạnh cột 326,3); icon cao 9,0, đáy = baseline nhãn dải + 1,2 |
| 6 | `[NEW]` | **Panel hình bài tập:** rộng 108,9–140,6 bp, cao 47,4–77,3; cạnh trái = lề cột + 19,4…25,7 (không canh giữa); caption `◀ Figure Ex-n` nằm **bên phải đáy panel**, cách mép phải panel ≈ 14 bp |
| 7 | `[NEW]` | **Hình 1.1.17** (4 tiểu hình, chiều rộng cột chính): ▲ ở **mép trái hình** (x133,6), chữ caption +7,4. **Hình 1.1.18**: panel lưới 133,9×116,0 tại x45,2→179,1 (vùng trái, lệch 1,9 ra ngoài lề 47,1), caption ▲ tại x47,1 dưới panel |
| 8 | `[NEW]` | **Hộp Focus bên trong:** số bài ở lề hộp + 6,7 (x70→82), chữ bài ở hộp + 23,5 (x87): tức đệm trái **7,0** và cùng nhịp chữ như cột thường (cột + 16,7 + 7,0). Hình trong hộp canh giữa theo hộp |
| 9 | `[PROMOTED]` | `WL-04`: dòng cuối cột bài tập trang 78: b=692,0; đáy khối đáp án b=686 → đáy `\textheight` vẫn ≈ 694,0 (không đổi) |

### B.4 — `[CONFLICT]`

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[CONFLICT]` | **Cỡ chữ/độ giãn dòng:** thân bài = Times 10/12 (`TYP-BODY`), phần bài tập = **9,5/11,5** (pitch 11,45). *Nguyên nhân:* thiết kế có chủ đích — phần bài tập là khối phụ chạy hai cột, thu nhỏ ≈ 95%. *Quy tắc:* môi trường `exercises`/`quickcheck`/`focus` đặt `\fontsize{9.5}{11.5}` riêng; không áp lên thân bài |
| 2 | `[CONFLICT]` | **Khe cột:** `GEO-` khe cột giữa vùng bên lề và cột chính = 11,5; bài tập hai cột có khe **23,9**. *Nguyên nhân:* hai bố cục khác nhau: thân bài (vùng trái 144 + cột chính 359) so với bài tập (2 × 240). *Quy tắc:* `\columnsep=11.5bp` chỉ cho thân bài; môi trường `multicols` bài tập dùng `\columnsep=23.9bp`; vùng trái không tồn tại ở trang bài tập |
| 3 | `[CONFLICT]` | **Thanh 1,99 bp:** Phần 3 thanh tiêu đề mục (CMP-05) = 1,0 bp **tràn lề**, đỏ; Phần 5 thanh khối bài tập = 1,99 bp **trong khối chữ**, xanh dương/xanh ngọc. *Nguyên nhân:* hai cấp khác nhau: tiêu đề mục chính (trang trí chương) vs khối phụ cuối mục. *Quy tắc:* hai macro: `\sectionrule` (1,0 bp, bleed) và `\blockrule` (1,99 bp, trọn khối chữ) |
| 4 | `[CONFLICT]` | **Màu nhấn theo khối:** Phần 3–4 nhãn/tiêu đề dùng đỏ (ví dụ, mục) hoặc xanh dương (tiểu mục, định nghĩa). Phần 5: Quick Check = `COL-02` xanh dương, Exercise Set + Focus = `COL-03` xanh ngọc, tam giác nhãn hình đổi theo khối chứa. *Nguyên nhân:* thiết kế có chủ đích, màu nhấn gắn với **thành phần sư phạm**. *Quy tắc:* `\blockaccent` (Example=`COL-01`, QuickCheck=`COL-02`, Exercises/Focus=`COL-03`, Definition=`COL-02`); tam giác và rule lấy `\blockaccent` hiện hành |
| 5 | `[CONFLICT]` | **Tiền tố hình:** Phần 4 hình `1.1.n` (bộ đếm chương.mục.n); Phần 5 hình `Ex-n`, bảng `Ex-n` theo số bài, và vẫn có `1.1.17`, `1.1.18` ở thân bài trong cùng 4 trang. *Quy tắc:* hai bộ đếm: `figure` (c.s.n) và `exfigure` (= số bài hiện tại); `\caption` chọn nhãn theo môi trường |

### B.5 — M6/M7/M8/M10 Thành phần mới

| STT | Thẻ | ID | Mô tả |
|---|---|---|---|
| 1 | `[NEW]` | `CMP-34` | **Quick Check Exercises.** Tiêu đề `TYP-QCHEAD` + thanh `STR-20` (`COL-02`); danh sách đánh số (`TYP-EXNUM`) hai cột chảy tuần tự, bài có thể **bị cắt giữa hai cột**; chỗ điền = `STR-25`. Khoảng trên: 26,0 bp (baseline→baseline) từ dòng cuối ví dụ. *Gợi ý:* `multicols` (không `\raggedcolumns`), `enumitem` với `labelwidth=11.8bp, leftmargin=16.7bp, labelsep=4.9bp`, `\rule` 35,9bp cho blank |
| 2 | `[NEW]` | `CMP-35` | **Quick Check Answers.** Tiêu đề ✔ + chữ + thanh (`COL-02`) đặt **sau nội dung Exercise Set** (khoảng cách biến thiên, xem Phần 7); một dòng đáp án canh trái, các mục cách nhau 11,8–12,0 bp; số đáp án `COL-02` đậm. *Đính chính ở Phần 7:* bản đầu ghi sai "neo đáy trang" và "canh đều". *Gợi ý:* `\hspace{12bp}` giữa các mục |
| 3 | `[NEW]` | `CMP-36` | **Exercise Set heading.** Đầu trang (b=69,0), thanh `STR-20` (`COL-03`), chú giải hai icon (`CMP-40`) cùng dòng tiêu đề. Có tên mục "1.1" |
| 4 | `[NEW]` | `CMP-37` | **Đoạn mô tả nhóm bài:** `TYP-EXRANGE` + văn bản + ■ (`TYP-ENDMARK`); chiếm đủ một cột, không thụt; cách bài đầu 15,0 bp. Nhãn dải đặt tại lề cột. *Gợi ý:* `\exgroup{1--10}{text}` |
| 5 | `[NEW]` | `CMP-38` | **Bài tập.** Số treo, chữ chính, phần con theo lưới 2 cột, hình/bảng kèm theo (panel `CMP-41`). Khoảng giữa bài 13,45 (+2,0). Bài có công thức tách dòng (bài 21–26): mục (i)(ii)(iii) tại +21,7 |
| 6 | `[NEW]` | `CMP-39` | **Focus on Concepts.** Thanh nhãn `STR-22` (chữ trắng `TYP-FOCUSLBL`) chồng lên cạnh trên khung `STR-21`; đệm trái 7,0; các bài số tiếp theo (31, 32); hình trong khối (Figure Ex-31, Ex-32) canh giữa hộp, caption ▲; **ngắt cột/trang**: hai cạnh bên liền, cạnh trên/dưới chỉ ở đầu/cuối. *Gợi ý:* `tcolorbox` `breakable, enhanced, boxrule=0.5bp, colframe=COL-03, colback=white, left=7bp, top=…` + `\overlay` thanh nhãn; `bottom hidden/top hidden` cho phần giữa |
| 7 | `[NEW]` | `CMP-40` | **Icon công nghệ:** (a) `Graphing Utility` (COL-20 + đường cong), (b) `CAS` (COL-21 + chữ C). Xuất hiện: legend ở tiêu đề Exercise Set; marker treo trước nhãn dải 11–12 (graph), 13–16 (CAS), bài 33 (graph, tại khe cột 2). *Gợi ý:* TikZ `\node[minimum size=8.8bp×9bp]`, đặt bằng `\llap`/`\marginpar` |
| 8 | `[NEW]` | `CMP-41` | **Panel đồ thị trên lưới:** nền `COL-16`, lưới `COL-18` 0,5 bp bước 6,78 (hình bài tập) hoặc 14,84 (hình 1.1.18 viền `COL-17`), đường cong đen 0,5–0,8 bp, điểm hở/đặc, nhãn trục `TYP-FIGLBL`; caption ◀ bên phải đáy (`Figure Ex-n`). *Gợi ý:* TikZ `\draw[step=6.78bp, COL-18, line width=0.5bp] grid` trên `\fill[COL-16]` |
| 9 | `[REFINED]` | `CMP-27` | **Example nhiều phần:** (1) đề bài có lưới phần con 4 cột (bước 72,0) cho các giới hạn; (2) nhiều nhãn "Solution (x) and (y)." trong một Example; (3) ◀ kết ví dụ cách chữ cuối **6,0 bp** — `[PROMOTED]` `HYPOTHESIS ≈6 → EXACT 6,0` (3/4 mẫu; mẫu Example 8 = 7,7: do chữ cuối là chữ nghiêng có kern phải, `[HYPOTHESIS]`) |
| 10 | `[REFINED]` | `CMP-29` | Bảng bài tập (`Table Ex-11`, `Ex-12`): 2 hàng × 18,25 bp (cao 36,5), cột đầu 26,8 bp, các cột giá trị đều (29,4 hoặc 33,95), tô `COL-14` cho hàng/cột tiêu đề, caption `▲ Table Ex-n` ở dưới-trái bảng; x bảng 51,4→281,9 (230,5) và 65,0→268,4 (203,4) |
| 11 | `[REFINED]` | `CMP-24` | Header trang chính văn xác nhận ở trang 76–79 (verso: folio + "Chapter 1 / Limits and Continuity"; recto: "1.1 Limits (An Intuitive Approach)" + folio, baseline 43,0). Không có footer; trang bài tập **không** đổi header |

### B.6 — Vi chi tiết

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` | Giới hạn lồng trong bài tập: `lim` + chỉ số dưới 6,6 pt; dấu ± nhỏ 4,8 pt phía trên chỉ số cho giới hạn một phía |
| 2 | `[NEW]` | Từ khoá điền chỗ trống: các cụm chữ nghiêng dài ("provided the values of") không đổi font, chỉ chèn blank 35,9 |
| 3 | `[NEW]` | Hình bài tập đặt **cạnh** bài tương ứng khi còn chỗ (cột kia), không bắt buộc ngay dưới bài; 2 hình chồng lên cột phải của trang 77 |
| 4 | `[NEW]` | Công thức inline lớn (căn thức, phân số) trong bài 13–16: kéo giãn pitch dòng lên ≈ 20–23 bp |
| 5 | `[NEW]` | Mảng "Table Ex-n" có ký hiệu "⋮" (MathematicalPi) trong một ô: không có |
| 6 | `[NEW]` | Slug trang in: "August 31, 2011 19:37 C01 Sheet number n Page number m cyan magenta yellow black" và dấu cắt — bỏ qua khi dựng lại |

---

## C. Đồng bộ SCL v5

### C1. Bảng Cập nhật Registry (chỉ dòng mới/sửa so với SCL v4)

| STT | Thao tác | ID | Thông số cốt lõi cập nhật | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| 1 | NEW | COL-17 | K40 (lưới/viền hình 1.1.18) | [EXACT] | P5 |
| 2 | NEW | COL-18 | K50 (lưới hình bài tập) | [EXACT] | P5 |
| 3 | NEW | COL-19 | .5/0/.15/0 (■ kết nhóm) | [EXACT] | P5 |
| 4 | NEW | COL-20 | 0/.1/.3/0 (icon Graphing) | [EXACT] | P5 |
| 5 | NEW | COL-21 | .2/0/.1/0 (icon CAS) | [EXACT] | P5 |
| 6 | PROMOTED | COL-14 | CMYK .2/.08/0/0 (thay .2/.1/0/0) | [EXACT] | P5 |
| 7 | PROMOTED | COL-16 | .1/0/.1/0 xác nhận; thêm nền panel đồ thị | [EXACT] | P5 |
| 8 | REFINED | COL-02/03/01/06 | Phạm vi dùng thêm theo khối (B.1) | [EXACT] | P5 |
| 9 | NEW | STR-20 | Thanh khối 1,99 bp, trọn khối chữ, baseline+7,0; COL-02/COL-03 | [EXACT] | P5 |
| 10 | NEW | STR-21 | Viền Focus 0,5 COL-03, hở ở chỗ ngắt | [EXACT] | P5 |
| 11 | NEW | STR-22 | Thanh nhãn 12,95 COL-03, x63,3→162,9 | [EXACT] | P5 |
| 12 | NEW | STR-23 | Panel đồ thị: lưới 0,5, bước 6,78/14,84 | [EXACT] | P5 |
| 13 | NEW | STR-24 | Icon 8,8×9,0 viền 0,5 | [EXACT] | P5 |
| 14 | NEW | STR-25 | Blank 35,9 bp 0,5 bp | [EXACT] | P5 |
| 15 | REFINED | STR-17 | Hướng ◀, màu theo khối, gap 6,0 | [EXACT] | P5 |
| 16 | REFINED | STR-14 | Bảng bài tập dùng chung lưới 0,5 COL-02 | [EXACT] | P5 |
| 17 | NEW | TYP-QCHEAD | ✔ Zapf 19 + Formata-Medium 10 + chú dẫn Formata 8 | [EXACT] | P5 |
| 18 | NEW | TYP-EXSETHEAD | Formata-Medium 10 COL-03, b=69,0 | [EXACT] | P5 |
| 19 | NEW | TYP-EXRANGE | Formata-Medium 9 COL-03, gap 5,0 | [EXACT] | P5 |
| 20 | NEW | TYP-EXBODY | Times 9,5/11,45; giữa bài +2,0 | [EXACT] | P5 |
| 21 | NEW | TYP-EXNUM | Bold 9,5 canh phải tại +11,8; chữ tại +16,7 | [EXACT] | P5 |
| 22 | NEW | TYP-EXPART | (a)(b) +16,7; cột 2 +129,7; pitch 15,0; (i) +21,7 | [EXACT] | P5 |
| 23 | NEW | TYP-WRITING | Formata-Medium 9 COL-03 | [EXACT] | P5 |
| 24 | NEW | TYP-FOCUSLBL | Formata-Bold 7,5 trắng, giãn chữ | [EXACT]/[ESTIMATED] | P5 |
| 25 | NEW | TYP-ANS | Đáp án một dòng canh trái, gap 11,8–12,0, số COL-02 (đã đính chính ở P7) | [EXACT] | P5 |
| 26 | NEW | TYP-ENDMARK | ■ Zapf 8 COL-19 | [EXACT] | P5 |
| 27 | REFINED | TYP-FIGCAP | Figure/Table Ex-n theo số bài | [EXACT] | P5 |
| 28 | REFINED | TYP-SOL | Nhãn "Solution (x) and (y)."; pitch 33,3; công thức +17,7 | [EXACT] | P5 |
| 29 | REFINED | TYP-EXLBL | Lưới phần con 4 cột bước 72,0, pitch 16,2 | [EXACT] | P5 |
| 30 | REFINED | TYP-MATH | Sub 6,6; ± 4,8; thêm 4 phông | [EXACT] | P5 |
| 31 | REFINED | TYP-FIGLBL | Nhãn xoay TradeGothic 8 | [EXACT] | P5 |
| 32 | NEW | CMP-34 | Quick Check Exercises | [EXACT] | P5 |
| 33 | NEW | CMP-35 | Quick Check Answers (đặt sau Exercise Set; đã đính chính ở P7) | [EXACT]/[ESTIMATED] | P5 |
| 34 | NEW | CMP-36 | Exercise Set heading + legend icon | [EXACT] | P5 |
| 35 | NEW | CMP-37 | Đoạn mô tả nhóm bài | [EXACT] | P5 |
| 36 | NEW | CMP-38 | Bài tập (số treo, lưới phần con) | [EXACT] | P5 |
| 37 | NEW | CMP-39 | Focus on Concepts (khung hở, thanh nhãn) | [EXACT] | P5 |
| 38 | NEW | CMP-40 | Icon công nghệ (Graphing, CAS) | [EXACT] | P5 |
| 39 | NEW | CMP-41 | Panel đồ thị trên lưới | [EXACT] | P5 |
| 40 | REFINED | CMP-27 | Nhiều Solution; ◀ gap 6,0 | [EXACT] | P5 |
| 41 | REFINED | CMP-29 | Bảng bài tập 2×18,25 | [EXACT] | P5 |
| 42 | REFINED | CMP-24 | Header xác nhận 76–79 | [EXACT] | P5 |
| 43 | NEW | GEO-06 | Hai cột bài tập: cột 239,1–239,4, khe 23,9; cột 2 tại +263,0 | [EXACT] | P5 |
| 44 | NEW | GR-19 | Thứ tự khối cuối mục: ví dụ → Quick Check → (trang mới) Exercise Set → Answers theo dòng chảy (đã đính chính ở P7) | [EXACT]/[ESTIMATED] | P5 |
| 45 | NEW | GR-20 | Màu nhấn gắn thành phần sư phạm (`\blockaccent`) | [EXACT] | P5 |
| 46 | NEW | GR-21 | Tam giác nhãn hình chỉ vào hình (▲◀▶) | [EXACT] | P5 |
| 47 | CONFLICT | TYP-BODY vs TYP-EXBODY | 10/12 vs 9,5/11,5 (có chủ đích) | [EXACT] | P1+P5 |
| 48 | CONFLICT | GEO (khe cột) | 11,5 (thân) vs 23,9 (bài tập) | [EXACT] | P1+P5 |
| 49 | CONFLICT | STR-05/CMP-05 vs STR-20 | 1,0 bleed đỏ vs 1,99 trọn khối xanh | [EXACT] | P3+P5 |
| 50 | CONFLICT | COL-01..03 | Màu nhấn theo khối | [EXACT] | P3–P5 |
| 51 | CONFLICT | Bộ đếm hình | `1.1.n` vs `Ex-n` | [EXACT] | P4+P5 |
| 52 | PROMOTED | COL-04/05 | Một đen duy nhất cho thân/số | [HYPOTHESIS] | P5 |

### C2. Watchlist cập nhật cho Phần 6
Đã bỏ các mục RESOLVED: `WL-05`, `WL-13`, `WL-31`; `WL-19` còn nửa `STR-06` → `WL-19b`.

| STT | ID | Nội dung | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Heading chương/mục/tiểu mục 2 dòng | OPEN |
| 2 | WL-06 | Heading cấp dưới tiểu mục | OPEN |
| 3 | WL-08 | Phông Formata thay thế (thêm mẫu độ rộng ở A mục 4) | OPEN |
| 4 | WL-10 | Reset bộ đếm ở ranh giới mục/chương (ví dụ, hình, bảng, bài, công thức) | OPEN |
| 5 | WL-11 | Hộp định lý, cảnh báo, Historical Note | OPEN |
| 6 | WL-12 | Dấu kết chứng minh; ký hiệu đặc thù | OPEN |
| 7 | WL-14 | Lệch 6 bp dòng đầu sau tiêu đề mở mục | OPEN |
| 8 | WL-15 | Kẻ STR-05 verso tràn 15,0 | OPEN |
| 9 | WL-16 | Độ rộng dòng TOC | OPEN |
| 10 | WL-17 | Keo dọc TOC | OPEN |
| 11 | WL-18 | Phụ lục sang trang mới | OPEN |
| 12 | WL-19b | Icon `STR-06` tiền phần | OPEN |
| 13 | WL-22 | Mở chương trên trang chẵn | OPEN |
| 14 | WL-23 | Neo khối đỏ chương x=266,5 | OPEN |
| 15 | WL-24 | Nhãn hộp THEOREM/WARNING/NOTE | OPEN |
| 16 | WL-25 | Heading tiểu mục 2 dòng; khoảng trên khi đứng sau hộp/hình | OPEN |
| 17 | WL-26 | Hộp định nghĩa ngắt trang | OPEN |
| 18 | WL-27b | Neo hộp bên lề | OPEN |
| 19 | WL-28 | Hộp tóm tắt chương | OPEN |
| 20 | WL-29 | Bullet 2 cột (cột 2 tại x=360,4) | OPEN |
| 21 | WL-30 | Bleed phải STR-01 | OPEN |
| 22 | WL-32 | Dựng lại hình vector TikZ | OPEN |
| 23 | WL-33 | Kiểm chứng `\abovedisplayskip` (chỉ có +17,7 mới) | OPEN |
| 24 | WL-34 | Ví dụ kết thúc bằng công thức: vị trí ◀ | OPEN |
| 25 | WL-35 | Phông toán thay thế (thêm MathematicalPi-One/Oblique, NewCenturySchlbk-Italic) | OPEN |
| 26 | WL-36 | Hộp bên lề xếp chồng | OPEN |
| 27 | WL-37 | Exercise Set có bắt buộc sang trang mới không (ở đây trang 76 đã đầy nên không phân biệt được) | OPEN (mới) |
| 28 | WL-38 | Quy tắc cắt bài giữa hai cột và độ rộng thấp nhất phần dư; Quick Check Answers khi trang cuối đầy | OPEN (mới) |
| 29 | WL-39 | Nhóm bài khác: "Technology Exercises", "Writing", "Discussion", đoạn mô tả có icon ở lề trái trang chẵn/lẻ (x treo −3,9/−4,3) | OPEN (mới) |
| 30 | WL-40 | Chi tiết trong hình: đường cong, điểm hở/đặc, mũi tên của panel đồ thị (độ dày, bán kính) chưa đo | OPEN (mới) |
| 31 | WL-41 | Khoảng giữa bài khi có hình chiếm cột (b=159→264 trang 77) và cân bằng hình/bài giữa hai cột | OPEN (mới) |

---

## D. Giới hạn của Phần 5
- Chỉ 4 trang đại diện; chưa gặp: Technology Exercises riêng, Discussion, Review, Supplementary exercises, đáp án cuối sách.
- Chi tiết bên trong hình (độ dày đường cong, kích thước chấm, đầu mũi tên) chưa đo; `CMP-41` chỉ chốt nền, lưới, trục, caption.
- `[HYPOTHESIS]`: nguyên nhân khoảng 7,7 (thay vì 6,0) trước ◀ ở Example 8; chọn một đen duy nhất (`COL-04`).

---

<a id="phan-6"></a>

# ══════ PHẦN 6 — BIOGRAPHY BOX ══════

# DELTA AUDIT + SCL v6 — PHẦN 6/N
**Nguồn:** Calculus Early Transcendentals 10e — "Bibliography Box" (thực chất là **hộp tiểu sử**, *biography box*, về Karl Weierstrass). 1 trang: trang sách **102** (chẵn/verso), sheet 36 (= 102 − 66, khớp quy luật Phần 4–5), thuộc mục 1.4 (Ví dụ 1 chứng minh ε–δ).
**Chế độ:** Incremental Delta Auditor (chỉ delta so với Phần 1–5; xem `master_spec_scl_phan1..5.md`).
**Quy ước:** `[EXACT]` · `[ESTIMATED]` · `[HYPOTHESIS]`; thẻ `[NEW]` `[REFINED]` `[PROMOTED]` `[CONFLICT]`. Đơn vị bp; tọa độ từ góc trên-trái khổ cắt (612×738 bp); baseline = 846 − matrix_f − 54. "STT" = số thứ tự dòng trong mỗi bảng.
**Phương pháp:** pdfplumber (chars, lines, rects, curves, images), pdftoppm 110/220 dpi, đọc CMYK từ nội dung PDF, lấy mẫu HEX từ ảnh render 220 dpi.
**Ghi chú phạm vi:** trang chứa 3 vùng: (1) cuối Ví dụ 1 + chứng minh, (2) hộp nhận xét có thanh dọc xanh, (3) hộp tiểu sử vàng ở đáy trang. Vùng (1) chỉ dùng thành phần đã đăng ký; chỉ ghi phần tinh chỉnh.

---

## A. Giải mã Watchlist từ lượt trước (SCL v5, 31 mục)

| STT | ID | Kết quả | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Không gặp tiêu đề 2 dòng | `[OPEN]` |
| 2 | WL-06 | Không gặp heading cấp dưới tiểu mục | `[OPEN]` |
| 3 | WL-08 | Thêm mẫu: "Formata-Regular 8" dùng cho thân hộp nhận xét (nhiều dòng liền); chưa có mẫu độ rộng HOA mới. Phông thay thế chưa chốt | `[OPEN]` |
| 4 | WL-10 | **Bộ đếm Example và công thức reset theo mục:** Ví dụ ở mục 1.4 là "Example **1**" (mục 1.1 đã đến Example 8); công thức ở mục 1.4 mang số (2), (3), (4) (mục 1.1 đã đến ≥ (15)). Hình/bảng/bài tập/định nghĩa chưa quan sát ở ranh giới | `[RESOLVED]` (cho Example và công thức); phần còn lại → WL-10b |
| 5 | WL-11 | Đã gặp **hộp tiểu sử** (Historical-note kiểu `CMP-42`) và **hộp nhận xét thanh dọc** (`CMP-43`). Định lý, cảnh báo: chưa | `[OPEN]` (thu hẹp) |
| 6 | WL-12 | Dấu kết ví dụ ◀ gặp thêm 1 mẫu, **cách chữ cuối 6,0 bp**. Dấu kết chứng minh riêng: chưa (chứng minh ε–δ trong ví dụ kết bằng ◀ của ví dụ) | `[OPEN]` (thu hẹp) |
| 7 | WL-14 | Không gặp | `[OPEN]` |
| 8 | WL-15 | Không gặp | `[OPEN]` |
| 9 | WL-16 | Không gặp | `[OPEN]` |
| 10 | WL-17 | Không gặp | `[OPEN]` |
| 11 | WL-18 | Không gặp | `[OPEN]` |
| 12 | WL-19b | Không gặp icon `STR-06` | `[OPEN]` |
| 13 | WL-22 | Không gặp mở chương trên trang chẵn | `[OPEN]` |
| 14 | WL-23 | Không gặp | `[OPEN]` |
| 15 | WL-24 | Nhãn hộp: hộp tiểu sử **không có nhãn riêng** (tên nhân vật in đậm xanh là chữ mở đầu). THEOREM/WARNING/NOTE vẫn chưa | `[OPEN]` (thu hẹp) |
| 16 | WL-25 | Không gặp | `[OPEN]` |
| 17 | WL-26 | Không gặp hộp định nghĩa ngắt trang | `[OPEN]` |
| 18 | WL-27b | Neo hộp bên lề: không gặp hộp bên lề mới | `[OPEN]` |
| 19 | WL-28 | Không gặp | `[OPEN]` |
| 20 | WL-29 | Không gặp | `[OPEN]` |
| 21 | WL-30 | Không gặp | `[OPEN]` |
| 22 | WL-32 | Không gặp hình vector (chỉ có 1 ảnh raster xám) | `[OPEN]` |
| 23 | WL-33 | Đo khoảng cách công thức hiển thị trên 4 mẫu (B.2 mục 1–4): `[EXACT]` theo baseline; tham số TeX suy ra `[ESTIMATED]` | `[RESOLVED]` |
| 24 | WL-34 | Ví dụ kết thúc bằng công thức: không gặp (Example 1 kết bằng văn bản) | `[OPEN]` |
| 25 | WL-35 | Thêm quan sát: glyph ε của MTMI xuất hiện dưới dạng `(cid:4)` (phải tìm glyph thay thế `\epsilon` dạng "ϵ" hở lõm) | `[OPEN]` |
| 26 | WL-36 | Không gặp | `[OPEN]` |
| 27 | WL-37 | Không gặp | `[OPEN]` |
| 28 | WL-38 | Không gặp | `[OPEN]` |
| 29 | WL-39 | Không gặp | `[OPEN]` |
| 30 | WL-40 | Không gặp | `[OPEN]` |
| 31 | WL-41 | Không gặp | `[OPEN]` |

---

## B. Nhật ký Delta

### B.1 — M2 Màu & M4 Nét

| STT | Thẻ | ID | Phát hiện |
|---|---|---|---|
| 1 | `[NEW]` | `COL-22` | Cam CMYK .1/.5/1/0 ≈ **#E08417** (mẫu pixel khung ảnh): khung ảnh chân dung |
| 2 | `[PROMOTED]` | `COL-08` | Nền hộp tiểu sử CMYK 0/.02/.15/0, mẫu pixel **#FFF8D7** khớp đúng HEX Phần 1 → `COL-08` dùng cho **cả hộp tóm tắt chương lẫn hộp tiểu sử**; (Phần 4 từng tách `COL-15` cho Technology Mastery, giữ nguyên) |
| 3 | `[REFINED]` | `COL-02` | Dùng thêm: tên nhân vật in đậm, thanh dọc hộp nhận xét (mẫu **#127BCA** khớp) |
| 4 | `[REFINED]` | `COL-01` | Dùng thêm: kẻ mảnh, nhãn, ▶◀ của Example 1 (cùng quy luật Phần 4–5) |

| STT | Thẻ | ID | Thông số nét/hình |
|---|---|---|---|
| 1 | `[NEW]` | `STR-26` | **Thanh dọc hộp nhận xét:** 1,99 bp `COL-02`, x = 183,6 (tâm; = lề cột chính 190,6 − 7,0), y 375,2→482,8; đỉnh = baseline đầu − 6,4; đáy = baseline cuối + 0,1; khoảng trắng thanh–chữ **6,0** (cạnh phải thanh 184,6 → chữ 190,6) |
| 2 | `[NEW]` | `STR-27` | **Khung ảnh chân dung:** nét 1,0 bp `COL-22`, **nằm ngoài ảnh** (tâm nét trên mép ảnh ±0,5): ảnh 48,0×60,3 bp (x 36,2→84,1; y 515,8→576,1); khung ngoài 49,9×61,3 (x 35,2→85,1; y 515,3→576,6). Bên dưới ảnh có lớp nền cùng màu `COL-22` kích thước bằng ảnh (bị che, `[ESTIMATED]`; không cần dựng lại) |
| 3 | `[NEW]` | `STR-28` | **Nền hộp tiểu sử:** hình chữ nhật `COL-08` không viền, x 47,1→549,3 (rộng 502,2), y 505,4→693,8 (cao 188,4); là một nét lw=188,46 trong PDF (chi tiết xuất bản, vẽ lại bằng `\colorbox`/`tcolorbox`) |
| 4 | `[REFINED]` | `STR-17` | ◀ kết ví dụ: cách chữ cuối **6,0 bp** (x 389,9→395,9) và đáy tam giác = baseline (y 337,0→342,8); ▶ nhãn: đáy tam giác = baseline nhãn (107,4→113,2) |
| 5 | `[REFINED]` | `STR-19` | Kẻ mảnh nhãn ví dụ: dài 60,4 (190,6→251,0) tại y=101,0 = baseline nhãn − 12,2 |

### B.2 — M3 Typography & công thức hiển thị

| STT | Thẻ | ID | Thông số |
|---|---|---|---|
| 1 | `[PROMOTED]` | WL-33 / `CMP-28` | **Khoảng cách công thức hiển thị (baseline → baseline), `[EXACT]`:** dòng văn đầy → công thức 1 dòng: **19,3** (211,6 → 230,9); công thức 1 dòng → văn: **19,4** (230,9 → 250,3); dòng văn **ngắn** không chạm công thức → công thức: **7,0–7,4** (147,2 → 154,6; 262,3 → 269,3); công thức nhiều dòng (2 dòng): pitch **17,9** (269,3 → 287,2); công thức nhiều dòng → văn: **19,7** (287,2 → 306,9). Quy tắc: `CMP-28` cũ (8,0/26,0/21–24) vẫn đúng cho công thức **có phân số cao**; trường hợp công thức thấp (chữ + giá trị tuyệt đối) = 19,3/19,4 |
| 2 | `[NEW]` | `TYP-ANNOT` | **Chú thích dưới ngoặc nhọn (underbrace):** ngoặc MTEX 10 pt kéo dài (và MTEX 5 pt cho đoạn nối), nhãn dưới ngoặc MTMI **7 pt** nghiêng ("f(x)", "L", "a"), nhãn cách baseline công thức **+15,2** (154,6 → 169,8); dòng văn kế tiếp cách nhãn **+17,9** (169,8 → 187,7) |
| 3 | `[REFINED]` | `TYP-EQN` | Số công thức "(n)" Times-Roman 10, canh phải tại mép phải cột chính **549,3** (verso), x 537,6→549,3; với công thức nhiều dòng, số **canh giữa theo chiều dọc** hai dòng (b 278,4 = (269,3 + 287,2)/2 − 0,15); các dòng công thức nhiều dòng **canh trái cùng một cạnh** (x 293,8) nhóm căn giữa cột |
| 4 | `[REFINED]` | `TYP-EQN` | Công thức trong hộp nhận xét: MTMI/MTSYN **8,5 pt**, số "(4)" Times-Roman **8 pt** tại mép phải cột chính; pitch quanh công thức **15,6/15,7** (391,6 → 407,2 → 422,9) |
| 5 | `[NEW]` | `TYP-SIDEBAR` | Thân hộp nhận xét: Formata-Regular **8/10** (pitch 10,0), nhấn mạnh Formata-Italic 8 ("assume", "prove"), biến toán MTMI 8,5; canh đều hai bên, rộng trọn cột chính 190,6→549,3 |
| 6 | `[NEW]` | `TYP-BIO` | Thân hộp tiểu sử: Times-Roman **9 pt / pitch 10,95 bp (≈ 11 pt)**; chạy chữ hai cột canh đều; tên nhân vật Times-Bold 9 `COL-02` (VD "Karl Weierstrass"), ngày sinh–mất Times-Bold 9 đen "(1815–1897)", sau đó chữ thường nối liền cùng dòng |
| 7 | `[NEW]` | `TYP-BIOCRED` | Credit ảnh: "[*Image:* URL]" Times-Roman 6 + Times-Italic 6 cho URL, canh phải ở cuối cột 2 (baseline 685,6, cạnh phải 543,3) — là dòng cuối của cột 2 (cột 1: 16 dòng đủ; cột 2: 15 dòng chữ + dòng credit) |
| 8 | `[REFINED]` | `TYP-EXLBL` | "Example 1": x = lề cột + **11,9** (202,5), nội dung đề bài tại x 261,0; đề bài chạy liền cùng dòng nhãn, công thức giới hạn trong câu có chỉ số 7 pt (MTMI/MTSYN/Times 7) |
| 9 | `[REFINED]` | `TYP-RUNHEAD` | Header trang 102 (verso) xác nhận: folio x 47,1 (3 chữ số rộng 15,5), tên chương x **72,6** (cách folio 10,0), baseline 42,9 |
| 10 | `[REFINED]` | `TYP-MATH` | Glyph ε của MTMI xuất hiện là `(cid:4)` (mã nội bộ) ; ngoặc nhọn MTEX 10/5 pt dùng cho underbrace; ngoặc "|" của MTSYN cho giá trị tuyệt đối |

### B.3 — M1 Hình học & vị trí

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` | `GEO-07` **Hộp tiểu sử:** rộng **502,2** (trọn khối chữ 47,1→549,3 verso); cao 188,4 (505,4→693,8); **đáy hộp = đáy vùng chữ** (693,8 ≈ 694,0 của `WL-04`) — neo đáy trang `[HYPOTHESIS]` (→ WL-42). Đệm trái/phải **6,0** (chữ từ x 53,1 và 543,3); khe giữa hai cột **12,0**; mỗi cột **239,1** (= (502,2 − 12,0 − 12,0)/2) |
| 2 | `[NEW]` | **Dòng chữ đầu hộp:** baseline đầu = đỉnh hộp + **15,9** (505,4 → 521,3); baseline cuối cột 1 = 685,6 (16 dòng × 10,95); đáy hộp = baseline cuối + **8,2** |
| 3 | `[NEW]` | **Ảnh treo ra lề:** mép trái khung ảnh x 35,2 = lề khối 47,1 − **11,9** (cùng độ treo của ô vuông tiểu mục `STR-09`, Phần 3); đỉnh khung = đỉnh hộp + **9,9** (515,3 − 505,4); **chữ bao quanh ảnh** (shape): 6 dòng đầu cột 1 (b 521,3 → 576,0) bắt đầu tại x **89,0** (= mép phải khung 85,1 + 3,9) rồi từ dòng thứ 7 trở xuống trở về x 53,1 |
| 4 | `[NEW]` | **Hộp nhận xét thanh dọc:** chiếm cột chính (190,6→549,3), cách khối ví dụ: baseline cuối ví dụ 349,2 (chỉ số) → baseline đầu hộp 381,6 (**+32,4** từ baseline ví dụ 342,8 → 381,6 = **38,8**); sau hộp (482,7) → mép hộp tiểu sử (505,4): 22,7 |
| 5 | `[REFINED]` | `GEO-04` | Dòng đầu trang tiếp nối 67,0 (xác nhận mẫu thứ 3, "confirm the validity…"); dòng thứ hai 79,0; **kẻ mảnh Example đặt tại baseline dòng cuối + 22,0** (79,0 → 101,0), nhãn Example = kẻ + 12,2 → từ baseline văn bản đến baseline nhãn = **34,2** |
| 6 | `[REFINED]` | `GEO-05` | Hằng độ treo **11,9 bp** là hằng chung cho marker treo ra lề trang chính văn (ô vuông tiểu mục, khung ảnh); biểu tượng icon bài tập treo 3,9–4,3 (Phần 5) là hằng khác |

### B.4 — `[CONFLICT]`

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[CONFLICT]` | **Khe hai cột có 3 giá trị:** thân bài vùng trái/cột chính = 11,5; bài tập = 23,9 (Phần 5); hộp tiểu sử = **12,0**. *Nguyên nhân:* thiết kế độc lập theo thành phần; 12,0 ≠ 11,5 chỉ lệch 0,5 bp, có thể là một hằng (12 pt ≈ 11,95 bp) và khe 11,5 của Phần 1 đo thiếu chính xác `[HYPOTHESIS]`. *Quy tắc:* ba token `\colsepBody=11.5bp`, `\colsepEx=23.9bp`, `\colsepBio=12bp`; kiểm lại 11,5 khi có dữ liệu thêm (WL-43) |
| 2 | `[CONFLICT]` | **Thang cỡ chữ có bốn bậc:** thân 10/12, bài tập 9,5/11,5 (Phần 5), hộp tiểu sử **9/10,95**, hộp nhận xét **8/10** (và Formata, khác họ phông). *Nguyên nhân:* thiết kế có chủ đích (khối phụ càng "phụ" càng nhỏ). *Quy tắc:* `\fontsize` theo môi trường (`GR-22`) |
| 3 | `[CONFLICT]` | **Họ phông của khối phụ:** hộp nhận xét dùng **Formata** (sans) 8/10, hộp tiểu sử dùng **Times** 9/11, Technology Mastery (Phần 4) dùng Formata 7/10. *Nguyên nhân:* Formata = chú thích/hướng dẫn kỹ thuật ("lời bình"), Times = nội dung đọc liền (tiểu sử). *Quy tắc:* khối "lời bình/hướng dẫn" → Formata; khối "tường thuật" → Times |
| 4 | `[CONFLICT]` | **Hộp nền vàng có chiều rộng khác nhau:** hộp tóm tắt chương (Phần 3) là một phần hình học mở chương; hộp tiểu sử trải **trọn khối chữ**, tràn ra ngoài vùng chữ khi có ảnh treo. Cùng `COL-08`. *Nguyên nhân:* cùng token, khác thành phần. *Quy tắc:* `COL-08` = nền "câu chuyện" (tóm tắt/tiểu sử); `COL-15` = nền "công cụ" (Technology Mastery) |
| 5 | `[CONFLICT]` | **Khoảng giữa công thức:** Phần 4 ghi 26,0/21–24 cho công thức, Phần 6 đo 19,3/19,4/7,0–7,4. *Nguyên nhân:* cùng quy tắc, khác chiều cao công thức (phân số cao so với thấp) và khác dòng liền trước (đầy/ngắn). *Quy tắc:* tính theo hộp công thức (dưới); xem B.2 mục 1 |

### B.5 — M6/M7/M8/M10 Thành phần mới

| STT | Thẻ | ID | Mô tả |
|---|---|---|---|
| 1 | `[NEW]` | `CMP-42` | **Hộp tiểu sử (Historical note).** Nền `COL-08` trọn khối chữ (`STR-28`); ảnh chân dung 48,0×60,3 bp có khung `STR-27`, treo ra lề trái 11,9 và đỉnh = đỉnh hộp + 9,9; thân `TYP-BIO` hai cột canh đều (cột 239,1, khe 12,0, đệm 6,0), **chữ bao quanh ảnh ở cột 1** (6 dòng thụt 35,9 = 89,0 − 53,1); chữ mở đầu "Tên (năm sinh–mất)" xanh `COL-02` đậm; credit `TYP-BIOCRED` ở đáy cột 2; hai cột cân đối (16 dòng). Không có nhãn "Historical Note" in. *Gợi ý:* `tcolorbox` (`enhanced, colback=COL-08, boxrule=0pt, left=6bp, right=6bp, top=…`) + `multicol` (hai cột, `\columnsep=12bp`) + `wrapfig`/`\parshape` cho đoạn quanh ảnh; ảnh bằng `\llap{}` với `\fcolorbox{COL-22}` (`\fboxrule=1bp, \fboxsep=0bp`) |
| 2 | `[NEW]` | `CMP-43` | **Hộp nhận xét thanh dọc (remark).** Thanh `STR-26` bên trái cột chính; thân `TYP-SIDEBAR` Formata 8/10 trọn cột chính, không nền, không viền khác; có thể chứa công thức hiển thị có số (`TYP-EQN` cỡ 8,5/8); cuối khối cách hộp tiểu sử 22,7. Dùng để giải thích "ý nghĩa" của ví dụ (không phải một phần lời giải). *Gợi ý:* `tcolorbox` `blanker` + `borderline west={1.99bp}{-7bp}{COL-02}`, `\small`→`\fontsize{8}{10}`, `\sffamily`=Formata |
| 3 | `[REFINED]` | `CMP-27` | **Example (xác nhận 4 mẫu):** ◀ cách chữ cuối **6,0 bp** — `[PROMOTED]` (Phần 5 ghi 7,7 ở mẫu Example 8 là ngoại lệ chưa giải thích). Kẻ mảnh trên nhãn = baseline văn bản + 22,0; công thức trong Solution có số, đánh dấu chú thích bằng `TYP-ANNOT` |
| 4 | `[REFINED]` | `CMP-28` | Công thức hiển thị: quy tắc khoảng cách theo `B.2 mục 1`; số công thức canh giữa dọc với công thức nhiều dòng; nhóm nhiều dòng canh trái cùng một cạnh |
| 5 | `[REFINED]` | `CMP-24` | Header verso 3 chữ số: tên chương tại x 72,6 |
| 6 | `[REFINED]` | `CMP-06` | Đoạn sau công thức không thụt: xác nhận (x 190,4–190,6, 2 mẫu) |

### B.6 — Vi chi tiết

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` | Slug trang in: "August 31, 2011 19:37 C01 Sheet number 36 Page number 102 cyan magenta yellow black" + dấu cắt (bỏ qua) |
| 2 | `[NEW]` | Ảnh tiểu sử: JPEG xám 100×126 px, 150 ppi, 2.040 byte; credit gồm URL Wikipedia (ghi trong tệp dựng lại bằng khung giữ chỗ 48×60,3 bp) |
| 3 | `[NEW]` | Chữ trong hộp tiểu sử có chuỗi "Weierstrass" ngắt dòng bằng gạch nối ("Weier-/strass", "Gud-/ermann"): ngắt chữ tự động bật trong hộp canh đều hẹp |
| 4 | `[NEW]` | Hai dòng liền trước khối ví dụ chỉ chứa hai dòng (b 67,0 và 79,0): đoạn văn "confirm the validity… of such a proof." kết thúc ngắn → kẻ ví dụ không chừa khoảng "đóng đoạn" bổ sung |

---

## C. Đồng bộ SCL v6

### C1. Bảng Cập nhật Registry (chỉ dòng mới/sửa so với SCL v5)

| STT | Thao tác | ID | Thông số cốt lõi cập nhật | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| 1 | NEW | COL-22 | CMYK .1/.5/1/0 ≈ #E08417 (khung ảnh) | [EXACT]/[ESTIMATED] | P6 |
| 2 | PROMOTED | COL-08 | HEX #FFF8D7 xác nhận; dùng cho hộp tóm tắt + hộp tiểu sử | [EXACT] | P6 |
| 3 | REFINED | COL-02 / COL-01 | Tên nhân vật, thanh dọc; Example 1 | [EXACT] | P6 |
| 4 | NEW | STR-26 | Thanh dọc remark 1,99 COL-02, x tâm = cột − 7,0 | [EXACT] | P6 |
| 5 | NEW | STR-27 | Khung ảnh 1,0 COL-22 ngoài ảnh; ảnh 48,0×60,3 | [EXACT] | P6 |
| 6 | NEW | STR-28 | Nền hộp tiểu sử COL-08 502,2×188,4 | [EXACT] | P6 |
| 7 | REFINED | STR-17 / STR-19 | ◀ gap 6,0 (4/5 mẫu); kẻ nhãn = baseline − 12,2 | [EXACT] | P6 |
| 8 | NEW | TYP-ANNOT | MTEX underbrace + nhãn MTMI 7; +15,2 / +17,9 | [EXACT] | P6 |
| 9 | NEW | TYP-SIDEBAR | Formata-Regular 8/10, MTMI 8,5 | [EXACT] | P6 |
| 10 | NEW | TYP-BIO | Times 9 / pitch 10,95; tên Bold COL-02 | [EXACT] | P6 |
| 11 | NEW | TYP-BIOCRED | Times 6 / Italic 6, canh phải đáy cột 2 | [EXACT] | P6 |
| 12 | REFINED | TYP-EQN | Số canh giữa dọc; công thức nhỏ 8,5/8 trong remark | [EXACT] | P6 |
| 13 | REFINED | TYP-EXLBL | Nhãn tại cột + 11,9; nội dung tại 261,0 | [EXACT] | P6 |
| 14 | REFINED | TYP-RUNHEAD | Verso 3 chữ số: tên chương x 72,6 | [EXACT] | P6 |
| 15 | REFINED | TYP-MATH | ε = (cid:4); MTEX braces | [EXACT] | P6 |
| 16 | NEW | GEO-07 | Hộp tiểu sử: 502,2×188,4; đệm 6,0; khe 12,0; cột 239,1; đáy 693,8 | [EXACT] | P6 |
| 17 | REFINED | GEO-04 | 67,0 xác nhận; kẻ ví dụ = baseline + 22,0; baseline→nhãn 34,2 | [EXACT] | P6 |
| 18 | REFINED | GEO-05 | Hằng treo 11,9 (ô vuông, khung ảnh) | [EXACT] | P6 |
| 19 | PROMOTED | CMP-28 | Khoảng công thức: 19,3 / 19,4 / 7,0–7,4 / 17,9 / 19,7 | [EXACT] | P6 |
| 20 | NEW | CMP-42 | Hộp tiểu sử (Historical note) | [EXACT] | P6 |
| 21 | NEW | CMP-43 | Hộp nhận xét thanh dọc | [EXACT] | P6 |
| 22 | REFINED | CMP-27 | ◀ 6,0 xác nhận; chú thích công thức | [EXACT] | P6 |
| 23 | REFINED | CMP-24 / CMP-06 | Header verso 3 chữ số; không thụt sau công thức | [EXACT] | P6 |
| 24 | NEW | GR-22 | Thang cỡ chữ theo thành phần: thân 10/12 · bài tập 9,5/11,5 · tiểu sử 9/10,95 · nhận xét 8/10 | [EXACT] | P6 |
| 25 | NEW | GR-23 | Bộ đếm Example và công thức reset theo mục (Example 8 @1.1 → Example 1 @1.4; (15)+ → (2)) | [EXACT] | P6 |
| 26 | NEW | GR-24 | Formata = khối "lời bình/hướng dẫn"; Times = khối "tường thuật" | [EXACT]/[HYPOTHESIS] | P6 |
| 27 | CONFLICT | GEO (khe cột) | 11,5 / 23,9 / 12,0 | [EXACT]/[HYPOTHESIS] | P1+P5+P6 |
| 28 | CONFLICT | TYP size ladder | bốn bậc cỡ chữ | [EXACT] | P1+P5+P6 |
| 29 | CONFLICT | TYP-MBOX / TYP-SIDEBAR / TYP-BIO | họ phông Formata vs Times theo vai trò | [EXACT] | P4+P6 |
| 30 | CONFLICT | COL-08 vs COL-15 | tách theo vai trò "câu chuyện" vs "công cụ" | [EXACT] | P4+P6 |
| 31 | CONFLICT | CMP-28 | khoảng công thức theo chiều cao công thức | [EXACT] | P4+P6 |

### C2. Watchlist cập nhật cho Phần 7
Đã bỏ các mục RESOLVED: `WL-33`; `WL-10` thu hẹp thành `WL-10b`.

| STT | ID | Nội dung | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Heading chương/mục/tiểu mục 2 dòng | OPEN |
| 2 | WL-06 | Heading cấp dưới tiểu mục | OPEN |
| 3 | WL-08 | Phông Formata thay thế (mẫu độ rộng ở Phần 4–5) | OPEN |
| 4 | WL-10b | Reset bộ đếm hình/bảng/định nghĩa/bài tập ở ranh giới mục/chương | OPEN |
| 5 | WL-11 | Hộp định lý, cảnh báo | OPEN |
| 6 | WL-12 | Dấu kết chứng minh riêng; ký hiệu đặc thù | OPEN |
| 7 | WL-14 | Lệch 6 bp dòng đầu sau tiêu đề mở mục | OPEN |
| 8 | WL-15 | Kẻ STR-05 verso tràn 15,0 | OPEN |
| 9 | WL-16 | Độ rộng dòng TOC | OPEN |
| 10 | WL-17 | Keo dọc TOC | OPEN |
| 11 | WL-18 | Phụ lục sang trang mới | OPEN |
| 12 | WL-19b | Icon STR-06 | OPEN |
| 13 | WL-22 | Mở chương trên trang chẵn | OPEN |
| 14 | WL-23 | Neo khối đỏ chương 266,5 | OPEN |
| 15 | WL-24 | Nhãn hộp THEOREM/WARNING/NOTE | OPEN |
| 16 | WL-25 | Heading tiểu mục 2 dòng | OPEN |
| 17 | WL-26 | Hộp định nghĩa ngắt trang | OPEN |
| 18 | WL-27b | Neo hộp bên lề | OPEN |
| 19 | WL-28 | Hộp tóm tắt chương thay đổi theo chương | OPEN |
| 20 | WL-29 | Bullet 2 cột | OPEN |
| 21 | WL-30 | Bleed phải STR-01 | OPEN |
| 22 | WL-32 | Dựng lại hình vector TikZ | OPEN |
| 23 | WL-34 | Ví dụ kết thúc bằng công thức: vị trí ◀ | OPEN |
| 24 | WL-35 | Phông toán thay thế (thêm: glyph ε của MTMI) | OPEN |
| 25 | WL-36 | Hộp bên lề xếp chồng | OPEN |
| 26 | WL-37 | Exercise Set có bắt buộc sang trang mới | OPEN |
| 27 | WL-38 | Cắt bài giữa hai cột; Answers khi trang cuối đầy | OPEN |
| 28 | WL-39 | Nhóm bài khác (Technology Exercises, Discussion) | OPEN |
| 29 | WL-40 | Chi tiết trong hình (độ dày đường cong, chấm, mũi tên) | OPEN |
| 30 | WL-41 | Khoảng giữa bài khi hình chiếm cột | OPEN |
| 31 | WL-42 | Hộp tiểu sử có neo đáy trang không, hay chèn tại điểm xuất hiện trong dòng chảy; ảnh bên phải khi trang lẻ (recto) | OPEN (mới) |
| 32 | WL-43 | Kiểm lại khe 11,5 (Phần 1) so với 12,0 (hộp tiểu sử) — một hằng hay hai | OPEN (mới) |
| 33 | WL-44 | Hộp nhận xét thanh dọc: điều kiện dùng (sau ví dụ?), có thể ngắt trang, có thể không có công thức | OPEN (mới) |
| 34 | WL-45 | Hộp tiểu sử có nhiều biến thể: không ảnh, ảnh nhiều dòng, độ cao biến thiên, ảnh bên phải | OPEN (mới) |

---

## D. Giới hạn của Phần 6
- Một trang duy nhất: mọi thông số hộp tiểu sử là **một mẫu**; độ cao 188,4 phụ thuộc vào độ dài nội dung, không phải hằng.
- Nhãn "Bibliography Box" của người dùng tương ứng với hộp **tiểu sử** (biography), không phải thư mục tài liệu (bibliography); nếu sách còn một hộp thư mục tài liệu riêng, nó chưa xuất hiện.
- Vị trí đáy hộp trùng đáy vùng chữ có thể là ngẫu nhiên (ví dụ ghép từ dòng chảy).
- Chi tiết hộp nhận xét (`CMP-43`) chỉ dựa trên một mẫu.

---

<a id="phan-7"></a>

# ══════ PHẦN 7 — CHAPTER REVIEW EXERCISES, CHAPTER MAKING CONNECTIONS ══════

# DELTA AUDIT + SCL v7 — PHẦN 7/N
**Nguồn:** Calculus Early Transcendentals 10e — Chapter Review Exercises, Chapter Making Connections. 3 trang liên tiếp cuối chương 1 (trang sách **128** verso, **129** recto, **130** verso; sheet 62–64 = trang − 66, khớp Phần 4–6).
**Chế độ:** Incremental Delta Auditor (chỉ delta so với Phần 1–6; xem `master_spec_scl_phan1..6.md`).
**Quy ước:** `[EXACT]` · `[ESTIMATED]` · `[HYPOTHESIS]`; thẻ `[NEW]` `[REFINED]` `[PROMOTED]` `[CONFLICT]`. Đơn vị bp; tọa độ từ góc trên-trái khổ cắt (612×738 bp); baseline = 846 − matrix_f − 54. "STT" = số thứ tự dòng trong mỗi bảng.
**Phương pháp:** pdfplumber (chars, lines, rects, curves), pdftoppm 110 dpi, đọc CMYK từ nội dung PDF. Không có ảnh raster; hình là vector.
**Đính chính Phần 5 (phát hiện ở Phần 7):** bản Phần 5 ghi sai hai điểm về khối Quick Check Answers: (1) "một dòng canh đều trọn khối" → thực tế **canh trái, các mục cách nhau 11,8–12,0 bp**; (2) "neo đáy trang cuối" → thực tế **đặt theo dòng chảy, sau nội dung Exercise Set** (xem B.3). File `master_spec_scl_phan5.md` đã được sửa và gửi lại.

---

## A. Giải mã Watchlist từ lượt trước (SCL v6, 34 mục)

| STT | ID | Kết quả | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Không gặp tiêu đề 2 dòng | `[OPEN]` |
| 2 | WL-06 | Không gặp heading cấp dưới tiểu mục | `[OPEN]` |
| 3 | WL-08 | Thêm mẫu: "CHAPTER 1 REVIEW EXERCISES" Formata-Medium 10 = 142,8 bp (47,1→189,9); "CHAPTER 1 MAKING CONNECTIONS" Formata-Medium 10 = 165,7 bp (47,1→212,8). Phông thay thế chưa chốt | `[OPEN]` |
| 4 | WL-10b | **Bộ đếm bài tập và hình/bảng bài tập reset theo khối:** Chapter Review đánh số 1–37, Making Connections đánh số lại 1–4; "Figure Ex-1" xuất hiện ở cả hai khối (Review và Making Connections). Hình `1.x.y`, bảng và định nghĩa: chưa quan sát ranh giới | `[RESOLVED]` (bài tập + Figure Ex-n); phần còn lại → WL-10c |
| 5 | WL-11 | Không gặp định lý, cảnh báo | `[OPEN]` |
| 6 | WL-12 | Không gặp dấu kết chứng minh riêng | `[OPEN]` |
| 7 | WL-14 | Không gặp | `[OPEN]` |
| 8 | WL-15 | Không gặp | `[OPEN]` |
| 9 | WL-16 | Không gặp | `[OPEN]` |
| 10 | WL-17 | Không gặp | `[OPEN]` |
| 11 | WL-18 | Không gặp | `[OPEN]` |
| 12 | WL-19b | Không gặp icon `STR-06` | `[OPEN]` |
| 13 | WL-22 | Không gặp mở chương trên trang chẵn | `[OPEN]` |
| 14 | WL-23 | Không gặp | `[OPEN]` |
| 15 | WL-24 | Thêm hai nhãn khối chương: "CHAPTER 1 REVIEW EXERCISES", "CHAPTER 1 MAKING CONNECTIONS" (`CMP-44`, `CMP-45`). THEOREM/WARNING/NOTE: chưa | `[OPEN]` (thu hẹp) |
| 16 | WL-25 | Không gặp | `[OPEN]` |
| 17 | WL-26 | Không gặp | `[OPEN]` |
| 18 | WL-27b | Không gặp hộp bên lề | `[OPEN]` |
| 19 | WL-28 | Không gặp | `[OPEN]` |
| 20 | WL-29 | Không gặp | `[OPEN]` |
| 21 | WL-30 | Dải nền `COL-08` của Making Connections bleed **−16,6 (trái) và +19,4 (phải)** quanh khổ cắt (x −16,6→631,4); không phải kẻ STR-01, giữ WL-30 mở cho STR-01 | `[OPEN]` (thu hẹp) |
| 22 | WL-32 | Hình vector: không đo chi tiết | `[OPEN]` |
| 23 | WL-34 | Không gặp ví dụ kết thúc bằng công thức | `[OPEN]` |
| 24 | WL-35 | Glyph ε của MTMI vẫn là `(cid:4)`; glyph "≠" là `(cid:2)=` (MTSYN) | `[OPEN]` |
| 25 | WL-36 | Không gặp | `[OPEN]` |
| 26 | WL-37 | **Chapter Review Exercises không bắt buộc sang trang mới:** bắt đầu giữa trang 128, sau Quick Check Answers 1.6. Câu hỏi còn lại: Exercise Set (Phần 5) có bắt buộc sang trang mới không (trang 76 đã đầy nên không phân biệt được) | `[OPEN]` (thu hẹp) |
| 27 | WL-38 | **Vị trí Quick Check Answers:** đặt theo dòng chảy, sau nội dung Exercise Set, cách dòng cuối cột **36,2 bp** (baseline→baseline); không neo đáy trang (đính chính Phần 5). Còn lại: bài bị cắt giữa hai cột — không gặp trong Phần 7 → WL-46 | `[RESOLVED]` (vị trí Answers) |
| 28 | WL-39 | Icon công nghệ lại xuất hiện ở bài 3, 4, 23, 30 (Review) dưới dạng marker treo; nhóm Technology Exercises/Discussion riêng vẫn chưa gặp | `[OPEN]` (thu hẹp) |
| 29 | WL-40 | Không đo chi tiết hình | `[OPEN]` |
| 30 | WL-41 | Không gặp | `[OPEN]` |
| 31 | WL-42 | Không gặp hộp tiểu sử | `[OPEN]` |
| 32 | WL-43 | Không gặp | `[OPEN]` |
| 33 | WL-44 | Không gặp hộp nhận xét thanh dọc | `[OPEN]` |
| 34 | WL-45 | Không gặp | `[OPEN]` |

---

## B. Nhật ký Delta

### B.1 — M2 Màu & M4 Nét

| STT | Thẻ | ID | Phát hiện |
|---|---|---|---|
| 1 | `[NEW]` | `COL-23` | Đỏ nhạt CMYK 0/.45/.45/.15: dấu kết nhóm bài ■ (ZapfDingbats 8) của Chapter Review. Cùng vai trò `COL-19` (xanh ngọc nhạt) ở Exercise Set |
| 2 | `[PROMOTED]` | `COL-22` | Cam .1/.5/1/0 (Phần 6: khung ảnh) nay còn là **màu nhấn của khối Making Connections**: chữ tiêu đề Formata-Medium 10, thanh 1,99 bp, tam giác ◀ trước "Figure Ex-n" |
| 3 | `[REFINED]` | `COL-01` | Nhấn của **Chapter Review Exercises**: tiêu đề, thanh 1,99 bp, nhãn dải bài ("5–10", "13–20"), chữ legend icon, ◀ "Figure Ex-1" |
| 4 | `[REFINED]` | `COL-08` | Dải nền trải ngang trang của Making Connections (nền 392,6 bp cao) — cùng token với hộp tiểu sử và hộp tóm tắt chương |
| 5 | `[REFINED]` | `COL-14` / `COL-02` | Bảng trong bài 2 (Review): ô tiêu đề (cột đầu) tô `COL-14`, lưới 0,5 bp `COL-02` |

| STT | Thẻ | ID | Thông số nét/hình |
|---|---|---|---|
| 1 | `[REFINED]` | `STR-20` | Thanh tiêu đề khối: **bốn màu theo khối**: `COL-02` (Quick Check, Answers), `COL-03` (Exercise Set), `COL-01` (Chapter Review), `COL-22` (Making Connections); luôn 1,99 bp, trọn khối chữ (47,1→549,3 verso), tại baseline tiêu đề + **7,0** (247,6 → 254,6; 69,0 → 76,0) |
| 2 | `[NEW]` | `STR-29` | **Dải nền trải ngang trang:** `COL-08`, x −16,6→631,4 (rộng 648,0; bleed 16,6 trái, 19,4 phải), y 79,9→472,5 (cao 392,6); đỉnh = tâm thanh tiêu đề (76,0) + 3,9; là một nét lw=392,53 trong PDF |
| 3 | `[REFINED]` | `STR-23` | Hình trong Making Connections vẽ **không có panel `COL-16`/lưới**, trực tiếp lên nền `COL-08`; Review ex.1 cũng không có panel (khác hình bài tập Phần 5) |
| 4 | `[REFINED]` | `STR-17` | Tam giác ◀ trước "Figure Ex-n": đáy = baseline chữ caption (357,3: tam giác y 351,5→357,3); chữ caption cách tam giác **2,0** (192,6 → 194,6); màu theo khối: `COL-01` (Review), `COL-22` (Making Connections) |
| 5 | `[REFINED]` | `STR-14` | Bảng bài tập Review: hàng 2 × 18,25 (cao 36,5), cột đầu **26,8 bp** (79,7→106,5; 57,1→83,9), các cột sau **rộng theo nội dung** (bảng 1: 40,6/36,0/31,5/27,1/22,5/22,9; bảng 2: 31,9/36,4/40,8/36,1/31,6/27,1) |
| 6 | `[NEW]` | `STR-30` | Thanh phân số 0,43 bp gray 0 (đường kẻ phân số trong công thức nội dòng); dài theo nội dung |

### B.2 — M3 Typography

| STT | Thẻ | ID | Thông số |
|---|---|---|---|
| 1 | `[REFINED]` | `TYP-EXSETHEAD` | Tiêu đề khối bài tập kiểu **"CHAPTER n …"** (HOA, Formata-Medium 10): "CHAPTER 1 REVIEW EXERCISES" b=247,6 (giữa trang) và "CHAPTER 1 MAKING CONNECTIONS" b=69,0 (đầu trang). Chú giải icon cho Review: chữ "Graphing Utility"/"CAS" Formata-Regular 8 cùng màu tiêu đề (`COL-01`); khoảng cách và vị trí giống Phần 5 (tiêu đề → icon 20,3–20,6; icon → nhãn 3,9) |
| 2 | `[REFINED]` | `TYP-EXRANGE` | Màu nhãn dải **theo màu nhấn của khối**: "5–10", "13–20" Formata-Medium 9 `COL-01` trong Review (Phần 5: `COL-03`); ■ `COL-23` |
| 3 | `[REFINED]` | `TYP-WRITING` | "Writing" (bài 70, 71) trang 128 vẫn `COL-03` vì thuộc Exercise Set 1.6 (khối trước) — nhãn Writing theo khối chứa |
| 4 | `[REFINED]` | `TYP-EXNUM` | Số bài **đánh lại từ 1** ở mỗi khối (Review, Making Connections); quy tắc canh phải tại lề cột + 11,9 và chữ tại + 16,6 giữ nguyên (VD "1." x 51,9→59,0, chữ 63,7) |
| 5 | `[REFINED]` | `TYP-EXBODY` | Making Connections dùng cùng Times 9,5/11,45 (pitch 94,9→106,4→117,8→129,3→140,7: 11,45) |
| 6 | `[REFINED]` | `TYP-ANS` | **Đính chính:** các mục cách nhau **11,8** (182,5→194,3; 251,4→263,2; 289,5→301,3) , canh trái, không giãn; số đáp án `COL-02` đậm |
| 7 | `[REFINED]` | `TYP-RUNHEAD` | Recto (trang 129): chữ đầu trang = **"Chapter 1 Review Exercises"** (Formata-Medium 9, x 425,4→539,9) + folio Formata-Bold 9 (x 549,9→565,4), cách nhau 10,0; verso (128, 130): "folio + Chapter 1 / Limits and Continuity" như cũ. Quy tắc: nhãn recto = tên khối hiện hành |
| 8 | `[REFINED]` | `TYP-EXPART` | Bài 1 (Review): lưới 3 cột có **cạnh trái không đều** (x 63,7 / 141,1 / 214,5): cột tính theo nội dung, không theo bước cố định |
| 9 | `[REFINED]` | `TYP-MATH` | Hai chữ số mũ/chỉ số: 6,6 (chỉ số lim), 6,0 (một số số mũ), 4,8 (dấu ± phía trên), 7,5–8,0 (nhãn hình); "e^{tan t}" dùng số mũ 6,6 |

### B.3 — M1 Hình học & vị trí

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[PROMOTED]` | `GEO-06` hai cột bài tập: xác nhận trên 3 trang: cột 1 = 47,1→286,2 (verso) / 63,3→302,4 (recto); cột 2 = 310,2→549,3 / 326,3→565,4 (cột 239,1–239,2, khe 23,9). `ESTIMATED -> EXACT` cho cả verso và recto |
| 2 | `[NEW]` | **Khối Review xuất hiện giữa trang:** Quick Check Answers 1.6 (tiêu đề b=186,4, thanh y=193,4, dòng đáp án b=212,2) → "CHAPTER 1 REVIEW EXERCISES" b=247,6 (cách dòng đáp án **35,4**) → thanh y=254,6 → bài đầu b=273,5 (thanh + **18,9**, như Quick Check) |
| 3 | `[PROMOTED]` | `GR-19` / `CMP-35`: **bác bỏ** `HYPOTHESIS` "Answers neo đáy trang". Thực tế: Answers đặt sau nội dung (cách dòng cuối của cột trái, "the Squeezing Theorem.", b≈150,2 → tiêu đề Answers b=186,4: **36,2**). Ở Phần 5 khoảng cách là ~68 bp: khoảng trống **là keo dọc co giãn**, không cố định (`[HYPOTHESIS]` nguyên nhân: keo `\vfill` hoặc phụ thuộc khoảng còn lại của trang) |
| 4 | `[NEW]` | **Making Connections** (`CMP-45`): trang riêng (đầu trang 130): tiêu đề b=69,0, thanh y=76,0 (như `GR-19` Exercise Set đầu trang); dải nền `STR-29` bắt đầu **3,9 bp** dưới tâm thanh; dòng chữ đầu **b=94,9 = đỉnh dải + 15,0**; dòng chữ cuối **b=460,3 = đáy dải − 12,2**; nội dung **hai cột** 47,1→286,2 và 310,2→549,3 (cùng `GEO-06`) bên trong dải |
| 5 | `[NEW]` | Hình trong Making Connections: ◀ "Figure Ex-1" (x 186,8→192,6) đặt **bên phải đáy** hình; "Figure Ex-2" ở cột 2 (x 450,4; caption 458,3→498,7); chữ trong hình TradeGothic 7,5 ("Secant circle" b 315,3 / 323,3, pitch 8,0) |
| 6 | `[NEW]` | **Bảng trong bài 2 (Review)** nằm **sát mép phải cột** (cạnh phải 287,1 và 287,8, vượt mép cột 286,2 khoảng 0,9–1,6 bp), không canh giữa; cạnh trái 79,7 và 57,1 (rộng 207,4 và 230,7); không có caption "Table Ex-n" |
| 7 | `[REFINED]` | `GEO-04` | Dòng đầu trang tiếp nối: 67,0/67,1 (xác nhận trang 129); dòng cuối cột phải trang 129 ở b≈ 638 (bài 37), phần đáy trang trống (≈ 56 bp) vì Making Connections bắt đầu trang mới |

### B.4 — `[CONFLICT]`

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[CONFLICT]` | **Màu nhấn khối bài tập:** Phần 5 gắn Exercise Set + Focus với `COL-03`; Phần 7: Review = `COL-01`, Making Connections = `COL-22`. *Nguyên nhân:* thiết kế có chủ đích — màu nhấn gắn với **thành phần sư phạm**, đã ghi ở `GR-20` (Phần 5). *Quy tắc tổng quát hóa:* bảng ánh xạ `\blockaccent`: Quick Check/Answers=`COL-02`, Exercise Set/Focus=`COL-03`, Chapter Review=`COL-01`, Making Connections=`COL-22`, Example=`COL-01`; mọi thành phần phụ (thanh, nhãn dải, ■, ◀, legend) tự lấy màu từ `\blockaccent` |
| 2 | `[CONFLICT]` | **Vị trí Quick Check Answers:** Phần 5 giả thuyết "neo đáy trang cuối" (khoảng cách 68 bp); Phần 7: ngay sau Exercise Set (36,2 bp). *Nguyên nhân:* lỗi quy kết của Phần 5 (một mẫu); khối nằm theo dòng chảy với keo dọc co giãn. *Quy tắc:* dùng `\vspace{0pt plus Nfil}` trước Answers; không dùng `\vfill` neo đáy |
| 3 | `[CONFLICT]` | **Canh bảng bài tập:** Phần 5 (`Table Ex-11/12`) **canh giữa cột** (tâm 166,65 trên cột 47,1→286,2); Phần 7 (Review ex. 2) **sát mép phải** (cạnh phải 287,1/287,8). *Nguyên nhân chưa xác định:* khác khối (Exercise Set vs Review) hoặc khác vị trí tương đối với dòng chữ bài. `[HYPOTHESIS]`: tham số riêng cho từng khối. *Quy tắc:* tham số `\extablealign` (`center` cho Exercise Set, `right` cho Review) |
| 4 | `[CONFLICT]` | **Caption bảng:** Phần 5 có "▲ Table Ex-n" dưới bảng; Phần 7 (Review ex. 2) **không có caption** cho hai bảng. *Nguyên nhân:* bảng Review là một phần của bài tập (không phải hình/bảng đánh số). *Quy tắc:* caption bảng chỉ có khi khối là Exercise Set (cấu hình `\excaptiontables`) |
| 5 | `[CONFLICT]` | **Nhãn recto:** Phần 4–5 recto = "n.m Tên mục"; Phần 7 recto = "Chapter 1 Review Exercises". *Nguyên nhân:* nhãn theo khối hiện hành. *Quy tắc:* `\markright` do khối cuối chương đặt (`CMP-44`), còn verso giữ "Chapter n / Tên chương" |
| 6 | `[CONFLICT]` | **Nền vàng:** hộp tiểu sử Phần 6 (502,2 bp, trong khối chữ + ảnh treo ra lề) so với dải Making Connections (648,0 bp, **bleed hai bên**). *Nguyên nhân:* cùng `COL-08`, hai thành phần khác nhau (hộp inline vs nền trang cả khối). *Quy tắc:* `\bleedband` cho khối chương, `tcolorbox` inline cho tiểu sử |

### B.5 — M6/M7/M8/M10 Thành phần mới

| STT | Thẻ | ID | Mô tả |
|---|---|---|---|
| 1 | `[NEW]` | `CMP-44` | **Chapter Review Exercises.** Tiêu đề `TYP-EXSETHEAD` (HOA, "CHAPTER n REVIEW EXERCISES", `COL-01`) + legend icon + thanh `STR-20` (`COL-01`); bài đánh số từ 1; nhóm bằng nhãn dải `COL-01` ("5–10 Find the limits. ■"); ■ `COL-23`; hai cột `GEO-06`; bài có phần con, bảng (`STR-14`, `CMP-29` biến thể Review), hình `Figure Ex-n` (▶/◀ `COL-01`); tiếp theo trang kế bằng header recto đổi nhãn. Không bắt buộc sang trang mới (bắt đầu giữa trang sau Answers). *Gợi ý:* môi trường `exercises[accent=COL-01, title=Chapter~1~Review~Exercises]`, `\markright{Chapter 1 Review Exercises}` |
| 2 | `[NEW]` | `CMP-45` | **Chapter Making Connections.** Trang riêng: tiêu đề `COL-22` + thanh `STR-20`; dải nền `STR-29` (`COL-08`, bleed hai bên); đoạn mở (chữ thường, thuật ngữ BoldItalic "osculating circle" như `TYP-BI`), sau đó bài đánh số 1–4 (cùng `TYP-EXNUM`); hai cột; hình không có panel/lưới, caption ◀ `COL-22`; công thức có nội dung ngoặc vuông cỡ lớn (MTEX 9,5); nội dung rất dày. Dải chỉ cao bằng nội dung (392,6) rồi trống dưới. *Gợi ý:* `tikz` overlay `\fill[COL-08] (-16.6bp,0) rectangle (631.4bp,-392.6bp)` hoặc `adjustbox`/`pagecolor` cục bộ, nội dung `multicols` |
| 3 | `[REFINED]` | `CMP-35` | Answers: đặt theo dòng chảy sau Exercise Set (đính chính Phần 5); đáp án canh trái, gap 11,8 |
| 4 | `[REFINED]` | `CMP-38` / `CMP-40` | Bài có icon treo (Review ex. 3: Graphing, ex. 4: CAS; ex. 23, 30: Graphing) — cùng quy tắc hung treo −3,9/−4,3 của Phần 5 `[ESTIMATED]` (đo từ ảnh, chưa đo vector) |
| 5 | `[REFINED]` | `CMP-29` | Bảng Review: không caption, sát mép phải, cột đầu 26,8 tô `COL-14`, cột sau rộng theo nội dung (B.1 mục 5) |
| 6 | `[REFINED]` | `CMP-24` | Recto nhãn khối hiện hành (B.2 mục 7) |

### B.6 — Vi chi tiết

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` | Slug: "August 31, 2011 19:37 C01 Sheet number 62/63/64 Page number 128/129/130 cyan magenta yellow black" + dấu cắt (bỏ qua) |
| 2 | `[NEW]` | Ngoặc vuông lớn trong công thức (Making Connections ex. 3): MTEX 9,5 pt hai đầu; phân số hiển thị bên trong; thanh phân số 0,43 bp |
| 3 | `[NEW]` | Hệ phương trình từng khúc (ex. 12(b), 33): ngoặc nhọn MTEX 9,5, hai dòng căn lề trái cạnh |
| 4 | `[NEW]` | Chuỗi tên sách in nghiêng "The *College Mathematics Journal*" (Times-Italic) trong bài 71 |
| 5 | `[NEW]` | Số mũ và chỉ số lồng: "(1 + 3/x)^{−x}" dùng MTSYN cho dấu "−" chỉ số trên cỡ 6,6 |

---

## C. Đồng bộ SCL v7

### C1. Bảng Cập nhật Registry (chỉ dòng mới/sửa so với SCL v6)

| STT | Thao tác | ID | Thông số cốt lõi cập nhật | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| 1 | NEW | COL-23 | CMYK 0/.45/.45/.15 (■ Review) | [EXACT] | P7 |
| 2 | PROMOTED | COL-22 | Màu nhấn Making Connections (tiêu đề, thanh, ◀) | [EXACT] | P7 |
| 3 | REFINED | COL-01 | Màu nhấn Chapter Review | [EXACT] | P7 |
| 4 | REFINED | COL-08 | Dải nền Making Connections | [EXACT] | P7 |
| 5 | REFINED | STR-20 | 4 màu theo khối; baseline + 7,0 | [EXACT] | P7 |
| 6 | NEW | STR-29 | Dải nền bleed: x −16,6→631,4; y 79,9→472,5 | [EXACT] | P7 |
| 7 | REFINED | STR-23 | Hình MC/Review không panel | [EXACT] | P7 |
| 8 | REFINED | STR-17 | ◀ đáy = baseline caption; gap 2,0; màu theo khối | [EXACT] | P7 |
| 9 | REFINED | STR-14 | Bảng Review: cột đầu 26,8; cột sau theo nội dung | [EXACT] | P7 |
| 10 | NEW | STR-30 | Thanh phân số 0,43 bp | [EXACT] | P7 |
| 11 | REFINED | TYP-EXSETHEAD | "CHAPTER n …"; Review b=247,6 mid-page; MC b=69,0 | [EXACT] | P7 |
| 12 | REFINED | TYP-EXRANGE | Nhãn dải theo màu khối; ■ COL-23 | [EXACT] | P7 |
| 13 | REFINED | TYP-EXNUM | Đánh số lại từ 1 mỗi khối | [EXACT] | P7 |
| 14 | REFINED | TYP-ANS | Đính chính: canh trái, gap 11,8 | [EXACT] | P7 |
| 15 | REFINED | TYP-RUNHEAD | Recto = tên khối hiện hành | [EXACT] | P7 |
| 16 | REFINED | TYP-EXPART | Lưới 3 cột theo nội dung (63,7/141,1/214,5) | [EXACT] | P7 |
| 17 | REFINED | TYP-MATH | Thêm cỡ 6,0/6,6; MTEX 9,5 ngoặc lớn | [EXACT] | P7 |
| 18 | PROMOTED | GEO-06 | Cột bài tập xác nhận verso+recto, 3 trang | [EXACT] | P7 |
| 19 | PROMOTED | GR-19 / CMP-35 | Bác bỏ "Answers neo đáy"; theo dòng chảy, keo co giãn (36,2 ↔ 68) | [EXACT]/[HYPOTHESIS] | P7 |
| 20 | NEW | CMP-44 | Chapter Review Exercises | [EXACT] | P7 |
| 21 | NEW | CMP-45 | Chapter Making Connections (dải bleed) | [EXACT] | P7 |
| 22 | REFINED | CMP-29 | Bảng Review sát phải, không caption | [EXACT] | P7 |
| 23 | REFINED | CMP-38 / CMP-40 | Icon treo trong Review | [ESTIMATED] | P7 |
| 24 | REFINED | CMP-24 | Recto nhãn khối | [EXACT] | P7 |
| 25 | PROMOTED | GR-20 | Bảng ánh xạ `\blockaccent` đầy đủ (4 khối + Example) | [EXACT] | P7 |
| 26 | NEW | GR-25 | Bộ đếm bài tập và Figure Ex-n reset theo khối | [EXACT] | P7 |
| 27 | CONFLICT | GR-20 | Màu nhấn theo thành phần (COL-01/02/03/22) | [EXACT] | P5+P7 |
| 28 | CONFLICT | GR-19 | Vị trí Answers (đính chính) | [EXACT] | P5+P7 |
| 29 | CONFLICT | CMP-29 | Canh bảng: giữa (P5) vs sát phải (P7) | [EXACT]/[HYPOTHESIS] | P5+P7 |
| 30 | CONFLICT | CMP-29 / TYP-FIGCAP | Caption bảng có (P5) vs không (P7) | [EXACT] | P5+P7 |
| 31 | CONFLICT | CMP-24 | Nhãn recto "n.m Tên" vs "Chapter n Review Exercises" | [EXACT] | P4+P7 |
| 32 | CONFLICT | COL-08 | Hộp inline (P6) vs dải bleed (P7) | [EXACT] | P6+P7 |

### C2. Watchlist cập nhật cho Phần 8
Đã bỏ các mục RESOLVED: `WL-38` (phần Answers), `WL-10b`; thu hẹp và thêm mới như bên dưới.

| STT | ID | Nội dung | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Heading chương/mục/tiểu mục 2 dòng | OPEN |
| 2 | WL-06 | Heading cấp dưới tiểu mục | OPEN |
| 3 | WL-08 | Phông Formata thay thế (mẫu độ rộng ở Phần 4, 5, 7) | OPEN |
| 4 | WL-10c | Reset bộ đếm hình `c.s.n`, bảng, định nghĩa ở ranh giới mục/chương | OPEN |
| 5 | WL-11 | Hộp định lý, cảnh báo | OPEN |
| 6 | WL-12 | Dấu kết chứng minh riêng; ký hiệu đặc thù | OPEN |
| 7 | WL-14 | Lệch 6 bp dòng đầu sau tiêu đề mở mục | OPEN |
| 8 | WL-15 | Kẻ STR-05 verso tràn 15,0 | OPEN |
| 9 | WL-16 | Độ rộng dòng TOC | OPEN |
| 10 | WL-17 | Keo dọc TOC | OPEN |
| 11 | WL-18 | Phụ lục sang trang mới | OPEN |
| 12 | WL-19b | Icon STR-06 | OPEN |
| 13 | WL-22 | Mở chương trên trang chẵn | OPEN |
| 14 | WL-23 | Neo khối đỏ chương 266,5 | OPEN |
| 15 | WL-24 | Nhãn THEOREM/WARNING/NOTE | OPEN |
| 16 | WL-25 | Heading tiểu mục 2 dòng; khoảng trên sau hộp/hình | OPEN |
| 17 | WL-26 | Hộp định nghĩa ngắt trang | OPEN |
| 18 | WL-27b | Neo hộp bên lề | OPEN |
| 19 | WL-28 | Hộp tóm tắt chương thay đổi theo chương | OPEN |
| 20 | WL-29 | Bullet 2 cột | OPEN |
| 21 | WL-30 | Bleed phải STR-01 biến thiên 640–649 (nay có thêm dải `STR-29` bleed −16,6/+19,4) | OPEN |
| 22 | WL-32 | Dựng lại hình vector TikZ | OPEN |
| 23 | WL-34 | Ví dụ kết thúc bằng công thức: vị trí ◀ | OPEN |
| 24 | WL-35 | Phông toán thay thế (ε `(cid:4)`, ≠ `(cid:2)=`) | OPEN |
| 25 | WL-36 | Hộp bên lề xếp chồng | OPEN |
| 26 | WL-37 | Exercise Set (không phải Review) có bắt buộc sang trang mới không | OPEN |
| 27 | WL-39 | Technology Exercises/Discussion riêng; đo vector icon treo ở Review | OPEN |
| 28 | WL-40 | Chi tiết trong hình (độ dày đường cong, chấm, mũi tên) | OPEN |
| 29 | WL-41 | Khoảng giữa bài khi hình chiếm cột | OPEN |
| 30 | WL-42 | Hộp tiểu sử: neo đáy hay theo dòng chảy; ảnh bên phải khi recto | OPEN |
| 31 | WL-43 | Khe 11,5 (P1) vs 12,0 (P6): một hằng hay hai | OPEN |
| 32 | WL-44 | Hộp nhận xét thanh dọc: điều kiện dùng, ngắt trang | OPEN |
| 33 | WL-45 | Biến thể hộp tiểu sử | OPEN |
| 34 | WL-46 | Quy tắc cắt bài giữa hai cột (chưa gặp trong Phần 5–7) | OPEN (mới) |
| 35 | WL-47 | Keo dọc giữa Exercise Set và Answers (36,2 ↔ 68): công thức hay co giãn tự do; có hay không `\vfill` | OPEN (mới) |
| 36 | WL-48 | Canh bảng bài tập: `center` (P5) vs `right` (P7) do khối hay do vị trí | OPEN (mới) |
| 37 | WL-49 | Dải Making Connections: chiều cao theo nội dung; khi nội dung lớn hơn một trang thì ngắt thế nào; trang chẵn/lẻ | OPEN (mới) |
| 38 | WL-50 | Khoảng cách giữa các bài trong Review (ex. với hình/bảng/công thức lớn) chưa lập bảng quy tắc | OPEN (mới) |

---

## D. Giới hạn của Phần 7
- 3 trang: mọi quy tắc về khối cuối chương là **một mẫu**; đặc biệt `CMP-45` chỉ có một trang.
- Vị trí icon treo ở Review chỉ ước lượng từ ảnh, chưa đo vector.
- Không đo chi tiết hình (đường cong osculating circle, mũi tên, chấm).
- Nguyên nhân chênh lệch canh bảng (giữa/phải) và caption bảng chưa xác định (`[HYPOTHESIS]`).

---

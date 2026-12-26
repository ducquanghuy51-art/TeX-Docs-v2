# A-Level Pure Mathematics 1 (Cambridge) — Master Spec · PHẦN 1 / N
**Phạm vi:** Trang mở đầu chương (Chapter 1 — Quadratics, trang 1) · **Đích:** `.cls`/`.sty` XeLaTeX/LuaLaTeX

> **Nguồn Ground Truth (tự trích từ PDF, thay cho ô trống ở mục 2 của prompt):** `pdfinfo`/PDF boxes, `pdffonts`, toạ độ span và vector qua PyMuPDF, lấy mẫu pixel từ ảnh render 2× và so khớp với ảnh nền gốc. Đơn vị gốc của PDF là **bp (1/72 in)**; 1 bp = 0,35278 mm = 0,99626 pt của TeX. Mọi số đo dưới đây ghi **bp** (dùng được trực tiếp trong LaTeX bằng đơn vị `bp`) kèm mm khi cần.
>
> **Lọc nhiễu bắt buộc:** file là bản "Review Copy". Hai lớp sau **KHÔNG thuộc thiết kế**, không được tái tạo: (a) chữ chéo "Review Copy – Cambridge University Press" lặp khắp trang; (b) dòng Helvetica 10 bp màu đen "Copyright Material - Review Only - Not for Redistribution" ở đáy (baseline 789,4 bp). Font `Helvetica`/`HelveticaLatin` trong `pdffonts` thuộc lớp watermark này.

---

## A. Master TOC (địa chỉ cố định cho Phần 2..N)

| STT | Mục | Nội dung | Phần 1 |
|---|---|---|---|
| 1 | §0 | Siêu dữ liệu, đơn vị, hiệu chuẩn font | điền |
| 2 | §1 | Khổ trang, bleed, lề, hệ lưới, nhịp dọc (`GEO-`, `SPC-`) | điền (mới phần mở chương) |
| 3 | §2 | Design tokens: màu `COL-`, chữ `TYP-`, nét/hình `STR-`, lớp ảnh `IMG-` | điền |
| 4 | §3 | Page furniture: header, footer, folio, lề ghi chú | điền (ghi nhận sự vắng mặt) |
| 5 | §4 | Trang mở chương (`CMP-01..`) | **điền chính** |
| 6 | §5 | Phân cấp mục: section, subsection, số mục | chờ |
| 7 | §6 | Văn bản, danh sách, đoạn | điền (danh sách mục tiêu) |
| 8 | §7 | Toán: inline, display, đánh số, căn chỉnh | điền (inline) |
| 9 | §8 | Hộp: ví dụ, ghi nhớ, mẹo, lỗi thường gặp, hoạt động | chờ |
| 10 | §9 | Hình, đồ thị, bảng, chú thích | chờ |
| 11 | §10 | Bài tập và nhóm bài tập | chờ |
| 12 | §11 | Cuối chương: tóm tắt, ôn tập | chờ |
| 13 | §12 | Frontmatter, Mục lục, đánh số trang | chờ |
| 14 | §13 | Backmatter: đáp án, chỉ mục, bảng tra | chờ |
| 15 | §14 | Vi chi tiết typography, tham chiếu chéo | điền (một phần) |
| 16 | §15 | Quy tắc ẩn, ngoại lệ, bộ đếm toàn cục | điền (một phần) |

---

## B. Giải phẫu chi tiết Phần 1

### Lớp 1 — Khổ trang, lề, hệ lưới, nhịp dọc

**1.1 Khổ trang & bleed** (mọi số lấy từ PDF boxes)

| STT | Thuộc tính | Giá trị | Nhãn |
|---|---|---|---|
| 1 | MediaBox / BleedBox | 637,79 × 799,37 bp = **225,0 × 282,0 mm** | [EXACT] |
| 2 | TrimBox | x 8,504→629,291; y 8,504→790,866 bp = **219,0 × 276,0 mm** (tỷ lệ 0,7935) | [EXACT] |
| 3 | Bleed | **3,0 mm** (8,504 bp) cả 4 cạnh; ảnh nền và dải tab đều tràn vào bleed | [EXACT] |
| 4 | Chế độ mặt in | trang 1 là trang lẻ (recto) có tab ở mép phải; chưa thấy trang chẵn | [HYPOTHESIS] → WL-01 |
| 5 | Hệ toạ độ dùng bên dưới | gốc = góc trên-trái của **TrimBox**, y hướng xuống (trừ 8,504 bp khỏi toạ độ PDF) | [EXACT] |

**1.2 Bố cục dọc trang mở chương** (toạ độ theo TrimBox)

| STT | Vùng | y trên (bp / mm) | y dưới (bp / mm) | Cao (bp / mm) | % chiều cao trim | Nhãn |
|---|---|---|---|---|---|---|
| 1 | Ảnh nền trần (phía trên dải tối) | 0 / 0 | 378,4 / 133,49 | 378,4 / 133,5 | 48,37% | [EXACT] |
| 2 | Dải tối tiêu đề (`CMP-03`) | 378,4 / 133,49 | 479,8 / 169,26 | 101,4 / 35,77 | 12,96% | [EXACT] |
| 3 | Panel mờ mục tiêu (`CMP-05`) | 479,8 / 169,26 | 652,0 / 230,01 | 172,2 / 60,75 | 22,01% | [EXACT] ±0,3 bp |
| 4 | Ảnh nền trần (phía dưới panel) | 652,0 / 230,01 | 782,36 / 276,0 | 130,4 / 45,99 | 16,66% | [EXACT] |

Cả 3 dải (dải tối, panel, ảnh nền) **tràn hết bề ngang từ mép trái bleed tới mép phải bleed**. [EXACT]

**1.3 Lề & trục căn trái**

| STT | Thuộc tính | Giá trị | Nhãn |
|---|---|---|---|
| 1 | Trục căn trái chung (Chapter label, tiêu đề, heading mục tiêu) | x = **56,70 bp = 20,00 mm** từ mép trái trim; cả 3 phần tử cùng x = 65,2 bp ở toạ độ PDF | [EXACT] |
| 2 | Trục thụt chữ trong danh sách | x = 70,70 bp = **24,94 mm** (≈ 25 mm); hang indent = **14,0 bp** | [EXACT] |
| 3 | Giới hạn phải của chữ mục tiêu | nằm trong khoảng **474,2–476,7 bp (167,3–168,2 mm)** từ trim trái; lấy trung tâm **475,5 bp ≈ 167,7 mm**. Cách suy ra: dòng dài nhất kết thúc ở 474,2; từ kế tiếp ("a", rộng ~7 bp kèm khoảng trắng) đã bị đẩy xuống dòng. Do đó khối chữ rộng ≈ 418,8 bp ≈ 147,7 mm kể từ trục căn trái, lề phải ≈ 51 mm | [ESTIMATED] ± 1,3 bp; mốc: dòng 4 kết thúc 474,2 bp, dòng 1 kết thúc ở 469,8 bp rồi từ "a" xuống dòng |
| 4 | Lề trên/dưới/trong/ngoài của trang thường | chưa có | [HYPOTHESIS] → WL-07 |
| 5 | Vùng ghi chú lề | chưa xuất hiện | → WL-07 |

**1.4 Nhịp dọc & khoảng cách trong panel** (đo từ baseline; toạ độ PDF → trim)

| STT | Khoảng cách | Giá trị | Nhãn |
|---|---|---|---|
| 1 | Baseline "Chapter 1" so với đỉnh dải tối | **49,5 bp** (17,46 mm) | [EXACT] |
| 2 | Baseline "Chapter 1" → baseline "Quadratics" | **34,5 bp** = 1,15 × cỡ chữ 30 bp | [EXACT] |
| 3 | Baseline "Quadratics" so với đáy dải tối | **17,4 bp** (6,14 mm) | [EXACT] |
| 4 | Đỉnh panel → baseline heading "In this chapter…" | **22,3 bp** | [EXACT] |
| 5 | Baseline heading → baseline mục tiêu đầu | **19,5 bp** | [EXACT] |
| 6 | Dòng ngắt trong cùng 1 gạch đầu dòng (leading) | **13,5 bp** = 1,35 × 10 bp | [EXACT] |
| 7 | Baseline mục này → baseline mục kế (mục 1 dòng) | **14,9–15,0 bp** = leading 13,5 + khoảng cách mục **≈ 1,4 bp (0,14 em)** | [EXACT] đo; phân tách 13,5 + 1,4 [ESTIMATED] |
| 8 | Baseline mục cuối → đáy panel | **15,3 bp** (±0,3) | [EXACT] |
| 9 | `\parindent` / `\parskip` trong danh sách | không có đoạn nhiều dòng độc lập; chỉ có hanging indent 14,0 bp | [EXACT] |
| 10 | `\abovedisplayskip`, caption, `enumitem` ngoài panel | `[CHƯA XUẤT HIỆN Ở PHẦN 1 — ĐƯA VÀO WATCHLIST]` | → WL-09, WL-12 |

**1.5 Quy tắc mở chương, trang trắng đệm, frontmatter/ToC**
- Trang mở chương là trang lẻ, trang số 1: ẩn hoàn toàn header, footer; không có số trang ở chân; số trang chuyển vào tab (`CMP-04`). [EXACT cho trang này]
- Trang trắng đệm (`cleardoublepage`) và việc ẩn header/footer trên đó: `[CHƯA XUẤT HIỆN Ở PHẦN 1 — ĐƯA VÀO WATCHLIST]` → WL-01.
- Frontmatter, đánh số La Mã, Mục lục: `[CHƯA XUẤT HIỆN Ở PHẦN 1 — ĐƯA VÀO WATCHLIST]` → WL-14.

---

### Lớp 2 — Design Tokens

**2.1 Bảng màu**

| STT | ID | HEX / RGB | Nguồn & pha màu | Vai trò & phạm vi | Nhãn |
|---|---|---|---|---|---|
| 1 | COL-01 | `#187893` = (24,120,147) | fill vector (0,0931; 0,4693; 0,5756) khớp màu chữ span | nhãn "Chapter 1", ô tab số trang, 6 ô vuông bullet. Màu nhấn duy nhất của trang | [EXACT] |
| 2 | COL-02 | `#001722` = (0,23,34) | fill vector (0; 0,08968; 0,13315); pixel render (0,22,33) | dải tiêu đề, đặc, alpha 1,0 | [EXACT] |
| 3 | COL-03 | `#FFFFFF` | span màu 0xFFFFFF | chữ tiêu đề chương, chữ số trong tab | [EXACT] |
| 4 | COL-04 | `#231F20` = (35,31,32) | span màu 0x231F20 | mọi chữ thân và heading trong panel | [EXACT] hex; gốc có thể là CMYK 0/0/0/100 [HYPOTHESIS] |
| 5 | COL-05 | trắng, độ phủ **α ≈ 0,84** (khoảng 0,79–0,87 theo 5 vùng lấy mẫu) | pixel panel so với cùng toạ độ ảnh nền: panel = α·255 + (1−α)·ảnh. Hồi quy kênh xanh: hệ số 0,185 → α ≈ 0,815; trung bình các vùng 0,84 | lớp phủ mờ của panel. Tương đương xcolor `white!84!<ảnh>`; trong TikZ dùng `fill=white, fill opacity=0.84` | [ESTIMATED] mốc: mẫu (225,230,243) trên ảnh (33,103,185) |
| 6 | COL-06 | ảnh nền (không phải token màu) | xem `IMG-01` | — | — |

**2.2 Hệ phân cấp chữ**

| STT | ID | Font (từ `pdffonts`) | Cỡ (bp) | Leading | Màu | Ghi chú đo | Nhãn |
|---|---|---|---|---|---|---|---|
| 1 | TYP-CHNUM | Source Sans Pro **Bold** | **30** | 34,5 (tới TYP-CHTITLE) | COL-01 | chuỗi "Chapter  1": text layer chứa **2 dấu cách** giữa "Chapter" và "1"; độ rộng ink+advance 133,1 bp | [EXACT] |
| 2 | TYP-CHTITLE | Source Sans Pro **Semibold** | **30** | — | COL-03 | "Quadratics" rộng 146,0 bp. Lưu ý: nhãn dùng Bold, tiêu đề dùng Semibold | [EXACT] |
| 3 | TYP-TAB | Source Sans Pro Semibold | **8,5** | — | COL-03 | chữ số "1" rộng 4,3 bp | [EXACT] |
| 4 | TYP-LOHEAD | Source Sans Pro **Bold** | **10,5** | — | COL-04 | "In this chapter you will learn how to:" rộng 171,6 bp | [EXACT] |
| 5 | TYP-BODY | Times New Roman MT Std (Regular) | **10** | **13,5** (1,35×) | COL-04 | mục tiêu 3 "solve quadratic equations, … in one unknown" rộng 291,5 bp. Căn trái, ragged-right | [EXACT] |
| 6 | TYP-MATH-I | Times New Roman MT Std **Italic** | 10 | — | COL-04 | biến toán trong văn bản: *a, b, c, x* | [EXACT] |
| 7 | TYP-MATH-OP | **Symbol** | 10 | — | COL-04 | dấu "+" trong đa thức (advance 5,4 bp ≈ 0,54 em) | [EXACT] |
| 8 | TYP-SUP | Times New Roman MT Std | **7** (0,7×) | — | COL-04 | số mũ nâng **3,7 bp** (0,37 em) so với baseline | [EXACT] |
| 9 | TYP-BULLET | glyph "■" khai báo là Source Sans Pro Regular 28 bp, advance 14,0 bp; ink chỉ **5,5 × 5,5 bp** | — | — | COL-01 | tái tạo bằng ô vuông vẽ tay `5,5 bp` thay vì glyph | [EXACT] hình học; cơ chế gốc [HYPOTHESIS] |
| 10 | TYP-MATH (display) | `[CHƯA XUẤT HIỆN Ở PHẦN 1]` | | | | | → WL-09 |
| 11 | TYP-SEC, TYP-CAP | `[CHƯA XUẤT HIỆN Ở PHẦN 1]` | | | | | → WL-08, WL-12 |

**2.3 Hệ nét & hình học**

| STT | ID | Thông số | Nhãn |
|---|---|---|---|
| 1 | STR-01 | Không có đường kẻ, viền, bo góc, nét đứt trên trang này; mọi hình là hình chữ nhật góc vuông, không viền (bán kính bo góc = 0) | [EXACT] |
| 2 | STR-02 | Tab số trang: hình chữ nhật đặc COL-01, kích thước **34,0 × 25,5 bp** tính cả bleed; phần nhìn thấy trong trim **25,5 × 25,5 bp = 9,0 × 9,0 mm** (hình vuông); mép trên trùng mép trên dải tối; mép phải kéo qua trim vào bleed | [EXACT] |
| 3 | STR-03 | Ô bullet: hình vuông đặc **5,5 × 5,5 bp**; mép trái cách trục căn trái **1,3 bp**; đáy cách baseline dòng đầu **0,4 bp** xuống dưới (đứng trên baseline); khoảng từ mép phải ô tới chữ = **7,2 bp** | [EXACT] |
| 4 | STR-04 | Padding trong dải tối: không có hộp, chữ đặt theo baseline (xem 1.4) | [EXACT] |

**2.4 Lớp ảnh (z-order từ dưới lên, theo thứ tự đối tượng trong PDF)**

| STT | ID | Thành phần | Thông số | Nhãn |
|---|---|---|---|---|
| 1 | IMG-01 | Ảnh nền cả trang | JPEG CMYK **2659 × 3332 px, 300 ppi** = 637,9 × 799,4 bp, phủ toàn MediaBox kể cả bleed. Cảnh: cầu vòm phát sáng ban đêm/chạng vạng, nửa dưới là mặt nước phản chiếu tối | [EXACT] |
| 2 | IMG-02 | Dải tối `CMP-03` | vector fill COL-02, x 0 → 637,8, y 386,9 → 488,3 (toạ độ PDF) | [EXACT] |
| 3 | IMG-03 | Tab `CMP-04` | vector fill COL-01 | [EXACT] |
| 4 | IMG-04 | Panel `CMP-05` | 6 ảnh ghép (4 mảnh 142 × 138 bp, 1 dải phải 71 × 173 bp, 1 dải đáy 567 × 35 bp), tất cả CMYK 300 ppi. Mỗi mảnh **trùng khít từng pixel với vùng ảnh nền cùng toạ độ**, đã pha trước lớp trắng ≈ 84%, **không làm mờ (blur)**. Trong panel vẫn thấy rõ vết vòm cầu mờ | [EXACT] ghép/trùng khít; α [ESTIMATED] |
| 5 | IMG-05 | Văn bản | trên cùng | [EXACT] |

→ **Triển khai tương đương**: vẽ IMG-01, phủ hình chữ nhật trắng `opacity=0.84` đúng vùng panel; không cần tái tạo 6 mảnh ảnh.

---

### Lớp 3 — Thành phần

**CMP-01 — Trang mở chương (tổ hợp)**
- *Cấu tạo trực quan:* IMG-01 phủ kín → dải tối COL-02 (có chữ) → panel mờ COL-05 (có danh sách mục tiêu) → tab COL-01 góc phải trên dải tối. Không có header, footer, đường kẻ, logo, số trang đáy.
- *Đánh số:* nhãn "Chapter N" (N chữ số Ả Rập, không dấu chấm, không số 0 đứng đầu); bộ đếm chương tăng liên tục. [EXACT cho "Chapter 1"]
- *Hành vi:* `\thispagestyle{empty}` kèm tab tự vẽ. Trang bắt buộc mở ở trang lẻ [HYPOTHESIS → WL-01]. Chiều cao dải tối cố định 101,4 bp khi tiêu đề 1 dòng; khi tiêu đề dài 2 dòng chưa biết [HYPOTHESIS → WL-04].
- *Triển khai:* lớp phủ TikZ `remember picture, overlay` neo ở `current page`; hoặc `eso-pic`/`atbegshi` (`\AddToShipoutPictureBG*`) để đặt ảnh nền cạnh tuyệt đối. Khai báo gốc theo trim, cộng bleed 3 mm khi xuất bản in.

**CMP-02 — Ảnh nền**: IMG-01. Tiêu chí: `\includegraphics` với `width=225mm,height=282mm` (cả bleed) hoặc crop về trim khi tắt bleed. Ảnh khác nhau mỗi chương [HYPOTHESIS → WL-05].

**CMP-03 — Dải tiêu đề tối**
- *Cấu tạo:* hình chữ nhật COL-02, ngang tràn, cao 101,4 bp; hai dòng chữ căn trái ở trục 20,0 mm: dòng 1 "Chapter 1" (TYP-CHNUM, COL-01), dòng 2 tiêu đề chương (TYP-CHTITLE, COL-03), baseline lần lượt cách đỉnh dải 49,5 bp và 84,0 bp (cách đáy dải 17,4 bp).
- *Hành vi:* tiêu đề 1 dòng, không xuống dòng, không gạch nối. Chưa biết neo trên hay neo dưới khi tiêu đề dài → WL-04.
- *Triển khai:* `\chapter` tự định nghĩa; hộp `\parbox`/`minipage` đặt bằng `\raisebox`, hoặc `tcolorbox` không viền cho 2 dòng; cần `\baselineskip=34.5bp` cho cặp 2 dòng.

**CMP-04 — Tab số trang**
- *Cấu tạo:* hình vuông COL-01 9,0 × 9,0 mm trong trim (rộng 12,0 mm tính cả bleed), đỉnh trùng đỉnh dải tối, mép phải trùng mép phải trim và kéo vào bleed. Chữ số TYP-TAB trắng.
- *Vị trí chữ số "1":* baseline cách đỉnh tab 16,0 bp (402,9−386,9); mép trái glyph cách mép trái tab 8,6 bp; mép phải cách mép trim 12,6 bp. Tâm glyph lệch **−2,0 bp** so với tâm phần tab nhìn thấy (tâm dọc lệch +0,5 bp xuống). Chưa kết luận quy tắc căn lề.  [EXACT số đo; quy tắc [HYPOTHESIS] → WL-03]
- *Hành vi:* tab chứa **số trang**; ở trang này số chương cũng bằng 1 nên chưa phân biệt được → WL-03.

**CMP-05 — Panel mục tiêu mờ**: hình chữ nhật trắng α 0,84 (COL-05) từ y 479,8 tới 652,0 bp (trim), ngang tràn. Chứa CMP-06.

**CMP-06 — Danh sách "In this chapter you will learn how to:"**
- *Cấu tạo:* heading TYP-LOHEAD (câu tiếng Anh cố định, kết thúc dấu hai chấm) + 6 mục bullet ô vuông STR-03; chữ TYP-BODY, ragged-right, hanging indent 14,0 bp.
- *Quy ước nội dung:* mỗi mục bắt đầu bằng động từ chữ thường; mục 1–5 **không dấu câu cuối**; **mục cuối kết thúc bằng dấu chấm** ("equations."). Không có gạch nối cuối dòng ở cả 9 dòng. Nội dung chương (en-GB: "recognise"). [EXACT]
- *Hành vi:* mục ngắt dòng tối đa 3 dòng trong mẫu (mục cuối 3 dòng); khoảng đệm giữa mục 1,4 bp (xem 1.4). Công thức chèn dòng nằm ngang trong câu (xem lớp 4).
- *Triển khai:* `enumitem`: `leftmargin=14bp, labelwidth=14bp, labelsep=0, itemsep=1.4bp, parsep=0, topsep=0`, nhãn `\textcolor{COL-01}{\rule{5.5bp}{5.5bp}}` có `\hspace{1.3bp}` bên trái; `\raggedright\hyphenpenalty=10000`.

**CMP-07 — Header/Footer (trang thường)**: **vắng mặt trên trang mở chương**. Nội dung và kiểu trang thường: `[CHƯA XUẤT HIỆN Ở PHẦN 1 — ĐƯA VÀO WATCHLIST]` → WL-02.

Các thành phần còn lại (hộp, bảng, hình, công thức hiển thị, bài tập…): `[CHƯA XUẤT HIỆN Ở PHẦN 1 — ĐƯA VÀO WATCHLIST]`.

---

### Lớp 4 — Vi chi tiết typography

| STT | Mục | Quy tắc | Nhãn |
|---|---|---|---|
| 1 | Toán inline | biến in nghiêng bằng font Times Italic; "+" lấy từ Symbol; khoảng trắng 2 bên "+" đo được 2,3–3,2 bp, tương đương medmuskip của TeX (4 mu = 2,2 bp ở 10 bp) | [EXACT] đo; ánh xạ TeX [ESTIMATED] |
| 2 | Số mũ | 7 bp (0,7×), nâng 3,7 bp; mũ nằm sát biến (kerning 0,4 bp) | [EXACT] |
| 3 | Khoảng cách giữa chữ thường và toán inline | khoảng ≈ 1 khoảng trắng chữ (2,5 bp) tới 4,2 bp; chưa đủ dữ liệu quy tắc | [ESTIMATED] mốc: khoảng trắng TNR 10 bp = 2,5 bp |
| 4 | Ligature "fi" | text layer cho "fi nd" (cặp `fi` tách) nghi ngờ dùng ligature ﬁ; render không lộ khoảng trống | [HYPOTHESIS] → WL-18 |
| 5 | Chuỗi hiệu chuẩn font thay thế (đo advance, bp) | "Quadratics" Semibold 30 bp = **146,0**; "Chapter  1" Bold 30 bp = **133,1**; "In this chapter you will learn how to:" Bold 10,5 bp = **171,6**; "solve quadratic equations, and quadratic inequalities, in one unknown" TNR 10 bp = **291,5**; "equations." TNR 10 bp = **44,7** | [EXACT] — dùng để so metric Source Sans 3 / TeX Gyre Termes |
| 6 | Dấu ngoặc/trích dẫn, ký hiệu kết thúc chứng minh, ngắt công thức dài | `[CHƯA XUẤT HIỆN Ở PHẦN 1]` | → WL-09, WL-10 |
| 7 | Định dạng liên kết/tham chiếu chéo | `[CHƯA XUẤT HIỆN Ở PHẦN 1]` | → WL-16 |

---

### Lớp 5 — Quy tắc ẩn & ngoại lệ phát hiện được

| STT | Quy tắc | Nhãn |
|---|---|---|
| 1 | Màu nhấn **chỉ một** (COL-01) dùng cho 3 vai trò: nhãn chương, tab, bullet. Chữ tiêu đề chương và số trong tab là trắng | [EXACT] |
| 2 | Nhãn "Chapter 1" dùng **Bold**, tiêu đề dùng **Semibold** (hai nét khác nhau cùng cỡ 30 bp) | [EXACT] |
| 3 | Tab số trang đóng vai trò folio; **không có số trang ở chân trang** trên trang mở chương | [EXACT] |
| 4 | Ảnh nền hiện lại **xuyên qua panel** (panel không che đặc) nên cần vẽ panel bằng lớp phủ trong suốt, không phải màu phẳng | [EXACT] |
| 5 | Dòng cuối của danh sách mục tiêu kết thúc dấu chấm, các dòng trước thì không | [EXACT] |
| 6 | Các lớp watermark Review Copy phải loại bỏ khỏi tái tạo | [EXACT] |

---

## C. Sổ cái Nhất quán — SCL v1

### C.1 Token & Component Registry

| STT | ID | Tên | Thông số cốt lõi đã chốt | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| 1 | GEO-01 | Khổ trang | Trim 219 × 276 mm; MediaBox/Bleed 225 × 282 mm; bleed 3 mm | [EXACT] | P1 |
| 2 | GEO-02 | Trục căn trái mở chương | 20,00 mm từ trim trái (56,70 bp) | [EXACT] | P1 |
| 3 | GEO-03 | Lề chữ trong panel (hang indent) | 14,0 bp; chữ bắt đầu ở 24,94 mm | [EXACT] | P1 |
| 4 | GEO-04 | Giới hạn phải chữ mục tiêu | ≈ 475,5 bp (167,7 mm) từ trim trái, ±1,3 bp | [ESTIMATED] | P1 |
| 5 | GEO-05 | Bố cục dọc opener | ảnh 0–133,49 mm; dải tối 133,49–169,26 mm; panel 169,26–230,01 mm; ảnh 230,01–276 mm | [EXACT] | P1 |
| 6 | SPC-01 | Leading thân | 13,5 bp (1,35 × 10 bp) | [EXACT] | P1 |
| 7 | SPC-02 | Khoảng cách mục danh sách | baseline pitch 14,9 bp = 13,5 + ~1,4 bp | [EXACT] đo; tách [ESTIMATED] | P1 |
| 8 | SPC-03 | Baseline dải tối | Chapter: +49,5 bp; Title: +34,5 bp tiếp theo; Title cách đáy dải 17,4 bp | [EXACT] | P1 |
| 9 | SPC-04 | Heading panel | baseline cách đỉnh panel 22,3 bp; cách mục 1: 19,5 bp; mục cuối cách đáy panel 15,3 bp | [EXACT] | P1 |
| 10 | COL-01 | Teal | `#187893` (24,120,147) | [EXACT] | P1 |
| 11 | COL-02 | Navy dải | `#001722` (0,23,34) | [EXACT] | P1 |
| 12 | COL-03 | Trắng | `#FFFFFF` | [EXACT] | P1 |
| 13 | COL-04 | Chữ thân | `#231F20` (35,31,32) | [EXACT] | P1 |
| 14 | COL-05 | Phủ panel | trắng α ≈ 0,84 (0,79–0,87) trên ảnh nền | [ESTIMATED] | P1 |
| 15 | TYP-CHNUM | Nhãn chương | Source Sans Pro Bold 30 bp, COL-01 | [EXACT] | P1 |
| 16 | TYP-CHTITLE | Tiêu đề chương | Source Sans Pro Semibold 30 bp, COL-03 | [EXACT] | P1 |
| 17 | TYP-TAB | Số trong tab | Source Sans Pro Semibold 8,5 bp, COL-03 | [EXACT] | P1 |
| 18 | TYP-LOHEAD | Heading mục tiêu | Source Sans Pro Bold 10,5 bp, COL-04 | [EXACT] | P1 |
| 19 | TYP-BODY | Chữ thân (mục tiêu) | Times New Roman MT Std 10 bp / 13,5 bp, ragged-right | [EXACT] | P1 |
| 20 | TYP-MATH-I / OP / SUP | Toán inline | Times Italic 10 bp; Symbol "+"; mũ 7 bp nâng 3,7 bp | [EXACT] | P1 |
| 21 | STR-02 | Tab | 9,0 × 9,0 mm trong trim (12,0 × 9,0 mm kể bleed), đỉnh = đỉnh dải, mép phải = mép trim | [EXACT] | P1 |
| 22 | STR-03 | Bullet | ô vuông 5,5 × 5,5 bp COL-01, lệch trái 1,3 bp, đứng trên baseline (−0,4 bp) | [EXACT] | P1 |
| 23 | IMG-01 | Ảnh nền | 2659 × 3332 px, 300 ppi, full bleed | [EXACT] | P1 |
| 24 | IMG-04 | Panel | = IMG-01 cùng toạ độ + COL-05, không blur | [EXACT]/[ESTIMATED] | P1 |
| 25 | CMP-01 | Trang mở chương | tổ hợp IMG-01 → CMP-03 → CMP-05 → CMP-04 → chữ; không header/footer | [EXACT] | P1 |
| 26 | CMP-03 | Dải tiêu đề | cao 101,4 bp (35,77 mm), tràn ngang, 2 dòng chữ căn trái | [EXACT] | P1 |
| 27 | CMP-04 | Tab số trang | xem STR-02; số trang (không phải số chương) | [EXACT] vị trí; ngữ nghĩa [HYPOTHESIS] | P1 |
| 28 | CMP-05 | Panel mờ | y 169,26–230,01 mm, tràn ngang | [EXACT] | P1 |
| 29 | CMP-06 | Danh sách mục tiêu | heading + 6 bullet; mục cuối có dấu chấm | [EXACT] | P1 |

### C.2 Global Rules

| STT | Quy tắc toàn cục đã chốt | Nhãn |
|---|---|---|
| 1 | Ngôn ngữ nội dung: **tiếng Anh Anh (en-GB)** ("recognise") | [EXACT] |
| 2 | Đơn vị chuẩn trong spec: **bp**; quy đổi mm = bp × 0,35278 | [EXACT] |
| 3 | Gốc toạ độ: góc trên-trái TrimBox, y hướng xuống; bleed 3 mm | [EXACT] |
| 4 | Số chương: chữ số Ả Rập, nhãn "Chapter N" | [EXACT] |
| 5 | Màu nhấn duy nhất COL-01 (teal); nền tối COL-02; chữ thân COL-04 | [EXACT] cho trang này |
| 6 | Font tiêu đề/nhãn: Source Sans Pro (Bold, Semibold, Regular); font thân: Times New Roman MT Std + Symbol | [EXACT] |
| 7 | Mọi hình trên trang opener góc vuông, không viền, không bóng | [EXACT] |
| 8 | Phong cách tổng thể: ảnh nền tràn trang + dải tối đặc + panel kính mờ; chữ phẳng, không trang trí | [EXACT] |
| 9 | Watermark "Review Copy" và dòng bản quyền Helvetica bị **loại khỏi mọi tái tạo** | [EXACT] |
| 10 | Tái tạo panel bằng lớp phủ trong suốt, không dùng màu phẳng | [EXACT] |

### C.3 Watchlist cho các phần sau

| STT | ID | Cần kiểm chứng | Gắn với |
|---|---|---|---|
| 1 | WL-01 | `oneside` hay `twoside`; tab và lề trên trang chẵn (có đảo bên trái không); chương luôn mở ở trang lẻ; trang trắng đệm ẩn header/footer | GEO-01, CMP-04 |
| 2 | WL-02 | Header/footer trang thường: nội dung, font, màu, vị trí folio, đường kẻ | CMP-07 |
| 3 | WL-03 | Tab: hiển thị số trang hay số chương (so Chapter 2); căn lề chữ số với 2 chữ số (hiện lệch −2,0 bp so với tâm phần nhìn thấy; trái 8,6 bp; phải 12,6 bp) | CMP-04 |
| 4 | WL-04 | Tiêu đề dài 2 dòng: dải tối đổi cao hay giữ 101,4 bp; neo trên/dưới; độ rộng tối đa; nhãn "Chapter 10+" | CMP-03 |
| 5 | WL-05 | COL-01/COL-02 có đổi theo chương/phần không; ảnh nền riêng từng chương; α panel có đổi theo ảnh không | COL-*, IMG-* |
| 6 | WL-06 | Giới hạn phải 475,5 bp có phải bề rộng cố định của panel; xem opener khác có mục dài hơn | GEO-04 |
| 7 | WL-07 | Lề trong/ngoài/trên/dưới trang thường, khối chữ, vùng ghi chú lề, số cột | GEO-* |
| 8 | WL-08 | Section/subsection: font, cỡ, màu, khoảng cách, đánh số "1.1" | TYP-SEC |
| 9 | WL-09 | Công thức hiển thị: `\abovedisplayskip`, đánh số, căn lề, font toán (TNR + Symbol: chọn Termes Math/STIX Two Math) | TYP-MATH |
| 10 | WL-10 | Hộp: ví dụ có lời giải, ghi nhớ, mẹo, lỗi thường gặp; ngắt trang; bộ đếm | CMP-* |
| 11 | WL-11 | Bài tập: nhãn "Exercise 1A", đánh số, nhóm câu hỏi, đáp án | §10 |
| 12 | WL-12 | Hình, đồ thị, bảng, caption; khoảng đệm quanh hình | §9 |
| 13 | WL-13 | Bộ đếm có reset theo chương hay liên tục | §15 |
| 14 | WL-14 | Frontmatter, Mục lục, số trang La Mã, leader chấm | §12 |
| 15 | WL-15 | Danh sách khác (enumerate, lồng nhau): có dùng cùng ô vuông COL-01 không | CMP-06 |
| 16 | WL-16 | Liên kết, tham chiếu chéo, màu/chữ | §14 |
| 17 | WL-17 | Heading "In this chapter you will learn how to:" có cố định cho mọi chương không; có khối "Before you start" ngay sau panel không | CMP-06 |
| 18 | WL-18 | Ligature "fi"; xác nhận bản Source Sans Pro vs Source Sans 3; so advance bằng chuỗi hiệu chuẩn (mục 4.5) | TYP-* |
| 19 | WL-19 | COL-04 là K100 CMYK hay RGB `#231F20`; hồ sơ màu in; toàn bộ sách có bleed hay chỉ file mẫu | COL-04 |

# MASTER SPEC — Physics for the IB Diploma · PHẦN 1/N: TOC (SCL v1)

## 0. Ground Truth & hiệu chuẩn

**Bằng chứng đọc từ file**
- `[EXACT]` File TOC có 3 trang. Producer là PDFium (bản in lại). Mỗi trang là **một ảnh JPEG 1569×2032 px**, đặt thụt 36 đơn vị so với trang PDF, kèm lớp chữ OCR.
- `[EXACT]` Font duy nhất `Untitled` là font của lớp OCR. Cỡ chữ của lớp này dao động ngay trong một dòng nên **không dùng làm số đo**. File không cho biết tên font, cỡ chữ hay màu vector.
- `[EXACT]` File sách đầy đủ trong `raw/` có khổ trang 1569×2032 và không có font ở trang 1–12 (chỉ kiểm metadata). Cỡ nén ảnh của 3 trang TOC (215K, 225K, 140K) trùng với trang PDF 4, 5, 6 của sách đầy đủ.

**Hệ đơn vị**
- `px`: pixel của ảnh gốc, gốc toạ độ ở góc trên trái. Số đo px là số đo trực tiếp, sai số ±2 px.
- **CAL-A** `[HYPOTHESIS]`: chiều rộng trang = 612 bp, nên **1 px = 0.39006 bp** và trang = 612 × 792.6 bp (215.9 × 279.6 mm). Mốc: tỷ lệ ảnh 0.7722 lệch 0.07% so với US Letter (0.7727). CAL-A cho nhịp mục lục 15.1 bp, gần mức dàn trang 15 pt.
- Khổ in thật chưa biết (WL-01). Nếu khổ khác, nhân mọi giá trị bp với `W_thật_bp / 612`.
- Giá trị bp, mm đều là `[ESTIMATED]` theo CAL-A. Trong LaTeX dùng `bp`, không dùng `pt`.

---

## A. Khung Master Spec (địa chỉ cố định cho Phần 1..N)

| Mục | Nhóm thành phần | Trạng thái sau Phần 1 |
|---|---|---|
| §1 | Geometry, lưới, nhịp dọc | Một phần |
| §2.1 | Token màu | Một phần |
| §2.2 | Token chữ | Một phần (phần TOC) |
| §2.3 | Token nét, hình học | Một phần |
| §3.1 | Frontmatter và ToC | **Đã có** |
| §3.2 | Header / Footer / Folio | Một phần |
| §3.3 | Trang mở chương | Chưa |
| §3.4 | Phân cấp tiêu đề trong thân bài | Chưa |
| §3.5 | Khối nội dung (định nghĩa, ví dụ, ghi chú…) | Chưa |
| §3.6 | Câu hỏi tự đánh giá, câu hỏi thi | Chưa |
| §3.7 | Công thức, ký hiệu, đơn vị | Chưa |
| §3.8 | Hình, đồ thị, ảnh, caption | Chưa |
| §3.9 | Bảng | Chưa |
| §3.10 | Danh sách | Chưa |
| §3.11 | Chú thích lề, cột phụ | Chưa |
| §3.12 | Backmatter (đáp án, glossary, index) | Chưa (mới có mục trong ToC) |
| §4 | Vi chi tiết typography | Một phần |
| §5 | Quy tắc ẩn, ngoại lệ | Một phần |
| §6 | Ánh xạ LaTeX (class, package, API) | Phác thảo |

---

## B. Giải phẫu Phần 1

## Lớp 1 — Khổ trang, lề, lưới, nhịp dọc (§1)

### 1.1 Hai mặt và lề ngang

| Đại lượng | px | bp | Trạng thái |
|---|---|---|---|
| Lề trong (inner) | 132–133 | 51.5 | px `[EXACT]` |
| Lề ngoài (outer) | 165–166 | 64.5 | px `[EXACT]` |
| Bề rộng khối trang (= chiều dài rule header) | 1270–1271 | 495.8 | px `[EXACT]` |
| Cột nhãn màu (từ mép trái khối) | 0 → 231 | 90.1 | px `[EXACT]` |
| Khe giữa nhãn và cột chữ | 29–30 | 11.5 | px `[EXACT]` |
| Gốc cột chữ (từ mép trái khối) | ≈260 | 101.4 | `[ESTIMATED]`, mốc: mép mực 425/391 |
| Mép phải số trang ToC (từ mép trái khối) | 1177–1178 | 459.5 | px `[EXACT]` |
| Khoảng từ số trang đến mép phải khối | 93 | 36.3 | px `[EXACT]` |
| Độ rộng dòng ToC (gốc cột chữ → mép phải số trang) | 918 | 358 | `[ESTIMATED]` |
| Độ rộng tối đa đoạn ghi chú | ≈1011 | 394.4 | `[ESTIMATED]`, dòng dài nhất quan sát |

- `twoside` `[ESTIMATED]`, độ chắc cao. Trang chứa folio `v`: rule chạy x = 132→1403. Trang `vi`: x = 166→1436. Hai lề đối xứng gương. Nhãn, chữ và số trang cũng dịch đúng 33 px.
- Kiểm chéo: 612 − 51.5 − 64.5 = 496 bp, khớp bề rộng rule.
- Không thấy vùng ghi chú lề trong ToC. Cột nhãn 90 bp nằm **bên trong** khối trang và luôn ở bên trái, không lật gương theo trang chẵn/lẻ `[EXACT]` (trong 3 trang).

### 1.2 Mốc dọc (đo từ mép trên trang)

| Mốc | px | bp |
|---|---|---|
| Baseline header | 130 | 50.7 |
| Rule header: mép trên → mép dưới | 137 → 143 | 53.4 → 55.8 |
| Đỉnh chữ hoa dòng đầu của trang tiếp theo | ≈180–182 | ≈70.5 |
| Baseline dòng đầu nếu là tiêu đề chương (trang vi) | 204 | 79.6 |
| Baseline dòng đầu nếu là tiêu đề nhóm L1 (trang v) | 208 | 81.1 |
| Trang mở: đáy ô vuông xám | 244 | 95.2 |
| Trang mở: baseline "Contents" | 227–228 | 88.7 |
| Trang mở: baseline "Introduction" | 327 | 127.5 |
| Trang mở: baseline "Core" | 397 | 154.9 |
| Trang mở: baseline "Chapter 1" | 450 | 175.5 |
| Baseline thấp nhất quan sát được (trang mở) | 1816 | 708 |

Các số px là `[EXACT]`. Lề dưới và `\textheight` là `[HYPOTHESIS]`: trên trang mở còn trống ≥ 210 px (≈82 bp) dưới nét thấp nhất (WL-03).

### 1.3 Nhịp dọc ToC (khoảng cách baseline → baseline)

| ID | Chuyển tiếp | px | bp | Giá trị đề xuất |
|---|---|---|---|---|
| VR-01 | Mục → mục, trang tiếp theo | 38–39 (TB 38.7) | 15.1 | 15 bp |
| VR-01b | Mục → mục, trang mở | 39–40 (TB 39.7) | 15.5 | 15.5 bp |
| VR-02 | Tiêu đề chương → mục đầu | bằng VR-01 / VR-01b | 15 / 15.5 | như trên |
| VR-03 | Mục cuối → tiêu đề chương kế | 51 (trang mở: 52–53) | 19.9 (20.7) | VR-01 + 5 bp |
| VR-04 | "Contents" → "Introduction" | 99–100 | 38.6–39 | 39 bp |
| VR-05 | "Introduction" → "Core" | 70 | 27.3 | 27 bp |
| VR-06 | "Core" → "Chapter 1" | 53 | 20.7 | 21 bp |
| VR-07 | "AHL" → "Chapter 9" | 51 | 19.9 | 20 bp |
| VR-08 | Mục cuối → nhóm "Options" | 108 | 42.1 | 42 bp |
| VR-09 | Mục cuối → "Answers, glossary and index" | 68 | 26.5 | 27 bp |
| VR-10 | Tiêu đề nhóm → dòng đầu ghi chú | 38–39 | 15 | 15 bp |
| VR-11 | Dòng ghi chú → dòng ghi chú | 31 | 12.1 | 12 bp |
| VR-12 | Ghi chú → "Chapter 13" | 51 | 19.9 | 20 bp |
| VR-13 | Giữa hai mục backmatter L1 (kể cả từ ghi chú sang) | 69 | 26.9 | 27 bp |
| VR-14 | Hai dòng trong một mục L1 bị ngắt | 46–47 | 18.1 | 18 bp |

- Các số px là `[EXACT]`.
- Trang mở giãn hơn trang tiếp theo khoảng 2.6%. Có thể do giãn dọc để lấp trang hoặc do style riêng `[HYPOTHESIS]` (WL-04).
- `\parskip` trong ToC = 0 và chỉ có khoảng cộng thêm theo cấp `[ESTIMATED]`, mốc VR-01/03.
- `\baselineskip` thân bài, `\parindent`, `\abovedisplayskip`, đệm caption, nhịp danh sách: `[CHƯA XUẤT HIỆN Ở PHẦN 1 — ĐƯA VÀO WATCHLIST]`.

### 1.4 Frontmatter và cấu trúc ToC (§3.1)

- Folio frontmatter là **La Mã thường** (`v`, `vi`). Folio mục lục thân sách là Ả Rập, bắt đầu từ 1 `[EXACT]`.
- Thứ tự `[EXACT]`:
  1. Introduction
  2. **Core**: Chapter 1–8
  3. **Additional higher level (AHL)**: Chapter 9–12
  4. **Options** (kèm ghi chú): Chapter 13–16 = Option A–D
  5. Appendix
  6. **Answers, glossary and index** (kèm ghi chú), rồi 5 mục L1
- Số chương liên tục 1→16, không reset theo nhóm. Số mục `C.s` reset theo chương `[EXACT]`.
- ToC chỉ sâu 2 cấp nội dung (chương, mục) cộng cấp nhóm `[EXACT]`.
- **Không có dot leader.** Số trang canh phải trên một trục cố định `[EXACT]`.
- Chapter 13–16 và Appendix **không có số trang** `[EXACT]`. Ghi chú trong ToC nói Options có trên website. Lý do Appendix thiếu số trang: `[HYPOTHESIS]`.
- Trang mở không có header, footer hay folio. Hai trang sau có header, không có footer `[EXACT]`.
- Trang trắng đệm và `cleardoublepage`: `[CHƯA XUẤT HIỆN Ở PHẦN 1 — ĐƯA VÀO WATCHLIST]`.

---

## Lớp 2 — Design tokens (§2)

### 2.1 Màu

HEX là trung vị pixel của vùng đặc trên JPEG, nên là `[ESTIMATED]` với sai số ±3 mỗi kênh. Không thấy biến thể pha nhạt nào trong Phần 1, do đó **mọi token đang là màu gốc 100%**, chưa có công thức `!x!white`.

| ID | HEX | RGB | Vai trò | Phạm vi | Tương phản trên trắng |
|---|---|---|---|---|---|
| COL-00 | #FFFFFF | 255,255,255 | Nền giấy, chữ trong nhãn Option | Toàn trang | — |
| COL-01 | #000000 | 0,0,0 | Chữ serif, folio ToC, chữ header italic | Mục, ghi chú | 21:1 |
| COL-02 | #6E6F73 | 110,111,115 | Xám cấu trúc | Ô vuông, "Contents", tiêu đề L1, rule, folio header | 5.02 |
| COL-03 | #67B52D | 103,181,45 | Chu kỳ 1 | Ch 1, 9, Appendix | 2.55 |
| COL-04 | #009A3C | 0,154,60 | Chu kỳ 2 | Ch 2, 10 | 3.69 |
| COL-05 | #009DB0 | 0,157,176 | Chu kỳ 3 | Ch 3, 11 | 3.26 |
| COL-06 | #005EB0 | 0,94,176 | Chu kỳ 4 | Ch 4, 12 | 6.51 |
| COL-07 | #615BA5 | 97,91,165 | Chu kỳ 5 | Ch 5, 13 (Option A) | 5.92 |
| COL-08 | #682B88 | 104,43,136 | Chu kỳ 6 | Ch 6, 14 (Option B) | 9.17 |
| COL-09 | #B10015 | 177,0,21 | Chu kỳ 7 | Ch 7, 15 (Option C) | 7.29 |
| COL-10 | #E95815 | 233,88,21 | Chu kỳ 8 | Ch 8, 16 (Option D) | 3.58 |
| COL-11 | #009EE7 | 0,158,231 | URL | Link trong ghi chú | 2.98 |

**RULE-COLOR** (khớp 17/17 đơn vị): `idx = ((n − 1) mod 8) + 1`, màu = `COL-(idx+2)`.
- `n` là số chương 1–16.
- Appendix tính là `n = 17`, nên `idx = 1`, ra COL-03.
- Phép khớp là `[EXACT]`. Việc Appendix được tính thành đơn vị thứ 17 là cách giải thích `[HYPOTHESIS]`.
- Introduction và các mục backmatter L1 dùng COL-02, không tham gia chu kỳ.

```latex
\definecolor{ibGray}{HTML}{6E6F73}
\definecolor{ibURL}{HTML}{009EE7}
\definecolor{ibC1}{HTML}{67B52D} \definecolor{ibC2}{HTML}{009A3C}
\definecolor{ibC3}{HTML}{009DB0} \definecolor{ibC4}{HTML}{005EB0}
\definecolor{ibC5}{HTML}{615BA5} \definecolor{ibC6}{HTML}{682B88}
\definecolor{ibC7}{HTML}{B10015} \definecolor{ibC8}{HTML}{E95815}
```

### 2.2 Chữ

**Nhận diện họ chữ** (bằng mắt, file không có metadata font):
- **FAM-SANS:** humanist sans dạng **Frutiger** `[ESTIMATED]`, mốc: hình chữ C, t, a, s ở cỡ lớn.
- **FAM-SERIF:** old-style lớp Garamond với **số lining**. Đặc trưng: W có hai nét giữa bắt chéo, gạch nối trong "self-assessment" xiên, số 4 có chân thò dưới thanh ngang. Tên chính xác là `[HYPOTHESIS]` (WL-02).

**Thay thế trong TeX Live** (đã kiểm có trên máy này): `Source Sans Pro` và `EB Garamond` (`Numbers=Lining`).
- Cột "Cỡ khớp rộng" là cỡ font **thay thế** cho cùng độ rộng dòng như bản gốc, tính từ bảng advance width, chưa tính kerning.
- Cột "Cỡ gốc" là cỡ danh định phỏng đoán của font gốc, theo tỷ lệ cap-height ≈ 0.70 em.
- Số trong EB Garamond (cap 0.65 em ≈ 17.6 px) thấp hơn bản gốc (19 px) khoảng 7%. x-height thì khớp (≈11 px).
- Tất cả cỡ chữ là `[ESTIMATED]`.

| ID | Font, kiểu, màu | Số đo gốc (px) | Cỡ gốc | Cỡ khớp rộng (font thay thế) | Leading |
|---|---|---|---|---|---|
| TYP-TOC-TITLE | Sans Bold, COL-02 | cap ≈45; "Contents" rộng 251 | ≈24 bp | SSP Bold 24.3 bp | — |
| TYP-TOC-L1 | Sans Bold, COL-02 | cap 26 | ≈14 bp | SSP Bold 14.3–15.1 bp (chốt 14.8) | 18 bp (VR-14) |
| TYP-TOC-CH | Sans Bold, màu chu kỳ | cap 22 | ≈12 bp | SSP Bold 12.6–13.0 bp (chốt 12.8) | 15 bp |
| TYP-TOC-SEC | Serif Regular, COL-01 | cao chữ số 19; x ≈11 | ≈11 bp | EBG 10.3–10.7 bp (chốt 10.5) | 15 / 15.5 bp |
| TYP-TOC-PG | Serif Regular, COL-01 | cao chữ số 19 | = SEC | EBG 10.5 bp | 15 bp |
| TYP-TOC-PG1 | Serif Regular, COL-01, cho dòng CH và L1 | cao 20; rộng ≈1.15 × PG | ≈12 bp | EBG 12 bp | theo dòng chủ |
| TYP-TOC-NOTE | Serif Regular, COL-01 | cỡ khớp 27.4 px | ≈11 bp | EBG 10.7 bp | **12 bp** (VR-11) |
| TYP-TAB | Sans Bold, COL-00 | cap 22 | ≈12 bp | SSP Bold 12.5 bp | — |
| TYP-HDR | Sans Light Italic, COL-01 | cap 18; "Contents" rộng 98 | ≈10 bp | SSP Light Italic 10.9 bp | — |
| TYP-HDR-FOLIO | Sans Bold, COL-02 | x-height 14; "v" rộng 15 | ≈11 bp | SSP Bold 11 bp | — |
| TYP-URL | Sans Regular, COL-11, không gạch chân | cùng baseline với serif | ≈10 bp | SSP Regular, chỉnh `Scale` để x-height = NOTE | theo dòng chủ |

`TYP-BODY`, `TYP-CH` (trang mở chương), `TYP-SEC`, `TYP-CAP`, `TYP-MATH`: `[CHƯA XUẤT HIỆN Ở PHẦN 1 — ĐƯA VÀO WATCHLIST]`.

### 2.3 Nét và hình học

| ID | Đối tượng | Thông số | Trạng thái |
|---|---|---|---|
| GEO-01 | Rule header | dày 6 px = 2.34 bp (đề xuất 2.35 bp), liền, đầu vuông, COL-02, dài 495.8 bp | px `[EXACT]` |
| GEO-02 | Nhãn màu chương | 231 × 67 px = 90.1 × 26.1 bp, góc vuông 0 pt, không viền, không bóng | px `[EXACT]` |
| GEO-03 | Ô vuông trang mở | 231 × 244 px = 90.1 × 95.2 bp, chạm mép trên trang | px `[EXACT]` |

Ô GEO-03 có tỷ lệ 231:244 nên **không phải hình vuông đều**. Phần bleed vượt mép giấy chưa biết (WL-05). Không thấy nét đứt, bo góc hay gradient trong Phần 1.

---

## Lớp 3 — Thành phần (§3.1, §3.2)

### CMP-01 · Khối mở ToC (GEO-03)
- **Cấu tạo:** khối đặc COL-02 tại x = 132→363 px, y = 0→244. Đáy khối thấp hơn baseline "Contents" 16 px (6.3 bp).
- **Đánh số:** không có.
- **Hành vi:** chỉ xuất hiện ở trang đầu ToC. Trang này là verso (theo vị trí các nhãn ở x = 165), nhưng khối bắt đầu ở x = 132, lệch trái 33 px so với cột nhãn `[EXACT]`. Có thể master trang mở không lật gương `[HYPOTHESIS]` (WL-06). Khi tái tạo, giữ toạ độ tuyệt đối.
- **LaTeX:** TikZ `remember picture, overlay` hoặc `eso-pic`, neo vào `current page.north west`, `xshift=51.5bp`.

### CMP-02 · Tiêu đề "Contents"
- **Cấu tạo:** TYP-TOC-TITLE, canh trái tại gốc cột chữ, không số, không rule.
- **Đánh số:** không.
- **Hành vi:** chỉ một lần. Các trang sau lặp chữ này ở header (CMP-11). Tiêu đề dài 2 dòng: chưa có mẫu.
- **LaTeX:** `\titleformat{name=\chapter,numberless}` cục bộ hoặc macro `\ibTOCtitle`; trang dùng `\thispagestyle{empty}`.

### CMP-03 · Tiêu đề nhóm L1
- **Mẫu:** `Core`, `Additional higher level (AHL)`, `Options`, `Answers, glossary and index`.
- **Cấu tạo:** TYP-TOC-L1, canh trái tại gốc cột chữ, không nhãn màu, không số trang.
- **Đánh số:** không. Viết hoa kiểu câu.
- **Hành vi:** khoảng trên và dưới theo VR-05..09. Khoảng trước nhóm không cố định (VR-08 = 42 bp, VR-09 = 27 bp), nên cần tham số riêng cho từng lần gọi. Quy tắc giữ nhóm đi cùng chương đầu là `[HYPOTHESIS]`: không mẫu nào bị tách trang.
- **LaTeX:** `\ibtocgroup[<before-skip>]{<title>}` ghi vào `.toc` bằng `\addtocontents`, kèm `\nopagebreak`.

### CMP-04 · Dòng chương
- **Cấu tạo:** chuỗi `Chapter N <Title>` trong TYP-TOC-CH, toàn bộ một màu chu kỳ. Số trang màu **đen**, serif (TYP-TOC-PG1), cùng baseline.
- **Đánh số:** chữ `Chapter` + một khoảng trắng + số Ả Rập + một khoảng trắng + tiêu đề. Không dấu chấm, không dấu hai chấm, không xuống dòng.
- **Hành vi:** thụt 0 so với gốc cột chữ; luôn đi cùng CMP-05 hoặc CMP-06. Tiêu đề dài nhất quan sát (Chapter 1) kết thúc ở x = 1051 px trên trang mở, còn cách vùng số trang ≈250 px. Quy tắc ngắt 2 dòng chưa có mẫu (WL-07). Khoảng trên theo VR-03.
- **LaTeX:** `titletoc` (`\titlecontents{chapter}`) hoặc tự định nghĩa `\l@chapter`. Khoá màu theo `\numexpr` từ số chương.

### CMP-05 · Nhãn màu chương
- **Cấu tạo:** GEO-02 cùng màu với dòng chương, **không có chữ**. Mép trái = mép trái khối trang. Mép phải cách cột chữ 11.5 bp.
- **Toạ độ dọc:** đỉnh = baseline chương − 24.5 px (**9.6 bp trên**, dao động −24 đến −25); đáy = baseline chương + 42.5 px (**16.6 bp dưới**) `[EXACT]` theo px. Nhãn phủ dòng chương và dòng mục đầu tiên.
- **Hành vi:** chiều cao **cố định**, không phụ thuộc số mục (Ch 4 có 5 mục, Ch 10 có 2 mục, nhãn bằng nhau). Nhãn không được làm đổi nhịp dòng. Không được tách khỏi dòng chương khi sang trang.
- **LaTeX:** `\llap{\smash{\textcolor{c}{\rule[-16.6bp]{90.1bp}{26.2bp}}}\kern11.5bp}`. Cách này ổn định hơn TikZ overlay vì không cần biên dịch hai lượt.

### CMP-06 · Nhãn Option
- **Cấu tạo:** hình học và toạ độ như CMP-05 (đỉnh 1047, baseline chương 1071, cao 67). Thêm chữ `Option A…D` TYP-TAB màu trắng, **canh giữa cả ngang lẫn dọc** trong nhãn.
- **Đánh số:** chữ cái hoa A–D, đếm độc lập, song song với số chương 13–16.
- **Hành vi:** chỉ cho chương tự chọn. Baseline chữ trong nhãn thấp hơn baseline tiêu đề chương ≈21 px (8 bp), tức không canh theo baseline tiêu đề.
- **LaTeX:** `\llap{\colorbox{c}{\parbox[c][26.2bp][c]{90.1bp}{\centering …}}}` với `\fboxsep=0pt`, hạ hộp xuống đáy −16.6 bp.

### CMP-07 · Dòng mục
- **Cấu tạo:** `C.s Title` trong TYP-TOC-SEC; số trang TYP-TOC-PG cùng baseline.
- **Đánh số:** `chương.mục`, không có dấu chấm cuối. Sau số là **một khoảng trắng từ thường**, không phải hộp số rộng cố định (tên mục sau "1.1" và "1.2" bắt đầu ở hai hoành độ khác nhau, lệch ≈3 px).
- **Hành vi:** thụt **0**, cùng mép trái với dòng chương. Hậu tố `(AHL)` là một phần tên mục. Mục Options và Appendix bỏ số trang. Mục dài 2 dòng: chưa có mẫu.
- **LaTeX:** `titletoc`; không dùng `\contentslabel` (hộp số rộng cố định) mà đặt `\thecontentslabel\space` trước tên; không dùng `\titlerule*` (dot leader), đẩy số trang bằng `\hfill`.

### CMP-08 · Đoạn ghi chú trong ToC
- **Cấu tạo:** TYP-TOC-NOTE, canh trái **ragged-right**, thụt đầu dòng 0, không nền, không khung. Có URL (CMP-14).
- **Đánh số:** không.
- **Hành vi:** đặt ngay dưới CMP-03 (VR-10). Được rộng hơn dòng ToC: tới ≈394 bp, lấn qua trục số trang 459.5 bp. Mẫu 1 dòng ("Available on the website…") không có dấu chấm sau URL. Mẫu 3 dòng có dấu chấm sau URL.
- **LaTeX:** `\parbox{394.4bp}{\raggedright\fontsize{10.7}{12}…}`.

### CMP-09 · Appendix (biến thể của CMP-04/07)
- **Cấu tạo:** tiêu đề `Appendix` trong TYP-TOC-CH màu COL-03, có CMP-05. Hai dòng con serif **không số**.
- **Đánh số:** không có số, chữ cái hay số trang.
- **Hành vi:** nhịp giống chương (VR-03, VR-02).
- **LaTeX:** biến thể có sao `\ibtocappendix`, màu lấy theo RULE-COLOR với n = 17.

### CMP-10 · Mục backmatter L1
- **Mẫu và trang:** Answers to the self-assessment questions in Chapters 1 to 12 (548); Answers to the examination questions… (561); Glossary (565); Acknowledgements (581); Index (583).
- **Cấu tạo:** TYP-TOC-L1 và TYP-TOC-PG1 (đen). Không nhãn màu.
- **Đánh số:** không.
- **Hành vi:** tiêu đề dài ngắt 2 dòng, **không thụt treo**, leading 18 bp, **số trang canh theo baseline dòng cuối** `[EXACT]`. Cả hai mẫu ngắt trước "Chapters 1 to 12". Ngắt tự động hay thủ công: `[HYPOTHESIS]`. Giữa các mục: VR-13.
- **LaTeX:** `\titlecontents` với độ rộng tiêu đề giới hạn (≈300 bp) và số trang đặt sau `\hfill` ở dòng cuối; cho phép `\\` thủ công.

### CMP-11 · Header chạy
- **Cấu tạo chuẩn:**
  - Recto: `[tiêu đề italic, mép phải trùng đầu phải rule] … [folio ngoài rule]`.
  - Verso: `[folio ngoài rule]`; Phần 1 chỉ có mẫu verso **không có chữ tiêu đề**.
- **Số đo (trang v):** chữ phải x = 1305→1402; rule kết thúc ở 1403; baseline 130 `[EXACT]`.
- **Đánh số:** theo CMP-13.
- **Hành vi bất thường** `[EXACT]`: trang v hiện **cả hai** bộ `v Contents` (trái: folio x = 74→89, chữ 134→232) **và** `Contents v` (phải). Ảnh gốc của PDF đã có hiện tượng này. Có thể là lỗi chồng master trang trái/phải `[HYPOTHESIS]`. Trang vi chỉ có folio trái, thiếu chữ "Contents". Quyết định đề xuất: dựng recto theo bộ bên phải, không nhân đôi; chốt sau WL-08.
- **LaTeX:** `fancyhdr` với `\fancyhead[RO]`, `\fancyhead[LE]`; folio treo bằng `\rlap` / `\llap`. Option `compat-source` nếu cần tái tạo cả lỗi.

### CMP-12 · Rule header
- **Cấu tạo:** GEO-01, rộng đúng bằng khối trang. Mép trên cách baseline header 7 px (2.7 bp).
- **Đánh số:** không.
- **Hành vi:** có trên mọi trang ToC trừ trang mở.
- **LaTeX:** `\renewcommand\headrule{{\color{ibGray}\hrule height 2.35bp}}`; chỉnh `\headrulewidth` và khoảng lệch đúng 2.7 bp.

### CMP-13 · Folio ở header
- **Cấu tạo:** TYP-HDR-FOLIO, nằm **ngoài** bề rộng rule, về phía lề ngoài.
- **Số đo:** mép mực ngoài cách mép giấy **107–108 px (≈42 bp)** ở cả `v` (phải: 1461/1569) và `vi` (trái: 107) `[EXACT]`. Khe tới đầu rule: 37 px (vi) và 43 px (v), vì mép trong của folio đổi theo độ rộng chữ. Như vậy folio **neo theo mép ngoài** `[ESTIMATED]`.
- **Đánh số:** La Mã thường.
- **Hành vi:** cùng baseline với chữ header. Không có folio ở chân trang.
- **LaTeX:** hộp rộng cố định ≈22.5 bp (= 64.5 − 42), canh về phía ngoài, đặt bằng `\fancyheadoffset` hoặc `\rlap{\hbox to 22.5bp{\hfil\thepage}}`.

### CMP-14 · URL
- **Cấu tạo:** `www.hodderplus.com/ibphysics`, sans, COL-11, không gạch chân, không khung, không `https://`.
- **Hành vi:** nằm trong dòng, không bị ngắt trong 2 mẫu. File mẫu không có hyperlink PDF còn hoạt động (không đọc được link annotation).
- **LaTeX:** `hyperref` (`hidelinks`) cùng `\urlstyle{sf}` và `\textcolor{ibURL}{…}`.

**Chưa xuất hiện** — hộp định nghĩa/ví dụ/bài tập, bảng, hình, đồ thị, công thức, danh sách, footer, trang mở chương: `[CHƯA XUẤT HIỆN Ở PHẦN 1 — ĐƯA VÀO WATCHLIST]`.

---

## Lớp 4 — Vi chi tiết typography (§4)

| ID | Chi tiết | Trạng thái |
|---|---|---|
| MIC-01 | Khoảng số bằng **en dash không khoảng trắng**: `1–12`, `13–16`. Tiêu đề L1 lại viết bằng chữ: `Chapters 1 to 12` | `[EXACT]` |
| MIC-02 | Apostrophe cong U+2019: `Newton’s` | `[ESTIMATED]`, mốc: hình dấu trên ảnh |
| MIC-03 | Viết hoa kiểu câu cho mọi tiêu đề. `Chapter`/`Chapters`, `Option A`, `Options` viết hoa khi là định danh | `[EXACT]` |
| MIC-04 | Chính tả Anh-Anh: Modelling, Travelling, behaviour, Fibre, Acknowledgements | `[EXACT]` |
| MIC-05 | Không có Oxford comma: "Work, energy and power"; "Answers, glossary and index" | `[EXACT]` |
| MIC-06 | Dấu `:` và `;` không có khoảng trắng phía trước | `[EXACT]` |
| MIC-07 | Số trang dùng chữ số lining, canh phải | `[EXACT]`. Tabular hay proportional: `[HYPOTHESIS]` |
| MIC-08 | Gạch nối xiên trong `self-assessment` (đặc trưng của font serif gốc) | `[EXACT]` |
| MIC-09 | Ligature (Th, fi, fl): chưa đủ độ phân giải để kết luận | `[HYPOTHESIS]` |

Dấu kết thúc chứng minh, ký hiệu toán, ngắt dòng công thức, tham chiếu chéo trong bài: `[CHƯA XUẤT HIỆN Ở PHẦN 1 — ĐƯA VÀO WATCHLIST]`.

---

## Lớp 5 — Quy tắc ẩn và ngoại lệ (§5)

1. **Chu kỳ 8 màu** (RULE-COLOR): chương 9 quay lại màu chương 1.
2. **Hai giọng chữ:** sans cho cấu trúc, nhãn và URL; serif cho dòng mục, ghi chú và **mọi số trang trong ToC**, kể cả số trang đứng cạnh tiêu đề sans.
3. **Màu chỉ áp lên tên chương và nhãn.** Số trang và dòng mục luôn đen.
4. **Một mép trái duy nhất** cho cả 4 cấp (title, L1, chương, mục). Phân cấp chỉ bằng font, cỡ, màu và nhịp dọc.
5. **Chiều cao nhãn cố định** bằng khoảng 2 dòng.
6. Trang mở ToC ẩn toàn bộ header, footer và folio.
7. Ngoại lệ cần quyết định: header kép trang v (CMP-11); verso thiếu chữ chạy (trang vi); khối mở lệch 33 px (CMP-01); nhịp trang mở giãn hơn (VR-01b).
8. **Mâu thuẫn folio:** ToC ghi `Introduction … vi`, nhưng chính trang ToC thứ ba mang folio `vi` `[EXACT]`. Vì vậy trang v là trang ToC thứ hai, trang mở suy ra là `iv` `[ESTIMATED]`. Nguyên nhân (lỗi in hay bản số hoá khác ấn bản) là `[HYPOTHESIS]` (WL-09).

---

## §6. Phác thảo ánh xạ LaTeX

- **Engine:** LuaLaTeX hoặc XeLaTeX. **Nền:** `book` (`twoside`).
- **Package:** `geometry`, `fontspec`, `xcolor`, `titlesec`, `titletoc`, `fancyhdr`, `tikz` hoặc `eso-pic`, `hyperref`.
- **Tham số hoá:** khai báo mọi kích thước theo một hệ số `\ibScale` (mặc định 1 = CAL-A) để đổi khổ mà không sửa từng số.

```latex
% PHÁC THẢO CHƯA BIÊN DỊCH THỬ; top/bottom sẽ chốt khi có trang thân bài
\geometry{paperwidth=612bp, paperheight=792.6bp,
          inner=51.5bp, outer=64.5bp, twoside}
\newlength\ibTabW    \setlength\ibTabW{90.1bp}
\newlength\ibTabGap  \setlength\ibTabGap{11.3bp}
\newlength\ibTextOff \setlength\ibTextOff{101.4bp}
\newlength\ibPageAxis\setlength\ibPageAxis{459.5bp}
\newcommand\ibCycle[1]{ibC\the\numexpr#1-8*((2*#1-9)/16)\relax}
```

Ghi chú về `\ibCycle`: `\numexpr` **làm tròn** khi chia, nên `(2n−9)/16` đóng vai trò phép chia lấy phần nguyên của `(n−1)/8`. Riêng macro này đã chạy thử bằng `pdflatex` với n = 1…17 và cho đúng chu kỳ C1…C8, C1…C8, C1. Các dòng còn lại của khối code chưa biên dịch.

---

## C. Structured Consistency Ledger — SCL v1

### C1. Token và Component Registry

| ID | Tên | Thông số đã chốt (bp theo CAL-A) | Trạng thái | Nguồn |
|---|---|---|---|---|
| CAL-A | Hiệu chuẩn | ảnh 1569×2032; 1 px = 0.39006 bp; 612×792.6 | HYPOTHESIS | P1 |
| PAGE-01 | Lề ngang | inner 51.5; outer 64.5; khối 495.8; twoside | ESTIMATED | P1 |
| PAGE-02 | Lưới ToC | nhãn 90.1 + khe 11.4; cột chữ +101.4; trục số trang +459.5; ghi chú ≤394.4 | ESTIMATED | P1 |
| PAGE-03 | Header dọc | baseline 50.7; rule 53.4–55.8; đỉnh chữ đầu ≈70.5 | ESTIMATED | P1 |
| VR | Nhịp ToC | mục 15 (trang mở 15.5); trước chương +5; L1 ngắt dòng 18; backmatter 27; ghi chú 12 | ESTIMATED | P1 |
| COL-01/02 | Đen / Xám | #000000 / #6E6F73 | ESTIMATED | P1 |
| COL-03..06 | Chu kỳ 1–4 | #67B52D #009A3C #009DB0 #005EB0 | ESTIMATED | P1 |
| COL-07..10 | Chu kỳ 5–8 | #615BA5 #682B88 #B10015 #E95815 | ESTIMATED | P1 |
| COL-11 | URL | #009EE7 | ESTIMATED | P1 |
| RULE-COLOR | Gán màu | ((n−1) mod 8)+1; Appendix = n17 | EXACT (khớp); HYPOTHESIS (n17) | P1 |
| FAM-SANS | Sans | dạng Frutiger → Source Sans Pro | ESTIMATED | P1 |
| FAM-SERIF | Serif | lớp Garamond, số lining → EB Garamond | HYPOTHESIS | P1 |
| TYP-TOC-TITLE | Contents | Sans B ≈24, xám | ESTIMATED | P1 |
| TYP-TOC-L1 | Nhóm/backmatter | Sans B ≈14 (SSP 14.8), xám | ESTIMATED | P1 |
| TYP-TOC-CH | Chương | Sans B ≈12 (SSP 12.8), màu chu kỳ | ESTIMATED | P1 |
| TYP-TOC-SEC/PG | Mục, số trang | Serif ≈11 (EBG 10.5), đen | ESTIMATED | P1 |
| TYP-TOC-PG1 | Số trang CH/L1 | Serif ≈12, đen | ESTIMATED | P1 |
| TYP-TOC-NOTE | Ghi chú | Serif ≈11 (EBG 10.7)/12 | ESTIMATED | P1 |
| TYP-TAB | Chữ nhãn | Sans B ≈12, trắng | ESTIMATED | P1 |
| TYP-HDR / FOLIO | Header | Sans Light It ≈10 đen / Sans B ≈11 xám | ESTIMATED | P1 |
| TYP-URL | URL | Sans R ≈10, COL-11 | ESTIMATED | P1 |
| GEO-01 | Rule header | 2.35, liền, xám, 495.8 | ESTIMATED | P1 |
| GEO-02 | Nhãn chương | 90.1×26.1; +9.6/−16.6 quanh baseline; góc 0 | ESTIMATED | P1 |
| GEO-03 | Khối mở | 90.1×95.2; x=51.5; sát mép trên; xám | ESTIMATED | P1 |
| CMP-01 | Khối mở ToC | dùng GEO-03, chỉ trang đầu | EXACT (vị trí px) | P1 |
| CMP-02 | Title ToC | không số, canh cột chữ | EXACT | P1 |
| CMP-03 | Nhóm L1 | không số trang, không nhãn | EXACT | P1 |
| CMP-04 | Dòng chương | `Chapter N Title`; số trang đen; không leader | EXACT | P1 |
| CMP-05 | Nhãn màu | cao cố định, phủ 2 dòng | EXACT | P1 |
| CMP-06 | Nhãn Option | `Option A–D` trắng, canh giữa | EXACT | P1 |
| CMP-07 | Dòng mục | `C.s Title`, thụt 0, 1 khoảng trắng | EXACT | P1 |
| CMP-08 | Ghi chú ToC | ragged-right, thụt 0 | EXACT | P1 |
| CMP-09 | Appendix | không số, không trang, màu COL-03 | EXACT | P1 |
| CMP-10 | Backmatter L1 | số trang ở baseline dòng cuối, không thụt treo | EXACT | P1 |
| CMP-11 | Header chạy | recto: chữ italic sát đầu rule + folio ngoài | HYPOTHESIS (verso) | P1 |
| CMP-12 | Rule header | GEO-01 | EXACT | P1 |
| CMP-13 | Folio header | La Mã; mép ngoài cách mép giấy ≈42 | ESTIMATED | P1 |
| CMP-14 | URL | không gạch chân | EXACT | P1 |

### C2. Global Rules

| ID | Quy tắc | Trạng thái |
|---|---|---|
| GR-01 | Tiếng Anh-Anh; tiêu đề viết hoa kiểu câu | EXACT |
| GR-02 | Chương Ả Rập liên tục 1–16; mục `C.s` reset theo chương | EXACT |
| GR-03 | Option A–D ánh xạ vào chương 13–16 | EXACT |
| GR-04 | Frontmatter La Mã thường; thân sách Ả Rập từ 1 | EXACT (theo folio và ToC) |
| GR-05 | Màu theo chương, chu kỳ 8 | EXACT trong ToC; thân bài HYPOTHESIS |
| GR-06 | Sans = cấu trúc; Serif = nội dung và số trang ToC | EXACT trong ToC |
| GR-07 | Phong cách phẳng: góc vuông, không bóng, không gradient | EXACT trong Phần 1 |
| GR-08 | Đơn vị đặc tả: px gốc, quy ra bp theo CAL-A | Quy ước |
| GR-09 | Phần sau đo trên ảnh gốc 1569 px, không đo trên bản in thụt 36 đơn vị | Quy ước |

### C3. Watchlist

| ID | Cần kiểm chứng | Dự kiến kiểm ở |
|---|---|---|
| WL-01 | Khổ in thật (CAL-A). Cần số đo sách in hoặc nguồn nhà xuất bản | Do người dùng cung cấp |
| WL-02 | Tên chính xác font serif, sans; ligature; số tabular hay proportional | Introduction, Chapter content |
| WL-03 | Lề trên/dưới, `\textheight`, footer | Chapter content |
| WL-04 | Lưới baseline thân bài (15 bp hay 12–13 bp); có giãn dọc không | Chapter content |
| WL-05 | Bleed của khối màu | Chapter page |
| WL-06 | Phần tử bleed hoặc cột nhãn có lật gương theo trang không | Chapter page, content |
| WL-07 | Tiêu đề chương hoặc mục dài 2 dòng | Mọi phần |
| WL-08 | Header chuẩn trang chẵn/lẻ; header kép trang v có lặp lại không; màu rule và folio ở thân bài | Introduction, content |
| WL-09 | Folio đầu của Introduction (ToC ghi vi) | **Introduction (Phần 2)** |
| WL-10 | RULE-COLOR trong thân chương; có tint `!x!white` không | Chapter page, content |
| WL-11 | Trang mở chương, `openright`/`openany`, trang trắng đệm | Chapter page |
| WL-12 | Style tiêu đề mục và tiểu mục; mục AHL có dấu hiệu riêng không | Chapter content |
| WL-13 | `\parindent`, `\parskip`, leading thân bài, số cột | Introduction, content |
| WL-14 | Hộp nội dung, icon, bộ đếm, khả năng ngắt trang | Chapter content |
| WL-15 | Công thức: font toán, đánh số, display skip, kiểu in đơn vị | Chapter content |
| WL-16 | Hình, đồ thị, bảng, caption, bộ đếm | Chapter content |
| WL-17 | Danh sách | Introduction, content |
| WL-18 | Lưới câu hỏi thi, đáp án | Examination questions, Answers |
| WL-19 | Glossary, Acknowledgements, Index: số cột, header | Các phần backmatter |
| WL-20 | Cấu trúc Appendix và vị trí của nó | Phần sau nếu có |

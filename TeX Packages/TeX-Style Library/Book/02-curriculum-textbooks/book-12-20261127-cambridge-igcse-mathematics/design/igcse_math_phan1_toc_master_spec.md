# Cambridge IGCSE Mathematics (Core & Extended) — PHẦN 1: MỤC LỤC (TOC, trang iii–v)

Master Spec + SCL v1 + Watchlist. Đích: bộ `.cls`/`.sty` LaTeX (XeLaTeX/LuaLaTeX).
Ground Truth: `pdfinfo`, `pdffonts`, tọa độ chữ/nét vẽ (pdfplumber), màu lấy mẫu từ render 300 dpi.
Đơn vị pt, tọa độ đo từ mép trên trái. 1 mm = 2.8346 pt.
Nhãn: `[EXACT]` / `[ESTIMATED]` / `[HYPOTHESIS]`.

---

## A. MASTER SPEC — KHUNG KIẾN TRÚC

| Mục | Nội dung | Trạng thái ở Phần 1 |
|---|---|---|
| M1 | Khổ trang, lề, lưới, nhịp dọc (`GEO-`) | Đã điền |
| M2 | Bảng màu (`COL-`) | Đã điền |
| M3 | Hệ chữ (`TYP-`) | Đã điền (cấp thuộc TOC) |
| M4 | Đường kẻ, nét, hình học (`RUL-`) | Đã điền |
| M5 | Tài sản đồ họa raster (`ART-`) | Đã điền |
| M6 | Page furniture: header, footer, folio (`CMP-01..03`) | Đã điền |
| M7 | Frontmatter / TOC / Backmatter (`CMP-04..10`, `BR-`) | Đã điền |
| M8 | Mở đầu chương, tiêu đề mục | Chưa xuất hiện (WL) |
| M9 | Hộp nội dung: định nghĩa, ví dụ, worked example, exercise, tip, note | Chưa xuất hiện (WL) |
| M10 | Công thức, ký hiệu toán | Chỉ có `x²` trong TOC |
| M11 | Hình, bảng, đồ thị, caption | Chưa xuất hiện (WL) |
| M12 | Danh sách, bộ đếm | Chưa xuất hiện (WL) |
| M13 | Exam practice, review, summary | Chỉ có dòng TOC |
| M14 | Answers, Glossary, Index | Chỉ có dòng TOC |
| M15 | Vi chi tiết typography | Đã điền một phần |
| M16 | Quy tắc ẩn và ngoại lệ | Đã điền |

---

## B. GIẢI PHẪU CHI TIẾT PHẦN 1

### Lớp 1 — Khổ trang, lề, hệ lưới, nhịp dọc

**Khổ trang**
- `637.795 × 799.37 pt` = **225 × 282 mm** `[EXACT]`, tỷ lệ 0.7979.
- Có bleed: ảnh nền tràn −1.1 đến −1.35 pt ngoài trim.

**Chế độ mặt trang**
- `[EXACT]` Hai mặt đối xứng (`twoside`): trang iii và v là recto (folio mép phải), trang iv là verso (folio mép trái).
- `[HYPOTHESIS]` TOC bắt đầu ở recto (`openright`) — WL-01.

**Đánh số trang**
- La Mã thường `iii, iv, v`, nối tiếp từ i–ii ngoài mẫu.
- **Không có số trang nào trong TOC**: không dấu chấm dẫn, không cột folio. Không có liên kết/bookmark (`annots = 0`).

**Lề và khung nội dung**

| Đại lượng | Recto (iii, v) | Verso (iv) |
|---|---|---|
| Lề trong | `53.90 pt` (19.01 mm) | `53.90 pt` |
| Lề ngoài | `48.19 pt` (17.00 mm) | `48.19 pt` |
| Mép trái khối chữ TOC | `128.98` (iii), `128.50` (v) | `122.83` |
| Mép phải khối (đầu mút phải rule Unit) | `589.60` | `583.90` |

- Mép trái khối chữ = lề trái + **75 pt** (26.5 mm) `[EXACT]`: 53.90 + 75.08 = 128.98 (recto); 48.19 + 74.64 = 122.83 (verso).
- Mép phải khối = đúng lề phải trang.
- Lề dưới tới rule chân trang: 41.07 pt (14.49 mm).
- Dòng đầu trang iv, v có cap-top ≈ 71.5 pt, cách đáy ảnh header khoảng 2.6 pt `[ESTIMATED]`.

**Hai cột (trong khối Unit)**
- Bước cột `237.64 pt` (83.83 mm) `[EXACT]`. Cột 2 bắt đầu tại 366.61 (recto) / 360.47 (verso).
- Bề rộng cột `≈ 205 pt` (72.3 mm) `[ESTIMATED]`; cận dưới đo được 204.95 pt (dòng "Chapter 20: … distribution", trang iv). Cận dưới ở trang iii: 199.11 pt.
- Nhiều điểm ngắt dòng không phải ngắt tham lam (dòng 21.7 dừng ở 163 pt dù từ "by" vẫn vừa) → ngắt cưỡng bức (BR-07).

**Nhịp dọc (baseline-tới-baseline)**

| Quan hệ | Giá trị |
|---|---|
| Leading mục, trang iii | `11.00` |
| Leading mục, trang iv và mục phụ trang v | `12.00` |
| Chapter-head sau dòng cuối chapter trước | `16.67` (cả hai trang) |
| Unit label → baseline chapter đầu | `17.3 ± 0.35` (ngoại lệ 16.66 ở Unit 5) |
| Dòng cuối cột cao nhất → Unit label kế | `20.2` (đo 20.23, 20.19, 20.23, 20.22) |
| "Contents" → Introduction | `16.67` |
| Introduction → Acknowledgements | `13.83` |
| Acknowledgements → Unit 1 | `18.61` |
| Cột cao nhất Unit 3 → "Examination practice (1–3)" | `24.09` |
| Trang v: mục đậm → mục đậm | `16.67` |
| Trang v: mục đậm → mục phụ đầu; mục phụ → mục phụ | `12.00` |
| Trang v: mục phụ cuối → mục đậm kế | `16.67` |

- Không có `\parskip`/`\parindent` (mỗi mục là một đoạn riêng).
- Không có công thức hiển thị, hình, bảng, caption, `enumitem` → `[CHƯA XUẤT HIỆN Ở PHẦN 1 — ĐƯA VÀO WATCHLIST]`.

**Hanging indent**
- Chương 1–9: tiêu đề mục bắt đầu **+21.0 pt** so với số mục; dòng tiếp theo cùng +21.0.
- Chương ≥ 10: **+26.0 pt**.
- Dòng tiếp theo của tiêu đề chương (`Chapter N:`) **không thụt**: về x_trái.
- Mục phụ trang v: thụt **+22.0 pt** so với mục đậm.

**Frontmatter / Backmatter**
- Trang iii: "Contents", Introduction, Acknowledgements, Unit 1–3, Examination practice (Units 1–3).
- Trang iv: Unit 4–6.
- Trang v: Examination practice (Units 4–6), Exercise Answers, Supplementary materials (4 mục phụ), Glossary, Index. Phần còn lại để trống, không có nhãn "blank".

### Lớp 2 — Design Tokens

**Bảng màu** — CMYK lấy từ operator vẽ `[EXACT]`; RGB từ render PDFium, chỉ để tham chiếu màn hình. Không có tint pha (`!x!white`): tất cả là mực đặc.

| ID | Vai trò | CMYK (%) | RGB render |
|---|---|---|---|
| `COL-01` | Chữ thường, "Contents", chân trang | K 100 (`0,0,0,1`) | `#231F20` |
| `COL-02` | Unit 1 (nhãn + rule) | `43,95,0,0` | `#9A1F94` |
| `COL-03` | Unit 2 | `56,0,100,27` | `#559821` |
| `COL-04` | Unit 3 | `0,95,100,29` | `#B31C18` |
| `COL-05` | Unit 4 | `67,41,0,0` | `#5E83CB` |
| `COL-06` | Unit 5 | `0,74,100,0` | `#F2541B` |
| `COL-07` | Unit 6 | `75,0,60,55` | `#216044` |
| `COL-08` | Chapter A (n mod 4 = 1) | `100,0,45,32` | `#007978` |
| `COL-09` | Chapter B (n mod 4 = 2) | `69,100,0,2` | `#67218D` |
| `COL-10` | Chapter C (n mod 4 = 3) | `0,47,100,8` | `#E58310` |
| `COL-11` | Chapter D (n mod 4 = 0) | `0,100,51,20` | `#C40B46` |
| `COL-12` | Rule chân trang | `50,31,100,25` | `#687720` |
| `COL-13` | Nền trang | trắng | `#FFFFFF` |

- Màu chapter theo chu kỳ 4: `[COL-08, COL-09, COL-10, COL-11][(n−1) mod 4]`, liên tục qua các Unit (đã kiểm cả 24 chapter).
- Màu chapter chỉ tô dòng `Chapter N: …`; dòng mục luôn `COL-01`.
- Màu Unit độc lập với màu chapter.
- Màu raster header/corner thuộc `ART-*`.

**Hệ chữ** — Dax (Bold, Medium, Black, Italic) và Formata-Regular (chân trang) `[EXACT]`, đều thương mại. Chữ đứng, sentence case, tracking mặc định.

| ID | Dùng cho | Font / cỡ | Leading | Màu | Ghi chú |
|---|---|---|---|---|---|
| `TYP-TTL` | "Contents" (chỉ trang iii) | Dax-Bold **24 pt** | n/a | `COL-01` | Baseline 120.49; rộng 92.69 |
| `TYP-FRONT` | Introduction, Acknowledgements | Dax-Medium **9 pt** | pitch 13.83 | `COL-01` | Không số trang |
| `TYP-UNIT` | "Unit N" | Dax-Black **11 pt** | n/a | `COL-02..07` | "Unit 1" rộng 31.24 pt |
| `TYP-CHAP` | "Chapter N:␣␣Title" | Dax-Bold **9 pt** | 11 (iii) / 12 (iv) | `COL-08..11` | Thường 2 dấu cách sau dấu hai chấm (4.83 pt = 2 × 2.41); xem Lớp 4 |
| `TYP-SEC` | "N.M␣Title" | Dax-Medium **9 pt** | 11 / 12 | `COL-01` | |
| `TYP-BM` | Mục đậm trang v | Dax-Bold **9 pt** | pitch 16.67 | `COL-01` | |
| `TYP-BMSUB` | Mục phụ trang v | Dax-Medium **9 pt** | 12 | `COL-01` | Thụt 22.0 |
| `TYP-SUP` | Số mũ trong "x²" | Dax-Medium **5.25 pt** (0.583 × 9) | n/a | `COL-01` | Nâng **2.99 pt** (0.332 em); `x` là Dax-Italic 9 pt |
| `TYP-FOOT` | Nhãn "Contents" | Formata-Regular **9 pt** | n/a | `COL-01` | Baseline 777.13 |
| `TYP-FOLIO` | Số trang | Formata-Regular **11 pt**, La Mã thường | n/a | `COL-01` | Baseline 778.72 |

**Hệ nét và hình học**

| ID | Mô tả |
|---|---|
| `RUL-UNIT` | Dày **2.0 pt**, liền, cùng token màu với nhãn Unit. Tâm nét nằm trên baseline nhãn 1.0 pt (cạnh dưới nét trùng baseline). Bắt đầu tại x_phải_nhãn + 5.08 pt, kết thúc tại lề phải khối (589.60 recto / 583.90 verso). Không bo góc. |
| `RUL-FOOT` | Dày **0.5 pt**, liền, `COL-12`, y = 758.3. Recto: x 53.9 → 637.8 (bleed phải). Verso: x 0 → 583.9 (bleed trái). Đối xứng gương. |
| Khung, bo góc | `[CHƯA XUẤT HIỆN Ở PHẦN 1 — ĐƯA VÀO WATCHLIST]` |

### Lớp 3 — Thành phần

**`CMP-01` Header trang trí (raster)**
- Cấu tạo: mạng spirograph olive nhạt, mờ dần về trắng ở đáy.
  - Trang iii: `ART-H1`, 639.2 × 137.1 pt, y từ −1.1 đến 136.0.
  - Trang iv, v: `ART-H2`, 639.2 × 70.0 pt, y từ −1.1 đến 68.9.
  - Trang v thêm `ART-HL`: dải 17.5 × 69.1 pt ở góc trên trái, từ (−0.27, −0.25).
- Tông lấy mẫu: `#E6E6D2` → `#D7D8B8` (giữa) → `#A1A666` (nét đậm góc phải trên).
- Hành vi: nằm phía sau chữ; header không có chữ nhìn thấy (Lớp 5).
- Triển khai: `pdfimages -all` để trích; TikZ `remember picture, overlay` hoặc `eso-pic`, chọn biến thể theo trang. Chưa xác minh alpha (WL-12).

**`CMP-02` Chân trang**
- Cấu tạo: `RUL-FOOT`, nhãn "Contents", folio, ảnh góc `ART-C` (82.0 × 43.0 pt, y 757.4 → 800.4; `[ESTIMATED]` là cùng một ảnh lật gương) ở **góc ngoài-dưới**: x 555.93 → 637.89 (recto), −0.12 → 81.87 (verso).
- Recto: folio canh phải tại **589.61** (đúng lề ngoài); mép phải nhãn "Contents" cố định tại **556.23** (cách mép phải folio 33.38).
- Verso: folio canh trái tại **48.19**; nhãn bắt đầu tại **79.94** (cách mép trái folio 31.75).
- Chữ nằm **trên** ảnh góc.
- Baseline nhãn cách rule 18.83 pt; baseline folio cách rule 20.42 pt.
- Triển khai: `fancyhdr` + `\ifodd\c@page`, `\pagenumbering{roman}`, TikZ cho rule bleed và ảnh góc.

**`CMP-03` Tiêu đề "Contents"**
- Chỉ trang iii; x = 128.98; `TYP-TTL`; trên nền `ART-H1`. Không lặp ở trang iv, v.

**`CMP-04` Mục frontmatter**
- "Introduction", "Acknowledgements": `TYP-FRONT`, x = 128.98, không số trang, không đậm.

**`CMP-05` Dải Unit**
- "Unit N" (`TYP-UNIT`) + `RUL-UNIT` cùng token màu.
- Bắt đầu giữa trang, không ngắt trang. Mỗi trang chứa trọn 3 Unit.

**`CMP-06` Dòng đầu chapter**
- Khuôn: `Chapter␣N:␣␣Title`, toàn dòng `TYP-CHAP`, màu chu kỳ 4.
- Tiêu đề dài ngắt dòng; dòng tiếp về x_trái, không thụt.

**`CMP-07` Dòng mục**
- Khuôn: `N.M` + tab + `Title`; tab đến +21.0 hoặc +26.0.
- Dòng tiếp thụt đúng vị trí tiêu đề (hanging indent).

**`CMP-08` Khối Unit hai cột**
- Mỗi Unit 4 chapter, điền theo cột (trái trước).
  - Unit 1, 2, 4, 5, 6: cột trái = 2 chapter đầu, cột phải = 2 chapter sau.
  - Unit 3: chapter 11 **tách giữa 11.2 | 11.3**, không có chữ "continued". `[HYPOTHESIS]` cân bằng tự động (WL-10).
- Chiều cao khối = cột cao hơn.
- Triển khai: hai `minipage` (~205 pt, cách nhau 237.64 pt) hoặc `paracol` với gán cột thủ công. Không dùng `multicol` cân bằng tự động (không tái tạo được cột lệch của Unit 1, 2, 4–6).

**`CMP-09` Dòng "Examination practice: structured questions for Units 1–3"**
- Trang iii: `TYP-SEC` (Dax-Medium, không đậm), x = 128.98, dưới Unit 3, cách 24.09 pt.

**`CMP-10` Danh sách backmatter**
- Trang v: "Examination practice: structured questions for Units 4–6", "Exercise Answers", "Supplementary materials", "Glossary", "Index" ở `TYP-BM`; 4 mục phụ (Coverage grid, Calculator support, Core revision worksheets and answers, Extended revision worksheets and answers) ở `TYP-BMSUB`.
- Trong dòng Examination practice trang v, "4–6" là **Dax-Medium (không đậm)** giữa dòng Bold.

### Lớp 4 — Vi chi tiết typography

- Dấu nháy `’` (U+2019): "Pythagoras’ theorem" `[EXACT]`.
- Dấu gạch en `–` (U+2013), không dấu cách: "1–3", "4–6".
- Dấu độ sát số, không dấu cách: "90° and 180°".
- Ligature `ﬁ` (U+FB01) trong "coefﬁcient".
- Số mũ: xem `TYP-SUP`.
- Không dấu chấm cuối ở bất kỳ mục TOC nào.
- Khoảng trắng sau `Chapter N:` đo từ trích xuất chữ: thường **2 dấu cách**; Chapter 6 có **3**; Chapter 8 có **1** `[ESTIMATED: có thể là hiện tượng trích xuất, cần đối chiếu bằng khoảng cách glyph ở WL]`.

### Lớp 5 — Quy tắc ẩn và ngoại lệ

- Trang iv, v có ký tự khoảng trắng ẩn cỡ 12 pt và 9 pt (Formata) tại y ≈ 36.9 / 39.2: x = 48.19 (iv), x = 584.35 (v). Vết còn lại của running head ẩn: header không có chữ nhìn thấy.
- Sai lệch vi mô, **không mô phỏng**:
  - Nhãn "Unit 4" lệch +0.48 pt so với chapter bên dưới.
  - Rule Unit 1 bắt đầu cách nhãn 4.18 pt (các rule khác 5.05–5.08).
  - Cột phải Unit 3 bắt đầu tại 366.99 (thay vì 366.61).
  - Baseline hai cột trang iii lệch nhau ±0.22–0.39 pt.
  - Trang v: mép trái 128.50 (thay vì 128.98).
- "Examination practice" đậm ở trang v nhưng không đậm ở trang iii.
- "Examination practice (Units 4–6)" bị đẩy sang trang v dù trang iv còn trống ~80 pt.

---

## C. SỔ CÁI NHẤT QUÁN (SCL v1)

### C.1 Token & Component Registry

| ID | Tên | Thông số cốt lõi đã chốt | Trạng thái | Nguồn |
|---|---|---|---|---|
| GEO-01 | Khổ trang | 225×282 mm (637.795×799.37 pt); bleed ~1.2 pt | EXACT | p.iii–v |
| GEO-02 | Lề | in 53.90 / out 48.19 pt; khối TOC = lề trái + 75 pt | EXACT | p.iii–v |
| GEO-03 | Cột | pitch 237.64 pt; rộng ≈205 pt | EXACT / EST | p.iii–iv |
| GEO-04 | Hanging | +21.0 (ch 1–9), +26.0 (ch ≥10), +22.0 (mục phụ trang v) | EXACT | p.iii–v |
| GEO-05 | Nhịp dọc | leading 11 (iii) / 12 (iv, v mục phụ); chapter-head 16.67; Unit gap 20.2 | EXACT | p.iii–v |
| GEO-06 | Lề dưới | rule chân trang y=758.3; lề đáy 41.07 pt | EXACT | p.iii–v |
| COL-01 | Chữ | K100 (`#231F20`) | EXACT | p.iii–v |
| COL-02…07 | Unit 1…6 | `43,95,0,0` / `56,0,100,27` / `0,95,100,29` / `67,41,0,0` / `0,74,100,0` / `75,0,60,55` | EXACT | p.iii–iv |
| COL-08…11 | Chapter A…D | `100,0,45,32` / `69,100,0,2` / `0,47,100,8` / `0,100,51,20`; chu kỳ `(n−1) mod 4` | EXACT | p.iii–iv |
| COL-12 | Rule chân trang | `50,31,100,25` | EXACT | p.iii–v |
| TYP-TTL | "Contents" | Dax-Bold 24 pt | EXACT | p.iii |
| TYP-UNIT | Nhãn Unit | Dax-Black 11 pt | EXACT | p.iii–iv |
| TYP-CHAP | Chapter | Dax-Bold 9 pt, màu COL-08..11 | EXACT | p.iii–iv |
| TYP-SEC | Mục | Dax-Medium 9 pt | EXACT | p.iii–iv |
| TYP-BM / BMSUB | Backmatter | Dax-Bold 9 / Dax-Medium 9, thụt 22.0 | EXACT | p.v |
| TYP-SUP | Số mũ | 5.25 pt, nâng 2.99 pt | EXACT | p.iv |
| TYP-FOOT / FOLIO | Chân trang | Formata-Regular 9 / 11 pt | EXACT | p.iii–v |
| RUL-UNIT | Rule Unit | 2.0 pt, tâm = baseline nhãn − 1.0; bắt đầu = x_phải_nhãn + 5.08 | EXACT | p.iii–iv |
| RUL-FOOT | Rule chân trang | 0.5 pt, `COL-12`, gương: recto 53.9→637.8, verso 0→583.9 | EXACT | p.iii–v |
| ART-H1 / H2 / HL / C | Header, strip, corner | 639.2×137.1 / 639.2×70.0 / 17.5×69.1 / 82.0×43.0 pt, raster | EXACT; alpha HYPOTHESIS | p.iii–v |
| CMP-01…10 | Xem Lớp 3 | | EXACT / EST | p.iii–v |

### C.2 Global Rules

| ID | Quy tắc |
|---|---|
| BR-01 | Ngôn ngữ tiếng Anh, sentence case, không số trang trong TOC |
| BR-02 | Đánh số: Unit 1–6; Chapter 1–24 liên tục xuyên Unit; mục `N.M` reset theo chapter; không có "Part" |
| BR-03 | Cấu trúc: 6 Unit × 4 chapter (Unit N: chapter 4N−3…4N); 24 chapter, 108 mục (số mục từng chapter: 7,5,6,3,6,4,3,5,3,2,4,5,5,8,8,1,3,6,5,2,7,3,5,2) |
| BR-04 | Màu chapter theo `(n−1) mod 4`; màu Unit theo số Unit; hai hệ độc lập |
| BR-05 | Chân trang đối xứng gương; folio ở mép ngoài; ảnh góc ở góc ngoài-dưới |
| BR-06 | Mỗi trang TOC chứa trọn Unit (iii: 1–3, iv: 4–6); chapter không tách trang |
| BR-07 | Ngắt dòng mục là cưỡng bức theo bản mẫu, không tham lam; cột Unit gán thủ công |
| BR-08 | Đơn vị pt (quy đổi mm khi cần); màu nguồn CMYK, RGB chỉ để xem màn hình |
| BR-09 | Dax / Formata là font thương mại; cần bản có giấy phép hoặc font thay thế (WL-13) |

### C.3 Watchlist

| ID | Câu hỏi cần kiểm chứng ở Phần 2..N |
|---|---|
| WL-01 | `oneside` hay `twoside`, `openright` thực sự? Cần trang chẵn khác và trang trắng đệm |
| WL-02 | Lề thân sách so với khung TOC; lề trên/dưới/trong/ngoài, `\parindent`, `\parskip`, `\baselineskip` |
| WL-03 | Tiêu đề chương mở đầu: kiểu, cỡ, màu theo chu kỳ 4, có dùng ảnh header spirograph không |
| WL-04 | Hộp nội dung: định nghĩa, ví dụ, worked example, exercise, tip, note (khung, nền, bo góc, ngắt trang) |
| WL-05 | Hệ đếm: Exercise, Example, Figure, Table, Worked example; reset theo chương hay liên tục |
| WL-06 | Running header trang thân sách (ký tự ẩn ở p.iv–v gợi ý có header) |
| WL-07 | Chân trang thân sách: folio Ả Rập có cùng Formata 11 pt không; nhãn là gì |
| WL-08 | Công thức: font toán, khoảng cách quanh display math, ký hiệu số mũ |
| WL-09 | Hình/bảng/đồ thị: caption, màu trục, độ dày nét |
| WL-10 | Quy tắc ngắt cột Unit 3 (cân bằng tự động hay thủ công) |
| WL-11 | Examination practice: vì sao đậm ở trang v, không đậm ở trang iii; vì sao tràn sang trang v |
| WL-12 | Ảnh header/corner: có kênh alpha/soft-mask không; có lật gương thật hay là ảnh riêng |
| WL-13 | Phương án thay thế Dax/Formata nếu không có bản quyền |
| WL-14 | Dấu kết thúc chứng minh, dấu ngoặc, dấu trích dẫn, định dạng tham chiếu chéo |
| WL-15 | Index, Glossary, Answers: bố cục cột, thụt, leader |

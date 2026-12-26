# Cambridge IGCSE Mathematics Core & Extended Coursebook — MASTER BLUEPRINT (Pha 3A / 3B)

Hợp nhất Phần 1–5: TOC (iii–v) · Introduction (vi–vii) · Acknowledgements (viii) · Chapter page (p.1, p.22) · Chapter content (p.2–18) · Chapter summary (p.20) · Examination practice (p.21).
Mục tiêu: bộ `.cls`/`.sty` XeLaTeX/LuaLaTeX tái tạo ≥ 95% (mục tiêu 100%).

**Pha 3A (tài liệu này):** §1 Khổ trang & nhịp dọc · §2 Design Tokens (COL/TYP/RUL/ART) · §3 Global Rules (BR) · §4 Sổ cái xung đột đã chốt · §5 Bảng rà soát độ tin cậy.
**Pha 3B (gõ "TIẾP TỤC"):** Component Specs `CMP-01..48` · Vi chi tiết (Lớp 4) · Ngoại lệ (Lớp 5) · Kiến trúc triển khai.

---

## 0. QUY ƯỚC & HIỆU CHỈNH KHI HỢP NHẤT

### 0.1 Quy ước
- Đơn vị pt; 1 mm = 2.8346 pt. Mọi toạ độ dọc `y`/`b` đo **từ MÉP TRÊN trang** (xuống dưới tăng). Toạ độ ngang `x` từ mép trái trang.
- Nhãn độ tin cậy: `[EXACT]` đo trực tiếp từ dữ liệu PDF · `[ESTIMATED]` đo từ render/mẫu pixel hoặc suy ra · `[HYPOTHESIS]` giả thuyết chưa có đủ mẫu.
- Màu: CMYK lấy từ toán tử vẽ `[EXACT]`; RGB chỉ là kết quả render PDFium để tham chiếu màn hình. Cú pháp tint `COL-08!80!white` = xcolor.
- "Recto" = trang lẻ (folio mép phải); "verso" = trang chẵn (folio mép trái).
- Số trang in: La Mã thường (i…viii) ở frontmatter; Ả Rập từ 1 ở Chương 1.
- `p.N` = số folio in. File mẫu Chapter content có 17 trang tương ứng p.2–p.18 (trang p.1 là Chapter page ở Phần 3); chương 1 trong mẫu bỏ p.19.

### 0.2 Danh mục nguồn
| Phần | Phạm vi | Trang folio | Mặt |
|---|---|---|---|
| 1 | TOC | iii, iv, v | R, V, R |
| 2 | Introduction, Acknowledgements | vi, vii, viii | V, R, V |
| 3 | Chapter page | 1 (ch.1, teal), 22 (ch.2, tím) | R, V |
| 4 | Chapter content (Chương 1) | 2–18 | V, R luân phiên (p.2 V … p.18 V) |
| 5 | Chapter summary; Examination practice | 20; 21 | V; R |

### 0.3 Hiệu chỉnh khi hợp nhất (sai lệch của các bản Delta trước, đã chốt)
| # | Hạng mục | Bản cũ | Giá trị chốt | Lý do |
|---|---|---|---|---|
| H-1 | Khoảng tiêu đề mục L1 → dòng thân đầu (p.2) | "≈ 17.3" (Phần 4) | **17.71** (b 85.19 → 102.90) | Tính lại từ số đo |
| H-2 | Rule dưới Fast forward/Rewind trong thân | "18.1 dưới baseline" (Phần 4) | **5.92** (như `RUL-NOTE`, Phần 2) | Phần 4 nhầm; đo p.4 line y 728.24 = 5.92 dưới baseline cuối |
| H-3 | Thanh gradient Fast forward cao | "14.6" (Phần 4, ước tính) | **11.41** (Phần 2 `[EXACT]`) | Số Phần 4 không có phép đo |
| H-4 | `TYP-NOTE` trong Phần 4 | "Formata-Light 8.5 COL-16, pitch 10" | Đó là **`TYP-HINT`** (Formata-Light 8.5/10, COL-16). `TYP-NOTE` = Formata-Light 9/12 (Phần 2) | Trùng tên token |
| H-5 | `TYP-FF` (Phần 4) | token mới | **Huỷ**: là `TYP-NOTE` | Trùng lặp |
| H-6 | `COL-31` (Phần 4: 100,50,0,0) | token mới | **Huỷ**, dùng `COL-25` | Cùng CMYK |
| H-7 | `COL-28` (67,41,0,0) | token độc lập | Giữ vai trò WE; giá trị **trùng `COL-05`** (Unit 4) | Ghi chú alias |
| H-8 | `COL-27` (20.1,12.3,0,0) | token | = **`COL-05!30!white`** `[EXACT, suy ra]` | 67×0.3=20.1; 41×0.3=12.3 |
| H-9 | `COL-29` (60,0,27,19.2) | token | = **`COL-08!60!white`** `[EXACT, suy ra]` | 100×0.6=60; 45×0.6=27; 32×0.6=19.2 |
| H-10 | K-9 (Phần 4, "Workedexampple") | xung đột | **Huỷ**: lỗi trích xuất ký tự lặp kerning, không có trong render | |
| H-11 | K-10 (Phần 4, khoảng trước L1) | quy tắc dở dang | Thay bằng bảng đo §1.5 (`[ESTIMATED]`) | |
| H-12 | "Đáy khung chữ ≈ 730" (Phần 4) | ESTIMATED | **731.34** `[EXACT]` (Phần 5) | PROMOTED |
| H-13 | K-8 (Formata Medium/Bold số câu hỏi) | CONFLICT mở | **Medium = mặc định** (71 ký tự) · Bold = bất thường (4 ký tự, p.2) → không mô phỏng Bold | Đếm theo font trên 17 trang |
| H-14 | COL-01 "K100" | Phần 1 | Chữ thân sách ở Phần 2–5 báo `(1.0,)` (không gian màu 1 thành phần); chữ toán/phân số dùng CMYK `(0,0,0,1)`. Hai cái hiển thị cùng `#231F20` | Giữ COL-01 = K100; xem R-04 |

---

## 1. KHỔ TRANG, LƯỚI, NHỊP DỌC (Lớp 1)

### 1.1 Khổ trang `GEO-01` `[EXACT]`
- **637.795 × 799.37 pt = 225 × 282 mm**, tỷ lệ 0.7979. Có bleed: ảnh nền tràn −1.1…−2.13 pt ngoài trim (đo từ −1.11 đến −2.13 tuỳ ảnh).
- `twoside` + **`openany`** `[EXACT]` (Phần 2–3): mọi phần frontmatter và mọi chương mở ngay trang kế tiếp, không trang trắng đệm. Chương 1 mở ở recto (p.1), Chương 2 mở ở verso (p.22).
- Chương kết thúc: thân → **Summary mở trang mới ở verso (p.20)** → **Examination practice ở recto kế tiếp (p.21)** `[EXACT]` (Phần 5).
- Không có số trang trong TOC; không có liên kết (`annots = 0`).
- Đánh số: La Mã thường ở frontmatter (i, ii, iii…viii); Ả Rập bắt đầu từ **1** ở Chương 1, liên tục (Chương 2 mở ở p.22).

### 1.2 Lề & khung chữ `GEO-02` `[EXACT]`
| Đại lượng | Recto | Verso |
|---|---|---|
| Lề trong | **53.86–53.90** (19.0 mm) | (cạnh phải) 53.86–53.90 |
| Lề ngoài | **48.19** (17.0 mm) | (cạnh trái) 48.19 |
| Khung chữ ngang | **53.86 → 589.60** (rộng **535.74 pt = 189.0 mm**) | **48.19 → 583.94** |
| Lệch recto/verso | 5.67 pt = 53.86 − 48.19 (là hiệu hai lề; không phải bất đối xứng) | |
| Rule chân trang → đáy trang | 41.07 pt (14.49 mm) | |
| Đáy khung chữ | **731.34** `[EXACT]` (đáy bảng trắng Exam practice) | |
| Rule chân trang | y = **758.26** (758.3 ở Phần 1) | |
| Baseline running header | **45.91** (Formata 9; số chương Formata 12) | |
| Cap-top dòng đầu TOC iv, v | ≈ 71.5 (cách đáy ảnh header ≈ 2.6) `[ESTIMATED]` | |

### 1.3 Lưới theo kiểu trang
**(a) Lưới ba vùng — trang thân có hộp lề `GEO-07`** `[EXACT]`
| Vùng | Verso | Recto | Rộng |
|---|---|---|---|
| Sidebar (hộp lề) | 48.19 → 184.25 | 53.86 → 189.90 | **136.06 pt (48.0 mm)** |
| Khe | 184.25 → 198.42 | 189.90 → 204.10 | **14.17 pt (5.0 mm)** |
| Cột chính | 198.42 → 583.94 | 204.10 → 589.60 | **385.52 pt (136.0 mm)** |
- **Sidebar luôn ở bên TRÁI** ở cả recto lẫn verso (không đối xứng gương). Lề trái cột chính: **70.0 mm (198.42) verso; 72.0 mm (204.10) recto**.
- LaTeX: `\textwidth=136mm`, `\oddsidemargin=72mm-1in`, `\evensidemargin=70mm-1in`, `\marginparwidth=48mm`, `\marginparsep=5mm`, đảo `marginpar` ở recto (`\reversemarginpar`/`marginnote`/TikZ overlay).
- Trang mở đầu chương (sidebar khác 0.17): recto 53.86 → 190.09, verso 48.19 → 184.42 (rộng 136.23) `[REFINED]`. Cột chính 204.09 / 198.42.
- Hộp WE và bảng trong thân (Phần 4): bảng định nghĩa rộng đúng cột chính (198.4 → 583.9, verso); hộp Worked example mở rộng: verso 48.44 → 583.69 (535.25), recto 204.1 → 583.7 (khi hộp đứng riêng ở cột chính, tiêu đề ở x = 213.60).

**(b) Trang acknowledgements (viii)** `[EXACT]`: không sidebar; chữ chạy toàn khung 535.74 từ x = 48.19.

**(c) TOC `GEO-03`** `[EXACT/ESTIMATED]`
- Mép trái khối chữ = lề trái + **75 pt (26.5 mm)**: 128.98 (recto iii), 128.50 (recto v, nhiễu), 122.83 (verso iv). Mép phải = lề phải trang: 589.60 (recto), 583.90 (verso).
- Hai cột trong khối Unit: bước cột **237.64 pt (83.83 mm)** `[EXACT]`; cột 2 bắt đầu 366.61 (recto) / 360.47 (verso); bề rộng cột ≈ **205 pt** `[ESTIMATED]` (cận dưới đo 204.95 ở iv; 199.11 ở iii).
- Hanging indent `GEO-04`: chương 1–9 **+21.0**; chương ≥ 10 **+26.0**; dòng tiếp "Chapter N:" không thụt; mục phụ trang v **+22.0**.

**(d) Trang mở đầu chương `GEO-09`** `[EXACT]` (recto = verso, trừ trục x)
| Phần tử | y |
|---|---|
| Ảnh header | cao 137 (đáy 136.0–137.0) |
| Số chương (baseline) | 173.50 |
| Tiêu đề chương dòng 1 / 2 (baseline) | 175.58 / 222.58 (leading **47.0**) |
| Thanh tiêu đề Key words | 199.28 → 219.16 (cao 19.88) |
| Thân Key words | 219.12 → 397.51 (12 từ) hoặc → 411.14 (13 từ) |
| Hộp "In this chapter" | đỉnh 410.23 (p.1) / 429.57 (p.22); cao 248.59 (p.1) / 287.45 (p.22) |
| Đỉnh hình | **251.85** (= baseline tiêu đề dòng cuối + 29.27) |
| Đoạn mở đầu, baseline đầu | 668.77 (p.1) / 619.75 (p.22) |
| Baseline thân cuối | 716.77 / 715.09 |
- Khe đáy Key words → đỉnh hộp "In this chapter": 12.72 (p.1), 18.43 (p.22) → xem K-3 (§4).

**(e) Trang thân (Chapter content) `GEO-10`** `[EXACT]` — khung `GEO-07`; ảnh header **thấp** (2374×413 px, 638.5×71 pt, y −2.13 → 68.89) + dải phải (35×402 và 34×402 px ở x 620.33–629.75 và 628.94–638.09) + `ART-C` (179×573 px, x −0.12→81.87, y 757.38→800.38). Bảng/hộp WE dùng cột chính hoặc toàn khung (xem (a)).

**(f) Trang Summary `GEO-11`** `[EXACT]`: hai cột độc lập không sidebar: cột trái bắt đầu **x = 48.19** (mép khung verso), cột phải **x = 343.19** (bước cột **295.0**). Bullet cột trái tại 48.19, chữ 62.4 (thụt 14.2); cột phải bullet 343.2, chữ 357.4. Lề phải thực: cột trái ≤ 286.9, cột phải ≤ 578.7 (ragged-right) → chiều rộng chữ ≈ 227/226, gutter ≈ 53 `[ESTIMATED]`.

**(g) Trang Examination practice `GEO-12`** `[EXACT]`:
- Nền trang CMYK `COL-33` toàn trang (rect 0,0 → 637.8 × 799.37).
- Bảng trắng (CMYK 0,0,0,0, không viền): x **53.86 → 589.61** (535.75), y **78.88 → 731.34** (652.46).
- Trong bảng: số câu hỏi x = **87.9** (bảng +34.04); tiêu đề & tiêu đề cấp 2 x = **85.0** (+31.14); chữ câu hỏi **104.9** (số + 17.0); mục con **121.9** (+17.0); lề phải nội dung **575.4** (cách mép bảng 14.2). Đỉnh bảng → baseline "Examination practice": 27.42; baseline cuối (699.48) → đáy bảng: 31.86.
- Không `ART-H`, `ART-C`, `ART-HL`, không rule chân trang; vẫn có running header, nhãn, folio.

### 1.4 Hộp lề & hộp chương theo chiều ngang (tham chiếu nhanh)
| Hộp | x trái (verso) | rộng |
|---|---|---|
| Sidebar chung (Rewind/Fast forward/Hint) | 48.19 | 136.06 |
| Key words | 48.19 (trang chương: 48.19→184.42 = 136.23) | 136.23 |
| "In this chapter" (không gồm bóng) | 48.19 → 180.58 | **132.39** (+ bóng +3.68 = 136.07) |
| Hộp Hint | 48.19 → 184.25 | 136.06 |
| Tip | 53.81→189.90 (recto, vii) | 136.09 |

### 1.5 Nhịp dọc — bảng hợp nhất
**(a) Thân sách (Minion Pro 10 pt) `GEO-08`** `[EXACT]`
| Đại lượng | Giá trị |
|---|---|
| `\baselineskip` | **12.00** |
| `\parindent` | **0** |
| Giữa hai đoạn: frontmatter | **18.00** (= 12 + `\parskip` 6.0) |
| Giữa hai đoạn: mở đầu chương | **17.67** (`\parskip` ≈ 5.67); trang thân p.3 các đoạn 17.67/18.00 → `K-2` |
| Giữa hai đoạn có đệm | **24.00** (p.vii, p.viii) |
| Giữa hai mục danh sách | **14.83** (= 12 + 2.83) |
| Đoạn cuối → mục đầu danh sách | 20.83 |
| Mục danh sách cuối → đoạn kế | 17.95 |
| Tiêu đề phần frontmatter → dòng chữ đầu | 26.50 |
| "Hints:" sau dòng dẫn | 14.83 |
| Dòng chữ đầu trang vii | baseline 78.14 |
| Trang mở đầu phần (vi, viii): tiêu đề / chữ đầu | 120.89 / 147.39 |
| Hộp lề (Key words): pitch mục | **13.83** (= leading 11 + 2.83); dòng tiếp trong mục 11.0 |
- Hằng số cộng 2.83 pt (= 1.0 mm) lặp: 13.83 (TOC và hộp), 14.83 (danh sách).
- Chữ canh trái, lề phải răng cưa, **không gạch nối cuối dòng** (~60 dòng đo) `[ESTIMATED]`.

**(b) TOC `GEO-05`** `[EXACT]`
| Quan hệ | Giá trị |
|---|---|
| Leading mục, trang iii | 11.00 |
| Leading mục, iv và mục phụ v | 12.00 |
| Chapter-head sau dòng cuối chapter trước | 16.67 |
| Unit label → baseline chapter đầu | 17.3 ± 0.35 (ngoại lệ 16.66 ở Unit 5) |
| Dòng cuối cột cao nhất → Unit kế | 20.2 (20.23, 20.19, 20.23, 20.22) |
| "Contents" → Introduction | 16.67 |
| Introduction → Acknowledgements | 13.83 |
| Acknowledgements → Unit 1 | 18.61 |
| Cột cao nhất Unit 3 → "Examination practice (1–3)" | 24.09 |
| Trang v: mục đậm → mục đậm | 16.67 |
| Trang v: mục đậm → mục phụ đầu; mục phụ → mục phụ | 12.00 |
| Trang v: mục phụ cuối → mục đậm kế | 16.67 |
- Không `\parskip`/`\parindent` ở TOC.

**(c) Trang thân Chapter content `GEO-10`** `[EXACT]` (tiêu đề mục: `CMP-28/29`)
| Quan hệ | Giá trị |
|---|---|
| Tiêu đề L1 → dòng thân đầu | **17.71** (H-1) |
| Tiêu đề L1 (baseline) đầu trang chứa nó | 85.19 (p.2, p.13) |
| Dòng đầu thân trang không có tiêu đề | ≈ 102.9–115.5 `[ESTIMATED]` (p.3 "Living maths" b 79.35; p.6 "The highest…" 79.35) |
| Tiêu đề cấp 2 → dòng đầu thân | ≈ 17.0 `[ESTIMATED]` |
| Khoảng trước L1 giữa trang | 36.4 (p.3), ≈ 22 (p.6) `[ESTIMATED]` — biến thiên |
| Khoảng trước L2/L3 | ≈ 28–33 `[ESTIMATED]` |
| Hộp lề (hint): pitch dòng | **10.0**; đệm trái 5.0; dòng đầu +14.85 từ đỉnh; dòng cuối −8.49 từ đáy |
| Text Fast forward/Rewind: pitch | 12.0 |
| Danh sách câu hỏi: dòng stem → hàng con | **18.0** |
| Hàng con ↔ hàng con | **12.0** |
| Câu hỏi trước → sau | **23.66** (p.2); 19.0 (mẫu thi) |
| Bullet 18 pt trong thân | thấp hơn baseline chữ 2.0 |
- Worked example: xem `CMP-32` (Pha 3B).

**(d) Trang Examination practice `GEO-12`** `[EXACT]`
| Quan hệ | Giá trị |
|---|---|
| Tiêu đề → "Exam-style questions" | 106.30 → 131.80 (25.5) |
| "Exam-style questions" → câu 1 | **14.84** |
| Stem → hàng con | **18.0** |
| Hàng con ↔ hàng con | **12.0** |
| Hàng cuối → câu kế | **19.0** (một số câu 20.0–20.5: Q7, Q10, Q11 → `K-13`) |
| Hàng cuối câu 12 → "Past paper questions" | **27.0** |
| Dòng nội dung cuối → dòng nguồn in nghiêng 8 pt | **≈ 20.5** |
| Dòng nội dung cuối ↔ "[n]" | cùng baseline |

**(e) Trang Summary `GEO-11`** `[EXACT]`
- "Summary" baseline **89.71**. Tiêu đề cột trái b=112.21; cột phải b=118.61 (lệch **6.40** → `K-11`). Bullet đầu = tiêu đề cột + **14.83**. Dòng 12.0; giữa hai bullet **14.84** (= 12 + 2.84).

---

## 2. DESIGN TOKENS (Lớp 2)

### 2.1 Màu `COL-*` (CMYK %) `[EXACT]` trừ khi ghi khác
**Nhóm cơ sở (Phần 1)**
| ID | Vai trò | CMYK | RGB render |
|---|---|---|---|
| `COL-01` | Chữ thường, "Contents", chân trang | `0,0,0,100` (K100) | `#231F20` |
| `COL-02` | Unit 1 (nhãn + rule; rule chân trang trong chương Unit 1) | `43,95,0,0` | `#9A1F94` |
| `COL-03` | Unit 2 | `56,0,100,27` | `#559821` |
| `COL-04` | Unit 3 | `0,95,100,29` | `#B31C18` |
| `COL-05` | Unit 4 | `67,41,0,0` | `#5E83CB` |
| `COL-06` | Unit 5 | `0,74,100,0` | `#F2541B` |
| `COL-07` | Unit 6 | `75,0,60,55` | `#216044` |
| `COL-08` | Chapter A (n mod 4 = 1) — teal | `100,0,45,32` | `#007978` |
| `COL-09` | Chapter B (n mod 4 = 2) — tím | `69,100,0,2` | `#67218D` |
| `COL-10` | Chapter C (n mod 4 = 3) — cam | `0,47,100,8` | `#E58310` |
| `COL-11` | Chapter D (n mod 4 = 0) — crimson | `0,100,51,20` | `#C40B46` |
| `COL-12` | Rule chân trang (frontmatter), bullet frontmatter | `50,31,100,25` (olive) | `#687720` |
| `COL-13` | Nền trang / chữ trắng | `0,0,0,0` | `#FFFFFF` |

- Chu kỳ chương `[COL-08..11][(n−1) mod 4]`, liên tục qua Unit (đã kiểm 24 chapter ở TOC; chương 3 và 4 **chưa kiểm ở trang thân** → R-12). Màu chapter ở TOC chỉ tô dòng "Chapter N:…"; dòng mục luôn `COL-01`. Màu Unit độc lập với màu chương. Mọi màu ở TOC là mực đặc (không tint).

**Nhóm hộp lề / ghi chú (Phần 2)**
| ID | Vai trò | CMYK | RGB |
|---|---|---|---|
| `COL-14` | Rewind/Fast forward: tam giác, đầu thanh gradient, rule, dấu cuối | `6,100,0,26` | `#AF0268` |
| `COL-15` | Nền hộp Hint (cũng nền hộp lề thân) | `0,3,18.9,0` | `#FEF5CC` |
| `COL-16` | Chữ Hint | `100,98,13.7,16.9` | `#262B71` |
| `COL-17` | Tip (viền, "!") | `0,41,67,0` | `#F7994E` |
- Chữ "REWIND"/"FAST FORWARD" trắng = `COL-13`. `COL-12` còn là màu bullet `•` ở frontmatter.
- Gradient thanh Rewind: tuyến tính ngang, 100% `COL-14` ở đầu trái → ≈ 5% ở đầu phải `[ESTIMATED]` (#B1076B → #F8E6F1); Fast forward đảo chiều.
- Viền hộp Hint 0.5 pt `COL-14` có trong dữ liệu vẽ nhưng **không hiển thị** → không dựng `[ESTIMATED]`.

**Nhóm trang mở đầu chương (Phần 3)**
| ID | Vai trò | CMYK | RGB |
|---|---|---|---|
| `COL-18` | Thanh Key words ch1 = `COL-08!80!white` | `80,0,36,25.6` | `#28908A` |
| `COL-19` | Thân Key words ch1 | `29.4,0,16.8,0` | `#B4E5D4` |
| `COL-20` | Thanh Key words ch2 = `COL-09!80!white` | `55.2,80,0,1.6` | `#7E3FA1` |
| `COL-21` | Thân Key words ch2 | `10.2,16.8,0,0` | `#E3CEEA` |
| `COL-22` | Hộp "In this chapter": đầu gradient trái | ≈ `0,15,35,0` `[ESTIMATED]` | `#FCDAA7` |
| `COL-23` | cuối gradient phải | ≈ `0,10,18,0` `[ESTIMATED]` | `#FDE6D0` |
| `COL-24` | Bóng cứng hộp | `0,0,0,20` | `#D3D2D2` |
| `COL-25` | Thuật ngữ khoá trong thân (chữ đậm) | `100,50,0,0` | ≈ `#0072BC` `[ESTIMATED]` |
| `COL-26` | Dải Extended = `COL-09!5!white` | `3.45,5,0,0.1` | `#F5EFF9` |
- `COL-19`/`COL-21` không phải tint đơn của `COL-08/09`. Quan sát (Phần 5 hợp nhất) `[HYPOTHESIS]`: `COL-19`, `COL-30`, `COL-33` cùng tỷ lệ C:Y = 1:0.571 → cùng "teal xử lý" `C100 Y57.1` với tint 29.4%, 49%, 21.07%.
- Màu chương dùng cho: bullet hộp, nhãn/ngoặc "EXTENDED", tông ảnh header, thanh Key words (tint 80%), tiêu đề mục, Exercise, số câu hỏi, bullet 18 pt.

**Nhóm Chapter content (Phần 4)**
| ID | Vai trò | CMYK |
|---|---|---|
| `COL-27` | Nền hộp Worked example; đường ngăn ô 3.0 pt = `COL-05!30!white` | `20.1,12.3,0,0` |
| `COL-28` | Tab tiêu đề WE; viền hộp 0.5 pt (trùng giá trị `COL-05`) | `67,41,0,0` |
| `COL-29` | Tiêu đề cấp 2/3, "Living maths" = `COL-08!60!white` | `60,0,27,19.2` |
| `COL-30` | Nền hàng tiêu đề bảng định nghĩa | `49,0,28,0` |
| `COL-32` | Hình khối minh hoạ (khối tím p.11) | `63.4,93.5,0,0` |
- `COL-31` đã huỷ (= `COL-25`).

**Nhóm trang Exam (Phần 5)**
| ID | Vai trò | CMYK | RGB |
|---|---|---|---|
| `COL-33` | Nền toàn trang Examination practice | `21.07,0,12.04,0` | `#C9ECDF` |
- 4 biến thể theo chu kỳ chương `COL-33..36` `[HYPOTHESIS]` (chỉ thấy chương 1).

### 2.2 Hệ chữ `TYP-*` (font thương mại: Dax, Formata, Minion Pro; xem R-07 về thay thế)
**Frontmatter / TOC (Phần 1–2)**
| ID | Dùng cho | Font / cỡ | Leading | Màu | Ghi chú |
|---|---|---|---|---|---|
| `TYP-TTL` | "Contents", "Introduction", "Acknowledgements", "Summary", "Examination practice" | **Dax-Bold 24** | n/a | `COL-01` (TOC); `COL-12` olive ở frontmatter `[ESTIMATED]`; **`COL-08` (chương)** cho Summary/Exam | baseline 120.49 (TOC), 120.89 (Intro/Ack); x = cột chính (Intro) / mép khung (Ack); Summary b 89.71 x 48.19; Exam b 106.30 x 85.0 |
| `TYP-FRONT` | Introduction, Acknowledgements (dòng TOC) | Dax-Medium 9 | pitch 13.83 | `COL-01` | không số trang |
| `TYP-UNIT` | "Unit N" | Dax-Black 11 | n/a | `COL-02..07` | "Unit 1" rộng 31.24 |
| `TYP-CHAP` | "Chapter N:␣␣Title" (TOC) | Dax-Bold 9 | 11 (iii) / 12 (iv) | `COL-08..11` | |
| `TYP-SEC` | "N.M␣Title" (TOC) | Dax-Medium 9 | 11 / 12 | `COL-01` | |
| `TYP-BM` | Mục đậm trang v | Dax-Bold 9 | pitch 16.67 | `COL-01` | |
| `TYP-BMSUB` | Mục phụ trang v | Dax-Medium 9 | 12 | `COL-01` | thụt 22.0 |
| `TYP-SUP` | Số mũ "x²" trong TOC | Dax-Medium 5.25 (0.583×9) | n/a | `COL-01` | nâng 2.99 (0.332 em); `x` Dax-Italic 9 |
| `TYP-FOOT` | Nhãn chân trang | Formata-Regular 9 | n/a | `COL-01` | baseline 777.13 R / 777.22 V |
| `TYP-FOLIO` | Folio | Formata-Regular 11 | n/a | `COL-01` | baseline 778.72 R / 778.11 V; La Mã → Ả Rập |
| `TYP-BODY` | Thân, danh sách | MinionPro-Regular / It / Bold 10 | 12 | `COL-01` | ragged-right, không gạch nối |
| `TYP-NOTE` | Rewind / Fast forward | Formata-Light 9 | 12 | `COL-01` | |
| `TYP-NOTEL` | Nhãn trong thanh | Dax-Medium 8, chữ hoa | n/a | `COL-13` | |
| `TYP-HINT` | Hint (nghiêng Formata-LightItalic) | Formata-Light **8.5** | **10** | `COL-16` | đệm trái 5.0 |
| `TYP-TIPT` | "Tip" | Dax-Medium 16 | n/a | `COL-01` | |
| `TYP-BUL` | `•` cấp 1 | MinionPro-Regular **18** | n/a | `COL-12` (frontmatter), **màu chương** (hộp, thân, Summary) | hạ **2.0 pt**; trong hộp lề Hint dùng Formata-Light 16 màu `COL-16` |
| `TYP-RUNIN` | Run-in "Hints", "Tip" | MinionPro-Bold 10 (dấu hai chấm thường) | 12 | `COL-01` | |
| `TYP-ARW` | ◄ ► cuối ghi chú | Wingdings 3 9 (0x57/0x58) | n/a | `COL-14` | |

**Mở đầu chương (Phần 3)**
| ID | Dùng cho | Font / cỡ | Leading | Màu |
|---|---|---|---|---|
| `TYP-NUM` | Số chương | Formata-Medium **113**, chữ rỗng (nét 2.0 đen vẽ trước + tô trắng đè) | n/a | viền `COL-01`, ruột `COL-13` |
| `TYP-CHT` | Tiêu đề chương | Dax-Medium **45.36** (16 mm), kerning | **47.0** | `COL-01` |
| `TYP-KWH` | Tiêu đề "Key words" | Formata-Bold 11 | n/a | `COL-13` |
| `TYP-LRH` | Tiêu đề "In this chapter…" | Formata-Bold 11 (p.1) / Medium 11 (p.22) → `K-1` | **13.2** | `COL-01` |
| `TYP-KWI` | Mục trong hộp | Dax-Regular 9 | 11 / giữa mục 13.83 | `COL-01` |
| `TYP-CAP` | Chú thích hình | MinionPro-Bold 8.5 | 11.0 | `COL-01` |
| `TYP-KEY` | Thuật ngữ khoá | MinionPro-Bold 10 | 12 | `COL-25` |
| `TYP-EXT` | "EXTENDED" dọc | Dax-Regular 9, hoa, xoay 90° ngược chiều kim đồng hồ | n/a | `COL-09` (màu chương) |

**Chapter content (Phần 4)**
| ID | Dùng cho | Font / cỡ | Màu / ghi chú |
|---|---|---|---|
| `TYP-SEC1` | Tiêu đề mục L1 | Dax-Bold **14.5** | `COL-08` (chương); x 198.4 V / 204.1 R |
| `TYP-SECN` | Số mục (L1) | Formata-BoldCondensed **18** | `COL-08`; canh phải vào x=184.2 V / 189.9 R; baseline = tiêu đề + 1.0 |
| `TYP-SEC2` | Tiêu đề cấp 2; "Exam-style questions", "Past paper questions" | Dax-Medium **12.5** | `COL-29` |
| `TYP-SEC3` | Cấp 3 và "Living maths" | Dax-MediumItalic **11** | `COL-29` |
| `TYP-EXH` | "Exercise 1.1" | Dax-Bold **13** | `COL-08`; canh phải x=184.3 V / 189.9 R; baseline = câu hỏi 1 |
| `TYP-QN` | Số câu hỏi (thân) | Formata-**Medium** 10 | `COL-08`; x 198.4 V / 204.1 R (Bold = bất thường, H-13) |
| `TYP-SUB` | Nhãn (a)(b) | MinionPro-Bold 10 | x 212.55 V / 218.2 R |
| `TYP-WET` | Tiêu đề hộp WE | Dax-Bold 12.5 | `COL-13`; x hộp + 9.25 |
| `TYP-WEQ` | Đề bài trong WE | Formata-Medium 9 | |
| `TYP-WEA` | Lời giải trong WE | Formata-Regular 9, pitch 12.0 | |
| `TYP-MATH` | Công thức | MinionPro Regular/It 10; chỉ số 5.78/5.83 (≈58%); SymbolStd 10 cho −, ×, ÷, =; Symbol, MT-Extra (căn), STIXGeneral (ô vuông ◻); trong WE: Formata 9 + SymbolStd 9 | |
| `TYP-FIG` | Nhãn đồ thị, bảng sàng | TimesNewRomanPSMT 9 / 12 | |

**Summary / Exam (Phần 5)**
| ID | Dùng cho | Font / cỡ |
|---|---|---|
| `TYP-SUMH` | "Do you know the following?", "Are you able to . . . ?" | MinionPro-Bold 11, đen |
| `TYP-SUMB` | Bullet Summary | MinionPro-Regular 10/12 |
| `TYP-QN2` | Số câu hỏi Exam | MinionPro-Bold 10, đen |
| `TYP-MARK` | "[1]" "[2]" | MinionPro-Regular 10, canh phải x1=575.4 |
| `TYP-SRC` | Dòng nguồn | MinionPro-Italic 8, canh phải x1=575.5 |

### 2.3 Nét & hình học `RUL-*`
| ID | Mô tả |
|---|---|
| `RUL-UNIT` | **2.0 pt**, liền, cùng màu Unit; tâm = baseline nhãn − 1.0; bắt đầu = x_phải_nhãn + 5.08 (Unit 1: +4.18); kết thúc tại lề phải khối (589.60 R / 583.90 V); không bo góc |
| `RUL-FOOT` | **0.5 pt**, liền, y = **758.26**. Màu: `COL-12` ở frontmatter; **màu Unit hiện hành** (`COL-02` cho Unit 1) trong chương. Hình học: recto 53.86 → 637.8 (bleed phải); verso 0 → 583.94 (bleed trái). Không có trên trang Examination practice |
| `RUL-NOTE` | 0.5 pt `COL-14`, rộng 136.06, **5.92** dưới baseline cuối ghi chú |
| `RUL-TIP` | ≈ 1.74 pt `COL-17`, dạng "[" (cạnh phải cụt) |
| `RUL-TBL` `[ID mới khi hợp nhất]` | 0.5 pt `COL-08`, mọi ô bảng định nghĩa (hàng + cột) |
| `RUL-WE` `[ID mới]` | Hộp WE: viền 0.5 pt `COL-28`; đường ngăn giữa hai ô 3.0 pt `COL-27` |
| `RUL-EXT` `[ID mới]` | Ngoặc Extended: 0.5 pt `COL-09` |

### 2.4 Tài sản raster `ART-*`
| ID | Nội dung | Kích thước / vị trí |
|---|---|---|
| `ART-H1` | Header **cao** (mở đầu phần/chương) — spirograph; tint theo ngữ cảnh | Olive (frontmatter): recto 2663×571 px, x −1.35→637.80, y −1.08→136.0; verso 2661×576 px, x 0.18→638.85, y −1.14→137.14. Chương 1 (teal, recto) 2663×571; Chương 2 (tím, verso) **2341×572 + dải 35×572** ở x 628.89→638.31 (K-5). Cao ≈ 137 pt, rộng 639.2 pt |
| `ART-H2` | Header **thấp** (trang không mở đầu) | Frontmatter: recto 2663×407 px, 639.2×70.0 pt, y −1.1→68.9 (p.v, p.vii); verso 2661×407 (p.iv). Trang thân/Summary: 2374×413 (x 0.09→638.64, y −2.13→68.89); verso p.4: 2340×407 + dải phải 35×402 (x 620.33→629.75) và 34×402 (x 628.94→638.09; ×2 ở p.2). Summary: dải phải **66×402** (x 620.3→638.1) |
| `ART-HL` | Dải trái 17.5×69.1 pt tại (−0.27, −0.25) | Chỉ ở trang **recto** có header thấp **frontmatter** (p.v, p.vii) `[EXACT]`; không thấy ở trang thân |
| `ART-C` | Ảnh góc ngoài-dưới, **cùng một raster** đặt gương (ma trận); 82.0×43.0 pt; raster 179×573 px | verso x −0.12→81.87; recto x 555.93→637.89; y 757.38→800.38. Chữ nằm **trên** ảnh |
| `ART-SH` | Bóng hình trang mở đầu chương | raster nhỏ, đậm nhất ≈ `#7B7979`, nhạt dần đến trắng trong ≈ 12 pt phải/dưới; offset +0.90 |
| `ART-FIG` | Hình trang mở đầu | p.1 JPEG CMYK 441×662 (141 ppi); p.22 vector 1178 path trên nền cam nhạt |
| `ART-SH2` | Bóng bảng trắng Exam practice | 4 raster: đỉnh 2313×149 (x 46.2→601.4, y 71.2→107.0); trái 146×2652 (x 46.2→81.3); phải 146×2652 (x 566.3→601.4; y 106.5→743.0); đáy 2025×50 (x 80.8→566.8, y 731.0→743.0) |
| `ART-SHW` `[ID mới]` | Bóng mờ hộp WE (+ tab) | raster ≈ 4 pt phải/dưới: 1572×625 + 716×625 px (WE 1); 2286×378 px; + dải 648×133, 578×7, 647×54, 596×14 px, 425×2 px |
- Màu đỉnh tông header: olive `#E6E6D2 → #D7D8B8 → #A1A666`; teal `#BBDDD6` (giữa); tím `#DAC6E7`.
- Kênh alpha chưa xác minh (R-02).

---

## 3. GLOBAL RULES `BR-*` (đã gộp, ID giữ nguyên)

| ID | Quy tắc |
|---|---|
| BR-01 | Tiếng Anh, sentence case; TOC không số trang |
| BR-02 | Unit 1–6; Chapter 1–24 liên tục xuyên Unit; mục `N.M` reset theo chapter; không có "Part" |
| BR-03 | 6 Unit × 4 chapter (Unit N: chapter 4N−3…4N); 24 chapter, 108 mục; số mục/chapter: 7,5,6,3,6,4,3,5,3,2,4,5,5,8,8,1,3,6,5,2,7,3,5,2 |
| BR-04 | Màu chapter `(n−1) mod 4`; màu Unit theo số Unit; hai hệ độc lập |
| BR-05 | Chân trang đối xứng gương; folio ở mép ngoài; `ART-C` cùng raster, đặt gương, ở góc ngoài-dưới |
| BR-06 | Mỗi trang TOC chứa trọn Unit (iii: 1–3, iv: 4–6); chapter không tách trang |
| BR-07 | Ngắt dòng TOC cưỡng bức theo mẫu; cột Unit gán thủ công |
| BR-08 | Đơn vị pt; màu nguồn CMYK, RGB chỉ xem màn hình |
| BR-09 | Dax/Formata/Minion Pro thương mại; cần bản có giấy phép hoặc thay thế (R-07) |
| BR-10 | `twoside`, **`openany`**: frontmatter, chương mở ngay trang kế (ch.1 ở recto, ch.2 ở verso) |
| BR-11 | Trang mở đầu phần: không running header; có tiêu đề Dax-Bold 24 + header cao 137 |
| BR-12 | Trang không mở đầu: header thấp 70 pt + running header canh mép ngoài; **cả recto (canh phải 589.61) lẫn verso (canh trái 48.19; số chương x 48.19, chữ x 57.8)** `[REFINED bởi Phần 4]` |
| BR-13 | Sidebar luôn bên trái khung ở cả recto lẫn verso |
| BR-14 | Hộp lề neo vào dòng chữ chính: đỉnh hộp = baseline dòng neo − 6.6 (Rewind 6.70; FF 6.58; Hint 6.55; Tip 7.27) |
| BR-15 | Hằng số cộng 2.83 pt (1 mm) cho các khoảng giữa mục danh sách/TOC |
| BR-16 | Đánh số: La Mã (iii…viii) ở frontmatter; Ả Rập từ 1 ở ch.1, liên tục |
| BR-17 | Nhãn chân trang trong chương = "Unit N: Chủ đề" (Number, Algebra…), đổi theo lĩnh vực chứ không theo tiêu đề chương; ở frontmatter = tên phần đang chạy |
| BR-18 | Màu rule chân trang, màu header, màu bullet lấy theo ngữ cảnh (chương/Unit); frontmatter dùng olive |
| BR-19 | Nội dung Extended: dải nền 5% màu chương + ngoặc lề + nhãn dọc "EXTENDED" |
| BR-20 | Số chương là chữ rỗng (vẽ hai lần), không phải ảnh |
| BR-21 | Exercise: tiêu đề ở cột lề, canh phải, baseline = câu hỏi 1; hộp lề kế tiếp bắt đầu sau tiêu đề |
| BR-22 | Counter `workedexample` không reset theo mục (1→13 trong chương); `exercise` = `chapter.N` tuần tự theo thứ tự xuất hiện (1.1…1.16, không theo số mục); câu hỏi `\item` reset theo Exercise; Figure/Table không đánh số |
| BR-23 | Hộp Worked example không ngắt trang |
| BR-24 | Hộp lề neo vào đoạn; nếu đè nhau → đẩy xuống (K-7); không tách đôi |
| BR-25 | Từ khoá lần đầu: MinionPro-Bold `COL-25` (cả thân lẫn ô bảng) |
| BR-26 | Thân ragged-right, không gạch nối |
| BR-27 | `\chapter` kết thúc bằng `\clearpage`: Summary ở verso, Examination practice ở recto kế tiếp, không trang trắng |
| BR-28 | Trang Exam: page style `exam` — tắt `ART-H`, `ART-C`, `RUL-FOOT`; nền `COL-33`; giữ running header + nhãn + folio |
| BR-29 | Bảng trắng Exam một trang (không thấy ngắt giữa) |
| BR-30 | "[n]" ở lề phải bảng, nguồn ngay dưới; mỗi past-paper question có nguồn |

---

## 4. SỔ CÁI XUNG ĐỘT ĐÃ CHỐT

| ID | Mâu thuẫn | Nguyên nhân | Quy tắc chốt |
|---|---|---|---|
| C-1 | Baseline "Contents" 120.49 vs "Introduction"/"Acknowledgements" 120.89 | Khung tiêu đề TOC dàn riêng | 120.89 cho mở đầu phần; TOC 120.49 `[ESTIMATED]` |
| C-2 | Baseline folio 778.72 (R) vs 778.11 (V); nhãn 777.13 vs 777.22 | master page riêng | Hai giá trị theo mặt |
| C-3 | "Units 1-3" gạch nối trong thân vs "1–3" en dash ở TOC | Soạn tay trong thân / dàn riêng ở TOC | TOC en dash; thân giữ đúng ký tự nguồn |
| C-4 | Lệch 5.67 pt recto/verso | = lề trong − lề ngoài | Không còn xung đột |
| C-5 | Sidebar trái ở cả hai mặt | Chủ đích | `marginpar` đảo ở recto |
| K-1 | `TYP-LRH`: Formata-Bold (p.1) vs Medium (p.22) | Chưa rõ | `[HYPOTHESIS]` Medium mặc định (H-13 củng cố: Medium chiếm đa số) |
| K-2 | `\parskip` 17.67 vs 18.00 | Style mở đầu chương khác | 5.67 (mở đầu chương/thân p.2…), 6.0 (frontmatter) |
| K-3 | Khe Key words ↔ "In this chapter": 12.72 vs 18.43 | Đặt tay/neo | Giá trị đo theo từng chương |
| K-4 | Rule/ảnh header olive (frontmatter) vs màu Unit/chương | Chủ đích | Theo ngữ cảnh |
| K-5 | Header verso 2661×576 vs 2341×572+35×572 | Bộ ảnh khác | Header là asset theo "chủ đề" |
| K-6 | Chú thích dưới hình 21.70 vs 19.58 | ảnh vs vector | Đáy bóng + 9.0 `[ESTIMATED]` |
| K-7 | Khoảng giữa hai hộp lề (12.7 … 9–14.5) | Hộp neo theo đoạn | `\abovemarginparskip` ≥ 12.7 |
| K-8 | → H-13 | | Formata-Medium (Bold không mô phỏng) |
| K-11 | Tiêu đề hai cột Summary lệch 6.40 | Hai khung độc lập | `minipage` + `\vspace{6.4pt}` cột phải |
| K-12 | Số câu hỏi: Formata-Medium `COL-08` (thân) vs MinionPro-Bold đen (Exam) | Loại nội dung khác | `TYP-QN` / `TYP-QN2` theo môi trường |
| K-13 | Khoảng câu hỏi 19.0 vs 20.0–20.5 | Dòng chứa phân số/chỉ số cao hơn | `\parskip` 7 + strut sâu |
| K-14 | Trang Exam không `ART-H/C/rule` nhưng có running header | Chủ đích | Page style `exam` |
| K-15 `[NEW khi hợp nhất]` | Chiều cao thanh gradient FF: 11.41 (đo) vs 14.6 (ước) | | 11.41 (H-3) |

---

## 5. BẢNG RÀ SOÁT ĐỘ TIN CẬY CUỐI CÙNG

### 5.1 Mục còn `[ESTIMATED]`
| # | Mục | Giá trị hiện tại | Cần xác nhận |
|---|---|---|---|
| E-01 | Bề rộng cột TOC | ≈ 205 pt | đo lại từ dòng dài nhất mọi Unit |
| E-02 | Hyphenation tắt | ~60 dòng đo | xác nhận trên chương khác |
| E-03 | Gradient Rewind/FF đầu cuối | 100% → ≈ 5% | lấy mẫu stream shading |
| E-04 | Bán kính bo góc thanh Key words/WE tab | ≈ 8.5 | đo path Bézier |
| E-05 | `COL-22/23` gradient hộp "In this chapter" | `0,15,35,0` → `0,10,18,0` | đọc shading CMYK |
| E-06 | `COL-25` RGB | ≈ `#0072BC` | CMYK exact; RGB chỉ tham chiếu |
| E-07 | Thin space U+2009 ("22 000", "10 cm") | thin space | kiểm tra glyph width |
| E-08 | Dòng đầu thân sau heading cấp 2; khoảng trước L1/L2/L3 | xem §1.5(c) | đo thêm trang |
| E-09 | Gutter cột Summary ≈ 53 | | |
| E-10 | `TYP-TTL` màu olive ở frontmatter (TOC `COL-01`) | | |
| E-11 | Dấu "!" Tip: cánh nêm y 70.87→≈97, rộng ≈10 | | |
| E-12 | Khoảng cách chú thích hình K-6 | | |
| E-13 | Hộp Hint: stroke không hiển thị | | |
| E-14 | Chapter 6 (3 dấu cách) / Chapter 8 (1 dấu cách) sau "Chapter N:" | có thể do trích xuất | đo khoảng cách glyph |
| E-15 | `TYP-HINT` sidebar: bullet Formata-Light 16 | | |
| E-16 | Dòng đầu thân trang không tiêu đề ≈ 102.9–115.5 | | |
| E-17 | Đáy khung chữ ở trang thân (chỉ đo ở trang Exam 731.34) | | |

### 5.2 Mục còn `[HYPOTHESIS]`
| # | Giả thuyết |
|---|---|
| Hy-01 | `COL-33..36`: Exam nền 4 màu theo chu kỳ chương |
| Hy-02 | Teal tint family C100 Y57.1 (`COL-19/30/33`) |
| Hy-03 | K-1: `TYP-LRH` Medium là mặc định |
| Hy-04 | Unit 3 TOC: cân bằng tự động cột (WL-10) |
| Hy-05 | Phân số Exam Q2(b) bị che là lỗi dàn trang gốc |
| Hy-06 | Viền hộp Hint khai báo nhưng không hiển thị là toán tử fill-only |
| Hy-07 | Màu chữ cái BODMAS (render: B navy, O cam, D đỏ, M đỏ, A tím, S tím) — pdfplumber báo màu khác |

### 5.3 Watchlist `[OPEN]`
| ID | Câu hỏi |
|---|---|
| WL-02 | Footnote; `\abovedisplayskip/\belowdisplayskip` (không thấy display math) |
| WL-08b | Hệ bất phương trình, công thức nhiều dòng |
| WL-10 | Quy tắc ngắt cột Unit 3 (11.2 | 11.3) |
| WL-11 | "Examination practice": đậm ở v không đậm ở iii; vì sao tràn sang v |
| WL-12a | Kênh alpha raster (header, corner, bóng) |
| WL-13 | Font thay thế Dax (Regular/Medium/Bold/Black/Italic/MediumItalic), Formata (Light/LightItalic/Regular/Medium/Bold/BoldCondensed/Italic), Minion Pro, Wingdings3, Webdings, SymbolStd, MT-Extra, STIXGeneral, TimesNewRoman |
| WL-14 | Dấu kết chứng minh; tham chiếu chéo (vd "see page 15") |
| WL-15 | Index, Glossary, Answers: cột, thụt, leader |
| WL-17 | Ngắt trang trong hộp lề (đã có xếp chồng) |
| WL-20 | Số chương hai chữ số; màu chương 3 (cam) và 4 (crimson) trong header, Key words, bullet |
| WL-21 | `TYP-LRH` Bold/Medium |
| WL-22 | "Colour panels" nội dung Extended trong thân |
| WL-23 | Quy tắc vị trí hộp "In this chapter" so với Key words |
| WL-25 | Hai ảnh mục 1.5 (p.13): kích thước, khung |
| WL-26 | Phím máy tính (CMP-38) raster hay vector |
| WL-27 | Màu chữ cái BODMAS |
| WL-28 | Exam practice nhiều trang; ngắt trang giữa bảng trắng |
| WL-29 | Summary chương hai chữ số / chương có Extended |
| WL-30 `[NEW khi hợp nhất]` | Trang p.19 (cuối thân Chương 1) và trang end-of-chapter thứ hai chưa có mẫu → ngắt trang cuối thân |

### 5.4 Rủi ro kỹ thuật cần quyết định trước khi code
| # | Quyết định | Hệ quả |
|---|---|---|
| R-01 | Dựng tiêu đề mục Dax-Bold 14.5 + số Formata-BoldCondensed 18 canh phải — dùng `titlesec` + `\llap` hay TikZ | độ chính xác 0.1 pt |
| R-02 | Raster `ART-*`: trích từ PDF mẫu (`pdfimages -all`) hay dựng lại vector | alpha chưa rõ; nếu dùng lại cần giấy phép |
| R-03 | Hộp lề: `marginnote` + đẩy xuống vs `paracol` | ảnh hưởng K-7 |
| R-04 | Mực thân: `COL-01` K100 hay Separation Black (1 thành phần) | in ấn; render giống nhau |
| R-05 | Số chương chữ rỗng: LuaLaTeX `\textpdfrender` hay `pdf:literal` | xem CMP-22 |
| R-06 | Hộp WE tách "tab" bo góc phải trên: `tcolorbox` vs TikZ path | 3B |
| R-07 | Font: có giấy phép Dax/Formata/Minion? Nếu không, bảng thay thế (WL-13) | thay đổi toàn bộ nhịp (cỡ, kerning) |
| R-08 | Thay thế raster bóng bằng `tikz` shadow gradient hay dùng ảnh | |

---

`[CÒN TIẾP — GÕ "TIẾP TỤC" ĐỂ XUẤT PHA 3B]`

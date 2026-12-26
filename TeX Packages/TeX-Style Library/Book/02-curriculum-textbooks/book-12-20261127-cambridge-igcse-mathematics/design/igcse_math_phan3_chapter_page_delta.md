# Cambridge IGCSE Mathematics — PHẦN 3: Chapter page (trang mở đầu chương, p.1 recto và p.22 verso) — DELTA / SCL v3

Chế độ: `DELTA`. ID giữ nguyên từ SCL v2. Đơn vị pt (1 mm = 2.8346 pt). Nhãn: `[EXACT]` / `[ESTIMATED]` / `[HYPOTHESIS]`.
Mẫu: Chapter 1 "Reviewing number concepts" (trang 1, recto, màu teal) và Chapter 2 "Making sense of algebra" (trang 22, verso, màu tím, có mục Extended).

---

## A. GIẢI MÃ WATCHLIST TỪ PHẦN 2

| WL | Kết quả | Trạng thái |
|---|---|---|
| WL-02 | Dòng chữ cuối thân sách trang mở đầu chương ở baseline 716.77 (p.1) và 715.09 (p.22). Lề dưới khung chữ, display math, footnote vẫn chưa thấy | `[OPEN]` |
| WL-03 | Mở đầu chương một chữ số đã xác định (CMP-21..23). Chương hai chữ số, màu chương 3 và 4 chưa thấy | `[RESOLVED một phần]` → WL-20 |
| WL-04 | Thấy hộp lề kiểu chương: Key words, "In this chapter you will learn how to". Hộp định nghĩa, ví dụ, bài tập vẫn chưa thấy | `[OPEN]` |
| WL-05 | Chưa có bộ đếm nào | `[OPEN]` |
| WL-07a | Folio Ả Rập dùng Formata-Regular 11 pt, cùng neo vị trí với folio La Mã; nhãn chân trang = "Unit N: Chủ đề". Trang không mở đầu chương chưa thấy | `[RESOLVED]` cho trang mở đầu chương |
| WL-12a | Bóng đổ của hình là raster index nhỏ (4–7 KB). Chưa xác minh alpha | `[OPEN]` |
| WL-16 | Nội dung Extended được đánh dấu ở lề bằng ngoặc + nhãn dọc "EXTENDED" + dải nền 5% màu chương. Chưa thấy "colour panels" trong thân | `[RESOLVED một phần]` → WL-22 |
| WL-01 | Chương 1 mở ở recto (p.1); chương 2 mở ngay ở verso (p.22), không trang trắng đệm → `openany` cho chương | `[RESOLVED]` (đóng) |
| Còn lại (WL-06v, 08, 09, 10, 11, 13, 14, 15, 17, 18, 19) | Không có dữ liệu mới ở Phần 3 | `[OPEN]` |

---

## B. NHẬT KÝ DELTA

### B1. Lớp 1 — Hình học và nhịp dọc (M1)

**[REFINED] GEO-07 (lưới ba vùng)** — khớp trang mở đầu chương
- Hộp lề (sidebar): recto 53.86 → 190.09, verso 48.19 → 184.42 (rộng 136.23, lệch +0.17 so với 136.06 `[EXACT]`).
- Cột chữ chính: bắt đầu tại 204.09 (recto) / 198.42 (verso), như Phần 2. Tiêu đề chương và đoạn mở đầu bám cột này.

**[NEW] GEO-09: bố cục dọc trang mở đầu chương** (tọa độ từ mép trên; recto = verso, trừ trục x)

| Phần tử | Giá trị |
|---|---|
| Ảnh header | cao 137 pt (đáy y 136.0–137.0), xem ART-H1 |
| Số chương (baseline) | 173.50 |
| Tiêu đề dòng 1 / dòng 2 (baseline) | 175.58 / 222.58 (leading **47.0 pt**) |
| Thanh tiêu đề hộp Key words | y 199.28 → 219.16 |
| Thân hộp Key words | y 219.12 → 397.51 (12 từ) hoặc → 411.14 (13 từ) |
| Hộp "In this chapter…" | đỉnh 410.23 (p.1) / 429.57 (p.22); cao 248.59 (p.1), 287.45 (p.22) |
| Đỉnh hình | **251.85** (cả hai trang) |
| Đoạn mở đầu, baseline đầu | 668.77 (p.1) / 619.75 (p.22) |
| Baseline thân cuối | 716.77 / 715.09 |
| Chân trang | như CMP-02 |

- Đỉnh hình = baseline tiêu đề dòng cuối + 29.27 pt (p.1: 222.58 + 29.27 = 251.85).
- Khoảng cách giữa đáy hộp Key words và đỉnh hộp "In this chapter": 12.72 (p.1) vs 18.43 (p.22). Không cố định (xem Conflict K-3).

**[REFINED] GEO-08 (nhịp dọc thân sách)**
- Giữa hai đoạn trong thân mở đầu chương: **17.67 pt** (`\parskip` ≈ 5.67), khác 18.00 ở frontmatter. Ba mẫu đo (p.22): 17.67, 17.67, 17.67.
- Mục trong hộp lề: pitch **13.83** (= leading 11 + 2.83), dòng tiếp trong cùng mục 11.0.

### B2. Lớp 2 — Token mới (M2, M3, M5)

**Màu mới** — CMYK từ operator vẽ `[EXACT]`; RGB từ render PDFium để tham chiếu.

| ID | Vai trò | CMYK (%) | RGB render |
|---|---|---|---|
| `COL-18` | Thanh tiêu đề Key words, chương 1 | `80,0,36,25.6` = **`COL-08!80!white`** | `#28908A` |
| `COL-19` | Thân hộp Key words, chương 1 | `29.4,0,16.8,0` | `#B4E5D4` |
| `COL-20` | Thanh tiêu đề Key words, chương 2 | `55.2,80,0,1.6` = **`COL-09!80!white`** | `#7E3FA1` |
| `COL-21` | Thân hộp Key words, chương 2 | `10.2,16.8,0,0` | `#E3CEEA` |
| `COL-22` | Hộp "In this chapter": đầu gradient (trái) | ≈ `0,15,35,0` `[ESTIMATED]` | `#FCDAA7` |
| `COL-23` | Hộp "In this chapter": cuối gradient (phải) | ≈ `0,10,18,0` `[ESTIMATED]` | `#FDE6D0` |
| `COL-24` | Bóng cứng của hộp | `0,0,0,20` | `#D3D2D2` |
| `COL-25` | Thuật ngữ khóa trong thân (chữ đậm xanh) | `100,50,0,0` | ≈ `#0072BC` `[ESTIMATED]` |
| `COL-26` | Dải nền mục Extended (chương 2) | `3.45,5,0,0.1` = **`COL-09!5!white`** | `#F5EFF9` |

- Quy luật mới: **màu chương** (COL-08 cho chương 1, COL-09 cho chương 2, theo chu kỳ 4 của Phần 1) dùng cho: dấu bullet của hộp, nhãn/ngoặc "EXTENDED", và tông màu của ảnh header. Thanh tiêu đề Key words = màu chương tint 80%.
- `COL-19`, `COL-21` (thân hộp Key words) không phải tint đơn giản của COL-08/09 → ghi là token độc lập.

**[PROMOTED] COL-02 (Unit 1)**: rule chân trang trang chương dùng `43,95,0,0` (màu Unit 1), thay vì olive COL-12 ở frontmatter.

**Kiểu chữ mới**

| ID | Dùng cho | Font / cỡ | Leading | Màu |
|---|---|---|---|---|
| `TYP-NUM` | Số chương | Formata-Medium **113 pt**, **chữ rỗng**: viền đen 2.0 pt (vẽ trước) + tô trắng đè lên (vẽ sau) → viền nhìn thấy ngoài ≈1.0 pt | n/a | viền `COL-01`, ruột `COL-13` |
| `TYP-CHT` | Tiêu đề chương | Dax-Medium **45.36 pt** (16.0 mm), có kerning | **47.0** | `COL-01` |
| `TYP-KWH` | Tiêu đề hộp "Key words" | Formata-Bold **11 pt**, trắng | n/a | `COL-13` |
| `TYP-LRH` | Tiêu đề hộp "In this chapter you will learn how to:" | Formata-Bold 11 (p.1) / Formata-Medium 11 (p.22), `[CONFLICT K-1]` | **13.2** | `COL-01` |
| `TYP-KWI` | Mục trong hộp (từ khóa, mục tiêu) | Dax-Regular **9 pt** | 11 (trong mục), 13.83 (giữa mục) | `COL-01` |
| `TYP-CAP` | Chú thích hình | MinionPro-Bold **8.5 pt** | **11.0** | `COL-01` |
| `TYP-KEY` | Thuật ngữ khóa lần đầu trong thân | MinionPro-Bold 10 pt | 12 | `COL-25` |
| `TYP-EXT` | Nhãn dọc "EXTENDED" | Dax-Regular **9 pt**, chữ hoa, xoay 90° ngược chiều kim đồng hồ | n/a | `COL-09` (màu chương) |

- **[REFINED] `TYP-BUL`**: bullet `•` 18 pt, hạ 2.0 pt, **màu = màu chương** trong hộp (COL-08 ở p.1, COL-09 ở p.22), olive COL-12 ở frontmatter.
- **[REFINED] `TYP-BODY`**: thuật ngữ khóa lần đầu: MinionPro-Bold + `COL-25` (ví dụ "algebra" ở p.22).

**Tài sản raster**

| ID | Nội dung | Kích thước |
|---|---|---|
| `[REFINED] ART-H1` | Header cao theo **màu chương**: p.1 tông teal (`#BBDDD6` giữa), p.22 tông tím (`#DAC6E7`); cùng họa tiết spirograph | p.1: 2663×571 px, x −1.35→637.80, y −1.08→136.0 (recto). p.22: 2341×572 px, x 0→629.70, y −0.30→137.02, **ghép với dải 35×572 px** ở x 628.89→638.31 (verso) |
| `[NEW] ART-SH` | Bóng mờ của hình: raster index nhỏ, đậm nhất ≈`#7B7979` sát cạnh rồi nhạt dần đến trắng trong ≈12 pt về phía **phải và dưới** | p.1: x 285.09→522.00, y 252.75→602.47; p.22: x 199.32→587.43, y 252.63→580.03 |
| `[NEW] ART-FIG` | Hình trang mở đầu: p.1 là ảnh JPEG CMYK 441×662 px (141 ppi); p.22 là tranh vector (1178 path) trên nền cam nhạt | xem CMP-26 |

### B3. Lớp 3 — Thành phần (M6, M7, M8, M9)

**[REFINED] `CMP-02` Chân trang** (trang chương)
- Rule 0.5 pt màu **Unit hiện hành** (`COL-02` cho Unit 1) tại y = 758.26; hình học như Phần 1/2 (recto 53.86 → 637.80; verso 0 → 583.94).
- Nhãn = **"Unit N: Chủ đề"** (`Unit 1: Number` ở p.1, `Unit 1: Algebra` ở p.22). Chủ đề đổi theo lĩnh vực của chương, không theo tiêu đề chương.
- Neo: verso x0 = 79.94, recto x1 = 556.23. Folio **Ả Rập** Formata-Regular 11 pt (recto flush phải 589.61; verso flush trái 48.19). Baseline nhãn 777.13 (recto) / 777.23 (verso); folio 778.72 / 778.11.
- Ảnh góc `ART-C` đặt như Phần 2.
- Trang mở đầu chương không có running header.
- **Đánh số:** La Mã (iii…viii) ở frontmatter; Ả Rập bắt đầu từ **1** ở chương 1; liên tục (chương 2 mở ở trang 22).

**[NEW] `CMP-21` Trang mở đầu chương**
- Gồm: header theo màu chương, số chương, tiêu đề, hộp Key words, hộp "In this chapter…", hình + bóng + chú thích, đoạn mở đầu. Khung `GEO-07`.
- Hộp lề và số chương nằm trong cột hộp lề; tiêu đề, hình, chú thích, thân nằm trong cột chữ chính.

**[NEW] `CMP-22` Số chương**
- Glyph của `TYP-NUM`, gốc chữ tại x = **88.95** (recto) / **83.28** (verso) = mép trái hộp lề + 35.09; baseline 173.50 (cao hơn baseline tiêu đề dòng 1 là 2.08 pt).
- Cách vẽ: nét đen 2.0 pt rồi tô trắng đè → viền ngoài ≈1.0 pt.
- Triển khai: LuaLaTeX `\textpdfrender{TextRenderingMode=1,LineWidth=2pt}` rồi in lại tô trắng (TextRenderingMode=0, màu trắng). Xelatex dùng `\special{pdf:literal}`. Số hai chữ số: chưa thấy (WL-20).

**[NEW] `CMP-23` Tiêu đề chương**
- `TYP-CHT`, x = mép trái cột chữ chính (204.09 / 198.42), baseline 175.58 và 222.58.
- Ngắt dòng tham lam theo cột 385.52 pt: "Reviewing number / concepts", "Making sense of / algebra". Không có chữ "Chapter N:" ở đây.

**[NEW] `CMP-24` Hộp Key words**
- Vị trí: x 53.86→190.09 (recto) / 48.19→184.42 (verso), rộng 136.23.
- Thanh tiêu đề: cao 19.88 (y 199.28→219.16), `COL-18`/`COL-20`, **chỉ bo góc trên phải**, bán kính ≈8.5 pt `[ESTIMATED]`; chữ `TYP-KWH` baseline 212.83 (13.55 dưới đỉnh thanh), căn giữa lệch −3.3 pt so với tâm hộp.
- Thân: `COL-19`/`COL-21`, không bóng đổ, không viền. Mục: bullet tại hộp trái + **8.50**, chữ tại +**19.84**; baseline đầu 231.75 (12.63 dưới đỉnh thân); pitch 13.83; baseline cuối cách đáy 13.4–13.6.
- Chiều cao thân = 12.63 + 13.83 × (số từ − 1) + ≈13.5.
- Triển khai: `tcolorbox` với `enhanced`, `sharp corners` + `arc` chỉ cho `northeast` (dùng `sharp corners=downwards`), hoặc TikZ path.

**[NEW] `CMP-25` Hộp "In this chapter you will learn how to:"**
- Hộp (không gồm bóng): x 53.86→186.25 (recto) / 48.19→180.58 (verso), rộng **132.39**; bóng cứng `COL-24` lệch **(+3.68, +3.68)** → tổng bề rộng đúng 136.07 = sidebar.
- Nền gradient ngang `COL-22` → `COL-23` (trái → phải), cùng gradient cho mọi chương (không theo màu chương).
- Tiêu đề: `TYP-LRH`, x = hộp trái + 8.50, hai dòng; baseline đầu 17.36 dưới đỉnh hộp. Từ baseline dòng 2 của tiêu đề đến baseline mục đầu: **16.67**.
- Mục: bullet +8.50 (màu chương), chữ +19.84, `TYP-KWI`; pitch 13.83. Baseline cuối cách đáy hộp 8.4–8.5.
- Ngắt dòng trong mục là cưỡng bức (ví dụ "identify and classify / different types of numbers"); chiều rộng khả dụng của chữ ≈105–112 pt `[ESTIMATED]`.

**[NEW] `CMP-26` Khối hình + bóng + chú thích**
- p.1: ảnh x 284.19→509.52 (225.33 = 79.5 mm), y 251.85→589.81 (337.96 = 119.2 mm); **canh giữa cột chữ chính** (tâm 396.86).
- p.22: tranh x ≈199.8→575.7, y 251.9→567.9 (rộng ≈375.9).
- Bóng `ART-SH`: bắt đầu cách mép ảnh trái/trên +0.90, tỏa ≈12 pt ra phải/dưới. Bóng + ảnh có thể tràn cột chính (p.22: tràn 3.5 pt bên phải).
- Chú thích `TYP-CAP`, x = mép trái cột chữ, baseline đầu cách đáy ảnh **21.70** (p.1) / **19.58** (p.22); cách đáy bóng 9.04 / 7.45.
- Chú thích → đoạn thân: 35.26 (p.1, chú thích 3 dòng) / 32.27 (p.22, 1 dòng).

**[NEW] `CMP-27` Dấu hiệu Extended** (p.22)
- Nhãn "EXTENDED" (`TYP-EXT`), baseline x = 38.02, chữ chạy từ y 724.40 lên 692.87.
- Ngoặc: nét 0.5 pt `COL-09`, dọc x = 39.88; hai cánh dài 20.08 pt (y 677.87→697.95 và 713.95→734.05), mỗi cánh có chân ngắn 5.53 pt hướng vào hộp (tới x = 45.41, cách hộp 2.78) tại đúng mép trên/dưới dải nền, và chân gập 5.10 pt hướng ra (x = 34.78) ở đầu cánh.
- Dải nền: `COL-26`, x 54.40→174.49, y 698.21→713.71, bao quanh mục tiêu cuối ("work with fractional indices."). Đối xứng lề 6.1–6.2 pt hai bên trong hộp.
- Quy tắc: mục chỉ dành cho Extended được đánh dấu bằng dải 5% tint màu chương + ngoặc + nhãn dọc ở lề ngoài bên trái hộp.
- Triển khai: TikZ overlay, nhãn dùng `\rotatebox{90}`.

**[REFINED] `CMP-11` Đoạn thân** và `CMP-17` bullet: xem TYP-BUL, TYP-KEY, GEO-08.

### B4. Lớp 4 — Vi chi tiết (M15)

- Dấu nháy cong đơn `‘speak’` trong thân.
- "22 000-year-old" và "10 cm" dùng dấu cách mảnh (U+2009 hoặc thin space) giữa số và đơn vị/hàng nghìn (p.1: "22 000", "10 cm"). `[ESTIMATED]` thin space.
- Ligature `ﬁ` trong "Coefﬁcient", "ﬁnd".
- Mục tiêu học tập là câu động từ nguyên mẫu không viết hoa đầu và có dấu chấm cuối chỉ ở mục cuối ("…expressions." ở p.22; p.1 mục cuối "with a calculator."). Các mục giữa không dấu chấm.

### B5. Lớp 5 — Quy tắc ẩn và ngoại lệ (M16)

- Hộp Key words **không có bóng**, hộp "In this chapter" **có bóng cứng** (khác nhau có chủ đích).
- Số chương là chữ rỗng (không phải ảnh): vẽ hai lần cùng vị trí.
- Trang 22 có thêm nhãn "EXTENDED"; trang 1 không có. Mục tiêu cuối của chương 2 là Extended.
- Văn bản chương không có dấu chấm cuối ở các mục giữa trong hộp.

---

## C. CONFLICT

| # | Mâu thuẫn | Nguyên nhân | Quy tắc tổng quát |
|---|---|---|---|
| K-1 | Tiêu đề hộp "In this chapter": Formata-Bold (p.1) vs Formata-Medium (p.22) | Không rõ: một chương dùng style cũ hoặc lỗi dàn trang | `[HYPOTHESIS]` Medium là mặc định, p.1 là ngoại lệ; xác minh ở WL-21 |
| K-2 | Khoảng giữa hai đoạn: 17.67 (mở đầu chương) vs 18.00 (frontmatter) | Style đoạn khác ở trang mở đầu chương | `\parskip` 5.67 ở mở đầu chương, 6.0 ở frontmatter |
| K-3 | Khe giữa hộp Key words và hộp "In this chapter": 12.72 vs 18.43 | Đặt tay hoặc neo khác nhau | Dùng giá trị đo theo từng chương; xác minh ở WL-23 |
| K-4 | Rule chân trang olive (frontmatter) vs màu Unit (chương); ảnh header olive vs màu chương | Chủ đích: chương theo bảng màu Unit/chương, frontmatter dùng olive trung tính | Rule và header lấy màu theo ngữ cảnh trang |
| K-5 | Header verso: 2661×576 một mảnh (p.vi, viii) vs 2341×572 + dải 35×572 (p.22) | Bộ ảnh khác nhau (frontmatter vs chương, tint khác nhau) | Coi header là asset theo "chủ đề" (olive, teal, tím…), cùng khung 639×137 pt bleed |
| K-6 | Khoảng từ đáy hình tới chú thích: 21.70 vs 19.58 | Khác loại hình (ảnh JPEG vs vector) hoặc đặt tay | Dùng đáy bóng + 9.0 hoặc đo theo mẫu `[ESTIMATED]` |

Ghi chú nội dung: bản mẫu dùng "Hindu-Arabic", "22 000-year-old" như nguồn. Không lỗi chính tả mới được phát hiện.

---

## D. SCL v3 — DELTA

### D.1 Registry

| Thao tác | ID | Tên | Thông số cốt lõi | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| REFINED | GEO-07 | Lưới ba vùng | hộp lề 136.23 (recto 53.86, verso 48.19); cột chữ như Phần 2 | EXACT | p.1, p.22 |
| NEW | GEO-09 | Bố cục dọc mở đầu chương | số chương baseline 173.50; tiêu đề 175.58/222.58 (47.0); đỉnh hình 251.85 | EXACT | p.1, p.22 |
| REFINED | GEO-08 | Nhịp dọc thân | + `\parskip` 5.67 (17.67) mở đầu chương; mục hộp pitch 13.83 | EXACT | p.22 |
| NEW | COL-18 | Thanh Key words ch1 | `COL-08!80!white` (`#28908A`) | EXACT | p.1 |
| NEW | COL-19 | Thân Key words ch1 | `29.4,0,16.8,0` (`#B4E5D4`) | EXACT | p.1 |
| NEW | COL-20 | Thanh Key words ch2 | `COL-09!80!white` (`#7E3FA1`) | EXACT | p.22 |
| NEW | COL-21 | Thân Key words ch2 | `10.2,16.8,0,0` (`#E3CEEA`) | EXACT | p.22 |
| NEW | COL-22/23 | Gradient hộp "In this chapter" | `#FCDAA7` → `#FDE6D0` (≈`0,15,35,0` → `0,10,18,0`) | ESTIMATED | p.1, p.22 |
| NEW | COL-24 | Bóng cứng hộp | `0,0,0,20` | EXACT | p.1, p.22 |
| NEW | COL-25 | Thuật ngữ khóa | `100,50,0,0` | EXACT (CMYK) | p.22 |
| NEW | COL-26 | Dải Extended | `COL-09!5!white` (`3.45,5,0,0.1`) | EXACT | p.22 |
| PROMOTED | COL-02 | Unit 1 | còn là màu rule chân trang chương | EXACT | p.1, p.22 |
| NEW | TYP-NUM | Số chương | Formata-Medium 113, viền 2.0 pt đen rồi tô trắng | EXACT | p.1, p.22 |
| NEW | TYP-CHT | Tiêu đề chương | Dax-Medium 45.36/47.0 | EXACT | p.1, p.22 |
| NEW | TYP-KWH | Tiêu đề Key words | Formata-Bold 11 trắng | EXACT | p.1, p.22 |
| NEW | TYP-LRH | Tiêu đề hộp mục tiêu | Formata-Bold 11 (p.1) / Medium 11 (p.22); leading 13.2 | EXACT; CONFLICT | p.1, p.22 |
| NEW | TYP-KWI | Mục hộp | Dax-Regular 9/11, pitch 13.83 | EXACT | p.1, p.22 |
| NEW | TYP-CAP | Chú thích hình | MinionPro-Bold 8.5/11 | EXACT | p.1, p.22 |
| NEW | TYP-KEY | Thuật ngữ khóa | MinionPro-Bold 10, `COL-25` | EXACT | p.22 |
| NEW | TYP-EXT | Nhãn EXTENDED | Dax-Regular 9, xoay 90°, `COL-09` | EXACT | p.22 |
| REFINED | TYP-BUL | Bullet | màu = màu chương trong hộp; olive ở frontmatter | EXACT | p.1, p.22 |
| REFINED | ART-H1 | Header cao | tint theo màu chương; verso p.22 = 2341×572 + dải 35×572 | EXACT | p.1, p.22 |
| NEW | ART-SH | Bóng hình | raster index, tỏa ≈12 pt phải/dưới, offset +0.90 | EXACT | p.1, p.22 |
| NEW | ART-FIG | Hình | JPEG CMYK 441×662 (p.1); vector 1178 path (p.22) | EXACT | p.1, p.22 |
| REFINED | CMP-02 | Chân trang | rule = màu Unit; nhãn "Unit N: Chủ đề"; folio Ả Rập 11 pt từ 1 | EXACT | p.1, p.22 |
| NEW | CMP-21 | Trang mở đầu chương | xem GEO-09 | EXACT | p.1, p.22 |
| NEW | CMP-22 | Số chương | gốc x = hộp lề trái + 35.09 | EXACT | p.1, p.22 |
| NEW | CMP-23 | Tiêu đề chương | cột chính, 2 dòng tham lam | EXACT | p.1, p.22 |
| NEW | CMP-24 | Hộp Key words | thanh 19.88, bo góc trên phải ≈8.5, không bóng | EXACT / EST | p.1, p.22 |
| NEW | CMP-25 | Hộp mục tiêu | 132.39 rộng, gradient, bóng +3.68/+3.68, tiêu đề → mục 16.67 | EXACT | p.1, p.22 |
| NEW | CMP-26 | Hình + bóng + chú thích | p.1 canh giữa cột chính; chú thích 21.70/19.58 dưới đáy hình | EXACT | p.1, p.22 |
| NEW | CMP-27 | Dấu hiệu Extended | ngoặc 0.5 pt, nhãn dọc, dải nền 5% | EXACT | p.22 |

### D.2 Global Rules mới / sửa

| ID | Quy tắc |
|---|---|
| BR-10 | `[REFINED]` Chương cũng `openany`: chương mở ngay trang kế tiếp (ch.2 ở verso p.22) |
| BR-16 | Đánh số: La Mã ở frontmatter (iii…viii); Ả Rập từ 1 ở chương 1, liên tục |
| BR-17 | Nhãn chân trang trong chương = "Unit N: Chủ đề (Number, Algebra, …)" |
| BR-18 | Theo ngữ cảnh: màu rule chân trang, màu ảnh header, màu bullet đều lấy từ bảng màu chương/Unit; frontmatter dùng olive |
| BR-19 | Nội dung Extended: đánh dấu bằng dải nền 5% màu chương + ngoặc lề + nhãn dọc "EXTENDED" |
| BR-20 | Số chương là chữ rỗng, không phải ảnh |

### D.3 Watchlist cập nhật cho Phần 4

| ID | Câu hỏi |
|---|---|
| WL-02 | Lề dưới khung chữ, `\abovedisplayskip`/`\belowdisplayskip`, footnote |
| WL-04 | Hộp định nghĩa, ví dụ, worked example, exercise, hộp Tip/Hint trong thân |
| WL-05 | Bộ đếm Exercise/Example/Figure/Table |
| WL-06v | Running header trang verso không mở đầu; trang recto không mở đầu chương |
| WL-07b | Folio và nhãn trên trang không mở đầu chương |
| WL-08, WL-09 | Công thức; hình/bảng/đồ thị thân sách, caption trong thân |
| WL-10, WL-11 | Cột Unit 3 trong TOC; dòng "Examination practice" |
| WL-12a | Kênh alpha của raster (header, corner, bóng) |
| WL-13 | Font thay thế: Dax (Regular/Medium/Bold/Black), Formata (Light/Regular/Medium/Bold), Minion Pro |
| WL-14, WL-15 | Dấu kết chứng minh, ngoặc toán; Index, Glossary, Answers |
| WL-17 | Hộp lề xếp chồng/ngắt trang trong thân |
| WL-18 | Hyphenation và canh đều trong thân |
| WL-19 | Tiêu đề mục (H1/H2/H3), kiểu run-in trong chương |
| WL-20 | Số chương hai chữ số; màu chương 3 (cam) và 4 (đỏ tươi) trong header, Key words, bullet |
| WL-21 | Tiêu đề hộp mục tiêu: Bold hay Medium (chương khác) |
| WL-22 | "Colour panels" cho nội dung Extended trong thân |
| WL-23 | Quy tắc vị trí hộp "In this chapter" so với hộp Key words |
| WL-24 | Chương hết trang: chương kết thúc ở trang nào, có trang trắng không |

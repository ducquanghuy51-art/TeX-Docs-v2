# Cambridge IGCSE Mathematics — PHẦN 2: Introduction (vi–vii) & Acknowledgements (viii) — DELTA / SCL v2

Chế độ: `DELTA`. ID giữ nguyên từ SCL v1 (Phần 1). Đơn vị pt. Nhãn: `[EXACT]` / `[ESTIMATED]` / `[HYPOTHESIS]`.
Trang: vi (verso), vii (recto), viii (verso). Mỗi trang vẫn khổ 637.795 × 799.37 pt.

---

## A. GIẢI MÃ WATCHLIST TỪ PHẦN 1

| WL | Kết quả | Trạng thái |
|---|---|---|
| WL-01 | Chuỗi trang iii→viii luân phiên recto/verso. **Mỗi phần frontmatter mở ngay trang kế tiếp** (Introduction mở ở verso vi, Acknowledgements mở ở verso viii), không trang trắng đệm → `twoside` + **`openany`** (bác bỏ giả thuyết `openright`) | `[RESOLVED]` |
| WL-02 | Lề thân sách và lưới ba vùng xác định (mục B1). Còn thiếu lề dưới khung chữ, `\abovedisplayskip`, footnote | `[RESOLVED một phần]` → giữ `[OPEN]` cho phần còn thiếu |
| WL-03 | Tiêu đề mở đầu phần frontmatter xác định (CMP-03 REFINED). Mở đầu chương đánh số chưa thấy | `[OPEN]` |
| WL-04 | Thấy 4 hộp lề (Rewind, Fast forward, Hint, Tip). Chưa thấy hộp định nghĩa/ví dụ/worked example/exercise | `[OPEN]` |
| WL-05 | Chưa có bộ đếm nào | `[OPEN]` |
| WL-06 | Running header trang recto không phải mở đầu: có (CMP-18). Verso không phải mở đầu chưa thấy | `[RESOLVED recto]` → `[OPEN]` cho verso |
| WL-07 | Nhãn chân trang = tên phần đang chạy; neo cố định (mục B2). Folio Ả Rập chưa thấy | `[RESOLVED nhãn]` → `[OPEN]` cho folio Ả Rập |
| WL-08..09 | Chưa có công thức/hình/bảng | `[OPEN]` |
| WL-10, WL-11 | Không liên quan Phần 2 | `[OPEN]` |
| WL-12 | Ảnh góc `ART-C` là **cùng một raster** dùng ở cả recto lẫn verso, lật gương bằng ma trận đặt (cùng object ID trong mỗi file). Header có **hai biến thể raster theo mặt trang** (mục B2). Kênh alpha vẫn chưa xác minh | `[RESOLVED]` cho gương/biến thể; alpha `[OPEN]` |
| WL-13 | Có thêm font: Minion Pro (Regular/Italic/Bold), Formata-Light, Formata-LightItalic, Wingdings 3. Phương án thay thế vẫn chưa quyết | `[OPEN]` |
| WL-14 | Dấu nháy đơn cong `‘ ’` cho trích dẫn; gạch ngang en có dấu cách ` – ` trong câu. Dấu kết chứng minh, ngoặc toán chưa thấy | `[OPEN]` |
| WL-15 | Không liên quan Phần 2 | `[OPEN]` |

---

## B. NHẬT KÝ DELTA

### B1. Lớp 1 — Hình học, lưới, nhịp dọc (M1)

**[PROMOTED] GEO-02 (lề): ESTIMATED → EXACT**
- Lề trong 53.86–53.90 pt (19.0 mm), lề ngoài 48.19 pt (17.0 mm): khớp mép trái/phải của khung thân sách ở cả ba trang.
- Khung thân sách rộng **535.74 pt (189.0 mm)**: recto 53.86 → 589.60; verso 48.19 → 583.94.
- Độ lệch 5.67 pt giữa recto và verso (đã thấy ở mép trái khối chữ TOC) chính là chênh lệch lề trong/lề ngoài.

**[NEW] GEO-07: lưới ba vùng (trang có hộp lề)**

| Vùng | Verso (vi) | Recto (vii) | Rộng |
|---|---|---|---|
| Cột hộp lề (sidebar) | 48.19 → 184.25 | 53.86 → 189.90 | **136.06 pt (48.0 mm)** |
| Khe | 184.25 → 198.42 | 189.90 → 204.10 | **14.17 pt (5.0 mm)** |
| Cột chữ chính | 198.42 → 583.94 | 204.10 → 589.60 | **385.52 pt (136.0 mm)** |

- Cột hộp lề luôn nằm **bên trái** của khung ở cả recto lẫn verso (không đối xứng gương). `[EXACT]`
- Lề trái cột chữ chính: **70.0 mm** (198.42) trên verso, **72.0 mm** (204.10) trên recto.
- Tham số LaTeX: `\textwidth=136mm`, `\oddsidemargin = 72mm − 1in`, `\evensidemargin = 70mm − 1in`, `\marginparwidth=48mm`, `\marginparsep=5mm`. Dùng `\reversemarginpar` cho trang recto (hoặc `marginnote`/TikZ overlay) để hộp lề nằm trái ở cả hai mặt.
- Trang acknowledgements (viii): không có cột hộp lề, chữ chạy toàn khung 535.74 pt từ 48.19.

**[NEW] GEO-08: nhịp dọc thân sách (Minion Pro 10 pt)**

| Đại lượng | Giá trị |
|---|---|
| `\baselineskip` | **12.00 pt** |
| `\parindent` | **0** |
| Khoảng giữa hai đoạn (baseline-tới-baseline) | **18.00** (= 12 + `\parskip` 6.0) |
| Khoảng giữa hai đoạn có "khoảng trống" đệm | **24.00** (p.vii: "Tip:" → "In this e-book"; p.viii: "Past paper…" → "Cover image…") |
| Khoảng giữa hai mục trong danh sách | **14.83** (= 12 + 2.83) |
| Đoạn cuối trước danh sách → mục đầu | **20.83** |
| Mục danh sách cuối → đoạn kế | **17.95** |
| Tiêu đề (baseline) → dòng chữ đầu | **26.50** (Introduction và Acknowledgements) |
| Mục run-in "Hints:" sau dòng "Helpful guides…" | **14.83** |

- Chữ **canh trái, lề phải răng cưa**; không thấy ngắt dòng có gạch nối cuối dòng trong ~60 dòng đo (`[ESTIMATED]` hyphenation tắt).
- Khoảng 2.83 pt (= 1.0 mm) lặp lại: 13.83 ở TOC (Phần 1), 14.83 ở danh sách. `[EXACT]`
- Dòng chữ đầu trang vii: baseline **78.14**. Trang mở đầu (vi, viii): tiêu đề baseline **120.89**, chữ đầu 147.39.

### B2. Lớp 2 — Token mới (M2, M3, M4, M5)

**Màu mới** — CMYK từ operator vẽ `[EXACT]`; RGB render PDFium chỉ để tham chiếu.

| ID | Vai trò | CMYK (%) | RGB render |
|---|---|---|---|
| `COL-14` | Hộp lề Rewind/Fast forward: tam giác, đầu thanh gradient, đường kẻ dưới, dấu cuối | `6,100,0,26` | `#AF0268` |
| `COL-15` | Nền hộp Hint | `0,3,18.9,0` | `#FEF5CC` |
| `COL-16` | Chữ hộp Hint | `100,98,13.7,16.9` | `#262B71` |
| `COL-17` | Hộp Tip (đường viền, dấu `!`) | `0,41,67,0` | `#F7994E` |

- Chữ "REWIND"/"FAST FORWARD" trắng = `COL-13` (CMYK 0,0,0,0).
- **[REFINED] `COL-12`** (olive `50,31,100,25`, `#687720`): còn là màu dấu đầu dòng bullet (đo từ pixel).
- Gradient thanh Rewind: tuyến tính theo trục ngang, **100% `COL-14` ở đầu trái → ≈5% ở đầu phải** `[ESTIMATED]` (lấy mẫu #B1076B → #F8E6F1). Thanh Fast forward đảo chiều.
- Hộp Hint: đường viền 0.5 pt `COL-14` có trong dữ liệu vẽ nhưng **không hiển thị** trong render → không dựng viền. `[ESTIMATED]`

**Kiểu chữ mới**

| ID | Dùng cho | Font / cỡ | Leading | Màu |
|---|---|---|---|---|
| `TYP-BODY` | Đoạn thân sách, danh sách | MinionPro-Regular **10 pt**; nghiêng MinionPro-It; đậm MinionPro-Bold | 12 | `COL-01` |
| `TYP-NOTE` | Văn bản Rewind / Fast forward | Formata-Light **9 pt** | 12 | `COL-01` |
| `TYP-NOTEL` | Nhãn trong thanh Rewind/Fast forward | Dax-Medium **8 pt**, chữ hoa | n/a | `COL-13` |
| `TYP-HINT` | Văn bản hộp Hint (nghiêng: Formata-LightItalic) | Formata-Light **8.5 pt** | 10 | `COL-16` |
| `TYP-TIPT` | Tiêu đề "Tip" trong hộp Tip | Dax-Medium **16 pt** | n/a | `COL-01` |
| `TYP-BUL` | Dấu `•` cấp 1 | MinionPro-Regular **18 pt** | n/a | `COL-12` |
| `TYP-RUNIN` | Nhãn run-in "Hints", "Tip" | MinionPro-Bold 10 pt (dấu hai chấm **không đậm**) | 12 | `COL-01` |
| `TYP-ARW` | Dấu cuối ghi chú ◄ / ► | Wingdings 3 **9 pt** (mã 0x57 / 0x58) | n/a | `COL-14` |

**[REFINED] `TYP-TTL`:** tiêu đề mở đầu phần frontmatter là Dax-Bold 24 pt, baseline 120.89 (Introduction x=198.42, cột chữ chính; Acknowledgements x=48.19, mép khung).

**Hình học nét mới**
- `RUL-NOTE`: đường kẻ 0.5 pt `COL-14` cuối hộp Rewind/Fast forward, rộng đúng cột hộp lề, nằm 5.92 pt dưới baseline cuối.
- `RUL-TIP`: nét cam `COL-17`, độ dày ≈1.74 pt (xem CMP-16).

**[REFINED] `ART-*` (WL-12)**

| Mặt | Header cao | Header thấp | Dải trái `ART-HL` |
|---|---|---|---|
| Recto | 2663×571 px, x −1.35→637.80, y −1.08→136.0 (p.iii) | 2663×407 px, 639.2×70.0 pt (p.v, p.vii) | **Có** (17.5×69.1 pt) |
| Verso | 2661×576 px, x 0.18→638.85, y −1.14→137.14 (p.vi, p.viii) | 2661×407 px (p.iv) | Không |

- `ART-C` (82.0×43.0 pt): cùng raster, đặt gương ở góc ngoài-dưới: verso x −0.12→81.87, recto x 555.93→637.89, y 757.3→800.3. `[EXACT]`
- `ART-HL` chỉ xuất hiện ở trang recto có header thấp (p.v, p.vii); vắng ở header cao và trang verso.

### B3. Lớp 3 — Thành phần (M6, M7, M9)

**[REFINED] `CMP-02` Chân trang — neo vị trí `[PROMOTED]` HYPOTHESIS → EXACT**
- Nhãn = **tên phần đang chạy** ("Contents", "Introduction", "Acknowledgements").
- Verso: nhãn bắt đầu cố định tại **x = 79.94** (không phụ thuộc độ rộng folio: "iv", "vi", "viii" đều 79.94). Folio canh trái tại 48.19.
- Recto: nhãn kết thúc cố định tại **x = 556.23** (khớp p.iii, v, vii). Folio canh phải tại 589.61.
- Baseline nhãn: recto 777.13, verso 777.22 (±0.1). Baseline folio: recto 778.72, verso 778.11.

**[REFINED] `CMP-03` Tiêu đề mở đầu phần** → xem `TYP-TTL`. Áp dụng cho Contents, Introduction, Acknowledgements.

**[NEW] `CMP-11` Đoạn thân sách (BODY)**
- `TYP-BODY`, canh trái, ragged-right, không thụt đầu dòng, `\parskip` 6.0.
- Nhấn mạnh: đậm cho từ khóa (suggested, authors’, Please note, not, same, in addition to); nghiêng cho tên sách/tổ chức và nhấn nhẹ (*real*, *style*, *all*, *both*, *and*).
- Dấu nháy cong đơn `‘ ’` cho thuật ngữ (‘Rewind’, ‘drill’). Gạch ngang en có dấu cách ở hai đầu (` – `) trong câu. Dùng dấu gạch nối `-` trong "Units 1-3", "units 4-6" (xem Conflict).

**[NEW] `CMP-12` Cột hộp lề (sidebar)**
- Vị trí và kích thước: xem GEO-07. Nội dung xếp dọc, mỗi hộp neo vào một dòng của cột chính: **đỉnh hộp = baseline dòng neo − 6.6 pt** (Rewind 6.70, Fast forward 6.58, Hint 6.55; Tip 7.27).
- Khoảng cách tối thiểu giữa hai hộp liền kề đo được: 20.13 pt (Rewind → Fast forward). Hành vi khi đụng nhau: chưa thấy.

**[NEW] `CMP-13` Ghi chú Rewind**
- Tam giác trái (`COL-14`) 9.43×11.41 pt tại x 48.52→57.95, y 218.69→230.10 (mũi trỏ sang trái). Khe trắng ≈1.2 pt, rồi thanh gradient từ x≈59.1 đến 184.25, cao 11.41.
- Nhãn "REWIND": `TYP-NOTEL`, x 63.35, baseline 227.16 (giữa thanh theo chiều dọc).
- Văn bản `TYP-NOTE`: baseline đầu **10.66** dưới đáy thanh; x = 48.52; cuối câu có 1 dấu cách + ◄ (`TYP-ARW`).
- `RUL-NOTE`: 5.92 dưới baseline cuối.
- Chiều cao hộp (đỉnh thanh → đường kẻ): 39.99 pt (văn bản 2 dòng).

**[NEW] `CMP-14` Ghi chú Fast forward** — đảo gương của Rewind:
- Thanh gradient từ 48.19 (≈2%) đến đầu phải (100% `COL-14`); tam giác phải tại x 174.90→184.32, y 278.81→290.22 (mũi trỏ sang phải).
- Nhãn "FAST FORWARD" canh phải, kết thúc tại x 169.36, baseline 287.38. Văn bản x = 48.19, baseline đầu 301.14 (10.92 dưới đáy thanh), dấu cuối ►. Đường kẻ tại y 355.06 (5.92 dưới baseline cuối 349.14).

**[NEW] `CMP-15` Hộp Hint**
- Chữ nhật `COL-15`: x 48.19→184.25, y 623.67→657.03 (136.06 × 33.36). Không viền hiển thị.
- Văn bản `TYP-HINT`: x = 53.19 (thụt 5.0 mm→ 5.0 pt), baseline đầu 14.86 dưới đỉnh hộp, baseline cuối 8.50 trên đáy hộp.

**[NEW] `CMP-16` Hộp Tip** (trang vii)
- Màu `COL-17`. Hình chữ "[" mở bên phải, nét ≈1.74 pt:
  - Cạnh trên: x 53.81→189.90 tại y 70.87.
  - Cạnh phải: đi xuống đến y 147.24 rồi dừng (không chạm cạnh dưới, khe ≈19.9 pt).
  - Cạnh trái: nét thẳng x 57.95→≈59.7, từ y 115.30 đến 168.17.
  - Cạnh dưới: x 57.95→189.85, y 166.33→168.07.
- Dấu `!` nằm trên cạnh trái, trung tâm x ≈ 58.9: thanh hình nêm y 70.87→≈97 (rộng ≈10 pt ở đỉnh, thu nhỏ dần `[ESTIMATED]`) + chấm tròn Ø 10.0 pt tại x 54.04→64.04, y 100.03→109.98. Chấm đến đầu cạnh trái: 5.3 pt.
- Tiêu đề "Tip" `TYP-TIPT` tại x 71.25, baseline 89.22 (18.35 dưới đỉnh hộp). Văn bản `TYP-BODY` x = 72.07, baseline đầu 101.22 (12.0 dưới tiêu đề), 6 dòng, baseline cuối 161.22 (5.1 trên cạnh dưới).
- Chiều cao: 97.3 pt (70.87 → 168.17). Ngắt trang giữa hộp: chưa thấy.
- Triển khai: `tikz` vẽ path "[" + `!`; không dùng `tcolorbox` frame chuẩn vì cạnh phải bị cụt.

**[NEW] `CMP-17` Danh sách gạch đầu dòng**
- Cấp 1: dấu `•` (`TYP-BUL`, `COL-12`) tại **x = cột chữ + 5.66**; chữ bắt đầu **cột chữ + 19.84 pt (7.0 mm)**. Baseline dấu thấp hơn baseline chữ **2.0 pt**.
- Cấp 2: dấu en dash `–` (Minion 10 pt đen) tại cột chữ + 19.84; chữ bắt đầu **+34.0 pt** (hang 14.17 = 5.0 mm). Dòng tiếp thụt bằng vị trí chữ.
- Khoảng dọc: xem GEO-08.
- Triển khai: `enumitem` với `leftmargin`, `labelsep`, `itemsep=2.83pt`, nhãn là `\raisebox{-2pt}{\fontsize{18}{18}\selectfont\color{COL12}\textbullet}`.

**[NEW] `CMP-18` Running header** (trang recto không phải mở đầu)
- Chữ = tên phần ("Introduction"), `Formata-Regular 9 pt` đen, canh phải tại **589.61** (lề ngoài), baseline **45.91**, nằm trên ảnh header thấp.
- Header **không có** trên trang mở đầu (iii, vi, viii).
- Verso: ký tự trống ẩn ở p.iv (x=48.19) và p.v (x=584.35, canh phải) từ Phần 1 xác nhận vị trí khe header: canh **mép ngoài**.

**[NEW] `CMP-19` Khối ghi công (Acknowledgements)**
- Câu dẫn đậm (MinionPro-Bold 10 pt, 2 dòng, baseline 147.39, 159.39) → cách 18.0 → đoạn thường 1 dòng (177.39) → cách 24.0 → khối nguồn ảnh 8 dòng (201.39…297.39), mỗi dòng cách 12.0.
- Toàn bộ canh trái, chạy hết khung 535.74 pt. Định dạng mục: `p. N Tên/Nguồn;` hoặc `pp. N, M, K Nguồn;` phân cách bằng dấu chấm phẩy + dấu cách; dấu `©` giữ nguyên.
- Dòng cuối không kết thúc bằng dấu chấm.

**[NEW] `CMP-20` Đoạn run-in nhãn**
- "Hints" / "Tip" đậm + dấu hai chấm thường + dấu cách + câu thường. Xếp như mục danh sách không dấu đầu dòng (14.83).

### B4. Lớp 4 — Vi chi tiết (M15)

- Dấu nháy cong đơn `‘ ’` cho trích dẫn thuật ngữ; `’` làm dấu sở hữu ("authors’", "Teacher’s").
- Ligature `ﬁ`, `ﬂ` dùng trong thân (coefﬁcient, ﬁnd, reﬂect).
- Gạch ngang en có dấu cách ở hai đầu: "one for Extended – to offer".
- "Units 1-3" và "units 4-6" dùng **gạch nối `-`**, khác với TOC (en dash). `[CONFLICT]` mức nội dung (xem C).
- Câu cuối trang vii **không có dấu chấm**: "support and advice". Lỗi nội dung của bản gốc, ghi lại cho bộ test.
- "IGSCE" (không phải "IGCSE") trong câu trang vii. Lỗi chính tả của bản gốc.
- Dấu cuối ghi chú: ◄ (Rewind), ► (Fast forward), cỡ 9 pt `COL-14`, cách chữ 1 dấu cách.

### B5. Lớp 5 — Quy tắc ẩn và ngoại lệ (M16)

- Văn bản của hộp lề căn lề trái cột hộp lề: Rewind x=48.52, Fast forward x=48.19 (lệch 0.33, nhiễu).
- Trang vi và vii có khoảng trống dưới cùng (bản gốc không dùng "blank" hay chữ đệm).
- Tên hộp: Rewind, Fast forward, Hint, Tip. Nội dung Tip được tác giả ghi rõ không thuộc University of Cambridge International Examinations Syndicate (chi tiết nội dung, không phải thiết kế).

---

## C. CONFLICT

| # | Mâu thuẫn | Nguyên nhân | Quy tắc tổng quát |
|---|---|---|---|
| C-1 | Baseline "Contents" 120.49 (p.iii) vs "Introduction"/"Acknowledgements" 120.89 (p.vi, p.viii): Δ0.40 | Khung tiêu đề TOC dàn riêng; hai mẫu kia khớp nhau | Dùng 120.89 cho mọi mở đầu phần; TOC dùng 120.49 `[ESTIMATED]` |
| C-2 | Baseline folio recto 778.72 vs verso 778.11 (Δ0.61); baseline nhãn 777.13 vs 777.22 (Δ0.09) | Master page recto/verso riêng, sai lệch dưới 1 pt | Cấu hình hai giá trị theo mặt trang |
| C-3 | "Units 1-3" (gạch nối) trong thân vs "Units 1–3" (en dash) ở TOC | Khác ngữ cảnh (soạn tay trong thân, dàn riêng trong TOC) hoặc lỗi dàn trang | TOC: en dash; thân: giữ đúng ký tự của nội dung nguồn |
| C-4 | Phần 1 gợi ý lệch 5.67 pt giữa recto/verso của khối TOC là "bất đối xứng" | Thực chất là lề trong 53.86 vs lề ngoài 48.19 | Giải thích bằng GEO-02; không còn xung đột |
| C-5 | Hộp lề (sidebar) nằm trái ở cả hai mặt trang | Thiết kế có chủ đích: không đối xứng gương | Nhận diện bằng `marginpar` đảo ở recto |

---

## D. SCL v2 — DELTA

### D.1 Registry (chỉ dòng thêm/sửa so với SCL v1)

| Thao tác | ID | Tên | Thông số cốt lõi | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| PROMOTED | GEO-02 | Lề | in 53.86–53.90 / out 48.19 pt; khung thân 535.74 pt | EST→EXACT | vi–viii |
| NEW | GEO-07 | Lưới ba vùng | sidebar 136.06 + khe 14.17 + chính 385.52; sidebar luôn bên trái; trái cột chính 198.42 (verso) / 204.10 (recto) = 70 / 72 mm | EXACT | vi–vii |
| NEW | GEO-08 | Nhịp dọc thân | 12 pt; `\parskip` 6.0; 18.0 / 24.0 giữa đoạn; 14.83 giữa mục; 20.83 trước, 17.95 sau danh sách; tiêu đề→chữ 26.5 | EXACT | vi–viii |
| NEW | COL-14 | Magenta hộp lề | CMYK `6,100,0,26` (`#AF0268`) | EXACT | vi |
| NEW | COL-15 | Nền Hint | `0,3,18.9,0` (`#FEF5CC`) | EXACT | vi |
| NEW | COL-16 | Chữ Hint | `100,98,13.7,16.9` (`#262B71`) | EXACT | vi |
| NEW | COL-17 | Cam Tip | `0,41,67,0` (`#F7994E`) | EXACT | vii |
| REFINED | COL-12 | Olive | + màu dấu đầu dòng `•` | EXACT | vii |
| REFINED | TYP-TTL | Tiêu đề mở đầu phần | Dax-Bold 24; baseline 120.89 (TOC 120.49); x = cột chính (Intro) hoặc mép khung (Ack) | EXACT | vi, viii |
| NEW | TYP-BODY | Thân | MinionPro-Regular/It/Bold 10/12, đen, ragged-right | EXACT | vi–viii |
| NEW | TYP-NOTE | Văn bản ghi chú | Formata-Light 9/12 | EXACT | vi |
| NEW | TYP-NOTEL | Nhãn thanh | Dax-Medium 8, chữ hoa, trắng | EXACT | vi |
| NEW | TYP-HINT | Văn bản Hint | Formata-Light 8.5/10, `COL-16` | EXACT | vi |
| NEW | TYP-TIPT | Tiêu đề Tip | Dax-Medium 16, đen | EXACT | vii |
| NEW | TYP-BUL | Dấu bullet | MinionPro 18 pt, `COL-12`, hạ 2.0 pt | EXACT | vii |
| NEW | TYP-RUNIN | Nhãn run-in | MinionPro-Bold 10 (dấu hai chấm thường) | EXACT | vi–vii |
| NEW | TYP-ARW | Dấu cuối ghi chú | Wingdings 3 9 pt, `COL-14` | EXACT | vi |
| NEW | RUL-NOTE | Kẻ cuối ghi chú | 0.5 pt `COL-14`, rộng 136.06, cách baseline cuối 5.92 | EXACT | vi |
| NEW | RUL-TIP | Viền Tip | ≈1.74 pt `COL-17`, dạng "[" | EXACT / EST | vii |
| REFINED | ART-H1/H2/HL | Header | hai biến thể raster theo mặt: recto 2663 px, verso 2661 px; `ART-HL` chỉ ở recto header thấp | EXACT | vi–viii |
| PROMOTED | ART-C | Ảnh góc | cùng raster, đặt gương; HYPOTHESIS→EXACT | EXACT | vi–vii |
| REFINED | CMP-02 | Chân trang | nhãn = tên phần; verso x0=79.94, recto x1=556.23; folio baseline recto 778.72 / verso 778.11 | EXACT | vi–viii |
| REFINED | CMP-03 | Tiêu đề mở đầu | áp dụng cho Contents, Introduction, Acknowledgements | EXACT | vi, viii |
| NEW | CMP-11 | Đoạn BODY | xem GEO-08 / `TYP-BODY` | EXACT | vi–viii |
| NEW | CMP-12 | Cột hộp lề | đỉnh hộp = baseline neo − 6.6 | EXACT | vi–vii |
| NEW | CMP-13 | Rewind | thanh gradient `COL-14` 100%→≈5%, tam giác trái, ◄ cuối | EXACT / EST | vi |
| NEW | CMP-14 | Fast forward | đảo gương Rewind; ► cuối | EXACT / EST | vi |
| NEW | CMP-15 | Hint | nền `COL-15`, 136.06×33.36, chữ `COL-16` | EXACT | vi |
| NEW | CMP-16 | Tip | hộp "[" cam, dấu `!`, 97.3 pt cao | EXACT / EST | vii |
| NEW | CMP-17 | Danh sách bullet | `•` +5.66; chữ +19.84; cấp 2 `–` +19.84, chữ +34.0 | EXACT | vii |
| NEW | CMP-18 | Running header | Formata 9, canh mép ngoài, baseline 45.91; không ở trang mở đầu | EXACT (recto) | vii |
| NEW | CMP-19 | Khối ghi công | câu dẫn đậm → 18 → đoạn thường → 24 → khối nguồn 8 dòng | EXACT | viii |
| NEW | CMP-20 | Đoạn run-in | "Hints"/"Tip" đậm + đoạn, cách 14.83 | EXACT | vi–vii |

### D.2 Global Rules mới / sửa

| ID | Quy tắc |
|---|---|
| BR-05 | `[REFINED]` Ảnh góc ở góc ngoài-dưới, cùng raster, gương bằng ma trận |
| BR-10 | Frontmatter: `twoside`, `openany`; mỗi phần mở ngay trang kế tiếp |
| BR-11 | Trang mở đầu phần: không running header; có tiêu đề Dax-Bold 24 + header cao 137 pt |
| BR-12 | Trang không mở đầu: header thấp 70 pt + running header canh mép ngoài (recto thấy) |
| BR-13 | Sidebar nằm bên trái khung ở cả recto và verso |
| BR-14 | Hộp lề neo vào dòng chữ chính: đỉnh hộp = baseline dòng neo − 6.6 pt |
| BR-15 | Khoảng cách 2.83 pt (1 mm) là hằng số cộng thêm cho các khoảng giữa mục danh sách/TOC |

### D.3 Watchlist cập nhật cho Phần 3

| ID | Câu hỏi |
|---|---|
| WL-02 | Lề dưới khung chữ, `\abovedisplayskip`/`\belowdisplayskip`, footnote |
| WL-03 | Mở đầu chương đánh số: tiêu đề, số chương, màu chu kỳ 4 |
| WL-04 | Hộp định nghĩa, ví dụ, worked example, exercise; "colour panels" đánh dấu nội dung Extended |
| WL-05 | Bộ đếm Exercise/Example/Figure/Table |
| WL-06v | Running header trang verso không mở đầu |
| WL-07a | Folio Ả Rập (thân sách) và nhãn chân trang trong chương |
| WL-08, WL-09 | Công thức; hình/bảng/đồ thị/caption |
| WL-10, WL-11 | Cột Unit 3 trong TOC; dòng "Examination practice" |
| WL-12a | Kênh alpha của raster header/corner |
| WL-13 | Font thay thế: Dax, Formata (Regular/Light), Minion Pro |
| WL-14 | Dấu kết chứng minh, ngoặc toán, tham chiếu chéo |
| WL-15 | Index, Glossary, Answers |
| WL-16 | Đánh dấu nội dung Extended: "colour panels", câu hỏi "shaded" (đề cập trong văn bản) |
| WL-17 | Hộp lề: xếp chồng khi đụng nhau, ngắt trang, tần suất Rewind/Fast forward/Hint/Tip |
| WL-18 | Ngắt dòng có gạch nối ở thân sách (hyphenation) và canh đều hai bên hay không |
| WL-19 | Tiêu đề mục trong chương (H1/H2/H3), kiểu run-in |

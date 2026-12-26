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

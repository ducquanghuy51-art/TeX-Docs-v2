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

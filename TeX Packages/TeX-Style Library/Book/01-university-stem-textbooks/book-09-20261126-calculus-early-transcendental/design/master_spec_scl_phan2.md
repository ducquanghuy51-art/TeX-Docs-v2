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

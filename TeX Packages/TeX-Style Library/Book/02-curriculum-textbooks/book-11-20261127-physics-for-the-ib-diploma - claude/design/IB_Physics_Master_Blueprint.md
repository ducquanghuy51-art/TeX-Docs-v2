# MASTER BLUEPRINT · *Physics for the IB Diploma*
### Đặc tả hợp nhất Phần 1–7 · Master Spec và SCL cuối (CHECKPOINT)

**Đích:** bộ `.cls` / `.sty` cho LuaLaTeX hoặc XeLaTeX.

## 0. Cách dùng tài liệu

### 0.1 Thứ bậc hiệu lực
1. Tài liệu này **thay thế** bảy file `Part01…Part07` khi viết code. Chỉ giá trị **còn hiệu lực** nằm trong phần thân.
2. Giá trị đã bị thay thế được ghi ở Phụ lục C (nhật ký hợp nhất). **Không dùng** chúng để code.
3. Bảy file gốc được giữ làm hồ sơ bằng chứng.
4. Các mục `MG-*` là phát hiện **mới trong lúc hợp nhất**. Chúng không có trong bảy file gốc.

### 0.2 Mục lục
| Khối | Nội dung |
|---|---|
| §0 | Cách dùng, cơ sở đo, hiệu chuẩn |
| A | Khung Master Spec (địa chỉ cố định) |
| §1 | Khổ trang, lưới, nhịp dọc |
| §2 | Design Tokens: màu, chữ, hình học |
| G | Global Rules `GR-*` |
| R | **Bảng rà soát độ tin cậy** (cần bạn chốt) |
| §3 | Thành phần `CMP-01…56` |
| §4 | Vi chi tiết `MIC-01…30` |
| §5 | Quy tắc ẩn, ngoại lệ, sổ mâu thuẫn `CF-*`, lỗi nguồn |
| §6 | Công thức LaTeX và trạng thái kiểm chứng |
| §7 | Kiến trúc triển khai và thứ tự xây dựng |
| Phụ lục | A: kiểm chứng · B: lịch sử Watchlist · C: nhật ký hợp nhất · D: phạm vi đối chiếu |

### 0.3 Nhãn độ tin cậy
| Nhãn | Nghĩa |
|---|---|
| `[EXACT]` | Đọc trực tiếp: chữ, cấu trúc, thứ tự, kiểu canh. Với số đo, "EXACT (px)" nghĩa là đo trực tiếp trên pixel (sai số ±1–2 px); **quy đổi sang bp vẫn phụ thuộc CAL-A** |
| `[ESTIMATED]` | Ước lượng theo mốc quy chiếu |
| `[HYPOTHESIS]` | Chưa đủ bằng chứng |

### 0.4 Ground truth và cơ sở đo
- `[EXACT]` Người dùng không cung cấp thông số Ground Truth.
- `[EXACT]` Mọi trang là **một ảnh raster 1569×2032 px** (JPEG; trang mở chương được trích ra dạng PNG). Lớp chữ OCR (font `Untitled`, cỡ dao động ngay trong một dòng) **không dùng làm số đo**. Không đọc được tên font, cỡ chữ hay màu vector từ PDF. Ảnh đặt thụt 36 đơn vị so với trang PDF. Các file đã tách có `Producer: PDFium`.
- `[EXACT]` Sách đầy đủ trong `raw/` có 601 trang, khổ trang PDF 1569×2032, không có font ở trang 1–12 (chỉ kiểm metadata). Ảnh của TOC (PDF 4–6), Introduction (7–8), trang mở Ch 1 (10), thân Ch 1 (11–27), thi Ch 1 (28–29) và thân Ch 3 (118–128) trùng từng byte (MD5). Answers, Glossary, Acknowledgements, Index cũng trùng. Với phần thân và hậu sách: **trang PDF = trang in + 9**.
- Hai file "Chapter content" **không mã hoá** (`pdfinfo`: `Encrypted: no`), dù công cụ đọc PDF báo có mật khẩu. Ảnh được trích bằng PyMuPDF.
- **Chữ nguồn phải lấy từ ảnh, không lấy từ OCR** (ví dụ OCR đọc ký hiệu giây thành `S` hoa).
- Phần sau đo trên ảnh gốc 1569 px, không đo trên bản in thụt 36 đơn vị.

| Phần | Phạm vi | Trang in |
|---|---|---|
| P1 | TOC (3 trang) | iv (suy ra), v, vi |
| P2 | Introduction (2) | vii (suy ra), viii |
| P3 | Trang mở Ch 1 (1) | trang 1 · thêm bằng chứng **[FULL-p9]** = trang `ix` trống |
| P4 | Thân Ch 1 (17), Ch 3 (11) | 2–18, 109–119 |
| P5 | Câu hỏi thi Ch 1 (2) | 19–20 |
| P6 | Answers (7). Trang 552–560 không có trong hai file | 548–551, 561–563 |
| P7 | Glossary (16), Acknowledgements (2), Index (3, **chỉ tới "farad (F)"**) | 565–580, 581–582, 583–585 |

### 0.5 CAL-A · Hiệu chuẩn `[HYPOTHESIS]`
- Chiều rộng trang = **612 bp**, nên **1 px = 0.390057 bp**. Trang = **612 × 792.6 bp** (215.9 × 279.6 mm).
- Mốc: tỷ lệ ảnh 0.7722, lệch 0.07% so với US Letter (0.7727). CAL-A cho nhịp mục lục 15.1 bp, gần mức dàn trang 15 pt.
- Nếu khổ in thật khác: nhân **mọi** giá trị bp với `W_thật_bp / 612`. Số đo px không đổi.
- Trong LaTeX dùng đơn vị `bp`, không dùng `pt`. Khai báo mọi kích thước qua hệ số `\ibScale` (mặc định 1).

### 0.6 Hệ toạ độ
- `px`: gốc ở góc trên trái trang, trục y hướng xuống.
- **L₀** = mép trái khối trang: **132 px (recto)**, **165–166 px (verso)**.
- **L** = mép trái cột chữ: **391 px (recto)**, **424 px (verso)**. **R** = L + 1012.
- Trang chẵn là verso, trang lẻ là recto `[EXACT]`.

---

## A. Khung Master Spec (địa chỉ cố định)

| Mục | Nhóm thành phần | Trạng thái cuối |
|---|---|---|
| §1 | Geometry, lưới, nhịp dọc | Đủ cho các loại trang đã thấy |
| §2.1 | Token màu | `COL-00…29` |
| §2.2 | Token chữ | Đủ vai trò; tên font gốc chưa biết |
| §2.3 | Token nét, hình học | `GEO-01…14` |
| §3.1 | Frontmatter và ToC | Đủ |
| §3.2 | Header / Footer / Folio | Đủ (không có footer) |
| §3.3 | Trang mở chương | Một mẫu recto |
| §3.4 | Phân cấp tiêu đề | Đủ 5 cấp và chủ đề NoS |
| §3.5 | Khối nội dung | Đủ; ngắt trang của hộp chưa thấy |
| §3.6 | Câu hỏi tự đánh giá, câu hỏi thi | Paper 1; **đề Paper 2 chưa thấy** |
| §3.7 | Công thức, ký hiệu, đơn vị | Đủ bố cục; font toán chưa xác định |
| §3.8 | Hình, đồ thị, ảnh, caption | Đủ |
| §3.9 | Bảng | Đủ; bảng ngắt trang chưa thấy |
| §3.10 | Đoạn văn, danh sách | Đủ |
| §3.11 | Cột lề | Đủ |
| §3.12 | Backmatter | Answers, Glossary, Ack, Index (A–F). **Appendix chưa thấy** |
| §4 | Vi chi tiết typography | `MIC-01…30` |
| §5 | Quy tắc ẩn, ngoại lệ | Đủ |
| §6 | Ánh xạ LaTeX | Công thức rời, chưa thành class |

---

# §1. KHỔ TRANG, LƯỚI, NHỊP DỌC

## 1.1 PAGE-01 · Hai mặt và lề ngang

| Đại lượng | px | bp | Trạng thái |
|---|---|---|---|
| Lề trong (inner) | 132–133 | **51.5** | EXACT (px) |
| Lề ngoài (outer) | 165–166 | **64.5** | EXACT (px) |
| Khối trang (= dài rule header) | 1270–1271 | **495.8** | EXACT (px) |

- `twoside` `[EXACT]` theo px: hai mặt đối xứng gương, mép chữ lệch đúng 33–34 px.
- Rule recto: x = 132 → 1403. Rule verso: 165.5 → 1436.
- Kiểm chéo: 612 − 51.5 − 64.5 = 496 bp.
- Khổ trang theo CAL-A.

## 1.2 PAGE-02 · Lưới "cột lề + cột chữ" (FM, thân chương, Acknowledgements)

> **Hiệu chỉnh Giai đoạn 1 (2026-11-28, giá trị đang dùng trong code).** Dựng với gốc cột 101.4 bp làm chữ lệch phải đúng 2.0 px trên cả ba trang viii, 2, 3, vì giá trị đó suy từ mép nét chữ. Giá trị dùng: **gốc cột 100.6 bp** (≈257.8 px), **cột chữ 395.2 bp** (≈1013 px), khối 495.8 bp, **lề ngoài 64.4 bp**, cao giấy **792.56 bp**. Gốc hình học: recto 389.9 px, verso 423.0 px; mép mực dựng ra 390.9 / 423.9 so với gốc 390.9 / 424.2. Các số 101.4 / 394.5 / 152.9 / 165.9 trong bảng dưới và ở §3, §6 là **số đo trước hiệu chỉnh**.

| Đại lượng | px | bp | Trạng thái |
|---|---|---|---|
| Cột lề (từ L₀) | 0 → 231 | 90.1 | EXACT (px) |
| Khe giữa nhãn và cột chữ | 29–30 | 11.3–11.5 | EXACT (px) |
| Gốc cột chữ (từ L₀) | ≈260 (đo 259–260) | **101.4** | ESTIMATED |
| Cột chữ | ≈1012–1013 | **394.5** | EXACT (px, lệch ≤ 3) |
| Cột chữ bắt đầu từ mép giấy, recto | 391 | **152.9** | EXACT (px) |
| Cột chữ bắt đầu từ mép giấy, verso | 424 | **165.9** | EXACT (px) |
| Lề phải còn lại | — | recto 64.6; verso 51.6 | suy ra |
| ToC: trục mép phải số trang (từ L₀) | 1177–1178 | 459.5 | EXACT (px) |
| ToC: từ số trang đến mép phải khối | 93 | 36.3 | EXACT (px) |
| ToC: độ rộng dòng mục (cột chữ → trục số) | 918 | 358 | ESTIMATED |

- Cột lề **nằm trong** khối trang và **luôn ở bên trái** trên cả hai mặt. Nó **không lật gương** `[EXACT]`. Vật thể trong cột lề dịch theo khối (33 px).
- Vì vậy lề trái của cột chữ không phải cặp inner/outer đối xứng. Phải gán trực tiếp `\oddsidemargin` và `\evensidemargin` (§6.1). Không dùng `\marginpar` (GR-12).
- Cột chữ kết thúc đúng tại mép phải rule.
- Đoạn ghi chú trong ToC dùng đúng bề rộng cột chữ (được lấn qua trục số trang).

## 1.3 Các lưới khác

### PAGE-03 · Vùng header
| Mốc (từ mép trên trang) | px | bp |
|---|---|---|
| Baseline header | 130 | 50.7 |
| Rule: mép trên → mép dưới (**giá trị hiệu lực**, theo độ phủ, GEO-01) | 137.3 → 142.5 | 53.6 → 55.6 |
| Đỉnh chữ hoa đầu trang | 180–182 | ≈70.4 |
| Mép trên rule cách baseline header | ≈7 | 2.7 |

### PAGE-05 · Lưới "toàn khối" của phần câu hỏi thi
- **Toàn khối 495.8 bp, một cột, không cột lề** `[EXACT]` (dòng dài nhất 134→1402 ở recto, tới 1435 ở verso). Khối vẫn dịch theo parity.

| Trục (từ L₀) | px | bp |
|---|---|---|
| Nhãn `Qn`, tiêu đề phụ | +2 (đệm bên của chữ) | 0 |
| Gốc chữ đề, chữ cái phương án | +58–60 | **22.6** |
| Chữ phương án | +95–97 | **37.0** (= 22.6 + 14.4) |
| Bề rộng dòng đề | 1213 | 473 |

### PAGE-06 · Lưới 3 cột (đáp án tự đánh giá, Index)
| Đại lượng | px | bp | Trạng thái |
|---|---|---|---|
| Gốc cột từ L₀ | 0 / 434–435.5 / 868.5–871 | 0 / ≈169.9 / ≈339.7 | EXACT (px) |
| Gốc đo được, recto | 133 / 567–569 / 1001–1004 | | EXACT |
| Gốc đo được, verso | 166–167 / 600–603 / 1034–1038 | | EXACT |
| Rộng cột | ≈399.5 | **155.9** | ESTIMATED (từ `3w + 2g = 1271`) |
| Khe | ≈36 | **14** | ESTIMATED |

### PAGE-07 · Lưới 2 cột (đáp án câu hỏi thi, Glossary)
| Đại lượng | px | bp | Trạng thái |
|---|---|---|---|
| Gốc cột từ L₀ | 0 / 651–653 | 0 / ≈254.7 | EXACT (px) |
| Rộng cột | ≈618 | **241** | ESTIMATED |
| Khe | ≈35 | **13.7** | ESTIMATED |

### Chung cho PAGE-06 và PAGE-07 `[EXACT]`
- Toàn khối, không cột lề, không đường kẻ phân cột.
- Canh trái, mép phải so le, không thấy gạch nối.
- Đổ **tuần tự** cột 1 → 2 → 3, **không cân đáy** (trang 549: 1883 / 1868 / 1876).
- Tiêu đề trong phần nằm **trong cột**, không trải ngang. Ngoại lệ là tiêu đề mở (CMP-42).
- LaTeX: `multicols*` cùng `\raggedcolumns`. `multicols` thường sẽ cân cột ở trang cuối.

### Bảng chọn lưới theo loại trang
| Loại trang | Lưới | Gốc tiêu đề mở | Khối CMP-01 |
|---|---|---|---|
| Contents | PAGE-02 (kèm trục số trang) | cột chữ | có |
| Introduction | PAGE-02 | cột chữ | có |
| Trang mở chương | PAGE-02 | cột chữ | có (biến thể có số) |
| Thân chương | PAGE-02, kèm vùng 2 cột cục bộ (CMP-36) | — | — |
| Câu hỏi thi | PAGE-05 | — | — |
| Answers tự đánh giá / đáp án thi | PAGE-06 / PAGE-07 | mép khối | không |
| Glossary / Index | PAGE-07 / PAGE-06 | mép khối | không |
| Acknowledgements | PAGE-02, một cột, cột lề trống | cột chữ | không |

## 1.4 PAGE-04 · Hệ dọc

### Mốc quan sát `[EXACT]` (px)
| Mốc | px | bp |
|---|---|---|
| Đỉnh chữ đầu trang | 179–181 | 70.4 |
| Baseline đầu, trang thân (đo ở p8, p115) | 200 | 78.0 |
| Baseline đầu: FM trang tiếp / Answers và Glossary trang tiếp / trang thi 20 | 195 / 198–199 / 199 | 76.1 / 77.4 |
| Baseline đầu khi trang mở bằng tiêu đề chương đáp án | 212 | 82.7 |
| Cột đầy Glossary: baseline đầu → cuối | 198 → 1912 (1714 px = 60 bước 28.57 px) | **61 dòng** ở 11.12 bp |
| Cột đầy Glossary: nét thấp nhất (lặp nhiều trang) | 1917 | 748 |
| Baseline thấp nhất, thân chương | 1918 (trang 114) | 748.1 |
| Baseline thấp nhất, trang thường mọi phần | **1921** (Answers) | 749.3 |
| Nét thấp nhất, trang thường mọi phần | **≤ 1926** | 751.2 |
| Nét thấp nhất, trang mở chương (đáy bảng) | **1946** | 759 |
| Các mẫu khác: ToC / Introduction / trang thi 19 | 1816 / 1879 / 1902 | |
| Trang thi 20 dừng sớm, để trống phần còn lại | 1092 | |
| Mép phải dài nhất, Introduction: recto / verso | x 1402 / 1433 | |

### Mốc dọc riêng của ToC (đo từ mép trên trang)
| Mốc | px | bp |
|---|---|---|
| Baseline header | 130 | 50.7 |
| Đỉnh chữ hoa dòng đầu, trang tiếp theo | ≈180–182 | ≈70.5 |
| Baseline dòng đầu là tiêu đề chương (trang vi) | 204 | 79.6 |
| Baseline dòng đầu là tiêu đề nhóm L1 (trang v) | 208 | 81.1 |
| Trang mở: đáy khối xám | 244 | 95.2 |
| Trang mở: baseline "Contents" | 227–228 | 88.7 |
| Trang mở: baseline "Introduction" | 327 | 127.5 |
| Trang mở: baseline "Core" | 397 | 154.9 |
| Trang mở: baseline "Chapter 1" | 450 | 175.5 |
| Trang mở: baseline thấp nhất | 1816 | 708 |

px là `[EXACT]`. Trên trang mở còn trống ≥ 210 px (≈82 bp) dưới nét thấp nhất.

### Thiết lập hiệu lực
- `top = 67.3bp`, `\topskip = 10.7bp`, nên baseline đầu ở ≈78.0 bp.
- `\textheight = 682bp` (đã chốt, R-04; giá trị `[ESTIMATED]`), `bottom ≈ 43.3bp`. Đã dựng thử ở Giai đoạn 1: một cột 11.12 bp chứa đúng 61 dòng (baseline 200.0 → 1910.5 px; gốc 198 → 1912).
- `\raggedbottom` `[EXACT]`: đáy không ép bằng.
- **Không có footer** ở bất kỳ trang nào đã phân tích (GR-19).
- Trang mở chương: `\enlargethispage{9bp}` (CF-17). Không nới `\textheight` cho riêng trường hợp này.

### MG-01 · `\textheight` 679 bp chưa phủ hết mẫu `[đã giải quyết bằng R-04: 682 bp]`
- Với `top = 67.3` và `textheight = 679`, baseline thấp nhất cho phép là 746.3 bp, tức **px 1913**.
- Các mẫu **1918** (thân Ch 3) và **1921** (Answers) vượt 5–8 px (2–3 bp).
- Câu "baseline thân thấp nhất 1912–1913" của Phần 4 là thiếu; chính trang 114 đã xuống 1918.
- **Phương án:** (a) đặt `textheight = 682bp` `[đề xuất]`, đủ tới px ≈1921; (b) giữ 679 và dùng `\enlargethispage{3.2bp}` theo từng trang. Xem R-04.

## 1.5 Nhịp dòng nền và mô hình cộng dồn

> **Hiệu chỉnh Giai đoạn 3 (2026-11-28): leading thân bài = 12.125 bp** (thay 12 bp trong mọi mục của tài liệu này). Khớp bình phương tối thiểu 169 khoảng đo trên các trang vii, viii, 7, 9: leading 12.15; các phần cộng thêm khớp đặc tả (đo được 2.97 / 5.76 / 9.82 / 6.84 / 2.98 so với 3 / 6 / 10 / 7 / 3 bp) nên giữ nguyên. Sai số **tích luỹ** trên trang dài nhỏ nhất ở 12.12–12.13, nên chốt 12.125. Dùng 12 bp thì lệch ≈0.35 px mỗi dòng. Hệ quả cho CAL-A (WL-01): chênh ≈1 % có thể đến từ khổ giấy giả định; chưa kết luận. Các leading khác (10, 11.12, 12.09, 13.3, 16, 16.4) **chưa được hiệu chỉnh lại**.

### Leading
| Ngữ cảnh | Leading bp | px đo |
|---|---|---|
| Thân bài, Acknowledgements | **12** | 31–32 |
| Hộp sans nhỏ (TYP-BOX) | 10 | 26 |
| Câu hỏi thi | 12.09 | 31 |
| Đáp án, Glossary, Index | **11.12** | 28–29 |
| Essential Ideas | 11.15 | 28–29 |
| Phụ đề mục | 13.3 | 34 |
| Ô bảng | 10.1 | 26 |
| Caption | 12 | 31–32 |

- Thân bài **không bám lưới baseline** `[EXACT]`. `\parskip = 0`.
- **Công thức nền (GR-11): Δbaseline = leading + Σ phần cộng thêm.** Các phần cộng thêm được **cộng lại**, không lấy giá trị lớn nhất. Vì vậy không dùng `\addvspace` (cơ chế mặc định của tiêu đề và danh sách LaTeX).

## 1.6 Sổ nhịp dọc `VR-*`

### ToC (VR-01…14, VR-VAR)
| ID | Chuyển tiếp | px | bp đo | Đề xuất |
|---|---|---|---|---|
| VR-01 | Mục → mục, trang tiếp theo | 38–39 (TB 38.7) | 15.1 | 15 |
| VR-01b | Mục → mục, trang mở | 39–40 (TB 39.7) | 15.5 | 15.5 |
| VR-02 | Tiêu đề chương → mục đầu | = VR-01 / 01b | | 15 / 15.5 |
| VR-03 | Mục cuối → tiêu đề chương kế | 51 (trang mở 52–53) | 19.9 (20.7) | VR-01 + 5 |
| VR-04 | "Contents" → "Introduction" | 99–100 | 38.6–39 | 39 |
| VR-05 | "Introduction" → "Core" | 70 | 27.3 | 27 |
| VR-06 | "Core" → "Chapter 1" | 53 | 20.7 | 21 |
| VR-07 | "AHL" → "Chapter 9" | 51 | 19.9 | 20 |
| VR-08 | Mục cuối → nhóm "Options" | 108 | 42.1 | 42 |
| VR-09 | Mục cuối → "Answers, glossary and index" | 68 | 26.5 | 27 |
| VR-10 | Tiêu đề nhóm → dòng đầu ghi chú | 38–39 | 15 | 15 |
| VR-11 | Dòng ghi chú → dòng ghi chú | 31 | 12.1 | 12 |
| VR-12 | Ghi chú → "Chapter 13" | 51 | 19.9 | 20 |
| VR-13 | Giữa hai mục backmatter L1 (kể cả từ ghi chú sang) | 69 | 26.9 | 27 |
| VR-14 | Hai dòng trong một mục L1 bị ngắt | 46–47 | 18.1 | 18 |
| VR-VAR | VR-11 (12 bp) chính là leading thân bài; nhịp mục 15 bp = 12 + 3 | | | ESTIMATED |

- px là `[EXACT]`.
- Trang mở ToC giãn hơn trang tiếp theo ≈2.6% (có thể do giãn lấp trang hoặc style riêng `[HYPOTHESIS]`).
- `\parskip` trong ToC = 0, chỉ cộng thêm theo cấp.

### Trang mở và phần cộng dồn FM/thân (VR-15…23)
| ID | Nội dung | bp |
|---|---|---|
| VR-15 | Tiêu đề mở FM → baseline thân đầu (227 → 295 = 68 px) | 26.5 |
| VR-16 | Dòng → dòng, đoạn → đoạn | +0 |
| VR-17 | Trước danh sách | +3 |
| VR-18 | Giữa các item | +3 |
| VR-19 | Sau danh sách | +6 |
| VR-20 | Trước H-FM / H2 | +10 |
| VR-21 | Sau H-FM / H2 | +3 |
| VR-22 | Trước H-NAME / H3 | +7 |
| VR-23 | Sau H-NAME / H3 | +3 |

Mốc dọc trang FM `[EXACT]`: baseline tiêu đề mở 227–228 (88.7 bp, trùng "Contents" và "Introduction"); baseline header → baseline thân đầu 65 px (25.4 bp).

| Chuyển tiếp | Đo gốc (px) | Phân rã | PDF dựng thử (px) |
|---|---|---|---|
| Dòng → dòng | 31 (±1) | 12 | 30.8 |
| Đoạn → item đầu; item → item | 38–39 | 12+3 | 38.5 |
| Item 2 dòng → item kế | 70 | 31 + 39 | — |
| Item cuối → đoạn | 46 | 12+6 | 46.1 |
| Item cuối → H-FM | 71 | 12+6+10 | 71.8 |
| Đoạn → H-FM | 56–57 | 12+10 | chưa thử riêng |
| H-FM, H-NAME → thân | 38–39 | 12+3 | 38.5 |
| H-FM → H-NAME | 56 | 12+3+7 | chưa thử riêng |
| Thân → H-NAME | 49 | 12+7 | 48.7 |

Trạng thái: VR-16, VR-17…19, VR-21…23 là `[EXACT]` theo số đo tổng (kiểm ở cả FM và thân chương). VR-20 là `[ESTIMATED]` về phân rã.

### Trang mở chương (VR-24…32), px `[EXACT]` ±1
| ID | Từ → đến | px | bp |
|---|---|---|---|
| VR-24 | Baseline tiêu đề chương (213) → đỉnh tab Essential Ideas (282) | 69 | 26.9 |
| VR-25 | Đáy thanh cam (336.4) → baseline bullet đầu (367) | 31 | 12.0 |
| VR-26 | Leading Essential Ideas, **không khe giữa item** | 28–29 (TB 28.6) | 11.15 |
| VR-27 | Baseline cuối trong hộp (567) → đỉnh rule đáy (577) | 10 | 3.9 |
| VR-28 | Đáy rule hộp (582.2) → baseline tiêu đề mục (670) | 88 | 34.2 |
| VR-29 | Leading phụ đề mục (670, 704, 738) | 34 | 13.3 |
| VR-30 | Baseline phụ đề cuối (738) → baseline H2 (801) | 63 | 24.6 |
| VR-31 | Thân → H-NOS (933 → 979); H-NOS → thân (979 → 1018) | 46; 39 | 12+6; 12+3 |
| VR-32 | Baseline thân cuối (1604) → tâm rule đầu bảng (1623) | 19 | 7.4 |

Mẫu bổ sung trong chương: H2 → thân 39; thân → H-NAME 49 (1392 → 1441); H-NAME → thân 38 (1441 → 1479); dòng → dòng 31–32.

### Thân chương: công thức, hộp, tiêu đề (VR-33…39)
| ID | Chuyển tiếp | px | Quy tắc bp | Trạng thái |
|---|---|---|---|---|
| VR-33 | Công thức hiển thị không nền: trên, giữa, dưới | pitch 53–54 | 12 + **9** | EXACT px |
| VR-34a | Dải công thức: đỉnh dải = baseline trước + 29.5; baseline sau = đáy dải + 53 | 29.5 / 53 | | EXACT (3 mẫu, p11) |
| VR-34b | Dải định nghĩa nhiều dòng: đỉnh = baseline trước + 23; baseline sau = đáy + 47 | 23 / 47 | | ESTIMATED (1 mẫu) |
| VR-35 | H4: trước; sau | 53; 38–39 | 12+9; 12+3. H4 → danh sách = 46 (12+3+3) | EXACT px |
| VR-36 | Hộp: baseline trước → đỉnh hộp; đáy hộp → baseline sau | 36–52; 50–54 | trước 14–20; sau ≈20 | ESTIMATED (không cố định) |
| VR-36b | Worked example → hộp câu hỏi liền sau | 32 | 12.5 | EXACT (1 mẫu) |
| VR-37 | Đáy hộp → baseline tiêu đề mục mới giữa trang (p6) | 116 | 45 | EXACT (1 mẫu) |
| VR-38 | Leading tiêu đề ngắt dòng: H2 41; H3 42; phụ đề mục 34; tiêu đề NoS 31 | | 16; 16.4; 13.3; 12 | EXACT px |
| VR-39 | Trong hộp, giữa đoạn hoặc câu: sans 26 → 41; serif 31 → 46 | +15 | **+6** | EXACT px |

**Canh thụt khi tiêu đề ngắt dòng `[EXACT]`:** H2 treo tại gốc chữ (+17.4 bp). H3, phụ đề mục và tiêu đề NoS về mép trái cột.

### Phần câu hỏi thi (VR-40…42), px `[EXACT]`
| ID | Chuyển tiếp | px | bp |
|---|---|---|---|
| VR-40a | Baseline tiêu đề phần thi (trang mới) | y = 215 | 83.9 |
| VR-40b | Tiêu đề phần → tiêu đề Paper | 67 | 26.1 |
| VR-40c | Tiêu đề Paper → Q đầu | 46 | 18 (12+6) |
| VR-40d | Dòng → dòng; đề → phương án đầu; giữa phương án | 31 (±1) | 12.1 |
| VR-40e | Câu → câu | 46–47 (verso có chỗ 44) | **12+6** |
| VR-41 | Baseline chữ → đỉnh đồ thị (gồm nhãn trục) | 43 | 16.8 |
| VR-41b | Đáy đồ thị → baseline chữ | 61 | 23.8 |
| VR-42a | Baseline đề → tâm rule đầu bảng | 25 | 9.8 |
| VR-42b | Rule cuối bảng → baseline "© IB…" | 30 | 11.7 |
| VR-42c | "© IB…" → câu kế (sau bảng) | 51 | 19.9 |
| VR-42d | Phương án cuối → "© IB…" (không bảng) | 33 | 12.9 |

### Answers (VR-43…46), px `[EXACT]` trừ VR-46f
| ID | Chuyển tiếp | px | bp đề xuất |
|---|---|---|---|
| VR-43a | Trang mở: baseline tiêu đề dòng 1 | y = 227 | 88.7 (= CMP-02) |
| VR-43b | Tiêu đề dòng 1 → dòng 2 | 73 | 28.5 |
| VR-43c | Tiêu đề dòng 2 → baseline tiêu đề chương đầu cột / dòng chữ đầu cột khác | 77 / 63 | đỉnh hai loại chữ gần bằng nhau (345–347) |
| VR-44 | Leading trong một mục | 28–29 | **11.1** |
| VR-45 | Giữa mục hoặc ý | 31 | **+1** |
| VR-46a | Tiêu đề chương 2 dòng | 47 | 18.3 |
| VR-46b | Tiêu đề chương → mục đầu | 44 | 17 |
| VR-46c | Tiêu đề chương → "Paper 1" | 58 | 22.6 |
| VR-46d | Dòng cuối → "Paper n" | 58–61 | 23 |
| VR-46e | "Paper n" → dòng đầu | 43–44 | 17 |
| VR-46f | Dòng cuối → tiêu đề chương mới | 67–84 (hay gặp 71–72 và 83–84) | linh hoạt 28–33 (dàn cột tay `[HYPOTHESIS]`) |

### Glossary, Index, Acknowledgements (VR-47…50)
| ID | Chuyển tiếp | px | bp | Trạng thái |
|---|---|---|---|---|
| VR-47 | Leading Glossary và Index, **không khoảng giữa mục** | 28–29 | **11.12** | EXACT |
| VR-48a | Tiêu đề mở → tiêu đề cấp độ | 80 | 31 | EXACT |
| VR-48b | Tiêu đề cấp độ → baseline đầu trong hộp ghi chú | 75 | 29 | EXACT (2 mẫu) |
| VR-48c | Đáy hộp → chữ cái đầu | 54 (p565); 44 (p577) | 21 / 17 | ESTIMATED |
| VR-49a | Index: dòng trước → chữ cái đầu vần | 45–49 (một mẫu 40) | ≈18.5 | ESTIMATED |
| VR-49b | Index: chữ cái → mục đầu | 35–39 (một mẫu 45) | ≈14.5 | ESTIMATED |
| VR-50a | Ack: tiêu đề mở → tiêu đề phụ | 82 | 32 | EXACT |
| VR-50b | Ack: tiêu đề phụ → dòng đầu | 45–46 | 17.7 | EXACT |
| VR-50c | Ack: leading; giữa hai đoạn | 31–32; 60–61 | 12.1; **+11.5** | EXACT |
| VR-50d | Ack: dòng cuối → tiêu đề phụ kế | 81 | 31.6 | EXACT |

## 1.7 Quy tắc mở trang, ngắt trang, thụt dòng
- **Trang mở** (Contents, Introduction, chương, Answers, Glossary, Ack, Index) **ẩn header, folio, footer** `[EXACT]`.
- **`openany`**: không ép recto. FM và backmatter: bằng chứng trực tiếp (TOC iv verso, Intro vii recto, Answers 548 verso). Thân sách: `[ESTIMATED]` từ ToC (Ch 3 trang 108, Ch 7 trang 282, Ch 8 trang 332 đều chẵn; file thân Ch 3 bắt đầu ở 109). Chưa thấy trực tiếp trang mở chương verso. Ch 1 ở trang 1 (recto).
- Dùng `\clearpage`, **không** `\cleardoublepage`.
- **Trang trống FM** [FULL-p9]: trang `ix` trống đứng sau Introduction **vẫn mang header** `Contents ix` (CF-09). Quy tắc: trang trống FM không xoá header; mark theo phần hiện hành; muốn giống bản gốc thì ghi đè bằng `compat-source`.
- Cuối chương: trang cuối để trống phần dưới (p18), không giãn. Phần thi mở **trang mới** và giữ header (GR-21).
- Mục mới trong chương **không** sang trang.
- **Thụt đầu dòng 14.2 bp (36–37 px)** cho đoạn nối tiếp đoạn thường. **Không thụt** sau tiêu đề mở, mọi tiêu đề, danh sách, công thức, dải nền, hộp và hình. Đoạn đứng **trước** danh sách vẫn thụt.

---

# §2. DESIGN TOKENS

## 2.1 Màu

HEX là trung vị pixel vùng đặc (hoặc pixel lõi) trên JPEG, `[ESTIMATED]` ±3 mỗi kênh. Nét mảnh 1–2 px cho HEX kém chắc hơn.

### Cấu trúc và chu kỳ chương
| ID | HEX | RGB | Vai trò, phạm vi (hợp nhất) | Tương phản trên trắng |
|---|---|---|---|---|
| COL-00 | #FFFFFF | 255,255,255 | Nền giấy; chữ trong nhãn màu, tab, số chương | — |
| COL-01 | #000000 | 0,0,0 | Chữ thân, mục và số trang ToC, ghi chú, header italic, H-FM trong thân và FM, tiêu đề đáp án | 21:1 |
| COL-02 | #6E6F73 | 110,111,115 | **Xám cấu trúc**: khối mở FM, "Contents"/"Introduction", tiêu đề ToC L1, rule và folio header FM, ô bullet và ô H-FM trong FM, toàn bộ tiêu đề/rule/folio backmatter, chữ cái Index, tiêu đề cấp độ Glossary (đo được #6D6E73–#6F6F72, gồm folio #6E6F72) | 5.02 |
| COL-03 | #67B52D | 103,181,45 | Chu kỳ 1: Ch 1, 9, Appendix. Ô mở chương, tiêu đề chương, mục, header, bullet, tiêu đề phần thi (đo #66B52C–#67B52C) | 2.55 |
| COL-04 | #009A3C | 0,154,60 | Chu kỳ 2: Ch 2, 10 | 3.69 |
| COL-05 | #009DB0 | 0,157,176 | Chu kỳ 3: Ch 3, 11. Kiểm ở thân Ch 3 (rule, folio, mục, bullet, ô H2) | 3.26 |
| COL-06 | #005EB0 | 0,94,176 | Chu kỳ 4: Ch 4, 12. Cũng là màu icon International mindedness | 6.51 |
| COL-07 | #615BA5 | 97,91,165 | Chu kỳ 5: Ch 5, 13 (Option A) | 5.92 |
| COL-08 | #682B88 | 104,43,136 | Chu kỳ 6: Ch 6, 14 (Option B) | 9.17 |
| COL-09 | #B10015 | 177,0,21 | Chu kỳ 7: Ch 7, 15 (Option C) | 7.29 |
| COL-10 | #E95815 | 233,88,21 | Chu kỳ 8: Ch 8, 16 (Option D). **Cũng là màu cố định của hộp Essential Ideas** ở Ch 1 | 3.58 |

### Màu chức năng
| ID | HEX | Công thức `xcolor` (nếu có) | Vai trò |
|---|---|---|---|
| COL-11 | #009EE7 (đo lại #029CEB, #00A0EE, #00A0ED) | — | URL (tương phản 2.98); **mọi rule bảng**; số và nhãn ý của hộp câu hỏi; thuật ngữ khoá **trên dải nền**; rule bảng thi |
| COL-12 | #4BAD32 (móc đo #48AE33–#4CAD2C) | — | Nhãn lề Nature of Science, thanh móc, chữ H-NOS. Màu riêng, khác COL-03 `[EXACT]` (kênh R lệch 28) |
| COL-13 | #F18308 | — | Icon Skills (khác COL-10) |
| COL-14 | #5B5B5E | — | Chữ H-NAME / H3 xám. Màu riêng, đậm hơn COL-02 |
| COL-15 | #E0001B | — | Ô vuông caption bảng và hình (khác COL-09) |
| COL-16 | #0084D5 (đo #0A88D6) | — | Thuật ngữ khoá trên nền trắng (khác COL-11: kênh G 132 so với 158). Trong dải COL-22 đo được #06A2E8–#0AA3E8 → đổi sang COL-11 (CF-11) |
| COL-17 | đo #93C974–#93C975; mẫu lõi khác (147,201,116) | ≈ `COL-03!70!white` (tính ra #95CB6C ≈ (149,203,108); lệch kênh B 8–9) | Ô vuông H2 **của Ch 1**. Không phải quy tắc chung (CF-10) |
| COL-18 | #EE750C | — | Tiêu đề và chủ đề ToK |
| COL-19 | #FFFBC1 | — | Nền ToK; nền hộp ghi chú Glossary |
| COL-20 | #9E007D (đo #9E007E) | — | Nhãn, tiêu đề, số câu của hộp chuyên đề |
| COL-21 | #EEDDED / #EFDEEE | ≈ `COL-20!14!white` (lệch ≤3) | Nền hộp chuyên đề |
| COL-22 | #D2E7BE | ≈ `COL-03!30!white` (lệch ≤2) | Dải công thức và định nghĩa. **Cố định**, giống nhau ở Ch 3 |
| COL-23 | #774E9C | — | Icon bàn tay |
| COL-24 | #222282 | — | Khung, nhãn, số câu Worked example; ô caption bên trong hộp này |
| COL-25 | #D2D0E8 | ≈ `COL-24!20!white` (lệch ≤3) | Nền lời giải |
| COL-26 | #D5EFFC | ≈ `COL-11!16!white` (lệch ≤1) | Nền hộp câu hỏi |
| COL-27 | #8EC2E7 | — | Rule trên/dưới hộp câu hỏi (gần đúng) |
| COL-28 | #A3A3A3 | — | Lưới phụ đồ thị đề thi (gần đúng) |
| COL-29 | #818183 | — | Lưới chính đồ thị đề thi (gần đúng) |

**Quy tắc dùng HEX:** `.cls` nên khai báo **HEX đo được**. Công thức pha chỉ là cách diễn giải, dùng khi đổi theo chủ đề màu. Icon và đồ thị còn có màu nội dung (đỏ, cyan, xanh lá) không được cấp token.

### RULE-COLOR · gán màu chương
- `idx = ((n − 1) mod 8) + 1`; màu = `COL-(idx+2)`; n là số chương 1–16.
- Appendix tính là `n = 17` → COL-03.
- Khớp 17/17 đơn vị trong ToC `[EXACT]`. Việc Appendix là đơn vị thứ 17 là cách giải thích `[HYPOTHESIS]`.
- Introduction và mục backmatter L1 dùng COL-02, không tham gia chu kỳ.
- Đã kiểm trong thân sách: Ch 1 và Ch 3.

### Hai nhóm màu (GR-15, `[EXACT]` ở Ch 1 và Ch 3)
| Đổi theo chương | Cố định theo chức năng |
|---|---|
| Rule header, folio, ô mở, tiêu đề chương, tiêu đề mục, bullet thân bài, ô H2 (xem CF-10), ô và chữ tiêu đề phần thi (mới kiểm Ch 1) | Thuật ngữ, NoS, bảng (cyan), caption (đỏ), dải công thức, Worked example, hộp câu hỏi, ToK, hộp chuyên đề, icon |

Essential Ideas cam: mới thấy ở Ch 1, giữ cố định `[ESTIMATED]`.

### Ô H2 theo chương (CF-10)
| Chương | Ô H2 | Bullet |
|---|---|---|
| Ch 1 | tint #93C975 (COL-17) | màu đặc #67B52D |
| Ch 3 | màu đặc #009DB0 | màu đặc #009DB0 |

Tham số `ibChSquare` theo chương; chương chưa kiểm mặc định màu đặc.

```latex
\definecolor{ibGray}{HTML}{6E6F73}   % COL-02
\definecolor{ibURL}{HTML}{009EE7}    % COL-11 (alias ibCyan)
\definecolor{ibC1}{HTML}{67B52D} \definecolor{ibC2}{HTML}{009A3C}
\definecolor{ibC3}{HTML}{009DB0} \definecolor{ibC4}{HTML}{005EB0}
\definecolor{ibC5}{HTML}{615BA5} \definecolor{ibC6}{HTML}{682B88}
\definecolor{ibC7}{HTML}{B10015} \definecolor{ibC8}{HTML}{E95815}
\definecolor{ibNoS}{HTML}{4BAD32}   \definecolor{ibSkills}{HTML}{F18308}
\definecolor{ibNameGray}{HTML}{5B5B5E} \definecolor{ibCapRed}{HTML}{E0001B}
\definecolor{ibKey}{HTML}{0084D5}   \definecolor{ibCiSquare}{HTML}{93C975}
\definecolor{ibToK}{HTML}{EE750C}   \definecolor{ibToKFill}{HTML}{FFFBC1}
\definecolor{ibPanel}{HTML}{9E007D} \definecolor{ibPanelFill}{HTML}{EEDDED}
\definecolor{ibBand}{HTML}{D2E7BE}  \definecolor{ibHand}{HTML}{774E9C}
\definecolor{ibWE}{HTML}{222282}    \definecolor{ibWEFill}{HTML}{D2D0E8}
\definecolor{ibQFill}{HTML}{D5EFFC} \definecolor{ibQRule}{HTML}{8EC2E7}
\definecolor{ibGridMinor}{HTML}{A3A3A3} \definecolor{ibGridMajor}{HTML}{818183}
```

## 2.2 Chữ

### Họ chữ
| ID | Nhận diện (bằng mắt) | Trạng thái | Thay thế trong TeX Live (đã kiểm có trên máy này) |
|---|---|---|---|
| FAM-SANS | Humanist sans dạng **Frutiger** (hình chữ C, t, a, s ở cỡ lớn) | ESTIMATED | `Source Sans Pro` |
| FAM-SERIF | Old-style lớp Garamond, **số lining**; W có hai nét giữa bắt chéo, gạch nối xiên, số 4 có chân thò dưới thanh ngang | HYPOTHESIS (tên) | `EB Garamond` (`Numbers=Lining`) |
| Toán | Lớp Garamond (thân), sans (trong hộp, bảng) | HYPOTHESIS | `Garamond-Math.otf` (có trong TeX Live; chưa so khớp chữ) |
| Nhãn Essential Ideas | Sans cực đậm, hơi hẹp | HYPOTHESIS | SSP Black |

### Cách đọc cỡ chữ
- **Cỡ ghi trong bảng là cỡ của font THAY THẾ** để đạt cùng độ rộng dòng như bản gốc, tính từ advance width (chưa tính kerning, trừ khi ghi "dựng thử"). Đổi font thì phải hiệu chỉnh lại.
- "Cỡ gốc" là cỡ danh định phỏng đoán của font gốc (cap-height ≈ 0.70 em).
- Trong EB Garamond, chữ số (cap 0.65 em ≈ 17.6 px ở cỡ mục ToC) thấp hơn bản gốc (19 px) ≈7%; x-height khớp (≈11 px).

### Bảng token chữ hợp nhất
#### ToC, header, URL
| ID | Font, kiểu, màu | Cỡ / leading (bp) | Mốc đo | Trạng thái |
|---|---|---|---|---|
| TYP-TOC-TITLE | Sans Bold, COL-02. Dùng cho "Contents" và "Introduction" | gốc ≈24; SSP B 24.3 (cỡ khớp theo px: "Introduction" 61.6; "Contents" 62.25) | cap ≈45; "Contents" rộng 251 px | ESTIMATED |
| TYP-TOC-L1 | Sans Bold, COL-02 | gốc ≈14; SSP B 14.3–15.1 (**chốt 14.8**) / 18 | cap 26 | ESTIMATED |
| TYP-TOC-CH | Sans Bold, màu chu kỳ | gốc ≈12; SSP B 12.6–13.0 (**chốt 12.8**) / 15 | cap 22 | ESTIMATED |
| TYP-TOC-SEC | Serif R, đen | gốc ≈11; EBG 10.3–10.7 (**chốt 10.5**) / 15 (trang mở 15.5) | cao số 19; x ≈11 | ESTIMATED |
| TYP-TOC-PG | Serif R, đen | = SEC, 10.5 / 15 | cao số 19 | ESTIMATED |
| TYP-TOC-PG1 | Serif R, đen; số trang của dòng CH và L1 | gốc ≈12; EBG 12 / theo dòng chủ | cao 20; rộng ≈1.15× PG | ESTIMATED |
| TYP-TOC-NOTE | **Bí danh của TYP-BODY** | 10.7 / 12 (cỡ khớp 27.4 px) | | ESTIMATED |
| TYP-TAB | Sans Bold, trắng (chữ trong nhãn Option) | gốc ≈12; SSP B 12.5 | cap 22 | ESTIMATED |
| TYP-HDR | Sans **Italic thường**, đen (sửa ở GĐ2; trước ghi Light Italic) | **SSP Italic 10.8** (gốc ≈10) | cap 18; "Contents" 98 px; tên chương 361 px; "Examination questions" 10.78 | ESTIMATED (3 ngữ cảnh) |
| TYP-HDR-FOLIO | Sans Bold; màu: COL-02 (FM, BM) hoặc màu chương | SSP B 11 | x-height 14; "v" rộng 15 | ESTIMATED |
| TYP-URL | Sans R, COL-11, không gạch chân, cùng baseline serif; **giữ hoa/thường** (`/IBextras`) | gốc ≈10; chỉnh `Scale` để x-height bằng ghi chú | | ESTIMATED |

#### Thân bài và tiêu đề
| ID | Font, kiểu, màu | Cỡ / leading (bp) | Mốc đo | Trạng thái |
|---|---|---|---|---|
| TYP-BODY | Serif R, đen, **ragged-right, không thấy gạch nối** | EBG **10.7 / 12** (gốc ≈11/12) | 7 dòng P2: 27.0–27.8 px; P3: 10.8–10.9; Ack: 10.74. Chọn 10.7–10.8 | cỡ ESTIMATED; canh lề, nhịp EXACT |
| TYP-BODY-IT | Italic cùng cỡ | = BODY | | EXACT (kiểu) |
| TYP-BODY-KEY | Serif đậm, **đen** (thuật ngữ, tính năng ở Intro) | = BODY; thử EBG SemiBold | | HYPOTHESIS (độ đậm) |
| TYP-KEYTERM | Serif đậm, COL-16 (trong dải: COL-11) | = BODY | | ESTIMATED |
| TYP-CH-NUM | SSP Bold, trắng | ≈64 | chữ số cao 109 px | ESTIMATED |
| TYP-CH | SSP Bold, màu chương. Đây là token tiêu đề chương (thay ô trống TYP-CH ở Phần 1) | 24.8 | cap 44; dòng 927 px | ESTIMATED |
| TYP-SEC | SSP **Regular** (không đậm), màu chương | 18.2 | cao số 33; khớp rộng 18.21 | ESTIMATED |
| TYP-SEC-SUB | SSP Italic, đen | 10.9 / 13.3 | cap 20 | ESTIMATED |
| TYP-H-FM | **H2 chung** (FM và thân chương): SSP R, đen, **không đậm** | **14** (đo 13.8–14.35; gốc ≈13.5) / 12; ngắt dòng 16 | cap 24 | ESTIMATED |
| TYP-H-NAME | **H3 xám chung**: SSP R, COL-14 | 12.1–12.5 (chốt 12.3) / 12; ngắt dòng 16.4 | cap ≈20 | ESTIMATED |
| TYP-H4 | **Serif đậm**, đen | EBG SemiBold 11.4 / 12 | "Rules for uncertainties…" 11.42 | ESTIMATED |
| TYP-H-NOS | SSP Bold, COL-12 | 10.6 / 12 | cap 18 | ESTIMATED |
| TYP-MARGIN-LABEL | Sans Bold, trắng | SSP B ≈10.4 | cap 18 | ESTIMATED |

#### Hộp, bảng, caption, toán
| ID | Font, kiểu, màu | Cỡ / leading (bp) | Mốc đo | Trạng thái |
|---|---|---|---|---|
| TYP-ESS-LABEL | Sans cực đậm hơi hẹp, trắng, IN HOA | 16.7 (khớp rộng, SSP Black); 17.7 (khớp cap) | cap 30; rộng 333 px | ESTIMATED; tên font HYPOTHESIS |
| TYP-ESS-BODY | SSP R, đen | 10.3 / 11.15 | cap 17; 10.26–10.33 | ESTIMATED |
| TYP-BOX | SSP R: câu hỏi, Worked example, ToK | **8.4 / 10** | 21.5 px; leading 26 | ESTIMATED |
| TYP-BOX-IT | Italic cùng cỡ (dẫn đề ToK) | = BOX | | ESTIMATED |
| TYP-TAB-BODY | **Bí danh TYP-BOX** (đo trước: 8.0–8.5, chốt 8.3 / 10.1) | | | ESTIMATED |
| TYP-TAB-HEAD | Sans Bold, đen | ≈8.5 / 10 | | ESTIMATED |
| TYP-CAP-LABEL | Sans Bold, đen | ≈8.8 theo cap (khớp rộng SSP B chỉ 7.7) | cap 16 | ESTIMATED |
| TYP-CAP-DESC | Sans R, đen | 8.9 / 12 | 8.88 | ESTIMATED |
| TYP-WE-LABEL | SSP Bold, trắng | ≈10.4 | cap 18 | ESTIMATED |
| TYP-TOK-TITLE | SSP Bold, COL-18 | ≈11.2 | cap 20 | ESTIMATED |
| TYP-TOK-SUB | SSP Bold, COL-18 | = BOX | | ESTIMATED |
| TYP-PANEL-LABEL | SSP Bold, trắng, canh giữa | ≈10 / 10 | | ESTIMATED |
| TYP-PANEL-TITLE | SSP R, COL-20 | ≈14 | | ESTIMATED |
| TYP-MATH | Toán serif: biến *italic*, số đứng, Δ đứng; **vector đậm đứng** (**P**, **Q**, **A**) | = BODY | | HYPOTHESIS (font) |
| TYP-MATH-BOX | Toán sans, biến *italic* | = BOX | | HYPOTHESIS (font) |

#### Phần câu hỏi thi
| ID | Thông số | Trạng thái |
|---|---|---|
| TYP-EXAM-TITLE | Sans **Italic** thường, màu chương; SSP It **20.5** (dựng thử khớp rộng 765/765 px). Cap 33 px = TYP-SEC, nên cỡ gốc tương đương ≈18 | ESTIMATED |
| TYP-EXAM-SUB | SSP Bold 10.8, đen | ESTIMATED |
| TYP-EXAM-BODY | SSP R **10.6 / 12.09**, đen, ragged-right (đã hiệu chỉnh bằng dựng thử). Không phải TYP-BOX; gần ESS-BODY nhưng leading khác | ESTIMATED |
| TYP-EXAM-LABEL | SSP Bold cỡ thân: `Qn`, `A–D` | EXACT (kiểu) |
| TYP-EXAM-TAB | Sans ≈8.6–8.8; tiêu đề cột đậm; chữ cái hàng đậm ≈10.6 | ESTIMATED |
| TYP-CREDIT | Sans Italic ≈8.6, đen | ESTIMATED |

#### Backmatter
| ID | Thông số | Mốc | Trạng thái |
|---|---|---|---|
| TYP-BM-TITLE | SSP Bold, COL-02, **mặc định 25 / 28.5**, có tham số `scale` | Answers 25.32–25.60; Ack 25.15; Glossary 24.37; Index 24.05; cap 44 | ESTIMATED; nguyên nhân chênh HYPOTHESIS (CF-29) |
| TYP-ANS-CH | SSP Bold **17 / 18.3**, đen | 5 mẫu 16.2–17.1 | ESTIMATED |
| TYP-ANS-PAPER | SSP R 14.4, đen. Đề xuất bí danh TYP-H-FM (14) | "Paper 1" | ESTIMATED |
| TYP-ANS-BODY (khái niệm **TYP-REF-BODY**) | EBG R **9.75 / 11.12**, đen, lining; nhãn không đậm. Dùng cho đáp án và Glossary | dựng thử; hộp ghi chú khớp 9.76 | ESTIMATED (2 phần) |
| TYP-GL-TERM | Serif đậm cỡ REF-BODY (thử EBG SemiBold); ký hiệu đại lượng đậm nghiêng | | HYPOTHESIS (độ đậm) |
| TYP-GL-LEVEL | SSP Bold ≈20.1, COL-02 | 20.03; 20.22 | ESTIMATED |
| TYP-GL-LETTER | Sans Bold ≈10, đen | cap 17 px | ESTIMATED |
| TYP-IDX | SSP R **8.2 / 11.12** | 4 mục 8.18–8.22; một mục 7.97 | ESTIMATED (dựng thử) |
| TYP-IDX-LETTER | Sans R ≈11.8, COL-02 | cap 20 px | ESTIMATED |
| TYP-BM-SUB | Sans Bold ≈14, đen (cùng cỡ H-FM nhưng **đậm**) | "Photo credits" 14.07 | ESTIMATED |

- Cap 44 px của BM-TITLE bằng TYP-CH và gần TOC-TITLE (≈45); cỡ khớp 25.5 / 24.8 / 24.3 có thể là một cỡ gốc khác tracking `[HYPOTHESIS]`. Giữ ba token.
- Tên token trống ở Phần 1 `TYP-CAP` được hiện thực bằng TYP-CAP-LABEL và TYP-CAP-DESC.

### Tracking (CF-30, `[ESTIMATED]`)
- Tracking thay đổi **theo từng đoạn** trong nội dung dày cột. Đo ở Glossary trang 565, ép đúng điểm ngắt gốc ở 9.75 bp: đoạn *Accuracy* ngắn hơn gốc 9–14 px (dòng cuối +3); đoạn *Albedo* dài hơn 10–20 px; các đoạn khác −8 đến +6.
- Kerning khác font không giải thích được hai đoạn lệch **ngược dấu**.
- Đáp án có khối trông thoáng hơn (mục 74 trang 549; "a i, ii" trang 551; mục 1 Paper 2 Ch 11), nhận xét bằng mắt.
- `.cls` không tự mô phỏng; cung cấp `\ibtrack{<‰ em>}` (`fontspec` `LetterSpace`).

## 2.3 Nét và hình học

| ID | Đối tượng | Thông số hiệu lực | Trạng thái |
|---|---|---|---|
| GEO-01 | Rule header | **5.2 px = 2.0 bp**, y 137.3 → 142.5, liền, đầu vuông, dài 495.8 bp. Màu: COL-02 (FM, BM) hoặc màu chương. Độ phủ đo: Ch 1 5.09; Ch 3 5.25; Intro 5.17; TOC 5.62; BM 5.17 | EXACT (px) · CF-14 |
| GEO-02 | Nhãn màu chương trong ToC | 231 × 67 px = 90.1 × 26.1 bp; góc 0; không viền, không bóng | EXACT (px) |
| GEO-03 | Khối mở FM | 231 px (90.1 bp) × 244–245 px (95.2–95.6 bp); chạm mép trên. **Không phải hình vuông**. Bleed ngoài mép chưa biết | EXACT (px) |
| GEO-04 | Ô bullet, ô caption | 15×15 px = **5.85 bp**, góc 0, **đáy trên baseline** | EXACT (px) |
| GEO-05 | Ô H-FM / H2 | 21–22 × 22 px = **8.6 bp**; đáy trên baseline; cao ≈0.92× cap. Màu: COL-02 (FM), `ibChSquare` (chương) | EXACT (px) |
| GEO-06 | Móc nhãn lề NoS | Hộp cao 45 px (17.6 bp); **rộng 237 px (92.4 bp) mặc định**, 227 px (88.5 bp) ở Intro (CF-05). Thanh dọc **2.0 bp** liền mép trái, x 132→138 (độ phủ đo 5.09–5.14 px) | EXACT (px) |
| GEO-07 | Bullet Essential Ideas | 13 px = 5.1 bp, COL-10, đáy trên baseline | EXACT (px) |
| GEO-08 | Tab và thanh cam | Hai góc trên bo **r = 26 px = 10.1 bp**; góc khác vuông (hình ở CMP-23) | EXACT (px) |
| GEO-09 | Rule đáy Essential Ideas | y 577 → 582.2; 5.2 px = **2.0 bp**; x 390 → 1403 | EXACT (px) |
| GEO-10 | Rule bảng | đậm 2.75 px (**1.07 bp**); mảnh 1.4 px (**0.55 bp**); mọi bảng thân ở cả hai chương | EXACT (px) |
| GEO-11 | Khung Worked example | 2.6 px = **1.0 bp**, COL-24, góc vuông | EXACT (px) |
| GEO-12 | Rule hộp câu hỏi | ≈1.3 px = **0.5 bp**, chỉ trên và dưới | EXACT (px) |
| GEO-13 | Ô tiêu đề phần thi | 32×32 px = **12.5 bp**, màu chương đặc; mép trái L₀+3; đáy trên baseline; chữ tại L₀+61 (23.8 bp) | EXACT (px) |
| GEO-14 | Rule bảng thi | đậm ≈2.4 px (0.94 bp); mảnh ≈1.1 px (0.43 bp) | ESTIMATED |

- Bốn cỡ ô vuông: 13 / 15 / 22 / 32 px, tất cả đứng trên baseline.
- Không thấy nét đứt trang trí, bóng hay gradient trong hệ khung. Mọi hộp **góc vuông**; ngoại lệ duy nhất là tab Essential Ideas (GR-07). (Nét đứt trong hình vẽ thuộc nội dung.)

---

# G. GLOBAL RULES (bản hiệu lực)

| ID | Quy tắc | Trạng thái |
|---|---|---|
| GR-01 | Tiếng Anh-Anh kiểu **Oxford** (`-ize` như `organized`, `Utilizations` đi cùng `Programme`, `behaviour`, `Modelling`); tiêu đề viết hoa kiểu câu. Ngoại lệ nguồn: `Ionising` (CF-27) | EXACT |
| GR-02 | Chương Ả Rập liên tục 1–16; mục `C.s` reset theo chương | EXACT |
| GR-03 | Option A–D ánh xạ vào chương 13–16 | EXACT |
| GR-04 | Frontmatter La Mã thường; thân sách Ả Rập từ 1 | EXACT |
| GR-05 | Màu theo chương áp vào ToC và thân chương (kiểm Ch 1, 3) | EXACT |
| GR-06 | **Serif = giảng giải và tra cứu dạng văn** (thân, ghi chú, mục và số trang ToC, hộp chuyên đề, đáp án, Glossary, Ack). **Sans = cấu trúc, nhãn, URL, hoạt động và dữ liệu** (tiêu đề, hộp câu hỏi, WE, ToK, Essential Ideas, bảng, caption, header, phần thi, Index) | EXACT |
| GR-07 | Phong cách phẳng: góc vuông, không bóng, không gradient trong hệ khung. Ngoại lệ duy nhất: tab Essential Ideas | EXACT |
| GR-08 | Đơn vị đặc tả: px gốc, quy ra bp theo CAL-A | Quy ước |
| GR-09 | Đo trên ảnh gốc 1569 px | Quy ước |
| GR-10 | Thân bài một cột, ragged-right, 10.7/12, `\parskip=0`, không lưới baseline. Áp cho FM, thân chương, Ack | EXACT (nhịp, canh lề); ESTIMATED (cỡ) |
| GR-11 | Khoảng cách dọc **cộng dồn**; không dùng `\addvspace` | ESTIMATED |
| GR-12 | Cột lề luôn bên trái trên cả hai mặt, chứa nhãn, icon, caption; không dùng `\marginpar` | EXACT |
| GR-13 | Mọi trang mở ẩn header, folio, footer. Không ép recto (`openany`) | EXACT (ẩn; openany ở FM, BM); ESTIMATED (openany thân sách) |
| GR-14 | Lỗi bản gốc tái tạo qua `compat-source` (hình học) hoặc qua dữ liệu (số trang, chữ), không đưa vào `.cls` | Quy ước |
| GR-15 | Màu chức năng cố định, tách khỏi màu chương (bảng ở §2.1). Essential Ideas còn ESTIMATED | EXACT (Ch 1, 3) |
| GR-16 | `Figure C.n`, `Table C.n` reset theo chương. Worked example và câu hỏi tự đánh giá: **số trần**, reset theo chương | EXACT (Figure, WE, câu hỏi; Table theo định dạng C.n) |
| GR-17 | Chữ nguồn lấy từ ảnh, không từ OCR | Quy ước |
| GR-18 | **Không đánh số công thức** (28 trang thân; Answers cũng không) | EXACT |
| GR-19 | Không footer | EXACT |
| GR-20 | Bố cục hình, bảng, vùng 2 cột đặt thủ công | Quy ước |
| GR-21 | Cuối chương: `\clearpage` → phần thi toàn khối, vẫn có header | EXACT (Ch 1) |
| GR-22 | Ba hệ câu hỏi dùng bộ đếm riêng: tự đánh giá (theo chương), hộp chuyên đề (theo hộp), thi `Qn` (theo chương) | EXACT (tách); ESTIMATED (reset `Qn`, suy từ khoá đáp án) |
| GR-23 | Backmatter dùng xám cấu trúc, không màu chương. Vàng COL-19 là màu chức năng | EXACT |
| GR-24 | Phần nhiều cột: toàn khối, đổ tuần tự, không cân đáy, không gạch nối | EXACT (quan sát) |
| GR-25 | Header: verso = tên cấp trên, recto = tên cấp hiện hành. Phần một cấp tên (Glossary, Index) hai mặt giống nhau. Ngoại lệ FM: verso chỉ có folio | EXACT |
| GR-26 | Tiêu đề mở (trừ chương) canh theo gốc lưới thân bên dưới; khối CMP-01 ở FM chỉ có ở Contents và Introduction (và biến thể có số ở trang mở chương) | ESTIMATED |
| GR-27 | Muốn trùng ngắt dòng ở nội dung dày cột: ngắt tay và tracking theo đoạn, lưu trong dữ liệu | Quy ước |

---

# R. BẢNG RÀ SOÁT ĐỘ TIN CẬY (cần bạn chốt trước khi code)

Cột **Chốt** để trống cho bạn điền. Nếu để trống, code dùng **mặc định đề xuất**.

## R.1 P0 · Chặn: quyết định ảnh hưởng toàn bộ class

**Đã chốt ngày 2026-11-28:** người dùng chọn mặc định đề xuất cho R-01…R-07. Đây là **quyết định triển khai, không phải bằng chứng mới**: nhãn `[HYPOTHESIS]`/`[ESTIMATED]` và WL-01, WL-02 giữ nguyên. R-08…R-45 chưa được chốt riêng và dùng mặc định đề xuất.

| Mã | Vấn đề | Trạng thái | Mặc định đề xuất | Nếu sai thì | Chốt |
|---|---|---|---|---|---|
| R-01 | Khổ in thật (CAL-A, **WL-01**) | HYPOTHESIS | 612 × 792.6 bp, `\ibScale=1` | Toàn bộ kích thước lệch cùng một tỷ lệ; sửa một hệ số | ✅ Mặc định |
| R-02 | Font sans và serif gốc (**WL-02**): dùng bản thương mại hay thay thế | ESTIMATED / HYPOTHESIS | Source Sans Pro + EB Garamond | Mọi cỡ trong §2.2 phải hiệu chỉnh lại; ngắt dòng đổi | ✅ Mặc định |
| R-03 | Mức trung thành `compat-source` mặc định bật hay tắt (xem R.2) | Quy ước | `false` cho lỗi biên tập; `true` cho hình học trang mở FM (CF-02) | Bản dựng giữ hoặc sửa lỗi ngoài ý muốn | ✅ Mặc định: tắt; riêng `opener-parity` (CF-02) bật |
| R-04 | `\textheight` (**MG-01**) | ESTIMATED | **682 bp** | 679: một số trang tràn dòng cuối | ✅ 682 bp |
| R-05 | Font toán (**WL-02**) | HYPOTHESIS | Garamond-Math; hộp dùng toán sans | Hình dạng công thức khác bản gốc | ✅ Mặc định |
| R-06 | Engine chính | Quy ước | LuaLaTeX; giữ tương thích XeLaTeX nếu không tốn thêm | Một số thủ thuật vị trí phải viết lại | ✅ Mặc định |
| R-07 | Chính sách ngắt dòng (GR-27) | Quy ước | Tự động; cho phép ngắt tay và `\ibtrack` trong dữ liệu | Chỉ 9/19 dòng Glossary trùng khi tự động | ✅ Mặc định |
| R-46 | Ngưỡng IoU độ phủ cho rule header (Giai đoạn 2) | Quy ước | 0.975 | 0.99: không độ dày cố định nào đạt trên mọi trang gốc | ✅ 0.975 |

## R.2 Tái tạo lỗi hay sửa lỗi bản gốc

| Mã | Hiện tượng | Trạng thái | Mặc định đề xuất | Chốt |
|---|---|---|---|---|
| R-08 | TOC trang v có **hai** bộ tiêu đề chạy (CMP-11) | thừa: ESTIMATED | Chỉ dựng bộ recto; compat nhân đôi | |
| R-09 | Khối mở FM lệch parity, đè 6 px lên chữ "I" (CF-02) | lỗi: ESTIMATED | compat: verso x = 51.5 bp, recto x = 64.6 bp | |
| R-10 | ToC ghi Introduction `vi`, thực tế `vii` (CF-01) | ESTIMATED | `\pageref`; ghi đè trong dữ liệu `.toc` nếu cần | |
| R-11 | Trang trống `ix` mang "Contents" (CF-09) | nguyên nhân HYPOTHESIS | Giữ header, mark theo phần hiện hành | |
| R-12 | Hộp NoS 227 px ở Intro (CF-05) và thanh móc cụt (CF-06) | HYPOTHESIS | Mặc định 237 px, móc tới baseline cuối; Intro ghi đè | |
| R-13 | Toạ độ ngang icon địa cầu 353 / 366 (CF-07) | HYPOTHESIS | `\ibMargin[x=…]`, mặc định mép phải 353 px | |
| R-14 | Canh số đáp án trái / phải (CF-26) | HYPOTHESIS | Canh trái | |
| R-15 | Lỗi chữ, lệch nội dung (CF-04, 15, 16, 27) | ESTIMATED | Giữ trong dữ liệu; không sửa tự động | |

## R.3 Mục `[HYPOTHESIS]` còn lại

| Mã | Nội dung | Mặc định đề xuất | WL | Chốt |
|---|---|---|---|---|
| R-16 | Appendix tính là n = 17 trong RULE-COLOR; lý do Appendix không có số trang | Màu COL-03 | WL-20 | |
| R-17 | Quy tắc màu ô H2 theo chương (CF-10) | Màu đặc, trừ Ch 1 | WL-34 | |
| R-18 | Quy tắc chọn thụt trong dải nhấn ("ngắn 32.8, đoạn 9.8") | Tuỳ chọn `eq`/`def` | WL-35 | |
| R-19 | Quy tắc chọn ToK rộng/hẹp | Chọn tay | — | |
| R-20 | Recto lấy mục ở đầu trang hay mục đầu tiên bắt đầu trong trang | `\rightmark` mặc định | — | |
| R-21 | Canh ngang số chương trong ô mở (tâm "1" ở 260, tâm ô 250) | Toạ độ cố định cho 1 chữ số | WL-28 | |
| R-22 | Quan hệ mục s ↔ ý thứ s (nội dung đã khớp 1.1–1.3) | `idea` nhập riêng | — | |
| R-23 | Tiêu đề, nhóm ToC, tiêu đề đáp án phải giữ cùng nội dung theo sau | Cấm bỏ rơi (`\needspace`) | — | |
| R-24 | Cấm ngắt trong Essential Ideas, trong một câu thi, giữa đề và bảng phương án | Cấm ngắt | WL-32 | |
| R-25 | Caption lề dài hơn 2 dòng ở vị trí "canh đáy" | Đẩy lên, giữ đáy | WL-30 | |
| R-26 | Chức năng icon bàn tay (1 mẫu) | Trỏ tới tài nguyên web | WL-36 | |
| R-27 | Nguyên nhân CF-12/13/20/21 (mật độ bảng, bảng thi, đồ thị thi) | Dùng preset | — | |
| R-28 | Cỡ BM-TITLE chênh theo trang (CF-29); BM-TITLE, CH, TOC-TITLE có cùng cỡ gốc không | Ba token, có `scale` | WL-02 | |
| R-29 | Nét nối khoảng trang Index lẫn dấu trừ (MIC-30) | Chuẩn hoá en dash | — | |
| R-30 | Trang trước "Higher level" có cố ý bỏ trống; chữ cái GL khác Index (CF-31, CF-32) | `\clearpage`; hai style | — | |
| R-31 | Trang mở ToC giãn 2.6%; H3 giữ với ≥2 dòng | Tham số riêng; giữ 2 dòng | — | |
| R-32 | Độ đậm serif (TYP-BODY-KEY, TYP-GL-TERM) | EBG SemiBold | WL-02 | |
| R-33 | Ligature (Th, fi, fl); số lining dạng tabular hay proportional | Mặc định của font | WL-02 | |
| R-34 | VR-46f không cố định (67–84 px); nguyên nhân có thể do dàn cột tay | Khoảng co giãn 28–33 bp | — | |
| R-35 | Hai dòng Index dựng ngắn hơn gốc 19 px | Chấp nhận, hoặc ngắt tay | WL-02 | |

## R.4 Mục `[ESTIMATED]` trọng yếu

| Mã | Nội dung | Mặc định | Chốt |
|---|---|---|---|
| R-36 | Toàn bộ HEX (±3/kênh). Nếu có file in hoặc mã Pantone/CMYK, thay trực tiếp | HEX ở §2.1 | |
| R-37 | Toàn bộ cỡ chữ §2.2 | Như bảng | |
| R-38 | `top 67.3`, `bottom`, `\topskip 10.7` | Như §1.4 | |
| R-39 | Gốc cột chữ 101.4; rộng cột PAGE-06/07 | Như §1.2–1.3 | |
| R-40 | `openany` cho thân sách (chưa thấy chương mở verso, **WL-28**) | `openany` | |
| R-41 | Reset `Qn` theo chương (suy từ khoá đáp án) | Reset | |
| R-42 | Essential Ideas cam cố định ở mọi chương (**WL-27**) | Cố định | |
| R-43 | VR-34b, VR-36, VR-48c, VR-49 (một mẫu hoặc không cố định) | Giá trị bảng | |
| R-44 | GEO-14, đồ thị CMP-35 (màu, nhãn ≈8 bp) | Như bảng | |
| R-45 | Thanh móc kết thúc ở baseline dòng cuối của môi trường | Theo quy tắc | |

## R.5 Watchlist `[OPEN]` (thiếu bằng chứng)

| WL | Còn thiếu | Ảnh hưởng code | Ứng viên nguồn |
|---|---|---|---|
| WL-01 | Khổ in | Toàn cục | Sách in, nhà xuất bản |
| WL-02 | Tên font; ligature; số tabular; độ đậm | Chữ | Người dùng |
| WL-05 | Bleed của khối màu | In ấn | File in gốc |
| WL-20 | Appendix "Answering examination questions" và vị trí | `\appendix` | ToC không cho số trang |
| WL-27 | Essential Ideas ở chương khác Ch 1 | `ibp-openers` | Sách đầy đủ |
| WL-28 | Trang mở chương verso; số chương 2 chữ số; tiêu đề chương/mục 2 dòng | `ibp-openers` | Sách đầy đủ |
| WL-29 | Dấu hiệu AHL trong thân chương 9–12 | `ibp-headings` | Sách đầy đủ |
| WL-30 | Bảng ngắt trang | `ibp-floats` | Sách đầy đủ |
| WL-32 | Hộp và thanh móc NoS ngắt trang | `ibp-boxes`, `ibp-margin` | Sách đầy đủ |
| WL-34 | Quy tắc màu ô H2 | `ibp-colors` | Sách đầy đủ |
| WL-35 | Quy tắc thụt dải nhấn | `ibp-boxes` | Sách đầy đủ |
| WL-36 | Chức năng icon tay; icon ToK hoặc icon khác | `ibp-margin` | Sách đầy đủ |
| WL-37 | Bố cục **đề** Paper 2: nhãn ý, điểm, dòng trả lời | `ibp-exam` | Sách đầy đủ |
| WL-38 | Màu tiêu đề phần thi ở chương khác | `ibp-exam` | Sách đầy đủ |

Index G–Z cũng chưa được phân tích. File sách đầy đủ trong `raw/` **chưa được phân tích** ngoài các trang liệt kê ở §0.4; việc "ứng viên nguồn" là khả năng, chưa xác nhận.

---

# §3. THÀNH PHẦN (`CMP-*`)

**Khuôn mỗi thành phần:** **Cấu tạo** · **Đánh số** · **Hành vi** · **LaTeX**. Toạ độ là px trừ khi ghi bp. L₀, L, R định nghĩa ở §0.6.

## §3.1 Frontmatter và ToC

### Cấu trúc ToC `[EXACT]`
- Folio frontmatter La Mã thường (`v`, `vi`); số trang thân sách Ả Rập từ 1.
- Thứ tự: (1) Introduction; (2) **Core**: Chapter 1–8; (3) **Additional higher level (AHL)**: Chapter 9–12; (4) **Options** (kèm ghi chú): Chapter 13–16 = Option A–D; (5) Appendix; (6) **Answers, glossary and index** (kèm ghi chú), rồi 5 mục L1.
- Số chương liên tục 1→16, không reset theo nhóm; mục `C.s` reset theo chương.
- Hai cấp nội dung (chương, mục) cộng cấp nhóm.
- **Không dot leader**; số trang canh phải trên một trục cố định.
- Chapter 13–16 và Appendix **không có số trang**; ghi chú ToC nói Options ở website.
- Trang mở ToC không header, footer, folio. Hai trang sau có header, không footer.
- **Một mép trái duy nhất** cho title, L1, chương, mục. Phân cấp chỉ bằng font, cỡ, màu, nhịp dọc. Màu chỉ áp lên tên chương và nhãn; số trang và dòng mục luôn đen.

| Backmatter L1 trong ToC | Trang |
|---|---|
| Answers to the self-assessment questions in Chapters 1 to 12 | 548 |
| Answers to the examination questions… | 561 |
| Glossary | 565 |
| Acknowledgements | 581 |
| Index | 583 |

Các số 548, 561, 565, 581, 583 đã khớp trang thật `[EXACT]`.

### CMP-01 · Khối mở
- **Cấu tạo:** khối đặc, vẽ trước tiêu đề, cạnh trên sát mép giấy. Hai biến thể:

| Thông số | Biến thể FM | Biến thể chương có số |
|---|---|---|
| Hình học | GEO-03: 231 px (90.1 bp) × 244–245 | x 132 → 368, y 0 → 244 (**92.1 × 95.2 bp**) |
| Màu | COL-02 | màu chương (đo #67B52C) |
| Baseline tiêu đề | 227–228 (88.7 bp) | **213 (83.1 bp)** |
| Nội dung trong khối | không | số chương TYP-CH-NUM trắng; hộp mực "1": x 229→291, y 104→213 |
| Toạ độ ngang | xem parity bên dưới | đúng cột lề recto (x = 132) |

- **Parity khối FM (CF-02):**

| Trang mở | Parity | Khối x | Vị trí đúng parity | Hệ quả |
|---|---|---|---|---|
| TOC iv | verso | 132 → 363 | 165 → 396 | cách chữ 63 px |
| Intro vii | recto | 166 → 397 | 132 → 363 | **đè 6 px lên chữ "I"** (x ≈ 392→403) |

  Hai toạ độ hoán đổi cho nhau. Do trang mở chương đặt đúng cột lề, khả năng đây là lỗi `[ESTIMATED]`. `compat-source=true`: verso x = 132 px (51.5 bp), recto x = 166 px (64.6 bp). `false`: trùng cột lề (recto 51.5 bp, verso 64.5 bp).
- Đáy khối FM thấp hơn baseline "Contents" 16 px (6.3 bp).
- **Đánh số:** biến thể chương hiện số Ả Rập trần, không chữ "Chapter". **Baseline số trùng baseline tiêu đề chương (213)** `[EXACT]`.
- **Hành vi:** chỉ ở Contents, Introduction và trang mở chương. **Không** dùng cho trang mở backmatter. Hai bộ tham số riêng (CF-08):

| | Mở FM | Mở chương |
|---|---|---|
| Rộng khối | 231 px | 236 px |
| Cao | 244–245 | 244 |
| Baseline tiêu đề | 227–228 | 213 |
| Màu | COL-02 | màu chương |

- **LaTeX:** TikZ `remember picture, overlay` neo `current page.north west` (hoặc `eso-pic`). Dựng thử ô chương đạt IoU 0.991 (không tính chữ số).

### CMP-02 · Tiêu đề mở FM ("Contents", "Introduction")
- **Cấu tạo:** TYP-TOC-TITLE, canh trái tại cột chữ, baseline 88.7 bp `[EXACT]`, không số, không rule.
- **Đánh số:** không.
- **Hành vi:** một lần mỗi phần. Với TOC, chữ này lặp ở header. Tiêu đề 2 dòng chưa có mẫu. Khoảng đến thân đầu: VR-15; đến mục ToC: VR-04.
- **LaTeX:** macro riêng (`\ibfmtitle`), `\thispagestyle{empty}`.

### CMP-03 · Tiêu đề nhóm L1 trong ToC
- **Mẫu:** `Core`, `Additional higher level (AHL)`, `Options`, `Answers, glossary and index`.
- **Cấu tạo:** TYP-TOC-L1, canh trái cột chữ, không nhãn màu, không số trang.
- **Đánh số:** không. Viết hoa kiểu câu.
- **Hành vi:** khoảng theo VR-05…10. Khoảng trước nhóm **không cố định** (VR-08 = 42, VR-09 = 27 bp), cần tham số từng lần. Giữ nhóm cùng chương đầu `[HYPOTHESIS]`.
- **LaTeX:** `\ibtocgroup[<before-skip>]{<title>}` ghi vào `.toc` bằng `\addtocontents`, kèm `\nopagebreak`.

### CMP-04 · Dòng chương trong ToC
- **Cấu tạo:** `Chapter N <Title>`, TYP-TOC-CH, cả chuỗi một màu chu kỳ. Số trang **đen**, serif TYP-TOC-PG1, cùng baseline.
- **Đánh số:** `Chapter` + khoảng trắng + số Ả Rập + khoảng trắng + tên. Không dấu chấm, không hai chấm, không xuống dòng.
- **Hành vi:** thụt 0; luôn đi cùng CMP-05 hoặc CMP-06. Dòng dài nhất (Chapter 1) kết thúc x = 1051 trên trang mở, còn ≈250 px tới vùng số trang. Ngắt 2 dòng chưa có mẫu. Khoảng trên: VR-03.
- **LaTeX:** `\l@chapter` tự định nghĩa (hoặc `titletoc`); màu lấy bằng `\ibCycle` (§6.2).

### CMP-05 · Nhãn màu chương
- **Cấu tạo:** GEO-02 cùng màu dòng chương, **không chữ**. Mép trái = L₀; mép phải cách cột chữ 11.5 bp.
- **Toạ độ dọc `[EXACT]` px:** đỉnh = baseline chương − 24.5 px (**9.6 bp trên**, dao động −24…−25); đáy = baseline + 42.5 px (**16.6 bp dưới**). Phủ dòng chương và dòng mục đầu.
- **Đánh số:** không.
- **Hành vi:** cao **cố định**, không theo số mục (Ch 4 có 5 mục, Ch 10 có 2 mục, nhãn bằng nhau). Không đổi nhịp dòng. Không tách khỏi dòng chương khi sang trang.
- **LaTeX:** `\llap{\smash{\textcolor{c}{\rule[-16.6bp]{90.1bp}{26.2bp}}}\kern11.5bp}` (9.6 + 16.6 = 26.2). Ổn định hơn TikZ overlay vì không cần hai lượt.

### CMP-06 · Nhãn Option
- **Cấu tạo:** như CMP-05 (đỉnh 1047, baseline chương 1071, cao 67) thêm `Option A…D` TYP-TAB trắng, **canh giữa ngang và dọc**.
- **Đánh số:** A–D, đếm độc lập, song song chương 13–16.
- **Hành vi:** chỉ chương tự chọn. Baseline chữ trong nhãn thấp hơn baseline tiêu đề ≈21 px (8 bp), không canh theo baseline.
- **LaTeX:** `\llap{\colorbox{c}{\parbox[c][26.2bp][c]{90.1bp}{\centering…}}}`, `\fboxsep=0pt`, đáy hạ −16.6 bp.

### CMP-07 · Dòng mục trong ToC
- **Cấu tạo:** `C.s Title`, TYP-TOC-SEC; số trang TYP-TOC-PG cùng baseline.
- **Đánh số:** `chương.mục`, không chấm cuối. Sau số là **một khoảng trắng từ thường**, không hộp rộng cố định (tên sau "1.1" và "1.2" bắt đầu lệch nhau ≈3 px).
- **Hành vi:** thụt **0**. `(AHL)` là một phần tên. Mục Options và Appendix không số trang. Mục 2 dòng chưa có mẫu.
- **LaTeX:** không dùng `\contentslabel`; đặt `\thecontentslabel\space`; không `\titlerule*`; đẩy số trang bằng `\hfill`.

### CMP-08 · Đoạn ghi chú ToC
- **Cấu tạo:** TYP-TOC-NOTE (= TYP-BODY), ragged-right, thụt 0, không nền, không khung; có CMP-14.
- **Đánh số:** không.
- **Hành vi:** ngay dưới CMP-03 (VR-10). Rộng bằng cột chữ 394.5 bp, lấn qua trục số trang. Mẫu 1 dòng ("Available on the website…") không chấm sau URL; mẫu 3 dòng có chấm.
- **LaTeX:** `\parbox{394.4bp}{\raggedright …}`.

### CMP-09 · Appendix trong ToC
- **Cấu tạo:** `Appendix`, TYP-TOC-CH màu COL-03, có CMP-05; hai dòng con serif **không số**.
- **Đánh số:** không số, chữ cái hay số trang.
- **Hành vi:** nhịp như chương (VR-02, 03).
- **LaTeX:** `\ibtocappendix`, màu theo RULE-COLOR n = 17.

### CMP-10 · Mục backmatter L1 trong ToC
- **Cấu tạo:** TYP-TOC-L1, số trang TYP-TOC-PG1 đen; không nhãn.
- **Đánh số:** không.
- **Hành vi `[EXACT]`:** tên dài ngắt 2 dòng, **không thụt treo**, leading 18 bp (VR-14), **số trang theo baseline dòng cuối**. Cả hai mẫu ngắt trước "Chapters 1 to 12" (tự động hay tay: `[HYPOTHESIS]`). Giữa mục: VR-13.
- **LaTeX:** giới hạn bề rộng tên ≈300 bp, số trang sau `\hfill` ở dòng cuối; cho phép `\\`.

## §3.2 Header, folio

### CMP-11 · Header chạy
- **Cấu tạo:** chữ TYP-HDR đen, baseline 130; folio CMP-13 ngoài rule; rule CMP-12.
- **Vị trí `[EXACT]`:** recto: chữ **kết thúc tại 1402** (mép phải trùng đầu phải rule). Verso thân và backmatter: chữ bắt đầu sát L₀ (mực x ≈164–170 do đệm bên của glyph).
- **Đánh số:** theo CMP-13.
- **Ma trận hiệu lực:**

| Ngữ cảnh | Verso | Recto | Màu rule và folio | Bằng chứng |
|---|---|---|---|---|
| FM (Contents) | **chỉ folio** (vi, viii) | `Contents` | COL-02 | Recto sạch ở [FULL-p9]: "Contents" 1305→1402, folio 1439→1461, mép ngoài cách giấy 108 |
| Thân chương | `<số chương> <tên chương>`; khe ≈12 px; không chữ "Chapter" | `<C.s> <tên mục>` | màu chương | 28/28 trang |
| Phần thi | `1 Measurements and uncertainties` (không đổi) | `Examination questions` (không số mục) | màu chương | p19, p20 |
| Answers | `Answers` | tên phần đầy đủ (`Answers to … in Chapters 1 to 12`) | COL-02 | 549–551, 562–563 |
| Glossary | `Glossary` | `Glossary` | COL-02 | 566–580 |
| Index | `Index` | `Index` | COL-02 | 584–585 |
| Acknowledgements | `Acknowledgements` | chưa có mẫu | COL-02 | 582 |

- **Hành vi:**
  - Trang mở: ẩn toàn bộ. Trang đầu phần thi **không** phải trang mở: vẫn có header.
  - Trang chỉ có hình hoặc trang cuối chương ngắn (p18) vẫn giữ header.
  - Mục 1.2 bắt đầu giữa p6 (verso); từ recto p7 header mang tên nó. Chưa có mẫu recto mở mục giữa trang (R-20).
  - Mark Answers không đổi theo tiêu đề chương bên trong; Glossary không đổi theo cấp độ.
- **Lỗi nguồn:** TOC trang v hiện **cả hai** bộ `v Contents` (trái: folio 74→89, chữ 134→232) và `Contents v` (phải: chữ 1305→1402). Bộ trái là phần thừa `[ESTIMATED]`; trang vi chỉ có folio.
- **LaTeX:** `fancyhdr`; `\fancyhead[LE]`, `\fancyhead[RO]`; `\fancyhfoffset[L]{101.4bp}` (lưới PAGE-02); xoá footer. `\chaptermark` → `\thechapter\ #1`; `\sectionmark` → `\thesection\ #1` (chỉ tên ngắn, không kèm essential idea). Phần thi: `\markright{Examination questions}`, không gọi `\chaptermark`. Backmatter: `\markboth{Answers}{<tên phần>}`. Tuỳ chọn compat nhân đôi.

### CMP-12 · Rule header
- **Cấu tạo:** GEO-01, rộng đúng khối trang; x: recto 132→1403, verso 165.5→1436.
- **Đánh số:** không.
- **Hành vi:** có trên mọi trang có header; toạ độ lặp đúng giữa các phần.
- **LaTeX:** `\renewcommand\headrule{{\color{ibRuleColor}\hrule width\headwidth height2.0bp}}`; mép trên cách baseline header 2.7 bp. Dựng thử rule: IoU 1.000.

### CMP-13 · Folio
- **Cấu tạo:** TYP-HDR-FOLIO, **ngoài** bề rộng rule, phía lề ngoài, cùng baseline chữ header.
- **Đánh số:** La Mã thường (FM), Ả Rập.
- **Hành vi `[EXACT]` px:** **neo theo mép ngoài**, nở vào trong. Verso: mép mực trái 107–109 px (≈42 bp). Recto: mép mực phải 1458–1461 (cách mép giấy 108–111 px). Đúng cho 1, 2, 3 chữ số và `viii` (107→147, còn 19 px tới rule). Khe tới rule ở `vi`: 37 px, `v`: 43 px. Không có folio chân trang.
- **LaTeX:** hộp rộng cố định ≈22.5 bp (64.5 − 42) canh về phía ngoài: `\rlap{\hbox to22.5bp{\hfil\thepage}}` và bản đối xứng.

## §3.3 Trang mở chương

### CMP-22 · Tiêu đề chương
- **Cấu tạo:** TYP-CH, một dòng, canh trái cột chữ (mực từ x = 395 do đệm chữ M), baseline 213; cách đáy khối 31 px; không rule.
- **Đánh số:** số nằm trong CMP-01 (biến thể chương).
- **Hành vi:** trang mở **không header, folio, footer**. Mẫu rộng 927/1012 px. Tiêu đề dài hơn cột, số 2 chữ số, trang verso: chưa có mẫu (WL-28). Trang này có thể chứa Essential Ideas, mục đầu, thân, NoS, bảng toàn khổ ở đáy (xuống tới 1946, dùng `\enlargethispage{9bp}`).
- **LaTeX:** `\@makechapterhead` tự viết, `\thispagestyle{empty}`; khối vẽ overlay theo toạ độ trang; đặt baseline tuyệt đối.

### CMP-23 · Hộp ESSENTIAL IDEAS
- **Cấu tạo** (px từ góc trên trái trang, recto; **không khung bên, không nền thân**):

| Phần | Toạ độ |
|---|---|
| Tab | x 390 → 790 (156 bp), y 282 → 336.4; hai góc trên r = 26 (GEO-08) |
| Thanh ngang | x 390 → 1403, y 313 → 336.4 (9.1 bp), đầu phải vuông |
| Nhãn "ESSENTIAL IDEAS" | mực x 419 → 751, baseline 323, trắng; đệm trái 29 |
| Bullet | GEO-07 tại x = 391; chữ treo +30 px (**11.5 bp**) |
| Rule đáy | GEO-09 |

  Mép trái tab 390, thanh kết thúc 1403: rộng bằng cột chữ (±1 px). Toàn hộp màu COL-10.
- **Đánh số:** không. Một hộp mở chương, mẫu 3 ý; số ý thay đổi được.
- **Hành vi:** không nằm cột lề; dùng sans; leading VR-26, không `itemsep`; mép phải so le, dài nhất 1400; ngắt trang chưa có mẫu, đề xuất cấm. VR-24, 25, 27, 28.
- **LaTeX (đã dựng thử):** không tính chữ nhãn, IoU đường bao **0.984** (lệch chủ yếu ≈1 px ở đáy dưới tab); rule đáy **1.000**. Thân dùng `ibitem` với `itemsep=0pt`. Mã ở §6.4. Bản thật phải tách đầu hộp và rule đáy để thân co giãn.

## §3.4 Phân cấp tiêu đề

| Cấp | Thành phần | Nhận dạng |
|---|---|---|
| L0 | CMP-22 | Sans đậm 24.8, màu chương |
| L1 | CMP-24 | Sans thường 18.2, màu chương, số `C.s` |
| L2 | CMP-17 | Sans thường 14, đen, ô vuông |
| L3 | CMP-18 | Sans thường 12.3, xám |
| L4 | CMP-33 | **Serif đậm** 11.4, đen |
| Chủ đề NoS | CMP-25 | Sans đậm 10.6, COL-12 |

### CMP-24 · Tiêu đề mục kèm "essential idea"
- **Cấu tạo:** `1.1 Title` (TYP-SEC), **cùng dòng** ` – <câu>` (TYP-SEC-SUB), chung baseline. Dòng phụ đề tiếp theo về mép trái cột, không thụt treo. Không rule, không ô.
- **Đánh số:** `chương.mục`, một khoảng trắng, không chấm cuối.
- **Hành vi `[EXACT]`:**
  - Phụ đề tương ứng ý thứ s trong Essential Ideas (1.1, 1.2, 1.3 khớp ý 1, 2, 3 về nội dung), **bỏ dấu chấm cuối**.
  - Câu chữ **không theo một quy tắc** (CF-15): 1.1 và 1.2 viết thường chữ đầu, **1.3 viết hoa** ("– Some quantities…"); 1.2 viết "because of the" còn Essential Ideas viết "due to the". Vì vậy **`idea` là văn bản tự do, nhập riêng**, không sinh tự động.
  - Nối bằng en dash có khoảng trắng.
  - Mục mới **không sang trang** (giữa trang p6, đầu trang p15); leading 34 px ở 3/3 mẫu.
  - Giữ cùng trang với nội dung kế `[HYPOTHESIS]`.
- **LaTeX** (chưa biên dịch): `\ibsection{title}{idea}` dựng **một đoạn**, `\baselineskip=13.3bp`; chỉ `title` vào ToC và mark.

### CMP-17 · H2 có ô vuông (H-FM)
- **Cấu tạo:** GEO-05 tại **mép trái cột chữ** (không treo ra lề); gốc chữ +44–45 px (**17.2 bp**); TYP-H-FM. Không rule, không nền. Ô: COL-02 (FM), `ibChSquare` (chương); chữ đen.
- **Mẫu:** Using this book; Author profiles; Authors' acknowledgements; Fundamental and derived SI units.
- **Đánh số:** không.
- **Hành vi:** VR-20, 21; đoạn sau không thụt `[EXACT]`. Ngắt 2 dòng: **treo tại gốc chữ**, leading 16 bp. Mẫu FM dài nhất 459 px.
- **LaTeX:** macro `\ibHead` (§6.3); không dùng khoảng mặc định của `titlesec`; cần cho ngắt trang **trước** tiêu đề (bản thử dùng `\nobreak`).

### CMP-18 · H3 xám (H-NAME)
- **Cấu tạo:** TYP-H-NAME, thụt 0, không ô.
- **Mẫu:** John Allum; Christopher Talbot; The fundamental units of measurement.
- **Đánh số:** không.
- **Hành vi:** VR-22, 23; đoạn sau không thụt; ngắt 2 dòng về mép trái cột, leading 16.4 bp; nên giữ với ≥2 dòng sau `[HYPOTHESIS]`.
- **LaTeX:** biến thể dưới của `\ibHead`.

### CMP-33 · H4 serif
- **Cấu tạo:** TYP-H4, thụt 0, không ô, không số.
- **Mẫu:** Rules for uncertainties in calculations; Graphical method; Trigonometric method; Using computer spreadsheets…; Exchanges of thermal energy.
- **Đánh số:** không.
- **Hành vi:** VR-35; đoạn sau không thụt.
- **LaTeX:** `\ibsubsubhead` theo mẫu `\ibHead`.

### CMP-25 · Tiêu đề chủ đề Nature of Science
- **Cấu tạo:** TYP-H-NOS tại cột chữ, **chung baseline với nhãn CMP-19**.
- **Mẫu:** Common terminology; Improvement in instrumentation; Certainty; Uncertainties; Models in three dimensions…
- **Đánh số:** không.
- **Hành vi:** VR-31; đoạn sau không thụt; được 2 dòng (p113), leading 12 bp, về mép trái cột. Đi cặp với CMP-19; dùng riêng chưa thấy.
- **LaTeX:** môi trường `ibNoS{<chủ đề>}` sinh nhãn, tiêu đề, thanh móc.

## §3.5 Khối nội dung

### CMP-28 · Worked example
- **Cấu tạo:**
  - Khung GEO-11 từ L đến R (lệch ≤ ±3 px giữa mẫu).
  - Nhãn "Worked example" nền COL-24, **góc trên trái trong khung**: cao 40 px (15.6 bp), rộng ≈222 px (86.6 bp), chữ cách mép khung ≈9 px.
  - Đề trên nền trắng, TYP-BOX: số đậm COL-24 tại L+9, chữ tại L+42 (**16.4 bp**). Ý `a b c` đậm COL-24 thẳng cột chữ đề.
  - **Panel lời giải** COL-25 không viền, thụt hai bên ≈15–18 px (6–7 bp), cách đáy khung 8–13 px.
- **Đánh số:** số trần, **reset theo chương** `[EXACT]` (Ch 1: 1–6; Ch 3: 1–3). Tham chiếu `Worked example 1`.
- **Hành vi:** một hộp một ví dụ; công thức canh trái, thụt ≈43 px. **Biến thể có hình (p18):** panel nửa trái (x 442 → 888), hình và caption nửa phải, ô caption COL-24. Chưa thấy ngắt trang. Khoảng ngoài VR-36.
- **LaTeX:** `tcolorbox` (`enhanced, sharp corners, boxrule=1bp`); nhãn là `overlay` ở `frame.north west`; sau `\tcblower` lồng `tcolorbox` nền COL-25; bộ đếm `ibexample[chapter]` hiển thị `\arabic`. Toạ độ đã kiểm ở §6.5 (IoU 0.990 khung và nhãn / 0.994 panel).

### CMP-29 · Hộp câu hỏi tự đánh giá (không tiêu đề)
- **Cấu tạo:** nền COL-26 từ L đến R; GEO-12 COL-27 trên và dưới; **không viền bên, không nhãn tiêu đề**.

| Cấp | Nhãn | Vị trí nhãn | Gốc chữ |
|---|---|---|---|
| 1 | số đậm COL-11, **canh phải** theo hộp số | mép phải ≈ L+26; số 2 chữ số bắt đầu L+9 | L+42 (16.4 bp) |
| 2 | `a b c` đậm COL-11 | L+41 | L+63 (24.6 bp) |
| 3 | `i ii` đậm COL-11 | gốc chữ cấp 2 | thụt thêm một bậc |

  Câu chỉ có ý con: `a` **cùng dòng** với số (p110). Dòng đầu: baseline cách đỉnh 29 px (11.3 bp); dòng cuối cách đáy ≈19 px (7.4 bp); leading 26; giữa câu VR-39.
- **Đánh số:** liên tục trong chương, **reset theo chương** `[EXACT]` (Ch 1: 1–8; Ch 3: 1–22); nhiều hộp mỗi chương. Tham chiếu `question 16`.
- **Hành vi:** có thể mở bằng câu dẫn không số tại L+9; chứa được hình, ảnh, bố cục 2 cột (p112, p117); ô caption bên trong **cyan**. Chưa thấy ngắt trang.
- **LaTeX:** `tcolorbox` (`frame hidden, borderline north={0.5bp}{0pt}{ibQRule}, borderline south=…`); `enumitem` 3 cấp, cấp 1 `align=right`; bộ đếm `ibq[chapter]` + `resume`. Nền IoU 0.996.

### CMP-30 · ToK Link
- **Cấu tạo:** nền COL-19, không viền, đệm 15–16 px (6 bp).

| Dòng | Style | Baseline từ đỉnh (px) |
|---|---|---|
| "ToK Link" | TYP-TOK-TITLE | 36 |
| Chủ đề | TYP-TOK-SUB | 69–70 |
| Dẫn đề | TYP-BOX-IT | 98–99, leading 26 |
| Thân | TYP-BOX | cách đoạn VR-39 |

  Baseline cuối cách đáy 15–16 px. Trích dẫn có tác giả canh phải (p7).
- **Đánh số:** không.
- **Hành vi `[EXACT]`:** hai bề rộng: **hẹp** = cột chữ, 1 cột (p3, p7, p18, p111); **rộng** = khối 495.8 bp, **2 cột** (p2): cột trái từ đệm 15 px, cột phải từ x = 816 (verso), mỗi cột ≈604 px, khe ≈32 px (12.5 bp). Chọn tay.
- **LaTeX:** `\begin{ibToK}[wide]` với `multicols` hoặc `tcbraster`; bản wide kéo trái 101.4 bp. Chưa dựng thử.

### CMP-31 · Hộp chuyên đề (Additional Perspectives, Utilizations)
- **Cấu tạo:** nền COL-21 phủ **cả khối** (recto 132.5→1403; verso 165.5→1436).
  - **Nhãn cột lề:** nền COL-20, x = mép khối + 14 px, rộng 218.5 px (85 bp), cách đỉnh 15 px, cao **60.5 px (2 dòng)** hoặc **34 px (1 dòng)**, TYP-PANEL-LABEL canh giữa.
  - Tiêu đề TYP-PANEL-TITLE tại cột chữ, baseline cách đỉnh 38 px.
  - Thân **serif** TYP-BODY, **không thụt, cách đoạn +6 bp**.
  - Câu hỏi serif: số COL-20 tại L, ý con tại L+37 (14.4 bp), chữ ý tại L+74 (28.8 bp).
- **Đánh số:** **reset theo từng hộp** `[EXACT]` (cả hai mẫu bắt đầu 1), độc lập CMP-29.
- **Hành vi:** hình bên trong có chữ chạy quanh (p113, p118); cao gần trọn trang được; chưa thấy ngắt trang.
- **LaTeX:** `tcolorbox` rộng 495.8 bp, `grow to left by=101.4bp`, nhãn `overlay`; chạy quanh bằng `wrapfig2` hoặc chia `minipage` tay. IoU nền 0.999, nhãn 1.000 (**chỉ so phần cột lề**).

### CMP-32 · Dải nhấn công thức và định nghĩa
- **Cấu tạo:** nền COL-22 từ L đến R, không viền, không nhãn.

| | Công thức / câu ngắn (`eq`) | Định nghĩa nhiều dòng (`def`) |
|---|---|---|
| Thụt chữ từ L | **84 px = 32.8 bp** (p11, p15, p110) | **25 px = 9.8 bp** (p111, p114) |
| Đỉnh dải → baseline đầu | 29.5 px | 29 px |
| Baseline cuối → đáy | 11 px (1 dòng); 34 px (phân số) | 9 px |
| Cao mẫu | 40.5 (1 dòng); 73.5 (phân số) | 69 (2 dòng) |

- **Đánh số:** **không đánh số** `[EXACT]`.
- **Hành vi:** thuật ngữ bên trong dùng COL-11 (CF-11); khoảng ngoài VR-34; đoạn sau không thụt. Quy tắc chọn thụt `[HYPOTHESIS]`.
- **LaTeX:** `\newtcolorbox{ibBandBox}` (`blanker, interior engine=standard, colback=ibBand`), tuỳ chọn `eq`/`def`; `\ibkey` tự đổi màu bên trong. IoU 3 dải 0.999.

## §3.6 Câu hỏi thi (và bộ đếm)

### CMP-38 · Tiêu đề phần thi
- **Cấu tạo:** GEO-13 + TYP-EXAM-TITLE: "Examination questions – a selection". Không rule, không nền.
- **Đánh số:** không; **không có trong ToC**.
- **Hành vi `[EXACT]`:** trang mới; trang trước không giãn; trang đầu **vẫn có header**; dùng `\clearpage` (không ép recto); 1 dòng.
- **LaTeX:** `\ibExamTitle` (§6.6). Môi trường `ibExamSection` (tương đương `\textwidth` tạm = 495.8 bp) chuyển sang PAGE-05 bằng `adjustwidth{-101.4bp}{0pt}` (CF-18). `\newgeometry` không dùng được vì lề chẵn/lẻ đặt tay.

### CMP-39 · Câu trắc nghiệm (Paper 1)
- **Cấu tạo:** tiêu đề nhóm "Paper 1 IB questions and IB style questions" (TYP-EXAM-SUB). Câu: `Qn` đậm tại L₀, đề +58, phương án `A–D` đậm tại +58, chữ +95. Không nền, không khung.
- **Đánh số:** `Q1…Q10`, viết liền, không chấm; nhãn **canh trái** trong hộp 22.6 bp ("Q10": mực 167→214, chữ 225). Bộ đếm độc lập CMP-29; reset theo chương `[ESTIMATED]`.
- **Hành vi `[EXACT]`:**
  - Dòng tiếp treo +58.
  - **Dấu câu (9/9 câu có phương án dạng dòng):** đề kết `:` → phương án cuối **có** chấm; đề kết `?` → **không**.
  - Một câu có thể: đề → hình → **đoạn đề tiếp** (không nhãn, +58) → phương án (Q4).
  - Phương án có thể là bảng (CMP-27 preset `exam`).
  - Trang ngắt giữa hai câu (Q6 → Q7); trong câu chưa có mẫu, đề xuất cấm.
  - **Không hiện điểm số** (Paper 1).
- **So với CMP-29:**

| | CMP-29 | CMP-39 |
|---|---|---|
| Nền | COL-26 + rule | không |
| Nhãn | số trần cyan canh phải | `Qn` đen canh trái |
| Ý | `a b c` cyan | `A B C D` đen |
| Cỡ/leading | 8.4/10 | 10.6/12.09 |
| Rộng | cột chữ | toàn khối |

- **LaTeX (đã dựng thử):** §6.6.

### CMP-41 · Dòng ghi nguồn
- **Cấu tạo:** `© IB Organization`, TYP-CREDIT, **canh phải sát mép khối** (verso mực 1276→1435).
- **Đánh số:** không.
- **Hành vi:** đặt **sau** câu được trích (Q8, Q10); câu khác không ghi. VR-42b/d.
- **LaTeX:** `\ibcredit{IB Organization}` = `\par\nopagebreak\hfill\textit{…}`.

## §3.7 Công thức, ký hiệu

### CMP-34 · Công thức hiển thị không nền
- **Cấu tạo:** **canh trái, thụt đúng 36–37 px (14.2 bp = `\parindent`)** `[EXACT]`, không canh giữa; chuỗi công thức mỗi dòng một cái, canh trái chung.
- **Đánh số:** không.
- **Hành vi:** VR-33; chữ nối (`and`, `so that`) đứng riêng, thụt 0; đoạn sau không thụt.
- **LaTeX:** `fleqn`, `\mathindent=14.2bp`; `\abovedisplayskip=\belowdisplayskip=9bp` (đặt cả bản short).

(Dải nhấn: CMP-32. Toán trong đáp án: CMP-48. Quy ước đơn vị: MIC-15, 16, 19–22.)

## §3.8 Hình, đồ thị

### CMP-35 · Hình và 6 chế độ đặt
| Mã | Chế độ | Caption | Mẫu |
|---|---|---|---|
| M1 | Trong cột chữ | Ở lề, **đỉnh canh đỉnh hình** | 1.8, 1.9, 1.11, 1.13, 3.4, 3.12, 3.13 |
| M2 | Toàn khối, đơn hoặc cặp | **Dưới** từng hình | 1.2+1.3, 1.5, 1.7, 3.7+3.8, 3.10+3.11, 3.16+3.17 |
| M3 | Trong cột lề | Dưới hình, trong lề | 1.10 |
| M4 | Cột trái rộng (148→≈585) + cột chữ hẹp (627→1403 = 303 bp; khe ≈16 bp) | Dưới hình | p109 |
| M5 | Nửa phải cột chữ, chữ chạy quanh | Dưới hình | 1.4, 1.6, 1.12, 1.14 |
| M6 | Trong hộp | Dưới hoặc ở lề; ô theo màu hộp | 1.15, 3.5, 3.6, 3.9, 3.14, 3.15 |

- **Cấu tạo:** ảnh không viền, không bo, không bóng. Đồ thị thân bài: nhãn sans ≈8 bp, trục đen có mũi tên, tên trục tung xoay 90°, lưới cyan, đường dữ liệu đỏ hoặc cyan, thanh sai số xanh lá trên nền xanh nhạt `[ESTIMATED]`. Bảng tính 1.7 là ảnh (font riêng), coi như hình.
- **Đánh số:** `Figure C.n` reset theo chương `[EXACT]`; hình ghép nhãn **a, b** sans (đậm hoặc thường) góc trên trái, trắng trên ảnh tối. Tham chiếu `Figure 1.10a`.
- **Hành vi:** caption theo CMP-26; thanh móc NoS chạy qua hình tới baseline cuối caption (p119).
- **LaTeX:** đặt tại chỗ (không float trôi); macro riêng M1–M5; M4 cặp `minipage` ngoài cột; M5 `wrapfig2` hoặc chia tay; đồ thị `pgfplots` style `ibplot`.

### CMP-40 · Đồ thị đề thi (đen trắng)
- **Cấu tạo:** lưới **322×322 px (125.6 bp)**: x 629.5→951.5, y 954.5→1276.5 (p19); **25×25 ô** 12.9 px (5.0 bp); đường chính mỗi 5 ô COL-29; phụ COL-28 ≈1 px; khung đen ≈1 px; vạch chia ngoài trục; nhãn sans ≈8 bp; tên trục tung xoay 90° sát đầu trên; tên trục hoành canh phải dưới trục; không mũi tên; điểm là chữ thập đen có thanh sai số đầu chặn.
- **Đánh số:** **không số, không caption, không ô vuông** `[EXACT]`.
- **Hành vi:** canh giữa theo hộp gồm nhãn (563→966, tâm 764.5; tâm khối 767.5) `[ESTIMATED]`; VR-41.
- **LaTeX** (chưa biên dịch): `pgfplots` `width=height=125.6bp, scale only axis, minor tick num=4, grid=both`; style `ibplot exam` (CF-21).

## §3.9 Bảng và caption

### CMP-26 · Caption chung cho bảng và hình (quy tắc hiệu lực, CF-12)
- **Cấu tạo:** ô vuông GEO-04 (COL-15 trong luồng chính; theo màu hộp khi trong hộp: COL-24, cyan), đáy trên baseline; nhãn TYP-CAP-LABEL và mô tả TYP-CAP-DESC là **một đoạn liền tự ngắt dòng** ("Table 1.2 Some / named derived units"; "Figure 3.4 One / hand is…"). Mô tả chỉ xuống dòng riêng khi hết chỗ ("Table 1.1 / Fundamental units"). Leading 12 bp (31–32 px). Ở lề: x từ mép khối +16 đến +231 (recto bắt đầu 148; verso 181); dòng sau về mép đó; chữ sau ô bắt đầu ≈ +26 px (x ≈174–175 recto).
- **Đánh số:** `Table C.n` / `Figure C.n`; mô tả **không chấm cuối** (caption ngắn); tham chiếu `Table 1.1`.
- **Hành vi: vị trí `[EXACT]`:**

| Đối tượng | Vị trí caption |
|---|---|
| Trong cột chữ | Ở lề, **đỉnh ô vuông = đỉnh rule đầu bảng** (kiểm 1.2, 1.3, 1.4, 3.1, 3.2) hoặc đỉnh hình |
| Chiếm cả cột lề, ở đáy trang (Table 1.1) | Ở lề phía trên; hai baseline **trùng hai baseline thân cuối** trước bảng (1573, 1604), tức canh đáy |
| Toàn khối, còn chỗ dưới | Dưới đối tượng: đỉnh ô cách đáy đối tượng **24–25 px (9.6 bp)** |

- **LaTeX:** không dùng `\caption` mặc định; `\parbox` qua `\llap` (đỉnh hoặc đáy) hoặc dưới đối tượng; `\refstepcounter{table|figure}`.

### CMP-27 · Bảng dữ liệu
- **Cấu tạo:** không nền, không đường dọc; rule COL-11 (GEO-10); rule trên và dưới hàng tiêu đề **đậm**, các rule khác mảnh, **rule đáy mảnh**. Tiêu đề cột dạng `Đại lượng/đơn vị` (`Mass/kg`), TYP-TAB-HEAD; thân TYP-TAB-BODY. Cột số canh giữa, phải hoặc theo hàng đơn vị tuỳ bảng.
- **Đánh số:** CMP-26.
- **Ba bề rộng:** (a) trong cột chữ, **rộng theo nội dung, canh trái** (415, 432, 491, 659 px) hoặc đủ cột (1013); (b) toàn khối (147–147.5 → 1403 = **489.7 bp**); (c) **cặp song song** 148→759 và 784→1402, khe 25 px (9.8 bp), mỗi bảng caption dưới.
- **Ba mật độ:**

| Preset | Pitch hàng đơn | Rule | Bảng mẫu |
|---|---|---|---|
| `compact` | **31 px = 12 bp** | GEO-10 | 1.1, 1.2, 1.3 |
| `relaxed` (mặc định) | **36–37 px = 14.2 bp** | GEO-10 | 1.4, 1.5, 1.6, 3.1, 3.2 |
| `exam` | hàng tiêu đề 47 px (18.3 bp); dữ liệu **52 px (20.3 bp)** | GEO-14 | Q8 |

- **Công thức hàng `compact` `[EXACT]` ±1:** cao `31 + 26(n−1)` px; baseline đầu cách rule trên ≈24 px (9.4 bp); baseline cuối cách rule dưới ≈7 px (2.7 bp); leading trong ô 26 px (10.1 bp). Ô canh đỉnh. Công thức này **không** áp cho preset khác.
- **Mẫu cột Table 1.1 (toàn khối):**

| Cột | Gốc chữ từ mép trái bảng | Rộng | Canh |
|---|---|---|---|
| Quantity | 17 px = 6.6 bp | 217 px = 84.7 bp | trái |
| Name | 233.5 = 91 bp | 107 = 41.7 bp | trái |
| Symbol | tiêu đề 340.5 = 132.8 bp; **giá trị 358 = 139.6 bp** | 104 = 40.6 bp | trái; giá trị thụt thêm 17–18 px |
| Definition | 444.5 = 173.4 bp | tới mép phải: 811 = 316 bp | trái, ragged |

  Rộng cột suy từ gốc chữ `[ESTIMATED]`. Toạ độ tâm rule (đã hiệu chỉnh): đậm y = 1623.0, 1654.1; mảnh 1685.2, 1742.5, 1799.5, 1856.8, 1887.9, 1945.0.
- **Preset `exam` (phương án của câu thi):** hộp x 225→999 (verso), 774 px (**302 bp**), mép trái = trục chữ đề (+59). Rule tâm: đậm 422.7, 469.5; mảnh 526.1, 577.9, 629.9, 681.9.

| Phần (từ mép trái bảng) | px | bp |
|---|---|---|
| Chữ cái `A–D` | 1–2 | ≈0.6 |
| Tiêu đề cột 1 (x trang 322→532) | 97→307 | 38→120 |
| Giá trị cột 1 | 157 | 61 |
| Tiêu đề cột 2 (x trang 650→881) | 425→656 | 166→256 |
| Giá trị cột 2 | 494 | 193 |

  Giá trị canh trái tại trục cố định; tiêu đề đặt rộng hơn, phủ trên giá trị `[ESTIMATED]`. Không caption, không số; thuộc về câu hỏi.
- **Hành vi:** chữ chạy cạnh bảng hẹp (p3: cột chữ phải từ x ≈886). Ngắt trang chưa có mẫu (WL-30).
- **LaTeX:** `tabularray`, cột rộng tự nhiên; `dense=compact|relaxed|exam`; bảng toàn khối dịch trái `\hspace*{-95.3bp}` (từ cột chữ 391 về 147.5). Rule đã thử bằng TikZ: độ dày lệch ≤0.3 px; hai rule đầu lệch tâm 0.6 px ở bản thử, toạ độ trên đã hiệu chỉnh (chưa dựng lại). **Bảng hoàn chỉnh chưa dựng thử.**

## §3.10 Đoạn văn, danh sách, bố cục cục bộ

### CMP-15 · Đoạn thân bài
- **Cấu tạo:** TYP-BODY trong cột 394.5 bp, ragged-right.
- **Đánh số:** không.
- **Hành vi `[EXACT]`:** thụt 36–37 px (**14.2 bp**); không thụt sau tiêu đề mở, mọi tiêu đề, danh sách, công thức, dải, hộp, hình; đoạn trước danh sách vẫn thụt. Ngoại lệ: trong CMP-31 không thụt, cách đoạn +6 bp.
- **LaTeX:** gán `\parindent=14.2bp` **sau** `\raggedright` (lệnh này đặt về 0). Chặn thụt sau môi trường bằng `\@afterindentfalse`/`\@afterheading`. Phần tự chặn thụt sau danh sách chưa thử riêng.

### CMP-16 · Danh sách ô vuông cấp 1
- **Cấu tạo:** GEO-04 tại mép trái cột; chữ treo +36–37 px (**14.2 bp = `\parindent`**); khe ô → chữ ≈8.35 bp; dòng tiếp thẳng hàng chữ. Màu ô: **màu chương** trong chương (Ch 1 #67B52D, Ch 3 #009DB0), COL-02 ở FM.
- **Đánh số:** không. Có thể mở bằng nhãn đậm kèm `:` (**Core:**, **Options:**).
- **Hành vi:** cạnh phải không thụt; VR-17…19; item là mảnh câu thì viết thường, không dấu câu, chỉ item cuối có chấm; **ngắt trang được giữa item** `[EXACT]` (trong một item chưa thấy); item có thể kèm vật thể lề; dùng được trong cột hẹp. Danh sách số ngoài hộp không có trong mẫu; số 3 cấp chỉ trong hộp và đề (CMP-29, 31, 39).
- **LaTeX (khoảng cách đã dựng thử):** §6.3.

### CMP-36 · Vùng 2 cột cục bộ
- **Cấu tạo:** M4, M5 đổi bề rộng chữ **giữa trang**; H2, đoạn, dải đều theo bề rộng hẹp rồi trở lại đầy (p109: từ y ≈1340).
- **Đánh số:** không.
- **Hành vi:** khai báo tay từng vùng.
- **LaTeX:** không tự động hoá bằng float.

## §3.11 Cột lề

**Quy tắc chung:** vật thể lề **neo vào dòng đầu của đoạn hoặc item** liên quan `[EXACT]`; không chiếm chiều cao, không đẩy chữ; dịch theo parity, luôn bên trái. b = baseline dòng neo.

### CMP-19 · Nhãn "Nature of Science" và thanh móc
- **Cấu tạo:** GEO-06, COL-12. Hộp **x 132→369 (recto), 165→402 (verso)**, rộng 237 px (trang mở Ch 1: y 950→995; mẫu Intro dùng b = 1164); chữ TYP-MARGIN-LABEL đệm trái ≈12 px (4.7 bp), đệm phải ≈8 px; chữ bắt đầu x = 144 (recto). Thanh dọc 2.0 bp liền mép trái.
- **Toạ độ quanh b:**

| Điểm | px | bp |
|---|---|---|
| Đỉnh hộp | b − 28 (mẫu chương: 950 với b = 979) | 10.9 trên |
| Đáy hộp | b + 16–17 | 6.6 dưới |
| Baseline chữ nhãn | b (đo b + 1 ở Intro) | 0 |
| Đáy thanh | **baseline dòng cuối của nội dung gắn nhãn** (Ch 1: 1392) | |

- **Đánh số:** không.
- **Hành vi:** thanh chạy qua cả hình, tới baseline cuối caption (p119); tiêu đề đi kèm được 2 dòng; đoạn H3 sau môi trường nằm ngoài thanh. Quy tắc đáy thanh `[ESTIMATED]`. Ở Intro: hộp 227 px (CF-05), thanh cụt tại b+62 px (24.2 bp, ≈ baseline dòng 3 của item 6 dòng; CF-06) → tham số tay. Nhãn nhiều dòng và ngắt trang chưa có mẫu.
- **LaTeX:** `\tikzmark`/`zref-savepos` (2 lượt) hoặc `tcolorbox breakable` với `borderline west`. Trong item, độ dời ngang cộng thêm 14.2 bp. Chưa dựng thử.

### CMP-20 · Icon International mindedness
- **Cấu tạo:** địa cầu COL-06, kinh vĩ tuyến trắng nghiêng; 53–54 × 53–55 px (≈21 × 21.5 bp).
- **Đánh số:** không, không chữ.
- **Hành vi:** vị trí theo trang (CF-07):

| Mẫu | x | y so với b |
|---|---|---|
| Intro (recto) | 312→366 | −21 / +34 |
| Ch 1 mở chương (recto) | 299→353 | −18 / +36 |
| p3 (recto) | 299→352 | — |
| p109 (recto) | 312→366 | — |
| p15 (recto) | 298→352 | — |

  Tham số tay; mặc định recto mép phải 353 px; đỉnh b − 18…21.
  **Chưa có mẫu địa cầu trên verso** (MG-04). Khi dựng, khai báo x **tương đối so với L**; vị trí verso suy theo quy tắc dịch theo parity của CMP-19, 21, 26 `[ESTIMATED]`.
- **LaTeX:** vẽ lại vector (TikZ `\pic` hoặc PDF), `\ibMargin[x=…]{…}`.

### CMP-21 · Icon Skills
- **Cấu tạo:** 3 bánh răng COL-13, lõi có vòng trắng; 75–76 × 63–64 px (29.6 × 25 bp).
- **Đánh số:** không.
- **Hành vi:** recto x 290/291/293 → 366–369; verso 324→399; khe tới cột chữ **25 px trên cả hai mặt** `[EXACT]`; đỉnh b − 18 (7 bp), đáy b + 46 px.
- **LaTeX:** như CMP-20.

Quy tắc canh: ở Intro hai icon **canh phải** (366–369 px, cách chữ 22–25 px), không canh tâm (339 và 331); đỉnh icon ≈ đỉnh chữ hoa dòng đầu. Quy tắc "mép phải 366–369" không đúng cho mọi trang (CF-07).

### CMP-37 · Icon bàn tay
- **Cấu tạo:** tròn COL-23 Ø 53 px (20.7 bp), bàn tay trắng kiểu con trỏ; recto x 306→359; đỉnh ≈ b − 22.
- **Đánh số:** không.
- **Hành vi:** neo đoạn nhắc tài liệu website (1 mẫu, chức năng `[HYPOTHESIS]`).
- **LaTeX:** `\ibMargin`.

(Nhãn lề của hộp chuyên đề: CMP-31. Caption lề: CMP-26. Hình lề: CMP-35 M3.)

## §3.12 Backmatter

### CMP-42 · Tiêu đề mở backmatter
- **Cấu tạo:** TYP-BM-TITLE; tuỳ chọn `origin=block|text` (CF-28): Answers, Glossary, Index tại **mép khối** (mực 167–169 verso; 133–137 recto); Acknowledgements tại **cột chữ** (mực 391 recto; chữ Ack bắt đầu 389–391 recto, 423–425 verso). Không số, không rule, **không khối xám**. Baseline 227.
- **Đánh số:** không.
- **Hành vi `[EXACT]`:** trang mở ẩn header/folio/footer (5/5); nội dung bắt đầu cùng trang; mở được verso (548) và recto (561, 565, 581, 583); 1 hoặc 2 dòng (VR-43b). Ngắt dòng hai tiêu đề Answers không cùng vị trí ngữ nghĩa ("…questions in / Chapters 1 to 12"; "…examination / questions in Chapters 1 to 12") và khác ToC → cho nhập `\\` tay.
- **LaTeX:** `\ibbackmattertitle[origin=…,scale=…]{…}`, baseline tuyệt đối, `\thispagestyle{empty}`, `\clearpage`, rồi `multicols*`.

### CMP-43 · Tiêu đề chương trong đáp án
- **Cấu tạo:** `N Tên chương`, TYP-ANS-CH, trong cột; 2 dòng, **không thụt treo**.
- **Đánh số:** số chương + khoảng trắng.
- **Hành vi:** VR-46a/b/f; không sang trang/cột riêng (Ch 2 giữa cột 1 trang 548; Ch 5 giữa 562; Ch 3 ở đầu 551, không rõ ngắt tay hay ngẫu nhiên); giữ với nội dung sau `[HYPOTHESIS]`.
- **LaTeX:** `\ibanschapter{N}{Tên}` + `\needspace` ≈4 dòng.

### CMP-44 · Tiêu đề Paper
- **Cấu tạo:** `Paper 1`, `Paper 2`; TYP-ANS-PAPER; thụt 0.
- **Đánh số:** theo đề; đáp án tự đánh giá không có cấp này.
- **Hành vi:** VR-46c…e.
- **LaTeX:** `\ibpaper{n}`.

### CMP-45 · Khoá trắc nghiệm
- **Cấu tạo:** cặp `số chữ`, TYP-ANS-BODY không đậm; hàng cách 31 px; **bỏ chữ "Q"**.

| Dạng phổ biến: cặp 1–5, từ gốc cột (px) | |
|---|---|
| Số | 0, 100, 199, 299, 394–395 |
| Chữ cái (hàng 1 chữ số) | 35, 135, 233–234, 334, 437 |

  Số 2 chữ số: chữ cái dịch phải ≈+8 px.
- **Đánh số:** theo `Qn`, reset theo chương `[EXACT]` (Ch 1 đúng 10 đáp án khớp Q1–Q10).
- **Hành vi:** mặc định **5 cặp/hàng**, đọc ngang. Ngoại lệ (CF-25): Ch 6 bảy cặp; Ch 10 bốn; Ch 11 6–7 với bước khác; Ch 9 ô ghép `9 a B  b B`.
- **LaTeX:** `\ibkeygrid[per=5,step=39bp]{…}`, ghi đè được `per` và từng ô. Chưa dựng thử.

### CMP-46 · Danh sách đáp án treo nhiều cấp
- **Cấu tạo:** `số – ý – ý con – nội dung`; nhãn không đậm, không màu, không chấm.

| Gốc từ gốc cột | PAGE-06 | PAGE-07 |
|---|---|---|
| Số | 0 | 0 |
| Nội dung không ý, hoặc nhãn `a` | ≈36 px (14 bp) | ≈37 (**14.4 bp**) |
| Nội dung sau `a`, hoặc nhãn `i` | ≈74 (29 bp) | ≈75 (**29.3 bp**) |
| Nội dung sau `i` | ≈111 (43 bp) | ≈118 (**46 bp**) |

- **Đánh số `[EXACT]`:** reset theo chương; **bỏ số khi không có đáp án** (Ch 2 nhảy 2 → 4; Ch 1 có 1–7, đề 1–8, câu 8 là bài bảng tính); nhãn ghép `a, c`; Ch 3 tới ≥56, Ch 2 tới ≥159.
- **Hành vi:** treo tại gốc nội dung; **ngắt được giữa mục qua cột và trang**, kể cả giữa câu (548→549), không lặp nhãn; VR-44, 45. Canh số: trái ở Ch 3, **phải** ở Ch 2 trang 548 (CF-26) → mặc định trái.
- **LaTeX:** **nhãn tường minh** (`\ans{8}{a}{…}`), không bộ đếm tự tăng. §6.7.

### CMP-47 · Ý ngắn song song
- **Cấu tạo:** hai ý một dòng (`1 a 10⁻³ kg    c 10 kg`; `i … ii …`).
- **Đánh số:** đọc theo cột (a, b trái; c, d phải) hoặc theo hàng.
- **Hành vi:** tab thứ hai thay đổi (nhãn ≈ +165…+278 px).
- **LaTeX:** `\anstwo[tab=80bp]{a}{…}{c}{…}`.

### CMP-48 · Toán trong đáp án
- **Cấu tạo:** phân số **chữ** xếp chồng vạch dài (`resistance = potential difference / current`), chữ đứng cỡ thân; mũi tên `→`; chỉ số khối và số proton trước ký hiệu hạt nhân; chấm **•** cho ý liệt kê trong một đáp án (Ch 4), khác CMP-16.
- **Đánh số:** không.
- **Hành vi:** trong luồng CMP-46.
- **LaTeX:** `\dfrac{\text{…}}{\text{…}}`; `mhchem` hoặc `\prescript`.

### CMP-49 · Mục Glossary
- **Cấu tạo:** thuật ngữ đậm **chạy liền** định nghĩa, một khoảng trắng, không `:`; thụt treo **22 px = 8.6 bp**; ragged-right, không gạch nối.
- **Đánh số:** không; theo chữ cái trong từng cấp độ.
- **Hành vi `[EXACT]`:** công thức trong dòng hoặc dòng riêng ở mức 8.6 bp; ngắt được qua cột, trang (577→578), không lặp thuật ngữ; mục con (*Conservation laws*, *Newton's laws of motion*) thụt 8.6 bp, nhãn đậm + `:`. VR-47.
- **LaTeX:** §6.8.

### CMP-50 · Chữ cái đầu vần (Glossary)
- **Cấu tạo:** TYP-GL-LETTER, thụt 0.
- **Đánh số:** không.
- **Hành vi:** **chiếm đúng một dòng lưới 11.12 bp**, không khoảng thêm; ngoại lệ ngay sau hộp ghi chú (VR-48c).
- **LaTeX:** `\ibglletter{A}`.

### CMP-51 · Tiêu đề cấp độ Glossary
- **Cấu tạo:** `Standard level`, `Higher level`; TYP-GL-LEVEL; tại mép khối.
- **Đánh số:** không.
- **Hành vi `[EXACT]`:** `Standard level` trên trang mở dưới "Glossary"; `Higher level` **sang trang mới** (577, recto), baseline 219, **vẫn có header**; vần bắt đầu lại từ A. Trang 576 dừng ở nét 1847 (cố ý hay không chưa rõ).
- **LaTeX:** `\ibgllevel` luôn `\clearpage` (trừ lần đầu), không `\thispagestyle{empty}` (CF-31).

### CMP-52 · Hộp ghi chú phạm vi
- **Cấu tạo:** nền COL-19, không viền, vuông; x L₀ → L₀+620 px (**241.8 bp = một cột**); TYP-REF-BODY; đệm trái 15 px (5.9 bp); baseline đầu cách đỉnh 33 px (12.9 bp); đáy cách baseline cuối 15 px; mẫu 3 dòng cao 105 px (41 bp).
- **Đánh số:** không.
- **Hành vi:** ngay dưới CMP-51, trong **cột 1**; cột 2 bắt đầu cao hơn (baseline 365 ở trang mở); VR-48b.
- **LaTeX:** `tcolorbox` (`blanker, colback=ibToKFill, interior engine=standard`) đầu `multicols*`. Chưa dựng thử.

### CMP-53 · Mục Index
- **Cấu tạo:** thuật ngữ + **khoảng cố định ≈19.5 px (7.6 bp)** + danh sách trang; **không dot leader, không canh phải số trang**, không đậm; TYP-IDX.

| Cấp | Thụt |
|---|---|
| Chính | 0 |
| Con | **22 px = 8.6 bp** |
| Dòng nối (cả hai cấp) | **≈51.5 px = 20 bp** |

- **Đánh số:** trang ngăn `, `; khoảng trang **rút gọn số cuối** (`171–2`, `264–6`, `512–13`, `517–18`).
- **Hành vi `[EXACT]`:** 2 cấp; viết thường trừ tên riêng và ký hiệu; `see`, `see also` nghiêng; mục cha không số trang hợp lệ (`conduction`, `components`); mục con ngắt qua cột/trang, không "(continued)"; `3-D cinema` đứng trước vần A, không chữ cái.
- **LaTeX:** `xindy` (hoặc `makeindex` + xử lý sau, vì không tự rút gọn); `delim_0` = khoảng 7.6 bp; `imakeidx[columns=3]`. §6.8.

### CMP-54 · Chữ cái đầu vần (Index)
- **Cấu tạo:** TYP-IDX-LETTER, **xám, không đậm**, thụt 0.
- **Đánh số:** không.
- **Hành vi:** VR-49. Khác CMP-50 (CF-32):

| | CMP-50 | CMP-54 |
|---|---|---|
| Kiểu | Sans đậm đen ≈10 | Sans thường xám ≈11.8 |
| Khoảng | không | ≈18.5 / 14.5 bp |

- **LaTeX:** hai style riêng.

### CMP-55 · Ghi nguồn chạy liền (Acknowledgements)
- **Cấu tạo:** đoạn dài TYP-BODY, ragged-right, không thụt: **`p.N` đậm**, mã vị trí *nghiêng* (*l, r, t, b, c, tl, tr…*), nguồn. Trang ngăn `;`, ảnh cùng trang ngăn `,`. Sau danh sách có dòng giải mã (`t = top, c = centre, b = bottom, l = left, r = right`).
- **Đánh số:** theo trang tăng dần.
- **Hành vi:** chảy qua trang; URL trong ngoặc, **chữ đen**, không style CMP-14; các đoạn pháp lý liền nhau không khoảng, không thụt; đoạn tách bằng +11.5 bp (VR-50c).
- **LaTeX:** `\ibcreditentry{page}{pos}{source}`; `\pageref` nếu hình do tài liệu dựng; `xurl`.

### CMP-56 · Tiêu đề phụ backmatter
- **Cấu tạo:** `Photo credits`, `Artwork credits`, `Examination questions`; TYP-BM-SUB; thụt 0; không ô.
- **Đánh số:** không.
- **Hành vi:** VR-50a/b/d; đoạn sau không thụt.
- **LaTeX:** `\ibbmsub{…}`.

### CMP-14 · URL (dùng ở FM)
- **Cấu tạo:** sans COL-11, không gạch chân, không khung, không `https://`; giữ hoa/thường. Mẫu: `www.hodderplus.com/ibphysics` (ToC), `www.hoddereducation.com/IBextras` (Intro).
- **Đánh số:** không.
- **Hành vi:** trong dòng, không bị ngắt trong mẫu; nối sau `:` không chấm cuối (Intro); không đọc được link annotation hoạt động trong file mẫu.
- **LaTeX:** `hyperref` (`hidelinks`), `\urlstyle{sf}`, `\textcolor{ibURL}{…}`.

## Bảng tra `CMP` → địa chỉ
| ID | § | ID | § | ID | § |
|---|---|---|---|---|---|
| 01–10 | 3.1 | 22–23 | 3.3 | 37 | 3.11 |
| 11–13 | 3.2 | 24–25 | 3.4 | 38–39 | 3.6 |
| 14 | 3.12 | 26–27 | 3.9 | 40 | 3.8 |
| 15–16 | 3.10 | 28–32 | 3.5 | 41 | 3.6 |
| 17–18 | 3.4 | 33 | 3.4 | 42–56 | 3.12 |
| 19–21 | 3.11 | 34 | 3.7 | 35 | 3.8 |
| 36 | 3.10 | | | | |

---

# §4. VI CHI TIẾT TYPOGRAPHY (`MIC-*`)

| ID | Chi tiết (bản hợp nhất) | Trạng thái |
|---|---|---|
| MIC-01 | Khoảng số dùng **en dash dính**: `1–12`, `13–16`, `1–8`, `9–12`. Tiêu đề L1 lại viết chữ `Chapters 1 to 12`. Phụ đề mục dùng en dash **có khoảng trắng** ` – ` | EXACT |
| MIC-02 | Apostrophe cong U+2019: `Newton’s`, `Authors’`, `students’` | EXACT |
| MIC-03 | Viết hoa kiểu câu cho mọi tiêu đề. `Chapter`, `Chapters`, `Option A`, `Options` viết hoa khi là định danh | EXACT |
| MIC-04 | Chính tả Anh-Anh: Modelling, Travelling, behaviour, Fibre, Acknowledgements (kèm `-ize`, GR-01) | EXACT |
| MIC-05 | Không Oxford comma: "Work, energy and power"; "Answers, glossary and index" | EXACT |
| MIC-06 | Không khoảng trắng trước `:` và `;` | EXACT |
| MIC-07 | Số lining, gồm cả thân bài (`2014`; số 4 có chân đặc trưng); số trang ToC canh phải. Tabular hay proportional chưa rõ | EXACT (lining); HYPOTHESIS (tabular) |
| MIC-08 | Gạch nối **xiên** của serif gốc: `self-assessment`, `pre-university`, `examination-style` | EXACT |
| MIC-09 | Ligature (Th, fi, fl): độ phân giải chưa đủ | HYPOTHESIS |
| MIC-10 | *Italic* cho tên ấn phẩm (*Physics for the IB Diploma*, *IB Physics Guide*, *Physics data booklet*) và nhấn mạnh (*and*, *beyond*, *not*). Nhắc lại *Nature of Science* như khái niệm thì italic. Glossary: định luật con và công thức gốc cũng italic | EXACT |
| MIC-11 | **Đậm** cho thuật ngữ, tính năng được giới thiệu (Intro); nhãn đầu item gồm cả `:` | EXACT |
| MIC-12 | Kiểu Anh: `Dr` không chấm; `A, B, C and D` | EXACT |
| MIC-13 | Câu trọn trong ngoặc đơn: dấu chấm **trong** ngoặc | EXACT |
| MIC-14 | URL nối sau `:` trong dòng, không chấm cuối | EXACT |
| MIC-15 | Nhóm nghìn bằng **khoảng trắng**: `299 792 458`, `9 192 631 770`, `50 000`, `170 000`, `10 000`. Năm viết liền (`1960`). Thập phân dấu chấm (`273.16`) | EXACT |
| MIC-16 | Trong Table 1.1: `2 × 10⁻⁷N`, `×` có khoảng, **không khoảng trước N** (trái SI). Giữ trong dữ liệu | EXACT |
| MIC-17 | Trích dẫn bằng **ngoặc đơn kép kiểu Anh** ‘…’: ‘true value’, ‘fundamental’, ‘Système International’ | EXACT |
| MIC-18 | Thuật ngữ khoá ở lần định nghĩa: đậm + COL-16, dấu câu sau giữ đen; có thể gồm ngoặc hoặc ký hiệu (`Celsius scale (°C)`, `kelvin, K`). Khác MIC-11. Trong dải: COL-11 (CF-11) | EXACT |
| MIC-19 | Tên đơn vị viết thường (`metre`, `kelvin`); ký hiệu đứng (`m`, `kg`, `A`, `K`, `mol`) | EXACT |
| MIC-20 | Đơn vị kép: **khoảng mảnh + luỹ thừa âm** `m s⁻¹`, `kg m s⁻²`, `J kg⁻¹ K⁻¹`; không `m/s` (sách nói rõ). Số–đơn vị khoảng mảnh; `%` dính số. Cả đề thi và đáp án. Lỗi lẻ: `kg ms⁻¹` (p550) | EXACT |
| MIC-21 | `±`, `×` có khoảng; dấu trừ sans trông như en dash (`–39 °C`). Đề thi: `2.00 A ± 0.02 A`, `± 0.5%`; thân có chỗ `±0.5°C`. Theo dữ liệu; `siunitx` mặc định có khoảng | EXACT (quan sát) |
| MIC-22 | Đại lượng/đơn vị bằng gạch chéo: `T/K = θ/°C + 273`; tiêu đề cột `Mass/kg` | EXACT |
| MIC-23 | Tham chiếu: `(Table 1.2)`, `Figure 1.8`, `(see page 127)`, `question 23`, `Worked example 1`. Chữ đen, không đổi màu | EXACT |
| MIC-24 | `etc.`, `…` (một ký tự), `and/or`, `intercept(s)` | EXACT |
| MIC-25 | Phương án trắc nghiệm dạng mảnh câu viết thường chữ đầu; dấu câu theo CMP-39 | EXACT |
| MIC-26 | Đáp án mảnh câu thường **không chấm cuối**; câu giải thích đầy đủ thường có. Nguồn không nhất quán | EXACT (quan sát) |
| MIC-27 | Nhiều giá trị hoặc ý trong một đáp án ngăn bằng `;` | EXACT |
| MIC-28 | Glossary: `See`, `See also` đứng, **đích nghiêng**; thuật ngữ khác trong định nghĩa cũng nghiêng | EXACT |
| MIC-29 | Đầu mục kèm ký hiệu: `Acceleration, a`; `Ampere, A`; phần ngoặc `Alternating current (ac)` | EXACT |
| MIC-30 | Index: nét nối khoảng trang không đồng đều (en dash `282–3`, giống dấu trừ `264−6`). Đề xuất chuẩn hoá en dash | HYPOTHESIS |

**Không quan sát thấy trong mẫu:** dấu kết thúc chứng minh (không có chứng minh hay định lý), chú thích chân trang, tham chiếu chéo dạng liên kết. Ngắt dòng công thức: chuỗi công thức mỗi dòng một cái (CMP-34).

---

# §5. QUY TẮC ẨN, NGOẠI LỆ, MÂU THUẪN

## 5.1 Quy tắc ẩn đã phát hiện

**Màu**
1. Chu kỳ 8 màu: chương 9 trở lại màu chương 1.
2. Hai nhóm màu: theo chương và theo chức năng (§2.1). Ch 1 dùng COL-03 gần COL-12 nhưng vẫn là hai màu riêng.
3. Trong ToC, màu chỉ áp lên tên chương và nhãn.
4. Backmatter chỉ đen và xám; hộp vàng Glossary là ngoại lệ chức năng.
5. Phần thi bỏ trang trí: màu chương chỉ ở header và tiêu đề phần.

**Chữ**
6. Hai giọng: sans cho khung, serif cho giảng giải (GR-06). Trong ToC, **mọi số trang** serif, kể cả cạnh tiêu đề sans.
7. Hộp chuyên đề dùng serif vì là bài đọc mở rộng, khác các hộp hoạt động.
8. H2 **không đậm**, khác tiêu đề ToC (đậm).
9. Chính tả `-ize` đi cùng chính tả Anh (Oxford).
10. Thanh móc NoS cùng độ dày rule header (2.0 bp).

**Hình học và lưới**
11. Một đơn vị ≈14.2–14.4 bp dùng cho: thụt đầu dòng, treo bullet, thụt công thức (14.2); treo phương án thi, bậc thụt đáp án PAGE-07 (14.4).
12. Ô vuông luôn đứng trên baseline; bốn cỡ 13 / 15 / 22 / 32 px.
13. Một mép trái duy nhất cho 4 cấp ToC.
14. Nhãn chương ToC cao cố định ≈2 dòng.
15. Vật thể được ra khỏi cột chữ: nhãn, icon, caption (cột lề); bảng và hình toàn khối; hộp chuyên đề và ToK rộng (phủ cả khối).
16. Phần thi: `Qn` cùng trục trái với tiêu đề phụ.

**Trang**
17. Trang mở ẩn header, folio, footer. Trang đầu phần thi không phải trang mở.
18. Trang cuối chương để trống phần dưới.
19. Header recto theo cấp hiện hành, verso theo cấp trên (trừ FM).

**Bộ đếm**
20. Reset theo chương: mục, Figure, Table, Worked example, câu tự đánh giá, `Qn`, đáp án. Reset theo hộp: câu trong hộp chuyên đề. Không đếm: công thức, đồ thị đề thi. Độc lập: Option A–D. Số đáp án được phép nhảy.

**Nguồn**
21. Không tin lớp OCR; gõ lại từ ảnh.
22. Backmatter tối giản: không đậm trong danh sách đáp án, không nền, không icon.

## 5.2 Sổ mâu thuẫn `CF-*`
`CF-19` **chưa từng được cấp** (MG-02). `CF-24` đã bị `CF-28` thay thế.

| ID | Mâu thuẫn | Nguyên nhân khả dĩ | Quy tắc hiệu lực |
|---|---|---|---|
| CF-01 | ToC ghi Introduction `vi`; thật là `vii` (trang ToC thứ ba mang `vi`, trang sau trang mở Intro mang `viii`; ảnh liên tiếp trùng byte với PDF 4–8) | số nhập tay/chưa cập nhật `HYPOTHESIS` | `\pageref`; muốn giống thì ghi đè dữ liệu `.toc` |
| CF-02 | Khối mở FM lệch parity, đè chữ "I" 6 px | master gán ngược `ESTIMATED` (trang mở chương đúng parity) | `compat-source`; chi tiết CMP-01 |
| CF-03 | `geometry` inner/outer không đủ vì cột lề không lật | cấu trúc lưới | `textwidth=394.5bp` + odd/even margin trực tiếp (§6.1) |
| CF-04 | Intro khác ToC: URL `www.hoddereducation.com/IBextras` ≠ `www.hodderplus.com/ibphysics`; Ch 1 "Physics and physical measurement" ≠ "Measurements and uncertainties"; Intro nói chương bổ sung "…Preparing for the IB Diploma Physics examination" có "Chapter 18", ToC có Appendix "Answering examination questions" và tới Chapter 16 | các lần sửa khác nhau `HYPOTHESIS` | giữ theo dữ liệu từng trang |
| CF-05 | Hộp NoS 227 px (Intro) / 237 px (chương) | co tay / master khác `HYPOTHESIS` | mặc định 237, Intro ghi đè; chữ bên trong không dịch |
| CF-06 | Thanh móc Intro dừng dòng 3/6; Ch 1 chạy tới cuối | Intro chỉ minh hoạ `HYPOTHESIS` | theo Ch 1; Intro tham số 24.2 bp |
| CF-07 | Icon địa cầu: mép phải 366 (Intro, p109) và 353 (mở Ch 1, p3, p15) | đặt tay `HYPOTHESIS` | `\ibMargin[x=…]`, mặc định 353 |
| CF-08 | Trang mở chương khác trang mở FM (rộng khối, baseline, màu) | hai master `ESTIMATED` | hai bộ tham số |
| CF-09 | Trang trống `ix` mang "Contents" [FULL-p9] | gán nhầm master `HYPOTHESIS` | giữ header; compat ghi đè mark |
| CF-10 | Ô H2: tint ở Ch 1, đặc ở Ch 3 | bảng màu riêng từng chương `HYPOTHESIS` | `ibChSquare` theo chương |
| CF-11 | Thuật ngữ trên dải đo #06A2E8–#0AA3E8, trên trắng #0084D5 | swatch/phối in khác `HYPOTHESIS` | trong dải dùng COL-11 |
| CF-12 | Suy luận caption ở P3 sai (nhãn riêng dòng; canh đáy) | chỉ có 1 mẫu đặc biệt | CMP-26 |
| CF-13 | Hàng bảng 12 bp và 14.2 bp | chọn theo bảng, có thể lấp trang `HYPOTHESIS` | `relaxed` mặc định, `compact` cho bảng dài |
| CF-14 | Rule header 6 px (P1) so với ≈5.2 px | khác phương pháp đo | GEO-01 = 2.0 bp |
| CF-15 | Phụ đề mục không theo một quy tắc chữ | lỗi biên tập `ESTIMATED` | `idea` tự do |
| CF-16 | Lỗi biên tập nguồn (danh sách §5.3) | sót soát lỗi `ESTIMATED` | theo dữ liệu, không vào class |
| CF-17 | Trang mở chương xuống 1946, trang thường ≤1926 | ép bảng vào trang mở `HYPOTHESIS` | `\enlargethispage{9bp}` |
| CF-18 | Phần thi không dùng lưới cột lề | vùng chức năng riêng `ESTIMATED` | `ibExamSection` |
| CF-20 | Rule và hàng bảng thi khác bảng thân | bảng chèn như hình thu phóng `HYPOTHESIS` | preset `exam` |
| CF-21 | Đồ thị thi đen trắng, không caption | mô phỏng đề in một màu `HYPOTHESIS` | `ibplot` và `ibplot exam` |
| CF-22 | Giả thuyết openright **bị bác** (ToC: Ch 3 trang 108, Ch 7 282, Ch 8 332; P4 khớp trang 109) | suy từ 1 mẫu, không đối chiếu ToC | `openany`; Ch 1 ở trang 1. Giới hạn: dựa số in ToC (từng sai ở CF-01), chưa thấy trang mở chương verso |
| CF-23 | Answers dùng cả 3 và 2 cột | theo độ dài mục `ESTIMATED` | `ibAnswers[cols=3\|2]`, cùng token |
| CF-24 | (Đã thay) mở backmatter khác mở FM: không khối, gốc ở mép khối, 25.5 so với 24.3 | | **xem CF-28** |
| CF-25 | Khoá trắc nghiệm không đều | tab tay `ESTIMATED` | `per` ghi đè được |
| CF-26 | Canh số đáp án phải (p548) / trái (p551) | hai style tab `HYPOTHESIS` | trái; compat phải |
| CF-27 | "1 Measurement and uncertainties" (đáp án tự đánh giá) ≠ "Measurements…"; "Ionising" ≠ `-ize` | biên tập `ESTIMATED` | theo dữ liệu; tên chương một nguồn, có ghi đè |
| CF-28 | Ack đặt tiêu đề ở cột chữ, các phần khác ở mép khối | tiêu đề theo gốc lưới thân `ESTIMATED` | GR-26; `origin=` |
| CF-29 | Cỡ khớp BM-TITLE 24.05–25.60 | tracking hoặc lệch advance font thay thế `HYPOTHESIS` | 25 bp + `scale` |
| CF-30 | Tracking theo đoạn | lấp cột `ESTIMATED` | `\ibtrack` |
| CF-31 | `Standard level` trên trang mở, `Higher level` trang mới có header | cấp hai là phần con `ESTIMATED` | CMP-51 |
| CF-32 | Chữ cái đầu vần GL khác Index | hệ chữ khác `HYPOTHESIS` | hai style |

## 5.3 Lỗi và bất thường của bản gốc (dữ liệu, không đưa vào `.cls`)
| Vị trí | Hiện tượng |
|---|---|
| ToC | Introduction `vi` (đúng: vii); trang v header kép; trang vi thiếu chữ chạy; Appendix không số trang |
| ToC / Intro | Các lệch ở CF-04 |
| Intro / ToC | Khối mở lệch parity (CF-02); trang `ix` mang "Contents" |
| Mở Ch 1 | `2 × 10⁻⁷N`; phụ đề lệch câu chữ Essential Ideas |
| Thân | `0 °C` (Ch 3) so với `23°C` (Ch 1, p8); "indispensible" (p18); "there a few countries" (p109); "if is not possible" (p118) |
| Thi | Q3 thiếu "is" ("Which of the following an approximate…") |
| Answers | Mất số câu "4" (tự đánh giá Ch 3), "3" (Paper 2 Ch 2), "2" (Paper 2 Ch 3), suy từ nhãn ý lặp `ESTIMATED`; "pulls the    molecules" thừa khoảng; chỉ số hạt nhân lệch hàng; số mũ lệch trong một công thức; `kg ms⁻¹` |
| Glossary, Index, Ack | "Metholodology"; "Coulomb' law"; `p.377`, `p.403` không đậm; `br` không nghiêng `ESTIMATED` |

Danh sách này chỉ gồm lỗi **tình cờ thấy** khi phân tích thiết kế, không phải kết quả soát lỗi.

---

# §6. CÔNG THỨC LATEX VÀ TRẠNG THÁI KIỂM CHỨNG

**Chưa có file `.cls` nào.** Các khối dưới là công thức rời. Mỗi khối ghi rõ đã thử đến đâu.

## 6.1 Lề hai mặt
*Đã chạy `pdflatex` (rule recto 51.5→547.4 bp, verso 64.5→560.4; chữ 152.9 / 165.9 bp, khớp 132→1403 và 166→1436). Lần chạy đó dùng `top=66bp, bottom=55bp`; giá trị dọc dưới đây **chưa chạy lại**. Bản thử cũ cho baseline đầu ở 75.96 bp.*
```latex
\usepackage[paperwidth=612bp,paperheight=792.6bp,textwidth=394.5bp,
            left=152.9bp,top=67.3bp,textheight=682bp]{geometry} % R-04
\setlength\oddsidemargin {\dimexpr152.9bp-1in\relax}
\setlength\evensidemargin{\dimexpr165.9bp-1in\relax}
\setlength\topskip{10.7bp}
\usepackage{fancyhdr}\fancyhfoffset[L]{101.4bp}
\raggedbottom
\newlength\ibTabW    \setlength\ibTabW{90.1bp}
\newlength\ibTabGap  \setlength\ibTabGap{11.3bp}
\newlength\ibTextOff \setlength\ibTextOff{101.4bp}
\newlength\ibPageAxis\setlength\ibPageAxis{459.5bp}
```

## 6.2 Chu kỳ màu
*Đã chạy `pdflatex` với n = 1…17: cho C1…C8, C1…C8, C1.*
```latex
\newcommand\ibCycle[1]{ibC\the\numexpr#1-8*((2*#1-9)/16)\relax}
```
`\numexpr` **làm tròn** khi chia, nên `(2n−9)/16` đóng vai phép chia lấy phần nguyên của `(n−1)/8`.

## 6.3 Đoạn, danh sách, tiêu đề cộng dồn
*Đã chạy `pdflatex` với chữ giả, font mặc định, chỉ kiểm baseline: 12 → 30.8 px; 12+3 → 38.5; 12+6 → 46.1; +10 trước tiêu đề → 71.8; +7 → 48.7. Tham số tiêu đề, màu, ô vuông và việc tự chặn thụt sau danh sách chưa thử.*
```latex
\usepackage{enumitem}
\parskip=0pt \parindent=14.2bp % gán lại sau \raggedright
\renewcommand\normalsize{\fontsize{10.7bp}{12bp}\selectfont}
\newcommand\ibVS[1]{\par\nobreak\vskip#1\relax}
\newlist{ibitem}{itemize}{1}
\setlist[ibitem]{label={\textcolor{ibGray}{\rule{5.85bp}{5.85bp}}},
  align=left,leftmargin=14.2bp,labelwidth=5.85bp,labelsep=8.35bp,
  topsep=0pt,partopsep=0pt,parsep=0pt,itemsep=3bp}
\newenvironment{ibbullets}{\par\vskip3bp\begin{ibitem}}
  {\end{ibitem}\par\vskip6bp}
\makeatletter
\newcommand\ibHead[2]{% #1 khoảng trước (10bp|7bp|9bp), #2 cỡ chữ
  \ibVS{#1}\noindent{\fontsize{#2}{12bp}\selectfont <title>\par}%
  \nobreak\vskip3bp\@afterindentfalse\@afterheading}
\makeatother
```
- `<title>` là chỗ thêm tham số tiêu đề, màu, font, ô GEO-05.
- Bản chính phải **cho phép ngắt trang trước** tiêu đề (`\ibVS` đang cấm).
- Màu ô trong `label` phải đổi sang màu chương trong thân.

## 6.4 Essential Ideas
*Đã dựng TikZ, so pixel: đường bao IoU 0.984 (không tính chữ), rule đáy 1.000.* Neo `current page.north west`, đơn vị = px gốc.
```latex
\begin{tikzpicture}[remember picture,overlay,shift={(current page.north west)},
  x=0.390057bp,y=-0.390057bp]
\fill[ibC8] (390,336.4) -- (390,308)
  .. controls (390,293.64) and (401.64,282) .. (416,282) -- (764,282)
  .. controls (778.36,282) and (790,293.64) .. (790,308) -- (790,313)
  -- (1403,313) -- (1403,336.4) -- cycle;
\fill[ibC8] (390,577) rectangle (1403,582.2);
\end{tikzpicture}
```

## 6.5 Toạ độ hộp đã kiểm bằng TikZ (vùng màu, không chữ)
```latex
% trang 6 (verso)
\fill[ibC1] (165.5,137.3) rectangle (1436,142.5);            % rule header
\fill[ibWE,even odd rule] (421.7,180.5) rectangle (1438.5,445.6)
                          (424.3,183.1) rectangle (1435.9,443); % khung WE
\fill[ibWE] (421.7,180.5) rectangle (644,220.6);             % nhãn WE
\fill[ibWEFill] (439,282) rectangle (1420,434.5);            % panel lời giải
\fill[ibQFill] (424,478.5) rectangle (1436,1038.5);          % hộp câu hỏi
\fill[ibQRule] (424,478.3) rectangle (1436,479.6)
               (424,1037.7) rectangle (1436,1039);
% trang 11 (recto): ba dải công thức
\fill[ibBand] (391,1422.5) rectangle (1403,1463) (391,1576.5) rectangle (1403,1650)
              (391,1732.5) rectangle (1403,1806.5);
% trang 113 (recto): hộp chuyên đề
\fill[ibPanelFill] (132.5,180) rectangle (1403,1061);
\fill[ibPanel] (146.6,195) rectangle (365,255.5);
```
| Khối | IoU |
|---|---|
| WE khung và nhãn / panel (bỏ vùng chữ nhãn) | 0.990 / 0.994 |
| Hộp câu hỏi, nền | 0.996 |
| Rule header | 1.000 |
| 3 dải công thức | 0.999 |
| Hộp chuyên đề nền / nhãn (**chỉ phần cột lề**) | 0.999 / 1.000 |

Phép so chỉ xác nhận toạ độ, màu trên trang mẫu; **chưa** chứng minh môi trường co giãn đúng.

## 6.6 Câu hỏi thi
*LuaLaTeX + Source Sans Pro, nội dung Q1, Q2, Q6.*
```latex
\newlist{ibexam}{enumerate}{1}
\setlist[ibexam]{label=\textbf{Q\arabic*},align=left,leftmargin=22.6bp,
  labelwidth=22.6bp,labelsep=0pt,itemsep=6bp,topsep=0pt,partopsep=0pt,parsep=0pt}
\newlist{ibopts}{enumerate}{1}
\setlist[ibopts]{label=\textbf{\Alph*},align=left,leftmargin=14.4bp,
  labelwidth=14.4bp,labelsep=0pt,itemsep=0pt,topsep=0pt,partopsep=0pt,parsep=0pt}
% thân: \fontsize{10.6bp}{12.09bp}\selectfont\raggedright, \parindent=0pt
\vspace*{\dimexpr 68.26bp-67.3bp-\topskip\relax} % với top=67.3bp
\noindent\color{ibC1}\rlap{\hskip1.2bp\rule{12.5bp}{12.5bp}}\hskip22.8bp
{\fontsize{20.5bp}{22bp}\selectfont\itshape Examination questions -- a selection}\par\color{black}
\nointerlineskip\vskip\dimexpr21.92bp-\ht\strutbox\relax
\noindent\strut{\fontsize{10.8bp}{12.09bp}\selectfont\bfseries
Paper 1 IB questions and IB style questions}\par
\vskip\dimexpr17.94bp-12.09bp\relax
```
Hằng `68.26bp`, `21.92bp` phụ thuộc `\topskip` và font (bản thử dùng topskip mặc định); trong class nên đặt baseline tuyệt đối. Bản thử đặt lề khối trực tiếp, chưa dùng `adjustwidth`.

| Điểm kiểm (px) | Gốc | Dựng 10.6 bp |
|---|---|---|
| Baseline tiêu đề / Paper / Q1 | 215 / 282 / 328 | 215.0 / 281.9 / 327.9 |
| Q1 dòng 2, A–D | 359 / 390 / 421 / 452 / 483 | 358.9 / 389.9 / 420.9 / 451.9 / 482.9 |
| Q2 và phương án cuối | 530 / 655 | 529.3 / 653.3 (trôi 1.7) |
| Ngắt dòng Q1 / Q6 | | **khớp** (1403/1402; 1391/1392) |
| Mép phải Q1 dòng 2 / phương án D | 980 / 549 | 968 / 555 |
| Tiêu đề phần, rộng | 765 | 765 (cùng cỡ tiêu đề ở 10.5 và 10.6) |
| Mép trái nhãn / chữ phương án | 134 / ≈230 | 132 / không đo riêng |

Ở 10.5 bp Q6 ngắt sai. Q6 đứng ngay sau Q2 trong bản thử, chỉ so khoảng cách và ngắt dòng. Header, đồ thị, bảng, `adjustwidth` chưa thử.

## 6.7 Đáp án
*LuaLaTeX + EB Garamond, 5 đáp án (24 dòng), trang 561.*
```latex
\columnsep=13.7bp  % khối 495.8bp, 2 cột
\newlength\ibA \ibA=14.4bp  \newlength\ibB \ibB=29.3bp
\newcommand\ans[3]{\par\vskip1bp\noindent\hangindent=\ibB\hangafter=1
  \makebox[\ibA][l]{#1}\makebox[\dimexpr\ibB-\ibA][l]{#2}#3\par}
\newcommand\ansr[2]{\par\vskip1bp\noindent\hangindent=45.9bp\hangafter=1
  \hspace*{\ibB}\makebox[16.6bp][l]{#1}#2\par}
% \fontsize{9.75bp}{11.1bp}\selectfont\raggedright
% \hyphenpenalty=10000 \exhyphenpenalty=10000, Numbers=Lining, \parskip=0pt
```
| Cỡ | Dòng ngắt đúng |
|---|---|
| 9.6 | 13/24 |
| **9.7–9.8** | **19/24** |
| 9.85–9.9 | 16/24 |
| 10.0 | 17/24 |
| 10.2 | 10/24 |

Nhịp 28.5 / 31.0 px (gốc 28–29 / 31). Mép phải các dòng cùng chỗ ngắt đã so (đoạn a, b) lệch ≤11 px. 5 dòng lệch bắt nguồn từ 2 điểm ngắt (đoạn d và ii: TeX kéo thêm "the", "acting"); không cỡ nào 9.5–10.6 bp tái tạo hai đoạn đó (bộ dàn đoạn hoặc tracking `HYPOTHESIS`).

## 6.8 Glossary và Index
*LuaLaTeX; EB Garamond (đậm = SemiBold) và Source Sans Pro.*
```latex
% Glossary: cột 241bp, \fontsize{9.75bp}{11.12bp}\raggedright, không gạch nối
\newcommand\gl[2]{\par\hangindent=8.6bp\hangafter=1\noindent\textbf{#1} #2\par}
% Index: cột 155.9bp, \fontsize{8.2bp}{11.12bp}\raggedright
\newcommand\ix[2]{\par\hangindent=20bp\noindent#1\hskip7.6bp\relax#2\par}
\newcommand\sub[2]{\par\hangindent=20bp\noindent\hspace*{8.6bp}#1\hskip7.6bp\relax#2\par}
```
(Trong class đổi tên `\sub` thành `\ibIdxSub` để không đè lệnh toán `\sub…`.)

| Phép thử | Kết quả |
|---|---|
| Glossary, nhịp | 28.5 px (gốc 28–29) |
| Glossary, ngắt tự động | **tối đa 9/19** (5 cỡ 9.7–10 × 7 bề rộng 232–241); 9.75/241 chỉ 5/19 |
| Glossary, ép ngắt gốc, mép phải | trung vị 7 px, tối đa 20; 8/19 trong 6 px |
| Index 12 dòng, nhịp; mép trái | 28.5 px; ≤1 px |
| Index, mép phải | trung vị 3.2 px, tối đa 19 (*absorption spectra*, *centripetal*, ngắn hơn gốc, chưa rõ nguyên nhân) |

Dòng nối 20 bp chưa được kiểm (mẫu thử không có dòng nối).

## 6.9 Khối nạp gói (chưa biên dịch)
```latex
\usepackage[most]{tcolorbox}
\usepackage{amsmath}
\usepackage{unicode-math,siunitx,tabularray}
\setmathfont{Garamond-Math.otf}            % HYPOTHESIS
\sisetup{per-mode=power, inter-unit-product=\,, quantity-product=\,}
\raggedbottom
\newcounter{ibexample}[chapter]  \newcounter{ibq}[chapter]
% ví dụ, câu hỏi hiển thị số trần; figure/table dạng C.n
```

## 6.10 Đoạn mã ngắn (chưa biên dịch)
```latex
% CMP-05 nhãn chương ToC
\llap{\smash{\textcolor{<c>}{\rule[-16.6bp]{90.1bp}{26.2bp}}}\kern11.5bp}
% CMP-12 rule header
\renewcommand\headrule{{\color{<c>}\hrule width\headwidth height2.0bp}}
```

---

# §7. KIẾN TRÚC TRIỂN KHAI

## 7.0 Trạng thái triển khai
| GĐ | Trạng thái | Bằng chứng |
|---|---|---|
| 1 | **Xong** (2026-11-28): `tex/ib-physics.cls`, `ibp-core`, `ibp-colors`, `ibp-fonts`, `ibp-geometry` (gồm `draftgrid`); `tests/run_phase1.py`, `compare.py`, `check_grids.py` | LuaLaTeX và XeLaTeX biên dịch 5 file thử, 0 cảnh báo thuộc loại được lọc (lỗi, Overfull, thiếu ký tự, cảnh báo font). Mép cột viii, 2, 3 lệch ≤ 0.3 px (mực chữ, mép phải, mép khối); lưới PAGE-05…07 trong ±2 px ở cả hai mặt; baseline đầu 200.0 px |
| 2 | **Xong** (2026-11-28): `ibp-pagestyle` (CMP-11…13); `tests/compare_headers.py` | 10 trang đối chiếu + biến thể compat, cả LuaLaTeX và XeLaTeX: vị trí chữ chạy, baseline, khe số–tên, mép rule, folio đều trong ngưỡng. Rule IoU ≥ 0.975 (R-46): đạt, thấp nhất 0.980; **trang v là ngoại lệ nguồn (0.915)**, vẫn in KHONG DAT |
| 3 | **Xong** (2026-11-28): `ibp-spacing`, `ibp-lists` (CMP-15, 16), `ibp-headings` (CMP-17, 18, 24, 33); `tests/structure.py`, `gen_rhythm.py`, `compare_rhythm.py`, `check_behaviour.py` | LuaLaTeX và XeLaTeX. 8 trang cấu trúc (4 trang khớp, 4 trang kiểm độc lập): baseline lệch ≤ 2 px, thụt lề dòng văn ≤ 3 px. Các phép kiểm hành vi (thụt đầu dòng, tiêu đề ngắt dòng, mục lục, ngắt trang) đạt |
| 4 | **Xong** (2026-11-28): `ibp-margin` (CMP-19, 20, 21, 25, 37), `ibp-captions` (CMP-26); `tests/margin_measure.py`, `gen_margin.py`, `compare_margin.py`, `check_margin_behaviour.py` | LuaLaTeX và XeLaTeX: 85 phép đo trên trang gốc, đạt; **ngoại lệ nguồn: bánh răng trang 115 đặt cao hơn 8 px**. Hành vi cả hai mặt giấy đạt |
| 5 | **Xong** (2026-11-28): `ibp-boxes` (CMP-28…32); `tests/box_measure.py`, `gen_boxes.py`, `compare_boxes.py`, `check_box_behaviour.py`, `run_checks.py` | LuaLaTeX và XeLaTeX: 377 phép đo trên 12 trang thử hộp, đối chiếu trang gốc (gồm 3 phép đo mép ToK rộng và 1 phép đo chuỗi VR-34a), 0 trượt, **8 ngoại lệ nguồn** (liệt kê dưới). Kiểm hành vi 20/20 |
| 6 | **Xong** (2026-11-29): `ibp-math` (CMP-34, TYP-MATH, TYP-MATH-BOX, MIC-15/19–22); `tests/math_measure.py`, `gen_math.py`, `compare_math.py`, `side_math.py`, `check_math_behaviour.py` | LuaLaTeX và XeLaTeX: 83 phép đo hình học trên 7 trang thử (trang gốc 11, 14, 16, 115, 116), 0 trượt, **1 ngoại lệ nguồn**, 2 mẫu số không đo được; kiểm hành vi 14/14; so bằng mắt |
| 7 | **Xong** (2026-11-29): `ibp-tables` (CMP-27), `ibp-figures` (CMP-35, 36), `ibp-plots` (đồ thị thân bài, CMP-40); `tests/table_measure.py`, `gen_floats.py`, `compare_floats.py`, `check_floats_behaviour.py` | LuaLaTeX và XeLaTeX: 628 phép đo trên 15 trang thử, 0 trượt, **3 ngoại lệ nguồn**; rule bảng lệch tương đối tối đa 0.42 px; kiểm hành vi 38/38; hồi quy 84 tệp, 13 script đều đạt |
| 8 | **Xong** (2026-11-29): `ibp-openers` (CMP-01, 02, 22, 23); `tests/opener_measure.py`, `gen_openers.py`, `compare_openers.py`, `check_openers_behaviour.py` | LuaLaTeX và XeLaTeX: 92 phép đo trên trang iv, vii, 1: 0 trượt, 0 ngoại lệ; IoU khối mở 0.987–0.992, tab và thanh Essential Ideas 0.997, rule đáy 0.999 (ngưỡng 0.98); 35 phép kiểm hành vi đạt; hồi quy 90 tệp, 16 script đều đạt |
| 9 | **Xong** (2026-11-29): `ibp-toc` (CMP-03…10, 14); `tests/toc_measure.py`, `gen_toc.py`, `compare_toc.py`, `check_toc_behaviour.py` | LuaLaTeX và XeLaTeX: 617 phép đo trên trang iv, v, vi (90 dòng, 17 nhãn): 0 trượt, 0 ngoại lệ, baseline lệch tối đa 2 px; 32 phép kiểm hành vi đạt trên cuốn thử 3 lượt; hồi quy 94 tệp, 18 script đều đạt |
| 10 | **Xong** (2026-11-29): `ibp-exam` (CMP-38, 39, 41; dùng CMP-27 preset `exam`, CMP-40); `tests/exam_measure.py`, `gen_exam.py`, `compare_exam.py`, `check_exam_behaviour.py` | LuaLaTeX và XeLaTeX: 270 phép đo trên trọn trang 19, 20: 0 trượt, baseline lệch tối đa 1 px, **1 ngoại lệ nguồn đặt tay trong trang thử**; 24 phép kiểm hành vi đạt (gồm quét 96 vị trí ngắt trang); hồi quy 97 tệp, 20 script đều đạt |
| 11 | **Xong** (2026-11-29): `ibp-refmatter` (CMP-42, 49…56), `ibp-answers` (CMP-43…48); `tests/col_measure.py`, `gen_back.py`, `compare_back.py`, `check_back_behaviour.py` | LuaLaTeX và XeLaTeX: 1555 phép đo trên 7 trang (548, 561, 565, 577, 581, 583, 584), 0 trượt, **15 ngoại lệ nguồn** (đã xem ảnh cắt); 27 phép kiểm hành vi đạt (gồm 5 phép quét đáy cột); hồi quy 110 tệp, 22 script đều đạt |
| 12 | **Xong** (2026-11-29): `ibp-compat`, class v1.0 (21 module), `examples/ib-sample.tex`, `design/IB_Physics_Deviation_Report.md`; `tests/reportlog.py`, `report.py`, `gen_compat.py`, `check_compat.py`, `check_names.py`, `gen_integration.py`, `check_integration.py` | Hồi quy từ trạng thái sạch, LuaLaTeX và XeLaTeX: 115 tệp 0 cảnh báo thuộc loại được lọc, 25/25 script đạt; 3975 phép so trên 41 trang gốc, 0 trượt, 29 ngoại lệ nguồn, độ phủ 41/64. **Đợt phủ tiếp (2026-11-29):** 141 tệp, 26/26 script trên cả hai engine; 8687 phép so, **64/64 trang mẫu có phép so trực tiếp** (không phải mọi thành phần trên trang), 0 trượt, 94 ngoại lệ, 41 phép cố ý không so |

Ghi chú ví dụ tích phân (`examples/example-01-20261129-tich-phan/`, 2026-11-29):
- **Class sửa:** (1) `\ibsection` ghi mục lục và header trước khoảng cách phía trên: khi ngắt trang tại đó, mục lục sai một trang (quét 24 vị trí: bản cũ sai 4); nay ghi trong dòng tiêu đề. (2) Công thức cao hơn phân số (tích phân có cận, tổng) đè dòng trên: chừa thêm khi cao > 1.38 em hoặc sâu > 0.86 em `[HYPOTHESIS]` (sách mẫu không có tích phân; ngưỡng đặt trên mọi phân số đã hiệu chỉnh). (3) Hộp kết thúc bằng công thức có mẫu số: mẫu số chạm đáy.
- **Hồi quy:** các dòng đo từng trang của LuaLaTeX giống hệt trước khi sửa. Kiểm mới `check_tall_behaviour.py` (đã chạy trên bản class cũ để chứng minh bắt được lỗi).
- **Lỗi đã biết, chỉ XeLaTeX:** trong hộp (toán sans), XeTeX với LeteSansMath ở cỡ nhỏ vẽ tích phân cỡ nhỏ trong công thức đứng riêng; tái hiện được không cần class. Dùng LuaLaTeX nếu có tích phân hay toán tử lớn trong hộp.

Ghi chú đợt phủ 23 trang (sau Giai đoạn 12):
- **Trang thử mới:** `rh-p4`, `rh-p8`, `rh-p10`, `rh-p112` (nhịp thân, nhóm kiểm độc lập, đạt ngay, lệch ≤ 2 px); `bx-we4`, `bx-we10`, `bx-q112`; `bm-551`, `562`, `563` (cấu trúc nhập tay), `bm-582`, `585`, `bm-g566…576`, `g578…580` (loại dòng đọc từ độ thụt ảnh gốc).
- **Class sửa** (lỗi chỉ lộ khi so các trang này): (1) `\ansbullet` đặt chấm lệch trái khoảng 20 px, không thụt treo; nay chấm ở cột ý, treo 23 px; thêm `\ansdot` (chấm cùng dòng số câu). (2) Khoảng trước tiêu đề chương đáp án hai cột 72 → 83 px (tham số tuỳ chọn vẫn dùng được). (3) "Paper" ở đầu cột thấp thêm 8 px. (4) Công thức trong phần đề hộp ví dụ thiếu khoảng (chữ sau bị dồn lên khoảng 20 px): thêm 5 / 15 px `[HYPOTHESIS]`, một mẫu. (5) Hộp kết thúc bằng dòng có phân số trong dòng không chừa chỗ cho mẫu số (đáy hụt 15 px).
- **Hiệu chỉnh:** (1)–(4) lấy số trên chính các trang so; phép so tại đó không độc lập. Kiểm hành vi mới: `check_boxeq_behaviour.py` (6 phép).
- **Bộ đo sửa:** `col_measure` bỏ sót chữ cái đầu mục hẹp I, J, T, Y.
- **Khuyến nghị dùng:** phân số trong dòng ở hộp dùng `\ibfrac` (dùng `\dfrac` thì dòng bị đẩy thấp khoảng 5 px ở mẫu trang 10).
- **Còn không so:** header của các trang mới (trừ những trang đã có trong `compare_headers`); hình, chú thích hình, chú thích lề, chữ chạy cạnh hình trên trang 4, 8, 10, 112; H2 hai dòng cạnh hình trang 10; bên trong khối phân số xếp chồng ở đáp án (CMP-48 vẫn chưa kiểm). Chi tiết: báo cáo sai lệch.

Ghi chú Giai đoạn 12:
- **Compat:** `compat-source` bật cả ba khoá; đổi từng mục bằng `\ibcompat{toc-double-head=, blank-page-head=, answer-right=}`. R-08: trang tiếp theo đầu tiên của mục lục in hai bộ header. R-11: `\ibblankpage` mang header "Contents", không đổi mark. R-14: canh phải số đáp án (đổi tại chỗ bằng `\ibansnumalign{left|right}`; số rộng hơn ô 25 px lùi về canh trái). R-09 là tuỳ chọn `opener-parity` sẵn có. R-10, R-12, R-13, R-15 là dữ liệu (`\ibtocentrypage`, tham số của `ibNoS` + `\ibNoSStem`, `\ibglobe[x]`, nội dung). Tắt compat: trang ra giống từng pixel; bật: chỉ 3 trang thử dự kiến thay đổi.
- **Giao diện mới:** `\ibblankpage`, `\ibtocentrypage{title}{page}`, `\ibNoSStem{bp}`, `\ibbackmattertitle[toc=…]`. Mục lục của phần mở bằng tiêu đề mở: đặt `\ibtocentry` **sau** `\ibfmtitle`, hoặc dùng khoá `toc=`, nếu không số trang sai.
- **Lỗi tích hợp** (22 script cũ đều đạt mà không bắt được; chỉ lộ khi dựng cả cuốn, nay có `check_integration.py`): (1) tiêu đề `ibPanel` và chú thích lề bị tách sang hai trang; (2) chú thích lề đè lên nhãn tím của panel; (3) mục lục ghi sai trang Index khi `\ibtocentry` đứng trước tiêu đề mở sau phần một cột.
- **Tên macro:** `check_names.py` quét 471 tên trong 21 module, không có định nghĩa chồng ngoài danh sách dùng chung khai báo trong script. Trong lúc làm đã gặp một va chạm thật (`\ib@numbox` với `ibp-math`), đã đổi tên. Phép quét không kiểm va chạm với gói bên ngoài hay macro của người dùng.
- **Báo cáo sai lệch:** sinh bằng `python tests/report.py <engine> design/IB_Physics_Deviation_Report.md` sau `run_checks.py` (phần mở đầu: `tests/report_intro.md`). 3975 phép so; sai lệch vị trí trung vị 1 px, P95 2 px, lớn nhất 8 px (đáy thanh NoS trang 2, ngưỡng 8 vì nguồn không đều). Hai engine chỉ khác 11 bản ghi, tối đa 1 px, không đổi kết quả.
- **Độ phủ lúc đóng Giai đoạn 12, nay đã thay bằng đợt phủ 23 trang ghi phía trên (đối chiếu MD5 ảnh của 11 tệp mẫu với sách đầy đủ):** 64 trang mẫu, 41 trang có phép so trực tiếp. **Chưa so 23 trang:** 4, 8, 10, 112, 551, 562, 563, 566–576, 578–580, 582, 585 (số trang in; phần lớn là đáp án và Glossary dùng lại component đã so ở trang khác, nhưng bản thân các trang này chưa được kiểm). Tiêu chí "mọi trang" ở §7.4 **chưa đạt theo nghĩa đen**.
- **Giới hạn còn lại:** phép so dùng chữ giả (không so ngắt dòng, bề rộng dòng); một số hằng số hiệu chỉnh trên chính trang được so; `align`, `\[ \]` chưa hiệu chỉnh; `\textsuperscript` bị định nghĩa lại toàn cục; `\section` chưa nối (dùng `\ibsection`); macro một chữ của người dùng (ví dụ `\W`) có thể va chạm; bảng không tự ngắt trang; hình M3 và chú thích lề không giữ chỗ; icon lề trong tcolorbox/pgf do người dùng tự tạo có thể đặt sai trên XeTeX; trang mở trên mặt chẵn, số chương hai chữ số, tên dài là `[HYPOTHESIS]`; mục lục tự ngắt trang giữ nhịp trang đầu và có thể tách mục của một chương; `\iburl` chưa hỗ trợ `%`, `#`; câu thi dài hơn một trang cần `\ibexambreak`; chưa có Paper 2, 3; Index và Glossary không tự sinh, không tự sắp xếp; một phần CMP-48 chưa so; trang 561 lệch cộng dồn tới 13 px.

Ghi chú Giai đoạn 11:
- **Giao diện:** `\ibbackmattertitle[origin=block|text, level=, scale=]`; `ibBackColumns[top=, first=]{2|3}`; đáp án `\ibanschapter`, `\ibpaper`, `\ibkeygrid[per=,start=]`, `\ans`, `\ansi`, `\anstwo`, `\ansline`, `\ansbullet`; glossary `\gl`, `\ibglsub`, `\ibglletter`, `\ibglnote`, `\ibgllevel`; index `\ibindexstyle`, `\ibix`, `\ibixsub`, `\ibixsee`, `\ibixletter`; ghi nguồn `\ibbmsub`, `ibackpar`, `ibcredits`, `\ibcreditentry`, `\ibcreditalso`, `\ibcreditsep`. Header: gọi `\ibBackMatterHeads` trước. `\ibgllevel` phải là dòng đầu của một `ibBackColumns` mới (không ngắt trang trong `multicols`).
- **Lưới:** gốc cột 0 / 435 / 870 px (khe 34) và 0 / 652 px (khe 33).
- **Nhịp (px):** dòng 28.5; mục mới trong đáp án 31; ghi nguồn 31.2; đoạn +29. Đáp án: tiêu đề chương 2 dòng 47; → mục 44; → Paper 58; Paper → dòng 44; dòng → Paper 60; dòng → chương 72 (nguồn 67…84, chỉnh bằng tuỳ chọn). Index: trước chữ cái 49, sau 36 (nguồn 40…49 và 35…45). Đầu cột: chữ 199.5, index 196; tiêu đề chương thấp hơn 14 px.
- **Hiệu chỉnh:** hộp ghi chú: gốc chữ cách mép 16 px, baseline đầu cách đỉnh 30 px (đặc tả 15 / 33). Cỡ tiêu đề mở: 25 bp; hai tiêu đề Answers cần `scale=1.028` (CF-29). Trang Index mở: `first=75` hiệu chỉnh trên chính trang 583; trang 584 kiểm đầu cột **độc lập**.
- **Tiêu chí:** "nhịp ±2 px" áp cho khoảng giữa hai dòng liền nhau và dòng đầu mỗi cột (trang tiếp theo ±4). **Vị trí tuyệt đối cộng dồn** lệch tối đa 3…5 px trên trang thường, 8 px (trang 577) và 13 px (trang 561, do hai chỗ bất thường của nguồn).
- **Giới hạn của phép so:** chữ là chữ giả, không so ngắt dòng hay bề rộng dòng (riêng bề rộng tiêu đề mở có so, ±10 px). Glossary (565, 577) và Index (583, 584): loại từng dòng (mục mới, dòng nối, mục con, chữ cái) được **đọc từ độ thụt trên ảnh gốc**, nên mép trái của các trang đó không phải phép kiểm độc lập; phép kiểm độc lập là nhịp dọc. Trang đáp án 548, 561 có cấu trúc nhập tay. Trang 548 chỉ dựng cột 1.
- **Ngoại lệ nguồn (15):** 11 do đệm bên chữ đầu dòng khác font (`1`, `T`, ký hiệu nghiêng); trang 561 mục `3c` in cỡ lớn hơn (2 khoảng); trang 577 một dòng phân số xếp chồng cao hơn và một dòng thụt tay.
- **Lỗi gặp khi làm (đã sửa, có phép kiểm):** (1) khoảng trước tiêu đề chương và "Paper" dư 18 px; (2) tiêu đề chương, "Paper", tiêu đề phụ **bị bỏ lại ở đáy cột** (whatsit màu tạo điểm ngắt; chỉ phép quét 22 vị trí bắt được); (3) `\ibbmsub` làm **rò** thiết lập ra ngoài (chương sau mất thụt đầu dòng); (4) đoạn ghi nguồn mở đầu bằng khoảng trắng.
- **Chưa làm:** sinh Index tự động (`makeindex`/`xindy`, rút gọn khoảng trang); Glossary tự sắp xếp; dòng nối của Index trong đáp án; toán đáp án CMP-48 ngoài chấm tròn (phân số chữ, ký hiệu hạt nhân: dùng toán thường, chưa so); header Acknowledgements trang 582.

Ghi chú Giai đoạn 10:
- **Giao diện:** `ibExamSection[tiêu đề]` (trang mới, header recto "Examination questions", lưới toàn khối, không vào ToC), `\ibexampaper`, `ibexam` + `ibopts`, `\ibexamfigure[trước][sau]`, `\ibexamtable`, `\ibcredit`, `\ibexamadjust{px}`, `\ibexambreak`. Số `Qn` nối tiếp qua nhiều danh sách, đặt lại theo chương (R-41 giữ nguyên).
- **Nhịp (px):** dòng 31.1; tiêu đề baseline 215; → Paper 67; → Q1 46; câu → câu 46.8; ý cuối → ghi nguồn 33; bảng → ghi nguồn 30; ghi nguồn → câu kế 51. Đồ thị: baseline trước → đỉnh hộp 41, đáy hộp → baseline sau **66** (VR-41b ghi 61; 1 mẫu).
- **Preset bảng `exam` (sửa giá trị Giai đoạn 7):** hàng tiêu đề 46.8; **hàng dữ liệu đầu 56.6**, các hàng sau 52; baseline 32.3 / 40.6 / 36; chữ TYP-EXAM-TAB (thêm token `EXAM-TABH` cho tiêu đề cột). Cột mới: `E{px}` (rộng cố định, không lề), `A{px}` (chữ cái phương án), `\ibhshift{px}`. Bảng rộng 775 px, mép trái = trục chữ đề + 2.
- **Đồ thị thi:** đầu chặn thanh sai số 3 px, nét 1.2 px (đồ thị thân bài giữ 7 và 2.2); nhãn trục hoành hạ 7 px.
- **Ngoại lệ nguồn:** trang 20, Q7 → Q8 chỉ 44 px (VR-40e đã ghi); trang thử rút bằng `\ibexamadjust{-2.8}` và script in rõ.
- **Không ngắt trang trong một câu:** kiểm bằng quét một câu qua 24 vị trí quanh đáy trang, bốn kiểu (một đoạn, nhiều đoạn, có hình, có bảng). Câu dài hơn một trang phải đặt `\ibexambreak`, nếu không sẽ **tràn đáy**.
- **Lỗi gặp khi làm (đã sửa, có phép kiểm):** (1) câu nhiều đoạn bị tách qua hai trang (7/24 vị trí) và câu có bảng bị tách (1/24): ranh giới đoạn và whatsit màu tạo điểm ngắt; bài kiểm 24 câu liền nhau **đã đạt** trong khi lỗi còn đó, chỉ phép quét bắt được; (2) khoảng sau dòng ghi nguồn bị `\addvspace` của `\item` nuốt; (3) đồ thị lệch phải; (4) đầu chặn đặt trong style pgfplots không có tác dụng vì lệnh vẽ bị hoãn.
- **Lệch do font:** vạch dưới của `$\pm$` (font toán) nằm thấp hơn baseline ≈2 px; dùng `\textpm` để giống bản gốc.
- **Giới hạn của phép so:** đề và phương án là **chữ giả** (câu hỏi gốc thuộc bản quyền IB): không so ngắt dòng hay bề rộng dòng. Đồ thị chỉ so khung lưới (±4 px).
- **Chưa làm:** Paper 2, 3 (không có mẫu: điểm số, ý nhiều cấp, dòng trả lời); phương án dạng lưới hay hình; `onecolumn` khác ngoài PAGE-05.

Ghi chú Giai đoạn 9:
- **Giao diện:** `\tableofcontents`; `\ibtocentry` (L1 có số trang), `\ibtocgroup[khoảng px]`, `\ibtocnote`, `\ibtocoption{A}` (chương kế tiếp), `\ibtocappendix[tên]`, `\ibtocplain`, `\ibtocbreak`; `\iburl` (CMP-14). Dòng chương và mục do `\ibchapter`, `\ibsection` tự ghi. Cần **3 lượt** biên dịch (latexmk tự lo).
- **Nhịp hiệu chỉnh theo tổng cả trang** (thay giá trị làm tròn của VR-01, 01b, 03; px):

  | | mục → mục | trước dòng chương |
  |---|---|---|
  | trang mở | 39.9 | 52.6 |
  | trang tiếp theo | 38.5 | 51 |

  Dùng 39.7/53 và 38.65/51.2 thì cộng dồn lệch 3–5 px cuối trang. Các khoảng khác theo VR-04, 05, 08…14 (100, 69, 108, 38.6, 31.1, 69, 46.5). Dòng đầu trang tiếp theo: chương 204, nhóm 208. Trục mép phải số trang: L + 918 px.
- **Nhãn màu:** rộng 231, trên baseline 24.4, cao 66.7 px (26.2 bp); chữ "Option X" canh giữa, baseline thấp hơn 21 px.
- **`\ibtocbreak`** chuyển sang nhịp trang tiếp theo. Mục lục **tự ngắt trang** vẫn chạy (đã thử 3 trang) nhưng giữ nhịp trang mở, dòng đầu ở baseline 200, và **có thể chia các mục của một chương sang trang sau** (bản gốc không chia). Muốn giống bản gốc thì đặt `\ibtocbreak`.
- **Quy tắc đặt thêm `[HYPOTHESIS]`, không có mẫu:** chương không có mục thì chương kế được giãn thêm một nhịp mục để hai nhãn không chạm; tên chương, mục xuống dòng dùng leading bằng nhịp mục.
- **Giới hạn của phép so:** tên chương và mục là chữ giả (không so nội dung, bề rộng dòng). Mép phải số trang cho phép lệch 4 px (đệm bên chữ số khác font). Dòng có URL chỉ kiểm có màu URL.
- **Lệch do font:** tiêu đề nhóm và dòng chương đậm hơn bản gốc.
- **Lỗi gặp khi làm (đã sửa, có phép kiểm):** (1) chương thường cũng hiện chữ "Option" (so tên macro thay vì nội dung); (2) khoảng trước dòng chương bị lệnh chọn font ghi đè; (3) `\iburl` bị bung ra khi ghi `.toc` và URL có `_` làm **dừng biên dịch** (nay là lệnh robust, dùng `\detokenize`; URL chứa `%` hoặc `#` vẫn chưa dùng được); (4) hai nhãn chồng nhau khi một chương không có mục.
- **Chưa làm:** tiêu đề chạy nhân đôi ở trang v (compat, R-08) chưa nối vào mục lục; số trang `vi` của Introduction theo bản gốc (CF-01) phải ghi đè trong dữ liệu; `hyperref` chưa thử.

Ghi chú Giai đoạn 8:
- **Giao diện:** `\ibchapter[tên ngắn]{tên}` và `\ibfmtitle[tên header]{tên}`; `\chapter` gọi `\ibchapter`, `\chapter*` gọi `\ibfmtitle`; môi trường `ibessential` (+ `\item`). `\section` của LaTeX **vẫn chưa** được nối; dùng `\ibsection`.
- **Cách dựng:** khối màu vẽ ở lớp nền của trang kế tiếp theo toạ độ trang (một lượt biên dịch); tiêu đề và Essential Ideas nằm trong dòng chảy. Trang mở ẩn header, folio (GR-13), `openany`.
- **Hiệu chỉnh theo font thay thế:** TYP-CH-NUM 64 → **67.1** (cao chữ số 109 px); TYP-CH 24.8 → **25.15** (rộng dòng 927 px). Trục canh số chương: 127 px từ mép khối cho chữ số "1" (đo trang 1); số khác canh giữa khối (118 px) `[HYPOTHESIS]`.
- **Essential Ideas:** màu COL-10 cố định (R-42, WL-27 giữ nguyên); cả hộp không ngắt trang. Sau hộp, `\ibsection` đặt baseline cách đáy rule **88 px** (VR-28) bất kể chiều cao chữ; nếu có đoạn văn chen giữa, hoặc truyền khoảng riêng, thì không dùng 88 px.
- **Tên chương dài:** tự xuống dòng, dòng đầu giữ baseline 213, leading 28.5 bp `[HYPOTHESIS, WL-28: chưa có mẫu]`.
- **`opener-parity`:** `source` (mặc định, R-03) tái tạo CF-02 (khối FM hoán đổi mặt giấy, đè lên chữ "I"); `grid` đặt khối đúng lề.
- **Lệch do font (ghi nhận):** chữ số "1" có chân đế (bản gốc không); tiêu đề đậm hơn bản gốc.
- **Chỉ là giả thuyết, chưa có mẫu:** mở chương ở trang chẵn (khối tại L₀ của mặt chẵn), số chương hai chữ số, tên hai dòng trở lên.
- **Giới hạn của phép so:** chữ của ý và idea là chữ giả; chỉ tên "Contents", "Introduction" và tên chương 1 được dùng thật để so bề rộng. Hình chữ không được so.
- **Lỗi gặp khi làm (đã sửa, có phép kiểm):** (1) đầu hộp Essential Ideas ở lại cuối trang (lệnh đổi màu nằm giữa `\nobreak` và khoảng cách tạo điểm ngắt); (2) sau khi đổi tiêu đề sang `\vtop`, chữ thân sau tiêu đề mở FM bị **xám**; phép so 91 điểm lúc đó vẫn đạt vì ngưỡng "mực tối" chấp nhận xám (nay so độ đậm mực với bản gốc); (3) tiêu đề tụt một dòng khi whatsit màu đứng đầu `\vtop` (nay neo bằng hộp rỗng).
- **Sửa module cũ:** `ibp-captions` (bọc `\color@begingroup` quanh toàn bộ hộp chú thích, phòng cùng loại lỗi tràn màu; số đo chú thích không đổi); `ibp-headings` (nhánh 88 px sau Essential Ideas); `ibp-fonts` (hai cỡ nói trên); class v0.8.
- **Chưa làm:** dòng ToC của chương (Giai đoạn 9; `\ibchapter` đã ghi `\addcontentsline`); trang trống FM (CF-09); Essential Ideas dài hơn một trang (không ngắt, sẽ tràn).

Ghi chú Giai đoạn 7:
- **Bảng** (`ibtable`): dùng `array` và rule tự vẽ, **không** dùng `tabularray` (thay gợi ý ở CMP-27). Mỗi hàng có strut riêng nên khoảng tâm rule đúng theo số đo; ô nhiều dòng cao thêm 26 px mỗi dòng.

  | preset (px) | pitch tiêu đề / hàng | baseline dưới tâm rule trên | rule đậm / mảnh |
  |---|---|---|---|
  | `compact` | 31.2 / 31.17 | 23.6 / 23.5 | 2.75 / 1.45 |
  | `relaxed` | 36.3 / 36.35 | 25.6 / 26 | 2.75 / 1.45 |
  | `exam` | xem Ghi chú Giai đoạn 10 | | 2.4 / 1.1 (GEO-14) |

  Gốc chữ cách mép trái ô 17 px. Cột: `q`, `k`, `v` (trái, giữa, phải theo nội dung), `L{px}`, `C{px}`, `R{px}`. Mọi hàng thân kết thúc bằng `\\`, kể cả hàng cuối. Với cột cố định, tổng bề rộng cột phải bằng bề rộng bảng, nếu không phần dư bị chia vào giữa các cột.
- **Phát hiện mới từ bản gốc:** (1) khoảng trước bảng không đều (23, 27, 33 px), sau bảng 42 và 47 px; mặc định 26 / 43 px `[HYPOTHESIS]`, chỉnh bằng `before=`, `after=`. (2) Hình bên cạnh chữ (M4, M5) cách ô chú thích **19–20 px**, khác 24.5 px của CMP-26. (3) Hình và chú thích ở M3 bắt đầu tại L₀+8.5 (1 mẫu, trang 15). (4) Nhãn trục tung đặt tay: cách trục 48 px (trang 13) hoặc 62 px (trang 14); chỉnh bằng khoá `ibylabel=`. (5) Lưới cặp hình không cố định: bảng lệch nhau 636 px, trang 119 là 613 px, cặp trong cột 542 px (`offset=`).
- **Đặt hình:** không float. M1–M3 bằng `\ibfigure[mode=]`; M2 cặp bằng `\ibfigurepair[span=full|column]`; M4–M6 bằng môi trường `ibfigureside` (một hộp **không ngắt trang**); chú thích lề cho hình trong hộp bằng `\ibmargincaptionhere` đặt ngay trước hình. Ô chú thích trong Worked example màu COL-24, trong hộp câu hỏi màu cyan `[HYPOTHESIS cho cyan: chưa đối chiếu mẫu]`.
- **Đồ thị:** style `ibplot` (lưới cyan, trục trái và đáy, không mũi tên như mẫu trang 13–14), `ibplot exam` (CMP-40), `\iberrorpoint`, `\iberrorcross`, `ibsize={rộng}{cao}`. pgfplots chỉ vẽ lưới giữa các vạch **chính**, nên mép lưới phải là một vạch chính.
- **Giới hạn của phép so:**
  - Hình trong trang thử là khối xám có kích thước đo trên bản gốc. Mỗi trang neo một điểm.
  - M3–M6: vị trí dọc của hình (`before`, `drop`) đặt theo bản gốc cho từng trang, nên toạ độ y của ô chú thích chỉ kiểm hằng số khe.
  - M5, M6: bề rộng khối suy một phần từ vị trí ô chú thích gốc, nên toạ độ x **không phải phép kiểm độc lập**. Vị trí ngang được kiểm hành vi trên hai mặt giấy cho M1, M3, M4 và chú thích lề trong hộp.
  - Đồ thị: chỉ so kích thước vùng lưới, bước lưới chính, vị trí trục và ô chú thích. **Không** so màu, độ dày nét (R-44 giữ `[ESTIMATED]`; lưới trang 13 đậm hơn bản dựng), đường dữ liệu, thanh sai số, nhãn.
  - Gốc chữ trong ô cho phép lệch 4 px (khác font). Bảng 3.2 cột số canh theo hàng đơn vị nên chỉ so baseline.
- **Ngoại lệ nguồn:** trang 3, một ô ("hai chữ đuôi") làm phép đo baseline bám phần đuôi (đã xem ảnh phóng to); trang 119, hai ô chú thích thụt 2–3 px so với mép hình.
- **Trang tham chiếu:** §7.4 nêu 2, 5, 12, 13, 14, 114. Thêm 3, 15, 16, 17, 18, 109, 119 để đủ sáu chế độ. Bố cục công thức cạnh hình (trang 17, nợ từ Giai đoạn 6) đã dựng thử và **xem bằng mắt, chưa đo**.
- **Lỗi đã sửa khi làm:** (1) cột `L/C/R` tụt xuống một dòng (lệnh đổi màu đứng đầu `\vtop`); (2) tiêu đề trong cột hẹp M4 đè lên hình (`\raggedright` xoá `\leftskip`); (3) khối M5 **tràn dưới đáy trang** vì hình chỉ phủ lên, không chiếm chiều cao (bài kiểm hành vi phát hiện); (4) chú thích lề trong hộp đè lên chữ (`zsavepos` sai trong tcolorbox).
- **Sửa module cũ:** `ibp-boxes` (màu ô chú thích, `\ib@boxorigin`), `ibp-headings` (`\ib@headleft`, `\ib@headright`); class v0.7.
- **Đã sửa sau Giai đoạn 7 (2026-11-29), hai lỗi vị trí của vật thể lề (`\ibMargin`):**
  1. **Trong hộp, chỉ XeLaTeX:** nội dung tcolorbox bị pgf dời chỗ và XeTeX không tính phép dời vào toạ độ lưu (`ibPanel` +258 px, ToK +15 px, Worked example +2 px). Nay mỗi hộp lưu một mốc ở mép trái nội dung (`\ib@boxmarkbox` trong `\ib@boxbegin`), khai báo `\ib@boxorigin`, và độ lệch ngang lấy theo hiệu hai mốc.
  2. **Có từ Giai đoạn 4, cả hai engine, cả cột chính:** `ibpage` bị đọc lúc dàn chữ, nên khi đoạn văn hoặc hộp vắt qua trang, vật thể lề ở trang sau lệch −34 px (chênh hai lề). Sửa bằng `\noexpand\the\c@page`. Với hộp ngắt trang, cộng thêm chênh lệch lề giữa trang của mốc hộp và trang của vật thể.
  - Kiểm: `pages/behmbox.tex`, `tests/check_marginbox.py`: 23/23 trên cả hai engine (10 vị trí gọi × 2 mặt giấy, và 3 trường hợp ngắt trang: `ibPanel`, `ibQuestions`, đoạn văn ở cột chính). Hồi quy: 85 tệp, 14 script đều đạt.
  - **Chưa phủ:** `\ibMargin` trong tcolorbox hoặc khối pgf **do người dùng tự tạo** (XeLaTeX vẫn có thể lệch); `ibNoS` đặt bên trong hộp chưa thử riêng; thanh móc NoS vắt trang chỉ được bài kiểm cũ phủ (ngắt trang trong cột chính).
- **Chưa làm / chưa kiểm:** bảng ngắt trang (WL-30) và bảng cao hơn một trang; preset `exam` và đồ thị đề thi chưa so bản gốc (Giai đoạn 10); M3 và `\ibmargincaptionhere` không chiếm chỗ nên có thể tràn đáy trang hoặc đè vật thể lề khác, không có cảnh báo; chữ trong `ibfigureside` giữ bề rộng hẹp tới hết môi trường (người dùng tự chọn chỗ kết thúc); danh sách và hộp bên trong `ibfigureside` chưa thử; nhãn a, b (`\ibpart`) chưa có kiểm tự động.

Ghi chú Giai đoạn 6:
- **Font (R-05):** thân bài `Garamond-Math` (chữ số và chữ nghiêng gần trùng EB Garamond của thân bài); trong hộp sans dùng math version `ibsans` = `Lete Sans Math` ×0.96 `[HYPOTHESIS]`. Math version tự đổi theo token chữ (`\ibType`). Không thay được từng dải ký tự trong một math version: `unicode-math` gán ký tự vào font **toàn cục**.
- **Phân số** (`\ibfrac`; trong `\ibEq`, `\ibBoxEq`, `\ibBandEq` thì `\frac` hiển thị tự dùng nó) đặt theo số đo, đơn vị em:

  | | trục vạch | tử trên baseline | mẫu dưới baseline | vạch dày |
  |---|---|---|---|---|
  | serif | 0.274 | 0.584 | 0.547 | 0.024 |
  | sans trong hộp | 0.209 | 0.557 | 0.650 | 0.034 |

  Tử hoặc mẫu cao bất thường (phân số lồng, căn) tự được đẩy xa vạch.
- **Nhịp:** thân bài trước, giữa, sau công thức = leading + **8.75 bp** (đo 53–55 px; đặc tả 9 bp); phân số thường không làm giãn dòng; nội dung cao hơn ngưỡng thì giãn thêm; hai công thức liền nhau không được chạm. Trong hộp: thêm 7.5 px trước và sau (đoạn chữ kế tiếp cộng thêm `\parskip`); công thức nối sau phân số thêm 15 px. Dải nhãn có phân số: baseline = đỉnh + 29.5 + độ nâng của tử; đáy cộng thêm độ hạ của mẫu + 3 px.
- **Đơn vị:** `siunitx` chế độ chữ (theo font đang dùng), luỹ thừa âm, khoảng mảnh, `%` dính số, nhóm nghìn từ 5 chữ số. `\textsuperscript` được **định nghĩa lại cho toàn tài liệu** để số mũ đơn vị khớp bản gốc (lệch 1 px; mặc định cao hơn khoảng 3 px).
- **Lệch do font (ghi nhận, không chỉnh):**
  - Vị trí ngang của vạch phân số lệch −9…+25 px (cộng dồn độ rộng phần đứng trước; lớn nhất ở dải công thức dài); bề rộng vạch lệch −9…+7 px.
  - Δ của Garamond-Math to hơn bản gốc; đuôi `y` dài hơn 2–3 px.
  - Số mũ **trong công thức toán** (`$a^n$`) cao hơn bản gốc khoảng 3 px (thông số font; XeTeX và LuaTeX không có cách chỉnh chung).
  - `Lete Sans Math` nét đậm hơn toán trong hộp của bản gốc.
  - Khoảng quanh toán tử serif đã thu hẹp (`\thickmuskip` 3.4 mu, `\medmuskip` 2.6 mu).
- **Không đo được:** mẫu số chỉ gồm chữ `y` (2 mẫu ở trang 11): không có chữ ngồi trên baseline. Tử số của hai phân số đó đo bằng chữ Δ.
- **Ngoại lệ nguồn:** trang 14, dòng chữ sau chuỗi công thức chỉ cách 42 px (các mẫu khác 53–55).
- **Trang tham chiếu:** §7.4 nêu 11, 14, 16, 17, 115. Trang 17 **chưa dựng thử** (công thức nằm cạnh hình bao chữ, Giai đoạn 7); thêm trang 116 cho toán trong hộp.
- **Lỗi đã sửa khi làm:** (1) công thức đầu tiên không có khoảng phía trên; (2) kiểm `\prevdepth` sau `\nointerlineskip` nên không chèn leading; (3) hộp mở đầu bằng công thức làm đoạn chữ sau mất `\parskip` (cờ `minipage` chưa tắt); (4) leading tự triệt tiêu chiều cao công thức nên công thức cao **đè lên chữ** (chỉ thấy ở trang soát bằng mắt); (5) tử, mẫu cao chạm vạch.
- **Xung đột tên:** sau khi nạp gói toán, `\W` đã bị chiếm (một trang thử cũ định nghĩa `\W` bị lỗi). Tài liệu người dùng nên tránh đặt lệnh một chữ cái.
- **Giao diện:** `\ibEq[thụt]{…}`, `\ibBoxEq[thụt]{…}`, `\ibBandEq{…}`, `\ibfrac`, `\ibvec{P}`, `\qty`, `\unit`, `\num`, `\ang`. Không đánh số công thức (GR-18).
- **Chưa làm / chưa hiệu chỉnh:** `\[ \]`, `align` của amsmath chỉ đặt canh trái, thụt 14.2 bp, khoảng 9 bp; **không** đo theo bản gốc và phân số trong đó dùng thông số của font. Phân số trong dòng dùng mặc định của font. Ngắt trang giữa chuỗi công thức chưa kiểm (chỉ cấm ngắt trước công thức đầu). Toán phần đáp án (CMP-48).

Ghi chú Giai đoạn 5:
- **Cách thử:** mỗi trang thử dựng riêng một hộp bằng chữ giả (cùng loại khối, số dòng, cấp thụt), chỉ neo **đỉnh hộp**. Khoảng do nội dung quyết định (chỗ cho hình, dòng công thức) được **giả lập** bằng `\vskip`, nên các khoảng đó không được kiểm. Ngưỡng: mép và baseline ±2 px, x đầu dòng ±3 px, IoU nền phẳng ≥ 0.98. Khung Worked example là nét mảnh nên so mép, nhãn và bề dày nét, không dùng IoU. IoU của trang 118 bỏ các hàng bị ảnh che.
- **Ghép dòng hai chiều:** mỗi dòng bản dựng phải có dòng gốc, và ngược lại; không ghép được là trượt. Chỉ bỏ các dòng gốc thật ra là ảnh hoặc chú thích (khai trong `REF_ART`: trang 113 ở y 459, 913; trang 118 ở y 748, 1138, 1199). Bản đầu của script **bỏ qua im lặng** dòng không ghép được, nên đã che việc thân hộp chuyên đề thấp hơn gốc 18 px (thiếu bù `\parskip`, cộng `\strut` ở tiêu đề). Đã sửa cả script lẫn class; sau đó trang 113 khớp 9/9, trang 118 khớp 26/26.
- **Hiệu chỉnh, thay các giá trị ở CMP-28…32 (px):**
  - Leading chữ trong hộp **10.12 bp** (25.94 px, n = 63), thay 10 bp. Giữa đoạn hoặc câu cộng thêm 5.8 bp.
  - Hộp câu hỏi: dòng đầu = đỉnh + 29; đệm đáy 15. Số câu canh phải theo số **rộng nhất trong hộp**, chữ tại L+42. Bề rộng nhãn ghi qua `.aux` nên cần 2 lượt.
  - Worked example: câu đầu = đỉnh + 76; panel bắt đầu sau dòng đề cuối 25, dòng đầu = đỉnh panel + 30.5, đệm đáy 15; đáy khung cách panel 17 (mẫu 11…20).
  - ToK: dòng tiêu đề = đỉnh + 36, rồi +33.5 (chủ đề), +29.5 (dẫn đề), +34.5 (thân); đệm đáy 15.5.
  - Hộp chuyên đề: tiêu đề = đỉnh + 38; thân = tiêu đề + 38; đệm đáy 16.
  - Dải nhãn: dải công thức đỉnh +29.5 / đáy −10; dải định nghĩa +29.5 / −11.
- **Ngoại lệ nguồn** (bản gốc tự lệch khỏi mẫu cùng loại; class giữ một quy tắc): đáy khung WE trang 6 (đệm 11); đáy panel WE trang 11 (22; gây 3 mục); đáy hộp câu hỏi trang 6 (18); đáy ToK trang 111 (22; gây 2 mục); đáy hộp chuyên đề trang 113 (28).
- **Khoảng ngoài hộp không cố định trong bản gốc** (VR-36). Class dùng: trước 40, sau 52; dải công thức 29.5/53; dải định nghĩa 23/47; hai hộp liền nhau 32 (1 mẫu); hộp đầu trang đỉnh tại y = 181. Dựng nguyên trang 6 (không neo hộp thứ hai): đỉnh hộp câu hỏi ở 488, bản gốc 479 (**lệch 9 px**: 6 từ đáy khung WE, còn lại do khoảng gốc là 34).
- **Ngắt trang:** chỉ hộp câu hỏi và hộp chuyên đề ngắt được; hình học phần tiếp theo `[HYPOTHESIS, WL-32]` (không có mẫu gốc). Worked example, ToK, dải nhãn không ngắt: không vừa thì sang trang; **hộp cao hơn một trang chưa được xử lý**. Trong `vbox` hoặc `minipage`, không hộp nào ngắt (khoá `ibbreak`; bật `breakable` ở đó chèn thừa 1 pt trên đỉnh).
- **Hai lỗi TeX đã sửa:** danh sách `ibparts` xoá `\leftskip` trước khi đoạn phía trên kết thúc (đề bài tràn ra sát khung); `\pagegoal` vẫn bằng `\maxdimen` bên trong `vbox` trên trang trống, nên phải xét `\ifinner` trước.
- **Giao diện:** `ibQuestions[dẫn]` + `\item`, `ibparts` (lồng 2 cấp); `ibExample` + `ibSolution[rộng px]`, `\ibBoxIndent`; `ibToK[wide]{chủ đề}` + `\ibToKLead{...}`; `ibPanel{nhãn}{tiêu đề}`, `ibpanelq`, `ibpanelparts`; `ibBandBox[eq|def]`, `\ibkey{...}`.
- **Chưa làm / chưa kiểm:** dòng ghi nguồn canh phải của ToK (chưa có lệnh riêng); ToK rộng mới so mép trái, phải, đỉnh (chưa so vị trí hai cột và chiều cao); hộp chuyên đề có chữ bao quanh hình (Giai đoạn 7); Worked example có hình bên phải phải tự ngắt hoặc thu hẹp dòng đề; hộp bên trong `multicols`.

Ghi chú Giai đoạn 4:
- **Số đo mới (px), thay các giá trị ở CMP-19…21:** hộp NoS đỉnh b−29, cao 44, x từ L₀+0.5 đến L₀+237. Icon: đỉnh mặc định **b−19** (mẫu đo −17…−20; trang 115 là −11); mép phải đặt tay: địa cầu **L−39 hoặc L−25**, bánh răng L−25, bàn tay L−32; cỡ ≈ 54×54, 75×63, 53×53. Ô vuông chú thích lề tại L₀+16.4; chữ sau ô +26.
- **Đáy thanh móc:** quy tắc = baseline dòng cuối. Trang gốc không đều (−3…+7 px quanh dòng cuối), nên ngưỡng nghiệm thu cho riêng đáy thanh là **±8 px**; mẫu lệch nhiều nhất đúng 8 px (trang 2).
- Địa cầu verso vẫn **không có mẫu gốc** (MG-04); vị trí verso theo quy tắc chung, đã kiểm hành vi, chưa đối chiếu nguồn.
- **Icon là hình vẽ lại** bằng TikZ, đơn giản hơn nét gốc; chỉ so vị trí và kích thước, không so hình dạng.
- Vị trí ngang dùng `zref-savepos`: cần **2 lượt** biên dịch từ trạng thái sạch (latexmk tự chạy). Thanh móc dùng lại mốc đầu, không tạo mốc mới.
- Thanh móc vắt hai trang: chạy tới đáy vùng chữ, trang sau từ đỉnh xuống `[HYPOTHESIS, WL-32]`; quá hai trang thì cảnh báo và thiếu đoạn giữa.
- Chú thích: bản gốc chỉ có **1 mẫu "canh đáy"** (bảng 1.1) và **1 mẫu "dưới vật thể"** được đối chiếu; ba mẫu "canh đỉnh" so với đỉnh rule bảng đo độc lập. **Không so cách ngắt dòng** của chú thích. Chú thích dưới vật thể hẹp hơn cột lề lấy bề rộng tối thiểu bằng cột chú thích `[quy ước mới]`.
- **Lỗi của Giai đoạn 1 đã sửa:** `ibFullBlock` (qua `adjustwidth`) tự chèn **2 bp** trên và dưới. Đã thay bằng danh sách có mọi khoảng dọc bằng 0 (đo lại: 12.12 bp, đúng leading). CF-18 và §7.3 khuyên dùng `adjustwidth`: **không còn áp dụng**.
- Giao diện: `ibNoS[nhãn][rộng]{chủ đề}`, `\ibglobe[x][y]`, `\ibgears`, `\ibhand`, `\ibMargin{lệnh tikz theo px}`, `\ibWithMarginCaption{figure|table}{mô tả}{vật thể}`, `\ibWithCaptionBelow`, `\ibMarginCaptionAtBaseline`.
- Chưa làm: hình và bảng thật, khoảng cách quanh chúng (Giai đoạn 7); nhãn lề của hộp chuyên đề (Giai đoạn 5).

Ghi chú Giai đoạn 3:
- **Trang thử không chứa chữ của sách.** Chúng mô phỏng cấu trúc (loại khối, số dòng) bằng chữ giả có ngắt dòng cưỡng bức. Phép so chỉ chứng minh **nhịp dọc và thụt lề**; không kiểm ngắt dòng tự nhiên, bề rộng chữ hay hình chữ.
- Dòng đầu mỗi đoạn nằm sau vật thể của giai đoạn khác (tiêu đề mở, ToK, hình) được **neo tuyệt đối** theo trang gốc, nên khoảng cách quanh các vật thể đó chưa được kiểm.
- Bốn trang kiểm độc lập (trang mở Ch 1, 11, 16, 117) không tham gia khớp **hằng số cộng thêm**, nhưng việc chọn 12.125 có dùng sai số của cả tám trang.
- Giao diện: `ibbullets` (+ `\item`), `\ibHtwo`, `\ibHthree`, `\ibHfour`, `\ibsection[trước]{tên}{idea}`, `\ibVS`, `\ibNoIndentNext`.
- Giá trị `[HYPOTHESIS]` trong code: khoảng trước tiêu đề mục `\ibPreSection` = 24 bp (không có mẫu tổng quát); `\ibPostSection` = 2.6 bp (1 mẫu, khi theo ngay bởi H2); hai danh sách liền nhau cộng dồn 6 + 3 bp (không có mẫu).
- `\section` của LaTeX **chưa** được nối; dùng `\ibsection`. CMP-25 (tiêu đề chủ đề NoS) chuyển sang Giai đoạn 4 cùng nhãn lề.

Ghi chú Giai đoạn 2:
- **R-46 (đã chốt 2026-11-28): ngưỡng IoU của rule = 0.975** (trước là 0.99). IoU tính theo độ phủ (tổng min / tổng max). Lý do: giữa **chính các trang gốc** cùng mặt, 9/16 cặp dưới 0.99, thấp nhất **0.976** (độ dày gốc 5.12–5.29 px). Ngưỡng được chọn **sau khi đã thấy kết quả**. Chỉ áp cho rule header; ngưỡng IoU ≥ 0.98 cho vùng màu đặc ở mục 7.4 không đổi.
- Cách đo IoU đã đổi trong giai đoạn này: IoU nhị phân (ngưỡng 0.5) nhảy cả một hàng khi độ phủ mép là 0.52 so với 0.46. Script in cả hai. IoU theo độ phủ khắt khe hơn ở trang 549, 109, 110.
- Rule trang `v` dày 5.67 px, khác mọi trang khác (kể cả FM `viii` 5.24). Script đếm riêng là ngoại lệ nguồn.
- Chữ chạy là **Italic thường**: Light Italic chỉ đạt 64 % độ đậm gốc; Italic thường đạt ≈115 % (giới hạn font thay thế). Ngưỡng độ đậm ±25 % chỉ để bắt chọn nhầm kiểu.
- Hiệu chỉnh theo font thay thế: cỡ 10.8 bp; khe số–tên `\hskip` 8 px; số chương bắt đầu bằng `1` thêm 4 px (kiểm đối chứng bằng Chapter 3); folio thêm tracking +20 ‰; mép ngoài hộp folio cách giấy 107 px (verso), 108 px (recto). Đổi font thì phải đo lại cả năm.
- Header không dùng `fancyhdr`: tự định nghĩa `\ps@ibmain`, `ibfm`, `ibfmdouble`. Giao diện: `\ibFrontMatterHeads`, `\ibBackMatterHeads`, `\ibChapterHeads`, `\ibSectionHead`, `\ibExamHead`, `\ibCompatDoubledHead`. Gọi sau `\clearpage`, vì màu rule được đọc lúc xuất trang.
- Header recto lấy mốc đầu tiên của trang (`\rightmark`, R-20). Đặt đầu đề chương và đề mục trên cùng một trang sẽ cho recto rỗng; trang mở chương dùng `empty` nên trường hợp thường không gặp.
- Chưa làm: nối `\chapter`/`\section` thật (GĐ8, GĐ3); trang trống FM (CF-09) chưa thử riêng.

Ghi chú Giai đoạn 1:
- Phép đo mép cột dùng **chữ hiệu chuẩn và thanh chuẩn**, không phải nội dung trang gốc. Nó không đánh giá độ khớp cả trang.
- `check_grids.py` so với giá trị đặc tả, không so trực tiếp ảnh gốc.
- `\fontsize` phải nhận số thuần (`\ibPtNum`), không nhận chuỗi có đơn vị; nếu không `\f@size` sai.
- `ibColumns` đổi bề rộng tại ranh giới trang (có `\clearpage` trước và sau), vì `multicols` không an toàn trong list. Hệ quả: chưa đặt được tiêu đề một cột ngắn trên cùng trang trước vùng nhiều cột, trừ khi đặt bên trong môi trường (cần xử lý ở Giai đoạn 11, CMP-42).
- Chưa khai báo `TYP-MATH`, `TYP-MATH-BOX` (Giai đoạn 6). Tuỳ chọn `compat-source` và `opener-parity` mới là công tắc, chưa module nào dùng.
- `fonts=original` báo lỗi vì chưa biết tên font gốc.

## 7.1 Cây file đề xuất
```text
tex/
  ib-physics.cls          % options, thứ tự nạp, API công khai
  ibp-core.sty            % \ibScale, \ibpx{}, cờ compat, hằng chung
  ibp-colors.sty          % COL-*, RULE-COLOR, ibChSquare
  ibp-fonts.sty           % FAM-*, TYP-* (một lệnh cho mỗi token), \ibtrack
  ibp-geometry.sty        % PAGE-01..07, đổi lưới
  ibp-spacing.sty         % VR-* dưới dạng hằng có tên, \ibVS
  ibp-pagestyle.sty       % CMP-11..13, các pagestyle theo ngữ cảnh
  ibp-headings.sty        % CMP-17, 18, 24, 25, 33
  ibp-lists.sty           % CMP-15, 16
  ibp-margin.sty          % \ibMargin, CMP-19..21, 37
  ibp-captions.sty        % CMP-26
  ibp-tables.sty          % CMP-27
  ibp-figures.sty         % CMP-35, 36
  ibp-plots.sty           % ibplot, ibplot exam (CMP-40)
  ibp-boxes.sty           % CMP-28..32
  ibp-math.sty            % CMP-34, siunitx, toán thân và toán hộp
  ibp-openers.sty         % CMP-01, 02, 22, 23
  ibp-toc.sty             % CMP-03..10, 14
  ibp-exam.sty            % CMP-38, 39, 41
  ibp-answers.sty         % CMP-43..48
  ibp-refmatter.sty       % CMP-42, 49..56
  ibp-compat.sty          % chỉ chứa phần tái tạo lỗi bản gốc
  assets/icons/           % địa cầu, bánh răng, bàn tay (vẽ lại vector)
tests/
  pages/                  % một file .tex cho mỗi trang tham chiếu
  compare.py              % render 1569 px, so baseline và vùng màu
```
Lý do tách `ibp-math` khỏi `ibp-boxes`: font toán đổi theo ngữ cảnh (R-05) và cần thử độc lập. Cô lập `compat` để bỏ được mà không đụng lõi.

## 7.2 Tuỳ chọn class và API
| Tuỳ chọn | Mặc định | Tác dụng |
|---|---|---|
| `scale=<n>` | 1 | `\ibScale` (R-01) |
| `compat-source` | **tắt** (R-03) | Bật phần tái tạo lỗi hình học (R-08, R-11, R-14); đổi từng mục bằng `\ibcompat{…}`; các mục còn lại của R-08…R-15 là `opener-parity` hoặc dữ liệu (mục 7.0, GĐ12) |
| `opener-parity=<source\|grid>` | **source** (R-03) | Giữ toạ độ gốc của khối mở FM (CF-02), độc lập với `compat-source` |
| `fonts=<substitute\|original>` | substitute | R-02 |
| `bodyheight=<bp>` | 682 | R-04 |
| `draftgrid` | tắt | Vẽ PAGE-* và baseline để đối chiếu |

| Nhóm | Giao diện |
|---|---|
| Cấu trúc | `\ibchapter{title}`, `\ibsection{title}{idea}`, `\ibHtwo`, `\ibHthree`, `\ibsubsubhead` |
| Mở chương | `ibessential` (+ `\item`) |
| Lề | `\ibMargin[x=]{vật thể}`, `ibNoS{topic}`, `\ibglobe`, `\ibgears`, `\ibhand` |
| Hộp | `ibExample` (+ `\ibSolution`), `ibQuestions`, `ibToK[wide]`, `ibPanel{label}{title}`, `ibBandBox[eq\|def]`, `\ibkey` |
| Hình, bảng | `\ibfigure[mode=M1…M6]`, `ibtable[dense=,width=]`, `\ibcaption` |
| Thi | `ibExamSection`, `\ibExamTitle`, `ibexam`, `ibopts`, `\ibcredit` |
| Backmatter | `\ibbackmattertitle[origin=,scale=]`, `ibAnswers[cols=]`, `\ibanschapter`, `\ibpaper`, `\ibkeygrid`, `\ans`, `\anstwo`, `\ibgllevel`, `\gl`, `\ibcreditentry`, `\ibbmsub` |
| Tinh chỉnh | `\ibtrack`, `\ibtocgroup[skip]`, `\ibtocappendix` |

## 7.3 Thứ tự nạp và phòng xung đột
Thứ tự đề xuất: `expl3/xparse` có sẵn → `ibp-core` → `geometry` → `xcolor` → `amsmath` → `unicode-math` (kéo `fontspec`) → khai báo font → `siunitx` → `tikz` → `tcolorbox[most]` → `enumitem` → `tabularray` → `multicol` → `changepage` → `fancyhdr` → `imakeidx` → `hyperref` → module `ibp-*` có vá lệnh của gói đã nạp.

| Rủi ro | Cách tránh (đề xuất, chưa kiểm bằng class thật) |
|---|---|
| `titlesec` và khoảng cách `\addvspace` phá mô hình cộng dồn | Tự viết macro tiêu đề (GR-11) |
| List LaTeX tự thêm `\topsep`, `\partopsep` | Đặt 0, cộng khoảng ở môi trường bọc |
| `\raggedright` đặt `\parindent=0` | Gán lại sau; hoặc `ragged2e` có `\RaggedRightParindent` |
| `\marginpar` đặt theo lề ngoài | Không dùng; hộp rộng 0 qua `\llap` |
| Trong danh sách, gốc ngang dịch 14.2 bp | `\ibMargin` tính theo mép cột, không theo mép item |
| `\newgeometry` xoá lề chẵn/lẻ đặt tay | Dùng `adjustwidth` (bản **không sao**, vì độ lệch giống nhau ở hai mặt) hoặc đổi `\leftskip` sau `\clearpage`; **phải kiểm ngắt trang** |
| `unicode-math` đụng `amssymb` | Không nạp `amssymb` |
| `tabularray` trộn `array`/`colortbl`/`booktabs` | Chọn một hệ (`tabularray`) |
| `wrapfig2` trong list, `multicols`, `tcolorbox` | Chia `minipage` tay |
| `tcolorbox breakable` trong `multicols` hoặc `adjustwidth` | Tránh lồng; thử riêng (WL-32) |
| `remember picture` cần ≥2 lượt | Dùng `latexmk`; ưu tiên hộp rộng 0 khi đủ |
| `multicols` cân cột | Dùng `multicols*` |
| `hyperref` vá `\addcontentsline` | Vá ToC sau `hyperref`; `hidelinks` |
| `\sub` đặt tên trùng | Tiền tố `ib` cho mọi lệnh công khai mới |
| `LetterSpace` tương tác với ligature/kerning | Thử trên cả hai engine trước khi dùng rộng |

## 7.4 Thứ tự xây dựng và tiêu chí nghiệm thu
**Cách so:** render ở bề rộng 1569 px, so với ảnh trang gốc. Ngưỡng đề xuất: mép và baseline **±2 px**; vùng màu đặc **IoU ≥ 0.98** (riêng rule header: ≥ 0.975, R-46); ngắt dòng thì ghi tỷ lệ khớp, không đặt ngưỡng bắt buộc (GR-27). "95%" cần được định nghĩa bằng các ngưỡng này. Trang PDF trong sách đầy đủ = trang in + 9.

| GĐ | Nội dung | Phụ thuộc | Trang tham chiếu | Đạt khi |
|---|---|---|---|---|
| 0 | Chốt R-01…R-07 | — | — | Có quyết định |
| 1 | core, colors, fonts, geometry, `draftgrid`, `compare.py` | 0 | viii, 2, 3 | Mép cột đúng ±2 px; font nạp được |
| 2 | pagestyle: header, rule, folio | 1 | v, 2, 3, 19, 20, 549, 550 | Rule IoU ≥0.99; folio ±2 px |
| 3 | spacing, đoạn, danh sách, tiêu đề | 1 | vii, viii, 7, 9 | Baseline ±2 px trên trọn trang |
| 4 | margin, captions | 3 | 2, 6, 109, 115 | Vật thể lề neo đúng cả hai mặt |
| 5 | boxes (từng hộp, rồi ngắt trang) | 3 | 6, 11, 18, 111, 113, 116, 118 | IoU ≥0.98; co giãn đúng khi đổi nội dung |
| 6 | math, đơn vị | 3 | 11, 14, 16, 17, 115 | So bằng mắt; ghi sai lệch font |
| 7 | tables, figures, plots | 4 | 2, 5, 12, 13, 14, 114 | Rule ±1 px; 6 chế độ hình |
| 8 | openers | 2, 3, 5 | iv, vii, trang 1 | IoU khối ≥0.98 |
| 9 | toc | 2, 8 | iv, v, vi | Nhịp VR-01…14 |
| 10 | exam | 2, 7 | 19, 20 | Như §6.6 trên trọn trang |
| 11 | answers, refmatter | 2 | 548–551, 561–563, 565, 577, 581–585 | Cột và nhịp ±2 px |
| 12 | compat, hồi quy toàn bộ, XeLaTeX | tất cả | mọi trang | Báo cáo sai lệch từng trang |

Nên dựng **một trang thật hoàn chỉnh** (ví dụ trang 6: header, WE, hộp câu hỏi, tiêu đề mục, NoS) ngay sau giai đoạn 5 để phát hiện sớm lỗi tương tác giữa các module.

---

# PHỤ LỤC A. Hồ sơ kiểm chứng

| Hạng mục | Công cụ | Đã xác nhận | Chưa xác nhận |
|---|---|---|---|
| Lề hai mặt | pdflatex | Vị trí ngang | Giá trị dọc mới |
| `\ibCycle` | pdflatex | n 1…17 | — |
| Giai đoạn 12: compat, hồi quy, báo cáo | LuaLaTeX, XeLaTeX | Mục 7.0; báo cáo sai lệch | Thành phần chưa so trên các trang đã phủ (mục 7.0, đợt phủ 23 trang); MiKTeX hoặc bản TeX khác TeX Live 2025 chưa thử |
| Giai đoạn 11: phần cuối sách | LuaLaTeX, XeLaTeX | Mục 7.0 | Index tự động; trang 549–551, 562, 563, 582, 585 chưa dựng thử |
| Giai đoạn 10: câu hỏi thi | LuaLaTeX, XeLaTeX | Mục 7.0 | Paper 2, 3; câu dài hơn một trang tự ngắt |
| Giai đoạn 9: mục lục | LuaLaTeX, XeLaTeX | Mục 7.0 | `hyperref`; compat trang v; mục lục tự ngắt trang giữ nhịp trang mở |
| Giai đoạn 8: trang mở | LuaLaTeX, XeLaTeX | Mục 7.0 | Mẫu trang mở chương chẵn, số hai chữ số, tên dài; dòng ToC |
| Giai đoạn 7: bảng, hình, đồ thị | LuaLaTeX, XeLaTeX | Mục 7.0 | Bảng ngắt trang; preset thi; màu và nét đồ thị; vật thể lề trong tcolorbox do người dùng tự tạo (XeLaTeX) |
| Giai đoạn 6: toán, đơn vị | LuaLaTeX, XeLaTeX | Mục 7.0 | `align`, `\[ \]` so bản gốc; trang 17; đáp án; ngắt trang chuỗi công thức |
| Giai đoạn 5: hộp nội dung | LuaLaTeX, XeLaTeX | Mục 7.0 | Chữ bao hình; ToK rộng (cột, chiều cao); hộp cao hơn một trang; phần tiếp theo khi ngắt |
| Giai đoạn 4: cột lề, chú thích | LuaLaTeX, XeLaTeX | Mục 7.0 | Hình dạng icon; ngắt dòng chú thích; địa cầu verso |
| Giai đoạn 3: nhịp dọc, danh sách, tiêu đề | LuaLaTeX, XeLaTeX | Mục 7.0 | Ngắt dòng tự nhiên; khoảng quanh hộp và hình |
| Giai đoạn 2: header, rule, folio | LuaLaTeX, XeLaTeX | Mục 7.0 | Hồi quy khi đổi font |
| Giai đoạn 1: lề, lưới, font, màu | LuaLaTeX, XeLaTeX | Mục 7.0 | Cả trang có nội dung thật |
| Cộng dồn đoạn/list/tiêu đề | pdflatex, chữ giả | Baseline ±1 px | VR-20, H-FM→H-NAME, chặn thụt tự động |
| Essential Ideas; ô mở chương | TikZ so pixel | 0.984 / 1.000; 0.991 | Chữ, co giãn |
| Rule bảng | TikZ so độ phủ | Độ dày ≤0.3 px | Hai rule đầu sau hiệu chỉnh; bảng hoàn chỉnh. (IoU thô 0.666 ở lần đầu do khử răng cưa, đã chuyển sang so độ phủ) |
| Hộp thân bài | TikZ so vùng màu | §6.5 | ToK; nội dung hộp chuyên đề; co giãn |
| Câu thi | LuaLaTeX | §6.6 | Header, đồ thị, bảng, `adjustwidth` |
| Đáp án | LuaLaTeX | §6.7 | 3 cột, khoá trắc nghiệm, tiêu đề, toán |
| Glossary, Index | LuaLaTeX | §6.8 | Hộp ghi chú, tiêu đề, chữ cái, Ack, header, dòng nối |
| ToC, icon, nhãn NoS, hình, đồ thị, công thức, ToK, `.cls`, XeLaTeX | — | **Chưa dựng thử** | Toàn bộ |

# PHỤ LỤC B. Lịch sử Watchlist

| WL | Nội dung gốc | Kết quả | Trạng thái |
|---|---|---|---|
| 01 | Khổ in | | OPEN |
| 02 | Font, ligature, số tabular, tracking | Tracking đã có số đo (P7) | OPEN (thu hẹp) |
| 03 | Lề dọc, footer | PAGE-04, GR-19 (P4) | RESOLVED, xem MG-01 |
| 04 | Lưới baseline, leading | 12 bp, không lưới (P2) | RESOLVED |
| 05 | Bleed | | OPEN |
| 06 | Cột lề lật gương | Không lật (P2, P4) | RESOLVED |
| 07 | Tiêu đề 2 dòng | H2, H3, phụ đề, NoS (P4) | RESOLVED; chương/mục → WL-28 |
| 08 | Header | CMP-11 (P3–P4) | RESOLVED |
| 09 | Folio Introduction | vii (P2) | RESOLVED |
| 10 | Màu thân chương, tint | P3 | RESOLVED; tiếp WL-27, 34 |
| 11 | Trang mở chương | CMP-22 (P3) | RESOLVED; tiếp WL-28 |
| 12 | Tiêu đề mục | CMP-24, 17, 18 (P3) | RESOLVED; AHL → WL-29 |
| 13 | Indent, parskip, cột | 14.2 / 0 / 1 (P2) | RESOLVED |
| 14 | Hộp, bộ đếm | CMP-28…32 (P4) | RESOLVED; ngắt trang → WL-32 |
| 15 | Công thức | CMP-32, 34 (P4) | RESOLVED; font → WL-02 |
| 16 | Hình, bảng, caption | CMP-26, 27, 35 | RESOLVED |
| 17 | Danh sách | CMP-16 (P2) | RESOLVED; → WL-22 |
| 18 | Câu hỏi thi, đáp án | CMP-38…48 (P5, P6) | RESOLVED |
| 19 | Backmatter | CMP-42…56 (P6, P7) | RESOLVED (Index G–Z chưa xem) |
| 20 | Appendix | | OPEN |
| 21 | Thân chương giữ thông số FM | Giữ (P3) | RESOLVED |
| 22 | List số, cấp 2 | 3 cấp trong hộp (P4) | RESOLVED |
| 23 | Thanh móc | Tới baseline cuối (P3) | RESOLVED (ngắt trang → WL-32) |
| 24 | Cột lề verso, icon | Dịch theo parity (P4) | RESOLVED (riêng địa cầu: MG-04) |
| 25 | COL-14, tiêu đề sans | H3 xám (P3) | RESOLVED |
| 26 | Parity khối mở chương | Đúng ở recto (P3) | RESOLVED (verso → WL-28) |
| 27 | Màu cố định ở chương khác | NoS, thuật ngữ, bảng, caption, dải cố định (P4) | OPEN: chỉ còn Essential Ideas |
| 28 | Openright, verso, 2 chữ số, 2 dòng | openright bị bác (P5); mở BM verso thấy trực tiếp (P6) | OPEN (thu hẹp) |
| 29 | Dấu AHL | Glossary xác nhận cấu trúc SL/HL | OPEN |
| 30 | Bảng ngắt trang, bảng hẹp, caption dài | Hẹp, đôi, caption đã rõ (P4) | OPEN: ngắt trang |
| 31 | Mục s ↔ ý s | Khớp 1.1–1.3 (P4) | RESOLVED |
| 32 | Hộp ngắt trang | | OPEN |
| 33 | Chuyển sang phần thi | Trang mới (P5) | RESOLVED |
| 34 | Màu ô H2 | | OPEN |
| 35 | Thụt dải nhấn | | OPEN |
| 36 | Icon tay, icon khác | | OPEN |
| 37 | Paper 2 | Tồn tại, 3 cấp (từ đáp án) | OPEN: bố cục đề |
| 38 | Reset `Qn`; màu tiêu đề thi | Reset theo khoá (P6) | OPEN: màu |

# PHỤ LỤC C. Nhật ký hợp nhất

## C.1 Giá trị đã bị thay thế (không dùng)
| Cũ | Phần | Thay bằng |
|---|---|---|
| Rule header 6 px = 2.34–2.35 bp (y 137→143 = 53.4→55.8 bp); thanh móc "bằng 2.35" | 1, 2 | 2.0 bp (GEO-01, 06) |
| `geometry` inner/outer | 1 | §6.1 |
| `top=66bp, bottom=55bp` (đáy khối chữ 737.6 bp); "`bottom ≤ 33bp`"; các mốc đáy cũ: baseline 1879 (732.9 bp, lề ≤59.7 bp), nét 1924 | 2, 3, 4 | top 67.3, textheight 682 (R-04) |
| `\textheight ≈679`; "baseline thân thấp nhất 1912–1913" | 4 | MG-01, MG-03 |
| Verso chỉ có folio (như quy tắc chung) | 2 | Chỉ đúng cho FM |
| H2 tint = `COL-03!70` cho mọi chương | 3 | `ibChSquare` |
| Icon canh phải 366–369 mọi trang | 2 | CF-07 |
| TAB-BODY 8.3/10.1 | 3 | = TYP-BOX 8.4/10 |
| TOC-NOTE token riêng | 1 | = TYP-BODY |
| Công thức hàng `31+26(n−1)` cho mọi bảng | 3 | chỉ `compact` |
| Caption: nhãn riêng dòng, canh đáy mặc định | 3 | CMP-26 |
| `idea` nhập một lần, sinh cả hộp và mục, viết thường | 3 | văn bản tự do |
| openright cho thân sách | 3 | openany |
| "Mọi trang mở FM có khối CMP-01" áp cho backmatter | 2 | GR-26 |
| CF-24 | 6 | CF-28 |
| TYP-H-FM chỉ cho FM; TYP-H-NAME chỉ cho tên tác giả | 2 | H2, H3 chung |
| `ibFullBlock` = `adjustwidth` (CF-18, §7.3) | 5 | danh sách khoảng dọc 0 (GĐ4) |
| Hộp NoS b−28…+17; icon đỉnh b−21…−18; bề rộng đáy thanh | 3–4 | số đo GĐ4 (mục 7.0) |
| Hộp ghi chú Glossary: đệm 15 px, baseline +33 (CMP-52) | 7 | 16 / 30 (GĐ11) |
| Bảng `exam` 47 / 52 px, baseline 32 / 34 `[HYPOTHESIS]` (GĐ7) | 7 | 46.8 / 56.6 / 52; baseline 32.3 / 40.6 / 36 (GĐ10) |
| ToC: nhịp mục 15 / 15.5 bp; trước chương +5 bp (VR-01…03) | 1 | 38.5 / 39.9 px; trước chương 51 / 52.6 px (GĐ9) |
| TYP-CH 24.8; TYP-CH-NUM ≈64 | 3 | 25.15; 67.1 (GĐ8, font thay thế) |
| `tabularray` cho bảng (CMP-27) | 4 | `array` + rule tự vẽ (GĐ7) |
| Khoảng quanh công thức 9 bp (CMP-34) | 4 | 8.75 bp (GĐ6) |
| Leading chữ trong hộp 10 bp (TYP-BOX) | 4–6 | 10.12 bp (GĐ5) |
| Tiêu đề hộp chuyên đề → thân; đệm đáy dải eq 11, def 9 | 4 | số đo GĐ5 (mục 7.0) |
| Leading thân bài 12 bp (TYP-BODY, H4, GR-10, VR-16…23, §6.3) | 2–6 | 12.125 bp (GĐ3, mục 1.5); phần cộng thêm giữ nguyên |
| TYP-HDR = Light Italic 10.9 | 1–6 | Italic thường 10.8 (GĐ2) |
| Gốc cột 101.4, cột chữ 394.5, lề ngoài 64.5, cao giấy 792.6 (bp) | 1–7 | 100.6 / 395.2 / 64.4 / 792.56 (hiệu chỉnh GĐ1, mục 1.2) |
| Bề rộng ghi chú ToC "≤394.4" (≈1011 px) | 1 | = bề rộng cột chữ |

## C.2 Phát hiện mới khi hợp nhất
| ID | Nội dung | Xử lý |
|---|---|---|
| MG-01 | `textheight` 679 không phủ baseline 1918 và 1921 | R-04 đã chốt 682 |
| MG-02 | `CF-19` chưa từng được cấp | Giữ trống, không đánh lại số |
| MG-03 | Baseline thân thấp nhất thật ra là 1918 (trang 114), không phải 1912–1913 | Sửa ở §1.4 |
| MG-04 | Mọi mẫu icon địa cầu đo được đều ở **recto** (vii, trang 1, 3, 15, 109). Chưa có mẫu verso | Verso là ESTIMATED |
| MG-05 | Công thức tint COL-17 tính ra #95CB6C, lệch kênh B 9 so với #93C975 (các công thức khác lệch ≤3) | Dùng HEX đo |
| MG-06 | CMP-05 vẽ cao 26.2 bp (9.6+16.6), GEO-02 ghi 26.1 | Sai số làm tròn; dùng 26.2 trong mã |
| MG-07 | §6.1, §6.6 ghép từ hai bản thử dùng thiết lập dọc khác nhau (`top=66`; `textheight=680`, `\topskip` mặc định). Hằng dọc phải hiệu chỉnh lại khi đặt `\topskip=10.7bp` | Giai đoạn 1 và 10 |

## C.3 Nguồn
| File | Nội dung |
|---|---|
| `design/Part01_TOC_MasterSpec.md` | Khung gốc, SCL v1 |
| `design/Part02_Introduction_Delta.md` | SCL v2 |
| `design/Part03_ChapterPage_Delta.md` | SCL v3 |
| `design/Part04_ChapterContent_Delta.md` | SCL v4 |
| `design/Part05_ExamQuestions_Delta.md` | SCL v5 |
| `design/Part06_Answers_Delta.md` | SCL v6 |
| `design/Part07_BackMatter_Delta.md` | SCL v7 |

## C.4 Gợi ý kỹ thuật thay thế từ các phần (giữ lại để tham khảo)
Phần thân §3 và §7 là **khuyến nghị hiệu lực** (ưu tiên macro tự viết vì GR-11). Các cách dưới đây từng được nêu ở bản gốc; chưa cách nào được biên dịch thử, trừ khi §6 ghi khác.

| Thành phần | Gợi ý thay thế |
|---|---|
| CMP-01 | TikZ/`eso-pic` neo `current page.north west`, `xshift=51.5bp` |
| CMP-02 | `\titleformat{name=\chapter,numberless}` cục bộ, hoặc `\ibTOCtitle` |
| CMP-04, 07 | `titletoc`: `\titlecontents{chapter}` |
| CMP-08 | `\parbox{394.4bp}{\raggedright\fontsize{10.7}{12}…}` |
| CMP-11, 13 | `\fancyheadoffset`; `\rlap{\hbox to 22.5bp{\hfil\thepage}}` |
| CMP-12 | Chỉnh `\headrulewidth` và khoảng lệch 2.7 bp |
| CMP-22 | `\titleformat{\chapter}` |
| CMP-26 | `\parbox[b]` qua `\llap` ở vị trí canh đáy; `\refstepcounter{table}` |
| CMP-27 | `tabularray` (`tblr`, cột `Q`), hoặc `array` + `colortbl` (không trộn hai hệ) |
| CMP-29 | `borderline north/south={0.5bp}{0pt}{ibQRule}` |
| CMP-32 | `\newtcolorbox{ibBand}` với `blanker, interior engine=standard, colback=ibBand` (§3 đổi tên thành `ibBandBox` để không trùng tên màu) |
| CMP-35 | Đặt `[H]`; M5 bằng `wrapfig2` hoặc `paracol` thủ công |
| CMP-38 | `\section*` kiểu riêng |
| CMP-45 | `\ibkeygrid[per=5]{B,B,C,…}` |
| CMP-49 | `\DeclareDocumentEnvironment{ibglossary}` hoặc gói `glossaries` với style tự viết |
| CMP-53 | `.ist` của `makeindex`: `delim_0 "\ibidxgap "`, `suffix_2p` |
| GR-27 | `\` hoặc `\linebreak` trong dữ liệu |

# PHỤ LỤC D. Phạm vi của phép đối chiếu chống mất dữ liệu
Bản này đã được đối chiếu bằng script với bảy file gốc về: dải ID (`COL`, `GEO`, `CMP`, `MIC`, `CF`, `GR`, `WL`, `VR`, tên `TYP`/`FAM`), mã HEX, và các số thập phân hoặc số từ 3 chữ số. Ở lượt đối chiếu cuối, trước khi thêm mục này, số còn vắng chỉ là cách làm tròn hoặc quy đổi của giá trị đã có hay đã bị thay (`0.39006`, `8.7`, `435`, `733`, `746`, `750.5`).
**Script không kiểm được** câu chữ mô tả hành vi, số 1–2 chữ số, hay việc một số bị đặt sai ngữ cảnh. Khi có nghi ngờ, đối chiếu file gốc ở C.3.

**Hết Master Blueprint.**

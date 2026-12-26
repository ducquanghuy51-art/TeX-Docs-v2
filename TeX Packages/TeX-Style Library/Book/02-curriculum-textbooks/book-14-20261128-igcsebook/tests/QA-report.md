# BÁO CÁO QA: igcsebook v1.0 (M7)

- **Ngày:** 2026-11-28. **Đặc tả:** CHECKPOINT v11. **Profile:** `substitute` (profile `licensed` **chưa được thử**).
- **Báo cáo này không đưa ra "tỷ lệ giống sách mẫu".** Các số dưới đây đếm mục kiểm và ID, không đo độ giống tổng thể.

## 1. Tóm tắt

### 1.1 Bộ test (lần chạy cuối)

| M1 | M2-A | M2-B | M3-A | M3-B | M3-C | M4-A | M4 | M4-C | M5 | M6-A | M6-B | M7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40/40 | 90/90 | 51/51 | 60/60 | 79/79 | 71/71 | 95/95 | 75/75 | 141/141 | 105/105 | 33/33 | 36/36 | 42/42 |

### 1.2 Ma trận truy vết

| Trạng thái | Cả 328 ID | 274 ID yêu cầu dựng (bỏ WL, ER) |
|---|---|---|
| đạt | 192 | 192 |
| đạt một phần | 54 | 54 |
| không đạt | 6 | 6 |
| không kiểm được | 76 | 22 |

**Quy tắc gán:** *đạt* = có mục kiểm tự động đo đúng nội dung của ID trên bản dựng và nằm trong dung sai. *đạt một phần* = chỉ đo được một phần, hoặc dựa trên giả thuyết hay ước lượng. *không đạt* = bản dựng khác đặc tả quá dung sai, hoặc không dựng (kể cả khi do quyết định đã duyệt). *không kiểm được* = không đo được từ bản dựng. Trạng thái do người thi công gán tay theo nội dung từng bộ test; **chưa có người thứ hai rà lại**.

### 1.3 Các mục KHÔNG ĐẠT

| ID | Lý do |
|---|---|
| COL-08 | Token đúng, nhưng bản dựng vẽ phân số bằng COL-01 theo ADR-17 (CF-12): màu này không xuất hiện |
| TYP-CH | Cỡ đúng; chuỗi "Index" +4.20% (> 1%). "Contents" −0.32%, tiêu đề chương +0.38% |
| TYP-OP-TITLE | Cỡ đúng; hai chuỗi hiệu chuẩn −1.21% và +1.21% (> 1%), kéo ngược nhau |
| CMP-38 | Không dựng dòng chữ trên trang trắng: theo quyết định P8, trang đệm để trống |
| MATH-01 | Không chỉnh khoảng quanh toán tử trong công thức ở Syllabus; dùng khoảng của TeX |
| MATH-10 | Dựng bằng glyph font toán, vạch 0.4 (M3-A), không phải path đặc COL-08 như mẫu (ADR-17) |

## 2. Đối chiếu với sách mẫu (replica)

Sách mẫu chỉ được **mở để đo**. Replica dùng **chữ tự đặt**: blueprint III-M7 yêu cầu chép chuỗi chữ của mẫu, nhưng việc đó là sao lại phần lớn nội dung của một sách thương mại nên **không làm**. Vì vậy so ở đây là **phần tử trang** (vị trí, cỡ, màu): tab, folio, đầu trang, đường lề, khối chương, panel, hộp, thẻ, ảnh, trang trí Index.

- **214 phần tử** trên 28 trang: **186 trong dung sai 0.3**, **28 ngoại lệ có lý do**, **0 chưa giải thích**.
- Điểm đầu, cuối đường lề (13 trang) **không phải tiêu chí** (IV.1, Q4): bám theo nội dung.
- Mục lục iii–iv: mọi baseline, sai lệch lớn nhất 0.028bp.

### 2.1 Ngoại lệ

| Mã | Số phần tử | Lý do |
|---|---|---|
| CF-32 | 7 | recto margin rule at 482.00 by decision; the book has 483.50-483.75 |
| CF-29 | 6 | the book's verso index frame is shifted (-0.25, -0.72); standard places used |
| CF-30 | 11 | side block, rule and label made symmetric after the recto pages; recto side block ends at 544.25 (book 544.94) |
| GEO-10 | 1 | first column baseline standardised to 43.3 (book 42.9-43.32) |
| HAND-TITLE | 1 | two-line titles are set by hand in the book: last baselines 85.58-88.87 on 16 openers; CMP-17 records 85.88. Accepted by the user 2026-11-28 |
| PHOTO-T3 | 2 | the T3 photograph is 716.16 high, the class uses 715.44; both feet lie at or beyond the bleed edge 705.82, so nothing visible differs. Accepted by the user 2026-11-28 |

### 2.2 Bảng sai lệch theo trang

| Folio | Phần tử | Trong dung sai | Lớn nhất (trong) | Ngoại lệ (phần tử: sai lệch bp) |
|---|---|---|---|---|
| 2 | 11 | 11 | 0.049 | — |
| 3 | 6 | 6 | 0.070 | — |
| 4 | 9 | 9 | 0.012 | — |
| 5 | 8 | 7 | 0.162 | margin x: 1.75 (CF-32) |
| 6 | 8 | 8 | 0.075 | — |
| 7 | 8 | 7 | 0.162 | margin x: 1.75 (CF-32) |
| 8 | 8 | 8 | 0.075 | — |
| 9 | 8 | 7 | 0.162 | margin x: 1.75 (CF-32) |
| 10 | 8 | 8 | 0.075 | — |
| 11 | 8 | 7 | 0.162 | margin x: 1.75 (CF-32) |
| 12 | 8 | 8 | 0.075 | — |
| 13 | 9 | 8 | 0.011 | margin x: 1.75 (CF-32) |
| 19 | 8 | 7 | 0.162 | margin x: 1.75 (CF-32) |
| 23 | 8 | 7 | 0.162 | margin x: 1.5 (CF-32) |
| 48 | 8 | 8 | 0.075 | — |
| 96 | 7 | 6 | 0.012 | chapter title: 2.0 (HAND-TITLE) |
| 97 | 6 | 6 | 0.162 | — |
| 98 | 6 | 6 | 0.075 | — |
| 99 | 6 | 6 | 0.162 | — |
| 248 | 10 | 9 | 0.010 | photo: 0.72 (PHOTO-T3) |
| 249 | 6 | 5 | 0.010 | photo: 0.72 (PHOTO-T3) |
| 438 | 10 | 10 | 0.049 | — |
| 439 | 6 | 6 | 0.070 | — |
| 544 | 6 | 1 | 0.000 | folio: 0.72 (CF-29), side block: 0.68 (CF-30), side label: 2.49 (CF-30), side rule: 2.49 (CF-30), tab: 0.73 (CF-29) |
| 545 | 7 | 6 | 0.010 | side block: 0.68 (CF-30) |
| 546 | 7 | 2 | 0.012 | folio: 0.72 (CF-29), side block: 0.68 (CF-30), side label: 2.49 (CF-30), side rule: 2.49 (CF-30), tab: 0.73 (CF-29) |
| 547 | 7 | 6 | 0.030 | side block: 0.68 (CF-30) |
| 548 | 7 | 1 | 0.000 | column top: 0.39 (GEO-10), folio: 0.72 (CF-29), side block: 0.68 (CF-30), side label: 2.49 (CF-30), side rule: 2.49 (CF-30), tab: 0.73 (CF-29) |

### 2.3 Chưa đối chiếu

| Mục của IV.1 | Tình trạng |
|---|---|
| Điểm ngắt dòng | **Không kiểm được:** replica dùng chữ tự đặt. Với profile substitute đây vốn chỉ để báo cáo |
| Nhịp dòng 4–12 trên chính trang mẫu | Không so từng trang; nhịp được đo trên trang test (M3, M4) |
| Bộ đếm Exercise 1.1–1.11 như trang 4–12 | Không dựng lại chuỗi của mẫu; bộ đếm kiểm ở M4-A, M4 |
| Hộp, viền, bóng folio 6, 11, 12; bảng, hình 6–7, 9–12 | Đo trên trang test (M4-A, M4), không chồng lên trang mẫu |
| Toán 4, 5, 8–11 ở 600dpi | **Không làm**; vạch, trục đo bằng vector ở M3-A; dấu căn chưa đánh giá bằng mắt |
| Callouts folio 112 | **Không dựng replica**; nét và đầu mũi tên đo ở M4-C |
| Folio 549 | Replica Index chỉ ra 5 trang (544–548) |
| Ảnh chồng 300dpi | Đã xuất cho 28 trang replica bằng `visual_diff.py` vào thư mục **ngoài dự án** (ảnh chứa trang mẫu). **Chưa xem lại từng ảnh bằng mắt** |

`visual_diff.py` ghép chữ theo chuỗi giống hệt, nên với chữ tự đặt chỉ phần số liệu hình vẽ và ảnh chồng của nó có ý nghĩa; bảng 2.2 lấy từ `replica_compare.py`.

## 3. Phát hiện về đặc tả trong M7

- **Tiêu đề hai dòng đặt tay.** Đo 9 trang mở investigation và 7 trang mở chương có tiêu đề hai dòng: baseline dòng cuối 85.58–88.87. CHECKPOINT (CMP-17, GEO-07) ghi 85.88 như một quy tắc; số đó chỉ đúng ở 6/16 trang. **Không đổi mã.**
- **Ảnh nền Topic 3** cao 716.16, khác 715.44 của Topic 1; class không có khoá chiều cao. Phần khác nằm ngoài vùng cắt.
- **Ba chuỗi hiệu chuẩn không đạt 1%:** "Index" +4.20% (TYP-CH); hai chuỗi tiêu đề panel −1.21% và +1.21% (TYP-OP-TITLE). Hai chuỗi panel đã được khai từ M1 nhưng chưa được nêu trong các báo cáo sau đó.

## 4. Lỗi sửa trong M7 (mỗi lỗi có mục kiểm tái hiện)

| Lỗi | Sửa | Kiểm ở |
|---|---|---|
| `links=true`: bookmark gần như phẳng, kèm cảnh báo của hyperref | Khai cấp bookmark trong `igm-compat.sty` | M7 test 2 |
| Topic thứ 10 báo lỗi khó hiểu "Undefined color igmTopicT10" | Lỗi riêng trong `igm-chapter.sty` | M7 lỗi tham số |
| Gói xung đột (II.2) không có thông báo; `amssymb` dừng với lỗi không rõ | Hook trong `igm-compat.sty` | M7 gói |
| Đổi lề trong preamble không có thông báo | So độ dài lúc bắt đầu tài liệu (`igm-compat.sty`) | M7 gói |

Thay đổi khác: số phiên bản class thành 1.0; thêm `README.md`. Không thêm lệnh công khai nào.

## 5. Definition of Done (IV.2)

| # | Điều kiện | Kết quả |
|---|---|---|
| 1 | Mọi test biên dịch sạch | **Đạt** với danh sách cảnh báo cho phép của từng bộ (cảnh báo chủ đích và 2 cảnh báo của unicode-math) |
| 2 | lint 0 vi phạm | **Đạt** (8 dòng được miễn có ghi lý do) |
| 3 | Mỗi ID có trạng thái | **Đạt** (phụ lục) |
| 4 | Dung sai III.0 đạt, hoặc ngoại lệ **được bạn chấp nhận** | **Đạt nhờ chấp nhận ngoại lệ.** CF-29, CF-30, CF-32, GEO-10 và màu phân số (CF-12, ADR-17) nằm trong quyết định đã có; HAND-TITLE, PHOTO-T3 và ba chuỗi hiệu chuẩn **được bạn chấp nhận ngày 2026-11-28** (mục 5.1) |
| 5 | Layout giả thuyết có cảnh báo hoặc ghi trong README | **Đạt** (README mục 5); danh sách do người thi công lập |
| 6 | Không tài sản trích từ PDF mẫu | **Đạt** (không có ảnh, PDF, font ngoài 3 ảnh tự tạo). Test và token có chứa vài chuỗi ngắn của sách dùng làm chuỗi hiệu chuẩn, nhãn cố định và mục con nhóm "angles" |
| 7 | README | **Đạt** |

**Kết luận: Definition of Done đạt (2026-11-28).** Điều này **không** có nghĩa là mọi ID đều đạt: các mục ở 1.3 vẫn "không đạt".

### 5.1 Ngoại lệ được chấp nhận ngày 2026-11-28

| Nhóm | Nội dung | Mức lệch |
|---|---|---|
| HAND-TITLE | Tiêu đề hai dòng ở trang mở investigation folio 96; sách đặt tay (85.58–88.87) | 2.00bp |
| PHOTO-T3 | Chiều cao ảnh nền Topic 3, folio 248–249; phần khác ở ngoài vùng cắt | 0.72bp |
| Hiệu chuẩn chữ | "Index" (TYP-CH); hai chuỗi tiêu đề panel (TYP-OP-TITLE) | +4.20%; −1.21%, +1.21% |

Chấp nhận ngoại lệ **không đổi trạng thái ID**: TYP-CH và TYP-OP-TITLE vẫn ghi "không đạt" vì bản dựng không đạt mục tiêu 1%.
**MATH-01** (khoảng quanh toán tử trong Syllabus) là phần chưa dựng, không phải ngoại lệ dung sai và **không** nằm trong ba nhóm trên.

## Phụ lục: trạng thái từng ID

| ID | Nội dung (rút gọn) | Trạng thái | Bằng chứng hoặc lý do |
|---|---|---|---|
| GEO-01 | Trim 189 × 246mm (535.75 × 697.32); bleed 3mm (8.50). Dấu cắ | đạt | M2-A; M7: TrimBox, BleedBox ở bản in |
| GEO-02 | `twoside`; inner 56.00, outer 59.75, textwidth 420 (148.17mm | đạt | M2-A; M7 replica |
| GEO-03 | Cột TOC: X0 = 0; X-TL mép phải 90; X-TT 102; X-C 108; X-CT 1 | đạt | M6-A: cột và baseline; M7: iii–iv so với mẫu |
| GEO-04 | TOC: tiêu đề 57.73; dòng đầu 100.73 (mở) / 85.63 (tiếp); hea | đạt | M6-A: cột và baseline; M7: iii–iv so với mẫu |
| GEO-05 | Trang đôi mở Topic: panel trên trang chẵn, đỉnh 76.5; Syllab | đạt | M5; M7 replica 2–3, 248–249, 438–439: panel, đỉnh/đáy Syllabus, cạnh neo của thẻ |
| GEO-06 | Thân chương, cả hai loại trang: cột lề L → L+96 (luôn bên tr | đạt | M3-A: cột thân L+108, hai parity |
| GEO-07 | Mở chương: số và dòng cuối tiêu đề baseline 85.88; mục đầu 1 | đạt một phần | M3-B đo 85.88 / 140.93; M7: khối và số khớp folio 4, 13, 96. Baseline tiêu đề hai dòng trong sách đặt tay (85.58–88.87), không phải luôn 85.88 |
| GEO-08 | Thân chương: khung 74.0 → 645.0 (ES). Baseline đầu: 81.15 (1 | đạt một phần | Baseline đầu trang đo ở M3-B, M4-A. Khung 74–645 là ES; 8.4% trang sách tràn quá 645.2 bằng chỉnh tay, class không làm |
| GEO-09 | Index: 3 cột tại L+0, L+144, L+288; rộng 132, khe 12 | đạt | M6-B; M7 replica Index (đỉnh cột chuẩn hoá 43.3) |
| GEO-10 | Index: trang tiếp baseline đầu 43.3 (9bp) hoặc 46.25 (13bp), | đạt | M6-B; M7 replica Index (đỉnh cột chuẩn hoá 43.3) |
| M0-BLEED | Ảnh nền trang đôi: clip trim + 3mm trên, dưới, ngoài; gáy kh | đạt một phần | Chỉ kiểm một lần ngoài bộ test (M5: bản in, bốn phía); không bộ test nào đo vùng cắt |
| M0-GROUP | Page group DeviceCMYK có ở các trang P2, P3, P5 và folio 6,  | đạt | M2-A: đúng một page group DeviceCMYK khi pagegroup=cmyk (mặc định none) |
| RHY-01 | TOC, cơ sở 13: mục đầu sách→TOPIC 21; TOPIC→con 16; con→con  | đạt | M6-A sai lệch 0.000; M7 so trực tiếp với hai trang mẫu (≤ 0.028) |
| RHY-02 | Panel (y): TOPIC 132.35; kẻ 145.35; tên 196.35; kẻ 223.35; " | đạt | M5; M7 replica: baseline panel, gồm Topic 7 hai dòng |
| RHY-03 | Syllabus: đỉnh path→"Syllabus" 11.0; →kẻ 14.49; kẻ→mã đầu 11 | đạt | M5 |
| RHY-04 | Thẻ lịch sử: đỉnh→tiêu đề 12.87; →thân 13; leading 10; đoạn  | đạt | M5 |
| RHY-05 | Thân: 12; đoạn 18; trước tiêu đề mục 26; sau 16; trước và sa | đạt | M3-A, M3-B: 12 / 18 / 26 / 16 / 24 + 18 |
| RHY-06 | Exercise: trước 23.0 (có 22.67, 25.83, 28.34 sau dòng phân s | đạt một phần | M4-A đo trước 23, câu 17. Khoảng sau Exercise trong mẫu dao động; 20.5 chỉ một mẫu |
| RHY-07 | Worked example: trước thanh 18 (sau hình ≈16.8); tâm thanh→d | đạt | M4: 18, 26.5, 21, 8.3, 25.3 |
| RHY-08 | Assessment: tiêu đề→câu 1 22.0; leading 11; câu ≈17; hàng ý  | đạt một phần | M4 đo trong hộp; khoảng trước, sau hộp là ES / H (DV-13) |
| RHY-09 | Index: 11.0; trước chữ cái đầu nhóm 21; sau 14 | đạt | M6-B: 11 / 21 / 14 |
| RHY-10 | Nhịp trong investigation (mục, câu hỏi, tiêu đề bước) | đạt một phần | M3-C; khoảng quanh tiêu đề bước ES |
| COL-01 | ink — `#000000` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-02 | paper — `#FFFFFF` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-03 | neutralGrey — `#6F7070` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-04 | sylAccent — `#EE6300` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-05 | sylPaper — `#FFFDE1` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-06 | histInk — `#004E9E` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-07 | marginCore — `#008BD1` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-08 | mathObjInk — `#12120D` | không đạt | Token đúng, nhưng bản dựng vẽ phân số bằng COL-01 theo ADR-17 (CF-12): màu này không xuất hiện |
| COL-09 | exPurple — `#4F4193` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-10 | weBlue — `#6C99CE` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-11 | weIcon — `#B4007E` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-12 | saRed — `#E7000E` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-13 | saGold — `#FCC45A` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-14 | tblDot — `#00A1E5` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-15 | tblCream — `#FFFEEB` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-16 | tblHead — `#DCF1FC` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-17 | cặp màu hình — 8 cặp viền/nền | đạt một phần | 16 giá trị đúng; 8/16 xuất hiện trong các bản dựng (hình thật là file ảnh) |
| COL-18 | marginExt — `#A34894` | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-T1 | 1 Number | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-T2 | 2 Algebra and graphs | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-T3 | 3 Coordinate geometry | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-T4 | 4 Geometry | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-T5 | 5 Mensuration | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-T6 | 6 Trigonometry | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-T7 | 7 Vectors and transformations | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-T8 | 8 Probability | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| COL-T9 | 9 Statistics | đạt | M7: giá trị khớp bảng CHECKPOINT và có trong PDF đã dựng |
| GRD-01 | Gradient assessment, 11 mốc | đạt | M1: 11 mốc, hai đầu phẳng; M4: viền và thanh assessment |
| TYP-BODY | Times Ten Roman 10/12; `parindent` 0; `parskip` 6; ragged ri | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi +0.08% / −0.08% (M1/M6). Mặt chữ thay thế |
| TYP-BULLET | DIN Black 11 `•` — Dấu đầu dòng | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-CALLOUT | ZemkeHand ITC Std 12, leading 13 — Callouts | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-CAP | DIN Regular Italic 9/11 — Caption chân dung | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-CH | DIN Light 27 — "Contents", "Index", tiêu đề chương | không đạt | Cỡ đúng; chuỗi "Index" +4.20% (> 1%). "Contents" −0.32%, tiêu đề chương +0.38% |
| TYP-CH-NUM | DIN Bold 60 — Số chương | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-EX-BODY | Times Ten 9.5/11 — Bài tập, assessment | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-EX-LABEL | DIN Regular Italic 12 — "Exercise c.k" | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi trong 1% (M1/M6). Mặt chữ thay thế |
| TYP-EX-NUM | DIN Bold 9.5 — Số câu, chữ ý | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-INV-NUM | DIN Bold 11 — số câu, chữ ý trong investigation | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-FIG | DIN Regular 9/11; nhãn hình lề Frutiger Light 8 — Hình | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-FOLIO | DIN Medium 8 — Folio | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-HIS-BODY | Courier Std 8.5/10 (Oblique cho tên sách), trk −20 — Thân th | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi +0.15% (M1/M6). Mặt chữ thay thế |
| TYP-HIS-HEAD | Courier Std Bold 16 — Tiêu đề thẻ | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-HIS-SC | CourierStd-SC700 5.95 — Small caps giả | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-IDX-ENTRY | DIN Regular 9/11; khoảng trắng 2.241 — Mục Index | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi trong 1% (M1/M6). Mặt chữ thay thế |
| TYP-IDX-LETTER | DIN Regular 13 — Chữ cái đầu nhóm | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi trong 1% (M1/M6). Mặt chữ thay thế |
| TYP-IDX-SIDE | DIN Regular Italic 10, xoay — "Index" bên mép | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-IDX-XREF | DIN Regular Italic 9 — *see also* | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-KEY | Times Ten Bold 10 — Thuật ngữ | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-MATH | Biến: Times Ten Italic. Toán tử: Symbol. Phân số: Times Ten  | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-OP-CHLABEL | DIN Bold 11/16 — Nhãn chương trên panel | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-OP-CHTITLE | DIN Medium 11/16 — Tên chương và mã trên panel | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-OP-HEAD | DIN Bold 18 — "Contents" trên panel | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi +0.35% (M1/M6). Mặt chữ thay thế |
| TYP-OP-TITLE | DIN Bold 36 — `TOPIC n`, tên Topic trên panel | không đạt | Cỡ đúng; hai chuỗi hiệu chuẩn −1.21% và +1.21% (> 1%), kéo ngược nhau |
| TYP-RH-R | DIN Regular Italic 10 — Head thân, trang lẻ | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-RH-V | DIN Black 10, hoa — Head thân, trang chẵn | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi trong 1% (M1/M6). Mặt chữ thay thế |
| TYP-RUNHEAD | DIN Black 10, hoa — Head "CONTENTS" | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi trong 1% (M1/M6). Mặt chữ thay thế |
| TYP-SA-TITLE | DIN Bold 14 — Tiêu đề assessment | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi trong 1% (M1/M6). Mặt chữ thay thế |
| TYP-SEC | DIN Regular 16 — Tiêu đề mục | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi trong 1% (M1/M6). Mặt chữ thay thế |
| TYP-SUMMARY | Times Ten Italic 10 — "In summary:" | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-SYL-BODY | Times Ten 8.5/10, trk −20; co cục bộ −35, −55, −75 — Syllabu | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi 0.00% (M1/M6). Mặt chữ thay thế |
| TYP-SYL-CODE | DIN Bold 8.5, trk −20 — Mã `E1.x` | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-SYL-HEAD | DIN Bold 9 — "Syllabus" | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-TBL | Dữ liệu Times Ten 9; đầu cột DIN Bold 9; biến Times Ten Bold | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-TOC-CLABEL | DIN Bold 11 — `Chapter n`, `Topic n` | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi trong 1% (M1/M6). Mặt chữ thay thế |
| TYP-TOC-CTITLE | Officina Sans Book 11 — Tên chương và số trang | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi trong 1% (M1/M6). Mặt chữ thay thế |
| TYP-TOC-FRONT | Officina Sans Bold 11 — Mục đầu sách và số; chữ "Index" | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-TOC-TITLE | Bí danh của TYP-CH (ER-06) | đạt | Bí danh của TYP-CH (ER-06); "Contents" −0.32% |
| TYP-TOC-TLABEL | DIN Bold 14 — `TOPIC n` | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi DIN 14 trong 1% (M1/M6). Mặt chữ thay thế |
| TYP-TOC-TTITLE | DIN Regular 14 — Tên Topic và số trang | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi trong 1% (M1/M6). Mặt chữ thay thế |
| TYP-WE-BODY | Times Ten 9/11 — Thân Worked example | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-WE-LETTER | DIN Bold 9 — a, b, c | đạt một phần | Cỡ, leading, tracking khớp (M7); không có chuỗi hiệu chuẩn bề rộng |
| TYP-WE-TITLE | DIN Medium 14 — Tiêu đề Worked example | đạt | Cỡ, leading, tracking khớp (M7); bề rộng chuỗi trong 1% (M1/M6). Mặt chữ thay thế |
| STR-01 | Đường chấm running head (TOC, thân) | đạt | M1: số chấm, bước, màu; bộ thành phần và M7 replica |
| STR-02 | Hai đường panel Topic | đạt | M1: số chấm, bước, màu; bộ thành phần và M7 replica |
| STR-03 | Dưới "Syllabus" | đạt | M1: số chấm, bước, màu; bộ thành phần và M7 replica |
| STR-04 | Viền Syllabus (liền) | đạt | M5: nét viền Syllabus lùi 0.5 |
| STR-05 | Đường chấm lề chương | đạt | M1: số chấm, bước, màu; bộ thành phần và M7 replica |
| STR-06 | Gạch nhãn Exercise | đạt | M4-A |
| STR-07 | Viền bảng: trắng liền 1 + chấm 1 | đạt | M4-A |
| STR-08 | Thanh đầu Worked example (liền) | đạt | M4 |
| STR-09 | Thanh cuối Worked example (liền) | đạt | M4 |
| STR-10 | Viền assessment | đạt | M4 |
| STR-11 | Thanh tiêu đề assessment | đạt | M4 |
| STR-12 | Đường chấm bên Index | đạt | M1: số chấm, bước, màu; bộ thành phần và M7 replica |
| SHP-01 | Tab folio | đạt | M2-A; M7 replica |
| SHP-02 | Vát 8mm | đạt | M1, M3-B, M5 |
| SHP-03 | Vát 12 | đạt | M4, M5 (gồm biến thể 12 × 8.77) |
| SHP-04 | Hình tròn icon | đạt | M4 |
| SHP-05 | Vát nhỏ | đạt | M2-A; M7 replica Index |
| SHD-01 | Panel Topic: 40%, lệch +5.7, +5.65 | đạt | M1: độ rộng 10–90% và vị trí mép (đo trên ảnh render bản dựng). Độ lệch gốc là ES; Multiply thay bằng chồng lớp đen |
| SHD-02 | Thẻ lịch sử: 46%, lệch +1.9, +2.2 | đạt | M1: độ rộng 10–90% và vị trí mép (đo trên ảnh render bản dựng). Độ lệch gốc là ES; Multiply thay bằng chồng lớp đen |
| SHD-03 | Khối số chương: 40%, lệch +4.0, +4.0 | đạt | M1: độ rộng 10–90% và vị trí mép (đo trên ảnh render bản dựng). Độ lệch gốc là ES; Multiply thay bằng chồng lớp đen |
| SHD-04 | Icon: 30% (+75% ở "?"); lệch và nhoè đo ở M4-B | đạt một phần | M4: bóng đĩa khớp ảnh mẫu; mảng tối trong đĩa "?" và phần +75% chưa dựng (DV-11) |
| SHD-05 | Khối bên Index, trang chẵn: 40%, lệch +1.4, +1.4 | đạt | M1: độ rộng 10–90% và vị trí mép (đo trên ảnh render bản dựng). Độ lệch gốc là ES; Multiply thay bằng chồng lớp đen |
| SHD-06 | Khối bên Index, trang lẻ: 40%, lệch −1.4, +1.4 | đạt | M1: độ rộng 10–90% và vị trí mép (đo trên ảnh render bản dựng). Độ lệch gốc là ES; Multiply thay bằng chồng lớp đen |
| CMP-01 | Tiêu đề lớn không đánh số | đạt | M3-B, M6-A, M6-B (vị trí chữ bên dưới tiêu đề đầu sách là giả thuyết, có cảnh báo) |
| CMP-02 | TOC: mục đầu sách | đạt | M6-A |
| CMP-03 | TOC: mục Topic | đạt | M6-A |
| CMP-04 | TOC: mục chương | đạt | M6-A |
| CMP-05 | TOC: investigation | đạt | M6-A |
| CMP-06 | TOC: Index | đạt | M6-A |
| CMP-07 | Head trang chẵn | đạt | M2-A; M7 replica 5–12, 19, 23, 48, 97–99 |
| CMP-07R | Head trang lẻ | đạt | M2-A; M7 replica 5–12, 19, 23, 48, 97–99 |
| CMP-08 | Tab folio chẵn | đạt | M2-A; M7 replica (trang Index chẵn: CF-29) |
| CMP-08R | Tab folio lẻ | đạt | M2-A; M7 replica (trang Index chẵn: CF-29) |
| CMP-09 | Trang đôi mở Topic | đạt | M5: thứ tự lớp, không head, có folio |
| CMP-10 | Panel Topic | đạt một phần | M5, M7: 8/9 panel dựng theo số đo; panel Topic 9 chưa dựng theo CMP-10 (DV-23) |
| CMP-11 | Ảnh nền trang đôi | đạt một phần | Độ mờ, vị trí, gáy: M5, M7. Ảnh Topic 3 cao 716.16, class dùng 715.44 (khác 0.72 ngoài vùng cắt). Test dùng ảnh giữ chỗ |
| CMP-12 | Syllabus | đạt | M5; M7 replica |
| CMP-13 | Thẻ lịch sử (đủ 9 Topic) | đạt | M5; M7 replica |
| CMP-14 | Chân dung và caption | đạt | M5; M7 replica |
| CMP-15 | Trang mở chương | đạt | M3-B; M7 replica folio 4, 13, 96 |
| CMP-16 | Khối số chương (không lật gương) | đạt | M3-B; M7 replica folio 4, 13, 96 |
| CMP-17 | Tiêu đề chương | đạt một phần | Một và hai dòng đúng theo số ghi trong CHECKPOINT; sách đặt tay (85.58–88.87); ba dòng không có mẫu, có cảnh báo |
| CMP-18 | Tiêu đề mục | đạt | M3-B |
| CMP-19 | Đường lề phân loại nội dung | đạt | M2-B (điểm ngắt theo Q1); M7 replica: màu và số đoạn đúng ở 5–13, 19, 23, 48. Thứ tự Core/Extended ở 19, 23, 48 do soạn tay |
| CMP-20 | Thuật ngữ in đậm | đạt một phần | \keyterm in đậm; không bộ nào đo riêng mặt chữ đậm trên trang |
| CMP-21 | Nhãn Exercise | đạt | M4-A |
| CMP-22 | Câu và lưới ý | đạt | M4-A |
| CMP-23 | Worked example(s) | đạt | M4 (mũi tên và dấu "?" vẽ lại theo khung đo) |
| CMP-24 | Student assessment `n` (reset theo chương, 1–4) | đạt | M4 (mũi tên và dấu "?" vẽ lại theo khung đo) |
| CMP-25 | Bảng viền chấm | đạt | M4-A |
| CMP-26 | Bullet | đạt | M3-A |
| CMP-27 | Hình lề | đạt một phần | M5: vị trí ngang đúng; vị trí dọc trong sách không có quy tắc, mặc định là ES (DV-21) |
| CMP-28 | Hình trong thân, trong câu, đồ thị | đạt một phần | M5: lưới 2 cột; các khoảng cách là H (DV-22); đồ thị dùng file hình, không dựng công cụ vẽ |
| CMP-29 | Dòng dẫn nghiêng | đạt | M3-A |
| CMP-30 | Khối bên Index | đạt | M2-A; M7 replica 544–548 (trang chẵn theo CF-30) |
| CMP-31 | Nhãn xoay "Index" | đạt | M2-A; M7 replica 544–548 (trang chẵn theo CF-30) |
| CMP-32 | Đường chấm bên Index | đạt | M2-A; M7 replica 544–548 (trang chẵn theo CF-30) |
| CMP-33 | Mục Index | đạt | M6-B (giữ chữ cái cùng mục đầu là H) |
| CMP-34 | Chữ cái đầu nhóm | đạt | M6-B (giữ chữ cái cùng mục đầu là H) |
| CMP-35 | *see also* | đạt | M6-B (giữ chữ cái cùng mục đầu là H) |
| CMP-36 | Callouts: đầu mũi tên và kiểu đường cố định, vị trí đặt tay | đạt | M4-C: nét, đầu mũi tên, đường cong; vị trí là mặc định tự chọn |
| CMP-37 | Investigation và ICT | đạt một phần | M3-C; chữ "TOPIC" dọc giả lập bằng font thay thế; tiêu đề hai dòng trong sách đặt tay |
| CMP-38 | Trang trắng | không đạt | Không dựng dòng chữ trên trang trắng: theo quyết định P8, trang đệm để trống |
| MATH-01 | Quanh toán tử và quan hệ: khoảng trắng chữ (≈2.13 trong Syll | không đạt | Không chỉnh khoảng quanh toán tử trong công thức ở Syllabus; dùng khoảng của TeX |
| MATH-02 | Nhóm định nghĩa tập hợp căn theo `=` (x ≈ L+25.4 trong Sylla | không kiểm được | Soạn được bằng lệnh toán chuẩn (aligned, \left..\right); không bộ nào đo |
| MATH-03 | `{x: x is …}`; thân bài `{0, 1, 2, …}` có khoảng sau phẩy; t | không kiểm được | Quy ước viết nội dung, do người soạn |
| MATH-04 | Chỉ số trên 5.7 trong chữ 8.5 (0.67×); nâng ≈2.7–2.8 | đạt | M5: cỡ 5.7; nâng 2.75 (chữ), 3.06 (công thức, trong 0.3) |
| MATH-05 | Trong thẻ lịch sử: biến Times Italic, toán tử Symbol, `sin`, | đạt | M5: cỡ 5.7; nâng 2.75 (chữ), 3.06 (công thức, trong 0.3) |
| MATH-06 | Phân số nhỏ: chữ số 8; vạch 0.375; vạch rộng hơn chuỗi ≈0.4; | đạt | M3-A |
| MATH-06b | Có thêm vạch 0.22 (và một vạch 0.19); điều kiện dùng chưa rõ | đạt một phần | Vạch 0.22 có khoá thin (M3-A); điều kiện dùng chưa xác định (WL-34) |
| MATH-07 | Hàng đẳng thức: thụt 18 so với cột thân; không căn giữa, khô | đạt | M3-A: hàng đẳng thức thụt 18 |
| MATH-08 | ℕ ℤ ℚ (và ℝ) kiểu nét rỗng, Mathematical Pi Six; rộng ℕ 7.78 | đạt một phần | Tập số nét rỗng từ STIX; bề rộng chưa so với mẫu |
| MATH-09 | Chấm tuần hoàn: "." cỡ 10, cao 8.66; có dạng hai chấm | đạt một phần | Dựng được (\recur); không có mục kiểm đo vị trí chấm trên trang |
| MATH-10 | Dấu căn là path đặc COL-08 (đơn ≈11.4–12.2 × 8.1–8.3); có că | không đạt | Dựng bằng glyph font toán, vạch 0.4 (M3-A), không phải path đặc COL-08 như mẫu (ADR-17) |
| MATH-11 | Phân số lồng 3 tầng | đạt | M3-A: phân số lồng; aligned leading 12 thẳng cột "=" |
| MATH-12 | Ngoặc lớn quanh căn hoặc phân số, cỡ 11.45–11.75, mũ ngoài n | không kiểm được | Soạn được bằng lệnh toán chuẩn (aligned, \left..\right); không bộ nào đo |
| MATH-13 | Đẳng thức nhiều dòng căn theo `=`, leading 12, không đánh số | đạt | M3-A: phân số lồng; aligned leading 12 thẳng cột "=" |
| MIC-01 | Có chữ ghép fi (đã thấy ở Officina) | đạt | M1: chữ ghép fi |
| MIC-02 | Tên mục viết kiểu câu | không kiểm được | Quy ước biên tập nội dung; class không sinh ra chữ này |
| MIC-03 | Không dấu phẩy Oxford (mẫu TOC) | không kiểm được | Quy ước biên tập nội dung; class không sinh ra chữ này |
| MIC-04 | TOC: không dấu câu sau nhãn, tên, số trang | đạt | M6-A: không thêm dấu câu |
| MIC-05 | Số thẳng hàng, bề rộng đều: 5.50 (Officina 11), 7.31 (DIN 14 | đạt | M1 |
| MIC-06 | `TOPIC`, `CONTENTS` viết hoa, không giãn chủ đích | đạt | M2-A, M6-A: viết hoa tại head và nhãn |
| MIC-07 | Khoảng trắng Officina Book 11 = 3.256 | đạt | M1 |
| MIC-08 | Chính tả Anh-Anh. P1 ghi H; các phần sau có "Recognise", "ce | không kiểm được | Quy ước biên tập nội dung; class không sinh ra chữ này |
| MIC-09 | Nháy đơn ‘ ’; dấu câu nằm ngoài nháy | không kiểm được | Quy ước biên tập nội dung; class không sinh ra chữ này |
| MIC-10 | `…` là một glyph | không kiểm được | Quy ước biên tập nội dung; class không sinh ra chữ này |
| MIC-11 | Số + khoảng mảnh U+2009 (≈1.2) + `°C` | đạt một phần | Có lệnh (\degreesC, \IgmMinus, \IgmThinSpace); bề rộng khoảng mảnh là ES, không có mục kiểm đo |
| MIC-12 | Dấu trừ toán học; tiền âm `−$200` | đạt một phần | Có lệnh (\degreesC, \IgmMinus, \IgmThinSpace); bề rộng khoảng mảnh là ES, không có mục kiểm đo |
| MIC-13 | Dấu thập phân là chấm; `p.m.`, `e.g.` | không kiểm được | Quy ước biên tập nội dung; class không sinh ra chữ này |
| MIC-14 | U+2009 cho nhóm số, giờ, đơn vị | đạt một phần | Có lệnh (\degreesC, \IgmMinus, \IgmThinSpace); bề rộng khoảng mảnh là ES, không có mục kiểm đo |
| MIC-15 | Chỉ số trên không đổi leading | không kiểm được | Không có mục kiểm riêng về leading khi có chỉ số trên |
| MIC-16 | Khoảng trang rút gọn: `127–8`; hàng 10–19 giữ 2 chữ số: `13–` | đạt | M6-B; đối chiếu thứ tự trên 6 trang mẫu: mục chính lệch 1/385 cặp (lỗi chính tả của sách) |
| MIC-17 | Index: 3 khoảng trắng giữa thuật ngữ và số trang | đạt | M6-B; đối chiếu thứ tự trên 6 trang mẫu: mục chính lệch 1/385 cặp (lỗi chính tả của sách) |
| MIC-18 | Xếp theo từng chữ cái, bỏ khoảng trắng, gạch nối, hoa thường | đạt | M6-B; đối chiếu thứ tự trên 6 trang mẫu: mục chính lệch 1/385 cặp (lỗi chính tả của sách) |
| MIC-19 | Mục con xếp bỏ qua giới từ, mạo từ đầu | đạt một phần | 243/243 cặp mẫu, nhưng danh sách từ rút ra từ chính dữ liệu đó (WL-35) |
| MIC-20 | Biến nghiêng trong Index | đạt một phần | Toán và ký hiệu đi qua được trong mục Index (M6-B); là cách soạn, không đo kiểu chữ |
| MIC-21 | Ký hiệu trong ngoặc: (∅) (∩) (∪) (π) | đạt một phần | Toán và ký hiệu đi qua được trong mục Index (M6-B); là cách soạn, không đo kiểu chữ |
| MIC-22 | En dash cho cặp quan hệ; gạch nối cho từ ghép | không kiểm được | Quy ước biên tập nội dung; class không sinh ra chữ này |
| MIC-23 | Tên người `Họ, Tên` | không kiểm được | Quy ước biên tập nội dung; class không sinh ra chữ này |
| HR-01 | Topic bắt đầu ở trang chẵn | đạt | M5; M7 sách tổng hợp |
| HR-02 | Mở Topic chiếm trang đôi; chương đầu = trang Topic + 2 | đạt | M5; M7 sách tổng hợp |
| HR-03 | Chương không `openright` | đạt | M3-B: chương mở ở cả hai parity |
| HR-04 | Từ investigation đến Topic kế: 2–4 trang | không kiểm được | Quan sát về nội dung hoặc cách dàn tay của sách; không phải hành vi của class (HR-17: chỉnh tay chỉ đặt trong replica) |
| HR-05 | Mở TOC bỏ cả folio | đạt | M6-A |
| HR-06 | Số trang mục đầu sách xám đậm; số trang Index đen thường | đạt | M6-A |
| HR-07 | Trước dòng Index trong TOC: 19 | đạt | M6-A |
| HR-08 | Ký tự ẩn trong file mẫu: không tái tạo. Glyph 60bp ở TOC là  | không kiểm được | Yêu cầu không tái tạo ký tự ẩn: không có mục kiểm riêng |
| HR-09 | Trang đôi Topic: chẵn mang định danh, lẻ mang nội dung đọc | đạt | M5 |
| HR-10 | Syllabus dài bắt đầu ở đáy trang chẵn; ngắn nằm trọn ở trang | đạt một phần | Hai bố cục đều dựng được (M5); chọn bố cục nào do người soạn, ngưỡng là H |
| HR-11 | Khối nội dung theo khung chữ; chỉ ảnh nền và khối trang trí  | đạt | M5: khối trong khung chữ |
| HR-12 | Đỉnh panel và đỉnh Syllabus trang lẻ = 76.5 | đạt | M5 |
| HR-13 | Mở Topic, mở chương: có folio, không head | đạt | M5 |
| HR-14 | Cột lề luôn trái; đường lề và tab lật theo mép ngoài | đạt | M2-A, M2-B; M7 replica |
| HR-15 | Hộp bài tập dùng màu chức năng cố định | đạt | M4 |
| HR-16 | Chương kết bằng 1–4 Student assessment | không kiểm được | Quy ước cấu trúc nội dung chương |
| HR-17 | Dàn trang có chỉnh tay theo trang | không kiểm được | Quan sát về nội dung hoặc cách dàn tay của sách; không phải hành vi của class (HR-17: chỉnh tay chỉ đặt trong replica) |
| HR-18 | Cột Index không mở bằng dòng gãy | đạt | M6-B (trang cuối: chân ba cột chênh 22) |
| HR-19 | Cột Index được mở bằng mục con, không lặp mục chính | đạt | M6-B (trang cuối: chân ba cột chênh 22) |
| HR-20 | Trang cuối Index: cột cân gần đúng | đạt | M6-B (trang cuối: chân ba cột chênh 22) |
| HR-21 | Đáy cột Index trang đầy không bắt buộc thẳng | đạt | M6-B (trang cuối: chân ba cột chênh 22) |
| HR-22 | Cả 9 Topic có thẻ lịch sử ở trang Topic + 1 | không kiểm được | Quan sát về nội dung hoặc cách dàn tay của sách; không phải hành vi của class (HR-17: chỉnh tay chỉ đặt trong replica) |
| HR-23 | Index không có running head | đạt | M2-A, M6-B |
| HR-24 | Màu đường lề mã hoá phạm vi chương trình, có thể đổi giữa tr | đạt | M2-B |
| HR-25 | Mỗi Topic kết thúc bằng một phần investigation dùng khuôn mở | đạt | M3-C (khuôn investigation); việc mỗi Topic có một phần là nội dung |
| HR-26 | Mép chấm đầu, cuối của đoạn đường lề trùng đỉnh, đáy mực của | đạt | M2-B |
| HR-27 | Mỗi khối lời Callout có đúng một đường dẫn | đạt | M4-C |
| GR-01 | Tiếng Anh; tiêu đề và tên mục viết sentence case | không kiểm được | Ngôn ngữ và kiểu viết hoa là nội dung |
| GR-02 | Đặc tả và LaTeX dùng `bp`; khổ giấy ghi mm | đạt | lint_ssot: không có pt |
| GR-03 | Chỉ LuaLaTeX, `fontspec`; XeLaTeX báo lỗi khi nạp class | đạt | M1: XeLaTeX bị từ chối |
| GR-04 | Phân cấp Topic (1–9) → Chapter (1–37 liên tục) → mục không s | đạt | M6-A (chương 1–37 liên tục); M7 (Topic thứ 10 báo lỗi) |
| GR-05 | Đầu sách La Mã thường; từ thân đến backmatter số Ả Rập | đạt một phần | Số La Mã ở đầu sách, Ả Rập từ thân sách nhờ lớp book (replica, M6-A); không có mục kiểm riêng |
| GR-06 | Màu Topic: nhãn TOC; panel, khối số chương, tab, head thân,  | đạt | M3-B, M5, M6-A; M7 màu tab, khối, panel so với mẫu |
| GR-07 | DIN: định danh, tiêu đề, nhãn, head, folio, chữ hộp, chữ Ind | đạt một phần | Đúng phân vai chữ, nhưng bằng mặt chữ thay thế |
| GR-08 | TOC và Index không chấm dẫn, không hộp. Trang mở Topic dùng  | đạt | M6-A, M6-B, M5 |
| GR-09 | Không tái tạo ký tự ẩn và dòng slug | không kiểm được | Không dựng ký tự ẩn và slug; không có mục kiểm riêng |
| GR-10 | Mọi đường chấm theo `N = round(S/2w)`, `p = S/N` | đạt | M1 (gồm ca hoà .5, sửa ở M4-A) |
| GR-11 | Tracking −20 chỉ cho chữ 8.5bp trong Syllabus (kể cả mã DIN) | đạt | M7: tracking của mọi vai trò khớp bảng |
| GR-12 | Lỗi bản gốc và chỉnh tay: chuẩn hoá. Sao nguyên trạng không  | đạt | Các CF chuẩn hoá được liệt kê làm ngoại lệ ở M7 |
| GR-13 | Thân bài ragged right, khoảng từ cố định, không gạch nối | đạt | M3-A |
| GR-14 | Pagestyle: `empty` (mở TOC); `opener` = CMP-08 (mở Topic, mở | đạt | M2-A |
| GR-15 | Số: Chapter liên tục; Exercise `chương.k`; câu theo Exercise | đạt | M4-A, M4, M6-A |
| GR-16 | Khối ngắt trong cùng trang đôi không lặp tiêu đề | đạt | M4: không lặp tiêu đề khi ngắt |
| GR-17 | Chữ chạy cỡ nhỏ ở TOC, Index: ragged right, không chấm dẫn | đạt | M6-A, M6-B |
| CF-01 | Màu render khác vector khi trang có group CMYK (nguyên nhân  | đạt | Giá trị chuẩn hoá nằm trong token (M7, M3) |
| CF-02 | Vát Syllabus mảnh nối 12 × 8.77 | đạt | M5: khoá chamfer-y |
| CF-03 | Kích thước panel Topic không theo công thức | đạt | M5: khoá kích thước panel và vị trí thẻ |
| CF-04 | "Chapter 9" sai độ đậm | đạt | M5: nhãn luôn Bold; một nguồn tên chương, có ghi đè |
| CF-05 | "Straight-line" (panel) so với "Straight line" (TOC) | đạt | M5: nhãn luôn Bold; một nguồn tên chương, có ghi đè |
| CF-06 | Đáy thẻ lịch sử 637.16 / 645.02 | đạt | M5: khoá kích thước panel và vị trí thẻ |
| CF-07 | `√2` cỡ 9; dấu `)` sai font; dấu trừ làm gạch giữa hai năm;  | không kiểm được | Lỗi gốc về ký tự hoặc màu trong nội dung sách; class không tái tạo, không có gì để đo |
| CF-08 | Tracking thân 0, hộp −20 | đạt | Giá trị chuẩn hoá nằm trong token (M7, M3) |
| CF-09 | Đính chính: mã Syllabus −20 | đạt | Giá trị chuẩn hoá nằm trong token (M7, M3) |
| CF-10 | Bóng lệch 4.0 và 5.7 | đạt | Token và kiểu riêng (M1, M2-A, M4) |
| CF-11 | TYP-CH hai vị trí | đạt | Giá trị chuẩn hoá nằm trong token (M7, M3) |
| CF-12 | Vạch phân số cao 3.86 (inline) và 2.2–2.8 (display); màu `#1` | đạt | M3-A |
| CF-13 | Bác bỏ đáy chữ 645.0 | đạt | Giá trị chuẩn hoá nằm trong token (M7, M3) |
| CF-14 | Leading dòng toán 11.71–15 | đạt | M3-A |
| CF-15 | Sau Exercise đến tiêu đề 23–28.5 | đạt một phần | Dùng một khoảng sau Exercise; mẫu dao động 23–28.5 |
| CF-16 | Tiêu đề Worked example Medium, assessment Bold | đạt | Token và kiểu riêng (M1, M2-A, M4) |
| CF-17 | Head chẵn và lẻ lệch 0.24 | đạt | M2-A, M2-B |
| CF-18 | Đường lề không đối xứng gương | đạt | M2-A, M2-B |
| CF-19 | "(cont)" lúc có lúc không | đạt một phần | Quy tắc "(cont)" là giả thuyết; M4-A kiểm đúng theo quy tắc đã chọn |
| CF-20 | Gạch "(cont)" co theo nhãn | đạt | M4-A |
| CF-21 | "1." thừa dấu chấm | đạt | M4-A |
| CF-22 | Đệm đầu Worked example 26.5 / 21.0 | đạt | M4: 26.5 / 21.0; thanh đầu tới L+423 |
| CF-23 | Thanh đầu Worked example dài hơn 3 | đạt | M4: 26.5 / 21.0; thanh đầu tới L+423 |
| CF-24 | Cột thang thừa số 26.25–27 | đạt | M4-A: 27 + 27 |
| CF-25 | Dấu âm trích ra là gạch nối ở vài chỗ | không kiểm được | Lỗi gốc về ký tự hoặc màu trong nội dung sách; class không tái tạo, không có gì để đo |
| CF-26 | Cột trang mở Index không thẳng đỉnh | đạt | M6-B; M7: xác nhận khác mẫu đúng theo quyết định |
| CF-27 | Bóng khối Index không đối xứng | đạt | Token và kiểu riêng (M1, M2-A, M4) |
| CF-28 | TOC có head, Index không | đạt | Token và kiểu riêng (M1, M2-A, M4) |
| CF-29 | Khung trang chẵn Index dịch (−0.25, −0.72) | đạt | M6-B; M7: xác nhận khác mẫu đúng theo quyết định |
| CF-30 | Khối và đường chấm Index không gương | đạt | M6-B; M7: xác nhận khác mẫu đúng theo quyết định |
| CF-31 | In đậm khác lập chỉ mục | đạt | \keyterm không tự lập chỉ mục |
| CF-32 | Cả cuốn dùng đường lề trang lẻ chủ yếu x 483.75 (46%; 482.00 | đạt | M6-B; M7: xác nhận khác mẫu đúng theo quyết định |
| CF-33 | Vị trí thẻ lịch sử khác nhau ở các Topic | đạt | M5: khoá kích thước panel và vị trí thẻ |
| CF-34 | Baseline tiêu đề mở chương và vị trí lệch ở một số trang | đạt | Chuẩn hoá một baseline; M7 đo thêm: tiêu đề hai dòng đặt tay trên nhiều trang |
| CF-35 | Folio 471–473: số câu in màu Topic 1 | không kiểm được | Lỗi gốc về ký tự hoặc màu trong nội dung sách; class không tái tạo, không có gì để đo |
| CF-36 | Chữ ngay sau khối mở: 133.16 → 143.08, không chương nào ở 14 | đạt | M3-B: 135.06 |
| WL-01 | Giấy phép và biến thể: DIN, Officina Sans, Times Ten, Courie | không kiểm được | Còn mở: giấy phép font, cần bạn xác nhận |
| WL-02 | CMYK hoặc spot gốc (PDF cả cuốn không cung cấp) | không kiểm được | Còn mở: cần thông số CMYK của nhà in |
| WL-03 | Running head: CMP-07, CMP-07R | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-04 | Bố cục mở chương: CMP-15 → 17 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-05 | TYP-BODY | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-06 | Khung dọc thân: GEO-08 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-07 | Phạm vi màu Topic: GR-06 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-08 | Không có quy tắc tint thống nhất; dùng giá trị đặc + GRD-01 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-09 | Exercise, Worked example, Assessment | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-10 | Đẳng thức căn `=` (MATH-13); không tìm thấy đánh số | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-11 | Đồ thị: CMP-28 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-12 | Bullet, lưới ý | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-13 | TOC cả cuốn không có mục 2 dòng | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-14 | Đầu sách và trang trắng: CMP-01, CMP-38 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-15 | Investigation: CMP-37 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-16 | Tham chiếu chéo là chữ thường; Callouts CMP-36 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-17 | Đủ 9 panel: CMP-10 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-18 | 9/9 Topic có thẻ; COL-06 cố định | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-19 | Syllabus chỉ ngắt ở Topic 1, 2 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-20 | Syllabus giữ màu cam ở Topic 9 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-21 | Thân không dùng −20 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-22 | Số chương căn giữa L+34.0 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-23 | Đường lề = Core / Extended | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-24 | Mở chương lẻ: CMP-16, 17 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-25 | Tiêu đề 2 dòng mọc lên, bước 29 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-26 | TYP-BODY, RHY-05 nhất quán | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-27 | In đậm độc lập với Index | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-28 | Một cấp tiêu đề mục | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-29 | Đáy trang: GEO-08 | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-30 | Thanh Worked example cùng màu ở 9 Topic | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-31 | Hình học bóng icon | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-32 | Assessment: reset theo chương, ngắt được | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-33 | Head kế thừa mark trước | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-34 | Khi nào dùng vạch 0.22 | không kiểm được | Còn mở: điều kiện dùng vạch 0.22 |
| WL-35 | Index: quy tắc xếp mục con toàn bộ; trang sau 549 | không kiểm được | Còn mở: quy tắc sắp mục con chưa kiểm độc lập |
| WL-36 | Đo chi tiết khuôn investigation: nhịp, bước, thụt lề, chữ TO | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-37 | Vị trí, đường dẫn, mũi tên của Callouts | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| WL-38 | Quy tắc điểm ngắt đoạn đường lề; các giá trị x lệch | không kiểm được | Mục điều tra đặc tả đã đóng; không phải yêu cầu dựng. Kết quả được kiểm ở ID tương ứng |
| ER-01 | Thay: P2: TYP-SYL-CODE tracking 0 | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-02 | Thay: P3: 645.0 là ứng viên đáy vùng chữ | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-03 | Thay: P2 (GR-11): −20 cho chữ thân serif nói chung | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-04 | Thay: P3: dòng có phân số = 12 + 3 cố định | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-05 | Thay: P3: `\keyterm` có thể tự ghi `\index` | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-06 | Thay: P1: TYP-TOC-TITLE là token riêng | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-07 | Thay: P1 (GR-07, GR-08): không serif, phong cách phẳng | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-08 | Thay: P5, mục M1 ghi nhãn "[REFINED] CF-06 / GEO-08" | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-09 | Thay: ADR-22: đường lề là trang trí, bật tắt được | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-10 | Thay: ADR-14: bề rộng panel kẹp trong [342, 420] | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-11 | Thay: ADR-20: số assessment tăng liên tục | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-12 | Thay: GEO-05, ADR-15: thẻ lịch sử neo đáy | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-13 | Thay: CMP-16: khối số neo theo góc trim | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-14 | Thay: ADR-22: khe giữa hai màu mặc định 18 | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-15 | Thay: M3-B đặt chữ ngay sau khối mở ở 140.93 | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |
| ER-16 | Thay: chỉ trang mở investigation không có đường lề | không kiểm được | Đính chính của đặc tả; không phải yêu cầu dựng. Giá trị thay thế được kiểm ở ID tương ứng |

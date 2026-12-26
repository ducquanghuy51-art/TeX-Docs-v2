# M0: BỔ SUNG ĐẶC TẢ TỪ PDF CẢ CUỐN (DELTA so với SCL v5)

- **Ngày lập:** 2026-11-28. **Mục đích:** chỉ đo. Không viết mã triển khai, không trích ảnh hay font vào dự án, không chép lại đoạn nội dung dài.
- **Nguồn:** PDF cả cuốn trong `raw/`. Ảnh render phục vụ đo chỉ nằm trong thư mục tạm.
- **Quy ước:** như CHECKPOINT. **Folio = số trang PDF − 10** (545 trang khớp). `[E]`, `[ES]`, `[H]`.

## 0. Chất lượng nguồn

| Kiểm tra | Kết quả |
|---|---|
| Số trang | 560 |
| Mã hoá | Không (`pdfinfo`, PyMuPDF) |
| Công cụ xuất | InDesign CC 2017; Adobe PDF Library 15.0; sau đó sửa bằng iText (2020) |
| Dấu cắt | 553/560 trang. Không có ở trang PDF 1, 2, 11, 257, 399, 511, 560 |
| Dữ liệu vector, chữ, font | Còn; cùng gốc toạ độ trim (−0.46, 1.326) như file mẫu ở 552 trang, 1 trang lệch ngang 1bp |
| Không gian màu | Chủ yếu RGB trên các trang có folio (`rg` 28 372, `RG` 5 823, `k` 5). Không trang nào có toán tử CMYK 4 thành phần theo phép tìm trên content stream trang |

**Kết luận:** đo được ở cùng độ chính xác như các file mẫu. File này **không cung cấp** giá trị CMYK (phép tìm không xét bên trong Form XObject).

### Phương pháp và giới hạn

| Nội dung | Cách làm | Mức phủ |
|---|---|---|
| Trang mở kiểu chương | Đo vector và chữ | 46/46 (37 chương + 9 investigation) |
| Trang mở Topic | Đo vector và chữ | 9/9 trang đôi |
| Đường lề, bài đánh giá, thanh Worked example, head trang lẻ, đáy trang | Quét tự động | Mọi trang có folio và dấu cắt |
| Investigation, đồ thị, đẳng thức căn `=`, Callouts, Student assessment ngắt trang | Render xem mắt, đo mẫu | Chỉ vài trang |

---

# A. GIẢI MÃ WATCHLIST

| ID | Kết quả | Trạng thái |
|---|---|---|
| WL-01 | Toàn sách còn có nhiều họ font khác, nhiều khả năng thuộc tranh nhập ngoài `[H]`. Thêm **ZemkeHand ITC** cho Callouts. Giấy phép vẫn chưa rõ | [OPEN] |
| WL-02 | Không tìm thấy CMYK | [OPEN] (nguồn này không giải được) |
| WL-10 | Chuỗi đẳng thức nhiều dòng **căn theo `=`**, leading 12 (folio 128). Phép tìm nhãn `(n)` cuối dòng không thấy công thức đánh số | **[RESOLVED]** (đánh số: không tìm thấy, không phải bằng chứng tuyệt đối) |
| WL-11 | Có đồ thị trục toạ độ (folio 195, 200): xem CMP-28 | **[RESOLVED]** (kiểu cơ bản, 2 trang) |
| WL-13 | Mục lục toàn sách chỉ 2 trang, **không có mục nào xuống 2 dòng** | **[RESOLVED]** (không tồn tại trong sách; giữ ADR-24) |
| WL-14 | Đã xem trang đầu sách và trang trắng | **[RESOLVED]** |
| WL-15 | Có khuôn investigation riêng: xem CMP-37 | **[RESOLVED]** (đã quan sát; đo chi tiết → WL-36) |
| WL-16 | Tham chiếu chéo là chữ thường trong dòng ("in Chapter 7"). Có thành phần Callouts | **[RESOLVED]** |
| WL-17 | Đủ 9 panel; có tên 2 dòng (Topic 7) | **[RESOLVED]** |
| WL-18 | **Cả 9 Topic có thẻ lịch sử**, tiêu đề đều `#004E9E` | **[RESOLVED]** |
| WL-19 | Syllabus chỉ ngắt ở **Topic 1 và 2**; 7 Topic còn lại trọn trên trang lẻ | **[RESOLVED]** |
| WL-20 | Topic 9: Syllabus vẫn `#EE6300` | **[RESOLVED]** |
| WL-22 | Số chương **căn giữa tại L+34.0** | **[RESOLVED]** |
| WL-23 | **Đường chấm lề mang nghĩa** Core/Extended: trang vi nói rõ | **[RESOLVED]** |
| WL-24 | Đã đo trang mở chương lẻ | **[RESOLVED]** |
| WL-25 | Tiêu đề 2 dòng mọc lên trên | **[RESOLVED]** |
| WL-29 | Định lượng đáy trang: xem GEO-08 | **[RESOLVED]** |
| WL-30 | Thanh Worked example là `#6C99CE` ở cả 9 Topic | **[RESOLVED]** (mới quét thanh Worked example) |
| WL-31 | Chưa đo bóng icon | [OPEN] |
| WL-32 | Đánh số lại theo chương, tối đa 4; có trên cả hai loại trang; ngắt được | **[RESOLVED]** |
| WL-33 | Trang lẻ không có tiêu đề mục kế thừa mark trước | **[RESOLVED]** |
| WL-34 | Vạch toán có nhiều độ dày (0.19 → 0.50); chưa gắn được với ngữ cảnh | [OPEN] |
| WL-35 | Chưa rà quy tắc sắp xếp toàn Index | [OPEN] |

---

# B. DELTA

## M7 + M5: Đường chấm lề (thay đổi quan trọng nhất)

### [PROMOTED H → E] [CONFLICT] CMP-19: đường lề phân loại nội dung
- Trang vi (phần hướng dẫn dùng sách): **xanh** = nội dung thuộc cả Core và Extended; **tím** = nội dung chỉ thuộc Extended `[E]`.
- **[NEW] COL-18 `marginExt`:** rgb .639, .281, .580 (`#A34894`) `[E]`. COL-07 đổi vai trò thành `marginCore` (`#008BD1`).
- **Số liệu:** 495 trang có đường; 562 đoạn (302 xanh, 260 tím); **59 trang có cả hai màu**. Số đoạn mỗi trang: 1 (435 trang), 2 (53), 3 (7).
- **Chỗ đổi màu** nằm tại ranh giới nội dung, giữa trang cũng được. Khe nhìn thấy đo ở 5 trang: **15.8 → 21.5** (mẫu: 20.0, 16.6, 15.8, 21.5, 18.0) `[E số đo]`. Quy tắc đề xuất khe ≈ 18 `[ES]`.
- Student assessment cũng nằm trong đoạn màu theo loại nội dung của nó (folio 23, 48).
- Trang mở investigation **không có** đường lề.
- **Hệ quả:** ADR-22 ("trang trí, bật tắt được") **bị bác bỏ**. Đường lề phải chạy theo nội dung.
- **Nguyên nhân của mâu thuẫn:** mẫu Chapter 1 chỉ có nội dung xanh, nên không bộc lộ quy tắc.

### [CONFLICT] CF-32: quyết định đối xứng so với số liệu toàn sách

| Parity | x phổ biến nhất | Các giá trị khác (số đoạn) |
|---|---|---|
| Chẵn (281 đoạn) | **53.75**: 198 (70%) | 54.15: 15; 52.95: 15; 49.97: 14 |
| Lẻ (281 đoạn) | **483.75**: 130 (46%) | 483.2: 31; **482.00: 17 (6%)**; 482.85: 15; 484.7: 14 |

- Quyết định CF-18 đặt trang lẻ ở **482.00**, nhưng cả cuốn dùng chủ yếu **483.75** (cách khung chữ 7.75, không phải 6).
- Phần dọc của quyết định (76.0 → 643.0) **khớp đa số** cả hai parity: đầu trên 76.0 ở 321 trang; đầu dưới 643.0 ở 361 trang.
- **Xử lý:** quyết định bạn đã duyệt vẫn giữ hiệu lực. Đây là thông tin mới để bạn cân nhắc.

## M7: Trang mở kiểu chương

### [PROMOTED] CMP-16: khối số (cả hai parity)

| | Trang chẵn | Trang lẻ |
|---|---|---|
| Đa giác | (−8.50, −8.50) (−8.50, 118.11) (115.32, 118.11) (138.00, 95.43) (138.00, −8.50) | (0, −8.50) (0, 118.11) (111.72, 118.11) (134.40, 95.43) (134.40, −8.50) |
| Mép phải so với L | **L+78.25** | **L+78.40** |
| Mép trái | Bleed 3mm | Dừng tại mép cắt phía gáy |

- **Không lật gương** `[E]`. Khối **neo theo L** ở mép phải; mép trái đi tới bleed ngoài (chẵn) hoặc trim gáy (lẻ).
- **[CONFLICT với v5]** "neo theo góc trim" chỉ đúng cho cạnh trên và cạnh trái.
- **Số:** **tâm advance tại L+34.0**. 1 chữ số: L+17.70 → L+50.28. 2 chữ số: L+1.44 → L+66.60 (advance 32.58 mỗi chữ). Baseline 85.88.

### [PROMOTED] CMP-17: tiêu đề chương
- **x = L+102 trên cả hai parity** `[E]`.
- **2 dòng:** bước **29.0**; dòng cuối baseline **85.88**, dòng đầu **56.88**. Tiêu đề **mọc lên trên**, nên mục đầu tiên vẫn ở 140.93.
- Không thấy tiêu đề 3 dòng.
- Đường lề trang mở: nhiều trang bắt đầu ở 129.91; có biến thể 119 → 138.5 theo nội dung.

### [CONFLICT] CF-34: baseline tiêu đề và vị trí số lệch ở một số trang
- Cặp baseline khác 56.88 / 85.88: từ 56.58 / 85.58 đến 59.88 / 88.87; folio 147 một dòng ở 77.88; folio 282 ở 80.75 / 109.74.
- Folio 245 lệch ngang (tiêu đề L+98.25).
- **Nguyên nhân:** chỉnh tay `[ES]`. **Xử lý theo GR-12:** chuẩn hoá về 56.88 / 85.88 và L+102.

## M7: [NEW] CMP-37: trang investigation và ICT
- **Trang mở:** dùng khuôn CMP-15/16/17. Thêm chữ **"TOPIC" xoay dọc** bên trái số; trong PDF là path trắng, bbox x 52.86 → 65.17, y 42.94 → 86.47 (folio 96, trang chẵn) `[E, 1 mẫu]`. Số = số Topic, đặt như số chương 1 chữ số. Tiêu đề "Mathematical investigations and ICT" 2 dòng. **Không có đường lề.**
- **Trang trong:** head trang chẵn = số Topic + tên viết hoa; head trang lẻ theo mục cuối (ví dụ "ICT activity 2"). Tiêu đề mục DIN 16; có tiêu đề **bước** mang số tô màu Topic (3., 4/5., 6.). Số câu tô màu Topic. Dùng lại Worked example và bảng viền chấm.
- **9 phần** (sau mỗi Topic).
- Nhịp, thụt lề, khuôn bước **chưa đo** → WL-36.

## M9: [NEW] CMP-36: Callouts
- Trang vi định nghĩa: lời chú giải bổ sung cho lời giải.
- **Mẫu đo (folio 112):** ZemkeHand ITC Std **12**, màu `#E7000E` (trùng giá trị COL-12); bắt đầu tại **L** (cột lề); có đường dẫn **nét 1**, cùng màu, đầu mũi tên, chạy sang phải tới bước giải.
- **Tần suất:** font này xuất hiện ở 8 trang nội dung: 77, 78, 79, 112, 143, 228, 229, 235 (không kể trang vi).
- Quy tắc đặt vị trí và hình mũi tên chưa đo → WL-37.

## M3: Typography
- **[PROMOTED E] TYP-BODY:** trang bản quyền (ii) ghi sách được dàn bằng **Times Ten LT Std Roman 10/12**, khớp số đo (nội dung đọc từ ảnh render).
- **[NEW] TYP-CALLOUT:** ZemkeHand ITC Std 12, `#E7000E`.

## M1: Geometry

### [PROMOTED] GEO-08 / ADR-07: đáy trang thân
Trên **523** trang thân có chữ Times 9–10bp: baseline cuối **> 645.2 ở 44 trang (8.4%)**; > 646.5 ở 36 trang; > 657 ở 3 trang. Sâu nhất 661.04 (folio 140). Vậy `textheight=571.15` chứa được khoảng **91.6%** số trang mẫu; các trang còn lại là tràn.

## M9: Student assessment
- **[PROMOTED H → E] CMP-24:** **đánh số lại từ 1 ở mỗi chương** (78 tiêu đề: số 1 có 37, số 2 có 26, số 3 có 13, số 4 có 2; không vi phạm thứ tự). **ADR-20 ghi "tăng liên tục" là sai.**
- Tiêu đề tại **L+125 trên cả hai parity**: hình học theo L đúng.
- Bắt đầu được ở giữa trang. **Ngắt qua trang** với cạnh hở (folio 22 → 23).
- **[REFINED] HR-16:** cuối chương có 1–4 bài.

## M9: Trang mở Topic

### [PROMOTED] CMP-10: đủ 9 panel `[E]`

| Topic | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Rộng | 342.19 | 342.19 | 390.96 | 367.70 | 329.00 | 294.00 | 390.96 | 342.19 | 294.00 |
| Cao | 372.36 | 372.36 | 220.43 | 265.07 | 246.65 | 259.56 | 266.49 | 231.96 | 294.28 |

- Trái = L, đỉnh 76.5, vát 22.68 ở cả 9.
- **Tên 2 dòng (Topic 7):** leading **38.02**; đường chấm thứ hai ở dòng cuối + 27; phần dưới dời xuống theo.
- **ADR-14 sai ở mức sàn:** có panel rộng **294**, nhỏ hơn mức kẹp 342.
- Lệch riêng: Topic 5 (tên 202.01, kẻ 235.2), Topic 9 (kẻ 224.35, tên viết HOA toàn bộ).

### [PROMOTED] CMP-12: Syllabus
- Màu cam cố định, kể cả Topic 9.
- **Ngắt trang ở Topic 1, 2.** Mảnh nối có vát 12 × 8.77 và 12 × 9.08; các hộp trọn đều 12 × 12.
- Đỉnh hộp trọn trên trang lẻ phổ biến 77.0 (đỉnh path); ngoại lệ 69.04 (Topic 4), 74.5 (Topic 9).

### [CONFLICT] CF-33: thẻ lịch sử không luôn neo đáy

| Topic | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Đỉnh | 418.37 | 424.17 | 328.39 | 384.35 | 267.76 | 257.66 | 446.03 | 383.67 | 329.26 |
| Đáy | 637.16 | 632.87 | 645.02 | 645.21 | 558.42 | 645.32 | 645.25 | 600.00 | 522.26 |

- Mới đo: rộng 420 (x 56 → 476) ở cả 9.
- **Bác bỏ** "neo đáy" của GEO-05 và ADR-15: Topic 5, 8, 9 có đáy 558.42, 600.00, 522.26.
- **Nguyên nhân:** đặt tay theo bố cục ảnh nền `[H]`.
- **Quy tắc:** vị trí dọc của thẻ là tham số; mặc định đáy 645 `[ES]`.

### [PROMOTED] HR-22 (ES → E)
Nội dung ở trang "Topic + 1" đúng là thẻ CMP-13, đủ 9/9.

## M5: [PROMOTED] CMP-07R
Quét trang lẻ có head: 100 trang có tiêu đề mục khớp "mục cuối cùng"; 2 trường hợp báo khác (folio 97, 263) đều là trang có cấu trúc tiêu đề đặc biệt làm phép so tự động không khớp; **140 trang không có tiêu đề mục** hiển thị head của mục trước.

## M11, M10
- **[REFINED] CMP-28, đồ thị** (folio 195, 200): lưới `#56C4EF` 0.5; trục đen 0.5; đường cong và điểm đỏ (`#D4000A`, `#D10B13`) 1.0; nhãn Times Ten 9–9.5 và Frutiger Light 8. Nhiều khả năng là tranh nhập ngoài `[H]`.
- **[NEW] MATH-13:** đẳng thức nhiều dòng căn theo `=` (x lệch ≤ 0.37), leading 12, chữ 9 trong Worked example, không đánh số.

## M6: Đầu sách và trang trắng

| Folio | Nội dung | Ghi chú đo |
|---|---|---|
| i | Trang tên sách | Mang nhận diện nhà xuất bản, **không dựng lại** |
| ii | Bản quyền | Chữ nhỏ, không dựng khuôn riêng |
| iii–iv | Mục lục | Đã phân tích ở Phần 1 |
| v | "Introduction", "How to use this book" | TYP-CH tại **L+108**, nhiều tiêu đề trên một trang (baseline 57.74 và 186.74) |
| vi | Sơ đồ hướng dẫn | Trang đồ hoạ riêng |
| vii | "Assessment" | Có bảng viền chấm (xem mắt) |
| viii | "From the authors" | TYP-CH tại L+108 |

- **[REFINED] CMP-01:** khuôn đặt **thứ ba** của TYP-CH: đầu sách, tại L+108.
- **[NEW] CMP-38, trang trắng:** folio 1, 247, 389, 501 chỉ có dòng "This page intentionally left blank" (**Times New Roman** Italic 12, giữa trang, y ≈ 166–180 theo trang PDF), **không có dấu cắt, folio hay trang trí**. Font và việc thiếu dấu cắt khác phần còn lại, nên có thể được chèn khi ghép file, không thuộc thiết kế `[H]`.

## M12: Quy tắc ẩn mới

| Mã | Quy luật | Nhãn |
|---|---|---|
| HR-24 | Màu đường lề mã hoá phạm vi chương trình và có thể đổi giữa trang | E |
| HR-25 | Mỗi Topic kết thúc bằng một phần investigation dùng khuôn mở chương | E |

---

# C. SỔ CÁI: THAY ĐỔI

Toàn bộ thay đổi đã hợp nhất vào **CHECKPOINT v6** (`design_09_2026-11-28_SCL-v6-checkpoint.md`). Tóm tắt:

| Thao tác | ID |
|---|---|
| NEW | COL-18, TYP-CALLOUT, CMP-36, CMP-37, CMP-38, MATH-13, HR-24, HR-25, CF-32, CF-33, CF-34, WL-36, WL-37, WL-38, ER-09 → ER-13 |
| PROMOTED / REFINED | GEO-05, GEO-07, GEO-08, COL-07, STR-05, CMP-01, 07R, 10, 12, 13, 16, 17, 19, 24, 28, HR-16, HR-22, TYP-BODY |
| WL đóng (18) | 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24, 25, 29, 30, 32, 33 |
| WL còn mở (8) | 01, 02, 31, 34, 35, 36, 37, 38 |

**WL mới:** WL-36 (đo chi tiết investigation) · WL-37 (vị trí và hình dạng Callouts) · WL-38 (quy tắc chính xác điểm ngắt đoạn đường lề và các giá trị x lệch).

---

# D. ĐỀ XUẤT CẬP NHẬT ADR (**chưa áp** vào blueprint)

| # | ADR | Đề xuất | Ảnh hưởng |
|---|---|---|---|
| P1 | **ADR-22** | Thay hoàn toàn: đường lề do nội dung điều khiển. API: môi trường `extended` (tím), mặc định core (xanh), cho đổi giữa trang. Cần lưu vị trí qua `.aux` hoặc Lua, chia đoạn theo từng trang, xử lý hộp và Exercise ngắt trang. Bỏ ý nghĩa "trang trí"; giữ option `marginrule` chỉ để tắt khi gỡ lỗi | **Lớn.** M2 (vẽ đoạn), M3 (API), M4 (hộp), test mới |
| P2 | ADR-13 | Thay phần dự phòng bằng số đo CMP-16/17; bỏ cảnh báo `unverified layout` cho mở chương | M3 đơn giản hơn |
| P3 | ADR-20 | Số Student assessment **reset theo chương**; hình học theo L và cạnh hở là `[EXACT]` | M4 |
| P4 | ADR-14 | Đổi khoảng kẹp rộng thành **[294, 391]**, hoặc nhận `width` bắt buộc; thêm hỗ trợ tên 2 dòng (leading 38.02) | M5 |
| P5 | ADR-15 | Vị trí dọc của thẻ là key; bỏ "neo đáy" | M5 |
| P6 | ADR-07 | Giữ nguyên, ghi thêm độ phủ 91.6% | Không đổi mã |
| P7 | Phạm vi (theo 5A, **cần bạn duyệt**) | Phần "chưa có mẫu" nay đã có mẫu. Đề xuất thêm: **Callouts** vào M4; **investigation** vào M3 (sau khi đo WL-36); đẳng thức căn `=` dùng `aligned` chuẩn trong M3. **Đồ thị:** coi là file hình, không viết công cụ vẽ | M3, M4 |
| P8 | ADR-12 | Trang trắng chèn dùng `igmempty` **không** in dòng chữ | M2 |

- Sau khi duyệt, Phụ lục A của blueprint cần sinh lại từ CHECKPOINT v6 để gồm các ID mới.
- Trước khi viết M3 hoặc M4 cho investigation và Callouts, cần một bước đo bổ sung cho WL-36, 37, 38.

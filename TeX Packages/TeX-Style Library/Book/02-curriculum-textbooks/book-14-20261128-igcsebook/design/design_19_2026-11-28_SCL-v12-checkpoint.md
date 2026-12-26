# [CHECKPOINT] SCL v12: FULL SNAPSHOT (Phần 1 → 5 + M0 + S1 + S2 + S3 + hiện trạng sau M7)

- **Ngày lập:** 2026-11-28. **Phạm vi đã phân tích:** P1 TOC · P2 Topic pages (2–3, 248–249) · P3 Chapter page (4) · P4 Chapter content (5–12) · P5 Index (544–549) · **M0** đo bổ sung trên PDF cả cuốn (xem `design_08`) · **S1** đo điểm ngắt đường lề (xem `design_11`) · **S2** đo khuôn investigation (xem `design_13`) · **S3** đo Callouts (xem `design_15`) · **v10** bổ sung số đo lấy trong lúc thi công M3-A → M5 và hiện trạng bản dựng (mục 6) · **v11** bổ sung số đo và phát hiện của M6 · **v12** bổ sung số đo và phát hiện của M7.
- **Thay thế SCL v11** (`design_18`), v10 (`design_17`), v9 (`design_16`), v8 (`design_14`), v7 (`design_12`), v6 (`design_09`) và v5 (`design_06`), nay chỉ còn là lịch sử. Blueprint có hiệu lực là **`plans/design_10` (v2)**, bản **2.7**, đã áp đề xuất P1–P8 (duyệt 2026-11-28) từ `design_08` mục D, Q1–Q4, R1–R6, T1–T8, và ghi sai lệch khi thi công ở Phần VI (mã `DV-nn`).
- **Cách dùng:** đây là **bản có hiệu lực**. Khi file này khác `design_01` … `design_05`, **lấy file này**. Năm file đó giữ vai trò nhật ký: bảng chi tiết, bằng chứng đo và đoạn mã LaTeX phác thảo (chưa biên dịch).
- **Đích:** `.cls` / `.sty`, **chỉ LuaLaTeX** (ADR-03, duyệt 2026-11-28; xem blueprint trong `plans/`).

## Quy ước đọc

- **Đơn vị:** `bp` (trong TeX phải viết `bp`). **Gốc:** góc trên trái khổ trim. `y` là baseline.
- **L:** mép trái khung chữ. **Trang chẵn L = 59.75; trang lẻ L = 56.00.**
- **Trạng thái:** `E` = EXACT, `ES` = ESTIMATED, `H` = HYPOTHESIS, `QĐ` = giá trị dựng do bạn duyệt, **không phải số đo** (số đo gốc nằm ở file phần). "Mặc định" là giá trị chuẩn hoá, không phải lúc nào cũng trùng số đo. Bạn **đã duyệt** hướng chuẩn hoá ngày 2026-11-28; phạm vi áp dụng xem mục 3.1.
- **Nguồn:** P1 … P5.

---

## 0. ĐÍNH CHÍNH VÀ GIÁ TRỊ BỊ THAY THẾ

| # | Giá trị cũ (không dùng nữa) | Giá trị có hiệu lực | Căn cứ |
|---|---|---|---|
| ER-01 | P2: TYP-SYL-CODE tracking 0 | **−20** | CF-09 |
| ER-02 | P3: 645.0 là ứng viên đáy vùng chữ | 645.0 là đáy **đường chấm lề**; chữ xuống tới 656.49 | CF-13 |
| ER-03 | P2 (GR-11): −20 cho chữ thân serif nói chung | −20 chỉ cho chữ **8.5bp** trong CMP-12, CMP-13 | CF-08 |
| ER-04 | P3: dòng có phân số = 12 + 3 cố định | 12 + phần thêm theo chiều cao toán (0–3) | CF-14 |
| ER-05 | P3: `\keyterm` có thể tự ghi `\index` | In đậm và lập chỉ mục **tách rời** | CF-31 |
| ER-06 | P1: TYP-TOC-TITLE là token riêng | Gộp thành bí danh của **TYP-CH** | CF-11 |
| ER-07 | P1 (GR-07, GR-08): không serif, phong cách phẳng | Chỉ đúng cho TOC | P2 |
| ER-08 | P5, mục M1 ghi nhãn "[REFINED] CF-06 / GEO-08" | Nhãn đúng là **GEO-08**. CF-06 là mâu thuẫn về đáy thẻ lịch sử, không liên quan | Phát hiện khi gộp |
| ER-09 | ADR-22: đường lề là trang trí, bật tắt được | Đường lề **mã hoá** Core (xanh) / Extended (tím), chạy theo nội dung | M0, trang vi |
| ER-10 | ADR-14: bề rộng panel kẹp trong [342, 420] | Đo được 294 → 390.96 | M0 |
| ER-11 | ADR-20: số assessment tăng liên tục | **Reset theo chương** | M0 |
| ER-12 | GEO-05, ADR-15: thẻ lịch sử neo đáy | Vị trí dọc đặt theo từng Topic | M0, CF-33 |
| ER-13 | CMP-16: khối số neo theo góc trim | Mép phải neo theo **L** (L+78.3); trang lẻ dừng tại trim gáy | M0 |
| ER-14 | CMP-19, ADR-22: khe giữa hai màu mặc định 18 (ES) | **Không có khe cố định** (đo 2.67 → 35.5, trung vị 15.0); hai đầu đoạn bám theo mực của khối | S1 |
| ER-15 | Dựng M3-B: chữ ngay sau khối mở đặt ở 140.93 (giả định khi chưa có số đo) | **135.06** (ES); 140.93 chỉ đúng khi dòng đầu là tiêu đề mục | S2, CF-36 |
| ER-16 | CMP-19: chỉ **trang mở** investigation không có đường lề | **Cả phần** investigation (26/26 trang) không có đường lề | S2 |
| ER-17 | SHD-04: độ lệch và nhoè chưa đo | Đã đo trên ảnh render ở M4-B (ES), xem 1.5 | M4-B |
| ER-18 | Mục 5: font Callouts "chờ duyệt"; cơ chế đánh dấu đường lề "còn phải thử ở M2-B" | ADR-28 đã duyệt (T8); cơ chế đã dựng ở M2-B | T8, M2-B |
| ER-19 | GEO-10: ở trang mở Index, "cột 1 cao hơn khoảng 5" tại đáy | Đo lại ở M6-B (folio 544): đáy ba cột **647.14 / 647.22 / 647.16**, bằng nhau trong 0.1. Chênh khoảng 5 chỉ có ở **đỉnh** (103.23 so với 98.15 đã chuẩn hoá, CF-26) | M6-B |
| ER-20 | GEO-07, CMP-17: baseline dòng cuối của tiêu đề mở chương là **85.88** | **Không phải quy tắc với tiêu đề hai dòng: sách đặt tay.** 16 trang mở có tiêu đề hai dòng: 85.58 (1), **85.88 (6)**, 86.88 (4), 87.88 (4), 88.87 (1). Bước dòng 29 ở cả 16. Giá trị dựng vẫn 85.88 | M7 |

---

## 1. REGISTRY

### 1.1 Sản xuất in (M0) và Geometry (M1)

| ID | Thông số hiệu lực | TT | Nguồn |
|---|---|---|---|
| GEO-01 | Trim **189 × 246mm** (535.75 × 697.32); bleed 3mm (8.50). Dấu cắt dài 15, cách 8.5, đen 0.25 trên trắng 1.25. CropBox của PDF mẫu (535.68 × 699.12) không phải khổ giấy | E | P1–P5 |
| M0-BLEED | Ảnh nền trang đôi: clip trim + 3mm trên, dưới, ngoài; **gáy không bleed** | E | P2 |
| M0-GROUP | Page group DeviceCMYK có ở các trang P2, P3, P5 và folio 6, 11, 12 của P4. Không có ở 2 trang TOC và folio 5, 7–10 | E | P2–P5 |
| GEO-02 | `twoside`; **inner 56.00, outer 59.75, textwidth 420** (148.17mm) | E | P1, P2 |
| GEO-03 | Cột TOC: X0 = 0; X-TL mép phải 90; X-TT 102; X-C 108; X-CT 168; X-PN mép phải 420. X-TT và X-C dùng lại ở trang chương | E (X-TL: ES) | P1, P3 |
| GEO-04 | TOC: tiêu đề 57.73; dòng đầu 100.73 (mở) / 85.63 (tiếp); head 44.37; kẻ 52.37; đáy thấp nhất 649.74 | E | P1 |
| GEO-05 | Trang đôi mở Topic: panel trên trang chẵn, đỉnh 76.5; Syllabus ngắt từ đáy trang chẵn (Topic 1, 2) hoặc trọn trên trang lẻ; **thẻ lịch sử đặt vị trí theo từng Topic** (CF-33) | E | P2, M0 |
| GEO-06 | Thân chương, **cả hai loại trang**: cột lề **L → L+96 (luôn bên trái)**; khe 12; **cột thân L+108 → L+420** (312) | E | P3, P4 |
| GEO-07 | Mở chương: số và dòng cuối tiêu đề baseline 85.88; mục đầu 140.93 (khi dòng đầu là **tiêu đề mục**; chữ thân: 135.06 ES, xem CF-36); đường lề thường bắt đầu 129.91, thay đổi theo nội dung. Áp cho cả hai parity. *(Phần "đáy vùng chữ" đã bác bỏ, ER-02)*. **ER-20:** với tiêu đề hai dòng, dòng cuối **đặt tay** (85.58 → 88.87); 85.88 là giá trị dựng | E | P3, M0 |
| GEO-08 | Thân chương: khung 74.0 → 645.0 (ES). Baseline đầu: 81.15 (10bp), 81.48 (9), 81.90 (9.5), 87.01 (tiêu đề), 112.19 (câu Exercise dưới tiêu đề đầu trang). Đáy: 44/523 trang (8.4%) vượt 645.2; sâu nhất 661.04 | baseline E; khung ES | P4, M0 |
| GEO-09 | Index: 3 cột tại L+0, L+144, L+288; rộng 132, khe 12 | bước E; rộng, khe ES | P5 |
| GEO-10 | Index: trang tiếp baseline đầu 43.3 (9bp) hoặc 46.25 (13bp), tối đa 55 dòng, đáy ≤ 641.32. Trang mở: **cột 1 = 98.15** (13bp, nâng cả cột 5.08); **cột 2, 3 = 95.2** (9bp). Đáy: ba cột tới 647.14 → 647.22 (ER-19) | E; trang mở: QĐ (CF-26) | P5 |

### 1.2 Nhịp dọc (khoảng baseline → baseline)

| ID | Thông số hiệu lực | TT | Nguồn |
|---|---|---|---|
| RHY-01 | TOC, cơ sở **13**: mục đầu sách→TOPIC 21; TOPIC→con 16; con→con 13; →TOPIC kế 21; →Index 19. *M6-A: dựng theo quy tắc này, 39 + 19 baseline của iii–iv trùng mẫu* | E | P1 |
| RHY-02 | Panel (y): TOPIC 132.35; kẻ 145.35; tên 196.35; kẻ 223.35; "Contents" 262.35; dòng đầu 278.35; danh sách 16 | E | P2 |
| RHY-03 | Syllabus: đỉnh path→"Syllabus" 11.0; →kẻ 14.49; kẻ→mã đầu 11.5; leading 10; đoạn 12; mục 14; mảnh nối: đỉnh→dòng đầu ≈10.5; đệm đáy 3.92–5.78 (mảnh bị ngắt 4.35) | E | P2 |
| RHY-04 | Thẻ lịch sử: đỉnh→tiêu đề 12.87; →thân 13; leading 10; đoạn 16; đệm đáy 6.77–8.98; đáy ảnh→caption 13.4; caption 11 | E | P2 |
| RHY-05 | Thân: **12**; đoạn **18**; trước tiêu đề mục **26**; sau **16**; trước và sau bullet 18; dòng toán cao: quan sát 11.71–15; display: 24 trên, 18 dưới; tiêu đề chương→mục đầu 55.05 | E (dòng toán: biến thiên) | P3, P4 |
| RHY-06 | Exercise: trước 23.0 (có 22.67, 25.83, 28.34 sau dòng phân số); leading 11; câu→câu 17; hàng ý chữ 11, có căn 14–15.3, có phân số 17–25; sau→thân 20.5; sau→tiêu đề 28.5 (mặc định), quan sát 23–28.5 | E (biến thiên) | P4 |
| RHY-07 | Worked example: trước thanh 18 (sau hình ≈16.8); tâm thanh→dòng đầu 26.5 hoặc 21.0; leading 11; đề→bảng 10; bảng→kết quả 15.5–17.6; giữa ví dụ 16.5; dòng cuối→tâm thanh cuối 8.3; →phần sau 25.3–28.55 | E | P4 |
| RHY-08 | Assessment: tiêu đề→câu 1 22.0; leading 11; câu ≈17; hàng ý 11–18 | E | P4 |
| RHY-09 | Index: **11.0**; trước chữ cái đầu nhóm 21; sau 14 | E | P5 |
| RHY-10 | Investigation: sau tiêu đề mục 16 (E, 30 mẫu), trước tiêu đề 26 (ES, đo 20 → 29.84); câu → câu 12 hoặc 18; tiêu đề bước: trước 26 (ES, đo 26 → 29.5), sau 14, dòng 2 bước 18; đầu trang 87.01 (mục), 81.15 (chữ) | E / ES | S2 |

### 1.3 Màu (M2)

**Giá trị là rgb trong vector. Không chỉnh theo eyedropper (CF-01).**

| ID | Token | rgb | HEX | Vai trò | TT |
|---|---|---|---|---|---|
| COL-01 | ink | 0, 0, 0 | `#000000` | Chữ; màu bóng đổ | E |
| COL-02 | paper | 1, 1, 1 | `#FFFFFF` | Nền, chữ đảo, đường chấm panel | E |
| COL-03 | neutralGrey | .434, .441, .438 | `#6F7070` | Đầu sách và cuối sách: head, tab, mục TOC, trang trí Index | E |
| COL-04 | sylAccent | .933, .387, 0 | `#EE6300` | Syllabus (cố định; trùng giá trị COL-T9) | E |
| COL-05 | sylPaper | 1, .991, .882 | `#FFFDE1` | Nền Syllabus | E |
| COL-06 | histInk | 0, .305, .618 | `#004E9E` | Tiêu đề thẻ lịch sử (trùng COL-T5) | E (2 mẫu) |
| COL-07 | marginCore | 0, .544, .820 | `#008BD1` | Đường lề: nội dung Core **và** Extended | E |
| COL-08 | mathObjInk | .071, .072, .050 | `#12120D` | Phân số, dấu căn, chấm tuần hoàn | E |
| COL-09 | exPurple | .310, .254, .576 | `#4F4193` | Exercise; icon "?" | E |
| COL-10 | weBlue | .424, .601, .807 | `#6C99CE` | Worked example | E |
| COL-11 | weIcon | .704, 0, .496 | `#B4007E` | Icon mũi tên (trùng COL-T7) | E |
| COL-12 | saRed | .905, 0, .054 | `#E7000E` | Assessment: số, chữ ý, đầu gradient | E |
| COL-13 | saGold | lấy từ hàm shading | `#FCC45A` | Cuối gradient | E |
| COL-14 | tblDot | 0, .630, .897 | `#00A1E5` | Đường chấm bảng | E |
| COL-15 | tblCream | 1, .995, .921 | `#FFFEEB` | Nền ô dữ liệu | E |
| COL-16 | tblHead | .861, .945, .988 | `#DCF1FC` | Nền ô tiêu đề | E |
| COL-17 | cặp màu hình | viền / nền | `#E6007C`/`#F8C4DB` (1.0) · `#00A1E5`/`#B7E2F8` (0.5) · `#004E9E`/`#CFD3EB` · `#D7DB00`/`#F3F4C2` · `#008BD1`/`#B7D8F1` · `#F7A200`/`#FEE3B8` · `#00A231`/`#C9E3BF` · `#D50059`/`#F2C1C6` (không ghi chú: nét 0.57) | Hình vẽ | E |
| COL-18 | marginExt | .639, .281, .580 | `#A34894` | Đường lề: nội dung **chỉ Extended** | E |

| ID | Topic | rgb | HEX |
|---|---|---|---|
| COL-T1 | 1 Number | .652, .782, 0 | `#A6C700` |
| COL-T2 | 2 Algebra and graphs | .269, .668, .160 | `#45AA29` |
| COL-T3 | 3 Coordinate geometry | 0, .663, .576 | `#00A993` |
| COL-T4 | 4 Geometry | 0, .454, .740 | `#0074BD` |
| COL-T5 | 5 Mensuration | 0, .305, .618 | `#004E9E` |
| COL-T6 | 6 Trigonometry | .469, .415, .673 | `#786AAC` |
| COL-T7 | 7 Vectors and transformations | .704, 0, .496 | `#B4007E` |
| COL-T8 | 8 Probability | .767, .088, .098 | `#C41619` |
| COL-T9 | 9 Statistics | .933, .387, 0 | `#EE6300` |

**GRD-01** (E, P4): gradient ngang, DeviceRGB, không tuyến tính. Mốc t = 0 → 1, bước .1: `#E7000E` `#E82511` `#EA3E15` `#EC511A` `#EE6320` `#F07729` `#F28731` `#F5963A` `#F7A544` `#F9B550` `#FCC45A`. Khoảng chuyển: viền x 169.04 → 478.46; thanh 170.75 → 477.75.

### 1.4 Typography (M3)

Ghi cỡ/leading. "trk" là tracking theo 1/1000 em; không ghi nghĩa là 0.

| ID | Font, cỡ | Màu | Dùng cho | TT |
|---|---|---|---|---|
| TYP-CH (bí danh TYP-TOC-TITLE) | DIN Light 27 | 01 | "Contents", "Index", tiêu đề chương | E |
| TYP-TOC-TLABEL | DIN Bold 14 | Tn | `TOPIC n` | E |
| TYP-TOC-TTITLE | DIN Regular 14 | 01 | Tên Topic và số trang | E |
| TYP-TOC-CLABEL | DIN Bold 11 | Tn | `Chapter n`, `Topic n` | E |
| TYP-TOC-CTITLE | Officina Sans Book 11 | 01 | Tên chương và số trang | E |
| TYP-TOC-FRONT | Officina Sans Bold 11 | 03 | Mục đầu sách và số; chữ "Index" | E |
| TYP-RUNHEAD | DIN Black 10, hoa | 03 | Head "CONTENTS" | E |
| TYP-RH-V | DIN Black 10, hoa | Tn | Head thân, trang chẵn | E |
| TYP-RH-R | DIN Regular Italic 10 | Tn | Head thân, trang lẻ | E |
| TYP-FOLIO | DIN Medium 8 | 02 | Folio | E |
| TYP-OP-TITLE | DIN Bold 36 | 02 | `TOPIC n`, tên Topic trên panel | E |
| TYP-OP-HEAD | DIN Bold 18 | 02 | "Contents" trên panel | E |
| TYP-OP-CHLABEL | DIN Bold 11/16 | 02 | Nhãn chương trên panel | E |
| TYP-OP-CHTITLE | DIN Medium 11/16 | 02 | Tên chương và mã trên panel | E |
| TYP-CH-NUM | DIN Bold 60 | 02 | Số chương | E |
| TYP-SEC | DIN Regular 16 | 01 | Tiêu đề mục | E |
| TYP-BODY | **Times Ten Roman 10/12**; `parindent` 0; `parskip` 6; ragged right; khoảng từ 2.5 | 01 | Thân bài | E |
| TYP-CALLOUT | ZemkeHand ITC Std 12, **leading 13** | `#E7000E` | Callouts; font thay thế chờ duyệt (ADR-28, `design_15` E) | E |
| TYP-KEY | Times Ten Bold 10 | 01 | Thuật ngữ | E |
| TYP-SUMMARY | Times Ten Italic 10 | 01 | "In summary:" | E |
| TYP-BULLET | DIN Black 11 `•` | Tn | Dấu đầu dòng | E |
| TYP-MATH | Biến: Times Ten Italic. Toán tử: Symbol. Phân số: Times Ten 8. Tập số: Mathematical Pi Six. Số: theo chữ bao quanh | | Toán | E theo ngữ cảnh |
| TYP-SYL-HEAD | DIN Bold 9 | 04 | "Syllabus" | E (trk: ES) |
| TYP-SYL-CODE | DIN Bold 8.5, **trk −20** | 04 | Mã `E1.x` | E |
| TYP-SYL-BODY | Times Ten 8.5/10, **trk −20**; co cục bộ −35, −55, −75 | 01 | Syllabus | E |
| TYP-HIS-HEAD | Courier Std Bold 16 | 06 | Tiêu đề thẻ | E |
| TYP-HIS-BODY | Courier Std 8.5/10 (Oblique cho tên sách), trk −20 | 01 | Thân thẻ | E |
| TYP-HIS-SC | CourierStd-SC700 5.95 | 01 | Small caps giả | E |
| TYP-CAP | DIN Regular Italic 9/11 | 01 | Caption chân dung | E |
| TYP-FIG | DIN Regular 9/11; nhãn hình lề Frutiger Light 8 | 01 | Hình | E |
| TYP-EX-LABEL | DIN Regular Italic 12 | 09 | "Exercise c.k" | E |
| TYP-EX-NUM | DIN Bold 9.5 | 09 / 12 | Số câu, chữ ý | E |
| TYP-INV-NUM | DIN Bold 11 | Tn | Số câu và chữ ý trong investigation (nội dung dùng TYP-BODY) | E |
| TYP-EX-BODY | Times Ten 9.5/11 | 01 | Bài tập, assessment | E |
| TYP-WE-TITLE | DIN Medium 14 | 02 | Tiêu đề Worked example | E |
| TYP-WE-LETTER | DIN Bold 9 | 10 | a, b, c | E |
| TYP-WE-BODY | Times Ten 9/11 | 01 | Thân Worked example | E |
| TYP-SA-TITLE | DIN Bold 14 | 02 | Tiêu đề assessment | E |
| TYP-TBL | Dữ liệu Times Ten 9; đầu cột DIN Bold 9; biến Times Ten Bold Italic 10 | 01 | Bảng | E |
| TYP-IDX-ENTRY | DIN Regular 9/11; khoảng trắng 2.241 | 01 | Mục Index | E |
| TYP-IDX-XREF | DIN Regular Italic 9 | 01 | *see also* | E |
| TYP-IDX-LETTER | DIN Regular 13 | 01 | Chữ cái đầu nhóm | E |
| TYP-IDX-SIDE | DIN Regular Italic 10, xoay | 03 | "Index" bên mép | E |

**Chuỗi hiệu chuẩn** (rộng, bp; E)

| Font | Chuỗi = rộng |
|---|---|
| DIN Light 27 | Contents = 106.51 · Index = 63.07 · Number and language = 265.60 |
| DIN Regular | 14: Algebra and graphs = 124.97 · 16: Vocabulary for sets of numbers = 220.20 · 13: Numbers = 54.01 · 9: `acceleration   178, 185–6` = 97.72 |
| DIN Bold | 14: TOPIC 1 = 49.32 · 11: Chapter 10 = 54.48 · 36: TOPIC 1 = 126.83; Coordinate geometry = 344.62 · 18: Contents = 73.06 · 14: Student assessment 1 = 140.13 |
| DIN Black 10 | CONTENTS = 50.20 · NUMBER AND LANGUAGE = 116.63 |
| DIN Medium 14 / Italic 12 | Worked examples = 112.40 / Exercise 1.1 = 59.35 |
| Officina Book 11 | Integers, fractions, decimals and percentages = 204.62 · Mathematical investigations and ICT = 164.25 |
| Times Ten 10 | some of the more common types of numbers. = 194.88 · called the counting numbers or whole numbers. = 205.34 |
| Times Ten 8.5, −20 | Calculate a given percentage of a quantity. = 148.98 |
| Courier Std 8.5, −20 | simultaneous equations. = 113.56 |

### 1.5 Nét, hình, bóng (M4)

**Công thức đường chấm (GR-10):** S = khoảng từ tâm chấm đầu đến tâm chấm cuối; `N = round(S / 2w)`; bước `p = S / N`; N + 1 chấm; dash `[0 p]`; đầu tròn. **`round` làm tròn .5 lên** (STR-01: 104.5 → 105); `round()` của `expl3` cho 104, phải dùng `floor(x + 0.5)`. *Khi dựng: dùng `floor(x + 0.501)`, vì sai số `sp` có thể kéo một ca hoà .5 xuống dưới (M4-A, DV-09).*

| ID | Đối tượng | w | Màu | Hình học | TT |
|---|---|---|---|---|---|
| STR-01 | Đường chấm running head (TOC, thân) | 2 | 03 / Tn | L+1 → L+419; p 3.981 | E |
| STR-02 | Hai đường panel Topic | 4 | 02 | S = 316.43 / 356.24; p 7.911 / 7.916 | E |
| STR-03 | Dưới "Syllabus" | 1 | 04 | S = 411; p 1.995 | E |
| STR-04 | Viền Syllabus (liền) | 1 | 04 | Tâm nét lùi 0.5 trong khung | E |
| STR-05 | Đường chấm lề chương | 4 | 07 / 18 | Theo CMP-19; chia đoạn theo màu; mỗi đoạn tính chấm riêng | QĐ |
| STR-06 | Gạch nhãn Exercise | 2 | 09 | L+1 → L+95; y = baseline + 4.0; p 3.917 | E |
| STR-07 | Viền bảng: trắng liền 1 + chấm 1 | 1 | 02 + 14 | **Chia chấm từng cạnh ô** | E |
| STR-08 | Thanh đầu Worked example (liền) | 20 | 10 | L+108 → L+423 | E |
| STR-09 | Thanh cuối Worked example (liền) | 4 | 10 | L+108 → L+420 | E |
| STR-10 | Viền assessment | 3 | GRD-01 | Khép kín | E |
| STR-11 | Thanh tiêu đề assessment | 21 | GRD-01 | y 76.64 → 97.64 | E |
| STR-12 | Đường chấm bên Index | 2 | 03 | Theo CMP-32; p 3.992 cả hai trang | QĐ |

| ID | Hình | Thông số | TT |
|---|---|---|---|
| SHP-01 | Tab folio | 19.84 (7mm) × thấy 39.71 (14mm) + bleed 8.50; góc vuông | E |
| SHP-02 | Vát 8mm | 22.68 × 22.68, 45°, góc dưới phải: panel Topic, khối số chương | E |
| SHP-03 | Vát 12 | 12 × 12 góc dưới phải: Syllabus, assessment. Biến thể 12 × 8.77 (CF-02) | E |
| SHP-04 | Hình tròn icon | Ø 18.6 (mũi tên); Ø 18.84 ("?") | E |
| SHP-05 | Vát nhỏ | 7.94 × 7.94, góc trên phía trong, khối bên Index | E |

| ID | Bóng của | Độ đục (Multiply, đen) | Lệch (x, y) | Nhoè 10–90% | TT |
|---|---|---|---|---|---|
| SHD-01 | Panel Topic | 40% | +5.7, +5.65 | 6.72 | đục E; lệch ES |
| SHD-02 | Thẻ lịch sử | 46% | +1.9, +2.2 | 6.72 | đục E; lệch ES |
| SHD-03 | Khối số chương | 40% | +4.0, +4.0 | 6.72 | đục E; lệch ES |
| SHD-04 | Icon (mũi tên và "?") | 30% (+75% ở "?") | mũi tên **−2, −2**; "?" **−2.85, +3** | mũi tên 4.1; "?" 6.8 | đục E; lệch, nhoè ES |
| SHD-05 | Khối bên Index, trang chẵn | 40% | **+1.4, +1.4** | 2.16 | đục E; lệch QĐ |
| SHD-06 | Khối bên Index, trang lẻ | 40% | **−1.4, +1.4** | 2.16 | đục E; lệch QĐ |

*SHD-04 (M4-B): khớp một đĩa lệch và nhoè vào ảnh render folio 6, 11 (mũi tên) và 12 ("?"); không trích ảnh. y hướng xuống. Với mũi tên, phép khớp ra độ đục 0.27; bản dựng dùng 0.30. Mảng tối bên trong đĩa "?" chưa đo hình học.*

*Chế độ Multiply xác nhận trong ExtGState cho SHD-01 và SHD-02 (P2); các bóng còn lại ghi theo giả định cùng cơ chế (ES).*

### 1.6 Thành phần (M5–M11)

| ID | Thành phần | Thông số cốt lõi | TT | Nguồn |
|---|---|---|---|---|
| CMP-01 | Tiêu đề lớn không đánh số | TYP-CH. Ba khuôn đặt: TOC và Index tại L+0, baseline 57.7; đầu sách (v, viii) tại L+108, có thể nhiều tiêu đề một trang; mở chương xem CMP-17 | E | P1, P5, M0 |
| CMP-02 | TOC: mục đầu sách | X-C; tên và số La Mã đều TYP-TOC-FRONT | E | P1 |
| CMP-03 | TOC: mục Topic | X-TL, X-TT, X-PN; không chấm dẫn | E | P1 |
| CMP-04 | TOC: mục chương | X-C, X-CT, X-PN; số 1–37 liên tục | E | P1 |
| CMP-05 | TOC: investigation | Nhãn `Topic n`; không tăng số chương | E | P1 |
| CMP-06 | TOC: Index | Chữ TYP-TOC-FRONT, số TYP-TOC-CTITLE; trước 19 | E | P1 |
| CMP-07 | Head trang chẵn | Thân: số chương tại L+1, TÊN CHƯƠNG tại L+21, TYP-RH-V. TOC: "CONTENTS" tại L+1. STR-01. y: **44.3 / 52.3** cho cả thân và TOC (số đo gốc ở P1, P4) | E; y: QĐ (CF-17) | P1, P4 |
| CMP-07R | Head trang lẻ | **Mục cuối cùng** bắt đầu trên trang (botmark), TYP-RH-R, phải tại L+420; STR-01; y **44.3 / 52.3**. Dùng `\LastMark{2e-right}`; trang không có mục kế thừa mark trước (140 trang) | E; y: QĐ (CF-17); LaTeX chưa thử | P4 |
| CMP-08 | Tab folio chẵn | x 59.75 → 79.59; đỉnh 657.62; folio baseline 667.22, tâm x 69.67. Xám ở đầu và cuối sách; Tn ở thân. Vị trí không đổi theo Topic | E | P1–P5 |
| CMP-08R | Tab folio lẻ | x 456.16 → 476.00; tâm folio x 466.08 | E | P2 |
| CMP-09 | Trang đôi mở Topic | Chẵn–lẻ, 2 trang; lớp: ảnh → tab → bóng → khối; không head, có folio | E | P2 |
| CMP-10 | Panel Topic | Trái L, đỉnh 76.5; chữ L+11.76; SHP-02, SHD-01. Dòng chương nối liền; gãy thụt **54**. Rộng 9 Topic: 342.19, 342.19, 390.96, 367.70, 329.00, 294.00, 390.96, 342.19, 294.00. Cao: 372.36, 372.36, 220.43, 265.07, 246.65, 259.56, 266.49, 231.96, 294.28. Tên 2 dòng: leading 38.02, đường chấm 2 = dòng cuối + 27. Là tham số | E | P2, M0 |
| CMP-11 | Ảnh nền trang đôi | Một ảnh liền, **opacity 50%**; mỗi nửa 545.28 × ≈716; x −8.50 → 536.78 và −1.13 → 544.15; y −8.50 → 706.94 (T1) hoặc −9.60 → 706.56 (T3); chồng 2.16. *Suy từ số trên (M5): ảnh liền rộng 545.28 × 2 − 2.16 = **1088.40**; tâm ảnh rơi vào gáy (chẵn x 535.70 so với trim 535.75; lẻ −0.05)*. *M7: so lại folio 248–249, đáy ảnh trong sách 706.56, bản dựng dùng chiều cao T1 nên đáy 705.84* | E | P2 |
| CMP-12 | Syllabus | Rộng 420, nền COL-05, STR-04, SHP-03; tiêu đề và cột 1 tại L+4, cột 2 tại L+216 (rộng 200, khe 12: ES). Đọc hết cột rồi sang trang; ngắt để **cạnh hở**, không lặp tiêu đề; không bóng | E | P2 |
| CMP-13 | Thẻ lịch sử (đủ 9 Topic) | L → L+420, trắng, không viền, SHD-02; chữ L+2.83; tiêu đề COL-06; **vị trí dọc là tham số** (đáy đo được 522.26 → 645.32; mặc định 645 là ES); chữ bao ảnh. *M5: ở mẫu T3, dòng baseline 496.21 còn hẹp, dòng 506.20 đã rộng đủ; baseline caption cuối 487.67* | E | P2, M0 |
| CMP-14 | Chân dung và caption | Góc trên phải; caption thẳng mép trái ảnh. Cỡ đặt tay: 90.14 × 135.70; 101.00 × 127.39 | E | P2 |
| CMP-15 | Trang mở chương | CMP-16, 17, 19 + thân bắt đầu cùng trang | E (trang chẵn) | P3 |
| CMP-16 | Khối số chương (**không lật gương**) | Cạnh trên bleed. Mép phải **L+78.3**, cạnh trái: bleed ngoài (chẵn) hoặc trim gáy (lẻ). Chẵn: (−8.50,−8.50) (−8.50,118.11) (115.32,118.11) (138.00,95.43) (138.00,−8.50). Lẻ: (0,−8.50) (0,118.11) (111.72,118.11) (134.40,95.43) (134.40,−8.50). Nền Tn; SHD-03. Số **căn giữa tại L+34.0**, baseline 85.88 | E | P3, M0 |
| CMP-17 | Tiêu đề chương | **L+102 trên cả hai parity**, dòng cuối baseline 85.88; 2 dòng: bước 29.0, dòng đầu 56.88 (mọc lên trên). **ER-20 (M7), hai dòng:** investigation folio 96, 245 → 87.88; 277, 471, 498 → 86.88; 341, 386, 436 → 85.88; 541 → 85.58 (số chương trang này ở 83.58, tám trang kia 85.88). Chương: folio 30, 85, 102 → 85.88; 510 → 86.88; 219, 504 → 87.88; 172 → 88.87. Chỉ gồm các trang mà phép trích nhận ra tiêu đề hai dòng; **tiêu đề một dòng không đo lại** | E | P3, M0 |
| CMP-18 | Tiêu đề mục | TYP-SEC tại L+108; không số; một cấp thị giác | E (Chapter 1) | P3, P4 |
| CMP-19 | Đường lề phân loại nội dung | **Xanh = Core + Extended; tím = chỉ Extended**; đổi màu giữa trang, kể cả giữa hai câu trong hộp assessment. **Điểm ngắt:** tâm cuối = đáy mực khối trước − 2 (chữ: baseline; hộp, thanh, hình: đáy ngoài); tâm đầu = đỉnh mực khối sau + 2 (hộp: đỉnh ngoài; chữ: đỉnh chữ hoa). Không có khe cố định. Đoạn cuối chương theo cùng quy tắc đáy. Đoạn kề cùng màu thì gộp. Vị trí theo QĐ CF-18: chẵn x 53.75, lẻ x 482.00 (**xem CF-32**); tâm đầu trang 76.0, tâm cuối trang 643.0. Mở chương: từ 129.91. **Cả phần investigation không có** (S2). *Đo ở M7 (tâm nét; màu: đầu → cuối): folio 19, x 483.75: Core 76.0 → 124.12, Extended 148.12 → 643.0. Folio 23, x 483.5: Core 78.5 → 274.68, Extended 295.34 → 610.98. Folio 48, x 53.75: Extended 75.83 → 383.47, Core 408.97 → 643.32* | nghĩa E; điểm ngắt E (hộp), ES (chữ); hình học ngang QĐ | P3, P4, M0, S1 |
| CMP-20 | Thuật ngữ in đậm | Trong dòng hoặc đầu câu; độc lập với Index | E (mẫu) | P3–P5 |
| CMP-21 | Nhãn Exercise | `c.k`, phải tại L+96, chung baseline với câu đầu; STR-06; có "(cont)" | E | P4 |
| CMP-22 | Câu và lưới ý | Số tại L+108, nội dung L+120; chữ ý a–l, nội dung +12; **theo hàng**; **bước = (W+18)/n**. Exercise: gốc L+120, W 300. Assessment: gốc L+127, W 286 | E | P4 |
| CMP-23 | Worked example(s) | STR-08, STR-09; icon Ø18.6 tâm L+108.55 (thấp hơn tâm thanh 0.32), mũi tên 15.16 × 11.18; tiêu đề L+122, baseline = tâm thanh + 5.0; chữ ý L+108, đề L+120; không nền, không viền bên, không số; ngắt giữa ví dụ con, không lặp tiêu đề | E | P4 |
| CMP-24 | Student assessment `n` (**reset theo chương**, 1–4) | Hình học theo L trên cả hai parity: ngoài L+108 → L+420; bài ở đầu trang: y 74.0; tâm nét lùi 1.5; tiêu đề L+125, baseline đầu trang 92.64; số L+115; nội dung L+127 → L+413; bài trọn trang mẫu đáy 561.5. Bắt đầu được giữa trang; ngắt trang với cạnh hở | E | P4, M0 |
| CMP-25 | Bảng viền chấm | COL-15, COL-16, STR-07; không caption, không số. Thang thừa số: từ L+120.5, cột 27 + 27, hàng 14.44, ô góc trống. Bảng x/y: L+120.5 → L+359.75, hàng 15.15. Sao kê: L+127.5 → L+389.1, cột 42/73.2/73.2/73.2, hàng đầu 15.48, hàng 14.44 | E | P4 |
| CMP-26 | Bullet | `•` L+108, chữ +12, leading 12, không `parskip` giữa mục | E | P4 |
| CMP-27 | Hình lề | Trong cột lề, căn đỉnh theo đoạn liên quan; được tràn trái L. **Đo dọc (M5, 3 mẫu ở P4, toạ độ vector):** đỉnh tam giác **thấp hơn** baseline "diagram to the left" 3.9; đỉnh lưới ô **cao hơn** baseline tiêu đề "Square roots" 14.5; đỉnh khối lập phương **thấp hơn** baseline "Cube roots" 8.6. Không có một độ lệch chung. Việc chọn dòng mốc cho mỗi hình là ES | E (mẫu) | P4 |
| CMP-28 | Hình trong thân, trong câu, đồ thị | Lưới 2 cột; chú thích dưới hình. Đồ thị: lưới `#56C4EF` 0.5, trục đen 0.5, đường đỏ 1.0. Tranh và đồ thị dùng như file hình | E (mẫu) | P4, M0 |
| CMP-29 | Dòng dẫn nghiêng | TYP-SUMMARY, trên và dưới 18 | E | P4 |
| CMP-30 | Khối bên Index | Đối xứng, **thấy được 44.32** × 51.28; nền 03, SHP-05. Chẵn: (−8.50, 36.52) (36.38, 36.52) (44.32, 44.46) (44.32, 87.80) (−8.50, 87.80); SHD-05. Lẻ: (544.25, 36.52) (499.37, 36.52) (491.43, 44.46) (491.43, 87.80) (544.25, 87.80); SHD-06 | QĐ (CF-30) | P5 |
| CMP-31 | Nhãn xoay "Index" | Chẵn: gốc **(27.22, 122.74)**, đọc lên. Lẻ: gốc (508.53, 100.05), đọc xuống. Khoảng y 100.05 → 122.74; cách đường chấm 8.0 | chẵn QĐ; lẻ E | P5 |
| CMP-32 | Đường chấm bên Index | STR-12. **Chẵn x = 35.22; lẻ x = 500.53** (đều cách khung chữ 24.53). Tâm **101.05 → 644.00** cả hai (137 chấm). Dài cố định | QĐ (CF-30) | P5 |
| CMP-33 | Mục Index | Thụt: chính 0, con 9, **dòng gãy 18**; 3 khoảng trắng (6.72) trước số trang; 2 cấp | E | P5 |
| CMP-34 | Chữ cái đầu nhóm | "Numbers", A–Z; bỏ nhóm rỗng; giữ kèm mục đầu | E; giữ kèm: H | P5 |
| CMP-35 | *see also* | Mức con, cuối nhóm; chỉ "see also" nghiêng | E | P5 |
| CMP-36 | Callouts | **Lời:** TYP-CALLOUT, căn trái, trong cột lề bắt đầu tại L, rộng ≤ 96 (7/8 trang; folio 77 đặt trong cột thân tại L+332). **Vị trí dọc: đặt tay**, không có quy tắc (3/9 khối cùng baseline với chữ thân trong ±2.4). **Đường dẫn:** nét 1, COL-12, đầu nét tròn; Bézier bậc ba có điểm điều khiển thứ nhất trùng điểm đầu; tay nắm 0.35 → 0.66 dây cung. **Đầu mũi tên:** hai cạnh 7.92, góc 40°, theo tiếp tuyến cuối, không tô. Khoảng hở đến đích 2.6 → 18.5 (đặt tay). Đã duyệt vào phạm vi (P7, ADR-27) | chữ, đầu mũi tên E; vị trí đặt tay (ES) | M0, S3 |
| CMP-37 | Investigation và ICT (9 phần; đã duyệt vào phạm vi: P7, ADR-27) | **Mở:** khuôn CMP-15–17 trên cả hai parity; số = số Topic; tiêu đề cố định "Mathematical investigations and ICT", xuống dòng sau "Mathematical"; mục đầu 140.93, chữ đầu 135.06. **Chữ "TOPIC"** trắng, đọc lên, x L−6.89 → L+5.42, y 42.94 → 86.47 (cả hai parity; font gốc không đọc được). **Không đường lề ở cả phần.** **Head:** chẵn = số Topic + tên viết hoa; lẻ = mục cuối, chưa có mục thì tên phần. **Câu hỏi:** TYP-INV-NUM tại L+108, nội dung TYP-BODY tại L+120, ý tại L+120 / ≈L+133 (ES); giữa hai câu 12 hoặc 18. **Tiêu đề bước** (chỉ phần Topic 1): DIN 16 tại L+108, số màu Tn, chữ COL-01, số là chuỗi tự do; không vào head. Dùng lại CMP-23, CMP-25 | E; chỗ ghi ES |
| CMP-38 | Trang trắng | Dòng Times New Roman Italic 12 giữa trang, không dấu cắt, không folio (folio 1, 247, 389, 501). Có thể không thuộc thiết kế | quan sát E; nguồn gốc H | M0 |

### 1.7 Toán (M10)

| ID | Quy tắc | TT |
|---|---|---|
| MATH-01 | Quanh toán tử và quan hệ: khoảng trắng chữ (≈2.13 trong Syllabus 8.5bp; theo khoảng từ ở thân) | E |
| MATH-02 | Nhóm định nghĩa tập hợp căn theo `=` (x ≈ L+25.4 trong Syllabus); vế trái thụt ≈13.5; leading 12 | E |
| MATH-03 | `{x: x is …}`; thân bài `{0, 1, 2, …}` có khoảng sau phẩy; toạ độ `(x,y)` trong Syllabus không có | E |
| MATH-04 | Chỉ số trên 5.7 trong chữ 8.5 (0.67×); nâng ≈2.7–2.8 | E |
| MATH-05 | Trong thẻ lịch sử: biến Times Italic, toán tử Symbol, `sin`, `cos` và số giữ Courier | E |
| MATH-06 | Phân số nhỏ: chữ số 8; **vạch 0.375**; vạch rộng hơn chuỗi ≈0.4; **tử +1.81, mẫu −6.53** so với tâm vạch. Không dùng `\dfrac`. Cao tâm vạch mặc định 2.5 (CF-12). Macro phác thảo `\bookfrac` ở P3 | E |
| MATH-06b | Có thêm vạch 0.22 (và một vạch 0.19); điều kiện dùng chưa rõ. Quét ở M3-A: 109 vạch phân số, 28 vạch mảnh, trong đó 19 tử số là chữ nghiêng; vạch thường chủ yếu đi với chữ số. Chỉ là xu hướng (WL-34) | độ dày E; điều kiện H |
| MATH-07 | Hàng đẳng thức: thụt 18 so với cột thân; không căn giữa, không số; khoảng giữa mục ≈1.1em | E (khoảng: ES) |
| MATH-08 | ℕ ℤ ℚ (và ℝ) kiểu nét rỗng, Mathematical Pi Six; rộng ℕ 7.78, ℤ 6.67, ℚ 8.33 | E |
| MATH-09 | Chấm tuần hoàn: "." cỡ 10, cao 8.66; có dạng hai chấm | E |
| MATH-10 | Dấu căn là **path đặc** COL-08 (đơn ≈11.4–12.2 × 8.1–8.3); có căn bậc n, căn bọc phân số và hỗn số, căn rỗng | E |
| MATH-11 | Phân số lồng 3 tầng | E |
| MATH-12 | Ngoặc lớn quanh căn hoặc phân số, cỡ 11.45–11.75, mũ ngoài ngoặc | E |
| MATH-13 | Đẳng thức nhiều dòng căn theo `=`, leading 12, không đánh số | E (mẫu) |

### 1.8 Vi chi tiết (M12)

| ID | Quy tắc | TT |
|---|---|---|
| MIC-01 | Có chữ ghép fi (đã thấy ở Officina) | E |
| MIC-02 | Tên mục viết kiểu câu | E |
| MIC-03 | Không dấu phẩy Oxford (mẫu TOC) | E |
| MIC-04 | TOC: không dấu câu sau nhãn, tên, số trang | E |
| MIC-05 | Số thẳng hàng, bề rộng đều: 5.50 (Officina 11), 7.31 (DIN 14) | E |
| MIC-06 | `TOPIC`, `CONTENTS` viết hoa, không giãn chủ đích | hoa E; tracking ES |
| MIC-07 | Khoảng trắng Officina Book 11 = 3.256 | E |
| MIC-08 | Chính tả Anh-Anh. P1 ghi H; các phần sau có "Recognise", "centre", "factorising" | **E** (nâng cấp khi gộp) |
| MIC-09 | Nháy đơn ‘ ’; dấu câu nằm ngoài nháy | E |
| MIC-10 | `…` là một glyph | E |
| MIC-11 | Số + khoảng mảnh U+2009 (≈1.2) + `°C` | E; rộng ES |
| MIC-12 | Dấu trừ toán học; tiền âm `−$200` | E |
| MIC-13 | Dấu thập phân là chấm; `p.m.`, `e.g.` | E |
| MIC-14 | U+2009 cho nhóm số, giờ, đơn vị | E |
| MIC-15 | Chỉ số trên không đổi leading | E |
| MIC-16 | Khoảng trang rút gọn: `127–8`; hàng 10–19 giữ 2 chữ số: `13–14`, `115–17` | E |
| MIC-17 | Index: 3 khoảng trắng giữa thuật ngữ và số trang | E |
| MIC-18 | Xếp theo từng chữ cái, bỏ khoảng trắng, gạch nối, hoa thường. **M6-B:** quét 386 mục chính của 6 trang: 385 cặp liền kề, lệch 4 khi tính cả chữ trong ngoặc đơn; **không tính chữ trong ngoặc** ("sine (sin) ratio" xếp như "sine ratio") thì còn 1, do sách gõ "relfex angles" | E (mẫu) |
| MIC-19 | Mục con xếp bỏ qua giới từ, mạo từ đầu. **M6-B:** 243 cặp mục con liền kề, **243 đúng** khi bỏ qua ở đầu: *a, an, the, of, in, between, at, by, with, from, within* và không tính chữ trong ngoặc. Mỗi từ trừ *an* được ít nhất một cặp cần tới (*an* theo quy tắc mạo từ); *on, to, for, and* không cặp nào cần. Danh sách **rút ra từ chính 6 trang này**, chưa kiểm độc lập | E (nhóm "angles"); toàn bộ H |
| MIC-20 | Biến nghiêng trong Index | E |
| MIC-21 | Ký hiệu trong ngoặc: (∅) (∩) (∪) (π) | E |
| MIC-22 | En dash cho cặp quan hệ; gạch nối cho từ ghép | E |
| MIC-23 | Tên người `Họ, Tên` | E |

### 1.9 Quy tắc ẩn

| ID | Quy luật | TT |
|---|---|---|
| HR-01 | Topic bắt đầu ở trang chẵn | bố cục E (2/9); số trang theo TOC cả 9 |
| HR-02 | Mở Topic chiếm trang đôi; chương đầu = trang Topic + 2 | E |
| HR-03 | Chương không `openright` | E |
| HR-04 | Từ investigation đến Topic kế: 2–4 trang | E |
| HR-05 | Mở TOC bỏ cả folio | E |
| HR-06 | Số trang mục đầu sách xám đậm; số trang Index đen thường | E |
| HR-07 | Trước dòng Index trong TOC: 19 | E |
| HR-08 | Ký tự ẩn trong file mẫu: **không tái tạo**. Glyph 60bp ở TOC là ô số trống của kiểu tiêu đề chương | tồn tại E; ô số trống ES; ký tự khác: mục đích H |
| HR-09 | Trang đôi Topic: chẵn mang định danh, lẻ mang nội dung đọc | E (2 mẫu) |
| HR-10 | Syllabus dài bắt đầu ở đáy trang chẵn; ngắn nằm trọn ở trang lẻ | quan sát E; ngưỡng H |
| HR-11 | Khối nội dung theo khung chữ; chỉ ảnh nền và khối trang trí được bleed | E |
| HR-12 | Đỉnh panel và đỉnh Syllabus trang lẻ = 76.5 | E |
| HR-13 | Mở Topic, mở chương: có folio, không head | E |
| HR-14 | Cột lề luôn trái; đường lề và tab lật theo mép ngoài | E |
| HR-15 | Hộp bài tập dùng màu chức năng cố định | E (Topic 1) |
| HR-16 | Chương kết bằng 1–4 Student assessment | E |
| HR-17 | Dàn trang có chỉnh tay theo trang | ES |
| HR-18 | Cột Index không mở bằng dòng gãy | E (18/18); là quy tắc ES |
| HR-19 | Cột Index được mở bằng mục con, không lặp mục chính | E |
| HR-20 | Trang cuối Index: cột cân gần đúng | số E; nguyên nhân ES |
| HR-21 | Đáy cột Index trang đầy không bắt buộc thẳng | E |
| HR-22 | Cả 9 Topic có thẻ lịch sử ở trang Topic + 1 | E |
| HR-23 | Index không có running head | E |
| HR-24 | Màu đường lề mã hoá phạm vi chương trình, có thể đổi giữa trang | E |
| HR-25 | Mỗi Topic kết thúc bằng một phần investigation dùng khuôn mở chương | E |
| HR-26 | Mép chấm đầu và cuối của mỗi đoạn đường lề trùng đỉnh và đáy mực của khối nội dung mà đoạn đó phủ (trừ đầu và đáy trang đầy) | ES |
| HR-27 | Mỗi khối lời Callout có đúng một đường dẫn (9/9) | E |

---

## 2. GLOBAL RULES

| ID | Quy tắc hiệu lực | TT |
|---|---|---|
| GR-01 | Tiếng Anh; tiêu đề và tên mục viết sentence case | E (mẫu) |
| GR-02 | Đặc tả và LaTeX dùng `bp`; khổ giấy ghi mm | Quy ước |
| GR-03 | **Chỉ LuaLaTeX**, `fontspec`; XeLaTeX báo lỗi khi nạp class | Đã duyệt 2026-11-28 (ADR-03) |
| GR-04 | Phân cấp Topic (1–9) → Chapter (1–37 liên tục) → mục không số | E |
| GR-05 | Đầu sách La Mã thường; từ thân đến backmatter số Ả Rập | E |
| GR-06 | **Màu Topic:** nhãn TOC; panel, khối số chương, tab, head thân, đường chấm head, bullet. **Không** cho tiêu đề mục và hộp bài tập. Đầu và cuối sách dùng COL-03 | E (thân: Topic 1) |
| GR-07 | **DIN:** định danh, tiêu đề, nhãn, head, folio, chữ hộp, chữ Index. **Officina Sans:** tên mục TOC. **Times Ten:** thân 10, Exercise 9.5, Worked example và bảng 9, Syllabus 8.5. **Courier Std:** thẻ lịch sử | E |
| GR-08 | TOC và Index không chấm dẫn, không hộp. Trang mở Topic dùng ảnh, trong suốt, bóng | E |
| GR-09 | Không tái tạo ký tự ẩn và dòng slug | Quyết định đề xuất |
| GR-10 | Mọi đường chấm theo `N = round(S/2w)`, `p = S/N` | E (mọi mẫu đã kiểm) |
| GR-11 | Tracking −20 chỉ cho chữ 8.5bp trong Syllabus (kể cả mã DIN) và thẻ lịch sử. Chữ 9, 9.5, 10 dùng 0 | E |
| GR-12 | Lỗi bản gốc và chỉnh tay: **chuẩn hoá**. Sao nguyên trạng không phải mặc định; chỉ làm thành tuỳ chọn khi được yêu cầu. Phạm vi: mục 3.1 | **Đã duyệt 2026-11-28** |
| GR-13 | Thân bài ragged right, khoảng từ cố định, không gạch nối | căn lề E; gạch nối ES |
| GR-14 | Pagestyle: `empty` (mở TOC); `opener` = CMP-08 (mở Topic, mở chương; mở chương thêm CMP-19); `main` = CMP-07/07R + CMP-19 + CMP-08; `index` = CMP-30–32 + CMP-08. Trang tiếp TOC = CMP-07 + CMP-08 | E |
| GR-15 | Số: Chapter liên tục; Exercise `chương.k`; câu theo Exercise; ý theo câu. Worked example, bảng, hình không số | E (Chapter 1) |
| GR-16 | Khối ngắt trong cùng trang đôi không lặp tiêu đề | H |
| GR-17 | Chữ chạy cỡ nhỏ ở TOC, Index: ragged right, không chấm dẫn | E |

---

## 3. SỔ MÂU THUẪN (CF-01 → CF-36)

### 3.1 Phạm vi của quyết định chuẩn hoá (GR-12)

| Nhóm | CF | Hiệu lực |
|---|---|---|
| **Áp dụng cách xử lý ở bảng 3.2** (20) | 02, 03, 04, 05, 06, 07, 12, 14, 15, 17, 18, 20, 21, 24, 25, 26, 27, 29, 30, 34 | Đã duyệt. Cụ thể: CF-12 dùng cao 2.5 và màu COL-01; CF-17 gộp head về **44.3 / 52.3**; CF-18, 26, 27, 30 làm **đối xứng hoặc thẳng hàng** (duyệt riêng cùng ngày) |
| **Không thuộc GR-12** (14) | 01, 08, 09, 10, 11, 13, 16, 19, 22, 23, 28, 31, 32, 33 | Do ngữ cảnh, kỹ thuật, đính chính, quy tắc biên tập hoặc chưa rõ; giữ cách xử lý ở bảng 3.2 |

- CF-03, CF-06, CF-14 phụ thuộc nội dung: "chuẩn hoá" ở đây nghĩa là dùng tham số có giá trị mặc định, không ép mọi trang về một số.
- CF-25: dùng dấu trừ toán học; glyph gốc vẫn chưa kiểm.

### 3.2 Bảng mâu thuẫn

| CF | Mâu thuẫn | Mặc định | Loại |
|---|---|---|---|
| CF-01 | Màu render khác vector khi trang có group CMYK (nguyên nhân đã xác nhận, P4) | Giữ token vector | Kỹ thuật |
| CF-02 | Vát Syllabus mảnh nối 12 × 8.77 | 12 × 12 | Chỉnh tay |
| CF-03 | Kích thước panel Topic không theo công thức | Tham số hoá | Chỉnh tay |
| CF-04 | "Chapter 9" sai độ đậm | Bold cả nhãn | Lỗi gốc |
| CF-05 | "Straight-line" (panel) so với "Straight line" (TOC) | Một nguồn dữ liệu, cho ghi đè | Lỗi gốc |
| CF-06 | Đáy thẻ lịch sử 637.16 / 645.02 | 637.16, tối đa 645.02 | Theo nội dung |
| CF-07 | `√2` cỡ 9; dấu `)` sai font; dấu trừ làm gạch giữa hai năm; BCE và CE | `\sqrt` đen; font toán; `--`; theo nội dung | Lỗi gốc |
| CF-08 | Tracking thân 0, hộp −20 | Theo kiểu đoạn | Ngữ cảnh |
| CF-09 | Đính chính: mã Syllabus −20 | Đã áp | Lỗi phân tích |
| CF-10 | Bóng lệch 4.0 và 5.7 | Token riêng | Thiết lập riêng |
| CF-11 | TYP-CH hai vị trí | Hai khuôn đặt | Ngữ cảnh |
| CF-12 | Vạch phân số cao 3.86 (inline) và 2.2–2.8 (display); màu `#12120D` | Cao 2.5; màu COL-01 (tuỳ chọn COL-08) | Chỉnh tay |
| CF-13 | Bác bỏ đáy chữ 645.0 | Tràn có kiểm soát theo trang (`\enlargethispage`) | Lỗi phân tích |
| CF-14 | Leading dòng toán 11.71–15 | 12 + phần thêm | Chỉnh tay |
| CF-15 | Sau Exercise đến tiêu đề 23–28.5 | 28.5, co đến 23 | Chỉnh tay |
| CF-16 | Tiêu đề Worked example Medium, assessment Bold | Hai token | Khác cấp hộp |
| CF-17 | Head chẵn và lẻ lệch 0.24 | Gộp 44.3 / 52.3 | Master |
| CF-18 | Đường lề không đối xứng gương | Đối xứng: cách khung chữ 6, tâm 76.0 → 643.0 (CMP-19) | Master |
| CF-19 | "(cont)" lúc có lúc không | Chỉ khi tiếp ở trang chẵn (H) | Chưa rõ |
| CF-20 | Gạch "(cont)" co theo nhãn | Gạch cố định | Chỉnh tay |
| CF-21 | "1." thừa dấu chấm | Bỏ chấm | Lỗi gốc |
| CF-22 | Đệm đầu Worked example 26.5 / 21.0 | Tham số theo biến thể (H) | Chưa rõ |
| CF-23 | Thanh đầu Worked example dài hơn 3 | Giữ như đo | Có thể chủ ý (H) |
| CF-24 | Cột thang thừa số 26.25–27 | 27 + 27 | Chỉnh tay |
| CF-25 | Dấu âm trích ra là gạch nối ở vài chỗ | Dùng dấu trừ; glyph chưa kiểm | Chưa kiểm |
| CF-26 | Cột trang mở Index không thẳng đỉnh | Thẳng đỉnh chữ hoa: cột 1 = 98.15, cột 2 và 3 = 95.2 (GEO-10) | Chỉnh tay |
| CF-27 | Bóng khối Index không đối xứng | Đối xứng: (±1.4, +1.4), đổ về phía chữ (SHD-05, 06) | Master |
| CF-28 | TOC có head, Index không | Pagestyle riêng | Thiết kế theo phần |
| CF-29 | Khung trang chẵn Index dịch (−0.25, −0.72) | Toạ độ chuẩn | Master |
| CF-30 | Khối và đường chấm Index không gương | Đối xứng theo trang lẻ: khối 44.32, đường chấm 35.22 / 500.53 (CMP-30 → 32) | Master |
| CF-31 | In đậm khác lập chỉ mục | Tách lệnh | Quy tắc biên tập |
| CF-32 | Cả cuốn dùng đường lề trang lẻ chủ yếu x 483.75 (46%; 482.00 chỉ 6%), khác QĐ CF-18 | Giữ QĐ CF-18 cho tới khi bạn đổi | Thông tin mới |
| CF-33 | Vị trí thẻ lịch sử khác nhau ở các Topic | Tham số vị trí | Đặt theo trang |
| CF-34 | Baseline tiêu đề mở chương và vị trí lệch ở một số trang | Chuẩn hoá 56.88 / 85.88, L+102 | Chỉnh tay |
| CF-35 | Folio 471–473 (Topic 7): số câu in màu Topic 1 `#A6C700` | Dùng màu Tn | Lỗi nguồn (ES) |
| CF-36 | Chữ ngay sau khối mở: 133.16 → 143.08 (12 chương; nhiều nhất 135.06 và 139.21), không chương nào ở 140.93 | Chuẩn hoá 135.06 | Chỉnh tay (ES) |

---

## 4. WATCHLIST

### 4.1 Đã đóng (không dùng lại ID)

| ID | Kết quả | Giới hạn |
|---|---|---|
| WL-03 | Running head: CMP-07, CMP-07R | Thân: Chapter 1 |
| WL-04 | Bố cục mở chương: CMP-15 → 17 | Trang chẵn, số 1 chữ số |
| WL-05 | TYP-BODY | |
| WL-06 | Khung dọc thân: GEO-08 | Đáy chữ → WL-29 |
| WL-07 | Phạm vi màu Topic: GR-06 | Thân: Topic 1 |
| WL-08 | Không có quy tắc tint thống nhất; dùng giá trị đặc + GRD-01 | |
| WL-09 | Exercise, Worked example, Assessment | Chapter 1 |
| WL-12 | Bullet, lưới ý | |
| WL-21 | Thân không dùng −20 | |
| WL-26 | TYP-BODY, RHY-05 nhất quán | 8 trang |
| WL-27 | In đậm độc lập với Index | Chapter 1 |
| WL-28 | Một cấp tiêu đề mục | Chapter 1 |
| WL-10 | Đẳng thức căn `=` (MATH-13); không tìm thấy đánh số | Phép tìm tự động |
| WL-11 | Đồ thị: CMP-28 | 2 trang |
| WL-13 | TOC cả cuốn không có mục 2 dòng |  |
| WL-14 | Đầu sách và trang trắng: CMP-01, CMP-38 |  |
| WL-15 | Investigation: CMP-37 | Chi tiết → WL-36 |
| WL-16 | Tham chiếu chéo là chữ thường; Callouts CMP-36 |  |
| WL-17 | Đủ 9 panel: CMP-10 | Không có công thức tự động |
| WL-18 | 9/9 Topic có thẻ; COL-06 cố định |  |
| WL-19 | Syllabus chỉ ngắt ở Topic 1, 2 |  |
| WL-20 | Syllabus giữ màu cam ở Topic 9 |  |
| WL-22 | Số chương căn giữa L+34.0 |  |
| WL-23 | Đường lề = Core / Extended | Điểm ngắt: WL-38 (đã đóng) |
| WL-24 | Mở chương lẻ: CMP-16, 17 |  |
| WL-25 | Tiêu đề 2 dòng mọc lên, bước 29 | Không có mẫu 3 dòng |
| WL-29 | Đáy trang: GEO-08 |  |
| WL-30 | Thanh Worked example cùng màu ở 9 Topic | Mới quét thanh Worked example |
| WL-32 | Assessment: reset theo chương, ngắt được |  |
| WL-33 | Head kế thừa mark trước |  |
| WL-38 | Điểm ngắt đường lề bám mực của khối; x lệch không theo nội dung | S1, `design_11` |
| WL-36 | Investigation: khuôn mở, chữ TOPIC (cùng vị trí so với L ở hai parity), câu hỏi, tiêu đề bước, head | S2, `design_13` |
| WL-37 | Callouts: đầu mũi tên và cấu tạo đường cong cố định; vị trí lời và hai đầu đường đặt tay | S3, `design_15` |
| WL-31 | Hình học bóng icon: SHD-04 | M4-B; đo trên ảnh render (ES); mảng tối trong đĩa "?" chưa đo |

### 4.2 Còn mở (4 mục)

| ID | Cần kiểm chứng | Ảnh hưởng khi dựng `.cls` | Cần gì để đóng |
|---|---|---|---|
| WL-01 | Giấy phép và biến thể: DIN, Officina Sans, Times Ten, Courier Std, Mathematical Pi, Symbol, Frutiger, Helvetica Neue | **Cao** | Bạn xác nhận |
| WL-02 | CMYK hoặc spot gốc (PDF cả cuốn không cung cấp) | Cao nếu in offset | Thông số nhà in |
| WL-34 | Khi nào dùng vạch 0.22 (đã quét ở M3-A: chỉ thấy xu hướng, xem MATH-06b; bản dựng chọn tay bằng `thin`) | Trung bình | Đối chiếu từng vạch mảnh với công thức chứa nó |
| WL-35 | Index: quy tắc xếp mục con toàn bộ (M6-B: khớp 6 trang mẫu, nhưng quy tắc rút ra từ chính dữ liệu đó, xem MIC-19); trang sau 549 | Thấp | Dữ liệu độc lập; trang cuối sách |

*Cột "Ảnh hưởng" là đánh giá của người phân tích, không phải số đo.*

---

## 5. ĐỘ SẴN SÀNG ĐỂ DỰNG

| Hạng mục | Mức | Ghi chú |
|---|---|---|
| Khổ, lề | **Đã dựng** (M1, M2) | |
| Mục lục | **Đã dựng** (M6-A) | DV-24 → 28 |
| Index | **Đã dựng** (M6-B) | Sắp xếp bằng `tools/igm-index.lua`; DV-29 → 36 |
| Mở chương (cả hai parity, 1–2 chữ số, 2 dòng) | **Đã dựng** (M3-B) | CMP-16, 17 |
| Thân chương, toán cơ bản | **Đã dựng** (M3-A, M3-B) | DV-01 → 06 |
| Investigation | **Đã dựng** (M3-C) | Hình chữ "TOPIC" là giả lập |
| Bài tập, bảng, hộp | **Đã dựng** (M4-A, M4-B) | DV-07 → 13 |
| Callouts | **Đã dựng** (M4-C) | Vị trí phải đặt tay; Comic Neue (ADR-28) |
| Trang mở Topic, hình | **Đã dựng** (M5) | Đặt khối bằng toạ độ; cần ảnh có quyền sử dụng; DV-17 → 23 |
| Đồ thị, tranh | Dùng file hình | Không dựng công cụ vẽ |
| Khớp hình chữ | Phụ thuộc font | Profile substitute không khớp 100% |
| Tích hợp và đối chiếu | **Đã làm** (M7) | Đối chiếu phần tử trang bằng replica chữ tự đặt, **không** đối chiếu toàn bộ nội dung; DV-37 → 42 |

- **Mã LaTeX** trong các file phần là phác thảo, **chưa biên dịch**. Mã đang dùng nằm trong `latex/`.
- **Tỷ lệ "giống trên 95%"** chưa được kiểm chứng, kể cả sau M7: các bộ test và replica đo từng neo hình học, **không đo tỷ lệ giống tổng thể**.

---

## 6. HIỆN TRẠNG BẢN DỰNG (M1 → M7)

Mục này mô tả **mã**, không mô tả sách mẫu. Nó **không đổi** giá trị nào trong Registry. Giá trị dưới đây không được dùng làm bằng chứng về sách. Chi tiết: blueprint Phần VI.

### 6.1 Kết quả test ở lần chạy đủ 13 bộ (cuối M7)

| Bộ | M1 | M2-A | M2-B | M3-A | M3-B | M3-C | M4-A | M4 | M4-C | M5 | M6-A | M6-B | M7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Đạt | 40/40 | 90/90 | 51/51 | 60/60 | 79/79 | 71/71 | 95/95 | 75/75 | 141/141 | 105/105 | 33/33 | 36/36 | 42/42 |

Sau khi ghi việc chấp nhận ngoại lệ (chỉ đổi ghi chú trong `expected/m7.json`), chỉ **phần replica** của M7 được chạy lại và đạt.

**M7:** sách tổng hợp 63 trang, 2 lượt LaTeX; 28 trang replica có 214 phần tử trang: 186 trong 0.3, 28 ngoại lệ có lý do, 0 chưa giải thích; Mục lục iii–iv lệch lớn nhất 0.028. Ma trận: 192 đạt, 54 đạt một phần, 6 không đạt, 76 không kiểm được (`latex/tests/QA-report.md`). Definition of Done đạt **nhờ chấp nhận ngoại lệ** (blueprint M7-EX).

Trong 36 mục của M6-B có một mục là **sai lệch đã biết** (tiêu đề "Index", DV-34): mục đó kiểm rằng tỷ lệ vẫn là 1.042, **không phải** rằng mục tiêu ±1% đạt. M6-B còn chạy 44 kiểm thử đơn vị bằng `texlua` (tính là một mục).

M5 còn được thử một lần ở `mode=print`, ngoài bộ test: biên dịch được; ảnh nền tràn trên, dưới, cạnh ngoài và không qua gáy.

### 6.2 Giá trị dựng không phải số đo của sách

| Giá trị | Trạng thái | DV |
|---|---|---|
| `\lineskiplimit` −4bp, `\lineskip` 3bp; hàng có phân số trong lưới ý cách 3bp | H | 01, 07 |
| Chữ thân của trang tiêu đề đầu, cuối sách bắt đầu 100.73 (mượn từ TOC) | H | 06 |
| Số câu investigation hai chữ số cách nội dung 1.5 | H | 06 |
| Bóng SHD-04 dùng độ đục 0.30 cho mũi tên (khớp đo 0.27); bán kính dựng 9.4 và 9 | ES | 11 |
| Assessment: trước 18, sau 18, đỉnh mảnh sau 8; hộp sau khối chương đỉnh 127.91 | ES / H / H / ES | 13 |
| Thẻ: khe chữ–chân dung 7.2; chân dung mặc định theo T1; đệm đáy mặc định 6.77; trần cảnh báo 645.32 | ES; còn lại là chọn mặc định từ số E | 20 |
| Hình lề: đỉnh ở 6.62 trên baseline | ES | 21 |
| Hình trong câu: 6 / 12 / 12; khung giữ chỗ nét 0.5, tỷ lệ 0.75 | H | 22 |
| Mục lục: chừa 12 trước số trang khi tên xuống dòng; đáy 649.74 cho mọi trang; khoảng cách cho các cặp dòng không có mẫu | H / ES / tự chọn | 28 |
| Index: cân trang cuối bằng chia đôi 16 lần; dung sai đáy cột 0.1 | tự chọn | 33 |

### 6.3 Mục chưa chốt hoặc chưa kiểm

- **WL-34**: vạch 0.22 chọn tay.
- **WL-35**: quy tắc sắp mục con chưa kiểm trên dữ liệu độc lập (DV-30).
- **Ba chuỗi hiệu chuẩn quá 1%** ("Index" +4.20%; tiêu đề panel −1.21%, +1.21%): đã chấp nhận (M7-EX), không phải đã đạt.
- **MATH-01:** khoảng quanh toán tử trong công thức ở Syllabus chưa dựng.
- **Chưa thử:** profile `licensed`; M0-BLEED trong bộ test.
- **Chưa đối chiếu:** folio 549 và 112; toán ở 600dpi; điểm ngắt dòng; 26 trong 28 ảnh chồng chưa xem (DV-40).
- **Chưa thử:** liên kết trong Index khi `links=true` (DV-36). Mục lục và Index ở `mode=print` đã kiểm ở M7.
- **`\tighten`**: chưa dựng.
- **Panel Topic 9** (CMP-10: 294.00 × 294.28): chiều rộng đã kiểm qua cỡ tự động; **chiều cao theo số đo chưa dựng** (test cho 236.45 vì nội dung bịa ngắn hơn).
- **Chưa thử:** "(cont)" khi câu dài ngắt giữa đoạn; bảng rộng quá khung chữ; phân số trong ô bảng.
- **So bằng mắt còn thiếu:** trang mở chương lẻ (folio 13) và mở Topic 248–249: M7 đã đối chiếu **số đo**; về bằng mắt, mới xem ảnh chồng của folio 248 và 438.

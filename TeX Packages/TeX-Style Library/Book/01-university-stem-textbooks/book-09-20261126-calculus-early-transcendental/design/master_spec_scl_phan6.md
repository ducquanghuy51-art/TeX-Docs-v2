# DELTA AUDIT + SCL v6 — PHẦN 6/N
**Nguồn:** Calculus Early Transcendentals 10e — "Bibliography Box" (thực chất là **hộp tiểu sử**, *biography box*, về Karl Weierstrass). 1 trang: trang sách **102** (chẵn/verso), sheet 36 (= 102 − 66, khớp quy luật Phần 4–5), thuộc mục 1.4 (Ví dụ 1 chứng minh ε–δ).
**Chế độ:** Incremental Delta Auditor (chỉ delta so với Phần 1–5; xem `master_spec_scl_phan1..5.md`).
**Quy ước:** `[EXACT]` · `[ESTIMATED]` · `[HYPOTHESIS]`; thẻ `[NEW]` `[REFINED]` `[PROMOTED]` `[CONFLICT]`. Đơn vị bp; tọa độ từ góc trên-trái khổ cắt (612×738 bp); baseline = 846 − matrix_f − 54. "STT" = số thứ tự dòng trong mỗi bảng.
**Phương pháp:** pdfplumber (chars, lines, rects, curves, images), pdftoppm 110/220 dpi, đọc CMYK từ nội dung PDF, lấy mẫu HEX từ ảnh render 220 dpi.
**Ghi chú phạm vi:** trang chứa 3 vùng: (1) cuối Ví dụ 1 + chứng minh, (2) hộp nhận xét có thanh dọc xanh, (3) hộp tiểu sử vàng ở đáy trang. Vùng (1) chỉ dùng thành phần đã đăng ký; chỉ ghi phần tinh chỉnh.

---

## A. Giải mã Watchlist từ lượt trước (SCL v5, 31 mục)

| STT | ID | Kết quả | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Không gặp tiêu đề 2 dòng | `[OPEN]` |
| 2 | WL-06 | Không gặp heading cấp dưới tiểu mục | `[OPEN]` |
| 3 | WL-08 | Thêm mẫu: "Formata-Regular 8" dùng cho thân hộp nhận xét (nhiều dòng liền); chưa có mẫu độ rộng HOA mới. Phông thay thế chưa chốt | `[OPEN]` |
| 4 | WL-10 | **Bộ đếm Example và công thức reset theo mục:** Ví dụ ở mục 1.4 là "Example **1**" (mục 1.1 đã đến Example 8); công thức ở mục 1.4 mang số (2), (3), (4) (mục 1.1 đã đến ≥ (15)). Hình/bảng/bài tập/định nghĩa chưa quan sát ở ranh giới | `[RESOLVED]` (cho Example và công thức); phần còn lại → WL-10b |
| 5 | WL-11 | Đã gặp **hộp tiểu sử** (Historical-note kiểu `CMP-42`) và **hộp nhận xét thanh dọc** (`CMP-43`). Định lý, cảnh báo: chưa | `[OPEN]` (thu hẹp) |
| 6 | WL-12 | Dấu kết ví dụ ◀ gặp thêm 1 mẫu, **cách chữ cuối 6,0 bp**. Dấu kết chứng minh riêng: chưa (chứng minh ε–δ trong ví dụ kết bằng ◀ của ví dụ) | `[OPEN]` (thu hẹp) |
| 7 | WL-14 | Không gặp | `[OPEN]` |
| 8 | WL-15 | Không gặp | `[OPEN]` |
| 9 | WL-16 | Không gặp | `[OPEN]` |
| 10 | WL-17 | Không gặp | `[OPEN]` |
| 11 | WL-18 | Không gặp | `[OPEN]` |
| 12 | WL-19b | Không gặp icon `STR-06` | `[OPEN]` |
| 13 | WL-22 | Không gặp mở chương trên trang chẵn | `[OPEN]` |
| 14 | WL-23 | Không gặp | `[OPEN]` |
| 15 | WL-24 | Nhãn hộp: hộp tiểu sử **không có nhãn riêng** (tên nhân vật in đậm xanh là chữ mở đầu). THEOREM/WARNING/NOTE vẫn chưa | `[OPEN]` (thu hẹp) |
| 16 | WL-25 | Không gặp | `[OPEN]` |
| 17 | WL-26 | Không gặp hộp định nghĩa ngắt trang | `[OPEN]` |
| 18 | WL-27b | Neo hộp bên lề: không gặp hộp bên lề mới | `[OPEN]` |
| 19 | WL-28 | Không gặp | `[OPEN]` |
| 20 | WL-29 | Không gặp | `[OPEN]` |
| 21 | WL-30 | Không gặp | `[OPEN]` |
| 22 | WL-32 | Không gặp hình vector (chỉ có 1 ảnh raster xám) | `[OPEN]` |
| 23 | WL-33 | Đo khoảng cách công thức hiển thị trên 4 mẫu (B.2 mục 1–4): `[EXACT]` theo baseline; tham số TeX suy ra `[ESTIMATED]` | `[RESOLVED]` |
| 24 | WL-34 | Ví dụ kết thúc bằng công thức: không gặp (Example 1 kết bằng văn bản) | `[OPEN]` |
| 25 | WL-35 | Thêm quan sát: glyph ε của MTMI xuất hiện dưới dạng `(cid:4)` (phải tìm glyph thay thế `\epsilon` dạng "ϵ" hở lõm) | `[OPEN]` |
| 26 | WL-36 | Không gặp | `[OPEN]` |
| 27 | WL-37 | Không gặp | `[OPEN]` |
| 28 | WL-38 | Không gặp | `[OPEN]` |
| 29 | WL-39 | Không gặp | `[OPEN]` |
| 30 | WL-40 | Không gặp | `[OPEN]` |
| 31 | WL-41 | Không gặp | `[OPEN]` |

---

## B. Nhật ký Delta

### B.1 — M2 Màu & M4 Nét

| STT | Thẻ | ID | Phát hiện |
|---|---|---|---|
| 1 | `[NEW]` | `COL-22` | Cam CMYK .1/.5/1/0 ≈ **#E08417** (mẫu pixel khung ảnh): khung ảnh chân dung |
| 2 | `[PROMOTED]` | `COL-08` | Nền hộp tiểu sử CMYK 0/.02/.15/0, mẫu pixel **#FFF8D7** khớp đúng HEX Phần 1 → `COL-08` dùng cho **cả hộp tóm tắt chương lẫn hộp tiểu sử**; (Phần 4 từng tách `COL-15` cho Technology Mastery, giữ nguyên) |
| 3 | `[REFINED]` | `COL-02` | Dùng thêm: tên nhân vật in đậm, thanh dọc hộp nhận xét (mẫu **#127BCA** khớp) |
| 4 | `[REFINED]` | `COL-01` | Dùng thêm: kẻ mảnh, nhãn, ▶◀ của Example 1 (cùng quy luật Phần 4–5) |

| STT | Thẻ | ID | Thông số nét/hình |
|---|---|---|---|
| 1 | `[NEW]` | `STR-26` | **Thanh dọc hộp nhận xét:** 1,99 bp `COL-02`, x = 183,6 (tâm; = lề cột chính 190,6 − 7,0), y 375,2→482,8; đỉnh = baseline đầu − 6,4; đáy = baseline cuối + 0,1; khoảng trắng thanh–chữ **6,0** (cạnh phải thanh 184,6 → chữ 190,6) |
| 2 | `[NEW]` | `STR-27` | **Khung ảnh chân dung:** nét 1,0 bp `COL-22`, **nằm ngoài ảnh** (tâm nét trên mép ảnh ±0,5): ảnh 48,0×60,3 bp (x 36,2→84,1; y 515,8→576,1); khung ngoài 49,9×61,3 (x 35,2→85,1; y 515,3→576,6). Bên dưới ảnh có lớp nền cùng màu `COL-22` kích thước bằng ảnh (bị che, `[ESTIMATED]`; không cần dựng lại) |
| 3 | `[NEW]` | `STR-28` | **Nền hộp tiểu sử:** hình chữ nhật `COL-08` không viền, x 47,1→549,3 (rộng 502,2), y 505,4→693,8 (cao 188,4); là một nét lw=188,46 trong PDF (chi tiết xuất bản, vẽ lại bằng `\colorbox`/`tcolorbox`) |
| 4 | `[REFINED]` | `STR-17` | ◀ kết ví dụ: cách chữ cuối **6,0 bp** (x 389,9→395,9) và đáy tam giác = baseline (y 337,0→342,8); ▶ nhãn: đáy tam giác = baseline nhãn (107,4→113,2) |
| 5 | `[REFINED]` | `STR-19` | Kẻ mảnh nhãn ví dụ: dài 60,4 (190,6→251,0) tại y=101,0 = baseline nhãn − 12,2 |

### B.2 — M3 Typography & công thức hiển thị

| STT | Thẻ | ID | Thông số |
|---|---|---|---|
| 1 | `[PROMOTED]` | WL-33 / `CMP-28` | **Khoảng cách công thức hiển thị (baseline → baseline), `[EXACT]`:** dòng văn đầy → công thức 1 dòng: **19,3** (211,6 → 230,9); công thức 1 dòng → văn: **19,4** (230,9 → 250,3); dòng văn **ngắn** không chạm công thức → công thức: **7,0–7,4** (147,2 → 154,6; 262,3 → 269,3); công thức nhiều dòng (2 dòng): pitch **17,9** (269,3 → 287,2); công thức nhiều dòng → văn: **19,7** (287,2 → 306,9). Quy tắc: `CMP-28` cũ (8,0/26,0/21–24) vẫn đúng cho công thức **có phân số cao**; trường hợp công thức thấp (chữ + giá trị tuyệt đối) = 19,3/19,4 |
| 2 | `[NEW]` | `TYP-ANNOT` | **Chú thích dưới ngoặc nhọn (underbrace):** ngoặc MTEX 10 pt kéo dài (và MTEX 5 pt cho đoạn nối), nhãn dưới ngoặc MTMI **7 pt** nghiêng ("f(x)", "L", "a"), nhãn cách baseline công thức **+15,2** (154,6 → 169,8); dòng văn kế tiếp cách nhãn **+17,9** (169,8 → 187,7) |
| 3 | `[REFINED]` | `TYP-EQN` | Số công thức "(n)" Times-Roman 10, canh phải tại mép phải cột chính **549,3** (verso), x 537,6→549,3; với công thức nhiều dòng, số **canh giữa theo chiều dọc** hai dòng (b 278,4 = (269,3 + 287,2)/2 − 0,15); các dòng công thức nhiều dòng **canh trái cùng một cạnh** (x 293,8) nhóm căn giữa cột |
| 4 | `[REFINED]` | `TYP-EQN` | Công thức trong hộp nhận xét: MTMI/MTSYN **8,5 pt**, số "(4)" Times-Roman **8 pt** tại mép phải cột chính; pitch quanh công thức **15,6/15,7** (391,6 → 407,2 → 422,9) |
| 5 | `[NEW]` | `TYP-SIDEBAR` | Thân hộp nhận xét: Formata-Regular **8/10** (pitch 10,0), nhấn mạnh Formata-Italic 8 ("assume", "prove"), biến toán MTMI 8,5; canh đều hai bên, rộng trọn cột chính 190,6→549,3 |
| 6 | `[NEW]` | `TYP-BIO` | Thân hộp tiểu sử: Times-Roman **9 pt / pitch 10,95 bp (≈ 11 pt)**; chạy chữ hai cột canh đều; tên nhân vật Times-Bold 9 `COL-02` (VD "Karl Weierstrass"), ngày sinh–mất Times-Bold 9 đen "(1815–1897)", sau đó chữ thường nối liền cùng dòng |
| 7 | `[NEW]` | `TYP-BIOCRED` | Credit ảnh: "[*Image:* URL]" Times-Roman 6 + Times-Italic 6 cho URL, canh phải ở cuối cột 2 (baseline 685,6, cạnh phải 543,3) — là dòng cuối của cột 2 (cột 1: 16 dòng đủ; cột 2: 15 dòng chữ + dòng credit) |
| 8 | `[REFINED]` | `TYP-EXLBL` | "Example 1": x = lề cột + **11,9** (202,5), nội dung đề bài tại x 261,0; đề bài chạy liền cùng dòng nhãn, công thức giới hạn trong câu có chỉ số 7 pt (MTMI/MTSYN/Times 7) |
| 9 | `[REFINED]` | `TYP-RUNHEAD` | Header trang 102 (verso) xác nhận: folio x 47,1 (3 chữ số rộng 15,5), tên chương x **72,6** (cách folio 10,0), baseline 42,9 |
| 10 | `[REFINED]` | `TYP-MATH` | Glyph ε của MTMI xuất hiện là `(cid:4)` (mã nội bộ) ; ngoặc nhọn MTEX 10/5 pt dùng cho underbrace; ngoặc "|" của MTSYN cho giá trị tuyệt đối |

### B.3 — M1 Hình học & vị trí

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` | `GEO-07` **Hộp tiểu sử:** rộng **502,2** (trọn khối chữ 47,1→549,3 verso); cao 188,4 (505,4→693,8); **đáy hộp = đáy vùng chữ** (693,8 ≈ 694,0 của `WL-04`) — neo đáy trang `[HYPOTHESIS]` (→ WL-42). Đệm trái/phải **6,0** (chữ từ x 53,1 và 543,3); khe giữa hai cột **12,0**; mỗi cột **239,1** (= (502,2 − 12,0 − 12,0)/2) |
| 2 | `[NEW]` | **Dòng chữ đầu hộp:** baseline đầu = đỉnh hộp + **15,9** (505,4 → 521,3); baseline cuối cột 1 = 685,6 (16 dòng × 10,95); đáy hộp = baseline cuối + **8,2** |
| 3 | `[NEW]` | **Ảnh treo ra lề:** mép trái khung ảnh x 35,2 = lề khối 47,1 − **11,9** (cùng độ treo của ô vuông tiểu mục `STR-09`, Phần 3); đỉnh khung = đỉnh hộp + **9,9** (515,3 − 505,4); **chữ bao quanh ảnh** (shape): 6 dòng đầu cột 1 (b 521,3 → 576,0) bắt đầu tại x **89,0** (= mép phải khung 85,1 + 3,9) rồi từ dòng thứ 7 trở xuống trở về x 53,1 |
| 4 | `[NEW]` | **Hộp nhận xét thanh dọc:** chiếm cột chính (190,6→549,3), cách khối ví dụ: baseline cuối ví dụ 349,2 (chỉ số) → baseline đầu hộp 381,6 (**+32,4** từ baseline ví dụ 342,8 → 381,6 = **38,8**); sau hộp (482,7) → mép hộp tiểu sử (505,4): 22,7 |
| 5 | `[REFINED]` | `GEO-04` | Dòng đầu trang tiếp nối 67,0 (xác nhận mẫu thứ 3, "confirm the validity…"); dòng thứ hai 79,0; **kẻ mảnh Example đặt tại baseline dòng cuối + 22,0** (79,0 → 101,0), nhãn Example = kẻ + 12,2 → từ baseline văn bản đến baseline nhãn = **34,2** |
| 6 | `[REFINED]` | `GEO-05` | Hằng độ treo **11,9 bp** là hằng chung cho marker treo ra lề trang chính văn (ô vuông tiểu mục, khung ảnh); biểu tượng icon bài tập treo 3,9–4,3 (Phần 5) là hằng khác |

### B.4 — `[CONFLICT]`

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[CONFLICT]` | **Khe hai cột có 3 giá trị:** thân bài vùng trái/cột chính = 11,5; bài tập = 23,9 (Phần 5); hộp tiểu sử = **12,0**. *Nguyên nhân:* thiết kế độc lập theo thành phần; 12,0 ≠ 11,5 chỉ lệch 0,5 bp, có thể là một hằng (12 pt ≈ 11,95 bp) và khe 11,5 của Phần 1 đo thiếu chính xác `[HYPOTHESIS]`. *Quy tắc:* ba token `\colsepBody=11.5bp`, `\colsepEx=23.9bp`, `\colsepBio=12bp`; kiểm lại 11,5 khi có dữ liệu thêm (WL-43) |
| 2 | `[CONFLICT]` | **Thang cỡ chữ có bốn bậc:** thân 10/12, bài tập 9,5/11,5 (Phần 5), hộp tiểu sử **9/10,95**, hộp nhận xét **8/10** (và Formata, khác họ phông). *Nguyên nhân:* thiết kế có chủ đích (khối phụ càng "phụ" càng nhỏ). *Quy tắc:* `\fontsize` theo môi trường (`GR-22`) |
| 3 | `[CONFLICT]` | **Họ phông của khối phụ:** hộp nhận xét dùng **Formata** (sans) 8/10, hộp tiểu sử dùng **Times** 9/11, Technology Mastery (Phần 4) dùng Formata 7/10. *Nguyên nhân:* Formata = chú thích/hướng dẫn kỹ thuật ("lời bình"), Times = nội dung đọc liền (tiểu sử). *Quy tắc:* khối "lời bình/hướng dẫn" → Formata; khối "tường thuật" → Times |
| 4 | `[CONFLICT]` | **Hộp nền vàng có chiều rộng khác nhau:** hộp tóm tắt chương (Phần 3) là một phần hình học mở chương; hộp tiểu sử trải **trọn khối chữ**, tràn ra ngoài vùng chữ khi có ảnh treo. Cùng `COL-08`. *Nguyên nhân:* cùng token, khác thành phần. *Quy tắc:* `COL-08` = nền "câu chuyện" (tóm tắt/tiểu sử); `COL-15` = nền "công cụ" (Technology Mastery) |
| 5 | `[CONFLICT]` | **Khoảng giữa công thức:** Phần 4 ghi 26,0/21–24 cho công thức, Phần 6 đo 19,3/19,4/7,0–7,4. *Nguyên nhân:* cùng quy tắc, khác chiều cao công thức (phân số cao so với thấp) và khác dòng liền trước (đầy/ngắn). *Quy tắc:* tính theo hộp công thức (dưới); xem B.2 mục 1 |

### B.5 — M6/M7/M8/M10 Thành phần mới

| STT | Thẻ | ID | Mô tả |
|---|---|---|---|
| 1 | `[NEW]` | `CMP-42` | **Hộp tiểu sử (Historical note).** Nền `COL-08` trọn khối chữ (`STR-28`); ảnh chân dung 48,0×60,3 bp có khung `STR-27`, treo ra lề trái 11,9 và đỉnh = đỉnh hộp + 9,9; thân `TYP-BIO` hai cột canh đều (cột 239,1, khe 12,0, đệm 6,0), **chữ bao quanh ảnh ở cột 1** (6 dòng thụt 35,9 = 89,0 − 53,1); chữ mở đầu "Tên (năm sinh–mất)" xanh `COL-02` đậm; credit `TYP-BIOCRED` ở đáy cột 2; hai cột cân đối (16 dòng). Không có nhãn "Historical Note" in. *Gợi ý:* `tcolorbox` (`enhanced, colback=COL-08, boxrule=0pt, left=6bp, right=6bp, top=…`) + `multicol` (hai cột, `\columnsep=12bp`) + `wrapfig`/`\parshape` cho đoạn quanh ảnh; ảnh bằng `\llap{}` với `\fcolorbox{COL-22}` (`\fboxrule=1bp, \fboxsep=0bp`) |
| 2 | `[NEW]` | `CMP-43` | **Hộp nhận xét thanh dọc (remark).** Thanh `STR-26` bên trái cột chính; thân `TYP-SIDEBAR` Formata 8/10 trọn cột chính, không nền, không viền khác; có thể chứa công thức hiển thị có số (`TYP-EQN` cỡ 8,5/8); cuối khối cách hộp tiểu sử 22,7. Dùng để giải thích "ý nghĩa" của ví dụ (không phải một phần lời giải). *Gợi ý:* `tcolorbox` `blanker` + `borderline west={1.99bp}{-7bp}{COL-02}`, `\small`→`\fontsize{8}{10}`, `\sffamily`=Formata |
| 3 | `[REFINED]` | `CMP-27` | **Example (xác nhận 4 mẫu):** ◀ cách chữ cuối **6,0 bp** — `[PROMOTED]` (Phần 5 ghi 7,7 ở mẫu Example 8 là ngoại lệ chưa giải thích). Kẻ mảnh trên nhãn = baseline văn bản + 22,0; công thức trong Solution có số, đánh dấu chú thích bằng `TYP-ANNOT` |
| 4 | `[REFINED]` | `CMP-28` | Công thức hiển thị: quy tắc khoảng cách theo `B.2 mục 1`; số công thức canh giữa dọc với công thức nhiều dòng; nhóm nhiều dòng canh trái cùng một cạnh |
| 5 | `[REFINED]` | `CMP-24` | Header verso 3 chữ số: tên chương tại x 72,6 |
| 6 | `[REFINED]` | `CMP-06` | Đoạn sau công thức không thụt: xác nhận (x 190,4–190,6, 2 mẫu) |

### B.6 — Vi chi tiết

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` | Slug trang in: "August 31, 2011 19:37 C01 Sheet number 36 Page number 102 cyan magenta yellow black" + dấu cắt (bỏ qua) |
| 2 | `[NEW]` | Ảnh tiểu sử: JPEG xám 100×126 px, 150 ppi, 2.040 byte; credit gồm URL Wikipedia (ghi trong tệp dựng lại bằng khung giữ chỗ 48×60,3 bp) |
| 3 | `[NEW]` | Chữ trong hộp tiểu sử có chuỗi "Weierstrass" ngắt dòng bằng gạch nối ("Weier-/strass", "Gud-/ermann"): ngắt chữ tự động bật trong hộp canh đều hẹp |
| 4 | `[NEW]` | Hai dòng liền trước khối ví dụ chỉ chứa hai dòng (b 67,0 và 79,0): đoạn văn "confirm the validity… of such a proof." kết thúc ngắn → kẻ ví dụ không chừa khoảng "đóng đoạn" bổ sung |

---

## C. Đồng bộ SCL v6

### C1. Bảng Cập nhật Registry (chỉ dòng mới/sửa so với SCL v5)

| STT | Thao tác | ID | Thông số cốt lõi cập nhật | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| 1 | NEW | COL-22 | CMYK .1/.5/1/0 ≈ #E08417 (khung ảnh) | [EXACT]/[ESTIMATED] | P6 |
| 2 | PROMOTED | COL-08 | HEX #FFF8D7 xác nhận; dùng cho hộp tóm tắt + hộp tiểu sử | [EXACT] | P6 |
| 3 | REFINED | COL-02 / COL-01 | Tên nhân vật, thanh dọc; Example 1 | [EXACT] | P6 |
| 4 | NEW | STR-26 | Thanh dọc remark 1,99 COL-02, x tâm = cột − 7,0 | [EXACT] | P6 |
| 5 | NEW | STR-27 | Khung ảnh 1,0 COL-22 ngoài ảnh; ảnh 48,0×60,3 | [EXACT] | P6 |
| 6 | NEW | STR-28 | Nền hộp tiểu sử COL-08 502,2×188,4 | [EXACT] | P6 |
| 7 | REFINED | STR-17 / STR-19 | ◀ gap 6,0 (4/5 mẫu); kẻ nhãn = baseline − 12,2 | [EXACT] | P6 |
| 8 | NEW | TYP-ANNOT | MTEX underbrace + nhãn MTMI 7; +15,2 / +17,9 | [EXACT] | P6 |
| 9 | NEW | TYP-SIDEBAR | Formata-Regular 8/10, MTMI 8,5 | [EXACT] | P6 |
| 10 | NEW | TYP-BIO | Times 9 / pitch 10,95; tên Bold COL-02 | [EXACT] | P6 |
| 11 | NEW | TYP-BIOCRED | Times 6 / Italic 6, canh phải đáy cột 2 | [EXACT] | P6 |
| 12 | REFINED | TYP-EQN | Số canh giữa dọc; công thức nhỏ 8,5/8 trong remark | [EXACT] | P6 |
| 13 | REFINED | TYP-EXLBL | Nhãn tại cột + 11,9; nội dung tại 261,0 | [EXACT] | P6 |
| 14 | REFINED | TYP-RUNHEAD | Verso 3 chữ số: tên chương x 72,6 | [EXACT] | P6 |
| 15 | REFINED | TYP-MATH | ε = (cid:4); MTEX braces | [EXACT] | P6 |
| 16 | NEW | GEO-07 | Hộp tiểu sử: 502,2×188,4; đệm 6,0; khe 12,0; cột 239,1; đáy 693,8 | [EXACT] | P6 |
| 17 | REFINED | GEO-04 | 67,0 xác nhận; kẻ ví dụ = baseline + 22,0; baseline→nhãn 34,2 | [EXACT] | P6 |
| 18 | REFINED | GEO-05 | Hằng treo 11,9 (ô vuông, khung ảnh) | [EXACT] | P6 |
| 19 | PROMOTED | CMP-28 | Khoảng công thức: 19,3 / 19,4 / 7,0–7,4 / 17,9 / 19,7 | [EXACT] | P6 |
| 20 | NEW | CMP-42 | Hộp tiểu sử (Historical note) | [EXACT] | P6 |
| 21 | NEW | CMP-43 | Hộp nhận xét thanh dọc | [EXACT] | P6 |
| 22 | REFINED | CMP-27 | ◀ 6,0 xác nhận; chú thích công thức | [EXACT] | P6 |
| 23 | REFINED | CMP-24 / CMP-06 | Header verso 3 chữ số; không thụt sau công thức | [EXACT] | P6 |
| 24 | NEW | GR-22 | Thang cỡ chữ theo thành phần: thân 10/12 · bài tập 9,5/11,5 · tiểu sử 9/10,95 · nhận xét 8/10 | [EXACT] | P6 |
| 25 | NEW | GR-23 | Bộ đếm Example và công thức reset theo mục (Example 8 @1.1 → Example 1 @1.4; (15)+ → (2)) | [EXACT] | P6 |
| 26 | NEW | GR-24 | Formata = khối "lời bình/hướng dẫn"; Times = khối "tường thuật" | [EXACT]/[HYPOTHESIS] | P6 |
| 27 | CONFLICT | GEO (khe cột) | 11,5 / 23,9 / 12,0 | [EXACT]/[HYPOTHESIS] | P1+P5+P6 |
| 28 | CONFLICT | TYP size ladder | bốn bậc cỡ chữ | [EXACT] | P1+P5+P6 |
| 29 | CONFLICT | TYP-MBOX / TYP-SIDEBAR / TYP-BIO | họ phông Formata vs Times theo vai trò | [EXACT] | P4+P6 |
| 30 | CONFLICT | COL-08 vs COL-15 | tách theo vai trò "câu chuyện" vs "công cụ" | [EXACT] | P4+P6 |
| 31 | CONFLICT | CMP-28 | khoảng công thức theo chiều cao công thức | [EXACT] | P4+P6 |

### C2. Watchlist cập nhật cho Phần 7
Đã bỏ các mục RESOLVED: `WL-33`; `WL-10` thu hẹp thành `WL-10b`.

| STT | ID | Nội dung | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Heading chương/mục/tiểu mục 2 dòng | OPEN |
| 2 | WL-06 | Heading cấp dưới tiểu mục | OPEN |
| 3 | WL-08 | Phông Formata thay thế (mẫu độ rộng ở Phần 4–5) | OPEN |
| 4 | WL-10b | Reset bộ đếm hình/bảng/định nghĩa/bài tập ở ranh giới mục/chương | OPEN |
| 5 | WL-11 | Hộp định lý, cảnh báo | OPEN |
| 6 | WL-12 | Dấu kết chứng minh riêng; ký hiệu đặc thù | OPEN |
| 7 | WL-14 | Lệch 6 bp dòng đầu sau tiêu đề mở mục | OPEN |
| 8 | WL-15 | Kẻ STR-05 verso tràn 15,0 | OPEN |
| 9 | WL-16 | Độ rộng dòng TOC | OPEN |
| 10 | WL-17 | Keo dọc TOC | OPEN |
| 11 | WL-18 | Phụ lục sang trang mới | OPEN |
| 12 | WL-19b | Icon STR-06 | OPEN |
| 13 | WL-22 | Mở chương trên trang chẵn | OPEN |
| 14 | WL-23 | Neo khối đỏ chương 266,5 | OPEN |
| 15 | WL-24 | Nhãn hộp THEOREM/WARNING/NOTE | OPEN |
| 16 | WL-25 | Heading tiểu mục 2 dòng | OPEN |
| 17 | WL-26 | Hộp định nghĩa ngắt trang | OPEN |
| 18 | WL-27b | Neo hộp bên lề | OPEN |
| 19 | WL-28 | Hộp tóm tắt chương thay đổi theo chương | OPEN |
| 20 | WL-29 | Bullet 2 cột | OPEN |
| 21 | WL-30 | Bleed phải STR-01 | OPEN |
| 22 | WL-32 | Dựng lại hình vector TikZ | OPEN |
| 23 | WL-34 | Ví dụ kết thúc bằng công thức: vị trí ◀ | OPEN |
| 24 | WL-35 | Phông toán thay thế (thêm: glyph ε của MTMI) | OPEN |
| 25 | WL-36 | Hộp bên lề xếp chồng | OPEN |
| 26 | WL-37 | Exercise Set có bắt buộc sang trang mới | OPEN |
| 27 | WL-38 | Cắt bài giữa hai cột; Answers khi trang cuối đầy | OPEN |
| 28 | WL-39 | Nhóm bài khác (Technology Exercises, Discussion) | OPEN |
| 29 | WL-40 | Chi tiết trong hình (độ dày đường cong, chấm, mũi tên) | OPEN |
| 30 | WL-41 | Khoảng giữa bài khi hình chiếm cột | OPEN |
| 31 | WL-42 | Hộp tiểu sử có neo đáy trang không, hay chèn tại điểm xuất hiện trong dòng chảy; ảnh bên phải khi trang lẻ (recto) | OPEN (mới) |
| 32 | WL-43 | Kiểm lại khe 11,5 (Phần 1) so với 12,0 (hộp tiểu sử) — một hằng hay hai | OPEN (mới) |
| 33 | WL-44 | Hộp nhận xét thanh dọc: điều kiện dùng (sau ví dụ?), có thể ngắt trang, có thể không có công thức | OPEN (mới) |
| 34 | WL-45 | Hộp tiểu sử có nhiều biến thể: không ảnh, ảnh nhiều dòng, độ cao biến thiên, ảnh bên phải | OPEN (mới) |

---

## D. Giới hạn của Phần 6
- Một trang duy nhất: mọi thông số hộp tiểu sử là **một mẫu**; độ cao 188,4 phụ thuộc vào độ dài nội dung, không phải hằng.
- Nhãn "Bibliography Box" của người dùng tương ứng với hộp **tiểu sử** (biography), không phải thư mục tài liệu (bibliography); nếu sách còn một hộp thư mục tài liệu riêng, nó chưa xuất hiện.
- Vị trí đáy hộp trùng đáy vùng chữ có thể là ngẫu nhiên (ví dụ ghép từ dòng chảy).
- Chi tiết hộp nhận xét (`CMP-43`) chỉ dựa trên một mẫu.

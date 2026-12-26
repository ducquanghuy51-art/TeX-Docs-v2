# PHẦN 3/N: Chapter page · Delta trên SCL v2 → SCL v3 (chế độ DELTA)

**Cơ sở đo**
- 1 trang: trang mở Chapter 1, **recto**, không folio. Ảnh 1569×2032 px; `bp = px × 0.39006` (CAL-A, vẫn là giả thuyết).
- `[EXACT]` Ảnh trùng từng byte với **trang PDF 10** của sách đầy đủ.
- **Bằng chứng bổ trợ ngoài file Phần 3:** trang PDF 9 của sách đầy đủ (ngay trước trang mở chương) là trang trống chỉ có header `Contents ix`. Các mục dùng nó được ghi nhãn **[FULL-p9]**.

---

## A. Giải mã Watchlist

| WL | Trạng thái | Kết quả |
|---|---|---|
| WL-01 Khổ in | [OPEN] | Không có dữ liệu mới. |
| WL-02 Font, ligature, kiểu số | [OPEN] | Thêm: số trong sans, số mũ, dấu nhóm hàng nghìn. Tên font chưa rõ. |
| WL-03 `\textheight`, lề dưới, footer | [OPEN] | Thu hẹp: nét thấp nhất ở y ≈ 1946 px (759 bp), sâu hơn mốc 1879 cũ. Trang mở chương không có footer. |
| WL-05 Bleed | [OPEN] | Ô mở chương chạm mép trên ảnh; không đo được phần bleed. |
| WL-07 Tiêu đề 2 dòng | [OPEN] | Phụ đề mục ngắt 3 dòng (CMP-24). Tiêu đề chương và mục vẫn 1 dòng. |
| WL-08 Header thân chương | [OPEN] | Header recto **FM** đã giải quyết nhờ [FULL-p9]. Header thân chương chưa thấy. |
| WL-10 Chu kỳ màu và tint | **[RESOLVED]** (Ch 1) | Ô, tiêu đề chương, tiêu đề mục dùng COL-03. Có tint (COL-17). Việc các chương khác có đổi COL-12 và tint không chuyển sang WL-27. |
| WL-11 Trang mở chương, openright | **[RESOLVED]** (bố cục) | Xem CMP-22. Quy tắc openright và trang đệm chuyển sang WL-28. |
| WL-12 Tiêu đề mục, tiểu mục | **[RESOLVED]** | CMP-24, CMP-17, CMP-18, CMP-25. Dấu hiệu AHL chuyển sang WL-29. |
| WL-14 Hộp, icon, bộ đếm, ngắt trang | [OPEN] | Đã có hộp Essential Ideas. Chưa thấy hộp bị ngắt trang; chưa thấy Worked example, câu hỏi, Utilizations, ToK. |
| WL-15 Công thức | [OPEN] | Mới có `2 × 10⁻⁷N` viết bằng sans trong bảng. Chưa có công thức hiển thị. |
| WL-16 Hình, bảng, caption | [OPEN] | **Bảng và caption bảng đã giải quyết** (CMP-26, CMP-27). Hình và đồ thị chưa thấy. |
| WL-18 Câu hỏi thi, đáp án | [OPEN] | |
| WL-19 Backmatter | [OPEN] | |
| WL-20 Appendix | [OPEN] | |
| WL-21 Thân chương có giữ thông số FM không | **[RESOLVED]** | Cột chữ 391→1403; leading 31 px; thụt 36 px; ragged-right; +3 bp sau H2/H3. Tất cả khớp. |
| WL-22 Danh sách số, bullet cấp 2 | [OPEN] | |
| WL-23 Thanh móc nhãn lề | **[RESOLVED]** | Thanh kết thúc ở **baseline dòng cuối của nội dung được gắn nhãn** (y = 1392). Xem CF-06. |
| WL-24 Icon trên verso, icon khác | [OPEN] | Có thêm dữ liệu lệch ngang (CF-07). |
| WL-25 COL-14 và cấp tiêu đề sans | **[RESOLVED]** | Đo lại #5B5B5E. Là tiêu đề cấp 3 màu xám. |
| WL-26 Parity khối mở chương | **[RESOLVED]** (recto) | Ô nằm đúng cột lề recto (x = 132). Verso chuyển sang WL-28. |

---

## B. Nhật ký Delta

## §1. Geometry và nhịp dọc

- **[PROMOTED] PAGE-02:** cột chữ 391→1403 và cột lề từ 132 giữ nguyên ở thân chương: ESTIMATED → EXACT (px).
- **[REFINED] PAGE-04:** mốc đáy mới 1946 px (759 bp), là đáy bảng. `bottom=55bp` trong phác thảo Phần 2 cho đáy khối chữ ở 737.6 bp, **không đủ**. Cần `bottom ≤ 33 bp` `[HYPOTHESIS]`.

### [NEW] Nhịp dọc trang mở chương (px là `[EXACT]`, ±1)
| ID | Từ → đến | px | bp |
|---|---|---|---|
| VR-24 | Baseline tiêu đề chương (213) → đỉnh tab Essential Ideas (282) | 69 | 26.9 |
| VR-25 | Đáy thanh cam (336.4) → baseline bullet đầu (367) | 31 | 12.0 |
| VR-26 | Leading trong Essential Ideas, **không có khe giữa item** | 28–29 (TB 28.6) | 11.15 |
| VR-27 | Baseline cuối trong hộp (567) → đỉnh rule đáy (577) | 10 | 3.9 |
| VR-28 | Đáy rule hộp (582.2) → baseline tiêu đề mục (670) | 88 | 34.2 |
| VR-29 | Leading phụ đề mục (670, 704, 738) | 34 | 13.3 |
| VR-30 | Baseline phụ đề cuối (738) → baseline H2 (801) | 63 | 24.6 |
| VR-31 | Thân → H-NOS (933 → 979); H-NOS → thân (979 → 1018) | 46; 39 | 12+6; 12+3 |
| VR-32 | Baseline thân cuối (1604) → tâm rule đầu bảng (1623) | 19 | 7.4 |

- **[PROMOTED] VR-16, VR-21..23: ESTIMATED → EXACT (số đo tổng).** H2 → thân 39. Thân → H-NAME 49 (1392→1441). H-NAME → thân 38 (1441→1479). Dòng → dòng 31–32.

## §2.1 Màu

| Thẻ | ID | Giá trị | Vai trò |
|---|---|---|---|
| [NEW] | COL-15 | #E0001B | Ô vuông caption bảng. Khác COL-09 #B10015 |
| [NEW] | COL-16 | #0084D5 | Thuật ngữ khoá trong thân. Khác COL-11 (G: 132 so với 158) |
| [NEW] | COL-17 | đo #93C974–#93C975 ≈ **COL-03!70!white** | Ô vuông H2. Màu tính ra là (149,203,108), đo được (147,201,116), lệch kênh B 8 đơn vị. Việc đổi theo màu chương: HYPOTHESIS |
| [REFINED] | COL-11 | đo #00A0EE | Thêm vai trò: **mọi đường kẻ bảng** |
| [REFINED] | COL-10 | #E95815 | Thêm vai trò: toàn bộ hộp Essential Ideas. Ở Chapter 1 màu này **không** theo màu chương, nên cố định `[ESTIMATED]` (WL-27) |
| [REFINED] | COL-03 | đo #67B52C | Ô mở chương, tiêu đề chương, tiêu đề mục |
| [PROMOTED] | COL-12 | #4BAD32 (nhãn), #48AE33 (móc) | Thêm chữ H-NOS. Khác COL-03 ngay trên cùng một trang: ESTIMATED → EXACT (là hai màu riêng) |
| [PROMOTED] | COL-14 | #5B5B5E | Màu riêng, 2 phần đo được |

## §2.2 Chữ
Cỡ ghi dưới đây là cỡ **font thay thế** (SSP = Source Sans Pro, EBG = EB Garamond) cho cùng độ rộng dòng. Tất cả `[ESTIMATED]`.

| Thẻ | ID | Font, màu | Cỡ / leading (bp) | Mốc đo (px) |
|---|---|---|---|---|
| [NEW] | TYP-CH-NUM | SSP Bold, trắng | ≈64 | Chữ số cao 109 |
| [NEW] | TYP-CH | SSP Bold, màu chương. Cùng cỡ TYP-TOC-TITLE | 24.8 | Cap 44; dòng rộng 927 |
| [NEW] | TYP-ESS-LABEL | Sans cực đậm, hơi hẹp, trắng, IN HOA. Thử SSP Black | 16.7 (khớp rộng); 17.7 (khớp cap) | Cap 30; rộng 333. Tên font: HYPOTHESIS |
| [NEW] | TYP-ESS-BODY | SSP Regular, đen | 10.3 / 11.15 | Cap 17 |
| [NEW] | TYP-SEC | SSP Regular (**không đậm**), màu chương | 18.2 | Cao chữ số 33 |
| [NEW] | TYP-SEC-SUB | SSP Italic, đen | 10.9 / 13.3 | Cap 20 |
| [NEW] | TYP-H-NOS | SSP Bold, COL-12 | 10.6 / 12 | Cap 18 |
| [NEW] | TYP-KEYTERM | Serif đậm (≈ EBG SemiBold), COL-16 | = TYP-BODY | |
| [NEW] | TYP-CAP-LABEL | Sans Bold, đen | ≈8.8 theo cap (khớp rộng bằng SSP Bold chỉ 7.7) | Cap 16 |
| [NEW] | TYP-CAP-DESC | Sans Regular, đen | 8.9 / 12 | |
| [NEW] | TYP-TAB-HEAD | Sans Bold, đen | ≈8.5 / 10 | |
| [NEW] | TYP-TAB-BODY | Sans Regular, đen | 8.0–8.5 (chốt 8.3) / 10.1 | 2 dòng đo |
| [REFINED] | TYP-H-FM | Nay là **H2 chung** cho FM và thân chương | 14 (đo lại 14.35) | Cap 24 |
| [REFINED] | TYP-H-NAME | Nay là **H3 xám chung** | 12.3 (đo 12.1 và 12.5) / 12 | Cap 20 |
| [PROMOTED] | TYP-BODY | Đo lại 10.8–10.9 trên 2 dòng, giữ 10.7–10.8 / 12 | | ESTIMATED, 2 phần |

## §2.3 Hình học `[EXACT]` px
| Thẻ | ID | Thông số |
|---|---|---|
| [NEW] | GEO-07 | Bullet Essential Ideas: vuông 13 px (5.1 bp), COL-10, đáy trên baseline. Nhỏ hơn GEO-04 (15 px) |
| [NEW] | GEO-08 | Tab cùng thanh cam: xem CMP-23. Hai góc trên bo **r = 26 px (10.1 bp)**; các góc khác vuông |
| [NEW] | GEO-09 | Rule đáy Essential Ideas: y = 577→582.2, dày 5.2 px (**2.0 bp**), x = 390→1403 |
| [NEW] | GEO-10 | Rule bảng: đậm 2.75 px (**1.07 bp**), mảnh 1.4 px (**0.55 bp**) |
| [REFINED] | GEO-05 | Ô H2: 21–22 × 22 px; màu đổi theo ngữ cảnh (FM: COL-02; chương: COL-17) |
| [REFINED] | GEO-06 | Hộp 237×45 px ở trang chương (CF-05). Thanh rộng 6 px, dài biến thiên |

## §3.3 Trang mở chương

### [REFINED] CMP-01 · Ô mở: biến thể "chương có số"
- **Cấu tạo:** x = 132→368, y = 0→244 (**92.1 × 95.2 bp**), màu chương. Số chương TYP-CH-NUM màu trắng: hộp mực x = 229→291, y = 104→213.
- **Đánh số:** số Ả Rập trần, không có chữ "Chapter".
- **Hành vi:**
  - **Baseline số chương trùng baseline tiêu đề chương (213)** `[EXACT]`.
  - Tâm hộp mực của số "1" ở x = 260, tâm ô ở 250. Quy tắc canh ngang (theo advance width hay toạ độ cố định) là `[HYPOTHESIS]`.
  - Số 2 chữ số chưa có mẫu.

### [PROMOTED] CF-02 · Parity khối mở
- Trang mở chương recto đặt ô **đúng cột lề** (x = 132).
- Nhận định "khối mở FM bị đảo parity là lỗi": HYPOTHESIS → **ESTIMATED**.
- Quy tắc: lớp chương luôn đặt đúng parity. `compat-source` chỉ áp cho 2 trang mở FM.
- Verso chưa kiểm (WL-28).

### [CONFLICT] CF-08 · Trang mở chương khác trang mở FM
| Thông số | Mở FM | Mở chương |
|---|---|---|
| Rộng ô | 231 px | 236 px |
| Cao ô | 244–245 | 244 |
| Baseline tiêu đề | 227–228 (88.7 bp) | **213 (83.1 bp)** |
| Màu | COL-02 | màu chương |

- **Nguyên nhân:** hai master khác cấp `[ESTIMATED]`.
- **Quy tắc:** hai bộ tham số riêng, không dùng chung hằng số.

### [NEW] CMP-22 · Tiêu đề chương
- **Cấu tạo:** TYP-CH, 1 dòng, canh trái tại gốc cột chữ (mực từ x = 395 do khoảng đệm chữ M), baseline 213. Cách đáy ô 31 px. Không rule.
- **Đánh số:** số nằm trong CMP-01.
- **Hành vi:** trang mở **không header, footer, folio** (3/3 trang mở: EXACT). Mẫu rộng 927/1012 px. Tiêu đề dài hơn cột: chưa có mẫu.
- **LaTeX:** `\titleformat{\chapter}` hoặc `\@makechapterhead` tự viết, dùng `\thispagestyle{empty}`. Ô vẽ bằng overlay theo toạ độ trang.

## §3.5 Khối nội dung

### [NEW] CMP-23 · Hộp ESSENTIAL IDEAS
- **Cấu tạo** (px từ góc trên trái trang, recto; **không khung bên, không nền thân**):

| Phần | Toạ độ |
|---|---|
| Tab | x 390→790 (156 bp), y 282→336.4; hai góc trên r = 26 |
| Thanh ngang | x 390→1403, y 313→336.4 (9.1 bp), đầu phải vuông |
| Nhãn "ESSENTIAL IDEAS" | mực x 419→751, baseline 323, trắng. Đệm trái 29 |
| Bullet | GEO-07 tại x = 391; chữ treo ở +30 px (**11.5 bp**) |
| Rule đáy | GEO-09 |

  Mép trái tab ở 390, thanh kết thúc ở 1403, tức rộng bằng cột chữ (±1 px).
- **Đánh số:** không. Một hộp mở đầu chương, 3 ý. Số ý có thể thay đổi.
- **Hành vi:**
  - Không nằm trong cột lề. Dùng sans, khác thân bài dùng serif.
  - Leading VR-26, không cộng `itemsep`.
  - Mép phải chữ so le, dài nhất 1400.
  - Ngắt trang: không có mẫu; đề xuất cấm ngắt `[HYPOTHESIS]`.
- **LaTeX:** TikZ. Đường bao dưới đây **đã dựng thử và so pixel**: không tính vùng chữ nhãn, IoU = 0.984. Phần sai lệch chủ yếu là đáy dưới tab, nơi bản gốc phủ thêm khoảng 1 px. Rule đáy đạt IoU = 1.000. Thân hộp dùng `ibitem` với `itemsep=0pt`.

```latex
\begin{tikzpicture}[x=0.390057bp,y=-0.390057bp] % đơn vị = px gốc
\fill[ibC8] (390,336.4) -- (390,308)
  .. controls (390,293.64) and (401.64,282) .. (416,282) -- (764,282)
  .. controls (778.36,282) and (790,293.64) .. (790,308) -- (790,313)
  -- (1403,313) -- (1403,336.4) -- cycle;
\fill[ibC8] (390,577) rectangle (1403,582.2); % rule đáy; thực tế đặt sau nội dung
\end{tikzpicture}
```
Trong bản thử, toạ độ được neo vào `current page.north west`. Bản dùng thật cần tách đầu hộp và rule đáy để chiều cao thân co giãn theo nội dung.

## §3.4 Phân cấp tiêu đề trong chương

| Cấp | Thành phần | Nhận dạng |
|---|---|---|
| L0 | CMP-22 | Sans đậm 24.8, màu chương |
| L1 | CMP-24 | Sans thường 18.2, màu chương, có số `C.s` |
| L2 | CMP-17 | Sans thường 14, đen, có ô vuông |
| L3 | CMP-18 | Sans thường 12.3, xám |
| Chủ đề NoS | CMP-25 | Sans đậm 10.6, COL-12 |

### [NEW] CMP-24 · Tiêu đề mục kèm phụ đề "essential idea"
- **Cấu tạo:** `1.1 Title` (TYP-SEC), tiếp **cùng dòng** là ` – <câu>` (TYP-SEC-SUB). Hai phần chung baseline. Dòng phụ đề tiếp theo về mép trái cột chữ, không thụt treo.
- **Đánh số:** `chương.mục`, một khoảng trắng, không dấu chấm cuối.
- **Hành vi `[EXACT]`:**
  - Phụ đề lặp lại ý thứ nhất trong CMP-23, nhưng **viết thường chữ đầu và bỏ dấu chấm cuối**.
  - Nối bằng en dash có khoảng trắng.
  - Không rule, không ô vuông.
  - Quan hệ "mục s ↔ ý thứ s" mới có 1 mẫu: `[HYPOTHESIS]`.
- **Giữ cùng trang** với tiêu đề hoặc đoạn kế tiếp `[HYPOTHESIS]`.
- **LaTeX** (chưa biên dịch thử): macro `\ibsection{title}{idea}` dựng **một đoạn**, `\baselineskip=13.3bp`, ghi `title` (không kèm idea) vào ToC và mark. Nên nhập `idea` một lần rồi dùng cho cả CMP-23 và CMP-24, truyền sẵn dạng viết thường vì không nên tự đổi hoa/thường (có danh từ riêng).

### [REFINED] CMP-17 · H2 có ô vuông
- Biến thể trong chương: ô COL-17, chữ đen; gốc chữ ở +45 px (khớp +17.2 bp).
- Mẫu: "Fundamental and derived SI units". Đoạn sau không thụt `[PROMOTED: EXACT]`.

### [REFINED] CMP-18 · H3 xám
- Mở rộng từ "tên tác giả" thành H3 chung. Mẫu: "The fundamental units of measurement". Khoảng +7 / +3 khớp.

### [NEW] CMP-25 · Tiêu đề chủ đề Nature of Science
- **Cấu tạo:** TYP-H-NOS tại gốc cột chữ, **chung baseline với nhãn CMP-19** (979).
- **Đánh số:** không. Mẫu: "Common terminology".
- **Hành vi:** VR-31; đoạn sau không thụt. Luôn đi cặp với CMP-19 trong mẫu này. Trường hợp dùng riêng: chưa thấy.
- **LaTeX:** môi trường `ibNoS{<chủ đề>}`, sinh cả nhãn lề, tiêu đề, và thanh móc.

## §3.11 Cột lề

### [REFINED] CMP-19 · Nhãn NoS trong thân chương
- Hộp x 132→369, y 950→995; chữ nhãn ở đúng vị trí ngang như Phần 2 (bắt đầu 144), baseline 979.
- Thanh x 132→138, từ đáy hộp tới **y = 1392**. Nội dung gắn nhãn gồm 2 đoạn (1018→1392).
- Đoạn H3 xám ở 1441 nằm ngoài thanh.
- **Quy tắc `[ESTIMATED]`:** đáy thanh = baseline dòng cuối của môi trường.
- **LaTeX:** lấy toạ độ đầu và cuối bằng `\tikzmark` hoặc `zref-savepos` (2 lượt biên dịch), hoặc dùng `tcolorbox` `breakable` với `borderline west`. Khi ngắt trang: chưa có mẫu.

### [CONFLICT] CF-05 · Bề rộng hộp NoS: 227 px (Intro) so với 237 px (chương)
- **Nguyên nhân:** trang chương làm hộp trải gần bằng ô mở (236 px). Intro có thể dùng master khác hoặc co tay `[HYPOTHESIS]`. Chữ bên trong không dịch.
- **Quy tắc:** mặc định 237 px (92.4 bp); Intro ghi đè 227.

### [CONFLICT] CF-06 · Độ dài thanh móc
- Intro: thanh dừng ở dòng 3 trong item 6 dòng. Chương 1: thanh chạy tới dòng cuối.
- **Nguyên nhân:** Intro chỉ minh hoạ hình dạng nhãn, không đánh dấu một khối nội dung `[HYPOTHESIS]`.
- **Quy tắc:** theo Chương 1. Intro dùng tham số độ dài thủ công 24.2 bp.

### [CONFLICT] CF-07 · Icon địa cầu lệch ngang
| | Intro (recto) | Chương 1 (recto) |
|---|---|---|
| x | 312→366 | **299→353** |
| y so với baseline dòng đầu | −21 / +34 | −18 / +36 |
| Kích thước | 54×55 | 54×54 |

- **Nguyên nhân:** đặt tay theo từng trang `[HYPOTHESIS]`. Dòng neo ở Chương 1 là đoạn đầu sau H2, không phải item danh sách.
- **Quy tắc:** `\ibMargin[x=…]`. Mặc định trang chương mép phải 353 px; đỉnh = baseline − 18..21 px.
- Quy tắc "icon canh phải ở x ≈ 366–369" của Phần 2 chỉ còn đúng trong Intro.

## §3.9 Bảng

### [NEW] CMP-26 · Caption bảng đặt ở lề
- **Cấu tạo:** nằm trong cột lề, mép trái x = **148** (bằng mép trái bảng, thụt 16 px = 6.2 bp so với khối).
  - Dòng 1: ô vuông COL-15 15 px (kích thước GEO-04), đáy trên baseline; "Table 1.1" (TYP-CAP-LABEL) bắt đầu ở x ≈ 174–175.
  - Dòng 2: mô tả (TYP-CAP-DESC), về lại x = 149.
- **Đánh số:** `Table C.n`. Reset theo chương `[HYPOTHESIS]` (mới có 1.1). Mô tả không có dấu chấm cuối. Văn bản tham chiếu viết `Table 1.1`.
- **Hành vi `[EXACT]`:** hai baseline caption **trùng hai baseline thân bài cuối cùng trước bảng** (1573, 1604). Tức caption **canh đáy** và nằm ngay trên bảng. Mô tả dài hơn 2 dòng: chưa có mẫu; đề xuất đẩy caption lên, giữ đáy cố định `[HYPOTHESIS]`.
- **LaTeX:** không dùng `\caption` mặc định. Đặt một `\parbox[b]` qua `\llap` ngay trên dòng đầu bảng, dùng `\refstepcounter{table}`.

### [NEW] CMP-27 · Bảng dữ liệu toàn khổ
- **Cấu tạo:** x = **147.5→1403** (**489.7 bp**), tức chiếm cả cột lề. Không nền, không đường dọc.
- **Rule (COL-11), toạ độ tâm đã hiệu chỉnh:** đậm tại y = 1623.0 và 1654.1 (trên và dưới hàng tiêu đề); mảnh tại 1685.2, 1742.5, 1799.5, 1856.8, 1887.9, 1945.0. **Rule đáy là nét mảnh.**

| Cột | Gốc chữ từ mép trái bảng | Rộng cột | Canh |
|---|---|---|---|
| Quantity | 17 px = 6.6 bp | 217 px = 84.7 bp | trái |
| Name | 233.5 = 91 bp | 107 = 41.7 bp | trái |
| Symbol | tiêu đề 340.5 = 132.8 bp; **giá trị 358 = 139.6 bp** | 104 = 40.6 bp | trái; giá trị thụt thêm 17–18 px so với tiêu đề |
| Definition | 444.5 = 173.4 bp | tới mép phải: 811 = 316 bp | trái, ragged |

Bề rộng cột suy từ gốc chữ `[ESTIMATED]`.

- **Công thức chiều cao hàng `[EXACT]` ±1 px:** hàng n dòng cao `31 + 26·(n−1)` px.
  - Baseline đầu cách rule trên ≈ 24 px (9.4 bp).
  - Baseline cuối cách rule dưới ≈ 7 px (2.7 bp).
  - Leading trong ô 26 px (10.1 bp).
- **Đánh số:** qua CMP-26.
- **Hành vi:** các ô **canh đỉnh**. Mẫu nằm ở đáy trang. Ngắt bảng qua trang: chưa có mẫu.
- **Gợi ý LaTeX** (chưa biên dịch thử cả bảng): `tabularray` (`tblr`) hoặc `array` cùng `colortbl`; khai báo rule 1.07 bp và 0.55 bp màu COL-11; dịch trái bằng `\hspace*{-95.3bp}` (từ cột chữ 391 về 147.5 px). **Toạ độ rule đã dựng thử bằng TikZ:** độ dày lệch ≤ 0.3 px so với bản gốc. Hai rule đầu lệch tâm 0.6 px ở bản thử đầu; bảng trên đã ghi giá trị hiệu chỉnh.

## §3.2 Header và trang đệm

### [PROMOTED] CMP-11 recto: HYPOTHESIS → EXACT (FM) [FULL-p9]
- Rule 132→1403, y 137→143. "Contents" mực 1305→1402. Folio "ix" mực 1439→1461 (mép ngoài cách mép giấy **108 px**).
- **Chỉ có một bộ bên phải.** Toạ độ trùng bộ `Contents v` ở TOC.
- Do đó cặp bên trái ở TOC trang v là **phần thừa của bản gốc**: HYPOTHESIS → ESTIMATED.

### [CONFLICT] CF-09 · Trang trống `ix` vẫn mang header "Contents" [FULL-p9]
- **Quan sát:** trang không có nội dung, đứng sau Introduction, nhưng chạy chữ "Contents".
- **Nguyên nhân khả dĩ:** gán nhầm master của mục lục cho trang đệm `[HYPOTHESIS]`.
- **Quy tắc:** trang trống FM **không** xoá header (giống `\cleardoublepage` mặc định của LaTeX). Mark lấy theo phần hiện hành; muốn giống bản gốc thì ghi đè bằng `compat-source`.

## §4. Vi chi tiết

| Thẻ | ID | Chi tiết `[EXACT]` |
|---|---|---|
| [REFINED] | MIC-01 | Phụ đề mục dùng en dash **có khoảng trắng** (` – `), khác khoảng số `1–8` |
| [NEW] | MIC-15 | Nhóm hàng nghìn bằng **khoảng trắng**, không dấu phẩy: `299 792 458`, `9 192 631 770`. Năm viết liền: `1960`. Thập phân bằng dấu chấm: `273.16` |
| [NEW] | MIC-16 | `2 × 10⁻⁷N`: dùng dấu `×` có khoảng cách; **không có khoảng trước đơn vị N** (đúng như bản gốc, trái quy ước SI). Giữ trong nội dung, không đưa vào `.cls` |
| [NEW] | MIC-17 | Trích dẫn dùng **ngoặc đơn kép kiểu Anh** ‘…’ (‘true value’, ‘fundamental’, ‘Système International’) |
| [NEW] | MIC-18 | Thuật ngữ khoá ở lần định nghĩa: đậm và COL-16. Dấu câu theo sau giữ đen. Khác MIC-11 (đậm đen ở Intro) |
| [NEW] | MIC-19 | Tên đơn vị viết thường (`metre`, `kelvin`); ký hiệu đơn vị đứng (`m`, `kg`, `A`, `K`, `mol`) |

## §5. Quy tắc ẩn và ngoại lệ

- **[NEW] Phân vai font:** sans cho khung chương (Essential Ideas, tiêu đề, bảng, caption, nhãn lề); serif cho thân bài.
- **[NEW] Hai nhóm màu:**
  - **Theo chương:** ô mở, tiêu đề chương, tiêu đề mục, tint H2.
  - **Theo chức năng:** Essential Ideas cam, NoS xanh lá, thuật ngữ xanh dương, bảng cyan, caption đỏ.

  Chapter 1 dùng COL-03 gần với COL-12, nên cần trang của chương khác để xác nhận cách phân nhóm (WL-27).
- **[NEW]** Ba cỡ ô vuông: 13 px (Essential Ideas), 15 px (bullet, caption), 22 px (H2). Tất cả đứng trên baseline.
- **[NEW]** Hai vật thể được vượt khỏi cột chữ: nhãn/icon (trong cột lề) và bảng toàn khổ.
- **[NEW] Nội dung gốc đáng ngờ:** OCR đọc ký hiệu giây là `S` hoa, nhưng ảnh cho thấy chữ `s` thường. Phải gõ lại chữ từ ảnh, không dùng lớp OCR.

---

## C. SCL v3 (DELTA)

### C1. Registry

| ID | Tên | Thông số chốt (px gốc; × 0.39006 = bp) | Trạng thái | Thao tác |
|---|---|---|---|---|
| PAGE-02 | Lưới | lề từ 132; chữ 391→1403 | EXACT | PROMOTED |
| PAGE-04 | Đáy trang | nét thấp nhất ≈1946 | EXACT | REFINED |
| VR-16, 21..23 | Cộng dồn trong chương | khớp FM | EXACT | PROMOTED |
| VR-24..32 | Nhịp trang mở chương | 69 / 31 / 28.6 / 10 / 88 / 34 / 63 / 46+39 / 19 | EXACT | NEW |
| COL-03, 10, 11 | Mở rộng vai trò | giữ HEX | ESTIMATED | REFINED |
| COL-12, 14 | Màu riêng | #4BAD32, #5B5B5E | EXACT (tách màu), HEX ESTIMATED | PROMOTED |
| COL-15 / 16 / 17 | Caption đỏ / thuật ngữ / tint H2 | #E0001B / #0084D5 / COL-03!70!white | ESTIMATED | NEW |
| TYP-CH-NUM, CH | Số, tên chương | SSP B ≈64; 24.8 | ESTIMATED | NEW |
| TYP-ESS-LABEL / BODY | Essential Ideas | Black ≈16.7; R 10.3/11.15 | ESTIMATED (tên font HYPOTHESIS) | NEW |
| TYP-SEC / SEC-SUB | Mục, phụ đề | R 18.2; It 10.9/13.3 | ESTIMATED | NEW |
| TYP-H-NOS, KEYTERM | NoS, thuật ngữ | B 10.6 COL-12; serif đậm COL-16 | ESTIMATED | NEW |
| TYP-CAP-LABEL / DESC | Caption | B ≈8.8; R 8.9/12 | ESTIMATED | NEW |
| TYP-TAB-HEAD / BODY | Bảng | B ≈8.5; R 8.3/10.1 | ESTIMATED | NEW |
| TYP-H-FM, H-NAME | H2, H3 chung | 14; 12.3 | ESTIMATED | REFINED |
| TYP-BODY | Thân | 10.7–10.8/12 | ESTIMATED | PROMOTED |
| GEO-05, 06 | Ô H2, móc | tint theo chương; hộp 237 | EXACT (px) | REFINED |
| GEO-07..10 | Bullet ESS, tab r26, rule ESS 5.2, rule bảng 2.75/1.4 | | EXACT (px) | NEW |
| CMP-01 | Ô mở, biến thể có số | 132→368 × 0→244; baseline số 213 | EXACT | REFINED |
| CMP-11 | Header recto FM | chữ sát đầu rule; folio cách mép 108 | EXACT [FULL-p9] | PROMOTED |
| CMP-17, 18 | H2 ô tint, H3 xám | như trên | EXACT | REFINED |
| CMP-19 | Nhãn NoS | 132→369; móc tới baseline cuối | ESTIMATED (quy tắc) | REFINED |
| CMP-22 | Tiêu đề chương | baseline 213 | EXACT | NEW |
| CMP-23 | Essential Ideas | tab 390→790; bar 313→336.4; rule 577 | EXACT (px) | NEW |
| CMP-24 | Mục kèm essential idea | inline, ` – `, chữ thường | EXACT | NEW |
| CMP-25 | Chủ đề NoS | chung baseline với CMP-19 | EXACT | NEW |
| CMP-26 | Caption lề | canh đáy theo 2 dòng thân cuối | EXACT | NEW |
| CMP-27 | Bảng toàn khổ | 147.5→1403; hàng 31+26(n−1) | EXACT (px) | NEW |
| MIC-01, 15..19 | Vi chi tiết | xem §4 | EXACT | REFINED / NEW |
| CF-02 | Parity khối mở | chương đúng parity; FM lệch | ESTIMATED | PROMOTED |
| CF-05 / 06 / 07 | Rộng hộp / dài móc / x icon | tham số hoá, mặc định theo chương | HYPOTHESIS (nguyên nhân) | CONFLICT |
| CF-08 | Mở chương khác mở FM | hai bộ tham số | ESTIMATED | CONFLICT |
| CF-09 | Trang đệm "Contents ix" | giữ header | EXACT (quan sát) | CONFLICT |

### C1b. Global Rules

| ID | Quy tắc | Trạng thái | Thao tác |
|---|---|---|---|
| GR-05 | Màu theo chương áp vào thân chương (mới kiểm Ch 1) | EXACT (Ch 1) | PROMOTED |
| GR-10, 11 | 10.7/12, ragged-right, cộng dồn: áp cả thân chương | EXACT / ESTIMATED | PROMOTED |
| GR-12 | Cột lề trái: chứa nhãn, icon, caption | EXACT (recto) | REFINED |
| GR-13 | Mọi trang mở ẩn header/footer/folio. FM không ép recto; thân sách openright | EXACT; openright là HYPOTHESIS | REFINED |
| GR-15 | Màu chức năng cố định, tách khỏi màu chương | ESTIMATED | NEW |
| GR-16 | Số bảng `C.n` | EXACT (định dạng); HYPOTHESIS (reset) | NEW |
| GR-17 | Chữ nguồn lấy từ ảnh, không từ OCR | Quy ước | NEW |

### C2. Watchlist cho Phần 4

| ID | Cần kiểm chứng |
|---|---|
| WL-01 | Khổ in thật |
| WL-02 | Tên font (cả font nhãn Essential Ideas); ligature; số tabular; độ đậm serif |
| WL-03 | `\textheight`, lề dưới, footer trang thân thường |
| WL-05 | Bleed |
| WL-07 | Tiêu đề chương, mục, H2 dài 2 dòng |
| WL-08 | Header và folio trang thân (chẵn/lẻ), chữ chạy, màu rule |
| WL-14 | Worked example, câu hỏi tự đánh giá, Utilizations, Additional Perspectives, ToK; khả năng ngắt trang |
| WL-15 | Font toán, công thức hiển thị, đánh số, khoảng trên/dưới, in đơn vị trong thân |
| WL-16 | Hình, ảnh, đồ thị, caption hình, bộ đếm |
| WL-18 | Câu hỏi thi, đáp án |
| WL-19 | Backmatter |
| WL-20 | Appendix |
| WL-22 | Danh sách số, bullet cấp 2, bullet trong thân chương |
| WL-24 | Cột lề trên verso; quy tắc toạ độ ngang của icon |
| WL-27 | Ở chương khác Ch 1: Essential Ideas, NoS, thuật ngữ, bảng có giữ màu cố định không; tint H2 theo công thức nào |
| WL-28 | Openright, trang đệm, trang mở chương verso, số chương 2 chữ số |
| WL-29 | Dấu hiệu AHL ở mục và chương |
| WL-30 | Bảng ngắt trang, bảng hẹp trong cột chữ, caption lề dài |
| WL-31 | Quan hệ giữa mục s và ý thứ s trong Essential Ideas |

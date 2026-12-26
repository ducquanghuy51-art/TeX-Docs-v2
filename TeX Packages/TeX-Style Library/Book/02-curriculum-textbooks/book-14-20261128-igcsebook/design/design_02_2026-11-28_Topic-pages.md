# PHẦN 2 / N: TOPIC PAGES (DELTA so với SCL v1)

- **File nguồn:** `raw/2. …_Topic pages 1.pdf` (trang 2–3, Topic 1) và `raw/2. …_Topic pages 2.pdf` (trang 248–249, Topic 3). Dưới đây gọi là **T1** và **T3**.
- **Ngày lập:** 2026-11-28. **Chế độ sổ cái:** DELTA.
- **Phương pháp:** như Phần 1 (đọc vector, chữ và dấu cắt). Thêm: đọc content stream, ExtGState, mặt nạ trong suốt (soft mask) và so khớp pixel ảnh nền.
- **Quy ước:** đơn vị `bp`; gốc ở góc trên trái khổ trim; `y` là baseline. `L` là mép trái khung chữ: **trang chẵn L = 59.75, trang lẻ L = 56.00**. `[E]` = EXACT, `[ES]` = ESTIMATED, `[H]` = HYPOTHESIS.

---

# A. GIẢI MÃ WATCHLIST

| ID | Kết quả từ Phần 2 | Trạng thái |
|---|---|---|
| WL-01 Font | Thêm Times Ten LT Std (Roman, Italic), Courier Std (Regular, Bold, Oblique, SC700), Symbol, DIN Regular Italic. Chưa biết giấy phép và biến thể DIN | [OPEN] |
| WL-02 CMYK | Có bằng chứng mới: cả 4 trang đặt page group `/CS /DeviceCMYK`. Vẫn chưa có giá trị CMYK gốc | [OPEN] |
| WL-03 Trang lẻ | **Tab và folio: đối xứng gương, đã xác nhận.** Running head trang lẻ chưa thấy | [OPEN] (chỉ còn running head) |
| WL-04 Mở Topic/Chapter | **Mở Topic là một trang đôi chẵn–lẻ, đã xác nhận.** Mở Chapter chưa thấy | [OPEN] (chỉ còn mở Chapter) |
| WL-05 Chữ thân bài | Chưa có trang thân. Times Ten 8.5/10 chỉ là chữ của hộp Syllabus | [OPEN] |
| WL-06 Lề dọc | Trang mở: đỉnh nội dung 76.5, đáy 637.16 hoặc 645.02. Không suy ra được cho trang thân | [OPEN] |
| WL-07 Màu Topic | **Màu Topic tô panel và tab folio. Tab đổi màu nhưng không đổi vị trí** (T1 so với T3). Hộp Syllabus và thẻ lịch sử **không** đổi theo Topic. Head và tiêu đề mục chưa thấy | [OPEN] (một phần đã giải) |
| WL-08 Tint | Không có tint `xcolor`. Hiệu ứng dùng độ mờ đục (ảnh 50%, bóng 40% và 46%). Nền Syllabus là màu đặc riêng | [OPEN] |
| WL-09 Hộp, ngắt trang | Có hộp Syllabus **ngắt được qua trang**. Hộp bài tập và ví dụ chưa thấy | [OPEN] |
| WL-10 Toán | Có toán inline: Times Ten Italic + Symbol. Công thức display và phân số chưa thấy | [OPEN] |
| WL-11 Hình, caption | Có caption ảnh chân dung (TYP-CAP). Bảng, đồ thị và đánh số hình chưa thấy | [OPEN] |
| WL-12 … WL-16 | Không có dữ liệu mới | [OPEN] |

Chưa mục nào đạt [RESOLVED] trọn vẹn. Phần đã giải của WL-03, WL-04, WL-07 được đóng ở trên.

---

# B. NHẬT KÝ DELTA

## M0: Sản xuất in
- **[PROMOTED → E] GEO-01:** khổ trim và dấu cắt trùng Phần 1 trên cả 4 trang.
- **[NEW] M0-BLEED:** vùng cắt (clip) của ảnh nền là **544.25 × 714.33 = trim + 3mm ở trên, dưới và cạnh ngoài**. **Cạnh gáy cắt đúng tại trim, không bleed** `[E]`.
- **[NEW] M0-GROUP:** page group `DeviceCMYK` `[E]`. Trang TOC không có group.

## M1: Geometry, lưới, nhịp dọc

### [PROMOTED] GEO-02: lề gương, xác nhận ngoài TOC `[E]`
- Mép ngoài nét viền hộp Syllabus: trang chẵn 59.75 → 479.75, trang lẻ 56.00 → 476.00.
- Thẻ lịch sử trang lẻ: 56.00 → 476.00.

### [NEW] GEO-05: khuôn trang đôi mở Topic

| Khối | Trang | Neo |
|---|---|---|
| Panel tiêu đề CMP-10 | Chẵn | Trái = L, đỉnh = 76.5 |
| Syllabus CMP-12 | Chẵn (đáy) hoặc lẻ (đỉnh) | Mảnh đầu trên trang chẵn: đáy 637.16. Trên trang lẻ: đỉnh ngoài 76.5 |
| Thẻ lịch sử CMP-13 | Lẻ | **Neo đáy** `[ES]`, đáy 637.16 (T1) hoặc 645.02 (T3) |
| Tab folio CMP-08 | Cả hai | Như Phần 1 |

Khoảng trống giữa Syllabus và thẻ là 43.44 (T1) và 119.65 (T3). Khoảng này co giãn tự do để lộ ảnh nền.

### [NEW] RHY-02: nhịp trong panel `[E]`

| Phần tử | y | Δ so với phần tử trước |
|---|---|---|
| Đỉnh panel | 76.50 | |
| `TOPIC n` | 132.35 | 55.85 |
| Đường chấm 1 | 145.35 | 13.0 |
| Tên Topic | 196.35 | 51.0 |
| Đường chấm 2 | 223.35 | 27.0 |
| "Contents" | 262.35 | 39.0 |
| Dòng chương đầu | 278.35 | 16.0 |
| Các dòng sau, kể cả dòng gãy | | **16.0** |

Nhịp danh sách trong panel là 16bp, khác nhịp 13bp của TOC (RHY-01). Đây là ngữ cảnh khác, không phải mâu thuẫn.

### [NEW] RHY-03: nhịp hộp Syllabus (leading 10bp) `[E]`

| Chuyển tiếp | Δ |
|---|---|
| Đỉnh path → baseline "Syllabus" | 11.0 |
| Đỉnh path → đường chấm | 14.49 |
| Đường chấm → baseline mã đầu tiên | 11.5 |
| Mã `E1.x` → dòng thân đầu | 10 |
| Dòng → dòng trong cùng đoạn | 10 |
| Đoạn → đoạn trong cùng mục (`parskip` = 2) | 12 |
| Dòng cuối mục → mã kế (khoảng trước = 4) | 14 |
| Mảnh nối trang: đỉnh 76.5 → baseline đầu | ≈10.5 |
| Dòng cuối → đáy hộp (mảnh cuối) | 3.92 (T1), 5.78 (T3) |
| Dòng cuối → đáy mảnh bị ngắt (T1, trang chẵn) | 4.35 |

### [NEW] RHY-04: nhịp thẻ lịch sử `[E]`
- Đỉnh thẻ → baseline tiêu đề: **12.87** (giống nhau ở T1 và T3).
- Tiêu đề → dòng thân đầu: **13.0**.
- Thân: leading **10**, giữa hai đoạn **16** (`parskip` = 6), `parindent` = 0, căn trái không đều phải.
- Dòng cuối → đáy thẻ: 8.98 (T1), 6.77 (T3).
- Đáy ảnh → baseline caption: **13.4** (13.43 và 13.38). Leading caption 11.

## M2: Màu

| Thẻ | ID | Giá trị | HEX | Vai trò |
|---|---|---|---|---|
| [NEW] | COL-04 `sylAccent` | rgb .933, .387, 0 | `#EE6300` | Viền, đường chấm, tiêu đề và mã của Syllabus. **Cố định ở mọi Topic** (T1, T3). Trùng giá trị COL-T9 nhưng khác vai trò |
| [NEW] | COL-05 `sylPaper` | rgb 1, .991, .882 | `#FFFDE1` | Nền Syllabus |
| [NEW] | COL-06 `histInk` | rgb 0, .305, .618 | `#004E9E` | Tiêu đề thẻ lịch sử. Giống nhau ở T1 và T3. Trùng giá trị COL-T5 |
| [REFINED] | COL-01 | | | Thêm: chữ thân Syllabus, thẻ lịch sử, caption; màu bóng đổ |
| [REFINED] | COL-02 | | | Thêm: toàn bộ chữ và đường chấm trong panel, nền thẻ |
| [REFINED] | COL-T1, COL-T3 | | | Thêm: nền đặc panel và tab folio |

Mọi giá trị trên là `[E]` theo dữ liệu vector.

### [CONFLICT] CF-01: màu hiển thị khác màu vector
- **Hiện tượng:** vector ghi `#A6C700` và `#00A993`. Khi render bằng MuPDF, panel và tab lại ra `rgb(166,199,56)` (`#A6C738`) và `rgb(20,170,146)` (`#14AA92`). Chữ trong TOC không bị lệch.
- **Nguyên nhân:** trang Topic hoà trộn trong group DeviceCMYK, còn trang TOC không có group `[ES]`. Mức lệch phụ thuộc trình xem.
- **Quy tắc:** token giữ **giá trị vector**. Khi so khớp hình ảnh, so hai file trong cùng một trình xem và cùng cấu hình page group. Không "sửa" token theo màu lấy bằng eyedropper.

## M3: Typography

| Thẻ | ID | Font, cỡ/leading | Tracking | Màu |
|---|---|---|---|---|
| [NEW] | TYP-OP-TITLE | DIN Bold 36 (3.27× của 11) cho `TOPIC n` và tên Topic | 0 | COL-02 |
| [NEW] | TYP-OP-HEAD | DIN Bold 18, "Contents" | 0 | COL-02 |
| [NEW] | TYP-OP-CHLABEL | DIN Bold 11/16 | 0 | COL-02 |
| [NEW] | TYP-OP-CHTITLE | DIN Medium 11/16 | 0 | COL-02 |
| [NEW] | TYP-SYL-HEAD | DIN Bold 9 | 0 `[ES]` | COL-04 |
| [NEW] | TYP-SYL-CODE | DIN Bold 8.5 | 0 `[ES]` | COL-04 |
| [NEW] | TYP-SYL-BODY | Times Ten Roman 8.5/10 | **−20/1000 (−0.17bp)** | COL-01 |
| [NEW] | TYP-HIS-HEAD | Courier Std Bold 16 | 0 | COL-06 |
| [NEW] | TYP-HIS-BODY | Courier Std 8.5/10; Oblique cho tên sách | **−20/1000** | COL-01 |
| [NEW] | TYP-HIS-SC | CourierStd-SC700 5.95 (= 0.70 × 8.5), dùng cho "bce" | | COL-01 |
| [PROMOTED] | TYP-CAP | **DIN Regular Italic 9/11**. Phạm vi đã xác nhận: caption ảnh chân dung | 0 | COL-01 |
| [PROMOTED, một phần] | TYP-MATH | Biến: Times Ten Italic. Toán tử, π, quan hệ: Symbol. Số: font của chữ bao quanh | theo ngữ cảnh | COL-01 |
| [REFINED] | TYP-FOLIO | Xác nhận cho số Ả Rập: `2`, `3`, `248`, `249` | | COL-02 |

- **Bằng chứng tracking −20:** các span liền nhau chồng đúng 0.17bp. Courier có advance 0.6em = 5.10bp, nhưng đo được 4.937bp mỗi ký tự. Tiêu đề Courier 16 đo đúng 9.60bp mỗi ký tự nên tracking bằng 0.
- **TYP-BODY** vẫn chưa xuất hiện.

**[NEW] Chuỗi hiệu chuẩn bổ sung** `[E]`

| Chuỗi | Font | Rộng |
|---|---|---|
| TOPIC 1 | DIN Bold 36 | 126.83 |
| Coordinate geometry | DIN Bold 36 | 344.62 |
| Contents | DIN Bold 18 | 73.06 |
| Calculate a given percentage of a quantity. | Times Ten 8.5, −20 | 148.98 |
| simultaneous equations. | Courier Std 8.5, −20 | 113.56 |

`Chapter 10` (DIN Bold 11) đo lại được 54.48, khớp Phần 1.

**Font thay thế** `[H, chưa thử]`: TeX Gyre Termes cho Times Ten (Times Ten là bản cắt khác, độ rộng sẽ lệch), TeX Gyre Cursor cho Courier Std. Khi dùng `fontspec`, tracking −20 tương ứng `LetterSpace=-2.0`.

## M4: Nét, hình học, hiệu ứng

### [REFINED] STR-01 và [NEW] STR-02, STR-03: một công thức chung `[E]`
Với path dài `S` (từ tâm chấm đầu đến tâm chấm cuối) và nét `w`:

**N = round(S / 2w); bước p = S / N; số chấm = N + 1; dash `[0 p]`; đầu nét tròn.**

| ID | Dùng ở | w | Màu | S → p (số chấm) |
|---|---|---|---|---|
| STR-01 | Running head TOC | 2 | COL-03 | 418 → 3.981 (106) |
| STR-02 | Hai đường kẻ panel | 4 | COL-02 | T1: 316.43 → 7.911 (41). T3: 356.24 → 7.916 (46) |
| STR-03 | Đường dưới "Syllabus" | 1 | COL-04 | 411 → 1.995 (207) |
| [NEW] STR-04 | Viền Syllabus | 1, liền, miter, butt | COL-04 | Tâm nét lùi 0.5 vào trong khung chữ |

### [NEW] SHP-02: vát góc panel `[E]`
Vát **chỉ ở góc dưới phải**, 45°, hai cạnh **22.68 × 22.68 (8mm)**.

### [NEW] SHP-03: vát góc Syllabus `[E]`
Góc dưới phải, **12 × 12** (T3).

### [CONFLICT] CF-02: vát Syllabus của T1 là 12 × 8.77
- **Nguyên nhân khả dĩ:** đường path của mảnh nối trang bị kéo tay `[H]`.
- **Quy tắc:** mặc định 12 × 12. Cho phép tham số `chamfer-y` nếu cần sao đúng T1.

### [NEW] SHD-01, SHD-02: bóng đổ
Cả hai dùng màu đen, chế độ **Multiply**, mặt nạ luminosity 300dpi. Độ mờ đục `[E]`. Độ lệch và độ nhoè đo trên mặt nạ, sai số ±0.25 `[ES]`.

| ID | Cho | Độ đục | Lệch (x, y) | Độ nhoè |
|---|---|---|---|---|
| SHD-01 | Panel CMP-10 | **40%** | +5.7, +5.65 (≈ 2mm, 2mm) | 10–90% rộng 6.7; 2–98% rộng 9.6. Tương đương "size" ≈ 2mm |
| SHD-02 | Thẻ CMP-13 | **46%** | +1.9, +2.2 | Giống SHD-01 |

Bóng theo đúng hình, gồm cả góc vát. Hộp Syllabus **không có bóng**.

## M5: Header, footer, folio, tab
- **[PROMOTED H → E] CMP-08R:** tab trang lẻ nằm ở x = 456.16 → 476.00, mép ngoài trùng `L+420`. Số căn giữa tại x = 466.08. y của tab và baseline 667.22 giống trang chẵn.
- **[REFINED] CMP-08:** nền tab = COL-Tn trong thân sách, COL-03 ở đầu sách. Vị trí **không dịch theo Topic**, tức không phải kiểu thumb index bậc thang `[E cho T1, T3]`.
- **[NEW]** Trang mở Topic: **không running head, có folio và tab** trên cả hai trang `[E]`. Quy tắc này khác trang mở TOC (HR-05), vốn ẩn cả folio. Do đó cần hai pagestyle riêng.

## M7: Trang mở Topic

### [NEW] CMP-09: khuôn trang đôi mở Topic
- **Cấu tạo, thứ tự lớp từ dưới lên** `[E]`: ảnh nền CMP-11 → tab và folio → bóng → panel và chữ → Syllabus → bóng thẻ → thẻ → ảnh chân dung → chữ. Các khối ở hai trang không chồng nhau, nên chỉ cần giữ đúng thứ tự bên trong mỗi nhóm.
- **Đánh số:** trang chẵn là trang đầu. Trang đôi là 2–3 và 248–249.
- **Hành vi:** bố cục cố định đúng 2 trang. Chương đầu bắt đầu ở trang Topic + 2.
- **[PROMOTED H → E] HR-02:** trang mở Topic chiếm trọn trang đôi.
- **[REFINED] HR-01:** bắt đầu ở trang chẵn được xác nhận bằng bố cục ở 2 mẫu. Với 7 Topic còn lại, bằng chứng là số trang trong TOC.
- **LaTeX:** `\topicopener{...}`: ép sang trang chẵn (trang đệm, nếu phát sinh, dùng pagestyle trống `[H]`), đặt khối bằng toạ độ tuyệt đối (`tikz` overlay hoặc `textpos`).

### [NEW] CMP-10: panel tiêu đề Topic

| | T1 | T3 |
|---|---|---|
| Trái, đỉnh | 59.75, 76.5 | 59.75, 76.5 |
| Phải, đáy | 401.94, 448.86 | 450.71, 296.93 |
| Rộng × cao | 342.19 × 372.36 | 390.96 × 220.43 |
| Mép nhìn thấy của đường chấm (trái → phải) | 71.51 → 391.94 | 71.51 → 431.75 |
| Hở phải (panel − đường chấm) | 10.0 | 18.96 |
| Dòng chương cuối → đáy | 10.46 | 18.58 |

- **Cấu tạo:** nền đặc COL-Tn, SHP-02, SHD-01. Chữ căn trái tại **L + 11.76**. Mép trái đường chấm thẳng hàng với chữ; path bắt đầu tại L + 13.76.
- **Nội dung:** `TOPIC n` (viết hoa) → STR-02 → tên Topic → STR-02 → "Contents" → danh sách chương.
- **Dòng chương:** nối liền (run-in), **không tab**: `Chapter n` (Bold) + một khoảng trắng + tên + mã trong ngoặc `(E1.1, E1.3, E1.4)`. Độ rộng cột nhãn thay đổi theo số chữ số.
- **Dòng gãy:** thụt cố định **54.0** (x = 125.51). Điểm này không trùng đầu tên chương, nên là thụt treo cố định, không phải thụt theo nhãn `[E số đo]`. Mẫu T1 đẩy cả nhóm mã `(E1.5, E1.8)` xuống dòng 2.
- **Khác TOC:** không liệt kê mục investigation, không có số trang.
- **LaTeX:** path TikZ 5 đỉnh; danh sách dùng `\hangindent=54bp\hangafter=1`; bọc nhóm mã trong `\mbox`.

#### [CONFLICT] CF-03: kích thước panel không theo công thức
Rộng, cao, độ hở đường chấm và đệm đáy đều khác nhau giữa T1 và T3.
- **Nguyên nhân:** khung được chỉnh tay theo nội dung `[ES]`.
- **Quy tắc:** đưa `width`, `height`, `rule-right` thành tham số của từng Topic. Hai mẫu này chưa đủ để lập công thức tự động (WL-17).

#### [CONFLICT] CF-04: "Chapter 9" sai độ đậm
Chữ "Chapter" dùng DIN **Medium**, " 9" dùng DIN **Bold**. Chín dòng còn lại của T1 đều có nhãn Bold trọn vẹn.
- **Nguyên nhân:** lỗi áp kiểu ký tự trong bản gốc `[ES]`.
- **Quy tắc:** luôn Bold cả nhãn. Không tái tạo lỗi, trừ khi bạn yêu cầu bản sao nguyên trạng.

#### [CONFLICT] CF-05: tên Chapter 21 không thống nhất
Panel ghi "Straight**-**line graphs", còn TOC ghi "Straight line graphs".
- **Nguyên nhân:** lỗi biên tập `[ES]`.
- **Quy tắc:** dùng một nguồn dữ liệu cho tên chương, kèm trường ghi đè tuỳ chọn cho panel.

### [NEW] CMP-11: ảnh nền trang đôi
- **Cấu tạo:** **một ảnh liền trải hai trang** `[E]`. Hai nửa chồng nhau đúng 4px (2.16bp), và so khớp pixel cho sai khác nhỏ nhất tại đúng độ chồng đó.
- **Độ mờ đục 50% trên nền trắng** `[E]` (`ca = CA = 0.5`, blend Normal). Ảnh gốc bão hoà đầy đủ; vẻ phai màu **không** nằm trong file ảnh.
- **Đặt ảnh** (toạ độ trim của từng trang):

| | Nửa trái: x | Nửa phải: x | y | Mỗi nửa (rộng × cao) | Pixel |
|---|---|---|---|---|---|
| T1 | −8.50 → 536.78 | −1.13 → 544.15 | −8.50 → 706.94 | 545.28 × 715.44 | 1136 × 1491 |
| T3 | như T1 | như T1 | −9.60 → 706.56 | 545.28 × 716.16 | 1136 × 1492 |

- **Hành vi:** clip theo M0-BLEED. Ảnh trong PDF là 150dpi RGB. Bản gốc phải là ảnh có độ phân giải in và có quyền sử dụng; không dùng ảnh trích từ PDF mẫu.
- **LaTeX:** một file ảnh trang đôi, đặt hai lần với `trim`/`clip` trong `scope[opacity=0.5]`, đưa vào hook `shipout/background`.

## M9: Hộp nội dung

### [NEW] CMP-12: hộp Syllabus
- **Cấu tạo:** rộng bằng khung chữ (420, tính cả nét), nền COL-05, viền STR-04, góc SHP-03. Tiêu đề "Syllabus" tại **L+4** (TYP-SYL-HEAD). STR-03 chạy từ tâm L+4.5 đến L+415.5.
- **Lưới 2 cột:** cột 1 tại **L+4**, cột 2 tại **L+216** `[E]`. Rộng cột 200, khe 12 `[ES]` (khớp các dòng dài nhất sau khi trừ khoảng trắng cuối dòng). Căn trái không đều phải. Không có đường chia cột.
- **Mục:** mã `E<topic>.<k>` nằm trên dòng riêng, rồi đến thân. Hậu tố `(Ext only)` có thể nằm trong dòng mã (E1.17, cùng kiểu mã) hoặc đứng đầu đoạn thân (chữ Times thường).
- **Thứ tự đọc:** hết cột 1 → cột 2 → trang sau. Hai cột **không cân bằng bắt buộc**.
- **Ngắt trang** (T1) `[E]`:
  - Mảnh đầu: có viền trên, trái, phải; **đáy hở**; không vát; có tiêu đề.
  - Mảnh cuối: **đỉnh hở**; có viền trái, phải, đáy; có vát; **không lặp tiêu đề, không ghi "continued"**.
  - Nền kéo đến cạnh hở.
  - Hai mảnh nằm trên hai trang có L khác nhau, nên hộp dịch theo lề gương.
- **Không ngắt:** T3 là hộp trọn vẹn (viền 5 cạnh) ở đỉnh trang lẻ.
- **Giữ mục nguyên khối:** không mục nào bị cắt qua cột hay trang `[H cho quy tắc]`.
- **LaTeX:** `multicols` nằm trong `tcolorbox breakable` không ngắt được như mong muốn. Vì trang mở có bố cục cố định, nên viết `\sylfragment[open=none|top|bottom]{cột 1}{cột 2}` và **chia nội dung bằng tay**. Viền hở vẽ bằng TikZ.

### [NEW] CMP-13: thẻ lịch sử toán

| | T1 | T3 |
|---|---|---|
| Khung (trang lẻ) | x 56 → 476, y 418.37 → 637.16 | x 56 → 476, y 328.39 → 645.02 |
| Cao | 218.79 | 316.63 |

- **Cấu tạo:** chữ nhật trắng, rộng 420, **không viền, không vát, góc vuông**, SHD-02. Tiêu đề Courier Bold (ví dụ "Hindu mathematicians", "The French"). Không đánh số, không nhãn loại.
- **Lề trong ngang:** chữ bắt đầu tại **L+2.83 (1mm)**; dòng dài nhất kết thúc quanh L+417.3.
- **Bao chữ quanh ảnh:** các dòng bên cạnh ảnh và caption dùng cột hẹp (kết thúc tối đa x = 364.8 ở T1, 355.0 ở T3). Bên dưới caption, chữ trở lại toàn bề rộng (T3). Ở T1, chữ không dài đến mức cần trở lại.
- **Hành vi:** chiều cao theo nội dung; không ngắt trang `[H]`.
- **LaTeX:** `\parshape` hoặc gói `cutwin`; `wrapfig` khó khống chế qua nhiều đoạn. Cho phép ép ngắt dòng để khớp bản mẫu.

#### [CONFLICT] CF-06: đáy thẻ khác nhau (637.16 và 645.02)
- **Nguyên nhân:** T3 nhiều chữ hơn nên khung được hạ xuống `[H]`.
- **Quy tắc:** mặc định đáy 637.16, cho phép hạ tối đa 645.02 (còn cách đỉnh tab 12.6).

### [NEW] CMP-14: ảnh chân dung và caption

| | Ảnh (x, y) | Rộng × cao | Hở phải / hở đỉnh so với thẻ |
|---|---|---|---|
| T1 | 372.00 → 462.14, 426.66 → 562.36 | 90.14 × 135.70 | 13.86 / 8.29 |
| T3 | 369.42 → 470.42, 335.91 → 463.30 | 101.00 × 127.39 | 5.58 / 7.52 |

- **Cấu tạo:** ảnh ở góc trên phải, không viền, không bóng. Caption căn trái **thẳng mép trái ảnh**, 2 dòng, tên rồi đến năm sinh–mất trong ngoặc.
- **Đánh số:** không có "Figure n".
- **Hành vi:** kích thước và vị trí đặt tay cho từng ảnh `[ES]`.

## M10: Toán (một phần)
- **[NEW] MATH-01:** khoảng trắng quanh `=`, `+`, `×`, `≤` trong Syllabus là khoảng trắng chữ (≈2.13bp ở 8.5bp, đã tính tracking) `[E]`. Trong toán TeX, cần tinh chỉnh `\thickmuskip`, `\medmuskip` cho ngữ cảnh này.
- **[NEW] MATH-02:** nhóm định nghĩa tập hợp `A, B, C, D` **căn theo dấu `=`** (x ≈ L+25.4). Vế trái thụt khoảng 13.5 so với cột, leading 12. LaTeX: `aligned`.
- **[NEW] MATH-03:** kiểu viết tập hợp `{x: x is a natural number}`: dấu hai chấm không có khoảng trước. `(x,y)` không có khoảng sau dấu phẩy. Dùng ký tự `…` đơn.
- **[NEW] MATH-04:** chỉ số trên cỡ **5.7** (0.67×). Mũ `n` cao hơn baseline 2.8 trong Times. Mũ `2` cao hơn khoảng 2.7–2.8 trong Courier.
- **[NEW] MATH-05:** trong thẻ lịch sử, biến dùng Times Italic, toán tử dùng Symbol, nhưng `sin`, `cos` và chữ số **giữ Courier** `[E]`.

### [CONFLICT] CF-07: dị biệt toán và ký tự trong bản gốc

| Hiện tượng | Nguyên nhân `[ES]` | Quy tắc |
|---|---|---|
| `√2` gồm dấu căn vẽ bằng path và số "2" cỡ **9**, màu `#12120D` | Công thức được nhập như một đối tượng đồ hoạ | Dùng `\sqrt{2}` cỡ 8.5, màu COL-01 |
| Một dấu `)` trong `(x,y)` của tập B dùng DIN Regular | Lỗi áp font | Dùng font toán |
| Khoảng năm dùng dấu trừ Symbol `−` (cả thân và caption) | Nhập sai ký tự thay cho en dash | Mặc định `--`. Có tuỳ chọn sao nguyên trạng, vì bề rộng hai glyph khác nhau |
| "1300 ʙᴄᴇ" viết small caps, "500CE" viết hoa thường và dính số | Biên tập không nhất quán | Giữ theo dữ liệu nội dung, không tự động hoá |

## M12: Quy tắc ẩn mới

| Mã | Quy luật | Nhãn |
|---|---|---|
| HR-09 | Trang chẵn mang **định danh** (panel). Trang lẻ mang **nội dung đọc** (Syllabus nối tiếp và thẻ) | E (2/2 mẫu) |
| HR-10 | Syllabus bắt đầu ở đáy trang chẵn khi dài (17 mục, T1). Khi ngắn (6 mục, T3) thì nằm trọn ở đỉnh trang lẻ | Quan sát E, ngưỡng H |
| HR-11 | Mọi khối căn theo khung chữ. Chỉ ảnh nền được tràn bleed (tab cũng vậy, ở đáy) | E |
| HR-12 | Đỉnh panel và đỉnh ngoài Syllabus trang lẻ cùng ở y = 76.5 | E |

## M13: Kiến trúc triển khai (phác thảo, chưa biên dịch)

```latex
% #1 = x đầu, #2 = x cuối, #3 = y, #4 = độ dày (số, đơn vị bp), #5 = màu
% Gọi bên trong tikzpicture
\newcommand\dotrule[5]{%
  \pgfmathsetmacro\dotS{#2-#1}%
  \pgfmathtruncatemacro\dotN{round(\dotS/(2*#4))}%
  \pgfmathsetmacro\dotP{\dotS/\dotN}%
  \draw[#5,line width=#4bp,line cap=round,
        dash pattern=on 0bp off \dotP bp] (#1bp,#3bp)--(#2bp,#3bp);}
```

- **Độ chính xác số học:** `pgfmath` có thể lệch cỡ 0.001–0.01bp so với giá trị đo. Nếu cần chính xác hơn, tính bằng `\fpeval`.
- **Module đề xuất:** `igcse-tokens.sty` (màu, chữ, nét) → `igcse-opener.sty` (CMP-09 … CMP-14).
- **Bóng đổ:** `tikz` `shadows.blur` kết hợp blend mode Multiply là hướng thử đầu tiên `[H]`. Nếu không khớp profile ở bảng SHD, dùng ảnh mặt nạ bóng tự tạo.
- **Page group:** nếu cần giống màu hiển thị của mẫu (CF-01), đặt page group DeviceCMYK. LuaLaTeX cho phép can thiệp thuộc tính trang trực tiếp hơn `[H, chưa thử]`.

---

# C. SỔ CÁI NHẤT QUÁN: SCL v2 (DELTA)

## C1. Registry (chỉ dòng mới hoặc đổi)

| Thao tác | ID | Thông số cốt lõi | TT | Nguồn |
|---|---|---|---|---|
| PROMOTED | GEO-02 | Lề gương 56 / 59.75, rộng 420, đúng cả ngoài TOC | E | P2 |
| NEW | GEO-05 | Trang đôi: panel (chẵn, đỉnh 76.5); Syllabus; thẻ neo đáy (lẻ) | E; neo: ES | P2 |
| NEW | M0-BLEED | Clip: 3mm trên, dưới, ngoài; gáy không bleed | E | P2 |
| NEW | M0-GROUP | Page group DeviceCMYK | E | P2 |
| NEW | RHY-02 | Panel: y 132.35 / 145.35 / 196.35 / 223.35 / 262.35 / 278.35; list 16 | E | P2 |
| NEW | RHY-03 | Syllabus: leading 10; đoạn 12; mục 14; head 11; kẻ 14.49; mã đầu +11.5 | E | P2 |
| NEW | RHY-04 | Thẻ: head +12.87; thân +13; leading 10; đoạn 16; caption +13.4 / 11 | E | P2 |
| NEW | COL-04 | Syllabus accent `#EE6300`, cố định | E | P2 |
| NEW | COL-05 | Syllabus fill `#FFFDE1` | E | P2 |
| NEW | COL-06 | Tiêu đề thẻ `#004E9E` | E (2 mẫu) | P2 |
| REFINED | COL-T1, COL-T3 | Thêm nền panel và tab | E | P2 |
| NEW | TYP-OP-TITLE / OP-HEAD | DIN Bold 36 / DIN Bold 18, trắng | E | P2 |
| NEW | TYP-OP-CHLABEL / CHTITLE | DIN Bold 11 / DIN Medium 11, leading 16, trắng | E | P2 |
| NEW | TYP-SYL-HEAD / CODE / BODY | DIN Bold 9 / DIN Bold 8.5 / Times Ten 8.5/10, −20 | E | P2 |
| NEW | TYP-HIS-HEAD / BODY / SC | Courier Bold 16 / Courier 8.5/10, −20 / SC700 5.95 | E | P2 |
| PROMOTED | TYP-CAP | DIN Regular Italic 9/11 (caption chân dung) | E | P2 |
| PROMOTED | TYP-MATH | Times Ten Italic + Symbol (một phần) | E trong ngữ cảnh | P2 |
| REFINED | STR-01 | Thuộc công thức N = round(S/2w) | E | P2 |
| NEW | STR-02 / 03 / 04 | Chấm trắng w4 / chấm cam w1 / viền cam liền 1 | E | P2 |
| NEW | SHP-02 | Vát panel 8 × 8mm, 45° | E | P2 |
| NEW | SHP-03 | Vát Syllabus 12 × 12 (biến thể 12 × 8.77) | E; mặc định: quyết định | P2 |
| NEW | SHD-01 | 40% Multiply, lệch ≈2mm/2mm, size ≈2mm | độ đục E; hình học ES | P2 |
| NEW | SHD-02 | 46% Multiply, lệch ≈1.9/2.2, size ≈2mm | độ đục E; hình học ES | P2 |
| REFINED | CMP-08 | Tab đổi màu theo Topic, vị trí cố định | E | P2 |
| PROMOTED | CMP-08R | Tab trang lẻ x 456.16–476.00 (H → E) | E | P2 |
| NEW | CMP-09 | Khuôn trang đôi mở Topic, không running head, có folio | E | P2 |
| NEW | CMP-10 | Panel; chữ L+11.76; thụt treo 54; kích thước là tham số | E | P2 |
| NEW | CMP-11 | Ảnh liền trang đôi, độ đục 50% | E | P2 |
| NEW | CMP-12 | Syllabus 2 cột L+4 / L+216, ngắt trang cạnh hở | E; rộng cột 200, khe 12: ES | P2 |
| NEW | CMP-13 | Thẻ trắng rộng 420, SHD-02, chữ L+2.83 | E | P2 |
| NEW | CMP-14 | Ảnh chân dung góc trên phải, caption thẳng mép ảnh | E; kích thước theo từng ảnh | P2 |
| NEW | MATH-01…05 | Khoảng cách, căn theo `=`, tập hợp, chỉ số trên, trộn font | E | P2 |
| PROMOTED | HR-02 | Mở Topic = trang đôi (H → E) | E | P2 |
| REFINED | HR-01 | Xác nhận bố cục trang chẵn ở T1, T3 | E (2/9), còn lại theo TOC | P2 |
| NEW | HR-09…12 | Phân vai trang; vị trí Syllabus; căn khung; đỉnh 76.5 | xem M12 | P2 |

## C2. Global Rules thay đổi

| Thao tác | ID | Quy tắc | TT |
|---|---|---|---|
| REFINED | GR-06 | Mỗi Topic một màu. **TOC:** chỉ tô nhãn. **Trang mở:** tô panel và tab. Syllabus và thẻ dùng màu cố định | E |
| REFINED | GR-07 | DIN: định danh, nhãn, caption, folio. Officina: tên mục TOC. **Times Ten:** nội dung Syllabus. **Courier Std:** thẻ lịch sử. Câu "không serif" của v1 chỉ đúng cho TOC (khác ngữ cảnh, không phải mâu thuẫn thiết kế) | E |
| REFINED | GR-08 | Phong cách phẳng chỉ áp cho TOC. Trang mở dùng ảnh, độ trong suốt và bóng đổ | E |
| NEW | GR-10 | Đường chấm dùng chung công thức STR | E |
| NEW | GR-11 | Chữ thân serif và Courier dùng tracking −20 (mới xác nhận trong hộp và thẻ) | E |
| NEW | GR-12 | Lỗi bản gốc (CF-02, 04, 05, 07): mặc định chuẩn hoá, sao nguyên trạng là tuỳ chọn | Quyết định đề xuất |

## C3. Sổ mâu thuẫn

| CF | Tóm tắt | Cách xử lý |
|---|---|---|
| CF-01 | Màu render khác màu vector do group CMYK | Giữ token vector |
| CF-02 | Vát Syllabus 12×8.77 so với 12×12 | Mặc định 12×12 |
| CF-03 | Kích thước panel không theo công thức | Tham số hoá |
| CF-04 | "Chapter 9" sai độ đậm | Chuẩn hoá Bold |
| CF-05 | "Straight-line" so với "Straight line" | Một nguồn dữ liệu, có ghi đè |
| CF-06 | Đáy thẻ 637.16 so với 645.02 | Mặc định 637.16, tối đa 645.02 |
| CF-07 | `√2`, dấu `)`, dấu trừ trong năm, BCE/CE | Chuẩn hoá hoặc theo nội dung |

## C4. Watchlist cho Phần 3

| ID | Cần kiểm chứng |
|---|---|
| WL-01 | Giấy phép và biến thể của DIN, Officina Sans, Times Ten, Courier Std |
| WL-02 | CMYK hoặc spot gốc |
| WL-03 | Running head trang lẻ |
| WL-04 | Trang mở Chapter: ngắt trang, bố cục, ẩn head hay folio |
| WL-05 | Chữ thân, leading, `parindent`, `parskip`; Times Ten có phải TYP-BODY không |
| WL-06 | Lề trên và dưới, chiều cao khối chữ, `headsep`, cột lề ở trang thân |
| WL-07 | Màu Topic trên head, tiêu đề mục, hộp trong thân |
| WL-08 | Tint và tỷ lệ pha |
| WL-09 | Hộp ví dụ, bài tập; đánh số; ngắt trang |
| WL-10 | Công thức display, phân số, khoảng cách toán; font toán thân bài |
| WL-11 | Bảng, đồ thị, đánh số hình |
| WL-12 | Danh sách và nhãn câu hỏi |
| WL-13 | TOC: tên 2 dòng, giữ khối |
| WL-14 | Trang i, ii, v; Index; trang trắng đệm |
| WL-15 | Trang investigation |
| WL-16 | Icon, tham chiếu chéo, dấu kết thúc |
| WL-17 (mới) | Quy tắc kích thước CMP-10; tên Topic dài có xuống dòng không (ví dụ Topic 7). Cần thêm trang mở Topic |
| WL-18 (mới) | Mọi Topic có thẻ lịch sử không; COL-06 có cố định không (mới có 2 mẫu) |
| WL-19 (mới) | Ngưỡng và vị trí ngắt Syllabus; vát chuẩn của mảnh nối |
| WL-20 (mới) | Syllabus trên Topic 9 (màu Topic trùng COL-04) có đổi màu không |
| WL-21 (mới) | Tracking −20 có áp cho chữ thân sách không |

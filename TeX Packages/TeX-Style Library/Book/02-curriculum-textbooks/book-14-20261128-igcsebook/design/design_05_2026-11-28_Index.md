# PHẦN 5 / N: INDEX (DELTA so với SCL v4)

- **File nguồn:** `raw/5. …_Index.pdf`, 6 trang, **folio 544–549**. Folio 544, 546, 548 là trang chẵn; 545, 547, 549 là trang lẻ.
- **Ngày lập:** 2026-11-28. **Chế độ sổ cái:** DELTA.
- **Quy ước:** `bp`, gốc góc trên trái khổ trim, `y` là baseline. `L` = 59.75 (chẵn) hoặc 56.00 (lẻ). `[E]` EXACT, `[ES]` ESTIMATED, `[H]` HYPOTHESIS.

---

# A. GIẢI MÃ WATCHLIST

| ID | Kết quả từ Phần 5 | Trạng thái |
|---|---|---|
| WL-01 | Không có font mới. Index dùng DIN (Light, Medium, Regular, Regular Italic) và Symbol | [OPEN] |
| WL-02 | Không có dữ liệu CMYK | [OPEN] |
| WL-10, WL-11 | Không có dữ liệu | [OPEN] |
| WL-13 | Không có dữ liệu về TOC | [OPEN] |
| WL-14 | **Đã giải mã Index.** Trang i, ii, v và trang trắng đệm vẫn chưa thấy | [OPEN] (chỉ còn các trang này) |
| WL-15 | Index trỏ các investigation tới nhiều trang (ví dụ 96–99). Chưa thấy bố cục | [OPEN] |
| WL-16 | Đã có tham chiếu chéo kiểu *see also* trong Index. Chưa thấy tham chiếu chéo trong thân sách | [OPEN] |
| WL-17, WL-19, WL-20 | Không có dữ liệu | [OPEN] |
| WL-18 | Có bằng chứng gián tiếp: cả 9 Topic có mục từ lịch sử trỏ vào trang "mở Topic + 1" (xem HR-22). Màu COL-06 ở 7 Topic còn lại chưa thấy | [OPEN] (một phần) |
| WL-22, WL-24, WL-25 | Không có dữ liệu | [OPEN] |
| WL-23 | Index có một đường chấm dọc **màu xám** ở mép ngoài. Ý nghĩa đường xanh COL-07 vẫn chưa rõ | [OPEN] |
| WL-27 | Đã đối chiếu thuật ngữ in đậm của Chapter 1 với Index (xem CMP-20) | **[RESOLVED]** |
| WL-29 | Thêm đáy cột Index: 641.32 (trang tiếp), 647.22 (trang mở). Không kết luận được cho thân sách | [OPEN] |
| WL-30 … WL-34 | Không có dữ liệu | [OPEN] |

---

# B. NHẬT KÝ DELTA

## M1: Geometry, lưới, nhịp dọc

### [NEW] GEO-09: lưới Index
- **3 cột** trải hết khung chữ **L → L+420**. Không có cột lề.
- Mép trái cột: **L+0, L+144, L+288** (bước **144**) `[E]`.
- Rộng cột **132**, khe **12** `[ES]`: 3×132 + 2×12 = 420, và dòng rộng nhất đo được là 132.0.
- Không có đường chia cột. Căn trái không đều phải.

### [NEW] RHY-09: nhịp Index

| Chuyển tiếp (baseline → baseline) | Δ | Nhãn |
|---|---|---|
| Mục → mục, mục → dòng gãy | **11.0** (836/836 cặp, sai số ±0.05) | E |
| Mục → chữ cái đầu nhóm | **21** (đo 21.0–21.2) | E |
| Chữ cái đầu nhóm → mục đầu | **14** | E |

### [NEW] GEO-10: neo dọc cột

| | Trang mở (544) | Trang tiếp |
|---|---|---|
| Baseline đầu, dòng 9bp | 95.14 / 95.22 (cột 2, 3) | **43.3** (42.9–43.32) |
| Baseline đầu, đầu cột là chữ 13bp | 103.23 (cột 1, "Numbers") | **46.25** (46.25–46.57) |
| Baseline thấp nhất | 647.22 | 641.32 |
| Số dòng tối đa (cột chỉ gồm chữ 9bp) | — | **55** (43.31 → 637.2 = 54 × 11) |

- **Căn theo đỉnh chữ hoa** `[ES]`: trên trang tiếp, đỉnh chữ của cả hai kiểu đầu cột đều ≈ **36.9**, gần trùng **đỉnh khối nhãn bên** (36.52).

#### [CONFLICT] CF-26: các cột ở trang mở không thẳng đỉnh
- Cột 1 bắt đầu bằng chữ 13bp (baseline 103.23), thấp hơn đỉnh chữ của cột 2 và 3 khoảng 5bp.
- **Nguyên nhân:** cột 1 được đặt riêng dưới tiêu đề `[ES]`.
- **Quy tắc:** khai báo riêng điểm bắt đầu cho cột 1 và cho cột 2, 3.

#### [REFINED] CF-06 / GEO-08
Index **không** dùng đỉnh khung 74.0 của trang nội dung, vì không có running head. Mỗi loại trang có khung dọc riêng.

## M2: Màu
- **[REFINED] COL-03:** Index chỉ dùng COL-01, COL-02 và COL-03 (khối nhãn, đường chấm, nhãn xoay, tab folio), cộng bóng đen. **Không có màu Topic và không có token màu mới** `[E]`.
- **[PROMOTED] CF-01:** cả 6 trang có group DeviceCMYK, và đều có đối tượng bóng.

## M3: Typography

| Thẻ | ID | Font, cỡ/leading | Màu | Dùng cho |
|---|---|---|---|---|
| NEW | TYP-IDX-ENTRY | **DIN Regular 9/11** | COL-01 | Mục, mục con, số trang |
| NEW | TYP-IDX-XREF | DIN Regular Italic 9 cho riêng chữ *see also* | COL-01 | Đích tham chiếu viết đứng |
| NEW | TYP-IDX-LETTER | **DIN Regular 13** | COL-01 | `Numbers`, `A` … `Z` |
| NEW | TYP-IDX-SIDE | DIN Regular Italic 10, xoay 90° | COL-03 | "Index" |
| REFINED | TYP-CH | DIN Light 27, thêm ngữ cảnh tiêu đề Index | COL-01 | |
| REFINED | TYP-FOLIO | Xác nhận cho folio 3 chữ số ở backmatter | COL-02 | |

- Số trang trong Index **cùng kiểu** với mục từ: không đậm, không đổi màu.
- Tracking TYP-IDX-ENTRY: **0** (12 010 / 13 633 cặp); phần còn lại phù hợp với kerning `[ES]`.
- Khoảng trắng: **2.241** (0.249em) `[E]`.

**[NEW] Chuỗi hiệu chuẩn** `[E]`

| Chuỗi | Font | Rộng |
|---|---|---|
| Index (tiêu đề) | DIN Light 27 | 63.07 |
| Numbers | DIN Regular 13 | 54.01 |
| acceleration␣␣␣178, 185–6 | DIN Regular 9 | 97.72 |

## M4: Nét, hình học, hiệu ứng

| Thẻ | ID | Thông số |
|---|---|---|
| NEW | STR-12 | Đường chấm dọc bên Index: COL-03, **w 2**, đầu tròn. S ≈ 543, p = **3.995** (chẵn) / **3.992** (lẻ) |
| NEW | SHP-05 | Vát nhỏ **7.94 × 7.94** (2.8mm), 45°, ở **góc trên phía trong** của khối nhãn |
| NEW | SHD-05 | Bóng khối nhãn **trang chẵn**: đen 40%, lệch ≈ **(+1.4, +1.35)** |
| NEW | SHD-06 | Bóng khối nhãn **trang lẻ**: đen 40%, lệch ≈ **(−2.0, −0.2)** |

- Độ nhoè SHD-05 và SHD-06: 10–90% rộng **2.16** `[E trên mặt nạ]`, nhỏ hơn SHD-01 (6.72). Độ lệch `[ES]`, ±0.25.
- **[PROMOTED] GR-10:** STR-12 khớp công thức `N = round(S/2w)`. Ở trang chẵn, nét được vẽ **từ dưới lên**, nên đầu trên có một khoảng lẻ giữa chấm cuối của dãy và chấm đầu mút.

### [CONFLICT] CF-27: bóng không đối xứng gương
- Trang chẵn đổ chéo xuống phải. Trang lẻ đổ sang trái, gần như không lệch dọc.
- Hướng ngang của cả hai đều **đổ về phía chữ**.
- **Nguyên nhân:** hai đối tượng master có thiết lập bóng riêng `[ES]`.
- **Quy tắc:** giữ hai token; không suy bằng phép gương.

## M5: Header, footer, folio

### [NEW] HR-23: Index không có running head
Cả 6 trang không có head và không có đường chấm ngang `[E]`. Nhận diện phần được chuyển sang **mép ngoài**: khối nhãn, nhãn xoay và đường chấm dọc. Trang mở và trang tiếp dùng **cùng một bộ trang trí**.

#### [CONFLICT] CF-28: TOC có running head, Index thì không
- **Nguyên nhân:** khác thiết kế theo phần sách: TOC dùng head trên, Index dùng trang trí bên `[E số đo]`.
- **Quy tắc:** thêm pagestyle thứ tư là `index`.

### [REFINED] GR-14: bốn pagestyle

| Pagestyle | Thành phần | Dùng cho |
|---|---|---|
| `empty` | Không có gì | Trang mở TOC |
| `opener` | CMP-08 | Mở Topic, mở chương |
| `main` | CMP-07 / 07R + CMP-19 + CMP-08 | Thân chương |
| `index` | CMP-30 + CMP-31 + CMP-32 + CMP-08 | Index |

Trang tiếp của TOC (CMP-07 + CMP-08) giữ như Phần 1. Trang mở chương còn có CMP-19, theo Phần 3.

### [REFINED] CMP-08: tab folio ở backmatter
Nền COL-03, giống đầu sách. Trang lẻ trùng toạ độ chuẩn (456.16, 657.62).

#### [CONFLICT] CF-29: khung trang chẵn của Index bị dịch

| Phần tử (trang chẵn) | Index | Chuẩn các phần trước |
|---|---|---|
| Tab x | 59.50 → 79.34 | 59.75 → 79.59 |
| Đỉnh tab | 656.90 | 657.62 |
| Baseline folio | 666.50 | 667.22 |
| Mép trái cột chữ | L − 0.25 đến L (tuỳ trang) | L |

- **Nguyên nhân:** master trang chẵn của Index đặt lệch khoảng (−0.25, −0.72) `[ES]`.
- **Quy tắc:** dùng toạ độ chuẩn.

## M6: Backmatter, Index

### [REFINED] CMP-01: tiêu đề lớn không đánh số
- "Index": TYP-CH, **x = L+0, baseline 57.74**, trùng "Contents" (57.73) `[E]`.
- **[PROMOTED] CF-11:** có đúng **hai** khuôn đặt TYP-CH:
  - **đầu phần phụ** (TOC, Index): L+0, baseline 57.7;
  - **mở chương**: L+102, baseline 85.88.
- Khối tiêu đề đầu phần phụ là một lệnh dùng chung (`\matterheading`).

### [NEW] CMP-30: khối nhãn bên

| | Trang chẵn | Trang lẻ |
|---|---|---|
| Đa giác (x, y) | (−8.50, 36.52) → (37.06, 36.52) → (45.00, 44.46) → (45.00, 87.80) → (−8.50, 87.80) | (544.94, 36.52) → (499.37, 36.52) → (491.43, 44.46) → (491.43, 87.80) → (544.94, 87.80) |
| Phần thấy được (rộng × cao) | **45.00** × 51.28 | **44.32** × 51.28 |
| Bóng | SHD-05 | SHD-06 |

- **Cấu tạo:** nền đặc COL-03, **không có chữ hay số bên trong**, tràn bleed ra cạnh ngoài, SHP-05.
- **LaTeX:** `tikz` trong hook `shipout/background`, neo theo góc trim ngoài.

### [NEW] CMP-31: nhãn xoay "Index"

| | Trang chẵn | Trang lẻ |
|---|---|---|
| Hướng đọc | **Từ dưới lên** | **Từ trên xuống** |
| Gốc baseline (x, y) | (24.73, 122.74) | (508.53, 100.05) |
| Khoảng dọc | 100.05 → 122.74 | 100.05 → 122.74 |

- Nằm dưới khối nhãn. **Đỉnh nhãn thẳng với đỉnh đường chấm** (≈100.05) `[E]`.
- Nhãn nằm giữa mép trim và đường chấm. Khoảng từ baseline nhãn đến tâm đường chấm là **8.0** ở cả hai trang; **chân chữ quay về phía đường chấm**, đầu chữ quay ra mép trim.
- **LaTeX:** `node[rotate=90]` (chẵn) và `rotate=-90` (lẻ).

### [NEW] CMP-32: đường chấm bên

| | Trang chẵn | Trang lẻ |
|---|---|---|
| x của tâm | **32.73** | **500.53** |
| So với khung chữ | L − 27.02 | L + 420 + 24.53 |
| Tâm chấm đầu → cuối | 101.05 → 644.32 | 101.05 → 644.00 |

- STR-12. Chiều dài **cố định** theo trang: ở folio 549, nội dung kết thúc ở y ≈ 445 nhưng đường vẫn kéo đến 644 `[E]`.
- **So với CMP-19:** khác màu, khác nét (2 so với 4) và khác vị trí; đây là hai thành phần riêng. Trên trang cuối chương, CMP-19 dừng theo nội dung, còn CMP-32 thì không.

#### [CONFLICT] CF-30: khối nhãn và đường chấm không đối xứng gương
- Khoảng cách tới mép trim: đường chấm 32.73 (chẵn) so với 35.22 (lẻ). Khối nhãn rộng 45.00 so với 44.32.
- **Nguyên nhân:** hai master đặt tay `[ES]`.
- **Quy tắc:** hai bộ tham số riêng.

### [NEW] CMP-33: mục từ và thụt cấp

| Loại dòng | Thụt so với mép cột |
|---|---|
| Mục chính | **0** |
| Mục con | **9** |
| **Dòng gãy** của mục chính **hoặc** mục con | **18** |

- **Chỉ có 2 cấp mục** `[E trên 6 trang]`. Hai cấp dùng chung một độ thụt cho dòng gãy.
- **Cấu tạo:** `thuật ngữ` + **3 khoảng trắng (6.72)** + danh sách trang. Không dấu chấm dẫn, không dấu phẩy sau thuật ngữ, **không căn phải số trang**.
- **Danh sách trang:** ngăn bằng `, `. Số trang được phép xuống dòng riêng ở mức thụt 18.
- Mục chính có mục con có thể **không có số trang** (`accuracy`), hoặc có (`circles 285`).
- **LaTeX** (đặt `\rightskip=0pt plus 1fil`, `\parskip=0pt`):

```latex
\newcommand\idxmain[2]{\par
  \leftskip=18bp \noindent\hskip-18bp #1\idxsep #2\par}
\newcommand\idxsub[2]{\par
  \leftskip=18bp \noindent\hskip-9bp #1\idxsep #2\par}
\newcommand\idxsep{\ \ \ }
```

`\ ` cho khoảng từ của font; cần kiểm tra khoảng này đo đúng 2.241. Mục không có số trang cần lệnh riêng hoặc kiểm tra tham số rỗng trước khi chèn `\idxsep`.

### [NEW] CMP-34: chữ cái đầu nhóm
- TYP-IDX-LETTER tại thụt 0. Không đường kẻ, không nền.
- Nhóm đầu tiên là "**Numbers**" (cho mục bắt đầu bằng số). Các nhóm sau là chữ in hoa đơn.
- **Không có nhóm rỗng:** mẫu đi V → X → Y → Z (không có W), và I → K (không có J).
- **Hành vi:** không đứng cuối cột `[E: không cột nào kết thúc bằng chữ cái trong bản render đã xem]`. Quy tắc giữ kèm mục đầu là `[H]`.

### [NEW] CMP-35: tham chiếu *see also*
- Là một dòng riêng ở mức **mục con (9)**, đặt **sau** các mục con khác.
- Chỉ "*see also*" in nghiêng; đích viết đứng, không có số trang, không có dấu câu cuối.
- Không thấy dạng "see" đơn lẻ.

### [NEW] Quy tắc ngắt cột

| Mã | Quy tắc | Nhãn |
|---|---|---|
| HR-18 | **Không cột nào bắt đầu bằng dòng gãy** (18/18 cột mở bằng mục chính, mục con hoặc chữ cái) | E; là quy tắc: ES |
| HR-19 | Cột được phép bắt đầu bằng **mục con** của mục chính ở cột trước, **không lặp** mục chính, không ghi "(cont)" | E |
| HR-20 | Trang cuối: ba cột **cân bằng gần đúng** (đáy 445.18 / 440.98 / 429.25), điểm ngắt có vẻ được chỉnh tay (cột 3 mở bằng chữ V) | E số đo; ES nguyên nhân |
| HR-21 | Đáy các cột không bắt buộc thẳng nhau trên trang đầy (637.2 → 641.32 ở trang tiếp) | E |

- **LaTeX:** `multicols{3}` với `\columnsep=12bp`, `\raggedcolumns` cho trang đầy; trang cuối dùng chế độ cân bằng mặc định. Dùng `\interlinepenalty=10000` để không tách dòng gãy; ngắt cột tay bằng `\columnbreak`.

### [PROMOTED H → E] Số trang khớp TOC
Index bắt đầu ở folio **544**, đúng như TOC. Index mở ở **trang chẵn**, nên không dùng `openright`.

## M8: [PROMOTED] CMP-20 và WL-27: thuật ngữ in đậm so với Index

| Quan hệ | Ví dụ từ Chapter 1 |
|---|---|
| In đậm và Index trỏ đúng trang | natural numbers 4; integers 4; irrational numbers 4–5, 8; real numbers 5; prime numbers 5; reciprocals 5, 37; square numbers 5–6, 163; cube roots 10, 11 |
| In đậm nhưng Index **không trỏ** tới trang đó | fraction (p4; Index: fractions 30–1); recurring decimals (p4; Index: 39–40); diameter (p5; Index: 285) |
| **Không** in đậm nhưng có trong Index | lowest common multiple (LCM) 7; directed numbers 11 |

- **Kết luận** `[E trên mẫu]`: in đậm và lập chỉ mục là **hai việc độc lập**, thường trùng nhau.
- **[CONFLICT] CF-31:** gợi ý ở Phần 3 rằng `\keyterm` có thể tự ghi `\index` bị bác bỏ ở dạng mặc định. **Nguyên nhân:** Index trỏ tới nơi khái niệm được trình bày chính `[ES]`. **Quy tắc:** tách `\keyterm` và `\index`; có thể thêm lệnh gộp tuỳ chọn.

## M12: Vi chi tiết Index

| Mã | Quy tắc | Nhãn |
|---|---|---|
| MIC-16 | Khoảng trang dùng en dash và **rút gọn chữ số lặp**: `127–8`, `257–63`; trong hàng chục 10–19 giữ ít nhất 2 chữ số: `13–14`, `115–17`, `310–11` | E |
| MIC-17 | Ngăn thuật ngữ và số trang bằng 3 khoảng trắng | E |
| MIC-18 | Xếp mục chính theo **từng chữ cái**, bỏ qua khoảng trắng, gạch nối và hoa thường: `right-angled triangles` → `right angle–hypotenuse–side` → `right angles`; `acute-angled triangles` → `acute angles` | E trên mẫu |
| MIC-19 | Mục con xếp theo **từ khoá**, bỏ qua giới từ và mạo từ đứng đầu (`of elevation`, `between a line`, `in a triangle`) | E trên nhóm "angles"; áp cho toàn bộ: H |
| MIC-20 | Biến số in nghiêng trong mục từ: *x*-axis, *n*th term, *ax* + *by* + *c* = 0 | E |
| MIC-21 | Ký hiệu đặt trong ngoặc sau thuật ngữ: `(∅)`, `(∩)`, `(∪)`, `(π)`; trích ra từ font Symbol | E |
| MIC-22 | En dash cho cặp quan hệ (`angle–side–angle`, `distance–time`); gạch nối cho từ ghép (`box-and-whisker`) | E |
| MIC-23 | Tên người viết `Họ, Tên` khi có cả hai (`Gauss, Carl Friedrich`) | E |

- **LaTeX:** quy tắc MIC-16, MIC-18, MIC-19 **không có sẵn** đầy đủ trong cấu hình `makeindex` mặc định. `makeindex -l` cho thứ tự theo chữ cái nhưng vẫn cần kiểm tra cách xử lý gạch nối `[H]`. Hướng chắc chắn: dùng khoá sắp xếp tường minh `\index{khoá@hiển thị}` và hậu xử lý file `.ind` để rút gọn khoảng trang; hoặc dùng `xindy` với luật riêng `[H, chưa thử]`.

## Quy tắc ẩn rút ra từ dữ liệu Index

### [NEW] HR-22: mỗi Topic có nội dung lịch sử ở trang "mở Topic + 1"

| Trang Topic | 2 | 100 | 248 | 280 | 344 | 390 | 438 | 474 | 502 |
|---|---|---|---|---|---|---|---|---|---|
| Trang được Index trỏ | 3 | 101 | 249 | 281 | 345 | 391 | 439 | 475 | 503 |
| Mục từ (ví dụ) | Hindu mathematicians | Persian mathematicians | French mathematicians | Greek mathematicians | Egyptian mathematics | Swiss mathematicians | Italian mathematicians | Huygens, Gauss, Laplace | statistics, history of |

- **Trang trỏ:** `[E]` (9/9).
- **Việc đó là thẻ CMP-13:** mới thấy ở trang 3 và 249; 7 trang còn lại là suy luận `[ES]`.

## M13: Kiến trúc triển khai (bổ sung, chưa biên dịch)
- **Module:** `igcse-index.sty` (pagestyle `index`, CMP-30 … CMP-35).
- **Nhịp chữ cái đầu nhóm** (khi `\baselineskip=11bp`, `\lineskiplimit=-\maxdimen`): thêm `\vskip10bp` trước (11 + 10 = 21), đặt dòng chữ cái 13bp vẫn với `\baselineskip=11bp`, thêm `\vskip3bp` sau (11 + 3 = 14), kèm `\nobreak`.
- `\vskip` bị bỏ ở đầu cột; khi đó phải chỉnh đỉnh cột theo GEO-10.

---

# C. SỔ CÁI NHẤT QUÁN: SCL v5 (DELTA)

## C1. Registry (chỉ dòng mới hoặc đổi)

| Thao tác | ID | Thông số cốt lõi | TT | Nguồn |
|---|---|---|---|---|
| NEW | GEO-09 | 3 cột, bước 144; rộng 132, khe 12 | bước E; rộng, khe ES | P5 |
| NEW | GEO-10 | Đỉnh cột trang tiếp: baseline 43.3 (9bp) / 46.25 (13bp); tối đa 55 dòng | E | P5 |
| NEW | RHY-09 | 11; trước chữ cái 21; sau 14 | E | P5 |
| REFINED | COL-03 | Màu nhận diện backmatter | E | P5 |
| NEW | TYP-IDX-ENTRY | DIN Regular 9/11 | E | P5 |
| NEW | TYP-IDX-XREF | DIN Italic 9 | E | P5 |
| NEW | TYP-IDX-LETTER | DIN Regular 13 | E | P5 |
| NEW | TYP-IDX-SIDE | DIN Italic 10 xám, xoay | E | P5 |
| REFINED | TYP-CH | Thêm ngữ cảnh Index | E | P5 |
| NEW | STR-12 | Chấm dọc xám w2, p ≈ 3.99 | E | P5 |
| NEW | SHP-05 | Vát 7.94 | E | P5 |
| NEW | SHD-05 / SHD-06 | 40%; lệch (+1.4, +1.35) / (−2.0, −0.2) | độ đục E; lệch ES | P5 |
| REFINED | CMP-01 | Tiêu đề đầu phần phụ: L+0, baseline 57.7 | E | P1+P5 |
| REFINED | CMP-08 | Xám ở backmatter | E | P5 |
| REFINED | CMP-20 | Độc lập với Index | E (mẫu) | P5 |
| NEW | CMP-30 | Khối nhãn bên | E | P5 |
| NEW | CMP-31 | Nhãn xoay | E | P5 |
| NEW | CMP-32 | Đường chấm bên, chiều dài cố định | E | P5 |
| NEW | CMP-33 | Mục: thụt 0 / 9 / dòng gãy 18; ngăn 3 khoảng trắng | E | P5 |
| NEW | CMP-34 | Chữ cái đầu nhóm | E; giữ kèm mục: H | P5 |
| NEW | CMP-35 | *see also* | E | P5 |
| NEW | MIC-16…23 | Rút gọn trang, sắp xếp, ký hiệu, tên riêng | E (MIC-19 toàn cục: H) | P5 |
| NEW | HR-18…21 | Ngắt và cân cột | xem M6 | P5 |
| NEW | HR-22 | Nội dung lịch sử ở trang Topic + 1 | trang E; là thẻ: ES | P5 |
| NEW | HR-23 | Index không running head | E | P5 |
| PROMOTED | CF-11 | Hai khuôn đặt TYP-CH | E | P1+P3+P5 |
| PROMOTED | GR-10 | STR-12 khớp công thức | E | P5 |

## C2. Global Rules thay đổi

| Thao tác | ID | Quy tắc | TT |
|---|---|---|---|
| REFINED | GR-05 | Số Ả Rập kéo tới backmatter (544–549 trong mẫu) | E |
| REFINED | GR-06 | Đầu sách và cuối sách dùng COL-03; thân sách dùng COL-Tn và màu chức năng | E |
| REFINED | GR-07 | DIN còn là **chữ chạy** của Index. Index không dùng serif hay Officina | E |
| REFINED | GR-12 | Thêm CF-26, 27, 29, 30 vào nhóm chỉnh tay | Quyết định đề xuất |
| REFINED | GR-14 | Bốn pagestyle: `empty`, `opener`, `main`, `index` | E |
| NEW | GR-17 | Chữ chạy cỡ nhỏ căn trái không đều phải, không dấu chấm dẫn (TOC, Index) | E |

## C3. Sổ mâu thuẫn (mới)

| CF | Tóm tắt | Cách xử lý |
|---|---|---|
| CF-26 | Đỉnh cột ở trang mở Index không thẳng | Hai điểm bắt đầu |
| CF-27 | Bóng khối nhãn không đối xứng | Hai token SHD |
| CF-28 | TOC có head, Index không | Pagestyle riêng |
| CF-29 | Khung trang chẵn Index dịch (−0.25, −0.72) | Dùng toạ độ chuẩn |
| CF-30 | Khối nhãn và đường chấm không gương | Hai bộ tham số |
| CF-31 | Bác bỏ việc `\keyterm` tự lập chỉ mục | Tách hai lệnh |

**Ghi chú đánh số:** bảng mâu thuẫn của Phần 1 đến Phần 4 kết thúc ở CF-25. Phần này nối tiếp từ CF-26.

## C4. Watchlist còn mở

| ID | Cần kiểm chứng |
|---|---|
| WL-01 | Giấy phép và biến thể font |
| WL-02 | CMYK hoặc spot gốc |
| WL-10 | Công thức nhiều dòng, căn `=`, đánh số |
| WL-11 | Đồ thị có trục |
| WL-13 | TOC: tên 2 dòng, giữ khối |
| WL-14 | Trang i, ii, v; trang trắng đệm |
| WL-15 | Bố cục trang investigation và ICT (ví dụ 96–99) |
| WL-16 | Tham chiếu chéo trong thân sách, icon khác |
| WL-17 | Quy tắc kích thước panel Topic |
| WL-18 | Bố cục thẻ lịch sử ở 7 Topic còn lại; COL-06 |
| WL-19 | Ngưỡng ngắt Syllabus; vát mảnh nối |
| WL-20 | Màu Syllabus ở Topic 9 |
| WL-22 | Số chương 2 chữ số |
| WL-23 | Ý nghĩa đường chấm lề COL-07 |
| WL-24 | Mở chương ở trang lẻ |
| WL-25 | Tiêu đề chương 2 dòng |
| WL-29 | Giới hạn đáy chữ thân; chiến lược co trang |
| WL-30 | Màu hộp bài tập ở Topic khác |
| WL-31 | Hình học bóng icon SHD-04 |
| WL-32 | Student assessment: đánh số, ngắt trang, trang lẻ |
| WL-33 | Head trang lẻ khi trang không có tiêu đề mục |
| WL-34 | Quy tắc vạch phân số 0.22 |
| WL-35 (mới) | Index: quy tắc xếp mục con trên toàn bộ; trang cuối sách sau 549 |

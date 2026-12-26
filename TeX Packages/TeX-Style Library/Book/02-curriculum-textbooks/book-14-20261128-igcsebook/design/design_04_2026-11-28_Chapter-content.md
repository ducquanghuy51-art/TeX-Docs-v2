# PHẦN 4 / N: CHAPTER CONTENT (DELTA so với SCL v3)

- **File nguồn:** `raw/4. …_Chapter content.pdf`, 8 trang, **folio 5–12** (phần còn lại của Chapter 1, Topic 1). Folio 5, 7, 9, 11 là trang lẻ; 6, 8, 10, 12 là trang chẵn.
- **Ngày lập:** 2026-11-28. **Chế độ sổ cái:** DELTA.
- **Quy ước:** `bp`, gốc góc trên trái khổ trim, `y` là baseline. `L` = 59.75 (trang chẵn) hoặc 56.00 (trang lẻ). Số trang trong tài liệu này là **folio**. `[E]` EXACT, `[ES]` ESTIMATED, `[H]` HYPOTHESIS.
- **Giới hạn mẫu:** cả 8 trang thuộc một chương của một Topic.

---

# A. GIẢI MÃ WATCHLIST

| ID | Kết quả từ Phần 4 | Trạng thái |
|---|---|---|
| WL-01 | Thêm Times Ten Bold Italic, DIN Black, Mathematical Pi One, Frutiger Light, Helvetica Neue (hai font sau nằm trong hình vẽ) | [OPEN] |
| WL-02 | Chưa có CMYK gốc. Nguyên nhân của CF-01 đã xác nhận (xem M2) | [OPEN] |
| WL-03 | Running head cả hai loại trang: xem CMP-07 và CMP-07R | **[RESOLVED]** |
| WL-06 | Khung nội dung và neo dòng đầu đã rõ (GEO-08). Đáy chữ co giãn, phần còn lại chuyển sang WL-29 | **[RESOLVED]** |
| WL-07 | Trong thân sách, màu Topic tô running head, đường chấm head, bullet và tab. Tiêu đề mục đen. Các hộp dùng màu riêng. Việc kiểm tra ở Topic khác chuyển sang WL-30 | **[RESOLVED]** (trong Topic 1) |
| WL-08 | Không phát hiện quy tắc tint `xcolor` thống nhất. Hộp, bảng và hình dùng giá trị màu đặc riêng; có 1 dải chuyển màu | **[RESOLVED]** |
| WL-09 | Có đủ Exercise, Worked example, Student assessment: đánh số và ngắt trang | **[RESOLVED]** |
| WL-10 | Thêm căn bậc n, phân số lồng phân số, căn bọc phân số và hỗn số, chấm tuần hoàn kép. **Chưa có** công thức nhiều dòng căn `=` và công thức đánh số | [OPEN] |
| WL-11 | Có bảng và hình không đánh số. **Chưa có** đồ thị có trục | [OPEN] |
| WL-12 | Bullet và lưới ý a, b, c đã giải mã đầy đủ | **[RESOLVED]** |
| WL-13, WL-14, WL-15 | Không có dữ liệu | [OPEN] |
| WL-16 | Thêm 2 icon và nhãn "(cont)". Chưa thấy ký hiệu tham chiếu chéo | [OPEN] |
| WL-17 … WL-20 | Không có trang mở Topic | [OPEN] |
| WL-22, WL-24, WL-25 | Không có trang mở chương mới | [OPEN] |
| WL-23 | Đã rõ: đường chấm có trên **mọi** trang của chương, lật gương, và cột trái chứa nhãn Exercise cùng hình lề. **Ý nghĩa vẫn chưa rõ** | [OPEN] (chỉ còn ý nghĩa) |
| WL-26 | TYP-BODY và RHY-05 được xác nhận trên 8 trang | **[RESOLVED]** |
| WL-27 | Cần đối chiếu với Index | [OPEN] |
| WL-28 | Không có cấp tiêu đề thứ hai. Chỉ có dòng dẫn nghiêng "In summary:" | **[RESOLVED]** (Chapter 1) |

---

# B. NHẬT KÝ DELTA

## M1: Geometry, lưới, nhịp dọc

### [PROMOTED] GEO-06: lưới thân bài đúng cho cả trang chẵn và trang lẻ `[E]`

| Vùng | x |
|---|---|
| **Cột lề** (nhãn Exercise, hình lề) | L → L+96 |
| Khe | 12 |
| **Cột thân** | **L+108 → L+420** (312) |

- **Cột lề luôn ở bên trái, không lật gương.** Trên trang lẻ, cột này nằm phía gáy.
- Hình lề được phép tràn ra ngoài L: tam giác bắt đầu ở L−16.1; nhãn đỉnh ở L−24.6 `[E]`.

### [NEW] GEO-08: neo dọc trang nội dung

| Phần tử | y | Nhãn |
|---|---|---|
| Baseline running head | 44.38 (chẵn), 44.14 (lẻ) | E |
| Tâm đường chấm head | 52.38 (chẵn), 52.14 (lẻ) | E |
| Đỉnh khung nội dung | **74.0** (mép trên đường chấm lề trang lẻ và đỉnh hộp Student assessment) | ES |
| Baseline đầu, chữ 10bp | **81.15** | E |
| Baseline đầu, chữ 9 / 9.5bp | 81.48 / 81.90 | E |
| Baseline đầu là tiêu đề mục | 87.01 | E |
| Baseline đầu của câu Exercise ngay dưới tiêu đề đầu trang | 112.19 | E |
| Baseline thấp nhất quan sát được | **656.49** (folio 10) | E |

- Folio 10 có baseline thấp nhất 656.49 và leading dao động 11.87–12.13 ở vài dòng cuối. Có thể trang được nén chữ để vừa `[H]`.
- Các trang khác kết thúc ở y ≤ 646.31.

### [CONFLICT] CF-13: bác bỏ "645.0 là đáy vùng chữ" (v3, GEO-07)
- **Bằng chứng:** folio 10 có chữ ở baseline 656.49. Folio 11 có baseline 646.31.
- **Nguyên nhân:** 645.0 là đáy của **đường chấm lề**, không phải giới hạn của chữ `[E số đo]`.
- **Quy tắc:** khung chuẩn 74.0 → 645.0 `[ES]`; cho phép chữ tràn có kiểm soát đến baseline 656.5. Trong LaTeX, dùng `\enlargethispage` cho từng trang, không nới `textheight` toàn cục.

### [REFINED] RHY-05: các giá trị thân bài
- **Xác nhận lại** `[E]`: 12 / 18 / trước tiêu đề 26 / sau tiêu đề 16. Có thêm khoảng 42 giữa baseline cuối đoạn và baseline đầu đoạn sau tiêu đề (26 + 16).
- Trước danh sách bullet và dòng dẫn: 18.

### [CONFLICT] CF-14: khoảng thêm cho dòng chứa toán cao không cố định
- **Quan sát** `[E]`: leading tới dòng chứa phân số hoặc căn là 11.71, 12.29, **14**, 14.97, **15** (Phần 3).
- **Nguyên nhân:** khoảng cách được chỉnh theo chiều cao thực của từng đối tượng toán `[ES]`.
- **Quy tắc:** thay "+3 cố định" bằng "12 + phần cần thêm", mặc định +2 hoặc +3. Cho phép chỉnh từng dòng bằng `\vadjust pre{\kern…}`.

### [NEW] RHY-06: nhịp Exercise `[E]`

| Chuyển tiếp | Δ baseline |
|---|---|
| Dòng thân → câu 1 của Exercise | **23.0** (mẫu: 22.67, 23.0, 23.0); sau dòng có phân số 28.34; mẫu khác 25.83 |
| Dòng → dòng trong câu hỏi | **11** |
| Câu → câu | **17** (11 + 6) |
| Câu hỏi → hàng ý đầu | 11 (chữ), ≈13.8 (có toán) |
| Hàng ý → hàng ý, chỉ chữ số | 11 |
| Hàng ý có căn đơn hoặc căn bậc ba | 14–15.3 |
| Hàng ý có phân số hoặc căn bọc phân số | ≈17–25, theo chiều cao đối tượng |
| Hết Exercise → dòng thân | 20.5 (1 mẫu) |

### [CONFLICT] CF-15: hết Exercise → tiêu đề mục
- **Quan sát:** 28.5 (3 mẫu: folio 5, 6, 7), 27.67 (folio 8), 23.0 và 24.3 (folio 10).
- **Nguyên nhân:** folio 10 là trang bị nén; các giá trị còn lại phụ thuộc chiều cao hàng cuối `[ES]`.
- **Quy tắc:** mặc định 28.5, cho phép co đến 23.

## M2: Màu

| Thẻ | ID | rgb vector | HEX | Vai trò |
|---|---|---|---|---|
| NEW | COL-09 `exPurple` | .310, .254, .576 | `#4F4193` | Nhãn Exercise, gạch chấm, số câu, chữ ý; hình tròn icon "?" |
| NEW | COL-10 `weBlue` | .424, .601, .807 | `#6C99CE` | Thanh đầu và thanh cuối Worked example, chữ a, b, c trong hộp |
| NEW | COL-11 `weIcon` | .704, 0, .496 | `#B4007E` | Hình tròn icon mũi tên (trùng giá trị COL-T7) |
| NEW | COL-12 `saRed` | .905, 0, .054 | `#E7000E` | Đầu dải GRD-01, số câu và chữ ý trong Student assessment |
| NEW | COL-13 `saGold` | | `#FCC45A` | Cuối dải GRD-01 |
| NEW | COL-14 `tblDot` | 0, .630, .897 | `#00A1E5` | Đường chấm bảng |
| NEW | COL-15 `tblCream` | 1, .995, .921 | `#FFFEEB` | Nền ô dữ liệu. **Khác** COL-05 `#FFFDE1` |
| NEW | COL-16 `tblHead` | .861, .945, .988 | `#DCF1FC` | Nền ô tiêu đề bảng |
| REFINED | COL-07 | | | Xác nhận trên 8 trang |
| REFINED | COL-08 | | | Phân số và toàn bộ dấu căn (vẽ bằng path) |
| REFINED | COL-T1 | | | Thêm running head, đường chấm head, bullet |

### [NEW] COL-17: cặp màu hình vẽ (viền đậm + nền nhạt) `[E]`

| Hình | Viền | Nền | Nét |
|---|---|---|---|
| Tam giác lề | `#E6007C` | `#F8C4DB` | 1.0 |
| Ký hiệu góc vuông | `#00A1E5` | `#B7E2F8` | 0.5 |
| Lưới 4×4 | `#004E9E` | `#CFD3EB` | 0.57 |
| Khối lập phương | `#D7DB00` | `#F3F4C2` | 0.57 |
| Hình câu a (chữ nhật) | `#008BD1` | `#B7D8F1` | 0.57 |
| Hình câu b (tròn) | `#F7A200` | `#FEE3B8` | 0.57 |
| Hình câu c (vuông) | `#00A231` | `#C9E3BF` | 0.57 |
| Hình câu d (tròn) | `#D50059` | `#F2C1C6` | 0.57 |

Nét 0.57bp tương đương 0.2mm. Dùng trực tiếp giá trị trong bảng, không suy ra bằng `xcolor!n!white`.

### [NEW] GRD-01: dải chuyển màu Student assessment
- Chuyển ngang, từ trái sang phải; shading kiểu trục, hàm lấy mẫu 64 điểm, DeviceRGB `[E]`.
- Mốc lấy mẫu:

| t | 0 | .1 | .2 | .3 | .4 | .5 |
|---|---|---|---|---|---|---|
| HEX | `#E7000E` | `#E82511` | `#EA3E15` | `#EC511A` | `#EE6320` | `#F07729` |

| t | .6 | .7 | .8 | .9 | 1 |
|---|---|---|---|---|---|
| HEX | `#F28731` | `#F5963A` | `#F7A544` | `#F9B550` | `#FCC45A` |

- **Không tuyến tính trong RGB**, nên khai báo đủ mốc thay vì chỉ 2 màu.
- Viền và thanh tiêu đề dùng **hai pattern riêng** với cùng hàm màu. Khoảng chuyển của viền: x = 169.04 → 478.46. Của thanh: x = 170.75 → 477.75.

### [PROMOTED ES → E] CF-01: nguyên nhân lệch màu hiển thị
Trên 8 trang, **đúng 3 trang** có group DeviceCMYK (folio 6, 11, 12) và đúng 3 trang đó render tab thành `rgb(166,199,56)`. 5 trang không có group render `rgb(166,199,0)`. Dữ liệu vector giống nhau ở cả 8 trang.
- **Quy tắc:** giữ token vector. Group chỉ xuất hiện trên trang có đối tượng trong suốt (icon có bóng) trong mẫu này.

## M3: Typography

| Thẻ | ID | Font, cỡ/leading | Màu |
|---|---|---|---|
| NEW | TYP-RH-V | DIN **Black** 10, VIẾT HOA | COL-Tn |
| NEW | TYP-RH-R | DIN Regular **Italic** 10, kiểu câu | COL-Tn |
| NEW | TYP-EX-LABEL | DIN Regular Italic 12 | COL-09 |
| NEW | TYP-EX-NUM | DIN Bold 9.5 (số câu và chữ ý) | COL-09 hoặc COL-12 |
| NEW | TYP-EX-BODY | Times Ten Roman **9.5/11** | COL-01 |
| NEW | TYP-WE-TITLE | DIN **Medium** 14 | COL-02 |
| NEW | TYP-WE-LETTER | DIN Bold 9 | COL-10 |
| NEW | TYP-WE-BODY | Times Ten Roman **9/11** | COL-01 |
| NEW | TYP-SA-TITLE | DIN **Bold** 14 | COL-02 |
| NEW | TYP-TBL | Dữ liệu: Times Ten 9. Đầu cột: DIN Bold 9. Biến `x`, `y`: Times Ten Bold Italic 10 | COL-01 |
| NEW | TYP-BULLET | DIN Black 11, ký tự `•` | COL-Tn |
| NEW | TYP-SUMMARY | Times Ten Italic 10, dòng riêng | COL-01 |
| NEW | TYP-FIG | Chú thích hình trong câu hỏi: DIN Regular 9/11. Nhãn trong hình lề: Frutiger Light 8 | COL-01 |

- **[PROMOTED] GR-11:** chữ 9, 9.5 và 10bp có tracking **0** ở đa số cặp ký tự (9bp: 372/410; 9.5bp: 1980/2212; 10bp: 2894/3329). Phần còn lại là các giá trị rải rác, phù hợp với kerning `[ES]`.
- **[CONFLICT] CF-16:** tiêu đề hai hộp cùng cỡ 14 nhưng khác độ đậm: Worked example dùng **Medium**, Student assessment dùng **Bold**. Đây là hai loại hộp khác cấp (ví dụ và đánh giá cuối chương) `[ES]`. Giữ hai token.

**[NEW] Chuỗi hiệu chuẩn** `[E]`

| Chuỗi | Font | Rộng |
|---|---|---|
| NUMBER AND LANGUAGE | DIN Black 10 | 116.63 |
| Exercise 1.1 | DIN Italic 12 | 59.35 |
| Worked examples | DIN Medium 14 | 112.40 |
| Student assessment 1 | DIN Bold 14 | 140.13 |

## M4: Nét, hình học, hiệu ứng

| Thẻ | ID | Thông số |
|---|---|---|
| REFINED | STR-01 | Dùng lại cho running head thân bài, màu COL-Tn. S = 418, 106 chấm, từ L+1 đến L+419 |
| NEW | STR-06 | Gạch chấm nhãn Exercise: COL-09, w 2, S = 94 → p 3.917 (L+1 → L+95), y = baseline nhãn + 4.0 |
| NEW | STR-07 | Viền bảng: **hai lớp**: nét trắng liền w 1 làm đáy, trên đó nét chấm COL-14 w 1. **Mỗi cạnh ô được chia chấm riêng** |
| NEW | STR-08 | Thanh đầu Worked example: nét liền **20**, COL-10 |
| NEW | STR-09 | Thanh cuối Worked example: nét liền **4**, COL-10 |
| NEW | STR-10 | Viền Student assessment: nét **3**, GRD-01, khép kín |
| NEW | STR-11 | Thanh tiêu đề Student assessment: nét liền **21**, GRD-01 |
| REFINED | STR-05 | Xem CMP-19 |
| REFINED | SHP-03 | Vát 12 × 12 dùng lại cho Student assessment (tính trên tâm nét) |
| NEW | SHP-04 | Hình tròn icon: Ø **18.6** (mũi tên), Ø **18.84** ("?") |

### [PROMOTED] GR-10: công thức đường chấm khớp mọi mẫu đã kiểm
`N = round(S / 2w)`, `p = S / N`. Mẫu mới:

| Đối tượng | S | w | p |
|---|---|---|---|
| Đường lề trang lẻ | 567 | 4 | 7.986 |
| Đường lề trang chẵn | 562.27 | 4 | 8.032 |
| Đường lề folio 12 | 480.91 | 4 | 8.015 |
| Gạch Exercise | 94 | 2 | 3.917 |
| Gạch Exercise "(cont)" | 88.83 | 2 | 4.038 |
| Cạnh ô dọc | 14.44 | 1 | 2.062 |
| Cạnh ô ngang | 27 / 26.25 | 1 | 1.929 / 2.019 |

### [NEW] SHD-04: quầng bóng icon
- Hình vuông đen đục **30%** với soft mask. Icon "?" có thêm một lớp đen **75%** `[E độ đục]`.
- Vùng ảnh mặt nạ: 46.08 × 35.52 (icon mũi tên).
- Độ lệch và độ nhoè **chưa đo** → WL-31.

## M5: Running head

### [REFINED] CMP-07: head trang chẵn (trong thân sách)
- **Cấu tạo:** `<số chương>` tại **L+1**, tab, `<TÊN CHƯƠNG>` tại **L+21**. TYP-RH-V, màu COL-Tn. Dưới là STR-01.
- So với TOC: cùng kiểu chữ và vị trí; chỉ đổi màu (COL-03 → COL-Tn) và thêm số chương.

### [NEW] CMP-07R: head trang lẻ
- **Cấu tạo:** tên **mục**, TYP-RH-R, **căn phải đúng tại L+420**. STR-01 như trang chẵn. Không có số chương.
- **Hành vi:** lấy **mục cuối cùng bắt đầu trên trang** (botmark) `[E trên 4 trang]`:
  - folio 5 có Real, Prime, Reciprocal, Square → head "Square numbers";
  - folio 7 có Highest common factor, Multiples → "Multiples";
  - folio 9, 11 chỉ có một tiêu đề.
- Trang không có tiêu đề nào: chưa có mẫu.
- **LaTeX:** `fancyhdr` với `\LastMark{2e-right}` (cơ chế mark của nhân LaTeX từ 2022), **không dùng `\rightmark`**, vì lệnh đó lấy mark đầu trang.

### [CONFLICT] CF-17: head hai trang lệch dọc 0.24
- **Quan sát:** 44.38 / 52.38 (chẵn) so với 44.14 / 52.14 (lẻ).
- **Nguyên nhân:** hai khung master đặt lệch nhỏ `[ES]`.
- **Quy tắc:** dùng chung 44.3 / 52.3 nếu không cần sao nguyên trạng. TOC dùng 44.37 / 52.37.

### [REFINED] GR-14: trang thường trong thân sách
Pagestyle thứ ba: running head (CMP-07 / 07R) + CMP-19 + CMP-08 `[E]`.

## M7: Đường chấm lề

### [REFINED] CMP-19

| | Trang chẵn | Trang lẻ |
|---|---|---|
| x của tâm | **L − 6.0** (53.75) | **L + 427.75** (483.75) |
| Tâm chấm đầu → cuối | 78.6 → 640.87 | 76.0 → 643.0 |

- **Lật gương, luôn ở mép ngoài** `[E]`.
- **Trang cuối chương** (folio 12): kết thúc tại tâm 559.51, mép chấm **561.51**, trùng mép ngoài đáy hộp Student assessment (≈561.5). Vậy trên trang cuối, đường dừng theo nội dung `[E số đo; quy tắc ES]`.
- Trang mở chương (Phần 3) kéo đến 645.0 dù chữ dừng ở khoảng 610.

#### [CONFLICT] CF-18: đường lề không đối xứng gương chính xác

| Đại lượng | Chẵn | Lẻ |
|---|---|---|
| Khoảng cách tới khung chữ | 6.0 | 7.75 |
| Phạm vi dọc (mép chấm) | 76.6 → 642.87 | 74.0 → 645.0 |

- **Nguyên nhân:** hai đối tượng master được đặt tay `[ES]`. Giá trị giống nhau trên mọi trang cùng loại.
- **Quy tắc:** khai báo hai bộ tham số riêng, không suy bằng phép gương.

## M8: Văn bản thân, danh sách

### [NEW] CMP-26: danh sách bullet
- `•` tại L+108, chữ tại **+12**, TYP-BODY, leading **12**, **không** có `parskip` giữa các mục.
- Trước và sau danh sách: 18.
- Mỗi mục kết thúc bằng dấu phẩy, mục cuối bằng dấu chấm.
- **LaTeX:** `enumitem`: `leftmargin=12bp, labelwidth=…, labelsep=…, itemsep=0pt, parsep=0pt, topsep=0pt`.

### [NEW] CMP-29: dòng dẫn "In summary:"
TYP-SUMMARY, đứng riêng, cách trên và dưới 18. Đây không phải một cấp tiêu đề.

### [REFINED] CMP-20
Thuật ngữ in đậm cũng xuất hiện ở đầu câu ("**Multiples** of 5 are…"). Không phải mọi thuật ngữ đều được in đậm: "lowest common multiple (LCM)" để chữ thường `[E]`.

## M9: Hộp nội dung và bài tập

### [NEW] CMP-21: nhãn Exercise ở cột lề
- **Cấu tạo:** "Exercise `c`.`k`", TYP-EX-LABEL, **căn phải tại L+96**, dưới là STR-06. Không nền, không hộp.
- **Vị trí:** **cùng baseline với câu hỏi đầu tiên** (lệch ≤ 0.2) `[E]`.
- **Đánh số:** `chương.thứ tự`, mẫu 1.1 → 1.11 liên tục, không phụ thuộc mục. Reset theo chương `[H]`.
- **Biến thể "(cont)":** "Exercise 1.5 (cont)", vẫn căn phải L+96.
- **LaTeX:** đặt bằng `\llap` từ cột thân, hoặc `\marginnote` với cột lề cố định bên trái ở cả hai loại trang.

#### [CONFLICT] CF-19: "(cont)" lúc có lúc không

| Chỗ ngắt | Quan hệ hai trang | Có "(cont)" |
|---|---|---|
| Ex 1.5: folio 7 → 8 | Phải lật trang | **Có** |
| Ex 1.6: folio 8 → 9 | Hai trang đối diện | **Không** |

- **Giả thuyết giải thích** `[H]`: chỉ ghi "(cont)" khi người đọc phải lật trang. Worked example ngắt giữa folio 6 và 7 (đối diện) cũng không lặp tiêu đề, phù hợp với giả thuyết này.
- **Quy tắc đề xuất:** tự động chèn khi phần tiếp theo nằm ở **trang chẵn**.

#### [CONFLICT] CF-20: gạch chấm của nhãn "(cont)"
Gạch bắt đầu từ x = 65.92 (đầu nhãn + 1), không phải L+1 = 60.75. Nhãn bắt đầu ở 64.92. Vậy ở đây gạch co theo bề rộng nhãn, còn nhãn thường dùng gạch cố định L+1 → L+95. **Quy tắc:** mặc định gạch cố định.

### [NEW] CMP-22: câu hỏi và lưới ý
- **Số câu:** tại **L+108**; nội dung tại **L+120** (+12). Số không có dấu chấm. Đánh lại từ 1 ở mỗi Exercise; số **tiếp tục** khi Exercise sang trang.
- **Chữ ý:** `a, b, c…` chữ thường, không ngoặc; tại đầu cột, nội dung tại +12. Đánh lại từ `a` ở mỗi câu. Mẫu đi đến `l`.
- **Thứ tự: đi ngang theo hàng** (a b c d e / f g h i j) `[E]`.
- **Công thức lưới** `[E]`, đúng cho 2, 3, 4, 5 cột:

> **bước cột = (W + 18) / n**; bề rộng cột = bước − 18

| Ngữ cảnh | Gốc lưới | W | Bước đo được |
|---|---|---|---|
| Exercise | L+120 | **300** (→ L+420) | n=2: 159; n=3: 106; n=4: 79.5; n=5: 63.6 |
| Student assessment | L+127 | **286** (→ L+413) | n=3: 101.33 |

- Một số hàng chỉ dùng một phần lưới (SA câu 3: 2 ý trên lưới 3 cột).
- **LaTeX:** gói `tasks` (thứ tự theo hàng): `\begin{tasks}[label=\alph*, label-width=…, column-sep=18bp](5)`. `multicol` không phù hợp, vì nó đổ theo cột.

#### [CONFLICT] CF-21: "1." ở Exercise 1.2
Chỉ câu này có dấu chấm sau số. **Nguyên nhân:** lỗi nhập `[ES]`. **Quy tắc:** bỏ dấu chấm.

### [NEW] CMP-23: Worked example
- **Cấu tạo:**
  - **Thanh đầu** STR-08: x = L+108 → **L+423**, chiếm tâm ± 10.
  - **Icon:** SHP-04 màu COL-11, **tâm tại L+108.55** (nhô trái thanh ≈ 9.3), thấp hơn tâm thanh 0.32. Mũi tên trắng 15.16 × 11.18. Có SHD-04.
  - **Tiêu đề:** TYP-WE-TITLE, x = **L+122**, baseline = tâm thanh + **5.0** `[E]`.
  - **Thân:** **không nền, không viền trái và phải**.
  - **Thanh cuối** STR-09: x = L+108 → L+420.
- **Nhãn:** "Worked example" (1 ví dụ) hoặc "Worked examples" (nhiều ví dụ, đánh a, b, c). **Không đánh số hộp** `[E]`.
- **Ví dụ con:** chữ TYP-WE-LETTER tại L+108, đề tại L+120.
- **Ngắt trang** (folio 6 → 7) `[E]`: thanh đầu chỉ ở mảnh đầu; thanh cuối chỉ ở mảnh cuối; **không lặp tiêu đề**; ngắt **giữa** hai ví dụ con. Giữ nguyên ví dụ con là quy tắc đề xuất `[H]`.
- **LaTeX:** `tcolorbox` `blanker, breakable`; vẽ thanh đầu bằng `overlay unbroken and first`, thanh cuối bằng `overlay unbroken and last`.

#### [NEW] RHY-07: nhịp Worked example `[E]`

| Chuyển tiếp | Δ |
|---|---|
| Dòng trước → mép trên thanh đầu | 18 (sau chữ); ≈16.8 (sau hình) |
| Tâm thanh → baseline đầu | 26.5 (folio 6) hoặc 21.0 (folio 11), xem CF-22 |
| Dòng → dòng | 11 |
| Đề → mép trên bảng | 10 |
| Đáy bảng → dòng kết quả | 15.5–17.6 |
| Kết quả → đề ví dụ sau | 16.5 |
| Dòng cuối → tâm thanh cuối | **8.3** (2/2) |
| Tâm thanh cuối → phần tử sau | 25.3; 28.55 |

**[CONFLICT] CF-22:** khoảng từ tâm thanh đến baseline đầu là 26.5 hoặc 21.0. Mẫu 26.5 bắt đầu bằng ví dụ có chữ a, mẫu 21.0 bắt đầu bằng đoạn văn. **Quy tắc:** tham số theo biến thể `[H]`.

**[CONFLICT] CF-23:** thanh đầu dài hơn thanh cuối 3bp (L+423 so với L+420), giống nhau ở cả hai mẫu. Có thể là chủ ý cho thanh nhô ra `[H]`. Giữ nguyên như đo.

### [NEW] CMP-24: Student assessment (trang chẵn, folio 12)

| Phần tử | Hình học (trim) |
|---|---|
| Mép ngoài hộp | **L+108 → L+420**, y **74.0 → 561.5** |
| Tâm nét viền (w 3) | x 169.25 → 478.25; y 75.5 → 560.0 |
| Vát góc dưới phải | 12 × 12 trên tâm nét |
| Thanh tiêu đề (w 21) | x 170.75 → 477.75, y 76.64 → 97.64 |
| Icon "?" | Ø 18.84, tâm (173.48, 85.72), tức L+113.73 |
| Tiêu đề | x = L+125; baseline 92.64 (= tâm thanh + 5.5) |
| Số câu | L+115 (mép ngoài + 7) |
| Nội dung câu và chữ ý | L+127 |
| Mép phải nội dung | L+413 (mép ngoài − 7) |

- **Cấu tạo:** nền trong (trắng), viền và thanh đổ GRD-01, dấu "?" tô trắng có nét trắng 0.8, kèm SHD-04.
- **Đánh số:** "Student assessment `n`". Mẫu là số 1 ở Chapter 1; liên hệ giữa `n` và số chương hay số bài đánh giá trong chương chưa rõ → WL-32.
- **Hành vi:** bắt đầu ở đầu trang, là khối cuối chương; cột lề để trống. Khả năng ngắt trang chưa thấy → WL-32.
- **RHY-08** `[E]`: baseline tiêu đề → câu 1: 22.0; leading 11; câu → câu ≈17; hàng ý 11–18 theo chiều cao toán.
- **LaTeX:** `tcolorbox enhanced` với khung TikZ tự vẽ (5 đỉnh), tô bằng `\pgfdeclarehorizontalshading` đủ mốc GRD-01.

## M11: Bảng và hình

### [NEW] CMP-25: bảng viền chấm
- **Cấu tạo:** ô dữ liệu nền COL-15; ô tiêu đề (hàng đầu hoặc cột đầu) nền COL-16; viền STR-07 cho mọi cạnh, kể cả viền ngoài.
- Không có caption, **không đánh số**.

| Biến thể | Vị trí x | Rộng cột | Cao hàng | Căn chữ |
|---|---|---|---|---|
| Thang phân tích thừa số | Từ L+120.5 | ≈27 + 27 | 14.44 | Căn phải theo cột số |
| Bảng giá trị x/y | L+120.5 → L+359.75 | Cột đầu 16.1, các cột sau ≈15.5–25.5 | 15.15 | Giữa; đầu **cột** COL-16 |
| Bảng sao kê | L+127.5 → L+389.1 | 42 / 73.2 / 73.2 / 73.2 | Đầu 15.48, hàng 14.44 | Cột 1 trái, còn lại giữa; đầu **hàng** COL-16 |

- Baseline hàng đầu của thang thừa số: đỉnh bảng + 10.43. Chữ đầu cột của bảng sao kê thụt +4 từ mép ô.
- **Thang thừa số:** ô góc trên trái để trống.
- **LaTeX:** `tabular` không vẽ được chấm theo từng cạnh. Dùng `tikz` (matrix hoặc vòng lặp) gọi `\dotrule` cho mỗi cạnh; hoặc `tabularray` cho bố cục và TikZ cho viền.

#### [CONFLICT] CF-24: bề rộng thang thừa số
Cột rộng 27/27 (folio 6), 26.25/26.5 (folio 7). **Nguyên nhân:** từng bảng kéo tay `[ES]`. **Quy tắc:** 27 + 27.

### [NEW] CMP-27: hình lề
- Đặt trong cột lề, **căn đỉnh theo đoạn hoặc tiêu đề liên quan**: tam giác cạnh đoạn "diagram to the left"; lưới cạnh tiêu đề "Square roots"; khối lập phương cạnh phần "Cube roots".
- Không caption, không đánh số. Văn bản **không** bao quanh hình.
- Phạm vi x mẫu: tam giác L−16.1 → L+88.8; lưới L−6.3 → L+95.7.

### [NEW] CMP-28: hình trong thân và trong câu hỏi
- **Hình trong câu hỏi:** lưới 2 cột theo CMP-22; chữ ý ở góc trên trái, hình bên phải chữ, **chú thích 1–2 dòng dưới hình** (TYP-FIG).
- **Hình minh hoạ rộng** (nhiệt kế): x = L+108.2 → L+418.8, cao ≈35. Đây là tranh vector nhập từ ngoài, có font và màu riêng (`#B28B58`, `#7E4C1D`, `#DCE7E3`, `#E7000E`). Nên dùng như một file hình, không dựng lại bằng token.

## M10: Toán

| Thẻ | ID | Nội dung |
|---|---|---|
| PROMOTED | MATH-06 | Vạch phân số 0.375 (đo 0.37–0.38), màu COL-08, xác nhận lại ở folio 5, 8, 12. Hàng display folio 8: tâm vạch cao 2.26 so với baseline, củng cố mặc định 2.5 |
| REFINED | MATH-06b | Có thêm loại vạch **mảnh 0.22** (folio 8, 9, 11, 12; một vạch 0.19 ở folio 5). Chưa đối chiếu từng vạch với công thức chứa nó; nhiều khả năng là phân số trong các đối tượng căn hoặc đối tượng nhập `[H]` → WL-34 |
| PROMOTED | MATH-07 | Hàng 5 đẳng thức của trang 4 lặp lại ở folio 8 |
| REFINED | MATH-09 | Có dạng **hai chấm** trên hai chữ số (`0.7̇3̇`, `0.1̇1̇`) |
| NEW | MATH-10 | **Dấu căn là path đặc** màu COL-08, không phải glyph. Mẫu căn đơn: ≈11.4 × 8.3 đến 12.2 × 8.1 (gồm cả gạch trên). Có căn bậc n (chỉ số nhỏ), căn bọc phân số, căn bọc hỗn số, và **căn rỗng** dùng làm ký hiệu ("the √ key") |
| NEW | MATH-11 | Phân số lồng nhau: `1 / (2/5)` xếp 3 tầng, cùng cỡ chữ nhỏ |
| NEW | MATH-12 | Ngoặc lớn bao căn hoặc phân số, số mũ đặt ngoài ngoặc: cỡ 11.45–11.75 |
| NEW | MIC-14 | Khoảng trắng mảnh U+2009 trong: nhóm 3 chữ số (`1 000 000`), giờ (`04 00`), đơn vị (`130 m`, `8 °C`) |
| NEW | MIC-15 | Chỉ số trên trong chữ thân là chữ nâng cỡ nhỏ, không làm đổi leading |

- **LaTeX:** `\sqrt` của font toán Times tương thích. Hình dáng và độ dày căn của TeX sẽ khác path gốc, cần chỉnh `\Umathradicalrulethickness` (LuaTeX) về ≈0.4 `[H]`.

### [CONFLICT] CF-25: ký tự dấu âm
- Folio 11 và 10 có chỗ trích ra là gạch nối ASCII, ví dụ `(-5) × (-5)` và `-4 × -4`, trong khi chỗ khác dùng `−`.
- **Chưa kiểm tra glyph**, nên chưa biết đó là gạch nối, en dash hay chỉ là ánh xạ Unicode `[H]`.
- **Quy tắc:** theo MIC-12, dùng dấu trừ toán học.

## M12: Quy tắc ẩn mới

| Mã | Quy luật | Nhãn |
|---|---|---|
| HR-14 | **Bất đối xứng có chủ ý:** cột lề cố định bên trái, còn đường chấm lề và tab folio lật theo mép ngoài | E |
| HR-15 | Hộp bài tập dùng **màu chức năng cố định** (tím, xanh, đỏ-vàng), không lấy COL-Tn | E trong Topic 1 |
| HR-16 | Chương kết thúc bằng Student assessment; chương sau bắt đầu ở trang mới (TOC: Chapter 2 ở trang 13) | E cho Chapter 1 |
| HR-17 | Dàn trang được chỉnh tay: leading và khoảng cách co giãn theo trang (CF-14, CF-15, CF-13) | ES |

## M13: Kiến trúc triển khai (bổ sung, chưa biên dịch)

```latex
% Màu mới
\definecolor{exPurple}{rgb}{0.310,0.254,0.576}
\definecolor{weBlue}{rgb}{0.424,0.601,0.807}
\definecolor{tblDot}{rgb}{0,0.630,0.897}
\definecolor{tblCream}{rgb}{1,0.995,0.921}
\definecolor{tblHead}{rgb}{0.861,0.945,0.988}

% Lưới ý: n cột, tổng rộng 300bp, khe 18bp
\usepackage{tasks}
\settasks{label=\alph*, column-sep=18bp}

% Head trang lẻ: mục cuối cùng của trang
\fancyhead[RO]{\headItalic\color{topic}\LastMark{2e-right}}
```

- **Module đề xuất:** `igcse-runhead.sty` (CMP-07/07R, CMP-19), `igcse-exercise.sty` (CMP-21, CMP-22), `igcse-boxes.sty` (CMP-23, CMP-24), `igcse-tables.sty` (CMP-25).
- **Mức sẵn sàng:** hình học của trang thân đã đủ để dựng. Phần còn thiếu để khớp: font có giấy phép, chỉnh tay theo trang (HR-17), mặt nạ bóng icon và tranh nhập ngoài.

---

# C. SỔ CÁI NHẤT QUÁN: SCL v4 (DELTA)

## C1. Registry (chỉ dòng mới hoặc đổi)

| Thao tác | ID | Thông số cốt lõi | TT | Nguồn |
|---|---|---|---|---|
| PROMOTED | GEO-06 | Cột lề L→L+96 (luôn bên trái); thân L+108→L+420 | E | P4 |
| CONFLICT | GEO-07 | 645.0 không phải đáy chữ | E | P4 |
| NEW | GEO-08 | Khung 74.0→645.0; baseline đầu 81.15 (10bp); sâu nhất 656.49 | khung ES; baseline E | P4 |
| REFINED | RHY-05 | Dòng toán cao: 12 + phần thêm (0–3) | E | P3+P4 |
| NEW | RHY-06 | Exercise: 11 / câu 17 / trước 23 / sau 28.5 | E (có biến thiên) | P4 |
| NEW | RHY-07 | Worked example: 11; đuôi 8.3 | E | P4 |
| NEW | RHY-08 | Assessment: tiêu đề→câu 1 22; 11; câu 17 | E | P4 |
| NEW | COL-09…13 | `#4F4193` `#6C99CE` `#B4007E` `#E7000E` `#FCC45A` | E | P4 |
| NEW | COL-14…16 | `#00A1E5` `#FFFEEB` `#DCF1FC` | E | P4 |
| NEW | COL-17 | 8 cặp viền/nền cho hình | E | P4 |
| REFINED | COL-07, 08, T1 | Mở rộng phạm vi | E | P4 |
| NEW | GRD-01 | `#E7000E` → `#FCC45A`, 11 mốc | E | P4 |
| NEW | TYP-RH-V / RH-R | DIN Black 10 hoa / DIN Italic 10 | E | P4 |
| NEW | TYP-EX-LABEL / NUM / BODY | DIN Italic 12 / DIN Bold 9.5 / Times 9.5/11 | E | P4 |
| NEW | TYP-WE-TITLE / LETTER / BODY | DIN Medium 14 / DIN Bold 9 / Times 9/11 | E | P4 |
| NEW | TYP-SA-TITLE | DIN Bold 14 | E | P4 |
| NEW | TYP-TBL / BULLET / SUMMARY / FIG | Xem M3 | E | P4 |
| REFINED | STR-01, STR-05 | Head màu Topic; đường lề hai bộ tham số | E | P4 |
| NEW | STR-06…11 | Gạch Exercise 2; viền bảng 1 (2 lớp); thanh WE 20 và 4; viền SA 3; thanh SA 21 | E | P4 |
| REFINED | SHP-03 | Dùng cho Syllabus và Assessment | E | P2+P4 |
| NEW | SHP-04 | Icon Ø18.6 / Ø18.84 | E | P4 |
| NEW | SHD-04 | Quầng icon 30% (+75%) | độ đục E; hình học chưa đo | P4 |
| REFINED | CMP-07 | Head trang chẵn: số L+1, tên L+21 | E | P4 |
| NEW | CMP-07R | Head trang lẻ: botmark, căn phải L+420 | E (4 trang) | P4 |
| REFINED | CMP-19 | Chẵn x=L−6; lẻ x=L+427.75; trang cuối dừng theo nội dung | E; quy tắc dừng ES | P4 |
| REFINED | CMP-20 | Có thể đứng đầu câu | E | P4 |
| NEW | CMP-21 | Nhãn Exercise c.k, căn phải L+96 | E | P4 |
| NEW | CMP-22 | Lưới ý: bước (W+18)/n, theo hàng | E | P4 |
| NEW | CMP-23 | Worked example, không đánh số, ngắt hở | E | P4 |
| NEW | CMP-24 | Student assessment, viền gradient | E | P4 |
| NEW | CMP-25 | Bảng viền chấm | E | P4 |
| NEW | CMP-26 | Bullet, thụt 12, leading 12 | E | P4 |
| NEW | CMP-27 / 28 | Hình lề / hình trong thân | E vị trí mẫu | P4 |
| NEW | CMP-29 | Dòng dẫn nghiêng | E | P4 |
| PROMOTED | MATH-06, MATH-07 | Xác nhận trên mẫu mới | E | P4 |
| REFINED | MATH-06b | Biến thể vạch mảnh 0.22 | độ dày E; điều kiện dùng H | P4 |
| REFINED | MATH-09 | Chấm kép | E | P4 |
| NEW | MATH-10…12 | Căn dạng path; phân số lồng; ngoặc lớn | E | P4 |
| NEW | MIC-14, 15 | Khoảng mảnh; chỉ số trên | E | P4 |
| NEW | HR-14…17 | Xem M12 | E / ES | P4 |

## C2. Global Rules thay đổi

| Thao tác | ID | Quy tắc | TT |
|---|---|---|---|
| REFINED | GR-06 | Màu Topic: TOC (nhãn), panel, khối số chương, tab, **running head, đường chấm head, bullet**. Không dùng cho tiêu đề mục và hộp bài tập | E (Topic 1 cho thân sách) |
| REFINED | GR-07 | Times Ten phân cấp cỡ: thân 10, Exercise 9.5, Worked example và bảng 9, Syllabus 8.5 | E |
| PROMOTED | GR-10 | Công thức đường chấm khớp mọi mẫu đã kiểm, kể cả từng cạnh ô bảng | E |
| PROMOTED | GR-11 | −20 chỉ ở cỡ 8.5; 9, 9.5, 10 dùng 0 | E |
| REFINED | GR-12 | Thêm CF-18, 20, 21, 24, 25 vào nhóm lỗi hoặc chỉnh tay | Quyết định đề xuất |
| REFINED | GR-14 | Ba pagestyle: `empty`, `opener`, `main` (head + đường lề + tab) | E |
| NEW | GR-15 | Đơn vị đánh số: Chapter liên tục; Exercise theo `chương.k`; câu theo Exercise; ý theo câu. Worked example và bảng, hình không đánh số | E (Chapter 1) |
| NEW | GR-16 | Khối ngắt trang không lặp tiêu đề trong cùng trang đôi | H |

## C3. Sổ mâu thuẫn (mới)

| CF | Tóm tắt | Cách xử lý |
|---|---|---|
| CF-13 | Bác bỏ đáy chữ 645.0 | Tràn có kiểm soát theo trang |
| CF-14 | Leading dòng toán không cố định | 12 + phần thêm |
| CF-15 | Khoảng sau Exercise 23–28.5 | Mặc định 28.5 |
| CF-16 | WE Medium so với SA Bold | Hai token |
| CF-17 | Head lệch 0.24 | Gộp hoặc sao nguyên trạng |
| CF-18 | Đường lề không gương chính xác | Hai bộ tham số |
| CF-19 | "(cont)" lúc có lúc không | Chỉ khi sang trang chẵn [H] |
| CF-20 | Gạch "(cont)" co theo nhãn | Mặc định gạch cố định |
| CF-21 | "1." thừa dấu chấm | Chuẩn hoá |
| CF-22 | Đệm đầu Worked example 26.5 / 21.0 | Tham số theo biến thể |
| CF-23 | Thanh đầu nhô 3bp | Giữ như đo |
| CF-24 | Bề rộng thang thừa số | 27 + 27 |
| CF-25 | Ký tự dấu âm | Dùng dấu trừ; chưa kiểm glyph |

## C4. Watchlist cho Phần 5

| ID | Cần kiểm chứng |
|---|---|
| WL-01 | Giấy phép và biến thể font |
| WL-02 | CMYK hoặc spot gốc |
| WL-10 | Công thức nhiều dòng, căn `=`, đánh số |
| WL-11 | Đồ thị có trục |
| WL-13 | TOC: tên 2 dòng, giữ khối |
| WL-14 | Trang i, ii, v; **Index**; trang trắng đệm |
| WL-15 | Trang investigation và ICT |
| WL-16 | Tham chiếu chéo, icon khác |
| WL-17 | Quy tắc kích thước panel Topic |
| WL-18 | Thẻ lịch sử ở mọi Topic; COL-06 |
| WL-19 | Ngưỡng ngắt Syllabus; vát mảnh nối |
| WL-20 | Màu Syllabus ở Topic 9 |
| WL-22 | Số chương 2 chữ số |
| WL-23 | Ý nghĩa đường chấm lề COL-07; có đổi màu theo Topic hoặc theo phần nội dung không |
| WL-24 | Mở chương ở trang lẻ |
| WL-25 | Tiêu đề chương 2 dòng |
| WL-27 | Thuật ngữ in đậm và Index |
| WL-29 (mới) | Giới hạn đáy chữ; chiến lược co trang |
| WL-30 (mới) | Màu hộp bài tập ở Topic khác |
| WL-31 (mới) | Hình học bóng icon SHD-04 |
| WL-32 (mới) | Student assessment: đánh số, nhiều bài trong chương, ngắt trang, trang lẻ |
| WL-33 (mới) | Head trang lẻ khi trang không có tiêu đề mục |
| WL-34 (mới) | Quy tắc dùng vạch phân số 0.22 so với 0.375 |

# PHẦN 3 / N: CHAPTER PAGE (DELTA so với SCL v2)

- **File nguồn:** `raw/3. …_Chapter page.pdf`, 1 trang: trang **4** (trang chẵn), mở Chapter 1 thuộc Topic 1.
- **Đối chiếu lại:** 2 file Topic pages gửi kèm không có trang mới. Chúng được dùng để kiểm tra chéo tracking, và việc này dẫn tới đính chính CF-09.
- **Ngày lập:** 2026-11-28. **Chế độ sổ cái:** DELTA.
- **Quy ước:** như v2. `bp`, gốc góc trên trái khổ trim, `y` là baseline, trang chẵn `L = 59.75`. `[E]` EXACT, `[ES]` ESTIMATED, `[H]` HYPOTHESIS.

---

# A. GIẢI MÃ WATCHLIST

| ID | Kết quả từ Phần 3 | Trạng thái |
|---|---|---|
| WL-01 | Thêm font **Mathematical Pi Six** (ℕ ℤ ℚ). Giấy phép chưa rõ | [OPEN] |
| WL-02 | Trang này cũng có group DeviceCMYK. Chưa có giá trị CMYK gốc | [OPEN] |
| WL-03 | Trang mở chương không có running head. Vẫn chưa thấy running head trang lẻ | [OPEN] |
| WL-04 | Đã có bố cục trang mở Chapter: khối số tràn góc, tiêu đề, thân bài bắt đầu ngay trên cùng trang; **không running head, có folio và tab**. Phần còn lại chuyển sang WL-22, WL-24, WL-25 | **[RESOLVED]** |
| WL-05 | **TYP-BODY = Times Ten Roman 10/12, tracking 0, `parindent` 0, `parskip` 6, căn trái không đều phải.** Tính nhất quán ở trang tiếp theo chuyển sang WL-26 | **[RESOLVED]** |
| WL-06 | Đã có cột thân `L+108 → L+420` (rộng 312). Mép đáy 645.0 xuất hiện lần thứ hai. Lề trên và chiều cao khối chữ ở trang tiếp theo vẫn chưa có | [OPEN] |
| WL-07 | Màu Topic tô khối số chương. **Tiêu đề mục màu đen.** Đường chấm lề dùng màu xanh riêng. Chưa thấy running head và hộp | [OPEN] |
| WL-08 | Không có tint | [OPEN] |
| WL-09 | Không có hộp | [OPEN] |
| WL-10 | Đã có phân số inline, hỗn số, hàng công thức display, số thập phân tuần hoàn, ℕ ℤ ℚ. Chưa có công thức nhiều dòng và đánh số công thức | [OPEN] |
| WL-11, WL-12, WL-15 | Không có dữ liệu | [OPEN] |
| WL-13, WL-14 | Không có dữ liệu | [OPEN] |
| WL-16 | Đã có kiểu thuật ngữ in đậm (CMP-20). Chưa thấy icon, tham chiếu chéo | [OPEN] |
| WL-17 … WL-20 | Không có trang mở Topic mới | [OPEN] |
| WL-21 | **Chữ thân 10bp dùng tracking 0.** Tracking −20 chỉ thấy ở chữ 8.5bp trong Syllabus và thẻ lịch sử | **[RESOLVED]** |

---

# B. NHẬT KÝ DELTA

## M0: Sản xuất in
- **[PROMOTED]** GEO-01: dấu cắt trùng khổ 535.75 × 697.32 `[E]`.
- **[REFINED] M0-GROUP:** trang mở chương cũng đặt page group DeviceCMYK, dù không có ảnh `[E]`. Trong các trang đã xem, chỉ 2 trang TOC không có group. CF-01 áp cho cả trang này.

## M1: Geometry, lưới, nhịp dọc

### [NEW] GEO-06: lưới trang mở chương (trang chẵn)

| Vùng | Toạ độ x | Nhãn |
|---|---|---|
| Đường chấm lề STR-05 | **L − 6.0** (x = 53.75), nằm ngoài khung chữ, về phía mép ngoài | E |
| Cột trái trống | L → L+108 | E (trên mẫu này) |
| Tiêu đề chương | **L+102** (x = 161.76) | E |
| **Cột thân** (tiêu đề mục và văn bản) | **L+108 → L+420** (x = 167.75 → 479.75), **rộng 312bp = 110.07mm** | E |

- **[REFINED] GEO-03:** hai mốc của TOC được dùng lại: **X-TT = 102** cho tiêu đề chương, **X-C = 108** cho mép trái cột thân.
- **[PROMOTED ES → E] mép phải:** dòng thân dài nhất kết thúc ở 479.31 (`…−$200.`). Số lớn hơn trong dữ liệu trích (480.51) gồm cả khoảng trắng cuối dòng.
- Thân bài là **một cột** trên trang này.

### [NEW] GEO-07: neo dọc

| Phần tử | y |
|---|---|
| Baseline số chương và tiêu đề chương (chung một baseline) | **85.88** |
| Đáy khối số | 118.11 |
| Tâm chấm đầu của đường lề | 129.91 |
| Baseline tiêu đề mục đầu tiên | **140.93** (cách baseline tiêu đề chương 55.05) |
| Tâm chấm cuối của đường lề | 643.00 (mép chấm **645.0**) |

- **[PROMOTED] WL-06 / CF-06:** mép chấm cuối ở 645.0 trùng đáy thẻ T3 (645.02). Do đó **645.0 là ứng viên cho đáy vùng nội dung** `[ES]`. Chưa khai báo `textheight` cho tới khi có trang thân đầy chữ.

### [NEW] RHY-05: nhịp thân bài `[E]`

| Chuyển tiếp (baseline → baseline) | Δ |
|---|---|
| Dòng → dòng trong đoạn | **12** |
| Đoạn → đoạn | **18** (12 + `parskip` 6) |
| Dòng cuối đoạn → tiêu đề mục | **26** (4/4 lần) |
| Tiêu đề mục → dòng thân đầu | **16** (5/5 lần) |
| Dòng thường → dòng **có phân số inline** | **15** (+3) |
| Dòng có phân số → dòng kế | 12 |
| Dòng thân → hàng display | **24** |
| Hàng display → dòng thân | **18** |

- **Không khoá lưới baseline 12bp.** Dòng có phân số cộng thêm 3bp, làm lệch pha toàn bộ phần dưới.
- Khoảng "trước phân số" chỉ có 1 mẫu. Hai cặp số display mỗi cặp cũng chỉ có 1 mẫu.

## M2: Màu

| Thẻ | ID | rgb vector | HEX | Vai trò |
|---|---|---|---|---|
| [NEW] | COL-07 `marginDot` | 0, .544, .820 | `#008BD1` | Đường chấm lề STR-05. Khác COL-T4 `#0074BD` và khác màu Topic 1 |
| [NEW] | COL-08 `mathObjInk` | .071, .072, .050 | `#12120D` | Chữ số, vạch phân số, dấu chấm tuần hoàn |
| [REFINED] | COL-T1 | | | Thêm nền khối số chương |

- **[PROMOTED ES → E, một phần] CF-07:** `#12120D` đã thấy ở `√2` (Phần 2), nay thấy ở mọi phân số. Đây là màu đặc trưng của **đối tượng toán được nhập từ công cụ khác** (kiểu MathType). Việc màu gắn với các đối tượng đó là `[E]`; tên công cụ là `[H]`.

## M3: Typography

| Thẻ | ID | Font, cỡ/leading | Tracking | Màu |
|---|---|---|---|---|
| [NEW] | **TYP-BODY** | Times Ten LT Std Roman **10/12** | **0** (chỉ có kerning cặp) | COL-01 |
| [NEW] | TYP-KEY | Times Ten LT Std **Bold** 10 | 0 | COL-01 |
| [PROMOTED] | **TYP-SEC** | **DIN Regular 16** | 0 | COL-01 |
| [PROMOTED] | **TYP-CH** (tiêu đề chương) | **DIN Light 27**, cùng kiểu với TYP-TOC-TITLE | 0 | COL-01 |
| [NEW] | TYP-CH-NUM | **DIN Bold 60** (5.45× của 11; 6× chữ thân) | 0 | COL-02 |
| [REFINED] | TYP-MATH | Phân số: Times Ten **8** (0.8× thân). Toán tử: Symbol 10. ℕ ℤ ℚ: Mathematical Pi Six 10 | | |
| [REFINED] | TYP-FOLIO | Không đổi, xác nhận thêm (`4`, tâm x = 69.67) | | |

- **Chữ số chương:** chiều cao mực của "1" là 42.7 (≈ 0.712em), mép mực x = 83.66 → 100.06.
- **Khoảng trắng thân:** cố định **2.5bp (0.25em)**, phù hợp với căn trái không đều phải `[E]`.
- **Ngắt từ:** không dòng nào bị gạch nối trong 1 trang mẫu, nên đề xuất tắt hyphenation `[ES]`.

**[NEW] Chuỗi hiệu chuẩn** `[E]`

| Chuỗi | Font | Rộng |
|---|---|---|
| Number and language | DIN Light 27 | 265.60 |
| Vocabulary for sets of numbers | DIN Regular 16 | 220.20 |
| some of the more common types of numbers. | Times Ten 10 | 194.88 |
| called the counting numbers or whole numbers. | Times Ten 10 | 205.34 |

### [CONFLICT] CF-08: tracking thân bài (0) khác tracking trong hộp (−20)
- **Bằng chứng:** hiệu giữa advance thực và advance của font.
  - Times 10 trang này: đa số cặp ký tự bằng 0 (806 / 1023). Các giá trị −5, −15, −55 xuất hiện rải rác, phù hợp với kerning cặp `[ES]`.
  - Times 8.5 trong Syllabus T1: −20 ở 1789 / 1984 cặp. Content stream có `-0.02 Tc`.
  - Courier 8.5: −20 ở 636 / 648 cặp (T1) và 1356 / 1378 cặp (T3).
- **Nguyên nhân:** khác kiểu đoạn: chữ phụ cỡ 8.5 so với chữ thân cỡ 10 `[ES]`.
- **Quy tắc:** **GR-11 thu hẹp:** −20 chỉ áp cho chữ 8.5bp của CMP-12 và CMP-13. TYP-BODY dùng 0.

### [CONFLICT] CF-09: **đính chính Phần 2**
- **Sai ở v2:** TYP-SYL-CODE ghi tracking `0 [ES]`.
- **Đúng:** **−20** `[E]` (DIN Bold 8.5: T1 67/79 cặp, T3 18/24 cặp; phần còn lại chủ yếu bằng 0, chưa phân tích).
- **Nguyên nhân:** lỗi đo của bản phân tích. Phần 2 chỉ suy tracking từ các span liền kề của chữ thân, chưa đo riêng DIN.
- TYP-SYL-HEAD (DIN Bold 9) chưa đủ mẫu, giữ `0 [ES]`.

### [REFINED] TYP-SYL-BODY: co chữ cục bộ
Ngoài −20, Syllabus còn có các nhóm **−35, −55, −75** `[E]` (T1: −35 ở 80 cặp, −75 ở 53 cặp; T3: −35 ở 19, −55 ở 7). Đây có thể là co tay từng đoạn để khớp dòng `[H]`. Khi dựng lại, đặt mặc định −20 và cho phép lệnh co cục bộ `\tighten{…}`. Nếu không, điểm ngắt dòng có thể lệch.

## M4: Nét, hình học, hiệu ứng

### [NEW] STR-05: đường chấm dọc ở lề
- **Thông số:** màu COL-07, w = 4, đầu tròn, dash `[0 8.017]`, **dọc** tại x = L − 6.
- **Chiều dài:** S = 129.91 → 643.00 = 513.09. N = round(513.09 / 8) = 64, p = **8.017**, **65 chấm** `[E]`.
- **[PROMOTED] GR-10:** công thức `N = round(S/2w)` khớp mẫu thứ tư và áp cho cả **nét dọc**.

### [REFINED] SHP-02
Khối số chương dùng lại đúng vát **22.68 × 22.68 (8mm), góc dưới phải** `[E]`.

### [NEW] SHD-03: bóng khối số chương
- Đen **40%** `[E]`.
- Lệch **+4.0, +4.0** (đo 3.96 và 4.01, ±0.25) `[ES]`.
- Độ nhoè 10–90% rộng **6.72**, giống SHD-01 `[E số đo trên mặt nạ]`.
- Giá trị khớp khoảng cách 2mm ở góc 135° (2mm × cos 45° = 4.01bp) `[H]`.

### [CONFLICT] CF-10: độ lệch bóng 4.0 so với 5.7 (SHD-01)
- **Nguyên nhân:** hai đối tượng dùng hai thiết lập bóng khác nhau; độ đục và độ nhoè giống nhau. Không rõ đó là chủ ý hay do chỉnh tay `[H]`.
- **Quy tắc:** giữ hai token riêng. Viết một macro bóng chung, độ lệch là tham số.

## M5: Header, footer, folio
- **[REFINED] CMP-08:** tab trang chẵn giống hệt các phần trước, nền COL-T1.
- **[NEW] HR-13:** trang mở chương **không running head, có folio**. Quy tắc này trùng trang mở Topic, nên đề xuất **một pagestyle `opener`** dùng chung cho cả hai. TOC mở đầu vẫn là `empty`.

## M6: TOC (cập nhật hồi tố)

### [PROMOTED H → ES] HR-08: glyph trắng 60bp cạnh "Contents"
- TOC có glyph DIN Bold **60** màu trắng, advance 13.92, đứng trước "Contents" (DIN Light 27).
- Trang mở chương có đúng cấu trúc đó: tab DIN Bold 60 (advance 13.92) → số chương → tab → tiêu đề DIN Light 27.
- **Kết luận:** "Contents" dùng chung kiểu đoạn với tiêu đề chương, với **ô số để trống** `[ES]`. Các ký tự ẩn khác trong HR-08 vẫn là `[H]`.

### [CONFLICT] CF-11: cùng kiểu chữ, khác vị trí

| | Mở TOC | Mở chương |
|---|---|---|
| x của tiêu đề | L+0 | L+102 |
| Baseline | 57.73 | 85.88 |

- **Nguyên nhân:** khác ngữ cảnh. TOC không có khối số `[ES]`.
- **Quy tắc:** một token chữ TYP-CH, hai khuôn đặt vị trí.

## M7: Trang mở chương

### [NEW] CMP-15: khuôn trang mở chương
- **Cấu tạo:** CMP-16 + CMP-17 + CMP-19 + thân bài (CMP-18, TYP-BODY) + CMP-08.
- **Hành vi:** thân bài **bắt đầu ngay trên trang mở**; không có trang tiêu đề riêng, không có hộp mục tiêu hay mục lục chương trên mẫu này.
- **[PROMOTED] HR-03:** Chapter 1 mở ở trang chẵn (4). Kết hợp với số trang lẻ trong TOC (ví dụ trang 13), **chương không dùng `openright`**.
- **Ngắt trang trước chương:** `\clearpage` `[H]`.

### [NEW] CMP-16: khối số chương
- **Hình học** `[E]`:
  - Đa giác 5 đỉnh: (−8.50, −8.50), (−8.50, 118.11), (115.32, 118.11), (138.00, 95.43), (138.00, −8.50).
  - **Tràn bleed 3mm ở cạnh trên và cạnh ngoài.** Phần thấy được: **138.00 × 118.11** (48.68 × 41.67mm).
  - Neo theo **góc trim**. Mép phải khối = L + 78.25.
- **Cấu tạo:** nền COL-Tn, SHP-02, SHD-03.
- **Số:** TYP-CH-NUM, baseline 85.88. Cấu trúc đoạn: tab (59.75 → 73.67) → advance của "1" (77.45 → 110.03).
- **Đánh số:** số Ả Rập liên tục 1–37, không có chữ "Chapter" `[E]`.
- **Trường hợp biên:** số 2 chữ số căn trái, giữa hay phải: **chưa xác định** → WL-22.
- **LaTeX:** `tikz` overlay neo `current page.north west`, cộng bù trim và bleed. Bản trang lẻ chưa biết có lật gương không → WL-24.

### [NEW] CMP-17: tiêu đề chương
- TYP-CH, x = L+102, **cùng baseline với số chương**. Cách mép phải khối số 23.76.
- Viết kiểu câu: "Number and language", khớp TOC và panel.
- Không có đường kẻ, nền hay nhãn phụ. Mã syllabus **không** xuất hiện ở đây.
- **Tiêu đề 2 dòng:** chưa thấy → WL-25.

## M8: Văn bản thân và tiêu đề mục

### [NEW] CMP-18: tiêu đề mục
- **Cấu tạo:** TYP-SEC, căn trái tại X-C, viết kiểu câu. Không thụt, không nền, không kẻ.
- **Đánh số:** **không đánh số** `[E]`.
- **Cấp:** "Vocabulary for sets of numbers" và "Natural numbers", "Integers"… có **cùng một kiểu**. Trên mẫu chỉ có **một cấp thị giác** `[E]`.
- **Hành vi:** khoảng cách theo RHY-05. Không tách tiêu đề khỏi đoạn theo sau `[H]`.
- **LaTeX (đúng theo khoảng baseline):** với `\parskip=6bp` và `\lineskiplimit=-\maxdimen`, đặt heading là một đoạn có `\baselineskip=16bp`:

```latex
\newcommand\booksec[1]{%
  \par\addpenalty{-300}\vskip4bp           % 4 + 6 + 16 = 26
  {\DINRegular\fontsize{16bp}{16bp}\selectfont\noindent#1\par}%
  \nobreak\vskip-2bp}                      % -2 + 6 + 12 = 16
```

`\DINRegular` là lệnh chọn font, cần khai báo bằng `fontspec`. `\vskip4bp` bị bỏ khi heading rơi ở đầu trang.

### [NEW] CMP-20: thuật ngữ in đậm
- TYP-KEY nằm trong dòng, không đổi màu, không nền.
- **Mẫu:** square, natural numbers, integers, rational numbers, fraction, terminating and recurring decimals, irrational numbers.
- **Hành vi:** dấu câu theo sau để chữ thường (`natural numbers.`). Liên hệ với Index chưa rõ → WL-27.
- **LaTeX:** `\keyterm{…}`, có thể ghi luôn `\index`.

## M10: Toán

### [NEW] MATH-06: phân số dạng nhỏ (inline và display dùng cùng cấu tạo)

| Thông số | Giá trị | Nhãn |
|---|---|---|
| Chữ số | Times Ten **8**, màu COL-08 | E |
| Độ dày vạch | **0.375** | E (đo 0.37–0.38) |
| Chiều rộng vạch | Chuỗi rộng hơn + ≈0.4 (≈0.2 mỗi bên) | E (±0.05) |
| Baseline tử | **Trên tâm vạch 1.81** | E (3 mẫu: 1.81, 1.81, 1.82) |
| Baseline mẫu | **Dưới tâm vạch 6.53** | E |
| Căn ngang | Căn giữa trên vạch, sai lệch tới ±0.2 | E |
| Hỗn số `3½` | Phần nguyên 10bp, vạch cách khoảng 0.25 | ES |
| Sau phân số | Khoảng trắng chữ 2.5 | E |

Đây là phân số kiểu **thu nhỏ** ngay cả ở hàng display. Không dùng `\dfrac`.

```latex
\def\fracaxis{2.5bp} % cao độ tâm vạch trên baseline
\newcommand\bookfrac[2]{\leavevmode\begingroup
  \color{mathObjInk}\fontsize{8bp}{8bp}\selectfont
  \setbox0\hbox{#1}\setbox2\hbox{#2}%
  \dimen0=\wd0 \ifdim\wd2>\dimen0 \dimen0=\wd2 \fi
  \advance\dimen0 by .4bp
  \rlap{\raise\dimexpr\fracaxis+1.81bp\relax\hbox to\dimen0{\hss\copy0\hss}}%
  \rlap{\raise\dimexpr\fracaxis-6.53bp\relax\hbox to\dimen0{\hss\copy2\hss}}%
  \vrule width\dimen0 height\dimexpr\fracaxis+.1875bp\relax
                      depth\dimexpr.1875bp-\fracaxis\relax
  \endgroup}
```

Để tạo +3bp cho dòng chứa phân số (RHY-05), thêm `\vadjust pre{\kern3bp}` tại dòng đó.

### [CONFLICT] CF-12: cao độ vạch phân số không cố định

| Vị trí | Tâm vạch trên baseline dòng |
|---|---|
| Hỗn số inline (2 mẫu) | 3.86 |
| Hàng display (5 mẫu) | 2.2 → 2.8 |

- **Nguyên nhân:** từng đối tượng toán được đặt tay `[ES]`. Hình học bên trong mỗi phân số thì nhất quán.
- **Quy tắc:** mặc định `\fracaxis = 2.5bp`. Muốn sao đúng hỗn số inline thì đặt 3.86bp.
- **Màu:** theo GR-12, mặc định đề xuất COL-01. Chọn COL-08 để sao nguyên trạng.

### [NEW] MATH-07: hàng công thức ngang
- Nhiều đẳng thức ngắn nằm trên **một hàng**: `0.2 = 1/5   0.3 = 3/10   7 = 7/1   1.53 = 153/100   0.2̇ = 2/9`.
- Thụt **18** so với cột thân (x = 185.75). **Không căn giữa, không đánh số.**
- Khoảng cách giữa các mục khoảng 10.8–11.8 (≈1.1em), riêng cặp cuối rộng hơn (≈13.8) `[E]`. Quy tắc đề xuất: `\quad` + 1bp `[ES]`.
- Được dẫn bằng "e.g." ở cuối đoạn trước, không có dấu chấm sau hàng.

### [NEW] MATH-08: ký hiệu tập số
ℕ, ℤ, ℚ lấy từ Mathematical Pi Six, nét rỗng, cùng cỡ chữ thân. Rộng: ℕ 7.78, ℤ 6.67, ℚ 8.33 `[E]`. Phương án thay: `\mathbb` của một font toán Unicode; hình dáng cần so bằng mắt `[H]`.

### [NEW] MATH-09: số thập phân tuần hoàn
Dấu chấm đặt phía trên chữ số lặp: glyph "." cỡ 10, baseline **cao hơn 8.66** so với dòng, căn gần giữa trên chữ số. LaTeX: `\accentset` hoặc `\dot{2}` rồi chỉnh vị trí.

### [REFINED] MATH-01 và MATH-03: ngữ cảnh thân bài
- Quanh `=`: khoảng trắng chữ.
- Liệt kê tập hợp: `{0, 1, 2, 3, 4, …}`, **có** khoảng sau dấu phẩy. Dạng `(x,y)` ở Phần 2 (không có khoảng) là ngữ cảnh toạ độ trong Syllabus. Giữ theo dữ liệu nội dung.

## M12: Vi chi tiết typography (thân bài)

| Mã | Quy tắc | Nhãn |
|---|---|---|
| MIC-09 | Trích dẫn dùng **nháy đơn** ‘ ’. Dấu phẩy, chấm phẩy, chấm nằm **ngoài** nháy: `‘I am three’, or` | E |
| MIC-10 | Dấu `…` là một glyph, ví dụ `four, …’.` | E |
| MIC-11 | Nhiệt độ: số + **khoảng trắng mảnh U+2009** + `°C`; bề rộng đo ≈1.2 | E; bề rộng ES |
| MIC-12 | Số âm dùng dấu trừ Symbol `−`, không dùng gạch nối. Tiền âm: `−$200` (dấu trước ký hiệu tiền) | E |
| MIC-13 | Dấu thập phân là dấu chấm; viết tắt `p.m.`, `e.g.` có dấu chấm | E |

## M13: Kiến trúc triển khai (bổ sung, chưa biên dịch)

```latex
\setlength\parindent{0pt}
\setlength\parskip{6bp}
\renewcommand\normalsize{\fontsize{10bp}{12bp}\selectfont}
\normalsize
\raggedright            % khoảng từ cố định, đo được 0.25em
\hyphenpenalty=10000    % [ES]
\raggedbottom
\lineskiplimit=-\maxdimen
```

- **Lưu ý:** `\raggedright` của LaTeX đặt lại `\parindent` về 0, nhưng không đổi `\parskip`.
- **Cột thân:** trang chẵn có lề trái hiệu dụng `L+108`. Dùng môi trường hoặc `\leftskip=108bp` trong khung 420 để vẫn giữ được cột trái cho nội dung sau này (WL-23). Nếu dùng `\leftskip`, phải gộp nó với `\raggedright`.
- **Module:** thêm `igcse-chapter.sty` (CMP-15 … CMP-19), `igcse-math.sty` (MATH-06 … MATH-09).

## Quy tắc ẩn mới (CMP-19 và HR)

### [NEW] CMP-19: đường chấm lề
- **Cấu tạo:** STR-05, bắt đầu ngay dưới khối số (mép chấm đầu 127.91, cách đáy khối 9.8), kết thúc ở 645.0.
- **Ý nghĩa:** **chưa xác định** `[H]`. Có thể là trang trí chương, hoặc dấu phân loại nội dung. Cần xem trang nội dung (WL-23).
- **Hành vi:** neo tuyệt đối theo trang. Chưa biết có phụ thuộc chiều dài nội dung không: nội dung kết thúc ở y ≈ 610 trong khi đường vẫn kéo tới 645.
- **LaTeX:** hook `shipout/background`, bật tắt bằng cờ.

---

# C. SỔ CÁI NHẤT QUÁN: SCL v3 (DELTA)

## C1. Registry (chỉ dòng mới hoặc đổi)

| Thao tác | ID | Thông số cốt lõi | TT | Nguồn |
|---|---|---|---|---|
| NEW | GEO-06 | Cột thân L+108 → L+420 (312); tiêu đề chương L+102; đường lề L−6 | E | P3 |
| NEW | GEO-07 | Baseline số và tiêu đề 85.88; mục đầu 140.93; đáy chấm 645.0 | E (vai trò đáy: ES) | P3 |
| REFINED | GEO-03 | X-TT=102 và X-C=108 dùng lại ở trang chương | E | P3 |
| NEW | RHY-05 | 12 / đoạn 18 / trước mục 26 / sau mục 16 / dòng phân số 15 / display 24 trên, 18 dưới | E | P3 |
| NEW | COL-07 | `#008BD1`, đường chấm lề | E | P3 |
| NEW | COL-08 | `#12120D`, đối tượng toán | E | P3 |
| REFINED | COL-T1 | Thêm khối số chương | E | P3 |
| NEW | TYP-BODY | Times Ten 10/12, tracking 0, `parskip` 6, `parindent` 0, ragged right | E | P3 |
| NEW | TYP-KEY | Times Ten Bold 10 | E | P3 |
| PROMOTED | TYP-SEC | DIN Regular 16, đen | E | P3 |
| PROMOTED | TYP-CH | DIN Light 27 (= TYP-TOC-TITLE) | E | P3 |
| NEW | TYP-CH-NUM | DIN Bold 60, trắng | E | P3 |
| REFINED | TYP-MATH | Phân số 8bp; Mathematical Pi Six | E | P3 |
| CONFLICT | TYP-SYL-CODE | Tracking đổi 0 → **−20** (đính chính) | E | P2+P3 |
| REFINED | TYP-SYL-BODY | Co cục bộ −35 / −55 / −75 | E | P2+P3 |
| NEW | STR-05 | Chấm dọc w4, p 8.017, 65 chấm | E | P3 |
| REFINED | SHP-02 | Dùng chung cho panel Topic và khối số chương | E | P3 |
| NEW | SHD-03 | 40%, lệch 4.0/4.0, nhoè như SHD-01 | độ đục E; lệch ES | P3 |
| REFINED | CMP-08 | Thêm mẫu trang mở chương | E | P3 |
| NEW | CMP-15 | Khuôn mở chương, thân bắt đầu cùng trang | E | P3 |
| NEW | CMP-16 | Khối số 138 × 118.11, bleed trên và ngoài | E (trang chẵn) | P3 |
| NEW | CMP-17 | Tiêu đề chương L+102 | E | P3 |
| NEW | CMP-18 | Tiêu đề mục không đánh số, một cấp thị giác | E (mẫu này) | P3 |
| NEW | CMP-19 | Đường chấm lề | hình E; ý nghĩa H | P3 |
| NEW | CMP-20 | Thuật ngữ in đậm | E | P3 |
| NEW | MATH-06 | Phân số: vạch 0.375; tử +1.81, mẫu −6.53 so với tâm vạch | E | P3 |
| NEW | MATH-07 | Hàng đẳng thức, thụt 18, không đánh số | E | P3 |
| NEW | MATH-08 | ℕ ℤ ℚ từ Mathematical Pi Six | E | P3 |
| NEW | MATH-09 | Chấm tuần hoàn cao 8.66 | E | P3 |
| REFINED | MATH-01, MATH-03 | Ngữ cảnh thân bài | E | P3 |
| NEW | MIC-09…13 | Nháy đơn, …, °C, dấu trừ, thập phân | E | P3 |
| PROMOTED | HR-03 | Chương không `openright` | E | P3 |
| PROMOTED | HR-08 | Glyph 60bp ở TOC = ô số trống của kiểu tiêu đề chương (H → ES) | ES | P3 |
| NEW | HR-13 | Mở chương và mở Topic: có folio, không running head | E | P3 |

## C2. Global Rules thay đổi

| Thao tác | ID | Quy tắc | TT |
|---|---|---|---|
| REFINED | GR-06 | Màu Topic: nhãn TOC, panel Topic, **khối số chương**, tab. Tiêu đề mục luôn đen | E |
| REFINED | GR-07 | DIN: số chương, tiêu đề chương, tiêu đề mục. **Times Ten: thân bài** và Syllabus. Officina và Courier giữ vai trò như v2 | E |
| PROMOTED | GR-10 | Công thức đường chấm áp cho mọi mẫu đã gặp, cả ngang lẫn dọc (STR-01, 02, 03, 05) | E |
| CONFLICT | GR-11 | **Sửa:** −20 chỉ cho chữ 8.5bp trong CMP-12 và CMP-13 (gồm cả DIN Bold của mã). Chữ thân: 0 | E |
| REFINED | GR-12 | Thêm CF-12 (cao độ vạch, màu toán) vào nhóm "mặc định chuẩn hoá" | Quyết định đề xuất |
| NEW | GR-13 | Thân bài căn trái không đều phải, khoảng từ cố định; không gạch nối | căn lề E; gạch nối ES |
| NEW | GR-14 | Ba pagestyle: `empty` (mở TOC), `opener` (mở Topic, mở chương), trang thường (chưa đủ dữ liệu trong thân sách) | E |

## C3. Sổ mâu thuẫn (mới)

| CF | Tóm tắt | Cách xử lý |
|---|---|---|
| CF-08 | Tracking 0 (thân) so với −20 (hộp) | Theo kiểu đoạn |
| CF-09 | **Đính chính v2:** mã Syllabus tracking −20 | Sửa token |
| CF-10 | Bóng lệch 4.0 so với 5.7 | Hai token SHD |
| CF-11 | Cùng TYP-CH, khác vị trí ở TOC và chương | Hai khuôn đặt vị trí |
| CF-12 | Vạch phân số cao 3.86 so với 2.2–2.8; màu `#12120D` | Mặc định 2.5; có tuỳ chọn sao nguyên trạng |

## C4. Watchlist cho Phần 4

| ID | Cần kiểm chứng |
|---|---|
| WL-01 | Giấy phép và biến thể: DIN, Officina Sans, Times Ten, Courier Std, Mathematical Pi |
| WL-02 | CMYK hoặc spot gốc |
| WL-03 | Running head trang thân, cả trang chẵn và lẻ |
| WL-06 | Lề trên, `textheight`, đáy 645.0, `headsep` ở trang thân đầy chữ |
| WL-07 | Màu Topic trên running head và hộp |
| WL-08 | Tint và tỷ lệ pha |
| WL-09 | Hộp ví dụ, bài tập; đánh số; ngắt trang |
| WL-10 | Công thức nhiều dòng, đánh số, phân số cỡ lớn, căn theo `=` |
| WL-11 | Bảng, đồ thị, hình, đánh số |
| WL-12 | Danh sách, nhãn câu hỏi, lưới bài tập |
| WL-13 | TOC: tên 2 dòng, giữ khối |
| WL-14 | Trang i, ii, v; Index; trang trắng đệm |
| WL-15 | Trang investigation và ICT |
| WL-16 | Icon, tham chiếu chéo, dấu kết thúc |
| WL-17 | Quy tắc kích thước panel Topic; tên Topic dài |
| WL-18 | Thẻ lịch sử ở mọi Topic; COL-06 cố định không |
| WL-19 | Ngưỡng ngắt Syllabus; vát chuẩn của mảnh nối |
| WL-20 | Màu Syllabus ở Topic 9 |
| WL-22 (mới) | Số chương 2 chữ số: căn lề, bề rộng khối |
| WL-23 (mới) | Đường chấm lề COL-07: ý nghĩa; có ở trang nội dung không; vị trí ở trang lẻ; đổi màu không; cột trái L → L+108 chứa gì |
| WL-24 (mới) | Mở chương ở trang lẻ: khối số, tiêu đề và đường lề có lật gương không |
| WL-25 (mới) | Tiêu đề chương 2 dòng |
| WL-26 (mới) | TYP-BODY và RHY-05 ở trang nội dung; khoảng trước và sau công thức |
| WL-27 (mới) | Thuật ngữ in đậm có liên hệ với Index không |
| WL-28 (mới) | Có cấp tiêu đề thứ hai (dưới CMP-18) không |

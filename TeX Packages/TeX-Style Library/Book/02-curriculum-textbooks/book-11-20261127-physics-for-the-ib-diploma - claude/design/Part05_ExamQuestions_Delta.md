# PHẦN 5/N: Chapter examination questions · Delta trên SCL v4 → SCL v5 (chế độ DELTA)

**Cơ sở đo**
- 2 trang: sách trang **19 (recto)** và **20 (verso)**, thuộc Chapter 1. Ảnh trùng từng byte với PDF 28–29 của sách đầy đủ, nên nối ngay sau trang 18 của Phần 4.
- Ảnh 1569×2032 px; `bp = px × 0.39006` (CAL-A, vẫn là giả thuyết).
- Mép trái khối **L₀** = 132 (recto) hoặc 165.5 (verso).

---

## A. Giải mã Watchlist

| WL | Trạng thái | Kết quả |
|---|---|---|
| WL-01 Khổ in | [OPEN] | |
| WL-02 Font | [OPEN] | Tên font chưa rõ. Cỡ thay thế cho thân câu hỏi đã được hiệu chỉnh bằng dựng thử (§6). |
| WL-05 Bleed | [OPEN] | |
| WL-18 Câu hỏi thi, đáp án | [OPEN] (chỉ còn **đáp án**) | Phần câu hỏi thi đã giải quyết: CMP-38..41. Chỉ thấy **Paper 1**. |
| WL-19 Backmatter | [OPEN] | |
| WL-20 Appendix | [OPEN] | |
| WL-27 Essential Ideas ở chương khác | [OPEN] | Vẫn chỉ có Ch 1. |
| WL-28 Openright, trang đệm, mở chương verso | [OPEN] (thu hẹp) | Giả thuyết openright **bị bác** (CF-22). Còn lại: bố cục mở chương verso, số 2 chữ số, tiêu đề 2 dòng. |
| WL-29 Dấu hiệu AHL | [OPEN] | |
| WL-30 Bảng ngắt trang | [OPEN] | |
| WL-32 Hộp và thanh móc ngắt trang | [OPEN] | Danh sách câu hỏi thi ngắt **giữa hai câu** (Q6 → Q7). Đây không phải hộp. |
| WL-33 Chuyển cuối chương sang câu hỏi thi | **[RESOLVED]** | Mở **trang mới** (p18 để trống phần lớn, p19 bắt đầu phần thi). Xem CMP-38. |
| WL-34 Màu ô H2 | [OPEN] | Ô tiêu đề phần thi dùng màu chương **đặc**, kể cả ở Ch 1 nơi ô H2 là tint. |
| WL-35 Thụt trong dải nhấn | [OPEN] | |
| WL-36 Icon tay, icon khác | [OPEN] | |

---

## B. Nhật ký Delta

## §1. Geometry và nhịp dọc

### [NEW] PAGE-05 · Lưới "toàn khối" cho phần thi
- Phần thi dùng **cả khối trang 495.8 bp, 1 cột, không có cột lề** `[EXACT]`: dòng dài nhất 134→1402 (recto) và kết thúc ở 1435 (verso).
- Khối vẫn dịch theo parity (+33 px).

| Trục (tính từ L₀) | px | bp |
|---|---|---|
| Nhãn câu `Qn`, tiêu đề phụ | +2 (đệm bên của chữ) | 0 |
| Gốc chữ đề, chữ cái phương án | **+58–60** | **22.6** |
| Chữ phương án | **+95–97** | **37.0** (= 22.6 + 14.4) |
| Bề rộng dòng đề | 1213 (từ trục +58 đến mép phải) | 473 |

### [CONFLICT] CF-18 · Khác lưới thân bài PAGE-02
- **Nguyên nhân:** phần ôn thi là một vùng chức năng riêng, không có nhãn hay caption lề `[ESTIMATED]`.
- **Quy tắc:** môi trường `ibExamSection` đặt lề trái bằng lề khối (`\textwidth` tạm = 495.8 bp). Ra khỏi môi trường thì khôi phục PAGE-02.
- **LaTeX:** `\newgeometry` không dùng được vì lề chẵn/lẻ đặt tay (CF-03). Dùng `adjustwidth{-101.4bp}{0pt}`, hoặc đổi `\leftskip` sau `\clearpage`. Cách đầu cho phép nội dung ngắt trang.

### [PROMOTED] PAGE-04: ESTIMATED → EXACT (px, thêm mẫu)
- Baseline đầu trang thường p20 = **199** (đề xuất 200).
- Đỉnh chữ hoa trang p19 = 182.
- Đáy thấp nhất p19 = 1902 (trong giới hạn ≤ 1924).
- p20 dừng ở 1092 và để trống phần còn lại (raggedbottom).

### [NEW] Nhịp dọc (VR-40..42, px `[EXACT]`)
| ID | Chuyển tiếp | px | bp |
|---|---|---|---|
| VR-40a | Baseline tiêu đề phần thi (trang mới) | y = 215 | 83.9 |
| VR-40b | Tiêu đề phần → tiêu đề Paper | 67 | 26.1 |
| VR-40c | Tiêu đề Paper → Q đầu tiên | 46 | 18 (12+6) |
| VR-40d | Dòng → dòng; đề → phương án đầu; giữa phương án | 31 (±1) | 12.1 |
| VR-40e | Câu → câu | 46–47 (verso có chỗ 44) | **12+6** |
| VR-41 | Baseline chữ → đỉnh đồ thị (gồm nhãn trục) | 43 | 16.8 |
| VR-41b | Đáy đồ thị → baseline chữ | 61 | 23.8 |
| VR-42a | Baseline đề → tâm rule đầu bảng | 25 | 9.8 |
| VR-42b | Rule cuối bảng → baseline "© IB…" | 30 | 11.7 |
| VR-42c | "© IB…" → câu kế (khi sau bảng) | 51 | 19.9 |
| VR-42d | Phương án cuối → "© IB…" (không có bảng) | 33 | 12.9 |

## §2.1 Màu
- Không có màu mới cho chữ.
- **[REFINED] COL-03:** thêm ô và chữ tiêu đề phần thi (đo #67B52C / #66B52C).
- **[REFINED] COL-11:** rule bảng phần thi (#00A0EE).
- **[NEW] COL-28** #A3A3A3, lưới phụ đồ thị đen trắng. **COL-29** #818183, lưới chính. Đều là nét 1 px nên HEX chỉ gần đúng `[ESTIMATED]`.

## §2.2 Chữ

| Thẻ | ID | Thông số (font thay thế) | Trạng thái |
|---|---|---|---|
| [NEW] | TYP-EXAM-TITLE | Sans **Italic** thường, màu chương. SSP It khớp rộng **20.5 bp**. Cap 33 px bằng TYP-SEC, nên cỡ gốc tương đương ≈18 | ESTIMATED (dựng thử khớp rộng: 765/765 px) |
| [NEW] | TYP-EXAM-SUB | SSP Bold 10.8, đen | ESTIMATED |
| [NEW] | TYP-EXAM-BODY | SSP Regular **10.6 / 12.09 bp**, đen, ragged-right | ESTIMATED, đã hiệu chỉnh bằng dựng thử |
| [NEW] | TYP-EXAM-LABEL | SSP Bold, cỡ thân: `Qn`, `A–D` | EXACT (kiểu) |
| [NEW] | TYP-EXAM-TAB | Sans ≈8.6–8.8, tiêu đề cột đậm; chữ cái hàng đậm ≈10.6 | ESTIMATED |
| [NEW] | TYP-CREDIT | Sans Italic ≈8.6, đen | ESTIMATED |
| [REFINED] | TYP-HDR | Dùng nguyên cho "Examination questions" | EXACT |

TYP-EXAM-BODY **không** phải TYP-BOX (8.4/10). Nó gần TYP-ESS-BODY (10.3/11.15) nhưng leading khác, nên giữ token riêng.

## §2.3 Hình học
| Thẻ | ID | Thông số |
|---|---|---|
| [NEW] | GEO-13 | Ô vuông tiêu đề phần thi **32×32 px (12.5 bp)**, màu chương đặc; mép trái L₀+3; **đáy trên baseline**; chữ tiêu đề bắt đầu ở L₀+61 (23.8 bp) |
| [NEW] | GEO-14 | Rule bảng thi: đậm ≈2.4 px (0.94 bp); mảnh ≈1.1 px (0.43 bp) |

## §3.2 Header

### [REFINED] CMP-11
- **Recto trong phần thi:** chữ là `Examination questions`, **không số mục**, kết thúc ở 1402; rule, folio giữ nguyên.
- **Verso trong phần thi:** vẫn là `1 Measurements and uncertainties`.
- **LaTeX:** `\markright{Examination questions}` khi mở `ibExamSection`; không gọi `\chaptermark`.

## §3.6 Câu hỏi thi

### [NEW] CMP-38 · Tiêu đề phần thi
- **Cấu tạo:** GEO-13 + TYP-EXAM-TITLE: "Examination questions – a selection". Không rule, không nền.
- **Đánh số:** không số. Không có trong ToC (ToC Phần 1 không liệt kê).
- **Hành vi `[EXACT]`:**
  - Bắt đầu trang mới.
  - Trang trước không bị giãn dọc.
  - Trang đầu **vẫn có header** (không phải trang mở kiểu CMP-22).
  - Mẫu mở trên recto. Vì chương có thể mở ở verso (CF-22), **không** nên ép phần thi sang recto: dùng `\clearpage`, không dùng `\cleardoublepage`.
  - 1 dòng; tiêu đề dài không có mẫu.
- **LaTeX:** `\section*` kiểu riêng, hoặc macro `\ibExamTitle`.

### [NEW] CMP-39 · Câu trắc nghiệm
- **Cấu tạo:** tiêu đề nhóm "Paper 1 IB questions and IB style questions" (TYP-EXAM-SUB). Mỗi câu gồm `Qn` đậm tại L₀, đề ở +58, phương án `A–D` đậm tại +58, chữ phương án ở +95. Không nền, không khung.
- **Đánh số:** `Q1…Q10`, viết liền, không dấu chấm.
  - Nhãn **canh trái** trong hộp 22.6 bp; "Q10" vẫn vừa (mực 167→214, chữ ở 225).
  - Bộ đếm độc lập với CMP-29 `[EXACT]`.
  - Reset theo chương: `[HYPOTHESIS]`.
- **Hành vi `[EXACT]`:**
  - Dòng tiếp theo treo tại +58.
  - **Quy tắc dấu câu (9/9 câu có phương án dạng dòng):** đề kết bằng `:` thì phương án cuối có dấu chấm; đề kết bằng `?` thì không có.
  - Một câu có thể gồm: đề → hình → **đoạn đề tiếp** (không nhãn, tại +58) → phương án (Q4).
  - Phương án có thể thay bằng bảng (CMP-27 biến thể thi).
  - Trang ngắt giữa hai câu. Ngắt bên trong một câu: không có mẫu; đề xuất cấm `[HYPOTHESIS]`.
  - **Không hiển thị điểm số** trong mẫu Paper 1.
- **Khác CMP-29:**

| | CMP-29 (tự đánh giá) | CMP-39 (thi) |
|---|---|---|
| Nền | COL-26 và rule | không |
| Nhãn | số trần, cyan, canh phải | `Qn`, đen, canh trái |
| Ý con | `a b c` cyan | `A B C D` đen |
| Cỡ / leading | 8.4 / 10 | 10.6 / 12.09 |
| Bề rộng | cột chữ | toàn khối |

### [NEW] CMP-40 · Đồ thị trong đề thi (đen trắng)
- **Cấu tạo:** vùng lưới **322×322 px (125.6 bp)**: x = 629.5→951.5, y = 954.5→1276.5 (p19).
  - **25×25 ô**, ô 12.9 px (5.0 bp).
  - Đường chính mỗi 5 ô, COL-29. Đường phụ COL-28, ≈1 px. Khung đen ≈1 px.
  - Vạch chia ra ngoài trục. Nhãn sans ≈8 bp. Tên trục tung xoay 90°, đặt sát đầu trên; tên trục hoành canh phải dưới trục. Không mũi tên.
  - Điểm dữ liệu: chữ thập đen có thanh sai số có đầu chặn.
- **Đánh số:** **không số, không caption, không ô vuông** `[EXACT]`.
- **Hành vi:** canh giữa theo hộp bao gồm cả nhãn: 563→966, tâm 764.5, so với tâm khối 767.5 `[ESTIMATED]`. VR-41.
- **LaTeX** (chưa biên dịch thử): `pgfplots` với `width=height=125.6bp`, `scale only axis`, `minor tick num=4`, `grid=both`.

### [CONFLICT] CF-21 · Kiểu đồ thị khác CMP-35
- **Thân bài:** lưới cyan, đường màu, có `Figure C.n`.
- **Đề thi:** đen trắng, không caption.
- **Nguyên nhân:** mô phỏng đề thi in một màu `[HYPOTHESIS]`.
- **Quy tắc:** hai style `ibplot` và `ibplot exam`.

### [REFINED] CMP-27 · Biến thể bảng phương án ("exam")
- **Hộp bảng:** x = **225→999** (verso), rộng 774 px (**302 bp**). Mép trái bằng trục chữ đề (+59).
- **Rule (tâm):** đậm tại y = 422.7 và 469.5; mảnh tại 526.1, 577.9, 629.9, 681.9.
- **Chiều cao:** hàng tiêu đề 47 px (18.3 bp); hàng dữ liệu **52 px (20.3 bp)**.
- **Cột (từ mép trái bảng):**

| Phần | px | bp |
|---|---|---|
| Chữ cái `A–D` | 1–2 | ≈0.6 |
| Tiêu đề cột 1 (322→532) | 97→307 | 38→120 |
| Giá trị cột 1 | 157 | 61 |
| Tiêu đề cột 2 (650→881) | 425→656 | 166→256 |
| Giá trị cột 2 | 494 | 193 |

  Giá trị canh trái tại trục cố định. Tiêu đề cột đặt rộng hơn và phủ trên giá trị `[ESTIMATED]`.
- **Đánh số:** không caption, không số.
- **Hành vi:** thuộc về câu hỏi, không tách khỏi đề `[HYPOTHESIS]`.
- **[CONFLICT] CF-20:** rule mảnh hơn (0.94 / 0.43 so với 1.07 / 0.55 bp) và hàng cao hơn cả hai mật độ của CF-13. **Nguyên nhân:** có thể bảng được chèn như hình đã thu phóng `[HYPOTHESIS]`. **Quy tắc:** preset thứ ba `dense=exam`.

### [NEW] CMP-41 · Dòng ghi nguồn
- **Cấu tạo:** `© IB Organization`, TYP-CREDIT, **canh phải sát mép khối** (mực 1276→1435 ở verso).
- **Đánh số:** không.
- **Hành vi:** đặt **sau** câu được trích (Q8, Q10); câu không có dòng này không được đánh dấu nguồn. VR-42b/d.
- **LaTeX:** `\ibcredit{IB Organization}` = `\par\nopagebreak\hfill\textit{...}`.

## §4. Vi chi tiết

| Thẻ | ID | Chi tiết |
|---|---|---|
| [NEW] | MIC-25 | Phương án dạng mảnh câu viết thường chữ đầu; dấu câu theo quy tắc CMP-39 |
| [CONFLICT] | MIC-21 | Phần thi viết `2.00 A ± 0.02 A` và `± 0.5%` (có khoảng sau `±`); thân bài có chỗ `±0.5°C`. **Nguyên nhân:** nguồn không thống nhất. **Quy tắc:** theo dữ liệu; `siunitx` đặt mặc định có khoảng |
| [REFINED] | MIC-20 | Trong đề thi cũng dùng luỹ thừa âm: `kg m s⁻²` |
| [NEW] | CF-16 (thêm) | Lỗi nguồn: Q3 thiếu "is" ("Which of the following an approximate…") |

## §5. Quy tắc ẩn

- **[NEW]** Phần thi bỏ toàn bộ trang trí: không nền, không icon, không cột lề. Màu chương chỉ còn ở header và tiêu đề phần.
- **[NEW]** Trong phần thi, nhãn `Qn` dùng chung trục trái với tiêu đề phụ.
- **[CONFLICT] CF-22 · Bác giả thuyết openright (GR-13)**
  - **Bằng chứng từ ToC (Phần 1):** Chapter 3 ở trang **108**, Chapter 7 ở **282**, Chapter 8 ở **332**. Đều là số chẵn, tức **verso**. Phần 4 cũng khớp: file Ch 3 bắt đầu ở trang 109 với Figure 3.2, tức trang 108 đứng trước nó.
  - **Nguyên nhân sai trước đây:** suy từ một mẫu Chapter 1 mà không đối chiếu lại ToC.
  - **Quy tắc:** thân sách **`openany`**; riêng Chapter 1 ở trang 1 (recto).
  - **Giới hạn:** dựa trên số trang in trong ToC, nơi đã có một lỗi (CF-01). Chưa nhìn thấy trực tiếp một trang mở chương verso. HYPOTHESIS → ESTIMATED.

---

## §6. LaTeX đã dựng thử

Bản dưới đây đã biên dịch bằng **LuaLaTeX** với Source Sans Pro, dùng nội dung Q1, Q2 và Q6.

```latex
% lề khối đặt riêng cho bản thử; trong class dùng adjustwidth (CF-18)
\newlist{ibexam}{enumerate}{1}
\setlist[ibexam]{label=\textbf{Q\arabic*},align=left,leftmargin=22.6bp,
  labelwidth=22.6bp,labelsep=0pt,itemsep=6bp,topsep=0pt,partopsep=0pt,parsep=0pt}
\newlist{ibopts}{enumerate}{1}
\setlist[ibopts]{label=\textbf{\Alph*},align=left,leftmargin=14.4bp,
  labelwidth=14.4bp,labelsep=0pt,itemsep=0pt,topsep=0pt,partopsep=0pt,parsep=0pt}
% thân: \fontsize{10.6bp}{12.09bp}\selectfont\raggedright, \parindent=0pt
% tiêu đề phần:
\vspace*{\dimexpr 68.26bp-67.3bp-\topskip\relax} % với top=67.3bp
\noindent\color{ibCh}\rlap{\hskip1.2bp\rule{12.5bp}{12.5bp}}\hskip22.8bp
{\fontsize{20.5bp}{22bp}\selectfont\itshape Examination questions -- a selection}\par\color{black}
\nointerlineskip\vskip\dimexpr21.92bp-\ht\strutbox\relax
\noindent\strut{\fontsize{10.8bp}{12.09bp}\selectfont\bfseries
Paper 1 IB questions and IB style questions}\par
\vskip\dimexpr17.94bp-12.09bp\relax
```

Hai hằng số `68.26bp` và `21.92bp` được chỉnh bằng đo bản dựng. Chúng **phụ thuộc `\topskip` và font**. Khi đưa vào `.cls` nên thay bằng đặt baseline tuyệt đối.

**Kết quả so với bản gốc (px)**

| Điểm kiểm | Gốc | Dựng (10.6 bp) |
|---|---|---|
| Baseline tiêu đề, Paper, Q1 | 215 / 282 / 328 | 215.0 / 281.9 / 327.9 |
| Baseline Q1 dòng 2 và phương án A–D | 359 / 390 / 421 / 452 / 483 | 358.9 / 389.9 / 420.9 / 451.9 / 482.9 |
| Q2 và phương án cuối | 530 / 655 | 529.3 / 653.3 (trôi 1.7) |
| Ngắt dòng Q1 | sau "The results" | **khớp** (kết thúc 1403 so với 1402) |
| Ngắt dòng Q6 | sau "If the uncertainty" | **khớp** (1391 so với 1392) |
| Q1 dòng 2, mép phải | 980 | 968 (ngắn 12) |
| Phương án D, mép phải | 549 | 555 (dài 6) |
| Bề rộng tiêu đề phần | 765 | 765 (đo ở bản 10.5 và 10.6 vì cùng cỡ tiêu đề) |
| Mép trái nhãn / chữ phương án | 134 / ≈230 | 132 / không đo riêng |

Ở cỡ **10.5 bp**, Q6 ngắt **sai** (kéo thêm chữ "in" lên dòng 1), nên chốt **10.6 bp**.

**Phạm vi của phép thử:**
- Chỉ có 3 câu, nên Q6 trong bản dựng đứng ngay sau Q2. Chỉ so được khoảng cách và ngắt dòng của nó.
- Mới kiểm 2 câu có ngắt dòng.
- Màu và hình ô vuông không được so pixel.
- Header, đồ thị, bảng và `adjustwidth` **chưa dựng thử**.

---

## C. SCL v5 (DELTA)

### C1. Registry
| ID | Tên | Thông số chốt | Trạng thái | Thao tác |
|---|---|---|---|---|
| PAGE-04 | Dọc trang | baseline đầu ≈78 bp, ragged | EXACT (px) | PROMOTED |
| PAGE-05 | Lưới phần thi | toàn khối; trục +22.6 / +37 bp | EXACT (px) | NEW |
| VR-40..42 | Nhịp phần thi | xem §1 | EXACT (px) | NEW |
| COL-03, 11 | Vai trò thêm | | ESTIMATED | REFINED |
| COL-28, 29 | Lưới đồ thị thi | #A3A3A3, #818183 | ESTIMATED | NEW |
| TYP-EXAM-TITLE | Tiêu đề phần | It 20.5 (SSP) | ESTIMATED | NEW |
| TYP-EXAM-SUB / BODY / LABEL | Câu hỏi | B 10.8; R 10.6/12.09; B | ESTIMATED / EXACT (kiểu) | NEW |
| TYP-EXAM-TAB, CREDIT | Bảng, nguồn | ≈8.7; It 8.6 | ESTIMATED | NEW |
| GEO-13 | Ô tiêu đề thi | 12.5 bp | EXACT (px) | NEW |
| GEO-14 | Rule bảng thi | 0.94 / 0.43 | ESTIMATED | NEW |
| CMP-11 | Header | recto "Examination questions" | EXACT | REFINED |
| CMP-27 | Bảng | thêm preset `exam`, hàng 20.3 | EXACT (px) | REFINED |
| CMP-38 | Tiêu đề phần thi | trang mới, có header | EXACT | NEW |
| CMP-39 | Trắc nghiệm | Qn / A–D; quy tắc dấu câu | EXACT | NEW |
| CMP-40 | Đồ thị thi | 125.6 bp, 25×25, đen trắng | EXACT (px) | NEW |
| CMP-41 | Ghi nguồn | canh phải, italic | EXACT | NEW |
| MIC-20, 25 | Đơn vị, phương án | | EXACT | REFINED / NEW |
| MIC-21 | Khoảng quanh ± | theo dữ liệu | EXACT (quan sát) | CONFLICT |
| CF-18 | Lưới toàn khối | `adjustwidth` | ESTIMATED | CONFLICT |
| CF-20 | Bảng thi khác mật độ | preset thứ ba | HYPOTHESIS (nguyên nhân) | CONFLICT |
| CF-21 | Đồ thị đen trắng | hai style | HYPOTHESIS (nguyên nhân) | CONFLICT |
| CF-22 | Openright bị bác | `openany` | ESTIMATED | CONFLICT |

### C1b. Global Rules
| ID | Quy tắc | Trạng thái | Thao tác |
|---|---|---|---|
| GR-13 | Mọi trang mở ẩn header/footer/folio. FM và thân sách **không ép recto** (`openany`) | ESTIMATED | CONFLICT |
| GR-19 | Không footer (thêm 2 trang) | EXACT | PROMOTED |
| GR-21 | Cuối chương: `\clearpage` → phần thi toàn khối, giữ header | EXACT (Ch 1) | NEW |
| GR-22 | Ba hệ câu hỏi dùng bộ đếm riêng: tự đánh giá (theo chương), hộp chuyên đề (theo hộp), thi (`Qn`) | EXACT (tách); reset của `Qn` HYPOTHESIS | NEW |

### C2. Watchlist cho Phần 6
| ID | Cần kiểm chứng |
|---|---|
| WL-01 | Khổ in thật |
| WL-02 | Tên font; ligature; số tabular |
| WL-05 | Bleed |
| WL-18 | **Đáp án** (câu tự đánh giá và câu thi): số cột, đánh số, tiêu đề theo chương, lưới nào (PAGE-02, PAGE-05 hay nhiều cột) |
| WL-19 | Glossary, Acknowledgements, Index: số cột, header, màu backmatter |
| WL-20 | Appendix |
| WL-27 | Essential Ideas ở chương khác Ch 1 |
| WL-28 | Bố cục mở chương verso, số chương 2 chữ số, tiêu đề 2 dòng |
| WL-29 | Dấu hiệu AHL |
| WL-30 | Bảng ngắt trang |
| WL-32 | Hộp và thanh móc ngắt trang |
| WL-34 | Quy tắc màu ô H2 |
| WL-35 | Quy tắc thụt trong dải nhấn |
| WL-36 | Icon tay và các icon khác |
| WL-37 | Paper 2 hoặc câu tự luận: nhãn ý con, điểm số, dòng kẻ trả lời |
| WL-38 | Reset `Qn` theo chương; màu tiêu đề phần thi ở chương khác |

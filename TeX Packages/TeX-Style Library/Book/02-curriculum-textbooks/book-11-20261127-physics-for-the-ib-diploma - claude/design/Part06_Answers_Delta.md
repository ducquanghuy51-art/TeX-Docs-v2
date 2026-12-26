# PHẦN 6/N: Answers · Delta trên SCL v5 → SCL v6 (chế độ DELTA)

**Cơ sở đo**
- 7 trang. Ảnh 1569×2032 px; `bp = px × 0.39006` (CAL-A, vẫn là giả thuyết). Ảnh trùng từng byte với trang tương ứng của sách đầy đủ.
- **File 6** (đáp án tự đánh giá): trang sách **548–551**. Trang 548 là trang mở, **verso**.
- **File 7** (đáp án câu hỏi thi): trang sách **561–563**. Trang 561 là trang mở, **recto**.
- Số trang 548 và 561 khớp ToC (Phần 1). Các trang 552–560 không có trong hai file.
- **L₀** (mép trái khối) = 132 (recto) hoặc 165.5 (verso). Khối rộng 1271 px.

---

## A. Giải mã Watchlist

| WL | Trạng thái | Kết quả |
|---|---|---|
| WL-01 Khổ in | [OPEN] | |
| WL-02 Font | [OPEN] | Tên font chưa rõ. Thêm bằng chứng về cách dàn dòng (§6). |
| WL-05 Bleed | [OPEN] | |
| WL-18 Đáp án | **[RESOLVED]** | CMP-42..48; lưới PAGE-06 và PAGE-07. |
| WL-19 Backmatter | [OPEN] (thu hẹp) | Trang mở và header backmatter đã rõ nhờ Answers. Còn Glossary, Acknowledgements, Index. |
| WL-20 Appendix | [OPEN] | |
| WL-27 Essential Ideas | [OPEN] | |
| WL-28 Mở chương verso, số 2 chữ số, tiêu đề 2 dòng | [OPEN] (thu hẹp) | Thấy trực tiếp một trang mở **backmatter** ở verso (548). Trang mở chương verso vẫn chưa thấy. |
| WL-29 Dấu hiệu AHL | [OPEN] | Tiêu đề đáp án Ch 9–11 không có dấu riêng. |
| WL-30 Bảng ngắt trang | [OPEN] | |
| WL-32 Hộp ngắt trang | [OPEN] | Mục đáp án ngắt cột và trang, nhưng đó không phải hộp. |
| WL-34, 35, 36 | [OPEN] | |
| WL-37 Paper 2 | [OPEN] (thu hẹp) | **Paper 2 tồn tại**, đánh số 3 cấp `1 / a / i`. Bố cục **phía đề** (điểm số, dòng trả lời) vẫn chưa thấy. |
| WL-38 Reset `Qn`; màu tiêu đề thi ở chương khác | [OPEN] (chỉ còn màu) | Khoá Paper 1 và Paper 2 đều bắt đầu lại từ 1 ở mỗi chương. |

---

## B. Nhật ký Delta

## §1. Geometry và nhịp dọc

### [NEW] PAGE-06 · Lưới 3 cột (đáp án tự đánh giá)
| Đại lượng | px | bp |
|---|---|---|
| Mép trái cột 1, 2, 3 (từ L₀) | 0 / 435.5 / 871 | 0 / 169.9 / 339.7 |
| Rộng cột | ≈399.5 | **155.9** |
| Khe | ≈36 | **14** |

Gốc cột đo được `[EXACT]`: recto 133 / 569 / 1004; verso 167 / 603 / 1038. Rộng và khe suy ra từ `3w + 2g = 1271` `[ESTIMATED]`.

### [NEW] PAGE-07 · Lưới 2 cột (đáp án câu hỏi thi)
Gốc cột 0 và 653 px (`[EXACT]`). Rộng ≈618 px (**241 bp**), khe ≈35 px (**13.7 bp**) `[ESTIMATED]`.

### [CONFLICT] CF-23 · Hai số cột trong cùng phần Answers
- **Nguyên nhân:** theo độ dài trung bình của mục. Đáp án tự đánh giá phần lớn là con số ngắn; đáp án Paper 2 là đoạn văn `[ESTIMATED]`.
- **Quy tắc:** môi trường `ibAnswers[cols=3|2]`, cùng token chữ và thụt.

### [NEW] Chung cho cả hai lưới `[EXACT]`
- Toàn khối, **không có cột lề**. Không kẻ phân cách cột.
- Chữ **canh trái, so le**, không thấy gạch nối.
- Đổ **tuần tự** cột 1 → 2 → 3, **không cân đáy** (đáy trang 549: 1883 / 1868 / 1876).
- Tiêu đề chương và Paper nằm **trong cột**, không trải ngang.
- Chương mới **không** sang trang hay sang cột (Ch 2 giữa cột 1 trang 548; Ch 5 giữa trang 562). Ch 3 ở đầu trang 551; không đủ dữ liệu để biết là ngắt tay hay ngẫu nhiên.

### [PROMOTED] PAGE-04 · Mẫu mới trong giới hạn
- Baseline đầu trang tiếp theo = **198** (đề xuất 200 giữ nguyên).
- Trang bắt đầu bằng tiêu đề chương: baseline 212, đỉnh chữ 180.
- Baseline thấp nhất 1921, nét thấp nhất 1926. Giới hạn đáy trang thường của Phần 4 (1924) nới thành **≤ 1926**.

### [NEW] Nhịp dọc (px `[EXACT]`)
| ID | Chuyển tiếp | px | bp đề xuất |
|---|---|---|---|
| VR-43a | Trang mở: baseline tiêu đề dòng 1 | y = 227 | 88.7 (bằng CMP-02) |
| VR-43b | Tiêu đề dòng 1 → dòng 2 | 73 | 28.5 |
| VR-43c | Tiêu đề dòng 2 → baseline tiêu đề chương đầu cột / dòng chữ đầu của cột khác | 77 / 63 | đỉnh hai loại chữ gần bằng nhau (345–347) |
| VR-44 | Leading trong một mục | 28–29 | **11.1** |
| VR-45 | Giữa mục hoặc ý | 31 | **+1** |
| VR-46a | Tiêu đề chương 2 dòng | 47 | 18.3 |
| VR-46b | Tiêu đề chương → mục đầu | 44 | 17 |
| VR-46c | Tiêu đề chương → "Paper 1" | 58 | 22.6 |
| VR-46d | Dòng cuối → "Paper n" | 58–61 | 23 |
| VR-46e | "Paper n" → dòng đầu | 43–44 | 17 |
| VR-46f | Dòng cuối → tiêu đề chương mới | **67–84** (hay gặp 71–72 và 83–84) | linh hoạt, 28–33 |

VR-46f không cố định, có thể do dàn cột bằng tay `[HYPOTHESIS]`.

## §2.1 Màu
Không có màu mới.
- **[PROMOTED] COL-02:** rule header (#6D6E73), folio (#6E6F72) và tiêu đề trang mở backmatter (#6E6F73) đều dùng xám cấu trúc.
- **[NEW] GR-23:** phần Answers **không dùng màu chương**. Tiêu đề chương trong đáp án màu đen.

## §2.2 Chữ (cỡ của font thay thế)

| Thẻ | ID | Thông số | Mốc | Trạng thái |
|---|---|---|---|---|
| [NEW] | TYP-BM-TITLE | SSP Bold **25.5 / 28.5**, COL-02 | 4 dòng khớp 25.32–25.60 bp | ESTIMATED |
| [NEW] | TYP-ANS-CH | SSP Bold **17 / 18.3**, đen | 5 mẫu: 16.2–17.1 | ESTIMATED |
| [NEW] | TYP-ANS-PAPER | SSP Regular 14.4, đen. Đề xuất làm **bí danh TYP-H-FM** (14) | "Paper 1" | ESTIMATED |
| [NEW] | TYP-ANS-BODY | EBG Regular **9.75 / 11.1**, đen, số lining. Nhãn không đậm | Dựng thử ở §6 | ESTIMATED |

- Cap của TYP-BM-TITLE là 44 px, bằng TYP-CH (44) và gần TYP-TOC-TITLE (≈45). Cỡ khớp rộng của ba token là 25.5 / 24.8 / 24.3. Có thể cùng một cỡ gốc khác tracking `[HYPOTHESIS]`. Trước mắt giữ ba token.
- TYP-ANS-BODY nhỏ hơn TYP-BODY (10.7/12).
- `[HYPOTHESIS]` Một số khối thoáng chữ hơn khối bên cạnh (mục 74 trang 549; phần "a i, ii" trang 551; mục 1 Paper 2 Ch 11), nhận xét bằng mắt. Có thể do chỉnh tracking để lấp cột.

## §2.3 Hình học
Không có nét, khung hay ô vuông mới trong phần Answers.
**[PROMOTED] GEO-01:** rule header dày 5.17 px ở cả 5 trang có header, khớp 2.0 bp.

## §3.1 và §3.12 Trang mở backmatter

### [NEW] CMP-42 · Tiêu đề mở backmatter
- **Cấu tạo:** TYP-BM-TITLE, 2 dòng, canh trái **sát mép khối L₀** (mực x = 167–169 verso, 134–135 recto). Không số, không rule, **không khối xám**.
- **Đánh số:** không.
- **Hành vi `[EXACT]`:**
  - Trang mở **không header, folio, footer** (2/2).
  - Nội dung nhiều cột bắt đầu ngay dưới, cùng trang.
  - Mở được trên **cả verso (548) và recto (561)**.
  - Ngắt dòng của hai tiêu đề không theo cùng một vị trí ngữ nghĩa ("…questions in / Chapters 1 to 12"; "…examination / questions in Chapters 1 to 12"), và khác cách ngắt trong ToC. Vì vậy `.cls` phải cho nhập `\\` thủ công.
- **LaTeX:** `\ibbackmattertitle{...}` đặt baseline tuyệt đối, `\thispagestyle{empty}`, `\clearpage` (không `\cleardoublepage`), rồi mở `multicols`.

### [CONFLICT] CF-24 · Trang mở backmatter khác trang mở FM
| | FM (Contents, Introduction) | Backmatter (Answers) |
|---|---|---|
| Khối xám CMP-01 | có | **không** |
| Gốc tiêu đề | cột chữ (+101.4 bp) | **mép khối (+0)** |
| Baseline | 227–228 | 227 |
| Cỡ khớp rộng | 24.3 | 25.5 |

- **Nguyên nhân:** backmatter dùng toàn khối nên không có cột lề để đặt khối `[ESTIMATED]`.
- **Quy tắc:** CMP-01 chỉ dùng cho FM và trang mở chương. Sửa phạm vi "mọi trang mở FM" thành đúng nghĩa đen: **FM**, không áp cho backmatter.

## §3.2 Header

### [REFINED] CMP-11 · Biến thể backmatter `[EXACT]`
| | Verso | Recto |
|---|---|---|
| Chữ (TYP-HDR, đen) | `Answers` (tên chung), bắt đầu x ≈ 164, sát L₀ | Tiêu đề phần đầy đủ, kết thúc ở 1402 |
| Folio (đậm) và rule | COL-02 | COL-02 |
| Ví dụ | 550, 562 | 549, 551, 563 |

- **LaTeX:** `\markboth{Answers}{Answers to examination questions in Chapters 1 to 12}`. Mark **không đổi** theo tiêu đề chương bên trong.
- **[PROMOTED]** Cấu trúc chung của header: verso mang tên cấp trên, recto mang tên cấp hiện hành. Đúng cho thân chương (Phần 4) và backmatter. FM vẫn là ngoại lệ (verso không chữ).

## §3.12 Thành phần đáp án

### [NEW] CMP-43 · Tiêu đề chương trong đáp án
- **Cấu tạo:** `N Tên chương`, TYP-ANS-CH, canh trái trong cột. Được ngắt 2 dòng, **không thụt treo**.
- **Đánh số:** số chương và một khoảng trắng.
- **Hành vi:** VR-46a/b/f. Phải đi cùng nội dung theo sau `[HYPOTHESIS]` (không mẫu nào bị bỏ rơi ở đáy cột).
- **LaTeX:** `\ibanschapter{N}{Tên}`, `\needspace` ≈ 4 dòng.

### [NEW] CMP-44 · Tiêu đề Paper
- **Cấu tạo:** `Paper 1`, `Paper 2`; TYP-ANS-PAPER; thụt 0.
- **Đánh số:** theo đề thi. Đáp án tự đánh giá không có cấp này.
- **Hành vi:** VR-46c..e.

### [NEW] CMP-45 · Lưới khoá trắc nghiệm
- **Cấu tạo:** các cặp `số  chữ cái`, TYP-ANS-BODY, cả hai không đậm. Hàng cách 31 px.
- **Dạng phổ biến `[EXACT]`:** **5 cặp mỗi hàng**, đọc ngang.

| | Cặp 1–5, toạ độ từ gốc cột (px) |
|---|---|
| Số | 0, 100, 199, 299, 394–395 |
| Chữ cái, hàng 1 chữ số | 35, 135, 233–234, 334, 437 |

  Với số 2 chữ số, chữ cái dịch phải thêm ≈8 px.
- **Đánh số:** theo `Qn`, nhưng **bỏ chữ "Q"**.
- **Hành vi:** reset theo chương `[EXACT]`.

### [CONFLICT] CF-25 · Lưới khoá không đều
- Ch 6 xếp 7 cặp một hàng; Ch 10 xếp 4; Ch 11 xếp 6–7 với bước khác. Ch 9 có ô ghép `9 a B  b B`.
- **Nguyên nhân:** đặt tab thủ công `[ESTIMATED]`.
- **Quy tắc:** `\ibkeygrid[per=5]{B,B,C,...}` mặc định 5, bước 100 px (39 bp); cho phép ghi đè `per` và từng ô.

### [NEW] CMP-46 · Danh sách đáp án treo nhiều cấp
- **Cấu tạo:** `số – ý – ý con – nội dung`, nhãn **không đậm**, không màu, không dấu chấm.

| Gốc (từ gốc cột) | PAGE-06 | PAGE-07 |
|---|---|---|
| Số | 0 | 0 |
| Nội dung khi không có ý, hoặc nhãn ý `a` | ≈36 px (14 bp) | ≈37 (**14.4 bp**) |
| Nội dung sau `a`, hoặc nhãn `i` | ≈74 (29 bp) | ≈75 (**29.3 bp**) |
| Nội dung sau `i` | ≈111 (43 bp) | ≈118 (**46 bp**) |

  14.4 bp trùng thụt phương án của CMP-39 và gần `\parindent` (14.2).
- **Đánh số `[EXACT]`:**
  - Reset theo chương.
  - **Bỏ số** khi không có đáp án (ví dụ Ch 2 nhảy 2 → 4).
  - Nhãn ghép `a, c`.
  - Đáp án tự đánh giá Ch 3 đi tới ít nhất 56; Ch 2 tới ít nhất 159.
- **Hành vi:**
  - Dòng nối treo tại gốc nội dung.
  - **Ngắt được giữa mục qua cột và trang**, kể cả giữa một câu (548 → 549), không lặp nhãn.
- **LaTeX:** macro nhận **nhãn tường minh** (`\ans{8}{a}{...}`), không dùng bộ đếm tự tăng vì số bị nhảy.

### [CONFLICT] CF-26 · Canh số mục
- Ch 2 trang 548: số 1 và 2 chữ số **canh phải** (số "7" lùi vào so với "11").
- Ch 3 trang 551: số **canh trái** (1–9 và 10 cùng mép).
- **Nguyên nhân:** hai người dàn hoặc hai style tab `[HYPOTHESIS]`.
- **Quy tắc:** mặc định canh trái; `compat-source` cho phép canh phải theo khối.

### [NEW] CMP-47 · Ý ngắn xếp song song
- **Cấu tạo:** hai ý ngắn chung một dòng: `1 a 10⁻³ kg    c 10 kg`. Dạng `i … ii …` cũng vậy.
- **Đánh số:** thứ tự đọc có thể **theo cột** (a, b bên trái; c, d bên phải) hoặc **theo hàng** (a rồi b trên một dòng).
- **Hành vi:** vị trí tab thứ hai thay đổi theo mục (nhãn ở ≈ +165 đến +260 px).
- **LaTeX:** `\anstwo[tab=80bp]{a}{...}{c}{...}`.

### [NEW] CMP-48 · Công thức trong đáp án
- Phân số **chữ** xếp chồng với vạch dài (`resistance = potential difference / current`), chữ đứng cỡ thân.
- Mũi tên phản ứng `→`; chỉ số khối và số nguyên tử đặt trước ký hiệu hạt nhân.
- Gạch đầu dòng **•** cho ý liệt kê trong một đáp án (Ch 4). Khác CMP-16.
- Không đánh số công thức (GR-18 giữ nguyên).
- **LaTeX:** `\dfrac{\text{..}}{\text{..}}`. Hạt nhân dùng `mhchem` hoặc `\prescript`.

## §4. Vi chi tiết

| Thẻ | ID | Chi tiết |
|---|---|---|
| [NEW] | MIC-26 | Đáp án là mảnh câu thường **không có dấu chấm cuối**; câu giải thích đầy đủ thường có. Nguồn không nhất quán, giữ theo dữ liệu |
| [NEW] | MIC-27 | Nhiều giá trị hoặc nhiều ý trong một đáp án ngăn bằng `;` |
| [REFINED] | MIC-15 | Có cả `50 000`, `170 000`, `10 000` (nhóm bằng khoảng trắng) |
| [REFINED] | MIC-20 | Luỹ thừa âm nhất quán. Lỗi lẻ: `kg ms⁻¹` (thiếu khoảng, trang 550) |
| [NEW] | CF-16 (thêm) | Lỗi nguồn: mất số câu "4" (Ch 3 tự đánh giá), mất số "3" ở Paper 2 Ch 2 và số "2" ở Paper 2 Ch 3; cụm "pulls the    molecules" có khoảng thừa; chỉ số hạt nhân lệch hàng. Việc xác định "mất số" dựa trên chuỗi nhãn ý lặp lại `[ESTIMATED]` |

### [CONFLICT] CF-27 · Nội dung lệch giữa các phần
- "1 **Measurement** and uncertainties" (đáp án tự đánh giá) so với "**Measurements** and uncertainties" (đáp án thi, header, ToC).
- "Ionising" (`-ise`) so với GR-01 (`-ize`).
- **Nguyên nhân:** lỗi biên tập `[ESTIMATED]`.
- **Quy tắc:** nội dung theo dữ liệu. Trong `.cls`, tên chương nên sinh từ một nguồn duy nhất, có tuỳ chọn ghi đè.

## §5. Quy tắc ẩn

- **[NEW]** Backmatter tối giản: không màu chương, không đậm trong danh sách, không nền, không icon.
- **[PROMOTED]** Ánh xạ đáp án theo bộ đếm: Ch 1 tự đánh giá có đáp án 1–7 (đề có 1–8; câu 8 là bài bảng tính). Paper 1 Ch 1 có đúng 10 đáp án, khớp Q1–Q10 của Phần 5.
- **[PROMOTED] GR-16:** bộ đếm câu tự đánh giá reset theo chương (Ch 3 bắt đầu lại từ 1).
- **[PROMOTED] GR-22:** reset của `Qn` theo chương: HYPOTHESIS → ESTIMATED (suy từ khoá đáp án).
- **[PROMOTED] GR-13:** trang mở không ép recto, thêm bằng chứng trực tiếp ở backmatter.

---

## §6. LaTeX đã dựng thử (LuaLaTeX, EB Garamond)

```latex
\columnsep=13.7bp                      % khối 495.8bp, multicols{2}
\newlength\ibA \ibA=14.4bp  \newlength\ibB \ibB=29.3bp
\newcommand\ans[3]{\par\vskip1bp\noindent\hangindent=\ibB\hangafter=1
  \makebox[\ibA][l]{#1}\makebox[\dimexpr\ibB-\ibA][l]{#2}#3\par}
\newcommand\ansr[2]{\par\vskip1bp\noindent\hangindent=45.9bp\hangafter=1
  \hspace*{\ibB}\makebox[16.6bp][l]{#1}#2\par}
% thân: \fontsize{9.75bp}{11.1bp}\selectfont\raggedright
% \hyphenpenalty=10000 \exhyphenpenalty=10000, Numbers=Lining, \parskip=0pt
```

**Nội dung thử:** 5 đáp án Paper 2 của Ch 2 (trang 561), tổng 24 dòng gốc.

| Cỡ | Dòng ngắt đúng như gốc |
|---|---|
| 9.6 bp | 13/24 |
| **9.7 – 9.8 bp** | **19/24** |
| 9.85 – 9.9 bp | 16/24 |
| 10.0 bp | 17/24 |
| 10.2 bp | 10/24 |

- **Nhịp dọc khớp:** dựng ra 28.5 và 31.0 px; gốc đo 28–29 và 31.
- **Bề rộng dòng:** ở những dòng ngắt cùng chỗ đã so (đoạn "a" và "b"), mép phải lệch ≤ 11 px.
- **5 dòng lệch ở 9.75 bp** bắt nguồn từ **2 điểm ngắt** (đoạn "d" và đoạn "ii"). TeX kéo thêm một từ ("the", "acting") lên dòng, và các dòng sau lệch theo. Không cỡ nào từ 9.5 đến 10.6 bp tái tạo được hai đoạn này.
  - Nguyên nhân khả dĩ: bản gốc dùng bộ dàn đoạn khác, hoặc tracking riêng `[HYPOTHESIS]`.
  - **Quy tắc:** muốn trùng tuyệt đối phải ngắt dòng tay trong dữ liệu (`\\` hoặc `\linebreak`), không đổi cỡ chữ.
- **Chưa dựng thử:** lưới 3 cột, lưới khoá trắc nghiệm, tiêu đề trang mở, header, công thức.

---

## C. SCL v6 (DELTA)

### C1. Registry
| ID | Tên | Thông số chốt | Trạng thái | Thao tác |
|---|---|---|---|---|
| PAGE-04 | Dọc trang | nét thấp nhất trang thường ≤1926 | EXACT (px) | PROMOTED |
| PAGE-06 | 3 cột | 155.9 / khe 14 | ESTIMATED (gốc cột EXACT) | NEW |
| PAGE-07 | 2 cột | 241 / khe 13.7 | ESTIMATED (gốc cột EXACT) | NEW |
| VR-43..46 | Nhịp đáp án | 11.1 +1; tiêu đề xem §1 | EXACT trừ 46f | NEW |
| COL-02 | Màu backmatter | rule, folio, tiêu đề | ESTIMATED | PROMOTED |
| TYP-BM-TITLE | Tiêu đề backmatter | B 25.5/28.5 | ESTIMATED | NEW |
| TYP-ANS-CH | Chương | B 17/18.3 | ESTIMATED | NEW |
| TYP-ANS-PAPER | Paper | bí danh H-FM, đo 14.4 | ESTIMATED | NEW |
| TYP-ANS-BODY | Đáp án | EBG 9.75/11.1 | ESTIMATED (dựng thử một phần) | NEW |
| GEO-01 | Rule | 2.0 bp | EXACT | PROMOTED |
| CMP-01 | Khối mở | không dùng cho backmatter | EXACT | CONFLICT |
| CMP-11 | Header | verso `Answers`; recto tên phần; xám | EXACT | REFINED |
| CMP-42 | Tiêu đề mở BM | tại L₀, 2 dòng, ngắt tay | EXACT | NEW |
| CMP-43 | Chương trong đáp án | trong cột, không thụt treo | EXACT | NEW |
| CMP-44 | Paper n | | EXACT | NEW |
| CMP-45 | Khoá trắc nghiệm | 5 cặp, bước 39 bp | EXACT (px, dạng phổ biến) | NEW |
| CMP-46 | Danh sách treo | 0 / 14.4 / 29.3 / 46; ngắt được | EXACT (px) | NEW |
| CMP-47 | Ý song song | tab tay | EXACT (quan sát) | NEW |
| CMP-48 | Toán đáp án | phân số chữ, •, hạt nhân | EXACT (quan sát) | NEW |
| MIC-15, 20, 26, 27 | Vi chi tiết | | EXACT | REFINED / NEW |
| CF-16 | Lỗi nguồn | thêm mất số câu | ESTIMATED | REFINED |
| CF-23 | 3 và 2 cột | tham số `cols` | ESTIMATED | CONFLICT |
| CF-24 | Mở BM khác mở FM | master riêng | ESTIMATED | CONFLICT |
| CF-25 | Lưới khoá không đều | `per` ghi đè được | ESTIMATED | CONFLICT |
| CF-26 | Canh số mục | trái; compat phải | HYPOTHESIS (nguyên nhân) | CONFLICT |
| CF-27 | Tên chương, `-ise` | theo dữ liệu | EXACT (lệch chữ) | CONFLICT |

### C1b. Global Rules
| ID | Quy tắc | Trạng thái | Thao tác |
|---|---|---|---|
| GR-13 | Trang mở ẩn header/folio/footer; `openany` | ESTIMATED (chương); EXACT (BM) | PROMOTED |
| GR-16 | Câu tự đánh giá reset theo chương | EXACT | PROMOTED |
| GR-19 | Không footer (thêm 7 trang) | EXACT | PROMOTED |
| GR-22 | `Qn` reset theo chương | ESTIMATED | PROMOTED |
| GR-23 | Backmatter dùng xám cấu trúc, không màu chương | EXACT (Answers) | NEW |
| GR-24 | Backmatter: toàn khối, nhiều cột, đổ tuần tự, không cân đáy, không gạch nối | EXACT (không gạch nối: quan sát) | NEW |
| GR-25 | Header: verso = cấp trên, recto = cấp hiện hành (trừ FM) | EXACT (thân, Answers) | NEW |

### C2. Watchlist cho Phần 7
| ID | Cần kiểm chứng |
|---|---|
| WL-01 | Khổ in thật |
| WL-02 | Tên font; ligature; số tabular; tracking co giãn |
| WL-05 | Bleed |
| WL-19 | Glossary, Acknowledgements, Index: số cột, kiểu mục từ, header verso (tên riêng hay tên chung), trang mở |
| WL-20 | Appendix |
| WL-27 | Essential Ideas ở chương khác Ch 1 |
| WL-28 | Mở chương verso, số chương 2 chữ số, tiêu đề chương 2 dòng |
| WL-29 | Dấu hiệu AHL |
| WL-30 | Bảng ngắt trang |
| WL-32 | Hộp và thanh móc ngắt trang |
| WL-34 | Quy tắc màu ô H2 |
| WL-35 | Quy tắc thụt trong dải nhấn |
| WL-36 | Icon tay và icon khác |
| WL-37 | Bố cục đề Paper 2: nhãn ý, điểm số, dòng trả lời |
| WL-38 | Màu tiêu đề phần thi ở chương khác |

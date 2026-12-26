# PHẦN 2/N: Introduction · Delta trên SCL v1 → SCL v2 (chế độ DELTA)

**Cơ sở đo:** 2 trang, ảnh raster 1569×2032 px, đơn vị và CAL-A giữ nguyên như Phần 1 (1 px = 0.39006 bp, vẫn là giả thuyết).
- Trang 1 (P2-a) là trang mở, **recto**, không in folio. Suy ra là `vii`.
- Trang 2 (P2-b) là **verso**, folio `viii`.

---

## A. Giải mã Watchlist

| WL | Trạng thái | Kết quả |
|---|---|---|
| WL-01 Khổ in thật | [OPEN] | Không có dữ liệu mới. |
| WL-02 Font, ligature, kiểu số | [OPEN] | Mới thấy thêm serif Italic và serif đậm. Số trong `2014` là lining. Tên font vẫn chưa xác định. |
| WL-03 Lề dọc, `\textheight`, footer | [OPEN] | Thu hẹp: baseline thấp nhất 1879 px (733 bp), tức lề dưới ≤ 59.7 bp tính từ baseline. Hai trang FM không có footer. |
| WL-04 Lưới baseline, leading thân bài | **[RESOLVED]** (frontmatter) | Leading 12 bp. **Không bám lưới baseline**, khoảng cách cộng dồn. Phần thân chương chuyển sang WL-21. |
| WL-05 Bleed khối màu | [OPEN] | Khối mở vẫn chỉ chạm mép trên ảnh. |
| WL-06 Cột lề có lật gương không | **[RESOLVED]** (frontmatter) | Cột lề **luôn ở bên trái**: recto (P2-a) x = 132–363; verso (P2-b) cột chữ vẫn bắt đầu ở 424. Parity của khối mở xem CF-02. |
| WL-07 Tiêu đề dài 2 dòng | [OPEN] | Không có mẫu. |
| WL-08 Header chuẩn | [OPEN] | Thu hẹp: verso **chỉ có folio và rule** (2/2 mẫu: vi, viii). Chưa có trang recto tiếp theo nào ngoài TOC trang v. |
| WL-09 Folio đầu Introduction | **[RESOLVED]** | Introduction bắt đầu ở **vii**, ToC ghi `vi` là sai (CF-01). |
| WL-10 Chu kỳ màu và tint trong thân chương | [OPEN] | Xuất hiện màu xanh lá mới ngoài chu kỳ (COL-12). |
| WL-11 Trang mở chương, openright | [OPEN] | Thu hẹp: trang mở FM nằm ở cả verso (TOC iv) lẫn recto (Intro vii). |
| WL-12 Tiêu đề mục trong chương | [OPEN] | Mới có tiêu đề FM (CMP-17, CMP-18). |
| WL-13 `\parindent`, `\parskip`, leading, số cột | **[RESOLVED]** (frontmatter) | 14.2 bp / 0 / 12 bp / 1 cột. |
| WL-14 Hộp, icon, bộ đếm, ngắt trang | [OPEN] | Mới có nhãn lề và 2 icon (CMP-19..21). |
| WL-15 Công thức | [OPEN] | |
| WL-16 Hình, bảng, caption | [OPEN] | |
| WL-17 Danh sách | **[RESOLVED]** (bullet cấp 1) | Xem CMP-16. Danh sách đánh số và lồng cấp chuyển sang WL-22. |
| WL-18 Câu hỏi thi, đáp án | [OPEN] | |
| WL-19 Backmatter | [OPEN] | |
| WL-20 Appendix | [OPEN] | Có thêm thông tin trái ngược (CF-04). |

---

## B. Nhật ký Delta

## §1. Geometry, lưới, nhịp dọc

### [PROMOTED] PAGE-01 hai mặt: ESTIMATED → EXACT (theo px)
| Trang | Cột chữ (mép mực trái) | Rule | Mép phải dài nhất của chữ |
|---|---|---|---|
| P2-a recto | 390–391 | (trang mở, không có) | 1402 |
| P2-b verso | 424–425 | 166 → 1436 | 1433 |

Mép chữ lệch đúng 33–34 px giữa hai mặt, khớp Phần 1.

### [REFINED] PAGE-02 → lưới dùng chung cho cả frontmatter
- Khối trang **495.8 = cột lề 101.4 + cột chữ 394.5 bp**.
- Giá trị "ghi chú ≤ 394.4" ở Phần 1 chính là **bề rộng cột chữ chuẩn**. Cột chữ kết thúc đúng mép phải rule: ESTIMATED → EXACT theo px (lệch ≤ 3 px).
- Trục số trang 459.5 bp chỉ áp dụng cho ToC.

| Mép trái cột chữ | px | bp |
|---|---|---|
| Recto | 132 + 259–260 | **152.9** |
| Verso | 165–166 + 259–260 | **165.9** |

### [CONFLICT] CF-03 · Phác thảo `geometry` ở §6 Phần 1 không đủ cho thân bài
- **Nguyên nhân:** cột lề không lật gương. Vì vậy lề trái cột chữ không phải cặp `inner/outer` đối xứng: recto cần trái 152.9 / phải 64.6, verso cần trái 165.9 / phải 51.6.
- **Quy tắc tổng quát:** khai báo `textwidth=394.5bp`, rồi gán trực tiếp hai biến lề chẵn/lẻ. Header kéo ra trái 101.4 bp.
- **Đã chạy thử** bằng `pdflatex`: rule recto 51.5→547.4 bp, verso 64.5→560.4 bp; chữ bắt đầu 152.9 / 165.9 bp. Kết quả khớp px gốc (132→1403; 166→1436).

```latex
\usepackage[paperwidth=612bp,paperheight=792.6bp,textwidth=394.5bp,
            left=152.9bp,top=66bp,bottom=55bp]{geometry} % bottom: HYPOTHESIS
\setlength\oddsidemargin {\dimexpr152.9bp-1in\relax}
\setlength\evensidemargin{\dimexpr165.9bp-1in\relax}
\fancyhfoffset[L]{101.4bp}
```

### [NEW] Mốc dọc trang FM
| Mốc | px | bp | Trạng thái |
|---|---|---|---|
| Baseline tiêu đề mở "Introduction" | 227–228 | 88.7 | `[EXACT]`, trùng "Contents" |
| Tiêu đề mở → baseline thân đầu (VR-15) | 227 → 295 = 68 | 26.5 | `[EXACT]` |
| Baseline thân đầu, trang tiếp | 195 | 76.1 | `[EXACT]` |
| Baseline header → baseline thân đầu | 65 | 25.4 | `[EXACT]` |
| Baseline thấp nhất (P2-a) | 1879 | 732.9 | `[EXACT]` |

`top=66bp` kết hợp cỡ 10.7/12 cho baseline đầu ở 75.96 bp (đã đo trên PDF chạy thử).

### [NEW] Mô hình khoảng cách cộng dồn (VR-16..VR-24) `[EXACT]` px, `[ESTIMATED]` phân rã
Công thức: **Δbaseline = 12 bp + Σ phần cộng thêm.** Các phần cộng thêm được **cộng lại**, không lấy giá trị lớn nhất.

| ID | Phần cộng thêm | bp |
|---|---|---|
| VR-16 | Dòng → dòng, đoạn → đoạn (`\parskip=0`) | 0 |
| VR-17 | Trước danh sách | +3 |
| VR-18 | Giữa các item | +3 |
| VR-19 | Sau danh sách | +6 |
| VR-20 | Trước H-FM | +10 |
| VR-21 | Sau H-FM | +3 |
| VR-22 | Trước H-NAME | +7 |
| VR-23 | Sau H-NAME | +3 |

| Chuyển tiếp | Đo gốc (px) | Phân rã | PDF chạy thử (px) |
|---|---|---|---|
| Dòng → dòng | 31 (±1) | 12 | 30.8 |
| Đoạn → item đầu; item → item | 38–39 | 12+3 | 38.5 |
| Item cuối → đoạn | 46 | 12+6 | 46.1 |
| Item cuối → H-FM | 71 | 12+6+10 | 71.8 |
| Đoạn → H-FM | 56–57 | 12+10 | không thử riêng |
| H-FM → thân; H-NAME → thân | 39 | 12+3 | 38.5 |
| H-FM → H-NAME | 56 | 12+3+7 | không thử riêng |
| Thân → H-NAME | 49 | 12+7 | 48.7 |

**VR-VAR (tinh chỉnh VR-11):** leading 12 bp của ghi chú ToC chính là leading thân bài. Nhịp mục ToC 15 bp bằng đúng 12+3 `[ESTIMATED]`.

## §2. Design tokens

### §2.1 Màu
| Thẻ | ID | HEX (pixel lõi) | Vai trò |
|---|---|---|---|
| [NEW] | COL-12 | #4BAD32 | Nhãn lề "Nature of Science" và thanh móc. Khác COL-03 #67B52D: kênh R lệch 28 |
| [NEW] | COL-13 | #F18308 | Icon Skills. Khác COL-10 #E95815 |
| [NEW] | COL-14 | #5B5B5E | Chữ H-NAME. Đậm hơn COL-02 (#6E6F73). Nét mảnh nên độ chắc thấp (WL-25) |
| [REFINED] | COL-01 | #000000 | Thêm: chữ H-FM, thân bài |
| [REFINED] | COL-02 | #6E6F73 | Thêm: ô bullet, ô vuông H-FM (lõi pixel khớp đúng) |
| [REFINED] | COL-06 | #005EB0 | Thêm: icon International mindedness (lõi pixel khớp đúng) |
| [PROMOTED] | COL-11 | đo lại #029CEB | Khớp trong ±5, giữ #009EE7. ESTIMATED, 2 phần |

Chưa thấy tint nào. COL-12..14 là màu **chức năng**, không tham gia RULE-COLOR.

### §2.2 Chữ
| Thẻ | ID | Thông số | Trạng thái |
|---|---|---|---|
| [NEW] | TYP-BODY | Serif Regular, COL-01. EBG 10.7 bp (đo 27.0–27.8 px trên 7 dòng) / **12 bp**. Gốc ≈ 11/12. **Canh trái, mép phải so le**, không thấy gạch nối ngắt dòng | cỡ ESTIMATED; canh lề EXACT |
| [REFINED] | TYP-TOC-NOTE | Trở thành **bí danh của TYP-BODY** | ESTIMATED |
| [NEW] | TYP-BODY-IT | Italic cùng cỡ | EXACT (kiểu) |
| [NEW] | TYP-BODY-KEY | Serif đậm cùng cỡ, COL-01. Độ đậm SemiBold hay Bold chưa xác định; tạm chọn EBG SemiBold | HYPOTHESIS (độ đậm) |
| [NEW] | TYP-H-FM | Sans Regular (không đậm), đen. Cap 24 px. SSP Regular khớp rộng 13.8–14.2 bp, chốt 14. Gốc ≈ 13.5 | ESTIMATED |
| [NEW] | TYP-H-NAME | Sans Regular, COL-14. Cap ≈20 px. SSP Regular 12.1 bp | ESTIMATED |
| [NEW] | TYP-MARGIN-LABEL | Sans Bold, trắng. Cap 18 px. SSP Bold ≈10.4 bp | ESTIMATED |
| [REFINED] | TYP-TOC-TITLE | Dùng chung cho tiêu đề mở "Introduction". SSP Bold khớp 61.6 px (Contents: 62.25) | PROMOTED: phạm vi = tiêu đề mở FM |
| [REFINED] | TYP-URL | Có chữ hoa trong đường dẫn: `/IBextras` | EXACT |

### §2.3 Hình học
| Thẻ | ID | Thông số (px → bp) |
|---|---|---|
| [NEW] | GEO-04 | Ô bullet vuông đặc 15×15 → 5.85 bp, COL-02, góc 0. **Đáy nằm trên baseline** |
| [NEW] | GEO-05 | Ô vuông H-FM 22×22 → 8.6 bp, COL-02. Đáy nằm trên baseline, cao ≈ 0.92× cap-height |
| [NEW] | GEO-06 | Móc nhãn lề: hộp 227×45 → 88.5×17.6 bp, cộng thanh dọc rộng 6 px (2.35 bp, **bằng GEO-01**) cao 45 px (17.6 bp), liền mép trái hộp |
| [PROMOTED] | GEO-03 | Kiểm chiếu cột pixel: P2-a rộng 231 px (x = 166→397), cao 245. Kích thước khớp TOC (231×244) |

## §3.1 Frontmatter

### [CONFLICT] CF-01 · Folio Introduction: ToC ghi `vi`, thực tế là `vii`
- **Bằng chứng:** trang ToC thứ ba mang folio `vi`; trang sau trang mở Introduction mang `viii`. Ảnh của 3 trang TOC và 2 trang Introduction **trùng từng byte** (MD5) với trang PDF 4–6 và 7–8 của sách đầy đủ. Vì vậy hai phần nối liền nhau, và trang mở (PDF 7) nằm giữa `vi` và `viii`.
- **Nguyên nhân khả dĩ:** số trong ToC được nhập tay hoặc chưa cập nhật sau khi dàn lại trang `[HYPOTHESIS]`.
- **Quy tắc:** lớp LaTeX sinh số bằng `\pageref`, kết quả là `vii`. Muốn giống bản gốc tuyệt đối thì chỉ ghi đè trong dữ liệu `.toc`, không đưa vào `.cls`.

### [CONFLICT] CF-02 · Parity của khối mở CMP-01
| Trang mở | Parity trang | Khối x (px) | Toạ độ cột lề đúng parity | Hệ quả |
|---|---|---|---|---|
| TOC iv | verso | 132 → 363 | 165 → 396 | Khối cách chữ 63 px |
| Intro vii | recto | 166 → 397 | 132 → 363 | Khối **đè 6 px lên chữ "I"** (chữ I chiếm x ≈ 392→403) |

- Hai trang mang toạ độ **hoán đổi cho nhau**.
- **Nguyên nhân:** hoặc master trang mở gán ngược trái/phải, hoặc khối được neo theo cạnh đối diện có chủ ý `[HYPOTHESIS]`. Chữ và khối cùng màu COL-02 nên chân chữ "I" hoà vào khối, nghiêng về khả năng lỗi.
- **Quy tắc đề xuất:**
  - Mặc định `compat-source=true` vì đích là mô phỏng 100%: `x_verso = 132 px (51.5 bp)`, `x_recto = 166 px (64.6 bp)`.
  - Khi `false`: khối trùng cột lề, recto x = 51.5 bp, verso x = 64.5 bp.
  - Phải kiểm lại ở trang mở chương (WL-26).

### [REFINED] CMP-01 · Khối mở
Dùng cho mọi trang mở FM (2/2). Cao 95.2–95.6 bp, rộng 90.1 bp. Vẽ **trước** tiêu đề; nếu vẽ sau vẫn không khác về thị giác vì cùng màu.

### [REFINED] CMP-02 · Tiêu đề mở FM (đổi tên từ "Tiêu đề Contents")
Cùng token, cùng baseline 88.7 bp, canh gốc cột chữ cho cả "Contents" và "Introduction": EXACT. Không số, không rule.

## §3.2 Header và folio

- **[PROMOTED] CMP-13 → EXACT (px):** `viii` có mép mực trái x = **107 px**, trùng `vi` (107), đối xứng với `v` (cách mép phải 108). Folio **neo theo mép ngoài**, nở vào trong: `viii` chiếm 107→147, khe tới rule còn 19 px.
- **[PROMOTED] CMP-11 verso: HYPOTHESIS → ESTIMATED:** header verso chỉ có folio (2/2), không có chữ chạy. Cặp `v Contents` bên trái ở TOC trang v càng giống một phần thừa, vì không verso nào khác có chữ.
- **[REFINED] CMP-12:** rule P2-b nằm ở y = 137→143, x = 166→1436, trùng toạ độ Phần 1.
- **[PROMOTED] Trang mở ẩn header, footer, folio:** nay có 2/2 trang mở FM.

## §3.4 Tiêu đề cấp trong frontmatter

### [NEW] CMP-17 · H-FM có ô vuông
- **Mẫu:** Using this book; Author profiles; Authors’ acknowledgements.
- **Cấu tạo:** GEO-05 tại **mép trái cột chữ** (không treo ra lề); gốc chữ ở +44 px (**17.2 bp**); TYP-H-FM. Không rule, không nền.
- **Đánh số:** không.
- **Hành vi:** khoảng cách theo VR-20/21. Đoạn ngay sau **không thụt đầu dòng**. Mẫu dài nhất rộng 459 px, 1 dòng. Cách canh khi 2 dòng chưa có mẫu; đề xuất treo ở 17.2 bp.
- **LaTeX:** macro riêng dùng `\vskip` và `\@afterheading`. Không dùng khoảng cách mặc định của `titlesec` (xem GR-11).

### [NEW] CMP-18 · H-NAME
- **Mẫu:** John Allum; Christopher Talbot.
- **Cấu tạo:** TYP-H-NAME, thụt 0, không ô vuông.
- **Đánh số:** không.
- **Hành vi:** VR-22/23; đoạn sau không thụt. Nên giữ cùng trang với ≥ 2 dòng sau nó `[HYPOTHESIS]`.
- **LaTeX:** biến thể cấp dưới của CMP-17.

## §3.10 Đoạn văn và danh sách

### [NEW] CMP-15 · Đoạn thân bài
- **Cấu tạo:** TYP-BODY trong cột 394.5 bp, ragged-right.
- **Hành vi `[EXACT]`:**
  - Thụt đầu dòng 36–37 px (**14.2 bp**) cho đoạn nối tiếp một đoạn thường.
  - **Không thụt** sau tiêu đề mở, H-FM, H-NAME, hoặc sau danh sách ("Each of the core…").
  - Đoạn đứng **trước** danh sách vẫn thụt bình thường ("Special features…").
- **LaTeX:** `\raggedright` đặt `\parindent` về 0, nên phải gán lại `\parindent=14.2bp` **sau** nó. Sau danh sách, để đoạn mới tự không thụt bằng `\@afterindentfalse` hoặc `\noindent` trong môi trường (phần chặn thụt sau danh sách chưa được chạy thử riêng bằng macro tự động).

### [NEW] CMP-16 · Danh sách ô vuông cấp 1
- **Cấu tạo:** GEO-04 tại mép trái cột chữ; chữ treo ở +36–37 px (**14.2 bp, bằng `\parindent`**). Khe ô → chữ ≈ 8.35 bp. Dòng tiếp theo thẳng hàng với chữ.
- **Đánh số:** không. Có thể mở đầu bằng nhãn đậm kèm dấu hai chấm: **Core:**, **Options:**.
- **Hành vi:**
  - Cạnh phải **không thụt**, dùng hết cột chữ.
  - VR-17..19.
  - **Được ngắt trang giữa các item** (danh sách tiếp từ P2-a sang P2-b) `[EXACT]`. Ngắt bên trong một item: chưa thấy.
  - Item có thể kèm vật thể lề (CMP-19..21).
- **LaTeX (đã chạy thử khoảng cách):**

```latex
\usepackage{enumitem}
\parskip=0pt
\renewcommand\normalsize{\fontsize{10.7bp}{12bp}\selectfont}
\newcommand\ibVS[1]{\par\nobreak\vskip#1\relax} % chỉ dùng trước tiêu đề khi muốn cấm ngắt
\newlist{ibitem}{itemize}{1}
\setlist[ibitem]{label={\textcolor{ibGray}{\rule{5.85bp}{5.85bp}}},
  align=left,leftmargin=14.2bp,labelwidth=5.85bp,labelsep=8.35bp,
  topsep=0pt,partopsep=0pt,parsep=0pt,itemsep=3bp}
\newenvironment{ibbullets}{\par\vskip3bp\begin{ibitem}}
  {\end{ibitem}\par\vskip6bp}
\makeatletter
\newcommand\ibHead[2]{% #1 khoảng trước (10bp | 7bp), #2 cỡ chữ
  \ibVS{#1}\noindent{\fontsize{#2}{12bp}\selectfont <title>\par}%
  \nobreak\vskip3bp\@afterindentfalse\@afterheading}
\makeatother
```

Lưu ý khi viết `.cls`:
- Bản chạy thử dùng chữ giả và font mặc định của `pdflatex`, chỉ để kiểm vị trí baseline.
- `<title>` là chỗ cần thêm tham số tiêu đề, màu, font và GEO-05.
- Trong bản thử, `\ibHead` dùng `\ibVS` (có `\nobreak`). Bản chính thức cần cho phép ngắt trang **trước** tiêu đề.

## §3.11 Cột lề: nhãn và icon

**Quy tắc chung [NEW]:** vật thể lề nằm trong cột 0→231 px của khối trang và **neo vào dòng đầu của đoạn hoặc item liên quan** `[EXACT]` (3/3). Chúng không chiếm chiều cao dòng và không đẩy chữ.

### [NEW] CMP-19 · Nhãn lề "Nature of Science"
- **Cấu tạo:** GEO-06, COL-12. Hộp x = 132→359 (sát mép trái khối, hụt mép phải cột 4 px). Chữ TYP-MARGIN-LABEL, đệm trái ≈12 px (4.7 bp), đệm phải ≈8 px.
- **Toạ độ theo baseline dòng đầu (b = 1164):**

| Điểm | px | bp |
|---|---|---|
| Đỉnh hộp | b − 28 | 10.9 trên |
| Đáy hộp | b + 17 | 6.6 dưới |
| Đáy thanh móc | b + 62 (≈ baseline dòng 3) | 24.2 dưới |
| Baseline chữ nhãn | b + 1 (xem như **bằng b**) | 0 |

- **Đánh số:** không.
- **Hành vi:** đoạn dài 6 dòng nhưng thanh móc chỉ tới dòng 3. Độ dài cố định hay thủ công: `[HYPOTHESIS]` (WL-23). Nhãn dài hơn 1 dòng: chưa có mẫu.
- **LaTeX:** TikZ hoặc `picture` kích thước 0, đặt bằng `\llap` ở đầu đoạn. Trong item, độ dời ngang tính từ gốc chữ item phải cộng thêm 14.2 bp.

### [NEW] CMP-20 · Icon International mindedness
- **Cấu tạo:** quả địa cầu COL-06 với kinh, vĩ tuyến trắng nghiêng. 54×55 px (≈21×21.5 bp).
- **Toạ độ:** x = 312→366; đỉnh = b − 21 px (8.2 bp trên), đáy = b + 34 px.
- **Đánh số, nhãn chữ:** không.

### [NEW] CMP-21 · Icon Skills
- **Cấu tạo:** 3 bánh răng COL-13, lõi có vòng trắng. 76×64 px (29.6×25 bp).
- **Toạ độ:** x = 293→369; đỉnh = b − 18 px (7 bp trên), đáy = b + 46 px.
- **Đánh số, nhãn chữ:** không.

**Chung CMP-20/21 [NEW]:** hai icon **canh mép phải** tại x = 366–369 px (lấn qua mép cột lề 3–6 px, còn cách cột chữ 22–25 px), không canh tâm (tâm 339 và 331). Đỉnh icon ≈ đỉnh chữ hoa dòng đầu. Vị trí trên verso: WL-24.
**LaTeX:** vẽ lại thành PDF vector hoặc TikZ `\pic`, rồi gọi `\ibMargin{<vật thể>}`. **Không dùng `\marginpar`:** nó đặt theo lề ngoài (hoặc trong), còn cột này luôn ở bên trái.

## §4. Vi chi tiết

| Thẻ | ID | Chi tiết |
|---|---|---|
| [PROMOTED] | MIC-02 | Apostrophe cong: ESTIMATED → EXACT (`Authors’`, `students’`) |
| [PROMOTED] | MIC-07 | Số lining trong thân bài (`2014`): EXACT. Số 4 có chân đặc trưng. Tabular: vẫn HYPOTHESIS |
| [PROMOTED] | MIC-08 | Gạch nối xiên, nay thêm mẫu `pre-university`, `examination-style` |
| [REFINED] | MIC-01 | En dash dính trong thân bài: `1–8`, `9–12`, `13–16` |
| [NEW] | MIC-10 | *Italic* cho tên ấn phẩm (*Physics for the IB Diploma*, *IB Physics Guide*) và nhấn mạnh (*and*, *beyond*, *not*) |
| [NEW] | MIC-11 | **Đậm** cho thuật ngữ và tính năng được giới thiệu. Nhãn đầu item gồm cả dấu `:`. Nhắc lại *Nature of Science* như một khái niệm thì dùng italic |
| [NEW] | MIC-12 | Kiểu Anh: `Dr` không dấu chấm; không Oxford comma (`A, B, C and D`) |
| [NEW] | MIC-13 | Câu nằm trọn trong ngoặc đơn: dấu chấm ở **trong** ngoặc |
| [NEW] | MIC-14 | URL nối sau dấu `:` trong dòng, không dấu chấm cuối |

## §5. Quy tắc ẩn và ngoại lệ

- **[NEW]** Một đơn vị `parindent` (14.2 bp) dùng cho cả thụt đầu dòng và thụt treo bullet.
- **[NEW]** Thanh móc CMP-19 dùng cùng độ dày với rule header (2.35 bp).
- **[NEW]** H-FM không đậm, khác toàn bộ tiêu đề ToC (đậm).
- **[REFINED]** Chính tả `-ize` (`organized`, `Utilizations`) đi cùng chính tả Anh (`Programme`). Đây là kiểu Anh Oxford.
- **[CONFLICT] CF-04 · Nội dung biên tập lệch nhau** (không ảnh hưởng thiết kế). Nguyên nhân khả dĩ là Intro và ToC thuộc các lần sửa khác nhau `[HYPOTHESIS]`. Quy tắc: giữ chữ theo nguồn từng trang, không đưa vào `.cls`.

| Introduction viết | ToC viết |
|---|---|
| `www.hoddereducation.com/IBextras` | `www.hodderplus.com/ibphysics` |
| Chapter 1 "Physics and physical measurement" | "Measurements and uncertainties" |
| Chương bổ sung "…Preparing for the IB Diploma Physics examination", có nhắc "Chapter 18" | Appendix: "Answering examination questions", ToC chỉ tới Chapter 16 |

---

## C. SCL v2 (DELTA)

### C1. Registry: dòng thêm hoặc sửa

| ID | Tên | Thông số chốt (bp, CAL-A) | Trạng thái | Thao tác |
|---|---|---|---|---|
| PAGE-01 | Hai mặt | inner 51.5; outer 64.5 | EXACT (px) | PROMOTED |
| PAGE-02 | Lưới FM | lề 101.4 + chữ 394.5; trái chữ: recto 152.9, verso 165.9; khối 495.8 | EXACT (px) | REFINED |
| PAGE-04 | Dọc trang FM | baseline đầu 76.1; sau tiêu đề mở 26.5; đáy baseline ≤732.9 | EXACT (px) | NEW |
| VR-15 | Tiêu đề mở → thân | 26.5 | EXACT | NEW |
| VR-16..23 | Cộng dồn trên nền 12 | đoạn 0; list 3/3/6; H-FM 10/3; H-NAME 7/3 | ESTIMATED | NEW |
| COL-01, 02, 06 | Mở rộng vai trò | giữ HEX | ESTIMATED | REFINED |
| COL-11 | URL | #009EE7 (đo lại #029CEB) | ESTIMATED | PROMOTED |
| COL-12 / 13 / 14 | NoS / Skills / H-NAME | #4BAD32 / #F18308 / #5B5B5E | ESTIMATED | NEW |
| TYP-BODY | Thân | EBG 10.7/12, ragged-right | ESTIMATED | NEW |
| TYP-TOC-NOTE | Bí danh TYP-BODY | như trên | ESTIMATED | REFINED |
| TYP-BODY-IT / KEY | Italic / đậm | cùng cỡ; KEY ≈ SemiBold | EXACT / HYPOTHESIS | NEW |
| TYP-H-FM | H-FM | Sans R ≈14, đen | ESTIMATED | NEW |
| TYP-H-NAME | Tên | Sans R ≈12, COL-14 | ESTIMATED | NEW |
| TYP-MARGIN-LABEL | Nhãn lề | Sans B ≈10.4, trắng | ESTIMATED | NEW |
| TYP-TOC-TITLE | Tiêu đề mở FM | Sans B ≈24 | ESTIMATED | REFINED |
| TYP-URL | URL | giữ hoa/thường | EXACT | REFINED |
| GEO-03 | Khối mở | 90.1×95.2–95.6 | EXACT (px) | PROMOTED |
| GEO-04 / 05 | Ô bullet / ô H-FM | 5.85 / 8.6 vuông; đáy trên baseline | EXACT (px) | NEW |
| GEO-06 | Móc nhãn | hộp 88.5×17.6; thanh 2.35×17.6 | EXACT (px) | NEW |
| CMP-01 | Khối mở | compat: verso x=51.5, recto x=64.6 | EXACT (px) | CONFLICT |
| CMP-02 | Tiêu đề mở FM | baseline 88.7 | EXACT | REFINED |
| CMP-11 | Header | verso: chỉ folio | ESTIMATED | PROMOTED |
| CMP-12 | Rule | toạ độ lặp đúng | EXACT | REFINED |
| CMP-13 | Folio | neo ngoài, cách mép giấy 107–108 px (≈42) | EXACT (px) | PROMOTED |
| CMP-15 | Đoạn thân | indent 14.2; không thụt sau tiêu đề và list | EXACT | NEW |
| CMP-16 | Bullet vuông | treo 14.2; ngắt trang giữa item | EXACT | NEW |
| CMP-17 | H-FM | ô 8.6 + chữ tại +17.2 | EXACT | NEW |
| CMP-18 | H-NAME | thụt 0 | EXACT | NEW |
| CMP-19 | Nhãn NoS | đỉnh +10.9, đáy −6.6, móc −24.2 quanh b | EXACT (px); độ dài móc HYPOTHESIS | NEW |
| CMP-20 / 21 | Icon IM / Skills | 21×21.5 / 29.6×25; canh phải x ≈366–369 px | EXACT (px) | NEW |
| MIC-01, 02, 07, 08 | Xem §4 | | EXACT | REFINED / PROMOTED |
| MIC-10..14 | Italic, đậm, kiểu Anh, ngoặc, URL | xem §4 | EXACT | NEW |
| CF-01 | Folio Intro | đúng là vii | ESTIMATED | CONFLICT |
| CF-02 | Parity khối mở | tuỳ chọn compat-source | HYPOTHESIS (nguyên nhân) | CONFLICT |
| CF-03 | Cài lề LaTeX | odd/even margin 152.9 / 165.9; thay phác thảo §6 P1 | đã chạy thử | CONFLICT |
| CF-04 | Nội dung lệch | không đưa vào class | EXACT (lệch chữ) | CONFLICT |

### C1b. Global Rules thêm hoặc sửa

| ID | Quy tắc | Trạng thái | Thao tác |
|---|---|---|---|
| GR-01 | Anh Oxford (`-ize` cùng `Programme`); tiêu đề viết hoa kiểu câu | EXACT | REFINED |
| GR-10 | Thân bài 1 cột, ragged-right, 10.7/12, `\parskip=0`, không lưới baseline | ESTIMATED (FM) | NEW |
| GR-11 | Khoảng cách dọc **cộng dồn**. `\addvspace` (mặc định của tiêu đề và list LaTeX) lấy max nên không dùng | ESTIMATED | NEW |
| GR-12 | Cột lề luôn bên trái; không dùng `\marginpar` | EXACT (FM) | NEW |
| GR-13 | Trang mở FM ẩn header, footer, folio; không ép recto (`openany`) | EXACT / HYPOTHESIS (`openany`) | NEW |
| GR-14 | Lỗi bản gốc được tái tạo qua `compat-source` (hình học) hoặc dữ liệu (số trang, chữ) | Quy ước | NEW |

### C2. Watchlist cho Phần 3

| ID | Cần kiểm chứng |
|---|---|
| WL-01 | Khổ in thật |
| WL-02 | Tên font; ligature; số tabular; độ đậm của TYP-BODY-KEY |
| WL-03 | `\textheight`, lề dưới, footer ở thân chương |
| WL-05 | Bleed của khối màu |
| WL-07 | Tiêu đề 2 dòng |
| WL-08 | Header recto và verso của thân chương: có chữ chạy không, màu rule và folio |
| WL-10 | RULE-COLOR trong thân chương, tint; COL-12 có đổi theo chương không |
| WL-11 | Trang mở chương, openright, trang đệm |
| WL-12 | Tiêu đề mục và tiểu mục trong chương; có dùng lại ô vuông CMP-17 không |
| WL-14 | Hộp nội dung, bộ đếm, ngắt trang (Worked examples, câu hỏi tự đánh giá, Utilizations, Additional Perspectives) |
| WL-15 | Công thức |
| WL-16 | Hình, đồ thị, bảng, caption |
| WL-18 | Câu hỏi thi, đáp án |
| WL-19 | Backmatter |
| WL-20 | Appendix (xem CF-04) |
| WL-21 | TYP-BODY, VR-16..23, lưới PAGE-02 có giữ nguyên trong thân chương không |
| WL-22 | Danh sách đánh số, bullet cấp 2 |
| WL-23 | CMP-19: quy tắc độ dài thanh móc, nhãn nhiều dòng, các loại nhãn khác (ToK…) |
| WL-24 | Vị trí icon trên verso; icon ToK và icon khác |
| WL-25 | COL-14 có phải màu riêng không; các cấp tiêu đề sans không đậm |
| WL-26 | Parity khối hoặc nhãn ở trang mở chương (phân xử CF-02) |

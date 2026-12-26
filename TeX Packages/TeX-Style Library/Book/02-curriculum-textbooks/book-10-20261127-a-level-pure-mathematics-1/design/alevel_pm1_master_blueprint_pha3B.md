# A-Level Pure Mathematics 1 (Cambridge) — MASTER BLUEPRINT · PHA 3B / 3B
**Pha 3B:** §5 Component Specs `CMP-*` · §6 Dữ liệu cấu trúc sách · §7 Micro-Details (Lớp 4) · §8 Quy tắc ẩn & ngoại lệ (Lớp 5) · §9 Kiến trúc triển khai.
Quy ước, đơn vị, hệ toạ độ, nhãn tin cậy, nguồn P1–P4 và các ID `GEO/SPC/COL/TYP/STR/IMG/GR` đã định nghĩa ở **Pha 3A** (không lặp lại). Mọi số trong tài liệu này là **bp** trừ khi ghi mm; toạ độ "PDF" = gốc file, "trim" = PDF − 8,504.
`CMP-08` và `CMP-10` **chưa được cấp** (không có thành phần nào ở P1–P4); giữ trống để khỏi lệch ID.

---

## §5. Component Specs

### 5.1 Nhóm trang mở chương & page furniture

**CMP-01 — Trang mở chương (tổ hợp)** · [EXACT] (P1; P2 `[REFINED]`)

| STT | Mục | Nội dung hợp nhất |
|---|---|---|
| 1 | Cấu tạo | IMG-01 phủ kín → dải tối CMP-03 (có chữ) → panel mờ CMP-05 (có danh sách CMP-06) → tab CMP-04 ở mép ngoài, y 133,5–142,5 mm. **Không header, không footer, không số trang đáy, không đường kẻ, không logo** |
| 2 | Đánh số | nhãn "Chapter N" (N chữ số Ả Rập, không dấu chấm, không số 0 đứng đầu); bộ đếm chương tăng liên tục [EXACT cho "Chapter 1"] |
| 3 | Hành vi | `\thispagestyle{empty}` kèm tab tự vẽ. **Chương KHÔNG bắt buộc mở ở trang lẻ** (chương 3, 5, 7, 9 mở ở trang chẵn — GR-21). Dải tối cao cố định 101,4 bp khi tiêu đề 1 dòng; tiêu đề 2 dòng [HYPOTHESIS → WL-04] |
| 4 | Trang chẵn | layout gương chưa quan sát [HYPOTHESIS → WL-33]; mặc định gương hoá theo GR-11 |
| 5 | Triển khai | lớp phủ TikZ `remember picture, overlay` neo ở `current page`; hoặc `eso-pic`/`atbegshi` (`\AddToShipoutPictureBG*`) để đặt ảnh nền cạnh tuyệt đối. Khai báo gốc theo trim, cộng bleed 3 mm khi xuất bản in |

**CMP-02 — Ảnh nền** · IMG-01. `\includegraphics` với `width=225mm,height=282mm` (kể cả bleed) hoặc crop về trim khi tắt bleed. Ảnh khác nhau mỗi chương [HYPOTHESIS → WL-05]. Chỉ có ở opener; các trang khác không dùng ảnh.

**CMP-03 — Dải tiêu đề tối** · [EXACT]

| STT | Mục | Nội dung |
|---|---|---|
| 1 | Cấu tạo | hình chữ nhật COL-02, tràn ngang, cao **101,4 bp (35,77 mm)**, trim y 378,4 → 479,8; hai dòng chữ căn trái ở trục **20,0 mm**: dòng 1 "Chapter N" (TYP-CHNUM, COL-01), dòng 2 tiêu đề (TYP-CHTITLE, COL-03); baseline cách đỉnh dải **49,5** và **84,0** (84,0 = 49,5 + 34,5), cách đáy dải 17,4 |
| 2 | Hành vi | tiêu đề 1 dòng, không xuống dòng, không gạch nối. Chưa biết neo trên/dưới khi tiêu đề dài [HYPOTHESIS → WL-04] |
| 3 | Triển khai | `\chapter` tự định nghĩa; hộp `\parbox`/`minipage` đặt bằng `\raisebox`, hoặc `tcolorbox` không viền cho 2 dòng; `\baselineskip=34.5bp` cho cặp 2 dòng |

**CMP-04 — Tab số trang** · [EXACT]

| STT | Mục | Nội dung hợp nhất |
|---|---|---|
| 1 | Hình học | STR-02: hình vuông COL-01 **9,0 × 9,0 mm** trong trim (12,0 × 9,0 mm kể bleed; 34,0 × 25,5 bp); **y 133,5 → 142,5 mm trim ở mọi trang**; trang lẻ sát mép phải (x 603,8 → 637,8 PDF), trang chẵn sát mép trái (0 → 34,0 PDF; phần trong trim 25,5) |
| 2 | Nội dung | **số trang** (không phải số chương; chứng minh ở P2: trang 2…7 trong khi chương = 1). Arabic ở mainmatter, **La Mã thường** ở frontmatter ("iii", "iv", "v") |
| 3 | Chữ số | TYP-TAB (SSP Semibold 8,5 trắng); baseline **+16,0–16,1 bp** dưới đỉnh tab (402,9–403,0 PDF). Đo ban đầu ở opener (số "1"): mép trái glyph cách mép trái tab 8,6; mép phải cách mép trim 12,6; tâm lệch −2,0 so với tâm phần nhìn thấy (tâm dọc +0,5 xuống) |
| 4 | **Quy tắc căn chữ số** | `HYPOTHESIS → EXACT` (P3 → P4): nhóm chữ số **căn giữa tại tâm cố định 14,75 bp (≈ 5,2 mm) tính từ mép ngoài trim**, cả trang chẵn lẫn lẻ, 1 chữ số, 2 chữ số ("30", "31", "32") và La Mã ("iii" 614,55 → 14,74; "v" 614,5 → 14,79; "iv" 23,25 → 14,75). Tâm này lệch **2,0–2,1 bp về phía trong** so với tâm phần nhìn thấy của tab (12,75). Phần tab bên trong trim: 25,5 bp |
| 5 | Triển khai | `\AddToShipoutPictureBG*` với `\ifodd\value{page}`; nút `\makebox[25.5bp]` hoặc đặt trực tiếp tâm = trim edge ∓ 14,75 bp; số trang bằng `\thepage` theo `\pagenumbering` hiện hành |

**CMP-05 — Panel mục tiêu mờ** · hình chữ nhật trắng α 0,84 (COL-05) từ y 479,8 tới 652,0 bp (trim), tràn ngang, chứa CMP-06. [EXACT] vị trí; α [ESTIMATED]. Tái tạo bằng lớp phủ trong suốt (GR-10).

**CMP-06 — Danh sách "In this chapter you will learn how to:"** · [EXACT]

| STT | Mục | Nội dung |
|---|---|---|
| 1 | Cấu tạo | heading TYP-LOHEAD (câu cố định, kết thúc dấu hai chấm) + 6 mục bullet ô vuông STR-03; chữ TYP-BODY (10/13,5), ragged-right, hanging indent 14,0 |
| 2 | Quy ước nội dung | mỗi mục bắt đầu bằng động từ chữ thường; mục 1–5 **không dấu câu cuối**; **mục cuối kết thúc bằng dấu chấm** ("equations."); không gạch nối cuối dòng ở cả 9 dòng; en-GB ("recognise") |
| 3 | Hành vi | mục ngắt dòng tối đa 3 dòng (mục cuối 3 dòng); khoảng đệm giữa mục 1,4 (SPC-02); công thức chèn dòng nằm ngang trong câu |
| 4 | Triển khai | `enumitem`: `leftmargin=14bp, labelwidth=14bp, labelsep=0, itemsep=1.4bp, parsep=0, topsep=0`; nhãn `\textcolor{COL-01}{\rule{5.5bp}{5.5bp}}` với `\hspace{1.3bp}` bên trái; `\raggedright\hyphenpenalty=10000` |
| 5 | Chưa chốt | heading cố định mọi chương? khối "Before you start" ngay sau panel? [OPEN → WL-17′]; khối Prerequisite Knowledge đặt ngay trang sau panel (CMP-11) |

**CMP-07 — Header / Footer (trang thường)** · [EXACT] (P2 `[PROMOTED]`; P4 `[REFINED]`)

| STT | Mục | Nội dung hợp nhất |
|---|---|---|
| 1 | Chung | dải cao **39,0 bp (13,76 mm)** từ đỉnh trim (đáy 47,5 PDF, tràn lên bleed), không đường kẻ. **Không footer, không số trang ở chân.** Chữ TYP-HDR trắng, baseline **27,8 bp trim (36,3 PDF)**. Ẩn hoàn toàn trên trang opener |
| 2 | Trang chẵn | dải COL-02 từ mép trái (kể bleed) tới **154,0 mm (436,5 bp trim; 445,0 PDF) ở mainmatter** hoặc **153,3 mm (434,6 trim; 443,1 PDF) ở frontmatter (Contents)**; phần còn lại tới mép phải bleed là COL-01. Chữ **căn trái tại lề ngoài 16,0 mm** (x 53,9 PDF): tên sách "Cambridge International AS & A Level Mathematics: Pure Mathematics 1" |
| 3 | Trang lẻ | toàn dải COL-01; chữ **căn phải tại lề ngoài** (kết thúc 575,4 trim = 583,9 PDF). Nội dung: `Chapter N: Tên` ở chương (không đổi theo mục 1.1/1.2), **"Contents"** ở Mục lục (x 538,2 → 583,9) |
| 4 | CONFLICT 153,3 vs 154,0 | chênh 1,9 bp (0,67 mm) giữa mục lục và chương; cả hai đo từ `get_drawings`; nguyên nhân khả dĩ master page tiền truyện khác chính văn [HYPOTHESIS → WL-35]. Quy tắc: tham số `\hdrdarkend` theo phần (frontmatter 153,3 / mainmatter 154,0); có thể gộp 153,7 mm nếu muốn đơn giản |
| 5 | Hiện vật PDF | rect thừa ngoài trang (x −260,8 → 17,0) ở trang lẻ của Contents: **không dựng lại**. Trang chẵn có rect COL-02 từ x −31,0 (Contents) hoặc 0 (chương) |
| 6 | Triển khai | `eso-pic`/`atbegshi` vẽ dải bằng `\ifodd\value{page}`; không dùng `fancyhdr` (một cơ chế duy nhất cho furniture, xem §9); chữ header bằng `\sffamily` Semibold 12 |

**CMP-09 — Tiêu đề mục** · [EXACT] (P2 NEW)

| STT | Mục | Nội dung |
|---|---|---|
| 1 | Kiểu | cấp 1 `N.M␣␣Tiêu đề` (2 dấu cách; số mục reset: chương.mục), TYP-SEC (SSP Semibold 13, COL-01), không in đậm riêng. Dùng cả khi mục bắt đầu giữa trang (ví dụ 1.2 sau Exercise 1A). Biến thể **không đánh số** ("Why do we study quadratics?") cùng kiểu chữ |
| 2 | Vị trí | đỉnh dòng ở đỉnh vùng chữ (baseline đầu trang 89,1 PDF = 9,7 bp dưới đỉnh vùng chữ; công thức GEO-07: 78,7 + 0,77 × 13 = 88,7) |
| 3 | Hành vi | không thụt, ragged-right, không hyphen; khoảng cách theo SPC-06 (16,4 sau; 24,0–26,0 trước) |
| 4 | Triển khai | `titlesec` với `\titleformat{\section}`, `\titlespacing`; bản không số bằng `\section*` hoặc `\subsection*` cùng định dạng. Cấp 1.1.1 chưa xuất hiện [OPEN → WL-08′] |

### 5.2 Nhóm hộp nội dung

**CMP-11 — Prerequisite Knowledge** · [EXACT] (P2 NEW)

| STT | Mục | Nội dung |
|---|---|---|
| 1 | Cấu tạo | hộp **rộng cả vùng chữ (518,7)**: thanh nhãn COL-15 cao **22,0** (chữ TYP-LABEL trắng thụt 14,0, baseline +14,3 từ đỉnh thanh), thân nền COL-16 cao tới 455,5 PDF, **bảng trắng 3 cột** bên trong cách mép trái 14,2 / phải 13,8 / trên 12,7 / dưới 15,5. Tiêu đề cột "Where it comes from \| What you should be able to do \| Check your skills" (TYP-ANS). Cột 3: danh sách câu hỏi (số TYP-ITEM + ý a–c) |
| 2 | Lưới | STR-07: 0,5 COL-15; 3 cột × 163,6; lề trái chữ 5,7; baseline hàng đầu +12,9 |
| 3 | Hàng | cao 18,5 (tiêu đề), 73,2 / 54,0 / 92,4 / 87,8 theo nội dung (tự co giãn) |
| 4 | Hành vi | hàng tự co theo nội dung; chưa kiểm ngắt trang trong hộp [OPEN → WL-22] |
| 5 | Triển khai | `tcolorbox` (enhanced) bọc `tabularx`/`tabularray` với `\arrayrulewidth=0.5bp`, `\arrayrulecolor{COL-15}` |

**CMP-12 — Explore n.m** · [EXACT] (P2 NEW)

| STT | Mục | Nội dung |
|---|---|---|
| 1 | Cấu tạo | khung COL-10 1,0 (STR-05); nhãn góc trên-trái COL-10 cao **22,7 (Explore 1.1)** hoặc **23,3 (Explore 1.2)**, rộng **76,5 / 79,4** (chữ "EXPLORE n.m" thụt trái 8,5); pill phương trình ở đầu hộp (STR-06); thân TYP-BODYC thụt 12,3 |
| 2 | Biến thể (a) | Explore 1.1: lời giải "viết tay" của Rosa: 3 dòng TYP-HAND COL-10; phần mô tả trái bắt đầu x = 98,5 PDF (thụt 33,3 so với mép ngoài trái hộp); phần phương trình phải căn theo "=" quanh x ≈ 270–320 PDF [ESTIMATED] |
| 3 | Biến thể (b) | Explore 1.2: 3 pill A/B/C viền COL-10 / COL-08 / COL-18; câu hỏi đánh số 1–4 có ý a–c theo 3 cột |
| 4 | Hành vi | đếm riêng `chương.thứ-tự`; hộp hẹp mặc định. Chênh lệch kích thước nhãn giữa 1.1 và 1.2 cùng chữ: nghi dàn trang thủ công [OPEN → WL-20] |

**CMP-13 — Worked Example n.m** · [EXACT] (P2 NEW)

| STT | Mục | Nội dung |
|---|---|---|
| 1 | Cấu tạo | khung COL-07 1,0; nhãn COL-07 **116,5 × 21,8** (chữ thụt 8,5, baseline +13,6). Nội dung: đề bài (TYP-BODYC, thụt 12,3), chữ "Answer" (TYP-ANS), rồi các **hàng lời giải**: bên trái toán (TYP-SOL, COL-08), nhãn ý a/b (TYP-ITEM COL-08) thụt 26,5, **căn theo dấu "="**; bên phải **ô lời bình** COL-09 (rộng **210,5**, cao tối thiểu **19,8**, chữ thụt 3,0, baseline +14,1 từ đỉnh ô), nối bằng chấm dẫn STR-10. Ô lời bình cách mép ngoài phải hộp **11,3** (hộp hẹp: cột 237,4–447,9 PDF; hộp rộng: cột bắt đầu 296,9 sau mép ngoài trái hộp) |
| 2 | Nhịp hàng | đỉnh ô lời bình cách nhau 25,0–27,8 ở hàng 1 dòng; hàng có phân số cao hơn (ô cao 28,8, chữ căn giữa ô); hàng không lời bình vẫn chiếm chiều cao (nhảy tới 51,5 giữa hai ô liền kề) |
| 3 | Biến thể | (a) **WE 1.5 (đại số)**: không ô lời bình, lời dẫn COL-08 giữa các hàng và nhãn phương trình đỏ "(1) (2) (3)" COL-17 nối bằng nét đứt STR-09; (b) hộp có **hình minh hoạ** ở góc phải trên (hình chữ nhật 83,8 × 32,2, nhãn TYP-FIG); (c) lời giải có chữ lẫn lộn "Area = x(6x − 7) = …" |
| 4 | Rộng/hẹp (GEO-10) | hẹp khi nội dung nằm trong cột 394,0 (WE 1.1); rộng khi vượt cột (1.2, 1.3, 1.4, 1.5). Có chủ đích do tác giả/dàn trang, không tự động theo ghi chú lề [HYPOTHESIS → WL-22] |
| 5 | Triển khai | `tcolorbox` `enhanced, attach boxed title to top left, boxed title style={...}`; mỗi hàng lời giải bằng `tabularray`/`tabular` 3 cột (toán `r@{}c@{}l`, leader, ô lời bình `\colorbox`) hoặc `\halign` + `\leaders`; chấm dẫn bằng `\xleaders` chứa hộp tròn 2,9; mờ dần bằng 6 chấm tô `COL-09!20` … `COL-09` |

**CMP-14 — Key Point n.m** · [EXACT] (P2 NEW)
header COL-13 cao **20,8** bề rộng cột chính (394,0), chữ TYP-LABEL trắng thụt **14,2** từ mép trái header; icon kính lúp Ø 20,2 (STR-11); thân nền COL-14, viền COL-13 1,0, cao tối thiểu **29,3**, công thức TYP-KP (9 bp) thụt **19,8** từ mép trái; baseline công thức cách đáy thân 9,4. Hộp hẹp; đếm `chương.thứ-tự`.

**CMP-15 — TIP / CMP-16 — WEB LINK** · [EXACT] (P2 NEW)

| STT | Mục | Nội dung |
|---|---|---|
| 1 | Cấu tạo | hộp trong **cột ghi chú (103,0)**; header cao 19,0 (TIP COL-11; WEB LINK COL-12) bề rộng 103,0; chữ TYP-LABEL thụt 14,2; icon STR-11 (bóng đèn / quả cầu) tâm ở mép trái header; thân viền 1,0 cùng màu, **không nền**, thân TYP-NOTE thụt **6,2–6,7**; cao theo số dòng (SPC-08) |
| 2 | Hành vi | nằm tự do trong cột lề, không số; đặt cạnh đoạn liên quan; có thể xếp chồng (khe 14,9). Vị trí dọc không trùng đỉnh với dòng neo (neo lỏng) [HYPOTHESIS → WL-21]. Trang không có ghi chú: cột lề để trống (hộp rộng vẫn dùng) |
| 3 | Triển khai | `marginnote` hoặc `sidenotes` với hộp `tcolorbox`; chẵn/lẻ tự đổi bên khi `twoside` |

**CMP-17 — Exercise nX** · [EXACT] (P2 NEW; P3 `[REFINED]`, SPC-07 sửa)

| STT | Mục | Nội dung |
|---|---|---|
| 1 | Cấu tạo | nhãn "EXERCISE 1A" nét dày COL-11 (20,5 × 69,2, chữ thụt 5,6, baseline +13,9), rule mảnh 0,5 COL-11 chạy hết cột chính (394,0), khối đề, rule mảnh 0,5 đóng khối. Câu: số TYP-ITEM; ý a–f TYP-ITEM; nội dung TYP-EX (**leading 13,0**) |
| 2 | Thụt | hồ sơ `ex` GEO-11: +28,0 / +43,0 / +58,5 (khác hồ sơ `review` GEO-13 — GR-16) |
| 3 | Nhịp | SPC-07 (đã sửa): 13,0 / 18,67 / 24,34 / 30,0 / 27,17 |
| 4 | Cột ý | **theo độ rộng tự nhiên** (không phải lưới đều): Q1 (3 cột) x = 96,9 / 230,2 / 363,5; Q2 (2 cột) 96,9 / 296,7; Q3, Q4 (3 cột) 96,9 / 223,1 / 353,4 (Q4 hàng 2: 222,2 / 353,5) PDF |
| 5 | Huy hiệu "PS" | Ø 14,1 COL-17, chữ "PS" TYP-LABEL trắng, ở lề trái cột chữ, **đứng trước số câu**, tâm cao hơn baseline 4,0 (khe marker STR-11) |
| 6 | Hình kèm câu | Q5, Q6: đặt phải trong cột chính (x ≥ 345 PDF), ghi chú TIP/WEB LINK ở cột lề cạnh |
| 7 | Hành vi | khối Exercise nằm giữa trang, tiếp ngay là mục 1.2 (không ngắt trang cưỡng bức). Exercise 1B+, đáp án chưa thấy [OPEN → WL-25′] |
| 8 | Triển khai | `enumitem` hai cấp (`\begin{enumerate}[label=\textbf{\arabic*}]` với `\SFSemi`) + `multicols`/`tabularx` cho cột ý; huy hiệu bằng `\tikz\node[circle,fill=...]` trong `\makebox[0pt][r]` |

**CMP-18 — Hình vẽ** · tam giác vuông 100,2 × 55,1, hình thang 67,1 × 51,8, hình chữ nhật 83,8 × 32,2: nét COL-01 1,0 (STR-12), không tô, nhãn TYP-FIG; ký hiệu vuông góc 5,5 × 5,5 (nét 0,5 COL-04); không caption; đặt trong cột chính cạnh đề bài. TikZ `\draw[line width=1bp, COL-01]`. Caption/đồ thị có trục [OPEN → WL-26]. [EXACT]

**CMP-19 — Công thức hiển thị** · [ESTIMATED] pitch (P2)
không đánh số; thụt GEO-12 (≈ 13,0); **các dòng suy diễn căn theo dấu "="** (ví dụ khối `x² + 10x = (x+5)² − 5²` / `x² + 10x = (x+5)² − 25`); pitch giữa dòng ≈ 17; văn xuôi → dòng toán đầu ≈ 20,6; dòng toán cuối → văn xuôi kế ≈ 19,8. `\abovedisplayskip`/`\belowdisplayskip` chính xác chưa chốt [OPEN → WL-09′]; hiệu chỉnh bằng so khớp pitch này.

**CMP-19b — Mũi tên minh hoạ** · cặp mũi tên chéo "ւց" từ số (ví dụ "10 ÷ 2 = 5") xuống hai hạng tử; glyph MT-Extra 10 COL-08, rộng ≈ 20,2. Triển khai bằng TikZ hai mũi tên ngắn. Hình học [EXACT]; mũi tên TikZ [ESTIMATED].

**CMP-20 — Thuật ngữ** · chữ in đậm COL-13 (TYP-TERM) khi giới thiệu thuật ngữ; in nghiêng cho từ khoá phụ ("trajectory", "Quadratics" trong WEB LINK). [EXACT]

### 5.3 Nhóm cuối chương & mục lục

**CMP-21 — Checklist of learning and understanding** · [EXACT] (P3 NEW)

| STT | Mục | Nội dung |
|---|---|---|
| 1 | Cấu tạo (dưới → trên) | (1) nền GEO-16 COL-19 từ y = 47,5 PDF tới đáy bleed; (2) tiêu đề TYP-CKT trắng tại x = 53,9 (trang chẵn), baseline 92,0; (3) panel GEO-15 nền COL-20; (4) nội dung: các nhóm "tiêu đề đậm TYP-ANS + bullet STR-13 + TYP-CK"; (5) bảng STR-14 ở cuối; (6) header + tab CMP-07/CMP-04 vẽ đè |
| 2 | Nội dung nhóm | 5 nhóm: giải phương trình bậc hai; hệ một tuyến tính một bậc hai; cực trị và trục đối xứng; phương trình/đường cong tương ứng và biệt thức; giao điểm đường thẳng và parabol. Câu mở đầu nhóm 3 là một dòng văn xuôi **không bullet** ở lề trái 66,6 |
| 3 | Hành vi | mọi hàng pitch cố định 17,7 (SPC-10); phân số trong dòng (công thức nghiệm, −b/2a) vẽ tràn dòng, thanh phân số 0,5 COL-04, dấu căn vector 38,5 × 10,3; công thức nghiệm nằm **trong dòng bullet**, không tách thành công thức hiển thị; panel cao theo nội dung + 36,0 đệm đáy (SPC-11) |
| 4 | Bảng | STR-14, không caption, không đánh số |
| 5 | Triển khai | `\AddToShipoutPictureBG*` bật bằng cờ trang (`\checklisttrue`); panel `tcolorbox` (`enhanced, sharp corners, boxrule=0pt, colback=COL-20`); bullet `\textcolor{COL-01}{\fontsize{7.2bp}{7.2bp}\selectfont\ding{108}}` hoặc TikZ circle Ø 5,12 nâng 2,44; `enumitem` `leftmargin=14.2bp, labelsep=0pt, itemsep=0pt, parsep=0pt` kèm khung dòng cố định 17,7 (`\setlength{\baselineskip}{17.7bp}` và `\smash` cho phân số); bảng `tabularray`/`tabular` với `\arrayrulewidth=0.75bp` |
| 6 | Chưa chốt | chiều cao panel cố định hay theo nội dung (WL-29); Checklist > 1 trang (WL-30); phiên bản trang lẻ (GEO-15 [HYPOTHESIS]); nằm ngay trước Review (tr. 30 → 31 ở chương 1) |

**CMP-22 — End-of-chapter Review Exercise n** · [EXACT] (P3 NEW)

| STT | Mục | Nội dung |
|---|---|---|
| 1 | Cấu tạo | nhãn COL-15 **187,1 × 21,2** (66,0 × 7,5 mm; chữ TYP-LABEL trắng thụt 8,5, đối xứng hai bên) ở đỉnh vùng chữ, mép trái = lề trong; **rule STR-15 chạy hết bề ngang trang kể cả bleed** ngay dưới nhãn. Không khung quanh nội dung, không rule đóng cuối (trong mẫu) |
| 2 | Câu hỏi | số câu TYP-ITEM (+28,1), chữ câu TYP-EX (+45,3), ý a/b/c hoặc la mã i/ii/iii (+45,3; nội dung dòng đầu +60,3, dòng nối tiếp +61,5); điểm TYP-MARK căn phải (GEO-14); nguồn TYP-CITE căn phải khi lấy từ đề thi; khoảng cách SPC-07 và SPC-12/12b |
| 3 | Câu nhiều cấp | câu 12 có dạng "12 i …" (số câu và nhãn ý i cùng dòng), tiếp theo hai đoạn dẫn không nhãn bắt đầu ở +46,6 (x = 100,5 − 53,9), rồi ii, iii. Câu 10 và 11 dùng i/ii làm ý cấp 1. Câu 7 có a/b/c, mỗi ý 1–2 dòng |
| 4 | Nhiều trang | **rule đầu trang được vẽ lại ở y = 100,1 trên trang tiếp theo, không nhãn**; ngắt giữa các câu (không ngắt giữa một câu hỏi trong mẫu); số câu liên tục (1–12 xuyên hai trang); phần trống cuối trang giữ nguyên (không kéo dãn) |
| 5 | Marker | câu 10, 11, 12 (lấy từ đề thi) có CMP-23 ở lề; câu 1–9 không có |
| 6 | Triển khai | `enumitem` 3 cấp tuỳ biến; điểm bằng `\hfill{\bfseries[4]}` kèm `\mbox` cuối dòng; nhãn bằng TikZ nền `current page`; rule lặp bằng cờ `\ifreviewrule` đọc trong hook đầu trang (`\AddToShipoutPictureBG`) cho đến khi bài kết thúc |

**CMP-23 — Past-paper marker** · [EXACT] (P3 NEW)
hình tròn Ø 14,1 COL-08 chứa icon trắng (tờ giấy + bút chì) ở khe marker STR-11: trang lẻ x = 64,9–79,1; trang chẵn x = 53,9–68,0; tâm cao hơn baseline dòng đầu của câu 4,2–4,5. Dùng cho câu trích từ đề thi. Triển khai TikZ vector (document + pencil) hoặc một ảnh vector. [OPEN → WL-31: câu có cả PS và past-paper].

**CMP-24 — Trang mục lục (Contents)** · [EXACT] (P4 NEW)

| STT | Mục | Nội dung |
|---|---|---|
| 1 | Cấu tạo | header CMP-07 ("Contents" ở trang lẻ); tab CMP-04 số La Mã; tiêu đề TYP-TOCT chỉ ở trang đầu (x = lề trong, baseline 101,87); khối GEO-17 (354,3 bp) |
| 2 | Loại mục (5) | (1) **Tiền/hậu truyện** (Series introduction, How to use this book, Acknowledgements, Practice exam-style paper, Answers, Glossary, Index): TYP-TOC1, không số, thụt 0. (2) **Chương** ("1  Quadratics"): TYP-TOC1, số + 2 dấu cách (+14,0). (3) **Mục** ("1.1 …"): TYP-TOC2, hang +22,0. (4) **End-of-chapter review exercise n**: TYP-TOC2, không số, thụt 0, ngay sau mục cuối của chương, pitch 17,667. (5) **Cross-topic review exercise n**: TYP-TOC1X (COL-21) sau chương 3, 6, 9 |
| 3 | Nhịp | SPC-13…SPC-17; số trang cùng baseline với tiêu đề, không nâng hạ |
| 4 | Hành vi | số trang căn phải mép khối; **không chấm dẫn**; khối chương không tách trang (SPC-16); tiêu đề không lặp ở trang sau; header lẻ ghi "Contents" |
| 5 | Triển khai (`titletoc`) | `\titlecontents{chapter}[0pt]{\addvspace{12.51bp}\color{COL-01}\bfseries\fontsize{14bp}{17.667bp}\selectfont}{\contentslabel{14bp}}{\hspace*{-14bp}}{\hfill\contentspage}` · `\titlecontents{section}[22bp]{\fontsize{11bp}{17.667bp}\selectfont}{\contentslabel{22bp}}{}{\hfill\contentspage}` (không `\titlerule*`) · mục không số bằng `\addcontentsline{toc}{chapter}{…}` với kiểu không nhãn; Cross-topic cấp riêng `crosstopic` màu COL-21 · bề rộng: `minipage{125mm}` với `\contentsmargin{0pt}` · La Mã: `\frontmatter`→`\pagenumbering{roman}`; `\mainmatter`→`\pagenumbering{arabic}` |
| 6 | Chưa chốt | số chương/mục 2 chữ số, tiêu đề gập dòng (WL-34); các trang tiền truyện khác (WL-14′) |

---

## §6. Dữ liệu cấu trúc sách (từ Contents, P4) — `GR-21`

| STT | Khối | Trang bắt đầu | Chẵn/lẻ | Số trang tới khối kế | Ghi chú |
|---|---|---|---|---|---|
| 1 | Series introduction | vi | chẵn | 2 | La Mã |
| 2 | How to use this book | viii | chẵn | 2 | |
| 3 | Acknowledgements | x | chẵn | 1 (→ tr. 1) | |
| 4 | 1 Quadratics | 1 | lẻ | 32 | review ở 31–32; Checklist ở 30 (P3) |
| 5 | 2 Functions | 33 | lẻ | 37 | review 67–69 |
| 6 | 3 Coordinate geometry | 70 | **chẵn** | 25 | review 92–94 |
| 7 | Cross-topic review 1 | 95 | lẻ | 4 | |
| 8 | 4 Circular measure | 99 | lẻ | 17 | review 112–115 |
| 9 | 5 Trigonometry | 116 | chẵn | 39 | review 153–154 |
| 10 | 6 Series | 155 | lẻ | 31 | review 183–185 |
| 11 | Cross-topic review 2 | 186 | chẵn | 4 | |
| 12 | 7 Differentiation | 190 | chẵn | 21 | review 209–210 |
| 13 | 8 Further differentiation | 211 | lẻ | 27 | review 235–237 |
| 14 | 9 Integration | 238 | chẵn | 42 | review 276–279 |
| 15 | Cross-topic review 3 | 280 | chẵn | 4 | |
| 16 | Practice exam-style paper | 284 | chẵn | 2 | |
| 17 | Answers | 286 | chẵn | 31 | |
| 18 | Glossary | 317 | lẻ | 2 | |
| 19 | Index | 319 | lẻ | chưa biết | |

Nhãn: số trang bắt đầu [EXACT]; độ dài và vị trí "review" suy từ hiệu số trang [ESTIMATED]. Trong mẫu: **9 chương, 57 mục x.y** (9 + 8 + 5 + 3 + 8 + 6 + 4 + 5 + 9) và **9 mục End-of-chapter review** (mỗi chương một mục). Mục các chương: 1 (1.1–1.9), 2 (2.1–2.8), 3 (3.1–3.5), 4 (4.1–4.3), 5 (5.1–5.8), 6 (6.1–6.6), 7 (7.1–7.4), 8 (8.1–8.5), 9 (9.1–9.9).

---

## §7. Micro-Details (Lớp 4)

### 7.1 Toán, ký hiệu, chính tả

| STT | Mục | Quy tắc hợp nhất | Nhãn | Nguồn |
|---|---|---|---|---|
| 1 | Toán inline | biến in nghiêng bằng Times Italic; "+" từ Symbol; khoảng quanh "+ −" đo **2,3–3,2** (P2 chốt 2,7–3,2), quanh "=" **3,6–4,4**; lớn hơn mặc định TeX ở 10 bp (medmuskip 2,2; thickmuskip 2,8) khoảng 20–30% → tăng `\medmuskip`, `\thickmuskip` | đo [EXACT]; ánh xạ TeX [ESTIMATED] | P1; P2 |
| 2 | Số mũ | 0,7 × cỡ; cỡ 10: 7 bp nâng 3,7; mũ sát biến (kerning 0,4); mũ của mũ 5; mũ con trong mũ 4 | [EXACT] | P1; P2 |
| 3 | Chữ ↔ toán inline | khoảng ≈ 1 khoảng trắng chữ (2,5) tới 4,2; chưa đủ dữ liệu quy tắc | [ESTIMATED] | P1 |
| 4 | Ligature | **fi, fl có; ff không** (glyph ghép: ký tự thứ hai advance ≈ 0–0,3: "Definition" f 101,31 / i 107,38 / n 107,66; "Reflections" l 106,41 / e 106,46). ffi/ffl chưa thấy → WL-18′. Với font thay thế phải **tắt ff/ffi/ffl** hoặc chấp nhận khác biệt nhỏ | quan sát [EXACT]; cách tắt [HYPOTHESIS] | P1 `[HYPOTHESIS]` → P4 `[RESOLVED]` |
| 5 | Đơn vị | số–đơn vị cách khoảng mảnh ≈ 1,5 bp ("90 cm²", "29 cm") | [ESTIMATED] | P2 |
| 6 | Chữ viết tắt IGCSE | "IGCSE® / O Level": ® TNR 7 nâng 3,7 | [EXACT] | P2 |
| 7 | URL trong ghi chú | "(www.underground mathematics.org)" xuống dòng không gạch nối giữa "underground" và "mathematics.org"; URL chữ thường dạng thuần | [EXACT] | P2 |
| 8 | Chính tả | en-GB toàn bộ ("factorisation", "Factorise", "learnt") | [EXACT] | P2 |
| 9 | Dấu nháy | dấu nháy cong "’" (Galileo’s, Rosa’s) | [EXACT] | P2 |
| 10 | Gạch nối cuối dòng | 0/39 dòng văn xuôi → không ngắt từ (`\hyphenpenalty=10000`, `\exhyphenpenalty ≥ 5000`) | `HYPOTHESIS → EXACT` | P2 |
| 11 | Tham chiếu chéo | "Worked example 1.5" chữ thường, không màu, không liên kết trực quan; nhãn phương trình "(1) (2) (3)" màu COL-17 (`RESOLVED` WL-16) | [EXACT] | P2 |
| 12 | Dấu trừ công thức | "−" Symbol (U+2212); trong nhãn hình dùng gạch en "–" có dấu cách | [EXACT] | P2 |
| 13 | Công thức nghiệm | "−b ± √(b² − 4ac)" dùng Symbol; thanh phân số 0,5 rộng 60,3 | [EXACT] | P3 |
| 14 | Tập hợp, toạ độ | "(−2, 13)", "(3, 7)", "(h, k)": dấu phẩy + cách thường, không khoảng mảnh | [EXACT] | P3 |
| 15 | Tên nguồn đề | "9709 Paper 11 Q9 November 2011" in nghiêng, không dấu chấm cuối | [EXACT] | P3 |
| 16 | Khoảng trắng text layer | "Chapter  1", "1  Quadratics", "N.M␣␣Tiêu đề": **2 dấu cách** (3,5 bp mỗi dấu ở 14 bp); "1.1 Title": 1 dấu cách + thụt tab đến +22,0 | [EXACT] | P1; P2; P4 |
| 17 | Toán trong tiêu đề Contents | "°" Symbol 11 ngay sau số, không nâng; "(a + b)ⁿ" với a, b, n nghiêng, mũ 7,69 nâng 4,18, "+" Symbol (a→+ 3,4; +→b 3,1); ngoặc TNR 11 (quy tắc TYP-TOC-MATH) | [EXACT]/[ESTIMATED] | P4 |
| 18 | Số trang cùng baseline | số trang Contents cùng `origin.y` với tiêu đề mục (đến 0,01 bp) | [EXACT] | P4 |
| 19 | Dấu ngoặc/trích dẫn, ký hiệu kết thúc chứng minh, ngắt công thức dài | `[CHƯA XUẤT HIỆN]` | → WL-09′ | P1 |

### 7.2 Chuỗi hiệu chuẩn font (advance, bp) — dùng so metric font thay thế (GR-15)

| STT | Chuỗi | Font / cỡ | Độ rộng | Nguồn |
|---|---|---|---|---|
| 1 | "Quadratics" | SSP Semibold 30 | **146,0** | P1 |
| 2 | "Chapter  1" (2 dấu cách) | SSP Bold 30 | **133,1** | P1 |
| 3 | "In this chapter you will learn how to:" | SSP Bold 10,5 | **171,6** | P1 |
| 4 | "solve quadratic equations, and quadratic inequalities, in one unknown" | TNR 10 | **291,5** | P1 |
| 5 | "equations." | TNR 10 | **44,7** | P1 |
| 6 | "Why do we study quadratics?" | SSP Semibold 13 | **161,3** | P2 |
| 7 | "WORKED EXAMPLE 1.1" | SSP Bold 10 | **99,5** | P2 |
| 8 | "Chapter 1: Quadratics" | SSP Semibold 12 | **109,5** | P2 |
| 9 | "EXERCISE 1A" | SSP Bold 10 | **56,5** | P2 |
| 10 | "At IGCSE / O Level, you will have learnt about straight-line graphs and their properties. " | TNR 10 | **384,0** | P2 |
| 11 | "Checklist of learning and understanding" | SSP Bold 17 | **285,6** | P3 |
| 12 | "END-OF-CHAPTER REVIEW EXERCISE 1" | SSP Bold 10 | **169,8** | P3 |
| 13 | "Quadratic equations can be solved by:" | TNR Bold 10 | **157,6** | P3 |
| 14 | "Solving simultaneous equations where one is linear and one is quadratic" | TNR Bold 10 | **297,3** | P3 |
| 15 | "Cambridge International AS & A Level Mathematics 9709 Paper 11 Q9 November 2011" | TNR Italic 10 | **362,8** | P3 |
| 16 | "Contents" | SSP Semibold 30 | **113,2** | P4 |
| 17 | "Cross-topic review exercise 1" | TNR Bold 14 | **166,5** | P4 |
| 18 | "End-of-chapter review exercise 1" | TNR 11 | **153,4** | P4 |
| 19 | "Solving quadratic equations by factorisation" | TNR 11 | **209,6** | P4 |
| 20 | "Series introduction" | TNR Bold 14 | **109,9** (trừ dấu cách cuối 3,5) | P4 |
| 21 | "Quadratics" | TNR Bold 14 | **64,9** | P4 |

Tất cả [EXACT] (±0,1). Dung sai chấp nhận khi thay font: ≤ 1,5% độ rộng; quá ngưỡng → điều chỉnh `letterspacing`/`ScaleFeature` cho font thay thế.

---

## §8. Quy tắc ẩn & ngoại lệ (Lớp 5)

| STT | Quy tắc | Nhãn | Nguồn |
|---|---|---|---|
| 1 | Màu nhấn teal COL-01 dùng 3 vai trò ở opener (nhãn chương, tab, bullet); chữ tiêu đề chương và số trong tab là trắng. (Ngoài opener: bảng màu tín hiệu GR-18) | [EXACT] | P1 |
| 2 | Nhãn "Chapter N" **Bold**, tiêu đề **Semibold** (hai nét khác nhau cùng cỡ 30) | [EXACT] | P1 |
| 3 | Tab số trang đóng vai trò folio; **không có số trang ở chân trang** trên trang mở chương (và ở mọi trang) | [EXACT] | P1; P2 |
| 4 | Ảnh nền hiện lại **xuyên qua panel** (không che đặc) → vẽ panel bằng lớp phủ trong suốt | [EXACT] | P1 |
| 5 | Danh sách mục tiêu: dòng cuối kết thúc dấu chấm, các dòng trước thì không | [EXACT] | P1 |
| 6 | Watermark Review Copy phải loại khỏi tái tạo | [EXACT] | P1 |
| 7 | Header đổi theo chẵn/lẻ: chẵn = tên sách (navy → 154 mm rồi teal), lẻ = tên chương (toàn teal) / "Contents" trong ToC | [EXACT] | P2; P4 |
| 8 | Mọi nhãn hộp cùng một họ: Source Sans Pro Bold CHỮ HOA trắng; màu nền theo loại hộp (COL-07/10/11/12/13/15) | [EXACT] | P2 |
| 9 | **Sáu màu tín hiệu**: xanh lá = khám phá (COL-10), cyan = lời giải mẫu (COL-07/08), cam hổ phách = mẹo/bài tập (COL-11), tím = liên kết web (COL-12), đỏ cam = trọng tâm (COL-13), hồng = kiến thức tiên quyết (COL-15) — thêm COL-17 (PS/nhãn PT), COL-15 (ranh giới cuối chương), COL-21 (Cross-topic), COL-19/20 (Checklist) | [EXACT] | P2; P3; P4 |
| 10 | Công thức trong Key Point nhỏ hơn thân (9 so với 10 bp) | [EXACT] | P2 |
| 11 | Ô vuông bullet của panel opener **không** tái dùng trong trang nội dung | [EXACT] | P2 |
| 12 | Trang không có ghi chú lề: hộp rộng vẫn dùng; cột lề để trống. Cả 3 trang P3 và 3 trang P4 không có ghi chú lề | [EXACT] | P2; P3; P4 |
| 13 | Màu nhãn/rule chọn theo loại khối: cam COL-11 = bài tập trong mục; magenta COL-15 = khối "ranh giới chương" (Prerequisite, End-of-chapter Review) | [EXACT] | P3 |
| 14 | Rule End-of-chapter tràn hết bleed hai bên; rule Exercise trong mục chỉ dài 394,0 | [EXACT] | P3 |
| 15 | Checklist là trang duy nhất trong mẫu có nền tô toàn trang (9 trang đã xem ở thời điểm P3) | [EXACT] cho mẫu | P3 |
| 16 | Số câu hỏi căn trái ở mọi độ rộng chữ số (1 → 12) | [EXACT] | P3 |
| 17 | Dòng chứa phân số không làm đổi nhịp dòng trong Checklist | [EXACT] | P3 |
| 18 | Màu mục Contents theo loại: chương/tiền–hậu truyện COL-01; mục và review COL-04; Cross-topic COL-21 | [EXACT] | P4 |
| 19 | "review exercise" viết thường trong Contents (khác nhãn CHỮ HOA "END-OF-CHAPTER REVIEW EXERCISE 1" ở trang in) | [EXACT] | P4 |
| 20 | Tên sách ở header chẵn của Contents giống header chẵn các phần khác | [EXACT] | P4 |

---

## §9. Kiến trúc triển khai (đề xuất)

### 9.1 Nguyên tắc

| STT | Nguyên tắc | Lý do |
|---|---|---|
| 1 | **Một động cơ: LuaLaTeX** (XeLaTeX chỉ là phương án dự phòng) | `luaotfload` cho phép tắt ff, đặt `Ligatures`, `RawFeature`; `fontspec` + `unicode-math` ổn định |
| 2 | **Một cơ chế duy nhất cho page furniture** (header, tab, nền Checklist, rule Review lặp): `\AddToShipoutPictureBG*` (`eso-pic`) hoặc `atbegshi`, **không** `fancyhdr` | header/tab/nền là đối tượng tuyệt đối theo trang (GEO-09, STR-02, GEO-16); tránh hai hệ chồng nhau |
| 3 | **Token là nguồn sự thật duy nhất**: mọi số ở Pha 3A đi vào `apm-tokens.sty` (lengths, colors, switches); module khác chỉ tham chiếu | khi một thông số `[ESTIMATED]` được chốt, sửa một chỗ |
| 4 | **Mục lục dùng `titletoc`, không dùng `tocloft`** | hai gói cùng ghi đè `\l@chapter`; chọn một |
| 5 | **Hộp bằng `tcolorbox` (enhanced)**, ghi chú lề bằng `marginnote`; **không trộn `sidenotes`** | `sidenotes` dùng `marginnote` bên trong nhưng đổi bố cục `geometry`; một cách là đủ |
| 6 | Không dùng `\cleardoublepage` (GR-21); đặt `openany` | chương mở ở cả trang chẵn |
| 7 | Mọi đơn vị khai báo bằng `bp` | khớp spec |

### 9.2 Cây tệp và trách nhiệm

| STT | Tệp | Trách nhiệm | ID phụ trách |
|---|---|---|---|
| 1 | `alevelpm1.cls` | tải `book` (`twoside, openany`), `\RequirePackage` các module theo thứ tự §9.3, các tuỳ chọn lớp (`bleed`, `proof`, `chapterimages`) | GEO-01, GR-11, GR-21 |
| 2 | `apm-tokens.sty` | **màu** `COL-01…COL-21` (tên `apm-teal`… hoặc `COL01`…, tương ứng 1–1), **độ dài** mọi GEO/SPC/STR bằng `bp`, **công tắc** (`\ifapm@bleed`, `\ifapm@checklist`, `\ifapm@reviewrule`) | toàn bộ COL-*, GEO-*, SPC-*, STR-* |
| 3 | `apm-fonts.sty` | `fontspec` cho SSP / TNR MT Std / Tekton / ZapfDingbats; font thay thế + `\apm@metrics` kiểm chuỗi hiệu chuẩn (§7.2); ligature (fi, fl, tắt ff); kiểu `TYP-*` thành lệnh `\apmTYP<Name>` | TYP-*, GR-6, GR-24, GR-15 |
| 4 | `apm-page.sty` | `geometry` hai mặt (lề trong 20,0 / ngoài 16,0; đỉnh 25,0; B), cột chính + cột ghi chú; header, tab, nền; `\ifodd\value{page}`; opener ẩn furniture | CMP-04, CMP-07, GEO-06…10, GEO-16 |
| 5 | `apm-text.sty` | leading `TYP-BODYC`, `\parindent=0`, `\parskip=5.67bp` hợp lý, `\raggedright`, `\hyphenpenalty=10000`; `enumitem` bullet ô vuông / tròn; `microtype` tắt kerning ép | SPC-05, GR-14, GR-16, GR-17 |
| 6 | `apm-headings.sty` | `titlesec`: chương (opener), mục (CMP-09), không số; bộ đếm GR-12 (`\counterwithin`) | CMP-01…03, CMP-05, CMP-06, CMP-09 |
| 7 | `apm-math.sty` | `unicode-math`/Termes Math hoặc STIX Two Math: dấu "−", `≤ ≥ < >`, mũ 0,7×, `\medmuskip`/`\thickmuskip` hiệu chỉnh, công thức hiển thị căn "=" (`aligned`) thụt 13,0, mũi tên minh hoạ TikZ | CMP-19, 19b, TYP-MATH-*, TYP-SUP |
| 8 | `apm-boxes.sty` | `tcolorbox`: Prerequisite, Explore (pill), Worked Example (+ô lời bình + chấm dẫn), Key Point, TIP/WEB LINK (marginnote), icon STR-11 | CMP-11…16, STR-05…11 |
| 9 | `apm-exercises.sty` | Exercise nX (nhãn, rule, hồ sơ `ex`), Review (hồ sơ `review`, nhãn, rule tràn bleed, rule lặp), điểm `[n]`, trích dẫn, marker PS/past-paper | CMP-17, 22, 23, GEO-11, 13, 14 |
| 10 | `apm-checklist.sty` | Checklist (nền, panel, bullet tròn, bảng) | CMP-21, STR-13, 14, GEO-15, 16 |
| 11 | `apm-figures.sty` | hình vẽ TikZ (nét 1,0 COL-01, vuông góc 5,5) và khung caption (chờ WL-26) | CMP-18 |
| 12 | `apm-toc.sty` | `titletoc`: 5 loại mục, khối 125,0 mm, La Mã/arabic, nhóm chương không ngắt trang | CMP-24, GEO-17…19, SPC-13…17 |
| 13 | `apm-backmatter.sty` | khung `\backmatter` (Answers, Glossary, Index): **stub**, chờ mẫu | WL-27 |
| 14 | `apm-compat.sty` | vá xung đột gói, tuỳ chọn font thay thế, bản "proof" (không bleed) | §9.4 |
| 15 | `apm-demo.tex` + `tests/` | tài liệu thử tái tạo 3 phần mẫu + script đo (§9.6) | kiểm thử |

### 9.3 Thứ tự nạp gói (tránh xung đột)

| STT | Bước | Gói | Ghi chú |
|---|---|---|---|
| 1 | 1 | `fontspec`, `unicode-math` (nạp trước `microtype`; font toán sau cùng của khối font) | tránh cảnh báo `\mathrm` |
| 2 | 2 | `xcolor` (tuỳ chọn `table`), `tikz` (+`calc`, `positioning`), `eso-pic` | màu phải có trước `tcolorbox` |
| 3 | 3 | `geometry` (đặt trong `apm-page`, không để lớp gốc đặt) | lề gương; `bindingoffset=0` |
| 4 | 4 | `enumitem`, `titlesec`, `titletoc` | không nạp `tocloft` |
| 5 | 5 | `tcolorbox` (`most` hoặc `skins, breakable`), `tabularray`/`tabularx`, `multicol`, `marginnote` | `\marginnote` không dùng cùng `geometry` marginpar |
| 6 | 6 | `amsmath` rồi `unicode-math` (nếu chưa), `mathtools` | `amsmath` trước `unicode-math` |
| 7 | 7 | `hyperref` **cuối cùng** (màu liên kết tắt: theo P2, tham chiếu chéo không màu), `bookmark` | |
| 8 | 8 | `microtype` | tuỳ chọn: không bật expansion (ảnh hưởng chuỗi hiệu chuẩn) |

### 9.4 Rủi ro xung đột và cách phòng

| STT | Rủi ro | Phòng ngừa |
|---|---|---|
| 1 | `titlesec` và `titletoc` cùng thay đổi tiêu đề chương | dùng `titlesec` cho tiêu đề, `titletoc` cho mục lục; không dùng `\titleformat` cho `\chapter` mặc định của `book` — định nghĩa lệnh `\apmchapter` riêng |
| 2 | `tcolorbox` ngắt trang hộp Worked Example | mặc định không `breakable`; bật `breakable` chỉ khi có mẫu ngắt trang (WL-22) |
| 3 | `marginnote` kéo dài quá đáy trang | giới hạn bằng `\marginnotevadjust` và `\apmMaxNote` (khe xếp chồng 14,9) |
| 4 | `\AddToShipoutPictureBG*` chạy cho mọi trang kể cả trang đệm | cờ `\apm@furnitureon` tắt ở trang không có furniture (nếu có) |
| 5 | Phân số Checklist làm đổi pitch | `\smash{...}` trong khung dòng cố định 17,7 (SPC-10) |
| 6 | Ligature ff của font thay thế | `apm-fonts`: `Ligatures={Common}` rồi chèn `\mbox{}` hoặc dùng `luaotfload.add_fallback`/`RawFeature={-liga}` + bật riêng fi/fl; kiểm thị giác với "Differentiation" |
| 7 | Chữ số tab lệch khi font thay thế | đặt bằng `\makebox[0pt][c]` tại toạ độ tâm tuyệt đối (CMP-04, 14,75 bp), không dùng `\makebox` rộng cố định |
| 8 | Hộp mềm dưới ảnh bleed | `eso-pic` dùng `\paperwidth`/`\paperheight` (đã gồm bleed); gốc trim = `\apm@bleed` |
| 9 | Mâu thuẫn `\parskip` toàn cục với hộp/panel | đặt `\parskip=0` trong hộp, chỉ bật 5,67 bp ở môi trường thân |
| 10 | Header lẻ cần "Chapter N: Tên" nhưng Contents cần "Contents" | `\apm@runninghead` do `\chapter`/`\tableofcontents` gán |

### 9.5 Ánh xạ ID → token LaTeX (đề xuất tên)

| STT | Nhóm ID | Tên macro / key |
|---|---|---|
| 1 | `COL-nn` | `\definecolor{COLnn}{HTML}{…}` ; bí danh `apm-teal`=COL01, `apm-navy`=COL02, `apm-ink`=COL04, `apm-cyan`=COL07, `apm-cyanlight`=COL08, `apm-peach`=COL09, `apm-green`=COL10, `apm-amber`=COL11, `apm-purple`=COL12, `apm-red`=COL13, `apm-magenta`=COL15, `apm-orange`=COL21, `apm-steel`=COL19 |
| 2 | `GEO-nn` / `SPC-nn` / `STR-nn` | `\newlength{\apmGEOnn}`, `\apmSPCnn`, `\apmSTRnn` (ví dụ `\apmGEO06inner = 56.70bp`; `\apmGEO08main = 394bp`; `\apmSPC05par = 5.67bp`) |
| 3 | `TYP-*` | `\apmTYPbodyc`, `\apmTYPsec`, `\apmTYPlabel`… (mỗi lệnh gồm `\fontsize`, font, màu) |
| 4 | `CMP-nn` | môi trường `apm-opener`, `apm-explore`, `apm-workedexample`, `apm-keypoint`, `apm-tip`, `apm-weblink`, `apm-prereq`, `apm-exercise`, `apm-review`, `apm-checklist`, lệnh `\apmtab`, `\apmheader`, `\apmmarker{ps|past}` |
| 5 | Công tắc | `\apmsetbleed{true|false}`, `\apmsettextbottom{261mm}`, `\apmsethdrdark{frontmatter=153.3mm,mainmatter=154mm}`, `\apmsetchapterimage{…}` |

### 9.6 Thứ tự xây dựng (ưu tiên) và nghiệm thu

| STT | Giai đoạn | Việc | Phụ thuộc quyết định | Nghiệm thu |
|---|---|---|---|---|
| 1 | G0 | `apm-tokens`, `apm-fonts`: màu, độ dài, font, chuỗi hiệu chuẩn | #1, #6 | 21 chuỗi §7.2 trong ±1,5%; hex khớp |
| 2 | G1 | `apm-page`: lề gương, header chẵn/lẻ, tab (kể cả La Mã), `twoside`, ẩn furniture ở opener | #2, #3 | toạ độ header/tab đúng ±0,3 bp trên 6 trang mẫu; tâm chữ số tab 14,75 ± 0,3 |
| 3 | G2 | `apm-text`, `apm-headings` (mục, tiêu đề không số), danh sách, GR-14 | — | pitch 15,0; 20,67; baseline đầu trang theo GR-23 ±0,5 |
| 4 | G3 | opener (CMP-01…06) | #4, #5 | so với trang 1: ba dải, panel α, bullet ô vuông, baseline 49,5/84,0 |
| 5 | G4 | `apm-math` (inline, display, ký hiệu, mũ) | #8 | khoảng quanh "+ − =", mũ 0,7×; ff tắt |
| 6 | G5 | hộp đơn giản: Key Point, TIP/WEB LINK, Prerequisite | #10 | kích thước nhãn/header ±0,3 bp |
| 7 | G6 | hộp phức tạp: Explore, Worked Example (ô lời bình + chấm dẫn + hẹp/rộng) | #9 | cột lời bình 210,5 × 19,8; chấm 2,9/6,05 |
| 8 | G7 | `apm-exercises`: Exercise 1A, Review, marker, điểm, trích dẫn | #7 | SPC-07 (13,0; 18,67; 24,34); GEO-11/13; rule lặp |
| 9 | G8 | `apm-checklist` | — | pitch 17,7; panel 506,3 bp; bảng 357,0 bp |
| 10 | G9 | `apm-toc` + frontmatter/mainmatter + backmatter stub | #11 | pitch 17,667/30,18; khối 354,3; La Mã → arabic |
| 11 | G10 | hồi quy toàn bộ + so ảnh render từng trang với mẫu (≥ 95%) | — | sai khác điểm ảnh < 5% mỗi trang |

### 9.7 Bộ kiểm thử đề xuất (`tests/`)

| STT | Kiểm thử | Phương pháp |
|---|---|---|
| 1 | Toạ độ span | `pymupdf` trích `get_text('dict')`, so `origin`/`bbox` với bảng spec (sai số ≤ 0,3 bp) |
| 2 | Vector | `get_drawings()` so rect/fill/stroke (GEO-09, STR-02, STR-14, STR-15…) |
| 3 | Pixel | render 2× (`pdftoppm -r 144`), so khớp với trang mẫu ở vùng ngoài nội dung; đối chiếu alpha panel |
| 4 | Metric font | in 21 chuỗi hiệu chuẩn, đo `get_text('dict')` |
| 5 | Chẵn/lẻ | biên dịch tài liệu thử 6 trang liên tiếp, kiểm gương ở từng cặp |
| 6 | Ligature | trích text từng trang, kiểm fi/fl có và ff không |

---

## Kết thúc Pha 3B
Hai pha (3A + 3B) hợp nhất đầy đủ Phần 1 → Phần 4. Các điểm còn phải chốt trước khi viết code nằm ở **Pha 3A §4** (11 quyết định #1–#11 và 26 mục `[OPEN]`; ba mục chặn: WL-07′, WL-28, WL-33). Nếu bạn gửi thêm mẫu (trang tiền truyện, Cross-topic review, Answers/Glossary/Index, mở chương ở trang chẵn), các mục WL tương ứng sẽ được đóng lại ngay.

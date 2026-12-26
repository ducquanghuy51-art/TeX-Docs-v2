# A-Level Pure Mathematics 1 — MASTER IMPLEMENTATION BLUEPRINT & EXECUTION PLAN
**Đầu vào:** Master Blueprint Pha 3A + 3B (SCL v4 hợp nhất) + Phần 1–4 · **Đích:** bộ `alevelpm1.cls` + `apm-*.sty` · **Engine:** LuaLaTeX · **Chế độ:** chỉ thiết kế, **không có code triển khai**.
Đơn vị bp; toạ độ trim = PDF − 8,504 bp; nhãn `[EXACT]/[ESTIMATED]/[HYPOTHESIS]`. Ký hiệu cột "Milestone": **Mx** = nơi hiện thực hoá và nghiệm thu; token luôn được khai báo ở **M1** (SSOT) rồi dùng ở Mx.

**Bối cảnh đã điền (thay cho ô `[VD: …]` của prompt):**

| STT | Hạng mục | Giá trị chốt |
|---|---|---|
| 1 | Sản phẩm đích | `alevelpm1.cls` + 13 `.sty` + `apm-demo.tex` + `tests/` mô phỏng sách *A Level Pure Mathematics 1* (khổ trim 219 × 276 mm, bleed 3 mm) |
| 2 | Engine | **LuaLaTeX** (dự phòng XeLaTeX chỉ cho các module không dùng Lua) |
| 3 | Gói bên thứ ba | `fontspec`, `unicode-math`, `luaotfload`, `xcolor`, `tikz`, `eso-pic`, `tcolorbox`, `titlesec`, `titletoc`, `enumitem`, `tabularray`, `multicol`, `marginnote`, `microtype`, `amsmath`, `mathtools`, `hyperref`, `bookmark`; **không** `fancyhdr`, `tocloft`, `sidenotes`, `geometry` cho lề (xem ADR-08, ADR-10) |
| 4 | Kiến trúc | SSOT token → Page layout → Hierarchy/TOC → Components → Math/Graphics → API |

**Phát hiện mới khi kiểm toán chéo (không có trong Pha 3A/3B — đã đưa vào ADR):**

| STT | Mã | Phát hiện | Hệ quả |
|---|---|---|---|
| 1 | AUD-01 | **Cột ghi chú luôn nằm bên PHẢI cột chính, không đổi bên theo chẵn/lẻ.** GEO-08 hàng 9: trang lẻ cột chính 56,7→450,7, ghi chú 472,4→575,4; trang chẵn cột chính 45,4→439,4, ghi chú 461,1→564,1 (trim). Do đó CMP-15/16 "tự đổi bên khi `twoside`" và mô tả GEO-08 hàng 8 "sát lề ngoài" **sai ở trang chẵn** (ở trang chẵn cột ghi chú nằm về phía gáy). Cả khối 518,7 bp chỉ **dịch ngang** theo chẵn/lẻ (lề trái 20,0 lẻ / 16,0 chẵn) | ADR-10: `\marginparswitch` tắt (`\@mparswitchfalse`), không `\reversemarginpar`; test bắt buộc ở M2/M5 |
| 2 | AUD-02 | `\medmuskip=3.0bp` (Pha 3A §4.1 #18) không hợp lệ: muskip tính bằng **mu**, không bằng bp | ADR-14: quy đổi 1 mu = 1/18 em của `\textfont2`; hiệu chỉnh bằng đo |
| 3 | AUD-03 | `geometry` không biểu diễn được "lề trái lẻ 20 / chẵn 16 với textwidth 394 bp" (nó tự suy lề ngoài từ textwidth) | ADR-10: đặt `\oddsidemargin/\evensidemargin/\topmargin` trực tiếp; `geometry` chỉ cho khổ giấy |
| 4 | AUD-04 | Quy tắc baseline dòng đầu GR-23 cần chuyển sang `\topskip`: baseline_trim = 70,196 + 0,77·cỡ; đỉnh vùng chữ = 70,866 ⇒ **`\topskip` = 0,77·cỡ − 0,67 bp** (cỡ 10 → 7,03; cỡ 13 → 9,34) | ghi ở M3 checklist |
| 5 | AUD-05 | Hộp chữ nhật tab/header tràn bleed: khi `bleed=false` các toạ độ "kể bleed" (34,0 × 25,5; 0→34,0) phải cắt về trim | token kép `\apmbleed` (M1/M2) |

---

# PHẦN I: KIỂM TOÁN ĐẶC TẢ & MA TRẬN TRUY VẾT 100%

## I.1 Ma trận Truy vết Đầy đủ

Quy ước module: `tok`=apm-tokens · `fnt`=apm-fonts · `pag`=apm-page · `txt`=apm-text · `hed`=apm-headings · `mth`=apm-math · `box`=apm-boxes · `exe`=apm-exercises · `chk`=apm-checklist · `fig`=apm-figures · `toc`=apm-toc · `bak`=apm-backmatter · `cmp`=apm-compat · `cls`=alevelpm1.cls · `tst`=tests.

### I.1.a Màu `COL-*`

| STT | ID (SCL) | Mô tả ngắn | Trạng thái | Module | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|---|
| 1 | COL-01 | Teal `#187893`: nhãn chương, tab, bullet, header lẻ, tiêu đề mục, TOC | [EXACT] | tok | `xcolor` `\definecolor{COL01}{HTML}` | M1 |
| 2 | COL-02 | Navy `#001722`: dải opener, header chẵn | [EXACT] | tok | `xcolor` | M1 |
| 3 | COL-03 | Trắng: chữ trên nền tối | [EXACT] | tok | `xcolor` | M1 |
| 4 | COL-04 | Mực `#231F20` (K100?) | [EXACT] hex / [HYPOTHESIS] gốc | tok | `xcolor` + khoá `colormodel=rgb\|cmyk` (ADR-06) | M1 |
| 5 | COL-05 | Phủ panel opener α 0,84 | [ESTIMATED] | tok, pag | TikZ `fill opacity` + `transparency group` | M3 |
| 6 | COL-06 | Ảnh nền — không phải token màu (→ IMG-01) | — | tok | ghi chú, không định nghĩa màu | M1 |
| 7 | COL-07 | `#00B8CE` khung/nhãn Worked Example | [EXACT] | tok | `xcolor` | M5 |
| 8 | COL-08 | `#00AEEF` lời giải, past-paper icon | [EXACT] | tok | `xcolor` | M5/M6 |
| 9 | COL-09 | `#FED9B5` ô lời bình, chấm dẫn | [EXACT] | tok | `xcolor` | M5 |
| 10 | COL-10 | `#40AD49` Explore, chữ viết tay | [EXACT] | tok | `xcolor` | M5 |
| 11 | COL-11 | `#F4A227` TIP, nhãn/rule Exercise | [EXACT] | tok | `xcolor` | M5/M6 |
| 12 | COL-12 | `#743381` WEB LINK | [EXACT] | tok | `xcolor` | M5 |
| 13 | COL-13 | `#F15A29` Key Point, thuật ngữ đậm | [EXACT] | tok | `xcolor` | M4/M5 |
| 14 | COL-14 | `#FDDCC9` nền Key Point (hex trực tiếp) | hex [EXACT]; tỷ lệ [ESTIMATED] | tok | `\definecolor` hex, **không** `!20!white` | M5 |
| 15 | COL-15 | `#AF006E` Prerequisite, Review | [EXACT] | tok | `xcolor` | M5/M6 |
| 16 | COL-16 | `#DDA7C2` nền Prerequisite (hex trực tiếp) | hex [EXACT] | tok | `\definecolor` hex | M5 |
| 17 | COL-17 | `#D7182A` nhãn "(1)(2)(3)", PS | [EXACT] | tok | `xcolor` | M5/M6 |
| 18 | COL-18 | `#EB1E3C` pill C | [EXACT] | tok | `xcolor` | M5 |
| 19 | COL-19 | `#6695AC` nền Checklist | [EXACT] | tok | hex trực tiếp | M6 |
| 20 | COL-20 | `#E3EDEF` panel Checklist (hex trực tiếp) | hex [EXACT] | tok | hex trực tiếp | M6 |
| 21 | COL-21 | `#F47B20` Cross-topic (TOC); trang Cross-topic [HYPOTHESIS] | [EXACT] / [HYPOTHESIS] | tok | `xcolor` | M7 (TOC), M6 (nhãn Review) |

### I.1.b Hình học `GEO-*`

| STT | ID | Mô tả ngắn | Trạng thái | Module | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|---|
| 1 | GEO-01 | Khổ 225 × 282 (bleed) / trim 219 × 276; `twoside`; TrimBox | [EXACT] | cls, pag | `book[twoside,openany]`; `geometry` chỉ paper; `\pdfvariable pageattr` ghi TrimBox/BleedBox | M2 |
| 2 | GEO-02 | Trục trái opener = 56,70 bp | [EXACT] | hed | TikZ node anchor `current page` | M3 |
| 3 | GEO-03 | Hang indent panel 14,0; chữ ở 70,70 | [EXACT] | hed | `enumitem` | M3 |
| 4 | GEO-04 | Giới hạn phải panel opener 475,5 ± 1,3 | [ESTIMATED] | hed | `\apmGEOfourR` = 475,5; `\parbox` | M3 |
| 5 | GEO-05 | Bố cục dọc opener 4 vùng | [EXACT] | hed, pag | TikZ rect theo y trim | M3 |
| 6 | GEO-06 | Lề gương 20,0 / 16,0; vùng chữ 518,7 | [EXACT] | pag | `\oddsidemargin`/`\evensidemargin` trực tiếp (AUD-03) | M2 |
| 7 | GEO-07 | Đỉnh vùng chữ 25,0 mm; baseline 78,7 + 0,77·cỡ; đáy B | [EXACT]/[ESTIMATED] (B) | pag, txt | `\topmargin`, `\topskip`=0,77·cỡ−0,67 (AUD-04); `\textheight` (ADR-03) | M2/M3 |
| 8 | GEO-08 | Cột chính 394 / ghi chú 103 / khe 21,7; **ghi chú luôn bên phải** | [EXACT] | pag | `\textwidth`; `marginnote` (ADR-10) | M2 |
| 9 | GEO-09 | Header cao 39,0; baseline chữ 27,8 | [EXACT] | pag | `eso-pic` | M2 |
| 10 | GEO-10 | Hộp hẹp 394 / rộng 518,7; nét 1,0 tâm | [EXACT] | box | `tcolorbox` `width`, `boxrule` | M5 |
| 11 | GEO-11 | Hồ sơ thụt `ex` 28,0/43,0/58,5 | [EXACT] | exe | `enumitem` | M6 |
| 12 | GEO-12 | Thụt công thức hiển thị 13,0 | [ESTIMATED] | mth | `\mathindent`, `fleqn` | M4 |
| 13 | GEO-13 | Hồ sơ thụt `review` 28,1/45,3/60,3/61,5 | [EXACT] | exe | `enumitem` | M6 |
| 14 | GEO-14 | "[n]" và trích dẫn căn phải mép ngoài vùng chữ | [EXACT] | exe | `\hfill` + `\hbox to\apmfullwidth` | M6 |
| 15 | GEO-15 | Panel Checklist 518,7 × 506,3; gương [HYPOTHESIS] | [EXACT]/[HYPOTHESIS] | chk | `tcolorbox` + shift theo chẵn/lẻ | M6 |
| 16 | GEO-16 | Nền tô toàn trang dưới header | [EXACT] | chk, pag | `\AddToShipoutPictureBG*` + cờ | M6 |
| 17 | GEO-17 | Khối Contents 354,3 bp | [EXACT] | toc | `titletoc` + `\contentsmargin` | M7 |
| 18 | GEO-18 | Thụt TOC +14,0 / +22,0 / 0 | [EXACT]/[HYPOTHESIS] (2 chữ số) | toc | `\contentslabel` | M7 |
| 19 | GEO-19 | Số trang TOC căn phải, không chấm dẫn; khoảng ≥ 38 | [EXACT]/[ESTIMATED] | toc | `\hfill\contentspage` | M7 |

### I.1.c Nhịp dọc `SPC-*`

| STT | ID | Mô tả ngắn | Trạng thái | Module | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|---|
| 1 | SPC-01 | Leading danh sách mục tiêu 13,5 | [EXACT] | hed | `\fontsize{10bp}{13.5bp}` | M3 |
| 2 | SPC-02 | Pitch mục panel 14,9–15,0 (13,5 + 1,4) | [EXACT]/[ESTIMATED] | hed | `enumitem itemsep=1.4bp` | M3 |
| 3 | SPC-03 | Baseline dải tối 49,5 / +34,5 / 17,4 | [EXACT] | hed | TikZ node `anchor=base west` | M3 |
| 4 | SPC-04 | Heading panel 22,3 / 19,5 / 15,3 | [EXACT] | hed | TikZ theo baseline | M3 |
| 5 | SPC-05 | Đoạn 15,0; `\parskip` 5,67 | 15,0 [EXACT]; 2 mm [ESTIMATED] | txt | `\baselineskip`, `\parskip` (ADR-07) | M3 |
| 6 | SPC-06 | Quanh tiêu đề mục 16,4 / 24,0–26,0 | [EXACT] đo | hed | `titlesec` `\titlespacing` | M3 |
| 7 | SPC-07 | Nhịp bài tập 13,0 / 18,67 / 24,34 / 30,0 / 27,17 | [EXACT] | exe | `enumitem` + `\apmgap` | M6 |
| 8 | SPC-08 | Hộp ghi chú: header 19,0; +14,6; 13,0; 9,0–9,4; khe 14,9 | [EXACT] | box | `tcolorbox` `toptitle`, `marginnote` | M5 |
| 9 | SPC-09 | Thụt hộp 12,3; cột lời bình cách phải 11,3 | [EXACT] | box | `left=…`, `right=…` | M5 |
| 10 | SPC-10 | Checklist pitch 17,7; 19,1; 17,6; 18,7 | [EXACT] | chk | `\baselineskip` cố định + `\smash` | M6 |
| 11 | SPC-11 | Đệm panel 14,9 / 15,1 / 36,0 | [EXACT] đo / [HYPOTHESIS] quy tắc | chk | `tcolorbox` `top=`, `bottom=` | M6 |
| 12 | SPC-12 | Review: nhãn→rule→câu 1 = 19,2 / 20,4 | [EXACT] | exe | TikZ + `\vspace` | M6 |
| 13 | SPC-12b | Hàng ý nhãn chữ +0,5 (dùng 18,67) | [ESTIMATED] | exe | bỏ qua +0,5 (ADR-20) | M6 |
| 14 | SPC-13 | Pitch TOC cấp 2 = 17,667 | [EXACT] | toc | `\fontsize{11bp}{17.667bp}` | M7 |
| 15 | SPC-14 | Pitch tới cấp 1 = 30,18 (+12,51 trước) | [EXACT] | toc | `\addvspace{12.51bp}` | M7 |
| 16 | SPC-15 | "Contents" → mục đầu = 30,03 | [EXACT] | toc | `\vspace` sau tiêu đề | M7 |
| 17 | SPC-16 | Khối chương không tách trang | [ESTIMATED] | toc | `\nopagebreak`/`\samepage` | M7 |
| 18 | SPC-17 | Phân rã 17,667 = 12,0 + 5,667 | [HYPOTHESIS] | toc | không dùng (dùng số đo) | M7 |

### I.1.d Nét & hình `STR-*` và ảnh `IMG-*`

| STT | ID | Mô tả ngắn | Trạng thái | Module | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|---|
| 1 | STR-01 | Opener không viền/bo góc (scope opener) | [EXACT] | hed | TikZ `rectangle` không `rounded corners` | M3 |
| 2 | STR-02 | Tab 34,0 × 25,5 (9 × 9 mm trong trim) | [EXACT] | pag | `eso-pic` + `\ifodd\value{page}` | M2 |
| 3 | STR-03 | Bullet ô vuông 5,5 (chỉ CMP-06) | [EXACT] | hed | `\rule`/TikZ trong `enumitem` label | M3 |
| 4 | STR-04 | Không padding trong dải tối | [EXACT] | hed | node `inner sep=0` | M3 |
| 5 | STR-05 | Khung hộp 1,0, nhãn flush | [EXACT] | box | `tcolorbox` `boxed title style` | M5 |
| 6 | STR-06 | Pill r 10,0, cao 24,0/20,4 | [EXACT]/[ESTIMATED] | box | TikZ `rounded corners=10bp` | M5 |
| 7 | STR-07 | Lưới Prerequisite 0,5; 3 × 163,6; 5,7; 12,9 | [EXACT] | box | `tabularray` | M5 |
| 8 | STR-08 | Nhãn Exercise 20,5 × 69,2; rule 0,5 × 394,0 | [EXACT] | exe | TikZ + `\rule` | M6 |
| 9 | STR-09 | Nét đứt 0,75; 2,1–2,3/2,25 | [EXACT] | box | TikZ `dash pattern` | M5 |
| 10 | STR-10 | Chấm dẫn Ø 2,9; bước 6,05; ramp 6 chấm | [EXACT]/[ESTIMATED] | box | `\xleaders`, 6 chấm tô | M5 |
| 11 | STR-11 | Icon Ø 20,2; khe marker Ø 14,1 (2 thành phần) | [EXACT] | box, exe | TikZ circle | M5/M6 |
| 12 | STR-12 | Nét hình 1,0 COL-01; vuông góc 5,5; phân số 0,5 | [EXACT] | fig, mth | TikZ `line width` | M4 |
| 13 | STR-13 | Bullet tròn Checklist Ø 5,12; tâm +2,44; hang 14,2 | [EXACT] | chk | TikZ circle hoặc `\ding{108}` 7,2 bp | M6 |
| 14 | STR-14 | Bảng Checklist 0,75; 73,9/106,0/177,1; hàng 16,0/14,4 | [EXACT] | chk | `tabularray` | M6 |
| 15 | STR-15 | Rule Review 0,75 COL-15 tràn bleed, y=91,6 trim | [EXACT] | exe, pag | `eso-pic` + cờ lặp | M6 |
| 16 | IMG-01 | Ảnh nền opener CMYK 300 ppi tràn bleed | [EXACT] | hed | `\includegraphics` (RGB/CMYK qua `colormodel`) | M3 |
| 17 | IMG-02 | Dải tối (vector COL-02) | [EXACT] | hed | TikZ rect | M3 |
| 18 | IMG-03 | Tab (vector COL-01) | [EXACT] | pag | → STR-02 | M2 |
| 19 | IMG-04 | Panel = ảnh + phủ trắng 0,84 (không tái tạo 6 mảnh) | [EXACT]/[ESTIMATED] α | hed | TikZ phủ `opacity=0.84` | M3 |
| 20 | IMG-05 | Lớp văn bản trên cùng | [EXACT] | hed | thứ tự vẽ (z-order) | M3 |

### I.1.e Chữ `TYP-*`

| STT | ID | Mô tả ngắn | Trạng thái | Module | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|---|
| 1 | TYP-CHNUM | "Chapter  1" SSP Bold 30, COL-01 | [EXACT] | fnt, hed | `\newfontfamily` + `\apmTYPchnum` | M1/M3 |
| 2 | TYP-CHTITLE | Tiêu đề chương SSP Semibold 30 | [EXACT] | fnt, hed | như trên | M1/M3 |
| 3 | TYP-TAB | SSP Semibold 8,5; tâm 14,75 từ mép ngoài | [EXACT] | fnt, pag | `\makebox[0pt][c]` tại toạ độ tuyệt đối | M2 |
| 4 | TYP-LOHEAD | SSP Bold 10,5 | [EXACT] | fnt, hed | `\apmTYPlohead` | M3 |
| 5 | TYP-BODY | TNR 10/13,5 (chỉ CMP-06) | [EXACT] | fnt, hed | `\apmTYPbody` | M3 |
| 6 | TYP-BODYC | TNR 10/15,0 văn xuôi | [EXACT] | fnt, txt | `\apmTYPbodyc` | M3 |
| 7 | TYP-EX | TNR 10/13,0 đề bài tập | [EXACT] | fnt, exe | `\apmTYPex` | M6 |
| 8 | TYP-NOTE | TNR 9/13,0 ghi chú lề | [EXACT] | fnt, box | `\apmTYPnote` | M5 |
| 9 | TYP-CK | TNR 9, pitch 17,7 Checklist | [EXACT] | fnt, chk | `\apmTYPck` | M6 |
| 10 | TYP-CKT | SSP Bold 17 tiêu đề Checklist | [EXACT] | fnt, chk | `\apmTYPckt` | M6 |
| 11 | TYP-HDR | SSP Semibold 12 header | [EXACT] | fnt, pag | `\apmTYPhdr` | M2 |
| 12 | TYP-SEC | SSP Semibold 13 COL-01 | [EXACT] | fnt, hed | `titlesec` | M3 |
| 13 | TYP-LABEL | SSP Bold 10 CHỮ HOA trắng | [EXACT] | fnt, box | `\apmTYPlabel` | M5 |
| 14 | TYP-ITEM | SSP Semibold 10 (số câu, nhãn ý) | [EXACT] | fnt, exe | `\apmTYPitem` | M6 |
| 15 | TYP-ANS | TNR Bold 10 ("Answer", tiêu đề cột/nhóm) | [EXACT] | fnt, box | `\apmTYPans` | M5 |
| 16 | TYP-BI | TNR Bold Italic 10 | [EXACT] | fnt, chk | `\apmTYPbi` | M6 |
| 17 | TYP-SOL | TNR 10 COL-08 lời giải | [EXACT] | fnt, box | `\apmTYPsol` | M5 |
| 18 | TYP-COMM | TNR 10 lời bình | [EXACT] | fnt, box | `\apmTYPcomm` | M5 |
| 19 | TYP-HAND | Tekton Pro (thay thế ADR-01) COL-10 | [EXACT] | fnt, box | `\apmTYPhand` | M5 |
| 20 | TYP-TERM | TNR Bold COL-13 | [EXACT] | fnt, mth | `\apmterm{}` | M4 |
| 21 | TYP-FIG | TNR 8 nhãn hình; gạch en có dấu cách | [EXACT] | fnt, fig | `\apmTYPfig` | M4 |
| 22 | TYP-KP | TNR 9 công thức Key Point; mũ 6,3 | [EXACT] | fnt, box | `\apmTYPkp` | M5 |
| 23 | TYP-MARK | TNR Bold 10 "[n]" căn phải | [EXACT] | fnt, exe | `\apmmark{}` | M6 |
| 24 | TYP-CITE | TNR Italic 10 nguồn đề | [EXACT] | fnt, exe | `\apmcite{}` | M6 |
| 25 | TYP-TOCT | SSP Semibold 30 "Contents" | [EXACT] | fnt, toc | `\apmTYPtoct` | M7 |
| 26 | TYP-TOC1 | TNR Bold 14/30,18 COL-01 | [EXACT] | fnt, toc | `titletoc` | M7 |
| 27 | TYP-TOC1X | TNR Bold 14 COL-21 | [EXACT] | fnt, toc | `titletoc` (cấp `crosstopic`) | M7 |
| 28 | TYP-TOC2 | TNR 11/17,667 COL-04 | [EXACT] | fnt, toc | `titletoc` | M7 |
| 29 | TYP-MATH-I | TNR Italic (biến) | [EXACT] | fnt, mth | `unicode-math` `\setmathfont` | M4 |
| 30 | TYP-MATH-OP | Symbol, Math Pi, MT-Extra (thay thế ADR-01) | [EXACT] | mth | map ký hiệu; mũi tên TikZ | M4 |
| 31 | TYP-SUP | Mũ 0,7×, nâng 0,37 em, mũ-của-mũ 0,5× | [EXACT] | mth | `\sbscript`/`\fontdimen` MathConstants | M4 |
| 32 | TYP-BULLET | "■" 28 bp → vẽ ô vuông 5,5 | [EXACT] hình / [HYPOTHESIS] gốc | hed | → STR-03 | M3 |
| 33 | TYP-TOC-MATH | Toán trong tiêu đề TOC; ngoặc TNR | [EXACT]/[ESTIMATED] | toc, mth | `\texorpdfstring` + macro toán | M7 |
| 34 | TYP-MATH (display) | CHƯA XUẤT HIỆN; dùng CMP-19 | [HYPOTHESIS] (WL-09′) | mth | `\apmdisplay` | M4 |
| 35 | TYP-CAP | CHƯA XUẤT HIỆN; không caption | → WL-26 | fig | stub `\apmcaption` (no-op + cảnh báo) | M4 |
| 36 | TYP-LEAD (dòng 36 "Phân bậc leading") | 15,0 / 13,5 / 13,0 / 13,0 / 17,7 / 17,667–30,18 | [EXACT] | tok | bảng token leading duy nhất | M1 |

### I.1.f Thành phần `CMP-*` (CMP-08, CMP-10 không cấp — giữ trống)

| STT | ID | Mô tả ngắn | Trạng thái | Module | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|---|
| 1 | CMP-01 | Trang mở chương (tổ hợp) | [EXACT] | hed | `\apmchapter`, TikZ overlay + `eso-pic` | M3 |
| 2 | CMP-02 | Ảnh nền (`\chapterimage`) | [EXACT]/[HYPOTHESIS] đổi theo chương | hed | `\includegraphics` | M3 |
| 3 | CMP-03 | Dải tiêu đề tối | [EXACT]/[HYPOTHESIS] 2 dòng | hed | TikZ node, neo đáy (ADR-16) | M3 |
| 4 | CMP-04 | Tab số trang (arabic/La Mã) | [EXACT] | pag | `eso-pic`, `\ifodd` | M2 |
| 5 | CMP-05 | Panel mờ α 0,84 | [EXACT] vị trí / [ESTIMATED] α | hed | TikZ phủ | M3 |
| 6 | CMP-06 | Danh sách mục tiêu | [EXACT] | hed | `enumitem` | M3 |
| 7 | CMP-07 | Header chẵn/lẻ (navy→154/153,3 + teal) | [EXACT] | pag | `eso-pic`, `\hdrdarkend` (ADR-13) | M2 |
| 8 | CMP-09 | Tiêu đề mục N.M | [EXACT] | hed | `titlesec` | M3 |
| 9 | CMP-11 | Prerequisite Knowledge | [EXACT] | box | `tcolorbox` + `tabularray` | M5 |
| 10 | CMP-12 | Explore n.m (pill, viết tay, A/B/C) | [EXACT] | box | `tcolorbox`, TikZ | M5 |
| 11 | CMP-13 | Worked Example (lời bình, chấm dẫn, hẹp/rộng) | [EXACT] | box | `tcolorbox`, `tabularray`, `\xleaders` | M5 |
| 12 | CMP-14 | Key Point | [EXACT] | box | `tcolorbox` | M5 |
| 13 | CMP-15 | TIP (cột ghi chú) | [EXACT] | box | `marginnote` + `tcolorbox` (ADR-10, AUD-01) | M5 |
| 14 | CMP-16 | WEB LINK | [EXACT] | box | như CMP-15 | M5 |
| 15 | CMP-17 | Exercise nX | [EXACT] | exe | `enumitem`, `multicol`/`tabularray` | M6 |
| 16 | CMP-18 | Hình vẽ | [EXACT] | fig | TikZ | M4 |
| 17 | CMP-19 | Công thức hiển thị | [ESTIMATED] pitch | mth | `fleqn`, `aligned` | M4 |
| 18 | CMP-19b | Mũi tên minh hoạ | hình học [EXACT]; TikZ [ESTIMATED] | mth | TikZ 2 mũi tên | M4 |
| 19 | CMP-20 | Thuật ngữ | [EXACT] | mth | `\apmterm` | M4 |
| 20 | CMP-21 | Checklist | [EXACT] | chk | `eso-pic` + `tcolorbox` | M6 |
| 21 | CMP-22 | End-of-chapter Review | [EXACT] | exe | TikZ + `eso-pic` (rule lặp) | M6 |
| 22 | CMP-23 | Past-paper marker | [EXACT] | exe | TikZ | M6 |
| 23 | CMP-24 | Trang Contents | [EXACT] | toc | `titletoc`, `\frontmatter` | M7 |

### I.1.g Quy tắc toàn cục `GR-*`

| STT | ID | Quy tắc | Trạng thái | Module | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|---|
| 1 | GR-1 | en-GB | [EXACT] | cls | `babel`/`polyglossia` `british` (không ngắt từ — GR-14) | M1 |
| 2 | GR-2 | Đơn vị bp | [EXACT] | tok | mọi `\newlength` khai bằng `bp` | M1 |
| 3 | GR-3 | Gốc trim, y xuống, bleed 3 mm | [EXACT] | pag | macro `\apmX{}`/`\apmY{}` đổi trim→paper | M2 |
| 4 | GR-4 | "Chapter N" Ả Rập, không số 0 | [EXACT] | hed | `\thechapter` arabic | M3 |
| 5 | GR-5 | Teal chính; scope opener | [EXACT] | tok | → GR-18 | M1 |
| 6 | GR-6 | Họ font | [EXACT] | fnt | `fontspec` + `fonts=original\|free` | M1 |
| 7 | GR-7 | Góc vuông (scope opener) | [EXACT] | hed | → STR-01 | M3 |
| 8 | GR-8 | Phong cách opener | [EXACT] | hed | → CMP-01 | M3 |
| 9 | GR-9 | Loại watermark/Helvetica | [EXACT] | tst | test bác bỏ: không có `Helvetica` trong `pdffonts` đầu ra | M7 |
| 10 | GR-10 | Panel bằng lớp phủ trong suốt | [EXACT] | hed | TikZ opacity | M3 |
| 11 | GR-11 | `twoside`, lề gương | [EXACT] | cls, pag | `book[twoside]` + AUD-01 | M2 |
| 12 | GR-12 | Bộ đếm theo chương | [EXACT]/[HYPOTHESIS] reset | box, exe | `\counterwithin` | M5 |
| 13 | GR-13 | Toán TNR Italic + Symbol; U+2212; không đánh số | [EXACT] | mth | `unicode-math`, `\tag*` cấm | M4 |
| 14 | GR-14 | Tắt ngắt từ, ragged-right | [EXACT] | txt | `\hyphenpenalty=10000`, `\exhyphenpenalty=10000` | M3 |
| 15 | GR-15 | So metric font thay thế | [EXACT] | fnt, tst | `apm-metrics` + CAL-01…21 | M1 |
| 16 | GR-16 | Bullet/thụt theo thành phần | [EXACT] | hed, chk, exe | hai `enumitem` list tách | M3/M6 |
| 17 | GR-17 | Leading theo loại; +5,67 | [EXACT] | txt, exe | token leading | M3/M6 |
| 18 | GR-18 | Màu theo loại khối | [EXACT] | tok | bảng ánh xạ loại→màu | M1 |
| 19 | GR-19 | "[n]", trích dẫn căn phải | [EXACT] | exe | GEO-14 | M6 |
| 20 | GR-20 | Bề rộng do thành phần quy định | [EXACT] | tok | `\apmmaincol`, `\apmfullwidth`, `\apmtocwidth` | M1 |
| 21 | GR-21 | `\clearpage`, `openany`, La Mã→arabic | [EXACT]/[ESTIMATED] | cls, toc | `book[openany]` | M7 |
| 22 | GR-22 | Bí danh GR-18 | — | tok | alias | M1 |
| 23 | GR-23 | Baseline đầu = 78,7 + 0,77·cỡ | [EXACT] ±0,4 | txt | `\topskip` (AUD-04) | M3 |
| 24 | GR-24 | Chỉ fi/fl; tắt ff | [EXACT]/[HYPOTHESIS] cách tắt | fnt | Lua `process_input_buffer` + ZWNJ (ADR-07) | M1 |

### I.1.h Watchlist `WL-*` (26 mục `[OPEN]`) — mỗi mục có ADR mặc định

| STT | ID | Mục | Ưu tiên | Quyết định | ADR | Module | Milestone |
|---|---|---|---|---|---|---|---|
| 1 | WL-04 | Tiêu đề 2 dòng; chương ≥ 10 | N | neo đáy, dải cao +34,5/dòng | ADR-16 | hed | M3 |
| 2 | WL-05 | Màu/ảnh theo chương | T | một bộ màu, ảnh tham số | ADR-05 | hed | M3 |
| 3 | WL-07′ | Đáy vùng chữ B | **C** | 261,0 mm tham số | ADR-03 | pag | M2 |
| 4 | WL-08′ | Cấp x.y.z | T | `\subsection*` cùng TYP-SEC | ADR-18 | hed | M3 |
| 5 | WL-09′ | Display skip; ngắt công thức dài | N | hiệu chỉnh theo pitch CMP-19 | ADR-14 | mth | M4 |
| 6 | WL-14′ | Trang tiền truyện, i–ii | T | khung rỗng | ADR-19 | bak | M7 |
| 7 | WL-15′ | Danh sách lồng | T | STR-13 | ADR-18 | txt | M3 |
| 8 | WL-17′ | Chuỗi heading panel | T | hằng chuỗi, ghi đè được | ADR-18 | hed | M3 |
| 9 | WL-18′ | ffi/ffl | N | tắt như ff | ADR-07 | fnt | M1 |
| 10 | WL-19′ | COL-04 K100/RGB | N | RGB + cờ cmyk | ADR-06 | tok | M1 |
| 11 | WL-20 | Kích thước nhãn Explore | T | tự co, đệm 8,5 | ADR-17 | box | M5 |
| 12 | WL-21 | Neo ghi chú lề | N | đỉnh đoạn, đẩy khe 14,9 | ADR-11 | box | M5 |
| 13 | WL-22 | Hộp hẹp/rộng; ngắt trang | N | khoá `wide`, không `breakable` | ADR-09 | box | M5 |
| 14 | WL-23 | Ramp chấm dẫn | T | tuyến tính 6 bậc | ADR-17 | box | M5 |
| 15 | WL-24″ | Common errors/Summary | T | chưa dựng | ADR-19 | box | M7 |
| 16 | WL-25′ | Exercise 1B+, đáp án | N | chữ cái tăng theo mục | ADR-18 | exe | M6 |
| 17 | WL-26 | Caption có số | T | không caption (stub) | ADR-18 | fig | M4 |
| 18 | WL-27 | Backmatter | T | stub | ADR-19 | bak | M7 |
| 19 | WL-28 | Thay thế font | **C** | `fonts=free` + hiệu chuẩn | ADR-01 | fnt | M1 |
| 20 | WL-29 | Chiều cao panel Checklist | N | nội dung + 36,0 | ADR-12 | chk | M6 |
| 21 | WL-30 | Checklist > 1 trang | T | không hỗ trợ (lỗi rõ ràng) | ADR-12 | chk | M6 |
| 22 | WL-31 | PS + past-paper; số câu 2 chữ số | T | một marker/khe | ADR-18 | exe | M6 |
| 23 | WL-32 | Trang Cross-topic | N | khuôn Review, COL-21, 4 trang | ADR-15 | exe | M6/M7 |
| 24 | WL-33 | Opener ở trang chẵn | **C** | phương án duyệt (Phần V Q2) | ADR-04 | hed | M3 |
| 25 | WL-34 | TOC 2 chữ số, gập dòng | T | thụt cố định | ADR-17 | toc | M7 |
| 26 | WL-35 | Navy chẵn 153,3 / 154,0 | T | `\hdrdarkend` theo phần | ADR-13 | pag | M2 |

### I.1.i ID suy diễn của Blueprint (để truy vết 100% các bảng §6–§8 Pha 3B)

| STT | ID | Nội dung | Số mục | Module | Milestone / nghiệm thu |
|---|---|---|---|---|---|
| 1 | BK-01…BK-19 | Dữ liệu cấu trúc sách (§6): 19 khối từ Series introduction tới Index; 9 chương, 57 mục | 19 | toc, tst | M7 — dữ liệu mẫu `apm-demo` + test trang bắt đầu chẵn/lẻ |
| 2 | MD-01…MD-19 | Micro-details toán/chính tả/ligature (§7.1) | 19 | mth, fnt, txt, toc | M1 (MD-04,16), M4 (MD-01…03,05,12…14), M3 (MD-07…10), M7 (MD-17,18) |
| 3 | CAL-01…CAL-21 | 21 chuỗi hiệu chuẩn font (§7.2) | 21 | fnt, tst | M1 (±1,5%); lặp lại M7 |
| 4 | HR-01…HR-20 | Quy tắc ẩn/ngoại lệ (§8) | 20 | toàn bộ | gắn theo component: HR-01…03 M3; HR-07,20 M2; HR-08…11 M5; HR-12…17 M6; HR-18,19 M7 |
| 5 | CF-01…CF-16 | 16 xung đột đã gộp (§4.4 Pha 3A) | 16 | toàn bộ | ánh xạ ADR bên dưới; nghiệm thu bằng test của ADR |
| 6 | DEC-01…DEC-11 | 11 quyết định §4.0 Pha 3A | 11 | — | ánh xạ ADR (bảng I.2.b) |
| 7 | AUD-01…AUD-05 | Phát hiện mới ở đầu tài liệu | 5 | pag, mth, hed | M2/M3/M5 |

### I.1.j WL lịch sử (đã đóng hoặc đã thay bằng bản có dấu ′) — để truy vết đủ 100%

| STT | WL cũ | Số phận | Nay nằm ở |
|---|---|---|---|
| 1 | WL-01, WL-01′ | twoside/tab chẵn đã `RESOLVED`; "chương luôn mở lẻ" bị bác bỏ | GEO-01, GR-11, GR-21, WL-33 |
| 2 | WL-02 | header/footer `RESOLVED` | CMP-07 |
| 3 | WL-03, WL-03′ | tab: số trang, tâm 14,75 `RESOLVED` | CMP-04 |
| 4 | WL-06 | giới hạn phải panel `RESOLVED` (thông số riêng) | GEO-04 |
| 5 | WL-07 | lề/cột `RESOLVED` trừ đáy | GEO-06/07/08, WL-07′ |
| 6 | WL-08, WL-09, WL-14, WL-15, WL-17, WL-18, WL-19 | thay bằng bản ′ | WL-08′, 09′, 14′, 15′, 17′, 18′, 19′ |
| 7 | WL-10 | 6 loại hộp `RESOLVED` | CMP-11…16, WL-22, WL-24″ |
| 8 | WL-11, WL-25 | cấu trúc Exercise `RESOLVED` | CMP-17, WL-25′ |
| 9 | WL-12 | hình/caption | CMP-18, WL-26 |
| 10 | WL-13 | bộ đếm `RESOLVED` (reset [HYPOTHESIS]) | GR-12, ADR-22 |
| 11 | WL-24, WL-24′ | Cross-topic/Checklist/Review thấy | CMP-21/22, WL-24″, WL-32 |

**Kết quả quét ID:** COL 21 · GEO 19 · SPC 18 (gồm 12b) · STR 15 · IMG 5 · TYP 36 dòng · CMP 23 (không CMP-08, CMP-10) · GR 24 · WL 26 + 7 nhóm suy diễn. Không có ID mồ côi (mọi ID có module và milestone); không còn mâu thuẫn mở ngoài AUD-01 (đã chốt ở ADR-10).

---

## I.2 Hồ sơ Quyết định Kiến trúc (ADR)

### I.2.a Danh sách ADR

Khoá: **[AUTO-LOCKED]** chốt luôn · **[CẦN DUYỆT]** gom ở Phần V.

| STT | ADR | Vấn đề & tác động | Phương án mặc định | Khoá |
|---|---|---|---|---|
| 1 | ADR-01 | **Font** (WL-28, DEC-01): SSP/TNR MT Std/Tekton/Math Pi/MT-Extra/ZapfDingbats có thể không có giấy phép → ảnh hưởng mọi độ rộng chuỗi (CAL-*) và ngắt dòng | Khoá lớp `fonts=original\|free`. `free`: Source Sans 3 (đổi tên kiểu Semibold), TeX Gyre Termes (Times), STIX Two Math, font viết tay tự do cho TYP-HAND; Math Pi/MT-Extra → glyph STIX + TikZ; ZapfDingbats → TikZ circle. Điều chỉnh bằng `ScaleFeature`/`LetterSpace` đến khi 21 chuỗi CAL nằm trong ±1,5% | **[CẦN DUYỆT]** |
| 2 | ADR-02 | **Bleed** (DEC-02): tab/header/ảnh/rule tràn 3 mm | `bleed=true` mặc định; `false` → paper = trim, mọi phần tràn bị cắt (AUD-05) | [AUTO-LOCKED] |
| 3 | ADR-03 | **Đáy B** (WL-07′, DEC-03): 258,9 ≤ B < 263,1 | B = 261,0 mm (`\textheight` = 236,0 mm); tham số `\apmsettextbottom`; hiệu chỉnh ở M3 bằng so ngắt trang trang 2–7 | [AUTO-LOCKED] |
| 4 | ADR-04 | **Opener ở trang chẵn** (WL-33, DEC-04): chương 3, 5, 7, 9 mở ở trang chẵn; chưa có mẫu | 3 phương án (Phần V Q2); mặc định A: tab trái, trục chữ = **lề trái trang chẵn 16,0 mm**, dải/ảnh/panel giữ nguyên | **[CẦN DUYỆT]** |
| 5 | ADR-05 | **Ảnh/màu theo chương** (WL-04/05, DEC-05) | `\chapterimage{file}` bắt buộc cho mỗi chương; một bảng màu cho cả sách; ảnh thiếu → khung màu COL-02 + cảnh báo | [AUTO-LOCKED] |
| 6 | ADR-06 | **COL-04** (WL-19′, DEC-06) | `colormodel=rgb` (màn hình) hoặc `cmyk`; ảnh RGB; COL-04 → 0/0/0/100 khi `cmyk` | [AUTO-LOCKED] |
| 7 | ADR-07 | **Khoảng 5,67 bp = 2,0 mm** (DEC-07, SPC-05) và **ff** (GR-24, DEC-08, WL-18′) | Token `\apmgap=5.67bp`. Tắt ff/ffi/ffl bằng Lua: callback `process_input_buffer` chèn U+200C giữa "ff" (chỉ trong văn bản, bỏ qua tên lệnh/URL/verbatim); kiểm trên "Differentiation" | [AUTO-LOCKED] |
| 8 | ADR-08 | **Cơ chế furniture**: prompt gợi ý `fancyhdr`; Pha 3B chọn `eso-pic` | Một cơ chế duy nhất `eso-pic` (`\AddToShipoutPictureBG*`), vì header/tab/nền/rule là đối tượng tuyệt đối tràn bleed. Không nạp `fancyhdr` | [AUTO-LOCKED] |
| 9 | ADR-09 | **Hộp hẹp/rộng, ngắt trang** (WL-22, DEC-09) | khoá `wide` thủ công; mặc định hẹp; không `breakable` (gặp ngắt → lỗi rõ ràng) | [AUTO-LOCKED] |
| 10 | ADR-10 | **Lề & ghi chú** (AUD-01, AUD-03, WL-21): ghi chú luôn bên phải; `geometry` không biểu diễn được | Đặt trực tiếp `\oddsidemargin`, `\evensidemargin`, `\topmargin`, `\textwidth=394bp`, `\marginparwidth=103bp`, `\marginparsep=21.7bp`; `\@mparswitchfalse`; `marginnote` + `\marginnotevadjust`; không `sidenotes` | [AUTO-LOCKED] |
| 11 | ADR-11 | **Neo ghi chú** (WL-21, DEC-10) | Neo đỉnh đoạn liên quan; xếp chồng khe 14,9; tràn đáy → cảnh báo và đẩy lên | [AUTO-LOCKED] |
| 12 | ADR-12 | **Checklist** (WL-29/30, GEO-15 gương) | panel cao = nội dung + 36,0; một trang; vượt → lỗi; gương theo chẵn/lẻ | [AUTO-LOCKED] |
| 13 | ADR-13 | **Dải navy chẵn** (CF-09, WL-35) | `\apmsethdrdark{frontmatter=153.3mm,mainmatter=154mm}` | [AUTO-LOCKED] |
| 14 | ADR-14 | **Toán** (AUD-02, WL-09′): muskip, display skip | 1 mu = 1/18 em `\textfont2`; chọn `\medmuskip`, `\thickmuskip` sao cho khoảng giữa hộp glyph quanh "+ −" 2,7–3,2 bp và "=" 3,6–4,4 bp; display skip hiệu chỉnh theo pitch ≈ 17 / 20,6 / 19,8 | [AUTO-LOCKED] |
| 15 | ADR-15 | **Cross-topic** (WL-32, COL-21 [HYPOTHESIS]) | khuôn CMP-22, nhãn và rule COL-21, 4 trang/lần, sau chương 3, 6, 9 | [AUTO-LOCKED] |
| 16 | ADR-16 | **Tiêu đề chương dài** (WL-04, CMP-03) | Neo đáy dải (y 479,8 cố định), dải mở rộng lên +34,5 bp/dòng; tab giữ y cố định 133,5–142,5 mm | [AUTO-LOCKED] |
| 17 | ADR-17 | **Nhãn Explore/chấm dẫn/TOC 2 chữ số** (WL-20/23/34) | Nhãn Explore co theo chữ, đệm 8,5; ramp tuyến tính 6 bậc 0,2→1; TOC thụt cố định +14,0/+22,0 | [AUTO-LOCKED] |
| 18 | ADR-18 | **Nhóm WL phụ** (WL-08′, 15′, 17′, 25′, 26, 31) | `\subsection*` TYP-SEC; danh sách lồng dùng STR-13; hằng chuỗi heading; chữ cái bài tập tăng theo mục; caption no-op; một marker/khe | [AUTO-LOCKED] |
| 19 | ADR-19 | **Phạm vi tiền/hậu truyện** (WL-14′, 24″, 27, DEC-11) | chỉ khung `\frontmatter/\mainmatter/\backmatter`, TOC, stub; không dựng trang chưa có mẫu | **[CẦN DUYỆT]** |
| 20 | ADR-20 | **SPC-12b** (CF-12) | dùng 18,67 cho mọi hàng ý, chấp nhận +0,5 | [AUTO-LOCKED] |
| 21 | ADR-21 | **Ngoặc TOC-MATH** (CF-10) | ngoặc TNR cùng cỡ mọi nơi | [AUTO-LOCKED] |
| 22 | ADR-22 | **Bộ đếm reset** (GR-12) | `\counterwithin{apm@explore}{chapter}` v.v. | [AUTO-LOCKED] |
| 23 | ADR-23 | **API công khai** (tên macro/môi trường §II.3) | giữ đề xuất ở Phần II.3 | **[CẦN DUYỆT]** |

### I.2.b Ánh xạ DEC / CF → ADR

| STT | Nguồn | Nội dung | ADR |
|---|---|---|---|
| 1 | DEC-01 | font | ADR-01 |
| 2 | DEC-02 | bleed | ADR-02 |
| 3 | DEC-03 | B | ADR-03 |
| 4 | DEC-04 | opener chẵn | ADR-04 |
| 5 | DEC-05 | ảnh/màu theo chương | ADR-05 |
| 6 | DEC-06 | COL-04 | ADR-06 |
| 7 | DEC-07 | 5,67 bp | ADR-07 |
| 8 | DEC-08 | tắt ff | ADR-07 |
| 9 | DEC-09 | hộp rộng/hẹp | ADR-09 |
| 10 | DEC-10 | ghi chú lề | ADR-10, ADR-11 |
| 11 | DEC-11 | backmatter/tiền truyện | ADR-19 |
| 12 | CF-01, CF-02 | leading bài tập; tách TYP-BODY/BODYC/EX | token leading (M1) |
| 13 | CF-03 | công thức baseline | AUD-04 (`\topskip`) |
| 14 | CF-04 | đáy B | ADR-03 |
| 15 | CF-05 | Contents 354,3 vs 394,0 | GR-20 token riêng |
| 16 | CF-06, CF-07 | hai hồ sơ thụt; hai bullet | GR-16 |
| 17 | CF-08, CF-13, CF-15 | scope opener | STR-01, GR-5, GR-7 |
| 18 | CF-09 | 153,3 vs 154,0 | ADR-13 |
| 19 | CF-10 | ngoặc Symbol/TNR | ADR-21 |
| 20 | CF-11 | chương luôn mở lẻ | GR-21 |
| 21 | CF-12 | +0,5 bp nhãn chữ | ADR-20 |
| 22 | CF-14 | STR-11 hai kích thước | tách `\apmSTRelevenicon` / `\apmSTRelevenmarker` |
| 23 | CF-16 | running head theo phần | `\apm@runninghead` |

---

# PHẦN II: KIẾN TRÚC HỆ THỐNG, CÂY THƯ MỤC & ĐỒ THỊ PHỤ THUỘC

## II.1 Cây thư mục chuẩn & trách nhiệm đơn nhất (SRP)

```
alevelpm1/
├── alevelpm1.cls
├── sty/  apm-tokens.sty  apm-fonts.sty  apm-page.sty  apm-text.sty  apm-headings.sty
│         apm-math.sty    apm-figures.sty  apm-boxes.sty  apm-exercises.sty  apm-checklist.sty
│         apm-toc.sty     apm-backmatter.sty  apm-compat.sty
├── lua/  apm-noff.lua  apm-metrics.lua  apm-dumptokens.lua
├── assets/  chapter-placeholder.jpg  (icon vector nằm trong .sty bằng TikZ, không file ngoài)
├── tests/
│   ├── test-m1-tokens.tex … test-m7-integration.tex      (mỗi Milestone một file)
│   ├── apm-demo.tex                                       (tái tạo 3 phần mẫu: opener, nội dung, review+TOC)
│   ├── ref/spec.json                                      (SINH TỰ ĐỘNG từ apm-tokens, không gõ tay)
│   └── py/  measure_spans.py  measure_drawings.py  calibrate_fonts.py  pixel_diff.py  run_all.sh
├── .latexmkrc                                             (lualatex, halt-on-error, 2 lượt)
└── docs/  README.md  CHANGELOG.md  ADR.md
```

| STT | Tệp | Trách nhiệm đơn nhất (SRP) | ID phụ trách | Không được làm |
|---|---|---|---|---|
| 1 | `alevelpm1.cls` | tải `book[twoside,openany,10pt]`; khai báo option (II.3.d); `\PassOptionsToPackage`; nạp module đúng thứ tự (II.2); nạp `hyperref`/`bookmark` **cuối cùng** | GEO-01, GR-11, GR-21 | định nghĩa token, kích thước, hộp |
| 2 | `sty/apm-tokens.sty` | **SSOT**: màu COL-*, độ dài GEO/SPC/STR, bảng leading, công tắc, ánh xạ loại-khối→màu (GR-18), bảng CAL-*; hàm đổi toạ độ trim→paper | COL-*, GEO-*, SPC-*, STR-*, GR-2/3/5/18/20/22 | nạp font, vẽ |
| 3 | `sty/apm-fonts.sty` | `fontspec`, họ font `original`/`free`, lệnh `\apmTYP*`, ligature, gọi `apm-noff.lua`, `apm-metrics.lua` (CAL) | TYP-*, GR-6/15/24, WL-18′/28 | đặt lề, màu mới |
| 4 | `sty/apm-page.sty` | lề gương, `\textwidth`, `\topskip`, header/tab/nền qua `eso-pic`, TrimBox/BleedBox, `\apm@runninghead` | GEO-01/06…09, STR-02, CMP-04/07, TYP-TAB/HDR | tiêu đề chương, hộp |
| 5 | `sty/apm-text.sty` | leading thân, `\parskip`, `\hyphenpenalty`, ragged-right, `enumitem` nền, `microtype` cấu hình | SPC-05, GR-14/17/23, TYP-BODYC | tiêu đề, toán |
| 6 | `sty/apm-headings.sty` | `titlesec` cho mục; `\apmchapter` (opener trọn gói), `\chapterimage`, danh sách mục tiêu | CMP-01…06, 09, SPC-01…06, STR-01/03/04, IMG-01…05 | header/tab (thuộc page) |
| 7 | `sty/apm-math.sty` | `amsmath`, `mathtools`, `unicode-math`, mũ, muskip, display, `\apmterm`, mũi tên | CMP-19/19b/20, TYP-MATH-*, TYP-SUP, GEO-12, MD-* | hộp |
| 8 | `sty/apm-figures.sty` | khung hình TikZ, ký hiệu vuông góc, stub caption | CMP-18, STR-12, TYP-FIG/CAP | bố cục trang |
| 9 | `sty/apm-boxes.sty` | Prerequisite, Explore, Worked Example (+lời bình, chấm dẫn), Key Point, TIP/WEB LINK, icon, bộ đếm | CMP-11…16, STR-05…11, SPC-08/09 | exercise, TOC |
| 10 | `sty/apm-exercises.sty` | Exercise, Review, Cross-topic, marker, điểm, trích dẫn, rule lặp | CMP-17/22/23, GEO-11/13/14, SPC-07/12, STR-08/15 | checklist |
| 11 | `sty/apm-checklist.sty` | trang Checklist (nền, panel, bullet, bảng) | CMP-21, STR-13/14, GEO-15/16, SPC-10/11 | review |
| 12 | `sty/apm-toc.sty` | `titletoc` 5 loại mục, khối 125 mm, `\frontmatter`/`\mainmatter` đánh số | CMP-24, GEO-17…19, SPC-13…17, BK-* | tiêu đề chương |
| 13 | `sty/apm-backmatter.sty` | khung `\backmatter` (stub) | WL-14′/24″/27 | — |
| 14 | `sty/apm-compat.sty` | vá xung đột, font thay thế phụ, chế độ `proof`, cảnh báo thân thiện | rủi ro II.2.c | thêm tính năng |
| 15 | `tests/*` | kiểm thử từng tầng + tích hợp; spec.json sinh từ tokens | toàn bộ | sửa `sty/` |

**Nguyên tắc DAG:** mỗi module chỉ `\RequirePackage` module **đứng trước** nó trong II.2.a; không module nào đọc token chưa khai báo (kiểm bằng `\apm@require{token}` in lỗi rõ ràng).

## II.2 Ma trận Thứ tự Nạp & Phòng chống Xung đột

### II.2.a Thứ tự nạp (từ trên xuống; không vòng lặp)

| STT | Bước | Tệp / gói | Lý do vị trí | Option truyền trước (`\PassOptionsToPackage`) |
|---|---|---|---|---|
| 1 | 0 | `\LoadClass[twoside,openany,10pt]{book}` | nền chương/mục/`\frontmatter` | — |
| 2 | 1 | `xcolor` | màu phải có trước `tikz`, `tcolorbox`, `tabularray` | `table,hyperref` |
| 3 | 2 | **apm-tokens** | SSOT; mọi module sau đọc | — |
| 4 | 3 | `amsmath`, `mathtools` | **trước** `unicode-math` (sửa nhầm lẫn thứ tự ở Pha 3B §9.3) | `fleqn` (CMP-19: lệch trái, GEO-12) |
| 5 | 4 | `fontspec`, `unicode-math`, `luaotfload` | `fontspec` nạp trước `unicode-math` | `no-math` KHÔNG dùng; `math-style=ISO` tắt (biến TNR Italic) |
| 6 | 5 | **apm-fonts** (+ `lua/apm-noff.lua`, `apm-metrics.lua`) | sau khi `fontspec` sẵn sàng | — |
| 7 | 6 | `tikz` (+ `calc`, `positioning`, `arrows.meta`, `decorations.pathmorphing`, `patterns` không), `eso-pic` | furniture cần TikZ | — |
| 8 | 7 | **apm-page** | lề, header, tab (cần token+font+tikz) | — |
| 9 | 8 | `enumitem`, `microtype` | `microtype` sau `fontspec`, trước `tcolorbox` | `microtype`: `protrusion=false,expansion=false,tracking=false,kerning=true,spacing=false` |
| 10 | 9 | **apm-text** | leading, parskip, hyphen | — |
| 11 | 10 | `titlesec` (+ `titletoc` sau) | chỉ `\section*` cấp; **không** `\titleformat{\chapter}` (dùng `\apmchapter`) | `explicit` |
| 12 | 11 | **apm-headings** | opener cần tikz + page | — |
| 13 | 12 | **apm-math** | cần fonts + amsmath | — |
| 14 | 13 | **apm-figures** | TikZ | — |
| 15 | 14 | `tcolorbox` (`skins,most` rút gọn: chỉ `skins`, `breakable` KHÔNG nạp), `tabularray`, `multicol`, `marginnote` | hộp cần màu + toán + hình | `tcolorbox`: `skins` |
| 16 | 15 | **apm-boxes** | | — |
| 17 | 16 | **apm-exercises** | cần boxes (marker/icon) + enumitem | — |
| 18 | 17 | **apm-checklist** | cần exercises (bullet dùng chung icon STR) | — |
| 19 | 18 | `titletoc` | **không** `tocloft` | — |
| 20 | 19 | **apm-toc**, **apm-backmatter** | | — |
| 21 | 20 | `hyperref` → `bookmark` | **cuối cùng**; liên kết không màu (MD-11, WL-16 của P2) | `hidelinks,pdfusetitle,bookmarksnumbered,unicode` |
| 22 | 21 | **apm-compat** | vá sau cùng bằng `\AtBeginDocument` | — |

### II.2.b Hook và điểm neo

| STT | Hook | Dùng cho | Ghi chú |
|---|---|---|---|
| 1 | `\AddToHook{begindocument/before}` | kiểm token đủ, in bảng cấu hình ở `draft` | thay `\AtBeginDocument` |
| 2 | `eso-pic` `\AddToShipoutPictureBG*` (`\AddToHook{shipout/background}` tương đương) | header, tab, nền Checklist, rule Review lặp | cờ `\ifapm@furniture`, `\ifapm@checklistpage`, `\ifapm@reviewrule` |
| 3 | `\AddToHook{cmd/chapter/before}` | đặt `\apm@runninghead`, bật `\thispagestyle` tương đương (cờ opener) | opener ẩn header |
| 4 | `\AddToHook{cmd/frontmatter/after}`, `…/mainmatter/after` | `\pagenumbering{roman}` / `arabic`, `\hdrdarkend` theo phần | CMP-24 |
| 5 | Lua `process_input_buffer` | tắt ff (ADR-07) | tắt trong `verbatim`, URL |
| 6 | `\AddToHook{shipout/before}` | đếm trang cho test `draft` | không ảnh hưởng đầu ra |

### II.2.c Rủi ro xung đột (10 mục Pha 3B §9.4 mở rộng thành 14)

| STT | Rủi ro | Gói liên quan | Phòng ngừa | Kiểm ở |
|---|---|---|---|---|
| 1 | `titlesec` vs `\chapter` của `book` | titlesec | `\apmchapter` riêng; `\chapter` gọi `\apmchapter`; không `\titleformat{\chapter}` | M3 |
| 2 | `titlesec` + `titletoc` + `hyperref` bookmark | hyperref | hyperref cuối; `\texorpdfstring` cho tiêu đề toán | M7 |
| 3 | `tcolorbox` ngắt trang | tcolorbox | không `breakable` (ADR-09) | M5 |
| 4 | `marginnote` tràn đáy; **đổi bên theo chẵn/lẻ** | marginnote | `\@mparswitchfalse`, `\marginnotevadjust`, `\apmMaxNote` (AUD-01) | M2/M5 |
| 5 | `eso-pic` chạy mọi trang kể cả đệm | eso-pic | cờ furniture; trang đệm không được sinh (GR-21) | M2 |
| 6 | Phân số Checklist đổi pitch | amsmath | `\smash` trong khung 17,7 | M6 |
| 7 | Ligature ff trên font thay thế | luaotfload | ADR-07 + test "Differentiation", "affect", "coefficient" | M1 |
| 8 | Tab số lệch khi font thay thế | fontspec | `\makebox[0pt][c]` toạ độ tâm tuyệt đối 14,75 bp | M2 |
| 9 | `\parskip` toàn cục lan vào hộp | tcolorbox | `\parskip=0` trong hộp, 5,67 chỉ ở thân (ADR-07) | M5 |
| 10 | Header lẻ khác nhau chương/Contents | — | `\apm@runninghead` do `\chapter`/`\tableofcontents` gán | M7 |
| 11 | `amsmath` sau `unicode-math` | unicode-math | thứ tự II.2.a bước 3→4 | M1 |
| 12 | `microtype` thay đổi độ rộng dòng/chuỗi CAL | microtype | tắt protrusion/expansion/spacing | M1 |
| 13 | `enumitem` + `tabularray` cùng đổi `\item`/ô | tabularray | không đặt list trong ô; dùng `\parbox` | M5/M6 |
| 14 | Mất độ phân giải/pha màu khi `colormodel` đổi | xcolor | cờ `colormodel` đọc một lần ở tokens; ảnh CMYK/RGB tách | M1 |

## II.3 Namespace, Token Contract & Public API

### II.3.a Quy ước đặt tên

| STT | Đối tượng | Quy ước | Ví dụ |
|---|---|---|---|
| 1 | Lệnh nội bộ | `\apm@<module>@<tên>` | `\apm@page@drawhdr` |
| 2 | Độ dài token | `\apm<ID><tên>` (ID viết liền, không dấu gạch) | `\apmGEOsixinner` = 56.70bp; `\apmSPCfivegap` = 5.67bp |
| 3 | Màu | `COLnn` (1–1 với SCL) + bí danh `apm-<tên>` | `COL01` = `apm-teal`; `COL02` = `apm-navy`; `COL04` = `apm-ink` |
| 4 | Kiểu chữ | `\apmTYP<tên>` (đặt font + cỡ + leading + màu) | `\apmTYPbodyc` |
| 5 | Công tắc | `\ifapm@<tên>` | `\ifapm@bleed` |
| 6 | Khoá l3keys | `apm/<module>/<khoá>` | `apm/page/bleed` |
| 7 | Style TikZ / tcolorbox | `apm/<tên>` / `apm <tên>` | `apm/tab`, `apm worked` |
| 8 | Bộ đếm | `apm<loại>`; hiển thị `\theapm<loại>` | `apmexplore` (reset theo `chapter`) |
| 9 | Lua | bảng `apm.*` | `apm.noff`, `apm.metrics` |
| 10 | Cảnh báo/lỗi | `\PackageWarning{alevelpm1}`; mã `APM-Wnn` / `APM-Enn` | `APM-W03` ghi chú tràn đáy |

**Hợp đồng token:** (1) mọi con số của Pha 3A/3B chỉ xuất hiện **một lần** trong `apm-tokens.sty`; (2) module khác dùng `\apm<ID>…` hoặc `COLnn`, cấm số trần (kiểm bằng `grep` ở M7); (3) `apm-dumptokens.lua` xuất `tests/ref/spec.json` để Python test so với PDF — không gõ lại số.

### II.3.b Public API (cho tác giả; ADR-23)

| STT | Nhóm | Lệnh / môi trường | Ghi chú |
|---|---|---|---|
| 1 | Thiết lập | `\apmsetup{bleed=…,textbottom=261mm,hdrdark={frontmatter=153.3mm,mainmatter=154mm},chapterimage=…}` | l3keys |
| 2 | Chương | `\chapter{Tên}` + `\chapterimage{file}` + env `apmobjectives` (6 `\item`) | opener; heading panel mặc định cố định, ghi đè được |
| 3 | Mục | `\section{}`, `\section*{}`, `\subsection*{}` | CMP-09 |
| 4 | Hộp | env `apmprereq`, `apmexplore[wide]`, `apmworked[wide]`, `apmkeypoint`; lệnh `\apmtip{}`, `\apmweblink{}` | đếm tự động |
| 5 | Lời giải | `\apmsolrow{toán}{lời bình}`, `\apmsolline{toán}`, `\apmeqlabel{1}` | trong `apmworked` |
| 6 | Bài tập | env `apmexercise{1A}` (`\item`), `apmparts[cols=3]` (ý a–f), `\apmmark{4}`, `\apmcite{…}`, `\apmmarker{ps}` / `\apmmarker{past}` | hồ sơ `ex` |
| 7 | Cuối chương | env `apmreview`, `apmcrosstopic`, `apmchecklist`, `\apmchecktable{…}` | hồ sơ `review` |
| 8 | Toán | `\apmterm{}`, `\apmdisplay`, `\apmarrows`, `\apmfrac` (phân số Checklist) | không `\tag` |
| 9 | Hình | env `apmfigure`, `\apmrightangle` | TikZ |
| 10 | Mục lục | `\tableofcontents`, `\apmaddtoc{type}{text}` (cho mục không số, Cross-topic) | CMP-24 |
| 11 | Phần | `\frontmatter`, `\mainmatter`, `\backmatter` | GR-21 |

### II.3.c Phạm vi API — điều khoản bất biến

Tên trong bảng II.3.b là **hợp đồng giữa các Milestone** (Interface Snapshot). Đổi tên sau M1 cần ADR mới.

### II.3.d Tuỳ chọn lớp

| STT | Option | Giá trị | Mặc định | Tác động |
|---|---|---|---|---|
| 1 | `bleed` / `nobleed` | — | `bleed` | ADR-02 |
| 2 | `print` / `screen` | — | `screen` | `print`: `colormodel=cmyk`, bleed bật; `screen`: RGB, liên kết không màu |
| 3 | `fonts` | `original` / `free` | `free` | ADR-01 |
| 4 | `proof` | — | tắt | trim-only, dấu cắt không có; dùng so pixel |
| 5 | `draft` | — | tắt | overlay lưới cột/baseline, in cảnh báo màu, đánh dấu overfull |
| 6 | `debuggrid` | — | tắt | lưới 5 bp, trục 20,0/16,0 mm |
| 7 | `answers` | — | **reserved** | cho backmatter sau (WL-27), hiện no-op có cảnh báo |

---

# PHẦN III: LỘ TRÌNH THI CÔNG CUỐN CHIẾU THEO MILESTONE

**Tổng quan 7 Milestone** (mỗi Milestone có điểm cắt an toàn **a/b** nếu mã vượt ~600 dòng — không bao giờ viết "tương tự").

| STT | Milestone | Nội dung | File chính | Phụ thuộc |
|---|---|---|---|---|
| 1 | **M1** | Khung class + options + Design Tokens + Font + Lua | `alevelpm1.cls`, `apm-tokens`, `apm-fonts`, `apm-compat`(khung) | — |
| 2 | **M2** | Khổ trang, lề gương, lưới, header/tab/nền (page furniture) | `apm-page` | M1 |
| 3 | **M3** | Văn xuôi, mục, **trang mở chương** | `apm-text`, `apm-headings` | M1, M2 |
| 4 | **M4** | Toán, công thức, hình vẽ, thuật ngữ | `apm-math`, `apm-figures` | M1–M3 |
| 5 | **M5** | Hệ thống hộp: Prerequisite, Explore, Worked Example, Key Point, TIP/WEB LINK + bộ đếm | `apm-boxes` | M1–M4 |
| 6 | **M6** | Bài tập, Review, Cross-topic, marker, **Checklist** | `apm-exercises`, `apm-checklist` | M1–M5 |
| 7 | **M7** | **Mục lục**, tiền/hậu truyện, vá xung đột, tích hợp & so hình toàn bộ | `apm-toc`, `apm-backmatter`, `apm-compat` | M1–M6 |

---

## M1 — Khung Class, Options, Design Tokens & Font

### M1.1 Phạm vi & Sản phẩm bàn giao

| STT | Tệp | Việc |
|---|---|---|
| 1 | `alevelpm1.cls` | `\LoadClass[twoside,openany,10pt]{book}`; khai báo option II.3.d (l3keys); `\PassOptionsToPackage`; nạp module theo II.2.a (các module chưa có = tệp rỗng có `\ProvidesPackage`); `hyperref`/`bookmark` cuối |
| 2 | `sty/apm-tokens.sty` | toàn bộ `COL-*`, độ dài GEO/SPC/STR, bảng leading, công tắc, ánh xạ GR-18, `\apm@require` |
| 3 | `sty/apm-fonts.sty` | họ font `original`/`free`, `\apmTYP*` (36 dòng I.1.e), ligature, gọi Lua |
| 4 | `sty/apm-compat.sty` | khung rỗng + cảnh báo `APM-Wnn` |
| 5 | `lua/apm-noff.lua`, `apm-metrics.lua`, `apm-dumptokens.lua` | tắt ff; đo chuỗi CAL; xuất `spec.json` |
| 6 | `tests/test-m1-tokens.tex`, `tests/py/calibrate_fonts.py`, `tests/ref/spec.json` | nghiệm thu |

ID hoàn thiện: COL-01…21 (COL-06 chỉ ghi chú), mọi **khai báo** GEO/SPC/STR (hiện thực hoá ở Mx), TYP-* (định nghĩa), GR-1, 2, 5, 6, 15, 18, 20, 22, 24; MD-04, MD-16; CAL-01…21; WL-18′, 19′, 28; ADR-01, 06, 07, 08.

### M1.2 Điều kiện tiên quyết

| STT | Điều kiện | Ghi chú |
|---|---|---|
| 1 | TeX Live ≥ 2023, `lualatex`, `luaotfload` ≥ 3.2x | kiểm bằng `\apm@checkengine` (lỗi `APM-E00` nếu không phải LuaTeX) |
| 2 | Quyết định Phần V Q1 (font) | mặc định `fonts=free` nếu chưa trả lời |
| 3 | Không có Milestone trước | — |

### M1.3 Đặc tả kỹ thuật chi tiết (Implementation Checklist)

**(a) Màu** — `\definecolor{COLnn}{HTML}{…}`:

| STT | ID | HEX | ID | HEX | ID | HEX |
|---|---|---|---|---|---|---|
| 1 | COL01 | 187893 | COL08 | 00AEEF | COL15 | AF006E |
| 2 | COL02 | 001722 | COL09 | FED9B5 | COL16 | DDA7C2 |
| 3 | COL03 | FFFFFF | COL10 | 40AD49 | COL17 | D7182A |
| 4 | COL04 | 231F20 (RGB) / 0-0-0-100 (cmyk) | COL11 | F4A227 | COL18 | EB1E3C |
| 5 | COL05 | α = 0,84 (số, không màu) | COL12 | 743381 | COL19 | 6695AC |
| 6 | COL07 | 00B8CE | COL13 | F15A29 | COL20 | E3EDEF |
| 7 | — | — | COL14 | FDDCC9 | COL21 | F47B20 |

Bí danh: `apm-teal=COL01`, `apm-navy=COL02`, `apm-ink=COL04`, `apm-cyan=COL07`, `apm-cyanlight=COL08`, `apm-peach=COL09`, `apm-green=COL10`, `apm-amber=COL11`, `apm-purple=COL12`, `apm-red=COL13`, `apm-magenta=COL15`, `apm-orange=COL21`, `apm-steel=COL19`. COL14/16/20: hex trực tiếp, cấm `!20!white`.

**(b) Độ dài (bp) — bảng token trọng yếu** (các dòng còn lại của Pha 3A §1.3, §1.4, §2.3 chuyển 1-1 theo quy ước II.3.a):

| STT | Token | Giá trị | ID |
|---|---|---|---|
| 1 | `\apmGEOonebleed` | 8.504bp (3 mm) | GEO-01 |
| 2 | `\apmGEOonetrimW` / `trimH` | 620.787bp / 782.362bp | GEO-01 |
| 3 | `\apmGEOsixinner` / `outer` / `full` | 56.70 / 45.40 / 518.7 | GEO-06 |
| 4 | `\apmGEOseventop` | 70.866bp (25 mm) | GEO-07 |
| 5 | `\apmGEOsevenB` | 739.84bp (261,0 mm) tham số | GEO-07, ADR-03 |
| 6 | `\apmGEOsevenasc` / `slope` | 70.196bp / 0.77 | GEO-07, GR-23 |
| 7 | `\apmGEOeightmain` / `note` / `gap` | 394.0 / 103.0 / 21.7 | GEO-08 |
| 8 | `\apmGEOninehdr` / `hdrbase` | 39.0 / 27.8 | GEO-09 |
| 9 | `\apmGEOninedarkF` / `darkM` | 434.6bp (153,3 mm) / 436.5bp (154,0 mm) từ trim trái | GEO-09, CF-09 |
| 10 | `\apmGEOeleven{num,txt,sub}` | 28.0 / 43.0 / 58.5 | GEO-11 |
| 11 | `\apmGEOthirteen{num,txt,first,hang}` | 28.1 / 45.3 / 60.3 / 61.5 | GEO-13 |
| 12 | `\apmGEOseventeen` | 354.33bp | GEO-17 |
| 13 | `\apmSPCfivegap` | 5.67bp | SPC-05, ADR-07 |
| 14 | `\apmSTRtabW` / `tabH` | 34.0 / 25.5 | STR-02 |
| 15 | `\apmSTRtabY` | 378.4bp (trim; = 133,5 mm) | STR-02 |
| 16 | `\apmSTRtabcx` | 14.75bp từ mép ngoài trim | CMP-04 |

**(c) Leading (bảng duy nhất):** `bodyc` 15.0 · `body` 13.5 · `ex` 13.0 · `note` 13.0 · `ck` pitch 17.7 · `toc2` 17.667 · `toc1` 30.18.

**(d) Font** — `fonts=original`: SSP (Bold, Semibold, Regular), TNR MT Std (R/I/B/BI), Tekton Pro, Symbol, Math Pi LT Std, MT-Extra, ZapfDingbats. `fonts=free`: Source Sans 3 (ánh xạ `Semibold`), TeX Gyre Termes (R/I/B/BI), STIX Two Math, font viết tay tự do (Phần V Q1), mũi tên/bullet bằng TikZ. Mọi `\apmTYP*` cố định cỡ **bằng `bp`** (`\fontsize{10bp}{13.5bp}`).

**(e) Ligature:** `Ligatures=Common` rồi `apm-noff.lua`: callback `process_input_buffer` thay "ff"→"f"+U+200C (cả ffi/ffl), bỏ qua trong `verbatim`, `\url`, tên lệnh, bookmark; fi/fl giữ ghép.

**(f) Metric:** `\apmmetric{CAL-nn}` in chuỗi tại font/cỡ chuẩn; `apm-metrics.lua` ghi độ rộng; dung sai ±1,5% (`ScaleFeature`, `LetterSpace`).

**(g) Option:** `bleed|nobleed`, `print|screen`, `fonts=…`, `proof`, `draft`, `debuggrid`, `answers`(reserved); xung đột (`bleed`+`nobleed`) → `APM-E01`.

**(h) SSOT:** `\apm@require{token}`; `apm-dumptokens.lua` → `tests/ref/spec.json`.

### M1.4 Cạm bẫy & phòng thủ

| STT | Cạm bẫy | Phòng thủ |
|---|---|---|
| 1 | `unicode-math` trước `amsmath` gây cảnh báo `\mathrm` | thứ tự II.2.a bước 3→4 |
| 2 | Source Sans 3 đặt tên "Semibold" khác SSP cũ | `UprightFont=*-Semibold` trong `\newfontfamily`; test CAL-01 |
| 3 | `microtype` đổi độ rộng chuỗi CAL | tắt protrusion/expansion/spacing |
| 4 | bp ≠ pt (0,99626) | cấm đơn vị `pt` trong tokens (grep) |
| 5 | Lua thay "ff" phá URL, tên file | bộ lọc token hoá; test URL "www.underground mathematics.org" |
| 6 | `colormodel=cmyk` đổi COL-04 nhưng ảnh vẫn RGB | tách cờ ảnh |
| 7 | `\fontsize` không có `\selectfont` | macro `\apmTYP*` luôn kết thúc `\selectfont` |

### M1.5 Bộ kiểm thử

File: `tests/test-m1-tokens.tex` (1 trang A: 21 ô màu có nhãn; 1 trang B: 21 chuỗi CAL; 1 trang C: ligature + option).

| STT | Ca biên | Kết quả mong đợi |
|---|---|---|
| 1 | `fonts=free`: 21 chuỗi CAL-01…21 | `calibrate_fonts.py` in bảng sai lệch; **mọi dòng ≤ ±1,5%** (nếu không: tăng `LetterSpace` tới khi đạt) |
| 2 | ff: "Differentiation affect coefficient office baffle ffl" + "Definition Reflections" | `pdftotext` không chứa U+FB00/FB03/FB04; "fi", "fl" có glyph ghép (advance ký tự thứ hai ≈ 0–0,3 bp qua `measure_spans.py`) |
| 3 | `\documentclass[bleed,nobleed]` và `[print,screen]` | lỗi `APM-E01`, `APM-E02` rõ ràng; không crash |
| 4 | Gọi `\apm@require{GEO99nothing}` | `APM-E03` kèm tên token |
| 5 | 21 ô màu → render → lấy pixel | mỗi ô khớp hex ±1; COL04 khớp ở cả `screen` và `print` (đổi kênh) |
| 6 | URL + dòng có "ff" trong `\texttt` | không chèn U+200C |

Log mong đợi: **0 errors, 0 overfull, ≤ 2 warnings** (chỉ `APM-W…` thông tin); không có "Font shape … not available"; không "Package unicode-math Warning".

### M1.6 Interface Snapshot (giữ nguyên sang M2+)

Tên token `\apm<ID>…`, màu `COLnn`/`apm-*`, `\apmTYP*` (36), bảng option, `\apm@require`, `\apmsetup`, `\apmmetric`, mã `APM-Wnn/Enn`, cờ `\ifapm@bleed`, `\ifapm@print`, thứ tự nạp II.2.a.

### M1.7 Lệnh kích hoạt

```
VAI TRÒ: Senior LaTeX engineer. NHIỆM VỤ: thi công MILESTONE M1 theo "Master Implementation Blueprint" (Phần II.1–II.3, III-M1, phụ lục ADR).
ĐẦU VÀO: Blueprint Pha 3A/3B + bảng token M1.3 (a)–(h). KHÔNG sửa ngoài: alevelpm1.cls, sty/apm-tokens.sty, sty/apm-fonts.sty, sty/apm-compat.sty (khung), lua/*.lua, tests/test-m1-tokens.tex, tests/py/calibrate_fonts.py.
YÊU CẦU: (1) xuất ĐẦY ĐỦ từng tệp, không rút gọn, không "tương tự"; (2) mọi số chỉ khai báo một lần trong apm-tokens; (3) đơn vị bp; (4) hỗ trợ fonts=original|free; (5) kèm lệnh biên dịch và bảng kết quả CAL kỳ vọng; (6) kết thúc bằng Interface Snapshot M1. Engine LuaLaTeX. Dừng sau M1.
```

---

## M2 — Khổ trang, Lề gương, Hệ lưới & Header/Tab

### M2.1 Phạm vi & Sản phẩm bàn giao

| STT | Tệp | Việc |
|---|---|---|
| 1 | `sty/apm-page.sty` | giấy, TrimBox/BleedBox, lề, `\topskip`, header, tab, hook nền, `\apm@runninghead`, `\apmsethdrdark`, `\apmsettextbottom` |
| 2 | `tests/test-m2-page.tex`, `tests/py/measure_drawings.py` | nghiệm thu |

ID: GEO-01, 06, 07, 08, 09, 10(khai báo), STR-02, IMG-03, CMP-04, CMP-07, TYP-TAB, TYP-HDR, GR-3, GR-11, WL-07′, WL-35, AUD-01, AUD-03, AUD-05, ADR-02, 03, 10, 13, HR-07, HR-20.

### M2.2 Điều kiện tiên quyết

M1 pass (token GEO/STR/COL, `\apmTYPtab`, `\apmTYPhdr`, `\apm@require`, `\ifapm@bleed`). ADR-03 đã khoá tự động (B = 261,0 mm).

### M2.3 Đặc tả kỹ thuật chi tiết

| STT | Hạng mục | Thông số / hành vi |
|---|---|---|
| 1 | Giấy | `bleed`: 225 × 282 mm; `nobleed`: 219 × 276 mm. `\hoffset=\voffset=-1in`; `\topmargin=\headheight=\headsep=0` (gốc tuyệt đối góc giấy). `geometry` chỉ `paperwidth/height`, driver luatex |
| 2 | Hộp PDF | `\pdfvariable pageattr` ghi `/TrimBox [8.504 8.504 629.291 790.866]` và `/BleedBox` = MediaBox khi bleed (kiểm bằng `pdfinfo -box`) |
| 3 | Lề gương | `\oddsidemargin = \apmGEOonebleed + 56.70bp`; `\evensidemargin = \apmGEOonebleed + 45.40bp` (khi bleed); `\textwidth = 394.0bp`; `\marginparwidth = 103.0bp`; `\marginparsep = 21.7bp`; `\@mparswitchfalse` (AUD-01) |
| 4 | Đỉnh/đáy | `\textheight = B − 25,0 mm` (261,0 → 236,0 mm); `\topskip` = 0,77·cỡ − 0,67 bp (đặt ở M3 cho từng phần tử đầu trang) |
| 5 | Toạ độ vẽ | macro `\apmat{x}{y}` đổi trim→giấy: x_giấy = x_trim + bleed |
| 6 | Header | dải cao 39,0 bp từ đỉnh trim lên tới đỉnh bleed (đáy 47,5 bp PDF); không đường kẻ; **không footer** (HR-07) |
| 7 | Header chẵn | COL02 từ mép trái giấy → `\hdrdarkend` (434,6 / 436,5 bp trim); phần còn lại COL01 tới mép phải; chữ TYP-HDR trắng **căn trái x = 45,40 bp trim** (trim 45,4 = PDF 53,9), baseline 27,8 bp trim; nội dung "Cambridge International AS & A Level Mathematics: Pure Mathematics 1" |
| 8 | Header lẻ | COL01 toàn dải; chữ **căn phải kết thúc x = 575,4 bp trim**; nội dung `\apm@runninghead` |
| 9 | Tab | hình chữ nhật COL01: lẻ x 603,8 → 637,8 PDF (khi bleed), chẵn 0 → 34,0 PDF; y 133,5 → 142,5 mm trim (378,4 → 403,9 bp trim); 25,5 bp trong trim |
| 10 | Số trong tab | TYP-TAB 8,5 bp trắng; **tâm nhóm chữ = 14,75 bp từ mép ngoài trim** (lẻ: mép phải; chẵn: mép trái); baseline +16,0 bp dưới đỉnh tab; `\makebox[0pt][c]`; arabic và La Mã đều dùng `\thepage` |
| 11 | Hook | một cờ `\ifapm@furniture`; ẩn header trên opener (`\apm@opener=1`), **tab vẫn hiện** |
| 12 | Cột ghi chú | luôn bên phải cột chính (AUD-01); toạ độ trang chẵn: chính 45,4→439,4, ghi chú 461,1→564,1 (trim) |
| 13 | Số trang | `\pagenumbering` do `\frontmatter/\mainmatter`; không in số ở chân |
| 14 | `nobleed` | mọi hình tràn bị cắt tại trim; toạ độ không đổi |

### M2.4 Cạm bẫy

| STT | Cạm bẫy | Phòng thủ |
|---|---|---|
| 1 | pt vs bp khi đặt `\oddsidemargin` | mọi hằng số `bp`; test đo ≤ 0,3 bp |
| 2 | `twoside` đổi bên marginpar | `\@mparswitchfalse`, test hai trang liên tiếp |
| 3 | `\hoffset` quên `-1in` → lệch 72,27 pt | test pixel đỉnh header |
| 4 | Tab bị chồng bởi header (z-order) | vẽ nền → header → tab → nội dung |
| 5 | Trang cuối lẻ không đóng header | `\AddToShipoutPictureBG*` chạy mọi trang xuất |
| 6 | La Mã/arabic lệch tâm | tâm tính từ cạnh trim, không từ tab |

### M2.5 Bộ kiểm thử

File `tests/test-m2-page.tex`: 12 trang `\lipsum`-style giả lập + `\apmsetup{runninghead=…}`.

| STT | Ca biên | Kết quả mong đợi |
|---|---|---|
| 1 | Trang liên tiếp 1–6, rồi `\frontmatter` i–v, `\mainmatter` 1…, trang 100 và 286 | tab đúng chẵn/lẻ; tâm chữ số 14,75 ± 0,3 bp cho "1", "30", "100", "iii", "iv" |
| 2 | Đo gương (`measure_drawings.py`): lề trái chữ lẻ 56,7 / chẵn 45,4; ghi chú lẻ 472,4–575,4 / chẵn 461,1–564,1 | ±0,3 bp (AUD-01 kiểm bằng marginnote giả) |
| 3 | `runninghead` rất dài (80 ký tự) + `\hdrdark` đổi frontmatter/mainmatter | không gập dòng, cảnh báo `APM-W05`; dải navy kết thúc 434,6 vs 436,5 |
| 4 | `nobleed` | `pdfinfo -box`: Media=Trim=219×276 mm; không rect ngoài trim |
| 5 | Không footer: `get_text('words')` dưới y = 750 bp trống | đạt |

Log: 0 errors, 0 overfull, warning duy nhất `APM-W05`.

### M2.6 Interface Snapshot

`\apmat`, `\apmsetup{bleed,textbottom,hdrdark,runninghead}`, `\apm@runninghead`, `\ifapm@furniture`, `\apm@opener`, `\apmsettextbottom`, `\apmsethdrdark`, token lề, `\apmtab` (nội bộ), `\apm@pagecentre`.

### M2.7 Lệnh kích hoạt

```
NHIỆM VỤ: thi công M2 theo Blueprint (III-M2, ADR-02/03/10/13, AUD-01/03/05). ĐẦU VÀO: sty/apm-tokens.sty, apm-fonts.sty, alevelpm1.cls (M1) — KHÔNG sửa ngoài sty/apm-page.sty, tests/test-m2-page.tex, tests/py/measure_drawings.py (chỉ được thêm dòng \RequirePackage trong .cls nếu thiếu).
YÊU CẦU: xuất đầy đủ code + test; đặt lề bằng \oddsidemargin/\evensidemargin (không geometry cho lề); ghi chú luôn bên phải; header/tab bằng eso-pic; tâm chữ số tab 14,75 bp từ mép ngoài trim; kèm bảng đo kỳ vọng M2.5. Dừng sau M2, in Interface Snapshot.
```

---

## M3 — Văn xuôi, Mục & Trang mở chương

### M3.1 Phạm vi & Sản phẩm bàn giao

| STT | Tệp | Việc |
|---|---|---|
| 1 | `sty/apm-text.sty` | leading, `\parskip`, hyphen, ragged-right, `microtype`, list nền |
| 2 | `sty/apm-headings.sty` | `\apmchapter`/`\chapter`, `\chapterimage`, `apmobjectives`, `\section` (titlesec) |
| 3 | `tests/test-m3-opener.tex`, `tests/py/pixel_diff.py` | nghiệm thu |

ID: CMP-01, 02, 03, 05, 06, 09; SPC-01…06; STR-01, 03, 04; IMG-01…05; COL-05; GEO-02…05; TYP-CHNUM, CHTITLE, LOHEAD, BODY, BODYC, SEC, BULLET; GR-4, 7, 8, 10, 14, 16(phần), 17(phần), 23; WL-04, 05, 08′, 15′, 17′; ADR-04, 05, 16, 18; HR-01…03; MD-07…10; AUD-04.

### M3.2 Tiên quyết

M2 pass (`\apmat`, `\apm@opener`, tab/header). Phần V Q2 (opener trang chẵn). Ảnh nền thử `assets/chapter-placeholder.jpg` (2659 × 3332 px).

### M3.3 Đặc tả kỹ thuật chi tiết

| STT | Hạng mục | Thông số / hành vi |
|---|---|---|
| 1 | Văn xuôi | `\apmTYPbodyc` 10/15,0; `\parindent=0`; `\parskip=5.67bp` **chỉ** trong thân (`\apmbody`); ragged-right; `\hyphenpenalty=\exhyphenpenalty=10000` |
| 2 | Quy tắc đầu trang | `\topskip` = 0,77·cỡ − 0,67 bp cho phần tử đầu (cỡ 10 → 7,03; 13 → 9,34); sai ≤ 0,5 bp (GR-23) |
| 3 | `\section` | TYP-SEC 13 COL-01, `N.M` + **2 dấu cách**, không thụt; khoảng sau 16,4 (16,0 giữa trang); khoảng trước 24,0 (sau hộp Prerequisite) / 26,0 (sau rule Exercise) — tham số `before=` tuỳ ngữ cảnh; bản `\section*` cùng kiểu |
| 4 | `\subsection*` | = TYP-SEC (ADR-18) |
| 5 | Opener — lớp vẽ | z-order: IMG-01 (phủ MediaBox) → dải COL02 (y 378,4–479,8 trim, tràn bleed) → phủ trắng α 0,84 (y 479,8–652,0, tràn ngang) → tab (từ M2) → chữ |
| 6 | Opener — chữ | trục trái x = 56,70 bp (lẻ); "Chapter␣␣N" TYP-CHNUM (COL01) baseline **49,5** dưới đỉnh dải; tiêu đề TYP-CHTITLE (COL03) baseline **+34,5** tiếp; tiêu đề cách đáy dải 17,4; không padding |
| 7 | Panel | heading TYP-LOHEAD "In this chapter you will learn how to:" baseline đỉnh panel + 22,3; mục 1 cách heading 19,5; pitch mục 14,9 (13,5 + 1,4); mục cuối → đáy panel 15,3; giới hạn phải 475,5 bp trim |
| 8 | Bullet | ô vuông 5,5 × 5,5 COL01, mép trái cách trục 1,3, đáy cách baseline +0,4 xuống, ô → chữ 7,2; hang 14,0; chữ ở 70,70 bp |
| 9 | Nội dung | mục cuối kết thúc dấu chấm; không gạch nối; en-GB |
| 10 | `\chapter` | tăng bộ đếm; xả `\clearpage` (không `\cleardoublepage`); đặt `\apm@opener=1`, `\apm@runninghead`="Chapter N: Tên" cho các trang sau; `\addcontentsline` |
| 11 | Chương dài | tiêu đề 2 dòng: đáy dải y = 479,8 cố định; dải cao thêm 34,5 / dòng, mọc lên (ADR-16); tab y cố định |
| 12 | Chương ≥ 10 | nhãn "Chapter 10" (không đệm số 0) |
| 13 | Opener ở trang chẵn | theo Phần V Q2 (mặc định A) |
| 14 | `\chapterimage` thiếu | khung COL02 + `APM-W06` |

### M3.4 Cạm bẫy

| STT | Cạm bẫy | Phòng thủ |
|---|---|---|
| 1 | `\chapter` của `book` gọi `\cleardoublepage` | định nghĩa lại hoàn toàn `\chapter` (không `\titleformat`) |
| 2 | Hộp ảnh CMYK/RGB và độ phân giải | `\includegraphics[width=\apmpaperwidth,height=\apmpaperheight]`; test pixel |
| 3 | Phủ trắng α bị cộng dồn với ảnh phía trên khi dùng nhóm trong suốt sai | `\pgfsetfillopacity` trong `scope` riêng |
| 4 | Mục tiêu dài > 3 dòng | cảnh báo `APM-W07` |
| 5 | Baseline đầu trang lệch do `\topskip` bị TeX bỏ nếu glue lớn hơn | đo ở test; dùng `\vbox to … ` không; chỉ chỉnh `\topskip` |
| 6 | Tiêu đề mục ở cuối trang mồ côi | `\needspace` 4 dòng |

### M3.5 Bộ kiểm thử

File `tests/test-m3-opener.tex`: (A) Chapter 1 "Quadratics" + 6 mục tiêu mẫu; (B) trang nội dung 1.1; (C) các biến thể bên dưới.

| STT | Ca biên | Kết quả mong đợi |
|---|---|---|
| 1 | Tái tạo trang 1 với ảnh placeholder | `pixel_diff.py` vùng ngoài ảnh: baseline 49,5/84,0; dải 101,4 bp; panel y 479,8–652,0 ±0,3; bullet 5,5; tab ✔ |
| 2 | Tiêu đề 2 dòng ("A very long chapter title that must wrap") và "Chapter 10" | dải cao 135,9 bp; đáy 479,8 giữ; panel không dịch; nhãn không đệm |
| 3 | Chương mở ở trang chẵn (3, 5) theo Q2 | tab trái, không header, trục chữ đúng phương án duyệt |
| 4 | Mục tiêu 3 dòng + mục cuối dấu chấm | không gạch nối cuối dòng (0/N), `APM-W07` không nổ |
| 5 | Section ở đỉnh trang và giữa trang | baseline đầu 89,1 ±0,5 PDF; khoảng 16,4 / 24,0 / 26,0 |

Log: 0 errors, 0 overfull; warning `APM-W06` chỉ khi cố ý thiếu ảnh.

### M3.6 Interface Snapshot

`\chapter`, `\chapterimage`, `apmobjectives`, `\section[*]`, `\apmbody`, `\apmchapterstyle` (nội bộ), `\apm@opener`, token SPC-01…06, `\apmsetup{objectiveshead=…}`.

### M3.7 Lệnh kích hoạt

```
NHIỆM VỤ: thi công M3 theo Blueprint (III-M3, ADR-04/05/16/18, AUD-04). ĐẦU VÀO: toàn bộ tệp M1+M2 (đã pass). CHỈ SỬA/TẠO: sty/apm-text.sty, sty/apm-headings.sty, tests/test-m3-opener.tex, tests/py/pixel_diff.py.
YÊU CẦU: xuất đủ code + test; \chapter tự định nghĩa, dùng \clearpage; opener theo phương án Q2 đã duyệt (ghi rõ phương án); \topskip theo GR-23; mọi số lấy từ token. Dừng sau M3 với Interface Snapshot.
```

---

## M4 — Toán, Công thức & Hình vẽ

### M4.1 Phạm vi & Sản phẩm bàn giao

| STT | Tệp | Việc |
|---|---|---|
| 1 | `sty/apm-math.sty` | font toán, mũ, muskip, display (`fleqn`), `\apmterm`, `\apmdisplay`, `\apmarrows`, `\apmfrac` |
| 2 | `sty/apm-figures.sty` | `apmfigure`, `\apmrightangle`, stub caption |
| 3 | `tests/test-m4-math.tex` | nghiệm thu |

ID: CMP-18, 19, 19b, 20; TYP-MATH-I, MATH-OP, SUP, FIG, TERM, CAP, MATH(display); STR-12; GEO-12; GR-13; MD-01…03, 05, 06, 11…15; WL-09′, WL-26; ADR-14; COL-13 (thuật ngữ).

### M4.2 Tiên quyết

M3 pass (`\apmbody`, `\apmTYPbodyc`, leading, tab). Math font quyết định ADR-01.

### M4.3 Đặc tả kỹ thuật chi tiết

| STT | Hạng mục | Thông số / hành vi |
|---|---|---|
| 1 | Font toán | biến = TNR Italic (`free`: Termes Italic); toán tử + − = từ Symbol (`free`: STIX); dấu trừ U+2212; ký hiệu ≤ ≥ < > theo ánh xạ Math Pi (`,` `.` `ø` `ù`) → glyph STIX; |
| 2 | Mũ | cỡ 0,7× (cỡ 10 → 7,0 bp); nâng 3,7 bp (0,37 em); kerning 0,4; mũ-của-mũ 5 bp; mũ con trong mũ 4 bp; cỡ 11: 7,69/nâng 4,18; cỡ 9: 6,3; Bold 7 |
| 3 | Khoảng toán inline | quanh "+ −": 2,7–3,2 bp; quanh "=": 3,6–4,4 bp (giữa hộp glyph); chữ↔toán 2,5–4,2; đơn vị: `\,` ≈ 1,5 bp |
| 4 | Muskip (ADR-14) | 1 mu = 1/18 em `\textfont2`; chọn `\medmuskip`, `\thickmuskip` sao cho đo đạt khoảng trên; ghi hằng số cuối cùng trong tokens |
| 5 | Công thức hiển thị | `fleqn`, `\mathindent=13.0bp`, không `\tag`, dòng căn theo "=" (`aligned`/`alignedat`); pitch ≈ 17; văn → dòng toán đầu ≈ 20,6; dòng cuối → văn ≈ 19,8 (tham số `\abovedisplayskip`…) |
| 6 | Toạ độ/tập hợp | "(−2, 13)" dấu phẩy + cách thường, không khoảng mảnh |
| 7 | Công thức nghiệm | "−b ± √(b² − 4ac)", thanh phân số 0,5 COL04, rộng ví dụ 60,3 |
| 8 | `\apmterm{}` | TNR Bold COL13 |
| 9 | Nhãn hình | TYP-FIG 8 bp; dấu trừ là gạch en với dấu cách ("6x – 7") |
| 10 | Hình | nét COL01 1,0; không tô; vuông góc 5,5 × 5,5 nét 0,5 COL04; kích thước mẫu: tam giác 100,2 × 55,1; thang 67,1 × 51,8; chữ nhật 83,8 × 32,2 |
| 11 | Mũi tên | TikZ hai mũi tên chéo COL08, rộng ≈ 20,2 |
| 12 | Caption | `\apmcaption` no-op + `APM-W08` (WL-26) |
| 13 | Nháy cong, ® | "’"; "®" TNR 7 nâng 3,7 |

### M4.4 Cạm bẫy

| STT | Cạm bẫy | Phòng thủ |
|---|---|---|
| 1 | `unicode-math` dùng font toán đầy đủ làm khác khoảng | chỉ `\setmathfont` cho chữ/ký hiệu cần; đo |
| 2 | `fleqn` + `aligned` đổi khoảng "=" | test căn "=" |
| 3 | Mũ-của-mũ nhỏ hơn 5 bp | `\sbscript`/`\Umathsupshift`, kiểm MathConstants |
| 4 | Dấu trừ hyphen thay vì U+2212 | `\catcode`/`mathcode` ánh xạ |
| 5 | Phân số làm đổi pitch (Checklist, M6) | `\apmfrac` luôn `\smash`-able |
| 6 | Công thức quá dài tràn cột | `APM-W09` cảnh báo, không ngắt tự động (WL-09′) |

### M4.5 Bộ kiểm thử

File `tests/test-m4-math.tex`.

| STT | Ca biên | Kết quả mong đợi |
|---|---|---|
| 1 | Chuỗi "x² + 10x = (x + 5)² − 5²" inline + khối display 2 dòng căn "=" | khoảng quanh "+" 2,7–3,2, "=" 3,6–4,4; mũ 7 bp nâng 3,7 ±0,3; "=" thẳng cột ±0,3 |
| 2 | Mũ-của-mũ: *x*^(2^n) và mũ trong chỉ số mũ (Explore 1.2) | 7 → 5 → 4 bp |
| 3 | Công thức nghiệm dạng phân số nằm trong dòng bullet 9 bp (mô phỏng Checklist) | thanh 0,5 bp; không đổi pitch (đo baseline dòng trước/sau) |
| 4 | Bất đẳng thức `<, >, ≤, ≥` + mũi tên + nhãn hình "6x – 7" | glyph đúng; gạch en; không U+002D |
| 5 | Công thức rất dài 520 bp | `APM-W09`, không crash |

Log: 0 errors, ≤ 1 warning (`APM-W09` cố ý).

### M4.6 Interface Snapshot

`\apmterm`, `\apmdisplay`, `\apmarrows`, `\apmfrac`, `apmfigure`, `\apmrightangle`, `\apmcaption`, `\apmmathsetup`, hằng muskip cuối cùng.

### M4.7 Lệnh kích hoạt

```
NHIỆM VỤ: thi công M4 theo Blueprint (III-M4, ADR-14, AUD-02). ĐẦU VÀO: tệp M1–M3 đã pass. CHỈ TẠO/SỬA: sty/apm-math.sty, sty/apm-figures.sty, tests/test-m4-math.tex.
YÊU CẦU: xuất đủ code + test; mũ 0,7×, nâng 0,37 em, mũ-của-mũ 5 bp; muskip quy đổi từ mu (không dùng bp); display fleqn thụt 13,0 bp, không \tag; caption no-op có cảnh báo. Báo bảng đo thực tế so với M4.5. Dừng sau M4 với Interface Snapshot.
```

---

## M5 — Hệ thống Hộp & Bộ đếm

**Điểm cắt an toàn:** nếu `apm-boxes.sty` > 600 dòng → **M5a** (Key Point, TIP, WEB LINK, Prerequisite, icon, bộ đếm) rồi **M5b** (Explore, Worked Example + lời bình + chấm dẫn). Cùng một bộ test, chia ca 1–2 / 3–7.

### M5.1 Phạm vi & Sản phẩm bàn giao

| STT | Tệp | Việc |
|---|---|---|
| 1 | `sty/apm-boxes.sty` | `apmprereq`, `apmexplore`, `apmworked`, `apmkeypoint`, `\apmtip`, `\apmweblink`, `\apmsolrow/\apmsolline/\apmeqlabel`, icon vector, bộ đếm |
| 2 | `tests/test-m5-boxes.tex`, `tests/py/measure_drawings.py` (mở rộng) | nghiệm thu |

ID: CMP-11…16; STR-05…11; SPC-08, 09; COL-07…18; TYP-LABEL, ANS, SOL, COMM, HAND, NOTE, KP; GR-12, 18(áp dụng); WL-20, 21, 22, 23; ADR-09, 11, 17, 22; AUD-01(ghi chú); HR-08…11; STR-11 (icon Ø20,2).

### M5.2 Tiên quyết

M4 pass (`\apmfrac`, `\apmterm`, `apmfigure`, toán). M2 (cột ghi chú bên phải, `\marginparwidth`). Token màu COL07…18 từ M1.

### M5.3 Đặc tả kỹ thuật chi tiết

| STT | Thành phần | Thông số (bp) |
|---|---|---|
| 1 | Khung chung (STR-05) | nét 1,0 tâm nét (path nằm trong 0,5 so với mép ngoài), góc vuông, không bóng; nhãn là hình chữ nhật đặc cùng màu khung, mép trái nhãn = mép ngoài trái khung, đáy nhãn = đỉnh khung |
| 2 | Bề rộng (GEO-10) | hẹp 394,0 (mặc định); `[wide]` 518,7; nội dung thụt trái 12,3 (SPC-09) |
| 3 | **Prerequisite** (CMP-11) | rộng 518,7; thanh nhãn COL15 cao 22,0, chữ TYP-LABEL thụt 14,0, baseline +14,3; thân COL16; bảng trắng 3 cột, cách mép trái 14,2 / phải 13,8 / trên 12,7 / dưới 15,5; lưới 0,5 COL15; 3 cột bằng nhau 163,6; chữ trong ô cách trái 5,7; baseline hàng đầu +12,9; hàng tiêu đề cao 18,5, hàng thân tự co (mẫu 73,2/54,0/92,4/87,8); tiêu đề cột TYP-ANS "Where it comes from \| What you should be able to do \| Check your skills"; cột 3 danh sách câu (số TYP-ITEM + ý a–c) |
| 4 | **Explore** (CMP-12) | khung COL10; nhãn góc trên-trái COL10, chữ "EXPLORE n.m" thụt 8,5, kích thước **co theo chữ** (mẫu 76,5×22,7 / 79,4×23,3, ADR-17); thân TYP-BODYC thụt 12,3; pill (STR-06): bo r 10,0, cao 24,0 (1.1, rộng 141) hoặc 20,4 (1.2), nền trắng, viền 1,0 COL10/COL08/COL18; biến thể viết tay TYP-HAND COL10 (3 dòng, mô tả từ x thụt 33,3, phương trình căn theo "=") ; biến thể 3 pill A/B/C + câu 1–4 có ý a–c 3 cột |
| 5 | **Worked Example** (CMP-13) | khung COL07; nhãn COL07 116,5 × 21,8 (chữ thụt 8,5, baseline +13,6); đề TYP-BODYC thụt 12,3; "Answer" TYP-ANS; hàng lời giải TYP-SOL COL08, nhãn ý a/b TYP-ITEM COL08 thụt 26,5, căn theo "="; ô lời bình COL09 rộng 210,5, cao tối thiểu 19,8 (28,8 nếu hàng có phân số), chữ TYP-COMM thụt 3,0, baseline +14,1 từ đỉnh ô; cách mép ngoài phải khung 11,3 (hẹp: ô 237,4–447,9 PDF; rộng: ô bắt đầu 296,9 sau mép trái khung); pitch đỉnh ô 25,0–27,8 (hàng 1 dòng), hàng không lời bình vẫn chiếm chiều cao (nhảy tới 51,5) |
| 6 | Chấm dẫn (STR-10) | chấm tròn Ø 2,9; bước 6,05; COL09; tâm cao hơn baseline 2,0; bắt đầu cách chữ toán 4,6–5,4; kéo tới mép trái ô lời bình, chui dưới ô 1,6; **6 chấm đầu mờ dần độ đục 0,2 → 1 tuyến tính** (ADR-17) |
| 7 | WE 1.5 (đại số) | không ô lời bình; lời dẫn COL08; nhãn phương trình "(1)(2)(3)" COL17; nét đứt 0,75 COL08, 2,1–2,3 on / 2,25 off (STR-09) |
| 8 | WE có hình | hình chữ nhật 83,8 × 32,2 ở góc phải trên, nhãn TYP-FIG |
| 9 | **Key Point** (CMP-14) | header COL13 cao 20,8 × 394,0; nhãn thụt 14,2; icon kính lúp Ø 20,2 (viền trắng 0,5, tâm trên mép trái header, lệch ≤ 0,4); thân nền COL14, viền COL13 1,0; cao tối thiểu 29,3; công thức TYP-KP 9 bp thụt 19,8, baseline cách đáy thân 9,4 |
| 10 | **TIP / WEB LINK** (CMP-15/16) | rộng 103,0 trong cột ghi chú (bên phải); header cao 19,0 (COL11 / COL12), nhãn thụt 14,2; icon bóng đèn / quả cầu Ø 20,2 tâm ở mép trái header; thân viền 1,0 cùng màu, **không nền**; TYP-NOTE 9/13,0 thụt 6,2–6,7; baseline đầu +14,6 dưới header; baseline cuối → đáy 9,0–9,4; xếp chồng khe 14,9; neo đỉnh đoạn, tràn đáy → đẩy lên + `APM-W03` (ADR-11) |
| 11 | Bộ đếm | `apmexplore`, `apmworked`, `apmkeypoint` reset theo `chapter`, hiển thị `\thechapter.\arabic{…}` (ADR-22) |
| 12 | Nhãn tab | TYP-LABEL CHỮ HOA trắng; "EXPLORE 1.1", "WORKED EXAMPLE 1.1", "KEY POINT 1.1", "TIP", "WEB LINK", "PREREQUISITE KNOWLEDGE" |
| 13 | Tham chiếu chéo | "Worked example 1.5" chữ thường, không màu (HR / MD-11) |

### M5.4 Cạm bẫy

| STT | Cạm bẫy | Phòng thủ |
|---|---|---|
| 1 | Hộp ngắt giữa trang | không `breakable`; hộp không vừa → sang trang kế; cao hơn trang → `APM-E05` |
| 2 | `\parskip` lan vào hộp | `\parskip=0` trong `\apmboxreset` |
| 3 | `marginnote` lệch sang trái trang chẵn | AUD-01: `\@mparswitchfalse`, test hai trang |
| 4 | Ô lời bình tràn khi lời dài | chiều cao co theo dòng (không cắt); `APM-W10` nếu > 3 dòng |
| 5 | Chấm dẫn không dừng đúng mép ô | `\xleaders` + hộp đệm; kiểm bằng `get_drawings` |
| 6 | `tcolorbox` nhãn chồng nét khung | `boxed title style` dịch nửa nét; test tâm nét |
| 7 | Bảng Prerequisite đổi chiều cao theo font | độ cao tự co; test với hàng mẫu 73,2/54,0/92,4/87,8 ±1 |
| 8 | `tabularray` + `enumitem` đụng nhau trong ô cột 3 | dùng `\parbox` + danh sách thủ công |

### M5.5 Bộ kiểm thử

File `tests/test-m5-boxes.tex` (8 trang: lẻ/chẵn luân phiên).

| STT | Ca biên | Kết quả mong đợi |
|---|---|---|
| 1 | WE 1.1 hẹp: 3 hàng lời bình 1 dòng + 1 hàng phân số + 1 hàng không lời bình | pitch ô 25,0–27,8; ô phân số 28,8; nhảy 51,5; ô cách mép phải 11,3; chấm Ø 2,9 bước 6,05 |
| 2 | WE 1.5 rộng đại số có nhãn (1)(2)(3) + nét đứt | nét 0,75; chu kỳ 2,1–2,3/2,25; ô lời bình vắng |
| 3 | TIP + WEB LINK xếp chồng trong cột ghi chú ở trang **lẻ và chẵn liên tiếp** | cùng bên phải; khe 14,9; trang chẵn x 461,1–564,1 trim |
| 4 | Hộp Key Point sát đáy trang, không đủ chỗ | chuyển trọn sang trang sau; không tách; 0 overfull |
| 5 | Explore 1.2 với 3 pill A/B/C; Explore 1.1 viết tay | viền 3 màu COL10/08/18; cao pill 20,4/24,0; phương trình căn theo "=" |
| 6 | Prerequisite với 4 hàng thân | tổng chiều cao bảng khớp ±1,0; lưới 0,5 |
| 7 | Reset bộ đếm khi `\chapter` tăng | "Worked Example 2.1" |

Log: 0 errors; overfull = 0; warning chỉ `APM-W03/W10` (cố ý).

### M5.6 Interface Snapshot

env `apmprereq`, `apmexplore[wide]`, `apmworked[wide]`, `apmkeypoint`; `\apmtip`, `\apmweblink`, `\apmsolrow`, `\apmsolline`, `\apmeqlabel`; style `apm worked`, `apm explore`…; bộ đếm `apmexplore/apmworked/apmkeypoint`; `\apmboxreset`; icon `\apmicon{bulb|globe|lens}`.

### M5.7 Lệnh kích hoạt

```
NHIỆM VỤ: thi công M5 (hoặc M5a rồi M5b nếu >600 dòng) theo Blueprint (III-M5, ADR-09/11/17/22, AUD-01). ĐẦU VÀO: toàn bộ M1–M4 đã pass. CHỈ TẠO/SỬA: sty/apm-boxes.sty, tests/test-m5-boxes.tex, tests/py/measure_drawings.py (mở rộng).
YÊU CẦU: không breakable; ghi chú luôn bên phải ở cả trang chẵn; mọi kích thước lấy từ bảng M5.3 qua token; xuất đủ code + test + bảng đo kỳ vọng M5.5; kết thúc bằng Interface Snapshot. Không sửa file M1–M4.
```

---

## M6 — Bài tập, Ôn tập cuối chương, Cross-topic & Checklist

**Điểm cắt an toàn:** **M6a** = `apm-exercises.sty` (Exercise, Review, Cross-topic, marker, điểm, trích dẫn); **M6b** = `apm-checklist.sty`. Mỗi phần có ca test riêng.

### M6.1 Phạm vi & Sản phẩm bàn giao

| STT | Tệp | Việc |
|---|---|---|
| 1 | `sty/apm-exercises.sty` | `apmexercise`, `apmparts`, `apmreview`, `apmcrosstopic`, `\apmmark`, `\apmcite`, `\apmmarker` |
| 2 | `sty/apm-checklist.sty` | `apmchecklist`, `\apmchecktable`, nền trang, bullet tròn |
| 3 | `tests/test-m6-exercises.tex`, `tests/test-m6-checklist.tex` | nghiệm thu |

ID: CMP-17, 21, 22, 23; GEO-11, 13, 14, 15, 16; SPC-07, 10, 11, 12, 12b; STR-08, 11(khe marker), 13, 14, 15; TYP-EX, ITEM, MARK, CITE, CK, CKT, BI, ANS; COL-11, 15, 17, 19, 20, 21; GR-16, 17, 19; WL-25′, 29, 30, 31, 32; ADR-12, 15, 18, 20; HR-12…17; GAP-01.

### M6.2 Tiên quyết

M5 pass (icon Ø, bộ đếm, `\apmboxreset`); M4 (`\apmfrac`, `\smash`); M2 (`\AddToShipoutPictureBG*`, cờ furniture).

### M6.3 Đặc tả kỹ thuật chi tiết

| STT | Thành phần | Thông số (bp) |
|---|---|---|
| 1 | **Exercise** nhãn | "EXERCISE 1A" nét dày COL11 20,5 × 69,2, chữ thụt 5,6, baseline +13,9; rule 0,5 COL11 dài 394,0 ngay dưới nhãn và rule đóng cuối khối |
| 2 | Hồ sơ `ex` (GEO-11) | từ lề trái cột: số câu +28,0; chữ câu + nhãn ý +43,0; nội dung ý +58,5; TYP-EX 10/13,0; nhãn/số TYP-ITEM |
| 3 | Nhịp (SPC-07) | hàng ý / từ số câu tới hàng ý đầu **18,67** (= 13,0 + 5,67); hàng ý cuối → số câu kế **24,34**; hàng có phân số **30,0**; phân số → câu kế **27,17**; Q4 (mũ cấp 2) 24,35/25,0 |
| 4 | Cột ý (CMP-17) | `apmparts[cols=n]`: độ rộng tự nhiên (auto) hoặc `xs={…}` ghi đè để tái tạo mẫu: Q1 96,9/230,2/363,5; Q2 96,9/296,7; Q3 96,9/223,1/353,4; Q4 hàng 2 222,2/353,5 (toạ độ PDF trang chẵn) |
| 5 | Hình kèm câu | cột chính x ≥ 345 PDF; ghi chú ở cột lề |
| 6 | Marker (STR-11 khe) | Ø 14,1, mép trái = mép trái cột chữ, tâm cao hơn baseline dòng đầu 4,0–4,5; `ps` = COL17 + "PS" TYP-LABEL trắng; `past` = COL08 + icon tài liệu/bút chì trắng (trang lẻ x 64,9–79,1; chẵn 53,9–68,0); một khe, một marker (ADR-18) |
| 7 | **Review** nhãn + rule | nhãn COL15 187,1 × 21,2 tại đỉnh vùng chữ (đáy 100,6 PDF), chữ TYP-LABEL thụt 8,5; rule 0,75 COL15 từ mép trái bleed tới mép phải bleed tại y = 91,6 trim (100,1 PDF) |
| 8 | Hồ sơ `review` (GEO-13) | số câu +28,1 (căn trái); chữ câu và nhãn ý/la mã +45,3; chữ ý dòng đầu +60,3; dòng nối tiếp (hang) +61,5; đoạn dẫn câu "12 i" ở +46,6; dòng nối tiếp câu không ý +45,1–46,6 |
| 9 | Nhịp Review | rule → baseline câu 1 = 19,2 (trang đầu) / 20,4 (đỉnh trang tiếp); hàng ý chuẩn 18,67 (+0,5 bỏ qua, ADR-20); la mã/đoạn 18,7; giữa câu 24,3–24,9 |
| 10 | Điểm / trích dẫn | `\apmmark{4}` → "[4]" TNR Bold 10 căn phải mép ngoài vùng chữ 518,7 (không bị cột ghi chú thu hẹp), trên baseline dòng cuối; `\apmcite{…}` TNR Italic 10 căn phải, baseline cách dòng cuối 18,6–18,7, câu kế cách 24,8; không dấu chấm cuối |
| 11 | Nhiều trang | rule lặp ở y 91,6 trim trên trang kế **không nhãn** (cờ `\ifapm@reviewrule`); ngắt giữa các câu (không ngắt trong một câu); số câu liên tục; trống cuối trang giữ nguyên |
| 12 | Cross-topic | khuôn Review, nhãn + rule COL21, 4 trang/lần (ADR-15) |
| 13 | **Checklist** nền | hình chữ nhật COL19 từ đáy header (47,5 PDF) tới đáy bleed, tràn hai bên; header/tab vẽ đè |
| 14 | Checklist tiêu đề | TYP-CKT SSP Bold 17 trắng, baseline 92,0 PDF, căn trái lề trái vùng chữ |
| 15 | Panel | 518,7 × (nội dung + 36,0 đáy) — mẫu 506,3 cao, đỉnh 102,0 PDF, nền COL20; lề chữ trái 12,7; **gương theo chẵn/lẻ** (ADR-12) |
| 16 | Nhịp Checklist | baseline dòng đầu +14,9 dưới đỉnh panel; pitch 17,7 (TYP-CK 9 bp); bullet cuối → tiêu đề nhóm 19,1; tiêu đề nhóm → bullet đầu 17,6; đoạn văn không bullet sau tiêu đề 18,7; **dòng chứa phân số không đổi pitch** (`\smash`); dấu căn vector 38,5 × 10,3; thanh phân số 0,5 COL04 |
| 17 | Bullet tròn | Ø 5,12 COL01 tại x 66,9–72,0, tâm cao hơn baseline 2,44, chữ bắt đầu x = 80,8 (cách 14,2) |
| 18 | Tiêu đề nhóm | TYP-ANS TNR Bold 10; biến TYP-BI (Bold Italic), mũ Bold 7; 5 nhóm mẫu |
| 19 | Bảng Checklist | lưới 0,75 COL04; thụt trái 27,3 so với panel; 3 cột 73,9/106,0/177,1 (=357,0); hàng tiêu đề COL19 cao 16,0 (baseline +11,6); hàng thân trắng 14,4–14,5 (baseline +10,4); cột 1 giữa, cột 2–3 trái đệm 4,0; đỉnh bảng cách baseline bullet cuối 15,1; không caption/số |
| 20 | **GAP-01** | nội dung chữ trong ô bảng Checklist **không có** trong hồ sơ (chỉ hình học) → test dùng chuỗi giả, đánh dấu `[OPEN]` mới |

### M6.4 Cạm bẫy

| STT | Cạm bẫy | Phòng thủ |
|---|---|---|
| 1 | Hai hồ sơ thụt (`ex`/`review`) bị trộn | hai `enumitem` list riêng, token riêng (GR-16) |
| 2 | Số câu 10–12 canh phải thay vì trái | `\makebox[\apmGEOthirteennum][l]` |
| 3 | Rule lặp không tắt sau Review | `\AtEndEnvironment{apmreview}` tắt cờ; test trang sau không có rule |
| 4 | Phân số làm giãn dòng trong Checklist | `\smash` + `\apmfrac`; đo baseline |
| 5 | Panel Checklist vượt 1 trang | `APM-E06` (không hỗ trợ) |
| 6 | Marker và số câu chồng nhau | khe marker nằm ở `-14.1bp` bên trái cột chữ |
| 7 | Điểm "[n]" tràn do chữ quá dài | `\hfill` + `\mbox`; cảnh báo `APM-W11` |
| 8 | Nền COL19 phủ header | z-order nền → header → tab |
| 9 | Panel trang lẻ chưa quan sát | gương; gắn `[HYPOTHESIS]` vào log `draft` |

### M6.5 Bộ kiểm thử

Files: `tests/test-m6-exercises.tex` (Exercise 1A giả lập Q1–Q6 + Review 12 câu 2 trang + Cross-topic) và `tests/test-m6-checklist.tex`.

| STT | Ca biên | Kết quả mong đợi |
|---|---|---|
| 1 | Exercise Q1–Q4: 3 cột, 2 cột, hàng phân số, mũ cấp 2; PS badge ở Q1 | 18,67 / 24,34 / 30,0 / 27,17 / 24,35 ±0,3; x cột khớp `xs=`; badge Ø 14,1, tâm +4,0 |
| 2 | Review 12 câu trên 2 trang: câu "12 i" 3 cấp, câu 10 hai chữ số, câu 10–12 có `past`, có `\apmmark` + `\apmcite` | rule 0,75 tràn bleed; rule lặp trang 2 không nhãn; số câu 10 thẳng x với số 1; "[n]" và cite căn phải mép ngoài 518,7; 19,2/20,4 |
| 3 | Checklist ở **trang chẵn rồi trang lẻ** với 5 nhóm + phân số + bảng 3 cột | panel x 45,4→564,1 (chẵn) và gương (lẻ); pitch 17,7; bullet Ø 5,12 tâm +2,44; bảng 357,0; panel cao = nội dung + 36,0 |
| 4 | Checklist dài hơn 1 trang | `APM-E06` rõ ràng |
| 5 | Cross-topic 4 trang | màu COL21; rule lặp 3 lần |
| 6 | Câu có cả `ps` và `past` | một khe, ưu tiên `past`, `APM-W12` |

Log: 0 errors (trừ ca 4 cố ý, thực hiện ở tệp phụ); overfull = 0.

### M6.6 Interface Snapshot

env `apmexercise`, `apmparts[cols,xs]`, `apmreview`, `apmcrosstopic`, `apmchecklist`; `\apmchecktable`, `\apmmark`, `\apmcite`, `\apmmarker{ps|past}`; cờ `\ifapm@reviewrule`, `\ifapm@checklistpage`; token GEO-11/13/14/15, SPC-07/10/11/12.

### M6.7 Lệnh kích hoạt

```
NHIỆM VỤ: thi công M6a (apm-exercises) rồi M6b (apm-checklist) theo Blueprint (III-M6, ADR-12/15/18/20, GAP-01). ĐẦU VÀO: M1–M5 đã pass. CHỈ TẠO/SỬA: sty/apm-exercises.sty, sty/apm-checklist.sty, tests/test-m6-exercises.tex, tests/test-m6-checklist.tex.
YÊU CẦU: hai hồ sơ thụt tách (GEO-11 / GEO-13); nhịp 18,67/24,34/30,0/27,17; "[n]" và trích dẫn căn phải 518,7; rule Review tràn bleed + lặp không nhãn; Checklist panel gương, pitch 17,7, \smash cho phân số; bảng dùng chuỗi giả (GAP-01). Xuất đủ code + test + bảng đo. Dừng sau M6b với Interface Snapshot.
```

---

## M7 — Mục lục, Tiền/Hậu truyện, Vá xung đột & Tích hợp Toàn diện

**Điểm cắt an toàn:** **M7a** = `apm-toc`, `apm-backmatter`; **M7b** = `apm-compat`, `apm-demo.tex`, hồi quy và so hình.

### M7.1 Phạm vi & Sản phẩm bàn giao

| STT | Tệp | Việc |
|---|---|---|
| 1 | `sty/apm-toc.sty` | `titletoc` 5 loại mục, `\apmaddtoc`, khối 125,0 mm, số trang |
| 2 | `sty/apm-backmatter.sty` | khung `\backmatter` (stub), trang tiền truyện rỗng |
| 3 | `sty/apm-compat.sty` | vá xung đột, `proof`, cảnh báo |
| 4 | `tests/apm-demo.tex` (13 trang: opener, 6 trang nội dung, Checklist, Review 2 trang, TOC 3 trang) | tích hợp |
| 5 | `tests/test-m7-toc.tex`, `tests/test-m7-integration.tex`, `tests/py/run_all.sh`, `docs/*` | nghiệm thu, tài liệu |

ID: CMP-24; GEO-17, 18, 19; SPC-13…17; TYP-TOCT, TOC1, TOC1X, TOC2, TOC-MATH; COL-21; BK-01…19; GR-9, 21; WL-14′, 24″, 27, 34, 35(hoàn tất); ADR-13, 17, 19, 21; HR-18, 19; MD-17, 18.

### M7.2 Tiên quyết

M1–M6 pass. Quyết định Phần V Q3 (phạm vi tiền/hậu truyện) và Q4 (API).

### M7.3 Đặc tả kỹ thuật chi tiết

| STT | Hạng mục | Thông số |
|---|---|---|
| 1 | Khối TOC | rộng 354,33 bp (125,0 mm) từ lề trong (lẻ x 65,20 / chẵn 53,86 PDF); mép phải số trang 419,53 lẻ / 408,19 chẵn |
| 2 | Tiêu đề "Contents" | TYP-TOCT SSP Semibold 30 COL01, baseline 101,87 PDF; chỉ trang đầu; "Contents" → mục đầu 30,03 |
| 3 | Mục cấp 1 | TYP-TOC1 TNR Bold 14 COL01, pitch 30,18 (khoảng trước 12,51); số chương + 2 dấu cách, chữ bắt đầu +14,0; tiền/hậu truyện thụt 0 |
| 4 | Mục cấp 2 | TYP-TOC2 TNR 11 COL04, pitch 17,667; "x.y" hang +22,0 (tab cố định); "End-of-chapter review exercise n" thụt 0 (chữ thường) |
| 5 | Cross-topic | cấp riêng `crosstopic`: TYP-TOC1X COL21, thụt 0, sau chương 3, 6, 9 |
| 6 | Số trang | cùng baseline với tiêu đề (đến 0,01), căn phải mép khối, không chấm dẫn, không đường kẻ; khoảng chữ–số ≥ 38 ở dòng dài nhất |
| 7 | Ngắt trang | khối chương giữ nguyên (`\samepage`/`\nopagebreak`), Cross-topic không tách; trang iv kết thúc baseline 682,0, trang v 553,1 (kiểm với dữ liệu BK) |
| 8 | Toán trong tiêu đề | "5.1 Angles between 0° and 90°" (° Symbol/STIX 11, không nâng); "6.1 Binomial expansion of (a + b)ⁿ" (mũ 7,69 nâng 4,18); ngoặc TNR (ADR-21); `\texorpdfstring` cho bookmark |
| 9 | Đánh số | `\frontmatter` → La Mã thường (TOC bắt đầu iii); `\mainmatter` → arabic từ 1; `\clearpage`, không `\cleardoublepage`; header lẻ "Contents", `\hdrdarkend` frontmatter 153,3 |
| 10 | 2 chữ số (WL-34) | thụt cố định +14,0/+22,0; gập dòng → hang giữ nguyên |
| 11 | Backmatter stub | `\backmatter` đổi `\hdrdarkend`, không đánh số mục; `answers` option reserved |
| 12 | Dữ liệu BK | `apm-demo` nhúng 19 khối với số trang cố định (`\apmaddtoc{…}{…}{page}`), 9 chương, 57 mục, 9 review |
| 13 | Compat | vá: `\@mparswitchfalse` đảm bảo, bắt cảnh báo `hyperref`, `proof`=nobleed, chặn `fancyhdr`/`tocloft` (lỗi `APM-E07`) |
| 14 | GR-9 | PDF đầu ra không chứa font `Helvetica`, không watermark |

### M7.4 Cạm bẫy

| STT | Cạm bẫy | Phòng thủ |
|---|---|---|
| 1 | `titletoc` + `hyperref` mất liên kết | hyperref cuối; test click-through bookmark |
| 2 | Mục không số dùng `\chapter*` đảo bộ đếm | `\apmaddtoc` ghi trực tiếp vào `.toc` |
| 3 | Số trang La Mã/arabic trộn `\hypertarget` trùng | `hypertexnames=false` + `\pagenumbering` dùng tiền tố |
| 4 | Khối chương nhảy trang làm lệch số trang | giữ nguyên, so với dữ liệu BK |
| 5 | Vá compat phá M1–M6 | hồi quy: chạy lại 6 file test trước khi nhận M7 |
| 6 | Hai lượt biên dịch cho TOC | `latexmk`, kiểm số trang ổn định ở lượt 2 và 3 |

### M7.5 Bộ kiểm thử

| STT | Ca biên | Kết quả mong đợi |
|---|---|---|
| 1 | `test-m7-toc.tex`: tái tạo 3 trang TOC iii–v từ dữ liệu BK | pitch 17,667; 30,18; "Contents"→mục 30,03; mép phải 419,53/408,19 ±0,3; trang iv kết thúc 682,0 ±0,5; v 553,1 ±0,5 |
| 2 | Mục có toán: "Angles between 0° and 90°", "(a + b)ⁿ", "(ax + b)ⁿ" | ° không nâng; mũ 7,69/4,18; ngoặc TNR; bookmark text thuần |
| 3 | Chương 10 và mục 1.10; tiêu đề gập dòng | chữ ở +14,0/+22,0; dòng gập thụt hang |
| 4 | `apm-demo.tex` 13 trang, 2 lượt | 0 errors; 0 overfull; mọi `spec.json` EXACT trong ±0,3 bp, ESTIMATED ±1,5 |
| 5 | `pdffonts` | không Type 3, mọi font nhúng, không Helvetica (GR-9) |
| 6 | Nạp `fancyhdr` / `tocloft` thử | `APM-E07` |
| 7 | `print` vs `screen`; `bleed` vs `nobleed` (4 tổ hợp) | cả 4 biên dịch; boxes đúng |

Log: 0 errors, 0 overfull; warnings còn lại chỉ ở danh sách `[HYPOTHESIS]` có chủ đích (in một lần ở `draft`).

### M7.6 Interface Snapshot (bản phát hành)

Toàn bộ API II.3.b + tokens + options; `\apmaddtoc`, `\apmsetup`; `docs/ADR.md` cập nhật trạng thái khoá; `tests/ref/spec.json` v1.0.

### M7.7 Lệnh kích hoạt

```
NHIỆM VỤ: thi công M7a (apm-toc, apm-backmatter) rồi M7b (apm-compat, apm-demo.tex, run_all.sh, docs) theo Blueprint (III-M7, ADR-13/17/19/21, GR-9/21). ĐẦU VÀO: M1–M6 đã pass. CHỈ TẠO/SỬA: sty/apm-toc.sty, sty/apm-backmatter.sty, sty/apm-compat.sty, tests/apm-demo.tex, tests/test-m7-*.tex, tests/py/run_all.sh, docs/*.
YÊU CẦU: titletoc (không tocloft); khối 354,33 bp; pitch 17,667/30,18; số trang cùng baseline; \frontmatter La Mã → \mainmatter arabic; \clearpage; chạy lại toàn bộ test M1–M6 và báo bảng đo; sinh báo cáo DoD (Phần IV). Không thêm tính năng mới ngoài danh sách.
```

---

# PHẦN IV: MA TRẬN KIỂM THỬ TÍCH HỢP & ĐỐI CHIẾU THỊ GIÁC CUỐI CÙNG

## IV.1 Checklist đối chiếu 1-1 (PDF biên dịch ↔ PDF mẫu)

Dung sai: [EXACT] ≤ 0,3 bp (vị trí), [ESTIMATED] ≤ 1,5 bp, pixel diff < 5%/trang tại 144 dpi (loại trừ vùng ảnh nền, watermark).

| STT | Lớp | Hạng mục đối chiếu | Công cụ | Dung sai | ID |
|---|---|---|---|---|---|
| 1 | Khổ | MediaBox/TrimBox/BleedBox 225×282 / 219×276 / bleed 3 mm | `pdfinfo -box` | = | GEO-01 |
| 2 | Lề | trái chữ: lẻ 56,7 / chẵn 45,4 (trim); cột 394,0 / ghi chú 103,0 (luôn bên phải) | `measure_spans.py` | 0,3 | GEO-06/08, AUD-01 |
| 3 | Lề | đỉnh vùng chữ 25,0 mm; baseline đầu GR-23 | spans | 0,5 | GEO-07 |
| 4 | Nhịp | 15,0 / 20,67 / 16,4 / 24,0 / 26,0 | spans | 0,3 | SPC-05/06 |
| 5 | Nhịp | 13,0 / 18,67 / 24,34 / 30,0 / 27,17 | spans | 0,3 | SPC-07 |
| 6 | Nhịp | 17,7 / 19,1 / 17,6 / 18,7 | spans | 0,3 | SPC-10 |
| 7 | Nhịp | 17,667 / 30,18 / 30,03 | spans | 0,1 | SPC-13…15 |
| 8 | Màu | 21 token: fill vector + pixel ô mẫu | `get_drawings`, pixel | hex ±1 | COL-* |
| 9 | Chữ | font tên + cỡ + màu từng span (36 kiểu) | `get_text('dict')` | = | TYP-* |
| 10 | Chữ | 21 chuỗi hiệu chuẩn | `calibrate_fonts.py` | ±1,5% | CAL-* |
| 11 | Chữ | ligature fi/fl có, ff không | spans + `pdftotext` | = | GR-24 |
| 12 | Header | dải cao 39,0; chẵn navy→153,3/154,0; lẻ teal; chữ căn đúng | `get_drawings` | 0,3 | CMP-07 |
| 13 | Tab | 9×9 mm; y 133,5–142,5; tâm chữ số 14,75 (arabic + La Mã) | drawings + spans | 0,3 | CMP-04 |
| 14 | Opener | 3 dải y; baseline 49,5/84,0; α 0,84; bullet 5,5; panel 475,5 | drawings, pixel | 0,3 / α ±0,03 | CMP-01…06 |
| 15 | Hộp | khung 1,0; nhãn; pill; lưới Prerequisite; Key Point; TIP/WEB LINK | drawings | 0,3 | CMP-11…16 |
| 16 | Hộp | ô lời bình 210,5×19,8; chấm Ø 2,9 bước 6,05; nét đứt | drawings | 0,3 | CMP-13 |
| 17 | Bài tập | hồ sơ `ex`/`review`; cột ý; marker Ø 14,1 | spans, drawings | 0,3 | CMP-17/22/23 |
| 18 | Review | rule 0,75 tràn bleed y 91,6; rule lặp; "[n]" căn phải | drawings, spans | 0,3 | STR-15, GEO-14 |
| 19 | Checklist | nền COL19; panel gương; bullet; bảng 357,0 | drawings | 0,3 | CMP-21 |
| 20 | TOC | 125,0 mm; thụt +14,0/+22,0; số trang cùng baseline; ngắt trang | spans | 0,1–0,5 | CMP-24 |
| 21 | Toán | khoảng "+ − =", mũ 7/3,7/5 | spans | ESTIMATED 1,5 | MD, TYP-SUP |
| 22 | Bộ đếm | Explore 1.1…, Worked Example 2.1 sau chương 2 | `pdftotext` | = | GR-12 |
| 23 | Số trang | La Mã iii–v → arabic 1; chương mở chẵn (70, 116, 190, 238) | `pdftotext -layout` | = | GR-21 |
| 24 | Nhiễu | không Helvetica, không "Review Copy" | `pdffonts`, text | = | GR-9 |
| 25 | In | `print`: COL04 K100; `screen`: RGB; bleed/nobleed | pixel, `pdfinfo` | = | ADR-02/06 |
| 26 | Gói | log không có `fancyhdr`, `tocloft` | grep log | = | ADR-08 |
| 27 | SSOT | không số trần trong `.sty` ngoài tokens | grep | 0 vi phạm | GR-2 |

## IV.2 Definition of Done

| STT | Điều kiện bắt buộc | Ngưỡng |
|---|---|---|
| 1 | 7 Milestone pass; mỗi `tests/test-m*.tex` biên dịch 0 errors | 100% |
| 2 | `apm-demo.tex` (13 trang) biên dịch ổn định ≥ 2 lượt, 0 overfull | 100% |
| 3 | Mục [EXACT] trong `spec.json` đạt dung sai | ≥ 98% (mọi ngoại lệ có ghi chú) |
| 4 | Mục [ESTIMATED] đạt dung sai ≤ 1,5 bp | ≥ 95% |
| 5 | So pixel 13 trang demo ↔ mẫu | khác biệt < 5% **mỗi** trang (≥ 95% tương đồng) |
| 6 | Mọi [HYPOTHESIS] đang dùng có mặc định ghi trong `docs/ADR.md` và cảnh báo `draft` | 100% |
| 7 | 21 chuỗi CAL | ±1,5% |
| 8 | 4 tổ hợp `print/screen × bleed/nobleed` biên dịch | 100% |
| 9 | PDF: font nhúng, không Type 3, không Helvetica | đạt |
| 10 | Thứ tự nạp II.2.a giữ nguyên; không `fancyhdr`/`tocloft`/`sidenotes` | đạt |
| 11 | Không còn `[CONFLICT]` mở; AUD-01…05 đóng | đạt |
| 12 | Interface Snapshot M7 và `ADR.md` được cập nhật | đạt |

---

# PHẦN V: TÓM TẮT CẦN XÁC NHẬN NHANH

Trả lời theo mẫu `1A 2A 3A 4A` (bỏ qua = chọn mặc định A). Mọi mục khác trong ADR đã `[AUTO-LOCKED]`.

| STT | Câu hỏi | Phương án | Mặc định |
|---|---|---|---|
| 1 | **Font (ADR-01):** dùng font nào? | **A** thay thế tự do (Source Sans 3, TeX Gyre Termes, STIX Two Math, font viết tay tự do) + hiệu chuẩn ±1,5%; **B** bạn có sẵn font gốc (SSP, TNR MT Std, Tekton Pro, Math Pi, MT-Extra, ZapfDingbats) và sẽ cài; **C** hỗn hợp: giữ Source Sans (miễn phí), thay phần còn lại | **A** |
| 2 | **Trang mở chương ở trang chẵn (ADR-04, WL-33):** chưa có mẫu | **A** tab chuyển sang trái, trục chữ = lề trái trang chẵn 16,0 mm, ảnh/dải/panel giữ nguyên; **B** tab trái, trục chữ giữ 20,0 mm từ mép trái trim; **C** luôn dùng khuôn trang lẻ (tab phải) kể cả trang chẵn | **A** |
| 3 | **Phạm vi tiền/hậu truyện (ADR-19):** | **A** chỉ khung `\frontmatter/\mainmatter/\backmatter`, TOC, stub; **B** dựng thêm trang giả cho Series introduction / How to use / Acknowledgements / Answers / Glossary / Index (định dạng tự đoán, đánh dấu [HYPOTHESIS]) | **A** |
| 4 | **API công khai (ADR-23):** tên lệnh/môi trường/option ở Phần II.3.b, II.3.d (`apmworked`, `apmexercise`, `\apmmark`, `fonts=free`…) | **A** chấp nhận; **B** bạn muốn đổi tiền tố/tên (nêu cụ thể trước M1) | **A** |

Sau khi bạn trả lời (hoặc nói "chạy M1"), dùng khối **M1.7** để kích hoạt Milestone 1.

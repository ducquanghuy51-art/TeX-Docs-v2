# TÀI LIỆU THAM CHIẾU API: `alevelpm1` (`book-10`)

> **Trạng thái tài liệu:** Chuẩn sản xuất (`Code-Is-Truth & Zero-Drift`).  
> **Nguồn chân lý mã nguồn:** `src/alevelpm1.cls` (`v0.1`) cùng 13 mô-đun `src/modules/apm-*.sty` và 3 tệp Lua `src/lua/apm-*.lua`.

---

<!-- API-CANONICAL-MAP:START -->
> **Hồ sơ chuẩn hóa:** Mã dự án `book-10` · Gói/Lớp `alevelpm1` · Loại: Class (`.cls`) · Engine: LuaLaTeX · Tiền tố API: `\apm...`

### Bảng Ánh xạ 9 Nhóm Chức năng Chuẩn (Canonical API Map)

| Nhóm chức năng chuẩn | Lệnh / Môi trường tương ứng trong gói |
| :--- | :--- |
| 1. Cấu hình động (`setup`) | `\apmsetup`, `\apmmetric`, `\apmmathsetup` |
| 2. Trang bìa / Đầu sách (`frontmatter` / `cover`) | `\frontmatter`, `\apmaddtoc` |
| 3. Mở chương / Chủ đề / Đề thi (`opener`) | `\chapterimage` |
| 4. Mục tiêu / Yêu cầu cần đạt (`objectives`) | `apmobjectives` |
| 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`) | `apmkeypoint` |
| 6. Ví dụ mẫu (`example`) | `apmworked` |
| 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`) | `apmexercise` |
| 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`) | `apmsoltext`, `\apmanswer`, `\apmmark`, `\apmmarker`, `\apmsolrow` |
| 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`) | `\apmtip`, `\apmboxfigure`, `apmchecklist`, `\apmchecktable` |
<!-- API-CANONICAL-MAP:END -->

## PHẦN 1: TỔNG QUAN HỆ THỐNG, KIẾN TRÚC & QUICK START

### 1.1. Thông tin định danh
* **Tên lớp tài liệu (Document Class):** `alevelpm1` (`2026/11/27 v0.1 A Level Pure Mathematics 1`).
* **Loại hệ thống:** **Loại A — Lớp Thiết kế Sách Giáo khoa Toán Cao cấp (Textbook Document Class)** biên soạn trên nền `book` (`twoside, openany, 10pt`) kết hợp `LuaLaTeX`, `expl3`, `xparse`, `tcolorbox`, `tikz`, `tabularray`, `titletoc` và `directlua`.
* **Phạm vi ứng dụng:** Sách giáo khoa *A Level Pure Mathematics 1* với hệ thống trang mở chương full-bleed, hộp lý thuyết/ví dụ mẫu không ngắt trang, bài tập phân ý nhiều cột (`apmparts`), bảng kiểm tra kiến thức (`apmchecklist`), mục lục chuẩn pixel và cơ chế chẩn đoán lỗi/giả thuyết tự động (`APM-E*`, `APM-W*`).

### 1.2. Yêu cầu Môi trường & Đồ thị Phụ thuộc
* **Engine bắt buộc:** **LuaLaTeX** (chặn cứng `pdfLaTeX` và `XeLaTeX` bằng `\ClassError{alevelpm1}{[APM-E00] LuaLaTeX is required}` do sử dụng `\directlua` cho token registry, PDF boxes và vá bảng ligature OpenType).
* **Gói nền tự nạp theo thứ tự cố định trong `alevelpm1.cls`:**
  1. `xcolor` (`table`) $\to$ `apm-tokens`
  2. `amsmath`, `mathtools` (`fleqn`)
  3. `fontspec`, `unicode-math`, `luaotfload`, `babel` (`british`) $\to$ `apm-fonts`
  4. `tikz` (`calc`, `positioning`, `arrows.meta`, `decorations.pathmorphing`), `eso-pic` $\to$ `apm-page`
  5. `enumitem`, `microtype` (`protrusion=false,expansion=false,tracking=false,kerning=false,spacing=false`) $\to$ `apm-text`
  6. `titlesec` (`explicit`) $\to$ `apm-headings`, `apm-math`, `apm-figures`
  7. `tcolorbox` (`skins`), `tabularray`, `multicol`, `marginnote` $\to$ `apm-boxes`, `apm-exercises`, `apm-checklist`
  8. `titletoc` $\to$ `apm-toc`, `apm-backmatter`
  9. `hyperref` (`hidelinks,pdfusetitle,bookmarksnumbered,unicode`), `bookmark`
  10. `apm-compat` (kiểm tra xung đột gói và cảnh báo giả thuyết).
* **Gói xung đột bị cấm (`apm-compat.sty`):** `geometry`, `fancyhdr`, `parskip`, `setspace`, `caption`, `float`, `subfigure`, `subcaption`, `sectsty`, `tocloft`, `minted`, `listings`, `framed`, `mdframed` (sẽ kích hoạt `[APM-E07]`).

### 1.3. Bản đồ Kiến trúc Mô-đun
| Tệp nguồn | Vai trò kiến trúc |
| :--- | :--- |
| `src/alevelpm1.cls` | Lớp chính: kiểm tra engine LuaLaTeX, khai báo & phân giải `apm/class` options, nạp 13 mô-đun theo đúng thứ tự. |
| `src/modules/apm-tokens.sty` | Single Source of Truth (SSOT) cho 21 mã màu (`COL-01`..`COL-21`), kích thước hình học, khoảng cách, kiểu chữ, API `\apmsetup` và `\apmdumptokens`. |
| `src/modules/apm-fonts.sty` | Quản lý 2 bộ font (`original` vs `free`), vá tắt ligature `ff`, bộ hiệu chuẩn độ rộng chuỗi `\apmmetric` & `\apmmetricdump`. |
| `src/modules/apm-page.sty` | Khổ giấy trim + bleed, PDF boxes (`TrimBox`/`BleedBox`), chạy header/tab lề, lớp nền/phủ `eso-pic`, `\frontmatter`/`\mainmatter`/`\backmatter`. |
| `src/modules/apm-text.sty` | Cỡ chữ thân bài (`\normalsize`, `\apmbody`), ngắt dòng không gạch nối, bullet chấm tròn `itemize`. |
| `src/modules/apm-headings.sty` | Trang mở chương (`\chapter`, `\chapterimage`, `apmobjectives`), tiêu đề `\section`/`\subsection`, `\apmsectionbefore`. |
| `src/modules/apm-math.sty` | Toán inline/display (`\apmfrac`, `\apmdisplay`, `\apmterm`, `\apmreg`, `\apmarrows`, `\apmmathsetup`). |
| `src/modules/apm-figures.sty` | Môi trường `apmfigure`, `\apmrightangle`, cảnh báo `\apmcaption` (`APM-W08`). |
| `src/modules/apm-boxes.sty` | Các hộp không ngắt trang (`apmkeypoint`, `apmprereq`, `apmexplore`, `apmworked`, `apmsoltext`) + ghi chú lề (`\apmtip`, `\apmweblink`). |
| `src/modules/apm-exercises.sty` | Bài tập phân ý nhiều cột (`apmparts`), `apmexercise`, `apmreview`, `apmcrosstopic`, `\apmmark`, `\apmcite`, `\apmmarker`. |
| `src/modules/apm-checklist.sty` | Trang bảng kiểm cuối chương `apmchecklist` (bắt buộc vừa 1 trang). |
| `src/modules/apm-toc.sty` | Mục lục `\tableofcontents`, chèn mục thủ công `\apmaddtoc`, tự động ghi review vào TOC (`autotoc`). |
| `src/modules/apm-backmatter.sty` | Quản lý `secnumdepth` giữa `mainmatter`/`backmatter` và `\apmstubpage`. |
| `src/modules/apm-compat.sty` | Chặn gói xung đột (`APM-E07`), vẽ lưới `debuggrid`, cảnh báo giả thuyết `draft` (`APM-W14`). |
| `src/lua/apm-*.lua` | Helper Lua: `apm-dumptokens.lua` (xuất JSON/bảng token), `apm-noff.lua` (tắt ligature `ff`), `apm-metrics.lua` (đo chữ hiệu chuẩn). |

### 1.4. Ví dụ Tối thiểu Chạy ngay (MWE)
```latex
% !TEX program = lualatex
\documentclass[fonts=free, nobleed, screen]{alevelpm1}
\apmsetup{booktitle={Pure Mathematics 1}}

\begin{document}
\mainmatter
\chapter{Quadratics}
\begin{apmobjectives}
  \item Carry out the process of completing the square for a quadratic polynomial.
  \item Find the discriminant of a quadratic polynomial and use it to find the number of roots.
\end{apmobjectives}

\section{Completing the square}
Any quadratic $ax^2 + bx + c$ can be rewritten in vertex form.
\begin{apmkeypoint}
  For $a \ne 0$: $ax^2 + bx + c = a\left(x + \frac{b}{2a}\right)^2 + \left(c - \frac{b^2}{4a}\right)$.
\end{apmkeypoint}
\end{document}
```

---

## PHẦN 2: TÙY CHỌN KHỞI TẠO & CẤU HÌNH TOÀN CỤC (OPTIONS & CASCADE)

### 2.1. Bảng 100% Class Options (`alevelpm1.cls`)
| Tên tùy chọn | Kiểu / Giá trị | Mặc định | Tác dụng & Xung đột | Neo nguồn |
| :--- | :--- | :--- | :--- | :--- |
| `bleed` | Cờ (không nhận giá trị) | Bật (`\apm@bleedtrue`) | Xuất PDF có tràn lề (`\apmbleed = \apmGEOonebleed`). Xung đột với `nobleed` (`APM-E01`). | `alevelpm1.cls` (`L33–34`) |
| `nobleed` | Cờ (không nhận giá trị) | Tắt | Xuất PDF đúng khổ trim không có bleed (`\apmbleed = 0bp`). | `alevelpm1.cls` (`L35–36`) |
| `print` | Cờ (không nhận giá trị) | Tắt | Chế độ in: đặt `COL04` thành CMYK K100 `(0,0,0,1)`. Xung đột với `screen` (`APM-E02`). | `alevelpm1.cls` (`L37–38`) |
| `screen` | Cờ (không nhận giá trị) | Bật (`\apm@printfalse`) | Chế độ màn hình: đặt `COL04` thành RGB `#231F20`. | `alevelpm1.cls` (`L39–40`) |
| `fonts` | `original` \| `free` | `free` *(hoặc theo default `apm-fonts`)* | Chọn bộ font thương mại bản quyền (`original`) hay font mã nguồn mở (`free`). | `alevelpm1.cls` (`L41–42`) |
| `proof` | Cờ | Tắt | Chế độ đối chiếu pixel: tự động tắt bleed (`\apm@bleedfalse`). | `alevelpm1.cls` (`L43, L72`) |
| `draft` | Cờ | Tắt | Kích hoạt cảnh báo `[APM-W14]` liệt kê các giả thuyết `[HYPOTHESIS]` đang dùng. | `alevelpm1.cls` (`L44`) |
| `debuggrid` | Cờ | Tắt | Vẽ lưới tọa độ và khung cột/vùng chữ lên trang để kiểm tra căn chỉnh. | `alevelpm1.cls` (`L45`) |
| `answers` | Cờ | Tắt | Dự trữ cho phiên bản sau (`WL-27`); phát cảnh báo `[APM-W01]` và chưa có tác dụng. | `alevelpm1.cls` (`L46, L136`) |
| *unknown* | Bất kỳ | — | Bỏ qua tùy chọn lạ và phát cảnh báo `[APM-W04]`. | `alevelpm1.cls` (`L47–50`) |

### 2.2. Lệnh Cấu hình Toàn cục
#### `\apmsetup{<key-value list>}` (`apm-tokens.sty`, `apm-page.sty`, `apm-headings.sty`, `apm-toc.sty`)
| Key | Kiểu & Đơn vị | Mặc định | Tác dụng | Neo nguồn |
| :--- | :--- | :--- | :--- | :--- |
| `bleed` | `true` \| `false` (default `true`) | `true` | Bật/tắt bleed động (`\apmbleed`). | `apm-tokens.sty` (`L596–601`) |
| `textbottom` | `<dim>` | `261.0mm` (`ADR-03`) | Điều chỉnh tọa độ đáy vùng chữ `\apmGEOsevenB`. | `apm-tokens.sty` (`L602`) |
| `hdrdark` | `{frontmatter=<dim>, mainmatter=<dim>}` | Theo `GEO-09` | Độ dài dải tối trên header ở frontmatter / mainmatter. | `apm-tokens.sty` (`L603–605`) |
| `chapterimage` | `<file-path>` | Rỗng | Đường dẫn ảnh nền trang mở chương mặc định. | `apm-tokens.sty` (`L606`) |
| `runninghead` | `<text>` | Rỗng | Ghi đè tiêu đề chạy (running head) hiện hành. | `apm-tokens.sty` (`L607`) |
| `booktitle` | `<text>` | Rỗng | Tên sách hiển thị trên header/furniture trang. | `apm-page.sty` (`L134`) |
| `objectiveshead` | `<text>` | Mặc định hệ thống | Đổi tiêu đề khối `apmobjectives`. | `apm-headings.sty` (`L48`) |
| `autotoc` | `true` \| `false` | `true` | Tự động đưa tiêu đề `apmreview` vào mục lục (`\tableofcontents`). | `apm-toc.sty` (`L132–136`) |

#### `\apmmathsetup{<key-value list>}` (`apm-math.sty`)
* `medmu = <num>`: Ghi đè `\apmMATHmedmu` và chạy lại `\apm@rigidmath`.
* `thickmu = <num>`: Ghi đè `\apmMATHthickmu` và chạy lại `\apm@rigidmath`.

### 2.3. Luật Thứ tự Ưu tiên (Configuration Cascade)
1. **Token SSOT (`apm-tokens.sty`)** $\to$
2. **Class Options (`\documentclass[...]{alevelpm1}`)** $\to$
3. **`\apmsetup{...}` / `\apmmathsetup{...}`** (và các lệnh setter preamble như `\apmsettextbottom`, `\apmsethdrdark`) $\to$
4. **Lệnh cục bộ theo chương/mục** (`\chapterimage{...}`, `\apmsectionbefore{...}`, `\apmrowgap{...}`, `\apmckskip{...}`, `\apmsolskip{...}`, `\apmfirstbase{...}`) $\to$
5. **Tùy chọn trực tiếp trên từng môi trường/lệnh** (`\begin{apmparts}[cols=2, ...]`, `\begin{apmkeypoint}[wide]`, `\apmsolrow[eqat=...]{...}{...}`).

---

## PHẦN 3: NỀN TẢNG HỆ THỐNG — DESIGN TOKENS (SSOT)

### 3.1. Bảng Màu Công khai (`COL-01` – `COL-21`, Bí danh & Block Colors)
| Mã Token | HEX / CMYK | Bí danh | Vai trò & Môi trường gắn kết (`\apmblockcolor{...}`) |
| :--- | :--- | :--- | :--- |
| `COL01` | `#187893` | `apm-teal` | Màu chủ đạo `chapter`, `section`, `toc1` |
| `COL02` | `#001722` | `apm-navy` | Xanh Navy đậm (nền dự phòng opener khi thiếu ảnh) |
| `COL03` | `#FFFFFF` | — | Trắng tinh (chữ trên nền đậm, viền icon) |
| `COL04` | `#231F20` (`screen`) / `cmyk(0,0,0,1)` (`print`) | `apm-ink` | Mực chữ thân chính, `toc2` (`ADR-06`) |
| `COL05` | `alpha = 0.84` (`\apmCOLfivealpha`) | — | Độ đục lớp phủ trắng |
| `COL07` | `#00B8CE` | `apm-cyan` | Nhấn `worked` (Worked Example) |
| `COL08` | `#00AEEF` | `apm-cyanlight` | Nhấn `solution`, `pastpaper` |
| `COL09` | `#FED9B5` | `apm-peach` | Nền cam nhạt / chấm dẫn |
| `COL10` | `#40AD49` | `apm-green` | Nhấn `explore` |
| `COL11` | `#F4A227` | `apm-amber` | Nhấn `tip`, `exercise` |
| `COL12` | `#743381` | `apm-purple` | Nhấn `weblink` |
| `COL13` | `#F15A29` | `apm-red` | Nhấn `keypoint` |
| `COL14` | `#FDDCC9` | — | Cam đào nhạt (nền hộp Key Point) |
| `COL15` | `#AF006E` | `apm-magenta` | Nhấn `prereq`, `review` |
| `COL16` | `#DDA7C2` | — | Tím hồng nhạt (nền Prerequisite) |
| `COL17` | `#D7182A` | `apm-red` / `eqlabel` | Nhấn `eqlabel`, `ps` |
| `COL18` | `#EB1E3C` | `pillc` | Nhấn `pillc` |
| `COL19` | `#6695AC` | `apm-steel` | Nhấn `checklist` |
| `COL20` | `#E3EDEF` | — | Nền `checklistpanel` |
| `COL21` | `#F47B20` | `apm-orange` | Nhấn `crosstopic` |

### 3.2. Độ dài & Hệ thống Đăng ký Token (`apm-tokens.sty`)
Mọi token kích thước và số được khai báo qua `\apmdeflen{<name>}{<val>}{<spec-id>}{<status>}` và `\apmdefnum{...}`, tự động đăng ký vào bảng Lua `apm` để xuất kiểm toán bằng `\apmdumptokens{<out-file>}`:
* **Chiều rộng chuẩn:** `\apmmaincol` (`\apmGEOeightmain`), `\apmfullwidth` (`\apmGEOsixfull`), `\apmtocwidth` (`\apmGEOseventeen`), `\apmgap` (`\apmSPCfivegap`), `\apmbleed` (`\apmGEOonebleed` hoặc `0bp`).
* **Kiểu chữ chuẩn:** `\apmTYP*` (sinh tự động bởi `\apm@deftype`) và `\apmTYPsizechnum` (`30bp`), `\apmTYPsizebodyc`, `\apmLEADbodyc`, v.v.

---

## PHẦN 4: MA TRẬN BAO PHỦ & TRA CỨU NHANH 100% PUBLIC API (QUICK INDEX)

| Symbol / Môi trường | Loại | Nhóm chức năng | Cú pháp rút gọn | Mô tả 1 dòng | File nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\apmsetup`, `\apmsettextbottom`, `\apmsethdrdark` | Cmd | Config | `\apmsetup{bleed=false}` | Thiết lập toàn cục qua `l3keys` (`apm`) | `apm-tokens.sty`, `apm-page.sty` |
| `\apmdeflen`, `\apmdefnum`, `\apmdefcolor`, `\apmblockcolor`, `\apmdumptokens` | Cmd | Token SSOT | `\apmblockcolor{keypoint}` | Khai báo/truy vấn token & xuất JSON token Lua | `apm-tokens.sty` |
| `\apmdblspace`, `\apmmetric`, `\apmmetricdump` | Cmd | Fonts & Metrics | `\apmmetric{CAL-01}` | Khoảng trắng kép & hiệu chuẩn độ rộng chữ Lua | `apm-fonts.sty` |
| `\apmat`, `\apmtab`, `\frontmatter`, `\mainmatter`, `\backmatter` | Cmd | Page Layout | `\apmat{x}{y}{content}` | Đặt phần tử theo tọa độ trang, tab lề, phân vùng sách | `apm-page.sty` |
| `\normalsize`, `\apmbody` | Cmd | Body Text | `\apmbody` | Cỡ chữ thân bài và chế độ ngắt dòng không gạch nối | `apm-text.sty` |
| `\chapter`, `\section`, `\subsection`, `\chapterimage`, `\apmsectionbefore`, `apmobjectives` | Cmd / Env | Headings & Opener | `\chapterimage{img.jpg}` | Mở chương full-bleed, mục tiêu học tập & tiêu đề mục | `apm-headings.sty` |
| `\apmfrac`, `\apmdisplay`, `\apmterm`, `\apmreg`, `\apmarrows`, `\apmmathsetup` | Cmd | Math | `\apmfrac*{a}{b}` | Phân số tùy chỉnh, công thức căn lề, thuật ngữ, mũi tên | `apm-math.sty` |
| `apmfigure`, `\apmrightangle`, `\apmcaption` | Env / Cmd | Figures | `\begin{apmfigure}...\end{apmfigure}` | Khung hình TikZ `apm/figure`, góc vuông & cảnh báo caption | `apm-figures.sty` |
| `apmkeypoint`, `\apmicon`, `\apmtip`, `\apmweblink` | Env / Cmd | Callouts & Margin | `\apmtip[0bp]{text}` | Hộp Key Point, icon chuẩn & ghi chú lề chống đè | `apm-boxes.sty` |
| `apmprereq`, `\apmprereqrow`, `\apmcellq`, `\apmcellpart` | Env / Cmd | Prerequisite | `\apmprereqrow{A}{B}{C}` | Bảng kiến thức tiên quyết 3 cột | `apm-boxes.sty` |
| `apmexplore`, `\apmpill`, `\apmpills`, `\apmhandrow` | Env / Cmd | Explore | `\apmpill*[COL10]{text}` | Hộp Explore, nhãn pill bo tròn & hàng viết tay | `apm-boxes.sty` |
| `apmworked`, `\apmanswer`, `apmsoltext`, `\apmboxfigure`, `\apmsolrow`, `\apmsolline`, `\apmsolskip`, `\apmfirstbase`, `\apmeqnum`, `\apmeqlabel` | Env / Cmd | Worked Example | `\apmsolrow[eqat=...]{math}{note}` | Ví dụ mẫu không ngắt trang, hàng lời giải & chú thích dấu chấm | `apm-boxes.sty` |
| `\apmboxreset` | Cmd | Boxes | `\apmboxreset` | Khôi phục font/cỡ chữ thân bên trong hộp | `apm-boxes.sty` |
| `apmexercise`, `apmreview`, `apmcrosstopic`, `apmparts`, `\apmfirstpart`, `\apmstem`, `\apmrowgap`, `\apmmark`, `\apmcite`, `\apmmarker` | Env / Cmd | Exercises | `\begin{apmparts}[cols=2]...\end{apmparts}` | Khối bài tập, ôn tập chương, câu hỏi phân ý nhiều cột & điểm số | `apm-exercises.sty` |
| `apmchecklist`, `\apmckskip`, `\apmckgroup`, `\apmckvar`, `\apmckitem`, `\apmckpara`, `\apmckrow`, `\apmchecktable` | Env / Cmd | Checklist | `\begin{apmchecklist}...\end{apmchecklist}` | Trang bảng kiểm cuối chương (bắt buộc vừa 1 trang) | `apm-checklist.sty` |
| `\tableofcontents`, `\apmaddtoc` | Cmd | Contents | `\apmaddtoc{chapter}{Title}[12]` | Mục lục chính & chèn mục lục thủ công | `apm-toc.sty` |
| `\apmstubpage` | Cmd | Backmatter | `\apmstubpage{Answers}` | Trang giữ chỗ cho phần hậu truyện | `apm-backmatter.sty` |

---

## PHẦN 5: ĐẶC TẢ CHI TIẾT PUBLIC API (DETAILED REFERENCE)

### 5.1. Token, Font & Hạ tầng Trang (`apm-tokens`, `apm-fonts`, `apm-page`, `apm-text`)

#### `\apmsetup{<key-value>}`, `\apmsettextbottom{<dim>}`, `\apmsethdrdark{<kv>}`
- **Neo nguồn:** `[Source: apm-tokens.sty :: \apmsetup; apm-page.sty :: \apmsettextbottom, \apmsethdrdark]`
- **Mô tả:** Cập nhật cấu hình họ `apm`. `\apmsettextbottom` chỉ được dùng trong preamble (`\@onlypreamble`).

#### `\apmdeflen{<name>}{<val>}{<spec>}{<flag>}`, `\apmdefnum`, `\apmdefcolor`, `\apmblockcolor{<role>}`, `\apmdumptokens{<file>}`
- **Neo nguồn:** `[Source: apm-tokens.sty :: L39–127, L612]`
- **Mô tả:** Khai báo token đồng thời đăng ký vào Lua registry. `\apmblockcolor{<role>}` trả về tên màu `apm@block@<role>`. `\apmdumptokens{<file>}` xuất toàn bộ token đã đăng ký ra file qua Lua (`apm.dumptokens`).

#### `\apmmetric{<CAL-id>}`, `\apmmetricdump{<out-file>}`, `\apmdblspace`
- **Neo nguồn:** `[Source: apm-fonts.sty :: L132, L190, L201]`
- **Mô tả:** `\apmmetric{CAL-01}`..`CAL-21` in chuỗi hiệu chuẩn đúng font/cỡ; nếu truyền sai mã sẽ phát `[APM-E03]`. `\apmmetricdump` xuất bảng đo đạc ra file. `\apmdblspace` chèn 2 khoảng trắng cứng `\ \ `.

#### `\apmat{<x>}{<y>}{<content>}`, `\apmtab`, `\frontmatter`, `\mainmatter`, `\backmatter`
- **Neo nguồn:** `[Source: apm-page.sty :: L115, L173, L219–227]`
- **Mô tả:** `\apmat` đặt nội dung tại tọa độ tuyệt đối `(x, y)` tính từ mép trim (tự cộng `\apmbleed`). `\apmtab` vẽ tab số trang/chương ở mép ngoài. `\frontmatter`/`\mainmatter`/`\backmatter` chuyển trạng thái đánh số và header.

#### `\apmbody`
- **Neo nguồn:** `[Source: apm-text.sty :: \apmbody]`
- **Mô tả:** Áp dụng `\normalsize`, màu `COL04`, chế độ không gạch nối (`\apm@nohyphens`) và khoảng cách toán cứng (`\apm@rigidmath`).

---

### 5.2. Tiêu đề & Trang Mở Chương (`apm-headings.sty`)

#### `\chapterimage{<file>}` & `apmobjectives`
- **Neo nguồn:** `[Source: apm-headings.sty :: L29, L75]`
- **Mô tả:** `\chapterimage{<file>}` đặt ảnh nền cho lệnh `\chapter` kế tiếp (nếu thiếu ảnh sẽ dùng nền `COL02` + phát `[APM-W06]`). Môi trường `apmobjectives` **bắt buộc** đặt ngay sau `\chapter` (nếu không sẽ phát `[APM-E08]`); mỗi `\item` dài quá 3 dòng (`\apm@obj@maxlines`) sẽ phát `[APM-W07]`.

#### `\apmsectionbefore{<dim>}`
- **Neo nguồn:** `[Source: apm-headings.sty :: L266]`
- **Mô tả:** Đặt khoảng trống đứng trước `\section`/`\subsection` kế tiếp (dạng gán toàn cục `\global\apm@secbefore=#1`).

---

### 5.3. Toán học & Hình vẽ (`apm-math.sty`, `apm-figures.sty`)

#### `\apmfrac*{<num>}{<den>}`, `\apmdisplay{<math>}`, `\apmterm{<text>}`, `\apmreg`, `\apmarrows`, `\apmmathsetup{<kv>}`
- **Neo nguồn:** `[Source: apm-math.sty :: L91–188]`
- **Mô tả:**
  * `\apmfrac{a}{b}` (display) / `\apmfrac*{a}{b}` (inline/script): Phân số căn chỉnh khoảng cách không `nulldelimiterspace`.
  * `\apmdisplay{...}`: Hiển thị công thức không đánh số (mọi `\tag` hoặc đánh số bị bỏ qua kèm cảnh báo `[APM-W13]`); nếu rộng hơn cột sẽ phát `[APM-W09]`.
  * `\apmterm{...}`: Tô đậm màu `keypoint` (`COL13`) cho thuật ngữ toán học.
  * `\apmreg`: Ký hiệu ® nâng theo token `\apmMDregraise`.
  * `\apmarrows`: Vẽ cặp mũi tên chỉ hướng bằng TikZ.

#### Môi trường `apmfigure[<tikz-opts>]`, `\apmrightangle[<rot>]{<coord>}`, `\apmcaption[<opt>]{<text>}`
- **Neo nguồn:** `[Source: apm-figures.sty :: L20–35]`
- **Mô tả:** `apmfigure` bọc `tikzpicture` với style `[apm/figure, #1]`. `\apmrightangle` vẽ ký hiệu góc vuông tại `#2` xoay `#1` độ. `\apmcaption` là lệnh stub: thiết kế không dùng caption hình nên sẽ bỏ qua và phát `[APM-W08]`.

---

### 5.4. Hộp Kiến thức & Ghi chú Lề (`apm-boxes.sty`)

> **Quy tắc chung (`ADR-09`):** Tất cả hộp trong `apm-boxes.sty` đều **không ngắt trang**. Nếu một hộp cao vượt quá vùng văn bản, hệ thống phát lỗi `[APM-E05]`.

#### `apmkeypoint[<box-keys>]`, `\apmicon[<color>]{<name>}`, `\apmtip[<y-shift>]{<text>}`, `\apmweblink[<y-shift>]{<text>}`
- **Neo nguồn:** `[Source: apm-boxes.sty :: L151, L176, L272, L274]`
- **Mô tả:**
  * `apmkeypoint[wide]`: Hộp *Key Point* nền `COL14` viền `COL13`, tăng bộ đếm `apmkeypoint` (`thechapter.n`). Hỗ trợ key `wide` (`apm/box`) để mở rộng sang `\apmGEOtenwide`.
  * `\apmicon[COL13]{<name>}`: Vẽ icon vector chuẩn (màu mặc định `COL13`).
  * `\apmtip[0bp]{...}` & `\apmweblink[0bp]{...}`: Đặt hộp ghi chú ở lề ngoài, tự động lưu tọa độ vào `.aux` để chống chồng lấn; nếu bị đẩy lên do chạm đáy trang sẽ phát `[APM-W03]`.

#### `apmprereq`, `\apmprereqrow{<from>}{<topic>}{<example>}`, `\apmcellq{<q>}{<a>}`, `\apmcellpart[<shift>]{<label>}{<text>}`
- **Neo nguồn:** `[Source: apm-boxes.sty :: L294, L320, L325, L338]`
- **Mô tả:** Khối *Prerequisite knowledge* nền `COL16`, tiêu đề `COL15`, bảng 3 cột nạp hàng qua `\apmprereqrow`.

#### `apmexplore[<box-keys>]`, `\apmpill[<color>]*{<text>}`, `\apmpills*{<items>}`, `\apmhandrow{<c1>}{<c2>}{<c3>}`
- **Neo nguồn:** `[Source: apm-boxes.sty :: L373–426]`
- **Mô tả:** Khối *Explore* (tăng `apmexplore`, nhấn `COL10`). `\apmpill` vẽ nhãn viên thuốc (`*` đổi kiểu nét/nền). `\apmhandrow` xếp 3 phần tử viết tay trên một hàng.

#### `apmworked[<box-keys>]`, `\apmanswer[<shift>]`, `apmsoltext`, `\apmboxfigure{<content>}`, `\apmsolrow[<box-keys>]{<math>}{<comment>}`, `\apmsolline[<box-keys>]{<math>}`, `\apmsolskip{<dim>}`, `\apmfirstbase{<dim>}`, `\apmeqnum{<n>}`, `\apmeqlabel[<dash>]{<text>}`, `\apmboxreset`
- **Neo nguồn:** `[Source: apm-boxes.sty :: L33, L452–651]`
- **Mô tả:**
  * `apmworked[wide, eqat=<dim>]`: Hộp *Worked Example* (tăng `apmworked`, nhấn `COL07`).
  * `\apmsolrow[eqat=<dim>]{<math>}{<comment>}` & `\apmsolline`: Hàng lời giải có chấm dẫn (`\apm@leader`) nối sang cột chú thích bên phải (từ vị trí `eqat`). Nếu chú thích dài quá 3 dòng phát `[APM-W10]`.
  * `\apmanswer[<extra-skip>]`, `\apmsolskip{<dim>}`, `\apmfirstbase{<dim>}`: Móc tinh chỉnh khoảng cách dọc thủ công.

---

### 5.5. Bài tập, Ôn tập & Bảng Kiểm (`apm-exercises.sty`, `apm-checklist.sty`, `apm-toc.sty`, `apm-backmatter.sty`)

#### `apmexercise{<num>}`, `apmreview[<chap>]`, `apmcrosstopic[<title>]`
- **Neo nguồn:** `[Source: apm-exercises.sty :: L311, L401, L405]`
- **Mô tả:** Khối bài tập theo mục (`COL11`), bài tập ôn tập cuối chương (`COL15`, tự động ghi vào TOC nếu `autotoc=true`), và khối liên chủ đề (`COL21`, tăng `apmcrosstopic`).

#### `apmparts[<kv>]`, `\apmfirstpart{<text>}`, `\apmstem`, `\apmrowgap{<dim>}`, `\apmmark{<n>}`, `\apmcite{<ref>}`, `\apmmarker{<type>}`
- **Neo nguồn:** `[Source: apm-exercises.sty :: L92–256]`
- **Key của `apmparts` (`apm/parts`):**
  * `cols = <int>` (mặc định `1`): Số cột ý (`a`, `b`, `c`...).
  * `xs = <list>`: Danh sách tọa độ `x` của từng cột nhãn tính từ lề cột chữ.
  * `start = <int>` (mặc định `1`): Chỉ số bắt đầu đánh nhãn.
  * `roman = true|false` (mặc định `false`): Đánh số La Mã nhỏ `(i)`, `(ii)` thay cho chữ cái.
- **Tiện ích bài tập:** `\apmmark{<n>}` đặt số điểm `[n]` ra mép ngoài (cảnh báo `[APM-W11]` nếu không vừa); `\apmcite{<ref>}` đặt nguồn đề; `\apmmarker{<type>}` gắn ký hiệu loại câu hỏi (cảnh báo `[APM-W12]` nếu trùng 2 marker).

#### `apmchecklist[<title>]`, `\apmckskip{<dim>}`, `\apmckgroup{<title>}`, `\apmckvar{<var>}`, `\apmckitem{<text>}`, `\apmckpara{<text>}`, `\apmckrow{<c1>}{<c2>}{<c3>}`, `\apmchecktable{<h1>}{<h2>}{<h3>}{<rows>}`
- **Neo nguồn:** `[Source: apm-checklist.sty :: L46–117]`
- **Mô tả:** Trang bảng kiểm cuối chương (`\clearpage`). **Bắt buộc** vừa trong 1 trang; nếu tràn trang sẽ phát `[APM-E06]`.

#### `\tableofcontents`, `\apmaddtoc{<type>}{<title>}[<page>]`, `\apmstubpage{<title>}`
- **Neo nguồn:** `[Source: apm-toc.sty :: L75, L110; apm-backmatter.sty :: L16]`
- **Mô tả:** `\apmaddtoc` chấp nhận `<type>` thuộc `{front, chapter, section, review, crosstopic}` (sai loại phát `[APM-E10]`). `\apmstubpage{<title>}` tạo trang giữ chỗ cho phần hậu truyện.

---

## PHẦN 6: KỊCH BẢN PHỐI HỢP THỰC CHIẾN (COMPOSITIONAL WORKFLOW RECIPES)

### 6.1. Kịch bản Chuẩn: Mục bài học + Hộp Worked Example + Ghi chú Lề + Bài tập Phân ý
```latex
% !TEX program = lualatex
\documentclass[fonts=free, nobleed, screen]{alevelpm1}
\apmsetup{booktitle={Pure Mathematics 1}}

\begin{document}
\mainmatter
\chapter{Differentiation}
\begin{apmobjectives}
  \item Understand the gradient of a curve as the limit of chords.
  \item Differentiate $x^n$ for rational $n$.
\end{apmobjectives}

\section{The gradient of a curve}
\apmtip{Remember that $\frac{\mathrm{d}y}{\mathrm{d}x}$ is a function, not a fraction.}

\begin{apmworked}
  Find the gradient of $y = x^2 - 3x$ at $x = 2$.
  \apmanswer
  \begin{apmsoltext}
    \apmsolrow{\frac{\mathrm{d}y}{\mathrm{d}x} = 2x - 3}{Differentiate term by term.}
    \apmsolline{= 2(2) - 3 = 1}
  \end{apmsoltext}
\end{apmworked}

\begin{apmexercise}{1A}
  \begin{enumerate}
    \item Differentiate each expression with respect to $x$: \apmmark{4}
    \begin{apmparts}[cols=2, xs={0bp, 180bp}]
      \apmfirstpart{$y = x^3$} \nextpart $y = 4x^{-2}$
    \end{apmparts}
  \end{enumerate}
\end{apmexercise}
\end{document}
```

### 6.2. Kịch bản Nâng cao: Chế độ In (`print` + `bleed`) + Bảng Kiểm + Hậu truyện
```latex
% !TEX program = lualatex
\documentclass[fonts=free, bleed, print, draft]{alevelpm1}
\apmsetup{booktitle={Pure Mathematics 1}, autotoc=true}

\begin{document}
\frontmatter
\tableofcontents

\mainmatter
\chapter{Functions}
\begin{apmchecklist}
  \apmckgroup{Key skills}
  \apmckitem{Determine domain and range of composite functions.}
  \apmchecktable{Concept}{Condition}{Notation}{%
    \apmckrow{Inverse}{$f$ is one-to-one}{$f^{-1}(x)$}%
  }
\end{apmchecklist}

\backmatter
\apmstubpage{Answers}
\end{document}
```

---

## PHẦN 7: HƯỚNG DẪN TÙY BIẾN AN TOÀN, HOOKS & RANH GIỚI NỘI BỘ

1. **Tùy biến an toàn:** Dùng `\apmsetup{...}` và `\apmmathsetup{...}` cho các tham số hành vi; dùng `\apmdumptokens{tokens.json}` và `\apmmetricdump{metrics.txt}` khi kiểm định font/token.
2. **Ranh giới Internal Namespace (KHÔNG gọi trực tiếp):**
   * Toàn bộ lệnh/biến nội bộ có tiền tố `\apm@*` (VD: `\apm@err`, `\apm@warn`, `\apm@register`, `\apm@needfont`, `\apm@page@setpaper`, `\apm@opener@draw`, `\apm@flushopener`, `\apm@boxkeys`, `\apm@row`, `\apm@beforeitem`, `\apm@ckline`, `\apm@tocreview`, `\apm@forbid`).
   * Các bộ đếm nội bộ phụ trợ: `apm@secnumdepth`, `apm@partno` và các cờ nội bộ `\ifapm@bleed`, `\ifapm@print`, `\ifapm@proof`, `\ifapm@draft`, `\ifapm@debuggrid`, `\ifapm@answers`, `\ifapm@inex`, `\ifapm@inobjectives`.

---

## PHẦN 8: DANH MỤC CHẨN ĐOÁN, MÃ LỖI & XỬ LÝ SỰ CỐ (DIAGNOSTICS)

| Mã lỗi / Cảnh báo | Mức độ | Tệp kích hoạt | Nguyên nhân gốc | Cách khắc phục |
| :--- | :--- | :--- | :--- | :--- |
| `[APM-E00]` | Error | `alevelpm1.cls` (`L9`) | Không biên dịch bằng LuaLaTeX. | Chuyển trình biên dịch sang `lualatex`. |
| `[APM-E01]` | Error | `alevelpm1.cls` (`L57`) | Truyền đồng thời `bleed` và `nobleed`. | Chỉ giữ 1 trong 2 tùy chọn. |
| `[APM-E02]` | Error | `alevelpm1.cls` (`L64`) | Truyền đồng thời `print` và `screen`. | Chỉ giữ 1 trong 2 tùy chọn. |
| `[APM-E03]` | Error | `apm-tokens.sty` (`L56`), `apm-fonts.sty` (`L199`) | Thiếu token bắt buộc hoặc sai mã `CAL-01`..`CAL-21`. | Kiểm tra khai báo token trong `apm-tokens.sty` hoặc mã `CAL-nn`. |
| `[APM-E04]` | Error | `apm-fonts.sty` (`L36`) | Thiếu font bản quyền khi dùng `fonts=original`. | Cài đặt font gốc hoặc đổi sang `fonts=free`. |
| `[APM-E05]` | Error | `apm-boxes.sty` (`L69`) | Hộp nội dung cao vượt quá chiều cao vùng văn bản. | Chia nhỏ nội dung thành 2 hộp riêng biệt. |
| `[APM-E06]` | Error | `apm-checklist.sty` (`L150`) | Bảng kiểm `apmchecklist` tràn quá 1 trang. | Rút gọn số dòng hoặc dùng `\apmckskip` hợp lý. |
| `[APM-E07]` | Error | `apm-compat.sty` (`L15`) | Nạp gói xung đột (`geometry`, `fancyhdr`, `caption`, ...). | Gỡ bỏ gói xung đột khỏi preamble. |
| `[APM-E08]` | Error | `apm-headings.sty` (`L77`) | `apmobjectives` không đặt ngay sau `\chapter`. | Di chuyển `apmobjectives` xuống ngay dưới `\chapter`. |
| `[APM-E10]` | Error | `apm-toc.sty` (`L120`) | `\apmaddtoc` nhận loại mục không hợp lệ. | Chỉ dùng: `front`, `chapter`, `section`, `review`, `crosstopic`. |
| `[APM-E11]` | Error | `apm-toc.sty` (`L166`) | Hook `apmreview` vào TOC thất bại do chữ ký nội bộ đổi. | Cập nhật đồng bộ `apm-toc.sty` theo `apm-exercises.sty`. |
| `[APM-W01]` | Warning | `alevelpm1.cls` (`L136`) | Bật tùy chọn `answers` (đã dự trữ, chưa có hiệu lực). | Bỏ tùy chọn `answers` nếu không cần. |
| `[APM-W03]` | Warning | `apm-boxes.sty` (`L253`) | Ghi chú lề chạm đáy vùng chữ và bị đẩy lên. | Giảm mật độ ghi chú lề hoặc chỉnh `y-shift`. |
| `[APM-W04]` | Warning | `alevelpm1.cls` (`L50`) | Truyền class option không hợp lệ. | Xóa option không được `apm/class` hỗ trợ. |
| `[APM-W05]` | Warning | `apm-page.sty` (`L148`) | Running head rộng hơn cột chính `\apmmaincol`. | Rút ngắn tiêu đề bằng tham số tùy chọn hoặc `\apmsetup{runninghead=...}`. |
| `[APM-W06]` | Warning | `apm-headings.sty` (`L194`) | Không tìm thấy ảnh opener khai báo qua `\chapterimage`. | Kiểm tra đường dẫn file ảnh hoặc đặt ảnh đúng thư mục. |
| `[APM-W07]` | Warning | `apm-headings.sty` (`L70`) | Một mục trong `apmobjectives` dài quá 3 dòng. | Cô đọng câu mục tiêu học tập. |
| `[APM-W08]` | Warning | `apm-figures.sty` (`L35`) | Gọi `\apmcaption` (thiết kế không dùng caption hình). | Bỏ `\apmcaption` khỏi hình vẽ. |
| `[APM-W09]` | Warning | `apm-math.sty` (`L143`) | Công thức trong `\apmdisplay` rộng hơn cột. | Ngắt dòng công thức hoặc rút gọn biểu thức. |
| `[APM-W10]` | Warning | `apm-boxes.sty` (`L567`) | Chú thích cạnh `\apmsolrow` dài quá 3 dòng. | Viết ngắn gọn phần giải thích bên phải. |
| `[APM-W11]` | Warning | `apm-exercises.sty` (`L230`) | Nhãn điểm `\apmmark` không vừa lề ngoài. | Rút gọn chuỗi điểm trong `\apmmark`. |
| `[APM-W12]` | Warning | `apm-exercises.sty` (`L262`) | Gắn 2 `\apmmarker` cho cùng 1 câu hỏi. | Chỉ giữ 1 marker; past-paper được ưu tiên. |
| `[APM-W13]` | Warning | `apm-math.sty` (`L122`) | Dùng `\tag` / đánh số trong công thức hiển thị. | Thiết kế không đánh số phương trình hiển thị; tag bị lược bỏ. |
| `[APM-W14]` | Warning | `apm-compat.sty` (`L75`) | Bật `draft` khi đang dùng các mặc định `[HYPOTHESIS]`. | Kiểm tra `docs/ADR.md` khi cần chốt mẫu gốc. |

---

## PHẦN 9: NHẬT KÝ ĐỐI SOÁT SPEC vs. CODE & BẢO TOÀN ĐỘ KHỚP (RECONCILIATION LOG)

* **Nguồn kiểm toán:** `src/alevelpm1.cls`, 13 tệp `src/modules/apm-*.sty`, 3 tệp `src/lua/apm-*.lua`, và `docs/ADR.md` (`ADR-01`..`ADR-23`).
* **Các điểm điều chỉnh kỹ thuật đã chốt trong ADR & Code:**
  * `ADR-01`: Bộ `fonts=free` dùng Source Sans Pro + TeX Gyre Termes Math + Comic Neue với `FakeStretch`/tracking; bộ `original` giữ nguyên nhánh kiểm tra font bản quyền (`APM-E04`).
  * `ADR-07`: Tắt ligature `ff` bằng script Lua (`apm-noff.lua`) vá bảng glyph thay vì chèn `U+200C`.
  * `ADR-10`–`ADR-12`: Vá `marginnote` để neo ghi chú lề phải ổn định (`APM-W03`), bắt buộc `apmchecklist` nằm gọn trong 1 trang (`APM-E06`).
  * `ADR-19`, `ADR-23`: Hậu truyện dùng khung `apm-backmatter.sty` + `\apmstubpage`; toàn bộ API tuân thủ đặc tả `II.3.b` và các móc chỉnh tay bổ sung (`\apmfirstbase`, `\apmsolskip`, `\apmanswer[shift]`) từ `docs/CHANGELOG.md`.
* **Trạng thái:** Đồng bộ 100% giữa mã nguồn thực tế (`v0.1`, M1–M7) và hồ sơ `docs/ADR.md`.

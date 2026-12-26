# TÀI LIỆU THAM CHIẾU API: `igcsemath` (`book-12`)

> **Trạng thái tài liệu:** Chuẩn sản xuất (`Code-Is-Truth & Zero-Drift`).  
> **Nguồn chân lý mã nguồn:** `src/igcsemath.cls` (`v0.1`, M1–M7) cùng 18 mô-đun `src/modules/igcse-*.sty` và `src/lua/igcse-sidenotes.lua`.

---

<!-- API-CANONICAL-MAP:START -->
> **Hồ sơ chuẩn hóa:** Mã dự án `book-12` · Gói/Lớp `igcsemath` · Loại: Class (`.cls`) · Engine: LuaLaTeX · Tiền tố API: `\igc...` + không tiền tố

### Bảng Ánh xạ 9 Nhóm Chức năng Chuẩn (Canonical API Map)

| Nhóm chức năng chuẩn | Lệnh / Môi trường tương ứng trong gói |
| :--- | :--- |
| 1. Cấu hình động (`setup`) | `\igcSetContext`, `\igcChapterColor`, `\igcRunningHead` |
| 2. Trang bìa / Đầu sách (`frontmatter` / `cover`) | `igctocpage`, `\igcTOC`, `\igcTOCTitle`, `\igcTOCFront`, `\igcTOCBack` |
| 3. Mở chương / Chủ đề / Đề thi (`opener`) | `\chapterfigure` |
| 4. Mục tiêu / Yêu cầu cần đạt (`objectives`) | — |
| 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`) | `\definitiontable`, `\defrow`, `\learnbox` |
| 6. Ví dụ mẫu (`example`) | `workedexample`, `\webox` |
| 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`) | `exercise`, `exampractice`, `\examsection`, `\examdisplay` |
| 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`) | `\hint`, `\exammarks`, `\extendedmark`, `\calckey` |
| 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`) | `\tip`, `\numberbox`, `chaptersummary`, `\summarycolumn` |
<!-- API-CANONICAL-MAP:END -->

## PHẦN 1: TỔNG QUAN HỆ THỐNG, KIẾN TRÚC & QUICK START

### 1.1. Thông tin định danh
* **Tên lớp tài liệu (Document Class):** `igcsemath` (`2026-11-27 v0.1 IGCSE mathematics coursebook (M1)`), kế thừa `book` (`twoside, openany`), sử dụng không gian màu CMYK (`\PassOptionsToPackage{cmyk}{xcolor}`).
* **Loại hệ thống:** **Loại A — Lớp Thiết kế Sách Giáo khoa Toán Cambridge IGCSE (Textbook Design System)** viết trên nền `LaTeX2e` (`>= 2022-06-01`), `expl3` (`\DeclareKeys`, `\NewExpandableDocumentCommand`), `TikZ` và `LuaLaTeX` (engine xếp ghi chú lề `igcse-sidenotes.lua`).
* **Phạm vi ứng dụng:** Sách giáo khoa *Cambridge IGCSE Mathematics* gồm front-matter (Introduction, Acknowledgements, TOC 2 cột `igctocpage`), trang mở chương 6 đơn vị màu, thanh lề trái chứa `\rewind`/`\fastforward`/`\hint`/`\tip`, hộp `keywords`/`learnbox`/`workedexample`/`definitiontable`, toán văn bản không dùng `unicode-math` (`ADR-26`), bài tập `exercise`/`subparts`, trang tóm tắt `chaptersummary` và đề thi `exampractice`.

### 1.2. Yêu cầu Môi trường & Đồ thị Phụ thuộc
* **Engine bắt buộc:** **LuaLaTeX** (bắt buộc; biên dịch trên `pdfLaTeX` hoặc `XeLaTeX` sẽ dừng ngay với `\ClassError{igcsemath}{LuaLaTeX is required}` tại dòng 14).
* **LaTeX Kernel tối thiểu:** `2022-06-01` (TeX Live $\ge 2022$) để dùng `\DeclareKeys` và `\ProcessKeyOptions`.
* **Đường dẫn font & asset:**
  * Khai báo `\igcFontPath` (mặc định `./fonts/`) và `\igcFontMapOverrides` (nếu cần ghi đè ánh xạ tên file font) **trước** `\documentclass{igcsemath}`.
  * Khai báo `\igcAssetPath` nếu asset `igc-*.pdf` không nằm ở vị trí mặc định (nếu thiếu asset sẽ phát `\PackageError{igcse-art}{Missing asset ...}`).
* **Thứ tự nạp 18 mô-đun cố định trong `igcsemath.cls`:**
  1. `igcse-tokens` $\to$ `igcse-colors` $\to$ `igcse-fonts` $\to$ `igcse-geometry` $\to$ `igcse-art` $\to$ `igcse-pagestyles`
  2. `igcse-body` $\to$ `igcse-lists` $\to$ `igcse-sidenotes` $\to$ `igcse-counters` $\to$ `igcse-frontmatter`
  3. `igcse-headings` $\to$ `igcse-boxes` $\to$ `igcse-figures` $\to$ `igcse-math` $\to$ `igcse-questions` $\to$ `igcse-boxes-we` $\to$ `igcse-endchapter`
  4. `hyperref` (`bookmarks=false, pdfborder={0 0 0}`) — **chỉ nạp** khi truyền tùy chọn lớp `links` (`ADR-21`).

### 1.3. Bản đồ Kiến trúc Mô-đun (18 Mô-đun + Lua)
| Tệp nguồn | Vai trò kiến trúc |
| :--- | :--- |
| `src/igcsemath.cls` | Lớp chính: kiểm tra LuaLaTeX, khai báo `\DeclareKeys[igcsemath]`, nạp `book` (`twoside, openany`) và 18 mô-đun theo thứ tự cố định. |
| `src/modules/igcse-tokens.sty` | SSOT kích thước (`\igcSetDim`, `\igcSetDims`, `\igcDim`, `\igcDumpTokens`), khổ `637.795 × 799.37 bp`. |
| `src/modules/igcse-colors.sty` | 36 mã màu CMYK (`COL01`–`COL36`), màu phím/BODMAS/đồ thị, và ngữ cảnh màu `\igcSetContext`. |
| `src/modules/igcse-fonts.sty` | Bản đồ font `\igcFontMap`, quản lý typographic style (`\igcUseTyp`, `\igcMapTyp`, `\igcTypCount`), đo chữ `\igcFontMeasure`, `\igcFontProbe`. |
| `src/modules/igcse-geometry.sty` | Căn lề `recto`/`verso` (`\igcPageSide`, `\igcIfRecto`, `\igcMainX`, `\igcSidebarX`). |
| `src/modules/igcse-art.sty` | Chèn artwork vector đầu trang/góc trang (`\igcArt` cho `H1`, `H2`, `HL`, `C`). |
| `src/modules/igcse-pagestyles.sty` | Điều khiển header/footer/corner art (`\igcSetPageContext`, `\igcRunningHead`, `\igcFooterLabel`). |
| `src/modules/igcse-body.sty` | Thân văn bản (`\igcBodyMode`, `\igcParPad`, `\igcbr`, `\runin`, `\keyword`), toàn chiều rộng `igcfullwidth`, `acknowledgements`, `igccredits`. |
| `src/modules/igcse-lists.sty` | 3 môi trường danh sách: `igcbullet*`, `igcbullet`, `igcnumlist`. |
| `src/modules/igcse-sidenotes.sty` + `src/lua/igcse-sidenotes.lua` | Bộ xếp ghi chú lề tự động tránh va chạm theo Lua (`\rewind`, `\fastforward`, `\hint`, `\tip`, `\igcSideAt`, `\igcSideAnchor`, `\igcSidePut`). |
| `src/modules/igcse-counters.sty` | Bộ đếm `igcExercise` (reset theo `chapter`) và `igcWE` (reset theo `chapter`). |
| `src/modules/igcse-frontmatter.sty` | Tiêu đề front-matter `\igcFrontTitle`, mục lục 2 cột `igctocpage` và toàn bộ macro `\igcTOC*` / `\igcUnitBlock` / `\igcChapLine` / `\igcSecLine`. |
| `src/modules/igcse-headings.sty` | Mở chương `chapteropener`, `\igcUnit`, `\extendedmark`, `\livingmaths`, `\igcSkipBefore`, `\igcTopShift`. |
| `src/modules/igcse-boxes.sty` | Hộp từ khóa `\keywords` và hộp mục tiêu học tập `\learnbox`. |
| `src/modules/igcse-figures.sty` | Hình chương `\chapterfigure`, chú thích `\igcfigcaption`, BODMAS (`\bodmasword`, `\bodmasline`), sàng `\igcsieve`, trục số `\igcnumberline`, đồ thị `igcgraph`. |
| `src/modules/igcse-math.sty` | Toán văn bản (`\igcsub`, `\igcsup`, `\igcop`, `\igcfrac`, `\igcdfrac`, `\igcexamfrac`, `\igcsqrt`, `\igculine`, `\igctherefore`, `\igcblank`, `\calckey`). |
| `src/modules/igcse-questions.sty` | Môi trường `exercise` và phân ý nhiều cột `subparts` (`\igcRowBreak`, `\igcRowGap`). |
| `src/modules/igcse-boxes-we.sty` | Ví dụ mẫu `workedexample` (`\westem`, `\wecell`, `\webox`, `\weat`, `\wecanvas`, `\welabel`, `\weitem`), `\definitiontable` (`\defrow`), `\numberbox`. |
| `src/modules/igcse-endchapter.sty` | Tổng kết `chaptersummary` (`\summarycolumn`) và đề thi `exampractice` (`\examsection`, `\examdisplay`, `\exammarks`, `\examsource`, `\pastpaper`). |

### 1.4. Ví dụ Tối thiểu Chạy ngay (MWE)
```latex
% !TEX program = lualatex
\newcommand\igcFontPath{./fonts/}
\documentclass[links]{igcsemath}

\begin{document}
\igcUnit{1}{Number}
\chapter{Reviewing number concepts}
\keywords{natural number, integer, prime number, multiple, factor}
\learnbox{Identify prime numbers and find highest common factors.}

\section{Different types of numbers}
Every \keyword{prime number} has exactly two distinct factors.
\tip{Remember that $1$ is not a prime number.}

\begin{exercise}
  \item Find the factors of $24$.
\end{exercise}
\end{document}
```

---

## PHẦN 2: TÙY CHỌN KHỞI TẠO & CẤU HÌNH TOÀN CỤC (OPTIONS & CASCADE)

### 2.1. Bảng 100% Class Options (`igcsemath.cls`)
| Tên tùy chọn | Kiểu / Giá trị | Mặc định | Tác dụng & Cảnh báo/Lỗi | Neo nguồn |
| :--- | :--- | :--- | :--- | :--- |
| `proof` | Cờ (`\ifigc@proof`) | Tắt | Chế độ kiểm định bản in sạch (tắt background art khi dựng trang proof). | `igcsemath.cls` (`L27`) |
| `debuggrid` | Cờ (`\ifigc@debuggrid`) | Tắt | Vẽ lưới tọa độ `COL14` lên toàn trang để kiểm tra căn chỉnh. | `igcsemath.cls` (`L28`) |
| `links` | Cờ (`\ifigc@links`) | Tắt | Nạp `hyperref` (`bookmarks=false, pdfborder={0 0 0}`) ở cuối preamble (`ADR-21`). | `igcsemath.cls` (`L29, L70`) |
| `lrhbold` | Cờ (`\ifigc@lrhbold`) | Tắt | Bật in đậm phần running head bên trái (`left running head bold`). | `igcsemath.cls` (`L30`) |
| `wecolumn` | Cờ (`\ifigc@wecolumn`) | Tắt | Bật chế độ cột cho hộp `workedexample`. | `igcsemath.cls` (`L31`) |
| `chaptercolor` | Số nguyên (`1..4`) | Rỗng | Ghi đè màu chương cố định (`1..4`); giá trị ngoài `1..4` phát `bad-chaptercolor`. | `igcsemath.cls` (`L32`) |
| `examtint` | Chuỗi (đã vô hiệu) | Rỗng | Không có hiệu lực: `ADR-15` cố định nền `COL33` cho mọi chương; phát `ClassWarningNoLine`. | `igcsemath.cls` (`L33, L76`) |
| `10pt`, `11pt`, `12pt` | Cờ (bị bỏ qua) | — | Bị bỏ qua kèm `ClassWarningNoLine`: cỡ chữ lấy từ token `TYP-*`. | `igcsemath.cls` (`L34–36`) |
| `oneside`, `draft` | Cờ (bị cấm) | — | Bị chặn bằng `\ClassError`: thiết kế bắt buộc 2 mặt và không có chế độ draft. | `igcsemath.cls` (`L37–38`) |

### 2.2. Cấu hình Ngữ cảnh Trang & Token
* `\igcSetPageContext[<kv>]{front|chapter|body|exam}` (`igcse-pagestyles.sty`): Chuyển đổi ngữ cảnh trang (`igcse/page`: `chapter = <int>`, `unit = <int>`). Khi `chapter` thay đổi, `unit` tự động tính bằng $\lceil n/4 \rceil$ trừ khi truyền `unit` tường minh.
* `\igcSetContext[chapter=<n>, unit=<u>]{front|chapter}` (`igcse-colors.sty`): Cập nhật màu toàn cục `igcAccent` và `igcRule` (`front` dùng `COL12`, `chapter` dùng `\igcChapterColor` / `\igcUnitColor`).

---

## PHẦN 3: NỀN TẢNG HỆ THỐNG — DESIGN TOKENS (SSOT)

### 3.1. Đơn vị & Kích thước Trang (`igcse-tokens.sty`)
* **Quy ước đơn vị (`A1`):** Mọi kích thước trong hồ sơ đặc tả dùng đơn vị `bp` (`1/72 in`, gọi là `pt` trong spec PDF).
* **Khổ giấy:** `page.w = 637.795bp`, `page.h = 799.37bp`, `bleed = 1.1bp` (`bleed.max = 2.13bp`), `margin.in = 53.86bp`, `margin.out = 48.19bp`, `frame.w = 535.74bp`, `sidebar.w = 136.06bp`, `gap.sb = 14.17bp`, `main.w = 385.52bp`.
* **Truy xuất token:** `\igcDim{<token-name>}` là lệnh **Expandable**; nếu `<token-name>` không tồn tại sẽ phát lỗi `unknown-token`.
* **Token độ dày nét (`igcse-tokens.sty`):** `\igcRulUNIT`, `\igcRulFOOT`, `\igcRulNOTE`, `\igcRulTIP`, `\igcRulTBL`, `\igcRulWE`, `\igcRulWESEP`, `\igcRulEXT`.

### 3.2. Bảng Màu CMYK Công khai (`igcse-colors.sty`)
* **Cơ bản:** `COL01` (K100), `COL02`..`COL12` (màu Unit 1–6 & Chapter 1–4), `COL13` (Trắng CMYK `0,0,0,0`).
* **Hộp & Ghi chú:** `COL14` (Rewind/Fastforward/Tip accent), `COL15` (Nền Tip/Note), `COL16`..`COL32`, `COL33`–`COL36` (nền trang Exam cố định theo `ADR-15`).
* **Chuyên biệt:** `igcKeyEdge`, `igcKeyFace` (phím máy tính `\calckey`), `igcBodmasB`, `igcBodmasO`, `igcBodmasDM`, `igcBodmasAS`, `igcGraphGrid`, `igcGraphLine`, `igcGraphDot`, và màu ngữ cảnh động `igcAccent`, `igcRule`, `igcKWbar`, `igcKWbody`.

---

## PHẦN 4: MA TRẬN BAO PHỦ & TRA CỨU NHANH 100% PUBLIC API (QUICK INDEX)

| Symbol / Môi trường | Loại | Nhóm chức năng | Cú pháp rút gọn | Mô tả 1 dòng | File nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\igcSetDim`, `\igcSetDims`, `\igcDim`, `\igcDumpTokens` | Cmd | Token SSOT | `\igcDim{main.w}` | Khai báo, truy xuất (expandable) và dump toàn bộ token kích thước | `igcse-tokens.sty` |
| `\igcSetContext` | Cmd | Colors | `\igcSetContext[chapter=2]{chapter}` | Đặt màu ngữ cảnh `igcAccent` và `igcRule` (`front` \| `chapter`) | `igcse-colors.sty` |
| `\igcFontMap`, `\igcUseTyp`, `\igcMapTyp`, `\igcTypCount`, `\igcFontMeasure`, `\igcFontProbe` | Cmd | Fonts | `\igcFontMap{Dax-Bold}{DaxOT-Bold.otf}` | Ánh xạ file font, gọi style `TYP-*`, đo chữ & kiểm tra font | `igcse-fonts.sty` |
| `\igcPageSide`, `\igcIfRecto`, `\igcMainX`, `\igcSidebarX` | Cmd | Geometry | `\igcMainX` | Truy xuất phía trang (`recto`/`verso`) và tọa độ cột hiện tại | `igcse-geometry.sty` |
| `\igcArt` | Cmd | Page Art | `\igcArt{H1}{teal}{R}` | Chèn artwork vector đầu/góc trang (`H1`, `H2`, `HL`, `C`) | `igcse-art.sty` |
| `\igcSetPageContext`, `\igcFooterLabel`, `\igcRunningHead` | Cmd | Page Styles | `\igcSetPageContext[chapter=1]{body}` | Đổi ngữ cảnh trang (`front`/`chapter`/`body`/`exam`), đặt footer & running head | `igcse-pagestyles.sty` |
| `\igcBodyMode`, `\igcParPad`, `\igcbr`, `\runin`, `\keyword`, `igcfullwidth`, `\igcPartTitle`, `\igcAckLead`, `\igcAckNote`, `\igcCredit`, `igccredits`, `acknowledgements` | Cmd / Env | Body & Ack | `\keyword{integer}` | Định dạng thân bài, từ khóa màu `COL25`, khối tràn lề & lời cảm ơn | `igcse-body.sty` |
| `igcbullet*`, `igcbullet`, `igcnumlist` | Env | Lists | `\begin{igcbullet}...\end{igcbullet}` | Danh sách dấu chấm / đánh số chuẩn khoảng cách IGCSE | `igcse-lists.sty` |
| `\rewind`, `\fastforward`, `\hint`, `\tip`, `\igcSideAt`, `\igcSideAnchor`, `\igcSidePut` | Cmd | Side Notes | `\tip{Check signs carefully.}` | 4 loại ghi chú lề trái tự xếp tránh đè bằng Lua | `igcse-sidenotes.sty` |
| `\igcFrontTitle`, `igctocpage`, `\igcTOCTitle`, `\igcTOCFront`, `\igcUnitBlock`, `\igcColumnBreak`, `\igcChapLine`, `\igcSecLine`, `\igcSup`, `\igcTOCExam`, `\igcTOCBack`, `\igcTOCBackSub`, `\igcTOCMedium`, `\igcTOC` | Cmd / Env | Frontmatter & TOC | `\begin{igctocpage}...\end{igctocpage}` | Trang tiêu đề phụ và hệ thống dàn trang Mục lục 2 cột | `igcse-frontmatter.sty` |
| `\igcUnit`, `chapteropener`, `\extendedmark`, `\igcSkipBefore`, `\igcTopShift`, `\livingmaths` | Cmd / Env | Headings | `\igcUnit{1}{Number}` | Khai báo Unit, mở chương, nhãn Extended & tinh chỉnh khoảng cách | `igcse-headings.sty` |
| `\keywords`, `\learnbox` | Cmd | Chapter Boxes | `\keywords{...}`, `\learnbox[opt]{...}` | Hộp từ khóa và hộp mục tiêu học tập đầu chương | `igcse-boxes.sty` |
| `\chapterfigure`, `\igcfigcaption`, `\bodmasword`, `\bodmasline`, `\igcsieve`, `\igcnumberline`, `\igcvector`, `\igcunderbrace`, `igcgraph`, `\igcgridlines`, `\igcxtick`, `\igcytick`, `\igcpolyline`, `\igcdots` | Cmd / Env | Figures & Graphs | `\begin{igcgraph}...\end{igcgraph}` | Hình chương, chú thích, BODMAS, sàng số, trục số, đồ thị lưới | `igcse-figures.sty` |
| `\igcsub`, `\igcsup`, `\igcop`, `\igcfrac`, `\igcdfrac`, `\igcexamfrac`, `\igcsqrt`, `\igculine`, `\igctherefore`, `\igcblank`, `\calckey` | Cmd | Text Math | `\igcfrac{a}{b}`, `\calckey{SHIFT}` | Toán văn bản không dùng `unicode-math`, phím máy tính Casio | `igcse-math.sty` |
| `exercise`, `subparts`, `\igcRowBreak`, `\igcRowGap` | Env / Cmd | Exercises | `\begin{subparts}[cols=2]...\end{subparts}` | Môi trường bài tập và phân ý nhiều cột | `igcse-questions.sty` |
| `workedexample`, `\westem`, `\welabel`, `\weitem`, `\wecell`, `\webox`, `\weat`, `\wecanvas`, `definitiontable`, `\defrow`, `\numberbox` | Env / Cmd | Worked Examples | `\begin{workedexample}...\end{workedexample}` | Hộp ví dụ mẫu nhiều ô/cột, bảng định nghĩa & ô số | `igcse-boxes-we.sty` |
| `chaptersummary`, `\summarycolumn`, `exampractice`, `\examsection`, `\examdisplay`, `\exammarks`, `\examsource`, `\pastpaper` | Env / Cmd | End of Chapter | `\begin{chaptersummary}...\end{chaptersummary}` | Trang tóm tắt 2 cột và đề luyện thi cuối chương | `igcse-endchapter.sty` |

---

## PHẦN 5: ĐẶC TẢ CHI TIẾT PUBLIC API (DETAILED REFERENCE)

### 5.1. Token, Màu sắc, Font & Điều hướng Trang (`igcse-tokens`, `igcse-colors`, `igcse-fonts`, `igcse-geometry`, `igcse-art`, `igcse-pagestyles`)

#### `\igcDim{<token>}`, `\igcSetDim{<k>}{<v>}`, `\igcSetDims{<kv-list>}`, `\igcDumpTokens`
- **Neo nguồn:** `[Source: igcse-tokens.sty :: L12–36]`
- **Đặc tính TeX:** `\igcDim` là `Expandable` • `Pure`; `\igcSetDim`/`\igcSetDims` chỉ dùng trong `igcse-tokens.sty` (khai báo trùng tên phát lỗi `duplicate-token`).

#### `\igcSetContext[<kv>]{front|chapter}` & `\igcSetPageContext[<kv>]{front|chapter|body|exam}`
- **Neo nguồn:** `[Source: igcse-colors.sty :: L117; igcse-pagestyles.sty :: L118]`
- **Mô tả:** Cập nhật màu ngữ cảnh (`igcAccent`, `igcRule`), running head và hình nền corner/header theo từng phân vùng sách. Truyền sai giá trị phát `bad-context` hoặc `Unknown page context`.

#### `\igcArt{<type>}{<tone>}{<side>}`
- **Neo nguồn:** `[Source: igcse-art.sty :: L55]`
- **Mô tả:** Chèn tệp PDF vector từ `\igcAssetPath igc-<type>-<tone>-<side>.pdf`. `<type>` phải là `H1`, `H2`, `HL`, hoặc `C` (sai loại phát `Unknown art`; thiếu file phát `Missing asset`).

#### `\igcFontMap{<psname>}{<file>}`, `\igcUseTyp{<ID>}`, `\igcMapTyp{<fn>}`, `\igcTypCount`, `\igcFontMeasure`, `\igcFontProbe`
- **Neo nguồn:** `[Source: igcse-fonts.sty :: L34, L253–291]`
- **Mô tả:** Quản lý ánh xạ file font OpenType và kiểm tra chữ ký PostScript name (phát `missing-fonts`, `psname-mismatch`, `unknown-face`, `unknown-typ`, `probe-absent`).

---

### 5.2. Văn bản, Danh sách, Ghi chú Lề & Tiêu đề (`igcse-body`, `igcse-lists`, `igcse-sidenotes`, `igcse-headings`, `igcse-frontmatter`)

#### `\igcBodyMode{front|body}`, `\igcParPad`, `\igcbr`, `\runin{<lead>}`, `\keyword{<term>}`, `igcfullwidth`, `\igcPartTitle*{<title>}`
- **Neo nguồn:** `[Source: igcse-body.sty :: L27–80]`
- **Mô tả:** `\keyword` tô đậm màu `COL25`. `\igcbr` ngắt dòng sạch trong tiêu đề TOC/Heading. `igcfullwidth` lùi lề trái về mép ngoài để tràn toàn khung `535.74bp`.

#### `\rewind{<text>}`, `\fastforward{<text>}`, `\hint{<text>}`, `\tip{<text>}`, `\igcSideAt{<dim>}`, `\igcSideAnchor{<text>}`, `\igcSidePut{<id>}{<box>}`
- **Neo nguồn:** `[Source: igcse-sidenotes.sty :: L84–193]`
- **Mô tả:** 4 lệnh ghi chú lề trái tự động lưu vị trí neo và được `igcse-sidenotes.lua` sắp xếp ở hook `shipout/before` để không chồng lấn. Nếu cuối tài liệu vẫn còn ghi chú chưa xếp xong, gói chèn thêm 1 trang và phát `PackageWarningNoLine`.

#### `\igcUnit{<1..6>}{<topic>}`, `chapteropener`, `\extendedmark{<text>}{<y>}`, `\igcSkipBefore{<dim>}`, `\igcTopShift{<dim>}`, `\livingmaths`
- **Neo nguồn:** `[Source: igcse-headings.sty :: L49–217]`
- **Mô tả:** `\igcUnit` đặt số Unit (`1..6`, ngoài khoảng phát `bad-unit`) và tên chủ đề cho trang mở chương kế tiếp.

#### Môi trường `igctocpage[<lead>]` & Lệnh TOC (`igcse-frontmatter.sty`)
- **Neo nguồn:** `[Source: igcse-frontmatter.sty :: L72–213]`
- **Mô tả:** Dàn Mục lục 2 cột cố định tọa độ (`\igcTOCTitle`, `\igcTOCFront`, `\igcUnitBlock`, `\igcColumnBreak`, `\igcChapLine`, `\igcSecLine`, `\igcTOCExam`, `\igcTOCBack`, `\igcTOCBackSub`, `\igcTOCMedium`, `\igcTOC`). Nếu dòng TOC quá rộng sẽ phát `PackageWarning` nhắc thêm `\igcbr`.

---

### 5.3. Hộp Kiến thức, Hình vẽ, Toán văn bản & Bài tập (`igcse-boxes`, `igcse-figures`, `igcse-math`, `igcse-questions`, `igcse-boxes-we`, `igcse-endchapter`)

#### `\keywords{<comma-list>}` & `\learnbox[<opt>]{<body>}`
- **Neo nguồn:** `[Source: igcse-boxes.sty :: L128, L167]`
- **Mô tả:** Hộp *Key words* và hộp *Learning objectives* tự động lấy màu theo chương hiện tại (`COL08` dùng nền `COL19`, `COL09` dùng `COL21`).

#### `\chapterfigure[<opts>]{<title>}{<content>}`, `\igcfigcaption[<w>]{<text>}`, `igcgraph[<opts>]`
- **Neo nguồn:** `[Source: igcse-figures.sty :: L54–258]`
- **Mô tả:** Chèn hình chương có bóng đổ mềm (`\igc@softshadow`) và đồ thị lưới TikZ (`\igcgridlines`, `\igcxtick`, `\igcytick`, `\igcpolyline`, `\igcdots`). Kèm các công cụ minh họa số học: `\bodmasword`, `\bodmasline`, `\igcsieve`, `\igcnumberline`, `\igcvector`, `\igcunderbrace`.

#### Nhóm Toán Văn bản (`igcse-math.sty`)
- **Lệnh:** `\igcsub{<sub>}`, `\igcsup{<sup>}`, `\igcop{<op>}`, `\igcfrac{<a>}{<b>}`, `\igcdfrac{<a>}{<b>}`, `\igcexamfrac{<a>}{<b>}`, `\igcsqrt[<idx>]{<expr>}`, `\igculine{<expr>}`, `\igctherefore`, `\igcblank`, `\calckey{<key>}`.
- **Lưu ý (`ADR-26`):** Toàn bộ toán học dùng font văn bản/ký hiệu riêng, **không** nạp `unicode-math`.

#### `exercise`, `subparts[<opts>]`, `workedexample[<opts>]`, `definitiontable`, `chaptersummary`, `exampractice`
- **Neo nguồn:** `[Source: igcse-questions.sty, igcse-boxes-we.sty, igcse-endchapter.sty]`
- **Mô tả:**
  * `exercise`: Tăng `igcExercise`, reset `igcQuestion`. Bên trong dùng `subparts` (với `\igcRowBreak`, `\igcRowGap{<dim>}`).
  * `workedexample`: Tăng `igcWE`, hỗ trợ `\westem`, `\wecell`, `\webox`, `\weat`, `\wecanvas`, `\welabel`, `\weitem`.
  * `definitiontable{<title>}{<c1>}{<c2>}{<c3>}`: Bảng 3 cột dùng `\defrow[opt]{c1}{c2}{c3}` và `\numberbox{<val>}`.
  * `chaptersummary[<title>]`: Tối đa 2 `\summarycolumn` (cột thứ 3 phát `Summary has only two columns`; tràn khung chữ phát `PackageWarning`).
  * `exampractice[<opts>]`: Dùng `\examsection`, `\examdisplay`, `\exammarks`, `\examsource`, `\pastpaper` (thiếu nguồn phát `Past paper question without a source (BR-30)`). Nếu khối `exampractice` bị tách trang sẽ phát warning hoặc error.

---

## PHẦN 6: KỊCH BẢN PHỐI HỢP THỰC CHIẾN (COMPOSITIONAL WORKFLOW RECIPES)

### 6.1. Kịch bản Chuẩn: Chương sách có Worked Example, Subparts và Side Notes
```latex
% !TEX program = lualatex
\documentclass[links, lrhbold]{igcsemath}

\begin{document}
\igcUnit{2}{Algebra}
\chapter{Algebraic expressions}
\keywords{term, coefficient, expression, simplify}
\learnbox{Substitute numbers into algebraic expressions and simplify like terms.}

\section{Using letters to represent numbers}
\rewind{Basic arithmetic rules (Chapter 1) apply to algebraic terms.}

\begin{workedexample}
  \westem{Simplify $3a + 2b - a + 5b$.}
  \wecell[Method]{3a - a + 2b + 5b = 2a + 7b}{Collect like terms.}
\end{workedexample}

\begin{exercise}
  \item Simplify each expression:
  \begin{subparts}[cols=2]
    \item $4x + 3x$
    \item $7y - 2y$
  \end{subparts}
\end{exercise}
\end{document}
```

### 6.2. Kịch bản Nâng cao: Trang Tổng kết `chaptersummary` + Đề thi `exampractice`
```latex
% !TEX program = lualatex
\documentclass[chaptercolor=2]{igcsemath}

\begin{document}
\igcSetPageContext[chapter=2]{chapter}
\begin{chaptersummary}[Summary]
  \summarycolumn{Key facts}{
    \begin{igcbullet}
      \item Like terms have identical variable powers.
    \end{igcbullet}
  }
  \summarycolumn{Examples}{
    $2x + 3x = 5x$
  }
\end{chaptersummary}

\begin{exampractice}
  \examsection{Extended}
  \pastpaper{Expand and simplify $2(x + 3) - (x - 1)$.}{Cambridge IGCSE 0580}{3}
\end{exampractice}
\end{document}
```

---

## PHẦN 7: HƯỚNG DẪN TÙY BIẾN AN TOÀN, HOOKS & RANH GIỚI NỘI BỘ

1. **Tùy biến an toàn:** Đặt `\igcFontPath` / `\igcAssetPath` trước `\documentclass`; dùng các class option hợp lệ (`proof`, `debuggrid`, `links`, `lrhbold`, `wecolumn`, `chaptercolor=1..4`) và `\igcSetPageContext` / `\igcSetContext`.
2. **Ranh giới Internal Namespace (KHÔNG gọi trực tiếp):**
   * Toàn bộ macro nội bộ mang tiền tố `\igc@*` (VD: `\igc@badoption`, `\igc@nosupport`, `\igc@ragged`, `\igc@at`, `\igc@put`, `\igc@settext`, `\igc@placeblock`, `\igc@tocput`, `\igc@examsheet`, `\igc@partsingle`) và biến expl3 `\__igc_*`, `\g__igc_*`, `\l__igc_*`, `\c__igc_*`.

---

## PHẦN 8: DANH MỤC CHẨN ĐOÁN, MÃ LỖI & XỬ LÝ SỰ CỐ (DIAGNOSTICS)

| Tệp nguồn & Dòng | Mức độ | Thông điệp | Nguyên nhân & Cách khắc phục |
| :--- | :--- | :--- | :--- |
| `igcsemath.cls` (`L14`) | `ClassError` | `LuaLaTeX is required` | Biên dịch bằng `pdfLaTeX`/`XeLaTeX`. Chuyển sang `lualatex`. |
| `igcsemath.cls` (`L22`) | `ClassWarningNoLine` | `Option '10pt/11pt/12pt' ignored: sizes come from TYP tokens` | Truyền cỡ chữ vào `\documentclass`. Bỏ các option cỡ chữ này. |
| `igcsemath.cls` (`L24`) | `ClassError` | `Option 'oneside/draft' is not supported` | Truyền `oneside` hoặc `draft`. Thiết kế bắt buộc `twoside`, không có `draft`. |
| `igcsemath.cls` (`L76`) | `ClassWarningNoLine` | `Option 'examtint' has no effect: ADR-15 keeps COL33...` | Truyền `examtint`. Theo `ADR-15`, mọi chương dùng chung `COL33`. |
| `igcse-tokens.sty` (`L8–9`) | Error (`\msg_error`) | `Unknown design token` / `Design token defined twice` | Gọi `\igcDim` với tên sai hoặc định nghĩa trùng token. |
| `igcse-colors.sty` (`L10–13`) | Error (`\msg_error`) | `bad-unit` / `bad-chapter` / `bad-chaptercolor` / `bad-context` | Truyền sai miền giá trị (`unit` ngoài `1..6`, `chaptercolor` ngoài `1..4`, context khác `front|chapter`). |
| `igcse-fonts.sty` (`L18–28`) | Error / Warning | `missing-fonts`, `psname-mismatch`, `unknown-face`, `unknown-typ`, `probe-absent` | Thiếu file font trong `\igcFontPath`, sai PostScript name, hoặc gọi sai mã `TYP-*`. |
| `igcse-art.sty` (`L42, L60`) | `PackageError` | `Missing asset` / `Unknown art` | Thiếu file PDF artwork hoặc truyền loại art khác `{H1, H2, HL, C}`. |
| `igcse-pagestyles.sty` (`L133`) | `PackageError` | `Unknown page context` | Truyền context khác `{front, chapter, body, exam}` vào `\igcSetPageContext`. |
| `igcse-frontmatter.sty` (`L48, L98`) | `PackageWarning` | `TOC line is ... wide; add \igcbr` / `Unit ... using COL01` | Dòng mục lục quá rộng (thêm `\igcbr`) hoặc số Unit > 6 (`BR-03`). |
| `igcse-sidenotes.sty` (`L260`) | `PackageWarningNoLine` | `Side notes left over: adding a page at end of document` | Còn ghi chú lề chưa xếp kịp trước khi kết thúc tài liệu; tự động đẩy sang trang cuối. |
| `igcse-endchapter.sty` (`L58, L79, L203, L245, L249`) | Error / Warning | `Summary has only two columns`; `Summary column runs past...`; `Past paper question without a source (BR-30)`; `Examination practice split/needs...` | Tạo quá 2 `\summarycolumn`, tràn khung Summary, thiếu `\examsource` ở `\pastpaper`, hoặc `exampractice` bị tách trang. |

---

## PHẦN 9: NHẬT KÝ ĐỐI SOÁT SPEC vs. CODE & BẢO TOÀN ĐỘ KHỚP (RECONCILIATION LOG)

* **Nguồn đối soát:** `src/igcsemath.cls`, 18 mô-đun `src/modules/igcse-*.sty`, `src/lua/igcse-sidenotes.lua`, và hồ sơ `design/igcse_math_*.md`.
* **Điểm chốt kỹ thuật:**
  * `ADR-05` & `ADR-26`: Toán học xử lý hoàn toàn qua font văn bản & `igcse-math.sty` (không nạp `unicode-math`); fallback ký hiệu khi thiếu font phụ (`probe-absent`).
  * `ADR-15`: Nền trang `exampractice` cố định `COL33` cho mọi chương (tùy chọn `examtint` giữ lại làm no-op kèm cảnh báo).
  * `ADR-21`: Tùy chọn `links` nạp `hyperref` cuối cùng với `bookmarks=false` và không vẽ khung viền liên kết.
* **Trạng thái:** Đồng bộ 100% giữa mã nguồn `v0.1` và bộ đặc tả thiết kế `igcse_math_*`.

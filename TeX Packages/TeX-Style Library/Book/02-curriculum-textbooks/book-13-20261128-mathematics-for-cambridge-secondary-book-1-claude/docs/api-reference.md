# TÀI LIỆU THAM CHIẾU API: `mcs` (`book-13`)

> **Trạng thái tài liệu:** Chuẩn sản xuất (`Code-Is-Truth & Zero-Drift`).  
> **Nguồn chân lý mã nguồn:** `src/mcs.cls` (`v0.1`), 10 mô-đun `src/modules/mcs-*.sty` và 3 tệp định nghĩa `src/def/mcs-*.def`.  
> **Hồ sơ đối soát:** `design/master-spec.md`, `docs/adr/ADR-001`..`004`, `reviews/rev-001_2026-11-29_qa-audit.md`.

---

<!-- API-CANONICAL-MAP:START -->
> **Hồ sơ chuẩn hóa:** Mã dự án `book-13` · Gói/Lớp `mcs` · Loại: Class (`.cls`) · Engine: LuaLaTeX · Tiền tố API: `\mcs...`

### Bảng Ánh xạ 9 Nhóm Chức năng Chuẩn (Canonical API Map)

| Nhóm chức năng chuẩn | Lệnh / Môi trường tương ứng trong gói |
| :--- | :--- |
| 1. Cấu hình động (`setup`) | `\mcsTheme`, `\mcsRunningTitle`, `\mcsRunningChapter`, `\mcsSetMetric`, `\mcsDeclareFace`, `\mcsDeclareType` |
| 2. Trang bìa / Đầu sách (`frontmatter` / `cover`) | `\mcsTocPage`, `\mcsTocUnit`, `\mcsTocChapter`, `\mcsTocSection`, `\mcsIndexPage` |
| 3. Mở chương / Chủ đề / Đề thi (`opener`) | `\mcsChapterOpener`, `\mcsHero` |
| 4. Mục tiêu / Yêu cầu cần đạt (`objectives`) | `\mcsOpenBox`, `\mcsOpenBoxTwo` |
| 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`) | `\mcsUnitHeading`, `\mcsIntroRhythm` |
| 6. Ví dụ mẫu (`example`) | `mcsexample` |
| 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`) | `mcsexercise`, `\mcsq`, `\mcsp` |
| 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`) | `\mcsSolution`, `\mcskey` |
| 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`) | `\mcsnote`, `\mcsbubble`, `\mcsNoteLabel`, `\mcsSignature`, `mcsdual` |
<!-- API-CANONICAL-MAP:END -->

## PHẦN 1: TỔNG QUAN HỆ THỐNG, KIẾN TRÚC & QUICK START

### 1.1. Thông tin định danh
* **Tên lớp tài liệu (Document Class):** `mcs` (`2026/11/29 v0.1 mcs textbook class`), kế thừa `book` (`10pt, twoside, openany`).
* **Loại hệ thống:** **Loại A — Lớp Thiết kế Sách Giáo khoa Toán Trung học (Textbook Design System)** theo mẫu *Mathematics for Cambridge Secondary Book 1*, chuẩn hóa mọi kích thước theo đơn vị tỷ lệ **`U = \paperwidth / 1104`** (`ADR-003`).
* **Phạm vi ứng dụng:** Sách giáo khoa Toán THCS với 2 khổ giấy (`210×275 mm` hoặc `195×255 mm`), bảng màu động theo theme (`front`, `ch1`, `ch2`, `ch3`, `back`), trang trí viền/tab/folio tự động ở background, mục lục 2 cột `mcsTocPage`, hộp `mcsexample`/`mcscallout`/`mcsdual`/`mcsclipping`, bảng dữ liệu & dụng cụ đo trực quan (`mcsnumberline`, `mcsdial`, `mcsthermometer`, `mcsruler`), mở chương `mcsChapterOpener`, và chỉ mục cuối sách `mcsIndexPage`.

### 1.2. Yêu cầu Môi trường & Đồ thị Phụ thuộc
* **Engine bắt buộc:** **LuaLaTeX** (`\RequireLuaTeX` theo `ADR-001`; `XeLaTeX` và `pdfLaTeX` không được hỗ trợ).
* **LaTeX Kernel tối thiểu:** `2022/06/01` (sử dụng `\DeclareKeys` và `\ProcessKeyOptions`).
* **Thứ tự nạp 10 mô-đun cố định trong `mcs.cls`:**
  1. `mcs-core` (nạp `mcs-metrics.def`, `mcs-colors.def`, `mcs-fontprofile-free.def`) $\to$ `geometry`
  2. `mcs-pagedeco` $\to$ `mcs-headings` $\to$ `mcs-toc` $\to$ `mcs-lists`
  3. `mcs-math-figures` $\to$ `mcs-exercises` $\to$ `mcs-boxes` $\to$ `mcs-opener` $\to$ `mcs-index`

### 1.3. Bản đồ Kiến trúc Mô-đun
| Tệp nguồn | Vai trò kiến trúc |
| :--- | :--- |
| `src/mcs.cls` | Lớp chính: yêu cầu LuaLaTeX, xử lý tùy chọn `trim`, cấu hình `geometry` từ `\mcsD`, nạp 10 mô-đun. |
| `src/modules/mcs-core.sty` | Lõi đơn vị `U`, truy xuất metric `\mcsM` / `\mcsD`, khai báo mặt chữ `\mcsDeclareFace` / `\mcsDeclareType` / `\mcsType`, chuyển theme `\mcsTheme`, `\mcsTextSup`. |
| `src/modules/mcs-pagedeco.sty` | Dải màu đầu trang, tab chạy lề ngoài, số trang có quầng trắng (`\mcsRunningTitle`, `\mcsRunningChapter`), reset bộ đếm theo chương. |
| `src/modules/mcs-headings.sty` | `\mcsHero`, `\mcsUnitHeading`, `\mcsSection`, `\mcsSubsection`, `\mcsMinor`. |
| `src/modules/mcs-toc.sty` | Trang mục lục 2 cột `\mcsTocPage` cùng `\mcsTocChapter`, `\mcsTocSection`, `\mcsTocClosing`, `\mcsTocUnit`, `\mcsTocBack`, `\mcsTocGap`. |
| `src/modules/mcs-lists.sty` | Nhịp giới thiệu `\mcsIntroRhythm`, chia 2 cột `\mcsColumns`, danh sách `mcsbullets` / `mcsdots`, `\mcsAdjust`, `\mcsFeature`, `\mcsRunIn`, `\mcsNoteLabel`, `\mcsSignature`. |
| `src/modules/mcs-math-figures.sty` | Dấu âm `\ng`, ô trống `\mcsBlank`, phím `\mcskey`, bảng `mcsdatatable` / `mcsgridtable`, bong bóng `\mcsbubble`, `\mcsaxistable`, `\mcsnumberline`, `\mcsjump`, `\mcscellgrid`, `\mcsdial`, `\mcsthermometer`, `\mcsruler`, `\mcsnote`. |
| `src/modules/mcs-exercises.sty` | Khối bài tập `mcsexercise`, `\mcsLead`, câu hỏi `\mcsq`, lưới ý `mcsparts` (`\mcsp`, `\mcsmore`, `\mcsnewrow`), ô câu hỏi `\mcsQBox`. |
| `src/modules/mcs-boxes.sty` | Ví dụ `mcsexample` (`\mcsSolution`, `\mcsDotLeader`), hộp gọi chú `mcscallout` (`\mcsboxpart`, `\mcsboxhead`, `\mcsurl`), `mcsclipping`, bảng đôi `mcsdual` (`\mcsPair`). |
| `src/modules/mcs-opener.sty` | Trang mở chương `\mcsChapterOpener`, hộp mục tiêu `\mcsOpenBox` / `\mcsOpenBoxTwo`, `mcsdashes`, `\mcsPinnedPhoto`. |
| `src/modules/mcs-index.sty` | Trang chỉ mục nhiều cột `\mcsIndexPage`, `\mcsentry`, `\mcsseealso`, `\mcsindexgap`, `\mcsindexragged`. |
| `src/def/mcs-*.def` | SSOT màu (`mcs-colors.def`), số đo `U` (`mcs-metrics.def`) và hồ sơ font miễn phí (`mcs-fontprofile-free.def`). |

### 1.4. Ví dụ Tối thiểu Chạy ngay (MWE)
```latex
% !TEX program = lualatex
\documentclass[trim=210x275]{mcs}

\begin{document}
\mcsTheme{ch1}
\mcsChapterOpener{1}{Whole numbers}
\mcsOpenBox{What you will learn}{Objectives}{%
  \begin{mcsbullets}
    \item Understand place value and ordering of whole numbers.
  \end{mcsbullets}
}

\mcsSection{1.1}{Place value}
\begin{mcsexample}
  Write the value of the digit $4$ in $34\,500$.
  \mcsSolution
  The digit $4$ is in the thousands column, so its value is $4000$.
\end{mcsexample}

\begin{mcsexercise}[title={Exercise 1A}]
  \mcsq{State the value of $7$ in $72\,105$.}
\end{mcsexercise}
\end{document}
```

---

## PHẦN 2: TÙY CHỌN KHỞI TẠO & CẤU HÌNH TOÀN CỤC (OPTIONS & CASCADE)

### 2.1. Bảng 100% Class Options (`mcs.cls`)
| Tên tùy chọn | Giá trị hợp lệ | Mặc định | Tác dụng & Ghi chú | Neo nguồn |
| :--- | :--- | :--- | :--- | :--- |
| `trim` | `210x275` \| `195x255` | `210x275` | Chọn khổ giấy làm việc (mm). Mọi kích thước theo `U = \paperwidth/1104` tự động co giãn tỷ lệ theo khổ giấy (`ADR-003`). | `mcs.cls` (`L11–15`) |

### 2.2. Cấu hình Toàn cục & Thứ tự Ưu tiên
1. **Khổ giấy Class Option (`trim=210x275|195x255`)** $\to$
2. **File SSOT (`src/def/mcs-metrics.def`, `mcs-colors.def`, `mcs-fontprofile-free.def`)** $\to$
3. **Chuyển ngữ cảnh Theme (`\mcsTheme{front|ch1|ch2|ch3|back}`)** (đặt lại `mcsBase`, `mcsAccent`, `mcsPanel`, `mcsCheck`, `mcsPattern` toàn cục và sang trang `\clearpage`) $\to$
4. **Tùy chọn cục bộ trên từng lệnh/môi trường** (`mcsexercise[...]`, `mcsdual[...]`, `mcsIndexPage[...]`, `mcsOpenBox[...]`).

---

## PHẦN 3: NỀN TẢNG HỆ THỐNG — DESIGN TOKENS (SSOT)

### 3.1. Hệ Đơn vị Tỷ lệ `U` (`mcs-core.sty`, `ADR-003`)
* **Định nghĩa:** `\mcsU = \paperwidth / 1104` (tương ứng ảnh mẫu rộng `1104 px`).
* **Truy xuất metric:**
  * `\mcsM{<key>}`: Trả về số thuần theo đơn vị `U` (từ `mcs-metrics.def`).
  * `\mcsD{<key>}`: Trả về `<dimen>` (`\dimexpr\mcsM{<key>}\mcsU\relax`).
  * `\mcsSetMetric{<key>}{<value>}`: Đăng ký hoặc ghi đè giá trị metric.

### 3.2. Bảng Màu Công khai (`src/def/mcs-colors.def` & `mcs-core.sty`)
* **Màu tĩnh (`mcs-col-01`..`mcs-col-18`+):** `mcs-col-01` (`#FFDE2F`), `mcs-col-02` (`#015584`), `mcs-col-03` (`#000000`), `mcs-col-04` (`#FFFFFF`), `mcs-col-05` (`#A8CF3E`), `mcs-col-06` (`#FAA725`), `mcs-col-07` (`#234CA2`), `mcs-col-08` (`#5AC6C8`), `mcs-col-09` (`#B83135`), `mcs-col-10` (`#E3DEDB`), `mcs-col-11` (`#8AC5DD`), `mcs-col-12` (`#C2DFED`), `mcs-col-13` (`#B7DDC8`), `mcs-col-14` (`#BD2934`), `mcs-col-15` (`#352065` — Technology & URL), `mcs-col-16` (`#CBC8DD`), `mcs-col-17` (`#008FBA` — Investigation), `mcs-col-18`+.
* **Màu ngữ cảnh động (cập nhật bởi `\mcsTheme`):** `mcsBase`, `mcsAccent`, `mcsPanel` (`42%`), `mcsCheck` (`23%`), `mcsPattern` (`81%`).

---

## PHẦN 4: MA TRẬN BAO PHỦ & TRA CỨU NHANH 100% PUBLIC API (QUICK INDEX)

| Symbol / Môi trường | Loại | Nhóm chức năng | Cú pháp rút gọn | Mô tả 1 dòng | File nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\mcsU`, `\mcsSetMetric`, `\mcsM`, `\mcsD`, `\mcsDeclareFace`, `\mcsDeclareType`, `\mcsType`, `\mcsTheme`, `\mcsTextSup` | Cmd | Core & Tokens | `\mcsD{geo/inner}`, `\mcsTheme{ch1}` | Đơn vị `U`, truy xuất metric, khai báo font/type, đổi theme màu | `mcs-core.sty` |
| `\mcsRunningTitle`, `\mcsRunningChapter` | Cmd | Page Deco | `\mcsRunningChapter{1}{Numbers}` | Đặt tiêu đề chạy, đổi chương và reset bộ đếm chương | `mcs-pagedeco.sty` |
| `\mcsHero`, `\mcsUnitHeading`, `\mcsSection`, `\mcsSubsection`, `\mcsMinor` | Cmd | Headings | `\mcsSection{1.1}{Title}` | Tiêu đề Hero (`outline`/`filled`), Unit, Section, Subsection, Minor | `mcs-headings.sty` |
| `\mcsTocPage`, `\mcsTocGap`, `\mcsTocChapter`, `\mcsTocSection`, `\mcsTocClosing`, `\mcsTocUnit`, `\mcsTocBack` | Cmd | Table of Contents | `\mcsTocPage{T}{L}{R}` | Dàn trang Mục lục 2 cột và các dòng chương/mục/đơn vị | `mcs-toc.sty` |
| `\mcsIntroRhythm`, `\mcsAdjust`, `\mcsColumns`, `mcsbullets`, `mcsdots`, `\mcsFeature`, `\mcsRunIn`, `\mcsNoteLabel`, `\mcsSignature` | Cmd / Env | Columns & Lists | `\mcsColumns{col1}{col2}` | Nhịp đầu sách, 2 cột cân bằng, danh sách tròn/chấm, chữ ký | `mcs-lists.sty` |
| `\ng`, `\mcsBlank`, `mcsdatatable`, `mcsgridtable`, `\mcsbubble`, `\mcskey`, `\mcsaxistable`, `\mcsnumberline`, `\mcsjump`, `\mcscellgrid`, `\mcsdial`, `\mcsthermometer`, `\mcsruler`, `\mcsnote` | Cmd / Env | Math & Diagrams | `\mcsnumberline{...}`, `\mcskey{MODE}` | Dấu âm, ô trống, bảng dữ liệu, bong bóng và 6 hình cụ minh họa | `mcs-math-figures.sty` |
| `mcsexercise`, `\mcsLead`, `\mcsq`, `mcsparts`, `\mcsp`, `\mcsmore`, `\mcsnewrow`, `\mcsQBox` | Env / Cmd | Exercises | `\begin{mcsexercise}...\end{mcsexercise}` | Khối bài tập, câu hỏi (thường/`extend`/`challenge`) và lưới phân ý | `mcs-exercises.sty` |
| `mcsexample`, `\mcsSolution`, `\mcsDotLeader`, `mcscallout`, `\mcsboxpart`, `\mcsboxhead`, `\mcsurl`, `mcsclipping`, `mcsdual`, `\mcsPair` | Env / Cmd | Content Boxes | `\begin{mcsdual}[part=only]...\end{mcsdual}` | Ví dụ giải mẫu, hộp gọi chú (`tech`/`invest`/`activity`), bảng đôi | `mcs-boxes.sty` |
| `\mcsChapterOpener`, `\mcsOpenBox`, `\mcsOpenBoxTwo`, `mcsdashes`, `\mcsPinnedPhoto` | Cmd / Env | Chapter Opener | `\mcsChapterOpener{1}{Title}` | Trang mở chương, hộp mục tiêu 1–2 cột, gạch ngang và ảnh ghim | `mcs-opener.sty` |
| `\mcsIndexPage`, `\mcsentry`, `\mcsseealso`, `\mcsindexgap`, `\mcsindexragged` | Cmd | Index | `\mcsIndexPage{T}{C1}{C2}{C3}{C4}` | Trang chỉ mục nhiều cột và các dòng mục/tham chiếu chéo | `mcs-index.sty` |

---

## PHẦN 5: ĐẶC TẢ CHI TIẾT PUBLIC API (DETAILED REFERENCE)

### 5.1. Lõi, Trang trí & Tiêu đề (`mcs-core`, `mcs-pagedeco`, `mcs-headings`, `mcs-toc`, `mcs-lists`)

#### `\mcsM{<key>}`, `\mcsD{<key>}`, `\mcsTheme{<name>}`, `\mcsType{<style>}`
- **Neo nguồn:** `[Source: mcs-core.sty :: L18–87]`
- **Mô tả:** `\mcsM` trả về giá trị số theo `U`, `\mcsD` trả về độ dài `<dimen>`. `\mcsTheme{<name>}` sang trang (`\clearpage`) và áp dụng bộ màu `front`, `ch1`, `ch2`, `ch3`, hoặc `back` (sai tên phát `\PackageError`). `\mcsType{<style>}` kích hoạt kiểu chữ đã khai báo trong `mcs-fontprofile-free.def` (sai tên phát `\PackageError`).

#### `\mcsRunningTitle{<title>}` & `\mcsRunningChapter{<num>}{<title>}`
- **Neo nguồn:** `[Source: mcs-pagedeco.sty :: L13–15]`
- **Mô tả:** Sang trang và cập nhật trang trí background (dải màu, tab lề, folio). `\mcsRunningChapter` tự động reset 3 bộ đếm: `mcssection`, `mcsexample`, `mcsexercise`.

#### `\mcsHero[<style>]{<title>}`, `\mcsSection[<x-U>]{<num>}{<title>}`, `\mcsSubsection{<title>}`, `\mcsMinor{<title>}`, `\mcsUnitHeading{<title>}`
- **Neo nguồn:** `[Source: mcs-headings.sty :: L10–53]`
- **Mô tả:** `\mcsHero` nhận `[outline]` (mặc định) hoặc `[filled]` (sai style phát `\PackageError`). `\mcsSection` đặt số mục và tên mục tại vị trí `[#1]` (mặc định `sec/label`).

#### `\mcsTocPage[<first-y>]{<title>}{<left>}{<right>}` & Lệnh TOC (`mcs-toc.sty`)
- **Neo nguồn:** `[Source: mcs-toc.sty :: L15–90]`
- **Lệnh con:** `\mcsTocChapter{<num>}{<title>}{<page>}`, `\mcsTocSection{<code>}{<title>}{<page>}`, `\mcsTocClosing{<title>}{<page>}`, `\mcsTocUnit{<title>}{<page>}`, `\mcsTocBack{<title>}{<page>}`, `\mcsTocGap`. Gọi các lệnh mục lục ngoài `\mcsTocPage` phát `\PackageError`. Cột tràn vùng thân phát `ClassWarning`.

#### `\mcsColumns[<first-y>]{<col1>}{<col2>}`, `mcsbullets`, `mcsdots`, `\mcsIntroRhythm`, `\mcsAdjust{<U>}`, `\mcsFeature{<lead>}`, `\mcsRunIn{<lead>}`, `\mcsNoteLabel{<text>}`, `\mcsSignature{<text>}`
- **Neo nguồn:** `[Source: mcs-lists.sty :: L13–117]`
- **Mô tả:** `mcsbullets` hỗ trợ tối đa 2 cấp lồng nhau (cấp thứ 3 phát `\PackageError{mcs-lists}{Chỉ hỗ trợ hai cấp dấu đầu dòng}`).

---

### 5.2. Toán học, Bảng biểu, Dụng cụ Đo & Bài tập (`mcs-math-figures`, `mcs-exercises`)

#### Toán & Minh họa (`mcs-math-figures.sty`)
- **Neo nguồn:** `[Source: mcs-math-figures.sty :: L29–287]`
- **Lệnh & Môi trường:**
  * `\ng` (dấu âm thu gọn), `\mcsBlank` (ô trống điền số), `\mcskey{<label>}` (phím máy tính).
  * `mcsdatatable[<type>]{<col-spec>}{<header>}{<body>}` & `mcsgridtable{<col-spec>}{<header>}{<body>}`.
  * `\mcsbubble[<type>][<y>]{...}` (bong bóng thoại/gợi ý), `\mcsnote[<x>]{<text>}`.
  * Hình vẽ tham số hóa: `\mcsaxistable`, `\mcsnumberline`, `\mcsjump`, `\mcscellgrid`, `\mcsdial`, `\mcsthermometer`, `\mcsruler`.

#### `mcsexercise[<kv>]`, `\mcsq[<kind>]{<stem>}`, `mcsparts[<kv>]{<cols>}`
- **Neo nguồn:** `[Source: mcs-exercises.sty :: L18–179]`
- **Key `mcs/exercise`:** `title`, `suffix`, `continued` (flag), `full` (flag), `height` (`0`), `digits` (`1`).
- **Câu hỏi & Ý:** `\mcsq` chỉ dùng trong `mcsexercise` (ngoài môi trường phát `\PackageError`); `[#1]` nhận `extend` (`16A`) hoặc `challenge` (`16B`). Bên trong `mcsparts` dùng `\mcsp{<text>}` cho từng ô, `\mcsmore{<text>}` cho dòng trải ngang, `\mcsnewrow` để xuống hàng sớm, và `\mcsQBox*` để tạo ô câu hỏi.

---

### 5.3. Hộp Kiến thức, Mở Chương & Chỉ mục (`mcs-boxes`, `mcs-opener`, `mcs-index`)

#### `mcsexample[<min-h>]`, `\mcsSolution`, `\mcsDotLeader`
- **Neo nguồn:** `[Source: mcs-boxes.sty :: L16–90]`
- **Mô tả:** Hộp *Example* tự tăng `mcsexample`. `\mcsSolution` chỉ dùng bên trong `mcsexample` (ngoài môi trường phát `\PackageError`). Nếu nội dung cao hơn khung đã khai sẽ phát `ClassWarning`.

#### `mcscallout[<width>]{<kind>}`, `\mcsboxpart{<label>}{<text>}`, `\mcsboxhead{<text>}`, `\mcsurl{<url>}`, `mcsclipping`
- **Neo nguồn:** `[Source: mcs-boxes.sty :: L110–189]`
- **Mô tả:** `[#1]` nhận `column` (mặc định) hoặc `full`; `{#2}` nhận `tech`, `invest`, hoặc `activity` (sai loại/bề rộng phát `\PackageError`). `\mcsurl` in địa chỉ web màu `mcs-col-15` không gạch chân.

#### `mcsdual[<kv>]` & `\mcsPair*[<extra>][<gap>]{<left>}{<right>}`
- **Neo nguồn:** `[Source: mcs-boxes.sty :: L243–400]`
- **Key `mcs/dual`:** `part` (`only|first|middle|last`, sai giá trị hoặc tách mảnh thiếu mảnh đầu phát `\PackageError`), `top`, `left`, `width`, `split`, `tab`, `lefthead`, `righthead`, `bottom`, `next`, `righttext`, `rightnum`, `tabwidth`, `tabup`, `tabshift`, `head`, `norules`.
- **Ràng buộc:** `\mcsPair` chỉ dùng trong `mcsdual` (dùng `*` để không tăng bộ đếm `mcsdualq`). `mcsdual` rỗng hoặc tràn vùng thân sẽ phát `\PackageError`.

#### `\mcsChapterOpener[<num-w>][<shift>]{<num>}{<title>}`, `\mcsOpenBox[<kv>]{<title>}{<label>}{<body>}`, `\mcsOpenBoxTwo`, `mcsdashes`, `\mcsPinnedPhoto`
- **Neo nguồn:** `[Source: mcs-opener.sty :: L21–170]`
- **Key `mcs/openbox`:** `bottom` (`0`), `first` (`open/first`). Nếu hộp mở chương tràn đáy hoặc tràn ra ngoài thẻ trắng sẽ phát `\PackageError`.

#### `\mcsIndexPage[<kv>]{<title>}{<c1>}{<c2>}{<c3>}{<c4>}`, `\mcsentry[<0|1|2>]{<text>}`, `\mcsseealso[<lvl>]{<ref>}`, `\mcsindexgap`, `\mcsindexragged`
- **Neo nguồn:** `[Source: mcs-index.sty :: L11–84]`
- **Key `mcs/index`:** `top` (`idx/top`), `bottom` (`0`). `\mcsentry` chỉ nhận cấp `0`, `1`, `2` (cấp khác phát `\PackageError`). Cột chỉ mục tràn vùng thân hoặc thấp hơn đáy phát `\PackageError`.

---

## PHẦN 6: KỊCH BẢN PHỐI HỢP THỰC CHIẾN (COMPOSITIONAL WORKFLOW RECIPES)

### 6.1. Kịch bản Chuẩn: Trang Chương + Hộp Callout + Bảng Dữ liệu + Bài tập
```latex
% !TEX program = lualatex
\documentclass[trim=210x275]{mcs}

\begin{document}
\mcsTheme{ch2}
\mcsChapterOpener{2}{Expressions and formulae}
\mcsOpenBoxTwo{Objectives}{Key ideas}{%
  \begin{mcsbullets}
    \item Simplify linear expressions.
  \end{mcsbullets}
}{%
  \begin{mcsbullets}
    \item Substitute values into formulae.
  \end{mcsbullets}
}

\mcsSection{2.1}{Constructing expressions}
\begin{mcscallout}[column]{invest}
  \mcsboxhead{Investigating patterns}
  \mcsboxpart{1}{Count the matchsticks in each term.}
\end{mcscallout}

\begin{mcsexercise}[title={Exercise 2A}]
  \mcsq[extend]{Write an expression for $n$ triangles.}
  \begin{mcsparts}{2}
    \mcsp{$n=5$} \mcsp{$n=10$}
  \end{mcsparts}
\end{mcsexercise}
\end{document}
```

### 6.2. Kịch bản Nâng cao: Panel Đôi (`mcsdual`) + Chỉ mục 4 Cột (`mcsIndexPage`)
```latex
% !TEX program = lualatex
\documentclass[trim=195x255]{mcs}

\begin{document}
\mcsTheme{ch1}
\begin{mcsdual}[part=only, lefthead={Question}, righthead={Hint}]
  \mcsPair{Calculate $-3 \times 4$.}{Use \ng 3 in your working.}
\end{mcsdual}

\mcsTheme{back}
\mcsIndexPage[bottom=900]{Index}{%
  \mcsentry[0]{algebra, 24}
  \mcsentry[1]{expressions, 25}
  \mcsseealso[1]{formulae}
}{%
  \mcsentry[0]{factors, 12}
}{%
  \mcsentry[0]{integers, 8}
}{%
  \mcsentry[0]{place value, 6}
}
\end{document}
```

---

## PHẦN 7: HƯỚNG DẪN TÙY BIẾN AN TOÀN, HOOKS & RANH GIỚI NỘI BỘ

1. **Tùy biến an toàn:** Đổi khổ qua option `trim=210x275|195x255`; đổi màu/metric/font thông qua 3 file SSOT trong `src/def/mcs-*.def` hoặc `\mcsSetMetric` trước khi dựng nội dung.
2. **Ranh giới Internal Namespace (KHÔNG gọi trực tiếp):**
   * Toàn bộ lệnh/biến nội bộ mang tiền tố `\mcs@*` (VD: `\mcs@paperw`, `\mcs@drawexample`, `\mcs@callgap`, `\mcs@dualput`, `\mcs@resetchapter`, `\mcs@drawband`, `\mcs@drawtab`, `\mcs@idxplace`, `\mcs@openqueue`) và `\l_mcs_*` / `\g_mcs_*`.
   * Các bộ đếm nội bộ phụ trợ và cờ `\ifmcs@*`.

---

## PHẦN 8: DANH MỤC CHẨN ĐOÁN, MÃ LỖI & XỬ LÝ SỰ CỐ (DIAGNOSTICS)

| Tệp nguồn & Dòng | Mức độ | Thông điệp chính xác | Nguyên nhân & Cách khắc phục |
| :--- | :--- | :--- | :--- |
| `mcs-core.sty` (`L34, L49, L87`) | `PackageError` | `Mặt chữ '#' chưa khai báo` / `Kiểu chữ '#' chưa khai báo` / `Bộ màu '#' không tồn tại` | Dùng mặt/kiểu chữ chưa có trong `mcs-fontprofile-free.def` hoặc gọi `\mcsTheme` ngoài `{front, ch1, ch2, ch3, back}`. |
| `mcs-pagedeco.sty` (`L74`) | `ClassWarning` | `Chữ trên tab chạy dài hơn bề rộng tab` | Tiêu đề tab quá dài; rút ngắn chuỗi truyền vào `\mcsRunningTitle`/`\mcsRunningChapter`. |
| `mcs-headings.sty` (`L56, L69`) | Error / Warning | `Kiểu tiêu đề '#' không có` (`mcsHero`); `Tiêu đề lớn dài hơn hộp` | Chỉ dùng `outline` hoặc `filled` cho `\mcsHero`, hoặc rút gọn tiêu đề. |
| `mcs-toc.sty` (`L41, L54`) | Warning / Error | `Cột # của mục lục tràn quá vùng thân`; `Mục của mục lục phải nằm trong \mcsTocPage` | Cân đối lại 2 cột trong `\mcsTocPage` và luôn đặt `\mcsToc*` bên trong `\mcsTocPage`. |
| `mcs-lists.sty` (`L54, L76`) | Warning / Error | `Cột # tràn quá vùng thân`; `Chỉ hỗ trợ hai cấp dấu đầu dòng` | Giảm nội dung cột hoặc không lồng `mcsbullets` quá 2 cấp. |
| `mcs-exercises.sty` (`L93`) | `PackageError` | `\mcsq chỉ dùng trong mcsexercise` | Đặt `\mcsq` bên trong môi trường `mcsexercise`. |
| `mcs-boxes.sty` (`L37, L76, L113, L116, L286, L294, L361, L403, L408, L414`) | Warning / Error | Cảnh báo tràn `mcsexample`; lỗi `\mcsSolution` ngoài `mcsexample`, loại/rộng `mcscallout`, mảnh `mcsdual` (`only/first/middle/last`), `\mcsPair` ngoài `mcsdual`, `mcsdual` rỗng hoặc tràn đáy/vùng thân | Tuân thủ đúng ngữ cảnh môi trường và chia `mcsdual` bằng `part=first`/`middle`/`last` khi hộp quá cao. |
| `mcs-opener.sty` (`L33, L118, L123`) | Warning / Error | `Tên chương dài hơn thẻ`; `Nội dung hộp mở chương cao quá đáy` / `ra ngoài thẻ trắng` | Rút ngắn tên chương hoặc nội dung `\mcsOpenBox`/`\mcsOpenBoxTwo`. |
| `mcs-index.sty` (`L14, L79, L84`) | `PackageError` | `Cấp mục '#' không có` (`0, 1, 2`); `Cột chỉ mục # tràn vùng thân` / `thấp hơn đáy` | Chỉ dùng cấp `0, 1, 2` ở `\mcsentry` và phân bổ lại mục giữa 4 cột. |

---

## PHẦN 9: NHẬT KÝ ĐỐI SOÁT SPEC vs. CODE & BẢO TOÀN ĐỘ KHỚP (RECONCILIATION LOG)

* **Nguồn đối soát:** `src/mcs.cls`, 10 mô-đun `src/modules/mcs-*.sty`, `src/def/mcs-*.def`, `docs/adr/ADR-001`..`004`, và `reviews/rev-001_2026-11-29_qa-audit.md`.
* **Các điểm điều chỉnh từ ADR vào Code:**
  * `ADR-001`: Chốt `LuaLaTeX` là engine duy nhất (`\RequireLuaTeX`).
  * `ADR-002`: Đổi tên class thành `mcs` và tách token ra `src/def/mcs-*.def`.
  * `ADR-003`: Khổ làm việc mặc định `210×275 mm` (hỗ trợ tùy chọn `trim=195x255`), đơn vị tỷ lệ `1U = \paperwidth/1104`.
  * `ADR-004`: Hồ sơ font miễn phí (`Alfa Slab One` cho chữ trắng trên tab, `Roboto Slab Bold` cho tiêu đề, `Libre Franklin` cho sans, `TeX Gyre Termes` cho Times, `Comic Neue` cho viết tay).
* **Lưu ý kiểm toán (`rev-001`):** M0–M5 đạt cổng kiểm toán; M6–M10 (`boxes`, `dual`, `opener`, `index`, `chapter`) vẫn đang ở trạng thái nghiệm thu số liệu đo (chưa chốt toàn bộ ngoại lệ pixel). Tài liệu API này phản ánh chính xác 100% bề mặt mã nguồn hiện hành.

# TÀI LIỆU THAM CHIẾU API: `igcsebook` (`book-14`)

> **Trạng thái tài liệu:** Chuẩn sản xuất (`Code-Is-Truth & Zero-Drift`).  
> **Nguồn chân lý mã nguồn:** `src/igcsebook.cls` (110 dòng), 24 mô-đun `src/modules/igm-*.sty`, và 5 mô-đun Lua `src/lua/igm-*.lua`.  
> **Hồ sơ đối soát:** `design/design_01`..`design_19`, `plans/design_10_2026-11-28_Implementation-blueprint-v2.md`, `tests/QA-report.md`.

---

<!-- API-CANONICAL-MAP:START -->
> **Hồ sơ chuẩn hóa:** Mã dự án `book-14` · Gói/Lớp `igcsebook` · Loại: Class (`.cls`) · Engine: LuaLaTeX · Tiền tố API: `\Igm...` + không tiền tố

### Bảng Ánh xạ 9 Nhóm Chức năng Chuẩn (Canonical API Map)

| Nhóm chức năng chuẩn | Lệnh / Môi trường tương ứng trong gói |
| :--- | :--- |
| 1. Cấu hình động (`setup`) | `\IgmSetPageTopic`, `\IgmSetTopicColour`, `\IgmMarkChapter`, `\IgmMarkSection` |
| 2. Trang bìa / Đầu sách (`frontmatter` / `cover`) | `\tocfront`, `\tocback`, `\IgmTocLine`, `\printbookindex` |
| 3. Mở chương / Chủ đề / Đề thi (`opener`) | `\topic`, `topicopener`, `\panelchapter`, `\IgmEndChapter` |
| 4. Mục tiêu / Yêu cầu cần đạt (`objectives`) | `syllabus` |
| 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`) | `core`, `extended`, `\keyterm` |
| 6. Ví dụ mẫu (`example`) | `workedexample`, `\example` |
| 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`) | `exercise`, `\question`, `\task` |
| 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`) | `\IgmBulletMark`, `\IgmQuestionContext` |
| 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`) | `\callout`, `\calloutanchor`, `\marginfig`, `\investigation`, `historycard`, `factorladder` |
<!-- API-CANONICAL-MAP:END -->

## PHẦN 1: TỔNG QUAN HỆ THỐNG, KIẾN TRÚC & QUICK START

### 1.1. Thông tin định danh
* **Tên lớp tài liệu (Document Class):** `igcsebook`, kế thừa `book` với bố cục 2 mặt phản chiếu (`twoside` bắt buộc, `oneside` bị chặn bằng `\msg_fatal`).
* **Loại hệ thống:** **Loại A — Lớp Thiết kế Sách Giáo khoa Toán Cambridge IGCSE (Textbook Design System)** viết thuần trên nền **LaTeX3 (`expl3`) + LuaLaTeX**, tách bạch lớp dữ liệu token (`igm-tokens`), đồ họa TikZ (`igm-draw`), đánh dấu vùng `core`/`extended` qua Lua attribute (`igm-coverage`), và hệ thống trang mở chương/mục lục/chỉ mục.
* **Phạm vi ứng dụng:** Sách giáo khoa Toán Cambridge IGCSE gồm trang mở chủ đề (`topicopener` + `syllabus` + `historycard`), dải màu trang trí theo 9 chủ đề (`T1`–`T9`), đánh dấu phạm vi `core`/`extended` dọc lề trang, hộp `workedexample`/`assessment`, chú thích mũi tên cong `\callout` (tự tránh va chạm qua Lua), bảng chấm `dottedtable`/`factorladder`, và chỉ mục đa cột `igmindex`.

### 1.2. Yêu cầu Môi trường & Đồ thị Phụ thuộc
* **Engine bắt buộc:** **LuaLaTeX** (`ADR-03`; biên dịch trên `pdfLaTeX`/`XeLaTeX` sẽ báo lỗi `need-luatex`).
* **Thư viện Lua tích hợp (`src/lua/`):** `igm-coverage.lua`, `igm-lines.lua`, `igm-exercise.lua`, `igm-callout.lua`, `igm-index.lua`.
* **Gói xung đột (`igm-compat.sty`):** Chặn cứng các gói làm thay đổi bố cục hoặc font/màu hệ thống (`clash-error`) và cảnh báo các gói làm sai lệch kiểm tra tọa độ (`clash`), đồng thời phát cảnh báo `layout-changed` nếu `\geometry` bị gọi lại sau khi nạp class.

### 1.3. Bản đồ Kiến trúc Mô-đun (24 Mô-đun `.sty`)
| Nhóm | Mô-đun (`src/modules/`) | Vai trò kiến trúc |
| :--- | :--- | :--- |
| **Lõi & Token** | `igm-tokens.sty`, `igm-fonts.sty`, `igm-layout.sty`, `igm-compat.sty` | SSOT kích thước (`\IgmDim`), số (`\IgmNum`), màu (`igmTopic`, `igmGrad0..10`), hồ sơ font (`\IgmFont`, `\IgmStyle`), bleed/cropmarks/showframe, kiểm tra xung đột gói. |
| **Trang & Đầu trang** | `igm-furniture.sty`, `igm-coverage.sty`, `igm-headings.sty`, `igm-chapter.sty` | Đánh dấu chương/mục (`\IgmMarkChapter`, `\IgmMarkSection`, `\IgmSetPageTopic`), trang trí nền trang, thanh phạm vi `core`/`extended`, `\topic`, `\IgmEndChapter`. |
| **Văn bản & Toán** | `igm-text.sty`, `igm-math.sty`, `igm-icons.sty`, `igm-draw.sty` | Nhịp dòng `\IgmLineLead`, `\IgmBodyColumn`, `fullwidth`, `\keyterm`, `\degreesC`, `\IgmMinus`, `\bookfrac`, `\recur`, `\Nset`/`\Zset`/`\Qset`/`\Rset`, `eqrow`/`\eqsep`, vẽ hình/bóng/gradient (`\IgmShape`, `\IgmShadow`, `\IgmGradientFill`). |
| **Thành phần Sư phạm** | `igm-boxes.sty`, `igm-callout.sty`, `igm-figures.sty`, `igm-tables.sty`, `igm-exercise.sty`, `igm-investigation.sty` | `workedexample` (`\example`, `\question`), `assessment`, `\callout`/`\calloutanchor`, `\marginfig`, `questionfigure`, `dottedtable`/`factorladder`/`\tblvar`, `exercise`/`parts`, `\investigation`/`\investigationstep`. |
| **Mở chương & Mục lục** | `igm-opener.sty`, `igm-opener-panel.sty`, `igm-opener-text.sty`, `igm-opener-draw.sty`, `igm-toc.sty`, `igm-toc-page.sty` | `topicopener`, `\panelchapter`, `syllabus` (`\sylentry`, `\sylcolumnbreak`), `historycard` (`\portrait`), `\tocfront`, `\tocback`. |
| **Chỉ mục** | `igm-index.sty` | `\idx`, `\idxsee`, môi trường `igmindex`, `\printbookindex` (xử lý sắp xếp & phân cột qua `igm-index.lua`). |

### 1.4. Ví dụ Tối thiểu Chạy ngay (MWE)
```latex
% !TEX program = lualatex
\documentclass[mode=screen, fontprofile=substitute]{igcsebook}

\begin{document}
\begin{topicopener}{1}
  \begin{syllabus}
    \sylentry{C1.1}{Identify natural numbers, integers, prime numbers and square numbers.}
  \end{syllabus}
\end{topicopener}

\section{Types of numbers}
Every \keyterm{prime number} has exactly two factors.
\begin{workedexample}
  \example List the prime numbers less than $10$.
  The prime numbers are $2, 3, 5, 7$.
\end{workedexample}

\begin{exercise}
  \question Write down all factors of $18$.
\end{exercise}
\end{document}
```

---

## PHẦN 2: TÙY CHỌN KHỞI TẠO & CẤU HÌNH TOÀN CỤC (OPTIONS & CASCADE)

### 2.1. Bảng 100% Class Options (`igcsebook.cls`)
Mọi tùy chọn hiện hành có thể truy vấn trực tiếp (expandable) qua `\IgmOption{<name>}`:

| Tên tùy chọn | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Lỗi | Neo nguồn |
| :--- | :--- | :--- | :--- | :--- |
| `mode` | `screen` \| `print` | `screen` | Chọn chế độ màu/xuất bản màn hình hoặc in ấn. | `igcsebook.cls` (`L34–36`) |
| `fontprofile` | `substitute` \| `licensed` | `substitute` | Chọn hồ sơ font miễn phí (`substitute`) hay font bản quyền (`licensed`). | `igcsebook.cls` (`L37–39`) |
| `pagegroup` | `none` \| `cmyk` | `none` | Cấu hình PDF page group CMYK khi xuất bản in. | `igcsebook.cls` (`L40–42`) |
| `links` | `false` \| `true` (default `true`) | `false` | Bật/tắt hỗ trợ liên kết `hyperref`. | `igcsebook.cls` (`L43–46`) |
| `marginrule` | `true` \| `false` | `true` | Bật/tắt đường kẻ phân tách cột lề. | `igcsebook.cls` (`L47–49`) |
| `showframe` | `false` \| `true` (default `true`) | `false` | Vẽ khung vùng thân/lề lên foreground trang để kiểm tra. | `igcsebook.cls` (`L50–53`) |
| `draft` | Cờ (không nhận giá trị) | `false` | Bật chế độ `draft` của `book` và đặt `\IgmOption{draft}` thành `true`. | `igcsebook.cls` (`L54–57`) |
| `twoside` | Cờ (chấp nhận không tác dụng) | Bật | Khẳng định chế độ 2 mặt mặc định. | `igcsebook.cls` (`L58`) |
| `oneside` | Cờ (bị cấm) | — | Kích hoạt `\msg_fatal` (`no-oneside`): lề phản chiếu là bắt buộc (`GEO-02`). | `igcsebook.cls` (`L59`) |
| *unknown* | Bất kỳ | — | Phát `\msg_error` (`unknown-option`). | `igcsebook.cls` (`L60`) |

### 2.2. Cấu hình Cục bộ (`l3keys`) & Thứ tự Ưu tiên
1. **Class Options (`\documentclass[...]{igcsebook}`)** $\to$
2. **Token SSOT (`igm-tokens.sty`) & Hồ sơ Font (`igm-fonts.sty`)** $\to$
3. **Ngữ cảnh Chủ đề/Phạm vi (`\topic`, `\IgmSetPageTopic`, `\IgmSetCoverage`, `core`/`extended`)** $\to$
4. **Key cục bộ trên từng lệnh/môi trường:** `igm/chapter`, `igm/worked`, `igm/assessment`, `igm/callout`, `igm/shape`, `igm/exercise`, `igm/figure`, `igm/questionfigure`, `igm/idx`, `igm/frac`, `igm/opener`, `igm/syllabus`, `igm/card`, `igm/portrait`, `igm/table`.

---

## PHẦN 3: NỀN TẢNG HỆ THỐNG — DESIGN TOKENS (SSOT)

### 3.1. Truy xuất Token & Tùy chọn (`igm-tokens.sty`, `igcsebook.cls`)
* `\IgmOption{<key>}` (*Expandable*): Trả về giá trị chuỗi của tùy chọn lớp; sai tên phát `unknown-query`.
* `\IgmDim{<token>}` (*Expandable*): Trả về giá trị `<dimen>` từ `igm-tokens.sty`; sai tên phát `unknown-dim`.
* `\IgmNum{<token>}` (*Expandable*): Trả về giá trị số thuần; sai tên phát `unknown-num`.
* `\IgmRoleColour{<role>}`: Trả về màu chữ gắn với vai trò typographic `<role>`.

### 3.2. Màu sắc & Chủ đề (`igm-tokens.sty`, `igm-furniture.sty`)
* **Màu chữ cơ bản:** `igmInk` (`rgb(0,0,0)`).
* **9 Chủ đề (`T1`–`T9`):** `igmTopicT1`..`igmTopicT9` và alias động `igmTopic` (cập nhật bởi `\IgmSetTopicColour{<n>}` hoặc `\IgmSetPageTopic{<n>}`). Vượt quá 9 chủ đề phát cảnh báo `too-many-topics`.
* **Gradient 11 điểm dừng:** `igmGrad0`..`igmGrad10` dùng cho `\IgmGradientFill`.

---

## PHẦN 4: MA TRẬN BAO PHỦ & TRA CỨU NHANH 100% PUBLIC API (QUICK INDEX)

| Symbol / Môi trường | Loại | Nhóm chức năng | Cú pháp rút gọn | Mô tả 1 dòng | File nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\IgmOption`, `\IgmDim`, `\IgmNum`, `\IgmSetTopicColour` | Cmd | Core & Tokens | `\IgmOption{mode}`, `\IgmDim{we/after}` | Truy xuất tùy chọn lớp, token kích thước/số và màu chủ đề | `igcsebook.cls`, `igm-tokens.sty` |
| `\IgmFont`, `\IgmStyle`, `\IgmRoleColour` | Cmd | Typography | `\IgmStyle{ch}` | Chọn font và màu theo vai trò typographic | `igm-fonts.sty` |
| `\IgmBleedClipPath`, `\IgmPageOverlay` | Cmd | Layout | `\IgmPageOverlay{...}` | Đường cắt bleed và lớp phủ foreground trên trang | `igm-layout.sty` |
| `\IgmMarkChapter`, `\IgmMarkSection`, `\IgmSetPageTopic`, `\IgmClearToVerso` | Cmd | Furniture | `\IgmSetPageTopic{1}` | Cập nhật mark running head, màu topic và nhảy trang chẵn | `igm-furniture.sty` |
| `core`, `extended`, `\IgmSetCoverage`, `\IgmNoCoverage`, `\IgmBlockBox`, `\IgmCoverageEnd` | Env / Cmd | Coverage | `\begin{core}...\end{core}` | Đánh dấu phạm vi `Core`/`Extended` ở lề trang qua Lua attribute | `igm-coverage.sty` |
| `\IgmDotLine`, `\IgmShapePath`, `\IgmShape`, `\IgmShadow`, `\IgmGradientFill` | Cmd | Drawing | `\IgmShadow{preset}{box}` | Vẽ đường chấm, hình bo góc vát (`igm/shape`), bóng đổ & gradient | `igm-draw.sty` |
| `\IgmLineLead`, `\IgmBodyColumn`, `\IgmFullWidth`, `fullwidth`, `\IgmBulletMark`, `\IgmLeadIn`, `\keyterm`, `\IgmThinSpace`, `\degreesC`, `\IgmMinus` | Cmd / Env | Text | `\keyterm{factor}`, `\degreesC` | Cột thân, tràn lề, thuật ngữ đậm, ký hiệu nhiệt độ & dấu trừ chuẩn | `igm-text.sty` |
| `\bookfrac`, `\recur`, `\Nset`, `\Zset`, `\Qset`, `\Rset`, `eqrow`, `\eqsep` | Cmd / Env | Math | `\bookfrac[thin]{a}{b}`, `\recur{3}` | Phân số tùy chỉnh, số thập phân vô hạn tuần hoàn, tập hợp số & hàng PT | `igm-math.sty` |
| `\topic`, `\IgmEndChapter`, `\IgmTocLine` | Cmd | Chapter | `\topic{1}` | Khởi tạo chủ đề mới, đóng chương và xuất dòng TOC | `igm-chapter.sty` |
| `\investigation`, `\investigationstep`, `\IgmInvLabel` | Cmd | Investigation | `\investigationstep{1}{...}` | Khối *Investigation* đánh số tự động theo chủ đề | `igm-investigation.sty` |
| `exercise`, `\question`, `parts`, `\IgmQuestionContext` | Env / Cmd | Exercises | `\begin{exercise}\question...\end{exercise}` | Môi trường bài tập, câu hỏi và lưới phân ý `parts` | `igm-exercise.sty` |
| `dottedtable`, `factorladder`, `\tblvar` | Env / Cmd | Tables | `\begin{factorladder}...\end{factorladder}` | Bảng chấm dữ liệu (`ladder`/`xy`/`bank`) và biến tiêu đề bảng | `igm-tables.sty` |
| `workedexample`, `\example`, `assessment` | Env / Cmd | Boxes | `\begin{workedexample}...\end{workedexample}` | Hộp Ví dụ mẫu (`a, b, c...`) và hộp Đánh giá (`assessment`) | `igm-boxes.sty` |
| `\callout`, `\calloutanchor` | Cmd | Callouts | `\calloutanchor{a}...\callout[to=a]{...}` | Chú thích đường cong + mũi tên tự động sắp xếp bằng Lua | `igm-callout.sty` |
| `\IgmImage`, `\marginfig`, `questionfigure` | Cmd / Env | Figures | `\marginfig[width=25mm]{fig.pdf}` | Chèn ảnh (có placeholder khi thiếu), hình lề & lưới hình câu hỏi | `igm-figures.sty` |
| `topicopener`, `\panelchapter`, `syllabus`, `\sylentry`, `\sylcolumnbreak`, `historycard`, `\portrait` | Env / Cmd | Chapter Opener | `\begin{topicopener}{1}...\end{topicopener}` | Trang mở chủ đề, bảng mục tiêu syllabus và thẻ lịch sử toán học | `igm-opener.sty`, `igm-opener-panel.sty`, `igm-opener-text.sty` |
| `\tocfront`, `\tocback` | Cmd | TOC | `\tocfront{Introduction}{iv}` | Ghi mục lục phần đầu/cuối sách với màu trung tính | `igm-toc.sty` |
| `\idx`, `\idxsee`, `igmindex`, `\printbookindex` | Cmd / Env | Index | `\idx[range=begin]{algebra}` | Đánh dấu mục chỉ mục (hỗ trợ dải trang) và in bảng chỉ mục | `igm-index.sty` |

---

## PHẦN 5: ĐẶC TẢ CHI TIẾT PUBLIC API (DETAILED REFERENCE)

### 5.1. Lõi, Font, Trang trí & Phạm vi `Core`/`Extended` (`igcsebook`, `igm-tokens`, `igm-fonts`, `igm-layout`, `igm-furniture`, `igm-coverage`, `igm-draw`)

#### `\IgmOption{<key>}`, `\IgmDim{<token>}`, `\IgmNum{<token>}`
- **Neo nguồn:** `[Source: igcsebook.cls :: L65; igm-tokens.sty :: L9–20]`
- **Đặc tính TeX:** `Expandable` • `Pure`
- **Mô tả:** Truy xuất giá trị tùy chọn lớp hoặc token SSOT; sai tên sẽ phát `unknown-query`, `unknown-dim`, hoặc `unknown-num`.

#### `core`, `extended`, `\IgmSetCoverage{core|extended}`, `\IgmNoCoverage{<body>}`, `\IgmBlockBox{<body>}`, `\IgmCoverageEnd`
- **Neo nguồn:** `[Source: igm-coverage.sty :: L22–51]`
- **Mô tả:** Đánh dấu vùng nội dung thuộc chương trình *Core* hoặc *Extended* thông qua Lua attribute (`igmcoverageattr`) để vẽ thanh dọc lề ở `shipout/background`. Truyền giá trị khác `core`/`extended` vào `\IgmSetCoverage` sẽ phát lỗi `bad-value`.

#### `\IgmDotLine`, `\IgmShapePath{<kv>}`, `\IgmShape{<kv>}`, `\IgmShadow{<preset>}{<box>}`, `\IgmGradientFill{...}`
- **Neo nguồn:** `[Source: igm-draw.sty :: L30–265]`
- **Mô tả:** Bộ hàm vẽ nền cho các hộp & thẻ: hình chữ nhật vát góc (`igm/shape`), bóng đổ theo preset (sai preset phát `shadow-unknown`; preset chưa đo hình học phát `shadow-unmeasured`), và tô chuyển sắc 11 điểm dừng.

---

### 5.2. Văn bản, Toán học, Chương & Investigation (`igm-text`, `igm-math`, `igm-chapter`, `igm-investigation`)

#### `\bookfrac[<opts>]{<num>}{<den>}`, `\recur{<digits>}`, `\Nset`, `\Zset`, `\Qset`, `\Rset`, `eqrow`, `\eqsep`
- **Neo nguồn:** `[Source: igm-math.sty :: L26–129]`
- **Key `igm/frac`:** `thin` (vạch mảnh `math/frac-rule-thin`), `nolead` (tắt bù khoảng dòng).
- **Tiện ích:** `\recur{...}` đánh dấu chữ số tuần hoàn; `\Nset`–`\Rset` in ký hiệu tập hợp số; `eqrow` & `\eqsep` xếp nhiều phương trình trên một hàng thụt lề chuẩn.

#### `\topic{<num>}` & `\IgmEndChapter`
- **Neo nguồn:** `[Source: igm-chapter.sty :: L41, L69, L255]`
- **Key `igm/chapter`:** `coverage`, `short`.
- **Lỗi/Cảnh báo:** Tiêu đề chương dài hơn 2 dòng phát `long-title`; số topic > 9 phát `too-many-topics`; tiêu đề ngoài `mainmatter` phát `front-title`.

#### `\investigation`, `\investigationstep{<num>}{<title>}`, `\IgmInvLabel{<text>}`
- **Neo nguồn:** `[Source: igm-investigation.sty :: L51, L108, L162]`
- **Mô tả:** Khởi tạo mục *Investigation* gắn liền số chủ đề hiện tại (chưa có `\topic` sẽ phát lỗi `no-topic`).

---

### 5.3. Hộp Kiến thức, Chú thích, Bảng, Hình vẽ & Bài tập (`igm-boxes`, `igm-callout`, `igm-figures`, `igm-tables`, `igm-exercise`)

#### `workedexample[<kv>]`, `\example`, `assessment[<kv>]`
- **Neo nguồn:** `[Source: igm-boxes.sty :: L24–311]`
- **Key:** `igm/worked` (`plural` = `true|false`); `igm/assessment` (`number = <tl>`).
- **Ràng buộc:** Không được đặt `assessment` lồng trong `assessment` hoặc `workedexample` (phát lỗi `nested`).

#### `\calloutanchor{<name>}` & `\callout[<kv>]{<text>}`
- **Neo nguồn:** `[Source: igm-callout.sty :: L28–86]`
- **Key `igm/callout`:** `to=<name>` (bắt buộc trỏ tới `\calloutanchor{<name>}` trên cùng trang; thiếu phát `no-target`), `shift`, `bend`, `width`, `at={x,y}`, `tail={x,y}`, `tip={x,y}` (sai tọa độ `{x,y}` phát `bad-point`). Nếu `\calloutanchor` đứng cuối đoạn mà không có chữ theo sau sẽ phát `anchor-lost`.

#### `\IgmImage{<w>}{<h>}{<file>}`, `\marginfig[<kv>]{<file>}`, `questionfigure[<kv>]`
- **Neo nguồn:** `[Source: igm-figures.sty :: L58–174]`
- **Key:** `igm/figure` (`width`, `height`, `x`, `shift`); `igm/questionfigure` (`columns = 2`, `labels = true|false`). Nếu thiếu file ảnh, `\IgmImage` vẽ khung placeholder cùng kích thước và phát cảnh báo `missing`. `questionfigure` không có `\figitem` phát `no-item`.

#### `dottedtable[<kv>]`, `factorladder[<kv>]`, `\tblvar{<var>}`
- **Neo nguồn:** `[Source: igm-tables.sty :: L35–299]`
- **Key `igm/table`:** `x`, `widths`, `align`, `rowheight`, `headheight`, `headrow` (`bool`), `headcol` (`bool`), cùng 3 preset meta: `ladder`, `xy`, `bank`. Sai số lượng cột hoặc tràn khung chữ phát `widths` hoặc `too-wide`.

#### `exercise[<kv>]`, `\question`, `parts{<cols>}`
- **Neo nguồn:** `[Source: igm-exercise.sty :: L122–229]`
- **Key `igm/exercise`:** `cont = auto|always|never` (mặc định `auto`). `\question` đặt ngoài `exercise` phát `outside`; `parts` thiếu `\task` phát `no-task`.

---

### 5.4. Mở Chủ đề, Mục lục & Chỉ mục (`igm-opener*`, `igm-toc`, `igm-index`)

#### `topicopener[<kv>]{<topic-num>}`, `\panelchapter[<kv>]{<title>}`, `syllabus[<kv>]`, `\sylentry{<code>}{<text>}`, `\sylcolumnbreak`, `historycard[<kv>]{<title>}`, `\portrait[<kv>]{<file>}{<caption>}`
- **Neo nguồn:** `[Source: igm-opener.sty, igm-opener-panel.sty, igm-opener-text.sty]`
- **Key:** `igm/opener` (`photo`, `photo-y`, `width`, `height`, `rule-right`), `igm/syllabus` (`open = none|top|bottom`, `chamfer-y`), `igm/card` (`top`, `bottom`, `pad`, `narrow`), `igm/portrait` (`width`, `height`, `right`, `top`).
- **Lỗi:** `overflow`, `outside`, `piece-twice`, `no-title` (`igm-opener`).

#### `\tocfront{<title>}{<page>}`, `\tocback{<title>}{<page>}`, `\idx[<kv>]{<term>}`, `\idxsee{<term>}{<ref>}`, `igmindex`, `\printbookindex`
- **Neo nguồn:** `[Source: igm-toc.sty, igm-index.sty]`
- **Key `igm/idx`:** `sort`, `range = begin|end`. In chỉ mục khi chưa có dữ liệu phát `empty`; mục quá cao phát `too-tall`. Mục lục quá dài phát `long-entry` hoặc `long-block`.

---

## PHẦN 6: KỊCH BẢN PHỐI HỢP THỰC CHIẾN (COMPOSITIONAL WORKFLOW RECIPES)

### 6.1. Kịch bản Chuẩn: Chủ đề có `core`/`extended`, `workedexample`, `callout` và `exercise`
```latex
% !TEX program = lualatex
\documentclass[mode=screen, marginrule=true]{igcsebook}

\begin{document}
\topic{1}
\section{Number properties}

\begin{core}
  A \keyterm{factor} divides a number exactly with no remainder.
\end{core}

\begin{extended}
  \begin{workedexample}
    \example Find the prime factors of $60$.
    \calloutanchor{ladder}
    \begin{factorladder}
      2 & 60 \\
      2 & 30 \\
      3 & 15 \\
        & 5
    \end{factorladder}
    \callout[to=ladder, shift=4pt]{Divide by the smallest prime first.}
  \end{workedexample}
\end{extended}

\begin{exercise}
  \question Express $84$ as a product of prime factors. \idx{prime factors}
\end{exercise}
\end{document}
```

### 6.2. Kịch bản Nâng cao: Chế độ In CMYK + Trang Mở Chủ đề `historycard` + Chỉ mục
```latex
% !TEX program = lualatex
\documentclass[mode=print, pagegroup=cmyk, fontprofile=substitute]{igcsebook}

\begin{document}
\tocfront{Introduction}{iv}

\begin{topicopener}[photo=none]{2}
  \begin{syllabus}[open=top]
    \sylentry{E2.1}{Manipulate algebraic fractions and factorise quadratics.}
    \sylcolumnbreak
    \sylentry{E2.2}{Solve linear and quadratic equations.}
  \end{syllabus}
  \begin{historycard}{Al-Khwarizmi}
    Algebra takes its name from \textit{al-jabr}, meaning restoration.
  \end{historycard}
\end{topicopener}

\idx[range=begin]{algebra}
Some content about algebra.
\idx[range=end]{algebra}

\printbookindex
\end{document}
```

---

## PHẦN 7: HƯỚNG DẪN TÙY BIẾN AN TOÀN, HOOKS & RANH GIỚI NỘI BỘ

1. **Tùy biến an toàn:** Sử dụng các class option của `igcsebook` (`mode`, `fontprofile`, `pagegroup`, `links`, `marginrule`, `showframe`, `draft`) và các key cục bộ của từng mô-đun (`igm/callout`, `igm/table`, `igm/figure`, `igm/opener`, `igm/syllabus`, v.v.).
2. **Ranh giới Internal Namespace (KHÔNG gọi trực tiếp):**
   * Toàn bộ lệnh/biến `expl3` nội bộ mang tiền tố `\__igm_*`, `\l__igm_*`, `\g__igm_*`, `\c__igm_*`, `\g_igm_*` (VD: `\__igm_cov_set:n`, `\__igm_co_page:`, `\__igm_draw_opener:`, `\__igm_qf_item`).
   * Các bộ đếm & thuộc tính nội bộ: `igmwexample`, `igmassessment`, `igmtopic`, `igmexercise`, `igmquestion`, `igmpart`, `igmcoverageattr`.

---

## PHẦN 8: DANH MỤC CHẨN ĐOÁN, MÃ LỖI & XỬ LÝ SỰ CỐ (DIAGNOSTICS)

| Module | Mã thông báo (`\msg_new`) | Mức độ | Nguyên nhân gốc & Cách khắc phục |
| :--- | :--- | :--- | :--- |
| `igcsebook` | `need-luatex`, `no-oneside`, `unknown-option`, `unknown-query` | Error / Fatal | Bắt buộc dùng `lualatex`; cấm `oneside`; kiểm tra tên option trong Phần 2 và `\IgmOption`. |
| `igm` (`igm-tokens`) | `unknown-dim`, `unknown-num` | Error | Truy vấn sai tên token kích thước/số trong `\IgmDim` / `\IgmNum`. |
| `igm-fonts` | `missing-file`, `unknown-role`, `no-face` | Error | Thiếu file font trong hồ sơ font hoặc gọi `\IgmFont` sai tên role. |
| `igm-compat` | `clash-error`, `clash`, `layout-changed` | Error / Warning | Nạp gói xung đột hoặc gọi `\geometry` sau khi nạp `igcsebook`. |
| `igm-coverage` | `bad-value` | Error | Truyền giá trị khác `core`/`extended` vào `\IgmSetCoverage`. |
| `igm-draw` | `shadow-unmeasured`, `shadow-unknown` | Warning / Error | Dùng preset bóng đổ chưa đo hoặc không tồn tại. |
| `igm-chapter` | `long-title`, `too-many-topics`, `front-title` | Warning | Tiêu đề chương > 2 dòng, số topic > 9, hoặc đặt tiêu đề chương ngoài `mainmatter`. |
| `igm-investigation` | `no-topic` | Error | Gọi `\investigation` trước khi khai báo `\topic{n}`. |
| `igm-exercise` | `outside`, `no-task` | Error | `\question` nằm ngoài `exercise`, hoặc `parts` thiếu `\task`. |
| `igm-boxes` | `nested` | Error | Lồng `assessment` vào trong `assessment` hoặc `workedexample`. |
| `igm-callout` | `no-target`, `bad-point`, `anchor-lost` | Error / Warning | Thiếu `to=<anchor>`, tọa độ không đúng dạng `{x,y}`, hoặc `\calloutanchor` không có chữ theo sau. |
| `igm-figures` | `missing`, `no-item` | Warning / Error | Thiếu file ảnh (tự vẽ placeholder), hoặc `questionfigure` thiếu `\figitem`. |
| `igm-tables` | `widths`, `too-wide` | Error / Warning | Thiếu `widths={...}` hoặc bảng tràn chiều rộng khung chữ. |
| `igm-opener` | `overflow`, `outside`, `piece-twice`, `no-title` | Warning / Error | Tràn panel mở chương, đặt lệnh con ngoài `topicopener`, trùng mảnh Syllabus, hoặc thiếu tiêu đề chương. |
| `igm-toc` | `long-entry`, `long-block` | Warning | Dòng mục lục dài hơn 1 dòng hoặc một chủ đề tràn 1 trang TOC. |
| `igm-index` | `empty`, `too-tall` | Warning / Error | File index rỗng (cần chạy `latexmk`) hoặc một mục chỉ mục cao hơn 1 cột. |

---

## PHẦN 9: NHẬT KÝ ĐỐI SOÁT SPEC vs. CODE & BẢO TOÀN ĐỘ KHỚP (RECONCILIATION LOG)

* **Nguồn đối soát:** `src/igcsebook.cls`, 24 mô-đun `src/modules/igm-*.sty`, 5 tệp `src/lua/igm-*.lua`, `design/design_01`..`design_19`, và `tests/QA-report.md`.
* **Điểm đồng bộ kiến trúc:**
  * Toàn bộ hệ thống dùng kiến trúc `expl3` + LuaLaTeX (`ADR-03`), tách bạch hoàn toàn token (`igm-tokens.sty`), font (`igm-fonts.sty`), và 5 tác vụ bố cục nặng bằng Lua (`igm-coverage.lua`, `igm-lines.lua`, `igm-exercise.lua`, `igm-callout.lua`, `igm-index.lua`).
  * Hệ thống kiểm soát xung đột gói chủ động qua `igm-compat.sty` và kiểm soát sai lệch hình học qua `showframe` / `tests/QA-report.md`.
* **Trạng thái:** Đồng bộ 100% giữa mã nguồn thực tế (`src/igcsebook.cls` + 24 mô-đun) và các hồ sơ đặc tả cuối cùng (`SCL-v12`).

# TÀI LIỆU THAM CHIẾU API: `cornellnote` (`book-07`)

> **Phạm vi:** Sổ tay Ghi chép Cornell Toán & Khoa học (`book-07-20261122-cornell-notebooks`)  
> **Nguồn chân lý:** [cornellnote.sty](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-07-20261122-cornell-notebooks/src/cornellnote.sty) (`v3.0`, 4.612 dòng)  
> **Tài liệu & Hồ sơ Tham chiếu:** [cornellnote-api-reference.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-07-20261122-cornell-notebooks/docs/cornellnote-api-reference.md), `plans/plan-001`–`plan-004`, `reviews/rev-001`–`rev-002`.

---

<!-- API-CANONICAL-MAP:START -->
> **Hồ sơ chuẩn hóa:** Mã dự án `book-07` · Gói/Lớp `cornellnote` · Loại: Package (`.sty`) · Engine: LuaLaTeX · Tiền tố API: `\Cornell...` + `\QC*` / `\CS*`

### Bảng Ánh xạ 9 Nhóm Chức năng Chuẩn (Canonical API Map)

| Nhóm chức năng chuẩn | Lệnh / Môi trường tương ứng trong gói |
| :--- | :--- |
| 1. Cấu hình động (`setup`) | `\CornellHeader` |
| 2. Trang bìa / Đầu sách (`frontmatter` / `cover`) | `\CornellCover`, `\CornellBackCover`, `\IndexRow` |
| 3. Mở chương / Chủ đề / Đề thi (`opener`) | `\CornellChapterDivider`, `\CornellSection` |
| 4. Mục tiêu / Yêu cầu cần đạt (`objectives`) | `\CornellCSPriority`, `\CSPriority` |
| 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`) | `\CornellFormulaSplit`, `\CornellCueFlashcard`, `\CornellCueTag` |
| 6. Ví dụ mẫu (`example`) | `\CornellGraphSketchPad` |
| 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`) | `\CornellCueQuestion`, `\CueQuestion` |
| 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`) | `\CornellQCAnswerSheet`, `\CornellPrintAnswerKey`, `\QCAnswerSheet`, `\QCShortAnswer`, `\CSKey` |
| 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`) | `WatchOutBox`, `\CornellHandwritingSpace`, `\PrintAutoIndex`, `\PrintTagIndex` |
<!-- API-CANONICAL-MAP:END -->

## PHẦN 1: TỔNG QUAN HỆ THỐNG, KIẾN TRÚC & QUICK START

### 1.1. Thông tin định danh
- **Tên gói:** `cornellnote` (`v3.0`, phong cách tối giản Thụy Sĩ "Obsidian & Slate") `[Source: cornellnote.sty :: L2-L3]`
- **Loại hệ thống:** **Loại C — Hệ thống Lai (Thiết kế Sổ tay Cornell + Engine Lưới/Chấm/Dòng kẻ + Flashcard & Anki Export + Cheat-Sheet & QuickCheck OMR + Tích hợp `olympcalc`/`fastgeo`)**.
- **Phạm vi ứng dụng:** Biên soạn sổ tay ghi chép Cornell (cột Cue bên trái, cột Nội dung chính bên phải, hộp Tóm tắt cuối trang), trang mục lục theo dõi tiến độ (`CornellIndexPage`), thẻ nhớ (`\CornellCueFlashcard` + xuất Anki), bìa 3 phong cách (`swiss`, `obsidian`, `blueprint`), trang tổng hợp công thức (`CornellCheatSheet`), và bài kiểm tra nhanh kèm phiếu tô OMR (`CornellQuickCheck`, `\CornellQCAnswerSheet`, `\CornellPrintAnswerKey`).

### 1.2. Yêu cầu Môi trường & Đồ thị Phụ thuộc
- **Engine hỗ trợ:** `XeLaTeX` / `LuaLaTeX` (khuyến nghị, `fontspec` + `Latin Modern`), hoặc `pdfLaTeX` (UTF-8 + `T5` khi có `t5enc.def`).
- **Số lần biên dịch:** Tối thiểu **2 lượt** (cho vị trí cột Cue, `.aux` index tự động, `\CornellCover`, `\CornellPrintAnswerKey` và liên kết 2 chiều).
- **Gói phụ thuộc cốt lõi:** `geometry`, `eso-pic`, `marginnote`, `tikz`, `tcolorbox`, `xcolor`, `amsmath`, `amssymb`, `needspace`, `iftex`, `hyperref` (và tích hợp tùy chọn `olympcalc` / `fastgeo` qua `geofigure`).

### 1.3. Bản đồ Kiến trúc Mô-đun
`cornellnote.sty` (4.612 dòng) được tổ chức thành 37 phân khu (`0`–`36` + Legacy Aliases):
- **Khởi tạo & Nền (`0`–`6`):** Tùy chọn `l3keys` `cornellnote`, font (`fontsetup=auto|none`), bảng màu `obsidian`/`classicbw`, hình học `a4`/`b5`/`letter`, `twoside`, đầu trang `\CornellHeader`, nền lưới `dot|squared|ruled|none` + hộp Summary.
- **Cột Cue & Nội dung chính (`7`–`13`):** `\CornellCueQuestion`, `\CornellCueTag`, `\CornellCueFlashcard`, `\CornellHandwritingSpace`, `\CornellSection`, `CornellFormula`, `CornellWarn`, `CornellFormulaCard`, `\CornellFormulaSplit`, `CornellWatchOutBox`, `CornellQuickTipBox`, `\CornellGraphSketchPad`, `\CornellVariationCard`, `\CornellGeoPad`, `\CornellGeoSplit`, `\CornellFillBlank`.
- **Điều hướng, Bìa, Tab & Chỉ mục (`14`–`24`):** `\CornellIndexPage`, `CornellIndexTable`, `\CornellIndexRow`, `\CornellPrintAutoIndex`, `\CornellPrintTagIndex`, `\CornellPrintFlashcards`, `CornellFormulaCompare`, `\CornellCover`, `\CornellBackCover`, `\CornellChapterDivider`, hệ thống tab mép trang.
- **Cheat-Sheet & QuickCheck (`25`–`36`):** `CornellCheatSheet`, `CornellCSBlock`, `\CornellCSItem`, `\CornellCSTable`, `\CornellCSAlert`, `CornellQuickCheck`, `\CornellQCChoice`, `\CornellQCTrueFalse`, `\CornellQCShortAnswer`, `\CornellQCFillBubble`, `\CornellQCAnswerSheet`, `CornellQCExplanation`/`*`, `\CornellPrintAnswerKey`, và bộ đồ họa cheat-sheet (`\CornellCSBadge`..`\CornellCSQuadLinearCurve`).

### 1.4. Ví dụ Tối thiểu Chạy ngay (Minimal Working Example — MWE)
```latex
\documentclass[11pt,a4paper]{article}
\usepackage[grid=dot,theme=obsidian,mode=student]{cornellnote}

\begin{document}
\CornellHeader{Giải tích 12}{Bài 1: Tính đơn điệu}

\CornellSection{Định nghĩa và Định lý cốt lõi}
\CornellCueQuestion{Khi nào hàm số đồng biến trên $K$?}
\begin{CornellFormulaCard}[ĐL]{Điều kiện đủ}
  Nếu $f'(x) > 0$ trên $(a;b)$ thì $f$ đồng biến trên $(a;b)$.
\end{CornellFormulaCard}

\begin{CornellQuickCheck}[title={Kiểm tra nhanh 5 phút},time={5 phút},cols=1]
  \CornellQCChoice{Hàm số $y=x^2$ đồng biến trên:}{$(-\infty;0)$}{$(0;+\infty)$}{$\mathbb{R}$}{$(-1;1)$}[B]
  \begin{CornellQCExplanation}
    Ta có $y' = 2x > 0 \Leftrightarrow x > 0$.
  \end{CornellQCExplanation}
\end{CornellQuickCheck}
\CornellPrintAnswerKey
\end{document}
```

---

## PHẦN 2: TÙY CHỌN KHỞI TẠO & CẤU HÌNH TOÀN CỤC (OPTIONS & CASCADE)

### 2.1. Bảng 100% Package Options & Khóa `\CornellSetup{...}` (`l3keys`)
Mọi khóa thuộc `{ cornellnote }` dùng được cả lúc nạp gói lẫn trong `\CornellSetup{...}` (trừ `paper` và `twoside` chỉ đặt được ở preamble). `[Source: cornellnote.sty :: L437-L525, L750]`

| Tên khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `grid` | `dot`, `squared`, `ruled`, `none` | `dot` | Kiểu nền vở (chấm bi, ô vuông, kẻ ngang, trơn). |
| `header`, `summary` | `bool` | `true`, `true` | Bật/tắt thanh tiêu đề đầu trang và khung Summary cuối trang. |
| `mode` | `student`, `teacher` | `student` | `teacher` điền sẵn `\CornellFillBlank`, tô OMR và in giải thích ngay. |
| `theme` | `obsidian`, `classicbw` | `obsidian` | Bảng màu Obsidian & Slate hoặc thang xám in ấn. |
| `print` | `bool` (`true` mặc định nếu không gán) | `false` | Bí danh bật/tắt `classicbw` (grayscale). |
| `paper` *(preamble only)* | `a4`, `b5`, `letter` | `a4` | Khổ giấy; đổi sau `\begin{document}` báo lỗi `layout-preamble-only`. |
| `twoside` *(preamble only)* | `bool` | `false` | Bật/tắt in hai mặt; đổi sau `\begin{document}` báo lỗi `layout-preamble-only`. |
| `fontsetup` | `auto`, `none` | `auto` | `auto`: nạp Latin Modern; `none`: giữ nguyên font người dùng. |
| `shortnames` | `bool` | `true` | Cấp bí danh ngắn (bỏ tiền tố `Cornell`) khi tên chưa bị chiếm. |
| `grid-snap` | `bool` | `false` | Bật bước nhảy dọc 5mm cho các hộp được chọn. |
| `cue-orphan-guard` | `bool` | `true` | Giữ dòng theo sau `\CornellCueQuestion` không bị mồ côi. |
| `tabs`, `total-chapters`, `active-chapter`, `tab-label` | `bool`, `int`, `int`, `tl` | `true`, `6`, `0`, rỗng | Điều khiển dải tab mép trang. |
| `index-formulas`, `export-anki` | `bool` | `false`, `false` | Tự động index công thức và xuất tệp Anki ở `\AtEndDocument`. |
| `geo-theme` | `auto`, `cornell`, `cornell-bw`, `manual` | `auto` | Đồng bộ theme với `fastgeo` / `olympcalc`. |
| Nhãn văn bản tùy biến | `datelabel`, `pagelabel`, `level1`, `level2`, `level3`, `kicker`, `summarytitle`, `handwritinglabel`, `indexkicker`, `namelabel`, `schoollabel`, `goallabel`, `flashlabel` | Tiếng Việt chuẩn | Ghi đè các nhãn chữ cố định trên giao diện sổ tay. |

---

## PHẦN 3: NỀN TẢNG HỆ THỐNG — DESIGN TOKENS (SSOT)

- **Bảng màu ngữ nghĩa (`cnPrimary`, `cnAccent`, `cnWarn`, `cnWarnBg`, `cnFaint`, `cnGrid`...):** Chuyển đổi tự động giữa `theme=obsidian` (nền trắng/xám rất nhẹ, nhấn xanh slate & cam hổ phách) và `theme=classicbw` / `print=true` (grayscale thuần).
- **Lưới & Khoảng cách:** Cột Cue bên trái tách khỏi cột Nội dung chính bên phải bằng đường kẻ dọc; khi `grid-snap=true`, khoảng cách trước/sau hộp chuẩn hóa về `5mm`.

---

## PHẦN 4: MA TRẬN BAO PHỦ & TRA CỨU NHANH 100% PUBLIC API (QUICK INDEX)

| Symbol / Môi trường | Loại | Nhóm chức năng | Cú pháp rút gọn | Mô tả 1 dòng | File nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\CornellSetup`, `\CornellHeader` | Command | Cấu hình & Trang | `\CornellSetup{...}`, `\CornellHeader{topic}{lesson}` | Cấu hình toàn cục và đặt tiêu đề trang Cornell + bookmark | `cornellnote.sty` |
| `\CornellCueQuestion` (`\CueQuestion`), `\CornellCueTag` (`\CueTag`), `\CornellCueFlashcard` (`\CueFlashcard`) | Command | Cột Cue | `\CornellCueQuestion{q}`, `\CornellCueFlashcard[opts]{f}{b}` | Câu hỏi gợi ý, nhãn chuyên đề và thẻ nhớ ở cột Cue | `cornellnote.sty` |
| `\CornellSection`, `\CornellHandwritingSpace` (`\HandwritingSpace`), `\CornellFillBlank` (`\FillBlank`) | Command | Nội dung & Viết tay | `\CornellSection{t}`, `\CornellHandwritingSpace[4cm][dot]` | Tiêu đề mục, vùng viết tay và chỗ trống điền khuyết | `cornellnote.sty` |
| `CornellFormula` (`cnformula`), `CornellWarn` (`cnwarn`), `CornellFormulaCard` (`FormulaCard`), `\CornellFormulaSplit` (`\FormulaSplit`), `CornellFormulaCompare` (`FormulaCompare`), `CornellWatchOutBox` (`WatchOutBox`), `CornellQuickTipBox` (`QuickTipBox`) | Env + Cmd | Hộp kiến thức | `\begin{CornellFormulaCard}[CT]{t}...\end{CornellFormulaCard}` | Các hộp công thức, cảnh báo, so sánh 2 cột và mẹo nhanh | `cornellnote.sty` |
| `\CornellGraphSketchPad` (`\GraphSketchPad`), `\CornellVariationCard` (`\VariationCard`), `\CornellGeoPad` (`\GeoPad`), `\CornellGeoSplit` (`\GeoSplit`), `geofigure` | Cmd + Env | Vẽ & Bảng | `\CornellGraphSketchPad[...]`, `\CornellVariationCard[...]` | Khung phác thảo đồ thị, bảng biến thiên và hình học | `cornellnote.sty` |
| `\CornellIndexPage`, `CornellIndexTable`, `\CornellIndexRow` (`\IndexRow`), `\CornellAuxIndexEntry`, `\CornellAuxTagEntry`, `\CornellPrintAutoIndex` (`\PrintAutoIndex`), `\CornellPrintTagIndex` (`\PrintTagIndex`), `\CornellPrintFlashcards` (`\PrintFlashcards`) | Cmd + Env | Chỉ mục & Thẻ | `\CornellIndexPage{t}{sub}`, `\CornellPrintAutoIndex` | Trang mục lục tiến độ, chỉ mục tự động & in tập flashcard | `cornellnote.sty` |
| `\CornellCover`, `\CornellBackCover`, `\CornellChapterDivider` | Command | Bìa & Chương | `\CornellCover{style=swiss,...}`, `\CornellBackCover{...}` | Trang bìa (3 style), bìa sau (QR/barcode) và trang ngăn chương | `cornellnote.sty` |
| `CornellCheatSheet`, `CornellCSBlock` (`CSBlock`), `\CornellCSItem` (`\CSItem`), `\CornellCSTable` (`\CSTable`), `\CornellCSAlert` (`\CSAlert`) | Env + Cmd | Cheat-Sheet | `\begin{CornellCheatSheet}[cols=2]...\end{CornellCheatSheet}` | Trang tổng hợp công thức 2–3 cột phong cách Bento | `cornellnote.sty` |
| `\CornellCSBadge` (`\CSBadge`), `\CornellCSStar` (`\CSStar`), `\CornellCSPriority` (`\CSPriority`), `\CornellCSKey` (`\CSKey`), `\CornellCSKeySeq` (`\CSKeySeq`), `\CornellCSDecisionTree` (`\CSDecisionTree`), `\CornellCSVisualPair` (`\CSVisualPair`), `\CornellCSMicroGraph` (`\CSMicroGraph`), `\CornellCSCubicCurve` (`\CSCubicCurve`), `\CornellCSQuarticCurve` (`\CSQuarticCurve`), `\CornellCSRationalCurve` (`\CSRationalCurve`), `\CornellCSQuadLinearCurve` (`\CSQuadLinearCurve`) | Command | Đồ họa CS | `\CornellCSBadge{core}`, `\CornellCSDecisionTree{...}` | Bộ biểu tượng, phím Casio, cây quyết định và đồ thị micro | `cornellnote.sty` |
| `CornellQuickCheck`, `\CornellQCChoice` (`\QCChoice`), `\CornellQCTrueFalse` (`\QCTrueFalse`), `\CornellQCShortAnswer` (`\QCShortAnswer`), `\CornellQCFillBubble` (`\QCFillBubble`), `\CornellQCAnswerSheet` (`\QCAnswerSheet`), `CornellQCExplanation`/`*` (`QCExplanation`/`*`), `\CornellQCSetNumber` (`\QCSetNumber`), `\CornellPrintAnswerKey` | Env + Cmd | Quick Check | `\begin{CornellQuickCheck}...\end{CornellQuickCheck}` | Bộ đề kiểm tra nhanh, phiếu OMR đáy trang và phụ lục đáp án | `cornellnote.sty` |

---

## PHẦN 5: ĐẶC TẢ CHI TIẾT PUBLIC API (DETAILED REFERENCE)

Mọi ký hiệu dưới đây được trích xuất 100% từ `src/cornellnote.sty` (phiên bản `v3.0`, 4.612 dòng). Khi tùy chọn gói `shortnames=true` (mặc định), các bí danh không tiền tố `\Cornell` được kích hoạt tự động thông qua `\__cornell_aliases_refresh:`.

### 5.1. Nhóm Cấu hình & Khung Trang Cornell

#### `\CornellSetup{<key-value list>}`
* **Mục đích:** Cập nhật tùy chọn gói `cornellnote` tại preamble hoặc giữa tài liệu.
* **Tham số:** `#1` (bắt buộc) — Danh sách `key=value` thuộc namespace `cornellnote`.
* **Ràng buộc:** Các key bố cục vật lý (`paper`, `twoside`) **chỉ được phép** đặt trước `\begin{document}`; nếu đặt trong thân tài liệu sẽ phát lỗi `layout-preamble-only`. Sau khi nạp key, lệnh gọi `\__cornell_aliases_refresh:` để đồng bộ hóa `shortnames`.

#### `\CornellHeader[<options>]{<title>}{<subtitle>}`
* **Mục đích:** Khởi tạo một trang bài học Cornell mới, vẽ banner tiêu đề trên vùng Notes + Cue, tăng bộ đếm bài học, ghi mục lục tự động (nếu `index=true`) và cập nhật PDF bookmark.
* **Tham số:**
  * `[#1]` (`O{}`, tùy chọn): Key-value thuộc `cornellnote/header-cmd`:
    * `code = <text>`: Mã bài học hiển thị ở góc/nhãn tiêu đề và bảng Chỉ mục.
    * `index = true|false` (mặc định: `true`): Có tự động ghi dòng chỉ mục vào file `.aux` qua `\CornellAuxIndexEntry` hay không.
  * `{#2}` (bắt buộc): Tiêu đề chính của bài học.
  * `{#3}` (bắt buộc): Tiêu đề phụ / mô tả ngắn hoặc ngày học.
* **Tác dụng phụ:** Đặt `\g__cornell_pagekind_str` thành `lesson`, chèn `\clearpage` trước khi vẽ banner nếu đang trong thân tài liệu.

#### `\CornellSection{<heading>}`
* **Mục đích:** Tạo tiêu đề phân mục cấp 1 ngay trong cột Notes (bên phải đường chia dọc Cornell), có gạch nhấn màu `cnAccent` và bảo vệ chống tách trang (`\Needspace`).
* **Tham số:** `{#1}` (bắt buộc) — Nội dung tiêu đề mục.

#### `\CornellCueQuestion{<text>}` *(Alias: `\CueQuestion`)*
* **Mục đích:** Đặt một câu hỏi gợi mở/câu hỏi ôn tập vào **cột Cue (cột trái)** ngang hàng với đoạn ghi chú hiện tại, kèm ký hiệu `?` màu `cnAccent`.
* **Tham số:** `{#1}` (bắt buộc) — Nội dung câu hỏi gợi ý.
* **Cơ chế an toàn:** Gọi `\__cornell_cue_emit:n`; nếu `cue-orphan-guard=true` (mặc định), tự động chèn kiểm tra khoảng trống đứng để tránh câu hỏi Cue bị mồ côi ở cuối trang.

#### `\CornellCueTag{<tag>}` *(Alias: `\CueTag`)*
* **Mục đích:** Gắn nhãn từ khóa phản xạ vào cột Cue (dạng pill badge) và tự động ghi từ khóa + số trang vào danh sách `.aux` qua `\CornellAuxTagEntry` để xuất ở `\CornellPrintTagIndex`.
* **Tham số:** `{#1}` (bắt buộc) — Tên từ khóa/nhãn phân loại.

#### `\CornellHandwritingSpace[<height>][<pattern>]` *(Alias: `\HandwritingSpace`)*
* **Mục đích:** Chèn vùng kẻ trống trong cột Notes để người học viết tay lời giải hoặc ghi chú bổ sung.
* **Tham số:**
  * `[#1]` (`O{4cm}`): Chiều cao vùng viết tay (mặc định `4cm`).
  * `[#2]` (`O{dot}`): Kiểu lưới nền cục bộ (`dot`, `squared`, `ruled`, `none`).

#### `\CornellFillBlank[<width>]{<answer>}` *(Alias: `\FillBlank`)*
* **Mục đích:** Tạo ô điền khuyết nội dòng (`\leavevmode`).
* **Chế độ hiển thị:**
  * Khi `mode=student`: Vẽ đường gạch chấm/nét liền có độ dài `[#1]` (mặc định `3cm`) để học sinh tự điền.
  * Khi `mode=teacher`: Hiển thị trực tiếp đáp án `{#2}` với định dạng nổi bật màu `cnAccent`/`cnPrimary`.

---

### 5.2. Nhóm Hộp Kiến thức & So sánh

#### Môi trường `CornellFormula[<tcolorbox-opts>]` *(Alias: `cnformula`)*
* **Mục đích:** Hộp công thức trọng tâm có thanh ray dọc bên trái (`cornell formula rail=2.4pt`), nền `cnAccent!4!white`, hỗ trợ ngắt trang (`breakable`).
* **Tham số:** `[#1]` (tùy chọn) — Tùy chọn bổ sung của `tcolorbox`.

#### Môi trường `CornellWarn[<tcolorbox-opts>]` *(Alias: `cnwarn`)*
* **Mục đích:** Hộp cảnh báo sai lầm/lưu ý quan trọng (`cornell warning rail=2.4pt`, nền `cnWarnBg`, hỗ trợ `breakable`).
* **Tham số:** `[#1]` (tùy chọn) — Tùy chọn bổ sung của `tcolorbox`.

#### Môi trường `CornellFormulaCard[<badge>]{<title>}` *(Alias: `FormulaCard`)*
* **Mục đích:** Thẻ công thức có nhãn góc (mặc định `[CT]`) và tiêu đề `{#2}`, nền `cnFaint`, viền `cnGrid` `0.6pt`, thanh ray `2.5pt`.
* **Tham số:** `[#1]` (`CT` mặc định), `{#2}` (tiêu đề thẻ).

#### Môi trường `CornellWatchOutBox[<title>]` *(Alias: `WatchOutBox`)*
* **Mục đích:** Hộp lưu ý bẫy thường gặp (tiêu đề mặc định `Bẫy thường gặp`), nền `cnWarnBg`, viền `cnWarn!35`.

#### Môi trường `CornellQuickTipBox[<title>]` *(Alias: `QuickTipBox`)*
* **Mục đích:** Hộp mẹo giải nhanh (tiêu đề mặc định `Mẹo nhẩm nhanh`), nền trắng, viền `cnGrid`, thanh ray `cornell tip rail`.

#### `\CornellFormulaSplit{<left-math-or-box>}{<right-note>}` *(Alias: `\FormulaSplit`)*
* **Mục đích:** Chia đôi hàng ngang trong cột Notes (`0.57\linewidth` bên trái cho công thức/biểu thức căn giữa, phần còn lại bên phải cho diễn giải ngắn).

#### Môi trường `CornellFormulaCompare[<tcolorbox-opts>]{<title>}{<col1-header>}{<col2-header>}` *(Alias: `FormulaCompare`)*
* **Mục đích:** Bảng hộp so sánh hai chiều (ví dụ: Đạo hàm vs. Tích phân, Trường hợp A vs. Trường hợp B) với tiêu đề hộp `{#2}` và tiêu đề 2 cột `{#3}`, `{#4}`.

---

### 5.3. Nhóm Đồ thị, Bảng biến thiên & Hình học (`olympcalc` / TikZ)

#### `\CornellGraphSketchPad[<options>]` *(Alias: `\GraphSketchPad`)*
* **Mục đích:** Vẽ khung phác thảo đồ thị hàm số trong cột Notes; tự động tích hợp engine `olympcalc` nếu gói đã nạp, hoặc rơi về lưới TikZ độc lập kèm cảnh báo `olympcalc-not-loaded` nếu thiếu.
* **Tham số `[#1]`** (`cornellnote/gsp`):
  * `width = <dim>` (mặc định `6cm`), `height = <dim>` (mặc định `5cm`)
  * `axis = true|false`: Hiện hệ trục tọa độ
  * `label = <text>`: Nhãn khung đồ thị
  * `plot-func = <expr>`: Biểu thức hàm số để vẽ (chế độ `teacher`)
  * `domain = <min:max>`, `yrange = <min:max>`: Miền xác định và khoảng giá trị trục tung
  * `show-asymptotes = true|false`, `show-extrema = true|false`: Vẽ tiệm cận và điểm cực trị
  * `tangent-at = <x>`: Vẽ tiếp tuyến tại hoành độ `<x>`
  * `student-hint = points|asymptotes|empty`: Mức gợi ý hiển thị khi `mode=student`
* **Lỗi:** Phát `unknown-local-key` nếu truyền key ngoài danh sách trên.

#### `\CornellVariationCard[<options>]` *(Alias: `\VariationCard`)*
* **Mục đích:** Vẽ thẻ Bảng biến thiên (`y'`, `y`) chuẩn SGK/ôn thi.
* **Tham số `[#1]`** (`cornellnote/variation`):
  * `title = <text>` (mặc định `Bảng biến thiên`)
  * `func = <expr>`: Biểu thức hàm số
  * `domain = <min:max>`: Miền xét biến thiên
  * `student-blank = true|false`: Khi `true` và `mode=student`, chừa trống hàng `y'` và `y` để học sinh tự điền.

#### `\CornellGeoPad[<options>]{<tikz-body>}` *(Alias: `\GeoPad`)*
* **Mục đích:** Khung vẽ hình học không gian/phẳng tương thích với `geofigure`.
* **Tham số:**
  * `[#1]` (`cornellnote/geopad`): `width` (`5.5cm`), `height`, `grid` (`dot|none`), `label`, `scope` (`true|false`), `setup` (mã TikZ khởi tạo), `fit-objects`, `padding`, `auto-fit` (`true|false`), `geo-theme` (`auto|cornell|cornell-bw|manual`), `teacher-overlay` (mã vẽ thêm chỉ hiện ở `mode=teacher`), `student-overlay` (mã vẽ thêm chỉ hiện ở `mode=student`).
  * `{#2}` (`+m`): Nội dung hình vẽ TikZ.

#### `\CornellGeoSplit[<options>]{<tikz-body>}{<text-body>}` *(Alias: `\GeoSplit`)*
* **Mục đích:** Bố cục chia đôi hình học (`\CornellGeoPad` bên trái + phần chứng minh/ghi chú `{#3}` bên phải). Nhận cùng bộ key `cornellnote/geopad` ở `[#1]`.

#### Môi trường `geofigure[<options>]`
* **Mục đích:** Môi trường shim tương thích `geofigure`. Nếu đặt lồng bên trong `\CornellGeoPad` hoặc `\CornellGeoSplit`, gói tự động chuyển nó thành một TikZ `scope` và phát thông báo `nested-geofigure`. Hỗ trợ key `theme` (`cornellnote/geofigure-shim`).

---

### 5.4. Nhóm Chỉ mục & Flashcards (Two-Pass `.aux`)

#### `\CornellIndexPage[<options>]{<title>}{<subtitle>}`
* **Mục đích:** Tạo trang Mục lục/Chỉ mục chuyên dụng (`\clearpage`, đặt pagekind thành `index`).
* **Tham số:** `[#1]` (`cornellnote/indexpage`): `auto = true|false` (mặc định `false`), `filter = all|lesson|formula` (mặc định `all`). `{#2}`: Tiêu đề trang chỉ mục; `{#3}`: Tiêu đề phụ.

#### `\CornellIndexRow{<code>}{<title>}{<page>}` *(Alias: `\IndexRow`)*
* **Mục đích:** Chèn thủ công một dòng vào bảng chỉ mục, tự động liên kết tới anchor `page.#3`.

#### Môi trường `CornellIndexTable`
* **Mục đích:** Khung bảng chỉ mục thủ công đặt tiêu đề bảng từ nhãn hệ thống `\c__cornell_index_table_label_tl`.

#### `\CornellPrintAutoIndex[<options>]` *(Alias: `\PrintAutoIndex`)*
* **Mục đích:** In bảng chỉ mục tự động thu thập từ các lần chạy `\CornellHeader` (và công thức nếu bật `index-formulas=true`) qua file `.aux`.
* **Tham số `[#1]`** (`cornellnote/autoindex`): `filter = all|lesson|formula` (mặc định `all`).

#### `\CornellPrintTagIndex` *(Alias: `\PrintTagIndex`)*
* **Mục đích:** In bảng **CHỈ MỤC TỪ KHÓA PHẢN XẠ** gom toàn bộ các thẻ được gắn bằng `\CornellCueTag`.

#### `\CornellCueFlashcard[<options>]{<front>}{<back>}` *(Alias: `\CueFlashcard`)*
* **Mục đích:** Tạo một thẻ ghi nhớ (Flashcard) gắn kèm bài học hiện tại (có thể đặt trực tiếp tại cột Cue/Notes) và tự động đăng ký vào danh sách xuất thẻ cuối chương/cuối sách (và xuất Anki nếu `export-anki=true`).
* **Tham số:** `[#1]` (`cornellnote/flashcard`): `tag = <text>`, `id = <id>`. `{#2}`: Mặt trước (câu hỏi/khái niệm). `{#3}`: Mặt sau (đáp án/công thức).

#### `\CornellPrintFlashcards[<options>]` *(Alias: `\PrintFlashcards`)*
* **Mục đích:** Dàn trang in lưới toàn bộ Flashcards đã thu thập (`\clearpage`).
* **Tham số `[#1]`** (`cornellnote/printflashcards`):
  * `chapter = all|current` (mặc định `all`)
  * `layout = duplex|foldable` (mặc định `duplex`: in mặt trước/mặt sau tương ứng để in 2 mặt; `foldable`: mặt trước-sau cạnh nhau để gập đôi).

#### Lệnh `.aux` nội bộ-công khai: `\CornellAuxIndexEntry{6 args}`, `\CornellAuxTagEntry{2 args}`
* **Mục đích:** Được `cornellnote` ghi vào file `.aux` để tái nạp ở lần biên dịch thứ 2 (`\bool_if:NF \g__cornell_document_started_bool`). Người dùng cuối không gọi trực tiếp trong `.tex`.

---

### 5.5. Nhóm Bìa Sách & Phân Chương (Cover, Back Cover, Chapter Divider)

#### `\CornellCover{<key-value list>}`
* **Mục đích:** Vẽ trang bìa trước toàn trang với 3 phong cách thiết kế.
* **Key (`cornellnote/cover`):**
  * `style = swiss|obsidian|blueprint` (mặc định `swiss`)
  * `subject = <text>`, `title = <text>`, `subtitle = <text>`, `author = <text>`, `edition = <text>`, `badge = <text>`
* **Lỗi:** Phát `unknown-local-key` nếu truyền key không hợp lệ.

#### `\CornellBackCover{<key-value list>}`
* **Mục đích:** Vẽ trang bìa sau toàn trang kèm mã QR (sử dụng gói `qrcode` nếu có; nếu không có sẽ vẽ khối QR minh họa và phát cảnh báo `qrcode-fallback`).
* **Key (`cornellnote/back`):** `brand`, `tagline`, `price`, `isbn`, `website`, `qr-url`.
* **Lỗi:** Phát `unknown-local-key` nếu truyền key không hợp lệ.

#### `\CornellChapterDivider{<key-value list>}`
* **Mục đích:** Vẽ trang chuyển chương toàn trang với số chương lớn, watermark toán học, danh sách chủ đề và mục tiêu chương; đồng thời đồng bộ tab lề chương nếu `tabs=true`.
* **Key (`cornellnote/chap`):** `number`, `short-title`, `title`, `subtitle`, `watermark-math`, `topics`, `goals`.
* **Lỗi:** Phát `unknown-local-key` nếu truyền key không hợp lệ.

---

### 5.6. Nhóm Bảng Tóm Tắt Cheat Sheet (`CornellCheatSheet`)

#### Môi trường `CornellCheatSheet[<options>]`
* **Mục đích:** Bảng tổng hợp kiến thức mật độ cao dạng 2 hoặc 3 cột, tối ưu cho ôn tập nhanh.
* **Key `[#1]` (`cornellnote/cs`):**
  * `cols = 2|3`: Số cột bố cục
  * `title = <text>`: Tiêu đề Cheat Sheet
  * `chapter-tag = <text>`: Nhãn chương ở banner
  * `rule = true|false`: Đường kẻ phân cột
  * `priority = 1|2|3`: Mức độ ưu tiên mặc định
  * `card = <text>`, `scan = <text>`, `qr-url = <url>`: Mã thẻ, nhãn quét và QR liên kết
* **Lỗi:** Phát `unknown-local-key` nếu truyền key không hợp lệ.

#### Môi trường `CornellCSBlock[<color>]{<title>}{<subtitle>}` *(Alias: `CSBlock`)*
* **Mục đích:** Khối kiến thức con bên trong `CornellCheatSheet` (`enhanced jigsaw, breakable`), viền mặc định `cnAccent`.

#### Lệnh con trong Cheat Sheet:
* `\CornellCSItem{<label>}{<math>}` *(Alias: `\CSItem`)*: Cặp nhãn chữ + công thức toán tự động căn lề.
* `\CornellCSTable{<col-spec>}{<rows>}` *(Alias: `\CSTable`)*: Bảng thu gọn (`tabcolsep=3pt`, `arraystretch=1.25`).
* `\CornellCSAlert{<text>}` *(Alias: `\CSAlert`)*: Hộp cảnh báo mini nền `cnWarnBg`.
* `\CornellCSBadge{<type>}` *(Alias: `\CSBadge`)*: Nhãn pill chuẩn hóa. Giá trị hợp lệ duy nhất: `core` (*CỐT LÕI 7+*), `vdc` (*VDC 9+*), `trap` (*HAY SAI!*), `fast` (*GIẢI NHANH 5s*). Truyền giá trị khác sẽ phát lỗi `unknown-badge`.
* `\CornellCSStar` *(Alias: `\CSStar`)* & `\CornellCSPriority{<1|2|3>}` *(Alias: `\CSPriority`)*: Vẽ ngôi sao đánh giá mức độ ưu tiên (1 đến 3 sao).
* `\CornellCSKey{<keycap>}` *(Alias: `\CSKey`)* & `\CornellCSKeySeq{<k1,k2,...>}` *(Alias: `\CSKeySeq`)*: Vẽ nút phím bấm Casio/phím tắt đơn lẻ hoặc chuỗi phím cách nhau bởi dấu phẩy.
* `\CornellCSDecisionTree{<root>}{<cond1>}{<leaf1>}{<cond2>}{<leaf2>}` *(Alias: `\CSDecisionTree`)*: Sơ đồ cây quyết định 2 nhánh bằng TikZ.
* `\CornellCSVisualPair{<left-visual>}{<right-text>}` *(Alias: `\CSVisualPair`)*: Cặp minh họa trực quan (`0.35\linewidth` trái + chữ phải).
* `\CornellCSMicroGraph[<options>]{<caption>}` *(Alias: `\CSMicroGraph`)*: Đồ thị thu nhỏ trong Cheat Sheet. Key (`cornellnote/micrograph`): `func`, `domain` (mặc định `-3:3`), `yrange`.
* Nhóm vẽ dáng đồ thị sơ đồ nhanh (`\CS*` aliases):
  * `\CornellCSCubicCurve{<sign-a>}{<sign-delta>}` *(Alias: `\CSCubicCurve`)*: Dáng đồ thị hàm bậc 3 (`+`/`-`).
  * `\CornellCSQuarticCurve{<sign-a>}{<sign-ab>}` *(Alias: `\CSQuarticCurve`)*: Dáng đồ thị hàm trùng phương (`+`/`-`).
  * `\CornellCSRationalCurve{<sign-ad-bc>}` *(Alias: `\CSRationalCurve`)*: Dáng đồ thị hàm phân thức bậc 1/1 (`+`/`-`).
  * `\CornellCSQuadLinearCurve{<sign-a>}{<extrema-flag>}` *(Alias: `\CSQuadLinearCurve`)*: Dáng đồ thị hàm bậc 2/bậc 1 (`+`/`-`).

---

### 5.7. Nhóm Đề Kiểm Tra Nhanh & OMR (`CornellQuickCheck`)

#### Môi trường `CornellQuickCheck[<options>]`
* **Mục đích:** Môi trường bài kiểm tra nhanh cuối bài/chương, tự động đánh số câu, thu thập đáp án + lời giải để in ở `\CornellPrintAnswerKey`, và có thể vẽ phiếu tô OMR ngay đáy trang.
* **Key `[#1]` (`cornellnote/qc`):**
  * `title = <text>`: Tiêu đề bài kiểm tra
  * `time = <text>`: Thời gian làm bài
  * `target-score = <text>`: Điểm mục tiêu
  * `cols = 1|2`: Số cột trình bày câu hỏi
  * `sheet-layout = auto|standard|compact|none`: Kiểu phiếu tô OMR đáy trang
  * `notes-box = true|false`: Hiện khung ghi chú nháp
  * `qr-url = <url>`: Mã QR xem đáp án online
* **Lỗi:** Phát `unknown-local-key` nếu truyền key không hợp lệ.

#### Các lệnh câu hỏi & tiện ích trong `CornellQuickCheck`:
* `\CornellQCChoice{<stem>}{<A>}{<B>}{<C>}{<D>}[<ans>]` *(Alias: `\QCChoice`)*: Câu hỏi trắc nghiệm 4 lựa chọn; `[<ans>]` (`A`–`D`) dùng để tự tô đậm/ghi vào Answer Key.
* `\CornellQCTrueFalse{<stem>}{<a>}{<b>}{<c>}{<d>}[<ans-list>]` *(Alias: `\QCTrueFalse`)*: Câu hỏi Đúng/Sai 4 ý (`a,b,c,d`); `[<ans-list>]` chứa chuỗi đáp án (VD: `D,S,D,D`).
* `\CornellQCShortAnswer{<stem>}[<ans>][<box-width>]` *(Alias: `\QCShortAnswer`)*: Câu hỏi trả lời ngắn (độ rộng ô mặc định `2.2cm`).
* `\CornellQCSetNumber{<n>}` *(Alias: `\QCSetNumber`)*: Đặt lại số thứ tự câu hỏi tiếp theo thành `<n>` (`\setcounter{cn@qc}{\numexpr#1-1\relax}`).
* `\CornellQCFillBubble[<prefix>]{<q-num>}{<choice>}` *(Alias: `\QCFillBubble`)* & `\CornellQCAnswerSheet` *(Alias: `\QCAnswerSheet`)*: Tô ô OMR thủ công hoặc chèn phiếu tô OMR tại vị trí chỉ định.
* Môi trường `CornellQCExplanation` & `CornellQCExplanation*` *(Alias: `QCExplanation`, `QCExplanation*`)*: Gắn lời giải chi tiết cho câu hỏi liền trước (`*` hỗ trợ nội dung verbatim). Nếu đặt khi chưa có câu hỏi nào trước đó sẽ phát lỗi `solution-without-question`.
* `\CornellPrintAnswerKey[<options>]` *(không có shortname alias)*: Sang trang mới (`\clearpage`) và in toàn bộ bảng đáp án + lời giải đã thu thập. Key (`cornellnote/key`): `cols = 1|2` (mặc định `2`).

---

## PHẦN 6: KỊCH BẢN PHỐI HỢP THỰC CHIẾN (COMPOSITIONAL WORKFLOW RECIPES)

### 6.1. Công thức 1: Trang bài học Cornell hoàn chỉnh (Header + Cue + Formula + Đồ thị + Summary)

```latex
\documentclass[11pt]{article}
\usepackage[
  paper=a4,
  grid=dot,
  mode=student,
  theme=obsidian,
  tabs=true,
  total-chapters=6,
  active-chapter=1
]{cornellnote}

\begin{document}
\CornellHeader[code=C1-B1, index=true]{Tính đơn điệu của hàm số}{Chương 1 · Giải tích 12}

\CornellSection{1. Định lý xét dấu đạo hàm}
\CueQuestion{Điều kiện đủ để hàm số đồng biến trên khoảng $K$ là gì?}
\CueTag{Đơn điệu}

\begin{CornellFormula}
Cho hàm số $y = f(x)$ có đạo hàm trên $K$:
\begin{itemize}
  \item $f'(x) > 0, \forall x \in K \implies f(x)$ đồng biến trên $K$.
  \item $f'(x) < 0, \forall x \in K \implies f(x)$ nghịch biến trên $K$.
\end{itemize}
\end{CornellFormula}

\begin{WatchOutBox}[Bẫy dấu bằng]
Với hàm phân thức bậc $1/1$, tuyệt đối \textbf{không} lấy dấu ``$=$'' tại $f'(x) \ge 0$.
\end{WatchOutBox}

\VariationCard[title=Bảng biến thiên mẫu, func=x^3 - 3*x, domain=-2:2, student-blank=true]
\GraphSketchPad[width=6.5cm, height=4.5cm, axis=true, plot-func=x^3-3*x, domain=-2:2, student-hint=points]

\CueFlashcard[tag=DonDieu, id=FC01]{Điều kiện đồng biến của $y=\frac{ax+b}{cx+d}$?}{$ad - bc > 0$ trên từng khoảng xác định.}
\end{document}
```

### 6.2. Công thức 2: Bộ ôn tập cuối chương (Cheat Sheet + Quick Check + Answer Key + Flashcards)

```latex
% Đóng gói trang tóm tắt Cheat Sheet 3 cột
\begin{CornellCheatSheet}[cols=3, title=TỔNG ÔN HÀM SỐ, chapter-tag=CHƯƠNG 1, rule=true]
  \begin{CSBlock}[cnAccent]{Khảo sát hàm bậc 3}{\CSBadge{core} \CSPriority{3}}
    \CSItem{Cực trị}{\Delta_{y'} = b^2 - 3ac > 0}
    \CSCubicCurve{+}{+}
    \CSAlert{Đồ thị luôn nhận điểm uốn $I$ làm tâm đối xứng.}
  \end{CSBlock}
  \begin{CSBlock}[cnWarn]{Bấm máy Casio}{\CSBadge{fast}}
    \CSKeySeq{MENU,9,2,3}
  \end{CSBlock}
\end{CornellCheatSheet}

% Đề kiểm tra nhanh 10 phút kèm phiếu OMR
\begin{CornellQuickCheck}[title=Kiểm tra nhanh 10 phút, time=10p, target-score=9+, cols=2, sheet-layout=compact]
  \QCChoice{Hàm số $y=x^3-3x$ nghịch biến trên khoảng nào?}{$(-\infty;-1)$}{$(-1;1)$}{$(1;+\infty)$}{$\mathbb{R}$}[B]
  \begin{QCExplanation}
    Ta có $y' = 3x^2 - 3 < 0 \iff x \in (-1; 1)$. Chọn B.
  \end{QCExplanation}
\end{CornellQuickCheck}

% Xuất đáp án & bộ thẻ Flashcard ở cuối sách
\CornellPrintAnswerKey[cols=2]
\CornellPrintFlashcards[chapter=all, layout=duplex]
```

---

## PHẦN 7: HƯỚNG DẪN TÙY BIẾN AN TOÀN, HOOKS & RANH GIỚI NỘI BỘ

1. **Nguyên tắc tùy biến an toàn cho người dùng cuối:**
   * Chỉ sử dụng `\CornellSetup{...}` với các khóa công khai thuộc `cornellnote` (xem Phần 2).
   * Tùy biến màu sắc chỉ nên thực hiện bằng `\colorlet` lên các color token công khai (`cnAccent`, `cnPrimary`, `cnWarn`, `cnGrid`, `cnFaint`, `cnEmerald`, `cnCrimson`, `cnWarnBg`) sau khi nạp gói.
   * Chỉ thay đổi nhãn văn bản thông qua các key `datelabel`, `pagelabel`, `level1`–`3`, `kicker`, `summarytitle`, `handwritinglabel`, `indexkicker`, `namelabel`, `schoollabel`, `goallabel`, `flashlabel`.
2. **Ranh giới Nội bộ (KHÔNG gọi trực tiếp trong tài liệu người dùng):**
   * **Macro expl3 nội bộ:** Mọi tên lệnh/biến bắt đầu bằng `\__cornell_*`, `\l__cornell_*`, `\g__cornell_*`, `\c__cornell_*` là chi tiết cài đặt riêng, có thể thay đổi giữa các bản vá.
   * **Macro LaTeX2e nội bộ (`@`):** Mọi lệnh chứa `@` như `\cn@wide`, `\cn@tag`, `\cn@qreg`, `\cn@qstoreopts`, `\cn@cs@keys`, `\cn@qc@keys`, `\cn@key@keys`, `\cn@cs@begin`, `\cn@qc@begin`, `\cn@iconkey`, `\cn@badge@*`, `\cn@curans`, `\cn@sa`, `\cn@sg`.
   * **Môi trường nội bộ:** `cn@flashbox`, `cn@csalert`, `cn@solinline`, `cn@keybox`, và bộ đếm `cn@qc`, hộp `\cn@csa`, `\cn@csb`, `\cn@tbx`.

---

## PHẦN 8: DANH MỤC CHẨN ĐOÁN, MÃ LỖI & XỬ LÝ SỰ CỐ (DIAGNOSTICS)

Bảng dưới đây liệt kê 100% các thông báo lỗi và cảnh báo được định nghĩa trong `src/cornellnote.sty`:

| Mã / Nguồn thông báo | Mức độ | Điều kiện kích hoạt | Cách khắc phục |
| :--- | :--- | :--- | :--- |
| `cornellnote / unknown-package-key` | Error (`\msg_error:nnn`) | Truyền tùy chọn không tồn tại vào `\usepackage[...]{cornellnote}` hoặc `\CornellSetup{...}`. | Kiểm tra chính tả theo danh sách key hợp lệ tại Phần 2. |
| `cornellnote / unknown-local-key` | Error (`\msg_error:nnxxx`) | Truyền key sai vào `\CornellGraphSketchPad`, `\CornellCover`, `\CornellBackCover`, `\CornellChapterDivider`, `CornellCheatSheet`, `CornellQuickCheck`, hoặc `\CornellPrintAnswerKey`. | Xem đúng bộ key cục bộ được liệt kê trong thông báo lỗi hoặc Phần 5. |
| `cornellnote / unknown-badge` | Error (`\msg_error:nnn`) | Gọi `\CornellCSBadge{<x>}` với `<x>` không thuộc `{core, vdc, trap, fast}`. | Chỉ dùng 1 trong 4 giá trị: `core`, `vdc`, `trap`, `fast`. |
| `cornellnote / layout-preamble-only` | Error (`\msg_error:nnn`) | Đổi `paper` hoặc `twoside` bằng `\CornellSetup{...}` sau `\begin{document}`. | Di chuyển thiết lập `paper` và `twoside` lên preamble. |
| `cornellnote / solution-without-question` | Error (`\msg_error:nnnn`) | Mở `CornellQCExplanation` / `QCExplanation*` trước khi có bất kỳ `\QCChoice`, `\QCTrueFalse` hoặc `\QCShortAnswer` nào. | Đặt ít nhất 1 câu hỏi QuickCheck phía trên môi trường lời giải. |
| `cornellnote / olympcalc-not-loaded` | Warning / Info (`\msg_new:nnn`) | Dùng `\CornellGraphSketchPad` khi chưa nạp gói `olympcalc`. | Nạp `\usepackage{olympcalc}` nếu muốn vẽ đồ thị giải tích tự động, hoặc giữ nguyên để dùng lưới dự phòng. |
| `cornellnote / nested-geofigure` | Warning / Info (`\msg_new:nnn`) | Lồng `\begin{geofigure}` bên trong `\CornellGeoPad` hoặc `\CornellGeoSplit`. | Gói tự động chuyển `geofigure` thành TikZ `scope`; có thể giữ nguyên hoặc viết lệnh TikZ trực tiếp. |
| `cornellnote / qrcode-fallback` | Warning / Info (`\msg_new:nnn`) | Dùng `qr-url` trong `\CornellBackCover` khi không có gói `qrcode`. | Cài/nạp gói `qrcode` để tạo mã QR thật, hoặc bỏ qua nếu chấp nhận hình QR minh họa. |
| `\PackageWarning{cornellnote}` (Dòng 773) | PackageWarning | Biên dịch bằng `pdfLaTeX` trên hệ thống thiếu encoding `T5` cho tiếng Việt. | Khuyến nghị biên dịch bằng **XeLaTeX** hoặc **LuaLaTeX**, hoặc cài gói `vntex`/`t5enc`. |

---

## PHẦN 9: NHẬT KÝ ĐỐI SOÁT SPEC vs. CODE & BẢO TOÀN ĐỘ KHỚP (RECONCILIATION LOG)

* **Nguồn kiểm toán duy nhất (SSOT):** `d:\1. TexLive Wrapper\Style_Sources\Book\book-07-20261122-cornell-notebooks\src\cornellnote.sty` (`v3.0`, 4.612 dòng).
* **Phạm vi đối soát:**
  1. Toàn bộ 18 tùy chọn gói chính + 13 key nhãn văn bản trong `\keys_define:nn { cornellnote }`.
  2. Toàn bộ 17 nhóm `l3keys` cục bộ (`header-cmd`, `indexpage`, `autoindex`, `idxentry`, `flashcard`, `fc-entry`, `printflashcards`, `gsp`, `micrograph`, `variation`, `geopad`, `geofigure-shim`, `cover`, `back`, `chap`, `cs`, `qc`, `key`).
  3. Toàn bộ lệnh `\Cornell*`, 13 môi trường công khai (`CornellFormula`, `CornellWarn`, `CornellFormulaCard`, `CornellWatchOutBox`, `CornellQuickTipBox`, `geofigure`, `CornellIndexTable`, `CornellFormulaCompare`, `CornellCheatSheet`, `CornellCSBlock`, `CornellQuickCheck`, `CornellQCExplanation`, `CornellQCExplanation*`) cùng toàn bộ bí danh `shortnames=true` tại dòng 4532–4609.
  4. Toàn bộ 9 mã lỗi/cảnh báo (`\msg_new` và `\PackageWarning`).
* **Trạng thái:** Hoàn tất 100% đối soát mã nguồn; tách bạch rành mạch giữa Public API và Internal Namespace (`\cn@*`, `\__cornell_*`).


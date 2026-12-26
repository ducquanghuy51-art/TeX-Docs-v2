# TÀI LIỆU THAM CHIẾU API: `pearson_physics` (`book-08`)

> **Trạng thái tài liệu:** Chuẩn sản xuất (`Code-Is-Truth & Zero-Drift`).  
> **Nguồn chân lý mã nguồn:**
> - `src/pearson_physics_tokens.sty` (`v1.1`, 573 dòng)
> - `src/modules/pearson_physics_components.sty` (`v1.1`, 773 dòng)
> - `src/modules/pearson_physics_pages.sty` (`v1.1`, 316 dòng)
> - `src/modules/pearson_physics_vectors.sty` (`v1.1`, 93 dòng)

---

<!-- API-CANONICAL-MAP:START -->
> **Hồ sơ chuẩn hóa:** Mã dự án `book-08` · Gói/Lớp `pearson_physics` · Loại: Package (`.sty`) · Engine: LuaLaTeX · Tiền tố API: `\PT...` + PascalCase

### Bảng Ánh xạ 9 Nhóm Chức năng Chuẩn (Canonical API Map)

| Nhóm chức năng chuẩn | Lệnh / Môi trường tương ứng trong gói |
| :--- | :--- |
| 1. Cấu hình động (`setup`) | `\PTSetChapter`, `\PTRunningHead` |
| 2. Trang bìa / Đầu sách (`frontmatter` / `cover`) | `\TOCFront`, `\TOCPart`, `\TOCChapter`, `\TOCSection`, `\TOCRow` |
| 3. Mở chương / Chủ đề / Đề thi (`opener`) | `\ChapterOpenerPage`, `\ChapterOpenerKit`, `\ChapterOpenerSidebar`, `\PTBriefChapter` |
| 4. Mục tiêu / Yêu cầu cần đạt (`objectives`) | `\PTGoalsLead` |
| 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`) | `\KeyTermsBlock` |
| 6. Ví dụ mẫu (`example`) | `\WorkedExample` |
| 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`) | `ProblemsGrid`, `\ProblemsTitle`, `\ProblemSection`, `\ProblemItem`, `\TestYourUnderstanding` |
| 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`) | `\PTAnswerHead`, `\PTOpeningAnswer` |
| 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`) | `\CautionBox`, `\StrategyBox`, `ChapterSummary`, `\SummaryRow`, `\SummaryFig` |
<!-- API-CANONICAL-MAP:END -->

## PHẦN 1: TỔNG QUAN HỆ THỐNG, KIẾN TRÚC & QUICK START

### 1.1. Thông tin định danh
* **Tên hệ thống:** Bộ gói `pearson_physics_*` (4 gói mô-đun liên kết).
* **Phiên bản:** `2026/11/27 v1.1`.
* **Loại hệ thống:** **Loại A — Hệ thống Thiết kế Sách Giáo khoa Đại học (Textbook Design System)** theo phong cách *University Physics (Pearson edition)*, tối ưu cho sách 2 mặt phản chiếu (`twoside` mặc định, hỗ trợ `oneside` theo `ADR-013`).
* **Phạm vi ứng dụng:** Sách giáo khoa Vật lý / Khoa học Tự nhiên đại học có trang mở chương ảnh hero 42%, bố cục 2 cột phản chiếu (65.5% nội dung chính + 31.0% cột lề), hộp chiến lược giải toán, ví dụ mẫu tự động chia 2 cột & nhãn `Continued`, bảng zebra, trang tóm tắt nền kem, và lưới bài tập 3 cột.

### 1.2. Yêu cầu Môi trường & Đồ thị Phụ thuộc
* **Engine hỗ trợ:** **XeLaTeX** hoặc **LuaLaTeX** (khuyến nghị bắt buộc để dùng `EB Garamond`, `Source Sans Pro`, `Libertinus Math` và hỗ trợ tiếng Việt đầy đủ).
* **Chính sách `pdfLaTeX` (`ADR-023`):** Mặc định **chặn bằng `\PackageError`** khi biên dịch trên `pdfLaTeX`, trừ khi truyền tùy chọn `allowpdftex` (chỉ dùng cho tài liệu không dấu, fallback sang `mathptmx` Times + `helvet` + `microtype`).
* **Gói phụ thuộc cốt lõi:**
  * `pearson_physics_tokens.sty`: `iftex`, `xcolor`, `geometry`, `changepage` (`[strict]`), `fancyhdr`, `graphicx`, `setspace`, `paracol`, `fontspec` + `unicode-math` (Xe/LuaTeX) hoặc `fontenc`/`inputenc`/`mathptmx`/`helvet`/`microtype` (`pdfLaTeX` với `allowpdftex`).
  * `pearson_physics_components.sty`: `pearson_physics_tokens`, `tcolorbox` (`[most]`, `skins`, `breakable`), `tikz` (`calc`), `lettrine`, `graphicx`, `array`, `colortbl`, `xparse`, `multicol`, `needspace`, `eso-pic`, `longtable`.
  * `pearson_physics_pages.sty`: `pearson_physics_tokens`, `pearson_physics_components`, `pearson_physics_vectors`, `multicol`, `needspace`, `eso-pic`.
  * `pearson_physics_vectors.sty`: `pearson_physics_tokens`, `tikz` (`arrows.meta`, `calc`, `decorations.pathreplacing`, `shapes.geometric`, `shapes.misc`), `graphicx`.
* **Thứ tự nạp gói:** Nạp `pearson_physics_pages` sẽ tự động kéo theo cả 3 gói còn lại. Nếu truyền tùy chọn gói (`nobodydefaults`, `nopagestyle`, `nomathsizes`, `allowpdftex`), phải truyền ở gói **được nạp đầu tiên** (các gói nạp sau sẽ chuyển tiếp tùy chọn nếu `pearson_physics_tokens` chưa nạp, hoặc phát `PackageWarning` nếu đã nạp rồi).

### 1.3. Bản đồ Kiến trúc Mô-đun
| Tệp nguồn | Vai trò kiến trúc |
| :--- | :--- |
| `src/pearson_physics_tokens.sty` | Lõi Design Tokens (`COL-*`, `TYP-*`, `STR-*`, `PAD-*`), bộ máy font Unicode/pdfTeX, lưới phản chiếu `paracol` (`\PGRow`, `\PGThreeCol`, `\PGFullWidth`), ghi mark running head qua `.aux`, page style `fancy` & `PTspecial`. |
| `src/modules/pearson_physics_components.sty` | Các thành phần sư phạm: đánh số theo chương (`\PTSetChapter`), `\CautionBox`, `\StrategyBox`, `\WorkedExample` (tự cân bằng 2 cột & `Continued`), `\TestYourUnderstanding`, `AcademicZebraTable`, `\FrontiersSidebar`, `\ChapterOpenerKit`. |
| `src/modules/pearson_physics_pages.sty` | Mẫu trang cấp cao: `\SectionHead`, `\PTSubsection`, `DetailedContents`, `PTBriefContents`, `\ChapterOpenerPage`, `\BodyRow`, `ChapterSummary`, `\KeyTermsBlock`, `ProblemsGrid` (3 cột), `\ProblemsTitle`. |
| `src/modules/pearson_physics_vectors.sty` | Bộ style TikZ cho vectơ & hình vẽ kỹ thuật (`vbase`, `vres`, `vaux`, ...), `\PTSetSizeTikz`, `\FigIn`, `\PTFigCaption`, `\FigNumber`. |

### 1.4. Ví dụ Tối thiểu Chạy ngay (MWE)
```latex
% !TEX program = xelatex
\documentclass[10pt]{book}
\usepackage{pearson_physics_pages}

\begin{document}
\ChapterOpenerPage[Units, Physical Quantities, and Vectors]{1}{none}{%
  \lettrine{P}{hysics} is an experimental science based on observation and measurement.%
}{How do vectors describe motion in three dimensions?}{%
  \item Use SI units and unit conversion consistently.
  \item Add and subtract vectors graphically and by components.
}

\SectionHead{1.1}{Standards and Units}
\BodyRow{%
  Every physical quantity requires both a number and a unit.
  \CautionBox{Significant Figures}{Do not round intermediate results prematurely.}
}{%
  \PTFigCaption{1.1}{Standard SI base units in mechanics.}
}
\end{document}
```

---

## PHẦN 2: TÙY CHỌN KHỞI TẠO & CẤU HÌNH TOÀN CỤC (OPTIONS & CASCADE)

### 2.1. Bảng 100% Package Options
Tất cả 4 gói đều chấp nhận 4 tùy chọn sau (khai báo tại `pearson_physics_tokens.sty`, các gói còn lại forward tự động nếu `pearson_physics_tokens` chưa nạp):

| Tên tùy chọn | Kiểu / Giá trị | Mặc định | Tác dụng & Tương tác | Neo nguồn |
| :--- | :--- | :--- | :--- | :--- |
| `nobodydefaults` | Cờ (Boolean) | Tắt (`\PTBodyDefaultstrue`) | Tắt thiết lập mặc định của gói đối với font thân, màu chữ `PTInk`, cỡ chữ `10pt`/`13.5pt` (`\PTBodyDefaultsfalse`). Vẫn áp dụng geometry, font engine và `paracol`. | `pearson_physics_tokens.sty` (`L25`) |
| `nopagestyle` | Cờ (Boolean) | Tắt (`\PTPageStyletrue`) | Tắt thiết lập `fancyhdr` (`\pagestyle{fancy}` và `PTspecial`), giữ nguyên page style của lớp tài liệu gốc (`\PTPageStylefalse`). | `pearson_physics_tokens.sty` (`L26`) |
| `nomathsizes` | Cờ (Boolean) | Tắt (`\PTMathSizestrue`) | Tắt khai báo `\DeclareMathSizes` cho cỡ nhãn hình `8.5pt` (`\PTMathSizesfalse`). | `pearson_physics_tokens.sty` (`L27`) |
| `allowpdftex` | Cờ (Boolean) | Tắt (`\PTAllowPDFTeXfalse`) | Cho phép biên dịch trên `pdfLaTeX` bằng font fallback Times (`mathptmx`) + Helvetica (chỉ hỗ trợ văn bản không dấu). | `pearson_physics_tokens.sty` (`L30`) |

> **Lưu ý về Class Option `oneside` (`ADR-013`):** Gói tự động kiểm tra `\@classoptionslist`. Nếu `\documentclass[oneside]{...}` được dùng, `\ifPTOneSide` bật `true` và lưới không phản chiếu lề trái/phải. Mặc định (`twoside`) kích hoạt `\twosided[pc]` cho `paracol`.

### 2.2. Lệnh Cấu hình & Thứ tự Ưu tiên (Configuration Cascade)
Hệ thống không dùng macro `\pkgsetup{...}` dạng key-value; thay vào đó, việc cấu hình sử dụng **Token Override** bằng `\renewcommand` / `\colorlet` trong preamble (trước `\begin{document}`):
1. **Mặc định hệ thống (`pearson_physics_tokens.sty`)** $\to$
2. **Tùy chọn khi nạp gói đầu tiên** (`\usepackage[nopagestyle]{pearson_physics_pages}`) $\to$
3. **Ghi đè Token ở Preamble** (`\colorlet`, `\renewcommand{\PTChapterLabel}{...}`, `\renewcommand{\PTProblemsLead}{...}`, `\renewcommand{\PTZebraNoteLabel}{...}`) $\to$
4. **Tham số cục bộ trên từng lệnh/môi trường** (VD: `\StrategyBox[2]{...}`, `\ChapterOpenerKit[Title]{...}`).

---

## PHẦN 3: NỀN TẢNG HỆ THỐNG — DESIGN TOKENS (SSOT)

Mọi Design Token đều được định nghĩa tập trung tại `src/pearson_physics_tokens.sty`.

### 3.1. Bảng Màu Công khai (29 màu theo `ADR-019`)
| Nhóm | Token màu | Mã HEX / Định nghĩa | Vai trò thiết kế |
| :--- | :--- | :--- | :--- |
| **Chủ đạo & Nhấn** | `PTNavy` | `#0F3D5E` | Xanh Navy chủ đạo (tiêu đề chương, số mục, quy tắc đóng) |
| | `PTSlateBlue` | `#1B5E80` | Thanh tiêu đề hộp Chiến lược, hàng tiêu đề bảng Zebra |
| | `PTVermilion` | `#E03C1F` | Đỏ cam nhấn (vạch hộp Caution, nét vectơ, số chương 70pt, drop-cap) |
| | `PTVermilionText` | `#C8321A` | Đỏ cam cho chữ nhỏ ($\le 10$pt), đạt chuẩn tương phản $\ge 4.5:1$ |
| | `PTMagenta` | `#C81E78` | Hồng nhấn chữ số có nghĩa (`\SigFig`), vectơ `vred` |
| **Nền & Viền hộp** | `PTSummaryCream` | `#FDF7D5` | Nền trang `ChapterSummary` và hộp `KeyTermsBlock` |
| | `PTIceCyan` | `#EBF5F8` | Nền hộp `StrategyBox`, `TestYourUnderstanding`, hàng lẻ bảng Zebra |
| | `PTBoxBorder` | `#8FBED1` | Viền hộp xanh và đường kẻ phân hàng bảng Zebra |
| | `PTFrontierBg` | `#EEF3F6` | Nền hộp `FrontiersSidebar` |
| | `PTZebraEven` | `#F5FAFC` | Nền hàng chẵn bảng Zebra |
| | `PTCautionBg` | `#FDF2F0` | Nền hộp `CautionBox` |
| | `PTHeroGrey` | `#EEF1F4` | Khối nền tab số chương trên trang mở chương |
| **Chữ & Đường kẻ** | `PTInk` | `#1A1A1A` | Màu chữ thân chính |
| | `PTInkMuted` | `#475569` | Chữ phụ, running header, bản quyền chân trang |
| | `PTRule` | `#B8C2CC` | Đường kẻ header `0.5pt` |
| | `PTRuleLight` | `#CBD5E1` | Đường kẻ mảnh nhạt (divider, cột mục lục) |
| | `PTRuleSummary` | `#C8BFA8` | Đường kẻ ngang giữa các hàng `SummaryRow` |
| **Mục lục** | `PTTocAccent` | `#1E7898` | Tên chương và số trang trong `DetailedContents` / `PTBriefContents` |
| | `PTTocInk` | `#1E293B` | Màu chữ các mục trong mục lục |
| **Vectơ & Hình** | `PTVecBase` | `#7F520F` | Vectơ cơ sở `A` (tương phản 6.7:1 trên trắng) |
| | `PTVecAux` | `#0077B6` | Vectơ phụ `D`, `E`, `-B` |
| | `PTVecResult` | `= PTVermilion` | Bí danh màu vectơ kết quả `R`, `C` |
| | `PTVecOrange` | `#DB7B26` | Vectơ cam phụ `B` |
| | `PTVecSummary` | `#3B82B6` | Vectơ kết quả trong hình trang Summary |
| **Minh họa chuyên biệt** | `PTCricket`, `PTBrick`, `PTTape`, `PTMapGreen`, `PTBuilding`, `PTTree` | `#B91C1C`, `#D69E8E`, `#F6C884`, `#D8E8D2`, `#E2B96F`, `#7CA678` | Bảng màu minh họa vật lý thực nghiệm (bóng, trụ, thước dây, bản đồ) |

### 3.2. Bố cục Trang, Lưới Cột & Thang Cỡ chữ (`TYP-*` / `PAD-*` / `STR-*`)
* **Khổ giấy & Lề (`ADR-001`, `ADR-010`):** Khổ tùy biến `210mm × 275mm`; `\PTMarginTop=38pt`, `\PTMarginBottom=40pt`, `\PTMarginInner=48pt`, `\PTMarginOuter=52pt`.
* **Tỷ lệ lưới cột (`\PGMainW`, `\PGMarginW`, `\PGGutterW`, `\PGColThreeW`, `\PGGutterThreeW`, `\PGFullW`):**
  * 2 cột bất đối xứng (`\BodyRow` / `\PGRow`): `\PTRatioMain=0.655`, `\PTRatioGutter=0.035`, `\PTRatioMargin=0.310`.
  * 3 cột đều (`ProblemsGrid` / `\PGThreeCol`): `\PTRatioThree=0.312`, `\PTRatioThreeGutter=0.032`.
* **Thang cỡ chữ & Leading (`\PTSetSize{size}{lead}`):**
  * `\PTBase=10pt` / `\PTLeadBody=13.5pt` (lưới dọc `\PTGrid=4.5pt`, `\PTGridLine=13.5pt`)
  * `\PTSizeChapterNum=70pt`, `\PTSizeChapterTitle=24pt` (`\PTLeadChapterTitle=27pt`, `\PTLeadOpenerTitle=26pt`)
  * `\PTSizeProblems=19.5pt` (`\PTLeadProblems=22.5pt`), `\PTSizeSection=15.5pt` (`\PTLeadSection=18pt`), `\PTSizeGroup=12.5pt` (`\PTLeadGroup=13.5pt`)
  * `\PTSizeSubhead=11.2pt`, `\PTSizeFolio=10.5pt`, `\PTSizeKeyHead=10.5pt`, `\PTSizeSidebarName=10.5pt`, `\PTSizeKicker=10pt`
  * `\PTSizeBoxTitle=9.5pt`, `\PTSizeBoxBody=9.2pt` (`\PTLeadBox=12pt`), `\PTSizeTableHead=8.8pt`, `\PTSizeProblem=8.8pt` (`\PTLeadProblem=11pt`)
  * `\PTSizeSidebarBody=8.6pt` (`\PTLeadSidebarBody=10.8pt`), `\PTSizeCaption=8.5pt` (`\PTLeadCaption=10.5pt`), `\PTSizeRunningHead=8.2pt` (`\PTLeadTight=10pt`, `\PTHeadGap=10pt`), `\PTSizeNote=8.2pt` (`\PTLeadNote=11pt`), `\PTSizeKeyTerm=8pt` (`\PTLeadKeyTerm=9.8pt`), `\PTSizeCopyright=6.8pt` (`\PTLeadCopyright=8pt`), `\PTSizeAnswerMark=18pt`.
* **Độ dày nét (`\PTStroke*`) & Đệm (`\PTPad*`):**
  * `\PTStrokeHair=0.5pt`, `\PTStrokeFine=0.6pt`, `\PTStrokeBox=0.75pt`, `\PTStrokeClose=1.0pt`, `\PTStrokeHeading=1.2pt`, `\PTStrokeCaution=1.5pt`.
  * `\PTPadX=10pt`, `\PTPadY=9pt`, `\PTPadKeyX=8pt`, `\PTPadTitleY=4.5pt`, `\PTPadCellX=8pt`, `\PTPadBarY=1.15pt`, `\PCCalloutGap=13.5pt`.
  * Strut bảng: `\PTHeadStrutH=13.2pt`, `\PTHeadStrutD=6.8pt`, `\PTCellStrutH=13.2pt`, `\PTCellStrutD=9.2pt`.
  * Nhãn hình & Vectơ: `\PTSizeFigLabel=8.5pt`, `\PTLeadFigLabel=10.5pt`, `\PTSizeFigScript=6.5pt`, `\PTSizeFigScriptScript=5.5pt`, `\PTVecWidth=1.8pt`, `\PTVecResultWidth=2.1pt`, `\PTVecForceWidth=1.6pt`, `\PTDotWidth=1.0pt`, `\PTArrowLength=6pt`, `\PTArrowWidth=4.6pt`, `\PTArrowResultLength=6.5pt`, `\PTArrowResultWidth=5pt`, `\PTArrowSmallLength=3pt`, `\PTArrowSmallWidth=2pt`.
  * Tab chương & điểm đầu dòng: `\PTTabWidth=125pt`, `\PTTabHeight=150pt`, `\PTTabRadius=110pt`, `\PTDotRadius=1.75pt`, `\PCHeroH=0.42\paperheight`.

---

## PHẦN 4: MA TRẬN BAO PHỦ & TRA CỨU NHANH 100% PUBLIC API (QUICK INDEX)

| Symbol / Môi trường | Loại | Nhóm chức năng | Cú pháp rút gọn | Mô tả 1 dòng | File nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\PTTrack`, `\PTEngineFonts`, `\PTFontSerif`, `\PTFontSans`, `\PTSetSize` | Cmd | Typography | `\PTSetSize{10pt}{13.5pt}` | Tracking +30/1000 em, chuyển họ font và đặt cỡ chữ/leading | `pearson_physics_tokens.sty` |
| `\PTTwoColumnFlow`, `\PGRow`, `\PGThreeCol`, `PGFullWidth` | Cmd / Env | Grid Engine | `\PGRow{main}{margin}` | Bố cục 2 cột phản chiếu `paracol`, 3 cột cắt lát, và khối 100% chiều rộng | `pearson_physics_tokens.sty` |
| `\PTCheckOddPage` | Cmd | Parity | `\PTCheckOddPage` | Kiểm tra trang chẵn/lẻ an toàn (luôn `odd` khi `oneside`) | `pearson_physics_tokens.sty` |
| `\PTRunningHead`, `\PTCopyrightLine`, `\PTChapterLabel` | Cmd | Page Style | `\PTRunningHead{L}{R}` | Đặt running head 2 chiều, dòng bản quyền và nhãn chữ `CHAPTER` | `pearson_physics_tokens.sty` |
| `\PTSetChapter` | Cmd | Numbering | `\PTSetChapter{1}` | Đặt số chương hiện tại và reset 6 bộ đếm block về 0 | `pearson_physics_components.sty` |
| `\PCLabel`, `\CautionBox`, `PCCautionFrame` | Cmd / Env | Callouts | `\CautionBox{Title}{Body}` | Nhãn tracked in hoa và hộp cảnh báo vạch dọc đỏ cam `1.5pt` | `pearson_physics_components.sty` |
| `\StrategyBox`, `\PCStep`, `PCStrategyFrame` | Cmd / Env | Strategy | `\StrategyBox[1]{1.1}{Title}{I}{S}{E}{Ev}` | Hộp Chiến lược giải toán 1 hoặc 2 cột gồm 4 bước chuẩn | `pearson_physics_components.sty` |
| `\WorkedExample`, `\cancelunit`, `\PTContinuedLabel` | Cmd | Examples | `\WorkedExample{1.1}{Name}{P}{I}{Ex}{Ev}[c]` | Ví dụ giải mẫu tự động chia 2 cột cân bằng & gắn nhãn `Continued` | `pearson_physics_components.sty` |
| `\TestYourUnderstanding`, `PCTYUFrame` | Cmd / Env | Assessment | `\TestYourUnderstanding{1.1}{Body}` | Hộp kiểm tra nhanh cuối mục nền `PTIceCyan` | `pearson_physics_components.sty` |
| `AcademicZebraTable`, `\ZebraRow`, `\ZebraTableNote`, `\PTZebraNoteLabel` | Env / Cmd | Tables | `\begin{AcademicZebraTable}[T][1.1]{A}{B}` | Bảng học thuật 32%\|68% tô màu xen kẽ hỗ trợ ngắt trang | `pearson_physics_components.sty` |
| `\FrontiersSidebar`, `PCFrontierFrame` | Cmd / Env | Sidebar | `\FrontiersSidebar{Topic}{Name}{Affil}{Img}{Body}` | Khung sidebar Frontiers of Research kèm ảnh 3:4 và tiểu sử | `pearson_physics_components.sty` |
| `\ChapterOpenerKit`, `\ChapterOpenerSidebar`, `\PTGoalsLead` | Cmd | Chapter Opener | `\ChapterOpenerKit[Title]{1}{img}{intro}{q}{goals}` | Khối mở chương ảnh hero 42%, tab số 70pt, drop-cap 3 dòng & goals | `pearson_physics_components.sty` |
| `\SectionHead`, `\PTSubsection`, `\FullSpan`, `\BodyRow` | Cmd | Body Flow | `\SectionHead[Short]{1.1}{Title}` | Tiêu đề mục/tiểu mục, khối toàn chiều rộng và dòng 2 cột | `pearson_physics_pages.sty` |
| `DetailedContents`, `PTBriefContents`, `\TOCFront`, `\TOCPart`, `\TOCChapter`, `\TOCSection`, `\TOCRow`, `\PTBriefPart`, `\PTBriefChapter` | Env / Cmd | Contents | `\begin{DetailedContents}[front]{1}` | Mẫu trang Mục lục chi tiết và Mục lục tóm tắt 2 cột | `pearson_physics_pages.sty` |
| `\ChapterOpenerPage` | Cmd | Chapter Opener | `\ChapterOpenerPage[Title]{1}{img}{intro}{q}{goals}` | Wrapper cấp trang gọi `\ChapterOpenerKit` | `pearson_physics_pages.sty` |
| `ChapterSummary`, `\SummaryRow`, `\PTEquation`, `\SummaryFig`, `\SigFig` | Env / Cmd | Summary | `\begin{ChapterSummary}{1}...\end{ChapterSummary}` | Trang tổng kết chương nền kem, công thức căn số và nhấn chữ số | `pearson_physics_pages.sty` |
| `\KeyTermsBlock`, `\PTAnswerHead`, `\PTOpeningAnswer`, `ProblemsGrid`, `\ProblemSectionSpan`, `\ProblemSection`, `\ProblemItem`, `\ProblemsTitle`, `\PTProblemsLead` | Cmd / Env | End-Matter | `\begin{ProblemsGrid}[\ProblemSectionSpan{...}]` | Khối Thuật ngữ + Đáp án đầu chương và lưới bài tập 3 cột | `pearson_physics_pages.sty` |
| `\PTSetSizeTikz`, `\FigIn`, `\PTFigCaption`, `\FigNumber` | Cmd | Vectors & Figs | `\PTFigCaption[Figure~]{1.1}{Desc}` | Cỡ chữ TikZ 8.5pt, chèn hình tự co nếu tràn, nhãn hình đánh số | `pearson_physics_vectors.sty` |
| TikZ styles (`vbase`, `vsum`, `vaux`, `vorange`, `vres`, `vred`, `vforce`, `leader`, `axis`, `refdash`, `angarc`, `dotcallout`, `labelsans`) | TikZ Style | Vectors & Figs | `\draw[vres] (0,0) -- (2,1);` | 13 style TikZ chuẩn hóa nét vẽ, mũi tên Stealth và nhãn vectơ | `pearson_physics_vectors.sty` |

---

## PHẦN 5: ĐẶC TẢ CHI TIẾT PUBLIC API (DETAILED REFERENCE)

### 5.1. Lõi Token, Phông chữ & Lưới Trang (`pearson_physics_tokens.sty`)

#### `\PTSetSize{<size>}{<leading>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_tokens.sty :: \PTSetSize]` | `[Spec: ADR-005]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation`
- **Cú pháp:** `\PTSetSize{10pt}{13.5pt}`
- **Mô tả:** Thiết lập cỡ chữ và khoảng cách dòng hiện hành rồi kích hoạt `\selectfont`. Thường dùng kết hợp với các token `\PTSize*` và `\PTLead*`.

#### `\PTTrack{<text>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_tokens.sty :: \PTTrack]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Pure`
- **Mô tả:** Tạo giãn chữ `+30/1000 em` cho nhãn chữ in hoa (`LetterSpace=3.0` qua `fontspec` trên Xe/LuaTeX, hoặc `\textls[30]{#1}` qua `microtype` trên pdfLaTeX).

#### `\PTEngineFonts`, `\PTFontSerif`, `\PTFontSans`
- **Phân loại:** `Token / Constant`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_tokens.sty :: \PTEngineFonts, \PTFontSerif, \PTFontSans]` | `[Spec: ADR-002]`
- **Mô tả:** `\PTEngineFonts` trả về chuỗi mô tả bộ font đang dùng (`Unicode: EB Garamond + Source Sans Pro + Libertinus Math` hoặc `pdfTeX fallback: Times + Helvetica`). `\PTFontSerif` mở rộng thành `\rmfamily`, `\PTFontSans` mở rộng thành `\sffamily`.

#### `\PTTwoColumnFlow{<w0>}{<w1>}{<gap>}{<left-content>}{<right-content>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_tokens.sty :: \PTTwoColumnFlow]` | `[Spec: ADR-014]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation`
- **Mô tả:** Cột đôi chạy `paracol` cho phép ngắt trang tự nhiên, tự động hoán đổi cột chẵn/lẻ khi `\twosided[pc]` đang bật. Tự động chèn `\par\penalty0` sau `paracol` để tránh lỗi khối không ngắt trang chạy tràn đáy trang.

#### `\PGRow{<main-col>}{<margin-col>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_tokens.sty :: \PGRow]` | `[Spec: ADR-014]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Reads Context`
- **Mô tả:** Dòng 2 cột chuẩn (`65.5%` nội dung chính | `3.5%` khe | `31.0%` cột lề). Khi ở ngoài box/cột (`\ifinner` và `\ifPTinColumns` đều sai), gọi `\PTTwoColumnFlow` hỗ trợ ngắt trang; khi lồng bên trong box/cột khác, tự động lùi về cặp `minipage` không ngắt trang (`\PT@boxedrow`).

#### `\PGThreeCol{<col1>}{<col2>}{<col3>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_tokens.sty :: \PGThreeCol]` | `[Spec: ADR-015]`
- **Mô tả:** Dàn 3 cột độc lập (`\PGColThreeW = 0.312\textwidth`, khe `0.032\textwidth`). Nếu cao hơn 1 trang, tự động cắt từng lát chiều cao 1 trang theo song song 3 cột. Phát `\PackageError` nếu một phần tử không thể tách (hộp/hình) cao vượt quá 1 trang.

#### Môi trường `PGFullWidth`
- **Phân loại:** `Environment`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_tokens.sty :: PGFullWidth]`
- **Mô tả:** Tạo vùng tràn toàn bộ chiều rộng `\textwidth` (`\PGFullW`) với `\setlength{\parindent}{0pt}`.

#### `\PTCheckOddPage`, `\PTRunningHead{<left>}{<right>}`, `\PTCopyrightLine`, `\PTChapterLabel`
- **Phân loại:** `Command` / `Token`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_tokens.sty :: L354, L522–535]` | `[Spec: ADR-013]`
- **Mô tả:**
  * `\PTCheckOddPage`: Gọi `\checkoddpage` (từ `changepage[strict]`) và ép `\oddpagetrue` nếu đang bật `oneside`.
  * `\PTRunningHead{#1}{#2}`: Bọc `\markboth{#1}{#2}` (đã được vá để ghi thêm vào `.aux` theo trang shipout). Tiêu đề chạy 1 dòng, tự co bằng `\resizebox` nếu dài quá `\headwidth`.
  * `\PTCopyrightLine`: Xuất dòng bản quyền 6.8pt màu `PTInkMuted` ở chân trang.
  * `\PTChapterLabel`: Mặc định `CHAPTER`; có thể `\renewcommand` để đổi ngôn ngữ hoặc dùng `APPENDIX`.

---

### 5.2. Thành phần Sư phạm & Khối Nội dung (`pearson_physics_components.sty`)

#### `\PTSetChapter{<chapter-num>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_components.sty :: \PTSetChapter]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation`
- **Mô tả:** Gán số chương hiện tại (`#1`) làm tiền tố đánh số (VD: `1.1`, `1.2`), tăng `PTBlockEpoch` (để giữ neo `hyperref` duy nhất), và reset 6 bộ đếm về 0: `PTExampleNum`, `PTStrategyNum`, `PTTableNum`, `PTFigureNum`, `PTTestNum`, `PTProblemNum`.

#### `\PCLabel[<color>]{<size>}{<text>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_components.sty :: \PCLabel]`
- **Mô tả:** Xuất nhãn chữ sans in đậm, viết hoa kèm tracking `\PTTrack`. Mặc định `#1 = PTVermilionText`.

#### `\CautionBox{<title>}{<body>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_components.sty :: \CautionBox]` | `[Spec: ADR-009]`
- **Mô tả:** Hộp cảnh báo nền `PTCautionBg` (`#FDF2F0`), viền trái dọc màu `PTVermilion` dày `\PTStrokeCaution` (`1.5pt`), hỗ trợ ngắt trang qua `PCCautionFrame`. Tự động đặt nhãn `CAUTION` màu `PTVermilionText` trước tiêu đề `{#1}`.

#### `\StrategyBox[<cols>]{<num>}{<title>}{<identify>}{<setup>}{<execute>}{<evaluate>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_components.sty :: \StrategyBox]` | `[Spec: ADR-015]`
- **Tham số:**
  * `[#1]` (`O{1}`): Số cột (`1` hoặc `2`). Giá trị khác `1`/`2` phát `\PackageError`. Nếu chọn `2` nhưng `\linewidth < 0.95\PGFullW` (đang ở cột hẹp), tự động chuyển về 1 cột và phát `\PackageWarning`.
  * `{#2}`: Số thứ tự chiến lược (để trống `{}` để đánh số tự động theo chương).
  * `{#3}`: Tên chiến lược.
  * `{#4}`..`{#7}`: 4 bước giải chuẩn (tự động gắn nhãn bằng `\PCStep`).
- **Hành vi:** Khung `PCStrategyFrame` nền `PTIceCyan`, thanh tiêu đề `PTSlateBlue`, viền `PTBoxBorder` (`0.75pt`). Chế độ 2 cột chia đôi 48.5% | 3% | 48.5% và hỗ trợ ngắt trang song song.

#### `\WorkedExample{<num>}{<title>}{<problem>}{<identify-setup>}{<execute>}{<evaluate>}[<continued>]`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_components.sty :: \WorkedExample]` | `[Spec: ADR-020]`
- **Tham số:**
  * `{#1}`: Số hiệu ví dụ (`{}` để đánh số tự động `PTExampleNum`).
  * `{#2}`: Tên ví dụ (gắn nhãn `(MP)` bên phải).
  * `{#3}`: Đề bài (`PROBLEM` hoặc nội dung dẫn).
  * `{#4}`: Bước `IDENTIFY AND SET UP`.
  * `{#5}`: Bước `EXECUTE`.
  * `{#6}`: Bước `EVALUATE`.
  * `[#7]` (`O{}`): Chuỗi tùy chọn (ví dụ `continued`) hiển thị cạnh tiêu đề nếu cần ép nhãn thủ công; bình thường hệ thống tự ghi trang đầu/cuối vào `.aux` để vẽ `\PTContinuedLabel` (*Continued*) màu `PTVermilionText` ở đầu các trang sau khi ví dụ kéo dài nhiều trang.
- **Hành vi đặc biệt:** Tự động thử cân bằng nội dung thành 2 cột nếu vừa trong khoảng trống trang hiện tại; nếu không, chảy 1 cột tự nhiên. Hỗ trợ `\cancelunit{<expr>}` (gạch chéo đơn vị màu `PTVermilion` góc 50°). Phát `\PackageError` nếu có khối không tách được cao hơn 1 trang.

#### `\TestYourUnderstanding{<sec-num>}{<body>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_components.sty :: \TestYourUnderstanding]`
- **Mô tả:** Hộp câu hỏi tự kiểm tra cuối mục (`Test Your Understanding of Section #1`), nền `PTIceCyan`, viền trên/dưới `PTNavy`/`PTBoxBorder`, hỗ trợ ngắt trang (`PCTYUFrame`). Nếu `{#1}` rỗng, tự tăng `PTTestNum`.

#### Môi trường `AcademicZebraTable[<title>][<num>]{<colA-head>}{<colB-head>}`
- **Phân loại:** `Environment`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_components.sty :: AcademicZebraTable]` | `[Spec: ADR-006]`
- **Tham số:**
  * `[#1]` (`o`): Tên bảng. Nếu có `[#1]` mà bỏ `[#2]`, bảng tự động đánh số `Table X.Y` và hỗ trợ `\label{...}` bên trong hoặc ngay sau môi trường.
  * `[#2]` (`o`): Số bảng thủ công.
  * `{#3}`, `{#4}`: Tiêu đề 2 cột (`32%` | `68%`, không có đường kẻ dọc).
- **Lệnh con:** `\ZebraRow{<col1>}{<col2>}` (hàng dữ liệu xen kẽ `PTIceCyan` / `PTZebraEven`), `\ZebraTableNote{<text>}` (ghi chú dưới bảng kèm nhãn `\PTZebraNoteLabel`, mặc định `Note:`). Khi ở ngoài cột hẹp, tự dùng `longtable` cho phép ngắt trang; khi lồng trong box/cột, tự chuyển sang `tabular`.

#### `\FrontiersSidebar{<topic>}{<name>}{<affiliation>}{<image-file>}{<body>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_components.sty :: \FrontiersSidebar]` | `[Spec: ADR-016]`
- **Mô tả:** Khung *Frontiers of Research* thiết kế cho cột lề `31%` (`PCFrontierFrame`, nền `PTFrontierBg`). Tự động chèn ảnh `{#4}` theo tỷ lệ `3:4` (nếu file không tồn tại sẽ vẽ khối placeholder màu `PTRuleLight`), kèm tên nhà nghiên cứu `{#2}` và đơn vị `{#3}`.

#### `\ChapterOpenerKit[<title>]{<num>}{<hero-img>}{<intro>}{<photo-question>}{<goals-items>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_components.sty :: \ChapterOpenerKit]` | `[Spec: ADR-017, ADR-018]`
- **Mô tả:** Khối mở đầu chương toàn trang (`\clearpage`, áp dụng `\thispagestyle{PTspecial}`).
  * Tự động gọi `\PTSetChapter{#2}` để reset toàn bộ bộ đếm.
  * Vẽ ảnh hero `{#3}` (hoặc nền xám nếu truyền `none`) cao `42%` chiều cao trang (`\PCHeroH`), kèm tab số chương `{#2}` cỡ `70pt` màu `PTVermilion` ở góc trên ngoài.
  * Nếu thiếu `[<title>]`, phát `\PackageWarning` và dùng `CHAPTER #2` làm running head.
  * Chia 2 cột phản chiếu bên dưới ảnh: cột `LEARNING GOALS` (`28%`, nhãn dẫn `\PTGoalsLead`, danh sách `\item` dùng chấm tròn đỏ `\PTDotRadius`) và cột mở bài (`68%`, hỗ trợ `\lettrine` cao 3 dòng màu `PTVermilion`).

---

### 5.3. Mẫu Trang & Thành phần Cuối Chương (`pearson_physics_pages.sty`)

#### `\SectionHead[<short-title>]{<num>}{<title>}` & `\PTSubsection{<title>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_pages.sty :: \SectionHead, \PTSubsection]`
- **Mô tả:** `\SectionHead` vẽ tiêu đề mục 15.5pt (`#2` màu `PTNavy`, `#3` màu `PTInk`), cập nhật `\markright` (dùng `[#1]` nếu tiêu đề dài), bảo vệ chống tách trang 5 dòng. `\PTSubsection` vẽ tiểu mục 11.2pt màu `PTInk`, bảo vệ 4 dòng.

#### `\FullSpan{<content>}` & `\BodyRow{<main>}{<margin>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_pages.sty :: \FullSpan, \BodyRow]`
- **Mô tả:** `\BodyRow` là bí danh ngữ nghĩa cho `\PGRow`. `\FullSpan` đặt nội dung tràn `100%` chiều rộng vùng văn bản (`\setlength{\parindent}{0pt}`).

#### Môi trường `DetailedContents[<front-items>]{<first-folio>}` & `PTBriefContents[<front-items>]`
- **Phân loại:** `Environment`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_pages.sty :: DetailedContents, PTBriefContents]`
- **Lệnh con:**
  * Chung: `\TOCFront{<name>}{<page>}`, `\TOCRow{<code>}{<title>}{<page>}`.
  * Cho `DetailedContents`: `\TOCPart{<part-name>}`, `\TOCChapter{<num>}{<title>}{<page>}`, `\TOCSection{<code>}{<title>}{<page>}`.
  * Cho `PTBriefContents`: `\PTBriefPart{<part-name>}`, `\PTBriefChapter{<num>}{<title>}{<page>}`.

#### `\ChapterOpenerPage[<title>]{<num>}{<hero>}{<intro>}{<question>}{<goals>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_pages.sty :: \ChapterOpenerPage]`
- **Mô tả:** Wrapper cấp trang chuyển tiếp toàn bộ đối số sang `\ChapterOpenerKit`.

#### Môi trường `ChapterSummary{<chapter-num>}`
- **Phân loại:** `Environment`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_pages.sty :: ChapterSummary]`
- **Mô tả:** Tạo trang tổng kết chương nền kem `PTSummaryCream` toàn trang (`\pagestyle{PTspecial}`).
- **Lệnh con:**
  * `\SummaryRow{<left-text>}{<right-figs-or-eqs>}`: Hàng tóm tắt chia 2 cột `48.5% | 3% | 48.5%`, ngăn cách bởi đường kẻ `PTRuleSummary`. Phát `\PackageError` nếu cao quá 1 trang.
  * `\PTEquation{<math>}{<eq-num>}`: Công thức căn giữa kèm số hiệu bên phải.
  * `\SummaryFig{<file>}`: Nhúng hình TikZ/đồ họa đúng kích thước in (`\input{#1}`, không co giãn).
  * `\SigFig{<digits>}`: Tô màu `PTMagenta` để nhấn chữ số có nghĩa.

#### `\KeyTermsBlock{<terms-col>}{<answers-col>}`, `\PTAnswerHead{<heading>}`, `\PTOpeningAnswer{<heading>}{<answer>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_pages.sty :: \KeyTermsBlock, \PTAnswerHead, \PTOpeningAnswer]`
- **Mô tả:** `\KeyTermsBlock` đặt hộp *Key Terms* nền `PTSummaryCream` (tự chia 2 cột nhỏ bên trong) ở bên trái (`48.5%`) và cột đáp án bên phải (`48.5%`). `\PTOpeningAnswer` vẽ dấu `?` lớn (`18pt`) màu `PTVermilion` tương ứng câu hỏi trang mở chương. Phát `\PackageError` nếu cao quá 1 trang.

#### Môi trường `ProblemsGrid[<span-header>]` & Nhóm lệnh Bài tập
- **Phân loại:** `Environment` & `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_pages.sty :: ProblemsGrid, \ProblemsTitle, \ProblemSectionSpan, \ProblemSection, \ProblemItem]`
- **Mô tả:**
  * `\ProblemsTitle{<title>}`: Tiêu đề lớn `19.5pt` màu `PTNavy`, gạch trên `1.2pt`, kèm dòng dẫn `\PTProblemsLead` (đặt rỗng `\renewcommand{\PTProblemsLead}{}` để ẩn).
  * `ProblemsGrid[<span-header>]`: Lưới 3 cột (`multicols`, `columnsep=0.032\textwidth`). Tham số tùy chọn thường truyền `\ProblemSectionSpan{<group-title>}` để trải tiêu đề nhóm qua cả 3 cột và cập nhật `\markright`.
  * `\ProblemSection{<title>}`: Tiêu đề nhóm bài tập trong cột.
  * `\ProblemItem{<num>}{<text>}`: Một bài tập có số hiệu (`{}` để tự động tăng `PTProblemNum`).

---

### 5.4. Bộ Vectơ & Hình Kỹ thuật (`pearson_physics_vectors.sty`)

#### `\PTSetSizeTikz`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_vectors.sty :: \PTSetSizeTikz]` | `[Spec: ADR-007]`
- **Mô tả:** Đặt cỡ chữ chuẩn `8.5pt`/`10.5pt` cho nhãn bên trong hình TikZ; đồng bộ chỉ số trên/dưới (`6.5pt`/`5.5pt`) tại `\AtBeginDocument` (trừ khi bật `nomathsizes`).

#### `\FigIn{<file>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_vectors.sty :: \FigIn]`
- **Mô tả:** Nhúng file hình `.tex`/TikZ bằng `\input{#1}`. Nếu chiều rộng vượt quá `\linewidth + 0.05pt`, tự động co về `\linewidth` và phát `\PackageWarning`.

#### `\PTFigCaption[<prefix>]{<num>}{<description>}` & `\FigNumber{<num>}`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson_physics_vectors.sty :: \PTFigCaption, \FigNumber]`
- **Mô tả:** `\PTFigCaption` in chú thích hình sans `8.5pt` với số hiệu in đậm màu `PTNavy`; để trống `{<num>}` sẽ tự động tăng `PTFigureNum` và hỗ trợ `\label`. `\FigNumber{<num>}` chỉ xuất nhãn `Figure X.Y`.

#### 13 TikZ Styles Chuẩn hóa
- **Neo nguồn:** `[Source: pearson_physics_vectors.sty :: L30–46]`
- **Danh sách:**
  * Vectơ: `vbase` (`PTVecBase`, `1.8pt`), `vsum` (`PTVecSummary`, `1.8pt`), `vaux` (`PTVecAux`, `1.8pt`), `vorange` (`PTVecOrange`, `1.8pt`), `vres` (`PTVecResult`, `2.1pt`, mũi tên lớn `6.5pt×5pt`), `vred` (`PTMagenta`, `1.8pt`), `vforce` (`PTVecAux`, `1.6pt`).
  * Chú thích & trục: `leader`, `axis`, `refdash` (nét đứt `3pt/2pt`), `angarc` (cung góc mũi tên nhỏ), `dotcallout` (chấm tròn `PTVecAux`), `labelsans` (font `PTSetSizeTikz\PTFontSans`, chữ `PTInk`).

---

## PHẦN 6: KỊCH BẢN PHỐI HỢP THỰC CHIẾN (COMPOSITIONAL WORKFLOW RECIPES)

### 6.1. Kịch bản Chuẩn: Chương sách hoàn chỉnh (Body Spread + Strategy + Worked Example + Zebra Table)
```latex
% !TEX program = xelatex
\documentclass[10pt]{book}
\usepackage{pearson_physics_pages}

\begin{document}
\SectionHead[Vector Addition]{1.7}{Vectors and Vector Addition}

\BodyRow{%
  To add two vectors $\vec{A}$ and $\vec{B}$, place the tail of $\vec{B}$ at the head of $\vec{A}$.
  \begin{AcademicZebraTable}[Vector Quantities][]{Quantity}{Notation}
    \ZebraRow{Displacement}{$\vec{s}$ (magnitude $s$)}
    \ZebraRow{Velocity}{$\vec{v}$ (magnitude $v$)}
    \ZebraTableNote{Scalars have magnitude only.}
  \end{AcademicZebraTable}
}{%
  \FrontiersSidebar{Astrophysics}{Dr. Jane Doe}{MIT}{none}{%
    Vector fields map gravitational forces across galaxies.%
  }
}

\FullSpan{%
  \StrategyBox[2]{}{Vector Addition}{Identify target}{Set up axes}{Execute components}{Evaluate units}
  \WorkedExample{}{Adding Two Displacements}{%
    A hiker walks $3.0\text{ km}$ north and $4.0\text{ km}$ east.%
  }{%
    Choose $+x$ east, $+y$ north.%
  }{%
    $R = \sqrt{3.0^2 + 4.0^2} = 5.0\text{ km}$, speed $5\ \cancelunit{\text{m}}\cdot\text{km}$.%
  }{%
    Magnitude exceeds each leg, as expected.%
  }
}
\end{document}
```

### 6.2. Kịch bản Nâng cao: Tùy biến Token + Trang Tổng kết & Lưới Bài tập 3 cột
```latex
% !TEX program = xelatex
\documentclass[10pt, oneside]{book}
\usepackage[nopagestyle]{pearson_physics_pages}

% Ghi đè token an toàn ở preamble
\renewcommand{\PTChapterLabel}{CHƯƠNG}
\renewcommand{\PTProblemsLead}{}
\colorlet{PTNavy}{PTNavy!90!black}

\begin{document}
\begin{ChapterSummary}{1}
  \SummaryRow{%
    \textbf{Units and Conversions:} Always carry units through every step.%
  }{%
    \PTEquation{1\text{ km} = 10^3\text{ m}}{1.1}
  }
\end{ChapterSummary}

\KeyTermsBlock{%
  \textbf{accuracy}\\ \textbf{vector}\\ \textbf{scalar}%
}{%
  \PTOpeningAnswer{Answer to Chapter Opening Question}{Use vector components along orthogonal axes.}%
}

\ProblemsTitle{PROBLEMS}
\begin{ProblemsGrid}[\ProblemSectionSpan{Section 1.7 Vectors}]
  \ProblemSection{Exercises}
  \ProblemItem{}{Find the $x$- and $y$-components of a $12\text{ m}$ displacement at $30^\circ$.}
  \ProblemItem{}{Compute $\vec{A} + \vec{B}$ given $\vec{A} = (3, 4)$ and $\vec{B} = (-1, 2)$.}
\end{ProblemsGrid}
\end{document}
```

---

## PHẦN 7: HƯỚNG DẪN TÙY BIẾN AN TOÀN, HOOKS & RANH GIỚI NỘI BỘ

1. **Tùy biến an toàn được hỗ trợ:**
   * Đổi nhãn văn bản bản địa hóa: `\renewcommand{\PTChapterLabel}{...}`, `\renewcommand{\PTGoalsLead}{...}`, `\renewcommand{\PTZebraNoteLabel}{...}`, `\renewcommand{\PTProblemsLead}{...}`, `\renewcommand{\PTContinuedLabel}{...}`.
   * Đổi màu bằng `\colorlet{<Token>}{...}` sau khi nạp `pearson_physics_tokens` nhưng trước `\begin{document}` (tôn trọng giới hạn 29 màu trong `ADR-019`).
   * Tắt phần thiết lập toàn cục không mong muốn bằng tùy chọn `nobodydefaults`, `nopagestyle`, `nomathsizes`.
2. **Ranh giới Internal Namespace (KHÔNG gọi trực tiếp):**
   * Tất cả lệnh/biến nội bộ có tiền tố `\PT@*` và `\PC@*` (VD: `\PT@recordboth`, `\PT@headline`, `\PT@boxedrow`, `\PT@galley`, `\PT@number`, `\PT@resetblocks`, `\PT@exwrite`, `\PT@extrybalance`, `\PT@exemit`, `\PT@tocrow`, `\PT@contentsbegin`, `\PT@checkpair`, `\PT@keeproom`, `\PC@inner`).
   * Thanh ghi hộp/chiều dài/công tắc nội bộ: `\PT@colA`, `\PT@colB`, `\PT@colC`, `\PT@sliceA`–`C`, `\PT@pairL`, `\PT@pairR`, `\PT@headbox`, `\PT@foliobox`, `\ifPT@twocol`, `\ifPT@exdone`, `\ifPT@firstrow`, `\ifPT@afterhead`, `\ifPT@rectopage`.
   * Lệnh `.aux` nội bộ: `\PTrunboth`, `\PTrunright`, `\PTexmark`.
   * Bộ đếm nội bộ phụ trợ: `PTBlockEpoch`, `PTExample`, `PCZebra` (người dùng chỉ đọc/reset gián tiếp qua `\PTSetChapter`).

---

## PHẦN 8: DANH MỤC CHẨN ĐOÁN, MÃ LỖI & XỬ LÝ SỰ CỐ (DIAGNOSTICS)

Bảng dưới đây liệt kê 100% thông báo `\PackageError` và `\PackageWarning` trên cả 4 file `.sty`:

| Tệp nguồn & Dòng | Mức độ | Thông điệp chính xác | Nguyên nhân & Cách khắc phục |
| :--- | :--- | :--- | :--- |
| `pearson_physics_tokens.sty` (`L56`) | `PackageError` | `This package needs XeLaTeX or LuaLaTeX, not pdfLaTeX` | Biên dịch bằng `pdfLaTeX` mà không có `allowpdftex`. Chuyển engine sang XeLaTeX/LuaLaTeX hoặc thêm tùy chọn `allowpdftex`. |
| `pearson_physics_tokens.sty` (`L448`) | `PackageError` | `A column holds unbreakable material taller than the page` | Một cột trong `\PGThreeCol` chứa box/hình không thể tách cao vượt quá 1 trang. Chia nhỏ nội dung. |
| `pearson_physics_components.sty` (`L14`) | `PackageWarning` | `Option '<opt>' ignored: pearson_physics_tokens is already loaded` | Truyền tùy chọn cho `pearson_physics_components` sau khi `pearson_physics_tokens` đã được nạp trước đó. Truyền tùy chọn ở gói nạp đầu tiên. |
| `pearson_physics_components.sty` (`L187`) | `PackageWarning` | `\StrategyBox[2] needs the full text width; set in one column of width ...` | Gọi `\StrategyBox[2]` bên trong cột hẹp (`\linewidth < 0.95\PGFullW`). Bọc trong `\FullSpan{...}` hoặc đổi sang `\StrategyBox[1]`. |
| `pearson_physics_components.sty` (`L192`) | `PackageError` | `\StrategyBox: the number of columns must be 1 or 2, not #1` | Tham số `[#1]` của `\StrategyBox` khác `1` và `2`. Chỉ truyền `1` hoặc `2`. |
| `pearson_physics_components.sty` (`L380`) | `PackageError` | `A worked example holds unbreakable material taller than the page` | Nội dung trong `\WorkedExample` chứa phần tử không tách được cao hơn 1 trang. Chia nhỏ hình/bảng bên trong. |
| `pearson_physics_components.sty` (`L754`) | `PackageWarning` | `\ChapterOpenerKit has no chapter title; use \ChapterOpenerKit[Title]{#2}...` | Bỏ qua tham số tùy chọn `[Title]` ở `\ChapterOpenerKit` hoặc `\ChapterOpenerPage`. Thêm `[Title]` để có running head đầy đủ. |
| `pearson_physics_pages.sty` (`L13`) | `PackageWarning` | `Option '<opt>' ignored: pearson_physics_tokens is already loaded` | Truyền tùy chọn cho `pearson_physics_pages` sau khi `pearson_physics_tokens` đã nạp trước. |
| `pearson_physics_pages.sty` (`L63`) | `PackageError` | `\SummaryRow` / `\KeyTermsBlock` `is taller than one page (<dim>)` | Một cặp 2 cột không ngắt trang trong `\SummaryRow` hoặc `\KeyTermsBlock` cao hơn 1 trang. Rút gọn nội dung hàng/khối. |
| `pearson_physics_vectors.sty` (`L14`) | `PackageWarning` | `Option '<opt>' ignored: pearson_physics_tokens is already loaded` | Truyền tùy chọn cho `pearson_physics_vectors` sau khi `pearson_physics_tokens` đã nạp trước. |
| `pearson_physics_vectors.sty` (`L63`) | `PackageWarning` | `\FigIn: '<file>' shrunk to fit` | Hình nhúng bằng `\FigIn` rộng hơn `\linewidth + 0.05pt` nên đã bị tự động thu nhỏ (có thể làm nhỏ chữ nhãn `8.5pt`). |

---

## PHẦN 9: NHẬT KÝ ĐỐI SOÁT SPEC vs. CODE & BẢO TOÀN ĐỘ KHỚP (RECONCILIATION LOG)

* **Nguồn kiểm toán:** Đối soát trực tiếp 4 tệp mã nguồn hoàn thiện (`v1.1`, 2026/11/27) cùng sổ quyết định `plans/adr/ADR-001` đến `ADR-023`.
* **Các điểm chốt kỹ thuật đã phản ánh 100% từ ADR vào Code:**
  * `ADR-001`, `ADR-010`: Lề trang `38pt`/`40pt`/`48pt`/`52pt`.
  * `ADR-002`, `ADR-023`: Engine chính Xe/LuaLaTeX (`EB Garamond` + `Source Sans Pro` + `Libertinus Math`); chặn `pdfLaTeX` trừ khi bật `allowpdftex`.
  * `ADR-006`, `ADR-009`, `ADR-019`: Cỡ tab số chương `125×150pt`, vạch `CAUTION` `1.5pt`, giới hạn chặt 29 màu trong `pearson_physics_tokens.sty`.
  * `ADR-013`–`ADR-017`: Hỗ trợ `oneside`, kiến trúc `paracol` cho `\PGRow` và `\PGThreeCol`, sidebar Frontiers cố định cột lề `31%`, vị trí cột `LEARNING GOALS` `28%`.
  * `ADR-020`: Cơ chế tự cân bằng 2 cột và tự động gắn nhãn `Continued` qua `.aux` cho `\WorkedExample`.
* **Trạng thái:** Đồng bộ 100% giữa mã nguồn thực tế (`src/*.sty`, `src/modules/*.sty`) và các ADR đã phê duyệt (`ADR-001`–`ADR-023`). Không có tính năng "ma" hay sai lệch chưa giải thích.

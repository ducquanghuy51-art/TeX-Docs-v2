# TÀI LIỆU THAM CHIẾU API: `pearson-cp1` (`book-02`)

> **Phạm vi:** Lớp tài liệu và gói thiết kế sách Toán học phong cách Pearson Edexcel AS/A level Further Mathematics Core Pure 1 (`book-02-20261122-pearson-as-textbooks`)  
> **Nguồn chân lý:** [pearson-cp1.cls](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-02-20261122-pearson-as-textbooks/src/pearson-cp1.cls) & [pearson-cp1.sty](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-02-20261122-pearson-as-textbooks/src/pearson-cp1.sty) (`2026/11/05`)  
> **Hồ sơ Thiết kế Tham chiếu:** `design/COLOR-ROLES.md` (`B1/B2`), `design/FONT-ROLES.md` (`B3`), `design/B4-SIZE-COMPARISON.md` (`B4`), `design/FONT-SIZE-OPTIONS.md` (`B5`), `design/SPACING-GEOMETRY.md` (`B6`), `design/BADGE-ROLES.md` (`C2`), `design/KNOWLEDGE-PANELS.md` (`C3`), `design/CALLOUT-ROLES.md` (`C4`).

---

<!-- API-CANONICAL-MAP:START -->
> **Hồ sơ chuẩn hóa:** Mã dự án `book-02` · Gói/Lớp `pearson-cp1` · Loại: Package (`.sty`) · Engine: LuaLaTeX · Tiền tố API: `\cp...` + PascalCase

### Bảng Ánh xạ 9 Nhóm Chức năng Chuẩn (Canonical API Map)

| Nhóm chức năng chuẩn | Lệnh / Môi trường tương ứng trong gói |
| :--- | :--- |
| 1. Cấu hình động (`setup`) | `\cpsetup` |
| 2. Trang bìa / Đầu sách (`frontmatter` / `cover`) | — (kế thừa lớp `book`) |
| 3. Mở chương / Chủ đề / Đề thi (`opener`) | `\cpChapterOpener`, `\cpSectionHeader` |
| 4. Mục tiêu / Yêu cầu cần đạt (`objectives`) | Key `objectives`, `prior` trong `\cpChapterOpener` |
| 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`) | `KeyPoint` |
| 6. Ví dụ mẫu (`example`) | `WorkedExample` |
| 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`) | `ExerciseSet`, `ExProblem`, `cpQuestions`, `Challenge`, `\cpTasks` |
| 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`) | `ExSolution`, `Hint`, `ProblemSolving`, `\cpMarks` |
| 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`) | `\cpMarginBadge`, `\cpSideBySide`, `ChapterSummary` |
<!-- API-CANONICAL-MAP:END -->

## PHẦN 1: TỔNG QUAN HỆ THỐNG, KIẾN TRÚC & QUICK START

### 1.1. Thông tin định danh
- **Tên lớp / gói:** `pearson-cp1.cls` (Document Class) và `pearson-cp1.sty` (Style Package).
- **Phiên bản & Ngày phát hành:** `2026/11/05` `[Source: pearson-cp1.cls :: \ProvidesClass, pearson-cp1.sty :: \ProvidesPackage]`
- **Loại hệ thống:** **Loại A — Gói Thiết kế Sách / Giao diện** (kèm cơ chế đo hộp `Needspace` / `tcolorbox` và neo tọa độ `tikzmark` hai lần biên dịch cho đường nối chú thích trong ví dụ).
- **Phạm vi ứng dụng:** Biên soạn sách giáo khoa Toán học tiếng Anh theo chuẩn trình bày Pearson Edexcel AS/A level (bìa chương toàn trang, tiêu đề bài học có nhãn chữ nhật, hộp `KeyPoint`, callout `Links`/`Notation`/`Watch out`/`Hint`/`Problem-solving`, `WorkedExample` hai cột có đường nối chấm tròn, `ExerciseSet`/`MixedExercise`/`ReviewExercise`/`ChapterSummary`).

### 1.2. Yêu cầu Môi trường & Đồ thị Phụ thuộc
- **Engine hỗ trợ:**
  - **Khuyên dùng:** **`LuaLaTeX`** hoặc **`XeLaTeX`** (tự động nạp `fontspec` + `unicode-math` với `TeX Gyre Termes` / `TeX Gyre Heros` / `TeX Gyre Termes Math`, dự phòng `Latin Modern`). `[Source: pearson-cp1.sty :: L75-L96]`
  - **Hỗ trợ dự phòng:** **`pdfLaTeX`** (tự động nạp `newtxtext`, `newtxmath`, `helvet` tỷ lệ `0.92`). `[Source: pearson-cp1.sty :: L97-L102]`
- **Số lần biên dịch:** Tối thiểu **2 lần** (do dùng `remember picture, overlay` cho tab số trang, `\cpChapterOpener`, và `tikzmarknode` nối chú thích trong `\exstep`).
- **Gói phụ thuộc cốt lõi (nạp theo thứ tự cố định trong `pearson-cp1.sty`):**
  1. `kvoptions` (xử lý tùy chọn gói trước khi nạp `graphicx`/`geometry`).
  2. `geometry`, `xcolor` (`[table,dvipsnames]` — cố ý nạp trước `tikz`), `amsmath`, `amssymb`, `mathtools` (nạp trước phông toán pdfTeX).
  3. `fancyhdr`, `tikz` (thư viện `calc`, `positioning`, `shapes.misc`, `decorations.pathmorphing`, `tikzmark`), `tcolorbox` (thư viện `skins`, `breakable`, `xparse`, `hooks`).
  4. `tasks`, `enumitem`, `titlesec` (`[explicit]`), `environ`, `wrapfig`, `eso-pic`, `etoolbox`, `xparse`, `xfp`, `adjustbox`, `graphicx`, `pgfmath`, `needspace`, `zref-savepos`, `microtype`, `multicol`.
  5. Phông theo engine (`ifluatex`/`ifxetex`: `fontspec` + `unicode-math`; ngược lại: `newtxtext`, `newtxmath`, `helvet`).

### 1.3. Bản đồ Kiến trúc Mô-đun
`pearson-cp1.sty` là bản đóng gói một tệp (single-file build) từ 8 mô-đun trong `src/modules/` theo đúng thứ tự sau:

| Thứ tự | Mô-đun (`src/modules/`) | Vị trí trong `pearson-cp1.sty` | Vai trò & Giao diện Công khai chính |
| :---: | :--- | :--- | :--- |
| 1 | `cp-core.sty` | `L8-L392` | Tùy chọn gói, phụ thuộc, phông chữ (`\cpBodyFont`...), thang cỡ chữ `fontsize`, bảng màu (`cpStructure`...), token kích thước (`\cpPageW`...), bộ đếm, style nền `cp/base` |
| 2 | `cp-badges.sty` | `L394-L487` | Nhãn nội tuyến: `\cpSecondaryLabel` (`\cpPill`), `\cpStructureLabel` (`\cpRectBadge`), `\cpTab`, `\cpDot`, `\cpQuestionBadge` (`\cpMarginBadge`), `cp/pill-overlay` |
| 3 | `cp-pagestyle.sty` | `L489-L560` | Hình học trang `geometry` (`twoside`), tab số trang lề ngoài, kiểu trang `cpmain` và `plain` |
| 4 | `cp-chapter.sty` | `L562-L802` | `\cpLink`, `\cpBack`, `\cpChapterOpener`, `\cpSectionHeader`, định dạng `\section` và `\subsection` |
| 5 | `cp-boxes.sty` | `L804-L1050` | `KeyPoint`, `cpCalloutBox`, `cpCallout`, `Links`, `Notation`, `WatchOut`, `Hint`, `ProblemSolving`, `\cpSideBySide`, `Challenge` |
| 6 | `cp-example.sty` | `L1052-L1293` | `WorkedExample`, `ExProblem`, `ExSolution`, `\exstep`, `\exstepcont`, `\extextstep`, `\cpMethodHeader`, `ExMethodBlock`, `ExMethodPair`, `\exmethodnext` |
| 7 | `cp-exercise.sty` | `L1295-L1423` | `\cpNoCalc`, `ExerciseSet`, `cpQuestions`, `\cpSetBadgeColor`, `\Q`, `\QP`, `\QE`, `\QEP`, `\cpMarks`, `\cpTasks` |
| 8 | `cp-review.sty` | `L1425-L1578` | `\cpSetQuestion`, `MixedExercise`, `ReviewExercise`, `\cpSecRef`, `ChapterSummary` |

### 1.4. Ví dụ Tối thiểu Chạy ngay (Minimal Working Example — MWE)
```latex
% !TEX program = lualatex
\documentclass{pearson-cp1}

\begin{document}
\cpChapterOpener{
  title={Complex numbers},
  objectives={
    \item Understand and use the imaginary number $\mathrm{i}$. \cpLink{Section 1.1}
  },
  context={Complex numbers are used in electrical engineering and quantum mechanics.},
  prior={
    \begin{enumerate}
      \item Solve $x^2 - 4x + 3 = 0$. \cpBack{Pure Year 1}
    \end{enumerate}
  }
}

\section{Imaginary and complex numbers}
\begin{KeyPoint}
  $\mathrm{i}^2 = -1$, and a complex number has the form $z = a + b\mathrm{i}$.
\end{KeyPoint}

\begin{WorkedExample}[Imaginary numbers][ex:complex1]
  \begin{ExProblem}
    Write $\sqrt{-9}$ in terms of $\mathrm{i}$.
  \end{ExProblem}
  \begin{ExSolution}
    \exstep{\sqrt{-9} = \sqrt{9 \times (-1)} = 3\mathrm{i}}{Use $\sqrt{-1} = \mathrm{i}$.}
  \end{ExSolution}
\end{WorkedExample}

\begin{ExerciseSet}[nocalc][exset:1A]
  \begin{cpQuestions}
    \QP Simplify $\sqrt{-16} + \sqrt{-25}$. \cpMarks{2}
  \end{cpQuestions}
\end{ExerciseSet}
\end{document}
```

---

## PHẦN 2: TÙY CHỌN KHỞI TẠO & CẤU HÌNH TOÀN CỤC (OPTIONS & CASCADE)

### 2.1. Bảng 100% Class & Package Options
Tất cả tùy chọn xử lý bằng `kvoptions` (`family=cp, prefix=cp@`). `[Source: pearson-cp1.cls :: L5-L11, pearson-cp1.sty :: L17-L37]`

| Tên tùy chọn | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Tương tác với tùy chọn khác | Neo nguồn |
| :--- | :--- | :--- | :--- | :--- |
| `10pt`, `10.5pt`, `11pt`, `12pt` *(chỉ trên `\documentclass{pearson-cp1}`)* | `void` (Cờ) | `11pt` | `pearson-cp1.cls` ánh xạ sang `fontsize=10\|10.5\|11\|12` của `pearson-cp1.sty`. Khi nạp trực tiếp `\usepackage{pearson-cp1}` trên `book`, các tùy chọn toàn cục `10pt`/`11pt`/`12pt` cố ý không ghi đè `fontsize`. | `pearson-cp1.cls:L5-L8` |
| `fontsize` *(Package Option)* | `enum`: `10`, `10.5`, `11`, `12` | `11` | Đặt cỡ chữ thân bài hiệu dụng (TeX pt) và tỷ lệ hóa toàn bộ thang cỡ `\normalsize`–`\Huge` + `\DeclareMathSizes` qua hook `begindocument/before`. Giá trị khác báo `\PackageError` và hồi về `11`. | `pearson-cp1.sty:L25, L31-L37, L123-L153` |
| `a4` | `bool`: `true`, `false` | `false` | `false`: khổ sách Pearson `195mm x 265mm`. `true`: dùng khổ `a4paper` (`210mm x 297mm`) kèm lề `\cpMarginIn`, `\cpMarginOut`, `\cpMarginTop`, `\cpMarginBot`. | `pearson-cp1.sty:L19, L343-L363` |
| `draft` | `bool`: `true`, `false` | `false` | Truyền `draft` tới `graphicx` và tắt vẽ ảnh nền trong `\cpChapterOpener` (luôn dùng nền vector TikZ dự phòng). | `pearson-cp1.sty:L21, L39-L41, L752` |
| `reviewcolor` | `string` (tên màu hợp lệ) | `cpStructure` | Màu dùng cho tiêu đề, số thứ tự lớn và nhãn lề (`\cpSetBadgeColor`) bên trong môi trường `ReviewExercise`. | `pearson-cp1.sty:L23, L1468, L1477, L1490` |
| `chapterimage` | `string` (đường dẫn ảnh) | Rỗng | Đường dẫn ảnh nền mặc định cho nửa dưới `\cpChapterOpener` nếu khóa `image=` trong `\cpChapterOpener` để trống. | `pearson-cp1.sty:L24, L678` |
| `debug` *(khai báo dự phòng)* | `bool`: `true`, `false` | `false` | Khai báo tùy chọn `cp@debug` trong `kvoptions`; hiện tại không có nhánh đọc `\ifcp@debug` trong mã nguồn thực tế. | `pearson-cp1.sty:L20` |
| `nocalc` *(Package Option dự phòng)* | `bool`: `true`, `false` | `false` | Khai báo tùy chọn `cp@nocalc` trong `kvoptions`, nhưng không được đọc ở cấp gói; cờ `nocalc` thực tế chỉ hoạt động khi truyền vào `[nocalc]` của `ExerciseSet` hoặc `MixedExercise`. | `pearson-cp1.sty:L22, L1331-L1333` |

### 2.2. Lệnh Cấu hình Toàn cục
Gói không dùng lệnh `\cpsetup` tập trung; cấu hình sau khi nạp gói thực hiện qua:
- Ghi đè token màu (`\definecolor` / `\colorlet`) và token kích thước (`\setlength` / `\renewcommand`) trong preamble.
- `\cpSetBadgeColor{<color>}` để đổi màu nhãn câu hỏi (`P`, `E`, `E/P`) đang hoạt động.
- `\cpSetQuestion{<n>}` để đặt số thứ tự cho câu hỏi tiếp theo.

### 2.3. Luật Thứ tự Ưu tiên (Configuration Cascade)
1. **Mặc định gói (`pearson-cp1.sty`)** $\to$
2. **Class Options** (`\documentclass[10.5pt,a4]{pearson-cp1}`) ánh xạ sang **Package Options** (`\usepackage[fontsize=10.5,a4]{pearson-cp1}`) $\to$
3. **Token ghi đè trong preamble** (như `\setlength{\cpMarginIn}{...}` được `begindocument/end` cập nhật lại `\cpCalloutW`, `\cpExLeftW`, `\cpExRightW`, `\cpOpenerSplit`) $\to$
4. **Lệnh trạng thái / môi trường** (`\cpSetBadgeColor`, `ExerciseSet[nocalc]`, `ReviewExercise` bật `cp@shortmarkstrue`) $\to$
5. **Tham số cục bộ từng lệnh** (như `image=` trong `\cpChapterOpener`, `[<width>]` trong `cpCallout`, `[<tcb-keys>]` trong `KeyPoint`/`ExSolution`).

---

## PHẦN 3: NỀN TẢNG HỆ THỐNG — DESIGN TOKENS (SSOT)

### 3.1. Bảng Màu Ngữ nghĩa & Tương thích (`COL-*`) `[Spec: B1/B2 COLOR-ROLES.md]`
| Token màu | Giá trị Hex | Vai trò ngữ nghĩa | Ghi chú sử dụng |
| :--- | :--- | :--- | :--- |
| `cpPaper` | `#FFFFFF` | Nền trang & nền trung tính | Đặt `\pagecolor{cpPaper}` ở `begindocument/end` |
| `cpText` | `#1B2C32` | Chữ thân bài & biểu thức toán | Đặt `\color{cpText}` ở `begindocument/end` |
| `cpTextMuted` | `#34525C` | Chữ phụ & nhãn điểm `(N marks)` | Dùng trong `\cpMarks` (chế độ thường) |
| `cpStructure` | `#006B80` | Màu cấu trúc: tiêu đề, badge, đường viền, tab trang | Màu chủ đạo của toàn sách |
| `cpKnowledgeFill` | `#EDF5F7` | Nền `KeyPoint`, `ChapterSummary`, `Links`, hộp `Objectives` | Nền xanh nhạt cho khối kiến thức |
| `cpExplanationFill` | `#FFF4DC` | Nền callout giải thích (`Hint`, `Watch out`), `cp/annot`, `\cpMethodHeader` | Nền kem vàng |
| `cpExplanationText` | `#60430D` | Chữ, viền, đường nối và chấm `\cpDot` trên nền giải thích | Tương phản cao trên `cpExplanationFill` |
| `cpPurple` | `#7030A0` | Viền & pill của hộp `Challenge` | Dùng riêng cho `Challenge` |
| `cpPurpleFill` | `#F4EEF8` | Nền hộp `Challenge` | Dùng riêng cho `Challenge` |

**Token màu cũ giữ tương thích (`L171-L177`):** `cpBlue` (`#0072BC`), `cpLightBlue` (`#EDF6FC`), `cpOrange` (`#F39200`), `cpCream` (`#FFF7D6`), `cpReviewOrange` (`#E35205`).

### 3.2. Phân cấp Chữ & Thang Cỡ chữ (`TYP-*`) `[Spec: B3/B4/B5]`
- **Vai trò chữ (`L108-L117`):** `\familydefault` đặt là `\sfdefault`.
  - `\cpBodyFont`: `\sffamily`
  - `\cpHeadingFont`, `\cpLabelFont`, `\cpStructureLabelFont`: `\sffamily\bfseries`
  - `\cpSecondaryLabelFont`, `\cpQuestionBadgeFont`: `\cpLabelFont\footnotesize`
  - `\cpAnnotationFont`, `\cpNavigationFont`: `\sffamily`
- **Thang cỡ chữ (`L123-L153`):** Tỷ lệ hóa tuyến tính theo `\cpBodySize` (`10`, `10.5`, `11` [mặc định], `12` TeX pt) tại hook `begindocument/before`. Với `fontsize=11` (mặc định): `\normalsize` = `11pt / 13.2pt`, `\small` = `9.9pt / 12.1pt`, `\footnotesize` = `8.8pt / 10.45pt`, `\scriptsize` = `7.7pt / 8.8pt`, `\tiny` = `5.5pt / 6.6pt`, `\large` = `13.2pt / 15.4pt`, `\Large` = `15.84pt / 19.8pt`, `\LARGE` = `19.008pt / 24.2pt`, `\huge` = `22.814pt / 27.5pt`, `\Huge` = `27.368pt / 33pt`.

### 3.3. Hình học Trang & Token Kích thước (`B6`) `[Spec: B6 SPACING-GEOMETRY.md]`
- **Khổ trang mặc định:** `195mm x 265mm` (`\cpPageW` $\times$ `\cpPageH`), lề `\cpMarginIn` = `18mm`, `\cpMarginOut` = `15mm`, `\cpMarginTop` = `22mm`, `\cpMarginBot` = `24mm`, `\cpHeadHeight` = `15pt`, `\cpHeadSep` = `6mm`, `\cpFootSkip` = `10mm`, `\cpFooterOffset` = `10mm`.
- **Token chiều dài quan trọng:**
  - Nhãn & huy hiệu: `\cpPillH` (`5.5mm`), `\cpPillRad` (`2.75mm`), `\cpRectBadgeH` (`6.5mm`), `\cpTabW` (`12mm`), `\cpTabH` (`7mm`), `\cpMarginBadgeH` (`4.2mm`), `\cpDotR` (`0.9mm`).
  - Hộp & khoảng cách: `\cpBoxPad` (`4mm`), `\cpBoxSep` (`3mm`), `\cpRuleThick` (`1pt`), `\cpRuleFine` (`0.5pt`), `\cpRuleOutline` (`0.6pt`), `\cpRuleConnector` (`0.65pt`), `\cpRuleBadge` (`0.8pt`), `\cpCalloutW` (`0.42\textwidth`), `\cpExLeftW` (`0.60\textwidth`), `\cpExRightW` (`0.40\textwidth`), `\cpQuestionIndent` (`6.5mm`), `\cpQuestionLabelW` (`5.5mm`).
- **Tỷ lệ macro (tính theo `\linewidth` hoặc `\textwidth` hiện hành, `L332-L340`):**
  `\cpSolutionLeftRatio` (`0.58`), `\cpSolutionRightRatio` (`0.38`), `\cpMethodPairRatio` (`0.485`), `\cpSideContentRatio` (`0.55`), `\cpObjectivesRatio` (`0.78`), `\cpContextRatio` (`0.41`), `\cpPriorRatio` (`0.53`), `\cpOpenerTitleRatio` (`0.65`), `\cpReviewTilesRatio` (`0.72`).
- **Bộ đếm công khai (`L382-L387`):** `cpexample` (reset theo `chapter`), `cpexercise` (reset theo `chapter`, hiển thị dạng `1A`, `1B`...), `cpquestion` (reset theo `cpexercise`), `cpannot` (reset theo `cpexample`), `cpmethod`.

---

## PHẦN 4: MA TRẬN BAO PHỦ & TRA CỨU NHANH 100% PUBLIC API (QUICK INDEX)

| Symbol / Môi trường | Loại | Nhóm chức năng | Cú pháp rút gọn | Mô tả 1 dòng | File nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `10pt`, `10.5pt`, `11pt`, `12pt` | Class Option | Cấu hình | `\documentclass[10.5pt]{pearson-cp1}` | Chọn cỡ chữ thân bài qua class `pearson-cp1` | `pearson-cp1.cls` |
| `fontsize`, `a4`, `draft`, `reviewcolor`, `chapterimage`, `debug`, `nocalc` | Package Option | Cấu hình | `\usepackage[a4,fontsize=11]{pearson-cp1}` | Tùy chọn khổ giấy, cỡ chữ, ảnh chương và màu ôn tập | `pearson-cp1.sty` |
| `\cpBodyFont`, `\cpHeadingFont`, `\cpLabelFont`, `\cpStructureLabelFont`, `\cpSecondaryLabelFont`, `\cpQuestionBadgeFont`, `\cpAnnotationFont`, `\cpNavigationFont`, `\cpBodySize` | Command | Phông chữ | `\cpBodyFont`, `\cpBodySize` | Token họ phông theo vai trò và cỡ chữ thân bài | `pearson-cp1.sty` |
| `\cpSecondaryLabel` (`\cpPill`) | Command | Nhãn | `\cpSecondaryLabel[color]{text}` | Nhãn bo góc nền nhạt thông tin phụ | `pearson-cp1.sty` |
| `\cpStructureLabel` (`\cpRectBadge`) | Command | Nhãn | `\cpStructureLabel[color]{text}` | Nhãn chữ nhật góc vuông nền đậm chữ trắng | `pearson-cp1.sty` |
| `\cpTab`, `\cpDot` | Command | Nhãn | `\cpTab{text}`, `\cpDot` | Tab số trang lề ngoài và chấm tròn nối chú thích | `pearson-cp1.sty` |
| `\cpQuestionBadge` (`\cpMarginBadge`) | Command | Nhãn | `\cpQuestionBadge[color]{P\|E\|E/P}` | Huy hiệu viền mảnh đặt ở lề trái câu hỏi | `pearson-cp1.sty` |
| `cpmain`, `plain` | Page Style | Đầu/Chân trang | `\pagestyle{cpmain}` | Kiểu trang nội dung (header chạy + tab) và trang mở chương | `pearson-cp1.sty` |
| `\cpLink`, `\cpBack` | Command | Điều hướng | `\cpLink{ref}`, `\cpBack{ref}` | Liên kết `->` cuối dòng và `<-` tham chiếu ngược | `pearson-cp1.sty` |
| `\cpChapterOpener` | Command | Cấu trúc | `\cpChapterOpener{keys}` | Trang mở chương toàn trang kèm mục tiêu, ngữ cảnh, kiến thức nền | `pearson-cp1.sty` |
| `\cpSectionHeader` | Command | Cấu trúc | `\cpSectionHeader{num}{title}` | Tiêu đề mục lớn kèm badge số mục ở lề trái | `pearson-cp1.sty` |
| `KeyPoint` | Environment | Hộp kiến thức | `\begin{KeyPoint}[tcb]...\end{KeyPoint}` | Khung kiến thức trọng tâm nền `cpKnowledgeFill` | `pearson-cp1.sty` |
| `cpCalloutBox`, `cpCallout`, `Links`, `Notation`, `WatchOut`, `Hint`, `ProblemSolving` | Environment | Callout | `\begin{WatchOut}[i\|f][w]...\end{WatchOut}` | Các hộp chú thích nổi phải (`f`) hoặc căn phải (`i`) | `pearson-cp1.sty` |
| `\cpSideBySide` | Command | Bố cục | `\cpSideBySide[w]{left}{lbl}{right}` | Dàn nội dung trái song song với callout bên phải | `pearson-cp1.sty` |
| `Challenge` | Environment | Hộp nâng cao | `\begin{Challenge}[title]...\end{Challenge}` | Hộp thử thách màu tím `cpPurple` kèm pill trên mép trên | `pearson-cp1.sty` |
| `WorkedExample`, `ExProblem`, `ExSolution` | Environment | Ví dụ mẫu | `\begin{WorkedExample}[t][lbl]...\end{WorkedExample}` | Khung ví dụ mẫu 2 phần (đề bài + lời giải nền trắng) | `pearson-cp1.sty` |
| `\exstep`, `\exstepcont`, `\extextstep` | Command | Ví dụ mẫu | `\exstep{math}{annot}` | Dòng lời giải 2 cột có đường nối chấm tròn tới hộp chú thích | `pearson-cp1.sty` |
| `\cpMethodHeader`, `ExMethodBlock`, `ExMethodPair`, `\exmethodnext` | Cmd + Env | Ví dụ mẫu | `\begin{ExMethodBlock}{t}...\end{ExMethodBlock}` | Phân chia nhiều phương pháp giải (dọc hoặc 2 cột song song) | `pearson-cp1.sty` |
| `\cpNoCalc`, `ExerciseSet`, `cpQuestions` | Cmd + Env | Bài tập | `\begin{ExerciseSet}[nocalc][lbl]...\end{ExerciseSet}` | Nhóm bài tập mục (`1A`, `1B`...) và danh sách câu hỏi | `pearson-cp1.sty` |
| `\cpSetBadgeColor`, `\Q`, `\QP`, `\QE`, `\QEP`, `\cpMarks`, `\cpTasks` | Command | Bài tập | `\QP ... \cpMarks{3}`, `\cpTasks[3]{...}` | Lệnh đánh số câu, huy hiệu `P`/`E`/`E/P`, điểm và ý con | `pearson-cp1.sty` |
| `\cpSetQuestion`, `MixedExercise`, `ReviewExercise`, `\cpSecRef`, `ChapterSummary` | Cmd + Env | Tổng kết | `\begin{ReviewExercise}{1}...\end{ReviewExercise}` | Bài tập tổng hợp, ôn tập 2 cột và tóm tắt cuối chương | `pearson-cp1.sty` |

---

## PHẦN 5: ĐẶC TẢ CHI TIẾT PUBLIC API (DETAILED REFERENCE)

### 5.1. Phông chữ & Nhãn (`cp-core`, `cp-badges`)

#### `\cpBodyFont`, `\cpHeadingFont`, `\cpLabelFont`, `\cpStructureLabelFont`, `\cpSecondaryLabelFont`, `\cpQuestionBadgeFont`, `\cpAnnotationFont`, `\cpNavigationFont`, `\cpBodySize`
- **Phân loại:** `Command` / `Token`
- **Neo nguồn & Truy vết:** `[Source: pearson-cp1.sty :: L109-L123]` | `[Spec: B3 FONT-ROLES.md, B5 FONT-SIZE-OPTIONS.md, C2 BADGE-ROLES.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation` (các lệnh `*Font` đổi họ/độ đậm phông trong group; `\cpBodySize` mở rộng thành giá trị `fontsize`)

**Cú pháp đầy đủ**
```latex
\cpBodyFont
\cpHeadingFont
\cpLabelFont
\cpStructureLabelFont
\cpSecondaryLabelFont
\cpQuestionBadgeFont
\cpAnnotationFont
\cpNavigationFont
\cpBodySize
```
- **Chức năng cốt lõi:** Bộ token vai trò chữ độc lập với kích thước thân bài, giúp giữ thứ tự ưu tiên thị giác của nhãn (`\cpStructureLabelFont` = `\cpLabelFont`, `\cpSecondaryLabelFont` và `\cpQuestionBadgeFont` = `\cpLabelFont\footnotesize`). `\cpBodySize` trả về chuỗi số cỡ chữ (`10`, `10.5`, `11`, `12`).

---

#### `\cpSecondaryLabel` (`\cpPill`), `\cpStructureLabel` (`\cpRectBadge`), `\cpTab`, `\cpDot`, `\cpQuestionBadge` (`\cpMarginBadge`)
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson-cp1.sty :: L405-L471]` | `[Spec: C2 BADGE-ROLES.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Pure` (trả về một hộp nội tuyến TikZ căn baseline với văn bản xung quanh)

**Cú pháp đầy đủ**
```latex
\cpSecondaryLabel[<color>]{<text>}   % tên cũ: \cpPill[<color>]{<text>}
\cpStructureLabel[<color>]{<text>}   % tên cũ: \cpRectBadge[<color>]{<text>}
\cpTab{<text>}
\cpDot
\cpQuestionBadge[<color>]{<text>}    % tên cũ: \cpMarginBadge[<color>]{<text>}
```

**Bảng Tham số & Tùy chọn**
| Tham số / Key | Bắt buộc | Kiểu & Đơn vị | Mặc định | Ràng buộc & Ý nghĩa chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| `[<color>]` | Không | `color name` | `cpStructure` | Màu ngữ nghĩa. Với `\cpSecondaryLabel`, nền là `#1!6!cpPaper`, viền `#1!35!cpPaper`, chữ `#1`. Với `\cpStructureLabel`, nền `#1`, chữ `cpPaper`. Với `\cpQuestionBadge`, viền `#1`, nền `cpPaper`, chữ `#1`. |
| `{<text>}` | Có | `token list` | — | Nội dung nhãn (`Example 1`, `P`, `E`, `E/P`, số trang...). |

**Ví dụ Sử dụng (Self-Contained)**
```latex
\cpStructureLabel[cpStructure]{Example 1} \cpSecondaryLabel[cpExplanationText]{Extension}
\cpQuestionBadge[cpStructure]{E/P}
```

---

### 5.2. Điều hướng, Bìa Chương & Phân cấp Mục (`cp-pagestyle`, `cp-chapter`)

#### `\cpLink`, `\cpBack`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson-cp1.sty :: L573-L581]` | `[Spec: C2 BADGE-ROLES.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation` (kết thúc đoạn hiện tại)

**Cú pháp đầy đủ**
```latex
\cpLink{<target-text>}
\cpBack{<source-text>}
```
- **`\cpLink`:** Đặt `$\rightarrow$ <target-text>` sát lề phải ở cuối đoạn hiện tại (dùng mẫu `\unskip\nobreak\hfil\penalty50...` của TeXbook để tự xuống dòng sát phải nếu hết chỗ).
- **`\cpBack`:** Đặt `$\leftarrow$ <source-text>` in nghiêng trên một dòng riêng sát lề phải (`\par\nopagebreak\hfill...`).

---

#### `\cpChapterOpener`
- **Phân loại:** `Command` + `Key-Value Group` (`/cp/opener/*`)
- **Neo nguồn & Truy vết:** `[Source: pearson-cp1.sty :: L586-L763]` | `[Spec: B6 SPACING-GEOMETRY.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (`\cleardoublepage`, `\thispagestyle{plain}`, `\refstepcounter{chapter}`, reset `section`/`cpexample`/`cpexercise`, cập nhật TOC và `\markboth`, vẽ trang toàn phần bằng `remember picture, overlay`)

**Cú pháp đầy đủ**
```latex
\cpChapterOpener{
  title={<chapter-title>},
  image={<image-path>},
  objectives={<itemize-items>},
  context={<paragraph-text>},
  prior={<prior-knowledge-body>}
}
```

**Bảng Tham số & Tùy chọn**
| Tham số / Key | Bắt buộc | Kiểu & Đơn vị | Mặc định | Ràng buộc & Ý nghĩa chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| `title` | Không | `token list` | Rỗng | Tên chương (cỡ `26pt/30pt`, màu `cpStructure`, rộng `\cpOpenerTitleRatio\textwidth`). |
| `image` | Không | `file path` | Giá trị `chapterimage` option | Ảnh nền nửa dưới (`0.50\paperheight`). Nếu rỗng, không tồn tại file, hoặc bật `draft`, tự động vẽ nền vector TikZ `cp@op@fallbackbg`. |
| `objectives` | Không | `\item` list | Rỗng | Danh sách mục tiêu bên trong `itemize` (nên kết thúc mỗi mục bằng `\cpLink{...}`). |
| `context` | Không | `token list` | Rỗng | Thẻ ngữ cảnh đặt ở góc dưới trái (`\cpContextRatio\textwidth`). |
| `prior` | Không | `token list` | Rỗng | Thẻ `Prior knowledge check` đặt ở góc dưới phải (`\cpPriorRatio\textwidth`, thường chứa `enumerate` + `\cpBack`). |

**Ví dụ Sử dụng (Self-Contained)**
```latex
\cpChapterOpener{
  title={Argand diagrams},
  objectives={\item Represent complex numbers geometrically. \cpLink{Section 2.1}},
  context={Argand diagrams turn algebraic operations into geometric transformations.},
  prior={\begin{enumerate}\item Find $|3 + 4\mathrm{i}|$. \cpBack{Chapter 1}\end{enumerate}}
}
```

---

#### `\cpSectionHeader` (và `\section`, `\subsection`)
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: pearson-cp1.sty :: L770-L802]` | `[Spec: B6 SPACING-GEOMETRY.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation`

**Cú pháp đầy đủ**
```latex
\cpSectionHeader{<section-number>}{<section-title>}
```
- **Hợp đồng Hành vi:** Tạo tiêu đề mục có badge `\cpStructureLabel[cpStructure]{<num>}` căn đỉnh với dòng đầu của tiêu đề (kể cả khi tiêu đề dài 2–3 dòng). Được `titlesec` gọi tự động trong `\section{...}` (có `\needspace{5\baselineskip}`). `\subsection{...}` dùng `\needspace{3\baselineskip}` màu `cpStructure`.

---

### 5.3. Hộp Kiến thức, Callout & Thử thách (`cp-boxes`)

#### `KeyPoint`
- **Phân loại:** `Environment` (`tcolorbox`)
- **Neo nguồn & Truy vết:** `[Source: pearson-cp1.sty :: L813-L840]` | `[Spec: C3 KNOWLEDGE-PANELS.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation`

**Cú pháp đầy đủ**
```latex
\begin{KeyPoint}[<tcolorbox-keys>]
  ...
\end{KeyPoint}
```
- **Hợp đồng Hành vi:** Kế thừa `cp/base` (`breakable`, không khung, vạch trái `cpStructure!55!cpPaper` dày `\cpRuleOutline`), nền `cpKnowledgeFill`. Tự động cấu hình `itemize` bên trong với đầu dòng hình vuông nhỏ `cpStructure`.

---

#### `cpCallout`, `cpCalloutBox`, `Links`, `Notation`, `WatchOut`, `Hint`, `ProblemSolving`, `\cpSideBySide`
- **Phân loại:** `Environment` (`cpCallout`, `cpCalloutBox`, `Links`, `Notation`, `WatchOut`, `Hint`, `ProblemSolving`) • `Command` (`\cpSideBySide`)
- **Neo nguồn & Truy vết:** `[Source: pearson-cp1.sty :: L846-L1029]` | `[Spec: C3 KNOWLEDGE-PANELS.md, C4 CALLOUT-ROLES.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (chế độ `f` lưu nội dung vào hộp toàn cục `\cp@callout@box` và chèn `wrapfigure` qua `\AddToHookNext{env/<name>/after}`)

**Cú pháp đầy đủ**
```latex
\begin{cpCallout}[i|f]{<label>}[<width>] ... \end{cpCallout}
\begin{Links}[i|f][<width>] ... \end{Links}
\begin{Notation}[i|f][<width>] ... \end{Notation}
\begin{WatchOut}[i|f][<width>] ... \end{WatchOut}
\begin{Hint}[i|f][<width>] ... \end{Hint}
\begin{ProblemSolving}[i|f][<width>] ... \end{ProblemSolving}
\begin{cpCalloutBox}{<label>}[<width>] ... \end{cpCalloutBox}
\cpSideBySide[<left-width>]{<left-content>}{<callout-label>}{<callout-content>}
```

**Bảng Tham số & Tùy chọn**
| Tham số / Key | Bắt buộc | Kiểu & Đơn vị | Mặc định | Ràng buộc & Ý nghĩa chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| `[i\|f]` | Không | `enum`: `i`, `f` | `i` | `i`: đặt trên dòng riêng căn lề phải. `f`: nổi bên phải (`wrapfigure`) trước đoạn văn (không đặt trong danh sách hoặc hộp). |
| `{<label>}` | Có (`cpCallout`, `cpCalloutBox`, `\cpSideBySide`) | `string` | — | Nhãn chuẩn (`Links`, `Notation`, `Watch out`, `Hint`, `Problem-solving`) dùng tiêu đề nội tuyến và style riêng theo C3/C4; nhãn tùy biến khác giữ pill nổi trên mép trên hộp. |
| `[<width>]` | Không | `dim` | `\cpCalloutW` (`0.42\textwidth`) | Bề rộng hộp callout. |
| `[<left-width>]` (`\cpSideBySide`) | Không | `dim` | `\cpSideContentRatio\linewidth` (`0.55\linewidth`) | Bề rộng cột nội dung bên trái; cột callout bên phải tự lấy `\linewidth - #1 - \cpColumnGap`. |

**Trường hợp Biên:** `\cpSideBySide` kiểm tra `\if@inlabel` để dùng được ngay sau `\item` trong danh sách câu hỏi mà không đẩy nhãn số câu xuống dòng.

---

#### `Challenge`
- **Phân loại:** `Environment` (`tcolorbox`)
- **Neo nguồn & Truy vết:** `[Source: pearson-cp1.sty :: L1036-L1050]` | `[Spec: C2 BADGE-ROLES.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation`

**Cú pháp đầy đủ**
```latex
\begin{Challenge}[<pill-title>]
  ...
\end{Challenge}
```
- `[<pill-title>]` mặc định là `Challenge`. Hộp `breakable`, nền `cpPurpleFill`, viền bo góc `cpPurple`, pill trên mép trên.

---

### 5.4. Ví dụ Mẫu & Phương pháp Giải (`cp-example`)

#### `WorkedExample`, `ExProblem`, `ExSolution`, `\exstep`, `\exstepcont`, `\extextstep`
- **Phân loại:** `Environment` (`WorkedExample`, `ExProblem`, `ExSolution`) • `Command` (`\exstep`, `\exstepcont`, `\extextstep`)
- **Neo nguồn & Truy vết:** `[Source: pearson-cp1.sty :: L1067-L1245]` | `[Spec: B6 SPACING-GEOMETRY.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (`WorkedExample` tăng `cpexample`, reset `cpannot`/`cpmethod`; `ExSolution` ghi `\gdef\cp@ex@solutionbody` và chạy ở hook `env/ExSolution/after`; `\exstep*` tăng `cpannot` và đặt `tikzmarknode` `cpM-*`, `cpA-*`)

**Cú pháp đầy đủ**
```latex
\begin{WorkedExample}[<title-pill>][<label>]
  \begin{ExProblem}
    ...
  \end{ExProblem}
  \begin{ExSolution}[<tcolorbox-keys>]
    \exstep{<display-math>}{<annotation>}
    \exstepcont{<display-math>}{<annotation>}
    \extextstep{<text>}{<annotation>}
  \end{ExSolution}
\end{WorkedExample}
```
- **Hợp đồng Hành vi:**
  - `WorkedExample` là một `tcolorbox` `breakable` duy nhất chứa đề bài (phần trên) và lời giải nền trắng bo góc (phần dưới). Nếu tràn trang, tự động in `Example N -- continued`. `\cp@ex@reserve` giữ đề bài và dòng lời giải đầu tiên không bị tách rời qua trang.
  - `\exstep` / `\exstepcont` (không khoảng cách trên) / `\extextstep` (văn bản thường): Nếu `<annotation>` khác rỗng, chia 2 cột (`\cpExLeftW` = `0.60`, `\cpExRightW` = `0.40` tỷ lệ `\linewidth`) và vẽ đường nối `cpExplanationText` kèm chấm tròn `\cpDotR` tại phía toán học (cần biên dịch 2 lần). Nếu `<annotation>` rỗng `{}`, trải toàn chiều rộng `\linewidth`.

---

#### `\cpMethodHeader`, `ExMethodBlock`, `ExMethodPair`, `\exmethodnext`
- **Phân loại:** `Command` (`\cpMethodHeader`, `\exmethodnext`) • `Environment` (`ExMethodBlock`, `ExMethodPair`)
- **Neo nguồn & Truy vết:** `[Source: pearson-cp1.sty :: L1254-L1293]` | `[Spec: B6 SPACING-GEOMETRY.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local/Global Mutation` (`ExMethodBlock` tăng `cpmethod`)

**Cú pháp đầy đủ**
```latex
\cpMethodHeader{<title>}
\begin{ExMethodBlock}{<title>}
  \exstep{...}{...}
\end{ExMethodBlock}
\begin{ExMethodPair}
  \begin{ExMethodBlock}{Method 1} ... \end{ExMethodBlock}
  \exmethodnext
  \begin{ExMethodBlock}{Method 2} ... \end{ExMethodBlock}
\end{ExMethodPair}
```
- `ExMethodPair` dùng hai `minipage[t]` rộng `\cpMethodPairRatio\linewidth` (`0.485\linewidth`) ngăn cách bởi `\exmethodnext`.

---

### 5.5. Bài tập, Ôn tập & Tổng kết Chương (`cp-exercise`, `cp-review`)

#### `\cpNoCalc`, `ExerciseSet`, `cpQuestions`, `\cpSetBadgeColor`, `\Q`, `\QP`, `\QE`, `\QEP`, `\cpMarks`, `\cpTasks`
- **Phân loại:** `Command` + `Environment`
- **Neo nguồn & Truy vết:** `[Source: pearson-cp1.sty :: L1303-L1423]` | `[Spec: C2 BADGE-ROLES.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (`ExerciseSet` tăng `cpexercise` hiển thị dạng `1A`, `1B`... và reset `cpquestion`; `\Q`/`\QP`/`\QE`/`\QEP` tăng `cpquestion`)

**Cú pháp đầy đủ**
```latex
\cpNoCalc
\begin{ExerciseSet}[<options>][<label>]
  \begin{cpQuestions}
    \Q ... \cpMarks{2}
    \QP ...
    \QE ...
    \QEP ...
      \cpTasks[3]{\task ... \task ...}
  \end{cpQuestions}
\end{ExerciseSet}
\cpSetBadgeColor{<color>}
```

**Bảng Tham số & Tùy chọn**
| Tham số / Key | Bắt buộc | Kiểu & Đơn vị | Mặc định | Ràng buộc & Ý nghĩa chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| `[<options>]` (`ExerciseSet`) | Không | `clist` | Rỗng | Hỗ trợ khóa `nocalc` để chèn biểu tượng và dòng `\cpNoCalc` (*Do not use your calculator in this exercise.*). |
| `[<label>]` (`ExerciseSet`) | Không | `string` | Rỗng | Gắn `\label{<label>}` cho mục bài tập. |
| `\Q`, `\QP`, `\QE`, `\QEP` | — | List item cmd | — | Đánh số câu tăng dần. `\QP` gắn huy hiệu `P`, `\QE` gắn `E`, `\QEP` gắn `E/P` vào lề trái (`\llap`). |
| `\cpMarks{<N>}` | Có | `integer` | — | In `(1 mark)` / `(N marks)` sát phải ở cuối câu (hoặc `(N)` khi `\ifcp@shortmarks` bật trong `ReviewExercise`). |
| `\cpTasks[<cols>]{<tasks>}` | Không (`cols`) | `integer`, `tasks` | `3` | Bọc môi trường `tasks` chia cột cho ý nhỏ `a`, `b`, `c`... |

---

#### `\cpSetQuestion`, `MixedExercise`, `ReviewExercise`, `\cpSecRef`, `ChapterSummary`
- **Phân loại:** `Command` (`\cpSetQuestion`, `\cpSecRef`) • `Environment` (`MixedExercise`, `ReviewExercise`, `ChapterSummary`)
- **Neo nguồn & Truy vết:** `[Source: pearson-cp1.sty :: L1433-L1578]` | `[Spec: B6 SPACING-GEOMETRY.md, C2 BADGE-ROLES.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation`

**Cú pháp đầy đủ**
```latex
\cpSetQuestion{<n>}
\begin{MixedExercise}[nocalc]
  \Q ...
\end{MixedExercise}

\begin{ReviewExercise}{<number>}
  \QP ... \cpSecRef{Section 1.2} \cpMarks{4}
\end{ReviewExercise}

\begin{ChapterSummary}
  \item ...
\end{ChapterSummary}
```
- **`MixedExercise`:** Tự mở `cpQuestions` bên trong (gõ thẳng `\Q`/`\QP`/`\QE`/`\QEP`), hỗ trợ `[nocalc]`.
- **`ReviewExercise{<number>}`:** Ngắt trang (`\clearpage`), dùng `\thispagestyle{plain}`, vẽ banner 4 ô chuyển sắc + số lớn bên phải với màu `\cp@reviewcolor`, bật `\cp@shortmarkstrue` và `\cpSetBadgeColor{\cp@reviewcolor}`, mở `multicols{2}` + `cpQuestions`. Lưu ý: `\cp@shortmarkstrue` chỉ đặt cục bộ trong `ReviewExercise` (bên trong group môi trường).
- **`ChapterSummary`:** Cập nhật `\markright{Summary of key points}`, hộp `breakable` nền `cpKnowledgeFill`, tự động đo chiều cao qua `\cp@summary@reserve` để giữ nguyên khối nếu ngắn hơn `\textheight` (tránh tách lẻ).

---

## PHẦN 6: KỊCH BẢN PHỐI HỢP THỰC CHIẾN (COMPOSITIONAL WORKFLOW RECIPES)

### 6.1. Kịch bản Chuẩn (Production Workflow — Một Chương Hoàn chỉnh với `pearson-cp1.cls`)
```latex
% !TEX program = lualatex
\documentclass[11pt]{pearson-cp1}

\begin{document}
\cpChapterOpener{
  title={Series},
  objectives={
    \item Use standard results for $\sum r$, $\sum r^2$ and $\sum r^3$. \cpLink{Section 2.1}
  },
  context={Summation formulae underpin numerical integration and algorithm analysis.},
  prior={\begin{enumerate}\item Evaluate $\sum_{r=1}^{5} (2r+1)$. \cpBack{Pure Year 1}\end{enumerate}}
}

\section{Sums of natural numbers}
\begin{KeyPoint}
  $\displaystyle \sum_{r=1}^{n} r = \frac{1}{2}n(n+1)$, \quad
  $\displaystyle \sum_{r=1}^{n} r^2 = \frac{1}{6}n(n+1)(2n+1)$.
\end{KeyPoint}

\begin{WatchOut}[i]
  Always check whether the lower limit starts at $r=1$ or $r=0$.
\end{WatchOut}

\begin{WorkedExample}[Sum of squares][ex:sumsq]
  \begin{ExProblem}
    Find $\sum_{r=1}^{n} r(r+1)$ in factorised form.
  \end{ExProblem}
  \begin{ExSolution}
    \begin{ExMethodPair}
      \begin{ExMethodBlock}{Method 1: Standard formulae}
        \exstep{\sum r(r+1) = \sum r^2 + \sum r}{Expand the summand.}
        \exstepcont{= \frac{1}{3}n(n+1)(n+2)}{Factorise $\frac{1}{6}n(n+1)$.}
      \end{ExMethodBlock}
      \exmethodnext
      \begin{ExMethodBlock}{Method 2: Telescoping}
        \extextstep{Use $(r+1)^3 - r^3$}{Compare coefficients.}
      \end{ExMethodBlock}
    \end{ExMethodPair}
  \end{ExSolution}
\end{WorkedExample}

\begin{MixedExercise}[nocalc]
  \QEP Show that $\sum_{r=1}^{n} (2r-1) = n^2$. \cpMarks{3}
\end{MixedExercise}

\begin{ReviewExercise}{2}
  \cpSetQuestion{5}
  \QE Evaluate $\sum_{r=1}^{10} r^2$. \cpSecRef{Section 2.1} \cpMarks{2}
\end{ReviewExercise}

\begin{ChapterSummary}
  \item $\sum_{r=1}^{n} r = \frac{1}{2}n(n+1)$.
  \item $\sum_{r=1}^{n} r^2 = \frac{1}{6}n(n+1)(2n+1)$.
\end{ChapterSummary}
\end{document}
```

### 6.2. Kịch bản Nâng cao (Customization, `a4` + `fontsize=10.5` + `Challenge` + `\cpSideBySide`)
```latex
% !TEX program = lualatex
\documentclass[10.5pt,a4,reviewcolor=cpPurple,draft]{pearson-cp1}

% Tùy biến an toàn kích thước lề và màu trước \begin{document}
\setlength{\cpMarginIn}{20mm}
\setlength{\cpMarginOut}{18mm}
\colorlet{cpStructure}{cpBlue}

\begin{document}
\section{Proof by induction}

\begin{Links}[f][0.38\textwidth]
  Induction links recursive definitions to closed-form algebraic proofs.
\end{Links}
Mathematical induction proves statements $P(n)$ for all positive integers $n \ge n_0$ by establishing a base case and an inductive step.

\begin{Challenge}[Extension]
  Prove that $5^n - 4n - 1$ is divisible by $16$ for all $n \in \mathbb{Z}^+$.
\end{Challenge}

\begin{ExerciseSet}[][ex:ind]
  \begin{cpQuestions}
    \QP \cpSideBySide[0.58\linewidth]{%
      Prove by induction that $\sum_{r=1}^{n} r^3 = \frac{1}{4}n^2(n+1)^2$.
      \cpTasks[2]{\task Base case $n=1$ \task Inductive step}
    }{Hint}{%
      Assume true for $n=k$ and add $(k+1)^3$ to both sides.
    }
    \cpMarks{5}
  \end{cpQuestions}
\end{ExerciseSet}
\end{document}
```

---

## PHẦN 7: HƯỚNG DẪN TÙY BIẾN AN TOÀN, HOOKS & RANH GIỚI NỘI BỘ

### 7.1. Hướng dẫn Mở rộng & Tùy biến An toàn
- **Chọn khổ giấy & cỡ chữ:** Dùng `\documentclass[10.5pt,a4]{pearson-cp1}` hoặc `\usepackage[fontsize=10.5,a4]{pearson-cp1}`. Nếu nạp trực tiếp `pearson-cp1.sty` trên class `book`, luôn truyền `fontsize=...` qua `\usepackage` (không dựa vào option của `book`).
- **Ghi đè kích thước lề & tỷ lệ:** Sửa `\cpMarginIn`, `\cpMarginOut`, `\cpMarginTop`, `\cpMarginBot` trong preamble; hook `begindocument/end` sẽ tự cập nhật lại `\cpCalloutW`, `\cpExLeftW`, `\cpExRightW`, `\cpOpenerSplit`.
- **Ghi đè màu sắc:** Dùng `\colorlet{cpStructure}{...}` hoặc `\definecolor{cpKnowledgeFill}{HTML}{...}` sau `\usepackage{pearson-cp1}`.

### 7.2. Ranh giới Internal Namespace (Do-Not-Touch)
Không đặt trùng tên hoặc gọi trực tiếp các lệnh/biến nội bộ mang tiền tố `cp@` `[Source: pearson-cp1.sty]`:
- **Tùy chọn & cờ nội bộ:** `\cp@a4`, `\cp@debug`, `\cp@draft`, `\cp@nocalc`, `\cp@reviewcolor`, `\cp@chapterimage`, `\cp@fontsize`, `\ifcp@op@useimage`, `\ifcp@shortmarks`.
- **Macro nội bộ:** `\cp@setupunicodefonts`, `\cp@ScaleSize`, `\cp@applyfontsize`, `\cp@applypagegeometry`, `\cp@PlaceFooterTabOdd`, `\cp@PlaceFooterTabEven`, `\cp@setmarks`, `\cp@op@*`, `\cp@section@*`, `\cp@warningmark`, `\cp@callout@*`, `\cp@ex@*`, `\cp@AnnotBox`, `\cp@exrow`, `\cp@mh@width`, `\cp@ifnocalc`, `\cp@currentbadgecolor`, `\cp@badgeitem`, `\cp@rv@tilew`, `\cp@summary@*`.
- **Style `tcolorbox` nội bộ:** `cp/base`, `cp/pill-overlay`, `cp/opener-objectives`, `cp/opener-card`, `cp/knowledge-panel`, `cp/explanation-panel`, `cp/callout-palette`, `cp/callout-box`, `cp/example`, `cp/annot`, `cp/summary`.

---

## PHẦN 8: DANH MỤC CHẨN ĐOÁN, MÃ LỖI & XỬ LÝ SỰ CỐ (DIAGNOSTICS)

| Thông báo / Mã lỗi | Mức độ | File & Vị trí kích hoạt | Nguyên nhân gốc | Cách khắc phục |
| :--- | :---: | :--- | :--- | :--- |
| `Unsupported fontsize <val>` | `Error` | `pearson-cp1.sty:L33` | Truyền `fontsize=` ngoài tập `{10, 10.5, 11, 12}` (hoặc giá trị không hợp lệ). | Đặt `fontsize=10`, `10.5`, `11`, hoặc `12` (mã tự hồi về `11`). |
| `Body size <val> TeX pt; leading <lead> pt` | `Info` | `pearson-cp1.sty:L150` | Thông báo xác nhận cỡ chữ thân bài và dãn dòng đang áp dụng tại `begindocument/before`. | Thông tin kiểm chứng (không phải lỗi). |

---

## PHẦN 9: NHẬT KÝ ĐỐI SOÁT SPEC vs. CODE & BẢO TOÀN ĐỘ KHỚP (RECONCILIATION LOG)

1. **Đồng bộ thiết kế `B1`–`B6`, `C2`–`C4`:** Các token màu (`COLOR-ROLES.md`), vai trò chữ (`FONT-ROLES.md`), thang cỡ chữ `10/10.5/11/12` (`FONT-SIZE-OPTIONS.md`), hình học `SPACING-GEOMETRY.md`, phân cấp nhãn (`BADGE-ROLES.md`), `KeyPoint`/`Links` (`KNOWLEDGE-PANELS.md`) và 4 vai trò callout (`CALLOUT-ROLES.md`) khớp 100% với mã nguồn `pearson-cp1.sty`.
2. **Sai khác thực tế cần lưu ý (`Code-Is-Truth`):**
   - Tùy chọn gói `debug` (`L20`) và `nocalc` (`L22`) được khai báo trong `kvoptions` của `pearson-cp1.sty` nhưng **không có nhánh sử dụng `\ifcp@debug` hay `\ifcp@nocalc`** ở cấp gói; `nocalc` chỉ có hiệu lực khi truyền cục bộ vào `[nocalc]` của `ExerciseSet` hoặc `MixedExercise`.
   - Các lệnh tên cũ (`\cpPill`, `\cpRectBadge`, `\cpMarginBadge`) và token màu cũ (`cpBlue`, `cpLightBlue`, `cpOrange`, `cpCream`, `cpReviewOrange`) vẫn được giữ nguyên trong mã nguồn để bảo toàn tương thích ngược.

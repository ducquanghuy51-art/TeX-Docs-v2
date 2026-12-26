> ⛔ **KHÔNG ĐƯỢC DUYỆT — KHÔNG THỰC THI.** Mã của kế hoạch này đã được hoàn tác ngày 2026-11-27 (ADR-008). Tệp được giữ làm hồ sơ.

# KẾ HOẠCH NÂNG CẤP THẨM MỸ NGUYÊN TỬ (FLASH-OPTIMIZED OVERHAUL PLAN)

- **Mã kế hoạch:** `plan-003` (nối tiếp `plan-002`)
- **Ngày lập:** 2026-11-23
- **Tài liệu thẩm định nguồn:** `reviews/rev-003_2026-11-23_pearson-physics-aesthetic-design-audit.md`
- **Mô hình thực thi mục tiêu:** Gemini Flash / Claude Haiku (thực thi tuần tự từng Pha, mỗi tác vụ sửa đúng 1 khối lệnh cô lập)

---

## RÀNG BUỘC BẤT BIẾN CHỐNG GÃY CODE (INVARIANT GUARDRAILS)

Mô hình thực thi **TUYỆT ĐỐI KHÔNG ĐƯỢC** vi phạm 6 bất biến sau:

1. **Giữ nguyên 100% tên tệp và thứ tự nạp gói:** `pearson_physics_tokens.sty` $\rightarrow$ `pearson_physics_components.sty` / `pearson_physics_vectors.sty` $\rightarrow$ `pearson_physics_pages.sty`.
2. **Giữ nguyên 100% tên macro công khai và chữ ký tham số (argument signature):** Không thêm tham số bắt buộc mới vào `\CautionBox{2}`, `\StrategyBox[1]{6}`, `\WorkedExample{6}[1]`, `\TestYourUnderstanding{2}`, `AcademicZebraTable{2}`, `\ZebraRow{2}`, `\ZebraTableNote{1}`, `\FrontiersSidebar{5}`, `\ChapterOpenerKit{5}`, `\SectionHead{2}`, `DetailedContents{1}`, `\TOCRow{3}`, `\TOCPart{1}`, `\TOCChapter{3}`, `\TOCSection{3}`, `ChapterSummary{1}`, `\SummaryRow{2}`, `\KeyTermsBlock{2}`, `ProblemsGrid[1]`, `\ProblemItem{2}`, `\ProblemsTitle{1}`, `\PGRow{2}`, `\cancelunit{1}`, `\FigIn{1}`, `\FigNumber{1}`.
3. **Giữ nguyên bề rộng vùng văn bản `\textwidth`:** Tổng `inner + outer` phải luôn giữ bằng `100pt` (`48pt + 52pt`) trên khổ `210mm` để `\PGFullW` $\approx$ `174.86mm`, đảm bảo không vỡ các tệp hình TikZ rộng `174mm` và `54mm` hiện có.
4. **Giữ nguyên 100% tên token màu và style TikZ cũ:** Chỉ cập nhật giá trị HEX hoặc thuộc tính vẽ bên trong; không xóa hay đổi tên bất kỳ `\definecolor` hay `\tikzset` key nào.
5. **Không sửa tệp demo trong quá trình nâng cấp `.sty`** (chỉ chạy biên dịch kiểm thử trên tệp demo có sẵn trong `demos/`).
6. **Xóa tệp trùng lặp nếu có quyền:** Đảm bảo chỉ sửa `pearson_physics_components.sty`, không sửa nhầm `pearson_physics_components (1).sty`.

---

## PHASE 1: NỀN TẢNG KIỂU CHỮ, LƯỚI TRANG, MÀU SẮC & RUNNING HEADER (`pearson_physics_tokens.sty`)

### - [x] Task 1.1: Cân bằng Font Unicode (`Scale=MatchLowercase`), bật `microtype` & chuẩn hóa Tracking
- **Tệp đích & Điểm neo:** `pearson_physics_tokens.sty`, dòng 16 (`\RequirePackage{setspace}`) và dòng 24–49 (khối `\ifPDFTeX ... \else ... \fi`).
- **Thông số thiết kế:** Bỏ gói thừa `setspace`; bật `microtype` có phân nhánh an toàn cho cả `LuaTeX` (`expansion=true`) và `XeTeX` (`expansion=false`); thêm `Scale=MatchLowercase` cho `SourceSansPro`; nâng `\PTTrack` từ `30` lên `60/1000 em` (`LetterSpace=6.0`).
- **Đoạn mã thay thế hoàn chỉnh (thay toàn bộ dòng 16 và dòng 24–49):**
  1. Xóa dòng 16 (`\RequirePackage{setspace}`).
  2. Thay dòng 24–49 bằng:

```latex
\ifPDFTeX
  \RequirePackage[T1]{fontenc}
  \RequirePackage[utf8]{inputenc}
  \RequirePackage{mathptmx}
  \RequirePackage[scaled=0.92]{helvet}
  \RequirePackage{microtype}
  \newcommand{\PTTrack}[1]{\textls[60]{#1}}
  \newcommand{\PTEngineFonts}{pdfTeX fallback: Times + Helvetica}
\else
  \RequirePackage{fontspec}
  \RequirePackage{unicode-math}
  \ifLuaTeX
    \RequirePackage[protrusion=true,expansion=true]{microtype}
  \else
    \RequirePackage[protrusion=true,expansion=false]{microtype}
  \fi
  \setmainfont{EBGaramond-Regular.otf}[
    Scale          = 1.1,
    BoldFont       = EBGaramond-Bold.otf,
    ItalicFont     = EBGaramond-Italic.otf,
    BoldItalicFont = EBGaramond-BoldItalic.otf,
    Ligatures      = TeX]
  \setsansfont{SourceSansPro-Regular.otf}[
    Scale          = MatchLowercase,
    BoldFont       = SourceSansPro-Bold.otf,
    ItalicFont     = SourceSansPro-RegularIt.otf,
    BoldItalicFont = SourceSansPro-BoldIt.otf,
    Ligatures      = TeX]
  \setmathfont{LibertinusMath-Regular.otf}
  \newcommand{\PTTrack}[1]{{\addfontfeature{LetterSpace=6.0}#1}}
  \newcommand{\PTEngineFonts}{Unicode: EB Garamond + Source Sans Pro + Libertinus Math}
\fi
```

### - [x] Task 1.2: Khóa `geometry` dọc theo lưới `4.5pt` & thêm kiểm soát Widow/Orphan + `\PGRow`
- **Tệp đích & Điểm neo:** `pearson_physics_tokens.sty`, dòng 61–77 (khối `\geometry`), dòng 130–135 (`\AtBeginDocument`), và dòng 165–179 (`\PGRow`).
- **Thông số thiết kế:** Giữ nguyên `inner=48pt`, `outer=52pt`; đổi `top=40.5pt`, `bottom=45pt`, `headheight=13.5pt`, `headsep=13.5pt`, `footskip=22.5pt` (tất cả là bội của `4.5pt`). Trong `\AtBeginDocument`, khóa `\clubpenalty=10000`, `\widowpenalty=10000`, `\displaywidowpenalty=10000`, `\parindent=13.5pt`, `\parskip=0pt`. Trong `\PGRow`, khôi phục `\setlength{\parindent}{13.5pt}\setlength{\parskip}{3pt}` cho cột nội dung chính để các đoạn văn không dính bết.
- **Đoạn mã thay thế hoàn chỉnh:**
  1. Thay dòng 61–77 bằng:

```latex
\newcommand{\PTMarginTop}{40.5pt}
\newcommand{\PTMarginBottom}{45pt}
\newcommand{\PTMarginInner}{48pt}
\newcommand{\PTMarginOuter}{52pt}
\geometry{
  paperwidth=210mm,
  paperheight=275mm,
  top=\PTMarginTop,
  bottom=\PTMarginBottom,
  inner=\PTMarginInner,
  outer=\PTMarginOuter,
  twoside,
  includehead,
  includefoot,
  headheight=13.5pt,
  headsep=13.5pt,
  footskip=22.5pt
}
```

  2. Thay dòng 130–135 bằng:

```latex
\AtBeginDocument{%
  \normalfont\PTFontSerif
  \color{PTInk}%
  \PTSetSize{\PTBase}{13.5pt}%
  \setlength{\parindent}{13.5pt}%
  \setlength{\parskip}{0pt}%
  \clubpenalty=10000
  \widowpenalty=10000
  \displaywidowpenalty=10000
  \brokenpenalty=4991
  \raggedbottom
}
```

  3. Thay dòng 165–179 bằng:

```latex
\newcommand{\PGRow}[2]{%
  \par
  \checkoddpage
  \noindent
  \ifoddpage
    \begin{minipage}[t]{\PGMainW}%
      \setlength{\parindent}{13.5pt}\setlength{\parskip}{3pt}#1%
    \end{minipage}%
    \hspace*{\PGGutterW}%
    \begin{minipage}[t]{\PGMarginW}%
      \setlength{\parindent}{0pt}\setlength{\parskip}{4.5pt}#2%
    \end{minipage}%
  \else
    \begin{minipage}[t]{\PGMarginW}%
      \setlength{\parindent}{0pt}\setlength{\parskip}{4.5pt}#2%
    \end{minipage}%
    \hspace*{\PGGutterW}%
    \begin{minipage}[t]{\PGMainW}%
      \setlength{\parindent}{13.5pt}\setlength{\parskip}{3pt}#1%
    \end{minipage}%
  \fi
  \par\addvspace{6pt}%
}
```

### - [x] Task 1.3: Tinh chỉnh sắc độ Bảng màu Biên tập & thêm token cỡ tiểu mục
- **Tệp đích & Điểm neo:** `pearson_physics_tokens.sty`, dòng 82–102 (khối `\definecolor`) và dòng 115–117 (thêm token `\PTSizeSubhead`).
- **Thông số thiết kế:** Hạ độ gắt vàng của `PTSummaryCream` $\rightarrow$ `#FAF6E6`; làm dịu `PTIceCyan` $\rightarrow$ `#EEF6F9`, `PTCautionBg` $\rightarrow$ `#FCF4F2`; làm sâu `PTInk` $\rightarrow$ `#14171A`; tăng tách khối `PTHeroGrey` $\rightarrow$ `#E4E9EE`; thêm token `\PTSizeSubhead` (`11.2pt`) và `\PTLeadSubhead` (`13.5pt`).
- **Đoạn mã thay thế hoàn chỉnh (thay dòng 82–102):**

```latex
\definecolor{PTSummaryCream}{HTML}{FAF6E6} % Nền Summary & Key Terms (kem giấy xuất bản dịu)
\definecolor{PTNavy}{HTML}{0F3D5E}         % Xanh chủ đạo (Pearson Navy)
\definecolor{PTSlateBlue}{HTML}{1B5E80}    % Thanh tiêu đề hộp
\definecolor{PTIceCyan}{HTML}{EEF6F9}      % Nền hộp chiến lược / kiểm tra
\definecolor{PTBoxBorder}{HTML}{94BACB}    % Viền hộp xanh dịu
\definecolor{PTFrontierBg}{HTML}{F0F4F7}   % Nền Frontiers of Research
\definecolor{PTZebraEven}{HTML}{F7FBFC}    % Nền hàng chẵn bảng
\definecolor{PTVermilion}{HTML}{E03C1F}    % Đỏ cam nhấn (vạch, nét, vectơ, chữ rất lớn)
\definecolor{PTVermilionText}{HTML}{C8321A}% Đỏ cam cho chữ nhỏ (<=10pt, WCAG >= 4.5:1)
\definecolor{PTCautionBg}{HTML}{FCF4F2}    % Nền hộp Caution dịu
\definecolor{PTMagenta}{HTML}{C81E78}      % Hồng nhấn chữ số có nghĩa (Summary)
\definecolor{PTVecBase}{HTML}{7F520F}      % Vectơ cơ sở A
\definecolor{PTVecAux}{HTML}{0077B6}       % Vectơ phụ D, E, -B
\colorlet{PTVecResult}{PTVermilion}        % Vectơ kết quả R, C
\definecolor{PTVecOrange}{HTML}{DB7B26}    % Vectơ cam phụ B
\definecolor{PTInk}{HTML}{14171A}          % Màu chữ chính (than đậm sắc nét)
\definecolor{PTInkMuted}{HTML}{475569}     % Màu chữ phụ / header
\definecolor{PTRule}{HTML}{B8C2CC}         % Đường kẻ mảnh
\definecolor{PTRuleLight}{HTML}{CBD5E1}    % Đường kẻ mảnh nhạt
\definecolor{PTRuleSummary}{HTML}{C9BFA4}  % Kẻ hàng Summary
\definecolor{PTHeroGrey}{HTML}{E4E9EE}     % Khối số chương tách khối rõ trên ảnh sáng
```

  Và chèn ngay sau dòng 117 (`\newcommand{\PTLeadGroup}{13.5pt}`):

```latex
\newcommand{\PTSizeSubhead}{11.2pt}      % tiểu mục trong bài (Idealised Models, Time, Length)
\newcommand{\PTLeadSubhead}{13.5pt}
```

### - [x] Task 1.4: Chuẩn hóa Running Header neo mép ngoài kiểu Pearson & hỗ trợ cấu hình Copyright
- **Tệp đích & Điểm neo:** `pearson_physics_tokens.sty`, dòng 199–219.
- **Thông số thiết kế:** Thêm khoảng hở `3pt` dưới baseline trước đường kẻ `headrule` (`0.5pt`); neo `[Số trang Bold] + 10pt + [leftmark]` tại `[LE]` (mép ngoài trang chẵn) và `[rightmark] + 10pt + [Số trang Bold]` tại `[RO]` (mép ngoài trang lẻ); thêm `\PTSetCopyright{...}` mà vẫn giữ nguyên giá trị mặc định của `\PTCopyrightLine`.
- **Đoạn mã thay thế hoàn chỉnh (thay dòng 199–219):**

```latex
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0.5pt}
\renewcommand{\headrule}{\vspace{3pt}{\color{PTRule}\hrule height \headrulewidth width \headwidth}\vspace{-3pt}}
\renewcommand{\footrulewidth}{0pt}

\fancyhead[LE]{%
  {\PTSetSize{9.5pt}{11pt}\PTFontSans\bfseries\color{PTInk}\thepage}%
  \hspace{10pt}%
  {\PTSetSize{\PTSizeRunningHead}{11pt}\PTFontSans\color{PTInkMuted}\nouppercase{\leftmark}}%
}
\fancyhead[RO]{%
  {\PTSetSize{\PTSizeRunningHead}{11pt}\PTFontSans\color{PTInkMuted}\nouppercase{\rightmark}}%
  \hspace{10pt}%
  {\PTSetSize{9.5pt}{11pt}\PTFontSans\bfseries\color{PTInk}\thepage}%
}

\newcommand{\PTCopyrightText}{Copyright \copyright\ 2026 Pearson Education. All rights reserved.}
\newcommand{\PTSetCopyright}[1]{\renewcommand{\PTCopyrightText}{#1}}
\newcommand{\PTCopyrightLine}{%
  \PTSetSize{\PTSizeCopyright}{9pt}\PTFontSans\color{PTInkMuted}\PTCopyrightText%
}
\fancyfoot[C]{\PTCopyrightLine}
```

### Cổng Kiểm thử Biên dịch — Phase 1 Gate
- **Lệnh kiểm thử:** Chạy `xelatex -interaction=nonstopmode <demo_file>.tex` 2 lượt liên tiếp.
- **Thước đo vượt qua:**
  - `0` lỗi biên dịch (`Fatal error` / `Undefined control sequence`).
  - Không có cảnh báo `Package fancyhdr Warning: \headheight is too small`.
  - Xác nhận `\textwidth` không đổi (`~174.86mm`), chữ Sans và Serif có chiều cao thân (`x-height`) hài hòa, đường kẻ đầu trang không chạm chân chữ `g`/`p`/`y`.

---

## PHASE 2: NÂNG CẤP HỆ THỐNG HỘP SƯ PHẠM & BẢNG BIỂU (`pearson_physics_components.sty` — Phần 1)

### - [x] Task 2.1: Khử Double-Skip & nâng cấp thẩm mỹ `CautionBox` (Thanh nhấn trái `2.5pt` chịu in trắng đen)
- **Tệp đích & Điểm neo:** `pearson_physics_components.sty`, dòng 22–51 (`\PCLabel`, `\PCCalloutGap`, `PCCautionFrame`, `\CautionBox`).
- **Thông số thiết kế:** Giảm cảm giác nặng nề của 2 vạch đỏ `1.5pt` thành thanh nhấn trái `2.5pt` `PTVermilion` + đường mảnh trên/dưới `0.5pt` (`PTVermilion!45!white`); đặt `before skip=\PCCalloutGap, after skip=\PCCalloutGap` trực tiếp trong `tcolorbox` và xóa `\vspace{\PCCalloutGap}` thừa ở wrapper; dùng `width=\linewidth` để không bao giờ tràn cột.
- **Đoạn mã thay thế hoàn chỉnh (thay dòng 22–51):**

```latex
% Uppercase sans-serif label. Usage: \PCLabel[colour]{size}{text}
\NewDocumentCommand{\PCLabel}{O{PTVermilionText} m m}{%
  {\PTSetSize{#2}{\dimexpr#2+2.5pt\relax}\PTFontSans\bfseries\color{#1}\PTTrack{\MakeUppercase{#3}}}%
}

% Vertical gap around inline callouts (3 x \PTGrid = 13.5pt)
\newlength{\PCCalloutGap}
\setlength{\PCCalloutGap}{13.5pt}

% =============================================================================
% 2.1  CautionBox — refined editorial left accent rail (2.5pt) + hairlines
%      Usage: \CautionBox{Heading}{Body}
% =============================================================================
\newtcolorbox{PCCautionFrame}{
  enhanced, breakable, frame hidden, arc=0pt,
  colback=PTCautionBg,
  borderline west={2.5pt}{0pt}{PTVermilion},
  borderline north={0.5pt}{0pt}{PTVermilion!45!white},
  borderline south={0.5pt}{0pt}{PTVermilion!45!white},
  left=10pt, right=10pt, top=9pt, bottom=9pt,
  boxsep=0pt, width=\linewidth,
  before skip=\PCCalloutGap, after skip=\PCCalloutGap,
  before upper={\setlength{\parindent}{0pt}\setlength{\parskip}{3pt}}
}
\newcommand{\CautionBox}[2]{%
  \begin{PCCautionFrame}
    \PCLabel[PTVermilionText]{\PTSizeBoxTitle}{CAUTION}\hspace{6pt}%
    {\PTSetSize{\PTSizeBoxTitle}{12pt}\PTFontSans\bfseries\color{PTInk}#1}\par\vspace{4.5pt}%
    {\PTSetSize{\PTSizeBoxBody}{12.5pt}\PTFontSerif\color{PTInk}#2}%
  \end{PCCautionFrame}%
}
```

### - [x] Task 2.2: Sửa mã chết `boxed title style`, khử double-skip & đồng bộ `\parskip` 2 cột trong `StrategyBox`
- **Tệp đích & Điểm neo:** `pearson_physics_components.sty`, dòng 58–92 (`PCStrategyFrame`, `\PCStep`, `\StrategyBox`).
- **Thông số thiết kế:** Thay `boxed title style` (mã chết) bằng các khóa native `toptitle=5pt, bottomtitle=5pt, lefttitle=10pt, righttitle=10pt`; hạ `boxrule=0.5pt` tinh tế hơn; gán `before skip=\PCCalloutGap, after skip=\PCCalloutGap` trực tiếp; bổ sung `\setlength{\parskip}{4.5pt}` vào cả 2 `minipage` ở chế độ 2 cột.
- **Đoạn mã thay thế hoàn chỉnh (thay dòng 58–92):**

```latex
\newtcolorbox{PCStrategyFrame}[1]{
  enhanced, breakable, arc=0pt, boxrule=0.5pt,
  colframe=PTBoxBorder, colback=PTIceCyan,
  coltitle=white, colbacktitle=PTSlateBlue,
  title={\PTSetSize{\PTSizeBoxTitle}{12pt}\PTFontSans\bfseries\color{white}#1},
  toptitle=5pt, bottomtitle=5pt, lefttitle=10pt, righttitle=10pt,
  left=10pt, right=10pt, top=9pt, bottom=9pt,
  boxsep=0pt, width=\PCStrategyW,
  before skip=\PCCalloutGap, after skip=\PCCalloutGap,
  before upper={\setlength{\parindent}{0pt}\setlength{\parskip}{4.5pt}}
}
\newlength{\PCStrategyW}
\newcommand{\PCStep}[2]{{\PCLabel{\PTSizeBoxBody}{#1}}\ #2\par}
\NewDocumentCommand{\StrategyBox}{O{1} m m m m m m}{%
  \ifnum#1=2
    \setlength{\PCStrategyW}{\PGFullW}%
    \begin{PCStrategyFrame}{Problem-Solving Strategy #2\quad\textnormal{#3}}
      \noindent
      \begin{minipage}[t]{0.485\linewidth}
        \setlength{\parindent}{0pt}\setlength{\parskip}{4.5pt}%
        \PTSetSize{\PTSizeBoxBody}{12.5pt}\PTFontSerif\color{PTInk}%
        \PCStep{IDENTIFY}{#4}\PCStep{SET UP}{#5}%
      \end{minipage}\hspace*{0.03\linewidth}%
      \begin{minipage}[t]{0.485\linewidth}
        \setlength{\parindent}{0pt}\setlength{\parskip}{4.5pt}%
        \PTSetSize{\PTSizeBoxBody}{12.5pt}\PTFontSerif\color{PTInk}%
        \PCStep{EXECUTE}{#6}\PCStep{EVALUATE}{#7}%
      \end{minipage}%
    \end{PCStrategyFrame}%
  \else
    \setlength{\PCStrategyW}{\linewidth}%
    \begin{PCStrategyFrame}{Problem-Solving Strategy #2\quad\textnormal{#3}}
      \PTSetSize{\PTSizeBoxBody}{12.5pt}\PTFontSerif\color{PTInk}%
      \PCStep{IDENTIFY}{#4}\PCStep{SET UP}{#5}\PCStep{EXECUTE}{#6}\PCStep{EVALUATE}{#7}%
    \end{PCStrategyFrame}%
  \fi
}
```

### - [x] Task 2.3: Sửa phân cấp `WorkedExample` (`12.5pt`), badge `(MP)`, `\nobreak` & `\cancelunit` góc-tới-góc
- **Tệp đích & Điểm neo:** `pearson_physics_components.sty`, dòng 99–129 (`\cancelunit`, `\WorkedExample`).
- **Thông số thiết kế:** `\cancelunit` vẽ từ `(t.south west)` tới `(t.north east)` nên cắt chéo chuẩn mọi độ dài đơn vị; hạ tiêu đề `Example #1` xuống `\PTSizeGroup` (`12.5pt`) để dưới cấp `Section` (`15.5pt`); tạo huy hiệu `(MP)` dạng viên thuốc mảnh; khóa `\nobreak` sau đường kẻ và hàng tiêu đề; bổ sung `\setlength{\parskip}{4.5pt}` ở cột lời giải và đường kẻ dọc mảnh `0.4pt` ngăn giữa đề bài và lời giải; tạo kiểu `Continued $\rightarrow$` nghiêng.
- **Đoạn mã thay thế hoàn chỉnh (thay dòng 99–129):**

```latex
\newcommand{\cancelunit}[1]{%
  \tikz[baseline=(t.base)]{%
    \node[inner sep=0.6pt] (t) {#1};
    \draw[PTVermilion, line width=0.6pt, line cap=round]
      ($(t.south west)+(-0.8pt,-0.4pt)$) -- ($(t.north east)+(0.8pt,0.4pt)$);
  }%
}
\newcommand{\PCMPBadge}{%
  \tikz[baseline=(b.base)]{%
    \node[draw=PTNavy, line width=0.5pt, rounded corners=4pt,
          inner xsep=3.5pt, inner ysep=1.2pt,
          font=\PTSetSize{7.5pt}{9pt}\PTFontSans\bfseries, text=PTNavy] (b) {MP};
  }%
}
\NewDocumentCommand{\WorkedExample}{m m m m m m O{}}{%
  \par\addvspace{\PCCalloutGap}\noindent
  {\color{PTNavy}\rule{\PGFullW}{1.2pt}}\par\nobreak\vspace{4.5pt}\nobreak
  \noindent
  \begin{minipage}{\PGFullW}
    {\PTSetSize{\PTSizeGroup}{\PTLeadGroup}\PTFontSans\bfseries\color{PTNavy}Example #1}\hspace{8pt}%
    {\PTSetSize{\PTSizeGroup}{\PTLeadGroup}\PTFontSans\bfseries\color{PTInk}#2}\hfill
    \PCMPBadge
  \end{minipage}\par\nobreak\vspace{6pt}\nobreak
  \noindent
  \begin{minipage}[t]{0.475\PGFullW}
    \setlength{\parindent}{0pt}\setlength{\parskip}{4.5pt}%
    \PTSetSize{\PTSizeBoxBody}{12.5pt}\PTFontSerif\color{PTInk}#3%
  \end{minipage}%
  \hspace*{0.025\PGFullW}%
  {\color{PTRuleLight}\vrule width 0.4pt}%
  \hspace*{0.024\PGFullW}%
  \begin{minipage}[t]{0.475\PGFullW}
    \setlength{\parindent}{0pt}\setlength{\parskip}{4.5pt}%
    \PTSetSize{\PTSizeBoxBody}{12.5pt}\PTFontSerif\color{PTInk}%
    {\PCLabel[PTNavy]{\PTSizeBoxBody}{Solution}}\par
    \PCStep{IDENTIFY AND SET UP:}{#4}%
    \PCStep{EXECUTE:}{#5}%
    \PCStep{EVALUATE:}{#6}%
  \end{minipage}\par\nobreak\vspace{6pt}\nobreak
  \noindent
  \IfBlankTF{#7}{{\color{PTNavy}\rule{\PGFullW}{0.6pt}}}{%
    \hfill{\PTSetSize{\PTSizeCaption}{10.5pt}\PTFontSans\bfseries\itshape\color{PTVermilionText}Continued $\rightarrow$}}%
  \par\addvspace{\PCCalloutGap}%
}
```

### - [x] Task 2.4: Tăng độ bền in trắng đen cho `TestYourUnderstanding` & khử double-skip
- **Tệp đích & Điểm neo:** `pearson_physics_components.sty`, dòng 136–154 (`PCTYUFrame`, `\TestYourUnderstanding`).
- **Thông số thiết kế:** Thêm thanh nhấn trái `2.5pt` màu `PTNavy`, hạ đường kẻ trên/dưới xuống `0.5pt` `PTBoxBorder`, đưa `before skip`/`after skip` trực tiếp vào `PCTYUFrame`.
- **Đoạn mã thay thế hoàn chỉnh (thay dòng 136–154):**

```latex
\newtcolorbox{PCTYUFrame}{
  enhanced, breakable, frame hidden, arc=0pt,
  colback=PTIceCyan,
  borderline west={2.5pt}{0pt}{PTNavy},
  borderline north={0.5pt}{0pt}{PTBoxBorder},
  borderline south={0.5pt}{0pt}{PTBoxBorder},
  left=10pt, right=10pt, top=9pt, bottom=9pt,
  boxsep=0pt, width=\PGFullW,
  before skip=\PCCalloutGap, after skip=\PCCalloutGap,
  before upper={\setlength{\parindent}{0pt}\setlength{\parskip}{4.5pt}}
}
\newcommand{\TestYourUnderstanding}[2]{%
  \begin{PCTYUFrame}
    {\PTSetSize{\PTSizeBoxTitle}{12pt}\PTFontSans\bfseries\color{PTNavy}Test Your Understanding of Section #1}\par
    {\PTSetSize{\PTSizeBoxBody}{12.5pt}\PTFontSerif\color{PTInk}#2}%
  \end{PCTYUFrame}%
}
```

### - [x] Task 2.5: Sửa triệt để đệm đa dòng & đổi chữ Sans cho `AcademicZebraTable`
- **Tệp đích & Điểm neo:** `pearson_physics_components.sty`, dòng 166–189 (`AcademicZebraTable`, `\ZebraRow`, `\ZebraTableNote`).
- **Thông số thiết kế:** Dùng `>{\raggedright\arraybackslash\rule{0pt}{12.5pt}}p{...}<{\unskip\rule[-6pt]{0pt}{0pt}}` để tạo đệm trên (`12.5pt`) ở dòng đầu VÀ đệm dưới (`6pt`) ở **dòng cuối** của mọi ô nhiều dòng mà không gây hở trắng với `\rowcolor`; chuyển chữ dữ liệu trong bảng sang `\PTFontSans` (`8.6pt / 11.5pt`); tính bề rộng theo `\linewidth`.
- **Đoạn mã thay thế hoàn chỉnh (thay dòng 166–189):**

```latex
\newcounter{PCZebra}
\newlength{\PCTableW}
\newenvironment{AcademicZebraTable}[2]{%
  \par\addvspace{\PCCalloutGap}\setcounter{PCZebra}{0}\gdef\PCZebraNote{}%
  \setlength{\PCTableW}{\linewidth}%
  \setlength{\tabcolsep}{7pt}\renewcommand{\arraystretch}{1}%
  \noindent\begin{tabular}{%
    >{\raggedright\arraybackslash\rule{0pt}{13pt}}p{\dimexpr0.32\PCTableW-14pt\relax}<{\unskip\rule[-6pt]{0pt}{0pt}}%
    >{\raggedright\arraybackslash\rule{0pt}{13pt}}p{\dimexpr0.68\PCTableW-14pt\relax}<{\unskip\rule[-6pt]{0pt}{0pt}}%
  }%
    \rowcolor{PTSlateBlue}%
    {\PTSetSize{\PTSizeTableHead}{11pt}\PTFontSans\bfseries\color{white}#1} &
    {\PTSetSize{\PTSizeTableHead}{11pt}\PTFontSans\bfseries\color{white}#2} \tabularnewline%
}{%
  \noalign{{\color{PTSlateBlue}\hrule height 1pt}}%
  \end{tabular}\par
  \ifx\PCZebraNote\empty\else
    \par\nobreak\vspace{4.5pt}\noindent
    \begin{minipage}{\PCTableW}\PTSetSize{\PTSizeNote}{11pt}\PTFontSans\color{PTInkMuted}\PCZebraNote\end{minipage}\par
  \fi
  \addvspace{\PCCalloutGap}%
}
\newcommand{\ZebraRow}[2]{%
  \noalign{\stepcounter{PCZebra}{\color{PTBoxBorder}\hrule height 0.5pt}}%
  \ifodd\value{PCZebra}\rowcolor{PTIceCyan}\else\rowcolor{PTZebraEven}\fi
  {\PTSetSize{8.6pt}{11.5pt}\PTFontSans\color{PTInk}#1} &
  {\PTSetSize{8.6pt}{11.5pt}\PTFontSans\color{PTInk}#2} \tabularnewline%
}
\newcommand{\ZebraTableNote}[1]{\noalign{\gdef\PCZebraNote{#1}}}
```

### Cổng Kiểm thử Biên dịch — Phase 2 Gate
- **Lệnh kiểm thử:** `xelatex -interaction=nonstopmode <demo_file>.tex` (2 lượt).
- **Thước đo vượt qua:**
  - `0` lỗi biên dịch; kiểm tra log không phát sinh `Overfull \hbox` mới tại các hộp `CautionBox`, `StrategyBox`, `WorkedExample`, `AcademicZebraTable`.
  - Mở PDF kiểm tra trực quan: (a) Ô nhiều dòng trong `AcademicZebraTable` có khoảng thở dưới đều đặn trên đường kẻ `0.5pt`; (b) Thanh tiêu đề `StrategyBox` có đệm trên/dưới `5pt` thoáng; (c) `Example 1.1` nhỏ hơn tiêu đề mục `1.4` một cấp rõ rệt; (d) `\cancelunit` cắt chéo trọn vẹn các đơn vị nhiều ký tự.

---

## PHASE 3: SIDEBAR NGHIÊN CỨU & TRANG MỞ ĐẦU CHƯƠNG (`pearson_physics_components.sty` — Phần 2)

### - [x] Task 3.1: Sửa mã chết tiêu đề & chống tràn tên tác giả trong `FrontiersSidebar`
- **Tệp đích & Điểm neo:** `pearson_physics_components.sty`, dòng 197–227 (`PCFrontierFrame`, `\FrontiersSidebar`).
- **Thông số thiết kế:** Thay `boxed title style` bằng `toptitle=5pt, bottomtitle=5pt, lefttitle=9pt, righttitle=9pt`; giảm `boxrule=0.5pt` (`PTRule`); thu tỷ lệ ảnh còn `0.34\linewidth` và mở rộng khung tên lên `0.62\linewidth` với cỡ chữ `9.2pt` bold (`11pt` leading) để tránh vỡ từ trong cột `54mm`; khung placeholder ảnh có viền nét mảnh `0.5pt` và nền sáng thay vì mảng xám đặc.
- **Đoạn mã thay thế hoàn chỉnh (thay dòng 197–227):**

```latex
\newtcolorbox{PCFrontierFrame}[1]{
  enhanced, breakable, arc=0pt, boxrule=0.5pt,
  colframe=PTNavy!55!white, colback=PTFrontierBg,
  coltitle=white, colbacktitle=PTNavy,
  title={\PTSetSize{\PTSizeCaption}{11pt}\PTFontSans\bfseries\PTTrack{\MakeUppercase{#1}}},
  toptitle=5pt, bottomtitle=5pt, lefttitle=9pt, righttitle=9pt,
  left=9pt, right=9pt, top=9pt, bottom=9pt,
  boxsep=0pt, width=\linewidth,
  before skip=0pt, after skip=\PCCalloutGap,
  before upper={\setlength{\parindent}{0pt}\setlength{\parskip}{4pt}}
}
\newcommand{\FrontiersSidebar}[5]{%
  \begin{PCFrontierFrame}{#1}
    \noindent
    \begin{minipage}[t]{0.34\linewidth}%
      \vspace{0pt}%
      \IfFileExists{#4}{%
        \includegraphics[width=\linewidth,height=\dimexpr\linewidth*4/3\relax,keepaspectratio]{#4}%
      }{%
        \tikz\draw[fill=PTRuleLight!45!white, draw=PTRule, line width=0.4pt]
          (0,0) rectangle (\linewidth,\dimexpr\linewidth*4/3\relax);%
      }%
    \end{minipage}\hspace*{0.04\linewidth}%
    \begin{minipage}[t]{0.62\linewidth}\vspace{0pt}\raggedright
      {\PTSetSize{9.2pt}{11pt}\PTFontSans\bfseries\color{PTNavy}\MakeUppercase{#2}}\par\vspace{3pt}%
      {\PTSetSize{8.2pt}{10.5pt}\PTFontSans\itshape\color{PTInkMuted}#3}%
    \end{minipage}\par\vspace{6pt}%
    {\color{PTNavy!45!white}\rule{\linewidth}{0.5pt}}\par\vspace{5pt}%
    {\PTSetSize{\PTSizeCaption}{11pt}\PTFontSans\color{PTInk}\raggedright #5}%
  \end{PCFrontierFrame}%
}
```

### - [x] Task 3.2: Cân bằng quang học `ChapterOpenerKit`, dọn biến chết & chuẩn hóa Sans-serif cho Sidebar
- **Tệp đích & Điểm neo:** `pearson_physics_components.sty`, dòng 236–322 (toàn bộ mục `2.7 ChapterOpenerKit`).
- **Thông số thiết kế:** Xóa 5 biến chiều dài thừa (`\PCHeroW`, `\PCArcY`, `\PCCenY`, `\PCCenXOdd`, `\PCCenXEven`); bỏ viền ngoài `draw=PTBoxBorder` trên mảng xám `PTHeroGrey` (chỉ đổ nền sạch sắc nét); dịch quang học chữ số chương `70pt` lệch `+8pt` ra mép ngoài và `+7pt` lên trên để cân bằng với cung khoét `R=110pt`; sửa `ChapterOpenerSidebar` dùng cấu trúc treo `?` sạch và danh sách `LEARNING GOALS` bằng `\PTFontSans` `8.8pt / 11.5pt`; bổ sung lệnh tiện ích `\ChapterOpenerTitle{...}` (không đụng chữ ký 5 tham số của `\ChapterOpenerKit`).
- **Đoạn mã thay thế hoàn chỉnh (thay dòng 236–322):**

```latex
\newlength{\PCHeroH}
\setlength{\PCHeroH}{0.42\paperheight}
\newlength{\PCTabW}
\setlength{\PCTabW}{125pt}
\newlength{\PCTabH}
\setlength{\PCTabH}{150pt}
\newlength{\PCTabR}
\setlength{\PCTabR}{110pt}
\newlength{\PCTabX}
\newlength{\PCTabY}

\renewcommand{\LettrineFontHook}{\color{PTVermilion}\PTFontSerif\fontseries{m}\selectfont}
\renewcommand{\LettrineTextFont}{\relax}
\setcounter{DefaultLines}{3}
\setlength{\DefaultFindent}{4pt}
\setlength{\DefaultNindent}{0pt}
\ifPDFTeX
  \renewcommand{\DefaultLoversize}{0}
\else
  \renewcommand{\DefaultLoversize}{0.0547}
\fi

% Optional helper for chapter title inside intro column without altering \ChapterOpenerKit signature
\newcommand{\ChapterOpenerTitle}[1]{%
  {\PTSetSize{\PTSizeChapterTitle}{\PTLeadChapterTitle}\PTFontSans\bfseries\color{PTInk}\raggedright\MakeUppercase{#1}\par}%
  \vspace{12pt}%
}

\newcommand{\ChapterOpenerSidebar}[2]{%
  \noindent
  \begin{minipage}[t]{14pt}\vspace{0pt}%
    {\PTSetSize{16pt}{16pt}\PTFontSans\bfseries\color{PTVermilionText}?}%
  \end{minipage}%
  \begin{minipage}[t]{\dimexpr\linewidth-14pt\relax}\vspace{1.5pt}\raggedright
    {\PTSetSize{\PTSizeCaption}{11pt}\PTFontSans\color{PTInk}#1}%
  \end{minipage}\par
  \vspace{6pt}{\color{PTNavy}\rule{\linewidth}{0.6pt}}\par\vspace{6pt}%
  {\PTSetSize{10.5pt}{13pt}\PTFontSans\bfseries\color{PTNavy}\PTTrack{LEARNING GOALS}}\par\vspace{5pt}%
  \renewcommand{\labelitemi}{\textcolor{PTVermilion}{\rule[0.35ex]{3.2pt}{3.2pt}}}%
  {\PTSetSize{8.8pt}{11.5pt}\PTFontSans\color{PTInk}\raggedright
  \begin{itemize}%
    \setlength{\leftmargin}{10pt}\setlength{\labelwidth}{5pt}\setlength{\labelsep}{5pt}%
    \setlength{\itemsep}{3pt}\setlength{\parsep}{0pt}\setlength{\topsep}{0pt}\setlength{\rightmargin}{0pt}%
    #2
  \end{itemize}}%
}

\newcommand{\ChapterOpenerKit}[5]{%
  \par\noindent
  \setlength{\PCTabX}{\dimexpr\PGFullW-\PCTabW\relax}%
  \setlength{\PCTabY}{\dimexpr\PCHeroH-\PCTabH\relax}%
  \checkoddpage
  \begin{tikzpicture}[x=1pt,y=1pt]
    \useasboundingbox (0,0) rectangle (\PGFullW,\PCHeroH);
    \IfFileExists{#2}{%
      \node[anchor=south west,inner sep=0pt] at (0,0) {\includegraphics[width=\PGFullW,height=\PCHeroH]{#2}};%
    }{%
      \fill[PTRuleLight!60!white] (0,0) rectangle (\PGFullW,\PCHeroH);%
    }
    \ifoddpage
      \fill[PTHeroGrey]
        (\PGFullW,\PCHeroH) -- (\PCTabX,\PCHeroH)
        -- (\PCTabX,\dimexpr\PCTabY+\PCTabR\relax)
        arc[start angle=180,end angle=270,radius=\PCTabR]
        -- (\PGFullW,\PCTabY) -- cycle;
      \node[PTVermilion] at (\dimexpr\PGFullW-0.5\PCTabW+8pt\relax,\dimexpr\PCTabY+0.5\PCTabH+7pt\relax)
        {\PTSetSize{\PTSizeChapterNum}{\PTSizeChapterNum}\PTFontSerif\bfseries #1};
    \else
      \fill[PTHeroGrey]
        (0,\PCHeroH) -- (\PCTabW,\PCHeroH)
        -- (\PCTabW,\dimexpr\PCTabY+\PCTabR\relax)
        arc[start angle=0,end angle=-90,radius=\PCTabR]
        -- (0,\PCTabY) -- cycle;
      \node[PTVermilion] at (\dimexpr0.5\PCTabW-8pt\relax,\dimexpr\PCTabY+0.5\PCTabH+7pt\relax)
        {\PTSetSize{\PTSizeChapterNum}{\PTSizeChapterNum}\PTFontSerif\bfseries #1};
    \fi
  \end{tikzpicture}\par
  \vspace{\PCCalloutGap}\noindent
  \ifoddpage
    \begin{minipage}[t]{0.68\PGFullW}%
      \setlength{\parindent}{13.5pt}\setlength{\parskip}{3pt}%
      \PTSetSize{\PTBase}{13.5pt}\PTFontSerif\color{PTInk}#3%
    \end{minipage}\hspace*{0.04\PGFullW}%
    \begin{minipage}[t]{0.28\PGFullW}%
      \ChapterOpenerSidebar{#4}{#5}%
    \end{minipage}%
  \else
    \begin{minipage}[t]{0.28\PGFullW}%
      \ChapterOpenerSidebar{#4}{#5}%
    \end{minipage}\hspace*{0.04\PGFullW}%
    \begin{minipage}[t]{0.68\PGFullW}%
      \setlength{\parindent}{13.5pt}\setlength{\parskip}{3pt}%
      \PTSetSize{\PTBase}{13.5pt}\PTFontSerif\color{PTInk}#3%
    \end{minipage}%
  \fi
  \par
}
```

### Cổng Kiểm thử Biên dịch — Phase 3 Gate
- **Lệnh kiểm thử:** `xelatex -interaction=nonstopmode <demo_file>.tex` (2 lượt).
- **Thước đo vượt qua:**
  - `0` lỗi biên dịch; `FrontiersSidebar` không xuất hiện `Overfull \hbox` ở tên nhà nghiên cứu.
  - Trên PDF: Chữ số `70pt` trong `ChapterOpenerKit` cân đối quang học với cung bo `110pt`, dấu `?` thẳng hàng gọn ở cột trái của câu hỏi mở đầu, danh sách `LEARNING GOALS` dùng Sans-serif rõ nét.

---

## PHASE 4: TINH XẢO HÓA ĐỒ HỌA VECTOR (`pearson_physics_vectors.sty`)

### - [x] Task 4.1: Nâng độ tương phản hình học vectơ B&W, sửa chấm tròn `dotcallout` & cảnh báo `\FigIn`
- **Tệp đích & Điểm neo:** `pearson_physics_vectors.sty`, dòng 28–60 (toàn bộ khối `\tikzset`, `\FigIn`, `\FigNumber`).
- **Thông số thiết kế:** Hạ `vbase`/`vaux`/`vorange` về `1.65pt` và nâng `vres` lên `2.3pt` với mũi tên `7.2pt` $\times$ `5.4pt` để phân tách tức thì ngay cả khi in trắng đen; nâng `angarc` lên `4.2pt` $\times$ `2.8pt`; đổi `dotcallout` sang chấm tròn thực (`line cap=round, dash pattern=on 0pt off 2.6pt`); thêm `\PackageWarning` khi `\FigIn` phải thu nhỏ hình; bổ sung lệnh tiện ích `\FigCaption{num}{text}`.
- **Đoạn mã thay thế hoàn chỉnh (thay dòng 28–60):**

```latex
\tikzset{
  vbase/.style={-{Stealth[length=5.6pt,width=4.2pt]}, line width=1.65pt, draw=PTVecBase, line cap=butt},
  vaux/.style={-{Stealth[length=5.6pt,width=4.2pt]}, line width=1.65pt, draw=PTVecAux, line cap=butt},
  vorange/.style={-{Stealth[length=5.6pt,width=4.2pt]}, line width=1.65pt, draw=PTVecOrange, line cap=butt},
  vres/.style={-{Stealth[length=7.2pt,width=5.4pt]}, line width=2.3pt, draw=PTVecResult, line cap=butt},
  vred/.style={-{Stealth[length=5.6pt,width=4.2pt]}, line width=1.65pt, draw=PTMagenta, line cap=butt},
  vforce/.style={-{Stealth[length=5.6pt,width=4.2pt]}, line width=1.6pt, draw=PTVecAux, line cap=butt},
  % annotation styles
  leader/.style={line width=0.5pt, draw=PTInk},
  axis/.style={line width=0.5pt, draw=PTInk},
  refdash/.style={line width=0.5pt, draw=PTInk, dash pattern=on 3pt off 2pt},
  angarc/.style={line width=0.5pt, draw=PTInk, -{Stealth[length=4.2pt,width=2.8pt]}},
  dotcallout/.style={line cap=round, dash pattern=on 0pt off 2.6pt, line width=1.05pt, draw=PTVecAux, -{Stealth[length=4pt,width=2.6pt]}},
  labelsans/.style={font=\PTSetSizeTikz\PTFontSans, text=PTInk},
}

\newcommand{\PTSetSizeTikz}{\fontsize{8.5}{10.5}\selectfont}
\DeclareMathSizes{8.5}{8.5}{6.5}{5.5}

\newsavebox{\PTFigBox}
\newcommand{\FigIn}[1]{%
  \sbox{\PTFigBox}{\input{#1}}%
  \ifdim\wd\PTFigBox>\linewidth
    \PackageWarning{pearson_physics_vectors}{Figure '#1' (\the\wd\PTFigBox) exceeded \string\linewidth\space (\the\linewidth) and was scaled down}%
    \resizebox{\linewidth}{!}{\usebox{\PTFigBox}}%
  \else
    \usebox{\PTFigBox}%
  \fi
}

% Figure caption label & full caption helper
\newcommand{\FigNumber}[1]{{\PTFontSans\bfseries\color{PTNavy}Figure #1}}
\newcommand{\FigCaption}[2]{%
  {\PTSetSize{\PTSizeCaption}{11pt}\PTFontSans\color{PTInk}\raggedright
   {\bfseries\color{PTNavy}#1}\hspace{5pt}#2\par}%
}
```

### Cổng Kiểm thử Biên dịch — Phase 4 Gate
- **Lệnh kiểm thử:** `xelatex -interaction=nonstopmode <demo_file>.tex` (2 lượt) và lọc log: `grep -i "pearson_physics_vectors" <demo_file>.log`.
- **Thước đo vượt qua:**
  - `0` lỗi TikZ; rà soát mọi cảnh báo scale hình nếu có.
  - Phóng to `400%` trên PDF tại `Figure 1.8` và các sơ đồ vectơ: đường `dotcallout` là chuỗi chấm tròn mượt; vectơ kết quả `vres` nổi bật rõ rệt về cả màu sắc lẫn độ dày so với `vbase`/`vaux`.

---

## PHASE 5: CẤU TRÚC MẪU TRANG HOÀN CHỈNH (`pearson_physics_pages.sty`)

### - [x] Task 5.1: Sửa `\SectionHead` (`\noindent` + `\markright`) & bổ sung `\SubsectionHead`, `\ChapterMark`
- **Tệp đích & Điểm neo:** `pearson_physics_pages.sty`, dòng 19–25 (`\SectionHead`).
- **Thông số thiết kế:** Thêm `\noindent` chống thụt đầu dòng tiêu đề mục; tự động cập nhật `\markright{#1\quad #2}` cho Running Header trang lẻ; bổ sung `\SubsectionHead{title}` (`11.2pt` Sans Bold) và `\ChapterMark{num}{title}` để gán `\markboth` cho trang chẵn.
- **Đoạn mã thay thế hoàn chỉnh (thay dòng 19–25):**

```latex
\newcommand{\ChapterMark}[2]{%
  \markboth{CHAPTER #1\hspace{6pt}#2}{CHAPTER #1\hspace{6pt}#2}%
}
\newcommand{\SectionHead}[2]{%
  \needspace{5\baselineskip}%
  \par\addvspace{18pt}\noindent
  {\PTSetSize{\PTSizeSection}{\PTLeadSection}\PTFontSans\bfseries\color{PTNavy}#1\hspace{8pt}\color{PTInk}#2}%
  \markright{#1\hspace{6pt}#2}%
  \par\nobreak\vspace{9pt}\nobreak\noindent
}
\newcommand{\SubsectionHead}[1]{%
  \needspace{4\baselineskip}%
  \par\addvspace{13.5pt}\noindent
  {\PTSetSize{\PTSizeSubhead}{\PTLeadSubhead}\PTFontSans\bfseries\color{PTInk}#1}%
  \par\nobreak\vspace{4.5pt}\nobreak\noindent
}
```

### - [x] Task 5.2: Nâng cấp `DetailedContents` (khe sub-column, phân cấp Chương `9.5pt`, vạch `TOCPart`)
- **Tệp đích & Điểm neo:** `pearson_physics_pages.sty`, dòng 43–73 (`\TOCRow`, `\TOCPart`, `\TOCChapter`, `\TOCSection`, `DetailedContents`).
- **Thông số thiết kế:** Tách 3 tiểu cột thành `0.13` + `0.02` khe + `0.71` + `0.02` khe + `0.12`; nâng `\TOCChapter` lên `9.5pt / 11.5pt` Bold để phân tách rõ khỏi `\TOCSection` (`8.5pt / 10.5pt`); thêm vạch `1.2pt` `PTNavy` phía trên `\TOCPart` và bỏ `\vspace*{-1.2pt}`; siết khe dọc `\TOCSection` về `2.25pt`; đưa tên mục `Detailed Contents` vào Running Header.
- **Đoạn mã thay thế hoàn chỉnh (thay dòng 43–73):**

```latex
\newcommand{\TOCRow}[3]{%
  \noindent%
  \begin{minipage}[t]{0.13\linewidth}\PTSetSize{\PTSizeCaption}{10.5pt}\PTFontSans\bfseries\color{PTNavy}#1\end{minipage}%
  \hspace*{0.02\linewidth}%
  \begin{minipage}[t]{0.71\linewidth}\PTSetSize{\PTSizeCaption}{10.5pt}\PTFontSans\color{PTInk}\raggedright\hyphenpenalty=10000 \exhyphenpenalty=10000 #2\end{minipage}%
  \hspace*{0.02\linewidth}%
  \begin{minipage}[t]{0.12\linewidth}\raggedleft\PTSetSize{\PTSizeCaption}{10.5pt}\PTFontSans\color{PTInk}#3\end{minipage}\par%
}
\newcommand{\TOCPart}[1]{%
  \par\addvspace{15.75pt}\needspace{4\baselineskip}\noindent
  {\color{PTNavy}\rule{\linewidth}{1.2pt}}\par\nobreak\vspace{4.5pt}\nobreak\noindent
  {\PTSetSize{11pt}{13pt}\PTFontSans\bfseries\color{PTNavy}\PTTrack{\MakeUppercase{#1}}}\par\nobreak\vspace{6pt}\nobreak%
}
\newcommand{\TOCChapter}[3]{%
  \par\needspace{4\baselineskip}\addvspace{11.25pt}\noindent
  \begin{minipage}[t]{0.13\linewidth}\PTSetSize{9.5pt}{11.5pt}\PTFontSans\bfseries\color{PTNavy}#1\end{minipage}%
  \hspace*{0.02\linewidth}%
  \begin{minipage}[t]{0.71\linewidth}\PTSetSize{9.5pt}{11.5pt}\PTFontSans\bfseries\color{PTInk}\raggedright\hyphenpenalty=10000 \exhyphenpenalty=10000 \MakeUppercase{#2}\end{minipage}%
  \hspace*{0.02\linewidth}%
  \begin{minipage}[t]{0.12\linewidth}\raggedleft\PTSetSize{9.5pt}{11.5pt}\PTFontSans\bfseries\color{PTNavy}#3\end{minipage}\par\vspace{3pt}%
}
\newcommand{\TOCSection}[3]{%
  \par\TOCRow{#1}{#2}{#3}\vspace{2.25pt}%
}

\newenvironment{DetailedContents}[1]{%
  \pagestyle{fancy}%
  \markboth{Detailed Contents}{Detailed Contents}%
  \setlength{\columnsep}{0.06\textwidth}%
  \setlength{\columnseprule}{0.5pt}%
  \def\columnseprulecolor{\color{PTRule}}%
  \par\noindent{\PTSetSize{\PTSizeChapterTitle}{\PTLeadChapterTitle}\PTFontSans\bfseries\color{PTNavy}DETAILED\\CONTENTS\par}\vspace{6pt}%
  \noindent{\color{PTNavy}\rule{\PGFullW}{1.2pt}}\par\vspace{11.25pt}%
  \begin{multicols}{2}%
}{%
  \end{multicols}%
}
```

### - [x] Task 5.3: Sửa nền đa trang, phân tầng tiêu đề & căn lề cột phải cho `ChapterSummary`
- **Tệp đích & Điểm neo:** `pearson_physics_pages.sty`, dòng 92–113 (`\SummaryFig`, `\SummaryRow`, `ChapterSummary`).
- **Thông số thiết kế:** Đổi `\AddToShipoutPictureBG*` thành `\AddToShipoutPictureBG` (không dấu sao) để nền kem `#FAF6E6` phủ liền mạch nếu Summary dài 2 trang, và giải phóng đúng bằng `\clearpage\ClearShipoutPictureBG`; xếp chồng nhãn `CHAPTER #1` (`10pt` tracked `PTVermilionText`) trên `SUMMARY` (`24pt` `PTNavy`) kèm đường kẻ `1.2pt`; đổi cột phải `\SummaryRow` từ `\raggedleft` sang `\raggedright` gọn gàng.
- **Đoạn mã thay thế hoàn chỉnh (thay dòng 92–113):**

```latex
\newcommand{\SummaryFig}[1]{\input{#1}}
\newcommand{\SummaryRow}[2]{%
  \par\noindent{\color{PTRuleSummary}\rule{\PGFullW}{0.5pt}}\par\vspace{6.75pt}%
  \noindent%
  \begin{minipage}[t]{0.485\PGFullW}%
    \setlength{\parindent}{0pt}\setlength{\parskip}{3pt}%
    \PTSetSize{\PTSizeBoxBody}{12.5pt}\PTFontSerif\color{PTInk}#1%
  \end{minipage}\hspace*{0.03\PGFullW}%
  \begin{minipage}[t]{0.485\PGFullW}%
    \setlength{\parindent}{0pt}\setlength{\parskip}{4pt}%
    \PTSetSize{\PTSizeBoxBody}{12.5pt}\PTFontSerif\color{PTInk}\raggedright#2%
  \end{minipage}\par\vspace{6.75pt}%
}

\newenvironment{ChapterSummary}[1]{%
  \AddToShipoutPictureBG{\put(0,0){\color{PTSummaryCream}\rule{\paperwidth}{\paperheight}}}%
  \markboth{CHAPTER #1\hspace{6pt}SUMMARY}{CHAPTER #1\hspace{6pt}SUMMARY}%
  \par\noindent{\PTSetSize{10pt}{12pt}\PTFontSans\bfseries\color{PTVermilionText}\PTTrack{CHAPTER #1}}\par\vspace{2pt}%
  \noindent{\PTSetSize{\PTSizeChapterTitle}{\PTLeadChapterTitle}\PTFontSans\bfseries\color{PTNavy}SUMMARY}\par\vspace{6pt}%
  \noindent{\color{PTNavy}\rule{\PGFullW}{1.2pt}}\par\vspace{9pt}%
}{%
  \par\noindent{\color{PTRuleSummary}\rule{\PGFullW}{0.5pt}}\par%
  \clearpage\ClearShipoutPictureBG%
}
```

### - [x] Task 5.4: Tối ưu `KeyTermsBlock` & hạ cỡ chữ 3 cột cho `ProblemsGrid` / `\ProblemItem`
- **Tệp đích & Điểm neo:** `pearson_physics_pages.sty`, dòng 123–164 (`\KeyTermsBlock`, `ProblemsGrid`, `\ProblemSectionSpan`, `\ProblemSection`, `\ProblemItem`, `\ProblemsTitle`).
- **Thông số thiết kế:** Thêm thanh nhấn đỉnh `1.5pt` `PTNavy` + viền mảnh `0.5pt` `PTRuleSummary` cho hộp `KeyTermsBlock` và dùng `\PTFontSans` `8.2pt/10.5pt`; hạ cỡ chữ trong `ProblemsGrid` 3 cột xuống `8.5pt/11.25pt` (`\PTSizeCaption`) giúp mỗi dòng đạt `~44–48` ký tự thoáng mượt; thêm `\noindent`, số hiệu bài màu `PTNavy` bold và treo lề nhẹ cho `\ProblemItem`; thêm `\PTTrack` cho `\ProblemsTitle`.
- **Đoạn mã thay thế hoàn chỉnh (thay dòng 123–164):**

```latex
\newcommand{\KeyTermsBlock}[2]{%
  \par\noindent%
  \begin{minipage}[t]{0.485\PGFullW}%
    \begin{tcolorbox}[enhanced, arc=0pt, boxrule=0.5pt, colframe=PTRuleSummary,
        borderline north={1.5pt}{0pt}{PTNavy}, colback=PTSummaryCream,
        left=9pt, right=9pt, top=9pt, bottom=9pt, width=\linewidth, boxsep=0pt,
        before skip=0pt, after skip=0pt]
      \PCLabel[PTNavy]{\PTSizeBoxTitle}{Key Terms}\par\vspace{5pt}%
      {\PTSetSize{8.2pt}{10.8pt}\PTFontSans\color{PTInk}\raggedright #1}%
    \end{tcolorbox}%
  \end{minipage}\hspace*{0.03\PGFullW}%
  \begin{minipage}[t]{0.485\PGFullW}%
    \setlength{\parindent}{0pt}\setlength{\parskip}{4pt}%
    \PTSetSize{8.6pt}{11.5pt}\PTFontSerif\color{PTInk}#2%
  \end{minipage}\par\vspace{\PCCalloutGap}%
}

\newenvironment{ProblemsGrid}[1][]{%
  \setlength{\columnsep}{0.032\textwidth}%
  \setlength{\columnseprule}{0pt}%
  \setlength{\emergencystretch}{1.5em}%
  \begin{multicols}{3}[#1]%
  \setlength{\parindent}{0pt}\setlength{\parskip}{0pt}%
  \PTSetSize{\PTSizeCaption}{11.25pt}\PTFontSerif\color{PTInk}\raggedright%
}{%
  \end{multicols}%
}
\newcommand{\ProblemSectionSpan}[1]{%
  {\PTSetSize{\PTSizeGroup}{\PTLeadGroup}\PTFontSans\bfseries\color{PTNavy}\noindent #1\par}\vspace{4.5pt}%
}
\newcommand{\ProblemSection}[1]{%
  \par\addvspace{11.25pt}\needspace{3\baselineskip}\noindent
  {\PTSetSize{9.5pt}{11.5pt}\PTFontSans\bfseries\color{PTNavy}#1}\par\nobreak\vspace{3.5pt}\nobreak%
}
\newcommand{\ProblemItem}[2]{%
  \par\addvspace{4.5pt}\needspace{2\baselineskip}\noindent
  {\PTFontSans\bfseries\color{PTNavy}#1.}\hspace{3pt}#2\par
}

\newcommand{\ProblemsTitle}[1]{%
  \par\addvspace{18pt}\noindent
  {\color{PTNavy}\rule{\linewidth}{1.2pt}}\par\nobreak\vspace{4.5pt}\nobreak\noindent
  {\PTSetSize{\PTSizeProblems}{\PTLeadProblems}\PTFontSans\bfseries\color{PTNavy}\PTTrack{#1}\par}%
  \nobreak\vspace{4.5pt}\nobreak%
}
```

### Cổng Kiểm thử Biên dịch — Phase 5 Gate (Final Full-Suite QA)
- **Lệnh kiểm thử:**
  ```bash
  xelatex -interaction=nonstopmode <demo_file>.tex
  xelatex -interaction=nonstopmode <demo_file>.tex
  grep -E "Overfull|Underfull|Warning|Error" <demo_file>.log
  ```
- **Thước đo vượt qua:**
  - `0` lỗi biên dịch trên cả 2 lượt chạy.
  - Running Header xuất hiện tự động trên các trang nội dung có `\SectionHead`, căn đúng mép ngoài trên cả trang chẵn và trang lẻ.
  - `DetailedContents` phân tách rõ 3 cấp (`Part` có vạch ngang `1.2pt` > `Chapter` `9.5pt` Bold > `Section` `8.5pt`), không chạm chữ giữa các tiểu cột.
  - `ChapterSummary` giữ nền `#FAF6E6` trọn vẹn kể cả khi tràn sang trang kế tiếp và không loang sang trang `KeyTermsBlock`/`ProblemsGrid` tiếp theo.
  - `ProblemsGrid` 3 cột hiển thị `8.5pt/11.25pt` đều đặn, số bài `PTNavy` thẳng mép trái từng cột.
  - Thử xuất bản in giả lập **Grayscale (Trắng Đen)**: mọi hộp `CautionBox`, `StrategyBox`, `TestYourUnderstanding`, `KeyTermsBlock` và vectơ `vres` đều giữ nguyên độ nhận diện phân cấp.

---

## FLASH EXECUTION TRIGGER (LỆNH KÍCH HOẠT CHO GEMINI FLASH THEO TỪNG PHA)

Sao chép và dán nguyên văn khối lệnh bên dưới cho Gemini Flash, chỉ cần thay `<X>` bằng số Pha (`1`, `2`, `3`, `4`, hoặc `5`) và `<demo_file.tex>` bằng đường dẫn tệp demo kiểm thử trong `demos/`:

```text
Execute ONLY Phase <X> from `plans/plan-003_2026-11-23_pearson-physics-aesthetic-overhaul-plan.md`.
Strict rules:
1. Read the "INVARIANT GUARDRAILS" section first and obey every constraint.
2. Execute every `- [ ] Task <X>.Y` sequentially using the exact target file, line anchors, and copy-pasteable replacement snippets provided. Do NOT modify files belonging to other phases.
3. After completing all tasks in Phase <X>, run the Phase <X> Compilation Gate (`xelatex` 2 passes on `<demo_file>.tex`) and inspect the `.log` for errors, `Overfull \hbox`, and warnings.
4. Check off completed tasks (`- [x]`) in the plan file and report a concise pass/fail summary against each Verification Gate metric. Stop immediately after Phase <X> is verified.
```
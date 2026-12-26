# TÀI LIỆU THAM CHIẾU API: `calcet` (`book-09`)

> **Trạng thái tài liệu:** Chuẩn sản xuất (`Code-Is-Truth & Zero-Drift`).  
> **Nguồn chân lý mã nguồn:** `src/calcet.cls` (`v0.1.0`) và 18 mô-đun `src/modules/calcet-*.sty`.  
> **Hồ sơ đối soát:** `design/master_spec_scl_tong_hop.md`, `docs/frozen-api-M1.md`..`M7.md`, `docs/adr/ADR-register-addendum.md`, `docs/QA-audit-2026-11-26.md`.

---

<!-- API-CANONICAL-MAP:START -->
> **Hồ sơ chuẩn hóa:** Mã dự án `book-09` · Gói/Lớp `calcet` · Loại: Class (`.cls`) · Engine: LuaLaTeX · Tiền tố API: `\calcet...` + không tiền tố

### Bảng Ánh xạ 9 Nhóm Chức năng Chuẩn (Canonical API Map)

| Nhóm chức năng chuẩn | Lệnh / Môi trường tương ứng trong gói |
| :--- | :--- |
| 1. Cấu hình động (`setup`) | `\calcetsetup`, `\calcetdefcolor`, `\calcetdeftyp` |
| 2. Trang bìa / Đầu sách (`frontmatter` / `cover`) | `\frontmatter`, `\frontmattertitle`, `\calcettocentry` |
| 3. Mở chương / Chủ đề / Đề thi (`opener`) | `\chapterimage`, `\chapternote`, `\chaptersummary` |
| 4. Mục tiêu / Yêu cầu cần đạt (`objectives`) | `focusonconcepts` |
| 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`) | `definition`, `theorem`, `\calcetrule` |
| 6. Ví dụ mẫu (`example`) | `example` |
| 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`) | `exerciseset`, `\exercise`, `quickcheck`, `reviewers` |
| 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`) | `\solution`, `\qcanswer`, `quickcheckanswers`, `\ifcalcetsolutions` |
| 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`) | `\marginbox`, `\marginfigure`, `\marginphoto`, `\techmastery`, `chapterreview` |
<!-- API-CANONICAL-MAP:END -->

## PHẦN 1: TỔNG QUAN HỆ THỐNG, KIẾN TRÚC & QUICK START

### 1.1. Thông tin định danh
* **Tên lớp tài liệu (Document Class):** `calcet` (`2026/11/26 v0.1.0 calcet class (M1)`), kế thừa `book`.
* **Loại hệ thống:** **Loại A — Lớp Thiết kế Sách Giáo khoa Giải tích (Textbook Design System)** theo phong cách *Calculus: Early Transcendentals*, hỗ trợ song ngữ nhãn tự động (`english` / `vietnamese`), 2 chế độ màu (`print` CMYK / `screen` RGB), 2 bộ font (`libre` / `licensed`), và 2 hệ toán (`termes` / `stix`).
* **Phạm vi ứng dụng:** Sách giáo khoa Giải tích gồm front-matter (`reviewers`, `supplements`, `calcetwidepar`), trang mở chương có ảnh & tóm tắt (`\chapterimage`, `\chapternote`, `\chaptersummary`), các hộp định nghĩa/định lý/chứng minh/ví dụ (`definition`, `theorem`, `warning`, `note`, `proof`/`proof*`, `example`, `\solution`, `remark`, `biography`), ghi chú lề chống va chạm (`\marginbox`, `\techmastery`, `\marginfigure`, `\marginphoto`), đồ họa (`graphpanel`), và 4 khối bài tập 2 cột (`quickcheck`, `quickcheckanswers`, `exerciseset`, `chapterreview`, `makingconnections`, `focusonconcepts`).

### 1.2. Yêu cầu Môi trường & Đồ thị Phụ thuộc
* **Engine hỗ trợ:** **LuaLaTeX** (khuyến nghị chính) hoặc **XeLaTeX**; biên dịch trên `pdfLaTeX` sẽ dừng ngay với `\ClassError{calcet}{LuaLaTeX or XeLaTeX is required}`.
* **Gói phụ thuộc cốt lõi:** `etoolbox`, `xcolor` (`cmyk`/`rgb`, `table`), `geometry`, `tikz`, `graphicx`, `tcolorbox`, `array`, `booktabs`, `colortbl`, `enumitem`, `multicol`, `needspace`, `chngcntr`, `cleveref` (tự cấu hình tiếng Anh/tiếng Việt trong `calcet-compat.sty` & `calcet-helpers.sty`).

### 1.3. Bản đồ Kiến trúc Mô-đun (18 Mô-đun)
| Tệp nguồn | Vai trò kiến trúc |
| :--- | :--- |
| `src/calcet.cls` | Lớp chính: kiểm tra Xe/LuaLaTeX, xử lý 14 nhóm class options, nạp 18 mô-đun. |
| `src/modules/calcet-tokens.sty` | SSOT toàn bộ token màu (`COL-01`..`COL-23`), kích thước (`GEO-*`, `STR-*`), kiểu chữ (`TYP-*`), `\calcetsetup`, `\calcettok`. |
| `src/modules/calcet-helpers.sty` | Biến đổi màu khối `\blockaccent`, cờ đọc tùy chọn (`\ifcalcetdraft`, `\ifcalcetgrid`, `\ifcalcetsolutions`), kiểm tra QA (`\calcetcheckdim`, `\calcetchecky`), đa ngôn ngữ nhãn (`\calcetlabel`, `\calcetsetlabel`). |
| `src/modules/calcet-fonts.sty` | Chuyển đổi font `libre` / `licensed`, toán `termes` / `stix`, `\calcettyp`, `\calcettext`, `\calcetsc`, `\calcetscbf`, `\calcetepsilon`, `\calcetmeasure`. |
| `src/modules/calcet-layout.sty` | Tọa độ cột/lề (`\calcetcolzero`, `\calcetblockleft`, `\calcetcolwidth`, `\calcetblockwidth`, `\calcetleftzone`), `\calcetnum`, `\calcetdim`, `\calcetifrecto`. |
| `src/modules/calcet-primitives.sty` | Layer TikZ nền/phủ (`\calcetlayer`, `\calcetrule`, `\calcetoverlay`, `\calcetsquare`, `\calcettri`), lưới `grid=on`, cropmarks `trim=crop`. |
| `src/modules/calcet-pagestyles.sty` | Kiểu trang `calcet-main` / `calcet-front`, `\calcetpagestyle`, `\calcetfronttitle`, auto-switch tại `\frontmatter`/`\mainmatter`/`\backmatter`. |
| `src/modules/calcet-counters.sty` | Định nghĩa bộ đếm `defn` (theo `section`), `example` (toàn cục), `figure` (theo `section`). |
| `src/modules/calcet-frontmatter.sty` | Khung tràn lề `calcetwide`, `\calcetsubhead`, `reviewers`/`\reviewer`, `calcetwidepar`, `supplements`, `\isbnline`. |
| `src/modules/calcet-hierarchy.sty` | `\section`/`*`, `\subsection`/`*`, `\sectionintro`, `\calcetsubheading`, `\runin`, `\term`, `\calcetbulletrow`. |
| `src/modules/calcet-opener.sty` | Mở chương (`\chapterimage`, `\chapternote`, `\chaptersummary`) và `\frontmattertitle`. |
| `src/modules/calcet-toc.sty` | Mục lục `\tableofcontents`, `\calcettocentry`, `\calcettocplain`, `\calcettocappendix`, `\calcettocweb`, `\calcettocitem`. |
| `src/modules/calcet-icons.sty` | Biểu tượng `\calcetiicon` (mục lục) và `\techicon` (kỹ thuật/máy tính/đồ thị). |
| `src/modules/calcet-boxes.sty` | `definition`, `theorem`, `warning`, `note`, `proof`/`proof*`, `example`/`\solution`, `remark`, `\marginbox`, `\techmastery`, `biography`. |
| `src/modules/calcet-floats.sty` | Bảng `calcettable`, `calcetopentable`, hình `\calcetfigure`, `\calcetfig`, `\widefigure`, `\subfig`, `\calcetfigcap`, `\calcetvdots`, `\marginfigure`, `\marginphoto`. |
| `src/modules/calcet-graphics.sty` | Khung đồ thị `graphpanel` (`width`, `height`, `step`, `ox`, `oy`). |
| `src/modules/calcet-math.sty` | Chú thích dưới công thức `\calcetann` và tùy chỉnh phân số `\frac`/`\dfrac`/`\tfrac`. |
| `src/modules/calcet-exercises.sty` | `quickcheck`, `quickcheckanswers`/`\qcanswer`, `exerciseset`, `chapterreview`, `makingconnections`, `focusonconcepts`, `\exercise`, `exparts`/`\expart`, `\exroman`, `\exgroup`, `\exfigure`, `\exblank`, `\exwriting`, `\exlegend`. |
| `src/modules/calcet-compat.sty` | Cấu hình tên tham chiếu `cleveref` cho `definition`, `theorem`, `warning`, `note`. |

### 1.4. Ví dụ Tối thiểu Chạy ngay (MWE)
```latex
% !TEX program = lualatex
\documentclass[screen, twoside, solutions=on, lang=english]{calcet}

\begin{document}
\mainmatter
\chapter{Limits and Derivatives}
\section{The Tangent and Velocity Problems}

\begin{definition}[Continuous Function]
  A function $f$ is continuous at $a$ if $\lim_{x \to a} f(x) = f(a)$.
\end{definition}

\begin{example}
  Find $\lim_{x \to 2} (x^2 + 1)$.
  \solution By direct substitution, the limit is $2^2 + 1 = 5$.
\end{example}

\begin{quickcheck}
  \exercise Evaluate $\lim_{x \to 3} (2x - 1)$.
\end{quickcheck}
\begin{quickcheckanswers}
  \qcanswer{1}{$5$}
\end{quickcheckanswers}
\end{document}
```

---

## PHẦN 2: TÙY CHỌN KHỞI TẠO & CẤU HÌNH TOÀN CỤC (OPTIONS & CASCADE)

### 2.1. Bảng 100% Class Options (`calcet.cls`)
| Tên tùy chọn | Giá trị hợp lệ | Mặc định | Tác dụng & Tương tác | Neo nguồn |
| :--- | :--- | :--- | :--- | :--- |
| `print` / `screen` | Cờ (loại trừ nhau) | `screen` *(hoặc theo default class)* | `print` dùng bảng màu CMYK; `screen` ghi đè màu bằng HEX RGB (`ADR-22`). Dùng cả hai phát `\ClassError`. | `calcet.cls` (`L24–30`) |
| `draft` / `final` | Cờ | `final` (`off`) | Bật/tắt chế độ `draft` (`\ifcalcetdraft`). | `calcet.cls` (`L30–31`) |
| `oneside` / `twoside` | Cờ | `twoside` (`two`) | Bố cục 1 mặt hoặc 2 mặt phản chiếu. | `calcet.cls` (`L32–33`) |
| `solutions` | `on` \| `off` (cờ `solutions` = `on`) | `on` | Bật/tắt hiển thị `quickcheckanswers` (`\ifcalcetsolutions`). | `calcet.cls` (`L34–36`) |
| `fonts` | `libre` \| `licensed` | `libre` | Dùng bộ font tự do (`libre`) hay font thương mại `Formata` (`licensed`, fallback về `libre` + cảnh báo nếu thiếu). | `calcet.cls` (`L37–38`) |
| `math` | `termes` \| `stix` | `termes` | Chọn font toán `TeX Gyre Termes Math` hay `STIX Two Math`. | `calcet.cls` (`L39–40`) |
| `lang` | `english` \| `vietnamese` | `english` | Tự động đổi nhãn hộp (`Definition`/`Định nghĩa`, `Example`/`Ví dụ`, ...) và tên `cleveref`. | `calcet.cls` (`L41–42`) |
| `grid` | `on` \| `off` | `off` | Bật/tắt lưới tọa độ kiểm tra (`\ifcalcetgrid`). | `calcet.cls` (`L43–44`) |
| `trim` | `none` \| `crop` | `none` | Bật/tắt dấu cắt góc `crop` ngoài trim box. | `calcet.cls` (`L45–46`) |
| `exset` | `flow` \| `newpage` | `flow` | `exerciseset` chảy tiếp trên trang hay bắt đầu ở trang mới (`\clearpage`). | `calcet.cls` (`L47–48`) |
| *unknown* | Bất kỳ | — | Bỏ qua và phát `\ClassWarning`. | `calcet.cls` (`L49–50`) |

### 2.2. Lệnh Cấu hình Toàn cục
* `\calcetsetup{<key=value,...>}` (`calcet-tokens.sty`): Ghi đè bất kỳ token nào trong hệ thống SSOT (`COL-*`, `GEO-*`, `TYP-*`, ...).
* `\calcetsetlabel{<key>}{<text>}` & `\calcetsetlabelf{<key>}{<fmt>}` (`calcet-helpers.sty`): Ghi đè nhãn văn bản bản địa hóa (`example`, `solution`, `chapter`, `writing`, ...).
* `\blockaccent{red|blue|teal|orange}` (`calcet-helpers.sty`): Đổi màu nhấn khối hiện tại (`calcet-accent`); sai màu phát `\PackageError`.

---

## PHẦN 3: NỀN TẢNG HỆ THỐNG — DESIGN TOKENS (SSOT)

### 3.1. Quy ước Đơn vị & Truy xuất Token (`calcet-tokens.sty`, `calcet-layout.sty`)
* **Đơn vị chuẩn (`GR-02`):** `1 bp = 1.00375 TeX pt` (`GR-02/pt-per-bp`).
* **Truy xuất token:** `\calcettok{<id>}` (giá trị thô), `\calcetnum{<id>}` (số thuần bỏ `bp`), `\calcetdim{<id>}` (`<dimen>`), `\calcetstatus{<id>}` (`exact`/`estimated`), `\calcettokcheck{<id>}` (kiểm tra tồn tại, thiếu phát `\PackageError`), `\calcetreferenceonly{<list>}`.

### 3.2. Bảng Màu Công khai (`COL-01` – `COL-23`, `calcet-tokens.sty`)
| Mã | Tên màu (`calcet-*`) | CMYK (`print`) | HEX (`screen`) | Vai trò |
| :--- | :--- | :--- | :--- | :--- |
| `COL-01` | `calcet-red` | `0,0.9,0.9,0.3` | `#B1221F` | Nhấn chương, `chapterreview`, tam giác ví dụ |
| `COL-02` | `calcet-blue` | `1,0.4,0,0` | `#127BCA` | `quickcheck`, `\bioname` |
| `COL-03` | `calcet-teal` | `1,0,0.3,0` | `#00ABBF` | `exerciseset`, tam giác chú thích hình |
| `COL-04` | `calcet-black` | `0,0,0,1` | `#231F20` | Mực chữ chính (`ADR-06`) |
| `COL-05` | `calcet-gray0` | `= COL-04` | `= COL-04` | Bí danh mực đen đồng bộ 2 chế độ |
| `COL-06` | `calcet-white` | `gray 1` | `#FFFFFF` | Nền trắng |
| `COL-07` | `calcet-tealgreen` | `0.7,0,0.3,0` | `#4DC3BB` | Nền phụ |
| `COL-08` | `calcet-paleyellow` | `0,0.02,0.15,0` | `#FFF8D7` | Nền `biography` |
| `COL-09` | `calcet-gray30` | `0,0,0,0.3` | `#BDBCBC` | Khung phụ |
| `COL-10`–`12` | `calcet-curve`, `calcet-secant`, `calcet-guide` | CMYK | — | Đường cong đồ thị, cát tuyến, đường dẫn (`calcet-guidealt`) |
| `COL-13` | `calcet-area` | `0.1,0,0,0.1` | `#CFE8F2` | Vùng tô đồ thị |
| `COL-14` | `calcet-tablehead` | `0.2,0.08,0,0` | — | Đầu bảng |
| `COL-15` | `calcet-techyellow` | `0,0,0.2,0` | `#FFFCCC` | Nền hộp `techmastery` |
| `COL-16` | `calcet-lightgreen` | `0.1,0,0.1,0` | `#E6F6E5` | Nền hộp nhẹ |
| `COL-17`–`21` | `calcet-k40`, `k50`, `lightteal`, `iconyellow`, `iconblue` | CMYK | — | Nền nhạt và màu biểu tượng |
| `COL-22` | `calcet-orange` | `0.1,0.5,1,0` | `#E08417` | Nhấn `makingconnections` |
| `COL-23` | `calcet-lightred` | `0,0.45,0.45,0.15` | — | Nhấn nhạt `chapterreview` |

---

## PHẦN 4: MA TRẬN BAO PHỦ & TRA CỨU NHANH 100% PUBLIC API (QUICK INDEX)

| Symbol / Môi trường | Loại | Nhóm chức năng | Cú pháp rút gọn | Mô tả 1 dòng | File nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\calcetset`, `\calcettok`, `\calcetstatus`, `\calcettokcheck`, `\calcetsetup`, `\calcetdefcolor`, `\calcetscreencolor`, `\calcetdeftyp`, `\calcetreferenceonly` | Cmd | Tokens SSOT | `\calcetsetup{...}`, `\calcettok{...}` | Khai báo, truy xuất, kiểm tra và ghi đè token thiết kế | `calcet-tokens.sty` |
| `\blockaccent`, `\calcetaccentname`, `\ifcalcetdraft`, `\ifcalcetgrid`, `\ifcalcetsolutions`, `\calcetcheckdim`, `\calcetchecky`, `\calcetlabel`, `\calcetsetlabel`, `\calcetsetlabelf` | Cmd | Helpers & QA | `\blockaccent{teal}`, `\calcetlabel{example}` | Đổi màu nhấn khối, đọc cờ, kiểm tra QA và nhãn đa ngôn ngữ | `calcet-helpers.sty` |
| `\calcettyp`, `\calcettext`, `\calcetsc`, `\calcetscbf`, `\calcetepsilon`, `\calcetmeasure` | Cmd | Fonts | `\calcettyp{SEC}`, `\calcetepsilon` | Kích hoạt role chữ, small caps, $\varepsilon$ chuẩn và đo chữ | `calcet-fonts.sty` |
| `\calcetnum`, `\calcetdim`, `\calcetifrecto`, `\calcetcolzero`, `\calcetcol`, `\calcetblockleft`, `\calcetblockleftof`, `\calcetleftzone`, `\calcetcolwidth`, `\calcetblockwidth` | Cmd | Layout | `\calcetblockwidth` | Truy xuất kích thước, độ lệch vùng lề và vị trí `recto`/`verso` | `calcet-layout.sty` |
| `\calcetlayer`, `\calcetrulepage`, `\calcetrule`, `\calcetoverlay`, `\calcetsquare`, `\calcettri` | Cmd | Primitives | `\calcetsquare{x}{y}{s}{col}` | Vẽ hình học TikZ nền/phủ theo tọa độ `bp` | `calcet-primitives.sty` |
| `\calcetfronttitle`, `\calcetpagestyle` | Cmd | Page Styles | `\calcetpagestyle{main}` | Đặt tiêu đề chạy front-matter và chuyển `calcet-main`/`front` | `calcet-pagestyles.sty` |
| `calcetwide`, `\calcetsubhead`, `reviewers`, `\reviewer`, `calcetwidepar`, `supplements`, `\isbnline` | Env / Cmd | Frontmatter | `\begin{reviewers}\reviewer{Name}[Inst]\end{reviewers}` | Khối tràn lề, danh sách phản biện 3 cột và trang phụ lục | `calcet-frontmatter.sty` |
| `\section`, `\subsection`, `\sectionintro`, `\calcetsubheading`, `\runin`, `\term`, `\calcetbulletrow` | Cmd | Hierarchy | `\sectionintro{...}`, `\term{limit}` | Phân cấp mục, đoạn dẫn đầu mục, thuật ngữ đậm nghiêng & hàng bullet | `calcet-hierarchy.sty` |
| `\chapterimage`, `\chapternote`, `\chaptersummary`, `\frontmattertitle` | Cmd | Opener | `\chapterimage[credit]{img.jpg}` | Ảnh, ghi chú, tóm tắt trang mở chương và tiêu đề front-matter | `calcet-opener.sty` |
| `\tableofcontents`, `\calcettocentry`, `\calcettocplain`, `\calcettocappendix`, `\calcettocweb`, `\calcettocitem` | Cmd | TOC | `\calcettocweb{1.1}{Title}{Desc}` | Mục lục chính và các lệnh chèn mục phụ lục/web | `calcet-toc.sty` |
| `\calcetiicon`, `\techicon` | Cmd | Icons | `\techicon{graph}` | Biểu tượng mục lục và biểu tượng công nghệ (`mouse`, `graph`, ...) | `calcet-icons.sty` |
| `definition`, `theorem`, `warning`, `note`, `proof`, `proof*`, `example`, `\exampledisplayend`, `\solution`, `remark`, `\marginbox`, `\techmastery`, `biography`, `\bioname`, `\bioyears`, `\biographyimage`, `\biographycredit`, `\calcetproofend` | Env / Cmd | Boxes & Margin | `\begin{theorem}[title=...]\end{theorem}` | Toàn bộ hộp định nghĩa/định lý/ví dụ/chứng minh, tiểu sử & ghi chú lề | `calcet-boxes.sty` |
| `calcettable`, `calcetopentable`, `\calcetfigcap`, `\calcetvdots`, `\calcetfigure`, `\calcetfig`, `\widefigure`, `\subfig`, `\marginfigure`, `\marginphotoimage`, `\marginphoto` | Env / Cmd | Floats & Figs | `\calcetfig{fig}{cap}`, `\begin{calcettable}{ll}...\end{calcettable}` | Bảng dữ liệu, hình căn lề/toàn khối, subfigure và ảnh lề | `calcet-floats.sty` |
| `graphpanel` | Env | Graphics | `\begin{graphpanel}[width=60,height=40]...\end{graphpanel}` | Hệ trục tọa độ TikZ chuẩn hóa cho đồ thị giải tích | `calcet-graphics.sty` |
| `\calcetann` | Cmd | Math | `\calcetann{x^2}{base}` | Chú thích ngoặc nhọn dưới biểu thức toán | `calcet-math.sty` |
| `\exblank`, `\exercise`, `\exwriting`, `exparts`, `\expart`, `\exroman`, `\exgroup`, `\exfigure`, `focusonconcepts`, `quickcheck`, `quickcheckanswers`, `\qcanswer`, `\exlegend`, `exerciseset`, `chapterreview`, `makingconnections` | Env / Cmd | Exercises | `\begin{exerciseset}\exercise...\end{exerciseset}` | 4 khối bài tập 2 cột, đánh số tự động, đáp án Quick Check & Focus | `calcet-exercises.sty` |

---

## PHẦN 5: ĐẶC TẢ CHI TIẾT PUBLIC API (DETAILED REFERENCE)

### 5.1. Lõi Token, Helpers, Fonts & Layout (`calcet-tokens`, `calcet-helpers`, `calcet-fonts`, `calcet-layout`, `calcet-primitives`, `calcet-pagestyles`)

#### `\calcetsetup{<kv-list>}`, `\calcettok{<id>}`, `\calcetnum{<id>}`, `\calcetdim{<id>}`
- **Neo nguồn:** `[Source: calcet-tokens.sty :: L15–23; calcet-layout.sty :: L10–11]`
- **Mô tả:** `\calcetsetup` ghi đè token SSOT. `\calcettok` trả về giá trị thô, `\calcetnum` bỏ đơn vị `bp`, `\calcetdim` trả về `<dimen>`. Gọi `\calcettokcheck{<id>}` với token không tồn tại phát `\PackageError`.

#### `\blockaccent{red|blue|teal|orange}`, `\calcetsetlabel{<k>}{<v>}`, `\calcetlabel{<k>}`
- **Neo nguồn:** `[Source: calcet-helpers.sty :: L11–40]`
- **Mô tả:** Đổi màu nhấn hiện tại (ngoài 4 màu phát `\PackageError`) và quản lý nhãn song ngữ.

#### `\calcettyp{<role>}`, `\calcettext{<role>}{<text>}`, `\calcetepsilon`, `\calcetmeasure{<lbl>}{<font>}{<text>}`
- **Neo nguồn:** `[Source: calcet-fonts.sty :: L46–91]`
- **Mô tả:** `\calcetepsilon` luôn xuất `U+03B5` ($\varepsilon$) chuẩn theo `unicode-math`.

---

### 5.2. Front-matter, Tiêu đề, Mở Chương & Mục lục (`calcet-frontmatter`, `calcet-hierarchy`, `calcet-opener`, `calcet-toc`)

#### `\chapterimage[<credit>]{<file>}`, `\chapternote{<text>}`, `\chaptersummary{<text>}`, `\frontmattertitle{<title>}`
- **Neo nguồn:** `[Source: calcet-opener.sty :: L8–118]`
- **Mô tả:** Khai báo ảnh, chú thích ảnh và tóm tắt chương trước `\chapter{...}`. Nếu phần opener quá cao không đủ chỗ cho `\section` đầu tiên, gói tự đẩy sang trang sau và phát `\PackageWarning`.

#### `\sectionintro{<text>}`, `\calcetsubheading{<text>}`, `\runin{<lead>}`, `\term{<word>}`, `\calcetbulletrow{<c1>}{<c2>}`
- **Neo nguồn:** `[Source: calcet-hierarchy.sty :: L62–111]`
- **Mô tả:** `\sectionintro` đặt đoạn dẫn đầu mục ngay dưới `\section`; `\term` in đậm nghiêng thuật ngữ (`TYP-BI`).

---

### 5.3. Hộp Kiến thức, Bảng, Hình vẽ & Bài tập (`calcet-boxes`, `calcet-floats`, `calcet-graphics`, `calcet-math`, `calcet-exercises`)

#### `definition[<opt>]`, `theorem[<opt>]`, `warning[<opt>]`, `note[<opt>]`, `proof[<opt>]`, `proof*[<opt>]`
- **Neo nguồn:** `[Source: calcet-boxes.sty :: L26–66]`
- **Tham số `[#1]`:** Có thể truyền chuỗi tiêu đề trực tiếp `[Title]` hoặc key-value `/calcet/box` (`title=..., accent=red|blue|teal|orange`). `proof*` không in khung đáy/nhãn chuẩn của `proof`.

#### `example`, `\solution[<parts>]`, `\exampledisplayend`, `remark`
- **Neo nguồn:** `[Source: calcet-boxes.sty :: L80–146]`
- **Mô tả:** `example` tự tăng bộ đếm `example` và đặt tam giác kết thúc ở cuối đoạn cuối; nếu ví dụ kết thúc bằng công thức display, đặt `\exampledisplayend` để đẩy tam giác vào đúng cuối công thức. Nếu không có đoạn văn nào nhận dấu kết thúc sẽ phát `\PackageWarning`.

#### `\marginbox[<dy>]{<text>}`, `\techmastery[<dy>]{<text>}`, `biography`, `\bioname`, `\bioyears`, `\biographyimage`, `\biographycredit`
- **Neo nguồn:** `[Source: calcet-boxes.sty :: L240–260]`
- **Mô tả:** Hộp lề tự động tránh đè; nếu bị đẩy lên khỏi đáy trang sẽ phát `\PackageWarning`. `biography` vẽ hộp tiểu sử nhà toán học nền `calcet-paleyellow`.

#### `calcettable[<kv>]{<cols>}{<body>}`, `calcetopentable[<kv>]{<cols>}{<body>}`, `\calcetfigure[<kv>]{<obj>}[<caption>]`, `\calcetfig`, `\widefigure`, `\marginfigure[<dy>]{<obj>}[<caption>]`, `\marginphoto[<dy>]{<w>}{<caption>}`
- **Neo nguồn:** `[Source: calcet-floats.sty :: L7–208]`
- **Key `/calcet/blk`:** `align`, `width`, `size` (`9`), `dir` (`u`), `caption` (`true`), `first` (`auto`). Nếu bảng bài tập đặt trước `\exercise` đầu tiên phát `\PackageError`. Thiếu ảnh `\marginphotoimage` vẽ khung xám và phát `\PackageWarning`.

#### `graphpanel[<kv>]` & `\calcetann{<expr>}{<label>}`
- **Neo nguồn:** `[Source: calcet-graphics.sty :: L27–30; calcet-math.sty :: L26]`
- **Key `/calcet/gp`:** `width`, `height`, `step`, `ox`, `oy`. `\calcetann` vẽ chú thích dưới biểu thức toán bằng `\underbrace`.

#### `quickcheck[<kv>]`, `quickcheckanswers`, `\qcanswer{<n>}{<ans>}`, `exerciseset[<kv>]`, `chapterreview[<kv>]`, `makingconnections[<kv>]`, `focusonconcepts`, `\exercise*[<opt>]`, `exparts`, `\expart`, `\exroman`, `\exgroup`, `\exfigure`, `\exblank`, `\exwriting`, `\exlegend`
- **Neo nguồn:** `[Source: calcet-exercises.sty :: L15–274]`
- **Key `/calcet/xsblk`:** `accent`, `title`.
- **Key `/calcet/exfig`:** `dx`, `dir`.
- **Ràng buộc:** `\exfigure` trước `\exercise` đầu tiên hoặc `focusonconcepts` ngoài khối bài tập sẽ phát `\PackageError`. `focusonconcepts` và `makingconnections` dùng `zref` 2-pass (lần đầu phát `\PackageWarning` nhắc chạy lại).

---

## PHẦN 6: KỊCH BẢN PHỐI HỢP THỰC CHIẾN (COMPOSITIONAL WORKFLOW RECIPES)

### 6.1. Kịch bản Chuẩn: Chương Giải tích có Opener, Theorem, Example, Margin Box & Exercises
```latex
% !TEX program = lualatex
\documentclass[screen, twoside, solutions=on, lang=english]{calcet}

\begin{document}
\mainmatter
\chapternote{Newton and Leibniz independently developed calculus.}
\chaptersummary{We study derivatives as instantaneous rates of change.}
\chapter{Differentiation}

\section{Derivatives and Rates of Change}
\sectionintro{The derivative measures how a function changes.}

\begin{theorem}[title={Power Rule}, accent=blue]
  If $n$ is any real number, then $\frac{d}{dx}(x^n) = n x^{n-1}$.
\end{theorem}

\marginbox{Keep track of negative exponents when applying the Power Rule.}

\begin{example}
  Differentiate $f(x) = x^3 - 4x$.
  \solution $f'(x) = 3x^2 - 4$.
\end{example}

\begin{exerciseset}
  \exgroup{1--2}{Find the derivative of each function.}
  \exercise Differentiate $y = x^5$.
  \exercise Differentiate $y = 2x^{-3}$.
\end{exerciseset}
\end{document}
```

### 6.2. Kịch bản Nâng cao: Tiếng Việt + `print` CMYK + `focusonconcepts` + `makingconnections`
```latex
% !TEX program = lualatex
\documentclass[print, twoside, lang=vietnamese, exset=newpage, trim=crop]{calcet}

\begin{document}
\mainmatter
\chapter{Tích phân}
\section{Nguyên hàm và Tích phân xác định}

\begin{chapterreview}
  \begin{focusonconcepts}
    \exercise Chứng minh $\int_a^b f(x)\,dx = F(b) - F(a)$.
  \end{focusonconcepts}
  \exercise Tính $\int_0^1 x^2\,dx$.
\end{chapterreview}

\begin{makingconnections}
  \exercise Liên hệ tích phân với diện tích hình phẳng và công cơ học.
\end{makingconnections}
\end{document}
```

---

## PHẦN 7: HƯỚNG DẪN TÙY BIẾN AN TOÀN, HOOKS & RANH GIỚI NỘI BỘ

1. **Tùy biến an toàn:** Dùng `\calcetsetup{...}` cho token SSOT, `\calcetsetlabel{...}{...}` cho nhãn ngôn ngữ, và `\blockaccent{red|blue|teal|orange}` cho màu nhấn khối.
2. **Ranh giới Internal Namespace (KHÔNG gọi trực tiếp):**
   * Toàn bộ macro/biến nội bộ mang tiền tố `\calcet@*` (VD: `\calcet@setmode`, `\calcet@defstart`, `\calcet@exstart`, `\calcet@mgplace`, `\calcet@xshead`, `\calcet@blkkeys`, `\calcet@sectionhead`, `\calcet@tochead`) và `\__calcet_*`.
   * Các bộ đếm nội bộ phụ trợ: `calcet@subsec`, `exnum`, `exfig`, `extab`.

---

## PHẦN 8: DANH MỤC CHẨN ĐOÁN, MÃ LỖI & XỬ LÝ SỰ CỐ (DIAGNOSTICS)

| Tệp nguồn & Dòng | Mức độ | Thông điệp chính xác | Nguyên nhân & Cách khắc phục |
| :--- | :--- | :--- | :--- |
| `calcet.cls` (`L9, L27, L50`) | Error / Warning | `LuaLaTeX or XeLaTeX is required`; `Options 'print' and 'screen' are mutually exclusive`; `Unknown option '...' ignored` | Chạy `lualatex`/`xelatex`; không truyền đồng thời `print` & `screen`; kiểm tra tên option. |
| `calcet-tokens.sty` (`L19`) | `PackageError` | `Token '#' is not defined` | Truy xuất token không có trong `calcet-tokens.sty`. |
| `calcet-helpers.sty` (`L15`) | `PackageError` | `Unknown accent '#1'` | Chỉ dùng `red`, `blue`, `teal`, hoặc `orange`. |
| `calcet-fonts.sty` (`L26, L65, L83`) | `PackageWarning` | Thiếu font `Formata` (lùi về `libre`), thiếu `smcp`, hoặc thiếu `TeX Gyre Termes Math` | Cài đặt font tương ứng hoặc chuyển về `fonts=libre`, `math=termes`. |
| `calcet-opener.sty` (`L37`) | `PackageWarning` | `The opener of chapter ... leaves no room for the first section` | Nội dung trang mở chương quá dài; `\section` đầu tự chuyển sang trang kế tiếp. |
| `calcet-boxes.sty` (`L107, L109, L182, L222`) | `PackageWarning` | Không có đoạn nhận dấu kết thúc `example`; patch `@outputpage`/`@makecol` thất bại; `margin item pushed above the page bottom` | Đặt văn bản hoặc `\exampledisplayend` đúng chỗ; giảm mật độ `marginbox`. |
| `calcet-exercises.sty` (`L101, L137, L155, L158, L276`) | Error / Warning | `Exercise ... taller than a column`; `\exfigure before the first \exercise`; `focusonconcepts outside an exercise block`; `Rerun to get Focus/Making Connections` | Đặt `\exfigure` sau `\exercise`; đặt `focusonconcepts` trong khối bài tập; biên dịch lại 2 lần cho `zref`. |
| `calcet-floats.sty` (`L45, L87, L121, L213`) | Error / Warning | `A table of an exercise block before the first \exercise`; `first column is not l, c or r`; `table is wider than width`; `Margin photo not found` | Đặt bảng bài tập sau `\exercise`; chỉnh `widths`; kiểm tra đường dẫn ảnh `\marginphotoimage`. |

---

## PHẦN 9: NHẬT KÝ ĐỐI SOÁT SPEC vs. CODE & BẢO TOÀN ĐỘ KHỚP (RECONCILIATION LOG)

* **Nguồn đối soát:** `src/calcet.cls`, 18 mô-đun `src/modules/calcet-*.sty`, các tệp `docs/frozen-api-M1.md`..`M7.md`, `docs/adr/ADR-register-addendum.md`, và `docs/QA-audit-2026-11-26.md`.
* **Điểm chốt kỹ thuật:**
  * `ADR-06`: Một màu đen duy nhất `COL-04` (`calcet-black` CMYK `0,0,0,1` / HEX `#231F20`, `COL-05` làm alias `calcet-gray0`).
  * `ADR-12`: `proof` dùng chung khung hộp với `definition`/`theorem`, bổ sung `proof*` không nhãn chuẩn.
  * `ADR-13`: Tiêu đề `\section` nhiều dòng tự động căn lề dưới dòng đầu theo pitch `TYP-SEC`.
  * `ADR-22`: Chế độ `screen` tự động ghi đè màu CMYK bằng các mã HEX RGB đã đo từ bản mẫu.
* **Trạng thái:** Đồng bộ 100% giữa mã nguồn thực tế (`v0.1.0`) và các đặc tả `frozen-api-M1`..`M7` / `QA-audit`.

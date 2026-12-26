# TÀI LIỆU THAM CHIẾU API: `ib-physics` (`book-11`)

> **Trạng thái tài liệu:** Chuẩn sản xuất (`Code-Is-Truth & Zero-Drift`).  
> **Nguồn chân lý mã nguồn:** `src/ib-physics.cls` (`v1.0`, Phase 12) cùng 21 mô-đun `src/modules/ibp-*.sty`.  
> **Hồ sơ đặc tả tham chiếu:** `design/IB_Physics_Master_Blueprint.md` và `design/IB_Physics_Deviation_Report.md`.

---

<!-- API-CANONICAL-MAP:START -->
> **Hồ sơ chuẩn hóa:** Mã dự án `book-11` · Gói/Lớp `ib-physics` · Loại: Class (`.cls`) · Engine: LuaLaTeX · Tiền tố API: `\ib...`

### Bảng Ánh xạ 9 Nhóm Chức năng Chuẩn (Canonical API Map)

| Nhóm chức năng chuẩn | Lệnh / Môi trường tương ứng trong gói |
| :--- | :--- |
| 1. Cấu hình động (`setup`) | `\ibSetChapterColors`, `\ibSetChapterSquare`, `\ibDeclareType` |
| 2. Trang bìa / Đầu sách (`frontmatter` / `cover`) | `\ibFrontMatterHeads`, `\ibtocentry`, `\ibindexstyle` |
| 3. Mở chương / Chủ đề / Đề thi (`opener`) | `\ibchapter`, `\ibChapterHeads`, `\ibanschapter` |
| 4. Mục tiêu / Yêu cầu cần đạt (`objectives`) | `ibessential` |
| 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`) | `\ibWithMarginCaption` |
| 6. Ví dụ mẫu (`example`) | `ibExample` |
| 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`) | `ibQuestions`, `ibExamSection`, `\ibExamHead`, `\ibexampaper` |
| 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`) | `ibSolution`, `\ibkey`, `\ibkeygrid` |
| 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`) | `\ibMargin`, `\ibglnote`, `\ibToKLead`, `\ibtocnote` |
<!-- API-CANONICAL-MAP:END -->

## PHẦN 1: TỔNG QUAN HỆ THỐNG, KIẾN TRÚC & QUICK START

### 1.1. Thông tin định danh
* **Tên lớp tài liệu (Document Class):** `ib-physics` (`2026-11-28 v1.0 IB Physics (phase 12)`), kế thừa `book` (`twoside, openany`).
* **Loại hệ thống:** **Loại A — Lớp Thiết kế Sách Giáo khoa Vật lý IB (Textbook Design System)** đạt độ khớp hình học cấp pixel (`1 px = 612/1569 bp` theo chuẩn `CAL-A`).
* **Phạm vi ứng dụng:** Sách giáo khoa *Physics for the IB Diploma* gồm mục lục tùy biến, trang mở chương & front-matter (`\ibchapter`, `\ibfmtitle`, `ibessential`), cột lề rộng bên trái chứa icon/chú thích/thanh `Nature of Science` (`ibNoS`), hệ thống hộp sư phạm (`ibQuestions`, `ibExample`, `ibSolution`, `ibToK`, `ibPanel`, `ibBandBox`), chế độ đặt hình/bảng `M1`–`M6`, phần đề thi `ibExamSection`, và phần hậu truyện `ibBackColumns` (Glossary, Index, Credits, Answers).

### 1.2. Yêu cầu Môi trường & Đồ thị Phụ thuộc
* **Engine hỗ trợ:** **LuaLaTeX** hoặc **XeLaTeX** (bắt buộc bởi `ibp-fonts.sty`; biên dịch bằng `pdfLaTeX` sẽ dừng với `\PackageError{ibp-fonts}{Can LuaLaTeX hoac XeLaTeX}`).
* **Thứ tự nạp 21 mô-đun cố định trong `ib-physics.cls`:**
  1. `ibp-core` $\to$ `ibp-colors` $\to$ `ibp-geometry` $\to$ `ibp-fonts` $\to$ `ibp-pagestyle`
  2. `ibp-spacing` $\to$ `ibp-headings` $\to$ `ibp-lists` $\to$ `ibp-margin` $\to$ `ibp-captions`
  3. `ibp-boxes` $\to$ `ibp-math` $\to$ `ibp-tables` $\to$ `ibp-figures` $\to$ `ibp-plots`
  4. `ibp-openers` $\to$ `ibp-toc` $\to$ `ibp-exam` $\to$ `ibp-refmatter` $\to$ `ibp-answers` $\to$ `ibp-compat`
* **Tùy chọn truyền nền:** `\PassOptionsToPackage{fleqn}{amsmath}` được nạp trước `\LoadClass[twoside,openany]{book}`.

### 1.3. Bản đồ Kiến trúc Mô-đun (21 Mô-đun)
| Mô-đun | Vai trò kiến trúc |
| :--- | :--- |
| `ibp-core.sty` | Tùy chọn hệ thống (`\DeclareKeys[ibp]`), bộ chuyển đổi đơn vị `\ibbp`, `\ibpx`, `\ibPtNum`, cờ kiểm tra `\IfIbCompatTF`, `\IfIbOpenerSourceTF`. |
| `ibp-colors.sty` | 29 mã màu `ibWhite`..`ibGridMajor` (`COL-00`–`COL-29`), chu kỳ màu 8 chương `\ibCycle`, `\ibSetChapterColors`. |
| `ibp-geometry.sty` | Khổ trang `612×792.56 bp`, cột lề `100.6 bp` + cột chữ `395.2 bp`, `ibFullBlock`, `ibColumns{2|3}`, lưới `draftgrid`. |
| `ibp-fonts.sty` | Kiểm tra engine Xe/LuaTeX, hệ thống token chữ `\ibDeclareType` / `\ibType{TYP-*}`, `\ibtrack`. |
| `ibp-pagestyle.sty` | Running head `ibmain`, `ibfm`, `ibfmdouble`, đặt trang `\ibFrontMatterHeads`, `\ibChapterHeads`, `\ibSectionHead`, `\ibExamHead`. |
| `ibp-spacing.sty` | Nhịp dọc (`\ibLead`, `\ibBoxLeadValue`, `\ibPreHtwo`..`Hfour`, `\ibPreSection`), `\ibVS`, `\ibNoIndentNext`. |
| `ibp-headings.sty` | Tiêu đề `\ibsection`, `\ibHtwo`, `\ibHthree`, `\ibHfour`. |
| `ibp-lists.sty` | Danh sách `ibbullets` với ô vuông màu chương `\ibBulletSquare`. |
| `ibp-margin.sty` | Neo tọa độ `zref` 2-pass cho đối tượng lề (`\ibMargin`, `\ibglobe`, `\ibgears`, `\ibhand`) và thanh `ibNoS` kéo dài giữa 2 trang. |
| `ibp-captions.sty` | Chú thích lề `\ibWithMarginCaption`, `\ibWithCaptionBelow`, `\ibMarginCaptionAtBaseline`. |
| `ibp-boxes.sty` | Hộp `ibQuestions`, `ibExample`, `ibSolution`, `ibToK`, `ibPanel`, `ibBandBox`, `\ibkey`. |
| `ibp-math.sty` | Phân số `\ibfrac`, vectơ `\ibvec`, công thức căn lề `\ibEq`, `\ibBoxEq`, `\ibBandEq`, kẹp chiều cao công thức. |
| `ibp-tables.sty` | Môi trường `ibtable` với preset `compact`, `relaxed`, `exam` và `\ibhshift`. |
| `ibp-figures.sty` | Cơ chế đặt hình/bảng `M1`–`M6` (`\ibfigure`, `\ibtablefloat`, `\ibfigurepair`, `\ibtablepair`, `ibfigureside`, `\ibPlaceholder`, `\ibpart`). |
| `ibp-plots.sty` | Màu đồ thị `ibPlot*`, điểm/chữ thập sai số `\iberrorpoint`, `\iberrorcross`. |
| `ibp-openers.sty` | Trang mở chương `\ibchapter`, trang mở front-matter `\ibfmtitle`, hộp mục tiêu `ibessential`. |
| `ibp-toc.sty` | Mục lục `\tableofcontents`, `\ibtocentry`, `\ibtocgroup`, `\ibtocoption`, `\ibtocbreak`, `ibtoclist`, `\iburl`. |
| `ibp-exam.sty` | Phần đề thi cuối chương `ibExamSection`, `\ibexampaper`, `\ibexamfigure`, `\ibexamtable`, `\ibcredit`, `\ibexambreak`. |
| `ibp-refmatter.sty` | Hậu truyện `ibBackColumns`, `\ibbackmattertitle`, Glossary (`\gl`, `\ibglsub`, `\ibglletter`, `\ibglnote`), Index (`\ibix*`), Credits (`ibcredits`). |
| `ibp-answers.sty` | Phần đáp án: `\ibanschapter`, `\ibpaper`, `\ans`, `\ansi`, `\ansline`, `\ansdot`, `\ansbullet`, `\anstwo`, `\ibkeygrid`. |
| `ibp-compat.sty` | Khôi phục sai lệch nguồn gốc (`\ibcompat{toc-double-head}`, `\ibblankpage`, `\ps@ibcompatblank`). |

### 1.4. Ví dụ Tối thiểu Chạy ngay (MWE)
```latex
% !TEX program = lualatex
\documentclass{ib-physics}

\begin{document}
\ibchapter{Measurements and uncertainties}
\begin{ibessential}
  \item Physics is an experimental science based on precise measurement.
  \item Every measurement carries an associated uncertainty.
\end{ibessential}

\ibsection{1.1}{Measurements in physics}
\ibhand Systematic and random errors affect experimental accuracy in distinct ways.

\begin{ibQuestions}
  \item State the SI base unit of mass.
\end{ibQuestions}
\end{document}
```

---

## PHẦN 2: TÙY CHỌN KHỞI TẠO & CẤU HÌNH TOÀN CỤC (OPTIONS & CASCADE)

### 2.1. Bảng 100% Class & Core Options (`ib-physics.cls` & `ibp-core.sty`)
Mọi tùy chọn có dấu `=` (hoặc `compat-source`, `draftgrid`) được `ib-physics.cls` chuyển xuống `ibp-core.sty` (`\DeclareKeys[ibp]`); các tùy chọn khác không có `=` được chuyển tiếp cho lớp `book`:

| Tên tùy chọn | Kiểu / Giá trị | Mặc định | Tác dụng & Ràng buộc | Neo nguồn |
| :--- | :--- | :--- | :--- | :--- |
| `scale` | Số thực (`fp`) | `1` (`CAL-A`) | Hệ số tỷ lệ toàn cục nhân vào `\ibbp`, `\ibpx` và `\ibPtNum`. | `ibp-core.sty` (`L16, L28`) |
| `bodyheight` | Chuỗi px (`tl`) | `682` (`R-04`) | Chiều cao vùng chữ tham chiếu tính bằng px. | `ibp-core.sty` (`L17, L27`) |
| `compat-source` | `true` \| `false` (default `true`) | `false` | Bật chế độ tương thích với các bất quy tắc của sách gốc (VD: header đôi trang `v`). Kiểm tra bằng `\IfIbCompatTF`. | `ibp-core.sty` (`L18–19`) |
| `opener-parity` | `source` \| `grid` | `source` (`R-03`) | Chế độ parity của trang mở chương. Kiểm tra bằng `\IfIbOpenerSourceTF`. | `ibp-core.sty` (`L20–21, L29`) |
| `fonts` | `substitute` \| `original` | `substitute` (`R-02`) | `substitute` dùng bộ font thay thế; chọn `original` sẽ kích hoạt lỗi `[ibp: no-original-fonts]` do font gốc chưa công bố tên (`WL-02`). | `ibp-core.sty` (`L22–23, L30, L60`) |
| `draftgrid` | `true` \| `false` (default `true`) | `false` | Vẽ lưới tọa độ px/bp lên nền mọi trang (`shipout/background`) để kiểm định vị trí. | `ibp-core.sty` (`L24–25`), `ibp-geometry.sty` (`L120`) |

### 2.2. Lệnh Cấu hình & Thứ tự Ưu tiên (Configuration Cascade)
1. **Class/Core Options (`\documentclass[...]{ib-physics}`)** $\to$
2. **Đặt màu chương & chế độ tương thích:** `\ibSetChapterColors{<n>}`, `\ibSetChapterSquare{<n>}{<color>}`, `\ibcompat{toc-double-head=true|false}` $\to$
3. **Tùy biến cục bộ trên từng lệnh/môi trường:** `\ibfigure[mode=..., before=..., ...]{...}{...}`, `\begin{ibtable}[compact|relaxed|exam]`, `\begin{ibQuestions}[...]`, `\begin{ibNoS}[Label][Width]{...}`.

---

## PHẦN 3: NỀN TẢNG HỆ THỐNG — DESIGN TOKENS (SSOT)

### 3.1. Hệ Đơn vị Quy đổi Pixel-Exact (`ibp-core.sty`)
* **Hằng số quy đổi:** `1 px = 612 / 1569 bp` (`\c_ibp_bp_per_px_fp`, ảnh gốc rộng `1569 px`).
* **3 hàm mở rộng được (`Expandable`):**
  * `\ibbp{<num>}`: Trả về `<dimen>` theo `bp` đã nhân `\g_ibp_scale_fp` (chuyển sang `pt` nội bộ `72.27/72`).
  * `\ibpx{<num>}`: Quy đổi trực tiếp số đo `px` trên ảnh gốc sang `<dimen>`.
  * `\ibPtNum{<num>}`: Trả về **số thuần** (không đơn vị, làm tròn 4 chữ số thập phân) phục vụ `\fontsize`.

### 3.2. Bảng Màu Công khai (`ibp-colors.sty` & `ibp-plots.sty`)
* **Màu cơ bản:** `ibWhite` (`#FFFFFF`), `ibBlack` (`#000000`), `ibGray` (`#6E6F73`).
* **Chu kỳ 8 chương (`ibC1`..`ibC8`):** `#67B52D`, `#009A3C`, `#009DB0`, `#005EB0`, `#615BA5`, `#682B88`, `#B10015`, `#E95815` (chọn tự động qua `\ibCycle{n}` và gán vào `ibChapter`, `ibRuleColor`, `ibChSquare`).
* **Màu chức năng (`COL-11`..`COL-29`):**
  * `ibURL` / `ibCyan` (`#009EE7`), `ibNoS` (`#4BAD32`), `ibSkills` (`#F18308`), `ibNameGray` (`#5B5B5E`), `ibCapRed` (`#E0001B`), `ibKey` (`#0084D5`), `ibCiSquare` (`#93C975`), `ibToK` (`#EE750C`), `ibToKFill` (`#FFFBC1`), `ibPanel` (`#9E007D`), `ibPanelFill` (`#EEDDED`), `ibBand` (`#D2E7BE`), `ibHand` (`#774E9C`), `ibWE` (`#222282`), `ibWEFill` (`#D2D0E8`), `ibQFill` (`#D5EFFC`), `ibQRule` (`#8EC2E7`), `ibGridMinor` (`#A3A3A3`), `ibGridMajor` (`#818183`), `ibGlobe` (`= ibC4`), `ibEssential` (`= ibC8`).
* **Màu đồ thị (`ibp-plots.sty`):** `ibPlotMajor` (`#3FA3DF`), `ibPlotMinor` (`#8CCBEE`), `ibPlotRed` (`#E0001B`), `ibPlotBlue` (`#2B95D9`), `ibPlotGreen` (`#2EA32E`), `ibPlotShade` (`#CDE6C8`).

### 3.3. Hình học Trang & Nhịp Dọc (`ibp-geometry.sty`, `ibp-spacing.sty`)
* **Khổ giấy:** `\ibPaperW = 612bp`, `\ibPaperH = 792.56bp`, `\ibInner = 51.5bp`, `\ibOuter = 64.4bp`, `\ibBlockW = 495.8bp`, `\ibTextOff = 100.6bp`, `\ibTextW = 395.2bp`, `\ibTabW = 90.1bp`, `\ibTabGap = 11.3bp`, `\ibPageAxis = 459.5bp`, `\ibTopMargin = 67.3bp`, `\ibTopSkip = 10.7bp`, `\ibParIndent = 14.2bp`.
* **Nhịp dọc:** `\ibLeadValue = 12.125`, `\ibBoxLeadValue = 10.12`, `\ibListSkip = 3bp`, `\ibListAfter = 6bp`, `\ibPreHtwo = 10bp`, `\ibPreHthree = 7bp`, `\ibPreHfour = 9bp`, `\ibPostHead = 3bp`, `\ibPreSection = 24bp`, `\ibPostSection = 2.6bp`.
* **Hằng số px Hình & Bảng (`ibp-figures.sty`, `ibp-tables.sty`):** `\ibFloatBeforePx = 26`, `\ibFloatAfterPx = 43`, `\ibSideCapGapPx = 19.5`, `\ibPairFullPx = 636`, `\ibPairColumnPx = 542`, `\ibSideSplitPx = 238`, `\ibSideGapPx = 25`, `\ibSideTopPx = 15`, `\ibTabColumnPx = 1013`, `\ibTabFullPx = 1255`, `\ibTabPairPx = 613`.

---

## PHẦN 4: MA TRẬN BAO PHỦ & TRA CỨU NHANH 100% PUBLIC API (QUICK INDEX)

| Symbol / Môi trường | Loại | Nhóm chức năng | Cú pháp rút gọn | Mô tả 1 dòng | File nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\ibbp`, `\ibpx`, `\ibPtNum`, `\ibScaleValue`, `\IfIbCompatTF`, `\IfIbOpenerSourceTF` | Cmd | Core & Units | `\ibpx{132}` | Quy đổi `bp`/`px`/`pt` và kiểm tra cờ hệ thống | `ibp-core.sty` |
| `\ibCycle`, `\ibSetChapterSquare`, `\ibSetChapterColors`, `\ibSetNeutralColors` | Cmd | Colors | `\ibSetChapterColors{1}` | Tính chu kỳ màu chương và đặt bộ màu trung tính/chương | `ibp-colors.sty` |
| `ibFullBlock`, `ibColumns`, `\ibRagged`, `\ibHeadShift` | Env / Cmd | Geometry | `\begin{ibColumns}{2}...\end{ibColumns}` | Khối tràn toàn bề rộng `495.8bp` và lưới 2 hoặc 3 cột | `ibp-geometry.sty` |
| `\ibDeclareType`, `\ibType`, `\ibtrack`, `\normalsize` | Cmd | Fonts | `\ibType{TYP-BODY}` | Đăng ký/gọi token chữ và đặt letter-spacing | `ibp-fonts.sty` |
| `\ibFrontMatterHeads`, `\ibBackMatterHeads`, `\ibChapterHeads`, `\ibSectionHead`, `\ibExamHead`, `\ibCompatDoubledHead` | Cmd | Page Style | `\ibChapterHeads{1}{Title}` | Điều khiển running head và màu theo phân vùng sách | `ibp-pagestyle.sty` |
| `\ibVS`, `\ibNoIndentNext` | Cmd | Spacing | `\ibVS{\ibListSkip}` | Nhảy khoảng dọc chuẩn và bỏ thụt đầu dòng kế tiếp | `ibp-spacing.sty` |
| `\ibsection`, `\ibHtwo`, `\ibHthree`, `\ibHfour` | Cmd | Headings | `\ibsection{1.1}{Title}` | Tiêu đề mục đánh số và 3 cấp tiểu mục | `ibp-headings.sty` |
| `ibbullets`, `\ibBulletSquare` | Env / Cmd | Lists | `\begin{ibbullets}...\end{ibbullets}` | Danh sách gạch đầu dòng ô vuông màu chương | `ibp-lists.sty` |
| `\ibMargin`, `\ibglobe`, `\ibgears`, `\ibhand`, `ibNoS`, `\ibNoSStem`, `\ibIconTop` | Cmd / Env | Margin Objects | `\ibglobe`, `\begin{ibNoS}{...}\end{ibNoS}` | Icon lề trái (zref 2-pass) và thanh `Nature of Science` | `ibp-margin.sty` |
| `\ibWithMarginCaption`, `\ibWithCaptionBelow`, `\ibMarginCaptionAtBaseline`, `\ibCaptionColor` | Cmd | Captions | `\ibWithMarginCaption{cap}{obj}{}` | Chú thích lề ô vuông màu hoặc chú thích dưới đối tượng | `ibp-captions.sty` |
| `ibQuestions`, `ibExample`, `ibSolution`, `ibToK`, `ibPanel`, `ibBandBox`, `\ibToKLead`, `\ibBoxIndent`, `\ibkey` | Env / Cmd | Content Boxes | `\begin{ibExample}...\end{ibExample}` | 6 loại hộp sư phạm chuẩn màu + định dạng thuật ngữ | `ibp-boxes.sty` |
| `\ibfrac`, `\ibvec`, `\ibEq`, `\ibBoxEq`, `\ibBandEq`, `\textsuperscript` | Cmd | Math | `\ibEq{E = mc^2}` | Phân số chuẩn, vectơ đậm đứng, công thức căn lề & kẹp cao | `ibp-math.sty` |
| `ibtable`, `\ibhshift` | Env / Cmd | Tables | `\begin{ibtable}[compact]{cc}{A & B}` | Bảng chuẩn preset `compact` / `relaxed` / `exam` | `ibp-tables.sty` |
| `\ibfigure`, `\ibtablefloat`, `\ibfigurepair`, `\ibtablepair`, `ibfigureside`, `\ibmargincaptionhere`, `\ibPlaceholder`, `\ibpart` | Cmd / Env | Figures | `\ibfigure[mode=M1]{fig}{cap}` | Đặt hình/bảng theo 6 chế độ `M1`–`M6` và cặp song song | `ibp-figures.sty` |
| `\iberrorpoint`, `\iberrorcross`, `\ibcrosscap`, `\ibcrossline` | Cmd | Plots | `\iberrorpoint{x}{y}{dx}{dy}` | Điểm dữ liệu kèm thanh sai số trên trục `pgfplots` | `ibp-plots.sty` |
| `\ibchapter`, `\ibfmtitle`, `ibessential` | Cmd / Env | Openers | `\ibchapter{Measurements}` | Trang mở chương / front-matter và hộp ý chính `Essential idea` | `ibp-openers.sty` |
| `\tableofcontents`, `\ibtocentry`, `\ibtocentrypage`, `\ibtocgroup`, `\ibtocnote`, `\ibtocoption`, `\ibtocappendix`, `\ibtocplain`, `\ibtocbreak`, `ibtoclist`, `\iburl` | Cmd / Env | Contents | `\ibtocgroup{Core}` | Mục lục chính và các lệnh chèn nhóm/ghi chú/ngắt trang TOC | `ibp-toc.sty` |
| `ibExamSection`, `\ibexampaper`, `\ibexamadjust`, `\ibexamfigure`, `\ibexamtable`, `\ibcredit`, `\ibexambreak` | Env / Cmd | Exam | `\begin{ibExamSection}...\end{ibExamSection}` | Phần câu hỏi thi cuối chương, bảng/hình thi & ghi nguồn | `ibp-exam.sty` |
| `\ibbackmattertitle`, `ibBackColumns`, `\gl`, `\ibglsub`, `\ibglletter`, `\ibglnote`, `\ibgllevel`, `\ibix`, `\ibixsub`, `\ibixsee`, `\ibixletter`, `\ibindexstyle`, `\ibbmsub`, `ibackpar`, `ibcredits`, `\ibcreditsep`, `\ibcreditentry`, `\ibcreditalso` | Cmd / Env | Ref Matter | `\begin{ibBackColumns}{3}...\end{ibBackColumns}` | Hậu truyện 2/3 cột: Glossary, Index, Acknowledgements, Credits | `ibp-refmatter.sty` |
| `\ibanschapter`, `\ibansnumalign`, `\ibpaper`, `\ans`, `\ansi`, `\ansline`, `\ansdot`, `\ansbullet`, `\anstwo`, `\ibkeygrid` | Cmd | Answers | `\ans{1}{a}{4.2 m}` | Trình bày trang đáp án theo chương, Paper và lưới trắc nghiệm | `ibp-answers.sty` |
| `\ibcompat`, `\ibblankpage` | Cmd | Compat | `\ibcompat{toc-double-head=true}` | Bật/tắt các ngoại lệ tương thích sách gốc | `ibp-compat.sty` |

---

## PHẦN 5: ĐẶC TẢ CHI TIẾT PUBLIC API (DETAILED REFERENCE)

### 5.1. Lõi, Màu sắc, Hình học & Nhịp điệu (`ibp-core`, `ibp-colors`, `ibp-geometry`, `ibp-fonts`, `ibp-pagestyle`, `ibp-spacing`, `ibp-lists`, `ibp-headings`)

#### `\ibbp{<num>}`, `\ibpx{<num>}`, `\ibPtNum{<num>}`
- **Neo nguồn:** `[Source: ibp-core.sty :: L42–50]`
- **Đặc tính TeX:** `Expandable` • `Pure`
- **Mô tả:** Quy đổi trực tiếp số đo `bp` hoặc `px` (trên ảnh 1569 px) thành `<dimen>` đã nhân tỷ lệ `\g_ibp_scale_fp`; `\ibPtNum` trả về số thực thuần cho `\fontsize`.

#### `ibFullBlock` & `ibColumns{<2|3>}`
- **Neo nguồn:** `[Source: ibp-geometry.sty :: L53, L84]`
- **Mô tả:** `ibFullBlock` mở rộng vùng chữ sang cả cột lề trái (`\ibBlockW = 495.8bp`). `ibColumns{n}` chỉ chấp nhận `n=2` hoặc `n=3`; giá trị khác phát `\PackageError{ibp-geometry}{ibColumns chi nhan 2 hoac 3}`.

#### `\ibsection[<pre-skip>]{<num>}{<title>}`, `\ibHtwo{<title>}`, `\ibHthree{<title>}`, `\ibHfour{<title>}`
- **Neo nguồn:** `[Source: ibp-headings.sty :: L35–56]`
- **Mô tả:** `\ibsection` đặt tiêu đề mục `N.M` (khoảng trống trước mặc định `\ibPreSection = 24bp`); `\ibHtwo`, `\ibHthree`, `\ibHfour` là 3 cấp tiểu mục với leading và khoảng trước/sau khóa cứng theo `VR-20`, `VR-22`, `VR-35`.

#### `ibbullets` & `\ibBulletSquare`
- **Neo nguồn:** `[Source: ibp-lists.sty :: L12, L23]`
- **Mô tả:** Danh sách không đánh số dùng ô vuông `5.85bp` màu `ibChapter`, tự động bỏ thụt đầu dòng ở đoạn văn ngay sau danh sách (`\ibNoIndentNext`).

---

### 5.2. Đối tượng Lề, Chú thích & Hộp Sư phạm (`ibp-margin`, `ibp-captions`, `ibp-boxes`)

#### `\ibMargin{<tikz-or-box>}`, `\ibglobe[<x>][<y>]`, `\ibgears[<x>][<y>]`, `\ibhand[<x>][<y>]`
- **Neo nguồn:** `[Source: ibp-margin.sty :: L74–91]`
- **Mô tả:** Đặt biểu tượng vào cột lề trái theo tọa độ `zref` (`2-pass`; nếu chưa đủ pass biên dịch sẽ phát `PackageWarningNoLine`). Giá trị mặc định `x`: `\ibglobe` (`-39`), `\ibgears` (`-25`), `\ibhand` (`-32`); `y` mặc định `\ibIconTop` (`-19`).

#### `ibNoS[<title>][<width>]{<ref-id>}` & `\ibNoSStem{<bp>}`
- **Neo nguồn:** `[Source: ibp-margin.sty :: L164, L203]`
- **Mô tả:** Khối *Nature of Science* (tiêu đề mặc định `Nature of Science`, rộng `\ib@nosboxwidth = 237 px`). Thanh dọc màu `ibNoS` (`#4BAD32`) tự kéo dài tới baseline cuối cùng nhờ `zref` `{#3}`. Nếu khối kéo dài qua 2 trang (hơn 2 trang), phát `\PackageWarning{ibp-margin}{ibNoS dai qua 2 trang: thieu thanh o trang giua}`.

#### `\ibWithMarginCaption{<cap>}{<obj>}{<extra>}`, `\ibWithCaptionBelow{<cap>}{<obj>}{<extra>}`, `\ibMarginCaptionAtBaseline{<cap>}{<obj>}`
- **Neo nguồn:** `[Source: ibp-captions.sty :: L47–75]`
- **Mô tả:** Đặt chú thích kèm ô vuông màu `\ibCaptionColor` (mặc định `ibCapRed`; tự đổi sang cyan khi ở trong hộp `ibExample` / `ibQuestions`).

#### Hộp Nội dung (`ibQuestions`, `ibExample`, `ibSolution`, `ibToK`, `ibPanel`, `ibBandBox`, `\ibkey`)
- **Neo nguồn:** `[Source: ibp-boxes.sty :: L128–287]`
- **Mô tả:**
  * `ibQuestions[+<header-text>]`: Hộp câu hỏi nền `ibQFill` (cho phép ngắt trang `ibbreak`), tự đánh số `ibq` và đồng bộ độ rộng nhãn số qua `.aux`.
  * `ibExample[<tcolorbox-opts>]`: Hộp *Worked example* viền `ibWE`, tăng `ibexample`. Bên trong dùng `ibSolution[<opts>]` (nền `ibWEFill`) và `\ibBoxIndent`.
  * `ibToK[<opts>]{<title>}`: Hộp *Theory of Knowledge* nền `ibToKFill` (`#FFFBC1`), dùng `\ibToKLead{<text>}` cho câu dẫn.
  * `ibPanel{<label>}{<title>}`: Panel lề trái tràn mép (`ibPanelFill`), hỗ trợ ngắt trang.
  * `ibBandBox[<kind>]`: Hộp dải màu (`eq`, `def`, ...), nền `ibBand`.
  * `\ibkey{<term>}`: Tô nhấn thuật ngữ theo `TYP-KEYTERM`.

---

### 5.3. Toán học, Bảng biểu, Hình vẽ & Đồ thị (`ibp-math`, `ibp-tables`, `ibp-figures`, `ibp-plots`)

#### `\ibfrac{<a>}{<b>}`, `\ibvec{<v>}`, `\ibEq[<indent>]{<math>}`, `\ibBoxEq[<indent>]{<math>}`, `\ibBandEq{<math>}`
- **Neo nguồn:** `[Source: ibp-math.sty :: L75–249]`
- **Mô tả:** `\ibfrac` giữ phân số hiển thị rõ trong môi trường display; `\ibvec` in chữ đậm đứng (`\symbfup`); `\ibEq` (mặc định thụt `\ibParIndent`), `\ibBoxEq` (mặc định thụt `39 px`) và `\ibBandEq` căn công thức và tự động bù khoảng đứng khi tử/mẫu cao vượt ngưỡng (`\ib@tallht`, `\ib@talldp`).

#### `ibtable[<preset>]{<col-spec>}{<body>}`
- **Neo nguồn:** `[Source: ibp-tables.sty :: L129]`
- **Mô tả:** Môi trường bảng chuẩn hóa. `[#1]` nhận `compact`, `relaxed` (mặc định), hoặc `exam`. Dùng `\ibhshift{<px>}` để dịch ngang trong ô/tiêu đề.

#### `\ibfigure[<kv>]{<fig>}{<cap>}`, `\ibtablefloat`, `\ibfigurepair`, `\ibtablepair`, `ibfigureside`, `\ibPlaceholder{<w>}{<h>}`, `\ibpart[<color>]{<label>}{<obj>}`
- **Neo nguồn:** `[Source: ibp-figures.sty :: L45–238]`
- **Key `ibfig`:** `mode` (`M1` | `M2` | `M3` cho `\ibfigure`/`\ibtablefloat`; sai mode phát `\PackageError`), `before` (`26`), `after` (`43`), `shift` (`0`), `span` (`full`), `offset`, `split` (`238`), `gap` (`25`), `drop` (`0`). `ibfigureside` dùng cho chế độ cạnh nhau (`M4`–`M6`).

#### `\iberrorpoint{<x>}{<y>}{<dx>}{<dy>}`, `\iberrorcross{<x>}{<y>}{<dx>}{<dy>}`
- **Neo nguồn:** `[Source: ibp-plots.sty :: L82–104]`
- **Mô tả:** Vẽ điểm dữ liệu kèm thanh sai số 2 chiều trên hệ trục `pgfplots` (`axis cs:`), độ dài mũ thanh `\ibcrosscap = 7` và độ dày `\ibcrossline = 2.2`.

---

### 5.4. Trang Mở Chương, Mục lục, Đề thi, Hậu truyện & Đáp án (`ibp-openers`, `ibp-toc`, `ibp-exam`, `ibp-refmatter`, `ibp-answers`, `ibp-compat`)

#### `\ibchapter[<short>]{<title>}`, `\ibfmtitle[<short>]{<title>}`, `ibessential`
- **Neo nguồn:** `[Source: ibp-openers.sty :: L66–135]`
- **Mô tả:** Vẽ khối màu mở chương / front-matter trên nền trang. `ibessential` trình bày khối *Essential idea* màu `ibEssential` (`ibC8`) ngay đầu chương.

#### Nhóm Mục lục (`ibp-toc.sty`)
- **Lệnh chính:** `\tableofcontents`, `\ibtocentry{<title>}`, `\ibtocentrypage{<title>}{<page>}`, `\ibtocgroup[<skip>]{<title>}`, `\ibtocnote{<text>}`, `\ibtocoption{<label>}`, `\ibtocappendix[<label>]`, `\ibtocplain{<text>}`, `\ibtocbreak`, `ibtoclist`, `\iburl{<url>}`.

#### Nhóm Đề thi (`ibp-exam.sty`)
- **Môi trường & Lệnh:** `ibExamSection[<title>]` (mặc định `Examination questions -- a selection`), `\ibexampaper{<paper-name>}`, `\ibexamadjust{<px>}`, `\ibexamfigure[<before>][<after>]{<fig>}`, `\ibexamtable{<table>}`, `\ibcredit{<source>}`, `\ibexambreak`.

#### Nhóm Hậu truyện & Đáp án (`ibp-refmatter.sty`, `ibp-answers.sty`, `ibp-compat.sty`)
- **Hậu truyện:** `\ibbackmattertitle[<short>]{<title>}`, `ibBackColumns[<opts>]{<2|3>}`, Glossary (`\gl{<term>}{<def>}`, `\ibglsub`, `\ibglletter`, `\ibglnote`, `\ibgllevel`), Index (`\ibix`, `\ibixsub`, `\ibixsee`, `\ibixletter`, `\ibindexstyle`), Credits (`\ibbmsub`, `ibackpar`, `ibcredits`, `\ibcreditentry`, `\ibcreditalso`).
- **Đáp án:** `\ibanschapter[<opts>]{<num>}{<title>}`, `\ibansnumalign{<align>}`, `\ibpaper[<opts>]{<paper>}`, `\ans{<q>}{<part>}{<ans>}`, `\ansi{<q>}{<part>}{<sub>}{<ans>}`, `\ansline[<col>]{<text>}`, `\ansdot`, `\ansbullet[<col>]{<text>}`, `\anstwo[<w>]{<q1>}{<p1>}{<a1>}{<p2>}{<a2>}`, `\ibkeygrid[<opts>]{<items>}`.
- **Tương thích (`ibp-compat.sty`):** `\ibcompat{toc-double-head=true|false}`, `\ibblankpage`.

---

## PHẦN 6: KỊCH BẢN PHỐI HỢP THỰC CHIẾN (COMPOSITIONAL WORKFLOW RECIPES)

### 6.1. Kịch bản Chuẩn: Chương sách có `ibNoS`, `ibExample`, `ibQuestions` và `ibExamSection`
```latex
% !TEX program = lualatex
\documentclass{ib-physics}

\begin{document}
\ibchapter{Thermal physics}
\begin{ibessential}
  \item Thermal physics deftly demonstrates the links between the macroscopic and microscopic worlds.
\end{ibessential}

\ibsection{3.1}{Thermal concepts}
\begin{ibNoS}{nos-ch3}
  Temperature is a measure of average random kinetic energy of particles.
\end{ibNoS}

\begin{ibExample}
  Convert $27\,^\circ\mathrm{C}$ to kelvin.
  \begin{ibSolution}
    \ibBoxEq{T = 27 + 273 = 300\text{ K}}
  \end{ibSolution}
\end{ibExample}

\begin{ibExamSection}
  \ibexampaper{Paper 1}
  \item What is absolute zero in degrees Celsius?
  \ibcredit{IB May 2021 TZ1}
\end{ibExamSection}
\end{document}
```

### 6.2. Kịch bản Nâng cao: Kiểm định lưới `draftgrid` + `ibBackColumns` + `ibanswers`
```latex
% !TEX program = lualatex
\documentclass[draftgrid, compat-source]{ib-physics}

\begin{document}
\backmatter
\ibbackmattertitle{Answers}
\begin{ibBackColumns}{3}
  \ibanschapter{1}{Measurements}
  \ibpaper{Paper 1}
  \ans{1}{a}{$4.2\text{ m}$}
  \ansi{1}{b}{i}{$0.05\text{ s}$}
\end{ibBackColumns}
\end{document}
```

---

## PHẦN 7: HƯỚNG DẪN TÙY BIẾN AN TOÀN, HOOKS & RANH GIỚI NỘI BỘ

1. **Tùy biến an toàn:** Dùng tùy chọn lớp (`scale`, `bodyheight`, `compat-source`, `opener-parity`, `draftgrid`), `\ibSetChapterSquare{n}{color}` để đổi màu ô số chương, và `\ibcompat{toc-double-head=true}`.
2. **Ranh giới Internal Namespace (KHÔNG gọi trực tiếp):**
   * Toàn bộ lệnh/biến nội bộ mang tiền tố `\ib@*` (VD: `\ib@splitopt`, `\ib@boxpre`, `\ib@place`, `\ib@noslabel`, `\ib@dfrac`, `\ib@tabopen`, `\ib@ansentry`, `\ib@bline`) và `\g_ibp_*` / `\c_ibp_*`.
   * Các tcolorbox nội bộ: `ib@qbox`, `ib@webox`, `ib@solbox`, `ib@tokbox`, `ib@panelbox`, `ib@bandbox`.
   * Các bộ đếm nội bộ phụ trợ: `ib@mark`, `ib@nos`.

---

## PHẦN 8: DANH MỤC CHẨN ĐOÁN, MÃ LỖI & XỬ LÝ SỰ CỐ (DIAGNOSTICS)

| Tệp nguồn & Dòng | Mức độ | Thông điệp chính xác | Nguyên nhân & Cách khắc phục |
| :--- | :--- | :--- | :--- |
| `ibp-core.sty` (`L61–63`) | Error (`\msg_error`) | `Font goc chua biet ten (WL-02). Dung fonts=substitute.` | Truyền `fonts=original` khi font gốc chưa được khai báo tên. Đổi sang `fonts=substitute` (mặc định). |
| `ibp-fonts.sty` (`L10`) | `PackageError` | `Can LuaLaTeX hoac XeLaTeX` | Biên dịch bằng `pdfLaTeX`. Chuyển sang LuaLaTeX hoặc XeLaTeX. |
| `ibp-fonts.sty` (`L41`) | `PackageError` | `Khong co token TYP-#1` | Gọi `\ibType{...}` với mã token không tồn tại. Kiểm tra danh sách `TYP-*` đã khai báo bằng `\ibDeclareType`. |
| `ibp-geometry.sty` (`L88`) | `PackageError` | `ibColumns chi nhan 2 hoac 3` | Truyền số cột khác `2` hoặc `3` vào `ibColumns`. |
| `ibp-figures.sty` (`L100`) | `PackageError` | `mode phai la M1, M2 hoac M3 (M4-M6 dung moi truong ibfigureside)` | Truyền `mode` khác `M1`–`M3` cho `\ibfigure` hoặc `\ibtablefloat`. Dùng `ibfigureside` cho `M4`–`M6`. |
| `ibp-compat.sty` (`L33`) | `PackageError` | `Gia tri phai la true hoac false: #2` | Truyền giá trị không hợp lệ cho `\ibcompat{toc-double-head=...}`. Chỉ dùng `true` hoặc `false`. |
| `ibp-margin.sty` (`L28`) | `PackageWarningNoLine` | `Vat the le chua co vi tri: bien dich lai` | Tọa độ `zref` của đối tượng lề chưa có trong `.aux`. Biên dịch lại lần thứ 2. |
| `ibp-margin.sty` (`L177`) | `PackageWarning` | `ibNoS dai qua 2 trang: thieu thanh o trang giua` | Khối `ibNoS` kéo dài hơn 2 trang; thanh dọc trang giữa chưa được vẽ tự động. Rút ngắn nội dung `ibNoS`. |

---

## PHẦN 9: NHẬT KÝ ĐỐI SOÁT SPEC vs. CODE & BẢO TOÀN ĐỘ KHỚP (RECONCILIATION LOG)

* **Nguồn đối soát:** `src/ib-physics.cls` + 21 mô-đun `src/modules/ibp-*.sty`, đối chiếu với `design/IB_Physics_Master_Blueprint.md` và `design/IB_Physics_Deviation_Report.md`.
* **Điểm chốt & Ngoại lệ đã ghi nhận:**
  * Hệ thống sử dụng bộ font thay thế (`fonts=substitute`) theo `WL-02`; nhánh `fonts=original` được giữ làm chốt lỗi có chủ đích (`no-original-fonts`).
  * Các sai lệch nguồn gốc (như double header trang `v` trong TOC) được cô lập trong `ibp-compat.sty` và chỉ kích hoạt khi bật `compat-source`.
  * Báo cáo sai lệch `IB_Physics_Deviation_Report.md` xác nhận toàn bộ hình học và màu sắc `COL-00`–`COL-29` bám sát chuẩn `CAL-A` (`1 px = 612/1569 bp`).
* **Trạng thái:** Đồng bộ 100% giữa mã nguồn `v1.0` (Phase 12) và bộ tài liệu đặc tả thiết kế.

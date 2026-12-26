# TÀI LIỆU THAM CHIẾU API: `vnthptbook` (`book-04`)

> **Phạm vi:** Gói biên soạn Sách Tuyển tập Đề thi & Tài liệu Ôn tập THPT Quốc gia Việt Nam (`book-04-20261122-vietnamese-high-school-textbooks`)  
> **Nguồn chân lý:** [vnthptbook.sty](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-04-20261122-vietnamese-high-school-textbooks/src/vnthptbook.sty) (`2026/11/03 v3.1`) và 9 mô-đun `vnthptbook-*.code.tex` (bản đồng bộ tại `tests/cases/vnthptbook-*.code.tex` và `tests/cases/standalone/vnthptbook.sty`)  
> **Tài liệu hiện có:** [docs/README.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-04-20261122-vietnamese-high-school-textbooks/docs/README.md), [docs/FEATURES.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-04-20261122-vietnamese-high-school-textbooks/docs/FEATURES.md), [docs/GUIDE-v3.0.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-04-20261122-vietnamese-high-school-textbooks/docs/GUIDE-v3.0.md).

---

<!-- API-CANONICAL-MAP:START -->
> **Hồ sơ chuẩn hóa:** Mã dự án `book-04` · Gói/Lớp `vnthptbook` · Loại: Package (`.sty`) · Engine: LuaLaTeX · Tiền tố API: `\vnthpt...` + `\SetBook...`

### Bảng Ánh xạ 9 Nhóm Chức năng Chuẩn (Canonical API Map)

| Nhóm chức năng chuẩn | Lệnh / Môi trường tương ứng trong gói |
| :--- | :--- |
| 1. Cấu hình động (`setup`) | `\vnthptsetup`, `\vnthptsettheme`, `\SetBookTitle`, `\vnthptsetexam` |
| 2. Trang bìa / Đầu sách (`frontmatter` / `cover`) | `\makebookcover`, `\makebooktitlepage`, `\makebookbackcover` |
| 3. Mở chương / Chủ đề / Đề thi (`opener`) | `\partdescription`, `\vnthptexamstart`, `\vnthptexamend` |
| 4. Mục tiêu / Yêu cầu cần đạt (`objectives`) | — |
| 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`) | `\scoring`, `\VNDecorative` |
| 6. Ví dụ mẫu (`example`) | — |
| 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`) | `\exampart`, `\choices`, `\tfchoices`, `\drawsaqbox` |
| 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`) | `solution`, `hint`, `\printallsolutions`, `\printanswersheet`, `\vnthptprintscorecard`, `\True` |
| 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`) | `\remarkbox`, `\immini`, `\vnthpttocbadge` |
<!-- API-CANONICAL-MAP:END -->

## PHẦN 1: TỔNG QUAN HỆ THỐNG, KIẾN TRÚC & QUICK START

### 1.1. Thông tin định danh
- **Tên gói:** `vnthptbook`
- **Phiên bản & Ngày phát hành:** `v3.1` (`2026/11/03`) `[Source: vnthptbook.sty :: \ProvidesPackage]`
- **Loại hệ thống:** **Loại C — Hệ thống Lai (Thiết kế Sách Modular + Engine Thu thập Dữ liệu `.vnsol`/`.vndata`/`.aux` + Trợ năng PDF `accessibility=enhanced`)**.
- **Phạm vi ứng dụng:** Biên soạn sách tuyển tập đề thi THPT Quốc gia (cấu trúc `new` 2025+ gồm 4 phần TN/ĐS/TLN/TL và cấu trúc `old` 50 câu TN), tự động thu thập đáp án & lời giải ra tệp phụ trợ, in phiếu OMR (`\printanswersheet`), ma trận độ khó (`\vnthptprintmatrix`), bìa trước/sau/gáy/bìa áo (`\makebookcover`, `\makebookjacket`), và hỗ trợ trợ năng văn bản thay thế (`\VNActualText`, `\VNFigure`).

### 1.2. Yêu cầu Môi trường & Đồ thị Phụ thuộc
- **Engine hỗ trợ:** `XeLaTeX`, `LuaLaTeX`, hoặc `pdfLaTeX` (kiểm tra qua `iftex`).
- **Gói phụ thuộc cốt lõi:**
  - Nạp ở `vnthptbook.sty`: `iftex`, `etoolbox`, `xstring`, `kvoptions`.
  - Nạp trong `vnthptbook-foundation.code.tex`: `xparse`, `environ`, `amsmath`, `amssymb`, `mathtools`, `geometry`, `xcolor` (`table`), `tikz` (`calc`, `shapes.geometric`, `patterns`), `tcolorbox` (`skins,breakable`), `fancyhdr`, `hyperref`, `titlesec`, `pgfkeys`, `needspace`, `colortbl`, `array`, `booktabs`, `longtable`.
  - Phông theo engine (`autofont=true`): `XeLaTeX`/`LuaLaTeX` dùng `fontspec` + `unicode-math` (`Latin Modern Math` khi `mathfont=auto`); `pdfLaTeX` dùng `T5` (`vntex`/`vietnamese`).
- **Số lần biên dịch:** Tối thiểu **2–3 lần** để `.aux`, `.vnsol` (lời giải), `.vndata` (sự kiện dữ liệu) và mục lục đề (`\tableofcontents`) hội tụ đầy đủ.

### 1.3. Bản đồ Kiến trúc Mô-đun
`vnthptbook.sty` nạp tuần tự **9 tệp mô-đun `.code.tex`** (`L8-L16`):

| Thứ tự | Tệp mô-đun (`vnthptbook-*.code.tex`) | Vai trò & Giao diện Công khai chính |
| :---: | :--- | :--- |
| 1 | `options` | 13 tùy chọn gói `kvoptions`, kiểm tra `output`/`sides`/`openings`, suy diễn `auto` |
| 2 | `foundation` | Phông & toán, `argumentblock`, `\conclusion`, `\immini`, `\vnthptsetup`, `\vnthptsettheme`, `\SetBook*`, `\tableofcontents`, `\vnthptexamend` |
| 3 | `data` | Kho dữ liệu `.vnsol`/`.vndata`/`.aux`, `\vnthptcontinuous`, `\vnthptregisterkey`, `\vnthptgetkey`, `\vnthptmatrixcount`, `\vnthptmatrixtotal` |
| 4 | `questions` | `examtest`, `\exampart`, `mcq`/`\choices`/`\True`, `tfq`/`\tfchoices`, `saq`, `essayq`/`\scoring`, `solution`, `hint` |
| 5 | `solutions` | `\vnthptkeycols`, `\vnthpttfcols`, `\vnthptsaqcols`, `\vnthptsolcols`, `\vnthptprintkeys`, `\printallsolutions`, `\heva`, `\hoac`, `\Oxy`, `\Oxyz` |
| 6 | `support` | `tfsol`/`\tfitem`, `\guidance`, `\remarkbox`, `\pitfall`, `\casio`, `\vnthptprintmatrix`, `\vnthptprintscorecard`, `\printanswersheet` |
| 7 | `editorial` | Bìa/gáy/bìa áo (`\makebookcover`, `\makebookbackcover`, `\makebookpublicationpage`, `\makebookjacket`, `\makebooktitlepage`), `\SetBook*`, `\BookJacketLayout`, `\vnthptexamstart`, `\vnthptsolstart` |
| 8 | `config` | Hệ khóa `/vnthpt/layout/*`, kiểm tra cỡ chữ/leading, `\SetExamSolutionColumns`, `\SetPartSolutionColumns`, `\SetQuestionSolutionColumns` |
| 9 | `accessibility` | Trợ năng PDF (`\VNActualText`, `\VNMathText`, `\VNDecorative`, `\VNFigure`, `\printanswertext`, `\VNGraphic`) |

### 1.4. Ví dụ Tối thiểu Chạy ngay (Minimal Working Example — MWE)
```latex
\documentclass[11pt]{book}
\usepackage[theme=ocean,mode=student,paper=19x27]{vnthptbook}

\SetBookTitle{Tuyển tập Đề thi Toán THPT}
\SetBookAuthor{Nhóm Biên soạn}
\SetBookYear{2026}

\begin{document}
\makebookcover
\tableofcontents

\begin{examtest}[maso=101,thoigian={90 phút}]{Đề minh họa số 01}
  \exampart{PHẦN I}{Trắc nghiệm nhiều lựa chọn}{Chọn 1 phương án đúng.}
  \begin{mcq}[mucdo=NB]
    Đạo hàm của $y = x^3$ là:
    \choices{$x^2$}{\True $3x^2$}{$3x$}{$x^3$}
    \begin{solution}
      Áp dụng công thức $(x^n)' = nx^{n-1}$ ta được $y' = 3x^2$.
    \end{solution}
  \end{mcq}
\end{examtest}
\vnthptexamend

\printallsolutions
\end{document}
```

---

## PHẦN 2: TÙY CHỌN KHỞI TẠO & CẤU HÌNH TOÀN CỤC (OPTIONS & CASCADE)

### 2.1. Bảng 100% Package Options
Xử lý bằng `kvoptions` (`family=vnthpt, prefix=vnthpt@`). `[Source: vnthptbook-options.code.tex :: L2-L32]`

| Tên tùy chọn | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Tương tác với tùy chọn khác | Neo nguồn |
| :--- | :--- | :--- | :--- | :--- |
| `theme` | `enum`: `ocean`, `crimson`, `forest`, `monochrome` | `ocean` | Bảng màu chủ đề (`maincolor`, `subcolor`, `bglight`, `accentcolor`). Nếu `output=print`, tự động ép sang bảng in đen trắng `101010`/`333333`/`FFFFFF`. | `options:L3, foundation:L179-L188` |
| `mode` | `enum`: `student`, `teacher`, `keyonly` | `student` | `student`: ẩn đáp án/lời giải trong đề, gom về `\printallsolutions`. `teacher`: in đáp án & `vnthptfeedback` ngay dưới mỗi câu. `keyonly`: chỉ in bảng đáp án nhanh. | `options:L4` |
| `paper` | `enum`: `19x27`, `a4`, `17x24` | `19x27` | Chọn kích thước khổ trang (`19cm x 27cm`, A4, hoặc `17cm x 24cm`). | `options:L5` |
| `output` | `enum`: `screen`, `print` | `screen` | `screen`: xuất bản PDF đọc màn hình (màu đầy đủ). `print`: bật `vnthpt@printtrue`, ép bảng màu in 1 màu & đường viền đen đậm. | `options:L7, L20` |
| `print` | `bool`: `true`, `false` | `false` | Bí danh cũ cho `output=print` (`\ifvnthpt@print\def\vnthpt@output{print}\fi`). | `options:L11, L19` |
| `bindingoffset` | `dim` hoặc `auto` | `auto` | `auto`: `8mm` khi `output=print`, `0mm` khi `output=screen`. | `options:L6, L21` |
| `sides` | `enum`: `auto`, `one`, `two` | `auto` | `auto`: `two` khi `output=print`, `one` khi `output=screen`. Điều khiển `\@twoside` & `\@mparswitch`. | `options:L8, L22-L23` |
| `openings` | `enum`: `auto`, `recto`, `any` | `auto` | `auto`: `recto` nếu `print` + `twoside`, ngược lại `any`. Lưu ý: `recto` bắt buộc `sides=two` (nếu không báo lỗi `Recto openings require sides=two`). | `options:L9, L24-L28` |
| `accessibility` | `enum`: `standard`, `enhanced` | `standard` | Bật/tắt chế độ trợ năng PDF (`\VNActualText`, `\VNFigure`). Chỉ đặt được ở preamble. | `options:L10, accessibility:L7` |
| `dispmath` | `bool`: `true`, `false` | `false` | Công thức nội dòng mặc định theo cỡ chữ xung quanh (`false`) hay ép `\displaystyle` (`true`). | `options:L13` |
| `legacyvec` | `bool`: `true`, `false` | `true` | Khi `true`, định nghĩa lại `\vec{#1}` thành `\overrightarrow{#1}`. | `options:L14, solutions:L261` |
| `autofont` | `bool`: `true`, `false` | `true` | Tự động nạp cấu hình phông chữ theo engine (`XeTeX`/`LuaTeX`/`pdfTeX`). | `options:L15` |
| `mathfont` | `enum`: `auto`, `legacy` | `auto` | Chọn `unicode-math` (`Latin Modern Math`) trên `XeTeX`/`LuaTeX` hoặc giữ phông toán legacy. | `options:L16, foundation:L2` |

### 2.2. Lệnh Cấu hình Toàn cục: `\vnthptsetup{...}`
- **Cú pháp:** `\vnthptsetup{<key=val, ...>}` `[Source: vnthptbook-foundation.code.tex :: L169, vnthptbook-config.code.tex :: L2-L87]`
- **Các khóa `/vnthpt/layout/*`:**
  - *Đơn vị & Nét:* `unit` (`dim`), `hairline` (`dim`), `rule` (`dim`), `emphasis` (`dim`), `column-gap` (`dim`), `omr-cell-size` (`dim`), `omr-mark-size` (`dim`).
  - *Mật độ & Bố cục:* `density` (`balanced` | `compact` | `relaxed`), `solution-sections` (`flow` | `fullwidth`), `solution-openings` (`adaptive` | `page`), `solution-columns` (`1` | `2`), `essay-solution-columns` (`1` | `2` | `inherit`), `choice-columns` (`auto` | `1` | `2` | `4`), `short-solution-lines` (`int`), `scorecard-notes` (`bool`), `tf-label-style` (`plain` | `softbadge`).
  - *Màu & Trợ năng:* `theme` (`ocean|crimson|forest|monochrome`), `accessibility` (`standard|enhanced` — preamble only).
  - *Cỡ chữ & Dãn dòng (`8pt`–`96pt`, `leading >= size`; riêng `navigation`: `8`–`12pt`, `leading <= 16pt`):* `title-size`, `title-leading`, `section-size`, `section-leading`, `label-size`, `label-leading`, `meta-size`, `meta-leading`, `navigation-size`, `navigation-leading`.

### 2.3. Luật Thứ tự Ưu tiên (Configuration Cascade)
1. **Mặc định gói** $\to$ 2. **Package Options** (`\usepackage[...]{vnthptbook}`) $\to$ 3. **Lệnh toàn cục** (`\vnthptsetup{...}`, `\vnthptsettheme{...}`) $\to$ 4. **Cấu hình cấp đề / phần / câu** (`\SetExamSolutionColumns`, `\SetPartSolutionColumns`, `\SetQuestionSolutionColumns`, `examtest[...]`, `\exampart[...]`, `mcq[...]`) $\to$ 5. **Tùy chọn cục bộ trên từng lệnh** (`\solution[flow]`, `\immini[0.4]`).

---

## PHẦN 3: NỀN TẢNG HỆ THỐNG — DESIGN TOKENS (SSOT)

### 3.1. Bảng Màu Ngữ nghĩa (`maincolor`, `subcolor`, `bglight`, `accentcolor`)
`[Source: vnthptbook-foundation.code.tex :: L174-L188]`

| Token màu | `ocean` (Mặc định) | `crimson` | `forest` | `monochrome` | `output=print` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `maincolor` | `#183D50` | `#7F1D2D` | `#1B5E3B` | `#1A1A1A` | `#101010` |
| `subcolor` | `#456B79` | `#B34A5C` | `#4E9F6E` | `#5C5C5C` | `#333333` |
| `bglight` | `#F3F6F7` | `#FAECEE` | `#E8F4EC` | `#EFEFEF` | `#FFFFFF` |
| `accentcolor` | `#AA793E` | `#C9A227` | `#D9962B` | `#8C8C8C` | `#333333` |

- **Màu dẫn xuất tự động:** `vnthptlv` (mức độ `NB` xanh lá, `TH` xanh dương, `VD` cam, `VDC` đỏ; ở `monochrome`/`print` chuyển sang `gray`), `vnthptmxNB`–`vnthptmxVDC`, `vnthptprotrue`/`vnthptprofalse`/`vnthptprowarn`, `vnthptcoverpaper` (`#F4F0E6` hoặc `white`), `vnthptcoverink`, `vnthptcovergold`, `vnthptlink` (`#164F78`).

---

## PHẦN 4: MA TRẬN BAO PHỦ & TRA CỨU NHANH 100% PUBLIC API (QUICK INDEX)

| Symbol / Môi trường | Loại | Nhóm chức năng | Cú pháp rút gọn | Mô tả 1 dòng | File nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `theme`, `mode`, `paper`, `bindingoffset`, `output`, `sides`, `openings`, `accessibility`, `print`, `dispmath`, `legacyvec`, `autofont`, `mathfont` | Package Option | Cấu hình | `\usepackage[theme=ocean,mode=teacher]{vnthptbook}` | 13 tùy chọn khởi tạo giao diện, chế độ & trợ năng | `options` |
| `\vnthptsetup`, `\vnthptsettheme` | Command | Cấu hình | `\vnthptsetup{density=compact}`, `\vnthptsettheme{forest}` | Cấu hình layout/cỡ chữ `/vnthpt/layout` và đổi theme | `foundation`, `config` |
| `\vninlinefrac`, `\vndiff`, `\vnmathconditions`, `argumentblock`, `\conclusion` | Cmd + Env | Toán & Lập luận | `\vndiff`, `\conclusion{...}` | Ký hiệu vi phân, phân số nội dòng, khối lập luận liền trang | `foundation` |
| `\immini`, `\vnthptimminiratio` | Cmd + Token | Bố cục | `\immini[0.36]{text}{fig}` | Dàn chữ bên trái và hình vẽ bên phải | `foundation` |
| `\partdescription`, `\partmark`, `\vnthptsetexam`, `\vnthptclearexam`, `\vnthptmarkexamprob`, `\vnthptmarkexamsol`, `\tableofcontents`, `\vnthptexamend` | Command | Điều hướng | `\vnthptexamend`, `\tableofcontents` | Mô tả phần, marks đề thi, mục lục đề và kết thúc đề | `foundation` |
| `\vnthptcontinuous`, `\vnthptclosesolutions`, `\vnthptwritesol`, `\vnthptregistersol`, `\vnthptgetkey`, `\vnthptnkeys`, `\vnthptexammeta`, `\vnthptpartmeta`, `\vnthptquestionmeta`, `\vnthptforeachkey`, `\vnthptanschar`, `\vnthptdisptf`, `\vnthptregisterkey`, `\vnthptmatrixcount`, `\vnthptmatrixtotal` | Command | Dữ liệu | `\vnthptgetkey{e}{p}{q}` | API đọc/ghi kho đáp án, metadata đề & ma trận độ khó | `data` |
| `examtest`, `\exampart` | Env + Cmd | Đề thi | `\begin{examtest}[keys]{title}...\end{examtest}` | Khung đề thi và thanh phân phần I–IV | `questions` |
| `mcq`, `\choices`, `\True`, `tfq`, `\tfchoices`, `\vnthptformattf`, `saq`, `\drawsaqbox`, `essayq`, `\scoring` | Env + Cmd | Câu hỏi | `\begin{mcq}[mucdo=NB]...\choices{A}{B}{C}{D}\end{mcq}` | 4 dạng câu hỏi THPT chuẩn 2025+ | `questions` |
| `\vnthptchoiceshort`, `\vnthptchoicemid`, `\vnthptchoicesforce`, `\vnthptqskip` | Token | Câu hỏi | `\renewcommand{\vnthptchoiceshort}{0.22}` | Ngưỡng chia cột `\choices` và khoảng cách câu | `questions` |
| `solution`, `hint`, `\vnthptinputsolutions`, `\vnthptsolexambegin`, `\vnthptsolexamend`, `\vnthptsolpart`, `\vnthptsolentry` | Env + Cmd | Lời giải | `\begin{solution}[auto]...\end{solution}` | Ghi nhận lời giải/gợi ý vào `.vnsol` hoặc in ngay (`teacher`) | `questions` |
| `\vnthptprintkeys`, `\printallsolutions`, `\vnthptkeycols`, `\vnthpttfcols`, `\vnthptsaqcols`, `\vnthptsolcols` | Cmd + Token | Xuất đáp án | `\printallsolutions`, `\vnthptprintkeys{n}` | In bảng đáp án nhanh và toàn bộ lời giải đã thu thập | `solutions` |
| `\vec`, `\heva`, `\hebpt`, `\hoac`, `\Oxy`, `\Oxyz` | Command | Ký hiệu toán | `\heva{x=1\\y=2}`, `\hoac{...}` | Hệ phương trình, tuyển, ký hiệu hệ trục $Oxy$/$Oxyz$ | `solutions` |
| `tfsol`, `\tfitem`, `vnthptfeedback`, `\vnthptsolhintbox`, `\guidance`, `\remarkbox`, `\pitfall`, `\casio` | Env + Cmd | Hỗ trợ giải | `\guidance{...}`, `\pitfall{...}`, `\casio{...}` | Khung lời giải Đ/S chi tiết và 4 hộp hỗ trợ học tập | `support` |
| `\vnthptmatrixpercent`, `\vnthptprintmatrix`, `\vnthptprintscorecard`, `\printanswersheet`, `\vnthptomrposition`, `\vnthptomrstart`, `\vnthptomrcount`, `\vnthptomrmcqcols`, `\vnthptomrtfcols`, `\vnthptomrsaqcols` | Cmd + Token | Phân tích & OMR | `\vnthptprintmatrix{1}`, `\printanswersheet[1]` | Bảng ma trận độ khó, phiếu tự chấm và phiếu tô OMR | `support` |
| `\SetBookTitle`, `\SetBookSubtitle`, `\SetBookYear`, `\SetBookRunningTitle`, `\SetBookAuthor`, `\SetBookAuthors`, `\SetBookSeries`, `\SetBookEdition`, `\SetBookImprint`, `\SetBookCoverTitle`, `\SetBookBackCover`, `\SetBookPublication`, `\SetBookSpineTitle`, `\SetBookVolume`, `\BookJacketLayout`, `\vnthptbooktitle`, `\vnthptbooksubtitle`, `\vnthptbookyear` | Command | Xuất bản | `\SetBookPublication{...}` | Khai báo siêu dữ liệu sách, bìa, gáy và bìa áo | `foundation`, `editorial` |
| `\makebookcover`, `\makebookbackcover`, `\makebookpublicationpage`, `\makebookjacket`, `\makebooktitlepage`, `\SetBookNavigation`, `\vnthpttocbadge`, `\vnthpttocexam`, `\addexamtotoc`, `\vnthptexamstart`, `\vnthptsolstart` | Command | Xuất bản | `\makebookcover`, `\makebookpublicationpage` | Dựng trang bìa, bìa sau, trang xuất bản, bìa áo và ngắt trang | `editorial` |
| `\SetExamSolutionColumns`, `\SetPartSolutionColumns`, `\SetQuestionSolutionColumns` | Command | Cấu hình | `\SetExamSolutionColumns{1}{2}` | Ghi đè số cột lời giải (1 hoặc 2) theo đề/phần/câu | `config` |
| `\VNActualText`, `\VNMathText`, `\VNDecorative`, `\VNFigure`, `\printanswertext`, `\VNGraphic` | Command | Trợ năng PDF | `\VNFigure{alt}{desc}{fig}` | Gắn `ActualText`/alt-text cho PDF khi `accessibility=enhanced` | `accessibility` |

---

## PHẦN 5: ĐẶC TẢ CHI TIẾT PUBLIC API (DETAILED REFERENCE)

### 5.1. Nền tảng Toán học, Bố cục & Điều hướng (`foundation`, `config`)

#### `\vninlinefrac`, `\vndiff`, `\vnmathconditions`, `argumentblock`, `\conclusion`, `\immini`, `\vnthptimminiratio`
- **Phân loại:** `Command` + `Environment` (`argumentblock`) + `Token` (`\vnthptimminiratio`)
- **Neo nguồn & Truy vết:** `[Source: vnthptbook-foundation.code.tex :: L53-L65, L201-L231]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `\vninlinefrac`, `\vndiff`, `\vnmathconditions` (`Expandable`); `argumentblock`, `\conclusion`, `\immini` (`Protected/Robust` • `Local Mutation`)

**Cú pháp đầy đủ**
```latex
\vninlinefrac{<num>}{<den>}
\vndiff
\vnmathconditions{<text>}
\begin{argumentblock} ... \end{argumentblock}
\conclusion{<text>}
\immini[<fig-ratio>]{<left-text>}{<right-figure>}
```
- `argumentblock`: Giữ khối lập luận trên cùng một trang (`samepage`).
- `\immini`: Mặc định `<fig-ratio>` = `\vnthptimminiratio` (`0.36`). Dàn hai `minipage` cạnh nhau với khoảng hở `\vnthpt@colgap`.

---

#### `\vnthptsetup`, `\vnthptsettheme`, `\SetExamSolutionColumns`, `\SetPartSolutionColumns`, `\SetQuestionSolutionColumns`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: vnthptbook-foundation.code.tex :: L169-L188; vnthptbook-config.code.tex :: L2-L87]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation`

**Cú pháp đầy đủ**
```latex
\vnthptsetup{<layout-keys>}
\vnthptsettheme{ocean|crimson|forest|monochrome}
\SetExamSolutionColumns{<exam-num>}{1|2}
\SetPartSolutionColumns{<exam-num>}{<part-num>}{1|2}
\SetQuestionSolutionColumns{<exam-num>}{<part-num>}{<q-num>}{1|2}
```
- `\vnthptsetup` chạy `\vnthpt@validateconfig` sau khi gán khóa, kiểm tra cỡ chữ $\in [8, 96]\text{pt}$, `leading >= size`, và `navigation-size <= 12pt`, `navigation-leading <= 16pt`.
- `\Set*SolutionColumns` ghi đè số cột lời giải (`1` hoặc `2`) theo cấp đề, phần, hoặc từng câu cụ thể (báo lỗi nếu truyền giá trị khác `1`/`2`).

---

#### `\partdescription`, `\partmark`, `\vnthptsetexam`, `\vnthptclearexam`, `\vnthptmarkexamprob`, `\vnthptmarkexamsol`, `\tableofcontents`, `\vnthptexamend`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: vnthptbook-foundation.code.tex :: L232-L296]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation`

**Cú pháp đầy đủ**
```latex
\partdescription{<desc>}
\partmark{<text>}
\vnthptsetexam{<code>}{<title>}
\vnthptclearexam
\vnthptmarkexamprob{<exam-num>}
\vnthptmarkexamsol{<exam-num>}
\tableofcontents
\vnthptexamend
```
- `\vnthptexamend`: Bắt buộc gọi ngay sau `\end{examtest}` nếu muốn tự động in phiếu OMR cuối đề (`\vnthpt@omr@atend`) và bảng tự đánh giá (`\vnthpt@sc@maybeprint`).

---

### 5.2. Kho Dữ liệu Đáp án & Metadata (`data`)

#### `\vnthptcontinuous`, `\vnthptclosesolutions`, `\vnthptwritesol`, `\vnthptregistersol`, `\vnthptgetkey`, `\vnthptnkeys`, `\vnthptexammeta`, `\vnthptpartmeta`, `\vnthptquestionmeta`, `\vnthptforeachkey`, `\vnthptanschar`, `\vnthptdisptf`, `\vnthptregisterkey`, `\vnthptmatrixcount`, `\vnthptmatrixtotal`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: vnthptbook-data.code.tex :: L11-L259]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** Các lệnh truy vấn `\vnthptgetkey`, `\vnthptnkeys`, `\vnthptexammeta`, `\vnthptpartmeta`, `\vnthptquestionmeta`, `\vnthptmatrixcount`, `\vnthptmatrixtotal` (`Expandable` • `Reads Context`); các lệnh ghi (`\vnthptregisterkey`, `\vnthptregistersol`, `\vnthptwritesol`, `\vnthptclosesolutions`, `\vnthptcontinuous`) (`Protected/Robust` • `Global Mutation` + I/O tệp `.vnsol`/`.aux`/`.vndata`)

**Cú pháp đầy đủ**
```latex
\vnthptcontinuous{true|false}
\vnthptregisterkey{<answer>}
\vnthptgetkey{<exam>}{<part>}{<q>}
\vnthptnkeys{<exam>}{<part>}
\vnthptexammeta{<exam>}{<field>}           % field: code|school|year|time|mode|subject|format|name|desc|nparts
\vnthptpartmeta{<exam>}{<part>}{<field>}    % field: symbol|name|desc|type
\vnthptquestionmeta{<exam>}{<part>}{<q>}{<field>}
\vnthptforeachkey{<exam>}{<part>}{<code>}   % nhận #1 là số câu
\vnthptanschar{<str>}{<pos>}
\vnthptdisptf{<D|T|S|F>}                    % chuẩn hóa về Đ hoặc S
\vnthptmatrixcount{<exam>}{<NB|TH|VD|VDC|NONE>}
\vnthptmatrixtotal{<exam>}
\vnthptwritesol{<exam>}{<part>}{<q>}{<tokens>}
\vnthptregistersol{<tokens>}
\vnthptclosesolutions
```

---

### 5.3. Đề thi, Câu hỏi 4 Dạng & Lời giải (`questions`, `solutions`)

#### `examtest`, `\exampart`
- **Phân loại:** `Environment` (`examtest`) • `Command` (`\exampart`)
- **Neo nguồn & Truy vết:** `[Source: vnthptbook-questions.code.tex :: L12-L22; vnthptbook-data.code.tex :: L53-L73, L183-L240]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation`

**Cú pháp đầy đủ**
```latex
\begin{examtest}[maso=101, nam=2026, thoigian={90 phút}, cachthuc={}, truong={}, mon={Toán}, mota={}, format=new|old, lientuc=true|false]{<exam-title>}
  \exampart[type=mcq|tfq|saq|essayq, lientuc=true|false]{<part-symbol>}{<part-name>}{<part-desc>}
  ...
\end{examtest}
```
- **Hợp đồng Hành vi:** `examtest` tăng `examcount`, reset `partinexam`/`question`. Nếu `maso` rỗng, tự sinh mã 3 chữ số. Nếu `format=new` (mặc định), `\exampart` tự suy ra `type` theo thứ tự phần `1->mcq`, `2->tfq`, `3->saq`, `4->essayq`; nếu `format=old`, mặc định `mcq`. Gọi `\exampart` hoặc câu hỏi ngoài `examtest` báo `\PackageError`.

---

#### `mcq`, `\choices`, `\True`, `tfq`, `\tfchoices`, `\vnthptformattf`, `saq`, `\drawsaqbox`, `essayq`, `\scoring`, `\vnthptchoiceshort`, `\vnthptchoicemid`, `\vnthptchoicesforce`, `\vnthptqskip`
- **Phân loại:** `Environment` + `Command` + `Token`
- **Neo nguồn & Truy vết:** `[Source: vnthptbook-questions.code.tex :: L36-L234]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation`

**Cú pháp đầy đủ**
```latex
\begin{mcq}[mucdo=NB|TH|VD|VDC, nguon={<src>}, diem={<pts>}]
  <Nội dung>
  \choices{<A>}{<B>}{<C>}{<D>}   % đặt \True trước phương án đúng
\end{mcq}

\begin{tfq}[mucdo=..., nguon=..., diem=...]
  <Nội dung>
  \tfchoices{<a>}{<b>}{<c>}{<d>} % đặt \True trước mỗi ý đúng
\end{tfq}

\begin{saq}[mucdo=..., nguon=..., diem=...]{<answer>}
  <Nội dung>
\end{saq}

\begin{essayq}[mucdo=..., nguon=..., diem=...]
  <Nội dung> \scoring{<điểm>}
\end{essayq}

\vnthptformattf{<4-char-TF-string>}
\drawsaqbox{<answer>}
```
- `\choices` tự động chọn 4 / 2 / 1 cột dựa vào ngưỡng `\vnthptchoiceshort` (`0.22`), `\vnthptchoicemid` (`0.45`) hoặc ép theo `\vnthptchoicesforce` (`auto|1|2|4`).
- `mcq` thiếu `\True` hoặc có $> 1$ `\True`, hoặc gọi `\choices` / `\tfchoices` quá 1 lần sẽ phát `\PackageWarning` (`questions:L112, L117, L219, L223`).

---

#### `solution`, `hint`, `\vnthptinputsolutions`, `\vnthptsolexambegin`, `\vnthptsolexamend`, `\vnthptsolpart`, `\vnthptsolentry`, `\vnthptprintkeys`, `\printallsolutions`, `\vnthptkeycols`, `\vnthpttfcols`, `\vnthptsaqcols`, `\vnthptsolcols`
- **Phân loại:** `Environment` (`solution`, `hint`) • `Command` + `Token`
- **Neo nguồn & Truy vết:** `[Source: vnthptbook-questions.code.tex :: L19-L27, L247-L267; vnthptbook-solutions.code.tex :: L38-L260]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation`

**Cú pháp đầy đủ**
```latex
\begin{solution}[auto|short|flow]
  ...
\end{solution}
\begin{hint} ... \end{hint}

\vnthptprintkeys{<exam-num>}
\printallsolutions
\vnthptinputsolutions
```
- `solution` nhận tùy chọn `auto` (mặc định), `short`, hoặc `flow` (tự động chuyển sang `flow` nếu nội dung chứa `wideformula`, `footnote`, `newpage`, `clearpage`). Sai mode báo `\PackageError{Invalid solution mode}`.
- Mặc định cột đáp án/lời giải: `\vnthptkeycols=6`, `\vnthpttfcols=2`, `\vnthptsaqcols=3`, `\vnthptsolcols=1`.
- `\printallsolutions` đóng tệp `.vnsol`, in toàn bộ bảng đáp án nhanh và lời giải chi tiết (ẩn phần lời giải chi tiết nếu `mode=keyonly`).

---

#### `\vec`, `\heva`, `\hebpt`, `\hoac`, `\Oxy`, `\Oxyz`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: vnthptbook-solutions.code.tex :: L261-L266]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Expandable` (`\heva`, `\hebpt`, `\hoac`, `\Oxy`, `\Oxyz`) / `Protected` (`\vec`)

**Cú pháp đầy đủ**
```latex
\heva{x + y = 1 \\ x - y = 3}
\hebpt{x > 0 \\ y < 2}
\hoac{x = 1 \\ x = 2}
\Oxy \quad \Oxyz \quad \vec{AB}
```

---

### 5.4. Thành phần Hỗ trợ, Ma trận & Phiếu OMR (`support`)

#### `tfsol`, `\tfitem`, `vnthptfeedback`, `\vnthptsolhintbox`, `\guidance`, `\remarkbox`, `\pitfall`, `\casio`
- **Phân loại:** `Environment` (`tfsol`, `vnthptfeedback`) • `Command`
- **Neo nguồn & Truy vết:** `[Source: vnthptbook-support.code.tex :: L64-L107]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local/Global Mutation`

**Cú pháp đầy đủ**
```latex
\begin{tfsol}
  \tfitem{a}{D|S}{<giải thích>}
\end{tfsol}
\begin{vnthptfeedback}{<color>}{<title>} ... \end{vnthptfeedback}
\vnthptsolhintbox{<text>}
\guidance{<text>}
\remarkbox{<text>}
\pitfall{<text>}
\casio{<text>}
```
- `\tfitem` thiếu đối số giải thích thứ 3 báo `\PackageError{tfitem needs explanation}`.

---

#### `\vnthptmatrixpercent`, `\vnthptprintmatrix`, `\vnthptprintscorecard`, `\printanswersheet`, `\vnthptomrposition`, `\vnthptomrstart`, `\vnthptomrcount`, `\vnthptomrmcqcols`, `\vnthptomrtfcols`, `\vnthptomrsaqcols`
- **Phân loại:** `Command` + `Token`
- **Neo nguồn & Truy vết:** `[Source: vnthptbook-support.code.tex :: L112-L419]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation`

**Cú pháp đầy đủ**
```latex
\vnthptmatrixpercent{<exam-num>}{<NB|TH|VD|VDC>}
\vnthptprintmatrix{<exam-num>}
\vnthptprintscorecard
\vnthptomrposition{start|end}
\vnthptomrstart
\printanswersheet[<exam-num>]
\vnthptomrcount{<exam-num>}{<mcq|tfq|saq>}
```
- `\printanswersheet[<exam>]`: In phiếu tô OMR theo số câu thực tế của đề `<exam>` (mặc định đề hiện hành). Nếu đặt `\vnthptomrposition{start}`, cần biên dịch 2 lần (lần đầu cảnh báo `OMR exam ...: no items`).

---

### 5.5. Xuất bản Sách, Bìa, Gáy & Trợ năng (`editorial`, `accessibility`)

#### `\SetBookTitle`, `\SetBookSubtitle`, `\SetBookYear`, `\SetBookRunningTitle`, `\SetBookAuthor`, `\SetBookAuthors`, `\SetBookSeries`, `\SetBookEdition`, `\SetBookImprint`, `\SetBookCoverTitle`, `\SetBookBackCover`, `\SetBookPublication`, `\SetBookSpineTitle`, `\SetBookVolume`, `\BookJacketLayout`, `\vnthptbooktitle`, `\vnthptbooksubtitle`, `\vnthptbookyear`, `\makebookcover`, `\makebookbackcover`, `\makebookpublicationpage`, `\makebookjacket`, `\makebooktitlepage`, `\SetBookNavigation`, `\vnthpttocbadge`, `\vnthpttocexam`, `\addexamtotoc`, `\vnthptexamstart`, `\vnthptsolstart`
- **Phân loại:** `Command` + `Key-Value Group` (`/vnthpt/publication/*`, `/vnthpt/jacket/*`)
- **Neo nguồn & Truy vết:** `[Source: vnthptbook-foundation.code.tex :: L195-L200; vnthptbook-editorial.code.tex :: L9-L475]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation`

**Cú pháp đầy đủ**
```latex
\SetBookTitle{<title>}                  \SetBookSubtitle{<sub >}
\SetBookYear{<year>}                    \SetBookRunningTitle{<short>}
\SetBookAuthor{<author>}                \SetBookAuthors{<authors>}
\SetBookSeries{<series>}                \SetBookEdition{<edition>}
\SetBookImprint{<imprint>}              \SetBookCoverTitle[<pt=64>]{<title>}
\SetBookBackCover{<title>}{<text>}{<note>}
\SetBookPublication{publisher=..., editor=..., design=..., isbn=..., rights=..., print-info=..., notice=...}
\SetBookSpineTitle{<title>}             \SetBookVolume{<num>}{<title>}{<sub>}
\BookJacketLayout{spine=<dim>, bleed=<dim>}   % preamble only
\makebookcover  \makebooktitlepage  \makebookpublicationpage  \makebookbackcover  \makebookjacket
\SetBookNavigation{<title>}  \vnthptexamstart  \vnthptsolstart
\vnthpttocbadge{<text>}  \vnthpttocexam[prob|sol]{<num>}{<title>}{<page>}  \addexamtotoc{<num>}{<title>}{<desc>}
```

---

#### `\VNActualText`, `\VNMathText`, `\VNDecorative`, `\VNFigure`, `\printanswertext`, `\VNGraphic`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: vnthptbook-accessibility.code.tex :: L10-L46]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation`

**Cú pháp đầy đủ**
```latex
\VNActualText{<plain-text>}{<content>}
\VNMathText{<spoken-text>}{<math>}
\VNDecorative{<decorative-content>}
\VNFigure{<alt-text>}{<long-description>}{<figure-content>}
\printanswertext{<text>}
\VNGraphic{<alt-text>}{<graphic>}
```
- Khi `accessibility=enhanced`, chèn thuộc tính `ActualText` (XeTeX/LuaTeX/pdfTeX) và đánh dấu `Artifact` cho `\VNDecorative`. `\VNFigure` kiểm tra chiều cao để giữ hình + mô tả trên cùng một trang (quá cao báo `Accessible figure is too tall`).

---

## PHẦN 6: KỊCH BẢN PHỐI HỢP THỰC CHIẾN (COMPOSITIONAL WORKFLOW RECIPES)

### 6.1. Kịch bản Chuẩn (Production Workflow — Sách Tuyển tập Đề 2025+ Đầy đủ 4 Phần)
```latex
\documentclass[11pt]{book}
\usepackage[theme=crimson,mode=student,paper=19x27,output=screen]{vnthptbook}

\SetBookTitle{Tuyển tập Đề thi Toán THPT 2026}
\SetBookRunningTitle{Tuyển tập Đề THPT 2026}
\SetBookAuthor{Ban Biên tập Toán học}
\SetBookPublication{publisher={NXB Giáo dục},isbn={978-604-0-00000-0}}

\begin{document}
\makebookcover
\makebooktitlepage
\makebookpublicationpage
\tableofcontents

\vnthptexamstart
\begin{examtest}[maso=DE01,truong={THPT Chuyên KHTN},thoigian={90 phút}]{Đề thi thử lần 1}
  \exampart{PHẦN I}{Trắc nghiệm nhiều lựa chọn}{Chọn một đáp án đúng.}
  \begin{mcq}[mucdo=TH,nguon={Sở GD Hà Nội}]
    Giá trị cực đại của $y = x^3 - 3x$ là:
    \choices{\True $2$}{$-2$}{$-1$}{$1$}
    \begin{solution}
      \guidance{Giải phương trình $y'=0$ và lập bảng biến thiên.}
    \end{solution}
  \end{mcq}

  \exampart{PHẦN II}{Trắc nghiệm đúng sai}{Chọn Đúng hoặc Sai.}
  \begin{tfq}[mucdo=VD]
    Cho $f(x) = \mathrm{e}^x - x$.
    \tfchoices{\True $f'(x) = \mathrm{e}^x - 1$.}{$f(0) = 0$.}{\True $f(x) \ge 1, \forall x$.}{$f$ có cực đại.}
    \begin{solution}
      \begin{tfsol}
        \tfitem{a)}{D}{Đạo hàm cơ bản.}
        \tfitem{b)}{S}{$f(0) = 1$.}
        \tfitem{c)}{D}{Cực tiểu tại $x=0$ bằng $1$.}
        \tfitem{d)}{S}{$f''(x) = \mathrm{e}^x > 0$.}
      \end{tfsol}
    \end{solution}
  \end{tfq}

  \exampart{PHẦN III}{Trả lời ngắn}{Điền kết quả.}
  \begin{saq}[mucdo=VD]{12,5}
    Tính diện tích hình phẳng giới hạn bởi $y=x^2$ và $y=2x+3$.
    \begin{solution}\casio{Có thể kiểm tra bằng phím tích phân.}\end{solution}
  \end{saq}

  \exampart{PHẦN IV}{Tự luận}{Trình bày chi tiết.}
  \begin{essayq}[mucdo=VDC]
    Tìm $m$ để phương trình có nghiệm duy nhất. \scoring{1,0 điểm}
    \begin{solution}\pitfall{Quên kiểm tra điều kiện biên của $m$.}\end{solution}
  \end{essayq}
\end{examtest}
\vnthptexamend

\vnthptprintmatrix{1}
\vnthptsolstart
\printallsolutions
\makebookbackcover
\end{document}
```

### 6.2. Kịch bản Nâng cao (In Ấn `output=print`, Bìa Áo `BookJacketLayout` & Trợ năng `enhanced`)
```latex
\documentclass[11pt]{book}
\usepackage[output=print,paper=19x27,accessibility=enhanced,mode=teacher]{vnthptbook}

\vnthptsetup{density=compact,solution-columns=2,title-size=22,title-leading=27}
\SetExamSolutionColumns{1}{1}
\SetBookSpineTitle{Tuyển tập Đề 2026}
\BookJacketLayout{spine=14mm,bleed=3mm}

\begin{document}
\makebookjacket
\VNFigure{Đồ thị parabol}{Đồ thị hàm số bậc hai có đỉnh tại gốc tọa độ.}{%
  \begin{tikzpicture}\draw (-1,1) parabola bend (0,0) (1,1);\end{tikzpicture}
}
\end{document}
```

---

## PHẦN 7: HƯỚNG DẪN TÙY BIẾN AN TOÀN, HOOKS & RANH GIỚI NỘI BỘ

- **Tùy biến an toàn:** Dùng `\vnthptsetup{...}` cho các khóa `/vnthpt/layout/*`, `\vnthptsettheme{...}` cho chủ đề, và `\SetExamSolutionColumns` / `\SetPartSolutionColumns` / `\SetQuestionSolutionColumns` cho số cột lời giải.
- **Ranh giới Internal Namespace (Do-Not-Touch):** Không đặt trùng tên hoặc gọi trực tiếp các lệnh/biến nội bộ mang tiền tố `\vnthpt@*` (như `\vnthpt@theme`, `\vnthpt@e@*`, `\vnthpt@p@*`, `\vnthpt@q@*`, `\vnthpt@omr@*`, `\vnthpt@validate*`, `\vnthpt@key@*`, `\vnthpt@mx@*`) và các bộ đếm nội bộ `examcount`, `partinexam`, `question`, `vnthpttfsolitem`.

---

## PHẦN 8: DANH MỤC CHẨN ĐOÁN, MÃ LỖI & XỬ LÝ SỰ CỐ (DIAGNOSTICS)

| Thông báo / Mã lỗi | Mức độ | Vị trí kích hoạt | Nguyên nhân gốc | Cách khắc phục |
| :--- | :---: | :--- | :--- | :--- |
| `Invalid output` / `Invalid sides` / `Invalid openings` / `Invalid mathfont option` | `Error` | `options:L20,L23,L26`, `foundation:L2` | Truyền sai giá trị enum cho tùy chọn gói. | Dùng đúng giá trị hợp lệ (`screen\|print`, `one\|two\|auto`, `recto\|any\|auto`, `auto\|legacy`). |
| `Recto openings require sides=two` | `Error` | `options:L27` | Đặt `openings=recto` khi `sides=one`. | Đặt `sides=two` hoặc đổi `openings=any`. |
| `Theme '...' không hợp lệ` | `Error` | `foundation:L186` | `theme=` khác `ocean`, `crimson`, `forest`, `monochrome`. | Chọn 1 trong 4 theme hợp lệ. |
| `\exampart dùng ngoài môi trường examtest` / `Question outside examtest` | `Error` | `data:L225, L243` | Đặt `\exampart`, `mcq`, `tfq`, `saq`, `essayq` ngoài `examtest`. | Bọc trong `\begin{examtest}...\end{examtest}`. |
| `Chưa có tệp lời giải ... (biên dịch lần nữa)` | `Warning` | `questions:L27` | Chưa có tệp `.vnsol` ở lần biên dịch đầu tiên. | Biên dịch thêm lượt thứ 2. |
| `Trùng đáp án: đề ..., phần ..., câu ...` | `Warning` | `data:L85` | Đăng ký đáp án trùng cho cùng một câu hỏi. | Kiểm tra đánh số câu hoặc `lientuc`. |
| `Invalid solution mode` | `Error` | `questions:L250` | `solution[...]` truyền giá trị khác `auto`, `short`, `flow`. | Truyền `auto`, `short`, hoặc `flow`. |
| `tfitem needs explanation` | `Error` | `support:L71` | `\tfitem{a}{D}` thiếu tham số giải thích thứ 3. | Truyền đủ 3 nhóm `{ý}{D\|S}{giải thích}`. |
| `Invalid OMR position` / `OMR exam ...: no items` | `Warning` | `support:L231, L409` | Vị trí OMR khác `start\|end` hoặc chưa chạy lượt 2 khi `start`. | Truyền `start`/`end` và biên dịch 2 lần. |
| `Negative spine width` / `Negative bleed` / `Cover metadata exceeds...` / `Cover text blocks overlap` / `Spine title is too long` | `Error` | `editorial:L233,L234,L375,L404,L475` | Thông số bìa/gáy âm hoặc chữ bìa/gáy vượt khung cho phép. | Dùng kích thước $\ge 0$ và rút gọn bằng `\SetBookCoverTitle` / `\SetBookSpineTitle`. |
| `Invalid solution-columns` / `Invalid per-exam/part/question solution columns` | `Error` | `config:L60,L81,L84,L87` | Số cột lời giải khác `1` hoặc `2`. | Truyền `1` hoặc `2`. |
| `Accessibility policy is preamble-only` / `Invalid accessibility policy` / `Accessible figure is too tall` | `Error` | `config:L66,L67`, `accessibility:L7,L20` | Đổi `accessibility` sau `\begin{document}`, sai giá trị, hoặc hình `\VNFigure` quá cao. | Đặt ở preamble (`standard\|enhanced`) và thu gọn hình. |
| `Type size is below 8pt` / `exceeds 96pt` / `Leading is smaller than type size` / `Navigation type exceeds 12pt` / `Navigation leading exceeds 16pt` | `Error` | `config:L72-L77` | Cỡ chữ hoặc dãn dòng trong `\vnthptsetup` vi phạm ngưỡng an toàn. | Giữ `size` $\in [8,96]\text{pt}$, `leading >= size`, `navigation` $\le 12\text{pt}$/`16pt`. |

---

## PHẦN 9: NHẬT KÝ ĐỐI SOÁT SPEC vs. CODE & BẢO TOÀN ĐỘ KHỚP (RECONCILIATION LOG)

- **Cấu trúc tệp nguồn thực tế (`Code-Is-Truth`):** Trong `book-04`, tệp [src/vnthptbook.sty](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-04-20261122-vietnamese-high-school-textbooks/src/vnthptbook.sty) chỉ đóng vai trò tệp nạp gốc (`\input` 9 mô-đun `.code.tex`), còn bản mã nguồn đầy đủ của 9 mô-đun nằm tại `tests/cases/vnthptbook-*.code.tex` (đồng bộ với `reviews/design-review/final-steps4-8-2026-11-09/after/` và bản gộp `tests/cases/standalone/vnthptbook.sty`). Thư mục `src/modules/` hiện chỉ có `.gitkeep`.
- **Đối soát tài liệu cũ (`docs/FEATURES.md`, `docs/GUIDE-v3.0.md`):** Toàn bộ các lệnh mới ở v3.1 (bộ cấu hình `/vnthpt/layout` trong `config`, bộ xuất bản bìa/gáy/bìa áo trong `editorial`, và bộ trợ năng PDF trong `accessibility`) đều được trích xuất trực tiếp từ 9 tệp `.code.tex` thực tế.

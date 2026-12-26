# TÀI LIỆU THAM CHIẾU API: `stewartvn` (`book-01`)

> **Phạm vi:** Gói thiết kế sách giáo khoa/tham khảo Toán học phong cách Stewart (`book-01-20261122-stewart-textbooks`)  
> **Nguồn chân lý:** [stewartvn.sty](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-01-20261122-stewart-textbooks/src/stewartvn.sty) (`2026/11/04 v4.11`)  
> **Tài liệu bổ trợ:** [IN_HAI_MAT.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-01-20261122-stewart-textbooks/docs/IN_HAI_MAT.md)

---

<!-- API-CANONICAL-MAP:START -->
> **Hồ sơ chuẩn hóa:** Mã dự án `book-01` · Gói/Lớp `stewartvn` · Loại: Package (`.sty`) · Engine: pdfLaTeX (`T5`) · Tiền tố API: `\st...`

### Bảng Ánh xạ 9 Nhóm Chức năng Chuẩn (Canonical API Map)

| Nhóm chức năng chuẩn | Lệnh / Môi trường tương ứng trong gói |
| :--- | :--- |
| 1. Cấu hình động (`setup`) | `\stsetbook`, `\stnumbering` |
| 2. Trang bìa / Đầu sách (`frontmatter` / `cover`) | `\sttitlepage`, `\stfrontmatter`, `\sttoc` |
| 3. Mở chương / Chủ đề / Đề thi (`opener`) | `\stchapter`, `\stsection`, `\stsubsection` |
| 4. Mục tiêu / Yêu cầu cần đạt (`objectives`) | `stobjectives` |
| 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`) | `\stthm*`, `\stformula`, `\stcformula`, `\stconcept` |
| 6. Ví dụ mẫu (`example`) | `stexample` |
| 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`) | `\stpractice`, `\stexercises`, `stmcq`, `sttfq`, `stsaq`, `stessay` |
| 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`) | `stsolution`, `\loigiai`, `\stkey`, `\stprintsolutions`, `\stshowanswers`, `\sthideanswers` |
| 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`) | `\stmarginnote`, `\stwarningmargin`, `\stbiobox`, `\sttipcasio`, `stchapterreview` |
<!-- API-CANONICAL-MAP:END -->

## PHẦN 1: TỔNG QUAN HỆ THỐNG, KIẾN TRÚC & QUICK START

### 1.1. Thông tin định danh
- **Tên gói:** `stewartvn`
- **Phiên bản & Ngày phát hành:** `v4.11` (`2026/11/04`) `[Source: stewartvn.sty :: \ProvidesPackage]`
- **Loại hệ thống:** **Loại C — Hệ thống Lai (Thiết kế Sách + Engine Đo thử / Thu thập Đáp án & Vẽ Đồ thị/Bảng biến thiên)** (chủ đạo là **Thiết kế Sách / Giao diện**, tích hợp lớp logic `expl3` kiểm tra dữ liệu đầu vào, engine đo thử `st@trial` tự động chọn bố cục lời giải và hệ thống lưu trữ-xuất đáp án một nguồn `M12`).
- **Phạm vi ứng dụng:** Biên soạn sách giáo khoa, sách tham khảo và tuyển tập bài tập Toán học THPT Việt Nam (theo cấu trúc 4 dạng bài tập 2025+: Trắc nghiệm nhiều lựa chọn, Đúng/Sai, Trả lời ngắn OMR 4 ký tự, Tự luận).

### 1.2. Yêu cầu Môi trường & Đồ thị Phụ thuộc
- **Định dạng & Engine:** `LaTeX2e`, biên dịch bằng **`pdfLaTeX`** (mã hóa UTF-8, bảng mã phông `T5` cho tiếng Việt). `[Source: stewartvn.sty :: L3, L101-L103]`
- **Gói phụ thuộc cốt lõi (nạp tự động theo thứ tự trong `M01`, `M02`, `M14`):**
  1. `kvoptions` (nạp tại `M01` để phân tích tùy chọn lề/in hai mặt trước khi tính lưới).
  2. Tiếng Việt & Toán học: `inputenc` (`utf8`), `fontenc` (`T5`), `babel` (`vietnamese`), `etoolbox`, `xparse`, `graphicx`, `amsmath`, `amssymb`.
  3. Phông chữ & Vi kiểu chữ: `mathptmx`, `helvet` (`scaled=0.92`), `microtype` (`protrusion=false,expansion=true,tracking=true`).
  4. Danh sách & Đồ họa: `enumitem`, `xcolor`, `tikz` (thư viện `arrows.meta`, `calc`, `patterns`, `decorations.pathreplacing`, `positioning`, `backgrounds`, `shapes.geometric`), `tcolorbox` (`most`).
  5. Bố cục trang: `geometry`, `changepage` (`strict`), `fancyhdr`, `truncate`, `needspace`.
  6. Nạp có điều kiện / nạp muộn:
     - `marginfix` (chỉ nạp qua `\AtEndOfPackage` khi truyền tùy chọn `marginfix`).
     - `hyperref` (`hidelinks,unicode,pdfpagelabels,plainpages=false`) được nạp cuối cùng tại `M14` nếu người dùng chưa nạp trước (`\@ifpackageloaded{hyperref}`).

> [!IMPORTANT]
> **Lưu ý về thứ tự nạp gói & biên dịch:**
> - Không nạp `hyperref` với các tùy chọn xung đột trước `stewartvn`; nếu tự nạp `hyperref`, gói sẽ giữ cấu hình của bạn và chỉ bổ sung `\theH*` + `\*autorefname`.
> - Khi dùng `twoside` hoặc bài tập toàn chiều rộng (`full`), cần biên dịch tối thiểu **2–3 lần** (`latexmk`) để `changepage` (`\checkoddpage`), `\pageref*` và mục lục hội tụ đúng trang chẵn/lẻ.

### 1.3. Bản đồ Kiến trúc Mô-đun
`stewartvn.sty` được tổ chức thành một tệp duy nhất gồm **14 khối chức năng nội bộ** (`[M01]`–`[M14]`):

| Khối | Tên & Vai trò | Giao diện Công khai chính |
| :--- | :--- | :--- |
| `[M01]` | Cấu hình & Tùy chọn | Tùy chọn gói `mode`, `theme`, `marginfix`, `inner`, `outer`, `bindingoffset`, `openright`, `openany`, `twoside`, `oneside` |
| `[M02]` | Nền tảng & Kiểm tra đầu vào | Không có lệnh soạn nội dung; cung cấp bộ kiểm tra `STV-*` |
| `[M03]` | Phông chữ & Bảng màu | `\stbodyfont`, `\stsupportfont`, `\stlabelfont`, `\stsetsupport*`, `\stsetlabel*`, bảng màu `st*` |
| `[M04]` | Hình học trang & Lề ngoài | Khung A4 (`marginparwidth=3.8cm`, `marginparsep=0.6cm`), trợ giúp căn trục lề chẵn/lẻ |
| `[M05]` | Trạng thái sách, Đánh số & Tham chiếu | `\stsetbook`, `\stnumbering`, `\stthm*`, `\streset*`, `\stqref`, `\stshowanswers`, `\stexfull*` |
| `[M06]` | Điều hướng: Đầu/Chân trang & Mục lục | Kiểu trang `stewart`, `stopener`; `\sttoc`, `\tableofcontents` |
| `[M07]` | Cấu trúc sách: Bìa, Chương, Bài, Mục | `\sttitlepage`, `\stfrontmatter`, `\stmainmatter`, `\stchapter`, `\stsection`, `stobjectives`, `\stsubsection` |
| `[M08]` | Nội dung Lý thuyết | `stdefinition`, `sttheorem`, `stcorollary`, `stproperty`, `\stformula`, `stproof`, `\stqedhere`, `stdiscovery` |
| `[M09]` | Ví dụ, Lời giải & Đo thử | `stexample`, `stsolution`, `\stsolstep`, `\stconclusion`, `\stresult`, `\stexplain`, `\sttwocolsol`, `\stpractice`, API `st*trial*` |
| `[M10]` | Thành phần hỗ trợ & Công cụ trực quan | `\stmargin*`, `\stbiobox`, `\stwarningmargin`, `stmodeling`, `\modelphase`, `stproject`, `\stprojfig`, `\stbbt*`, `\immini`, `stgraph`, `ststrategy`, `stpitfall`, `sttip` |
| `[M11]` | Bài tập & Các dạng câu hỏi | `\stexercises`, `\stexpart`, `stmcq`/`\choices`, `sttfq`/`\tfchoices`, `stsaq`, `stessay`, `\True`, `\sticon*` |
| `[M12]` | Kho đáp án & Xuất lời giải | `\loigiai`, `\stprintsolutions`, `\stdung`, `\stsai` |
| `[M13]` | Tổng kết chương & Bảng tra lệnh | `stchapterreview`, `\stconcept`, `\stcformula`, `\stmindmap`, `\stmmitem`, `\stcs*`, `\stcmd`, `\starg`, `\stopt` |
| `[M14]` | Khởi tạo, Hook & Tích hợp cuối gói | Hook `\AddToHook`, `\pretocmd`, `\AtBeginDocument`, nạp `hyperref` |

### 1.4. Ví dụ Tối thiểu Chạy ngay (Minimal Working Example — MWE)
```latex
\documentclass[11pt,a4paper]{article}
\usepackage[marginfix,mode=student,theme=stewart]{stewartvn}

\stsetbook{Giải tích 12 \textperiodcentered\ Chương trình 2025+}

\begin{document}
\sttitlepage{Giải tích 12}{Hàm số và Ứng dụng Đạo hàm}{Nguyễn Văn A}{2026}
\sttoc
\stmainmatter

\stchapter{1}{Ứng dụng đạo hàm}{Khảo sát sự biến thiên của hàm số bậc ba.}{%
  \draw[stCrimson,thick] (-2,-1) .. controls (-0.5,2) and (0.5,-2) .. (2,1);
}

\stsection{1.1}{Tính đơn điệu của hàm số}
\begin{stobjectives}
  \item Nhận biết khoảng đồng biến, nghịch biến qua dấu đạo hàm.
\end{stobjectives}

\begin{sttheorem}[Điều kiện đủ đơn điệu]\label{thm:dondieu}
  Nếu $f'(x) > 0$ trên $(a;b)$ thì $f$ đồng biến trên $(a;b)$.
\end{sttheorem}

\begin{stexample}[mucdo=TH]{Xét chiều biến thiên}
  Xét hàm số $y = x^3 - 3x$.
  \begin{stsolution}
    Ta có $y' = 3x^2 - 3 = 0 \Leftrightarrow x = \pm 1$.
    \stbbtcubic*{-1}{1}{$2$}{$-2$}
    \stconclusion{Hàm số nghịch biến trên $(-1;1)$.}
  \end{stsolution}
\end{stexample}

\stexercises{1.1}
\stexpart{PHẦN I}{Trắc nghiệm nhiều lựa chọn}{Chọn một đáp án đúng.}
\begin{stmcq}[mucdo=NB]
  Hàm số $y = x^2$ đồng biến trên khoảng nào?
  \choices{$(-\infty;0)$}{\True $(0;+\infty)$}{$\mathbb{R}$}{$(-1;1)$}
  \loigiai{Vì $y' = 2x > 0 \Leftrightarrow x > 0$.}
\end{stmcq}

\stprintsolutions
\end{document}
```

---

## PHẦN 2: TÙY CHỌN KHỞI TẠO & CẤU HÌNH TOÀN CỤC (OPTIONS & CASCADE)

### 2.1. Bảng 100% Package Options
Tất cả tùy chọn truyền qua `\usepackage[<options>]{stewartvn}`. `[Source: stewartvn.sty :: M01, L57-L89]`

| Tên tùy chọn | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Tương tác với tùy chọn khác | Neo nguồn |
| :--- | :--- | :--- | :--- | :--- |
| `mode` | `enum`: `student`, `teacher`, `keyonly` | `student` | `student`: ẩn đáp án trong đề, in đủ ma trận + lời giải tại `\stprintsolutions`. `teacher`: bật `\stshowanswers`, tô/khoanh đáp án ngay trong đề và in hộp lời giải ngay dưới mỗi câu. `keyonly`: `\stprintsolutions` chỉ in Khối 1 (ma trận đáp án nhanh). Sai giá trị báo lỗi `STV-MODE`. | `L68, L70-L72, L84, L594-L598` |
| `theme` | `enum`: `stewart`, `cambridge`, `oxford`, `monochrome` | `stewart` | Chọn bảng màu chủ đề (`stCrimson`, `stBlue`, `stGold`, `stWarmBg`, `stSlate`, `stNB`, `stPastel`, `stOK`, `stNO`, `stMark`). `monochrome` dùng thang xám thuần (`\definecolor{...}{gray}{...}`) cho in 1 màu. Sai giá trị báo lỗi `STV-THEME`. | `L69, L73-L76, L86, L365-L409` |
| `marginfix` | `void` (Cờ) | Tắt | Đăng ký `\AtEndOfPackage{\RequirePackage{marginfix}}` để chống trôi/chồng lề `\marginpar`. | `L77` |
| `inner` | `dim` (> 0pt) | `2.0cm` | Lề trong (lề gáy). Kiểm tra bằng `\st@checkpositivedim` và tổng lề A4 (`< 21cm`, vùng chữ `> 2.15cm`); sai báo `STV-DIMENSION` hoặc `STV-GRID` và hồi về `2cm`. | `L59, L441-L459` |
| `outer` | `dim` ($\ge 4.4\text{cm}$) | `5.2cm` | Lề ngoài (chứa cột ghi chú `3.8cm` + khe `0.6cm`). Nếu `< 4.4cm` báo lỗi `STV-GRID` và hồi về `5.2cm`. | `L60, L443-L459` |
| `bindingoffset` | `dim` ($\ge 0\text{pt}$) | `0pt` | Phần bù đóng gáy cộng vào lề trong. Kiểm tra `\st@checknonnegdim`. | `L61, L445-L459` |
| `openright` | `bool`: `true`, `false` (hoặc không giá trị = `true`) | `false` | Khi `true` kết hợp `twoside`, `\stchapter` chèn trang trắng chẵn (verso) trống nếu cần để chương mới mở ở trang lẻ (recto). | `L62, L495-L499` |
| `openany` | `void` (Cờ) | Tắt | Đặt `openright=false` (`\st@print@openrightfalse`), cho phép chương mới mở ở trang bất kỳ. | `L63` |
| `twoside` | `void` (Cờ) | Kế thừa class | Bật chế độ in hai mặt (`\@twosidetrue\@mparswitchtrue`): đảo lề ngoài chẵn/lẻ, đầu/chân trang đối xứng `[LE,RO]` và dịch trục lề ngoài bằng `\checkoddpage`. | `L64, L469-L493` |
| `oneside` | `void` (Cờ) | Kế thừa class | Bật chế độ in một mặt (`\@twosidefalse\@mparswitchfalse`): ghi chú luôn ở lề phải. | `L65` |

> [!NOTE]
> Truyền tùy chọn không xác định (không thuộc `kvoptions` `stprint` và không phải `mode`/`theme`/`marginfix`) sẽ phát `\PackageWarning{stewartvn}{Unknown option ...}` và bị bỏ qua. `[Source: stewartvn.sty :: L87]`

### 2.2. Lệnh Cấu hình Toàn cục
Gói không gom tất cả vào một lệnh `\stsetup{...}` duy nhất mà phân tách theo từng miền chức năng (có tác dụng toàn cục trừ khi bọc trong group hoặc ghi đè cục bộ):
- **Định danh & Đánh số:** `\stsetbook{<tiêu đề>}`, `\stnumbering{section|chapter|continuous}`, `\stthmsectionnumbers`, `\stthmplainnumbers`, `\stresetex`, `\stresethm`.
- **Phông theo vai trò:** `\stsetsupportfont{<cỡ>}{<dãn dòng>}`, `\stsetlabelfont{<cỡ>}{<dãn dòng>}`, và các biến thể riêng serif/sans (`\stsetsupportserif`, `\stsetsupportsans`, `\stsetlabelserif`, `\stsetlabelsans`).
- **Chế độ hiển thị & Đo thử:** `\stshowanswers`, `\sthideanswers`, `\stexfullon`, `\stexfulloff`, `\stsetsolutionlayout{auto|columns|stacked}`, `\stsettrialmode{guarded|off}`.

### 2.3. Luật Thứ tự Ưu tiên (Configuration Cascade)
Thứ tự ghi đè từ thấp đến cao:
1. **Mặc định gói (`stewartvn.sty`)** $\to$
2. **Package Options** (`\usepackage[...]{stewartvn}`, đánh giá lúc nạp gói) $\to$
3. **Lệnh cấu hình toàn cục** trong preamble hoặc thân bài (`\stsetsolutionlayout`, `\stsettrialmode`, `\stnumbering`, `\stshowanswers`...) $\to$
4. **Tùy chọn cấp nhóm / phần** (`\stexercises[full]`, reset bởi mỗi lần gọi `\stexercises` mới) $\to$
5. **Tùy chọn cục bộ trên từng lệnh/môi trường** (VD: `\stexplain[layout=stacked]`, `\stmcq[mucdo=VDC]`, `\stbbt[colw=2.0]`, `\immini[ratio=0.4]`).

---

## PHẦN 3: NỀN TẢNG HỆ THỐNG — DESIGN TOKENS (SSOT)

### 3.1. Bảng Màu Ngữ nghĩa (Design Tokens: `COL-*`)
Tất cả màu được định nghĩa bằng `\definecolor` / `\colorlet` tại `[M03]` (`L365-L425`). Có thể ghi đè an toàn bằng `\colorlet` hoặc `\definecolor` sau `\usepackage{stewartvn}` (hoặc trong group `{...}` để giới hạn phạm vi).

| Token màu | Vai trò ngữ nghĩa | `stewart` (Mặc định) | `cambridge` | `oxford` | `monochrome` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `stCrimson` | Tiêu đề, định lý, ô số trang, mũi tên BBT | `RGB(165,28,48)` | `RGB(0,112,82)` | `RGB(14,40,100)` | `gray(0.12)` |
| `stBlue` | Ví dụ, phương pháp, hệ trục, ghi chú lề | `RGB(0,114,178)` | `RGB(0,120,138)` | `RGB(125,22,48)` | `gray(0.30)` |
| `stGold` | Viền định nghĩa, gạch nhấn, nhãn cảnh báo | `RGB(218,155,40)` | `RGB(201,153,17)` | `RGB(190,150,60)` | `gray(0.55)` |
| `stWarmBg` | Nền kem ấm của hộp lý thuyết & thẻ đáp án | `RGB(252,249,242)` | `RGB(250,249,238)` | `RGB(249,248,244)` | `gray(0.96)` |
| `stSlate` | Thanh tiêu đề bài, đầu/chân trang, chữ tối | `RGB(45,55,72)` | `RGB(28,58,52)` | `RGB(28,36,58)` | `gray(0.18)` |
| `stNB` | Mức độ Nhận biết (`NB`), dấu đúng | `RGB(46,139,87)` | `RGB(110,158,40)` | `RGB(46,125,80)` | `gray(0.40)` |
| `stPastel` | Nền cột tư duy / hộp lời giải giáo viên | `RGB(236,245,251)` | `RGB(228,244,240)` | `RGB(232,236,246)` | `gray(0.92)` |
| `stOK` | Nút `(Đ)`, nhãn `\stdung`, chip đáp án đúng | `RGB(26,115,60)` | `RGB(0,110,70)` | `RGB(22,110,60)` | `gray(0.08)` |
| `stNO` | Nút `(S)`, nhãn `\stsai` | `RGB(196,40,40)` | `RGB(176,48,40)` | `RGB(170,25,45)` | `gray(0.45)` |
| `stMark` | Bút chấm giáo viên (khoanh A/B/C/D ở `teacher`) | `RGB(214,32,39)` | `RGB(204,32,32)` | `RGB(204,32,32)` | `gray(0)` |

**Màu dẫn xuất cố định (`\colorlet`):**
- **Mức độ (`mucdo`):** `stNB` (1 sao), `stTH` = `stBlue` (2 sao), `stVD` = `stGold!90!black` (3 sao), `stVDC` = `stCrimson` (4 sao). Biến động `stExCol` trỏ tới màu của ví dụ/câu hỏi hiện hành. `[Source: L414-L416, L1216-L1222]`
- **Lĩnh vực (`linhvuc` trong `stmodeling`):** `stFieldKT` = `stGold!90!black` (Kinh tế), `stFieldVL` = `stBlue` (Vật lý), `stFieldSH` = `stNB` (Sinh học), `stFieldKY` = `stSlate` (Kỹ thuật). Biến động `stModCol` trỏ tới màu lĩnh vực hiện hành. `[Source: L422-L425, L1622-L1628]`

### 3.2. Phân cấp Chữ & Vai trò Đọc (`TYP-*`)
- **Phông mặc định:** Thân bài `mathptmx` (Times + Toán học tương thích), nhãn/tiêu đề `helvet` (`scaled=0.92`), `\baselinestretch` = `1.08`, `\parindent` = `1.4em`, `\parskip` = `0pt`, `\emergencystretch` = `2em`, `\clubpenalty` = `\widowpenalty` = `\displaywidowpenalty` = `10000`. `[Source: L108-L109, L318-L322]`
- **Vai trò đọc (`Reading Roles`):**
  - `body` (`\stbodyfont`): ánh xạ `\normalsize`.
  - `support` (`\stsupportfont`): mặc định `9.5pt` / dãn dòng `12.5pt` (dùng cho ghi chú lề, cột tư duy, chú thích hình).
  - `label` (`\stlabelfont`): mặc định `8pt` / dãn dòng `10pt` (dùng cho đầu/chân trang, nhãn hộp, nhãn câu).
  - **Bù tỷ lệ Helvetica (`0.92`):** Khi họ phông hiện tại là `phv` (Helvetica), `\st@readingfont` tự động chia cỡ chữ danh nghĩa cho `0.92` (`\fp_eval:n { round((#1)/0.92,5) }`) với `\linespread{1}` để giữ kích thước hiển thị đồng nhất giữa serif và sans-serif. Hook tại `M14` tự động giữ vai trò khi đổi `\rmfamily`/`\sffamily`/`\ttfamily` và hủy vai trò khi gọi `\fontsize`. `[Source: L325-L348, L3185-L3189]`

### 3.3. Hình học Trang & Token Kích thước Mở rộng
- **Trang chuẩn:** Khổ A4 (`21cm x 29.7cm`), `top=2.4cm`, `bottom=2.4cm`, `marginparwidth=3.8cm`, `marginparsep=0.6cm`, `headheight=15pt`, `headsep=0.55cm`, `footskip=1.15cm`, `marginparpush=6pt`. `[Source: L460-L466]`
- **Token kích thước có thể `\renewcommand`:**
  - Mở chương (`M07`, `L862-L866`): `\stOpenerHeight` (`12.3cm`), `\stOpenerPanel` (`15.0cm`), `\stOpenerLeft` (`8.5cm`), `\stOpenPicW` (`8.9cm`), `\stOpenPicH` (`9.4cm`).
  - Hình lề & Dự án (`M10`, `L1568, L1671`): `\stMarginFigH` (`3.0cm`), `\stProjFigH` (`4.6cm`).

### 3.4. Quy ước Kiểu dữ liệu & Đơn vị Kiểm tra Đầu vào (`M02`)
Mọi tham số có kiểm tra hợp lệ đều dùng bộ validator `expl3` (`L128-L306`):
- `number`: Số thập phân hữu hạn, **không đơn vị**, khớp `\A[+\-]?(?:\d+(?:\.\d*)?|\.\d+)\Z`.
- `positive`: `number` và giá trị `> 0`.
- `nonnegative`: `number` và giá trị $\ge 0$.
- `dim`: Thanh ghi chiều dài TeX hoặc số kèm đơn vị (`pt|mm|cm|in|bp|pc|dd|cc|sp|em|ex`) hoặc tỷ lệ `\linewidth`, `\textwidth`, `\textheight`, `\paperwidth`, `\paperheight`, `\columnwidth`.
- `enum`: Chuỗi khớp chính xác danh sách cho phép (sau khi cắt khoảng trắng đầu/cuối).
- `saq-answer`: Chuỗi đáp án trả lời ngắn tối đa **4 ký tự**, khớp `\A-?\d+(?:,\d+)?\Z` (chỉ chữ số, dấu `-` đầu tùy chọn, dấu phẩy `,` thập phân; **cấm** dấu chấm `.` và lệnh toán).

---

## PHẦN 4: MA TRẬN BAO PHỦ & TRA CỨU NHANH 100% PUBLIC API (QUICK INDEX)

| Symbol / Môi trường | Loại | Nhóm chức năng | Cú pháp rút gọn | Mô tả 1 dòng | File nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `mode` | Package Option | Cấu hình | `mode=student\|teacher\|keyonly` | Chế độ hiển thị đáp án/lời giải | `stewartvn.sty` |
| `theme` | Package Option | Cấu hình | `theme=stewart\|cambridge\|oxford\|monochrome` | Chọn bảng màu chủ đề toàn sách | `stewartvn.sty` |
| `marginfix` | Package Option | Cấu hình | `marginfix` | Nạp `marginfix` cuối gói để chống chồng lề | `stewartvn.sty` |
| `inner`, `outer`, `bindingoffset` | Package Option | Hình học trang | `inner=2.0cm,outer=5.2cm,bindingoffset=0pt` | Đặt lề trong, lề ngoài và phần bù gáy | `stewartvn.sty` |
| `openright`, `openany` | Package Option | Hình học trang | `openright[=true\|false]`, `openany` | Mở chương ở trang lẻ hoặc trang bất kỳ | `stewartvn.sty` |
| `twoside`, `oneside` | Package Option | Hình học trang | `twoside`, `oneside` | Chế độ in hai mặt hoặc một mặt | `stewartvn.sty` |
| `\stbodyfont`, `\stsupportfont`, `\stlabelfont` | Command | Phông chữ | `\stsupportfont` | Chuyển cỡ/dãn dòng theo vai trò đọc | `stewartvn.sty` |
| `\stsetsupportserif`, `\stsetsupportsans`, `\stsetsupportfont` | Command | Phông chữ | `\stsetsupportfont{size}{lead}` | Đặt cỡ chữ & dãn dòng cho vai trò `support` | `stewartvn.sty` |
| `\stsetlabelserif`, `\stsetlabelsans`, `\stsetlabelfont` | Command | Phông chữ | `\stsetlabelfont{size}{lead}` | Đặt cỡ chữ & dãn dòng cho vai trò `label` | `stewartvn.sty` |
| `\stsetbook` | Command | Trạng thái & Số | `\stsetbook{title}` | Đặt tên sách hiển thị ở bìa và chân trang | `stewartvn.sty` |
| `\stnumbering` | Command | Trạng thái & Số | `\stnumbering{section\|chapter\|continuous}` | Chính sách đánh số ví dụ, công thức, định lý | `stewartvn.sty` |
| `\stthmsectionnumbers`, `\stthmplainnumbers` | Command | Trạng thái & Số | `\stthmsectionnumbers` | Ghi đè riêng chính sách đánh số định lý | `stewartvn.sty` |
| `\stresetex`, `\stresethm` | Command | Trạng thái & Số | `\stresetex`, `\stresethm` | Đặt lại bộ đếm `stex` hoặc `stthm` về 0 | `stewartvn.sty` |
| `\stqref` | Command | Tham chiếu | `\stqref{label}` | Tạo liên kết tham chiếu kèm tên ngữ nghĩa | `stewartvn.sty` |
| `\stshowanswers`, `\sthideanswers` | Command | Công tắc chế độ | `\stshowanswers`, `\sthideanswers` | Bật/tắt tô đáp án ngay trong đề bài | `stewartvn.sty` |
| `\stexfullon`, `\stexfulloff` | Command | Công tắc chế độ | `\stexfullon`, `\stexfulloff` | Bật/tắt chế độ câu hỏi trải rộng qua cột lề | `stewartvn.sty` |
| `stewart`, `stopener` | Page Style | Điều hướng | `\pagestyle{stewart}` | Kiểu đầu/chân trang thường và trang mở đầu | `stewartvn.sty` |
| `\sttoc`, `\tableofcontents` | Command | Điều hướng | `\sttoc` | In trang Mục lục 3 cấp phong cách Stewart | `stewartvn.sty` |
| `\sttitlepage` | Command | Cấu trúc sách | `\sttitlepage{t}{sub}{auth}{yr}` | Dựng trang bìa toàn trang A4 | `stewartvn.sty` |
| `\stfrontmatter`, `\stmainmatter` | Command | Cấu trúc sách | `\stfrontmatter`, `\stmainmatter` | Chuyển đánh số trang La Mã $\leftrightarrow$ Ả Rập | `stewartvn.sty` |
| `\stchapter` | Command | Cấu trúc sách | `\stchapter[short]{n}{title}{app}{tikz}` | Mở chương mới kèm khung minh họa TikZ | `stewartvn.sty` |
| `\stOpenerHeight`, `\stOpenerPanel`, `\stOpenerLeft`, `\stOpenPicW`, `\stOpenPicH` | Token / Constant | Cấu trúc sách | `\renewcommand*{\stOpenerHeight}{...}` | Kích thước khối mở chương | `stewartvn.sty` |
| `\stsection` | Command | Cấu trúc sách | `\stsection[short]{num}{title}` | Tiêu đề bài học có ô vuông đỏ & thanh ngang | `stewartvn.sty` |
| `stobjectives` | Environment | Cấu trúc sách | `\begin{stobjectives}...\end{stobjectives}` | Hộp mục tiêu bài học dạng danh sách | `stewartvn.sty` |
| `\stsubsection` | Command | Cấu trúc sách | `\stsubsection{title}` | Tiêu đề mục nhỏ có ô vuông xanh & vào TOC | `stewartvn.sty` |
| `stdefinition`, `sttheorem`, `stcorollary`, `stproperty` | Environment | Lý thuyết | `\begin{sttheorem}[title]...\end{sttheorem}` | Các hộp định nghĩa, định lý, hệ quả, tính chất | `stewartvn.sty` |
| `\stformula` | Command | Lý thuyết | `\stformula[label]{num\|auto}{math}` | Hộp công thức đóng khung, đánh số bên phải | `stewartvn.sty` |
| `stproof`, `\stqedhere` | Env + Cmd | Lý thuyết | `\begin{stproof}[title]...\end{stproof}` | Khối chứng minh có vạch trái và ô QED `\blacksquare` | `stewartvn.sty` |
| `stdiscovery` | Environment | Lý thuyết | `\begin{stdiscovery}{title}...\end{stdiscovery}` | Hộp hoạt động khám phá có biểu tượng kính lúp | `stewartvn.sty` |
| `stexample` | Environment | Ví dụ & Giải | `\begin{stexample}[keys]{title}...\end{stexample}` | Hộp ví dụ có sao mức độ (`NB`/`TH`/`VD`/`VDC`) | `stewartvn.sty` |
| `stsolution` | Environment | Ví dụ & Giải | `\begin{stsolution}...\end{stsolution}` | Luồng lời giải ngắt trang được, tự lặp nhãn tiếp | `stewartvn.sty` |
| `\stsolstep`, `\stconclusion`, `\stresult` | Command | Ví dụ & Giải | `\stsolstep{t}`, `\stconclusion{c}`, `\stresult{m}{c}` | Bước giải, dòng kết luận và khối giữ liền kết quả | `stewartvn.sty` |
| `\stexplain`, `\sttwocolsol` | Command | Ví dụ & Giải | `\stexplain[opts]{m}{a}`, `\sttwocolsol[t][o]{w}{a}` | Bố cục 2 cột (làm bài + tư duy) tự xếp chồng | `stewartvn.sty` |
| `\stsetsolutionlayout`, `\stsettrialmode` | Command | Đo thử | `\stsetsolutionlayout{...}`, `\stsettrialmode{...}` | Cấu hình bố cục lời giải & chế độ đo thử | `stewartvn.sty` |
| `\stfinalonly`, `\stmeasureas`, `\stregistertrialcount`, `\stregistertrialmacro` | Command | Đo thử | `\stmeasureas{trial}{final}` | Giao thức bảo vệ lệnh có tác dụng phụ khi đo thử | `stewartvn.sty` |
| `\stpractice` | Command | Ví dụ & Giải | `\stpractice{problem}{ans}` | Hộp bài luyện tập tương tự kèm đáp số góc phải | `stewartvn.sty` |
| `\stmargin`, `\stmarginnote`, `\stmarginfig`, `\stMarginFigH`, `\stbiobox`, `\stwarningmargin` | Cmd + Token | Ghi chú lề | `\stmarginnote{t}{c}`, `\stbiobox{n}{y}{d}` | Hệ thống ghi chú, hình vẽ, tiểu sử và cảnh báo ở lề | `stewartvn.sty` |
| `stmodeling`, `\modelphase` | Env + Cmd | Hỗ trợ | `\begin{stmodeling}[linhvuc=...]{t}...\end{stmodeling}` | Khung mô hình hóa toán học theo 4 lĩnh vực | `stewartvn.sty` |
| `stproject`, `\stprojfig`, `\stProjFigH`, `stprojq` | Env + Cmd | Hỗ trợ | `\begin{stproject}[tag]{t}...\end{stproject}` | Khung dự án ứng dụng kèm hình & danh sách câu hỏi | `stewartvn.sty` |
| `\stbbt`, `\stbbtquad`, `\stbbtcubic`, `\stbbtquartic` | Command | Trực quan | `\stbbt*[opts]{x}{s}{y}` | Vẽ bảng biến thiên tổng quát & bậc 2, 3, 4 | `stewartvn.sty` |
| `\immini` | Command | Trực quan | `\immini[opts]{text}{fig}` | Dàn chữ bên trái và hình/bảng bên phải | `stewartvn.sty` |
| `stgraph` | Environment | Trực quan | `\begin{stgraph}[opts]...\end{stgraph}` | Hệ trục tọa độ $Oxy$ kèm lưới và vạch chia | `stewartvn.sty` |
| `ststrategy`, `\ststep` | Env + Cmd | Tư duy | `\begin{ststrategy}{t}\ststep{n}{s}{b}\end{ststrategy}` | Khung phương pháp giải từng bước nối mũi tên | `stewartvn.sty` |
| `stpitfall`, `\stcompare`, `\stwhy` | Env + Cmd | Tư duy | `\begin{stpitfall}{t}\stcompare{w}{r}\stwhy{e}\end{stpitfall}` | Khung đối chiếu Sai/Đúng và giải thích nguyên nhân | `stewartvn.sty` |
| `sttip`, `\sttipitem`, `\sttipcasio`, `\stkey` | Env + Cmd | Tư duy | `\begin{sttip}{t}\sttipitem{c}{f}...\end{sttip}` | Hộp mẹo giải nhanh trắc nghiệm và bấm máy Casio | `stewartvn.sty` |
| `\stexercises`, `\stexpart` | Command | Bài tập | `\stexercises[full]{t}`, `\stexpart{p}{t}{d}` | Banner mở mục bài tập và thanh phân phần I–IV | `stewartvn.sty` |
| `stmcq`, `\choices`, `\True` | Env + Cmd | Bài tập | `\begin{stmcq}[opts]...\choices{A}{B}{C}{D}\end{stmcq}` | Câu trắc nghiệm 4 lựa chọn, tự chia 4/2/1 cột | `stewartvn.sty` |
| `sttfq`, `\tfchoices` | Env + Cmd | Bài tập | `\begin{sttfq}[opts]...\tfchoices{a}{b}{c}{d}\end{sttfq}` | Câu trắc nghiệm Đúng/Sai 4 ý a–d | `stewartvn.sty` |
| `stsaq` | Environment | Bài tập | `\begin{stsaq}[opts]{ans}...\end{stsaq}` | Câu trả lời ngắn kèm phiếu OMR 4 ô | `stewartvn.sty` |
| `stessay`, `\sticon`, `\sticonlegend` | Env + Cmd | Bài tập | `\begin{stessay}[diem=...,icon=...]...\end{stessay}` | Câu tự luận kèm thang điểm và icon Stewart | `stewartvn.sty` |
| `\loigiai`, `\stprintsolutions`, `\stdung`, `\stsai` | Command | Kho đáp án | `\loigiai{...}`, `\stprintsolutions[title]` | Lưu lời giải một nguồn & xuất ma trận/chi tiết | `stewartvn.sty` |
| `stchapterreview`, `\stconcept`, `\stcformula`, `\stmindmap`, `\stmmitem` | Env + Cmd | Tổng kết | `\begin{stchapterreview}...\end{stchapterreview}` | Trang tổng kết chương và sơ đồ tư duy 4 nhánh | `stewartvn.sty` |
| `\stcurmode`, `\stcurtheme`, `\stcmd`, `\starg`, `\stopt`, `\stcsgroup`, `\stcsrow`, `\stswatch`, `\stcstheme`, `stcsbox` | Cmd + Env | Tài liệu hóa | `\stcsgroup{...}{...}`, `\stcsrow{...}{...}` | Bộ trợ giúp trình bày bảng tra cứu nhanh (cheat sheet) | `stewartvn.sty` |

---

## PHẦN 5: ĐẶC TẢ CHI TIẾT PUBLIC API (DETAILED REFERENCE)

### 5.1. Phông chữ theo Vai trò Đọc & Định danh Sách

#### `\stbodyfont`, `\stsupportfont`, `\stlabelfont`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: \stbodyfont, \stsupportfont, \stlabelfont (L349-L351)]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` (`\st@readingfont` dùng `\fontsize` + `\selectfont`) • `Local Mutation` (thay đổi phông trong group hiện tại và đặt `\st@activerole`)

**Cú pháp đầy đủ**
```latex
\stbodyfont
\stsupportfont
\stlabelfont
```

**Mô tả & Hợp đồng Hành vi (Behavioral Contract)**
- **Chức năng cốt lõi:**
  - `\stbodyfont`: Gọi `\normalsize` (kế thừa cỡ thân bài của document class, kết hợp `\baselinestretch=1.08`).
  - `\stsupportfont`: Áp dụng vai trò `support` (mặc định `9.5pt` / dãn dòng `12.5pt`).
  - `\stlabelfont`: Áp dụng vai trò `label` (mặc định `8pt` / dãn dòng `10pt`).
- **Độ ưu tiên & Kế thừa:** Đặt `\linespread{1}` và kiểm tra họ phông `\f@family`: nếu là `phv` (Helvetica), tự động chia cỡ chữ danh nghĩa cho `0.92` (`\st@helvsize`) để bù tỷ lệ `scaled=0.92` của gói `helvet`. Các hook tại `M14` tự động gọi lại `\st@readingfont` khi chuyển `\rmfamily`, `\sffamily`, `\ttfamily`, `\normalfont`, và tự động xóa `\st@activerole` khi gọi `\fontsize` trực tiếp.

**Ví dụ Sử dụng (Self-Contained)**
```latex
{\sffamily\stsupportfont Ghi chú phụ bằng Helvetica đã bù tỷ lệ.}
{\stlabelfont Nhãn nhỏ 8pt/10pt.}
```

---

#### `\stsetsupportserif`, `\stsetsupportsans`, `\stsetsupportfont`, `\stsetlabelserif`, `\stsetlabelsans`, `\stsetlabelfont`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L352-L357]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation` (dùng `\def` trên `\st@support*` / `\st@label*` trong scope hiện tại)

**Cú pháp đầy đủ**
```latex
\stsetsupportserif{<size>}{<leading>}
\stsetsupportsans{<size>}{<leading>}
\stsetsupportfont{<size>}{<leading>}
\stsetlabelserif{<size>}{<leading>}
\stsetlabelsans{<size>}{<leading>}
\stsetlabelfont{<size>}{<leading>}
```

**Bảng Tham số & Tùy chọn**
| Tham số / Key | Bắt buộc | Kiểu & Đơn vị | Mặc định | Ràng buộc & Ý nghĩa chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| `{<size>}` | Có | `positive` (số thực, không đơn vị, tính bằng `pt`) | `9.5` (support), `8` (label) | Cỡ chữ hiệu dụng `> 0`. |
| `{<leading>}` | Có | `positive` (số thực, không đơn vị, tính bằng `pt`) | `12.5` (support), `10` (label) | Dãn dòng; bắt buộc $\ge$ `<size>`. |

**Trường hợp Biên, Suy biến & Ngoại lệ**
- **Lỗi & Cảnh báo:** `STV-NUMBER` / `STV-POSITIVE` nếu `<size>` hoặc `<leading>` không phải số dương không đơn vị; `STV-LEADING` nếu `<leading> < <size>`. Khi lỗi xảy ra, giá trị cũ được giữ nguyên.

**Ví dụ Sử dụng (Self-Contained)**
```latex
\stsetsupportfont{10}{13}
\stsetlabelsans{8.5}{10.5}
```

---

#### `\stsetbook`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: \stsetbook (L526)]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (`\gdef\st@booktitle`)

**Cú pháp đầy đủ**
```latex
\stsetbook{<title>}
```

**Bảng Tham số & Tùy chọn**
| Tham số / Key | Bắt buộc | Kiểu & Đơn vị | Mặc định | Ràng buộc & Ý nghĩa chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| `{<title>}` | Có | `token list` (văn bản) | `Toán học THPT \textperiodcentered\ Chương trình 2025+` | Tên sách in hoa ở đầu trang bìa (`\sttitlepage`) và chân trang (`stewart`, `stopener`). |

**Ví dụ Sử dụng (Self-Contained)**
```latex
\stsetbook{Giải tích 12 \textperiodcentered\ Nâng cao}
```

---

### 5.2. Đánh số, Tham chiếu & Công tắc Chế độ (`M05`, `M06`)

#### `\stnumbering`, `\stthmsectionnumbers`, `\stthmplainnumbers`, `\stresetex`, `\stresethm`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L550-L579]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (`\gdef\st@numbering`, `\gdef\st@thmpolicy`, `\setcounter`)

**Cú pháp đầy đủ**
```latex
\stnumbering{section|chapter|continuous}
\stthmsectionnumbers
\stthmplainnumbers
\stresetex
\stresethm
```

**Mô tả & Hợp đồng Hành vi (Behavioral Contract)**
- `\stnumbering{<policy>}`: Đặt chính sách đánh số dùng chung cho `stex` (Ví dụ), `equation`, `stformula`, và `stthm` (nếu `stthm` chưa bị ghi đè riêng).
  - `section` (mặc định): Tiền tố là `\st@secnum.` (hoặc `\st@chapnum.` nếu chưa có bài); tự động đặt lại bộ đếm về 0 khi gọi `\stsection` hoặc `\stchapter`.
  - `chapter`: Tiền tố là `\st@chapnum.`; chỉ đặt lại bộ đếm khi gọi `\stchapter`.
  - `continuous`: Không tiền tố, không tự động đặt lại bộ đếm.
- `\stthmsectionnumbers` / `\stthmplainnumbers`: Ghi đè chính sách đánh số riêng cho `stthm` (`section` hoặc `continuous`).
- `\stresetex` / `\stresethm`: Đặt lại thủ công bộ đếm `stex` hoặc `stthm` về `0` (ảnh hưởng cục bộ hoặc toàn cục theo chuẩn `\setcounter` của LaTeX).

**Trường hợp Biên, Suy biến & Ngoại lệ**
- **Lỗi & Cảnh báo:** `\stnumbering` với giá trị khác `section`, `chapter`, `continuous` phát `\PackageError{stewartvn}{Unknown numbering policy #1}{Use section, chapter or continuous.}`.

**Ví dụ Sử dụng (Self-Contained)**
```latex
\stnumbering{chapter}
\stthmsectionnumbers
```

---

#### `\stqref`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: \stqref (L561)]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Reads Context`

**Cú pháp đầy đủ**
```latex
\stqref{<label>}
```
- **Chức năng cốt lõi:** Gọi `\hyperref[#1]{\nameref*{#1}}` để tạo liên kết bấm được hiển thị tên ngữ nghĩa (`\@currentlabelname`) của nhãn `<label>` (hỗ trợ `stchapter`, `stsection`, `stdefinition`, `sttheorem`, `stcorollary`, `stproperty`, `\stformula`, `stexample`, và các câu hỏi `stmcq`/`sttfq`/`stsaq`/`stessay` khi gắn `id=<label>`).

**Ví dụ Sử dụng (Self-Contained)**
```latex
Xem lại \stqref{thm:dondieu} hoặc \stqref{ex:cau1}.
```

---

#### `\stshowanswers`, `\sthideanswers`, `\stexfullon`, `\stexfulloff`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L590-L602]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (`\global\st@showanstrue/false`, `\global\st@exfulltrue/false`)

**Cú pháp đầy đủ**
```latex
\stshowanswers
\sthideanswers
\stexfullon
\stexfulloff
```
- `\stshowanswers` / `\sthideanswers`: Bật/tắt việc tô màu đáp án đúng trực tiếp trên đề bài (`\choices`, `\tfchoices`, ô OMR trong `stsaq`). Tự động bật khi chọn `mode=teacher`.
- `\stexfullon` / `\stexfulloff`: Bật/tắt chế độ cho thanh `\stexpart` và hộp câu hỏi (`stmcq`, `sttfq`, `stsaq`, `stessay`) mở rộng tràn sang cột lề ngoài (`\st@mpw`). Lưu ý: mỗi lần gọi `\stexercises` mới sẽ tự đặt lại `\global\st@exfullfalse` trừ khi truyền `[full]`.

**Ví dụ Sử dụng (Self-Contained)**
```latex
\stexfullon
\begin{stmcq}[mucdo=TH]
  Câu hỏi trải rộng qua cả cột lề ngoài...
  \choices{A}{\True B}{C}{D}
\end{stmcq}
\stexfulloff
```

---

#### `\sttoc` (và `\tableofcontents`)
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: \sttoc, \tableofcontents (L714-L742)]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (gọi `\clearpage`, xóa `\st@chapnum`/`\st@secnum`, xóa `markboth`, chuyển sang `\pagenumbering{roman}` nếu chưa ở `mainmatter`/`frontmatter`, thêm PDF bookmark `Mục lục`)

**Cú pháp đầy đủ**
```latex
\sttoc
\tableofcontents
```
- **Chức năng cốt lõi:** Xuất trang tiêu đề `Mục lục` (vạch màu `stCrimson` + `stSlate` tràn lề), hiển thị tối đa 3 cấp (`stchapter` — crimson in hoa, `stsec` — bài học, `stsub` — mục nhỏ/bài tập/dự án), dùng `\thispagestyle{stopener}`. `\tableofcontents` được định nghĩa lại thành `\sttoc`.

**Ví dụ Sử dụng (Self-Contained)**
```latex
\stfrontmatter
\sttoc
\stmainmatter
```

---

### 5.3. Cấu trúc Sách: Bìa, Chương, Bài & Mục (`M07`)

#### `\sttitlepage`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: \sttitlepage (L755-L818)]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (`\clearpage`, `\pagenumbering{roman}`, `\global\st@frontmattertrue`, `\thispagestyle{empty}`)

**Cú pháp đầy đủ**
```latex
\sttitlepage{<title>}{<subtitle>}{<author>}{<year>}
```

**Bảng Tham số & Tùy chọn**
| Tham số / Key | Bắt buộc | Kiểu & Đơn vị | Mặc định | Ràng buộc & Ý nghĩa chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| `{<title>}` | Có | `token list` | — | Tên sách chính (cỡ `38pt/42pt`, trắng trên nền `stCrimson` kèm đồ thị vector). |
| `{<subtitle>}` | Có | `token list` | — | Phụ đề dưới dải `stGold` (cỡ `15pt/20pt`, màu `stSlate`). |
| `{<author>}` | Có | `token list` | — | Tên tác giả dưới nhãn `TÁC GIẢ`. |
| `{<year>}` | Có | `token list` | — | Năm xuất bản / phiên bản ở dải chân bìa dưới cùng. |

**Ví dụ Sử dụng (Self-Contained)**
```latex
\sttitlepage{Đại số \& Giải tích 12}{Cơ bản và Nâng cao}{Nhóm Tác giả}{2026}
```

---

#### `\stfrontmatter`, `\stmainmatter`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L821-L830]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation`

**Cú pháp đầy đủ**
```latex
\stfrontmatter
\stmainmatter
```
- `\stfrontmatter`: Chuyển sang đánh số trang La Mã (`roman`), đặt `st@frontmattertrue`.
- `\stmainmatter`: Gọi `\clearpage`, đặt `st@mainmattertrue`; nếu đang ở chế độ `twoside` và trang tiếp theo là trang chẵn, tự động chèn một trang trắng trống (`\thispagestyle{empty}`) để trang 1 (`arabic`) luôn nằm ở trang lẻ bên phải (recto).

---

#### `\stchapter` (và các token `\stOpenerHeight`, `\stOpenerPanel`, `\stOpenerLeft`, `\stOpenPicW`, `\stOpenPicH`)
- **Phân loại:** `Command` + `Token / Constant`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: \stchapter (L862-L928)]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (ngắt trang, cập nhật `\st@chapnum`/`\st@chaptitle`, xóa `\st@secnum`/`\st@sectitle`, reset số theo chính sách `chapter`, tăng `stchapterid`, cập nhật `\leftmark` & TOC)

**Cú pháp đầy đủ**
```latex
\stchapter[<short-title>]{<num>}{<title>}{<application>}{<tikz-code>}
```

**Bảng Tham số & Tùy chọn**
| Tham số / Key | Bắt buộc | Kiểu & Đơn vị | Mặc định | Ràng buộc & Ý nghĩa chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| `[<short-title>]` | Không | `token list` | Giá trị `{<title>}` | Tiêu đề rút gọn chỉ dùng cho header chạy (`\leftmark`), không ảnh hưởng opener hay TOC. |
| `{<num>}` | Có | `token list` | — | Số chương (hiển thị cỡ `100pt/84pt` màu `stCrimson`). |
| `{<title>}` | Có | `token list` | — | Tên chương (cỡ `24pt/28pt` màu `stSlate`). |
| `{<application>}` | Có | `token list` | — | Đoạn văn mô tả `ỨNG DỤNG THỰC TẾ` dưới vạch `stGold`. |
| `{<tikz-code>}` | Có | `TikZ code` | — | Mã TikZ vẽ trong khung bên phải kích thước `\stOpenPicW` (`8.9cm`) $\times$ `\stOpenPicH` (`9.4cm`), **gốc tọa độ `(0,0)` tại tâm khung** ($x \in [-4.45, 4.45]$, $y \in [-4.7, 4.7]$), tự động `\clip`. |

**Trường hợp Biên, Suy biến & Ngoại lệ**
- **Hành vi biên:** Nếu `openright=true` và `twoside` đang bật, `\st@chapterclear` chèn trang trắng trống để chương mới luôn mở ở trang lẻ. Khối mở chương dùng `\thispagestyle{stopener}` (ẩn header trên).

**Ví dụ Sử dụng (Self-Contained)**
```latex
\stchapter[Đạo hàm]{1}{Ứng dụng đạo hàm để khảo sát hàm số}{Tìm cực trị lợi nhuận trong sản xuất.}{%
  \draw[stBlue,thick,domain=-3:3,samples=80] plot (\x,{0.25*\x*\x*\x - \x});
}
```

---

#### `\stsection`, `stobjectives`, `\stsubsection`
- **Phân loại:** `Command` (`\stsection`, `\stsubsection`) • `Environment` (`stobjectives`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L936-L995, L3190]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (`\stsection` cập nhật `\st@secnum`, `\st@sectitle`, reset số theo `section`, reset `stq=0` qua `\pretocmd` tại `L3190`, cập nhật `\rightmark` và TOC; `\stsubsection` thêm mục vào TOC cấp `stsub`)

**Cú pháp đầy đủ**
```latex
\stsection[<short-title>]{<num>}{<title>}
\begin{stobjectives}
  \item ...
\end{stobjectives}
\stsubsection{<title>}
```

**Bảng Tham số & Tùy chọn**
| Tham số / Key | Bắt buộc | Kiểu & Đơn vị | Mặc định | Ràng buộc & Ý nghĩa chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| `[<short-title>]` | Không | `token list` | Giá trị `{<title>}` | Tiêu đề rút gọn cho header trang lẻ (`\rightmark`). |
| `{<num>}` | Có | `token list` | — | Mã bài (hiển thị trong ô vuông `stCrimson` rộng `1.75cm`). |
| `{<title>}` | Có | `token list` | — | Tên bài học; được đo trước bằng `\st@keepsection` để giữ tiêu đề đi liền với ít nhất 5 dòng mở đầu (`\Needspace*`). |

**Ví dụ Sử dụng (Self-Contained)**
```latex
\stsection[Đơn điệu]{1.1}{Tính đơn điệu của hàm số}
\begin{stobjectives}
  \item Nắm vững định nghĩa hàm số đồng biến, nghịch biến.
  \item Vận dụng dấu của đạo hàm để lập bảng biến thiên.
\end{stobjectives}
\stsubsection{Định nghĩa và điều kiện cần}
```

---

### 5.4. Nội dung Lý thuyết (`M08`)

#### `stdefinition`, `sttheorem`, `stcorollary`, `stproperty`
- **Phân loại:** `Environment`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L1018-L1106]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (tăng `stanchor` và `\refstepcounter{stthm}` toàn cục; đặt `\@currentlabelname` cục bộ cho `\stqref`)

**Cú pháp đầy đủ**
```latex
\begin{stdefinition}[<title>] ... \end{stdefinition}
\begin{sttheorem}[<title>] ... \end{sttheorem}
\begin{stcorollary}[<title>] ... \end{stcorollary}
\begin{stproperty}[<title>] ... \end{stproperty}
```

**Mô tả & Hợp đồng Hành vi (Behavioral Contract)**
- Tất cả đều dùng chung bộ đếm `stthm`, có thể ngắt trang (`breakable`, `lines before break=3`), thiết lập `\stbodyfont\parindent=0pt\parskip=3pt plus 1pt`.
- `stdefinition`: Nền `stWarmBg`, viền `stGold` (`0.8pt`), gạch nhấn `stCrimson` trên góc trái.
- `sttheorem`: Nền `stCrimson!4!stWarmBg`, viền `stCrimson` (`0.8pt`), thanh dọc trái `3.5pt`, nhãn trắng trên nền `stCrimson`.
- `stcorollary` & `stproperty`: Nền `stBlue!4!white`, viền `stBlue!70` (`0.5pt`), thanh dọc trái `2.2pt`.

**Ví dụ Sử dụng (Self-Contained)**
```latex
\begin{stdefinition}[Hàm số đồng biến]\label{def:dongbien}
  Hàm số $y=f(x)$ gọi là đồng biến trên $K$ nếu $\forall x_1 < x_2 \in K \Rightarrow f(x_1) < f(x_2)$.
\end{stdefinition}
```

---

#### `\stformula`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: \stformula (L1112-L1136)]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (tăng `stanchor`, `\refstepcounter{equation}`, tùy chọn gắn `\label`)

**Cú pháp đầy đủ**
```latex
\stformula[<label>]{<num|auto>}{<math>}
```

**Bảng Tham số & Tùy chọn**
| Tham số / Key | Bắt buộc | Kiểu & Đơn vị | Mặc định | Ràng buộc & Ý nghĩa chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| `[<label>]` | Không | `string` | Rỗng | Nếu khác rỗng, tự động gọi `\label{<label>}` để tham chiếu bằng `\ref` hoặc `\stqref`. |
| `{<num\|auto>}` | Có | `string` hoặc `auto` | — | Nếu truyền `auto`, lấy số từ `\thestformula` (`\theequation`); nếu truyền chuỗi khác (VD `1.2`), hiển thị chuỗi đó làm số công thức `(<num>)`. |
| `{<math>}` | Có | `math tokens` | — | Nội dung công thức đặt trong `$\displaystyle ...$` (không ngắt trang, có `\Needspace*{4\baselineskip}`). |

**Ví dụ Sử dụng (Self-Contained)**
```latex
\stformula[eq:vi-phan]{auto}{\mathrm{d}y = f'(x)\,\mathrm{d}x}
```

---

#### `stproof`, `\stqedhere`
- **Phân loại:** `Environment` (`stproof`) • `Command` (`\stqedhere`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L1140-L1164]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (`\global\st@qedfalse/true`)

**Cú pháp đầy đủ**
```latex
\begin{stproof}[<title>]
  ...
\end{stproof}
```
- **Hợp đồng Hành vi:** Tạo khối chứng minh có vạch trái `stCrimson!50` (`0.9pt`), ngắt trang được (`breakable`), tự động chèn dấu kết thúc `stCrimson` $\blacksquare$ ở cuối dòng cuối. Nếu chứng minh kết thúc bằng công thức `align*`/`\[...\]`, đặt `\stqedhere` ở dòng cuối công thức để tránh dấu $\blacksquare$ bị đẩy xuống dòng trắng bên dưới.

---

#### `stdiscovery`
- **Phân loại:** `Environment`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: stdiscovery (L1176-L1197)]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation`

**Cú pháp đầy đủ**
```latex
\begin{stdiscovery}{<title>}
  ...
\end{stdiscovery}
```
- **Hợp đồng Hành vi:** Hộp hoạt động `KHÁM PHÁ` nền trắng, tiêu đề nền `stSlate` kèm biểu tượng kính lúp trong đĩa `stGold`. Lưu ý: hộp này **không bật `breakable`** (giữ nguyên khối), có `\Needspace*{5\baselineskip}` qua hook `M14`.

---

### 5.5. Ví dụ, Lời giải & Engine Đo thử (`M09`)

#### `stexample`
- **Phân loại:** `Environment`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: stexample (L1247-L1284)]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (tăng `stanchor`, `stex`; đặt `\global\st@solendedfalse`)

**Cú pháp đầy đủ**
```latex
\begin{stexample}[mucdo=<NB|TH|VD|VDC>, id=<label>]{<title>}
  ...
\end{stexample}
```

**Bảng Tham số & Tùy chọn**
| Tham số / Key | Bắt buộc | Kiểu & Đơn vị | Mặc định | Ràng buộc & Ý nghĩa chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| `mucdo` | Không | `enum`: `NB`, `TH`, `VD`, `VDC` | `VD` | Mức độ nhận thức (1–4 sao + màu `stNB`/`stTH`/`stVD`/`stVDC`). Sai giá trị báo `STV-CHOICE`. |
| `id` | Không | `string` | Rỗng | Nhãn `\label{<id>}` để tham chiếu bằng `\ref` hoặc `\stqref`. |
| `{<title>}` | Có | `token list` | — | Tên ví dụ (có thể truyền `{}` nếu không cần tiêu đề phụ). |

---

#### `stsolution`, `\stsolstep`, `\stconclusion`, `\stresult`
- **Phân loại:** `Environment` (`stsolution`) • `Command` (`\stsolstep`, `\stconclusion`, `\stresult`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L1295-L1320]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (`stsolution` đặt `\global\st@solendedtrue` để ngăn `stexample` vẽ trùng đường đóng)

**Cú pháp đầy đủ**
```latex
\begin{stsolution}
  \stsolstep{<step-title>}
  ...
  \stresult{<final-math-or-text>}{<conclusion-text>}
\end{stsolution}
```
- `stsolution`: Hộp `breakable`, bật `\allowdisplaybreaks[1]`, tự lặp tiêu đề `Lời giải tiếp` khi sang trang mới, kết thúc bằng đường kẻ `stBlue` có tam giác đen.
- `\stsolstep{<title>}`: In tiêu đề bước in đậm và cấm ngắt trang giữa tiêu đề bước với dòng đầu tiên của bước (`\par\nobreak`).
- `\stconclusion{<text>}`: In dòng `Kết luận: <text>` không tách rời khỏi dòng trước (`\par\nobreak`).
- `\stresult{<body >}{<conclusion>}`: Bọc phần tính toán cuối và `\stconclusion` trong một `tcolorbox` không ngắt trang để đảm bảo kết quả và kết luận luôn đi cùng nhau.

---

#### `\stexplain`, `\sttwocolsol`, `\stsetsolutionlayout`, `\stsettrialmode`, `\stfinalonly`, `\stmeasureas`, `\stregistertrialcount`, `\stregistertrialmacro`
- **Phân loại:** `Command` + `Key-Value Group` (`/stsol/*`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L1329-L1513]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local/Global Mutation` (engine đo thử lưu và phục hồi toàn bộ bộ đếm LaTeX `\cl@@ckpt`, vô hiệu hóa `\label`, `\write`, `\addcontentsline`, `\footnote`, và phục hồi các thanh ghi/macro đã đăng ký qua `\stregistertrial*`)

**Cú pháp đầy đủ**
```latex
\stexplain[layout=auto|columns|stacked, trial=true|false]{<math>}{<analysis>}
\sttwocolsol[<title>][layout=auto|columns|stacked, trial=true|false]{<working>}{<analysis>}
\stsetsolutionlayout{auto|columns|stacked}
\stsettrialmode{guarded|off}
\stfinalonly{<content>}
\stmeasureas{<trial-content>}{<final-content>}
\stregistertrialcount{<count-register>}
\stregistertrialmacro{<macro>}
```

**Bảng Tham số & Tùy chọn**
| Tham số / Key | Bắt buộc | Kiểu & Đơn vị | Mặc định | Ràng buộc & Ý nghĩa chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| `layout` | Không | `enum`: `auto`, `columns`, `stacked` | `auto` (hoặc giá trị từ `\stsetsolutionlayout`) | `auto`: đo thử để quyết định 2 cột hay xếp chồng. `columns`: ép 2 cột (không đo thử). `stacked`: ép xếp chồng (ngắt trang được, không đo thử). |
| `trial` | Không | `bool`: `true`, `false` | Theo `\stsettrialmode` (`true` khi `guarded`) | Ghi đè bật/tắt phép đo thử cho riêng lần gọi này. Nếu `trial=false` và `layout=auto`, tự động chọn `stacked`. |
| `[<title>]` (của `\sttwocolsol`) | Không | `token list` | `TƯ DUY` | Tiêu đề cột bên phải / khối phân tích. |

**Hành vi biên & Cơ chế Chuyển ngưỡng (`auto`)**
- Trong `\stexplain`: Chuyển sang `stacked` nếu bề rộng công thức $> 0.595\text{\linewidth} - 1.2\text{em}$ **hoặc** chiều cao cột tư duy $> 100\text{pt}$.
- Trong `\sttwocolsol`: Chuyển sang `stacked` nếu có dòng tràn lề (`\ifst@trialwide`), **hoặc** chiều cao bài làm $> 0.32\text{\textheight}$, **hoặc** chiều cao cột tư duy $> 112.5\text{pt}$.
- **Lỗi & Cảnh báo:** `\stsettrialmode` báo `Unknown trial mode #1` nếu truyền giá trị khác `guarded`/`off`.

---

#### `\stpractice`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: \stpractice (L1517-L1532)]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation`

**Cú pháp đầy đủ**
```latex
\stpractice{<problem-text>}{<answer-text>}
```
- **Chức năng cốt lõi:** Dựng hộp `LUYỆN TẬP` ngắt trang được (`breakable`), nền `stWarmBg`, viền trái `stGold` (`2.4pt`), kèm thẻ `ĐÁP SỐ` bo góc đặt sát lề phải ở cuối hộp.

---

### 5.6. Thành phần Hỗ trợ & Công cụ Trực quan (`M10`)

#### `\stmargin`, `\stmarginnote`, `\stmarginfig`, `\stMarginFigH`, `\stbiobox`, `\stwarningmargin`
- **Phân loại:** `Command` + `Token / Constant` (`\stMarginFigH`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L1545-L1613]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation` (gọi `\marginpar` dùng vai trò `\stsupportfont`, chiều rộng `3.8cm`)

**Cú pháp đầy đủ**
```latex
\stmargin[<title>]{<content>}
\stmarginnote{<title>}{<content>}
\stmarginfig{<tikz-code>}{<caption>}
\stbiobox{<name>}{<years>}{<contribution>}
\stwarningmargin{<warning-text>}
```

**Mô tả & Hợp đồng Hành vi (Behavioral Contract)**
- `\stmargin[t]{c}` và `\stmarginnote{t}{c}`: Ghi chú ở cột lề ngoài với vạch trên `stBlue` (`0.9pt`); tiêu đề in hoa giãn chữ màu `stBlue` (bỏ qua nếu rỗng).
- `\stmarginfig{tikz}{cap}`: Vẽ hình TikZ trong khung `3.8cm` $\times$ `\stMarginFigH` (mặc định `3.0cm`), **gốc tọa độ `(0,0)` tại tâm khung** ($x \in [-1.9, 1.9]\text{ cm}$, $y \in [-1.5, 1.5]\text{ cm}$), tự động `\clip`. Nếu `\stMarginFigH` không dương, báo `STV-DIMENSION` và hồi về `3cm`.
- `\stbiobox{ten}{nam}{donggop}`: Hộp tiểu sử nhà toán học nền `stWarmBg`, viền `stGold` (`0.9pt`).
- `\stwarningmargin{noi-dung}`: Ghi chú cảnh báo với tam giác dấu chấm than màu `stGold` và nhãn `CẢNH BÁO`.

**Trường hợp Biên:** Không đặt các lệnh `\marginpar` này bên trong `\immini`, `tcolorbox`, hoặc `\stexplain`/`\sttwocolsol`.

---

#### `stmodeling`, `\modelphase`
- **Phân loại:** `Environment` (`stmodeling`) • `Command` (`\modelphase`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L1616-L1667]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation` (định nghĩa màu `stModCol` và nhãn `\st@modlabel`)

**Cú pháp đầy đủ**
```latex
\begin{stmodeling}[linhvuc=Kinh tế|Vật lý|Sinh học|Kỹ thuật]{<title>}
  \modelphase{<num>}{<phase-title>}
  ...
\end{stmodeling}
```
- **Hợp đồng Hành vi:** Khung mô hình hóa `breakable`, thanh dọc trái `3.2pt` màu theo lĩnh vực (`Kinh tế` mặc định $\to$ `stFieldKT`; `Vật lý` $\to$ `stFieldVL`; `Sinh học` $\to$ `stFieldSH`; `Kỹ thuật` $\to$ `stFieldKY`). Sai giá trị `linhvuc` báo `STV-CHOICE` và hồi về `Kinh tế`.

---

#### `stproject`, `\stprojfig`, `\stProjFigH`, `stprojq`
- **Phân loại:** `Environment` (`stproject`, `stprojq`) • `Command` (`\stprojfig`) • `Token / Constant` (`\stProjFigH`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L1671-L1712]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (`stproject` thêm mục vào TOC cấp `stsub`)

**Cú pháp đầy đủ**
```latex
\begin{stproject}[<tag>]{<title>}
  \stprojfig[<height>]{<tikz-code>}{<caption>}
  \begin{stprojq}
    \item ...
  \end{stprojq}
\end{stproject}
```
- `[<tag>]` mặc định `DỰ ÁN ỨNG DỤNG`. `\stprojfig` mặc định cao `\stProjFigH` (`4.6cm`), gốc `(0,0)` tại tâm khung rộng `\linewidth`, báo `STV-DIMENSION` nếu chiều cao $\le 0\text{pt}$.

---

#### `\stbbt`, `\stbbtquad`, `\stbbtcubic`, `\stbbtquartic`
- **Phân loại:** `Command` + `Key-Value Group` (`/stbbt/*`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L1726-L1863]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (lưu mảng cột tạm bằng `\gdef`/`\xdef` trong `\st@bbtparse`, vẽ TikZ trong group cục bộ)

**Cú pháp đầy đủ**
```latex
\stbbt*[colw=1.7, lw=1.15, xlabel={$x$}, dlabel={$y'$}, flabel={$y$}]{<x-list>}{<sign-list>}{<y-list>}
\stbbtquad*[a=+|- , ...]{<x0>}{<y0>}
\stbbtcubic*[a=+|- , ...]{<x1>}{<x2>}{<y1>}{<y2>}
\stbbtquartic*[a=+|- , ...]{<x1>}{<x2>}{<x3>}{<y1>}{<y2>}{<y3>}
```

**Bảng Tham số & Tùy chọn**
| Tham số / Key | Bắt buộc | Kiểu & Đơn vị | Mặc định | Ràng buộc & Ý nghĩa chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| `*` | Không | Cờ (Flag) | Tắt | Có `*`: căn giữa theo dòng với khoảng đệm trên/dưới `0.7\baselineskip`. Không `*`: xuất hộp nội tuyến. |
| `colw` | Không | `positive` (cm) | `1.7` | Khoảng cách ngang giữa hai cột $x$. |
| `lw` | Không | `positive` (cm) | `1.15` | Độ rộng cột nhãn trái ($x, y', y$). |
| `xlabel`, `dlabel`, `flabel` | Không | `token list` | `$x$`, `$y'$`, `$y$` | Nhãn 3 hàng bên trái. |
| `a` *(chỉ lệnh tắt)* | Không | `enum`: `+`, `-` | `+` | Dấu hệ số bậc cao nhất của hàm bậc 2, 3, 4. |
| `{<x-list>}`, `{<sign-list>}`, `{<y-list>}` | Có (`\stbbt`) | `clist` | — | Với $n \ge 2$ mốc `x-list`, phải có đúng $n-1$ dấu `+`/`-` ở `sign-list` và $n$ giá trị ở `y-list`. |

**Lỗi & Cảnh báo:** `STV-BBT-LIST` (sai số lượng phần tử), `STV-BBT-SIGN` (dấu khác `+`/`-`), `STV-POSITIVE` (`colw`/`lw` $\le 0$), `STV-CHOICE` (`a` khác `+`/`-`).

---

#### `\immini`
- **Phân loại:** `Command` + `Key-Value Group` (`/stimm/*`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: \immini (L1876-L1943)]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation`

**Cú pháp đầy đủ**
```latex
\immini[ratio=0, align=auto|t|c|b, gap=0.035]{<text>}{<figure>}
```

**Bảng Tham số & Tùy chọn**
| Tham số / Key | Bắt buộc | Kiểu & Đơn vị | Mặc định | Ràng buộc & Ý nghĩa chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| `ratio` | Không | `nonnegative` | `0` | Tỷ lệ bề rộng hình trên `\linewidth`. `0`: giữ nguyên rộng tự nhiên (co tối đa `0.55\linewidth`). |
| `gap` | Không | `nonnegative` | `0.035` | Khoảng hở giữa chữ và hình (tỷ lệ `\linewidth`). Yêu cầu `ratio + gap < 1`. |
| `align` | Không | `enum`: `auto`, `t`, `c`, `b` | `auto` | `auto`: nếu hình cao hơn chữ $\to$ căn giữa chữ (`c`); ngược lại $\to$ căn đỉnh (`t`). |

**Lỗi & Cảnh báo:** `STV-NUMBER`, `STV-NONNEGATIVE`, `STV-CHOICE`, `STV-RATIO` (khi `ratio + gap >= 1` hoặc bề rộng chữ còn lại $\le 0\text{pt}$).

---

#### `stgraph`
- **Phân loại:** `Environment` + `Key-Value Group` (`/stg/*`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: stgraph (L1950-L1995)]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation`

**Cú pháp đầy đủ**
```latex
\begin{stgraph}[xmin=-3, xmax=3, ymin=-3, ymax=3, unit=0.6, ticks=true|false]
  % Mã TikZ vẽ đồ thị trên hệ trục đã dựng
\end{stgraph}
```
- **Hợp đồng Hành vi:** Dựng lưới `step=1`, trục $Ox$, $Oy$ có mũi tên, gốc $O$, vạch chia số nguyên (khi `ticks=true`).
- **Lỗi & Cảnh báo:** `STV-NUMBER`, `STV-POSITIVE` (`unit <= 0`), `STV-CHOICE` (`ticks`), `STV-RANGE` (`xmin >= xmax` hoặc `ymin >= ymax`), `STV-TICKS` (khi `ticks=true` nhưng có cận không phải số nguyên).

---

#### `ststrategy`, `\ststep`
- **Phân loại:** `Environment` (`ststrategy`) • `Local Command` (`\ststep`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L2007-L2076]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (gán `\global\st@nstp` và `\st@sp@<n>` khi thu thập các bước)

**Cú pháp đầy đủ**
```latex
\begin{ststrategy}{<title>}
  % (Tùy chọn) đoạn mở đầu trước các bước
  \ststep{1}{<step-name>}{<step-body>}
  \ststep{2}{<step-name>}{<step-body>}
\end{ststrategy}
```
- **Hợp đồng Hành vi:** Thu thập toàn bộ `\ststep` trước khi vẽ để bước cuối không có mũi tên đi xuống; hộp chiến lược có thể ngắt trang (`breakable`). `\ststep` chỉ được định nghĩa cục bộ bên trong `ststrategy`.

---

#### `stpitfall`, `\stcompare`, `\stwhy`
- **Phân loại:** `Environment` (`stpitfall`) • `Command` (`\stcompare`, `\stwhy`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L2113-L2149]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation`

**Cú pháp đầy đủ**
```latex
\begin{stpitfall}{<title>}
  \stcompare{<wrong-understanding>}{<right-understanding>}
  \stwhy{<explanation>}
\end{stpitfall}
```
- **Hợp đồng Hành vi:** Hộp `SAI LẦM THƯỜNG GẶP` (`breakable`) tự động chèn hàng tiêu đề 2 cột `CÁCH HIỂU SAI` / `CÁCH HIỂU ĐÚNG`. `\stcompare` có thể lặp lại nhiều lần; `\stwhy` tùy chọn.

---

#### `sttip`, `\sttipitem`, `\sttipcasio`, `\stkey`
- **Phân loại:** `Environment` (`sttip`) • `Command` (`\sttipitem`, `\sttipcasio`, `\stkey`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L2162-L2207]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation`

**Cú pháp đầy đủ**
```latex
\begin{sttip}{<title>}
  \sttipitem{<condition>}{<display-math-formula>}
  \sttipcasio{\stkey{MODE}\stkey{2}}{<note>}
\end{sttip}
```
- **Hợp đồng Hành vi:** Hộp `MẸO GIẢI NHANH · TRẮC NGHIỆM / CASIO` (`breakable`). `\sttipitem` tự bọc đối số 2 trong `$\displaystyle ...$`. `\stkey{<k>}` vẽ nút phím bấm bo góc.

---

### 5.7. Bài tập & Các Dạng Câu hỏi (`M11`)

#### `\stexercises`, `\stexpart`
- **Phân loại:** `Command` + `Key-Value Group` (`/stexb/*`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L2234-L2309]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (`\stexercises` reset `\global\st@exfullfalse` trừ khi có `[full]`, reset `stq=0`, tăng `st@setid` & `st@partserial`, lưu ngữ cảnh chương/bài vào kho `M12`, thêm mục TOC cấp `stsub`; `\stexpart` đặt `\st@parttitle`, tăng `st@partserial`, reset `stq=0`, thêm PDF bookmark)

**Cú pháp đầy đủ**
```latex
\stexercises[full]{<label-or-number>}
\stexpart{<part-tag>}{<part-title>}{<description>}
```
- **Lưu ý:** Trong `\stexercises`, đối số thứ hai `{<label-or-number>}` hiển thị ở ô trái banner (`BÀI TẬP <label>`) và dùng làm tên nhóm trong `\stprintsolutions`. Trong `\stexpart`, cả 3 đối số đều bắt buộc.

---

#### `stmcq`, `\choices`, `\True`
- **Phân loại:** `Environment` (`stmcq`) • `Command` (`\choices`, `\True`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L2224, L2400-L2488]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (tăng `st@sid`, `stq`; ghi `st@ans@<id>` vào kho `M12`)

**Cú pháp đầy đủ**
```latex
\begin{stmcq}[mucdo=<NB|TH|VD|VDC>, id=<label>]
  <Nội dung câu hỏi>
  \choices{<A>}{<B>}{<C>}{<D>}
  \loigiai{<Lời giải>} % tùy chọn
\end{stmcq}
```
- **Hợp đồng Hành vi:**
  - `\choices` nhận đúng 4 phương án; dùng `\True` đứng đầu phương án đúng (ví dụ `\True $x=1$`).
  - Tự động đo bề rộng tự nhiên của phương án dài nhất (khi `trial` bật) để dàn thành **4 cột**, **2 cột**, hoặc **1 cột** vừa khít `\linewidth`.
  - Ở `mode=student`, chip A/B/C/D viền `stBlue`; ở `mode=teacher`, chip đúng được khoanh đỏ `stMark`; khi bật `\stshowanswers` không ở `teacher`, chip đúng tô xanh `stNB`.
- **Lỗi & Cảnh báo:** `STV-EMPTY` (phương án rỗng hoặc chỉ có `\True`), `STV-MCQ-TRUE` (số lượng `\True` $\ne 1$), `STV-MCQ-DUPLICATE` (gọi `\choices` > 1 lần), `STV-MCQ-MISSING` (thiếu `\choices`).

---

#### `sttfq`, `\tfchoices`
- **Phân loại:** `Environment` (`sttfq`) • `Command` (`\tfchoices`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L2494-L2546]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (ghi `st@tf@<id>@a..d` vào kho `M12`)

**Cú pháp đầy đủ**
```latex
\begin{sttfq}[mucdo=<NB|TH|VD|VDC>, id=<label>]
  <Đoạn dẫn câu hỏi>
  \tfchoices{<ý a>}{<ý b>}{<ý c>}{<ý d>}
  \loigiai{<Lời giải>}
\end{sttfq}
```
- **Hợp đồng Hành vi:** Dựng bảng Đúng/Sai 4 ý `a)`–`d)` không ngắt trang ở giữa bảng; ý nào chứa `\True` được ghi nhận là Đúng (`1`), ngược lại là Sai (`0`).
- **Lỗi & Cảnh báo:** `STV-EMPTY`, `STV-TF-DUPLICATE`, `STV-TF-MISSING`.

---

#### `stsaq`
- **Phân loại:** `Environment`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: stsaq (L2596-L2598)]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (ghi `st@ans@<id>` vào kho `M12`)

**Cú pháp đầy đủ**
```latex
\begin{stsaq}[mucdo=<NB|TH|VD|VDC>, id=<label>]{<answer>}
  <Nội dung câu hỏi>
  \loigiai{<Lời giải>}
\end{stsaq}
```
- **Ràng buộc `{<answer>}`:** Bắt buộc tối đa **4 ký tự**, khớp `\A-?\d+(?:,\d+)?\Z` (dùng dấu phẩy `,` cho thập phân, dấu `-` ở đầu nếu âm; **không** dùng dấu chấm `.` hoặc lệnh toán `$...$`). Vẽ phiếu `ĐÁP SỐ:` gồm 4 ô OMR ở góc phải cuối câu.
- **Lỗi & Cảnh báo:** `STV-SAQ-LENGTH` (> 4 ký tự), `STV-SAQ-FORMAT` (sai định dạng).

---

#### `stessay`, `\sticon`, `\sticonlegend`
- **Phân loại:** `Environment` (`stessay`) • `Command` (`\sticon`, `\sticonlegend`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L2635-L2662]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (ghi `st@pt@<id>` vào kho `M12`)

**Cú pháp đầy đủ**
```latex
\begin{stessay}[mucdo=<NB|TH|VD|VDC>, id=<label>, diem=<score>, icon=<cas|graph|real>]
  <Nội dung câu tự luận>
  \loigiai{<Lời giải>}
\end{stessay}
\sticon[<scale>]{cas|graph|real}
\sticonlegend
```
- **Tham số riêng `stessay`:** `diem` (`nonnegative`, mặc định `1.0`), `icon` (`enum`: `cas`, `graph`, `real` hoặc rỗng). Icon sẽ treo ra lề trái của nhãn câu.
- **Tham số `\sticon`:** `[<scale>]` (`positive`, mặc định `0.55`), `{<name>}` (`cas|graph|real`). `\sticonlegend` in dòng chú giải 3 icon chuẩn.
- **Lỗi & Cảnh báo:** `STV-NONNEGATIVE` (`diem < 0`), `STV-POSITIVE` (`scale <= 0`), `STV-CHOICE` (`icon` sai).

---

### 5.8. Kho Đáp án & Xuất Lời giải (`M12`)

#### `\loigiai`, `\stprintsolutions`, `\stdung`, `\stsai`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L2708, L2804-L2805, L3020-L3036]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (`\loigiai` lưu token chưa khai triển vào `\st@sol@<id>`; `\stprintsolutions` cập nhật `\global\st@pfirst=\numexpr\st@sid+1\relax`)

**Cú pháp đầy đủ**
```latex
\loigiai{<solution-tokens>}
\stprintsolutions[<section-title>]
\stdung
\stsai
```
- **`\loigiai`:** Dùng `\unexpanded` nên chứa được `align`, `tikzpicture`, `\stbbt`, ký tự `#`... Đặt bên trong `stmcq`, `sttfq`, `stsaq`, hoặc `stessay`.
- **`\stprintsolutions[<title>]`:** Mặc định `<title>` = `Đáp án \& Lời giải chi tiết`. Tự gọi `\clearpage` và `\stsection{ĐA}{<title>}`. In tất cả các câu hỏi từ `\st@pfirst` đến `\st@sid` hiện tại:
  - **Khối 1 (`Bảng đáp án tra cứu nhanh`):** Thẻ MCQ (5 cột), thẻ Đúng/Sai (2 cột), thẻ SAQ (3 cột) có liên kết hyperref 2 chiều tới lời giải.
  - **Khối 2 (`Hướng dẫn giải chi tiết`):** Ẩn nếu bật `mode=keyonly`. Mỗi câu hiển thị ngữ cảnh nguồn (`Chương ... · Bài tập ...`), đáp án tóm tắt, link `↑ đề: tr. N`, và nội dung `\loigiai` (hoặc *"Chưa có lời giải chi tiết."* nếu không có `\loigiai`).
  - Có thể gọi nhiều lần trong một sách (ví dụ cuối mỗi chương hoặc cuối sách): mỗi lần chỉ in các câu mới phát sinh kể từ lần gọi trước.
- **`\stdung` / `\stsai`:** In chữ **Đúng.** (`stOK`) / **Sai.** (`stNO`) trong lời giải câu Đúng/Sai.

---

### 5.9. Tổng kết Chương & Bảng Tra cứu Nhanh (`M13`)

#### `stchapterreview`, `\stconcept`, `\stcformula`, `\stmindmap`, `\stmmitem`
- **Phân loại:** `Environment` (`stchapterreview`) • `Command` (`\stconcept`, `\stcformula`, `\stmindmap`, `\stmmitem`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L3050-L3114]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (`stchapterreview` gọi `\clearpage\stsection{TK}{Tổng kết chương}`)

**Cú pháp đầy đủ**
```latex
\begin{stchapterreview}[<intro-text>]
  \stconcept{<concept-or-question>}{<answer>}
  \stcformula{<formula-name>}{<display-math>}
  \stmindmap{<center>}{<T1>}{<N1>}{<T2>}{<N2>}{<T3>}{<N3>}{<T4>}{<N4>}
\end{stchapterreview}
```
- **Hợp đồng Hành vi:** `stchapterreview` tự mở `KHỐI 1 · TỰ KIỂM TRA`; `\stmindmap` tự mở `KHỐI 2 · HỆ THỐNG HÓA KIẾN THỨC` với sơ đồ 4 nhánh (dùng `\stmmitem{...}` cho từng gạch đầu dòng trong `<N1>`–`<N4>`).

---

#### `\stcurmode`, `\stcurtheme`, `\stcmd`, `\starg`, `\stopt`, `\stcsgroup`, `\stcsrow`, `\stswatch`, `\stcstheme`, `stcsbox`
- **Phân loại:** `Command` + `Environment` (`stcsbox`)
- **Neo nguồn & Truy vết:** `[Source: stewartvn.sty :: L3124-L3173]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `\stcurmode`, `\stcurtheme` (`Expandable` — mở rộng thành chuỗi `mode`/`theme`); các lệnh trình bày (`Protected/Robust` • `Local Mutation`)

**Cú pháp đầy đủ**
```latex
\stcurmode
\stcurtheme
\stcmd{<cmd-name>}
\starg{<arg-name>}
\stopt{<opt-list>}
\stcsgroup{<tag>}{<group-title>}
\stcsrow{<syntax>}{<description>}
\stswatch{<color-model>}{<color-value>}
\stcstheme{<theme-name>}{<swatches>}
\begin{stcsbox}{<title>} ... \end{stcsbox}
```
- **Chức năng cốt lõi:** Bộ công cụ trình bày trang tra cứu nhanh (cheat sheet) cho tài liệu hướng dẫn. `\stopt` tự động chèn `\allowbreak` sau dấu `,` và `|` để ngắt dòng gọn trong cột hẹp.

---

## PHẦN 6: KỊCH BẢN PHỐI HỢP THỰC CHIẾN (COMPOSITIONAL WORKFLOW RECIPES)

### 6.1. Kịch bản Chuẩn (Production Workflow — Sách In Hai Mặt & Bài tập 4 Dạng)
Kịch bản phối hợp: cấu hình in hai mặt (`twoside,openright`), hộp lý thuyết, chiến lược giải, ví dụ có lời giải hai cột thích ứng, hình vẽ đồ thị/bảng biến thiên cạnh văn bản, ghi chú lề, và bộ bài tập đầy đủ 4 dạng + tổng kết chương.

```latex
\documentclass[11pt,a4paper]{article}
\usepackage[marginfix,twoside,openright,inner=2.0cm,outer=5.2cm,bindingoffset=4mm,
            mode=student,theme=cambridge]{stewartvn}

\stsetbook{Giải tích 12 \textperiodcentered\ Tập 1}
\stnumbering{chapter}

\begin{document}
\stfrontmatter
\sttoc
\stmainmatter

\stchapter[Cực trị]{1}{Ứng dụng đạo hàm}{Tối ưu hóa chi phí sản xuất.}{%
  \draw[stBlue,thick,domain=-2.5:2.5,samples=80] plot (\x,{0.4*\x*\x*\x - 1.5*\x});
}

\stsection[Cực trị hàm số]{1.2}{Cực đại và cực tiểu}
\begin{stobjectives}
  \item Nhận biết điểm cực trị từ bảng biến thiên và đồ thị.
  \item Áp dụng quy tắc 1 và quy tắc 2 để tìm cực trị.
\end{stobjectives}

\begin{ststrategy}{Quy trình tìm cực trị bằng Quy tắc 1}
  \ststep{1}{Tìm tập xác định và đạo hàm}{Tính $f'(x)$ và tìm các điểm tới hạn.}
  \ststep{2}{Lập bảng biến thiên}{Xét dấu $f'(x)$ qua các điểm tới hạn.}
  \ststep{3}{Kết luận}{Đọc các điểm cực đại, cực tiểu từ sự đổi dấu của $f'(x)$.}
\end{ststrategy}

\begin{stexample}[mucdo=VD,id=ex:cuctri]{Tìm cực trị hàm bậc bốn trùng phương}
  \stmarginnote{Lưu ý}{Hàm bậc bốn trùng phương $ax^4+bx^2+c$ có 3 cực trị khi $ab < 0$.}
  Tìm các điểm cực trị của hàm số $y = x^4 - 2x^2 + 3$.
  \begin{stsolution}
    \sttwocolsol[CHIẾN LƯỢC]{%
      Ta có $y' = 4x^3 - 4x = 4x(x^2-1)$.\\
      $y' = 0 \Leftrightarrow x \in \{-1; 0; 1\}$.
    }{%
      Tính đạo hàm và giải $y'=0$ để xác định đủ 3 điểm tới hạn.
    }
    \stbbtquartic*{-1}{0}{1}{$2$}{$3$}{$2$}
    \stresult{Từ bảng biến thiên, $y_{\text{CT}} = 2$ tại $x=\pm 1$; $y_{\text{CĐ}} = 3$ tại $x=0$.}
             {Hàm số có hai điểm cực tiểu và một điểm cực đại.}
  \end{stsolution}
\end{stexample}

\stexercises[full]{1.2}
\stexpart{PHẦN II}{Trắc nghiệm đúng sai}{Chọn Đúng hoặc Sai cho mỗi ý a, b, c, d.}
\begin{sttfq}[mucdo=TH,id=q:tf1]
  Cho hàm số $y = x^3 - 3x + 1$.
  \tfchoices{\True $y' = 3x^2 - 3$.}
            {Hàm số đồng biến trên $\mathbb{R}$.}
            {\True Điểm cực đại là $x = -1$.}
            {Giá trị cực tiểu bằng $1$.}
  \loigiai{a) \stdung\ b) \stsai\ c) \stdung\ d) \stsai\ (giá trị cực tiểu là $-1$).}
\end{sttfq}

\stexpart{PHẦN III}{Trả lời ngắn}{Điền kết quả tối đa 4 ký tự.}
\begin{stsaq}[mucdo=VD]{-1,5}
  Tìm giá trị nhỏ nhất của $y = x + \frac{1}{x} - \frac{7}{2}$ trên $[1;2]$.
  \loigiai{Giá trị nhỏ nhất đạt tại $x=1$, bằng $-1,5$.}
\end{stsaq}

\stexpart{PHẦN IV}{Tự luận}{Trình bày chi tiết.}
\begin{stessay}[mucdo=VDC,diem=1.5,icon=graph]
  Vẽ đồ thị hàm số $y = x^3 - 3x$ trên hệ trục tọa độ.
  \loigiai{%
    \immini[ratio=0.42,align=c]{Bảng giá trị đi qua $(-1;2)$, $(0;0)$, $(1;-2)$.}{%
      \begin{stgraph}[xmin=-2,xmax=2,ymin=-2,ymax=2,unit=0.65]
        \draw[stCrimson,thick,domain=-1.8:1.8,samples=60] plot (\x,{\x*\x*\x - 3*\x});
      \end{stgraph}
    }
  }
\end{stessay}

\begin{stchapterreview}
  \stconcept{Điểm cực trị}{Điểm mà $f'(x)$ đổi dấu khi đi qua.}
  \stcformula{Điều kiện cần}{f'(x_0) = 0}
  \stmindmap{Cực trị}{Quy tắc 1}{\stmmitem{Xét dấu $f'(x)$}}{Quy tắc 2}{\stmmitem{Xét $f''(x_0)$}}{Bậc 3}{\stmmitem{$\Delta_{y'} > 0$}}{Bậc 4}{\stmmitem{$ab < 0$}}
\end{stchapterreview}

\stprintsolutions[Đáp án \& Lời giải Chương 1]
\end{document}
```

### 6.2. Kịch bản Nâng cao (Customization, Edge-Case & Guarded Trial Protocol)
Kịch bản minh họa: ghi đè token màu/kích thước cục bộ, xử lý lời giải có công thức dài bằng `layout=stacked` để ngắt trang tự nhiên, và sử dụng giao thức `\stfinalonly` / `\stmeasureas` / `\stregistertrialcount` khi bên trong `\sttwocolsol` có macro tự tăng bộ đếm toàn cục.

```latex
\documentclass[11pt,a4paper]{article}
\usepackage[marginfix,mode=teacher,theme=oxford]{stewartvn}

% Ghi đè an toàn kích thước hình lề & vai trò chữ phụ trợ
\renewcommand*{\stMarginFigH}{2.6cm}
\stsetsupportfont{9.5}{12.5}

% Bộ đếm tùy biến có cập nhật toàn cục cần bảo vệ khi đo thử
\newcount\mycustomstep
\stregistertrialcount{\mycustomstep}

\begin{document}
\stmainmatter
\stsection{2.1}{Tích phân từng phần}

\begin{stexample}[mucdo=VDC]{Biến đổi tích phân nhiều bước}
  Tính $I = \int_0^1 x e^x \,\mathrm{d}x$.
  \begin{stsolution}
    % Khi có phép đo thử auto, \stmeasureas bảo vệ tác dụng phụ toàn cục
    \sttwocolsol[PHÂN TÍCH]{%
      \stfinalonly{\global\advance\mycustomstep by 1}%
      \stmeasureas{Đặt $u = x$, $\mathrm{d}v = e^x\,\mathrm{d}x$.}%
                  {Bước \the\mycustomstep: Đặt $u = x$, $\mathrm{d}v = e^x\,\mathrm{d}x$.}%
      Khi đó $\mathrm{d}u = \mathrm{d}x$, $v = e^x$.
    }{%
      Chọn $u$ là đa thức để hạ bậc sau khi lấy vi phân.
    }

    % Ép stacked khi biểu thức dài cần ngắt trang tự nhiên
    \stexplain[layout=stacked]{%
      I = \Bigl[ x e^x \Bigr]_0^1 - \int_0^1 e^x \,\mathrm{d}x = e - (e - 1) = 1
    }{%
      Áp dụng công thức $\int u\,\mathrm{d}v = uv - \int v\,\mathrm{d}u$ và thế cận.
    }
  \end{stsolution}
\end{stexample}
\end{document}
```

---

## PHẦN 7: HƯỚNG DẪN TÙY BIẾN AN TOÀN, HOOKS & RANH GIỚI NỘI BỘ

### 7.1. Hướng dẫn Mở rộng & Tùy biến An toàn (Không sửa `stewartvn.sty`)
1. **Ghi đè bảng màu chủ đề:** Dùng `\colorlet{stCrimson}{...}` hoặc `\definecolor{stBlue}{RGB}{...}` **sau** `\usepackage{stewartvn}` (hoặc trong `{ ... }` để chỉ đổi màu cục bộ). Không đổi tên token để giữ nguyên tính tương thích của mọi hộp/nhãn.
2. **Ghi đè kích thước mở chương & hình:** Dùng `\renewcommand*{\stOpenerHeight}{...}`, `\renewcommand*{\stOpenPicW}{...}`, `\renewcommand*{\stOpenPicH}{...}`, `\renewcommand*{\stMarginFigH}{...}`, `\renewcommand*{\stProjFigH}{...}`.
3. **Gắn Hook an toàn:** Có thể dùng `\AddToHook{env/stexample/begin}{...}` hoặc `\AddToHook{cmd/stsection/after}{...}` của LaTeX2e. Tránh sửa các hook phông chữ tại `M14` (`cmd/fontsize/before`, `cmd/*family/after`).
4. **Bảo vệ macro tùy biến trong phép đo thử:** Nếu viết macro riêng có cập nhật `\global` hoặc ghi tệp phụ trợ và dùng bên trong `\stexplain` / `\sttwocolsol`, hãy bọc phần tác dụng phụ trong `\stfinalonly{...}` hoặc đăng ký qua `\stregistertrialcount` / `\stregistertrialmacro`.

### 7.2. Ranh giới Internal Namespace (Do-Not-Touch)
Người dùng và nhà phát triển tích hợp **tuyệt đối không** định nghĩa lại, gọi trực tiếp, hoặc đặt trùng tên với các vùng bảo lưu sau `[Source: stewartvn.sty :: M01–M14]`:
- **Tiền tố lệnh & biến nội bộ:** `\st@*` (như `\st@mode`, `\st@theme`, `\st@fw`, `\st@mpw`, `\st@qrun`, `\st@recinit`, `\st@storesol`, `\st@doset`, `\st@forsets`, `\st@trial*`, `\st@check*`, `\st@inputerror`), và biến `expl3` `\l__st_*` (`\l__st_input_valid_bool`, `\l__st_input_tl`, `\l__st_xlabels_clist`...).
- **Kho dữ liệu câu hỏi (`M12`):** Các macro động `\st@typ@<id>`, `\st@set@<id>`, `\st@num@<id>`, `\st@ans@<id>`, `\st@pt@<id>`, `\st@sol@<id>`, `\st@tf@<id>@<a|b|c|d>`, `\st@part@<id>`, `\st@partgroup@<id>`, `\st@context@<id>`, `\st@settl@<setid>`, `\st@setchap@<setid>`, `\st@sf@<setid>`, `\st@sl@<setid>`.
- **Thanh ghi đếm & hộp bảo lưu:** `\st@sid`, `\st@partserial`, `\st@setid`, `\st@pfirst`, `\st@lc`, `\st@col`, `\st@nstp`, `\st@ci`, `\st@correctcount`, `\st@runend`, `\st@headingmeasure`, `\st@workmeasure`, `\st@thoughtmeasure`, `\st@formulameasure`, `\st@scanline`, `\st@naturalwidth`, `\st@imbl`, `\st@imbr`, `\st@imbt`.
- **Tên khóa `pgfkeys` nội bộ:** `/stprint/*`, `/stex/*`, `/stsol/*`, `/stmod/*`, `/stbbt/*`, `/stimm/*`, `/stg/*`, `/stexb/*`.
- **Tên `tcolorbox` style & `tikz` style nội bộ:** `st solution flow`, `stcmp`, `st chip`, `stbbt node`, `stbbt ext`.

---

## PHẦN 8: DANH MỤC CHẨN ĐOÁN, MÃ LỖI & XỬ LÝ SỰ CỐ (DIAGNOSTICS)

Bảng tổng hợp **100%** thông báo lỗi và cảnh báo phát ra từ `stewartvn.sty`:

| Thông báo / Mã lỗi | Mức độ | File & Vị trí kích hoạt | Nguyên nhân gốc | Cách khắc phục |
| :--- | :---: | :--- | :--- | :--- |
| `STV-MODE: Invalid option '...'` | `Error` | `stewartvn.sty:L84` | Tùy chọn `mode=` không thuộc `student`, `teacher`, `keyonly`. | Dùng đúng `mode=student`, `mode=teacher`, hoặc `mode=keyonly`. |
| `STV-THEME: Invalid option '...'` | `Error` | `stewartvn.sty:L86` | Tùy chọn `theme=` không thuộc `stewart`, `cambridge`, `oxford`, `monochrome`. | Chọn một trong 4 theme hợp lệ. |
| `Unknown option '...'` | `Warning` | `stewartvn.sty:L87` | Truyền tùy chọn gói không tồn tại trong `stewartvn`. | Kiểm tra chính tả tùy chọn ở `\usepackage[...]{stewartvn}`. |
| `STV-CHOICE: Invalid <key>: <val>` | `Error` | `stewartvn.sty:L147` | Giá trị enum ngoài danh sách cho phép (`mucdo`, `linhvuc`, `stbbt/a`, `immini/align`, `stgraph/ticks`, `stessay/icon`, `sticon/name`). | Sửa về đúng giá trị trong bảng tham số của lệnh tương ứng. |
| `STV-NUMBER: Invalid number for <key>: <val>` | `Error` | `stewartvn.sty:L160` | Tham số số chứa đơn vị, chữ cái hoặc ký tự không hợp lệ. | Nhập số thập phân hữu hạn không kèm đơn vị (VD: `0.6`, `-3`). |
| `STV-POSITIVE: <key> must be greater than zero` | `Error` | `stewartvn.sty:L170` | Tham số dương (`colw`, `lw`, `unit`, `sticon/scale`, cỡ chữ/dãn dòng) $\le 0$. | Nhập số thực dương `> 0`. |
| `STV-NONNEGATIVE: <key> must not be negative` | `Error` | `stewartvn.sty:L180` | Tham số không âm (`ratio`, `gap`, `diem`) $< 0$. | Nhập số $\ge 0$. |
| `STV-DIMENSION: Invalid dimension / must be positive / must not be negative` | `Error` | `stewartvn.sty:L201, L211, L221` | Tham số chiều dài (`inner`, `outer`, `bindingoffset`, `\stMarginFigH`, `stprojfig/height`) thiếu đơn vị hoặc sai dấu. | Nhập số kèm đơn vị TeX hợp lệ (`cm`, `mm`, `pt`...) hoặc thanh ghi chiều dài. |
| `STV-LEADING: <cmd>: line spacing is smaller than font size` | `Error` | `stewartvn.sty:L233` | Dãn dòng (`leading`) nhỏ hơn cỡ chữ (`size`) trong `\stsetsupport*` / `\stsetlabel*`. | Đặt `leading >= size`. |
| `STV-EMPTY: <item> has no content` | `Error` | `stewartvn.sty:L244` | Phương án `\choices` hoặc ý `\tfchoices` rỗng hoặc chỉ chứa `\True`. | Nhập nội dung văn bản/toán học cho phương án/ý. |
| `STV-SAQ-LENGTH: Short answer has more than 4 characters` | `Error` | `stewartvn.sty:L255` | Đáp án `stsaq` dài hơn 4 ký tự (tính cả `-` và `,`). | Rút gọn đáp án về tối đa 4 ký tự; gói không tự cắt chuỗi. |
| `STV-SAQ-FORMAT: Invalid short answer` | `Error` | `stewartvn.sty:L261` | Đáp án `stsaq` chứa dấu chấm `.`, chữ cái, dấu `+`, hoặc lệnh toán. | Chỉ dùng chữ số, dấu `-` ở đầu (nếu âm) và dấu `,` thập phân (VD: `-1,5`). |
| `STV-TICKS: stgraph: ticks=true requires integer bounds` | `Error` | `stewartvn.sty:L272` | Dùng `ticks=true` trong `stgraph` với cận `xmin`/`xmax`/`ymin`/`ymax` là số lẻ thập phân. | Đổi cận thành số nguyên hoặc đặt `ticks=false`. |
| `STV-BBT-LIST: stbbt: at least two x labels / wrong number of interval signs / wrong number of y values` | `Error` | `stewartvn.sty:L287, L291, L295` | Danh sách `x` có $< 2$ phần tử, hoặc số dấu $\ne n-1$, hoặc số giá trị `y` $\ne n$. | Đảm bảo: $n \ge 2$ mốc `x`, đúng $n-1$ dấu và $n$ giá trị `y`. |
| `STV-BBT-SIGN: stbbt: invalid interval sign` | `Error` | `stewartvn.sty:L301` | Dấu biến thiên trong `\stbbt` không phải `+` hoặc `-`. | Chỉ dùng `+` hoặc `-` trong `{sign-list}`. |
| `STV-GRID: Outer margin is smaller... / Margins leave no positive text width... / Text width is too small...` | `Error` | `stewartvn.sty:L448, L452, L456` | `outer < 4.4cm`, hoặc tổng `inner + outer + bindingoffset >= 21cm`, hoặc vùng chữ $\le 2.15\text{cm}$. | Đặt `outer >= 4.4cm` và giữ bề rộng vùng chữ $> 2.15\text{cm}$ trên khổ A4. |
| `Unknown numbering policy <val>` | `Error` | `stewartvn.sty:L554` | Gọi `\stnumbering` với giá trị khác `section`, `chapter`, `continuous`. | Truyền đúng `section`, `chapter`, hoặc `continuous`. |
| `Unknown trial mode <val>` | `Error` | `stewartvn.sty:L1338` | Gọi `\stsettrialmode` với giá trị khác `guarded`, `off`. | Truyền `guarded` hoặc `off`. |
| `STV-RATIO: immini: ratio plus gap must be less than 1 / no text width` | `Error` | `stewartvn.sty:L1899, L1918` | Trong `\immini`, `ratio + gap >= 1` hoặc hình tự nhiên + `gap` chiếm hết `\linewidth`. | Giảm `ratio` hoặc `gap` sao cho còn vùng chữ dương. |
| `STV-RANGE: stgraph: xmin must be less than xmax / ymin must be less than ymax` | `Error` | `stewartvn.sty:L1964, L1968` | Cận dưới lớn hơn hoặc bằng cận trên trong `stgraph`. | Đảm bảo `xmin < xmax` và `ymin < ymax`. |
| `STV-MCQ-MISSING: Question N: no choices command was supplied` | `Error` | `stewartvn.sty:L2339` | Môi trường `stmcq` không chứa lệnh `\choices`. | Thêm một lệnh `\choices{...}{...}{...}{...}` vào `stmcq`. |
| `STV-TF-MISSING: Question N: no complete tfchoices block was supplied` | `Error` | `stewartvn.sty:L2346` | Môi trường `sttfq` không chứa lệnh `\tfchoices`. | Thêm một lệnh `\tfchoices{...}{...}{...}{...}` vào `sttfq`. |
| `STV-MCQ-TRUE: Question N: expected exactly one correct option; found K` | `Error` | `stewartvn.sty:L2446` | Trong `\choices` có `0` hoặc $\ge 2$ phương án chứa `\True`. | Đặt đúng một `\True` trước duy nhất một phương án đúng. |
| `STV-MCQ-DUPLICATE: Question N: choices were supplied more than once` | `Error` | `stewartvn.sty:L2456` | Gọi `\choices` nhiều hơn 1 lần trong cùng một `stmcq`. | Chỉ dùng 1 lệnh `\choices` trong mỗi `stmcq`. |
| `STV-TF-DUPLICATE: Question N: tfchoices was supplied more than once` | `Error` | `stewartvn.sty:L2536` | Gọi `\tfchoices` nhiều hơn 1 lần trong cùng một `sttfq`. | Chỉ dùng 1 lệnh `\tfchoices` trong mỗi `sttfq`. |

---

## PHẦN 9: NHẬT KÝ ĐỐI SOÁT SPEC vs. CODE & BẢO TOÀN ĐỘ KHỚP (RECONCILIATION LOG)

- **Tình trạng hồ sơ đặc tả:** Thư mục dự án `book-01-20261122-stewart-textbooks` hiện không có tệp `Master Spec`, `SCL`, hay `ADR` riêng trong `design/` hoặc `reviews/`; tài liệu hướng dẫn hiện có là [IN_HAI_MAT.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-01-20261122-stewart-textbooks/docs/IN_HAI_MAT.md) (ghi nhận kiến trúc `v4.10`–`v4.11`).
- **Kết quả đối soát:** Toàn bộ đặc tả trong tài liệu này được trích xuất trực tiếp **100% từ mã nguồn thực tế** [stewartvn.sty](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-01-20261122-stewart-textbooks/src/stewartvn.sty) (`v4.11`, 3.233 dòng), đối chiếu khớp hoàn toàn với các mục mô tả trong `IN_HAI_MAT.md` (cấu hình hai mặt, vai trò đọc, phép đo thử có bảo vệ `guarded`, bộ kiểm tra `STV-*`, tổ chức 14 khối `M01`–`M14`). Không có tính năng "ma" hay sai lệch chưa giải thích.

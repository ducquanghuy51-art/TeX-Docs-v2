# TÀI LIỆU THAM CHIẾU API: `vnsolmanual` (`book-03`)

> **Phạm vi:** Gói thiết kế Sách Lời giải Chi tiết & Barem Chấm thi (`book-03-20261122-solution-manuals`)  
> **Nguồn chân lý:** [vnsolmanual.sty](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-03-20261122-solution-manuals/src/vnsolmanual.sty) (`2026/11/16 v1.3`)  
> **Hồ sơ Tham chiếu & Kiểm toán:** [plans/02-decisions.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-03-20261122-solution-manuals/plans/02-decisions.md), [reviews/01_2026-11-12_1453_danh-gia-toan-dien-vnsolmanual-sty.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-03-20261122-solution-manuals/reviews/01_2026-11-12_1453_danh-gia-toan-dien-vnsolmanual-sty.md), [reviews/02_2026-11-13_0732_danh-gia-ui-ux-thiet-ke-vnsolmanual.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-03-20261122-solution-manuals/reviews/02_2026-11-13_0732_danh-gia-ui-ux-thiet-ke-vnsolmanual.md), [reviews/03_2026-11-16_1200_danh-gia-lai-ui-ux-sau-glowup.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-03-20261122-solution-manuals/reviews/03_2026-11-16_1200_danh-gia-lai-ui-ux-sau-glowup.md).

---

<!-- API-CANONICAL-MAP:START -->
> **Hồ sơ chuẩn hóa:** Mã dự án `book-03` · Gói/Lớp `vnsolmanual` · Loại: Package (`.sty`) · Engine: LuaLaTeX / pdfLaTeX · Tiền tố API: `\sm...`

### Bảng Ánh xạ 9 Nhóm Chức năng Chuẩn (Canonical API Map)

| Nhóm chức năng chuẩn | Lệnh / Môi trường tương ứng trong gói |
| :--- | :--- |
| 1. Cấu hình động (`setup`) | `\smsetup`, `\smsettoken` |
| 2. Trang bìa / Đầu sách (`frontmatter` / `cover`) | `\smtableofexams`, `\smresetpage` |
| 3. Mở chương / Chủ đề / Đề thi (`opener`) | `\smheader` |
| 4. Mục tiêu / Yêu cầu cần đạt (`objectives`) | — |
| 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`) | `\smformula`, `\smscore`, `\smtotalscore` |
| 6. Ví dụ mẫu (`example`) | `\smwVD`, `\smwVDC` |
| 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`) | `\smfinalmcq`, `\smfinalsaq`, `\smfinalessay`, `smextend`, `smexamreport` |
| 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`) | `\smkeysection`, `\smkeymcq`, `\smkeytf`, `\smkeysaq`, `\smrubrichead`, `\smrubricitem`, `\smkey` |
| 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`) | `\smnote`, `smfasttip`, `\smcheck` |
<!-- API-CANONICAL-MAP:END -->

## PHẦN 1: TỔNG QUAN HỆ THỐNG, KIẾN TRÚC & QUICK START

### 1.1. Thông tin định danh
- **Tên gói:** `vnsolmanual`
- **Phiên bản & Ngày phát hành:** `v1.3` (`2026/11/16`) `[Source: vnsolmanual.sty :: \ProvidesPackage (L34)]`
- **Loại hệ thống:** **Loại C — Hệ thống Lai (Thiết kế Sách Lời giải + Kiểm tra đối chiếu `.aux` hai lượt & Engine vẽ Bảng biến thiên / Ma trận phân tích đề)**.
- **Phạm vi ứng dụng:** Biên soạn sách lời giải chi tiết và barem chấm thi THPT / Luyện thi Toán học Việt Nam: banner đề thi kèm QR vector, ma trận đáp án nhanh 3 phần (TN/ĐS/TLN) có liên kết 2 chiều & tự kiểm khớp đáp án qua `.aux`, lời giải dòng thời gian (`timeline`), barem chấm điểm, giải 2 cách song song, mẹo giải nhanh & quy trình Casio, bảng biến thiên có tiệm cận đứng (`asym`), bẫy mất điểm & mở rộng, bài toán thực tế 3 giai đoạn và phân tích ma trận độ khó.

### 1.2. Yêu cầu Môi trường & Đồ thị Phụ thuộc
- **Engine hỗ trợ:**
  - **Engine chính:** **`pdfLaTeX`** (UTF-8, bảng mã phông `T5` qua `vntex`, dự phòng `T1` kèm cảnh báo). `[Source: vnsolmanual.sty :: L11, L218-L224]`
  - **Engine phụ:** **`LuaLaTeX` / `XeLaTeX`** (tự động nạp `fontspec` + `unicode-math` với `TeX Gyre Termes` / `Heros` / `Cursor`, dự phòng `Latin Modern`). `[Source: vnsolmanual.sty :: L13, L190-L216]`
- **Số lần biên dịch:** Tối thiểu **2 lượt** (để cập nhật tab lề ngoài, `\smtableofexams`, liên kết hai chiều `smsol.<mã>.<phần>-<câu>`, và cơ chế đối chiếu đáp án `[ANS-MISMATCH]`/`[ANS-MISSING]`/`[ANS-DUP]` qua `.aux`).
- **Gói phụ thuộc cốt lõi:**
  `etoolbox`, `amsmath`, `pgfkeys`, `xcolor`, `geometry` (nạp `a4paper` nếu người dùng chưa nạp trước), `tikz` (`calc`, `shapes.geometric`, `arrows.meta`), `tcolorbox` (`skins,breakable`), `qrcode`, `fancyhdr`, `amssymb` (nạp có điều kiện), `needspace` (dự phòng rỗng nếu thiếu), `graphicx`, `hyperref` (`hidelinks,unicode,pdfencoding=auto` — nạp cuối tại `L2190` nếu người dùng chưa nạp trước).

### 1.3. Bản đồ Kiến trúc Mô-đun
`vnsolmanual.sty` là một tệp duy nhất (2.581 dòng) chia thành các phân khu chức năng đánh số `0`–`50`:

| Phân khu | Vị trí | Vai trò & Giao diện Công khai chính |
| :--- | :--- | :--- |
| `0`–`0e` | `L39-L182` | Engine, cơ chế báo lỗi `\sm@report`/`\sm@warn`, tùy chọn `/smopt` & `\smsetup`, token thiết kế `\smtk`/`\smsettoken`, `\smsetcolor`, `\smsettext`, `\smresetpage` |
| `1`–`7` | `L184-L489` | Phông 3 tầng (`\smsffont`, `\smmonofont`, `\smsf`, `\smmono`), bảng màu `smRole*`, hình học A4, marks, tab lề `\smthumb*`, điều hướng `\smtableofexams` |
| `8`–`9` | `L491-L726` | Banner `\smheader`, ma trận đáp án nhanh `smquickkey`, `\smkeysection`, `\smkeymcq`, `\smkeytf`, `\smkeysaq` |
| `10`–`15` | `L737-L1160` | Khung lời giải `smsolution`, `\smidea`, `\smstep`, `\smexplain`, `\smexplainwide`, `\smconc`, sổ đăng ký đáp án `.aux` và 4 hộp chốt `\smfinalmcq`, `\smfinaltf`, `\smfinalsaq`, `\smfinalessay` |
| `16`–`19` | `L1165-L1317` | Barem `\smscore`, `\smtotalscore`, bảng `smrubric` (`\smrubrichead`, `\smrubricitem`, `\smrubricdeduct`), giải 2 cách `smtwoways` / `\smwaybreak` |
| `20`–`27` | `L1322-L1491` | Mẹo giải nhanh `smfasttip` (`\smformula`, `\smopt`), phím Casio `\smkey`, `\smshift`, `\smalpha`, `\smthen`, màn hình `\smscreen`, quy trình `smcasio` (`\smcstep`) |
| `28`–`30` | `L1496-L1644` | Lời giải Đúng/Sai từng ý `smtfsolution` (`\smtfitem`, `\smtfstep`, `\smtfwhy`) |
| `31`–`34` | `L1653-L1964` | Bố cục `\smimmini`, `\smfigure`, đồ thị `\smaxes`, `\smplot`, `\smhl`, `\smnote`, bảng biến thiên `\smbbt` |
| `35`–`42` | `L1969-L2174` | Góc giám khảo `smtrap` (`\smwrong`, `\smright`), mở rộng `smextend` (`\smgeneral`, `\smsimilar`), thực tế 3 giai đoạn `smrealworldsol` (`\smphase`, `\smcheck`, `\smplaus`) |
| `43`–`50` | `L2179-L2579` | `hyperref`, `\smlinksoff`/`\smlinkson`, phân tích đề `smexamreport` (`\smstrategy`, `\smwNB`–`\smwVDC`), `theme`, `look`, `style`, `\smnoheader` |

### 1.4. Ví dụ Tối thiểu Chạy ngay (Minimal Working Example — MWE)
```latex
\documentclass[11pt,a4paper]{article}
\usepackage[theme=aops,style=full,pdftitle={Giai de minh hoa}]{vnsolmanual}

\begin{document}
\smheader{101}{Đề kiểm tra Giải tích}{Thời gian: 90 phút}{https://example.com/101}

\begin{smquickkey}
  \smkeysection{PHẦN I: TRẮC NGHIỆM}
  \smkeymcq{1}{B}
\end{smquickkey}

\begin{smsolution}[mucdo=TH,phan=1]{1}{Tìm tập xác định của $y = \ln(x-1)$.}
  \smidea{Biểu thức dưới dấu $\ln$ phải dương.}
  \smstep{1}{Đặt điều kiện}{Ta có $x - 1 > 0 \Leftrightarrow x > 1$. \smscore{0.25}}
  \smfinalmcq{B}{Tập xác định $D = (1;+\infty)$.}
\end{smsolution}
\end{document}
```

---

## PHẦN 2: TÙY CHỌN KHỞI TẠO & CẤU HÌNH TOÀN CỤC (OPTIONS & CASCADE)

### 2.1. Bảng 100% Package Options & Khóa `\smsetup{...}`
Tất cả tùy chọn đi qua `/smopt` (`pgfkeys`) nên có thể truyền ở `\usepackage[...]{vnsolmanual}` **hoặc** đổi trong preamble bằng `\smsetup{...}`. `[Source: vnsolmanual.sty :: L101-L117]`

| Tên tùy chọn / Key | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Tương tác với tùy chọn khác | Neo nguồn |
| :--- | :--- | :--- | :--- | :--- |
| `theme` | `enum`: `aops`, `zkai`, `cambridge`, `monochrome` | `aops` | Chọn bảng màu tại `\AtBeginDocument`. `monochrome` chuyển `\smplot` sang vẽ nét đứt cho `smScore`/`smRoleDanger`. Sai tên phát `PackageWarning`. | `L82, L102, L2507-L2512` |
| `style` | `enum`: `full`, `compact`, `rubriconly` | `full` | `compact`: ẩn `smextend`, nén khoảng cách dọc `1/2`, dùng `smsolution` dạng phẳng, thu nhỏ cỡ chữ (`9.5pt`) & lề (`1.4cm`/`1.6cm`). `rubriconly`: ẩn `smextend`, `smfasttip`, `smcasio`, `\smidea`, `smexamreport`. | `L83, L103, L2515-L2570` |
| `look` | `enum`: `modern`, `classic` | `modern` | `modern`: diện mạo v1.3 (token `smT@*`, chữ tương phản 4.5:1, tab `0.25cm`, `smminfs=8`). `classic`: giữ nguyên từng điểm ảnh v1.2. | `L88, L108, L2444-L2505` |
| `strict` | `bool`: `true`, `false` | `true` (ngầm định `\newif` trong nguồn? Kiểm tra: `L104` dùng `strict/.is if=sm@strict` — lưu ý `\newif\ifsm@strict` đặt ở `L54` là `true` hay `false`? Xem Phần 9!) | Khi `true`, `\sm@report` phát `\PackageError`; khi `false`, hạ xuống `\PackageWarning`. | `L54-L61, L104` |
| `checkmissing` | `bool`: `true`, `false` | `false` | Khi `true`, ma trận đáp án nhanh kiểm tra và phát `[ANS-MISSING]` nếu câu có trong ma trận nhưng lời giải thiếu hộp chốt đáp án. | `L86, L105, L1048` |
| `resetpage` | `bool`: `true`, `false` | `false` | Khi `true`, mỗi `\smheader` tự gọi `\smresetpage` (đặt lại số trang `1` và đặt `pageanchor=false` cho `hyperref`). | `L87, L106, L500, L2189` |
| `bookmarks` | `bool`: `true`, `false` | `true` | Bật/tắt tạo PDF bookmark cho đề (`\smheader`) và từng câu (`smsolution`). | `L89-L90, L107, L418` |
| `thumbinset` | `dim` | `\sm@thumbdefault` (`0.25cm` ở `modern`, `0cm` ở `classic`) | Dịch tâm chữ trên tab lề ngoài vào trong để tránh bị xén khi in văn phòng. | `L91, L109, L2456, L2496` |
| `minfontsize` | `number` (`pt`, không đơn vị) | `7.5` (`classic`), `8` (`modern`) | Kẹp cỡ chữ tối thiểu cho các nhãn nhỏ qua `\sm@fs`. | `L92-L98, L110, L2492` |
| `measure` | `enum`: `narrow`, `wide` | `wide` | `narrow` đặt `left=2.9cm,right=2.9cm` cho `geometry`. Giá trị khác phát cảnh báo `[MEASURE]`. | `L111` |
| `geometry` | `keyval list` | Rỗng | Chuyển tiếp cấu hình lề/khổ giấy cho `\geometry{...}`. | `L99, L112` |
| `hyperref` | `keyval list` | Rỗng | Chuyển tiếp cấu hình cho `hyperref` / `\hypersetup`. | `L100, L113` |
| `pdftitle` | `string` | `Master Solution Manual` | Đặt thuộc tính `pdftitle` của PDF. | `L114, L2190` |

### 2.2. Lệnh Cấu hình Toàn cục & Thứ tự Ưu tiên (Cascade)
`\smsetup{<key=val, ...>}` (`L117`) cho phép cập nhật mọi khóa `/smopt` trong preamble.
**Thứ tự ưu tiên ghi đè tại `\AtBeginDocument` (`L2572`):**
1. Mặc định gói $\to$ 2. Package Options / `\smsetup` $\to$ 3. `\sm@applytheme` $\to$ 4. `\sm@rolesync` $\to$ 5. `\sm@look@classic` / `\sm@look@modern` $\to$ 6. `\sm@coloroverrides` (từ `\smsetcolor`) $\to$ 7. `\sm@applystyle` (`full` / `compact` / `rubriconly`).

---

## PHẦN 3: NỀN TẢNG HỆ THỐNG — DESIGN TOKENS (SSOT)

### 3.1. Bảng Màu Ngữ nghĩa (`smRole*` & Bí danh)
Gồm 4 theme: `aops` (mặc định), `zkai`, `cambridge`, `monochrome` `[Source: vnsolmanual.sty :: L283-L297, L2376-L2434]`. Có thể ghi đè an toàn sau theme bằng `\smsetcolor{<ten-mau>}{<model>}{<gia-tri>}`.

| Token gốc | Bí danh tương thích | Vai trò ngữ nghĩa | `aops` (Mặc định) | `zkai` | `cambridge` | `monochrome` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `smRolePrimary` | `smPrimary` | Cấu trúc, tiêu đề, khung lời giải | `RGB(20,50,95)` | `RGB(44,48,56)` | `RGB(0,84,94)` | `gray(0.14)` |
| `smRoleSuccess` | `smAnswer` | Đáp án đúng, đồng biến, Đúng (`Đ`) | `RGB(0,135,90)` | `RGB(160,122,20)` *(modern: `24,110,72`)* | `RGB(26,112,80)` | `gray(0.36)` |
| `smRoleDanger` | `smScore` | Điểm trừ, sai, nghịch biến, barem | `RGB(195,35,50)` | `RGB(200,28,46)` | `RGB(160,44,44)` | `gray(0)` |
| `smRoleAccent` | `smHack` | Mẹo giải nhanh, sao mức độ, nhấn | `RGB(215,125,10)` | `RGB(212,120,20)` | `RGB(176,104,18)` | `gray(0.46)` |
| `smRoleInfo` | — | Ghi chú trung tính | `RGB(33,100,170)` | *(kế thừa `aops`)* | *(kế thừa `aops`)* | `gray(0.30)` |
| `smHackText` | — | Chữ cam đậm đạt chuẩn tương phản | `RGB(170,92,0)` | `RGB(160,84,0)` | `RGB(140,78,0)` | `gray(0.36)` |
| `smBg` | — | Nền xám xanh rất nhẹ | `RGB(248,250,252)` | `RGB(250,248,245)` | `RGB(246,250,250)` | `gray(0.97)` |

### 3.2. Token Hình học & Cỡ chữ (`\smtk` / `\smsettoken`, `L125-L147`)
Chỉ áp dụng khi `look=modern` (mặc định); ở `look=classic`, `\smtk{<key>}{<old>}` trả về `<old>`.
- **Bo góc:** `R@s` (`3pt`), `R@m` (`6pt`).
- **Độ dày viền:** `B@hair` (`0.5pt`), `B@base` (`1pt`), `B@strong` (`1.5pt`).
- **Khoảng cách lưới 3pt:** `S@1` (`3pt`), `S@2` (`5.5pt`), `S@3` (`9pt`), `S@4` (`12pt`).
- **Độ pha nền (`%`):** `T@1` (`6`), `T@2` (`12`), `T@3` (`20`).
- **Cỡ chữ nhãn (pt, kẹp bởi `\smminfs`):** `F@caption` (`8`), `F@label` (`9`), `F@h2` (`13`), `F@h1` (`20`).

### 3.3. Hình học Trang & Phông 3 Tầng
- **Khổ trang mặc định:** `a4paper`, `left=1.8cm`, `right=1.8cm`, `top=2.0cm`, `bottom=2.0cm`, `headheight=14pt`, `headsep=0.45cm`, `footskip=0.75cm`. `\parindent=0pt`, `\parskip=3pt plus 1pt minus 1pt`. (`style=compact` đổi lề sang `1.4cm`/`1.6cm`).
- **Phông 3 tầng:** Tầng 1 Serif học thuật (`TeX Gyre Termes`/`newtxtext` + `newtxmath`), Tầng 2 Sans-Serif đậm (`\smsffont`, `\smsf{...}`), Tầng 3 Monospace đậm (`\smmonofont`, `\smmono{...}`).

---

## PHẦN 4: MA TRẬN BAO PHỦ & TRA CỨU NHANH 100% PUBLIC API (QUICK INDEX)

| Symbol / Môi trường | Loại | Nhóm chức năng | Cú pháp rút gọn | Mô tả 1 dòng | File nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `/smopt/*`, `\smsetup` | Key-Value / Cmd | Cấu hình | `\smsetup{theme=zkai,look=modern}` | Tùy chọn gói và cấu hình toàn cục trong preamble | `vnsolmanual.sty` |
| `\smtk`, `\smsettoken`, `\smminfs` | Cmd + Token | Token thiết kế | `\smsettoken{R@m}{8pt}` | Đọc/ghi token hình học (chỉ hiệu lực với `look=modern`) | `vnsolmanual.sty` |
| `\smsetcolor`, `\smsettext` | Command | Tùy biến | `\smsetcolor{smRolePrimary}{RGB}{...}` | Ghi đè màu sau theme và nhãn văn bản cố định | `vnsolmanual.sty` |
| `\smresetpage` | Command | Điều hướng | `\smresetpage` | Ngắt trang, tăng bộ đếm đề `smexam`, đặt lại trang 1 | `vnsolmanual.sty` |
| `\smsffont`, `\smmonofont`, `\smsf`, `\smmono` | Command | Phông chữ | `\smsf{text}`, `\smmono{0.25đ}` | Tầng phông Sans-Serif đậm và Monospace đậm | `vnsolmanual.sty` |
| `\smthumbtop`, `\smthumbheight`, `\smthumbwidth` | Token | Tab lề | `\renewcommand{\smthumbtop}{...}` | Vị trí và kích thước thanh tab lề ngoài | `vnsolmanual.sty` |
| `\smtableofexams`, `\smnoheader` | Command | Điều hướng | `\smtableofexams[title]`, `\smnoheader{t}` | In mục lục danh sách đề và ẩn tab trên trang phụ | `vnsolmanual.sty` |
| `\smheader` | Command | Banner | `\smheader{code}{title}{meta}{qr}` | Banner mở đầu đề thi kèm mã đề và QR vector | `vnsolmanual.sty` |
| `smquickkey`, `\smkeysection`, `\smkeymcq`, `\smkeytf`, `\smkeysaq` | Env + Cmd | Ma trận đáp án | `\begin{smquickkey}...\end{smquickkey}` | Bảng đáp án nhanh có liên kết 2 chiều & kiểm khớp `.aux` | `vnsolmanual.sty` |
| `\smkeymcqcols`, `\smkeytfcols`, `\smkeysaqcols` | Token | Ma trận đáp án | `\renewcommand{\smkeymcqcols}{10}` | Số cột thẻ đáp án mỗi hàng (`8`, `4`, `4`) | `vnsolmanual.sty` |
| `smsolution`, `\smidea`, `\smstep`, `\smexplain`, `\smexplainwide`, `\smconc` | Env + Cmd | Lời giải | `\begin{smsolution}[opts]{n}{q}...\end{smsolution}` | Khung lời giải từng bước (timeline) và giải thích bên phải | `vnsolmanual.sty` |
| `\smfinalmcq`, `\smfinaltf`, `\smfinalsaq`, `\smfinalessay` | Command | Chốt đáp án | `\smfinalmcq{B}{text}` | 4 hộp chốt đáp án cuối câu và đăng ký vào `.aux` | `vnsolmanual.sty` |
| `\smscore`, `\smtotalscore`, `smrubric`, `\smrubrichead`, `\smrubricitem`, `\smrubricdeduct` | Cmd + Env | Barem | `\smscore{0.25}`, `\begin{smrubric}{2.0}...\end{smrubric}` | Huy hiệu điểm từng bước và bảng barem tự kiểm tổng | `vnsolmanual.sty` |
| `smtwoways`, `\smwaybreak` | Env + Cmd | Lời giải | `\begin{smtwoways}{C1}{C2}...\smwaybreak...\end{smtwoways}` | Khung đối chiếu 2 cách giải song song | `vnsolmanual.sty` |
| `smfasttip`, `\smformula`, `\smopt` | Env + Cmd | Mẹo giải nhanh | `\begin{smfasttip}[time=...]{t}...\end{smfasttip}` | Hộp mẹo giải nhanh trắc nghiệm kèm công thức & thử chọn | `vnsolmanual.sty` |
| `smcasio`, `\smcstep`, `\smscreen`, `\smkey`, `\smshift`, `\smalpha`, `\smthen` | Env + Cmd | Casio | `\begin{smcasio}{t}\smcstep{1}{...}\smscreen{in}{out}\end{smcasio}` | Quy trình bấm máy Casio kèm phím bấm và màn hình LCD | `vnsolmanual.sty` |
| `smtfsolution`, `\smtfitem`, `\smtfstep`, `\smtfwhy` | Env + Cmd | Đúng/Sai | `\begin{smtfsolution}\smtfitem{a)}{p}{Đ}{...}\end{smtfsolution}` | Lời giải câu Đúng/Sai 4 ý kèm dải tổng kết & quy tắc điểm | `vnsolmanual.sty` |
| `\smimmini`, `\smfigure`, `\smaxes`, `\smplot`, `\smhl`, `\smnote`, `\smbbt` | Command | Đồ họa & BBT | `\smimmini[w]{sol}{fig}`, `\smbbt[opts]{x}{s}{y}` | Dàn 2 cột chữ-hình, vẽ đồ thị TikZ và BBT có tiệm cận | `vnsolmanual.sty` |
| `smtrap`, `\smwrong`, `\smright` | Env + Cmd | Giám khảo | `\begin{smtrap}{t}\smwrong[0.25]{w}\smright{r}\end{smtrap}` | Hộp cảnh báo bẫy mất điểm (sai/đúng) | `vnsolmanual.sty` |
| `smextend`, `\smgeneral`, `\smsimilar` | Env + Cmd | Mở rộng | `\begin{smextend}{t}\smgeneral{f}\smsimilar{q}{a}\end{smextend}` | Hộp mở rộng công thức tổng quát & bài tương tự | `vnsolmanual.sty` |
| `smrealworldsol`, `\smphase`, `\smcheck`, `\smplaus` | Env + Cmd | Thực tế | `\begin{smrealworldsol}[opts]{n}{q}...\end{smrealworldsol}` | Giải bài toán thực tế 3 giai đoạn và kiểm tra độ hợp lý | `vnsolmanual.sty` |
| `\smlinksoff`, `\smlinkson`, `smexamreport`, `\smstrategy`, `\smwNB`–`\smwVDC` | Cmd + Env | Liên kết & Phân tích | `\begin{smexamreport}[nb=6,...]\smstrategy{8+}{...}\end{smexamreport}` | Bật/tắt link đáp án và bảng phân tích ma trận độ khó | `vnsolmanual.sty` |

---

## PHẦN 5: ĐẶC TẢ CHI TIẾT PUBLIC API (DETAILED REFERENCE)

### 5.1. Cấu hình, Token Thiết kế, Phông & Điều hướng (`0d`–`7`, `43`–`50`)

#### `\smsetup`, `\smtk`, `\smsettoken`, `\smsetcolor`, `\smsettext`, `\smresetpage`, `\smminfs`
- **Phân loại:** `Command` + `Token`
- **Neo nguồn & Truy vết:** `[Source: vnsolmanual.sty :: L92, L117, L136-L165]` | `[Spec: plans/02-decisions.md (P2, P5)]`
- **Đặc tính TeX & Trạng thái:** `\smtk`, `\smminfs` (`Expandable`); `\smsetup`, `\smsettoken`, `\smsetcolor`, `\smsettext`, `\smresetpage` (`Protected/Robust` • `Global/Local Mutation`)

**Cú pháp đầy đủ**
```latex
\smsetup{<key=val, ...>}
\smtk{<token-name>}{<classic-fallback>}
\smsettoken{<token-name>}{<value>}
\smsetcolor{<color-name>}{<model>}{<value>}
\smsettext{<text-key>}{<new-text>}
\smresetpage
```
- **`\smsettoken`:** Chỉ có tác dụng khi `look=modern` (mặc định). Hợp lệ cho 16 token: `R@s`, `R@m`, `B@hair`, `B@base`, `B@strong`, `S@1`, `S@2`, `S@3`, `S@4`, `T@1`, `T@2`, `T@3`, `F@caption`, `F@label`, `F@h2`, `F@h1`. Sai tên phát `[TOKEN-KEY]`.
- **`\smsetcolor`:** Gắn vào `\sm@coloroverrides` chạy sau `\sm@applytheme` và `\sm@look@*` tại `\AtBeginDocument`, nên không bị theme ghi đè.
- **`\smsettext`:** Đổi nhãn cố định `\smtxt@<key>` (VD: `eyebrow`, `code`, `scan`, `quickkey`, `q`, `brand`, `footr`, `toc`, `trap`, `extend`, `lcdlabel`...). Sai tên phát `[TEXT-KEY]`.
- **`\smresetpage`:** Gọi `\clearpage\stepcounter{smexam}\setcounter{page}{1}`.

---

#### `\smsffont`, `\smmonofont`, `\smsf`, `\smmono`, `\smthumbtop`, `\smthumbheight`, `\smthumbwidth`, `\smtableofexams`, `\smnoheader`
- **Phân loại:** `Command` + `Token`
- **Neo nguồn & Truy vết:** `[Source: vnsolmanual.sty :: L269-L272, L361-L363, L435, L2578]` | `[Spec: plans/02-decisions.md (P4)]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local/Global Mutation`

**Cú pháp đầy đủ**
```latex
\smsffont                 \smsf{<text>}
\smmonofont               \smmono{<text>}
\smtableofexams[<title>]
\smnoheader{<title>}
```
- `\smtableofexams`: Mặc định `<title>` = `\smtxt@toc` (`DANH SÁCH ĐỀ`); đọc dữ liệu `.aux` từ `\smheader` (cần biên dịch $\ge 2$ lượt).
- `\smnoheader{<title>}`: Đặt `\marks\smcodemark{SMNONE}\marks\smtitlemark{<title>}` để ẩn tab lề và mã đề ở chân trang trên các trang phụ lục/mục lục.

---

### 5.2. Banner Đề thi & Ma trận Đáp án Nhanh (`8`–`9`, `44`)

#### `\smheader`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: vnsolmanual.sty :: L497, L2214-L2226]` | `[Spec: plans/02-decisions.md (P4)]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (kiểm tra mã đề chữ-số, ghi `\sm@regexam` vào `.aux`, đặt `marks`, tạo PDF bookmark khi `bookmarks=true`, gọi `\smresetpage` nếu `resetpage=true`)

**Cú pháp đầy đủ**
```latex
\smheader{<exam-code>}{<exam-title>}{<meta-info>}{<qr-url>}
```
- **Ràng buộc:** `<exam-code>` chỉ gồm chữ cái và chữ số (rỗng hoặc chứa ký tự đặc biệt phát `[EXAM-CODE]`; trùng mã đề trước đó phát `[EXAM-DUP]`).

---

#### `smquickkey`, `\smkeysection`, `\smkeymcq`, `\smkeytf`, `\smkeysaq`, `\smlinksoff`, `\smlinkson`, `\smkeymcqcols`, `\smkeytfcols`, `\smkeysaqcols`
- **Phân loại:** `Environment` (`smquickkey`) • `Command` • `Token`
- **Neo nguồn & Truy vết:** `[Source: vnsolmanual.sty :: L550-L726, L2200-L2201]` | `[Spec: plans/02-decisions.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (tự động đối chiếu `.aux` với `\smfinal*` và phát `[ANS-MISMATCH]` / `[ANS-MISSING]`)

**Cú pháp đầy đủ**
```latex
\begin{smquickkey}[<title>]
  \smkeysection{<part-title>}
  \smkeymcq{<num>}{<A|B|C|D>}
  \smkeytf{<num>}{<Đ|S>}{<Đ|S>}{<Đ|S>}{<Đ|S>}
  \smkeysaq{<num>}{<answer-max-4-chars>}
\end{smquickkey}
\smlinksoff
\smlinkson
```
- **Mặc định cột:** `\smkeymcqcols` = `8`, `\smkeytfcols` = `4`, `\smkeysaqcols` = `4`.
- **Chuẩn hóa Đúng/Sai (`\smkeytf`):** Chấp nhận `Đ`, `D`, `d`, `đ`, `T`, `t`, `1` (Đúng) và `S`, `s`, `F`, `f`, `0` (Sai). Giá trị khác phát `[TF-VALUE]`.
- **Trả lời ngắn (`\smkeysaq`):** Dài > 4 ký tự phát `[SAQ-LEN]` (và chỉ hiển thị 4 ký tự đầu); rỗng phát `[SAQ-EMPTY]`.
- **`\smlinksoff` / `\smlinkson`:** Tắt/bật liên kết nhảy tới lời giải và tắt/bật đối chiếu đáp án `.aux` cho đề không có lời giải chi tiết.

---

### 5.3. Lời giải Từng bước & Hộp Chốt Đáp án (`10`–`15`)

#### `smsolution`, `\smidea`, `\smstep`, `\smexplain`, `\smexplainwide`, `\smconc`
- **Phân loại:** `Environment` (`smsolution`) • `Command`
- **Neo nguồn & Truy vết:** `[Source: vnsolmanual.sty :: L762-L1001]` | `[Spec: reviews/02, reviews/03]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (`smsolution` gọi `\sm@solcheck`, tạo đích nhảy `smsol.<code >.<phan>-<num>` và PDF bookmark)

**Cú pháp đầy đủ**
```latex
\begin{smsolution}[mucdo=<NB|TH|VD|VDC>, id=<label>, dang={<topic>}, phan=<1|2|3|4>]{<q-num>}{<statement>}
  \smidea{<intuition-text>}
  \smstep{<step-num>}{<step-title>}{<step-body>}
  \smexplain{<math-expr>}{<short-note>}
  \smexplainwide{<math-expr>}{<short-note>}
  \smconc{<label>}{<conclusion>}{<note>}
\end{smsolution}
```
- **Ràng buộc:** `<q-num>` phải là số nguyên dương (sai phát `[QNUM]`). `phan=1|2|3|4` dùng cho liên kết từ ma trận đáp án nhanh (thiếu khi `\ifsm@links` bật phát `[NO-PHAN]`). `mucdo` mặc định hoặc sai phát `[LEVEL]` và tạm dùng 2 sao.
- `\smexplain` dành tỷ lệ `0.62\linewidth` cho toán và `0.36\linewidth` cho giải thích; `\smexplainwide` dành `0.70\linewidth` / `0.28\linewidth`.
- Khi `style=compact`, `smsolution` chuyển sang dạng phẳng (không khung ngoài) và `\smidea` bị ẩn.

---

#### `\smfinalmcq`, `\smfinaltf`, `\smfinalsaq`, `\smfinalessay`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: vnsolmanual.sty :: L1073-L1160]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (ghi `\sm@ansreg` vào `.aux`; nếu cùng câu có 2 giá trị khác nhau phát `[ANS-DUP]`)

**Cú pháp đầy đủ**
```latex
\smfinalmcq{<letter>}{<explanation>}
\smfinaltf{<a: Đ|S>}{<b: Đ|S>}{<c: Đ|S>}{<d: Đ|S>}
\smfinalsaq{<answer-max-4-chars>}
\smfinalessay{<conclusion-text>}
```

---

### 5.4. Barem Chấm điểm & Giải Hai Cách (`16`–`19`)

#### `\smscore`, `\smtotalscore`, `smrubric`, `\smrubrichead`, `\smrubricitem`, `\smrubricdeduct`, `smtwoways`, `\smwaybreak`
- **Phân loại:** `Command` + `Environment`
- **Neo nguồn & Truy vết:** `[Source: vnsolmanual.sty :: L1206-L1317]` | `[Spec: reviews/02]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local/Global Mutation` (`smrubric` cộng dồn `\sm@rubsum` và kiểm tra khớp với `<total>` ở `\end{smrubric}`)

**Cú pháp đầy đủ**
```latex
\smscore{<points>}           % âm -> huy hiệu đỏ điểm trừ; dương -> huy hiệu điểm cộng
\smtotalscore{<total>}

\begin{smrubric}[<title>]{<total-points>}
  \smrubrichead{<group-title>}
  \smrubricitem{<points>}{<criterion>}
  \smrubricdeduct{<points>}{<deduction-reason>}
\end{smrubric}

\begin{smtwoways}{<method-1-title>}{<method-2-title>}
  ...
  \smwaybreak
  ...
\end{smtwoways}
```
- **Lỗi & Cảnh báo:** `smrubric` phát `\PackageWarning` nếu tổng điểm các `\smrubricitem` khác `<total-points>`.

---

### 5.5. Mẹo Giải nhanh, Casio & Câu Đúng/Sai (`20`–`30`)

#### `smfasttip`, `\smformula`, `\smopt`, `smcasio`, `\smcstep`, `\smscreen`, `\smkey`, `\smshift`, `\smalpha`, `\smthen`
- **Phân loại:** `Environment` (`smfasttip`, `smcasio`) • `Command`
- **Neo nguồn & Truy vết:** `[Source: vnsolmanual.sty :: L1372-L1491]` | `[Spec: plans/02-decisions.md (P3)]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation` (ẩn hoàn toàn khi `style=rubriconly`)

**Cú pháp đầy đủ**
```latex
\begin{smfasttip}[time=<duration>]{<title>}
  \smformula{<display-math>}
  \smopt{<A|B|C|D>}{<note>}{ok|no}
\end{smfasttip}

\begin{smcasio}{<calculator-model-or-title>}
  \smcstep{<n>}{\smkey{CALC} \smshift{SOLVE} \smthen \smalpha{X}}
  \smscreen{<input-ascii>}{<output-ascii>}
\end{smcasio}
```

---

#### `smtfsolution`, `\smtfitem`, `\smtfstep`, `\smtfwhy`
- **Phân loại:** `Environment` (`smtfsolution`) • `Command`
- **Neo nguồn & Truy vết:** `[Source: vnsolmanual.sty :: L1546-L1644]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (ghi `\sm@ansreg` vào `.aux` ở `\end{smtfsolution}`)

**Cú pháp đầy đủ**
```latex
\begin{smtfsolution}
  \smtfitem{a)}{<statement>}{<Đ|S>}{%
    \smtfstep{1}{<step-title>}
    ...
    \smtfwhy{<reason>}
  }
\end{smtfsolution}
```
- **Lỗi & Cảnh báo:** Hơn 4 ý phát `[TF-ITEMS]`; ít hơn 4 ý phát `[TF-COUNT]`; giá trị Đúng/Sai không hợp lệ phát `[TF-VALUE]`.

---

### 5.6. Hình vẽ, Đồ thị & Bảng Biến Thiên (`31`–`34`)

#### `\smimmini`, `\smfigure`, `\smaxes`, `\smplot`, `\smhl`, `\smnote`, `\smbbt`
- **Phân loại:** `Command` + `Key-Value Group` (`/smbbt/*`)
- **Neo nguồn & Truy vết:** `[Source: vnsolmanual.sty :: L1678-L1964]` | `[Spec: plans/02-decisions.md (P3)]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation`

**Cú pháp đầy đủ**
```latex
\smimmini[0.46|small|medium|wide]{<left-solution>}{<right-figure>}
\smfigure[<caption>]{<tikz-code>}
% Bên trong tikzpicture:
\smaxes{<xmin>}{<xmax>}{<ymin>}{<ymax>}
\smplot[<color>]{<a>}{<b>}{<expr-in-\x>}
\smhl{(x,y)}
\smnote[<width>]{(<target>)}{(<label-pos>)}{<text>}

\smbbt[<func-name>, asym={<indices>}, zero={<indices>}]{<x-list>}{<sign-list>}{<y-list>}
```
- **`\smimmini`:** `small`=`0.40`, `medium`=`0.46`, `wide`=`0.58`; mặc định `\sm@immini@ratio` (`0.46` ở `modern`, `0.40` ở `classic`). Nếu khối cao hơn `\textheight`, tự xếp hình xuống dưới và phát `[IMMINI-TALL]`.
- **`\smbbt`:** Với $n \ge 2$ mốc `x-list` và $k$ tiệm cận đứng (`asym={...}`, chỉ số từ `2` đến $n-1$), bắt buộc `sign-list` có đúng $n-1$ dấu `+`/`-` và `y-list` có đúng $n+k$ giá trị. Vi phạm phát `[BBT-LIST]`.

---

### 5.7. Góc Giám khảo, Mở rộng, Thực tế 3 Giai đoạn & Phân tích Đề (`35`–`46`)

#### `smtrap`, `\smwrong`, `\smright`, `smextend`, `\smgeneral`, `\smsimilar`
- **Phân loại:** `Environment` (`smtrap`, `smextend`) • `Command`
- **Neo nguồn & Truy vết:** `[Source: vnsolmanual.sty :: L2004-L2073]` | `[Spec: plans/02-decisions.md (P3)]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local Mutation` (`smextend` ẩn khi `style=compact|rubriconly`)

**Cú pháp đầy đủ**
```latex
\begin{smtrap}{<trap-title>}
  \smwrong[<deduct-pts>]{<common-mistake>}
  \smright{<correct-approach>}
\end{smtrap}

\begin{smextend}{<extension-title>}
  \smgeneral[<label>]{<general-formula>}
  \smsimilar{<similar-problem>}{<quick-answer>}
\end{smextend}
```

---

#### `smrealworldsol`, `\smphase`, `\smcheck`, `\smplaus`
- **Phân loại:** `Environment` (`smrealworldsol`) • `Command`
- **Neo nguồn & Truy vết:** `[Source: vnsolmanual.sty :: L2094-L2174]` | `[Spec: plans/02-decisions.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (`smrealworldsol` ủy quyền sang `smsolution` với khóa `linhvuc`, `mucdo` mặc định `VDC`, `id`, `phan`)

**Cú pháp đầy đủ**
```latex
\begin{smrealworldsol}[linhvuc=<field>, mucdo=<level>, id=<label>, phan=<1..4>]{<q-num>}{<summary>}
  \smphase{1|2|3}{<phase-title>}{<content>}
  \smcheck{<plausibility-note>}
  \smplaus{<quantity>}{<computed-value>}{<expected-range>}{ok|no}
\end{smrealworldsol}
```

---

#### `smexamreport`, `\smstrategy`, `\smwNB`, `\smwTH`, `\smwVD`, `\smwVDC`
- **Phân loại:** `Environment` (`smexamreport`) • `Command` + `Token`
- **Neo nguồn & Truy vết:** `[Source: vnsolmanual.sty :: L2263-L2366]` | `[Spec: N/A]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (ẩn khi `style=rubriconly`)

**Cú pháp đầy đủ**
```latex
\begin{smexamreport}[nb=6, th=6, vd=6, vdc=4, time=90]
  \smstrategy{7.0+}{<advice>}
  \smstrategy{8.5+}{<advice>}
  \smstrategy{9.5+}{<advice>}
\end{smexamreport}
```
- **Ràng buộc:** Tổng `nb+th+vd+vdc < 1` phát `[EXAM-ZERO]`. Tối đa 3 thẻ `\smstrategy`; thẻ thứ 4 trở đi bị bỏ qua kèm `[STRATEGY]`. Trọng số thời gian mặc định `\smwNB=1`, `\smwTH=1.5`, `\smwVD=2.5`, `\smwVDC=4`.

---

## PHẦN 6: KỊCH BẢN PHỐI HỢP THỰC CHIẾN (COMPOSITIONAL WORKFLOW RECIPES)

### 6.1. Kịch bản Chuẩn (Production Workflow — Đề thi Tổng hợp + Phân tích + 4 Dạng)
```latex
\documentclass[11pt,a4paper]{article}
\usepackage[theme=cambridge,look=modern,checkmissing=true,pdftitle={Bo de Chinh thuc}]{vnsolmanual}

\begin{document}
\smnoheader{MỤC LỤC ĐỀ}
\smtableofexams[DANH SÁCH ĐỀ LUYỆN TẬP]

\smheader{202}{Đề thi thử Tốt nghiệp THPT}{Thời gian: 90 phút \textperiodcentered\ 22 câu}{https://example.com/202}

\begin{smexamreport}[nb=8,th=6,vd=5,vdc=3,time=90]
  \smstrategy{7.0+}{Làm chắc 14 câu NB--TH trong 30 phút đầu.}
  \smstrategy{9.0+}{Dành 35 phút cuối cho 3 câu VDC và câu thực tế.}
\end{smexamreport}

\begin{smquickkey}
  \smkeysection{PHẦN I: TRẮC NGHIỆM}
  \smkeymcq{1}{A}
  \smkeysection{PHẦN II: ĐÚNG/SAI}
  \smkeytf{1}{Đ}{S}{Đ}{S}
  \smkeysection{PHẦN III: TRẢ LỜI NGẮN}
  \smkeysaq{1}{-2,5}
\end{smquickkey}

\begin{smsolution}[mucdo=VD,phan=1]{1}{Tìm tiệm cận đứng và cực trị của $y=\frac{x^2-3}{x-2}$.}
  \smimmini[medium]{%
    \smstep{1}{Tính đạo hàm}{$y' = \frac{x^2-4x+3}{(x-2)^2} = 0 \Leftrightarrow x=1 \lor x=3$.}
    \smfinalmcq{A}{Đồ thị có tiệm cận đứng $x=2$.}
  }{%
    \smbbt[asym={3}]{$-\infty$,$1$,$2$,$3$,$+\infty$}{+,-,-,+}{$-\infty$,$2$,$+\infty$,$-\infty$,$6$,$+\infty$}
  }
\end{smsolution}

\begin{smsolution}[mucdo=TH,phan=2]{1}{Xét tính đúng sai các mệnh đề về hàm số $f(x)=x^3-3x$.}
  \begin{smtfsolution}
    \smtfitem{a)}{$f'(x)=3x^2-3$.}{Đ}{\smtfwhy{Tính đúng đạo hàm đa thức.}}
    \smtfitem{b)}{Hàm số đồng biến trên $\mathbb{R}$.}{S}{\smtfwhy{$f'(x)<0$ trên $(-1;1)$.}}
    \smtfitem{c)}{Điểm cực đại là $x=-1$.}{Đ}{\smtfwhy{$f'$ đổi dấu từ $+$ sang $-$.}}
    \smtfitem{d)}{Giá trị cực tiểu bằng $2$.}{S}{\smtfwhy{$f(1)=-2$.}}
  \end{smtfsolution}
\end{smsolution}

\begin{smrealworldsol}[linhvuc=Kinh tế,mucdo=VDC,phan=3]{1}{Tối ưu lợi nhuận sản xuất.}
  \smphase{1}{MÔ HÌNH HÓA}{Thiết lập hàm lợi nhuận $P(x) = -x^2 + 5x - 8,75$. \smscore{0.25}}
  \smphase{2}{GIẢI TÍCH}{Đạt cực đại tại $x = -2,5$ (theo biến quy đổi). \smscore{0.50}}
  \smphase{3}{ĐỐI CHIẾU}{\smplaus{Biến $x$}{$-2,5$}{Trong $[-5;5]$}{ok} \smfinalsaq{-2,5}}
\end{smsolution}
\end{document}
```

### 6.2. Kịch bản Nâng cao (Tùy biến `strict=false`, `style=compact`, Token, Barem & Casio)
```latex
\documentclass[11pt,a4paper]{article}
\usepackage[theme=monochrome,style=compact,strict=false,resetpage=true]{vnsolmanual}

\smsetcolor{smRolePrimary}{RGB}{15,40,85}
\smsettext{trap}{CẢNH BÁO MẤT ĐIỂM}

\begin{document}
\smheader{203}{Đề ôn tập Barem & Casio}{Không có QR}{https://example.com/203}

\begin{smsolution}[mucdo=VDC,phan=4]{1}{Giải phương trình $\mathrm{e}^x = 2x + 1$.}
  \begin{smtwoways}{Cách 1: Khảo sát hàm}{Cách 2: Bấm máy Casio}
    \smstep{1}{Xét hàm}{$f(x) = \mathrm{e}^x - 2x - 1$. \smscore{0.50}}
    \smwaybreak
    \begin{smcasio}{fx-580VN X}
      \smcstep{1}{\smkey{SHIFT}\smshift{SOLVE}\smthen\smkey{=}}
      \smscreen{e^X-2X-1=0}{X=1.2564}
    \end{smcasio}
  \end{smtwoways}

  \begin{smtrap}{Quên kiểm tra nghiệm kép $x=0$}
    \smwrong[0.25]{Chỉ bấm máy tìm một nghiệm dương.}
    \smright{Chứng minh $f''(x) = \mathrm{e}^x > 0$ để kết luận tối đa 2 nghiệm.}
  \end{smtrap}

  \begin{smrubric}{1.0}
    \smrubrichead{Thang điểm chi tiết}
    \smrubricitem{0.50}{Tính $f'(x)$ và lập bảng biến thiên đúng.}
    \smrubricitem{0.50}{Chỉ ra đúng 2 nghiệm $x=0$ và $x \approx 1,26$.}
    \smrubricdeduct{0.25}{Thiếu kết luận tập nghiệm.}
  \end{smrubric}
  \smfinalessay{Phương trình có hai nghiệm $x=0$ và $x \approx 1,2564$.}
\end{smsolution}
\end{document}
```

---

## PHẦN 7: HƯỚNG DẪN TÙY BIẾN AN TOÀN, HOOKS & RANH GIỚI NỘI BỘ

### 7.1. Tùy biến An toàn
- Dùng `\smsetup{...}` trong preamble cho tùy chọn gói; dùng `\smsettoken{<key>}{<val>}` cho token hình học (`look=modern`); dùng `\smsetcolor{...}` cho màu sắc (không bị theme ghi đè); dùng `\smsettext{<key>}{<val>}` cho nhãn văn bản cố định.
- Có thể `\renewcommand` các trọng số `\smwNB`, `\smwTH`, `\smwVD`, `\smwVDC` hoặc số cột ma trận `\smkeymcqcols`, `\smkeytfcols`, `\smkeysaqcols`.

### 7.2. Ranh giới Internal Namespace (Do-Not-Touch)
Tuyệt đối tránh đặt trùng tên hoặc gọi trực tiếp:
- **Tiền tố nội bộ:** `\sm@*` (như `\sm@report`, `\sm@warn`, `\sm@fs`, `\sm@theme*`, `\sm@look@*`, `\sm@compact`, `\sm@rubriconly`, `\sm@ansreg`, `\sm@solcheck`, `\sm@bbtdraw`), `\smb@*` (bảng biến thiên), `\smtxt@*` (chỉ sửa qua `\smsettext`), `\smT@*` (chỉ sửa qua `\smsettoken`), `\smK@c` / `\smK@m`.
- **Bộ đếm & marks nội bộ:** `smexam`, `smstep`, `smtfcount`, `smstrat`, `smsim`, `\smcodemark`, `\smtitlemark`, `\smpartmark`, `\smqmark`.

---

## PHẦN 8: DANH MỤC CHẨN ĐOÁN, MÃ LỖI & XỬ LÝ SỰ CỐ (DIAGNOSTICS)

| Thông báo / Mã lỗi | Mức độ | Vị trí (`vnsolmanual.sty`) | Nguyên nhân gốc | Cách khắc phục |
| :--- | :---: | :--- | :--- | :--- |
| `[MEASURE] measure=... khong hop le` | `Warning` | `L111` | `measure=` khác `narrow` hoặc `wide`. | Dùng `measure=narrow` hoặc `measure=wide`. |
| `[TOKEN-KEY] Khong co token '...'` | `Error` | `L145` | Gọi `\smsettoken` với tên token không tồn tại. | Dùng đúng 16 token `R@s`..`F@h1`. |
| `[TEXT-KEY] Khong co nhan co dinh '...'` | `Error` | `L157` | Gọi `\smsettext` với khóa không tồn tại. | Truyền đúng tên sau `\smtxt@`. |
| `Khong tim thay unicode-math / T5 / newtxmath / font Times` | `Warning` | `L210, L222, L249, L251` | Thiếu gói phông tương ứng trên TeX Live. | Cài `vntex`, `newtx`, `tex-gyre` hoặc `unicode-math`. |
| `[NO-HEADER] smquickkey dat truoc \smheader` | `Warning` | `L560` | Đặt `smquickkey` trước khi gọi `\smheader`. | Gọi `\smheader{...}` trước `smquickkey`. |
| `[TF-VALUE] Gia tri Dung/Sai khong hop le` | `Error`/`Warn` (`strict`) | `L628` | Ký tự ngoài `{Đ,D,d,đ,T,t,1,S,s,F,f,0}`. | Truyền đúng `Đ` hoặc `S`. |
| `[SAQ-LEN] Dap so tra loi ngan dai hon 4 ky tu` | `Warning` | `L690` | Chuỗi đáp án `stsaq`/`\smkeysaq` > 4 ký tự. | Rút gọn về tối đa 4 ký tự. |
| `[SAQ-EMPTY] Dap so tra loi ngan de trong` | `Warning` | `L693, L1132` | Tham số đáp số để rỗng. | Nhập giá trị đáp số hợp lệ. |
| `[LEVEL] Muc do '...' khong hop le` | `Warning` | `L787` | `mucdo=` khác `NB`, `TH`, `VD`, `VDC`. | Sửa về 1 trong 4 mức chuẩn. |
| `[QNUM] So cau '...' khong phai so nguyen` | `Error`/`Warn` (`strict`) | `L794` | Đối số số câu trong `smsolution` không phải số nguyên. | Chỉ truyền số nguyên dương (ghi chú đặt ở `dang=`). |
| `[NO-PHAN] Cau N khong khai bao phan=1\|2\|3\|4` | `Warning` | `L798` | Thiếu `phan=` khi liên kết đang bật. | Thêm `phan=1\|2\|3\|4` vào `smsolution`. |
| `[ANS-DUP]` / `[ANS-MISSING]` / `[ANS-MISMATCH]` | `Warning` | `L1031, L1048, L1058` | Hai hộp chốt khác nhau / thiếu hộp chốt / lệch ma trận nhanh và hộp chốt. | Đồng bộ đáp án giữa `smquickkey` và `\smfinal*` rồi biên dịch 2 lượt. |
| `Tong cac moc barem (...) khac tong khai bao (...)` | `Warning` | `L1249` | Tổng điểm `\smrubricitem` $\ne$ tổng khai báo ở `smrubric`. | Chỉnh lại điểm các ý hoặc tổng điểm `smrubric`. |
| `[TF-ITEMS]` / `[TF-COUNT]` | `Error`/`Warn` & `Warn` | `L1548, L1584` | `smtfsolution` có > 4 ý hoặc < 4 ý. | Cung cấp đúng 4 `\smtfitem` (`a)`–`d)`). |
| `[IMMINI-TALL]` | `Warning` | `L1691` | Khối `\smimmini` cao hơn 1 trang. | Gói tự xếp hình xuống dưới; nên thu gọn hình. |
| `[BBT-LIST]` | `Error`/`Warn` (`strict`) | `L1932, L1936, L1941, L1948` | Sai số lượng mốc `x`, dấu `y'`, giá trị `y` hoặc vị trí `asym` trong `\smbbt`. | Đảm bảo $n \ge 2$ mốc `x`, $n-1$ dấu, $n+k$ giá trị `y`, `asym` nằm giữa $2..n-1$. |
| `[EXAM-CODE]` / `[EXAM-DUP]` | `Error`/`Warn` & `Warn` | `L2215, L2220, L2225` | Mã đề rỗng/chứa ký tự đặc biệt hoặc trùng mã đề trước. | Dùng mã đề chữ-số duy nhất (VD: `101`, `DE01`). |
| `[EXAM-ZERO]` / `[STRATEGY]` | `Error`/`Warn` & `Warn` | `L2308, L2349` | `smexamreport` tổng câu $= 0$ hoặc có $> 3$ thẻ `\smstrategy`. | Khai báo số câu $> 0$ và tối đa 3 `\smstrategy`. |
| `Khong biet theme` / `Khong biet style` | `Warning` | `L2512, L2570` | Giá trị `theme=` hoặc `style=` không hợp lệ. | Chọn đúng `theme` và `style` hỗ trợ. |

---

## PHẦN 9: NHẬT KÝ ĐỐI SOÁT SPEC vs. CODE & BẢO TOÀN ĐỘ KHỚP (RECONCILIATION LOG)

- **Đồng bộ với hồ sơ kiểm toán (`reviews/01`–`03`, `plans/02-decisions.md`):** Hệ thống token `smT@*` (`look=modern|classic`), bảng màu 4 theme đạt chuẩn tương phản 4.5:1 (`smHackText`, `smAnswerText`), thanh tab lề `thumbinset=0.25cm`, sổ đăng ký `.aux` (`[ANS-*]`), và chế độ `style=compact|rubriconly` khớp **100%** với mã nguồn [vnsolmanual.sty](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-03-20261122-solution-manuals/src/vnsolmanual.sty) (`v1.3`).
- **Ghi nhận kỹ thuật (`Code-Is-Truth`):** `strict` mặc định là `true` (`\sm@stricttrue` tại `L55`), nên các lỗi nghiêm trọng (`[TF-VALUE]`, `[QNUM]`, `[BBT-LIST]`, `[EXAM-CODE]`, `[EXAM-ZERO]`, `[TF-ITEMS]`) mặc định dừng biên dịch bằng `\PackageError`, và chỉ hạ xuống `\PackageWarning` khi bật `strict=false`.

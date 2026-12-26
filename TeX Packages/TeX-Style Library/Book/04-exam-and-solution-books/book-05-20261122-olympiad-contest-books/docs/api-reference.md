# TÀI LIỆU THAM CHIẾU API: `olympiadbook` (`book-05`)

> **Phạm vi:** Gói chế bản sách "Tuyển tập Đề thi Olympic & Học sinh giỏi" (`book-05-20261122-olympiad-contest-books`)  
> **Nguồn chân lý:** [olympiadbook.sty](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-05-20261122-olympiad-contest-books/src/olympiadbook.sty) (`2026/11/09 v2.1 Master Edition`)  
> **Tài liệu & Đánh giá tham chiếu:** [HuongDan_olympiadbook.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-05-20261122-olympiad-contest-books/docs/HuongDan_olympiadbook.md), [DanhGia_olympiadbook_2026-11-09_0952.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-05-20261122-olympiad-contest-books/reviews/DanhGia_olympiadbook_2026-11-09_0952.md), [DanhGiaLai_olympiadbook_2026-11-09_1223.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-05-20261122-olympiad-contest-books/reviews/DanhGiaLai_olympiadbook_2026-11-09_1223.md).

---

<!-- API-CANONICAL-MAP:START -->
> **Hồ sơ chuẩn hóa:** Mã dự án `book-05` · Gói/Lớp `olympiadbook` · Loại: Package (`.sty`) · Engine: LuaLaTeX / pdfLaTeX · Tiền tố API: Không tiền tố + `\OB...`

### Bảng Ánh xạ 9 Nhóm Chức năng Chuẩn (Canonical API Map)

| Nhóm chức năng chuẩn | Lệnh / Môi trường tương ứng trong gói |
| :--- | :--- |
| 1. Cấu hình động (`setup`) | `\settopicorder` |
| 2. Trang bìa / Đầu sách (`frontmatter` / `cover`) | `\makecover`, `\maketitlepage` |
| 3. Mở chương / Chủ đề / Đề thi (`opener`) | `examset`, `\partdescription` |
| 4. Mục tiêu / Yêu cầu cần đạt (`objectives`) | — |
| 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`) | `lemma`, `claim`, `\score` |
| 6. Ví dụ mẫu (`example`) | — |
| 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`) | `problem`, `probfigure`, `similarprob`, `\probfig` |
| 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`) | `solution`, `hint`, `markscheme`, `proofofclaim`, `\printallanswers`, `\printallsolutions`, `\printallhints`, `\OBifanswers` |
| 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`) | `remark`, `\printexamstats`, `\printtopicindex` |
<!-- API-CANONICAL-MAP:END -->

## PHẦN 1: TỔNG QUAN HỆ THỐNG, KIẾN TRÚC & QUICK START

### 1.1. Thông tin định danh
- **Tên gói:** `olympiadbook`
- **Phiên bản & Ngày phát hành:** `v2.1 (Master Edition)` (`2026/11/09`) `[Source: olympiadbook.sty :: \ProvidesPackage (L42)]`
- **Loại hệ thống:** **Loại C — Hệ thống Lai (Thiết kế Sách Olympic + Engine Luồng Ghi Nguyên văn `verbatim` + Bộ số học `expl3` kiểm tổng điểm & Bảng tra cứu chuyên đề/thống kê đề)**.
- **Phạm vi ứng dụng:** Biên soạn sách tuyển tập đề thi Olympic & Học sinh giỏi (`book` class), nơi đề thi nằm ở Phần 1 và lời giải/hướng dẫn/nhận xét/mở rộng được viết ngay dưới đề bài nhưng tự động định tuyến sang Phần 2 qua tệp phụ `<jobname>-ob-E-P-<loại><k>.tex` bằng **một thanh ghi `\newwrite` duy nhất** (mở/đóng từng bản ghi, không cạn file handle).

### 1.2. Yêu cầu Môi trường & Đồ thị Phụ thuộc
- **Engine hỗ trợ:**
  - **Khuyên dùng:** `XeLaTeX` hoặc `LuaLaTeX` (hỗ trợ đầy đủ UTF-8, `fontspec` + `unicode-math`).
  - **Hỗ trợ:** `pdfLaTeX` (yêu cầu `vntex` cho mã hóa `T5`; nếu thiếu phát cảnh báo `not5`).
- **Số lần biên dịch:** Tối thiểu **2 lượt** (để đồng bộ số trang `[Đề: x | Giải: y]` trong mục lục, `\printtopicindex`, `\printexamstats`, và các tham chiếu `\ref`).
- **Gói phụ thuộc cốt lõi:** `kvoptions`, `iftex`, `xcolor`, `geometry`, `etoolbox`, `pgfkeys`, `amsmath`, `amssymb`, `amsthm`, `mathtools`, `tikz` (`calc`, `shapes.geometric`), `tcolorbox` (`skins,breakable`), `verbatim`, `needspace`, `longtable`, `booktabs`, `hyperref`, `fontspec`/`unicode-math` (XeTeX/LuaTeX), `vntex`/`newtx`/`tgpagella`/`lmodern`/`helvet`/`courier` (pdfTeX).

### 1.3. Bản đồ Kiến trúc Mô-đun
`olympiadbook.sty` (1.898 dòng) được tổ chức thành 27 phân khu `0`–`26`:

| Phân khu | Vị trí | Vai trò & Giao diện Công khai chính |
| :--- | :--- | :--- |
| `0`–`7` | `L45-L471` | Tùy chọn gói (`kvoptions`), bảng thông báo song ngữ `vi`/`en`, font (`lm`/`pagella`/`none`), 4 theme màu, khổ giấy/bleed/cropmarks, thông tin sách (`\booktitle`, ...), `hyperref` |
| `8`–`14` | `L472-L1012` | Bộ đếm, kho dữ liệu `ob@d@*`, số học `expl3`, TikZ badges/sao/lục giác trang, header/footer, `\part*`, `\makecover`, `\maketitlepage`, `\tableofcontents` |
| `15`–`16` | `L1013-L1284` | Đề thi `examset`, bài toán `problem`, chuẩn hóa & gom danh sách chuyên đề |
| `17`–`20` | `L1285-L1540` | Luồng ghi nguyên văn (`verbatim`), bộ điều phối `cap`/`ren`/`skip`, `solution`, `hint`, `remark`, `extension`, `commentary`, `generalization`, `similarprob`, `lemma`, `claim`, `proofofclaim` |
| `21`–`22` | `L1541-L1607` | Hình cạnh văn bản `probfigure` / `\probfig`, mốc điểm `\score`, bảng thang điểm `markscheme` / `\markitem` |
| `23`–`26` | `L1608-L1898` | In lời giải `\printallanswers`/`\printallsolutions`/`\printallhints`, `\printtopicindex`, `\printexamstats`, `\settopicorder`, watermark `inline`, 24 macro toán Olympic |

### 1.4. Ví dụ Tối thiểu Chạy ngay (Minimal Working Example — MWE)
```latex
\documentclass[11pt,twoside]{book}
\usepackage[theme=navy,paper=17x24,lang=vi,mode=full]{olympiadbook}

\booktitle{Tuyển tập Đề thi Olympic Toán}
\bookauthor{Nhóm Tác giả}

\begin{document}
\makecover
\tableofcontents

\begin{examset}[nam=2025,kythi=VMO,thoigian={180 phút},tongdiem=20]{Đề thi chọn HSG Quốc gia}
  \begin{problem}[diem=7,dokho=4,chuyende={Số học, Bất đẳng thức},nguon={VMO 2025}]
    Tìm tất cả các số nguyên dương $n$ sao cho $n^2 + 1 \divides n^3 + 1$.
    \begin{hint}
      Chú ý hằng đẳng thức $n^3 + 1 = (n+1)(n^2-n+1)$.
    \end{hint}
    \begin{solution}
      Ta có $n^3 + 1 = n(n^2+1) - (n-1)$, suy ra $n^2 + 1 \divides n - 1$. \score{3.0}
      Vì $n \ge 1$ nên $n - 1 = 0 \Rightarrow n = 1$. \score{4.0}
    \end{solution}
  \end{problem}
\end{examset}

\part{Lời giải chi tiết}
\printallanswers
\printtopicindex
\printexamstats
\end{document}
```

---

## PHẦN 2: TÙY CHỌN KHỞI TẠO & CẤU HÌNH TOÀN CỤC (OPTIONS & CASCADE)

### 2.1. Bảng 100% Package Options
Tất cả tùy chọn xử lý bằng `kvoptions` (`prefix=OB@`). `[Source: olympiadbook.sty :: L51-L68]`

| Tên tùy chọn | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Tương tác với tùy chọn khác | Neo nguồn |
| :--- | :--- | :--- | :--- | :--- |
| `theme` | `enum`: `navy`, `crimson`, `emerald`, `monochrome` | `navy` | Bảng màu chủ đạo & nhấn (`ob@main`, `ob@accent`, `ob@gray`, `ob@rule`, `ob@tint`, `ob@tinta`). Sai báo lỗi `choice`. | `L51, L256-L286` |
| `paper` | `enum`: `17x24`, `b5`, `a4` | `17x24` | Khổ trang (`17x24cm`, `17.6x25cm`, `21x29.7cm`). Sai báo lỗi `choice`. | `L52, L329` |
| `lang` | `enum`: `vi`, `en` | `vi` | Ngôn ngữ nhãn giao diện & thông báo lỗi (`vi` / `en`). Sai báo lỗi `choice`. | `L53, L397-L438` |
| `font` | `enum`: `lm`, `pagella`, `none` | `lm` | Bộ phông chữ (`Latin Modern`, `TeX Gyre Pagella`, hoặc không nạp phông). | `L54, L183-L212` |
| `problemlabel` | `string` | Theo `lang` (`Bài`/`Problem`) | Ghi đè nhãn đứng trước số bài toán. | `L55` |
| `mode` | `enum`: `full`, `examonly`, `inline` | `full` | `full`: Đề ở Phần 1, Giải ở Phần 2. `examonly`: chỉ Phần 1, bỏ qua lời giải. `inline`: in lời giải ngay dưới đề + watermark bản nháp. | `L56, L170` |
| `binding` | `dim` ($\ge 0$) | `5mm` | Phần bù lề gáy (`bindingoffset`) cộng vào lề trong. Sai báo lỗi `badlen`. | `L57, L155` |
| `examstart` | `enum`: `new`, `right`, `flow` | `new` | Cách mở `examset` mới (`\clearpage`, `\cleardoublepage`, hoặc chảy nối tiếp). | `L58` |
| `print` | `bool`: `true`, `false` | `false` | Bật chế độ in ấn công nghiệp: quy đổi màu sang xám/CMYK, tắt khung/màu link `hyperref`. | `L60, L290-L294` |
| `printmodel` | `enum`: `gray`, `cmyk` | `gray` | Mô hình màu dùng cho `xcolor` khi `print=true`. | `L59` |
| `bleed` | `dim` ($\ge 0$) | `0pt` | Phần tràn lề cho nhà in (thường `3mm`). | `L61` |
| `cropmarks` | `bool`: `true`, `false` | `false` | Vẽ dấu xén góc trang (mở rộng trang PDF thêm `7mm` mỗi bên). | `L62` |
| `screen` | `bool`: `true`, `false` | `false` | Bản đọc màn hình: đổi `\cleardoublepage` thành `\clearpage` (không chèn trang trắng). | `L63, L368` |
| `fullref` | `bool`: `true`, `false` | `false` | Khi `true`, `\ref` tới bài toán và `\thelemma` kèm số đề (VD: `1.2`). | `L64, L1526` |
| `mathmacros` | `bool`: `true`, `false` | `true` | Nạp 24 macro toán Olympic (`\R`, `\N`, `\Z`, `\Q`, `\C`, `\Np`, `\Rp`, `\eps`, `\divides`, `\ndivides`, `\ang`, `\sumcyc`, `\prodcyc`, `\sumsym`, `\lcm`, `\ord`, `\rad`, `\sgn`, `\id`, `\equivmod`, `\nequivmod`...). | `L65, L1868-L1895` |
| `auxdir` | `string` | Rỗng | Thư mục chứa tệp phụ `-ob-*.tex` (thư mục phải tồn tại sẵn). | `L66` |
| `marks` | `bool`: `true`, `false` | `true` | Bật/tắt hiển thị mốc điểm `\score` ở lề ngoài. | `L67` |
| `tags` | `bool`: `true`, `false` | `true` | Bật/tắt hiển thị nhãn chuyên đề dưới tiêu đề bài toán. | `L68` |

---

## PHẦN 3: NỀN TẢNG HỆ THỐNG — DESIGN TOKENS (SSOT)

### 3.1. Bảng Màu 4 Theme (`ob@main`, `ob@accent`, `ob@gray`, `ob@rule`, `ob@tint`, `ob@tinta`)
`[Source: olympiadbook.sty :: L256-L294]`

| Token nội bộ | `navy` (Mặc định) | `crimson` | `emerald` | `monochrome` |
| :--- | :--- | :--- | :--- | :--- |
| `ob@main` | `#14274E` | `#7B1E2B` | `#0B5D4B` | `#111111` |
| `ob@accent` | `#B5883E` | `#8C9096` | `#C8702E` | `#6B6B6B` |
| `ob@gray` | `#5C6370` | `#5E5E63` | `#57625E` | `#4D4D4D` |
| `ob@rule` | `#B7BDCA` | `#C9C3C4` | `#B5C7C1` | `#BDBDBD` |
| `ob@tint` | `ob@main!7!white` | `ob@main!7!white` | `ob@main!8!white` | `black!6!white` |
| `ob@tinta` | `ob@accent!14!white` | `ob@accent!16!white` | `ob@accent!13!white` | `black!9!white` |

---

## PHẦN 4: MA TRẬN BAO PHỦ & TRA CỨU NHANH 100% PUBLIC API (QUICK INDEX)

| Symbol / Môi trường | Loại | Nhóm chức năng | Cú pháp rút gọn | Mô tả 1 dòng | File nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `theme`, `paper`, `lang`, `font`, `problemlabel`, `mode`, `binding`, `examstart`, `printmodel`, `print`, `bleed`, `cropmarks`, `screen`, `fullref`, `mathmacros`, `auxdir`, `marks`, `tags` | Package Option | Cấu hình | `\usepackage[theme=navy,mode=full]{olympiadbook}` | 18 tùy chọn khởi tạo giao diện, khổ giấy, chế độ & in ấn | `olympiadbook.sty` |
| `\OBifanswers` | Command | Điều kiện | `\OBifanswers{if-yes}{if-no}` | Rẽ nhánh theo trạng thái có in lời giải hay không | `olympiadbook.sty` |
| `\booktitle`, `\bookshorttitle`, `\booksubtitle`, `\bookauthor`, `\bookedition`, `\bookpublisher` | Command | Thông tin sách | `\booktitle{...}`, `\bookauthor{...}` | Khai báo siêu dữ liệu cho bìa và đầu/chân trang | `olympiadbook.sty` |
| `\partdescription`, `\part` | Command | Cấu trúc sách | `\partdescription{...}\part*[short]{title}` | Trang mở Phần kèm đồ họa vector và câu mô tả | `olympiadbook.sty` |
| `\makecover`, `\maketitlepage`, `\tableofcontents` | Command | Cấu trúc sách | `\makecover`, `\maketitlepage`, `\tableofcontents` | Trang bìa, bìa phụ và mục lục 2 cột `[Đề \| Giải]` | `olympiadbook.sty` |
| `examset`, `problem` | Environment | Đề thi & Bài | `\begin{examset}[keys]{t}...\end{examset}` | Đề thi và bài toán kèm mức độ, điểm, chuyên đề, nguồn | `olympiadbook.sty` |
| `solution`, `hint` | Environment | Lời giải | `\begin{solution}[title]...\end{solution}` | Ghi nguyên văn lời giải/hướng dẫn sang Phần 2 (hoặc in tại chỗ) | `olympiadbook.sty` |
| `remark`, `extension`, `commentary`, `generalization`, `similarprob` | Environment | Ghi chú mở rộng | `\begin{remark}[title]...\end{remark}` | Khung nhận xét, mở rộng, bình luận, tổng quát và bài tương tự | `olympiadbook.sty` |
| `lemma`, `claim`, `proofofclaim` | Environment | Chứng minh | `\begin{lemma}...\end{lemma}` | Bổ đề (theo bài), khẳng định (reset mỗi lời giải) & chứng minh | `olympiadbook.sty` |
| `probfigure`, `\probfig` | Env + Cmd | Đồ họa | `\begin{probfigure}[0.38]{tikz}...\end{probfigure}` | Dàn chữ bên trái và hình vẽ bên phải (không dùng float) | `olympiadbook.sty` |
| `\score`, `markscheme`, `\markitem` | Cmd + Env | Barem | `\score{1.0}`, `\begin{markscheme}\markitem{1.0}{...}\end{markscheme}` | Mốc điểm lề ngoài tự kiểm tổng và bảng thang điểm | `olympiadbook.sty` |
| `\printallanswers`, `\printallsolutions`, `\printallhints` | Command | Xuất Phần 2 | `\printallanswers` | In hướng dẫn, lời giải và ghi chú đã thu thập | `olympiadbook.sty` |
| `\printtopicindex`, `\printexamstats`, `\settopicorder` | Command | Thống kê | `\printtopicindex`, `\printexamstats` | Bảng tra cứu theo chuyên đề và bảng thống kê từng đề | `olympiadbook.sty` |
| `\R`, `\N`, `\Z`, `\Q`, `\C`, `\Np`, `\Rp`, `\eps`, `\divides`, `\ndivides`, `\ang`, `\sumcyc`, `\prodcyc`, `\sumsym`, `\lcm`, `\ord`, `\rad`, `\sgn`, `\id`, `\equivmod`, `\nequivmod` | Command | Macro toán | `\R`, `\divides`, `\ang{60}`, `\equivmod{a}{b}{m}` | 21 macro toán Olympic bật bởi `mathmacros=true` | `olympiadbook.sty` |

---

## PHẦN 5: ĐẶC TẢ CHI TIẾT PUBLIC API (DETAILED REFERENCE)

### 5.1. Cấu trúc Sách, Thông tin & Điều kiện (`0`–`14`)

#### `\OBifanswers`, `\booktitle`, `\bookshorttitle`, `\booksubtitle`, `\bookauthor`, `\bookedition`, `\bookpublisher`, `\partdescription`, `\part`, `\makecover`, `\maketitlepage`, `\tableofcontents`
- **Phân loại:** `Command`
- **Neo nguồn & Truy vết:** `[Source: olympiadbook.sty :: L173, L449-L454, L829-L1002]` | `[Spec: HuongDan_olympiadbook.md]`
- **Đặc tính TeX & Trạng thái:** `\OBifanswers` (`Expandable`); các lệnh còn lại (`Protected/Robust` • `Global Mutation`)

**Cú pháp đầy đủ**
```latex
\OBifanswers{<if-answers>}{<if-no-answers>}
\booktitle{<title>}       \bookshorttitle{<short>}   \booksubtitle{<sub>}
\bookauthor{<author>}     \bookedition{<edition>}   \bookpublisher{<publisher>}
\partdescription{<desc>}  \part*[short]{<title>}
\makecover                \maketitlepage            \tableofcontents
```
- `\part*`: Đặt trang mở Phần với đồ họa vector và số Phần in chìm; `\partdescription` đặt câu mô tả ngắn cho lần gọi `\part` ngay sau đó.
- `\makecover`: Cảnh báo `longcover` nếu nội dung bìa vượt vùng màu.
- `\tableofcontents`: Hiển thị mục lục kèm `[Đề: x | Giải: y]` (bấm được) khi `mode=full`, hoặc chỉ số trang đề khi `mode=examonly|inline`.

---

### 5.2. Đề thi, Bài toán & Luồng Lời giải (`15`–`20`)

#### `examset`
- **Phân loại:** `Environment` + `Key-Value Group` (`/ob/exam/*`)
- **Neo nguồn & Truy vết:** `[Source: olympiadbook.sty :: L1018-L1112]` | `[Spec: HuongDan_olympiadbook.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation` (tăng bộ đếm đề, lưu metadata `ob@d@*`, reset số bài)

**Cú pháp đầy đủ**
```latex
\begin{examset}[nam=<yr>, kythi=<contest>, thoigian=<time>, nguon=<src>, mota=<desc>, tenngan=<short>, tongdiem=<pts>]{<title>}
  ...
\end{examset}
```
- **Alias tiếng Anh:** `year`, `contest`, `time`, `source`, `desc`, `shorttitle`, `points`.
- **Xử lý dấu phẩy thập phân:** Hỗ trợ `tongdiem=20,5` không cần ngoặc nhọn `{20,5}` (nhờ `.unknown` kiểm tra `\ob@isdigits`).
- **Lỗi & Cảnh báo:** Lồng `examset` báo `nestexam`; đặt sau lệnh in lời giải báo `afterprint`; khóa lạ báo `badexamkey`; tổng điểm các bài lệch `tongdiem` báo `examtotal`; tên đề quá dài cho header báo `longtitle`.

---

#### `problem`
- **Phân loại:** `Environment` + `Key-Value Group` (`/ob/prob/*`)
- **Neo nguồn & Truy vết:** `[Source: olympiadbook.sty :: L1150-L1254]` | `[Spec: HuongDan_olympiadbook.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global Mutation`

**Cú pháp đầy đủ**
```latex
\begin{problem}[diem=<pts>, dokho=<0..5>, chuyende={<topic1, topic2>}, nguon=<src>]
  ...
\end{problem}
```
- **Alias tiếng Anh:** `points`, `difficulty`, `topics`, `source`. Hỗ trợ `diem=7,5` không cần ngoặc nhọn.
- **Lỗi & Cảnh báo:** Đặt ngoài `examset` báo `noexam`; lồng `problem` báo `nestprob`; `dokho` ngoài `0..5` báo `baddiff`; khóa lạ báo `badkey`.

---

#### `solution`, `hint`, `remark`, `extension`, `commentary`, `generalization`, `similarprob`, `lemma`, `claim`, `proofofclaim`
- **Phân loại:** `Environment`
- **Neo nguồn & Truy vết:** `[Source: olympiadbook.sty :: L1455-L1540]` | `[Spec: HuongDan_olympiadbook.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation` (khi `mode=full` và nằm ở cấp `problem`, ghi nguyên văn từng dòng ở mức ký tự `verbatim` ra tệp `<jobname>-ob-E-P-<loại><k>.tex`; không đặt chữ thừa cùng dòng sau `\end{...}` kẻo bị bỏ và báo `dropped`)

**Cú pháp đầy đủ**
```latex
\begin{hint}[<title>] ... \end{hint}
\begin{solution}[<title>] ... \end{solution}
\begin{remark}[<title>] ... \end{remark}
\begin{extension}[<title>] ... \end{extension}
\begin{commentary}[<title>] ... \end{commentary}
\begin{generalization}[<title>] ... \end{generalization}
\begin{similarprob}[tieude=<title>, dapso={<ans>}] ... \end{similarprob}
\begin{lemma} ... \end{lemma}
\begin{claim} ... \end{claim}
\begin{proofofclaim}[<title>] ... \end{proofofclaim}
```
- `similarprob` hỗ trợ khóa `tieude`/`title`, `dapso`/`ans` (hoặc truyền chuỗi tự do làm tiêu đề).
- `lemma` đánh số theo bài (`Bổ đề 1.1` hoặc `1.1.1` khi `fullref=true`); `claim` reset ở mỗi lời giải/hướng dẫn; `proofofclaim` kết thúc bằng $\diamondsuit$.

---

### 5.3. Đồ họa, Barem, Xuất Lời giải, Thống kê & Macro Toán (`21`–`26`)

#### `probfigure`, `\probfig`, `\score`, `markscheme`, `\markitem`, `\printallanswers`, `\printallsolutions`, `\printallhints`, `\printtopicindex`, `\printexamstats`, `\settopicorder`
- **Phân loại:** `Environment` (`probfigure`, `markscheme`) • `Command`
- **Neo nguồn & Truy vết:** `[Source: olympiadbook.sty :: L1225, L1550-L1831]` | `[Spec: HuongDan_olympiadbook.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation`

**Cú pháp đầy đủ**
```latex
\begin{probfigure}[<fig-ratio=0.38>]{<tikz-code>} <nội dung> \end{probfigure}
\probfig[<fig-ratio=0.38>]{<nội dung>}{<tikz-code>}
\score{<points>}
\begin{markscheme}
  \markitem{<points>}{<criterion>}
\end{markscheme}
\printallanswers
\printallsolutions
\printallhints
\settopicorder{<Topic A, Topic B, ...>}
\printtopicindex
\printexamstats
```
- `\score` và `\markitem` tự động cộng dồn điểm và đối chiếu với `diem` của `problem` ở cuối lời giải/bảng thang điểm (nếu lệch phát cảnh báo `sum`; nếu giá trị không phải số phát `badscore`/`badmark`).
- `\printallanswers`, `\printallsolutions`, `\printallhints` không in gì khi `mode=examonly` hoặc `mode=inline` (phát `skipans`). Nếu gọi trước khi có `examset`, phát `noexams`.

---

#### Nhóm 21 Macro Toán học Olympic (`mathmacros=true`, `L1871-L1895`)
Tất cả dùng `\providecommand*` (không ghi đè nếu người dùng đã tự định nghĩa) và thuộc loại `Expandable` / toán học:
`\R` ($\mathbb{R}$), `\N` ($\mathbb{N}$), `\Z` ($\mathbb{Z}$), `\Q` ($\mathbb{Q}$), `\C` ($\mathbb{C}$), `\Np` ($\mathbb{N}^*$), `\Rp` ($\mathbb{R}_{>0}$), `\eps` ($\varepsilon$), `\divides` ($\mid$), `\ndivides` ($\nmid$), `\ang{#1}` ($#1^\circ$), `\sumcyc`, `\prodcyc`, `\sumsym`, `\lcm`, `\ord`, `\rad`, `\sgn`, `\id`, `\equivmod{#1}{#2}{#3}`, `\nequivmod{#1}{#2}{#3}`.

---

## PHẦN 6: KỊCH BẢN PHỐI HỢP THỰC CHIẾN (COMPOSITIONAL WORKFLOW RECIPES)

### 6.1. Kịch bản Chuẩn (Production Workflow — Đề Olympic Đầy đủ + Lời giải 2 Cách + Thang điểm + Thống kê)
```latex
\documentclass[11pt,twoside]{book}
\usepackage[theme=emerald,paper=17x24,lang=vi,mode=full,fullref=true]{olympiadbook}

\booktitle{Tuyển tập Đề thi Olympic 2026}
\bookshorttitle{Olympic 2026}
\bookauthor{Nhóm Tác giả}

\begin{document}
\makecover
\maketitlepage
\tableofcontents

\partdescription{Các đề thi chọn đội tuyển cấp tỉnh và quốc gia.}
\part{Phần Đề thi}

\begin{examset}[nam=2025,kythi=VMO,thoigian={180 phút},tongdiem=14,tenngan={VMO 2025}]{Đề thi HSG Quốc gia 2025}
  \begin{problem}[diem=7,dokho=3,chuyende={Hình học, Bất đẳng thức},nguon={VMO}]
    \begin{probfigure}[0.35]{\draw (0,0) circle (1cm);}
      Cho đường tròn tâm $O$ bán kính $R$. Chứng minh...
    \end{probfigure}
    \begin{hint}
      Dùng bổ đề phương tích và bất đẳng thức AM-GM.
    \end{hint}
    \begin{solution}[Cách 1: Hình học thuần túy]
      \begin{lemma}\label{lem:pt}
        Phương tích từ $M$ đến $(O)$ bằng $OM^2 - R^2$.
      \end{lemma}
      Áp dụng Bổ đề~\ref{lem:pt}, ta có điều phải chứng minh. \score{7.0}
    \end{solution}
    \begin{remark}
      Bài toán còn mở rộng được cho hai đường tròn trực giao.
    \end{remark}
    \begin{similarprob}[dapso={$R\sqrt{2}$}]
      Tính độ dài đoạn tiếp tuyến khi $OM = R\sqrt{3}$.
    \end{similarprob}
  \end{problem}

  \begin{problem}[diem=7,dokho=5,chuyende={Số học}]
    Chứng minh tồn tại vô hạn số nguyên tố dạng $4k+3$.
    \begin{solution}
      \begin{claim}
        Mọi ước nguyên tố lẻ của $4M-1$ không thể đều có dạng $4t+1$.
      \end{claim}
      \begin{proofofclaim}
        Tích các số dạng $4t+1$ vẫn có dạng $4t+1$.
      \end{proofofclaim}
      \begin{markscheme}
        \markitem{3.0}{Xây dựng được số $N = 4p_1\cdots p_k - 1$.}
        \markitem{4.0}{Chứng minh tồn tại ước nguyên tố dạng $4t+3$.}
      \end{markscheme}
    \end{solution}
  \end{problem}
\end{examset}

\part{Lời giải chi tiết}
\printallanswers

\settopicorder{Số học, Hình học, Bất đẳng thức}
\printtopicindex
\printexamstats
\end{document}
```

### 6.2. Kịch bản Nâng cao (In Ấn Công nghiệp `print=true, bleed=3mm, cropmarks=true` & Nháp `mode=inline`)
```latex
\documentclass[11pt,twoside]{book}
\usepackage[theme=monochrome,print=true,printmodel=cmyk,bleed=3mm,cropmarks=true,mode=inline,mathmacros=false]{olympiadbook}

\begin{document}
\begin{examset}[nam=2026,kythi=TST,tongdiem={10,5}]{Đề kiểm tra đội tuyển}
  \begin{problem}[diem=10,5,dokho=4,chuyende={Tổ hợp}]
    Đếm số cách tô màu bảng $3 \times 3$.
    \begin{solution}
      Lời giải hiển thị ngay dưới đề kèm watermark bản nháp. \score{10.5}
    \end{solution}
    \begin{generalization}
      Tổng quát cho bảng $n \times n$.
    \end{generalization}
  \end{problem}
\end{examset}
\end{document}
```

---

## PHẦN 7: HƯỚNG DẪN TÙY BIẾN AN TOÀN, HOOKS & RANH GIỚI NỘI BỘ

- **Tùy biến an toàn:** Dùng Package Options (`theme`, `paper`, `lang`, `mode`, `print`, `bleed`, `cropmarks`, `screen`, `fullref`, `mathmacros`), các lệnh thông tin sách (`\booktitle`...), và `\settopicorder`.
- **Ranh giới Internal Namespace (Do-Not-Touch):** Không đặt trùng tên hoặc gọi trực tiếp:
  - Tiền tố nội bộ `\ob@*` (`\ob@main`, `\ob@accent`, `\ob@gray`, `\ob@rule`, `\ob@tint`, `\ob@tinta`, `\ob@d@*`, `\ob@wr`, `\ob@err`, `\ob@warn`, `\ob@info`, `\ob@env@*`, `\ob@r@*`), biến `expl3` `\g__ob_*` / `\l__ob_*`, cờ `\ifOB@*` / `\ifob@*`, hộp `ob@pbox`, `ob@hintbox`, `ob@solbody`, `ob@remarkbox`, `ob@markbox`.
  - Bộ đếm nội bộ `ob@e` (và `exam`, `problem` gắn với `examset`/`problem`).

---

## PHẦN 8: DANH MỤC CHẨN ĐOÁN, MÃ LỖI & XỬ LÝ SỰ CỐ (DIAGNOSTICS)

| Mã thông báo | Mức độ | Vị trí (`olympiadbook.sty`) | Nguyên nhân gốc | Cách khắc phục |
| :--- | :---: | :--- | :--- | :--- |
| `choice` | `Error` | `L142, L170, L286, L329, L438` | Sai giá trị enum cho `mode`, `theme`, `paper`, `lang`... | Truyền đúng giá trị hợp lệ. |
| `badlen` | `Error` | `L155` | Độ dài (`binding`, `bleed`) âm hoặc sai cú pháp. | Dùng độ dài không âm (VD: `3mm`). |
| `noclass` / `not5` / `nofont` | `Warning` | `L134, L190, L208, L227` | Không dùng class `book`, thiếu `vntex`, hoặc thiếu font Pagella. | Dùng `book`, cài `vntex`/`tgpagella` hoặc dùng XeLaTeX/LuaLaTeX. |
| `badscore` / `badmark` / `sum` | `Warning` | `L533, L571, L554` | Giá trị `\score`/`\markitem` không phải số hoặc tổng điểm lệch `diem` bài toán. | Nhập số hợp lệ và cân đối tổng điểm. |
| `badpts` / `examtotal` / `examtotaltext` | `Warning` | `L585, L604, L609` | Điểm bài không phải số, hoặc tổng điểm các bài lệch `tongdiem`. | Kiểm tra `diem` và `tongdiem`. |
| `longcover` / `longtitle` | `Warning` | `L921, L1053` | Tiêu đề bìa hoặc tên đề trên header quá dài. | Rút gọn `\booktitle`/`\booksubtitle` hoặc thêm `tenngan=`. |
| `badexamkey` / `badkey` / `baddiff` | `Error` & `Warning` | `L1034, L1036, L1167, L1181` | Khóa lạ trong `examset`/`problem` hoặc `dokho` ngoài `0..5`. | Dùng đúng khóa hợp lệ và `dokho` $\in [0..5]$. |
| `noexam` / `nestexam` / `nestprob` | `Error` | `L1116, L1256, L1257` | `problem` ngoài `examset`, hoặc lồng `examset`/`problem`. | Đóng môi trường cũ trước khi mở mới. |
| `afterprint` / `noexams` / `nofile` / `skipans` | `Warn`/`Info` | `L1126, L1729, L1629, L1737` | Đặt đề sau `\printall*`, thiếu đề, thiếu tệp phụ, hoặc đang ở `examonly`/`inline`. | Đặt `\printall*` sau các đề và biên dịch $\ge 2$ lần. |
| `userenv` / `userthm` / `dropped` | `Warn`/`Info` | `L1472, L1528, L1534, L1299` | Môi trường/định lý đã định nghĩa trước hoặc có chữ thừa sau `\end{...}` cùng dòng. | Tránh trùng tên và xuống dòng sau `\end{solution}`/`\end{hint}`. |

---

## PHẦN 9: NHẬT KÝ ĐỐI SOÁT SPEC vs. CODE & BẢO TOÀN ĐỘ KHỚP (RECONCILIATION LOG)

- **Đồng bộ 100%:** Toàn bộ 18 tùy chọn gói, 27 phân khu chức năng, cơ chế luồng ghi `verbatim` một thanh ghi `\newwrite`, đối chiếu tổng điểm `expl3`, và 21 macro toán Olympic trong [olympiadbook.sty](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-05-20261122-olympiad-contest-books/src/olympiadbook.sty) (`v2.1`) khớp hoàn toàn với tài liệu hướng dẫn [HuongDan_olympiadbook.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-05-20261122-olympiad-contest-books/docs/HuongDan_olympiadbook.md) và báo cáo kiểm toán [DanhGiaLai_olympiadbook_2026-11-09_1223.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-05-20261122-olympiad-contest-books/reviews/DanhGiaLai_olympiadbook_2026-11-09_1223.md).

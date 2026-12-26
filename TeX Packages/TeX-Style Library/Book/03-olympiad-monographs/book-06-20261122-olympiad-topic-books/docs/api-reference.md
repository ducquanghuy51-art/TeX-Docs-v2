# TÀI LIỆU THAM CHIẾU API: `vnolympiad` & `vnolympiad-geo` (`book-06`)

> **Phạm vi:** Gói thiết kế Sách Chuyên đề Olympic & Hệ thống Dựng hình Học (`book-06-20261122-olympiad-topic-books`)  
> **Nguồn chân lý:** [vnolympiad.sty](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-06-20261122-olympiad-topic-books/src/vnolympiad.sty) (`2026/11/16 v3.1.1`) và [vnolympiad-geo.sty](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-06-20261122-olympiad-topic-books/src/vnolympiad-geo.sty) (`2026/11/16 1.0.1`)  
> **Hồ sơ Thiết kế & Kiểm toán Tham chiếu:** `plans/plan-001`, `plans/plan-002`, `reviews/rev-001`–`rev-006`, `docs/geo-quickstart.md`, `docs/geo-migration.md`, `docs/compat-geo.md`.

---

<!-- API-CANONICAL-MAP:START -->
> **Hồ sơ chuẩn hóa:** Mã dự án `book-06` · Gói/Lớp `vnolympiad` & `vnolympiad-geo` · Loại: Package (`.sty`) · Engine: LuaLaTeX / pdfLaTeX · Tiền tố API: `\olymp...`

### Bảng Ánh xạ 9 Nhóm Chức năng Chuẩn (Canonical API Map)

| Nhóm chức năng chuẩn | Lệnh / Môi trường tương ứng trong gói |
| :--- | :--- |
| 1. Cấu hình động (`setup`) | `\olympsetup` |
| 2. Trang bìa / Đầu sách (`frontmatter` / `cover`) | `\olymptitlepage`, `\olympfrontmatter`, `\olymplistoftheorems` |
| 3. Mở chương / Chủ đề / Đề thi (`opener`) | `\olympsection` |
| 4. Mục tiêu / Yêu cầu cần đạt (`objectives`) | — |
| 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`) | `claim`, `\listoftheorems` |
| 6. Ví dụ mẫu (`example`) | — |
| 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`) | `olympproblem`, `\olympexercises` |
| 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`) | `proof`, `subproof`, `keyestimate`, `\exhint` |
| 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`) | `techniqueatlas`, `\olympgeocheck` |
<!-- API-CANONICAL-MAP:END -->

## PHẦN 1: TỔNG QUAN HỆ THỐNG, KIẾN TRÚC & QUICK START

### 1.1. Thông tin định danh
- **Tên gói chính:** `vnolympiad` (`2026/11/16 v3.1.1` — `expl3 core`) `[Source: vnolympiad.sty :: L12]`
- **Gói giao diện hình học phụ trợ:** `vnolympiad-geo` (`2026/11/16 1.0.1` — `fastgeo >= 2.4` front end, tự động nạp khi `geo=fastgeo` hoặc `geo=auto` nếu có `fastgeo-draw.sty`). `[Source: vnolympiad-geo.sty :: L14, vnolympiad.sty :: L210-L228]`
- **Loại hệ thống:** **Loại C — Hệ thống Lai (Thiết kế Sách Chuyên đề Olympic + Backend Tính toán Hình học `fastgeo` 16 chữ số / `pgf` + Luồng Lời giải / Bảng tra cứu chuyên đề)**.
- **Phạm vi ứng dụng:** Biên soạn sách chuyên đề Olympic (Bất đẳng thức, Phương trình hàm, Hình học phẳng, Số học, Tổ hợp): hệ thống định lý/bổ đề/chứng minh (`dinhly`, `bode`, `menhde`, `hequa`, `dinhnghia`, `chungminh`, `claim`, `subproof`), khối tư duy (`motivation`, `postmortem`, `feqlist`, `keyestimate`, `construction`, `techniqueatlas`), bài tập có lời giải ẩn/hiện/tại chỗ (`olympex`), và 28+ lệnh dựng hình học phẳng chính xác (`\olympcircumcenter`, `\olympincenter`, `\olymptangentpoints`, `\olympradicalaxis`, `\olympsimson`...).

### 1.2. Yêu cầu Môi trường & Đồ thị Phụ thuộc
- **Engine hỗ trợ:** `XeLaTeX`, `LuaLaTeX` (khuyến nghị), hoặc `pdfLaTeX` (phát hiện qua `expl3` `\sys_if_engine_*`).
- **Gói phụ thuộc cốt lõi:**
  - `vnolympiad.sty`: `expl3`, `l3keys2e` / LaTeX2e `\ProcessKeyOptions`, `xcolor`, `geometry`, `amsmath`, `amssymb`, `amsthm`, `mathtools`, `tikz`, `tcolorbox` (`skins,breakable`), `fancyhdr`, `enumitem`, `booktabs`, `longtable`, `hyperref`, `microtype` (nếu có).
  - `vnolympiad-geo.sty`: Yêu cầu `vnolympiad` đã nạp trước và `fastgeo-draw` (`fastgeo >= 2.4`, kiểm tra `\GeoRequireVersion{2.4}`).

### 1.3. Bản đồ Kiến trúc Mô-đun
| Tệp nguồn | Vai trò & Thành phần chính |
| :--- | :--- |
| [vnolympiad.sty](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-06-20261122-olympiad-topic-books/src/vnolympiad.sty) | Tùy chọn `l3keys` (`theme`, `mode`, `geo`, `palette`...), bảng màu, cấu trúc `olympsection`/`olympsubsection`/`olymptitlepage`/`olymptableofcontents`, định lý (`dinhly`, `bode`, `menhde`, `hequa`, `dinhnghia`, `chungminh`, `claim`, `subproof`, `nhanxet`), toán & ký hiệu (`\olympord`..`\olympsym`), hình học chế độ TikZ (`\olymppoint`..`\olympngon`), khối chuyên đề (`olympproblem`, `motivation`, `postmortem`, `feqlist`, `keyestimate`, `construction`, `techniqueatlas`), bài tập (`olympex`, `\olympexercises`, `\exhint`), ký hiệu (`olympnotation`), tài liệu tham khảo (`olympbib`), bảng tra (`olympquickref`). |
| [vnolympiad-geo.sty](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-06-20261122-olympiad-topic-books/src/vnolympiad-geo.sty) | Theme `vnolympiad` cho `fastgeo`, môi trường `olympgeofigure`, `\olympgeocheck`, `\olympimport`, ghi đè 7 lệnh dựng hình cơ bản sang backend `fastgeo` 16 chữ số, và bổ sung 20 lệnh dựng hình nâng cao (`\olympmidpoint`, `\olympcentroid`, `\olympincenter`, `\olympexcenter`, `\olympreflect`, `\olymppointreflect`, `\olympinvert`, `\olympintersect*`, `\olymptangentpoints`, `\olympperp`, `\olympparallel`, `\olympbisector`, `\olympradicalaxis`, `\olympsimson`, `\olympsteiner`, `\olympstraight`, `\olympsegment`, `\olympextline`, `\olympequal`, `\olympparallelmark`, `\olymplabelauto`). |

### 1.4. Ví dụ Tối thiểu Chạy ngay (Minimal Working Example — MWE)
```latex
\documentclass[11pt,a4paper]{book}
\usepackage[theme=egmo,mode=full,geo=tikz]{vnolympiad}

\begin{document}
\olympmainmatter
\olympsection{Phương pháp Bất đẳng thức}

\begin{dinhly}[Bất đẳng thức AM-GM]\label{thm:amgm}
  Với mọi $a, b \ge 0$, ta có $\frac{a+b}{2} \ge \sqrt{ab}$.
\end{dinhly}

\begin{olympproblem}{IMO Shortlist}
  Chứng minh rằng $\olympcyc \frac{a}{b+c} \ge \frac{3}{2}$ với $a,b,c > 0$.
\end{olympproblem}

\begin{motivation}
  Áp dụng bất đẳng thức Cauchy-Schwarz dạng Engel.
\end{motivation}

\olympexercises
\begin{olympex}[level=2,source={Olympic 30/4}]
  Tìm giá trị nhỏ nhất của $P = x + \frac{1}{x}$ với $x > 0$.
  \exhint{Áp dụng Định lý~\ref{thm:amgm}.}
  \begin{proof}
    Ta có $x + \frac{1}{x} \ge 2\sqrt{x \cdot \frac{1}{x}} = 2$.
  \end{proof}
\end{olympex}
\end{document}
```

---

## PHẦN 2: TÙY CHỌN KHỞI TẠO & CẤU HÌNH TOÀN CỤC (OPTIONS & CASCADE)

### 2.1. Bảng 100% Package Options (`l3keys`: `vnolympiad`)
Xử lý qua `\ProcessKeyOptions[vnolympiad]`. Sau khi nạp gói, các tùy chọn đánh dấu **Khóa (Locked)** sẽ phát cảnh báo `locked` nếu gọi lại trong `\olympsetup{...}`. `[Source: vnolympiad.sty :: L178-L204]`

| Tên tùy chọn | Kiểu / Giá trị hợp lệ | Mặc định | Khóa sau nạp? | Tác dụng & Tương tác | Neo nguồn |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `theme` | `enum`: `egmo`, `springer`, `aops`, `classicbw` | `egmo` | Có | Chọn bộ màu chủ đề. `classicbw` bật `bw` và tắt `pagecolor`. | `L153-L164, L187, L199` |
| `palette` | `keyval`: `navy=...`, `crimson=...`, `teal=...`, `slate=...`, `ivory=...`, `cream=...` | `{}` | Có | Ghi đè từng màu trong theme bằng cú pháp `<model>:<value>` (VD: `RGB:18,42,78`, `gray:0.3`). | `L144-L177, L183` |
| `mode` | `enum`: `full`, `examonly`, `inline` | `full` | Không | Điều khiển hiển thị gợi ý/lời giải trong `olympex`. | `L70, L188` |
| `pagecolor` / `nopagecolor` | `bool` (`true` mặc định cho `pagecolor`) | `false` | Có | Bật/tắt màu nền trang `olIvory` (bị tắt khi `theme=classicbw`). | `L91, L189-L191, L320` |
| `shortnames` | `bool` | `true` | Có | Cấp tên viết tắt `\ord`, `\lcm`, `\vp`, `\legendre`, `\pow`, `\radaxis`, `\crossratio`, `\directedangle`, `\cyc`, `\sym`, `\listoftheorems` nếu chưa bị gói khác định nghĩa. | `L119, L180, L728-L738, L1455` |
| `thmbody` | `choice`: `italic`, `upright` | `italic` | Không | Kiểu chữ thân hộp định lý (`dinhly`, `bode`, `menhde`, `hequa`). | `L184-L185` |
| `geo` | `enum`: `tikz`, `fastgeo`, `auto` | `tikz` | Có | `tikz`: dùng PGF/TikZ nội tại. `fastgeo`: bắt buộc nạp `vnolympiad-geo` (lỗi `geo-missing` nếu thiếu `fastgeo-draw.sty`). `auto`: nạp nếu có, không thì fallback `tikz`. | `L97, L181, L210-L228` |
| `geo-degenerate` | `enum`: `error`, `warn` | `error` | Không | Chính sách khi cấu hình hình học suy biến (`\olympgeocheck` và `on-error` trong `olympgeofigure`). | `L112, L182, L208` |

### 2.2. Lệnh Cấu hình Toàn cục: `\olympsetup{...}`
- **Cú pháp:** `\olympsetup{<key=val, ...>}` `[Source: vnolympiad.sty :: L204]`
- Cho phép thay đổi các khóa **chưa khóa** (`mode`, `thmbody`, `geo-degenerate`) sau khi nạp gói; các khóa đã khóa (`theme`, `palette`, `pagecolor`, `shortnames`, `geo`) sẽ phát cảnh báo `locked` và giữ nguyên giá trị lúc nạp.

---

## PHẦN 3: NỀN TẢNG HỆ THỐNG — DESIGN TOKENS (SSOT)

### 3.1. Bảng Màu 4 Theme (`vnolympiad / palette`)
`[Source: vnolympiad.sty :: L153-L164, L320-L336]`

| Token màu | `egmo` (Mặc định) | `springer` | `aops` | `classicbw` |
| :--- | :--- | :--- | :--- | :--- |
| `olNavy` | `RGB(18,42,78)` | `RGB(18,36,66)` | `RGB(0,60,110)` | `gray(0)` |
| `olCrimson` | `RGB(155,25,40)` | `RGB(140,100,10)` | `RGB(214,64,20)` | `gray(0.33)` |
| `olTeal` | `RGB(0,105,110)` | `RGB(66,92,120)` | `RGB(0,120,108)` | `gray(0.45)` |
| `olSlate` | `RGB(55,65,81)` | `RGB(58,58,66)` | `RGB(38,50,68)` | `gray(0.22)` |
| `olIvory` | `RGB(252,251,247)` | `RGB(255,254,250)` | `RGB(255,255,255)` | `gray(1)` |
| `olCream` | `RGB(250,245,232)` | `RGB(250,246,234)` | `RGB(238,247,252)` | `gray(1)` |

### 3.2. Quy ước Hình học, Tọa độ & Độ chính xác (`vnolympiad-geo`)
- **Hệ tọa độ & Đơn vị:** Mặt phẳng Euclid 2D $(x, y)$. Các tham số kích thước ký hiệu (mm) được quy đổi sang đơn vị tọa độ theo `|\pgfpointtransformed{\pgfpointxy{1}{0}}|` (tự bù `scale=`, `rotate=`). `[Source: vnolympiad-geo.sty :: L90-L91]`
- **Độ chính xác tính toán:**
  - Chế độ `tikz`: Tính trực tiếp bằng `pgfmath`; kiểm tra thẳng hàng bằng ngưỡng `0.002` (nếu nhỏ hơn báo `\PackageError` trong `\olympcircumcircle`). `[Source: vnolympiad.sty :: L786-L793]`
  - Chế độ `fastgeo`: Tính bằng `fastgeo` độ chính xác **16 chữ số** rồi xuất thành `\coordinate` TikZ. Khi nhập tọa độ TikZ qua `\olympimport`, độ chính xác nhập khoảng `1.5e-5 pt / unit`; nếu đơn vị `< 0.05cm` sẽ phát cảnh báo `geo-small-unit`. `[Source: vnolympiad-geo.sty :: L87-L98]`
- **Tham số góc:** Tính bằng **độ (`deg`)** (ví dụ `\olympngon` mặc định góc đỉnh đầu `90` độ qua `\olympngonat[#1]{90}{#2}{#3}{#4}`).

---

## PHẦN 4: MA TRẬN BAO PHỦ & TRA CỨU NHANH 100% PUBLIC API (QUICK INDEX)

| Symbol / Môi trường | Loại | Nhóm chức năng | Cú pháp rút gọn | Mô tả 1 dòng | File nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `theme`, `palette`, `mode`, `pagecolor`, `nopagecolor`, `shortnames`, `thmbody`, `geo`, `geo-degenerate` | `l3keys` Option | Cấu hình | `\usepackage[theme=egmo,geo=fastgeo]{vnolympiad}` | Tùy chọn khởi tạo giao diện, chế độ và backend hình học | `vnolympiad.sty` |
| `\olympsetup` | Command | Cấu hình | `\olympsetup{mode=examonly}` | Cập nhật các khóa chưa bị khóa sau khi nạp gói | `vnolympiad.sty` |
| `\olTrack`, `\bm`, `\olympboxskip`, `\olympboxskipminor` | Cmd + Token | Typography | `\olTrack{TEXT}`, `\bm{x}` | Giãn chữ tracking, in đậm toán và khoảng đệm hộp | `vnolympiad.sty` |
| `\olympsection`, `\olympsubsection`, `\olympshorttitle`, `\olympmonograph`, `\olymptitlepage`, `\olympfrontmatter`, `\olympmainmatter`, `\olymptableofcontents`, `\olymplistoftheorems` (`\listoftheorems`) | Command | Cấu trúc sách | `\olympsection{title}`, `\olymptitlepage[pdf]{...}` | Phân cấp mục, trang bìa chuyên đề, mục lục & danh sách định lý | `vnolympiad.sty` |
| `dinhly`, `bode`, `menhde`, `hequa`, `dinhnghia`, `chungminh`, `proof`, `claim`, `resetclaim`, `subproof`, `nhanxet` | Env + Cmd | Lý thuyết | `\begin{dinhly}[t]...\end{dinhly}` | Hệ thống định lý, bổ đề, chứng minh, khẳng định & nhận xét | `vnolympiad.sty` |
| `\olympord` (`\ord`), `\olymplcm` (`\lcm`), `\olympvp` (`\vp`), `\olymplegendre` (`\legendre`), `\olymppow` (`\pow`), `\olympradaxis` (`\radaxis`), `\olympcrossratio` (`\crossratio`), `\olympdirectedangle` (`\directedangle`), `\olympcyc` (`\cyc`), `\olympsym` (`\sym`) | Command | Ký hiệu toán | `\vp[2](n)`, `\legendre{a}{p}`, `\crossratio{A}{B}{C}{D}` | 10 ký hiệu toán Olympic (kèm tên ngắn khi `shortnames=true`) | `vnolympiad.sty` |
| `\olymppoint`, `\olympright`, `\olympangle`, `\olympcircumcenter`, `\olymporthocenter`, `\olympfoot`, `\olympcircumcircle` | Command | Hình học lõi | `\olympcircumcenter{A}{B}{C}{O}` | 7 lệnh dựng & vẽ hình học cơ bản (TikZ hoặc `fastgeo`) | `vnolympiad.sty`, `vnolympiad-geo.sty` |
| `\olympimmini`, `olympfigure`, `\olympcaption`, `olympplot`, `\olymptangent`, `\olympcobweb` | Env + Cmd | Đồ họa & Giải tích | `\olympimmini{text}{fig}`, `\olympcobweb{f}{x0}{n}` | Dàn 2 cột, khung hình, vẽ đồ thị tiếp tuyến & mạng nhện | `vnolympiad.sty` |
| `\olympgrid`, `\olympgridmod`, `\olympbrick`, `\olympngon`, `\olympngonat`, `\olympngonlabel` | Command | Tổ hợp | `\olympgrid{m}{n}{cells}`, `\olympngon{O}{R}{n}` | Vẽ bảng lưới, bàn cờ, gạch lát & đa giác đều $n$ cạnh | `vnolympiad.sty` |
| `olympproblem`, `motivation`, `\walkstep`, `postmortem`, `feqlist`, `\feqsub`, `keyestimate`, `construction`, `\conbound`, `\conattain`, `\conconclude`, `techniqueatlas`, `\atlasrow` | Env + Cmd | Khối chuyên đề | `\begin{olympproblem}[keys]{src}...\end{olympproblem}` | Các khối phân tích bài toán Olympic theo chuyên đề | `vnolympiad.sty` |
| `olympex`, `\olympexercises`, `\exhint`, `\printolympguide` | Env + Cmd | Bài tập | `\begin{olympex}[level=3,source=...]\exhint{...}\end{olympex}` | Bài tập rèn luyện có độ khó, gợi ý và hướng dẫn sử dụng | `vnolympiad.sty` |
| `olympnotation`, `\notation`, `\notationgroup`, `olympbib`, `\olympbibitem`, `olympquickref`, `\qz`, `\qend` | Env + Cmd | Phụ lục | `\begin{olympnotation}\notation{x}{...}\end{olympnotation}` | Bảng ký hiệu, tài liệu tham khảo & bảng tra cứu nhanh | `vnolympiad.sty` |
| `olympgeofigure`, `\olympgeocheck`, `\olympimport` | Env + Cmd | `fastgeo` Core | `\begin{olympgeofigure}...\end{olympgeofigure}` | Môi trường hình `fastgeo`, kiểm tra suy biến & nhập tọa độ | `vnolympiad-geo.sty` |
| `\olympmidpoint`, `\olympcentroid`, `\olympincenter`, `\olympexcenter`, `\olympreflect`, `\olymppointreflect`, `\olympinvert`, `\olympintersect`, `\olympintersectlc`, `\olympintersectcc`, `\olymptangentpoints`, `\olympperp`, `\olympparallel`, `\olympbisector`, `\olympradicalaxis`, `\olympsimson`, `\olympsteiner` | Command | Dựng hình `fastgeo` | `\olympincenter{A}{B}{C}{I}`, `\olymptangentpoints{P}{O}{R}{T1}{T2}` | 17 phép dựng hình Euclid chính xác 16 chữ số | `vnolympiad-geo.sty` |
| `\olympstraight`, `\olympsegment`, `\olympextline`, `\olympequal`, `\olympparallelmark`, `\olymplabelauto` | Command | Vẽ & Ký hiệu `fastgeo` | `\olympsegment{A}{B}`, `\olympequal[2]{A}{B}{C}{D}` | Vẽ đường thẳng, đoạn thẳng, ký hiệu bằng/song song & nhãn tự động | `vnolympiad-geo.sty` |

---

## PHẦN 5: ĐẶC TẢ CHI TIẾT PUBLIC API (DETAILED REFERENCE)

### 5.1. Cấu trúc Sách, Chữ & Định lý (`vnolympiad.sty`)

#### `\olTrack`, `\bm`, `\olympboxskip`, `\olympboxskipminor`, `\olympsection`, `\olympsubsection`, `\olympshorttitle`, `\olympmonograph`, `\olymptitlepage`, `\olympfrontmatter`, `\olympmainmatter`, `\olymptableofcontents`, `\olymplistoftheorems` (`\listoftheorems`)
- **Phân loại:** `Command` + `Token`
- **Neo nguồn & Truy vết:** `[Source: vnolympiad.sty :: L289-L395, L477-L606, L1354-L1455]` | `[Spec: plans/plan-001, reviews/rev-001, rev-002]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation`

**Cú pháp đầy đủ**
```latex
\olTrack{<text>}      \bm{<math>}
\olympshorttitle{<short-title>}
\olympmonograph[<opts>]{<title>}{<subtitle>}{<author>}{<year>}{<edition>}
\olymptitlepage[<pdf-title>]
\olympfrontmatter     \olympmainmatter
\olymptableofcontents \olymplistoftheorems
\olympsection{<title>}
\olympsubsection{<title>}
```

---

#### `dinhly`, `bode`, `menhde`, `hequa`, `dinhnghia`, `chungminh`, `proof`, `claim`, `resetclaim`, `subproof`, `nhanxet`
- **Phân loại:** `Environment` + `Command` (`\resetclaim`)
- **Neo nguồn & Truy vết:** `[Source: vnolympiad.sty :: L526-L703]` | `[Spec: reviews/rev-002]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation`

**Cú pháp đầy đủ**
```latex
\begin{dinhly}[<title>] ... \end{dinhly}
\begin{bode}[<title>] ... \end{bode}
\begin{menhde}[<title>] ... \end{menhde}
\begin{hequa}[<title>] ... \end{hequa}
\begin{dinhnghia}[<title>] ... \end{dinhnghia}
\begin{chungminh}[<title>] ... \end{chungminh}   % \begin{proof}[<title>] cũng được ánh xạ sang chungminh
\begin{claim} ... \end{claim}                    % tự reset theo olthm; hoặc dùng \resetclaim
\begin{subproof}[<title>] ... \end{subproof}     % kết thúc bằng \triangle màu olTeal
\begin{nhanxet}[<title>] ... \end{nhanxet}
```

---

### 5.2. Ký hiệu Toán, Đồ họa Giải tích & Tổ hợp (`vnolympiad.sty`)

#### Ký hiệu Toán Olympic (`L710-L738`)
- `\olympord` (`\ord`), `\olymplcm` (`\lcm`), `\olympvp` (`\vp`), `\olymplegendre` (`\legendre`), `\olymppow` (`\pow`), `\olympradaxis` (`\radaxis`), `\olympcrossratio` (`\crossratio`), `\olympdirectedangle` (`\directedangle`), `\olympcyc` (`\cyc`), `\olympsym` (`\sym`).
- Khi `shortnames=true` (mặc định), gói chỉ tạo bí danh ngắn nếu tên đó chưa bị định nghĩa trước; nếu đã tồn tại, gói giữ nguyên định nghĩa cũ và phát `PackageWarning`.

---

#### `\olympimmini`, `olympfigure`, `\olympcaption`, `olympplot`, `\olymptangent`, `\olympcobweb`, `\olympgrid`, `\olympgridmod`, `\olympbrick`, `\olympngon`, `\olympngonat`, `\olympngonlabel`
- **Phân loại:** `Command` + `Environment`
- **Neo nguồn & Truy vết:** `[Source: vnolympiad.sty :: L819-L996]` | `[Spec: reviews/rev-003]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local/Global Mutation`

**Cú pháp đầy đủ**
```latex
\olympimmini[<fig-ratio=0.44>]{<left-text>}{<right-fig>}
\begin{olympfigure}{<caption>} ... \end{olympfigure}
\olympcaption{<caption>}

\begin{olympplot}[<axis-opts>]
  \olymptangent[<style>]{<f(x)>}{<f'(x)>}{<x0>}{<dx-left>}{<dx-right>}
  \olympcobweb[<style>]{<f(x)>}{<x0>}{<steps>=1..N}   % steps < 1 báo \PackageError
\end{olympplot}

\olympgrid[cell=..., chess, swap, dark=..., light=..., font=...]{<rows>}{<cols>}{<cell-specs>}
\olympgridmod[<grid-opts>]{<rows>}{<cols>}{<mod-expr>}
\olympbrick[<opts>]{<row>}{<col>}{<h>}{<w>}
\olympngonat[<style=gvertex>]{<start-deg>}{<center>}{<radius>}{<n>}
\olympngon[<style=gvertex>]{<center>}{<radius>}{<n>}   % start-deg = 90
```

---

### 5.3. Khối Chuyên đề, Bài tập & Phụ lục (`vnolympiad.sty`)

#### `olympproblem`, `motivation`, `\walkstep`, `postmortem`, `feqlist`, `\feqsub`, `keyestimate`, `construction`, `\conbound`, `\conattain`, `\conconclude`, `techniqueatlas`, `\atlasrow`, `olympex`, `\olympexercises`, `\exhint`, `\printolympguide`, `olympnotation`, `\notation`, `\notationgroup`, `olympbib`, `\olympbibitem`, `olympquickref`, `\qz`, `\qend`
- **Phân loại:** `Environment` + `Command`
- **Neo nguồn & Truy vết:** `[Source: vnolympiad.sty :: L1035-L1570]` | `[Spec: plans/plan-001, reviews/rev-003]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Global/Local Mutation`

**Cú pháp đầy đủ**
```latex
\begin{olympproblem}[mohs=<num>, stars=<1..5>, tag={<topic>}]{<source>} ... \end{olympproblem}
\begin{motivation}[<title>] \walkstep{<title>}{<body>} \end{motivation}
\begin{postmortem}[<title>] ... \end{postmortem}
\begin{feqlist}[<eq=P(x,y)>] \feqsub[<label>]{<substitution>}{<result>} \end{feqlist}
\begin{keyestimate}{<title>} ... \end{keyestimate}
\begin{construction}{<title>}
  \conbound[<title>]{<body>}
  \conattain[<title>]{<body>}
  \conconclude{<body>}
\end{construction}
\begin{techniqueatlas}{<title>} \atlasrow{<name>}{<when>}{<core>} \end{techniqueatlas}

\olympexercises[<title=Bài tập rèn luyện>]
\begin{olympex}[level=<1..5>, source={<src>}]
  <Đề bài>
  \exhint{<gợi ý>}
  \begin{proof} <lời giải> \end{proof}   % tự động ẩn/chuyển cuối/in tại chỗ theo mode=
\end{olympex}

\printolympguide
\begin{olympnotation} \notationgroup{<grp>} \notation{<sym>}{<desc>} \end{olympnotation}
\begin{olympbib} \olympbibitem{<key>}{<author>}{<title>}{<info>} \end{olympbib}
\begin{olympquickref} \qz ... \qend \end{olympquickref}
```

---

### 5.4. Hình học Chính xác `fastgeo` & Tương thích TikZ (`vnolympiad-geo.sty` & `vnolympiad.sty`)

#### `olympgeofigure`, `\olympgeocheck`, `\olympimport`
- **Phân loại:** `Environment` (`olympgeofigure`) • `Command` (`\olympgeocheck`, `\olympimport`)
- **Neo nguồn & Truy vết:** `[Source: vnolympiad-geo.sty :: L60-L82, L210]` | `[Spec: plans/plan-002, docs/geo-quickstart.md]`
- **Đặc tính TeX & Trạng thái:** `Protected/Robust` • `Local/Global Mutation` (`olympgeofigure` bọc `\geofigure[theme=vnolympiad,#1]` và áp dụng chính sách `geo-degenerate`)

**Cú pháp đầy đủ**
```latex
\begin{olympgeofigure}[<tikz-opts>]
  ...
\end{olympgeofigure}
\olympgeocheck{<fastgeo-id>}{<description>}
\olympimport{<tikz-coord-id>}
```

---

#### 7 Lệnh Hình học Cơ bản (Dùng được ở cả `geo=tikz` lẫn `geo=fastgeo`)
- **Neo nguồn:** `[Source: vnolympiad.sty :: L769-L815; vnolympiad-geo.sty :: L214-L265]`
```latex
\olymppoint{<id>}{<label-pos>}{<label-text>}
\olympright[<size=2.2mm>]{<A>}{<B>}{<C>}          % góc vuông tại B
\olympangle[<arcs=1>]{<A>}{<B>}{<C>}{<radius>}    % đánh dấu góc ABC
\olympcircumcenter{<A>}{<B>}{<C>}{<O-out>}        % tâm ngoại tiếp O (lỗi nếu thẳng hàng)
\olymporthocenter{<A>}{<B>}{<C>}{<H-out>}         % trực tâm H
\olympfoot{<P>}{<A>}{<B>}{<H-out>}                % hình chiếu P lên AB
\olympcircumcircle[<style=olympcircle>]{<A>}{<B>}{<C>}
```

---

#### 23 Lệnh Hình học Mở rộng (Chỉ có khi nạp `vnolympiad-geo.sty`: `geo=fastgeo` hoặc `geo=auto` có `fastgeo-draw`)
- **Neo nguồn:** `[Source: vnolympiad-geo.sty :: L282-L495]`
```latex
% Điểm đặc biệt & phép biến hình:
\olympmidpoint{<A>}{<B>}{<M-out>}
\olympcentroid{<A>}{<B>}{<C>}{<G-out>}
\olympincenter{<A>}{<B>}{<C>}{<I-out>}
\olympexcenter{<A>}{<B>}{<C>}{<Ia-out>}            % tâm bàng tiếp góc A
\olympreflect{<P>}{<A>}{<B>}{<P'-out>}            % đối xứng trục AB
\olymppointreflect{<P>}{<O>}{<P'-out>}            % đối xứng tâm O
\olympinvert{<P>}{<O>}{<R>}{<P'-out>}             % nghịch đảo đường tròn (O, R)

% Giao điểm & tiếp tuyến:
\olympintersect{<A>}{<B>}{<C>}{<D>}{<X-out>}      % giao hai đường thẳng AB, CD
\olympintersectlc[<idx=1>]{<A>}{<B>}{<O>}{<R>}{<X-out>}   % idx = 1|2
\olympintersectcc[<idx=1>]{<O1>}{<R1>}{<O2>}{<R2>}{<X-out>}
\olymptangentpoints{<P>}{<O>}{<R>}{<T1-out>}{<T2-out>}

% Đường đặc biệt & đường tròn:
\olympperp{<P>}{<A>}{<B>}{<Q-out>}
\olympparallel{<P>}{<A>}{<B>}{<Q-out>}
\olympbisector[<ext>]{<A>}{<B>}{<C>}{<D-out>}     % phân giác góc ABC (mặc định trong; truyền tùy chọn để lấy ngoài)
\olympradicalaxis{<O1>}{<R1>}{<O2>}{<R2>}{<X1-out>} % trục đẳng phương
\olympsimson{<A>}{<B>}{<C>}{<P>}{<line-out>}
\olympsteiner{<A>}{<B>}{<C>}{<P>}{<line-out>}

% Vẽ & Ký hiệu hình học:
\olympstraight[<len=8>]{<line-or-AB>}
\olympsegment[<ext=0>]{<A>}{<B>}
\olympextline[<ext=0.6>]{<A>}{<B>}
\olympequal[<ticks=1>]{<A>}{<B>}{<C>}{<D>}
\olympparallelmark[<arrows=1>]{<A>}{<B>}
\olymplabelauto{<id-list>}
```

---

## PHẦN 6: KỊCH BẢN PHỐI HỢP THỰC CHIẾN (COMPOSITIONAL WORKFLOW RECIPES)

### 6.1. Kịch bản Chuẩn (Production Workflow — Chuyên đề Hình học dùng `geo=fastgeo`)
```latex
\documentclass[11pt,a4paper]{book}
\usepackage[theme=springer,geo=fastgeo,geo-degenerate=error]{vnolympiad}

\begin{document}
\olympmainmatter
\olympsection{Đường thẳng Simson và Đường thẳng Steiner}

\begin{dinhly}[Đường thẳng Simson]\label{thm:simson}
  Hình chiếu của một điểm $P$ trên đường tròn ngoại tiếp $(ABC)$ xuống ba cạnh thẳng hàng.
\end{dinhly}

\olympimmini[0.45]{%
  Cho tam giác $ABC$ nội tiếp $(O)$ và điểm $P \in (O)$.
  \begin{proof}
    Gọi $D, E, F$ là hình chiếu của $P$ lên $BC, CA, AB$.
  \end{proof}
}{%
  \begin{olympgeofigure}[scale=0.8]
    \coordinate (A) at (1,3); \coordinate (B) at (0,0); \coordinate (C) at (4,0);
    \olympcircumcenter{A}{B}{C}{O}
    \olympcircumcircle{A}{B}{C}
    \olympfoot{P}{B}{C}{D}
    \olympsegment{A}{B}\olympsegment{B}{C}\olympsegment{C}{A}
    \olymppoint{A}{above}{$A$}\olymppoint{B}{below left}{$B$}\olymppoint{C}{below right}{$C$}
  \end{olympgeofigure}
}
\end{document}
```

### 6.2. Kịch bản Nâng cao (Phương trình hàm, Atlas Kỹ thuật & Lưới Tổ hợp `classicbw`)
```latex
\documentclass[11pt,a4paper]{book}
\usepackage[theme=classicbw,mode=inline,thmbody=upright,shortnames=false]{vnolympiad}

\begin{document}
\olympsection{Phương trình hàm trên $\mathbb{R}$}

\begin{feqlist}[f(x+y)=f(x)+f(y)]
  \feqsub[eq:f0]{x=y=0}{f(0)=0}
\end{feqlist}

\begin{techniqueatlas}{Bảng kỹ thuật thế biến}
  \atlasrow{Thế $y=0$}{Có hằng số $f(0)$}{Tìm điểm bất động}
  \atlasrow{Đổi vai trò $x \leftrightarrow y$}{Vế phải đối xứng}{Suy ra tính đơn ánh}
\end{techniqueatlas}

\olympgrid[cell=0.55cm,chess]{4}{4}{}
\end{document}
```

---

## PHẦN 7: HƯỚNG DẪN TÙY BIẾN AN TOÀN, HOOKS & RANH GIỚI NỘI BỘ

- **Tùy biến an toàn:** Dùng `palette={navy=RGB:..., ...}` lúc nạp gói; dùng `\olympsetup{mode=..., thmbody=..., geo-degenerate=...}` sau khi nạp; truyền `[style]` vào `\olympcircumcircle` / `\olympngon`.
- **Ranh giới Internal Namespace (Do-Not-Touch):** Không gọi trực tiếp hoặc đặt trùng tên với:
  - Tiền tố LaTeX2e nội bộ `\ol@*` (`\ol@if*`, `\ol@set*`, `\ol@tikz@*`, `\ol@fig*`, `\ol@geo@*`, `\ol@clearinline`, `\ol@printinline`), tiền tố `expl3` `\__olymp_*`, `\l__olymp_*`, `\g__olymp_*`.
  - Bộ đếm nội bộ `olthm`, `olfig`, `olfeq`, `olatlasrow`, `olex`, `olexblk`, `olnotrow`.

---

## PHẦN 8: DANH MỤC CHẨN ĐOÁN, MÃ LỖI & XỬ LÝ SỰ CỐ (DIAGNOSTICS)

| Mã thông báo / Lỗi | Mức độ | Vị trí kích hoạt | Nguyên nhân gốc | Cách khắc phục |
| :--- | :---: | :--- | :--- | :--- |
| `unknown-key` | `Warning` | `vnolympiad.sty:L165, L192` | Truyền khóa không tồn tại trong `vnolympiad` hoặc `palette`. | Kiểm tra chính tả tên khóa. |
| `bad-value` | `Warning` | `vnolympiad.sty:L70,L83,L102,L112` | Giá trị `mode`, `theme`, `geo`, hoặc `geo-degenerate` không hợp lệ. | Dùng đúng enum hỗ trợ (gói tự hồi về mặc định). |
| `locked` | `Warning` | `vnolympiad.sty:L78,L91,L97,L119,L170` | Gọi `\olympsetup` để đổi khóa chỉ cho phép đặt lúc nạp (`theme`, `palette`, `pagecolor`, `shortnames`, `geo`). | Chuyển các khóa này lên `\usepackage[...]{vnolympiad}`. |
| `geo-missing` / `geo-auto-fallback` | `Error` / `Info` | `vnolympiad.sty:L218, L224` | Chọn `geo=fastgeo` nhưng thiếu `fastgeo-draw.sty`. | Cài `fastgeo` (>= 2.4) hoặc dùng `geo=tikz`. |
| `bad-color` | `Warning` | `vnolympiad.sty:L142` | Màu trong `palette` không đúng dạng `<model>:<value>`. | Viết dạng `RGB:18,42,78` hoặc `gray:0.3`. |
| `... is already defined; short name not provided` | `Warning` | `vnolympiad.sty:L724` | Bí danh ngắn (`\ord`, `\lcm`...) đụng gói khác khi `shortnames=true`. | Dùng tên dài `\olymp*` hoặc tắt `shortnames=false`. |
| `Ba diem ... thang hang` | `Error` | `vnolympiad.sty:L793` | 3 điểm trong `\olympcircumcircle` thẳng hàng (chế độ `tikz`). | Kiểm tra lại tọa độ 3 điểm. |
| `\olympcobweb: so buoc phai >= 1` | `Error` | `vnolympiad.sty:L897` | Số bước trong `\olympcobweb` nhỏ hơn `1`. | Truyền số bước $\ge 1$. |
| `vnolympiad must be loaded before vnolympiad-geo` / `fastgeo is too old` | `Error` | `vnolympiad-geo.sty:L17, L22` | Nạp `vnolympiad-geo` trước `vnolympiad` hoặc bản `fastgeo` < 2.4. | Nạp qua `\usepackage[geo=fastgeo]{vnolympiad}` với `fastgeo >= 2.4`. |
| `geo-degenerate` | `Error`/`Warn` | `vnolympiad-geo.sty:L65-L66, L192-L193, L247-L248` | Đối tượng `fastgeo` không xác định (`nan`/suy biến). | Kiểm tra cấu hình dựng hình hoặc đặt `geo-degenerate=warn`. |
| `geo-undefined-point` / `geo-small-unit` / `geo-no-unit` | `Error`/`Warn` | `vnolympiad-geo.sty:L125, L162, L179` | Điểm chưa định nghĩa, đơn vị `< 0.05cm`, hoặc đơn vị bằng 0. | Định nghĩa điểm trước khi dùng và giữ đơn vị hình hợp lý. |

---

## PHẦN 9: NHẬT KÝ ĐỐI SOÁT SPEC vs. CODE & BẢO TOÀN ĐỘ KHỚP (RECONCILIATION LOG)

- **Đối soát `plan-001`, `plan-002` & `reviews/rev-001`–`rev-006`:**
  - `vnolympiad.sty` (`v3.1.1`) đã hoàn tất chuyển đổi toàn bộ hệ tùy chọn sang `l3keys` (`theme`, `palette`, `mode`, `pagecolor`, `shortnames`, `thmbody`, `geo`, `geo-degenerate`) với cơ chế khóa tham số sau khi nạp (`locked`).
  - `vnolympiad-geo.sty` (`1.0.1`) tách rạch ròi tầng tính toán (`fastgeo >= 2.4`) khỏi tầng style (`vnolympiad` theme), ghi đè 7 lệnh hình học cơ bản giữ nguyên chữ ký với chế độ `tikz` và mở rộng thêm 23 lệnh dựng/vẽ hình Euclid.
- **Ghi nhận tài liệu song song:** Thư mục `docs/` đã có sẵn [API_REFERENCE.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/book-06-20261122-olympiad-topic-books/docs/API_REFERENCE.md); tệp `docs/api-reference.md` này chuẩn hóa lại toàn bộ theo đúng khuôn 9 phần và quy ước đặt tên thống nhất của toàn bộ hệ thống `Book`.

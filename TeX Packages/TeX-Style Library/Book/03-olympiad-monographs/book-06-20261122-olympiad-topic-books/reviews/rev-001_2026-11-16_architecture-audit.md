# Báo cáo 001 — Kiểm toán kiến trúc mã nguồn & không gian tên (`vnolympiad.sty`)

- **Đối tượng:** `vnolympiad.sty` v2.0 (`\ProvidesPackage` dòng 12), 1355 dòng, LaTeX2e thuần + `etoolbox`.
- **Ngày:** 2026-11-16
- **Phương pháp:** đọc toàn bộ mã nguồn, đối chiếu với `amsthm.sty` và `hyperref.sty` của TeX Live 2025, biên dịch thử bằng `pdflatex` một tài liệu mẫu (`\documentclass[12pt,a4paper]{article}` + `theme=aops, mode = full`).
- **Quy ước mức độ:** 🔴 nghiêm trọng · 🟠 đáng kể · 🟡 nhỏ · 🟢 điểm mạnh.

---

## 0. Tóm tắt điều hành

| Hạng mục | Đánh giá | Ghi chú ngắn |
|---|---|---|
| Phân tích tuỳ chọn (`\ol@keyoptx`) | 🟠 Yếu | Tự viết, không chuẩn hoá khoảng trắng, kiểm tra giá trị bằng chuỗi `\ifdefstring` lồng nhau, dòng 22 là mã chết |
| Quy ước tên nội bộ `\ol@…` | 🟠 Trung bình | Tiền tố `\ol@` tốt, nhưng rất nhiều tên công khai và tên biến vòng lặp không có tiền tố |
| Ghi đè lõi (`\@begintheorem`, `\proof`, `\section` trong `olympbib`) | 🔴 Rủi ro | Vá toàn cục, dễ xung đột với `ntheorem`, `thmtools`, lớp `book` |
| Phát hiện engine (`\ifPDFTeX`) | 🟠 Thô | Gộp XeTeX và LuaTeX vào chung nhánh `\else`, mất tính năng của LuaTeX |
| Thứ tự nạp gói | 🟠 | `hyperref` nạp cuối (đúng), nhưng `\ol@applytheme` chạy sau khi nhiều thành phần đã dùng màu |

**Kết luận:** gói hoạt động và biên dịch sạch, nhưng kiến trúc là kiểu "chồng lớp vá chồng" (xem các nhãn "ghi đè Bước 1", "ghi đè Bước 7G" ở dòng 340, 946). Cần dọn nợ kỹ thuật trước khi thêm tính năng.

---

## 1. Cơ chế phân tích tuỳ chọn gói (`\ol@keyoptx`, dòng 20–45)

### 1.1 Cách hoạt động hiện tại

```latex
\DeclareOption{nopagecolor}{\ol@pagecolorfalse}          % dòng 21
\DeclareOption*{\PackageWarning{vnolympiad}{...}}        % dòng 22  <-- bị ghi đè
\def\ol@keyoptx#1=#2=#3\@nil{ ... \ifdefstring{\ol@kk}{theme}{...} ... }  % 30–35
\DeclareOption*{\expandafter\ol@keyoptx\CurrentOption==\@nil}             % dòng 36
\ProcessOptions\relax                                    % dòng 37
```

Kỹ thuật là mẫu kinh điển "dán `==\@nil` rồi tách bằng tham số phân cách". Với `theme=aops`, `\ol@keyoptx` nhận `#1=theme`, `#2=aops`, `#3==`. Chạy đúng cho trường hợp chuẩn (đã kiểm chứng bằng biên dịch).

### 1.2 Các lỗi và hạn chế

1. 🟡 **Mã chết ở dòng 22.** `\DeclareOption*` được gọi hai lần (dòng 22 và dòng 36); lần sau ghi đè lần trước. Cảnh báo "Unknown option" ở dòng 22 không bao giờ chạy.
2. 🟠 **Không cắt khoảng trắng.** `theme = aops` (có dấu cách quanh `=`) cho `#1="theme "`, không khớp `\ifdefstring{\ol@kk}{theme}`, nên rơi vào cảnh báo "Unknown option". `l3keys` và `kvoptions` tự xử lý việc này.
3. 🟠 **Kiểm tra giá trị tách khỏi phân tích khoá.** Dòng 38–45 là các khối `\ifdefstring` lồng 4 tầng, thêm một giá trị hợp lệ mới (ví dụ `theme=minimal`) phải sửa ở ba nơi: danh sách kiểm tra (dòng 38–40), `\ol@applytheme` (dòng 1229–1246) và khối `\ifol@bw` (dòng 1250). Dễ bỏ sót.
4. 🟠 **Cờ boolean tự tạo bằng tay.** `\ifol@showhint`, `\ifol@showsol`, `\ifol@inline`, `\ifol@bw` (dòng 26–29) được bật/tắt rải rác ở dòng 41–45. Trạng thái phụ thuộc thứ tự thực thi, khó kiểm thử.
5. 🟠 **Không có giao diện sau nạp gói.** Không có `\olympsetup{theme=…}`; tuỳ chọn chỉ nhận lúc `\usepackage`. Tuy nhiên chính `\ol@applytheme` (dòng 1247) chạy ngay lúc nạp gói, nên có muốn cũng không thay đổi theme sau đó được.
6. 🟡 **Giá trị mặc định đặt trước `\ProcessOptions`** (dòng 25) là đúng, nhưng `mode`/`theme` là chuỗi tự do chứ không phải lựa chọn có kiểu (`.choices:nn`), nên không có thông báo lỗi liệt kê giá trị hợp lệ.
7. 🟡 **Tuỳ chọn lớp văn bản** (`12pt`, `a4paper`…) **không** gây cảnh báo giả: đã kiểm chứng, LaTeX bỏ qua tuỳ chọn toàn cục chưa khai báo. Đây là điểm không phải lỗi, ghi lại để tránh báo động nhầm.

### 1.3 So sánh với `l3keys`

| Tiêu chí | `\ol@keyoptx` hiện tại | `l3keys` (`\keys_define:nn`) |
|---|---|---|
| Cắt khoảng trắng quanh `=` | Không | Tự động |
| Giá trị có dấu phẩy, ngoặc nhọn | Hỏng (dấu `,` tách option) | `{a,b}` được bảo toàn |
| Kiểm tra tập giá trị | Tự viết 4 tầng `\ifdefstring` | `.choices:nn = {a,b,c}` + thông báo lỗi chuẩn |
| Boolean | `\newif` thủ công | `.bool_set:N` |
| Mặc định / khởi tạo | `\def` rời rạc | `.initial:n`, `.default:n` |
| Dùng lại cho `\olympsetup` | Không | Cùng một `\keys_set:nn` |
| Báo khoá lạ | Cảnh báo cuối cùng, mơ hồ | `.unknown:n` hoặc lỗi có tên khoá |

**Kết luận mục 1:** không bền vững bằng `l3keys`. Với 2 khoá hiện nay thì chấp nhận được, nhưng gói đang có thêm các khoá "ẩn" rải rác (`pgfkeys` ở dòng 577, 672, 880) nên cần một hệ khoá thống nhất.

---

## 2. Quy ước tên nội bộ `\ol@…` và nguy cơ xung đột

### 2.1 Điểm mạnh 🟢

- Tiền tố `\ol@` cho macro nội bộ (ví dụ `\ol@secbadge` dòng 135, `\ol@probheader` dòng 695, `\ol@solitem` dòng 1011) tránh được va chạm với người dùng vì `@` không phải chữ cái ngoài preamble gói.
- Màu có tiền tố `ol` (`olNavy`, `olCrimson`, `olTeal`, `olSlate`, `olIvory`, `olCream`, `olClaimBg`, `olPaper`).
- Khoá `pgfkeys` có không gian tên `/olymp/grid`, `/olymp/prob`, `/olymp/ex` (dòng 577, 672, 880). Đây là thiết kế tốt.

### 2.2 Vấn đề: tên công khai không tiền tố 🟠

Các tên dưới đây nằm trong không gian tên người dùng, có thể đụng gói khác hoặc macro cá nhân:

| Loại | Tên | Dòng | Rủi ro |
|---|---|---|---|
| Toán | `\ord`, `\lcm`, `\vp`, `\legendre`, `\pow`, `\radaxis`, `\crossratio`, `\directedangle`, `\cyc`, `\sym` | 408–419 | `\sym`, `\pow`, `\ord`, `\lcm` rất phổ biến trong preamble người dùng; `\providecommand` chỉ bảo vệ khi gói khác nạp **trước** |
| Môi trường | `claim`, `subproof`, `motivation`, `postmortem`, `construction`, `keyestimate`, `feqlist`, `techniqueatlas`, `olympnotation` | 369, 383, 722, 742, 817, 798, 781, 851, 1115 | `claim`, `construction`, `subproof` trùng tên với `thmtools`/`ntheorem`/`bussproofs` |
| Lệnh | `\walkstep`, `\conbound`, `\conattain`, `\conconclude`, `\atlasrow`, `\notation`, `\notationgroup`, `\qz`, `\qend`, `\exhint`, `\resetclaim`, `\feqsub` | 734, 833–835, 871, 1110–1111, 1218–1219, 939, 372, 792 | `\notation` rất dễ đụng; `\qz`/`\qend` không có ngữ nghĩa |
| Kiểu TikZ | `gvertex`, `gvertex A`, `gvertex B`, `gedge`, `garc`, `ghighlight`, `gweak` | 642–649 | Tên quá ngắn (`g…`), đụng thư viện `graphs` |
| Bộ đếm | `olthm`, `olfig`, `olfeq`, `olex`, `olatlasrow`, `olnotrow` | 187, 496, 779, 877, 848, 1108 | Có tiền tố, tốt |

Ngoài ra còn **trùng tên giữa macro và kiểu TikZ**: `\olympangle` (dòng 454) và kiểu `olympangle` (dòng 436); `\olymptangent` (dòng 549) và kiểu `olymptangent` (dòng 521); `\olympbrick` (dòng 634) và kiểu `olympbrick` (dòng 575). Hai không gian tên khác nhau nên không lỗi, nhưng dễ gây nhầm lẫn khi đọc và gỡ lỗi.

### 2.3 Vấn đề: biến vòng lặp và biến tạm không có `@` 🟠

Các macro sau được tạo bằng `\foreach`/`\edef`/`\xdef` mà **không** dùng `@`, nên chúng nằm trong không gian tên người dùng:

`\olI`, `\olR` (dòng 455–456), `\olr`, `\olc`, `\olfill`, `\olE` (605–615), `\olidx` (625), `\olk`, `\olCx`, `\olCy` (557–563), `\olPi` (679, 685, 767).

- 🔴 `\olCx`, `\olCy` dùng `\xdef` (dòng 557, 558, 562, 563): **gán toàn cục**, rò rỉ ra ngoài `tikzpicture`.
- 🟡 `\ol@kk` (dòng 31) là biến tạm phân tích tuỳ chọn, tồn tại mãi.
- 🟡 `\ol@tmpc` (dòng 891) được `\edef` trong nhóm, ổn.

**Khuyến nghị:** chuyển toàn bộ sang `\ol@…` hoặc tốt hơn là biến expl3 `\l__olymp_…_tl` / `\g__olymp_…_tl`.

### 2.4 Vấn đề: ghi đè lõi LaTeX/gói khác 🔴

| Dòng | Hành vi | Hậu quả |
|---|---|---|
| 1133–1144 | `\def\@begintheorem#1#2[#3]{…}` sao chép thân của `amsthm` kèm `\ol@lotentry` | Đã kiểm chứng: biên dịch được với `amsthm` của TeX Live 2025 (amsthm dòng 166 có chữ ký trùng khớp). Nhưng **phụ thuộc chính xác vào mã nội bộ amsthm**; khi amsthm đổi thân macro, bản sao ở đây lệch pha. Xung đột với `thmtools`, `ntheorem`, `tcolorbox[theorems]` |
| 243–249 | `\renewenvironment{proof}` thay hoàn toàn `proof` của amsthm | Mất khả năng tương thích với `\qedhere` của gói khác nếu `\pushQED` đổi |
| 354 | `\renewtcolorbox{chungminh}` ghi đè lần 2 (lần 1 ở dòng 250) | Hai định nghĩa cho cùng tên; dòng 250 thành mã chết. Comment dòng 340 thừa nhận "ghi đè Bước 1" |
| 399–403 | `\let\nhanxet\relax … \newtheorem{nhanxet}` định nghĩa lại lần 2 | Định nghĩa dòng 209 và kiểu `olremark` (dòng 201) trở thành mã chết |
| 980 | `\renewenvironment{olympex}` ghi đè dòng 927 | Bản ở dòng 927–937 là mã chết hoàn toàn |
| 1185, 1197 | `\renewcommand{\olymphint}`/`\olympsol` ghi đè dòng 956, 961 | Hai bản mã chết |
| 766 | `\renewcommand{\ol@stars}` ghi đè dòng 684 | Dòng 684–687 là mã chết, và dùng `$\bigstar$` mà chính comment dòng 761 nói là không có glyph |
| 1092 | `\renewcommand*\l@section` | Ghi đè trực tiếp lõi lớp văn bản |
| 1155 | `\renewcommand{\section}[2]{…}` trong `olympbib` | Giả định `thebibliography` gọi `\section*{\refname}` (đúng cho `article`, **sai cho `book`/`report`** vì ở đó là `\chapter*`) |
| 1273, 1279, 1286, 1302, 1318, 1330, 1336 | Khối `\ifol@bw` ghi đè bảy macro/môi trường | Nhân đôi mã (xem mục 5) |
| 259 | `\providecommand{\gets}{\leftarrow}` | `\gets` đã có trong kernel; dòng này vô tác dụng |

**Số lượng mã chết ước tính:** khoảng 70–90 dòng bị ghi đè sau khi định nghĩa (tính từ các cặp dòng 250/354, 209/403, 927/980, 956/1185, 961/1197, 684/766).

### 2.5 Phát hiện phụ: mô hình màu và thứ tự thực thi 🟠

- Màu `olNavy`… được định nghĩa ở dòng 75–79, **tiêu thụ** bởi `\setlist` (119–121), `\tcbset` (213–235), kiểu TikZ (429–439)… rồi bị **định nghĩa lại** ở `\ol@applytheme` (dòng 1229–1247).
- `\colorlet{olPaper}{olIvory}` (dòng 81) và `\colorlet{olClaimBg}{…}` (dòng 342) **sao chép giá trị tại thời điểm gọi**, nên phải gọi lại sau khi đổi theme (dòng 1243, 1245). Đây là bẫy thứ tự: thêm một `\colorlet` mới mà quên gọi lại thì theme không có tác dụng.
- `\pagecolor` gọi hai lần (dòng 82 và 1243–1244).
- **Khuyến nghị:** xử lý tuỳ chọn → chọn bảng màu **một lần** → định nghĩa màu → mới định nghĩa các thành phần dùng màu.

---

## 3. Phát hiện font và engine (dòng 50–68)

### 3.1 Hiện trạng

```latex
\ifPDFTeX  ... T5 + lmodern + amssymb + bm + mathrsfs + microtype[tracking]
\else      ... unicode-math + Latin Modern (OTF) + \providecommand{\bm}{\mathbf} + microtype
\fi
```

`\ifPDFTeX` đến từ `iftex` (dòng 14) và là phép thử đúng, ổn định, không dùng `\ifx\pdfoutput` kiểu cũ. 🟢

### 3.2 Hạn chế

1. 🟠 **Nhị phân hoá sai.** `\else` gộp XeTeX và LuaTeX. Hai engine này khác nhau về: tracking của `microtype` (LuaTeX hỗ trợ, XeTeX thì không), `luaotfload`, `\directlua`, thư viện `fontspec` đa ngôn ngữ. Hệ quả: `\olTrack` ở nhánh `\else` (dòng 67) luôn là hàm đồng nhất, bỏ phí khả năng dãn chữ của LuaLaTeX.
2. 🟠 **`\bm` sai ngữ nghĩa ở nhánh OTF** (dòng 65): `\providecommand{\bm}[1]{\mathbf{#1}}` cho chữ đậm **đứng**, trong khi gói `bm` ở nhánh pdfTeX cho chữ đậm **nghiêng** đúng chuẩn toán học (ví dụ vector `\bm{v}`). Cùng một tài liệu cho hai kết quả khác nhau theo engine. Nên dùng `\mathbfit` của `unicode-math`.
3. 🟠 **Nhánh `\else` thiếu so với nhánh PDFTeX:** không nạp `amssymb` (đã bù một phần ở dòng 345–349 bằng `\providecommand{\blacksquare}…`), không `mathrsfs` (`\mathscr`), không `bm`. Ba dòng bù ở 346–348 chỉ là vá cục bộ, thiếu `\square`/`\lozenge` ở một số ngữ cảnh khác (dòng 239 dùng `\square`, dòng 241 phải dùng `\mdlgwhtsquare` riêng).
4. 🟠 **Không có `babel`/`polyglossia`.** Gói tự `\renewcommand` năm tên gọi (dòng 111–115) nhưng thiếu `\abstractname`, `\chaptername`, `\listfigurename`, `\listtablename`, `\indexname`, `\appendixname`, `\today`. Ngoài ra tiếng Việt cần quy tắc ngắt từ/khoảng trắng của `babel` mà gói đang tắt thủ công (xem 3.4).
5. 🟡 **`\RequirePackage[utf8]{inputenc}` (dòng 51) dư thừa** từ LaTeX 2018 (UTF-8 là mặc định). Vô hại nhưng là dấu hiệu mã kế thừa.
6. 🟡 **`\ifPDFTeX` được kiểm tra thêm ở dòng 238 và 345** thay vì dùng một cờ/hằng chung (ví dụ `\ifol@pdftex`). Nếu muốn thêm nhánh LuaTeX thì phải sửa nhiều nơi.
7. 🟡 **T5 + `lmodern`:** hợp lý cho tiếng Việt, nhưng cần ghi rõ yêu cầu `lm` có mã hoá T5 (có trong TeX Live đầy đủ, không có trong bản MiKTeX tối giản).

### 3.3 Hệ quả cho công thức Toán

Hai nhánh dùng hai hệ phông toán khác nhau (Computer Modern Type 1 so với Latin Modern Math OTF), kích thước và khoảng cách ký hiệu không đồng nhất; các hộp tính theo `mm` (ví dụ huy hiệu `minimum size=8.4mm` dòng 137) vẫn đúng, nhưng chiều cao dòng và `\linespread{1.18}` (dòng 92) cho kết quả khác nhau giữa engine. Nên có bộ test hồi quy trực quan cho cả ba engine.

### 3.4 Về `\hyphenpenalty=10000` (dòng 99–100)

Lý do ghi trong comment ("tiếng Việt đơn âm tiết") hợp lý, nhưng tác dụng phụ: tắt ngắt từ cho **mọi** ngôn ngữ (đoạn tiếng Anh, tên riêng như *Cauchy–Schwarz*) và `\exhyphenpenalty=10000` chặn cả ngắt sau dấu gạch nối tường minh. Nên chuyển sang cấu hình theo ngôn ngữ (`babel`/`polyglossia` ngôn ngữ `vietnamese` với `\lefthyphenmin`), đồng thời đặt `\tolerance` rõ ràng thay vì chỉ `\emergencystretch=2em`.

---

## 4. Lộ trình chuyển sang `expl3` (đề xuất cụ thể)

> Nguyên tắc: **không viết lại một lượt**. Đưa `expl3` vào theo từng lớp, mỗi lớp có bộ kiểm thử hồi quy trước/sau (so sánh PDF, ví dụ bằng `diff-pdf` hoặc `l3build`).

### 4.1 Bước 1 — Khung gói và hệ khoá (rủi ro thấp, giá trị cao)

```latex
\NeedsTeXFormat{LaTeX2e}[2022-06-01]
\RequirePackage{expl3}
\ProvidesExplPackage{vnolympiad}{2026/11/16}{3.0}
  {Typography and theorem system for Olympiad monographs}

\keys_define:nn { vnolympiad }
  {
    theme .choices:nn = { egmo , springer , aops , classicbw }
      { \str_set_eq:NN \l__olymp_theme_str \l_keys_choice_tl },
    theme .initial:n  = { egmo },
    mode  .choices:nn = { full , hintsonly , problemsonly , inline }
      { \str_set_eq:NN \l__olymp_mode_str \l_keys_choice_tl },
    mode  .initial:n  = { full },
    pagecolor .bool_set:N = \l__olymp_pagecolor_bool,
    pagecolor .initial:n  = { true },
    nopagecolor .meta:n   = { pagecolor = false },
    unknown .code:n = { \msg_warning:nnx { vnolympiad } { unknown-key } { \l_keys_key_str } },
  }
\ProcessKeyOptions [ vnolympiad ]
\NewDocumentCommand \olympsetup { m } { \keys_set:nn { vnolympiad } {#1} }
```

Kết quả: thay thế dòng 20–45 (≈ 26 dòng bất ổn) bằng một khai báo; có `\olympsetup` miễn phí; `nopagecolor` giữ tương thích ngược.

### 4.2 Bước 2 — Không gian tên và biến

| Cũ | Mới (expl3) |
|---|---|
| `\ol@theme` | `\l__olymp_theme_str` |
| `\ifol@bw` | `\bool_if:NT \l__olymp_bw_bool` |
| `\ol@gridsetup` | `\__olymp_grid_setup:n` |
| `\ol@allhints` (global, `\xappto`) | `\g__olymp_hints_seq` + `\seq_gput_right:Nn` |
| Biến vòng lặp `\olI`, `\olr`, `\olc` | `\int_step_inline:nn` (không cần tên biến) |
| `\olCx`, `\olCy` (`\xdef`) | `\fp_new:N \l__olymp_cob_x_fp` (cục bộ, `\fp_eval:n`) |
| Bộ đếm tay | `\int_new:N \g__olymp_item_int` hoặc giữ `\newcounter` cho LaTeX2e-interop |

Quy tắc: `__olymp_` cho riêng tư, `olymp_` cho công khai; macro công khai dùng `\NewDocumentCommand`/`\NewDocumentEnvironment` (`xparse` đã tích hợp kernel từ 2020).

### 4.3 Bước 3 — Gom dữ liệu gợi ý/lời giải vào `seq`/`prop`

Thay `\xappto\ol@allhints` (dòng 958, 1188, 1192) bằng:

```latex
\seq_new:N \g__olymp_hints_seq
\seq_new:N \g__olymp_sols_seq
\NewDocumentCommand \olymphint { +m }
  {
    \bool_if:NT \l__olymp_showhint_bool
      { \seq_gput_right:Nx \g__olymp_hints_seq
          { { \int_use:N \c@olex } { \l__olymp_exlevel_tl } { \exp_not:V \l__olymp_exsrc_tl } { \exp_not:n {#1} } } }
  }
```

Lợi ích: chuyển từ chuỗi macro dính liền (khó kiểm tra rỗng ở dòng 1023, 1027) sang cấu trúc dữ liệu có `\seq_if_empty:NTF`, `\seq_map_inline:Nn`.

### 4.4 Bước 4 — Phát hiện engine bằng `sys`/`iftex`

```latex
\sys_if_engine_pdftex:T  { \__olymp_setup_pdftex_fonts: }
\sys_if_engine_luatex:T  { \__olymp_setup_unicode_fonts: \__olymp_setup_lua_extras: }
\sys_if_engine_xetex:T   { \__olymp_setup_unicode_fonts: }
```

Tách riêng ba nhánh để bật `microtype` tracking cho LuaTeX và dùng `\mathbfit` đúng cho nhánh Unicode.

### 4.5 Bước 5 — Thứ tự nạp gói tối thiểu

1. Khai báo và xử lý khoá.
2. Chọn bảng màu **một lần** (hàm `\__olymp_apply_palette:`), rồi mới `\definecolor`.
3. Nạp phông/engine.
4. Nạp `amsthm`, `tcolorbox`, `tikz`, `pgfplots`.
5. Định nghĩa thành phần.
6. `hyperref` cuối cùng (giữ nguyên dòng 1351), hoặc chuyển sang `\AtEndPreamble`.

### 4.6 Những thứ **không nên** viết lại bằng `expl3`

- Mã TikZ/PGF: giữ nguyên cú pháp TikZ, chỉ bọc bằng `\NewDocumentCommand`.
- Định nghĩa `tcolorbox`: dùng `\tcbset`/`\newtcolorbox` bản địa; chỉ đổi phần xử lý tham số.
- `\newtheoremstyle`: giữ, nhưng thay bản sao `\@begintheorem` (dòng 1133) bằng cơ chế hook của kernel (`\AddToHook{env/dinhly/begin}`…) hoặc `\declaretheorem` của `thmtools`.

---

## 5. Nợ kỹ thuật nhân đôi mã trong nhánh `classicbw` (dòng 1250–1346)

Khối `\ifol@bw` (97 dòng) **sao chép nguyên văn** các định nghĩa `keyestimate` (798→1261), `olympproblem` (704→1302), `postmortem` (742→1318), `\olympexercises` (912→1286), `\ol@conband` (827→1330), `\ol@solitem` (1011→1336), `\ol@guidebanner` (996→1279), `\ol@frontbanner` (1085→1273), chỉ khác màu. Mỗi lần sửa bản màu phải sửa lại bản BW. Ví dụ `\ol@solitem` ở dòng 1336–1345 lặp lại cả phần logic `\hypertarget`/`\label`/`\resetclaim`/`chungminh` chỉ để đổi `\colorbox` thành `\fcolorbox`; sửa liên kết ở dòng 1012 mà quên dòng 1337 sẽ làm hai chế độ lệch nhau.

**Khuyến nghị:** tham số hoá bằng khoá kiểu (`tcbset` với `olbox/.style`) và khoá `olymp/style/…` thay vì rẽ nhánh cả môi trường.

---

## 6. Danh sách phát hiện (tổng hợp)

| # | Mức | Dòng | Phát hiện | Hành động |
|---|---|---|---|---|
| A1 | 🟡 | 22 | `\DeclareOption*` thứ nhất là mã chết | Xoá |
| A2 | 🟠 | 30–36 | Không cắt khoảng trắng, không kiểm tra theo `.choices` | Chuyển `l3keys` |
| A3 | 🟠 | 38–45 | Kiểm tra giá trị 4 tầng lồng nhau | Gỡ bằng `.choices:nn` |
| A4 | 🔴 | 1133 | Sao chép thân `\@begintheorem` của amsthm | Dùng hook hoặc `thmtools` |
| A5 | 🔴 | 557–563 | `\xdef\olCx`, `\olCy` rò rỉ toàn cục | Dùng biến cục bộ/`fp` |
| A6 | 🟠 | 250/354, 209/403, 927/980, 956/1185, 961/1197, 684/766 | Ghi đè nội bộ, ~80 dòng mã chết | Hợp nhất, xoá bản cũ |
| A7 | 🟠 | 408–419, 734, 833–835, 1110… | Tên công khai không tiền tố | Thêm `olymp` hoặc `\olympsetup{shortnames}` |
| A8 | 🟠 | 61–67 | `\bm` thành chữ đậm đứng ở nhánh OTF | `\mathbfit` |
| A9 | 🟠 | 50, 57 | Gộp XeTeX/LuaTeX | `\sys_if_engine_…` |
| A10 | 🟠 | 1155 | `\renewcommand{\section}[2]` hỏng với `book` | Dùng `\bibsection` (natbib) hoặc hook |
| A11 | 🟠 | 1250–1346 | Nhân đôi mã nhánh BW | Tham số hoá style |
| A12 | 🟡 | 51 | `inputenc[utf8]` dư thừa | Xoá |
| A13 | 🟡 | 259 | `\providecommand{\gets}` vô tác dụng | Xoá |
| A14 | 🟠 | 99–100 | Tắt ngắt từ toàn cục | Cấu hình theo ngôn ngữ |

*Báo cáo tiếp theo:* `rev-002` (typography & giao diện), `rev-003` (tính năng chuyên ngành), `rev-004` (lộ trình nâng cấp).

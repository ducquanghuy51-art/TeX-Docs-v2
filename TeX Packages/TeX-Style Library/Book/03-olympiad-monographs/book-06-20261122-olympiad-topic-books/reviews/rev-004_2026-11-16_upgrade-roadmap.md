# Báo cáo 004 — Lộ trình tái cấu trúc & nâng cấp `vnolympiad.sty` (v2.0 → v3.0)

- **Căn cứ:** tổng hợp ba báo cáo trước — [`rev-001`](rev-001_2026-11-16_architecture-audit.md) (kiến trúc), [`rev-002`](rev-002_2026-11-16_typography-ui-audit.md) (typography/UI), [`rev-003`](rev-003_2026-11-16_domain-features-audit.md) (tính năng chuyên ngành).
- **Quy ước ưu tiên:** **P0** = sửa ngay (lỗi sai kết quả/mất dữ liệu liên kết) · **P1** = nền tảng bắt buộc trước khi thêm tính năng · **P2** = chất lượng/thiết kế · **P3** = mở rộng.
- **Quy ước nhãn:** `[KC]` = đã kiểm chứng bằng biên dịch · `[SL]` = suy luận từ mã, cần tái hiện bằng test trước khi sửa.
- Mỗi mục ghi **dòng nguồn** trong `vnolympiad.sty` v2.0 (1355 dòng) để dễ truy vết.

---

## 1. Tổng hợp phát hiện chính

| Trục | Điểm mạnh nên giữ | Nợ kỹ thuật lớn nhất |
|---|---|---|
| Kiến trúc | Tiền tố `\ol@`; `pgfkeys` có không gian tên; `iftex` | Tuỳ chọn tự viết (30–45); ~80 dòng mã chết do ghi đè; sao chép `\@begintheorem` (1133); tên công khai không tiền tố |
| Typography/UI | Bảng màu đạt tương phản ≥ 6 : 1; hộp định lý thanh viền; bìa theo tỉ lệ vàng; `olympscale` (x,y) | `classicbw` mất phân biệt ngữ nghĩa; `proof` ≠ `chungminh`; header tĩnh; metadata PDF lỗi khi tiêu đề có toán |
| Tính năng | Liên kết 3 chiều Đề–Gợi ý–Lời giải; dựng hình tâm ngoại tiếp/trực tâm đúng; `feqlist` thẳng cột | **Neo trùng giữa các khối bài tập** `[KC]`; **số phương trình trong lời giải sai chương** `[KC]`; ô lưới chứa `/` `[SL]`; bộ macro hình học quá nhỏ |

**Thứ tự chiến lược:** (1) dựng lưới an toàn kiểm thử → (2) vá hai lỗi P0 → (3) chuyển lõi sang `expl3` → (4) hợp nhất/dọn mã chết → (5) tối ưu `tcolorbox` & giao diện → (6) nâng cấp TikZ & lưới → (7) viết lại hệ gợi ý/lời giải theo `.aux` → (8) tài liệu & phát hành.

---

## Phase 0 — Lưới an toàn & vá lỗi khẩn (làm trước mọi thứ)

> Mục tiêu: có cách **phát hiện hồi quy** trước khi đụng vào lõi, và loại bỏ hai lỗi gây sai nội dung.

### 0.A Hạ tầng kiểm thử
- [ ] Chuyển dự án sang cấu trúc `l3build` (`build.lua`, `testfiles/*.lvt`, `*.tlg`), hoặc tối thiểu thư mục `tests/` + script biên dịch 3 engine (`pdflatex`, `xelatex`, `lualatex`).
- [ ] Tạo bộ test tối thiểu, mỗi test một tệp `.tex`: `options`, `theorems`, `proof-claim`, `title-monograph`, `title-page`, `geometry`, `plots`, `grid`, `feqlist`, `exercises-hints`, `toc-lot-bib`, `theme-classicbw`.
- [ ] Mỗi test phải thất bại khi log có `LaTeX Warning: … multiply defined`, `Token not allowed in a PDF string`, `Overfull \hbox` > 1 pt, `Font shape … not available`.
- [ ] Thiết lập so sánh PDF trực quan (ảnh trang ở 50 dpi + `diff`), chạy trên cả 3 engine.
- [ ] Ghi lại **kết quả chuẩn (golden)** của v2.0 trước khi sửa, kể cả log.
- [ ] Thêm tệp `CHANGELOG.md`, `README.md`, đặt phiên bản `\ProvidesPackage` theo SemVer (dòng 12).

### 0.B Vá lỗi P0 trên mã hiện hành (chưa cần `expl3`)
- [ ] **P0 · D1 `[KC]`** — Neo `olex@N`/`olhint@N`/`olsol@N` trùng giữa các khối bài tập (dòng 877, 913, 987, 1004, 1012): đổi bộ đếm `\newcounter{olex}[section]` (hoặc thêm tiền tố chương vào mọi neo); cập nhật `\ifcsname ol@hassol@…` (963, 1007) dùng khoá có chương.
- [ ] **P0 · D2 `[KC]`** — Số phương trình/bộ đếm trong lời giải sai chương (dòng 958–965, 1018, 1343): khi gọi `\olympsol`, lưu ảnh chụp `\thesection` và `\value{equation}`; khi in (`\ol@solitem`) khôi phục bằng `\setcounter` trước nội dung.
- [ ] **P0** — Thêm test hồi quy `exercises-two-blocks.tex` tái hiện cả D1 và D2; test phải chạy xanh sau khi vá.
- [ ] **P0 · D5** — `\olympcobweb` (557–563): thay `\xdef\olCx/\olCy` bằng biến cục bộ (`\pgfmathsetmacro` trong nhóm), tránh rò rỉ toàn cục.
- [ ] **P0 · U6/U14** — `\hypersetup{pdftitle={#2}}` (305, 1049): thêm tham số/khoá `pdftitle` riêng hoặc `\texorpdfstring`; dập 6 cảnh báo `Token not allowed in a PDF string`. Tắt cảnh báo `U/rsfs` (54): thay `mathrsfs` bằng `rsfso`/`\mathcal` hoặc giới hạn cỡ.
- [ ] **P0 · D4** — Thêm kiểm tra suy biến cho `\olympcircumcenter` (462–468): báo `\PackageError` rõ ràng khi 3 điểm thẳng hàng thay vì `Dimension too large`.

---

## Phase 1 — Di chuyển lõi sang `expl3`

> Mục tiêu: thay phần xử lý tuỳ chọn, trạng thái và phát hiện engine; **không đổi giao diện công khai** (tương thích ngược).

### 1.A Khung gói và hệ khoá
- [ ] **P1** — Đổi `\ProvidesPackage` (12) sang `\ProvidesExplPackage`, khai `\NeedsTeXFormat{LaTeX2e}[2022-06-01]` (xem mã mẫu ở `rev-001` mục 4.1).
- [ ] **P1** — Thay `\ol@keyoptx` + 4 tầng `\ifdefstring` (20–45) bằng `\keys_define:nn { vnolympiad }` với `.choices:nn` cho `theme`, `mode`; `.bool_set:N` cho `pagecolor`; giữ `nopagecolor` qua `.meta:n` để tương thích.
- [ ] **P1 · A1** — Xoá `\DeclareOption*` mã chết ở dòng 22.
- [ ] **P1** — Dùng `\ProcessKeyOptions` và thêm `\olympsetup{…}` cho phép đổi `theme`/`mode` sau khi nạp (với cảnh báo nếu đã áp dụng).
- [ ] **P1** — Thông báo lỗi bằng `\msg_new:nnn`/`\msg_error:nnn` liệt kê giá trị hợp lệ.
- [ ] **P1** — Gom ba hệ khoá `pgfkeys` (`/olymp/grid`, `/olymp/prob`, `/olymp/ex`; dòng 577, 672, 880) về `l3keys` thống nhất (hoặc giữ `pgfkeys` cho TikZ nhưng bọc qua cùng giao diện).

### 1.B Không gian tên & biến
- [ ] **P1 · A7** — Quyết định chính sách đặt tên: nội bộ `\__olymp_…`/`\l__olymp_…`/`\g__olymp_…`; công khai `\olymp…`; môi trường `olymp…`.
- [ ] **P1** — Thêm tuỳ chọn `shortnames` (mặc định **tắt** ở v3.0) để cấp bí danh ngắn `\ord`, `\vp`, `\legendre`, `claim`, `subproof`… với `\providecommand` có cảnh báo khi trùng; nhóm gốc sang `\olympord`, v.v. với alias cũ (xem 1.D).
- [ ] **P1** — Đổi mọi biến vòng lặp không có `@` (`\olI`, `\olR`, `\olr`, `\olc`, `\olfill`, `\olE`, `\olidx`, `\olk`, `\olCx`, `\olPi`; dòng 455–712) sang `\int_step_inline:nn` / biến `\l__olymp_…`.
- [ ] **P1** — Chuyển cờ `\newif` (20, 26–29, 570–571) sang `\bool_new:N`.
- [ ] **P1** — Thay `\xappto\ol@allhints/\ol@allsols/\ol@inlbuf` (949–950, 958, 964, 1172) bằng `\seq_gput_right:Nx` + `\seq_map_inline:Nn` (cấu trúc dữ liệu thật, kiểm tra rỗng bằng `\seq_if_empty:NTF`).
- [ ] **P1** — Đổi hàm `\ifdefempty/\ifblank/\ifstrequal` của `etoolbox` sang `\tl_if_empty:NTF`, `\tl_if_blank:nTF`, `\str_if_eq:nnTF`; cho phép bỏ `\RequirePackage{etoolbox}` (15), thay `\apptocmd`/`\AtBeginEnvironment`/`\AfterEndEnvironment` bằng hook của kernel (`\AddToHook`).

### 1.C Engine & phông
- [ ] **P1 · A9** — Tách `\ifPDFTeX … \else` (50–68) thành ba nhánh bằng `\sys_if_engine_pdftex:T`, `…_xetex:T`, `…_luatex:T`; hàm `\__olymp_setup_fonts:`.
- [ ] **P1 · A8** — Sửa `\bm` ở nhánh Unicode: dùng `\mathbfit` (không phải `\mathbf`) (65).
- [ ] **P1** — Nhánh LuaTeX: bật `microtype` tracking đầy đủ cho `\olTrack` (67).
- [ ] **P1** — Nhánh Unicode: nạp bù `\mathscr`, `\square`, `\lozenge`, `\blacksquare` một chỗ (345–349), thay các `\ifPDFTeX` rải rác (238, 345).
- [ ] **P1 · A12/A13** — Xoá `inputenc[utf8]` (51) và `\providecommand{\gets}` (759).
- [ ] **P1** — Cân nhắc `babel[vietnamese]`/`polyglossia`; bổ sung `\abstractname`, `\chaptername`, `\listfigurename`… (111–115) thay vì chỉ 5 tên; thay `\hyphenpenalty=10000` toàn cục (99–100) bằng cấu hình theo ngôn ngữ.

### 1.D Tương thích ngược
- [ ] **P1** — Lập bảng ánh xạ **API công khai v2.0 → v3.0** (mỗi macro/môi trường/khoá), mọi tên cũ giữ nguyên hoặc có alias kèm `\PackageWarning` một lần.
- [ ] **P1** — Chạy bộ test Phase 0 lên v3.0: PDF phải **khớp** golden trừ các sửa được liệt kê.

### 1.E Gỡ vá lõi
- [ ] **P1 · A4** — Thay bản sao `\@begintheorem` (1133–1144) bằng hook `\AddToHook{env/dinhly/begin}…` hoặc `\declaretheorem` của `thmtools`; lưu danh mục định lý bằng hook `cmd/refstepcounter` hoặc `thmtools` `\listoftheorems`. **Lý do:** bản sao chỉ chạy đúng với `amsthm` hiện tại.
- [ ] **P1 · A10** — Thay `\renewcommand{\section}[2]` trong `olympbib` (1155) bằng `\bibsection`/hook `thebibliography`, kiểm tra với `book`/`report`.
- [ ] **P1** — Không `\renewcommand*\l@section` toàn cục (1092): chuyển sang `tocloft`/`titletoc` hoặc đặt trong phạm vi và thêm `\l@subsection`.

---

## Phase 2 — Hợp nhất mã & tối ưu `tcolorbox`/giao diện

> Mục tiêu: một định nghĩa duy nhất cho mỗi thành phần; giao diện nhất quán; `classicbw` thực sự phân biệt.

### 2.A Dọn mã chết và ghi đè (A6)
- [ ] **P2** — Hợp nhất các cặp ghi đè: `chungminh` (250/354), `nhanxet` (201–209/399–403), `olympex` (927–937/980), `\olymphint` (956/1185), `\olympsol` (961/1197), `\ol@stars` (684/766). Chỉ giữ bản cuối; xoá khoảng 80 dòng.
- [ ] **P2 · U4** — Làm `proof` thành bí danh của `chungminh` (hoặc ngược lại) để một giao diện duy nhất (243–250, 354).
- [ ] **P2** — Xoá hoặc hợp nhất kiểu `olremark` (201) và `olremarkB` (400).

### 2.B Hệ style `tcolorbox` tham số hoá
- [ ] **P2** — Tạo họ style gốc `olymp box/base`, `olymp box/accent`, `olymp box/title` qua `\tcbset`, dùng chung cho `dinhly`, `bode`, `menhde`, `hequa`, `dinhnghia`, `olympproblem`, `keyestimate`, `construction`, `postmortem`, `motivation`, `techniqueatlas`, `olex*`.
- [ ] **P2** — Một bộ biến khoảng cách: `\olympboxskip` (hiện 12/14/18 pt rải rác), `\olympboxpad`, bề rộng thanh viền; đưa `before/after skip` lên tối thiểu bằng 1 dòng cơ sở (≈ 16 pt ở 11 pt).
- [ ] **P2 · U5** — Thêm `breakable` cho `claim` (374–380); kiểm tra ngắt trang cho mọi hộp.
- [ ] **P2 · U9** — Chạy test **ngắt trang giữa hộp** cho `keyestimate` có bóng (801); quyết định giữ bóng (đồng bộ cho cả `olympproblem`) hay thay bằng viền kép (như BW, dòng 1264).
- [ ] **P2** — Cho phép `thmbody=upright|italic` (nội dung định lý thẳng/nghiêng) vì tiếng Việt có dấu nghiêng khó đọc.
- [ ] **P2** — Thanh viền định lý: đổi 3 / 2,5 / 2,5 / 2 pt (223–229) thành bước phân biệt rõ (3 / 2,5 / 2 / 1,5 pt), bảo đảm `bode` ≠ `menhde`.
- [ ] **P2** — Đồng nhất `dinhnghia` (230–235) dùng chung `olthmbase`.

### 2.C Theme & `classicbw`
- [ ] **P2** — Áp dụng theme **một lần, trước** khi định nghĩa màu (xem `rev-001` mục 2.5): xoá `\ol@applytheme` chạy-sau (1229–1247) và `\pagecolor` gọi đôi (82, 1243).
- [ ] **P2 · U1** — Thiết kế lại `classicbw`: bốn mức xám phân biệt (ví dụ `gray 0 / 0.25 / 0.40 / 0.55`), ký tự đầu tiêu đề phân biệt loại định lý, nét viền (liền/chấm/đôi) khác nhau.
- [ ] **P2 · U2** — Loại mảng đen đặc ở BW: `\olympmonograph` (308), huy hiệu mục (137, 142: tam giác vô hình), `olex4` (904–909); thay bằng viền/`pattern`.
- [ ] **P2 · A11** — Gỡ khối `\ifol@bw` 97 dòng (1250–1346): thay bằng khoá style `olymp/…` mà BW chỉ đổi giá trị, không chép macro.
- [ ] **P2 · U13** — `hidelinks`/gạch chân khi `classicbw` (1351).
- [ ] **P2 · U3** — Làm tối `olCrimson` của `springer` (≈ 140,100,10) và `olTeal` của `aops` (≈ 0,120,108) để đạt ≥ 4,5 : 1; thêm test tương phản.
- [ ] **P2** — Đổi mặc định `pagecolor` thành **trắng** (82); `theme` có thể bật `pagecolor=ivory`.

### 2.D Header/footer, bìa, mục lục
- [ ] **P2 · U7** — Thêm `\sectionmark`/`\markboth` vào `\olympsection` và `\olympsubsection` (157–181); header phải (277) hiển thị tên mục; thêm `\phantomsection` trước `\refstepcounter`.
- [ ] **P2** — Tách `\olympsetmeta{no, title, short, author, field}` độc lập khỏi `\olympmonograph` (257–262, 303–305) để `\olymptitlepage` dùng được header.
- [ ] **P2 · U10** — `headheight` 15–16 pt (91); footer hai mặt `[LE,RO]` (278).
- [ ] **P2 · U11** — Lề 2,8–3,0 cm hoặc cỡ 12 pt để dòng ≤ 75 ký tự (90); đưa lề thành khoá `geometry=`.
- [ ] **P2 · U8** — Bìa (1048–1080): thay `remember picture` bằng `eso-pic`/hook shipout (không cần 2 lượt biên dịch); co tiêu đề dài bằng `\adjustbox{max width=\linewidth}`.
- [ ] **P2 · U12** — Bổ sung `\l@subsection` (1092) và neo `\phantomsection` cho danh mục định lý (1145).
- [ ] **P2** — Đa ngôn ngữ cho nhãn cứng (TÓM TẮT, MỤC LỤC, "Phép thế trong", "Gợi ý", "Lời giải") bằng bảng `\olympcaptions{…}`.
- [ ] **P2** — Cố định cỡ hiển thị của `\small` trong hộp (329, 729, 751): một `\olympboxfont`; vá display skip cho cả `\small`, `\footnotesize` (102).

---

## Phase 3 — Nâng cấp macro `TikZ`, đồ thị & lưới

> Mục tiêu: bộ dựng hình đủ cho ~90% hình IMO/VMO; lưới đủ linh hoạt cho tổ hợp; đồ thị tái lập được.

### 3.A Hình học Euclid
- [ ] **P2 · D6** — `\olymppoint`: đặt `olymplabel` **trước** `#3` (443–446); thêm khoá `radius`, `label style`, đặt tên node; cho phép gọi `\olymppoint*` để chỉ chấm.
- [ ] **P2 · D7** — `\olympangle`/`\olympright` (449–459): tự chọn chiều (góc nhỏ hơn 180°) bằng dấu tích có hướng; `#5` thành tham số tuỳ chọn mặc định `5mm`; dùng `\pgfmathsetlength` để nhận cả đơn vị TikZ; khoá `label=`, `color=`, `gap=`.
- [ ] **P3** — Thêm dựng hình còn thiếu: `\olympmidpoint`, `\olympcentroid`, `\olympincenter`, `\olympexcenter`, `\olympreflect`, `\olympinvert`, `\olympcirclecircle`/`\olymplinecircle` (giao), `\olympperp`, `\olympparallel`, `\olympbisector`, `\olympisogonal`, `\olymptangentpoint`.
- [ ] **P3** — Đánh dấu chuẩn Olympic: `\olympequal` (vạch đoạn bằng nhau), `\olympparallelmark` (`>`/`>>`), `\olympanglevalue` (nhãn số đo), `\olympextline` (kéo dài đường thẳng).
- [ ] **P2** — Đóng gói toạ độ tạm `ol@m1…` (463–479) trong `scope` và đặt tên theo đối số để gọi lồng an toàn; xem xét `\usetikzlibrary{fpu}` cho các phép tính nhạy cảm.
- [ ] **P2** — Tên style/macro: tránh trùng cặp macro–style (`olympangle`, `olymptangent`, `olympbrick`; xem `rev-001` 2.2).
- [ ] **P3** — Cân nhắc **tích hợp tuỳ chọn** `tkz-euclide` hoặc lớp tương thích (cung cấp cùng tên macro) thay vì viết toàn bộ.
- [ ] **P2** — `\olympimmini` (484–493): thêm khoá khe hở; xem `tcolorbox` `sidebyside`/`wrapfig`; thêm `\olympfit{width}{tikz}` để co `x=y=` theo bề rộng.

### 3.B Đồ thị hàm số
- [ ] **P2 · D10** — Ghim `\pgfplotsset{compat=1.18}` (516) thay `newest`.
- [ ] **P2** — `olympplot`: `\NewDocumentEnvironment{olympplot}{O{} O{}}` để truyền cả tuỳ chọn `tikzpicture` (543); thêm mặc định `unbounded coords=jump`, `restrict y to domain`, tuỳ chọn `equal`.
- [ ] **P3** — `\olymptangent`: tuỳ chọn đạo hàm số khi không cung cấp `df` (549); thêm `\olympasymptote`, `\olympfill` (tô miền giữa hai đường cong), `\olympmarker`.
- [ ] **P2** — `\olympcobweb` (555–566): gom toạ độ vào danh sách, một `\addplot`; dùng `fpu` cho số thực; kiểm tra đầu vào `#4` là số nguyên dương.

### 3.C Lưới tổ hợp & đồ thị
- [ ] **P1 · D3** — `\olympgrid` (594–615): đổi dấu phân cách ô sang `|` hoặc dùng cú pháp khoá `cell={r=1,c=2,fill=…,text=1/2}`; cảnh báo nếu dư trường.
- [ ] **P2 · D9** — Gắn `\olympbrick` với lưới có tên (`\olympgrid[name=G]`), bỏ phụ thuộc `\ol@gcell` toàn cục (586, 634); thêm khoá `at={(x,y)}` để đặt nhiều lưới.
- [ ] **P2 · D8** — `\olympgridmod` (620): hỗ trợ k tuỳ ý bằng bảng màu tuần hoàn/`pattern`; thêm biểu thức tuỳ chọn `(r-c)`, `(r+2c)`, `(r mod 2, c mod 2)`.
- [ ] **P3** — Nhãn hàng/cột (a–h, 1–8), đường đi quân cờ, mũi tên giữa ô, ô khuyết, ô chữ nhật.
- [ ] **P3** — Đồ thị: `\olympedges`, `\olympcomplete`, `\olympbipartite`, cạnh hướng/trọng số; đổi tên kiểu `gvertex`, `gedge`… thành `olymp graph/…` (642–649).

### 3.D Macro ký hiệu Toán
- [ ] **P2** — `\ord`, `\lcm` dùng `\DeclareMathOperator` (408–409); thay `\providecommand` bằng kiểm tra xung đột có cảnh báo.
- [ ] **P2 · D15** — `\vp` bằng `\NewDocumentCommand{\vp}{O{p} d()}` (410).
- [ ] **P2 · D14** — `\legendre` dùng `\genfrac` + `\mathchoice` (411); thêm `\jacobi`.
- [ ] **P2 · D13** — Tách `\radaxis` khỏi `rad(n)` số học (414).
- [ ] **P3** — `\cyc`/`\sym` hỗ trợ tích và chỉ số (418–419); gói `notation=full` với `\N,\Z,\Q,\R,\C`, `\floor`, `\ceil`, `\fracpart`, hàm số học.

### 3.E Phương trình hàm
- [ ] **P2 · D12** — `feqlist` (781–795): cột 4 dạng `p{}`/`alignedat`, hỗ trợ ngắt trang bằng `longtable`/`xltabular`.
- [ ] **P2 · D11** — `\theolfeq` thành `\theolthm.\arabic{olfeq}` để `\ref` duy nhất (780).
- [ ] **P3** — `\feqassert`, nhãn `\inj`/`\surj`, mũi tên `⟺`, khoá ngôn ngữ cho tiêu đề cột.

---

## Phase 4 — Viết lại hệ Gợi ý & Lời giải theo `.aux` (kiến trúc)

> Mục tiêu: loại bỏ các hạn chế H1–H10 của `rev-003` mục 5.3, sau khi P0 đã vá triệu chứng.

- [ ] **P2 · H3** — Ghi nội dung gợi ý/lời giải vào tệp phụ (`\jobname.olg`) bằng `\ior`/`\iow` hoặc `\NewHook`, đọc lại ở lượt sau (mẫu như `answers`/`exam`); cho phép in **trước** vị trí khai báo.
- [ ] **P2 · H1** — Hỗ trợ nội dung nhạy catcode (`\verb`, `lstlisting`) bằng ghi nguyên văn ra tệp phụ.
- [ ] **P2 · H2/H4** — `\printolympguide[scope=section|all]` với đặt lại bộ đệm sau mỗi lần in; chặn in trùng.
- [ ] **P2** — Khoá duy nhất `olex@\thesection.\arabic{olex}` cho mọi neo; tiêu đề lời giải "Lời giải Bài tập 2.3" (xem D1).
- [ ] **P2 · H6** — Thay `\xappto` bằng `\seq`/ghi tệp để tránh O(n²) và hết bộ nhớ.
- [ ] **P3** — Cảnh báo khi có gợi ý mà không có lời giải (và ngược lại); đếm tổng số bài/gợi ý/lời giải trong log.
- [ ] **P3 · H5/H7/H9/H10** — Kiểm tra ngữ cảnh gọi `\olymphint` ngoài `olympex`; dùng cờ boolean thay `\ifx…\@empty` lồng; kiểm tra neo trong hộp ngắt trang; một nguồn duy nhất cho `\ol@solitem` (gỡ bản BW).

---

## Phase 5 — Tài liệu, kiểm tra cuối & phát hành

- [ ] **P1** — Viết `vnolympiad.pdf` (tài liệu người dùng bằng `ltxdoc`/`l3doc`): bảng tuỳ chọn, ví dụ mỗi môi trường, bảng ánh xạ v2.0 → v3.0.
- [ ] **P2** — Thêm tệp ví dụ tối thiểu cho từng theme (`egmo`, `springer`, `aops`, `classicbw`) và từng `mode`.
- [ ] **P2** — Chạy toàn bộ bộ test trên TeX Live đầy đủ và bản MiKTeX; ghi yêu cầu phông T5/`lm`.
- [ ] **P2** — Kiểm tra khả năng truy cập PDF (`pdfx`/`accessibility` tagging khi khả thi; ít nhất tương phản màu và thứ tự đọc).
- [ ] **P3** — Chuẩn bị bản phát hành CTAN (`vnolympiad.dtx/.ins` hoặc `.sty` + docs), SemVer 3.0.0, `CHANGELOG`.

---

## 7. Ma trận ưu tiên × công sức (tham khảo)

| Mục | Ưu tiên | Công sức | Rủi ro nếu bỏ qua |
|---|---|---|---|
| Neo trùng bài tập (D1) | P0 | Thấp | Liên kết sai, cảnh báo log |
| Số phương trình lời giải (D2) | P0 | Trung bình | Nội dung toán sai chương |
| Cảnh báo `pdftitle` | P0 | Thấp | Metadata PDF hỏng |
| `expl3` khoá + trạng thái | P1 | Cao | Nợ kỹ thuật tăng dần |
| Gỡ bản sao `\@begintheorem` | P1 | Trung bình | Vỡ khi amsthm cập nhật |
| `classicbw` thiết kế lại | P2 | Trung bình | Bản in đen trắng khó dùng |
| Mở rộng dựng hình | P3 | Cao | Hạn chế năng suất tác giả |

---

## 8. Quy trình thực hiện đề xuất

1. Hoàn tất **Phase 0** trong một nhánh riêng; gắn thẻ `v2.1` (bản vá).
2. **Phase 1** trên nhánh `expl3`, mỗi tiểu mục (1.A…1.E) một commit; test xanh mới nhập nhánh chính.
3. **Phase 2–3** có thể song song nếu không cùng tệp: giao diện (`tcolorbox`/theme) và hình học/lưới độc lập; hợp nhất sau Phase 1.
4. **Phase 4** làm sau Phase 1 vì dựa trên `seq`/hook.
5. **Phase 5** chạy liên tục; chốt bản `v3.0.0` khi toàn bộ mục P0–P2 xanh.

*Hết loạt báo cáo `rev-001` → `rev-004`.*

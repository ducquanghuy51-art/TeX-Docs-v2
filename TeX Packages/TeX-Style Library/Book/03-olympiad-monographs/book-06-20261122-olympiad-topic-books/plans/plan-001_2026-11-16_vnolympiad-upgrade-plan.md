# plan-001 — Kế hoạch thực thi nâng cấp `vnolympiad.sty` (v2.0 → v3.0)

- **Ngày lập:** 2026-11-16
- **Nguồn:** [`reviews/rev-004_2026-11-16_upgrade-roadmap.md`](../reviews/rev-004_2026-11-16_upgrade-roadmap.md), đối chiếu `rev-001`, `rev-002`, `rev-003`.
- **Phạm vi bước này:** chỉ lập kế hoạch. **Không sửa `vnolympiad.sty`.** Số dòng nêu dưới đây là của v2.0 gốc (1355 dòng); sau mỗi commit sửa, số dòng sẽ lệch, nên mỗi tác vụ ưu tiên tìm theo **tên macro**.
- **Ghi chú đặt tên:** thư mục `plans/` chưa tồn tại và chưa có tệp `plan-XXX` nào để đối chiếu, nên tệp này lấy số `001`. Nếu có thư mục `plans/` ở nơi khác, đổi số cho khớp.
- **Quy ước:** `[KC]` = lỗi đã tái hiện bằng biên dịch · `[SL]` = suy luận từ mã, **phải viết test tái hiện trước khi sửa** · `DoD` = tiêu chí hoàn thành.

---

## 1. Tổng quan Kế hoạch Nâng cấp

**Mục tiêu cuối:** chuyển `vnolympiad.sty` từ chuỗi vá LaTeX2e (ghi đè `\renewcommand`/`\renewenvironment` lần hai, sao chép nội bộ `amsthm`, cờ `\newif`, biến tạm không tiền tố) sang kiến trúc `expl3` có hệ khoá `l3keys`, không gian tên rõ ràng và cấu trúc dữ liệu thật; đồng thời **diệt các lỗi P0 làm sai nội dung** trước khi đụng vào lõi.

**Nguyên tắc điều hành**
1. **Test trước, sửa sau.** Không sửa dòng nào của `.sty` khi chưa có bộ test chạy được trên v2.0.
2. **Tương thích ngược:** mọi tên công khai của v2.0 vẫn dùng được ở v3.0 (giữ nguyên hoặc alias có cảnh báo).
3. **Một việc một commit**, mỗi commit phải qua toàn bộ test.
4. **Bất biến hình ảnh:** sau khi di chuyển sang `expl3`, PDF phải khớp "golden" của v2.0, trừ các thay đổi được liệt kê rõ.

**Thứ tự và phụ thuộc**

```
Phase 0.A (test + golden)
   └─► Phase 0.B (vá P0 trên v2.0)  ──► tag v2.1
            └─► Phase 1 (expl3) ──► tag v3.0.0-alpha
                     └─► Phase 2 (theme + dedup) ──► tag v3.0.0-beta
```

| Phase | Mục tiêu | Số tác vụ chính | Cổng thoát |
|---|---|---|---|
| 0.A | Lưới an toàn | 8 | Test chạy xanh trên v2.0; golden đã lưu |
| 0.B | 5 bản vá P0 | 5 nhóm | Test hồi quy P0 xanh; tag `v2.1` |
| 1 | Lõi `expl3` | 5 nhóm (1.A–1.E) | PDF khớp golden; không còn `\ol@keyoptx`, `\newif`, `\xappto` |
| 2 | Theme + dọn mã | 2 nhóm (2.A–2.B) | Không còn khối `\ifol@bw` nhân đôi; một định nghĩa duy nhất cho mỗi thành phần |

---

## 2. Phase 0: Hotfixes & Safety Net (Lưới an toàn & Vá lỗi khẩn)

> Thực hiện **trực tiếp trên v2.0** bằng các sửa nhỏ nhất có thể. Chưa dùng `expl3`.

### 2.A Hạ tầng kiểm thử (làm trước, bắt buộc)

- [x] **0.A.1** Khởi tạo kho phiên bản (thư mục hiện **không** là git repo): `git init`, commit nguyên trạng v2.0 làm mốc `v2.0-baseline`. *(Xin phép người dùng trước khi chạy.)*
- [x] **0.A.2** Tạo cấu trúc `tests/` hoặc `l3build`: `build.lua`, `testfiles/`, và script `run-tests.ps1`/`.sh` biên dịch **3 engine** (`pdflatex`, `xelatex`, `lualatex`) với `-interaction=nonstopmode -halt-on-error` hai lượt.
- [x] **0.A.3** Viết 12 tệp test mỗi tệp một chủ đề: `options`, `theorems`, `proof-claim`, `title-monograph`, `title-page`, `geometry`, `plots`, `grid`, `feqlist`, `exercises-hints`, `toc-lot-bib`, `theme-classicbw`.
- [x] **0.A.4** Viết test hồi quy riêng cho P0, **phải ĐỎ trên v2.0** (chứng minh test bắt được lỗi):
  - [x] `exercises-two-blocks.tex`: hai mục, mỗi mục một `\olympexercises` có `\olympsol` chứa `equation` + `\label` (tái hiện D1 và D2).
  - [x] `title-math.tex`: `\olympmonograph` với tiêu đề `... $\sum a_i^2$ \ref{s}` (tái hiện cảnh báo `pdftitle`).
  - [x] `cobweb-nested.tex`: hai `olympplot` liên tiếp, biến tên `\olCx` do người dùng định nghĩa trước (tái hiện rò rỉ toàn cục D5).
- [x] **0.A.5** Viết bộ lọc log: test **thất bại** nếu log chứa `multiply defined`, `Token not allowed in a PDF string`, `Undefined control sequence`, `Font shape .* not available`, `Overfull \\hbox` > 1 pt, `Package vnolympiad Warning` ngoài danh sách cho phép.
- [x] **0.A.6** Lưu **golden** của v2.0: ảnh trang 50 dpi (`pdftoppm -r 50 -png`) + log chuẩn hoá cho từng test. Ghi lại các cảnh báo **đã biết** của v2.0 để phân biệt với cảnh báo mới.
- [x] **0.A.7** Viết `tools/compare.py` (chạy bằng `python -I`) so sánh ảnh trang với golden, ngưỡng sai khác cấu hình được.
- [x] **0.A.8** Tạo `CHANGELOG.md` và `README.md` khung; ghi môi trường chuẩn (TeX Live 2025, ngày kiểm thử).

**Ghi chú thực thi 0.A (2026-11-16) — sai khác so với kế hoạch gốc**
- Dùng `tests/run_tests.py` (Python) thay cho `l3build` và script `.ps1`/`.sh`; so sánh ảnh bằng `tools/compare.py` (Pillow). Có thể chuyển sang `l3build` ở Phase 5.
- Không dùng `-halt-on-error`: lượt 1 có tham chiếu chưa phân giải; chỉ phân tích log lượt cuối (tối đa 3 lượt).
- Có 5 test expected-red (thêm `geometry-degenerate` và `options@spaces` ngoài 3 test của 0.A.4); `options` chạy 9 biến thể; thêm test `showcase` (theme mặc định) cạnh `theme-classicbw`.
- Kết quả trên v2.0: 75 biên dịch (3 engine) = 60 PASS + 15 XFAIL, 0 lỗi chặn. Không có cảnh báo "đã biết" cần miễn trừ ở test xanh nên `tests/known-issues.txt` trống (0.A.6).
- Golden của `xelatex`/`lualatex` là tham chiếu v2.0, không chặn mã thoát.

**DoD 0.A:** `run-tests` chạy hết; các test P0 ở 0.A.4 đỏ đúng lý do; các test còn lại xanh; golden đã commit.

### 2.B Vá lỗi P0 trên v2.0

#### 0.B.1 — P0·D1 [KC] Neo và nhãn `olex@N` trùng giữa các khối bài tập
*Tham chiếu:* `\newcounter{olex}` (dòng 877), `\olympexercises` đặt `\setcounter{olex}{0}` (913), `\hypertarget{olex@\theolex}`/`\label{olex@\theolex}` (987), `olhint@` (1004), `olsol@` (1012), `\csname ol@hassol@\theolex\endcsname` (963, 1204), `\ifcsname ol@hassol@#1` (1007), `\ol@link` (952), bản BW `\ol@solitem` (1337).

- [x] Quyết định khoá duy nhất: `\ol@exkey` = `\thesection.\arabic{olex}` (đề xuất) — ghi vào `CHANGELOG` như quyết định thiết kế.
- [x] Định nghĩa `\newcommand{\ol@exkey}{\thesection.\arabic{olex}}`; thay mọi `olex@\theolex` → `olex@\ol@exkey` tại các dòng 987 (`\hypertarget`+`\label`).
- [x] `\ol@hintitem` và `\ol@solitem` (1003–1020) nhận thêm tham số khoá (hoặc dùng `\theolex` đã chốt dưới dạng khoá chứa chương) cho `olhint@`, `olsol@`, `olex@` trong `\hypertarget`, `\label`, `\hyperlink`, `\ol@link`.
- [x] `\olymphint`/`\olympsol` (956–966; bản chế độ 1185–1209): ở thời điểm gọi, chốt `\ol@exkey` vào bộ đệm cùng `\theolex`; `\ol@exlinksdo` (972–977) dùng cùng khoá.
- [x] Cập nhật khoá `ol@hassol@…` ở 963, 1007, 1204 sang khoá mới.
- [x] Nhãn hiển thị trong tiêu đề: `Bài tập~#1` / `Lời giải Bài tập~#1` (893, 1005, 1014) hiển thị số có chương ("2.3") để hai lời giải không còn cùng tiêu đề.
- [x] **Nhánh BW:** sửa bản chép `\ol@solitem` ở 1336–1345 **đồng thời** (cho tới khi Phase 2 gỡ nhân đôi).
- [x] Bài tập ngoài mọi mục (trước `\olympsection` đầu tiên): kiểm tra `\thesection`=0 vẫn cho khoá duy nhất.

**DoD:** test `exercises-two-blocks` không còn cảnh báo `multiply defined`; liên kết "Xem Lời giải" bài 1 chương 2 nhảy đúng chương 2 (kiểm tra thủ công bằng PDF viewer, ghi vào test).

#### 0.B.2 — P0·D2 [KC] Ngữ cảnh bộ đếm của lời giải (số phương trình, `\ref`)
*Tham chiếu:* `\olympsol` (961–966, 1197–1209), `\ol@solitem` (1011–1020, 1336–1345), `\ol@solinline` (1181–1184), `\resetclaim\setcounter{olfeq}{0}` (1018, 1182, 1343), `\numberwithin{equation}{section}` (108).

- [x] Khi gọi `\olympsol`, chụp ảnh bộ đếm: `\thesection`, `\value{section}`, `\value{equation}` (và `\value{olthm}` nếu cần) và đưa vào bộ đệm thành tham số thứ 5 của `\ol@solitem`.
- [x] Trong `\ol@solitem`, **trước** `\begin{chungminh}`: trong nhóm cục bộ, `\setcounter{section}{<ảnh chụp>}`, `\setcounter{equation}{<ảnh chụp>}` và `\setcounter{olthm}` tương ứng để `\theequation` trả đúng chương.
- [x] Giữ `\resetclaim` và `\setcounter{olfeq}{0}` như hiện tại.
- [x] Đặt lại `equation` về **0** đầu mỗi lời giải (đề xuất; ghi vào CHANGELOG) để số phương trình trong lời giải đánh lại từ (S.1), thay vì nối tiếp số của đề.
- [x] Chế độ `inline` (`\ol@solinline`) **không** cần chụp (in ngay đúng ngữ cảnh) — thêm test khẳng định không đổi.
- [x] Sửa tương ứng bản BW `\ol@solitem` (1336–1345).
- [x] Ghi lại trong `README` rằng `\label` bên trong `\olympsol` được định nghĩa tại thời điểm in.

**DoD:** test `exercises-two-blocks`: lời giải bài ở Mục 1 in `(1.1)`, ở Mục 2 in `(2.1)`; `\eqref{eqA}` trả `(1.1)`.

#### 0.B.3 — P0·D5 Thay `\xdef\olCx/\olCy` trong `\olympcobweb`
*Tham chiếu:* `\olympcobweb` (555–566): `\xdef\olCx` (557, 562), `\xdef\olCy` (558, 563), `\foreach \olk` (560).

- [x] Bọc toàn thân macro trong nhóm `\begingroup … \endgroup` và đổi sang `\def\ol@cobx{…}`/`\def\ol@coby{…}` cục bộ, có tiền tố `@`.
- [x] Vì `\addplot` bị trì hoãn đọc dữ liệu, kiểm tra rằng toạ độ được **đọc ngay** (giữ cách `coordinates {(\ol@cobx,…)}` hiện tại); nếu nhóm làm mất giá trị, dùng `\expanded`/`\edef` trong `coordinates`.
- [x] Đổi `\olk` thành `\ol@cobk`; thêm kiểm tra `#4` là số nguyên dương (`\ifnum#4>0`), báo `\PackageError` nếu không.
- [x] Thêm cảnh báo trong README về độ chính xác `pgfmath` (~5 chữ số) và đề xuất `fpu` (làm ở Phase 3, ngoài phạm vi kế hoạch này).

**DoD:** `cobweb-nested` xanh; biến `\olCx`/`\olCy` của người dùng còn nguyên sau khi gọi `\olympcobweb`; hình mạng nhện của v2.0 và v2.1 trùng ảnh golden.

#### 0.B.4 — P0·U6 Lỗi token `hyperref` ở `pdftitle`
*Tham chiếu:* `\hypersetup{pdftitle={#2},pdfauthor={#3}}` trong `\olympmonograph` (305) và `\olymptitlepage` (1049); `hyperref` nạp cuối (1351).

- [x] Bọc metadata: `\hypersetup{pdftitle={\texorpdfstring{#2}{\ol@pdfstring{#2}}}…}` **hoặc** thêm tham số tuỳ chọn thứ 6 cho `\olympmonograph`/khoá `pdftitle=` cho `\olymptitlepage`; mặc định lọc bằng `\pdfstringdefDisableCommands{\let\ref\@gobble\let\sum\relax…}` (chọn cách ít xâm lấn nhất, ghi lý do).
- [x] Gọi `\hypersetup` trong `\AtBeginDocument` hoặc đảm bảo chỉ chạy khi `hyperref` đã nạp (kiểm tra `\@ifpackageloaded{hyperref}`).
- [x] Tắt cảnh báo `Font shape U/rsfs/m/n in size <22> not available` (dòng 54): thay `mathrsfs` bằng `rsfso` hoặc hạn chế cỡ; nếu giữ `mathrsfs`, thêm `\DeclareFontShape` thay thế cỡ lớn. (Gộp vào đây vì cùng nhóm "cảnh báo log của test `title-math`".)

**DoD:** `title-math` không còn cảnh báo `Token not allowed` hay `U/rsfs`; tiêu đề PDF trong thuộc tính tài liệu đọc được (kiểm tra bằng `pdfinfo`).

#### 0.B.5 — P0·D4 Chặn suy biến `\olympcircumcenter`
*Tham chiếu:* `\olympcircumcenter` (462–468); `\olymporthocenter` (469–472), `\olympcircumcircle` (476–480).

- [x] **[SL → viết test trước]** `geometry-degenerate.tex`: ba điểm thẳng hàng; ghi lại lỗi thật của v2.0 (kỳ vọng `Dimension too large` hoặc tương tự).
- [x] Thêm kiểm tra định thức qua `let \p1=…` và `\ifdim`/`\pgfmathparse{abs(…)<ε}`; nếu suy biến, `\PackageError{vnolympiad}{Ba điểm #2, #3, #4 thẳng hàng; không có đường tròn ngoại tiếp}{…}`.
- [x] Không đổi kết quả cho tam giác hợp lệ (so ảnh golden của `geometry`).

**DoD:** test suy biến cho thông báo lỗi tiếng Việt rõ ràng; test `geometry` khớp golden.

**Ghi chú thực thi 0.B (2026-11-16) — sai khác so với kế hoạch gốc**
- 0.B.1: số hiển thị "Bài tập N" **không** thêm số chương (giữ golden); tính duy nhất đạt bằng khoá khối `olexblk.N`.
- 0.B.4: `pdftitle` xử lý bằng tham số tuỳ chọn + tắt `\HyPsd@Warning` (không dùng `\texorpdfstring` tự động); xelatex/lualatex còn hạn chế khi tiêu đề có toán mà không có `[pdftitle]`.
- 0.B.5: kiểm tra suy biến dùng |sin| góc BAC < 0,002 tính theo cm.
- Kết quả: 73 PASS + 5 XFAIL, 0 lỗi chặn, golden cũ không đổi.

### 2.C Cổng thoát Phase 0

- [x] Toàn bộ test (0.A.3 + 0.A.4) xanh trên `pdflatex`; `xelatex`/`lualatex` xanh hoặc có danh sách lỗi đã biết (ghi lại, không chặn).
- [x] Cập nhật `\ProvidesPackage` (dòng 12) thành `2026/11/xx v2.1`; viết `CHANGELOG` v2.1 liệt kê D1, D2, D4, D5, U6.
- [x] Gắn tag `v2.1`. *(Chỉ khi người dùng đồng ý dùng git.)*

---

## 3. Phase 1: `expl3` Core Migration (Chuyển đổi Lõi Kiến trúc)

> Làm trên nhánh riêng từ `v2.1`. **Không đổi API công khai.** Mỗi tiểu mục một nhóm commit; sau mỗi commit chạy toàn bộ test và `compare.py`.

### 3.A Khung gói và hệ khoá `l3keys`
*Thay:* dòng 20–45 (`\newif\ifol@pagecolor`, `\DeclareOption`, `\DeclareOption*` x2, `\ol@keyoptx`, `\ProcessOptions`, khối kiểm tra giá trị).

- [x] **1.A.1** Đổi dòng 11–12 sang `\NeedsTeXFormat{LaTeX2e}[2022-06-01]`, `\RequirePackage{expl3}`, `\ProvidesExplPackage{vnolympiad}{<ngày>}{3.0.0-alpha}{<mô tả>}`; kiểm tra ngày kernel tối thiểu mà `\AddToHook`, `\NewDocumentCommand` cần.
- [x] **1.A.2** Khai báo hệ khoá `\keys_define:nn { vnolympiad }`:
  - [ ] `theme .choices:nn = { egmo , springer , aops , classicbw }`, `.initial:n = { egmo }`, mã lưu vào `\l__olymp_theme_str` qua `\l_keys_choice_tl`.
  - [ ] `mode .choices:nn = { full , hintsonly , problemsonly , inline }`, `.initial:n = { full }`, lưu `\l__olymp_mode_str`.
  - [ ] `pagecolor .bool_set:N = \l__olymp_pagecolor_bool`, `.initial:n = { true }` (giữ `true` ở bước này để PDF khớp golden; đổi mặc định sang `false` thuộc Phase 2).
  - [ ] `nopagecolor .meta:n = { pagecolor = false }` — **bắt buộc** để giữ tương thích `nopagecolor` của v2.0 (dòng 21).
  - [ ] `unknown .code:n` → `\msg_warning:nnx` kèm tên khoá.
- [x] **1.A.3** `\ProcessKeyOptions [ vnolympiad ]`; kiểm tra `theme=aops, mode = full` (có dấu cách quanh `=`, trường hợp v2.0 lỗi) chạy đúng.
- [x] **1.A.4** Thông điệp: `\msg_new:nnnn { vnolympiad } { bad-value } …` liệt kê giá trị hợp lệ; thay các `\PackageWarning` ở dòng 22, 34, 40, 45.
- [x] **1.A.5** Xoá `\DeclareOption*` mã chết (dòng 22) và khối kiểm tra lồng 4 tầng (38–45).
- [x] **1.A.6** Thêm `\NewDocumentCommand \olympsetup { m } { \keys_set:nn { vnolympiad } {#1} }`; quy định rõ **sau `\begin{document}`** hoặc sau khi áp bảng màu thì `theme` bị khoá và cảnh báo.
- [x] **1.A.7** Chuyển ba hệ `pgfkeys` (`/olymp/grid` dòng 577–584, `/olymp/prob` 672–676, `/olymp/ex` 880–883) sang `\keys_define:nn { vnolympiad / grid }`, `{ … / prob }`, `{ … / ex }`; cú pháp người dùng (`[chess,swap,cell=7mm]`, `[mohs=25,tag={…}]`, `[level=3,source={…}]`) **giữ nguyên** (test `grid`, `exercises-hints`, `geometry` phải khớp golden). Nếu rủi ro cao, giữ `pgfkeys` cho TikZ và chỉ đặt vỏ `l3keys` (ghi quyết định vào CHANGELOG).
- [x] **1.A.8** Test `options.tex`: tổ hợp `theme × mode × pagecolor/nopagecolor`, giá trị sai, thiếu giá trị, dấu cách thừa.

**DoD:** không còn `\ol@keyoptx`, `\ol@kk`, `\ol@theme`, `\ol@mode`; bảng 4 theme × 4 mode × 2 pagecolor biên dịch sạch.

### 3.B Không gian tên `__olymp_` (nội bộ) và `olymp_` (công khai)

- [x] **1.B.1** Lập **bảng ánh xạ tên** (`tools/name-map.md`): mỗi tên v2.0 → tên v3.0 → loại (nội bộ/công khai/alias) → có giữ alias không. Gồm: toàn bộ `\ol@…`, biến vòng lặp (`\olI`, `\olR`, `\olr`, `\olc`, `\olfill`, `\olE`, `\olidx`, `\olk`, `\olPi`), macro Toán (`\ord`, `\lcm`, `\vp`, `\legendre`, `\pow`, `\radaxis`, `\crossratio`, `\directedangle`, `\cyc`, `\sym`), môi trường (`claim`, `subproof`, `motivation`, `postmortem`, `construction`, `keyestimate`, `feqlist`, `techniqueatlas`, `olympnotation`), lệnh (`\walkstep`, `\conbound`, `\conattain`, `\conconclude`, `\atlasrow`, `\notation`, `\notationgroup`, `\qz`, `\qend`, `\exhint`, `\resetclaim`, `\feqsub`), kiểu TikZ (`gvertex`, `gvertex A/B`, `gedge`, `garc`, `ghighlight`, `gweak`).
- [x] **1.B.2** Quy ước ghi vào `README`:
  - nội bộ: hàm `\__olymp_<module>_<việc>:<chữ ký>`, biến `\l__olymp_…_<kiểu>` (cục bộ), `\g__olymp_…_<kiểu>` (toàn cục), hằng `\c__olymp_…`;
  - công khai: `\olymp…` (lệnh), `olymp…` (môi trường), `\olymp_…:…` chỉ cho API `expl3` công khai.
- [x] **1.B.3** Đổi tên các biến không có `@` (vòng lặp/tạm) sang `\int_step_inline:nn`, `\int_step_function:nN` hoặc biến `\l__olymp_…`: `\olI`/`\olR` (454–458), `\olr`/`\olc`/`\olfill` (605–615, 624–629), `\olE` (615), `\olidx` (625), `\olPi` (679–686, 767–769); `\olk` (560) đã xử lý ở 0.B.3. Giữ `\foreach` của TikZ nếu thay thế làm đổi thứ tự khai triển — ghi lại ngoại lệ.
- [x] **1.B.4** Macro công khai tạo bằng `\NewDocumentCommand`/`\NewDocumentEnvironment`; giữ nguyên **chữ ký đối số** của v2.0 (ví dụ `\olymppoint` 3 tham số, `\olympangle` `[1]` tuỳ chọn + 4 bắt buộc, `\olympgrid[…]{r}{c}{ô}`).
- [x] **1.B.5** Tuỳ chọn `shortnames` (mặc định **bật** ở v3.0 để không phá tài liệu cũ; sẽ đổi mặc định ở bản sau): cấp alias ngắn bằng `\providecommand` kèm cảnh báo khi trùng với gói khác. Tên dài chuẩn: `\olympord`, `\olympvp`, … (theo bảng 1.B.1).
- [x] **1.B.6** Xử lý trùng tên macro–style TikZ: `\olympangle`/`olympangle`, `\olymptangent`/`olymptangent`, `\olympbrick`/`olympbrick` (436, 454, 521, 549, 575, 634): đổi tên **style** sang `olymp/angle`, `olymp/tangent`, `olymp/brick` (alias style cũ giữ nguyên để không vỡ `\tikzset` của người dùng).
- [x] **1.B.7** Kiểm tra va chạm: một test nạp gói cùng `thmtools`, `ntheorem`(không nạp cùng amsthm — chỉ ghi nhận), `tkz-euclide`, `siunitx`, `bussproofs`, báo cáo xung đột.

**DoD:** `grep` không còn `\ol@` ngoài lớp tương thích; mọi `\ol…` không `@` trừ màu đã bị loại; bảng ánh xạ đầy đủ.

### 3.C Thay điều kiện cũ bằng biến `bool`
*Thay:* `\newif\ifol@pagecolor` (20), `\ifol@showhint`/`\ifol@showsol`/`\ifol@inline`/`\ifol@bw` (26–29), `\ifol@gchess`/`\ifol@gswap` (570–571).

- [x] **1.C.1** Khai báo `\bool_new:N \l__olymp_pagecolor_bool`, `\l__olymp_showhint_bool`, `\l__olymp_showsol_bool`, `\l__olymp_inline_bool`, `\l__olymp_bw_bool`, `\l__olymp_grid_chess_bool`, `\l__olymp_grid_swap_bool`.
- [x] **1.C.2** Gắn giá trị từ khoá `mode`/`theme` bằng **một** hàm `\__olymp_apply_mode:` (thay dòng 41–45): `hintsonly` → `showsol=false`; `problemsonly` → cả hai `false`; `inline` → `inline=true`; `classicbw` → `bw=true`, `pagecolor=false`.
- [x] **1.C.3** Thay mọi `\ifol@…\else…\fi` bằng `\bool_if:NTF`/`\bool_if:NT`: các dòng 80–85, 238, 1186–1208, 1238–1244, 1250; với `\ifol@gchess`/`\ifol@gswap` (604–609) dùng `.bool_set:N` trong khoá lưới.
- [x] **1.C.4** Giữ hành vi `\ifPDFTeX` (238, 345) tạm thời; sẽ gỡ ở 1.E.
- [x] **1.C.5** Cẩn trọng khi `\bool_if:NTF` nằm trong bối cảnh khai triển/`\foreach`: dùng `\bool_if:NTF` trong mã không bị `\edef`.

**DoD:** không còn `\newif`/`\if…@` ở mức gói; test `options`, `grid`, `exercises-hints` khớp golden.

### 3.D Thay cấu trúc dữ liệu `etoolbox` bằng chuỗi `seq`
*Thay:* `\gdef\ol@allhints`, `\gdef\ol@allsols`, `\gdef\ol@inlbuf` (949–950, 1172), `\xappto` (958, 964, 1188–1206), `\ifdefempty` (689–690, 894, 1023, 1027), `\AtBeginEnvironment`/`\AfterEndEnvironment` (1211–1212), `\apptocmd` (102).

> **Phụ thuộc:** làm **sau** 0.B.1/0.B.2 (đã có khoá duy nhất và ảnh chụp bộ đếm). Mỗi phần tử trong `seq` là bản ghi `{khoá}{số}{mức}{nguồn}{ảnh-chụp}{nội dung}`.

- [x] **1.D.1** `\seq_new:N \g__olymp_hints_seq`, `\g__olymp_sols_seq`, `\g__olymp_inline_seq`.
- [x] **1.D.2** `\olymphint`/`\olympsol` (bản chế độ 1185–1209) ghi bằng `\seq_gput_right:Nx` với `\exp_not:n {#1}` để **không khai triển** nội dung, `\exp_not:V` cho nguồn đề — giữ đúng hành vi `\unexpanded`.
- [x] **1.D.3** `\printolympguide` (1022–1030) dùng `\seq_if_empty:NTF` và `\seq_map_inline:Nn` (hoặc `\seq_map_function:NN`); mỗi lần gọi vẫn in tất cả (đúng v2.0).
- [x] **1.D.4** Cờ "có gợi ý/lời giải" (`\ol@hashint`, `\ol@hassol`, 948) → `\bool_new:N \g__olymp_has_hint_bool`; tập khoá `ol@hassol@…` (963, 1204) → `\prop_gput:Nnn \g__olymp_has_sol_prop`.
- [x] **1.D.5** `\AtBeginEnvironment{olympex}`/`\AfterEndEnvironment{olympex}` (1211–1212) → `\AddToHook{env/olympex/begin}{…}`, `\AddToHook{env/olympex/after}{…}`; dọn `\ol@printinline` (1210).
- [x] **1.D.6** `\apptocmd{\normalsize}{…}` (102–107) → `\AddToHook{cmd/normalsize/after}{…}` hoặc `\AtBeginDocument`; kiểm tra tác dụng với `\small`, `\footnotesize` giữ nguyên v2.0 (không vá thêm ở bước này).
- [x] **1.D.7** Đổi `\ifdefempty`, `\ifblank`, `\ifstrequal` còn lại (`\ol@pmohs`, `\ol@pstars`, `\ol@ptag`, `\ol@exsrc`, 689–699, 894, 1006, 1015, 1127–1130) sang `\tl_if_empty:NTF`, `\tl_if_blank:nTF`, `\str_if_eq:nnTF`; sau đó gỡ `\RequirePackage{etoolbox}` (15) nếu không còn phụ thuộc (`\apptocmd`, `\xappto`…).
- [x] **1.D.8** Test hiệu năng: 300 bài tập × lời giải dài, đo thời gian biên dịch và bộ nhớ so với v2.1 (không được chậm hơn).
- [x] **1.D.9** Test chế độ: `full`, `hintsonly`, `problemsonly`, `inline` (khớp golden).

**DoD:** không còn `\xappto`, `\gdef\ol@all…`, `\ol@inlbuf`; `exercises-hints` khớp golden, hai khối bài tập vẫn đúng (D1, D2 không hồi quy).

### 3.E Phát hiện engine bằng module `sys`
*Thay:* `\ifPDFTeX … \else … \fi` (50–68, 238–242, 345–349).

- [x] **1.E.1** Hàm `\__olymp_setup_fonts_pdftex:`, `\__olymp_setup_fonts_unicode:`, `\__olymp_setup_lua_extras:`; gọi bằng `\sys_if_engine_pdftex:T`, `\sys_if_engine_xetex:T`, `\sys_if_engine_luatex:T`.
- [x] **1.E.2** Nhánh pdfTeX giữ nguyên gói: `T5`, `lmodern`, `amsmath, amssymb, mathtools, bm, mathrsfs` (hoặc thay sau 0.B.4), `microtype[tracking]`, `\olTrack` = `\textls[60]`.
- [x] **1.E.3** Nhánh Unicode: `unicode-math` + Latin Modern; `\bm` → `\mathbfit` (65, sửa lỗi chữ đậm đứng — đổi hành vi, ghi CHANGELOG, đánh dấu *thay đổi có chủ ý khỏi golden*).
- [x] **1.E.4** LuaTeX: `microtype` tracking; `\olTrack` = `\textls[60]` nếu hỗ trợ, ngược lại hàm đồng nhất.
- [x] **1.E.5** Gom bù ký hiệu Unicode (`\blacksquare`, `\square`, `\lozenge`, `\mdlgwhtsquare`…; 239–241, 345–349) vào **một** hàm; thay `\ifPDFTeX` ở `\qedsymbol` (238–242).
- [x] **1.E.6** Xoá dư thừa: `\RequirePackage[utf8]{inputenc}` (51) và `\providecommand{\gets}` (759) — kiểm tra `\gets` còn dùng ở `feqlist`.
- [x] **1.E.7** Chạy bộ test trên **cả ba engine**; ghi rõ các khác biệt hình ảnh nhánh Unicode.

**DoD:** không còn `\ifPDFTeX` rải rác; ba engine biên dịch sạch; thay đổi `\bm` được ghi lại.

### 3.F Gỡ các bản vá lõi (thực hiện sau 3.A–3.E)
*Tham chiếu `rev-004` mục 1.E.*

- [x] **1.F.1** `\def\@begintheorem` (1133–1144): thay bằng hook `\AddToHook{env/dinhly/begin}` (và các `bode`, `menhde`, `hequa`, `dinhnghia`) gọi `\__olymp_lot_entry:nnn`, **hoặc** `\declaretheorem` của `thmtools`; loại bỏ bản sao thân amsthm. Test: danh mục định lý (`\listoftheorems`) khớp golden; `nhanxet`, `claim` vẫn bị loại.
- [x] **1.F.2** `\renewcommand{\section}[2]` trong `olympbib` (1155): chuyển sang `\bibsection`/hook của `thebibliography`; test trên `article` **và** `book`.
- [x] **1.F.3** Không ghi đè toàn cục `\l@section` (1092–1101): chuyển vào phạm vi môi trường mục lục hoặc `titletoc`; bổ sung `\l@subsection`.
- [x] **1.F.4** Danh mục thay đổi hành vi (nếu có) ghi vào CHANGELOG.

**Ghi chú thực thi Phase 1 (2026-11-16)**
- Đã hoàn thành: 1.A (trừ 1.A.7), 1.C, 1.D, 1.E, 1.F.1, 1.F.2, 1.B.2/1.B.3/1.B.6. Chưa làm: **1.A.7** (giữ `pgfkeys`), **1.B.1, 1.B.4, 1.B.5, 1.B.7**, **1.F.3**.
- Dùng khối `\ExplSyntaxOn/Off` cục bộ + `\ProvidesPackage` thay vì `\ProvidesExplPackage` cho toàn tệp (mã LaTeX2e cũ chứa `_`, `~`, khoảng trắng); cầu nối `\ol@ifXXX{đúng}{sai}` cho mã cũ.
- `theme`/`mode` dùng `.code:n` (không phải `.choices:nn`) để giữ cảnh báo + giá trị mặc định như v2.x.
- 1.F.1 dùng đặc tả tiêu đề kiểu định lý (không dùng `env/.../begin` vì hook không thấy số/ghi chú). Hệ quả: chỉ 5 kiểu của gói tự vào `\listoftheorems`.
- Cổng thoát: 90 biên dịch = 88 PASS + 2 XFAIL; PDF `pdflatex`/`xelatex` khớp golden v2.1; `lualatex` chỉ khác ở tracking `\olTrack` (có chủ ý). Hiệu năng ×1,04.

**Cập nhật (đợt 2, 2026-11-16): Phase 1 hoàn tất.** 1.A.7, 1.B.1, 1.B.4, 1.B.5, 1.B.7, 1.F.3 đã làm xong (xem CHANGELOG, `tools/name-map.md`).
- 1.B.4: dùng `\NewDocumentCommand` với `+m`; macro đầu hàng bảng giữ `\newcommand` (protected làm hỏng `\omit`).
- 1.B.5: `shortnames` chỉ áp dụng cho macro Toán + `\listoftheorems`; môi trường `claim`/`subproof`... **chưa** có tên dài (hoãn: đổi tên môi trường gắn với bộ đếm/`\newtheorem`).
- 1.B.7: chỉ `thmtools` xung đột (`\listoftheorems`). `ntheorem` không kiểm tra (trùng chức năng với `amsthm`, không dùng chung).
- Kết quả: 129 biên dịch = 127 PASS + 2 XFAIL; 0 lỗi chặn.

### 3.G Cổng thoát Phase 1

- [x] Toàn bộ test xanh trên 3 engine; PDF khớp golden **trừ** các mục đã ghi (`\bm` Unicode…).
- [x] Bảng ánh xạ v2.0 → v3.0 đã đủ; mọi API công khai có alias hoặc giữ nguyên.
- [x] Tag `v3.0.0-alpha` (hoàn tất đợt 2 tại tag `v3.0.0-alpha2`).

---

## 4. Phase 2: Theme Refactoring & Code Deduplication (Tối ưu Giao diện & Dọn dẹp)

> Làm trên nền `v3.0.0-alpha`. Các thay đổi giao diện ở đây **được phép** khác golden; mỗi thay đổi phải ghi trong CHANGELOG và cập nhật golden có chủ ý.

### 4.A Thiết kế lại `classicbw` bằng tham số (thay khối 97 dòng)
*Thay:* khối `\ifol@bw … \fi` dòng 1250–1346 (ghi đè `keyestimate` 1261, `\ol@frontbanner` 1273, `\ol@guidebanner` 1279, `\olympexercises` 1286, `olympproblem` 1302, `postmortem` 1318, `\ol@conband` 1330, `\ol@solitem` 1336); `\ol@applytheme` (1229–1247).

- [x] **2.A.1** **Áp theme một lần, trước khi định nghĩa màu.** Hàm `\__olymp_apply_theme:` chạy ngay sau `\ProcessKeyOptions`, rồi mới `\definecolor` (thay dòng 75–85 và 1229–1247). Xoá `\pagecolor` gọi đôi (82, 1243) và các `\colorlet` phải gọi lại (81, 342, 1243–1245).
- [x] **2.A.2** Bảng tham số theme dạng khoá: `\keys_define:nn { vnolympiad / theme }` với các khoá `navy`, `crimson`, `teal`, `slate`, `ivory`, `cream`, `pagecolor`, `link-style`, `fill-mode`, `line-pattern`; `egmo`, `springer`, `aops` chỉ là **tập giá trị**.
- [x] **2.A.3** Bốn mức xám phân biệt cho `classicbw`: đề xuất `olNavy=gray 0`, `olSlate=gray 0.25`, `olTeal=gray 0.40`, `olCrimson=gray 0.55` — **chốt giá trị sau khi in thử**, vì thang xám trên máy in laser khác màn hình. Giữ phân biệt `bode` ≠ `menhde` (hiện cùng 2,5 pt; 225–227).
- [x] **2.A.4** Định nghĩa **kiểu nét biến thiên** (`\tikzset`/`\tcbset`): `olymp line/solid`, `…/dotted`, `…/double`, `…/dashdot`; thanh viền trái mỗi loại định lý dùng **kiểu nét + độ dày** riêng ở BW (thanh 3 / 2,5 / 2 / 1,5 pt và nét liền / chấm / đôi). Thay `borderline west={…}{0pt}{olX}` (223–229) bằng `olymp borderline/<loại>`.
- [x] **2.A.5** Phân biệt hình thức bổ trợ ở BW: ký hiệu đầu tiêu đề cho loại định lý (■ ◆ ▲ ○) tuỳ chọn, bật khi `bw=true`.
- [x] **2.A.6** Loại mảng đen đặc ở BW:
  - [x] `\olympmonograph` dải đầu (308): `colback=olNavy` → khung viền + gạch kép khi BW.
  - [x] Huy hiệu mục `\ol@secbadge` (135–144): bỏ `fill=olNavy` đặc, **sửa tam giác `olCrimson` vô hình** (142) bằng viền hoặc nền xám.
  - [x] `olex4` (904–909): tiêu đề "THỬ THÁCH" nền đen → viền.
  - [x] `colback=olCrimson!3!olIvory` (223) → trắng hẳn khi BW (loại xám 3 %).
- [x] **2.A.7** Thay từng ghi đè BW bằng **khoá style**: mỗi thành phần (`keyestimate`, `olympproblem`, `postmortem`, `\ol@conband`, `\ol@solitem`, `\ol@frontbanner`, `\ol@guidebanner`, `\olympexercises`) có **một** định nghĩa, đọc style `olymp/<thành phần>/<theme>`; xoá toàn bộ khối 1250–1346 sau khi test BW khớp golden mới.
- [x] **2.A.8** `hyperref`: khi `bw` dùng `hidelinks` hoặc `colorlinks=false`+gạch chân (1351); khi màu giữ `colorlinks=true`.
- [x] **2.A.9** Sửa tương phản 2 theme còn lại: `springer` `olCrimson` (1231) đậm hơn (≈ 140,100,10); `aops` `olTeal` (1236) ≈ 0,120,108; viết test tính tỉ lệ tương phản ≥ 4,5 : 1 (script Python `-I`).
- [x] **2.A.10** Đổi mặc định `pagecolor` thành **trắng** (82) và cập nhật golden; kèm `pagecolor=ivory`.
- [ ] **2.A.11** Test in thử: xuất PDF `classicbw`, in/photo đen trắng, xác nhận Định lý/Bổ đề/Mệnh đề/Hệ quả phân biệt được bằng mắt (có checklist chụp ảnh).
- [x] **2.A.12** Cập nhật `\ol@solitem`, `\ol@conband` v.v. trước đó đã sửa ở Phase 0 để tránh sửa hai nơi — đảm bảo **không còn bản BW riêng**.

**DoD:** `grep` không còn `\ifol@bw`/`\bool_if:NT \l__olymp_bw_bool` bao cả môi trường; tổng số dòng giảm ≥ 80; ảnh BW đạt checklist 2.A.11.

### 4.B Chuẩn hoá `tcolorbox` (`olthmbase`) và hợp nhất `proof`/`chungminh`
*Tham chiếu:* `olthmbase` (213–221), `\tcolorboxenvironment` (222–235), `proof` (243–249), `chungminh` (250, 354–364), `claim` (374–380), `dinhnghia` (230–235).

- [x] **2.B.1** Họ style gốc: `olymp box/base` (các thuộc tính chung: `enhanced jigsaw, breakable, sharp corners, arc=0pt, outer arc=0pt`), `olymp box/accent`, `olymp box/title`; `olthmbase` thành **bí danh** của `olymp box/base` để không vỡ mã người dùng.
- [x] **2.B.2** Biến khoảng cách một nơi: `\l__olymp_box_skip_dim` (hiện 12/14/18 pt rải rác; `before skip`/`after skip`: 218–219, 235, 359–360, 379–380, 713–714, 728, 750, 807, 824, 858, 900) — chọn giá trị tối thiểu ≈ 1 dòng cơ sở (≈ 16 pt ở 11 pt, `\linespread{1.18}` dòng 92).
- [x] **2.B.3** `dinhnghia` (230–235) dùng `olymp box/base` + khung đầy đủ qua khoá `frame=full`; không lặp thuộc tính.
- [x] **2.B.4** Phân cấp thanh viền: 3 / 2,5 / 2 / 1,5 pt (hiện 3 / 2,5 / 2,5 / 2).
- [x] **2.B.5** `claim` (374–380) thêm `breakable`; test khẳng định dài không gây `Overfull \vbox`.
- [x] **2.B.6** `keyestimate` (798–809): **chọn** (a) giữ `drop fuzzy shadow` và đồng nhất cho `olympproblem`, hay (b) thay bằng viền kép như BW (1264). Trước khi chọn, viết test ngắt trang giữa hộp (còn *cần kiểm chứng* trong `rev-002`).
- [x] **2.B.7** **Hợp nhất `proof` và `chungminh`:**
  - [x] Giữ **một** định nghĩa `chungminh` (hộp `tcolorbox` 354–364 với vạch dọc, ■ `olCrimson`).
  - [x] `proof` thành bí danh: `\renewenvironment{proof}[1][\proofname]{\chungminh[#1]}{\endchungminh}` (hoặc `\NewEnvironmentCopy`), bảo toàn `\qedhere` (kiểm tra `\pushQED`/`\popQED` ở 361–363).
  - [x] Xoá định nghĩa cũ `\renewenvironment{proof}` (243–249) và `\newenvironment{chungminh}` (250).
  - [x] Test: `\qedhere` trong `align*`, chứng minh nhiều trang, `\begin{proof}[Chứng minh của Định lý]`, `subproof` lồng.
- [x] **2.B.8** Dọn ghi đè còn sót (A6): `nhanxet` (201–209 vs 399–403) giữ bản `olremarkB`; `\olymphint`/`\olympsol`/`olympex`/`\ol@stars` đã hợp nhất ở Phase 1 — xác nhận không còn định nghĩa trùng bằng script đếm `\newcommand|\renewcommand` theo tên.
- [x] **2.B.9** Tuỳ chọn `thmbody=upright|italic` (191–200) vì tiếng Việt có dấu nghiêng khó đọc; mặc định giữ `italic` để khớp golden.
- [x] **2.B.10** Cập nhật golden, ghi CHANGELOG từng thay đổi nhìn thấy được (thanh viền, khoảng cách, nền BW).

**DoD:** chỉ còn một định nghĩa cho mỗi môi trường/macro (script kiểm tra bằng `grep` trả về trống); test ngắt trang xanh; mọi hộp dùng cùng biến khoảng cách.

**Ghi chú thực thi Phase 2 (2026-11-16)**
- Hoàn thành trừ **2.A.11** (in thử giấy; mới xem ảnh trang trên màn hình). **2.A.2 đã xong** (bảng màu theo khoá `vnolympiad / palette` + khoá `palette={...}`; các khoá `link-style`/`fill-mode`/`line-pattern` không làm vì đã đạt bằng màu ngữ nghĩa).
- 2.A.3: xám classicbw = 0 / 0,22 / 0,33 / 0,45 (tương phản chữ 21 / 11,7 / 7,6 / 4,7 : 1); cần chốt lại sau khi in.
- 2.B.2: hai bậc khoảng cách (`\olympboxskip` 14pt, `\olympboxskipminor` 8pt) thay vì một biến duy nhất; hộp nhỏ giữ khoảng cách hẹp để chứng minh/khẳng định không bị loãng.
- 2.B.6: giữ bóng đổ ở theme màu, viền kép ở classicbw; đã kiểm thử ngắt trang (`boxes-break`). Không áp bóng cho `olympproblem`.
- 2.B.4: thanh bên 3 / 2,5 / 2 / 1,5 pt ở theme màu.
- Kết quả: 147 biên dịch = 145 PASS + 2 XFAIL; golden cập nhật có chủ ý (xem CHANGELOG).

### 4.C Cổng thoát Phase 2

- [x] Test xanh 3 engine; tương phản theme đạt. - [ ] BW đạt checklist in thử (mới xem trên màn hình).
- [x] README mô tả 4 theme + khoá tuỳ biến; CHANGELOG đủ.
- [x] Tag `v3.0.0-beta`.

---

## 5. Quản lý rủi ro

| Rủi ro | Khả năng | Tác động | Giảm thiểu |
|---|---|---|---|
| Hook của kernel không tương đương hành vi `\@begintheorem` bản sao (1.F.1) | Trung bình | Danh mục định lý lệch | Giữ test `toc-lot-bib` golden; có phương án dự phòng `thmtools` |
| `l3keys` đổi cách phân tích giá trị chứa dấu phẩy/ngoặc ở khoá lưới (1.A.7) | Trung bình | Vỡ cú pháp ô lưới | Test `grid` với ô `{1,2}`; giữ `pgfkeys` nếu cần |
| `\foreach` + biến `expl3` (1.B.3) | Cao | Lỗi khai triển | Thay từng macro, chạy test sau mỗi lần; ghi ngoại lệ |
| Thay đổi `\bm` Unicode (1.E.3) khác hình | Thấp | Sai khác golden | Ghi CHANGELOG, cập nhật golden riêng nhánh Unicode |
| Số dòng tham chiếu lệch sau mỗi commit | Chắc chắn | Khó truy vết | Luôn tra theo **tên macro**; kèm hash `v2.0-baseline` |
| Thư mục chưa là git repo | Hiện tại | Mất khả năng quay lại | Thực hiện 0.A.1 trước (xin phép người dùng) |

---

## 6. Phụ thuộc giữa các tác vụ (tóm tắt)

- 0.A (mọi mục) → 0.B → mọi Phase sau.
- 0.B.1 + 0.B.2 → 1.D (cấu trúc dữ liệu `seq` mang khoá duy nhất và ảnh chụp bộ đếm).
- 1.A → 1.C (cờ `bool` lấy từ khoá) → 2.A.1 (theme).
- 1.D, 1.E → 1.F (gỡ vá lõi dùng hook).
- 2.A xoá bản BW của `\ol@solitem` → phải sau khi 0.B.1/0.B.2 đã sửa **cả hai bản**.
- 2.B.7 (`proof`↔`chungminh`) → sau 1.F.1 để danh mục định lý không bị ảnh hưởng.

## 7. Ngoài phạm vi kế hoạch này (xem `rev-004`)

Phase 3 (mở rộng TikZ hình học, `\olympgrid` cú pháp ô chứa `/`, `compat=1.18`, `feqlist`), Phase 4 (hệ gợi ý/lời giải theo `.aux`) và Phase 5 (tài liệu, phát hành) sẽ được lập kế hoạch riêng sau khi hoàn tất `v3.0.0-beta`.

*Việc tiếp theo đề xuất:* thực hiện **0.A.1–0.A.8** (hạ tầng kiểm thử), chưa động vào `vnolympiad.sty`.

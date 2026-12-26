# Nhật ký thay đổi — vnolympiad.sty

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo SemVer.

## [3.1.1] - 2026-11-16

### Thêm
- `\olympparallelmark[n]{A}{B}`: `n` mũi tên `>` ở giữa đoạn `AB` (mm tuyệt đối; dùng được trong `scope` có `xshift`/`rotate`); test `geo-parallelmark`.

### Sửa
- (`geo=fastgeo`) Đơn vị toạ độ dùng để đổi mm (`\olympangle`, `\olympright`, `\olympequal`, `\olympparallelmark`) **cộng nhầm phần tịnh tiến** `xshift`/`yshift`/`shift`: trong `tikzpicture[xshift=…]` hoặc `scope[xshift=…]` ký hiệu bị co về ≈ 0. Nay dùng `T(1,0) − T(0,0)`; test `geo-units` thêm hai ca có dịch chuyển.

## [3.1.0] - 2026-11-16 (plan-002: backend `fastgeo`; tổng hợp các bản alpha/beta)

`fastgeo` đã có giấy phép CC0 (D4 xong); không đóng gói cùng gói này. `vnolympiad` 3.1.0, `vnolympiad-geo` 1.0.0. Mặc định không đổi (`geo=tikz`; không hồi quy hiệu năng: 1,05× v2.1, 253 PASS + 2 XFAIL).

### Thêm
- Khoá `geo=tikz|fastgeo|auto`, `geo-degenerate=error|warn`; gói `vnolympiad-geo.sty` (theme `vnolympiad`, `olympgeofigure`, `\olympgeocheck`, `\olympimport`).
- 21 lệnh dựng hình mới (trung điểm, tâm nội/bàng tiếp, đối xứng, nghịch đảo, giao điểm, tiếp điểm, vuông góc/song song/phân giác, trục đẳng phương, Simson/Steiner, vẽ đường/đoạn, `\olympequal`, `\olymplabelauto`).
- Tài liệu: `docs/geo-quickstart.md`, `docs/geo-migration.md`, `docs/compat-geo.md`; công cụ `tools/perf_geo.py`, `tools/geo_precision.py`; demo có hình dựng bằng `fastgeo` (`geo=auto`).

### Thay đổi nhìn thấy được (chỉ khi `geo=fastgeo`)
- Góc luôn là góc nhỏ hơn 180°; suy biến báo lỗi nêu tên đối tượng; độ chính xác 16 chữ số.

### Hiệu năng / chưa làm
- `geo=fastgeo` ≈ 1,26× `geo=tikz` (60 hình). Chưa làm: gửi yêu cầu Y3–Y6 cho chủ kho `fastgeo` (Y1 giấy phép đã xong); cân nhắc `geo=auto` làm mặc định ở 3.2.

## [3.1.0-beta4] - 2026-11-16 (plan-002, Phase 5: ma trận kiểm thử)

### Thêm
- Test `geo-class-article|report|book` (×`geo=tikz|fastgeo`), `geo-load-order-a|b|c`, `geo-units`.
- `tools/geo_precision.py` (O, H so với công thức giải tích: `fastgeo` ≤ 2·10⁻¹¹, `calc` tới 8·10⁻²), `docs/compat-geo.md` (ma trận engine × lớp × backend).
- Kết quả: 3 engine, 0 lỗi chặn.

## [3.1.0-beta3] - 2026-11-16 (plan-002, Phase 4: hiệu năng và độ bền)

### Thay đổi
- Nhập toạ độ TikZ có **bộ nhớ đệm**: bỏ qua khi toạ độ vật lý, đơn vị và giá trị điểm `fastgeo` đều không đổi từ lần nhập trước (đổi toạ độ, đổi `scale`, hoặc ghi đè điểm bằng `\GeoPoint` đều buộc nhập lại). Hiệu năng 60 hình: `geo=fastgeo` 1,7× → **1,26×** `geo=tikz` (ngưỡng 1,5×).

### Thêm
- `tools/perf_geo.py` (đo tỉ lệ, trả mã thoát 1 nếu vượt ngưỡng).
- Test `geo-robust` (đổi toạ độ/đơn vị/ghi đè giữa hai lần gọi; 400 hình cùng id) và `geo-robust-error` (lỗi suy biến ở hình 1, hình 2 vẫn đúng).
- Hợp đồng `fastgeo`: `qa/test_backend_api.py` (14 kind, 94 thuộc tính, fastgeo 2.4.0) ổn định.

## [3.1.0-beta2] - 2026-11-16 (plan-002, Phase 3: lệnh dựng hình mới)

Mặc định không đổi (`geo=tikz`). Chỉ có khi nạp `vnolympiad-geo`:

### Thêm
- Điểm: `\olympmidpoint`, `\olympcentroid`, `\olympincenter`, `\olympexcenter`, `\olympreflect`, `\olymppointreflect`, `\olympinvert`, `\olympintersect`, `\olympintersectlc`, `\olympintersectcc`, `\olymptangentpoints`.
- Đường: `\olympperp`, `\olympparallel`, `\olympbisector`, `\olympradicalaxis`, `\olympsimson`, `\olympsteiner`; vẽ: `\olympstraight`, `\olympsegment`, `\olympextline`, `\olympequal`, `\olymplabelauto`.
- Test `geo-new` (kiểm tra số học từng lệnh, 3 engine) và `geo-new-degenerate`.
- Chưa làm: `\olympparallelmark` (dấu song song).

## [3.1.0-beta] - 2026-11-16 (plan-002, Phase 2: lệnh hình học tính bằng `fastgeo`)

**Mặc định không đổi** (`geo=tikz`); toàn bộ golden hiện có khớp. Chỉ khi `geo=fastgeo|auto` (có `fastgeo`):

### Thay đổi (chỉ ở chế độ `fastgeo`; cùng chữ ký)
- `\olympcircumcenter`, `\olymporthocenter`, `\olympfoot`, `\olympcircumcircle` tính bằng `fastgeo` (`\GeoCircumcenterFromPoints`, `\GeoOrthocenter`, `\GeoLine`+`\GeoSolve{type=project}`, `\GeoCircle{through=…}`); tham số điểm là **toạ độ TikZ** (nhập tự động) **hoặc** id đối tượng `fastgeo`; kết quả được xuất thành `\coordinate`.
- `\olympangle`, `\olympright` → `\GeoMarkAngle`, `\GeoMarkRightAngle`: bán kính/cạnh vẫn là **mm tuyệt đối** (đổi sang đơn vị toạ độ bằng `|\pgfpointtransformed{\pgfpointxy{1}{0}}|`, tự bù `scale=`/`rotate=`); **góc luôn là góc nhỏ hơn 180°** (hết "góc phản xạ" khi nhập ngược chiều).
- `\olymppoint` tự xuất đối tượng `fastgeo` chưa có toạ độ; thân vẽ tách ra `\ol@tikz@olymppoint` (không đổi ảnh).
- Suy biến (ba điểm thẳng hàng…): `Package vnolympiad Error` (hoặc cảnh báo khi `geo-degenerate=warn`) **nêu tên đối tượng**; điểm không được tạo → không còn điểm `(0,0)` ngầm.

### Thêm
- `\olympimport{A,B,C}`: nhập toạ độ TikZ thành điểm `fastgeo` cùng tên (đọc `\pgfpointanchor` chia cho vector `x`,`y` chưa biến đổi: đúng cả khi có `scale`, `rotate`, `xshift`; cảnh báo khi đơn vị < 0,05 cm).
- `docs/geo-migration.md` (cách chuyển, thay đổi nhìn thấy được, giới hạn).
- Test `geo-compat@{tikz,fastgeo}` (cùng mã nguồn, so ảnh hai backend: khác biệt lớn nhất 0,08 % ≤ ngưỡng 0,4 %), `geo-precision`, `geo-import`, `geo-angle-orientation`, `geo-legacy-degenerate-{error,warn}`; trình chạy in kết quả so song song.

### Đo (một máy, pdfLaTeX)
- 60 hình, mỗi hình 4 dựng + 2 ký hiệu + 6 điểm: `geo=tikz` 4,2 s; `geo=fastgeo` 7,1 s (≈ 1,7×, gồm ≈ 0,5 s nạp `fastgeo`). Mục tiêu ≤ 1,5× thuộc Phase 4.
- Độ chính xác: tam giác gần thẳng hàng h=0,5 cm đúng ≤ 10⁻³ cm khi nhập từ `\coordinate`; điểm do `\GeoPoint` tạo đúng đầy đủ. **Nhập từ `\coordinate` ở h=0,05 cm còn sai ≈ 9·10⁻³ cm** (sai số 1,5·10⁻⁵ pt bị khuếch đại; bản `calc` sai 0,30).
- Kết quả: 211 PASS + 2 XFAIL, 0 lỗi chặn (3 engine, fastgeo 2.4.0).

### Chưa làm (Phase 3–7)
- Tối ưu hiệu năng (ngưỡng ≤ 1,5×), tài liệu `API_REFERENCE` đầy đủ, phát hành (giấy phép `fastgeo`).

## [3.1.0-alpha] - 2026-11-16 (plan-002, Phase 1: khung backend `fastgeo`)

**Mặc định không đổi**: `geo=tikz`; toàn bộ golden hiện có khớp (151 PASS + 2 XFAIL như trước).

### Thêm
- Khoá `geo=tikz|fastgeo|auto` (mặc định `tikz`, bị khoá sau khi nạp như `theme`) và `geo-degenerate=error|warn` (mặc định `error`). Giá trị sai → cảnh báo + giá trị mặc định.
- `vnolympiad-geo.sty` (**mới**): gói giao diện (front end) của `fastgeo` ≥ 2.4 — nạp `fastgeo-draw`, kiểm phiên bản, định nghĩa **theme `vnolympiad`** (mỗi phần tử gọi tên style sẵn có: `olympline`, `olympcircle`, `olympaux`, `olymp angle`, `olymplabel`, `olympconcyclic`, `olympcurve`…), môi trường **`olympgeofigure[opts]`** (= `geofigure[theme=vnolympiad,...]`, đặt `on-error` theo `geo-degenerate`), và **`\olympgeocheck{id}{mô tả}`** (báo lỗi/cảnh báo có nêu tên đối tượng khi đối tượng `fastgeo` không xác định).
- Nạp tự động: `geo=fastgeo` (lỗi rõ ràng nếu thiếu `fastgeo-draw.sty`) hoặc `geo=auto` (nếu có; ngược lại tự lùi về TikZ kèm `\PackageInfo`). `hyperref` vẫn nạp sau cùng.
- Màu ngữ nghĩa `olFillPoly` (`olNavy!7` | `white` ở `classicbw`) cho phần tử `fill` của theme.
- `tests/run_tests.py`: biến môi trường `FASTGEO_DIR` (thư mục gốc của `fastgeo`, không đệ quy), trạng thái `SKIP` cho test `geo-*` khi thiếu, cờ `%! no-fastgeo`, in phiên bản `fastgeo`, và kiểm `qa/lint_frontend.py` của `fastgeo` cho `vnolympiad-geo.sty` (`0 private name(s) used`).
- 16 test mới: `geo-theme@{egmo,springer,aops,classicbw}` (hình do `fastgeo` tính, vẽ bằng style `vnolympiad`, 3 engine), `geo-order-draw-first`, `geo-auto-with`, `geo-auto-without`, `geo-missing`, `geo-locked`, `geo-invalid`, `geo-degenerate-error`, `geo-degenerate-warn`, `geo-nested-scope`.

### Chưa làm (các phase sau của plan-002)
- Chưa chuyển lệnh nào sang `fastgeo` (`\olympcircumcenter`… vẫn là TikZ/`calc`): Phase 2.
- Chưa có lệnh đổi mm ↔ đơn vị toạ độ, cầu TikZ → `fastgeo`, lệnh mới (Phase 2–3), tài liệu `API_REFERENCE` đầy đủ cho backend (Phase 6).
- Phụ thuộc phát hành: giấy phép của `fastgeo` (D4) chưa có.

## [3.0.0-beta] - 2026-11-16 (Phase 2: theme và dọn mã trùng)

Có thay đổi **nhìn thấy được** (golden đã cập nhật có chủ ý sau khi xem ảnh trang).

### Thay đổi nhìn thấy được
- **Nền trang mặc định là TRẮNG** (trước: kem ngà). `pagecolor=true` bật lại nền kem; `nopagecolor` vẫn hợp lệ.
- **Thanh bên định lý** 3 / 2,5 / **2** / **1,5** pt (trước 3 / 2,5 / 2,5 / 2): `bode` và `menhde` không còn giống nhau.
- **Khoảng cách hộp** thống nhất 2 bậc: `\olympboxskip` (14pt plus 2pt minus 2pt) cho hộp lớn (định lý, bài toán, mấu chốt, cấu hình, bình luận, hình), `\olympboxskipminor` (8pt plus 2pt minus 2pt) cho hộp nhỏ (chứng minh, khẳng định, phân tích, bài tập). Trước: 5-18 pt rải rác.
- **`proof` = `chungminh`**: một giao diện (vạch dọc + ■), `\qedhere` vẫn dùng được. `claim` nay **ngắt được trang**.
- **Màu**: `springer` crimson (140,100,10) và `aops` teal (0,120,108) được làm tối để đạt tương phản ≥ 4,5 : 1.
- **classicbw viết lại**: 4 mức xám có tương phản chữ ≥ 4,5 : 1 (0 / 0,22 / 0,33 / 0,45); không còn mảng đen/xám đặc (dải chuyên đề, huy hiệu mục, tiêu đề bảng, "THỬ THÁCH", thanh lời giải...); các loại định lý phân biệt bằng **kiểu nét** (thanh đặc / đôi / vừa / mảnh) và **ký hiệu đầu tiêu đề** ■ ◇ △ ○; hộp "mấu chốt" dùng viền kép; liên kết `hidelinks`.

### Thay đổi cấu trúc
- **Bảng màu định nghĩa MỘT lần** (`\ol@definepalette`) sau khi biết theme; bỏ `\ol@applytheme` chạy cuối tệp, `\pagecolor`/`\colorlet` gọi đôi. Thêm màu ngữ nghĩa `olBg*`, `olKey*`, `olTitleBox*`, `olBand*` (theme màu = tint của màu mực; classicbw = trắng/mực).
- **Khối `\ifol@bw` 97 dòng bị xoá**: các môi trường dùng chung một định nghĩa; khác biệt classicbw nằm ở màu ngữ nghĩa, vài style (`olymp thm frame`, `olymp keyeffect`, `olymp bar/*`, `olymp badge draw`) và hai helper `\ol@barline`, `\ol@tintbox`.
- **Họ style `olymp box/*`** (`base`, `major`, `minor`, `pad`, `framed`, `head`, `label`); `olthmbase` là bí danh.
- Khoá mới `thmbody=italic|upright` (chữ nội dung định lý).
- Xoá mã chết: `olremark`, `nhanxet` bản đầu, `chungminh` bản đầu, `proof` cũ.

### Kiểm thử
- Thêm `boxes-break` (ngắt trang trong định lý/claim/mấu chốt/bình luận/bài toán/cấu hình), `theorems-bw-distinct`, biến thể `theorems@{classicbw,thmbody-upright}`, `proof-claim@classicbw`, `options@pagecolor-ivory`; `tools/contrast_check.py` (tương phản 4 theme, đạt).
- Kết quả: 147 biên dịch = 145 PASS + 2 XFAIL, 0 lỗi chặn; hiệu năng ×1,01.

### Bổ sung 2.A.2 (bảng màu theo khoá `l3keys`)
- 4 theme là 4 **bộ giá trị** của module khoá `vnolympiad / palette` (`navy`, `crimson`, `teal`, `slate`, `ivory`, `cream`; giá trị dạng `<mô-hình>:<giá-trị>`, ví dụ `RGB:18,42,78`, `gray:0.22`). `\ol@definepalette` không còn 4 nhánh `\ol@iftheme`.
- Khoá mới `palette={...}` cho người dùng ghi đè từng màu: `\usepackage[theme=aops, palette={crimson={RGB:200,0,60}}]{vnolympiad}`. Màu sai định dạng chỉ cảnh báo. `palette` bị khoá sau khi nạp gói (như `theme`).
- Ghi chú kỹ thuật: ký tự `:` trong `.sty` có catcode 11 còn trong tuỳ chọn người dùng là catcode 12 → giá trị được đổi sang chuỗi (`\tl_to_str:n`) và tách bằng `\c_colon_str`.
- Test mới `palette-override`, `palette-invalid`; `tools/contrast_check.py` đọc bộ giá trị từ khoá. Màu các theme **không đổi** (golden khớp). Kết quả: 153 biên dịch = 151 PASS + 2 XFAIL.
- Chưa làm: các khoá `link-style`, `fill-mode`, `line-pattern` của plan (ý định đã đạt bằng màu ngữ nghĩa + `\ol@ifbw`); 2.A.11 in thử giấy/photo đen trắng (mới xem trên màn hình; giá trị xám cần chốt lại sau khi in).

## [3.0.0-alpha] - 2026-11-16 (Phase 1: lõi expl3)

Không đổi API công khai; PDF của `pdflatex`/`xelatex` **khớp golden** của v2.1. Hiệu năng (300 bài tập, 114 trang) ≈ v2.1 (×1,04).

### Thay đổi
- **Tuỳ chọn bằng `l3keys`** (`\keys_define:nn { vnolympiad }` + `\ProcessKeyOptions`): `theme`, `mode`, `pagecolor` (`nopagecolor` giữ tương thích). Tự cắt khoảng trắng (`theme = aops` nay hợp lệ), giá trị sai → cảnh báo + về mặc định như v2.x. Thêm `\olympsetup{...}`: `mode` đổi được bất cứ lúc nào; `theme`/`pagecolor` bị khoá sau khi nạp gói (cảnh báo).
- **Cờ `\newif` → `bool` expl3** (`\l__olymp_*_bool`), có cầu nối `\ol@ifbw`, `\ol@ifpagecolor`, `\ol@ifshowhint`... cho mã LaTeX2e cũ. Lưới `chess`/`swap` cũng là `bool`.
- **`etoolbox` đã bỏ**: `\xappto` → chuỗi `seq` (`\g__olymp_hints_seq`, `\g__olymp_sols_seq`, `\g__olymp_inline_seq`) + `prop` cho "bài có lời giải"; `\apptocmd{\normalsize}` → hook `cmd/normalsize/after` + `\AtBeginDocument`; `\AtBeginEnvironment`/`\AfterEndEnvironment` → `\AddToHook{env/olympex/...}`; `\ifblank/\ifdefempty/\ifstrequal` → `\tl_if_*`/`\str_if_eq` qua cầu nối.
- **Phát hiện engine bằng module `sys`** (`\ol@ifpdftex/xetex/luatex`), bỏ `iftex`. Nhánh Unicode: `\bm` nay là chữ đậm **nghiêng** (`\mathbfit`); **LuaTeX** bật `microtype` tracking (`\olTrack` hoạt động; golden lualatex đã cập nhật có chủ ý, ~0,2 % điểm ảnh ở tiêu đề hoa).
- **Gỡ bản sao `\@begintheorem` của amsthm**: danh mục định lý nay ghi từ đặc tả tiêu đề của 5 kiểu định lý (`olcrimson`, `olteal`, `olnavy`, `olslate`, `oldefn`). *Khác biệt:* môi trường định lý tự khai báo bằng kiểu khác (ví dụ `plain`) không còn tự vào `\listoftheorems`.
- **`olympbib`/tên gọi** chạy với lớp `book`/`report` (thêm `\chapter`, `\providecommand{\refname}`, `\bibname`): trước đây `book` lỗi `\refname undefined`.
- **Không gian tên**: biến vòng lặp `\olI,\olR,\olr,\olc,\olfill,\olE,\olidx,\olPi` → `\ol@angi,\ol@angr,\ol@gr,\ol@gc,\ol@gfillc,\ol@ge,\ol@gidx,\ol@pi`. Style TikZ mới `olymp angle`, `olymp tangent`, `olymp brick` (tên cũ `olympangle`, `olymptangent`, `olympbrick` là bí danh).
- Xoá mã chết: `\olymphint`/`\olympsol` bản đầu bị ghi đè.

### Kiểm thử
- Thêm `grid-swap`, `options-invalid`, `options-setup`, `bib-book`; runner hỗ trợ `%! expect-warning:`. `options@spaces` đã xanh (A2 được vá). `tools/perf_test.py` đo hiệu năng.
- Kết quả: 90 biên dịch = 88 PASS + 2 XFAIL (`title-math` trên xelatex/lualatex), 0 lỗi chặn.

### Hoàn tất Phase 1 (đợt 2)
- **1.A.7** `pgfkeys` `/olymp/grid`, `/prob`, `/ex` → `l3keys` (`vnolympiad / grid | prob | ex`); cú pháp người dùng giữ nguyên. Bỏ `olympex` bản đầu (mã chết).
- **1.B.5** Tên dài `\olympord`, `\olymplcm`, `\olympvp`, `\olymplegendre`, `\olymppow`, `\olympradaxis`, `\olympcrossratio`, `\olympdirectedangle`, `\olympcyc`, `\olympsym`, `\olymplistoftheorems`; tên ngắn do tuỳ chọn `shortnames` (mặc định bật), trùng tên thì giữ của người dùng và cảnh báo.
- **1.B.4** 34 lệnh công khai chuyển sang `\NewDocumentCommand` với đối số `+m` (long như `\newcommand`). Bài học: `m` thường *không* long; test `long-args` (tóm tắt nhiều đoạn, `\olympsol` nhiều đoạn) bắt lỗi này. Các macro đầu hàng bảng (`\notation`, `\notationgroup`, `\atlasrow`, `\feqsub`) giữ `\newcommand` vì lệnh protected làm hỏng `\omit`/`\multicolumn` đầu ô.
- **1.B.7** Kiểm tra xung đột (`tests/testfiles/compat-*.tex`): `bussproofs`, `cleveref`, `physics`, `siunitx`, `tkz-euclide` (trước/sau) **không xung đột**; `thmtools` xung đột duy nhất ở `\listoftheorems` → nạp `thmtools` trước (tên ngắn tự nhường, cảnh báo) hoặc `shortnames=false`.
- **1.F.3** `\l@section` kiểu riêng chỉ trong `\olymptableofcontents` (nhóm cục bộ); `\tableofcontents` chuẩn dùng kiểu của lớp; `\l@subsection` đổi màu `olSlate` trong mục lục riêng.
- **1.B.1** `tools/name-map.md`: bảng ánh xạ tên v2.0 → v3.0 và các thay đổi hành vi.
- Kết quả: 129 biên dịch = 127 PASS + 2 XFAIL (`title-math` trên xelatex/lualatex), 0 lỗi chặn.

## [2.1] - 2026-11-16

Bản vá P0 trên nền v2.0 (chưa chuyển `expl3`).

### Sửa
- **D1** Neo/nhãn `olex@N`, `olhint@N`, `olsol@N` và neo hyperref `olex.N` trùng giữa các khối `\olympexercises`: thêm bộ đếm `olexblk` và khoá `\ol@exkey` (= khối.số), `\ol@link` khai triển tên đích trước khi dùng. **Số hiển thị "Bài tập N" giữ nguyên** (khác kế hoạch gốc: không thêm số chương để không đổi giao diện; hai lời giải cùng số ở hai khối vẫn cùng tiêu đề nhưng liên kết đã đúng).
- **D2** Lời giải được in ở cuối tài liệu nay mang đúng ngữ cảnh: `\olympsol` chụp `section`; `\ol@solcontext` đặt lại `section`, đánh lại `equation` từ 1 trong mỗi lời giải, neo `\theHequation` riêng (`olsol.<khoá>.n`). Số phương trình/`\ref` trong lời giải là `<mục>.<n>` đúng mục khai báo (trước đây luôn theo mục cuối). Chữ ký nội bộ `\ol@hintitem` (4→5 tham số) và `\ol@solitem` (4→6) đổi.
- **D5** `\olympcobweb` không còn `Þf\olCx/\olCy` toàn cục: dùng `\ol@cobx/\ol@coby` cục bộ trong nhóm, vòng `\@whilenum`; kiểm tra số bước ≥ 1.
- **U6** Cảnh báo `Token not allowed in a PDF string`: thêm `\ol@setpdfinfo`; `\olympmonograph` và `\olymptitlepage` nhận tham số tuỳ chọn đầu `[tiêu đề PDF]`; khi bỏ trống, tiêu đề được dùng nhưng tắt cảnh báo hyperref (phần toán lược khỏi tiêu đề PDF). **Hạn chế còn lại:** với `xelatex`/`lualatex`, tiêu đề chứa toán mà không có `[pdftitle]` vẫn gây lỗi (có sẵn từ v2.0).
- **U14** Cảnh báo `Font shape U/rsfs/m/n in size <22> not available`: khai báo lại `ursfs.fd` (cỡ ≥ 8 pt dùng `rsfs10` phóng).
- **D4** `\olympcircumcenter`: ba điểm gần thẳng hàng (|sin| < 0,002) nay báo `Package vnolympiad Error` rõ ràng thay vì lỗi số học PGF.

### Thay đổi kiểm thử
- Thêm `title-math-pdftitle`; `expected-red` chỉ còn `options@spaces` (vá ở 1.A) và `title-math` trên xelatex/lualatex.
- Kết quả: 78 biên dịch = 73 PASS + 5 XFAIL; ảnh golden của các test cũ **không đổi**.

## [Chưa phát hành]

### Thêm (hạ tầng, Phase 0.A — chưa sửa `vnolympiad.sty`)
- `tests/run_tests.py`: bộ chạy test 3 engine (`pdflatex`, `xelatex`, `lualatex`), lọc log, so ảnh trang với golden.
- `tests/testfiles/`: 13 chủ đề test (+ 9 biến thể tuỳ chọn của `options`) và 3 test hồi quy P0 + 1 test suy biến.
- `tests/golden/`: ảnh trang 50 dpi chuẩn của **v2.0** (`pdflatex`, `xelatex`, `lualatex`).
- `tools/compare.py`: so sánh ảnh trang (ngưỡng mặc định 0,2 % điểm ảnh khác).
- `tests/expected-red.txt`: 5 test PHẢI đỏ trên v2.0 (D1, D2, D4, D5, U6, A2).
- `tests/known-issues.txt`: danh sách cảnh báo đã biết được bỏ qua (hiện trống: v2.0 sạch ở mọi test xanh).

### Mốc
- Tag `v2.0-baseline`: `vnolympiad.sty` v2.0 nguyên trạng.

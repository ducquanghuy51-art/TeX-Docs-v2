# plan-002 — Kế hoạch tích hợp `fastgeo` làm backend tính toán hình học cho `vnolympiad`

- **Ngày lập:** 2026-11-16
- **Căn cứ:** [`reviews/rev-005_2026-11-16_fastgeo-backend-compatibility.md`](../reviews/rev-005_2026-11-16_fastgeo-backend-compatibility.md) (bằng chứng, số đo, rủi ro), `plans/plan-001_*` (nền: v3.0.0-beta2, bộ test, golden).
- **Phạm vi bước này:** chỉ lập kế hoạch. **Chưa sửa** `vnolympiad.sty` hay `fastgeo`. Số dòng trích dẫn là của `vnolympiad.sty` 3.0.0-beta2 (tra theo **tên macro** vì dòng sẽ lệch).
- **Nguồn `fastgeo`:** `D:\1. TexLive Wrapper\Package_Sources\GeoCompute` (fastgeo **2.4.0**, fastgeo-draw **0.2.0**, TeX Live 2025). Viết tắt: **FG** = `fastgeo.sty`, **FGD** = `fastgeo-draw.sty`.
- **Quy ước:** `- [ ]` mỗi việc; **DoD** = tiêu chí hoàn thành; **Cổng** = điều kiện bắt buộc trước khi sang bước sau; cỡ việc **S** (≤ 1 giờ), **M** (≤ nửa ngày), **L** (≥ 1 ngày).

---

## 1. Mục tiêu, nguyên tắc, ngoài phạm vi

### 1.1 Mục tiêu

1. Phần **tính toán** của hình học phẳng (tâm ngoại tiếp, trực tâm, chân đường vuông góc, đường tròn ngoại tiếp, góc, …) do **FG** thực hiện: số 16 chữ số, không lỗi `Dimension too large`, xử lý suy biến có kiểm soát.
2. Phần **style** (màu, nét, nhãn, ký hiệu góc, `classicbw`) **vẫn là của `vnolympiad`**, hiện thực bằng **một theme** `\GeoDefineTheme{vnolympiad}{…}` gọi tên các style TikZ đã có (`olympline`, `olympcircle`, `olymp angle`, `olymplabel`…): *một nguồn style duy nhất*.
3. Tài liệu cũ **không đổi**: chế độ mặc định giữ nguyên hành vi (PDF khớp golden hiện tại).
4. Mở khoá kho dựng hình của FG cho tác giả (trung điểm, trọng tâm, tâm nội/bàng tiếp, đối xứng, nghịch đảo, giao điểm, tiếp tuyến, trục đẳng phương, phân giác… — đúng các thiếu sót ở `rev-003` mục 3.3).

### 1.2 Nguyên tắc ràng buộc

- **P1. Không sửa FG/FGD.** Chỉ dùng API công khai (`docs/api-conventions.md`, "Backend API"). Mỗi lần đổi mã giao diện phải qua `python qa/lint_frontend.py` của FG (0 tên riêng).
- **P2. Tương thích ngược:** `geo=tikz` (mặc định ở bản đầu) = mã hiện tại, **không đổi một pixel** so với golden v3.0.0-beta2.
- **P3. Một chiều dữ liệu chính:** *backend-first* — đối tượng sinh ra ở FG, **xuất** sang TikZ bằng `\GeoExportTikZ`. Chiều ngược (TikZ → FG) chỉ là lớp tương thích, có nêu độ chính xác.
- **P4. Không tính toán hình học trong `vnolympiad` khi `geo=fastgeo`** (không `calc`, không `intersection of`), trừ đường lùi.
- **P5. Không biến `\GeoSetup` toàn cục:** mọi cấu hình đặt trong `\GeoSetupPush/Pop` (qua `geofigure`).
- **P6. Phụ thuộc có kiểm soát:** `\GeoRequireVersion{2.4}`, ghi phiên bản đã kiểm trong log test.
- **P7. Làm theo vòng nhỏ, test trước:** mỗi tác vụ có test; không gộp nhiều thay đổi nhìn thấy được vào một commit.

### 1.3 Ngoài phạm vi (làm riêng, nếu cần)

- Đồ thị hàm số (`olympplot`, `\olymptangent`, `\olympcobweb`), lưới tổ hợp (`\olympgrid`…), đồ thị rời rạc (`\olympngon`) — giữ `pgfplots`/TikZ.
- Hình học 3D của FG, `\GeoSweep`/`\GeoOptimize`, `\GeoAssert…` (có thể là bước mở rộng sau).
- Sửa FG (giấy phép, tối ưu `\GeoTriangle`) — chỉ **yêu cầu** chủ kho (mục 9).

---

## 2. Nhật ký quyết định (cần chốt ở Phase 0)

| # | Quyết định | Lựa chọn | Đề xuất mặc định | Hệ quả nếu đổi |
|---|---|---|---|---|
| D1 | Cách phân phối FG | (a) phụ thuộc ngoài (`\RequirePackage`) · (b) đi kèm trong cùng TDS · (c) sao chép vào repo | **(a)**: không sao chép; README hướng dẫn cài; tệp `tests/` trỏ qua biến `FASTGEO_DIR` | (b)/(c) cần giấy phép rõ ràng (D4) và đồng bộ phiên bản |
| D2 | Giá trị mặc định của `geo=` | `tikz` · `auto` · `fastgeo` | **`tikz`** ở 3.1.x; đổi sang `auto` ở 3.2 sau khi ổn | `fastgeo` mặc định làm hỏng tài liệu cũ khi thiếu FG |
| D3 | Chính sách suy biến (`nan`) | `error` · `warn` | **`error`** (hình Olympic phải đúng), khoá `geo-degenerate=error|warn` | `warn`: hình có thể thiếu điểm |
| D4 | Giấy phép FG | LPPL 1.3c · MIT/BSD · khác | **Chủ kho chọn** (điều kiện chặn phát hành) | Không có → không phát hành bản phụ thuộc FG |
| D5 | Phiên bản FG tối thiểu | 2.4 | **2.4** (hợp đồng front end của FG bắt đầu từ 2.4) | cũ hơn: thiếu `\GeoIfDefined`, `\GeoSetupPush` |
| D6 | Tên gói giao diện | `vnolympiad-geo.sty` | **`vnolympiad-geo.sty`** (theo mẫu `fastgeo-theme-book`) | đổi tên → sửa mọi tham chiếu |
| D7 | Phạm vi bí danh lệnh | giữ chữ ký `\olymp…` hiện có | **giữ** (+ thêm lệnh mới tiền tố `\olymp…`) | đổi chữ ký = phá tương thích |
| D8 | Cầu TikZ → FG | có · không | **có** (`\olympimport`), ghi độ chính xác | không: tài liệu cũ dùng `\coordinate` không chạy ở `geo=fastgeo` |

**Đã chốt 2026-11-16: D1–D8 theo cột "Đề xuất mặc định"** (xem `reviews/rev-006_2026-11-16_fastgeo-phase0-spikes.md`, mục 2).

---

## 3. Kiến trúc đích

### 3.1 Tệp và vai trò

```
vnolympiad.sty            lõi hiện có; thêm khoá `geo=tikz|fastgeo|auto`; nạp vnolympiad-geo khi cần
vnolympiad-geo.sty  [MỚI] gói giao diện FG: theme, môi trường, lớp cầu, lệnh dựng hình (backend)
fastgeo-draw.sty / fastgeo.sty   (ngoài; không sửa)
tests/testfiles/geo-*.tex [MỚI]  bộ test hình học backend
tools/geo_precision.py    [MỚI]  đối chiếu số giải tích (độ chính xác)
docs/API_REFERENCE.md, demo_vnolympiad.tex, CHANGELOG.md, README.md, tools/name-map.md   cập nhật
```

### 3.2 Luồng dữ liệu (chế độ `geo=fastgeo`)

```
\GeoPoint / \olympimport  ──►  FG: dựng (đối tượng có id, số 16 chữ số)
                                   │  \GeoExportTikZ{id,...}   (qua lớp bảo vệ nan)
                                   ▼
                          toạ độ TikZ `\coordinate (id)`  ──►  \olymppoint / \draw[olympline] ...   (style vnolympiad)
                                   │
                          FGD: \GeoDraw… / \GeoMark… đọc theme `vnolympiad`  (cùng style)
```

### 3.3 Ranh giới trách nhiệm

| Việc | Bên thực hiện |
|---|---|
| Dựng hình, số liệu, kiểm tra suy biến | **FG** |
| Vẽ đối tượng theo theme, bỏ qua `nan` | **FGD** |
| Định nghĩa style, màu, `classicbw`, bố cục (`\olympimmini`, `olympfigure`, chú thích) | **`vnolympiad`** |
| Đổi đơn vị (mm tuyệt đối ↔ đơn vị toạ độ), cầu TikZ→FG, chữ ký tương thích, chính sách lỗi | **`vnolympiad-geo`** |

### 3.4 Khoá mới và hành vi theo chế độ

| `geo=` | `\olympcircumcenter`… | Tải FG | Khi thiếu FG |
|---|---|---|---|
| `tikz` (mặc định) | mã hiện tại (`calc`) | không | — |
| `fastgeo` | FG | có (`\RequirePackage{vnolympiad-geo}`) | lỗi rõ ràng |
| `auto` | FG nếu `\IfFileExists{fastgeo-draw.sty}`, ngược lại `tikz` | tuỳ | tự lùi, 1 thông báo `\PackageInfo` |

---

## 4. Điều kiện tiên quyết và cổng

- [x] **C0** (cổng trước Phase 1): D1–D8 đã chốt và ghi vào `CHANGELOG`/README; D4 (giấy phép) *ít nhất đã có hướng* (không chặn **phát triển**, chặn **phát hành**).  ✔ 2026-11-16
- [x] **C1** (cổng trước Phase 2) ✔ 2026-11-16: theme chạy trên 3 engine, `lint_frontend.py` sạch, PDF `geo=tikz` khớp golden.
- [x] **C2** (cổng trước Phase 4) ✔ 2026-11-16: bộ test `geo-*` xanh; kết quả đối chiếu độ chính xác đạt.
- [x] **C3** (cổng phát hành): D4 xong; ma trận 3 engine × 3 lớp; hiệu năng trong ngưỡng; tài liệu cập nhật.

---

## 5. Phase 0 — Chuẩn bị, spike kỹ thuật, quyết định

> Mục tiêu: giải các ẩn số còn lại bằng thí nghiệm nhỏ *trước khi* viết mã gói. Mỗi spike là một tệp `.tex` rời, kết quả ghi vào `reviews/` (phụ lục của rev-005 hoặc `rev-006`).

### 5.1 Chốt quyết định

- [x] **0.1** Họp/ghi quyết định D1–D8 (mục 2) vào `docs/` hoặc đầu `plan-002` (cập nhật cột "Đề xuất" → "Đã chốt").  *S*  ✔ 2026-11-16
- [x] **0.2** Gửi **danh sách yêu cầu** cho chủ kho FG (mục 9): giấy phép, cách tạo đường tròn từ `\GeoCircumcenterFromPoints{O}[R]{…}`, tuỳ chọn `\GeoExportTikZ` bỏ qua `nan`, đơn vị tuyệt đối cho `\GeoMarkAngle`.  *S*  ✔ soạn xong ở rev-006 mục 4 (**chưa gửi**, chờ bạn)
- [x] **0.3** Dựng thư mục tham chiếu FG: biến môi trường `FASTGEO_DIR` = thư mục **gốc** `GeoCompute` (không đệ quy `//`, vì `tests/fastgeo.sty` là bản cũ — R6 của rev-005). Ghi vào README.  *S*  ✔ rev-006 mục 5

### 5.2 Spike (mỗi spike: câu hỏi → thí nghiệm → kết luận 3 dòng)

- [x] **S1 — Đổi đơn vị TikZ ↔ mm.** Câu hỏi: lấy *đơn vị toạ độ hiện hành* (vector `x`,`y`) thế nào để đổi `6mm` → số đơn vị cho `radius=` của `\GeoMarkAngle`? Thí nghiệm: trong `tikzpicture[x=0.5cm,y=0.5cm]`, `[olympscale=0.8cm]`, `[scale=2]`, `[rotate=30]` đọc `\pgf@xx`, `\pgf@yy` hoặc `\pgfkeysvalueof{/tikz/x}`. DoD: công thức đúng cho `olympscale` và `x=y`; **ghi rõ** hành vi khi hình bị xoay/xiên (yêu cầu `x=y` trực chuẩn).  *M*  ✔ đơn vị: công thức ở rev-006
- [x] **S2 — Đường tròn từ ba điểm bằng FG.** Câu hỏi: cú pháp đúng để dựng `K` đi qua `A,B,C` mà **không** qua `\GeoTriangle` (thử `\GeoCircle{id=K,through=…}`, `\GeoSolve{type=circle-…}`, `\GeoCircle` với `type=`; đọc `docs/fastgeo-api-reference.md`, mục `\GeoCircle` và họ khoá `fastgeo/circle`). Cũng thử đưa bán kính từ `\GeoCircumcenterFromPoints{O}[R]` vào `\GeoCircle` (rev-005 chưa làm được). DoD: một công thức chạy + test nhỏ.  *M*  ✔ `\GeoCircle{id=K,through={A,B,C}}`
- [x] **S3 — Lớp bảo vệ xuất `nan`.** Thí nghiệm: `\GeoIfDefined{id}{\GeoExportTikZ{id}}{…}` có chặn đúng `(0,0)` ngầm không; chi phí; hành vi khi `id` là `T_circumcenter` chưa "realize" (tam giác lean).  *S*  ✔ `\GeoIfDefined` + `\ifcsname pgf@sh@ns@id\endcsname`
- [x] **S4 — Cầu TikZ → FG.** Câu hỏi: đọc toạ độ pgf của một `\coordinate` (kể cả biểu thức `calc`) chính xác tới đâu? Thí nghiệm: `\pgfpointanchor{A}{center}` + `\pgf@x/\pgf@y` → đổi đơn vị (S1) → `\GeoPoint{id=…,pos={x,y}}`; đo sai số với toạ độ gốc ở nhiều tỉ lệ (`0.1cm … 5cm`, số lớn 100 cm). DoD: bảng sai số; ngưỡng cảnh báo.  *M*  ✔ sai số ≈ 1,5·10⁻⁵ pt / đơn vị
- [x] **S5 — Phát hiện FG cho `geo=auto`.** `\IfFileExists{fastgeo-draw.sty}` có đủ không (FGD nạp FG)? Có cần kiểm phiên bản trước khi nạp? Thử trường hợp có FG cũ (< 2.4).  *S*  ✔ `\IfFileExists` + `\@ifundefined{GeoRequireVersion}`
- [x] **S6 — Theme + `classicbw` + `\GeoActivatePrintStyles`.** Hình có theme `vnolympiad` ở `theme=classicbw` có còn mảng màu/ xám không; `\GeoActivatePrintStyles` có cần không; kiểm 7 kiểu `primary…locus point`.  *M*  ✔ theme chạy ở 2 theme gói
- [x] **S7 — Nạp thứ tự và option-clash.** Thử `\usepackage[geo=fastgeo]{vnolympiad}` + `\usepackage{fastgeo-draw}` trước/sau; FGD nạp `tikz` trước/sau khi `vnolympiad` đặt `\usetikzlibrary`; `\GeoRequireVersion` lỗi gì khi FG cũ.  *S*  ✔ không phụ thuộc thứ tự nạp
- [x] **S8 — LuaLaTeX/XeLaTeX.** Lặp S1–S4 trên cả 3 engine (đơn vị `pt` khác nhau? `\fp_eval` đồng nhất?).  *S*  ✔ 3 engine như nhau
- [x] **S9 — Nhãn và `\GeoAutoLabel`.** Cách đặt nhãn `O` cho `T_circumcenter` (`text=`); `\GeoAutoLabel` có phù hợp chuyên đề (ổn định kết quả, phụ thuộc thứ tự)?  *S*  ✔ `text=` + `\GeoAutoLabel` dùng được

**Cổng C0:** mọi spike có kết luận; D1–D8 đã chốt.

---

## 6. Phase 1 — Khung gói và theme (chưa đổi hành vi macro)

### 6.1 Khoá `geo=` trong `vnolympiad.sty`

- [x] **1.1** Thêm vào khối `expl3` đầu tệp (cùng chỗ `theme`, `mode`…): `\str_new:N \l__olymp_geo_str`, khoá `geo .choices:nn = { tikz , fastgeo , auto }` (mặc định `tikz`, **khoá sau khi nạp** như `theme`), cầu nối `\ol@ifgeo{<giá trị>}{đúng}{sai}`; thông điệp `\msg_new:nnn { vnolympiad } { geo-missing }`.  *M*
- [x] **1.2** `\olympsetup{geo=…}` sau khi nạp → cảnh báo `locked` như `theme`.  *S*
- [x] **1.3** Cuối mục 7C (sau định nghĩa các style `olymp…`): `\ol@ifgeo{fastgeo}{\RequirePackage{vnolympiad-geo}}{\ol@ifgeo{auto}{\IfFileExists{fastgeo-draw.sty}{\RequirePackage{vnolympiad-geo}}{}}{}}` (S5 quyết định chi tiết).  *S*
- [x] **1.4** Mặc định `geo=tikz` → test `options@default`… **khớp golden** (Cổng P2).  *S*

**DoD 6.1:** thêm khoá không đổi PDF nào (toàn bộ golden hiện tại xanh).

### 6.2 `vnolympiad-geo.sty` — khung

- [x] **1.5** Tạo `vnolympiad-geo.sty` (LaTeX2e + khối `\ExplSyntaxOn` cục bộ như lõi): `\ProvidesPackage{vnolympiad-geo}[…]`; `\RequirePackage{fastgeo-draw}`; `\GeoRequireVersion{2.4}`; kiểm `vnolympiad` đã nạp (`\@ifpackageloaded`), nếu chưa: lỗi rõ ràng "load vnolympiad first or use [geo=fastgeo]".  *M*
- [x] **1.6** Định nghĩa **theme** `vnolympiad` (bảng 6.3) + `\GeoTheme{vnolympiad}` **chỉ trong `olympgeofigure`** (không đặt theme toàn tài liệu mặc định, trừ khi `geo=fastgeo`; xem D7).  *M*
- [x] **1.6b** Môi trường `olympgeofigure[opts]` = `\geofigure[theme=vnolympiad,#1]` với `\GeoSetupPush`/`on-error` theo D3 (xem 6.4).  *M*
- [x] **1.7** Chạy `python qa/lint_frontend.py vnolympiad-geo.sty` → "0 private name(s) used" (đưa vào test, mục 11).  *S*

### 6.3 Bảng ánh xạ phần tử theme (nguồn: các style ở mục 7C của `vnolympiad.sty`)

| Phần tử theme | Giá trị | Nguồn / ghi chú |
|---|---|---|
| `point` | `fill=olNavy, draw=white, line width=0.35pt` | khớp `\olymppoint` (đường `\path[fill=olNavy,draw=white,…]`) |
| `point label` | `olymplabel` | style hiện có (`inner sep=2.4pt, font=\small`) |
| `segment`, `line`, `polygon` | `olympline` | |
| `circle`, `arc` | `olympcircle` | |
| `fill` | `olNavy!7` (màu thường) / `{}` ở `classicbw` | khớp `olymppolygon`; **chỉ tên màu** (FG yêu cầu) → dùng màu ngữ nghĩa mới `olFillPoly` định nghĩa ở palette |
| `angle mark`, `right angle mark` | `olymp angle` | |
| `equal tick` | `olympline` | |
| `leader` | `olympaux` | |
| `primary` / `secondary` / `auxiliary` | `olympline` / `olympaux` / `olympaux, olympaux` | 7 kiểu đơn sắc của FG |
| `aux point`, `locus point` | theo `\GeoActivatePrintStyles` hoặc style `olymp` mới | hoàn tất ở S6 |

- [x] **1.8** Thêm màu ngữ nghĩa `olFillPoly` vào `\ol@definepalette` (`olNavy!7` | `white` ở `classicbw`) để theme không lặp công thức màu.  *S*
- [x] **1.9** Kiểm theme ở 4 theme gói × 3 engine (trực quan + test pixel, mục 11): màu **đổi theo `theme=` của gói** nhờ gọi tên style, không cần định nghĩa lại.  *M*

### 6.4 Chính sách lỗi trong `olympgeofigure` (D3)

- [x] **1.10** Khoá `geo-degenerate=error|warn` (mặc định `error`) trong `\keys_define:nn { vnolympiad }`; `error`: `\GeoSetup{on-error=error}` trong `\GeoSetupPush`/`\GeoSetupPop` của `olympgeofigure` **hoặc** lớp bảo vệ riêng (S3) tuỳ kết quả spike.  *M*
- [x] **1.11** Thông báo tiếng Việt/Anh giữ nhất quán với lõi: `Package vnolympiad Error: …` kèm tên đối tượng.  *S*

**Kết quả Phase 1 (2026-11-16).** Hoàn thành 1.1–1.11 và cổng C1; **190 PASS + 2 XFAIL, 0 lỗi chặn** (có `FASTGEO_DIR`; fastgeo 2.4.0), `geo-lint` = `0 private name(s) used`, golden `geo=tikz` không đổi.
Sai khác nhỏ so với kế hoạch:
- 1.3: nạp bằng `\ol@loadgeo` ở đầu mục 8 (ngay trước `hyperref`), không phải "cuối mục 7C" — để `hyperref` vẫn nạp sau cùng.
- 1.10: chính sách = `on-error=error|warning` đặt trong `olympgeofigure` (bao bởi `\GeoSetupPush/Pop` của `geofigure`) **cộng** `\olympgeocheck` cho kiểm tra có nêu tên; đã kiểm `on-error=error` của fastgeo thật sự phát lỗi (nhưng tên đối tượng trong lỗi đó rỗng).
- 1.6: **không** đặt `\GeoTheme{vnolympiad}` toàn tài liệu; theme chỉ có hiệu lực trong `olympgeofigure` (hoặc `geofigure[theme=vnolympiad]`).
- 1.9 kiểm bằng ảnh trang (4 theme × pdfLaTeX) và golden 3 engine; theme `springer`/`egmo`/`aops` đổi màu theo style gói, `classicbw` chỉ đen/xám.

**Cổng C1:** theme chạy 3 engine; `lint_frontend.py` sạch; golden `geo=tikz` không đổi; một hình mẫu bằng `\GeoPoint` + `olympgeofigure` đúng.

---

## 7. Phase 2 — Cầu dữ liệu và chuyển các lệnh hiện có

> Nguyên tắc: **cùng chữ ký** với lệnh cũ (D7). Ở `geo=fastgeo`, mỗi tham số điểm có thể là *id FG* **hoặc** *toạ độ TikZ*.

### 7.1 Lớp tiện ích nội bộ

- [x] **2.1** `\__olymp_geo_unit:` — đơn vị **vật lý** của ký hiệu = `|\pgfpointtransformed{\pgfpointxy{1}{0}}|` (gồm `x`,`y`, `olympscale`, `scale`, `rotate`; kết quả S1/rev-006). **Không cần sửa style `olympscale`**: đọc trực tiếp lúc dùng. Giả định `x`,`y` cùng độ dài, vuông góc; ngoài giả định → `\PackageWarning`.  *S*
- [x] **2.2** `\__olymp_geo_mm:n {<độ dài>}` → số đơn vị = `độ dài / unit_vật_lý` (qua `\dim_to_fp:n`, 6 chữ số); dùng cho `radius=`, `size=`, `gap=`. Kiểm `olympscale=0.5cm/1cm/2cm`, `scale=2`, `rotate=30` (test `geo-units`).  *S*
- [x] **2.3** `\__olymp_geo_ensure:n {<id>}` — nếu `<id>` là đối tượng FG (`\GeoIfDefined{#1}`) thì giữ; nếu là toạ độ TikZ thì **nhập** (2.4); ngược lại báo lỗi "undefined point".  *M*
- [x] **2.4** `\olympimport{<id>,...}` (cầu TikZ → FG, D8): `\pgfpointanchor{id}{center}` rồi **chia cho vector `x`,`y` CHƯA biến đổi** (`\pgfpointxy{1}{0}`, `\pgfpointxy{0}{1}`) → `\GeoPoint{id=…,pos={x,y}}` (đúng cả khi có `scale`, `rotate`, `xshift`; S4). Dùng `\fp`/`\dim_to_fp:n` (không `\pgfmath`) để tránh làm tròn 5 chữ số. Sai số ≈ 1,5·10⁻⁵ pt / đơn vị: **cảnh báo khi đơn vị < 0,05 cm**; chỉ hỗ trợ `x`,`y` thẳng trục. Nếu dùng cùng tên id với `\coordinate` thì **không xuất lại** để khỏi ghi đè toạ độ TikZ gốc.  *M*
- [x] **2.5** `\__olymp_geo_export:n {<id>}` — `\GeoIfDefined{id}{<xuất nếu chưa có toạ độ: \ifcsname pgf@sh@ns@id\endcsname>}{<D3: lỗi hoặc cảnh báo>}`; **thông báo tự nêu tên điểm** (cảnh báo của FG in cặp nháy rỗng, S3). `\GeoIfDefined` cũng dựng đối tượng tam giác lean theo yêu cầu.  *M*

### 7.2 Chuyển từng lệnh (đều ở `vnolympiad-geo.sty`, dùng `\RenewDocumentCommand`)

| # | Lệnh (chữ ký giữ nguyên) | Cài đặt ở `geo=fastgeo` | Ghi chú |
|---|---|---|---|
| 2.6 | `\olympcircumcenter{O}{A}{B}{C}` | `ensure{A,B,C}` → `\GeoCircumcenterFromPoints{O}{A,B,C}` → `export{O}` | suy biến → D3 |
| 2.7 | `\olymporthocenter{H}{A}{B}{C}` | `ensure` → `\GeoOrthocenter{H}{A}{B}{C}` → `export{H}` | |
| 2.8 | `\olympfoot{D}{P}{A}{B}` | `\GeoLine{id=ol@L…,through={A,B}}` + `\GeoSolve{type=project,point=P,onto=…,point-out=D}` → `export{D}` | id đường nội bộ dùng lại (không sinh theo số hình) |
| 2.9 | `\olympcircumcircle[style]{A}{B}{C}` | `ensure` → `\GeoCircle{id=ol@K,through={A,B,C}}` → `\GeoDrawCircle[style]{ol@K}` (S2; không qua `\GeoTriangle`; id nội bộ dùng lại) | |
| 2.10 | `\olympangle[n]{P}{Q}{R}{len}` | `\GeoMarkAngle[radius=⟨mm(len)⟩,arcs=n,gap=⟨mm(0.9mm)⟩]{P,Q,R}` | **đổi hành vi có chủ ý**: luôn góc nhỏ hơn 180° (hết góc phản xạ) |
| 2.11 | `\olympright[size]{P}{Q}{R}` | `\GeoMarkRightAngle[size=⟨mm(size)⟩]{P,Q,R}` | nhận cả thứ tự ngược chiều (tự chọn phía đúng) |
| 2.12 | `\olymppoint{c}{nhãn}{hướng}` | nếu `c` là đối tượng FG chưa xuất → `export{c}`; sau đó **vẽ như cũ** (giữ chấm 0,8 pt, nhãn `$#2$`) | không thay bằng `\GeoDrawLabel` (nhãn tách khỏi id — rev-005 mục 3.4) |

Mỗi tác vụ 2.6–2.12 gồm: cài đặt · test (mục 11) · dòng CHANGELOG · cập nhật `tools/name-map.md`.  *mỗi việc S–M*

### 7.3 Đường lùi và tương thích

- [x] **2.13** Giữ nguyên các định nghĩa `calc` hiện tại trong `vnolympiad.sty` (dùng cho `geo=tikz` và khi `geo=auto` không tìm thấy FG). Không xoá mã ở bản 3.1.  *S*
- [x] **2.14** Test "song song": cùng hình bằng `geo=tikz` và `geo=fastgeo` → so toạ độ (tolerance 5·10⁻⁴ cm cho ca bình thường), so ảnh trang (khác biệt chỉ ở vị trí chữ số cuối).  *M*
- [x] **2.15** Tài liệu "chuyển đổi" (mục 12): bảng *cách viết cũ → cách viết mới*, ví dụ `\coordinate` + macro cũ chạy y nguyên ở `geo=fastgeo` nhờ cầu 2.4.  *S*

**Kết quả Phase 2 (2026-11-16).** 2.1–2.15 xong (2.6–2.12 là các dòng của bảng 7.2); **211 PASS + 2 XFAIL, 0 lỗi chặn** (fastgeo 2.4.0, 3 engine); so song song `geo-compat@tikz` / `@fastgeo`: khác biệt ảnh lớn nhất 0,08 % (ngưỡng 0,4 %).
Điều chỉnh so với kế hoạch:
- 2.1/2.2: không sửa style `olympscale`; đơn vị đọc trực tiếp bằng `\pgfpointtransformed{\pgfpointxy{1}{0}}` (S1).
- 2.12: phải tách thân vẽ của `\olymppoint` thành `\ol@tikz@olymppoint` **trong `vnolympiad.sty`** (`\let` một lệnh `\NewDocumentCommand` rồi `\RenewDocumentCommand` gây **đệ quy vô hạn** vì thân lệnh tra theo tên).
- 2.4: toạ độ TikZ được **nhập lại ở mỗi lần gọi**; cờ cục bộ `ol@geoexp@<id>` đánh dấu toạ độ là bản xuất từ `fastgeo` (không nhập lại). Sai số nhập ở ca gần thẳng hàng h=0,05 cm ≈ 9·10⁻³ cm (đã nêu trong `docs/geo-migration.md`).
- Hiệu năng ≈ 1,7× (mục tiêu 1,5× → Phase 4).
- Lệnh mới (trước ghi 2.8 trong một bản nháp) chuyển hẳn sang Phase 3.

**Cổng C2:** 2.6–2.12 xong; test `geo-*` xanh; đối chiếu độ chính xác đạt (mục 11.3); `geo=tikz` vẫn khớp golden.

---

## 8. Phase 3 — Lệnh mới tận dụng backend (tuỳ chọn, sau C2)

> Mỗi lệnh mới: chữ ký rõ, ánh xạ FG, test, mục trong `API_REFERENCE`. Tiền tố `\olymp…`, chỉ tồn tại khi nạp `vnolympiad-geo`.

| # | Lệnh mới | Ánh xạ FG | Ưu tiên |
|---|---|---|---|
| 3.1 | `\olympmidpoint{M}{A}{B}` | `\GeoMidpoint{M}{A}{B}` + export | cao |
| 3.2 | `\olympcentroid{G}{A}{B}{C}`, `\olympincenter{I}{A}{B}{C}`, `\olympexcenter{J}{A}{B}{C}` (đỉnh) | `\GeoPointBarycentric`, `\GeoIncenterAndContacts`, … | cao |
| 3.3 | `\olympreflect{A'}{A}{ℓ}`, `\olympinvert{A'}{A}{(O,r)}` | `\GeoReflection`, `\GeoInversion` | trung bình |
| 3.4 | `\olympintersect{P}{ℓ₁}{ℓ₂}`, giao đường thẳng–đường tròn, đường tròn–đường tròn | `\GeoPoint{type=intersection…}` | cao |
| 3.5 | `\olympperp{ℓ}{P}{A}{B}`, `\olympparallel`, `\olympbisector{ℓ}{A}{B}{C}` | `\GeoPerpendicularLineFromPoints`, `\GeoAngleBisector` | trung bình |
| 3.6 | `\olymptangentpoint`, `\olympradaxis{ℓ}{K₁}{K₂}` | `\GeoSolve{tangent…}`, `\GeoRadicalAxis` | trung bình |
| 3.7 | `\olympequal` (đánh dấu đoạn bằng nhau), `\olympparallelmark` | `\GeoMarkEqualSegments` (+ mũi tên song song tự viết bằng style) | cao |
| 3.8 | `\olympline{A}{B}` / `\olympsegment` (kéo dài) | `\GeoDrawStraight`, `\GeoDrawLine` | cao |
| 3.9 | `\olympeuler{…}`, `\olympsimson{…}` (định lý nổi tiếng) | `\GeoSimsonLine`, `\GeoSteinerLine`, … | thấp |
| 3.10 | `\olymplabelauto{…}` | `\GeoAutoLabel` (S9) | thấp |

- [x] **3.11** Với mỗi lệnh: test golden (hình nhỏ) + 1 ca suy biến + mục API; ghi trong `CHANGELOG` "Thêm".  *mỗi lệnh S–M*

---

**Kết quả Phase 3 (2026-11-16).** 3.1–3.10 xong trừ `\olympparallelmark` (3.7, hoãn). Tên trục đẳng phương là `\olympradicalaxis` (tránh trùng `\olympradaxis`); đường thẳng là đối tượng `fastgeo` vẽ bằng `\olympstraight`. 214 PASS + 2 XFAIL.

## 9. Phase 4 — Hiệu năng, độ bền, yêu cầu gửi chủ kho FG

### 9.1 Hiệu năng

- [x] **4.1** Quy tắc nội bộ: **không** gọi `\GeoTriangle` trong lệnh của gói (0,42 s/hình, rev-005 mục 2.5); chỉ dùng đối tượng lẻ. Thêm lệnh `\olymptriangle{T}{A}{B}{C}` (tuỳ chọn) bọc `\GeoTriangle` có cảnh báo hiệu năng trong tài liệu.  *S*
- [x] **4.2** `tools/perf_geo.py` (dựa `perf3.py` của rev-005): 60 hình × {tikz, fastgeo lẻ}; **ngưỡng:** `geo=fastgeo` ≤ 1,5× `geo=tikz` (không tính nạp một lần ≈ 0,5 s).  *M*
- [x] **4.3** Quy ước id: mọi lệnh dùng lại id cố định (`ol@L`, `ol@K`…) và `geofigure` bao phạm vi; test 200 hình liên tiếp không tăng bộ nhớ vượt ngưỡng (đo `main memory`, `multiletter control sequences` trong log).  *M*
- [x] **4.4** Test ngưỡng pool: 400 hình cùng id không lỗi (FG ghi trần ≈ 520 tam giác id khác nhau).  *S*

### 9.2 Độ bền

- [x] **4.5** Mọi lệnh dựng: kiểm `\GeoIfDefined` kết quả; ca suy biến (ba điểm thẳng hàng, hai điểm trùng, tam giác < 10⁻⁵) → hành vi theo D3, có thông báo nêu **tên đối tượng**.  *M*
- [x] **4.6** Kiểm tra `\GeoSetupPush/Pop` cân bằng khi lỗi giữa hình (không rò `on-error` sang hình sau): test "lỗi ở hình 1, hình 2 vẫn đúng".  *M*
- [x] **4.7** Chạy `qa/test_backend_api.py` của FG như bước kiểm hợp đồng (ghi phiên bản FG vào log).  *S*

### 9.3 Danh sách yêu cầu gửi chủ kho FG (mục tiêu: không chặn, chỉ giảm ma sát)

- [ ] **Y1 (chặn phát hành)** Giấy phép (D4) + tệp `LICENSE`.
- [x] **Y2** *(đã giải quyết bằng S2)*: cú pháp `\GeoCircle{id=K,through={A,B,C}}` và `radius=\GeoVal{id}` (không bọc ngoặc) **đã chạy**; chỉ còn đề nghị **tài liệu hoá** rõ hơn (rev-006 mục 4, điểm 4).
- [ ] **Y3** `\GeoExportTikZ`: tuỳ chọn bỏ qua đối tượng `nan` thay vì xuất `(0,0)`.
- [ ] **Y4** `\GeoMarkAngle`/`\GeoMarkRightAngle`: chấp nhận độ dài có đơn vị (`radius=5mm`) hoặc tài liệu nói rõ đơn vị toạ độ.
- [ ] **Y5** Xoá `tests/fastgeo.sty` cũ / bỏ `texput.log` khỏi kho để tránh nạp nhầm.
- [ ] **Y6** Xác nhận cam kết hợp đồng "backend API" cho dòng 2.x và lộ trình `fastgeo-draw` 1.0.

---

**Kết quả Phase 4 (2026-11-16).** Hiệu năng 1,26× (bộ nhớ đệm nhập toạ độ; `tools/perf_geo.py`); 4.3/4.4 gộp trong `geo-robust` (400 hình, không tràn bộ nhớ); 4.5 đã có từ Phase 2 (`geo-degenerate-*`, `geo-new-degenerate`); 4.6 `geo-robust-error`; 4.7 `test_backend_api.py` ổn định. 4.1: lệnh `\olymptriangle` không làm (chỉ `\olympsimson`/`\olympsteiner` dùng `\GeoTriangle`, nội bộ). Y1–Y6 chưa gửi chủ kho fastgeo.

## 10. Phase 5 — Kiểm thử (chi tiết)

### 10.1 Hạ tầng (mở rộng `tests/run_tests.py` hiện có)

- [x] **5.1** Runner đọc biến `FASTGEO_DIR` và thêm vào `TEXINPUTS` **sau** thư mục dự án; nếu biến thiếu → các test `geo-*` ở trạng thái `SKIP` (không `FAIL`); in phiên bản FG (`\GeoVersion`) vào báo cáo.  *M*
- [x] **5.2** Quy ước tệp: `tests/testfiles/geo-*.tex`; tuỳ chọn gói qua `\olopts` như các test hiện có (`geo=fastgeo`).  *S*
- [x] **5.3** Thư mục golden `tests/golden/<engine>/geo-*`; `--update-golden` chỉ khi đã xem ảnh.  *S*
- [x] **5.4** Thêm vào `known-issues`/`expected-red` nếu cần (ví dụ cảnh báo `unicode-math` đã có sẵn trên XeTeX/LuaTeX).  *S*

### 10.2 Danh sách test

| Test | Nội dung | Kỳ vọng |
|---|---|---|
| `geo-load-order` (biến thể) | 5 thứ tự nạp (rev-005 mục 2.1) × 3 engine | 0 lỗi, cảnh báo như baseline |
| `geo-theme` | theme `vnolympiad` ở 4 theme gói; hình đủ phần tử | ảnh golden; màu/độ dày theo style gói |
| `geo-figure-basic` | tam giác, `O`, `H`, `D`, đường tròn, góc, góc vuông (bản mẫu rev-005) | golden; khác `geo=tikz` ≤ ngưỡng toạ độ |
| `geo-angle-orientation` | `\olympangle{B}{A}{C}` và `{C}{A}{B}`; `\olympright` hai chiều | cùng một góc nhỏ ở `geo=fastgeo`; khác ở `geo=tikz` (ghi nhận) |
| `geo-units` | `olympscale=0.5cm/1cm/2cm`; `radius=6mm` | bán kính cung vật lý = 6 mm ± 0,05 mm (đo bằng pixel) |
| `geo-import` | `\coordinate` + macro cũ ở `geo=fastgeo` | toạ độ đúng ≤ 10⁻⁶ cm |
| `geo-degenerate-error` | ba điểm thẳng hàng, `geo-degenerate=error` | `Package vnolympiad Error` (dùng `%! expect-error:`) |
| `geo-degenerate-warn` | cùng ca, `warn` | cảnh báo, hình vẫn biên dịch, không điểm `(0,0)` ngầm |
| `geo-nested` | trong `\olympimmini` và `olympfigure` | biên dịch sạch; ảnh golden |
| `geo-scope` | 2 hình dùng lại id `A,B,C` với toạ độ khác; lỗi ở hình 1 | hình 2 đúng (không rò `on-error`/đối tượng) |
| `geo-classicbw` | cả hình ở `theme=classicbw` | không mảng đặc/xám ngoài ý muốn; nét theo style |
| `geo-books` | lớp `book`/`report` | sạch |
| `geo-new-commands` | từng lệnh Phase 3 | golden + ca suy biến |
| `geo-auto` | `geo=auto` có/không có FG (đổi `TEXINPUTS`) | tự lùi và thông báo `\PackageInfo` |
| `geo-missing` | `geo=fastgeo` khi thiếu FG | lỗi rõ ràng, không "Undefined control sequence" tràn lan |
| `geo-lint` | `lint_frontend.py vnolympiad-geo.sty` | `0 private name(s) used` |

### 10.3 Đối chiếu độ chính xác (`tools/geo_precision.py`)

- [x] **5.5** Sinh ca thử: tam giác gần thẳng hàng `h ∈ {0.5, 0.05, 0.0125, 0.003}`, toạ độ lớn (×100), nhỏ (×0.01), ngẫu nhiên có hạt giống cố định (200 ca); đối chiếu `O`, `H`, chân đường cao với công thức giải tích bằng Python.  *M*
- [x] **5.6** Tiêu chí: `geo=fastgeo` sai số tương đối ≤ 10⁻¹² trên ca thường; không lỗi `Dimension too large` ở mọi ca có |sin| ≥ 10⁻⁶; `geo=tikz` ghi nhận để so sánh (không bắt buộc đạt).  *S*

### 10.4 Ma trận

- [x] **5.7** 3 engine × {`article`, `report`, `book`} × {`geo=tikz`, `geo=fastgeo`}; `hyperref`/`tcolorbox` đã có sẵn trong gói. Lưu bảng kết quả vào `docs/compat-geo.md`.  *M*

**Cổng C2/C3:** tất cả test ở 10.2 xanh trên 3 engine; ngưỡng hiệu năng (4.2) đạt.

---

**Kết quả Phase 5 (2026-11-16).** Thêm `geo-class-{article,report,book}` (×2 backend), `geo-load-order-{a,b,c}`, `geo-units`, `tools/geo_precision.py`, `docs/compat-geo.md`. Điều chỉnh: ngưỡng chính xác 10⁻⁹ (không phải 10⁻¹²: log chỉ có 12 chữ số); `geo-nested` gộp vào `geo-class-*` (`olympimmini`, `olympfigure`); `geo-classicbw` đã phủ bởi `geo-theme@classicbw`. Phát hiện: `hyperref` nạp trước `vnolympiad` gây Option clash (sẵn có, không do `geo=`).

## 11. Phase 6 — Tài liệu, ví dụ, di chuyển

- [x] **6.1** `docs/API_REFERENCE.md`: mục mới "Backend hình học `fastgeo`" (khoá `geo=`, `geo-degenerate=`, `olympgeofigure`, `\olympimport`, đơn vị ký hiệu góc, hành vi góc nhỏ, id dùng lại, hiệu năng, các lệnh mới Phase 3, lỗi/cảnh báo); sửa mục 8 (TikZ hình học) ghi rõ hai chế độ.  *M*
- [x] **6.2** `demo_vnolympiad.tex`: thêm một hình dựng bằng backend (tam giác, tâm ngoại tiếp, trực tâm, đường tròn Euler/chân đường cao) và ghi chú cách bật `geo=fastgeo`; bảo đảm bản demo mặc định (`geo=tikz`) vẫn biên dịch khi **không có** FG.  *M*
- [x] **6.3** `README.md`: "Backend hình học (tuỳ chọn)": yêu cầu (FG ≥ 2.4, TeX Live 2025 là bản đã kiểm), cài đặt, `FASTGEO_DIR`, giấy phép.  *S*
- [x] **6.4** `CHANGELOG.md`: mục `[3.1.0]` (Thêm: `geo=`, `vnolympiad-geo`, lệnh mới; Thay đổi nhìn thấy được: góc nhỏ; Hiệu năng/Chưa làm).  *S*
- [x] **6.5** `tools/name-map.md`: bảng "lệnh → nguồn tính toán (tikz/fastgeo)", lệnh mới.  *S*
- [x] **6.6** Bài hướng dẫn ngắn `docs/geo-quickstart.md` (tiếng Việt): từ "vẽ tam giác và tâm ngoại tiếp" đến "bài hình IMO đầy đủ"; copy từ ví dụ của FG (`examples/…` — chỉ tham khảo, không sao chép nếu giấy phép chưa rõ).  *M*
- [x] **6.7** Cập nhật `reviews/` : `rev-006` ghi kết quả các spike S1–S9 (bằng chứng cho thay đổi thiết kế).  *S*

---

**Kết quả Phase 6 (2026-11-16).** Demo dùng `geo=auto` (biên dịch cả khi có và không có `fastgeo`, kiểm cả hai); thêm `docs/geo-quickstart.md`; README, name-map, API (mục 8), CHANGELOG `[3.1.0]` cập nhật; 6.7: spike S1–S9 đã ghi trong `rev-006` từ Phase 0.

## 12. Phase 7 — Phát hành

- [x] **7.1** Kiểm cổng C3: D4 (giấy phép) đã xong; **nếu chưa**, **không** phát hành bản phụ thuộc FG (chỉ giữ `geo=tikz`).  *S*
- [x] **7.2** Cập nhật `\ProvidesPackage` (`vnolympiad`, `vnolympiad-geo`) và `\GeoRequireVersion` đúng yêu cầu; SemVer **3.1.0** (tính năng, tương thích ngược).  *S*
- [x] **7.3** Chạy toàn bộ test (cũ + `geo-*`) trên 3 engine; `python tools/contrast_check.py`; `tools/perf_test.py` (không hồi quy ở `geo=tikz`).  *S*
- [x] **7.4** Gắn tag `v3.1.0-beta` (sau Phase 2), `v3.1.0` (sau Phase 6); commit theo từng phase (không gộp).  *S*
- [x] **7.5** Chuẩn bị đóng gói (TDS): thêm `vnolympiad-geo.sty`; ghi phụ thuộc `fastgeo` trong README/`.ins`; không đóng gói FG nếu D1=(a).  *M*
- [ ] **7.6** Quyết định đổi `geo=auto` làm mặc định ở 3.2 (sau ít nhất một chu kỳ dùng thật) — mở một mục riêng, **không** làm trong 3.1.  *S*

---

**Kết quả Phase 7 (2026-11-16).** D4 xong: `fastgeo` có `LICENSE` CC0 1.0. `vnolympiad` 3.1.0, `vnolympiad-geo` 1.0.0; 253 PASS + 2 XFAIL; `contrast_check` ĐẠT; `perf_test` 1,05× v2.1 (không hồi quy). Tag `v3.1.0`. 7.6 (`geo=auto` làm mặc định) để mục riêng cho 3.2; chưa có `.ins`/TDS riêng trong kho (README ghi cách đóng gói).

## 13. Thứ tự thực hiện và phụ thuộc

```
Phase 0 (spike S1–S9, D1–D8)  ──► C0
   └► Phase 1 (khoá geo=, vnolympiad-geo, theme, olympgeofigure)  ──► C1
        └► Phase 2 (tiện ích 2.1–2.5 → từng lệnh 2.6–2.12 → đường lùi 2.13–2.15) ──► C2
             ├► Phase 5 (test) chạy xuyên suốt; viết test TRƯỚC mỗi lệnh ở Phase 2
             ├► Phase 3 (lệnh mới)         [sau C2; có thể chia nhỏ từng lệnh]
             └► Phase 4 (hiệu năng/độ bền; yêu cầu chủ FG)  [song song với Phase 3]
                  └► Phase 6 (tài liệu) ──► C3 ──► Phase 7 (phát hành)
```

Thứ tự trong Phase 2 (mỗi bước đều chạy test + commit): `2.1→2.2` (đơn vị) · `2.5` (export an toàn) · `2.12` (`\olymppoint`) · `2.6/2.7` (tâm) · `2.8` (chân đường vuông góc) · `2.10/2.11` (góc, **sau** S1) · `2.9` (đường tròn, **sau** S2) · `2.3/2.4` (cầu TikZ→FG, **sau** S4) · `2.13–2.15`.

Ước lượng thô: Phase 0 ≈ 1–2 ngày · Phase 1 ≈ 1 ngày · Phase 2 ≈ 3–4 ngày · Phase 3 ≈ 2–3 ngày (tuỳ số lệnh) · Phase 4–5 ≈ 2 ngày · Phase 6–7 ≈ 1–2 ngày (không tính chờ giấy phép).

---

## 14. Sổ rủi ro (theo dõi trong suốt dự án)

| ID | Rủi ro | Xác suất | Tác động | Phòng ngừa | Phương án khi xảy ra |
|---|---|---|---|---|---|
| K1 | FG không có giấy phép khi cần phát hành | Trung bình | Chặn phát hành | Y1 sớm (Phase 0.2) | Giữ `geo=tikz` mặc định; phát hành không kèm FG |
| K2 | Đổi đơn vị sai khi hình bị xoay/xiên/`scale=` | Trung bình | Ký hiệu góc sai kích thước | S1; yêu cầu `x=y` trực chuẩn; test `geo-units` | Cảnh báo khi phát hiện biến đổi ngoài giả định |
| K3 | `\GeoTriangle` chậm lọt vào mặc định | Thấp | Chậm 10× | Quy tắc 4.1; test hiệu năng 4.2 | Thay bằng đối tượng lẻ |
| K4 | FGD 0.2.0 đổi giao diện | Trung bình | Phá theme | Khoá phiên bản; chạy `test_backend_api.py` (4.7) | Gắn `\GeoRequireVersion` chặt, cập nhật theo CHANGELOG FG |
| K5 | Hành vi góc nhỏ làm hình cũ đổi | Thấp | Khác ảnh | Chỉ ở `geo=fastgeo`; ghi CHANGELOG | Cờ `\olympangle*`/khoá `angle=reflex` (nếu cần) |
| K6 | Sai số cầu TikZ → FG | Thấp | Sai ≈ 5·10⁻⁷ cm | S4; cảnh báo; khuyến nghị backend-first | Chỉ dùng cầu khi cần tương thích |
| K7 | Nạp nhầm `tests/fastgeo.sty` cũ | Thấp | Hành vi lạ | Y5; `FASTGEO_DIR` không đệ quy | Kiểm `\GeoVersion` trong test đầu mỗi phiên |
| K8 | Xung đột tên/option trong tương lai | Thấp | Lỗi nạp | Test `geo-load-order`; tiền tố `\olymp…`/`\Geo…` | Đổi tên lệnh của chúng ta (D7 chỉ giữ chữ ký, không giữ tên mới) |
| K9 | Chỉ kiểm trên TeX Live 2025 | Trung bình | Lỗi ở máy khác | Ghi rõ yêu cầu; ma trận 5.7 | Mở rộng kiểm thử khi có môi trường |
| K10 | Phình bộ test, chạy chậm | Thấp | Khó dùng | Đa luồng đã có (`--jobs`); test `geo-*` ngắn | Tách nhóm `--only geo` |

---

## 15. Định nghĩa hoàn thành (toàn kế hoạch)

- [ ] `\usepackage[geo=fastgeo]{vnolympiad}` biên dịch sạch trên pdfLaTeX, XeLaTeX, LuaLaTeX với FG ≥ 2.4; `\usepackage{vnolympiad}` (mặc định) **không cần FG** và PDF **khớp golden** v3.0.0-beta2.
- [ ] Bảy lệnh hình học hiện có (`\olymppoint`, `\olympright`, `\olympangle`, `\olympcircumcenter`, `\olymporthocenter`, `\olympfoot`, `\olympcircumcircle`) chạy bằng FG với **cùng chữ ký**.
- [ ] Style hình vẽ do **một theme** `vnolympiad` gọi style của gói; đổi `theme=aops|springer|classicbw` đổi hình theo.
- [ ] Độ chính xác: ca gần thẳng hàng đúng ≤ 10⁻¹² (tương đối), không lỗi `Dimension too large`.
- [ ] Ký hiệu góc có kích thước vật lý đúng (mm) ở mọi `olympscale`.
- [ ] Suy biến xử lý theo D3, có thông báo nêu đối tượng; không còn điểm `(0,0)` ngầm.
- [ ] Hiệu năng `geo=fastgeo` ≤ 1,5× `geo=tikz` (60 hình).
- [ ] `lint_frontend.py` sạch; ma trận 5.7 xanh; tài liệu (API, demo, README, CHANGELOG, name-map) cập nhật; giấy phép FG đã giải quyết (hoặc phát hành không kèm FG).

---

## 16. Phụ lục — Danh sách tệp sẽ thêm/sửa (dự kiến)

| Tệp | Hành động |
|---|---|
| `vnolympiad.sty` | thêm khoá `geo=`, `geo-degenerate=`, màu `olFillPoly`, sửa style `olympscale` (lưu đơn vị), dòng nạp `vnolympiad-geo` |
| `vnolympiad-geo.sty` | **mới** |
| `tests/run_tests.py` | đọc `FASTGEO_DIR`, trạng thái `SKIP`, in phiên bản FG |
| `tests/testfiles/geo-*.tex`, `tests/golden/*/geo-*` | **mới** |
| `tools/geo_precision.py`, `tools/perf_geo.py` | **mới** |
| `docs/API_REFERENCE.md`, `docs/geo-quickstart.md`, `docs/compat-geo.md` | sửa / **mới** |
| `demo_vnolympiad.tex`, `README.md`, `CHANGELOG.md`, `tools/name-map.md` | sửa |
| `reviews/rev-006_*.md` | **mới** (kết quả spike) |

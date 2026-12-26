# Báo cáo Kiểm toán Tương thích & Kiến trúc Tích hợp: `cornellnote.sty` v3.0 $\leftrightarrow$ `GeoFast` (`fastgeo` / `fastgeo-draw`)

* **Mã báo cáo:** `rev-002`
* **Ngày lập báo cáo:** `2026-11-17`
* **Đối tượng kiểm toán:**
  * **Frontend / Editorial Layer:** `cornellnote.sty` v3.0 (`2026/11/17`, `d:\1. TexLive Wrapper\Style_Sources\Book\vncornellnote.sty\cornellnote.sty`, 4.336 dòng)
  * **Computational Geometry Backend:** `fastgeo.sty` v2.4.0 (`2026/11/12`, `D:\1. TexLive Wrapper\Package_Sources\GeoCompute\fastgeo.sty`, 23.280 dòng) và `fastgeo-draw.sty` v0.2.0 (`2026/11/12`, `D:\1. TexLive Wrapper\Package_Sources\GeoCompute\fastgeo-draw.sty`, 490 dòng), cùng các gói theme mẫu (`examples/themes/fastgeo-theme-book.sty`, `fastgeo-theme-exam.sty`).
* **Vai trò Thực thi:** Principal TeX Systems Architect, Cross-Package Integration Lead & Computational Geometry QA Engineer

---

## 1. Ma trận Tương thích Tổng quan & Kiến trúc (Executive Compatibility Matrix)

### 1.1. Kiến trúc Thực tế của `GeoFast`

Qua kiểm tra toàn bộ mã nguồn tại `D:\1. TexLive Wrapper\Package_Sources\GeoCompute`, `GeoFast` **không** phải là một gói LuaTeX hay wrapper của `tkz-euclide`, mà được tổ chức theo kiến trúc **2 tầng tách biệt thuần `expl3`**:

1. **Tầng Tính toán Thuần túy (`fastgeo.sty` v2.4.0):**
   * Thuần `expl3` (yêu cầu LaTeX 2022+ với kiểu khai triển `e`), chỉ phụ thuộc cứng vào `expl3`, `amsmath`, `array` — **không nạp `tikz` hay `xcolor`**.
   * Duy trì **kho đối tượng có trạng thái (stateful object registry)** lưu tọa độ thực 16 chữ số (`fp`), thuộc tính phẳng/không gian (`dim = 2 | 3`), cùng bộ giải hình học giải tích (`\GeoPoint`, `\GeoTriangle`, `\GeoCircle`, `\GeoSolve`, `\GeoExportTikZ`, `\GeoAutoClip`, `\GeoMarkRightAngle`, `\GeoMarkAngle`, `\GeoAutoLabel`, `\GeoLocusPlot`, ...).
   * Cung cấp API công khai cho tầng giao diện (`docs/api-conventions.md`): `\GeoNum`, `\GeoVal`, `\GeoValP`, `\GeoIfDefined`, `\GeoScopeBegin`/`\GeoScopeEnd`, `\GeoSetupPush`/`\GeoSetupPop`.
2. **Tầng Vẽ Trung lập (`fastgeo-draw.sty` v0.2.0):**
   * Nạp `fastgeo` và `tikz` (`fastgeo-draw.sty`, dòng 28–29).
   * Cung cấp môi trường `geofigure` (bản chất là một `tikzpicture` có phạm vi đối tượng `\GeoScopeBegin`/`\GeoScopeEnd` và phạm vi cấu hình `\GeoSetupPush`/`\GeoSetupPop`), các lệnh vẽ phẳng an toàn với `nan` (`\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawStraight`, `\GeoDrawCircle`, `\GeoDrawArc`, `\GeoDrawPolygon`, `\GeoDrawLabel`), và hệ thống **21 phần tử theme** (`\GeoDefineTheme`, `\GeoTheme`, `/geo/<theme>/<element>`).

### 1.2. Bảng Điểm Tương thích Tổng quan

| Tiêu chí đánh giá | Mức độ | Nhận định kỹ thuật cốt lõi |
| :--- | :---: | :--- |
| **Xung đột tên lệnh / môi trường** | 🟢 Seamless Synergy | **0 xung đột** giữa toàn bộ lệnh/44 tên ngắn của `cornellnote.sty` và 120 lệnh của `fastgeo.sty` + 11 lệnh/môi trường của `fastgeo-draw.sty`. |
| **Động cơ TeX & Hạt nhân LaTeX** | 🟢 Seamless Synergy | Cả hai đều thuần `expl3` (LaTeX 2022+), tương thích `pdflatex` (T5), `xelatex`, `lualatex`. |
| **Thứ tự nạp gói & `xcolor[table]`** | 🟡 Minor Mismatch | `fastgeo-draw` nạp `tikz` (kéo theo `xcolor` không có `[table]`) trước khi `cornellnote` kịp chạy `\PassOptionsToPackage{table}{xcolor}` (dòng 67). |
| **Lồng ghép `geofigure` trong `\CornellGeoPad`** | 🔴 Critical Conflict | `geofigure` mở `\tikzpicture...\endtikzpicture` (`fastgeo-draw.sty`, L302) bên trong `tikzpicture` có sẵn của `\CornellGeoPad` (`cornellnote.sty`, L1764) $\rightarrow$ lồng `tikzpicture` trái chuẩn TikZ. |
| **Căn tâm & Tự co tỷ lệ trong `\CornellGeoPad`** | 🔴 Critical Conflict | `\CornellGeoPad` dịch gốc về tâm khung `(\width/2, \height/2)` nhưng không tự tính tâm bounding box của hình `GeoFast` $\rightarrow$ hình có tọa độ dương (ví dụ $A(0,0), B(8,0), C(2,6)$) bị lệch góc trên phải và cắt xén. |
| **Phạm vi đối tượng & Biến tạm `expl3`** | 🟠 Major Friction | `\CornellGeoPad` không gọi `\GeoScopeBegin`/`\GeoScopeEnd` nên các `id` (`A, B, C`) bị rò rỉ toàn cục giữa các khung; cả hai gói đều dùng `\l_tmpa_*` trong `expl3`. |
| **Đồng bộ Bảng màu & Chế độ In xám (`classicbw`)** | 🟠 Major Friction | `fastgeo-draw` dùng màu cứng (`black`, `blue`, `gray!60`) ở theme `default` và không tự chuyển kiểu nét/màu khi `cornellnote` bật `theme=classicbw` / `print=true`. |
| **Khả năng mở rộng Sư phạm (`student` / `teacher`)** | 🟠 Major Friction | Chưa có lớp adapter để tách nét phụ/đáp án hình học theo `mode=student|teacher` hoặc điều khiển tầng `geo-auxiliary` của `fastgeo`. |

---

## 2. Kiểm toán Xung đột Tên & Gói phụ thuộc (Namespace, Macro & Dependency Audit)

### 2.1. Đối chiếu Tên Lệnh & Môi trường

Qua quét tĩnh toàn bộ tệp nguồn:
* `cornellnote.sty`: định nghĩa các lệnh `\Cornell*`, môi trường `Cornell*`, cùng **35 alias lệnh** và **9 alias môi trường** khi `shortnames=true` (dòng 4283–4326), trong đó có `\GeoPad` $\rightarrow$ `\CornellGeoPad` và `\GeoSplit` $\rightarrow$ `\CornellGeoSplit`.
* `fastgeo.sty` + `fastgeo-draw.sty`: toàn bộ **131** lệnh công khai đều mang tiền tố `\Geo...` (như `\GeoPoint`, `\GeoDrawPoint`, `\GeoDefineTheme`, `\GeoTheme`, `\GeoSetup`, ...) và môi trường `geofigure`.
* **Kết quả giao thoa:** **0/131** ký hiệu trùng nhau. Các lệnh `\GeoPad` và `\GeoSplit` của `cornellnote` hoàn toàn không va chạm với `\GeoDraw*` hay `geofigure` của `GeoFast`.
* **Kiểm tra `preamble-commands=true` (`fastgeo.sty`, L2608–2613):** Khi bật khóa này, `fastgeo` chỉ định nghĩa thêm các lệnh dài có tiền tố `\Geo` (`\GeoMidpoint`, `\GeoPointReflect`, `\GeoPerpendicularLineFromPoints`, `\GeoCircumcenterFromPoints`, `\GeoOrthocenter`, `\GeoAngleBisector`, `\GeoAngleBisectorEx`, `\GeoIncenterAndContacts`) — không tạo tên ngắn trần nên vẫn **an toàn 100%**.

### 2.2. Động cơ TeX, Thư viện TikZ & Biến tạm `expl3`

* **Động cơ TeX:** `cornellnote.sty` dùng `\NeedsTeXFormat{LaTeX2e}[2022-06-01]`; `fastgeo.sty` dùng `expl3` kiểu `e`-expansion (2022+) và hỗ trợ cả `pdflatex` (`T5`), `xelatex`, `lualatex` (`docs/compatibility.md`, L18–25). Hai gói khớp hoàn toàn.
* **Thư viện TikZ:**
  * `cornellnote.sty` (dòng 69) nạp: `arrows.meta`, `calc`, `shapes.geometric`, `patterns.meta`.
  * `fastgeo.sty` và `fastgeo-draw.sty` không ép nạp thư viện TikZ toàn cục (khi dùng `\GeoAutoLabel` hay `\GeoMarkAngle`, người dùng/tài liệu nạp TikZ bình thường), chỉ đăng ký các layer (`geo-fill`, `geo-grid`, `main`, `geo-main`, `geo-nodes` tại `fastgeo.sty` L20038) và các style `/geo/<theme>/<element>`. Không có tên style TikZ nào trùng với `cornell panel` hay `cornell artboard`.
* **Biến tạm `expl3` (`\l_tmpa_*`, `\l_tmpb_*`):**
  * `fastgeo.sty` (ví dụ L19555–19613 trong `\GeoAutoClip`) và `fastgeo-draw.sty` (L351–356 trong `\GeoDrawSegment`, L480 trong `\GeoDrawLabel`) sử dụng trực tiếp `\l_tmpa_tl`, `\l_tmpa_fp`, `\l_tmpb_fp`, `\l_tmpa_int`, `\l_tmpb_seq`.
  * `cornellnote.sty` bọc `\CornellGeoPad` trong `\group_begin: ... \group_end:` (dòng 1758–1784), nên biến tạm cục bộ bên trong `#2` được cô lập khỏi phần còn lại của tài liệu. Tuy nhiên, nếu một hàm adapter của `cornellnote` gọi `fastgeo` bên trong một vòng lặp `expl3` mà dùng chung `\l_tmpa_*` ở ngoài nhóm con, dữ liệu vòng lặp sẽ bị ghi đè.

### 2.3. Độ nhạy Thứ tự Nạp gói (Load-Order Sensitivity)

* **Trường hợp 1: `\usepackage{cornellnote}` trước `\usepackage{fastgeo-draw}` (Khuyên dùng):**
  * `cornellnote` chạy `\PassOptionsToPackage{table}{xcolor}` (dòng 67) trước khi `tikz`/`xcolor` được nạp. Sau đó `fastgeo-draw` nạp `fastgeo` và `tikz` không gặp xung đột.
* **Trường hợp 2: `\usepackage{fastgeo-draw}` trước `\usepackage{cornellnote}`:**
  * `fastgeo-draw` nạp `tikz` (dòng 29), khiến `xcolor` được nạp **trước** mà không có tùy chọn `table`. Khi `cornellnote` chạy `\PassOptionsToPackage{table}{xcolor}` (dòng 67), tùy chọn này bị bỏ qua.
  * Qua thực nghiệm biên dịch `xelatex` thực tế với `\CSTable` trong `CornellCheatSheet`, tài liệu vẫn biên dịch thành công (do `cornellnote.sty` dòng 685 nạp tường minh `\RequirePackage{xcolor,colortbl}`), nhưng nếu tài liệu có thêm tùy chọn `xcolor` khác hoặc gói thứ ba kiểm tra tùy chọn gói `table` trên `xcolor`, thứ tự này tiềm ẩn rủi ro `Option clash for package xcolor`.

---

## 3. Hệ tọa độ, Tỷ lệ & Khung chứa (Coordinate System, Scaling & Bounding-Box Audit)

### 3.1. Phân tích Lồng ghép trong `\CornellGeoPad` & `\CornellGeoSplit`

Trong `cornellnote.sty` (Mục 12c, dòng 1756–1797):
```latex
\begin{tikzpicture}[baseline={(0,{-\l__cornell_geo_height_dim/2})}]
  \path[...] (0,0) rectangle (\l__cornell_geo_width_dim,\l__cornell_geo_height_dim);
  \begin{scope}
    \clip[...] (0,0) rectangle (\l__cornell_geo_width_dim,\l__cornell_geo_height_dim);
    ...
    \begin{scope}[shift={({\l__cornell_geo_width_dim/2},{\l__cornell_geo_height_dim/2})}]
      #2
    \end{scope}
  \end{scope}
  ...
\end{tikzpicture}
```

Khi nhúng mã `GeoFast` vào đối số `#2`:

1. **Xung đột lồng `tikzpicture` (`geofigure`):**
   * Môi trường `geofigure` của `fastgeo-draw.sty` (dòng 302) phát sinh `\tikzpicture ... \endtikzpicture`. Nếu đặt `\begin{geofigure}...\end{geofigure}` vào `#2` của `\CornellGeoPad`, TikZ sẽ tạo **nested `tikzpicture`** — gây sai lệch ma trận biến đổi `shift`, hỏng `clip` và mất tính năng phạm vi đối tượng.
   * Ngược lại, gọi trực tiếp các lệnh vẽ trần `\GeoDrawPolygon`, `\GeoDrawSegment`, `\GeoDrawCircle`, `\GeoDrawPoint`, `\GeoDrawLabel`, `\GeoAutoClip` (không bọc `geofigure`) bên trong `#2` hoạt động bình thường về mặt cú pháp TikZ vì chúng chỉ phát sinh `\draw`, `\fill`, `\node`, `\clip`.
2. **Sai lệch tâm tọa độ & cắt xén hình (Centering & Clipping Bug):**
   * `\CornellGeoPad` cố định dịch gốc `(0,0)` về tâm khung `(W/2, H/2)`. Trong khi đó, các bài toán hình học của `GeoFast` thường đặt đỉnh gốc $A(0,0), B(8,0), C(2,6)$ (toàn tọa độ dương, tâm hình học ở $(4,3)$).
   * Kể cả khi gọi `\GeoAutoClip[fit-width=4.5cm, fit-height=4.0cm]{A,B,C}` (`fastgeo.sty`, L19658–19672), `\GeoAutoClip` chỉ thay đổi `x=...pt, y=...pt` và vẽ `\clip (minx,miny) rectangle (maxx,maxy)` theo hệ tọa độ gốc `(0,0)`, **không dịch tâm bounding box** về `(0,0)`. Do đó hình vẫn bị đẩy lệch lên góc trên-phải của `\CornellGeoPad` và bị cắt mất bởi lớp `\clip` ngoài của `GeoPad`.
   * Ngoài ra, trong các khung hẹp như `\CornellGeoSplit` (`0.47\linewidth`, khoảng `6.2cm` trên giấy A4 và nhỏ hơn nữa trên B5) hoặc cột `CornellCheatSheet` 3 cột (`~5.7cm`), hình `GeoFast` vẽ ở tỷ lệ `1 unit = 1cm` mặc định sẽ tràn khung ngay lập tức nếu không có bước **tính bounding box $\rightarrow$ quy đổi tỷ lệ $\rightarrow$ dịch tâm**.

### 3.2. Xử lý Catcode & Truyền Đối số `+m`

* `cornellnote.sty` khai báo `\CornellGeoPad { O{} +m }` và `\CornellGeoSplit { O{} +m +m }`, đưa `#2` trực tiếp vào thân `scope` của `tikzpicture` (không qua `tcolorbox` hay `l3keys` xử lý chuỗi lại lần hai).
* `fastgeo.sty` và `fastgeo-draw.sty` dùng các đối số chuẩn `{A,B,C}` hoặc `id=A,pos={0,0}`, không phụ thuộc ký tự kích hoạt (`:`, `;`, `|`) kiểu `babel` shorthand bên trong TikZ. Do đó, truyền các lệnh `\GeoPoint`, `\GeoDraw*`, `\GeoMark*` vào `+m` của `\CornellGeoPad` / `\CornellGeoSplit` **an toàn về catcode**.
* *Lưu ý ngoại lệ:* Nếu đặt `\CornellGeoPad` bên trong một môi trường `tcolorbox` hoặc đối số lệnh khác có dùng `babel` làm active char `;` / `:`, cần giữ nguyên catcode chuẩn của TikZ.

---

## 4. Đồng bộ Bảng màu & Chế độ In ấn (Theme, Color Palette & Print-Mode Audit)

### 4.1. So sánh Bảng màu `GeoFast` vs. `cornellnote`

| Thành phần đồ họa | `fastgeo-draw` (`default` theme, L205–227) | `cornellnote` (`obsidian` / `classicbw`) |
| :--- | :--- | :--- |
| Điểm (`point`) | `fill=black, draw=white` | `cnPrimary` (`#18181B` / `#000000`) |
| Đoạn thẳng / Đường / Đa giác | *(rỗng — TikZ mặc định `black, thin`)* | `cnPrimary` |
| Đường tròn / Cung | *(rỗng — TikZ mặc định `black`)* | `cnAccent` (`#4F46E5` / `#1F2937`) hoặc `cnPrimary` |
| Quỹ tích (`locus plot`) | `blue, thick` | `cnAccent` (`#4F46E5` / `#1F2937`) |
| Đường dẫn nhãn (`leader`) | `gray!60, thin` | `cnMuted` (`#52525B` / `#414141`) |
| Nét phụ (`auxiliary`) | `line width=0.5pt, densely dotted, draw=black!65` | `cnMuted` |

### 4.2. Hành vi ở Chế độ In Trắng đen (`theme=classicbw` / `print=true`)

Khi người dùng bật `\CornellSetup{theme=classicbw}` (hoặc `print=true`), `cornellnote.sty` (dòng 725) kích hoạt `\selectcolormodel{gray}`.
* **Điểm mạnh của `GeoFast`:** `fastgeo.sty` có sẵn `\GeoActivatePrintStyles` (L22629–22647) và `fastgeo-theme-exam.sty` (L16–36) phân biệt rất tốt các tầng đường bằng **kiểu nét** (`solid`, `densely dashed`, `densely dotted`, `dashdotted`) và **hình dạng điểm** (`circle`, `rectangle`, `rotate=45`), hoàn toàn phù hợp cho in photocopy đen trắng.
* **Điểm gãy hiện tại:** `cornellnote` chưa tự động đồng bộ trạng thái `\g__cornell_bw_bool` với `\GeoTheme{...}` của `fastgeo-draw`. Nếu người dùng dùng theme màu (như `book` với `geobook-blue!8` hay `locus plot={blue, thick}`) rồi bật `print=true` trên `cornellnote`, các đường xanh/đỏ bị `xcolor` ép sang xám trung bình nhưng vẫn là nét liền (`solid`), làm mất khả năng phân biệt giữa đường chính, đường tròn và quỹ tích trên bản in trắng đen.

---

## 5. Kiến trúc Cầu nối Tích hợp Đề xuất (`GeoFast` $\leftrightarrow$ `cornellnote`)

Khác với `olympcalc` (trả về dữ liệu thô qua prop `points`, `x_values`), `GeoFast` vừa có **API đọc tọa độ chuẩn xác 16 chữ số** (`\GeoValP{#1.x}`, `\GeoValP{#1.y}`, `\GeoValP{#1.cx}`, `\GeoValP{#1.cy}`, `\GeoValP{#1.r}`), vừa có **tầng vẽ giàu ngữ nghĩa** (`fastgeo-draw` + `GeoMarkRightAngle`, `GeoMarkAngle`, `GeoAutoLabel`). Do đó, kiến trúc cầu nối tối ưu gồm 3 lớp:

### 5.1. Lớp Theme Tự động Đồng bộ (`cornell-obsidian` & `cornell-bw`)

Khi `cornellnote` phát hiện `fastgeo-draw` đã nạp (`\@ifpackageloaded{fastgeo-draw}`), tự động đăng ký 2 theme chuẩn cho `fastgeo-draw` dựa trên chính các màu `cn*` của `cornellnote`:
* Theme `cornell`: `point={fill=cnPrimary, draw=white}`, `segment={cnPrimary, line width=0.75pt}`, `circle={cnAccent, line width=0.7pt}`, `arc={cnAccent, line width=0.7pt}`, `fill={cnAccent!8}`, `angle mark={cnWarn, line width=0.55pt}`, `right angle mark={cnWarn, line width=0.6pt}`, `auxiliary={cnMuted, line width=0.5pt, densely dotted}`, `locus plot={cnAccent, line width=0.9pt}`.
* Theme `cornell-bw`: Kế thừa cấu trúc nét đa kênh của `fastgeo-theme-exam.sty` (`solid`, `dashed`, `dotted`, `dashdotted`, độ dày `1.0pt`–`0.5pt`, `fill=black!10`) và tự động kích hoạt mỗi khi `\g__cornell_bw_bool` là `true`!

### 5.2. Lớp Adapter Tự Căn tâm & Tự Co tỷ lệ trong `\CornellGeoPad`

Mở rộng `\CornellGeoPad` với các khóa mới (giữ nguyên tương thích ngược 100%):
```latex
\CornellGeoPad[
  width=5.5cm, height=5cm, grid=dot, label={Hình chóp},
  fit-objects={A,B,C,K},   % tự động quét bbox của các điểm & đường tròn
  padding=6mm,             % chừa lề trong khung cho nhãn điểm
  scope=true,              % tự bọc \GeoScopeBegin ... \GeoScopeEnd & \GeoSetupPush/Pop
  student-hide={...}       % mã vẽ phụ chỉ hiện ở mode=teacher!
]{
  <mã fastgeo / fastgeo-draw>
}
```
**Cơ chế tính toán tọa độ khi `fit-objects` khác rỗng:**
1. Duyệt danh sách `fit-objects`, dùng `\GeoIfDefined` + `\GeoValP` để lấy `min_x, max_x, min_y, max_y` (hỗ trợ cả điểm `.x, .y` và đường tròn `.cx ± .r, .cy ± .r`).
2. Tính tâm hình học $c_x = (\text{min}_x + \text{max}_x)/2$, $c_y = (\text{min}_y + \text{max}_y)/2$, và tỷ lệ co $s = \min\!\left(\frac{W_{\text{cm}} - 2p}{\max(\text{max}_x - \text{min}_x, 0.1)}, \frac{H_{\text{cm}} - 2p}{\max(\text{max}_y - \text{min}_y, 0.1)}\right)$.
3. Thiết lập `scale=s` và `shift={(-cx, -cy)}` bên trong `scope` đã dịch về tâm khung `(W/2, H/2)` $\rightarrow$ **Mọi hình `GeoFast` luôn nằm chính giữa khung, không bao giờ tràn hay bị cắt xén**, bất kể hệ tọa độ bài toán đặt ở $(0,0)$ hay $(100, 200)$!

### 5.3. Tách biệt Chế độ Sư phạm `mode=student | teacher`

Bổ sung cơ chế truyền mã chứng minh/đường phụ qua khóa `teacher-overlay={...}` (hoặc tùy chọn `auxiliary-in-student=false`) trong `\CornellGeoPad`:
* Ở `mode=student`: Chỉ vẽ hình cơ sở của đề bài (ví dụ tam giác $ABC$ và đường tròn ngoại tiếp $(O)$) trên nền lưới chấm để học sinh tự kẻ đường phụ bằng bút.
* Ở `mode=teacher`: Vẽ thêm toàn bộ đường phụ dựng hình (`auxiliary`), trực tâm, đường thẳng Simson/Euler và ký hiệu góc vuông đáp án.

---

## 6. Danh mục Rủi ro & Lộ trình Tích hợp (Risk Catalog & Phased Roadmap)

### 6.1. Bảng Danh mục Rủi ro (`C1` – `C7`)

| Mã | Mức độ | Vị trí chính xác | Kịch bản tái hiện & Hệ quả | Hướng khắc phục đề xuất |
| :--- | :---: | :--- | :--- | :--- |
| **C1** | 🔴 Critical | `fastgeo-draw.sty` L288–308 vs `cornellnote.sty` L1764–1776 | Đặt `\begin{geofigure}...\end{geofigure}` vào `#2` của `\CornellGeoPad` tạo `tikzpicture` lồng nhau, làm hỏng `shift`/`clip` và có thể lỗi biên dịch. | Không dùng `geofigure` bên trong `\CornellGeoPad`; thêm khóa `scope=true` trực tiếp vào `\CornellGeoPad` để thay thế vai trò cô lập của `geofigure`. |
| **C2** | 🔴 Critical | `cornellnote.sty` L1771 vs `fastgeo.sty` L19658–19672 | Dùng `GeoFast` với tọa độ không đối xứng quanh $(0,0)$ (như $A(0,0), B(8,0), C(2,6)$) bên trong `\CornellGeoPad`: hình bị đẩy lệch lên góc trên phải và bị cắt mất. | Bổ sung thuật toán `fit-objects` tính tâm $(c_x, c_y)$ và hệ số co $s$ tự động bằng `\GeoValP` trước khi vẽ. |
| **C3** | 🟠 Major | `cornellnote.sty` L1756–1785 | Vẽ hai `\CornellGeoPad` liên tiếp cùng dùng ID điểm `A, B, C` mà không bọc `\GeoScopeBegin`/`\GeoScopeEnd`: tọa độ hình sau ghi đè toàn cục hình trước. | Tích hợp `\GeoScopeBegin`/`\GeoScopeEnd` và `\GeoSetupPush`/`\GeoSetupPop` vào `\CornellGeoPad` khi phát hiện `fastgeo` đã nạp. |
| **C4** | 🟠 Major | `fastgeo-draw.sty` L205–227 vs `cornellnote.sty` L698–733 | Bật `theme=classicbw` hoặc `print=true` trên `cornellnote` khi đang vẽ bằng `fastgeo-draw`: các đường màu biến thành xám nhưng không có phân biệt kiểu nét `dashed`/`dotted`. | Tự động định nghĩa & chuyển sang theme `cornell-bw` của `fastgeo-draw` khi `\g__cornell_bw_bool` = `true`. |
| **C5** | 🟠 Major | `fastgeo.sty` L19555, `fastgeo-draw.sty` L351, `cornellnote.sty` L171 | Dùng chung các biến tạm `expl3` (`\l_tmpa_*`, `\l_tmpb_*`) giữa 2 gói trong cùng nhóm thực thi có thể gây ghi đè giá trị tạm nếu gọi lồng trong vòng lặp. | Đặt các biến tính toán của adapter trong không gian tên riêng `\l__cornell_geo_*` và luôn bọc lệnh gọi `GeoFast` trong `\group_begin:...\group_end:`. |
| **C6** | 🟡 Minor | `fastgeo-draw.sty` L29 vs `cornellnote.sty` L67, L685 | Nạp `\usepackage{fastgeo-draw}` trước `\usepackage{cornellnote}` khiến `xcolor` được nạp trước khi `\PassOptionsToPackage{table}{xcolor}` chạy. | Ghi chú rõ thứ tự nạp khuyến nghị (`cornellnote` trước `fastgeo-draw`) trong tài liệu và kiểm tra tương thích với `colortbl`. |
| **C7** | 🟡 Minor | `cornellnote.sty` L1756–1797 | `\CornellGeoPad` chưa có khóa ẩn/hiện lớp đường phụ theo `mode=student|teacher`. | Thêm khóa `teacher-overlay={...}` hoặc `hint-only=true|false` cho `\CornellGeoPad`. |

### 6.2. Lộ trình Tích hợp theo Pha (Phased Integration Roadmap)

* **Pha 1: Gia cố Phạm vi & Chống Lệch Khung (Collision & Bounds Hardening)**
  * [ ] Bọc tự động `\GeoScopeBegin`/`\GeoScopeEnd` và `\GeoSetupPush`/`\GeoSetupPop` bên trong `\CornellGeoPad` (khi `\GeoScopeBegin` tồn tại) để cô lập ID điểm giữa các hình.
  * [ ] Triển khai khóa `fit-objects={...}` và `padding=<dim>` (mặc định `5mm`) trong `cornellnote/geopad` để tự động tính bounding box qua `\GeoValP`, căn tâm và co tỷ lệ vừa khít `\CornellGeoPad` / `\CornellGeoSplit`.
  * [ ] Đảm bảo mọi biến nội bộ của bộ chuyển đổi dùng tiền tố `\l__cornell_geo_*`, tuyệt đối không dựa vào `\l_tmpa_*` quanh các lời gọi `GeoFast`.

* **Pha 2: Đồng bộ Theme & Chế độ In ấn (Native Theme & Print Sync)**
  * [ ] Khi phát hiện `fastgeo-draw` đã nạp (`\@ifpackageloaded{fastgeo-draw}`), tự động đăng ký 2 theme `\GeoDefineTheme{cornell}{...}` (theo bảng màu `cnPrimary`/`cnAccent`/`cnWarn`/`cnMuted`) và `\GeoDefineTheme{cornell-bw}{...}` (đa kênh nét `solid`/`dashed`/`dotted`/`dashdotted` chuẩn in xám).
  * [ ] Hook vào `\__cornell_theme_set:n` để tự động chuyển `\GeoTheme{cornell}` $\leftrightarrow$ `\GeoTheme{cornell-bw}` đồng bộ với `theme=obsidian|classicbw` và `print=true|false` (với tùy chọn tắt nếu người dùng chọn theme thủ công).

* **Pha 3: Tương tác Sư phạm `student`/`teacher` & Bộ Kiểm thử Hồi quy**
  * [ ] Bổ sung khóa `teacher-overlay={...}` cho `\CornellGeoPad` và `\CornellGeoSplit` để ẩn đường dựng hình phụ ở `mode=student` và hiển thị đầy đủ ở `mode=teacher`.
  * [ ] Xây dựng tệp kiểm thử tích hợp `tests/test-geofast-bridge.tex` kiểm tra: (a) thứ tự nạp gói hai chiều, (b) cô lập phạm vi ID trùng tên `A, B, C` trên 2 `\GeoPad` liên tiếp, (c) tự căn tâm với hình tọa độ dương lệch tâm trên khổ A4 và B5, (d) đầu ra `theme=classicbw`, và (e) khác biệt `mode=student` vs `mode=teacher`.

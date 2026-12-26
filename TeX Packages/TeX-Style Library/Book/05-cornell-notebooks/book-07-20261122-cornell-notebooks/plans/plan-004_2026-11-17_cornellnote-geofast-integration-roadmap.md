# Lộ Trình Thực Thi & Kiểm Chứng Tích Hợp Liên Gói: `cornellnote.sty` v3.0 $\leftrightarrow$ `GeoFast` (`fastgeo` / `fastgeo-draw`)

* **Mã kế hoạch:** `plan-004`
* **Tên tệp lưu trữ:** `plans/plan-004_2026-11-17_cornellnote-geofast-integration-roadmap.md`
* **Căn cứ kiểm toán:** `reviews/rev-002_2026-11-17_cornellnote-geofast-compatibility-audit.md` (`rev-002`)
* **Hệ thống liên kết:**
  * **Frontend / Editorial Layer:** `d:\1. TexLive Wrapper\Style_Sources\Book\vncornellnote.sty\cornellnote.sty` (v3.0)
  * **Computational Geometry Backend:** `D:\1. TexLive Wrapper\Package_Sources\GeoCompute\fastgeo.sty` (v2.4.0) & `fastgeo-draw.sty` (v0.2.0)
* **Ngày lập kế hoạch:** 2026-11-17
* **Vai trò Thực thi:** Principal TeX Systems Architect & Cross-Package Integration QA Lead

---

## 0. NGUYÊN TẮC KIẾN TRÚC & HẠ TẦNG KIỂM CHỨNG THỰC NGHIỆM (VERIFICATION HARNESS)

Để đảm bảo mọi thay đổi trên `cornellnote.sty` giải quyết dứt điểm 7 rủi ro (`C1`–`C7`) trong `rev-002` mà **không phá vỡ** chế độ chạy độc lập (khi không nạp `fastgeo`), quy trình thực thi tuân thủ kỷ luật **Test-Driven Integration**:

1. **Nguyên tắc Bảo toàn Độc lập (Zero Hard Dependency):** `cornellnote.sty` tuyệt đối không gọi `\RequirePackage{fastgeo}` hay `\RequirePackage{fastgeo-draw}`. Mọi cầu nối được kích hoạt động qua `\cs_if_exist:NTF` hoặc `\@ifpackageloaded{fastgeo-draw}`.
2. **Cổng Kiểm soát Thực nghiệm (Empirical Gatekeeping):** Mỗi bước triển khai đi kèm một **Bài kiểm thử Thực tế (`tests/geofast/tXX-*.tex`)** chạy trên cả 3 engine (`pdflatex`, `xelatex`, `lualatex`) và có cơ chế **tự kiểm chứng khẳng định (self-asserting TeX checks)** ghi kết quả ra log/stdout để bạn kiểm tra trực tiếp chỉ bằng một lệnh biên dịch.
3. **Cô lập Không gian tên (`Namespace Isolation`):** Toàn bộ biến nội bộ của bộ chuyển đổi `GeoFast` trong `cornellnote.sty` bắt buộc dùng tiền tố `\l__cornell_geo_*` hoặc `\g__cornell_geo_*`, tuyệt đối không dựa vào `\l_tmpa_*` qua ranh giới gọi lệnh của `fastgeo` (khắc phục rủi ro `C5`).

### Hạ tầng Kiểm thử Khởi đầu (Pre-Flight Setup)
- [x] **0.1. Tạo thư mục kiểm thử tích hợp:** `tests/geofast/` và tệp kịch bản chạy kiểm thử tự động `tests/geofast/run-verification.ps1` biên dịch lần lượt các tệp kiểm thử qua `xelatex` và `pdflatex` với `-interaction=nonstopmode -halt-on-error`.
- [x] **0.2. Tạo tệp kiểm tra thứ tự nạp gói hai chiều (`C6`):**
  - `tests/geofast/t00-load-cornell-first.tex`: `\usepackage{cornellnote}` $\rightarrow$ `\usepackage{fastgeo-draw}` (kèm bảng `\CornellCSTable` dùng `colortbl`).
  - `tests/geofast/t00-load-fastgeo-first.tex`: `\usepackage{fastgeo-draw}` $\rightarrow$ `\usepackage{cornellnote}` (kèm bảng `\CornellCSTable`).
  - **Tiêu chí kiểm chứng (`Verify 0`):** Cả hai tệp biên dịch thoát mã `0`, không phát sinh lỗi `Option clash for package xcolor`.

---

## 1. GIAI ĐOẠN 1 — CÔ LẬP PHẠM VI ĐỐI TƯỢNG & BẢO VỆ LỒNG TIKZ (`C1`, `C3`, `C5`)

> **Mục tiêu Giai đoạn 1:** Đảm bảo nhiều khung `\CornellGeoPad` trên cùng một trang có thể tái sử dụng trùng tên điểm (`A, B, C, O`) mà không ghi đè tọa độ của nhau, đồng thời ngăn chặn lỗi lồng `tikzpicture` nếu người dùng vô tình đặt `geofigure` bên trong `\CornellGeoPad`.

### Bước 1.1: Tích hợp Vòng đời Phạm vi Tự động (`scope = true | false`) vào `cornellnote/geopad`
- [x] **1.1.1. Khai báo khóa mới trong `\keys_define:nn { cornellnote/geopad }`:**
  - `scope .bool_set:N = \l__cornell_geo_scope_bool` (giá trị khởi tạo mặc định: `true`).
- [x] **1.1.2. Thực thi bọc phạm vi an toàn trong `\CornellGeoPad`:**
  - Khi `\l__cornell_geo_scope_bool` là `true` và phát hiện `\cs_if_exist:NT \GeoScopeBegin`:
    - Gọi `\GeoScopeBegin` và `\GeoSetupPush` ở đầu nhóm thực thi của `\CornellGeoPad`.
    - Gọi `\GeoSetupPop` và `\GeoScopeEnd` ở cuối nhóm thực thi trước `\group_end:`.
  - Khi `scope = false`: Cho phép người dùng chia sẻ cùng một hệ điểm hình học xuyên suốt từ `\CornellGeoPad` này sang `\CornellGeoPad` kế tiếp (ví dụ: hình 1 dựng tam giác, hình 2 dựng tiếp đường tròn nội tiếp trên cùng bộ điểm đó).

### Bước 1.2: Chặn Lỗi Lồng Môi trường `geofigure` Bên trong `\CornellGeoPad` (`C1`)
- [x] **1.2.1. Vô hiệu hóa an toàn `geofigure` khi đang ở bên trong `tikzpicture` của `GeoPad`:**
  - Bên trong phạm vi của `\CornellGeoPad`, nếu `geofigure` tồn tại (`\cs_if_exist:NT \geofigure`), tạm thời định nghĩa lại cục bộ `geofigure` để:
    1. Tách khóa `theme=...` qua `\keys_set_known:nnN { geodraw / figure } {#1} \l__cornell_geo_rest_tl` (tránh lỗi `pgfkeys: I do not know the key '/tikz/theme'` khi truyền vào `scope`), cập nhật theme cục bộ nếu có.
    2. Mở `\begin{scope}[\l__cornell_geo_rest_tl] ... \end{scope}` thay cho `\tikzpicture ... \endtikzpicture` và phát cảnh báo nhẹ `\msg_warning:nn { cornellnote } { nested-geofigure }`.
  - **Lợi ích:** Ngay cả khi người dùng copy-paste nguyên khối `\begin{geofigure}[theme=...]...\end{geofigure}` từ tài liệu `fastgeo` vào bên trong `\CornellGeoPad`, hình vẫn biên dịch trơn tru không bị lỗi nested `tikzpicture` hay lệch tọa độ.

### 🧪 Kiểm chứng Thực tế Giai đoạn 1 (`tests/geofast/t01-scope-and-nesting.tex`)
- [x] **Kịch bản Test 1A (Cô lập ID trùng tên `C3`):**
  - Khung 1 (`\CornellGeoPad`): Định nghĩa `\GeoPoint{id=A,pos={0,0}}`, `\GeoPoint{id=B,pos={4,0}}` (độ dài $AB = 4$).
  - Khung 2 (`\CornellGeoPad`): Định nghĩa lại `\GeoPoint{id=A,pos={0,0}}`, `\GeoPoint{id=B,pos={10,0}}` (độ dài $AB = 10$).
  - **Khẳng định tự động trong TeX:** Sau Khung 2, kiểm tra `\GeoIfDefined{A}` phải trả về `false` (không rò rỉ ra ngoài), và trong mỗi khung giá trị `\GeoNum{sqrt((B.x-A.x)^2+(B.y-A.y)^2)}` in ra đúng `4` ở Khung 1 và `10` ở Khung 2.
- [x] **Kịch bản Test 1B (Chia sẻ điểm khi `scope=false`):**
  - Khung 1 (`scope=false`): Tạo điểm `\GeoPoint{id=P,pos={2,3}}`. Khung 2 (`scope=false`): Truy xuất `\GeoValP{P.x}` phải trả về `2`.
- [x] **Kịch bản Test 1C (Chống vỡ khi dán nguyên `\begin{geofigure}` vào `GeoPad` — `C1`):**
  - Đặt một khối `\begin{geofigure}[theme=default]...\end{geofigure}` đầy đủ bên trong `\CornellGeoPad` và xác nhận biên dịch thành công, đường vẽ nằm trọn trong khung bo góc của `GeoPad`.

---

## 2. GIAI ĐOẠN 2 — ĐỘNG CƠ TỰ ĐỘNG CĂN TÂM & CO TỶ LỆ (`fit-objects` & `padding`) (`C2`, `C5`)

> **Mục tiêu Giai đoạn 2:** Giải quyết triệt để hiện tượng hình vẽ `GeoFast` có tọa độ lệch gốc (ví dụ $A(10,20), B(26,20), C(14,32)$) bị đẩy lệch khỏi tâm hoặc bị cắt xén bởi viền của `\CornellGeoPad` và `\CornellGeoSplit` trên cả khổ giấy A4 lẫn B5.

### Bước 2.1: Khai báo Khóa Điều khiển Hình học trong `cornellnote/geopad`
- [x] **2.1.1. Bổ sung khóa vào `cornellnote/geopad`:**
  - `setup .tl_set:N = \l__cornell_geo_setup_tl` (tùy chọn: các lệnh dựng hình `\GeoPoint`, `\GeoTriangle`, `\GeoCircle` thực thi **trước** khi tính bounding box, giúp người dùng viết trọn vẹn một hình trong một lệnh `\CornellGeoPad` mà vẫn tự động co vừa khung).
  - `fit-objects .tl_set:N = \l__cornell_geo_fit_objects_tl` (danh sách ID đối tượng `fastgeo` cách nhau bởi dấu phẩy, ví dụ `fit-objects = {A, B, C, O}`, mặc định rỗng).
  - `padding .dim_set:N = \l__cornell_geo_padding_dim` (khoảng đệm an toàn bên trong viền khung để chứa tên điểm $A, B, C$, mặc định `6mm`).
  - `auto-fit .bool_set:N = \l__cornell_geo_autofit_bool` (mặc định `true` khi `fit-objects` không rỗng).

### Bước 2.2: Xây dựng Thuật toán Quét Bounding Box & Biến đổi Affine (`\__cornell_geo_compute_transform:`)
- [x] **2.2.1. Khai báo bộ thanh ghi `fp` riêng biệt (`\l__cornell_geo_*` — tuân thủ `C5`):**
  - `\fp_new:N \l__cornell_geo_minx_fp`, `\fp_new:N \l__cornell_geo_maxx_fp`
  - `\fp_new:N \l__cornell_geo_miny_fp`, `\fp_new:N \l__cornell_geo_maxy_fp`
  - `\fp_new:N \l__cornell_geo_cx_fp`, `\fp_new:N \l__cornell_geo_cy_fp`
  - `\fp_new:N \l__cornell_geo_scale_fp`
  - `\bool_new:N \l__cornell_geo_has_bounds_bool`
- [x] **2.2.2. Thực thi quy trình quét tọa độ qua API công khai của `fastgeo`:**
  1. Thực thi `\l__cornell_geo_setup_tl` (nếu khác rỗng) **trước** khi mở `tikzpicture` và tính bounding box.
  2. Nếu `fit-objects` khác rỗng và `\cs_if_exist:NT \GeoValP`:
     - Duyệt qua từng ID `<obj>` trong `\l__cornell_geo_fit_objects_tl`:
     - Nếu `<obj>` là điểm (`\GeoIfDefined{#1}` và `\GeoIfDefined{#1.x}`): cập nhật `minx, maxx, miny, maxy` từ `\GeoValP{#1.x}` và `\GeoValP{#1.y}`.
     - Nếu `<obj>` là đường tròn (`\GeoIfDefined{#1.cx}` và `\GeoIfDefined{#1.r}`): cập nhật bao đóng `[cx - r, cx + r] × [cy - r, cy + r]`.
  3. Tính tâm hình học và tỷ lệ co vừa khít vùng khả dụng $(W_{\text{avail}}, H_{\text{avail}}) = (\text{width} - 2\cdot\text{padding},\; \text{height} - 2\cdot\text{padding})$:
     $$c_x = \frac{x_{\min} + x_{\max}}{2}, \qquad c_y = \frac{y_{\min} + y_{\max}}{2}$$
     $$s = \min\!\left(\frac{W_{\text{avail}} / 1\,\text{cm}}{\max(x_{\max} - x_{\min},\; 0.05)},\; \frac{H_{\text{avail}} / 1\,\text{cm}}{\max(y_{\max} - y_{\min},\; 0.05)}\right)$$
  4. Áp dụng phép biến đổi vào `scope` vẽ bên trong `\CornellGeoPad`:
     ```latex
     \begin{scope}[
       shift={({\l__cornell_geo_width_dim/2},{\l__cornell_geo_height_dim/2})},
       scale=\fp_use:N \l__cornell_geo_scale_fp,
       shift={({-\fp_use:N \l__cornell_geo_cx_fp},{-\fp_use:N \l__cornell_geo_cy_fp})}
     ]
     ```
  - *Bù trừ tỷ lệ nét vẽ & bán kính điểm:* Trong TikZ, `scale = s` chỉ biến đổi tọa độ hình học, không làm biến dạng độ dày nét (`line width`) hay kích thước `node`/chấm điểm (`pt`).

### 🧪 Kiểm chứng Thực tế Giai đoạn 2 (`tests/geofast/t02-autofit-and-centering.tex`)
- [x] **Kịch bản Test 2A (Hình lệch tâm toàn dương — `C2`):**
  - Dựng tam giác $A(10, 20)$, $B(26, 20)$, $C(14, 32)$ và đường tròn ngoại tiếp `O` (`T_circumcircle`) bên trong `\CornellGeoPad[width=5.5cm, height=5cm, fit-objects={A,B,C,T_circumcircle}, padding=6mm, setup={...}]`.
  - **Tiêu chí kiểm chứng (`Verify 2A`):** In ra log giá trị tâm và tỷ lệ tính được. Trên PDF kết quả, tam giác và đường tròn nằm chính giữa khung `5.5cm × 5cm`, cách đều 4 cạnh tối thiểu `6mm`, không chạm viền.
- [x] **Kịch bản Test 2B (Co giãn tự động trên khổ giấy B5 & `\CornellGeoSplit`):**
  - Biên dịch cùng một khối `\CornellGeoSplit[fit-objects={A,B,C}]{...}{...}` ở hai chế độ `\usepackage[paper=a4]{cornellnote}` và `\usepackage[paper=b5]{cornellnote}`.
  - **Tiêu chí kiểm chứng (`Verify 2B`):** Không có cảnh báo `Overfull \hbox`, hình vẽ trong cột trái của `\CornellGeoSplit` tự động thu nhỏ tương ứng theo chiều rộng cột B5 mà không bị cắt mất đỉnh.

---

## 3. GIAI ĐOẠN 3 — ĐỒNG BỘ BẢNG MÀU & CHẾ ĐỘ IN ĐEN TRẮNG (`classicbw`) (`C4`)

> **Mục tiêu Giai đoạn 3:** Đảm bảo hình vẽ hình học từ `fastgeo-draw` hòa quyện hoàn hảo với thẩm mỹ Swiss-minimalist "Obsidian & Slate" của `cornellnote`, và tự động chuyển sang hệ thống phân biệt đa kênh nét (`solid` / `dashed` / `dotted` / `dashdotted`) khi bật `theme=classicbw` hoặc `print=true`.

### Bước 3.1: Đăng ký Bộ Theme Chuẩn `cornell` và `cornell-bw` cho `fastgeo-draw`
- [x] **3.1.1. Khai báo khóa `geo-theme` trong `\CornellSetup` và `cornellnote/geopad`:**
  - `geo-theme .choices:nn = { auto , cornell , cornell-bw , manual }` (mặc định `auto`: tự động chọn `cornell` khi `theme=obsidian` và `cornell-bw` khi `theme=classicbw` / `print=true`; chọn `manual` nếu người dùng muốn giữ theme riêng của `fastgeo-draw` như `book` hay `exam`).
- [x] **3.1.2. Định nghĩa hai theme ánh xạ trực tiếp sang 21 phần tử hợp lệ của `fastgeo-draw.sty` (`\__cornell_geofast_register_themes:`):**
  - Thực thi tại `\AtBeginDocument` nếu `\@ifpackageloaded{fastgeo-draw}` đúng (lưu ý: `fastgeo-draw.sty` dùng tên phần tử `line` chứ không phải `straight`):
    1. **Theme `cornell` (Chế độ màn hình / in màu):**
       - `point = {circle, fill=cnPrimary, draw=white, line width=0.5pt, inner sep=1.4pt}`
       - `segment = {cnPrimary, line width=0.75pt}`
       - `line = {cnPrimary!80, line width=0.6pt}`
       - `circle = {cnAccent, line width=0.75pt}`
       - `arc = {cnAccent, line width=0.75pt}`
       - `polygon = {cnPrimary, line width=0.75pt}`
       - `fill = {cnAccent!8}`
       - `angle mark = {cnWarn, line width=0.55pt}`
       - `right angle mark = {cnWarn, line width=0.6pt}`
       - `auxiliary = {cnMuted, line width=0.5pt, densely dotted}`
       - `locus plot = {cnAccent, line width=0.9pt}`
       - `leader = {cnMuted, line width=0.4pt}`
    2. **Theme `cornell-bw` (Chế độ in laser đen trắng `classicbw` / `print=true`):**
       - Phân biệt các đối tượng bằng **kiểu nét và độ dày** để không bị lẫn thành các nét xám giống nhau:
       - `point = {circle, fill=black, draw=white, line width=0.5pt, inner sep=1.4pt}`
       - `segment = {black, solid, line width=0.85pt}`
       - `line = {black!85, dashdotted, line width=0.55pt}`
       - `circle = {black, densely dashed, line width=0.7pt}`
       - `arc = {black, densely dashed, line width=0.7pt}`
       - `polygon = {black, solid, line width=0.85pt}`
       - `fill = {black!8}`
       - `angle mark = {black, solid, line width=0.55pt}`
       - `right angle mark = {black, solid, line width=0.65pt}`
       - `auxiliary = {black!70, densely dotted, line width=0.5pt}`
       - `locus plot = {black, solid, line width=1.1pt}`

### Bước 3.2: Đồng bộ Động Khi Chuyển Đổi Theme Trong Tài Liệu
- [x] **3.2.1. Móc nối (Hook) vào `\__cornell_theme_set:n` và `\CornellGeoPad`:**
  - Khi `\g__cornell_geo_theme_str` là `auto`, tự động gọi `\GeoTheme{cornell-bw}` nếu `\g__cornell_bw_bool` là `true`, ngược lại gọi `\GeoTheme{cornell}`.
  - Khi `geo-theme = manual`, tôn trọng tuyệt đối lựa chọn `\GeoTheme{...}` của người dùng.

### 🧪 Kiểm chứng Thực tế Giai đoạn 3 (`tests/geofast/t03-theme-and-print-sync.tex`)
- [x] **Kịch bản Test 3A (Đồng bộ màu `obsidian` $\leftrightarrow$ `classicbw` — `C4`):**
  - Tạo một hình hình học tổng hợp gồm: tam giác $ABC$ (`\GeoDrawPolygon`), đường tròn ngoại tiếp (`\GeoDrawCircle`), đường cao $AH$ (`geo auxiliary`), góc vuông tại $H$ (`\GeoMarkRightAngle`).
  - Render hình này ở nửa trên trang với `\CornellSetup{theme=obsidian}`, sau đó gọi `\CornellSetup{print=true}` và render lại cùng hình đó ở nửa dưới trang.
  - **Tiêu chí kiểm chứng (`Verify 3A`):**
    - Nửa trên: Đường tròn màu Indigo (`cnAccent`), ký hiệu góc vuông màu Amber (`cnWarn`), đường cao màu xám (`cnMuted`).
    - Nửa dưới: Đường tròn tự động đổi sang nét đứt (`densely dashed`) màu đen, đường cao là nét chấm (`densely dotted`), không phát sinh cảnh báo `theme-element` từ `fastgeo-draw`.

---

## 4. GIAI ĐOẠN 4 — TƯƠNG TÁC SƯ PHẠM (`mode = student | teacher`) & MỞ RỘNG WIDGETS (`C7`)

> **Mục tiêu Giai đoạn 4:** Biến `CornellGeoPad` và `CornellGeoSplit` thành công cụ giảng dạy chủ động hai chế độ: bản học sinh (`student`) chỉ hiển thị hình đề bài và khung chứng minh khuyết; bản giáo viên (`teacher`) hiển thị đầy đủ đường phụ dựng hình, lời giải chứng minh và đáp số tính toán từ `GeoFast`.

### Bước 4.1: Hỗ trợ Lớp Dựng Hình Giáo Viên (`teacher-overlay`) trong `CornellGeoPad`
- [x] **4.1.1. Khai báo khóa `teacher-overlay` và `student-overlay` trong `cornellnote/geopad`:**
  - `teacher-overlay .tl_set:N = \l__cornell_geo_teacher_overlay_tl` (mã TikZ / `fastgeo-draw` chỉ thực thi khi `\g__cornell_mode_str = teacher`).
  - `student-overlay .tl_set:N = \l__cornell_geo_student_overlay_tl` (mã chỉ dẫn mờ chỉ hiện khi `\g__cornell_mode_str = student`, ví dụ: gợi ý đặt thước hoặc điểm trung gian).
- [x] **4.1.2. Thứ tự kết xuất lớp (Layering Order):**
  1. Lưới nền khung `GeoPad` (`dot` / `none`).
  2. Hình cơ sở đề bài (`#2`).
  3. Nếu `mode = teacher`: thực thi `\l__cornell_geo_teacher_overlay_tl` (vẽ đường phụ `auxiliary`, điểm đồng quy, quỹ tích đáp án).
  4. Nếu `mode = student`: thực thi `\l__cornell_geo_student_overlay_tl` (nếu có).

### Bước 4.2: Nâng cấp `\CornellGeoSplit` cho Bài tập Chứng minh Hình học Hai Chế độ
- [x] **4.2.1. Tích hợp mượt mà với `\CornellFillBlank` và `\CornellHandwritingSpace`:**
  - Cho phép đặt các bước chứng minh hình học ở cột phải của `\CornellGeoSplit` sử dụng trực tiếp giá trị tính toán từ `GeoFast` (`\GeoPrint`, `\GeoNum`):
    ```latex
    \CornellGeoSplit[
      fit-objects={A,B,C,H},
      setup={
        \GeoPoint{id=A,pos={1.5,4}}\GeoPoint{id=B,pos={0,0}}\GeoPoint{id=C,pos={6,0}}
        \GeoTriangle{id=T,points={A,B,C}}
        \GeoLine{id=BC,through={B,C}}
        \GeoPoint{id=H,type=proj,point=A,line=BC}
      },
      teacher-overlay={
        \GeoDrawSegment[geo auxiliary]{A,H}
        \GeoMarkRightAngle{B,H,A}
      }
    ]{
      \GeoDrawPolygon{A,B,C}
      \GeoDrawPoint{A,B,C}
      \GeoDrawLabel{A,B,C}
    }{
      \textbf{Bài toán:} Tính diện tích tam giác $ABC$.\\
      \textbf{Lời giải:} Diện tích $S = \CornellFillBlank[2.5cm]{\GeoPrint{T.area}}$.
    }
    ```

### 🧪 Kiểm chứng Thực tế Giai đoạn 4 (`tests/geofast/t04-student-teacher-workflow.tex`)
- [x] **Kịch bản Test 4A (Kiểm thử Song song Bản Học sinh vs. Bản Giáo viên — `C7`):**
  - Biên dịch cùng một tệp nguồn với 2 cấu hình:
    1. `\usepackage[mode=student]{cornellnote}` $\rightarrow$ Xuất `out-student.pdf`.
    2. `\usepackage[mode=teacher]{cornellnote}` $\rightarrow$ Xuất `out-teacher.pdf`.
  - **Tiêu chí kiểm chứng (`Verify 4A`):**
    - Trên `out-student.pdf`: Chỉ hiện tam giác $ABC$ và chỗ trống chấm bi (`\CornellFillBlank`), không hiện đường cao $AH$ và góc vuông tại $H$.
    - Trên `out-teacher.pdf`: Hiện đầy đủ đường cao $AH$ nét chấm mờ, ký hiệu góc vuông tại $H$, và tự động điền giá trị số học chính xác từ `\GeoPrint{T.area}` vào ô trống.

---

## 5. GIAI ĐOẠN 5 — BỘ KIỂM THỬ HỒI QUY TOÀN DIỆN & BẢNG ĐỐI SOÁT NGHIỆM THU

Sau khi hoàn tất 4 giai đoạn trên, chạy toàn bộ bộ kiểm thử tự động trong `tests/geofast/` và xác nhận đạt 100% bảng tiêu chí nghiệm thu cuối cùng:

| Mã Kiểm thử | Tên Tệp Kiểm thử | Rủi ro Xử lý | Điều kiện Nghiệm thu Thực tế (Pass Criteria) | Trạng thái |
| :--- | :--- | :---: | :--- | :---: |
| **T-00** | `t00-load-cornell-first.tex`<br>`t00-load-fastgeo-first.tex` | `C6` | Biên dịch 0 lỗi trên cả 2 thứ tự nạp gói; bảng `\CornellCSTable` hiển thị màu xen kẽ hàng bình thường. | [x] |
| **T-01** | `t01-scope-and-nesting.tex` | `C1`, `C3` | Hai khung `\CornellGeoPad` liên tiếp dùng chung ID `A, B, C` không ghi đè nhau; bọc `geofigure` bên trong `GeoPad` không gây lỗi nested `tikzpicture`. | [x] |
| **T-02** | `t02-autofit-and-centering.tex` | `C2`, `C5` | Hình tọa độ dương lệch tâm $(10,20)-(26,32)$ tự động căn chính giữa khung trên cả `paper=a4` và `paper=b5`, không bị cắt xén hay lệch biến tạm `\l_tmpa_*`. | [x] |
| **T-03** | `t03-theme-and-print-sync.tex` | `C4` | Chuyển đổi `theme=obsidian` $\rightarrow$ `print=true` tự động kích hoạt `cornell-bw`, đường tròn chuyển sang nét đứt, đường phụ sang nét chấm. | [x] |
| **T-04** | `t04-student-teacher-workflow.tex` | `C7` | `mode=student` ẩn `teacher-overlay` và giữ ô trống `\CornellFillBlank`; `mode=teacher` hiển thị trọn vẹn nét phụ và đáp số từ `\GeoPrint`/`\GeoNum`. | [x] |
| **T-05** | `t05-standalone-regression.tex` | *(Bảo toàn)* | Biên dịch tài liệu `cornellnote` **không** nạp `fastgeo` / `fastgeo-draw`: mọi lệnh `\CornellGeoPad` vẽ TikZ thuần túy chạy nguyên vẹn như v3.0, 0 cảnh báo. | [x] |

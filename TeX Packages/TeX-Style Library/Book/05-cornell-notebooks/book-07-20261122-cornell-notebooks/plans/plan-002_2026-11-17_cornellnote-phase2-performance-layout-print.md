# Kế Hoạch Thực Thi Chi Tiết Phase 2 — Tối Ưu Hiệu Năng Biên Dịch, Chống Đè Cột Cue, Chế Độ In Ấn & Đa Khổ Giấy (`cornellnote.sty`)

* **Mã kế hoạch:** `plan-002`
* **Tên tệp lưu trữ:** `plans/plan-002_2026-11-17_cornellnote-phase2-performance-layout-print.md`
* **Căn cứ kiểm toán:** `reviews/rev-001_2026-11-17_cornellnote-package-audit.md` (`rev-001`)
* **Kế hoạch tiền đề:** `plans/plan-001_2026-11-17_cornellnote-phase1-expl3-migration.md` (`plan-001`)
* **Đối tượng tác động:** `cornellnote.sty` (từ v3.0-alpha $\rightarrow$ v3.0-beta)
* **Ngày lập kế hoạch:** 2026-11-17
* **Vai trò Thực thi:** Principal TeX Systems Architect, Rendering Performance Lead & Editorial Print Engineer

---

## 1. TỔNG QUAN MỤC TIÊU & KỶ LUẬT KỸ THUẬT PHASE 2

Sau khi Phase 1 (`plan-001`) hoàn tất việc chuyển đổi lõi sang `expl3` thuần và dọn sạch không gian tên, Phase 2 tập trung giải quyết triệt để **4 nút thắt vật lý và thị giác** (`B9`, `B10`, `B11`, `B16` cùng các vấn đề WCAG/In ấn trong Mục 4 của `rev-001`):

1. **Tăng tốc độ biên dịch gấp 15–20 lần (`Zero-Loop Grid Rendering`):** Xóa bỏ hoàn toàn các vòng lặp `\foreach` lồng nhau sinh hàng nghìn nút TikZ trên mỗi trang (`\cn@gridfill` dòng 138–154 và `\GraphSketchPad` dòng 298–303). Chuyển sang cơ chế **PDF Form XObject / TikZ Pattern (`patterns.meta`)** và toán tử `grid` nguyên bản của PGF.
2. **Thuật toán chống va chạm dọc tự động cho Cột Cue (`Cue Column Anti-Collision Engine`):** Khắc phục triệt để lỗi các thẻ `\CueQuestion`, `\CueTag`, `\CueFlashcard` in đè lên nhau khi được gọi gần nhau (lỗi `B9`, dòng 189–199, 388) bằng cơ chế theo dõi vị trí tuyệt đối trên trục $y$ (`\pdfsavepos` / `zref-savepos`) và tự động bù độ lệch dọc (`<voffset>`).
3. **Chuẩn hóa Tương phản WCAG 2.2 AA & Chế độ In Đen Trắng (`print=true` / `theme=classicbw`):** Nâng độ tương phản của màu `cnWarn` và nhãn tab chương lên ngưỡng $\ge 4.5 : 1$; thiết kế biến thể **Wireframe (khung nét mảnh, nền trắng)** cho toàn bộ trang bìa (`obsidian`, `blueprint`), thanh Bento Header và hộp cảnh báo để không tốn mực và không làm cong giấy khi in laser.
4. **Tham số hóa Hình học Trang Đa Khổ giấy (`paper=a4|b5|letter`) & Đảo lề Hai mặt (`twoside`):** Loại bỏ 100% các tọa độ đóng cứng theo khổ A4 (`21cm`, `29.7cm`, `19.5cm`, `18.3cm`, `\hspace*{-5cm}` — lỗi `B10`) và đồng bộ hóa nhịp đường cơ sở (`5mm Baseline Grid Snapping`) quanh các hộp `tcolorbox` / công thức toán.

---

## 2. BƯỚC 1 — TỐI ƯU HÓA ĐỘNG CƠ KẾT XUẤT LƯỚI NỀN (`B11`, DÒNG 138–154, 298–325, 486–493)

> **Vấn đề gốc:** Hiện tại mỗi trang `dot` chạy vòng lặp $36 \times 45 = 1.620$ lệnh `\fill circle (0.55pt)`. Một tài liệu 100 trang bắt TeX phân tích cú pháp $162.000$ đường tròn. Khi chuyển sang `patterns.meta`, PDF chỉ định nghĩa **1 ô mẫu $5\,\text{mm} \times 5\,\text{mm}$ duy nhất** trong bộ nhớ và lát kín vùng chọn ở cấp phần cứng đồ họa.

### 1.1. Tái thiết kế `\__cornell_grid_fill:nnn` bằng `patterns.meta` và PGF Native Grid
* [x] **1.1.1. Nạp thư viện `patterns.meta` và khai báo Pattern Lưới Chấm (`cnDotPattern`):**
  * Khai báo một lần ở phần khởi tạo gói:
    ```latex
    \usetikzlibrary{patterns.meta}
    \tikzDeclarePattern{
      name = cnDotPattern,
      type = uncolored,
      bottom left = { \pgfqpoint{0pt}{0pt} },
      top right   = { \pgfqpoint{5mm}{5mm} },
      tile size   = { \pgfqpoint{5mm}{5mm} },
      code        = {
        \pgfpathcircle{\pgfqpoint{2.5mm}{2.5mm}}{0.55pt}
        \pgfusepath{fill}
      }
    }
    ```
* [x] **1.1.2. Viết lại hàm vẽ lưới `\__cornell_grid_fill:nnn { <style> } { <width> } { <height> }` (thay thế `\cn@gridfill` dòng 138–154):**
  * [x] Nhánh `dot`: Thay hai vòng lặp `\foreach` bằng một lệnh lấp đầy mẫu duy nhất, căn gốc tại đỉnh trên của vùng ghi chép (`y = #3`) để chấm đầu tiên luôn khớp với `\topskip = 5mm`:
    ```latex
    \fill [pattern = {cnDotPattern}, pattern color = cnGridStrong]
      (0, 0) rectangle (#2, #3);
    ```
  * [x] Nhánh `squared`: Thay hai vòng lặp `\foreach` vẽ từng đoạn thẳng bằng một toán tử `grid` nguyên bản của TikZ (với `yshift` neo theo cạnh trên `#3`):
    ```latex
    \draw [cnGrid, line width = 0.35pt, step = 5mm]
      (0, 0) grid (#2, #3);
    ```
  * [x] Nhánh `ruled`: Dùng toán tử `grid` với `xstep = #2`, `ystep = 8mm` thay vì vòng lặp `\foreach \cn@j`.

### 1.2. Tối ưu hóa `\CornellGraphSketchPad` & Lưới Kỹ thuật Bìa `blueprint`
* [x] **1.2.1. Loại bỏ 6 vòng lặp `\foreach` trong `\cn@gsp@draw` (dòng 298–318):**
  * Thay toàn bộ các vòng lặp vẽ vạch $1\,\text{mm}$, $5\,\text{mm}$ và $10\,\text{mm}$ bằng 3 lệnh `grid` nguyên bản trong phạm vi đã `clip`:
    ```latex
    \draw [cnGrid!50,     line width = 0.15pt, step = 1mm]
      (-\l__cornell_gsp_width_dim/2, -\l__cornell_gsp_height_dim/2)
      grid (\l__cornell_gsp_width_dim/2, \l__cornell_gsp_height_dim/2);
    \draw [cnGrid,        line width = 0.30pt, step = 5mm]
      (-\l__cornell_gsp_width_dim/2, -\l__cornell_gsp_height_dim/2)
      grid (\l__cornell_gsp_width_dim/2, \l__cornell_gsp_height_dim/2);
    \draw [cnGridStrong,  line width = 0.35pt, step = 10mm]
      (-\l__cornell_gsp_width_dim/2, -\l__cornell_gsp_height_dim/2)
      grid (\l__cornell_gsp_width_dim/2, \l__cornell_gsp_height_dim/2);
    ```
* [x] **1.2.2. Tối ưu hóa lưới nền bìa `blueprint` (dòng 486–493):**
  * Thay 4 vòng lặp `\foreach` trên toàn trang bằng 2 lệnh `\draw[step=5mm] (0,0) grid (\paperwidth,\paperheight);` và `\draw[step=25mm] (0,0) grid (\paperwidth,\paperheight);`.

---

## 3. BƯỚC 2 — THUẬT TOÁN CHỐNG VA CHẠM DỌC CHO CỘT CUE & ĐỒNG BỘ LƯỚI DÒNG (`B9`, `B16`)

### 2.1. Động cơ Chống Chồng Đè Thẻ Cue (`\__cornell_cue_place:n`, dòng 189–199, 388)
> **Cơ chế hoạt động:** Mỗi khi gọi `\CueQuestion`, `\CueTag` hoặc `\CueFlashcard`, gói đo chiều cao thực tế (`\ht + \dp`) của hộp nội dung sắp đặt vào cột trái, đồng thời đọc tọa độ $y$ trên trang của điểm neo hiện tại qua cơ chế lưu vị trí của kernel (`\pdfsavepos` / `\savepos`). Nếu điểm neo mới nằm cao hơn đáy của thẻ Cue liền trước trên cùng một trang, gói tự động tính độ lùi `\l__cornell_cue_shift_dim` và truyền vào tham số thứ hai `\marginnote{...}[\l__cornell_cue_shift_dim]`.

* [x] **2.1.1. Khai báo bộ theo dõi vị trí dọc trên trang:**
  * Khai báo biến toàn cục:
    * `\int_new:N \g__cornell_cue_id_int` (đếm tổng số thẻ Cue trong tài liệu)
    * `\int_new:N \g__cornell_cue_last_page_int` (trang của thẻ Cue liền trước)
    * `\dim_new:N \g__cornell_cue_lowest_y_dim` (tọa độ $y$ thấp nhất mà thẻ Cue liền trước đã chiếm tới, tính từ đáy trang)
    * `\dim_const:Nn \c__cornell_cue_min_gap_dim { 3.5mm }` (khoảng hở tối thiểu giữa 2 thẻ Cue liên tiếp)
* [x] **2.1.2. Viết hàm bọc chung `\__cornell_cue_emit:n { <content> }`:**
  * [x] Đo hộp: Đóng gói `<content>` vào `\hbox_set:Nn \l__cornell_cue_box { \parbox[t]{\marginparwidth}{#1} }`, lấy tổng chiều cao $H = \box_ht:N \l__cornell_cue_box + \box_dp:N \l__cornell_cue_box$.
  * [x] Ghi nhận vị trí thực từ lượt biên dịch trước qua tệp `.aux` (`\__cornell_cue_record_pos:nnn { <id> } { <page> } { <ypos_sp> }`).
  * [x] Nếu cùng trang với thẻ Cue trước (`page == last_page`) và tọa độ $y_{\text{current}} > \g__cornell_cue_lowest_y_dim - \c__cornell_cue_min_gap_dim$:
    * Tính độ dời xuống: $\Delta y = y_{\text{current}} - (\g__cornell_cue_lowest_y_dim - \c__cornell_cue_min_gap_dim)$.
    * Cập nhật $\g__cornell_cue_lowest_y_dim = y_{\text{current}} - \Delta y - H$.
    * Gọi `\marginnote{\box_use:N \l__cornell_cue_box}[\Delta y]`.
  * [x] Ngược lại (trang mới hoặc không va chạm):
    * Cập nhật $\g__cornell_cue_lowest_y_dim = y_{\text{current}} - H$.
    * Gọi `\marginnote{\box_use:N \l__cornell_cue_box}[0pt]`.
* [x] **2.1.3. Chống mồ côi thẻ Cue cuối trang (`Orphan Cue Guard`):**
  * Thêm `\Needspace*{1.8\baselineskip}` tùy chọn trước khi phát thẻ Cue nếu thẻ Cue được gọi ngay đầu đoạn văn mới, tránh trường hợp thẻ Cue nằm lại cuối trang cũ còn đoạn văn hoặc `FormulaCard` nhảy sang trang mới.

### 2.2. Đồng bộ Nhịp Lưới Đường Cơ Sở $5\,\text{mm}$ (`Baseline Grid Snapping`) & Hộp `FormulaCompare` (`B16`)
* [x] **2.2.1. Chuẩn hóa khoảng cách dọc theo bội số của `5mm` (`14.2264pt`):**
  * Trong `\CornellSection` (dòng 214–217): Đổi `\addvspace{4pt}` và `\vspace{3pt}` cộng với chiều cao tiêu đề sao cho tổng không gian chiếm dụng của tiêu đề mục bằng đúng $2 \times 5\,\text{mm} = 10\,\text{mm}$.
  * Cung cấp tùy chọn khóa `grid-snap = true | false` trong `\CornellSetup`: Khi bật `grid-snap = true`, đặt `before skip = 5mm`, `after skip = 5mm` cho `CornellFormula`, `CornellWarn`, `CornellFormulaCard`, `CornellWatchOutBox`, `CornellQuickTipBox` để khoảng đệm quanh hộp luôn ăn khớp với bước lưới $5\,\text{mm}$.
  * Tăng khoảng đệm đỉnh trang (`top` trong `geometry`, dòng 109) từ `2.4cm` lên `2.55cm` (lùi vùng chữ xuống $1.5\,\text{mm}$ so với vạch kẻ Header tại $y = \paperheight - 2.4\,\text{cm}$) để viền trên của hộp đầu trang không bao giờ chạm vào vạch kẻ Header (sửa lỗi Mục 4.1 của `rev-001`).
* [x] **2.2.2. Bổ sung khả năng ngắt trang và xếp chồng tự động cho `CornellFormulaCompare` (`B16`, dòng 399–408):**
  * Thêm khóa `breakable` vào định nghĩa `CornellFormulaCompare` (`FormulaCompare`).
  * Cho phép tùy chọn `[stack-on-narrow]` để khi đặt trong cột hẹp, hộp tự động chuyển từ `sidebyside` (2 cột ngang) sang xếp chồng trên–dưới.

---

## 4. BƯỚC 3 — CHUẨN HÓA MÀU SẮC WCAG 2.2 AA & CHẾ ĐỘ IN ĐEN TRẮNG (`print=true` / `theme=classicbw`)

### 3.1. Hiệu chỉnh Bảng màu Mặc định Đạt Chuẩn Tương phản WCAG 2.2 AA ($\ge 4.5 : 1$)
* [x] **3.1.1. Tinh chỉnh sắc độ trong המục 3 (dòng 101–106, 603, 1003–1005):**
  * Đổi `cnWarn` từ `#D97706` (Amber 600, tương phản $3.16 : 1$ — trượt chuẩn AA) sang **`#B45309` (Amber 700, độ chói $L \approx 0.165$, tương phản trên nền trắng đạt $4.88 : 1$ — vượt chuẩn WCAG AA)**; đồng thời bổ sung màu nền nhạt `cnWarnBg` (`#FFFBEB`) cho thân hộp cảnh báo.
  * Đổi `cnEmerald` từ `#059669` (tương phản $3.75 : 1$ với chữ trắng) sang **`#047857` (Emerald 700, tương phản $5.42 : 1$ với chữ trắng)** để huy hiệu `\CSBadge{core}` (`CỐT LÕI 7+`) sắc nét tuyệt đối.
  * Trong `\cn@tabs@full` (dòng 617): Tăng độ đậm chữ của các tab chương không hoạt động từ `cnPrimary!38` (tương phản $2.1 : 1$) lên **`cnPrimary!68`** (tương phản $5.6 : 1$ trên nền `cnTabIdle` `#F4F4F5`).

### 3.2. Thiết kế Hệ thống Theme & Chế độ Tiết kiệm Mực In (`theme = obsidian | classicbw`, `print = true | false`)
* [x] **3.2.1. Khai báo khóa `theme` và `print` trong `\CornellSetup`:**
  * `theme .choices:nn = { obsidian , classicbw }` (trong đó `print = true` là bí danh bật nhanh `theme = classicbw`).
  * Khai báo cờ `\bool_new:N \g__cornell_bw_bool`.
* [x] **3.2.2. Bảng ánh xạ Token Màu & Hình thức Phân biệt khi `classicbw` bật:**
  * Thay vì chỉ biến tất cả các màu thành đen thuần (làm mất khả năng phân biệt ngữ nghĩa giữa hộp Công thức, hộp Cảnh báo và hộp Mẹo nhanh), chế độ `classicbw` sử dụng **Phân biệt Hình thức Đa tầng (Multi-Modal Visual Differentiation)**:
    * `cnPrimary` $\rightarrow$ `#000000` (Đen 100%).
    * `cnAccent` $\rightarrow$ `#1F2937` (Xám than đậm 88%, tương phản $14.6 : 1$).
    * `cnWarn` $\rightarrow$ `#374151` (Xám chì 78%, tương phản $10.3 : 1$).
    * `cnGrid` $\rightarrow$ `#D1D5DB` (Xám 20%, đảm bảo không bị mất nét khi photocopy).
    * **Kiểu thanh viền trái (`borderline west`):**
      * `CornellFormulaCard` / `CornellFormula`: Thanh liền đậm `2.5pt` đen.
      * `CornellWatchOutBox` / `CornellWarn`: **Thanh nét đôi** (`borderline west = {1.2pt}{0pt}{black}, borderline west = {1.2pt}{2.4pt}{black}`) + biểu tượng tam giác cảnh báo.
      * `CornellQuickTipBox`: **Thanh nét đứt** (`borderline west = {2.2pt}{0pt}{black, dashed}`) + biểu tượng tia sét.
* [x] **3.2.3. Chuyển đổi Wireframe cho các Mảng Đen Đặc lớn khi `classicbw` bật:**
  * [x] **Bìa `obsidian` (dòng 447) & `blueprint` (dòng 484):** Khi `\g__cornell_bw_bool` là `true`, KHÔNG tô `\fill[cnInk]` hay `\fill[cnNavy]` phủ kín trang A4; chuyển sang nền trắng, đảo toàn bộ đường kẻ vàng/trắng thành nét mực đen (`cnPrimary`), giữ nguyên đồ họa hình học (astroid, lập phương nội tiếp cầu).
  * [x] **Thanh Bento Header của `CornellCheatSheet` (dòng 703–718) & `CornellQuickCheck` (dòng 845):** Chuyển từ `\fill[cnPrimary]` chữ trắng sang `\fill[white, draw=cnPrimary, line width=0.9pt]` chữ đen đậm, giúp tiết kiệm 95% lượng toner ở đầu mỗi trang kiểm tra/tra cứu.
  * [x] **Nút bấm máy tính `\CSKey` (dòng 1026):** Chuyển từ nền đen chữ trắng sang phím viền đôi bóng đổ nét mảnh (`fill=white, draw=black, line width=0.5pt`) giống sách hướng dẫn sử dụng máy tính CASIO chính hãng.

---

## 5. BƯỚC 4 — THAM SỐ HÓA HÌNH HỌC TRANG ĐA KHỔ GIẤY (`A4` / `B5` / `LETTER`) & CHẾ ĐỘ HAI MẶT (`twoside`) (`B10`)

> **Vấn đề gốc:** Hiện tại gói đóng cứng tọa độ tuyệt đối theo khổ A4 dọc suốt 1044 dòng: `21cm`, `29.7cm`, `19.5cm`, `18.3cm`, `5.9cm`, `27.3cm`, và dùng `\hspace*{-5cm}` trong `\cn@wide` / `\IndexRow` (lỗi `B10`). Nếu người dùng cần in sách khổ **B5 (`17.6cm × 25.0cm`)** hoặc in sách 2 mặt (`twoside` — lề gáy sách luân phiên trái/phải), toàn bộ khung trang và mục lục sẽ vỡ hoàn toàn.

### 4.1. Hệ thống Biến Kích thước Động (`Dynamic Layout Dimensions`)
* [x] **4.1.1. Khai báo khóa `paper` và `twoside` trong `\CornellSetup`:**
  * `paper .choices:nn = { a4 , b5 , letter }` (mặc định `a4`).
  * `twoside .bool_gset:N = \g__cornell_twoside_bool` (mặc định `false`).
* [x] **4.1.2. Thay thế toàn bộ hằng số tọa độ cứng bằng hàm tính động `\__cornell_compute_layout_dims:`:**
  Khai báo và tự động tính lại các thanh ghi kích thước mỗi khi đổi khổ giấy:

| Kích thước đóng cứng cũ (A4) | Biến kích thước động mới (v3.0) | Công thức tính theo `\paperwidth` ($W$) & `\paperheight` ($H$) | Giá trị ở A4 ($21\times 29.7$) | Giá trị ở B5 ($17.6\times 25.0$) |
| :--- | :--- | :--- | :---: | :---: |
| `1.2cm` (lề ngoài trái) | `\g__cornell_outer_left_dim` | Cố định theo khổ (`1.2cm` A4 / `1.0cm` B5) | `1.20cm` | `1.00cm` |
| `1.5cm` (lề ngoài phải) | `\g__cornell_outer_right_dim` | Cố định theo khổ (`1.5cm` A4 / `1.3cm` B5) | `1.50cm` | `1.30cm` |
| `4.4cm` (`marginparwidth`) | `\g__cornell_cue_width_dim` | $\approx 0.24 \times (W - \text{left} - \text{right})$ | `4.40cm` | `3.60cm` |
| `0.6cm` (`marginparsep`) | `\g__cornell_gutter_dim` | `0.6cm` (A4) / `0.5cm` (B5) | `0.60cm` | `0.50cm` |
| `6.2cm` (`geometry left`) | `\g__cornell_text_left_dim` | $\text{outer\_left} + \text{cue\_width} + \text{gutter}$ | `6.20cm` | `5.10cm` |
| `5.9cm` (vạch ngăn cột) | `\g__cornell_divider_x_dim` | $\text{outer\_left} + \text{cue\_width} + 0.5\times\text{gutter}$ | `5.90cm` | `4.85cm` |
| `19.5cm` (mép phải khung) | `\g__cornell_frame_right_dim` | $W - \text{outer\_right}$ | `19.50cm` | `16.30cm` |
| `18.3cm` (bề rộng toàn khung) | `\g__cornell_full_width_dim` | $W - \text{outer\_left} - \text{outer\_right}$ | `18.30cm` | `15.30cm` |
| `27.3cm` (vạch kẻ Header) | `\g__cornell_header_y_dim` | $H - 2.4\,\text{cm}$ (A4) / $H - 2.1\,\text{cm}$ (B5) | `27.30cm` | `22.90cm` |
| `4.8cm` (`geometry bottom`) | `\g__cornell_body_bottom_dim` | `4.8cm` (A4) / `4.2cm` (B5) | `4.80cm` | `4.20cm` |
| `22.5cm` (chiều cao lưới) | `\g__cornell_grid_height_dim` | $\text{header\_y} - \text{body\_bottom}$ (luôn làm tròn bội $5\,\text{mm}$) | `22.50cm` | `18.50cm` |

* [x] **4.1.3. Xóa bỏ `\hspace*{-5cm}` trong `\cn@wide`, `\cn@indexhead` và `\IndexRow` (`B10`, dòng 341, 360, 371):**
  * Thay `\hspace*{-5cm}` bằng khoảng lùi động `\hspace*{-\dim_eval:n { \g__cornell_cue_width_dim + \g__cornell_gutter_dim }}` và thay `18.3cm` bằng `\g__cornell_full_width_dim`.
  * Trong `\cn@indexhead` và `\CornellIndexRow`: Chuyển độ rộng cột `8.8cm` (tên chuyên đề) thành độ rộng co giãn `\dim_eval:n { \g__cornell_full_width_dim - 9.5cm }` để bảng mục lục tự động vừa khít trên cả A4, B5 và Letter.

### 4.2. Hỗ trợ Đảo lề Trang Chẵn/Lẻ cho Sách In Hai Mặt (`twoside=true`)
* [x] Khi `\g__cornell_twoside_bool` bật:
  * Truyền tùy chọn `twoside` cho `geometry` (bỏ `\reversemarginpar` cố định để cột Cue luôn nằm ở **lề ngoài** của trang sách mở đôi, tránh bị khuất vào gáy sách đóng keo).
  * Trong `\cn@bg@notes`: Kiểm tra `\int_if_odd:nTF { \c@page }` để gương hóa (mirror) tọa độ ngang của vạch ngăn cột `\g__cornell_divider_x_dim` và vị trí dải Edge Tabs sang mép ngoài tương ứng của trang chẵn/lẻ.

---

## 6. DANH MỤC KIỂM TRA NGHIỆM THU PHASE 2 (ACCEPTANCE CRITERIA)

Phase 2 được nghiệm thu khi toàn bộ các bài kiểm thử tự động dưới đây vượt qua 100%:

* [x] **AC-1 (Compilation Speed Benchmark — Lưới 100 trang):** Biên dịch tệp `tests/bench-100pages-dotgrid.tex` (100 trang ghi chép có lưới chấm `grid=dot` và 50 khung `\CornellGraphSketchPad`) giảm ít nhất **80% thời gian biên dịch** và giảm **70% dung lượng tệp PDF** so với bản v2.1.
  * XeLaTeX, 100 trang và 50 khung vẽ. Bản v2.1 (sau bản vá Bước 0 của plan-001) mất 149,06 giây và tạo PDF 8.540.605 byte. Bản tối ưu mất 4,99 giây (trung vị 3 lượt) và tạo PDF 246.772 byte. Thời gian giảm 96,66%, dung lượng giảm 97,11%.
* [x] **AC-2 (Zero Cue Overlap):** Biên dịch tệp `tests/test-cue-collision.tex` gọi liên tiếp `\CueTag{Cực trị}\CueQuestion{Điều kiện cần và đủ?}\CueFlashcard{Định lý Fermat}{f'(x_0)=0}` trên cùng một dòng văn bản: cả 3 khối ở cột trái tự động xếp tầng cách nhau đúng `3.5mm`, không có bất kỳ nét chữ hay khung viền nào đè lên nhau.
  * Đã kiểm tra qua hai lượt trên pdfLaTeX, XeLaTeX và LuaLaTeX. Khoảng cách hộp đạt 3,5 mm và thẻ sát cuối trang đi cùng đoạn văn sang trang mới.
* [x] **AC-3 (WCAG 2.2 AA & Monochrome Print Fidelity):**
  * Kiểm tra toán học độ chói tương đối của toàn bộ cặp màu chữ/nền trong cả hai theme `obsidian` và `classicbw` đều đạt $\ge 4.5 : 1$.
  * Khi biên dịch với `\usepackage[print=true]{cornellnote}`, trang bìa `obsidian`/`blueprint` và thanh Bento Header không còn mảng đen đặc, các hộp `FormulaCard`, `WatchOutBox`, `QuickTipBox` phân biệt rõ ràng bằng kiểu đường viền (liền / đôi / đứt).
  * Mẫu tests/test-print-theme.tex đạt trên pdfLaTeX, XeLaTeX và LuaLaTeX. Tương phản chữ thấp nhất đo trong PDF mẫu là 4,81:1 ở obsidian và 7,09:1 ở classicbw. Vùng đầu trang mẫu giảm khoảng 90% độ phủ tối tính từ ảnh raster PDF. Hai tùy chọn in cho kết quả raster giống nhau.
* [x] **AC-4 (Multi-Paper & Twoside Geometry):** Biên dịch cùng một tài liệu mẫu với `paper=a4`, `paper=b5`, và `paper=b5, twoside=true`: toàn bộ khung Header, cột Cue, vạch ngăn cột, khung Summary, bảng `CornellIndexTable` và trang `CornellCheatSheet` tự động co giãn vừa khít trang, **0 lỗi `Overfull \hbox`**.
  * Mẫu tests/test-paper-layout.tex đạt qua hai lượt trên pdfLaTeX, XeLaTeX và LuaLaTeX ở A4, B5, B5 hai mặt và Letter. Đã kiểm tra kích thước trang, vị trí khung, cột Cue, vạch ngăn và tab trong PDF. Bản demo đầy đủ cũng đạt trên XeLaTeX ở B5, B5 hai mặt và Letter.

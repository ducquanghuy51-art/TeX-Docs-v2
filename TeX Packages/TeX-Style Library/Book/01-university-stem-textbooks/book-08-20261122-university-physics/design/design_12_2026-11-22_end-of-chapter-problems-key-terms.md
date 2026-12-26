# ĐẶC TẢ KỸ THUẬT THIẾT KẾ (DESIGN SPECIFICATION)

**Tài liệu gốc:** `problem_page.pdf` (4 trang liên tiếp: Trang `28` \[Chẵn\], `29` \[Lẻ\], `30` \[Chẵn\], `31` \[Lẻ\] — Phần `Key Terms`, `Answers` và `PROBLEMS` cuối Chương 1) — *University Physics 1st edition*, Pearson Australia.

## 1. TỔNG QUAN PHONG CÁCH & CẢM QUAN THỊ GIÁC (Aesthetic & Vibe)

* **Trường phái thiết kế:** Trang hệ thống thuật ngữ, đáp án kiểm tra nhanh và ngân hàng bài tập cuối chương chuẩn sách giáo khoa khoa học – kỹ thuật đại học (Pearson Academic Problem Set Grid). Thiết kế kết hợp **bố cục bảng từ khóa 2 cột trên nền màu nhấn** ở nửa trên trang mở đầu (`28`), chuyển tiếp sang **lưới 3 cột bài tập mật độ cao (High-Density 3-Column Exercise Grid)** với các sơ đồ vectơ nhúng nội tuyến trong cột.

* **Tỷ lệ khung hình & Mật độ thông tin:** Khổ trang dọc tỷ lệ `~0.77:1` (`~210mm × 275mm`), dàn trải trên 4 trang (`28`–`31`). Mật độ thông tin rất cao (`~76%–82%` diện tích chứa văn bản đề bài, thuật ngữ, đáp án và sơ đồ vectơ; `~18%–24%` khoảng trắng).

* **3 Từ khóa cốt lõi định hình bản sắc:** *Mật độ cao – Phân mục chặt chẽ – Định vị nhanh*.

## 2. BỐ CỤC & HỆ THỐNG LƯỚI (Layout & Spatial Grid)

### A. Cấu trúc phân vùng theo chiều dọc (Vertical Zones)

1. **Running Header (Đầu trang chạy):** Chiếm `~4.0%` chiều cao trang ở mép trên cùng (`28 CHAPTER 1...` ở trang chẵn; `Exercises 29`, `Exercises 31` ở trang lẻ).

2. **Vùng Nội Dung Chính (Main Content Area):** Chiếm `~92.0%` chiều cao trang, chia thành 2 trạng thái bố cục:

   * *Nửa trên Trang `28` (Vùng tiền đề bài tập – \~`48%` chiều cao trang):* Chia thành **2 cột bằng nhau** (`~48.5%` mỗi cột, khe cột `3%`). Cột trái là hộp danh sách thuật ngữ `Key Terms` (chia làm 2 tiểu cột bên trong); cột phải chứa đáp án câu hỏi mở đầu chương (`Answer to Chapter Opening Question`) và đáp án các câu hỏi trắc nghiệm nhanh (`Answers to Test Your Understanding Questions`).

   * *Nửa dưới Trang `28` và toàn bộ Trang `29`, `30`, `31` (Vùng `PROBLEMS` – Exercises & Problems):* Sử dụng **Lưới 3 cột đều nhau (3-Column Equal Grid)** (`~31.2%` chiều rộng mỗi cột, 2 khe cột `Column Gutter ~3.2%`).

3. **Running Footer (Chân trang bản quyền):** Chiếm `~4.0%` chiều cao trang ở đáy mỗi trang.

### B. Căn lề & Trục gióng (Alignment)

* **Trục gióng cột:** Toàn bộ văn bản đề bài trong lưới 3 cột được căn đều hai bên (`Justified`) để tạo thành các khối chữ nhật sắc nét, thẳng mép dọc theo 6 đường biên cột.

* **Trục số bài tập:** Số hiệu bài tập (`1.1.`, `1.12.`, `1.60.`...) đặt ngay đầu dòng đầu tiên (không thụt lề hoặc treo nhẹ), in đậm làm điểm neo thị giác khi quét từ trên xuống dưới theo từng cột (từ cột 1 $\rightarrow$ cột 2 $\rightarrow$ cột 3).

* **Nhúng hình vẽ (Inline Column Figures):** Các hình vẽ (`Figure 1.33`, `1.34`, `1.35`, `1.36`, `1.37`, `1.38`) có chiều rộng bằng đúng `100%` chiều rộng của 1 cột đơn (`~54mm`), được chèn trực tiếp vào dòng chảy của cột tương ứng với bài tập tham chiếu.

### C. Khoảng cách chuẩn (Spacing Rhythm)

* **Lề ngoài trang (Margins):** Trên/Dưới `~36pt–40pt`; Trái/Phải `~36pt–40pt`.

* **Khe giữa 3 cột (Column Gutters):** `~14pt–16pt`.

* **Khoảng cách giữa các bài tập (Problem Item Gap):** `~4pt–5pt` theo chiều dọc.

* **Khoảng cách trước tiêu đề nhóm bài tập (`Section 1.3...`, `Problems`):** `~10pt–14pt` phía trên, `~4pt–6pt` phía dưới.

## 3. HỆ THỐNG MÀU SẮC NGỮ NGHĨA (Semantic Color Palette)

| Vai trò ngữ nghĩa | Tên gọi mô tả | Mã HEX ước lượng | Tỷ lệ diện tích (%) | Vị trí & Cách sử dụng | 
| ----- | ----- | ----- | ----- | ----- | 
| Màu nền chính (Background) | Trắng trang giấy chuẩn | `#FFFFFF` | \~`65%` | Nền toàn bộ vùng lưới 3 cột bài tập và vùng đáp án | 
| Màu nền hộp thuật ngữ (Surface Key Terms) | Vàng kem nhạt ấm (Warm Cream Tint) | `#FDF7D5` | \~`8%` | Nền hộp `Key Terms` ở góc trên bên trái trang `28` (đồng bộ tông màu với trang `SUMMARY`) | 
| Màu nền bản đồ minh họa (Surface Map) | Xanh lá mạ rất nhạt (Pale Sage Green) | `#D8E8D2` | \~`2%` | Nền thảm thực vật/địa hình trong sơ đồ tuyến đường `Figure 1.33` | 
| Màu chủ đạo (Primary) | Xanh Navy học thuật (Pearson Blue) | `#0F3D5E` | \~`4%` | Tiêu đề lớn `PROBLEMS`, tiêu đề nhóm `Exercises`, `Problems`, nhãn `Key Terms`, `Answer to Chapter Opening Question`, số hiệu hình `Figure 1.33`–`1.38` | 
| Màu nhấn 1 (Accent Vector Blue) | Xanh dương kỹ thuật (Cyan-Blue) | `#0077B6` | \~`2%` | Mũi tên tuyến đường di chuyển trong `Figure 1.33` và 4 vectơ $\vec{A}, \vec{B}, \vec{C}, \vec{D}$ trong `Figure 1.34` | 
| Màu nhấn 2 (Accent Vector Ochre) | Vàng nâu đồng (Ochre Gold) | `#B57C2A` | \~`1.5%` | Các cặp vectơ $\vec{A}, \vec{B}$ trong `Figure 1.35` và `Figure 1.37` | 
| Màu nhấn 3 (Accent Vector Crimson) | Đỏ thẫm / Hồng đậm (Crimson Magenta) | `#C81E5A` | \~`1.5%` | Các vectơ lực trong `Figure 1.36`, `Figure 1.38` và điểm đánh dấu `START` / `STOP` hình hoa thị (`#C81E78`) | 
| Màu chữ chính (Ink Primary) | Đen than chì | `#1A1A1A` | \~`14%` | Nội dung toàn bộ 75 bài tập (`1.1`–`1.75`), danh sách từ khóa, đáp án và nhãn tọa độ | 
| Màu chữ phụ / Tiêu đề mục (Ink Muted) | Xám đậm / Xanh xám | `#334155` | \~`1%` | Nhãn phân mục `Section 1.3 Standards and Units`..., Running Header và dòng bản quyền | 
| Màu đường kẻ / Viền (Stroke) | Xám bạc / Nâu nhạt | `#B8C2CC` | \~`1%` | Đường kẻ ngang dưới Running Header, đường kẻ phân tách `PROBLEMS` và hệ trục tọa độ $Oxy$ | 

## 4. HỆ THỐNG KIỂU CHỮ & PHÂN CẤP VĂN BẢN (Typography Hierarchy)

* **Phân loại kiểu chữ:** Kết hợp **Sans-serif hiện đại** (cho tiêu đề `PROBLEMS`, phân mục `Section`, số hiệu bài tập in đậm, hộp `Key Terms` và chú thích hình) với **Serif cổ điển & Font Toán học** (cho nội dung đề bài, đáp án và ký hiệu đại số/vectơ).

* **Thông số từng cấp độ (lấy chữ nội dung đề bài làm chuẩn `1.0x` = `~8.5pt–9.0pt`):**

  * **Cấp 1 – Tiêu đề khu vực bài tập (`PROBLEMS`):** Sans-serif `Black`/`Bold`, cỡ `~1.8x–2.0x` (`16pt–18pt`), `UPPERCASE`, `Tracking: +0.05em`, màu `#0F3D5E`.

  * **Cấp 2 – Phân nhóm cấp độ (`Exercises`, `Problems` – chữ thường lớn):** Sans-serif `Bold`, cỡ `~1.35x–1.45x` (`12pt–13pt`), `Title Case`, màu `#0F3D5E`.

  * **Cấp 3 – Tiêu đề hộp tiền đề (`Key Terms`, `Answer to Chapter Opening Question`, `Answers to Test Your Understanding Questions`):** Sans-serif `Bold`, cỡ `~1.15x–1.25x` (`10pt–11pt`), `Title Case`, màu `#0F3D5E`.

  * **Cấp 4 – Nhãn phân mục chương (`Section 1.3 Standards and Units`, `Section 1.4...`):** Sans-serif `Bold`, cỡ `~1.05x` (`9.2pt`), `Title Case`, màu `#1A1A1A` hoặc `#0F3D5E`, đóng vai trò mốc chia nhóm bài tập theo từng mục lý thuyết.

  * **Cấp 5 – Số hiệu bài tập (`1.1.`, `1.31.`, `1.68.`):** Sans-serif `Bold`, cỡ `1.0x` (`8.8pt`), đứng đầu đoạn đề bài.

  * **Cấp 6 – Nội dung đề bài tập & Đáp án (Body Problem Copy):** Serif `Regular`, cỡ `1.0x` (`8.5pt–9.0pt`), `Leading: 1.24`, căn đều hai bên (`Justified`). Ký hiệu câu hỏi con `(a)`, `(b)`, `(c)` dùng `Bold` hoặc `Regular` nội tuyến.

  * **Cấp 7 – Danh sách thuật ngữ (`Key Terms` list):** Sans-serif `Regular`, cỡ `~0.92x` (`8.0pt`), `Leading: 1.22`, căn trái, kết thúc mỗi mục bằng dấu phẩy và số trang (ví dụ: `accuracy, 8`).

  * **Cấp 8 – Chú thích hình vẽ (`Figure 1.33 Exercises 1.31 and 1.38.`):** Sans-serif, cỡ `~0.90x` (`7.8pt–8.0pt`), nhãn `Figure 1.33` in `Bold` màu `#0F3D5E`, phần liệt kê bài tập liên quan in `Regular`.

  * **Cấp 9 – Running Header & Chân trang (`28`, `Exercises 29`):** Số trang Sans-serif `Bold` cỡ `~1.15x` (`10pt`); tiêu đề chạy cỡ `~0.95x` (`8.2pt`); bản quyền chân trang cỡ `~0.75x` (`6.5pt`).

## 5. ĐẶC TẢ HÌNH HỌC, ĐƯỜNG NÉT & ĐỒ HỌA (Geometry, Strokes & Visual Elements)

* **Hình khối & Bo góc:**

  * Hộp `Key Terms`: Hình chữ nhật nền `#FDF7D5`, góc vuông `0px`, trải dài `~48.5%` chiều rộng vùng nội dung ở góc trên bên trái trang `28`.

  * Khung bản đồ `Figure 1.33`: Hình chữ nhật góc vuông `0px`, nền `#D8E8D2`, dải đường giao thông màu trắng `#FFFFFF` có viền xám mảnh `#94A3B8` (`0.4pt`), kèm các khối công trình màu vàng nâu `#E2B96F` và cụm tán cây xanh `#7CA678`.

* **Hệ thống đường kẻ (Rules & Borders):**

  * *Header Rule:* Đường kẻ ngang mảnh `0.5pt`, nét liền `solid`, màu `#94A3B8` chạy suốt chiều rộng trang bên dưới Running Header.

  * *Section Divider Rule:* Đường kẻ ngang đậm `1.2pt`, màu `#0F3D5E` đặt ngay phía trên tiêu đề `PROBLEMS` ở giữa trang `28` để tách biệt phần thuật ngữ/đáp án với phần bài tập.

  * *Hệ trục tọa độ & Cung góc trong sơ đồ vectơ (`Figures 1.34–1.38`):*

    * Trục $x, y$: Nét mảnh `0.5pt`, màu đen `#1A1A1A`, không mũi tên ở đầu trục (chỉ gắn nhãn chữ nghiêng $x, y$ ở đầu mút và $O$ tại gốc).

    * Đường tham chiếu góc ngang: Nét đứt `dashed` (`3pt dash, 2pt gap`, dày `0.5pt`).

    * Cung tròn chỉ góc (`30.0°`, `45°`, `53.0°`, `60.0°`, `70.0°`, `120°`): Nét cung tròn mảnh `0.5pt` có đầu mũi tên nhọn mở chỉ chiều đo góc.

    * Vectơ lực/độ dời: Thân mũi tên dày `1.6pt–2.0pt`, đầu mũi tên tam giác thuôn đặc (`filled stealth head`), sử dụng đơn sắc theo từng nhóm hình (`#0077B6`, `#B57C2A`, hoặc `#C81E5A`).

* **Biểu tượng đặc biệt (Micro-details):**

  * **Biểu tượng dấu hỏi `?`:** Ký tự `?` in đậm màu đỏ cam `#E03C1F` cỡ lớn (`~18pt`) đặt ở lề trái của khối `Answer to Chapter Opening Question`, tạo liên kết thị giác trực tiếp với dấu `?` ở trang mở đầu chương (`Trang 1`).

  * **Mốc `START` / `STOP` (`Figure 1.33`):** Biểu tượng ngôi sao 8 cánh/hoa thị nhỏ đường kính `~6pt` màu hồng đậm `#C81E78`.

  * **La bàn định hướng (`N-S-E-W` trong `Figure 1.33`):** Vòng tròn nhỏ đường kính `~8pt` giao bởi 2 đoạn thẳng vuông góc nét `0.6pt` với 4 chữ cái `N, S, E, W` cỡ `7pt`.

  * **Ghi chú hệ thống bài tập trực tuyến:** Dòng dẫn nghiêng `For instructor-assigned homework, go to www.pearson.com.au/masteringphysics (MP)` đặt ngay dưới tiêu đề `PROBLEMS`.

## 6. BẢN ĐỒ TÁI TẠO TỪNG THÀNH PHẦN (Component Blueprint)

1. **Khối Hộp Thuật Ngữ (`Key Terms Box` – Nửa trên trái Trang `28`):**

   * *Lớp 1 (Nền):* Khối chữ nhật màu `#FDF7D5`, chiều rộng `48.5%` vùng nội dung, đệm trong `10pt`.

   * *Lớp 2 (Tiêu đề):* Dòng chữ `Key Terms` (`Bold`, `10.5pt`, màu `#0F3D5E`) ở góc trên bên trái hộp.

   * *Lớp 3 (Lưới 2 tiểu cột từ khóa):* Chia không gian bên trong hộp thành 2 cột nhỏ bằng nhau (`~48%` mỗi cột), liệt kê 36 thuật ngữ theo thứ tự bảng chữ cái (`accuracy, 8` $\rightarrow$ `vector sum (resultant), 12`).

2. **Khối Đáp Án Mở Đầu & Trắc Nghiệm Nhanh (Nửa trên phải Trang `28`):**

   * *Phần trên (`Answer to Chapter Opening Question`):* Tiêu đề xanh Navy + biểu tượng `?` đỏ cam bên trái + đoạn giải thích 6 dòng căn đều hai bên.

   * *Phần dưới (`Answers to Test Your Understanding Questions`):* Tiêu đề xanh Navy + danh sách giải đáp chi tiết cho các mục `1.5` đến `1.10`, mã số mục in đậm.

3. **Khối Tiêu Đề `PROBLEMS` & Thanh Dẫn (`Problems Section Header` – Giữa Trang `28`):**

   * Kẻ đường ngang `1.2pt` màu `#0F3D5E` chạy hết chiều rộng trang.

   * Đặt chữ `PROBLEMS` (`17pt`, `Bold`, `UPPERCASE`, `#0F3D5E`) và dòng dẫn hướng `For instructor-assigned homework...` bên dưới.

4. **Khối Lưới Bài Tập 3 Cột (`3-Column Problem Grid` – Trang `28`–`31`):**

   * Chia chiều rộng trang thành 3 cột đều (`31.2%` mỗi cột).

   * *Mốc phân nhóm:* Đặt nhãn `Exercises` (Trang `28`) và `Problems` (Trang `31`, đầu cột 2) cùng các tiêu đề mục `Section 1.3...` đến `Section 1.10...` mỗi khi chuyển sang nhóm bài tập của mục lý thuyết mới.

   * *Đơn vị bài tập:* `[Số bài in đậm] + [Nội dung đề bài chữ Serif 8.8pt căn đều hai bên]`.

   * *Khối hình vẽ nhúng cột (`Inline Figure Block`):* Đặt ngay dưới bài tập liên quan (ví dụ `Figure 1.33` ngay dưới bài `1.31`), gồm `[Nhãn Figure X.XX Bold + danh sách bài tập áp dụng]` ở trên và `[Khung sơ đồ vectơ rộng 100% cột]` ở dưới.

5. **Khối Running Header & Footer (Đồng bộ 4 trang):**

   * *Trang chẵn (`28`, `30`):* `[Số trang Bold]` + `CHAPTER 1 Units, Physical Quantities and Vectors` ở góc trên bên trái; đường kẻ ngang `0.5pt` phía dưới.

   * *Trang lẻ (`29`, `31`):* `Exercises` + `[Số trang Bold]` ở góc trên bên phải; đường kẻ ngang `0.5pt` phía dưới.

   * *Chân trang:* Dòng bản quyền `Copyright © Pearson Australia...` cỡ `6.5pt` chạy ngang sát lề dưới.

## 7. DESIGN TOKENS TÓM TẮT (Sẵn sàng tái sử dụng)

```
design_tokens:
  layout:
    pages: 4
    page_numbers: [28, 29, 30, 31]
    aspect_ratio: "0.77:1"
    front_zone_columns: 2
    problem_zone_columns: 3
    problem_col_width: "31.2%"
    problem_col_gutter: "3.2%"
  spacing:
    margin_top_bottom: "38pt"
    margin_left_right: "38pt"
    problem_item_gap: "4.5pt"
    section_divider_gap_top: "12pt"
    key_terms_padding: "10pt"
  colors:
    bg_page: "#FFFFFF"
    bg_key_terms: "#FDF7D5"
    map_land_tint: "#D8E8D2"
    brand_primary: "#0F3D5E"
    brand_accent_red: "#E03C1F"
    vector_blue: "#0077B6"
    vector_ochre: "#B57C2A"
    vector_crimson: "#C81E5A"
    ink_body: "#1A1A1A"
    ink_muted: "#334155"
    stroke_rule: "#94A3B8"
  typography:
    font_sans: "Helvetica Neue, Frutiger, Arial, sans-serif"
    font_serif: "Minion Pro, Garamond, Times New Roman, serif"
    scale_problems_h1: "1.90x"
    scale_group_h2: "1.40x"
    scale_box_title: "1.20x"
    scale_section_label: "1.05x"
    scale_problem_body: "1.00x"
    scale_key_term_item: "0.92x"
    scale_figure_caption: "0.90x"
    scale_footer: "0.75x"
  radii:
    sharp: "0px"
  strokes:
    header_rule: "0.5pt"
    section_rule: "1.2pt"
    axis_line: "0.5pt"
    vector_arrow: "1.8pt"
    angle_dash: "3pt 2pt"

```
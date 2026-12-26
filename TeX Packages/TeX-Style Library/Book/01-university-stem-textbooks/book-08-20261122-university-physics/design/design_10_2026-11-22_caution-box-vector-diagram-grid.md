# ĐẶC TẢ KỸ THUẬT THIẾT KẾ (DESIGN SPECIFICATION)

**Tài liệu gốc:** `caution_box.pdf` (Trang 13 – Trang lẻ, Mục `1.7 Vectors and Vector Addition`, hộp `CAUTION` & các cụm sơ đồ `Figure 1.12`, `Figure 1.13`, `Figure 1.14`) — *University Physics 1st edition*, Pearson Australia.

## 1. TỔNG QUAN PHONG CÁCH & CẢM QUAN THỊ GIÁC (Aesthetic & Vibe)

* **Trường phái thiết kế:** Sách giáo khoa vật lý đại học chuẩn biên tập học thuật hiện đại (Pearson Editorial & Visual Pedagogy Grid), kết hợp **bố cục cột lề bất đối xứng** ở nửa trên (văn bản lý thuyết + hộp cảnh báo `CAUTION` ở cột chính; sơ đồ đối chiếu `Figure 1.12` ở cột lề ngoài) với **các băng sơ đồ đa khung (Multi-panel Vector Diagram Strips)** trải toàn chiều rộng trang (`Full-Width Span`) ở nửa dưới (`Figure 1.13` và `Figure 1.14`).

* **Tỷ lệ khung hình & Mật độ thông tin:** Khổ trang dọc tỷ lệ `~0.77:1` (`~210mm × 275mm`). Mật độ thông tin trung bình – cao (`~66%–70%` diện tích chứa văn bản, hộp cảnh báo và sơ đồ vectơ; `~30%–34%` khoảng trắng).

* **3 Từ khóa cốt lõi định hình bản sắc:** *Trực quan từng bước – Phân tách cảnh báo – Hệ thống hóa vectơ*.

## 2. BỐ CỤC & HỆ THỐNG LƯỚI (Layout & Spatial Grid)

Trang `13` (trang lẻ) áp dụng mô hình **Lưới lai (Hybrid Layout: Asymmetric 2-Column Top + Full-Width Diagram Bands Bottom)**:

* **Phân vùng theo chiều dọc (Vertical Zones):**

  1. **Running Header (Đầu trang chạy):** Chiếm `~4.0%` chiều cao trang (`1.7 Vectors and Vector Addition 13` căn phải).

  2. **Vùng Trên – Lưới 2 Cột Bất Đối Xứng (Top Asymmetric Zone):** Chiếm `~44%` chiều cao trang:

     * *Cột Nội Dung Chính (Bên trái – `~65.5%` rộng):* Chứa đoạn văn dẫn nhập, khối cảnh báo `CAUTION Magnitudes in vector addition` và phần lý thuyết cộng/trừ nhiều vectơ kèm phương trình `(1.4)`.

     * *Khe cột (Gutter):* `~3.5%` (`~16pt`).

     * *Cột Lề Ngoài (Bên phải – `~31.0%` rộng):* Chứa cụm sơ đồ đối chiếu dọc `Figure 1.12 (a), (b)`.

  3. **Vùng Giữa – Băng Sơ Đồ Đa Khung Ngang (`Figure 1.13` Band):** Chiếm `~25%` chiều cao trang, trải rộng `100%` chiều rộng vùng nội dung (`Main + Margin columns`), gồm 5 khung con `(a)`, `(b)`, `(c)`, `(d)`, `(e)` xếp thành 1 hàng ngang.

  4. **Vùng Dưới – Băng Sơ Đồ Phép Trừ Vectơ (`Figure 1.14` Band):** Chiếm `~23%` chiều cao trang, trải rộng `100%` chiều rộng vùng nội dung, chia làm 2 vế so sánh trực quan bằng sơ đồ.

  5. **Running Footer (Chân trang bản quyền):** Chiếm `~4.0%` chiều cao trang ở đáy trang.

* **Khoảng cách chuẩn (Spacing Rhythm):**

  * Lề ngoài trang (Margins): Trên/Dưới `~38pt`; Trái (lề gáy) `~36pt`; Phải (lề ngoài) `~38pt`.

  * Khoảng đệm xung quanh hộp `CAUTION`: `~10pt–12pt` trên/dưới; khoảng đệm bên trong hộp: `~8pt` trên/dưới, `~10pt` trái/phải.

  * Khoảng cách giữa các băng sơ đồ lớn (`Figure 1.13` và `Figure 1.14`): `~14pt–16pt`.

## 3. HỆ THỐNG MÀU SẮC NGỮ NGHĨA (Semantic Color Palette)

| Vai trò ngữ nghĩa | Tên gọi mô tả | Mã HEX ước lượng | Tỷ lệ diện tích (%) | Vị trí & Cách sử dụng | 
| ----- | ----- | ----- | ----- | ----- | 
| Màu nền chính (Background) | Trắng trang giấy chuẩn | `#FFFFFF` | \~`66%` | Nền toàn bộ trang sách và nền các sơ đồ vectơ | 
| Màu nền hộp cảnh báo (Surface Caution) | Hồng phấn / Đỏ cam rất nhạt (Pale Coral Tint) | `#FDF2F0` | \~`7%` | Nền nhẹ bên trong khối `CAUTION` (hoặc nền trắng kẹp giữa 2 đường viền nhấn) | 
| Màu nền nhãn con (Surface Sub-panel) | Xanh ngọc băng nhạt / Vàng kem rất nhạt | `#F4F7F9` | \~`3%` | Vùng đệm phân tách các tiểu khung `(a)`–`(e)` trong `Figure 1.13` và 2 phương pháp trong `Figure 1.14` | 
| Màu chủ đạo (Primary) | Xanh Navy học thuật (Pearson Blue) | `#0F3D5E` | \~`3%` | Số hiệu hình `1.12`, `1.13`, `1.14` in đậm và các điểm neo tiêu đề | 
| Màu nhấn 1 (Accent Caution Red) | Đỏ cam Pearson (Vermilion) | `#E03C1F` | \~`2.5%` | Nhãn `CAUTION` in hoa đậm, đường viền trên/dưới khối `CAUTION` và các vectơ kết quả $\vec{C}, \vec{R}, \vec{A}-\vec{B}$ | 
| Màu nhấn 2 (Accent Vector Ochre) | Vàng nâu đồng (Ochre Gold) | `#B57C2A` | \~`2%` | Các vectơ thành phần ban đầu $\vec{A}, \vec{B}, \vec{C}$ trong `Figure 1.12`, `1.13`, `1.14` | 
| Màu nhấn 3 (Accent Vector Blue) | Xanh dương kỹ thuật (Cyan-Blue) | `#0077B6` | \~`1.5%` | Các vectơ tổng trung gian $\vec{D}, \vec{E}$ trong `Figure 1.13(b), (c)` và vectơ đối $-\vec{B}$ trong `Figure 1.14` | 
| Màu chữ chính (Ink Primary) | Đen than chì | `#1A1A1A` | \~`13%` | Văn bản lý thuyết chính, nội dung hộp `CAUTION`, chú thích hình và nhãn vectơ | 
| Màu đường kẻ / Viền (Stroke) | Xám bạc nhạt | `#B8C2CC` | \~`2%` | Đường kẻ ngang Running Header, đường kẻ phân tách khung con trong sơ đồ và dấu `=`, `+` | 

## 4. HỆ THỐNG KIỂU CHỮ & PHÂN CẤP VĂN BẢN (Typography Hierarchy)

* **Phân loại kiểu chữ:** Kết hợp **Serif cổ điển & Font Toán học** (cho đoạn văn lý thuyết, công thức phương trình `(1.4)` và ký hiệu vectơ $\vec{A}, \vec{B}, \vec{C}, \vec{R}$) với **Sans-serif hiện đại** (cho nhãn `CAUTION`, tiêu đề cảnh báo, chú thích hình, nhãn khung con `(a)`–`(e)` và Running Header).

* **Thông số từng cấp độ (lấy chữ nội dung chính làm chuẩn `1.0x` = `~10pt`):**

  * **Cấp 1 – Nhãn cảnh báo (`CAUTION`):** Sans-serif `Black`/`Bold`, cỡ `~0.95x` (`9.5pt`), `UPPERCASE`, `Tracking: +0.06em`, màu đỏ cam `#E03C1F`.

  * **Cấp 2 – Tiêu đề hộp cảnh báo (`Magnitudes in vector addition`):** Sans-serif `Bold`, cỡ `~0.95x` (`9.5pt`), `Sentence case`, đặt ngay cùng hàng sau chữ `CAUTION` (cách `~6pt`), màu `#1A1A1A`.

  * **Cấp 3 – Văn bản lý thuyết chính (Main Body Copy):** Serif `Regular`, cỡ `1.0x` (`10pt`), `Leading: 1.35`, căn đều hai bên (`Justified`), màu `#1A1A1A`.

  * **Cấp 4 – Nội dung bên trong hộp `CAUTION`:** Sans-serif `Regular` (hoặc Serif `Regular` cỡ nhỏ hơn), cỡ `~0.90x–0.92x` (`9.0pt–9.2pt`), `Leading: 1.28`, căn đều hai bên (`Justified`).

  * **Cấp 5 – Phương trình hiển thị (`Display Equation (1.4)`):** Font Toán học Serif, cỡ `1.0x` (`10pt`), thụt lề trái `~24pt`, số hiệu phương trình `(1.4)` căn sát mép phải cột nội dung chính.

  * **Cấp 6 – Chú thích hình tổng (`1.12 ...`, `1.13 ...`, `1.14 ...`):** Sans-serif, cỡ `~0.85x` (`8.5pt`), `Leading: 1.25`, căn trái. Số hình (`1.12`, `1.13`, `1.14`) in `Bold` màu `#0F3D5E`, nhãn phần `(a)`, `(b)` in `Bold` màu `#1A1A1A`, phần mô tả `Regular`.

  * **Cấp 7 – Nhãn hướng dẫn trong sơ đồ (`(a) To find the sum of...`, `Subtracting B from A...`):** Sans-serif `Regular`, cỡ `~0.80x` (`8.0pt`), `Leading: 1.2`, căn trái phía trên hoặc phía dưới cụm vectơ.

  * **Cấp 8 – Running Header & Số trang (`1.7 Vectors and Vector Addition 13`):** Số trang `13` dùng Sans-serif `Bold` cỡ `~1.05x` (`10.5pt`); tên mục dùng Sans-serif `Regular` cỡ `~0.82x` (`8.2pt`).

## 5. ĐẶC TẢ HÌNH HỌC, ĐƯỜNG NÉT & ĐỒ HỌA (Geometry, Strokes & Visual Elements)

* **Hình khối & Cấu trúc khung:**

  * **Khối `CAUTION`:** Hình chữ nhật góc vuông `0px`, chiều rộng bằng `100%` cột nội dung chính (`~110mm`), được giới hạn trên và dưới bởi **2 đường kẻ ngang đậm nhấn** (`1.5pt`, màu đỏ cam `#E03C1F`), nền phủ tint nhạt `#FDF2F0`.

  * **Băng sơ đồ `Figure 1.13` (5 cột con):** Hình chữ nhật rộng `100%` trang, chia làm 5 ô ngang liền kề nhau theo tỷ lệ đều (`~20%` chiều rộng mỗi ô), ngăn cách bằng các đường kẻ dọc mảnh (`0.5pt`, màu `#CBD5E1`).

  * **Băng sơ đồ `Figure 1.14` (2 vùng so sánh):** Hình chữ nhật rộng `100%` trang, chia làm 2 nửa trái/phải (`~48%` và `~52%`), ngăn cách bởi 1 đường kẻ dọc mảnh ở giữa; nửa bên trái lại chia thành 2 hàng ngang giải thích phép biến đổi $\vec{A} - \vec{B} = \vec{A} + (-\vec{B})$.

* **Hệ thống mũi tên vectơ (Vector Arrow Specification):**

  * *Vectơ thành phần cơ sở (*$\vec{A}, \vec{B}, \vec{C}$*):* Thân nét dày `1.8pt`, màu vàng nâu `#B57C2A`, đầu mũi tên tam giác thuôn đặc (`filled stealth head`).

  * *Vectơ tổng trung gian (*$\vec{D}, \vec{E}$*) & Vectơ đối (*$-\vec{B}$*):* Thân nét dày `1.8pt`, màu xanh dương `#0077B6`.

  * *Vectơ kết quả cuối cùng (*$\vec{C} = \vec{A} + \vec{B}$*,* $\vec{R}$*,* $\vec{A} - \vec{B}$*):* Thân nét dày `2.0pt–2.2pt`, màu đỏ cam `#E03C1F` để tạo độ tương phản cao nhất giúp mắt nhận diện ngay kết quả phép toán.

  * *Đường gióng hỗ trợ (trong `Figure 1.13` & `1.14`):* Khi xếp nối đuôi (`head-to-tail`), điểm gốc nối tiếp chạm chính xác vào đỉnh mũi tên trước đó với khoảng hở `0pt`.

* **Hiệu ứng chiều sâu:** Hoàn toàn phẳng (`flat` `100%`), không đổ bóng (`no drop shadow`).

## 6. BẢN ĐỒ TÁI TẠO TỪNG THÀNH PHẦN (Component Blueprint)

1. **Khối Cảnh Báo `CAUTION` (`Inline Caution Callout`):**

   * *Lớp 1 (Nền):* Đổ nền `#FDF2F0` rộng `100%` cột nội dung chính.

   * *Lớp 2 (Viền trên/dưới):* Vẽ 2 đường ngang song song độ dày `1.5pt` màu `#E03C1F` ở cạnh trên và cạnh dưới hộp (không vẽ viền trái/phải).

   * *Lớp 3 (Văn bản):* Đệm trong `8pt 10pt`; mở đầu bằng `CAUTION` (`Bold`, `UPPERCASE`, `#E03C1F`) + `Magnitudes in vector addition` (`Bold`, `#1A1A1A`) + đoạn văn giải thích 8 dòng căn đều hai bên.

2. **Khối Sơ Đồ Cột Lề `Figure 1.12` (Bên phải nửa trên trang):**

   * *Lớp 1 (Chú thích trên cùng):* Chữ Sans-serif `8.5pt` giải thích trường hợp 2 vectơ cùng phương cùng chiều `(a)` và ngược chiều `(b)`.

   * *Lớp 2 (Khung `(a) The sum of two parallel vectors`):* Vẽ vectơ $\vec{A}$ và $\vec{B}$ màu `#B57C2A` nằm ngang nối tiếp nhau từ trái sang phải; ngay phía dưới vẽ vectơ tổng $\vec{C} = \vec{A} + \vec{B}$ màu `#E03C1F` có chiều dài bằng đúng tổng độ dài $\vec{A} + \vec{B}$.

   * *Lớp 3 (Khung `(b) The sum of two antiparallel vectors`):* Vẽ vectơ $\vec{A}$ hướng sang phải, vectơ $\vec{B}$ ngắn hơn hướng sang trái; ngay phía dưới vẽ vectơ tổng $\vec{C} = \vec{A} + \vec{B}$ màu `#E03C1F` có chiều dài bằng hiệu độ dài $A - B$.

3. **Băng Sơ Đồ 5 Bước `Figure 1.13` (Trải rộng 100% giữa trang):**

   * *Hàng tiêu đề băng:* `1.13 Several constructions for finding the vector sum` $\vec{A} + \vec{B} + \vec{C}$ căn trái suốt chiều rộng trang.

   * *Lưới 5 cột ngang bên dưới (ngăn cách bởi 4 đường kẻ dọc `0.5pt`):*

     * **Ô `(a)`:** Vẽ 3 vectơ rời rạc $\vec{A}, \vec{B}, \vec{C}$ (màu `#B57C2A`) kèm nhãn text bên trên.

     * **Ô `(b)`:** Vẽ $\vec{A} + \vec{B} = \vec{D}$ (màu `#0077B6`), sau đó cộng tiếp $\vec{C}$ để ra $\vec{R}$ (màu `#E03C1F`).

     * **Ô `(c)`:** Vẽ $\vec{B} + \vec{C} = \vec{E}$ (màu `#0077B6`), sau đó cộng với $\vec{A}$ để ra $\vec{R}$ (màu `#E03C1F`).

     * **Ô `(d)`:** Vẽ đa giác cộng nối tiếp $\vec{A} \rightarrow \vec{B} \rightarrow \vec{C}$ và vectơ tổng $\vec{R}$ nối từ gốc $\vec{A}$ đến ngọn $\vec{C}$.

     * **Ô `(e)`:** Đổi thứ tự cộng $\vec{C} \rightarrow \vec{A} \rightarrow \vec{B}$ cho thấy vectơ $\vec{R}$ không đổi (tính chất kết hợp).

4. **Băng Sơ Đồ Phép Trừ Vectơ `Figure 1.14` (Trải rộng 100% cuối trang):**

   * *Hàng tiêu đề băng:* `1.14 To construct the vector difference` $\vec{A} - \vec{B}$...

   * *Nửa trái (Phương pháp 1 – Cộng vectơ đối):*

     * *Hàng trên:* Biểu diễn trực quan phép đổi chiều vectơ: `[Vectơ A] - [Vectơ B] = [Vectơ A] + [Vectơ -B màu xanh #0077B6]`.

     * *Hàng dưới:* Ghép nối đuôi $\vec{A} + (-\vec{B})$ để thu được vectơ hiệu $\vec{A} - \vec{B}$ màu đỏ cam `#E03C1F`, kèm 3 dòng chú thích bên dưới.

   * *Nửa phải (Phương pháp 2 – Ghép chung gốc/ngọn):*

     * Vẽ tam giác vectơ đặt $\vec{A}$ và $\vec{B}$ chung gốc (hoặc chung ngọn), vectơ $\vec{A} - \vec{B}$ màu `#E03C1F` khép kín cạnh còn lại của tam giác, kèm 3 dòng chú thích giải thích quy tắc hướng mũi tên.

## 7. DESIGN TOKENS TÓM TẮT (Sẵn sàng tái sử dụng)

```
design_tokens:
  layout:
    aspect_ratio: "0.77:1"
    top_main_col_width: "65.5%"
    top_margin_col_width: "31.0%"
    top_gutter: "3.5%"
    bottom_diagram_bands_width: "100%"
    fig_1_13_columns: 5
    fig_1_14_columns: 2
  spacing:
    margin_top_bottom: "38pt"
    margin_inner: "36pt"
    margin_outer: "38pt"
    caution_margin_vertical: "11pt"
    caution_padding: "8pt 10pt"
    diagram_band_gap: "15pt"
  colors:
    bg_page: "#FFFFFF"
    caution_bg_tint: "#FDF2F0"
    diagram_panel_tint: "#F4F7F9"
    brand_primary: "#0F3D5E"
    brand_accent_red: "#E03C1F"
    vector_base_ochre: "#B57C2A"
    vector_aux_blue: "#0077B6"
    vector_result_red: "#E03C1F"
    ink_body: "#1A1A1A"
    stroke_divider: "#B8C2CC"
  typography:
    font_serif: "Minion Pro, Garamond, Times New Roman, serif"
    font_sans: "Helvetica Neue, Frutiger, Arial, sans-serif"
    scale_body: "1.00x"
    scale_caution_label: "0.95x"
    scale_caution_body: "0.91x"
    scale_figure_caption: "0.85x"
    scale_panel_note: "0.80x"
  radii:
    sharp: "0px"
  strokes:
    caution_top_bottom_rule: "1.5pt"
    diagram_grid_divider: "0.5pt"
    vector_base_stroke: "1.8pt"
    vector_result_stroke: "2.1pt"
    style: "solid"


```
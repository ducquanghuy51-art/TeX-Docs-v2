# ĐẶC TẢ KỸ THUẬT THIẾT KẾ (DESIGN SPECIFICATION)

**Tài liệu gốc:** `example_box.pdf` (Trang 7 – Trang lẻ, Mục `1.4 Unit Consistency and Conversions`, hộp `CAUTION`, hộp `Problem-Solving Strategy 1.2`, `Example 1.1` và `Example 1.2`) — *University Physics 1st edition*, Pearson Australia.

## 1. TỔNG QUAN PHONG CÁCH & CẢM QUAN THỊ GIÁC (Aesthetic & Vibe)

* **Trường phái thiết kế:** Sách giáo khoa vật lý đại học chuẩn biên tập sư phạm hiện đại (Pearson Academic Pedagogy Grid), nổi bật với **cấu trúc hộp sư phạm đa tầng (Nested & Multi-column Pedagogical Boxes)**: kết hợp lưới cột bất đối xứng truyền thống ở phần trên với hệ thống **hộp ví dụ giải mẫu toàn chiều rộng (Full-Width Worked Example Containers)** được chia đôi 2 cột nội tuyến ở nửa dưới.

* **Tỷ lệ khung hình & Mật độ thông tin:** Khổ trang dọc tỷ lệ `~0.77:1` (`~210mm × 275mm`). Mật độ thông tin cao (`~72%–76%` diện tích chứa nội dung lý thuyết, hộp chiến lược, ví dụ giải chi tiết và công thức triệt tiêu đơn vị; `~24%–28%` khoảng trắng).

* **3 Từ khóa cốt lõi định hình bản sắc:** *Sư phạm từng bước – Phân vùng mạch lạc – Trực quan hóa đại số*.

## 2. BỐ CỤC & HỆ THỐNG LƯỚI (Layout & Spatial Grid)

Trang `7` (trang lẻ) vận dụng mô hình **Lưới lai 2 tầng (Two-Tier Hybrid Grid)**:

* **Phân vùng theo chiều dọc (Vertical Zones):**

  1. **Running Header (Đầu trang chạy):** Chiếm `~4.0%` chiều cao trang (`1.4 Unit Consistency and Conversions 7` căn phải).

  2. **Vùng Trên – Lưới Cột Chính & Cột Lề (Top Asymmetric Zone):** Chiếm `~24%` chiều cao trang, gồm đoạn văn dẫn nhập và khối cảnh báo `CAUTION Always use units in calculations` nằm gọn trong cột nội dung chính bên trái (`~65.5%` chiều rộng), để trống cột lề ngoài bên phải (`~31.0%`) tạo khoảng thở thị giác.

  3. **Vùng Giữa – Hộp Chiến Lược Toàn Chiều Rộng (`Problem-Solving Strategy 1.2`):** Chiếm `~31%` chiều cao trang, mở rộng `100%` chiều rộng vùng nội dung (`Main + Margin columns`), bên trong chia thành **2 cột văn bản bằng nhau** (`~48.5%` mỗi cột, khe cột `3.0%`).

  4. **Vùng Dưới – Chuỗi Ví Dụ Giải Mẫu (`Example 1.1` & `Example 1.2`):** Chiếm `~37%` chiều cao trang, mở rộng `100%` chiều rộng vùng nội dung, chia làm **2 cột bằng nhau** (`~48.5%` mỗi cột) để dòng chảy lời giải từ cột trái tiếp nối tự nhiên sang cột phải, kết thúc bằng nhãn chuyển trang `Continued` ở góc dưới bên phải.

  5. **Running Footer (Chân trang bản quyền):** Chiếm `~4.0%` chiều cao trang ở đáy trang.

* **Khoảng cách chuẩn (Spacing Rhythm):**

  * Lề trang (Margins): Trên/Dưới `~38pt`; Lề gáy (Trái) `~36pt`; Lề ngoài (Phải) `~38pt`.

  * Khoảng cách giữa các khối sư phạm lớn (`CAUTION` $\rightarrow$ `Problem-Solving Strategy` $\rightarrow$ `Example 1.1` $\rightarrow$ `Example 1.2`): `~12pt–14pt`.

  * Khoảng đệm bên trong các hộp (`Box Padding`): `~10pt` trên/dưới, `~12pt` trái/phải.

## 3. HỆ THỐNG MÀU SẮC NGỮ NGHĨA (Semantic Color Palette)

| Vai trò ngữ nghĩa | Tên gọi mô tả | Mã HEX ước lượng | Tỷ lệ diện tích (%) | Vị trí & Cách sử dụng | 
| ----- | ----- | ----- | ----- | ----- | 
| Màu nền chính (Background) | Trắng trang giấy chuẩn | `#FFFFFF` | \~`58%` | Nền trang sách và nền bên trong khu vực `Example 1.1`, `Example 1.2` | 
| Màu nền hộp chiến lược (Surface Strategy) | Xanh ngọc băng nhạt (Pale Ice Cyan) | `#EBF5F8` | \~`18%` | Nền toàn bộ hộp 2 cột `Problem-Solving Strategy 1.2` | 
| Màu nền thanh tiêu đề hộp (Surface Header) | Xanh dương đậm (Deep Slate Blue) | `#1B5E80` | \~`2%` | Thanh tiêu đề trên cùng của hộp `Problem-Solving Strategy 1.2` và thanh/nhãn tiêu đề `Example 1.1`, `Example 1.2` | 
| Màu nền hộp cảnh báo (Surface Caution) | Hồng phấn rất nhạt (Pale Coral Tint) | `#FDF2F0` | \~`6%` | Vùng nền nhẹ kẹp giữa 2 đường viền của khối `CAUTION` | 
| Màu chủ đạo (Primary) | Xanh Navy học thuật (Pearson Blue) | `#0F3D5E` | \~`2.5%` | Nhãn `Example 1.1`, `Example 1.2`, nhãn `SOLUTION` và huy hiệu `(MP)` | 
| Màu nhấn (Accent Red-Orange) | Đỏ cam Pearson (Vermilion) | `#E03C1F` | \~`2%` | Nhãn `CAUTION`, đường viền trên/dưới khối `CAUTION`, các bước `IDENTIFY`, `SET UP`, `EXECUTE`, `EVALUATE`, dấu gạch chéo triệt tiêu đơn vị ($\cancel{\text{h}}$) và nhãn `Continued` | 
| Màu chữ chính (Ink Primary) | Đen than chì | `#1A1A1A` | \~`10.5%` | Văn bản lý thuyết, đề bài ví dụ, nội dung lời giải và phương trình đại số | 
| Màu đường kẻ / Viền (Stroke) | Xám bạc / Xanh nhạt | `#8FBED1` | \~`1%` | Viền hộp `Problem-Solving Strategy 1.2` (`#8FBED1`), đường kẻ phân tách `Example` (`#0F3D5E`) và đường kẻ Running Header (`#B8C2CC`) | 

## 4. HỆ THỐNG KIỂU CHỮ & PHÂN CẤP VĂN BẢN (Typography Hierarchy)

* **Phân loại kiểu chữ:** Kết hợp **Sans-serif hiện đại** (cho tiêu đề hộp `Problem-Solving Strategy`, `Example 1.1`, `SOLUTION`, các từ khóa bước giải `IDENTIFY`–`EVALUATE`, nhãn `CAUTION`, huy hiệu `(MP)` và `Continued`) với **Serif cổ điển & Font Toán học** (cho đoạn văn lý thuyết, đề bài, lời giải chi tiết và phương trình).

* **Thông số từng cấp độ (lấy chữ nội dung chính làm chuẩn `1.0x` = `~10pt`):**

  * **Cấp 1 – Thanh tiêu đề hộp chiến lược (`Problem-Solving Strategy 1.2 Unit Conversions`):** Sans-serif, cỡ `~0.95x` (`9.5pt`), mã `Problem-Solving Strategy 1.2` in `Bold` màu trắng `#FFFFFF`, tên chủ đề `Unit Conversions` in `Regular` màu trắng trên nền `#1B5E80`.

  * **Cấp 2 – Tiêu đề ví dụ (`Example 1.1 Converting speed units`, `Example 1.2 Converting volume units`):** Sans-serif, cỡ `~1.0x` (`10pt`), nhãn `Example 1.1` in `Bold` màu `#0F3D5E` (hoặc trắng trên dải nhãn), tên ví dụ in `Bold` màu `#1A1A1A`, đi kèm huy hiệu `(MP)` căn sát mép phải.

  * **Cấp 3 – Nhãn quy trình giải (`SOLUTION`, `IDENTIFY`, `SET UP`, `EXECUTE`, `EVALUATE`, `CAUTION`):** Sans-serif `Bold`, cỡ `~0.88x–0.92x` (`8.8pt–9.2pt`), kiểu `UPPERCASE`, `Tracking: +0.05em`. `SOLUTION` dùng màu `#0F3D5E`; các bước giải và `CAUTION` dùng màu đỏ cam `#E03C1F`.

  * **Cấp 4 – Văn bản lý thuyết & Đề bài ví dụ (Body & Example Prompt):** Serif `Regular`, cỡ `1.0x` (`10pt`) cho lý thuyết và `~0.95x` (`9.5pt`) cho đề bài ví dụ, `Leading: 1.32`, căn đều hai bên (`Justified`).

  * **Cấp 5 – Văn bản trong hộp Chiến lược & Lời giải (`Strategy & Solution Body`):** Serif `Regular`, cỡ `~0.92x` (`9.2pt`), `Leading: 1.28`, căn đều hai bên (`Justified`).

  * **Cấp 6 – Phương trình & Phép tính triệt tiêu đơn vị:** Font Toán học Serif, cỡ `~0.95x` (`9.5pt`), căn giữa hoặc thụt lề trong cột; các đơn vị giống nhau ở tử số và mẫu số được gạch chéo bằng nét mảnh màu đỏ cam `#E03C1F` (ví dụ: $\frac{\text{m}}{\cancel{\text{h}}} \cdot \frac{1\,\cancel{\text{h}}}{3600\text{ s}}$).

  * **Cấp 7 – Nhãn chuyển trang (`Continued`) & Running Header:** `Continued` dùng Sans-serif `Bold Italic` cỡ `~0.85x` (`8.5pt`), màu `#E03C1F`, căn sát góc dưới bên phải của `Example 1.2`; Running Header cỡ `~0.82x` (`8.2pt`), số trang `7` in `Bold` cỡ `~1.05x`.

## 5. ĐẶC TẢ HÌNH HỌC, ĐƯỜNG NÉT & ĐỒ HỌA (Geometry, Strokes & Visual Elements)

* **Hình khối & Cấu trúc khung:**

  * **Khối `CAUTION`:** Chiều rộng `65.5%` trang (cột nội dung chính), góc vuông `0px`, nền `#FDF2F0`, giới hạn trên/dưới bằng 2 đường kẻ ngang `1.5pt` màu `#E03C1F`.

  * **Hộp `Problem-Solving Strategy 1.2`:** Chiều rộng `100%` vùng nội dung trang (`~174mm`), góc vuông `0px`, nền `#EBF5F8`, viền bao quanh 4 cạnh dày `0.75pt` màu `#8FBED1`, đỉnh hộp có dải thanh tiêu đề đặc cao `~20pt` màu `#1B5E80`.

  * **Khối `Example 1.1` & `Example 1.2`:** Không đóng khung kín 4 cạnh; sử dụng **đường kẻ ngang phân cách tiêu đề (`Top Rule`)** dày `1.2pt` màu `#0F3D5E` (hoặc thanh tiêu đề nhạt) kéo dài suốt `100%` chiều rộng vùng nội dung (`~174mm`) để mở đầu mỗi ví dụ, và một đường kẻ ngang kết thúc tương tự sau khi ví dụ hoàn tất (ở trang kế tiếp).

* **Chi tiết vi mô (Micro-details):**

  * **Huy hiệu `(MP)` (MasteringPhysics Badge):** Nằm ở mép phải trên cùng của khối `Example 1.1` (cùng hàng với tiêu đề ví dụ), kiểu chữ Sans-serif `Bold` cỡ `8.5pt` đặt trong hình bầu dục/ngoặc tròn mảnh màu `#0F3D5E`, báo hiệu bài tập có hướng dẫn tương tác trực tuyến.

  * **Nét gạch triệt tiêu đơn vị (Unit Cancellation Slash):** Đường chéo góc `~45°–60°` độ dày `0.6pt` màu đỏ cam `#E03C1F` cắt ngang ký hiệu đơn vị (`h`, `min`) trong phép nhân phân số để trực quan hóa quy tắc đại số đơn vị.

  * **Hiệu ứng chiều sâu:** Hoàn toàn phẳng (`flat` `100%`), không đổ bóng (`no drop shadow`).

## 6. BẢN ĐỒ TÁI TẠO TỪNG THÀNH PHẦN (Component Blueprint)

1. **Khối Cảnh Báo `CAUTION` (Nửa trên bên trái – Rộng `65.5%`):**

   * *Cấu tạo:* Đường kẻ ngang `1.5pt` màu `#E03C1F` $\rightarrow$ nền `#FDF2F0` đệm `8pt 10pt` $\rightarrow$ nhãn `CAUTION` (`#E03C1F`, `Bold`, `UPPERCASE`) + `Always use units in calculations` (`#1A1A1A`, `Bold`) + đoạn giải thích 7 dòng $\rightarrow$ đường kẻ ngang `1.5pt` màu `#E03C1F`.

2. **Hộp Chiến Lược Giải Toán 2 Cột (`Problem-Solving Strategy 1.2` – Giữa trang, Rộng `100%`):**

   * *Lớp 1 (Khung ngoài):* Hình chữ nhật nền `#EBF5F8`, viền `0.75pt` màu `#8FBED1`, rộng `100%` vùng nội dung.

   * *Lớp 2 (Thanh tiêu đề):* Dải màu `#1B5E80` ở đỉnh hộp (`padding: 5pt 12pt`), chữ trắng: `Problem-Solving Strategy 1.2` (`Bold`) + `Unit Conversions` (`Regular`).

   * *Lớp 3 (Lưới 2 cột nội dung bên trong):* Đệm `10pt 12pt`, chia làm 2 cột bằng nhau (`48.5%` mỗi cột, khe cột `3.0%`):

     * *Cột trái:* Chứa mục `IDENTIFY the relevant concepts:` và phần mở đầu của `SET UP the problem and EXECUTE the solution:`.

     * *Cột phải:* Tiếp nối phương trình mẫu $3\text{ min} = (3\text{ min})\left(\frac{60\text{ s}}{1\text{ min}}\right) = 180\text{ s}$ và mục `EVALUATE your answer:`.

3. **Khối Ví Dụ Giải Mẫu 2 Cột (`Worked Example Container` – Nửa dưới trang, Rộng `100%`):**

   * *Bước 1 – Thanh mở đầu ví dụ:* Vẽ đường kẻ ngang `1.2pt` màu `#0F3D5E` suốt chiều rộng `100%`. Ngay bên dưới đặt tiêu đề `Example 1.1 Converting speed units` căn trái và huy hiệu `(MP)` căn sát mép phải.

   * *Bước 2 – Lưới 2 cột đề bài & lời giải (`48.5%` | `3.0%` | `48.5%`):*

     * *Cột trái:* Đoạn đề bài (`The official world land speed record...`) $\rightarrow$ nhãn `SOLUTION` (`Bold`, `UPPERCASE`, `#0F3D5E`) $\rightarrow$ bước `IDENTIFY AND SET UP:` (`Bold`, `UPPERCASE`, `#E03C1F`) $\rightarrow$ phần đầu của bước `EXECUTE:`.

     * *Cột phải:* Tiếp nối phép tính quy đổi có gạch chéo đơn vị $1228.0\text{ km/h} = \dots = 341.11\text{ m/s}$ $\rightarrow$ bước `EVALUATE:` giải thích tính hợp lý của kết quả.

   * *Bước 3 – Chuyển tiếp sang ví dụ kế tiếp (`Example 1.2`):* Vẽ đường kẻ ngang phân cách `1.2pt` màu `#0F3D5E` ngay dưới `Example 1.1` ở cột phải để mở đầu `Example 1.2 Converting volume units`; do chạm đáy trang, đặt nhãn `Continued` màu `#E03C1F` ở góc dưới bên phải trước phần chân trang bản quyền.

## 7. DESIGN TOKENS TÓM TẮT (Sẵn sàng tái sử dụng)

```
design_tokens:
  layout:
    aspect_ratio: "0.77:1"
    top_main_col_width: "65.5%"
    top_margin_col_width: "31.0%"
    full_span_box_width: "100%"
    inner_box_columns: 2
    inner_col_width: "48.5%"
    inner_col_gutter: "3.0%"
  spacing:
    margin_top_bottom: "38pt"
    margin_inner: "36pt"
    margin_outer: "38pt"
    box_gap_vertical: "13pt"
    box_padding: "10pt 12pt"
  colors:
    bg_page: "#FFFFFF"
    box_strategy_bg: "#EBF5F8"
    box_strategy_header: "#1B5E80"
    box_strategy_border: "#8FBED1"
    caution_bg_tint: "#FDF2F0"
    brand_primary: "#0F3D5E"
    brand_accent_red: "#E03C1F"
    ink_body: "#1A1A1A"
    ink_muted: "#475569"
    stroke_header_rule: "#B8C2CC"
  typography:
    font_serif: "Minion Pro, Garamond, Times New Roman, serif"
    font_sans: "Helvetica Neue, Frutiger, Arial, sans-serif"
    scale_example_title: "1.00x"
    scale_strategy_header: "0.95x"
    scale_body: "1.00x"
    scale_example_body: "0.94x"
    scale_step_label: "0.90x"
    scale_continued_tag: "0.85x"
  radii:
    sharp: "0px"
  strokes:
    header_rule: "0.5pt"
    strategy_border: "0.75pt"
    example_divider_rule: "1.2pt"
    caution_rule: "1.5pt"
    unit_cancel_slash: "0.6pt"
    style: "solid"

```
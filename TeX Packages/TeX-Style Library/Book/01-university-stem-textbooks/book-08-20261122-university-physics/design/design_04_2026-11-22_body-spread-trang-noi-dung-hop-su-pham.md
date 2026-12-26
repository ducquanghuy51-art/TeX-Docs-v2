# ĐẶC TẢ KỸ THUẬT THIẾT KẾ (DESIGN SPECIFICATION)

**Tài liệu gốc:** `section_page.pdf` (Trang 2 – Trang chẵn, Mục `1.1` & `1.2`) & `subsection_page.pdf` (Trang 3 – Trang lẻ, Mục `1.2` tiếp theo, hộp `Problem-Solving Strategy 1.1` & Hình minh họa `1.2`) — *University Physics 1st edition*, Pearson Australia.

## 1. TỔNG QUAN PHONG CÁCH & CẢM QUAN THỊ GIÁC (Aesthetic & Vibe)

* **Trường phái thiết kế:** Sách giáo khoa vật lý đại học chuẩn biên tập học thuật hiện đại (Pearson Editorial Grid), vận dụng triệt để **bố cục cột lề bất đối xứng (Asymmetric Margin-Column Grid)** để tách biệt dòng chảy lý thuyết với hệ thống hình ảnh, chú thích và hộp phương pháp giải toán.

* **Tỷ lệ khung hình & Mật độ thông tin:** Khổ trang dọc tỷ lệ `~0.77:1` (`~210mm × 275mm`). Mật độ thông tin trung bình – cao (`~68%–72%` diện tích chứa nội dung chữ, ảnh và sơ đồ vector; `~28%–32%` khoảng trắng thở ở lề ngoài và các khoảng đệm quanh hộp).

* **3 Từ khóa cốt lõi định hình bản sắc:** *Rõ ràng – Modular – Hỗ trợ thị giác*.

## 2. BỐ CỤC & HỆ THỐNG LƯỚI (Layout & Spatial Grid)

Thiết kế áp dụng **lưới phản chiếu trang đôi (Mirrored Asymmetric 2-Column Grid)** giữa trang chẵn (`section_page.pdf`) và trang lẻ (`subsection_page.pdf`):

* **Phân vùng theo chiều dọc (Vertical Zones):**

  1. **Running Header (Đầu trang chạy):** Chiếm `~4.5%` chiều cao trang ở mép trên cùng.

  2. **Main Content Area (Vùng nội dung 2 cột bất đối xứng):** Chiếm `~91.5%` chiều cao trang.

  3. **Running Footer (Chân trang bản quyền):** Chiếm `~4%` chiều cao trang ở mép dưới cùng.

* **Phân chia cột theo chiều ngang & Cơ chế phản chiếu (Horizontal Mirroring):**

  * **Trang Chẵn (`section_page.pdf` – Trang `2`):**

    * *Cột Lề Ngoài (Outer Margin Column – Bên trái):* Chiếm `~31%` chiều rộng vùng nội dung (`~52mm`), dùng để đặt cụm ảnh chụp `Figure 1.1 (a), (b)` xếp dọc và đoạn chú thích hình `1.1 Two research laboratories...`.

    * *Khe cột (Gutter):* Chiếm `~3.5%` (`~16pt`).

    * *Cột Nội Dung Chính (Main Text Column – Bên phải):* Chiếm `~65.5%` chiều rộng vùng nội dung (`~110mm`), chứa tiêu đề mục `1.1 The Nature of Physics`, hộp cảnh báo `CAUTION`, đoạn văn lý thuyết và tiêu đề mục `1.2 Solving Physics Problems`.

  * **Trang Lẻ (`subsection_page.pdf` – Trang `3`):**

    * *Cột Nội Dung Chính (Main Text Column – Bên trái):* Chiếm `~65.5%` chiều rộng vùng nội dung, chứa đoạn văn tiếp nối của mục `1.2`, hộp sư phạm `Problem-Solving Strategy 1.1` và tiểu mục `Idealised Models`.

    * *Khe cột (Gutter):* Chiếm `~3.5%` (`~16pt`).

    * *Cột Lề Ngoài (Outer Margin Column – Bên phải):* Chiếm `~31%` chiều rộng vùng nội dung, dùng để đặt cụm sơ đồ vector `Figure 1.2 (a), (b)` và chú thích hình `1.2 To simplify the analysis...`.

* **Khoảng cách chuẩn (Spacing Rhythm):**

  * Lề trên/dưới: `~42pt` (`14.8mm`); Lề ngoài (Outer): `~38pt`; Lề gáy (Inner): `~36pt`.

  * Khoảng cách trước tiêu đề mục lớn (`1.1`, `1.2`): `~18pt–22pt` phía trên, `~8pt` phía dưới.

  * Khoảng cách trước tiểu mục (`Idealised Models`): `~14pt` phía trên, `~5pt` phía dưới.

  * Khoảng cách bao quanh các hộp nội tuyến (`CAUTION`, `Problem-Solving Strategy`): `~12pt–14pt` trên/dưới; khoảng đệm trong hộp (`Padding`): `10pt–12pt`.

## 3. HỆ THỐNG MÀU SẮC NGỮ NGHĨA (Semantic Color Palette)

| Vai trò ngữ nghĩa | Tên gọi mô tả | Mã HEX ước lượng | Tỷ lệ diện tích (%) | Vị trí & Cách sử dụng | 
| ----- | ----- | ----- | ----- | ----- | 
| Màu nền chính (Background) | Trắng trang giấy chuẩn | `#FFFFFF` | \~`68%` | Toàn bộ nền trang sách và nền cột lề | 
| Màu nền hộp chiến lược (Surface Strategy) | Xanh ngọc băng rất nhạt (Pale Ice Cyan) | `#EBF5F8` | \~`7%` | Nền bên trong hộp `Problem-Solving Strategy 1.1` | 
| Màu nền dải tiêu đề hộp (Surface Header) | Xanh dương đậm (Deep Slate Blue) | `#1B5E80` | \~`1.5%` | Thanh tiêu đề trên cùng của hộp `Problem-Solving Strategy 1.1` | 
| Màu chủ đạo (Primary) | Xanh Navy học thuật (Pearson Blue) | `#0F3D5E` | \~`3%` | Mã số mục (`1.1`, `1.2`), tiêu đề mục lớn, nhãn số hình (`1.1`, `1.2`) và nhãn `CAUTION` | 
| Màu nhấn (Accent) | Đỏ cam Pearson (Vermilion) | `#E03C1F` | \~`1.5%` | Chữ viết tắt bước giải (`IDENTIFY`, `SET UP`, `EXECUTE`, `EVALUATE`), đường viền nhấn hộp `CAUTION` và vectơ lực/vận tốc trong sơ đồ | 
| Màu chữ chính (Ink Primary) | Đen than chì | `#1A1A1A` | \~`12%` | Văn bản chính (`Body copy`), nội dung bên trong hộp chiến lược và chú thích hình | 
| Màu chữ phụ / Running Header (Ink Muted) | Xám trung tính đậm | `#475569` | \~`1%` | Tiêu đề đầu trang chạy (`CHAPTER 1...`, `1.2 Solving Physics Problems`) và dòng bản quyền chân trang | 
| Màu đường kẻ / Viền (Stroke) | Xám bạc / Xanh nhạt | `#B8C2CC` | \~`1%` | Đường kẻ ngang Running Header, viền hộp `Problem-Solving Strategy` (`#8FBED1`) và đường chỉ dẫn sơ đồ | 

*(Ghi chú: \~`5%` diện tích còn lại thuộc về màu ảnh chụp thực tế trong `Figure 1.1` và mảng màu minh họa quả bóng cricket `#B91C1C` trong `Figure 1.2`).*

## 4. HỆ THỐNG KIỂU CHỮ & PHÂN CẤP VĂN BẢN (Typography Hierarchy)

* **Phân loại kiểu chữ:** Kết hợp **Serif cổ điển** (cho toàn bộ văn bản lý thuyết và nội dung hộp phương pháp) với **Sans-serif hiện đại** (cho hệ thống tiêu đề mục, Running Header, nhãn hộp, chú thích hình và nhãn trong sơ đồ kỹ thuật).

* **Thông số từng cấp độ (lấy chữ nội dung chính làm chuẩn `1.0x` = `~10pt`):**

  * **Cấp 1 – Tiêu đề mục chính (`1.1 The Nature of Physics`, `1.2 Solving Physics Problems`):** Sans-serif `Bold`, cỡ `~1.35x–1.45x` (`13.5pt–14.5pt`), `Title Case`, mã số `1.1` màu `#0F3D5E` cách tên mục `~8pt`.

  * **Cấp 2 – Tiểu mục trong bài (`Idealised Models`):** Sans-serif `Bold`, cỡ `~1.1x–1.15x` (`11pt–11.5pt`), `Title Case`, màu `#1A1A1A` hoặc `#0F3D5E`.

  * **Cấp 3 – Thanh tiêu đề hộp chiến lược (`Problem-Solving Strategy 1.1 Solving Physics Problems`):** Sans-serif `Bold`, cỡ `~0.95x–1.0x` (`9.5pt–10pt`), chữ trắng `#FFFFFF` (hoặc xanh đậm trên nền sáng tùy biến thể) trên nền thanh tiêu đề `#1B5E80`.

  * **Cấp 4 – Nhãn bước giải (`IDENTIFY`, `SET UP`, `EXECUTE`, `EVALUATE`) & Nhãn `CAUTION`:** Sans-serif `Bold`, cỡ `~0.9x` (`9pt`), kiểu `UPPERCASE`, màu đỏ cam `#E03C1F` (hoặc `#0F3D5E` cho `CAUTION`), đứng cùng dòng mở đầu đoạn.

  * **Cấp 5 – Văn bản nội dung chính (Body Copy):** Serif (*Minion Pro / Garamond*), cỡ `1.0x` (`10pt`), `Regular`, `Leading: 1.35`, căn đều hai bên (`Justified`), thụt đầu dòng đoạn mới `~14pt` (trừ đoạn đầu tiên ngay sau tiêu đề mục).

  * **Cấp 6 – Văn bản trong hộp `CAUTION` & `Problem-Solving Strategy`:** Serif `Regular` (hoặc Sans-serif `Regular` cho `CAUTION`), cỡ `~0.92x–0.95x` (`9.2pt–9.5pt`), `Leading: 1.3`, căn đều hai bên.

  * **Cấp 7 – Chú thích hình (`1.1 Two research laboratories...`, `1.2 To simplify the analysis...`):** Sans-serif, cỡ `~0.85x` (`8.5pt`), `Leading: 1.25`, căn trái (`Left-aligned`). Số hình `1.1`, `1.2` in `Bold` màu `#0F3D5E`, phần mô tả `Regular` màu `#1A1A1A`, nhãn phụ `(a)`, `(b)` in `Bold`.

  * **Cấp 8 – Running Header & Số trang (`2`, `3`):** Số trang dùng Sans-serif `Bold` cỡ `~1.05x` (`10.5pt`); tên chương/mục dùng Sans-serif `Regular` cỡ `~0.8x` (`8pt`), màu `#475569`.

## 5. ĐẶC TẢ HÌNH HỌC, ĐƯỜNG NÉT & ĐỒ HỌA (Geometry, Strokes & Visual Elements)

* **Hình khối & Bo góc:**

  * Khung hộp `Problem-Solving Strategy 1.1`: Hình chữ nhật góc vuông sắc nét (`border-radius: 0px`), viền mỏng `0.75pt` màu `#8FBED1`, kèm dải thanh tiêu đề đặc (`height: ~20pt`) màu `#1B5E80` ở cạnh trên.

  * Khối `CAUTION`: Không đóng khung kín 4 cạnh; sử dụng 2 đường kẻ ngang trên/dưới (`0.75pt`, màu `#0F3D5E` hoặc `#E03C1F`) để tách biệt đoạn cảnh báo khỏi văn bản thường.

  * Khung ảnh chụp (`Figure 1.1a, b`): Hình chữ nhật góc vuông (`0px`), tràn hết chiều rộng cột lề (`100%` column width), không viền.

* **Hệ thống đường kẻ (Rules & Borders):**

  * *Running Header Rule:* Đường kẻ ngang mảnh `0.5pt`, nét liền `solid`, màu `#B8C2CC`, kéo dài toàn bộ chiều rộng vùng nội dung bên dưới dòng chữ đầu trang.

  * *Đường dẫn chú thích sơ đồ (Leader Lines & Vectors trong `Figure 1.2`):*

    * Đường gióng chỉ chú thích: Nét mảnh `0.5pt`, màu đen `#1A1A1A`, không mũi tên, nối từ nhãn chữ tới bộ phận trên quả bóng.

    * Mũi tên vectơ vật lý (vận tốc, lực cản không khí, trọng lực): Nét trung bình `1.2pt–1.5pt`, đầu mũi tên tam giác nhọn đặc (`filled stealth arrow`), dùng màu phân biệt ngữ nghĩa (đỏ `#DC2626` cho lực, xanh dương `#2563EB` hoặc tím `#7C3AED` cho hướng chuyển động/trọng lực).

    * Vòng cung biểu diễn độ xoáy (Spin) & quỹ đạo: Nét đứt `dashed` (`3pt dash, 2pt gap`), độ dày `0.75pt`.

* **Biểu tượng & Hiệu ứng chiều sâu:**

  * Thiết kế phẳng (`flat` `100%`) cho toàn bộ khung hộp và sơ đồ minh họa; không đổ bóng (`no drop shadow`).

  * Kỹ thuật **chữ viết tắt nổi bật (`I SEE`)**: Trong đoạn dẫn nhập trước hộp chiến lược, các chữ cái đầu của **I**dentify, **S**et up, **E**xecute và **E**valuate được in đậm (`Bold`) để tạo điểm neo ghi nhớ trực quan.

## 6. BẢN ĐỒ TÁI TẠO TỪNG THÀNH PHẦN (Component Blueprint)

1. **Khối Running Header (Đầu trang chạy):**

   * *Trang chẵn (`section_page.pdf` – Trang `2`):* `[Số trang 2 Bold]` + khoảng cách `10pt` + `CHAPTER 1` (`Bold`) + `Units, Physical Quantities and Vectors` (`Regular`), căn trái. Đường kẻ ngang `0.5pt` chạy phía dưới.

   * *Trang lẻ (`subsection_page.pdf` – Trang `3`):* `1.2 Solving Physics Problems` (`Regular`) + khoảng cách `10pt` + `[Số trang 3 Bold]`, căn phải. Đường kẻ ngang `0.5pt` chạy phía dưới.

2. **Khối Cảnh Báo Nội Tuyến (`CAUTION Inline Callout` – Trang `2`):**

   * *Vị trí:* Nằm trong cột nội dung chính (`width: 100%` cột chính).

   * *Cấu tạo từ trên xuống:* Đường kẻ ngang `0.75pt` $\rightarrow$ khoảng đệm `6pt` $\rightarrow$ Nhãn `CAUTION` (`Bold`, `UPPERCASE`, màu `#0F3D5E`) + tiêu đề ngắn `The meaning of the word 'theory'` (`Bold`) + nội dung giải thích 5 dòng (`Regular`, cỡ `9.2pt`) $\rightarrow$ khoảng đệm `6pt` $\rightarrow$ Đường kẻ ngang `0.75pt`.

3. **Khối Hộp Phương Pháp Giải Toán (`Problem-Solving Strategy 1.1` – Trang `3`):**

   * *Lớp 1 (Nền & Viền):* Khung chữ nhật nền `#EBF5F8`, viền `0.75pt` màu `#8FBED1`, chiếm `100%` chiều rộng cột nội dung chính (`~110mm`).

   * *Lớp 2 (Thanh tiêu đề):* Dải băng màu `#1B5E80` ở đỉnh hộp (`padding: 5pt 10pt`), chữ trắng `Bold`: `Problem-Solving Strategy 1.1` + chữ trắng `Regular`: `Solving Physics Problems`.

   * *Lớp 3 (Nội dung 4 bước):* Vùng đệm `10pt`, gồm 4 đoạn văn tương ứng 4 giai đoạn; mỗi đoạn bắt đầu bằng nhãn in hoa đậm màu `#E03C1F` (`IDENTIFY`, `SET UP`, `EXECUTE`, `EVALUATE`) theo sau là cụm từ khóa in nghiêng/thường và hướng dẫn chi tiết bằng font Serif cỡ `9.3pt`.

4. **Khối Hình Ảnh & Chú Thích Cột Lề (`Margin Figure Stack`):**

   * *Biến thể A – Ảnh chụp đôi (`Figure 1.1` ở cột trái Trang `2`):*

     * Nhãn `(a)` đặt ở góc trên trái trên ảnh 1 (`Tháp nghiêng Pisa`, tỷ lệ khung `~1:1.15`).

     * Nhãn `(b)` đặt ở góc trên trái trên ảnh 2 (`Kính viễn vọng vô tuyến Parkes`, tỷ lệ khung `~1:1.05`).

     * Bên dưới ảnh `(b)` cách `6pt`: Chú thích `1.1 Two research laboratories...` gồm 10 dòng chữ Sans-serif `8.5pt` căn trái.

   * *Biến thể B – Sơ đồ so sánh mô hình (`Figure 1.2` ở cột phải Trang `3`):*

     * Trên cùng: Chú thích tổng `1.2 To simplify the analysis of (a) a cricket ball in flight, we use (b) an idealised model.` (3 dòng, `8.5pt`).

     * Khung `(a) A real cricket ball in flight`: Hình vẽ quả bóng cricket có đường khâu nổi, mũi tên cong biểu diễn độ xoáy, các vectơ lực cản không khí, gió, trọng lực thay đổi theo độ cao và đường gióng chú thích xung quanh.

     * Khung `(b) An idealised model of the cricket ball`: Hình vẽ thu gọn chỉ còn một chấm tròn đỏ đặc (`radius ~3pt`) đại diện chất điểm, kèm duy nhất 1 vectơ thẳng đứng hướng xuống biểu diễn trọng lực không đổi và các nhãn chú thích tối giản.

## 7. DESIGN TOKENS TÓM TẮT (Sẵn sàng tái sử dụng)

```
design_tokens:
  layout:
    aspect_ratio: "0.77:1"
    main_column_width: "65.5%"
    margin_column_width: "31.0%"
    column_gutter: "3.5%"
    mirror_even_odd_pages: true
  spacing:
    margin_top_bottom: "42pt"
    margin_outer: "38pt"
    margin_inner: "36pt"
    section_heading_gap_top: "20pt"
    callout_margin_vertical: "13pt"
    callout_padding: "10pt"
    figure_stack_gap: "8pt"
  colors:
    bg_page: "#FFFFFF"
    box_strategy_bg: "#EBF5F8"
    box_strategy_header: "#1B5E80"
    box_strategy_border: "#8FBED1"
    brand_primary: "#0F3D5E"
    brand_accent: "#E03C1F"
    ink_body: "#1A1A1A"
    ink_muted: "#475569"
    stroke_rule: "#B8C2CC"
  typography:
    font_serif: "Minion Pro, Garamond, Times New Roman, serif"
    font_sans: "Helvetica Neue, Frutiger, Arial, sans-serif"
    scale_section_h1: "1.40x"
    scale_section_h2: "1.12x"
    scale_body: "1.00x"
    scale_box_body: "0.93x"
    scale_caption: "0.85x"
    scale_running_header: "0.80x"
  radii:
    box_sharp: "0px"
  strokes:
    hairline_rule: "0.5pt"
    callout_rule: "0.75pt"
    vector_arrow: "1.35pt"
    style: "solid"

```
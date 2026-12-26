# ĐẶC TẢ KỸ THUẬT THIẾT KẾ (DESIGN SPECIFICATION)

**Tài liệu gốc:** `chapter_page.pdf` (Trang 1 – Trang lẻ, Chương 1) & `chapter_page_2.pdf` (Trang 34 – Trang chẵn, Chương 2) — *University Physics 1st edition*, Pearson Australia.

## 1. TỔNG QUAN PHONG CÁCH & CẢM QUAN THỊ GIÁC (Aesthetic & Vibe)

* **Trường phái thiết kế:** Trang mở đầu chương sách giáo khoa khoa học hiện đại chuẩn Pearson (Modern Editorial & Academic Textbook Opener), kết hợp nhiếp ảnh toàn cảnh độ phân giải cao ở nửa trên với bố cục lưới bất đối xứng 2 cột (cột nội dung chính + cột lề chú thích/mục tiêu học tập) ở nửa dưới.

* **Tỷ lệ khung hình & Mật độ thông tin:** Khổ trang dọc tỷ lệ `~0.77:1` (`~210mm × 275mm`). Mật độ thông tin cân bằng: `~42%` diện tích dành cho ảnh minh họa chủ đề ở phía trên, `~58%` phía dưới cho tiêu đề chương, đoạn dẫn nhập và hộp mục tiêu học tập. Tỷ lệ khoảng trắng (Whitespace ratio) đạt `~28%–32%`.

* **3 Từ khóa cốt lõi định hình bản sắc:** *Trực quan – Phân cực rõ – Dẫn dắt sư phạm*.

## 2. BỐ CỤC & HỆ THỐNG LƯỚI (Layout & Spatial Grid)

Hệ thống lưới sử dụng **bố cục phản chiếu trang đôi (Mirrored Spread Grid)** giữa trang lẻ (`chapter_page.pdf`) và trang chẵn (`chapter_page_2.pdf`):

* **Phân vùng theo chiều dọc (Vertical Zones – chung cho cả 2 trang):**

  1. *Vùng Ảnh Hero & Nhãn Số Chương (Top Hero Band):* Chiếm `~42%` chiều cao trang từ sát mép trên (`0%` top bleed).

  2. *Vùng Tiêu Đề Chương (Chapter Title Zone):* Chiếm `~11%–13%` chiều cao trang, nằm ngay bên dưới dải ảnh Hero.

  3. *Vùng Nội Dung & Mục Tiêu Học Tập (Body & Sidebar Grid):* Chiếm `~41%–43%` chiều cao trang, chia thành **2 cột bất đối xứng** (tỷ lệ chiều rộng `~68%` cho cột văn bản dẫn nhập và `~28%` cho cột `LEARNING GOALS`, khe cột `Gutter ~4%`).

  4. *Vùng Chân Trang (Footer Zone):* Chiếm `~4%` chiều cao trang (số trang + dòng bản quyền).

* **Cơ chế phản chiếu ngang giữa Trang Lẻ & Trang Chẵn (Horizontal Mirroring):**

  * **Trên Trang Lẻ (`chapter_page.pdf` – Trang `1`):**

    * *Góc trên bên phải:* Khối nhãn số chương màu xám nhạt bo cong mép trái đè lên ảnh Hero (`~20%` chiều rộng trang, `~22%` chiều cao trang).

    * *Nửa dưới:* Cột `LEARNING GOALS` nằm ở **bên trái** (`~28%` rộng); Cột văn bản dẫn nhập nằm ở **bên phải** (`~68%` rộng); Tiêu đề chương (`UNITS, PHYSICAL QUANTITIES AND VECTORS`) căn trái theo trục của cột văn bản bên phải; Số trang `1` nằm ở **góc dưới bên phải**.

  * **Trên Trang Chẵn (`chapter_page_2.pdf` – Trang `34`):**

    * *Góc trên bên trái:* Khối nhãn số chương màu xám nhạt bo cong mép phải đè lên ảnh Hero (`~20%` chiều rộng trang, `~22%` chiều cao trang).

    * *Nửa dưới:* Cột văn bản dẫn nhập nằm ở **bên trái** (`~68%` rộng); Cột `LEARNING GOALS` nằm ở **bên phải** (`~28%` rộng); Tiêu đề chương (`2 MOTION ALONG A STRAIGHT LINE`) đặt ngay trên cột văn bản bên trái; Số trang `34` nằm ở **góc dưới bên trái**.

* **Khoảng cách chuẩn (Spacing Rhythm):**

  * Lề ngoài (Outer Margin): `~42pt` (`14.8mm`); Lề gáy (Inner Margin): `~38pt` (`13.4mm`).

  * Khoảng cách từ đáy ảnh Hero đến tiêu đề chương: `~18pt`.

  * Khoảng cách từ tiêu đề chương đến khối văn bản/mục tiêu: `~16pt`.

  * Khe giữa cột văn bản và cột `LEARNING GOALS`: `~18pt–20pt`.

## 3. HỆ THỐNG MÀU SẮC NGỮ NGHĨA (Semantic Color Palette)

| Vai trò ngữ nghĩa | Tên gọi mô tả | Mã HEX ước lượng | Tỷ lệ diện tích (%) | Vị trí & Cách sử dụng | 
| ----- | ----- | ----- | ----- | ----- | 
| Màu nền chính (Background) | Trắng trang giấy | `#FFFFFF` | \~`50%` | Nền nửa dưới trang sách | 
| Màu nền phụ / Khối nhãn (Surface) | Xám trung tính sáng (Cool Light Grey) | `#CCCCCC` | \~`5%` | Nền khối hình học bo cong chứa số chương (`1`, `2`) ở góc trên | 
| Màu nền thẻ mục tiêu (Surface Tint) | Xám xanh rất nhạt / Trong suốt | `#F4F6F8` | \~`6%` | Vùng cột `LEARNING GOALS` (hoặc nền trắng phân tách bằng đường viền/màu tiêu đề) | 
| Màu chủ đạo (Primary) | Đỏ cam đặc trưng (Pearson Vermilion/Red-Orange) | `#E03C1F` | \~`4%` | Số chương lớn (`1`, `2`), chữ cái Drop Cap đầu đoạn (`T`, `W`), biểu tượng dấu hỏi `?` và dấu đầu dòng (bullets) trong `LEARNING GOALS` | 
| Màu nhấn (Accent) | Xanh Navy đậm (Deep Academic Blue) | `#0F3D5E` | \~`3%` | Tiêu đề `LEARNING GOALS` và một số điểm nhấn tiêu đề | 
| Màu chữ chính (Ink Primary) | Đen than chì | `#1A1A1A` | \~`12%` | Tiêu đề chương in hoa đậm, nội dung đoạn văn dẫn nhập và nội dung các ý `LEARNING GOALS` | 
| Màu chữ chú thích ảnh (Ink Caption) | Đen đậm / Xám tối | `#222222` | \~`2%` | Đoạn câu hỏi gợi mở bên cạnh dấu `?` ngay dưới ảnh Hero | 
| Màu đường kẻ / Viền (Stroke) | Xám bạc nhạt | `#B8C2CC` | \~`1%` | Đường kẻ phân cách dọc giữa cột nội dung và cột `LEARNING GOALS`, đường kẻ ngang trên/dưới khối mục tiêu | 

*(Ghi chú: \~`17%–20%` diện tích còn lại thuộc về dải màu tự nhiên của ảnh chụp Hero: xanh vũ trụ/đen `#0A0E17` & xanh dương trái đất `#2B5B9E` ở Chương 1; đỏ gạch đường chạy `#A84A38` & xanh cỏ `#6D8C3E` ở Chương 2).*

## 4. HỆ THỐNG KIỂU CHỮ & PHÂN CẤP VĂN BẢN (Typography Hierarchy)

* **Phân loại kiểu chữ:** Kết hợp **Serif cổ điển** (cho số chương khổng lồ, chữ Drop Cap và nội dung văn bản chính) với **Sans-serif hiện đại** (cho tiêu đề chương, nhãn `LEARNING GOALS`, câu hỏi chú thích ảnh và số trang).

* **Thông số từng cấp độ (lấy chữ nội dung đoạn văn làm chuẩn `1.0x` = `~10pt`):**

  * **Cấp 1 – Số chương khổng lồ (`1`, `2` trong khung xám góc trên):** Font Serif có chân sắc nét, cỡ `~6.5x–7.5x` (`65pt–75pt`), độ đậm `Regular`/`Medium`, màu đỏ cam `#E03C1F`.

  * **Cấp 2 – Tiêu đề chương (`UNITS, PHYSICAL QUANTITIES AND VECTORS` / `MOTION ALONG A STRAIGHT LINE`):** Font Sans-serif đậm (`Bold`/`Black`), cỡ `~2.2x–2.5x` (`22pt–25pt`), kiểu `UPPERCASE`, `Leading: 1.08`, màu `#1A1A1A`. Trên trang chẵn, số `2` màu đỏ cam `#E03C1F` đứng cùng hàng bên trái tiêu đề.

  * **Cấp 3 – Chữ cái mở đầu lớn (Drop Cap `T`, `W`):** Font Serif, cỡ `~3.2x–3.6x` (`32pt–36pt`), chiếm chiều cao `3 dòng` văn bản đầu tiên, màu đỏ cam `#E03C1F`, độ đậm `Regular`.

  * **Cấp 4 – Tiêu đề khối mục tiêu (`LEARNING GOALS`):** Font Sans-serif đậm (`Bold`), cỡ `~1.15x–1.25x` (`11.5pt–12.5pt`), kiểu `UPPERCASE`, `Tracking: +0.05em`, màu xanh đậm `#0F3D5E` hoặc đỏ cam `#E03C1F`.

  * **Cấp 5 – Văn bản dẫn nhập chính (Body Copy):** Font Serif dễ đọc (*Minion Pro / Garamond / Times*), cỡ `1.0x` (`10pt`), độ đậm `Regular`, `Leading: 1.35`, căn đều hai bên (`Justified`), màu `#1A1A1A`. Công thức/đơn vị inline dùng ký hiệu chuẩn ($20\text{ km/h}$, $53^\circ$).

  * **Cấp 6 – Chú thích câu hỏi dưới ảnh (`? Being able to predict...` / `? A typical sprinter...`):** Font Sans-serif `Regular` (hoặc `Medium`), cỡ `~0.85x–0.9x` (`8.5pt–9pt`), `Leading: 1.25`, đi kèm ký hiệu dấu hỏi `?` cỡ `~1.4x` in đậm màu đỏ cam `#E03C1F`.

  * **Cấp 7 – Danh sách ý trong `LEARNING GOALS`:** Font Sans-serif `Regular`, cỡ `~0.88x–0.92x` (`8.8pt–9.2pt`), `Leading: 1.25`, căn trái (`Left-aligned`), mỗi ý bắt đầu bằng dấu chấm tròn/vuông nhỏ màu đỏ cam `#E03C1F`.

  * **Cấp 8 – Số trang & Bản quyền chân trang (`1`, `34` và `Copyright © Pearson Australia...`):** Số trang dùng Sans-serif `Bold` cỡ `~1.1x` (`11pt`); dòng bản quyền cỡ `~0.68x` (`6.8pt`), `Regular`, màu `#475569`.

## 5. ĐẶC TẢ HÌNH HỌC, ĐƯỜNG NÉT & ĐỒ HỌA (Geometry, Strokes & Visual Elements)

* **Hình khối đặc trưng – Khung nhãn số chương (Curved Corner Tab):**

  * Hình chữ nhật vạt/bo cong một cạnh duy nhất (`border-radius: 0px` ở 3 cạnh tiếp giáp mép trang và cạnh đáy; cạnh phía trong trang có đường cong lồi lớn `R ~ 120pt–160pt` tạo dáng như một thẻ tab bo tròn cắt ngang góc ảnh).

  * Kích thước ước tính: rộng `~115pt` (`40mm`), cao `~130pt` (`46mm`), đổ màu đặc `#CCCCCC` (`100%` opacity, không viền, không đổ bóng).

* **Hệ thống đường kẻ (Rules & Borders):**

  * Đường kẻ ngang mảnh (`0.6pt`, nét liền `solid`, màu `#B8C2CC`) đặt phía trên và/hoặc phía dưới khối `LEARNING GOALS` để đóng khung nhẹ vùng mục tiêu.

  * Đường kẻ dọc mảnh (`0.5pt`, màu `#CBD5E1`) chạy dọc giữa khe cột phân tách vùng `LEARNING GOALS` với vùng văn bản dẫn nhập.

* **Biểu tượng & Chi tiết vi mô (Micro-details):**

  * **Biểu tượng dấu hỏi `?`:** Ký tự `?` in đậm màu đỏ cam `#E03C1F` đặt ở góc trên bên trái của đoạn chú thích ảnh, đóng vai trò điểm neo thị giác liên kết bức ảnh thực tế với bài toán vật lý.

  * **Bullet points:** Các chấm tròn nhỏ đường kính `~3.5pt` màu đỏ cam `#E03C1F` đặt thụt lề đầu mỗi gạch đầu dòng trong `LEARNING GOALS`.

  * **Hiệu ứng chiều sâu:** Hoàn toàn phẳng (`flat`) ở các thành phần đồ họa vector và chữ; chiều sâu duy nhất đến từ bức ảnh nhiếp ảnh tràn lề phía trên.

## 6. BẢN ĐỒ TÁI TẠO TỪNG THÀNH PHẦN (Component Blueprint)

1. **Khối Ảnh Hero & Nhãn Số Chương (`Top Hero Banner + Chapter Tab`):**

   * *Lớp 1 (Dưới cùng):* Khung ảnh chữ nhật tràn lề trái, phải và trên (`width: 100%`, `height: 42%` trang), hiển thị ảnh chụp thực tế minh họa chủ đề chương (bão nhìn từ quỹ đạo ở Chương 1; vận động viên chạy nước rút trên đường pitch ở Chương 2).

   * *Lớp 2 (Đè lên góc ảnh):* Vẽ khối hình học màu `#CCCCCC` bám sát mép trên và mép ngoài của trang (mép phải với trang lẻ, mép trái với trang chẵn), cạnh trong uốn cong nhẹ (`R ~ 140pt`).

   * *Lớp 3 (Trên cùng):* Đặt chữ số chương (`1` hoặc `2`) font Serif cỡ lớn (`~70pt`), màu `#E03C1F`, căn giữa theo chiều ngang và hơi lệch xuống dưới tâm khối xám `#CCCCCC`.

2. **Khối Chú Thích Câu Hỏi Thực Tế (`Photo Inquiry Callout`):**

   * *Vị trí:* Nằm ngay dưới mép dưới của ảnh Hero, ở phía cột ngoài (cột trái trên trang lẻ, cột phải trên trang chẵn).

   * *Cấu tạo:* Gồm ký hiệu `?` màu `#E03C1F` đứng đầu dòng, theo sau là đoạn văn ngắn 6–8 dòng font Sans-serif cỡ `8.8pt` nêu câu hỏi vật lý gắn với bức ảnh (ví dụ tính quãng đường bão di chuyển ở tốc độ $20\text{ km/h}$ hướng $53^\circ$ bắc đông).

3. **Khối Tiêu Đề Chương (`Chapter Heading Block`):**

   * *Vị trí:* Đặt ngay dưới ảnh Hero ở phía cột nội dung chính (cột phải trên trang lẻ, cột trái trên trang chẵn).

   * *Cấu tạo:* Gồm số chương (nếu lặp lại như trên trang chẵn `2`) màu `#E03C1F` + tên chương chữ in hoa đậm (`UNITS, PHYSICAL QUANTITIES AND VECTORS` hoặc `MOTION ALONG A STRAIGHT LINE`) xếp 2–3 dòng, căn trái.

4. **Khối Mục Tiêu Học Tập (`LEARNING GOALS Sidebar`):**

   * *Vị trí:* Nằm bên dưới khối chú thích câu hỏi `?` ở cột ngoài (`width: 28%`).

   * *Cấu tạo từ trên xuống:* Đường kẻ ngang `0.6pt` $\rightarrow$ Tiêu đề `LEARNING GOALS` in hoa đậm màu `#0F3D5E` $\rightarrow$ Dòng dẫn `By studying this chapter, you will be able to explain:` in nghiêng hoặc thường cỡ `8.8pt` $\rightarrow$ Danh sách 4–6 ý mục tiêu có chấm tròn màu `#E03C1F` đầu mỗi ý $\rightarrow$ Đường kẻ ngang kết thúc khối.

5. **Khối Văn Bản Dẫn Nhập (`Chapter Introduction Column`):**

   * *Vị trí:* Nằm ngay dưới tiêu đề chương (`width: 68%`).

   * *Cấu tạo:* Đoạn văn mở đầu bắt đầu bằng chữ cái **Drop Cap** cao 3 dòng màu `#E03C1F` (`T` hoặc `W`), tiếp nối bằng 3 đoạn văn bản Serif căn đều hai bên (`Justified`), giới thiệu tổng quan nội dung và cấu trúc chương.

6. **Khối Chân Trang (`Page Footer`):**

   * Đặt sát lề dưới cùng: Số trang in đậm (`1` ở góc phải trang lẻ; `34` ở góc trái trang chẵn) cùng dòng bản quyền cỡ nhỏ `Copyright © Pearson Australia (a division of Pearson Australia Group Pty Ltd) 2011-9781442517110 - Young/University Physics 1st edition`.

## 7. DESIGN TOKENS TÓM TẮT (Sẵn sàng tái sử dụng)

```
design_tokens:
  layout:
    aspect_ratio: "0.77:1"
    hero_height_ratio: "42%"
    body_height_ratio: "54%"
    footer_height_ratio: "4%"
    main_col_width: "68%"
    sidebar_col_width: "28%"
    column_gutter: "4%"
    mirror_even_odd_pages: true
  colors:
    bg_page: "#FFFFFF"
    tab_surface: "#CCCCCC"
    sidebar_tint: "#F4F6F8"
    brand_primary: "#E03C1F"
    brand_secondary: "#0F3D5E"
    ink_primary: "#1A1A1A"
    ink_muted: "#475569"
    stroke_rule: "#B8C2CC"
  typography:
    font_serif: "Minion Pro, Garamond, Times New Roman, serif"
    font_sans: "Helvetica Neue, Frutiger, Arial, sans-serif"
    scale_tab_number: "7.0x"
    scale_drop_cap: "3.4x"
    scale_chapter_title: "2.35x"
    scale_sidebar_title: "1.20x"
    scale_body_serif: "1.00x"
    scale_sidebar_sans: "0.90x"
    scale_footer: "0.68x"
  radii:
    chapter_tab_inner_curve: "140pt"
    default_sharp: "0px"
  strokes:
    sidebar_rule: "0.6pt"
    column_divider: "0.5pt"
    style: "solid"


```
# ĐẶC TẢ KỸ THUẬT THIẾT KẾ (DESIGN SPECIFICATION)

**Tài liệu gốc:** `frontiers-of-research_box.pdf` (Trang 5 – Trang lẻ, Mục `1.3 Standards and Units`, hộp chuyên đề `FRONTIERS OF RESEARCH` – *Professor Michael Tobar*, cùng các tiểu mục `Time`, `Length`, `Mass`, `Unit Prefixes`) — *University Physics 1st edition*, Pearson Australia.

## 1. TỔNG QUAN PHONG CÁCH & CẢM QUAN THỊ GIÁC (Aesthetic & Vibe)

* **Trường phái thiết kế:** Sách giáo khoa đại học chuẩn biên tập khoa học hiện đại kết hợp phong cách tạp chí học thuật (Pearson Editorial & Research Feature Grid). Thiết kế vận dụng **cấu trúc cột lề mở rộng bất đối xứng (Asymmetric Sidebar Feature Grid)**, sử dụng một hộp thông tin nghiên cứu thực tiễn chạy dọc theo cột lề ngoài (`Margin Column`) để tạo điểm nhấn thị giác song hành với dòng chảy lý thuyết chuẩn mực ở cột chính.

* **Tỷ lệ khung hình & Mật độ thông tin:** Khổ trang dọc tỷ lệ `~0.77:1` (`~210mm × 275mm`). Mật độ thông tin trung bình – cao (`~70%–74%` diện tích chứa văn bản lý thuyết, hộp tiểu sử/nghiên cứu và phương trình quy đổi tiền tố; `~26%–30%` khoảng trắng).

* **3 Từ khóa cốt lõi định hình bản sắc:** *Biên tập tạp chí – Phân cực cột rõ – Kết nối thực tiễn*.

## 2. BỐ CỤC & HỆ THỐNG LƯỚI (Layout & Spatial Grid)

Trang `5` (trang lẻ) sử dụng **Lưới 2 cột bất đối xứng phân tầng theo chiều dọc (Asymmetric 2-Column Grid with Full-Width Bottom Flow)**:

* **Phân vùng theo chiều dọc (Vertical Zones):**

  1. **Running Header (Đầu trang chạy):** Chiếm `~4.0%` chiều cao trang ở mép trên cùng (`1.3 Standards and Units 5` căn phải).

  2. **Vùng Trên & Giữa – Lưới 2 Cột Bất Đối Xứng (Top & Mid 2-Column Zone):** Chiếm `~58%` chiều cao trang:

     * *Cột Nội Dung Chính (Bên trái – `~63.5%` chiều rộng):* Chứa đoạn mở đầu mục `1.3`, tiểu mục `Time` và tiểu mục `Length`.

     * *Khe cột (Column Gutter):* Chiếm `~3.5%` (`~16pt`).

     * *Cột Lề Ngoài (Bên phải – `~33.0%` chiều rộng):* Chứa trọn vẹn hộp chuyên đề `FRONTIERS OF RESEARCH` (`width: 100%` cột lề, kéo dài từ sát dưới Running Header xuống hết ngang tầm tiểu mục `Length`).

  3. **Vùng Dưới – Văn Bản Trải Rộng Toàn Vùng Nội Dung (Full-Width Lower Zone):** Chiếm `~34%` chiều cao trang (`width: 100%` tổng hợp cột chính + cột lề, hoặc mở rộng biên phải khi hộp lề kết thúc), chứa tiểu mục `Mass`, `Unit Prefixes` và khối phương trình mẫu quy đổi đơn vị.

  4. **Running Footer (Chân trang bản quyền):** Chiếm `~4.0%` chiều cao trang ở đáy trang.

* **Bố cục nội bộ bên trong hộp `FRONTIERS OF RESEARCH`:**

  * Phần đầu hộp (`~35%` chiều cao hộp) có cấu trúc **2 tiểu cột (Sub-columns)** hoặc vùng ảnh chân dung/biểu tượng bên trái (`~42%` rộng hộp) ghép cạnh tiêu đề tên nhà khoa học `MICHAEL TOBAR` bên phải (`~55%` rộng hộp).

  * Phần thân hộp (`~65%` chiều cao hộp) hợp nhất thành **1 cột văn bản toàn chiều rộng hộp (`100%`)** trình bày chi tiết công trình đồng hồ vi sóng tinh thể sapphire trên trạm ISS.

* **Khoảng cách chuẩn (Spacing Rhythm):**

  * Lề trang (Margins): Trên/Dưới `~38pt`; Lề gáy (Trái) `~36pt`; Lề ngoài (Phải) `~38pt`.

  * Khoảng đệm bên trong hộp `FRONTIERS OF RESEARCH`: `~10pt` trên/dưới, `~10pt–12pt` trái/phải.

  * Khoảng cách trước tiêu đề tiểu mục (`Time`, `Length`, `Mass`, `Unit Prefixes`): `~13pt–15pt` phía trên, `~4pt` phía dưới.

## 3. HỆ THỐNG MÀU SẮC NGỮ NGHĨA (Semantic Color Palette)

| Vai trò ngữ nghĩa | Tên gọi mô tả | Mã HEX ước lượng | Tỷ lệ diện tích (%) | Vị trí & Cách sử dụng | 
| ----- | ----- | ----- | ----- | ----- | 
| Màu nền chính (Background) | Trắng trang giấy chuẩn | `#FFFFFF` | \~`72%` | Nền toàn bộ trang sách và vùng văn bản lý thuyết | 
| Màu nền hộp nghiên cứu (Surface Feature) | Xám xanh băng rất nhạt / Xám bạc nhạt | `#EEF3F6` | \~`13%` | Nền bên trong toàn bộ hộp `FRONTIERS OF RESEARCH` ở cột lề phải | 
| Màu nền dải tiêu đề hộp (Surface Header) | Xanh Navy đậm (Pearson Deep Blue) | `#0F3D5E` | \~`2%` | Thanh tiêu đề trên cùng chứa dòng chữ `FRONTIERS OF RESEARCH` | 
| Màu chủ đạo (Primary) | Xanh Navy học thuật (Pearson Blue) | `#0F3D5E` | \~`2.5%` | Tên nhà nghiên cứu `MICHAEL TOBAR`, đường viền bao quanh hộp nghiên cứu và điểm neo tiêu đề | 
| Màu nhấn (Accent) | Đỏ cam Pearson (Vermilion) | `#E03C1F` | \~`1.5%` | Thanh nhấn trang trí nhỏ (accent bar) hoặc điểm nhấn tiêu đề phụ | 
| Màu chữ chính (Ink Primary) | Đen than chì | `#1A1A1A` | \~`8%` | Văn bản lý thuyết chính (`Time`, `Length`, `Mass`, `Unit Prefixes`) và nội dung bên trong hộp `FRONTIERS OF RESEARCH` | 
| Màu chữ phụ / Đơn vị công tác (Ink Muted) | Xám đậm trung tính | `#475569` | \~`1%` | Dòng đơn vị công tác `University of Western Australia`, Running Header và dòng bản quyền chân trang | 

## 4. HỆ THỐNG KIỂU CHỮ & PHÂN CẤP VĂN BẢN (Typography Hierarchy)

* **Phân loại kiểu chữ:** Kết hợp **Sans-serif hiện đại** (cho dải tiêu đề `FRONTIERS OF RESEARCH`, tên nhà khoa học `MICHAEL TOBAR`, đơn vị công tác, nội dung hộp nghiên cứu, các tiêu đề tiểu mục `Time`–`Unit Prefixes` và Running Header) với **Serif cổ điển & Font Toán học** (cho văn bản lý thuyết chính và phương trình tiền tố SI).

* **Thông số từng cấp độ (lấy chữ nội dung lý thuyết làm chuẩn `1.0x` = `~10pt`):**

  * **Cấp 1 – Thanh tiêu đề hộp chuyên đề (`FRONTIERS OF RESEARCH`):** Sans-serif `Bold`, cỡ `~0.95x` (`9.5pt`), kiểu `UPPERCASE`, `Tracking: +0.08em`, chữ trắng `#FFFFFF` đặt trên dải nền `#0F3D5E`.

  * **Cấp 2 – Tên nhà nghiên cứu (`MICHAEL TOBAR`):** Sans-serif `Black`/`Bold`, cỡ `~1.05x` (`10.5pt`), kiểu `UPPERCASE`, màu `#0F3D5E`, căn trái.

  * **Cấp 3 – Đơn vị công tác (`University of Western Australia`):** Sans-serif `Italic` (hoặc `Regular` mảnh), cỡ `~0.85x` (`8.5pt`), `Title Case`, màu `#334155`, đặt ngay dưới tên nhà nghiên cứu cách `~2pt`.

  * **Cấp 4 – Tiêu đề tiểu mục lý thuyết (`Time`, `Length`, `Mass`, `Unit Prefixes`):** Sans-serif `Bold`, cỡ `~1.12x` (`11.2pt`), `Title Case`, màu `#1A1A1A` (hoặc `#0F3D5E`), căn trái.

  * **Cấp 5 – Văn bản lý thuyết chính (Main Body Copy):** Serif `Regular`, cỡ `1.0x` (`10pt`), `Leading: 1.35`, căn đều hai bên (`Justified`), thụt đầu dòng đoạn mới `~14pt`.

  * **Cấp 6 – Nội dung bên trong hộp `FRONTIERS OF RESEARCH`:** Sans-serif `Regular`, cỡ `~0.85x–0.88x` (`8.5pt–8.8pt`), `Leading: 1.26`, căn đều hai bên (`Justified`) hoặc căn trái, màu `#1A1A1A`.

  * **Cấp 7 – Khối phương trình minh họa tiền tố (`1 kilometre = 1 km = ...`):** Font Toán học & Serif, cỡ `~0.95x` (`9.5pt`), thụt lề trái `~24pt` so với mép cột chính, xếp thẳng hàng các dấu `=` theo trục dọc.

  * **Cấp 8 – Running Header & Số trang (`1.3 Standards and Units 5`):** Số trang `5` dùng Sans-serif `Bold` cỡ `~1.05x` (`10.5pt`); tên mục dùng Sans-serif `Regular` cỡ `~0.82x` (`8.2pt`).

## 5. ĐẶC TẢ HÌNH HỌC, ĐƯỜNG NÉT & ĐỒ HỌA (Geometry, Strokes & Visual Elements)

* **Hình khối & Bo góc:**

  * **Hộp `FRONTIERS OF RESEARCH`:** Hình chữ nhật đứng góc vuông sắc nét (`border-radius: 0px`), chiều rộng bằng `100%` cột lề phải (`~57mm`), chiều cao `~155mm` (`~56%` chiều cao trang).

  * **Thanh tiêu đề hộp (Header Strip):** Dải hình chữ nhật đặc cao `~20pt` (`7mm`) nằm sát cạnh trên bên trong hộp, màu `#0F3D5E`.

  * **Khung ảnh chân dung / Không gian khuyết góc trên trái hộp:** Vùng chữ nhật tỷ lệ `~3:4` (`width: ~42%` hộp, `height: ~28mm`) ở góc trên bên trái ngay dưới thanh tiêu đề hộp, dùng để chứa ảnh chân dung nhà khoa học (khi không hiển thị ảnh, văn bản bao quanh tạo thành khoảng trống định vị ảnh).

* **Hệ thống đường kẻ (Rules & Borders):**

  * *Viền hộp nghiên cứu:* Nét liền `solid`, độ dày `0.75pt`, màu `#0F3D5E` (hoặc `#94A3B8`) bao quanh khung nền `#EEF3F6`.

  * *Đường kẻ phân tách tiêu đề nhà nghiên cứu:* Đường kẻ ngang mảnh `0.5pt` màu `#94A3B8` đặt ngay dưới dòng `University of Western Australia` trước khi bắt đầu đoạn văn tiểu sử.

  * *Header Rule:* Đường kẻ ngang mảnh `0.5pt`, nét liền `solid`, màu `#B8C2CC` chạy ngang toàn bộ trang bên dưới Running Header.

* **Hiệu ứng chiều sâu:** Hoàn toàn phẳng (`flat` `100%`), không đổ bóng (`no drop shadow`), phân tách lớp bằng sự tương phản giữa nền trắng `#FFFFFF` và nền hộp xám xanh nhạt `#EEF3F6`.

## 6. BẢN ĐỒ TÁI TẠO TỪNG THÀNH PHẦN (Component Blueprint)

1. **Khối Running Header (Đầu trang lẻ):**

   * Căn sát mép phải: `1.3 Standards and Units` (`8.2pt`, `Regular`) + khoảng trống `10pt` + `5` (`10.5pt`, `Bold`).

   * Kẻ đường ngang `0.5pt` màu `#B8C2CC` chạy từ lề trái sang lề phải vùng nội dung.

2. **Khối Hộp Chuyên Đề Lề Phải (`FRONTIERS OF RESEARCH Sidebar Box`):**

   * *Lớp 1 (Nền & Viền):* Khung chữ nhật nền `#EEF3F6`, viền `0.75pt` màu `#0F3D5E`, đặt tại cột lề bên phải (`width: 33.0%`).

   * *Lớp 2 (Dải tiêu đề trên cùng):* Vẽ dải băng đặc màu `#0F3D5E` (`padding: 5pt 10pt`), đặt dòng chữ trắng in hoa đậm `FRONTIERS OF RESEARCH` căn trái.

   * *Lớp 3 (Vùng định danh nhân vật – `Top Bio Header`):*

     * *Bên trái (`42%` chiều rộng hộp):* Khung dành cho ảnh chân dung (`~22mm × 28mm`).

     * *Bên phải (`55%` chiều rộng hộp):* Tên `MICHAEL TOBAR` (`10.5pt`, `Bold`, `UPPERCASE`, `#0F3D5E`), bên dưới là `University of Western Australia` (`8.5pt`, `Italic`, `#334155`), ngăn cách bằng đường kẻ mảnh `0.5pt` và đoạn mở đầu tiểu sử bao quanh khung ảnh.

   * *Lớp 4 (Thân bài nghiên cứu – `Full Box Width`):* Văn bản Sans-serif `8.6pt` trải hết chiều rộng bên trong hộp (`padding: 0 10pt 10pt 10pt`), mô tả dự án đồng hồ nguyên tử trên trạm vũ trụ quốc tế ISS.

3. **Khối Văn Bản Lý Thuyết & Phương Trình Tiền Tố (`Main Theory & SI Prefixes Flow`):**

   * *Nửa trên (`width: 63.5%` bên trái):* Lần lượt bố trí đoạn dẫn nhập mục `1.3`, tiểu mục `Time` (định nghĩa giây nguyên tử cesium) và tiểu mục `Length` (định nghĩa mét theo tốc độ ánh sáng $299\,792\,458\text{ m/s}$).

   * *Nửa dưới (mở rộng chiều rộng khi qua đáy hộp lề):* Trình bày tiểu mục `Mass` (chuẩn kilôgam bạch kim–iridi) và tiểu mục `Unit Prefixes` kèm khối 3 dòng công thức quy đổi thẳng hàng dấu `=`:

     $$
     \begin{aligned} 1\text{ kilometre} &= 1\text{ km} = 10^{3}\text{ metres} = 10^{3}\text{ m} \\ 1\text{ kilogram} &= 1\text{ kg} = 10^{3}\text{ grams} = 10^{3}\text{ g} \\ 1\text{ kilowatt} &= 1\text{ kW} = 10^{3}\text{ watts} = 10^{3}\text{ W} \end{aligned}
     $$

4. **Khối Chân Trang (`Page Footer`):**

   * Đặt sát lề dưới cùng: dòng bản quyền `Copyright © Pearson Australia (a division of Pearson Australia Group Pty Ltd) 2011-9781442517110-Young/University Physics 1st edition` cỡ `6.5pt`.

## 7. DESIGN TOKENS TÓM TẮT (Sẵn sàng tái sử dụng)

```
design_tokens:
  layout:
    aspect_ratio: "0.77:1"
    main_col_width: "63.5%"
    sidebar_col_width: "33.0%"
    column_gutter: "3.5%"
    sidebar_portrait_width_ratio: "42%"
  spacing:
    margin_top_bottom: "38pt"
    margin_inner: "36pt"
    margin_outer: "38pt"
    sidebar_padding: "10pt"
    subhead_gap_top: "14pt"
    equation_indent_left: "24pt"
  colors:
    bg_page: "#FFFFFF"
    sidebar_bg: "#EEF3F6"
    sidebar_header_bg: "#0F3D5E"
    brand_primary: "#0F3D5E"
    brand_accent_red: "#E03C1F"
    ink_body: "#1A1A1A"
    ink_muted: "#475569"
    stroke_rule: "#B8C2CC"
  typography:
    font_serif: "Minion Pro, Garamond, Times New Roman, serif"
    font_sans: "Helvetica Neue, Frutiger, Arial, sans-serif"
    scale_subhead: "1.12x"
    scale_researcher_name: "1.05x"
    scale_body: "1.00x"
    scale_sidebar_header: "0.95x"
    scale_sidebar_body: "0.86x"
    scale_affiliation: "0.85x"
  radii:
    sharp: "0px"
  strokes:
    header_rule: "0.5pt"
    sidebar_inner_rule: "0.5pt"
    sidebar_border: "0.75pt"
    style: "solid"

```
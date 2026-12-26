# ĐẶC TẢ KỸ THUẬT THIẾT KẾ (DESIGN SPECIFICATION)

**Tài liệu gốc:** `Problem-Solving Strategy_box.pdf` (Trang 3 – Trang lẻ, Mục `1.2 Solving Physics Problems`, Hộp `Problem-Solving Strategy 1.1 Solving Physics Problems` dạng 1 cột tích hợp trong cột chính & Sơ đồ đối chiếu mô hình lý tưởng hóa `Figure 1.2`) — *University Physics 1st edition*, Pearson Australia.

## 1. TỔNG QUAN PHONG CÁCH & CẢM QUAN THỊ GIÁC (Aesthetic & Vibe)

* **Trường phái thiết kế:** Sách giáo khoa khoa học – kỹ thuật đại học chuẩn biên tập sư phạm hiện đại (Pearson Instructional Grid). Khác với biến thể hộp chiến lược 2 cột trải rộng toàn trang (`Full-Width Span`), thiết kế này sử dụng **Hộp Chiến Lược Đơn Cột Nội Tuyến (Single-Column Inline Strategy Container)** nằm gọn bên trong trục cột nội dung chính (`Main Column`), tạo sự cân bằng đối trọng với cụm sơ đồ trực quan ở cột lề ngoài (`Margin Column`).

* **Tỷ lệ khung hình & Mật độ thông tin:** Khổ trang dọc tỷ lệ `~0.77:1` (`~210mm × 275mm`). Hộp `Problem-Solving Strategy 1.1` chiếm `~46%` chiều cao trang và `~65.5%` chiều rộng vùng nội dung (`~110mm × 126mm`). Tỷ lệ khoảng trắng toàn trang đạt `~28%–32%`.

* **3 Từ khóa cốt lõi định hình bản sắc:** *Quy trình hóa – Phân tầng trực quan – Cân bằng bất đối xứng*.

## 2. BỐ CỤC & HỆ THỐNG LƯỚI (Layout & Spatial Grid)

* **Cấu trúc phân vùng tổng thể (Z-Order & Spatial Grid):**

  1. **Running Header (Đầu trang chạy):** Chiếm `~4.0%` chiều cao trang ở mép trên cùng (`1.2 Solving Physics Problems 3` căn phải).

  2. **Vùng Nội Dung 2 Cột Bất Đối Xứng (Asymmetric 2-Column Body Zone – `~92.0%` chiều cao trang):**

     * *Cột Nội Dung Chính (Bên trái – `~65.5%` chiều rộng vùng nội dung):*

       * *Phần trên (`~22%` chiều cao):* 3 đoạn văn dẫn nhập về phương pháp giải toán và từ viết tắt ghi nhớ **I SEE**.

       * *Phần giữa (`~46%` chiều cao):* Hộp sư phạm `Problem-Solving Strategy 1.1 Solving Physics Problems` xếp dọc 4 bước từ trên xuống dưới trong 1 cột duy nhất.

       * *Phần dưới (`~24%` chiều cao):* Tiểu mục `Idealised Models` kèm 3 đoạn văn lý thuyết giải thích mô hình chất điểm.

     * *Khe cột (Column Gutter):* `~3.5%` (`~16pt`).

     * *Cột Lề Ngoài (Bên phải – `~31.0%` chiều rộng vùng nội dung):* Đặt cụm sơ đồ `Figure 1.2 (a), (b)` ở nửa dưới cột lề (ngang tầm từ bước `EVALUATE` của hộp chiến lược xuống hết tiểu mục `Idealised Models`), để trống nửa trên cột lề nhằm giữ nhịp thở thị giác bên cạnh hộp chiến lược.

  3. **Running Footer (Chân trang bản quyền):** Chiếm `~4.0%` chiều cao trang ở đáy trang.

* **Khoảng cách chuẩn (Spacing Rhythm):**

  * Lề trang (Margins): Trên/Dưới `~42pt`; Lề gáy (Trái) `~36pt`; Lề ngoài (Phải) `~38pt`.

  * Khoảng cách trên/dưới bao quanh hộp `Problem-Solving Strategy 1.1`: `~12pt–14pt`.

  * Khoảng đệm bên trong hộp (`Box Padding`): Thanh tiêu đề trên cùng `5pt 10pt`; Vùng nội dung 4 bước `10pt` (trên/dưới/trái/phải); Khoảng cách giữa các đoạn bước giải `~6pt`.

## 3. HỆ THỐNG MÀU SẮC NGỮ NGHĨA (Semantic Color Palette)

| Vai trò ngữ nghĩa | Tên gọi mô tả | Mã HEX ước lượng | Tỷ lệ diện tích (%) | Vị trí & Cách sử dụng | 
| ----- | ----- | ----- | ----- | ----- | 
| Màu nền chính (Background) | Trắng trang giấy chuẩn | `#FFFFFF` | \~`63%` | Nền toàn bộ trang sách và nền vùng sơ đồ `Figure 1.2` | 
| Màu nền hộp chiến lược (Surface Box) | Xanh ngọc băng rất nhạt (Pale Ice Cyan) | `#EBF5F8` | \~`20%` | Nền phủ kín bên trong khung chữ nhật `Problem-Solving Strategy 1.1` | 
| Màu nền thanh tiêu đề hộp (Surface Header) | Xanh dương đậm (Deep Slate Blue) | `#1B5E80` | \~`2%` | Thanh tiêu đề đặc nằm sát cạnh trên của hộp `Problem-Solving Strategy 1.1` | 
| Màu chủ đạo (Primary) | Xanh Navy học thuật (Pearson Blue) | `#0F3D5E` | \~`2%` | Số hiệu hình `1.2` in đậm trong chú thích cột lề và tiêu đề tiểu mục | 
| Màu nhấn 1 (Accent Red-Orange) | Đỏ cam Pearson (Vermilion) | `#E03C1F` | \~`1.5%` | Các từ khóa mở đầu bước giải (`IDENTIFY`, `SET UP`, `EXECUTE`, `EVALUATE`) và quả bóng cricket/chất điểm trong `Figure 1.2` | 
| Màu nhấn 2 (Accent Vector) | Xanh dương / Tím kỹ thuật | `#0077B6` / `#6D28D9` | \~`1%` | Các mũi tên vectơ hướng chuyển động, lực cản gió và trọng lực trong `Figure 1.2(a), (b)` | 
| Màu chữ chính (Ink Primary) | Đen than chì | `#1A1A1A` | \~`9.5%` | Văn bản lý thuyết chính, nội dung 4 bước bên trong hộp chiến lược và chú thích sơ đồ | 
| Màu đường kẻ / Viền (Stroke) | Xanh bạc nhạt / Xám bạc | `#8FBED1` | \~`1%` | Viền khung hộp `Problem-Solving Strategy 1.1` (`#8FBED1`) và đường kẻ ngang Running Header (`#B8C2CC`) | 

## 4. HỆ THỐNG KIỂU CHỮ & PHÂN CẤP VĂN BẢN (Typography Hierarchy)

* **Phân loại kiểu chữ:** Kết hợp **Sans-serif hiện đại** (cho thanh tiêu đề hộp chiến lược, nhãn 4 bước `IDENTIFY`–`EVALUATE`, tiêu đề tiểu mục `Idealised Models`, chú thích sơ đồ và Running Header) với **Serif cổ điển** (cho văn bản dẫn nhập, nội dung chi tiết bên trong hộp chiến lược và văn bản lý thuyết).

* **Thông số từng cấp độ (lấy chữ nội dung chính làm chuẩn `1.0x` = `~10pt`):**

  * **Cấp 1 – Thanh tiêu đề hộp (`Problem-Solving Strategy 1.1 Solving Physics Problems`):** Sans-serif, cỡ `~0.95x` (`9.5pt`), cụm mã `Problem-Solving Strategy 1.1` dùng `Bold` màu trắng `#FFFFFF`, cụm tên chủ đề `Solving Physics Problems` dùng `Regular` màu trắng `#FFFFFF` (cách nhau `~6pt`), căn trái trên nền `#1B5E80`.

  * **Cấp 2 – Tiêu đề tiểu mục (`Idealised Models`):** Sans-serif `Bold`, cỡ `~1.12x` (`11.2pt`), `Title Case`, màu `#1A1A1A`, đặt cách đáy hộp chiến lược `~16pt`.

  * **Cấp 3 – Nhãn bước giải nội tuyến (`IDENTIFY`, `SET UP`, `EXECUTE`, `EVALUATE`):** Sans-serif `Bold`, cỡ `~0.90x` (`9.0pt`), kiểu `UPPERCASE`, `Tracking: +0.04em`, màu đỏ cam `#E03C1F`, đứng ngay đầu mỗi đoạn văn bước giải.

  * **Cấp 4 – Cụm từ định hướng ngay sau nhãn bước (`the relevant concepts:`, `the problem:`, `the solution:`, `your answer:`):** Serif `Italic` (hoặc `Regular` nghiêng nhẹ), cỡ `~0.93x` (`9.3pt`), kết thúc bằng dấu hai chấm `:`, màu `#1A1A1A`.

  * **Cấp 5 – Văn bản nội dung chính (Main Body Copy):** Serif `Regular`, cỡ `1.0x` (`10pt`), `Leading: 1.35`, căn đều hai bên (`Justified`), thụt đầu dòng đoạn mới `~14pt`. Kỹ thuật nhấn từ viết tắt **I SEE**: các ký tự **I**dentify, **S**et up, **E**xecute và **E**valuate trong đoạn dẫn trước hộp được in `Bold`.

  * **Cấp 6 – Nội dung chi tiết trong hộp chiến lược (`Strategy Body Copy`):** Serif `Regular`, cỡ `~0.93x` (`9.3pt`), `Leading: 1.30`, căn đều hai bên (`Justified`), màu `#1A1A1A`.

  * **Cấp 7 – Chú thích sơ đồ cột lề (`1.2 To simplify the analysis...` & nhãn `(a)`, `(b)`):** Sans-serif, cỡ `~0.85x` (`8.5pt`), `Leading: 1.25`, căn trái. Số hình `1.2` in `Bold` màu `#0F3D5E`, tiêu đề phụ `(a) A real cricket ball in flight` và `(b) An idealised model of the cricket ball` in `Bold` cỡ `~0.82x` (`8.2pt`).

  * **Cấp 8 – Running Header & Chân trang (`1.2 Solving Physics Problems 3`):** Số trang `3` dùng Sans-serif `Bold` cỡ `~1.05x` (`10.5pt`); tên mục dùng Sans-serif `Regular` cỡ `~0.82x` (`8.2pt`); bản quyền chân trang cỡ `~0.68x` (`6.8pt`).

## 5. ĐẶC TẢ HÌNH HỌC, ĐƯỜNG NÉT & ĐỒ HỌA (Geometry, Strokes & Visual Elements)

* **Hình khối & Bo góc:**

  * **Khung hộp `Problem-Solving Strategy 1.1`:** Hình chữ nhật đứng góc vuông tuyệt đối (`border-radius: 0px`), kích thước ước tính `~110mm × 126mm` (`width: 100%` cột chính), viền bao quanh 4 cạnh dày `0.75pt` màu `#8FBED1`, nền đổ màu đặc `#EBF5F8`.

  * **Dải thanh tiêu đề hộp (Header Bar):** Hình chữ nhật đặc cao `~20pt` (`7mm`), rộng `100%` bên trong mép trên của khung hộp, màu `#1B5E80`, không bo góc (`0px`).

* **Hệ thống đường kẻ & Chi tiết đồ họa (`Figure 1.2`):**

  * *Running Header Rule:* Đường kẻ ngang mảnh `0.5pt`, nét liền `solid`, màu `#B8C2CC` kéo dài toàn bộ chiều rộng vùng nội dung.

  * *Sơ đồ `(a) A real cricket ball in flight`:*

    * Quả bóng cricket tròn đường kính `~16mm`, màu đỏ thẫm `#B91C1C`, có 2 đường chỉ khâu trắng mảnh song song chạy chéo qua tâm.

    * Mũi tên cong nét mảnh `0.75pt` màu đen ôm quanh quả bóng biểu diễn chuyển động tự quay (`Spin`).

    * 3 vectơ lực/chuyển động (`Air resistance and wind`, `Gravitational force`, `Direction of motion`) vẽ bằng mũi tên nét dày `1.3pt`, đầu mũi tên tam giác đặc.

    * Đường gióng chỉ chú thích (`Leader lines`): Nét thẳng mảnh `0.5pt` màu `#1A1A1A` nối từ nhãn text tới mép quả bóng.

  * *Sơ đồ `(b) An idealised model of the cricket ball`:*

    * Chất điểm (`Particle`): Một chấm tròn đặc đường kính `~2.2mm` (`6pt`), màu đỏ cam `#E03C1F`.

    * Duy nhất 1 mũi tên vectơ thẳng đứng hướng xuống biểu diễn trọng lực không đổi (`Gravitational force on ball is constant`).

* **Hiệu ứng chiều sâu:** Hoàn toàn phẳng (`flat` `100%`), không đổ bóng (`no drop shadow`).

## 6. BẢN ĐỒ TÁI TẠO TỪNG THÀNH PHẦN (Component Blueprint)

1. **Khối Running Header (Đầu trang lẻ):**

   * Căn sát lề phải vùng nội dung: `1.2 Solving Physics Problems` (`8.2pt`, `Regular`) + khoảng trống `10pt` + `3` (`10.5pt`, `Bold`).

   * Vẽ đường kẻ ngang `0.5pt` màu `#B8C2CC` bên dưới.

2. **Khối Hộp Chiến Lược Đơn Cột (`Single-Column Problem-Solving Strategy 1.1`):**

   * *Lớp 1 (Nền & Khung viền):* Vẽ hình chữ nhật rộng `100%` cột nội dung chính (`~110mm`), cao tự động ôm trọn nội dung 4 bước (`~126mm`), đổ nền `#EBF5F8`, kẻ viền nét liền `0.75pt` màu `#8FBED1`.

   * *Lớp 2 (Thanh tiêu đề đỉnh hộp):* Đổ mảng màu `#1B5E80` ở trên cùng (`padding: 5pt 10pt`), đặt dòng chữ trắng `Problem-Solving Strategy 1.1` (`Bold`, `9.5pt`) + `Solving Physics Problems` (`Regular`, `9.5pt`).

   * *Lớp 3 (Vùng đệm & 4 khối bước giải xếp dọc):* Thiết lập `padding: 10pt`; xếp dọc 4 đoạn văn bản Serif `9.3pt` căn đều hai bên (`margin-bottom: 6pt` giữa các đoạn):

     * Đoạn 1: `IDENTIFY` (`#E03C1F`, `Bold`, `UPPERCASE`) + *`the relevant concepts:`* + 15 dòng hướng dẫn xác định khái niệm và biến mục tiêu (`target variable`).

     * Đoạn 2: `SET UP` (`#E03C1F`, `Bold`, `UPPERCASE`) + *`the problem:`* + 4 dòng hướng dẫn chọn phương trình và phác thảo hình vẽ.

     * Đoạn 3: `EXECUTE` (`#E03C1F`, `Bold`, `UPPERCASE`) + *`the solution:`* + 5 dòng hướng dẫn liệt kê đại lượng đã biết/chưa biết và giải toán.

     * Đoạn 4: `EVALUATE` (`#E03C1F`, `Bold`, `UPPERCASE`) + *`your answer:`* + 8 dòng hướng dẫn kiểm tra tính hợp lý vật lý của kết quả.

3. **Khối Sơ Đồ Đối Chiếu Cột Lề (`Figure 1.2` ở cột phải `31.0%`):**

   * Đặt ở nửa dưới cột lề phải, căn thẳng đáy với dòng cuối cùng của cột văn bản bên trái.

   * Cấu tạo từ trên xuống: Chú thích tổng `1.2 To simplify the analysis...` $\rightarrow$ Tiểu khung `(a)` (quả bóng thực tế kèm 4 nhóm nhãn chú thích) $\rightarrow$ khoảng cách `12pt` $\rightarrow$ Tiểu khung `(b)` (chất điểm đỏ kèm 3 nhãn chú thích tối giản).

4. **Khối Chân Trang (`Page Footer`):**

   * Đặt sát lề dưới cùng: dòng bản quyền `Copyright © Pearson Australia (a division of Pearson Australia Group Pty Ltd) 2011-9781442517110 - Young/University Physics 1st edition` cỡ `6.8pt`.

## 7. DESIGN TOKENS TÓM TẮT (Sẵn sàng tái sử dụng)

```
design_tokens:
  layout:
    aspect_ratio: "0.77:1"
    main_col_width: "65.5%"
    margin_col_width: "31.0%"
    column_gutter: "3.5%"
    strategy_box_width: "100% of main_col"
    strategy_box_columns: 1
  spacing:
    margin_top_bottom: "42pt"
    margin_inner: "36pt"
    margin_outer: "38pt"
    strategy_margin_vertical: "13pt"
    strategy_header_padding: "5pt 10pt"
    strategy_body_padding: "10pt"
    strategy_step_gap: "6pt"
  colors:
    bg_page: "#FFFFFF"
    strategy_bg: "#EBF5F8"
    strategy_header_bg: "#1B5E80"
    strategy_border: "#8FBED1"
    brand_primary: "#0F3D5E"
    brand_accent_red: "#E03C1F"
    ink_body: "#1A1A1A"
    ink_muted: "#475569"
    stroke_header_rule: "#B8C2CC"
  typography:
    font_serif: "Minion Pro, Garamond, Times New Roman, serif"
    font_sans: "Helvetica Neue, Frutiger, Arial, sans-serif"
    scale_subhead: "1.12x"
    scale_body: "1.00x"
    scale_strategy_header: "0.95x"
    scale_strategy_body: "0.93x"
    scale_step_label: "0.90x"
    scale_caption: "0.85x"
    scale_footer: "0.68x"
  radii:
    sharp: "0px"
  strokes:
    header_rule: "0.5pt"
    strategy_border: "0.75pt"
    leader_line: "0.5pt"
    vector_arrow: "1.3pt"
    style: "solid"


```
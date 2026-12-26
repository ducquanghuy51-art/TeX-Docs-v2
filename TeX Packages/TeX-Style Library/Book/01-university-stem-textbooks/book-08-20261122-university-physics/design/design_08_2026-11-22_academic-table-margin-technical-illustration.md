# ĐẶC TẢ KỸ THUẬT THIẾT KẾ (DESIGN SPECIFICATION)

**Tài liệu gốc:** `table.pdf` (Trang 9 – Trang lẻ, Mục `1.5 Uncertainty and Significant Figures`, Bảng `Table 1.1 Using Significant Figures` và Hình minh họa kỹ thuật `Figure 1.8`) — *University Physics 1st edition*, Pearson Australia.

## 1. TỔNG QUAN PHONG CÁCH & CẢM QUAN THỊ GIÁC (Aesthetic & Vibe)

* **Trường phái thiết kế:** Sách giáo khoa khoa học – kỹ thuật đại học chuẩn biên tập hiện đại (Pearson Academic Data & Pedagogy Grid). Thiết kế kết hợp **bảng quy tắc toán học có phân tầng màu nền hàng (Zebra-tinted Academic Table)** ở phần đầu cột chính với **minh họa kỹ thuật giải thích bằng đường dẫn chấm bi (Annotated Vector Illustration)** đặt ở nửa dưới cột lề ngoài (`Margin Column`).

* **Tỷ lệ khung hình & Mật độ thông tin:** Khổ trang dọc tỷ lệ `~0.77:1` (`~210mm × 275mm`). Mật độ thông tin trung bình – cao (`~68%–72%` diện tích chứa bảng dữ liệu, đoạn văn lý thuyết và hình vẽ minh họa đo lường; `~28%–32%` khoảng trắng).

* **3 Từ khóa cốt lõi định hình bản sắc:** *Trình bày bảng mạch lạc – Chú thích trực quan – Cân đối cột lề*.

## 2. BỐ CỤC & HỆ THỐNG LƯỚI (Layout & Spatial Grid)

Trang `9` (trang lẻ) sử dụng **Lưới 2 cột bất đối xứng tiêu chuẩn (Asymmetric 2-Column Textbook Grid)**:

* **Phân vùng theo chiều dọc (Vertical Zones):**

  1. **Running Header (Đầu trang chạy):** Chiếm `~4.0%` chiều cao trang ở mép trên cùng (`1.5 Uncertainty and Significant Figures 9` căn phải).

  2. **Vùng Nội Dung 2 Cột Bất Đối Xứng (`~92.0%` chiều cao trang):**

     * *Cột Nội Dung Chính (Bên trái – `~65.5%` chiều rộng vùng nội dung, `~110mm`):*

       * *Phần trên (`~28%` chiều cao trang):* Khối bảng `Table 1.1 Using Significant Figures` chiếm `100%` chiều rộng cột chính, kết thúc bằng dòng ghi chú `Note: In this book...`.

       * *Phần dưới (`~64%` chiều cao trang):* 5 đoạn văn lý thuyết tiếp nối nhau giải thích quy tắc chữ số có nghĩa, ký hiệu khoa học và sự khác biệt giữa độ chụm (`precision`) và độ chính xác (`accuracy`).

     * *Khe cột (Column Gutter):* Chiếm `~3.5%` (`~16pt`).

     * *Cột Lề Ngoài (Bên phải – `~31.0%` chiều rộng vùng nội dung, `~52mm`):*

       * *Nửa trên (`~42%` chiều cao cột lề):* Để trống hoàn toàn (`Whitespace breathing room`) ngang tầm với `Table 1.1` và đoạn mở đầu.

       * *Nửa dưới (`~50%` chiều cao cột lề):* Đặt trọn vẹn cụm minh họa `Figure 1.8` (tiêu đề hình + hình vẽ bàn tay đo chu vi/đường kính hình tròn bằng thước dây + 2 dòng chú thích dẫn chỉ số màu xanh).

  3. **Running Footer (Chân trang bản quyền):** Chiếm `~4.0%` chiều cao trang ở đáy trang.

* **Cấu trúc lưới nội bộ của `Table 1.1`:**

  * Chia làm **2 cột dữ liệu** theo tỷ lệ chiều rộng bất đối xứng: Cột 1 (`Mathematical Operation`) chiếm `~32%` chiều rộng bảng; Cột 2 (`Significant Figures in Result`) chiếm `~68%` chiều rộng bảng.

  * Chia theo chiều dọc gồm **1 hàng tiêu đề bảng (`Header Row`)** + **2 hàng nội dung quy tắc (`Body Rows`)** + **1 dải ghi chú đáy bảng (`Table Note`)**.

* **Khoảng cách chuẩn (Spacing Rhythm):**

  * Lề trang (Margins): Trên/Dưới `~38pt`; Lề gáy (Trái) `~36pt`; Lề ngoài (Phải) `~38pt`.

  * Khoảng cách dưới `Table 1.1` trước khi vào văn bản chính: `~14pt`.

  * Khoảng đệm bên trong từng ô bảng (`Cell Padding`): `~6pt–8pt` trên/dưới, `~8pt` trái/phải.

## 3. HỆ THỐNG MÀU SẮC NGỮ NGHĨA (Semantic Color Palette)

| Vai trò ngữ nghĩa | Tên gọi mô tả | Mã HEX ước lượng | Tỷ lệ diện tích (%) | Vị trí & Cách sử dụng | 
| ----- | ----- | ----- | ----- | ----- | 
| Màu nền chính (Background) | Trắng trang giấy chuẩn | `#FFFFFF` | \~`68%` | Nền toàn bộ trang sách và nền vùng minh họa `Figure 1.8` | 
| Màu nền tiêu đề bảng (Surface Table Header) | Xanh dương đậm (Deep Slate Blue) | `#1B5E80` | \~`2.5%` | Nền hàng tiêu đề trên cùng của `Table 1.1` (`Mathematical Operation` \| `Significant Figures in Result`) | 
| Màu nền hàng bảng 1 (Surface Row Odd) | Xanh ngọc băng rất nhạt (Pale Ice Cyan) | `#EBF5F8` | \~`5%` | Nền hàng dữ liệu thứ nhất (`Multiplication or division`) của `Table 1.1` | 
| Màu nền hàng bảng 2 (Surface Row Even) | Xanh xám băng nhạt hơn (Ultra-Light Tint) | `#F5FAFC` | \~`4%` | Nền hàng dữ liệu thứ hai (`Addition or subtraction`) tạo phân tầng hàng xen kẽ | 
| Màu chủ đạo (Primary) | Xanh Navy học thuật (Pearson Blue) | `#0F3D5E` | \~`2%` | Nhãn `Table 1.1` và số hiệu hình `1.8` in đậm | 
| Màu nhấn chú thích (Accent Cyan-Blue) | Xanh dương sáng kỹ thuật (Process Blue) | `#0077B6` | \~`2%` | Dòng chữ giải thích bên dưới `Figure 1.8` (*"The measured values have only three..."*) và 2 đường mũi tên chấm bi cong chỉ vào số đo `424 mm`, `135 mm` | 
| Màu minh họa vật thể (Illustration Ochre & Terracotta) | Vàng thước dây (`#F6C884`) & Nâu hồng khối trụ (`#D69E8E`) | `#F6C884` / `#D69E8E` | \~`3.5%` | Thước dây đo màu vàng nhạt có vạch chia đen và khối đĩa tròn màu nâu hồng trong `Figure 1.8` | 
| Màu trung tính minh họa (Illustration Grey) | Xám nhạt (`#E2E8F0`) | `#E2E8F0` | \~`2.5%` | Hai bàn tay phác họa nét mảnh cầm thước dây và đầu mút kim loại của thước | 
| Màu chữ chính (Ink Primary) | Đen than chì | `#1A1A1A` | \~`9.5%` | Văn bản lý thuyết chính, nội dung trong các ô bảng, phương trình ví dụ và nhãn số đo `424 mm`, `135 mm` | 
| Màu đường kẻ / Viền (Stroke) | Xanh bạc nhạt / Đen mảnh | `#8FBED1` | \~`1%` | Đường kẻ phân cách các hàng trong `Table 1.1` (`#8FBED1`), viền nét vẽ tay (`#334155`, `0.5pt`) và Running Header Rule (`#B8C2CC`) | 

## 4. HỆ THỐNG KIỂU CHỮ & PHÂN CẤP VĂN BẢN (Typography Hierarchy)

* **Phân loại kiểu chữ:** Kết hợp **Sans-serif hiện đại** (cho tiêu đề bảng `Table 1.1`, toàn bộ nội dung bên trong bảng, chú thích hình `Figure 1.8`, nhãn kích thước `424 mm` / `135 mm` và Running Header) với **Serif cổ điển & Font Toán học** (cho văn bản lý thuyết chính và phương trình đại số).

* **Thông số từng cấp độ (lấy chữ nội dung chính làm chuẩn `1.0x` = `~10pt`):**

  * **Cấp 1 – Tiêu đề bảng (`Table 1.1 Using Significant Figures`):** Sans-serif, cỡ `~0.95x` (`9.5pt`), nhãn `Table 1.1` in `Bold` màu `#0F3D5E`, tên bảng `Using Significant Figures` in `Bold` màu `#1A1A1A`, căn trái ngay trên hàng tiêu đề bảng.

  * **Cấp 2 – Tiêu đề cột bảng (`Mathematical Operation`, `Significant Figures in Result`):** Sans-serif `Bold`, cỡ `~0.88x` (`8.8pt`), `Title Case`, chữ trắng `#FFFFFF` trên nền `#1B5E80`, căn trái.

  * **Cấp 3 – Nội dung ô bảng & Ví dụ trong bảng (`Multiplication or division`, `Example: (0.745 × 2.2)/3.885 = 0.42`):** Sans-serif `Regular`, cỡ `~0.85x` (`8.5pt`), `Leading: 1.25`, căn trái. Từ khóa `Example:` dùng `Italic` hoặc `Regular` cùng cỡ; các chữ số làm tròn kết quả (`0.42`, `5.45 × 10^4`, `153.6`) đặt cuối mỗi dòng ví dụ.

  * **Cấp 4 – Ghi chú cuối bảng (`Note: In this book we will usually give numerical values with three significant figures.`):** Sans-serif, cỡ `~0.82x` (`8.2pt`), từ `Note:` in `Bold`, phần nội dung `Regular`, màu `#1A1A1A`.

  * **Cấp 5 – Văn bản lý thuyết chính (Main Body Copy):** Serif `Regular`, cỡ `1.0x` (`10pt`), `Leading: 1.35`, căn đều hai bên (`Justified`), thụt đầu dòng đoạn mới `~14pt`.

  * **Cấp 6 – Phương trình hiển thị (`384 000 000 m = 3.84 × 10^8 m`):** Font Toán học Serif, cỡ `~0.98x` (`9.8pt`), thụt lề trái `~24pt` so với mép cột chính.

  * **Cấp 7 – Chú thích hình cột lề (`1.8 Determining the value of π...` & chú thích xanh dương):** Sans-serif, cỡ `~0.85x` (`8.5pt`), `Leading: 1.24`, căn trái. Số `1.8` in `Bold` màu `#0F3D5E`; đoạn giải thích bên dưới ảnh dùng chữ Sans-serif `Regular` cỡ `~0.82x` (`8.2pt`) màu xanh dương `#0077B6`. Nhãn kích thước `424 mm`, `135 mm` dùng Sans-serif `Regular` cỡ `~0.85x` màu đen `#1A1A1A`.

  * **Cấp 8 – Running Header & Chân trang (`1.5 Uncertainty and Significant Figures 9`):** Số trang `9` dùng Sans-serif `Bold` cỡ `~1.05x` (`10.5pt`); tên mục dùng Sans-serif `Regular` cỡ `~0.82x` (`8.2pt`).

## 5. ĐẶC TẢ HÌNH HỌC, ĐƯỜNG NÉT & ĐỒ HỌA (Geometry, Strokes & Visual Elements)

* **Hình khối & Cấu trúc bảng (`Table 1.1`):**

  * Khung bảng hình chữ nhật góc vuông tuyệt đối (`border-radius: 0px`), chiều rộng `100%` cột nội dung chính (`~110mm`).

  * Không dùng đường kẻ dọc ngăn cách giữa 2 cột dữ liệu (tạo cảm giác thoáng đãng hiện đại); chỉ dùng **đường kẻ ngang mảnh (`0.6pt`, màu `#8FBED1`)** phân tách giữa các hàng và **đường kẻ ngang đậm (`1.0pt`, màu `#1B5E80`)** đóng đáy bảng trước dòng `Note:`.

* **Đặc tả kỹ thuật hình minh họa `Figure 1.8`:**

  * *Khối trụ tròn (Đĩa gỗ/kim loại):* Vẽ phối cảnh trục đo nghiêng (`isometric/elliptical perspective`), mặt trên hình elip tỷ lệ trục `~3.2:1`, tô màu nâu hồng phẳng `#D69E8E`, viền nét mảnh `0.5pt` màu `#475569`.

  * *Thước dây đo lường:* Dải băng màu vàng nhạt `#F6C884` với các vạch chia milimét nét mảnh `0.4pt` màu đen dọc theo mép thước: một đoạn căng ngang qua đường kính mặt trên (`135 mm`) và một đoạn ôm vòng quanh chu vi thành bên (`424 mm`), đầu thước có miếng bịt kim loại màu xám `#CBD5E1`.

  * *Hai bàn tay minh họa:* Vẽ phong cách nét vector mảnh (`0.5pt`, màu `#334155`), tô mảng xám phẳng trung tính `#E2E8F0` để không lấn át màu sắc của thước đo và các đường chỉ dẫn.

  * *Đường chỉ dẫn chấm bi cong (Curved Dotted Callout Arrows):* Hai đường cong Bézier nét chấm tròn (`dotted`, đường kính chấm `~1.0pt`, khoảng cách chấm `~2.0pt`), màu xanh dương `#0077B6`, có đầu mũi tên nhọn nhỏ nối trực tiếp từ đoạn văn chú thích màu xanh bên dưới lên hai con số `424 mm` và `135 mm`.

* **Hiệu ứng chiều sâu:** Hoàn toàn phẳng (`flat` `100%`), không đổ bóng (`no drop shadow`).

## 6. BẢN ĐỒ TÁI TẠO TỪNG THÀNH PHẦN (Component Blueprint)

1. **Khối Bảng Quy Tắc (`Table 1.1 Using Significant Figures` – Đầu cột chính bên trái):**

   * *Bước 1 – Tiêu đề bảng:* Đặt dòng chữ `Table 1.1` (`#0F3D5E`, `Bold`) + `Using Significant Figures` (`#1A1A1A`, `Bold`) căn trái, cách mép trên bảng `~4pt`.

   * *Bước 2 – Hàng tiêu đề (`Header Row`):* Vẽ hình chữ nhật đặc màu `#1B5E80` rộng `100%` cột chính (`~110mm`), cao `~20pt`; chia 2 cột `32%` | `68%`, đặt chữ trắng `Bold` cỡ `8.8pt` (`Mathematical Operation` | `Significant Figures in Result`).

   * *Bước 3 – Hàng dữ liệu 1 (`Multiplication or division`):* Nền `#EBF5F8`, đệm `7pt 8pt`; cột trái ghi tên phép toán; cột phải ghi quy tắc (2 dòng) kèm 2 dòng ví dụ số học bên dưới. Kẻ đường ngang đáy `0.6pt` màu `#8FBED1`.

   * *Bước 4 – Hàng dữ liệu 2 (`Addition or subtraction`):* Nền `#F5FAFC`, đệm `7pt 8pt`; cột trái ghi tên phép toán; cột phải ghi quy tắc (2 dòng) kèm 1 dòng ví dụ cộng trừ bên dưới. Kẻ đường ngang đáy `1.0pt` màu `#1B5E80`.

   * *Bước 5 – Dòng ghi chú (`Table Footer Note`):* Đặt ngay dưới đường kẻ đáy cách `~4pt`, chữ `8.2pt`: `Note:` (`Bold`) + `In this book we will usually give numerical values with three significant figures.` (`Regular`).

2. **Khối Minh Họa Kỹ Thuật Cột Lề (`Figure 1.8` – Nửa dưới cột phải `31.0%`):**

   * *Lớp 1 (Tiêu đề hình):* Đặt ở trên cùng khối hình: `1.8 Determining the value of π from the circumference and diameter of a circle.` (`8.5pt`, căn trái).

   * *Lớp 2 (Hình vẽ vector đo lường):* Vẽ khối trụ tròn `#D69E8E`, hai bàn tay `#E2E8F0` giữ thước dây `#F6C884`, kèm 2 đường gióng thẳng đứng mảnh `0.5pt` chỉ ra số đo `424 mm` (ở đáy) và `135 mm` (ở mép phải).

   * *Lớp 3 (Chú thích giải thích & Mũi tên chấm bi):* Đặt đoạn văn màu xanh dương `#0077B6` (`8.2pt`) bên dưới hình vẽ; từ hai vị trí từ khóa trong đoạn văn, vẽ 2 đường cong chấm bi màu `#0077B6` hướng mũi tên lên chạm sát vào nhãn `424 mm` và `135 mm`.

3. **Khối Văn Bản Lý Thuyết & Running Header/Footer:**

   * Văn bản Serif `10pt` chảy liên tục bên dưới `Table 1.1` trong cột trái (`65.5%`), thẳng hàng đáy với dòng cuối của chú thích `Figure 1.8` bên cột phải.

   * Running Header đặt sát mép phải trên cùng (`1.5 Uncertainty and Significant Figures 9`) kèm đường kẻ ngang `0.5pt`; Footer đặt sát mép dưới cùng.

## 7. DESIGN TOKENS TÓM TẮT (Sẵn sàng tái sử dụng)

```
design_tokens:
  layout:
    aspect_ratio: "0.77:1"
    main_col_width: "65.5%"
    margin_col_width: "31.0%"
    column_gutter: "3.5%"
    table_col_1_width: "32%"
    table_col_2_width: "68%"
  spacing:
    margin_top_bottom: "38pt"
    margin_inner: "36pt"
    margin_outer: "38pt"
    table_margin_bottom: "14pt"
    table_cell_padding: "7pt 8pt"
    equation_indent_left: "24pt"
  colors:
    bg_page: "#FFFFFF"
    table_header_bg: "#1B5E80"
    table_row_odd_bg: "#EBF5F8"
    table_row_even_bg: "#F5FAFC"
    brand_primary: "#0F3D5E"
    accent_callout_blue: "#0077B6"
    illus_ruler_ochre: "#F6C884"
    illus_cylinder_terracotta: "#D69E8E"
    illus_hand_grey: "#E2E8F0"
    ink_body: "#1A1A1A"
    stroke_table_rule: "#8FBED1"
  typography:
    font_serif: "Minion Pro, Garamond, Times New Roman, serif"
    font_sans: "Helvetica Neue, Frutiger, Arial, sans-serif"
    scale_body: "1.00x"
    scale_table_title: "0.95x"
    scale_table_header: "0.88x"
    scale_table_cell: "0.85x"
    scale_caption: "0.85x"
    scale_table_note: "0.82x"
  radii:
    sharp: "0px"
  strokes:
    header_rule: "0.5pt"
    illus_outline: "0.5pt"
    table_row_rule: "0.6pt"
    table_bottom_rule: "1.0pt"
    callout_dotted_arrow: "1.0pt dotted"
    style: "solid"

```
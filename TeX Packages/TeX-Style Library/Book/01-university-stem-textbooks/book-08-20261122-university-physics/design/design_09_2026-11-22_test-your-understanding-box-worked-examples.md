# ĐẶC TẢ KỸ THUẬT THIẾT KẾ (DESIGN SPECIFICATION)

**Tài liệu gốc:** `test-your-understanding_box.pdf` (Trang 10 – Trang chẵn, `Example 1.3`, khối kiểm tra nhanh `Test Your Understanding of Section 1.5`, mục `1.6 Estimates and Orders of Magnitude` và `Example 1.4`) — *University Physics 1st edition*, Pearson Australia.

## 1. TỔNG QUAN PHONG CÁCH & CẢM QUAN THỊ GIÁC (Aesthetic & Vibe)

* **Trường phái thiết kế:** Sách giáo khoa vật lý đại học chuẩn biên tập sư phạm hiện đại (Pearson Academic Pedagogy Grid). Trang này minh họa **nhịp chuyển đổi bố cục linh hoạt theo chiều dọc (Vertical Rhythm Switching)**: xen kẽ các **khối ví dụ giải mẫu toàn chiều rộng 2 cột (`Full-Width 2-Column Worked Examples`)** với **dải kiểm tra nhanh toàn chiều rộng (`Full-Width Concept Check Band`)** và **vùng lý thuyết cột chính truyền thống (`Asymmetric Main Column`)**.

* **Tỷ lệ khung hình & Mật độ thông tin:** Khổ trang dọc tỷ lệ `~0.77:1` (`~210mm × 275mm`). Mật độ thông tin trung bình – cao (`~70%–74%` diện tích chứa nội dung ví dụ, câu hỏi trắc nghiệm kiểm tra hiểu bài và lý thuyết ước lượng; `~26%–30%` khoảng trắng).

* **3 Từ khóa cốt lõi định hình bản sắc:** *Chuyển nhịp linh hoạt – Đánh giá tức thì – Cân đối trục cột*.

## 2. BỐ CỤC & HỆ THỐNG LƯỚI (Layout & Spatial Grid)

Trang `10` (trang chẵn) tổ chức không gian theo **4 băng ngang phân tầng (4 Horizontal Layout Bands)** trên nền lưới phản chiếu trang chẵn:

1. **Running Header (Đầu trang chạy – Trang chẵn):** Chiếm `~4.0%` chiều cao trang (`10 CHAPTER 1 Units, Physical Quantities and Vectors` căn trái).

2. **Băng 1 – Ví Dụ Giải Mẫu 2 Cột (`Example 1.3` Full-Width Container):** Chiếm `~33%` chiều cao trang, mở rộng `100%` chiều rộng vùng nội dung (`~174mm`), chia bên trong thành **2 cột bằng nhau** (`~48.5%` mỗi cột, khe cột `3.0%`).

3. **Băng 2 – Khối Kiểm Tra Nhanh (`Test Your Understanding of Section 1.5` Callout Band):** Chiếm `~9%` chiều cao trang, mở rộng `100%` chiều rộng vùng nội dung (`~174mm`), trình bày **1 cột văn bản toàn chiều rộng** tạo điểm ngắt nhịp thị giác rõ rệt giữa phần ví dụ trước đó và mục lý thuyết mới.

4. **Băng 3 – Mục Lý Thuyết Mới (`1.6 Estimates and Orders of Magnitude` Asymmetric Zone):** Chiếm `~20%` chiều cao trang, quay về **lưới cột bất đối xứng chuẩn** của trang chẵn:

   * *Cột Lề Ngoài (Bên trái – `~31.0%` rộng):* Để trống hoàn toàn (`Whitespace breathing room`) để làm nổi bật tiêu đề mục `1.6` và tạo sự phân tách với ví dụ kế tiếp.

   * *Cột Nội Dung Chính (Bên phải – `~65.5%` rộng):* Chứa tiêu đề mục `1.6 Estimates and Orders of Magnitude` và 2 đoạn văn mở đầu.

5. **Băng 4 – Ví Dụ Giải Mẫu 2 Cột (`Example 1.4` Full-Width Container):** Chiếm `~30%` chiều cao trang, mở rộng trở lại `100%` chiều rộng vùng nội dung (`~174mm`) với cấu trúc chia đôi **2 cột bằng nhau** (`~48.5%` mỗi cột).

6. **Running Footer (Chân trang bản quyền):** Chiếm `~4.0%` chiều cao trang ở đáy trang.

* **Khoảng cách chuẩn (Spacing Rhythm):**

  * Lề trang (Margins): Trên/Dưới `~38pt`; Lề ngoài (Trái – trang chẵn) `~38pt`; Lề gáy (Phải – trang chẵn) `~36pt`.

  * Khoảng cách giữa các băng lớn (`Example 1.3` $\rightarrow$ `Test Your Understanding` $\rightarrow$ `Section 1.6` $\rightarrow$ `Example 1.4`): `~12pt–16pt`.

  * Khoảng đệm bên trong khối `Test Your Understanding`: `~8pt` trên/dưới, `~10pt` trái/phải.

## 3. HỆ THỐNG MÀU SẮC NGỮ NGHĨA (Semantic Color Palette)

| Vai trò ngữ nghĩa | Tên gọi mô tả | Mã HEX ước lượng | Tỷ lệ diện tích (%) | Vị trí & Cách sử dụng | 
| ----- | ----- | ----- | ----- | ----- | 
| Màu nền chính (Background) | Trắng trang giấy chuẩn | `#FFFFFF` | \~`68%` | Nền toàn bộ trang sách, nền mục `1.6` và nền bên trong `Example 1.3`, `Example 1.4` | 
| Màu nền khối kiểm tra (Surface Concept Check) | Xanh ngọc băng nhạt / Xám xanh nhạt | `#EBF5F8` | \~`7%` | Nền phủ toàn chiều rộng bên trong dải hộp `Test Your Understanding of Section 1.5` | 
| Màu chủ đạo (Primary) | Xanh Navy học thuật (Pearson Blue) | `#0F3D5E` | \~`3.5%` | Nhãn `Example 1.3`, `Example 1.4`, nhãn `SOLUTION`, tiêu đề `Test Your Understanding of Section 1.5`, mã mục `1.6` và huy hiệu `(MP)` | 
| Màu nhấn (Accent Red-Orange) | Đỏ cam Pearson (Vermilion) | `#E03C1F` | \~`1.5%` | Các nhãn bước giải `IDENTIFY AND SET UP:`, `EXECUTE:`, `EVALUATE:` trong cả 2 ví dụ | 
| Màu chữ chính (Ink Primary) | Đen than chì | `#1A1A1A` | \~`18%` | Nội dung đề bài, lời giải chi tiết, phương trình vật lý, câu hỏi trắc nghiệm và văn bản mục `1.6` | 
| Màu chữ phụ / Running Header (Ink Muted) | Xám trung tính đậm | `#475569` | \~`1%` | Tiêu đề đầu trang chạy `CHAPTER 1...` và dòng bản quyền chân trang | 
| Màu đường kẻ / Viền (Stroke) | Xám bạc / Xanh nhạt | `#8FBED1` | \~`1%` | Đường kẻ ngang phân tách đầu/cuối `Example 1.3`, `1.4` (`#0F3D5E`), đường kẻ khung `Test Your Understanding` (`#8FBED1`) và Running Header (`#B8C2CC`) | 

## 4. HỆ THỐNG KIỂU CHỮ & PHÂN CẤP VĂN BẢN (Typography Hierarchy)

* **Phân loại kiểu chữ:** Kết hợp **Sans-serif hiện đại** (cho tiêu đề mục `1.6`, tiêu đề ví dụ `Example 1.3`–`1.4`, nhãn `SOLUTION`, các bước giải `IDENTIFY`–`EVALUATE`, nhãn `Test Your Understanding...`, huy hiệu `(MP)` và Running Header) với **Serif cổ điển & Font Toán học** (cho đoạn văn lý thuyết, đề bài, lời giải, phương trình đại số và nội dung câu hỏi trắc nghiệm).

* **Thông số từng cấp độ (lấy chữ nội dung lý thuyết làm chuẩn `1.0x` = `~10pt`):**

  * **Cấp 1 – Tiêu đề mục chính (`1.6 Estimates and Orders of Magnitude`):** Sans-serif `Bold`, cỡ `~1.35x–1.40x` (`13.5pt–14pt`), `Title Case`, mã `1.6` màu `#0F3D5E` cách tên mục `~8pt`.

  * **Cấp 2 – Tiêu đề ví dụ (`Example 1.3 Significant figures in multiplication`, `Example 1.4 An order-of-magnitude estimate`):** Sans-serif, cỡ `~1.0x` (`10pt`), nhãn `Example 1.3` in `Bold` màu `#0F3D5E`, tên ví dụ in `Bold` màu `#1A1A1A`, đi kèm huy hiệu `(MP)` căn sát mép phải.

  * **Cấp 3 – Tiêu đề khối kiểm tra nhanh (`Test Your Understanding of Section 1.5`):** Sans-serif `Bold`, cỡ `~0.95x` (`9.5pt`), `Title Case`, màu `#0F3D5E`, đặt ngay đầu đoạn văn cùng hàng với câu hỏi.

  * **Cấp 4 – Nhãn quy trình giải (`SOLUTION`, `IDENTIFY AND SET UP:`, `EXECUTE:`, `EVALUATE:`):** Sans-serif `Bold`, cỡ `~0.88x–0.90x` (`8.8pt–9.0pt`), `UPPERCASE`, `Tracking: +0.05em`. `SOLUTION` dùng màu `#0F3D5E`; các bước giải dùng màu đỏ cam `#E03C1F`.

  * **Cấp 5 – Văn bản lý thuyết chính (`Section 1.6 Body Copy`):** Serif `Regular`, cỡ `1.0x` (`10pt`), `Leading: 1.35`, căn đều hai bên (`Justified`), thụt đầu dòng đoạn mới `~14pt`.

  * **Cấp 6 – Nội dung ví dụ & Câu hỏi `Test Your Understanding`:** Serif `Regular`, cỡ `~0.92x–0.95x` (`9.2pt–9.5pt`), `Leading: 1.28`, căn đều hai bên (`Justified`). Các phương án trắc nghiệm nội tuyến `(i)`, `(ii)`, `(iii)`, `(iv)`, `(v)` dùng kiểu chữ thường hoặc in nghiêng nhẹ đồng bộ dòng chảy văn bản.

  * **Cấp 7 – Phương trình hiển thị (`Display Equations` trong `Example 1.3`):** Font Toán học Serif, cỡ `~0.95x` (`9.5pt`), căn giữa hoặc thụt lề trong cột, xếp thẳng hàng các dấu `=` theo trục dọc qua 4 bước biến đổi lũy thừa.

  * **Cấp 8 – Running Header & Chân trang (`10 CHAPTER 1...`):** Số trang `10` dùng Sans-serif `Bold` cỡ `~1.05x` (`10.5pt`); tên chương dùng Sans-serif `Regular` cỡ `~0.82x` (`8.2pt`); bản quyền chân trang cỡ `~0.68x` (`6.8pt`).

## 5. ĐẶC TẢ HÌNH HỌC, ĐƯỜNG NÉT & ĐỒ HỌA (Geometry, Strokes & Visual Elements)

* **Hình khối & Bo góc:**

  * **Khối `Test Your Understanding of Section 1.5`:** Hình chữ nhật ngang góc vuông tuyệt đối (`border-radius: 0px`), chiều rộng `100%` vùng nội dung (`~174mm`), chiều cao `~24mm` (ôm trọn 4 dòng văn bản), nền `#EBF5F8`, giới hạn trên và dưới bằng 2 đường kẻ ngang nét liền `0.75pt` màu `#8FBED1` (không viền trái/phải, tạo cảm giác một dải băng nhẹ nhàng xuyên suốt chiều rộng trang).

  * **Khung Ví Dụ (`Example 1.3` & `Example 1.4`):** Không đóng khung kín; mở đầu bằng đường kẻ ngang `1.2pt` màu `#0F3D5E` dài `100%` chiều rộng vùng nội dung ở cạnh trên và kết thúc bằng đường kẻ ngang `0.75pt` màu `#0F3D5E` ở cạnh dưới.

* **Hệ thống đường kẻ & Chi tiết vi mô:**

  * *Running Header Rule:* Đường kẻ ngang mảnh `0.5pt`, nét liền `solid`, màu `#B8C2CC` kéo dài toàn bộ chiều rộng vùng nội dung.

  * *Huy hiệu `(MP)` (MasteringPhysics Badge):* Nằm ở góc trên bên phải của khối `Example 1.3` (cùng dòng với tiêu đề ví dụ), chữ `MP` in đậm màu `#0F3D5E` nằm trong đường viền oval/ngoặc tròn mảnh `0.6pt`.

  * **Hiệu ứng chiều sâu:** Hoàn toàn phẳng (`flat` `100%`), không đổ bóng (`no drop shadow`).

## 6. BẢN ĐỒ TÁI TẠO TỪNG THÀNH PHẦN (Component Blueprint)

1. **Khối Running Header (Đầu trang chẵn – Trang `10`):**

   * Căn sát lề trái: `10` (`10.5pt`, `Bold`) + khoảng trống `10pt` + `CHAPTER 1` (`8.2pt`, `Bold`) + `Units, Physical Quantities and Vectors` (`8.2pt`, `Regular`).

   * Vẽ đường kẻ ngang `0.5pt` màu `#B8C2CC` bên dưới.

2. **Khối Ví Dụ Giải Mẫu 2 Cột (`Example 1.3` – Băng 1, Rộng `100%`):**

   * *Đỉnh khối:* Đường kẻ ngang `1.2pt` màu `#0F3D5E` (`width: 100%`) $\rightarrow$ tiêu đề `Example 1.3 Significant figures in multiplication` căn trái + huy hiệu `(MP)` căn sát mép phải.

   * *Thân khối 2 cột (`48.5%` | `3.0%` | `48.5%`):*

     * *Cột trái:* Đề bài tính năng lượng nghỉ $E = mc^2$ $\rightarrow$ nhãn `SOLUTION` (`#0F3D5E`) $\rightarrow$ `IDENTIFY AND SET UP:` (`#E03C1F`) $\rightarrow$ `EXECUTE:` với chuỗi 4 dòng phương trình nhân số mũ khoa học thẳng hàng dấu `=`.

     * *Cột phải:* Tiếp nối phần làm tròn 3 chữ số có nghĩa ($E = 8.19 \times 10^{-14}\text{ J}$) $\rightarrow$ `EVALUATE:` so sánh năng lượng nghỉ electron với năng lượng phản ứng hóa học ($10^{-19}\text{ J}$).

   * *Đáy khối:* Đường kẻ ngang kết thúc `0.75pt` màu `#0F3D5E`.

3. **Khối Kiểm Tra Nhanh (`Test Your Understanding of Section 1.5` – Băng 2, Rộng `100%`):**

   * *Lớp 1 (Nền & Viền):* Dải chữ nhật rộng `100%` vùng nội dung (`~174mm`), nền `#EBF5F8`, kẻ 2 đường ngang song song `0.75pt` màu `#8FBED1` ở cạnh trên và cạnh dưới.

   * *Lớp 2 (Văn bản 1 cột):* Đệm trong `8pt 10pt`; mở đầu bằng nhãn `Test Your Understanding of Section 1.5` (`Bold`, `9.5pt`, `#0F3D5E`), nối tiếp ngay trên cùng dòng bởi câu hỏi trắc nghiệm 5 lựa chọn `(i)`–`(v)` về chữ số có nghĩa khi tính khối lượng riêng.

4. **Khối Mục Lý Thuyết Cột Lệch Phải (`1.6 Estimates and Orders of Magnitude` – Băng 3):**

   * *Cột trái (`31.0%` rộng):* Giữ khoảng trắng trống hoàn toàn.

   * *Cột phải (`65.5%` rộng):* Tiêu đề `1.6 Estimates and Orders of Magnitude` (`13.8pt`, `Bold`) $\rightarrow$ 2 đoạn văn giải thích phương pháp ước lượng bậc độ lớn (*back-of-the-envelope calculations* của Enrico Fermi) và dẫn chiếu các bài tập `1.18`–`1.29`.

5. **Khối Ví Dụ Giải Mẫu 2 Cột (`Example 1.4` – Băng 4, Rộng `100%`):**

   * Mở rộng lại toàn chiều rộng `100%` với đường kẻ ngang mở đầu `1.2pt` màu `#0F3D5E`, chia 2 cột: cột trái trình bày đề bài vali chứa 1 tỷ đô la vàng và phần `IDENTIFY, SET UP, AND EXECUTE:`; cột phải hoàn tất phép ước lượng thể tích ($10\text{ m}^3$) và mục `EVALUATE:`, khép lại bằng đường kẻ ngang đáy `0.75pt` trước phần chân trang bản quyền.

## 7. DESIGN TOKENS TÓM TẮT (Sẵn sàng tái sử dụng)

```
design_tokens:
  layout:
    aspect_ratio: "0.77:1"
    full_span_width: "100%"
    example_inner_cols: 2
    example_col_width: "48.5%"
    example_col_gutter: "3.0%"
    section_margin_col_width: "31.0%"
    section_main_col_width: "65.5%"
  spacing:
    margin_top_bottom: "38pt"
    margin_outer_even: "38pt"
    margin_inner_even: "36pt"
    band_gap_vertical: "14pt"
    tyu_box_padding: "8pt 10pt"
  colors:
    bg_page: "#FFFFFF"
    tyu_band_bg: "#EBF5F8"
    tyu_band_rule: "#8FBED1"
    brand_primary: "#0F3D5E"
    brand_accent_red: "#E03C1F"
    ink_body: "#1A1A1A"
    ink_muted: "#475569"
    stroke_header_rule: "#B8C2CC"
  typography:
    font_serif: "Minion Pro, Garamond, Times New Roman, serif"
    font_sans: "Helvetica Neue, Frutiger, Arial, sans-serif"
    scale_section_h1: "1.38x"
    scale_example_title: "1.00x"
    scale_body: "1.00x"
    scale_tyu_title: "0.95x"
    scale_example_body: "0.93x"
    scale_step_label: "0.89x"
  radii:
    sharp: "0px"
  strokes:
    header_rule: "0.5pt"
    tyu_band_border: "0.75pt"
    example_bottom_rule: "0.75pt"
    example_top_rule: "1.2pt"
    style: "solid"


```
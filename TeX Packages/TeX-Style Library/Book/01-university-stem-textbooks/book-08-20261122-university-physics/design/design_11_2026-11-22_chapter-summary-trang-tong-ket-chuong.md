# ĐẶC TẢ KỸ THUẬT THIẾT KẾ (DESIGN SPECIFICATION)

**Tài liệu gốc:** `chapter-summary_page.pdf` (Trang 27 – Trang lẻ, Tổng kết Chương 1 `CHAPTER 1 SUMMARY`) — *University Physics 1st edition*, Pearson Australia.

## 1. TỔNG QUAN PHONG CÁCH & CẢM QUAN THỊ GIÁC (Aesthetic & Vibe)

* **Trường phái thiết kế:** Bảng tổng kết kiến thức chuẩn sách giáo khoa khoa học – kỹ thuật hiện đại (Pearson Summary Matrix), kết hợp **bố cục bảng 2 cột đối chiếu trực quan** (cột trái tóm tắt lý thuyết bằng văn bản + cột phải biểu diễn công thức toán học và sơ đồ vector minh họa tương ứng theo từng hàng ngang).

* **Tỷ lệ khung hình & Mật độ thông tin:** Khổ trang dọc tỷ lệ `~0.77:1` (`~210mm × 275mm`). Mật độ thông tin cao (`~74%–78%` diện tích chứa nội dung lý thuyết, công thức đóng khung/nổi bật và sơ đồ vector; `~22%–26%` khoảng trắng). Toàn bộ trang được bao phủ bởi **nền màu vàng kem ấm (Warm Cream Tint)** để phân biệt trực quan tức thì với các trang lý thuyết nền trắng thông thường.

* **3 Từ khóa cốt lõi định hình bản sắc:** *Hệ thống hóa – Đối chiếu song song – Trực quan toán học*.

## 2. BỐ CỤC & HỆ THỐNG LƯỚI (Layout & Spatial Grid)

* **Cấu trúc phân vùng theo chiều dọc (Vertical Zones):**

  1. **Header Banner (Dải tiêu đề tổng kết chương):** Nằm ở đỉnh trang, chiếm `~7%–8%` chiều cao trang (`CHAPTER 1` + `SUMMARY`).

  2. **Summary Matrix Grid (Lưới 2 cột đối chiếu khái niệm – công thức/hình vẽ):** Chiếm `~88%` chiều cao trang, chia thành các hàng ngang (Rows) tương ứng 7 chủ đề cốt lõi của Chương 1.

  3. **Page Footer (Chân trang số trang & bản quyền):** Chiếm `~4%` chiều cao trang ở đáy trang (số trang `27` ở góc dưới bên phải + dòng bản quyền).

* **Phân chia cột theo chiều ngang (Horizontal 2-Column Split):**

  * **Cột Trái – Cột Khái Niệm Lý Thuyết (Concept Summary Column):** Chiếm `~48%–50%` chiều rộng vùng nội dung, trình bày định nghĩa cô đọng, dẫn chiếu ví dụ (`See Examples 1.1 and 1.2`) và công thức minh họa nhỏ (như quy tắc chữ số có nghĩa).

  * **Khe cột (Column Gutter):** Chiếm `~3%–4%` (`~14pt–18pt`).

  * **Cột Phải – Cột Công Thức & Sơ Đồ Vector (Equations & Visual Diagram Column):** Chiếm `~47%–49%` chiều rộng vùng nội dung, chứa các phương trình đánh số `(1.10)`, `(1.16)`, `(1.18)`, `(1.21)`, `(1.22)`, `(1.27)` đặt cạnh các hình vẽ minh họa vectơ tương ứng.

  * *(Ngoại lệ ở 2 hàng đầu tiên: Mục `Physical quantities and units` có thể trải rộng hoặc ghép cặp với ví dụ minh họa; các mục từ `Scalars, vectors...` trở xuống tuân thủ nghiêm ngặt cấu trúc chia đôi trái – phải).*

* **Khoảng cách chuẩn (Spacing Rhythm):**

  * Lề trang (Margins): Trên `~36pt`, Dưới `~40pt`, Trái/Phải `~38pt`.

  * Khoảng cách giữa các hàng chủ đề (Row Gap): `~12pt–16pt`, được ngăn cách bằng đường kẻ ngang mảnh chạy suốt chiều rộng vùng nội dung.

  * Khoảng đệm bên trong mỗi hàng (Row Vertical Padding): `~8pt–10pt` trên và dưới.

## 3. HỆ THỐNG MÀU SẮC NGỮ NGHĨA (Semantic Color Palette)

| Vai trò ngữ nghĩa | Tên gọi mô tả | Mã HEX ước lượng | Tỷ lệ diện tích (%) | Vị trí & Cách sử dụng | 
| ----- | ----- | ----- | ----- | ----- | 
| Màu nền chính (Background) | Vàng kem nhạt ấm (Warm Cream / Pale Parchment) | `#FDF7D5` | \~`76%` | Phủ toàn bộ nền trang `SUMMARY` (hoặc toàn bộ vùng khung nội dung chính) để tạo nhận diện trang ôn tập | 
| Màu nền phụ / Đỉnh bảng (Surface Header) | Xanh Navy đậm / Đỏ cam nhấn | `#0F3D5E` | \~`3%` | Dải nền hoặc thanh tiêu đề `CHAPTER 1 SUMMARY` ở đầu trang | 
| Màu chủ đạo (Primary) | Xanh Navy học thuật (Pearson Blue) | `#0F3D5E` | \~`4%` | Tiêu đề `SUMMARY`, tên các đầu mục in đậm (`Physical quantities and units:`, `Significant figures:`...) | 
| Màu nhấn 1 (Accent Magenta) | Hồng cánh sen đậm (Vibrant Magenta) | `#C81E78` | \~`2%` | Đánh dấu **các chữ số có nghĩa (Significant figures in magenta)** trong phép tính (`424`, `6750`, `3.14`, `123.62`, `8.9`, `132.5`) và dấu ngoặc nhọn kích thước $R_x, R_y$ | 
| Màu nhấn 2 (Accent Vector Blue) | Xanh dương kỹ thuật (Vector Cyan-Blue) | `#3B82B6` | \~`2%` | Vectơ tổng $\vec{R}$, tích có hướng $\vec{A}\times\vec{B}$ và các yếu tố thành phần trong sơ đồ | 
| Màu nhấn 3 (Accent Vector Ochre/Orange) | Vàng nâu / Cam đất (Vector Ochre & Orange) | `#B57C2A` / `#E68A3E` | \~`2%` | Các vectơ thành phần $\vec{A}$ (`#B57C2A`), $\vec{B}$ (`#E68A3E`), $A_x, A_y, B_x, B_y$ trong hệ tọa độ | 
| Màu chữ chính (Ink Primary) | Đen than chì | `#1A1A1A` | \~`10%` | Nội dung giải thích lý thuyết, công thức toán học và số hiệu phương trình `(1.10)`–`(1.27)` | 
| Màu đường kẻ / Viền (Stroke) | Xám nâu nhạt / Vàng nâu mảnh | `#C8BFA8` | \~`1%` | Đường kẻ ngang phân tách giữa các hàng chủ đề trong bảng tổng kết | 

## 4. HỆ THỐNG KIỂU CHỮ & PHÂN CẤP VĂN BẢN (Typography Hierarchy)

* **Phân loại kiểu chữ:** Kết hợp **Sans-serif hiện đại** (cho tiêu đề trang `CHAPTER 1 SUMMARY`, đầu mục chủ đề in đậm, nhãn trong hình vẽ và số trang) với **Serif cổ điển & Font Toán học** (cho đoạn văn giải thích và hệ thống phương trình đại số/vectơ).

* **Thông số từng cấp độ (lấy chữ nội dung tóm tắt làm chuẩn `1.0x` = `~9.2pt–9.5pt`):**

  * **Cấp 1 – Nhãn chương (`CHAPTER 1`):** Sans-serif `Bold`, cỡ `~1.05x` (`10pt`), `UPPERCASE`, `Tracking: +0.08em`, màu đỏ cam `#E03C1F` hoặc trắng trên nền đậm.

  * **Cấp 2 – Tiêu đề trang (`SUMMARY`):** Sans-serif `Black`/`Bold`, cỡ `~2.2x–2.5x` (`21pt–24pt`), `UPPERCASE`, `Tracking: +0.04em`, màu xanh Navy `#0F3D5E`.

  * **Cấp 3 – Đầu mục chủ đề nội tuyến (`Physical quantities and units:`, `Vector components and vector addition:`...):** Sans-serif `Bold`, cỡ `1.0x` (`9.5pt`), `Sentence case`, đặt ngay đầu đoạn văn và kết thúc bằng dấu hai chấm `:`, màu `#0F3D5E` hoặc `#1A1A1A`.

  * **Cấp 4 – Nội dung giải thích tóm tắt (Body Summary Text):** Serif `Regular`, cỡ `1.0x` (`9.2pt–9.5pt`), `Leading: 1.28`, căn trái hoặc căn đều hai bên; phần dẫn chiếu ví dụ `(See Examples 1.1 and 1.2.)` dùng `Italic` hoặc `Regular` cùng cỡ.

  * **Cấp 5 – Phương trình toán học & Số hiệu công thức (`(1.10)`, `(1.16)`, `(1.27)`):** Font Toán học Serif nghiêng cho biến số ($R_x, A_x, \phi$), chữ thẳng đậm có dấu mũi tên trên đầu cho vectơ ($\vec{A}, \vec{B}, \vec{R}$) và chữ có dấu mũ cho vectơ đơn vị ($\hat{i}, \hat{j}, \hat{k}$); cỡ `~1.0x–1.05x` (`9.5pt–10pt`). Số hiệu phương trình `(1.10)` đặt thẳng hàng ở mép phải cột công thức.

  * **Cấp 6 – Chú thích nhỏ & Nhãn đồ thị (`Significant figures in magenta`, `Magnitude of ...`):** Sans-serif `Regular` / `Italic`, cỡ `~0.82x–0.85x` (`7.8pt–8pt`), màu `#334155`.

  * **Cấp 7 – Số trang & Bản quyền (`27` và `Copyright © Pearson Australia...`):** Số trang Sans-serif `Bold` cỡ `~1.1x` (`10.5pt`) ở góc dưới bên phải; dòng bản quyền Sans-serif `Regular` cỡ `~0.7x` (`6.8pt`).

## 5. ĐẶC TẢ HÌNH HỌC, ĐƯỜNG NÉT & ĐỒ HỌA (Geometry, Strokes & Visual Elements)

* **Hình khối & Vùng nền:**

  * **Vùng nền tổng thể:** Hình chữ nhật phủ toàn bộ vùng nội dung trang với màu nền `#FDF7D5` (góc vuông `0px`), tạo sự đồng nhất thị giác cho trang ôn tập cuối chương.

  * **Sơ đồ vectơ minh họa (5 sơ đồ nhỏ trong cột phải):**

    1. *Sơ đồ cộng vectơ hình bình hành/tam giác (*$\vec{A} + \vec{B} = \vec{B} + \vec{A}$*):* Hai cặp mũi tên song song tạo thành hình bình hành giao hoán.

    2. *Sơ đồ chiếu thành phần trên hệ trục* $Oxy$ *(góc trên phải):* Trục tọa độ $x, y$ nét mảnh đen; các vectơ thành phần $A_x, B_x$ nằm dọc trục $x$ và $A_y, B_y$ dọc trục $y$; đường gióng nét đứt `dashed` (`3pt dash, 2pt gap`, dày `0.5pt`); dấu ngoặc nhọn (curly braces) màu hồng magenta `#C81E78` ôm trọn chiều dài $R_x$ và $R_y$.

    3. *Sơ đồ phân tích vectơ đơn vị (*$\vec{A} = A_x\hat{i} + A_y\hat{j}$*):* Hệ trục $Oxy$ với 2 thành phần vuông góc $A_x\hat{i}$ và $A_y\hat{j}$ tạo thành tam giác vuông với vectơ $\vec{A}$.

    4. *Sơ đồ tích vô hướng (*$\vec{A} \cdot \vec{B} = AB\cos\phi$*):* Hai vectơ $\vec{A}, \vec{B}$ chung gốc hợp với nhau góc cung tròn $\phi$ nét mảnh.

    5. *Sơ đồ tích có hướng trong không gian 3D (*$\vec{A} \times \vec{B}$*):* Mặt phẳng chứa $\vec{A}, \vec{B}$ vẽ phối cảnh nghiêng, kèm vectơ $\vec{A} \times \vec{B}$ màu xanh dương `#3B82B6` dựng thẳng đứng vuông góc lên trên theo quy tắc bàn tay phải.

* **Hệ thống đường kẻ (Rules & Borders):**

  * *Đường phân cách hàng (Horizontal Row Dividers):* Đường kẻ ngang mảnh (`0.5pt`, nét liền `solid`, màu `#C8BFA8`) chạy ngang toàn bộ chiều rộng bảng giữa các chủ đề tóm tắt.

  * *Đường trục tọa độ & Đường gióng:* Nét mảnh `0.5pt` màu đen `#1A1A1A`; đường gióng vuông góc dùng nét đứt `dashed`.

  * *Mũi tên vectơ:* Thân mũi tên dày `1.5pt–2.0pt`, đầu mũi tên tam giác thuôn đặc (`filled stealth head`).

* **Hiệu ứng chiều sâu:** Hoàn toàn phẳng (`flat` `100%`), không đổ bóng (`no drop shadow`).

## 6. BẢN ĐỒ TÁI TẠO TỪNG THÀNH PHẦN (Component Blueprint)

1. **Lớp Nền & Khối Tiêu Đề Trang (`Cream Canvas & Summary Header`):**

   * *Lớp 1 (Nền):* Đổ màu nền `#FDF7D5` toàn trang.

   * *Lớp 2 (Header):* Ở góc trên bên trái vùng nội dung, xếp chồng 2 dòng chữ căn trái: dòng trên `CHAPTER 1` (cỡ `10pt`, `Bold`, `UPPERCASE`), dòng dưới `SUMMARY` (cỡ `22pt`, `Bold`, `UPPERCASE`, màu `#0F3D5E`), ngăn cách với bảng bên dưới bằng đường kẻ ngang `1.0pt` màu `#0F3D5E`.

2. **Khối Hàng Tóm Tắt Lý Thuyết + Phép Tính Chữ Số Có Nghĩa (Hàng 1–2):**

   * *Cột trái:* Đoạn văn tóm tắt bắt đầu bằng cụm từ in đậm (`Physical quantities and units:`, `Significant figures:`).

   * *Cột phải (tại hàng `Significant figures`):* Nhãn nhỏ `Significant figures in magenta` ở trên, bên dưới là 2 ví dụ tính toán:

     $$
     \pi = \frac{C}{2r} = \frac{0.\mathbf{424}\text{ m}}{2(0.0\mathbf{6750}\text{ m})} = \mathbf{3.14}
     $$

     $$
     \mathbf{123.62} + \mathbf{8.9} = \mathbf{132.5}
     $$

     *(Trong đó các chữ số bôi đậm trên được tô màu hồng `#C81E78` để chỉ rõ số chữ số có nghĩa).*

3. **Khối Hàng Đối Chiếu Vectơ & Phương Trình (Hàng 3–7 – Mẫu lặp chuẩn):**

   * *Cột trái (`width: 48%`):* Tiêu đề mục in đậm + đoạn định nghĩa cô đọng 6–12 dòng + dẫn chiếu ví dụ ở cuối đoạn.

   * *Cột phải (`width: 49%`):* Chia làm 2 vùng con theo chiều ngang hoặc trên–dưới:

     * *Vùng công thức:* Các phương trình toán học xếp thẳng hàng dấu `=`, số hiệu phương trình `(1.10)`, `(1.16)`... căn sát mép phải.

     * *Vùng sơ đồ vector:* Đặt ngay bên cạnh hoặc bên dưới cụm công thức tương ứng, vẽ chuẩn tỷ lệ vectơ theo bảng mã màu ngữ nghĩa (`#B57C2A` cho $\vec{A}$, `#E68A3E` cho $\vec{B}$, `#3B82B6` cho kết quả $\vec{R}$ hoặc $\vec{A}\times\vec{B}$).

   * *Đáy mỗi hàng:* Kẻ đường ngang mảnh `0.5pt` màu `#C8BFA8` kéo dài suốt `100%` chiều rộng lưới trước khi sang hàng tiếp theo.

4. **Khối Chân Trang (`Page Footer`):**

   * Nằm ngoài/dưới vùng nội dung chính ở mép dưới trang: số trang `27` in đậm ở góc phải và dòng bản quyền `Copyright © Pearson Australia (a division of Pearson Australia Group Pty Ltd) 2011-9781442517110 - Young/University Physics 1st edition`.

## 7. DESIGN TOKENS TÓM TẮT (Sẵn sàng tái sử dụng)

```
design_tokens:
  layout:
    aspect_ratio: "0.77:1"
    left_concept_col_width: "48.5%"
    right_visual_eq_col_width: "48.5%"
    column_gutter: "3.0%"
    total_summary_rows: 7
  spacing:
    margin_top: "36pt"
    margin_bottom: "40pt"
    margin_left_right: "38pt"
    row_padding_vertical: "9pt"
    row_gap: "12pt"
  colors:
    bg_summary_cream: "#FDF7D5"
    brand_primary: "#0F3D5E"
    brand_accent_red: "#E03C1F"
    highlight_magenta: "#C81E78"
    vector_a_ochre: "#B57C2A"
    vector_b_orange: "#E68A3E"
    vector_result_blue: "#3B82B6"
    ink_body: "#1A1A1A"
    ink_muted: "#334155"
    stroke_divider: "#C8BFA8"
  typography:
    font_sans: "Helvetica Neue, Frutiger, Arial, sans-serif"
    font_serif: "Minion Pro, Garamond, Times New Roman, serif"
    scale_summary_title: "2.35x"
    scale_chapter_label: "1.05x"
    scale_inline_heading: "1.00x"
    scale_body_text: "1.00x"
    scale_equation: "1.02x"
    scale_diagram_note: "0.84x"
  radii:
    box_sharp: "0px"
  strokes:
    row_divider: "0.5pt"
    header_rule: "1.0pt"
    axis_line: "0.5pt"
    vector_arrow: "1.75pt"
    projection_dash: "3pt 2pt"



```
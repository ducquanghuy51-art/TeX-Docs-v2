# ĐẶC TẢ KỸ THUẬT THIẾT KẾ (DESIGN SPECIFICATION)

**Tài liệu gốc:** `detailed_content.pdf` (6 trang mục lục chi tiết – *University Physics 1st edition*, Pearson Australia, các trang `vi` đến `xi`)

## 1. TỔNG QUAN PHONG CÁCH & CẢM QUAN THỊ GIÁC (Aesthetic & Vibe)

* **Trường phái thiết kế:** Mục lục chi tiết đa tầng (Multi-level Detailed Table of Contents) chuẩn xuất bản sách giáo khoa khoa học – kỹ thuật đại học (Pearson / Springer style), tối ưu hóa cho khả năng quét mắt theo cột và phân cấp thông tin dày đặc.

* **Tỷ lệ khung hình & Mật độ thông tin:** Khổ trang sách dọc (tỷ lệ ước tính `~0.75:1` đến `0.78:1`, dàn trải đồng bộ trên 6 trang liên tiếp từ trang `vi` đến `xi`). Mật độ thông tin rất cao (gồm 7 phần chuyên đề lớn, 44 chương, hơn 300 tiểu mục đánh số dạng `X.Y`, các mục `Summary`, `Exercises/Problems`, ký hiệu dấu sao `*` đánh dấu mục nâng cao/tùy chọn, cùng hệ thống phụ lục `A`–`F` và `INDEX`). Tỷ lệ khoảng trắng (Whitespace ratio) ước tính khoảng `22%–28%` diện tích trang.

* **3 Từ khóa cốt lõi định hình bản sắc:** *Hệ thống – Phân tầng sâu – Chính xác*.

*(Lưu ý kỹ thuật: Đầu vào là tệp PDF 6 trang trích xuất nội dung `detailed_content.pdf`; các thông số kích thước tuyệt đối `pt`/`px`/`mm`, mã màu `HEX` và tỷ lệ diện tích được chuẩn hóa định lượng theo quy chuẩn dàn trang mục lục sách giáo khoa đại học tương ứng).*

## 2. BỐ CỤC & HỆ THỐNG LƯỚI (Layout & Spatial Grid)

* **Cấu trúc phân vùng theo từng trang:**

  * **Trang 1 (Trang mở đầu `vi`):**

    * *Khối tiêu đề lớn (Hero Header):* Tiêu đề hai dòng `DETAILED / CONTENTS` (\~`10%–12%` chiều cao trang).

    * *Khối tiền đề (Front Matter List):* Danh sách `Problem-Solving Strategies` (`xii`), `Preface` (`xiii`), `About the Authors` (`xix`), `Acknowledgements` (`XX`) (\~`8%–10%` chiều cao trang).

    * *Khối nội dung chính 2 cột (Two-Column TOC Grid):* Bắt đầu từ nhóm `MECHANICS` với các chương `1`–`4` ở cột trái và `4.3`–`8` ở cột phải (\~`72%–76%` chiều cao trang).

    * *Khối chân trang bản quyền (Copyright Footer):* Nằm sát mép dưới (\~`4%–5%` chiều cao trang).

  * **Các trang tiếp theo (Trang `vii`, `viii`, `ix`, `x`, `xi`):**

    * *Khối đầu trang chạy (Running Header):* Hiển thị tên mục `Detailed Contents` cùng số trang La Mã tương ứng (`vii` ở mép ngoài bên phải trang lẻ; `viii Detailed Contents`, `X Detailed Contents` ở trang chẵn) (\~`4%–5%` chiều cao trang).

    * *Khối nội dung chính 2 cột (Main Two-Column Grid):* Chia đôi trang thành 2 cột dọc chính có độ rộng bằng nhau (\~`47%` chiều rộng mỗi cột, khoảng cách khe cột `Gutter ~4%–6%`) (\~`88%–90%` chiều cao trang).

    * *Khối chân trang bản quyền (Copyright Footer):* Lặp lại nhất quán ở đáy mỗi trang (\~`4%–5%` chiều cao trang).

* **Căn lề & Trục gióng (Alignment):**

  * Bên trong mỗi cột chính, cấu trúc mục lục được neo theo **3 trục dọc (Sub-columns)** nghiêm ngặt:

    1. *Trục mã số (`~12%–15%` chiều rộng cột):* Chứa số chương (`1`–`44`), số tiểu mục (`1.1`, `*2.6`, `44.7`) hoặc ký tự phụ lục (`A`–`F`), căn trái đồng nhất.

    2. *Trục tiêu đề (`~70%–73%` chiều rộng cột):* Chứa tên phần (`MECHANICS`), tên chương (`IN HOA`), tên tiểu mục (`Title Case`), `Summary` và `Exercises/Problems`, căn trái.

    3. *Trục số trang (`~12%–15%` chiều rộng cột):* Chứa số trang tương ứng (`1` đến `1530`), căn phải thẳng hàng theo mép phải của cột.

* **Khoảng cách chuẩn (Spacing Rhythm):**

  * Lề ngoài trang (Margins): Trên/Dưới `~42pt–50pt`, Trong/Ngoài `~36pt–48pt`.

  * Khoảng cách khe giữa 2 cột chính (Column Gutter): `~18pt–24pt`.

  * Nhịp dọc (Vertical Rhythm): Khoảng cách giữa các dòng tiểu mục `~9.5pt–11pt`; khoảng cách trước mỗi khối chương mới `~14pt–18pt`; khoảng cách trước mỗi tiêu đề phần lớn (`MECHANICS`, `OPTICS`...) `~20pt–26pt`.

## 3. HỆ THỐNG MÀU SẮC NGỮ NGHĨA (Semantic Color Palette)

| Vai trò ngữ nghĩa | Tên gọi mô tả | Mã HEX ước lượng | Tỷ lệ diện tích (%) | Vị trí & Cách sử dụng | 
| ----- | ----- | ----- | ----- | ----- | 
| Màu nền chính (Background) | Trắng trang sách chuẩn | `#FFFFFF` | \~`76%–80%` | Toàn bộ nền của 6 trang mục lục | 
| Màu nền phụ / Thẻ (Surface) | Xám băng rất nhạt (Tinted Band) | `#F1F5F9` | \~`2%–4%` | Dải nền nhẹ (nếu có) phía sau tiêu đề các phần lớn (`MECHANICS`, `ELECTROMAGNETISM`...) | 
| Màu chủ đạo (Primary) | Xanh Navy học thuật (Pearson Dark Blue) | `#0F3D5E` | \~`6%–9%` | Tiêu đề `DETAILED CONTENTS`, tên các phần chuyên đề (`MECHANICS`, `THERMODYNAMICS`, `OPTICS`, `MODERN PHYSICS`, `APPENDICES`), số thứ tự chương lớn (`1`–`44`) | 
| Màu nhấn (Accent) | Xanh Cyan / Xanh biển trung tính | `#1E7898` | \~`2%–4%` | Tên chương viết hoa (`UNITS, PHYSICAL QUANTITIES AND VECTORS`...), số trang đầu chương và ký hiệu dấu sao `*` | 
| Màu chữ chính / phụ (Ink) | Đen than chì / Xám đậm | `#1E293B` | \~`10%–13%` | Mã tiểu mục (`1.1`, `21.3`...), tên tiểu mục, `Summary`, `Exercises/Problems`, số trang tiểu mục và dòng bản quyền | 
| Màu đường kẻ / Viền (Stroke) | Xám bạc nhạt | `#CBD5E1` | \~`1%–2%` | Đường kẻ ngang phân tách dưới Running Header, đường ngăn cách trên/dưới tiêu đề phần lớn và đường kẻ dọc mảnh chia 2 cột | 

## 4. HỆ THỐNG KIỂU CHỮ & PHÂN CẤP VĂN BẢN (Typography Hierarchy)

* **Phân loại kiểu chữ:** Sans-serif hiện đại (nhóm *Helvetica Neue / Frutiger / Myriad*) cho toàn bộ hệ thống định vị và mục lục nhằm đảm bảo độ rõ nét tối đa ở cỡ chữ nhỏ và sự đồng nhất chiều rộng của các con số (`tabular figures`).

* **Thông số từng cấp độ (lấy chữ tên tiểu mục làm chuẩn `1.0x`, ước lượng `~8.5pt–9pt`):**

  * **Cấp 1 – Tiêu đề trang mở đầu (`DETAILED / CONTENTS`):** Cỡ `~2.2x–2.5x` (`19pt–22pt`), độ đậm `Bold` / `Black`, kiểu `UPPERCASE`, xếp 2 dòng, `Leading: 1.05`, `Tracking: +0.06em`.

  * **Cấp 2 – Tiêu đề phần chuyên đề (`MECHANICS`, `WAVES/ACOUSTICS`, `THERMODYNAMICS`, `ELECTROMAGNETISM`, `OPTICS`, `MODERN PHYSICS`, `APPENDICES`, `INDEX`):** Cỡ `~1.25x–1.35x` (`11pt–12pt`), độ đậm `Bold`, kiểu `UPPERCASE`, `Tracking: +0.08em`.

  * **Cấp 3 – Số chương & Tên chương (`1 UNITS, PHYSICAL QUANTITIES AND VECTORS`...):** Cỡ `~1.05x–1.15x` (`9.5pt–10pt`), độ đậm `Bold`, tên chương dùng `UPPERCASE`, ngắt 2–3 dòng khi tiêu đề dài, đi kèm số trang mở chương in đậm.

  * **Cấp 4 – Mã tiểu mục & Tên tiểu mục (`1.1 The Nature of Physics`, `*2.6 Velocity and Position by Integration`):** Cỡ `1.0x` (`8.5pt–9pt`), mã số `Regular` hoặc `SemiBold`, tên tiểu mục `Regular` kiểu `Title Case`, `Leading: 1.18`. Dấu hoa thị `*` đặt sát bên trái mã số mục nâng cao.

  * **Cấp 5 – Mục tổng kết cuối chương (`Summary`, `Exercises/Problems`):** Cỡ `0.95x–1.0x` (`8.5pt`), `Regular` (hoặc `Italic` nhẹ tùy phân cấp), thụt đầu dòng thẳng trục tiêu đề tiểu mục (không có mã số bên trái).

  * **Cấp 6 – Running Header & Số trang (`Detailed Contents`, `vii`–`xi`):** Cỡ `~0.95x` (`8.5pt`), `SemiBold` cho số trang La Mã, `Regular` cho chữ `Detailed Contents`.

  * **Cấp 7 – Chân trang bản quyền (`Copyright © Pearson Australia...`):** Cỡ `~0.75x–0.8x` (`6.5pt–7pt`), `Regular`, trải ngang toàn bộ chiều rộng vùng nội dung.

## 5. ĐẶC TẢ HÌNH HỌC, ĐƯỜNG NÉT & ĐỒ HỌA (Geometry, Strokes & Visual Elements)

* **Hình khối & Bo góc:** Toàn bộ cấu trúc lưới, hộp tiêu đề phần và bảng mục lục sử dụng góc vuông tuyệt đối (`border-radius: 0px`), tạo cảm giác kỷ luật, chuẩn mực của tài liệu tham chiếu khoa học.

* **Hệ thống đường kẻ (Rules & Borders):**

  * *Đường kẻ phân cột (Vertical Column Rule):* Đường kẻ dọc mảnh (`0.4pt–0.5pt`, nét liền `solid`, màu `#CBD5E1`) chạy ở chính giữa khe cột (Gutter) phân tách 2 cột nội dung chính.

  * *Đường kẻ tiêu đề phần (Section Rule):* Đường kẻ ngang đậm vừa (`1.0pt–1.5pt`, nét liền `solid`, màu `#0F3D5E`) đặt phía trên hoặc phía dưới các nhãn chuyên đề lớn (`MECHANICS`, `OPTICS`...) để ngắt nhịp thị giác giữa các cụm chương.

  * *Đường kẻ đầu trang (Header Rule):* Đường kẻ mảnh (`0.5pt`, nét liền `solid`, màu `#CBD5E1`) chạy ngang bên dưới Running Header trên các trang `vii`–`xi`.

* **Biểu tượng, Minh họa & Hiệu ứng chiều sâu:**

  * Thiết kế phẳng (`flat` `100%`), không đổ bóng (`no drop shadow`), không dùng icon hình họa.

  * Ký hiệu đặc biệt duy nhất là dấu sao `*` (`asterisk`) gắn trước các tiểu mục tùy chọn/nâng cao (ví dụ: `*2.6`, `*9.6`, `*12.6`, `*18.5`, `*24.5`, `*29.6`, `*33.4`, `*37.6`...).

## 6. BẢN ĐỒ TÁI TẠO TỪNG THÀNH PHẦN (Component Blueprint)

1. **Khối Tiêu Đề Trang 1 (`Hero Header & Front Matter`):**

   * *Lớp 1 (Nền):* Nền trắng `#FFFFFF`, chiếm toàn bộ chiều rộng cột trái trên cùng trang `vi`.

   * *Lớp 2 (Chữ tiêu đề):* 2 dòng chữ in hoa đậm `DETAILED` / `CONTENTS` màu `#0F3D5E`, gióng trái.

   * *Lớp 3 (Danh sách tiền đề):* Nằm ngay dưới tiêu đề chính, gồm 4 hàng mục (`Problem-Solving Strategies` $\rightarrow$ `xii`, `Preface` $\rightarrow$ `xiii`, `About the Authors` $\rightarrow$ `xix`, `Acknowledgements` $\rightarrow$ `XX`), gióng thẳng trục tiêu đề và trục số trang.

2. **Khối Running Header (Trang `vii` đến `xi`):**

   * *Lớp 1 (Đường kẻ):* Đường kẻ ngang mảnh `0.5pt` màu `#CBD5E1` kéo dài hết chiều rộng vùng nội dung.

   * *Lớp 2 (Văn bản):* Trang chẵn (`viii`, `x`) đặt `[Số trang La Mã]` ở sát lề trái + khoảng cách `12pt` + `Detailed Contents`; Trang lẻ (`vii`, `ix`, `xi`) đặt `Detailed Contents` + khoảng cách `12pt` + `[Số trang La Mã]` ở sát lề phải.

3. **Khối Tiêu Đề Phần Chuyên Đề (`Part Divider Block`):**

   * *Lớp 1 (Khung/Đường kẻ):* Chiếm `100%` chiều rộng của 1 cột đơn (ví dụ cột trái hoặc cột phải), có đường kẻ ngang `1.2pt` màu `#0F3D5E` nhấn mạnh ranh giới.

   * *Lớp 2 (Nhãn chữ):* Chữ in hoa đậm `MECHANICS`, `WAVES/ACOUSTICS`, `THERMODYNAMICS`, `ELECTROMAGNETISM`, `OPTICS`, `MODERN PHYSICS` hoặc `APPENDICES`, màu `#0F3D5E`, giãn chữ rộng.

4. **Khối Chương Chi Tiết (`Chapter TOC Block` – Đơn vị lặp lại cốt lõi):**

   * *Bước 1 – Hàng tiêu đề chương:* Gồm 3 ô ngang trên cùng một trục cơ sở: `[Số chương đậm]` ở cột trái (`12%`) + `[TÊN CHƯƠNG IN HOA ĐẬM]` ở cột giữa (`73%`) + `[Số trang mở chương đậm]` căn phải (`15%`).

   * *Bước 2 – Các hàng tiểu mục (`Sections`):* Lặp lại theo chiều dọc bên dưới tiêu đề chương; mỗi hàng gồm `[Dấu * nếu có + Mã X.Y]` ở cột trái + `[Tên tiểu mục Title Case]` ở cột giữa + `[Số trang]` căn phải.

   * *Bước 3 – Các hàng kết chương (`Chapter End Matter`):* Hai hàng cuối cùng của mỗi chương luôn là `Summary` và `Exercises/Problems` (để trống cột mã số bên trái, tên mục gióng thẳng trục tiêu đề tiểu mục, kèm số trang tương ứng ở cột phải).

5. **Khối Chân Trang Bản Quyền (`Copyright Footer`):**

   * Đặt cố định tại lề dưới của cả 6 trang, chữ cỡ nhỏ (`~7pt`) màu `#475569`, nội dung: `Copyright © Pearson Australia (a division of Pearson Australia Group Pty Ltd) 2011-9781442517110 - Young/University Physics 1st edition`.

## 7. DESIGN TOKENS TÓM TẮT (Sẵn sàng tái sử dụng)

```
design_tokens:
  document:
    pages: 6
    page_numbers: ["vi", "vii", "viii", "ix", "x", "xi"]
    aspect_ratio: "0.75:1"
    columns_per_page: 2
  spacing:
    margin_top_bottom: "44pt"
    margin_left_right: "40pt"
    column_gutter: "20pt"
    part_gap_top: "22pt"
    chapter_gap_top: "15pt"
    section_row_gap: "10pt"
  subgrid_columns:
    code_col_width: "14%"
    title_col_width: "72%"
    page_col_width: "14%"
  colors:
    bg_primary: "#FFFFFF"
    bg_part_tint: "#F1F5F9"
    brand_primary: "#0F3D5E"
    brand_accent: "#1E7898"
    ink_body: "#1E293B"
    ink_muted: "#475569"
    stroke_rule: "#CBD5E1"
  typography:
    font_family_sans: "Helvetica Neue, Frutiger, Arial, sans-serif"
    scale_hero_title: "2.35x"
    scale_part_heading: "1.30x"
    scale_chapter_heading: "1.10x"
    scale_section_item: "1.00x"
    scale_running_header: "0.95x"
    scale_footer_copyright: "0.78x"
  radii:
    sharp: "0px"
  strokes:
    column_rule: "0.5pt"
    header_rule: "0.5pt"
    part_rule: "1.25pt"
    style: "solid"

```
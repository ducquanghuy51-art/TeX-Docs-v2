# ĐẶC TẢ KỸ THUẬT THIẾT KẾ (DESIGN SPECIFICATION)

**Tài liệu gốc:** `brief_content.pdf` (Trang mục lục tóm tắt – *University Physics 1st edition*, Pearson Australia)

## 1. TỔNG QUAN PHONG CÁCH & CẢM QUAN THỊ GIÁC (Aesthetic & Vibe)

* **Trường phái thiết kế:** Trang mục lục tóm tắt (*Brief Contents*) của sách giáo khoa vật lý đại học chuẩn biên tập học thuật (Pearson).

* **Tỷ lệ khung hình & Mật độ thông tin:** Khổ trang sách dọc (ước tính tương đương tỷ lệ `~0.75:1` đến `0.78:1`, chuẩn sách giáo khoa đại học); mật độ thông tin cao do chia nhiều cụm chuyên đề vật lý và danh sách 44 chương cùng các mục đầu/cuối sách. Tỷ lệ khoảng trắng (Whitespace ratio) ước tính khoảng `25%–35%` nhờ phân cột và phân nhóm theo chuyên đề.

* **3 Từ khóa cốt lõi định hình bản sắc:** *Học thuật – Có cấu trúc – Dễ tra cứu*.

*(Lưu ý kỹ thuật: Đầu vào là tệp văn bản/PDF trích xuất cấu trúc nội dung `brief_content.pdf` nên các thông số kích thước tuyệt đối `pt`/`px`/`mm`, mã màu `HEX` và tỷ lệ diện tích màu được ước lượng theo chuẩn dàn trang mục lục sách giáo khoa tương ứng).*

## 2. BỐ CỤC & HỆ THỐNG LƯỚI (Layout & Spatial Grid)

* **Cấu trúc phân vùng:**

  * **Khối tiêu đề đầu trang (Top Header):** Chứa dòng tiêu đề `BRIEF CONTENTS` ở trên cùng (\~`5%–8%` chiều cao trang).

  * **Khối nội dung chính (Main Content Grid):** Chia thành các nhóm chuyên đề và danh sách chương/mục kèm số trang (\~`85%–90%` chiều cao trang), tổ chức dạng lưới đa cột/nhiều cụm phân tầng.

  * **Khối chân trang bản quyền (Copyright Footer):** Nằm ở cuối trang với dòng thông tin bản quyền (`Copyright © Pearson Australia...`) (\~`4%–6%` chiều cao trang).

* **Căn lề & Trục gióng (Alignment):**

  * Cột số chương và số trang gióng thẳng hàng theo trục dọc cố định để dò tìm nhanh (ví dụ: số chương `1`–`44` hoặc chữ cái phụ lục `A`–`F` nằm ở cột trái của từng mục, số trang căn phải/cột riêng như `vi`, `xiii`, `1`, `791`, `1530`).

  * Tên chuyên đề lớn (`Mechanics`, `Waves/Acoustics`, `Thermodynamics`, `Electromagnetism`, `Optics`, `Modern Physics`, `APPENDICES`) đóng vai trò mốc phân tách ngang giữa các cụm chương.

* **Khoảng cách chuẩn (Spacing Rhythm):**

  * Khoảng cách giữa các dòng mục lục nhỏ gọn (ước tính `10pt–14pt` theo chiều dọc), giãn rộng hơn giữa các nhóm chuyên đề lớn (`18pt–28pt`) và lề ngoài trang khoảng `36pt–54pt` (`~12–19mm`).

## 3. HỆ THỐNG MÀU SẮC NGỮ NGHĨA (Semantic Color Palette)

| Vai trò ngữ nghĩa | Tên gọi mô tả | Mã HEX ước lượng | Tỷ lệ diện tích (%) | Vị trí & Cách sử dụng | 
| ----- | ----- | ----- | ----- | ----- | 
| Màu nền chính (Background) | Trắng ngà / Trắng trang giấy | `#FFFFFF` | \~`75%–82%` | Toàn bộ nền trang mục lục | 
| Màu nền phụ / Thẻ (Surface) | Trắng xám rất nhạt | `#F7F9FA` | \~`0%–5%` | Vùng đệm hoặc phân tách nhẹ (nếu có) | 
| Màu chủ đạo (Primary) | Xanh đậm học thuật (Pearson Navy/Blue) | `#0F3D5E` | \~`5%–10%` | Tiêu đề `BRIEF CONTENTS`, tên nhóm chuyên đề lớn (`Mechanics`, `Electromagnetism`...) và số thứ tự chương nổi bật | 
| Màu nhấn (Accent) | Xanh ngọc / Xanh lam sáng | `#1E7898` | \~`2%–5%` | Nhấn số trang hoặc vạch phân cách/nhãn phụ | 
| Màu chữ chính / phụ (Ink) | Than chì đậm / Xám đậm | `#1A1A1A` | \~`10%–14%` | Tên chương (`Units, Physical Quantities and Vectors`...), số trang và dòng bản quyền | 
| Màu đường kẻ / Viền (Stroke) | Xám nhạt trung tính | `#CBD5E1` | \~`1%–3%` | Đường phân cách dọc/ngang mảnh giữa các cột hoặc nhóm mục | 

## 4. HỆ THỐNG KIỂU CHỮ & PHÂN CẤP VĂN BẢN (Typography Hierarchy)

* **Phân loại kiểu chữ:** Sans-serif hiện đại cho tiêu đề, nhãn chuyên đề và bảng mục lục; kết hợp chữ số La Mã thường (`vi`, `xiii`, `xix`, `XX`) và chữ số Ả Rập (`1` đến `1530`) rõ nét, dễ so hàng.

* **Thông số từng cấp độ (lấy chữ tên chương làm chuẩn `1.0x`, ước lượng `~9.5pt–10pt`):**

  * **Tiêu đề trang (`BRIEF CONTENTS`):** Cỡ `~1.8x–2.2x` (`18pt–22pt`), đậm (`Bold`), kiểu `UPPERCASE`, giãn chữ nhẹ (`Tracking: +0.05em` đến `+0.10em`).

  * **Tên nhóm chuyên đề (`Mechanics`, `Waves/Acoustics`, `Thermodynamics`, `Electromagnetism`, `Optics`, `Modern Physics`, `APPENDICES`):** Cỡ `~1.15x–1.3x` (`11pt–13pt`), đậm (`Bold` / `SemiBold`), nổi bật hơn tên từng chương.

  * **Số thứ tự chương / Ký hiệu phụ lục (`1`–`44`, `A`–`F`):** Cỡ `~1.0x–1.1x`, đậm (`Bold`), căn chỉnh cột độc lập.

  * **Tên chương & mục đầu/cuối (`Detailed Contents`, `Preface`, `About the Authors`, `Acknowledgements`, `INDEX`, tên 44 chương):** Cỡ `1.0x` (`Regular` / `Medium`), một số tên chương dài ngắt 2–3 dòng (ví dụ: chương `7`, `25`, `33`, `34`).

  * **Số trang (`vi`..`1530`):** Cỡ `0.95x–1.0x`, `Regular` hoặc `SemiBold`, đồng nhất độ rộng để gióng cột.

  * **Dòng bản quyền (`Copyright © Pearson Australia...`):** Cỡ `~0.75x–0.8x` (`7.5pt–8pt`), `Regular`, đặt ở chân trang.

## 5. ĐẶC TẢ HÌNH HỌC, ĐƯỜNG NÉT & ĐỒ HỌA (Geometry, Strokes & Visual Elements)

* **Hình khối & Bo góc:** Bố cục dạng lưới chữ nhật sắc nét (`0px` bo góc) ưu tiên sự ngay ngắn, kỷ luật của xuất bản học thuật hơn là hình khối trang trí cong tròn.

* **Hệ thống đường kẻ (Rules & Borders):**

  * Đường kẻ mảnh (`0.5pt–0.75pt`, nét liền `solid`, đầu mút `butt`) dùng để phân tách cột giữa số thứ tự, tên mục và số trang hoặc chia cụm chuyên đề.

* **Biểu tượng, Minh họa & Hiệu ứng chiều sâu:**

  * Không dùng icon đồ họa phức tạp hay minh họa ảnh; thiết kế phẳng (`flat` `100%`), không đổ bóng (`no drop shadow`), dồn toàn bộ sự rõ ràng vào cấu trúc phân cấp chữ và khoảng trắng.

## 6. BẢN ĐỒ TÁI TẠO TỪNG THÀNH PHẦN (Component Blueprint)

1. **Khối tiêu đề `BRIEF CONTENTS`:**

   * Đặt ở mép trên cùng của trang.

   * Viết hoa toàn bộ (`BRIEF CONTENTS`), chữ đậm màu chủ đạo (`#0F3D5E`), giãn nhẹ khoảng cách ký tự, tạo khoảng trống phía dưới trước khi bước vào danh sách.

2. **Khối mục tiền đề (`Detailed Contents`, `Preface`, `About the Authors`, `Acknowledgements`):**

   * Mỗi mục gồm 2 thành phần chính: tên mục bên trái và số trang chữ số La Mã (`vi`, `xiii`, `xix`, `XX`) bên phải/cột tương ứng.

3. **Khối nhóm chuyên đề & danh sách chương (ví dụ: `Mechanics`** $\rightarrow$ **Chương `1` đến `14`):**

   * Lớp dưới: Tiêu đề nhóm chuyên đề (`Mechanics`, `Waves/Acoustics`, `Thermodynamics`, `Electromagnetism`, `Optics`, `Modern Physics`) đóng vai trò tiêu đề phân nhóm.

   * Lớp trên: Các hàng mục chương, mỗi hàng gồm `[Số chương]` + `[Tên chương (có thể xuống dòng nếu dài)]` + `[Số trang]`, gióng hàng theo trục dọc.

4. **Khối phụ lục & chỉ mục (`APPENDICES` `A`–`F`, `Answers to Odd-Numbered Problems`, `INDEX`):**

   * Tổ chức tương tự khối chương ở cuối danh sách, dùng ký tự chữ cái `A`–`F` cho các phụ lục và số trang cuối sách (`1509`–`1530`).

5. **Khối bản quyền cuối trang:**

   * Đặt sát lề dưới cùng, cỡ chữ nhỏ nhất trong trang, ghi rõ thông tin xuất bản (`Copyright © Pearson Australia (a division of Pearson Australia Group Pty Ltd) 2011-9781442517110-Young/University Physics 1st edition`).

## 7. DESIGN TOKENS TÓM TẮT (Sẵn sàng tái sử dụng)

```
design_tokens:
  layout:
    aspect_ratio: "0.75:1"
    margin_outer: "48pt"
    section_gap: "20pt"
    row_gap: "11pt"
    whitespace_ratio_est: "30%"
  colors:
    bg_primary: "#FFFFFF"
    bg_surface: "#F7F9FA"
    brand_primary: "#0F3D5E"
    brand_accent: "#1E7898"
    ink_primary: "#1A1A1A"
    ink_muted: "#475569"
    stroke_rule: "#CBD5E1"
  typography:
    font_family_sans: "Helvetica Neue, Arial, sans-serif"
    scale_title: "2.0x"
    scale_group_heading: "1.2x"
    scale_chapter_num: "1.05x"
    scale_body: "1.0x"
    scale_caption: "0.78x"
  radii:
    none: "0px"
  strokes:
    hairline: "0.5pt"
    rule: "0.75pt"
    cap: "butt"
    style: "solid"

```
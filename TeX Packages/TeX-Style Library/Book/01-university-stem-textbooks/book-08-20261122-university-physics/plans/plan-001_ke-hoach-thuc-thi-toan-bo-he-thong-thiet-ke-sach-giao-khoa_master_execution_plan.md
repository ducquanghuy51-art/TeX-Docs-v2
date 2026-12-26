# KẾ HOẠCH THỰC THI TOÀN BỘ HỆ THỐNG THIẾT KẾ SÁCH GIÁO KHOA (MASTER EXECUTION BLUEPRINT)

**Phạm vi dự án:** Tái tạo hoàn chỉnh 100% hệ thống dàn trang và đồ họa kỹ thuật chuẩn *University Physics (Pearson Edition)* từ 8 tài liệu đặc tả kỹ thuật đã giải mã.  
**Đối tượng thực thi mục tiêu:** Các mô hình AI tốc độ cao / gọn nhẹ (như *Claude Haiku*, *Gemini Flash*) kết hợp quy trình tự động hóa (LaTeX/TikZ hoặc HTML/Paged.js/SVG).  
**Nguyên tắc vận hành cốt lõi:** *Atomic Execution (Thực thi nguyên tử từng khối nhỏ) – Single Source of Truth (Một nguồn token duy nhất) – Quantitative Quality Gates (Cổng kiểm soát định lượng tại mọi bước).*

---

## 0. KIẾN TRÚC ĐIỀU PHỐI DÀNH RIÊNG CHO AI GỌN NHẸ (AI ORCHESTRATION PROTOCOL)

Để đảm bảo các mô hình AI cỡ nhỏ/trung bình (Haiku, Flash) thực thi trơn tru, không bị "ảo giác" thông số (hallucination) hoặc vỡ bố cục khi xử lý nhiều trang phức tạp, quy trình bắt buộc tuân thủ **4 luật sắt**:

1. **Luật Nạp Ngữ Cảnh Tối Thiểu (Minimal Context Injection):** Không bao giờ nạp cả 8 file đặc tả vào một prompt duy nhất. AI chỉ được phép đọc **File Token Gốc (`tokens.sty` / `tokens.css`)** + **Đúng 1 Component Blueprint** cho mỗi lượt sinh mã.
2. **Luật Đơn Vị Tuyệt Đối (Zero Ambiguity Rule):** Cấm sử dụng từ ngữ định tính trong prompt giao việc. Mọi kích thước phải khóa cứng theo hệ `pt` / `mm` / `%` đã chuẩn hóa từ bộ Design Tokens.
3. **Luật Tách Biệt Đồ Họa & Dàn Trang (Vector-Layout Decoupling):** Mọi sơ đồ vectơ (`Figure 1.2`, `1.8`, `1.12`–`1.14`, `1.33`–`1.38`, và 5 sơ đồ trang `Summary`) phải được sinh thành các tệp vector độc lập (`.tikz` hoặc `.svg`) trước, nghiệm thu xong mới nhúng (`\input` hoặc `<img>`) vào khung trang.
4. **Luật Cổng Kiểm Soát Cứng (Mandatory Quality Gate - QG):** AI không được chuyển sang `Step N+1` nếu đầu ra của `Step N` chưa vượt qua bảng kiểm định lượng (`Pass/Fail Checklist`) của bước đó.

---

## PHASE 1: KHỞI TẠO NỀN TẢNG & HỆ THỐNG DESIGN TOKENS HỢP NHẤT (FOUNDATION & CORE TOKENS)

**Mục tiêu Phase 1:** Hợp nhất toàn bộ thông số màu sắc, kiểu chữ, kích thước lưới, khoảng cách và nét vẽ từ 8 bản đặc tả thành **1 bộ lõi cấu hình duy nhất** để mọi trang sau này kế thừa tự động mà không cần khai báo lại.

### Step 1.1: Chuẩn Hóa Hệ Thống Màu Sắc & Kiểu Chữ Toàn Cục
* **Nhiệm vụ của AI:** Tạo tệp cấu hình lõi (`pearson_physics_tokens.sty` nếu dùng LaTeX/TikZ hoặc `pearson_physics_tokens.css` nếu dùng Web/Paged.js) chứa toàn bộ biến số sau:
  * **Khổ trang & Lề:** Tỷ lệ `0.77:1` (`210mm × 275mm`); `margin_top = 38pt`, `margin_bottom = 40pt`, `margin_inner = 36pt`, `margin_outer = 38pt`.
  * **Hệ Màu Ngữ Nghĩa (14 màu chuẩn):**
    * Nền trang thường: `#FFFFFF` | Nền trang `Summary` & hộp `Key Terms`: `#FDF7D5`
    * Xanh chủ đạo (Pearson Navy): `#0F3D5E` | Xanh thanh tiêu đề hộp (Slate Blue): `#1B5E80`
    * Nền hộp chiến lược/kiểm tra (Ice Cyan): `#EBF5F8` | Viền hộp xanh: `#8FBED1`
    * Nền hộp `Frontiers of Research`: `#EEF3F6` | Nền hàng chẵn bảng: `#F5FAFC`
    * Đỏ cam nhấn (Pearson Vermilion): `#E03C1F` | Nền hộp `Caution`: `#FDF2F0`
    * Hồng nhấn chữ số có nghĩa (`Summary`): `#C81E78`
    * Bảng màu vectơ chuẩn: Vectơ cơ sở $\vec{A}, \vec{B}$ (`#B57C2A`), Vectơ phụ/trung gian $\vec{D}, \vec{E}, -\vec{B}$ (`#0077B6`), Vectơ kết quả $\vec{R}, \vec{C}$ (`#E03C1F`), Vectơ cam phụ (`#E68A3E`).
    * Màu chữ chính: `#1A1A1A` | Màu chữ phụ/Header: `#475569` | Đường kẻ mảnh: `#B8C2CC` / `#CBD5E1`.
  * **Hệ Phông Chữ & Tỷ Lệ Cỡ Chữ (Base `1.0x = 10pt`):**
    * Serif văn bản chính: *Minion Pro / Garamond / Times* (`10pt`, `Leading: 1.35`).
    * Sans-serif điều hướng/tiêu đề/bảng: *Helvetica Neue / Frutiger / Arial*.
    * Thang tỷ lệ: Số chương khổng lồ (`7.0x` = `70pt`), Drop Cap (`3.4x` = `34pt`), Tiêu đề chương (`2.35x` = `23.5pt`), Tiêu đề `SUMMARY`/`DETAILED CONTENTS` (`2.35x`), `PROBLEMS` (`1.9x`), Tiêu đề mục `1.1` (`1.4x`), Tiêu đề hộp (`0.95x`), Văn bản trong hộp (`0.92x`), Chú thích hình (`0.85x`), Running Header (`0.82x`), Chân trang bản quyền (`0.68x`).
* **Thước đo kiểm soát (QG-1.1):**
  * [ ] Biên dịch thử nghiệm tệp token không báo bất kỳ lỗi cú pháp nào.
  * [ ] Toàn bộ 14 mã màu HEX và 10 biến cỡ chữ được định nghĩa thành hằng số (không viết cứng giá trị rời rạc).

### Step 1.2: Xây Dựng Hệ Lưới Phản Chiếu Trang Đôi (Mirrored Page Grid Engine)
* **Nhiệm vụ của AI:** Lập trình cơ chế tự động nhận diện **Trang Lẻ (Odd/Recto)** và **Trang Chẵn (Even/Verso)** để đảo trục bố cục:
  * **Lưới 2 Cột Bất Đối Xứng (Asymmetric 2-Column Grid):**
    * *Trang Lẻ:* Cột nội dung chính bên trái (`65.5%`) + Khe cột (`3.5%` = `16pt`) + Cột lề ngoài bên phải (`31.0%`). Số trang in đậm đặt ở **góc trên bên phải** Running Header.
    * *Trang Chẵn:* Cột lề ngoài bên trái (`31.0%`) + Khe cột (`3.5%` = `16pt`) + Cột nội dung chính bên phải (`65.5%`). Số trang in đậm đặt ở **góc trên bên trái** Running Header.
  * **Lưới Mở Rộng Toàn Chiều Rộng (`Full-Width Span` – `100%`):** Cho phép chèn các khối `Problem-Solving Strategy` 2 cột, `Example` 2 cột, `Test Your Understanding`, và băng sơ đồ `Figure 1.13`, `1.14` vượt qua ranh giới cột lề mà không phá vỡ luồng văn bản trên/dưới.
  * **Lưới 3 Cột Đều (`3-Column Problem Grid`):** Chia vùng nội dung thành 3 cột bằng nhau (`31.2%` mỗi cột, 2 khe cột `3.2%`).
  * **Running Header & Copyright Footer cố định:** Kẻ đường ngang `0.5pt` màu `#B8C2CC` dưới Running Header; gắn dòng bản quyền `6.8pt` sát mép dưới cùng mọi trang.
* **Thước đo kiểm soát (QG-1.2):**
  * [ ] Xuất thử 2 trang trắng khung lưới (1 trang chẵn, 1 trang lẻ): đo kiểm tỷ lệ cột chính/cột lề đạt chính xác `65.5% : 31.0%` (sai số `< 0.5%`).
  * [ ] Vị trí số trang và đường kẻ Running Header phản chiếu đối xứng qua gáy sách.

---

## PHASE 2: CHẾ TẠO THƯ VIỆN COMPONENT NGUYÊN TỬ (ATOMIC UI & PEDAGOGICAL COMPONENTS)

**Mục tiêu Phase 2:** Xây dựng 9 khối chức năng độc lập (Components) dưới dạng các hàm/macro tái sử dụng. Mỗi lần gọi AI chỉ tập trung code đúng **1 Component**.

### Step 2.1: Khối Cảnh Báo Nội Tuyến (`CautionBox`)
* **Đặc tả thực thi:** Hộp rộng `100%` cột chính (`65.5%`), nền `#FDF2F0`, góc vuông `0px`, không viền trái/phải, trên và dưới có 2 đường kẻ ngang `1.5pt` màu `#E03C1F`. Padding `8pt 10pt`. Mở đầu bằng `CAUTION` (`9.5pt`, `Bold`, `UPPERCASE`, `#E03C1F`) + Tiêu đề (`9.5pt`, `Bold`, `#1A1A1A`) + Nội dung (`9.1pt`, `Justified`).
* **Thước đo kiểm soát (QG-2.1):** Độ dày 2 đường kẻ ngang đúng `1.5pt`; màu nền `#FDF2F0`; khoảng cách trên/dưới hộp đạt `11pt–13pt`.

### Step 2.2: Khối Chiến Lược Giải Toán (`StrategyBox` – 2 biến thể: 1 cột & 2 cột)
* **Đặc tả thực thi:** Khung chữ nhật góc vuông `0px`, nền `#EBF5F8`, viền 4 cạnh `0.75pt` màu `#8FBED1`. Đỉnh hộp có thanh băng đặc cao `~20pt` màu `#1B5E80` chứa chữ trắng `Problem-Solving Strategy X.Y` (`Bold`) + Tên chủ đề (`Regular`). Bên trong padding `10pt`, gồm 4 đoạn văn bắt đầu bằng từ khóa in hoa đậm màu `#E03C1F`: `IDENTIFY`, `SET UP`, `EXECUTE`, `EVALUATE`. Hỗ trợ tham số `columns=1` (rộng `65.5%`) và `columns=2` (rộng `100%`, chia đôi `48.5% | 3% | 48.5%`).
* **Thước đo kiểm soát (QG-2.2):** Kiểm tra đủ 4 từ khóa màu `#E03C1F`; thanh tiêu đề `#1B5E80` không bị tràn chữ; khoảng cách giữa các bước là `6pt`.

### Step 2.3: Khối Ví Dụ Giải Mẫu (`WorkedExampleBox` – 2 cột + Triệt tiêu đơn vị + Huy hiệu `(MP)`)
* **Đặc tả thực thi:** Rộng `100%` vùng nội dung. Mở đầu bằng đường kẻ ngang `1.2pt` màu `#0F3D5E`, dưới là tiêu đề `Example X.Y` (`Bold`, `#0F3D5E`) + Tên ví dụ (`Bold`, `#1A1A1A`) căn trái và huy hiệu `(MP)` căn sát mép phải. Thân chia 2 cột (`48.5% | 3% | 48.5%`): Đề bài $\rightarrow$ `SOLUTION` (`#0F3D5E`) $\rightarrow$ các bước `IDENTIFY AND SET UP:`, `EXECUTE:`, `EVALUATE:` (`#E03C1F`). Tích hợp macro gạch chéo đơn vị (`\cancelunit`) nét `0.6pt` góc `50°` màu `#E03C1F`. Kết thúc bằng đường kẻ ngang `0.75pt` màu `#0F3D5E` (hoặc nhãn `Continued` màu `#E03C1F` ở góc dưới phải nếu ngắt trang).
* **Thước đo kiểm soát (QG-2.3):** Huy hiệu `(MP)` thẳng hàng mép phải; nét gạch chéo triệt tiêu đơn vị cắt chính xác qua ký tự đơn vị mà không che khuất số.

### Step 2.4: Khối Kiểm Tra Nhanh (`TestYourUnderstandingBand`)
* **Đặc tả thực thi:** Dải băng rộng `100%` vùng nội dung, nền `#EBF5F8`, giới hạn trên/dưới bằng 2 đường ngang `0.75pt` màu `#8FBED1`, padding `8pt 10pt`. Mở đầu cùng dòng bằng `Test Your Understanding of Section X.Y` (`9.5pt`, `Bold`, `#0F3D5E`) + câu hỏi và các phương án `(i)`–`(v)`.
* **Thước đo kiểm soát (QG-2.4):** Chiều cao dải băng tự co giãn ôm sát nội dung với khoảng đệm trên/dưới đều `8pt`.

### Step 2.5: Khối Bảng Dữ Liệu Học Thuật (`AcademicZebraTable`)
* **Đặc tả thực thi:** Rộng `100%` cột chính (`65.5%`), góc vuông `0px`, không đường kẻ dọc. Hàng tiêu đề nền `#1B5E80` chữ trắng `Bold` (`8.8pt`). Các hàng dữ liệu xen kẽ nền `#EBF5F8` (hàng lẻ) và `#F5FAFC` (hàng chẵn), ngăn cách bởi đường ngang `0.6pt` màu `#8FBED1`, đóng đáy bằng đường ngang `1.0pt` màu `#1B5E80` và dòng `Note:` (`8.2pt`) bên dưới.
* **Thước đo kiểm soát (QG-2.5):** Không xuất hiện bất kỳ đường kẻ dọc nào; tỷ lệ 2 cột bên trong bảng khớp `32% : 68%`.

### Step 2.6: Khối Chuyên Đề Cột Lề (`FrontiersOfResearchSidebar`)
* **Đặc tả thực thi:** Đặt tại cột lề phải (`33.0%` rộng), nền `#EEF3F6`, viền `0.75pt` màu `#0F3D5E`. Đỉnh hộp có dải băng `#0F3D5E` chứa chữ trắng `FRONTIERS OF RESEARCH` (`9.5pt`, `Bold`, `UPPERCASE`). Phần đầu chia khung ảnh chân dung (`42%` rộng hộp, tỷ lệ `3:4`) bên trái và khối tên `MICHAEL TOBAR` (`10.5pt`, `Bold`, `#0F3D5E`) + đơn vị công tác (`8.5pt`, `Italic`) bên phải, ngăn cách bởi đường kẻ mảnh `0.5pt`; phần thân dưới chữ Sans-serif `8.6pt` trải `100%` chiều rộng hộp.
* **Thước đo kiểm soát (QG-2.6):** Văn bản bao quanh khung ảnh chân dung không bị đè chữ; khoảng đệm lề trong hộp đồng nhất `10pt`.

### Step 2.7: Khối Nhãn Mở Đầu Chương & Mục Tiêu Học Tập (`ChapterOpenerKit`)
* **Đặc tả thực thi:**
  * *Ảnh Hero + Tab Số Chương:* Ảnh tràn lề `100%` rộng, `42%` cao trang. Đè lên góc ngoài trên cùng (phải với trang lẻ, trái với trang chẵn) là khối hình học màu `#CCCCCC` (`115pt × 130pt`) có cạnh trong bo cong bán kính `R = 140pt`, chứa số chương Serif `70pt` màu `#E03C1F`.
  * *Khối câu hỏi ảnh `?` & `LEARNING GOALS`:* Đặt ở cột ngoài (`28%` rộng), gồm dấu `?` đỏ cam `14pt` + chú thích ảnh; bên dưới là đường kẻ `0.6pt`, tiêu đề `LEARNING GOALS` (`12pt`, `Bold`, `#0F3D5E`) và danh sách gạch đầu dòng chấm tròn `3.5pt` màu `#E03C1F`.
  * *Drop Cap mở đoạn:* Chữ cái đầu đoạn văn dẫn nhập cao đúng `3 dòng`, font Serif `34pt` màu `#E03C1F`.
* **Thước đo kiểm soát (QG-2.7):** Đường cong khối xám `#CCCCCC` mượt, không gãy khúc; Drop Cap thẳng hàng đỉnh với dòng 1 và thẳng hàng đáy với dòng 3.

---

## PHASE 3: CHẾ TẠO KHO SƠ ĐỒ KỸ THUẬT & MINH HỌA VECTOR (VECTOR ILLUSTRATION PIPELINE)

**Mục tiêu Phase 3:** AI lập trình riêng lẻ từng hình vẽ bằng TikZ hoặc SVG thuần túy, kiểm tra hình học độc lập trước khi đưa vào trang.

### Step 3.1: Nhóm Sơ Đồ Lý Thuyết (`Figure 1.2`, `Figure 1.8`, `Figure 1.12`, `Figure 1.13`, `Figure 1.14`)
* **Quy chuẩn bắt buộc cho AI vẽ vector:**
  * Mọi đầu mũi tên vectơ dùng kiểu tam giác thuôn đặc (`Stealth`), độ dày thân mũi tên: `1.8pt` (vectơ cơ sở `#B57C2A` / `#0077B6`) và `2.1pt` (vectơ kết quả `#E03C1F`).
  * `Figure 1.8`: Vẽ khối trụ elip tỷ lệ `3.2:1` màu `#D69E8E`, thước dây `#F6C884` chia vạch `0.4pt`, hai bàn tay nét mảnh `#334155` nền `#E2E8F0`, và 2 đường cong Bézier chấm bi (`1.0pt dotted`, `#0077B6`) chỉ vào `424 mm` và `135 mm`.
  * `Figure 1.13` & `1.14`: Xuất dưới dạng băng ngang rộng `100%` trang (`~174mm`), chia 5 ô đều (`20%` mỗi ô) cho `1.13` và 2 vùng so sánh (`48% : 52%`) cho `1.14`, ngăn cách bằng đường dọc `0.5pt` màu `#CBD5E1`.
* **Thước đo kiểm soát (QG-3.1):**
  * [ ] Không có nhãn chữ toán học ($\vec{A}, \vec{B}, \vec{R}, 45^\circ$) nào chạm hoặc cắt ngang thân mũi tên vectơ.
  * [ ] Khi ghép nối đuôi (`head-to-tail`), tọa độ gốc vectơ sau trùng khít tọa độ đỉnh vectơ trước (`sai số = 0pt`).

### Step 3.2: Nhóm 5 Sơ Đồ Trang Tổng Kết (`Summary Diagrams`) & 6 Sơ Đồ Bài Tập (`Figures 1.33–1.38`)
* **Quy chuẩn bắt buộc cho AI vẽ vector:**
  * *5 Sơ đồ `Summary`:* Vẽ trên nền trong suốt để đặt nổi trên nền vàng kem `#FDF7D5`; riêng sơ đồ chiếu tọa độ góc trên phải sử dụng dấu ngoặc nhọn (`curly braces`) màu hồng `#C81E78` ôm trọn $R_x, R_y$.
  * *6 Sơ đồ Bài Tập (`Figures 1.33–1.38`):* Khóa cứng chiều rộng đúng bằng `100%` cột bài tập (`31.2%` trang `≈ 54mm`). `Figure 1.33` dùng nền `#D8E8D2`, đường trắng viền `0.4pt`, điểm hoa thị `#C81E78` và la bàn `N-S-E-W`.
* **Thước đo kiểm soát (QG-3.2):**
  * [ ] Chiều rộng xuất file của `Figures 1.33–1.38` bằng chính xác `54mm` (không bị co giãn làm biến dạng cỡ chữ nhãn bên trong hình).

---

## PHASE 4: LẮP RÁP 5 MẪU TRANG HOÀN CHỈNH (FULL-PAGE TEMPLATE ASSEMBLY)

**Mục tiêu Phase 4:** Kết hợp Hệ Lưới (Phase 1) + Components (Phase 2) + Vector Graphics (Phase 3) để xuất ra 5 loại trang hoàn chỉnh đại diện cho toàn bộ cuốn sách.

| Step | Loại Trang Cần Lắp Ráp | Tài Liệu Tham Chiếu | Cấu Trúc Lắp Ráp & Thước Đo Kiểm Soát Chất Lượng (Quality Gate) |
| :--- | :--- | :--- | :--- |
| **Step 4.1** | **Mục Lục Tóm Tắt & Chi Tiết** (`Brief & Detailed Contents`, trang `vi`–`xi`) | `brief_contents.md`<br>`detailed_contents.md` | **Cấu trúc:** Trang `vi` có tiêu đề lớn `DETAILED / CONTENTS` (`22pt`, `#0F3D5E`) + danh sách tiền đề + lưới 2 cột đều có đường kẻ dọc giữa `0.5pt`. Bên trong mỗi cột chia 3 trục con: Mã mục (`14%`) \| Tên mục (`72%`) \| Số trang căn phải (`14%`).<br>**QG-4.1:** Toàn bộ số trang (La Mã & Ả Rập) thẳng hàng tuyệt đối theo trục dọc phải; dấu `*` không làm lệch cột mã số. |
| **Step 4.2** | **Trang Mở Đầu Chương** (`Chapter Opener` – Lẻ & Chẵn, trang `1` & `34`) | `chapter_opener.md` | **Cấu trúc:** Ghép `ChapterOpenerKit` (Step 2.7) với cột văn bản Serif dẫn nhập (`68%`) và cột `LEARNING GOALS` (`28%`). Kiểm tra chế độ phản chiếu trang lẻ/chẵn.<br>**QG-4.2:** Tỷ lệ ảnh Hero đạt `42%` chiều cao trang; khối số chương bo cong `#CCCCCC` bám khít mép ngoài trang. |
| **Step 4.3** | **Trang Nội Dung Lý Thuyết & Biến Thể** (Trang `2`, `3`, `5`, `7`, `9`, `10`, `13`) | `body_spread.md`<br>`frontiers_box.md`<br>`table_and_diagram.md`<br>`example_box.md`<br>`test_your_understanding.md`<br>`caution_and_diagrams.md` | **Cấu trúc:** Lắp ráp lần lượt các biến thể trang nội dung bằng cách gọi các Component tương ứng (`CautionBox`, `StrategyBox`, `WorkedExampleBox`, `TestYourUnderstandingBand`, `AcademicZebraTable`, `FrontiersOfResearchSidebar`) vào lưới phản chiếu trang chẵn/lẻ.<br>**QG-4.3:** Không xảy ra hiện tượng mồ côi tiêu đề (`Widow/Orphan headings`); các khối `Full-Width Span` căn thẳng mép trái và phải với cả cột chính lẫn cột lề. |
| **Step 4.4** | **Trang Tổng Kết Chương** (`Chapter Summary`, trang `27`) | `chapter_summary.md` | **Cấu trúc:** Phủ nền `#FDF7D5` toàn vùng nội dung; Header `CHAPTER 1 / SUMMARY` (`#0F3D5E`); chia 7 hàng ngang ngăn cách bởi đường kẻ `0.5pt` màu `#C8BFA8`; mỗi hàng chia 2 cột đối chiếu (`48.5%` lý thuyết trái \| `48.5%` phương trình & sơ đồ vectơ phải); tô màu `#C81E78` cho các chữ số có nghĩa mẫu.<br>**QG-4.4:** Số hiệu phương trình `(1.10)`–`(1.27)` căn sát mép phải cột; 5 sơ đồ vectơ nằm gọn trong nửa phải từng hàng. |
| **Step 4.5** | **Trang Thuật Ngữ, Đáp Án & Bài Tập** (`Key Terms & Problems`, trang `28`–`31`) | `end_of_chapter_problems.md` | **Cấu trúc:** Nửa trên trang `28` chia 2 cột (`Key Terms` nền `#FDF7D5` chia 2 tiểu cột bên trái \| Đáp án mở đầu có dấu `?` đỏ cam & đáp án trắc nghiệm bên phải). Nửa dưới trang `28` và toàn bộ trang `29`–`31` chuyển sang **Lưới 3 cột đều (`31.2%`)** cho `Exercises` và `Problems`, nhúng `Figures 1.33–1.38` nội tuyến trong cột.<br>**QG-4.5:** Cả 3 cột bài tập có mép dưới thẳng hàng đồng đều; các phân mục `Section X.Y` in đậm nổi bật rõ ràng. |

---

## PHASE 5: KIỂM TOÁN TỔNG THỂ & NGHIỆM THU TỰ ĐỘNG (FINAL AUDIT & QA CHECKLIST)

Trước khi bàn giao sản phẩm cuối cùng, AI thực hiện bước tự kiểm tra chéo (Self-Verification Pass) dựa trên **5 chỉ số định lượng bắt buộc**:

1. **Kiểm Toán Lưới & Căn Lề (Grid & Alignment Audit):**
   * Xác minh 100% trang lẻ có số trang nằm bên phải và cột lề nằm bên phải; 100% trang chẵn có số trang nằm bên trái và cột lề nằm bên trái.
   * Xác minh sai số căn lề dọc của các khối `Full-Width Span` so với biên ngoài của lưới 2 cột là `0pt`.
2. **Kiểm Toán Bảng Màu Ngữ Nghĩa (Semantic Color Audit):**
   * Quét mã nguồn đảm bảo không tồn tại mã màu ngoài danh sách 14 token đã khóa ở `Step 1.1`.
   * Kiểm tra độ tương phản giữa chữ và nền (ví dụ: chữ `#1A1A1A` trên nền `#EBF5F8` và `#FDF7D5` đạt tỷ lệ tương phản `> 12:1`, chuẩn WCAG AAA).
3. **Kiểm Toán Phân Cấp Chữ & Toán Học (Typography & Math Audit):**
   * Kiểm tra toàn bộ biến số đại số được in nghiêng ($E, m, c, v_x$), đơn vị đo lường và vectơ được định dạng đúng chuẩn ($\text{km/h}, \vec{A}, \hat{i}$), không dính lỗi font hoặc tràn lề công thức.
4. **Kiểm Toán Sơ Đồ & Chú Thích (Diagram & Callout Audit):**
   * Kiểm tra 100% hình vẽ đều có nhãn số (`Figure X.Y` in đậm màu `#0F3D5E`), đường gióng không cắt chữ, và mũi tên vectơ đúng mã màu quy định.
5. **Kiểm Toán Xuất Bản (Print & Export Readiness):**
   * Xuất tệp PDF vector độ phân giải chuẩn xuất bản (`300 DPI` cho ảnh raster Hero, vector thuần cho chữ và sơ đồ), không còn cảnh báo `Overfull \hbox` (nếu dùng LaTeX) hoặc lỗi tràn khung `overflow` (nếu dùng HTML/CSS).
# Kế Hoạch Thực Thi Chi Tiết Phase 3 — Tính Năng Sư Phạm Thế Hệ Mới & Tích Hợp Hệ Sinh Thái `olympcalc` / `fastgeo` (`cornellnote.sty`)

* **Mã kế hoạch:** `plan-003`
* **Tên tệp lưu trữ:** `plans/plan-003_2026-11-17_cornellnote-phase3-pedagogical-ecosystem-integration.md`
* **Căn cứ kiểm toán:** `reviews/rev-001_2026-11-17_cornellnote-package-audit.md` (`rev-001`, Mục 6 - Phase 3)
* **Kế hoạch tiền đề:**
  * `plans/plan-001_2026-11-17_olympcalc-v2-master-execution-plan.md` (`olympcalc` v2 Backend)
  * `plans/plan-001_2026-11-17_cornellnote-phase1-expl3-migration.md` (Phase 1 `expl3` Core)
  * `plans/plan-002_2026-11-17_cornellnote-phase2-performance-layout-print.md` (Phase 2 Layout & Print)
* **Đối tượng tác động:** `cornellnote.sty` (từ v3.0-beta $\rightarrow$ v3.0.0 Gold Release)
* **Ngày lập kế hoạch:** 2026-11-17
* **Vai trò Thực thi:** Principal TeX Systems Architect, EdTech Product Lead & Ecosystem Integrator

---

## 1. TỔNG QUAN MỤC TIÊU & KIẾN TRÚC TÍCH HỢP PHASE 3

Sau khi hoàn thiện lõi `expl3` ở Phase 1 (`plan-001`) và tối ưu hóa tốc độ vẽ lưới / đa khổ giấy ở Phase 2 (`plan-002`), Phase 3 nâng cấp `cornellnote.sty` từ một gói định dạng tĩnh thành **Nền tảng Xuất bản Học liệu Thông minh (Automated STEM Workbook & Spaced-Repetition Publishing Platform)** thông qua 5 phân hệ:

1. **Hệ thống Mục lục & Chỉ mục Từ khóa Tự động 2 lượt (`Two-Pass Auto-Index & Tag Registry`):** Loại bỏ việc gõ tay từng dòng `\CornellIndexRow{code}{title}{page}`. Tự động thu thập mọi bài học từ `\CornellHeader`, thẻ công thức `CornellFormulaCard` và từ khóa `\CueTag` qua tệp `.aux` để dựng bảng theo dõi tiến độ ôn tập tự động.
2. **Kiến trúc Phiếu Trả lời Trắc nghiệm Động (`Dynamic Multi-Zone \QCAnswerSheet` — giải quyết triệt để lỗi `B6`):** Giải phóng `CornellQuickCheck` khỏi giới hạn cứng 8 câu (4 ABCD + 2 Đ/S + 2 Trả lời ngắn). Tự động nhận diện số lượng câu hỏi thực tế trong đề hoặc theo cấu hình khóa để tính toán lại độ rộng 3 phân khu (Zone I, II, III) và dàn trang phiếu tô bóng tự động.
3. **Hệ thống Quản lý Thẻ nhớ Lặp lại Ngắt quãng (`Flashcard Spaced-Repetition Exporter`):** Thu thập toàn bộ các thẻ `\CueFlashcard{front}{back}` trong tài liệu để: (a) xuất ra tệp `.csv` / `.tsv` chuẩn UTF-8 nạp trực tiếp vào **Anki / Quizlet**, và (b) dàn thành trang thẻ cắt rời 2 mặt (`\CornellPrintFlashcards`) tự động đảo gương mặt trước – mặt sau để in ấn.
4. **Cầu nối Tích hợp Động cơ `olympcalc` & `fastgeo` (`Backend Payload Adapter Layer`):** Biến các khung đồ họa của `cornellnote` (`\CornellGraphSketchPad`, `\CSMicroGraph`, `\CSCubicCurve`, và hộp `CornellVariationCard` mới) thành các **Frontend Consumers** tiêu thụ trực tiếp `CurvePathPayload`, `VariationTablePayload`, `SpecialPointsPayload` từ `olympcalc` v2 và tọa độ hình học từ `fastgeo`.
5. **Hệ thống Mã QR Vector Thực & Siêu liên kết Học liệu Số (`Smart Vector QR & Digital Companion`):** Thay thế ma trận giả lập `\cn@qr` (dòng 508 của v2.1) bằng mã QR chuẩn ISO/IEC 18004 có thể quét thực tế bằng camera điện thoại/máy tính bảng, tích hợp vào bìa sách, đầu trang Cheat-sheet và từng đề kiểm tra nhanh.

---

## 2. BƯỚC 1 — HỆ THỐNG MỤC LỤC & CHỈ MỤC CÔNG THỨC TỰ ĐỘNG (`AUTO-INDEX & TAG REGISTRY`)

> **Vấn đề gốc ở v2.1 (dòng 346–380):** Người dùng phải tự tra số trang và gõ thủ công từng lệnh `\IndexRow{C1.01}{Đạo hàm và cực trị}{3}` bên trong môi trường `CornellIndexTable`. Khi thêm/bớt nội dung làm nhảy số trang, toàn bộ mục lục và siêu liên kết `\hyperlink{page.#3}` bị lệch hoàn toàn.

### 1.1. Cơ chế Ghi/Đọc Dữ liệu Mục lục qua Tệp `.aux`

* [x] **1.1.1. Khai báo cấu trúc lưu trữ mục lục trong bộ nhớ `expl3`:**
  * Khai báo `\seq_new:N \g__cornell_autoindex_seq` lưu danh sách các bản ghi mục lục đã nạp từ lượt biên dịch trước.
  * Mỗi bản ghi trong `\g__cornell_autoindex_seq` là một danh sách khóa–giá trị chuẩn:
    ```latex
    {
      kind    = { lesson | formula | cheatsheet | quickcheck },
      chapter = { 01 },
      code    = { C01.B01 },
      title   = { Tính đơn điệu và cực trị của hàm số },
      page    = { 5 },
      target  = { cn.idx.1 }
    }
    ```
* [x] **1.1.2. Viết hàm ghi vào `.aux` (`\__cornell_index_write_entry:nnnnn`):**
  * Mở rộng lệnh `\CornellHeader` với tham số tùy chọn dạng khóa–giá trị `\CornellHeader[code=B01, index=true]{<topic>}{<lesson>}`:
    * Tự động sinh mã bài mặc định `CH\two@digits{\g__cornell_active_chapter_int}.\two@digits{\g__cornell_lesson_int}` nếu người dùng không truyền khóa `code`.
    * Đặt đích nhảy chính xác `\hypertarget{cn.idx.\int_use:N \g__cornell_idx_cnt_int}{}` ngay tại vị trí Header.
    * Ghi lệnh `\CornellAuxIndexEntry{lesson}{<chap>}{<code>}{<topic> — <lesson>}{\thepage}{cn.idx.<n>}` vào tệp `@auxout` tại thời điểm shipout trang đó (dùng `\iow_shipout_x:Nn` để số trang `\thepage` chính xác tuyệt đối 100%).
  * Tùy chọn tự động ghi nhận thêm các hộp `CornellFormulaCard[<code>]{<name>}` vào chỉ mục công thức khi bật khóa `\CornellSetup{index-formulas=true}`.

### 1.2. Nâng cấp `CornellIndexTable` Hỗ trợ Cả Chế độ Tự động và Thủ công

* [x] **1.2.1. Bổ sung lệnh `\CornellPrintAutoIndex[filter=all|lesson|formula]`:**
  * Nếu người dùng gọi `\CornellIndexPage[auto=true]{<title>}{<subtitle>}`: Tự động duyệt qua `\g__cornell_autoindex_seq`, phân nhóm theo từng chương (`CHƯƠNG 01`, `CHƯƠNG 02`...) và gọi `\CornellIndexRow` cho từng mục mà người dùng không cần gõ tay bất kỳ dòng nào.
  * Nếu `\g__cornell_autoindex_seq` còn rỗng (lượt biên dịch đầu tiên), hiển thị một dòng thông báo nhẹ nhắc biên dịch lần 2 để cập nhật bảng chỉ mục.
  * Vẫn giữ nguyên khả năng gọi `\CornellIndexRow{code}{title}{page}` thủ công bên trong `CornellIndexTable` để đảm bảo tương thích ngược 100%.
* [x] **1.2.2. Bảng Chỉ mục Từ khóa Phản xạ (`\CornellPrintTagIndex`):**
  * Mỗi lần người dùng gọi `\CueTag{<keyword>}`, gói tự động ghi nhận cặp `{<keyword>}{\thepage}` vào danh sách chỉ mục từ khóa `\g__cornell_tag_index_prop` (gom nhóm các số trang có cùng từ khóa, ví dụ: `TIỆM CẬN NGANG -> tr. 12, 15, 28`) để có thể in bảng tra cứu thuật ngữ ở cuối sách.

---

## 3. BƯỚC 2 — KIẾN TRÚC PHIẾU TRẢ LỜI TRẮC NGHIỆM ĐỘNG (`DYNAMIC MULTI-ZONE \QCAnswerSheet` — SỬA LỖI `B6`)

> **Vấn đề gốc ở v2.1 (dòng 816–850):** Hàm `\QCAnswerSheet` đóng cứng vòng lặp `\foreach \cn@q in {1,2,3,4}` cho Zone I (ABCD), `{5/7.5, 6/10.3}` cho Zone II (Đúng/Sai), và `{7/3.15, 8/2.15}` cho Zone III (Trả lời ngắn). Nếu đề kiểm tra có 6 câu ABCD hoặc 3 câu Đúng/Sai, hoặc đánh số câu theo thứ tự khác, phiếu trả lời sẽ bị hỏng hoàn toàn.

### 2.1. Thuật toán Tự động Phân tích Cấu trúc Đề theo Từng Trang (`Per-Sheet Question Introspection`)

* [x] **2.1.1. Tách biệt danh sách câu hỏi theo từng loại trong `CornellQuickCheck`:**
  * Khi bắt đầu môi trường `CornellQuickCheck`, khởi tạo 3 danh sách cục bộ của đề hiện tại:
    * `\g__cornell_qc_zone_c_seq`: Danh sách số thứ tự các câu thuộc loại `C` (`\QCChoice` — Trắc nghiệm 4 lựa chọn ABCD).
    * `\g__cornell_qc_zone_t_seq`: Danh sách số thứ tự các câu thuộc loại `T` (`\QCTrueFalse` — Trắc nghiệm Đúng/Sai 4 ý a, b, c, d).
    * `\g__cornell_qc_zone_s_seq`: Danh sách số thứ tự các câu thuộc loại `S` (`\QCShortAnswer` — Trả lời ngắn 4 ô số).
  * Mỗi khi gọi `\QCChoice`, `\QCTrueFalse`, hoặc `\QCShortAnswer`, hàm đăng ký `\__cornell_qc_register:nnn` tự động đẩy số thứ tự câu hiện tại vào đúng `seq` tương ứng dựa trên loại câu hỏi, **không phụ thuộc vào việc câu đó mang số thứ tự mấy**.
* [x] **2.1.2. Khóa cấu hình ghi đè bố cục phiếu trong `CornellQuickCheck`:**
  * Bổ sung các khóa cho môi trường `\begin{CornellQuickCheck}[...]`:
    * `sheet-layout = auto | standard | compact | none` (mặc định `auto`: tự động co giãn theo số câu thực tế trong môi trường; `standard`: giữ giao diện 4–2–2 chuẩn; `none`: ẩn phiếu trả lời dưới đáy trang và trả lại `bottom=1.8cm` cho phần câu hỏi).
    * `notes-box = true | false` (bật/tắt ô `"TỰ RÚT KINH NGHIỆM / LỖI SAI CẦN TRÁNH"` ở góc phải phiếu để nhường chỗ khi số lượng câu hỏi lớn, ví dụ 8 câu ABCD + 4 câu Đ/S + 4 câu Trả lời ngắn).

### 2.2. Động cơ Dàn Trang Phiếu Tô Bóng Tự Thích Nghi (`Adaptive Bubble Grid Layout`)

* [x] **2.2.1. Tính toán phân bổ chiều ngang và số cột tự động trong `\__cornell_qc_draw_answersheet:`:**
  * Đếm $N_C = \seq_count:N \g__cornell_qc_zone_c_seq$, $N_T = \seq_count:N \g__cornell_qc_zone_t_seq$, $N_S = \seq_count:N \g__cornell_qc_zone_s_seq$.
  * **Zone I (ABCD):**
    * Nếu $1 \le N_C \le 5$: Xếp 1 cột dọc (rộng `4.8cm`), bước dòng tự chia đều trong chiều cao khung `3.3cm`.
    * Nếu $6 \le N_C \le 10$: Tự động chia thành **2 cột con** (Câu $1\dots\lceil N_C/2\rceil$ và Câu $\lceil N_C/2\rceil+1\dots N_C$), mở rộng Zone I sang `7.6cm`.
  * **Zone II (Đúng/Sai):**
    * Tự động dựng đúng $N_T$ khối cột `a b c d` (mỗi khối rộng `2.5cm`), hiển thị đúng nhãn `CÂU <số thực tế>` lấy từ `\g__cornell_qc_zone_t_seq` (thay vì đóng cứng `CÂU 5`, `CÂU 6`).
  * **Zone III (Trả lời ngắn):**
    * Tự động dựng đúng $N_S$ hàng 4 ô vuông (tối đa 4 câu trong 1 cột dọc hoặc 6 câu khi ẩn ô `notes-box`), hiển thị đúng nhãn `Câu <số thực tế>` lấy từ `\g__cornell_qc_zone_s_seq`.
  * Nếu một phân khu nào có $N = 0$ (ví dụ bài kiểm tra chỉ toàn câu ABCD và Trả lời ngắn, không có câu Đúng/Sai): Tự động ẩn phân khu đó và phân bổ lại độ rộng cho các phân khu còn lại!

---

## 4. BƯỚC 3 — TRÌNH XUẤT FLASHCARD LẶP LẠI NGẮT QUÃNG (`ANKI CSV EXPORTER` & `2-SIDED PRINTABLE CARDS`)

> **Mục tiêu:** Biến các lệnh `\CueFlashcard{<front>}{<back>}` mà người biên soạn đã đặt ở cột trái thành một nguồn dữ liệu kép: vừa hiển thị trực quan bên lề trang ghi chép, vừa tự động trích xuất thành bộ thẻ học thông minh.

### 3.1. Bộ Thu thập và Xuất Tệp `.csv` Chuẩn Anki / Quizlet (`export-anki = true`)

* [x] **3.1.1. Lưu trữ dữ liệu Flashcard toàn cục khi gọi `\CueFlashcard`:**
  * Mở rộng cú pháp `\CueFlashcard[tag=, id=]{<front>}{<back>}`.
  * Khai báo `\seq_new:N \g__cornell_flashcards_seq`. Mỗi lần gọi `\CueFlashcard`, ngoài việc đặt hộp vào cột Cue qua `\__cornell_cue_emit:n`, gói đẩy một bản ghi `{chapter}{lesson}{tag}{front}{back}{\thepage}` vào `\g__cornell_flashcards_seq`.
* [x] **3.1.2. Xuất tệp `\jobname-anki.csv` tại thời điểm `\AtEndDocument`:**
  * Bổ sung khóa `\CornellSetup{export-anki = true | false}` (mặc định `false`).
  * Khi `export-anki = true`, mở luồng `\iow_open:Nn \g__cornell_anki_iow { \c_sys_jobname_str -anki.csv }`.
  * Ghi từng dòng theo định dạng chuẩn nhập liệu của Anki (hỗ trợ công thức LaTeX `\( ... \)` / `\[ ... \]` và nhãn phân loại `cornell::ch01`):
    ```text
    "<Front Content>";"<Back Content>";"cornell::ch<XX> <tag> page_<P>"
    ```

### 3.2. Trang In Thẻ Nhớ Cắt Rời Hai Mặt (`\CornellPrintFlashcards`)

* [x] **3.2.1. Thiết kế lưới thẻ nhớ $2 \times 4$ (8 thẻ/trang) có đường cắt rời:**
  * Cung cấp lệnh `\CornellPrintFlashcards[chapter=all|current, layout=duplex|foldable]`:
    * **Chế độ `layout=duplex` (In 2 mặt lật ngang):**
      * Trang lẻ (Mặt trước): Dàn 8 thẻ nhớ trên lưới 2 cột $\times$ 4 hàng (`col=1,2`, `row=1..4`), in câu hỏi `<front>`, mã chương, số trang tham chiếu và viền nét đứt cắt kéo.
      * Trang chẵn kế tiếp (Mặt sau): Tự động **đảo vị trí cột (`col 1` $\leftrightarrow$ `col 2`)** cho cùng 8 thẻ đó để in đáp án `<back>`! Khi in 2 mặt (flip on long edge) và dùng kéo cắt theo đường kẻ, mặt trước và mặt sau của từng thẻ sẽ khớp chính xác 100%.
    * **Chế độ `layout=foldable` (In 1 mặt gấp đôi):** Mỗi hàng gồm Mặt trước ở cột trái và Mặt sau ở cột phải đối diện qua đường cấn gấp giữa trang.

---

## 5. BƯỚC 4 — CẦU NỐI TÍCH HỢP HỆ SINH THÁI `olympcalc` v2 & `fastgeo` (`ECOSYSTEM ADAPTER LAYER`)

> **Nguyên tắc Kiến trúc (Strict SoC):** `cornellnote.sty` vẫn hoạt động độc lập nếu người dùng không nạp `olympcalc` hay `fastgeo`. Khi phát hiện `olympcalc` đã được nạp (`\@ifpackageloaded{olympcalc}`), `cornellnote` kích hoạt các khóa tích hợp cao cấp để tự động dựng đồ thị, bảng biến thiên và vi đồ thị từ đối tượng hàm số trong bộ nhớ.

### 4.1. Nâng cấp `\CornellGraphSketchPad` Tiêu thụ Trực tiếp Đối tượng Hàm số `olympcalc`

* [x] **4.1.1. Bổ sung nhóm khóa vẽ tự động vào `cornellnote/gsp`:**
  * Mở rộng `\CornellGraphSketchPad[...]` với các khóa mới:
    * `plot-func = {<danh sách tên hàm đã khai báo trong olympcalc, ví dụ: f, g>}`
    * `domain = {<xmin>:<xmax>}`, `yrange = {<ymin>:<ymax>}`
    * `show-asymptotes = true | false` (tự động vẽ các đường tiệm cận đứng/ngang/xiên bằng nét đứt màu `cnWarn`)
    * `show-extrema = true | false` (tự động chấm tròn và gióng tọa độ các điểm cực trị / giao điểm từ `SpecialPointsPayload`)
    * `tangent-at = {<x0>}` (tự động gọi `\olympcalc_get_tangents:nN` và vẽ tiếp tuyến tại $x_0$)
* [x] **4.1.2. Cơ chế ánh xạ Hệ tọa độ Toán học sang Hệ tọa độ Lưới Milimét của `GraphSketchPad`:**
  * Khi `plot-func` khác rỗng:
    * Gọi `\olympcalc_get_curve_path:nN { func = ..., range = ..., y_clip = ... } \l__cornell_curve_prop`.
    * Gọi `\olympcalc_get_asymptotes:nN` và `\olympcalc_get_special_points:nN` nếu các cờ tương ứng được bật.
    * Trong chế độ `mode = teacher`: Vẽ đầy đủ đường cong đồ thị màu `cnAccent` (`line width = 0.9pt`), tiệm cận nét đứt màu `cnWarn` và đánh dấu các điểm cực trị.
    * Trong chế độ `mode = student` (kèm khóa `student-hint = points | asymptotes | empty`): Chỉ chấm sẵn các điểm cực trị và vẽ đường tiệm cận mờ trên giấy kẻ ô ly `GraphSketchPad` để **học sinh tự cầm bút nối đường cong đồ thị trong giờ học**, còn bản của giáo viên (`mode = teacher`) có sẵn đường cong hoàn chỉnh!

### 4.2. Nâng cấp `\CSMicroGraph`, `\CSCubicCurve` & Bổ sung Hộp `CornellVariationCard`

* [x] **4.2.1. Mở rộng `\CSMicroGraph` cho trang Cheat-Sheet:**
  * Cho phép gọi `\CSMicroGraph[func = f, domain = -3:3]{<extra tikz>}`: Tự động lấy mẫu thu nhỏ từ `olympcalc` và co tỷ lệ vừa khít khung vi mô $1.8\,\text{cm} \times 1.2\,\text{cm}$ mà không cần gõ lại biểu thức `plot[domain=...]`.
  * Bổ sung các macro nhận diện nhanh đồ thị chuẩn THPT Quốc gia bên cạnh `\CSCubicCurve{+|-}{+|-}` (dòng 1040):
    * `\CSQuarticCurve{+|-}{+|-}`: Đồ thị hàm trùng phương $y = ax^4 + bx^2 + c$ với 4 trường hợp dấu của $(a, ab)$.
    * `\CSRationalCurve{+|-}`: Đồ thị hàm phân thức bậc 1/1 $y = \frac{ax+b}{cx+d}$ với 2 trường hợp dấu của $ad - bc$ kèm 2 đường tiệm cận.
    * `\CSQuadLinearCurve{+|-}{+|-}`: Đồ thị hàm phân thức bậc 2/1 $y = \frac{ax^2+bx+c}{mx+n}$ kèm tiệm cận đứng và tiệm cận xiên.
* [x] **4.2.2. Xây dựng Môi trường/Lệnh mới `\CornellVariationCard` (Thẻ Bảng Biến Thiên Tự động):**
  * Cung cấp lệnh `\CornellVariationCard[title=, func=f, domain=-5:5, student-blank=true|false]`:
    * Gọi `\olympcalc_get_variation_table:nN` lấy `VariationTablePayload` và chuyển qua `olympcalc-tkztab-driver` (hoặc trình dựng bảng nội bộ theo bảng màu `cnPrimary` / `cnAccent`).
    * Đặc biệt hỗ trợ chế độ học tập chủ động: khi `mode = student` và `student-blank = true`, tự động điền hàng $x$, nhưng để trống dấu `...` ở hàng $f'(x)$ và ẩn các giá trị cực trị ở hàng $f(x)$ để học sinh tự điền vào vở; khi chuyển sang `mode = teacher`, toàn bộ dấu $+ / -$ và mũi tên biến thiên xuất hiện đầy đủ.

### 4.3. Khung Hình Học Phẳng & Không Gian Tích Hợp `fastgeo` (`\CornellGeoPad`)

* [x] **4.3.1. Xây dựng lệnh `\CornellGeoPad[width=5.5cm, height=5cm, grid=dot|none, label=]{<fastgeo code>}`:**
  * Tự động căn chỉnh tỉ lệ hình vẽ của gói `fastgeo` vào trong khung phác thảo có viền bo góc đồng bộ với `GraphSketchPad`.
  * Hỗ trợ đặt song song hình vẽ `fastgeo` bên trái và các dòng kẻ chấm viết tay chứng minh hình học (`\CornellFillBlank` / lưới `ruled`) bên phải thông qua lệnh `\CornellGeoSplit{<fastgeo code>}{<notes/proof>}`.

---

## 6. BƯỚC 5 — HỆ THỐNG MÃ QR VECTOR THỰC & HỌC LIỆU SỐ (`SMART VECTOR QR`)

> **Vấn đề gốc ở v2.1 (dòng 506–519):** Macro `\cn@qr` hiện tại dùng công thức đồng dư giả ngẫu nhiên `mod(\cn@i*\cn@i*3+\cn@j*7..., 5)<2` để vẽ một hình vuông giống mã QR trên bìa sau, kèm ghi chú `NOTE: this is vector artwork, not a scannable code`.

### 5.1. Tích hợp Mã QR Vector Quét Thực Tế (`qrcode` / Native Matrix)

* [x] **5.1.1. Nâng cấp `\__cornell_qr_render:nn { <size> } { <url> }`:**
  * Sử dụng `\IfFileExists{qrcode.sty}{\RequirePackage{qrcode}}{}`:
    * Khi hệ thống TeX có gói `qrcode` (có sẵn mặc định trong TeX Live và MiKTeX): Gọi `\qrcode[height=#1, level=M]{#2}` với màu `cnPrimary` để sinh mã QR chuẩn ISO quét được ngay lập tức bằng mọi điện thoại/iPad.
    * Chỉ khi hệ thống biên dịch tối giản không có `qrcode.sty` mới lùi về (fallback) hình vẽ vector trang trí `\cn@qr` và phát một `\msg_warning:nn { cornellnote } { qrcode-fallback }`.
* [x] **5.1.2. Gắn kết Mã QR vào 3 Điểm Chạm Sư phạm:**
  1. **Bìa sau (`\CornellBackCover`, dòng 568):** Tự động mã hóa chuỗi URL truyền trong khóa `website=...` (hoặc khóa mới `qr-url=...`) thành mã QR thật.
  2. **Thanh Bento Header của `CornellCheatSheet` (`qr-url=...`):** Cho phép thêm một ô QR siêu gọn (`1.7cm × 1.7cm`) cạnh ô `CARD #01` để học sinh quét mở video tổng ôn 15 phút của chương đó.
  3. **Thanh Header của `CornellQuickCheck` (`qr-url=...`):** Cho phép gắn mã QR dẫn thẳng tới form nộp đáp án trực tuyến hoặc video chữa chi tiết đề 10 phút.

---

## 7. DANH MỤC KIỂM TRA NGHIỆM THU PHASE 3 (ACCEPTANCE CRITERIA)

Phase 3 và toàn bộ lộ trình `cornellnote.sty` v3.0.0 được nghiệm thu khi vượt qua 100% các bài kiểm thử tích hợp sau:

* [x] **AC-1 (Zero-Touch Auto-Index):** Biên dịch 2 lượt tệp `tests/test-auto-index.tex` có 3 chương và 9 bài học (`\CornellHeader`) cùng 12 thẻ `CornellFormulaCard`: bảng `CornellIndexPage[auto=true]` tự động liệt kê đầy đủ 9 bài học và 12 công thức kèm số trang chính xác và siêu liên kết bấm nhảy đúng vị trí.
* [x] **AC-2 (Dynamic QuickCheck Answer Sheet):** Biên dịch tệp `tests/test-dynamic-qcsheet.tex` với 3 đề kiểm tra có cấu trúc khác nhau:
  * Đề 1: 6 câu ABCD + 2 câu Đúng/Sai + 2 câu Trả lời ngắn (10 câu).
  * Đề 2: 8 câu ABCD + 0 câu Đúng/Sai + 4 câu Trả lời ngắn (12 câu — Zone II tự động ẩn).
  * Đề 3: Chuẩn 4–2–2 (8 câu).
  Cả 3 phiếu trả lời `\QCAnswerSheet` đều tự động dựng đúng số lượng bóng tô, hiển thị đúng số thứ tự câu và tô chính xác đáp án ở chế độ `mode=teacher`.
* [x] **AC-3 (Anki CSV & Duplex Flashcard Sheet):** Biên dịch tệp `tests/test-flashcards-export.tex` với `export-anki=true` và lệnh `\CornellPrintFlashcards[layout=duplex]`:
  * Sinh ra tệp `test-flashcards-export-anki.csv` đúng chuẩn UTF-8 có đủ các thẻ đã khai báo.
  * Trang PDF in thẻ nhớ xếp đúng 8 thẻ/trang, trong đó trang chẵn tự động đảo cột trái $\leftrightarrow$ phải để khớp hoàn hảo với mặt trước ở trang lẻ.
* [x] **AC-4 (Seamless `olympcalc` & `fastgeo` Integration):** Biên dịch tệp `tests/test-ecosystem-bridge.tex` nạp đồng thời `olympcalc`, `fastgeo` và `cornellnote`:
  * Khai báo `\olympcalc_function_new:n { name = f, expr = {x^3 - 3*x + 1}, domain = {-2.5:2.5} }`.
  * Gọi `\CornellGraphSketchPad[plot-func=f, show-extrema=true]` và `\CornellVariationCard[func=f, student-blank=true]`: Bản `student` xuất lưới có chấm sẵn điểm cực trị và bảng biến thiên khuyết dấu; bản `teacher` xuất đồ thị đường cong đầy đủ và bảng biến thiên hoàn chỉnh.
* [x] **AC-5 (Scannable Vector QR):** Biên dịch bìa sau có `website={https://olympiad.vn/ch01}`, dùng trình đọc QR quét trực tiếp trên màn hình PDF xác nhận giải mã ra đúng URL `https://olympiad.vn/ch01`.
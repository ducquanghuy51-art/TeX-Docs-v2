# Kế Hoạch Thực Thi Chi Tiết Phase 0 & Phase 1 — Tái Cấu Trúc Lõi `expl3` & Chuẩn Hóa Không Gian Tên (`cornellnote.sty`)

- **Mã kế hoạch:** `plan-001`
- **Tên tệp lưu trữ:** `plans/plan-001_2026-11-17_cornellnote-phase1-expl3-migration.md`
- **Căn cứ kiểm toán:** `reviews/rev-001_2026-11-17_cornellnote-package-audit.md` (`rev-001`)
- **Đối tượng tác động:** `cornellnote.sty` (từ v2.1 $\rightarrow$ v3.0-alpha)
- **Ngày lập kế hoạch:** 2026-11-17
- **Vai trò Thực thi:** Principal TeX Systems Architect & LaTeX3 (`expl3`) Core Lead

---

## 1. TỔNG QUAN MỤC TIÊU & NGUYÊN TẮC KỶ LUẬT

Mục tiêu của kế hoạch này là dứt điểm toàn bộ các lỗi nghiêm trọng (`B1`–`B5`, `B7`, `B8`, `B12`, `B14`, `B15`) và thanh toán nợ kỹ thuật kiến trúc của `cornellnote.sty` thông qua 5 trụ cột:

1. **Chốt chặn lỗi bố cục & đa engine (`Pre-Phase 1 Hotfixes`):** Đảm bảo không rò rỉ khung nền ở trang cuối của `CornellCheatSheet` / `CornellQuickCheck` và sửa dứt điểm lỗi so sánh chuỗi UTF-8 `Đ`/`S` trên `pdfLaTeX`.
2. **Đơn nhất hóa môi trường `expl3`:** Loại bỏ hoàn toàn 8 cặp đóng/mở `\ExplSyntaxOn ... \ExplSyntaxOff` rời rạc (dòng 61, 286, 328, 540, 581, 604, 658, 690, 777, 905, 1007). Chuyển sang `\ProvidesExplPackage` với một hệ thống biến có kiểu (`str`, `tl`, `bool`, `int`, `dim`, `seq`, `prop`).
3. **Tập trung hóa `l3keys` & `\ProcessKeyOptions`:** Gom toàn bộ các khóa cấu hình về đầu tệp trước khi xử lý tùy chọn gói để mọi khóa đều hoạt động hợp lệ trong `\usepackage[...]{cornellnote}`.
4. **Cơ sở dữ liệu Câu hỏi & Lời giải bằng `seq`/`prop` + Luồng tệp phụ (`.cnk`):** Xóa bỏ cơ chế sinh hàng nghìn biến toàn cục `\csname cn@q...@\cn@curid\endcsname` (dòng 889–905) và giải quyết triệt để lỗi gãy môi trường `QCExplanation` khi chứa nội dung nhạy catcode (`\verb`, `lstlisting`).
5. **Chuẩn hóa Không gian tên & Cờ tương thích ngược (`shortnames`):** Đưa toàn bộ 22 lệnh/môi trường công khai về tiền tố chuẩn `Cornell...`, đồng thời cung cấp cơ chế alias an toàn qua khóa `shortnames = true | false`.

---

## 2. BƯỚC 0 — LƯỚI AN TOÀN KIỂM THỬ & VÁ LỖI KHẨN CẤP (`P0` HOTFIXES)

> **Quy tắc:** Thực hiện và kiểm chứng ngay các bản vá `P0` trong quá trình chuyển đổi từng phân hệ để làm mốc đối chiếu hồi quy (Regression Baseline).

- [x] **0.1. Thiết lập bộ kiểm thử hồi quy `tests/` cho 3 Engine (`pdflatex`, `xelatex`, `lualatex`):**
  - [x] Tạo `tests/test-options-all.tex`: Nạp `\usepackage[grid=squared, mode=teacher, tabs=false, total-chapters=8, indexkicker={MỤC LỤC}]{cornellnote}` để kiểm chứng lỗi `B1`.
  - [x] Tạo `tests/test-utf8-truefalse.tex`: Chứa `CornellQuickCheck` với `\QCTrueFalse{...}{a}{b}{c}{d}[Đ-S-Đ-S]` và `\QCShortAnswer{...}[-1,5]` biên dịch dưới `pdflatex` (mã hóa T5) để kiểm chứng lỗi `B2` và `B7`.
  - [x] Tạo `tests/test-pagekind-leak.tex`: Kiểm tra chuyển tiếp liên tục giữa `CornellIndexPage` $\rightarrow$ `CornellChapterDivider` $\rightarrow$ trang `notes` $\rightarrow$ `CornellCheatSheet` $\rightarrow$ `CornellQuickCheck[cols=1]` $\rightarrow$ `\CornellPrintAnswerKey[cols=1]` để kiểm chứng lỗi `B3` và `B5`.
- [x] **0.2. Vá lỗi rò rỉ khung nền khi đóng môi trường trang đặc biệt (`B3`, dòng 131, 734, 863, 993):**
  - [x] Trong `\CornellHeader{#1}{#2}` (dòng 131): Thêm kiểm tra nếu không ở đầu trang mới thì gọi `\clearpage` trước khi gán `\g_cornell_topic_tl` và `\g_cornell_lesson_tl`, tuyệt đối không để lệnh giữa trang ghi đè tiêu đề của trang đang chờ shipout.
  - [x] Trong `\cn@cs@end` (dòng 734), `\cn@qc@end` (dòng 863) và cuối `\CornellPrintAnswerKey` (dòng 993): Bắt buộc gọi `\par\clearpage` **trước khi** gọi `\restoregeometry`, `\bool_gset_true:N \g__cornell_showframe_bool` và `\str_gset:Nn \g__cornell_pagekind_str { notes }`.
- [x] **0.3. Vá lỗi đè slot Tab Phụ lục Đáp án lên Chương cuối (`B5`, dòng 977–981):**
  - [x] Trong `\cn@bg@key`: Không gán `\edef\cn@activech{\cn@totch}`. Sửa hàm tính hình học tab `\__cornell_tab_geom:n` để khi ở trang `key` (`\g__cornell_pagekind_str = key`), tổng số slot hiển thị trên dải tab là $\text{total\_chapters} + 1$, trong đó slot cuối cùng ($\text{total\_chapters} + 1$) mang nhãn `"PHỤ LỤC ĐÁP ÁN"` và được tô nổi bật, bảo toàn nguyên vẹn tab của chương cuối.

---

## 3. BƯỚC 1 — KHỞI TẠO KHUNG GÓI `expl3` & BẢNG BIẾN CÓ KIỂU (DÒNG 1–106)

### 3.1. Chuyển đổi Header Gói và Nạp Thư viện Chuẩn
- [x] Thay thế phần khai báo đầu tệp (dòng 48–62) bằng chuẩn LaTeX3 hiện đại:
  ```latex
  \NeedsTeXFormat{LaTeX2e}[2022-06-01]
  \ProvidesExplPackage{cornellnote}{2026/11/17}{3.0}
    {Cornell Math & Science Notebook System (expl3 architecture)}
  ```
- [x] Xóa bỏ `\RequirePackage[utf8]{inputenc}` dư thừa ở dòng 96.
- [x] Thay thế cấu trúc `\ifPDFTeX ... \else ... \fi` (dòng 95–105) bằng nhánh điều kiện chuẩn của `expl3`:
  - Sử dụng `\sys_if_engine_pdftex:TF` để nạp `fontenc` (`T5` hoặc `T1`).
  - Ở nhánh Unicode (`XeTeX` / `LuaTeX`): Kiểm tra xem người dùng đã cấu hình phông chính chưa trước khi đặt mặc định `Latin Modern Roman` / `Sans` / `Mono` (hoặc cung cấp khóa `fontsetup = auto | none` để tránh ghi đè cưỡng bức phông của người dùng).

### 3.2. Ánh xạ Toàn bộ Biến TeX Cổ điển sang Biến `expl3` Có Kiểu
Thực hiện quy hoạch và thay thế toàn bộ các biến `\def\cn@...`, `\newif`, `\newcount`, `\newdimen` rải rác trong tệp bằng bảng biến chuẩn hóa dưới tiền tố nội bộ `__cornell_`:

| Biến cũ (v2.1) | Dòng cũ | Biến `expl3` mới (v3.0) | Kiểu & Phạm vi | Giá trị khởi tạo |
| :--- | :---: | :--- | :--- | :--- |
| `\cn@grid` | 52 | `\g__cornell_grid_str` | `str` (global) | `{dot}` |
| `\cn@showheader` | 53 | `\g__cornell_showheader_bool` | `bool` (global) | `true` |
| `\cn@showsummary` | 54 | `\g__cornell_showsummary_bool` | `bool` (global) | `true` |
| `\cn@mode` | 63 | `\g__cornell_mode_str` | `str` (global) | `{student}` |
| `\if@cornell@showframe` | 71 | `\g__cornell_showframe_bool` | `bool` (global) | `true` |
| `\cn@pagekind` | 320 | `\g__cornell_pagekind_str` | `str` (global) | `{notes}` |
| `\cn@tabs` | 600 | `\g__cornell_tabs_bool` | `bool` (global) | `true` |
| `\cn@totch` | 601 | `\g__cornell_total_chapters_int` | `int` (global) | `6` |
| `\cn@activech` | 602 | `\g__cornell_active_chapter_int` | `int` (global) | `0` |
| `\cn@cnt` | 626 | `\l__cornell_tmp_count_int` | `int` (local) | `0` |
| `\cn@gw`, `\cn@gh` | 283–284 | `\l__cornell_gsp_width_dim`, `\l__cornell_gsp_height_dim` | `dim` (local) | `6cm`, `5cm` |
| `\cn@fw`, `\cn@scw`, `\cn@rowh` | 314, 353, 775 | `\l__cornell_fill_width_dim`, `\l__cornell_scratch_width_dim`, `\l__cornell_row_height_dim` | `dim` (local) | `3cm`, `0pt`, `8mm` |
| `\cn@barx` | 522 | `\l__cornell_barcode_x_dim` | `dim` (local) | `14.2cm` |
| `\cn@qid`, `\cn@kch`, `\cn@kid` | 886–887 | `\g__cornell_question_id_int`, `\l__cornell_chap_iter_int`, `\l__cornell_q_iter_int` | `int` | `0` |
| `\ifcn@qshow`, `\ifcn@qfill` | 773–774 | `\l__cornell_qc_show_bool`, `\l__cornell_qc_fill_bool` | `bool` (local) | `false` |

- [x] Xóa bỏ hoàn toàn các hằng chuỗi so sánh thủ công `\def\cn@s@dot{dot}`, `\def\cn@s@squared{squared}`, `\def\cn@s@ruled{ruled}`, `\def\cn@s@none{none}`, `\def\cn@s@true{true}`, `\def\cn@s@teacher{teacher}`, `\def\cn@s@index{index}`, `\def\cn@s@cheat{cheat}`, `\def\cn@s@quick{quick}`, `\def\cn@s@key{key}` (dòng 65–70, 321, 684, 766, 882).
- [x] Thay mọi phép thử `\ifx\cn@pagekind\cn@s@index` bằng `\str_case:Vn \g__cornell_pagekind_str { {index}{...} {cheat}{...} {quick}{...} {key}{...} {notes}{...} }`.

---

## 4. BƯỚC 2 — HỢP NHẤT HỆ THỐNG KHÓA `l3keys` & XỬ LÝ TÙY CHỌN GÓI (`B1`, `B15`)

- [x] **2.1. Tập trung hóa toàn bộ khóa cấp gói (`cornellnote`) tại một vị trí duy nhất trước `\ProcessKeyOptions`:**
  - Hợp nhất 3 mảnh khai báo rời rạc hiện tại (dòng 62–85, dòng 329–336, dòng 605–613) và bổ sung khóa `shortnames`:
    ```latex
    \keys_define:nn { cornellnote }
      {
        grid .choices:nn = { dot , squared , ruled , none }
          { \str_gset_eq:NN \g__cornell_grid_str \l_keys_choice_tl } ,
        grid .initial:n = { dot } ,

        header .bool_gset:N = \g__cornell_showheader_bool ,
        header .initial:n = { true } ,

        summary .bool_gset:N = \g__cornell_showsummary_bool ,
        summary .initial:n = { true } ,

        mode .choices:nn = { student , teacher }
          { \str_gset_eq:NN \g__cornell_mode_str \l_keys_choice_tl } ,
        mode .initial:n = { student } ,

        tabs .bool_gset:N = \g__cornell_tabs_bool ,
        tabs .initial:n = { true } ,

        total-chapters .int_gset:N = \g__cornell_total_chapters_int ,
        total-chapters .initial:n = { 6 } ,

        active-chapter .int_gset:N = \g__cornell_active_chapter_int ,
        active-chapter .initial:n = { 0 } ,

        tab-label        .tl_gset:N = \g__cornell_tab_label_tl ,
        datelabel        .tl_gset:N = \g__cornell_date_label_tl ,
        pagelabel        .tl_gset:N = \g__cornell_page_label_tl ,
        level1           .tl_gset:N = \g__cornell_level_a_tl ,
        level2           .tl_gset:N = \g__cornell_level_b_tl ,
        level3           .tl_gset:N = \g__cornell_level_c_tl ,
        kicker           .tl_gset:N = \g__cornell_kicker_tl ,
        summarytitle     .tl_gset:N = \g__cornell_summary_title_tl ,
        handwritinglabel .tl_gset:N = \g__cornell_hw_label_tl ,
        indexkicker      .tl_gset:N = \g__cornell_index_kicker_tl ,
        namelabel        .tl_gset:N = \g__cornell_name_label_tl ,
        schoollabel      .tl_gset:N = \g__cornell_school_label_tl ,
        goallabel        .tl_gset:N = \g__cornell_goal_label_tl ,
        flashlabel       .tl_gset:N = \g__cornell_flash_label_tl ,

        shortnames .bool_gset:N = \g__cornell_shortnames_bool ,
        shortnames .initial:n = { true } ,

        unknown .code:n =
          {
            \msg_error:nnx { cornellnote } { unknown-package-key }
              { \l_keys_key_str }
          }
      }
    \ProcessKeyOptions [ cornellnote ]
    ```
- [x] **2.2. Hợp nhất các không gian khóa con (`cornellnote/gsp`, `cover`, `back`, `chap`, `cs`, `qc`, `key`):**
  - [x] Gom hai mảnh của `cornellnote/cs` (dòng 690–708 và dòng 1007–1013) thành một định nghĩa duy nhất có đủ 7 khóa: `cols`, `title`, `chapter-tag`, `rule`, `priority`, `card`, `scan` (khắc phục lỗi `B15`).
  - [x] Chuyển toàn bộ các phép gán `.code:n = { \def\cn@...{#1} }` trong các nhóm khóa con sang `.tl_set:N`, `.dim_set:N`, `.bool_set:N`, và `.int_set:N` của `expl3`.
  - [x] Thay thế toàn bộ `\PackageError` thủ công bằng hệ thống thông báo chuẩn `\msg_new:nnnn` và `\msg_error:nnx` của `l3msg`.

---

## 5. BƯỚC 3 — TÁI CẤU TRÚC CƠ SỞ DỮ LIỆU CÂU HỎI, LỜI GIẢI & XỬ LÝ CHUỖI (`B2`, `B4`, `B7`, `B12`, `B14`)

### 5.1. Thay thế Hàng nghìn Macro `\csname` bằng Cấu trúc `seq` và `prop`
- [x] **3.1.1. Lưu trữ danh sách câu hỏi toàn cục:**
  - Khai báo `\seq_new:N \g__cornell_questions_seq` (chứa danh sách các ID câu hỏi `1, 2, ...`) và `\prop_new:N \g__cornell_question_data_prop`.
  - Với mỗi câu hỏi có ID là `<id>`, lưu các trường vào `\g__cornell_question_data_prop` theo khóa có cấu trúc:
    - `<id>/uid` $\rightarrow$ `<chapter>:<set>:<number>`
    - `<id>/chapter` $\rightarrow$ số chương
    - `<id>/number` $\rightarrow$ số thứ tự câu trong đề
    - `<id>/type` $\rightarrow$ `C` | `T` | `S`
    - `<id>/statement` $\rightarrow$ nội dung đề bài
    - `<id>/answer` $\rightarrow$ đáp án đúng
    - `<id>/optA`, `<id>/optB`, `<id>/optC`, `<id>/optD` $\rightarrow$ 4 phương án lựa chọn
- [x] **3.1.2. Lưu trữ trạng thái trang `CornellQuickCheck` hiện hành:**
  - Thay vòng lặp `\@tfor\cn@n:=1 2 ... 12` (dòng 797–800) bằng `\prop_new:N \g__cornell_qc_page_answers_prop` và `\prop_new:N \g__cornell_qc_page_forced_prop`.
  - Khi bắt đầu `CornellQuickCheck`, chỉ cần gọi `\prop_gclear:N \g__cornell_qc_page_answers_prop` và `\prop_gclear:N \g__cornell_qc_page_forced_prop` (độ phức tạp $O(1)$, hỗ trợ số câu hỏi bất kỳ không bị giới hạn ở 12 câu).
- [x] **3.1.3. Chuẩn hóa chữ ký lệnh `\QCFillBubble` (`B14`, dòng 805):**
  - Đổi định nghĩa thành `\NewDocumentCommand \QCFillBubble { o m m }`: Tham số `#1` (`[zone]`) trở thành tùy chọn trong ngoặc vuông `[...]` để tương thích ngược, nhưng cho phép người dùng gọi gọn `\QCFillBubble{3}{B}` hoặc giữ nguyên `\QCFillBubble[1]{3}{B}` (và hỗ trợ cả cú pháp cũ 3 đối số `{zone}{no.}{ans}` thông qua kiểm tra đối số).

### 5.2. Giải quyết Triệt để Lỗi `QCExplanation` Chứa Nội dung Nhạy Catcode (`B4`, dòng 908–914)
- [x] Thiết kế cơ chế lưu trữ kép cho `QCExplanation`:
  - Khai báo luồng ghi tệp phụ `\iow_new:N \g__cornell_sol_out_iow` ghi ra tệp `\c_sys_jobname_str.cnk` (hoặc lưu vào `prop` cho nội dung chuẩn, kèm tùy chọn ghi thẳng ra file cho khối có `verbatim`/`lstlisting`).
  - Lưu kèm ảnh chụp bộ đếm (`equation`, `figure`, `table`) tại thời điểm gọi `QCExplanation` vào khóa `<id>/equation_cnt` trong `\g__cornell_question_data_prop` và khôi phục lại bộ đếm khi xuất trong `\CornellPrintAnswerKey` (khắc phục lỗi `B13`).

### 5.3. Xử lý Chuỗi UTF-8 Đa Engine cho Đúng/Sai, Trả lời ngắn & Mã vạch (`B2`, `B7`, `B12`)
- [x] **3.3.1. Sửa bộ tách và so sánh Đúng/Sai (`\__cornell_qc_tf_split:n` — sửa `B2`):**
  - Thay `\def\cn@tfsplit#1-#2-#3-#4-#5\@nil` và `\edef\cn@ans` (dòng 808, 831) bằng hàm `expl3`:
    ```latex
    \seq_set_split:Nnn \l__cornell_tf_parts_seq { - } { #1 }
    ```
  - Khi kiểm tra tô bóng `Đ` hoặc `S` (dòng 838 và 870), sử dụng `\tl_if_eq:NnT` trên token list chưa bị `\edef` phá vỡ (hoặc chuẩn hóa cả `Đ`, `D`, `đ`, `d` thành cờ `true` và `S`, `s` thành cờ `false`). Nhờ đó người dùng gõ `[Đ-S-Đ-S]` hay `[D-S-D-S]` trên `pdfLaTeX`, `XeLaTeX`, hay `LuaLaTeX` đều tô bóng chính xác 100%.
- [x] **3.3.2. Sửa bộ tách ký tự đáp án ngắn (`\__cornell_qc_render_short_ans:nn` — sửa `B7`):**
  - Thay thế hoàn toàn `\cn@ec@loop` / `\cn@eachchar` (dòng 793–794, 847, 880) bằng `\tl_map_inline:Nn` có đóng nhóm cục bộ và bộ lọc token:
    - Tăng biến đếm vị trí cục bộ `\l__cornell_pos_int`.
    - Nếu ký tự là `-`, xuất `$-$`; nếu là `.` hoặc `,`, xuất nguyên ký tự; nếu là chữ số `0–9`, xuất chữ số; bỏ qua khoảng trắng vô tình gõ thừa.
- [x] **3.3.3. Bảo vệ bộ sinh mã vạch ISBN (`\__cornell_barcode_draw:n` — sửa `B12`):**
  - Thay vòng lặp `\@tfor\cn@ch:=#1` và `\ifcase#1` (dòng 526–538) bằng `\tl_map_inline:Nn { #1 }` kết hợp `\str_case:nn { ##1 } { {0}{...} {1}{...} ... {9}{...} {X}{...} }`. Mọi ký tự khác (dấu `-`, khoảng trắng, chữ `ISBN`) được bỏ qua an toàn mà không bao giờ gây lỗi `Missing number, treated as zero`.

---

## 6. BƯỚC 4 — VỆ SINH KHÔNG GIAN TÊN, CHUẨN HÓA PDF STRING & CỜ `shortnames` (`B8`)

### 6.1. Làm sạch Chuỗi Bookmark & Metadata PDF (`B8`, dòng 124–131, 348)
- [x] Viết hàm nội bộ `\__cornell_pdf_bookmark:nn { <level> } { <text> }`:
  - Sử dụng `\text_purify:n { #2 }` của `expl3` (hoặc bọc `\texorpdfstring`) trước khi truyền vào `\pdfbookmark` và `\hypersetup{pdftitle={...}}`.
  - Đảm bảo khi tiêu đề bài học trong `\CornellHeader`, `\CornellIndexPage`, `\CornellCover`, hoặc `\CornellChapterDivider` chứa công thức toán học (như `$\int_a^b f(x)dx$`), trình biên dịch không phát sinh bất kỳ cảnh báo `Package hyperref Warning: Token not allowed in a PDF string` nào.

### 6.2. Quy hoạch Tiền tố Chuẩn `Cornell...` và Cơ chế Bí danh (`shortnames`)
Định nghĩa toàn bộ các lệnh và môi trường với tiền tố chuẩn `Cornell` làm gốc; khi khóa `shortnames = true` (mặc định), tạo bí danh (alias) sang tên cũ bằng `\ProvideDocumentCommand` / `\NewDocumentEnvironment` có kiểm tra va chạm:

| Tên cũ không tiền tố (v2.1) | Tên chuẩn mới (v3.0) | Loại | Cơ chế khi `shortnames=true` |
| :--- | :--- | :---: | :--- |
| `cnformula` | `CornellFormula` | Env | Giữ cả `cnformula` làm alias |
| `cnwarn` | `CornellWarn` | Env | Giữ cả `cnwarn` làm alias |
| `FormulaCard` | `CornellFormulaCard` | Env | Tạo alias `FormulaCard` nếu chưa định nghĩa |
| `\FormulaSplit` | `\CornellFormulaSplit` | Cmd | `\ProvideDocumentCommand\FormulaSplit` |
| `WatchOutBox` | `CornellWatchOutBox` | Env | Tạo alias `WatchOutBox` nếu chưa định nghĩa |
| `QuickTipBox` | `CornellQuickTipBox` | Env | Tạo alias `QuickTipBox` nếu chưa định nghĩa |
| `\GraphSketchPad` | `\CornellGraphSketchPad` | Cmd | `\ProvideDocumentCommand\GraphSketchPad` |
| `\FillBlank` | `\CornellFillBlank` | Cmd | `\ProvideDocumentCommand\FillBlank` |
| `\IndexRow` | `\CornellIndexRow` | Cmd | `\ProvideDocumentCommand\IndexRow` |
| `FormulaCompare` | `CornellFormulaCompare` | Env | Tạo alias `FormulaCompare` (thêm `breakable` — sửa `B16`) |

- [x] Kiểm tra toàn bộ các biến đếm vòng lặp TikZ (`\foreach \cn@i`, `\cn@j`, `\cn@k`, `\cn@t`, `\cn@p`, `\cn@q`, `\cn@c`, `\cn@a`, `\cn@s`): Đảm bảo không có biến nào không mang tiền tố `cn@` hoặc `__cornell_`, và xóa bỏ `\global\cn@cnt` ở dòng 635 (thay bằng đếm số phần tử clist bằng `\clist_count:N` của `expl3`!).

---

## 7. DANH MỤC KIỂM TRA NGHIỆM THU PHASE 1 (ACCEPTANCE CRITERIA)

Phase 1 được coi là hoàn thành khi thỏa mãn 100% các tiêu chí kiểm định sau:

- [x] **AC-1 (Zero Legacy `\ExplSyntaxOn` Toggles):** Trong toàn bộ tệp `cornellnote.sty` chỉ có duy nhất một chế độ `ExplPackage` từ đầu đến cuối; không còn lệnh `\xdef\cn@...`, `\gdef\cn@...`, hay `\global\expandafter\let\csname...` thủ công.
- [x] **AC-2 (100% Package Options Coverage):** Mọi khóa của `\CornellSetup` khi truyền trực tiếp vào `\usepackage[...]{cornellnote}` đều được nhận diện và thực thi đúng, không báo lỗi `Unknown option`.
- [x] **AC-3 (Multi-Engine UTF-8 Parity):** Biên dịch tệp kiểm thử chứa đầy đủ 3 dạng câu hỏi (`\QCChoice`, `\QCTrueFalse` với chuỗi `[Đ-S-Đ-S]`, `\QCShortAnswer` với số âm/thập phân) ở chế độ `mode=teacher` cho ra kết quả tô phiếu `\QCAnswerSheet` giống hệt nhau trên cả `pdflatex`, `xelatex` và `lualatex`.
- [x] **AC-4 (Zero Page-Kind Bleed):** Trang cuối của `CornellCheatSheet`, `CornellQuickCheck` và `\CornellPrintAnswerKey` (ở cả chế độ `cols=1` và `cols=2`) giữ đúng nền của chính nó, không bị vẽ đè khung Cornell hay đè tab Phụ lục lên tab Chương cuối.
- [x] **AC-5 (Coexistence with `vnolympiad.sty`):** Một tài liệu nạp đồng thời `\usepackage{vnolympiad}` và `\usepackage[shortnames=false]{cornellnote}` biên dịch sạch sẽ với **0 lỗi đụng độ tên lệnh** và **0 cảnh báo `hyperref` PDF string**.
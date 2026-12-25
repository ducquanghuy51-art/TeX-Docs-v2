# Plan 012 · Phụ lục B: Đặc tả Từng Hàm của Hạt nhân `tscore` & 6 Động cơ Lua

> Mỗi thẻ trong **Giai đoạn R1** (`R1-01` đến `R1-16`) cài đặt đúng một mục trong phụ lục này. Agent thợ **CẤM** tự đặt tên hàm công khai khác bảng chữ ký dưới đây để các mô-đun ghép vào nhau khớp 100% ngay lần đầu.

---

## Phần I · Sáu Động cơ Vật lý Lua (`core/src/lua/`)

### B1 · `tscolor.lua` (Thẻ `R1-01`, Mức `H`)
- **Mục đích:** Tính toán màu sRGB ↔ OKLab ↔ CMYK, độ tương phản WCAG 2.2 và phát chuỗi toán tử màu PDF cho 4 chế độ (`screen+color`, `print+color`, `gray`, `dark`).
- **Hàm bắt buộc trong `tsbook.color`:**
  1. `parse_hex(hex_str) -> r, g, b` (`0..1`, chấp nhận `"#RRGGBB"` hoặc `"RRGGBB"`).
  2. `rel_luminance(r, g, b) -> Y` và `contrast_ratio(hex_a, hex_b) -> cr` (theo công thức Design 002 §7.1).
  3. `srgb_to_oklab(r, g, b) -> L, a, b` và `oklab_to_srgb(L, a, b) -> r, g, b` (kẹp miền `[0, 1]`).
  4. `project(hex_str, mode, color_mode, role_hint) -> { fill_op, stroke_op, xcolor_spec }`:
     - `mode="screen", color_mode="color"` → `fill_op = "r g b rg"`, `stroke_op = "r g b RG"`.
     - `mode="print", color_mode="color"`:
       - Nếu `role_hint == "ink.primary"` hoặc (`math.sqrt(a*a + b*b) < 0.008` và `L < 0.25`) → `"0 0 0 1 k"` / `"0 0 0 1 K"`.
       - Ngược lại: GCR `k = 0.85 * (1 - max(r,g,b))`, quy đổi `c, m, y`, nếu `c+m+y+k > 2.80` thì co đều `c,m,y`, xuất `"c m y k k"` / `"c m y k K"`.
     - `color_mode="gray"` → dùng $g = \mathrm{srgb\_encode}(L^3)$, xuất `"g g"` / `"g G"`.
     - `color_mode="dark"` → biến đổi theo quy tắc đảo cực OKLab ở Design 002 §7.1, tự nâng/hạ $L'$ bước `0.02` để đạt `CR >= 4.5` so với nền tối `#12161F` / `#1A202C`.
- **Test bắt buộc:** `core/testfiles/lua-color-01.lvt` (kiểm `contrast_ratio("#111827", "#FFFFFF") = 17.74`, kiểm `ink.primary` ở `print` ra đúng `0 0 0 1 k`, kiểm `dark` đạt `CR >= 4.5`).

### B2 · `tsstate.lua` (Thẻ `R1-02`, Mức `H`)
- **Mục đích:** Quản lý kho trạng thái liên trang duy nhất `<jobname>.tsstate.lua` và kho trong RAM cho lời giải/gợi ý/đáp án/điểm số.
- **Hàm bắt buộc trong `tsbook.state`:**
  1. `load(jobname)` — đọc `<jobname>.tsstate.lua` ở đầu tài liệu (dùng `loadfile` trong môi trường rỗng `{}` an toàn, không cho phép thực thi mã độc!).
  2. `record_toc(entry)`, `record_term(entry)`, `record_exam_score(exam_id, q_score)`.
  3. `push_deferred(kind, chapter_num, item_meta, tex_tokens)` và `pop_deferred(kind, scope, chapter_num) -> list` (`kind` $\in$ `{"solutions", "hints", "answers"}`, `scope` $\in$ `{"chapter", "all"}`).
  4. `save(jobname) -> converged_bool` — tuần tự hóa bảng `toc`, `terms`, `exams` theo thứ tự khóa từ điển, băm SHA-256 (hoặc FNV-1a 64-bit thuần Lua), so với lượt trước và ghi ra đĩa ở ` wrapup_run` / `\AtEndDocument`.
- **Test bắt buộc:** `core/testfiles/lua-state-01.lvt` (ghi/đọc hội tụ, gom `solutions` theo chương và toàn sách).

### B3 · `tsframe.lua` (Thẻ `R1-03`, Mức `M`)
- **Mục đích:** Động cơ vẽ 6 nguyên mẫu khung ngắt trang và 6 biểu tượng vector + vòng tròn trắc nghiệm trực tiếp bằng `pdf_literal`, 0 TikZ, 0 `tcolorbox`.
- **Cấu trúc & Hàm bắt buộc trong `tsbook.frame`:**
  1. Đăng ký 2 thuộc tính: `ATTR_OUTER = luatexbase.new_attribute("ts_frame_outer")`, `ATTR_INNER = luatexbase.new_attribute("ts_frame_inner")`.
  2. `begin_frame(cfg) -> id`: cấp `id` mới, lưu cấu hình `{ archetype, bg_op, border_op, accent_op, title_bg_op, radius_bp, border_bp, accent_bp, pad_x_bp, pad_y_bp, left_bp, right_bp, tagged, seen_first = false }`, bật thuộc tính `ATTR_OUTER` (hoặc `ATTR_INNER` nếu đang ở trong khung cấp 1).
  3. `end_frame(depth)`: đặt lại thuộc tính cấp tương ứng về `-1` (`unset`).
  4. `build_pdf_stream(cfg, x0, y0, x1, y1, slice_state) -> string`: sinh chuỗi toán tử PDF chính xác cho cả **6 nguyên mẫu** (`accent-bar`, `card-outline`, `header-band`, `floating-badge`, `minimal-rule`, `split-banner`) theo công thức Bézier $\kappa = 0.55228475$ ở Design 002 §8.3; tự bọc `/Artifact BMC ... EMC` khi `cfg.tagged == true`.
  5. `icon_literal(name, size_bp, color_op) -> node`: sinh nút `pdf_literal` nội dòng cho 6 icon (`check`, `star`, `bulb`, `warn`, `pen`, `info`) và `choice_circle(letter, filled, fg_op, bg_op)`.
  6. Callback `on_pre_output(head)` đăng ký vào `pre_output_filter`: quét chiều cao/độ sâu các nút con của hộp trang, xác định `single | first | middle | last` (kiểm tra `tex.lists.contrib_head` xem `id` còn tiếp tục không), chèn nút `pdf_literal` vẽ khung ngoài trước, khung trong sau, dưới toàn bộ nút chữ.
  7. Chế độ ghi vết kiểm thử `tsframe.set_trace(true)`: ghi ra log dòng chuẩn hóa `tsframe <archetype> <slice_state> w=<w> h=<h>` để kiểm chứng bằng `.tlg` mà không phụ thuộc tọa độ phông lẻ!
- **Test bắt buộc:** `core/testfiles/frame-archetypes-01.lvt`, `core/testfiles/frame-break-01.lvt`, `core/testfiles/frame-nest-01.lvt`.

### B4 · `tspage.lua` (Thẻ `R1-04`, Mức `H`)
- **Mục đích:** Tạo và кэш **PDF Form XObject** cho nền trang (`color=dark`), thanh màu mép trang (`edge-bar`), ô tab số chương (`chapter-tabs`), dải đỉnh trang (`top-band`), vạch chia cột Cornell (`margin-divider`), khung viền trang (`frame-border`), lưới chấm/kẻ dòng (`dot-grid` / `ruled-grid`), và dấu xén giấy chuẩn nhà in (`crop-marks` khi `mode=print`).
- **Hàm bắt buộc trong `tsbook.page`:**
  1. `get_xobject(key, bbox_bp, stream_str) -> res_name`: nếu `cache[key]` chưa có, gọi `obj_num = pdf.immediateobj("stream", stream_str, string.format("/Type /XObject /Subtype /Form /BBox [%s]", bbox_bp))`, đăng ký `/TSFm<obj_num> <obj_num> 0 R` vào `pdf.setpageresources` (kết hợp an toàn với tài nguyên hiện có!), lưu `cache[key] = "/TSFm" .. obj_num`.
  2. `shipout_background(page_num, chapter_num, is_empty_page, cfg) -> pdf_literal`: phát chuỗi `q /TSFm... Do Q` bọc `/Artifact BMC ... EMC` khi gắn thẻ. Nếu `is_empty_page == true`, chỉ vẽ nền `dark` và `crop-marks` (tắt thanh mép, tab chương, đầu/chân trang — tuân thủ luật `L3`).
  3. `write_grid_box(kind, lines, width_sp, step_sp, color_op)`: vẽ vùng học sinh viết (`ruled` hoặc `dots`) bằng XObject dòng đơn lặp lại siêu nhanh.
- **Test bắt buộc:** `core/testfiles/page-chrome-01.lvt`.

### B5 · `tsmargin.lua` (Thẻ `R1-05`, Mức `H`)
- **Mục đích:** Giải bài toán đặt hộp ghi chú lề & hình lề không đè nhau ngay trong 1 lượt chạy.
- **Hàm bắt buộc trong `tsbook.margin`:**
  1. `enqueue(box_num, anchor_y_sp)` — sao chép hộp TeX đã dàn (`node.copy_list(tex.box[box_num])`) kèm chiều cao + độ sâu $H_i$ vào hàng đợi của trang hiện tại.
  2. `solve_1d(items, y_max, gap) -> placed, overflow` — cài đặt chính xác thuật toán 2 lượt quét xuôi (`y[i] = math.min(y0[i], y[i-1] - H[i-1] - gap)`) và quét ngược nâng đáy (`if y[m] - H[m] < 0 ...`) ở Design 002 §9.2.
  3. Đặt các hộp `placed` vào đúng cột lề ngoài (bên phải ở trang lẻ `odd`, bên trái ở trang chẵn `even`) trong `pre_output_filter`; chuyển `overflow` sang đầu trang kế tiếp.
- **Test bắt buộc:** `core/testfiles/margin-01.lvt` (đặt 5 ghi chú lề tại cùng một dòng văn bản → xác minh 0 chồng lấn, tự động xếp tầng cách nhau đúng `margin.gap`).

### B6 · `tsqrcode.lua` (Thẻ `R1-06`, Mức `H`)
- **Mục đích:** Sinh mã QR chuẩn ISO/IEC 18004 (Byte mode, mức sửa lỗi M, tự chọn Version 1..6 cho chuỗi ≤ 134 byte) hoàn toàn bằng Lua và xuất 1 nút `pdf_literal` duy nhất.
- **Hàm bắt buộc trong `tsbook.qrcode`:**
  1. Bảng log/antilog trường $\mathrm{GF}(2^8)$ với đa thức nguyên thủy `0x11D`, phép chia đa thức sinh Reed–Solomon cho Version 1..6 mức M.
  2. Dựng ma trận module $N \times N$ (finder patterns, timing, alignment cho V2..V6, chọn mặt nạ phạt thấp nhất trong 8 mask chuẩn).
  3. Gộp các ô đen liên tiếp trên mỗi hàng thành `x y w h re`, đóng thành một luồng `q <color_op> ... f Q` kích thước `size_bp × size_bp`.
- **Test bắt buộc:** `core/testfiles/qr-01.lvt` (kiểm kích thước ma trận V1=21×21, V2=25×25, finder góc trên trái luôn khớp mẫu chuẩn 7×7, thời gian < 1 ms).

---

## Phần II · Các Mô-đun Hạt nhân `expl3` (`core/src/`)

### B7 · Các Tệp Sinh của Hạt nhân (Sinh bởi `tsgen.py` ở `R0-04`, kiểm chứng ở `R1-07`)
- `core/src/tsbook.dtx` → `tsbook.cls`: Kiểm `\sys_if_engine_luatex:F`, đọc 8 tùy chọn lớp, hỗ trợ `\TSBuildingFormat` / `\TSApplyOptions` và `\TSFocusRange`, nạp `book.cls` và các mô-đun theo đúng thứ tự `L1 → L5` (Design 002 §4.2).
- `core/src/tscore-msg.dtx` → `tscore-msg.sty`: Khai báo đủ danh mục thông báo song ngữ `vi`/`en` (Design 002 §14.2) và hàm `\ts_msg_error:nnn`, `\ts_msg_warn:nnn`, cờ `\l_ts_onerror_str`.
- `core/src/tscore-tokens.dtx` → `tscore-tokens.sty`: Nạp `tscolor.lua`, khai báo toàn bộ thanh ghi kích thước `\l_ts_tok_<tên>_dim` và màu, cung cấp:
  - `\ts_token_set_dim:nn {<tên>} {<giá-trị>}` & `\ts_token_dim:n {<tên>}` (mở rộng được, `O(1)`).
  - `\ts_token_set_color:nn {<tên>} {<#HEX>}` & `\ts_token_fill_op:n {<tên>}` / `\ts_token_stroke_op:n {<tên>}`.
  - `\ts_token_set_cycle:n {<clist-hex>}` & `\ts_token_step_chapter:n {<số-chương>}`.
- `core/src/tscore-api.dtx` → `tscore-api.sty`: Ngăn xếp giao dịch `\ts_tx_begin:n {<lệnh>}` / `\ts_tx_end:`, hàm đọc khóa `\ts_key_get:nN {<khóa>} <tl-var>`, `\ts_key_if_given:nTF`, và định nghĩa toàn bộ 48 lệnh/môi trường `\Book...` từ `components.toml`.

### B8 · `tscore-lang.dtx` & `tscore-fonts.dtx` (Thẻ `R1-08`, Mức `H`)
- **`tscore-lang.dtx`:**
  - Từ điển nhãn mặc định đầy đủ cho mọi thành phần (`part`, `chapter`, `section`, `objectives`, `concept`, `keypoint`, `notation`, `law`, `definition`, `theorem`, `lemma`, `corollary`, `proposition`, `axiom`, `remark`, `proof`, `formula`, `note`, `tip`, `warning`, `pitfall`, `history`, `summary`, `example`, `strategy`, `explain`, `check`, `similar`, `method`, `solution`, `step`, `hint`, `exercise`, `practice`, `review`, `challenge`, `mixed`, `problem`, `question`, `exam`, `exampart`, `markscheme`, `answersheet`, `figure`, `table`, `checklist`, `contents`, `glossary`, `index`).
  - Hàm công khai: `\ts_lang_label:n {<khóa>}` (mở rộng được theo `\g_ts_lang_str`), `\ts_lang_set:nnn {<khóa>} {<vi>} {<en>}`.
- **`tscore-fonts.dtx`:**
  - Hàm công khai: `\ts_fonts_apply_preset:n {<preset-name>}`, `\ts_fonts_enable_handwriting:`, `\ts_font_handwriting:`.
  - Nạp `amsmath`, `fontspec`, `unicode-math`; mọi lệnh `\setmainfont`, `\setsansfont`, `\setmonofont`, `\setmathfont` truyền tên tệp `.otf` trực tiếp + `Renderer=Node, Ligatures=TeX`.
- **Test bắt buộc:** `core/testfiles/lang-fonts-01.lvt` (kiểm đổi `vi`/`en` trên 20 nhãn và nạp thử các preset phông).

### B9 · `tscore-layout.dtx` & `tscore-page.dtx` (Thẻ `R1-09`, Mức `H`)
- **`tscore-layout.dtx`:**
  - Áp khổ giấy vật lý (`a4`, `b5`, `17x24`, `letter`), cộng `2 × page.bleed` vào `\paperwidth`, `\paperheight` khi `mode=print`, tính `\textwidth`, `\textheight`, `\oddsidemargin`, `\evensidemargin`, `\topmargin` chính xác cho cả 3 bố cục (`classic-wide`, `asymmetric-margin`, `cornell-split`), khóa `\widowpenalty=10000`, `\clubpenalty=10000`, `\displaywidowpenalty=10000`.
  - Hàm công khai: `\ts_layout_set_mode:n {<classic-wide|asymmetric-margin|cornell-split>}`, `\ts_layout_apply:`.
- **`tscore-page.dtx`:**
  - Nạp `tspage.lua`, gắn móc nhân LaTeX `shipout/background` và thiết lập `@oddhead`, `@evenhead`, `@oddfoot`, `@evenfoot` thuần `expl3` (0 `fancyhdr`!) cho 5 `header_archetype` và 3 `footer_archetype`; tự động phát hiện trang trắng mở chương để tắt đầu/chân trang.
- **Test bắt buộc:** `core/testfiles/layout-page-01.lvt`.

### B10 · `tscore-frame.dtx` (Thẻ `R1-10`, Mức `H`)
- Giao diện `expl3` bọc `tsframe.lua`:
  - `\ts_frame_role_config:nn {<role>} {<keyval>}` (do `tsstyle-*.sty` gọi để cài nguyên mẫu, màu, icon của từng loại hộp).
  - `\ts_frame_begin:nn {<role>} {<tiêu-đề-đã-dàn>}`: thêm khoảng thở `space.block`, mở nhóm, gọi `tsbook.frame.begin_frame`, in dòng tiêu đề hộp (kèm icon vector nếu có) gắn `\nopagebreak[4]`, cộng `\leftskip` và `\rightskip` theo `box.pad-x`.
  - `\ts_frame_end:`: kết thúc đoạn `\par`, gọi `tsbook.frame.end_frame`, đóng nhóm, thêm `space.block`.
  - `\ts_frame_icon:n {<tên>}` và `\ts_frame_choice_marker:nn {<A|B|C|D>} {<bool-đúng>}`.
- **Test bắt buộc:** `core/testfiles/frame-api-01.lvt`.

### B11 · `tscore-headings.dtx` (Thẻ `R1-11`, Mức `M`)
- Dựng toàn bộ `BookPart` (2 khuôn), `BookChapter` (6 khuôn), `BookSection` (5 khuôn), `BookSubsection` (3 khuôn) bằng **`l3coffins`** (`\hcoffin_set:Nn`, `\vcoffin_set:Nnn`, `\coffin_join:NnnNnnnn`, `\coffin_typeset:Nnnnn`), cập nhật bộ đếm, running marks, xoay `chapter_cycle`, ghi mục lục vào `tsbook.state.record_toc` và gắn thẻ `H1`/`H2`/`H3` chuẩn.
- **Test bắt buộc:** `core/testfiles/headings-01.lvt` (chạy đủ 6 khuôn chương + tiêu đề dài 2 dòng, kiểm 0 `Overfull`).

### B12 · `tscore-blocks.dtx` (Thẻ `R1-12`, Mức `H`)
- Cài đặt 9 thành phần lý thuyết & phương pháp trên nền `tscore-frame`:
  `BookObjectives` + `BookItem`, `BookConcept`, `BookTheorem` (bộ đếm `theorem` theo chương), `BookProof` (tự đặt ký hiệu QED cuối dòng), `BookFormula` (bộ đếm `formula`), `BookNote` (5 `kind` kèm icon mặc định), `BookFeature` (đọc bảng `[features]` của style), `BookSummary`, `BookStrategy`.
- **Test bắt buộc:** `core/testfiles/blocks-01.lvt`.

### B13 · `tscore-exercises.dtx` (Thẻ `R1-13`, Mức `M`)
- Cài đặt toàn bộ hệ thống ví dụ, bài tập, trắc nghiệm và khảo thí:
  `BookExample`, `BookSolution`, `BookStep` (3 kiểu: `two-column` bằng coffin, `numbered-rail`, `tagged-inline`), `BookHint`, `BookExercise`, `BookProblem`, `BookQuestion`, `BookSubquestion`, `BookChoices` (tự đo 4/2/1 cột!), `BookTrueFalse`, `BookShortAnswer`, `BookEssay` (gọi `tspage.write_grid_box`), `BookExam`, `BookExamPart`, `BookMarkScheme`, `BookScore` (cộng điểm tự động & kiểm khớp `total`), `BookAnswer`, `BookPrintHints`, `BookPrintSolutions`, `BookPrintAnswers`, `BookAnswerSheet`.
- Xử lý chính xác cả 5 chế độ `solutions = inline | chapter-end | book-end | hide | teacher` qua `tsstate.lua`.
- **Test bắt buộc:** `core/testfiles/exercises-01.lvt`, `core/testfiles/exam-score-01.lvt`.

### B14 · `tscore-margin.dtx`, `tscore-floats.dtx`, `tscore-nav.dtx` (Thẻ `R1-14`, Mức `H`)
- **`tscore-margin.dtx`:** `BookMarginNote`, `BookMarginFigure` (đẩy hộp vào `tsmargin.lua`); `BookCueLayout`, `BookCue`, `BookFlashcard`, `BookWriteSpace` (bố cục Cornell).
- **`tscore-floats.dtx`:** `BookFigure` (kiểm bắt buộc `alt`, truyền chiều rộng xuống `tccore`), `BookTable` (3 đường kẻ chuẩn), `BookBeside` (ghép 2 `vcoffin` theo `ratio`, `valign`, `gap`), `BookLink` (gọi `tsqrcode.lua` khi có cờ `qr`).
- **`tscore-nav.dtx`:** `BookCover`, `BookTitlePage`, `BookFrontMatter`, `BookBackCover`, `BookChecklist`, `BookContents`, `BookTerm`, `BookGlossary`, `BookPrintIndex` (đọc từ `tsstate.lua`, 0 phụ thuộc nhị phân `makeindex` bên ngoài!).
- **Test bắt buộc:** `core/testfiles/floats-nav-01.lvt`.

### B15 · `tscore-a11y.dtx` & `tscore-compute.dtx` (Thẻ `R1-15`, Mức `H`)
- **`tscore-a11y.dtx`:** Nạp `hyperref` + `bookmark` ở móc `begindocument/before` (tự nhường cấu hình khi `\DocumentMetadata` đã kích hoạt), ghi metadata Unicode từ `\BookSetup`, bọc cấu trúc thẻ PDF/UA-2 (`\tag_struct_begin:n` / `\tag_struct_end:` khi `tag_if_active:T` có mặt!), kiểm tra tương phản động cho màu tùy chỉnh.
- **`tscore-compute.dtx`:** Khi `compute` khác rỗng, nạp `tccore` với tùy chọn `[draw]`, nạp đúng danh sách `fast<tên>`, định nghĩa và kích hoạt theme `tsbook-active` theo bảng ánh xạ chính xác ở Design 002 §10.1, đồng bộ `locale = vi|en`, và đăng ký hook cập nhật lại `tsbook-active` mỗi khi `chapter_cycle` đổi màu hoặc `\BookFigure`/`\BookBeside` đổi chiều rộng khả dụng!
- **Test bắt buộc:** `core/testfiles/a11y-ua2-01.lvt`, `core/testfiles/compute-bridge-01.lvt`.

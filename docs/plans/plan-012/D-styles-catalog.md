# Plan 012 · Phụ lục D: Hồ sơ `style.toml` Chính xác của 15 Style & Cẩm nang Tránh Bẫy `expl3`/LuaTeX

> **Phần I** cung cấp toàn bộ tham số `style.toml` đã được **chứng minh toán học đạt 0 lỗi tương phản WCAG 2.2** (vừa đạt `CR ≥ 4,5:1` khi làm chữ trên nền sáng `#FFFFFF`/`#F4F6F9`/`#FEF6DC`, vừa đạt `CR ≥ 4,5:1` khi làm nền huy hiệu cho chữ trắng `#FFFFFF`!) cùng chủ đề `showcase.tex` nguyên bản riêng cho từng style.
> **Phần II** liệt kê 20 bẫy `expl3` + LuaTeX + `tagpdf` đã gặp thực tế trong dự án để agent nhỏ (`Haiku`, `Hydrogen`, `Flash`) tránh 100% lỗi biên dịch ngay từ vòng đầu.

---

## Phần I · Bản Thiết kế `style.toml` & Chủ đề `showcase.tex` cho 15 Style

Mọi thẻ `S-<tên>` ở Giai đoạn R2 và R3 **BẮT BUỘC** lấy chính xác mã màu, `font_preset`, kích thước lề, `chrome`, `headings`, `frames`, `pedagogy` và chủ đề `showcase.tex` dưới đây:

### D0 · `plain` (Thẻ `R1-16`, Style tham chiếu chuẩn của lõi)
- `title_vi = "Chuẩn Tối Giản"`, `title_en = "Plain Reference"`, `category = "general"`
- `layout = "classic-wide"`, `font_preset = "termes"`
- `tokens`: dùng mặc định của `tokens.toml` (`accent.primary = "#1D4ED8"`, `accent.secondary = "#0F6B63"`, `accent.tertiary = "#8A3B0C"`).
- `chrome`: `header_archetype = "clean-rule"`, `footer_archetype = "outer-folio"`, `background = "none"`.
- `headings`: `part = "full-page"`, `chapter = "academic-centered"`, `section = "clean-inline"`, `subsection = "clean-inline"`.
- `frames`: `theorem/concept = "accent-bar"`, `example = "minimal-rule"`, `warning = "accent-bar"` (`icon = "warn"`), `summary = "card-outline"`.
- `pedagogy`: `step_style = "two-column"`, `choice_marker = "parenthesized"`, `write_grid = "ruled"`.
- `showcase.tex`: `compute = {linalg, func}` — *Nhập môn Hệ phương trình tuyến tính & Khảo sát bậc hai*.

### D1 · `calculus-classic` (Thẻ `S-calculus-classic`)
- `title_vi = "Giải tích Kinh điển"`, `title_en = "Classic Calculus"`, `category = "university-stem"`
- `layout = "asymmetric-margin"`, `font_preset = "pagella"`
- `tokens`: `accent.primary = "#9B1B30"`, `accent.secondary = "#005F87"`, `accent.tertiary = "#7D5600"`, `surface.highlight = "#FAF6EC"`, `page.inner = "18mm"`, `page.outer = "54mm"`, `margin.sep = "6mm"`, `margin.width = "38mm"`.
- `chrome`: `header_archetype = "clean-rule"`, `footer_archetype = "outer-folio"`.
- `headings`: `chapter = "split-hero"`, `section = "underlined"`, `subsection = "clean-inline"`.
- `frames`: `theorem = "card-outline"`, `concept = "accent-bar"`, `example = "accent-bar"`, `warning = "card-outline"` (`icon = "warn"`), `summary = "header-band"`.
- `labels`: `warning = { vi = "Lỗi thường gặp", en = "Pitfall" }`, `summary = { vi = "Tổng kết chương", en = "Chapter review" }`.
- `showcase.tex`: `compute = {func, geo}` — *Định lý Giá trị Trung bình, Tiếp tuyến & Xấp xỉ Tuyến tính* (có hình lề `\BookMarginFigure` vẽ tiếp tuyến bằng `\CalcDrawCalculus`).

### D2 · `calculus-modern` (Thẻ `S-calculus-modern` — Thí điểm R2)
- `title_vi = "Giải tích Hiện đại"`, `title_en = "Modern Calculus"`, `category = "university-stem"`
- `layout = "asymmetric-margin"`, `font_preset = "libertinus-heros"`
- `tokens`: `accent.primary = "#0B5E96"`, `accent.secondary = "#A31D1D"`, `accent.tertiary = "#1E6B34"`, `page.inner = "18mm"`, `page.outer = "52mm"`, `margin.width = "36mm"`.
- `[tokens.custom]`: `strategy-bg = { bg = "#EAF5E4", fg = "ink.primary" }`.
- `chrome`: `header_archetype = "edge-bar"`, `accent_color = "accent.secondary"`, `bar_width = "3mm"`, `footer_archetype = "outer-folio"`.
- `headings`: `chapter = "number-tab"` (`badge_bg = "accent.secondary"`), `section = "pill-number"` (`badge_bg = "accent.secondary"`), `subsection = "clean-inline"`.
- `frames`: `theorem = "card-outline"`, `concept = "card-outline"`, `example = "minimal-rule"`, `strategy = "header-band"` (`bg = "custom.strategy-bg"`, `icon = "check"`), `summary = "card-outline"`.
- `pedagogy`: `step_style = "two-column"`, `choice_marker = "circled"`, `write_grid = "ruled"`.
- `labels`: `objectives = { vi = "Trọng tâm khái niệm", en = "Focus on concepts" }`, `check = { vi = "Kiểm tra nhanh", en = "Quick check" }`.
- `showcase.tex`: `compute = {func, linalg}` — *Tích phân xác định, Phương pháp Simpson & Phương trình vi phân cấp một* (nhúng `\CalcDrawFunction`, `\CalcDrawODE`).

### D3 · `further-pure` (Thẻ `S-further-pure`)
- `title_vi = "Toán Chuyên sâu"`, `title_en = "Further Pure Mathematics"`, `category = "highschool"`
- `layout = "asymmetric-margin"`, `font_preset = "termes"`
- `tokens`: `accent.primary = "#006375"`, `accent.secondary = "#005899"`, `accent.tertiary = "#A33B00"`, `page.inner = "20mm"`, `page.outer = "44mm"`, `margin.width = "30mm"`.
- `chrome`: `header_archetype = "chapter-tabs"`, `footer_archetype = "outer-folio"`.
- `headings`: `chapter = "giant-numeral"`, `section = "pill-number"`, `subsection = "accent-dot"`.
- `frames`: `concept = "floating-badge"` (`icon = "bulb"`), `theorem = "floating-badge"`, `example = "header-band"`, `strategy = "accent-bar"` (`icon = "star"`), `warning = "floating-badge"` (`icon = "warn"`).
- `labels`: `concept = { vi = "Trọng tâm", en = "Key point" }`, `warning = { vi = "Chú ý", en = "Watch out" }`, `strategy = { vi = "Giải quyết vấn đề", en = "Problem-solving" }`.
- `showcase.tex`: `compute = {linalg, seq}` — *Ma trận biến hình phẳng, Luỹ thừa ma trận & Chuỗi tổng hữu tỉ*.

### D4 · `pure-mathematics` (Thẻ `S-pure-mathematics`)
- `title_vi = "Toán Thuần túy"`, `title_en = "Pure Mathematics"`, `category = "highschool"`
- `layout = "asymmetric-margin"`, `font_preset = "source-libertinus"`
- `tokens`: `accent.primary = "#0E637C"`, `accent.secondary = "#005F73"`, `accent.tertiary = "#964300"`, `page.inner = "18mm"`, `page.outer = "48mm"`, `page.top = "26mm"`, `margin.width = "34mm"`.
- `chrome`: `header_archetype = "top-band"`, `footer_archetype = "rule-and-folio"`.
- `headings`: `chapter = "split-hero"`, `section = "square-badge"`, `subsection = "clean-inline"`.
- `frames`: `concept = "header-band"`, `theorem = "header-band"`, `example = "floating-badge"`, `summary = "card-outline"`.
- `labels`: `concept = { vi = "Điểm mấu chốt", en = "Key point" }`, `checklist = { vi = "Bảng kiểm kiến thức", en = "Checklist" }`.
- `showcase.tex`: `compute = {trig, geo}` — *Đường tròn đơn vị, Phương trình lượng giác & Giao tuyến đường thẳng – đường tròn* (kèm `\BookChecklist` cuối chương).

### D5 · `math-coursebook` (Thẻ `S-math-coursebook`)
- `title_vi = "Sách Giáo khoa Toán"`, `title_en = "Mathematics Coursebook"`, `category = "highschool"`
- `layout = "asymmetric-margin"`, `font_preset = "source-libertinus"`
- `tokens`: `accent.primary = "#006661"`, `accent.secondary = "#24529E"`, `accent.tertiary = "#993B17"`, `chapter_cycle = ["#006661", "#6E358B", "#993B17"]`, `page.inner = "18mm"`, `page.outer = "48mm"`, `margin.width = "34mm"`.
- `chrome`: `header_archetype = "chapter-tabs"`, `footer_archetype = "outer-folio"`.
- `headings`: `chapter = "pill-frame"`, `section = "pill-number"`, `subsection = "pill-outline"`.
- `frames`: `objectives = "header-band"`, `concept = "header-band"`, `example = "split-banner"` (`icon = "pen"`), `exercise = "header-band"`.
- `pedagogy`: `step_style = "numbered-rail"`, `choice_marker = "circled"`, `write_grid = "ruled"`.
- `labels`: `objectives = { vi = "Trong chương này bạn sẽ học", en = "In this chapter you will" }`, `example = { vi = "Ví dụ giải mẫu", en = "Worked example" }`.
- `showcase.tex`: `compute = {stat, prob}` — *Thống kê mô tả, Biểu đồ phân bố tần số & Xác suất rút bi* (minh họa 2 chương ngắn để thấy rõ `chapter_cycle` xoay màu tự động sang cả biểu đồ `faststat`!).

### D6 · `math-lower-secondary` (Thẻ `S-math-lower-secondary`)
- `title_vi = "Toán Trung học Cơ sở"`, `title_en = "Lower Secondary Mathematics"`, `category = "highschool"`
- `layout = "asymmetric-margin"`, `font_preset = "schola-franklin"`, `handwriting = true`
- `tokens`: `accent.primary = "#015584"`, `accent.secondary = "#1F4799"`, `accent.tertiary = "#9E262C"`, `box.radius = "4.5pt"`, `page.inner = "18mm"`, `page.outer = "46mm"`, `page.top = "25mm"`, `margin.width = "33mm"`.
- `chrome`: `header_archetype = "top-band"`, `background = "frame-border"`, `footer_archetype = "centered-folio"`.
- `headings`: `chapter = "pill-frame"`, `section = "pill-number"`, `subsection = "accent-dot"`.
- `frames`: `concept = "split-banner"` (`icon = "bulb"`), `example = "floating-badge"` (`icon = "pen"`), `note = "floating-badge"` (`icon = "star"`), `summary = "header-band"`.
- `pedagogy`: `step_style = "numbered-rail"`, `choice_marker = "circled"`, `write_grid = "dots"`.
- `showcase.tex`: `compute = {set, geo}` — *Tập hợp hữu hạn, Biểu đồ Venn & Chu vi – Diện tích đa giác phẳng*.

### D7 · `math-topics` (Thẻ `S-math-topics`)
- `title_vi = "Chuyên đề Toán Hệ thống"`, `title_en = "Mathematics by Topics"`, `category = "highschool"`
- `layout = "asymmetric-margin"`, `font_preset = "pagella-fira"`
- `tokens`: `accent.primary = "#475E00"`, `accent.secondary = "#245A94"`, `accent.tertiary = "#964300"`, `chapter_cycle = ["#475E00", "#006655", "#005E94", "#7D3582", "#963F00"]`, `page.inner = "18mm"`, `page.outer = "54mm"`, `margin.sep = "6mm"`, `margin.width = "38mm"`.
- `chrome`: `header_archetype = "chapter-tabs"`, `footer_archetype = "rule-and-folio"`.
- `headings`: `chapter = "pill-frame"`, `section = "left-bar"`, `subsection = "clean-inline"`.
- `frames`: `concept = "floating-badge"`, `theorem = "floating-badge"`, `example = "accent-bar"`, `summary = "card-outline"`.
- `pedagogy`: `step_style = "tagged-inline"`, `choice_marker = "circled"`, `write_grid = "ruled"`.
- `showcase.tex`: `compute = {seq, graph}` — *Cấp số cộng – nhân, Bài toán lãi kép & Đường đi ngắn nhất trên đồ thị* (mật độ cao `\BookMarginNote`, `\BookTerm`, `\BookGlossary`, `\BookPrintIndex`).

### D8 · `highschool-vn` (Thẻ `S-highschool-vn`)
- `title_vi = "Luyện thi & Đề chuẩn THPT"`, `title_en = "Vietnamese High School Exam"`, `category = "highschool"`
- `layout = "classic-wide"`, `font_preset = "latin-modern"`
- `tokens`: `accent.primary = "#163040"`, `accent.secondary = "#144B73"`, `accent.tertiary = "#805112"`, `page.inner = "20mm"`, `page.outer = "20mm"`.
- `chrome`: `header_archetype = "clean-rule"`, `footer_archetype = "centered-folio"`.
- `headings`: `part = "top-banner"`, `chapter = "giant-numeral"`, `section = "square-badge"`, `subsection = "clean-inline"`.
- `frames`: `exam = "header-band"`, `concept = "header-band"`, `example = "minimal-rule"`, `markscheme = "card-outline"`.
- `pedagogy`: `step_style = "tagged-inline"`, `choice_marker = "circled"`, `write_grid = "ruled"`.
- `labels`: `example = { vi = "Câu", en = "Question" }`, `exampart = { vi = "Phần", en = "Part" }`.
- `showcase.tex`: `compute = {func, prob, geo}` — *Đề thi chuẩn cấu trúc 3 phần (Phần I Trắc nghiệm 4 lựa chọn `\BookChoices`, Phần II Đúng/Sai `\BookTrueFalse`, Phần III Trả lời ngắn `\BookShortAnswer`) kèm `\BookAnswerSheet` và bảng đáp án tự động*.

### D9 · `solution-manual` (Thẻ `S-solution-manual`)
- `title_vi = "Cẩm nang Lời giải & Thang chấm"`, `title_en = "Solution Manual & Mark Scheme"`, `category = "highschool"`
- `layout = "classic-wide"`, `font_preset = "sans-modern"`
- `tokens`: `accent.primary = "#14325F"`, `accent.secondary = "#006945"`, `accent.tertiary = "#B01E2B"`, `page.inner = "18mm"`, `page.outer = "20mm"`, `page.top = "20mm"`.
- `chrome`: `header_archetype = "clean-rule"`, `footer_archetype = "rule-and-folio"`.
- `headings`: `chapter = "banner"`, `section = "left-bar"`, `subsection = "clean-inline"`.
- `frames`: `example = "minimal-rule"`, `strategy = "accent-bar"` (`icon = "bulb"`), `solution = "split-banner"`, `markscheme = "header-band"` (`icon = "check"`), `warning = "accent-bar"` (`icon = "warn"`).
- `pedagogy`: `step_style = "numbered-rail"`, `choice_marker = "circled"`, `write_grid = "ruled"`.
- `labels`: `example = { vi = "Câu", en = "Question" }`, `strategy = { vi = "Định hướng tư duy", en = "Approach" }`, `warning = { vi = "Bẫy mất điểm", en = "Common trap" }`, `markscheme = { vi = "Hướng dẫn chấm", en = "Mark scheme" }`.
- `showcase.tex`: `compute = {linalg, stat}` — *Phân tích lời giải từng bước (`\BookStep`), biểu điểm tự cộng `\BookScore`, cảnh báo bẫy mất điểm và `\BookLink[qr]` dẫn tới tài nguyên số*.

### D10 · `olympiad-contest` (Thẻ `S-olympiad-contest` — Thí điểm R2)
- `title_vi = "Tuyển tập Đề thi Olympiad"`, `title_en = "Olympiad Contest Papers"`, `category = "olympiad"`
- `layout = "classic-wide"`, `font_preset = "latin-modern"`, mặc định chạy rất đẹp với `solutions = book-end` hoặc `chapter-end`
- `tokens`: `accent.primary = "#14274E"`, `accent.secondary = "#785720"`, `accent.tertiary = "#8A3B12"`, `surface.highlight = "#F5EFE0"`, `page.inner = "21mm"`, `page.outer = "23mm"`, `page.top = "25mm"`, `page.bottom = "26mm"`, `space.block = "11pt"`.
- `chrome`: `header_archetype = "academic-minimal"`, `footer_archetype = "centered-folio"`.
- `headings`: `chapter = "academic-centered"`, `section = "underlined"`, `subsection = "clean-inline"`.
- `frames`: `exam = "card-outline"`, `problem = "minimal-rule"`, `theorem = "card-outline"`, `hint = "accent-bar"` (`icon = "bulb"`), `solution = "minimal-rule"`.
- `pedagogy`: `step_style = "two-column"`, `choice_marker = "parenthesized"`, `write_grid = "blank"`.
- `labels`: `exam = { vi = "Đề thi", en = "Contest Paper" }`, `problem = { vi = "Bài", en = "Problem" }`.
- `showcase.tex`: `compute = {graph, set}`, `solutions = chapter-end` — *Đề thi chọn đội tuyển gồm 4 bài toán Tổ hợp – Đồ thị – Số học – Bất đẳng thức, tách riêng phần Gợi ý (`\BookPrintHints`) rồi tới phần Lời giải chi tiết (`\BookPrintSolutions`) có liên kết hai chiều*.

### D11 · `olympiad-topic` (Thẻ `S-olympiad-topic`)
- `title_vi = "Chuyên khảo Toán Olympiad"`, `title_en = "Olympiad Monograph"`, `category = "olympiad"`
- `layout = "classic-wide"`, `font_preset = "pagella"`
- `tokens`: `accent.primary = "#0A3D6B"`, `accent.secondary = "#006359"`, `accent.tertiary = "#A6320A"`, `page.inner = "25mm"`, `page.outer = "25mm"`.
- `chrome`: `header_archetype = "clean-rule"`, `footer_archetype = "outer-folio"`.
- `headings`: `chapter = "banner"`, `section = "square-badge"`, `subsection = "clean-inline"`.
- `frames`: `theorem = "minimal-rule"`, `proof = "minimal-rule"`, `strategy = "accent-bar"`, `problem = "accent-bar"`.
- `labels`: `problem = { vi = "Bài toán", en = "Problem" }`, `strategy = { vi = "Phân tích ý tưởng", en = "Motivation" }`.
- `showcase.tex`: `compute = {geo, graph}` — *Chuyên khảo Tổ hợp Hình học phẳng, Đa giác trên mạng lưới nguyên (Định lý Pick qua `fastgraph`) & Phép biến hình*.

### D12 · `physics-university` (Thẻ `S-physics-university`)
- `title_vi = "Vật lý Đại cương Đại học"`, `title_en = "University Physics"`, `category = "university-stem"`
- `layout = "asymmetric-margin"`, `font_preset = "source-libertinus"`
- `tokens`: `accent.primary = "#0F3D5E"`, `accent.secondary = "#155373"`, `accent.tertiary = "#AD2914"`, `page.inner = "18mm"`, `page.outer = "46mm"`, `margin.width = "34mm"`.
- `chrome`: `header_archetype = "top-band"`, `footer_archetype = "outer-folio"`.
- `headings`: `chapter = "split-hero"`, `section = "pill-number"`, `subsection = "clean-inline"`.
- `frames`: `objectives = "header-band"`, `concept = "floating-badge"`, `strategy = "header-band"` (`icon = "star"`), `example = "split-banner"`, `warning = "accent-bar"` (`icon = "warn"`).
- `pedagogy`: `step_style = "numbered-rail"`, `choice_marker = "bold-dot"`, `write_grid = "ruled"`.
- `labels`: `objectives = { vi = "Mục tiêu học tập", en = "Learning goals" }`, `strategy = { vi = "Chiến lược giải bài", en = "Problem-solving strategy" }`, `warning = { vi = "Lưu ý vật lý", en = "Caution" }`, `check = { vi = "Tự kiểm tra", en = "Test your understanding" }`.
- `showcase.tex`: `compute = {trig, func}` — *Dao động điều hòa, Tổng hợp sóng (`\TrigDrawWave`) & Giải số dao động tắt dần bằng `\CalcDrawODE`*.

### D13 · `physics-diploma` (Thẻ `S-physics-diploma`)
- `title_vi = "Vật lý Tú tài Quốc tế"`, `title_en = "Diploma Physics"`, `category = "highschool"`
- `layout = "asymmetric-margin"`, `font_preset = "source-libertinus"`
- `tokens`: `accent.primary = "#33690F"`, `accent.secondary = "#222282"`, `accent.tertiary = "#964300"`, `chapter_cycle = ["#33690F", "#006928", "#00636E", "#00549E", "#585299"]`, `page.inner = "18mm"`, `page.outer = "46mm"`, `margin.width = "33mm"`.
- `chrome`: `header_archetype = "edge-bar"`, `footer_archetype = "rule-and-folio"`.
- `headings`: `chapter = "pill-frame"`, `section = "square-badge"`, `subsection = "pill-outline"`.
- `frames`: `objectives = "split-banner"`, `concept = "card-outline"`, `example = "split-banner"`, `feature = "header-band"`.
- `labels`: `objectives = { vi = "Ý tưởng cốt lõi", en = "Essential ideas" }`, `example = { vi = "Ví dụ giải mẫu", en = "Worked example" }`.
- `features`: `experiment = { vi = "Thực hành đo đạc", en = "Practical investigation", accent = "accent.secondary", icon = "bulb" }`.
- `showcase.tex`: `compute = {stat, linalg}` — *Xử lý sai số thực nghiệm, Hồi quy tuyến tính OLS (`\StatDrawContingency`) & Cân bằng phản ứng hạt nhân/hóa học*.

### D14 · `cornell` (Thẻ `S-cornell` — Thí điểm R2)
- `title_vi = "Sổ tay Học tập Cornell"`, `title_en = "Cornell Study Notebook"`, `category = "notebook"`
- `layout = "cornell-split"`, `font_preset = "libertinus-fira"`
- `tokens`: `accent.primary = "#3B31B8"`, `accent.secondary = "#04694B"`, `accent.tertiary = "#963E08"`, `page.inner = "18mm"`, `page.outer = "22mm"`, `cue.width = "42mm"`.
- `chrome`: `header_archetype = "chapter-tabs"`, `background = "margin-divider"`, `footer_archetype = "outer-folio"`.
- `headings`: `chapter = "giant-numeral"`, `section = "underlined"`, `subsection = "accent-dot"`.
- `frames`: `theorem = "card-outline"`, `formula = "card-outline"`, `warning = "card-outline"` (`icon = "warn"`), `feature = "header-band"`, `summary = "card-outline"`.
- `pedagogy`: `step_style = "tagged-inline"`, `choice_marker = "circled"`, `write_grid = "dots"`.
- `labels`: `summary = { vi = "Tóm tắt cuối bài", en = "Lesson summary" }`, `exam = { vi = "Kiểm tra nhanh", en = "Quick check" }`.
- `features`: `cheatsheet = { vi = "Bảng công thức tóm lược", en = "Cheat sheet", accent = "accent.primary", icon = "star" }`.
- `showcase.tex`: `compute = {set, trig}` — *Sổ tay Lôgic mệnh đề, Bảng chân trị – Bìa Karnaugh (`\SetDrawKarnaugh`) & Công thức biến đổi lượng giác, dùng đầy đủ `BookCueLayout`, `\BookCue`, `\BookFlashcard`, `\BookWriteSpace`*.

---

## Phần II · 20 Bẫy Kỹ thuật `expl3` + LuaTeX + `tagpdf` Cấm Mắc Phải

Đọc kỹ bảng này trước khi viết bất kỳ dòng mã nào ở Giai đoạn R1 (mọi mục có ★ là lỗi đã từng gây đỏ CI thực tế):

| # | Triệu chứng / Bẫy | Nguyên nhân gốc | Cách viết ĐÚNG bắt buộc |
| :---: | :--- | :--- | :--- |
| 1 | ★ Vòng lặp chạy 1 lần dù điều kiện sai | Dùng `\bool_do_while:nn` (kiểm điều kiện *sau*!) | Luôn dùng **`\bool_while_do:nn`** (kiểm điều kiện *trước*!) |
| 2 | ★ `\tl_lower_case:n { \l_@@_x_tl }` không đổi chữ thường | `:n` không mở rộng biến bên trong | Dùng **`\exp_args:NV \str_lowercase:n \l_@@_x_tl`** |
| 3 | ★ Tên biến bị cắt gãy: `\l_@@_col1_dim` | Trong `expl3`, chữ số `0..9` không có catcode chữ cái | Chỉ dùng chữ cái và `_`: **`\l_@@_col_a_dim`** |
| 4 | ★ `\seq_set_split:Nnn` không tách được ở dấu `:` hoặc `;` | `babel` biến `:`, `;` thành active char (catcode 13) | Chuỗi hóa trước bằng `\tl_to_str:n` hoặc dùng `\regex_split:nnN` |
| 5 | ★ `\tl_trim_spaces:n { \seq_item:Nn ... }` không cắt khoảng trắng | `\tl_trim_spaces:n` chỉ nhìn bao ngoài chưa mở rộng | Dùng **`\exp_args:Ne \tl_trim_spaces:n { \seq_item:Nn ... }`** |
| 6 | ★ Truyền biến vào đối số `:n` lưu ra tên macro thay vì giá trị | Thiếu mở rộng biến | Luôn dùng biến thể `:V` hoặc `:e` (`\prop_put:NnV`, `\cs_generate_variant:Nn`) |
| 7 | ★ Gọi hàm `protected` bên trong `\tl_set:Ne` hoặc `\fp_eval:n` | Hàm `protected` không mở rộng được trong ngữ cảnh `e` | Tính bằng hàm `protected` ra biến tạm trước, rồi truyền `:V` |
| 8 | ★ Hai tệp `.dtx` cùng gọi `\cs_generate_variant:Nn` cho 1 hàm lõi | Xung đột/thừa khai báo khi bật `check-declarations` | Sinh biến thể của hàm mô-đun nào ngay tại cuối mô-đun định nghĩa hàm đó |
| 9 | ★ Thiếu `%<@@=ts_<mod>>` sau `%<*code>` | `docstrip` để nguyên ký hiệu `@@` gây lỗi control sequence | Kiểm tra dòng 1–15 của mọi `.dtx` theo Khuôn A5 |
| 10 | ★ `tagpdf` báo số thẻ đoạn mở/đóng lệch nhau (`56` vs `54`) | Mở `\vtop` / `\vbox` thủ công cắt ngang đoạn văn đang mở mà chưa `\par` | Luôn gọi **`\par`** rõ ràng trước khi mở hộp dọc/coffin và trước khi đóng môi trường |
| 11 | ★ `tagpdf` đọc nhầm hình chữ nhật trang trí | Nút `pdf_literal` trần không đánh dấu `/Artifact` | Khi gắn thẻ đang bật (`\tag_if_active:T`), bọc chuỗi PDF bằng **`/Artifact BMC ... EMC`** |
| 12 | ★ `hyperref` cảnh báo token không hợp lệ trong PDF Bookmark | Tiêu đề chương/mục chứa toán `$...$` hoặc lệnh định dạng | Truyền chuỗi tiêu đề sạch qua `\texorpdfstring{#1}{\tl_to_str:n {#1}}` hoặc trình lọc chữ thuần |
| 13 | ★ `tsvisual.py` báo `page-01.png: ảnh trống` dù không có lỗi TeX | Hình hoặc hộp cao vượt `\textheight` khiến TeX đẩy sang trang 2, để lại trang 1 trắng! | Luôn kẹp chiều cao tối đa của hình/hộp không ngắt `<= 0.82\textheight` |
| 14 | ★ `pdf.setpageresources` ghi đè mất phông hoặc ảnh khác trên trang | Gán đè chuỗi tài nguyên thay vì gộp vào `/XObject` | Đọc `pdf.getpageresources()`, nếu đã có `/XObject <<...>>` thì chèn thêm `/TSFm<k> <k> 0 R` vào bên trong, không xóa khóa cũ |
| 15 | Sai đơn vị giữa TeX `sp` và PDF `bp` (lệch `0,375%`, tích lũy thành vài mm ở cuối trang!) | Chia `65536` (`pt`) thay vì đổi ra `bp` (`1 in = 72 bp = 72.27 pt`) | Luôn nhân đúng **`SP_TO_BP = 72.0 / (72.27 * 65536.0)`** trong mọi mô-đun Lua |
| 16 | Lua nối chuỗi số thực ở locale châu Âu/Việt Nam ra dấu `,` (`0,5 0,2 rg` làm hỏng PDF!) | `os.setlocale` ảnh hưởng `tostring`/`string.format` trong một số môi trường | Giữ locale C cho số trong Lua và kiểm bằng `string.gsub(..., ",", ".")` trong hàm `fmt_bp` |
| 17 | `Overfull \hbox` trong bảng tài liệu `l3build doc` do danh sách khóa dài | Bảng `tabular` một dòng không tự ngắt chữ | Dùng cột `p{...}` với `\raggedright\arraybackslash` và chia bảng mỗi 18 dòng trong `tsgen.py` |
| 18 | Rò rỉ khoảng trắng thừa ở đầu/cuối môi trường tạo vạch trắng lạ | Quên `%` hoặc `\ignorespaces` / `\unskip` quanh lệnh môi trường | Kết thúc phần `begin` của môi trường bằng `\ignorespaces` và bắt đầu phần `end` bằng `\par` (với hộp khối) hoặc `\unskip` (với nội dòng) |
| 19 | Sửa danh sách nút trong `pre_output_filter` làm mất con trỏ `head` | Chèn nút đầu danh sách nhưng quên `return head, true` | Trong callback `pre_output_filter` của `luatexbase`, luôn **`return new_head`** chính xác theo hợp đồng LuaTeX |
| 20 | Dòng `.tlg` chứa `!` làm vỡ luật `T10` | Test kiểm tra bắt lỗi nhưng để chế độ mặc định `on-error = error` | Trong mọi test `.lvt` kiểm lỗi, đặt `\msg_redirect_class:nn { warning } { info }` và `\BookSetup{ on-error = warning }` (Khuôn A7) |

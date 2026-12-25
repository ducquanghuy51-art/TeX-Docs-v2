# Plan 012 · Phụ lục A: Lược đồ `*.toml` Chuẩn & Khuôn Tệp Copy-Paste

> **Dành cho mọi agent thợ (`Haiku`, `Hydrogen`, `Flash`):** Khi làm bất kỳ thẻ nào, **BẮT BUỘC** chép đúng khuôn trong phụ lục này, chỉ điền vào phần được thẻ chỉ định. CẤM tự sáng tác cấu trúc tệp, CẤM đổi thứ tự mục, CẤM thêm `\ExplSyntaxOff`.

---

## A1 · `fonts.toml` (Kho Phông Đóng ở Gốc Thư viện — Chép nguyên ở thẻ `R0-02`)

Mọi tên tệp `.otf` dưới đây đã được kiểm chứng tồn tại 100% trong TeX Live 2025 & 2026 trên GitHub Actions:

```toml
# TeX Packages/TeX-Style Packages/Library/fonts.toml
handwriting_file = "texgyrechorus-mediumitalic.otf"

[presets.termes]
serif = ["texgyretermes-regular.otf", "texgyretermes-bold.otf", "texgyretermes-italic.otf", "texgyretermes-bolditalic.otf"]
sans  = ["texgyreheros-regular.otf",  "texgyreheros-bold.otf",  "texgyreheros-italic.otf",  "texgyreheros-bolditalic.otf"]
mono  = ["texgyrecursor-regular.otf", "texgyrecursor-bold.otf"]
math  = "texgyretermes-math.otf"

[presets.pagella]
serif = ["texgyrepagella-regular.otf", "texgyrepagella-bold.otf", "texgyrepagella-italic.otf", "texgyrepagella-bolditalic.otf"]
sans  = ["texgyreheros-regular.otf",   "texgyreheros-bold.otf",   "texgyreheros-italic.otf",   "texgyreheros-bolditalic.otf"]
mono  = ["texgyrecursor-regular.otf",  "texgyrecursor-bold.otf"]
math  = "texgyrepagella-math.otf"

[presets.pagella-fira]
serif = ["texgyrepagella-regular.otf", "texgyrepagella-bold.otf", "texgyrepagella-italic.otf", "texgyrepagella-bolditalic.otf"]
sans  = ["FiraSans-Regular.otf",       "FiraSans-Bold.otf",       "FiraSans-Italic.otf",       "FiraSans-BoldItalic.otf"]
mono  = ["FiraMono-Regular.otf",       "FiraMono-Bold.otf"]
math  = "texgyrepagella-math.otf"

[presets.libertinus-heros]
serif = ["LibertinusSerif-Regular.otf", "LibertinusSerif-Bold.otf", "LibertinusSerif-Italic.otf", "LibertinusSerif-BoldItalic.otf"]
sans  = ["texgyreheroscn-regular.otf",  "texgyreheroscn-bold.otf",  "texgyreheroscn-italic.otf",  "texgyreheroscn-bolditalic.otf"]
mono  = ["LibertinusMono-Regular.otf",  "LibertinusMono-Regular.otf"]
math  = "LibertinusMath-Regular.otf"

[presets.libertinus-fira]
serif = ["LibertinusSerif-Regular.otf", "LibertinusSerif-Bold.otf", "LibertinusSerif-Italic.otf", "LibertinusSerif-BoldItalic.otf"]
sans  = ["FiraSans-Regular.otf",        "FiraSans-Bold.otf",        "FiraSans-Italic.otf",        "FiraSans-BoldItalic.otf"]
mono  = ["FiraMono-Regular.otf",        "FiraMono-Bold.otf"]
math  = "LibertinusMath-Regular.otf"

[presets.source-libertinus]
serif = ["SourceSerif4-Regular.otf", "SourceSerif4-Bold.otf", "SourceSerif4-RegularIt.otf", "SourceSerif4-BoldIt.otf"]
sans  = ["SourceSans3-Regular.otf",  "SourceSans3-Bold.otf",  "SourceSans3-RegularIt.otf",  "SourceSans3-BoldIt.otf"]
mono  = ["FiraMono-Regular.otf",     "FiraMono-Bold.otf"]
math  = "LibertinusMath-Regular.otf"

[presets.schola-franklin]
serif = ["texgyreschola-regular.otf", "texgyreschola-bold.otf", "texgyreschola-italic.otf", "texgyreschola-bolditalic.otf"]
sans  = ["LibreFranklin-Regular.otf", "LibreFranklin-Bold.otf", "LibreFranklin-Italic.otf", "LibreFranklin-BoldItalic.otf"]
mono  = ["texgyrecursor-regular.otf", "texgyrecursor-bold.otf"]
math  = "texgyreschola-math.otf"

[presets.latin-modern]
serif = ["lmroman10-regular.otf", "lmroman10-bold.otf", "lmroman10-italic.otf",  "lmroman10-bolditalic.otf"]
sans  = ["lmsans10-regular.otf",  "lmsans10-bold.otf",  "lmsans10-oblique.otf",  "lmsans10-boldoblique.otf"]
mono  = ["lmmono10-regular.otf",  "lmmono10-regular.otf"]
math  = "latinmodern-math.otf"

[presets.sans-modern]
serif = ["SourceSans3-Regular.otf", "SourceSans3-Bold.otf", "SourceSans3-RegularIt.otf", "SourceSans3-BoldIt.otf"]
sans  = ["SourceSans3-Regular.otf", "SourceSans3-Bold.otf", "SourceSans3-RegularIt.otf", "SourceSans3-BoldIt.otf"]
mono  = ["FiraMono-Regular.otf",    "FiraMono-Bold.otf"]
math  = "LibertinusMath-Regular.otf"
```

---

## A2 · `tokens.toml` (Từ điển Token Hạt nhân — Chép nguyên ở thẻ `R0-02`)

```toml
# TeX Packages/TeX-Style Packages/Library/tokens.toml
[tokens."surface.canvas"]
type = "color"
default = "#FFFFFF"
meaning = "Nền trang giấy chính"

[tokens."surface.subtle"]
type = "color"
default = "#F4F6F9"
meaning = "Nền hộp lý thuyết và khái niệm"

[tokens."surface.elevated"]
type = "color"
default = "#EDF1F7"
meaning = "Nền chuyên đề và đầu bảng"

[tokens."surface.highlight"]
type = "color"
default = "#FEF6DC"
meaning = "Nền cảnh báo và công thức trọng tâm"

[tokens."surface.inverse"]
type = "color"
default = "#111827"
meaning = "Nền đảo cực tối"

[tokens."ink.primary"]
type = "color"
default = "#111827"
meaning = "Mực văn bản chính"

[tokens."ink.secondary"]
type = "color"
default = "#334155"
meaning = "Mực tiêu đề phụ"

[tokens."ink.muted"]
type = "color"
default = "#4B5563"
meaning = "Mực chú thích và số trang"

[tokens."ink.on-accent"]
type = "color"
default = "#FFFFFF"
meaning = "Mực chữ đặt trên nền màu nhấn"

[tokens."ink.on-inverse"]
type = "color"
default = "#F9FAFB"
meaning = "Mực chữ đặt trên nền đảo cực"

[tokens."accent.primary"]
type = "color"
default = "#1D4ED8"
meaning = "Màu nhấn chủ đạo của style"

[tokens."accent.secondary"]
type = "color"
default = "#0F6B63"
meaning = "Màu nhấn thứ hai"

[tokens."accent.tertiary"]
type = "color"
default = "#8A3B0C"
meaning = "Màu nhấn thứ ba"

[tokens."accent.danger"]
type = "color"
default = "#B91C1C"
meaning = "Màu cảnh báo nguy hiểm"

[tokens."stroke.axis"]
type = "color"
default = "#374151"
meaning = "Màu trục tọa độ và khung đậm"

[tokens."stroke.grid"]
type = "color"
default = "#CBD5E1"
meaning = "Màu đường lưới và viền mảnh"

[tokens."stroke.hairline"]
type = "dim"
default = "0.35pt"
meaning = "Độ dày nét lưới mảnh"

[tokens."stroke.thin"]
type = "dim"
default = "0.55pt"
meaning = "Độ dày viền thẻ và bảng"

[tokens."stroke.medium"]
type = "dim"
default = "0.90pt"
meaning = "Độ dày nét chính"

[tokens."stroke.thick"]
type = "dim"
default = "2.50pt"
meaning = "Độ dày thanh nhấn hộp"

[tokens."space.baseline"]
type = "dim"
default = "13.5pt"
meaning = "Bước lưới dòng cơ sở"

[tokens."space.block"]
type = "dim"
default = "9.0pt"
meaning = "Khoảng cách dọc trước và sau hộp"

[tokens."page.inner"]
type = "dim"
default = "20mm"
meaning = "Lề trong gáy sách"

[tokens."page.outer"]
type = "dim"
default = "22mm"
meaning = "Lề ngoài trang sách"

[tokens."page.top"]
type = "dim"
default = "22mm"
meaning = "Lề trên"

[tokens."page.bottom"]
type = "dim"
default = "22mm"
meaning = "Lề dưới"

[tokens."page.bleed"]
type = "dim"
default = "3mm"
meaning = "Tràn lề in ấn"

[tokens."margin.sep"]
type = "dim"
default = "5mm"
meaning = "Khoảng cách sang cột ghi chú lề"

[tokens."margin.width"]
type = "dim"
default = "34mm"
meaning = "Bề rộng cột ghi chú lề"

[tokens."margin.gap"]
type = "dim"
default = "4.5pt"
meaning = "Khoảng hở tối thiểu giữa hai ghi chú lề"

[tokens."cue.width"]
type = "dim"
default = "40mm"
meaning = "Bề rộng cột gợi ý Cornell"

[tokens."write.step"]
type = "dim"
default = "6.5mm"
meaning = "Khoảng cách dòng viết học sinh"

[tokens."box.pad-x"]
type = "dim"
default = "9pt"
meaning = "Đệm ngang trong hộp"

[tokens."box.pad-y"]
type = "dim"
default = "7pt"
meaning = "Đệm dọc trong hộp"

[tokens."box.radius"]
type = "dim"
default = "2.5pt"
meaning = "Bán kính góc bo hộp"

# Các cặp bắt buộc kiểm tương phản WCAG 2.2 ở cả 4 chế độ
[contrast]
text_pairs = [
  ["ink.primary", "surface.canvas", 7.0],
  ["ink.primary", "surface.subtle", 4.5],
  ["ink.primary", "surface.elevated", 4.5],
  ["ink.primary", "surface.highlight", 4.5],
  ["ink.secondary", "surface.canvas", 4.5],
  ["ink.muted", "surface.canvas", 4.5],
  ["ink.on-accent", "accent.primary", 4.5],
  ["ink.on-accent", "accent.secondary", 4.5],
  ["ink.on-inverse", "surface.inverse", 7.0],
  ["accent.primary", "surface.canvas", 4.5],
  ["accent.primary", "surface.subtle", 4.5],
  ["accent.secondary", "surface.canvas", 4.5],
  ["accent.tertiary", "surface.canvas", 4.5],
  ["accent.tertiary", "surface.highlight", 4.5],
  ["accent.danger", "surface.highlight", 4.5],
]
```

---

## A3 · `keys.toml` & `components.toml` (Cấu trúc Khóa và 48 Mục Lệnh/Môi trường Đóng)

### A3.1 Cấu trúc một mục trong `keys.toml`

```toml
[class_options.style]
type = "text"
default = "plain"
meaning = "Tên gói giao diện sách"

[class_options.lang]
type = "choice"
choices = ["vi", "en"]
default = "vi"
meaning = "Ngôn ngữ nhãn sư phạm và siêu dữ liệu"

# ... (đủ 8 tùy chọn lớp ở Design 002 §6.2)

[keys.title]
type = "text"
default = ""
meaning = "Tiêu đề hiển thị của thành phần"
example = "{Định lý giá trị trung bình}"

[keys.kind]
type = "choice"
choices = [
  "concept", "keypoint", "notation", "law",
  "definition", "theorem", "lemma", "corollary", "proposition", "axiom", "remark",
  "note", "tip", "warning", "pitfall", "history",
  "strategy", "explain", "check", "similar", "method",
  "practice", "review", "challenge", "mixed",
  "solutions", "hints", "answers"
]
default = ""
meaning = "Phân loại con của hộp hoặc danh sách"
example = "theorem"

[keys.level]
type = "int"
min = 1
max = 5
default = "0"
meaning = "Mức độ khó từ 1 đến 5"
example = "3"

# Đầy đủ các khóa: title, subtitle, author, edition, publisher, year, isbn, logo, series,
# theme, on-error, image, badge, tagline, dedication, note, summary, barcode, url,
# number, short, lead, quote, time, label, columns, kind, numbered, of, qed, important,
# type, source, topic, for, method, tag, score, answer, id, correct, digits, unit,
# lines, grid, code, duration, subject, grade, institution, total, instruction,
# scope, mcq, tf, caption, width, alt, float, ratio, valign, gap, offset, items,
# depth, en, def, index, qr.
```

### A3.2 Cấu trúc một mục trong `components.toml`

Mỗi mục khai báo đầy đủ để `tsgen.py` sinh toàn bộ `\NewDocumentCommand` / `\NewDocumentEnvironment` mà không cần một dòng viết tay nào trong `tscore-api.dtx`:

```toml
[components.BookTheorem]
form    = "env"                 # cmd0_brace | cmd0_opt | cmd1 | cmd2 | env
keys    = ["title", "kind", "numbered", "label"]
kinds   = ["definition", "theorem", "lemma", "corollary", "proposition", "axiom", "remark"]
default_kind = "theorem"
counter = "theorem"
tag     = "Aside"
handler = "blocks_theorem"      # Gọi \ts_blocks_theorem_begin: và \ts_blocks_theorem_end:

[components.BookFigure]
form    = "cmd1"
keys    = ["caption", "short", "width", "alt!", "source", "float", "label"]
counter = "figure"
tag     = "Figure"
handler = "floats_figure"       # Gọi \ts_floats_figure:n {#1}
```

Đủ 48 mục đóng kín hoàn toàn giao diện:
- **Cấu hình & Đầu sách (5):** `BookSetup` (`cmd0_brace`), `BookCover` (`cmd0_opt`), `BookTitlePage` (`cmd0_opt`), `BookFrontMatter` (`env`), `BookBackCover` (`cmd0_opt`).
- **Phân mục (4):** `BookPart` (`cmd1`), `BookChapter` (`cmd1`), `BookSection` (`cmd1`), `BookSubsection` (`cmd1`).
- **Lý thuyết (9):** `BookObjectives` (`env`), `BookItem` (`cmd1`), `BookConcept` (`env`), `BookTheorem` (`env`), `BookProof` (`env`), `BookFormula` (`env`), `BookNote` (`cmd1`), `BookFeature` (`env`), `BookSummary` (`env`).
- **Ví dụ & Giải (5):** `BookExample` (`env`), `BookStrategy` (`env`), `BookSolution` (`env`), `BookStep` (`cmd2`), `BookHint` (`env`).
- **Bài tập & Khảo thí (15):** `BookExercise` (`env`), `BookProblem` (`env`), `BookQuestion` (`cmd1`), `BookSubquestion` (`cmd1`), `BookChoices` (`cmd1`), `BookTrueFalse` (`cmd1`), `BookShortAnswer` (`cmd1`), `BookEssay` (`env`), `BookExam` (`env`), `BookExamPart` (`cmd1`), `BookMarkScheme` (`env`), `BookScore` (`cmd1`), `BookAnswer` (`cmd1`), `BookPrintHints` (`cmd0_opt`), `BookPrintSolutions` (`cmd0_opt`), `BookPrintAnswers` (`cmd0_opt`), `BookAnswerSheet` (`cmd0_opt`). *(Tổng 17 lệnh/env trong nhóm này.)*
- **Không gian, Lề & Điều hướng (10):** `BookFigure` (`cmd1`), `BookTable` (`env`), `BookBeside` (`cmd2`), `BookMarginNote` (`cmd1`), `BookMarginFigure` (`cmd1`), `BookCueLayout` (`env`), `BookCue` (`cmd1`), `BookFlashcard` (`cmd2`), `BookWriteSpace` (`cmd0_opt`), `BookChecklist` (`cmd0_opt`), `BookContents` (`cmd0_opt`), `BookTerm` (`cmd1`), `BookGlossary` (`cmd0_opt`), `BookPrintIndex` (`cmd0_opt`), `BookLink` (`cmd2`). *(Đầy đủ 100% lệnh trong kiểm kê!)*

---

## A4 · Khuôn `build-common.lua` & `build.lua`

### A4.1 `build-common.lua` (ở gốc `TeX-Style Packages/Library/`)

```lua
-- build-common.lua — dùng chung cho core và mọi styles/<tên>
checkengines = { "luatex" }
stdengine    = "luatex"

sourcefiledir = "src"
testfiledir   = "testfiles"
docfiledir    = "src"

installfiles = { "**/*.cls", "**/*.sty", "**/*.lua" }
sourcefiles  = { "*.dtx", "lua/*.lua" }
unpackfiles  = { "*.dtx" }

if usescore then
  checkdeps = { maindir .. "/core" }
  typesetdeps = { maindir .. "/core" }
end
```

### A4.2 `core/build.lua` và `styles/<tên>/build.lua`

- `core/build.lua`:
  ```lua
  module = "tsbook"
  maindir = ".."
  usescore = false
  dofile(maindir .. "/build-common.lua")
  ```
- `styles/<tên>/build.lua` *(sinh tự động bởi `tsgen.py`)*:
  ```lua
  -- Generated by tools/tsgen.py. Do not edit.
  module = "tsstyle-<tên>"
  maindir = "../.."
  usescore = true
  dofile(maindir .. "/build-common.lua")
  ```

---

## A5 · Khuôn Tệp Nguồn `.dtx` Viết Tay trong `core/src/`

```latex
% \iffalse meta-comment
% Part of tsbook (TeX-Style Library). Typeset through tsbook.dtx.
% \fi
%
% \begin{documentation}
% \section{«Tên mô-đun»: «Mô tả một câu»}
% \end{documentation}
%
% \begin{implementation}
%    \begin{macrocode}
%<*code>
%<@@=ts_«mod»>
\NeedsTeXFormat{LaTeX2e}[2023-11-01]
\ProvidesExplPackage{tscore-«name»}{@DATE@}{@VERSION@}{«Mô tả ngắn ASCII»}

«khai báo biến \tl_new:N, \dim_new:N, \int_new:N, \bool_new:N, \coffin_new:N ở đầu tệp»

«định nghĩa hàm nội bộ \cs_new_protected:Npn \@@_...: và hàm tầng 3 \cs_new_protected:Npn \ts_«mod»_...:»

%</code>
%    \end{macrocode}
% \end{implementation}
```

**5 quy tắc sống còn khi dùng khuôn `.dtx`:**
1. Dòng `%<@@=ts_«mod»>` PHẢI đứng ngay sau `%<*code>`.
2. Mọi biến cục bộ/toàn cục khai báo một lần ở đầu tệp, bên ngoài mọi hàm. Tên biến **CẤM chứa chữ số** (`\l_@@_col_a_dim`, KHÔNG viết `\l_@@_col1_dim`).
3. Mọi dòng mã ≤ 88 ký tự, thụt đầu dòng 2 dấu cách.
4. CẤM dùng `\ExplSyntaxOff`, `\def`, `\let`, `\newcommand`.
5. Không vượt quá 500 dòng mã trong một tệp `.dtx` và 50 dòng trong một hàm.

---

## A6 · Khuôn Mô-đun Lua trong `core/src/lua/ts«tên».lua`

```lua
-- ts«tên».lua — Part of tsbook (TeX-Style Library).
tsbook = tsbook or {}
if tsbook.«tên» then
  return tsbook.«tên»
end

local M = {}
local SP_TO_BP = 72.0 / (72.27 * 65536.0)

local function fmt_bp(sp)
  local v = sp * SP_TO_BP
  if math.abs(v) < 1e-6 then v = 0 end
  return string.format("%.4f", v)
end

-- «các hàm local và M.<hàm> (mỗi hàm <= 50 dòng, tổng tệp <= 400 dòng)»

tsbook.«tên» = M
return M
```

---

## A7 · Khuôn Tệp Test Đơn vị `.lvt` (100% ASCII, Chạy trên `luatex`)

```latex
% Test for tscore-«name»; messages raised here: «danh sách mã lỗi hoặc none»
\input{regression-test.tex}
\documentclass[style=plain, lang=en]{tsbook}
\ExplSyntaxOn
\debug_on:n { check-declarations, deprecation }
\msg_redirect_class:nn { warning } { info }
\ExplSyntaxOff
\BookSetup{ on-error = warning }
\begin{document}
\START
\TEST{«tên-ca-thử-kebab-case»}{
  «lệnh cần kiểm tra; dùng \TYPE{...} để ghi giá trị chuẩn hóa ra .tlg»
}
\END
```

---

## A8 · Khuôn `styles/<tên>/showcase.tex`, `README.md`, `CHANGELOG.md`

### A8.1 `styles/<tên>/examples/showcase.tex`

```latex
\documentclass[style=«tên-style», lang=vi, paper=b5, compute={«2-3 gói compute phù hợp»}]{tsbook}
\BookSetup{
  title     = {«Tên sách mẫu nguyên bản phù hợp chuyên ngành»},
  subtitle  = {«Phụ đề chuyên khảo»},
  author    = {Ban Biên Soạn TeX-Docs},
  publisher = {Ấn bản Tham chiếu TeX-Style v2},
  year      = {2026}
}
\begin{document}
\BookTitlePage
\BookChapter[lead={«Đoạn dẫn nhập sư phạm 2-3 câu»}]{«Tên chương nguyên bản»}
\begin{BookObjectives}
  \BookItem{«Mục tiêu 1»}
  \BookItem{«Mục tiêu 2»}
\end{BookObjectives}
\BookSection{«Mục 1»}
«Tối thiểu 20 thành phần ngữ nghĩa đặc trưng của style + ít nhất 2 hình vẽ thật từ TeX-Compute»
\BookPrintAnswers[scope=chapter]
\BookPrintSolutions[scope=chapter]
\end{document}
```
*(Tuyệt đối không dùng `Lorem ipsum`, không sao chép nguyên văn sách thương mại, toàn bộ lời giải và phép tính toán học/vật lý phải chính xác 100%, tốt nhất lấy thẳng kết quả từ `\LPPrint`, `\CalcPrint`, `\GeoPrint`, `\ProbPrint`, `\StatPrint`!)*

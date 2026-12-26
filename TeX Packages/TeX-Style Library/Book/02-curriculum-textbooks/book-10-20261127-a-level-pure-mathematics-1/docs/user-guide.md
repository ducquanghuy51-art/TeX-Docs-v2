# alevelpm1: lớp LuaLaTeX cho sách *A Level Pure Mathematics 1*

Khổ trim 219 × 276 mm, bleed 3 mm. Trạng thái nghiệm thu: [DoD.md](DoD.md). Quyết định và giả thuyết: [ADR.md](ADR.md).

## Biên dịch (chạy trong `alevelpm1/`)

Cần TeX Live ≥ 2023, LuaLaTeX, `latexmk`. Script kiểm thử cần Python 3, PyMuPDF và `pdffonts`; `run_all.sh` cần bash. PDF mẫu đặt ở `../raw/`.

```powershell
latexmk tests/apm-demo.tex
```

```powershell
bash tests/py/run_all.sh
```

`.latexmkrc` đặt đường dẫn tới `sty/` và `lua/`. Nếu gọi `lualatex` trực tiếp, đặt `TEXINPUTS=./sty//;` và `LUAINPUTS=./lua//;`.

## Khung một cuốn sách

```latex
\documentclass{alevelpm1}
\apmsetup{chapterimage=assets/chapter-placeholder.jpg}
\begin{document}
\frontmatter
\tableofcontents
\apmstubpage{Series introduction}
\mainmatter
\chapter{Quadratics}
\begin{apmobjectives}
  \item finish the list with a full stop.
\end{apmobjectives}
\section{Solving quadratic equations by factorisation}
Text.
\backmatter
\apmstubpage{Index}
\end{document}
```

## Tuỳ chọn lớp

`bleed` (mặc định) / `nobleed`; `screen` (mặc định) / `print`; `fonts=free` (mặc định) / `original`; `proof` (chỉ trim); `draft` (khung vùng chữ, đánh dấu dòng tràn, danh sách giả định); `debuggrid` (lưới 5 bp, hai trục lề); `answers` (giữ chỗ, chưa có tác dụng).

## API (Interface Snapshot M7)

| Nhóm | Lệnh / môi trường |
|---|---|
| Thiết lập | `\apmsetup{bleed, textbottom, hdrdark, runninghead, booktitle, chapterimage, objectiveshead, autotoc}`, `\apmsettextbottom`, `\apmsethdrdark`, `\apmmathsetup` |
| Chương, mục | `\chapter`, `\chapter*`, `\chapterimage`, `apmobjectives`, `\section[*]`, `\subsection*`, `\apmsectionbefore`, `\apmbody` |
| Toán, hình | `\apmterm`, `\apmdisplay`, `\apmfrac[*]`, `\apmarrows`, `\apmreg`, `apmfigure`, `\apmrightangle`, `\apmcaption` (không in) |
| Hộp | `apmprereq`, `apmexplore`, `apmworked`, `apmkeypoint`, `apmsoltext`; `\apmtip`, `\apmweblink`, `\apmicon` |
| Trong hộp | `\apmanswer[thêm]`, `\apmfirstbase`, `\apmsolskip`, `\apmsolrow`, `\apmsolline`, `\apmeqlabel`, `\apmeqnum`, `\apmboxfigure`, `\apmpills`, `\apmpill`, `\apmhandrow`, `\apmprereqrow`, `\apmcellq`, `\apmcellpart` |
| Bài tập | `apmexercise`, `apmparts`, `apmreview`, `apmcrosstopic`; `\apmmark`, `\apmcite`, `\apmmarker`, `\apmfirstpart`, `\apmstem`, `\apmrowgap` |
| Checklist | `apmchecklist`; `\apmckgroup`, `\apmckitem`, `\apmckpara`, `\apmckvar`, `\apmckskip`, `\apmchecktable`, `\apmckrow` |
| Mục lục, phần | `\tableofcontents`, `\apmaddtoc{loại}{chữ}[trang]` (`front`, `chapter`, `section`, `review`, `crosstopic`), `\apmstubpage`, `\frontmatter`, `\mainmatter`, `\backmatter` |

Review và Cross-topic tự vào mục lục. Chi tiết và giới hạn của từng nhóm: `M1-notes.md` … `M7-notes.md`.

## Mã lỗi và cảnh báo

| Mã | Ý nghĩa | Mã | Ý nghĩa |
|---|---|---|---|
| E00 | không phải LuaLaTeX | W01 | `answers` chưa có tác dụng |
| E01 | `bleed` và `nobleed` | W03 | ghi chú lề bị đẩy lên |
| E02 | `print` và `screen` | W04 | option lạ |
| E03 | thiếu token | W05 | running head quá dài |
| E04 | thiếu font gốc | W06 | thiếu ảnh chương |
| E05 | hộp cao hơn trang | W07 | mục tiêu dài hơn 3 dòng |
| E06 | Checklist quá một trang | W08 | caption bị bỏ qua |
| E07 | nạp gói bị cấm | W09 | công thức quá rộng |
| E08 | `apmobjectives` sai chỗ | W10 | lời bình quá 3 dòng |
| E10 | loại mục lục lạ | W11 | điểm `[n]` quá rộng |
| E11 | không nối được Review vào mục lục | W12 | hai marker một câu |
| | | W13 | `\tag` bị bỏ |
| | | W14 | danh sách giả định (`draft`) |

## Quy tắc khi sửa mã

- Mọi số có đơn vị chỉ khai báo trong `sty/apm-tokens.sty` (`measure_spans.py ssot` kiểm).
- `tests/ref/spec.json` được sinh khi biên dịch `test-m1-tokens.tex`. Đổi token thì chạy lại test này trước.
- Ngắt dòng trang mở chương chỉ dư khoảng 0,3 bp (M4-notes). Đổi font, tracking hay khoảng toán thì chạy `pixel_diff.py`.
- `tests/test-m7-bkdata.tex` là dữ liệu mục lục sinh từ PDF mẫu. `tests/apm-demo.tex` ban đầu ghép từ các khối của test M3, M5, M6, sau đó được chỉnh tay theo trang mẫu; sửa trực tiếp tệp này. Các số chỉnh gắn với nội dung hiện tại, đổi chữ thì phải đo lại.

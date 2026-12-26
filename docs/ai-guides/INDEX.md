# Hướng dẫn Nhanh cho AI (`TeX-Style` & `TeX-Compute`)

> **Tiết kiệm token:** Đọc tệp này trước, mở đúng các thẻ cần dùng bên dưới; **KHÔNG** đọc `.dtx`, `.toml`, `testfiles/`.

## 1. Engine & Biên dịch
- **Bắt buộc `lualatex`** (nạp sẵn `fontspec`, `xcolor`, `hyperref`, `bookmark`, `microtype`).
- Biên dịch CLI: `node scripts/ts-compile.mjs <file.tex>` (cài gói bằng `node scripts/sync-packages.mjs --build`).
- Có đồ thị/hình học/tính toán → **BẮT BUỘC** dùng `compute={func|geo|...}`, **CẤM** tự vẽ `\begin{picture}` / `\qbezier` tay.

```latex
\documentclass[style=calculus-modern, lang=vi, paper=a4, mode=screen, compute={func}]{tsbook}
\BookSetup{title={Tên tài liệu}, author={Tác giả}}
\begin{document}
\BookChapter{Chương mở đầu}
...
\end{document}
```

## 2. Đọc tiếp (chỉ mở tệp cần)
| Nhu cầu | Tệp |
| :--- | :--- |
| Lệnh/môi trường `tsbook` | [tex-style-core.md](tex-style-core.md) |
| 15 style, font, token màu | [style-catalog.md](style-catalog.md) |
| Quy luật `TeX-Compute` `fast*` | [tex-compute-core.md](tex-compute-core.md) |
| Thẻ 1 gói tính toán cụ thể | [fastfunc](compute/fastfunc.md), [fastgeo](compute/fastgeo.md), [fastgraph](compute/fastgraph.md), [fastlinalg](compute/fastlinalg.md), [fastprob](compute/fastprob.md), [fastseq](compute/fastseq.md), [fastset](compute/fastset.md), [faststat](compute/faststat.md), [fasttrig](compute/fasttrig.md) |
| Khung `.tex` chạy ngay | [coursebook](recipes/coursebook.tex), [exam-vn](recipes/exam-vn.tex), [olympiad](recipes/olympiad.tex), [cornell](recipes/cornell.tex), [solution-qr](recipes/solution-qr.tex), [func-plot](recipes/func-plot.tex) |

## 3. 6 Lỗi hay gặp
1. Dùng `pdflatex`/`xelatex` → bắt buộc `lualatex`.
2. Tự vẽ đồ thị bằng `\begin{picture}`/`\qbezier` → dùng `compute={func}` + `\CalcDrawFunction`.
3. `\BookSummary{...}` / `\begin{BookChoices}` → đúng là `\begin{BookSummary}` / `\BookChoices{...}`.
4. `\begin{BookWarning}` → dùng `\BookNote[kind=warning]{...}`.
5. `\BookScore{chữ}` → chỉ truyền số (`\BookScore{2}`).
6. `style=dots` trong `\BookWriteSpace` → dùng `grid=dots`.

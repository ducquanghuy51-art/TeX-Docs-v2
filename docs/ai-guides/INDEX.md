# Hướng dẫn Nhanh cho AI (`TeX-Style` & `TeX-Compute`)

> **Quy tắc tiết kiệm token:** Chỉ đọc tệp này trước. Mở đúng 1–2 tệp con bên dưới; **KHÔNG** đọc mã nguồn `.dtx`, `.toml`, hay `testfiles/`.

## 1. Engine & Preamble chuẩn
- **Bắt buộc `lualatex`** khi dùng `tsbook` (nạp sẵn `fontspec`, `xcolor`, `hyperref`, `bookmark`, `microtype`).
- Kết hợp Compute: truyền `compute={func,geo}` (hoặc `compute=all`) vào `\documentclass[...]`; **không** cần tự nạp `tccore`.
- Biên dịch CLI ngoài `TeX Editor`: thêm `~/.fasttex/packages` vào `TEXINPUTS` & `LUAINPUTS` (cài bằng `node scripts/sync-packages.mjs --build`).

```latex
\documentclass[style=calculus-modern, lang=vi, paper=a4, mode=screen, color=color, compute={func}]{tsbook}
\BookSetup{title={Tên tài liệu}, author={Tác giả}}
\begin{document}
\BookChapter{Chương mở đầu}
...
\end{document}
```

## 2. Cây quyết định đọc tiếp (chỉ mở tệp cần)
| Nhu cầu | Đọc tệp |
| :--- | :--- |
| Soạn sách/giáo trình/đề thi với `tsbook` | [tex-style-core.md](tex-style-core.md) |
| Đổi style (15 mẫu), font preset, token màu | [style-catalog.md](style-catalog.md) |
| Dùng bất kỳ gói tính toán `fast*` nào | [tex-compute-core.md](tex-compute-core.md) |
| Dùng 1 gói tính toán cụ thể | `compute/<pkg>.md`: [fastfunc](compute/fastfunc.md), [fastgeo](compute/fastgeo.md), [fastgraph](compute/fastgraph.md), [fastlinalg](compute/fastlinalg.md), [fastprob](compute/fastprob.md), [fastseq](compute/fastseq.md), [fastset](compute/fastset.md), [faststat](compute/faststat.md), [fasttrig](compute/fasttrig.md) |
| Copy khung `.tex` chạy ngay | `recipes/`: [coursebook](recipes/coursebook.tex), [exam-vn](recipes/exam-vn.tex), [olympiad](recipes/olympiad.tex), [cornell](recipes/cornell.tex), [solution-qr](recipes/solution-qr.tex) |

## 3. 5 Lỗi hay gặp nhất (tránh ngay từ đầu)
1. **Đừng** dùng `pdflatex` / `xelatex` cho `tsbook` → bắt buộc `lualatex`.
2. **Đừng** viết `\begin{BookWarning}` → dùng `\BookNote[kind=warning]{...}`.
3. **Đừng** truyền chữ vào `\BookScore{...}` → chỉ truyền số (`\BookScore{2}`).
4. **Đừng** dùng `style=dots` cho `\BookWriteSpace` → dùng `grid=dots`.
5. **Đừng** tự viết `\usepackage{hyperref}` hoặc `\usepackage{bookmark}` → `tsbook` đã nạp sẵn.

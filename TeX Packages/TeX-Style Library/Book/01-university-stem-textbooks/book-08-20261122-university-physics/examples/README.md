# Ví dụ trình diễn

`example-002_2026-11-27_chuong-mau-vecto.tex` (kèm PDF dựng bằng XeLaTeX): một chương mẫu tiếng Việt trên API v1.1, gồm bìa, mục lục, mở chương, thân bài, tóm tắt, thuật ngữ, bài tập và phụ lục.

Biên dịch 3 lần, từ thư mục này, với `src/` trong `TEXINPUTS`:

```powershell
$env:TEXINPUTS = ".;../src//;"; xelatex example-002_2026-11-27_chuong-mau-vecto.tex
```

- Nội dung là chữ mẫu, chưa qua biên tập chuyên môn; ảnh đầu chương và chân dung để trống; chữ trong hình và một số nhãn của gói là tiếng Anh.
- Ca `show` trong `tests/cases.json` kiểm: không tràn, không trang trống, chữ ≥ 6pt, không dòng chữ đè nhau, không tuyên bố "100%".
- Bản showcase cũ (dựng bằng mã plan-003 đã bị loại) nằm ở `archive/2026-11-27_with-plan-003/showcase/`.

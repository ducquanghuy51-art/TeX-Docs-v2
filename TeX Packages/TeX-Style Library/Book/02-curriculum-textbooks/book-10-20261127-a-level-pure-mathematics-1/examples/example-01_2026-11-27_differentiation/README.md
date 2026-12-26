# Ví dụ 001: Differentiation (đạo hàm)

Một chương hoàn chỉnh dựng bằng lớp `alevelpm1`, khác chủ đề với bản demo (Quadratics). Nội dung tự soạn cho ví dụ này, tên sách trên header cũng là tên đặt cho ví dụ.

Gồm: trang mở chương, kiến thức cần có, 4 mục, Explore, 3 Key Point, 4 Worked Example, 2 Exercise, 2 hình vẽ TikZ, ghi chú lề, Checklist và Review.

## Biên dịch (chạy trong thư mục này)

```powershell
latexmk differentiation.tex
```

PDF nằm ở `build/differentiation.pdf`. `.latexmkrc` trỏ tới lớp ở `../../alevelpm1/`, nên hãy giữ nguyên vị trí tương đối của hai thư mục.

## Tệp

| Tệp | Vai trò |
|---|---|
| `differentiation.tex` | nguồn của chương |
| `.latexmkrc` | LuaLaTeX và đường dẫn tới lớp |
| `opener.jpg` | ảnh mở chương |
| `make_opener.py` | sinh lại `opener.jpg` (cần Pillow) |

## Khi sửa

Ví dụ dùng vài chỉnh tay (`\apmsolskip`, `\apmanswer[3bp]`) để chừa chỗ quanh phân số. Đổi nội dung thì xem lại các số này. Hộp có tuỳ chọn `wide` lấn ra lề, nên đừng đặt `\apmtip` hay `\apmweblink` ngang với hộp đó.

## Quy tắc đặt tên thư mục

`example-<stt 3 chữ số>_<ngày YYYY-MM-DD>_<nội dung>`

# vnsolmanual

Gói LaTeX dựng **sách lời giải đề thi** (Toán THPT, cấu trúc 12 trắc nghiệm + 4 Đúng/Sai + 6 trả lời ngắn):
banner đề với mã QR vector, ma trận đáp án nhanh có liên kết hai chiều tới lời giải, lời giải từng bước,
hộp chốt đáp án, barem điểm, giải hai cách, mẹo giải nhanh, quy trình bấm Casio, câu Đúng/Sai chi tiết từng ý,
bảng biến thiên và hình vẽ, bẫy mất điểm, bài toán thực tế 3 giai đoạn, phân tích ma trận độ khó.
Bốn giao diện màu (`aops`, `zkai`, `cambridge`, `monochrome`) và ba chế độ in (`full`, `compact`, `rubriconly`).

Phiên bản hiện tại: **v1.3** (`look=modern` mặc định; `look=classic` giữ đúng diện mạo v1.2) (xem [CHANGELOG.md](CHANGELOG.md)). Giấy phép: LPPL 1.3c ([LICENSE](LICENSE)).

## Cài đặt

Cần TeX Live đầy đủ (kiểm tra trên **TeX Live 2025**; chưa kiểm tra bản cũ hơn). Các gói: `vntex` (mã hóa T5),
`tex-gyre`, `newtx`, `tcolorbox`, `tikz`/`pgf`, `qrcode`, `fancyhdr`, `geometry`, `xcolor`, `etoolbox`, `amsmath`,
`needspace`, `graphicx`, `hyperref`; riêng lualatex/xelatex cần `fontspec` và `unicode-math`.

Chép `vnsolmanual.sty` vào thư mục tài liệu (hoặc vào cây `texmf` cục bộ).

## Dùng nhanh

```latex
\documentclass[11pt,a4paper]{article}
\usepackage[theme=aops,style=full]{vnsolmanual}
\begin{document}
\smheader{101}{De thi tham khao}{Thoi gian 90 phut}{https://example.com/video-101}
\begin{smquickkey}
  \smkeysection{PHAN I}  \smkeymcq{1}{C}\smkeymcq{2}{B}
\end{smquickkey}
\begin{smsolution}[mucdo=VD, phan=1]{1}{De bai ...}
  \smstep{1}{Dao ham}{\smexplain{y'=3x^2-6x+m}{Dao ham da thuc.}}
  \smfinalmcq{C}{Ket luan.}
\end{smsolution}
\end{document}
```

Biên dịch bằng **pdflatex, ít nhất hai lượt** (tab lề, liên kết và đối chiếu đáp án cần `.aux`).
Ví dụ đầy đủ: [demo_vnsolmanual.tex](demo_vnsolmanual.tex). Tra cứu cú pháp, tùy chọn, bảng thông báo và
câu hỏi thường gặp: [vnsolmanual-doc.tex](vnsolmanual-doc.tex) (biên dịch ra `vnsolmanual-doc.pdf`).

Lưu ý khi gõ URL cho mã QR: `%` phải là `\%`, `#` phải là `\#`.

## Kiểm thử (Windows / PowerShell)

| Lệnh | Việc làm |
|---|---|
| `powershell -File tests\run.ps1` | Biên dịch demo 7 cấu hình (pdflatex/lualatex/xelatex x theme x style), in lỗi/cảnh báo/trang |
| `powershell -File tests\visual.ps1 [-Save]` | So hash PNG từng trang với ảnh chuẩn (phát hiện đổi bố cục ngoài ý muốn) |
| `powershell -File tests\run-neg.ps1` | 27 test lỗi đầu vào và hành vi (xem `tests/neg/README.md`) |
| `python tests\qr_test.py` | Giải mã mã QR với URL có ký tự đặc biệt (cần `opencv-python`) |
| `python tests\perf.py 10 50 100` | Đo thời gian biên dịch tài liệu lớn |
| `l3build check` | Bộ hồi quy `l3build` (xem `build.lua`) |
| `python tests\contrast.py` | Tương phản WCAG của ~40 cặp (chữ, nền) cho 4 theme; `--allow-known` bỏ qua các lỗi đã biết trong `tests/contrast-known.txt` |
| `powershell -File tests\tokens.ps1` | Đếm token thiết kế gõ tay (bán kính, viền, đệm, cỡ chữ, tint); `-Check` so với đích kế hoạch 02 |
| `powershell -File tests\gallery.ps1` | Dựng "gallery" mọi khối (4 theme x full/compact), so với ảnh nền và xuất ảnh [TRƯỚC \| SAU \| KHÁC BIỆT] để duyệt (cần Pillow) |
| `powershell -File tests\visual.ps1 -Approve "lý do"` | Lưu ảnh chuẩn **khác cũ** có chủ ý và ghi `tests/ui-approvals.md` (`-Save` trần bị từ chối nếu ảnh đổi) |

## Cấu trúc thư mục

```
vnsolmanual.sty          gói
vnsolmanual-doc.tex      tài liệu (cú pháp, tùy chọn, thông báo, FAQ)
demo_vnsolmanual.tex     ví dụ đề thi đầy đủ
build.lua, testfiles/    hồi quy l3build
tests/                   kiểm thử PowerShell/Python, ảnh chuẩn, đường cơ sở
reviews/, plans/         đánh giá và kế hoạch phát triển
```

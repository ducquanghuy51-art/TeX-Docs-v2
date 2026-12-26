# Phase 2 (plan-002) — số đo phông & cột

Công cụ: `tools/colcheck.tex` + `tools/colcheck.py` (đo ký tự/dòng trên văn bản mẫu tiếng Anh, cùng một đoạn lặp lại).

## Số ký tự/dòng

| Cấu hình | Cột chính (65.5%) | Cột lề (31%) | Lưới 3 cột (31.2%) |
|---|---:|---:|---:|
| pdfTeX, Times, lề 36/38pt (trước Phase 2) | 84.2 | 44.9 | 38.0 |
| XeTeX, EB Garamond 10pt, lề 36/38pt | 91.1 | 44.1 | 42.2 |
| pdfTeX, Times, lề 48/52pt | 79.9 | 43.7 | 36.5 |
| **XeTeX, EB Garamond `Scale=1.1`, lề 48/52pt (hiện tại)** | **78.5** | 36.4* | **35.1** |

\* Trung bình cột lề bị kéo xuống bởi các dòng ngắn cuối đoạn; dòng đầy đạt 40–56 ký tự.

## Hai quyết định (và vì sao)

1. **Lề inner/outer 36/38pt → 48/52pt.** Bề rộng văn bản giảm từ 184 mm xuống 175 mm. Lý do: hình Figure 1.13/1.14 được đặc tả rộng ~174 mm và hình bài tập 54 mm = 31.2% của ~174 mm; với 184 mm cột 3 rộng 57 mm, lệch hình 54 mm. Hệ quả phụ: Figure 1.12 phải thu từ 57 mm xuống 54 mm để vừa cột lề. Các token `\PTMargin*` nay thực sự điều khiển `\geometry`.
2. **EB Garamond `Scale=1.1`.** x-height của Garamond nhỏ hơn Times; hệ số 1.1 giúp thân văn bản đọc tương đương Times 10pt mà không phải đổi các cỡ chữ khác. Leading 13.5pt giờ tương ứng tỷ lệ ~1.23 (không còn 1.35 danh nghĩa).

## Cổng QG-2.3 của plan-002

* Cột chính **55–70 ký tự/dòng: KHÔNG ĐẠT** (78.5).
* Lưới 3 cột **≥ 30 ký tự/dòng: ĐẠT** (35.1).

Lý do không đạt: với tỷ lệ cột 65.5% cố định bởi đặc tả và chữ 10pt, không thể xuống dưới ~75 ký tự/dòng trên khổ 210 mm mà không đổi lưới hoặc dùng chữ ≥ 12pt. Đề xuất chỉnh gate thành **60–80** (đúng mức sách giáo khoa dày có cột lề) hoặc, nếu muốn ≤ 70, đổi cột chính thành ~58% (ảnh hưởng đặc tả gốc). Đây là quyết định thiết kế, chưa được áp dụng.

## Kiểm tra engine

Cả bốn bài test QG biên dịch với **0 lỗi, 0 Overfull** bằng `pdflatex` và `xelatex`; hai bài (Phase 1, Phase 4) cũng đạt với `lualatex`. Demo biên dịch bằng `xelatex` không còn dòng `fontspec` riêng. Phông nhúng đầy đủ.

# Đánh giá lại UI/UX sau glow-up (review 03)

Ngày: 2026-11-16. Phạm vi: `vnsolmanual.sty` v1.3 (`look=modern`) so với v1.2, theo khung audit của review 02. Mọi tuyên bố dưới đây dựa trên kết quả đo của bộ kiểm thử trong kho; điểm số là đánh giá chủ quan của người thực hiện, không phải số đo.

## 1. Kết quả đo được

| Hạng mục | Trước (v1.2) | Sau (v1.3) | Nguồn |
|---|---|---|---|
| Cặp màu chữ/nền dưới 4,5:1 (4 theme) | nhiều cặp (xem `tests/contrast-known.txt`) | 0 ở `look=modern` | `python tests/contrast.py --look modern` |
| Giá trị literal khác nhau cho bán kính, viền, đệm, tint, cỡ chữ | xem `tests/tokens-baseline.md` | đạt đích kế hoạch (`tokens.ps1 -Check`) | `tests/tokens.ps1` |
| Số trang demo (`aops_full`) | 21 | 21 | `tests/run.ps1` |
| Giây/đề (pdflatex, 2 lượt) | 2,2 - 3,4 | 2,1 - 2,3 | `tests/perf.py` |
| Test âm/dương | 31 | 36 | `tests/run-neg.ps1` |
| `look=classic` so với v1.2 | – | giống hệt từng điểm ảnh (2 cấu hình) | `tests/visual.ps1` |

## 2. Đánh giá theo khung audit

| Mục | Phát hiện ở review 02 | Trạng thái | Ghi chú |
|---|---|---|---|
| Màu và tương phản (R2-1.x) | Chữ nhạt dưới ngưỡng | Đã xử lý | Màu chữ riêng (`smAnswerText`, `smInkMuted`...), zkai đổi thành xanh lục cho "đúng" |
| Hệ token (2.2) | Giá trị gõ tay rải rác | Đã xử lý | `\smtk`, `\smsettoken`; còn ngoại lệ hình học có chú thích |
| Typography (2.1) | Không có thang, nhãn nhỏ | Xử lý một phần | Thang chữ và nhãn 8 - 9 pt xong; chưa giãn chữ nhãn hoa (T5.3), chưa đo ghép phông (T5.4) |
| Điều hướng (4.x) | Không bookmark, không mục lục | Đã xử lý | Bookmark, `\smtableofexams`, breadcrumb |
| Hình và đồ thị | Style rải rác | Đã xử lý | Style TikZ chuẩn, kích thước `\smimmini` |

## 3. Vấn đề còn lại và bài học

- **Chữ lớn hơn làm tràn trang**: đổi cỡ chữ (P5) đẩy demo từ 21 lên 24 trang vì hộp chiến lược ở trang 1 không còn vừa; trang gần như trống xuất hiện. Đã chữa ở P7 bằng `F@h1`=20 và `S@2`=5,5 pt. Nên kiểm tra mọi trang demo bằng mắt sau khi đổi cỡ chữ, không chỉ số trang.
- Lưới khoảng cách 3 pt không giữ trọn vẹn: `S@2` là 5,5 pt.
- Chưa làm: chấm "đã liên kết" từng ô ma trận (T4.4 tùy chọn), giãn chữ nhãn hoa, đo ghép phông sans.
- Số đo thời gian trên chỉ một máy và một lần chạy; chênh lệch nhỏ nằm trong nhiễu.
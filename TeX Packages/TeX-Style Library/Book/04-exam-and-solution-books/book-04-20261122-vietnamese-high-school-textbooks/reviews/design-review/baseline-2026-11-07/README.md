# Bộ chuẩn thiết kế — 07/11/2026

Bắt đầu tại [báo cáo đánh giá trang](REVIEW.md).

- [Danh mục 87 trang](PAGE-REGISTER.md): phân loại, số trang PDF/số in và mã vấn đề.
- pdf/: ba PDF chuẩn, giữ nguyên từng byte.
- source/: bản lưu nguồn cấp gốc, build log và dữ liệu liên quan; phạm vi chính xác trong manifest.json.
- evidence/: 9 bảng ảnh tổng quan toàn bộ trang và 14 ảnh lớn trọng tâm.
- manifest.json: mã băm SHA-256 của 76 tệp lưu gốc; không bao gồm các báo cáo và ảnh phát sinh sau khi chụp.
- page-inventory.csv/json: số liệu sàng lọc và phân loại trang. Chỉ số đuôi văn bản không phải tỷ lệ diện tích trắng.

Không ghi đè thư mục này khi thực hiện các bước sau. PDF mới nên được đặt trong thư mục so sánh khác. Bản chuẩn là PDF đã có tại thời điểm lưu, chưa biên dịch lại để kiểm chứng tái lập.

# ADR-019 — Nâng giới hạn số màu từ 26 lên 29

- **Trạng thái:** ĐÃ DUYỆT
- **Nguồn duyệt:** chủ dự án chọn "Thêm 3 màu (Khuyến nghị)" ngày 2026-11-27.
- **Hình thức:** chọn một trong ba phương án đã nêu kèm đánh đổi.

## Quyết định
Thêm `PTTocAccent` #1E7898 (D01, D02), `PTTocInk` #1E293B (D02:63), `PTVecSummary` #3B82B6 (D11:49). Cổng `token_audit` đổi từ ≤ 26 thành ≤ 29 (thay QG-3.3 của plan-002). Kiểm tương phản áp cho cả ba màu mới.

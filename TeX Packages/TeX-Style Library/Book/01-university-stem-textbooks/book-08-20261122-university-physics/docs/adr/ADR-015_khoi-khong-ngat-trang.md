# ADR-015 — Phase 3b: xử lý bốn khối làm mất nội dung (BUG-58, 59)

- **Trạng thái:** ĐÃ DUYỆT
- **Nguồn duyệt:** chủ dự án chọn "Làm Phase 3b" ngày 2026-11-27, trả lời câu hỏi về phương án A (plan-004 §10; phương án đã nêu trong tin nhắn kèm câu hỏi).
- **Hình thức:** duyệt cả phương án.

## Quyết định
- `\StrategyBox[2]` và `\PGThreeCol` **ngắt trang được** khi cao hơn một trang. Khi vừa một trang, bố cục giữ nguyên.
- `\SummaryRow` và `\KeyTermsBlock` là khối ngắn theo thiết kế: khi cao hơn một trang thì **dừng bằng lỗi gói nêu tên lệnh**.

## Cách hiện thực
Mỗi cột dựng thành một cột chữ dọc riêng, rồi cắt song song bằng `\vsplit`, mỗi lát cao tối đa một trang (chừa một dòng). Không dùng `paracol` 3 cột vì tuỳ chọn đổi cột ở trang chẵn sẽ đảo thứ tự 1-2-3.

## Chi tiết do tác tử chọn (chủ dự án chưa quyết riêng)
- Hộp chiến lược bị tách **lặp lại nguyên thanh tiêu đề** trên mỗi trang, không thêm chữ "tiếp theo" (đặc tả không quy định).

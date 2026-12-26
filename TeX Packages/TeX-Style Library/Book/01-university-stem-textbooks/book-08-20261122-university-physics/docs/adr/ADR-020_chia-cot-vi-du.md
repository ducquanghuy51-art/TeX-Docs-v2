# ADR-020 — Ví dụ giải mẫu dùng bộ chia hai cột riêng (BUG-60, 61)

- **Trạng thái:** ĐÃ DUYỆT
- **Nguồn duyệt:** chủ dự án chọn "Sửa ngay (Khuyến nghị)" ngày 2026-11-27.
- **Hình thức:** chọn một trong hai phương án đã nêu kèm đánh đổi.

## Bối cảnh
Với `multicols`, khi lời giải lấp vừa khít hai cột thì cả trang được xuất đi và vạch đóng rơi một mình sang trang sau; cột đầy còn có thể tràn xuống chân trang, đè lên nhãn "Continued". Lỗi có từ trước Phase 6. Thử `collectmore` và chừa thêm dòng đều không hết.

## Quyết định
`\WorkedExample` (ngoài hộp) dựng toàn bộ thân thành một cột dọc rồi cắt bằng `\vsplit`: phần còn lại vừa trang thì cân hai cột; không vừa thì xuất hai cột đầy và **phải còn chữ** cho trang sau. Hai dòng dưới cột luôn được chừa cho vạch đóng hoặc nhãn "Continued".

## Hệ quả
- Chỗ ngắt trang của ví dụ dài có thể khác bản trước.
- Trong hộp, trong cột lề, và trong `multicols` khác: một cột như trước.
- Khối không ngắt được cao hơn trang: lỗi gói rõ ràng.
- Đây là thay đổi lõi của task 3.x (ADR-014); chỉ áp cho ví dụ giải mẫu.

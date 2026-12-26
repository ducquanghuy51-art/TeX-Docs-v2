# ADR-003: Đơn vị U và khổ giấy làm việc

- **Ngày:** 2026-11-29
- **Trạng thái:** Chấp nhận; khổ in thật **chưa kiểm chứng** (WL-03)

## Bối cảnh
Trang mẫu là ảnh 1104×1444 px, không mang kích thước vật lý. Tỉ lệ ảnh và cỡ chữ nghiêng về 195×255 mm. Người dùng đã được trình bày bằng chứng này và chọn giữ 210×275 mm.

## Quyết định
- Khổ làm việc: 210×275 mm.
- `1U = \paperwidth/1104`; mọi kích thước, kể cả cỡ chữ, định nghĩa theo U.
- Toạ độ dọc neo từ mép trên (ảnh mẫu ứng với chiều cao 274,67 mm).

## Hệ quả
Đổi khổ chỉ cần đổi khổ giấy. Bố cục theo tỉ lệ giữ nguyên; kích thước in và cỡ chữ theo pt đổi theo.

# ADR-011 — Dùng git cục bộ

- **Trạng thái:** ĐÃ DUYỆT
- **Nguồn duyệt:** Chủ dự án chọn "Có, git cục bộ" ngày 2026-11-27.
- **Hình thức:** Duyệt riêng. Đây là quyết định quy trình, không phải thiết kế.

## Bối cảnh
Dự án chưa có quản lý phiên bản.

## Quyết định
git init trong thư mục dự án, không có remote; mỗi phase kết thúc bằng commit.

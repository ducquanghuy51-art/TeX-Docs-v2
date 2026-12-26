# <Tên gói / Class> (`<pkg>`)

Mô tả ngắn gọn mục đích, phong cách thiết kế và phạm vi sử dụng của gói/class.

## Quy ước đặt tên thư mục dự án
- Định dạng chuẩn: `book-XX-YYYYMMDD-<slug-viet-thuong-gach-ngang>` (không khoảng trắng, không dấu, không chữ hoa).
- Ví dụ: `book-15-20261129-linear-algebra-strang`

## Cấu trúc thư mục
- `src/`: Mã nguồn chính (`<pkg>.cls`, `<pkg>.sty`, `modules/`, `lua/`, `def/`, `assets/`).
- `docs/`: Tài liệu hướng dẫn (`user-guide.md`), API (`api-reference.md`), và `adr/`.
- `design/`: Đặc tả thiết kế (`master-spec.md`, `parts/`, `layouts/`).
- `plans/`: Kế hoạch triển khai theo mốc (`plan-001_YYYY-MM-DD_<ten>.md`).
- `reviews/`: Báo cáo kiểm toán QA (`rev-001_YYYY-MM-DD_<ten>.md`).
- `examples/`: Tài liệu mẫu (`showcase.tex`, `showcase.pdf`).
- `tests/`: Bộ kiểm thử tự động (`cases/`, `fixtures/`, `expected/`, `scripts/`).
- `build/`: Đầu ra biên dịch tạm (bị `.gitignore` bỏ qua).
- `raw/`: Tài liệu tham chiếu gốc (bị `.gitignore` bỏ qua).

## Biên dịch nhanh
```powershell
latexmk examples/showcase.tex
```
Kết quả PDF và tệp trung gian sẽ được xuất vào `build/`.

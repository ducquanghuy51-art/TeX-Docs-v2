# ADR-001: LuaLaTeX là engine chính

- **Ngày:** 2026-11-29
- **Trạng thái:** Chấp nhận (theo plan-001, quyết định D2)

## Bối cảnh
Yêu cầu ban đầu cho phép XeLaTeX hoặc LuaLaTeX. `.latexmkrc` của dự án đặt `$pdf_mode = 4` (LuaLaTeX).

## Quyết định
Phát triển và nghiệm thu bằng LuaLaTeX. XeLaTeX không nằm trong tiêu chí nghiệm thu.

## Hệ quả
Module được phép dùng Lua (đặt trong `src/lua/`). Nếu cần hỗ trợ XeLaTeX (plan-001, Q4), phải lập ADR mới thay thế ADR này.

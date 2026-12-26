# Bộ kiểm hồi quy

```powershell
python -I tools/run_all.py --gate
```

- `cases.json`: danh mục ca, phép kiểm, mã BUG liên quan, đích của cổng QG-1.
- `edge/`: ca biên. `fixtures/`: ca tái hiện một lỗi cụ thể.
- `--src <thư mục>`: kiểm một bộ 4 tệp `.sty` khác, ví dụ `archive/2026-11-23_pre-plan-003`.
- Tập đỏ hiện tại và độ bao phủ: xem nhật ký Phase 1 trong `plans/plan-004*`.
- Bộ kiểm **không** phát hiện lỗi trong hình vẽ: dùng `reviews/checklists/figures.md`.
- `tools/compare_pdfs.py CŨ MỚI`: chứng minh một lần tái cấu trúc không đổi đầu ra (so hai thư mục dựng của `run_all --out`).
- Cột `engines` trong `cases.json`: `xl` (XeLaTeX, LuaLaTeX), `all3` (thêm pdfLaTeX), `pdf` (chỉ pdfLaTeX, cho chính sách engine ADR-023).

# Quy tắc Workspace `TeX Docs`

Tài liệu này quy định nguyên tắc phối hợp ở cấp workspace gốc `TeX Docs/`. Khi làm việc sâu bên trong từng dự án con, bắt buộc tuân thủ thêm `AGENTS.md` của dự án đó:
- Trình soạn thảo: [`TeX Editor/AGENTS.md`](TeX%20Editor/AGENTS.md)
- Thư viện tính toán (đã hoàn thành v2): [`TeX Packages/TeX-Compute Library/AGENTS.md`](TeX%20Packages/TeX-Compute%20Library/AGENTS.md)
- Thư viện trình bày: [`TeX Packages/TeX-Style Library/AGENTS.md`](TeX%20Packages/TeX-Style%20Library/AGENTS.md)

> **Soạn thảo tài liệu bằng `TeX-Compute` / `TeX-Style` (tiết kiệm token cho mọi AI):**
> - Chỉ đọc [`docs/ai-guides/INDEX.md`](docs/ai-guides/INDEX.md) trước rồi mở đúng 1–2 thẻ gói cần dùng; **không** đọc mã nguồn `.dtx`/`.toml` hay `testfiles/`.
>
> **Đang xây lại `TeX-Style Library` (`tsbook` v2 — mọi agent, mọi công cụ, kể cả model nhỏ).**
> - Mọi yêu cầu kiểu *"làm tiếp plan-012"*, *"xây lại các gói style"*: đọc mục 0 của [`docs/plans/plan-012_tex-style-rebuild.md`](docs/plans/plan-012_tex-style-rebuild.md), rồi thực hiện đúng mục 0.0.
> - Đặc tả kiến trúc bất biến: [`docs/design/design-002_tex-style-library.md`](docs/design/design-002_tex-style-library.md).
> - Tiến độ từng thẻ: [`docs/plans/plan-012/status.md`](docs/plans/plan-012/status.md).
> - Không chạy biên dịch TeX/test nặng ở máy cục bộ: mọi test chạy trên GitHub Actions (plan-012, luật 5).
> - Trả lời người dùng bằng tiếng Việt ngắn gọn, trực diện.

---

## 1. Cấu trúc Git Monorepo `TeX-Docs-v2`

1. **Một Git repo duy nhất tại thư mục gốc**: Quản lý thống nhất toàn bộ `TeX Editor/`, `TeX Packages/` (`TeX-Compute Library`, `TeX-Style Library`), `scripts/`, và `docs/`.
2. **Không tạo thư mục sao lưu thủ công** (`_backup_*`) ở cấp gốc; dùng Git hoặc nhánh làm việc.
3. **Tệp lớn tham khảo (`Raw/`, `raw/`, `_backups/`)** được loại khỏi Git qua `.gitignore` để đảm bảo tương thích giới hạn dung lượng tệp của GitHub.

---

## 2. Quy tắc Single Source of Truth cho Gói LaTeX

1. **Nguồn gốc chỉnh sửa**:
   - Gói tính toán (`TeX-Compute Library`): chỉnh sửa trong `TeX Packages/TeX-Compute Library/<Pkg>/` (`package.toml`, `src/*.dtx`, `drivers/*.dtx`, sinh bằng `tools/tcgen.py` và build bằng `l3build`).
   - Gói trình bày (`TeX-Style Library`): chỉnh sửa trong `TeX Packages/TeX-Style Library/` (`core/src/`, `styles/<tên>/style.toml`, sinh bằng `tools/tsgen.py` và build bằng `l3build`).
2. **Phát hành sang `TeX Editor`**:
   - Dùng `node scripts/sync-packages.mjs` (hoặc `.\scripts\sync-packages.ps1`) để đồng bộ gói sang `~/.fasttex/packages/` (thư mục được `fasttex-daemon` ưu tiên trong `TEXINPUTS`).
   - Tránh sửa tay trực tiếp bản sao trong `TeX Editor/builtin_packages/` nếu gói đó thuộc `TeX Packages/`; cập nhật bằng `node scripts/sync-packages.mjs --sync-builtin` (test trong `scripts/style-tools.test.mjs` bắt bản lệch).

---

## 3. Tổ chức Thư mục Cấp Gốc

| Thư mục / Tệp | Mục đích |
| :--- | :--- |
| `docs/plans/` | Kế hoạch kiến trúc & tích hợp liên dự án (`plan-NNN_<ten>.md`). |
| `docs/reviews/` | Báo cáo rà soát liên dự án (`review-NNN_<ten>.md`). |
| `scripts/` | Công cụ tự động hóa cấp workspace (`sync-packages.*`, `dev.ps1`). |
| `.vscode/` | Cấu hình multi-root workspace (`tex-docs.code-workspace`) và `tasks.json`. |

---

## 4. Vận hành trên Cloud & Antigravity Mobile (Plan 011)

- Chi tiết xem tại [`docs/plans/plan-011_cloud-workflow.md`](docs/plans/plan-011_cloud-workflow.md).
- **Môi trường Cloud Linux (Antigravity Remote Agents)**: dùng `bash`, worktree tại `/tmp/w/<mã thẻ>`, không phụ thuộc đường dẫn `D:/` hay PowerShell.
- **Đọc kết quả CI**: mọi job (`fast` khi lỗi, `tools`, `perf`, và các job `full`) đều ghi báo cáo vào `origin/ci-report:reports/<nhánh>/<job>.txt`.
- **Xem PDF & ảnh render**: mở `origin/ci-report:previews/README.md` (hoặc GitHub Actions Artifacts, giữ 14 ngày).
- **Biên dịch `.tex` tùy ý trên cloud**: chạy workflow `.github/workflows/render-pdf.yml` (`workflow_dispatch`, chọn `tex_path`, `engine`, `install_library`).

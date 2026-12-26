# TeX Docs Workspace

Không gian làm việc hợp nhất quản lý chung **TeX Editor (FastTeX)** và hệ sinh thái **TeX Packages** (`TeX-Compute Library` & `TeX-Style Library`), giúp phát triển song song, đồng bộ gói nhanh và kiểm thử liên thông thuận tiện.

---

## Cấu trúc Thư mục

| Thành phần | Đường dẫn | Vai trò |
| :--- | :--- | :--- |
| **TeX Editor (FastTeX)** | [`TeX Editor/`](TeX%20Editor/README.md) | Trình soạn thảo LaTeX (Tauri + Rust `fasttex-daemon` + React UI). |
| **TeX-Compute Library** | [`TeX Packages/TeX-Compute Library/`](TeX%20Packages/TeX-Compute%20Library/AGENTS.md) | Thư viện tính toán toán học LaTeX3 (`tccore` + các gói `FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`, `SampleCompute`). |
| **TeX-Style Library** | [`TeX Packages/TeX-Style Library/`](TeX%20Packages/TeX-Style%20Library/AGENTS.md) | Thư viện trình bày sách/tài liệu `tsbook` v2 (`core/` + 15 style). |
| **Workspace Scripts** | [`scripts/`](scripts/) | Script đồng bộ gói sang `~/.fasttex/packages` và điều phối dev/test chung. |
| **Tài liệu Kiến trúc** | [`docs/plans/`](docs/plans/plan-001_workspace-architecture.md) | Kế hoạch kiến trúc & lộ trình tích hợp giữa Editor và Packages. |

---

## Bắt đầu nhanh

### 1. Mở Workspace trong VS Code / Antigravity
Mở tệp [`tex-docs.code-workspace`](.vscode/tex-docs.code-workspace) để làm việc với cả 4 thư mục (`TeX Docs (Root)`, `TeX Editor`, `TeX-Compute Library`, `TeX-Style Library`) cùng cấu hình tasks tích hợp sẵn.

### 2. Đồng bộ gói từ `TeX Packages` sang `TeX Editor`
`TeX Editor` tự động ưu tiên tìm gói trong `~/.fasttex/packages` (thông qua `TEXINPUTS`). Chạy lệnh sau tại thư mục gốc `TeX Docs`:

```powershell
# Xem trước những file sẽ được đồng bộ
node scripts/sync-packages.mjs --dry-run

# Thực hiện đồng bộ vào ~/.fasttex/packages
.\scripts\sync-packages.ps1
```

### 3. Các lệnh điều phối nhanh (`scripts/dev.ps1`)

```powershell
.\scripts\dev.ps1 status         # Kiểm tra trạng thái Git của TeX Editor & TeX-Compute Packages
.\scripts\dev.ps1 sync           # Đồng bộ gói từ TeX Packages -> ~/.fasttex/packages
.\scripts\dev.ps1 release-sync   # Chạy gate/check.py + l3build unpack + đồng bộ cả builtin_packages
.\scripts\dev.ps1 editor         # Đồng bộ gói rồi khởi chạy TeX Editor (cargo tauri dev)
.\scripts\dev.ps1 check-compute  # Chạy gate/check.py cho toàn bộ 9 gói *Compute
.\scripts\dev.ps1 test-demos     # Đồng bộ gói và biên dịch kiểm thử TeX Editor/demos (thêm -Demo <id> để lọc)
.\scripts\dev.ps1 verify-all     # Chạy kiểm tra toàn diện: Compute gates, sync, Rust tests, UI tests & build
```

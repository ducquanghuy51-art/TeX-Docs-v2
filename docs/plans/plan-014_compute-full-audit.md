# Plan 014 · Kiểm định Toàn diện & Nâng chuẩn `TeX-Compute Library`

> **Ngày:** 2026-12-26 · **Phạm vi:** 100% `TeX-Compute Library` (`core` + 9 gói toán + `SampleCompute`, **230 lệnh người dùng**, **43 lệnh vẽ**).  
> **Nguyên tắc:** Tách hoàn toàn khỏi `TeX-Style Library` (`tsbook`), biên dịch trên lớp chuẩn `article` bằng `pdflatex` trên GitHub Actions. Không chọn kịch bản dễ để pass.

## Giai đoạn A · Audit nguyên trạng (đang làm)
Mục tiêu: Giữ nguyên mã nguồn `TeX Packages/` không chỉnh sửa, xây bộ kiểm định đầy đủ + 3 theme thống nhất (`audit-academic`, `audit-blueprint`, `audit-chalkboard`) + Anti-Stub Gate + báo cáo Đỏ/Xanh trung thực + Artifact PDF/PNG **`compute-full-audit`**.

| Thẻ | Nội dung | Trạng thái |
| :--- | :--- | :--- |
| C-A1 | Hạ tầng `docs/compute-audit/audit-themes.tex`, `audit-common.tex`, `scripts/audit-compute.py`, `scripts/test_audit_compute.py`, `.github/workflows/tc-audit.yml` | đang làm |
| C-A2 | Tài liệu kiểm định `00-core-and-themes.tex`, `04-fastlinalg.tex`, `05-fastprob.tex`, `10-fastsample.tex` | chưa làm |
| C-A3 | Tài liệu kiểm định `01-fastfunc.tex`, `02-fastgeo.tex`, `03-fastgraph.tex`, `06-fastseq.tex`, `07-fastset.tex`, `08-faststat.tex`, `09-fasttrig.tex` + biên bản `docs/reviews/review-014_compute-audit-baseline.md` | chưa làm |

### 3 Theme thống nhất (phủ các semantic roles hợp lệ của `tccore-theme.dtx`)
- **`audit-academic`** — Sách giáo khoa / in ấn học thuật (nền `#FFFFFF`, chính `#0F4C81`, phụ `#B83227`, nhấn `#1B7A4E`).
- **`audit-blueprint`** — Kỹ thuật / bản vẽ hiện đại (nền `#F4F7FA`, chính `#1D4ED8`, phụ `#C2410C`, nhấn `#6D28D9`).
- **`audit-chalkboard`** — Bảng tối / trình chiếu (nền `#18222D`, chữ `#F1F5F9`, chính `#FBBF24`, phụ `#38BDF8`, nhấn `#FB7185`).

### 3 Cổng chống pass giả
1. **Độ phủ 100% lệnh:** Kiểm tự động 230/230 lệnh người dùng (7 `TC*` + 8×10 chung + 50 `Define` + 50 `Solve` + 43 `Draw`).
2. **Anti-Stub Gate:** Mỗi trong 43 lệnh vẽ chạy 3 kịch bản phức tạp khác nhau (A, B, C) trên 3 theme kèm `\tc_draw_trace:n { on }`; nếu primitive hình học không đổi → gán `HARDCODED_STUB` / `PARTIAL_STUB`.
3. **In ra PDF & đối chiếu log:** Mọi kết quả `AUDIT-CHECK` đều in vào PDF và chấm `PASS`/`EMPTY`/`MISMATCH` tự động.

## Giai đoạn B · Sửa triệt để theo kết quả A (chờ duyệt sau A)
| Thẻ | Nội dung | Trạng thái |
| :--- | :--- | :--- |
| C-B1 | Sửa lõi `tccore` (trục tọa độ `\tc_draw_axes:n`, tương phản nền tối, `mode=bw`) | chờ duyệt sau A |
| C-B2 | Viết lại draw thật & bổ sung solver: `FuncCompute` + `TrigCompute` | chờ duyệt sau A |
| C-B3 | Viết lại draw thật & bổ sung solver: `GeoCompute` + `GraphCompute` | chờ duyệt sau A |
| C-B4 | Viết lại draw thật & bổ sung solver: `SeqCompute` + `SetCompute` + `StatCompute` | chờ duyệt sau A |
| C-B5 | Nghiệm thu cuối trên cả `tc-audit.yml` và `tc-library.yml` | chờ duyệt sau A |

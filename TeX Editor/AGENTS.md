# Quy tắc tổ chức dự án TeX Editor (FastTeX)

Tài liệu này quy định nơi đặt file, quy ước đặt tên và quy trình lưu trữ tài liệu cho mọi thành viên và AI agent khi làm việc trong workspace.

---

## 1. Quy tắc tài liệu (`docs/`)

- **Đánh giá / Review**: Lưu vào `docs/reviews/` với định dạng tên `review-NNN-<ten-kebab-case>.md` (ví dụ: `review-001-project-structure.md`). Trước khi tạo file mới, kiểm tra số thứ tự lớn nhất hiện có trong `docs/reviews/` để tăng `NNN` (3 chữ số) lên 1.
- **Kế hoạch thực thi (Plan)**: Lưu vào `docs/plans/` với định dạng tên `plan-NNN-<ten-kebab-case>.md` (ví dụ: `plan-001-project-restructure.md`).
  - Nếu kế hoạch được lập từ một báo cáo đánh giá trong `docs/reviews/`, bắt buộc ghi rõ dòng `Tài liệu tham chiếu: docs/reviews/review-NNN-<ten-kebab-case>.md` ở đầu file.
  - Theo dõi tiến độ bằng checkbox `- [ ]` / `- [x]` và kèm tiêu chí kiểm chứng cho từng giai đoạn.
- **Hướng dẫn sử dụng / Vận hành**: Lưu vào `docs/guides/<ten-kebab-case>.md` (ví dụ: `docs/guides/user-guide.md`).
- **Tài liệu tham khảo kỹ thuật khác**: Lưu tại `docs/<ten-kebab-case>.md` (ví dụ: `docs/boxes.md`).

---

## 2. Bản đồ thư mục & quy tắc đặt tên file

| Loại file / Thành phần | Thư mục đích | Quy tắc đặt tên | Lưu ý bắt buộc |
| :--- | :--- | :--- | :--- |
| Cấu hình workspace | `/` (thư mục gốc) | `Cargo.toml`, `README.md`, `AGENTS.md`, `.gitignore` | **Không** để file `.tex`, `.png`, `.pdf`, `.log`, `.aux` tạm hay thư mục backup thủ công ở root. |
| Rust core crates | `crates/<crate>/src/` | `snake_case.rs` | Mỗi crate tách rõ trách nhiệm (`fasttex-daemon`, `fasttex-diagnostics`, `fasttex-synctex`, `fasttex-cli`). |
| Tauri backend | `src-tauri/src/` | `snake_case.rs` | Mọi `#[tauri::command]` phải đặt trong `src-tauri/src/commands/<domain>.rs`, không dồn vào `main.rs`. |
| React components | `ui/src/components/<group>/` | `PascalCase.tsx` | Đặt đúng nhóm chức năng: `layout/`, `editor/`, `modals/`, `panels/`, `menus/`, `ui/`. Không đặt phẳng ở `ui/src/components/`. |
| Custom React hooks | `ui/src/hooks/` | `use<Name>.ts` | Tách logic state và side-effect khỏi `App.tsx` và các component lớn. |
| TypeScript types | `ui/src/types/` | `camelCase.ts` | Chỉ chứa `type` / `interface`; không đặt mảng dữ liệu tĩnh lớn. |
| Dữ liệu tĩnh & themes | `ui/src/data/` | `camelCase.ts` | Chứa catalog, snippets, engines, themes (`DOCUMENT_CATEGORIES`). |
| Services & IPC | `ui/src/services/` | `camelCase.ts` hoặc `ipc/<module>.ts` | Chia theo domain/trách nhiệm, giữ barrel `ipc.ts` gọn nhẹ. |
| Cấu hình UI | `ui/src/config/` | `camelCase.ts` | Feature flags và hằng số cấu hình giao diện. |
| Gói LaTeX tích hợp | `builtin_packages/` | Theme: `fasttheme-<category>-<name>.sty`<br>Gói: chữ thường không gạch dưới (`fastcolors.sty`, `audino.sty`)<br>`tsbook*`, `tsstyle-*`: bản sao từ `TeX-Style Library`, không sửa ở đây | **Single Source of Truth** — không copy bản sao sang `src-tauri/` hay `crates/`. Không dùng tiền tố `test_` cho gói production. |
| Dự án mẫu | `demos/<style-id>/` | `<style-id>` dùng `kebab-case` khớp `id` trong `ui/src/data/themes.ts` | Mỗi thư mục mẫu gồm `demo.json` + `main.tex` và thư mục con nếu cần. |
| Test fixtures | `tests/sample/` | `kebab-case.tex` | Chỉ lưu file nguồn `.tex`; không commit/lưu `.aux`, `.log`, `.pdf`, `.toc`, `.fasttex/`. |

---

## 3. Nguyên tắc tránh làm lộn xộn dự án

1. Không tạo thư mục `_backup_*` trong workspace; dùng Git để lưu lịch sử hoặc khôi phục.
2. Mọi file sinh ra trong quá trình biên dịch LaTeX (`.aux`, `.log`, `.synctex.gz`, `.fmt`, `.toc`, `.fasttex/`) phải nằm trong shadow directory hoặc bị chặn bởi `.gitignore`.
3. Khi thêm component, command hoặc tài liệu mới, đặt đúng vào thư mục chức năng tương ứng ngay từ đầu thay vì để tạm ở root hoặc thư mục cha.

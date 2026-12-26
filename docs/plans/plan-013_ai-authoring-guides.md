# Plan 013 · Bộ Hướng dẫn Siêu gọn cho AI (`docs/ai-guides/`)

Mục tiêu: Cho phép AI tầm trung–thấp (`Haiku`, `Flash-Lite`, `Hydrogen`, `Helium`, `Sol`…) nắm trọn cách sử dụng và soạn thảo tài liệu bằng `TeX-Compute Library` + `TeX-Style Library` chỉ bằng **~2.000–6.000 token**, không phải đọc mã nguồn `.dtx`/`.toml`/test.

## 1. Kiến trúc 3 tầng & Ngân sách Token cứng

| Tầng | Tệp | Ngân sách cứng | Khi nào đọc? |
| :--- | :--- | :---: | :--- |
| **Tầng 0** | `docs/ai-guides/INDEX.md` | ≤ 700 token | **Luôn đọc đầu tiên.** Cây quyết định chọn gói, preamble mẫu, quy tắc `lualatex`, link sang Tầng 1–3. |
| **Tầng 1** | `docs/ai-guides/tex-style-core.md` | ≤ 2.200 token | Khi tài liệu dùng `tsbook` (8 class options, 15 style tóm tắt, 55 lệnh/môi trường `\Book...`, bẫy hay gặp). |
| **Tầng 1** | `docs/ai-guides/tex-compute-core.md` | ≤ 1.200 token | Khi tài liệu có tính toán/vẽ hình (quy luật tên lệnh `<Prefix>Define/Solve/Draw/Get/Print/Val`, bảng 9 gói `fast*`, cầu nối `tsbook`). |
| **Tầng 2** | `docs/ai-guides/compute/<pkg>.md` (9 tệp) | ≤ 900 token/tệp | **Chỉ đọc đúng gói cần dùng** (`fastfunc`, `fastgeo`, `fastgraph`, `fastlinalg`, `fastprob`, `fastseq`, `fastset`, `faststat`, `fasttrig`). |
| **Tầng 2** | `docs/ai-guides/style-catalog.md` | ≤ 1.500 token | Chỉ mở khi cần chọn/đổi giữa 15 style, 9 font preset, hoặc token màu. |
| **Tầng 3** | `docs/ai-guides/recipes/*.tex` (5 tệp) | ≤ 600 token/tệp | Copy-paste nguyên khung chạy ngay cho 5 kịch bản phổ biến. |

## 2. Chống sai lệch (Zero-Drift)
- Script `scripts/gen-ai-guides.py` đọc trực tiếp TOML nguồn chân lý:
  - `TeX Packages/TeX-Compute Library/keys.toml` + `*/package.toml`
  - `TeX Packages/TeX-Style Library/{components,keys,fonts,tokens}.toml` + `styles/*/style.toml`
- Chỉ cập nhật nội dung giữa cặp thẻ `<!-- AUTO:BEGIN -->` và `<!-- AUTO:END -->`; phần ví dụ MWE và "Bẫy hay gặp" viết tay được giữ nguyên.
- `python3 scripts/gen-ai-guides.py --check` kiểm tra 3 cổng: (1) không lệch TOML, (2) không vượt ngân sách token cứng, (3) mọi liên kết nội bộ tồn tại.

## 3. Lộ trình thực thi

| Thẻ | Nội dung | Trạng thái |
| :--- | :--- | :--- |
| G1 | Viết `scripts/gen-ai-guides.py` + `scripts/test_gen_ai_guides.py` | xong (4/4 test OK) |
| G2 | Sinh & tinh chỉnh `INDEX.md`, `tex-style-core.md`, `tex-compute-core.md`, `style-catalog.md` | xong (đạt ngân sách token) |
| G3 | Sinh & bổ sung MWE/bẫy cho 9 thẻ gói `compute/fast*.md` | xong (386–772 tok/tệp) |
| G4 | Tạo 5 khuôn mẫu `recipes/*.tex` & cập nhật dẫn đường `AGENTS.md` | xong (123–278 tok/tệp) |
| G5 | Kiểm chứng `--check` + unit test trên GitHub Actions (`ai-guides.yml`) | xong |

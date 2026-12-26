# Review 013 · Biên bản Rà soát Tích hợp & Trực quan Toàn diện (`TeX-Compute` + `TeX-Style`)

- **Ngày thực hiện:** 2026-12-26
- **Workflow CI:** `.github/workflows/gallery.yml` · Run [`51923529324`](https://github.com/ducquanghuy51-art/TeX-Docs-v2/actions/runs/51923529324) (nhánh `feat/visual-audit-gallery`)
- **Artifact PDF + PNG:** `tex-docs-visual-gallery` (lưu 14 ngày trên GitHub Actions)
- **Phương pháp:** Build sạch bằng `node scripts/sync-packages.mjs --build`, biên dịch 2 lượt `lualatex` qua `node scripts/ts-compile.mjs`, render toàn bộ trang sang PNG 120 DPI và **kiểm tra trực tiếp bằng mắt** từng trang.

---

## 1. Kết quả biên dịch (18 / 18 PASS)

| Nhóm | Tài liệu | Trạng thái | Số trang |
| :--- | :--- | :---: | :---: |
| **Tích hợp 9 gói Compute** | `compute-in-tsbook (color)` | PASS | 9 |
| | `compute-in-tsbook (gray)` | PASS | 9 |
| | `compute-in-tsbook (dark)` | PASS | 9 |
| **15 Style Showcase** | `calculus-classic`, `calculus-modern`, `cornell`, `math-coursebook`, `olympiad-contest`, `olympiad-topic`, `plain` | PASS | 2 / style |
| | `further-pure`, `highschool-vn`, `math-lower-secondary`, `math-topics`, `physics-diploma`, `physics-university`, `pure-mathematics`, `solution-manual` | PASS | 1 / style |

### Lỗi đã phát hiện và sửa ngay trong đợt rà soát
1. **`tscore-headings.dtx` (dòng 66):** `\@@_record_toc:nnn` ghi trực tiếp `title = "#3"` vào `\directlua`, làm vỡ biên dịch khi tiêu đề `\BookPart`/`\BookChapter`/`\BookSection`/`\BookSubsection` chứa lệnh fragile (như `\texttt{...}` hoặc công thức toán). **Đã sửa** bằng `\luaescapestring{\unexpanded{#3}}`.
2. **`docs/ai-guides/compute/fastprob.md` & `docs/gallery/compute-in-tsbook.tex`:** Sửa tên trường `Urn` từ `probability` → `prob` khớp `ProbCompute/package.toml` và đồng bộ MWE của cả 9 thẻ `compute/fast*.md`.

---

## 2. Kết quả kiểm tra trực quan từng gói `TeX-Compute` (xem trực tiếp 9 trang PNG)

| Trang | Gói | Kết quả `Print` (toán học) | Kết quả `Draw` (trực quan) | Đánh giá & Vấn đề phát hiện |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `fastfunc` | `roots`, `extrema` **trả về rỗng** với `expr={(x-1)^2-4}` | Parabol mở lên mượt, đúng hình dạng, có lưới | **Cần sửa (P1):** Kiểm tra parser đa thức với biểu thức có ngoặc `(x-1)^2-4`; hình vẽ nên bổ sung trục $Ox, Oy$ & nhãn số. |
| 2 | `fastgeo` | `area = 6`, `perimeter = 12` (chính xác) | Tam giác vuông $ABC$ tỷ lệ 3:4:5 sắc nét | **Tốt.** |
| 3 | `fastgraph` | `num-v = 3`, `num-e = 2` (chính xác) | 3 đỉnh $A, B, C$ và 2 cạnh | **Cần sửa (P1):** Nền hộp đỉnh tô đen đặc trùng chữ đen (mất tương phản); chưa hiển thị trọng số cạnh `2`, `3`. |
| 4 | `fastlinalg` | `solution` in **`2111`** (lỗi định dạng danh sách) | 2 đường thẳng + điểm `(2,1)` | **Lỗi nghiêm trọng (P0):** (1) `LPPrint{from=glp1.solution}` in dính `2111`; (2) điểm `(2,1)` nằm **lệch hoàn toàn khỏi giao điểm** hai đường thẳng! |
| 5 | `fastprob` | `prob = 3/28` (chính xác) | Thanh tỷ lệ $A / \bar{A}$ trong $\Omega$ rõ đẹp | **Tốt.** |
| 6 | `fastseq` | $u_5 = 9, S_5 = 25$ (chính xác) | 5 cột + đường nối tăng tuyến tính đẹp | **Cần sửa nhẹ (P2):** Nhãn `a_1`, `a_5` bị in ký tự gạch dưới thô thay vì `$a_1$`, `$a_5$`. |
| 7 | `fastset` | — | Biểu đồ Venn $U, A, B$ giao nhau rõ đẹp | **Tốt** (tùy chọn P2: hiển thị số phần tử từng vùng). |
| 8 | `faststat` | `mean = 3`, `variance = 2` (chính xác) | 5 chấm thẳng hàng | **Cần cải thiện (P2):** Quá tối giản (thiếu trục số và nhãn giá trị). |
| 9 | `fasttrig` | `amplitude = 2`, `period = 1256637/200000` | Sóng sin mượt, có lưới và nhãn $A$ | **Cần cải thiện (P2):** Chu kỳ nên in `2\pi` hoặc số thập phân gọn thay vì phân số `1256637/200000`; thiếu trục tọa độ. |

---

## 3. Kết quả kiểm tra trực quan `TeX-Style` (`dark` & `cornell`)

1. **Lỗi P0 — Chế độ `color=dark` chưa tô nền tối (`compute/dark/page-1.png`):**
   - `tsbook` đã đổi màu chữ tiêu đề `accent.primary` sang màu sáng (`#60A5FA`), **nhưng nền trang (`\pagecolor`) vẫn màu trắng và chữ thân bài vẫn màu đen**, làm tiêu đề xanh nhạt bị chìm trên nền trắng.
   - **Nguyên nhân:** `tscore-tokens.dtx` / `tscore-page.dtx` chưa áp `\pagecolor` theo token `surface.canvas` và `\color` mặc định theo `ink.primary` khi `color=dark`.
2. **Điểm cần trau chuốt trên `cornell` (`styles/cornell/page-1.png`):**
   - Tổng thể đẹp, chữ tiếng Việt rõ nét, không vỡ font.
   - **P2 — Đệm dưới khung:** Dòng cuối trong `BookFormula`, `BookFeature`, `BookFlashcard` chạm nhẹ viền dưới khung → cần tăng đệm dưới trong `tsframe.lua`.
   - **P2 — Mục lục `\BookContents`:** Hiện chữ `Mục lục` nhưng chưa in dòng mục lục con sau 2 lượt biên dịch → cần kiểm tra việc đọc lại `tsstate.lua` ở lượt 2.

---

## 4. Thứ tự ưu tiên sửa đề xuất (nếu muốn hoàn hảo 100%)

1. **P0 (Bắt buộc sửa ngay):**
   - Sửa `fastlinalg`: lỗi in `solution` (`2111`) và lỗi lệch tọa độ giao điểm `(2,1)` so với 2 đường thẳng trong `LPDrawSystem`.
   - Sửa `tsbook` chế độ `color=dark`: áp `\pagecolor` (`surface.canvas`) + `\color` (`ink.primary`) toàn trang.
2. **P1 (Nên sửa sớm):**
   - Sửa `fastgraph`: đổi màu nền đỉnh (trắng/nhạt viền đậm, hoặc chữ trắng trên nền tối) để đọc rõ nhãn `A, B, C`.
   - Sửa `fastfunc`: hỗ trợ giải `roots`/`extrema` cho biểu thức có ngoặc `(x-1)^2-4` (hoặc ghi rõ trong `fastfunc.md` phải khai triển `x^2 - 2*x - 3`).
3. **P2 (Nâng cao thẩm mỹ):**
   - Sửa nhãn `$a_1$`, `$a_5$` trong `fastseq`; tăng đệm dưới khung trong `tsframe.lua`; kiểm tra `\BookContents` đọc `tsstate.lua`.

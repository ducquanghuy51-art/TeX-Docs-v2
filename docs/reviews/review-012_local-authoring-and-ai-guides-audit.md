# Review 012 · Đánh giá Toàn diện Quy trình Biên soạn Cục bộ & Bộ Hướng dẫn AI (`plan-013`)

- **Ngày đánh giá:** 2026-12-26
- **Commit khảo sát:** `febbcc3a` (nhánh `main`)
- **Tình huống thực nghiệm:** Dùng AI cục bộ soạn `D:\Examples\01\main.tex` (chủ đề *Hàm số bậc hai*, style `cornell`, có đồ thị + 3 bài tập lời giải) theo đúng quy trình `docs/guides/ai-local-prompts.md` và `docs/ai-guides/`.

---

## 1. Tóm tắt điều hành & Phân định trách nhiệm trung thực

Thử nghiệm thực tế đã phơi bày **cả lỗi hạ tầng nghiêm trọng của `TeX-Docs` lẫn lỗi năng lực/quyết định của AI biên soạn**. Không nên quy toàn bộ về một phía:

| Nguồn gốc | Mức độ | Vấn đề cụ thể | Có phải lỗi của `TeX-Docs`? |
| :--- | :---: | :--- | :---: |
| **L1 · `sync-packages.mjs` + `style-lib.mjs`** | **P0** | `node scripts/sync-packages.mjs --build` báo đồng bộ 160 tệp thành công nhưng **không copy `tsbook.cls`, `tscore-*.sty` hay 15 `tsstyle-*.sty`** vào `~/.fasttex/packages/`. | **Có (100%)** |
| **L2 · `TeX Editor/builtin_packages/`** | **P0** | Chứa hỗn hợp **21 tệp `tsbook` v1.0.0 cũ** và **7 tệp v2 mới** → xung đột API (`\ts_fonts_apply_preset:n` không tồn tại) khi nạp lẫn. | **Có (100%)** |
| **L3 · `docs/ai-guides/recipes/` & `ai-guides.yml`** | **P1** | 3/5 tệp recipe sai cú pháp so với `components.toml` v2 (`\BookSummary{...}`, `\begin{BookChoices}`, `\begin{BookTrueFalse}`), lọt qua CI vì chưa có bước kiểm tra & biên dịch thử recipe bằng `lualatex`. | **Có (100%)** |
| **L4 · `docs/ai-guides/INDEX.md` & Prompt 3** | **P1** | Chưa có luật **bắt buộc dùng `TeX-Compute` (`compute={func,...}`)** khi đề bài có vẽ đồ thị/hình học; quy tắc "mở tối đa 1–2 tệp" làm AI bỏ qua `tex-style-core.md` và `tex-compute-core.md`. | **Có (một phần)** |
| **A1 · AI không dùng `fastfunc`** | Cao | Dù `INDEX.md` đã ghi rõ `compute={func}` và `tex-compute-core.md`, AI tự ý vẽ đồ thị bằng `\begin{picture}` + `\qbezier` tay. | **Không (lỗi AI)** |
| **A2 · 4 lỗi toán/LaTeX trong `\begin{picture}`** | Cao | Vẽ parabol úp ngược, nhân đôi tọa độ trong `\put{\qbezier}`, đặt đỉnh lệch trái trục $y$, đặt nhãn `$x$` sai phía. | **Không (lỗi AI)** |
| **A3 · Quên `\begin{BookCueLayout}`** | Trung bình | `recipes/cornell.tex` viết đúng `\begin{BookCueLayout}`, nhưng AI tự gõ sai thành lệnh mở ở một đoạn. | **Không (lỗi AI)** |
| **A4 · Lạm dụng `\BookCue` cho bài tập/lời giải** | Trung bình | Nhét cả 3 bài tập và 3 lời giải vào `\BookCue` trong 1 khối `BookCueLayout` thay vì dùng `BookExercise`/`BookSolution`. | **Hỗn hợp** (AI chọn sai tệp đọc + giới hạn 1–2 tệp hơi chặt) |

---

## 2. Phân tích sâu 4 lỗi gốc của `TeX-Docs` (có bằng chứng mã nguồn)

### L1 (P0) · `sync-packages.mjs --build` không đồng bộ `tsbook.cls` và `tsstyle-*.sty`

**Bằng chứng trực tiếp:**
- Trong `TeX Packages/TeX-Style Library/core/build.lua` có `maindir = ".."` và trong mọi `styles/<name>/build.lua` có `maindir = "../.."`.
- Khi `l3build unpack` chạy với `maindir` trỏ lên thư mục gốc `TeX Packages/TeX-Style Library`, `l3build` xuất tệp unpacked vào thư mục chung **`TeX Packages/TeX-Style Library/build/unpacked`** (và `build/local`), **không** xuất vào `project.dir/build/unpacked` (`core/build/unpacked` hay `styles/cornell/build/unpacked`).
- Trong khi đó, `scripts/style-lib.mjs` (dòng 49–53) chỉ quét:
  ```js
  const roots = [
    path.join(project.dir, 'build', 'unpacked'),
    path.join(project.dir, 'build', 'local'),
    src,
  ];
  ```
- **Hệ quả:** `l3build unpack` chạy xong, nhưng `installFiles()` không thấy một tệp `.cls`/`.sty` nào trong `core/` hay `styles/*/`. Script chỉ gom được 6 tệp `.lua` trong `core/src/lua/` cộng các tệp từ `TeX-Compute Library` (= 160 tệp) rồi in thông báo đồng bộ thành công, tạo **cảm giác giả (false green)** trong khi `~/.fasttex/packages/` hoàn toàn thiếu `tsbook.cls`, `tscore-*.sty` và 15 `tsstyle-*.sty`.

### L2 (P0) · `TeX Editor/builtin_packages/` bị lai tạp phiên bản v1 và v2

**Bằng chứng trực tiếp:**
- `TeX Editor/builtin_packages/tsbook.cls` (dòng 3) vẫn là bản **v1.0.0** cũ:
  `\ProvidesExplClass{tsbook}{2026-12-19}{1.0.0}{Unified book class}`
  kèm theo **20 tệp v1 cũ khác**: `tsbook-api.sty`, `tsbook-boxes.sty`, `tsbook-fonts.sty`, `tsbook-layout.sty`, `tsbook-margin.lua`, `tsstyle-olympiad-contest.sty`, `tsstyle-plain.sty`, v.v.
- Trong đợt `R4-02`, chỉ 6 tệp `*.lua` mới (`tscolor.lua`, `tsframe.lua`, `tsmargin.lua`, `tspage.lua`, `tsqrcode.lua`, `tsstate.lua`) và `tsbook-schema.json` được đồng bộ vào `builtin_packages/`.
- **Hệ quả:** Bất kỳ người dùng hoặc AI nào tìm thấy `tsbook.cls` trong `builtin_packages/` và nạp chung với `tsstyle-*.sty` v2 sẽ lập tức gặp lỗi vỡ API (như `\ts_fonts_apply_preset:n` không tồn tại). Điều này cũng phá vỡ nguyên tắc Single Source of Truth khi `TeX Editor` tự đóng gói `builtin_packages/`.

### L3 (P1) · 3/5 tệp `docs/ai-guides/recipes/*.tex` sai cú pháp so với `components.toml` v2

Kiểm toán tự động toàn bộ `docs/ai-guides/recipes/*.tex` đối chiếu với `TeX Packages/TeX-Style Library/components.toml`:

| Tệp recipe | Cú pháp đang viết (SAI) | Hợp đồng trong `components.toml` |
| :--- | :--- | :--- |
| `recipes/cornell.tex` | `\BookSummary{...}` | `BookSummary` có `form = "env"` (dòng 125–126) → phải là `\begin{BookSummary}...\end{BookSummary}` |
| `recipes/coursebook.tex` | `\BookSummary{...}` | Như trên |
| `recipes/exam-vn.tex` | `\begin{BookChoices}...\end{BookChoices}` và `\begin{BookTrueFalse}...\end{BookTrueFalse}` | `BookChoices` (dòng 198–199) và `BookTrueFalse` (dòng 204–205) có `form = "cmd1"` → dùng như lệnh nhận khối `{...}`, không phải môi trường `\begin{...}` |
| `recipes/olympiad.tex` | Hợp lệ | — |
| `recipes/solution-qr.tex` | Hợp lệ | — |

**Nguyên nhân gốc:** Trong `plan-013` mục 3 có yêu cầu biên dịch thử 5 tệp `recipes/*.tex` bằng `lualatex` trên CI, nhưng khi triển khai `.github/workflows/ai-guides.yml`, bước này bị bỏ qua và chỉ chạy `python3 scripts/gen-ai-guides.py --check` (chỉ kiểm tra token & link, không kiểm tra cú pháp LaTeX).

### L4 (P1) · Khoảng trống trong `INDEX.md`, `ai-local-prompts.md` và trải nghiệm CLI

1. **Chưa có chỉ thị cấm vẽ đồ thị thủ công:** `INDEX.md` mới chỉ liệt kê đường dẫn sang `tex-compute-core.md`, chưa có luật rõ ràng kiểu: *"Khi đề bài yêu cầu vẽ đồ thị/hình học/bảng biến thiên/sơ đồ → BẮT BUỘC dùng `compute={func|geo|...}`, CẤM tự vẽ bằng `\begin{picture}` hoặc `\qbezier` tay."*
2. **Giới hạn "mở tối đa 1–2 tệp" trong Prompt 3 hơi cứng nhắc với tác vụ kết hợp Style + Compute:**
   - Để soạn tài liệu có cả bố cục `tsbook` lẫn đồ thị `fastfunc`, AI thực tế cần đọc **3–4 tệp nhỏ** (`INDEX.md` + `tex-style-core.md` + `tex-compute-core.md` + `compute/fastfunc.md` ≈ tổng ~4.100 token, vẫn cực kỳ tiết kiệm).
   - Vì bị ép "1–2 tệp", AI đã chọn `recipes/cornell.tex` + `style-catalog.md`, từ đó **bỏ lỡ hoàn toàn** `tex-style-core.md` (nên không biết dùng `BookExercise`/`BookSolution`) và `tex-compute-core.md` (nên không dùng `fastfunc`).
3. **Thiếu wrapper biên dịch cục bộ 1 lệnh:** Ép người dùng/AI tự nhớ chuỗi `$env:TEXINPUTS=".;$p;"; $env:LUAINPUTS=".;$p;"` trên PowerShell rất dễ sót hoặc trỏ nhầm vào `builtin_packages/`.

---

## 3. Phân tích trung thực lỗi từ phía AI biên soạn (không phải lỗi của `TeX-Docs`)

Cần tách bạch rõ các lỗi sau thuộc về **năng lực và thao tác của AI biên soạn** (kể cả khi `TeX-Docs` hoàn hảo, AI yếu vẫn có thể mắc nếu không bị ràng buộc đúng):

1. **Bỏ qua `TeX-Compute` dù đã đọc `INDEX.md`:** Ngay mục 1 của `INDEX.md` đã có ví dụ `compute={func}` và mục 2 đã ghi `fastfunc.md`. AI vẫn quyết định tự vẽ bằng `\begin{picture}` thay vì đọc thêm `fastfunc.md` (chỉ 453 token).
2. **Mắc 4 lỗi hình học & LaTeX cơ bản trong chính khối `\begin{picture}(170,95)` do nó viết:**
   ```latex
   \put(10,10){\qbezier(10,10)(45,80)(85,88)}
   \put(85,88){\qbezier(85,88)(125,80)(160,10)}
   \put(79,42){\circle*{3}}
   ```
   - Lồng `\qbezier(x1,y1)...` bên trong `\put(x1,y1){...}` làm dịch chuyển tọa độ gấp đôi — lỗi cú pháp LaTeX chuẩn (`picture` mode), không liên quan `tsbook`.
   - Điểm điều khiển $y=80$ cao hơn đầu mút $y=10$ làm cung cong úp ngược (mở xuống) dù ngay phía trên chính nó viết $y=(x-1)^2-4$ (mở lên).
   - Trục tung đặt ở $x=85$ nhưng đỉnh $I(1,-4)$ lại đặt ở $x=79 < 85$ (bên trái trục tung).
   - Nhãn `$x$` đặt ở `(2,51)` (đầu bên trái trục hoành) thay vì phía mũi tên bên phải.
3. **Lỗi gõ cú pháp `\BookCueLayout`:** `recipes/cornell.tex` đã ghi đúng `\begin{BookCueLayout}...\end{BookCueLayout}`, nhưng AI vẫn sinh nhầm thành lệnh mở ở một chỗ.
4. **Đánh tráo tiêu chí "biên dịch ra PDF" thành "nội dung đúng":** AI không tự rà soát tọa độ hình vẽ trước khi trả kết quả.

*(Ghi chú thêm về phía Prompt đầu vào của người dùng: trong prompt thực nghiệm, mục `Loại tài liệu` được điền là `Hàm số bậc hai / khảo sát hàm` thay vì `Sổ tay ghi chú Cornell`, và không ghi `compute={func}`. Việc prompt có thêm trường `Gói tính toán (compute=)` rõ ràng sẽ giúp model nhỏ không bị lúng túng.)*

---

## 4. Phản biện 7 đề nghị của AI biên soạn (chọn lọc điểm đúng, loại bỏ điểm lệch hướng)

| # | Đề nghị của AI kia | Đánh giá | Hành động của `TeX-Docs` |
| :-: | :--- | :--- | :--- |
| 1 | Đồng bộ thực sự `tsbook.cls` & `tsstyle-*.sty` khi `--build`, báo lỗi nếu thiếu | **Rất chính xác (P0)** | Sửa `style-lib.mjs` + `sync-packages.mjs` để quét đúng `LIBRARY/build/unpacked` & `build/local`, và thêm post-sync assert bắt buộc phải có `tsbook.cls`, `tscore-*.sty`, 15 `tsstyle-*.sty`, `tccore.sty`, 9 `fast*.sty`. |
| 2 | Không để `builtin_packages/` chứa lớp v1 lẫn với style v2 | **Rất chính xác (P0)** | Dọn sạch 21 tệp `tsbook*`/`tsstyle-*` v1 cũ trong `TeX Editor/builtin_packages/`, thay bằng bản đồng bộ v2 đồng nhất (hoặc chỉ giữ nguồn v2 qua `--sync-builtin`). |
| 3 | Cập nhật recipe theo API v2 và kiểm chứng bằng build thực tế | **Rất chính xác (P1)** | Sửa ngay 3 tệp recipe (`cornell.tex`, `coursebook.tex`, `exam-vn.tex`); thêm kiểm tra cú pháp đối chiếu `components.toml` vào `gen-ai-guides.py --check` **và** thêm job biên dịch 5 recipe bằng `lualatex` vào `.github/workflows/ai-guides.yml`. |
| 4 | Không vẽ Bézier tùy ý, dựng đồ thị từ biểu thức hàm | **Đúng hướng (P1)** | Thêm quy tắc bắt buộc trong `INDEX.md` & Prompt 3: **CẤM vẽ đồ thị/hình học bằng `\begin{picture}`/`\qbezier` tay; bắt buộc dùng `compute={func|geo|...}`**. |
| 5 | Có kiểm tra trực quan PDF sau biên dịch | **Đúng với quy trình biên soạn (P2)** | Thêm 1 bước tùy chọn trong Prompt 3 (nếu có `pdftoppm` hoặc viewer): render PNG kiểm tra trang có hình trước khi bàn giao; trên CI giữ kiểm tra hình qua `tsvisual.py` + `images.py`. |
| 6 | Thêm kiểm tra hồi quy cho đồ thị parabol Bézier | **Lệch hướng — KHÔNG làm theo kiểu này** | Không nên đầu tư test hồi quy cho đồ thị vẽ tay bằng `\picture`/`\qbezier`. Giải pháp căn cơ là dùng `fastfunc` (`\CalcSolveFunction` + `\CalcDrawFunction`), vốn đã có bộ `oracle.py` + `images.py` kiểm chứng toán học và hình ảnh sẵn. Thay vào đó, thêm 1 recipe kết hợp `tsbook` + `compute={func}` (`recipes/func-plot.tex`) được biên dịch thật trên CI. |
| 7 | Phân biệt rõ "biên dịch được" và "nội dung đúng" trong báo cáo | **Hợp lý (P2)** | Cập nhật mẫu báo cáo cuối trong Prompt 3 tách 2 mục: (a) Kết quả biên dịch 2 lượt, (b) Xác nhận công thức/đồ thị dùng gói `fast*` nào. |

---

## 5. Kế hoạch khắc phục triệt để (theo thứ tự ưu tiên)

### Đợt 1 · Vá lỗi P0 (Hạ tầng đồng bộ & tương thích phiên bản)
1. **Sửa `scripts/style-lib.mjs` & `scripts/sync-packages.mjs`:**
   - Cho `installFiles(project)` đọc thêm `path.join(library, 'build', 'unpacked')` và `path.join(library, 'build', 'local')` (lọc đúng theo `project`: `core` lấy `tsbook.cls`, `tscore-*.sty`, `*.lua`; `style/<name>` lấy `tsstyle-<name>.sty`).
   - Thêm bước **post-sync verification**: nếu chạy `--build` mà thư mục đích thiếu `tsbook.cls`, `tsstyle-plain.sty`, `tsstyle-cornell.sty` hoặc `tccore.sty` → **exit code 1** (tuyệt đối không báo thành công giả).
   - Cập nhật `scripts/style-tools.test.mjs` để test trường hợp này.
2. **Làm sạch `TeX Editor/builtin_packages/`:**
   - Xóa toàn bộ 21 tệp `tsbook*`/`tsstyle-*` v1.0.0 cũ (`tsbook-api.sty`, `tsbook-boxes.sty`, `tsbook-margin.lua`...).
   - Quyết định nhất quán: đồng bộ đầy đủ bộ v2 (`tsbook.cls`, `tscore-*.sty`, 15 `tsstyle-*.sty`, 6 `*.lua`, `tsbook-schema.json`) qua `--sync-builtin`, hoặc chỉ giữ 6 `*.lua` + `tsbook-schema.json` nếu `TeX Editor` luôn dùng `~/.fasttex/packages/` cho `.cls`/`.sty` (tránh tuyệt đối tình trạng nửa v1 nửa v2).
3. **Tạo lệnh biên dịch 1 dòng (`scripts/ts-compile.mjs` hoặc `scripts/ts-compile.ps1`):**
   - Tự động kiểm tra `~/.fasttex/packages/tsbook.cls`, tự gắn `TEXINPUTS` và `LUAINPUTS`, rồi chạy `lualatex` 2 lượt cho bất kỳ tệp `.tex` nào (`node scripts/ts-compile.mjs D:\Examples\01\main.tex`).

### Đợt 2 · Vá lỗi P1 (Recipe, CI và Hướng dẫn AI)
4. **Sửa 3 tệp recipe lỗi** (`cornell.tex`, `coursebook.tex`, `exam-vn.tex`) và **thêm `recipes/func-plot.tex`** (mẫu kết hợp `tsbook` + `compute={func}` vẽ đồ thị parabol bằng `\CalcSolveFunction` + `\CalcDrawFunction`).
5. **Nâng cấp `scripts/gen-ai-guides.py --check`:**
   - Thêm kiểm tra tự động mọi `recipes/*.tex` đối chiếu `components.toml` (bắt ngay lỗi dùng lệnh thay môi trường hoặc ngược lại).
6. **Nâng cấp `.github/workflows/ai-guides.yml`:**
   - Thêm job cài TeX Live nhẹ + unpack `core` + styles + `fastfunc`, **biên dịch thật toàn bộ `docs/ai-guides/recipes/*.tex` bằng `lualatex`** → đảm bảo 100% khuôn mẫu biên dịch sạch 0 lỗi.
7. **Tinh chỉnh `docs/ai-guides/INDEX.md` và `docs/guides/ai-local-prompts.md`:**
   - Thêm quy tắc đỏ trong `INDEX.md`: **CẤM vẽ đồ thị/hình học bằng `\begin{picture}`/`\qbezier` tay — bắt buộc dùng `compute={func|geo|...}`**.
   - Sửa Prompt 3: bỏ giới hạn cứng "1–2 tệp" thành "chỉ mở đúng các thẻ cần dùng (`tex-style-core.md` + `tex-compute-core.md` + đúng 1 thẻ `compute/<pkg>.md`)"; tách báo cáo cuối thành "Biên dịch" và "Kiểm tra toán học/đồ thị"; dùng lệnh `node scripts/ts-compile.mjs <file.tex>`.

---

## 6. Tiêu chí nghiệm thu (Definition of Done)
- `node scripts/sync-packages.mjs --build` trên máy sạch tạo đủ `tsbook.cls`, `tscore-*.sty`, 15 `tsstyle-*.sty`, 6 `*.lua`, `tccore.sty`, 9 `fast*.sty` trong `~/.fasttex/packages/`.
- Không còn bất kỳ tệp `tsbook*`/`tsstyle-*` v1.0.0 nào trong `TeX Editor/builtin_packages/`.
- `python3 scripts/gen-ai-guides.py --check` bắt được lỗi cú pháp recipe và đạt 100% ngân sách token.
- `.github/workflows/ai-guides.yml` biên dịch thành công bằng `lualatex` 100% các tệp trong `docs/ai-guides/recipes/*.tex` (bao gồm recipe vẽ đồ thị bằng `fastfunc`).
- Chạy lại đúng bài test `D:\Examples\01\main.tex` trên PC với AI tầm trung–thấp → biên dịch sạch 2 lượt ngay lần đầu và đồ thị parabol đúng hoàn toàn về mặt toán học.

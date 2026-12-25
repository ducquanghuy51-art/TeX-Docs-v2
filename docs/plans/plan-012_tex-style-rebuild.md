# Plan 012: Xây lại `TeX-Style Library` (`tsbook` v2) từ đầu

> **Ngày:** 2026-12-25 · **Kho mục tiêu:** `ducquanghuy51-art/TeX-Docs-v2` (nhánh làm việc: `style-rebuild`).
> **Nguồn tiến độ duy nhất:** [`plan-012/status.md`](plan-012/status.md).
> **Đặc tả kiến trúc bất biến:** [`docs/design/design-002_tex-style-library.md`](../design/design-002_tex-style-library.md). Mọi mã luật (`G1`, `A3`, `K3`, `F5`...) trong kế hoạch này tham chiếu trực tiếp Design 002.
> **Bộ 4 Phụ lục Kỹ thuật (cùng thư mục `plan-012/`):**
> - [Phụ lục A · Lược đồ `*.toml` & Khuôn Tệp Copy-Paste](plan-012/A-schemas-and-templates.md)
> - [Phụ lục B · Đặc tả Từng Hàm Hạt nhân `tscore` & 6 Động cơ Lua](plan-012/B-core-and-lua-spec.md)
> - [Phụ lục C · Đặc tả Công cụ `tools/` & CI Siêu Tốc 90 Giây](plan-012/C-tools-and-ci-spec.md)
> - [Phụ lục D · Hồ sơ `style.toml` của 15 Style & 20 Bẫy `expl3`/LuaTeX](plan-012/D-styles-catalog.md)

Kế hoạch này được thiết kế để **bất kỳ agent model nhỏ nào (`Haiku`, `Hydrogen`, `Flash`)** cũng thực thi mượt mà từ thẻ đầu tiên đến thẻ cuối cùng với chất lượng đầu ra ngang ngửa các model lớn nhất (`Opus`, `Neon`, `Carbon`, `Pro`), dựa trên bốn cơ chế khóa cứng:
1. **0 quyết định bỏ ngỏ:** Toàn bộ lược đồ `.toml`, tên tệp phông `.otf`, mã màu hex đã kiểm định WCAG 2.2, chữ ký hàm `expl3`/Lua và toán tử vector PDF đã được viết sẵn 100% trong Design 002 và Phụ lục A–D.
2. **Ngữ cảnh vi mô:** Mỗi thẻ chỉ cần đọc tối đa 3–4 mục tài liệu ngắn và chỉ tạo/sửa đúng các tệp ghi ở dòng `Ra:`.
3. **15/15 Style thuần khai báo dữ liệu:** Không một style nào phải viết mã macro TeX tay; thợ làm thẻ Style chỉ soạn `style.toml` (theo đúng thông số Phụ lục D) và `showcase.tex` (dùng lệnh `\Book...`), rồi chạy `python3 tools/tsgen.py`.
4. **Cổng máy kiểm hai tầng bất khả xâm phạm:** `tscheck.py fast` bắt lỗi tĩnh dưới 1,5 giây ngay tại máy trước mỗi commit; CI GitHub Actions kiểm động toàn diện trong ~90 giây qua tag chọn lọc `[only ...]`.

---

## 0. Luật Làm Việc Bắt Buộc Cho Mọi Agent

### 0.0 Thủ tục Mở Đầu Mỗi Phiên (Không hỏi lại người dùng)

Khi người dùng nhắn *"làm tiếp plan-012"* (hoặc *"tự động làm hết giai đoạn R..."*):
1. Đọc toàn bộ mục 0 này và [`plan-012/status.md`](plan-012/status.md). Luôn giao tiếp với người dùng bằng **tiếng Việt ngắn gọn, rõ ràng, đi thẳng vào kết quả**.
2. Chạy `git fetch origin` và `git status --short`. Nếu cây làm việc có thay đổi dở không thuộc thẻ đang `đang làm`: dừng và báo người dùng, không tự xóa.
3. Chọn thẻ trong `status.md`:
   - Có thẻ `đang làm` → tiếp tục thẻ đó từ bước kế tiếp dựa theo `git log -n 5` và báo cáo `origin/ci-report`.
   - Không có → lấy thẻ `chưa làm` đầu tiên mà mọi thẻ trong cột *Phụ thuộc* đều đã `xong`.
   - Nếu người dùng yêu cầu chạy song song (hoặc tự động chạy cả đợt R0/R1/R3): có thể gộp/chạy song song các thẻ độc lập không đụng chung tệp (tối đa 4 thợ cùng lúc).
4. Cập nhật `status.md` sang `đang làm`, commit `status: <mã thẻ> đang làm [only none]`.
5. Thực hiện đúng các bước `Làm:` của thẻ, tuân thủ **12 Luật Thép của Thợ** (mục 0.1).
6. Khi đạt đủ điều kiện `Xong khi:` (CI xanh cho đúng `HEAD` sha): cập nhật `status.md` sang `xong` kèm mã sha 8 ký tự, commit `status: <mã thẻ> xong (<sha>) [only none]`, push và báo cáo ngắn gọn kèm gợi ý thẻ tiếp theo.

### 0.1 Mười Hai Luật Thép Của Thợ

1. **Đọc đúng, đủ:** Đọc hết nội dung thẻ + các mục ghi ở `Đọc:` + bảng 20 bẫy ở Phụ lục D Phần II (khi viết `.dtx`/`.lua`). Không đọc lan man toàn repo làm loãng ngữ cảnh.
2. **Phạm vi tệp tuyệt đối:** Chỉ tạo hoặc sửa các tệp liệt kê ở `Ra:`. Cần chạm tệp khác → dừng và báo điều phối.
3. **Chép khuôn Phụ lục A:** Mọi tệp `.dtx`, `.lua`, `.lvt`, `style.toml`, `showcase.tex` bắt đầu bằng cách chép nguyên khuôn ở Phụ lục A.
4. **Cấm sáng tác tên:** Mọi tên lệnh, khóa, token, hàm tầng 3, hàm Lua, tên tệp phông `.otf` và mã màu hex lấy chính xác từ Design 002 và Phụ lục A, B, D.
5. **Cấm chạy test nặng ở máy cục bộ:**
   - **ĐƯỢC CHẠY ở máy:** `python3 tools/tsgen.py ...`, `python3 tools/tscheck.py fast`, `node --test scripts/style-tools.test.mjs` (trừ bài cần TeX nếu máy không cài), `git`, `gh`.
   - **CẤM CHẠY ở máy:** `l3build`, `lualatex`, `tscheck.py full`, `tsbench.py`, `tsvisual.py`, `python3 -m unittest` có gọi TeX. Mọi biên dịch TeX và unittest công cụ đều chạy trên GitHub Actions!
6. **Cổng trước commit:** `python3 tools/tscheck.py fast` PHẢI báo `0 lỗi — ĐẠT` trước mọi lệnh `git commit` (từ thẻ `R0-05` trở đi).
7. **Commit nhỏ, kèm tag CI nhanh:** Trong lúc phát triển từng mô-đun hoặc từng style, luôn gắn tag `[only <mục-tiêu>]` (ví dụ `[only core]` hoặc `[only calculus-modern]`) để vòng lặp CI hoàn tất trong **~1,5–2 phút** thay vì chờ full matrix. Khi cần sinh `.tlg` hoặc `figures.md5`, gắn `[only none] [bless luatex <mục-tiêu> all]` hoặc `[only none] [bless images <style1>,<style2>]`.
8. **Kiểm tra `.tlg` trước khi nhận:** Khi lấy `.tlg` từ `origin/ci-report:bless/style-rebuild/<mục-tiêu>/`, bắt buộc chạy `grep -E '^!|Warning'` — phải **0 dòng lỗi, 0 cảnh báo** mới được lưu vào `testfiles/`.
9. **Giới hạn 3 vòng sửa CI:** Cùng một lỗi CI sửa quá 3 lần chưa xanh → dừng, đổi trạng thái sang `kẹt`, ghi rõ 20 dòng lỗi và 3 cách đã thử để điều phối xử lý.
10. **Cấm hạ chuẩn cổng:** Không xóa test, không tắt luật trong `tscheck.py`, không sửa nới ngưỡng WCAG `4,5:1` hay ngưỡng `Overfull 0,5 pt`.
11. **An toàn Git & GitHub:** Không bao giờ push thẳng lên `main`, không `push --force`, không xóa nhánh/tag từ xa hay mở Pull Request vào `main` khi chưa hỏi và được người dùng đồng ý. Đường dẫn có dấu cách luôn bọc trong ngoặc kép `"TeX Packages/..."`.
12. **Không đụng thư viện Compute:** `TeX Packages/TeX-Compute Library/` đã hoàn chỉnh và xanh 100%; chỉ đọc để đối chiếu cầu nối `tccore`, tuyệt đối không sửa tệp nào trong đó.

---

## 1. Bản Đồ Tổng Thể & Đồ Thị Song Song Hóa

```mermaid
flowchart LR
    R0["Đợt R0 · Dọn nền & Công cụ<br/>7 thẻ (R0-01 .. R0-07)<br/>*.toml · tsgen · tscheck · CI 90s"]
    R1L["Đợt R1-A · 6 Động cơ Lua<br/>6 thẻ SONG SONG (R1-01 .. R1-06)<br/>color · state · frame · page · margin · qr"]
    R1C["Đợt R1-B · Hạt nhân tscore + plain<br/>10 thẻ (R1-07 .. R1-16)<br/>13 mô-đun .dtx + style plain xanh G1–G8"]
    R2["Đợt R2 · 3 Cực Thí điểm<br/>4 thẻ (R2-01 .. R2-04)<br/>calculus-modern · olympiad-contest · cornell"]
    R3["Đợt R3 · 11 Style Xuất bản<br/>11 thẻ SONG SONG 100% (Mức H)<br/>Mỗi style = style.toml + showcase.tex"]
    R4["Đợt R4 · Tốc độ Ánh sáng & Chuyển giao<br/>4 thẻ (R4-01 .. R4-04)<br/>tsbook.fmt · live ≤50ms · Editor · Full CI"]

    R0 --> R1L --> R1C --> R2 --> R3 --> R4
```

| Đợt | Số thẻ | Tỉ lệ thẻ mức `H` (model nhỏ) | Khả năng chạy song song |
| :--- | :---: | :---: | :--- |
| **R0 · Nền móng & Công cụ** | 7 | 5 `H` / 2 `M` | `R0-01 → R0-02 → R0-03`; sau đó `R0-04, R0-05, R0-06` song song; chốt `R0-07` |
| **R1 · Động cơ Lua & Hạt nhân `tscore`** | 16 | 13 `H` / 3 `M` | `R1-01..R1-06` (6 mô-đun Lua) song song; `R1-08..R1-10` song song; `R1-11..R1-15` theo lớp |
| **R2 · Ba Style Thí điểm & Khóa Khuôn** | 4 | 4 `H` / 0 `M` | `R2-01`, `R2-02`, `R2-03` chạy **song song 3 luồng**; chốt `R2-04` |
| **R3 · Mười Một Style Xuất bản** | 11 | **11 `H` / 0 `M` (100% `H`)** | **Song song 100% cả 11 style** (mỗi thẻ độc lập trong `styles/<tên>/`) |
| **R4 · Gia tốc `.fmt`, Editor & Về đích** | 4 | 4 `H` / 0 `M` | Tuần tự khóa sổ và chạy Full Matrix 60/60 + PDF/UA-2 + Perf |
| **Tổng cộng** | **42 thẻ** | **37 thẻ `H` (88%) · 5 thẻ `M` (12%)** | *(Cả 5 thẻ `M` đều đã có đặc tả từng hàm ở Phụ lục B & C)* |

---

## 2. Chi Tiết Từng Thẻ Thi Công

---

### ĐỢT R0 · Chuẩn bị Nền móng, Lược đồ Gốc & Bộ Công cụ (`R0-01` → `R0-07`)

#### `R0-01` · Gắn mốc tham chiếu `style-v1-ref` và mở nhánh `style-rebuild`
- **Mức:** `H` · **Phụ thuộc:** `—` · **Nhánh:** `style-rebuild`
- **Đọc:** Mục 0 kế hoạch này.
- **Ra:** Tag `style-v1-ref` trên GitHub và nhánh mới `style-rebuild`.
- **Làm:**
  1. Trên `TeX-Docs-v2` (tại `main`), gắn tag `git tag style-v1-ref` và push `git push origin style-v1-ref` để lưu trữ bản `Library/` thế hệ 1 làm tư liệu đọc đối chiếu.
  2. Tạo nhánh làm việc chính: `git switch -c style-rebuild main` và push `git push -u origin style-rebuild`.
- **Xong khi:** `git ls-remote --tags origin style-v1-ref` có tag và nhánh `origin/style-rebuild` tồn tại.
- **Không được:** Xóa bất kỳ tệp nào trên `main`.

#### `R0-02` · Dọn sạch `Library/` cũ và đặt 4 Lược đồ Dữ liệu Gốc
- **Mức:** `H` · **Phụ thuộc:** `R0-01` · **Nhánh:** `style-rebuild`
- **Đọc:** Design 002 §5, §6, §7; Phụ lục A (`A1`, `A2`, `A3`, `A4`).
- **Ra:** Cây khung sạch `TeX Packages/TeX-Style Packages/Library/` gồm `AGENTS.md`, `README.md`, `LICENSE` (LPPL 1.3c giữ từ tag), `VERSION` (`2.0.0 2026-12-25`), `fonts.toml`, `tokens.toml`, `keys.toml` (đủ 8 tùy chọn lớp + toàn bộ khóa), `components.toml` (đủ 48 mục lệnh/env đóng kín), `build-common.lua`, `bench/baseline.json` (`{}`).
- **Làm:**
  1. `git rm -rf "TeX Packages/TeX-Style Packages/Library" "TeX Packages/TeX-Style Packages/Test"` (nếu còn `Test/`).
  2. Tạo đúng các tệp gốc của `Library/` theo chính xác nội dung Phụ lục A1–A4.
  3. Kiểm tra tĩnh bằng `python3 -c "import tomllib, pathlib; [tomllib.loads(p.read_text()) for p in pathlib.Path('TeX Packages/TeX-Style Packages/Library').glob('*.toml')]"` đảm bảo 4 tệp `.toml` đúng cú pháp 100%.
- **Xong khi:** 4 tệp `.toml` nạp `tomllib` thành công, đủ 9 preset phông, 34 token gốc, 15 cặp kiểm WCAG và 48 mục `components.toml`.
- **Không được:** Giữ lại bất kỳ tệp `.sty`, `.pdf`, `.png` cũ nào trong `Library/`.

#### `R0-03` · Công cụ chạy TeX cô lập `tools/tsrun.py`
- **Mức:** `H` · **Phụ thuộc:** `R0-02` · **Nhánh:** `style-rebuild`
- **Đọc:** Phụ lục C (`C1`); tham khảo `TeX Packages/TeX-Compute Library/tools/texrun.py`.
- **Ra:** `Library/tools/tsrun.py`, `Library/tools/tests/test_tsrun.py`.
- **Làm:** Cài đặt `LIBRARY`, `COMPUTE_LIB`, `discover_styles()`, `tex_env()`, `compile_lualatex()` và bộ đọc cảnh báo/Overfull từ `.log` theo đúng `C1`.
- **Xong khi:** Cú pháp Python sạch (`python3 -m py_compile`), commit & push lên `style-rebuild`.

#### `R0-04` · Máy sinh mã & Kiểm định WCAG tĩnh `tools/tsgen.py`
- **Mức:** `M` · **Phụ thuộc:** `R0-03` · **Nhánh:** `style-rebuild`
- **Đọc:** Design 002 §6, §7.1, §11.3, §12; Phụ lục A (`A1–A5`); Phụ lục B (`B7`); Phụ lục C (`C2`).
- **Ra:** `Library/tools/tsgen.py`, `Library/tools/templates/*`, `Library/tools/tests/test_tsgen.py`, cùng các tệp hạt nhân sinh lần đầu (`core/package.toml`, `core/build.lua`, `core/src/{tsbook,tscore-msg,tscore-tokens,tscore-api}.dtx`, `core/testfiles/contract-*.lvt`, `core/bench/{load,live-block}.tex`, `tsbook-schema.json`).
- **Làm:**
  1. Cài đặt bộ toán học màu sRGB ↔ OKLab ↔ CMYK & WCAG 2.2 trong Python khớp 100% công thức Design 002 §7.1.
  2. Sinh 4 tệp `.dtx` hạt nhân, test hợp đồng, `tsbook-schema.json` và trình biên dịch `style.toml` → `tsstyle-<tên>.dtx` + `conformance.tex` + `contract-{load,modes}-01.lvt`.
  3. Hỗ trợ cờ `--check` so khớp từng byte trong RAM.
- **Kiểm:** `python3 tools/tsgen.py && python3 tools/tsgen.py --check` thoát mã `0`.
- **Xong khi:** Sinh sạch toàn bộ tệp `SINH` của `core/` và `--check` báo 0 khác biệt.

#### `R0-05` · Bộ máy kiểm 100 mã luật `tools/tscheck.py`
- **Mức:** `M` · **Phụ thuộc:** `R0-04` · **Nhánh:** `style-rebuild`
- **Đọc:** Design 002 §18 (bảng 100 mã luật); Phụ lục C (`C3`).
- **Ra:** `Library/tools/tscheck.py`, `Library/tools/tests/test_tscheck.py`.
- **Làm:**
  1. Cài đặt chế độ `fast` (< 1,5 giây, không gọi TeX): gọi `tsgen.py --check`, kiểm cây thư mục `S1..S8`, cấm gói ngoại lai `A3`, cấm `\ExplSyntaxOff` `A5`, kiểm độ dài dòng/hàm/tệp `S5`, kiểm không trùng tên phẳng với `TeX-Compute Library` `S4`, kiểm WCAG 4 chế độ `K3..K5`, kiểm `.tlg` sạch `T10`.
  2. Cài đặt chế độ `full` (`unit`, `matrix`, `ua2`, `compute`, `visual`, `install`).
- **Kiểm:** `python3 tools/tscheck.py fast` báo `0 lỗi — ĐẠT`.
- **Xong khi:** `tscheck.py fast` chạy dưới 1,5 giây và đạt trên cây hiện tại.

#### `R0-06` · Bộ kiểm ảnh thị giác `tsvisual.py` & Đo tốc độ vật lý `tsbench.py`
- **Mức:** `H` · **Phụ thuộc:** `R0-03` · **Nhánh:** `style-rebuild`
- **Đọc:** Design 002 §1 (`G2–G4`, `G8`), §15 (`T7`, `T9`); Phụ lục C (`C4`); tham khảo `TeX-Compute Library/tools/{images,bench}.py`.
- **Ra:** `Library/tools/tsvisual.py`, `Library/tools/tsbench.py`, `Library/tools/tests/test_tsvisual_bench.py`.
- **Làm:** Cài đặt `tsvisual.py` (PPM/PNG 72 DPI, kiểm trang trống `>= 0.2%`, kiểm nhạy theme probe `>= 1.0%`, hỗ trợ tập nhiều MD5 cho TL latest + 2025) và `tsbench.py` (đo `load.tex`, `book-100p.tex`, `live-block.tex`, cả chế độ thường và `tsbook.fmt`).
- **Xong khi:** `tscheck.py fast` đạt.

#### `R0-07` · Workflow CI Siêu Tốc `.github/workflows/ts-library.yml`
- **Mức:** `H` · **Phụ thuộc:** `R0-05`, `R0-06` · **Nhánh:** `style-rebuild`
- **Đọc:** Phụ lục C (`C5`); tham khảo `.github/workflows/tc-library.yml` và `.github/scripts/{bless,report}.sh`.
- **Ra:** `.github/workflows/ts-library.yml`, cập nhật `.github/scripts/ts-bless.sh` (tách riêng để không ảnh hưởng `tc-library.yml`).
- **Làm:**
  1. Thiết lập các job `fast`, `tools` (chạy `unittest` của `tools/tests/`), `bless`, `perf`, và `full` (ma trận mục tiêu × TeX Live `latest`/`2025`, cài đúng danh sách gói phông TeX Live đã khóa ở Phụ lục A1 + `poppler-utils` cho `pdftoppm`).
  2. Hỗ trợ đầy đủ `[only ...]`, `[unit-only]`, `[rest-only]`, `[bless luatex ...]` và `[bless images ...]`, đẩy báo cáo & ảnh preview vào nhánh `ci-report`.
- **Xong khi:** Push lên `style-rebuild`, cả hai job `fast` và `tools` trên GitHub Actions đều **`success`**.

---

### ĐỢT R1 · Sáu Động cơ Vật lý Lua, Hạt nhân `tscore` & Style `plain` (`R1-01` → `R1-16`)

*(6 thẻ `R1-01` đến `R1-06` chỉ viết tệp `.lua` độc lập trong `core/src/lua/`, có thể giao 4–6 thợ chạy song song!)*

#### `R1-01` · Động cơ không gian màu `core/src/lua/tscolor.lua`
- **Mức:** `H` · **Phụ thuộc:** `R0-07` · **Đọc:** Design 002 §7.1; Phụ lục A (`A6`), B (`B1`), D (Phần II #15, #16).
- **Ra:** `core/src/lua/tscolor.lua`.
- **Làm:** Cài đặt `parse_hex`, `rel_luminance`, `contrast_ratio`, `srgb_to_oklab`, `oklab_to_srgb`, `project` cho 4 chế độ (`screen+color`, `print+color` với `0 0 0 1 k` cho mực đen chính, `gray`, `dark`).
- **Xong khi:** `tscheck.py fast` đạt (test `.lvt` chạy ở `R1-07` ngay khi có `tsbook.cls`).

#### `R1-02` · Kho trạng thái hội tụ 2 lượt `core/src/lua/tsstate.lua`
- **Mức:** `H` · **Phụ thuộc:** `R0-07` · **Đọc:** Design 002 §9.3; Phụ lục A (`A6`), B (`B2`).
- **Ra:** `core/src/lua/tsstate.lua`.
- **Làm:** Cài đặt `load`, `save` (kèm digest kiểm hội tụ), `record_toc`, `record_term`, `record_exam_score`, `push_deferred`, `pop_deferred` trong RAM.
- **Xong khi:** `tscheck.py fast` đạt.

#### `R1-03` · Động cơ khung vector PDF & ngắt trang `core/src/lua/tsframe.lua`
- **Mức:** `M` · **Phụ thuộc:** `R0-07` · **Đọc:** Design 002 §8; Phụ lục A (`A6`), B (`B3`), D (Phần II #11, #15, #16, #19).
- **Ra:** `core/src/lua/tsframe.lua`.
- **Làm:** Cài đặt 2 thuộc tính `ts_frame_outer` / `ts_frame_inner`, quét `pre_output_filter` xác định `single | first | middle | last`, sinh luồng vector PDF Bézier ($\kappa = 0.55228475$) cho đủ 6 nguyên mẫu khung + 6 icon vector + vòng tròn trắc nghiệm + `/Artifact BMC ... EMC` + chế độ `set_trace(true)`.
- **Xong khi:** `tscheck.py fast` đạt.

#### `R1-04` · Động cơ PDF Form XObject cấp trang `core/src/lua/tspage.lua`
- **Mức:** `H` · **Phụ thuộc:** `R0-07` · **Đọc:** Design 002 §8 (`F5`), §9.1; Phụ lục A (`A6`), B (`B4`), D (Phần II #14).
- **Ra:** `core/src/lua/tspage.lua`.
- **Làm:** Cài đặt `get_xobject` (gộp an toàn vào `/XObject` của `pdf.getpageresources()`), `shipout_background` (nền `dark`, `edge-bar`, `chapter-tabs`, `top-band`, `margin-divider`, `frame-border`, `crop-marks`), và `write_grid_box` (`ruled` / `dots`).
- **Xong khi:** `tscheck.py fast` đạt.

#### `R1-05` · Bộ giải chống va chạm ghi chú lề 1 lượt `core/src/lua/tsmargin.lua`
- **Mức:** `H` · **Phụ thuộc:** `R0-07` · **Đọc:** Design 002 §9.2; Phụ lục A (`A6`), B (`B5`).
- **Ra:** `core/src/lua/tsmargin.lua`.
- **Làm:** Cài đặt `enqueue`, `solve_1d` (quét xuôi + quét ngược nâng đáy + hàng đợi tràn trang `spillover`) và đặt hộp vào lề ngoài chẵn/lẻ trong `pre_output_filter`.
- **Xong khi:** `tscheck.py fast` đạt.

#### `R1-06` · Bộ sinh mã QR vector PDF thuần Lua `core/src/lua/tsqrcode.lua`
- **Mức:** `H` · **Phụ thuộc:** `R0-07` · **Đọc:** Design 002 §9 (`L7`); Phụ lục A (`A6`), B (`B6`).
- **Ra:** `core/src/lua/tsqrcode.lua`.
- **Làm:** Cài đặt mã hóa QR Byte mode mức M (Version 1..6) trên $\mathrm{GF}(2^8)$ (`0x11D`), chọn mask tối ưu và gộp ô ngang thành một `pdf_literal` duy nhất.
- **Xong khi:** `tscheck.py fast` đạt.

#### `R1-07` · Khung tối thiểu của `core/` + `plain` & Kiểm chứng 6 Động cơ Lua trên CI
- **Mức:** `H` · **Phụ thuộc:** `R1-01..R1-06` · **Đọc:** Phụ lục A (`A5`, `A7`), B (`B1–B7`), D (`D0`).
- **Ra:** Stub tối thiểu của các tệp `core/src/tscore-*.dtx` viết tay, `styles/plain/style.toml`, các tệp sinh từ `tsgen.py`, và 4 bài test `core/testfiles/{lua-color-01,lua-state-01,qr-01,msg-01}.lvt` (+ `.tlg` qua `[bless luatex core ...]`).
- **Làm:**
  1. Tạo `styles/plain/style.toml` theo đúng `D0` và tạo vỏ rỗng hợp lệ cho các mô-đun `tscore-*.dtx` để `tsbook.cls` nạp trọn vẹn từ đầu tới cuối.
  2. Chạy `python3 tools/tsgen.py` và viết 4 test `.lvt` kiểm trực tiếp `tscolor`, `tsstate`, `tsqrcode` và `tscore-msg`.
  3. Push với `[only none] [bless luatex core lua-color-01 lua-state-01 qr-01 msg-01]`, kiểm tra `.tlg` sạch 0 `!` / 0 `Warning`, lưu `.tlg` và push `[only core] [unit-only]`.
- **Xong khi:** Job `full (core, unit)` xanh trên CI.

#### `R1-08` · Mô-đun `tscore-lang.dtx` & `tscore-fonts.dtx`
- **Mức:** `H` · **Phụ thuộc:** `R1-07` · **Đọc:** Phụ lục A (`A1`, `A5`), B (`B8`), D (Phần II #1–#9).
- **Ra:** `core/src/tscore-lang.dtx`, `core/src/tscore-fonts.dtx`, `core/testfiles/lang-fonts-01.lvt` (+ `.tlg`).
- **Làm:** Cài đặt đầy đủ từ điển nhãn song ngữ `vi`/`en` và nạp 9 `font_preset` + phông viết tay theo tên tệp `.otf` trực tiếp + `microtype` giãn chữ nhẹ. Bless và kiểm chứng trên CI.
- **Xong khi:** `full (core, unit)` xanh, nạp thử cả 9 preset phông trên TeX Live CI 0 cảnh báo thiếu phông.

#### `R1-09` · Mô-đun `tscore-layout.dtx` & `tscore-page.dtx`
- **Mức:** `H` · **Phụ thuộc:** `R1-08` · **Đọc:** Design 002 §9.1; Phụ lục B (`B9`), D (Phần II #10–#14).
- **Ra:** `core/src/tscore-layout.dtx`, `core/src/tscore-page.dtx`, `core/testfiles/{layout-page-01,page-chrome-01}.lvt` (+ `.tlg`).
- **Làm:** Cài đặt 4 khổ giấy, `mode=print` (`bleed` + `crop-marks`), 3 kiến trúc mặt trang (`classic-wide`, `asymmetric-margin`, `cornell-split`), 5 khuôn đầu trang & 3 khuôn chân trang nối `tspage.lua`, tự tắt chrome ở trang trắng.
- **Xong khi:** `full (core, unit)` xanh.

#### `R1-10` · Mô-đun `tscore-frame.dtx` & Kiểm định Ngắt trang / Lồng hộp
- **Mức:** `H` · **Phụ thuộc:** `R1-09` · **Đọc:** Design 002 §8; Phụ lục B (`B10`).
- **Ra:** `core/src/tscore-frame.dtx`, `core/testfiles/{frame-archetypes-01,frame-break-01,frame-nest-01}.lvt` (+ `.tlg`).
- **Làm:** Kết nối `tscore-frame.dtx` với `tsframe.lua`, kiểm thử đủ 6 nguyên mẫu khung, hộp dài cắt qua 3 trang (`first` → `middle` → `last`), hộp lồng 2 cấp, và 6 icon vector.
- **Xong khi:** `full (core, unit)` xanh, trace log khớp chính xác các mảnh khung.

#### `R1-11` · Mô-đun `tscore-headings.dtx` (Đại số `l3coffins`)
- **Mức:** `M` · **Phụ thuộc:** `R1-10` · **Đọc:** Design 002 §9.1 (`L1`); Phụ lục B (`B11`), D (Phần II #10, #12).
- **Ra:** `core/src/tscore-headings.dtx`, `core/testfiles/headings-01.lvt` (+ `.tlg`).
- **Làm:** Cài đặt 2 khuôn `BookPart` (`full-page`, `top-banner`), 6 khuôn `BookChapter`, 5 khuôn `BookSection`, 3 khuôn `BookSubsection` hoàn toàn bằng `l3coffins`, xoay `chapter_cycle`, ghi mục lục vào `tsstate.lua`.
- **Xong khi:** `full (core, unit)` xanh, 0 `Overfull \hbox` ngay cả với tiêu đề dài 3 dòng.

#### `R1-12` · Mô-đun `tscore-blocks.dtx` (9 Thành phần Lý thuyết & Phương pháp)
- **Mức:** `H` · **Phụ thuộc:** `R1-10` · **Đọc:** Design 002 §6.3; Phụ lục B (`B12`).
- **Ra:** `core/src/tscore-blocks.dtx`, `core/testfiles/blocks-01.lvt` (+ `.tlg`).
- **Làm:** Cài đặt `BookObjectives`/`BookItem`, `BookConcept`, `BookTheorem`, `BookProof` (QED tự động), `BookFormula`, `BookNote`, `BookFeature`, `BookSummary`, `BookStrategy`.
- **Xong khi:** `full (core, unit)` xanh.

#### `R1-13` · Mô-đun `tscore-exercises.dtx` (Bài tập, Trắc nghiệm, Đề thi & 5 Chế độ Lời giải)
- **Mức:** `M` · **Phụ thuộc:** `R1-12` · **Đọc:** Design 002 §6.3 (`U5–U8`), §9.3; Phụ lục B (`B13`).
- **Ra:** `core/src/tscore-exercises.dtx`, `core/testfiles/{exercises-01,exam-score-01}.lvt` (+ `.tlg`).
- **Làm:** Cài đặt `BookExample`, `BookSolution`, `BookStep` (3 kiểu), `BookHint`, `BookExercise`, `BookProblem`, `BookQuestion`, `BookSubquestion`, `BookChoices` (tự chia 4/2/1 cột), `BookTrueFalse`, `BookShortAnswer`, `BookEssay`, `BookExam`, `BookExamPart`, `BookMarkScheme`, `BookScore`, `BookAnswer`, `BookPrintHints`, `BookPrintSolutions`, `BookPrintAnswers`, `BookAnswerSheet`.
- **Xong khi:** `full (core, unit)` xanh cho cả 5 chế độ `solutions` và kiểm cộng điểm tự động.

#### `R1-14` · Mô-đun `tscore-margin.dtx`, `tscore-floats.dtx` & `tscore-nav.dtx`
- **Mức:** `H` · **Phụ thuộc:** `R1-11`, `R1-13` · **Đọc:** Design 002 §6.3, §9.2; Phụ lục B (`B14`).
- **Ra:** `core/src/{tscore-margin,tscore-floats,tscore-nav}.dtx`, `core/testfiles/{margin-01,floats-nav-01}.lvt` (+ `.tlg`).
- **Làm:** Cài đặt ghi chú/hình lề nối `tsmargin.lua`, bố cục Cornell (`BookCueLayout`, `BookCue`, `BookFlashcard`, `BookWriteSpace`), `BookFigure` (bắt buộc `alt`), `BookTable`, `BookBeside` (`l3coffins`), `BookLink` (QR), bìa, trang đầu, mục lục, thuật ngữ và chỉ mục từ `tsstate.lua`.
- **Xong khi:** `full (core, unit)` xanh.

#### `R1-15` · Mô-đun `tscore-a11y.dtx` (PDF/UA-2) & `tscore-compute.dtx` (Cầu nối `tccore`)
- **Mức:** `H` · **Phụ thuộc:** `R1-14` · **Đọc:** Design 002 §10, §14; Phụ lục B (`B15`), D (Phần II #10–#12).
- **Ra:** `core/src/{tscore-a11y,tscore-compute}.dtx`, `core/testfiles/{a11y-ua2-01,compute-bridge-01}.lvt` (+ `.tlg`).
- **Làm:** Cài đặt gắn thẻ cấu trúc PDF/UA-2 tương thích `\DocumentMetadata`, XMP/Bookmarks Unicode, và cầu nối tự động sinh theme `tsbook-active` sang `tccore` + nạp lười 9 gói `fast*` + truyền chiều rộng hộp xuống `layout.figure`.
- **Xong khi:** `full (core, unit)` xanh, bài thử PDF/UA-2 và bài thử nhúng `fastlinalg` + `fastfunc` + `fastgeo` đạt 0 cảnh báo.

#### `R1-16` · Chốt Hạt nhân `core/` & Style Tham chiếu `plain` Đạt Trọn G1–G8
- **Mức:** `H` · **Phụ thuộc:** `R1-15` · **Đọc:** Phụ lục A (`A8`), D (`D0`).
- **Ra:** `core/{README.md, CHANGELOG.md, bench/book-100p.tex}`, `styles/plain/{examples/showcase.tex, README.md, CHANGELOG.md, testfiles/*.tlg, testfiles/figures.md5}`.
- **Làm:**
  1. Bless toàn bộ `contract-*.lvt` của `core/` và `styles/plain/`, cùng `[bless images plain]`.
  2. Viết `core/bench/book-100p.tex` (100 trang, 300 hộp, 100 công thức, 40 hình/bảng) và `styles/plain/examples/showcase.tex`.
  3. Chạy CI `[only core,plain]` (gồm `unit`, `matrix` 4 chế độ, `ua2`, `compute`, `visual`, `install` và job `perf`).
- **Xong khi:** Mọi job của `core` và `plain` xanh 100% trên cả TeX Live `latest` và `2025`; `G2 ≤ 0,25 s`, `G3 ≤ 1,50 s` ghi vào `CHANGELOG.md`.

---

### ĐỢT R2 · Ba Cực Thí Điểm Khắt Khe Nhất & Khóa Chặt Khuôn (`R2-01` → `R2-04`)

*(Ba thẻ `R2-01`, `R2-02`, `R2-03` thử thách cả 3 kiến trúc mặt trang khác nhau — có thể chạy song song 3 thợ!)*

#### `R2-01` · Style Thí điểm 1: `S-calculus-modern` (Lề bất đối xứng + Thanh tràn mép + Number-Tab)
- **Mức:** `H` · **Phụ thuộc:** `R1-16` · **Đọc:** Phụ lục A (`A8`), Phụ lục D (`D2`).
- **Ra:** `styles/calculus-modern/{style.toml, examples/showcase.tex, README.md, CHANGELOG.md}` + các tệp `tsgen.py` sinh + `.tlg` + `figures.md5`.
- **Làm:**
  1. Tạo `style.toml` theo đúng thông số `D2` và viết `showcase.tex` nguyên bản (*Tích phân xác định, Simpson & PTVP cấp 1* với `compute={func, linalg}`).
  2. Chạy `python3 tools/tsgen.py`, `python3 tools/tscheck.py fast`.
  3. Bless `.tlg` và `figures.md5`, rồi chạy `[only calculus-modern]` kiểm đủ `unit + matrix (4 chế độ) + ua2 + compute + visual + install`.
- **Xong khi:** Toàn bộ cổng CI của `calculus-modern` xanh trên TeX Live `latest` & `2025`.

#### `R2-02` · Style Thí điểm 2: `S-olympiad-contest` (Gom Gợi ý & Lời giải Liên kết Hai Chiều)
- **Mức:** `H` · **Phụ thuộc:** `R1-16` · **Đọc:** Phụ lục A (`A8`), Phụ lục D (`D10`).
- **Ra:** `styles/olympiad-contest/{style.toml, examples/showcase.tex, README.md, CHANGELOG.md}` + tệp sinh + `.tlg` + `figures.md5`.
- **Làm:** Tạo `style.toml` theo đúng `D10`, viết `showcase.tex` tuyển tập đề thi 4 bài toán có tách phần `\BookPrintHints` và `\BookPrintSolutions` liên kết hai chiều (`compute={graph, set}`), chạy `tsgen.py`, bless và qua toàn bộ cổng CI `[only olympiad-contest]`.
- **Xong khi:** Toàn bộ cổng CI của `olympiad-contest` xanh trên TeX Live `latest` & `2025`.

#### `R2-03` · Style Thí điểm 3: `S-cornell` (Bố cục 2 Vùng Cornell + Lưới Chấm XObject + PDF/UA-2)
- **Mức:** `H` · **Phụ thuộc:** `R1-16` · **Đọc:** Phụ lục A (`A8`), Phụ lục D (`D14`).
- **Ra:** `styles/cornell/{style.toml, examples/showcase.tex, README.md, CHANGELOG.md}` + tệp sinh + `.tlg` + `figures.md5`.
- **Làm:** Tạo `style.toml` theo đúng `D14`, viết `showcase.tex` sổ tay Lôgic – Karnaugh – Lượng giác dùng đầy đủ `BookCueLayout`, `\BookCue`, `\BookFlashcard`, `\BookWriteSpace` (`compute={set, trig}`), bless và xác minh **0 lỗi `tagpdf`** dưới PDF/UA-2 (khắc phục triệt để điểm nghẽn lịch sử của `review-011`!).
- **Xong khi:** Toàn bộ cổng CI của `cornell` xanh trên TeX Live `latest` & `2025`.

#### `R2-04` · Đối chiếu Ba Cực Thí điểm & Khóa Cứng Khuôn `tsgen.py` 2.0
- **Mức:** `H` · **Phụ thuộc:** `R2-01`, `R2-02`, `R2-03` · **Đọc:** Báo cáo CI của 3 style thí điểm.
- **Ra:** Tinh chỉnh nhỏ (nếu có) trong `tools/templates/` và cập nhật Nhật ký quyết định (mục 4).
- **Làm:** Chạy kiểm tra gộp `[only core,plain,calculus-modern,olympiad-contest,cornell]` xác nhận 16/16 bản dựng chế độ + 4/4 bản dựng PDF/UA-2 đạt tuyệt đối trước khi bung song song 11 style còn lại.
- **Xong khi:** CI xanh 100% cho cả 5 mục tiêu.

---

### ĐỢT R3 · Bung Song Song Mười Một Style Xuất Bản Còn Lại (`11` Thẻ Mức `H` Độc Lập 100%)

Mỗi thẻ dưới đây có **cùng một quy trình cố định 5 bước dành cho model nhỏ (`H`)**, hoàn toàn không đụng tệp của thẻ khác (chỉ tạo thư mục `styles/<tên>/` và cập nhật `tsbook-schema.json` khi gộp):

1. Tạo `styles/<tên>/style.toml` theo **chính xác từng tham số** ở mục tương ứng trong **Phụ lục D** (`D1`, `D3..D9`, `D11..D13`).
2. Viết `styles/<tên>/examples/showcase.tex` (theo Khuôn A8.1 và đúng chủ đề STEM + gói `compute` đã định sẵn ở Phụ lục D, tối thiểu 20 thành phần ngữ nghĩa, 0 `Lorem ipsum`, 100% phép tính đúng), cùng `README.md` và `CHANGELOG.md`.
3. Chạy `python3 tools/tsgen.py` và `python3 tools/tscheck.py fast` (phải báo `0 lỗi — ĐẠT`).
4. Push với `[only none] [bless luatex <tên> all]` và `[only none] [bless images <tên>]` (có thể gộp nhiều style trong một lệnh bless phân tách bằng dấu phẩy `,` để tiết kiệm tối đa thời gian CI!), kiểm tra `.tlg` sạch 0 `!` / 0 `Warning` và lưu `figures.md5` (bổ sung thêm dòng MD5 của TeX Live 2025 nếu khác `latest`).
5. Xác nhận job `full (<tên>)` trên cả TeX Live `latest` và `2025` đều `success` (`unit`, `matrix` 4 chế độ, `ua2`, `compute`, `visual`, `install`).

| Mã Thẻ | Thư mục Style | Mức | Phụ thuộc | Mục Phụ lục D | Điểm nhấn kiểm định tự động |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`S-calculus-classic`** | `styles/calculus-classic/` | `H` | `R2-04` | `D1` | `split-hero` + hình lề `\CalcDrawCalculus` |
| **`S-further-pure`** | `styles/further-pure/` | `H` | `R2-04` | `D3` | `chapter-tabs` + `giant-numeral` + `floating-badge` |
| **`S-pure-mathematics`** | `styles/pure-mathematics/` | `H` | `R2-04` | `D4` | `top-band` + `\BookChecklist` + `trig/geo` |
| **`S-math-coursebook`** | `styles/math-coursebook/` | `H` | `R2-04` | `D5` | `chapter_cycle` 3 màu tự xoay sang biểu đồ `faststat` |
| **`S-math-lower-secondary`** | `styles/math-lower-secondary/` | `H` | `R2-04` | `D6` | `schola-franklin` + `handwriting` tiếng Việt + `frame-border` |
| **`S-math-topics`** | `styles/math-topics/` | `H` | `R2-04` | `D7` | `chapter_cycle` 5 màu + mật độ ghi chú lề + chỉ mục `tsstate` |
| **`S-highschool-vn`** | `styles/highschool-vn/` | `H` | `R2-04` | `D8` | `part = top-banner` chuẩn PDF/UA-2 + đề 3 phần + `\BookAnswerSheet` |
| **`S-solution-manual`** | `styles/solution-manual/` | `H` | `R2-04` | `D9` | `numbered-rail` `\BookStep` + tự cộng `\BookScore` + mã QR Lua |
| **`S-olympiad-topic`** | `styles/olympiad-topic/` | `H` | `R2-04` | `D11` | `banner` + chuỗi Định lý/Chứng minh + Định lý Pick `fastgraph` |
| **`S-physics-university`** | `styles/physics-university/` | `H` | `R2-04` | `D12` | Khung chiến lược + sóng `fasttrig` & PTVP `fastfunc` |
| **`S-physics-diploma`** | `styles/physics-diploma/` | `H` | `R2-04` | `D13` | `chapter_cycle` 5 màu + `BookFeature[type=experiment]` + OLS `faststat` |

---

### ĐỢT R4 · Gia Tốc Tốc Độ Ánh Sáng, Đồng Bộ `TeX Editor` & Về Đích (`R4-01` → `R4-04`)

#### `R4-01` · Khóa Mốc Tốc Độ Vật Lý `tsbook.fmt` & Biên dịch Vi phân `≤ 50 ms`
- **Mức:** `H` · **Phụ thuộc:** Mọi thẻ `S-*` · **Đọc:** Design 002 §1 (`G2–G4`), §11.1, §11.2.
- **Ra:** `Library/bench/baseline.json`, cập nhật bảng số đo G1–G8 vào `CHANGELOG.md` của `core/` và 15 style.
- **Làm:** Chạy job `perf` đo thực nghiệm trên CI cả chế độ lạnh và chế độ format dựng sẵn `tsbook.fmt` + `\TSFocusRange`, ghi mốc chính thức vào `bench/baseline.json`.
- **Xong khi:** Job `perf` xanh, đạt `G2 ≤ 0,25 s` (`≤ 0,06 s` qua `.fmt`), `G3 ≤ 1,50 s` (`≥ 200 trang/s` qua `.fmt`), `G4 ≤ 50 ms`.

#### `R4-02` · Kết nối `scripts/` & `TeX Editor` với `tsbook` v2 và `tsbook-schema.json`
- **Mức:** `H` · **Phụ thuộc:** `R4-01` · **Đọc:** Design 002 §11.3; `scripts/sync-packages.mjs`, `scripts/check-style.mjs`, `scripts/style-tools.test.mjs`.
- **Ra:** Cập nhật `scripts/{sync-packages.mjs, check-style.mjs, style-ci.mjs, style-tools.test.mjs}`, `TeX Editor/builtin_packages/` (qua `node scripts/sync-packages.mjs --build --sync-builtin`) và nạp bảng style/snippets từ `tsbook-schema.json` cho `TeX Editor`.
- **Làm:**
  1. Cập nhật `sync-packages.mjs` đọc tệp đã unpack từ `Library/{core,styles/*}/build/unpacked` (gồm `.cls`, `.sty`, `.lua`) và chép `tsbook-schema.json`.
  2. Chạy `node --test scripts/style-tools.test.mjs` xanh 100%.
- **Xong khi:** Toàn bộ test của `scripts/` và CI xanh.

#### `R4-03` · Tổng Duyệt Full Matrix Không Tag (`16` Gói × `2` Bản TeX Live × Toàn bộ Cổng)
- **Mức:** `H` · **Phụ thuộc:** `R4-02`
- **Làm:** Đẩy một commit sạch không chứa tag `[only ...]` hay `[rest-only]` lên `style-rebuild` để kích hoạt toàn bộ ma trận CI:
  - `fast` + `tools` + `perf`
  - `16` mục tiêu (`core` + 15 style) × TeX Live `latest` & `2025`: `unit`, `60/60` bản dựng `conformance.tex` 4 chế độ, `15/15` bản dựng PDF/UA-2, cầu nối 9 gói `TeX-Compute`, `tsvisual.py` khớp 100% `figures.md5`, cài phẳng sạch và `l3build doc`/`ctan` 0 cảnh báo.
- **Xong khi:** **100% job trên GitHub Actions xanh trong cùng một lượt chạy duy nhất**, đủ 15 bộ preview PNG trên `ci-report`.

#### `R4-04` · Phát hành vào `main` của `TeX-Docs-v2` (**Hỏi người dùng xác nhận trước**)
- **Mức:** `H` · **Phụ thuộc:** `R4-03` · **Bắt buộc hỏi người dùng**
- **Làm:** Trình bày bảng tổng kết số đo G1–G8 và đường dẫn xem ảnh preview 15 style cho người dùng; sau khi người dùng đồng ý, mở Pull Request (hoặc gộp `style-rebuild` → `main` trên `TeX-Docs-v2`) và gắn tag phát hành `tex-style-v2.0.0`.

---

## 3. Điều Kiện Hoàn Thành Toàn Kế Hoạch

`plan-012` chỉ được tuyên bố hoàn tất khi đồng thời thỏa mãn cả 6 điều kiện:
1. Toàn bộ 42 thẻ trong [`plan-012/status.md`](plan-012/status.md) mang trạng thái `xong` kèm mã sha CI xanh.
2. `python3 tools/tsgen.py --check` và `python3 tools/tscheck.py fast` báo **0 khác biệt, 0 lỗi** trên toàn thư viện.
3. **60/60** bản dựng bất biến (`15 style × 4 chế độ`) và **15/15** bản dựng **PDF/UA-2** (`\DocumentMetadata`) đạt 0 lỗi, 0 cảnh báo, 0 `Overfull \hbox > 0,5 pt`.
4. **9/9** gói `TeX-Compute Library` nhúng trong `tsbook` tự động đồng bộ hoàn hảo màu, phông, nét vẽ và chế độ `gray`/`dark`.
5. Đạt toàn bộ ngưỡng tốc độ vật lý **G2 (`≤ 0,25 s` / `≤ 0,06 s`)**, **G3 (`≥ 65 trang/s` / `≥ 200 trang/s`)**, **G4 (`≤ 50 ms`)**.
6. Không còn một dòng mã `tcolorbox`, `titlesec`, `fancyhdr`, `emptypage`, `zref-savepos`, `tikz[overlay]` hay `\ExplSyntaxOff` nào trong toàn bộ `TeX-Style Library`.

---

## 4. Nhật Ký Quyết Định Kiến Trúc

| Ngày | Thẻ | Vấn đề | Quyết định chốt cứng |
| :--- | :--- | :--- | :--- |
| 2026-12-25 | Khởi tạo | Tránh lỗi thiếu phông trên CI và lỗi lệch tương phản WCAG khi giao cho model nhỏ | Khóa cứng 9 bộ phông `.otf` đã có sẵn trên CI trong `fonts.toml` (Phụ lục A1) và tiền kiểm toán học 0 lỗi WCAG cho cả 15 bảng màu trong Phụ lục D |
| 2026-12-25 | Khởi tạo | `highschool-vn` và `cornell` ở thế hệ 1 vỡ PDF/UA-2 do `\titleclass` và `tcolorbox` | Cài `part = top-banner` bằng `l3coffins` và động cơ khung `tsframe.lua` trên danh sách dọc gốc bọc `/Artifact BMC ... EMC`, loại bỏ hoàn toàn `titlesec` và `tcolorbox` |

# Plan 012 · Phụ lục C: Đặc tả Bộ Công cụ `tools/` & Quy trình CI Siêu Tốc (~90 Giây)

> Toàn bộ công cụ trong `TeX Packages/TeX-Style Packages/Library/tools/` viết bằng **Python 3.12 thuần thư viện chuẩn** (`tomllib`, `pathlib`, `re`, `math`, `hashlib`, `json`, `subprocess`, `tempfile`, `unittest`) — không cần cài bất kỳ gói `pip` nào, chạy giống hệt nhau trên Linux, Windows và GitHub Actions.

---

## C1 · `tsrun.py` (Thẻ `R0-03`, Mức `H`)

- **Hàm bắt buộc:**
  - `LIBRARY`: đường dẫn tuyệt đối tới `TeX Packages/TeX-Style Packages/Library`.
  - `COMPUTE_LIB`: đường dẫn tới `TeX Packages/TeX-Compute Library`.
  - `discover_styles() -> list[Path]`: trả về danh sách thư mục `styles/<tên>` có `style.toml` sắp theo bảng chữ cái (`plain` đứng đầu).
  - `tex_env(extra_dirs=()) -> dict`: tạo biến môi trường `TEXINPUTS` phẳng trỏ vào `core/build/unpacked`, các `styles/*/build/unpacked` cần nạp, và `COMPUTE_LIB/*/build/unpacked` khi kiểm cầu nối `compute`; đặt `max_print_line=10000`, `error_line=254`, `half_error_line=238`.
  - `compile_lualatex(work_dir, tex_source, env, passes=2, timeout=60) -> (returncode, log_text, pdf_path)`.
- **Unittest:** `tools/tests/test_tsrun.py`.

---

## C2 · `tsgen.py` (Thẻ `R0-04`, Mức `M`)

```bash
python3 tools/tsgen.py [--style <tên>] [--check]
```

- **Quy trình thực thi tất định:**
  1. Đọc `VERSION`, `fonts.toml`, `tokens.toml`, `keys.toml`, `components.toml`.
  2. Kiểm hợp lệ lược đồ gốc (`rule_K2`, `rule_K6`, `rule_U3`).
  3. Sinh 4 tệp hạt nhân vào `core/src/`:
     - `tsbook.dtx` (lớp `tsbook.cls`, hỗ trợ cả nạp thường, `tsbook.fmt` và `\TSFocusRange`).
     - `tscore-msg.dtx` (tất cả thông báo song ngữ `vi`/`en`).
     - `tscore-tokens.dtx` (khởi tạo toàn bộ token từ `tokens.toml`).
     - `tscore-api.dtx` (ngăn xếp giao dịch + 48 lệnh/môi trường từ `components.toml` với không gian `l3keys` riêng cho từng thành phần).
  4. Sinh test hợp đồng của lõi vào `core/testfiles/`: `contract-keys-01.lvt`, `contract-nesting-01.lvt`, `contract-refs-01.lvt`, `contract-atomic-01.lvt` và `core/bench/{load.tex, live-block.tex}`.
  5. Với mỗi `styles/<tên>/style.toml`:
     - Kiểm tra tĩnh toàn bộ màu của style (bao gồm cả `chapter_cycle` và `[tokens.custom]`) trên **cả 4 chế độ** (`screen+color`, `print+color`, `gray`, `dark`) bằng thuật toán OKLab/WCAG 2.2 giống hệt `tscolor.lua`. Vi phạm `< 4,5:1` → báo lỗi rõ cặp màu + tỉ lệ thực tế và thoát mã `1`!
     - Sinh `styles/<tên>/build.lua`, `styles/<tên>/src/tsstyle-<tên>.dtx`, `styles/<tên>/examples/conformance.tex` (dùng đủ 100% thành phần trong `components.toml`!), và `styles/<tên>/testfiles/{contract-load-01.lvt, contract-modes-01.lvt}`.
  6. Xuất `tsbook-schema.json` ở gốc `Library/` cho `TeX Editor`.
  7. Khi có cờ `--check`: sinh toàn bộ vào bộ nhớ RAM và so từng byte với đĩa; có bất kỳ tệp nào lệch hoặc thiếu → in danh sách tệp và thoát mã `1`.
- **Unittest:** `tools/tests/test_tsgen.py`.

---

## C3 · `tscheck.py` (Thẻ `R0-05`, Mức `M`)

```bash
python3 tools/tscheck.py fast
python3 tools/tscheck.py full [--target <core|tên-style>] [--part <unit|matrix|ua2|compute|visual|install>]
```

- **`tscheck.py fast` (chạy < 1,5 giây ở máy cục bộ trước MỌI commit, không gọi TeX):**
  - Gọi `tsgen.py --check` (`rule_S2`, `rule_M1`, `rule_M2`, `rule_V5`).
  - Thực thi toàn bộ hàm kiểm tĩnh `rule_A1..A7`, `rule_S1..S8`, `rule_U1..U3`, `rule_K1..K9`, `rule_E1`, `rule_E4`, `rule_Q2`, `rule_Q5`, `rule_Q7`, `rule_T2`, `rule_T10`:
    - Quét cấm `\ExplSyntaxOff`, `\def`, `\newcommand`, gói ngoại lai (`tcolorbox`, `tikz`, `titlesec`, `fancyhdr`...).
    - Quét giới hạn 500 dòng/tệp `.dtx`, 400 dòng/tệp `.lua`, 50 dòng/hàm, 88 ký tự/dòng.
    - Kiểm tra tên tệp cài phẳng không trùng nhau giữa `core`, 15 `styles/*` và 11 gói của `TeX-Compute Library` (`rule_S4`).
    - Kiểm tra không một tệp `.tlg` nào có dòng bắt đầu bằng `!` hoặc chứa `Warning` (`rule_T10`).
- **`tscheck.py full` (chỉ chạy trên GitHub Actions):**
  - `unit`: chạy `l3build check -e luatex` và `l3build doc`, quét log bắt mọi cảnh báo và `Overfull \hbox > 0.5pt` (`rule_G5`, `rule_M6`, `rule_T1`).
  - `matrix`: biên dịch `conformance.tex` của style ở 4 tổ hợp `(screen,color)`, `(print,color)`, `(screen,gray)`, `(screen,dark)` (`rule_G1`, `rule_T4`).
  - `ua2`: biên dịch `conformance.tex` có gắn `\DocumentMetadata{lang=vi, pdfstandard=ua-2, tagging=on}` ở dòng 1, kiểm 0 lỗi/cảnh báo `tagpdf` (`rule_G7`, `rule_Q1`, `rule_T5`).
  - `compute`: biên dịch bài thử nhúng `fastlinalg`, `fastfunc`, `fastgeo`, `faststat` trong style ở `color` và `gray` (`rule_G6`, `rule_C1..C7`, `rule_T6`).
  - `visual`: gọi `tsvisual.py` kiểm `conformance.tex` và `showcase.tex` khớp `figures.md5` (`rule_G8`, `rule_T7`).
  - `install`: chạy `node scripts/sync-packages.mjs --build --dest <tmp>` rồi dựng `showcase.tex` chỉ với `<tmp>` trong `TEXINPUTS` (`rule_T8`).
- **Unittest:** `tools/tests/test_tscheck.py`.

---

## C4 · `tsvisual.py` & `tsbench.py` (Thẻ `R0-06`, Mức `H`)

- **`tsvisual.py`:**
  - Dùng `pdftoppm -r 72` xuất PPM/PNG cho từng trang của `conformance.tex` và `showcase.tex`.
  - Kiểm tra 3 điều kiện trên mọi trang:
    1. Không có trang trống vô ý: tỉ lệ điểm ảnh khác màu nền trang hiện tại `>= 0.002` (`0,2%`).
    2. Nhạy với Token/Theme: khi tiêm bảng màu probe (đảo cực xanh ↔ cam rực), tỉ lệ điểm ảnh thay đổi `>= 0.01` (`1,0%`).
    3. Khớp tập băm MD5 trong `testfiles/figures.md5` (hỗ trợ nhiều dòng MD5 cho cùng một tên trang để tương thích đồng thời TeX Live `latest` và `2025`, đúng như cơ chế đã chứng minh trên `TeX-Compute Library`!).
- **`tsbench.py`:**
  - Đo trung vị 5 lượt trên cùng runner CI cho 3 bài đo:
    1. `load.tex` (G2: lạnh `<= 0.25 s`, qua `tsbook.fmt` `<= 0.06 s`).
    2. `book-100p.tex` (G3: lạnh `<= 1.50 s`, qua `tsbook.fmt` `<= 0.50 s`).
    3. `live-block.tex` với `\TSFocusRange` (G4: `<= 0.050 s`).
- **Unittest:** `tools/tests/test_tsvisual_bench.py`.

---

## C5 · Workflow CI Tốc độ Cao `.github/workflows/ts-library.yml` (Thẻ `R0-07`, Mức `H`)

Áp dụng ngay từ ngày đầu toàn bộ hạ tầng tăng tốc CI 10× đã tinh luyện ở `plan-010`:

1. **Tag điều khiển thông minh ngay trong thông điệp commit cuối (`HEAD`):**
   - `[only core,plain,calculus-modern]` (hoặc `[only none]`): chỉ chạy matrix `full` cho đúng danh sách mục tiêu chỉ định (~90 giây thay vì chạy cả 16 gói!).
   - `[unit-only]` hoặc `[rest-only]`: chỉ chạy riêng nhánh test `.lvt` hoặc nhánh `matrix+ua2+visual+install`.
   - `[bless luatex core,plain all]` (hoặc tên test lẻ): sinh tệp `.tlg` trên runner chuẩn và đẩy sang `origin/ci-report:bless/<nhánh>/<mục-tiêu>/`.
   - `[bless images plain,calculus-modern,cornell]`: chạy `tsvisual.py --update` cho danh sách style (không dừng sớm nếu 1 style lỗi, ghi log từng style!) và đẩy `figures.md5` + ảnh PNG xem trước sang `origin/ci-report:bless/<nhánh>/<style>/`.
   - Khi commit chốt giai đoạn (không gắn tag `[only ...]`), CI tự chạy **full matrix 16 mục tiêu (`core` + 15 style) trên TeX Live `latest` & `2025` + `perf` + `tools`**.
2. **Báo cáo không cần mở trình duyệt:**
   - Mọi kết quả ghi tự động vào nhánh `ci-report` tại `reports/<nhánh>/<job>.txt` kèm dòng đầu `status:` và `sha:`.
   - Ảnh PNG trang mẫu của `showcase.tex` tự động cập nhật vào `origin/ci-report:previews/<nhánh>/<style>/` để xem trực tiếp trên điện thoại hoặc máy tính.

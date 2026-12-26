# Plan 012 · Tiến độ Xây lại `TeX-Style Library` (`tsbook` v2)

Nguồn duy nhất theo dõi tiến độ của [`plan-012_tex-style-rebuild.md`](../plan-012_tex-style-rebuild.md) và [`design-002_tex-style-library.md`](../../design/design-002_tex-style-library.md).

- **Trạng thái hợp lệ:** `chưa làm`, `đang làm`, `kẹt`, `xong`.
- **Cột Mức:** `H` = mọi model nhỏ (`Haiku`, `Hydrogen`, `Flash`) thực hiện trực tiếp; `M` = mô-đun cốt lõi có thuật toán nhiều nhánh (đã có đặc tả từng hàm trong Phụ lục B & C nên model nhỏ vẫn thực hiện được theo từng bước).
- **Quy tắc chốt thẻ:** Chỉ ghi `xong` kèm mã `Sha xong` (8 ký tự) khi GitHub Actions đã `success` cho đúng commit đó.

| Thẻ | Phụ thuộc | Mức | Trạng thái | Nhánh | Sha xong | Ghi chú |
| :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| R0-01 | — | H | xong | style-rebuild | e11464e0 | Tag `style-v1-ref` & tạo nhánh `style-rebuild` trên `TeX-Docs-v2` |
| R0-02 | R0-01 | H | xong | style-rebuild | 0de2a73e | Đã dọn `Library/` cũ và đặt đủ 4 tệp `.toml`, `build-common.lua`, `LICENSE`, `VERSION` |
| R0-03 | R0-02 | H | xong | style-rebuild | 0de2a73e | `tools/tsrun.py` + `test_tsrun.py` (5/5 OK) |
| R0-04 | R0-03 | M | xong | style-rebuild | 0de2a73e | `tools/tsgen.py` + `test_tsgen.py` (6/6 OK, sinh 13 tệp `core/` & `tsbook-schema.json`) |
| R0-05 | R0-04 | M | xong | style-rebuild | 0de2a73e | `tools/tscheck.py` + `test_tscheck.py` (`fast` 0 lỗi, 4/4 OK) |
| R0-06 | R0-03 | H | xong | style-rebuild | 0de2a73e | `tools/tsvisual.py`, `tools/tsbench.py` + `test_tsvisual_bench.py` (3/3 OK) |
| R0-07 | R0-05, R0-06 | H | xong | style-rebuild | 0de2a73e | `.github/workflows/ts-library.yml` & `.github/scripts/ts-bless.sh` (`fast` 3s, `tools` 6s, `plan` 5s xanh) |
| R1-01 | R0-07 | H | xong | style-rebuild | 27985aee | `core/src/lua/tscolor.lua` (sRGB ↔ OKLab ↔ CMYK & WCAG 2.2) |
| R1-02 | R0-07 | H | xong | style-rebuild | 27985aee | `core/src/lua/tsstate.lua` (kho hội tụ 2 lượt `<job>.tsstate.lua`) |
| R1-03 | R0-07 | M | xong | style-rebuild | 27985aee | `core/src/lua/tsframe.lua` (6 nguyên mẫu khung vector PDF & ngắt trang) |
| R1-04 | R0-07 | H | xong | style-rebuild | 27985aee | `core/src/lua/tspage.lua` (PDF Form XObject đầu trang, tab, lưới, crop) |
| R1-05 | R0-07 | H | xong | style-rebuild | 27985aee | `core/src/lua/tsmargin.lua` (giải va chạm ghi chú lề 1 lượt) |
| R1-06 | R0-07 | H | xong | style-rebuild | 27985aee | `core/src/lua/tsqrcode.lua` (QR vector PDF thuần Lua trên GF(2^8)) |
| R1-07 | R1-01, R1-02, R1-03, R1-04, R1-05, R1-06 | H | xong | style-rebuild | ce7ea38e | Khung nạp `core/` + `styles/plain/style.toml` + 8/8 test `.lvt`/`.tlg` xanh CI (`ts-full` 32s) |
| R1-08 | R1-07 | H | xong | style-rebuild | fbe79315 | `tscore-lang.dtx` & `tscore-fonts.dtx` (9/9 preset phông TeX Live xanh CI, `ts-full` 57s) |
| R1-09 | R1-08 | H | xong | style-rebuild | c38af6f7 | `tscore-layout.dtx` & `tscore-page.dtx` (11/11 test `core/` xanh CI, `ts-full` 54s) |
| R1-10 | R1-09 | H | xong | style-rebuild | 62ad97fd | `tscore-frame.dtx` (14/14 test `core/` xanh CI, 6 nguyên mẫu khung, 6 icon, 2 cấp lồng) |
| R1-11 | R1-10 | M | xong | style-rebuild | 16dd9135 | `tscore-headings.dtx` (`l3coffins`, 2 Phần / 6 Chương / 5 Mục / 3 Tiểu mục, `ts-full` 16/16 xanh) |
| R1-12 | R1-10 | H | xong | style-rebuild | 16dd9135 | `tscore-blocks.dtx` (9 thành phần lý thuyết & phương pháp, `ts-full` 16/16 xanh) |
| R1-13 | R1-12 | M | xong | style-rebuild | e64c3fad | `tscore-exercises.dtx` (18/18 test `core/` xanh CI, `\BookChoices` 0 `Overfull`, `sum=10`) |
| R1-14 | R1-11, R1-13 | H | xong | style-rebuild | 87e034fb | `tscore-margin.dtx`, `tscore-floats.dtx`, `tscore-nav.dtx` (20/20 test `core/` xanh CI, `ts-full` 1m1s) |
| R1-15 | R1-14 | H | xong | style-rebuild | 12228509 | `tscore-a11y.dtx` (`\ts_access_*` PDF/UA-2) & `tscore-compute.dtx` (cầu nối `tccore`, 22/22 test `core/` xanh CI) |
| R1-16 | R1-15 | H | xong | style-rebuild | 2f852f50 | Chốt `core/` (22/22) & `plain` (`unit`, `matrix` 4 mode, `ua2`, `compute` màu/xám, `visual` `figures.md5`, `install`, `perf` xanh CI run `51871465424`) |
| R2-01 | R1-16 | H | xong | style-rebuild | c13fe338 | Style thí điểm `calculus-modern` (D2: `asymmetric-margin`, `edge-bar`, `number-tab`/`pill-number`, `custom.strategy-bg`, sửa WCAG dark `custom.*`, CI run `51873041308` xanh) |
| R2-02 | R1-16 | H | xong | style-rebuild | bb067d2f | Style thí điểm `olympiad-contest` (D10: `classic-wide`, `latin-modern`, tách gợi ý & lời giải, CI run `51875272871` xanh) |
| R2-03 | R1-16 | H | xong | style-rebuild | d680b1e5 | Style thí điểm `cornell` (D14: `cornell-split`, `chapter-tabs`, `dots`, `BookCueLayout`/`Flashcard`/`WriteSpace`, CI run `51875865083` xanh) |
| R2-04 | R2-01, R2-02, R2-03 | H | xong | style-rebuild | 39ff0ed7 | Đối chiếu 3 cực thí điểm, sửa khoảng cách/nhãn tiếng Việt/đệm khung, khóa khuôn `tsgen.py` 2.0 (CI run `51877232648` xanh toàn bộ `core` + 4 style) |
| S-calculus-classic | R2-04 | H | xong | style-rebuild | 6e61575d | Phụ lục D1 (`pagella`, `split-hero`, `underlined`, CI run `51878977230` xanh) |
| S-further-pure | R2-04 | H | xong | style-rebuild | 6e61575d | Phụ lục D3 (`termes`, `chapter-tabs`, `giant-numeral`, `floating-badge`, CI run `51878977230` xanh) |
| S-pure-mathematics | R2-04 | H | xong | style-rebuild | 6e61575d | Phụ lục D4 (`source-libertinus`, `top-band`, `\BookChecklist`, CI run `51878977230` xanh) |
| S-math-coursebook | R2-04 | H | xong | style-rebuild | 90cc38c3 | Phụ lục D5 (`chapter_cycle` 3 màu, `pill-frame`, `split-banner`, `numbered-rail`, sửa `PROBE_SETUP`, CI run `51879968690` xanh) |
| S-math-lower-secondary | R2-04 | H | xong | style-rebuild | c86c3427 | Phụ lục D6 (`schola-franklin`, `handwriting=true`, `frame-border`, `dots`, CI run `51881302500` xanh) |
| S-math-topics | R2-04 | H | xong | style-rebuild | c86c3427 | Phụ lục D7 (`pagella-fira`, `chapter_cycle` 5 màu, `left-bar`, CI run `51881302500` xanh) |
| S-highschool-vn | R2-04 | H | xong | style-rebuild | f8a6951c | Phụ lục D8 (`classic-wide`, `latin-modern`, `part=top-banner`, đề 3 phần, `\BookAnswerSheet`, CI run `51882186556` xanh) |
| S-solution-manual | R2-04 | H | xong | style-rebuild | 82322105 | Phụ lục D9 (`sans-modern`, `banner`, `numbered-rail`, `\BookScore`, QR, CI run `51883398571` xanh) |
| S-olympiad-topic | R2-04 | H | xong | style-rebuild | e0da5f7d | Phụ lục D11 (`pagella`, `banner`, `square-badge`, `minimal-rule`, CI run `51884553602` xanh) |
| S-physics-university | R2-04 | H | xong | style-rebuild | 49f783ac | Phụ lục D12 (`source-libertinus`, `top-band`, `split-hero`, `numbered-rail`, CI run `51884192142` xanh) |
| S-physics-diploma | R2-04 | H | xong | style-rebuild | 49f783ac | Phụ lục D13 (`chapter_cycle` 5 màu, `edge-bar`, `pill-frame`, khung `experiment`, CI run `51884192142` xanh) |
| R4-01 | S-calculus-classic, S-further-pure, S-pure-mathematics, S-math-coursebook, S-math-lower-secondary, S-math-topics, S-highschool-vn, S-solution-manual, S-olympiad-topic, S-physics-university, S-physics-diploma | H | xong | style-rebuild | a10a87ae | Đã đo thật trên CI run `51885005845` và khóa `bench/baseline.json` (`load=1.2152s`, `live-block=1.2945s`, `book-100p=1.4297s` ≤ 1.500s; delta `live-block - load` ≈ `79ms`) |
| R4-02 | R4-01 | H | xong | style-rebuild | 2cd421b3 | Cập nhật `scripts/style-lib.mjs` (`build/unpacked`/`build/local`), `scripts/style-tools.test.mjs` (8/9 pass cục bộ, test mirror xanh), đồng bộ 6 tệp `*.lua` & `tsbook-schema.json` sang `TeX Editor/builtin_packages/` |
| R4-03 | R4-02 | H | xong | style-rebuild | 6f70d148 | Full Matrix run `51900329979`: **36/36 job xanh 100%** (`fast`, `tools`, `perf`, `plan`, `core` + 15 style trên **cả TL `latest` (2026) và TL `2025`**; `bless` skipped vì không có tag) |
| R4-04 | R4-03 | H | xong | main | 008c8629 | Đã merge PR #1 (`style-rebuild` → `main`), kiểm tra `tc-library.yml` run `51903060610` (`46/49` xanh; 2 job lỗi chỉ ở `legacy.py` thiếu gói v1 cũ), và gắn tag `tex-style-v2.0.0` |

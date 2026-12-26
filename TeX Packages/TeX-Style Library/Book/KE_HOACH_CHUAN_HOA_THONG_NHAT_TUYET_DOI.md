# Kế hoạch Chuẩn hóa Thống nhất Tuyệt đối — Một Cấu trúc Thư mục Chuẩn Duy nhất

- **Thư mục gốc:** `d:\1. TexLive Wrapper\Style_Sources\Book`
- **Cơ sở dữ liệu:** [BAO_CAO_VET_CAN_CAU_TRUC_DU_AN.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/BAO_CAO_VET_CAN_CAU_TRUC_DU_AN.md)
- **Ngày lập:** 2026-11-29
- **Nguyên tắc tối cao:** **Chỉ có MỘT cấu trúc thư mục chuẩn duy nhất**, áp dụng đồng nhất 100% cho mọi dự án từ gói đơn `.sty` nhỏ nhất đến bộ class sách giáo khoa lớn nhất — **không phân biệt mức độ, không có ngoại lệ cục bộ**.

---

## 1. Định nghĩa Cấu trúc Chuẩn Duy nhất (Canonical Structure)

Mọi thư mục dự án `book-XX-YYYYMMDD-<slug>/` **bắt buộc** tuân thủ chính xác sơ đồ sau (các thư mục chưa có nội dung vẫn phải tồn tại với tệp `.gitkeep` để giữ cấu trúc bất biến):

```text
book-XX-YYYYMMDD-<slug>/
├── .git/                              # Kho Git cục bộ (bắt buộc)
├── .gitattributes                     # Chuẩn hóa LF/CRLF và binary
├── .gitignore                         # Bỏ qua nội dung trong build/, raw/, __pycache__/
├── .latexmkrc                         # Ép -outdir=build và TEXINPUTS/LUAINPUTS vào src//
├── CHANGELOG.md                       # Nhật ký thay đổi
├── README.md                          # Tài liệu tổng quan dự án
│
├── src/                               # [1] MÃ NGUỒN (duy nhất tại đây)
│   ├── <pkg>.cls / <pkg>.sty          # Entry point chính (hoặc đặt .sty chính tại đây)
│   ├── modules/                       # Các mô-đun .sty con
│   ├── lua/                           # Các script LuaLaTeX (*.lua)
│   ├── def/                           # Tệp định nghĩa, token, font profile, data (*.def, *.tex)
│   └── assets/                        # Đồ họa, icon, font, ảnh dùng chung của gói
│
├── docs/                              # [2] TÀI LIỆU HƯỚNG DẪN & API
│   └── adr/                           # Architecture Decision Records
│
├── design/                            # [3] ĐẶC TẢ THIẾT KẾ & BẢN VẼ
│   ├── parts/                         # Đặc tả từng phần / delta
│   └── layouts/                       # Canvas / layout review (.dc.html, canvas.json)
│
├── plans/                             # [4] KẾ HOẠCH TRIỂN KHAI
├── reviews/                           # [5] KIỂM TOÁN & ĐÁNH GIÁ CHẤT LƯỢNG (QA)
│
├── examples/                          # [6] TÀI LIỆU MẪU TRÌNH DIỄN
│   ├── parts/                         # Các chương/phần tách nhỏ của ví dụ
│   └── figures/                       # Hình minh họa riêng cho ví dụ
│
├── tests/                             # [7] KIỂM THỬ TỰ ĐỘNG & ĐỐI CHIẾU
│   ├── cases/                         # Các tệp .tex / .lvt kiểm thử
│   ├── fixtures/                      # Dữ liệu đầu vào cố định (.json, .tsv, ảnh giả lập)
│   ├── expected/                      # Kết quả chuẩn đối chiếu (baseline PDF/PNG, golden JSON, .tlg)
│   └── scripts/                       # Toàn bộ script build/test/audit (.py, .ps1, .sh, .lua)
│
├── build/                             # [8] ĐẦU RA BIÊN DỊCH TẠM (gitignored, trừ build/.gitkeep)
└── raw/                               # [9] TÀI LIỆU THAM CHIẾU GỐC (gitignored, trừ raw/.gitkeep)
```

### Quy tắc Cứng (Zero-Exception Rules)
1. **Tên thư mục dự án:** Bắt buộc khớp biểu thức `^book-\d{2}-\d{8}-[a-z0-9-]+$` (không khoảng trắng, không chữ hoa).
2. **Tại gốc dự án (`<project>/`):** **Chỉ được phép** tồn tại đúng **5 tệp** (`.gitattributes`, `.gitignore`, `.latexmkrc`, `CHANGELOG.md`, `README.md`) và đúng **9 thư mục cấp 1** (`src`, `docs`, `design`, `plans`, `reviews`, `examples`, `tests`, `build`, `raw`). Mọi script `.ps1`, `.sh`, `.py`, `build.lua`, hay tệp rời khác đều phải đưa vào `tests/scripts/` (hoặc xóa nếu là tệp rác).
3. **Trong `src/`:** Bắt buộc có đủ 4 thư mục con (`modules`, `lua`, `def`, `assets`).
4. **Trong `docs/`:** Bắt buộc có `adr/`.
5. **Trong `design/`:** Bắt buộc có `parts/`, `layouts/`.
6. **Trong `examples/`:** Bắt buộc có `parts/`, `figures/`.
7. **Trong `tests/`:** Bắt buộc có `cases/`, `fixtures/`, `expected/`, `scripts/`.
8. **Trong `build/` và `raw/`:** Luôn tồn tại thư mục (với `.gitkeep`), mọi nội dung sinh ra/tham chiếu bên trong đều bị `.gitignore` bỏ qua.

---

## 2. Lộ trình Thực thi Triệt để (4 Bước)

### Bước 1: Hoàn thiện `_template-book-project/` & Quy chuẩn `.gitkeep`
- Đặt tệp `.gitkeep` vào toàn bộ các thư mục lá của `_template-book-project/` (`src/{modules,lua,def,assets}`, `docs/adr`, `design/{parts,layouts}`, `plans`, `reviews`, `examples/{parts,figures}`, `tests/{cases,fixtures,expected,scripts}`, `build`, `raw`).
- Cập nhật `_template-book-project/.gitignore` để **cho phép track `.gitkeep`** bên trong `build/` và `raw/`:
  ```gitignore
  build/*
  !build/.gitkeep
  raw/*
  !raw/.gitkeep
  ```

### Bước 2: Xử lý 14 Dự án Hiện tại — Bảng Hành động Chi tiết Từng Dự án

Dưới đây là toàn bộ sai lệch còn tồn tại (theo khảo sát vét cạn) và hành động xử lý triệt để cho từng thư mục:

| Dự án | Hiện trạng sai lệch so với Chuẩn Duy nhất | Hành động xử lý cụ thể |
|---|---|---|
| `book-01-20261122-stewart-textbooks` | Thiếu `CHANGELOG.md`, `design/`, `plans/`, `reviews/`, `raw/`; thiếu các thư mục con chuẩn trong `src/`, `docs/`, `examples/`, `tests/`. `tests/` đang có `duplex/`, `reorganize/`, `validation/`. | Tạo đủ thư mục chuẩn + `.gitkeep` + `CHANGELOG.md`. Di chuyển `tests/{duplex,reorganize,validation}` vào `tests/cases/{duplex,reorganize,validation}`, tách các script `.py` vào `tests/scripts/`. |
| `book-02-20261122-pearson-as-textbooks` | Thiếu `CHANGELOG.md`, `docs/`. Còn `baselines/` và `build-sty.ps1` ở gốc dự án. `design/` chưa có `parts/`. `tests/` chưa chuẩn hóa 4 nhánh. | Tạo `CHANGELOG.md`, `docs/adr/`, `design/parts/`, `src/{lua,def,assets}`, `examples/{parts,figures}`. Di chuyển `baselines/` → `tests/expected/baselines/`; `build-sty.ps1` → `tests/scripts/`; `tests/*` vào `tests/{cases,scripts,expected}`. |
| `book-03-20261122-solution-manuals` | Thiếu `.gitattributes`, `design/`, `raw/`. Còn `build.lua`, `LICENSE`, `testfiles/`, `xe_aops_full` ở gốc dự án. | Thêm `.gitattributes`, `design/{parts,layouts}`, `raw/`, `src/{modules,lua,def,assets}`, `docs/adr/`, `examples/{parts,figures}`. Di chuyển `testfiles/` → `tests/cases/l3build/`; `build.lua` → `tests/scripts/build.lua`; `LICENSE` → `docs/LICENSE`; kiểm tra `xe_aops_full` (nếu là tệp tạm/rác thì xóa, nếu là dữ liệu thì đưa vào `tests/fixtures/`). Phân loại các tệp trong `tests/` vào `cases/`, `fixtures/`, `expected/`, `scripts/`. |
| `book-04-20261122-vietnamese-high-school-textbooks` | Thiếu `CHANGELOG.md`, `design/`, `plans/`, `examples/`, `raw/`. Còn `build.ps1`, `build.sh`, `build-standalone.py` ở gốc. | Tạo `CHANGELOG.md`, `design/{parts,layouts}`, `plans/`, `examples/{parts,figures}`, `raw/`, `src/{modules,lua,def,assets}`, `docs/adr/`. Di chuyển `build.ps1`, `build.sh`, `build-standalone.py` → `tests/scripts/`. Di chuyển `tests/standalone*` vào `tests/cases/`. |
| `book-05-20261122-olympiad-contest-books` | Thiếu `design/`, `plans/`, `raw/`, các thư mục con của `src/`, `docs/`, `examples/`, `tests/`. | Tạo `design/{parts,layouts}`, `plans/`, `raw/`, `src/{modules,lua,def,assets}`, `docs/adr/`, `examples/{parts,figures}`, `tests/{cases,fixtures,expected}`. Di chuyển `tests/run_tests.py` → `tests/scripts/run_tests.py`. |
| `book-06-20261122-olympiad-topic-books` | Thiếu `design/`, `raw/`. Còn `tools/` ở gốc dự án. Thiếu các thư mục con của `src/`, `docs/`, `examples/`, `tests/`. | Tạo `design/{parts,layouts}`, `raw/`, `src/{modules,lua,def,assets}`, `docs/adr/`, `examples/{parts,figures}`. Di chuyển `tools/*` và `tests/run_tests.py` → `tests/scripts/` (xóa `tools/`), phân loại các tệp trong `tests/` vào `cases/`, `expected/`. |
| `book-07-20261122-cornell-notebooks` | Thiếu `CHANGELOG.md`, `design/`, `raw/`, và các thư mục con của `src/`, `docs/`, `examples/`, `tests/`. | Tạo `CHANGELOG.md`, `design/{parts,layouts}`, `raw/`, `src/{modules,lua,def,assets}`, `docs/adr/`, `examples/{parts,figures}`, `tests/{fixtures,expected,scripts}`. Di chuyển `tests/*` (bao gồm `geofast/`) vào `tests/cases/` và `tests/scripts/`. |
| `book-08-20261122-university-physics` | Thiếu `CHANGELOG.md`, `raw/`. Còn `tools/` ở gốc dự án. `src/` chứa thẳng 4 `.sty` chưa tách `modules/`. | Tạo `CHANGELOG.md`, `raw/`, `src/{lua,def,assets}`, `docs/adr/`, `design/{parts,layouts}`, `examples/{parts,figures}`, `tests/{cases,fixtures,expected,scripts}`. Chuyển 3 file `pearson_physics_*.sty` phụ vào `src/modules/` (giữ `tokens` hoặc entry ở `src/`). Di chuyển `tools/*` → `tests/scripts/` (xóa `tools/`). |
| `book-09-20261126-calculus-early-transcendental` | Thiếu `CHANGELOG.md`, `reviews/`, `raw/`. `tests/` đang có `baseline/`, `hardcases/`, `probes/`, `regress/` chưa quy về 4 nhánh chuẩn. | Tạo `CHANGELOG.md`, `reviews/`, `raw/`, `src/{lua,def,assets}`, `design/{parts,layouts}`. Đưa `tests/baseline/` → `tests/expected/baseline/`; `tests/{hardcases,probes}/*.tex` → `tests/cases/`; `tests/regress/` → tách script `.py` sang `tests/scripts/` và `.json` sang `tests/expected/`. |
| `book-10-20261127-a-level-pure-mathematics-1` | Thiếu `CHANGELOG.md`. Thiếu `docs/adr/`, `design/{parts,layouts}`, `examples/{parts,figures}`, `tests/{fixtures,expected,scripts}`. | Tạo `CHANGELOG.md`, `docs/adr/`, `design/{parts,layouts}`, `examples/{parts,figures}`, `tests/{fixtures,expected,scripts}`. Phân loại tệp thiết kế trong `design/` vào `parts/`. |
| `book-11-20261127-physics-for-the-ib-diploma - claude` | **Lỗi tên thư mục** (chứa khoảng trắng `- claude` và đang bị khóa bởi tiến trình ngoài). Thiếu `CHANGELOG.md`, `docs/`. | Đóng tiến trình đang giữ file lock, đổi tên thành `book-11-20261127-physics-for-the-ib-diploma-claude`. Tạo `CHANGELOG.md`, `docs/adr/`, `src/{lua,def,assets}`, `design/{parts,layouts}`, `examples/{parts,figures}`, `tests/{fixtures,expected,scripts}`. Di chuyển 54 `.py` trong `tests/` → `tests/scripts/`, `tests/pages/` → `tests/cases/`. |
| `book-12-20261127-cambridge-igcse-mathematics` | Thiếu `CHANGELOG.md`, `docs/`, `examples/`, `reviews/`. `tests/` chứa lẫn `.py`, `.tex`, `.json`. | Tạo `CHANGELOG.md`, `docs/adr/`, `design/{parts,layouts}`, `examples/{parts,figures}`, `reviews/`. Phân loại `tests/*.py` → `tests/scripts/`, `tests/*.tex` → `tests/cases/`, `tests/*.json` → `tests/expected/`. |
| `book-13-20261128-mathematics-for-cambridge-secondary-book-1-claude` | Thư mục khung rỗng: thiếu `CHANGELOG.md`, `README.md`, `.latexmkrc`, `src/`, `docs/`, `tests/`, `build/`. | **Quyết định:** Nếu giữ lại để phát triển tiếp thì áp dụng nguyên bộ khung `_template-book-project/` (tạo đủ 9 thư mục + 5 file gốc + `.gitkeep`). Nếu không dùng nữa thì chuyển 8 PDF trong `raw/` vào `Book/Raw/book-13-claude/` và xóa thư mục này. |
| `book-14-20261128-igcsebook` | Thiếu `CHANGELOG.md`, `docs/`, `reviews/`. `tests/` chứa lẫn `.py`, `.tex`, `expected/`, `assets/`. | Tạo `CHANGELOG.md`, `docs/adr/`, `design/{parts,layouts}`, `reviews/`. Đưa `tests/*.py` & `*.lua` → `tests/scripts/`, `tests/*.tex` → `tests/cases/`, `tests/assets/` → `tests/fixtures/assets/`. |

### Bước 3: Nâng cấp `tools/check_structure.py` lên Chế độ Nghiêm ngặt (Strict Mode)
Cập nhật [check_structure.py](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/tools/check_structure.py) để kiểm tra **tuyệt đối không ngoại lệ**:
1. Tên thư mục khớp `^book-\d{2}-\d{8}-[a-z0-9-]+$`.
2. Tại gốc dự án: **không tồn tại bất kỳ tệp hay thư mục nào ngoài** danh sách cho phép (`5` tệp gốc + `9` thư mục cấp 1 + `.git`).
3. Toàn bộ thư mục con bắt buộc (`src/{modules,lua,def,assets}`, `docs/adr`, `design/{parts,layouts}`, `examples/{parts,figures}`, `tests/{cases,fixtures,expected,scripts}`) đều phải tồn tại.
4. Không có `.cls`/`.sty`/`.aux`/`.log` nằm sai vị trí.
5. Mục tiêu đạt **14/14 `[PASS]` (0 cảnh báo)**.

### Bước 4: Kiểm chứng Biên dịch & Chốt Commit
- Chạy `latexmk` thử nghiệm cho ít nhất 1 tệp trong `examples/` của từng dự án có mã nguồn để đảm bảo `.latexmkrc` (`./src//`, `./examples//`) phân giải đúng mọi `.cls`, `.sty`, `.lua`, `.def`, và `assets/`.
- Cập nhật đường dẫn tương đối trong các script Python/PowerShell thuộc `tests/scripts/` nếu script đó trỏ vào cấu trúc cũ.
- Commit toàn bộ với thông điệp chuẩn `chore: enforce single unified canonical project structure` và gắn tag `v1.0-unified-structure` cho cả 14 kho Git.

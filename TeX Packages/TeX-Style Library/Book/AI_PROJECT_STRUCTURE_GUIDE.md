# Hướng dẫn Chuẩn hóa Cấu trúc Dự án dành cho AI (Canonical Structure Spec)

> **Đối tượng áp dụng:** Mọi AI Agent khi khởi tạo dự án mới, thêm tệp mới, hoặc tái cấu trúc thư mục trong `d:\1. TexLive Wrapper\Style_Sources\Book`.  
> **Nguyên tắc tối cao:** **Chỉ có MỘT cấu trúc thư mục chuẩn duy nhất** cho mọi dự án (từ gói đơn `.sty` nhỏ nhất đến bộ class sách giáo khoa lớn nhất). **Không có ngoại lệ.**

---

## 1. Quy ước Đặt tên (Naming Conventions)

### 1.1. Tên thư mục dự án (tại thư mục gốc `Book/`)
- **Định dạng bắt buộc:** `book-XX-YYYYMMDD-<slug>`
- **Regex kiểm tra:** `^book-\d{2}-\d{8}-[a-z0-9-]+$`
- **Quy tắc:**
  - `XX`: Số thứ tự 2 chữ số (`01`, `02`, ..., `15`).
  - `YYYYMMDD`: Ngày khởi tạo (`20261129`).
  - `<slug>`: Chữ thường không dấu, phân tách bằng dấu gạch ngang `-`, **không khoảng trắng**, không gạch dưới `_`, không chữ hoa.
  - *Ví dụ đúng:* `book-15-20261129-linear-algebra-strang`
  - *Ví dụ sai:* `book-15`, `book-15-20261129-Linear_Algebra - claude`

### 1.2. Tên gói, class và mã nguồn (`src/`)
- Chọn một tiền tố gói ngắn gọn `<pkg>` viết thường liền hoặc gạch ngang (ví dụ: `calcet`, `igm`, `stewartvn`, `ibp`).
- **Entry point:** `src/<pkg>.cls` (nếu là class) hoặc `src/<pkg>.sty` (nếu là package).
- **Mô-đun con:** `src/modules/<pkg>-<chuc-nang>.sty` (ví dụ: `src/modules/igm-boxes.sty`, `src/modules/calcet-math.sty`).
- **Script Lua:** `src/lua/<pkg>-<chuc-nang>.lua` (ví dụ: `src/lua/igm-callout.lua`).
- **Tệp định nghĩa / token / data:** `src/def/<pkg>-<ten>.def` hoặc `.tex` (ví dụ: `src/def/igm-fontprofile-licensed.def`).

### 1.3. Tên tài liệu theo quy trình
| Thư mục | Quy ước đặt tên | Ví dụ |
|---|---|---|
| `plans/` | `plan-XXX_YYYY-MM-DD_<slug>.md` | `plan-001_2026-11-29_master-blueprint.md` |
| `reviews/` | `rev-XXX_YYYY-MM-DD_<slug>.md` | `rev-001_2026-11-29_qa-audit.md` |
| `design/` | `master-spec.md` | `design/master-spec.md` |
| `design/parts/` | `pXX_<slug>.md` hoặc `spec-XX_<slug>.md` | `design/parts/p01_toc.md` |
| `docs/` | `<ten-tai-lieu>.md` (hoặc `.tex`/`.pdf`) | `docs/api-reference.md`, `docs/user-guide.md` |
| `docs/adr/` | `ADR-XXX_<slug>.md` | `docs/adr/ADR-001_lualatex-only.md` |
| `tests/cases/` | `test-<nhom>-<ten>.tex` hoặc `tXX-<ten>.tex` | `tests/cases/test-m1-tokens.tex` |
| `tests/scripts/` | `<dong-tu>_<doi-tuong>.py` / `.ps1` / `.lua` | `tests/scripts/verify_layout.py` |

---

## 2. Cây Thư mục Chuẩn Duy nhất (Không Thêm, Không Bớt)

Mọi dự án **bắt buộc** có chính xác **5 tệp gốc** và **9 thư mục cấp 1** (với **17 thư mục lá** có sẵn `.gitkeep` nếu chưa chứa tệp):

```text
book-XX-YYYYMMDD-<slug>/
├── .git/                              # Kho Git cục bộ (bắt buộc)
├── .gitattributes                     # Chuẩn hóa LF/CRLF và binary
├── .gitignore                         # Bỏ qua build/* (trừ .gitkeep), raw/* (trừ .gitkeep), *.aux, *.log...
├── .latexmkrc                         # Ép -outdir=build và TEXINPUTS/LUAINPUTS vào ./src//
├── CHANGELOG.md                       # Nhật ký thay đổi
├── README.md                          # Tổng quan, cài đặt, hướng dẫn biên dịch nhanh
│
├── src/                               # [1] MÃ NGUỒN CHÍNH
│   ├── <pkg>.cls / <pkg>.sty          # Tệp lớp/gói chính
│   ├── modules/                       # Các mô-đun .sty con
│   ├── lua/                           # Script LuaLaTeX (*.lua)
│   ├── def/                           # Định nghĩa, token, font profile, data (*.def, *.tex)
│   └── assets/                        # Đồ họa, icon, font, ảnh dùng chung của gói
│
├── docs/                              # [2] TÀI LIỆU HƯỚNG DẪN & API
│   └── adr/                           # Architecture Decision Records
│
├── design/                            # [3] ĐẶC TẢ THIẾT KẾ & BẢN VẼ
│   ├── parts/                         # Đặc tả chi tiết từng phần / delta
│   └── layouts/                       # Canvas / mockup thiết kế (.dc.html, canvas.json)
│
├── plans/                             # [4] KẾ HOẠCH TRIỂN KHAI
├── reviews/                           # [5] BÁO CÁO KIỂM TOÁN & ĐÁNH GIÁ (QA)
│
├── examples/                          # [6] TÀI LIỆU MẪU TRÌNH DIỄN
│   ├── parts/                         # Chương/phần tách nhỏ của tài liệu mẫu
│   └── figures/                       # Hình minh họa riêng của tài liệu mẫu
│
├── tests/                             # [7] KIỂM THỬ TỰ ĐỘNG & ĐỐI CHIẾU
│   ├── cases/                         # Tệp .tex / .lvt kiểm thử
│   ├── fixtures/                      # Dữ liệu đầu vào cố định (.json, .tsv, .csv, ảnh test)
│   ├── expected/                      # Baseline PDF/PNG, golden JSON, .tlg đối chiếu
│   └── scripts/                       # Toàn bộ script build/test/audit (.py, .ps1, .sh, build.lua)
│
├── build/                             # [8] ĐẦU RA BIÊN DỊCH TẠM (gitignored, giữ .gitkeep)
└── raw/                               # [9] TÀI LIỆU THAM CHIẾU GỐC (gitignored, giữ .gitkeep)
```

---

## 3. Bảng Ánh xạ: File nào Đặt ở Thư mục nào?

Khi AI cần tạo hoặc lưu một tệp mới, tra cứu bảng dưới đây **trước khi ghi file**:

| Loại tệp / Nội dung | Thư mục bắt buộc | Ghi chú |
|---|---|---|
| `.cls`, `.sty` chính (entry point) | `src/` | Không đặt ở gốc dự án |
| `.sty` mô-đun con | `src/modules/` | Phải được load từ `src/<pkg>.cls` hoặc `.sty` |
| `.lua` dùng trong runtime LaTeX | `src/lua/` | Được `.latexmkrc` tự động thêm vào `LUAINPUTS` |
| `.def`, file token, file dữ liệu LaTeX dùng chung | `src/def/` | Ví dụ font profiles, color tokens, TOC data |
| Logo, icon, background vector dùng bởi gói | `src/assets/` | Không lẫn với ảnh riêng của `examples/` |
| Hướng dẫn sử dụng, API reference, LICENSE | `docs/` | Không tạo thư mục `api/` hay `manuals/` |
| Quyết định kiến trúc (ADR) | `docs/adr/` | — |
| Đặc tả thiết kế tổng thể (Master Spec / SCL) | `design/` | — |
| Đặc tả từng phần / Delta | `design/parts/` | — |
| Canvas thiết kế UI/Layout (`.dc.html`, `canvas.json`) | `design/layouts/` | — |
| Kế hoạch thực thi theo mốc | `plans/` | — |
| Báo cáo QA, audit, đánh giá thiết kế | `reviews/` | Không tạo `qa/` hay `reports/` ở cấp 1 |
| Tài liệu `.tex` trình diễn & `.pdf` thành phẩm đã chốt | `examples/` | Có thể tạo thư mục con `examples/<ten-demo>/` |
| Chương/phần tách nhỏ của tài liệu mẫu | `examples/parts/` | — |
| Ảnh/đồ họa riêng của tài liệu mẫu | `examples/figures/` | — |
| Tệp `.tex`, `.lvt` kiểm thử (unit, regression, negative) | `tests/cases/` | Không tạo `testfiles/` ở cấp 1 |
| Dữ liệu đầu vào giả lập cho test (`.json`, `.tsv`, `.csv`) | `tests/fixtures/` | — |
| Kết quả chuẩn đối chiếu (golden `.json`, `.tlg`, baseline `.pdf`/`.png`) | `tests/expected/` | Không tạo `baselines/` ở cấp 1 |
| Script chạy build/test/lint (`.py`, `.ps1`, `.sh`, `build.lua`) | `tests/scripts/` | Không tạo `tools/` ở cấp 1, không để script ở gốc |
| Toàn bộ `.aux`, `.log`, `.out`, `.fls`, `.fdb_latexmk`, `.pdf` test | `build/` | Tự động sinh, không bao giờ commit |
| PDF sách gốc tham chiếu, ảnh scan, tài liệu ngoài | `raw/` | Không bao giờ commit |

---

## 4. Những Điều Cấm Tuyệt Đối (Anti-Patterns)

1. **CẤM** tạo dự án mới bằng tay từ đầu — phải sao chép từ `_template-book-project/`.
2. **CẤM** thêm bất kỳ tệp nào khác ngoài **5 tệp gốc** (`.gitattributes`, `.gitignore`, `.latexmkrc`, `CHANGELOG.md`, `README.md`) tại gốc dự án.
3. **CẤM** tạo thêm thư mục cấp 1 ngoài **9 thư mục chuẩn** (không tự ý tạo `api/`, `manuals/`, `tools/`, `baselines/`, `testfiles/`, `tmp/`, `original/`, `_backups/`, `archive/`).
4. **CẤM** lưu bản sao lưu thủ công (`*.bak`, `original/`, `_backups/`) — mọi lịch sử phiên bản phải dùng **Git commit & tag**.
5. **CẤM** biên dịch LaTeX mà không đẩy tệp phụ trợ vào `build/` (luôn chạy `latexmk` từ gốc dự án để dùng `.latexmkrc`, hoặc truyền `-output-directory=build`).
6. **CẤM** để rỗng thư mục lá mà không có `.gitkeep`.

---

## 5. Quy trình Khởi tạo Dự án Mới cho AI (Bắt buộc)

Khi người dùng yêu cầu tạo một dự án mới, AI phải thực hiện đúng 4 bước sau:

1. **Sao chép bộ khung chuẩn:**
   ```powershell
   Copy-Item -Recurse "_template-book-project" "book-XX-YYYYMMDD-<slug>"
   ```
2. **Cập nhật thông tin gốc:** Điền tên gói, mô tả, và ghi chú vào `README.md` và `CHANGELOG.md`.
3. **Khởi tạo Git:**
   ```powershell
   Set-Location "book-XX-YYYYMMDD-<slug>"
   git init
   git add -A
   git commit -m "chore: initialize project from canonical template"
   ```
4. **Chạy cổng kiểm định (Verification Gate) trước khi báo cáo hoàn thành:**
   ```powershell
   Set-Location "d:\1. TexLive Wrapper\Style_Sources\Book"
   python tools/check_structure.py
   ```
   Dự án mới **chỉ được coi là hoàn thành** khi `check_structure.py` báo `[PASS]` cho dự án đó.

---

## 6. Công cụ Hỗ trợ tại Thư mục Gốc `Book/`
- `_template-book-project/`: Khuôn mẫu chuẩn chứa sẵn toàn bộ 5 tệp gốc + 17 `.gitkeep`.
- [tools/check_structure.py](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/tools/check_structure.py): Script kiểm tra nghiêm ngặt cấu trúc mọi dự án.
- [tools/package_release.py](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/tools/package_release.py): Script đóng gói phát hành chuẩn `.zip` vào `dist/`.

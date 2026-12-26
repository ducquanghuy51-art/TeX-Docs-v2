# Đề xuất Cấu trúc Thư mục Chuẩn & Lộ trình Chuẩn hóa Dự án LaTeX Book Styles

- **Thư mục gốc:** `d:\1. TexLive Wrapper\Style_Sources\Book`
- **Cơ sở tham chiếu:** [BAO_CAO_CAU_TRUC_DU_AN.md](file:///d:/1.%20TexLive%20Wrapper/Style_Sources/Book/BAO_CAO_CAU_TRUC_DU_AN.md)
- **Ngày lập:** 2026-11-29

---

## 1. Chẩn đoán Hiện trạng từ Kết quả Khảo sát

Từ khảo sát 16 thư mục dự án (~33.820 tệp, ~1,22 GB không tính `Raw`/`raw`), có 6 vấn đề cấu trúc chính cần giải quyết:

1. **Vị trí mã nguồn không đồng nhất:** Mã nguồn `.cls`/`.sty`/`.lua` hiện nằm ở 7 kiểu vị trí khác nhau: gốc dự án (`book-01`, `03`, `05`, `06`, `07`, `09`, `11`), `src/` (`book-08`), `tex/` (`book-11 - claude`), `tex/latex/` (`book-13`), `latex/` (`book-14`), `<tên-gói>/` (`book-10`, `book-12`), hoặc `<tên-gói>-v3.1/` (`book-04`).
2. **Tài liệu phân mảnh & trùng lặp thư mục:** Cùng là tài liệu nhưng chia thành `api/`, `docs/`, `manuals/`, hoặc để rời hàng loạt `.md` ở gốc (`book-02` có 10 tệp `.md` ở gốc; `book-05` có `HuongDan_*.md`, `DanhGia_*.md` ở gốc).
3. **Phình dung lượng do tệp sinh tự động (build artifacts):** Hơn 75% số tệp và dung lượng nằm ở `.aux`, `.log`, `.out`, `.fls`, `.fdb_latexmk`, `.stdout`, `.pubanchors`, `.png` render trang test nằm rải rác trong `build-duplex/`, `build-validation/`, `tests/build/`, `_snapshots/`, `tmp/` (`book-09` chiếm 420,92 MB; `book-11` chiếm 296,18 MB).
4. **Sao lưu thủ công thay cho Git:** Mới chỉ có 4/16 dự án dùng Git (`book-03`, `06`, `08`, `09`). Các dự án khác lưu bản cũ bằng `_backups/`, `original/`, `archive/`, `baselines/` gây trùng lặp mã nguồn.
5. **Quy ước đặt tên thư mục gốc chưa thống nhất:** Lỗi gõ ngày (`book-12-202611277-...`), lệch năm (`book-09-20251126-...`), thiếu slug (`book-14`), hậu tố có khoảng trắng (`- claude`), và thư mục nhánh song song đang rỗng (`book-13 ... - claude`).
6. **Tệp phát hành nằm rời ở gốc:** 8 tệp `.zip`/`.rar` nằm trực tiếp tại `Book/` thay vì nằm trong một thư mục `dist/` hoặc release riêng.

---

## 2. Cấu trúc Thư mục Chuẩn cho Một Dự án Mẫu

Cấu trúc dưới đây được thiết kế theo nguyên tắc **Tách biệt mối quan tâm (Separation of Concerns)**, **tinh gọn (mọi tệp tạm dồn vào `build/`)**, và **tương thích cả `latexmk` lẫn `l3build`**.

### 2.1. Sơ đồ cây thư mục chuẩn (`<project-slug>/`)

```text
book-XX-YYYYMMDD-<slug>/
├── .gitignore                         # Bỏ qua build/, raw/, __pycache__/, *.aux, *.log...
├── .gitattributes                     # Chuẩn hóa LF/CRLF và binary files
├── .latexmkrc                         # Ép -outdir=build và TEXINPUTS trỏ vào src/
├── build.lua                          # (Tùy chọn) Cấu hình l3build nếu đóng gói CTAN/TDS
├── README.md                          # Tổng quan, cài đặt, cách biên dịch nhanh
├── CHANGELOG.md                       # Nhật ký thay đổi theo chuẩn Keep a Changelog
│
├── src/                               # [1] MÃ NGUỒN GÓI / CLASS (duy nhất tại đây)
│   ├── <pkg>.cls                      # Document class (nếu là class sách)
│   ├── <pkg>.sty                      # Package chính / entry point
│   ├── modules/                       # Các mô-đun .sty con (<pkg>-colors.sty, <pkg>-boxes.sty...)
│   ├── lua/                           # Các script LuaLaTeX (*.lua)
│   ├── def/                           # Các tệp cấu hình/token/profile (*.def)
│   └── assets/                        # Đồ họa vector/ảnh dùng chung của gói (logo, icon, pattern)
│
├── docs/                              # [2] TÀI LIỆU NGƯỜI DÙNG & API (gộp api/ + manuals/)
│   ├── user-guide.md                  # Hướng dẫn sử dụng (hoặc user-guide.tex/.pdf)
│   ├── api-reference.md               # Đặc tả lệnh, môi trường, tùy chọn công khai
│   └── adr/                           # Architecture Decision Records (quyết định kỹ thuật)
│
├── design/                            # [3] ĐẶC TẢ THIẾT KẾ & BẢN VẼ
│   ├── master-spec.md                 # Đặc tả tổng hợp (SCL / Master Spec)
│   ├── parts/                         # Các phần đặc tả chi tiết / delta (p01-toc.md, p02-opener.md...)
│   └── layouts/                       # File canvas thiết kế (.dc.html, canvas.json) nếu có
│
├── plans/                             # [4] KẾ HOẠCH TRIỂN KHAI
│   └── plan-001_YYYY-MM-DD_<ten>.md
│
├── reviews/                           # [5] KIỂM TOÁN & ĐÁNH GIÁ CHẤT LƯỢNG (QA)
│   └── rev-001_YYYY-MM-DD_<ten>.md
│
├── examples/                          # [6] TÀI LIỆU MẪU TRÌNH DIỄN
│   ├── showcase.tex                   # File nguồn ví dụ đầy đủ tính năng
│   ├── showcase.pdf                   # PDF thành phẩm đã chốt để xem nhanh
│   ├── parts/                         # Các chương/phần tách nhỏ của showcase
│   └── figures/                       # Hình minh họa riêng của ví dụ
│
├── tests/                             # [7] KIỂM THỬ TỰ ĐỘNG & ĐỐI CHIẾU
│   ├── run.py                         # Entry point chạy toàn bộ test (hoặc run.ps1)
│   ├── cases/                         # Các tệp .tex kiểm thử (tích cực, âm tính, biên)
│   ├── fixtures/                      # Dữ liệu đầu vào cố định (.json, .tsv, ảnh giả lập)
│   ├── expected/                      # Kết quả chuẩn đối chiếu (golden JSON, .tlg)
│   └── scripts/                       # Script kiểm tra (tương phản, layout, hardcode, visual diff)
│
├── build/                             # [8] ĐẦU RA BIÊN DỊCH TẠM (100% bị .gitignore)
│   ├── examples/                      # File phụ trợ khi build showcase
│   └── tests/                         # File .aux, .log, .pdf, .png sinh ra khi chạy test
│
└── raw/                               # [9] TÀI LIỆU THAM CHIẾU GỐC (100% bị .gitignore)
    └── ...                            # PDF sách mẫu gốc, ảnh chụp tham khảo
```

### 2.2. Hai mức áp dụng trên cùng một khung
Để tránh "cồng kềnh" cho các gói nhỏ nhưng vẫn đồng nhất 100% cấu trúc:
- **Mức Tinh gọn (Single-`.sty`):** Dành cho gói đơn giản (`stewartvn`, `olympiadbook`, `cornellnote`, `vnsolmanual`). Chỉ cần dùng `src/<pkg>.sty`, `docs/`, `examples/`, `tests/`, `build/`. Các thư mục chưa dùng (`design/`, `plans/`, `reviews/`, `src/lua/`) **không cần tạo trước**, nhưng khi phát sinh bắt buộc đặt đúng vị trí trên.
- **Mức Đầy đủ (Book Class):** Dành cho dự án tái tạo sách giáo khoa hoàn chỉnh (`calcet`, `publication`, `igcsebook`, `cambridge-math`, `alevelpm1`). Dùng đầy đủ 9 thư mục chuẩn trên.

### 2.3. Quy tắc vàng vận hành
1. **Không để tệp sinh tự động ngoài `build/`:** Mọi lệnh biên dịch (`latexmk`, `lualatex`, `xelatex`) phải cấu hình `-output-directory=build` (hoặc tương đương trong `.latexmkrc`).
2. **Không tạo thư mục `_backups/`, `original/`, `archive/` trong cây làm việc:** Lịch sử phiên bản do **Git** quản lý thông qua commit và tag (ví dụ `git tag v3.0-original`).
3. **Mọi đường dẫn trong `.tex` và script phải tương đối:** Không hardcode đường dẫn tuyệt đối `D:\...`.

---

## 3. Lộ trình Chuẩn hóa Các Thư mục Hiện tại (5 Giai đoạn)

### Giai đoạn 0: Thiết lập Chuẩn & Khuôn mẫu (1 ngày)
- Tạo một thư mục mẫu `_template-book-project/` chứa sẵn `.gitignore`, `.gitattributes`, `.latexmkrc`, `README.md`, và cấu trúc `src/`, `docs/`, `tests/`, `examples/`.
- Chốt quy ước đặt tên thư mục gốc: `book-XX-YYYYMMDD-<slug-viet-thuong-gach-ngang>` (không khoảng trắng, không ký tự đặc biệt).
- Tạo thư mục `dist/` tại gốc `Book/` và di chuyển 8 tệp `.zip`/`.rar` hiện có ở gốc vào `dist/`.

### Giai đoạn 1: Dọn dẹp Tệp rác & Giảm Dung lượng ("Quick Wins")
*Mục tiêu: Giảm >70% dung lượng ổ đĩa và số tệp dư thừa mà không làm thay đổi mã nguồn.*
- Xóa toàn bộ tệp biên dịch tạm (`.aux`, `.log`, `.out`, `.fls`, `.fdb_latexmk`, `.xdv`, `.synctex.gz`, `.stdout`, `.pubanchors`, `.toc`, `.idx`, `.ind`) đang nằm ngoài `build/` tại tất cả 16 dự án.
- Xóa các thư mục tạm như `book-04/tmp/`, `book-02/tmp/`, `*/__pycache__/`.
- Giữ lại tối đa 1–2 tệp `.pdf` thành phẩm ở `examples/`; các `.pdf` và `.png` trung gian của quá trình test chỉ tạo lại khi chạy test vào `build/`.

### Giai đoạn 2: Chuẩn hóa Tên Thư mục & Khởi tạo Git
- **Đổi tên cho đúng quy ước:**
  - `book-09-20251126-calculus-early-transcendental` → kiểm tra lại năm `2025` hay `2026` (`book-09-20261126-...`).
  - `book-12-202611277-cambridge-IGCSE-mathematics-core-and-extended-coursebook` → sửa lỗi dư số `7` thành `book-12-20261127-cambridge-igcse-mathematics`.
  - `book-14` → bổ sung ngày và tên gói: `book-14-20261128-igcsebook`.
  - Các thư mục có khoảng trắng `- claude` (`book-11 ... - claude`, `book-13 ... - claude`): đổi sang dấu gạch ngang (`-claude`), hoặc **xóa `book-13 ... - claude`** nếu xác nhận không còn sử dụng (hiện đang 0 tệp nguồn).
- **Git hóa 12 dự án chưa có `.git/`:** Khởi tạo `git init`, gắn `.gitignore` chuẩn, commit trạng thái hiện tại. Sau khi đã có commit/tag lịch sử, loại bỏ các thư mục sao lưu thủ công (`book-01/original/`, `book-04/vnthptbook-v3.1/original/`, `book-05/_backups/`, `book-08/archive/`, `book-13/archive/`).

### Giai đoạn 3: Di chuyển & Tái cấu trúc Theo 3 Nhóm Dự án
Thực hiện cuốn chiếu từ dễ đến khó, mỗi dự án sau khi di chuyển phải biên dịch thử `examples/` và chạy `tests/` để xác nhận không gãy đường dẫn:

- **Đợt 1 — Nhóm đơn khối & quy mô nhỏ (`book-01`, `book-05`, `book-07`, `book-03`):**
  - Gom `.sty` vào `src/`.
  - Gom `IN_HAI_MAT.md`, `HuongDan_*.md`, `SOLUTION_MANUAL_DOCS.md` vào `docs/`.
  - Gom `DanhGia_*.md` vào `reviews/`.
  - Gom các biến thể `build-duplex/`, `build-reorganize/`, `build-validation/` của `book-01` thành các sub-suite gọn trong `tests/`.
- **Đợt 2 — Nhóm mô-đun vừa (`book-02`, `book-04`, `book-06`, `book-08`, `book-10`, `book-12`, `book-14`):**
  - Đưa mã nguồn từ thư mục con riêng (`alevelpm1/`, `igcse/`, `latex/`, `vnthptbook-v3.1/`) về cấu trúc thống nhất `src/` (hoặc cấu hình `build.lua` trỏ đúng vào `src/`).
  - Gom `api/` và `manuals/` vào `docs/`.
  - Gom 10 tệp `.md` rời ở gốc `book-02` vào `design/`.
  - Cập nhật đường dẫn tương đối trong các script Python/PowerShell (`tests/`, `build-sty.ps1`, `build.ps1`).
- **Đợt 3 — Nhóm quy mô lớn & bộ test phức tạp (`book-09`, `book-11`, `book-11-claude`, `book-13`):**
  - Di chuyển `.cls`, `*.sty`, `*.def` ở gốc (`book-09`, `book-11`) vào `src/`.
  - Gộp `qa/`, `reports/` vào `reviews/` hoặc `build/reports/` tùy loại (báo cáo chốt đưa vào `reviews/`, log chạy tự động đưa vào `build/`).
  - Chạy lại toàn bộ bộ kiểm thử hồi quy (`regress/run.py`, `verify_all.ps1`, `l3build check`) và đối chiếu kết quả trước/sau khi chuyển cấu trúc.

### Giai đoạn 4: Kiểm soát Chất lượng & Đóng gói Tự động
- Viết 1 script kiểm tra cấu trúc tại thư mục gốc (`tools/check_structure.py`) để xác minh: mỗi dự án đều có `README.md`, `.gitignore`, mã nguồn nằm trong `src/`, và không có tệp `.aux`/`.log` lọt ra ngoài `build/`.
- Chuẩn hóa quy trình đóng gói phát hành: mỗi khi chốt phiên bản mới của một gói, xuất file `.zip` chuẩn vào `Book/dist/<pkg>-vX.Y.Z.zip`.

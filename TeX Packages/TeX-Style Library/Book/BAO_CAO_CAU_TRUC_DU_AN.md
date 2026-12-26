# Báo cáo Khảo sát Cấu trúc Thư mục Các Dự án LaTeX Book Styles

- **Thư mục gốc:** `d:\1. TexLive Wrapper\Style_Sources\Book`
- **Ngày khảo sát:** 2026-11-29
- **Phạm vi:** Toàn bộ **16 thư mục dự án con** trong thư mục gốc, **loại trừ** thư mục `Raw/` ở gốc và các thư mục `raw/` bên trong từng dự án (cũng bỏ qua nội bộ `.git/` và `__pycache__/` khi thống kê tệp nguồn).

---

## 1. Tổng quan & Thống kê Toàn Workspace

Thư mục gốc `Book/` là kho lưu trữ và phát triển các gói/lớp LaTeX (`*.sty`, `*.cls`, `*.lua`, `*.def`) mô phỏng và chuẩn hóa thiết kế sách giáo khoa, sách tham khảo, sách lời giải, vở ghi chép Cornell và sách Olympic Toán/Lý quốc tế & Việt Nam.

- **Tổng số dự án con (trừ `Raw`):** 16 thư mục
- **Tổng số tệp (trừ `Raw`/`raw`, `.git`, `__pycache__`):** ~33.820 tệp
- **Tổng số thư mục con:** ~4.000 thư mục
- **Tổng dung lượng (trừ `Raw`/`raw`):** ~1.224,25 MB (~1,20 GB)
- **Tệp nén lưu trữ tại thư mục gốc (8 tệp):**
  - `olympiadbook-design-verification-v3.1.zip`
  - `vncheatsheet.sty.zip`
  - `vncornellnote.sty.zip`
  - `vnmindmap.sty.zip`
  - `vnolympiad.sty.zip`
  - `vnsolutionmanual.sty.zip`
  - `vnthptbook.sty.zip`
  - `vnworksheet.sty.rar`

---

## 2. Bảng Tổng hợp So sánh 16 Dự án

| STT | Thư mục dự án | Class / Package chính | Chủ đề / Mục đích | Tệp | Thư mục con | Dung lượng (MB) | Git | `raw/` nội bộ |
|---:|---|---|---|---:|---:|---:|:---:|:---:|
| 1 | `book-01-20261122-stewart-textbooks` | `stewartvn.sty` | Giáo trình Giải tích phong cách Stewart (tiếng Việt, hỗ trợ in 2 mặt) | 671 | 8 | 24,27 | - | - |
| 2 | `book-02-20261122-pearson-as-textbooks` | `pearson-cp1.cls`, `pearson-cp1.sty`, `modules/cp-*.sty` | Pearson Edexcel AS/A-level Further Mathematics (Core Pure 1) | 1.618 | 136 | 88,10 | - | - |
| 3 | `book-03-20261122-solution-manuals` | `vnsolmanual.sty` | Sách lời giải đề thi Toán THPT (12 TN + 4 Đ/S + 6 TLN, QR vector) | 1.745 | 202 | 122,54 | Có | - |
| 4 | `book-04-20261122-vietnamese-high-school-textbooks` | `vnthptbook.sty` (v3.1) | Sách giáo khoa / chuyên đề Toán THPT Việt Nam | 4.380 | 67 | 82,20 | - | - |
| 5 | `book-05-20261122-olympiad-contest-books` | `olympiadbook.sty` (v2.1) | Sách tuyển tập đề thi & lời giải Olympic | 51 | 2 | 1,74 | - | - |
| 6 | `book-06-20261122-olympiad-topic-books` | `vnolympiad.sty`, `vnolympiad-geo.sty` | Sách chuyên đề Toán Olympic & học thuật tiếng Việt (lõi `expl3`, FastGeo) | 2.192 | 803 | 51,10 | Có | - |
| 7 | `book-07-20261122-cornell-notebooks` | `cornellnote.sty` | Vở ghi chép phương pháp Cornell (lõi `expl3`, tích hợp GeoFast) | 156 | 6 | 4,13 | - | - |
| 8 | `book-08-20261122-university-physics` | `src/pearson_physics_*.sty` | Giáo trình Vật lý Đại học phong cách Pearson (University Physics) | 273 | 24 | 4,93 | Có | - |
| 9 | `book-09-20251126-calculus-early-transcendental` | `calcet.cls`, `calcet-*.sty` | Giáo trình Calculus: Early Transcendentals (18 module `.sty`) | 7.088 | 1.302 | 420,92 | Có | - |
| 10 | `book-10-20261127-a-level-pure-mathematics-1` | `alevelpm1.cls`, `sty/apm-*.sty`, `lua/*.lua` | Sách A-Level Pure Mathematics 1 (LuaLaTeX) | 180 | 17 | 57,74 | - | Có |
| 11 | `book-11-20261127-physics-for-the-ib-diploma` | `publication.cls`, `publication-*.sty/.def` | Sách Physics for the IB Diploma (v0.2.1, hệ thống kiểm toán M1–M7) | 10.817 | 1.237 | 296,18 | - | Có |
| 12 | `book-11-20261127-physics-for-the-ib-diploma - claude` | `tex/ib-physics.cls`, `tex/ibp-*.sty` | Biến thể IB Physics Diploma phát triển song song (`ib-physics.cls`) | 718 | 13 | 19,76 | - | Có |
| 13 | `book-12-202611277-cambridge-IGCSE-mathematics-core-and-extended-coursebook` | `igcse/igcsemath.cls`, `igcse/igcse-*.sty` | Cambridge IGCSE Mathematics Core & Extended Coursebook | 122 | 8 | 3,21 | - | Có |
| 14 | `book-13-20261128-mathematics-for-cambridge-secondary-book-1` | `tex/latex/*`, `build.lua` (`cambridge-math`) | Mathematics for Cambridge Secondary Book 1 (`l3build`, Plan002) | 946 | 57 | 80,98 | - | Có |
| 15 | `book-13-20261128-mathematics-for-cambridge-secondary-book-1 - claude` | *(Chưa có mã nguồn)* | Khung thư mục dự án song song cho Cambridge Secondary Book 1 | 0 | 4 | 0,00 | - | Có |
| 16 | `book-14` | `latex/igcsebook.cls`, `latex/igm-*.sty/.lua` | Class `igcsebook` v1.0 (khuôn đo IGCSE, chỉ biên dịch LuaLaTeX) | 471 | 14 | 26,34 | - | Có |

---

## 3. Phân tích Kiến trúc & Xu hướng Tổ chức Dự án

Qua khảo sát 16 dự án, cấu trúc tổ chức thể hiện rõ **3 giai đoạn tiến hóa**:

1. **Thế hệ 1 — Gói đơn khối (Single-`.sty`)** (`book-01`, `book-04`, `book-05`, `book-07`):
   - Mã nguồn tập trung vào 1 tệp `.sty` chính đặt ở gốc dự án (hoặc trong thư mục phiên bản như `vnthptbook-v3.1/`).
   - Có các thư mục kiểm thử/sao lưu tùy biến (`original/`, `_backups/`, `build-duplex/`, `build-reorganize/`, `build-validation/`).
2. **Thế hệ 2 — Mô-đun hóa & Kiểm thử tự động** (`book-02`, `book-03`, `book-06`, `book-08`):
   - Tách `.cls` + nhiều mô-đun `.sty` theo chức năng (`tokens`, `colors`, `boxes`, `exercises`, `pagestyle`...).
   - Bắt đầu chuẩn hóa bộ thư mục `plans/`, `reviews/`, `api/` hoặc `docs/`, `tests/` (dùng `l3build`, Python, PowerShell để kiểm tra tương phản màu, hiệu năng, hồi quy hình ảnh).
3. **Thế hệ 3 — Quy trình Đặc tả Sách Chuẩn hóa (SCL / Master Blueprint / M1–M7)** (`book-09` đến `book-14`):
   - Phân tách rạch ròi giữa **Đặc tả thiết kế** (`design/` với các tài liệu `SCL`, `Master Spec`, `Delta`), **Kế hoạch triển khai** (`plans/`), **Kiểm toán QA** (`reviews/`, `reports/`), **Mã nguồn** (`tex/`, `latex/`, `alevelpm1/`, `igcse/` hoặc gốc), **Ví dụ trình diễn** (`examples/`), và **Bộ kiểm thử đa engine** (`tests/` chạy cả `LuaLaTeX` / `XeLaTeX` hoặc khóa riêng `LuaLaTeX` + script `.lua`).
   - Lưu ý: Các dự án từ `book-10` đến `book-14` đều có thư mục `raw/` nội bộ chứa tài liệu gốc tham chiếu (đã được loại trừ khỏi thống kê chi tiết theo yêu cầu).

---

## 4. Chi tiết Cấu trúc Từng Dự án

### 4.1. `book-01-20261122-stewart-textbooks`
- **Gói chính:** `stewartvn.sty` — Gói LaTeX phong cách sách giáo khoa Giải tích Stewart tiếng Việt.
- **Thống kê:** 671 tệp | 8 thư mục con | 24,27 MB | Không dùng Git, không có `raw/`.
- **Thành phần chính:** Tập trung vào kiểm chứng in hai mặt (`build-duplex/`), tái cấu trúc mã nguồn (`build-reorganize/`), và kiểm thử hợp lệ/biên (`build-validation/`).

```text
book-01-20261122-stewart-textbooks/
├── IN_HAI_MAT.md                      # Hướng dẫn cấu hình in sách 2 mặt
├── demo_stewartvn.tex                 # Tài liệu demo chính
├── stewartvn.sty                      # Gói style chính (bản hiện hành)
├── original/                          # Bản gốc lưu trữ trước chỉnh sửa
│   ├── demo_stewartvn.tex
│   └── stewartvn.sty
├── build-duplex/                      # Kiểm thử bố cục in 2 mặt (duplex/simplex) & adaptive
│   ├── stewartvn-before-font-calibration.sty
│   ├── stewartvn-before-hardening.sty
│   ├── guard-events.txt, guard-events-off.txt
│   ├── [25 tệp .tex, 26 tệp .pdf, 50 tệp .png, và tệp aux]
├── build-reorganize/                  # Script & snapshot đối chiếu trước/sau tái cấu trúc mã
│   ├── reorganize_source.py, check_reorganization.py
│   ├── result.json, demo_stewartvn.pdf, stewartvn-before.sty
│   ├── before/                        # 16 .pdf + 16 .snapshot.json + guard-events
│   └── after/                         # 16 .pdf + 16 .snapshot.json + guard-events
└── build-validation/                  # Bộ kiểm thử tính hợp lệ & biên (student/teacher/keyonly)
    ├── check_validation.py
    ├── boundary-student.tex/.pdf, boundary-teacher.tex/.pdf, boundary-keyonly.tex/.pdf
    ├── boundary-results.json, invalid-results.json, valid-results.json, result.json
    ├── valid/                         # 15 tệp .pdf kiểm thử hợp lệ
    └── invalid/                       # 53 tệp .tex kiểm thử lỗi cú pháp/ràng buộc
```

---

### 4.2. `book-02-20261122-pearson-as-textbooks`
- **Class / Gói chính:** `pearson-cp1.cls`, `pearson-cp1.sty`, và 8 mô-đun trong `modules/` (`cp-core.sty`, `cp-badges.sty`, `cp-pagestyle.sty`, `cp-chapter.sty`, `cp-boxes.sty`, `cp-example.sty`, `cp-exercise.sty`, `cp-review.sty`).
- **Mục đích:** Tái tạo thiết kế sách *Pearson Edexcel AS and A level Further Mathematics — Core Pure Mathematics Book 1*.
- **Thống kê:** 1.618 tệp | 136 thư mục con | 88,10 MB.

```text
book-02-20261122-pearson-as-textbooks/
├── pearson-cp1.cls, pearson-cp1.sty   # Class & style chính
├── build-sty.ps1                      # Script build gói
├── sample.tex, sample.pdf             # Tài liệu mẫu
├── Pearson-Edexcel-...-Textbook.pdf   # Sách PDF tham chiếu
├── [10 tệp .md đặc tả thiết kế]:
│   ├── PEARSON-REDESIGN-PLAN.md, pearson-cp1-implementation-plan.md
│   ├── COLOR-ROLES.md, FONT-ROLES.md, FONT-SIZE-OPTIONS.md
│   ├── B4-SIZE-COMPARISON.md, SPACING-GEOMETRY.md
│   └── BADGE-ROLES.md, KNOWLEDGE-PANELS.md, CALLOUT-ROLES.md
├── modules/                           # 8 mô-đun .sty (cp-core, cp-badges, cp-boxes, ...)
├── baselines/                         # Lưu trữ các mốc baseline kiểm định
│   ├── 2026-11-05-A1/                 # Bản chụp A1 kèm SHA256SUMS.txt, manifest.json
│   └── 2026-11-05-A4/                 # Bản chụp A4 kèm components/, pagination/, source/
├── designs/
│   └── pearson-editorial-review/      # Canvas thiết kế (.dc.html, canvas.json, DANH-GIA-THIET-KE.md)
├── tests/                             # Bộ kiểm thử & đối chiếu trực quan
├── validation/                        # Báo cáo xác thực (vd: A2-2026-11-05/)
└── tmp/                               # Tệp tạm trong quá trình phát triển
```

---

### 4.3. `book-03-20261122-solution-manuals`
- **Gói chính:** `vnsolmanual.sty` — Gói LaTeX dựng sách lời giải đề thi Toán THPT (cấu trúc 12 trắc nghiệm + 4 Đúng/Sai + 6 trả lời ngắn, banner mã QR vector, ma trận đáp án nhanh).
- **Thống kê:** 1.745 tệp | 202 thư mục con | 122,54 MB | Có `.git/`.

```text
book-03-20261122-solution-manuals/
├── vnsolmanual.sty                    # Gói style chính
├── vnsolmanual-doc.tex                # Tài liệu hướng dẫn gói
├── demo_vnsolmanual.tex, .pdf         # Bản demo hoàn chỉnh
├── build.lua                          # Cấu hình build chuẩn l3build
├── README.md, CHANGELOG.md, LICENSE
├── api/
│   └── SOLUTION_MANUAL_DOCS.md        # Tài liệu API của gói
├── plans/                             # Kế hoạch khắc phục theo từng đợt review
│   ├── 01_2026-11-12_1501_ke-hoach-khac-phuc-van-de-review-01.md
│   ├── 02_2026-11-13_0736_ke-hoach-khac-phuc-ui-ux-review-02.md
│   └── 02-decisions.md
├── reviews/                           # 3 báo cáo đánh giá kỹ thuật & UI/UX
├── testfiles/                         # Tệp kiểm thử l3build (.lvt, .tlg)
├── tests/                             # Kiểm thử tương phản, QR, token, hiệu năng & gallery
│   ├── contrast.py, montage.py, perf.py, qr_test.py, tokenize.py
│   ├── run.ps1, run-neg.ps1, gallery.ps1, tokens.ps1, visual.ps1
│   ├── baseline-pdf/, build/_gallery/
└── build/                             # Đầu ra build của l3build (local/, result/, test/, unpacked/)
```

---

### 4.4. `book-04-20261122-vietnamese-high-school-textbooks`
- **Gói chính:** `vnthptbook.sty` (phiên bản v3.1, kế thừa từ v3.0).
- **Mục đích:** Gói LaTeX soạn sách giáo khoa, tài liệu ôn tập và đề thi THPT Việt Nam (hỗ trợ OMR, phân tích dữ liệu `.vndata`/`.vnsol`, accessibility).
- **Thống kê:** 4.380 tệp | 67 thư mục con | 82,20 MB.

```text
book-04-20261122-vietnamese-high-school-textbooks/
├── tmp/
│   └── review/                        # Ảnh chụp trang PDF phục vụ rà soát (main-*.png, print-*.png)
└── vnthptbook-v3.1/                   # Thư mục dự án chính
    ├── vnthptbook.sty                 # Gói style v3.1
    ├── README.md, FEATURES.md, GUIDE-v3.0.md, changes.diff
    ├── build.ps1, build.sh, build-standalone.py
    ├── [53 tệp .tex, 43 tệp .pdf, 10 tệp .json xác thực]
    ├── checks/                        # Script Python kiểm định tự động
    │   ├── verify-accessibility.py, verify-omr.py
    │   ├── verify-profiles.py, verify-regression.py
    ├── design-review/                 # Lưu vết rà soát thiết kế (baseline-2026-11-07/, back-spine-step2-2026-11-09/)
    ├── original/                      # Lưu trữ vnthptbook-v3.0.sty
    ├── standalone/                    # Bản đóng gói standalone
    └── standalone-check/              # Kiểm thử bản standalone
```

---

### 4.5. `book-05-20261122-olympiad-contest-books`
- **Gói chính:** `olympiadbook.sty` (v2.1).
- **Mục đích:** Soạn thảo sách tuyển tập đề thi Olympic, tự động tách/quản lý gợi ý (`-hint*.tex`), lời giải (`-sol*.tex`), và ghi chú (`-note*.tex`).
- **Thống kê:** 51 tệp | 2 thư mục con | 1,74 MB.

```text
book-05-20261122-olympiad-contest-books/
├── olympiadbook.sty                   # Gói style chính (v2.1)
├── main.tex, main.pdf, main_preview.pdf
├── .latexmkrc                         # Cấu hình biên dịch latexmk
├── [25 tệp mảnh tự sinh/liên kết]: main-ob-X-Y-{hint,sol,note}Z.tex
├── CHANGELOG.md, HuongDan_olympiadbook.md
├── DanhGia_olympiadbook_2026-11-09_0952.md
├── DanhGiaLai_olympiadbook_2026-11-09_1223.md
├── _backups/                          # 8 bản sao lưu olympiadbook.sty.bak-2026-11-09*
└── tests/
    └── run_tests.py                   # Script chạy kiểm thử
```

---

### 4.6. `book-06-20261122-olympiad-topic-books`
- **Gói chính:** `vnolympiad.sty` (v3.0.0-beta, lõi `expl3`), `vnolympiad-geo.sty` (tích hợp backend hình học FastGeo / TikZ).
- **Mục đích:** Soạn chuyên đề Toán Olympic & học thuật tiếng Việt (Computer Modern / Latin Modern, mã hóa T5).
- **Thống kê:** 2.192 tệp | 803 thư mục con | 51,10 MB | Có `.git/`.

```text
book-06-20261122-olympiad-topic-books/
├── vnolympiad.sty, vnolympiad-geo.sty
├── demo_vnolympiad.tex, demo_vnolympiad.pdf
├── README.md, CHANGELOG.md, .gitattributes, .gitignore
├── docs/                              # API_REFERENCE.md, compat-geo.md, geo-migration.md, geo-quickstart.md
├── plans/                             # plan-001 (upgrade), plan-002 (fastgeo integration)
├── reviews/                           # rev-001 đến rev-006 (kiến trúc, UI, domain, fastgeo)
├── tools/                             # Công cụ hỗ trợ phát triển
└── tests/
    ├── run_tests.py, expected-red.txt, known-issues.txt
    └── build/                         # Kết quả build trên lualatex/, xelatex/, pdflatex/ (>30 test case)
```

---

### 4.7. `book-07-20261122-cornell-notebooks`
- **Gói chính:** `cornellnote.sty`.
- **Mục đích:** Tạo vở ghi chép theo phương pháp Cornell (cột Cue, vùng Notes, vùng Summary, lưới chấm dot-grid, xuất flashcard Anki `.csv`, quickcheck registry `.cnk`, tương thích GeoFast).
- **Thống kê:** 156 tệp | 6 thư mục con | 4,13 MB.

```text
book-07-20261122-cornell-notebooks/
├── cornellnote.sty
├── demo_cornellnote.tex, demo_cornellnote.pdf
├── docs/
│   └── cornellnote-api-reference.md
├── examples/
│   ├── example-001_2026-11-17_cornellnote-standalone-showcase.tex/.pdf
│   └── example-002_2026-11-17_cornellnote-geofast-integration.tex/.pdf
├── plans/                             # 4 kế hoạch (Phase 1 expl3, Phase 2 perf/print, Phase 3 ecosystem, GeoFast)
├── reviews/                           # rev-001 (package audit), rev-002 (geofast compatibility)
└── tests/
    ├── [17 tệp .tex, 16 .pdf, .csv Anki, .cnk registry]
    └── geofast/                       # Bộ kiểm thử tương thích GeoFast (run-verification.ps1, t00..t05)
```

---

### 4.8. `book-08-20261122-university-physics`
- **Gói chính:** Bộ 4 mô-đun trong `src/`: `pearson_physics_tokens.sty`, `pearson_physics_pages.sty`, `pearson_physics_components.sty`, `pearson_physics_vectors.sty`.
- **Mục đích:** Hệ thống thiết kế giáo trình Vật lý Đại học phong cách Pearson (*University Physics*).
- **Thống kê:** 273 tệp | 24 thư mục con | 4,93 MB | Có `.git/`.

```text
book-08-20261122-university-physics/
├── .gitattributes, .gitignore
├── src/                               # 4 tệp .sty lõi
├── api/                               # README.md, pearson-physics-api-reference.md
├── design/                            # 12 tài liệu đặc tả từng thành phần (TOC, Opener, Boxes, Vector, Summary...)
├── plans/                             # plan-001 đến plan-004 + thư mục adr/
├── reviews/                           # reviews_00 đến reviews_05 + baseline/, checklists/
├── demos/                             # demo_01_2026-11-22_full-package-commands.tex/.pdf
├── examples/                          # Showcase hoàn chỉnh
├── tests/                             # Bộ kiểm thử chất lượng & hồi quy
├── tools/                             # Công cụ phụ trợ
└── archive/                           # Lưu trữ các mốc pre-plan-003, with-plan-003, reference-outputs (kèm 16 hình .tikz)
```

---

### 4.9. `book-09-20251126-calculus-early-transcendental`
- **Class / Gói chính:** `calcet.cls` và 18 mô-đun `calcet-*.sty` (`boxes`, `compat`, `counters`, `exercises`, `floats`, `fonts`, `frontmatter`, `graphics`, `helpers`, `hierarchy`, `icons`, `layout`, `math`, `opener`, `pagestyles`, `primitives`, `toc`, `tokens`).
- **Mục đích:** Tái tạo thiết kế sách giáo trình Giải tích (*Calculus: Early Transcendentals*).
- **Thống kê:** 7.088 tệp | 1.302 thư mục con | 420,92 MB (lớn nhất về dung lượng) | Có `.git/`.

```text
book-09-20251126-calculus-early-transcendental/
├── calcet.cls                         # Class chính
├── [18 tệp calcet-*.sty]              # 18 mô-đun chức năng
├── design/                            # master_spec_scl_phan1..7.md & master_spec_scl_tong_hop.md
├── plans/                             # blueprint_cls_calculus_et.md
├── docs/                              # frozen-api-M1..M7.md, QA-audit-2026-11-26.md, REMEDIATION-PLAN, adr/
├── examples/
│   └── example-01-20261127-full-feature-demo/
│       ├── main.tex/.pdf, main-screen.pdf, main-nosolutions.pdf, main-crop.pdf, demo-vietnamese.tex/.pdf
│       ├── build.ps1, README.md, parts/ (front, chapter1, chapter2, appendix), figures/ (make_figures.py, .png)
└── tests/
    ├── [23 tệp .tex, 22 .pdf, check_hardcode.py/.sh, check-m2.py, check-m3.py, visual-qa.md]
    ├── baseline/                      # 14 PDF chuẩn đối chiếu
    ├── hardcases/                     # 10 tình huống biên (h1..h10)
    ├── probes/                        # 78 tệp .tex thăm dò tính năng (p01..p78)
    ├── regress/                       # Bộ regression tự động (run.py, checks.py, pdflib.py, golden.json)
    ├── _build/                        # Kết quả biên dịch song song lua/ và xe/ (111 tệp mỗi engine)
    └── _snapshots/                    # 7 mốc snapshot đối chiếu (b0, b1a, base12, final12, five, lead1, lead2)
```

---

### 4.10. `book-10-20261127-a-level-pure-mathematics-1`
- **Class / Gói chính:** `alevelpm1/alevelpm1.cls`, 13 tệp `alevelpm1/sty/apm-*.sty`, và 3 script `alevelpm1/lua/apm-*.lua`.
- **Mục đích:** Tái tạo thiết kế sách *A-Level Pure Mathematics 1*.
- **Thống kê:** 180 tệp | 17 thư mục con | 57,74 MB | Có `raw/` nội bộ (đã bỏ qua).

```text
book-10-20261127-a-level-pure-mathematics-1/
├── alevelpm1/                         # Thư mục gói LaTeX chính
│   ├── alevelpm1.cls, .latexmkrc
│   ├── sty/                           # 13 mô-đun apm-*.sty (backmatter, boxes, checklist, compat, exercises, figures, fonts, headings, math, page, text, toc, tokens)
│   ├── lua/                           # apm-dumptokens.lua, apm-metrics.lua, apm-noff.lua
│   ├── assets/                        # chapter-placeholder.jpg
│   ├── docs/                          # README.md, ADR.md, CHANGELOG.md, DoD.md, M1..M7-notes.md
│   ├── tests/                         # apm-demo.tex + 10 tệp test-m1..m7-*.tex
│   └── build/                         # 26 tệp .pdf biên dịch, metrics.json, m3-diff.png
├── design/                            # alevel_pm1_phan1..4.md, master_blueprint_pha3A/3B.md
├── plans/                             # plan-001_2026-11-27_alevel_pm1_master_implementation_blueprint.md
├── api/, examples/, manuals/, reviews/# Thư mục cấu trúc chuẩn (hiện đang rỗng hoặc tối giản)
└── raw/                               # (bỏ qua theo yêu cầu)
```

---

### 4.11. `book-11-20261127-physics-for-the-ib-diploma`
- **Class / Gói chính:** `publication.cls`, `publication-core.sty`, 20 mô-đun `publication-*.sty`, và 4 tệp định nghĩa `publication-*.def`.
- **Mục đích:** Lớp LaTeX *Publication for IB Physics* (phiên bản ứng viên `0.2.1` sau kiểm toán M1–M7), dựng mục lục, phần mở đầu, trang chương, panel sư phạm, câu hỏi thi, đáp án, glossary, index.
- **Thống kê:** 10.817 tệp | 1.237 thư mục con | 296,18 MB | Có `raw/` nội bộ (đã bỏ qua).

```text
book-11-20261127-physics-for-the-ib-diploma/
├── publication.cls, publication-core.sty, README.md
├── [20 tệp publication-*.sty]: ack, answers, boxes, captions, colors, exam, features, floats, fonts, geometry, glossary, graphics, headings, index, intro, lists, math, pagestyles, prose, refs, spacing, toc, validation
├── [4 tệp .def]: publication-tokens.def, publication-graph.def, publication-panel-local.def, publication-feature-panel.def, publication-answer-packing.def, publication-exam-objects.def
├── design/                            # 10 đặc tả CMS_P01..P10_SCL_v1..v10.md
├── plans/                             # plan-001 (MIBEP Implementation Plan), plan-002 (M1-M7 remediation)
├── reviews/                           # rev-001_20261128_forensic-m1-m7-audit-traceability.md
├── api/                               # publication-api.md
├── assets/, config/, fixtures/, handoff/, qa/, reports/, examples/, manuals/
├── tests/                             # Bộ kiểm thử quy mô lớn (hàng trăm tệp .tex/.pdf/.pubanchors/.csv/.json)
├── build/                             # Kết quả biên dịch & kiểm chứng
└── raw/                               # (bỏ qua theo yêu cầu)
```

---

### 4.12. `book-11-20261127-physics-for-the-ib-diploma - claude`
- **Class / Gói chính:** `tex/ib-physics.cls` và 21 mô-đun `tex/ibp-*.sty` (`answers`, `boxes`, `captions`, `colors`, `core`, `figures`, `fonts`, `geometry`, `headings`, `lists`, `math`, `pagestyle`, `spacing`, `tables`...).
- **Mục đích:** Phiên bản triển khai độc lập/song song cho *Physics for the IB Diploma*.
- **Thống kê:** 718 tệp | 13 thư mục con | 19,76 MB | Có `raw/` nội bộ (đã bỏ qua).

```text
book-11-20261127-physics-for-the-ib-diploma - claude/
├── tex/
│   ├── ib-physics.cls
│   └── [21 tệp ibp-*.sty]
├── design/                            # IB_Physics_Master_Blueprint.md, Deviation_Report.md, Part01..Part07.md
├── examples/
│   ├── ib-sample.tex, build/ib-sample.pdf
│   └── example-01-20261129-tich-phan/ # Ví dụ tiếng Việt (Tích phân) + latexmkrc + build/
├── tests/
│   ├── [54 script .py kiểm tra hành vi từng thành phần]
│   ├── margin_expect.json, report_intro.md
│   ├── pages/                         # 144 tệp .tex kiểm thử từng trang/hành vi
│   └── build/                         # 148 tệp .pdf + overlay .png + report/*.jsonl
├── manuals/, plans/, reviews/         # Thư mục chờ/để trống
└── raw/                               # (bỏ qua theo yêu cầu)
```

---

### 4.13. `book-12-202611277-cambridge-IGCSE-mathematics-core-and-extended-coursebook`
- **Class / Gói chính:** `igcse/igcsemath.cls`, 18 tệp `igcse/igcse-*.sty`, và `igcse/igcse-sidenotes.lua`.
- **Mục đích:** Tái tạo thiết kế sách *Cambridge IGCSE Mathematics Core and Extended Coursebook*.
- **Thống kê:** 122 tệp | 8 thư mục con | 3,21 MB | Có `raw/` nội bộ (đã bỏ qua).

```text
book-12-202611277-cambridge-IGCSE-mathematics-core-and-extended-coursebook/
├── design/                            # igcse_math_phan1..5.md & MASTER_BLUEPRINT_pha3A/3B.md
├── plans/                             # plan_001_2026-11-27_igcse_math_MASTER_IMPLEMENTATION_PLAN.md
├── igcse/                             # Thư mục mã nguồn chính
│   ├── igcsemath.cls, igcse-sidenotes.lua, README.md
│   ├── [18 tệp igcse-*.sty]           # art, body, boxes, boxes-we, colors, counters, fonts, frontmatter, geometry, lists, pagestyles, questions...
│   ├── assets/                        # artlib.py, gen_corner.py, gen_header.py, headermesh.py, tonegrids.py + out/ (37 .pdf đồ họa)
│   ├── data/                          # ack-data.tex, toc-data.tex
│   └── tests/                         # 21 script audit_*.py, 22 tệp .tex, compare_baseline.json, exceptions.json, reference.json, out/trial-chapter.pdf
└── raw/                               # (bỏ qua theo yêu cầu)
```

---

### 4.14. `book-13-20261128-mathematics-for-cambridge-secondary-book-1`
- **Gói chính:** `cambridge-math` (`tex/latex/`, cấu hình qua `build.lua` và `MANIFEST.md` của `l3build`).
- **Mục đích:** Thiết kế sách *Mathematics for Cambridge Secondary Book 1* (đã chuyển từ kiến trúc `legacy-plan001` sang `plan002` với hệ thống truy vết SSOT).
- **Thống kê:** 946 tệp | 57 thư mục con | 80,98 MB | Có `raw/` nội bộ (đã bỏ qua).

```text
book-13-20261128-mathematics-for-cambridge-secondary-book-1/
├── build.lua, MANIFEST.md
├── tex/latex/                         # Mã nguồn LaTeX chuẩn TDS
├── config/                            # groundtruth.tex
├── data/                              # theme-map.tex, fixture-map.tsv, assets-manifest.tsv, fixtures/
├── assets/                            # m4-sample.png, raw-opener-ch1-000.png
├── design/                            # Part_01..Part_07_SCL_v1..v7.md
├── plans/                             # plan_001 (Blueprint Execution), plan_002 (Remediation)
├── docs/                              # decisions.md, traceability.tsv, interface-snapshots/
├── reviews/                           # rev_001_20261128_Red_Team_QA_Audit_Cambridge_Mathematics_Book1.md
├── reports/                           # m1..m6-verification.md, qa-final.md, traceability-final.tsv, visual-diff/
├── scripts/                           # audit-trace.py, audit-ssot.py, visual-diff.py
├── examples/                          # example_001_20261128_Full_Showcase_Linear_Graphs_and_Geometry/
├── tests/                             # ~30 tệp test_*.tex & test-*.tex (tích cực & âm tính), expected/, fixtures/
├── build/                             # verification_report.md, 8 script verify_*.ps1, fixtures_{lualatex,xelatex}/, m1..m7_{lualatex,xelatex,neg}/
├── archive/legacy-plan001/            # Lưu trữ cambridge-math.cls + 19 tệp cambridge-*.sty cũ
└── raw/                               # (bỏ qua theo yêu cầu)
```

---

### 4.15. `book-13-20261128-mathematics-for-cambridge-secondary-book-1 - claude`
- **Mục đích:** Khung thư mục dự án song song cho *Mathematics for Cambridge Secondary Book 1*.
- **Thống kê:** 0 tệp (ngoài `raw/`) | 4 thư mục con | 0,00 MB.

```text
book-13-20261128-mathematics-for-cambridge-secondary-book-1 - claude/
├── design/                            # (trống)
├── examples/                          # (trống)
├── plans/                             # (trống)
├── reviews/                           # (trống)
└── raw/                               # (bỏ qua theo yêu cầu — chứa 8 tệp PDF tham chiếu)
```

---

### 4.16. `book-14`
- **Class / Gói chính:** `latex/igcsebook.cls` (v1.0), 24 tệp `latex/igm-*.sty`, 4 mô-đun Lua (`igm-callout.lua`, `igm-coverage.lua`, `igm-exercise.lua`, `igm-lines.lua`), và 2 font profile (`igm-fontprofile-licensed.def`, `igm-fontprofile-substitute.def`).
- **Mục đích:** Class LaTeX soạn sách toán theo khuôn đo từ một sách IGCSE, **chỉ hỗ trợ LuaLaTeX** (TeX Live 2025, tự động báo lỗi nếu dùng XeLaTeX/pdfLaTeX).
- **Thống kê:** 471 tệp | 14 thư mục con | 26,34 MB | Có `raw/` nội bộ (đã bỏ qua).

```text
book-14/
├── design/                            # 17 tài liệu design_01..19 (TOC, Topic-pages, Chapter, Index, Delta & SCL-v5..v12 checkpoints)
├── plans/                             # design_07 (Implementation-blueprint.md), design_10 (Implementation-blueprint-v2.md)
├── examples/
│   └── example_01_2026-11-28_full-package-showcase/
│       ├── showcase.tex, showcase.pdf, make_assets.py, README.md
│       └── art/                       # 13 PDF vector + 6 ảnh PNG minh họa tự tạo
├── latex/                             # Thư mục mã nguồn & kiểm thử chính
│   ├── igcsebook.cls, latexmkrc, README.md
│   ├── [24 tệp igm-*.sty]             # boxes, callout, chapter, compat, coverage, draw, fonts, furniture, investigation, layout, math, text...
│   ├── igm-callout.lua, igm-coverage.lua, igm-exercise.lua, igm-lines.lua
│   ├── igm-fontprofile-licensed.def, igm-fontprofile-substitute.def
│   ├── tools/                         # igm-index.lua
│   └── tests/                         # QA-report.md, report-m2b-prototype.md, 15 script .py, 16 .tex, test-m6-sort.lua, assets/, expected/, build/ (42 .pdf)
└── raw/                               # (bỏ qua theo yêu cầu)
```

# Báo cáo Khảo sát Vét cạn Cấu trúc Thư mục Các Dự án

- **Thư mục gốc:** `d:\1. TexLive Wrapper\Style_Sources\Book`
- **Thời điểm khảo sát:** 2026-11-29T03:43:24.590Z
- **Phạm vi:** Vét cạn 100% thư mục con và tệp tin (không rút gọn, không bỏ sót), **loại trừ** `Raw/` ở gốc và `raw/`, `.git/`, `__pycache__/` bên trong các dự án.

---

## 1. Tổng quan Toàn Cục

- **Tổng số thư mục con cấp 1 (trừ `Raw`):** 17 thư mục (14 dự án `book-*` và 3 thư mục hạ tầng: `_template-book-project`, `dist`, `tools`)
- **Tổng số tệp tại thư mục gốc:** 2 tệp (`BAO_CAO_CAU_TRUC_DU_AN.md` (31.18 KB), `CHUAN_HOA_CAU_TRUC_DU_AN.md` (12.37 KB))
- **Tổng số tệp trong các thư mục con:** 8,342 tệp
- **Tổng số thư mục con (từ cấp 2 trở xuống):** 2,645 thư mục
- **Tổng dung lượng (trừ `Raw`/`raw`, `.git`):** 194.96 MB

---

## 2. Bảng Tổng hợp So sánh Toàn bộ Thư mục Con

| STT | Tên thư mục | Số tệp | Số thư mục con | Dung lượng (MB) | Git | `raw/` nội bộ |
|---:|---|---:|---:|---:|:---:|:---:|
| 1 | `_template-book-project` | 5 | 19 | 0.00 | - | Có |
| 2 | `book-01-20261122-stewart-textbooks` | 145 | 12 | 2.28 | clean | - |
| 3 | `book-02-20261122-pearson-as-textbooks` | 925 | 139 | 58.62 | clean | Có |
| 4 | `book-03-20261122-solution-manuals` | 422 | 204 | 21.80 | clean | - |
| 5 | `book-04-20261122-vietnamese-high-school-textbooks` | 3,484 | 68 | 63.33 | clean | - |
| 6 | `book-05-20261122-olympiad-contest-books` | 38 | 6 | 0.47 | clean | - |
| 7 | `book-06-20261122-olympiad-topic-books` | 703 | 806 | 7.37 | clean | - |
| 8 | `book-07-20261122-cornell-notebooks` | 73 | 8 | 2.78 | clean | - |
| 9 | `book-08-20261122-university-physics` | 195 | 16 | 2.76 | clean | - |
| 10 | `book-09-20261126-calculus-early-transcendental` | 1,756 | 1,305 | 7.48 | clean | - |
| 11 | `book-10-20261127-a-level-pure-mathematics-1` | 63 | 16 | 1.95 | clean | Có |
| 12 | `book-11-20261127-physics-for-the-ib-diploma - claude` | 260 | 14 | 2.27 | clean | Có |
| 13 | `book-12-20261127-cambridge-igcse-mathematics` | 123 | 11 | 3.17 | clean | Có |
| 14 | `book-13-20261128-mathematics-for-cambridge-secondary-book-1-claude` | 2 | 4 | 0.00 | clean | Có |
| 15 | `book-14-20261128-igcsebook` | 138 | 17 | 12.69 | clean | Có |
| 16 | `dist` | 8 | 0 | 8.00 | - | - |
| 17 | `tools` | 2 | 0 | 0.00 | - | - |

---

## 3. Cây Thư mục Vét cạn Chi tiết Từng Thư mục

### 3.1. `_template-book-project`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\_template-book-project`
- **Thống kê:** 5 tệp | 19 thư mục con | 0.00 MB | Git: `Không` | `raw/` nội bộ: Có (đã bỏ qua)
- **Phân bố phần mở rộng:** `(no-ext)`: 3, `.md`: 2

```text
_template-book-project/
├── build/
├── design/
│   ├── layouts/
│   └── parts/
├── docs/
│   └── adr/
├── examples/
├── plans/
├── raw/ [bỏ qua theo yêu cầu: raw]
├── reviews/
├── src/
│   ├── assets/
│   ├── def/
│   ├── lua/
│   └── modules/
├── tests/
│   ├── cases/
│   ├── expected/
│   ├── fixtures/
│   └── scripts/
├── .gitattributes
├── .gitignore
├── .latexmkrc
├── CHANGELOG.md
└── README.md
```

### 3.2. `book-01-20261122-stewart-textbooks`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\book-01-20261122-stewart-textbooks`
- **Thống kê:** 145 tệp | 12 thư mục con | 2.28 MB | Git: `clean` | `raw/` nội bộ: Không
- **Phân bố phần mở rộng:** `.tex`: 82, `.json`: 37, `.txt`: 8, `.sty`: 5, `.pdf`: 5, `(no-ext)`: 3, `.py`: 3, `.md`: 2

```text
book-01-20261122-stewart-textbooks/
├── .git/ [bỏ qua nội bộ Git]
├── build/
├── docs/
│   └── IN_HAI_MAT.md
├── examples/
│   └── demo_stewartvn.tex
├── src/
│   └── stewartvn.sty
├── tests/
│   ├── duplex/
│   │   ├── adaptive-solutions.tex
│   │   ├── alignment-duplex.tex
│   │   ├── alignment-simplex.tex
│   │   ├── book-chapter.tex
│   │   ├── book-continuous.tex
│   │   ├── book-keyonly.tex
│   │   ├── book-section.tex
│   │   ├── book-teacher.tex
│   │   ├── duplex-check.tex
│   │   ├── duplex-openany.tex
│   │   ├── flow-headings.tex
│   │   ├── flow-teacher.tex
│   │   ├── font-calibration-test.tex
│   │   ├── font-roles.tex
│   │   ├── guard-events-off.txt
│   │   ├── guard-events.txt
│   │   ├── harden-even-start.tex
│   │   ├── harden-long.tex
│   │   ├── harden-teacher.tex
│   │   ├── harden-trial-off.tex
│   │   ├── harden-trial.tex
│   │   ├── header-duplex.tex
│   │   ├── header-simplex.tex
│   │   ├── kiem-tra-co-chu.tex
│   │   ├── page-units.tex
│   │   ├── review-edge-cases.tex
│   │   ├── simplex-check.tex
│   │   ├── stewartvn-before-font-calibration.sty
│   │   └── stewartvn-before-hardening.sty
│   ├── reorganize/
│   │   ├── after/
│   │   │   ├── adaptive-solutions.snapshot.json
│   │   │   ├── alignment-duplex.snapshot.json
│   │   │   ├── alignment-simplex.snapshot.json
│   │   │   ├── book-chapter.snapshot.json
│   │   │   ├── book-continuous.snapshot.json
│   │   │   ├── book-keyonly.snapshot.json
│   │   │   ├── book-section.snapshot.json
│   │   │   ├── book-teacher.snapshot.json
│   │   │   ├── demo_stewartvn.snapshot.json
│   │   │   ├── font-calibration-test.snapshot.json
│   │   │   ├── guard-events-off.txt
│   │   │   ├── guard-events.txt
│   │   │   ├── harden-even-start.snapshot.json
│   │   │   ├── harden-long.snapshot.json
│   │   │   ├── harden-teacher.snapshot.json
│   │   │   ├── harden-trial-off.snapshot.json
│   │   │   ├── harden-trial.snapshot.json
│   │   │   └── review-edge-cases.snapshot.json
│   │   ├── before/
│   │   │   ├── adaptive-solutions.snapshot.json
│   │   │   ├── alignment-duplex.snapshot.json
│   │   │   ├── alignment-simplex.snapshot.json
│   │   │   ├── book-chapter.snapshot.json
│   │   │   ├── book-continuous.snapshot.json
│   │   │   ├── book-keyonly.snapshot.json
│   │   │   ├── book-section.snapshot.json
│   │   │   ├── book-teacher.snapshot.json
│   │   │   ├── demo_stewartvn.snapshot.json
│   │   │   ├── font-calibration-test.snapshot.json
│   │   │   ├── guard-events-off.txt
│   │   │   ├── guard-events.txt
│   │   │   ├── harden-even-start.snapshot.json
│   │   │   ├── harden-long.snapshot.json
│   │   │   ├── harden-teacher.snapshot.json
│   │   │   ├── harden-trial-off.snapshot.json
│   │   │   ├── harden-trial.snapshot.json
│   │   │   └── review-edge-cases.snapshot.json
│   │   ├── check_reorganization.py
│   │   ├── demo_stewartvn.pdf
│   │   ├── reorganize_source.py
│   │   ├── result.json
│   │   └── stewartvn-before.sty
│   └── validation/
│       ├── invalid/
│       │   ├── align-bad.tex
│       │   ├── bbt-coefficient.tex
│       │   ├── bbt-sign.tex
│       │   ├── bbt-width.tex
│       │   ├── bbt-x-count.tex
│       │   ├── bbt-y-count.tex
│       │   ├── binding-negative.tex
│       │   ├── essay-icon.tex
│       │   ├── font-bad.tex
│       │   ├── font-leading.tex
│       │   ├── font-zero.tex
│       │   ├── gap-negative.tex
│       │   ├── graph-bool.tex
│       │   ├── graph-number.tex
│       │   ├── graph-range.tex
│       │   ├── graph-ticks.tex
│       │   ├── graph-unit.tex
│       │   ├── grid-no-width.tex
│       │   ├── grid-too-narrow.tex
│       │   ├── icon-name.tex
│       │   ├── icon-scale.tex
│       │   ├── inner-negative.tex
│       │   ├── inner-nounit.tex
│       │   ├── level-example.tex
│       │   ├── level-question.tex
│       │   ├── margin-height.tex
│       │   ├── mcq-duplicate.tex
│       │   ├── mcq-empty.tex
│       │   ├── mcq-marker-only.tex
│       │   ├── mcq-missing.tex
│       │   ├── mcq-none.tex
│       │   ├── mcq-two.tex
│       │   ├── mode.tex
│       │   ├── model-field.tex
│       │   ├── outer-small.tex
│       │   ├── project-height.tex
│       │   ├── ratio-negative.tex
│       │   ├── ratio-one.tex
│       │   ├── ratio-sum.tex
│       │   ├── saq-comma.tex
│       │   ├── saq-empty.tex
│       │   ├── saq-letters.tex
│       │   ├── saq-long-negative.tex
│       │   ├── saq-long.tex
│       │   ├── saq-minus.tex
│       │   ├── saq-plus.tex
│       │   ├── saq-point.tex
│       │   ├── score-negative.tex
│       │   ├── score-text.tex
│       │   ├── tf-duplicate.tex
│       │   ├── tf-empty.tex
│       │   ├── tf-missing.tex
│       │   └── theme.tex
│       ├── valid/
│       │   ├── guard-events-off.txt
│       │   └── guard-events.txt
│       ├── boundary-keyonly.pdf
│       ├── boundary-keyonly.tex
│       ├── boundary-results.json
│       ├── boundary-student.pdf
│       ├── boundary-student.tex
│       ├── boundary-teacher.pdf
│       ├── boundary-teacher.tex
│       ├── check_validation.py
│       ├── demo_stewartvn.pdf
│       ├── invalid-results.json
│       ├── result.json
│       ├── stewartvn-before.sty
│       └── valid-results.json
├── .gitattributes
├── .gitignore
├── .latexmkrc
└── README.md
```

### 3.3. `book-02-20261122-pearson-as-textbooks`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\book-02-20261122-pearson-as-textbooks`
- **Thống kê:** 925 tệp | 139 thư mục con | 58.62 MB | Git: `clean` | `raw/` nội bộ: Có (đã bỏ qua)
- **Phân bố phần mở rộng:** `.png`: 435, `.txt`: 181, `.pdf`: 79, `.json`: 63, `.tex`: 48, `.sty`: 37, `.md`: 32, `.py`: 26, `(no-ext)`: 11, `.html`: 5, `.cls`: 4, `.otf`: 3, `.ps1`: 1

```text
book-02-20261122-pearson-as-textbooks/
├── .git/ [bỏ qua nội bộ Git]
├── baselines/
│   ├── 2026-11-05-A1/
│   │   ├── modules/
│   │   │   ├── cp-badges.sty
│   │   │   ├── cp-boxes.sty
│   │   │   ├── cp-chapter.sty
│   │   │   ├── cp-core.sty
│   │   │   ├── cp-example.sty
│   │   │   ├── cp-exercise.sty
│   │   │   ├── cp-pagestyle.sty
│   │   │   └── cp-review.sty
│   │   ├── manifest.json
│   │   ├── pearson-cp1.cls
│   │   ├── pearson-cp1.sty
│   │   ├── README.md
│   │   ├── sample.pdf
│   │   ├── sample.tex
│   │   └── SHA256SUMS.txt
│   └── 2026-11-05-A4/
│       ├── components/
│       │   ├── color/
│       │   │   ├── page-01.png
│       │   │   ├── page-02.png
│       │   │   ├── page-03.png
│       │   │   ├── page-04.png
│       │   │   ├── page-05.png
│       │   │   ├── page-06.png
│       │   │   ├── page-07.png
│       │   │   ├── page-08.png
│       │   │   └── page-09.png
│       │   ├── gray/
│       │   │   ├── page-01.png
│       │   │   ├── page-02.png
│       │   │   ├── page-03.png
│       │   │   ├── page-04.png
│       │   │   ├── page-05.png
│       │   │   ├── page-06.png
│       │   │   ├── page-07.png
│       │   │   ├── page-08.png
│       │   │   └── page-09.png
│       │   ├── spreads/
│       │   │   ├── spread-1.png
│       │   │   ├── spread-2-3.png
│       │   │   ├── spread-4-5.png
│       │   │   ├── spread-6-7.png
│       │   │   └── spread-8-9.png
│       │   ├── components.pdf
│       │   ├── contact-color-01.png
│       │   ├── contact-gray-01.png
│       │   └── final.console.txt
│       ├── pagination/
│       │   ├── color/
│       │   │   ├── page-01.png
│       │   │   ├── page-02.png
│       │   │   ├── page-03.png
│       │   │   ├── page-04.png
│       │   │   ├── page-05.png
│       │   │   ├── page-06.png
│       │   │   ├── page-07.png
│       │   │   ├── page-08.png
│       │   │   ├── page-09.png
│       │   │   ├── page-10.png
│       │   │   ├── page-11.png
│       │   │   ├── page-12.png
│       │   │   ├── page-13.png
│       │   │   ├── page-14.png
│       │   │   ├── page-15.png
│       │   │   ├── page-16.png
│       │   │   ├── page-17.png
│       │   │   ├── page-18.png
│       │   │   ├── page-19.png
│       │   │   └── page-20.png
│       │   ├── gray/
│       │   │   ├── page-01.png
│       │   │   ├── page-02.png
│       │   │   ├── page-03.png
│       │   │   ├── page-04.png
│       │   │   ├── page-05.png
│       │   │   ├── page-06.png
│       │   │   ├── page-07.png
│       │   │   ├── page-08.png
│       │   │   ├── page-09.png
│       │   │   ├── page-10.png
│       │   │   ├── page-11.png
│       │   │   ├── page-12.png
│       │   │   ├── page-13.png
│       │   │   ├── page-14.png
│       │   │   ├── page-15.png
│       │   │   ├── page-16.png
│       │   │   ├── page-17.png
│       │   │   ├── page-18.png
│       │   │   ├── page-19.png
│       │   │   └── page-20.png
│       │   ├── spreads/
│       │   │   ├── spread-1.png
│       │   │   ├── spread-10-11.png
│       │   │   ├── spread-12-13.png
│       │   │   ├── spread-14-15.png
│       │   │   ├── spread-16-17.png
│       │   │   ├── spread-18-19.png
│       │   │   ├── spread-2-3.png
│       │   │   ├── spread-20.png
│       │   │   ├── spread-4-5.png
│       │   │   ├── spread-6-7.png
│       │   │   └── spread-8-9.png
│       │   ├── contact-color-01.png
│       │   ├── contact-color-02.png
│       │   ├── contact-color-03.png
│       │   ├── contact-gray-01.png
│       │   ├── contact-gray-02.png
│       │   ├── contact-gray-03.png
│       │   ├── final.console.txt
│       │   └── pagination.pdf
│       ├── source/
│       │   ├── modules/
│       │   │   ├── cp-badges.sty
│       │   │   ├── cp-boxes.sty
│       │   │   ├── cp-chapter.sty
│       │   │   ├── cp-core.sty
│       │   │   ├── cp-example.sty
│       │   │   ├── cp-exercise.sty
│       │   │   ├── cp-pagestyle.sty
│       │   │   └── cp-review.sty
│       │   ├── tests/
│       │   │   └── visual/
│       │   │       ├── fixtures/
│       │   │       │   ├── provenance.json
│       │   │       │   ├── sample-body.tex
│       │   │       │   └── shared-content.tex
│       │   │       ├── A3-NOTES.md
│       │   │       ├── build.py
│       │   │       ├── capture-baseline.py
│       │   │       ├── components.tex
│       │   │       ├── pagination.tex
│       │   │       ├── prepare-fixtures.py
│       │   │       └── README.md
│       │   ├── pearson-cp1.cls
│       │   ├── pearson-cp1.sty
│       │   ├── sample.pdf
│       │   └── sample.tex
│       ├── A3-coverage-observations.json
│       ├── build-result.json
│       ├── diagnostics.json
│       ├── gallery.md
│       ├── inventory.json
│       ├── manifest.json
│       ├── quality-review.md
│       ├── README.md
│       ├── review.json
│       └── verification.json
├── build/
├── design/
│   ├── layouts/
│   │   └── pearson-editorial-review/
│   │       ├── history/
│   │       │   ├── objects/
│   │       │   │   ├── 2afbbe88f5d5557a37dd18c2814b858f221e96e4dde7501e4a21056995b4dd09
│   │       │   │   ├── 3c55011c7acc984e6db6e77ca6e634cf10943c411d0e21a9f0a327c947b10500
│   │       │   │   ├── 5102c40cd00893abda8c58402a0aae77ceac6cb79cee9f21b73d7a03b43d2b68
│   │       │   │   ├── 5f28fd8af6bc8d4cb55777023bed088e8dbfad36c4e21d194ed7140b50c7f44e
│   │       │   │   ├── 729993ca97af482ed26992cfd935e910fd0d2ebcb55eceaab27bd9d11cc5c439
│   │       │   │   ├── 7d09a41ee5b846b793185548a938fb3df8647a7f1b79a9bfd574ca34ab1f2d11
│   │       │   │   └── d6dda9756497a62f8ecaf6f475e57099778b1a159ecb381db3b6d54ae9018180
│   │       │   └── index.json
│   │       ├── project/
│   │       │   ├── assets/
│   │       │   │   ├── 04c680519739db4d2f11df9d250c4697.png
│   │       │   │   ├── 5c68543f7fc63222a399f7e387a768e2.png
│   │       │   │   ├── 6ae1a09d5a940367b7aaaa91ee8bd8a2.otf
│   │       │   │   ├── 7b7db1eec95b333157c7777af4476361.png
│   │       │   │   ├── b170162835f4efc288886dd4231406dc.otf
│   │       │   │   ├── c505fa4d42771e41ee3c726faa2643d7.png
│   │       │   │   ├── e5ce42b4fe826b7ea4c0874359decf0b.otf
│   │       │   │   └── index.json
│   │       │   ├── canvas.json
│   │       │   ├── Chapter.dc.html
│   │       │   ├── DANH-GIA-THIET-KE.md
│   │       │   ├── Lesson.dc.html
│   │       │   ├── Main.dc.html
│   │       │   ├── Openers.dc.html
│   │       │   └── Summary.dc.html
│   │       ├── .artifact-server.json
│   │       └── .gitignore
│   ├── B4-SIZE-COMPARISON.md
│   ├── BADGE-ROLES.md
│   ├── CALLOUT-ROLES.md
│   ├── COLOR-ROLES.md
│   ├── FONT-ROLES.md
│   ├── FONT-SIZE-OPTIONS.md
│   ├── KNOWLEDGE-PANELS.md
│   └── SPACING-GEOMETRY.md
├── examples/
│   ├── sample.pdf
│   └── sample.tex
├── plans/
│   ├── pearson-cp1-implementation-plan.md
│   └── PEARSON-REDESIGN-PLAN.md
├── raw/ [bỏ qua theo yêu cầu: raw]
├── reviews/
│   └── validation/
│       ├── A2-2026-11-05/
│       │   ├── modules/
│       │   │   ├── cp-badges.sty
│       │   │   ├── cp-boxes.sty
│       │   │   ├── cp-chapter.sty
│       │   │   ├── cp-core.sty
│       │   │   ├── cp-example.sty
│       │   │   ├── cp-exercise.sty
│       │   │   ├── cp-pagestyle.sty
│       │   │   └── cp-review.sty
│       │   ├── build-result.json
│       │   ├── contact-sheet.png
│       │   ├── input-manifest.json
│       │   ├── pass-1.console.txt
│       │   ├── pass-2.console.txt
│       │   ├── pass-3.console.txt
│       │   ├── pdf-comparison.json
│       │   ├── pearson-cp1.cls
│       │   ├── pearson-cp1.sty
│       │   ├── README.md
│       │   ├── run-a2.py
│       │   ├── sample.pdf
│       │   └── sample.tex
│       ├── A3-2026-11-05/
│       │   ├── components/
│       │   │   ├── components.pdf
│       │   │   ├── contact-01.png
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── pagination/
│       │   │   ├── contact-01.png
│       │   │   ├── contact-02.png
│       │   │   ├── contact-03.png
│       │   │   ├── detail-03.png
│       │   │   ├── detail-04.png
│       │   │   ├── detail-05.png
│       │   │   ├── detail-11.png
│       │   │   ├── detail-17.png
│       │   │   ├── detail-19.png
│       │   │   ├── pagination.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── build-result.json
│       │   ├── coverage-observations.json
│       │   └── README.md
│       ├── B1-2026-11-05/
│       │   ├── components/
│       │   │   ├── components.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── pagination/
│       │   │   ├── pagination.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── build-result.json
│       │   ├── comparison-to-A4.json
│       │   └── README.md
│       ├── B2-2026-11-05/
│       │   ├── components/
│       │   │   ├── color/
│       │   │   │   ├── page-01.png
│       │   │   │   ├── page-02.png
│       │   │   │   ├── page-03.png
│       │   │   │   ├── page-04.png
│       │   │   │   ├── page-05.png
│       │   │   │   ├── page-06.png
│       │   │   │   ├── page-07.png
│       │   │   │   ├── page-08.png
│       │   │   │   └── page-09.png
│       │   │   ├── gray/
│       │   │   │   ├── page-01.png
│       │   │   │   ├── page-02.png
│       │   │   │   ├── page-03.png
│       │   │   │   ├── page-04.png
│       │   │   │   ├── page-05.png
│       │   │   │   ├── page-06.png
│       │   │   │   ├── page-07.png
│       │   │   │   ├── page-08.png
│       │   │   │   └── page-09.png
│       │   │   ├── components.pdf
│       │   │   ├── contact-color-01.png
│       │   │   ├── contact-gray-01.png
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── pagination/
│       │   │   ├── color/
│       │   │   │   ├── page-01.png
│       │   │   │   ├── page-02.png
│       │   │   │   ├── page-03.png
│       │   │   │   ├── page-04.png
│       │   │   │   ├── page-05.png
│       │   │   │   ├── page-06.png
│       │   │   │   ├── page-07.png
│       │   │   │   ├── page-08.png
│       │   │   │   ├── page-09.png
│       │   │   │   ├── page-10.png
│       │   │   │   ├── page-11.png
│       │   │   │   ├── page-12.png
│       │   │   │   ├── page-13.png
│       │   │   │   ├── page-14.png
│       │   │   │   ├── page-15.png
│       │   │   │   ├── page-16.png
│       │   │   │   ├── page-17.png
│       │   │   │   ├── page-18.png
│       │   │   │   ├── page-19.png
│       │   │   │   └── page-20.png
│       │   │   ├── gray/
│       │   │   │   ├── page-01.png
│       │   │   │   ├── page-02.png
│       │   │   │   ├── page-03.png
│       │   │   │   ├── page-04.png
│       │   │   │   ├── page-05.png
│       │   │   │   ├── page-06.png
│       │   │   │   ├── page-07.png
│       │   │   │   ├── page-08.png
│       │   │   │   ├── page-09.png
│       │   │   │   ├── page-10.png
│       │   │   │   ├── page-11.png
│       │   │   │   ├── page-12.png
│       │   │   │   ├── page-13.png
│       │   │   │   ├── page-14.png
│       │   │   │   ├── page-15.png
│       │   │   │   ├── page-16.png
│       │   │   │   ├── page-17.png
│       │   │   │   ├── page-18.png
│       │   │   │   ├── page-19.png
│       │   │   │   └── page-20.png
│       │   │   ├── contact-color-01.png
│       │   │   ├── contact-color-02.png
│       │   │   ├── contact-color-03.png
│       │   │   ├── contact-gray-01.png
│       │   │   ├── contact-gray-02.png
│       │   │   ├── contact-gray-03.png
│       │   │   ├── pagination.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── build-result.json
│       │   ├── contrast.json
│       │   ├── final-source-sha256.json
│       │   ├── layout-comparison.json
│       │   ├── module-sync.json
│       │   ├── README.md
│       │   ├── review-color.pdf
│       │   ├── review-color.png
│       │   ├── review-color.tex
│       │   ├── sample-and-option-check.json
│       │   ├── sample-page-02.png
│       │   └── sample-page-05.png
│       ├── B3-2026-11-05/
│       │   ├── before/
│       │   │   └── sample.pdf
│       │   ├── components/
│       │   │   ├── color/
│       │   │   │   ├── page-01.png
│       │   │   │   ├── page-02.png
│       │   │   │   ├── page-03.png
│       │   │   │   ├── page-04.png
│       │   │   │   ├── page-05.png
│       │   │   │   ├── page-06.png
│       │   │   │   ├── page-07.png
│       │   │   │   ├── page-08.png
│       │   │   │   └── page-09.png
│       │   │   ├── gray/
│       │   │   │   ├── page-01.png
│       │   │   │   ├── page-02.png
│       │   │   │   ├── page-03.png
│       │   │   │   ├── page-04.png
│       │   │   │   ├── page-05.png
│       │   │   │   ├── page-06.png
│       │   │   │   ├── page-07.png
│       │   │   │   ├── page-08.png
│       │   │   │   └── page-09.png
│       │   │   ├── components.pdf
│       │   │   ├── contact-color-01.png
│       │   │   ├── contact-gray-01.png
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── pagination/
│       │   │   ├── color/
│       │   │   │   ├── page-01.png
│       │   │   │   ├── page-02.png
│       │   │   │   ├── page-03.png
│       │   │   │   ├── page-04.png
│       │   │   │   ├── page-05.png
│       │   │   │   ├── page-06.png
│       │   │   │   ├── page-07.png
│       │   │   │   ├── page-08.png
│       │   │   │   ├── page-09.png
│       │   │   │   ├── page-10.png
│       │   │   │   ├── page-11.png
│       │   │   │   ├── page-12.png
│       │   │   │   ├── page-13.png
│       │   │   │   ├── page-14.png
│       │   │   │   ├── page-15.png
│       │   │   │   ├── page-16.png
│       │   │   │   ├── page-17.png
│       │   │   │   ├── page-18.png
│       │   │   │   ├── page-19.png
│       │   │   │   └── page-20.png
│       │   │   ├── gray/
│       │   │   │   ├── page-01.png
│       │   │   │   ├── page-02.png
│       │   │   │   ├── page-03.png
│       │   │   │   ├── page-04.png
│       │   │   │   ├── page-05.png
│       │   │   │   ├── page-06.png
│       │   │   │   ├── page-07.png
│       │   │   │   ├── page-08.png
│       │   │   │   ├── page-09.png
│       │   │   │   ├── page-10.png
│       │   │   │   ├── page-11.png
│       │   │   │   ├── page-12.png
│       │   │   │   ├── page-13.png
│       │   │   │   ├── page-14.png
│       │   │   │   ├── page-15.png
│       │   │   │   ├── page-16.png
│       │   │   │   ├── page-17.png
│       │   │   │   ├── page-18.png
│       │   │   │   ├── page-19.png
│       │   │   │   └── page-20.png
│       │   │   ├── contact-color-01.png
│       │   │   ├── contact-color-02.png
│       │   │   ├── contact-color-03.png
│       │   │   ├── contact-gray-01.png
│       │   │   ├── contact-gray-02.png
│       │   │   ├── contact-gray-03.png
│       │   │   ├── pagination.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── typography/
│       │   │   ├── color/
│       │   │   │   └── page-01.png
│       │   │   ├── gray/
│       │   │   │   └── page-01.png
│       │   │   ├── contact-color-01.png
│       │   │   ├── contact-gray-01.png
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   ├── pass-3.console.txt
│       │   │   └── typography.pdf
│       │   ├── build-result.json
│       │   ├── final-source-sha256.json
│       │   ├── font-evidence.json
│       │   ├── module-sync.json
│       │   ├── README.md
│       │   ├── sample-build.json
│       │   ├── sample-match.json
│       │   ├── sample-page-02.png
│       │   ├── sample-pass-1.console.txt
│       │   ├── sample-pass-2.console.txt
│       │   └── update-sample.py
│       ├── B4-2026-11-05/
│       │   ├── 10p5/
│       │   │   ├── components/
│       │   │   │   ├── color/
│       │   │   │   │   ├── page-01.png
│       │   │   │   │   ├── page-02.png
│       │   │   │   │   ├── page-03.png
│       │   │   │   │   ├── page-04.png
│       │   │   │   │   ├── page-05.png
│       │   │   │   │   ├── page-06.png
│       │   │   │   │   ├── page-07.png
│       │   │   │   │   ├── page-08.png
│       │   │   │   │   ├── page-09.png
│       │   │   │   │   └── page-10.png
│       │   │   │   ├── components.pdf
│       │   │   │   ├── contact-color-01.png
│       │   │   │   ├── contact-color-02.png
│       │   │   │   ├── contact-gray-01.png
│       │   │   │   ├── contact-gray-02.png
│       │   │   │   ├── driver.tex
│       │   │   │   ├── pass-1.console.txt
│       │   │   │   ├── pass-2.console.txt
│       │   │   │   └── pass-3.console.txt
│       │   │   ├── pagination/
│       │   │   │   ├── color/
│       │   │   │   │   ├── page-01.png
│       │   │   │   │   ├── page-02.png
│       │   │   │   │   ├── page-03.png
│       │   │   │   │   ├── page-04.png
│       │   │   │   │   ├── page-05.png
│       │   │   │   │   ├── page-06.png
│       │   │   │   │   ├── page-07.png
│       │   │   │   │   ├── page-08.png
│       │   │   │   │   ├── page-09.png
│       │   │   │   │   ├── page-10.png
│       │   │   │   │   ├── page-11.png
│       │   │   │   │   ├── page-12.png
│       │   │   │   │   ├── page-13.png
│       │   │   │   │   ├── page-14.png
│       │   │   │   │   ├── page-15.png
│       │   │   │   │   ├── page-16.png
│       │   │   │   │   ├── page-17.png
│       │   │   │   │   ├── page-18.png
│       │   │   │   │   ├── page-19.png
│       │   │   │   │   └── page-20.png
│       │   │   │   ├── contact-color-01.png
│       │   │   │   ├── contact-color-02.png
│       │   │   │   ├── contact-color-03.png
│       │   │   │   ├── contact-gray-01.png
│       │   │   │   ├── contact-gray-02.png
│       │   │   │   ├── contact-gray-03.png
│       │   │   │   ├── driver.tex
│       │   │   │   ├── pagination.pdf
│       │   │   │   ├── pass-1.console.txt
│       │   │   │   ├── pass-2.console.txt
│       │   │   │   └── pass-3.console.txt
│       │   │   └── typography/
│       │   │       ├── color/
│       │   │       │   └── page-01.png
│       │   │       ├── contact-color-01.png
│       │   │       ├── contact-gray-01.png
│       │   │       ├── driver.tex
│       │   │       ├── pass-1.console.txt
│       │   │       ├── pass-2.console.txt
│       │   │       ├── pass-3.console.txt
│       │   │       └── typography.pdf
│       │   ├── 11/
│       │   │   ├── components/
│       │   │   │   ├── color/
│       │   │   │   │   ├── page-01.png
│       │   │   │   │   ├── page-02.png
│       │   │   │   │   ├── page-03.png
│       │   │   │   │   ├── page-04.png
│       │   │   │   │   ├── page-05.png
│       │   │   │   │   ├── page-06.png
│       │   │   │   │   ├── page-07.png
│       │   │   │   │   ├── page-08.png
│       │   │   │   │   ├── page-09.png
│       │   │   │   │   ├── page-10.png
│       │   │   │   │   └── page-11.png
│       │   │   │   ├── components.pdf
│       │   │   │   ├── contact-color-01.png
│       │   │   │   ├── contact-color-02.png
│       │   │   │   ├── contact-gray-01.png
│       │   │   │   ├── contact-gray-02.png
│       │   │   │   ├── driver.tex
│       │   │   │   ├── pass-1.console.txt
│       │   │   │   ├── pass-2.console.txt
│       │   │   │   └── pass-3.console.txt
│       │   │   ├── pagination/
│       │   │   │   ├── color/
│       │   │   │   │   ├── page-01.png
│       │   │   │   │   ├── page-02.png
│       │   │   │   │   ├── page-03.png
│       │   │   │   │   ├── page-04.png
│       │   │   │   │   ├── page-05.png
│       │   │   │   │   ├── page-06.png
│       │   │   │   │   ├── page-07.png
│       │   │   │   │   ├── page-08.png
│       │   │   │   │   ├── page-09.png
│       │   │   │   │   ├── page-10.png
│       │   │   │   │   ├── page-11.png
│       │   │   │   │   ├── page-12.png
│       │   │   │   │   ├── page-13.png
│       │   │   │   │   ├── page-14.png
│       │   │   │   │   ├── page-15.png
│       │   │   │   │   ├── page-16.png
│       │   │   │   │   ├── page-17.png
│       │   │   │   │   ├── page-18.png
│       │   │   │   │   ├── page-19.png
│       │   │   │   │   └── page-20.png
│       │   │   │   ├── contact-color-01.png
│       │   │   │   ├── contact-color-02.png
│       │   │   │   ├── contact-color-03.png
│       │   │   │   ├── contact-gray-01.png
│       │   │   │   ├── contact-gray-02.png
│       │   │   │   ├── contact-gray-03.png
│       │   │   │   ├── driver.tex
│       │   │   │   ├── pagination.pdf
│       │   │   │   ├── pass-1.console.txt
│       │   │   │   ├── pass-2.console.txt
│       │   │   │   └── pass-3.console.txt
│       │   │   └── typography/
│       │   │       ├── color/
│       │   │       │   └── page-01.png
│       │   │       ├── contact-color-01.png
│       │   │       ├── contact-gray-01.png
│       │   │       ├── driver.tex
│       │   │       ├── pass-1.console.txt
│       │   │       ├── pass-2.console.txt
│       │   │       ├── pass-3.console.txt
│       │   │       └── typography.pdf
│       │   ├── 12/
│       │   │   ├── components/
│       │   │   │   ├── color/
│       │   │   │   │   ├── page-01.png
│       │   │   │   │   ├── page-02.png
│       │   │   │   │   ├── page-03.png
│       │   │   │   │   ├── page-04.png
│       │   │   │   │   ├── page-05.png
│       │   │   │   │   ├── page-06.png
│       │   │   │   │   ├── page-07.png
│       │   │   │   │   ├── page-08.png
│       │   │   │   │   ├── page-09.png
│       │   │   │   │   ├── page-10.png
│       │   │   │   │   └── page-11.png
│       │   │   │   ├── components.pdf
│       │   │   │   ├── contact-color-01.png
│       │   │   │   ├── contact-color-02.png
│       │   │   │   ├── contact-gray-01.png
│       │   │   │   ├── contact-gray-02.png
│       │   │   │   ├── driver.tex
│       │   │   │   ├── pass-1.console.txt
│       │   │   │   ├── pass-2.console.txt
│       │   │   │   └── pass-3.console.txt
│       │   │   ├── pagination/
│       │   │   │   ├── color/
│       │   │   │   │   ├── page-01.png
│       │   │   │   │   ├── page-02.png
│       │   │   │   │   ├── page-03.png
│       │   │   │   │   ├── page-04.png
│       │   │   │   │   ├── page-05.png
│       │   │   │   │   ├── page-06.png
│       │   │   │   │   ├── page-07.png
│       │   │   │   │   ├── page-08.png
│       │   │   │   │   ├── page-09.png
│       │   │   │   │   ├── page-10.png
│       │   │   │   │   ├── page-11.png
│       │   │   │   │   ├── page-12.png
│       │   │   │   │   ├── page-13.png
│       │   │   │   │   ├── page-14.png
│       │   │   │   │   ├── page-15.png
│       │   │   │   │   ├── page-16.png
│       │   │   │   │   ├── page-17.png
│       │   │   │   │   ├── page-18.png
│       │   │   │   │   ├── page-19.png
│       │   │   │   │   └── page-20.png
│       │   │   │   ├── contact-color-01.png
│       │   │   │   ├── contact-color-02.png
│       │   │   │   ├── contact-color-03.png
│       │   │   │   ├── contact-gray-01.png
│       │   │   │   ├── contact-gray-02.png
│       │   │   │   ├── contact-gray-03.png
│       │   │   │   ├── driver.tex
│       │   │   │   ├── pagination.pdf
│       │   │   │   ├── pass-1.console.txt
│       │   │   │   ├── pass-2.console.txt
│       │   │   │   └── pass-3.console.txt
│       │   │   └── typography/
│       │   │       ├── color/
│       │   │       │   └── page-01.png
│       │   │       ├── contact-color-01.png
│       │   │       ├── contact-gray-01.png
│       │   │       ├── driver.tex
│       │   │       ├── pass-1.console.txt
│       │   │       ├── pass-2.console.txt
│       │   │       ├── pass-3.console.txt
│       │   │       └── typography.pdf
│       │   ├── build-result.json
│       │   ├── comparison.json
│       │   ├── final-verification.json
│       │   ├── reading-comparison.png
│       │   └── README.md
│       ├── B5-2026-11-05/
│       │   ├── before/
│       │   │   └── sample.pdf
│       │   ├── components/
│       │   │   ├── components.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── options/
│       │   │   ├── cls-10/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── cls-10p5/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── cls-11/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── cls-12/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── cls-a4-review/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── cls-default/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── cls-invalid/
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── cls-key-10p5/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── cls-last-alias/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── cls-last-key/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── components-class/
│       │   │   │   ├── components-class.pdf
│       │   │   │   ├── driver.tex
│       │   │   │   ├── pass-1.console.txt
│       │   │   │   ├── pass-2.console.txt
│       │   │   │   └── pass-3.console.txt
│       │   │   ├── sty-10/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── sty-10p5/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── sty-11/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── sty-12/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── sty-a4-review/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── sty-book11-default/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── sty-book12-default/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── sty-default/
│       │   │   │   ├── check.pdf
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   ├── sty-invalid/
│       │   │   │   ├── console.txt
│       │   │   │   └── driver.tex
│       │   │   └── results.json
│       │   ├── pagination/
│       │   │   ├── pagination.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── profile-smoke/
│       │   │   ├── driver.tex
│       │   │   └── profile-smoke.pdf
│       │   ├── typography/
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   ├── pass-3.console.txt
│       │   │   └── typography.pdf
│       │   ├── build-result.json
│       │   ├── comparison-to-B4.json
│       │   ├── entry-point-parity.json
│       │   ├── final-source-sha256.json
│       │   ├── module-sync.json
│       │   ├── README.md
│       │   ├── sample-build.json
│       │   ├── sample-match.json
│       │   ├── sample-page-02.png
│       │   ├── sample-page-05.png
│       │   ├── sample-page-09.png
│       │   ├── sample-page-10.png
│       │   ├── sample-pass-1.console.txt
│       │   ├── sample-pass-2.console.txt
│       │   ├── sample-pass-3.console.txt
│       │   └── update-sample.py
│       ├── B6-2026-11-05/
│       │   ├── components/
│       │   │   ├── components.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── pagination/
│       │   │   ├── pagination.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── typography/
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   ├── pass-3.console.txt
│       │   │   └── typography.pdf
│       │   ├── before.pdf
│       │   ├── build-result.json
│       │   ├── comparison-to-B5.json
│       │   ├── README.md
│       │   ├── sample-build.json
│       │   ├── sample-page-02.png
│       │   ├── sample-page-05.png
│       │   ├── sample-page-09.png
│       │   ├── sample-page-10.png
│       │   ├── sample-pass-1.console.txt
│       │   ├── update-sample.py
│       │   └── verify.py
│       ├── C1-2026-11-05/
│       │   ├── components/
│       │   │   ├── components.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── pagination/
│       │   │   ├── pagination.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── section-headings/
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   ├── pass-3.console.txt
│       │   │   └── section-headings.pdf
│       │   ├── typography/
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   ├── pass-3.console.txt
│       │   │   └── typography.pdf
│       │   ├── before.pdf
│       │   ├── build-result.json
│       │   ├── check-headings.py
│       │   ├── heading-checks.json
│       │   ├── headings-page-01.png
│       │   ├── headings-page-03.png
│       │   ├── headings-page-05.png
│       │   ├── p06-after-gray.png
│       │   ├── p06-after.png
│       │   ├── p06-before.png
│       │   ├── p06-page.png
│       │   ├── README.md
│       │   ├── sample-build.json
│       │   ├── sample-page-02.png
│       │   ├── sample-pass-1.console.txt
│       │   ├── sample-pass-2.console.txt
│       │   └── update-sample.py
│       ├── C2-2026-11-05/
│       │   ├── components/
│       │   │   ├── components.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── labels/
│       │   │   ├── labels.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── pagination/
│       │   │   ├── pagination.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── section-headings/
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   ├── pass-3.console.txt
│       │   │   └── section-headings.pdf
│       │   ├── typography/
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   ├── pass-3.console.txt
│       │   │   └── typography.pdf
│       │   ├── before.pdf
│       │   ├── build-result.json
│       │   ├── check-headings.py
│       │   ├── check-labels.py
│       │   ├── heading-checks.json
│       │   ├── headings-page-01.png
│       │   ├── headings-page-03.png
│       │   ├── headings-page-05.png
│       │   ├── label-checks.json
│       │   ├── labels-color.png
│       │   ├── labels-gray.png
│       │   ├── p06-after-gray.png
│       │   ├── p06-after.png
│       │   ├── p06-before.png
│       │   ├── README.md
│       │   ├── sample-build.json
│       │   ├── sample-page-02-gray.png
│       │   ├── sample-page-02.png
│       │   ├── sample-page-08-gray.png
│       │   ├── sample-page-08.png
│       │   ├── sample-page-09-gray.png
│       │   ├── sample-page-09.png
│       │   ├── sample-pass-1.console.txt
│       │   └── update-sample.py
│       ├── C3-2026-11-05/
│       │   ├── components/
│       │   │   ├── components.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── knowledge/
│       │   │   ├── knowledge.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── labels/
│       │   │   ├── labels.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── pagination/
│       │   │   ├── pagination.pdf
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   └── pass-3.console.txt
│       │   ├── section-headings/
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   ├── pass-3.console.txt
│       │   │   └── section-headings.pdf
│       │   ├── typography/
│       │   │   ├── pass-1.console.txt
│       │   │   ├── pass-2.console.txt
│       │   │   ├── pass-3.console.txt
│       │   │   └── typography.pdf
│       │   ├── before.pdf
│       │   ├── build-result.json
│       │   ├── check-headings.py
│       │   ├── check-knowledge.py
│       │   ├── heading-checks.json
│       │   ├── headings-page-01.png
│       │   ├── headings-page-03.png
│       │   ├── headings-page-05.png
│       │   ├── knowledge-checks.json
│       │   ├── knowledge-gray.png
│       │   ├── knowledge-page-01.png
│       │   ├── knowledge-page-02.png
│       │   ├── knowledge-page-04.png
│       │   ├── p06-after-gray.png
│       │   ├── p06-after.png
│       │   ├── p06-before.png
│       │   ├── README.md
│       │   ├── sample-before-page-02.png
│       │   ├── sample-build.json
│       │   ├── sample-page-02-gray.png
│       │   ├── sample-page-02.png
│       │   ├── sample-pass-1.console.txt
│       │   ├── sample-pass-2.console.txt
│       │   ├── sample-pass-3.console.txt
│       │   └── update-sample.py
│       └── C4-2026-11-07/
│           ├── callouts/
│           │   ├── callouts.pdf
│           │   ├── pass-1.console.txt
│           │   ├── pass-2.console.txt
│           │   └── pass-3.console.txt
│           ├── components/
│           │   ├── components.pdf
│           │   ├── pass-1.console.txt
│           │   ├── pass-2.console.txt
│           │   └── pass-3.console.txt
│           ├── knowledge/
│           │   ├── knowledge.pdf
│           │   ├── pass-1.console.txt
│           │   ├── pass-2.console.txt
│           │   └── pass-3.console.txt
│           ├── labels/
│           │   ├── labels.pdf
│           │   ├── pass-1.console.txt
│           │   ├── pass-2.console.txt
│           │   └── pass-3.console.txt
│           ├── pagination/
│           │   ├── pagination.pdf
│           │   ├── pass-1.console.txt
│           │   ├── pass-2.console.txt
│           │   └── pass-3.console.txt
│           ├── section-headings/
│           │   ├── pass-1.console.txt
│           │   ├── pass-2.console.txt
│           │   ├── pass-3.console.txt
│           │   └── section-headings.pdf
│           ├── typography/
│           │   ├── pass-1.console.txt
│           │   ├── pass-2.console.txt
│           │   ├── pass-3.console.txt
│           │   └── typography.pdf
│           ├── before.pdf
│           ├── build-result.json
│           ├── callout-checks.json
│           ├── callouts-page-01-gray.png
│           ├── callouts-page-01.png
│           ├── callouts-page-02-gray.png
│           ├── callouts-page-02.png
│           ├── callouts-page-03-gray.png
│           ├── callouts-page-03.png
│           ├── check-callouts.py
│           ├── check-headings.py
│           ├── check-knowledge.py
│           ├── heading-checks.json
│           ├── headings-page-01.png
│           ├── headings-page-03.png
│           ├── headings-page-05.png
│           ├── knowledge-checks.json
│           ├── knowledge-gray.png
│           ├── knowledge-page-01.png
│           ├── knowledge-page-02.png
│           ├── knowledge-page-04.png
│           ├── p06-after-gray.png
│           ├── p06-after.png
│           ├── p06-before.png
│           ├── README.md
│           ├── sample-before-page-02.png
│           ├── sample-build.json
│           ├── sample-page-02-gray.png
│           ├── sample-page-02.png
│           ├── sample-page-06-gray.png
│           ├── sample-page-06.png
│           ├── sample-page-09-gray.png
│           ├── sample-page-09.png
│           ├── sample-pass-1.console.txt
│           ├── sample-pass-2.console.txt
│           ├── sample-pass-3.console.txt
│           └── update-sample.py
├── src/
│   ├── modules/
│   │   ├── cp-badges.sty
│   │   ├── cp-boxes.sty
│   │   ├── cp-chapter.sty
│   │   ├── cp-core.sty
│   │   ├── cp-example.sty
│   │   ├── cp-exercise.sty
│   │   ├── cp-pagestyle.sty
│   │   └── cp-review.sty
│   ├── pearson-cp1.cls
│   └── pearson-cp1.sty
├── tests/
│   └── visual/
│       ├── fixtures/
│       │   ├── provenance.json
│       │   ├── sample-body.tex
│       │   └── shared-content.tex
│       ├── A3-NOTES.md
│       ├── analyze-sizes.py
│       ├── build.py
│       ├── callouts.tex
│       ├── capture-baseline.py
│       ├── check-size-options.py
│       ├── compare-sizes.py
│       ├── components.tex
│       ├── knowledge.tex
│       ├── labels.tex
│       ├── pagination.tex
│       ├── prepare-fixtures.py
│       ├── README.md
│       ├── section-headings.tex
│       ├── size-comparison.sty
│       └── typography.tex
├── .gitattributes
├── .gitignore
├── .latexmkrc
├── build-sty.ps1
└── README.md
```

### 3.4. `book-03-20261122-solution-manuals`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\book-03-20261122-solution-manuals`
- **Thống kê:** 422 tệp | 204 thư mục con | 21.80 MB | Git: `clean` | `raw/` nội bộ: Không
- **Phân bố phần mở rộng:** `.tex`: 163, `.sty`: 127, `.png`: 58, `.txt`: 20, `.md`: 18, `.pdf`: 6, `.lvt`: 6, `.tlg`: 6, `.ps1`: 5, `.py`: 5, `(no-ext)`: 4, `.json`: 2, `.lua`: 1, `.tcx`: 1

```text
book-03-20261122-solution-manuals/
├── .git/ [bỏ qua nội bộ Git]
├── build/
│   ├── local/
│   ├── result/
│   ├── test/
│   │   ├── ascii.tcx
│   │   ├── saq-normalize.lvt
│   │   ├── saq-normalize.pdf
│   │   ├── saq-normalize.tlg
│   │   ├── settext-isint.lvt
│   │   ├── settext-isint.pdf
│   │   ├── settext-isint.tlg
│   │   ├── tf-normalize.lvt
│   │   ├── tf-normalize.pdf
│   │   ├── tf-normalize.tlg
│   │   └── vnsolmanual.sty
│   └── unpacked/
│       └── vnsolmanual.sty
├── docs/
│   ├── SOLUTION_MANUAL_DOCS.md
│   └── vnsolmanual-doc.tex
├── examples/
│   ├── demo_vnsolmanual.pdf
│   └── demo_vnsolmanual.tex
├── plans/
│   ├── 01_2026-11-12_1501_ke-hoach-khac-phuc-van-de-review-01.md
│   ├── 02_2026-11-13_0736_ke-hoach-khac-phuc-ui-ux-review-02.md
│   └── 02-decisions.md
├── reviews/
│   ├── 01_2026-11-12_1453_danh-gia-toan-dien-vnsolmanual-sty.md
│   ├── 02_2026-11-13_0732_danh-gia-ui-ux-thiet-ke-vnsolmanual.md
│   └── 03_2026-11-16_1200_danh-gia-lai-ui-ux-sau-glowup.md
├── src/
│   └── vnsolmanual.sty
├── testfiles/
│   ├── saq-normalize.lvt
│   ├── saq-normalize.tlg
│   ├── settext-isint.lvt
│   ├── settext-isint.tlg
│   ├── tf-normalize.lvt
│   └── tf-normalize.tlg
├── tests/
│   ├── baseline-pdf/
│   │   ├── pdf_aops_full.pdf
│   │   └── pdf_mono_full.pdf
│   ├── build/
│   │   ├── _gallery/
│   │   │   ├── baseline/
│   │   │   │   ├── aops_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── aops_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── cambridge_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── cambridge_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── monochrome_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── monochrome_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── zkai_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   └── zkai_full/
│   │   │   │       ├── gallery.tex
│   │   │   │       └── vnsolmanual.sty
│   │   │   ├── check/
│   │   │   │   ├── aops_full/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   └── monochrome_compact/
│   │   │   │       ├── compare/
│   │   │   │       ├── gallery.tex
│   │   │   │       └── vnsolmanual.sty
│   │   │   ├── current/
│   │   │   │   ├── aops_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── aops_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── cambridge_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── cambridge_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── monochrome_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── monochrome_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── zkai_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   └── zkai_full/
│   │   │   │       ├── gallery.tex
│   │   │   │       └── vnsolmanual.sty
│   │   │   ├── p1/
│   │   │   │   ├── aops_compact/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── aops_full/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── cambridge_compact/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── cambridge_full/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── monochrome_compact/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── monochrome_full/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── zkai_compact/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   └── zkai_full/
│   │   │   │       ├── compare/
│   │   │   │       ├── gallery.tex
│   │   │   │       └── vnsolmanual.sty
│   │   │   ├── p1approved/
│   │   │   │   ├── aops_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── aops_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── cambridge_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── cambridge_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── monochrome_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── monochrome_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── zkai_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   └── zkai_full/
│   │   │   │       ├── gallery.tex
│   │   │   │       └── vnsolmanual.sty
│   │   │   ├── p2/
│   │   │   │   ├── aops_compact/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── aops_full/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── cambridge_compact/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── cambridge_full/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── monochrome_compact/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── monochrome_full/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── zkai_compact/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   └── zkai_full/
│   │   │   │       ├── compare/
│   │   │   │       ├── gallery.tex
│   │   │   │       └── vnsolmanual.sty
│   │   │   ├── p2approved/
│   │   │   │   ├── aops_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── aops_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── cambridge_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── cambridge_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── monochrome_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── monochrome_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── zkai_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   └── zkai_full/
│   │   │   │       ├── gallery.tex
│   │   │   │       └── vnsolmanual.sty
│   │   │   ├── p3/
│   │   │   │   ├── aops_full/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   └── monochrome_full/
│   │   │   │       ├── compare/
│   │   │   │       ├── gallery.tex
│   │   │   │       └── vnsolmanual.sty
│   │   │   ├── p3approved/
│   │   │   │   ├── aops_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── aops_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── cambridge_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── cambridge_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── monochrome_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── monochrome_full/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── zkai_compact/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   └── zkai_full/
│   │   │   │       ├── gallery.tex
│   │   │   │       └── vnsolmanual.sty
│   │   │   ├── p4/
│   │   │   │   └── aops_full/
│   │   │   │       ├── compare/
│   │   │   │       ├── gallery.tex
│   │   │   │       └── vnsolmanual.sty
│   │   │   ├── p5/
│   │   │   │   ├── aops_compact/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   ├── aops_full/
│   │   │   │   │   ├── compare/
│   │   │   │   │   ├── gallery.tex
│   │   │   │   │   └── vnsolmanual.sty
│   │   │   │   └── monochrome_full/
│   │   │   │       ├── compare/
│   │   │   │       ├── gallery.tex
│   │   │   │       └── vnsolmanual.sty
│   │   │   └── p6/
│   │   │       └── zkai_full/
│   │   │           ├── compare/
│   │   │           ├── gallery.tex
│   │   │           └── vnsolmanual.sty
│   │   ├── _img/
│   │   │   ├── doc_pdflatex/
│   │   │   ├── lua_cambridge_full/
│   │   │   ├── pdf_aops_classic/
│   │   │   ├── pdf_aops_compact/
│   │   │   ├── pdf_aops_full/
│   │   │   ├── pdf_cambridge_full/
│   │   │   ├── pdf_mono_classic/
│   │   │   ├── pdf_mono_full/
│   │   │   ├── pdf_zkai_rubriconly/
│   │   │   └── xe_aops_full/
│   │   ├── _ref/
│   │   │   ├── doc_pdflatex.txt
│   │   │   ├── lua_cambridge_full.txt
│   │   │   ├── pdf_aops_compact.txt
│   │   │   ├── pdf_aops_full.txt
│   │   │   ├── pdf_cambridge_full.txt
│   │   │   ├── pdf_mono_full.txt
│   │   │   ├── pdf_zkai_rubriconly.txt
│   │   │   └── xe_aops_full.txt
│   │   ├── doc_pdflatex/
│   │   │   ├── demo.tex
│   │   │   └── vnsolmanual.sty
│   │   ├── lua_cambridge_full/
│   │   │   ├── demo.tex
│   │   │   └── vnsolmanual.sty
│   │   ├── neg/
│   │   │   ├── neg_ans_dup/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_ans_mismatch/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_ans_missing/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_bad_code/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_bbt_asym/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_bbt_mismatch/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_dup_code/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_examreport_zero/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_immini_tall/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_level_bad/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_measure/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_no_header/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_no_phan/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_qnum_bad/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_saq_empty/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_saq_long/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_strategy_four/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_text_key/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_tf_bad/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_tf_bad_nonstrict/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_tf_five/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_tf_three/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── neg_token_key/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── pos_api/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── pos_bbt/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── pos_bookmarks_off/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── pos_compact_sizes/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── pos_explain/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── pos_look_classic/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── pos_look_modern/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── pos_measure/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── pos_roles/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── pos_tf_ok/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── pos_toc/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── pos_token/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   └── pos_user_hyperref/
│   │   │       ├── t.tex
│   │   │       └── vnsolmanual.sty
│   │   ├── pdf_aops_classic/
│   │   │   ├── demo.tex
│   │   │   └── vnsolmanual.sty
│   │   ├── pdf_aops_compact/
│   │   │   ├── demo.tex
│   │   │   └── vnsolmanual.sty
│   │   ├── pdf_aops_full/
│   │   │   ├── demo.tex
│   │   │   └── vnsolmanual.sty
│   │   ├── pdf_cambridge_full/
│   │   │   ├── demo.tex
│   │   │   └── vnsolmanual.sty
│   │   ├── pdf_mono_classic/
│   │   │   ├── demo.tex
│   │   │   └── vnsolmanual.sty
│   │   ├── pdf_mono_full/
│   │   │   ├── demo.tex
│   │   │   └── vnsolmanual.sty
│   │   ├── pdf_zkai_rubriconly/
│   │   │   ├── demo.tex
│   │   │   └── vnsolmanual.sty
│   │   ├── perf/
│   │   │   ├── n10/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── n100/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── n5/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   └── n50/
│   │   │       ├── t.tex
│   │   │       └── vnsolmanual.sty
│   │   ├── qr/
│   │   │   ├── co_ban/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── dai/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── dau_gach_ngang/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── gach_duoi/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── phan_tram/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── tham_so/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── thang_rao/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   ├── tilde_string/
│   │   │   │   ├── t.tex
│   │   │   │   └── vnsolmanual.sty
│   │   │   └── tilde_tho/
│   │   │       ├── t.tex
│   │   │       └── vnsolmanual.sty
│   │   ├── xe_aops_full/
│   │   │   ├── demo.tex
│   │   │   └── vnsolmanual.sty
│   │   └── perf_p7.txt
│   ├── neg/
│   │   ├── neg_ans_dup.tex
│   │   ├── neg_ans_mismatch.tex
│   │   ├── neg_ans_missing.tex
│   │   ├── neg_bad_code.tex
│   │   ├── neg_bbt_asym.tex
│   │   ├── neg_bbt_mismatch.tex
│   │   ├── neg_dup_code.tex
│   │   ├── neg_examreport_zero.tex
│   │   ├── neg_immini_tall.tex
│   │   ├── neg_level_bad.tex
│   │   ├── neg_measure.tex
│   │   ├── neg_no_header.tex
│   │   ├── neg_no_phan.tex
│   │   ├── neg_qnum_bad.tex
│   │   ├── neg_saq_empty.tex
│   │   ├── neg_saq_long.tex
│   │   ├── neg_strategy_four.tex
│   │   ├── neg_text_key.tex
│   │   ├── neg_tf_bad_nonstrict.tex
│   │   ├── neg_tf_bad.tex
│   │   ├── neg_tf_five.tex
│   │   ├── neg_tf_three.tex
│   │   ├── neg_token_key.tex
│   │   ├── pos_api.tex
│   │   ├── pos_bbt.tex
│   │   ├── pos_bookmarks_off.tex
│   │   ├── pos_compact_sizes.tex
│   │   ├── pos_explain.tex
│   │   ├── pos_look_classic.tex
│   │   ├── pos_look_modern.tex
│   │   ├── pos_measure.tex
│   │   ├── pos_roles.tex
│   │   ├── pos_tf_ok.tex
│   │   ├── pos_toc.tex
│   │   ├── pos_token.tex
│   │   ├── pos_user_hyperref.tex
│   │   └── README.md
│   ├── ui-after/
│   │   ├── v1.3_p01.png
│   │   ├── v1.3_p02.png
│   │   ├── v1.3_p05.png
│   │   ├── v1.3_p07.png
│   │   └── v1.3_p13.png
│   ├── ui-baseline/
│   │   ├── gallery/
│   │   │   ├── aops_compact/
│   │   │   │   ├── p-1.png
│   │   │   │   ├── p-2.png
│   │   │   │   ├── p-3.png
│   │   │   │   ├── p-4.png
│   │   │   │   └── p-5.png
│   │   │   ├── aops_full/
│   │   │   │   ├── p-1.png
│   │   │   │   ├── p-2.png
│   │   │   │   ├── p-3.png
│   │   │   │   ├── p-4.png
│   │   │   │   ├── p-5.png
│   │   │   │   ├── p-6.png
│   │   │   │   └── p-7.png
│   │   │   ├── cambridge_compact/
│   │   │   │   ├── p-1.png
│   │   │   │   ├── p-2.png
│   │   │   │   ├── p-3.png
│   │   │   │   ├── p-4.png
│   │   │   │   └── p-5.png
│   │   │   ├── cambridge_full/
│   │   │   │   ├── p-1.png
│   │   │   │   ├── p-2.png
│   │   │   │   ├── p-3.png
│   │   │   │   ├── p-4.png
│   │   │   │   ├── p-5.png
│   │   │   │   ├── p-6.png
│   │   │   │   └── p-7.png
│   │   │   ├── monochrome_compact/
│   │   │   │   ├── p-1.png
│   │   │   │   ├── p-2.png
│   │   │   │   ├── p-3.png
│   │   │   │   ├── p-4.png
│   │   │   │   └── p-5.png
│   │   │   ├── monochrome_full/
│   │   │   │   ├── p-1.png
│   │   │   │   ├── p-2.png
│   │   │   │   ├── p-3.png
│   │   │   │   ├── p-4.png
│   │   │   │   ├── p-5.png
│   │   │   │   ├── p-6.png
│   │   │   │   └── p-7.png
│   │   │   ├── zkai_compact/
│   │   │   │   ├── p-1.png
│   │   │   │   ├── p-2.png
│   │   │   │   ├── p-3.png
│   │   │   │   ├── p-4.png
│   │   │   │   └── p-5.png
│   │   │   └── zkai_full/
│   │   │       ├── p-1.png
│   │   │       ├── p-2.png
│   │   │       ├── p-3.png
│   │   │       ├── p-4.png
│   │   │       ├── p-5.png
│   │   │       ├── p-6.png
│   │   │       └── p-7.png
│   │   ├── hashes/
│   │   │   ├── doc_pdflatex.txt
│   │   │   ├── lua_cambridge_full.txt
│   │   │   ├── pdf_aops_classic.txt
│   │   │   ├── pdf_aops_compact.txt
│   │   │   ├── pdf_aops_full.txt
│   │   │   ├── pdf_cambridge_full.txt
│   │   │   ├── pdf_mono_classic.txt
│   │   │   ├── pdf_mono_full.txt
│   │   │   ├── pdf_zkai_rubriconly.txt
│   │   │   └── xe_aops_full.txt
│   │   ├── v1.2_p01.png
│   │   ├── v1.2_p02.png
│   │   ├── v1.2_p05.png
│   │   ├── v1.2_p07.png
│   │   └── v1.2_p13.png
│   ├── baseline.md
│   ├── contrast_pairs.json
│   ├── contrast-baseline.md
│   ├── contrast-known.txt
│   ├── contrast.py
│   ├── gallery.ps1
│   ├── gallery.tex
│   ├── montage.py
│   ├── perf.md
│   ├── perf.py
│   ├── phase1.md
│   ├── phase2.md
│   ├── qr_test.py
│   ├── run-neg.ps1
│   ├── run.ps1
│   ├── token_map.json
│   ├── tokenize.py
│   ├── tokens-after-p2.md
│   ├── tokens-baseline.md
│   ├── tokens.ps1
│   ├── ui-approvals.md
│   └── visual.ps1
├── .gitignore
├── .latexmkrc
├── build.lua
├── CHANGELOG.md
├── LICENSE
├── README.md
└── xe_aops_full
```

### 3.5. `book-04-20261122-vietnamese-high-school-textbooks`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\book-04-20261122-vietnamese-high-school-textbooks`
- **Thống kê:** 3,484 tệp | 68 thư mục con | 63.33 MB | Git: `clean` | `raw/` nội bộ: Không
- **Phân bố phần mở rộng:** `.tex`: 1356, `.txt`: 838, `.pdf`: 311, `.vndata`: 308, `.vnsol`: 250, `.png`: 200, `.jpg`: 54, `.md`: 47, `.json`: 42, `.sty`: 33, `.py`: 31, `.diff`: 6, `(no-ext)`: 3, `.ps1`: 2, `.sh`: 2, `.csv`: 1

```text
book-04-20261122-vietnamese-high-school-textbooks/
├── .git/ [bỏ qua nội bộ Git]
├── build/
├── docs/
│   ├── changes.diff
│   ├── FEATURES.md
│   ├── GUIDE-v3.0.md
│   └── README.md
├── reviews/
│   └── design-review/
│       ├── back-spine-step2-2026-11-09/
│       │   ├── after/
│       │   │   ├── a4-pass1.txt
│       │   │   ├── a4-pass2.txt
│       │   │   ├── a4-pass3.txt
│       │   │   ├── a4.pdf
│       │   │   ├── a4.tex
│       │   │   ├── a4.vndata
│       │   │   ├── a4.vnsol
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── columns-test.tex
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded-pass1.txt
│       │   │   ├── cover-crowded-pass2.txt
│       │   │   ├── cover-crowded-pass3.txt
│       │   │   ├── cover-crowded.pdf
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-crowded.vndata
│       │   │   ├── cover-crowded.vnsol
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4-pass1.txt
│       │   │   ├── jacket-a4-pass2.txt
│       │   │   ├── jacket-a4-pass3.txt
│       │   │   ├── jacket-a4.pdf
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-a4.vndata
│       │   │   ├── jacket-a4.vnsol
│       │   │   ├── jacket-back-dense-pass1.txt
│       │   │   ├── jacket-back-dense-pass2.txt
│       │   │   ├── jacket-back-dense-pass3.txt
│       │   │   ├── jacket-back-dense.pdf
│       │   │   ├── jacket-back-dense.tex
│       │   │   ├── jacket-back-dense.vndata
│       │   │   ├── jacket-back-dense.vnsol
│       │   │   ├── jacket-long-print-pass1.txt
│       │   │   ├── jacket-long-print-pass2.txt
│       │   │   ├── jacket-long-print-pass3.txt
│       │   │   ├── jacket-long-print.pdf
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long-print.vndata
│       │   │   ├── jacket-long-print.vnsol
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-pass1.txt
│       │   │   ├── jacket-pass2.txt
│       │   │   ├── jacket-pass3.txt
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin-pass1.txt
│       │   │   ├── jacket-thin-pass2.txt
│       │   │   ├── jacket-thin-pass3.txt
│       │   │   ├── jacket-thin.pdf
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket-thin.vndata
│       │   │   ├── jacket-thin.vnsol
│       │   │   ├── jacket.pdf
│       │   │   ├── jacket.tex
│       │   │   ├── jacket.vndata
│       │   │   ├── jacket.vnsol
│       │   │   ├── keyonly.tex
│       │   │   ├── legacy-math.tex
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── print-a4.tex
│       │   │   ├── print-pass1.txt
│       │   │   ├── print-pass2.txt
│       │   │   ├── print-pass3.txt
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── print.vnsol
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading.tex
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── teacher.tex
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── comparison.png
│       │   └── REVIEW.md
│       ├── baseline-2026-11-07/
│       │   ├── evidence/
│       │   │   ├── main-overview-1.jpg
│       │   │   ├── main-overview-2.jpg
│       │   │   ├── main-overview-3.jpg
│       │   │   ├── main-p13.png
│       │   │   ├── main-p15.png
│       │   │   ├── main-p17.png
│       │   │   ├── main-p18.png
│       │   │   ├── main-p19.png
│       │   │   ├── main-p20.png
│       │   │   ├── main-p21.png
│       │   │   ├── main-p24.png
│       │   │   ├── main-p25.png
│       │   │   ├── print-overview-1.jpg
│       │   │   ├── print-overview-2.jpg
│       │   │   ├── print-overview-3.jpg
│       │   │   ├── print-p23.png
│       │   │   ├── print-p25.png
│       │   │   ├── print-p26.png
│       │   │   ├── reading-overview-1.jpg
│       │   │   ├── reading-overview-2.jpg
│       │   │   ├── reading-overview-3.jpg
│       │   │   ├── reading-p12.png
│       │   │   └── reading-p18.png
│       │   ├── pdf/
│       │   │   ├── main.pdf
│       │   │   ├── print.pdf
│       │   │   └── reading.pdf
│       │   ├── source/
│       │   │   ├── a4.tex
│       │   │   ├── accessibility-test.tex
│       │   │   ├── accessibility-validation.json
│       │   │   ├── analytics-test.tex
│       │   │   ├── analytics-validation.json
│       │   │   ├── architecture-validation.json
│       │   │   ├── build-standalone.py
│       │   │   ├── build.ps1
│       │   │   ├── build.sh
│       │   │   ├── columns-test.tex
│       │   │   ├── columns-validation.json
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── FEATURES.md
│       │   │   ├── GUIDE-v3.0.md
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly.tex
│       │   │   ├── legacy-math.tex
│       │   │   ├── main-build.txt
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── omr-validation.json
│       │   │   ├── print-a4.tex
│       │   │   ├── print-build.txt
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-build.txt
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── README.md
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── semantic-validation.json
│       │   │   ├── teacher.tex
│       │   │   ├── validation.json
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── manifest.json
│       │   ├── page-inventory.csv
│       │   ├── page-inventory.json
│       │   ├── PAGE-REGISTER.md
│       │   ├── README.md
│       │   └── REVIEW.md
│       ├── cover-baseline-2026-11-09/
│       │   ├── samples/
│       │   │   ├── a4.tex
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── columns-test.tex
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded-pass1.txt
│       │   │   ├── cover-crowded-pass2.txt
│       │   │   ├── cover-crowded-pass3.txt
│       │   │   ├── cover-crowded.pdf
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-crowded.vndata
│       │   │   ├── cover-crowded.vnsol
│       │   │   ├── cover-dense-pass1.txt
│       │   │   ├── cover-dense-pass2.txt
│       │   │   ├── cover-dense-pass3.txt
│       │   │   ├── cover-dense.pdf
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-dense.vndata
│       │   │   ├── cover-dense.vnsol
│       │   │   ├── cover-long-a4-pass1.txt
│       │   │   ├── cover-long-a4-pass2.txt
│       │   │   ├── cover-long-a4-pass3.txt
│       │   │   ├── cover-long-a4-print-pass1.txt
│       │   │   ├── cover-long-a4-print-pass2.txt
│       │   │   ├── cover-long-a4-print-pass3.txt
│       │   │   ├── cover-long-a4-print.pdf
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4-print.vndata
│       │   │   ├── cover-long-a4-print.vnsol
│       │   │   ├── cover-long-a4.pdf
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-a4.vndata
│       │   │   ├── cover-long-a4.vnsol
│       │   │   ├── cover-long-pass1.txt
│       │   │   ├── cover-long-pass2.txt
│       │   │   ├── cover-long-pass3.txt
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.pdf
│       │   │   ├── cover-long.tex
│       │   │   ├── cover-long.vndata
│       │   │   ├── cover-long.vnsol
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4-pass1.txt
│       │   │   ├── jacket-a4-pass2.txt
│       │   │   ├── jacket-a4-pass3.txt
│       │   │   ├── jacket-a4.pdf
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-a4.vndata
│       │   │   ├── jacket-a4.vnsol
│       │   │   ├── jacket-long-print-pass1.txt
│       │   │   ├── jacket-long-print-pass2.txt
│       │   │   ├── jacket-long-print-pass3.txt
│       │   │   ├── jacket-long-print.pdf
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long-print.vndata
│       │   │   ├── jacket-long-print.vnsol
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-pass1.txt
│       │   │   ├── jacket-pass2.txt
│       │   │   ├── jacket-pass3.txt
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin-pass1.txt
│       │   │   ├── jacket-thin-pass2.txt
│       │   │   ├── jacket-thin-pass3.txt
│       │   │   ├── jacket-thin.pdf
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket-thin.vndata
│       │   │   ├── jacket-thin.vnsol
│       │   │   ├── jacket.pdf
│       │   │   ├── jacket.tex
│       │   │   ├── jacket.vndata
│       │   │   ├── jacket.vnsol
│       │   │   ├── keyonly.tex
│       │   │   ├── legacy-math.tex
│       │   │   ├── main.tex
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── print-a4.tex
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.tex
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading.tex
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── teacher.tex
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── contact-sheet.png
│       │   ├── cover-map.json
│       │   └── REVIEW.md
│       ├── cover-front-step2-2026-11-09/
│       │   ├── after/
│       │   │   ├── a4-pass1.txt
│       │   │   ├── a4-pass2.txt
│       │   │   ├── a4-pass3.txt
│       │   │   ├── a4.pdf
│       │   │   ├── a4.tex
│       │   │   ├── a4.vndata
│       │   │   ├── a4.vnsol
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── columns-test.tex
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded-pass1.txt
│       │   │   ├── cover-crowded-pass2.txt
│       │   │   ├── cover-crowded-pass3.txt
│       │   │   ├── cover-crowded.pdf
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-crowded.vndata
│       │   │   ├── cover-crowded.vnsol
│       │   │   ├── cover-dense-pass1.txt
│       │   │   ├── cover-dense-pass2.txt
│       │   │   ├── cover-dense-pass3.txt
│       │   │   ├── cover-dense.pdf
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-dense.vndata
│       │   │   ├── cover-dense.vnsol
│       │   │   ├── cover-long-a4-pass1.txt
│       │   │   ├── cover-long-a4-pass2.txt
│       │   │   ├── cover-long-a4-pass3.txt
│       │   │   ├── cover-long-a4-print-pass1.txt
│       │   │   ├── cover-long-a4-print-pass2.txt
│       │   │   ├── cover-long-a4-print-pass3.txt
│       │   │   ├── cover-long-a4-print.pdf
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4-print.vndata
│       │   │   ├── cover-long-a4-print.vnsol
│       │   │   ├── cover-long-a4.pdf
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-a4.vndata
│       │   │   ├── cover-long-a4.vnsol
│       │   │   ├── cover-long-pass1.txt
│       │   │   ├── cover-long-pass2.txt
│       │   │   ├── cover-long-pass3.txt
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.pdf
│       │   │   ├── cover-long.tex
│       │   │   ├── cover-long.vndata
│       │   │   ├── cover-long.vnsol
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4-pass1.txt
│       │   │   ├── jacket-a4-pass2.txt
│       │   │   ├── jacket-a4-pass3.txt
│       │   │   ├── jacket-a4.pdf
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-a4.vndata
│       │   │   ├── jacket-a4.vnsol
│       │   │   ├── jacket-long-print-pass1.txt
│       │   │   ├── jacket-long-print-pass2.txt
│       │   │   ├── jacket-long-print-pass3.txt
│       │   │   ├── jacket-long-print.pdf
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long-print.vndata
│       │   │   ├── jacket-long-print.vnsol
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-pass1.txt
│       │   │   ├── jacket-pass2.txt
│       │   │   ├── jacket-pass3.txt
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin-pass1.txt
│       │   │   ├── jacket-thin-pass2.txt
│       │   │   ├── jacket-thin-pass3.txt
│       │   │   ├── jacket-thin.pdf
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket-thin.vndata
│       │   │   ├── jacket-thin.vnsol
│       │   │   ├── jacket.pdf
│       │   │   ├── jacket.tex
│       │   │   ├── jacket.vndata
│       │   │   ├── jacket.vnsol
│       │   │   ├── keyonly.tex
│       │   │   ├── legacy-math.tex
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── print-a4.tex
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.tex
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading.tex
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── teacher.tex
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── before-after.png
│       │   └── REVIEW.md
│       ├── final-steps4-8-2026-11-09/
│       │   ├── after/
│       │   │   ├── checks/
│       │   │   │   └── verify-omr.py
│       │   │   ├── a4-pass1.txt
│       │   │   ├── a4-pass2.txt
│       │   │   ├── a4-pass3.txt
│       │   │   ├── a4.pdf
│       │   │   ├── a4.tex
│       │   │   ├── a4.vndata
│       │   │   ├── a4.vnsol
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── columns-test.tex
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded-pass1.txt
│       │   │   ├── cover-crowded-pass2.txt
│       │   │   ├── cover-crowded-pass3.txt
│       │   │   ├── cover-crowded.pdf
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-crowded.vndata
│       │   │   ├── cover-crowded.vnsol
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print-pass1.txt
│       │   │   ├── cover-long-a4-print-pass2.txt
│       │   │   ├── cover-long-a4-print-pass3.txt
│       │   │   ├── cover-long-a4-print.pdf
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4-print.vndata
│       │   │   ├── cover-long-a4-print.vnsol
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4-pass1.txt
│       │   │   ├── jacket-a4-pass2.txt
│       │   │   ├── jacket-a4-pass3.txt
│       │   │   ├── jacket-a4.pdf
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-a4.vndata
│       │   │   ├── jacket-a4.vnsol
│       │   │   ├── jacket-long-print-pass1.txt
│       │   │   ├── jacket-long-print-pass2.txt
│       │   │   ├── jacket-long-print-pass3.txt
│       │   │   ├── jacket-long-print.pdf
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long-print.vndata
│       │   │   ├── jacket-long-print.vnsol
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-pass1.txt
│       │   │   ├── jacket-pass2.txt
│       │   │   ├── jacket-pass3.txt
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin-pass1.txt
│       │   │   ├── jacket-thin-pass2.txt
│       │   │   ├── jacket-thin-pass3.txt
│       │   │   ├── jacket-thin.pdf
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket-thin.vndata
│       │   │   ├── jacket-thin.vnsol
│       │   │   ├── jacket.pdf
│       │   │   ├── jacket.tex
│       │   │   ├── jacket.vndata
│       │   │   ├── jacket.vnsol
│       │   │   ├── keyonly-pass1.txt
│       │   │   ├── keyonly-pass2.txt
│       │   │   ├── keyonly-pass3.txt
│       │   │   ├── keyonly.pdf
│       │   │   ├── keyonly.tex
│       │   │   ├── keyonly.vndata
│       │   │   ├── keyonly.vnsol
│       │   │   ├── legacy-math.tex
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4-pass1.txt
│       │   │   ├── omr-long-a4-pass2.txt
│       │   │   ├── omr-long-a4-pass3.txt
│       │   │   ├── omr-long-a4.pdf
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-a4.vndata
│       │   │   ├── omr-long-a4.vnsol
│       │   │   ├── omr-long-pass1.txt
│       │   │   ├── omr-long-pass2.txt
│       │   │   ├── omr-long-pass3.txt
│       │   │   ├── omr-long-teacher-pass1.txt
│       │   │   ├── omr-long-teacher-pass2.txt
│       │   │   ├── omr-long-teacher-pass3.txt
│       │   │   ├── omr-long-teacher.pdf
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long-teacher.vndata
│       │   │   ├── omr-long-teacher.vnsol
│       │   │   ├── omr-long.pdf
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-long.vndata
│       │   │   ├── omr-long.vnsol
│       │   │   ├── omr-start-pass1.txt
│       │   │   ├── omr-start-pass2.txt
│       │   │   ├── omr-start-pass3.txt
│       │   │   ├── omr-start.pdf
│       │   │   ├── omr-start.tex
│       │   │   ├── omr-start.vndata
│       │   │   ├── omr-start.vnsol
│       │   │   ├── omr-validation.json
│       │   │   ├── print-a4-pass1.txt
│       │   │   ├── print-a4-pass2.txt
│       │   │   ├── print-a4-pass3.txt
│       │   │   ├── print-a4.pdf
│       │   │   ├── print-a4.tex
│       │   │   ├── print-a4.vndata
│       │   │   ├── print-a4.vnsol
│       │   │   ├── print-pass1.txt
│       │   │   ├── print-pass2.txt
│       │   │   ├── print-pass3.txt
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── print.vnsol
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly-pass1.txt
│       │   │   ├── reading-keyonly-pass2.txt
│       │   │   ├── reading-keyonly-pass3.txt
│       │   │   ├── reading-keyonly.pdf
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading-keyonly.vndata
│       │   │   ├── reading-keyonly.vnsol
│       │   │   ├── reading-pass1.txt
│       │   │   ├── reading-pass2.txt
│       │   │   ├── reading-pass3.txt
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── reading.vnsol
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── teacher-pass1.txt
│       │   │   ├── teacher-pass2.txt
│       │   │   ├── teacher-pass3.txt
│       │   │   ├── teacher.pdf
│       │   │   ├── teacher.tex
│       │   │   ├── teacher.vndata
│       │   │   ├── teacher.vnsol
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── in-thu-a4.pdf
│       │   ├── in-thu-bia-trai-a3.pdf
│       │   ├── make-proof.py
│       │   ├── print-preview.png
│       │   ├── validation.json
│       │   └── verify-final.py
│       ├── learning-flow-step5-2026-11-09/
│       │   ├── after/
│       │   │   ├── checks/
│       │   │   │   └── verify-omr.py
│       │   │   ├── a4.tex
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── columns-test.tex
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly.tex
│       │   │   ├── legacy-math.tex
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4-pass1.txt
│       │   │   ├── omr-long-a4-pass2.txt
│       │   │   ├── omr-long-a4-pass3.txt
│       │   │   ├── omr-long-a4.pdf
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-a4.vndata
│       │   │   ├── omr-long-a4.vnsol
│       │   │   ├── omr-long-pass1.txt
│       │   │   ├── omr-long-pass2.txt
│       │   │   ├── omr-long-pass3.txt
│       │   │   ├── omr-long-teacher-pass1.txt
│       │   │   ├── omr-long-teacher-pass2.txt
│       │   │   ├── omr-long-teacher-pass3.txt
│       │   │   ├── omr-long-teacher.pdf
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long-teacher.vndata
│       │   │   ├── omr-long-teacher.vnsol
│       │   │   ├── omr-long.pdf
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-long.vndata
│       │   │   ├── omr-long.vnsol
│       │   │   ├── omr-start-pass1.txt
│       │   │   ├── omr-start-pass2.txt
│       │   │   ├── omr-start-pass3.txt
│       │   │   ├── omr-start.pdf
│       │   │   ├── omr-start.tex
│       │   │   ├── omr-start.vndata
│       │   │   ├── omr-start.vnsol
│       │   │   ├── omr-validation.json
│       │   │   ├── print-a4.tex
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.tex
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading-pass1.txt
│       │   │   ├── reading-pass2.txt
│       │   │   ├── reading-pass3.txt
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── reading.vnsol
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact-pass1.txt
│       │   │   ├── scorecard-compact-pass2.txt
│       │   │   ├── scorecard-compact-pass3.txt
│       │   │   ├── scorecard-compact.pdf
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── scorecard-compact.vndata
│       │   │   ├── scorecard-compact.vnsol
│       │   │   ├── semantic-test.tex
│       │   │   ├── teacher-pass1.txt
│       │   │   ├── teacher-pass2.txt
│       │   │   ├── teacher-pass3.txt
│       │   │   ├── teacher.pdf
│       │   │   ├── teacher.tex
│       │   │   ├── teacher.vndata
│       │   │   ├── teacher.vnsol
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── flow-overview.png
│       │   └── REVIEW.md
│       ├── math-rhythm-step3-2026-11-09/
│       │   ├── after/
│       │   │   ├── a4-pass1.txt
│       │   │   ├── a4-pass2.txt
│       │   │   ├── a4-pass3.txt
│       │   │   ├── a4.pdf
│       │   │   ├── a4.tex
│       │   │   ├── a4.vndata
│       │   │   ├── a4.vnsol
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── columns-test-pass1.txt
│       │   │   ├── columns-test-pass2.txt
│       │   │   ├── columns-test-pass3.txt
│       │   │   ├── columns-test.pdf
│       │   │   ├── columns-test.tex
│       │   │   ├── columns-test.vndata
│       │   │   ├── columns-test.vnsol
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly.tex
│       │   │   ├── legacy-math-pass1.txt
│       │   │   ├── legacy-math-pass2.txt
│       │   │   ├── legacy-math-pass3.txt
│       │   │   ├── legacy-math.pdf
│       │   │   ├── legacy-math.tex
│       │   │   ├── legacy-math.vndata
│       │   │   ├── legacy-math.vnsol
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── print-a4-pass1.txt
│       │   │   ├── print-a4-pass2.txt
│       │   │   ├── print-a4-pass3.txt
│       │   │   ├── print-a4.pdf
│       │   │   ├── print-a4.tex
│       │   │   ├── print-a4.vndata
│       │   │   ├── print-a4.vnsol
│       │   │   ├── print-pass1.txt
│       │   │   ├── print-pass2.txt
│       │   │   ├── print-pass3.txt
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── print.vnsol
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading-pass1.txt
│       │   │   ├── reading-pass2.txt
│       │   │   ├── reading-pass3.txt
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── reading.vnsol
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── teacher-pass1.txt
│       │   │   ├── teacher-pass2.txt
│       │   │   ├── teacher-pass3.txt
│       │   │   ├── teacher.pdf
│       │   │   ├── teacher.tex
│       │   │   ├── teacher.vndata
│       │   │   ├── teacher.vnsol
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── before-after.png
│       │   └── REVIEW.md
│       ├── navigation-step5-2026-11-09/
│       │   ├── after/
│       │   │   ├── a4-pass1.txt
│       │   │   ├── a4-pass2.txt
│       │   │   ├── a4-pass3.txt
│       │   │   ├── a4.pdf
│       │   │   ├── a4.tex
│       │   │   ├── a4.vndata
│       │   │   ├── a4.vnsol
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── columns-test.tex
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly-pass1.txt
│       │   │   ├── keyonly-pass2.txt
│       │   │   ├── keyonly-pass3.txt
│       │   │   ├── keyonly.pdf
│       │   │   ├── keyonly.tex
│       │   │   ├── keyonly.vndata
│       │   │   ├── keyonly.vnsol
│       │   │   ├── legacy-math.tex
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-minimal-pass1.txt
│       │   │   ├── navigation-minimal-pass2.txt
│       │   │   ├── navigation-minimal-pass3.txt
│       │   │   ├── navigation-minimal.pdf
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── navigation-minimal.vndata
│       │   │   ├── navigation-minimal.vnsol
│       │   │   ├── navigation-proof-forest.tex
│       │   │   ├── navigation-proof-large-pass1.txt
│       │   │   ├── navigation-proof-large-pass2.txt
│       │   │   ├── navigation-proof-large-pass3.txt
│       │   │   ├── navigation-proof-large.pdf
│       │   │   ├── navigation-proof-large.tex
│       │   │   ├── navigation-proof-large.vndata
│       │   │   ├── navigation-proof-large.vnsol
│       │   │   ├── navigation-proof-no-toc-pass1.txt
│       │   │   ├── navigation-proof-no-toc-pass2.txt
│       │   │   ├── navigation-proof-no-toc-pass3.txt
│       │   │   ├── navigation-proof-no-toc.pdf
│       │   │   ├── navigation-proof-no-toc.tex
│       │   │   ├── navigation-proof-no-toc.vndata
│       │   │   ├── navigation-proof-no-toc.vnsol
│       │   │   ├── navigation-proof-pass1.txt
│       │   │   ├── navigation-proof-pass2.txt
│       │   │   ├── navigation-proof-pass3.txt
│       │   │   ├── navigation-proof-print.tex
│       │   │   ├── navigation-proof-teacher.tex
│       │   │   ├── navigation-proof.pdf
│       │   │   ├── navigation-proof.tex
│       │   │   ├── navigation-proof.vndata
│       │   │   ├── navigation-proof.vnsol
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── print-a4.tex
│       │   │   ├── print-pass1.txt
│       │   │   ├── print-pass2.txt
│       │   │   ├── print-pass3.txt
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── print.vnsol
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly-pass1.txt
│       │   │   ├── reading-keyonly-pass2.txt
│       │   │   ├── reading-keyonly-pass3.txt
│       │   │   ├── reading-keyonly.pdf
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading-keyonly.vndata
│       │   │   ├── reading-keyonly.vnsol
│       │   │   ├── reading-pass1.txt
│       │   │   ├── reading-pass2.txt
│       │   │   ├── reading-pass3.txt
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── reading.vnsol
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── teacher.tex
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── before-after.png
│       │   ├── REVIEW.md
│       │   ├── routes.json
│       │   └── verify-routes.py
│       ├── page-hierarchy-step4-2026-11-09/
│       │   ├── after/
│       │   │   ├── a4-pass1.txt
│       │   │   ├── a4-pass2.txt
│       │   │   ├── a4-pass3.txt
│       │   │   ├── a4.pdf
│       │   │   ├── a4.tex
│       │   │   ├── a4.vndata
│       │   │   ├── a4.vnsol
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── columns-test-pass1.txt
│       │   │   ├── columns-test-pass2.txt
│       │   │   ├── columns-test-pass3.txt
│       │   │   ├── columns-test.pdf
│       │   │   ├── columns-test.tex
│       │   │   ├── columns-test.vndata
│       │   │   ├── columns-test.vnsol
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── hierarchy-long-pass1.txt
│       │   │   ├── hierarchy-long-pass2.txt
│       │   │   ├── hierarchy-long-pass3.txt
│       │   │   ├── hierarchy-long.pdf
│       │   │   ├── hierarchy-long.tex
│       │   │   ├── hierarchy-long.vndata
│       │   │   ├── hierarchy-long.vnsol
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly-pass1.txt
│       │   │   ├── keyonly-pass2.txt
│       │   │   ├── keyonly-pass3.txt
│       │   │   ├── keyonly.pdf
│       │   │   ├── keyonly.tex
│       │   │   ├── keyonly.vndata
│       │   │   ├── keyonly.vnsol
│       │   │   ├── legacy-math.tex
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── navigation-proof-forest.tex
│       │   │   ├── navigation-proof-large.tex
│       │   │   ├── navigation-proof-no-toc.tex
│       │   │   ├── navigation-proof-pass1.txt
│       │   │   ├── navigation-proof-pass2.txt
│       │   │   ├── navigation-proof-pass3.txt
│       │   │   ├── navigation-proof-print.tex
│       │   │   ├── navigation-proof-teacher-pass1.txt
│       │   │   ├── navigation-proof-teacher-pass2.txt
│       │   │   ├── navigation-proof-teacher-pass3.txt
│       │   │   ├── navigation-proof-teacher.pdf
│       │   │   ├── navigation-proof-teacher.tex
│       │   │   ├── navigation-proof-teacher.vndata
│       │   │   ├── navigation-proof-teacher.vnsol
│       │   │   ├── navigation-proof.pdf
│       │   │   ├── navigation-proof.tex
│       │   │   ├── navigation-proof.vndata
│       │   │   ├── navigation-proof.vnsol
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── print-a4.tex
│       │   │   ├── print-pass1.txt
│       │   │   ├── print-pass2.txt
│       │   │   ├── print-pass3.txt
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── print.vnsol
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading-pass1.txt
│       │   │   ├── reading-pass2.txt
│       │   │   ├── reading-pass3.txt
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── reading.vnsol
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── teacher.tex
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── before-after.png
│       │   └── REVIEW.md
│       ├── step2-2026-11-07/
│       │   ├── after/
│       │   │   ├── a4-pass1.txt
│       │   │   ├── a4-pass2.txt
│       │   │   ├── a4-pass3.txt
│       │   │   ├── a4.pdf
│       │   │   ├── a4.tex
│       │   │   ├── a4.vndata
│       │   │   ├── a4.vnsol
│       │   │   ├── accessibility-test-pass1.txt
│       │   │   ├── accessibility-test-pass2.txt
│       │   │   ├── accessibility-test-pass3.txt
│       │   │   ├── accessibility-test.pdf
│       │   │   ├── accessibility-test.tex
│       │   │   ├── accessibility-test.vndata
│       │   │   ├── accessibility-test.vnsol
│       │   │   ├── analytics-test.tex
│       │   │   ├── columns-test-pass1.txt
│       │   │   ├── columns-test-pass2.txt
│       │   │   ├── columns-test-pass3.txt
│       │   │   ├── columns-test.pdf
│       │   │   ├── columns-test.tex
│       │   │   ├── columns-test.vndata
│       │   │   ├── columns-test.vnsol
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly-pass1.txt
│       │   │   ├── keyonly-pass2.txt
│       │   │   ├── keyonly-pass3.txt
│       │   │   ├── keyonly.pdf
│       │   │   ├── keyonly.tex
│       │   │   ├── keyonly.vndata
│       │   │   ├── keyonly.vnsol
│       │   │   ├── legacy-math.tex
│       │   │   ├── main-page-pass1.txt
│       │   │   ├── main-page-pass2.txt
│       │   │   ├── main-page-pass3.txt
│       │   │   ├── main-page.pdf
│       │   │   ├── main-page.tex
│       │   │   ├── main-page.vndata
│       │   │   ├── main-page.vnsol
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main-pass4.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── pageflow-regression-pass1.txt
│       │   │   ├── pageflow-regression-pass2.txt
│       │   │   ├── pageflow-regression-pass3.txt
│       │   │   ├── pageflow-regression-pass4.txt
│       │   │   ├── pageflow-regression.pdf
│       │   │   ├── pageflow-regression.tex
│       │   │   ├── pageflow-regression.vndata
│       │   │   ├── pageflow-regression.vnsol
│       │   │   ├── print-a4-pass1.txt
│       │   │   ├── print-a4-pass2.txt
│       │   │   ├── print-a4-pass3.txt
│       │   │   ├── print-a4.pdf
│       │   │   ├── print-a4.tex
│       │   │   ├── print-a4.vndata
│       │   │   ├── print-a4.vnsol
│       │   │   ├── print-pass1.txt
│       │   │   ├── print-pass2.txt
│       │   │   ├── print-pass3.txt
│       │   │   ├── print-pass4.txt
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── print.vnsol
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4-pass1.txt
│       │   │   ├── reading-a4-pass2.txt
│       │   │   ├── reading-a4-pass3.txt
│       │   │   ├── reading-a4.pdf
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-a4.vndata
│       │   │   ├── reading-a4.vnsol
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading-pass1.txt
│       │   │   ├── reading-pass2.txt
│       │   │   ├── reading-pass3.txt
│       │   │   ├── reading-pass4.txt
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── reading.vnsol
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test-pass1.txt
│       │   │   ├── semantic-test-pass2.txt
│       │   │   ├── semantic-test-pass3.txt
│       │   │   ├── semantic-test.pdf
│       │   │   ├── semantic-test.tex
│       │   │   ├── semantic-test.vndata
│       │   │   ├── semantic-test.vnsol
│       │   │   ├── teacher-pass1.txt
│       │   │   ├── teacher-pass2.txt
│       │   │   ├── teacher-pass3.txt
│       │   │   ├── teacher.pdf
│       │   │   ├── teacher.tex
│       │   │   ├── teacher.vndata
│       │   │   ├── teacher.vnsol
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── before/
│       │   │   ├── a4.tex
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── columns-test.tex
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly.tex
│       │   │   ├── legacy-math.tex
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── print-a4.tex
│       │   │   ├── print-pass1.txt
│       │   │   ├── print-pass2.txt
│       │   │   ├── print-pass3.txt
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── print.vnsol
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading-pass1.txt
│       │   │   ├── reading-pass2.txt
│       │   │   ├── reading-pass3.txt
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── reading.vnsol
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── teacher.tex
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── evidence/
│       │   │   ├── after-main-19.png
│       │   │   ├── before-main-19.png
│       │   │   ├── fixture-04.png
│       │   │   ├── fixture-05.png
│       │   │   ├── fixture-06.png
│       │   │   ├── fixture-07.png
│       │   │   ├── fixture-08.png
│       │   │   ├── fixture-09.png
│       │   │   ├── main-04.png
│       │   │   ├── main-14.png
│       │   │   ├── main-15.png
│       │   │   ├── main-16.png
│       │   │   ├── main-17.png
│       │   │   ├── main-18.png
│       │   │   ├── main-19.png
│       │   │   ├── main-20.png
│       │   │   ├── main-21.png
│       │   │   ├── main-22.png
│       │   │   ├── main-all-1.jpg
│       │   │   ├── main-all-2.jpg
│       │   │   ├── main-all-3.jpg
│       │   │   ├── main-overview.jpg
│       │   │   ├── print-19.png
│       │   │   ├── print-20.png
│       │   │   ├── print-21.png
│       │   │   ├── print-22.png
│       │   │   ├── print-23.png
│       │   │   ├── print-24.png
│       │   │   ├── print-25.png
│       │   │   ├── print-26.png
│       │   │   ├── print-all-1.jpg
│       │   │   ├── print-all-2.jpg
│       │   │   ├── print-all-3.jpg
│       │   │   ├── print-overview.jpg
│       │   │   ├── reading-15.png
│       │   │   ├── reading-16.png
│       │   │   ├── reading-17.png
│       │   │   ├── reading-18.png
│       │   │   ├── reading-19.png
│       │   │   ├── reading-20.png
│       │   │   ├── reading-all-1.jpg
│       │   │   ├── reading-all-2.jpg
│       │   │   ├── reading-all-3.jpg
│       │   │   └── reading-overview.jpg
│       │   ├── standalone/
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   └── vnthptbook.sty
│       │   ├── build-cases.py
│       │   ├── converge.py
│       │   ├── convergence.json
│       │   ├── pageflow-regression.tex
│       │   ├── README.md
│       │   ├── REVIEW.md
│       │   ├── source-changes.diff
│       │   ├── validate.py
│       │   └── validation.json
│       ├── step3-2026-11-07/
│       │   ├── after/
│       │   │   ├── a4-pass1.txt
│       │   │   ├── a4-pass2.txt
│       │   │   ├── a4-pass3.txt
│       │   │   ├── a4.pdf
│       │   │   ├── a4.tex
│       │   │   ├── a4.vndata
│       │   │   ├── a4.vnsol
│       │   │   ├── accessibility-test-pass1.txt
│       │   │   ├── accessibility-test-pass2.txt
│       │   │   ├── accessibility-test-pass3.txt
│       │   │   ├── accessibility-test.pdf
│       │   │   ├── accessibility-test.tex
│       │   │   ├── accessibility-test.vndata
│       │   │   ├── accessibility-test.vnsol
│       │   │   ├── analytics-test.tex
│       │   │   ├── column-transitions-flow-pass1.txt
│       │   │   ├── column-transitions-flow-pass2.txt
│       │   │   ├── column-transitions-flow-pass3.txt
│       │   │   ├── column-transitions-flow-pass4.txt
│       │   │   ├── column-transitions-flow.pdf
│       │   │   ├── column-transitions-flow.tex
│       │   │   ├── column-transitions-flow.vndata
│       │   │   ├── column-transitions-flow.vnsol
│       │   │   ├── column-transitions-inherit-pass1.txt
│       │   │   ├── column-transitions-inherit-pass2.txt
│       │   │   ├── column-transitions-inherit-pass3.txt
│       │   │   ├── column-transitions-inherit.pdf
│       │   │   ├── column-transitions-inherit.tex
│       │   │   ├── column-transitions-inherit.vndata
│       │   │   ├── column-transitions-inherit.vnsol
│       │   │   ├── column-transitions-pass1.txt
│       │   │   ├── column-transitions-pass2.txt
│       │   │   ├── column-transitions-pass3.txt
│       │   │   ├── column-transitions-reading-pass1.txt
│       │   │   ├── column-transitions-reading-pass2.txt
│       │   │   ├── column-transitions-reading-pass3.txt
│       │   │   ├── column-transitions-reading.pdf
│       │   │   ├── column-transitions-reading.tex
│       │   │   ├── column-transitions-reading.vndata
│       │   │   ├── column-transitions-reading.vnsol
│       │   │   ├── column-transitions.pdf
│       │   │   ├── column-transitions.tex
│       │   │   ├── column-transitions.vndata
│       │   │   ├── column-transitions.vnsol
│       │   │   ├── columns-test-pass1.txt
│       │   │   ├── columns-test-pass2.txt
│       │   │   ├── columns-test-pass3.txt
│       │   │   ├── columns-test-pass4.txt
│       │   │   ├── columns-test.pdf
│       │   │   ├── columns-test.tex
│       │   │   ├── columns-test.vndata
│       │   │   ├── columns-test.vnsol
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly-pass1.txt
│       │   │   ├── keyonly-pass2.txt
│       │   │   ├── keyonly-pass3.txt
│       │   │   ├── keyonly.pdf
│       │   │   ├── keyonly.tex
│       │   │   ├── keyonly.vndata
│       │   │   ├── keyonly.vnsol
│       │   │   ├── legacy-math.tex
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main-pass4.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── pageflow-regression-pass1.txt
│       │   │   ├── pageflow-regression-pass2.txt
│       │   │   ├── pageflow-regression-pass3.txt
│       │   │   ├── pageflow-regression-pass4.txt
│       │   │   ├── pageflow-regression.pdf
│       │   │   ├── pageflow-regression.tex
│       │   │   ├── pageflow-regression.vndata
│       │   │   ├── pageflow-regression.vnsol
│       │   │   ├── print-a4-pass1.txt
│       │   │   ├── print-a4-pass2.txt
│       │   │   ├── print-a4-pass3.txt
│       │   │   ├── print-a4.pdf
│       │   │   ├── print-a4.tex
│       │   │   ├── print-a4.vndata
│       │   │   ├── print-a4.vnsol
│       │   │   ├── print-pass1.txt
│       │   │   ├── print-pass2.txt
│       │   │   ├── print-pass3.txt
│       │   │   ├── print-pass4.txt
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── print.vnsol
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4-pass1.txt
│       │   │   ├── reading-a4-pass2.txt
│       │   │   ├── reading-a4-pass3.txt
│       │   │   ├── reading-a4.pdf
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-a4.vndata
│       │   │   ├── reading-a4.vnsol
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading-pass1.txt
│       │   │   ├── reading-pass2.txt
│       │   │   ├── reading-pass3.txt
│       │   │   ├── reading-pass4.txt
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── reading.vnsol
│       │   │   ├── README.md
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test-pass1.txt
│       │   │   ├── semantic-test-pass2.txt
│       │   │   ├── semantic-test-pass3.txt
│       │   │   ├── semantic-test.pdf
│       │   │   ├── semantic-test.tex
│       │   │   ├── semantic-test.vndata
│       │   │   ├── semantic-test.vnsol
│       │   │   ├── teacher-pass1.txt
│       │   │   ├── teacher-pass2.txt
│       │   │   ├── teacher-pass3.txt
│       │   │   ├── teacher.pdf
│       │   │   ├── teacher.tex
│       │   │   ├── teacher.vndata
│       │   │   ├── teacher.vnsol
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── before/
│       │   │   ├── a4.tex
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── build-standalone.py
│       │   │   ├── columns-test.tex
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── FEATURES.md
│       │   │   ├── GUIDE-v3.0.md
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly.tex
│       │   │   ├── legacy-math.tex
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── print-a4.tex
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── README.md
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── teacher.tex
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── evidence/
│       │   │   ├── after-main-20.png
│       │   │   ├── after-print-25.png
│       │   │   ├── after-print-26.png
│       │   │   ├── after-reading-19.png
│       │   │   ├── before-main-20.png
│       │   │   ├── before-print-25.png
│       │   │   ├── before-print-26.png
│       │   │   ├── before-reading-19.png
│       │   │   ├── column-transitions-05.png
│       │   │   ├── column-transitions-flow-05.png
│       │   │   ├── column-transitions-reading-05.png
│       │   │   ├── columns-test-02.png
│       │   │   ├── isolated-short.png
│       │   │   ├── main-19.png
│       │   │   ├── main-20.png
│       │   │   ├── main-overview-1.jpg
│       │   │   ├── main-overview-2.jpg
│       │   │   ├── main-overview-3.jpg
│       │   │   ├── oversized-07.png
│       │   │   ├── oversized-08.png
│       │   │   ├── oversized-09.png
│       │   │   ├── oversized-10.png
│       │   │   ├── print-25.png
│       │   │   ├── print-26.png
│       │   │   ├── print-overview-1.jpg
│       │   │   ├── print-overview-2.jpg
│       │   │   ├── print-overview-3.jpg
│       │   │   ├── reading-19.png
│       │   │   ├── reading-20.png
│       │   │   ├── reading-overview-1.jpg
│       │   │   ├── reading-overview-2.jpg
│       │   │   └── reading-overview-3.jpg
│       │   ├── standalone/
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   └── vnthptbook.sty
│       │   ├── before-manifest.json
│       │   ├── build-cases.py
│       │   ├── column-transitions.tex
│       │   ├── converge.py
│       │   ├── convergence.json
│       │   ├── README.md
│       │   ├── REVIEW.md
│       │   ├── source-changes.diff
│       │   ├── validate.py
│       │   └── validation.json
│       ├── step4-2026-11-07/
│       │   ├── after/
│       │   │   ├── a4-pass1.txt
│       │   │   ├── a4-pass2.txt
│       │   │   ├── a4-pass3.txt
│       │   │   ├── a4.pdf
│       │   │   ├── a4.tex
│       │   │   ├── a4.vndata
│       │   │   ├── a4.vnsol
│       │   │   ├── accessibility-test-pass1.txt
│       │   │   ├── accessibility-test-pass2.txt
│       │   │   ├── accessibility-test-pass3.txt
│       │   │   ├── accessibility-test.pdf
│       │   │   ├── accessibility-test.tex
│       │   │   ├── accessibility-test.vndata
│       │   │   ├── accessibility-test.vnsol
│       │   │   ├── analytics-test.tex
│       │   │   ├── column-transitions-flow-pass1.txt
│       │   │   ├── column-transitions-flow-pass2.txt
│       │   │   ├── column-transitions-flow-pass3.txt
│       │   │   ├── column-transitions-flow-pass4.txt
│       │   │   ├── column-transitions-flow.pdf
│       │   │   ├── column-transitions-flow.tex
│       │   │   ├── column-transitions-flow.vndata
│       │   │   ├── column-transitions-flow.vnsol
│       │   │   ├── column-transitions-inherit-pass1.txt
│       │   │   ├── column-transitions-inherit-pass2.txt
│       │   │   ├── column-transitions-inherit-pass3.txt
│       │   │   ├── column-transitions-inherit.pdf
│       │   │   ├── column-transitions-inherit.tex
│       │   │   ├── column-transitions-inherit.vndata
│       │   │   ├── column-transitions-inherit.vnsol
│       │   │   ├── column-transitions-pass1.txt
│       │   │   ├── column-transitions-pass2.txt
│       │   │   ├── column-transitions-pass3.txt
│       │   │   ├── column-transitions-reading-pass1.txt
│       │   │   ├── column-transitions-reading-pass2.txt
│       │   │   ├── column-transitions-reading-pass3.txt
│       │   │   ├── column-transitions-reading.pdf
│       │   │   ├── column-transitions-reading.tex
│       │   │   ├── column-transitions-reading.vndata
│       │   │   ├── column-transitions-reading.vnsol
│       │   │   ├── column-transitions.pdf
│       │   │   ├── column-transitions.tex
│       │   │   ├── column-transitions.vndata
│       │   │   ├── column-transitions.vnsol
│       │   │   ├── columns-test-pass1.txt
│       │   │   ├── columns-test-pass2.txt
│       │   │   ├── columns-test-pass3.txt
│       │   │   ├── columns-test-pass4.txt
│       │   │   ├── columns-test.pdf
│       │   │   ├── columns-test.tex
│       │   │   ├── columns-test.vndata
│       │   │   ├── columns-test.vnsol
│       │   │   ├── compact-pass1.txt
│       │   │   ├── compact-pass2.txt
│       │   │   ├── compact-pass3.txt
│       │   │   ├── compact-pass4.txt
│       │   │   ├── compact.pdf
│       │   │   ├── compact.tex
│       │   │   ├── compact.vndata
│       │   │   ├── compact.vnsol
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── debug-build.txt
│       │   │   ├── debug.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly-pass1.txt
│       │   │   ├── keyonly-pass2.txt
│       │   │   ├── keyonly-pass3.txt
│       │   │   ├── keyonly.pdf
│       │   │   ├── keyonly.tex
│       │   │   ├── keyonly.vndata
│       │   │   ├── keyonly.vnsol
│       │   │   ├── legacy-math.tex
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main-pass4.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── pageflow-regression-pass1.txt
│       │   │   ├── pageflow-regression-pass2.txt
│       │   │   ├── pageflow-regression-pass3.txt
│       │   │   ├── pageflow-regression-pass4.txt
│       │   │   ├── pageflow-regression.pdf
│       │   │   ├── pageflow-regression.tex
│       │   │   ├── pageflow-regression.vndata
│       │   │   ├── pageflow-regression.vnsol
│       │   │   ├── print-a4-pass1.txt
│       │   │   ├── print-a4-pass2.txt
│       │   │   ├── print-a4-pass3.txt
│       │   │   ├── print-a4.pdf
│       │   │   ├── print-a4.tex
│       │   │   ├── print-a4.vndata
│       │   │   ├── print-a4.vnsol
│       │   │   ├── print-pass1.txt
│       │   │   ├── print-pass2.txt
│       │   │   ├── print-pass3.txt
│       │   │   ├── print-pass4.txt
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── print.vnsol
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4-pass1.txt
│       │   │   ├── reading-a4-pass2.txt
│       │   │   ├── reading-a4-pass3.txt
│       │   │   ├── reading-a4.pdf
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-a4.vndata
│       │   │   ├── reading-a4.vnsol
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading-pass1.txt
│       │   │   ├── reading-pass2.txt
│       │   │   ├── reading-pass3.txt
│       │   │   ├── reading-pass4.txt
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── reading.vnsol
│       │   │   ├── README.md
│       │   │   ├── relaxed-pass1.txt
│       │   │   ├── relaxed-pass2.txt
│       │   │   ├── relaxed-pass3.txt
│       │   │   ├── relaxed-pass4.txt
│       │   │   ├── relaxed.pdf
│       │   │   ├── relaxed.tex
│       │   │   ├── relaxed.vndata
│       │   │   ├── relaxed.vnsol
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test-pass1.txt
│       │   │   ├── semantic-test-pass2.txt
│       │   │   ├── semantic-test-pass3.txt
│       │   │   ├── semantic-test.pdf
│       │   │   ├── semantic-test.tex
│       │   │   ├── semantic-test.vndata
│       │   │   ├── semantic-test.vnsol
│       │   │   ├── spacing-proof-compact-pass1.txt
│       │   │   ├── spacing-proof-compact-pass2.txt
│       │   │   ├── spacing-proof-compact-pass3.txt
│       │   │   ├── spacing-proof-compact.pdf
│       │   │   ├── spacing-proof-compact.tex
│       │   │   ├── spacing-proof-compact.vndata
│       │   │   ├── spacing-proof-compact.vnsol
│       │   │   ├── spacing-proof-custom-pass1.txt
│       │   │   ├── spacing-proof-custom-pass2.txt
│       │   │   ├── spacing-proof-custom-pass3.txt
│       │   │   ├── spacing-proof-custom.pdf
│       │   │   ├── spacing-proof-custom.tex
│       │   │   ├── spacing-proof-custom.vndata
│       │   │   ├── spacing-proof-custom.vnsol
│       │   │   ├── spacing-proof-pass1.txt
│       │   │   ├── spacing-proof-pass2.txt
│       │   │   ├── spacing-proof-pass3.txt
│       │   │   ├── spacing-proof-relaxed-pass1.txt
│       │   │   ├── spacing-proof-relaxed-pass2.txt
│       │   │   ├── spacing-proof-relaxed-pass3.txt
│       │   │   ├── spacing-proof-relaxed.pdf
│       │   │   ├── spacing-proof-relaxed.tex
│       │   │   ├── spacing-proof-relaxed.vndata
│       │   │   ├── spacing-proof-relaxed.vnsol
│       │   │   ├── spacing-proof-unit5-pass1.txt
│       │   │   ├── spacing-proof-unit5-pass2.txt
│       │   │   ├── spacing-proof-unit5-pass3.txt
│       │   │   ├── spacing-proof-unit5.pdf
│       │   │   ├── spacing-proof-unit5.tex
│       │   │   ├── spacing-proof-unit5.vndata
│       │   │   ├── spacing-proof-unit5.vnsol
│       │   │   ├── spacing-proof.pdf
│       │   │   ├── spacing-proof.tex
│       │   │   ├── spacing-proof.vndata
│       │   │   ├── spacing-proof.vnsol
│       │   │   ├── teacher-pass1.txt
│       │   │   ├── teacher-pass2.txt
│       │   │   ├── teacher-pass3.txt
│       │   │   ├── teacher.pdf
│       │   │   ├── teacher.tex
│       │   │   ├── teacher.vndata
│       │   │   ├── teacher.vnsol
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── before/
│       │   │   ├── a4.tex
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── build-standalone.py
│       │   │   ├── columns-test.tex
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── FEATURES.md
│       │   │   ├── GUIDE-v3.0.md
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly.tex
│       │   │   ├── legacy-math.tex
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── print-a4.tex
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── README.md
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── teacher.tex
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── control/
│       │   │   ├── spacing-proof-compact-pass1.txt
│       │   │   ├── spacing-proof-compact-pass2.txt
│       │   │   ├── spacing-proof-compact-pass3.txt
│       │   │   ├── spacing-proof-compact.pdf
│       │   │   ├── spacing-proof-compact.tex
│       │   │   ├── spacing-proof-compact.vndata
│       │   │   ├── spacing-proof-compact.vnsol
│       │   │   ├── spacing-proof-pass1.txt
│       │   │   ├── spacing-proof-pass2.txt
│       │   │   ├── spacing-proof-pass3.txt
│       │   │   ├── spacing-proof-relaxed-pass1.txt
│       │   │   ├── spacing-proof-relaxed-pass2.txt
│       │   │   ├── spacing-proof-relaxed-pass3.txt
│       │   │   ├── spacing-proof-relaxed.pdf
│       │   │   ├── spacing-proof-relaxed.tex
│       │   │   ├── spacing-proof-relaxed.vndata
│       │   │   ├── spacing-proof-relaxed.vnsol
│       │   │   ├── spacing-proof-unit5-pass1.txt
│       │   │   ├── spacing-proof-unit5-pass2.txt
│       │   │   ├── spacing-proof-unit5-pass3.txt
│       │   │   ├── spacing-proof-unit5.pdf
│       │   │   ├── spacing-proof-unit5.tex
│       │   │   ├── spacing-proof-unit5.vndata
│       │   │   ├── spacing-proof-unit5.vnsol
│       │   │   ├── spacing-proof.pdf
│       │   │   ├── spacing-proof.tex
│       │   │   ├── spacing-proof.vndata
│       │   │   ├── spacing-proof.vnsol
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── evidence/
│       │   │   ├── after-main-16.png
│       │   │   ├── after-main-20.png
│       │   │   ├── after-main-24.png
│       │   │   ├── after-main-changed.jpg
│       │   │   ├── after-print-26.png
│       │   │   ├── after-print-changed.jpg
│       │   │   ├── after-reading-20.png
│       │   │   ├── after-reading-changed.jpg
│       │   │   ├── after-spacing-proof-1.png
│       │   │   ├── after-spacing-proof-compact-1.png
│       │   │   ├── after-spacing-proof-relaxed-1.png
│       │   │   ├── after-spacing-proof-unit5-1.png
│       │   │   ├── before-main-16.png
│       │   │   ├── before-main-20.png
│       │   │   ├── before-main-24.png
│       │   │   ├── before-main-changed.jpg
│       │   │   ├── before-print-26.png
│       │   │   ├── before-print-changed.jpg
│       │   │   ├── before-reading-20.png
│       │   │   ├── before-reading-changed.jpg
│       │   │   ├── control-spacing-proof-1.png
│       │   │   ├── control-spacing-proof-compact-1.png
│       │   │   ├── control-spacing-proof-relaxed-1.png
│       │   │   ├── control-spacing-proof-unit5-1.png
│       │   │   ├── main-07.png
│       │   │   ├── main-17.png
│       │   │   ├── main-18.png
│       │   │   ├── main-19.png
│       │   │   ├── main-20.png
│       │   │   ├── main-24.png
│       │   │   ├── print-26.png
│       │   │   ├── reading-16.png
│       │   │   ├── spacing-proof-1.png
│       │   │   ├── spacing-proof-compact-1.png
│       │   │   ├── spacing-proof-relaxed-1.png
│       │   │   └── spacing-proof-unit5-1.png
│       │   ├── standalone/
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   └── vnthptbook.sty
│       │   ├── before-manifest.json
│       │   ├── build-cases.py
│       │   ├── converge.py
│       │   ├── convergence.json
│       │   ├── README.md
│       │   ├── REVIEW.md
│       │   ├── source-changes.diff
│       │   ├── spacing-proof.tex
│       │   ├── validate.py
│       │   └── validation.json
│       ├── step5-2026-11-07/
│       │   ├── after/
│       │   │   ├── a4-pass1.txt
│       │   │   ├── a4-pass2.txt
│       │   │   ├── a4-pass3.txt
│       │   │   ├── a4.pdf
│       │   │   ├── a4.tex
│       │   │   ├── a4.vndata
│       │   │   ├── a4.vnsol
│       │   │   ├── accessibility-test-pass1.txt
│       │   │   ├── accessibility-test-pass2.txt
│       │   │   ├── accessibility-test-pass3.txt
│       │   │   ├── accessibility-test.pdf
│       │   │   ├── accessibility-test.tex
│       │   │   ├── accessibility-test.vndata
│       │   │   ├── accessibility-test.vnsol
│       │   │   ├── analytics-test.tex
│       │   │   ├── column-transitions-flow-pass1.txt
│       │   │   ├── column-transitions-flow-pass2.txt
│       │   │   ├── column-transitions-flow-pass3.txt
│       │   │   ├── column-transitions-flow-pass4.txt
│       │   │   ├── column-transitions-flow.pdf
│       │   │   ├── column-transitions-flow.tex
│       │   │   ├── column-transitions-flow.vndata
│       │   │   ├── column-transitions-flow.vnsol
│       │   │   ├── column-transitions-inherit-pass1.txt
│       │   │   ├── column-transitions-inherit-pass2.txt
│       │   │   ├── column-transitions-inherit-pass3.txt
│       │   │   ├── column-transitions-inherit.pdf
│       │   │   ├── column-transitions-inherit.tex
│       │   │   ├── column-transitions-inherit.vndata
│       │   │   ├── column-transitions-inherit.vnsol
│       │   │   ├── column-transitions-pass1.txt
│       │   │   ├── column-transitions-pass2.txt
│       │   │   ├── column-transitions-pass3.txt
│       │   │   ├── column-transitions-reading-pass1.txt
│       │   │   ├── column-transitions-reading-pass2.txt
│       │   │   ├── column-transitions-reading-pass3.txt
│       │   │   ├── column-transitions-reading.pdf
│       │   │   ├── column-transitions-reading.tex
│       │   │   ├── column-transitions-reading.vndata
│       │   │   ├── column-transitions-reading.vnsol
│       │   │   ├── column-transitions.pdf
│       │   │   ├── column-transitions.tex
│       │   │   ├── column-transitions.vndata
│       │   │   ├── column-transitions.vnsol
│       │   │   ├── columns-test-pass1.txt
│       │   │   ├── columns-test-pass2.txt
│       │   │   ├── columns-test-pass3.txt
│       │   │   ├── columns-test-pass4.txt
│       │   │   ├── columns-test.pdf
│       │   │   ├── columns-test.tex
│       │   │   ├── columns-test.vndata
│       │   │   ├── columns-test.vnsol
│       │   │   ├── compact-pass1.txt
│       │   │   ├── compact-pass2.txt
│       │   │   ├── compact-pass3.txt
│       │   │   ├── compact-pass4.txt
│       │   │   ├── compact.pdf
│       │   │   ├── compact.tex
│       │   │   ├── compact.vndata
│       │   │   ├── compact.vnsol
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly-pass1.txt
│       │   │   ├── keyonly-pass2.txt
│       │   │   ├── keyonly-pass3.txt
│       │   │   ├── keyonly.pdf
│       │   │   ├── keyonly.tex
│       │   │   ├── keyonly.vndata
│       │   │   ├── keyonly.vnsol
│       │   │   ├── legacy-math.tex
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main-pass4.txt
│       │   │   ├── main-softbadge-pass1.txt
│       │   │   ├── main-softbadge-pass2.txt
│       │   │   ├── main-softbadge-pass3.txt
│       │   │   ├── main-softbadge-pass4.txt
│       │   │   ├── main-softbadge.pdf
│       │   │   ├── main-softbadge.tex
│       │   │   ├── main-softbadge.vndata
│       │   │   ├── main-softbadge.vnsol
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── pageflow-regression-pass1.txt
│       │   │   ├── pageflow-regression-pass2.txt
│       │   │   ├── pageflow-regression-pass3.txt
│       │   │   ├── pageflow-regression-pass4.txt
│       │   │   ├── pageflow-regression.pdf
│       │   │   ├── pageflow-regression.tex
│       │   │   ├── pageflow-regression.vndata
│       │   │   ├── pageflow-regression.vnsol
│       │   │   ├── print-a4-pass1.txt
│       │   │   ├── print-a4-pass2.txt
│       │   │   ├── print-a4-pass3.txt
│       │   │   ├── print-a4.pdf
│       │   │   ├── print-a4.tex
│       │   │   ├── print-a4.vndata
│       │   │   ├── print-a4.vnsol
│       │   │   ├── print-pass1.txt
│       │   │   ├── print-pass2.txt
│       │   │   ├── print-pass3.txt
│       │   │   ├── print-pass4.txt
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── print.vnsol
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4-pass1.txt
│       │   │   ├── reading-a4-pass2.txt
│       │   │   ├── reading-a4-pass3.txt
│       │   │   ├── reading-a4.pdf
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-a4.vndata
│       │   │   ├── reading-a4.vnsol
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading-pass1.txt
│       │   │   ├── reading-pass2.txt
│       │   │   ├── reading-pass3.txt
│       │   │   ├── reading-pass4.txt
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── reading.vnsol
│       │   │   ├── README.md
│       │   │   ├── relaxed-pass1.txt
│       │   │   ├── relaxed-pass2.txt
│       │   │   ├── relaxed-pass3.txt
│       │   │   ├── relaxed-pass4.txt
│       │   │   ├── relaxed.pdf
│       │   │   ├── relaxed.tex
│       │   │   ├── relaxed.vndata
│       │   │   ├── relaxed.vnsol
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test-pass1.txt
│       │   │   ├── semantic-test-pass2.txt
│       │   │   ├── semantic-test-pass3.txt
│       │   │   ├── semantic-test.pdf
│       │   │   ├── semantic-test.tex
│       │   │   ├── semantic-test.vndata
│       │   │   ├── semantic-test.vnsol
│       │   │   ├── spacing-proof-compact-pass1.txt
│       │   │   ├── spacing-proof-compact-pass2.txt
│       │   │   ├── spacing-proof-compact-pass3.txt
│       │   │   ├── spacing-proof-compact.pdf
│       │   │   ├── spacing-proof-compact.tex
│       │   │   ├── spacing-proof-compact.vndata
│       │   │   ├── spacing-proof-compact.vnsol
│       │   │   ├── spacing-proof-custom-pass1.txt
│       │   │   ├── spacing-proof-custom-pass2.txt
│       │   │   ├── spacing-proof-custom-pass3.txt
│       │   │   ├── spacing-proof-custom.pdf
│       │   │   ├── spacing-proof-custom.tex
│       │   │   ├── spacing-proof-custom.vndata
│       │   │   ├── spacing-proof-custom.vnsol
│       │   │   ├── spacing-proof-pass1.txt
│       │   │   ├── spacing-proof-pass2.txt
│       │   │   ├── spacing-proof-pass3.txt
│       │   │   ├── spacing-proof-relaxed-pass1.txt
│       │   │   ├── spacing-proof-relaxed-pass2.txt
│       │   │   ├── spacing-proof-relaxed-pass3.txt
│       │   │   ├── spacing-proof-relaxed.pdf
│       │   │   ├── spacing-proof-relaxed.tex
│       │   │   ├── spacing-proof-relaxed.vndata
│       │   │   ├── spacing-proof-relaxed.vnsol
│       │   │   ├── spacing-proof-unit5-pass1.txt
│       │   │   ├── spacing-proof-unit5-pass2.txt
│       │   │   ├── spacing-proof-unit5-pass3.txt
│       │   │   ├── spacing-proof-unit5.pdf
│       │   │   ├── spacing-proof-unit5.tex
│       │   │   ├── spacing-proof-unit5.vndata
│       │   │   ├── spacing-proof-unit5.vnsol
│       │   │   ├── spacing-proof.pdf
│       │   │   ├── spacing-proof.tex
│       │   │   ├── spacing-proof.vndata
│       │   │   ├── spacing-proof.vnsol
│       │   │   ├── support-proof-crimson-pass1.txt
│       │   │   ├── support-proof-crimson-pass2.txt
│       │   │   ├── support-proof-crimson-pass3.txt
│       │   │   ├── support-proof-crimson.pdf
│       │   │   ├── support-proof-crimson.tex
│       │   │   ├── support-proof-crimson.vndata
│       │   │   ├── support-proof-crimson.vnsol
│       │   │   ├── support-proof-forest-pass1.txt
│       │   │   ├── support-proof-forest-pass2.txt
│       │   │   ├── support-proof-forest-pass3.txt
│       │   │   ├── support-proof-forest.pdf
│       │   │   ├── support-proof-forest.tex
│       │   │   ├── support-proof-forest.vndata
│       │   │   ├── support-proof-forest.vnsol
│       │   │   ├── support-proof-pass1.txt
│       │   │   ├── support-proof-pass2.txt
│       │   │   ├── support-proof-pass3.txt
│       │   │   ├── support-proof-print-pass1.txt
│       │   │   ├── support-proof-print-pass2.txt
│       │   │   ├── support-proof-print-pass3.txt
│       │   │   ├── support-proof-print-softbadge-pass1.txt
│       │   │   ├── support-proof-print-softbadge-pass2.txt
│       │   │   ├── support-proof-print-softbadge-pass3.txt
│       │   │   ├── support-proof-print-softbadge-pass4.txt
│       │   │   ├── support-proof-print-softbadge.pdf
│       │   │   ├── support-proof-print-softbadge.tex
│       │   │   ├── support-proof-print-softbadge.vndata
│       │   │   ├── support-proof-print-softbadge.vnsol
│       │   │   ├── support-proof-print.pdf
│       │   │   ├── support-proof-print.tex
│       │   │   ├── support-proof-print.vndata
│       │   │   ├── support-proof-print.vnsol
│       │   │   ├── support-proof-softbadge-pass1.txt
│       │   │   ├── support-proof-softbadge-pass2.txt
│       │   │   ├── support-proof-softbadge-pass3.txt
│       │   │   ├── support-proof-softbadge.pdf
│       │   │   ├── support-proof-softbadge.tex
│       │   │   ├── support-proof-softbadge.vndata
│       │   │   ├── support-proof-softbadge.vnsol
│       │   │   ├── support-proof.pdf
│       │   │   ├── support-proof.tex
│       │   │   ├── support-proof.vndata
│       │   │   ├── support-proof.vnsol
│       │   │   ├── teacher-pass1.txt
│       │   │   ├── teacher-pass2.txt
│       │   │   ├── teacher-pass3.txt
│       │   │   ├── teacher.pdf
│       │   │   ├── teacher.tex
│       │   │   ├── teacher.vndata
│       │   │   ├── teacher.vnsol
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── before/
│       │   │   ├── a4.tex
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── build-standalone.py
│       │   │   ├── columns-test.tex
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── FEATURES.md
│       │   │   ├── GUIDE-v3.0.md
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly.tex
│       │   │   ├── legacy-math.tex
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── print-a4.tex
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── README.md
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── teacher.tex
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── control/
│       │   │   ├── support-proof-pass1.txt
│       │   │   ├── support-proof-pass2.txt
│       │   │   ├── support-proof-pass3.txt
│       │   │   ├── support-proof-print-pass1.txt
│       │   │   ├── support-proof-print-pass2.txt
│       │   │   ├── support-proof-print-pass3.txt
│       │   │   ├── support-proof-print.pdf
│       │   │   ├── support-proof-print.tex
│       │   │   ├── support-proof-print.vndata
│       │   │   ├── support-proof-print.vnsol
│       │   │   ├── support-proof.pdf
│       │   │   ├── support-proof.tex
│       │   │   ├── support-proof.vndata
│       │   │   ├── support-proof.vnsol
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── evidence/
│       │   │   ├── after-main-17.png
│       │   │   ├── after-main-18.png
│       │   │   ├── after-main-19.png
│       │   │   ├── after-main-20.png
│       │   │   ├── after-main-24.png
│       │   │   ├── after-print-21.png
│       │   │   ├── after-print-22.png
│       │   │   ├── after-print-23.png
│       │   │   ├── after-print-26.png
│       │   │   ├── before-main-17.png
│       │   │   ├── before-main-18.png
│       │   │   ├── before-main-19.png
│       │   │   ├── before-main-20.png
│       │   │   ├── before-main-24.png
│       │   │   ├── before-print-21.png
│       │   │   ├── before-print-22.png
│       │   │   ├── before-print-23.png
│       │   │   ├── before-print-26.png
│       │   │   ├── continued-04.png
│       │   │   ├── continued-05.png
│       │   │   ├── continued-06.png
│       │   │   ├── control-support-proof-1.png
│       │   │   ├── main-16.png
│       │   │   ├── main-17.png
│       │   │   ├── main-18.png
│       │   │   ├── main-20.png
│       │   │   ├── main-24.png
│       │   │   ├── main-overview-1.jpg
│       │   │   ├── main-overview-2.jpg
│       │   │   ├── main-overview-3.jpg
│       │   │   ├── print-overview-1.jpg
│       │   │   ├── print-overview-2.jpg
│       │   │   ├── print-overview-3.jpg
│       │   │   ├── reading-overview-1.jpg
│       │   │   ├── reading-overview-2.jpg
│       │   │   ├── reading-overview-3.jpg
│       │   │   ├── support-proof-1.png
│       │   │   ├── support-proof-2.png
│       │   │   ├── support-proof-3.png
│       │   │   ├── support-proof-crimson-1.png
│       │   │   ├── support-proof-crimson-2.png
│       │   │   ├── support-proof-crimson-3.png
│       │   │   ├── support-proof-forest-1.png
│       │   │   ├── support-proof-forest-2.png
│       │   │   ├── support-proof-forest-3.png
│       │   │   ├── support-proof-print-1.png
│       │   │   ├── support-proof-print-2.png
│       │   │   ├── support-proof-print-3.png
│       │   │   ├── support-proof-print-softbadge-1.png
│       │   │   ├── support-proof-print-softbadge-2.png
│       │   │   ├── support-proof-print-softbadge-3.png
│       │   │   ├── support-proof-softbadge-1.png
│       │   │   ├── support-proof-softbadge-2.png
│       │   │   └── support-proof-softbadge-3.png
│       │   ├── standalone/
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   └── vnthptbook.sty
│       │   ├── before-manifest.json
│       │   ├── build-cases.py
│       │   ├── converge.py
│       │   ├── convergence.json
│       │   ├── reading-order.json
│       │   ├── README.md
│       │   ├── REVIEW.md
│       │   ├── source-changes.diff
│       │   ├── support-proof.tex
│       │   ├── validate.py
│       │   └── validation.json
│       ├── step6-2026-11-07/
│       │   ├── after/
│       │   │   ├── a4-pass1.txt
│       │   │   ├── a4-pass2.txt
│       │   │   ├── a4-pass3.txt
│       │   │   ├── a4.pdf
│       │   │   ├── a4.tex
│       │   │   ├── a4.vndata
│       │   │   ├── a4.vnsol
│       │   │   ├── accessibility-test-pass1.txt
│       │   │   ├── accessibility-test-pass2.txt
│       │   │   ├── accessibility-test-pass3.txt
│       │   │   ├── accessibility-test.pdf
│       │   │   ├── accessibility-test.tex
│       │   │   ├── accessibility-test.vndata
│       │   │   ├── accessibility-test.vnsol
│       │   │   ├── analytics-test.tex
│       │   │   ├── column-transitions-flow-pass1.txt
│       │   │   ├── column-transitions-flow-pass2.txt
│       │   │   ├── column-transitions-flow-pass3.txt
│       │   │   ├── column-transitions-flow-pass4.txt
│       │   │   ├── column-transitions-flow.pdf
│       │   │   ├── column-transitions-flow.tex
│       │   │   ├── column-transitions-flow.vndata
│       │   │   ├── column-transitions-flow.vnsol
│       │   │   ├── column-transitions-inherit-pass1.txt
│       │   │   ├── column-transitions-inherit-pass2.txt
│       │   │   ├── column-transitions-inherit-pass3.txt
│       │   │   ├── column-transitions-inherit.pdf
│       │   │   ├── column-transitions-inherit.tex
│       │   │   ├── column-transitions-inherit.vndata
│       │   │   ├── column-transitions-inherit.vnsol
│       │   │   ├── column-transitions-pass1.txt
│       │   │   ├── column-transitions-pass2.txt
│       │   │   ├── column-transitions-pass3.txt
│       │   │   ├── column-transitions-reading-pass1.txt
│       │   │   ├── column-transitions-reading-pass2.txt
│       │   │   ├── column-transitions-reading-pass3.txt
│       │   │   ├── column-transitions-reading.pdf
│       │   │   ├── column-transitions-reading.tex
│       │   │   ├── column-transitions-reading.vndata
│       │   │   ├── column-transitions-reading.vnsol
│       │   │   ├── column-transitions.pdf
│       │   │   ├── column-transitions.tex
│       │   │   ├── column-transitions.vndata
│       │   │   ├── column-transitions.vnsol
│       │   │   ├── columns-test-pass1.txt
│       │   │   ├── columns-test-pass2.txt
│       │   │   ├── columns-test-pass3.txt
│       │   │   ├── columns-test-pass4.txt
│       │   │   ├── columns-test.pdf
│       │   │   ├── columns-test.tex
│       │   │   ├── columns-test.vndata
│       │   │   ├── columns-test.vnsol
│       │   │   ├── compact-pass1.txt
│       │   │   ├── compact-pass2.txt
│       │   │   ├── compact-pass3.txt
│       │   │   ├── compact-pass4.txt
│       │   │   ├── compact.pdf
│       │   │   ├── compact.tex
│       │   │   ├── compact.vndata
│       │   │   ├── compact.vnsol
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly-pass1.txt
│       │   │   ├── keyonly-pass2.txt
│       │   │   ├── keyonly-pass3.txt
│       │   │   ├── keyonly.pdf
│       │   │   ├── keyonly.tex
│       │   │   ├── keyonly.vndata
│       │   │   ├── keyonly.vnsol
│       │   │   ├── legacy-math.tex
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main-pass4.txt
│       │   │   ├── main-rule-proof-pass1.txt
│       │   │   ├── main-rule-proof-pass2.txt
│       │   │   ├── main-rule-proof-pass3.txt
│       │   │   ├── main-rule-proof.pdf
│       │   │   ├── main-rule-proof.tex
│       │   │   ├── main-rule-proof.vndata
│       │   │   ├── main-rule-proof.vnsol
│       │   │   ├── main-softbadge-pass1.txt
│       │   │   ├── main-softbadge-pass2.txt
│       │   │   ├── main-softbadge-pass3.txt
│       │   │   ├── main-softbadge-pass4.txt
│       │   │   ├── main-softbadge.pdf
│       │   │   ├── main-softbadge.tex
│       │   │   ├── main-softbadge.vndata
│       │   │   ├── main-softbadge.vnsol
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-empty-pass1.txt
│       │   │   ├── navigation-empty-pass2.txt
│       │   │   ├── navigation-empty-pass3.txt
│       │   │   ├── navigation-empty.pdf
│       │   │   ├── navigation-empty.tex
│       │   │   ├── navigation-empty.vndata
│       │   │   ├── navigation-empty.vnsol
│       │   │   ├── navigation-minimal-pass1.txt
│       │   │   ├── navigation-minimal-pass2.txt
│       │   │   ├── navigation-minimal-pass3.txt
│       │   │   ├── navigation-minimal.pdf
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── navigation-minimal.vndata
│       │   │   ├── navigation-minimal.vnsol
│       │   │   ├── navigation-proof-forest-pass1.txt
│       │   │   ├── navigation-proof-forest-pass2.txt
│       │   │   ├── navigation-proof-forest-pass3.txt
│       │   │   ├── navigation-proof-forest.pdf
│       │   │   ├── navigation-proof-forest.tex
│       │   │   ├── navigation-proof-forest.vndata
│       │   │   ├── navigation-proof-forest.vnsol
│       │   │   ├── navigation-proof-large-pass1.txt
│       │   │   ├── navigation-proof-large-pass2.txt
│       │   │   ├── navigation-proof-large-pass3.txt
│       │   │   ├── navigation-proof-large-pass4.txt
│       │   │   ├── navigation-proof-large.pdf
│       │   │   ├── navigation-proof-large.tex
│       │   │   ├── navigation-proof-large.vndata
│       │   │   ├── navigation-proof-large.vnsol
│       │   │   ├── navigation-proof-no-toc-pass1.txt
│       │   │   ├── navigation-proof-no-toc-pass2.txt
│       │   │   ├── navigation-proof-no-toc-pass3.txt
│       │   │   ├── navigation-proof-no-toc-pass4.txt
│       │   │   ├── navigation-proof-no-toc.pdf
│       │   │   ├── navigation-proof-no-toc.tex
│       │   │   ├── navigation-proof-no-toc.vndata
│       │   │   ├── navigation-proof-no-toc.vnsol
│       │   │   ├── navigation-proof-pass1.txt
│       │   │   ├── navigation-proof-pass2.txt
│       │   │   ├── navigation-proof-pass3.txt
│       │   │   ├── navigation-proof-pass4.txt
│       │   │   ├── navigation-proof-print-pass1.txt
│       │   │   ├── navigation-proof-print-pass2.txt
│       │   │   ├── navigation-proof-print-pass3.txt
│       │   │   ├── navigation-proof-print.pdf
│       │   │   ├── navigation-proof-print.tex
│       │   │   ├── navigation-proof-print.vndata
│       │   │   ├── navigation-proof-print.vnsol
│       │   │   ├── navigation-proof-teacher-pass1.txt
│       │   │   ├── navigation-proof-teacher-pass2.txt
│       │   │   ├── navigation-proof-teacher-pass3.txt
│       │   │   ├── navigation-proof-teacher.pdf
│       │   │   ├── navigation-proof-teacher.tex
│       │   │   ├── navigation-proof-teacher.vndata
│       │   │   ├── navigation-proof-teacher.vnsol
│       │   │   ├── navigation-proof.pdf
│       │   │   ├── navigation-proof.tex
│       │   │   ├── navigation-proof.vndata
│       │   │   ├── navigation-proof.vnsol
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── pageflow-regression-pass1.txt
│       │   │   ├── pageflow-regression-pass2.txt
│       │   │   ├── pageflow-regression-pass3.txt
│       │   │   ├── pageflow-regression-pass4.txt
│       │   │   ├── pageflow-regression.pdf
│       │   │   ├── pageflow-regression.tex
│       │   │   ├── pageflow-regression.vndata
│       │   │   ├── pageflow-regression.vnsol
│       │   │   ├── print-a4-pass1.txt
│       │   │   ├── print-a4-pass2.txt
│       │   │   ├── print-a4-pass3.txt
│       │   │   ├── print-a4.pdf
│       │   │   ├── print-a4.tex
│       │   │   ├── print-a4.vndata
│       │   │   ├── print-a4.vnsol
│       │   │   ├── print-pass1.txt
│       │   │   ├── print-pass2.txt
│       │   │   ├── print-pass3.txt
│       │   │   ├── print-pass4.txt
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── print.vnsol
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4-pass1.txt
│       │   │   ├── reading-a4-pass2.txt
│       │   │   ├── reading-a4-pass3.txt
│       │   │   ├── reading-a4.pdf
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-a4.vndata
│       │   │   ├── reading-a4.vnsol
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading-pass1.txt
│       │   │   ├── reading-pass2.txt
│       │   │   ├── reading-pass3.txt
│       │   │   ├── reading-pass4.txt
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── reading.vnsol
│       │   │   ├── README.md
│       │   │   ├── relaxed-pass1.txt
│       │   │   ├── relaxed-pass2.txt
│       │   │   ├── relaxed-pass3.txt
│       │   │   ├── relaxed-pass4.txt
│       │   │   ├── relaxed.pdf
│       │   │   ├── relaxed.tex
│       │   │   ├── relaxed.vndata
│       │   │   ├── relaxed.vnsol
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test-pass1.txt
│       │   │   ├── semantic-test-pass2.txt
│       │   │   ├── semantic-test-pass3.txt
│       │   │   ├── semantic-test.pdf
│       │   │   ├── semantic-test.tex
│       │   │   ├── semantic-test.vndata
│       │   │   ├── semantic-test.vnsol
│       │   │   ├── spacing-proof-compact-pass1.txt
│       │   │   ├── spacing-proof-compact-pass2.txt
│       │   │   ├── spacing-proof-compact-pass3.txt
│       │   │   ├── spacing-proof-compact.pdf
│       │   │   ├── spacing-proof-compact.tex
│       │   │   ├── spacing-proof-compact.vndata
│       │   │   ├── spacing-proof-compact.vnsol
│       │   │   ├── spacing-proof-custom-pass1.txt
│       │   │   ├── spacing-proof-custom-pass2.txt
│       │   │   ├── spacing-proof-custom-pass3.txt
│       │   │   ├── spacing-proof-custom.pdf
│       │   │   ├── spacing-proof-custom.tex
│       │   │   ├── spacing-proof-custom.vndata
│       │   │   ├── spacing-proof-custom.vnsol
│       │   │   ├── spacing-proof-pass1.txt
│       │   │   ├── spacing-proof-pass2.txt
│       │   │   ├── spacing-proof-pass3.txt
│       │   │   ├── spacing-proof-relaxed-pass1.txt
│       │   │   ├── spacing-proof-relaxed-pass2.txt
│       │   │   ├── spacing-proof-relaxed-pass3.txt
│       │   │   ├── spacing-proof-relaxed.pdf
│       │   │   ├── spacing-proof-relaxed.tex
│       │   │   ├── spacing-proof-relaxed.vndata
│       │   │   ├── spacing-proof-relaxed.vnsol
│       │   │   ├── spacing-proof-unit5-pass1.txt
│       │   │   ├── spacing-proof-unit5-pass2.txt
│       │   │   ├── spacing-proof-unit5-pass3.txt
│       │   │   ├── spacing-proof-unit5.pdf
│       │   │   ├── spacing-proof-unit5.tex
│       │   │   ├── spacing-proof-unit5.vndata
│       │   │   ├── spacing-proof-unit5.vnsol
│       │   │   ├── spacing-proof.pdf
│       │   │   ├── spacing-proof.tex
│       │   │   ├── spacing-proof.vndata
│       │   │   ├── spacing-proof.vnsol
│       │   │   ├── support-proof-crimson-pass1.txt
│       │   │   ├── support-proof-crimson-pass2.txt
│       │   │   ├── support-proof-crimson-pass3.txt
│       │   │   ├── support-proof-crimson.pdf
│       │   │   ├── support-proof-crimson.tex
│       │   │   ├── support-proof-crimson.vndata
│       │   │   ├── support-proof-crimson.vnsol
│       │   │   ├── support-proof-forest-pass1.txt
│       │   │   ├── support-proof-forest-pass2.txt
│       │   │   ├── support-proof-forest-pass3.txt
│       │   │   ├── support-proof-forest.pdf
│       │   │   ├── support-proof-forest.tex
│       │   │   ├── support-proof-forest.vndata
│       │   │   ├── support-proof-forest.vnsol
│       │   │   ├── support-proof-pass1.txt
│       │   │   ├── support-proof-pass2.txt
│       │   │   ├── support-proof-pass3.txt
│       │   │   ├── support-proof-print-pass1.txt
│       │   │   ├── support-proof-print-pass2.txt
│       │   │   ├── support-proof-print-pass3.txt
│       │   │   ├── support-proof-print-softbadge-pass1.txt
│       │   │   ├── support-proof-print-softbadge-pass2.txt
│       │   │   ├── support-proof-print-softbadge-pass3.txt
│       │   │   ├── support-proof-print-softbadge-pass4.txt
│       │   │   ├── support-proof-print-softbadge.pdf
│       │   │   ├── support-proof-print-softbadge.tex
│       │   │   ├── support-proof-print-softbadge.vndata
│       │   │   ├── support-proof-print-softbadge.vnsol
│       │   │   ├── support-proof-print.pdf
│       │   │   ├── support-proof-print.tex
│       │   │   ├── support-proof-print.vndata
│       │   │   ├── support-proof-print.vnsol
│       │   │   ├── support-proof-softbadge-pass1.txt
│       │   │   ├── support-proof-softbadge-pass2.txt
│       │   │   ├── support-proof-softbadge-pass3.txt
│       │   │   ├── support-proof-softbadge.pdf
│       │   │   ├── support-proof-softbadge.tex
│       │   │   ├── support-proof-softbadge.vndata
│       │   │   ├── support-proof-softbadge.vnsol
│       │   │   ├── support-proof.pdf
│       │   │   ├── support-proof.tex
│       │   │   ├── support-proof.vndata
│       │   │   ├── support-proof.vnsol
│       │   │   ├── teacher-pass1.txt
│       │   │   ├── teacher-pass2.txt
│       │   │   ├── teacher-pass3.txt
│       │   │   ├── teacher.pdf
│       │   │   ├── teacher.tex
│       │   │   ├── teacher.vndata
│       │   │   ├── teacher.vnsol
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── before/
│       │   │   ├── a4.tex
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── build-standalone.py
│       │   │   ├── columns-test.tex
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── FEATURES.md
│       │   │   ├── GUIDE-v3.0.md
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly.tex
│       │   │   ├── legacy-math.tex
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── print-a4.tex
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── README.md
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── teacher.tex
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── control/
│       │   │   ├── navigation-proof-forest-pass1.txt
│       │   │   ├── navigation-proof-forest-pass2.txt
│       │   │   ├── navigation-proof-forest-pass3.txt
│       │   │   ├── navigation-proof-forest.pdf
│       │   │   ├── navigation-proof-forest.tex
│       │   │   ├── navigation-proof-forest.vndata
│       │   │   ├── navigation-proof-forest.vnsol
│       │   │   ├── navigation-proof-no-toc-pass1.txt
│       │   │   ├── navigation-proof-no-toc-pass2.txt
│       │   │   ├── navigation-proof-no-toc-pass3.txt
│       │   │   ├── navigation-proof-no-toc.pdf
│       │   │   ├── navigation-proof-no-toc.tex
│       │   │   ├── navigation-proof-no-toc.vndata
│       │   │   ├── navigation-proof-no-toc.vnsol
│       │   │   ├── navigation-proof-pass1.txt
│       │   │   ├── navigation-proof-pass2.txt
│       │   │   ├── navigation-proof-pass3.txt
│       │   │   ├── navigation-proof-teacher-pass1.txt
│       │   │   ├── navigation-proof-teacher-pass2.txt
│       │   │   ├── navigation-proof-teacher-pass3.txt
│       │   │   ├── navigation-proof-teacher.pdf
│       │   │   ├── navigation-proof-teacher.tex
│       │   │   ├── navigation-proof-teacher.vndata
│       │   │   ├── navigation-proof-teacher.vnsol
│       │   │   ├── navigation-proof.pdf
│       │   │   ├── navigation-proof.tex
│       │   │   ├── navigation-proof.vndata
│       │   │   ├── navigation-proof.vnsol
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── evidence/
│       │   │   ├── after-main-07.png
│       │   │   ├── after-main-08.png
│       │   │   ├── after-main-09.png
│       │   │   ├── after-main-10.png
│       │   │   ├── after-main-15.png
│       │   │   ├── after-main-footer.png
│       │   │   ├── after-navigation-proof-03.png
│       │   │   ├── after-navigation-proof-05.png
│       │   │   ├── after-navigation-proof-forest-03.png
│       │   │   ├── after-navigation-proof-forest-05.png
│       │   │   ├── after-navigation-proof-no-toc-02.png
│       │   │   ├── after-navigation-proof-no-toc-04.png
│       │   │   ├── after-navigation-proof-teacher-02.png
│       │   │   ├── after-navigation-proof-teacher-03.png
│       │   │   ├── after-navigation-proof-teacher-04.png
│       │   │   ├── after-navigation-proof-teacher-05.png
│       │   │   ├── after-print-09.png
│       │   │   ├── after-print-footer.png
│       │   │   ├── before-main-07.png
│       │   │   ├── before-main-08.png
│       │   │   ├── before-main-09.png
│       │   │   ├── before-main-10.png
│       │   │   ├── before-main-15.png
│       │   │   ├── before-main-footer.png
│       │   │   ├── before-print-09.png
│       │   │   ├── before-print-footer.png
│       │   │   ├── control-navigation-proof-03.png
│       │   │   ├── control-navigation-proof-05.png
│       │   │   ├── control-navigation-proof-forest-03.png
│       │   │   ├── control-navigation-proof-forest-05.png
│       │   │   ├── control-navigation-proof-no-toc-02.png
│       │   │   ├── control-navigation-proof-no-toc-04.png
│       │   │   ├── control-navigation-proof-teacher-02.png
│       │   │   ├── control-navigation-proof-teacher-03.png
│       │   │   ├── control-navigation-proof-teacher-04.png
│       │   │   ├── control-navigation-proof-teacher-05.png
│       │   │   ├── main-07.png
│       │   │   ├── main-17.png
│       │   │   ├── main-19.png
│       │   │   ├── main-overview-1.jpg
│       │   │   ├── main-overview-2.jpg
│       │   │   ├── main-overview-3.jpg
│       │   │   ├── navigation-empty-01.png
│       │   │   ├── navigation-minimal-01.png
│       │   │   ├── navigation-proof-large-01.png
│       │   │   ├── navigation-proof-large-05.png
│       │   │   ├── print-overview-1.jpg
│       │   │   ├── print-overview-2.jpg
│       │   │   ├── print-overview-3.jpg
│       │   │   ├── reading-overview-1.jpg
│       │   │   ├── reading-overview-2.jpg
│       │   │   ├── reading-overview-3.jpg
│       │   │   └── teacher-07.png
│       │   ├── standalone/
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   └── vnthptbook.sty
│       │   ├── before-manifest.json
│       │   ├── build-cases.py
│       │   ├── converge.py
│       │   ├── convergence.json
│       │   ├── navigation-empty.tex
│       │   ├── navigation-proof.tex
│       │   ├── reading-order.json
│       │   ├── README.md
│       │   ├── REVIEW.md
│       │   ├── source-changes.diff
│       │   ├── validate.py
│       │   └── validation.json
│       ├── support-roles-step7-2026-11-09/
│       │   ├── after/
│       │   │   ├── a4-pass1.txt
│       │   │   ├── a4-pass2.txt
│       │   │   ├── a4-pass3.txt
│       │   │   ├── a4.pdf
│       │   │   ├── a4.tex
│       │   │   ├── a4.vndata
│       │   │   ├── a4.vnsol
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── columns-test.tex
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly.tex
│       │   │   ├── legacy-math.tex
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── print-a4.tex
│       │   │   ├── print-pass1.txt
│       │   │   ├── print-pass2.txt
│       │   │   ├── print-pass3.txt
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── print.vnsol
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading-pass1.txt
│       │   │   ├── reading-pass2.txt
│       │   │   ├── reading-pass3.txt
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── reading.vnsol
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── support-continuation-pass1.txt
│       │   │   ├── support-continuation-pass2.txt
│       │   │   ├── support-continuation-pass3.txt
│       │   │   ├── support-continuation.pdf
│       │   │   ├── support-continuation.tex
│       │   │   ├── support-continuation.vndata
│       │   │   ├── support-continuation.vnsol
│       │   │   ├── support-proof-crimson-pass1.txt
│       │   │   ├── support-proof-crimson-pass2.txt
│       │   │   ├── support-proof-crimson-pass3.txt
│       │   │   ├── support-proof-crimson.pdf
│       │   │   ├── support-proof-crimson.tex
│       │   │   ├── support-proof-crimson.vndata
│       │   │   ├── support-proof-crimson.vnsol
│       │   │   ├── support-proof-forest.tex
│       │   │   ├── support-proof-pass1.txt
│       │   │   ├── support-proof-pass2.txt
│       │   │   ├── support-proof-pass3.txt
│       │   │   ├── support-proof-print-pass1.txt
│       │   │   ├── support-proof-print-pass2.txt
│       │   │   ├── support-proof-print-pass3.txt
│       │   │   ├── support-proof-print-softbadge.tex
│       │   │   ├── support-proof-print.pdf
│       │   │   ├── support-proof-print.tex
│       │   │   ├── support-proof-print.vndata
│       │   │   ├── support-proof-print.vnsol
│       │   │   ├── support-proof-softbadge.tex
│       │   │   ├── support-proof.pdf
│       │   │   ├── support-proof.tex
│       │   │   ├── support-proof.vndata
│       │   │   ├── support-proof.vnsol
│       │   │   ├── teacher-pass1.txt
│       │   │   ├── teacher-pass2.txt
│       │   │   ├── teacher-pass3.txt
│       │   │   ├── teacher.pdf
│       │   │   ├── teacher.tex
│       │   │   ├── teacher.vndata
│       │   │   ├── teacher.vnsol
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── REVIEW.md
│       │   └── support-samples.png
│       ├── type-navigation-baseline-2026-11-09/
│       │   ├── contact-sheet.png
│       │   ├── legacy-math.pdf
│       │   ├── legacy-math.vndata
│       │   ├── legacy-math.vnsol
│       │   ├── page-map.json
│       │   └── REVIEW.md
│       ├── type-role-step2-2026-11-09/
│       │   ├── after/
│       │   │   ├── a4-pass1.txt
│       │   │   ├── a4-pass2.txt
│       │   │   ├── a4-pass3.txt
│       │   │   ├── a4.pdf
│       │   │   ├── a4.tex
│       │   │   ├── a4.vndata
│       │   │   ├── a4.vnsol
│       │   │   ├── accessibility-test.tex
│       │   │   ├── analytics-test.tex
│       │   │   ├── columns-test.tex
│       │   │   ├── compact.tex
│       │   │   ├── cover-crowded.tex
│       │   │   ├── cover-dense.tex
│       │   │   ├── cover-long-a4-print.tex
│       │   │   ├── cover-long-a4.tex
│       │   │   ├── cover-long-print.tex
│       │   │   ├── cover-long.tex
│       │   │   ├── data-proof-a.tex
│       │   │   ├── data-proof-b.tex
│       │   │   ├── data-proof-content.tex
│       │   │   ├── design-test.tex
│       │   │   ├── jacket-a4.tex
│       │   │   ├── jacket-long-print.tex
│       │   │   ├── jacket-long.tex
│       │   │   ├── jacket-print.tex
│       │   │   ├── jacket-thin.tex
│       │   │   ├── jacket.tex
│       │   │   ├── keyonly.tex
│       │   │   ├── legacy-math-pass1.txt
│       │   │   ├── legacy-math-pass2.txt
│       │   │   ├── legacy-math-pass3.txt
│       │   │   ├── legacy-math.pdf
│       │   │   ├── legacy-math.tex
│       │   │   ├── legacy-math.vndata
│       │   │   ├── legacy-math.vnsol
│       │   │   ├── main-pass1.txt
│       │   │   ├── main-pass2.txt
│       │   │   ├── main-pass3.txt
│       │   │   ├── main.pdf
│       │   │   ├── main.tex
│       │   │   ├── main.vndata
│       │   │   ├── main.vnsol
│       │   │   ├── navigation-minimal.tex
│       │   │   ├── navigation-proof-forest.tex
│       │   │   ├── navigation-proof-large.tex
│       │   │   ├── navigation-proof-no-toc.tex
│       │   │   ├── navigation-proof-pass1.txt
│       │   │   ├── navigation-proof-pass2.txt
│       │   │   ├── navigation-proof-pass3.txt
│       │   │   ├── navigation-proof-print.tex
│       │   │   ├── navigation-proof-teacher-pass1.txt
│       │   │   ├── navigation-proof-teacher-pass2.txt
│       │   │   ├── navigation-proof-teacher-pass3.txt
│       │   │   ├── navigation-proof-teacher.pdf
│       │   │   ├── navigation-proof-teacher.tex
│       │   │   ├── navigation-proof-teacher.vndata
│       │   │   ├── navigation-proof-teacher.vnsol
│       │   │   ├── navigation-proof.pdf
│       │   │   ├── navigation-proof.tex
│       │   │   ├── navigation-proof.vndata
│       │   │   ├── navigation-proof.vnsol
│       │   │   ├── omr-long-a4.tex
│       │   │   ├── omr-long-teacher.tex
│       │   │   ├── omr-long.tex
│       │   │   ├── omr-start.tex
│       │   │   ├── print-a4-pass1.txt
│       │   │   ├── print-a4-pass2.txt
│       │   │   ├── print-a4-pass3.txt
│       │   │   ├── print-a4.pdf
│       │   │   ├── print-a4.tex
│       │   │   ├── print-a4.vndata
│       │   │   ├── print-a4.vnsol
│       │   │   ├── print-pass1.txt
│       │   │   ├── print-pass2.txt
│       │   │   ├── print-pass3.txt
│       │   │   ├── print-simplex.tex
│       │   │   ├── print.pdf
│       │   │   ├── print.tex
│       │   │   ├── print.vndata
│       │   │   ├── print.vnsol
│       │   │   ├── profile-metrics-a4.tex
│       │   │   ├── profile-metrics-print-a4.tex
│       │   │   ├── profile-metrics-print.tex
│       │   │   ├── profile-metrics.tex
│       │   │   ├── query-test.tex
│       │   │   ├── reading-a4.tex
│       │   │   ├── reading-keyonly.tex
│       │   │   ├── reading-pass1.txt
│       │   │   ├── reading-pass2.txt
│       │   │   ├── reading-pass3.txt
│       │   │   ├── reading.pdf
│       │   │   ├── reading.tex
│       │   │   ├── reading.vndata
│       │   │   ├── reading.vnsol
│       │   │   ├── relaxed.tex
│       │   │   ├── scorecard-compact.tex
│       │   │   ├── semantic-test.tex
│       │   │   ├── teacher-pass1.txt
│       │   │   ├── teacher-pass2.txt
│       │   │   ├── teacher-pass3.txt
│       │   │   ├── teacher.pdf
│       │   │   ├── teacher.tex
│       │   │   ├── teacher.vndata
│       │   │   ├── teacher.vnsol
│       │   │   ├── vnthptbook-accessibility.code.tex
│       │   │   ├── vnthptbook-config.code.tex
│       │   │   ├── vnthptbook-data.code.tex
│       │   │   ├── vnthptbook-editorial.code.tex
│       │   │   ├── vnthptbook-foundation.code.tex
│       │   │   ├── vnthptbook-options.code.tex
│       │   │   ├── vnthptbook-questions.code.tex
│       │   │   ├── vnthptbook-solutions.code.tex
│       │   │   ├── vnthptbook-support.code.tex
│       │   │   └── vnthptbook.sty
│       │   ├── before-after.png
│       │   └── REVIEW.md
│       └── worksheets-step6-2026-11-09/
│           ├── after/
│           │   ├── checks/
│           │   │   └── verify-omr.py
│           │   ├── a4-pass1.txt
│           │   ├── a4-pass2.txt
│           │   ├── a4-pass3.txt
│           │   ├── a4.pdf
│           │   ├── a4.tex
│           │   ├── a4.vndata
│           │   ├── a4.vnsol
│           │   ├── accessibility-test.tex
│           │   ├── analytics-test.tex
│           │   ├── columns-test.tex
│           │   ├── compact.tex
│           │   ├── cover-crowded.tex
│           │   ├── cover-dense.tex
│           │   ├── cover-long-a4-print.tex
│           │   ├── cover-long-a4.tex
│           │   ├── cover-long-print.tex
│           │   ├── cover-long.tex
│           │   ├── data-proof-a.tex
│           │   ├── data-proof-b.tex
│           │   ├── data-proof-content.tex
│           │   ├── design-test.tex
│           │   ├── jacket-a4.tex
│           │   ├── jacket-long-print.tex
│           │   ├── jacket-long.tex
│           │   ├── jacket-print.tex
│           │   ├── jacket-thin.tex
│           │   ├── jacket.tex
│           │   ├── keyonly.tex
│           │   ├── legacy-math.tex
│           │   ├── main-pass1.txt
│           │   ├── main-pass2.txt
│           │   ├── main-pass3.txt
│           │   ├── main.pdf
│           │   ├── main.tex
│           │   ├── main.vndata
│           │   ├── main.vnsol
│           │   ├── navigation-minimal.tex
│           │   ├── omr-long-a4-pass1.txt
│           │   ├── omr-long-a4-pass2.txt
│           │   ├── omr-long-a4-pass3.txt
│           │   ├── omr-long-a4.pdf
│           │   ├── omr-long-a4.tex
│           │   ├── omr-long-a4.vndata
│           │   ├── omr-long-a4.vnsol
│           │   ├── omr-long-pass1.txt
│           │   ├── omr-long-pass2.txt
│           │   ├── omr-long-pass3.txt
│           │   ├── omr-long-teacher-pass1.txt
│           │   ├── omr-long-teacher-pass2.txt
│           │   ├── omr-long-teacher-pass3.txt
│           │   ├── omr-long-teacher.pdf
│           │   ├── omr-long-teacher.tex
│           │   ├── omr-long-teacher.vndata
│           │   ├── omr-long-teacher.vnsol
│           │   ├── omr-long.pdf
│           │   ├── omr-long.tex
│           │   ├── omr-long.vndata
│           │   ├── omr-long.vnsol
│           │   ├── omr-start-pass1.txt
│           │   ├── omr-start-pass2.txt
│           │   ├── omr-start-pass3.txt
│           │   ├── omr-start.pdf
│           │   ├── omr-start.tex
│           │   ├── omr-start.vndata
│           │   ├── omr-start.vnsol
│           │   ├── omr-validation.json
│           │   ├── print-a4.tex
│           │   ├── print-pass1.txt
│           │   ├── print-pass2.txt
│           │   ├── print-pass3.txt
│           │   ├── print-simplex.tex
│           │   ├── print.pdf
│           │   ├── print.tex
│           │   ├── print.vndata
│           │   ├── print.vnsol
│           │   ├── profile-metrics-a4.tex
│           │   ├── profile-metrics-print-a4.tex
│           │   ├── profile-metrics-print.tex
│           │   ├── profile-metrics.tex
│           │   ├── query-test.tex
│           │   ├── reading-a4.tex
│           │   ├── reading-keyonly.tex
│           │   ├── reading-pass1.txt
│           │   ├── reading-pass2.txt
│           │   ├── reading-pass3.txt
│           │   ├── reading.pdf
│           │   ├── reading.tex
│           │   ├── reading.vndata
│           │   ├── reading.vnsol
│           │   ├── relaxed.tex
│           │   ├── scorecard-compact-pass1.txt
│           │   ├── scorecard-compact-pass2.txt
│           │   ├── scorecard-compact-pass3.txt
│           │   ├── scorecard-compact.pdf
│           │   ├── scorecard-compact.tex
│           │   ├── scorecard-compact.vndata
│           │   ├── scorecard-compact.vnsol
│           │   ├── semantic-test.tex
│           │   ├── teacher-pass1.txt
│           │   ├── teacher-pass2.txt
│           │   ├── teacher-pass3.txt
│           │   ├── teacher.pdf
│           │   ├── teacher.tex
│           │   ├── teacher.vndata
│           │   ├── teacher.vnsol
│           │   ├── vnthptbook-accessibility.code.tex
│           │   ├── vnthptbook-config.code.tex
│           │   ├── vnthptbook-data.code.tex
│           │   ├── vnthptbook-editorial.code.tex
│           │   ├── vnthptbook-foundation.code.tex
│           │   ├── vnthptbook-options.code.tex
│           │   ├── vnthptbook-questions.code.tex
│           │   ├── vnthptbook-solutions.code.tex
│           │   ├── vnthptbook-support.code.tex
│           │   └── vnthptbook.sty
│           ├── before-after.png
│           └── REVIEW.md
├── src/
│   └── vnthptbook.sty
├── tests/
│   ├── cases/
│   │   ├── a4-build.txt
│   │   ├── a4.pdf
│   │   ├── a4.tex
│   │   ├── a4.vndata
│   │   ├── accessibility-test-build.txt
│   │   ├── accessibility-test.pdf
│   │   ├── accessibility-test.tex
│   │   ├── accessibility-test.vndata
│   │   ├── accessibility-validation.json
│   │   ├── analytics-test-build.txt
│   │   ├── analytics-test.pdf
│   │   ├── analytics-test.tex
│   │   ├── analytics-test.vndata
│   │   ├── analytics-validation.json
│   │   ├── architecture-validation.json
│   │   ├── columns-test-build.txt
│   │   ├── columns-test.pdf
│   │   ├── columns-test.tex
│   │   ├── columns-test.vndata
│   │   ├── columns-validation.json
│   │   ├── compact-build.txt
│   │   ├── compact.pdf
│   │   ├── compact.tex
│   │   ├── compact.vndata
│   │   ├── cover-crowded-build.txt
│   │   ├── cover-crowded.pdf
│   │   ├── cover-crowded.tex
│   │   ├── cover-crowded.vndata
│   │   ├── cover-dense-build.txt
│   │   ├── cover-dense.pdf
│   │   ├── cover-dense.tex
│   │   ├── cover-dense.vndata
│   │   ├── cover-long-a4-build.txt
│   │   ├── cover-long-a4-print-build.txt
│   │   ├── cover-long-a4-print.pdf
│   │   ├── cover-long-a4-print.tex
│   │   ├── cover-long-a4-print.vndata
│   │   ├── cover-long-a4.pdf
│   │   ├── cover-long-a4.tex
│   │   ├── cover-long-a4.vndata
│   │   ├── cover-long-build.txt
│   │   ├── cover-long-print-build.txt
│   │   ├── cover-long-print.pdf
│   │   ├── cover-long-print.tex
│   │   ├── cover-long-print.vndata
│   │   ├── cover-long.pdf
│   │   ├── cover-long.tex
│   │   ├── cover-long.vndata
│   │   ├── data-proof-a-build.txt
│   │   ├── data-proof-a.pdf
│   │   ├── data-proof-a.tex
│   │   ├── data-proof-a.vndata
│   │   ├── data-proof-b-build.txt
│   │   ├── data-proof-b.pdf
│   │   ├── data-proof-b.tex
│   │   ├── data-proof-b.vndata
│   │   ├── data-proof-content.tex
│   │   ├── design-test-build.txt
│   │   ├── design-test.pdf
│   │   ├── design-test.tex
│   │   ├── design-test.vndata
│   │   ├── jacket-a4-build.txt
│   │   ├── jacket-a4.pdf
│   │   ├── jacket-a4.tex
│   │   ├── jacket-a4.vndata
│   │   ├── jacket-build.txt
│   │   ├── jacket-long-build.txt
│   │   ├── jacket-long-print-build.txt
│   │   ├── jacket-long-print.pdf
│   │   ├── jacket-long-print.tex
│   │   ├── jacket-long-print.vndata
│   │   ├── jacket-long.pdf
│   │   ├── jacket-long.tex
│   │   ├── jacket-long.vndata
│   │   ├── jacket-print-build.txt
│   │   ├── jacket-print.pdf
│   │   ├── jacket-print.tex
│   │   ├── jacket-print.vndata
│   │   ├── jacket-thin-build.txt
│   │   ├── jacket-thin.pdf
│   │   ├── jacket-thin.tex
│   │   ├── jacket-thin.vndata
│   │   ├── jacket.pdf
│   │   ├── jacket.tex
│   │   ├── jacket.vndata
│   │   ├── keyonly-build.txt
│   │   ├── keyonly.pdf
│   │   ├── keyonly.tex
│   │   ├── keyonly.vndata
│   │   ├── legacy-math-build.txt
│   │   ├── legacy-math.pdf
│   │   ├── legacy-math.tex
│   │   ├── legacy-math.vndata
│   │   ├── main-build.txt
│   │   ├── main-data.json
│   │   ├── main.pdf
│   │   ├── main.tex
│   │   ├── main.vndata
│   │   ├── modular-manifest.json
│   │   ├── navigation-minimal-build.txt
│   │   ├── navigation-minimal.pdf
│   │   ├── navigation-minimal.tex
│   │   ├── navigation-minimal.vndata
│   │   ├── omr-long-a4-build.txt
│   │   ├── omr-long-a4.pdf
│   │   ├── omr-long-a4.tex
│   │   ├── omr-long-a4.vndata
│   │   ├── omr-long-build.txt
│   │   ├── omr-long-teacher-build.txt
│   │   ├── omr-long-teacher.pdf
│   │   ├── omr-long-teacher.tex
│   │   ├── omr-long-teacher.vndata
│   │   ├── omr-long.pdf
│   │   ├── omr-long.tex
│   │   ├── omr-long.vndata
│   │   ├── omr-start-build.txt
│   │   ├── omr-start.pdf
│   │   ├── omr-start.tex
│   │   ├── omr-start.vndata
│   │   ├── omr-validation.json
│   │   ├── print-a4-build.txt
│   │   ├── print-a4.pdf
│   │   ├── print-a4.tex
│   │   ├── print-a4.vndata
│   │   ├── print-build.txt
│   │   ├── print-simplex-build.txt
│   │   ├── print-simplex.pdf
│   │   ├── print-simplex.tex
│   │   ├── print-simplex.vndata
│   │   ├── print.pdf
│   │   ├── print.tex
│   │   ├── print.vndata
│   │   ├── profile-metrics-a4-build.txt
│   │   ├── profile-metrics-a4.pdf
│   │   ├── profile-metrics-a4.tex
│   │   ├── profile-metrics-a4.vndata
│   │   ├── profile-metrics-build.txt
│   │   ├── profile-metrics-print-a4-build.txt
│   │   ├── profile-metrics-print-a4.pdf
│   │   ├── profile-metrics-print-a4.tex
│   │   ├── profile-metrics-print-a4.vndata
│   │   ├── profile-metrics-print-build.txt
│   │   ├── profile-metrics-print.pdf
│   │   ├── profile-metrics-print.tex
│   │   ├── profile-metrics-print.vndata
│   │   ├── profile-metrics.pdf
│   │   ├── profile-metrics.tex
│   │   ├── profile-metrics.vndata
│   │   ├── query-test-build.txt
│   │   ├── query-test.pdf
│   │   ├── query-test.tex
│   │   ├── query-test.vndata
│   │   ├── reading-a4-build.txt
│   │   ├── reading-a4.pdf
│   │   ├── reading-a4.tex
│   │   ├── reading-a4.vndata
│   │   ├── reading-build.txt
│   │   ├── reading-keyonly-build.txt
│   │   ├── reading-keyonly.pdf
│   │   ├── reading-keyonly.tex
│   │   ├── reading-keyonly.vndata
│   │   ├── reading-text.txt
│   │   ├── reading.pdf
│   │   ├── reading.tex
│   │   ├── reading.vndata
│   │   ├── refactor-report.json
│   │   ├── relaxed-build.txt
│   │   ├── relaxed.pdf
│   │   ├── relaxed.tex
│   │   ├── relaxed.vndata
│   │   ├── scorecard-compact-build.txt
│   │   ├── scorecard-compact.pdf
│   │   ├── scorecard-compact.tex
│   │   ├── scorecard-compact.vndata
│   │   ├── semantic-test-build.txt
│   │   ├── semantic-test.pdf
│   │   ├── semantic-test.tex
│   │   ├── semantic-test.vndata
│   │   ├── semantic-validation.json
│   │   ├── teacher-build.txt
│   │   ├── teacher.pdf
│   │   ├── teacher.tex
│   │   ├── teacher.vndata
│   │   ├── validation.json
│   │   ├── vnthptbook-accessibility.code.tex
│   │   ├── vnthptbook-config.code.tex
│   │   ├── vnthptbook-data.code.tex
│   │   ├── vnthptbook-editorial.code.tex
│   │   ├── vnthptbook-foundation.code.tex
│   │   ├── vnthptbook-options.code.tex
│   │   ├── vnthptbook-questions.code.tex
│   │   ├── vnthptbook-solutions.code.tex
│   │   └── vnthptbook-support.code.tex
│   ├── scripts/
│   │   ├── verify-accessibility.py
│   │   ├── verify-omr.py
│   │   ├── verify-profiles.py
│   │   └── verify-regression.py
│   ├── standalone/
│   │   └── vnthptbook.sty
│   └── standalone-check/
│       ├── accessibility-test.pdf
│       ├── accessibility-test.tex
│       ├── flat-build.txt
│       ├── invalid-type-build.txt
│       ├── invalid-type.tex
│       └── vnthptbook.sty
├── .gitattributes
├── .gitignore
├── .latexmkrc
├── build-standalone.py
├── build.ps1
├── build.sh
└── README.md
```

### 3.6. `book-05-20261122-olympiad-contest-books`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\book-05-20261122-olympiad-contest-books`
- **Thống kê:** 38 tệp | 6 thư mục con | 0.47 MB | Git: `clean` | `raw/` nội bộ: Không
- **Phân bố phần mở rộng:** `.tex`: 26, `.md`: 5, `(no-ext)`: 3, `.pdf`: 2, `.py`: 1, `.sty`: 1

```text
book-05-20261122-olympiad-contest-books/
├── .git/ [bỏ qua nội bộ Git]
├── build/
├── docs/
│   └── HuongDan_olympiadbook.md
├── examples/
│   ├── main_preview.pdf
│   ├── main-ob-1-1-hint1.tex
│   ├── main-ob-1-1-note1.tex
│   ├── main-ob-1-1-sol1.tex
│   ├── main-ob-1-1-sol2.tex
│   ├── main-ob-1-2-note1.tex
│   ├── main-ob-1-2-sol1.tex
│   ├── main-ob-1-2-sol2.tex
│   ├── main-ob-1-3-note1.tex
│   ├── main-ob-1-3-sol1.tex
│   ├── main-ob-2-1-sol1.tex
│   ├── main-ob-2-1-sol2.tex
│   ├── main-ob-2-2-note1.tex
│   ├── main-ob-2-2-note2.tex
│   ├── main-ob-2-2-sol1.tex
│   ├── main-ob-2-3-hint1.tex
│   ├── main-ob-2-3-note1.tex
│   ├── main-ob-2-3-sol1.tex
│   ├── main-ob-3-1-hint1.tex
│   ├── main-ob-3-1-note1.tex
│   ├── main-ob-3-1-sol1.tex
│   ├── main-ob-3-1-sol2.tex
│   ├── main-ob-3-2-note1.tex
│   ├── main-ob-3-2-note2.tex
│   ├── main-ob-3-2-sol1.tex
│   ├── main-ob-3-3-sol1.tex
│   ├── main.pdf
│   └── main.tex
├── reviews/
│   ├── DanhGia_olympiadbook_2026-11-09_0952.md
│   └── DanhGiaLai_olympiadbook_2026-11-09_1223.md
├── src/
│   └── olympiadbook.sty
├── tests/
│   └── run_tests.py
├── .gitattributes
├── .gitignore
├── .latexmkrc
├── CHANGELOG.md
└── README.md
```

### 3.7. `book-06-20261122-olympiad-topic-books`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\book-06-20261122-olympiad-topic-books`
- **Thống kê:** 703 tệp | 806 thư mục con | 7.37 MB | Git: `clean` | `raw/` nội bộ: Không
- **Phân bố phần mở rộng:** `.png`: 325, `.json`: 257, `.tex`: 83, `.md`: 15, `.olt`: 9, `.py`: 6, `(no-ext)`: 3, `.txt`: 2, `.sty`: 2, `.pdf`: 1

```text
book-06-20261122-olympiad-topic-books/
├── .git/ [bỏ qua nội bộ Git]
├── build/
├── docs/
│   ├── API_REFERENCE.md
│   ├── compat-geo.md
│   ├── geo-migration.md
│   └── geo-quickstart.md
├── examples/
│   ├── demo_vnolympiad.pdf
│   └── demo_vnolympiad.tex
├── plans/
│   ├── plan-001_2026-11-16_vnolympiad-upgrade-plan.md
│   └── plan-002_2026-11-16_fastgeo-backend-integration.md
├── reviews/
│   ├── rev-001_2026-11-16_architecture-audit.md
│   ├── rev-002_2026-11-16_typography-ui-audit.md
│   ├── rev-003_2026-11-16_domain-features-audit.md
│   ├── rev-004_2026-11-16_upgrade-roadmap.md
│   ├── rev-005_2026-11-16_fastgeo-backend-compatibility.md
│   └── rev-006_2026-11-16_fastgeo-phase0-spikes.md
├── src/
│   ├── vnolympiad-geo.sty
│   └── vnolympiad.sty
├── tests/
│   ├── build/
│   │   ├── demo-lualatex/
│   │   │   └── demo_vnolympiad.olt
│   │   ├── demo-pdflatex/
│   │   │   └── demo_vnolympiad.olt
│   │   ├── demo-xelatex/
│   │   │   └── demo_vnolympiad.olt
│   │   ├── lualatex/
│   │   │   ├── bib-book/
│   │   │   │   └── pages/
│   │   │   ├── boxes-break/
│   │   │   │   └── pages/
│   │   │   ├── cobweb-nested/
│   │   │   │   └── pages/
│   │   │   ├── compat-bussproofs/
│   │   │   │   └── pages/
│   │   │   ├── compat-cleveref/
│   │   │   │   └── pages/
│   │   │   ├── compat-physics/
│   │   │   │   └── pages/
│   │   │   ├── compat-siunitx/
│   │   │   │   └── pages/
│   │   │   ├── compat-thmtools-after/
│   │   │   │   ├── pages/
│   │   │   │   └── main.olt
│   │   │   ├── compat-thmtools-before/
│   │   │   │   └── pages/
│   │   │   ├── compat-tkz-euclide-after/
│   │   │   │   └── pages/
│   │   │   ├── compat-tkz-euclide-before/
│   │   │   │   └── pages/
│   │   │   ├── exercises-hints/
│   │   │   │   └── pages/
│   │   │   ├── exercises-two-blocks/
│   │   │   │   └── pages/
│   │   │   ├── feqlist/
│   │   │   │   └── pages/
│   │   │   ├── geo-angle-orientation/
│   │   │   │   └── pages/
│   │   │   ├── geo-auto-with/
│   │   │   │   └── pages/
│   │   │   ├── geo-auto-without/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-article__fastgeo/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-article__tikz/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-book__fastgeo/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-book__tikz/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-report__fastgeo/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-report__tikz/
│   │   │   │   └── pages/
│   │   │   ├── geo-compat__fastgeo/
│   │   │   │   └── pages/
│   │   │   ├── geo-compat__tikz/
│   │   │   │   └── pages/
│   │   │   ├── geo-degenerate-error/
│   │   │   │   └── pages/
│   │   │   ├── geo-degenerate-warn/
│   │   │   │   └── pages/
│   │   │   ├── geo-import/
│   │   │   │   └── pages/
│   │   │   ├── geo-invalid/
│   │   │   │   └── pages/
│   │   │   ├── geo-legacy-degenerate-error/
│   │   │   │   └── pages/
│   │   │   ├── geo-legacy-degenerate-warn/
│   │   │   │   └── pages/
│   │   │   ├── geo-load-order-a/
│   │   │   │   └── pages/
│   │   │   ├── geo-load-order-b/
│   │   │   │   └── pages/
│   │   │   ├── geo-load-order-c/
│   │   │   │   └── pages/
│   │   │   ├── geo-locked/
│   │   │   │   └── pages/
│   │   │   ├── geo-missing/
│   │   │   │   └── pages/
│   │   │   ├── geo-nested-scope/
│   │   │   │   └── pages/
│   │   │   ├── geo-new/
│   │   │   │   └── pages/
│   │   │   ├── geo-new-degenerate/
│   │   │   │   └── pages/
│   │   │   ├── geo-order-draw-first/
│   │   │   │   └── pages/
│   │   │   ├── geo-parallelmark/
│   │   │   │   └── pages/
│   │   │   ├── geo-precision/
│   │   │   │   └── pages/
│   │   │   ├── geo-robust/
│   │   │   │   └── pages/
│   │   │   ├── geo-robust-error/
│   │   │   │   └── pages/
│   │   │   ├── geo-theme__aops/
│   │   │   │   └── pages/
│   │   │   ├── geo-theme__classicbw/
│   │   │   │   └── pages/
│   │   │   ├── geo-theme__egmo/
│   │   │   │   └── pages/
│   │   │   ├── geo-theme__springer/
│   │   │   │   └── pages/
│   │   │   ├── geo-units/
│   │   │   │   └── pages/
│   │   │   ├── geometry/
│   │   │   │   └── pages/
│   │   │   ├── geometry-degenerate/
│   │   │   │   └── pages/
│   │   │   ├── grid/
│   │   │   │   └── pages/
│   │   │   ├── grid-swap/
│   │   │   │   └── pages/
│   │   │   ├── long-args/
│   │   │   │   └── pages/
│   │   │   ├── options__default/
│   │   │   │   └── pages/
│   │   │   ├── options__mode-hintsonly/
│   │   │   │   └── pages/
│   │   │   ├── options__mode-inline/
│   │   │   │   └── pages/
│   │   │   ├── options__mode-problemsonly/
│   │   │   │   └── pages/
│   │   │   ├── options__nopagecolor/
│   │   │   │   └── pages/
│   │   │   ├── options__pagecolor-ivory/
│   │   │   │   └── pages/
│   │   │   ├── options__spaces/
│   │   │   │   └── pages/
│   │   │   ├── options__theme-aops/
│   │   │   │   └── pages/
│   │   │   ├── options__theme-classicbw/
│   │   │   │   └── pages/
│   │   │   ├── options__theme-springer/
│   │   │   │   └── pages/
│   │   │   ├── options-invalid/
│   │   │   │   └── pages/
│   │   │   ├── options-setup/
│   │   │   │   └── pages/
│   │   │   ├── palette-invalid/
│   │   │   │   └── pages/
│   │   │   ├── palette-override/
│   │   │   │   └── pages/
│   │   │   ├── plots/
│   │   │   │   └── pages/
│   │   │   ├── proof-claim/
│   │   │   │   └── pages/
│   │   │   ├── proof-claim__classicbw/
│   │   │   │   └── pages/
│   │   │   ├── proof-claim__default/
│   │   │   │   └── pages/
│   │   │   ├── shortnames/
│   │   │   │   └── pages/
│   │   │   ├── shortnames-conflict/
│   │   │   │   └── pages/
│   │   │   ├── shortnames-off/
│   │   │   │   └── pages/
│   │   │   ├── showcase/
│   │   │   │   └── pages/
│   │   │   ├── theme-classicbw/
│   │   │   │   └── pages/
│   │   │   ├── theorems/
│   │   │   │   └── pages/
│   │   │   ├── theorems__classicbw/
│   │   │   │   └── pages/
│   │   │   ├── theorems__default/
│   │   │   │   └── pages/
│   │   │   ├── theorems__thmbody-upright/
│   │   │   │   └── pages/
│   │   │   ├── theorems-bw-distinct/
│   │   │   │   └── pages/
│   │   │   ├── title-math/
│   │   │   │   └── pages/
│   │   │   ├── title-math-pdftitle/
│   │   │   │   └── pages/
│   │   │   ├── title-monograph/
│   │   │   │   └── pages/
│   │   │   ├── title-page/
│   │   │   │   └── pages/
│   │   │   ├── toc-lot-bib/
│   │   │   │   ├── pages/
│   │   │   │   └── main.olt
│   │   │   └── toc-plain/
│   │   │       └── pages/
│   │   ├── pdflatex/
│   │   │   ├── bib-book/
│   │   │   │   └── pages/
│   │   │   ├── boxes-break/
│   │   │   │   └── pages/
│   │   │   ├── cobweb-nested/
│   │   │   │   └── pages/
│   │   │   ├── compat-bussproofs/
│   │   │   │   └── pages/
│   │   │   ├── compat-cleveref/
│   │   │   │   └── pages/
│   │   │   ├── compat-physics/
│   │   │   │   └── pages/
│   │   │   ├── compat-siunitx/
│   │   │   │   └── pages/
│   │   │   ├── compat-thmtools-after/
│   │   │   │   ├── pages/
│   │   │   │   └── main.olt
│   │   │   ├── compat-thmtools-before/
│   │   │   │   └── pages/
│   │   │   ├── compat-tkz-euclide-after/
│   │   │   │   └── pages/
│   │   │   ├── compat-tkz-euclide-before/
│   │   │   │   └── pages/
│   │   │   ├── exercises-hints/
│   │   │   │   └── pages/
│   │   │   ├── exercises-two-blocks/
│   │   │   │   └── pages/
│   │   │   ├── feqlist/
│   │   │   │   └── pages/
│   │   │   ├── geo-angle-orientation/
│   │   │   │   └── pages/
│   │   │   ├── geo-auto-with/
│   │   │   │   └── pages/
│   │   │   ├── geo-auto-without/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-article__fastgeo/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-article__tikz/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-book__fastgeo/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-book__tikz/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-report__fastgeo/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-report__tikz/
│   │   │   │   └── pages/
│   │   │   ├── geo-compat__fastgeo/
│   │   │   │   └── pages/
│   │   │   ├── geo-compat__tikz/
│   │   │   │   └── pages/
│   │   │   ├── geo-degenerate-error/
│   │   │   │   └── pages/
│   │   │   ├── geo-degenerate-warn/
│   │   │   │   └── pages/
│   │   │   ├── geo-import/
│   │   │   │   └── pages/
│   │   │   ├── geo-invalid/
│   │   │   │   └── pages/
│   │   │   ├── geo-legacy-degenerate-error/
│   │   │   │   └── pages/
│   │   │   ├── geo-legacy-degenerate-warn/
│   │   │   │   └── pages/
│   │   │   ├── geo-load-order-a/
│   │   │   │   └── pages/
│   │   │   ├── geo-load-order-b/
│   │   │   │   └── pages/
│   │   │   ├── geo-load-order-c/
│   │   │   │   └── pages/
│   │   │   ├── geo-locked/
│   │   │   │   └── pages/
│   │   │   ├── geo-missing/
│   │   │   │   └── pages/
│   │   │   ├── geo-nested-scope/
│   │   │   │   └── pages/
│   │   │   ├── geo-new/
│   │   │   │   └── pages/
│   │   │   ├── geo-new-degenerate/
│   │   │   │   └── pages/
│   │   │   ├── geo-order-draw-first/
│   │   │   │   └── pages/
│   │   │   ├── geo-parallelmark/
│   │   │   │   └── pages/
│   │   │   ├── geo-precision/
│   │   │   │   └── pages/
│   │   │   ├── geo-robust/
│   │   │   │   └── pages/
│   │   │   ├── geo-robust-error/
│   │   │   │   └── pages/
│   │   │   ├── geo-theme__aops/
│   │   │   │   └── pages/
│   │   │   ├── geo-theme__classicbw/
│   │   │   │   └── pages/
│   │   │   ├── geo-theme__egmo/
│   │   │   │   └── pages/
│   │   │   ├── geo-theme__springer/
│   │   │   │   └── pages/
│   │   │   ├── geo-units/
│   │   │   │   └── pages/
│   │   │   ├── geometry/
│   │   │   │   └── pages/
│   │   │   ├── geometry-degenerate/
│   │   │   │   └── pages/
│   │   │   ├── grid/
│   │   │   │   └── pages/
│   │   │   ├── grid-swap/
│   │   │   │   └── pages/
│   │   │   ├── long-args/
│   │   │   │   └── pages/
│   │   │   ├── options__default/
│   │   │   │   └── pages/
│   │   │   ├── options__mode-hintsonly/
│   │   │   │   └── pages/
│   │   │   ├── options__mode-inline/
│   │   │   │   └── pages/
│   │   │   ├── options__mode-problemsonly/
│   │   │   │   └── pages/
│   │   │   ├── options__nopagecolor/
│   │   │   │   └── pages/
│   │   │   ├── options__pagecolor-ivory/
│   │   │   │   └── pages/
│   │   │   ├── options__spaces/
│   │   │   │   └── pages/
│   │   │   ├── options__theme-aops/
│   │   │   │   └── pages/
│   │   │   ├── options__theme-classicbw/
│   │   │   │   └── pages/
│   │   │   ├── options__theme-springer/
│   │   │   │   └── pages/
│   │   │   ├── options-invalid/
│   │   │   │   └── pages/
│   │   │   ├── options-setup/
│   │   │   │   └── pages/
│   │   │   ├── palette-invalid/
│   │   │   │   └── pages/
│   │   │   ├── palette-override/
│   │   │   │   └── pages/
│   │   │   ├── plots/
│   │   │   │   └── pages/
│   │   │   ├── proof-claim/
│   │   │   │   └── pages/
│   │   │   ├── proof-claim__classicbw/
│   │   │   │   └── pages/
│   │   │   ├── proof-claim__default/
│   │   │   │   └── pages/
│   │   │   ├── shortnames/
│   │   │   │   └── pages/
│   │   │   ├── shortnames-conflict/
│   │   │   │   └── pages/
│   │   │   ├── shortnames-off/
│   │   │   │   └── pages/
│   │   │   ├── showcase/
│   │   │   │   └── pages/
│   │   │   ├── theme-classicbw/
│   │   │   │   └── pages/
│   │   │   ├── theorems/
│   │   │   │   └── pages/
│   │   │   ├── theorems__classicbw/
│   │   │   │   └── pages/
│   │   │   ├── theorems__default/
│   │   │   │   └── pages/
│   │   │   ├── theorems__thmbody-upright/
│   │   │   │   └── pages/
│   │   │   ├── theorems-bw-distinct/
│   │   │   │   └── pages/
│   │   │   ├── title-math/
│   │   │   │   └── pages/
│   │   │   ├── title-math-pdftitle/
│   │   │   │   └── pages/
│   │   │   ├── title-monograph/
│   │   │   │   └── pages/
│   │   │   ├── title-page/
│   │   │   │   └── pages/
│   │   │   ├── toc-lot-bib/
│   │   │   │   ├── pages/
│   │   │   │   └── main.olt
│   │   │   └── toc-plain/
│   │   │       └── pages/
│   │   ├── x/
│   │   │   ├── h.tex
│   │   │   ├── h1.tex
│   │   │   ├── h2.tex
│   │   │   ├── h3.tex
│   │   │   ├── h4.tex
│   │   │   ├── h5.tex
│   │   │   ├── h6.tex
│   │   │   ├── h7.tex
│   │   │   ├── h8.tex
│   │   │   ├── h9.tex
│   │   │   ├── p.tex
│   │   │   ├── q.tex
│   │   │   └── t.tex
│   │   ├── xelatex/
│   │   │   ├── bib-book/
│   │   │   │   └── pages/
│   │   │   ├── boxes-break/
│   │   │   │   └── pages/
│   │   │   ├── cobweb-nested/
│   │   │   │   └── pages/
│   │   │   ├── compat-bussproofs/
│   │   │   │   └── pages/
│   │   │   ├── compat-cleveref/
│   │   │   │   └── pages/
│   │   │   ├── compat-physics/
│   │   │   │   └── pages/
│   │   │   ├── compat-siunitx/
│   │   │   │   └── pages/
│   │   │   ├── compat-thmtools-after/
│   │   │   │   ├── pages/
│   │   │   │   └── main.olt
│   │   │   ├── compat-thmtools-before/
│   │   │   │   └── pages/
│   │   │   ├── compat-tkz-euclide-after/
│   │   │   │   └── pages/
│   │   │   ├── compat-tkz-euclide-before/
│   │   │   │   └── pages/
│   │   │   ├── exercises-hints/
│   │   │   │   └── pages/
│   │   │   ├── exercises-two-blocks/
│   │   │   │   └── pages/
│   │   │   ├── feqlist/
│   │   │   │   └── pages/
│   │   │   ├── geo-angle-orientation/
│   │   │   │   └── pages/
│   │   │   ├── geo-auto-with/
│   │   │   │   └── pages/
│   │   │   ├── geo-auto-without/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-article__fastgeo/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-article__tikz/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-book__fastgeo/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-book__tikz/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-report__fastgeo/
│   │   │   │   └── pages/
│   │   │   ├── geo-class-report__tikz/
│   │   │   │   └── pages/
│   │   │   ├── geo-compat__fastgeo/
│   │   │   │   └── pages/
│   │   │   ├── geo-compat__tikz/
│   │   │   │   └── pages/
│   │   │   ├── geo-degenerate-error/
│   │   │   │   └── pages/
│   │   │   ├── geo-degenerate-warn/
│   │   │   │   └── pages/
│   │   │   ├── geo-import/
│   │   │   │   └── pages/
│   │   │   ├── geo-invalid/
│   │   │   │   └── pages/
│   │   │   ├── geo-legacy-degenerate-error/
│   │   │   │   └── pages/
│   │   │   ├── geo-legacy-degenerate-warn/
│   │   │   │   └── pages/
│   │   │   ├── geo-load-order-a/
│   │   │   │   └── pages/
│   │   │   ├── geo-load-order-b/
│   │   │   │   └── pages/
│   │   │   ├── geo-load-order-c/
│   │   │   │   └── pages/
│   │   │   ├── geo-locked/
│   │   │   │   └── pages/
│   │   │   ├── geo-missing/
│   │   │   │   └── pages/
│   │   │   ├── geo-nested-scope/
│   │   │   │   └── pages/
│   │   │   ├── geo-new/
│   │   │   │   └── pages/
│   │   │   ├── geo-new-degenerate/
│   │   │   │   └── pages/
│   │   │   ├── geo-order-draw-first/
│   │   │   │   └── pages/
│   │   │   ├── geo-parallelmark/
│   │   │   │   └── pages/
│   │   │   ├── geo-precision/
│   │   │   │   └── pages/
│   │   │   ├── geo-robust/
│   │   │   │   └── pages/
│   │   │   ├── geo-robust-error/
│   │   │   │   └── pages/
│   │   │   ├── geo-theme__aops/
│   │   │   │   └── pages/
│   │   │   ├── geo-theme__classicbw/
│   │   │   │   └── pages/
│   │   │   ├── geo-theme__egmo/
│   │   │   │   └── pages/
│   │   │   ├── geo-theme__springer/
│   │   │   │   └── pages/
│   │   │   ├── geo-units/
│   │   │   │   └── pages/
│   │   │   ├── geometry/
│   │   │   │   └── pages/
│   │   │   ├── geometry-degenerate/
│   │   │   │   └── pages/
│   │   │   ├── grid/
│   │   │   │   └── pages/
│   │   │   ├── grid-swap/
│   │   │   │   └── pages/
│   │   │   ├── long-args/
│   │   │   │   └── pages/
│   │   │   ├── options__default/
│   │   │   │   └── pages/
│   │   │   ├── options__mode-hintsonly/
│   │   │   │   └── pages/
│   │   │   ├── options__mode-inline/
│   │   │   │   └── pages/
│   │   │   ├── options__mode-problemsonly/
│   │   │   │   └── pages/
│   │   │   ├── options__nopagecolor/
│   │   │   │   └── pages/
│   │   │   ├── options__pagecolor-ivory/
│   │   │   │   └── pages/
│   │   │   ├── options__spaces/
│   │   │   │   └── pages/
│   │   │   ├── options__theme-aops/
│   │   │   │   └── pages/
│   │   │   ├── options__theme-classicbw/
│   │   │   │   └── pages/
│   │   │   ├── options__theme-springer/
│   │   │   │   └── pages/
│   │   │   ├── options-invalid/
│   │   │   │   └── pages/
│   │   │   ├── options-setup/
│   │   │   │   └── pages/
│   │   │   ├── palette-invalid/
│   │   │   │   └── pages/
│   │   │   ├── palette-override/
│   │   │   │   └── pages/
│   │   │   ├── plots/
│   │   │   │   └── pages/
│   │   │   ├── proof-claim/
│   │   │   │   └── pages/
│   │   │   ├── proof-claim__classicbw/
│   │   │   │   └── pages/
│   │   │   ├── proof-claim__default/
│   │   │   │   └── pages/
│   │   │   ├── shortnames/
│   │   │   │   └── pages/
│   │   │   ├── shortnames-conflict/
│   │   │   │   └── pages/
│   │   │   ├── shortnames-off/
│   │   │   │   └── pages/
│   │   │   ├── showcase/
│   │   │   │   └── pages/
│   │   │   ├── theme-classicbw/
│   │   │   │   └── pages/
│   │   │   ├── theorems/
│   │   │   │   └── pages/
│   │   │   ├── theorems__classicbw/
│   │   │   │   └── pages/
│   │   │   ├── theorems__default/
│   │   │   │   └── pages/
│   │   │   ├── theorems__thmbody-upright/
│   │   │   │   └── pages/
│   │   │   ├── theorems-bw-distinct/
│   │   │   │   └── pages/
│   │   │   ├── title-math/
│   │   │   │   └── pages/
│   │   │   ├── title-math-pdftitle/
│   │   │   │   └── pages/
│   │   │   ├── title-monograph/
│   │   │   │   └── pages/
│   │   │   ├── title-page/
│   │   │   │   └── pages/
│   │   │   ├── toc-lot-bib/
│   │   │   │   ├── pages/
│   │   │   │   └── main.olt
│   │   │   └── toc-plain/
│   │   │       └── pages/
│   │   └── report.json
│   ├── common/
│   │   ├── assert.tex
│   │   └── showcase-body.tex
│   ├── golden/
│   │   ├── lualatex/
│   │   │   ├── bib-book/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── boxes-break/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   ├── page-3.png
│   │   │   │   ├── page-4.png
│   │   │   │   ├── page-5.png
│   │   │   │   ├── page-6.png
│   │   │   │   ├── page-7.png
│   │   │   │   ├── page-8.png
│   │   │   │   └── summary.json
│   │   │   ├── cobweb-nested/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-bussproofs/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-cleveref/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-physics/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-siunitx/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-thmtools-after/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-thmtools-before/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-tkz-euclide-after/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-tkz-euclide-before/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── exercises-hints/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── exercises-two-blocks/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── feqlist/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-angle-orientation/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-auto-with/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-auto-without/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-class-article__fastgeo/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-class-article__tikz/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-class-book__fastgeo/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-class-book__tikz/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-class-report__fastgeo/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-class-report__tikz/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-compat__fastgeo/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-compat__tikz/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-degenerate-error/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-degenerate-warn/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-import/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-invalid/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-legacy-degenerate-error/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-legacy-degenerate-warn/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-load-order-a/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-load-order-b/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-load-order-c/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-locked/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-missing/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-nested-scope/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-new/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-new-degenerate/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-order-draw-first/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-parallelmark/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-precision/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-robust/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-robust-error/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-theme__aops/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-theme__classicbw/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-theme__egmo/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-theme__springer/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-units/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geometry/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geometry-degenerate/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── grid/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── grid-swap/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── long-args/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── options__default/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── options__mode-hintsonly/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── options__mode-inline/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── options__mode-problemsonly/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── options__nopagecolor/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── options__pagecolor-ivory/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── options__spaces/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── options__theme-aops/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── options__theme-classicbw/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── options__theme-springer/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── options-invalid/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── options-setup/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── palette-invalid/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── palette-override/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── plots/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── proof-claim__classicbw/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── proof-claim__default/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── shortnames/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── shortnames-conflict/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── shortnames-off/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── showcase/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   ├── page-3.png
│   │   │   │   └── summary.json
│   │   │   ├── theme-classicbw/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   ├── page-3.png
│   │   │   │   └── summary.json
│   │   │   ├── theorems__classicbw/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── theorems__default/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── theorems__thmbody-upright/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── theorems-bw-distinct/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── title-math-pdftitle/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── title-monograph/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── title-page/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   ├── page-3.png
│   │   │   │   └── summary.json
│   │   │   ├── toc-lot-bib/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   └── toc-plain/
│   │   │       ├── page-1.png
│   │   │       ├── page-2.png
│   │   │       └── summary.json
│   │   ├── pdflatex/
│   │   │   ├── bib-book/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── boxes-break/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   ├── page-3.png
│   │   │   │   ├── page-4.png
│   │   │   │   ├── page-5.png
│   │   │   │   ├── page-6.png
│   │   │   │   ├── page-7.png
│   │   │   │   ├── page-8.png
│   │   │   │   └── summary.json
│   │   │   ├── cobweb-nested/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-bussproofs/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-cleveref/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-physics/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-siunitx/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-thmtools-after/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-thmtools-before/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-tkz-euclide-after/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── compat-tkz-euclide-before/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── exercises-hints/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── exercises-two-blocks/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── feqlist/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-angle-orientation/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-auto-with/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-auto-without/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-class-article__fastgeo/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-class-article__tikz/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-class-book__fastgeo/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-class-book__tikz/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-class-report__fastgeo/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-class-report__tikz/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-compat__fastgeo/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-compat__tikz/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-degenerate-error/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-degenerate-warn/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-import/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-invalid/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-legacy-degenerate-error/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-legacy-degenerate-warn/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-load-order-a/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-load-order-b/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-load-order-c/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-locked/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-missing/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-nested-scope/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-new/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-new-degenerate/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-order-draw-first/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-parallelmark/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-precision/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-robust/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-robust-error/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-theme__aops/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-theme__classicbw/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-theme__egmo/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-theme__springer/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geo-units/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geometry/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── geometry-degenerate/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── grid/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── grid-swap/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── long-args/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── options__default/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── options__mode-hintsonly/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── options__mode-inline/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── options__mode-problemsonly/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── options__nopagecolor/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── options__pagecolor-ivory/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── options__spaces/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── options__theme-aops/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── options__theme-classicbw/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── options__theme-springer/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   ├── options-invalid/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── options-setup/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── palette-invalid/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── palette-override/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── plots/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── proof-claim__classicbw/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── proof-claim__default/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── shortnames/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── shortnames-conflict/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── shortnames-off/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── showcase/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   ├── page-3.png
│   │   │   │   └── summary.json
│   │   │   ├── theme-classicbw/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   ├── page-3.png
│   │   │   │   └── summary.json
│   │   │   ├── theorems__classicbw/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── theorems__default/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── theorems__thmbody-upright/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── theorems-bw-distinct/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── title-math/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── title-math-pdftitle/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── title-monograph/
│   │   │   │   ├── page-1.png
│   │   │   │   └── summary.json
│   │   │   ├── title-page/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   ├── page-3.png
│   │   │   │   └── summary.json
│   │   │   ├── toc-lot-bib/
│   │   │   │   ├── page-1.png
│   │   │   │   ├── page-2.png
│   │   │   │   └── summary.json
│   │   │   └── toc-plain/
│   │   │       ├── page-1.png
│   │   │       ├── page-2.png
│   │   │       └── summary.json
│   │   └── xelatex/
│   │       ├── bib-book/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── boxes-break/
│   │       │   ├── page-1.png
│   │       │   ├── page-2.png
│   │       │   ├── page-3.png
│   │       │   ├── page-4.png
│   │       │   ├── page-5.png
│   │       │   ├── page-6.png
│   │       │   ├── page-7.png
│   │       │   ├── page-8.png
│   │       │   └── summary.json
│   │       ├── cobweb-nested/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── compat-bussproofs/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── compat-cleveref/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── compat-physics/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── compat-siunitx/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── compat-thmtools-after/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── compat-thmtools-before/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── compat-tkz-euclide-after/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── compat-tkz-euclide-before/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── exercises-hints/
│   │       │   ├── page-1.png
│   │       │   ├── page-2.png
│   │       │   └── summary.json
│   │       ├── exercises-two-blocks/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── feqlist/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-angle-orientation/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-auto-with/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-auto-without/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-class-article__fastgeo/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-class-article__tikz/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-class-book__fastgeo/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-class-book__tikz/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-class-report__fastgeo/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-class-report__tikz/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-compat__fastgeo/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-compat__tikz/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-degenerate-error/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-degenerate-warn/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-import/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-invalid/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-legacy-degenerate-error/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-legacy-degenerate-warn/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-load-order-a/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-load-order-b/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-load-order-c/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-locked/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-missing/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-nested-scope/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-new/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-new-degenerate/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-order-draw-first/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-parallelmark/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-precision/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-robust/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-robust-error/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-theme__aops/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-theme__classicbw/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-theme__egmo/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-theme__springer/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geo-units/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geometry/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── geometry-degenerate/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── grid/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── grid-swap/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── long-args/
│   │       │   ├── page-1.png
│   │       │   ├── page-2.png
│   │       │   └── summary.json
│   │       ├── options__default/
│   │       │   ├── page-1.png
│   │       │   ├── page-2.png
│   │       │   └── summary.json
│   │       ├── options__mode-hintsonly/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── options__mode-inline/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── options__mode-problemsonly/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── options__nopagecolor/
│   │       │   ├── page-1.png
│   │       │   ├── page-2.png
│   │       │   └── summary.json
│   │       ├── options__pagecolor-ivory/
│   │       │   ├── page-1.png
│   │       │   ├── page-2.png
│   │       │   └── summary.json
│   │       ├── options__spaces/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── options__theme-aops/
│   │       │   ├── page-1.png
│   │       │   ├── page-2.png
│   │       │   └── summary.json
│   │       ├── options__theme-classicbw/
│   │       │   ├── page-1.png
│   │       │   ├── page-2.png
│   │       │   └── summary.json
│   │       ├── options__theme-springer/
│   │       │   ├── page-1.png
│   │       │   ├── page-2.png
│   │       │   └── summary.json
│   │       ├── options-invalid/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── options-setup/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── palette-invalid/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── palette-override/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── plots/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── proof-claim__classicbw/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── proof-claim__default/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── shortnames/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── shortnames-conflict/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── shortnames-off/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── showcase/
│   │       │   ├── page-1.png
│   │       │   ├── page-2.png
│   │       │   ├── page-3.png
│   │       │   └── summary.json
│   │       ├── theme-classicbw/
│   │       │   ├── page-1.png
│   │       │   ├── page-2.png
│   │       │   ├── page-3.png
│   │       │   └── summary.json
│   │       ├── theorems__classicbw/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── theorems__default/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── theorems__thmbody-upright/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── theorems-bw-distinct/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── title-math-pdftitle/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── title-monograph/
│   │       │   ├── page-1.png
│   │       │   └── summary.json
│   │       ├── title-page/
│   │       │   ├── page-1.png
│   │       │   ├── page-2.png
│   │       │   ├── page-3.png
│   │       │   └── summary.json
│   │       ├── toc-lot-bib/
│   │       │   ├── page-1.png
│   │       │   ├── page-2.png
│   │       │   └── summary.json
│   │       └── toc-plain/
│   │           ├── page-1.png
│   │           ├── page-2.png
│   │           └── summary.json
│   ├── testfiles/
│   │   ├── bib-book.tex
│   │   ├── boxes-break.tex
│   │   ├── cobweb-nested.tex
│   │   ├── compat-bussproofs.tex
│   │   ├── compat-cleveref.tex
│   │   ├── compat-physics.tex
│   │   ├── compat-siunitx.tex
│   │   ├── compat-thmtools-after.tex
│   │   ├── compat-thmtools-before.tex
│   │   ├── compat-tkz-euclide-after.tex
│   │   ├── compat-tkz-euclide-before.tex
│   │   ├── exercises-hints.tex
│   │   ├── exercises-two-blocks.tex
│   │   ├── feqlist.tex
│   │   ├── geo-angle-orientation.tex
│   │   ├── geo-auto-with.tex
│   │   ├── geo-auto-without.tex
│   │   ├── geo-class-article.tex
│   │   ├── geo-class-book.tex
│   │   ├── geo-class-report.tex
│   │   ├── geo-compat.tex
│   │   ├── geo-degenerate-error.tex
│   │   ├── geo-degenerate-warn.tex
│   │   ├── geo-import.tex
│   │   ├── geo-invalid.tex
│   │   ├── geo-legacy-degenerate-error.tex
│   │   ├── geo-legacy-degenerate-warn.tex
│   │   ├── geo-load-order-a.tex
│   │   ├── geo-load-order-b.tex
│   │   ├── geo-load-order-c.tex
│   │   ├── geo-locked.tex
│   │   ├── geo-missing.tex
│   │   ├── geo-nested-scope.tex
│   │   ├── geo-new-degenerate.tex
│   │   ├── geo-new.tex
│   │   ├── geo-order-draw-first.tex
│   │   ├── geo-parallelmark.tex
│   │   ├── geo-precision.tex
│   │   ├── geo-robust-error.tex
│   │   ├── geo-robust.tex
│   │   ├── geo-theme.tex
│   │   ├── geo-units.tex
│   │   ├── geometry-degenerate.tex
│   │   ├── geometry.tex
│   │   ├── grid-swap.tex
│   │   ├── grid.tex
│   │   ├── long-args.tex
│   │   ├── options-invalid.tex
│   │   ├── options-setup.tex
│   │   ├── options.tex
│   │   ├── palette-invalid.tex
│   │   ├── palette-override.tex
│   │   ├── plots.tex
│   │   ├── proof-claim.tex
│   │   ├── shortnames-conflict.tex
│   │   ├── shortnames-off.tex
│   │   ├── shortnames.tex
│   │   ├── showcase.tex
│   │   ├── theme-classicbw.tex
│   │   ├── theorems-bw-distinct.tex
│   │   ├── theorems.tex
│   │   ├── title-math-pdftitle.tex
│   │   ├── title-math.tex
│   │   ├── title-monograph.tex
│   │   ├── title-page.tex
│   │   ├── toc-lot-bib.tex
│   │   └── toc-plain.tex
│   ├── expected-red.txt
│   ├── known-issues.txt
│   └── run_tests.py
├── tools/
│   ├── compare.py
│   ├── contrast_check.py
│   ├── geo_precision.py
│   ├── name-map.md
│   ├── perf_geo.py
│   └── perf_test.py
├── .gitattributes
├── .gitignore
├── .latexmkrc
├── CHANGELOG.md
└── README.md
```

### 3.8. `book-07-20261122-cornell-notebooks`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\book-07-20261122-cornell-notebooks`
- **Thống kê:** 73 tệp | 8 thư mục con | 2.78 MB | Git: `clean` | `raw/` nội bộ: Không
- **Phân bố phần mở rộng:** `.pdf`: 31, `.tex`: 27, `.md`: 8, `(no-ext)`: 3, `.cnk`: 1, `.csv`: 1, `.ps1`: 1, `.sty`: 1

```text
book-07-20261122-cornell-notebooks/
├── .git/ [bỏ qua nội bộ Git]
├── build/
├── docs/
│   └── cornellnote-api-reference.md
├── examples/
│   ├── demo_cornellnote.pdf
│   ├── demo_cornellnote.tex
│   ├── example-001_2026-11-17_cornellnote-standalone-showcase.pdf
│   ├── example-001_2026-11-17_cornellnote-standalone-showcase.tex
│   ├── example-002_2026-11-17_cornellnote-geofast-integration.pdf
│   └── example-002_2026-11-17_cornellnote-geofast-integration.tex
├── plans/
│   ├── plan-001_2026-11-17_cornellnote-phase1-expl3-migration.md
│   ├── plan-002_2026-11-17_cornellnote-phase2-performance-layout-print.md
│   ├── plan-003_2026-11-17_cornellnote-phase3-pedagogical-ecosystem-integration.md
│   └── plan-004_2026-11-17_cornellnote-geofast-integration-roadmap.md
├── reviews/
│   ├── rev-001_2026-11-17_cornellnote-package-audit.md
│   └── rev-002_2026-11-17_cornellnote-geofast-compatibility-audit.md
├── src/
│   └── cornellnote.sty
├── tests/
│   ├── geofast/
│   │   ├── out-student-pdflatex.pdf
│   │   ├── out-student-xelatex.pdf
│   │   ├── out-teacher-pdflatex.pdf
│   │   ├── out-teacher-xelatex.pdf
│   │   ├── run-verification.ps1
│   │   ├── t00-load-cornell-first.pdf
│   │   ├── t00-load-cornell-first.tex
│   │   ├── t00-load-fastgeo-first.pdf
│   │   ├── t00-load-fastgeo-first.tex
│   │   ├── t01-scope-and-nesting.pdf
│   │   ├── t01-scope-and-nesting.tex
│   │   ├── t02-autofit-and-centering.pdf
│   │   ├── t02-autofit-and-centering.tex
│   │   ├── t02-b5.pdf
│   │   ├── t03-theme-and-print-sync.pdf
│   │   ├── t03-theme-and-print-sync.tex
│   │   ├── t04-student-teacher-workflow.pdf
│   │   ├── t04-student-teacher-workflow.tex
│   │   ├── t05-standalone-regression.pdf
│   │   └── t05-standalone-regression.tex
│   ├── bench-100pages-dotgrid.tex
│   ├── test-auto-index.pdf
│   ├── test-auto-index.tex
│   ├── test-cue-collision.pdf
│   ├── test-cue-collision.tex
│   ├── test-dynamic-qcsheet.pdf
│   ├── test-dynamic-qcsheet.tex
│   ├── test-ecosystem-bridge.pdf
│   ├── test-ecosystem-bridge.tex
│   ├── test-flashcards-export-anki.csv
│   ├── test-flashcards-export.pdf
│   ├── test-flashcards-export.tex
│   ├── test-fontsetup.pdf
│   ├── test-fontsetup.tex
│   ├── test-grid-snap.pdf
│   ├── test-grid-snap.tex
│   ├── test-options-all.pdf
│   ├── test-options-all.tex
│   ├── test-pagekind-leak.pdf
│   ├── test-pagekind-leak.tex
│   ├── test-paper-layout.pdf
│   ├── test-paper-layout.tex
│   ├── test-pdf-bookmarks.pdf
│   ├── test-pdf-bookmarks.tex
│   ├── test-print-theme.pdf
│   ├── test-print-theme.tex
│   ├── test-quickcheck-registry.cornell-1.cnk
│   ├── test-quickcheck-registry.pdf
│   ├── test-quickcheck-registry.tex
│   ├── test-shortnames.pdf
│   ├── test-shortnames.tex
│   ├── test-smart-qr.pdf
│   ├── test-smart-qr.tex
│   ├── test-utf8-truefalse.pdf
│   └── test-utf8-truefalse.tex
├── .gitattributes
├── .gitignore
├── .latexmkrc
└── README.md
```

### 3.9. `book-08-20261122-university-physics`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\book-08-20261122-university-physics`
- **Thống kê:** 195 tệp | 16 thư mục con | 2.76 MB | Git: `clean` | `raw/` nội bộ: Không
- **Phân bố phần mở rộng:** `.tex`: 63, `.md`: 54, `.png`: 32, `.tikz`: 16, `.pdf`: 12, `.py`: 9, `.sty`: 4, `(no-ext)`: 3, `.json`: 2

```text
book-08-20261122-university-physics/
├── .git/ [bỏ qua nội bộ Git]
├── build/
├── design/
│   ├── design_01_2026-11-22_brief-contents.md
│   ├── design_02_2026-11-22_detailed-contents.md
│   ├── design_03_2026-11-22_chapter-opener-trang-le-trang-chan.md
│   ├── design_04_2026-11-22_body-spread-trang-noi-dung-hop-su-pham.md
│   ├── design_05_2026-11-22_single-column-problem-solving-strategy-box.md
│   ├── design_06_2026-11-22_frontiers-of-research-sidebar-box.md
│   ├── design_07_2026-11-22_example-box-multi-column-strategy.md
│   ├── design_08_2026-11-22_academic-table-margin-technical-illustration.md
│   ├── design_09_2026-11-22_test-your-understanding-box-worked-examples.md
│   ├── design_10_2026-11-22_caution-box-vector-diagram-grid.md
│   ├── design_11_2026-11-22_chapter-summary-trang-tong-ket-chuong.md
│   └── design_12_2026-11-22_end-of-chapter-problems-key-terms.md
├── docs/
│   ├── pearson-physics-api-reference.md
│   └── README.md
├── examples/
│   ├── demos/
│   │   ├── demo_01_2026-11-22_full-package-commands.pdf
│   │   └── demo_01_2026-11-22_full-package-commands.tex
│   ├── example-002_2026-11-27_chuong-mau-vecto.pdf
│   ├── example-002_2026-11-27_chuong-mau-vecto.tex
│   └── README.md
├── plans/
│   ├── adr/
│   │   ├── ADR-001_le-trong-ngoai.md
│   │   ├── ADR-002_phong-chu.md
│   │   ├── ADR-003_ky-tu-moi-dong.md
│   │   ├── ADR-004_mau-tuong-phan.md
│   │   ├── ADR-005_thang-chu-luoi-doc.md
│   │   ├── ADR-006_o-so-chuong-bang.md
│   │   ├── ADR-007_nhan-hinh.md
│   │   ├── ADR-008_hoan-tac-plan-003.md
│   │   ├── ADR-009_vach-caution.md
│   │   ├── ADR-010_le-trang.md
│   │   ├── ADR-011_git-cuc-bo.md
│   │   ├── ADR-012_dieu-chinh-phase-1.md
│   │   ├── ADR-013_ho-tro-oneside.md
│   │   ├── ADR-014_kien-truc-dong-chay-trang.md
│   │   ├── ADR-015_khoi-khong-ngat-trang.md
│   │   ├── ADR-016_cot-frontiers-31.md
│   │   ├── ADR-017_phia-learning-goals.md
│   │   ├── ADR-018_mau-o-so-chuong.md
│   │   ├── ADR-019_gioi-han-29-mau.md
│   │   ├── ADR-020_chia-cot-vi-du.md
│   │   ├── ADR-021_vong-xoay-net-lien.md
│   │   ├── ADR-022_chi-so-trong-hinh.md
│   │   ├── ADR-023_chinh-sach-pdflatex.md
│   │   └── README.md
│   ├── plan-001_ke-hoach-thuc-thi-toan-bo-he-thong-thiet-ke-sach-giao-khoa_master_execution_plan.md
│   ├── plan-002_ke-hoach-chinh-sua-tham-my-theo-reviews-01_aesthetic_remediation_plan.md
│   ├── plan-003_ke-hoach-nang-cap-tham-my.md
│   └── plan-004_ke-hoach-khac-phuc-theo-reviews-04_forensic-remediation_plan.md
├── reviews/
│   ├── baseline/
│   │   ├── baseline_demo_01_2026-11-22_full-package-commands_p01.png
│   │   ├── baseline_demo_01_2026-11-22_full-package-commands_p02.png
│   │   ├── baseline_demo_01_2026-11-22_full-package-commands_p03.png
│   │   ├── baseline_demo_01_2026-11-22_full-package-commands_p04.png
│   │   ├── baseline_demo_01_2026-11-22_full-package-commands_p05.png
│   │   ├── baseline_demo_01_2026-11-22_full-package-commands_p06.png
│   │   ├── baseline_demo_01_2026-11-22_full-package-commands_p07.png
│   │   ├── baseline_demo_01_2026-11-22_full-package-commands_p08.png
│   │   ├── baseline_demo_01_2026-11-22_full-package-commands_p09.png
│   │   ├── baseline_demo_01_2026-11-22_full-package-commands_p10.png
│   │   ├── baseline_demo_01_2026-11-22_full-package-commands_p11.png
│   │   ├── baseline_demo_01_2026-11-22_full-package-commands_p12.png
│   │   ├── baseline_demo_01_2026-11-22_full-package-commands_p13.png
│   │   ├── baseline_qg_phase1_test_p01.png
│   │   ├── baseline_qg_phase1_test_p02.png
│   │   ├── baseline_qg_phase1_test_p03.png
│   │   ├── baseline_qg_phase1_test_p04.png
│   │   ├── baseline_qg_phase2_test_p01.png
│   │   ├── baseline_qg_phase2_test_p02.png
│   │   ├── baseline_qg_phase2_test_p03.png
│   │   ├── baseline_qg_phase2_test_p04.png
│   │   ├── baseline_qg_phase3_test_p01.png
│   │   ├── baseline_qg_phase3_test_p02.png
│   │   ├── baseline_qg_phase3_test_p03.png
│   │   ├── baseline_qg_phase3_test_p04.png
│   │   ├── baseline_qg_phase4_test_p01.png
│   │   ├── baseline_qg_phase4_test_p02.png
│   │   ├── baseline_qg_phase4_test_p03.png
│   │   ├── baseline_qg_phase4_test_p04.png
│   │   ├── baseline_qg_phase4_test_p05.png
│   │   ├── baseline_qg_phase4_test_p06.png
│   │   └── baseline_qg_phase4_test_p07.png
│   ├── checklists/
│   │   └── figures.md
│   ├── reviews_00_2026-11-22_phase2-font-and-column-measurements.md
│   ├── reviews_00_2026-11-22_visual-review-checklist.md
│   ├── reviews_01_2026-11-22_aesthetic-and-harmony-audit.md
│   ├── reviews_02_2026-11-23_aesthetic-and-harmony-audit.md
│   ├── reviews_03_2026-11-23_pearson-physics-aesthetic-design-audit.md
│   ├── reviews_04_2026-11-27_forensic-qa-audit.md
│   └── reviews_05_2026-11-27_forensic-qa-audit.md
├── src/
│   ├── figures/
│   │   ├── fig_1_12.tikz
│   │   ├── fig_1_13.tikz
│   │   ├── fig_1_14.tikz
│   │   ├── fig_1_2.tikz
│   │   ├── fig_1_33.tikz
│   │   ├── fig_1_34.tikz
│   │   ├── fig_1_35.tikz
│   │   ├── fig_1_36.tikz
│   │   ├── fig_1_37.tikz
│   │   ├── fig_1_38.tikz
│   │   ├── fig_1_8.tikz
│   │   ├── fig_sum_1_parallelogram.tikz
│   │   ├── fig_sum_2_components.tikz
│   │   ├── fig_sum_3_unit_vectors.tikz
│   │   ├── fig_sum_4_dot_product.tikz
│   │   └── fig_sum_5_cross_product.tikz
│   ├── pearson_physics_components.sty
│   ├── pearson_physics_pages.sty
│   ├── pearson_physics_tokens.sty
│   ├── pearson_physics_vectors.sty
│   ├── PHASE5_AUDIT_REPORT.md
│   ├── qg_phase1_test_lua.pdf
│   ├── qg_phase1_test_xe.pdf
│   ├── qg_phase1_test.pdf
│   ├── qg_phase1_test.tex
│   ├── qg_phase2_test_xe.pdf
│   ├── qg_phase2_test.pdf
│   ├── qg_phase2_test.tex
│   ├── qg_phase3_test_xe.pdf
│   ├── qg_phase3_test.pdf
│   ├── qg_phase3_test.tex
│   ├── qg_phase4_test_lua.pdf
│   ├── qg_phase4_test_xe.pdf
│   ├── qg_phase4_test.pdf
│   └── qg_phase4_test.tex
├── tests/
│   ├── edge/
│   │   ├── e01_parity_break.tex
│   │   ├── e02_oneside.tex
│   │   ├── e03_long_example.tex
│   │   ├── e04_long_table.tex
│   │   ├── e05_strategy_bad_arg.tex
│   │   ├── e06_strategy2_in_pgrow.tex
│   │   ├── e07_long_pgrow.tex
│   │   ├── e08_ref.tex
│   │   ├── e09_hyper.tex
│   │   ├── e10_xcolor_before.tex
│   │   ├── e11_xcolor_after.tex
│   │   ├── e12_geometry_user.tex
│   │   ├── e13_book.tex
│   │   ├── e14_long_titles.tex
│   │   ├── e15_draft.tex
│   │   ├── e16_summary7.tex
│   │   ├── e17_summary_long.tex
│   │   ├── e18_opener_long.tex
│   │   ├── e19_frontier_longname.tex
│   │   ├── e20_vectors_only.tex
│   │   ├── e21_multi_paragraph_args.tex
│   │   ├── e22_blocks_in_pgrow.tex
│   │   ├── e23_parity_flow.tex
│   │   ├── e24_running_head_marks.tex
│   │   ├── e25_continued_after_reset.tex
│   │   ├── e26_strategy2_long.tex
│   │   ├── e27_threecol_long.tex
│   │   ├── e28_summaryrow_too_long.tex
│   │   ├── e29_keyterms_too_long.tex
│   │   ├── e30_other_blocks_long.tex
│   │   ├── e31_options_off.tex
│   │   ├── e32_options_default.tex
│   │   ├── e33_unknown_option.tex
│   │   ├── e34_token_override.tex
│   │   ├── e35_references.tex
│   │   ├── e36_table_style.tex
│   │   ├── e37_component_style.tex
│   │   ├── e38_page_styles_heads.tex
│   │   ├── e39_chapter_opener.tex
│   │   ├── e40_contents.tex
│   │   ├── e41_end_matter.tex
│   │   ├── e42_summary_sweep.tex
│   │   ├── e43_example_page_foot.tex
│   │   ├── e44_columns_headings.tex
│   │   ├── e45_figures.tex
│   │   ├── e46_figure_caption.tex
│   │   ├── e47_pdftex_vietnamese.tex
│   │   ├── e48_pdftex_allowed.tex
│   │   ├── e49_pdftex_vectors_only.tex
│   │   └── e50_block_after_row.tex
│   ├── fixtures/
│   │   ├── w01_widths.tex
│   │   ├── w02_summary_eqnum.tex
│   │   ├── w03_summary_sweep.tex
│   │   ├── w04_example_sweep.tex
│   │   └── w05_blocks_sweep.tex
│   ├── baseline_red.json
│   ├── cases.json
│   ├── README.md
│   └── sample_chapter.tex
├── tools/
│   ├── api_audit.py
│   ├── colcheck.py
│   ├── colcheck.tex
│   ├── compare_pdfs.py
│   ├── literal_audit.py
│   ├── measure_pdf.py
│   ├── render_pages.py
│   ├── run_all.py
│   ├── token_audit.py
│   └── type_audit.py
├── .gitattributes
├── .gitignore
├── .latexmkrc
└── README.md
```

### 3.10. `book-09-20261126-calculus-early-transcendental`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\book-09-20261126-calculus-early-transcendental`
- **Thống kê:** 1,756 tệp | 1,305 thư mục con | 7.48 MB | Git: `clean` | `raw/` nội bộ: Không
- **Phân bố phần mở rộng:** `.json`: 1269, `.tex`: 340, `.sty`: 54, `.pdf`: 46, `.md`: 22, `.py`: 7, `(no-ext)`: 5, `.txt`: 4, `.png`: 4, `.cls`: 3, `.sh`: 1, `.ps1`: 1

```text
book-09-20261126-calculus-early-transcendental/
├── .git/ [bỏ qua nội bộ Git]
├── build/
├── design/
│   ├── master_spec_scl_phan1.md
│   ├── master_spec_scl_phan2.md
│   ├── master_spec_scl_phan3.md
│   ├── master_spec_scl_phan4.md
│   ├── master_spec_scl_phan5.md
│   ├── master_spec_scl_phan6.md
│   ├── master_spec_scl_phan7.md
│   └── master_spec_scl_tong_hop.md
├── docs/
│   ├── adr/
│   │   └── ADR-register-addendum.md
│   ├── frozen-api-M1.md
│   ├── frozen-api-M2.md
│   ├── frozen-api-M3.md
│   ├── frozen-api-M4.md
│   ├── frozen-api-M5.md
│   ├── frozen-api-M6.md
│   ├── frozen-api-M7.md
│   ├── QA-audit-2026-11-26.md
│   └── REMEDIATION-PLAN-2026-11-26.md
├── examples/
│   └── example-01-20261127-full-feature-demo/
│       ├── _aux/
│       │   ├── parts/
│       │   ├── demo-vietnamese.pdf
│       │   ├── main-crop.pdf
│       │   ├── main-nosolutions.pdf
│       │   ├── main-screen.pdf
│       │   └── main.pdf
│       ├── figures/
│       │   ├── chapter-derivative.png
│       │   ├── chapter-limits.png
│       │   ├── make_figures.py
│       │   ├── margin-bridge.png
│       │   └── portrait.png
│       ├── parts/
│       │   ├── appendix.tex
│       │   ├── chapter1.tex
│       │   ├── chapter2.tex
│       │   └── front.tex
│       ├── .gitignore
│       ├── build.ps1
│       ├── demo-vietnamese.pdf
│       ├── demo-vietnamese.tex
│       ├── main-crop.pdf
│       ├── main-nosolutions.pdf
│       ├── main-screen.pdf
│       ├── main.pdf
│       ├── main.tex
│       └── README.md
├── plans/
│   └── blueprint_cls_calculus_et.md
├── src/
│   ├── modules/
│   │   ├── calcet-boxes.sty
│   │   ├── calcet-compat.sty
│   │   ├── calcet-counters.sty
│   │   ├── calcet-exercises.sty
│   │   ├── calcet-floats.sty
│   │   ├── calcet-fonts.sty
│   │   ├── calcet-frontmatter.sty
│   │   ├── calcet-graphics.sty
│   │   ├── calcet-helpers.sty
│   │   ├── calcet-hierarchy.sty
│   │   ├── calcet-icons.sty
│   │   ├── calcet-layout.sty
│   │   ├── calcet-math.sty
│   │   ├── calcet-opener.sty
│   │   ├── calcet-pagestyles.sty
│   │   ├── calcet-primitives.sty
│   │   ├── calcet-toc.sty
│   │   └── calcet-tokens.sty
│   └── calcet.cls
├── tests/
│   ├── _build/
│   │   ├── lua/
│   │   │   ├── _exit_codes.json
│   │   │   ├── calcet-boxes.sty
│   │   │   ├── calcet-compat.sty
│   │   │   ├── calcet-counters.sty
│   │   │   ├── calcet-exercises.sty
│   │   │   ├── calcet-floats.sty
│   │   │   ├── calcet-fonts.sty
│   │   │   ├── calcet-frontmatter.sty
│   │   │   ├── calcet-graphics.sty
│   │   │   ├── calcet-helpers.sty
│   │   │   ├── calcet-hierarchy.sty
│   │   │   ├── calcet-icons.sty
│   │   │   ├── calcet-layout.sty
│   │   │   ├── calcet-math.sty
│   │   │   ├── calcet-opener.sty
│   │   │   ├── calcet-pagestyles.sty
│   │   │   ├── calcet-primitives.sty
│   │   │   ├── calcet-toc.sty
│   │   │   ├── calcet-tokens.sty
│   │   │   ├── calcet.cls
│   │   │   ├── h1_vietnamese.tex
│   │   │   ├── h10_biography16.tex
│   │   │   ├── h2_licensed_fallback.tex
│   │   │   ├── h3_subsection_page_bottom.tex
│   │   │   ├── h4_remark_math.tex
│   │   │   ├── h5_split_formula.tex
│   │   │   ├── h6_exercise_table.tex
│   │   │   ├── h7_blocktable_verso.tex
│   │   │   ├── h8_graphpanels.tex
│   │   │   ├── h9_short_line_display.tex
│   │   │   ├── p01_subsec_opt.tex
│   │   │   ├── p02_cref.tex
│   │   │   ├── p03_defmath.tex
│   │   │   ├── p04_defaccent.tex
│   │   │   ├── p05_defviet.tex
│   │   │   ├── p06_keyleak.tex
│   │   │   ├── p07_exfigure_num.tex
│   │   │   ├── p08_exset_flow.tex
│   │   │   ├── p09_flow_qc.tex
│   │   │   ├── p10_marginbox_pagebreak.tex
│   │   │   ├── p11_defpage.tex
│   │   │   ├── p12_front_long.tex
│   │   │   ├── p13_focus_short.tex
│   │   │   ├── p14_review_blocks.tex
│   │   │   ├── p15_screen.tex
│   │   │   ├── p16_mc_long.tex
│   │   │   ├── p17_exdisplay.tex
│   │   │   ├── p18_solutions_off.tex
│   │   │   ├── p19_unknown_option.tex
│   │   │   ├── p20_itemize_ex.tex
│   │   │   ├── p21_nested_box.tex
│   │   │   ├── p22_toclinks.tex
│   │   │   ├── p23_summary_long.tex
│   │   │   ├── p24_hang_after_exercise.tex
│   │   │   ├── p25_subsec_anchor.tex
│   │   │   ├── p26_proof.tex
│   │   │   ├── p27_solution_parts.tex
│   │   │   ├── p28_api.tex
│   │   │   ├── p29_block_flow.tex
│   │   │   ├── p30_review_midpage.tex
│   │   │   ├── p31_exset_newpage.tex
│   │   │   ├── p32_set_near_bottom.tex
│   │   │   ├── p33_text_after_blocks.tex
│   │   │   ├── p34_exercise_continuation.tex
│   │   │   ├── p35_focus_vertical.tex
│   │   │   ├── p36_focus_two.tex
│   │   │   ├── p37_focus_outside.tex
│   │   │   ├── p38_section_3lines.tex
│   │   │   ├── p39_subsection_forms.tex
│   │   │   ├── p40_smallcaps_titles.tex
│   │   │   ├── p41_exfigure_refs.tex
│   │   │   ├── p42_exfigure_early.tex
│   │   │   ├── p43_split_starred.tex
│   │   │   ├── p44_split_plain.tex
│   │   │   ├── p45_oversized_exercise.tex
│   │   │   ├── p46_exercise_footnote.tex
│   │   │   ├── p47_marginfigure_slots.tex
│   │   │   ├── p48_crop_off.tex
│   │   │   ├── p49_crop_on.tex
│   │   │   ├── p50_margin_sweep.tex
│   │   │   ├── p51_margin_stays.tex
│   │   │   ├── p52_supplements_url.tex
│   │   │   ├── p53_review_header.tex
│   │   │   ├── p54_opener_clearance.tex
│   │   │   ├── p55_lists_in_exercises.tex
│   │   │   ├── p56_block_colours.tex
│   │   │   ├── p57_note_off.tex
│   │   │   ├── p58_vdots.tex
│   │   │   ├── p59_exercise_tables.tex
│   │   │   ├── p60_figure_sides.tex
│   │   │   ├── p61_graphics_styles.tex
│   │   │   ├── p62_endmark_places.tex
│   │   │   ├── p63_box_display_ends.tex
│   │   │   ├── p64_biography_variants.tex
│   │   │   ├── p65_annotation_spacing.tex
│   │   │   ├── p66_bullets_two_columns.tex
│   │   │   ├── p67_reviewers_units.tex
│   │   │   ├── p68_tall_displays_stix.tex
│   │   │   ├── p68_tall_displays_termes.tex
│   │   │   ├── p69_vietnamese_labels.tex
│   │   │   ├── p70_english_labels.tex
│   │   │   ├── p71_api_calls.tex
│   │   │   ├── p72_tokens_default.tex
│   │   │   ├── p73_tokens_changed.tex
│   │   │   ├── p74_chapter_lead_text.tex
│   │   │   ├── p75_table_labels.tex
│   │   │   ├── p76_subfig_bullets.tex
│   │   │   ├── p77_heading_breaks.tex
│   │   │   ├── t-all.tex
│   │   │   ├── t1-fonts.tex
│   │   │   ├── t1-neg.tex
│   │   │   ├── t1-tokens.tex
│   │   │   ├── t2-grid.tex
│   │   │   ├── t2-oneside.tex
│   │   │   ├── t2-pagestyles.tex
│   │   │   ├── t3-frontmatter.tex
│   │   │   ├── t3-hierarchy.tex
│   │   │   ├── t3-opener.tex
│   │   │   ├── t3-stress.tex
│   │   │   ├── t4-data.tex
│   │   │   ├── t4-toc.tex
│   │   │   ├── t5-boxes.tex
│   │   │   ├── t5-counters.tex
│   │   │   ├── t5-hard.tex
│   │   │   ├── t6-floats.tex
│   │   │   ├── t6-graphics.tex
│   │   │   ├── t6-hard.tex
│   │   │   ├── t6-math.tex
│   │   │   ├── t7-exercises.tex
│   │   │   ├── t7-hard-off.tex
│   │   │   └── t7-hard.tex
│   │   ├── xe/
│   │   │   ├── _exit_codes.json
│   │   │   ├── calcet-boxes.sty
│   │   │   ├── calcet-compat.sty
│   │   │   ├── calcet-counters.sty
│   │   │   ├── calcet-exercises.sty
│   │   │   ├── calcet-floats.sty
│   │   │   ├── calcet-fonts.sty
│   │   │   ├── calcet-frontmatter.sty
│   │   │   ├── calcet-graphics.sty
│   │   │   ├── calcet-helpers.sty
│   │   │   ├── calcet-hierarchy.sty
│   │   │   ├── calcet-icons.sty
│   │   │   ├── calcet-layout.sty
│   │   │   ├── calcet-math.sty
│   │   │   ├── calcet-opener.sty
│   │   │   ├── calcet-pagestyles.sty
│   │   │   ├── calcet-primitives.sty
│   │   │   ├── calcet-toc.sty
│   │   │   ├── calcet-tokens.sty
│   │   │   ├── calcet.cls
│   │   │   ├── h1_vietnamese.tex
│   │   │   ├── h10_biography16.tex
│   │   │   ├── h2_licensed_fallback.tex
│   │   │   ├── h3_subsection_page_bottom.tex
│   │   │   ├── h4_remark_math.tex
│   │   │   ├── h5_split_formula.tex
│   │   │   ├── h6_exercise_table.tex
│   │   │   ├── h7_blocktable_verso.tex
│   │   │   ├── h8_graphpanels.tex
│   │   │   ├── h9_short_line_display.tex
│   │   │   ├── p01_subsec_opt.tex
│   │   │   ├── p02_cref.tex
│   │   │   ├── p03_defmath.tex
│   │   │   ├── p04_defaccent.tex
│   │   │   ├── p05_defviet.tex
│   │   │   ├── p06_keyleak.tex
│   │   │   ├── p07_exfigure_num.tex
│   │   │   ├── p08_exset_flow.tex
│   │   │   ├── p09_flow_qc.tex
│   │   │   ├── p10_marginbox_pagebreak.tex
│   │   │   ├── p11_defpage.tex
│   │   │   ├── p12_front_long.tex
│   │   │   ├── p13_focus_short.tex
│   │   │   ├── p14_review_blocks.tex
│   │   │   ├── p15_screen.tex
│   │   │   ├── p16_mc_long.tex
│   │   │   ├── p17_exdisplay.tex
│   │   │   ├── p18_solutions_off.tex
│   │   │   ├── p19_unknown_option.tex
│   │   │   ├── p20_itemize_ex.tex
│   │   │   ├── p21_nested_box.tex
│   │   │   ├── p22_toclinks.tex
│   │   │   ├── p23_summary_long.tex
│   │   │   ├── p24_hang_after_exercise.tex
│   │   │   ├── p25_subsec_anchor.tex
│   │   │   ├── p26_proof.tex
│   │   │   ├── p27_solution_parts.tex
│   │   │   ├── p28_api.tex
│   │   │   ├── p29_block_flow.tex
│   │   │   ├── p30_review_midpage.tex
│   │   │   ├── p31_exset_newpage.tex
│   │   │   ├── p32_set_near_bottom.tex
│   │   │   ├── p33_text_after_blocks.tex
│   │   │   ├── p34_exercise_continuation.tex
│   │   │   ├── p35_focus_vertical.tex
│   │   │   ├── p36_focus_two.tex
│   │   │   ├── p37_focus_outside.tex
│   │   │   ├── p38_section_3lines.tex
│   │   │   ├── p39_subsection_forms.tex
│   │   │   ├── p40_smallcaps_titles.tex
│   │   │   ├── p41_exfigure_refs.tex
│   │   │   ├── p42_exfigure_early.tex
│   │   │   ├── p43_split_starred.tex
│   │   │   ├── p44_split_plain.tex
│   │   │   ├── p45_oversized_exercise.tex
│   │   │   ├── p46_exercise_footnote.tex
│   │   │   ├── p47_marginfigure_slots.tex
│   │   │   ├── p48_crop_off.tex
│   │   │   ├── p49_crop_on.tex
│   │   │   ├── p50_margin_sweep.tex
│   │   │   ├── p51_margin_stays.tex
│   │   │   ├── p52_supplements_url.tex
│   │   │   ├── p53_review_header.tex
│   │   │   ├── p54_opener_clearance.tex
│   │   │   ├── p55_lists_in_exercises.tex
│   │   │   ├── p56_block_colours.tex
│   │   │   ├── p57_note_off.tex
│   │   │   ├── p58_vdots.tex
│   │   │   ├── p59_exercise_tables.tex
│   │   │   ├── p60_figure_sides.tex
│   │   │   ├── p61_graphics_styles.tex
│   │   │   ├── p62_endmark_places.tex
│   │   │   ├── p63_box_display_ends.tex
│   │   │   ├── p64_biography_variants.tex
│   │   │   ├── p65_annotation_spacing.tex
│   │   │   ├── p66_bullets_two_columns.tex
│   │   │   ├── p67_reviewers_units.tex
│   │   │   ├── p68_tall_displays_stix.tex
│   │   │   ├── p68_tall_displays_termes.tex
│   │   │   ├── p69_vietnamese_labels.tex
│   │   │   ├── p70_english_labels.tex
│   │   │   ├── p71_api_calls.tex
│   │   │   ├── p72_tokens_default.tex
│   │   │   ├── p73_tokens_changed.tex
│   │   │   ├── p74_chapter_lead_text.tex
│   │   │   ├── p75_table_labels.tex
│   │   │   ├── p76_subfig_bullets.tex
│   │   │   ├── p77_heading_breaks.tex
│   │   │   ├── t-all.tex
│   │   │   ├── t1-fonts.tex
│   │   │   ├── t1-neg.tex
│   │   │   ├── t1-tokens.tex
│   │   │   ├── t2-grid.tex
│   │   │   ├── t2-oneside.tex
│   │   │   ├── t2-pagestyles.tex
│   │   │   ├── t3-frontmatter.tex
│   │   │   ├── t3-hierarchy.tex
│   │   │   ├── t3-opener.tex
│   │   │   ├── t3-stress.tex
│   │   │   ├── t4-data.tex
│   │   │   ├── t4-toc.tex
│   │   │   ├── t5-boxes.tex
│   │   │   ├── t5-counters.tex
│   │   │   ├── t5-hard.tex
│   │   │   ├── t6-floats.tex
│   │   │   ├── t6-graphics.tex
│   │   │   ├── t6-hard.tex
│   │   │   ├── t6-math.tex
│   │   │   ├── t7-exercises.tex
│   │   │   ├── t7-hard-off.tex
│   │   │   └── t7-hard.tex
│   │   ├── env.before.json
│   │   ├── full.txt
│   │   ├── hardcode.txt
│   │   ├── headcmp.tex
│   │   ├── nobuild.txt
│   │   ├── results.json
│   │   └── v.txt
│   ├── _snapshots/
│   │   ├── b0/
│   │   │   ├── lua/
│   │   │   │   ├── h1_vietnamese/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h10_biography16/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h2_licensed_fallback/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h3_subsection_page_bottom/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h4_remark_math/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h5_split_formula/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h6_exercise_table/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h7_blocktable_verso/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h8_graphpanels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h9_short_line_display/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p02_cref/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p04_defaccent/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p05_defviet/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p06_keyleak/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p07_exfigure_num/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p08_exset_flow/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p09_flow_qc/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p10_marginbox_pagebreak/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p11_defpage/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p12_front_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p13_focus_short/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p14_review_blocks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p15_screen/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p16_mc_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p17_exdisplay/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p18_solutions_off/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p19_unknown_option/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p20_itemize_ex/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p21_nested_box/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p22_toclinks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p23_summary_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p24_hang_after_exercise/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p25_subsec_anchor/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p27_solution_parts/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p28_api/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t-all/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t1-fonts/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t1-tokens/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-grid/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-oneside/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-pagestyles/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-frontmatter/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-hierarchy/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-opener/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-stress/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t4-toc/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-boxes/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-counters/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-floats/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-graphics/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-math/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t7-exercises/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t7-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   └── t7-hard-off/
│   │   │   │       └── chars.json
│   │   │   └── xe/
│   │   │       ├── h1_vietnamese/
│   │   │       │   └── chars.json
│   │   │       ├── h10_biography16/
│   │   │       │   └── chars.json
│   │   │       ├── h2_licensed_fallback/
│   │   │       │   └── chars.json
│   │   │       ├── h3_subsection_page_bottom/
│   │   │       │   └── chars.json
│   │   │       ├── h4_remark_math/
│   │   │       │   └── chars.json
│   │   │       ├── h5_split_formula/
│   │   │       │   └── chars.json
│   │   │       ├── h6_exercise_table/
│   │   │       │   └── chars.json
│   │   │       ├── h7_blocktable_verso/
│   │   │       │   └── chars.json
│   │   │       ├── h8_graphpanels/
│   │   │       │   └── chars.json
│   │   │       ├── h9_short_line_display/
│   │   │       │   └── chars.json
│   │   │       ├── p02_cref/
│   │   │       │   └── chars.json
│   │   │       ├── p04_defaccent/
│   │   │       │   └── chars.json
│   │   │       ├── p05_defviet/
│   │   │       │   └── chars.json
│   │   │       ├── p06_keyleak/
│   │   │       │   └── chars.json
│   │   │       ├── p07_exfigure_num/
│   │   │       │   └── chars.json
│   │   │       ├── p08_exset_flow/
│   │   │       │   └── chars.json
│   │   │       ├── p09_flow_qc/
│   │   │       │   └── chars.json
│   │   │       ├── p10_marginbox_pagebreak/
│   │   │       │   └── chars.json
│   │   │       ├── p11_defpage/
│   │   │       │   └── chars.json
│   │   │       ├── p12_front_long/
│   │   │       │   └── chars.json
│   │   │       ├── p13_focus_short/
│   │   │       │   └── chars.json
│   │   │       ├── p14_review_blocks/
│   │   │       │   └── chars.json
│   │   │       ├── p15_screen/
│   │   │       │   └── chars.json
│   │   │       ├── p16_mc_long/
│   │   │       │   └── chars.json
│   │   │       ├── p17_exdisplay/
│   │   │       │   └── chars.json
│   │   │       ├── p18_solutions_off/
│   │   │       │   └── chars.json
│   │   │       ├── p19_unknown_option/
│   │   │       │   └── chars.json
│   │   │       ├── p20_itemize_ex/
│   │   │       │   └── chars.json
│   │   │       ├── p21_nested_box/
│   │   │       │   └── chars.json
│   │   │       ├── p22_toclinks/
│   │   │       │   └── chars.json
│   │   │       ├── p23_summary_long/
│   │   │       │   └── chars.json
│   │   │       ├── p24_hang_after_exercise/
│   │   │       │   └── chars.json
│   │   │       ├── p25_subsec_anchor/
│   │   │       │   └── chars.json
│   │   │       ├── p27_solution_parts/
│   │   │       │   └── chars.json
│   │   │       ├── p28_api/
│   │   │       │   └── chars.json
│   │   │       ├── t-all/
│   │   │       │   └── chars.json
│   │   │       ├── t1-fonts/
│   │   │       │   └── chars.json
│   │   │       ├── t1-tokens/
│   │   │       │   └── chars.json
│   │   │       ├── t2-grid/
│   │   │       │   └── chars.json
│   │   │       ├── t2-oneside/
│   │   │       │   └── chars.json
│   │   │       ├── t2-pagestyles/
│   │   │       │   └── chars.json
│   │   │       ├── t3-frontmatter/
│   │   │       │   └── chars.json
│   │   │       ├── t3-hierarchy/
│   │   │       │   └── chars.json
│   │   │       ├── t3-opener/
│   │   │       │   └── chars.json
│   │   │       ├── t3-stress/
│   │   │       │   └── chars.json
│   │   │       ├── t4-toc/
│   │   │       │   └── chars.json
│   │   │       ├── t5-boxes/
│   │   │       │   └── chars.json
│   │   │       ├── t5-counters/
│   │   │       │   └── chars.json
│   │   │       ├── t5-hard/
│   │   │       │   └── chars.json
│   │   │       ├── t6-floats/
│   │   │       │   └── chars.json
│   │   │       ├── t6-graphics/
│   │   │       │   └── chars.json
│   │   │       ├── t6-hard/
│   │   │       │   └── chars.json
│   │   │       ├── t6-math/
│   │   │       │   └── chars.json
│   │   │       ├── t7-exercises/
│   │   │       │   └── chars.json
│   │   │       ├── t7-hard/
│   │   │       │   └── chars.json
│   │   │       └── t7-hard-off/
│   │   │           └── chars.json
│   │   ├── b1a/
│   │   │   ├── lua/
│   │   │   │   ├── h1_vietnamese/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h10_biography16/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h2_licensed_fallback/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h3_subsection_page_bottom/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h4_remark_math/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h5_split_formula/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h6_exercise_table/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h7_blocktable_verso/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h8_graphpanels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h9_short_line_display/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p02_cref/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p04_defaccent/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p05_defviet/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p06_keyleak/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p07_exfigure_num/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p08_exset_flow/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p09_flow_qc/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p10_marginbox_pagebreak/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p11_defpage/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p12_front_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p13_focus_short/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p14_review_blocks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p15_screen/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p16_mc_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p17_exdisplay/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p18_solutions_off/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p19_unknown_option/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p20_itemize_ex/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p21_nested_box/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p22_toclinks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p23_summary_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p24_hang_after_exercise/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p25_subsec_anchor/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p27_solution_parts/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p28_api/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t-all/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t1-fonts/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t1-tokens/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-grid/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-oneside/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-pagestyles/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-frontmatter/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-hierarchy/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-opener/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-stress/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t4-toc/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-boxes/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-counters/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-floats/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-graphics/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-math/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t7-exercises/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t7-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   └── t7-hard-off/
│   │   │   │       └── chars.json
│   │   │   └── xe/
│   │   │       ├── h1_vietnamese/
│   │   │       │   └── chars.json
│   │   │       ├── h10_biography16/
│   │   │       │   └── chars.json
│   │   │       ├── h2_licensed_fallback/
│   │   │       │   └── chars.json
│   │   │       ├── h3_subsection_page_bottom/
│   │   │       │   └── chars.json
│   │   │       ├── h4_remark_math/
│   │   │       │   └── chars.json
│   │   │       ├── h5_split_formula/
│   │   │       │   └── chars.json
│   │   │       ├── h6_exercise_table/
│   │   │       │   └── chars.json
│   │   │       ├── h7_blocktable_verso/
│   │   │       │   └── chars.json
│   │   │       ├── h8_graphpanels/
│   │   │       │   └── chars.json
│   │   │       ├── h9_short_line_display/
│   │   │       │   └── chars.json
│   │   │       ├── p02_cref/
│   │   │       │   └── chars.json
│   │   │       ├── p04_defaccent/
│   │   │       │   └── chars.json
│   │   │       ├── p05_defviet/
│   │   │       │   └── chars.json
│   │   │       ├── p06_keyleak/
│   │   │       │   └── chars.json
│   │   │       ├── p07_exfigure_num/
│   │   │       │   └── chars.json
│   │   │       ├── p08_exset_flow/
│   │   │       │   └── chars.json
│   │   │       ├── p09_flow_qc/
│   │   │       │   └── chars.json
│   │   │       ├── p10_marginbox_pagebreak/
│   │   │       │   └── chars.json
│   │   │       ├── p11_defpage/
│   │   │       │   └── chars.json
│   │   │       ├── p12_front_long/
│   │   │       │   └── chars.json
│   │   │       ├── p13_focus_short/
│   │   │       │   └── chars.json
│   │   │       ├── p14_review_blocks/
│   │   │       │   └── chars.json
│   │   │       ├── p15_screen/
│   │   │       │   └── chars.json
│   │   │       ├── p16_mc_long/
│   │   │       │   └── chars.json
│   │   │       ├── p17_exdisplay/
│   │   │       │   └── chars.json
│   │   │       ├── p18_solutions_off/
│   │   │       │   └── chars.json
│   │   │       ├── p19_unknown_option/
│   │   │       │   └── chars.json
│   │   │       ├── p20_itemize_ex/
│   │   │       │   └── chars.json
│   │   │       ├── p21_nested_box/
│   │   │       │   └── chars.json
│   │   │       ├── p22_toclinks/
│   │   │       │   └── chars.json
│   │   │       ├── p23_summary_long/
│   │   │       │   └── chars.json
│   │   │       ├── p24_hang_after_exercise/
│   │   │       │   └── chars.json
│   │   │       ├── p25_subsec_anchor/
│   │   │       │   └── chars.json
│   │   │       ├── p27_solution_parts/
│   │   │       │   └── chars.json
│   │   │       ├── p28_api/
│   │   │       │   └── chars.json
│   │   │       ├── t-all/
│   │   │       │   └── chars.json
│   │   │       ├── t1-fonts/
│   │   │       │   └── chars.json
│   │   │       ├── t1-tokens/
│   │   │       │   └── chars.json
│   │   │       ├── t2-grid/
│   │   │       │   └── chars.json
│   │   │       ├── t2-oneside/
│   │   │       │   └── chars.json
│   │   │       ├── t2-pagestyles/
│   │   │       │   └── chars.json
│   │   │       ├── t3-frontmatter/
│   │   │       │   └── chars.json
│   │   │       ├── t3-hierarchy/
│   │   │       │   └── chars.json
│   │   │       ├── t3-opener/
│   │   │       │   └── chars.json
│   │   │       ├── t3-stress/
│   │   │       │   └── chars.json
│   │   │       ├── t4-toc/
│   │   │       │   └── chars.json
│   │   │       ├── t5-boxes/
│   │   │       │   └── chars.json
│   │   │       ├── t5-counters/
│   │   │       │   └── chars.json
│   │   │       ├── t5-hard/
│   │   │       │   └── chars.json
│   │   │       ├── t6-floats/
│   │   │       │   └── chars.json
│   │   │       ├── t6-graphics/
│   │   │       │   └── chars.json
│   │   │       ├── t6-hard/
│   │   │       │   └── chars.json
│   │   │       ├── t6-math/
│   │   │       │   └── chars.json
│   │   │       ├── t7-exercises/
│   │   │       │   └── chars.json
│   │   │       ├── t7-hard/
│   │   │       │   └── chars.json
│   │   │       └── t7-hard-off/
│   │   │           └── chars.json
│   │   ├── base12/
│   │   │   ├── lua/
│   │   │   │   ├── h1_vietnamese/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h10_biography16/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h2_licensed_fallback/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h3_subsection_page_bottom/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h4_remark_math/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h5_split_formula/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h6_exercise_table/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h7_blocktable_verso/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h8_graphpanels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h9_short_line_display/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p01_subsec_opt/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p02_cref/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p03_defmath/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p04_defaccent/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p05_defviet/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p06_keyleak/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p07_exfigure_num/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p08_exset_flow/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p09_flow_qc/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p10_marginbox_pagebreak/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p11_defpage/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p12_front_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p13_focus_short/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p14_review_blocks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p15_screen/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p16_mc_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p17_exdisplay/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p18_solutions_off/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p19_unknown_option/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p20_itemize_ex/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p21_nested_box/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p22_toclinks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p23_summary_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p24_hang_after_exercise/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p25_subsec_anchor/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p26_proof/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p27_solution_parts/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p28_api/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p29_block_flow/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p30_review_midpage/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p31_exset_newpage/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p32_set_near_bottom/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p33_text_after_blocks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p34_exercise_continuation/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p35_focus_vertical/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p36_focus_two/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p38_section_3lines/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p39_subsection_forms/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p40_smallcaps_titles/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p41_exfigure_refs/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p43_split_starred/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p44_split_plain/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p45_oversized_exercise/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p46_exercise_footnote/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p47_marginfigure_slots/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p48_crop_off/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p49_crop_on/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p50_margin_sweep/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p51_margin_stays/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p52_supplements_url/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p53_review_header/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p54_opener_clearance/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p55_lists_in_exercises/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p56_block_colours/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p57_note_off/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p58_vdots/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p59_exercise_tables/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p60_figure_sides/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p61_graphics_styles/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p62_endmark_places/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p63_box_display_ends/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p64_biography_variants/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p65_annotation_spacing/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p66_bullets_two_columns/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p67_reviewers_units/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p68_tall_displays_stix/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p68_tall_displays_termes/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p69_vietnamese_labels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p70_english_labels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p71_api_calls/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t-all/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t1-fonts/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t1-tokens/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-grid/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-oneside/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-pagestyles/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-frontmatter/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-hierarchy/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-opener/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-stress/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t4-toc/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-boxes/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-counters/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-floats/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-graphics/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-math/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t7-exercises/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t7-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   └── t7-hard-off/
│   │   │   │       └── chars.json
│   │   │   └── xe/
│   │   │       ├── h1_vietnamese/
│   │   │       │   └── chars.json
│   │   │       ├── h10_biography16/
│   │   │       │   └── chars.json
│   │   │       ├── h2_licensed_fallback/
│   │   │       │   └── chars.json
│   │   │       ├── h3_subsection_page_bottom/
│   │   │       │   └── chars.json
│   │   │       ├── h4_remark_math/
│   │   │       │   └── chars.json
│   │   │       ├── h5_split_formula/
│   │   │       │   └── chars.json
│   │   │       ├── h6_exercise_table/
│   │   │       │   └── chars.json
│   │   │       ├── h7_blocktable_verso/
│   │   │       │   └── chars.json
│   │   │       ├── h8_graphpanels/
│   │   │       │   └── chars.json
│   │   │       ├── h9_short_line_display/
│   │   │       │   └── chars.json
│   │   │       ├── p01_subsec_opt/
│   │   │       │   └── chars.json
│   │   │       ├── p02_cref/
│   │   │       │   └── chars.json
│   │   │       ├── p03_defmath/
│   │   │       │   └── chars.json
│   │   │       ├── p04_defaccent/
│   │   │       │   └── chars.json
│   │   │       ├── p05_defviet/
│   │   │       │   └── chars.json
│   │   │       ├── p06_keyleak/
│   │   │       │   └── chars.json
│   │   │       ├── p07_exfigure_num/
│   │   │       │   └── chars.json
│   │   │       ├── p08_exset_flow/
│   │   │       │   └── chars.json
│   │   │       ├── p09_flow_qc/
│   │   │       │   └── chars.json
│   │   │       ├── p10_marginbox_pagebreak/
│   │   │       │   └── chars.json
│   │   │       ├── p11_defpage/
│   │   │       │   └── chars.json
│   │   │       ├── p12_front_long/
│   │   │       │   └── chars.json
│   │   │       ├── p13_focus_short/
│   │   │       │   └── chars.json
│   │   │       ├── p14_review_blocks/
│   │   │       │   └── chars.json
│   │   │       ├── p15_screen/
│   │   │       │   └── chars.json
│   │   │       ├── p16_mc_long/
│   │   │       │   └── chars.json
│   │   │       ├── p17_exdisplay/
│   │   │       │   └── chars.json
│   │   │       ├── p18_solutions_off/
│   │   │       │   └── chars.json
│   │   │       ├── p19_unknown_option/
│   │   │       │   └── chars.json
│   │   │       ├── p20_itemize_ex/
│   │   │       │   └── chars.json
│   │   │       ├── p21_nested_box/
│   │   │       │   └── chars.json
│   │   │       ├── p22_toclinks/
│   │   │       │   └── chars.json
│   │   │       ├── p23_summary_long/
│   │   │       │   └── chars.json
│   │   │       ├── p24_hang_after_exercise/
│   │   │       │   └── chars.json
│   │   │       ├── p25_subsec_anchor/
│   │   │       │   └── chars.json
│   │   │       ├── p26_proof/
│   │   │       │   └── chars.json
│   │   │       ├── p27_solution_parts/
│   │   │       │   └── chars.json
│   │   │       ├── p28_api/
│   │   │       │   └── chars.json
│   │   │       ├── p29_block_flow/
│   │   │       │   └── chars.json
│   │   │       ├── p30_review_midpage/
│   │   │       │   └── chars.json
│   │   │       ├── p31_exset_newpage/
│   │   │       │   └── chars.json
│   │   │       ├── p32_set_near_bottom/
│   │   │       │   └── chars.json
│   │   │       ├── p33_text_after_blocks/
│   │   │       │   └── chars.json
│   │   │       ├── p34_exercise_continuation/
│   │   │       │   └── chars.json
│   │   │       ├── p35_focus_vertical/
│   │   │       │   └── chars.json
│   │   │       ├── p36_focus_two/
│   │   │       │   └── chars.json
│   │   │       ├── p38_section_3lines/
│   │   │       │   └── chars.json
│   │   │       ├── p39_subsection_forms/
│   │   │       │   └── chars.json
│   │   │       ├── p40_smallcaps_titles/
│   │   │       │   └── chars.json
│   │   │       ├── p41_exfigure_refs/
│   │   │       │   └── chars.json
│   │   │       ├── p43_split_starred/
│   │   │       │   └── chars.json
│   │   │       ├── p44_split_plain/
│   │   │       │   └── chars.json
│   │   │       ├── p45_oversized_exercise/
│   │   │       │   └── chars.json
│   │   │       ├── p46_exercise_footnote/
│   │   │       │   └── chars.json
│   │   │       ├── p47_marginfigure_slots/
│   │   │       │   └── chars.json
│   │   │       ├── p48_crop_off/
│   │   │       │   └── chars.json
│   │   │       ├── p49_crop_on/
│   │   │       │   └── chars.json
│   │   │       ├── p50_margin_sweep/
│   │   │       │   └── chars.json
│   │   │       ├── p51_margin_stays/
│   │   │       │   └── chars.json
│   │   │       ├── p52_supplements_url/
│   │   │       │   └── chars.json
│   │   │       ├── p53_review_header/
│   │   │       │   └── chars.json
│   │   │       ├── p54_opener_clearance/
│   │   │       │   └── chars.json
│   │   │       ├── p55_lists_in_exercises/
│   │   │       │   └── chars.json
│   │   │       ├── p56_block_colours/
│   │   │       │   └── chars.json
│   │   │       ├── p57_note_off/
│   │   │       │   └── chars.json
│   │   │       ├── p58_vdots/
│   │   │       │   └── chars.json
│   │   │       ├── p59_exercise_tables/
│   │   │       │   └── chars.json
│   │   │       ├── p60_figure_sides/
│   │   │       │   └── chars.json
│   │   │       ├── p61_graphics_styles/
│   │   │       │   └── chars.json
│   │   │       ├── p62_endmark_places/
│   │   │       │   └── chars.json
│   │   │       ├── p63_box_display_ends/
│   │   │       │   └── chars.json
│   │   │       ├── p64_biography_variants/
│   │   │       │   └── chars.json
│   │   │       ├── p65_annotation_spacing/
│   │   │       │   └── chars.json
│   │   │       ├── p66_bullets_two_columns/
│   │   │       │   └── chars.json
│   │   │       ├── p67_reviewers_units/
│   │   │       │   └── chars.json
│   │   │       ├── p68_tall_displays_stix/
│   │   │       │   └── chars.json
│   │   │       ├── p68_tall_displays_termes/
│   │   │       │   └── chars.json
│   │   │       ├── p69_vietnamese_labels/
│   │   │       │   └── chars.json
│   │   │       ├── p70_english_labels/
│   │   │       │   └── chars.json
│   │   │       ├── p71_api_calls/
│   │   │       │   └── chars.json
│   │   │       ├── t-all/
│   │   │       │   └── chars.json
│   │   │       ├── t1-fonts/
│   │   │       │   └── chars.json
│   │   │       ├── t1-tokens/
│   │   │       │   └── chars.json
│   │   │       ├── t2-grid/
│   │   │       │   └── chars.json
│   │   │       ├── t2-oneside/
│   │   │       │   └── chars.json
│   │   │       ├── t2-pagestyles/
│   │   │       │   └── chars.json
│   │   │       ├── t3-frontmatter/
│   │   │       │   └── chars.json
│   │   │       ├── t3-hierarchy/
│   │   │       │   └── chars.json
│   │   │       ├── t3-opener/
│   │   │       │   └── chars.json
│   │   │       ├── t3-stress/
│   │   │       │   └── chars.json
│   │   │       ├── t4-toc/
│   │   │       │   └── chars.json
│   │   │       ├── t5-boxes/
│   │   │       │   └── chars.json
│   │   │       ├── t5-counters/
│   │   │       │   └── chars.json
│   │   │       ├── t5-hard/
│   │   │       │   └── chars.json
│   │   │       ├── t6-floats/
│   │   │       │   └── chars.json
│   │   │       ├── t6-graphics/
│   │   │       │   └── chars.json
│   │   │       ├── t6-hard/
│   │   │       │   └── chars.json
│   │   │       ├── t6-math/
│   │   │       │   └── chars.json
│   │   │       ├── t7-exercises/
│   │   │       │   └── chars.json
│   │   │       ├── t7-hard/
│   │   │       │   └── chars.json
│   │   │       └── t7-hard-off/
│   │   │           └── chars.json
│   │   ├── final12/
│   │   │   ├── lua/
│   │   │   │   ├── h1_vietnamese/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h10_biography16/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h2_licensed_fallback/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h3_subsection_page_bottom/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h4_remark_math/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h5_split_formula/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h6_exercise_table/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h7_blocktable_verso/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h8_graphpanels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h9_short_line_display/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p01_subsec_opt/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p02_cref/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p03_defmath/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p04_defaccent/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p05_defviet/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p06_keyleak/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p07_exfigure_num/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p08_exset_flow/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p09_flow_qc/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p10_marginbox_pagebreak/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p11_defpage/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p12_front_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p13_focus_short/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p14_review_blocks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p15_screen/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p16_mc_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p17_exdisplay/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p18_solutions_off/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p19_unknown_option/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p20_itemize_ex/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p21_nested_box/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p22_toclinks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p23_summary_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p24_hang_after_exercise/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p25_subsec_anchor/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p26_proof/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p27_solution_parts/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p28_api/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p29_block_flow/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p30_review_midpage/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p31_exset_newpage/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p32_set_near_bottom/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p33_text_after_blocks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p34_exercise_continuation/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p35_focus_vertical/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p36_focus_two/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p38_section_3lines/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p39_subsection_forms/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p40_smallcaps_titles/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p41_exfigure_refs/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p43_split_starred/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p44_split_plain/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p45_oversized_exercise/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p46_exercise_footnote/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p47_marginfigure_slots/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p48_crop_off/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p49_crop_on/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p50_margin_sweep/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p51_margin_stays/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p52_supplements_url/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p53_review_header/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p54_opener_clearance/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p55_lists_in_exercises/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p56_block_colours/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p57_note_off/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p58_vdots/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p59_exercise_tables/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p60_figure_sides/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p61_graphics_styles/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p62_endmark_places/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p63_box_display_ends/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p64_biography_variants/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p65_annotation_spacing/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p66_bullets_two_columns/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p67_reviewers_units/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p68_tall_displays_stix/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p68_tall_displays_termes/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p69_vietnamese_labels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p70_english_labels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p71_api_calls/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p72_tokens_default/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p73_tokens_changed/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t-all/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t1-fonts/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t1-tokens/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-grid/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-oneside/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-pagestyles/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-frontmatter/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-hierarchy/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-opener/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-stress/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t4-toc/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-boxes/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-counters/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-floats/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-graphics/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-math/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t7-exercises/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t7-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   └── t7-hard-off/
│   │   │   │       └── chars.json
│   │   │   └── xe/
│   │   │       ├── h1_vietnamese/
│   │   │       │   └── chars.json
│   │   │       ├── h10_biography16/
│   │   │       │   └── chars.json
│   │   │       ├── h2_licensed_fallback/
│   │   │       │   └── chars.json
│   │   │       ├── h3_subsection_page_bottom/
│   │   │       │   └── chars.json
│   │   │       ├── h4_remark_math/
│   │   │       │   └── chars.json
│   │   │       ├── h5_split_formula/
│   │   │       │   └── chars.json
│   │   │       ├── h6_exercise_table/
│   │   │       │   └── chars.json
│   │   │       ├── h7_blocktable_verso/
│   │   │       │   └── chars.json
│   │   │       ├── h8_graphpanels/
│   │   │       │   └── chars.json
│   │   │       ├── h9_short_line_display/
│   │   │       │   └── chars.json
│   │   │       ├── p01_subsec_opt/
│   │   │       │   └── chars.json
│   │   │       ├── p02_cref/
│   │   │       │   └── chars.json
│   │   │       ├── p03_defmath/
│   │   │       │   └── chars.json
│   │   │       ├── p04_defaccent/
│   │   │       │   └── chars.json
│   │   │       ├── p05_defviet/
│   │   │       │   └── chars.json
│   │   │       ├── p06_keyleak/
│   │   │       │   └── chars.json
│   │   │       ├── p07_exfigure_num/
│   │   │       │   └── chars.json
│   │   │       ├── p08_exset_flow/
│   │   │       │   └── chars.json
│   │   │       ├── p09_flow_qc/
│   │   │       │   └── chars.json
│   │   │       ├── p10_marginbox_pagebreak/
│   │   │       │   └── chars.json
│   │   │       ├── p11_defpage/
│   │   │       │   └── chars.json
│   │   │       ├── p12_front_long/
│   │   │       │   └── chars.json
│   │   │       ├── p13_focus_short/
│   │   │       │   └── chars.json
│   │   │       ├── p14_review_blocks/
│   │   │       │   └── chars.json
│   │   │       ├── p15_screen/
│   │   │       │   └── chars.json
│   │   │       ├── p16_mc_long/
│   │   │       │   └── chars.json
│   │   │       ├── p17_exdisplay/
│   │   │       │   └── chars.json
│   │   │       ├── p18_solutions_off/
│   │   │       │   └── chars.json
│   │   │       ├── p19_unknown_option/
│   │   │       │   └── chars.json
│   │   │       ├── p20_itemize_ex/
│   │   │       │   └── chars.json
│   │   │       ├── p21_nested_box/
│   │   │       │   └── chars.json
│   │   │       ├── p22_toclinks/
│   │   │       │   └── chars.json
│   │   │       ├── p23_summary_long/
│   │   │       │   └── chars.json
│   │   │       ├── p24_hang_after_exercise/
│   │   │       │   └── chars.json
│   │   │       ├── p25_subsec_anchor/
│   │   │       │   └── chars.json
│   │   │       ├── p26_proof/
│   │   │       │   └── chars.json
│   │   │       ├── p27_solution_parts/
│   │   │       │   └── chars.json
│   │   │       ├── p28_api/
│   │   │       │   └── chars.json
│   │   │       ├── p29_block_flow/
│   │   │       │   └── chars.json
│   │   │       ├── p30_review_midpage/
│   │   │       │   └── chars.json
│   │   │       ├── p31_exset_newpage/
│   │   │       │   └── chars.json
│   │   │       ├── p32_set_near_bottom/
│   │   │       │   └── chars.json
│   │   │       ├── p33_text_after_blocks/
│   │   │       │   └── chars.json
│   │   │       ├── p34_exercise_continuation/
│   │   │       │   └── chars.json
│   │   │       ├── p35_focus_vertical/
│   │   │       │   └── chars.json
│   │   │       ├── p36_focus_two/
│   │   │       │   └── chars.json
│   │   │       ├── p38_section_3lines/
│   │   │       │   └── chars.json
│   │   │       ├── p39_subsection_forms/
│   │   │       │   └── chars.json
│   │   │       ├── p40_smallcaps_titles/
│   │   │       │   └── chars.json
│   │   │       ├── p41_exfigure_refs/
│   │   │       │   └── chars.json
│   │   │       ├── p43_split_starred/
│   │   │       │   └── chars.json
│   │   │       ├── p44_split_plain/
│   │   │       │   └── chars.json
│   │   │       ├── p45_oversized_exercise/
│   │   │       │   └── chars.json
│   │   │       ├── p46_exercise_footnote/
│   │   │       │   └── chars.json
│   │   │       ├── p47_marginfigure_slots/
│   │   │       │   └── chars.json
│   │   │       ├── p48_crop_off/
│   │   │       │   └── chars.json
│   │   │       ├── p49_crop_on/
│   │   │       │   └── chars.json
│   │   │       ├── p50_margin_sweep/
│   │   │       │   └── chars.json
│   │   │       ├── p51_margin_stays/
│   │   │       │   └── chars.json
│   │   │       ├── p52_supplements_url/
│   │   │       │   └── chars.json
│   │   │       ├── p53_review_header/
│   │   │       │   └── chars.json
│   │   │       ├── p54_opener_clearance/
│   │   │       │   └── chars.json
│   │   │       ├── p55_lists_in_exercises/
│   │   │       │   └── chars.json
│   │   │       ├── p56_block_colours/
│   │   │       │   └── chars.json
│   │   │       ├── p57_note_off/
│   │   │       │   └── chars.json
│   │   │       ├── p58_vdots/
│   │   │       │   └── chars.json
│   │   │       ├── p59_exercise_tables/
│   │   │       │   └── chars.json
│   │   │       ├── p60_figure_sides/
│   │   │       │   └── chars.json
│   │   │       ├── p61_graphics_styles/
│   │   │       │   └── chars.json
│   │   │       ├── p62_endmark_places/
│   │   │       │   └── chars.json
│   │   │       ├── p63_box_display_ends/
│   │   │       │   └── chars.json
│   │   │       ├── p64_biography_variants/
│   │   │       │   └── chars.json
│   │   │       ├── p65_annotation_spacing/
│   │   │       │   └── chars.json
│   │   │       ├── p66_bullets_two_columns/
│   │   │       │   └── chars.json
│   │   │       ├── p67_reviewers_units/
│   │   │       │   └── chars.json
│   │   │       ├── p68_tall_displays_stix/
│   │   │       │   └── chars.json
│   │   │       ├── p68_tall_displays_termes/
│   │   │       │   └── chars.json
│   │   │       ├── p69_vietnamese_labels/
│   │   │       │   └── chars.json
│   │   │       ├── p70_english_labels/
│   │   │       │   └── chars.json
│   │   │       ├── p71_api_calls/
│   │   │       │   └── chars.json
│   │   │       ├── p72_tokens_default/
│   │   │       │   └── chars.json
│   │   │       ├── p73_tokens_changed/
│   │   │       │   └── chars.json
│   │   │       ├── t-all/
│   │   │       │   └── chars.json
│   │   │       ├── t1-fonts/
│   │   │       │   └── chars.json
│   │   │       ├── t1-tokens/
│   │   │       │   └── chars.json
│   │   │       ├── t2-grid/
│   │   │       │   └── chars.json
│   │   │       ├── t2-oneside/
│   │   │       │   └── chars.json
│   │   │       ├── t2-pagestyles/
│   │   │       │   └── chars.json
│   │   │       ├── t3-frontmatter/
│   │   │       │   └── chars.json
│   │   │       ├── t3-hierarchy/
│   │   │       │   └── chars.json
│   │   │       ├── t3-opener/
│   │   │       │   └── chars.json
│   │   │       ├── t3-stress/
│   │   │       │   └── chars.json
│   │   │       ├── t4-toc/
│   │   │       │   └── chars.json
│   │   │       ├── t5-boxes/
│   │   │       │   └── chars.json
│   │   │       ├── t5-counters/
│   │   │       │   └── chars.json
│   │   │       ├── t5-hard/
│   │   │       │   └── chars.json
│   │   │       ├── t6-floats/
│   │   │       │   └── chars.json
│   │   │       ├── t6-graphics/
│   │   │       │   └── chars.json
│   │   │       ├── t6-hard/
│   │   │       │   └── chars.json
│   │   │       ├── t6-math/
│   │   │       │   └── chars.json
│   │   │       ├── t7-exercises/
│   │   │       │   └── chars.json
│   │   │       ├── t7-hard/
│   │   │       │   └── chars.json
│   │   │       └── t7-hard-off/
│   │   │           └── chars.json
│   │   ├── five/
│   │   │   ├── lua/
│   │   │   │   ├── h1_vietnamese/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h10_biography16/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h2_licensed_fallback/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h3_subsection_page_bottom/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h4_remark_math/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h5_split_formula/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h6_exercise_table/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h7_blocktable_verso/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h8_graphpanels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h9_short_line_display/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p01_subsec_opt/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p02_cref/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p03_defmath/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p04_defaccent/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p05_defviet/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p06_keyleak/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p07_exfigure_num/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p08_exset_flow/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p09_flow_qc/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p10_marginbox_pagebreak/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p11_defpage/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p12_front_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p13_focus_short/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p14_review_blocks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p15_screen/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p16_mc_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p17_exdisplay/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p18_solutions_off/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p19_unknown_option/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p20_itemize_ex/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p21_nested_box/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p22_toclinks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p23_summary_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p24_hang_after_exercise/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p25_subsec_anchor/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p26_proof/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p27_solution_parts/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p28_api/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p29_block_flow/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p30_review_midpage/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p31_exset_newpage/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p32_set_near_bottom/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p33_text_after_blocks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p34_exercise_continuation/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p35_focus_vertical/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p36_focus_two/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p38_section_3lines/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p39_subsection_forms/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p40_smallcaps_titles/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p41_exfigure_refs/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p43_split_starred/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p44_split_plain/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p45_oversized_exercise/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p46_exercise_footnote/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p47_marginfigure_slots/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p48_crop_off/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p49_crop_on/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p50_margin_sweep/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p51_margin_stays/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p52_supplements_url/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p53_review_header/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p54_opener_clearance/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p55_lists_in_exercises/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p56_block_colours/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p57_note_off/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p58_vdots/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p59_exercise_tables/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p60_figure_sides/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p61_graphics_styles/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p62_endmark_places/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p63_box_display_ends/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p64_biography_variants/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p65_annotation_spacing/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p66_bullets_two_columns/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p67_reviewers_units/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p68_tall_displays_stix/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p68_tall_displays_termes/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p69_vietnamese_labels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p70_english_labels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p71_api_calls/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p72_tokens_default/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p73_tokens_changed/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p74_chapter_lead_text/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p75_table_labels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p76_subfig_bullets/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p77_heading_breaks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t-all/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t1-fonts/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t1-tokens/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-grid/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-oneside/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-pagestyles/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-frontmatter/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-hierarchy/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-opener/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-stress/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t4-toc/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-boxes/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-counters/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-floats/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-graphics/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-math/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t7-exercises/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t7-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   └── t7-hard-off/
│   │   │   │       └── chars.json
│   │   │   └── xe/
│   │   │       ├── h1_vietnamese/
│   │   │       │   └── chars.json
│   │   │       ├── h10_biography16/
│   │   │       │   └── chars.json
│   │   │       ├── h2_licensed_fallback/
│   │   │       │   └── chars.json
│   │   │       ├── h3_subsection_page_bottom/
│   │   │       │   └── chars.json
│   │   │       ├── h4_remark_math/
│   │   │       │   └── chars.json
│   │   │       ├── h5_split_formula/
│   │   │       │   └── chars.json
│   │   │       ├── h6_exercise_table/
│   │   │       │   └── chars.json
│   │   │       ├── h7_blocktable_verso/
│   │   │       │   └── chars.json
│   │   │       ├── h8_graphpanels/
│   │   │       │   └── chars.json
│   │   │       ├── h9_short_line_display/
│   │   │       │   └── chars.json
│   │   │       ├── p01_subsec_opt/
│   │   │       │   └── chars.json
│   │   │       ├── p02_cref/
│   │   │       │   └── chars.json
│   │   │       ├── p03_defmath/
│   │   │       │   └── chars.json
│   │   │       ├── p04_defaccent/
│   │   │       │   └── chars.json
│   │   │       ├── p05_defviet/
│   │   │       │   └── chars.json
│   │   │       ├── p06_keyleak/
│   │   │       │   └── chars.json
│   │   │       ├── p07_exfigure_num/
│   │   │       │   └── chars.json
│   │   │       ├── p08_exset_flow/
│   │   │       │   └── chars.json
│   │   │       ├── p09_flow_qc/
│   │   │       │   └── chars.json
│   │   │       ├── p10_marginbox_pagebreak/
│   │   │       │   └── chars.json
│   │   │       ├── p11_defpage/
│   │   │       │   └── chars.json
│   │   │       ├── p12_front_long/
│   │   │       │   └── chars.json
│   │   │       ├── p13_focus_short/
│   │   │       │   └── chars.json
│   │   │       ├── p14_review_blocks/
│   │   │       │   └── chars.json
│   │   │       ├── p15_screen/
│   │   │       │   └── chars.json
│   │   │       ├── p16_mc_long/
│   │   │       │   └── chars.json
│   │   │       ├── p17_exdisplay/
│   │   │       │   └── chars.json
│   │   │       ├── p18_solutions_off/
│   │   │       │   └── chars.json
│   │   │       ├── p19_unknown_option/
│   │   │       │   └── chars.json
│   │   │       ├── p20_itemize_ex/
│   │   │       │   └── chars.json
│   │   │       ├── p21_nested_box/
│   │   │       │   └── chars.json
│   │   │       ├── p22_toclinks/
│   │   │       │   └── chars.json
│   │   │       ├── p23_summary_long/
│   │   │       │   └── chars.json
│   │   │       ├── p24_hang_after_exercise/
│   │   │       │   └── chars.json
│   │   │       ├── p25_subsec_anchor/
│   │   │       │   └── chars.json
│   │   │       ├── p26_proof/
│   │   │       │   └── chars.json
│   │   │       ├── p27_solution_parts/
│   │   │       │   └── chars.json
│   │   │       ├── p28_api/
│   │   │       │   └── chars.json
│   │   │       ├── p29_block_flow/
│   │   │       │   └── chars.json
│   │   │       ├── p30_review_midpage/
│   │   │       │   └── chars.json
│   │   │       ├── p31_exset_newpage/
│   │   │       │   └── chars.json
│   │   │       ├── p32_set_near_bottom/
│   │   │       │   └── chars.json
│   │   │       ├── p33_text_after_blocks/
│   │   │       │   └── chars.json
│   │   │       ├── p34_exercise_continuation/
│   │   │       │   └── chars.json
│   │   │       ├── p35_focus_vertical/
│   │   │       │   └── chars.json
│   │   │       ├── p36_focus_two/
│   │   │       │   └── chars.json
│   │   │       ├── p38_section_3lines/
│   │   │       │   └── chars.json
│   │   │       ├── p39_subsection_forms/
│   │   │       │   └── chars.json
│   │   │       ├── p40_smallcaps_titles/
│   │   │       │   └── chars.json
│   │   │       ├── p41_exfigure_refs/
│   │   │       │   └── chars.json
│   │   │       ├── p43_split_starred/
│   │   │       │   └── chars.json
│   │   │       ├── p44_split_plain/
│   │   │       │   └── chars.json
│   │   │       ├── p45_oversized_exercise/
│   │   │       │   └── chars.json
│   │   │       ├── p46_exercise_footnote/
│   │   │       │   └── chars.json
│   │   │       ├── p47_marginfigure_slots/
│   │   │       │   └── chars.json
│   │   │       ├── p48_crop_off/
│   │   │       │   └── chars.json
│   │   │       ├── p49_crop_on/
│   │   │       │   └── chars.json
│   │   │       ├── p50_margin_sweep/
│   │   │       │   └── chars.json
│   │   │       ├── p51_margin_stays/
│   │   │       │   └── chars.json
│   │   │       ├── p52_supplements_url/
│   │   │       │   └── chars.json
│   │   │       ├── p53_review_header/
│   │   │       │   └── chars.json
│   │   │       ├── p54_opener_clearance/
│   │   │       │   └── chars.json
│   │   │       ├── p55_lists_in_exercises/
│   │   │       │   └── chars.json
│   │   │       ├── p56_block_colours/
│   │   │       │   └── chars.json
│   │   │       ├── p57_note_off/
│   │   │       │   └── chars.json
│   │   │       ├── p58_vdots/
│   │   │       │   └── chars.json
│   │   │       ├── p59_exercise_tables/
│   │   │       │   └── chars.json
│   │   │       ├── p60_figure_sides/
│   │   │       │   └── chars.json
│   │   │       ├── p61_graphics_styles/
│   │   │       │   └── chars.json
│   │   │       ├── p62_endmark_places/
│   │   │       │   └── chars.json
│   │   │       ├── p63_box_display_ends/
│   │   │       │   └── chars.json
│   │   │       ├── p64_biography_variants/
│   │   │       │   └── chars.json
│   │   │       ├── p65_annotation_spacing/
│   │   │       │   └── chars.json
│   │   │       ├── p66_bullets_two_columns/
│   │   │       │   └── chars.json
│   │   │       ├── p67_reviewers_units/
│   │   │       │   └── chars.json
│   │   │       ├── p68_tall_displays_stix/
│   │   │       │   └── chars.json
│   │   │       ├── p68_tall_displays_termes/
│   │   │       │   └── chars.json
│   │   │       ├── p69_vietnamese_labels/
│   │   │       │   └── chars.json
│   │   │       ├── p70_english_labels/
│   │   │       │   └── chars.json
│   │   │       ├── p71_api_calls/
│   │   │       │   └── chars.json
│   │   │       ├── p72_tokens_default/
│   │   │       │   └── chars.json
│   │   │       ├── p73_tokens_changed/
│   │   │       │   └── chars.json
│   │   │       ├── p74_chapter_lead_text/
│   │   │       │   └── chars.json
│   │   │       ├── p75_table_labels/
│   │   │       │   └── chars.json
│   │   │       ├── p76_subfig_bullets/
│   │   │       │   └── chars.json
│   │   │       ├── p77_heading_breaks/
│   │   │       │   └── chars.json
│   │   │       ├── t-all/
│   │   │       │   └── chars.json
│   │   │       ├── t1-fonts/
│   │   │       │   └── chars.json
│   │   │       ├── t1-tokens/
│   │   │       │   └── chars.json
│   │   │       ├── t2-grid/
│   │   │       │   └── chars.json
│   │   │       ├── t2-oneside/
│   │   │       │   └── chars.json
│   │   │       ├── t2-pagestyles/
│   │   │       │   └── chars.json
│   │   │       ├── t3-frontmatter/
│   │   │       │   └── chars.json
│   │   │       ├── t3-hierarchy/
│   │   │       │   └── chars.json
│   │   │       ├── t3-opener/
│   │   │       │   └── chars.json
│   │   │       ├── t3-stress/
│   │   │       │   └── chars.json
│   │   │       ├── t4-toc/
│   │   │       │   └── chars.json
│   │   │       ├── t5-boxes/
│   │   │       │   └── chars.json
│   │   │       ├── t5-counters/
│   │   │       │   └── chars.json
│   │   │       ├── t5-hard/
│   │   │       │   └── chars.json
│   │   │       ├── t6-floats/
│   │   │       │   └── chars.json
│   │   │       ├── t6-graphics/
│   │   │       │   └── chars.json
│   │   │       ├── t6-hard/
│   │   │       │   └── chars.json
│   │   │       ├── t6-math/
│   │   │       │   └── chars.json
│   │   │       ├── t7-exercises/
│   │   │       │   └── chars.json
│   │   │       ├── t7-hard/
│   │   │       │   └── chars.json
│   │   │       └── t7-hard-off/
│   │   │           └── chars.json
│   │   ├── lead1/
│   │   │   ├── lua/
│   │   │   │   ├── h1_vietnamese/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h10_biography16/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h2_licensed_fallback/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h3_subsection_page_bottom/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h4_remark_math/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h5_split_formula/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h6_exercise_table/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h7_blocktable_verso/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h8_graphpanels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── h9_short_line_display/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p01_subsec_opt/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p02_cref/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p03_defmath/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p04_defaccent/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p05_defviet/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p06_keyleak/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p07_exfigure_num/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p08_exset_flow/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p09_flow_qc/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p10_marginbox_pagebreak/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p11_defpage/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p12_front_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p13_focus_short/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p14_review_blocks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p15_screen/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p16_mc_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p17_exdisplay/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p18_solutions_off/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p19_unknown_option/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p20_itemize_ex/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p21_nested_box/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p22_toclinks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p23_summary_long/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p24_hang_after_exercise/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p25_subsec_anchor/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p26_proof/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p27_solution_parts/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p28_api/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p29_block_flow/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p30_review_midpage/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p31_exset_newpage/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p32_set_near_bottom/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p33_text_after_blocks/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p34_exercise_continuation/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p35_focus_vertical/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p36_focus_two/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p38_section_3lines/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p39_subsection_forms/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p40_smallcaps_titles/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p41_exfigure_refs/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p43_split_starred/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p44_split_plain/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p45_oversized_exercise/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p46_exercise_footnote/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p47_marginfigure_slots/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p48_crop_off/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p49_crop_on/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p50_margin_sweep/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p51_margin_stays/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p52_supplements_url/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p53_review_header/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p54_opener_clearance/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p55_lists_in_exercises/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p56_block_colours/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p57_note_off/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p58_vdots/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p59_exercise_tables/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p60_figure_sides/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p61_graphics_styles/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p62_endmark_places/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p63_box_display_ends/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p64_biography_variants/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p65_annotation_spacing/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p66_bullets_two_columns/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p67_reviewers_units/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p68_tall_displays_stix/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p68_tall_displays_termes/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p69_vietnamese_labels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p70_english_labels/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p71_api_calls/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p72_tokens_default/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p73_tokens_changed/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── p74_chapter_lead_text/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t-all/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t1-fonts/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t1-tokens/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-grid/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-oneside/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t2-pagestyles/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-frontmatter/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-hierarchy/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-opener/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t3-stress/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t4-toc/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-boxes/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-counters/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t5-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-floats/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-graphics/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t6-math/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t7-exercises/
│   │   │   │   │   └── chars.json
│   │   │   │   ├── t7-hard/
│   │   │   │   │   └── chars.json
│   │   │   │   └── t7-hard-off/
│   │   │   │       └── chars.json
│   │   │   └── xe/
│   │   │       ├── h1_vietnamese/
│   │   │       │   └── chars.json
│   │   │       ├── h10_biography16/
│   │   │       │   └── chars.json
│   │   │       ├── h2_licensed_fallback/
│   │   │       │   └── chars.json
│   │   │       ├── h3_subsection_page_bottom/
│   │   │       │   └── chars.json
│   │   │       ├── h4_remark_math/
│   │   │       │   └── chars.json
│   │   │       ├── h5_split_formula/
│   │   │       │   └── chars.json
│   │   │       ├── h6_exercise_table/
│   │   │       │   └── chars.json
│   │   │       ├── h7_blocktable_verso/
│   │   │       │   └── chars.json
│   │   │       ├── h8_graphpanels/
│   │   │       │   └── chars.json
│   │   │       ├── h9_short_line_display/
│   │   │       │   └── chars.json
│   │   │       ├── p01_subsec_opt/
│   │   │       │   └── chars.json
│   │   │       ├── p02_cref/
│   │   │       │   └── chars.json
│   │   │       ├── p03_defmath/
│   │   │       │   └── chars.json
│   │   │       ├── p04_defaccent/
│   │   │       │   └── chars.json
│   │   │       ├── p05_defviet/
│   │   │       │   └── chars.json
│   │   │       ├── p06_keyleak/
│   │   │       │   └── chars.json
│   │   │       ├── p07_exfigure_num/
│   │   │       │   └── chars.json
│   │   │       ├── p08_exset_flow/
│   │   │       │   └── chars.json
│   │   │       ├── p09_flow_qc/
│   │   │       │   └── chars.json
│   │   │       ├── p10_marginbox_pagebreak/
│   │   │       │   └── chars.json
│   │   │       ├── p11_defpage/
│   │   │       │   └── chars.json
│   │   │       ├── p12_front_long/
│   │   │       │   └── chars.json
│   │   │       ├── p13_focus_short/
│   │   │       │   └── chars.json
│   │   │       ├── p14_review_blocks/
│   │   │       │   └── chars.json
│   │   │       ├── p15_screen/
│   │   │       │   └── chars.json
│   │   │       ├── p16_mc_long/
│   │   │       │   └── chars.json
│   │   │       ├── p17_exdisplay/
│   │   │       │   └── chars.json
│   │   │       ├── p18_solutions_off/
│   │   │       │   └── chars.json
│   │   │       ├── p19_unknown_option/
│   │   │       │   └── chars.json
│   │   │       ├── p20_itemize_ex/
│   │   │       │   └── chars.json
│   │   │       ├── p21_nested_box/
│   │   │       │   └── chars.json
│   │   │       ├── p22_toclinks/
│   │   │       │   └── chars.json
│   │   │       ├── p23_summary_long/
│   │   │       │   └── chars.json
│   │   │       ├── p24_hang_after_exercise/
│   │   │       │   └── chars.json
│   │   │       ├── p25_subsec_anchor/
│   │   │       │   └── chars.json
│   │   │       ├── p26_proof/
│   │   │       │   └── chars.json
│   │   │       ├── p27_solution_parts/
│   │   │       │   └── chars.json
│   │   │       ├── p28_api/
│   │   │       │   └── chars.json
│   │   │       ├── p29_block_flow/
│   │   │       │   └── chars.json
│   │   │       ├── p30_review_midpage/
│   │   │       │   └── chars.json
│   │   │       ├── p31_exset_newpage/
│   │   │       │   └── chars.json
│   │   │       ├── p32_set_near_bottom/
│   │   │       │   └── chars.json
│   │   │       ├── p33_text_after_blocks/
│   │   │       │   └── chars.json
│   │   │       ├── p34_exercise_continuation/
│   │   │       │   └── chars.json
│   │   │       ├── p35_focus_vertical/
│   │   │       │   └── chars.json
│   │   │       ├── p36_focus_two/
│   │   │       │   └── chars.json
│   │   │       ├── p38_section_3lines/
│   │   │       │   └── chars.json
│   │   │       ├── p39_subsection_forms/
│   │   │       │   └── chars.json
│   │   │       ├── p40_smallcaps_titles/
│   │   │       │   └── chars.json
│   │   │       ├── p41_exfigure_refs/
│   │   │       │   └── chars.json
│   │   │       ├── p43_split_starred/
│   │   │       │   └── chars.json
│   │   │       ├── p44_split_plain/
│   │   │       │   └── chars.json
│   │   │       ├── p45_oversized_exercise/
│   │   │       │   └── chars.json
│   │   │       ├── p46_exercise_footnote/
│   │   │       │   └── chars.json
│   │   │       ├── p47_marginfigure_slots/
│   │   │       │   └── chars.json
│   │   │       ├── p48_crop_off/
│   │   │       │   └── chars.json
│   │   │       ├── p49_crop_on/
│   │   │       │   └── chars.json
│   │   │       ├── p50_margin_sweep/
│   │   │       │   └── chars.json
│   │   │       ├── p51_margin_stays/
│   │   │       │   └── chars.json
│   │   │       ├── p52_supplements_url/
│   │   │       │   └── chars.json
│   │   │       ├── p53_review_header/
│   │   │       │   └── chars.json
│   │   │       ├── p54_opener_clearance/
│   │   │       │   └── chars.json
│   │   │       ├── p55_lists_in_exercises/
│   │   │       │   └── chars.json
│   │   │       ├── p56_block_colours/
│   │   │       │   └── chars.json
│   │   │       ├── p57_note_off/
│   │   │       │   └── chars.json
│   │   │       ├── p58_vdots/
│   │   │       │   └── chars.json
│   │   │       ├── p59_exercise_tables/
│   │   │       │   └── chars.json
│   │   │       ├── p60_figure_sides/
│   │   │       │   └── chars.json
│   │   │       ├── p61_graphics_styles/
│   │   │       │   └── chars.json
│   │   │       ├── p62_endmark_places/
│   │   │       │   └── chars.json
│   │   │       ├── p63_box_display_ends/
│   │   │       │   └── chars.json
│   │   │       ├── p64_biography_variants/
│   │   │       │   └── chars.json
│   │   │       ├── p65_annotation_spacing/
│   │   │       │   └── chars.json
│   │   │       ├── p66_bullets_two_columns/
│   │   │       │   └── chars.json
│   │   │       ├── p67_reviewers_units/
│   │   │       │   └── chars.json
│   │   │       ├── p68_tall_displays_stix/
│   │   │       │   └── chars.json
│   │   │       ├── p68_tall_displays_termes/
│   │   │       │   └── chars.json
│   │   │       ├── p69_vietnamese_labels/
│   │   │       │   └── chars.json
│   │   │       ├── p70_english_labels/
│   │   │       │   └── chars.json
│   │   │       ├── p71_api_calls/
│   │   │       │   └── chars.json
│   │   │       ├── p72_tokens_default/
│   │   │       │   └── chars.json
│   │   │       ├── p73_tokens_changed/
│   │   │       │   └── chars.json
│   │   │       ├── p74_chapter_lead_text/
│   │   │       │   └── chars.json
│   │   │       ├── t-all/
│   │   │       │   └── chars.json
│   │   │       ├── t1-fonts/
│   │   │       │   └── chars.json
│   │   │       ├── t1-tokens/
│   │   │       │   └── chars.json
│   │   │       ├── t2-grid/
│   │   │       │   └── chars.json
│   │   │       ├── t2-oneside/
│   │   │       │   └── chars.json
│   │   │       ├── t2-pagestyles/
│   │   │       │   └── chars.json
│   │   │       ├── t3-frontmatter/
│   │   │       │   └── chars.json
│   │   │       ├── t3-hierarchy/
│   │   │       │   └── chars.json
│   │   │       ├── t3-opener/
│   │   │       │   └── chars.json
│   │   │       ├── t3-stress/
│   │   │       │   └── chars.json
│   │   │       ├── t4-toc/
│   │   │       │   └── chars.json
│   │   │       ├── t5-boxes/
│   │   │       │   └── chars.json
│   │   │       ├── t5-counters/
│   │   │       │   └── chars.json
│   │   │       ├── t5-hard/
│   │   │       │   └── chars.json
│   │   │       ├── t6-floats/
│   │   │       │   └── chars.json
│   │   │       ├── t6-graphics/
│   │   │       │   └── chars.json
│   │   │       ├── t6-hard/
│   │   │       │   └── chars.json
│   │   │       ├── t6-math/
│   │   │       │   └── chars.json
│   │   │       ├── t7-exercises/
│   │   │       │   └── chars.json
│   │   │       ├── t7-hard/
│   │   │       │   └── chars.json
│   │   │       └── t7-hard-off/
│   │   │           └── chars.json
│   │   └── lead2/
│   │       ├── lua/
│   │       │   ├── h1_vietnamese/
│   │       │   │   └── chars.json
│   │       │   ├── h10_biography16/
│   │       │   │   └── chars.json
│   │       │   ├── h2_licensed_fallback/
│   │       │   │   └── chars.json
│   │       │   ├── h3_subsection_page_bottom/
│   │       │   │   └── chars.json
│   │       │   ├── h4_remark_math/
│   │       │   │   └── chars.json
│   │       │   ├── h5_split_formula/
│   │       │   │   └── chars.json
│   │       │   ├── h6_exercise_table/
│   │       │   │   └── chars.json
│   │       │   ├── h7_blocktable_verso/
│   │       │   │   └── chars.json
│   │       │   ├── h8_graphpanels/
│   │       │   │   └── chars.json
│   │       │   ├── h9_short_line_display/
│   │       │   │   └── chars.json
│   │       │   ├── p01_subsec_opt/
│   │       │   │   └── chars.json
│   │       │   ├── p02_cref/
│   │       │   │   └── chars.json
│   │       │   ├── p03_defmath/
│   │       │   │   └── chars.json
│   │       │   ├── p04_defaccent/
│   │       │   │   └── chars.json
│   │       │   ├── p05_defviet/
│   │       │   │   └── chars.json
│   │       │   ├── p06_keyleak/
│   │       │   │   └── chars.json
│   │       │   ├── p07_exfigure_num/
│   │       │   │   └── chars.json
│   │       │   ├── p08_exset_flow/
│   │       │   │   └── chars.json
│   │       │   ├── p09_flow_qc/
│   │       │   │   └── chars.json
│   │       │   ├── p10_marginbox_pagebreak/
│   │       │   │   └── chars.json
│   │       │   ├── p11_defpage/
│   │       │   │   └── chars.json
│   │       │   ├── p12_front_long/
│   │       │   │   └── chars.json
│   │       │   ├── p13_focus_short/
│   │       │   │   └── chars.json
│   │       │   ├── p14_review_blocks/
│   │       │   │   └── chars.json
│   │       │   ├── p15_screen/
│   │       │   │   └── chars.json
│   │       │   ├── p16_mc_long/
│   │       │   │   └── chars.json
│   │       │   ├── p17_exdisplay/
│   │       │   │   └── chars.json
│   │       │   ├── p18_solutions_off/
│   │       │   │   └── chars.json
│   │       │   ├── p19_unknown_option/
│   │       │   │   └── chars.json
│   │       │   ├── p20_itemize_ex/
│   │       │   │   └── chars.json
│   │       │   ├── p21_nested_box/
│   │       │   │   └── chars.json
│   │       │   ├── p22_toclinks/
│   │       │   │   └── chars.json
│   │       │   ├── p23_summary_long/
│   │       │   │   └── chars.json
│   │       │   ├── p24_hang_after_exercise/
│   │       │   │   └── chars.json
│   │       │   ├── p25_subsec_anchor/
│   │       │   │   └── chars.json
│   │       │   ├── p26_proof/
│   │       │   │   └── chars.json
│   │       │   ├── p27_solution_parts/
│   │       │   │   └── chars.json
│   │       │   ├── p28_api/
│   │       │   │   └── chars.json
│   │       │   ├── p29_block_flow/
│   │       │   │   └── chars.json
│   │       │   ├── p30_review_midpage/
│   │       │   │   └── chars.json
│   │       │   ├── p31_exset_newpage/
│   │       │   │   └── chars.json
│   │       │   ├── p32_set_near_bottom/
│   │       │   │   └── chars.json
│   │       │   ├── p33_text_after_blocks/
│   │       │   │   └── chars.json
│   │       │   ├── p34_exercise_continuation/
│   │       │   │   └── chars.json
│   │       │   ├── p35_focus_vertical/
│   │       │   │   └── chars.json
│   │       │   ├── p36_focus_two/
│   │       │   │   └── chars.json
│   │       │   ├── p38_section_3lines/
│   │       │   │   └── chars.json
│   │       │   ├── p39_subsection_forms/
│   │       │   │   └── chars.json
│   │       │   ├── p40_smallcaps_titles/
│   │       │   │   └── chars.json
│   │       │   ├── p41_exfigure_refs/
│   │       │   │   └── chars.json
│   │       │   ├── p43_split_starred/
│   │       │   │   └── chars.json
│   │       │   ├── p44_split_plain/
│   │       │   │   └── chars.json
│   │       │   ├── p45_oversized_exercise/
│   │       │   │   └── chars.json
│   │       │   ├── p46_exercise_footnote/
│   │       │   │   └── chars.json
│   │       │   ├── p47_marginfigure_slots/
│   │       │   │   └── chars.json
│   │       │   ├── p48_crop_off/
│   │       │   │   └── chars.json
│   │       │   ├── p49_crop_on/
│   │       │   │   └── chars.json
│   │       │   ├── p50_margin_sweep/
│   │       │   │   └── chars.json
│   │       │   ├── p51_margin_stays/
│   │       │   │   └── chars.json
│   │       │   ├── p52_supplements_url/
│   │       │   │   └── chars.json
│   │       │   ├── p53_review_header/
│   │       │   │   └── chars.json
│   │       │   ├── p54_opener_clearance/
│   │       │   │   └── chars.json
│   │       │   ├── p55_lists_in_exercises/
│   │       │   │   └── chars.json
│   │       │   ├── p56_block_colours/
│   │       │   │   └── chars.json
│   │       │   ├── p57_note_off/
│   │       │   │   └── chars.json
│   │       │   ├── p58_vdots/
│   │       │   │   └── chars.json
│   │       │   ├── p59_exercise_tables/
│   │       │   │   └── chars.json
│   │       │   ├── p60_figure_sides/
│   │       │   │   └── chars.json
│   │       │   ├── p61_graphics_styles/
│   │       │   │   └── chars.json
│   │       │   ├── p62_endmark_places/
│   │       │   │   └── chars.json
│   │       │   ├── p63_box_display_ends/
│   │       │   │   └── chars.json
│   │       │   ├── p64_biography_variants/
│   │       │   │   └── chars.json
│   │       │   ├── p65_annotation_spacing/
│   │       │   │   └── chars.json
│   │       │   ├── p66_bullets_two_columns/
│   │       │   │   └── chars.json
│   │       │   ├── p67_reviewers_units/
│   │       │   │   └── chars.json
│   │       │   ├── p68_tall_displays_stix/
│   │       │   │   └── chars.json
│   │       │   ├── p68_tall_displays_termes/
│   │       │   │   └── chars.json
│   │       │   ├── p69_vietnamese_labels/
│   │       │   │   └── chars.json
│   │       │   ├── p70_english_labels/
│   │       │   │   └── chars.json
│   │       │   ├── p71_api_calls/
│   │       │   │   └── chars.json
│   │       │   ├── p72_tokens_default/
│   │       │   │   └── chars.json
│   │       │   ├── p73_tokens_changed/
│   │       │   │   └── chars.json
│   │       │   ├── p74_chapter_lead_text/
│   │       │   │   └── chars.json
│   │       │   ├── t-all/
│   │       │   │   └── chars.json
│   │       │   ├── t1-fonts/
│   │       │   │   └── chars.json
│   │       │   ├── t1-tokens/
│   │       │   │   └── chars.json
│   │       │   ├── t2-grid/
│   │       │   │   └── chars.json
│   │       │   ├── t2-oneside/
│   │       │   │   └── chars.json
│   │       │   ├── t2-pagestyles/
│   │       │   │   └── chars.json
│   │       │   ├── t3-frontmatter/
│   │       │   │   └── chars.json
│   │       │   ├── t3-hierarchy/
│   │       │   │   └── chars.json
│   │       │   ├── t3-opener/
│   │       │   │   └── chars.json
│   │       │   ├── t3-stress/
│   │       │   │   └── chars.json
│   │       │   ├── t4-toc/
│   │       │   │   └── chars.json
│   │       │   ├── t5-boxes/
│   │       │   │   └── chars.json
│   │       │   ├── t5-counters/
│   │       │   │   └── chars.json
│   │       │   ├── t5-hard/
│   │       │   │   └── chars.json
│   │       │   ├── t6-floats/
│   │       │   │   └── chars.json
│   │       │   ├── t6-graphics/
│   │       │   │   └── chars.json
│   │       │   ├── t6-hard/
│   │       │   │   └── chars.json
│   │       │   ├── t6-math/
│   │       │   │   └── chars.json
│   │       │   ├── t7-exercises/
│   │       │   │   └── chars.json
│   │       │   ├── t7-hard/
│   │       │   │   └── chars.json
│   │       │   └── t7-hard-off/
│   │       │       └── chars.json
│   │       └── xe/
│   │           ├── h1_vietnamese/
│   │           │   └── chars.json
│   │           ├── h10_biography16/
│   │           │   └── chars.json
│   │           ├── h2_licensed_fallback/
│   │           │   └── chars.json
│   │           ├── h3_subsection_page_bottom/
│   │           │   └── chars.json
│   │           ├── h4_remark_math/
│   │           │   └── chars.json
│   │           ├── h5_split_formula/
│   │           │   └── chars.json
│   │           ├── h6_exercise_table/
│   │           │   └── chars.json
│   │           ├── h7_blocktable_verso/
│   │           │   └── chars.json
│   │           ├── h8_graphpanels/
│   │           │   └── chars.json
│   │           ├── h9_short_line_display/
│   │           │   └── chars.json
│   │           ├── p01_subsec_opt/
│   │           │   └── chars.json
│   │           ├── p02_cref/
│   │           │   └── chars.json
│   │           ├── p03_defmath/
│   │           │   └── chars.json
│   │           ├── p04_defaccent/
│   │           │   └── chars.json
│   │           ├── p05_defviet/
│   │           │   └── chars.json
│   │           ├── p06_keyleak/
│   │           │   └── chars.json
│   │           ├── p07_exfigure_num/
│   │           │   └── chars.json
│   │           ├── p08_exset_flow/
│   │           │   └── chars.json
│   │           ├── p09_flow_qc/
│   │           │   └── chars.json
│   │           ├── p10_marginbox_pagebreak/
│   │           │   └── chars.json
│   │           ├── p11_defpage/
│   │           │   └── chars.json
│   │           ├── p12_front_long/
│   │           │   └── chars.json
│   │           ├── p13_focus_short/
│   │           │   └── chars.json
│   │           ├── p14_review_blocks/
│   │           │   └── chars.json
│   │           ├── p15_screen/
│   │           │   └── chars.json
│   │           ├── p16_mc_long/
│   │           │   └── chars.json
│   │           ├── p17_exdisplay/
│   │           │   └── chars.json
│   │           ├── p18_solutions_off/
│   │           │   └── chars.json
│   │           ├── p19_unknown_option/
│   │           │   └── chars.json
│   │           ├── p20_itemize_ex/
│   │           │   └── chars.json
│   │           ├── p21_nested_box/
│   │           │   └── chars.json
│   │           ├── p22_toclinks/
│   │           │   └── chars.json
│   │           ├── p23_summary_long/
│   │           │   └── chars.json
│   │           ├── p24_hang_after_exercise/
│   │           │   └── chars.json
│   │           ├── p25_subsec_anchor/
│   │           │   └── chars.json
│   │           ├── p26_proof/
│   │           │   └── chars.json
│   │           ├── p27_solution_parts/
│   │           │   └── chars.json
│   │           ├── p28_api/
│   │           │   └── chars.json
│   │           ├── p29_block_flow/
│   │           │   └── chars.json
│   │           ├── p30_review_midpage/
│   │           │   └── chars.json
│   │           ├── p31_exset_newpage/
│   │           │   └── chars.json
│   │           ├── p32_set_near_bottom/
│   │           │   └── chars.json
│   │           ├── p33_text_after_blocks/
│   │           │   └── chars.json
│   │           ├── p34_exercise_continuation/
│   │           │   └── chars.json
│   │           ├── p35_focus_vertical/
│   │           │   └── chars.json
│   │           ├── p36_focus_two/
│   │           │   └── chars.json
│   │           ├── p38_section_3lines/
│   │           │   └── chars.json
│   │           ├── p39_subsection_forms/
│   │           │   └── chars.json
│   │           ├── p40_smallcaps_titles/
│   │           │   └── chars.json
│   │           ├── p41_exfigure_refs/
│   │           │   └── chars.json
│   │           ├── p43_split_starred/
│   │           │   └── chars.json
│   │           ├── p44_split_plain/
│   │           │   └── chars.json
│   │           ├── p45_oversized_exercise/
│   │           │   └── chars.json
│   │           ├── p46_exercise_footnote/
│   │           │   └── chars.json
│   │           ├── p47_marginfigure_slots/
│   │           │   └── chars.json
│   │           ├── p48_crop_off/
│   │           │   └── chars.json
│   │           ├── p49_crop_on/
│   │           │   └── chars.json
│   │           ├── p50_margin_sweep/
│   │           │   └── chars.json
│   │           ├── p51_margin_stays/
│   │           │   └── chars.json
│   │           ├── p52_supplements_url/
│   │           │   └── chars.json
│   │           ├── p53_review_header/
│   │           │   └── chars.json
│   │           ├── p54_opener_clearance/
│   │           │   └── chars.json
│   │           ├── p55_lists_in_exercises/
│   │           │   └── chars.json
│   │           ├── p56_block_colours/
│   │           │   └── chars.json
│   │           ├── p57_note_off/
│   │           │   └── chars.json
│   │           ├── p58_vdots/
│   │           │   └── chars.json
│   │           ├── p59_exercise_tables/
│   │           │   └── chars.json
│   │           ├── p60_figure_sides/
│   │           │   └── chars.json
│   │           ├── p61_graphics_styles/
│   │           │   └── chars.json
│   │           ├── p62_endmark_places/
│   │           │   └── chars.json
│   │           ├── p63_box_display_ends/
│   │           │   └── chars.json
│   │           ├── p64_biography_variants/
│   │           │   └── chars.json
│   │           ├── p65_annotation_spacing/
│   │           │   └── chars.json
│   │           ├── p66_bullets_two_columns/
│   │           │   └── chars.json
│   │           ├── p67_reviewers_units/
│   │           │   └── chars.json
│   │           ├── p68_tall_displays_stix/
│   │           │   └── chars.json
│   │           ├── p68_tall_displays_termes/
│   │           │   └── chars.json
│   │           ├── p69_vietnamese_labels/
│   │           │   └── chars.json
│   │           ├── p70_english_labels/
│   │           │   └── chars.json
│   │           ├── p71_api_calls/
│   │           │   └── chars.json
│   │           ├── p72_tokens_default/
│   │           │   └── chars.json
│   │           ├── p73_tokens_changed/
│   │           │   └── chars.json
│   │           ├── p74_chapter_lead_text/
│   │           │   └── chars.json
│   │           ├── t-all/
│   │           │   └── chars.json
│   │           ├── t1-fonts/
│   │           │   └── chars.json
│   │           ├── t1-tokens/
│   │           │   └── chars.json
│   │           ├── t2-grid/
│   │           │   └── chars.json
│   │           ├── t2-oneside/
│   │           │   └── chars.json
│   │           ├── t2-pagestyles/
│   │           │   └── chars.json
│   │           ├── t3-frontmatter/
│   │           │   └── chars.json
│   │           ├── t3-hierarchy/
│   │           │   └── chars.json
│   │           ├── t3-opener/
│   │           │   └── chars.json
│   │           ├── t3-stress/
│   │           │   └── chars.json
│   │           ├── t4-toc/
│   │           │   └── chars.json
│   │           ├── t5-boxes/
│   │           │   └── chars.json
│   │           ├── t5-counters/
│   │           │   └── chars.json
│   │           ├── t5-hard/
│   │           │   └── chars.json
│   │           ├── t6-floats/
│   │           │   └── chars.json
│   │           ├── t6-graphics/
│   │           │   └── chars.json
│   │           ├── t6-hard/
│   │           │   └── chars.json
│   │           ├── t6-math/
│   │           │   └── chars.json
│   │           ├── t7-exercises/
│   │           │   └── chars.json
│   │           ├── t7-hard/
│   │           │   └── chars.json
│   │           └── t7-hard-off/
│   │               └── chars.json
│   ├── baseline/
│   │   ├── t-all.pdf
│   │   ├── t2-pagestyles.pdf
│   │   ├── t3-hierarchy.pdf
│   │   ├── t4-toc.pdf
│   │   ├── t5-boxes.pdf
│   │   ├── t5-counters.pdf
│   │   ├── t5-hard.pdf
│   │   ├── t6-floats.pdf
│   │   ├── t6-graphics.pdf
│   │   ├── t6-hard.pdf
│   │   ├── t6-math.pdf
│   │   ├── t7-exercises.pdf
│   │   ├── t7-hard-off.pdf
│   │   └── t7-hard.pdf
│   ├── hardcases/
│   │   ├── h1_vietnamese.tex
│   │   ├── h10_biography16.tex
│   │   ├── h2_licensed_fallback.tex
│   │   ├── h3_subsection_page_bottom.tex
│   │   ├── h4_remark_math.tex
│   │   ├── h5_split_formula.tex
│   │   ├── h6_exercise_table.tex
│   │   ├── h7_blocktable_verso.tex
│   │   ├── h8_graphpanels.tex
│   │   └── h9_short_line_display.tex
│   ├── probes/
│   │   ├── p01_subsec_opt.tex
│   │   ├── p02_cref.tex
│   │   ├── p03_defmath.tex
│   │   ├── p04_defaccent.tex
│   │   ├── p05_defviet.tex
│   │   ├── p06_keyleak.tex
│   │   ├── p07_exfigure_num.tex
│   │   ├── p08_exset_flow.tex
│   │   ├── p09_flow_qc.tex
│   │   ├── p10_marginbox_pagebreak.tex
│   │   ├── p11_defpage.tex
│   │   ├── p12_front_long.tex
│   │   ├── p13_focus_short.tex
│   │   ├── p14_review_blocks.tex
│   │   ├── p15_screen.tex
│   │   ├── p16_mc_long.tex
│   │   ├── p17_exdisplay.tex
│   │   ├── p18_solutions_off.tex
│   │   ├── p19_unknown_option.tex
│   │   ├── p20_itemize_ex.tex
│   │   ├── p21_nested_box.tex
│   │   ├── p22_toclinks.tex
│   │   ├── p23_summary_long.tex
│   │   ├── p24_hang_after_exercise.tex
│   │   ├── p25_subsec_anchor.tex
│   │   ├── p26_proof.tex
│   │   ├── p27_solution_parts.tex
│   │   ├── p28_api.tex
│   │   ├── p29_block_flow.tex
│   │   ├── p30_review_midpage.tex
│   │   ├── p31_exset_newpage.tex
│   │   ├── p32_set_near_bottom.tex
│   │   ├── p33_text_after_blocks.tex
│   │   ├── p34_exercise_continuation.tex
│   │   ├── p35_focus_vertical.tex
│   │   ├── p36_focus_two.tex
│   │   ├── p37_focus_outside.tex
│   │   ├── p38_section_3lines.tex
│   │   ├── p39_subsection_forms.tex
│   │   ├── p40_smallcaps_titles.tex
│   │   ├── p41_exfigure_refs.tex
│   │   ├── p42_exfigure_early.tex
│   │   ├── p43_split_starred.tex
│   │   ├── p44_split_plain.tex
│   │   ├── p45_oversized_exercise.tex
│   │   ├── p46_exercise_footnote.tex
│   │   ├── p47_marginfigure_slots.tex
│   │   ├── p48_crop_off.tex
│   │   ├── p49_crop_on.tex
│   │   ├── p50_margin_sweep.tex
│   │   ├── p51_margin_stays.tex
│   │   ├── p52_supplements_url.tex
│   │   ├── p53_review_header.tex
│   │   ├── p54_opener_clearance.tex
│   │   ├── p55_lists_in_exercises.tex
│   │   ├── p56_block_colours.tex
│   │   ├── p57_note_off.tex
│   │   ├── p58_vdots.tex
│   │   ├── p59_exercise_tables.tex
│   │   ├── p60_figure_sides.tex
│   │   ├── p61_graphics_styles.tex
│   │   ├── p62_endmark_places.tex
│   │   ├── p63_box_display_ends.tex
│   │   ├── p64_biography_variants.tex
│   │   ├── p65_annotation_spacing.tex
│   │   ├── p66_bullets_two_columns.tex
│   │   ├── p67_reviewers_units.tex
│   │   ├── p68_tall_displays_stix.tex
│   │   ├── p68_tall_displays_termes.tex
│   │   ├── p69_vietnamese_labels.tex
│   │   ├── p70_english_labels.tex
│   │   ├── p71_api_calls.tex
│   │   ├── p72_tokens_default.tex
│   │   ├── p73_tokens_changed.tex
│   │   ├── p74_chapter_lead_text.tex
│   │   ├── p75_table_labels.tex
│   │   ├── p76_subfig_bullets.tex
│   │   └── p77_heading_breaks.tex
│   ├── regress/
│   │   ├── checks.py
│   │   ├── env.json
│   │   ├── expected.json
│   │   ├── golden.json
│   │   ├── pdflib.py
│   │   └── run.py
│   ├── .gitignore
│   ├── check_hardcode.py
│   ├── check-hardcode.sh
│   ├── check-m2.py
│   ├── check-m3.py
│   ├── t-all.pdf
│   ├── t-all.tex
│   ├── t1-fonts.pdf
│   ├── t1-fonts.tex
│   ├── t1-neg.pdf
│   ├── t1-neg.tex
│   ├── t1-tokens.pdf
│   ├── t1-tokens.tex
│   ├── t2-grid.pdf
│   ├── t2-grid.tex
│   ├── t2-oneside.pdf
│   ├── t2-oneside.tex
│   ├── t2-pagestyles.pdf
│   ├── t2-pagestyles.tex
│   ├── t3-frontmatter.pdf
│   ├── t3-frontmatter.tex
│   ├── t3-hierarchy.pdf
│   ├── t3-hierarchy.tex
│   ├── t3-opener.pdf
│   ├── t3-opener.tex
│   ├── t3-stress.pdf
│   ├── t3-stress.tex
│   ├── t4-data.tex
│   ├── t4-toc.pdf
│   ├── t4-toc.tex
│   ├── t5-boxes.pdf
│   ├── t5-boxes.tex
│   ├── t5-counters.pdf
│   ├── t5-counters.tex
│   ├── t5-hard.pdf
│   ├── t5-hard.tex
│   ├── t6-floats.pdf
│   ├── t6-floats.tex
│   ├── t6-graphics.pdf
│   ├── t6-graphics.tex
│   ├── t6-hard.pdf
│   ├── t6-hard.tex
│   ├── t6-math.pdf
│   ├── t6-math.tex
│   ├── t7-exercises.pdf
│   ├── t7-exercises.tex
│   ├── t7-hard-off.pdf
│   ├── t7-hard-off.tex
│   ├── t7-hard.pdf
│   ├── t7-hard.tex
│   └── visual-qa.md
├── .gitattributes
├── .gitignore
├── .latexmkrc
└── README.md
```

### 3.11. `book-10-20261127-a-level-pure-mathematics-1`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\book-10-20261127-a-level-pure-mathematics-1`
- **Thống kê:** 63 tệp | 16 thư mục con | 1.95 MB | Git: `clean` | `raw/` nội bộ: Có (đã bỏ qua)
- **Phân bố phần mở rộng:** `.md`: 20, `.sty`: 13, `.tex`: 12, `.py`: 5, `(no-ext)`: 4, `.lua`: 3, `.jpg`: 2, `.pdf`: 1, `.cls`: 1, `.json`: 1, `.sh`: 1

```text
book-10-20261127-a-level-pure-mathematics-1/
├── .git/ [bỏ qua nội bộ Git]
├── build/
├── design/
│   ├── alevel_pm1_master_blueprint_pha3A.md
│   ├── alevel_pm1_master_blueprint_pha3B.md
│   ├── alevel_pm1_phan1_chapter_opener.md
│   ├── alevel_pm1_phan2_chapter_content.md
│   ├── alevel_pm1_phan3_checklist_review.md
│   └── alevel_pm1_phan4_toc.md
├── docs/
│   ├── ADR.md
│   ├── CHANGELOG.md
│   ├── DoD.md
│   ├── M1-notes.md
│   ├── M2-notes.md
│   ├── M3-notes.md
│   ├── M4-notes.md
│   ├── M5-notes.md
│   ├── M6-notes.md
│   ├── M7-notes.md
│   └── README.md
├── examples/
│   ├── example-001_2026-11-27_differentiation/
│   │   ├── build/
│   │   │   └── differentiation.pdf
│   │   ├── .latexmkrc
│   │   ├── differentiation.tex
│   │   ├── make_opener.py
│   │   ├── opener.jpg
│   │   └── README.md
│   └── apm-demo.tex
├── plans/
│   └── plan-001_2026-11-27_alevel_pm1_master_implementation_blueprint.md
├── raw/ [bỏ qua theo yêu cầu: raw]
├── reviews/
├── src/
│   ├── assets/
│   │   └── chapter-placeholder.jpg
│   ├── lua/
│   │   ├── apm-dumptokens.lua
│   │   ├── apm-metrics.lua
│   │   └── apm-noff.lua
│   ├── modules/
│   │   ├── apm-backmatter.sty
│   │   ├── apm-boxes.sty
│   │   ├── apm-checklist.sty
│   │   ├── apm-compat.sty
│   │   ├── apm-exercises.sty
│   │   ├── apm-figures.sty
│   │   ├── apm-fonts.sty
│   │   ├── apm-headings.sty
│   │   ├── apm-math.sty
│   │   ├── apm-page.sty
│   │   ├── apm-text.sty
│   │   ├── apm-toc.sty
│   │   └── apm-tokens.sty
│   └── alevelpm1.cls
├── tests/
│   └── cases/
│       ├── py/
│       │   ├── calibrate_fonts.py
│       │   ├── measure_drawings.py
│       │   ├── measure_spans.py
│       │   ├── pixel_diff.py
│       │   └── run_all.sh
│       ├── ref/
│       │   └── spec.json
│       ├── test-m1-tokens.tex
│       ├── test-m2-page.tex
│       ├── test-m3-opener.tex
│       ├── test-m4-math.tex
│       ├── test-m5-boxes.tex
│       ├── test-m6-checklist.tex
│       ├── test-m6-exercises.tex
│       ├── test-m7-bkdata.tex
│       ├── test-m7-integration.tex
│       └── test-m7-toc.tex
├── .gitattributes
├── .gitignore
├── .latexmkrc
└── README.md
```

### 3.12. `book-11-20261127-physics-for-the-ib-diploma - claude`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\book-11-20261127-physics-for-the-ib-diploma - claude`
- **Thống kê:** 260 tệp | 14 thư mục con | 2.27 MB | Git: `clean` | `raw/` nội bộ: Có (đã bỏ qua)
- **Phân bố phần mở rộng:** `.tex`: 153, `.py`: 54, `.sty`: 21, `.md`: 11, `.jsonl`: 11, `(no-ext)`: 4, `.pdf`: 3, `.json`: 1, `.sh`: 1, `.cls`: 1

```text
book-11-20261127-physics-for-the-ib-diploma - claude/
├── .git/ [bỏ qua nội bộ Git]
├── build/
├── design/
│   ├── IB_Physics_Deviation_Report.md
│   ├── IB_Physics_Master_Blueprint.md
│   ├── Part01_TOC_MasterSpec.md
│   ├── Part02_Introduction_Delta.md
│   ├── Part03_ChapterPage_Delta.md
│   ├── Part04_ChapterContent_Delta.md
│   ├── Part05_ExamQuestions_Delta.md
│   ├── Part06_Answers_Delta.md
│   └── Part07_BackMatter_Delta.md
├── examples/
│   ├── build/
│   │   └── ib-sample.pdf
│   ├── example-01-20261129-tich-phan/
│   │   ├── build/
│   │   │   └── example-01-20261129-tich-phan.pdf
│   │   ├── example-01-20261129-tich-phan.pdf
│   │   ├── example-01-20261129-tich-phan.tex
│   │   └── latexmkrc
│   └── ib-sample.tex
├── plans/
├── raw/ [bỏ qua theo yêu cầu: raw]
├── reviews/
├── src/
│   ├── modules/
│   │   ├── ibp-answers.sty
│   │   ├── ibp-boxes.sty
│   │   ├── ibp-captions.sty
│   │   ├── ibp-colors.sty
│   │   ├── ibp-compat.sty
│   │   ├── ibp-core.sty
│   │   ├── ibp-exam.sty
│   │   ├── ibp-figures.sty
│   │   ├── ibp-fonts.sty
│   │   ├── ibp-geometry.sty
│   │   ├── ibp-headings.sty
│   │   ├── ibp-lists.sty
│   │   ├── ibp-margin.sty
│   │   ├── ibp-math.sty
│   │   ├── ibp-openers.sty
│   │   ├── ibp-pagestyle.sty
│   │   ├── ibp-plots.sty
│   │   ├── ibp-refmatter.sty
│   │   ├── ibp-spacing.sty
│   │   ├── ibp-tables.sty
│   │   └── ibp-toc.sty
│   └── ib-physics.cls
├── tests/
│   ├── build/
│   │   ├── report/
│   │   │   ├── compare_back.jsonl
│   │   │   ├── compare_boxes.jsonl
│   │   │   ├── compare_exam.jsonl
│   │   │   ├── compare_floats.jsonl
│   │   │   ├── compare_headers.jsonl
│   │   │   ├── compare_margin.jsonl
│   │   │   ├── compare_math.jsonl
│   │   │   ├── compare_openers.jsonl
│   │   │   ├── compare_rhythm.jsonl
│   │   │   ├── compare_toc.jsonl
│   │   │   └── compare.jsonl
│   │   ├── behq-bullet.tex
│   │   ├── behq-deep.tex
│   │   ├── behq-eqchain.tex
│   │   ├── behq-eqlast.tex
│   │   ├── behq-secsweep.tex
│   │   ├── behq-tallbody.tex
│   │   ├── behq-tallbox.tex
│   │   └── mk.sh
│   ├── pages/
│   │   ├── behaviour.tex
│   │   ├── behback.tex
│   │   ├── behbk-chapter.tex
│   │   ├── behbk-glletter.tex
│   │   ├── behbk-ixletter.tex
│   │   ├── behbk-paper.tex
│   │   ├── behbk-sub.tex
│   │   ├── behbox.tex
│   │   ├── behexam.tex
│   │   ├── behexsweep.tex
│   │   ├── behfloat.tex
│   │   ├── behmargin-body.tex
│   │   ├── behmath.tex
│   │   ├── behmbox.tex
│   │   ├── behopen.tex
│   │   ├── behopengrid.tex
│   │   ├── behpanel.tex
│   │   ├── behtoc.tex
│   │   ├── bm-548.tex
│   │   ├── bm-551.tex
│   │   ├── bm-561.tex
│   │   ├── bm-562.tex
│   │   ├── bm-563.tex
│   │   ├── bm-565.tex
│   │   ├── bm-577.tex
│   │   ├── bm-581.tex
│   │   ├── bm-582.tex
│   │   ├── bm-583.tex
│   │   ├── bm-584.tex
│   │   ├── bm-585.tex
│   │   ├── bm-g566.tex
│   │   ├── bm-g567.tex
│   │   ├── bm-g568.tex
│   │   ├── bm-g569.tex
│   │   ├── bm-g570.tex
│   │   ├── bm-g571.tex
│   │   ├── bm-g572.tex
│   │   ├── bm-g573.tex
│   │   ├── bm-g574.tex
│   │   ├── bm-g575.tex
│   │   ├── bm-g576.tex
│   │   ├── bm-g578.tex
│   │   ├── bm-g579.tex
│   │   ├── bm-g580.tex
│   │   ├── bx-bandchain.tex
│   │   ├── bx-banddef.tex
│   │   ├── bx-panel113.tex
│   │   ├── bx-panel118.tex
│   │   ├── bx-q112.tex
│   │   ├── bx-q116.tex
│   │   ├── bx-q118.tex
│   │   ├── bx-q6.tex
│   │   ├── bx-tok111.tex
│   │   ├── bx-tok18.tex
│   │   ├── bx-tokwide.tex
│   │   ├── bx-we10.tex
│   │   ├── bx-we11.tex
│   │   ├── bx-we18.tex
│   │   ├── bx-we4.tex
│   │   ├── bx-we6.tex
│   │   ├── calib-body.tex
│   │   ├── cp-mix.tex
│   │   ├── cp-off.tex
│   │   ├── cp-on.tex
│   │   ├── ex-p19.tex
│   │   ├── fg-m1a.tex
│   │   ├── fg-m1b.tex
│   │   ├── fg-m2.tex
│   │   ├── fg-m2c.tex
│   │   ├── fg-m2p.tex
│   │   ├── fg-m3.tex
│   │   ├── fg-m4.tex
│   │   ├── fg-m5a.tex
│   │   ├── fg-m5b.tex
│   │   ├── fg-m6.tex
│   │   ├── grids.tex
│   │   ├── hdr-002.tex
│   │   ├── hdr-003.tex
│   │   ├── hdr-019.tex
│   │   ├── hdr-020.tex
│   │   ├── hdr-109.tex
│   │   ├── hdr-110.tex
│   │   ├── hdr-549.tex
│   │   ├── hdr-550.tex
│   │   ├── hdr-v-compat.tex
│   │   ├── hdr-v.tex
│   │   ├── hdr-viii.tex
│   │   ├── integ.tex
│   │   ├── mg-beh-off.tex
│   │   ├── mg-beh-on.tex
│   │   ├── mg-capbase1.tex
│   │   ├── mg-capbelow5.tex
│   │   ├── mg-captop114.tex
│   │   ├── mg-captop2.tex
│   │   ├── mg-captop3.tex
│   │   ├── mg-gears115.tex
│   │   ├── mg-gears117.tex
│   │   ├── mg-globe1.tex
│   │   ├── mg-globe109.tex
│   │   ├── mg-globe15.tex
│   │   ├── mg-globe3.tex
│   │   ├── mg-globe7.tex
│   │   ├── mg-hand13.tex
│   │   ├── mg-nos1.tex
│   │   ├── mg-nos13.tex
│   │   ├── mg-nos15.tex
│   │   ├── mg-nos2.tex
│   │   ├── mg-nos6.tex
│   │   ├── mt-115.tex
│   │   ├── mt-14.tex
│   │   ├── mt-16.tex
│   │   ├── mt-band1.tex
│   │   ├── mt-band2.tex
│   │   ├── mt-band3.tex
│   │   ├── mt-box116.tex
│   │   ├── mt-spec.tex
│   │   ├── op-ch1.tex
│   │   ├── op-iv.tex
│   │   ├── op-vii.tex
│   │   ├── page-002.tex
│   │   ├── page-003.tex
│   │   ├── page-viii.tex
│   │   ├── rh-ch1-open.tex
│   │   ├── rh-p10.tex
│   │   ├── rh-p11.tex
│   │   ├── rh-p112.tex
│   │   ├── rh-p117.tex
│   │   ├── rh-p16.tex
│   │   ├── rh-p4.tex
│   │   ├── rh-p7.tex
│   │   ├── rh-p8.tex
│   │   ├── rh-p9.tex
│   │   ├── rh-vii.tex
│   │   ├── rh-viii.tex
│   │   ├── rhythm-body.tex
│   │   ├── specimen.tex
│   │   ├── tf-114.tex
│   │   ├── tf-2.tex
│   │   ├── tf-3.tex
│   │   ├── tf-5a.tex
│   │   ├── tf-5b.tex
│   │   ├── toc-iv.tex
│   │   ├── toc-v.tex
│   │   └── toc-vi.tex
│   ├── box_measure.py
│   ├── check_back_behaviour.py
│   ├── check_behaviour.py
│   ├── check_box_behaviour.py
│   ├── check_boxeq_behaviour.py
│   ├── check_compat.py
│   ├── check_exam_behaviour.py
│   ├── check_floats_behaviour.py
│   ├── check_grids.py
│   ├── check_integration.py
│   ├── check_margin_behaviour.py
│   ├── check_marginbox.py
│   ├── check_math_behaviour.py
│   ├── check_names.py
│   ├── check_openers_behaviour.py
│   ├── check_tall_behaviour.py
│   ├── check_toc_behaviour.py
│   ├── col_measure.py
│   ├── compare_back.py
│   ├── compare_boxes.py
│   ├── compare_exam.py
│   ├── compare_floats.py
│   ├── compare_headers.py
│   ├── compare_margin.py
│   ├── compare_math.py
│   ├── compare_openers.py
│   ├── compare_rhythm.py
│   ├── compare_toc.py
│   ├── compare.py
│   ├── exam_measure.py
│   ├── fit_rhythm.py
│   ├── gen_back.py
│   ├── gen_boxes.py
│   ├── gen_compat.py
│   ├── gen_exam.py
│   ├── gen_floats.py
│   ├── gen_integration.py
│   ├── gen_margin.py
│   ├── gen_math.py
│   ├── gen_openers.py
│   ├── gen_rhythm.py
│   ├── gen_toc.py
│   ├── lines.py
│   ├── margin_expect.json
│   ├── margin_measure.py
│   ├── math_measure.py
│   ├── opener_measure.py
│   ├── report_intro.md
│   ├── report.py
│   ├── reportlog.py
│   ├── run_checks.py
│   ├── run_phase1.py
│   ├── side_math.py
│   ├── structure.py
│   ├── table_measure.py
│   └── toc_measure.py
├── .gitattributes
├── .gitignore
├── .latexmkrc
└── README.md
```

### 3.13. `book-12-20261127-cambridge-igcse-mathematics`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\book-12-20261127-cambridge-igcse-mathematics`
- **Thống kê:** 123 tệp | 11 thư mục con | 3.17 MB | Git: `clean` | `raw/` nội bộ: Có (đã bỏ qua)
- **Phân bố phần mở rộng:** `.pdf`: 38, `.py`: 26, `.tex`: 24, `.sty`: 18, `.md`: 9, `(no-ext)`: 3, `.json`: 3, `.lua`: 1, `.cls`: 1

```text
book-12-20261127-cambridge-igcse-mathematics/
├── .git/ [bỏ qua nội bộ Git]
├── build/
├── design/
│   ├── igcse_math_MASTER_BLUEPRINT_pha3A.md
│   ├── igcse_math_MASTER_BLUEPRINT_pha3B.md
│   ├── igcse_math_phan1_toc_master_spec.md
│   ├── igcse_math_phan2_intro_ack_delta.md
│   ├── igcse_math_phan3_chapter_page_delta.md
│   ├── igcse_math_phan4_chapter_content_delta.md
│   └── igcse_math_phan5_summary_exam_delta.md
├── plans/
│   └── plan_001_2026-11-27_igcse_math_MASTER_IMPLEMENTATION_PLAN.md
├── raw/ [bỏ qua theo yêu cầu: raw]
├── src/
│   ├── assets/
│   │   ├── out/
│   │   │   ├── igc-C-COL02.pdf
│   │   │   ├── igc-C-COL03.pdf
│   │   │   ├── igc-C-COL04.pdf
│   │   │   ├── igc-C-COL05.pdf
│   │   │   ├── igc-C-COL06.pdf
│   │   │   ├── igc-C-COL07.pdf
│   │   │   ├── igc-C-COL12.pdf
│   │   │   ├── igc-H1-crimson-R.pdf
│   │   │   ├── igc-H1-crimson-V.pdf
│   │   │   ├── igc-H1-olive-R.pdf
│   │   │   ├── igc-H1-olive-V.pdf
│   │   │   ├── igc-H1-orange-R.pdf
│   │   │   ├── igc-H1-orange-V.pdf
│   │   │   ├── igc-H1-purple-R.pdf
│   │   │   ├── igc-H1-purple-V.pdf
│   │   │   ├── igc-H1-teal-R.pdf
│   │   │   ├── igc-H1-teal-V.pdf
│   │   │   ├── igc-H2-crimson-R.pdf
│   │   │   ├── igc-H2-crimson-V.pdf
│   │   │   ├── igc-H2-olive-R.pdf
│   │   │   ├── igc-H2-olive-V.pdf
│   │   │   ├── igc-H2-orange-R.pdf
│   │   │   ├── igc-H2-orange-V.pdf
│   │   │   ├── igc-H2-purple-R.pdf
│   │   │   ├── igc-H2-purple-V.pdf
│   │   │   ├── igc-H2-teal-R.pdf
│   │   │   ├── igc-H2-teal-V.pdf
│   │   │   ├── igc-HL-crimson-R.pdf
│   │   │   ├── igc-HL-crimson-V.pdf
│   │   │   ├── igc-HL-olive-R.pdf
│   │   │   ├── igc-HL-olive-V.pdf
│   │   │   ├── igc-HL-orange-R.pdf
│   │   │   ├── igc-HL-orange-V.pdf
│   │   │   ├── igc-HL-purple-R.pdf
│   │   │   ├── igc-HL-purple-V.pdf
│   │   │   ├── igc-HL-teal-R.pdf
│   │   │   └── igc-HL-teal-V.pdf
│   │   ├── artlib.py
│   │   ├── gen_corner.py
│   │   ├── gen_header.py
│   │   ├── headermesh.py
│   │   └── tonegrids.py
│   ├── def/
│   │   ├── ack-data.tex
│   │   └── toc-data.tex
│   ├── lua/
│   │   └── igcse-sidenotes.lua
│   ├── modules/
│   │   ├── igcse-art.sty
│   │   ├── igcse-body.sty
│   │   ├── igcse-boxes-we.sty
│   │   ├── igcse-boxes.sty
│   │   ├── igcse-colors.sty
│   │   ├── igcse-counters.sty
│   │   ├── igcse-endchapter.sty
│   │   ├── igcse-figures.sty
│   │   ├── igcse-fonts.sty
│   │   ├── igcse-frontmatter.sty
│   │   ├── igcse-geometry.sty
│   │   ├── igcse-headings.sty
│   │   ├── igcse-lists.sty
│   │   ├── igcse-math.sty
│   │   ├── igcse-pagestyles.sty
│   │   ├── igcse-questions.sty
│   │   ├── igcse-sidenotes.sty
│   │   └── igcse-tokens.sty
│   └── igcsemath.cls
├── tests/
│   ├── out/
│   │   └── trial-chapter.pdf
│   ├── audit_chapter.py
│   ├── audit_content.py
│   ├── audit_dod.py
│   ├── audit_end.py
│   ├── audit_intro.py
│   ├── audit_layout.py
│   ├── audit_pages.py
│   ├── audit_toc.py
│   ├── audit.py
│   ├── compare_baseline.json
│   ├── compare.py
│   ├── exceptions.json
│   ├── fontprobe.tex
│   ├── gen_m10_fixture.py
│   ├── gen_m11_fixture.py
│   ├── gen_m12_fixture.py
│   ├── gen_m13_fixture.py
│   ├── gen_m3_fixture.py
│   ├── gen_m4_fixture.py
│   ├── gen_m5_fixture.py
│   ├── gen_m6_fixture.py
│   ├── gen_m7_fixture.py
│   ├── gen_m8_fixture.py
│   ├── gen_m9_fixture.py
│   ├── reference.json
│   ├── sample-full.tex
│   ├── test-canon.tex
│   ├── test-layout.tex
│   ├── test-m1-oneside.tex
│   ├── test-m1-tokens.tex
│   ├── test-m10-pages.tex
│   ├── test-m11-pages.tex
│   ├── test-m12-pages.tex
│   ├── test-m13-pages.tex
│   ├── test-m2-pages.tex
│   ├── test-m3-intro.tex
│   ├── test-m4-toc.tex
│   ├── test-m5-chapter.tex
│   ├── test-m6-content.tex
│   ├── test-m7-end.tex
│   ├── test-m7-links.tex
│   ├── test-m7-math.tex
│   ├── test-m7-overflow.tex
│   ├── test-m8-pages.tex
│   ├── test-m9-pages.tex
│   └── trial-chapter.tex
├── .gitattributes
├── .gitignore
├── .latexmkrc
└── README.md
```

### 3.14. `book-13-20261128-mathematics-for-cambridge-secondary-book-1-claude`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\book-13-20261128-mathematics-for-cambridge-secondary-book-1-claude`
- **Thống kê:** 2 tệp | 4 thư mục con | 0.00 MB | Git: `clean` | `raw/` nội bộ: Có (đã bỏ qua)
- **Phân bố phần mở rộng:** `(no-ext)`: 2

```text
book-13-20261128-mathematics-for-cambridge-secondary-book-1-claude/
├── .git/ [bỏ qua nội bộ Git]
├── design/
├── examples/
├── plans/
├── raw/ [bỏ qua theo yêu cầu: raw]
├── reviews/
├── .gitattributes
└── .gitignore
```

### 3.15. `book-14-20261128-igcsebook`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\book-14-20261128-igcsebook`
- **Thống kê:** 138 tệp | 17 thư mục con | 12.69 MB | Git: `clean` | `raw/` nội bộ: Có (đã bỏ qua)
- **Phân bố phần mở rộng:** `.sty`: 24, `.md`: 23, `.tex`: 23, `.py`: 20, `.pdf`: 14, `.json`: 13, `.png`: 9, `.lua`: 6, `(no-ext)`: 3, `.def`: 2, `.cls`: 1

```text
book-14-20261128-igcsebook/
├── .git/ [bỏ qua nội bộ Git]
├── build/
├── design/
│   ├── design_01_2026-11-28_TOC.md
│   ├── design_02_2026-11-28_Topic-pages.md
│   ├── design_03_2026-11-28_Chapter-page.md
│   ├── design_04_2026-11-28_Chapter-content.md
│   ├── design_05_2026-11-28_Index.md
│   ├── design_06_2026-11-28_SCL-v5-checkpoint.md
│   ├── design_08_2026-11-28_Delta-fullbook.md
│   ├── design_09_2026-11-28_SCL-v6-checkpoint.md
│   ├── design_11_2026-11-28_Delta-S1-duong-le.md
│   ├── design_12_2026-11-28_SCL-v7-checkpoint.md
│   ├── design_13_2026-11-28_Delta-S2-investigation.md
│   ├── design_14_2026-11-28_SCL-v8-checkpoint.md
│   ├── design_15_2026-11-28_Delta-S3-callouts.md
│   ├── design_16_2026-11-28_SCL-v9-checkpoint.md
│   ├── design_17_2026-11-28_SCL-v10-checkpoint.md
│   ├── design_18_2026-11-28_SCL-v11-checkpoint.md
│   └── design_19_2026-11-28_SCL-v12-checkpoint.md
├── examples/
│   └── example_01_2026-11-28_full-package-showcase/
│       ├── art/
│       │   ├── sx-bars.pdf
│       │   ├── sx-box.pdf
│       │   ├── sx-emblem-die.png
│       │   ├── sx-emblem-horizon.png
│       │   ├── sx-emblem-sieve.png
│       │   ├── sx-grid.pdf
│       │   ├── sx-ladder.pdf
│       │   ├── sx-right-a.pdf
│       │   ├── sx-right-b.pdf
│       │   ├── sx-right-c.pdf
│       │   ├── sx-right-d.pdf
│       │   ├── sx-sieve.pdf
│       │   ├── sx-spinner.pdf
│       │   ├── sx-spread-dice.png
│       │   ├── sx-spread-peaks.png
│       │   ├── sx-spread-primes.png
│       │   ├── sx-tree.pdf
│       │   ├── sx-triangle.pdf
│       │   └── sx-venn.pdf
│       ├── make_assets.py
│       ├── README.md
│       ├── showcase.pdf
│       └── showcase.tex
├── plans/
│   ├── design_07_2026-11-28_Implementation-blueprint.md
│   └── design_10_2026-11-28_Implementation-blueprint-v2.md
├── raw/ [bỏ qua theo yêu cầu: raw]
├── src/
│   ├── def/
│   │   ├── igm-fontprofile-licensed.def
│   │   └── igm-fontprofile-substitute.def
│   ├── lua/
│   │   ├── check_log.py
│   │   ├── extract_geometry.py
│   │   ├── igm-callout.lua
│   │   ├── igm-coverage.lua
│   │   ├── igm-exercise.lua
│   │   ├── igm-index.lua
│   │   ├── igm-lines.lua
│   │   ├── lint_ssot.py
│   │   └── visual_diff.py
│   ├── modules/
│   │   ├── igm-boxes.sty
│   │   ├── igm-callout.sty
│   │   ├── igm-chapter.sty
│   │   ├── igm-compat.sty
│   │   ├── igm-coverage.sty
│   │   ├── igm-draw.sty
│   │   ├── igm-exercise.sty
│   │   ├── igm-figures.sty
│   │   ├── igm-fonts.sty
│   │   ├── igm-furniture.sty
│   │   ├── igm-icons.sty
│   │   ├── igm-index.sty
│   │   ├── igm-investigation.sty
│   │   ├── igm-layout.sty
│   │   ├── igm-math.sty
│   │   ├── igm-opener-draw.sty
│   │   ├── igm-opener-panel.sty
│   │   ├── igm-opener-text.sty
│   │   ├── igm-opener.sty
│   │   ├── igm-tables.sty
│   │   ├── igm-text.sty
│   │   ├── igm-toc-page.sty
│   │   ├── igm-toc.sty
│   │   └── igm-tokens.sty
│   └── igcsebook.cls
├── tests/
│   ├── assets/
│   │   ├── figure.png
│   │   ├── photo-spread.png
│   │   └── portrait.png
│   ├── build/
│   │   ├── single/
│   │   ├── single-m4a/
│   │   ├── single-m4c/
│   │   ├── fail0.tex
│   │   ├── fail1.tex
│   │   ├── fail2.tex
│   │   ├── fail3.tex
│   │   ├── fail4.tex
│   │   └── fail5.tex
│   ├── expected/
│   │   ├── m1.json
│   │   ├── m2a.json
│   │   ├── m2b.json
│   │   ├── m3.json
│   │   ├── m3a.json
│   │   ├── m3c.json
│   │   ├── m4.json
│   │   ├── m4a.json
│   │   ├── m4c.json
│   │   ├── m5.json
│   │   ├── m6.json
│   │   ├── m6a.json
│   │   └── m7.json
│   ├── QA-report.md
│   ├── replica_compare.py
│   ├── replica-body.tex
│   ├── replica-index.tex
│   ├── replica-openers.tex
│   ├── report-m2b-prototype.md
│   ├── run_fix01.py
│   ├── run_m1.py
│   ├── run_m2.py
│   ├── run_m2b.py
│   ├── run_m3.py
│   ├── run_m3a.py
│   ├── run_m3c.py
│   ├── run_m4.py
│   ├── run_m4a.py
│   ├── run_m4c.py
│   ├── run_m5.py
│   ├── run_m6.py
│   ├── run_m6a.py
│   ├── run_m7.py
│   ├── test-fix01-lines-anchor.tex
│   ├── test-m1-tokens.tex
│   ├── test-m2-coverage.tex
│   ├── test-m2-layout.tex
│   ├── test-m3-hierarchy.tex
│   ├── test-m3-investigation.tex
│   ├── test-m3a-text-math.tex
│   ├── test-m4-callout.tex
│   ├── test-m4-components.tex
│   ├── test-m4a-exercise.tex
│   ├── test-m5-opener.tex
│   ├── test-m6-sort.lua
│   ├── test-m6-toc-index.tex
│   └── test-m7-integration.tex
├── .gitattributes
├── .gitignore
├── .latexmkrc
└── README.md
```

### 3.16. `dist`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\dist`
- **Thống kê:** 8 tệp | 0 thư mục con | 8.00 MB | Git: `Không` | `raw/` nội bộ: Không
- **Phân bố phần mở rộng:** `.zip`: 7, `.rar`: 1

```text
dist/
├── olympiadbook-design-verification-v3.1.zip
├── vncheatsheet.sty.zip
├── vncornellnote.sty.zip
├── vnmindmap.sty.zip
├── vnolympiad.sty.zip
├── vnsolutionmanual.sty.zip
├── vnthptbook.sty.zip
└── vnworksheet.sty.rar
```

### 3.17. `tools`

- **Đường dẫn:** `d:\1. TexLive Wrapper\Style_Sources\Book\tools`
- **Thống kê:** 2 tệp | 0 thư mục con | 0.00 MB | Git: `Không` | `raw/` nội bộ: Không
- **Phân bố phần mở rộng:** `.py`: 2

```text
tools/
├── check_structure.py
└── package_release.py
```

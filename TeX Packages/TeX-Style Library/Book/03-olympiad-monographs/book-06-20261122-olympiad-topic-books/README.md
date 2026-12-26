# vnolympiad.sty

Gói LaTeX soạn chuyên đề Toán Olympic & học thuật tiếng Việt (Computer Modern / Latin Modern, T5).
Trạng thái: **3.0.0-beta (lõi expl3, theme viết lại)**; đang tái cấu trúc theo `plans/plan-001_*.md` (căn cứ `reviews/rev-001..004`).

## Tuỳ chọn gói

```latex
\usepackage[theme=aops, mode=inline]{vnolympiad}   % pagecolor=true: nền kem; thmbody=upright: nội dung định lý đứng
\olympsetup{mode=hintsonly}                        % mode đổi được sau khi nạp; theme/pagecolor bị khoá
```
Nền trang mặc định **trắng** (`pagecolor=true` để dùng nền kem ngà).
Ghi đè màu: `palette={crimson={RGB:200,0,60}, teal={gray:0.3}}` (khoá `navy`, `crimson`, `teal`, `slate`, `ivory`, `cream`).
`theme` = `egmo` (mặc định) | `springer` | `aops` | `classicbw`; `mode` = `full` | `hintsonly` | `problemsonly` | `inline`.

## Chạy bộ test

Yêu cầu: TeX Live 2025 (`pdflatex`, `xelatex`, `lualatex`, `pdftoppm`), Python ≥ 3.10 với `Pillow`.

```bash
python -I tests/run_tests.py                                   # pdflatex, so với golden
python -I tests/run_tests.py --engines pdflatex,xelatex,lualatex
python -I tests/run_tests.py --only geometry,options -v        # lọc theo tiền tố tên
python -I tests/run_tests.py --update-golden                   # ghi lại golden (chỉ khi thay đổi là CÓ CHỦ Ý)
```

Mã thoát ≠ 0 nếu có test `FAIL` hoặc `XPASS` ở engine chặn (mặc định `pdflatex`).

Kiểm tra tương phản màu 4 theme (WCAG ≥ 4,5 : 1): `python -I tools/contrast_check.py`.

### Quy ước kết quả

| Trạng thái | Ý nghĩa |
|---|---|
| `PASS` | Log sạch và ảnh trang khớp golden |
| `FAIL` | Có lỗi/cảnh báo bị cấm, hoặc ảnh khác golden |
| `XFAIL` | Test trong `tests/expected-red.txt`, đỏ như dự kiến (lỗi đã biết, chưa vá) |
| `XPASS` | Test expected-red lại xanh ⇒ lỗi đã được vá: **xoá dòng đó khỏi `expected-red.txt`** rồi `--update-golden` cho test ấy |

Luật log bị cấm (lượt biên dịch cuối): lỗi TeX `!`, `multiply defined`, `Token not allowed in a PDF string`,
`Undefined control sequence`, `Font shape … not available`, `Package vnolympiad Warning`,
`destination with the same identifier`, `Overfull \hbox` > 1 pt. Ngoại lệ có chủ đích ghi ở `tests/known-issues.txt`.

Test có dòng `%! expect-error: <regex>` đầu tệp chỉ đạt khi log khớp regex (dùng cho kiểm tra lỗi có chủ ý).
Truyền tuỳ chọn gói cho test qua `\olopts` (xem `VARIANTS` trong `run_tests.py`).

### Môi trường chuẩn của golden
TeX Live 2025, Windows 11, `SOURCE_DATE_EPOCH=1700000000`, `pdftoppm -r 50`. Golden của `xelatex`/`lualatex`
là tham chiếu của **v2.0**, không chặn mã thoát.

## Backend hình học `fastgeo` (tuỳ chọn)

Mặc định (`geo=tikz`) gói **không** cần `fastgeo`. Với `\usepackage[geo=fastgeo]{vnolympiad}` (hoặc `geo=auto`: dùng nếu tìm thấy, không thì lùi về TikZ)
các lệnh dựng hình `\olymp…` được tính bằng `fastgeo` (16 chữ số) và có thêm lệnh mới (trung điểm, tâm nội tiếp, giao điểm…).

- **Yêu cầu:** `fastgeo.sty` và `fastgeo-draw.sty` ≥ 2.4 trong đường dẫn TeX; bản đã kiểm: TeX Live 2025, fastgeo 2.4.0.
- **Cài đặt:** đặt hai tệp trên vào `TEXINPUTS`/`texmf` (gói giao diện `vnolympiad-geo.sty` nằm cạnh `vnolympiad.sty`).
- **Giấy phép:** `fastgeo` có tệp `LICENSE` (CC0 1.0). `vnolympiad` **không đóng gói** `fastgeo`: người dùng cài riêng (phụ thuộc tuỳ chọn, chỉ khi `geo=fastgeo|auto`). Đóng gói TDS: thêm `vnolympiad-geo.sty` cạnh `vnolympiad.sty`.
- Tài liệu: `docs/geo-quickstart.md` (bắt đầu nhanh), `docs/geo-migration.md` (chuyển mã cũ), `docs/compat-geo.md` (ma trận kiểm thử), `docs/API_REFERENCE.md` mục 2.4.
- Kế hoạch/đánh giá: `plans/plan-002_*`, `reviews/rev-005_*`, `rev-006_*`.
- Khi chạy test hình học, đặt `FASTGEO_DIR` vào thư mục **gốc** của kho `fastgeo` (chứa `fastgeo.sty`, `fastgeo-draw.sty`), **không** dùng `//` đệ quy
  (kho có bản `fastgeo.sty` cũ trong `tests/`): ví dụ `export FASTGEO_DIR="D:/1. TexLive Wrapper/Package_Sources/GeoCompute"`. Thiếu biến này, test `geo-*` ở trạng thái SKIP.
- Đo hiệu năng và độ chính xác: `tools/perf_geo.py`, `tools/geo_precision.py`.

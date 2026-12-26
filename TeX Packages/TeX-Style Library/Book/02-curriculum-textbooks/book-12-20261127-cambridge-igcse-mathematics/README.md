# igcsemath

Lớp LuaLaTeX dựng lại thiết kế sách Toán IGCSE theo mẫu (v1.0, theo
`plans/plan_001`).

## Biên dịch và kiểm

Cần TeX Live 2025, Python (pdfplumber, Pillow), poppler. Đặt `\igcFontPath`
trước `\documentclass`, trỏ tới một thư mục chứa 16 tệp font có tên dạng
`Dax-Bold.otf`.

```powershell
python tests/audit.py --fontpath D:/duong/dan/font/
```

`tests/sample-full.tex` ghép các trang mẫu đã dựng lại (iii–viii, 1–18, 20–22).
Chữ của sách mẫu được trích tại chỗ từ `../raw` bằng các tệp
`tests/gen_m*_fixture.py` vào `tests/out/`; xoá `tests/out/` sau khi dùng.
Ngoại lệ: các bộ sinh có ghi tay một ít dữ liệu đọc từ hình của mẫu (15 giá trị
đồ thị nhiệt độ p.14; một số toán tử và chữ số mẫu vẽ bằng hình). Lưu ý nếu
chia sẻ dự án ra ngoài.

## Definition of Done (plan-001, Phần IV)

| # | Tiêu chí | Kiểm bằng |
|---|---|---|
| 1 | `sample-full` 0 lỗi, ≤ 5 overfull < 1 pt, không thay font | `m7-full` |
| 2 | Mục EXACT ≤ 0.1 pt, đúng CMYK | các nhóm `m1…m13`, `color`; mọi ngoại lệ phải có nhóm và bằng chứng trong `tests/exceptions.json` (`dod2`) |
| 3 | Không có sai lệch vi mô 3B §8 | `d3-*` trên `tests/test-canon.tex` (chỉ dùng lệnh của lớp) |
| 4 | Mỗi ID Phần I.1 có phép kiểm | `reference.json["trace"]` (`trace`) |
| 5 | README liệt kê API, tuỳ chọn, giới hạn | tệp này |

Đọc đúng các tiêu chí này:

- **Tiêu chí 2 đạt CÓ MIỄN TRỪ.** Chữ trên trang mẫu không khớp 100%: còn các
  ngoại lệ thuộc sáu nhóm: font TTF (người dùng miễn), glyph dự phòng ADR-05,
  sai lệch vi mô 3B §8, mẫu đặt tay, khác thuật toán ngắt dòng, lỗi trích chữ.
  Phép so đoạn chữ chỉ kiểm phần đầu mỗi đoạn.
- **Tiêu chí 3 áp dụng cho lớp.** `sample-full.tex` là bản dựng đối chiếu: nó
  cố ý lấy khoảng cách, tab, vị trí hộp lề từ mẫu, nên mang theo một số sai
  lệch của mẫu.
- **Tiêu chí 4:** 214/221 ID có phép kiểm. 7 ID watchlist không kiểm được vì mẫu
  không có gì để đối chiếu (WL-02, 08b, 14, 15, 23, 25, 30); lý do ghi tại chỗ.
  Nhiều ID dùng chung một nhóm kiểm. TYP kiểm cỡ và leading, không kiểm riêng
  mặt chữ của từng mã.

## Quyết định đã chốt (người dùng)

- ADR-03, ADR-08 (số chương hai chữ số lùi trái): đã duyệt.
- ADR-05, ADR-15, ADR-16, ADR-26: theo phương án mặc định.
  - ADR-05: dùng SymbolStd nếu có `SymbolStd.otf` trong `\igcFontPath` hoặc cài
    trên máy; không có thì glyph Minion Pro, dấu căn và ô trống vẽ vector.
    Nhánh có SymbolStd **chưa được chạy thử** (máy không có font).
  - ADR-15: nền Exam luôn là COL33.
  - ADR-16: bảng trắng một trang; tràn thì **báo lỗi**; `[split]` cho phép tách.
  - ADR-26: toán là chữ văn bản, không nạp `unicode-math`.
- M1: bỏ qua font, dùng bộ Dax sẵn có. Chỉ miễn đúng 4 dòng lỗi (3 tên
  PostScript, 1 chuỗi thiếu cặp kern); danh sách ở `reference.json["decisions"]`.

## So ảnh với sách mẫu

```powershell
python tests/compare.py --fontpath D:/duong/dan/font/
```

So `sample-full.pdf` với PDF trong `../raw` ở 110 dpi. Ảnh ở
`tests/out/compare/` (mẫu | bản dựng | điểm khác). Báo hỏng khi một vùng khác
nhiều hơn mốc `tests/compare_baseline.json`, tức là chốt chống thoái lui, không
phải chứng nhận giống mẫu. Sau một thay đổi có chủ ý, xem ảnh rồi chạy lại với
`--update-baseline`. Mốc phụ thuộc bộ font, phiên bản TeX Live và poppler.

## Class options

| Option | Tác dụng |
|---|---|
| `proof` | bỏ hoạ tiết raster và bóng trang Exam |
| `debuggrid` | vẽ khung, cột |
| `links` | nạp `hyperref` (không bookmark, không khung) |
| `lrhbold` | tiêu đề hộp "In this chapter" dùng chữ đậm (ADR-07) |
| `wecolumn` | hộp ví dụ chỉ rộng bằng cột chính (ADR-23) |
| `chaptercolor=1..4` | ép màu chương |
| `examtint` | không có tác dụng và sẽ cảnh báo (ADR-15) |

`oneside` và `draft` không được hỗ trợ (báo lỗi).

## Lệnh dành cho tác giả

- Ngữ cảnh trang: `\igcSetPageContext[chapter=n,unit=u]{front|chapter|body|exam}`,
  `\igcRunningHead[n]{tên}`, `\igcFooterLabel{nhãn}`.
- Front: `\igcTOC` (đọc `data/toc-data.tex`), `acknowledgements`.
- Mở đầu chương: `\igcUnit`, `\chapter`, `chapteropener`, `\keywords`,
  `\learnbox`, `\chapterfigure`, `\extendedmark`.
- Thân: `\section`, `\subsection`, `\subsubsection`, `\livingmaths`,
  `\runin`, `\keyword`, `igcbullet`, `igcbullet*` (sát mép cột), `igcnumlist`,
  `\igcbr`, `\igcSkipBefore`, `\igcTopShift`, `\igcTypBody`.
- Hộp lề: `\rewind`, `\fastforward`, `\hint`, `\tip`, `\igcSideAt` (đặt đỉnh
  tuyệt đối), `\igcSideAnchor{<hộp lề>}` (neo vào dòng đang viết).
- Bài tập: `exercise`, `subparts[cols=n | tabs={x/gap,..}, from=n]`,
  `\igcRowGap`, `\igcRowBreak`, `\numberbox`.
- Ví dụ và bảng: `workedexample`, `\westem`, `\wecell`, `\weitem`; hộp tự do
  `\wecanvas`, `\webox`, `\weat`; `\definitiontable`, `\defrow`.
- Toán: `\igcsub`, `\igcsup`, `\igcop`, `\igcfrac`, `\igcdfrac`,
  `\igcexamfrac`, `\igcsqrt[n]{..}`, `\igculine`, `\igctherefore`, `\igcblank`,
  `\calckey`, `\igcthinsp` (hoặc ký tự U+202F, khoảng hẹp không ngắt dòng trong
  `22 000`, `25 m`; lớp không tự đổi khoảng trắng thường).
- Hình: `\igcfigcaption`, `\bodmasword`, `\bodmasline`,
  `\igcsieve[cellw=,cellh=,size=,inline]{khoanh}{gạch}`, `\igcnumberline`,
  `\igcvector`, `\igcunderbrace`, `igcgraph[..,inline]` với `\igcgridlines`,
  `\igcxtick`, `\igcytick`, `\igcpolyline`, `\igcdots[màu]{..}`.
- Cuối chương: `chaptersummary` + `\summarycolumn[hạ]{tiêu đề}{\item ..}`;
  `exampractice[title=..,split]` + `\examsection`, `\item`, `\examdisplay`,
  `\pastpaper{nội dung}{nguồn}{điểm}`, `\exammarks`, `\examsource`.

## Dàn trang tự động

Cách lớp tự xử lý (kiểm bằng nhóm `lay-*` trên `tests/test-layout.tex`; chương
mẫu tự viết ở `tests/trial-chapter.tex`):

- Hộp lề né hộp ví dụ rộng toàn khung, tiêu đề "Exercise N.M" và số mục
  ("4.1") trong cột lề: nhích lên nếu vẫn nằm cạnh dòng neo và còn chỗ, không thì đẩy xuống, hết chỗ thì sang trang
  sau (khi đó nó có thể xa đoạn văn liên quan). `\igcSideAt` đặt tay thì không né.
- Mục trong `\keywords`, `\learnbox` tự xuống dòng; `\igcbr` để ép ngắt. Tiêu đề
  của hộp learn vẫn ngắt tay.
- `igcgraph`, `\igcsieve` dạng khối chừa khoảng trên và đi cùng câu dẫn.
- Hai cột Summary ngang nhau; `\summarycolumn[d]` hạ riêng một cột.

Chỉ những tình huống trên được kiểm. Chương mới nên được xem lại từng trang vì
lỗi đè chữ trong cột lề không sinh cảnh báo.

## Giới hạn đã biết

- Dax Regular/Medium/Black là TTF chuyển đổi, thiếu một số cặp kern; nhãn
  FAST FORWARD và một số dòng mục lục lệch bề rộng so với mẫu.
- Khớp trang mẫu **không chứng minh lớp tự dàn được một trang mới**: nhiều trang
  trong `sample-full` lấy bố cục từ PDF mẫu (khoảng cách, tab, hộp lề, chỗ ép
  xuống dòng, toán đặt theo toạ độ, hình đọc từ đường vẽ).
- TeX tối ưu ngắt dòng cả đoạn, mẫu nhồi từng dòng: đoạn dài có thể xuống dòng
  khác mẫu (dùng `\igcbr`).
- Kế hoạch có một chỗ mâu thuẫn: checklist M3 đặt chữ Rewind ở x 48.52, còn 3B
  §8 coi độ lệch 0.33 so với Fast forward (48.19) là không mô phỏng. Lớp theo M3.
- Kế hoạch gợi ý `enumitem`, `tcolorbox`, `array`; danh sách, hộp và bảng được
  viết tay, không dùng ba gói này.
- Ảnh chụp trong sách (p.1, p.13, p.22) là ô giữ chỗ (ART-FIG).
- Đồ thị chưa có vạch chia trên trục; lưới dọc đồ thị p.14 lệch pha so với mẫu;
  chấm đồ thị p.7 nhỏ hơn mẫu.
- Cây thừa số, phép chia theo cột, hình vuông, hình lập phương chưa có lệnh
  riêng: dựng bằng `\igcvector`.
- `tests/compare.py` bỏ qua dải chạy đầu trang (trừ trang mở đầu, p.7, p.21),
  hoạ tiết góc và ảnh chụp; không thấy lệch dưới ~1 px, và có thể sót lỗi rơi
  đúng vào chỗ vốn đã khác mẫu.
- Màu chương 3–4, Exam nhiều trang, nền Exam theo chương: sách mẫu không có,
  theo phương án mặc định.
- Lỗi che chữ ở phân số trang Exam của bản gốc cố ý không chép lại.

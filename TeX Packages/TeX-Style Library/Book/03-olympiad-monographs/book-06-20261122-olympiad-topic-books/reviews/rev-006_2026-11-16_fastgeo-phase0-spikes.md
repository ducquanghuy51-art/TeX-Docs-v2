# Báo cáo 006 — Kết quả Phase 0 của `plan-002` (spike S1–S9, quyết định D1–D8)

- **Căn cứ:** [`plans/plan-002_2026-11-16_fastgeo-backend-integration.md`](../plans/plan-002_2026-11-16_fastgeo-backend-integration.md), mục 5 (Phase 0); bối cảnh ở [`rev-005`](rev-005_2026-11-16_fastgeo-backend-compatibility.md).
- **Môi trường:** 2026-11-16, TeX Live 2025, Windows 11; `vnolympiad` 3.0.0-beta2; `fastgeo` 2.4.0 / `fastgeo-draw` 0.2.0 (`D:\1. TexLive Wrapper\Package_Sources\GeoCompute`).
- **Phương pháp:** mỗi spike là một tệp `.tex` nhỏ chạy thật (mã nằm ở thư mục tạm của phiên, không đưa vào dự án); các spike hình học chạy lại trên pdfLaTeX, XeLaTeX, LuaLaTeX. Không sửa `vnolympiad.sty` hay `fastgeo`.
- **Quy ước:** ✅ giải xong · ⚠️ giải được nhưng có điều kiện/hạn chế · 🔁 đính chính kết luận cũ.

---

## 0. Tóm tắt

| Spike | Câu hỏi | Kết quả |
|---|---|---|
| **S1** | Lấy đơn vị toạ độ hiện hành thế nào để đổi mm → đơn vị cho `radius=`/`size=` | ✅ `|\pgfpointtransformed{\pgfpointxy{1}{0}}|` (gồm `x`,`y`, `olympscale`, `scale`, `rotate`); 3 engine giống nhau |
| **S2** | Dựng đường tròn qua 3 điểm không dùng `\GeoTriangle` | ✅ `\GeoCircle{id=K,through={A,B,C}}`; 🔁 và `radius=\GeoVal{R}` **chạy được** (rev-005 sai) |
| **S3** | Lớp bảo vệ khi xuất đối tượng `nan` | ✅ `\GeoIfDefined{id}{\GeoExportTikZ{id}}{…}` chặn đúng; phát hiện toạ độ đã có bằng `\ifcsname pgf@sh@ns@<id>\endcsname` |
| **S4** | Độ chính xác của cầu TikZ → FG | ⚠️ đọc được, sai số ≈ 1,5·10⁻⁵ pt / đơn vị; đúng cả khi `scale`, `rotate`, `xshift`; cần `x`,`y` thẳng trục |
| **S5** | Phát hiện FG cho `geo=auto` | ✅ `\IfFileExists{fastgeo-draw.sty}` + `\@ifundefined{GeoRequireVersion}` |
| **S6** | Theme + `classicbw` | ✅ hình theo màu theme `aops` / xám của `classicbw`; không rò màu |
| **S7** | Thứ tự nạp, chọn phiên bản | ✅ không phụ thuộc thứ tự; `\GeoRequireVersion{9.9}` báo lỗi rõ ràng |
| **S8** | Ba engine | ✅ mọi spike 0 lỗi trên pdfLaTeX / XeLaTeX / LuaLaTeX |
| **S9** | Nhãn và `\GeoAutoLabel` | ✅ `\GeoDrawLabel[text=$O$]` đặt nhãn tuỳ ý; `\GeoAutoLabel` hoạt động tốt |

---

## 1. Chi tiết từng spike

### S1 — Đơn vị toạ độ hiện hành ✅

Hai phép đo khác nhau, cùng dùng `\pgfpointxy` (vector `x`,`y`):

| Cấu hình `tikzpicture` | `let \p1=(1,0)` (chỉ vector `x`,`y`) | `\pgfpointtransformed{\pgfpointxy{1}{0}}` (gồm phép biến đổi nền) |
|---|---|---|
| `[]` | 1,0 cm | 1,0 cm |
| `olympscale=0.5cm` | 0,49998 | 0,49998 |
| `olympscale=2cm` | 2,0 | — |
| `scale=2` | **1,0 (không thấy)** | **2,0** |
| `olympscale=1cm,scale=0.5` | 1,0 (không thấy) | 0,49998 |
| `olympscale=1cm,rotate=30` | 1,0 | 0,99947 (làm tròn) |
| `x=1cm,y=0.5cm` | 1,0 và 0,49998 | 1,0 và 0,49998 |
| `x={(1cm,0.3cm)},y={(0cm,1cm)}` (xiên) | 1,04388 và 1,0 | idem |

**Kết luận:** kích thước vật lý của ký hiệu do FG vẽ trong toạ độ người dùng = `radius_đơn_vị × |ex_biến_đổi|`; muốn cung vẽ **6 mm tuyệt đối** thì
`radius = 6mm / |\pgfpointtransformed{\pgfpointxy{1}{0}}|` (đo bằng `pt`, chia cho `28.45274` để ra cm). Công thức này **tự bù** `scale=` và `rotate=` (khác `let`). Hạn chế: giả định `x`,`y` có độ dài như nhau và vuông góc; với `x`,`y` khác độ dài chỉ dùng được vector `x` (ghi vào tài liệu).
Kết quả giống nhau trên pdfLaTeX, XeLaTeX, LuaLaTeX.

### S2 — Đường tròn không qua `\GeoTriangle` ✅ (🔁 đính chính rev-005)

Với `A=(1.5,4.6)`, `B=(0,0)`, `C=(6,0)`:

| Cách | Kết quả |
|---|---|
| `\GeoCircle{id=K,through={A,B,C}}` | **tâm (3, 1.566304347826087), r = 3.384273823144176** (đúng tới chữ số cuối so với `T.R` = 3.384273823144178; sai 2·10⁻¹⁵) |
| `\GeoCircumcenterFromPoints{O2}[Rv]{A,B,C}` rồi `\GeoVal{Rv}` | 3.384273823144176 |
| `\GeoCircle{id=K1,center=O,radius=\GeoVal{R}}` với `[R]` từ wrapper | **chạy** (K1.r = 3.384273823144176) |
| `\GeoDistance{id=Rd,from=O2,to=A}` + `radius=\GeoVal{Rd.value}` | chạy |
| `\GeoCircle{id=K4,center=O2,pass=A}` | chạy |

🔁 **Đính chính rev-005 (Phụ lục B):** các thử nghiệm lỗi trước đó do **viết sai**, không phải thiếu tính năng: `radius=R` (dùng chữ `R` trần, không có `\GeoVal`) và `radius={\GeoVal{R}}` (**có ngoặc nhọn bọc** → không được khai triển trong `fp`) đều lỗi `Unknown fp word`. Quy tắc đúng: **`radius=\GeoVal{id}`, không bọc ngoặc**. Phương án `through={A,B,C}` ngắn nhất, không cần id trung gian.

### S3 — Lớp bảo vệ xuất `nan` ✅

- Với ba điểm thẳng hàng: `\GeoIfDefined{OO}` → *không xác định*; `\GeoIfDefined{O1}` → xác định. Lớp `\safeexport` = `\GeoIfDefined{#1}{\GeoExportTikZ{#1}}{\typeout{…}}` **không** tạo toạ độ TikZ cho `OO` (kiểm bằng `\ifcsname pgf@sh@ns@OO\endcsname` = sai) và vẫn tạo đúng cho `O1`, `T_circumcenter`.
- Đối tượng của tam giác "lean" (`T_circumcenter`, cả `T_fermat` chưa dựng) được **`\GeoIfDefined` dựng theo yêu cầu** rồi báo *xác định* → dùng `\GeoIfDefined` trước `\GeoExportTikZ` là an toàn với `\GeoTriangle`.
- **Cảnh báo của FG thiếu tên đối tượng:** `Package fastgeo Warning: \ '': collinear points in GeoCircumcenterFromPoints` (cặp nháy rỗng). Vì vậy thông báo lỗi của `vnolympiad` (D3 = `error`) phải **tự nêu tên điểm** (`#1`) chứ không dựa vào cảnh báo của FG.
- Để tránh xuất lặp, `\ifcsname pgf@sh@ns@<id>\endcsname` cho biết toạ độ TikZ đã tồn tại.

### S4 — Cầu TikZ → FG ⚠️

Đọc `\pgfpointanchor{P}{center}` rồi chia cho vector đơn vị **chưa biến đổi** (`\pgfpointxy{1}{0}`, `\pgfpointxy{0}{1}`):

| Cấu hình | Nhập | Đọc lại | Sai số |
|---|---|---|---|
| `olympscale=1cm` | (1.5, 4.6) | (1.49998, 4.6) | 2·10⁻⁵ |
| `olympscale=0.1cm` | (1.5, 4.6) | (1.49994, 4.6) | 6·10⁻⁵ |
| `olympscale=5cm` | (1.5, 4.6) | (1.5, 4.6) | 0 |
| `olympscale=1cm` | (100.123456, −75.654321) | (100.12346, −75.65433) | ≤ 10⁻⁵ |
| `olympscale=0.01cm` | (100.123456, −75.654321) | (100.12595, −75.65623) | **2,5·10⁻³** |
| `olympscale=1cm,scale=0.5` / `scale=2` | (3.3, 4.4) | (3.3, 4.39998) | 2·10⁻⁵ |
| `olympscale=1cm,rotate=30` | (3.3, 4.4) | (3.30002, 4.40001) | 2·10⁻⁵ |
| `x=1cm,y=0.5cm` | (3.3, 4.4) | (3.3, 4.4) | 0 |
| `olympscale=1cm,xshift=1cm` | (3.3, 4.4) | (3.3, 4.39998) | 2·10⁻⁵ |

**Kết luận:** (i) chia cho vector `x`,`y` **chưa biến đổi** cho đúng toạ độ người dùng ngay cả khi có `scale`, `rotate`, `xshift` (dùng vector đã biến đổi như S1 sẽ **sai** gấp `scale`: thử cho (6,6; 8,8) với `scale=0.5`); (ii) độ phân giải bị giới hạn bởi `1sp ≈ 1,5·10⁻⁵ pt` của pgf, nên sai số **theo đơn vị người dùng ≈ 1,5·10⁻⁵ pt / (độ dài đơn vị tính bằng pt)** — tốt (≈ 5·10⁻⁷) ở đơn vị 1 cm, **kém khi đơn vị rất nhỏ** (0,01 cm: 2,5·10⁻³; một phần do `\pgfmath` in 5 chữ số, nên nên dùng `\fp`/`\dim_to_fp:n` trong cài đặt thật); (iii) giả định `x`,`y` thẳng trục (không xiên).
Khuyến nghị giữ: cầu TikZ→FG chỉ là lớp **tương thích** (D8), cảnh báo khi đơn vị < ≈ 0,05 cm.

### S5 / S7 — Phát hiện FG, thứ tự nạp, phiên bản ✅

| Thử | Kết quả |
|---|---|
| `\IfFileExists{fastgeo-draw.sty}` / `{fastgeo.sty}` khi có FG trong `TEXINPUTS` | cả hai **có** |
| như trên khi `TEXINPUTS` không có FG | cả hai **không có**; tài liệu biên dịch bình thường; `\@ifundefined{GeoRequireVersion}` → đúng (lệnh chưa có) |
| sau `\RequirePackage{fastgeo-draw}` | `\GeoVersion` = 2.4.0, `\GeoVersionDate` = 2026/11/12 |
| `\usepackage{fastgeo-draw}` **trước** `\usepackage{vnolympiad}` rồi `\GeoRequireVersion{9.9}` | `! Package fastgeo Error: fastgeo 9.9 or newer is required but 2.4.0 is loaded; update fastgeo.sty.` (lỗi rõ ràng) |

**Kết luận:** `geo=auto` = `\IfFileExists{fastgeo-draw.sty}{…}{…}`; trước khi gọi `\GeoRequireVersion` phải kiểm `\@ifundefined{GeoRequireVersion}` (FG quá cũ không có lệnh này) và đưa ra thông báo riêng. Thứ tự nạp `fastgeo-draw`/`vnolympiad` không ảnh hưởng (khớp ma trận ở rev-005).

### S6 — Theme + `classicbw` ✅

Cùng một thân tài liệu (theme `vnolympiad` gọi `olympline`, `olympcircle`, `olympaux`, `olymp angle`, `olymplabel`, `fill=olFillPoly`), hai lần biên dịch:

- `theme=aops`: cạnh xanh đậm, đường tròn cam đỏ, chấm xanh, ký hiệu góc/góc vuông, vạch bằng nhau.
- `theme=classicbw`: **cùng hình, chỉ còn đen và xám 0,33**; không có mảng tô; không màu nào rò từ theme mặc định của FG.
- `fill=` của theme chỉ nhận **tên màu** (yêu cầu của FG): cần màu ngữ nghĩa `olFillPoly` (`olNavy!7` | `white`) định nghĩa ở palette (như kế hoạch 1.8).
- Chưa kiểm: bảy kiểu đơn sắc `primary/secondary/auxiliary/locus/aux point/locus point` (các lệnh dùng chúng chưa được gọi) và `\GeoActivatePrintStyles` → chuyển sang Phase 1 (nhiệm vụ 1.4) chứ không chặn.

### S8 — Ba engine ✅

S2, S3, S4b, S6a, S6b chạy trên XeLaTeX và LuaLaTeX: **0 lỗi**; các số giống pdfLaTeX (ví dụ K: r = 3.384273823144176; bảng S4 giống hệt). Chỉ khác ở cách `pdftotext` hiển thị ký hiệu `|`, không phải lỗi gói.

### S9 — Nhãn ✅

- `\GeoDrawLabel[pos=above,text=$A$]{A}` đặt đúng nhãn tuỳ ý (không in id) — nhưng **`\olymppoint` vẫn nên giữ** vì nhãn tách khỏi id và có chấm viền trắng.
- `\GeoAutoLabel{A,B,C,O}` đặt nhãn tránh cạnh/điểm (xem ảnh thử): dùng được làm lệnh tuỳ chọn (kế hoạch 3.10). Kết quả phụ thuộc cụm điểm trong hình → cần golden để theo dõi.

---

## 2. Quyết định D1–D8 (đã chốt theo đề xuất, 2026-11-16)

| # | Quyết định | Đã chốt |
|---|---|---|
| D1 | Phân phối FG | **Phụ thuộc ngoài** (`\RequirePackage`); không sao chép FG vào repo; test trỏ qua `FASTGEO_DIR` |
| D2 | `geo=` mặc định | **`tikz`** ở 3.1.x; xem xét `auto` ở 3.2 |
| D3 | Suy biến | **`error`**, khoá `geo-degenerate=error|warn`; thông báo tự nêu tên điểm (S3) |
| D4 | Giấy phép FG | **Chủ kho chọn** — điều kiện chặn *phát hành*, không chặn phát triển |
| D5 | Phiên bản FG tối thiểu | **2.4** |
| D6 | Tên gói giao diện | **`vnolympiad-geo.sty`** |
| D7 | Chữ ký lệnh | **giữ nguyên**; lệnh mới tiền tố `\olymp…` |
| D8 | Cầu TikZ → FG | **có** (`\olympimport`), ghi độ chính xác (S4) |

---

## 3. Tác động lên kế hoạch (đã cập nhật vào `plan-002`)

| Nhiệm vụ | Thay đổi |
|---|---|
| 2.1 / 2.2 (đơn vị) | công thức S1: `unit_marks = |\pgfpointtransformed{\pgfpointxy{1}{0}}|`; ký hiệu mm → `radius = mm / unit_marks`; không cần sửa style `olympscale` (đọc trực tiếp) |
| 2.4 (cầu TikZ→FG) | công thức S4: chia cho `\pgfpointxy{1}{0}` **chưa biến đổi**; dùng `\fp`; cảnh báo đơn vị < 0,05 cm; chỉ hỗ trợ `x`,`y` thẳng trục |
| 2.5 (xuất an toàn) | `\GeoIfDefined{id}{\GeoExportTikZ{id}}{…}` + `\ifcsname pgf@sh@ns@id\endcsname`; thông báo tự nêu tên (S3) |
| 2.9 (đường tròn ngoại tiếp) | `\GeoCircle{id=…,through={A,B,C}}` (S2) — hết rủi ro "chưa tìm ra cú pháp" |
| 1.3 / S5 | `\IfFileExists{fastgeo-draw.sty}` và `\@ifundefined{GeoRequireVersion}` |
| 1.8 | màu `olFillPoly` xác nhận cần thiết |
| Y2 (yêu cầu chủ FG) | **bỏ**: cú pháp đã có (chỉ cần tài liệu hoá rõ hơn) |
| Rủi ro K2 | giảm: công thức S1 xử lý được `scale`/`rotate`; vẫn cần cảnh báo cho `x`,`y` xiên |

---

## 4. Danh sách yêu cầu soạn sẵn cho chủ kho `fastgeo` (nhiệm vụ 0.2) — **chưa gửi, chờ bạn quyết định**

1. **(Chặn phát hành)** Thêm giấy phép (LPPL 1.3c hoặc giấy phép tự do khác) và tệp `LICENSE`; ghi vào `\ProvidesExplPackage`.
2. Thông báo cảnh báo của wrapper (`\GeoCircumcenterFromPoints`, `\GeoOrthocenter`…) in **tên đối tượng** (hiện in cặp nháy rỗng `''` khi dùng dạng vị trí).
3. `\GeoExportTikZ`: tuỳ chọn bỏ qua (không xuất) đối tượng không xác định thay vì `(0,0)`.
4. Tài liệu hoá rõ trong `docs/`: `\GeoCircle{id=K,through={A,B,C}}`; quy tắc `radius=\GeoVal{id}` (không bọc ngoặc); `\GeoMarkAngle`/`\GeoMarkRightAngle` tính theo **đơn vị toạ độ**, không phải độ dài tuyệt đối.
5. Dọn kho: xoá `tests/fastgeo.sty` bản cũ và các `texput.log` khỏi cây nguồn (dễ nạp nhầm nếu `TEXINPUTS` đệ quy).
6. Xác nhận cam kết hợp đồng "backend API" cho cả dòng 2.x và lộ trình `fastgeo-draw` (hiện 0.2.0).

## 5. Hướng dẫn `FASTGEO_DIR` (nhiệm vụ 0.3)

Trỏ vào thư mục **gốc** của kho `fastgeo` (chứa `fastgeo.sty`, `fastgeo-draw.sty`), **không** dùng `//` đệ quy:

```bash
export FASTGEO_DIR="D:/1. TexLive Wrapper/Package_Sources/GeoCompute"
```
Trình chạy test (Phase 5) sẽ thêm đường dẫn này vào `TEXINPUTS`; nếu biến thiếu, các test `geo-*` ở trạng thái SKIP.
Luôn in `\GeoVersion` ở đầu mỗi phiên kiểm thử (đã dùng trong S5) để tránh nạp nhầm bản cũ.

## 6. Giới hạn của các spike

- Một máy, một lần chạy; chỉ TeX Live 2025.
- S6 mới xem ảnh một hình; chưa so sánh pixel; chưa thử `\GeoActivatePrintStyles` và các kiểu đơn sắc.
- S4 đo bằng `\pgfmath` (5 chữ số); cài đặt thật bằng `\fp` sẽ chính xác hơn — cần đo lại ở Phase 2.
- Chưa thử hình 3D, `\GeoSweep`, tài liệu dài hàng trăm hình (đã có đo hiệu năng ở rev-005).

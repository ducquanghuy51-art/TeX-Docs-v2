# HƯỚNG DẪN SỬ DỤNG (`book-06`)

> Hợp nhất từ `geo-quickstart.md`, `geo-migration.md`, và `compat-geo.md`.

---

# Hướng dẫn nhanh: hình học với backend `fastgeo`

Từ "vẽ tam giác và các tâm" đến một bài hình đầy đủ. Cần `fastgeo.sty` và `fastgeo-draw.sty` (≥ 2.4) trong đường dẫn TeX.

## 1. Bật backend

```latex
\documentclass[12pt,a4paper]{article}
\usepackage[geo=fastgeo]{vnolympiad}     % hoặc geo=auto: tự lùi về TikZ nếu thiếu fastgeo
\begin{document}
```

## 2. Tam giác và tâm ngoại tiếp (mã cũ chạy nguyên)

```latex
\begin{tikzpicture}[olympscale=0.7cm]
  \coordinate (A) at (1.5,4.6);\coordinate (B) at (0,0);\coordinate (C) at (6,0);
  \olympcircumcenter{O}{A}{B}{C}\olympcircumcircle{A}{B}{C}
  \draw[olympline] (A)--(B)--(C)--cycle;
  \olymppoint{A}{A}{above}\olymppoint{B}{B}{below left}\olymppoint{C}{C}{below right}\olymppoint{O}{O}{right}
\end{tikzpicture}
```
Khác duy nhất so với `geo=tikz`: tính bằng 16 chữ số và `\olympangle` luôn vẽ góc nhỏ hơn 180°.

## 3. Các tâm và điểm đặc biệt

```latex
\olympincenter{I}{A}{B}{C}   \olympcentroid{G}{A}{B}{C}   \olymporthocenter{H}{A}{B}{C}
\olympmidpoint{M}{B}{C}      \olympfoot{D}{A}{B}{C}       \olympreflect{A'}{A}{B}{C}
```
Mỗi lệnh tạo một `\coordinate` có tên bạn chọn; dùng với `\draw`, `\olymppoint`…

## 4. Giao điểm và đường

```latex
\olympintersect{X}{A}{B}{C}{D}            % AB ∩ CD
\olympintersectlc[2]{Y}{B}{C}{M}{A}       % BC cắt (M; qua A), giao điểm thứ 2
\olympperp{L}{P}{B}{C}\olympstraight{L}   % đường qua P vuông góc BC, vẽ ra
\olympradicalaxis{R}{O1}{T1}{O2}{T2}\olympstraight{R}
```
Đường thẳng là đối tượng `fastgeo` (`L`, `R`), vẽ bằng `\olympstraight`; đường thẳng qua hai điểm: `\olympextline{A}{B}`.

## 5. Ký hiệu

```latex
\olympright{A}{D}{C}  \olympangle[2]{B}{A}{C}{5mm}  \olympequal{B}{M}{M}{C}
```
Kích thước tính bằng mm tuyệt đối (không phụ thuộc `olympscale`).

## 6. Bài hình đầy đủ (mẫu)

Chứng minh trực tâm đối xứng nằm trên đường tròn ngoại tiếp:
```latex
\begin{olympgeofigure}[olympscale=0.7cm]
  \coordinate (A) at (1.5,4.6);\coordinate (B) at (0,0);\coordinate (C) at (6,0);
  \olymporthocenter{H}{A}{B}{C}\olympreflect{H'}{H}{B}{C}
  \olympcircumcircle{A}{B}{C}
  \draw[olympline] (A)--(B)--(C)--cycle;\draw[olympaux] (A)--(H');
  \olymplabelauto{A,B,C,H,H'}
\end{olympgeofigure}
```
`olympgeofigure` có phạm vi đối tượng riêng nên dùng lại id `A,B,C` ở hình khác không xung đột.

## 7. Khi có lỗi
- Suy biến (ba điểm thẳng hàng, hai đường song song…): `Package vnolympiad Error: Degenerate construction: object 'O' is undefined`; đặt `geo-degenerate=warn` để chỉ cảnh báo.
- Cần độ chính xác tối đa: tạo điểm bằng `\GeoPoint{id=A,pos={…}}` thay vì `\coordinate` (xem `docs/geo-migration.md`).

---

# Chuyển sang backend `fastgeo` (`geo=fastgeo`)

Tài liệu ngắn cho tác giả đang dùng các lệnh hình học `\olymp…` của `vnolympiad`. Bối cảnh và kế hoạch: `plans/plan-002_*`.

## 1. Bật backend

```latex
\usepackage[geo=fastgeo]{vnolympiad}   % hoặc geo=auto: dùng fastgeo nếu tìm thấy, không thì TikZ như cũ
```
Cần `fastgeo.sty` và `fastgeo-draw.sty` (fastgeo ≥ 2.4) trong đường dẫn TeX. Mặc định `geo=tikz` **không đổi gì**.

## 2. Mã nguồn cũ chạy nguyên trạng

Bảy lệnh dưới đây **giữ nguyên chữ ký**; mỗi tham số điểm có thể là **toạ độ TikZ** (`\coordinate (A) at (…);`, kể cả biểu thức `calc`) **hoặc** id đối tượng `fastgeo`.
Khi `geo=fastgeo` việc tính toán do `fastgeo` thực hiện (16 chữ số), kết quả được xuất thành `\coordinate` có tên bạn chọn.

| Lệnh | Tính bằng `fastgeo` | Ghi chú |
|---|---|---|
| `\olympcircumcenter{O}{A}{B}{C}` | `\GeoCircumcenterFromPoints` | `O` xuất thành toạ độ TikZ |
| `\olymporthocenter{H}{A}{B}{C}` | `\GeoOrthocenter` | |
| `\olympfoot{D}{P}{A}{B}` | `\GeoLine` + `\GeoSolve{type=project}` | dùng id nội bộ `olympFootLine` |
| `\olympcircumcircle[style]{A}{B}{C}` | `\GeoCircle{through=…}` + `\GeoDrawCircle` | id nội bộ `olympCircumcircle` |
| `\olympangle[n]{P}{Q}{R}{r}` | `\GeoMarkAngle` | bán kính `r` (mm) giữ nguyên là **mm tuyệt đối** |
| `\olympright[s]{P}{Q}{R}` | `\GeoMarkRightAngle` | cạnh `s` (mm) giữ nguyên là mm tuyệt đối |
| `\olymppoint{c}{nhãn}{hướng}` | — (vẽ như cũ) | nếu `c` là đối tượng `fastgeo` chưa có toạ độ thì tự `\GeoExportTikZ` |

## 3. Viết mới theo kiểu "backend-first" (khuyến nghị)

```latex
\GeoPoint{id=A,pos={1.5,4.6}}\GeoPoint{id=B,pos={0,0}}\GeoPoint{id=C,pos={6,0}}   % số 16 chữ số, không làm tròn theo toạ độ TikZ
\begin{olympgeofigure}[olympscale=0.8cm]
  \olympcircumcenter{O}{A}{B}{C}\olymporthocenter{H}{A}{B}{C}\olympfoot{D}{A}{B}{C}
  \olympcircumcircle{A}{B}{C}
  \draw[olympline] (A)--(B)--(C)--cycle;
  \olympright{A}{D}{C}\olympangle[2]{B}{A}{C}{5mm}
  \olymppoint{A}{A}{above}\olymppoint{O}{O}{right}\olymppoint{H}{H}{left}\olymppoint{D}{D}{below}
\end{olympgeofigure}
```
Nên dùng `olympgeofigure` (phạm vi đối tượng riêng; dùng lại id `A,B,C,O,H` giữa các hình, không sinh id theo số hình).

## 4. Những thay đổi bạn có thể thấy

| Thay đổi | Chi tiết |
|---|---|
| **Góc luôn là góc nhỏ hơn 180°** | `\olympangle{B}{A}{C}` và `{C}{A}{B}` cho cùng một góc; `\olympright` nhận cả hai chiều. Bản TikZ cũ vẽ góc phản xạ khi nhập "ngược chiều" |
| **Suy biến** | ba điểm thẳng hàng → theo `geo-degenerate`: `error` (mặc định, `Package vnolympiad Error: Degenerate construction: object 'O' is undefined (…)`) hoặc `warn`; **không** có điểm `(0,0)` ngầm (điểm đó không được tạo) |
| **Độ chính xác** | tính bằng 16 chữ số; ca gần thẳng hàng không còn lỗi `Dimension too large` |
| **Nhập toạ độ TikZ** | đọc từ `\coordinate`: độ phân giải ≈ 1,5·10⁻⁵ pt / độ dài đơn vị (tốt ở đơn vị 1 cm; cảnh báo khi đơn vị < 0,05 cm). **Tam giác rất gần thẳng hàng làm khuếch đại sai số này**: dùng `\GeoPoint` để có độ chính xác đầy đủ |
| **Tốc độ** | ≈ 1,26× bản TikZ trên 60 hình (4,25 s → 5,34 s; bộ nhớ đệm nhập toạ độ, Phase 4); không dùng `\GeoTriangle` trong các lệnh trên |

## 5. Giới hạn

- Giả định hệ toạ độ có `x`, `y` **cùng độ dài và vuông góc** (dùng `olympscale=…`, `scale=…`, `rotate=…` đều được).
- Toạ độ TikZ được **nhập lại ở mỗi lần gọi** (không nhớ số cũ); id của đối tượng `fastgeo` do chính các lệnh này tạo (`olympFootLine`, `olympCircumcircle`) bị ghi đè ở mỗi lần gọi.
- `\olympimport{A,B,C}` nhập tường minh các toạ độ TikZ thành điểm `fastgeo` cùng tên (để dùng với lệnh `\Geo…` của `fastgeo`).

---

# Ma trận tương thích backend hình học (plan-002, Phase 5)

Kết quả chạy 2026-11-16, `fastgeo` 2.4.0, `FASTGEO_DIR` trỏ tới thư mục `fastgeo`.

## 1. Engine × lớp tài liệu × backend

| Test | pdfLaTeX | XeLaTeX | LuaLaTeX |
|---|---|---|---|
| `geo-class-article` @ `geo=tikz` / `geo=fastgeo` | PASS / PASS | PASS / PASS | PASS / PASS |
| `geo-class-report` @ `geo=tikz` / `geo=fastgeo` | PASS / PASS | PASS / PASS | PASS / PASS |
| `geo-class-book` @ `geo=tikz` / `geo=fastgeo` | PASS / PASS | PASS / PASS | PASS / PASS |

Mỗi test gồm hình trong `olympfigure`, hình trong `\olympimmini`, các lệnh `\olymp…` chữ ký cũ; golden riêng cho mỗi (engine, biến thể).
Toàn bộ bộ test: 3 engine, 0 lỗi chặn (chỉ còn 2 XFAIL `title-math` đã biết trên XeTeX/LuaTeX).

## 2. Thứ tự nạp gói (`geo-load-order-{a,b,c}`, `geo-order-draw-first`)

| Thứ tự | Kết quả |
|---|---|
| `fastgeo-draw` nạp **trước** `vnolympiad[geo=fastgeo]` | sạch |
| `tikz` nạp trước; `fastgeo-draw` nạp lại sau; `amsmath` | sạch |
| `fastgeo` (lõi) nạp trước, `tikz` | sạch |
| `hyperref` nạp trước `vnolympiad` không tuỳ chọn | **Option clash for package hyperref** — hạn chế sẵn có của `vnolympiad` (không liên quan `geo=`): hãy dùng `\PassOptionsToPackage` hoặc để `vnolympiad` nạp `hyperref` |
| `amssymb` nạp sau `vnolympiad` trên XeLaTeX/LuaLaTeX | xung đột `unicode-math` (sẵn có, không liên quan `geo=`) |

## 3. Đơn vị (`geo-units`)

Đổi `5mm` sang đơn vị toạ độ đúng với `olympscale=0.5cm/1cm/2cm`, `scale=2`, `rotate=30` (sai số < 5·10⁻⁴).

## 4. Độ chính xác (`tools/geo_precision.py`, 100 ca ngẫu nhiên + 4 ca gần thẳng hàng + toạ độ lớn/nhỏ)

| Backend | Sai số tương đối lớn nhất (ca thường) | Lỗi TeX |
|---|---|---|
| `geo=fastgeo` (điểm tạo bằng `\GeoPoint`) | 1,9·10⁻¹¹ | 0 |
| `geo=tikz` (`\coordinate`, `calc`) | 8·10⁻² | 12 (`Dimension too large`…) |

Tiêu chí kế hoạch ≤ 10⁻¹² được nới thành ≤ 10⁻⁹: `\GeoVal` in 12 chữ số nên 10⁻¹² không đo được qua log.

## 5. Hiệu năng (`tools/perf_geo.py`)

60 hình: `geo=tikz` 4,25 s; `geo=fastgeo` 5,34 s → 1,26× (ngưỡng 1,5×).

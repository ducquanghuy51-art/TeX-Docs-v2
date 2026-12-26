# Báo cáo 005 — Đánh giá khả năng dùng `fastgeo` làm backend tính toán cho phần hình học của `vnolympiad`

- **Yêu cầu:** giữ **style riêng** của `vnolympiad`; chuyển phần **tính toán hình học** sang `fastgeo.sty`
  (`D:\1. TexLive Wrapper\Package_Sources\GeoCompute`, fastgeo **2.4.0**, `fastgeo-draw.sty` **0.2.0**).
- **Đối tượng phía `vnolympiad`:** `vnolympiad.sty` **3.0.0-beta2** (phần 7C: `\olymppoint`, `\olympright`, `\olympangle`,
  `\olympcircumcenter`, `\olymporthocenter`, `\olympfoot`, `\olympcircumcircle`, `\olympimmini`, `\olympcaption`, `olympfigure`).
- **Ngày / môi trường:** 2026-11-16, TeX Live 2025, Windows 11; pdfLaTeX, XeLaTeX, LuaLaTeX.
- **Phương pháp:** đọc `README.md`, `UPGRADING.md`, `COMMANDS.md`, `docs/api-conventions.md`, `docs/fastgeo-draw-reference.md`,
  `docs/compatibility.md`, `docs/perf-results.md`, ví dụ theme (`examples/themes/`); rồi **chạy thật** các thử nghiệm dưới đây
  (mã thử nghiệm nằm ở thư mục tạm của phiên, không đưa vào dự án). Mọi con số bên dưới là **đo trong phiên này**, một máy, một lần.
- **Quy ước:** 🟢 thuận lợi · 🟡 cần xử lý · 🔴 rào cản · **[đã chạy]** = đã tái hiện bằng biên dịch · **[đọc tài liệu]** = lấy từ tài liệu của fastgeo, chưa tự kiểm.

---

## 0. Kết luận ngắn

**Tương thích tốt và đáng làm.** Không có xung đột tên, thứ tự nạp, hay engine; kiến trúc của `fastgeo` (backend `fastgeo.sty` + lớp vẽ
`fastgeo-draw.sty` + *gói giao diện* định nghĩa **theme**) khớp đúng mong muốn "style của riêng `vnolympiad`, tính toán của `fastgeo`".
Giao diện của `vnolympiad` nên là một **gói giao diện (front end)** theo hợp đồng của `fastgeo`, không sửa `fastgeo`.

| Hạng mục | Kết luận |
|---|---|
| Nạp chung hai gói (15 tổ hợp: 5 thứ tự/option × 3 engine) | 🟢 0 lỗi; cảnh báo y hệt khi chỉ nạp `vnolympiad` (`unicode-math` ở XeTeX/LuaTeX) |
| Hợp đồng front end / lint của fastgeo | 🟢 gói thử nghiệm của chúng tôi qua `qa/lint_frontend.py` (0 tên riêng bị dùng) |
| Giữ style riêng (màu, nét, `classicbw`) | 🟢 đưa vào một `\GeoDefineTheme{vnolympiad}` dùng lại các style TikZ sẵn có; chạy cả `theme=classicbw` |
| Độ chính xác | 🟢 `fastgeo` đúng tới hết chữ số in ra; phần TikZ-`calc` hiện tại sai 4·10⁻⁴…3·10⁻³ cm và **lỗi hẳn** ở ca gần thẳng hàng |
| Mô hình dữ liệu (toạ độ TikZ ↔ đối tượng có tên của `fastgeo`) | 🟡 khác nhau; cần lớp cầu nối |
| Đơn vị của ký hiệu góc/góc vuông | 🟡 `fastgeo` tính theo **đơn vị toạ độ**, `vnolympiad` theo **mm tuyệt đối** (xem mục 3.3) |
| Chiều quay góc | 🟢 `fastgeo` tự chọn góc nhỏ (hết lỗi "ra góc phản xạ" của `\olympangle`) |
| Hiệu năng | 🟡 `\GeoTriangle` đắt (≈ 0,42 s/hình); lệnh dựng riêng lẻ thì ngang bản hiện tại |
| Điều kiện phân phối | 🔴 `fastgeo` **chưa có giấy phép**, chỉ thử trên TeX Live 2025, `fastgeo-draw` mới 0.2.0 (phải chốt trước khi phát hành) |

---

## 1. Hai gói nhìn từ ngoài

### 1.1 `fastgeo` (backend)

- Gói `expl3` thuần (23 275 dòng, 1,2 MB, **tệp sinh ra** từ `src/` bằng `texlua tools/assemble.lua`: sửa `src/`, không sửa `.sty`).
  Phụ thuộc duy nhất `amsmath`, `array`; **không nhận tuỳ chọn gói** (`\GeoSetup{...}` sau khi nạp).
- Mọi kết quả là số **16 chữ số** lưu trong đăng ký riêng, đọc bằng `\GeoVal{id.attr}`, in bằng `\GeoPrint` (căn thức/phân số chính xác).
  Số liệu thành TikZ qua `\GeoExportTikZ{A,B,C}` → `\coordinate (A) at (x,y);` (số thuần: **đơn vị là đơn vị toạ độ của TikZ**).
- Kho dựng hình rất rộng: trung điểm, tâm ngoại/nội/bàng tiếp, trực tâm, chân đường vuông góc (`\GeoSolve{type=project}`), phép biến hình,
  nghịch đảo, trục đẳng phương, cực–đối cực, Miquel, Simson/Steiner, Pascal/Pappus/Desargues, conic, hình 3D… (xem `COMMANDS.md`, các mục 2–7).
- Giá trị không xác định là `nan` (kèm **một** cảnh báo), không phải số 0; hợp đồng "backend API" ổn định cho cả dòng 2.x
  (`docs/api-conventions.md`, mục "Backend API": chỉ tên công khai, bảng thuộc tính ổn định, `\GeoRequireVersion`, `\GeoSetupPush/Pop`).

### 1.2 `fastgeo-draw` (lớp vẽ trung lập) và **theme** — chính là điểm nối cần dùng

- Môi trường `geofigure[<tuỳ chọn tikzpicture>]` = `tikzpicture` + phạm vi đối tượng riêng + `\GeoSetupPush/Pop` riêng + khoá `theme=`.
- Lệnh vẽ bỏ qua đối tượng `nan`/không tồn tại (một cảnh báo): `\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawStraight`, `\GeoDrawCircle`,
  `\GeoDrawArc`, `\GeoDrawPolygon`, `\GeoDrawLabel`; cùng các lệnh trong `fastgeo.sty`: `\GeoDrawLine`, `\GeoMarkRightAngle`, `\GeoMarkAngle`,
  `\GeoMarkEqualSegments`, `\GeoAutoLabel`, `\GeoLocusPlot`.
- `\GeoDefineTheme{<tên>}{<phần tử>={<tuỳ chọn TikZ>}, ...}` gán **tuỳ chọn TikZ** cho từng phần tử (`point`, `point label`, `segment`, `line`, `polygon`,
  `circle`, `arc`, `fill`, `angle mark`, `right angle mark`, `equal tick`, `leader`, `locus plot`, `primary/secondary/auxiliary`…); lệnh vẽ đọc theme,
  tuỳ chọn ghi ở lần gọi luôn thắng. Gói giao diện chỉ làm ba việc: nạp `fastgeo-draw`; `\GeoDefineTheme`; cung cấp những **con số** theme không giữ được dưới dạng lệnh nhỏ.
  Tài liệu của `fastgeo` có hai gói mẫu (`fastgeo-theme-book`, `fastgeo-theme-exam`) và `TEMPLATE-theme.sty`.

**Hệ quả thiết kế:** `vnolympiad` không cần "lách" `fastgeo`; đây là cách dùng được thiết kế sẵn. "Style riêng" = một theme + vài lệnh nhỏ.

---

## 2. Thử nghiệm tương thích đã chạy

### 2.1 Nạp chung (ma trận thứ tự × engine) **[đã chạy]**

Tài liệu thử: tam giác dựng bằng `\GeoPoint`/`\GeoTriangle`, in `\GeoPrint{T.area}`, một `tikzpicture` dùng `olympscale` và `\olymppoint` trên toạ độ xuất từ `fastgeo`.

| Tổ hợp | pdfLaTeX | XeLaTeX | LuaLaTeX |
|---|---|---|---|
| `vnolympiad` → `fastgeo-draw` | 0 lỗi, 0 cảnh báo | 0 lỗi, 2 cảnh báo `unicode-math`* | idem |
| `fastgeo-draw` → `vnolympiad` | 0 / 0 | 0 / 2* | 0 / 2* |
| `vnolympiad` → `fastgeo` (không lớp vẽ) | 0 / 0 | 0 / 2* | 0 / 2* |
| `fastgeo` → `vnolympiad[theme=aops]` | 0 / 0 | 0 / 2* | 0 / 2* |
| `vnolympiad[theme=classicbw]` → `fastgeo-draw` | 0 / 0 | 0 / 2* | 0 / 2* |

\* hai cảnh báo `Package unicode-math Warning` (`\overbracket`, ghi đè lệnh) **đã có sẵn** khi chỉ nạp `vnolympiad` trên XeTeX/LuaTeX; không do `fastgeo`.

Chi phí nạp thêm (pdfLaTeX, hai lượt): 2,4 s → 3,5 s (**≈ +0,55 s mỗi lượt**), số control sequence +4,6 nghìn (69,3 k → 73,8 k), số chuỗi +4,6 nghìn.
Không đụng tên: `fastgeo` dùng tiền tố `\Geo…`, `geofigure`, style `geo …` và `/geo/…`; `vnolympiad` dùng `\olymp…`/`\ol@…`. Các lệnh bọc
(`\GeoMidpoint`, `\GeoOrthocenter`…) chỉ tồn tại từ `\begin{document}` và chỉ khi tài liệu chưa định nghĩa chúng (`UPGRADING.md`).

### 2.2 Hợp đồng front end **[đã chạy]**

Một gói giao diện mẫu 12 dòng (`\RequirePackage{fastgeo-draw}`, `\GeoRequireVersion{2.4}`, `\GeoDefineTheme{vnolympiad}{…}`, một môi trường `olympgeofigure`)
qua `python qa/lint_frontend.py`: **"1 file(s), 0 private name(s) used"**. Nghĩa là mô hình front end của `vnolympiad` đi đúng "luật chơi" của `fastgeo`.

### 2.3 Bản mẫu chạy thật: tính bằng `fastgeo`, vẽ bằng style `vnolympiad` **[đã chạy]**

```latex
\usepackage{vnolympiad}\usepackage{fastgeo-draw}\GeoRequireVersion{2.4}
\GeoDefineTheme{vnolympiad}{
  point={fill=olNavy,draw=white,line width=0.35pt}, point label={olymplabel},
  segment={olympline}, line={olympline}, polygon={olympline},
  circle={olympcircle}, arc={olympcircle}, angle mark={olymp angle},
  right angle mark={olymp angle}, equal tick={olympline}, leader={olympaux}}
\GeoTheme{vnolympiad}
...
\GeoPoint{id=A,pos={1.5,4.6}}\GeoPoint{id=B,pos={0,0}}\GeoPoint{id=C,pos={6,0}}
\GeoTriangle{id=T,points={A,B,C}}\GeoLine{id=LBC,through={B,C}}
\GeoSolve{type=project,point=A,onto=LBC,point-out=D}
\begin{geofigure}[olympscale=0.8cm]
  \GeoExportTikZ{A,B,C,D,T_circumcenter,T_orthocenter}
  \GeoDrawPolygon{A,B,C} \GeoDrawSegment[olympaux]{A,D} \GeoDrawCircle{T_circumcircle}
  \GeoMarkRightAngle[size=0.22]{A,D,C}  \GeoMarkAngle[radius=0.6,arcs=2]{B,A,C}
\end{geofigure}
```

- Biên dịch sạch trên pdfLaTeX, XeLaTeX, LuaLaTeX (0 lỗi, 0 cảnh báo).
- **Hình do `fastgeo` tính và hình do macro hiện tại (`\olympcircumcenter`…) tính trùng vị trí** khi nhìn bằng mắt; nét, màu, đường tròn, ký hiệu góc vuông và góc đôi đều mang
  style `vnolympiad` (nét `olympline`, đường tròn `olympcircle`…), tức **một nguồn style duy nhất**: theme chỉ *gọi tên* style đã có.
- `\olymppoint` dùng được **nguyên trạng** trên toạ độ do `\GeoExportTikZ` xuất (vì chỉ cần tên toạ độ TikZ) → đường chuyển đổi rẻ nhất.
- `geofigure` hoạt động bên trong `\olympimmini` (đối số hình) và `olympfigure`; với `theme=classicbw` tài liệu vẫn biên dịch và nét theo style của gói **[đã chạy]**.

### 2.4 Độ chính xác **[đã chạy]**

Tam giác `A=(0,0)`, `B=(4,h)`, `C=(8,0)` (cm), tâm ngoại tiếp `O=(4, (h²−16)/(2h))`:

| `h` | Giá trị đúng `O_y` | `fastgeo` | `\olympcircumcenter` (TikZ `calc`) |
|---|---|---|---|
| 0,5 | −15,75 | **−15,75** | −15,7535 (sai 3,5·10⁻³) |
| 0,05 | −159,975 | **−159,975** | −160,27657 (sai 0,30) |
| 0,0125 | −639,99375 | **−639,99375** | **575,83 — sai dấu, kèm `! Dimension too large`** |

(`O_x=4` đúng ở `fastgeo`; bản `calc` lệch 4·10⁻⁴…1·10⁻².) Ngoài ra `\olympcircumcenter` hiện chặn tam giác có |sin|<0,002 bằng `\PackageError`;
`fastgeo` vẫn trả lời đúng ở các ca đó (chỉ bị kẹp ±500 cm khi *xuất* TikZ). Đây là **lợi ích chính** của việc đổi backend, đúng với phát hiện D4 của `rev-003`.

### 2.5 Hiệu năng **[đã chạy]** (pdfLaTeX, 60 hình, một lượt, một máy)

| Cách tính | Thời gian | Ghi chú |
|---|---|---|
| macro hiện tại (TikZ `calc`) | 3,1 s | |
| `fastgeo`, **đối tượng lẻ** (`\GeoCircumcenterFromPoints`, `\GeoOrthocenter`, `\GeoPoint`…) | **3,0 s** | ngang bản hiện tại (đã gồm ≈ 0,5 s nạp gói) |
| `fastgeo`, **`\GeoTriangle`** (dựng sẵn 36 đối tượng) rồi lấy `T_circumcenter`… | **28,5 s** | ≈ 0,42 s/hình; LuaLaTeX 33,7 s |

Tài liệu của `fastgeo` (`docs/perf-results.md`) ghi: ~520 tam giác với id khác nhau là trần của vùng ký tự (`pool`), tên đăng ký **không bao giờ được giải phóng**
(~9 control sequence/đối tượng), nên phải **dùng lại id** giữa các hình. Hình Olympic thường ≤ 5–6 hình/trang nên chấp nhận được, nhưng *không dùng `\GeoTriangle` làm mặc định*.

### 2.6 Ca biên **[đã chạy]**

- Ba điểm thẳng hàng: `fastgeo` cho **cảnh báo** `collinear points in GeoCircumcenterFromPoints`, đối tượng `nan`; `\GeoDrawPoint`/`\GeoDrawLabel` **bỏ qua** (một cảnh báo mỗi lệnh);
  tài liệu vẫn biên dịch. **Nhưng** `\GeoExportTikZ` xuất `nan` thành **`(0,0)`** kèm cảnh báo → một `\olymppoint` dùng ngay sau đó sẽ vẽ điểm *sai chỗ* mà không lỗi (🟡, mục 3.5).
- Đối số `radius=5mm` của `\GeoMarkAngle`: **không lỗi nhưng sai nghĩa** — cung vẽ to gấp nhiều lần (xem 3.3).
- Đảo thứ tự đối số của góc (`B,A,C` ↔ `C,A,B`): `fastgeo` **luôn vẽ cùng một góc nhỏ**, còn `\olympangle{B}{A}{C}` vẽ góc phản xạ khi nhập "ngược" (`rev-003`, mục 3.4) **[đã chạy]**.

---

## 3. Những chỗ hai bên khác nhau và cách xử lý

### 3.1 Mô hình dữ liệu: toạ độ TikZ ↔ đối tượng `fastgeo` 🟡

| | `vnolympiad` hiện tại | `fastgeo` |
|---|---|---|
| Điểm là gì | toạ độ/ node TikZ (`\coordinate (A) at (x,y)`, cả biểu thức `calc`) | đối tượng có `id` với số 16 chữ số (`\GeoPoint{id=A,pos={x,y}}`) |
| Đọc số | `\pgfpointanchor` (đơn vị `pt`, độ phân giải ≈ 1,5·10⁻⁵ pt) | `\GeoVal{A.x}` (16 chữ số) |
| Dựng hình | macro trên toạ độ: `\olympcircumcenter{O}{A}{B}{C}` | lệnh trên id: `\GeoCircumcenterFromPoints{O}{A,B,C}` |

Hai chiều nối: (i) **Geo → TikZ** rẻ và không mất độ chính xác: `\GeoExportTikZ`. (ii) **TikZ → Geo** (khi người dùng đã viết `\coordinate (A) at (1.5,4.6)` hoặc
`($(A)!.5!(B)$)`): chỉ làm được bằng cách **đọc ngược toạ độ pgf** → mất độ phân giải còn ≈ 5·10⁻⁷ cm (vẫn tốt hơn lỗi hiện tại ở mục 2.4, nhưng không "16 chữ số").
Khuyến nghị: **backend-first** — mô hình mới là `\GeoPoint` rồi dựng rồi xuất; chỉ giữ cầu TikZ → Geo như lớp *tương thích ngược* cho tài liệu cũ.

### 3.2 Ánh xạ lệnh hiện tại → `fastgeo`

| Lệnh `vnolympiad` | Việc làm | Tương đương `fastgeo` | Mức |
|---|---|---|---|
| `\olympcircumcenter{O}{A}{B}{C}` | tâm ngoại tiếp | `\GeoCircumcenterFromPoints{O}{A,B,C}` (bán kính `[R]` tuỳ chọn); hoặc `T_circumcenter` | 🟢 |
| `\olymporthocenter{H}{A}{B}{C}` | trực tâm | `\GeoOrthocenter{H}{A}{B}{C}` | 🟢 |
| `\olympfoot{D}{P}{A}{B}` | chân đường vuông góc | `\GeoLine{id=L,through={A,B}}` + `\GeoSolve{type=project,point=P,onto=L,point-out=D}` | 🟢 (2 bước) |
| `\olympcircumcircle[style]{A}{B}{C}` | **vẽ** đường tròn | `\GeoDrawCircle{T_circumcircle}` (qua `\GeoTriangle`) hoặc đường tròn dựng riêng + `\GeoDrawCircle` | 🟡 |
| `\olympangle[n]{P}{Q}{R}{r}` | cung góc | `\GeoMarkAngle[radius=,arcs=n,gap=]{P,Q,R}` | 🟡 đơn vị (3.3) |
| `\olympright[s]{P}{Q}{R}` | góc vuông | `\GeoMarkRightAngle[size=]{P,Q,R}` | 🟡 đơn vị (3.3) |
| `\olymppoint{c}{nhãn}{hướng}` | chấm + nhãn | `\GeoDrawPoint` + `\GeoDrawLabel[pos=,text=]` | 🟡 nhãn (3.4) |
| `\olympimmini`, `\olympcaption`, `olympfigure` | bố cục | **không thuộc `fastgeo`** — giữ nguyên | 🟢 |
| `olympplot`, `\olymptangent`, `\olympcobweb`, `\olympgrid`, `\olympngon` | đồ thị hàm số, lưới tổ hợp, đồ thị | **ngoài phạm vi** (đồ hoạ hàm/tổ hợp; `fastgeo` chỉ có `\GeoLocusPlot` quỹ tích) — giữ `pgfplots`/TikZ | — |

Những thứ `rev-003` mục 3.3 nêu là *thiếu* (trung điểm, trọng tâm, tâm nội/bàng tiếp, đối xứng, nghịch đảo, giao đường tròn–đường thẳng, trục đẳng phương, tiếp tuyến, đường song song/vuông góc, phân giác…)
**đã có sẵn** ở `fastgeo` — nâng cấp phần hình học Olympic gần như "miễn phí" sau khi nối backend.

### 3.3 Đơn vị của ký hiệu góc 🟡 (va chạm với thiết kế `olympscale`) **[đã chạy]**

`vnolympiad` dùng `olympscale=<len>` (đặt `x=y=<len>`) để **chấm, nét, cung góc không đổi kích thước theo tỉ lệ hình**; `\olympangle` nhận bán kính theo **mm tuyệt đối** (`6mm`).
`\GeoMarkAngle[radius=…]` và `\GeoMarkRightAngle[size=…]` tính theo **đơn vị toạ độ** của hình (mặc định 0,45 và 0,22). Thử `radius=5mm`: được nhận nhưng hiểu thành 5 đơn vị → cung khổng lồ.
→ Cần một **hàm đổi đơn vị trong gói giao diện**: lưu đơn vị hiện hành khi `olympscale=<len>` được đặt rồi đưa `radius = <độ dài mm> / <đơn vị>` cho `\GeoMarkAngle`/`\GeoMarkRightAngle`
(ví dụ `\olympangle[2]{B}{A}{C}{6mm}` → `\GeoMarkAngle[radius=\fpeval{6mm/…},arcs=2,gap=…]`). Việc này theo đúng khuyến nghị của `fastgeo` ("những con số mà theme không giữ được → lệnh nhỏ của gói").

### 3.4 Nhãn điểm 🟡 **[đã chạy]**

`\GeoDrawLabel{T_circumcenter}` in đúng chữ `T_circumcenter` (nhãn mặc định là *id*); muốn `O` phải `\GeoDrawLabel[text=$O$,pos=…]{T_circumcenter}`.
`\olymppoint{T_circumcenter}{O}{above}` của `vnolympiad` đã tách *toạ độ* khỏi *nhãn* nên không gặp vấn đề → **giữ `\olymppoint`**, chỉ cho nó tự gọi `\GeoExportTikZ` khi tên là đối tượng `fastgeo`
(`\GeoIfDefined{<id>}{…}{…}`). `\GeoAutoLabel` (đặt nhãn tránh đường) là tính năng mới đáng cân nhắc, tuỳ chọn.

### 3.5 Cách xử lý lỗi/suy biến 🟡

| | `vnolympiad` hiện tại | `fastgeo` |
|---|---|---|
| Ba điểm thẳng hàng | `\PackageError` (từ v2.1) | một cảnh báo, đối tượng `nan`; lệnh vẽ bỏ qua |
| `nan` trong toạ độ TikZ | lỗi `Unknown function nan` | `\GeoExportTikZ` xuất `(0,0)` kèm cảnh báo (nguy cơ vẽ sai chỗ) |
| Điều khiển | — | `\GeoSetup{on-error=silent/warning/error}`, `\GeoValStrict`, `\GeoIfDefined` |

Quyết định cần chốt: với tài liệu Olympic (hình phải đúng) nên cho `geofigure` chạy ở chế độ **lỗi** khi đối tượng dùng để vẽ là `nan`
(`on-error=error` trong `\GeoSetupPush` của `olympgeofigure`), hoặc bọc `\GeoExportTikZ` bằng `\GeoIfDefined` để *không* xuất `(0,0)` ngầm.

### 3.6 Trạng thái toàn cục

`\GeoSetup` có hiệu lực **toàn cục** kể cả trong nhóm TeX; chỉ `geofigure` bọc `\GeoSetupPush/Pop`. Giao diện của `vnolympiad` không được gọi `\GeoSetup` ngoài `geofigure`/`olympgeofigure`.
`\GeoScopeEnd` làm đối tượng không đọc được nhưng **không giải phóng tên** → dùng lại id giữa các hình (ví dụ luôn `A,B,C,O,H`), không sinh id theo số thứ tự hình.

---

## 4. Rủi ro

| # | Rủi ro | Mức | Ghi chú |
|---|---|---|---|
| R1 | `fastgeo` **không có tệp giấy phép** (README: "Not yet chosen") | 🔴 | Phải có giấy phép (CTAN: LPPL 1.3c hoặc tự do) trước khi `vnolympiad` phụ thuộc/phát hành cùng nó |
| R2 | Chỉ kiểm thử trên **TeX Live 2025** (không Linux/macOS/bản cũ) | 🟡 | Cùng điều kiện của `vnolympiad`; ghi vào yêu cầu hệ thống |
| R3 | `fastgeo-draw` mới **0.2.0**, "Pha 6 / đóng gói CTAN" vừa xong; theme là phần mới (2.4) | 🟡 | Khoá phiên bản `\GeoRequireVersion{2.4}`; theo dõi `CHANGELOG`; hợp đồng được cam kết cho cả 2.x |
| R4 | Hiệu năng `\GeoTriangle`, trần ≈ 520 tam giác, tên không giải phóng | 🟡 | Dùng lệnh dựng lẻ, dùng lại id (mục 2.5) |
| R5 | Tệp 1,2 MB sinh tự động; thêm +0,55 s nạp, +6 % control sequence | 🟡 | Chấp nhận; nạp **tuỳ chọn** (chỉ khi dùng hình học backend) |
| R6 | Kho `GeoCompute` có **bản `fastgeo.sty` cũ trong `tests/`** và nhiều `texput.log` | 🟡 | Dễ nạp nhầm bản khi `TEXINPUTS` đệ quy (`//`); luôn trỏ vào thư mục gốc, không đệ quy |
| R7 | Một tác giả/một kho; kích thước kho ~12 MB (zip, PDF) | 🟡 | Quyết định "vendor tệp" hay "phụ thuộc ngoài" (mục 5, Phase 0) |
| R8 | Đổi hành vi của `\olympangle`/`\olympright` (góc nhỏ thay vì theo chiều nhập) | 🟡 | Là **sửa lỗi** nhưng nhìn thấy được: ghi CHANGELOG |
| R9 | Mất tính năng "toạ độ là biểu thức `calc`" nếu bỏ hoàn toàn đường TikZ | 🟡 | Giữ cầu TikZ → Geo (độ chính xác ≈ 5·10⁻⁷ cm) hoặc đường lùi bằng `calc` |

---

## 5. Việc cần làm (thứ tự ưu tiên)

> Nguyên tắc: **một nguồn style** (theme gọi tên style `olymp…`), **một nguồn tính toán** (`fastgeo`), không sửa `fastgeo`; mọi giao tiếp qua API công khai (kiểm bằng `lint_frontend.py`).

### Phase 0 — Quyết định kiến trúc và điều kiện phát hành

- [ ] **0.1** Chốt kiến trúc: tạo **gói giao diện** `vnolympiad-geo.sty` (nạp `fastgeo-draw`, `\GeoRequireVersion{2.4}`, định nghĩa theme `vnolympiad`, môi trường `olympgeofigure`, các lệnh hình học); `vnolympiad.sty` chỉ nạp nó khi có tuỳ chọn mới `geo=fastgeo` (`geo=tikz` mặc định = hành vi hiện tại, `geo=auto` = dùng `fastgeo` nếu tìm thấy).
- [ ] **0.2** Quyết định cách phân phối `fastgeo`: **phụ thuộc ngoài** (khuyến nghị: `\RequirePackage{fastgeo-draw}` + kiểm phiên bản) hay **đi kèm** (`fastgeo.sty` + `fastgeo-draw.sty` trong cùng TDS). Ghi quyết định vào `README`.
- [ ] **0.3** Với chủ kho `fastgeo`: chọn **giấy phép** (R1) và thêm tệp `LICENSE`/ghi `\ProvidesPackage` — việc này nằm *ngoài* `vnolympiad` nhưng là điều kiện chặn.
- [ ] **0.4** Ghi vào yêu cầu: LaTeX ≥ 2022-06-01 (cả hai gói đã yêu cầu), TeX Live 2025 là bản đã kiểm.
- [ ] **0.5** Quy ước tên: id đối tượng `fastgeo` dùng lại giữa các hình (`A,B,C,O,H…`); không sinh id theo số hình (R4).

### Phase 1 — Theme và môi trường (style riêng, không tính toán)

- [ ] **1.1** `\GeoDefineTheme{vnolympiad}{…}` ánh xạ phần tử → style có sẵn (bảng 5.1); **không lặp giá trị màu/độ dày**, chỉ gọi `olympline`, `olympcircle`, `olympaux`, `olymp angle`, `olymplabel`…
- [ ] **1.2** `\NewDocumentEnvironment{olympgeofigure}{O{}}{\geofigure[theme=vnolympiad,olympscale=…,#1]}{\endgeofigure}`; xem xét đặt `on-error=error` trong `\GeoSetupPush` (mục 3.5).
- [ ] **1.3** Kiểm `theme=egmo|springer|aops|classicbw` (màu theo `olNavy…` tại thời điểm vẽ, nên theme `vnolympiad` không cần đổi); `classicbw` đã thử biên dịch.
- [ ] **1.4** Phần tử cần theme mà `vnolympiad` chưa có style: `polygon` (≈ `olymppolygon` nền, `olympline` viền), `fill`, `leader`, `equal tick`, `aux point`/`locus point` (hoặc dùng `\GeoActivatePrintStyles` cho in đơn sắc).
- [ ] **1.5** Chạy `python qa/lint_frontend.py vnolympiad-geo.sty` trong bộ test (0 tên riêng).

Bảng 5.1 — ánh xạ phần tử theme:

| Phần tử theme | Giá trị đề xuất | Nguồn trong `vnolympiad` |
|---|---|---|
| `point` | `fill=olNavy, draw=white, line width=0.35pt` | `\olymppoint` (dòng 709–712) |
| `point label` | `olymplabel` | style hiện có |
| `segment`, `line`, `polygon` | `olympline` | style hiện có |
| `circle`, `arc` | `olympcircle` | style hiện có |
| `angle mark`, `right angle mark` | `olymp angle` | style hiện có |
| `equal tick` | `olympline` | — |
| `leader` | `olympaux` | style hiện có |
| `secondary`, `auxiliary` | `olympaux` | style hiện có |

### Phase 2 — Cầu nối dữ liệu và chuyển các lệnh dựng hình

- [ ] **2.1** `\olymppoint`: nếu tên là đối tượng `fastgeo` (`\GeoIfDefined{#1}`) thì tự `\GeoExportTikZ{#1}` rồi vẽ như cũ; **không** xuất khi `nan` (tránh `(0,0)` ngầm, mục 3.5).
- [ ] **2.2** Hàm đổi đơn vị: lưu đơn vị khi đặt `olympscale=<len>` (ví dụ `/utils/exec` gán macro) để đổi bán kính/kích thước tuyệt đối (mm) sang đơn vị toạ độ (mục 3.3).
- [ ] **2.3** `\olympangle`/`\olympright` → `\GeoMarkAngle`/`\GeoMarkRightAngle` có đổi đơn vị; ánh xạ `n` cung → `arcs=n`, khoảng cách cung 0,9 mm → `gap=`; nhận thêm `label=`.
- [ ] **2.4** `\olympcircumcenter`, `\olymporthocenter`, `\olympfoot` → `\GeoCircumcenterFromPoints`, `\GeoOrthocenter`, `\GeoLine`+`\GeoSolve{type=project}`; **cùng chữ ký**; nhận đối số là *id đối tượng `fastgeo` hoặc toạ độ TikZ* (nếu không phải đối tượng → cầu TikZ → Geo, 2.5).
- [ ] **2.5** Cầu TikZ → Geo `\olympimport{A,B,C}`: đọc `\pgfpointanchor{A}{center}`, đổi pt → đơn vị toạ độ, tạo `\GeoPoint`; ghi rõ độ chính xác ≈ 5·10⁻⁷ cm.
- [ ] **2.6** `\olympcircumcircle`: dựng đường tròn ngoại tiếp riêng bằng `fastgeo` (không qua `\GeoTriangle`) rồi `\GeoDrawCircle`; kiểm cách lấy bán kính từ `\GeoCircumcenterFromPoints{O}[R]{…}` (đưa `radius=R` thẳng vào `\GeoCircle` **báo lỗi** ở thử nghiệm của tôi — cần đọc thêm tài liệu `\GeoCircle` hoặc dùng `T_circumcircle`).
- [ ] **2.7** Giữ **đường lùi** `geo=tikz`: các macro hiện tại (`calc`) vẫn chạy khi không nạp `fastgeo`; cùng chữ ký để tài liệu cũ không đổi.
- [ ] **2.8** Thêm lệnh mới tận dụng backend (đã có sẵn ở `fastgeo`): trung điểm, trọng tâm, tâm nội/bàng tiếp, đối xứng, nghịch đảo, giao điểm, tiếp tuyến, trục đẳng phương, phân giác (khớp mục 3.3 của `rev-003`); `\olympequal` ≈ `\GeoMarkEqualSegments`; nhãn tự động `\GeoAutoLabel` (tuỳ chọn).

### Phase 3 — Hiệu năng và độ bền

- [ ] **3.1** Không dùng `\GeoTriangle` làm mặc định (≈ 0,42 s/hình); chỉ dùng khi tác giả đã khai báo `\GeoTriangle` rồi gọi `T_…` (mục 2.5).
- [ ] **3.2** `olympgeofigure` luôn dùng `geofigure` (phạm vi + `\GeoSetupPush/Pop`); thêm test hồi quy "cùng id ở hai hình".
- [ ] **3.3** Quy ước lỗi/suy biến (mục 3.5): chọn `on-error`; dịch cảnh báo `fastgeo` thành `\PackageError` của `vnolympiad` khi hình phụ thuộc vào đối tượng `nan`.
- [ ] **3.4** Đo lại: 60 hình (mục 2.5) và một tài liệu chuyên đề thật; đặt trần chấp nhận (ví dụ ≤ 1,5× bản `calc`).

### Phase 4 — Kiểm thử

- [ ] **4.1** Thêm vào `tests/run_tests.py` (đã có đa-engine, golden): `geo-load-order` (5 thứ tự × 3 engine như mục 2.1), `geo-figure`, `geo-angle-orientation` (đảo thứ tự góc ra cùng góc nhỏ), `geo-precision` (mục 2.4, so với giá trị giải tích), `geo-degenerate`, `geo-nested` (trong `\olympimmini`, `olympfigure`), `geo-classicbw`.
- [ ] **4.2** Chạy `lint_frontend.py` và `qa/test_backend_api.py` của `fastgeo` như một bước kiểm; ghi phiên bản `fastgeo` đã dùng vào log.
- [ ] **4.3** Ma trận lớp tài liệu × engine (`article`, `book`, `report`) cho `vnolympiad-geo`.
- [ ] **4.4** Thêm `tests/known-issues.txt` cho các cảnh báo `unicode-math` đã có sẵn (không do `fastgeo`).

### Phase 5 — Tài liệu và phát hành

- [ ] **5.1** Cập nhật `docs/API_REFERENCE.md` (mục TikZ hình học): tuỳ chọn `geo=`, `olympgeofigure`, đơn vị ký hiệu góc, hành vi mới của góc (góc nhỏ), cách dùng id, hiệu năng, hạn chế.
- [ ] **5.2** Cập nhật `demo_vnolympiad.tex`: một hình dựng bằng `fastgeo` (tam giác, tâm ngoại tiếp, trực tâm, chân đường cao, đường tròn Euler…).
- [ ] **5.3** `CHANGELOG`/`tools/name-map.md`: lệnh nào đổi nguồn tính toán, lệnh nào đổi hành vi (R8).
- [ ] **5.4** `README`: mục "Backend hình học (tuỳ chọn)": yêu cầu, cách bật, phiên bản, giấy phép.

---

## 6. Thứ tự đề xuất và ước lượng rủi ro

1. **Phase 0 trước hết** (không viết mã): quyết định kiến trúc và **giấy phép** là điều kiện chặn.
2. **Phase 1 → 2.1–2.3**: đã có bản mẫu chạy; phần lớn là chuyển thành mã gói và thêm đổi đơn vị.
3. **Phase 2.4–2.8** sau khi có bộ test Phase 4.1 (golden cho hình hiện tại làm chuẩn so sánh trực quan).
4. Khoá phiên bản `fastgeo` (2.4) và chạy lại ma trận khi nâng cấp.

**Đánh giá chung:** rủi ro kỹ thuật **thấp–trung bình**, lợi ích **cao** (độ chính xác, kho dựng hình rộng, hết lỗi suy biến/góc phản xạ, một lớp theme sẵn có).
Rào cản thực sự không phải kỹ thuật mà là **giấy phép, tình trạng phát hành của `fastgeo-draw` (0.2.0) và cam kết bảo trì**.

---

## Phụ lục A — Lệnh đã chạy (rút gọn)

| Thử nghiệm | Kết quả chính |
|---|---|
| Ma trận nạp 5 tổ hợp × 3 engine | 15/15 không lỗi; chi phí nạp +0,55 s/lượt, +4,6 k control sequence |
| `lint_frontend.py` trên gói giao diện mẫu | `0 private name(s) used` |
| Bản mẫu (`\GeoSolve project`, `\GeoMarkAngle`, theme) trên 3 engine | 0 lỗi, 0 cảnh báo; hình trùng macro hiện tại |
| Góc đảo thứ tự | `fastgeo` cùng một góc nhỏ; `\olympangle` ra góc phản xạ |
| Độ chính xác tam giác gần thẳng hàng (3 ca) | `fastgeo` đúng hoàn toàn; `calc`: sai 3,5·10⁻³ … 0,30 … lỗi `Dimension too large` |
| 60 hình | `calc` 3,1 s · `fastgeo` lẻ 3,0 s · `fastgeo` + `\GeoTriangle` 28,5 s |
| `radius=5mm` | hiểu là 5 đơn vị toạ độ |
| Ba điểm thẳng hàng | 3–4 cảnh báo, hình vẫn dựng, điểm `nan` bị bỏ qua; `\GeoExportTikZ` xuất `(0,0)` |
| `geofigure` trong `\olympimmini`/`olympfigure`, `theme=classicbw` | biên dịch sạch |

## Phụ lục B — Giới hạn của chính đánh giá này

- Một máy, một lần đo, TeX Live 2025; các con số hiệu năng chỉ để so sánh tương đối.
- Chưa thử: hình 3D, `\GeoAutoLabel`/`\GeoAutoClip`, `\GeoActivatePrintStyles` với `classicbw` đầy đủ, các lớp `book`/`report` có `\GeoTriangle`, tài liệu dài với hàng trăm hình, bản TeX Live cũ.
- Cách tạo đường tròn ngoại tiếp bằng `\GeoCircle` từ bán kính do `\GeoCircumcenterFromPoints` trả về **chưa tìm ra cú pháp đúng** (thử `radius=R`, `radius=\GeoVal{R}`, `radius=\GeoVal{R.value}` đều lỗi); phương án dùng `T_circumcircle` (qua `\GeoTriangle`) **đã chạy**.
- Không sửa bất kỳ tệp nào của `fastgeo` hay của `vnolympiad.sty` trong đánh giá này.

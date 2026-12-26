# Báo cáo 002 — Kiểm toán typography học thuật & thiết kế giao diện (`vnolympiad.sty`)

- **Đối tượng:** bảng màu (dòng 72–85, 1228–1247), chế độ `classicbw` (1249–1346), hộp `tcolorbox` (213–235, 354–380, 704–753, 798–835), header/footer (255–285), trang bìa (1041–1080), `\olympmonograph` (302–335).
- **Phương pháp:** đọc mã, tính tỉ lệ tương phản WCAG từ giá trị RGB khai báo, biên dịch bản mẫu bằng `pdflatex` và xem ảnh trang (bìa chuyên đề, bài toán, hộp *Đánh giá mấu chốt*, định lý).
- **Mức độ:** 🔴 nghiêm trọng · 🟠 đáng kể · 🟡 nhỏ · 🟢 điểm mạnh.
- **Lưu ý trung thực:** các tỉ lệ tương phản dưới đây là **tính tay từ giá trị RGB** (công thức độ chói tương đối WCAG 2.x), mang tính ước lượng ±0,1. Các nhận định về bóng đổ trong hộp ngắt trang được đánh dấu *"cần kiểm chứng"* khi chưa chạy thử đủ ca.

---

## 0. Tóm tắt điều hành

| Hạng mục | Đánh giá |
|---|---|
| Bảng màu mặc định `egmo` | 🟢 Tốt: 4 màu đều đạt tương phản ≥ 6 : 1 trên nền kem |
| Theme `springer`, `aops` | 🟠 Một số màu chữ không đạt 4,5 : 1 |
| `classicbw` | 🟠 Thiếu logic: cả 4 màu thành đen thuần → mất phân biệt ngữ nghĩa, còn vài mảng đen đặc |
| Hộp định lý (thanh viền trái) | 🟢 Thanh lịch, nhất quán, đúng tinh thần "kiến trúc hiện đại" |
| `olympproblem`, `keyestimate` | 🟡 Tốt, nhưng bóng đổ trên hộp `breakable` cần kiểm thử |
| Header/footer | 🟢 Gọn, nhưng một số lỗi nhỏ (thiếu `\markboth`, tên chuyên đề không tự cập nhật theo mục) |
| Trang bìa `\olymptitlepage` | 🟠 Đẹp, nhưng dùng `remember picture` (cần 2 lần biên dịch) và tọa độ cứng |

---

## 1. Bảng màu & cơ chế dự phòng `classicbw`

### 1.1 Bảng màu mặc định (theme `egmo`, dòng 75–79)

| Tên | RGB | Vai trò | Độ chói tương đối L | Tương phản trên `olIvory` (≈ 0,97) |
|---|---|---|---|---|
| `olNavy` | 18,42,78 | tiêu đề, định lý Mệnh đề, viền | ≈ 0,023 | **≈ 13,9 : 1** |
| `olCrimson` | 155,25,40 | Định lý, nhấn, nguồn đề | ≈ 0,078 | **≈ 8,0 : 1** |
| `olTeal` | 0,105,110 | Bổ đề, gợi ý, walkstep | ≈ 0,112 | **≈ 6,3 : 1** |
| `olSlate` | 55,65,81 | chữ phụ, đoạn mô tả | ≈ 0,052 | **≈ 10,0 : 1** |
| `olIvory` | 252,251,247 | nền trang | ≈ 0,97 | — |

🟢 **Điểm mạnh.** Cả bốn màu chữ vượt ngưỡng AA (4,5 : 1) và có bốn vai trò rõ ràng: Navy (cấu trúc) · Crimson (nhấn/Định lý) · Teal (hỗ trợ/Bổ đề/Gợi ý) · Slate (thứ cấp). Phối màu kiểu Oxford/Harvard đúng phong cách chuyên khảo.

🟡 **Hạn chế.** Cả bốn màu đều **tối** (L từ 0,02 đến 0,11) nên khi chuyển sang thang xám, `olNavy` (L* ≈ 16) và `olSlate` (L* ≈ 26) gần như không phân biệt được; `olCrimson` và `olTeal` chênh nhau cũng ít. Đây chính là lý do `classicbw` cần tồn tại, nhưng chưa được thiết kế tốt (xem 1.3).

### 1.2 Hai theme còn lại (dòng 1230–1237)

| Theme | Màu rủi ro | Tương phản ước lượng | Dùng cho |
|---|---|---|---|
| `springer` | `olCrimson` = (166,124,28) vàng nâu | **≈ 3,8 : 1** (< 4,5) | tiêu đề **chữ đậm** của Định lý (dòng 192), nguồn đề `\ol@psrc`, nhãn "Gợi ý" |
| `aops` | `olTeal` = (0,148,133) | **≈ 3,8 : 1** (< 4,5) | chữ đậm Bổ đề, `\walkstep`, tiêu đề "Gợi ý" |
| `aops` | `olCrimson` = (214,64,20) | ≈ 4,6 : 1 | đạt sát ngưỡng |

🟠 Chữ đậm cỡ 11 pt **không** thuộc "chữ lớn" theo WCAG (cần ≥ 14 pt đậm), nên cần ≥ 4,5 : 1. Đề xuất: làm tối `olCrimson` của `springer` còn khoảng (140,100,10) và `olTeal` của `aops` còn khoảng (0,120,108). Hoặc tách hai màu: `olCrimsonText` (dùng cho chữ) và `olCrimsonFill` (dùng cho mảng).

🟡 `olCream` (dòng 668) chỉ được định nghĩa lại cho `springer`/`aops`/`bw` ở dòng 1233, 1237, 1241; ổn.

### 1.3 Logic `classicbw` (dòng 41, 1238–1246, 1250–1346)

Cách làm hiện tại: `\ol@applytheme` đặt **cả bốn màu = đen** (`\definecolor{olNavy}{gray}{0}` …, dòng 1239–1241), rồi khối `\ifol@bw` (97 dòng) ghi đè 8 macro. Các vấn đề:

1. 🔴 **Mất khả năng phân biệt ngữ nghĩa.** Định lý (`dinhly`), Bổ đề, Mệnh đề, Hệ quả (dòng 222–229) khác nhau chủ yếu qua **màu thanh viền** và **màu tiêu đề**; khi cả bốn thành đen, chúng chỉ còn khác bề rộng thanh viền 3 / 2,5 / 2,5 / 2 pt (dòng 223, 225, 227, 229): `bode` và `menhde` **giống hệt nhau** (cùng 2,5 pt). Người đọc bản in đen trắng không thể phân loại bằng mắt, chỉ dựa vào chữ "Bổ đề"/"Mệnh đề".
2. 🟠 **Mảng đen đặc còn sót lại** — trái với mục tiêu "khung viền mảnh, không mảng màu" (comment dòng 1249):
   - `\olympmonograph` (dòng 308): `colback=olNavy` → khối đen đặc.
   - `\ol@secbadge` (dòng 137): ô vuông `fill=olNavy` → đen đặc; tam giác `olCrimson` (dòng 142) cũng đen → **tam giác vô hình** (đen trên đen).
   - `\olymptitlepage`, `\ol@frontbanner`: trong nhánh BW `\ol@frontbanner` đã được thay (dòng 1273) nhưng `\olympmonograph` và huy hiệu mục thì không.
   - `\olympexercises` bản BW đã xử lý (dòng 1286), nhưng `olex4/.style` (dòng 904–909) vẫn `boxed title style colback=olCrimson` → hộp tiêu đề "THỬ THÁCH" đen đặc.
3. 🟠 **Hộp định lý ở BW không "kép"**. Comment dòng 1257 nói "thanh viền trái dày thành nét đôi", nhưng mã dòng 1258–1260 chỉ đặt `boxrule=0.5pt, colframe=black` (khung đơn + thanh viền). Không có nét đôi nào được vẽ.
4. 🟠 **Xám 3 %**: `colback=olCrimson!3!olIvory` (dòng 223) khi `olCrimson`=đen, `olIvory`=trắng cho xám 3 % thay vì trắng hẳn; nền mờ này dễ biến thành chấm ở máy in laser.
5. 🟠 **`hyperref colorlinks=true` luôn bật** (dòng 1351): ở BW, liên kết đen y như chữ thường → mất dấu hiệu nhận biết liên kết. Cần `hidelinks` hoặc gạch chân/ngoặc `[ ]` (nhiều chỗ đã có `[Xem … (tr. N)]`, tốt).
6. 🟡 **`olympconcyclic`, `olympradaxis`, `olympcircle`** (dòng 432–434): ở BW cả ba đều đen; chỉ còn phân biệt bằng kiểu nét (`densely dotted`, `dashdotted`, liền). Chấp nhận được nhưng nên có `olympline`/`olympcircle` khác độ dày.
7. 🟠 **Nhân đôi mã** (xem `rev-001`, mục 5): bảy macro được chép lại, dễ lệch.

**Khuyến nghị thiết kế lại `classicbw`:**
- Dùng **bốn mức xám tách biệt** (ví dụ L* ≈ 0 / 25 / 45 / 60 → `gray 0`, `0.25`, `0.40`, `0.55`) để Định lý, Bổ đề, Mệnh đề, Hệ quả vẫn khác nhau.
- Thêm phân biệt **hình thức** thay vì màu: kiểu nét (liền / chấm / đôi), độ dày thanh viền khác nhau, ký tự đầu tiêu đề (■ ◆ ▲ ○).
- Dùng `pattern` của TikZ (`north east lines`) thay cho nền xám khi cần mảng phân biệt, vì nền xám nhạt dễ mất khi photo.
- Thay `\hypersetup{colorlinks=false, hidelinks}` khi ở chế độ BW.

### 1.4 `\pagecolor{olIvory}` làm mặc định (dòng 80–85)

🟠 Nền kem `(252,251,247)` là mảng phủ toàn trang trong PDF: tăng kích thước tệp rất ít, nhưng (i) khi in màu tốn mực/toner dù rất nhạt, (ii) trang không còn trắng trên màn hình tối. Tuỳ chọn `nopagecolor` đã có (tốt). Đề xuất đảo mặc định: **trắng** cho bản in, `pagecolor=ivory` bật khi cần ấn bản đọc màn hình.

---

## 2. Cấu hình `tcolorbox`: định lý, bổ đề, chứng minh, `olympproblem`

### 2.1 Hộp định lý — khung `olthmbase` (dòng 213–235)

```latex
olthmbase/.style={ enhanced jigsaw, breakable, sharp corners, arc=0pt, outer arc=0pt,
  boxrule=0pt, frame hidden, left=11pt, right=9pt, top=6pt, bottom=6pt,
  before skip=12pt plus 2pt minus 2pt, after skip=12pt plus 2pt minus 2pt }
```

Đánh giá hình học/thị giác:

| Thông số | Giá trị | Nhận xét |
|---|---|---|
| Thanh viền trái | 3 pt (Định lý), 2,5 pt (Bổ đề, Mệnh đề), 2 pt (Hệ quả) | 🟢 Phân cấp trực quan giảm dần theo "tầm quan trọng". Nhưng bước giảm 0,5 pt gần ngưỡng cảm nhận (≈ 0,35 mm); khuyến nghị 3 / 2,5 / 2 / 1,5 hoặc dùng tỉ lệ √2 |
| `left=11pt` so với thanh 3 pt | khoảng cách chữ–thanh ≈ 8 pt | 🟢 Đủ thoáng (≈ 0,7 em ở 11 pt) |
| `right=9pt`, `top=bottom=6pt` | bất đối xứng có chủ ý | 🟢 Hợp lý vì có thanh bên trái |
| `before/after skip = 12pt plus 2 minus 2` | ≈ 0,75 dòng cơ sở | 🟡 Nhỏ hơn `\abovedisplayskip` (10pt plus 3 minus 5 + khoảng tạo bởi hộp). Khoảng cách giữa hộp và đoạn văn **hơi chặt**: với `\linespread{1.18}` (dòng 92) và 11 pt, một dòng ≈ 16 pt; 12 pt chỉ bằng 3/4 dòng |
| `\newtheoremstyle{…}{0pt}{0pt}` | space above/below = 0 | 🟢 Đúng: tránh cộng dồn khoảng cách với `before/after skip` của hộp (tránh lỗi kinh điển "khoảng cách đôi") |

- 🟢 Dùng `\tcolorboxenvironment` bọc môi trường `amsthm` giữ nguyên cơ chế `\newtheorem` và nhãn `\label`/`\ref`; đây là cách đúng.
- 🟠 **`dinhnghia` khác phong cách** (dòng 230–235): khung đóng đầy đủ 0,5 pt `olNavy!40` thay vì thanh trái. Hợp lý để phân biệt "định nghĩa" với "phát biểu", nhưng không dùng `olthmbase`, nên sửa khoảng cách phải làm hai chỗ.
- 🟠 **`breakable` + `enhanced jigsaw`** (dòng 215): cho phép ngắt trang giữa hộp, **phù hợp** với định lý dài, nhưng `\clubpenalty=\widowpenalty=10000` (dòng 97–98) cộng với `\itshape` dày đặc có thể buộc TeX dồn nguyên hộp sang trang mới → khoảng trắng lớn cuối trang. Nên thử `\widowpenalty=5000`.
- 🟡 Định lý dùng chữ nghiêng (`\itshape`) cho toàn nội dung: tốt cho phát biểu ngắn, mệt khi đoạn dài hoặc có nhiều ký hiệu Latin; tiếng Việt có dấu **nghiêng** làm tăng độ khó đọc hơn tiếng Anh. Đề xuất tuỳ chọn `thmbody=upright`.

### 2.2 Chứng minh — `chungminh` (dòng 354–364)

- 🟢 Vạch dọc 0,6 pt `olSlate!35` chạy suốt khối chứng minh, kết thúc bằng ■ `olCrimson`; rất dễ nhận ra khối chứng minh khi dài nhiều trang.
- 🔴 **`\renewtcolorbox{chungminh}` định nghĩa lại hộp** nhưng môi trường `proof` (dòng 243) vẫn là bản cũ **không có vạch dọc**; dòng 250 (`chungminh` bản 1) trở thành mã chết. Hai môi trường chứng minh khác nhau về giao diện: `proof` (nghiêng, không viền) và `chungminh` (hộp). Người dùng gõ `proof` sẽ nhận kết quả khác với `chungminh`.
- 🟠 **`\ol@proofhead` có `\@addpunct{.}`** (dòng 352): hoạt động nhờ `\@addpunct` của amsthm, nhưng ở nhánh `\proofname=Chứng minh` kết quả "*Chứng minh.*" là đúng chuẩn.
- 🟡 `right=0pt` (dòng 358): chữ chạm sát lề phải của vùng chữ; với `\hfill` của `\qed` (đặt ■ sát lề) là cố ý, nhưng đồng nghĩa văn bản chứng minh dài hơn bên trái 11 pt so với đoạn xung quanh. Nên có `leftmargin` đều.
- 🟡 `claim` (dòng 374–380) dùng `enlarge left by=0.5cm, width=\linewidth-0.5cm`: đúng hướng. Với `breakable` bị bỏ (dòng 375: `enhanced`, không có `breakable`): khẳng định dài sẽ **không ngắt trang**, có thể gây Overfull `\vbox`. Nên thêm `breakable`.

### 2.3 `olympproblem` (dòng 704–719)

```latex
colback=white, colframe=olNavy, boxrule=0.6pt,
colbacktitle=olNavy!8, coltitle=olNavy, fonttitle=\small,
toptitle=3.5pt, bottomtitle=3.5pt, lefttitle=9pt, righttitle=9pt,
left=10pt, right=10pt, top=7pt, bottom=7pt,
before skip=14pt plus 2pt minus 2pt, after skip=8pt plus 2pt minus 2pt,
title={\ol@probheader}
```

| Khía cạnh | Nhận xét |
|---|---|
| Tiêu đề chứa số (`BÀI TOÁN 1.1`), nhãn nguồn (khung đỏ), thẻ chủ đề, thang độ khó | 🟢 Cô đọng, đúng phong cách đề thi; ảnh biên dịch cho thấy bố cục cân đối |
| `before skip=14pt` ≠ `after skip=8pt` | 🟠 **Bất đối xứng chưa giải thích**: sau đề bài thường là hộp `motivation`/`chungminh` có skip riêng (8–10 pt) nên có thể cố ý, nhưng không nhất quán với các hộp khác (12/12). Chuẩn hoá bằng một tham số |
| `colback=white` trên nền kem | 🟡 Hộp trắng nổi lên nền kem ivory: **ý định** rõ (nhấn mạnh đề bài), nhưng khi `nopagecolor` thì hộp "mất tương phản nền" |
| Số bài toán dùng chung `olthm` (dòng 708) | 🟢 Đánh số liên thông với định lý (1.1, 1.2, …), thống nhất |
| `\ol@pips` (dòng 677–683): 10 ô vuông cho thang MOHS 0–50 (mỗi ô 5 điểm) | 🟠 `ceil(#1/5)` nên MOHS=1M cũng tô 1 ô; thang này không có chú giải trong tài liệu. Mức 0 → 0 ô. OK nhưng cần chú thích |
| `\ol@stars` sau khi ghi đè (dòng 766–770) | 🟢 Dùng ngôi sao TikZ thay glyph U+2605 mà Latin Modern không có |
| `\fcolorbox` nguồn đề (dòng 697–698) | 🟡 `\strut\ol@psrc` căn theo dòng cơ sở, khung đỏ cao hơn chữ 1–2 pt: nhìn ổn |

### 2.4 `keyestimate` và bóng đổ (dòng 798–809)

- `drop fuzzy shadow=olSlate!55` + `breakable` + `enhanced jigsaw`: 🟠 *cần kiểm chứng.* Bóng đổ của tcolorbox **không được thiết kế để ngắt trang tự nhiên** ở mọi skin; tài liệu tcolorbox lưu ý hạn chế khi kết hợp bóng với hộp `breakable`. Ảnh biên dịch thử cho thấy ca không ngắt trang vẽ đúng (bóng ở cạnh phải và đáy). Cần thêm ca thử hộp bị cắt giữa hai trang.
- 🟡 Bóng 55 % slate với màu Crimson dày 1 pt: nổi bật hơn mọi hộp khác trong gói. Hợp lý vì là "mấu chốt", nhưng là **hộp duy nhất có bóng** → có thể gây cảm giác lạc phong cách. Hoặc dùng cho cả `olympproblem`, hoặc thay bằng viền kép (`borderline`) như phiên bản BW (dòng 1264) vốn **đẹp hơn và nhất quán hơn**.
- 🟡 `\ $\cdot$\ ` trong tiêu đề (dòng 805): nên dùng `\textperiodcentered` để tránh phụ thuộc chế độ toán.
- 🟢 Nhãn nổi `attach boxed title to top left={xshift=12pt,yshift=-2.7mm}`: cùng họ với `postmortem` (dòng 745) và `olex4` (dòng 905); thống nhất tốt. Giá trị `yshift=-2.7mm` (≈ nửa chiều cao nhãn) khá chính xác; không phải số tuỳ tiện.

### 2.5 Các hộp còn lại

| Hộp | Dòng | Nhận xét |
|---|---|---|
| `motivation` | 722–732 | 🟢 Hai đường `borderline west` (0,5 pt tại 0 pt và 2,6 pt) tạo nét đôi mảnh, đẹp; nền `olCream`. 🟡 chỉ có thanh trái, nên khi in xám nền kem gần như biến mất |
| `postmortem` | 742–753 | 🟢 Hộp nhãn nổi, nền `olSlate!4!white`; ít nổi bật hơn phần chính, đúng vai trò "bình luận" |
| `construction` | 817–826 | 🟢 Tiêu đề kép "XÂY DỰNG CẤU HÌNH · mục tiêu", dải `\conbound`/`\conattain`/`\conconclude` màu theo ý nghĩa; 🟡 dải dùng `\colorbox` + `\parbox` (dòng 829) không ngắt dòng được khi nội dung dài |
| `olympfigure` | 501–509 | 🟢 Hai đường kẻ trên/dưới + chú thích đánh số "Hình N." đúng chuẩn học thuật |

---

## 3. Header/footer (`fancyhdr`) và trang bìa

### 3.1 Header/footer (dòng 255–285)

- 🟢 Kiểu `olymp` (header trái: "Chuyên đề N · Phân môn"; phải: tiêu đề rút gọn nghiêng; footer giữa: `── trang ──`) cân đối; kiểu `olfirst` bỏ header cho trang đầu. `\headrule` tuỳ biến dùng `\vskip-\headrulewidth` để không đẩy bố cục (dòng 267).
- 🟠 **Không dùng `\markboth`/`\sectionmark`.** Header **không** hiển thị tên mục hiện tại (`\olympsection` không gọi `\sectionmark`), người đọc chuyên khảo khó định hướng. Ở bản mẫu header luôn là "Chuyên đề 7 · Đại số  |  Bất đẳng thức" ở mọi trang.
- 🟠 **`\headheight=14pt`** (dòng 91) trong khi header dùng `\small` + `\bfseries` + `\linespread{1.18}` → có thể vượt 14 pt và `fancyhdr` sẽ cảnh báo "\headheight is too small" nếu người dùng thêm nội dung; đề xuất 15–16 pt.
- 🟡 `\@ifundefined`-free: macro `\olMonoNo` v.v. đặt bằng `\gdef` ở mức gói (dòng 257–261) rồi chỉ được thiết lập khi gọi `\olympmonograph`. Nếu tài liệu dùng `\olymptitlepage` (dòng 1048) mà không dùng `\olympmonograph`, header sẽ in "Chuyên đề · " với các giá trị trống. Cần `\olympsetmeta{no=,title=,field=}` độc lập.
- 🟡 Footer dùng hai `\rule{1.4cm}{0.4pt}` đầu/cuối: 🟢 tinh tế; nhưng chỉ có **số trang**, không phân biệt trang chẵn/lẻ: ở in hai mặt, chiều gáy sách không được xét. Chuyên khảo thường dùng `[LE,RO]`.
- 🟠 **Trang phần đầu (front matter)** dùng `olfirst` (dòng 1081) → không có header, đúng; nhưng `\olympmainmatter` đặt lại `pagenumbering{arabic}` mà không reset bộ đếm các hộp: ổn vì bộ đếm theo `section`.

### 3.2 `\olympmonograph` (dòng 302–335)

- 🟢 Dải navy trên cùng (chuyên đề + phân môn) + đường kẻ 1,6 pt đỏ + tiêu đề 22/27 pt hoa + đường kẻ trang trí ◆ + tác giả + khung tóm tắt nhãn nổi: **bố cục chuẩn tạp chí học thuật**, ảnh biên dịch cho kết quả gọn và cân.
- 🟠 **Tiêu đề chứa toán hoặc `\ref` gây cảnh báo `hyperref`** (đã kiểm chứng bằng biên dịch). Dòng 305 đẩy nguyên `#2` vào `\hypersetup{pdftitle={#2}}`; với tiêu đề `Bất đẳng thức $\sum a_i^2$ \ref{s}` log báo 6 cảnh báo `Token not allowed in a PDF string` (`math shift`, `\sum@`, `\slimits@`, `subscript`, `superscript`). Cần tham số riêng cho metadata PDF (`\texorpdfstring{}{}`) hoặc khoá `pdftitle=`. (`\MakeUppercase` của LaTeX hiện đại **không** làm hỏng phần toán: đã kiểm chứng, chỉ phần chữ được hoa hoá. Trong ảnh thử, `\sum` hiển thị ở cỡ chữ thường trong tiêu đề 22 pt, vẫn đọc được nhưng không cân đối.)
- 🟠 Tham số 5 (tóm tắt) trong `\parbox`/`tcolorbox`: `\small\linespread{1.12}` đúng, nhưng tiêu đề khung cứng `TÓM TẮT CHUYÊN ĐỀ (ABSTRACT)` không đổi ngôn ngữ được.
- 🟡 `\hypersetup` được gọi **trong** `\olympmonograph` (dòng 305) trong khi `hyperref` nạp ở cuối gói: đúng thứ tự thực thi (khi gọi lệnh thì đã nạp). Nhưng nếu người dùng đặt `\olympmonograph` **trước** `\begin{document}`, hyperref có thể đã khoá `\hypersetup` cho một số khoá (ví dụ `pdfauthor` vẫn được). Nên bọc `\AtBeginDocument`.

### 3.3 `\olymptitlepage` (dòng 1048–1080)

- 🟢 Khung đôi quanh trang (1,1 cm và 1,78 cm cách mép; dày 0,9 / 0,35 pt), ba đường kẻ tỉ lệ vàng 1 : 0,618 : 0,382 (dòng 1042–1046), `\vspace*{\stretch{0.618}}`/`\stretch{1}` phân chia dọc theo tỉ lệ vàng: ý tưởng thiết kế **rất tốt**.
- 🟠 Phụ thuộc `remember picture,overlay` + `current page` (dòng 1051): **cần biên dịch hai lần** và hay lỗi khi bìa nằm trong `\newpage`, `\AtBeginShipout`, hoặc có bước nhúng bằng `\includepdf`. Phương án an toàn hơn: dùng `eso-pic`/`\AddToHook{shipout/background}` hoặc `tcolorbox` `fullwidth`.
- 🟡 Tọa độ cứng 1,1 / 1,78 cm không phụ thuộc `geometry` hay cỡ giấy; đổi sang `letterpaper`/`B5` thì khung vẫn đúng vì tính từ mép trang, nhưng với `\oddsidemargin` lớn hơn có thể cắt vào chữ.
- 🟡 Cỡ tiêu đề 31/37 pt cố định (`\fontsize{31}{37}`): tiêu đề dài (> 40 ký tự) sẽ tràn dòng hoặc xuống 4–5 dòng. Nên dùng `\adjustbox{max width=\linewidth}` hoặc `\resizebox`/`fitting` library.
- 🟡 Nhãn "Phân môn", "Chuyên đề" hard-code tiếng Việt: chưa có cơ chế đa ngôn ngữ.

### 3.4 Mục lục, ký hiệu, tài liệu tham khảo

- 🟢 `\l@section` tuỳ biến (dòng 1092–1101) in đậm Navy, đúng; nhưng 🟠 **chỉ định nghĩa lại `\l@section`**, không `\l@subsection` → mục con `\olympsubsection` có thể lệch kiểu với mục cha.
- 🟡 `\olympsection` (dòng 157–169) **không** gọi `\phantomsection` trước `\refstepcounter` → với `hyperref`, liên kết mục lục có nguy cơ trỏ sai điểm neo; hàm `\olympexercises` (dòng 915) **có** `\phantomsection`: hai hàm thiếu nhất quán. Bản thử không phát sinh cảnh báo "destination" trong log, nên đây là điểm **chưa chứng minh được lỗi**; cần kiểm tra thủ công rằng liên kết mục lục nhảy đúng vị trí tiêu đề trong tài liệu nhiều trang.
- 🟠 `\olympsection` **không** đẩy `\sectionmark` → header không đổi (xem 3.1).

---

## 4. Typography nền tảng (tóm lược các thông số)

| Thông số | Giá trị | Đánh giá |
|---|---|---|
| Lề | 2,5 cm (trái/phải), 2,6 cm (trên/dưới) A4 | 🟠 Dòng rộng 16 cm: với 11 pt ≈ 90 ký tự/dòng, **vượt** khoảng lý tưởng 60–75; nên 2,8–3,0 cm hoặc cỡ 12 pt |
| `\linespread{1.18}` | giãn dòng 18 % | 🟢 Hợp lý cho tiếng Việt vì dấu thanh chồng dấu mũ cần không gian; 🟡 nhưng `\small` trong hộp lại đặt riêng 1,12–1,22 (dòng 329, 729, 751): không nhất quán |
| `\jot=4pt`, display skip | 10 pt plus 3 minus 5 | 🟢 Thoáng, phù hợp công thức Olympic nhiều dòng; 🟡 chỉ vá `\normalsize` (dòng 102), **không** vá `\small`, `\footnotesize` |
| `\parskip=0pt plus 0.4pt`, `\parindent=1.4em` | đoạn thụt đầu dòng | 🟢 Chuẩn sách; 🟡 `1.4em` hơi nhỏ so với 1,5 em kinh điển |
| Phông | Latin Modern + T5 | 🟢 Mã hoá đủ dấu Việt; 🟡 Latin Modern chữ đậm tiếng Việt khá nặng |
| `microtype tracking` | pdfTeX | 🟢 Dùng đúng chỗ (tiêu đề hoa) |

---

## 5. Danh sách phát hiện (tổng hợp)

| # | Mức | Dòng | Phát hiện | Khuyến nghị |
|---|---|---|---|---|
| U1 | 🔴 | 1238–1246 | `classicbw`: 4 màu → đen, `bode`/`menhde` hệt nhau | 4 mức xám + phân biệt hình thức |
| U2 | 🟠 | 137, 142, 308, 904–909 | Mảng đen đặc, tam giác huy hiệu vô hình ở BW | Thay bằng viền/hatch ở BW |
| U3 | 🟠 | 1230–1237 | `springer` crimson, `aops` teal dưới 4,5 : 1 | Làm tối màu chữ |
| U4 | 🔴 | 243 vs 354 | `proof` và `chungminh` hai giao diện khác nhau | Hợp nhất, `proof` là bí danh của `chungminh` |
| U5 | 🟠 | 374–380 | `claim` không `breakable` | Thêm `breakable` |
| U6 | 🟠 | 305, 1049 | Tiêu đề có toán/`\ref` → 6 cảnh báo `hyperref` ở `pdftitle` (đã kiểm chứng) | Tham số metadata riêng / `\texorpdfstring` |
| U14 | 🟡 | 54 | `mathrsfs` chỉ có cỡ 5/7/10 pt → `Font shape U/rsfs/m/n in size <22> not available` (đã kiểm chứng) | Dùng `\mathcal`/`rsfso`, hoặc tắt cảnh báo |
| U7 | 🟠 | 157–181 | `\olympsection` thiếu `\sectionmark` (header tĩnh: đã thấy trong ảnh thử); `\phantomsection` chưa chứng minh được lỗi | Thêm cả hai |
| U8 | 🟠 | 1051 | Bìa dùng `remember picture` | `eso-pic` hoặc hook shipout |
| U9 | 🟡 | 801 | Bóng đổ chỉ có ở `keyestimate`; chưa thử ngắt trang | Đồng nhất hoặc bỏ bóng; thêm test ngắt trang |
| U10 | 🟡 | 91 | `headheight=14pt` sát giới hạn | 15–16 pt |
| U11 | 🟡 | 90 | Dòng 16 cm quá dài ở 11 pt | Lề 2,8–3 cm hoặc 12 pt |
| U12 | 🟡 | 1092 | Chỉ tuỳ biến `\l@section`, thiếu `\l@subsection` | Bổ sung |
| U13 | 🟡 | 1351 | `colorlinks` luôn bật kể cả BW | `hidelinks` khi `classicbw` |

*Tiếp theo:* `rev-003` (tính năng Toán/đồ hoạ Olympic).

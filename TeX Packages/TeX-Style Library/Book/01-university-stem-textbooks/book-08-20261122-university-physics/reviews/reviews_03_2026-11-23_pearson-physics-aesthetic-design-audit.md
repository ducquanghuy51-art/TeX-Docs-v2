> **LỖI THỜI (đánh dấu ngày 2026-11-27, plan-004 Phase 8).** Tài liệu này mô tả mã tại thời điểm viết. Một số kết luận đã bị `reviews/reviews_04_2026-11-27_forensic-qa-audit.md` bác bỏ, và mã đã đổi nhiều sau plan-004. Không dùng để đánh giá trạng thái hiện tại.

> ⛔ **KHÔNG ĐƯỢC DUYỆT — KHÔNG THỰC THI.** Đề xuất trong tài liệu này (đầu vào của plan-003) không được áp dụng; mã tương ứng đã hoàn tác ngày 2026-11-27 (ADR-008).

# THẨM ĐỊNH THẨM MỸ & VI BỐ CỤC (AESTHETIC & TYPOGRAPHIC DESIGN AUDIT)

- **Gói mục tiêu:** `pearson_physics_tokens.sty`, `pearson_physics_components.sty`, `pearson_physics_vectors.sty`, `pearson_physics_pages.sty` (v1.0 — 2026/11/22)
- **Ngày thẩm định:** 2026-11-23
- **Chuẩn tham chiếu:** Biên tập sách giáo khoa khoa học – kỹ thuật quốc tế (Springer / Princeton University Press / Pearson University Physics / Swiss Grid)
- **Phạm vi kiểm tra:** Đọc trọn vẹn 4 tệp `.sty` từ dòng 1 đến `\endinput` (lưu ý: tệp `pearson_physics_components (1).sty` trùng khớp 100% nội dung và cần dọn bỏ khỏi workspace để tránh nạp nhầm).

---

## 1. Macro-Typography, Margins & Vertical Rhythm (Bố cục Trang, Lề & Nhịp điệu Khoảng trắng)

### Điểm đạt được
- Thiết lập kích thước trang `210mm × 275mm` với `inner=48pt`, `outer=52pt` (`pearson_physics_tokens.sty`, dòng 61–77) giữ bề rộng vùng văn bản đạt `~174.86mm`, khớp chính xác với các băng sơ đồ `174mm` và cột bài tập `54mm`.
- Hệ lưới đường cơ sở `\PTGrid = 4.5pt` và `\PTGridLine = 13.5pt` (`tokens.sty`, dòng 124–125) là tư duy kiến trúc tốt.

### Các lỗi nghiêm trọng làm gãy nhịp trang
1. **Thiếu `microtype` trên nhánh xuất bản Unicode (XeTeX/LuaTeX):** Trong `tokens.sty` (dòng 24–49), `\RequirePackage{microtype}` chỉ được nạp ở nhánh dự phòng `\ifPDFTeX` (dòng 29) mà hoàn toàn vắng mặt ở nhánh `\else` dành cho XeLaTeX/LuaLaTeX. Hậu quả là bản in xuất bản dùng `EB Garamond` không có optical margin protrusion (lệch thị giác ở dấu gạch nối, dấu phẩy, dấu chấm tại mép phải căn đều hai bên).
2. **Mất cân đối `x-height` giữa Serif và Sans:** `EBGaramond` được phóng `Scale=1.1` (`tokens.sty`, dòng 37), nhưng `SourceSansPro` (dòng 42–46) không có `Scale=MatchLowercase` hay hệ số co tương ứng. Vì `Source Sans Pro` vốn có `x-height` lớn (`~0.486 em`), khi đứng cạnh `EB Garamond` (sau scale vẫn chỉ `~0.44 em`), chữ Sans trông thô và lớn hơn chữ Serif khoảng `10%–12%` ở cùng cỡ danh nghĩa `10pt`.
3. **Lỗi "Double Vertical Skip" phá vỡ lưới `4.5pt` trên toàn bộ hộp `tcolorbox`:** Các môi trường `PCCautionFrame` (`components.sty`, dòng 35–43), `PCStrategyFrame` (dòng 58–67), `PCTYUFrame` (dòng 136–144) và `PCFrontierFrame` (dòng 197–206) đều **không khai báo** `before skip=0pt, after skip=0pt`. `tcolorbox` mặc định tự cộng thêm `\medskipamount` (`6pt ± 2pt`) bên ngoài khung, chồng lên `\vspace{\PCCalloutGap}` (`13.5pt`) trong các macro bọc `\CautionBox`, `\StrategyBox`, `\TestYourUnderstanding`. Tổng khoảng trống thực tế phình lên `~19.5pt–21.5pt`, vừa lệch nhịp `4.5pt`, vừa tạo khoảng hở thừa ngay cả khi hộp nằm ở đầu trang mới.
4. **Thông số `geometry` dọc chật chội và lệch bội số lưới:** `headheight=12pt`, `headsep=10pt`, `footskip=18pt`, `top=38pt`, `bottom=40pt` (`tokens.sty`, dòng 61–77). `headsep=10pt` quá sát đường kẻ đầu trang `headrule`, trong khi không một giá trị nào (`38`, `40`, `10`, `12`) chia hết cho `\PTGrid = 4.5pt`.
5. **Thiếu kiểm soát mồ côi/góa phụ (Widow/Orphan) và chuẩn đoạn văn:** Khối `\AtBeginDocument` (`tokens.sty`, dòng 130–135) bỏ trống `\clubpenalty`, `\widowpenalty`, `\displaywidowpenalty`, `\parindent` và `\parskip`. Tệ hơn, `\PGRow` (`tokens.sty`, dòng 165–179) nhốt toàn bộ đoạn văn vào `minipage[t]` (nơi LaTeX tự reset `\parindent=0pt` và `\parskip=0pt`), khiến các đoạn văn nối tiếp bên trong `\BodyRow` dính bết thành một khối tường chữ không thụt đầu dòng và không có khe ngăn cách.
6. **Gói thừa chưa sử dụng:** `\RequirePackage{setspace}` (`tokens.sty`, dòng 16) được nạp nhưng không dùng bất kỳ lệnh nào.

---

## 2. Structural Hierarchy: Covers, Chapter Openers, Sections & Subsections (Phân cấp Tiêu đề)

### Các lỗi phân cấp nghiêm trọng
1. **`\SectionHead` thiếu `\noindent` và không ghi dấu Running Header:** Trong `pearson_physics_pages.sty` (dòng 19–24), tiêu đề mục không có `\noindent` nên sẽ bị thụt vào nếu đứng sau đoạn văn có `\parindent > 0`, đồng thời không gọi `\markright{#1\quad #2}` khiến Running Header trên mọi trang nội dung bị trống rỗng hoặc kẹt ở tiêu đề cũ.
2. **Xung đột cấp bậc giữa `Example` và `Section`:** Trong `components.sty` (dòng 111–112), `\WorkedExample` đặt tiêu đề `Example #1` ở cỡ `\PTSizeSection` (`15.5pt` Bold) — **bằng đúng cỡ tiêu đề mục lớn `1.1`, `1.2`** (`pages.sty`, dòng 22). Trong thiết kế biên tập, ví dụ minh họa là thành phần con thuộc mục; dùng cùng kích thước `15.5pt` làm phẳng hoàn toàn hệ thống phân cấp thị giác.
3. **Vắng mặt cấp tiêu đề phụ (`\SubsectionHead`):** Bộ đặc tả có rõ cấp tiểu mục `Idealised Models`, `Time`, `Length`, `Mass`, `Unit Prefixes` ở cỡ `11.2pt` Sans Bold, nhưng cả 4 tệp `.sty` chưa định nghĩa macro cho cấp độ này.
4. **Mục lục `DetailedContents` mất phân cấp Chương vs. Mục và không có khe sub-column:**
   - Trong `pages.sty` (dòng 43–48), `\TOCRow` đặt 3 `minipage` có tổng chiều rộng `0.14 + 0.72 + 0.14 = 1.00\linewidth` với `0pt` khe hở. Các mã dài như `*12.7` hoặc dòng tiêu đề chạm sát chữ số trang.
   - `\TOCChapter` (dòng 53–56) gọi lại `\TOCRow` nên dùng cùng cỡ `8.5pt` (`\PTSizeCaption`) với `\TOCSection` (dòng 57–59), chỉ khác chữ in hoa đậm.
   - `\TOCPart` (dòng 49–52) thiếu đường kẻ ngăn cách `1.2pt` navy, thiếu khoảng cách trên (`\addvspace`) và dùng thủ thuật `\vspace*{-1.2pt}` thiếu sạch sẽ.
5. **Trang `ChapterOpenerKit` lệch tâm quang học và thiếu tiêu đề chương chuẩn hóa:**
   - Trong `components.sty` (dòng 289–303), ô số chương `125pt × 150pt` có cung bo khổng lồ `R = 110pt` ở góc trong dưới, làm trọng tâm thị giác của mảng xám dịch mạnh lên trên và ra mép ngoài. Việc đặt chữ số `70pt` tại tâm hình học `(0.5W, 0.5H)` khiến chân số `1`/`2` áp sát đường cung cắt, trông chật và lệch tâm.
   - Đường viền `draw=PTBoxBorder, line width=0.5pt` bọc kín cả 4 cạnh của tab số chương tạo viền xanh mảnh thừa thãi dọc theo mép ngoài cùng của khung ảnh Hero.
   - Cột `ChapterOpenerSidebar` (dòng 262–272) trộn dấu `?` cỡ `15.5pt` cùng dòng với câu hỏi `8.5pt` (leading `10pt`), làm dòng đầu bị đội cao bất thường; danh sách `LEARNING GOALS` dùng `EB Garamond` thay vì Sans-serif như đặc tả.
6. **Tiêu đề trang `ChapterSummary` đơn điệu và gãy ở trang thứ 2:** `CHAPTER #1 / SUMMARY` (`pages.sty`, dòng 108) dồn trên một dòng `24pt` thay vì phân tầng nhãn `CHAPTER #1` (nhỏ, tracked) trên `SUMMARY` (`24pt`). Nghiêm trọng hơn, dòng 106 dùng `\AddToShipoutPictureBG*` (có dấu sao `*`), nên nếu trang Summary tràn sang trang 2 thì nền kem biến mất đột ngột.

---

## 3. Callout Environments: Theorems, Lemmas, Definitions, Examples & Warnings (Hộp Lý thuyết & Ví dụ)

1. **Mã chết (`Dead Code`) trên thanh tiêu đề `tcolorbox`:** Cả `PCStrategyFrame` (`components.sty`, dòng 63) và `PCFrontierFrame` (dòng 202) đều khai báo `boxed title style={arc=0pt, boxrule=0pt, top=4.5pt, bottom=4.5pt, left=10pt, right=10pt}` nhưng **không hề bật** chế độ `attach boxed title to ...`. Trong `tcolorbox`, `boxed title style` hoàn toàn bị bỏ qua khi tiêu đề là dải ngang chuẩn; kết quả là thanh tiêu đề rơi về đệm mặc định chật chội của `tcolorbox` (`toptitle=0pt, bottomtitle=0pt`, chỉ có `boxsep=1mm`).
2. **Bất nhất khoảng cách đoạn giữa `StrategyBox` 1 cột và 2 cột:** `PCStrategyFrame` đặt `before upper={\setlength{\parindent}{0pt}\setlength{\parskip}{4.5pt}}` (`components.sty`, dòng 66). Ở chế độ 1 cột, 4 bước `IDENTIFY / SET UP / EXECUTE / EVALUATE` cách nhau `4.5pt`; nhưng ở chế độ 2 cột (`#1=2`, dòng 74–82), hai khối `minipage[t]` tự động xóa `\parskip` về `0pt`, khiến các bước dính sát vào nhau.
3. **Thẩm mỹ hộp `CautionBox` nặng kiểu "kẹp bánh mì":** Hai đường kẻ ngang `1.5pt` đậm màu đỏ cam `#E03C1F` trên/dưới (`components.sty`, dòng 38–39) kết hợp `width=\PGMainW` cố định vừa tạo cảm giác nặng nề, vừa dễ gây tràn khung nếu đặt trong cột hẹp hơn. Chuyển sang thanh nhấn trái `2.5pt` (`borderline west`) + đường mảnh trên/dưới `0.5pt` nhẹ nhàng giúp hiện đại hơn hẳn chuẩn sách giáo khoa thập niên 2000.
4. **`WorkedExample` có 4 khuyết điểm cấu trúc (`components.sty`, dòng 105–129):**
   - Không có `\nobreak` giữa đường kẻ `1.2pt`, hàng tiêu đề và thân 2 cột $\rightarrow$ rủi ro mồ côi tiêu đề ở cuối trang.
   - Huy hiệu `(MP)` chỉ là chữ thường `(MP)`, thiếu dáng hình học badge tinh tế.
   - Bên trong `minipage` lời giải bên phải (dòng 119–124), `\parskip=0pt` khiến `IDENTIFY AND SET UP:`, `EXECUTE:`, `EVALUATE:` dính liền thành một khối dày đặc.
   - Macro `\cancelunit` (dòng 99–104) vẽ nét gạch bán kính cố định `0.55em` từ tâm node; với đơn vị dài như `km/h` hay `min`, gạch chỉ chém qua đúng chữ cái ở giữa thay vì chéo toàn bộ đơn vị.
5. **`FrontiersSidebar` quá chật ở cụm tên tác giả:** Với cột lề `\PGMarginW ≈ 54mm`, trừ đệm trái/phải `20pt` (`~7mm`) chỉ còn `~47mm` lòng trong. Dòng 211–220 chia `0.38\linewidth` (`17.8mm`) cho ảnh + `0.04` khe + `0.58\linewidth` (`27.2mm`) cho tên `MICHAEL TOBAR` ở cỡ `10pt` in hoa đậm $\rightarrow$ gần như chắc chắn vỡ dòng xấu hoặc tràn lề (`Overfull \hbox`).
6. **`KeyTermsBlock` thiếu cấu trúc 2 tiểu cột như cam kết:** Comment dòng 117 (`pages.sty`) ghi `(two sub-columns)`, nhưng mã thực thi dòng 123–134 chỉ đổ thẳng `#1` vào 1 cột đơn trên nền kem phẳng không viền, trông rời rạc bên cạnh cột đáp án bên phải.

---

## 4. Color Palette, Contrast & Grayscale Print Resilience (Hệ màu & Chế độ In Trắng Đen)

### Đánh giá sắc độ & hài hòa
- **Điểm cộng:** Đã tách `PTVermilion` (`#E03C1F`) khỏi `PTVermilionText` (`#C8321A`) để đảm bảo độ tương phản WCAG `≥ 4.5:1` cho chữ nhỏ (`tokens.sty`, dòng 89–90).
- **Sắc độ cần tinh chỉnh:**
  - `PTSummaryCream` `#FDF7D5` (`tokens.sty`, dòng 82) có độ bão hòa vàng quá gắt (`S ≈ 16%`), khi in hoặc xem trên màn hình trông giống giấy ghi chú màu vàng chanh thay vì giấy kem xuất bản tinh tế (`#FAF6E6`).
  - `PTInk` `#1A1A1A` (`tokens.sty`, dòng 97) khi in laser/offset trên nét thanh mỏng của `EB Garamond` có thể bị rỗ tram nhẹ; hạ về `#14171A` (than đậm sâu) cho độ sắc nét biên chữ tốt hơn mà vẫn dịu hơn `#000000`.
  - `PTHeroGrey` `#EEF1F4` (`tokens.sty`, dòng 102) quá nhạt so với nền trắng (`1.12:1`), khiến tab số chương gần như mất hình khối khi ảnh Hero có bầu trời sáng; nâng nhẹ lên `#E4E9EE` giữ độ tách khối rõ ràng mà vẫn bảo toàn độ tương phản cho chữ số đỏ cam.

### Kiểm định độ bền khi in Trắng Đen (Grayscale Print Resilience)
Quy đổi độ chói tương đối (Rec. 709 Luminance $Y$):
- `PTIceCyan` `#EBF5F8` ($Y \approx 94\%$), `PTZebraEven` `#F5FAFC` ($Y \approx 97\%$), `PTCautionBg` `#FDF2F0` ($Y \approx 95\%$): Trên máy in trắng đen văn phòng, cả 3 nền tint này gần như **trắng hoàn toàn** và không phân biệt được nhau.
  - Vì `PCTYUFrame` (`TestYourUnderstanding`) chỉ có viền ngang `0.75pt` màu `#8FBED1` ($Y \approx 70\%$, xám nhạt), khi in trắng đen dải kiểm tra nhanh này bị chìm nghỉm vào văn bản chính. Cần bổ sung thanh nhấn trái `2.5pt` `PTNavy` ($Y \approx 18\%$) để cấu trúc sống sót 100% ở bản in đen trắng.
- Trong `pearson_physics_vectors.sty` (dòng 29–34), các vectơ `vbase` (`#7F520F`, $Y \approx 34\%$), `vaux` (`#0077B6`, $Y \approx 39\%$) và `vres` (`#E03C1F`, $Y \approx 38\%$) có **độ chói gần như bằng nhau**! Khi in trắng đen, người đọc không phân biệt được vectơ kết quả $\vec{R}$ với các vectơ thành phần vì độ dày `2.1pt` so với `1.8pt` chênh nhau chỉ `0.3pt`. Cần tăng độ tương phản hình học cho `vres` (`2.3pt`, mũi tên lớn hơn rõ rệt) và giữ `vbase`/`vaux` gọn hơn (`1.6pt`).

---

## 5. Running Headers, Folios, Lists & Tables (Đầu trang, Chân trang, Danh sách & Bảng biểu)

1. **Bố cục Running Header sai chuẩn trang đôi và dính sát đường kẻ (`tokens.sty`, dòng 202–211):**
   - Dòng 204 định nghĩa `\headrule` không có khoảng đệm dọc, làm chữ có nét dưới (`g`, `p`, `y`) trong tên mục gần như chạm vào đường kẻ `0.5pt`.
   - Dòng 207–210 tách số trang ra mép ngoài (`RO`/`LE`) và đẩy tiêu đề chạy vào sát mép gáy (`LO`/`RE`) — ngược với chuẩn thiết kế Pearson (cụm `[Số trang] + [Tiêu đề]` neo cùng nhau tại mép ngoài trên trang chẵn `LE`, và `[Tiêu đề] + [Số trang]` neo cùng nhau tại mép ngoài trên trang lẻ `RO`, để toàn bộ khoảng trống phía gáy thở rộng).
   - `\PTCopyrightLine` (dòng 212–216) bị khóa cứng chuỗi văn bản, không có lệnh cấu hình lại cho các dự án sách khác.
2. **Lỗi nghiêm trọng ở bảng `AcademicZebraTable` (`components.sty`, dòng 166–189):**
   - Dùng `\rule[-7.5pt]{0pt}{16.5pt}` ở đầu ô `p{...}` trong `\ZebraRow` (dòng 185–186). Trong LaTeX, thanh strut này chỉ nằm ở **dòng đầu tiên** của đoạn văn trong ô; ngay khi ô có 2–3 dòng chữ, dòng cuối cùng bị ép sát `0pt` vào đường kẻ ngang `0.6pt` phía dưới!
   - Nội dung ô dùng `\PTFontSerif` thay vì `\PTFontSans` như đặc tả bảng kỹ thuật (`table.pdf`), làm giảm tính rành mạch của dữ liệu và phương trình mẫu trong bảng.
   - Bề rộng bảng khóa cứng theo `\PGMainW` thay vì `\linewidth`.
3. **Danh sách bài tập `ProblemsGrid` dùng cỡ chữ quá to cho lưới 3 cột (`pages.sty`, dòng 136–155):**
   - `ProblemsGrid` đặt `\PTSetSize{\PTBase}{13.5pt}` (`10pt` EB Garamond `Scale=1.1`, tương đương `11pt` thực tế) vào cột rộng chỉ `~54mm`. Mỗi dòng chỉ chứa được ~32–36 ký tự, gây thưa chữ, rách lề phải và vỡ công thức toán liên tục. Chuẩn biên tập cho lưới 3 cột phải là `8.5pt / 11.25pt`.
   - `\ProblemItem` (dòng 152–155) thiếu `\noindent`, thiếu treo lề nhẹ (`\hangindent`), và số bài tập màu đen chìm vào chữ thay vì màu `PTNavy` giúp quét mắt theo cột.

---

## 6. TikZ / Graphic Ornamentation Restraint (Đồ họa Trang trí & Hình minh họa)

1. **Nét chấm `dotcallout` bị vuông thay vì tròn (`vectors.sty`, dòng 41):** `dotted, line width=1.0pt` kết hợp `line cap=butt` mặc định của TikZ tạo ra các ô vuông li ti thô cứng. Phải dùng `line cap=round, dash pattern=on 0pt off 2.6pt` để tạo chuỗi chấm tròn mượt chuẩn minh họa kỹ thuật.
2. **Mũi tên cung góc `angarc` quá nhỏ (`vectors.sty`, dòng 40):** `Stealth[length=3pt,width=2pt]` gần như thành một chấm nhòe khi in ở 300–600 DPI; cần nâng lên `length=4.2pt, width=2.8pt`.
3. **`\FigIn` thu nhỏ hình trong im lặng (`vectors.sty`, dòng 52–56):** Khi hình vượt quá `\linewidth`, `\resizebox` tự co toàn bộ hình (làm co méo cả cỡ chữ `8.5pt` lẫn độ dày nét `0.5pt`) mà không phát cảnh báo log. Cần chèn `\PackageWarning` để quy trình QA bắt được ngay.
4. **Dư thừa biến chiều dài chết trong `ChapterOpenerKit` (`components.sty`, dòng 243–249):** 5 biến `\PCHeroW`, `\PCArcY`, `\PCCenY`, `\PCCenXOdd`, `\PCCenXEven` được khai báo nhưng hầu như không dùng (chỉ `\PCHeroW` được gán rồi bỏ đó).

---

## 7. Prioritized Aesthetic Scorecard & Top 10 High-Impact Visual Fixes

### Bảng điểm Thẩm định Thẩm mỹ (Thang 1–10)

| # | Trụ cột Thẩm định | Điểm | Nhận xét cốt lõi |
| :--- | :--- | :---: | :--- |
| 1 | Macro-Typography, Lề & Nhịp điệu Khoảng trắng | **6.0 / 10** | Có hệ lưới `4.5pt` tốt nhưng bị phá bởi double-skip của `tcolorbox`, thiếu `microtype` Unicode và `Scale` của Sans. |
| 2 | Phân cấp Tiêu đề (Opener, Section, TOC, Summary) | **5.5 / 10** | `Example` ngang cỡ `Section`, `\SectionHead` thiếu `\noindent`/`\markright`, TOC chật và đồng cỡ chữ, Summary lỗi nền đa trang. |
| 3 | Hộp Lý thuyết, Chiến lược & Ví dụ (`tcolorbox`) | **5.5 / 10** | `boxed title style` là mã chết, `StrategyBox` 2 cột mất `\parskip`, `CautionBox` nặng viền, `\cancelunit` lệch tâm đơn vị dài. |
| 4 | Hệ màu, Tương phản & Độ bền In Trắng Đen | **7.0 / 10** | Đã xử lý WCAG cho chữ đỏ cam, nhưng nền kem quá vàng và hộp CYAN/vectơ khó phân tách khi in đen trắng. |
| 5 | Đầu trang, Chân trang, Danh sách & Bảng biểu | **5.0 / 10** | Bảng Zebra hỏng đệm dòng cuối ô nhiều dòng; `ProblemsGrid` 3 cột dùng chữ `10pt` quá to; Running Head sai vị trí và chưa có hook. |
| 6 | Kiềm chế & Tinh xảo Đồ họa TikZ | **7.5 / 10** | Sạch sẽ, phẳng, không lạm dụng đổ bóng; chỉ cần tinh chỉnh chấm tròn `dotcallout`, cỡ mũi tên `angarc`, và cảnh báo `\FigIn`. |
| **Tổng điểm trung bình** | **6.1 / 10** | **Nền tảng kiến trúc tốt nhưng đang mất điểm nặng ở chi tiết vi bố cục và các lỗi kỹ thuật `tcolorbox`/`tabular`.** |

### Top 10 Cải tiến Thị giác Tác động Cao nhất (Visual Impact vs. Implementation Risk)

| Hạng | Hạng mục Cải tiến | Tệp đích | Tác động Thị giác | Rủi ro Kỹ thuật |
| :---: | :--- | :--- | :---: | :---: |
| **1** | Sửa triệt để đệm đa dòng & đổi chữ Sans cho `AcademicZebraTable` | `components.sty` | Rất cao | Thấp |
| **2** | Khử lỗi double-skip và mã chết `boxed title style` trên mọi hộp `tcolorbox` | `components.sty` | Rất cao | Thấp |
| **3** | Bật `microtype` Unicode + `Scale=MatchLowercase` cho Sans + khóa lưới `geometry` & penalty | `tokens.sty` | Rất cao | Thấp |
| **4** | Hạ cỡ chữ `ProblemsGrid` 3 cột xuống `8.5pt/11.25pt` + sửa `\ProblemItem` (`\noindent`, màu Navy) | `pages.sty` | Rất cao | Thấp |
| **5** | Sửa phân cấp `WorkedExample` (`12.5pt`), thêm `\nobreak`, badge `(MP)`, `\parskip` & `\cancelunit` góc-tới-góc | `components.sty` | Rất cao | Trung bình |
| **6** | Chuẩn hóa Running Header Pearson + nối `\markright` & `\noindent` cho `\SectionHead` + thêm `\SubsectionHead` | `tokens.sty`, `pages.sty` | Cao | Thấp |
| **7** | Thiết kế lại `CautionBox` & `PCTYUFrame` với thanh nhấn trái `2.5pt` chịu in trắng đen | `components.sty` | Cao | Thấp |
| **8** | Nâng cấp `DetailedContents` (khe sub-column, phân cấp Chương `9.5pt`, vạch `TOCPart`) | `pages.sty` | Cao | Thấp |
| **9** | Cân bằng quang học `ChapterOpenerKit` (dịch tâm số `70pt`, Sans Sidebar) & sửa nền đa trang `ChapterSummary` | `components.sty`, `pages.sty` | Cao | Trung bình |
| **10** | Tinh chỉnh bảng màu (`#FAF6E6`, `#14171A`) và độ tinh xảo vector (`dotcallout` chấm tròn, `vres` tương phản B&W) | `tokens.sty`, `vectors.sty` | Trung bình–Cao | Rất thấp |
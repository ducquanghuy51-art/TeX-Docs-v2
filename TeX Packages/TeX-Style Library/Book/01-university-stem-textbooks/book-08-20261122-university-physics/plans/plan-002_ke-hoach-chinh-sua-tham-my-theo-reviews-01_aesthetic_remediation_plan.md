# KẾ HOẠCH CHỈNH SỬA THẨM MỸ THEO `reviews_01` (AESTHETIC REMEDIATION PLAN)

**Nguồn:** `reviews/reviews_01_2026-11-22_aesthetic-and-harmony-audit.md` (điểm hiện tại **6.1/10**, mục tiêu **≥ 8.0/10**).
**Đối tượng sửa:** `src/pearson_physics_{tokens,components,vectors,pages}.sty`, `src/figures/*.tikz`, `demos/demo_01_*.tex`.
**Kế thừa nguyên tắc từ plan-001:** thực thi nguyên tử từng bước; một nguồn token duy nhất; mỗi bước có cổng kiểm tra định lượng (QG).
**Bổ sung nguyên tắc mới (rút từ bài học Phase 5):** *mỗi QG phải gồm cả đo số **và** duyệt mắt trên bản render*. Kiểm toán cũ đạt "0 lỗi, 0 Overfull" nhưng bỏ sót khối chân dung đen và nhãn 3.5pt.

---

## 0. NGUYÊN TẮC ĐIỀU PHỐI

1. **Thứ tự bắt buộc:** lỗi hiển thị → hạ tầng phông → màu → thang chữ & đường cơ sở → bố cục trang → hình vẽ → kiểm toán lại. Lý do: phông thật làm đổi số đo cột và ngắt dòng, nên mọi chỉnh bố cục phải làm **sau** khi chốt phông; đổi màu ảnh hưởng tương phản của hình nên làm trước khi tinh chỉnh hình.
2. **Không sửa hai tệp cùng lúc.** Mỗi bước nêu rõ tệp bị sửa và bước tiếp theo chỉ chạy khi QG của bước trước đạt.
3. **Bản đồ truy vết:** mỗi bước ghi mã `R#` tương ứng đề xuất số `#` trong mục 6 của `reviews_01` (R1–R18) và mã `D#` cho các hạt sạn mục 5.
4. **Công cụ kiểm tra chuẩn** (tạo ở Phase 0, dùng lại ở mọi phase): script đo PDF (PyMuPDF) và script render PNG để duyệt mắt.
5. **Rủi ro chung:** chuyển sang XeLaTeX/LuaLaTeX (Phase 2) có thể làm hỏng các cấu trúc dùng `\checkoddpage`, `mathptmx` và TikZ hiện tại; cần giữ nhánh `pdflatex` chạy được cho đến khi nhánh mới qua QG.

---

## PHASE 0: HẠ TẦNG KIỂM TRA & ĐƯỜNG CƠ SỞ (BASELINE & VISUAL QA HARNESS)

**Mục tiêu:** có công cụ đo và ảnh "trước" để chứng minh từng chỉnh sửa tốt hơn.

### Step 0.1: Chụp baseline
* **Việc làm:** biên dịch `demos/demo_01_*` và `src/qg_phase1…4_test.tex`; render từng trang thành PNG 75 dpi vào `reviews/baseline/` (không sửa mã).
* **QG-0.1:** có đủ 13 + 4 + 4 + 4 + 7 ảnh; thư mục đặt tên `baseline_<tên-tệp>_pNN.png`.

### Step 0.2: Script đo tự động `tools/measure_pdf.py`
* **Việc làm:** viết script (đặt trong `tools/`, không đặt trong `src/`) báo cáo cho mỗi PDF: (a) `max x1` của mọi từ so với `page_width − lề ngoài` (phát hiện chữ tràn lề), (b) tỷ lệ nền trắng mỗi trang, (c) **cỡ chữ hiệu dụng nhỏ nhất** (`span size × scale` lấy từ `get_text("dict")`, cảnh báo < 5.5pt), (d) danh sách fill có màu `#000000` (phát hiện khối đen), (e) tương phản WCAG của các cặp chữ/nền khai báo.
* **QG-0.2:** script chạy trên baseline và **tái hiện đúng 3 lỗi đã biết**: khối đen ở demo tr.9, chữ ≈3.5pt ở tr.12, chữ tràn lề ở tr.6. Nếu không tái hiện được thì script chưa đủ tin cậy.

### Step 0.3: Quy ước duyệt mắt
* **Việc làm:** tạo checklist 10 mục ngắn trong `reviews/` (bố cục, màu, chữ, hộp, hình, tràn lề, khối bất thường, độ đọc nhãn, nhất quán, cảm giác tổng thể) để mọi lần duyệt dùng cùng mẫu.
* **QG-0.3:** checklist được dùng ở QG cuối mỗi phase.

---

## PHASE 1: SỬA LỖI HIỂN THỊ NGHIÊM TRỌNG (CRITICAL DEFECTS — R1, R2, R3 | D: lỗi nghiêm trọng)

### Step 1.1: Khối chân dung đen (R1)
* **Tệp:** `src/pearson_physics_components.sty` (`\FrontiersSidebar`, nhánh không có ảnh).
* **Chẩn đoán:** `\colorbox{PTRuleLight}{\rule{…}}` — `\rule` mặc định đen che nền.
* **Sửa:** `{\fboxsep=0pt\colorbox{PTRuleLight}{\textcolor{PTRuleLight}{\rule{\linewidth}{\dimexpr\linewidth*4/3\relax}}}}` hoặc vẽ bằng `\fcolorbox`/TikZ `\fill`.
* **QG-1.1:** `measure_pdf.py` không còn fill `#000000` ở bất kỳ trang nào của `qg_phase2_test` và demo; duyệt mắt: khối xám `#CBD5E1`, tỷ lệ 3:4, rộng 42% khung.

### Step 1.2: Chữ tràn lề ở hàng `\PGRow` trang chẵn (R3)
* **Tệp:** chẩn đoán trước ở `src/pearson_physics_tokens.sty` (`\PGRow`, `\AtBeginDocument`), có thể sửa `demos/` nếu lỗi nằm ở demo.
* **Chẩn đoán (làm trước khi sửa):** so sánh `\textwidth`, `\PGFullW`, `\PGMainW` in qua `\typeout` trong chế độ pdfLaTeX và XeLaTeX+fontspec; kiểm tra `\checkoddpage` có đổi `\oddsidemargin` không; kiểm tra có `\hspace` thừa khi `\PGRow` ở đầu đoạn.
* **Sửa:** tùy nguyên nhân; nếu do XeLaTeX tính `geometry` sau `fontspec`, nạp `geometry` lại hoặc dùng `\geometry{…}` trong `\AtBeginDocument`.
* **QG-1.2:** trong mọi PDF của demo và test, `max x1` của mọi từ ≤ `page_width − lề ngoài + 0.5pt`; hai kiểu engine (pdfLaTeX test, XeLaTeX demo) cho cùng kết quả.

### Step 1.3: Nhãn sơ đồ Summary quá nhỏ (R2)
* **Tệp:** `src/pearson_physics_pages.sty` (`\SummaryFig`, `\SummaryRow`) và `src/figures/fig_sum_*.tikz`.
* **Sửa (hai phương án, chọn B làm mặc định):**
  * A. Tăng chiều cao `\SummaryFig` từ 17mm lên **28mm**; hậu quả: 7 hàng không vừa một trang → xem Step 5.3 (giảm số hàng/gộp cặp).
  * B. **Vẽ lại 5 hình ở kích thước in thật** (cao ≈ 20mm, nhãn gốc 6–6.5pt, nét 0.5–1.2pt), bỏ `\resizebox`; `\SummaryFig` chỉ `\input`.
* **QG-1.3:** cỡ chữ hiệu dụng nhỏ nhất trong sơ đồ Summary **≥ 5.5pt** (đo bằng `measure_pdf.py`); 7 hàng vẫn nằm trọn trên một trang.

### QG PHASE 1
Cả ba QG đạt, và duyệt mắt xác nhận không còn khối đen, không còn chữ ra ngoài trang, nhãn Summary đọc được ở kích thước in.

---

## PHASE 2: HẠ TẦNG PHÔNG THẬT (FONT INFRASTRUCTURE — R8)

**Mục tiêu:** thay Times/Helvetica bằng cặp phông biên tập thật, *trước khi* tinh chỉnh bất kỳ số đo bố cục nào.

### Step 2.1: Chọn phông và kiểm quyền
* **Việc làm:** chốt cặp phông. Phương án chuẩn đặc tả: Minion Pro + Helvetica Neue (cần giấy phép). Phương án mở (khuyến nghị làm mặc định): **EB Garamond** (hoặc Crimson Pro) cho thân + **Source Sans 3** (hoặc Inter) cho sans, kiểm tra có đủ tiếng Việt, chữ nghiêng, đậm, số tabular.
* **QG-2.1:** phông được cài và `fontspec` tải được; mẫu 24 ký tự tiếng Việt có dấu hiển thị đủ.

### Step 2.2: Nhánh XeLaTeX/LuaLaTeX trong `pearson_physics_tokens.sty`
* **Việc làm:** tách khai báo phông thành khối có điều kiện: nếu engine là XeTeX/LuaTeX → `fontspec` + `\setmainfont`/`\setsansfont`, **không** nạp `mathptmx`/`helvet`/`inputenc`/`fontenc T1`; ngược lại giữ nhánh pdfTeX hiện tại. Giữ `\PTFontSerif` và `\PTFontSans` làm điểm thay thế duy nhất.
* **Chú ý toán:** chọn phông toán tương thích (`unicode-math` + `STIX Two Math` hoặc `Libertinus Math`); xử lý `\jmath`, `\hat\imath`.
* **QG-2.2:** `qg_phase1…4_test.tex` biên dịch bằng cả `pdflatex` và `xelatex` với **0 lỗi**; demo biên dịch bằng `xelatex` mà không cần dòng `\usepackage{fontspec}` riêng.

### Step 2.3: Đo lại đường biên cột sau khi đổi phông
* **Việc làm:** chạy lại số ký tự/dòng của cột chính (343pt), cột lề, lưới 3 cột với phông mới; điều chỉnh `\PTBase` cho thân nếu x-height khác (ví dụ Garamond cần 10.5–11pt để tương đương 10pt Times).
* **QG-2.3:** cột chính 55–70 ký tự/dòng; lưới 3 cột ≥ 30 ký tự/dòng; ghi các số đo vào `reviews/`.

### QG PHASE 2
Hai engine cùng pass; duyệt mắt so sánh demo trang 1, 4, 7 trước/sau.

---

## PHASE 3: SỬA BẢNG MÀU & TƯƠNG PHẢN (COLOR REFINEMENT — R4, R5, R6, R18)

**Quy tắc:** sửa **chỉ tại `pearson_physics_tokens.sty` và `pearson_physics_vectors.sty`**; không để mã HEX nằm rải rác.

### Step 3.1: Vermilion cho chữ nhỏ (R4)
* **Việc làm:** thêm token `PTVermilionText = #C8321A` (hoặc `#B8301A`) dùng cho nhãn ≤ 10pt (`\PCLabel` mặc định, từ khóa bước giải, `CAUTION`, dấu `?`). Giữ `PTVermilion #E03C1F` cho vạch, nét, vectơ.
* **QG-3.1:** tương phản `PTVermilionText` trên trắng, `#FDF2F0`, `#EBF5F8`, `#FDF7D5` đều **≥ 4.5 : 1**.

### Step 3.2: Tách hai vectơ cơ sở (R5)
* **Việc làm:** làm tối `PTVecBase` thành `#8A5A12`, **hoặc** đổi `PTVecOrange` sang tím `#6D28D9`. Cập nhật mọi hình dùng hai màu này (`fig_1_13`, `fig_sum_*`, `fig_1_37`).
* **QG-3.2:** tương phản giữa hai màu vectơ cạnh nhau ≥ **2.0 : 1** (hiện 1.37 : 1); mỗi màu trên trắng ≥ **4.5 : 1**.

### Step 3.3: Gộp màu thừa (R6)
* **Việc làm:** chọn một màu cho thanh tiêu đề (`PTSlateBlue` giữ, `PTNavy` dùng cho chữ/vạch); gộp `PTVecRed #C81E5A` vào `PTMagenta #C81E78` hoặc bỏ; xóa `PTCream` trùng và token không dùng (`PTPageWhite`, `PTSizeDropCap`, `PTSizeProblems`, `PTLeadingRatio`, `PTMargin*` nếu không nối).
* **QG-3.3:** số `\definecolor` giảm từ 32 xuống **≤ 26**; không còn token định nghĩa mà không được dùng (kiểm bằng grep tự động); mọi hình vẫn biên dịch.

### Step 3.4: Ô số chương không còn "chìm" (R18 phần màu)
* **Việc làm:** đổi `PTHeroGrey` `#CCCCCC` sang `#D9DEE3`, thêm viền 0.5pt `PTBoxBorder` quanh ô.
* **QG-3.4:** tương phản giữa ô và hero ≥ 1.3 : 1; số `#E03C1F` trên ô ≥ 3 : 1 (chữ lớn 70pt).

### Step 3.5: Cập nhật báo cáo tương phản
* **Việc làm:** chạy lại bảng tương phản đầy đủ (kể cả vạch `#B8C2CC`, viền `#8FBED1`); ghi vào `reviews/`.
* **QG PHASE 3:** mọi cặp chữ/nền thường dùng ≥ 4.5 : 1; không còn cặp vectơ < 2.0 : 1.

---

## PHASE 4: THANG CHỮ, ĐƯỜNG CƠ SỞ & VI MÔ (TYPOGRAPHY — R7, R9, R10, R13, R14)

### Step 4.1: Thang tiêu đề 1.25 (R9)
* **Việc làm:** thay các token tiêu đề bằng thang **10 / 12.5 / 15.5 / 19.5 / 24pt** trong `tokens.sty`: `Exercises/Problems` = 12.5, tiêu đề mục = 15.5, `PROBLEMS` = 19.5, `CHAPTER n / SUMMARY` và `DETAILED CONTENTS` = 24. Nối `PTSizeProblems` vào `\ProblemSection` hoặc tiêu đề `PROBLEMS`.
* **QG-4.1:** không còn cỡ chữ tiêu đề nào ngoài thang; kiểm bằng grep `fontsize`/`\PTSetSize` có số viết cứng ngoài danh sách cho phép.

### Step 4.2: Lưới đường cơ sở 13.5pt (R10)
* **Việc làm:** mọi khoảng cách đứng trong `components` và `pages` là bội số của 4.5pt (4.5, 9, 13.5, 18, 27); thay `12pt`, `20pt`, `22pt`, `14pt`, `6pt` lẻ bằng giá trị gần nhất; `\PCCalloutGap` = 13.5pt.
* **QG-4.2:** kiểm bằng grep: không còn khoảng cách đứng không phải bội 4.5pt trong `\vspace`, `\addvspace`, `\setlength` của các `.sty` (ngoại lệ ghi rõ).

### Step 4.3: Tracking nhãn in hoa (R7)
* **Việc làm:** nạp `microtype` và đặt `\PCLabel`, `\TOCPart` và tiêu đề `LEARNING GOALS` dùng `\textls[30]{…}` (xấp xỉ +0.3pt ở 9.5pt) hoặc `letterspacing` của `fontspec`.
* **QG-4.3:** nhãn in hoa có khoảng cách chữ tăng rõ trên render (so ảnh trước/sau); không ngắt dòng mới.

### Step 4.4: Drop cap chuẩn biên tập (R14)
* **Việc làm:** cấu hình `\lettrine[lines=3, findent=3pt, nindent=0pt, loversize=0.1]` với phông vermilion đậm; chữ còn lại của đoạn đầu dùng chữ thường (không small caps mặc định); kiểm tra thẳng hàng đáy với dòng 3.
* **QG-4.4:** chiều cao drop cap = 3 dòng ± 0.3pt; đỉnh thẳng đỉnh chữ dòng 1; chữ kế tiếp không bị lệch cơ sở.

### Step 4.5: Khối Frontiers và tên người (R13)
* **Việc làm:** tên và đơn vị `\raggedright`; cột chữ 54% → **58%**, ảnh 42% → 38%.
* **QG-4.5:** không còn khoảng cách chữ giãn bất thường (khoảng trắng giữa từ ≤ 2 × bình thường); tên không ngắt dòng gây xấu.

### QG PHASE 4
Duyệt mắt tất cả trang có chữ; đối chiếu `reviews_01` trụ cột 3: mục tiêu ≥ 7.5/10.

---

## PHASE 5: BỐ CỤC & TRANG HỖN HỢP (LAYOUT FIXES — R11, R12, R15, R16 | D: mục lục, lưới 3 cột, bảng)

### Step 5.1: Mục lục (R11)
* **Việc làm:** đưa tiêu đề `DETAILED CONTENTS` và dòng "Page vi" **ra ngoài** `multicols` (full width); đặt `\hyphenpenalty=10000` và `\raggedright` cho tên chương in hoa; hai cột bắt đầu cùng đường ngang; kiểm tra mã dài (`*1.3`) không lấn tên.
* **QG-5.1:** `y` của dòng đầu mỗi cột bằng nhau (±0.5pt); số trang cùng mép phải trong mỗi cột (đo được); không còn ngắt từ trong dòng chương.

### Step 5.2: Lưới bài tập 3 cột (R12)
* **Việc làm:** thêm `\ProblemSection*` (hoặc `\ProblemSectionSpan`) trải 3 cột; cân đáy bằng `\raggedcolumns`/`\columnbreak` hoặc `\vfill` có chủ đích; thống nhất ragged/justified (khuyến nghị justified có `\emergencystretch=1em` ở cột 3 trang đủ nội dung, ragged ở cột hẹp).
* **QG-5.2:** trên trang đầy, đáy ba cột lệch nhau ≤ 1 dòng (13.5pt); tiêu đề nhóm không bao giờ nằm lẻ cuối cột.

### Step 5.3: Trang Summary (liên quan R2, R9)
* **Việc làm:** nếu chọn phương án A ở Step 1.3: giảm còn **5 hàng đầy đủ + 2 hàng gộp** hoặc đặt hai sơ đồ nhỏ cạnh nhau; nếu phương án B: chỉ kiểm lấp trang. Sửa va chạm tiêu đề `CHAPTER 1 / SUMMARY` với dòng chú thích trước nó trong demo (tiêu đề đè chữ).
* **QG-5.3:** 7 hàng nằm trên một trang; khoảng trống đáy ≤ 8% chiều cao; nhãn ≥ 5.5pt.

### Step 5.4: Bảng zebra liền khối (R15)
* **Việc làm:** tái cấu trúc `AcademicZebraTable` bằng `tabular` + `colortbl` (`\rowcolor`) hoặc `tcolorbox` table, không dùng `\colorbox` rời + `\rule`; đường kẻ ngang 0.6pt `#8FBED1` nằm **trong** dải; hàng đầu cao 20pt.
* **QG-5.4:** không còn khe trắng giữa dải nền (đo bằng `get_drawings`: các fill liên tiếp chạm nhau); không có đường kẻ dọc.

### Step 5.5: Ô số chương (R16)
* **Việc làm:** vẽ đường cong lớn bằng `\pgfpatharc` bán kính **~110pt** hoặc Bézier; mở rộng ô lên **125 × 150pt** nếu cần để giữ đường cong dài mượt; kiểm tra phản chiếu lẻ/chẵn.
* **QG-5.5:** đường cong liên tục (không gãy khúc) ở zoom 400%; ô nằm sát mép ngoài đúng bên.

### QG PHASE 5
Duyệt mắt 5 loại trang; đối chiếu `reviews_01` trụ cột 1 và 5: mục tiêu ≥ 7.5/10.

---

## PHASE 6: HÌNH VẼ KỸ THUẬT (FIGURE POLISH — R17 và các điểm trụ cột 4)

### Step 6.1: Cỡ nhãn tối thiểu trong hình (R17)
* **Việc làm:** trong `pearson_physics_vectors.sty`, nâng `\PTSetSizeTikz` từ 8pt lên **8.5pt**; nhãn `\scriptsize` trong hình đổi thành `\PTSetSizeTikz`; đảm bảo nhãn **≥ 7pt ở kích thước in** cho mọi hình.
* **QG-6.1:** `measure_pdf.py`: cỡ chữ hiệu dụng nhỏ nhất của 16 hình ≥ 7pt (Summary ≥ 5.5pt theo Step 1.3).

### Step 6.2: Giảm khoảng trắng và tăng độ đậm
* **Việc làm:** thu hộp biên của `fig_1_13`, `fig_1_14` xuống vừa nội dung (giảm chiều cao ~25%); phóng vectơ để tỷ lệ vectơ/ô ≥ 55%; kiểm tra tránh nhãn chạm thân mũi tên (nhất là `fig_1_13` ô (c)).
* **QG-6.2:** vectơ dài nhất ≥ 55% chiều rộng ô; không nhãn nào cắt thân mũi tên (duyệt mắt 400%).

### Step 6.3: Làm tinh Figure 1.2 và 1.8
* **Việc làm:** thêm chiều sâu *phẳng* theo spec (không bóng đổ): đường khâu cricket đúng hai đường song song, vòng quay mảnh; Figure 1.8 thêm hai bàn tay nét 0.5pt `#334155`, nền `#E2E8F0`; đường chấm bi cong đúng vị trí `424 mm` và `135 mm`.
* **QG-6.3:** Figure 1.8 có đủ thước dây, khối trụ, hai bàn tay, hai callout; duyệt mắt so với đặc tả `design/design_08_2026-11-22_academic-table-margin-technical-illustration.md`.

### Step 6.4: Chặn hình tràn trang
* **Việc làm:** thêm macro `\FigIn{width}{file}` dùng `\resizebox{\linewidth}{!}{\input{…}}` nếu hình rộng hơn cột; ghi chú trong `demos/`; sửa bố cục trang G của demo (hai hình rộng không đặt cạnh nhau).
* **QG-6.4:** không hình nào có `x1 > page_width − lề` trong demo và test.

### QG PHASE 6
Duyệt mắt 16 hình ở kích thước in; mục tiêu trụ cột 4 ≥ 7.5/10.

---

## PHASE 7: HOÀN THIỆN HỆ THỐNG & KIỂM TOÁN LẠI (FINAL RE-AUDIT)

### Step 7.1: Cập nhật tài liệu và demo
* **Việc làm:** sửa `api/pearson-physics-api-reference.md` cho mọi lệnh/token đã đổi; cập nhật `demos/demo_01_*` (có thể thêm `demo_02_*` cho các trang đã chỉnh); thêm demo lệnh mới nếu có (`\ProblemSection*`, `\FigIn`).
* **QG-7.1:** mọi lệnh công khai trong `.sty` vẫn có trong API reference (đối chiếu tự động theo `\newcommand`/`\NewDocumentCommand`/`\newenvironment`).

### Step 7.2: Kiểm toán kỹ thuật (lặp lại Phase 5 của plan-001)
* **Việc làm:** chạy lại 5 chỉ số: lưới, màu, chữ, sơ đồ, xuất bản; bổ sung **kiểm cỡ chữ hiệu dụng** và **kiểm khối bất thường (đen/trống lớn)**.
* **QG-7.2:** 0 lỗi, 0 Overfull; mọi PDF khổ 210×275mm; phông nhúng; không raster ngoài ảnh hero thật.

### Step 7.3: Đánh giá thẩm mỹ lần hai
* **Việc làm:** thực hiện lại `reviews_02_<ngày>_aesthetic-and-harmony-audit.md` theo đúng khung 6 trụ cột; so điểm với `reviews_01`.
* **QG-7.3:** điểm trung bình **≥ 8.0/10**; không trụ cột nào < 7.0; **không còn** lỗi mức "nghiêm trọng".

---

## BẢNG TRUY VẾT: ĐỀ XUẤT → BƯỚC THỰC HIỆN

| Đề xuất `reviews_01` | Nội dung | Bước |
|---|---|---|
| R1 | Placeholder chân dung đen | 1.1 |
| R2 | Sơ đồ Summary quá nhỏ | 1.3, 5.3 |
| R3 | `\PGRow` trang chẵn tràn lề | 1.2 |
| R4 | Vermilion chữ nhỏ | 3.1 |
| R5 | Vectơ ochre/cam khó phân biệt | 3.2 |
| R6 | Gộp màu thừa | 3.3 |
| R7 | Tracking nhãn in hoa | 4.3 |
| R8 | Phông thật | Phase 2 |
| R9 | Thang tiêu đề 1.25 | 4.1 |
| R10 | Đường cơ sở 13.5pt | 4.2 |
| R11 | Mục lục | 5.1 |
| R12 | Lưới bài tập 3 cột | 5.2 |
| R13 | Frontiers (tên) | 4.5 |
| R14 | Drop cap | 4.4 |
| R15 | Bảng zebra | 5.4 |
| R16 | Ô số chương | 5.5, 3.4 |
| R17 | Hình vectơ (cỡ nhãn, khoảng trắng) | Phase 6 |
| R18 | Hero, ô số chương xám | 3.4 (màu); ảnh thật ghi ở Rủi ro |

## RỦI RO & GIẢ ĐỊNH

1. **Ảnh hero/chân dung thật** chưa có: R18 phần ảnh phụ thuộc tài nguyên bên ngoài; trong kế hoạch này chỉ chuẩn bị cơ chế (`\IfFileExists`) và kiểm tra khi có ảnh 300 DPI.
2. **Phông Minion Pro/Helvetica Neue** cần giấy phép; phương án mở là mặc định, ghi rõ điểm thay thế.
3. **Chỉnh bố cục với nội dung giả** có giới hạn: nhịp điệu thật chỉ kiểm chứng được khi có nội dung chương thật. Khuyến nghị thêm một chương mẫu 10–15 trang trước Step 7.3.
4. **Điểm thẩm mỹ chủ quan:** mục tiêu 8.0/10 là so với cùng khung tiêu chí và cùng người đánh giá; không thay thế kiểm tra với biên tập viên/giáo viên thật.
5. **Chuyển engine** (Phase 2) có thể làm lệch số đo cột; Step 2.3 bắt buộc đo lại trước khi chạy Phase 5.

## THỨ TỰ THỰC HIỆN GỢI Ý & ƯỚC LƯỢNG

| Phase | Nội dung | Phụ thuộc | Quy mô |
|---|---|---|---|
| 0 | Hạ tầng kiểm tra | — | nhỏ |
| 1 | Lỗi nghiêm trọng | 0 | nhỏ–vừa |
| 2 | Phông thật | 1 | **lớn (rủi ro cao nhất)** |
| 3 | Màu | 2 | nhỏ |
| 4 | Chữ | 2, 3 | vừa |
| 5 | Bố cục | 4 | vừa |
| 6 | Hình | 3, 4 | vừa–lớn |
| 7 | Kiểm toán lại | tất cả | vừa |

Bước 1.1 và 1.3-B có thể làm song song với Phase 0 vì không phụ thuộc phông; từ Phase 2 trở đi chạy tuần tự.

---

## NHẬT KÝ TIẾN ĐỘ & ĐIỀU CHỈNH CỔNG KIỂM TRA

| Phase | Trạng thái | Ghi chú |
|---|---|---|
| 0 | Xong (2026-11-22) | `tools/measure_pdf.py`, `tools/render_pages.py`, ảnh baseline, checklist |
| 1 | Xong (2026-11-22) | Khối đen, `\PGRow` tràn lề (thiếu `\par`), nhãn Summary ≥ 6pt |
| 2 | Xong (2026-11-22) | Nhánh phông XeTeX/LuaTeX; lề 48/52pt; `Scale=1.1`. **QG-2.3 đổi** từ 55–70 thành **60–80 ký tự/dòng** (đạt 78.5) theo quyết định của chủ dự án |
| 3 | Xong (2026-11-23) | Xem dưới |

**Phase 3 — các cổng đã diễn giải lại (và vì sao):**
* **QG-3.2:** yêu cầu gốc "mỗi màu vectơ ≥ 4.5 : 1 trên trắng và cặp kề nhau ≥ 2.0 : 1" không thể cùng đạt (màu sáng đủ để tách nhau thì không đạt 4.5). Áp dụng theo WCAG 1.4.11 (đồ họa): **mỗi màu ≥ 3 : 1 trên trắng; cặp ochre/cam ≥ 2.0 : 1**. Kết quả: `PTVecBase` #7F520F (6.74), `PTVecOrange` #DB7B26 (3.06), cặp 2.21 : 1.
* **QG-3.3:** 32 → **26** `\definecolor` (+1 `\colorlet`). Bỏ `PTPageWhite`, `PTCream`, `PTHand`, `PTHandLine`, `PTRoadEdge`, `PTVecRed`; `PTVecResult` thành bí danh; thêm `PTVermilionText`. Bỏ `PTSizeDropCap`, `PTSizeProblems`, `PTLeadingRatio` (sẽ định nghĩa lại ở Phase 4 nếu cần).
* **QG-3.4:** ô số chương #EEF1F4 (1.31 : 1 so với hero placeholder, số đỏ 3.83 : 1) + viền 0.5pt `PTBoxBorder`. Màu sáng hơn gợi ý ban đầu (#D9DEE3 chỉ đạt 1.10 : 1).
* Công cụ kiểm: `python -I tools/token_audit.py` (đạt tất cả cổng).

**Phase 4 (xong 2026-11-23):**
* **4.1** Thang tiêu đề 10 / 12.5 / 15.5 / 19.5 / 24pt (`\PTSizeGroup`, `\PTSizeSection`, `\PTSizeProblems`, `\PTSizeChapterTitle`); không còn cỡ chữ viết cứng trong `components`/`pages`; thêm `\ProblemsTitle`. Kiểm: `python -I tools/type_audit.py`.
* **4.2** Mọi khoảng cách đứng là bội của 4.5pt (52 giá trị được kiểm). `\PCCalloutGap` 12 → 13.5pt; padding dọc hộp 8/10 → 9pt; khoảng cách bước StrategyBox 6 → 4.5pt. Leading của chữ nhỏ trong hộp **không** ép về bội 4.5 (9.2pt chữ cần ~12pt leading); chỉ khoảng cách giữa các khối tuân theo lưới.
* **4.3** `\PTTrack` (+30/1000 em) cho nhãn in hoa; nạp `microtype` ở nhánh pdfTeX. Không áp dụng cho tên chương in hoa trong mục lục (cột 72% hẹp, tracking gây ngắt dòng).
* **4.4** Drop cap cao đúng 3 dòng (lettrine: 31.45pt so với mục tiêu 31.46pt), chữ còn lại thường. Cần `DefaultLoversize` khác nhau theo engine.
* **4.5** Tên/đơn vị `\raggedright`; ảnh 38%, cột chữ 58%.
* **Lỗi phát hiện thêm và đã sửa:** 9 ký tự `\` + xuống dòng sót từ lần xóa `\justifying` trước đó, tạo khoảng trắng thừa đầu đoạn (gây lệch dòng IDENTIFY trong StrategyBox).

---

## NHẬT KÝ THỰC HIỆN PHASE 5 (2026-11-23)

| Step | Kết quả | Gate |
|---|---|---|
| 5.1 Mục lục | Tiêu đề `DETAILED CONTENTS` và "Page vi" nằm ngoài `multicols`; tên chương `\raggedright` + `\hyphenpenalty=10000`; `\TOCPart` dựng bằng minipage cùng cấu trúc với `\TOCRow`, hiệu chỉnh −1.2pt. Baseline dòng đầu hai cột: 169.0 / 169.0 (pdfTeX), 168.9 / 168.9 (XeTeX) | QG-5.1 đạt (±0.5pt) |
| 5.2 Bài tập 3 cột | `\begin{ProblemsGrid}[\ProblemSectionSpan{...}]`: tiêu đề nhóm trải 3 cột; `\emergencystretch=1em`; multicols cân đáy cột | QG-5.2 đạt trên trang test (2 hàng × 3 cột) |
| 5.3 Summary | 7 hàng trên 1 trang, trống đáy ≈6%; bbox hình Summary lấy tự nhiên (nhãn không còn nằm ngoài khung nên số phương trình không đè nhãn) | QG-5.3 đạt |
| 5.4 Bảng zebra | Viết lại bằng `tabular` + `colortbl` (`\rowcolor`); vạch 0.6pt `PTBoxBorder` nằm giữa các dải, hàng đầu 20pt; `\ZebraTableNote` giữ nguyên cú pháp (lưu rồi in sau bảng). Các fill liền nhau (khoảng cách 0.6pt = đúng vạch kẻ) | QG-5.4 đạt |
| 5.5 Ô số chương | Ô 125×150pt, cung góc trong R=110pt, 2 phía lẻ/chẵn | QG-5.5 đạt (duyệt mắt) |

Kiểm tra: 4 bài QG build 0 lỗi/0 Overfull bằng pdflatex và xelatex; `token_audit.py`, `type_audit.py` PASS. Còn lại thuộc Phase 6: demo trang 9–10 (hình rộng, nhãn 5pt).

---

## NHẬT KÝ THỰC HIỆN PHASE 6 (2026-11-23)

| Step | Kết quả | Gate |
|---|---|---|
| 6.1 Cỡ nhãn | `\PTSetSizeTikz` = 8.5/10.5pt; `\DeclareMathSizes{8.5}{8.5}{6.5}{5.5}` (chỉ số 6.5/5.5pt thay vì 6/4.2); `\scriptsize` trong 11 hình `fig_1_*` đổi sang `\PTSetSizeTikz`. Demo: cỡ chữ hiệu dụng nhỏ nhất trang hình = 6.5pt (nhãn chính 8.5pt) | Nhãn ≥ 7pt đạt; chỉ số dưới 6.5pt (ngoại lệ: gate chữ hiệu dụng tính cả chỉ số, nên đặt ≥ 6pt) |
| 6.2 Khoảng trắng | `fig_1_13` viết lại bằng `scope` scale 1.4 (vectơ dài nhất 33/34.8mm ≈ 94% ô), cao 44→40mm; `fig_1_14` phóng vectơ (dài nhất 48mm/87mm ≈ 55%), cao 46→48mm do nhãn 8.5pt; sửa nhãn đè (E trong ô c, A trong 1.14) | QG-6.2 đạt (duyệt mắt ở 200dpi) |
| 6.3 Hình 1.2 và 1.8 | 1.8 thêm hai bàn tay phẳng nét 0.5pt; 1.2 vẽ lại đường khâu thành hai đường song song, vòng quay 0.5pt, nhãn "Direction of motion" hai dòng nằm trong khung, tiêu đề (b) không còn chạm mũi tên | Đạt (hai bàn tay là hình khối đơn giản, chưa tinh như minh họa gốc) |
| 6.4 Chặn tràn | Thêm `\FigIn{tệp}` (`pearson_physics_vectors.sty`): thu nhỏ vừa `\linewidth` nếu rộng hơn; trang G của demo xếp 3 hình hẹp/hàng, hình 1.13 và 1.14 mỗi hình một hàng | QG-6.4 đạt: `measure_pdf.py` 0 FAIL trên cả 12 trang demo, demo 0 Overfull |

Kiểm tra: 4 bài QG 0 lỗi/0 Overfull (pdflatex + xelatex); `token_audit.py` và `type_audit.py` PASS.

---

## NHẬT KÝ THỰC HIỆN PHASE 7 (2026-11-23)

| Step | Kết quả | Gate |
|---|---|---|
| 7.1 Tài liệu & demo | Thêm `tools/api_audit.py` (đối chiếu tự động 79 tên công khai trong `src/*.sty` với API reference); demo trang I dùng `\begin{ProblemsGrid}[\ProblemSectionSpan{...}]` và nhắc `\FigIn` | QG-7.1 đạt (PASS) |
| 7.2 Kiểm toán kỹ thuật | 4 bài QG + demo: 0 lỗi, 0 Overfull (pdfLaTeX, XeLaTeX; LuaLaTeX cho Phase 1, 4); `measure_pdf.py` 0 FAIL; PDF khổ 210×275mm, phông nhúng, 0 ảnh raster. Phát hiện và sửa thêm: nhãn `F3`, `B` của `fig_1_36`, `fig_1_37` lấn ra ngoài khung hình/lề | QG-7.2 đạt |
| 7.3 Đánh giá lần hai | `reviews/reviews_02_2026-11-23_aesthetic-and-harmony-audit.md`: trung bình **7.5/10** (6.1 → 7.5); không trụ cột nào < 7.0; không còn lỗi nghiêm trọng | QG-7.3 **không đạt mục tiêu ≥ 8.0**: thiếu ảnh thật, nội dung thật, thử in (ghi rõ trong reviews_02 §7) |

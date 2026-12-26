# plan-001: Dựng bộ class `mcs`

**Ngày:** 2026-11-29 · **Trạng thái:** Đã duyệt; M0–M5 xong; M11 đã làm xong phần tài liệu; M6–M10 đã dựng, **chưa đạt** nghiệm thu từng dòng (chờ người dùng quyết)
**Đặc tả gốc:** [design/master-spec.md](../design/master-spec.md) (CHECKPOINT SCL v4)
**Quy ước thư mục:** `Book/AI_PROJECT_STRUCTURE_GUIDE.md` (nằm ở thư mục cha của dự án) và `README.md`

---

## 1. Mục tiêu và phạm vi

Dựng class LaTeX tái tạo hình thức các trang đã phân tích, với **độ lệch đo được** trên từng trang.

**Trong phạm vi:** 12 loại trang đã lấy mẫu: ToC đầu và tiếp, Introduction, mở chương, phần tiếp "Before you start", bài giảng, bài tập, hộp chức năng, Consolidation, Summary, Index đầu và tiếp.

**Ngoài phạm vi của plan này:**
- Review A, B, C và các kiểu riêng của chương 4–19 chưa lấy mẫu.
- Tự động ngắt trang cho hộp hai panel (CMP-24), tự cân cột ToC, tự ngắt dòng trùng bản mẫu.
- Vẽ lại tranh, nhân vật, hoạ tiết của sách gốc.
- Cam kết "giống 95%". Plan thay bằng tiêu chí đo ở mục 4.

---

## 2. Quyết định kỹ thuật

| Mã | Quyết định | Lý do |
|---|---|---|
| D1 | Tên gói `mcs`: `src/mcs.cls`, `src/modules/mcs-*.sty`, `src/def/mcs-*.def` | Theo quy ước tiền tố `<pkg>` |
| D2 | **LuaLaTeX** là engine chính; XeLaTeX không nằm trong tiêu chí nghiệm thu | `.latexmkrc` đặt `$pdf_mode = 4` |
| D3 | Khổ 210×275 mm; mọi kích thước viết theo `\mcsU` | Lựa chọn của người dùng; khổ in thật chưa kiểm chứng (WL-03) |
| D4 | Token màu và font đặt trong `src/def/` | Quy ước thư mục. **Thay cho** vị trí `mcs-tokens.sty` ở mục 15 của master-spec |
| D5 | Font đi qua **hồ sơ font**: `mcs-fontprofile-free.def`, sau này thêm `-licensed.def` | Đổi font gốc không phải sửa module |
| D6 | Trang tĩnh ngắt dòng, cột, trang **bằng tay** | GR-12 |
| D7 | Cỡ chữ dùng trị số lẻ theo U (thân 19,9U trên 24U) | Master-spec mục 5.3 |

D1, D2 và D4 ghi thành ADR ở M0.

---

## 3. Bản quyền và nơi đặt tài nguyên

Sách mẫu là tài liệu của bên thứ ba. `raw/` đã được `.gitignore` bỏ qua. Quy tắc mặc định của plan:

| Loại | Nơi đặt | Commit |
|---|---|---|
| Ảnh trang gốc trích để đối chiếu | `build/ref/`, trích lại từ `raw/` mỗi khi cần | Không |
| Nguồn hiệu chỉnh **chép nguyên văn** trang sách | `raw/calibration/*.tex` | Không |
| Ảnh chồng và ảnh lệch | `build/compare/` | Không |
| Ca kiểm thử với **nội dung tự viết** | `tests/cases/` | Có |
| Số đo (toạ độ, màu, baseline), không kèm ảnh | `tests/fixtures/`, `tests/expected/` | Có |
| Asset giữ chỗ tự vẽ | `src/assets/` | Có |
| Asset lấy từ sách gốc | `raw/assets/` | Không, trừ khi bạn có quyền sử dụng |

Hệ quả: máy không có `raw/` vẫn biên dịch và chạy được kiểm thử cấu trúc, nhưng **không chạy được phép so với trang gốc**. Script phải báo "bỏ qua", không được báo "đạt".

---

## 4. Tiêu chí nghiệm thu độ trung thực

**Cách so:** xuất PDF thành ảnh rộng 1104 px (1 px = 1U), neo mép trên. Ở khổ 210×275, ảnh xuất cao hơn ảnh mẫu khoảng 2 px; phần dư nằm ở đáy và được cắt bỏ.

| Mã | Đại lượng | Ngưỡng đề xuất |
|---|---|---|
| A1 | Mép mảng màu, khung, tab, đường kẻ | lệch ≤ 2U |
| A2 | Tâm và đường kính folio, nút CMP-25 | lệch ≤ 2U |
| A3 | Baseline dòng chữ | lệch ≤ 2U |
| A4 | Điểm bắt đầu dòng (thụt, tab) | lệch ≤ 2U |
| A5 | Bề rộng dòng chữ Times | lệch ≤ 1% |
| A6 | Bề rộng dòng chữ dùng font thế (slab, sans) | lệch ≤ 3% |
| A7 | Màu trung vị của mảng phẳng | lệch ≤ 6 mức mỗi kênh |
| A8 | Chồng ảnh 50% và ảnh lệch | Người xem duyệt |

- A1–A7 đo tại các điểm khai trong `tests/fixtures/geometry.json`.
- **A5, A6 có sàn tuyệt đối 2U** cho đoạn ngắn (Q6, người dùng quyết ngày 2026-11-29; trước đó là 1U). Ngưỡng thực là `max(tỉ lệ × bề rộng, 2U)`.
- **Không** dùng tỉ lệ điểm ảnh trùng toàn trang làm ngưỡng: ảnh mẫu là JPEG và font thế khác hình chữ.
- Ảnh, tranh và hoạ tiết dùng asset giữ chỗ nên được **che** khi so.
- Trên một trang đích, vùng chứa thành phần thuộc **mốc sau** cũng được che (ví dụ bóng thoại CMP-31 trên tr.9 ở M6). Vùng che khai trong `geometry.json` và liệt kê trong báo cáo; M11 phải bỏ hết vùng che loại này.
- Ngưỡng là đề xuất. Nếu một ngưỡng không đạt được do giới hạn font, ghi ngoại lệ vào báo cáo QA, không nới ngầm.
- Trị số bán kính bo góc có sai số đo ±3U nên chỉ kiểm bằng A8.

---

## 5. Cấu trúc mã nguồn đích

| File | Nội dung (ID trong master-spec) |
|---|---|
| `src/mcs.cls` | Nạp module, `geometry`, tuỳ chọn class |
| `src/def/mcs-colors.def` | `COL-*`, `TINT-*` |
| `src/def/mcs-fontprofile-free.def` | Họ chữ và hệ số hiệu chỉnh |
| `src/def/mcs-metrics.def` | `GEO-*`, `VR-*`, `STR-*`, `RAD-*` |
| `src/modules/mcs-core.sty` | `\mcsU`, cỡ chữ `TYP-*`, lưới baseline, chọn bộ màu |
| `src/modules/mcs-pagedeco.sty` | CMP-01, 03, 10; sáu page style |
| `src/modules/mcs-headings.sty` | CMP-02, 11, 32 |
| `src/modules/mcs-toc.sty` | CMP-04…09 |
| `src/modules/mcs-lists.sty` | CMP-12…15, 17 |
| `src/modules/mcs-exercises.sty` | CMP-16, 27, 28 |
| `src/modules/mcs-boxes.sty` | CMP-22…25, 33, 34 |
| `src/modules/mcs-math-figures.sty` | `\ng`, CMP-29…31, 35, 36 |
| `src/modules/mcs-opener.sty` | CMP-18…21, 26 |
| `src/modules/mcs-index.sty` | CMP-37 |

### API công khai dự kiến

| Lệnh hoặc môi trường | Việc |
|---|---|
| `\mcsTheme{<preset>}` | Đặt `base`, `accent` và **khai lại ba tint** |
| `\mcsChapter[<khoá>]{<số>}{<tên>}` | Đặt bộ đếm, tab chạy, màu chương |
| `\mcsHero[style=outline\|filled]{<chữ>}` | CMP-02 |
| `\mcsSection{<tên>}`, `\mcsSubsection{...}`, `\mcsMinor{...}` | CMP-32, 11C, 11D |
| `mcsexercise[<khoá>]`, `\mcsq[extend\|challenge]`, `mcsparts[<số cột>]` | CMP-27, 28, 16 |
| `mcsexample`, `\mcsSolution` | CMP-22C và đường chấm |
| `mcscallout{tech\|invest\|activity}[width=column\|full]` | CMP-33 |
| `mcsdual[<tỉ lệ>]`, `\mcsPair{<trái>}{<phải>}` | CMP-22, 23, 24; mảnh `first\|middle\|last` |
| `\ng{<số>}`, `\mcsBox` | Số âm, ô điền |
| `mcsindex`, `\mcsentry[<cấp>]{...}` | CMP-37 |

Tên lệnh được chốt khi hiện thực module tương ứng.

---

## 6. Các mốc

Cỡ việc là ước lượng tương đối (S, M, L), không phải thời gian.

### M0. Chuẩn hoá dự án (S) · **xong**
- [x] Đổi tên bốn file phần thành `p01_toc.md` … `p04_chapter-content-index.md` theo quy ước `pXX_<slug>.md`.
- [x] Xử lý bản `AI_PROJECT_STRUCTURE_GUIDE.md` ở gốc dự án: **đã xoá** theo quyết định của người dùng.
- [x] Điền `README.md`, `CHANGELOG.md`.
- [x] Viết `ADR-001_lualatex-chinh.md`, `ADR-002_ten-goi-va-bo-tri.md`, `ADR-003_don-vi-u-va-kho-giay.md`.
- [x] Cập nhật mục 15 của master-spec theo D4.
- [x] Đọc và chạy `tools/check_structure.py`.

**Kết quả cổng cấu trúc (2026-11-29):** dự án báo `[PASS]` sau khi xoá bản trùng từng byte. Bản quy ước dùng chung vẫn nằm ở `Book/`.

**Xong khi:** kiểm tra cấu trúc báo `[PASS]`, hoặc mỗi lỗi còn lại có ghi lý do.

### M1. Bộ đo đối chiếu (M) · **xong**
- [x] `tests/scripts/extract_refs.py`: trích trang gốc vào `build/ref/`.
- [x] `tests/scripts/measure_probes.py`: thư viện đo dùng chung.
- [x] `tests/scripts/compare_pages.py`: chế độ `spec` và `candidate`; ảnh chồng, ảnh lệch, báo cáo trong `build/compare/`.
- [x] `tests/scripts/verify_harness.py`: kiểm tra chính bộ đo.
- [x] `tests/fixtures/geometry.json`: 205 điểm đo trên 19 trang.

**Tiêu chí và kết quả (2026-11-29):**
1. So trang gốc với chính nó cho độ lệch 0. **Đạt:** 205/205.
2. Dịch 3 px thì A1 và A3 báo lỗi. **Đạt:** cả 181 điểm đo vị trí (A1–A4) báo lỗi; thử riêng trục x (130 điểm) và trục y (68 điểm) cũng không lọt. Dịch 1 px không báo oan.
3. Thiếu `raw/` thì báo "bỏ qua". **Đạt:** mã thoát 77.
4. Điểm đo trên trang gốc khớp đặc tả trong ±2U (màu ±6 mức). **Đạt** ở 198 điểm có trị số. 7 điểm đo bề rộng dòng không có trị số trong đặc tả nên **chưa kiểm chứng**. Không phải sửa trị số nào của đặc tả.

**Ghi chú hiệu chỉnh bộ đo:** 29 điểm đo phải đổi cửa sổ, hàng đo hoặc ngưỡng màu sau lần chạy đầu; **không trị số kỳ vọng nào bị đổi**.
- Nét 2–4U trên nền trắng bị JPEG làm lem màu: dùng ngưỡng ≈ mức phủ 50% (`thin_stroke`, `tol=275`). Ngưỡng này cũng nhận chữ đen, nên cửa sổ phải hẹp.
- **Không đo cạnh trong cung bo góc.** Bài thử dịch ảnh phát hiện các điểm đo như vậy vẫn báo đạt khi lệch 3 px.
- Số đo thụt lề trong đặc tả là **gốc chữ**; bộ đo đo **mực**. Không chọn dòng mở đầu bằng "1" (lệch ≈3U).

**Giới hạn:** đối chiếu đặc tả chỉ phủ các điểm đã khai, không phải mọi trị số. Chưa có điểm đo cho tr.24, và độ nhạy của A5/A6 mới thử trên ảnh tự vẽ. Điểm đo cho thành phần của mốc sau được bổ sung khi tới mốc đó.

### M2. Nền tảng và khung trang (M) · **xong**
- [x] Thử nghiệm kỹ thuật (`tests/cases/test-spike-mechanics.tex`): đơn vị `\mcsU`, định vị theo trang, bóng mờ, lưới baseline, kéo giãn font, tab đè khung `tcolorbox`.
- [x] `mcs.cls`, ba file `.def`, `mcs-core`, `mcs-pagedeco`.
- [x] Page style: `mcs-toc-first`, `mcs-toc-cont`, `mcs-front`, `mcs-opener`, `mcs-chapter`, `mcs-index`.
- [x] Hoạ tiết dải của chương: asset giữ chỗ tự vẽ.

**Trang đích:** khung của tr.5, 8, 9, 319, 320. **Đạt:** A1, A2, A7.
**Kiểm thêm:** biên dịch với khổ 195×255 qua tuỳ chọn class; bố cục theo tỉ lệ không đổi.

**Kết quả (2026-11-29):**
- Sáu cơ chế đạt. Sai số `\mcsU` trên cả bề rộng trang ≈0,014U.
- Khung trang đạt **92/92** điểm đo nhóm `frame` trên 12 trang (3, 4, 5, 7, 8, 9, 32, 33, 37, 49, 319, 320), ở cả hai khổ. Các điểm đo ngoài nhóm **bị bỏ qua** vì thuộc mốc sau.
- Khối chữ: x 84–1003 (trang lẻ), 101–1020 (trang chẵn); baseline 116, 140, 164, 188, 224.
- Ca âm tính: tên quá dài trên tab sinh `Class mcs Warning`.

**Đã sửa trong quá trình làm:**
- Tab chạy từng **trống chữ** vì hộp chữ dựng trong `tikzpicture`. Điểm đo khung không thấy lỗi này; kiểm tra log sạch và ca âm tính bắt được. Hệ quả: **A1, A2, A7 không chứng minh chữ đã hiện**.
- Soi ảnh đặt cạnh nhau phát hiện đặc tả thiếu **quầng trắng của folio** (CMP-10). Đã sửa đặc tả, class và thêm sáu điểm đo (nhóm `M9`). Trên bản dựng, quầng được kiểm trên nền màu của ca thử.

**API hiện có:** `\mcsTheme{front|ch1|ch2|ch3|back}`, `\mcsRunningTitle{..}`, `\mcsRunningChapter{số}{tên}`, tuỳ chọn class `trim=210x275|195x255`. Ba lệnh đầu là **ranh giới trang** (tự `\clearpage`). `\pagestyle` đặt **sau** các lệnh này, vì nó áp cho trang đang dựng.

**Chưa làm hoặc còn lệch:** A8 mới soi ở dải, tab và folio, chưa được người dùng duyệt. Hoạ tiết dải khác bản gốc (giữ chỗ). Chuyển sang M3: hình và bề rộng chữ số folio ("319" ≈33U so với ≈31U), font chữ trên tab.

### M3. Hiệu chỉnh font (M) · **xong**
- [x] Tờ mẫu chữ cho từng kiểu có chuỗi mẫu, đặt cạnh ảnh cắt từ trang gốc (`build/specimen/`).
- [x] Chốt `TYP-H-SANS`: ≈22,1U, giãn 1,086.
- [x] Đề xuất font bo tròn (QT VAGA Round) và viết tay (Comic Neue), giấy phép tự do.
- [x] Ghi hệ số vào hồ sơ font.
- [x] **Cổng duyệt (2026-11-29):** người dùng chọn "Alfa cho tab" (`docs/adr/ADR-004_font-the-va-hieu-chinh.md`).

**Đạt:** A5, A6 trên các chuỗi mẫu của spec. **Cổng duyệt:** người dùng duyệt tờ mẫu.

**Kết quả (2026-11-29):**
- A5: **15/15** mẫu Times đạt (trung vị 0,15%, lớn nhất 0,76%).
- A6: **48/51** đạt (trung vị 0,44%). Ba mẫu vượt ngưỡng là **ngoại lệ**, không tính là đạt: `h-sans` tr.13 (+3,30%), `minor` tr.24 (−3,70%), `call` tr.20 (+3,06%).
- Phép đo dựng bằng chính `mcs.cls`.

**Giới hạn:**
- Hệ số được khớp và nghiệm thu **trên cùng bộ chuỗi mẫu**, chưa thử trên chuỗi độc lập. Kiểu có 1 mẫu (`body-bold`, `sign`) không nói được gì về khả năng khái quát.
- A5, A6 chỉ đo bề rộng. Độ đậm nét và hình chữ không có ngưỡng; chữ slab nhạt hơn bản gốc rõ rệt.
- `runch-num` và `hand` chưa khớp; TYP-NUM, TYP-SUB, TYP-QNUM, TYP-MATH, TYP-EXTAB cỡ nhỏ khác sẽ khớp khi dựng thành phần.
- Chuỗi mẫu chép từ sách nằm trong `raw/calibration/` (không commit); máy không có `raw/` thì `verify_type.py` báo bỏ qua.

**Đã sửa kèm:** `\pagestyle{empty}` trước đó **không tắt** dải, tab và folio; nay tắt, có kiểm thử.

### M4. ToC (M) · **xong, có 3 ngoại lệ**
`mcs-headings` (CMP-02A), `mcs-toc`. **Trang đích:** 3, 4. **Đạt:** A1, A3–A7, A8.

**Kết quả (2026-11-29):**
- Hành vi trên ca thử tự viết: đạt (thụt lề, tự xuống dòng và ngắt tay, số trang ở dòng cuối, khoảng cách khối, hai loại trang; cảnh báo khi cột tràn hoặc tiêu đề lớn quá rộng).
- Mọi điểm đo fixture trên tr.3–4, không lọc nhóm: **32/32** (A1, A3, A4, A7 và các mục khác có điểm đo).
- So **từng dòng** (`verify_toc.py`; bộ so đã tự kiểm bằng ảnh dịch):

| Chỉ số | Đạt | Lệch trung vị | Lớn nhất |
|---|---|---|---|
| A3 baseline | **415/415** | 1,00U | 2,00U |
| A4 vị trí | **415/415** | 0,00U | 2,00U |
| A5 bề rộng Times | 258/259, 1 ngoại lệ | 0,44U | 2,36U |
| A6 bề rộng slab | 46/48, 2 ngoại lệ | 0,96U | 3,24U |

- **Quyết định Q6:** nâng sàn từ 1U lên 2U. Lý do: trên **trang gốc**, cùng một chuỗi in 19 lần đã dao động tới ±0,76U (ảnh quét tr.3–4 hơi nghiêng và nhoè).
- **Độ nhạy theo sàn:** 1U → 281/307; 1,5U → 296/307; 2U → 304/307. Số 282 và 305 từng báo trước đó là **sai** do làm tròn trước khi so; đã sửa.
- **Ngoại lệ** (`tests/fixtures/toc-exceptions.json`, không tính là đạt): hai số trang đậm (lệch 3,08U và 2,11U) và một tên mục ngắn (lệch 2,004U). Mục thứ ba được ghi **sau** khi người dùng chọn 2U.
- **A8:** đã soi đặt cạnh nhau và ảnh chồng; chưa được người dùng duyệt.

**Hiệu chỉnh trong M4** (khớp trên chính dữ liệu tr.3–4):
- `toc-sec` 19,05U → **18,97U** (khớp lại bằng 131 dòng thay vì 3 mẫu); `verify_type.py` vẫn đạt.
- Thêm `toc-pnum`, `toc-pnum-ch`: chữ số số trang của bản gốc hẹp hơn (hệ số 0,973 và 0,953).
- Bộ đo: ô số của dòng đậm rộng hơn; baseline của số trang đo theo đáy mực.

**API:** `\mcsHero{..}`, `\mcsTocPage[baseline]{cột trái}{cột phải}`, `\mcsTocChapter`, `\mcsTocSection`, `\mcsTocClosing`, `\mcsTocUnit`, `\mcsTocBack`, `\mcsTocGap`; ngắt dòng tay bằng `\\`.

**Chưa làm:** nối với `.toc` tự động của LaTeX (mục lục hiện khai bằng tay, ngắt cột tay theo GR-12).

### M5. Introduction (S) · **xong, có 3 ngoại lệ**
`mcs-lists` (CMP-12…15, 17), CMP-11A, CMP-16. **Trang đích:** 5. **Đạt:** A1, A3–A7, A8.

**Kết quả (2026-11-29):**
- Hành vi trên ca thử tự viết: đạt (nhịp dọc, thụt hai cấp, hình dạng và vị trí dấu đầu dòng, hộp số câu không làm giãn dòng, cột mở đầu bằng tiêu đề hoặc danh sách).
- Mọi điểm đo fixture trên tr.5, không lọc nhóm: **29/29**.
- So từng dòng và từng dấu đầu dòng:

| Chỉ số | Đạt | Lệch trung vị | Lớn nhất |
|---|---|---|---|
| A3 baseline | **102/102** | 1,00U | 2,00U |
| A4 vị trí | **102/102** | 0,00U | 2,00U |
| A5 bề rộng Times | 97/100, 3 ngoại lệ | 1,02U | 5,62U |
| A6 bề rộng font thế | **2/2** | 0,60U | 0,60U |

- **Ngoại lệ** (`tests/fixtures/intro-exceptions.json`, không tính là đạt; **người dùng chấp nhận ngày 2026-11-29**): ba dòng hẹp hơn bản gốc 1,03–1,41%.
- **A8:** đã soi đặt cạnh nhau; chưa được người dùng duyệt. Ký hiệu ® hơi to và cao hơn bản gốc.

**Lỗi đã sửa:**
- **Class làm mất ligature TeX** ở mọi kiểu chữ khai từ M3: `--` hiện thành hai gạch nối. Không bài đo nào trước đó bắt được. Nay có `tests/cases/test-type-ligatures.tex` (đã xác nhận nó báo lỗi khi bỏ bản sửa), chạy trong `verify_frame.py`.
- Khoảng cách sau dấu câu: bật `\frenchspacing`.

**Sửa đặc tả và hiệu chỉnh:**
- VR-BODY của Introduction: **24,0U**, không phải 24,13U (24,13 lệch tới 6U so với baseline tr.5; 24,0 lệch tối đa 2U).
- Kiểu `runin` cho nhãn đầu mục: Times đậm co 0,963 (trung vị 13 nhãn). Nhãn lời tác giả giữ `body-bold` không co.
- Trang này có hai chỗ chỉnh tay (−4U, +2U) theo GR-12.

**Bộ đo:** tách `compare_lines.py` dùng chung với M4 (kết quả M4 không đổi); thêm bước loại mẩu chữ của dòng bên lọt vào khung đo, có tự kiểm.

**API:** `\mcsIntroRhythm`, `\mcsColumns[baseline]{trái}{phải}`, `\mcsAdjust{U}`, `\mcsUnitHeading`, `mcsbullets` (lồng được một cấp), `\mcsFeature`, `\mcsRunIn`, `\mcsNoteLabel`, `\mcsSignature`, `\mcsQBox` và `\mcsQBox*`, `\mcsTextSup`.

**Chưa làm:** font toán chưa cấu hình (M6); `qnum` chưa khớp số đo.

### M6. Lõi nội dung chương (L) · **đã dựng, chưa đạt**
CMP-32, 11B–D, 27, 28, 16, 22C, 14C, `\ng`, bảng 29A và 29B.

**Trang đích:** 9, 15, 33. **Đạt:** A1, A3–A7, A8.
**Ca kiểm thử:** khối bài tập ngắt qua cột và trang không lặp tiêu đề; số câu reset theo Exercise; Example đánh số liên tục; tiêu đề mục 2 dòng; câu 16A và 16B không làm giãn dòng.

**Kết quả (2026-11-29).** `python tests/scripts/verify_chapter.py` trả mã 1.
- Phần A (hành vi): đạt toàn bộ.
- Phần B: nguồn hiệu chỉnh biên dịch sạch; mọi điểm đo A1/A2/A7 của fixture trên ba trang đạt; bản dựng không có mực ở nơi trang gốc để trống; bộ so tự kiểm đạt (gốc so gốc lệch 0, dịch 3 px bị báo lỗi). Từng dòng **chưa đạt**:

| Trang | A3 | A4 | A5 | A6 | Không đo được trên bản dựng |
|---|---|---|---|---|---|
| 33 | 214/214 | 214/214 | 200/214 | – | 2 |
| 15 | 162/162 | 161/162 | 143/152 | 9/10 | 3 |
| 9 | 213/213 | 213/213 | 199/200 | 11/13 | 1 |

Bảng trên là sau lượt chỉnh tiếp. Số phép đo không đạt giảm từ khoảng 65 còn 34; riêng A5 của tr.33 giảm một (201 → 200) do đổi cỡ dấu nhân.

- Còn 34 phép đo không đạt:
  - A5, 24 (tr.33: 14; tr.15: 9; tr.9: 1): lệch ≤ 5U, phần lớn là chuỗi toán hoặc chuỗi ngắn 3U so với sàn 2U.
  - Không đo được trên bản dựng, 6: bề rộng chênh khoảng 6–14U. Ba dòng văn xuôi tr.15 hẹp hơn dòng thường ≈3% trên trang gốc (nhiều khả năng bản gốc ép riêng từng dòng).
  - A6, 3: hai là chữ số "1" đứng riêng hoặc trong số mục (hình chữ của font thế hẹp hơn).
  - A4, 1: số "10" trên tab EXAMPLE của tr.15, cũng do chữ số "1".
- Chỉnh tay đã làm trong nguồn hiệu chỉnh (GR-12): khoảng đứng `\mcsAdjust`; khoảng giữa số và đơn vị (1,8U) và sau mũi tên ở Example 10; một khoảng trắng đôi trên tr.9; vị trí một ô bảng và hai dấu âm treo trên tr.33; hạ riêng số câu 2 của tr.9 thêm 3U (bản gốc đặt lệch; ghi đè lệnh nội bộ, chỉ trong nguồn đó).
- **Không** co giãn dòng cho vừa bề rộng của bản gốc: dòng làm vậy sẽ đạt A5 theo cách dựng, không còn chứng minh được gì.
- Cỡ dấu nhân được dò chung trên cả ba trang (1,2 → 1,3; số phép đo không đạt trong phép dò giảm 45 → 34). Nhiều tổ hợp cho cùng kết quả; chọn tổ hợp thay đổi ít nhất.
- **Chưa thêm ngoại lệ nào.** Việc chấp nhận ngoại lệ do người dùng quyết.
- A8: người dùng chưa duyệt.
- Vùng che (M11 phải bỏ hết): tr.9 sáu vùng bóng thoại và tranh nhân vật (đến M7) cùng một ảnh chụp (đến M11); tr.15 một vùng bóng thoại và tranh (đến M7).
- Phép đo đoạn tự dò khác M4/M5: baseline theo đáy mực, bề rộng theo hai mép mực, ngưỡng tương phản 110, tô nền các nét nằm phần lớn ngoài cửa sổ; cửa sổ rộng theo dung sai.
- Tham số hiệu chỉnh trên chính trang đích: khoảng cách toán toàn cục (dò lưới 27 tổ hợp trên tr.33; cỡ dấu nhân dò thêm trên ba trang), vị trí cột và khoảng `\mcsAdjust` trong nguồn hiệu chỉnh (GR-12). Số liệu vì thế không chứng minh class khớp trang chưa dùng để hiệu chỉnh.
- Cỡ `qnum`, `q-label` chưa hiệu chỉnh riêng.

### M7. Hộp chức năng và hình toán (L) · **đã dựng, chưa đạt**
CMP-33A/B/C, 34, 29C, 30, 31, 35, 36.

**Trang đích:** 19, 23, 24, 28. **Đạt:** A1, A3, A4, A7, A8 (che asset).
**Ca kiểm thử:** hộp rộng một cột và toàn khối.

**Kết quả (2026-11-29).** `python tests/scripts/verify_boxes.py` trả mã 1.
- Phần A (hành vi) đạt: CMP-33 (ba loại, một cột và toàn khối), 34, 35, 31, lưới ô.
- CMP-29C, trục số (CMP-30) và CMP-36 chỉ được kiểm là biên dịch sạch trong ca thử. 29C và trục số còn được so trên tr.24 và tr.23.
- CMP-34 và CMP-36 **không có trên trang đích nào**, nên chưa được đối chiếu với trang gốc.
- Phần B: mọi điểm đo A1/A2/A7 trên bốn trang đạt; đặc tả đo trên trang gốc 237 PASS, 0 FAIL. M7 không chấm bề rộng. Từng đoạn:

| Trang | A3 | A4 | Không đo được trên bản dựng | Đo được trên trang gốc (cần ≥95%) | Mực thừa |
|---|---|---|---|---|---|
| 19 | 74/75 | 73/75 | 0 | 75/81, **không đạt** | 0 |
| 23 | 128/139 | 133/139 | 0 | 139/142 | 1 |
| 24 | 85/88 | 86/88 | 6 | 94/102, **không đạt** | 0 |
| 28 | 85/88 | 85/88 | 5 | 93/100, **không đạt** | 1 |

- Đoạn không đo được trên trang gốc phần lớn là chữ chồng dòng, chữ xoay hoặc cao hơn một dòng (giới hạn của bộ so tự dò); chúng không được tính là đạt.
- Nhóm lệch còn lại: chữ viết tay trong bóng thoại (font thế khác bề rộng, dòng canh giữa nên mép trái lệch theo); số có chữ số "1" trên tab; nhãn trên bảng trò chơi và bảng ví dụ của tr.28; vài hàng toán.
- **Chưa thêm ngoại lệ nào.** A8 chưa được người dùng duyệt.
- Vùng che: chỉ còn tranh và ảnh (asset giữ chỗ, đến M11). Không còn vùng che "đến M7". Trang 24 được thêm vào fixture.
- Hình riêng của trang (bảng trò chơi và bảng ví dụ tr.28, vị trí ô đố tr.23) được vẽ trong nguồn hiệu chỉnh, không phải thành phần của class. Vị trí và khoảng đứng trong nguồn hiệu chỉnh được chỉnh tay (GR-12), nên số liệu không chứng minh class khớp trang chưa dùng để hiệu chỉnh.
- Cỡ `hand`, `hand-sm` (Comic Neue) chưa hiệu chỉnh bề rộng; vẫn chờ duyệt font (ADR-004).

**Tác động lên M6** (tr.9, tr.15 nay có bóng thoại; dòng trong bóng chỉ chấm A3, A4):

| Trang | A3 | A4 | A5 | A6 | Không đo được trên bản dựng |
|---|---|---|---|---|---|
| 33 | 214/214 | 214/214 | 200/214 | – | 2 |
| 15 | 163/165 | 163/165 | 143/152 | 9/10 | 5 |
| 9 | 217/219 | 215/219 | 198/200 | 11/13 | 2 |

Ngoài các dòng trong bóng thoại, thay đổi duy nhất là lỗi A4 ở tab EXAMPLE 10 đã hết nhờ chỉnh khoảng giữa chữ và số. Hệ quả phụ: trình trích chữ có thể đọc tab thành "EXAMPLE1", không có dấu cách.

### M8. Summary và Consolidation (L) · *rủi ro kỹ thuật cao* · **đã dựng, chưa đạt**
CMP-22B, 23, 24, 25 với ba kiểu mảnh.

**Trang đích:** 8 (mảnh tiếp BYS), 32–36. **Đạt:** A1–A4, A7, A8.
**Ca kiểm thử:** hai hàng đối xứng cao bằng nhau khi bên trái hoặc bên phải dài hơn; hộp ba mảnh có đúng nút ▷ và ◁; mảnh tiếp kế thừa bề rộng và tỉ lệ.
**Giới hạn:** chia trang giữa các hàng làm bằng tay. Hàng cao hơn phần trang còn lại phải **báo lỗi**, không được tràn ngầm.

**Kết quả (2026-11-29).** `python tests/scripts/verify_dual.py` trả mã 1.
- Phần A (hành vi) đạt, gồm ba ca phải báo lỗi (hộp vượt vùng thân; nội dung cao hơn đáy đã khai; mảnh tiếp không có mảnh đầu).
- Cơ chế: panel đôi viết bằng TikZ và hộp TeX, vẽ ở lớp phủ theo toạ độ trang; chiều cao hàng đo từ hộp chữ. Không dùng `tcolorbox`.
- Phần B (M8 chỉ chấm A3, A4):

| Trang | A3 | A4 | Không đo được trên bản dựng | Mực thừa | Ghi chú |
|---|---|---|---|---|---|
| 8 | 162/166 | 161/166 | 0 | 0 | Đã dựng cả trang |
| 32 | 131/133 | 125/133 | 0 | 0 | Đo được trên trang gốc 133/143 (**dưới 95%**); một phép tự kiểm của bộ so không đạt |
| 33 | 216/216 | 216/216 | 0 | 0 | Đạt mọi kiểm tra của M8 |
| 34 | 91/92 | 90/92 | 0 | 0 | |
| 35 | 110/114 | 112/114 | 3 | 3 | |
| 36 | 80/85 | 85/85 | 8 | 5 | Các đoạn không đo được phần lớn là dòng bản gốc hẹp hơn ≈3% |

- Điểm đo của fixture trên các trang đã dựng đều đạt; đặc tả đo trên trang gốc 242 PASS, 0 FAIL.
- **Chưa thêm ngoại lệ nào.** A8 chưa được người dùng duyệt.
- Vùng che mới: tranh nhân vật (tr.8: hai; tr.35: một), ảnh chụp tr.32, và **hình thang đo của câu 5 trên tr.32 chưa vẽ** (đến M11; không phải asset).
- Tr.32: bộ so không phát hiện được việc dịch 3 px theo x ở một ô bảng (x373–428, y1228–1240), nên A4 của ô đó không đáng tin. Nhiều đoạn không đo được trên trang gốc là phân số và ô bảng.
- Sơ đồ của câu 8 và trục số của câu 2 trên tr.32 được vẽ trong nguồn hiệu chỉnh. Đệm ô của bảng tr.32 hẹp hơn tr.33 và được đổi trong nguồn đó.
- Khoá `norules` của `mcsdual` (mảnh tiếp trên tr.8 không có nét ngăn hàng) chỉ được kiểm qua so tr.8, chưa có ca thử hành vi riêng.
- Trục số, mũi tên, vòng khoanh và sơ đồ giá trị theo vị trí trên tr.34–36 được vẽ trong nguồn hiệu chỉnh (`calib-figures.tex`), không phải thành phần của class.
- Khoảng cách trong panel khác nhau giữa các trang gốc nên là tham số: số mục panel phải cách vạch chia 26 (tr.8: 32); chữ cách số 29 (tr.35: 34; tr.36: 35; tr.8: 33).
- CF: đáy khung hộp tiếp trên tr.8 đo được 420, không phải 417.
- Hai lỗi của class tìm ra khi dựng: `\\` trong ô panel ngắt đoạn thay vì ngắt dòng; chữ cái ý con không bắt đầu lại ở mỗi ô.
- M6 và M7 chạy lại sau M8: số liệu không đổi.

### M9. Mở chương (M) · **đã dựng, chưa đạt**
`mcs-opener` (CMP-18…21, 26), 22A. Hoạ tiết, số chương và ảnh dùng asset giữ chỗ có đúng kích thước.

**Trang đích:** 7, 37, 49. **Đạt:** A1, A3, A4, A7, A8 (che asset).
**Ca kiểm thử:** đổi bộ màu giữa ba chương, tint cập nhật đúng.

**Kết quả (2026-11-29).** `python tests/scripts/verify_opener.py` trả mã 1.
- Phần A (hành vi) đạt: ba bộ màu liên tiếp với nền, hai tint, khung, tab, hình số chương, tên chương, folio đúng màu; bộ đếm đặt lại; khung trang chương trở lại ở trang sau; hai ca phải báo lỗi.
- A1, A7: mọi điểm đo trên ba trang đạt (đã thêm điểm đo cho tab "Before you start"); đặc tả đo trên trang gốc 248 PASS, 0 FAIL.
- A3, A4 từng đoạn **chưa đạt**:

| Trang | A3 | A4 | Không đo được trên bản dựng | Đo được trên trang gốc (cần ≥95%) |
|---|---|---|---|---|
| 7 | 52/53 | 49/53 | 3 | 56/63, **không đạt** |
| 37 | 56/56 | 55/56 | 0 | 56/61, **không đạt** |
| 49 | 58/59 | 56/59 | 3 | 62/69, **không đạt** |

- Tr.49: bộ so không phát hiện việc dịch 3 px theo x ở một đoạn của tên chương (x554–670), nên A4 của đoạn đó không đáng tin.
- **Giới hạn của bộ so tự dò:** chỉ dò chữ tối hơn nền, nên **chữ trắng trên tab không được so** (cũng áp cho tab Summary ở M8 và tên hộp CMP-33 ở M7). Ảnh chồng cho thấy tab "Before you start" từng lệch ≈8U; đã sửa và thêm điểm đo.
- Vùng che (đến M11): hoạ tiết nền ngoài thẻ, hình số chương, ảnh dán. Cả ba là **hình giữ chỗ**: đúng vị trí và kích thước gần đúng, không giống hình gốc. Chiều nghiêng của ảnh giữ chỗ từng sai và bị vùng che giấu; đã sửa, thêm kiểm hành vi.
- Hình trong hộp "Before you start" (dải ô, hình quạt, lưới, vòng quay) vẽ trong nguồn hiệu chỉnh.
- Trị khác nhau giữa ba trang gốc và được khai trong nguồn hiệu chỉnh: bề rộng hình số (50 / 85 / 83), vị trí tên chương (tr.49: x 243, baseline 231), đỉnh và đáy từng hộp, vạch chia (420 / 561 / 420), vị trí tab (tr.7, 37: x 117; tr.49: 120).
- **Chưa thêm ngoại lệ nào.** A8 chưa được người dùng duyệt.
- M8 chạy lại sau thay đổi ở panel đôi: số liệu không đổi. M6, M7 chỉ chạy lại phần hành vi.

### M10. Index (S) · **đã dựng, chưa đạt**
CMP-02B, `mcs-index`. **Trang đích:** 319, 320. **Đạt:** A1, A3–A7, A8.

**Kết quả (2026-11-29).** `python tests/scripts/verify_index.py` trả mã 1.
- Phần A (hành vi) đạt, gồm bốn ca phải báo lỗi (cột thấp hơn đáy đã khai; cột tràn vùng thân; cấp mục không có; kiểu tiêu đề không có).
- Mọi điểm đo của fixture đạt (tr.319: 22, tr.320: 11); đặc tả đo trên trang gốc 251 PASS, 0 FAIL. Đã thêm ba điểm đo cho chữ trắng của tiêu đề vì bộ so tự dò không thấy chữ trắng.
- Đo được 100% đoạn dò thấy trên trang gốc.

| Trang | A3 | A4 | A5 | Không đo được trên bản dựng |
|---|---|---|---|---|
| 319 | 223/223 | 223/223 | 222/223 | 1 |
| 320 | 226/227 | 227/227 | 226/227 | 0 |

- Còn lại: tr.319 hai dòng của cùng một mục, bản gốc hẹp hơn 5–7U; tr.320 một dòng rộng hơn 4U, và một dòng lệch 3U theo chiều đứng. Lệch đứng là do đáy các cột của tr.320 trên bản gốc không bằng nhau (cột 1 ≈1291, cột 2, 3 ≈1293; đặc tả ghi 1292±1), còn bản dựng khai chung 1293.
- **Ba phép tự kiểm của bộ so không đạt:** dịch 3 px không bị phát hiện ở một đoạn trên tr.319 (theo y) và hai đoạn trên tr.320 (một theo x, một theo y); chỉ số của các đoạn đó theo trục tương ứng không đáng tin.
- Khoảng ngăn nhóm trên tr.319 và ba cột đầu tr.320 do class tự giãn cho bằng đáy, không chỉnh tay. Việc chia mục vào cột và chỗ ngắt dòng khai tay (GR-12). Cỡ chữ `index` giữ nguyên từ M3.
- **Chưa thêm ngoại lệ nào.** A8 chưa được người dùng duyệt.
- Không có vùng che nào trên hai trang này.
- M0–M5 chạy lại đạt; M6–M9 chạy lại phần hành vi đạt; riêng tr.32 (dùng chung tiêu đề lớn) so lại, số liệu không đổi.

### M11. Hoàn thiện (M) · **xong phần của mốc; dự án chưa nghiệm thu trọn**
- [x] `examples/showcase.tex` với **nội dung tự viết**, dùng mọi thành phần công khai.
- [x] `docs/user-guide.md`, `docs/api-reference.md`.
- [x] `reviews/rev-001_2026-11-29_qa-audit.md`: bảng độ lệch từng trang đích, ngoại lệ, hạng mục chưa đạt.
- [x] Đồng bộ master-spec với các trị số đã hiệu chỉnh; cập nhật `CHANGELOG.md`.

**Xong khi:** `latexmk examples/showcase.tex` chạy sạch; mọi trang đích có kết quả đo hoặc ngoại lệ được ghi.

**Kết quả (2026-11-29).**
- `latexmk examples/showcase.tex` chạy sạch (10 trang). `verify_showcase.py` đạt: showcase dùng và api-reference mô tả mọi lệnh, môi trường, khoá công khai; hình học ba thang đo; phụ lục đặc tả khớp mã.
- Năm ví dụ trong `docs/user-guide.md` đã được biên dịch sạch một lần khi viết; chưa có bộ kiểm tự động cho chúng.
- Master-spec: thêm mục 18 (trị số hiện hành, sinh bằng `sync_spec.py`); sửa các đoạn cũ ở mục 5, 15, 17. Các số đo phân tích ở những mục khác được giữ nguyên.
- 20 trang đích đều có kết quả đo trong rev-001. **M6–M10 vẫn chưa đạt**, chưa có ngoại lệ, A8 chưa duyệt.
- Thêm `\mcsdial`, `\mcsthermometer`, `\mcsruler` và bỏ vùng che thang đo trên tr.32. Không còn vùng che cho thành phần thuộc mốc sau; các vùng che còn lại phủ lên asset, đổi `until` thành "có asset thật".
- Số liệu ở các mục M6–M10 bên trên là tại thời điểm từng mốc; **số liệu mới nhất ở rev-001** (tr.32 có thêm các đoạn trong thang đo).

---

## 7. Phụ thuộc và thứ tự

```text
M0 → M1 → M2 → M3 ─┬→ M4 → M10
                   └→ M5 → M6 ─┬→ M7
                               └→ M8 → M9
M7, M9, M10 → M11
```

- M10 đi sau M4 vì Index dùng CMP-02B trong `mcs-headings`.
- M5 đi trước M6 vì M6 dùng danh sách và CMP-16.
- M9 đi sau M8 vì hộp "Before you start" dùng panel đôi.
- M6 và các mốc sau chỉ bắt đầu khi hồ sơ font đã được duyệt ở M3. Đổi font muộn sẽ buộc ngắt lại mọi trang tĩnh.

**Mỗi mốc kết thúc bằng:** biên dịch sạch bằng `latexmk` (đầu ra vào `build/`), chạy so sánh, tóm tắt kết quả cho người dùng, rồi mới commit khi được yêu cầu.

---

## 8. Rủi ro

| Rủi ro | Ảnh hưởng | Xử lý |
|---|---|---|
| Không có font slab, sans gốc | Hình chữ và chỗ ngắt dòng lệch | Hồ sơ font (D5); ngắt tay; ngưỡng A6 riêng |
| Trị số trong spec sai hoặc chỉ đo trên ít mẫu | Dựng đúng spec nhưng lệch trang gốc | M1 đo lại trên trang gốc; sửa spec trước, sửa code sau |
| Hàng đồng bộ và hộp nhiều mảnh | Vỡ bố cục khi đổi nội dung | Chia tay, có kiểm tra tràn |
| Bóng mờ và lớp trong suốt | Biên dịch chậm, khác nhau giữa trình xem | Thử ở M2; cho phép thay bằng asset |
| Thiếu mẫu chương 4–19, Review | Thiết kế token màu không đủ tổng quát | Bộ màu khai theo preset, thêm được mà không sửa module |
| Khổ in thật khác 210×275 | Cỡ in sai | D3: mọi thứ theo U, có tuỳ chọn khổ |

---

## 9. Điểm cần bạn quyết định

Mỗi mục có mặc định, nên không chặn việc bắt đầu M0 và M1.

| Mã | Câu hỏi | Mặc định nếu chưa trả lời | Cần trước |
|---|---|---|---|
| Q1 | `AI_PROJECT_STRUCTURE_GUIDE.md` để ở đâu? | **Đã quyết:** xoá bản trong dự án, dùng bản ở `Book/` | Xong |
| Q2 | Bạn có quyền dùng chữ và đồ hoạ của sách gốc không? | Không: áp dụng mục 3 | M1 |
| Q3 | Bạn có font gốc (slab, sans, bo tròn) không? | Không: dùng font tự do | M3 |
| Q4 | Có cần hỗ trợ XeLaTeX không? | Không | M2 |
| Q5 | Lỗi nghi vấn của sách (WL-17): giữ hay sửa trong trang hiệu chỉnh? | Giữ nguyên văn (GR-08) | M4 |
| Q6 | Sàn dung sai bề rộng (A5, A6) cho đoạn ngắn: giữ 1U hay nâng lên 2U, bằng ngưỡng vị trí? Nhiễu của trang gốc là ±0,76U | **Đã quyết:** nâng lên 2U | Xong |

---

## 10. Công cụ đã kiểm tra trên máy

Tại 2026-11-29: LuaHBTeX 1.22.0 và XeTeX (TeX Live 2025); `tcolorbox`, `tikz`, `tabularray`, `enumitem`, `titlesec`, `titletoc`, `paracol`, `tasks`, `fontspec`, `unicode-math`, `geometry`, `eso-pic`; TeX Gyre Termes (cả bản toán), TeX Gyre Bonum, Libre Franklin; `pdftoppm`; Python với PyMuPDF, Pillow, NumPy, SciPy. Không có ImageMagick, nên phép so viết bằng Python.

Với gói TeX, mới kiểm tra **sự có mặt**, chưa biên dịch thử gói nào. `tools/check_structure.py` đã được đọc và chạy ở M0.

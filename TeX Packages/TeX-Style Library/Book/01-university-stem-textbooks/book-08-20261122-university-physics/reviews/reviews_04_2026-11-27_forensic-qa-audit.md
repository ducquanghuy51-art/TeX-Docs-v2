# HỒ SƠ KIỂM TOÁN PHÁP Y — Pearson University Physics Design System

**Ngày:** 2026-11-27 · **Vai trò:** Principal QA Auditor & Typographic Forensic Inspector (Red-Team)
**Phạm vi khóa:** chỉ đối chiếu, phát hiện, phân tích nguyên nhân, chấm điểm, lập bằng chứng. Tài liệu này không chứa kế hoạch sửa hay mã vá.

> **Khai báo xung đột lợi ích.** Phần lớn sản phẩm bị kiểm (plan-002 Phase 0–7, `reviews_01`, `reviews_02`) do chính tác tử này tạo trong cùng phiên, nên đây **không phải kiểm toán độc lập**. Mọi kết luận "đạt" cũ đều bị bỏ và đo lại. Một số kết luận cũ sai (xem §III.4).

---

# PHẦN I — BẢNG ĐIỂM & PHÁN QUYẾT

## I.1 Chế độ kiểm định và giới hạn quan sát

**Mode A (Code vs. Spec), có kiểm chứng thị giác trên PDF đầu ra.** Không đạt Mode C vì **không có PDF gốc** (`chapter_page.pdf`, `section_page.pdf`, `table.pdf`…) trong dự án: chỉ có bản đặc tả văn bản đã giải mã.

| Thành phần | Nội dung |
|---|---|
| Ground truth | `design/design_01…12` (trích dẫn dạng `D03:31` = design_03, dòng 31) và `plans/plan-001` |
| Quyết định cho phép khác bản gốc | Không có tệp ADR. Tôi coi là **ADR** các quyết định người dùng đã ra lệnh thực hiện trong phiên (bảng dưới) |
| `plan-003` | Đã đánh dấu `[x]` và đã áp vào 4 `.sty`. **Chủ dự án đã quyết định: CHƯA DUYỆT** (trả lời "Chưa duyệt" trong chat, sau khi hồ sơ được lập). Mọi khác biệt so với bản gốc do plan-003 gây ra giữ nguyên phân loại `DRIFT` / `DEFECT` |
| Hệ ID | Dự án **không có** ID `COL-*`, `TYP-*`, `CMP-*`, `WL-*`, `ADR-*`, `SCL` (đã tìm trong `design/ plans/ reviews/ api/`: 0 kết quả). ID ở Phần II do kiểm toán viên đặt |
| Artifacts | 4 `.sty`, 16 `.tikz`, 4 test, `demo_01`, `examples/example-001`, `api/`, `tools/` |
| Cách dựng | Sao chép sang scratchpad rồi dựng lại bằng TeX Live 2025. PDF test trong `src/` **cũ hơn** `.sty` (dựng 11-23 04:xx, mã sửa 14:06–14:19) nên không dùng làm bằng chứng. SHA-256 mọi `.sty`/`.tikz` không đổi sau kiểm toán |
| Ca biên | 20 tài liệu `e01…e20`, dựng bằng XeLaTeX (chỉ nằm trong scratchpad, không bền) |

**ADR được công nhận** (căn cứ: lệnh "Làm Phase N" / "Đồng ý"; đây là duyệt theo gói, không phải ký duyệt từng mục):

| Mã | Nội dung | Nguồn |
|---|---|---|
| ADR-1 | Lề inner/outer 48/52pt | plan-002 Phase 2 |
| ADR-2 | EB Garamond `Scale=1.1`, Source Sans Pro, Libertinus Math; pdfTeX là nhánh dự phòng không tiếng Việt | plan-002 Phase 2 |
| ADR-3 | Cổng ký tự/dòng 60–80 | người dùng "Đồng ý" |
| ADR-4 | `#C8321A`, `#7F520F`, `#DB7B26`; gộp `#C81E5A`, `#B91C1C` có điều kiện | plan-002 Phase 3 |
| ADR-5 | Thang tiêu đề 10/12.5/15.5/19.5/24; lưới dọc 4.5pt; khe bước 4.5pt | plan-002 Phase 4 |
| ADR-6 | Ô số chương 125×150pt, R=110pt; zebra dùng `colortbl` | plan-002 Phase 5 |
| ADR-7 | Nhãn hình 8.5pt | plan-002 Phase 6 (ngoại lệ chỉ số 6.5pt **chỉ do tác tử đề xuất**, chưa duyệt riêng) |

**Hệ quả của quyết định về plan-003:** không có mục nào được chuyển sang `ADR-DELTA`; số lỗi và điểm không đổi vì đã tính theo giả định này. Một số dòng `PASS` dựa trên mã do plan-003 thêm vào (ví dụ K29 `\SubsectionHead`, M03 header Summary xếp chồng, V15 `\FigCaption`) vẫn là `PASS (EXACT)` vì đúng bản gốc; chúng **không** đồng nghĩa plan-003 được duyệt, và phải được tính đến khi xử lý phần chưa duyệt.

**Chưa kiểm chứng được:** so sánh pixel với sách gốc, in giấy/đen trắng, ảnh thật, zoom 400% toàn bộ hình, CMYK (Phần IV).

## I.2 Bảng điểm 6 lớp

Điểm là **phán đoán có trừ lỗi** của kiểm toán viên, không phải công thức tự động. Bằng chứng nằm ở Phần II và III.

| Lớp Kiểm định | Trọng số | Điểm | Trạng thái | Nhận định cốt lõi |
|---|---:|---:|---|---|
| 1. Bao phủ & truy vết | 20% | 55 | DEFECT | Thiếu cả mẫu trang Brief Contents, tiêu đề bảng, khối tiền đề TOC, 2 tiểu cột Key Terms, nhiều chi tiết Figure 1.8 |
| 2. SSOT & token | 15% | 45 | DEFECT | `type_audit` FAIL 16 cỡ chữ viết cứng; 39 khoảng cách đứng lệch lưới 4.5pt |
| 3. Thị giác & vi typography | 25% | 52 | DRIFT | Mở đầu chương lệch đặc tả; 3 thành phần tràn 100% thay vì 65.5%; vectơ đè nhau; sans bị co |
| 4. Hành vi & ca biên | 20% | 25 | DEFECT | Mất nội dung ở 3 loại khối dài; phản chiếu sai sau ngắt trang |
| 5. Kiến trúc & vệ sinh | 15% | 68 | DRIFT | Thứ tự nạp ổn, không option clash; gói áp đặt toàn cục; thiếu bộ đếm; tài liệu lỗi thời |
| 6. Hồi quy liên milestone | 5% | 20 | DEFECT | Sau plan-003: 3/3 audit FAIL, test Phase 1 có Overfull, Summary sinh trang trống |
| **Tổng có trọng số** | 100% | **47.0** | DEFECT | 11.00 + 6.75 + 13.00 + 5.00 + 10.20 + 1.00 = 46.95 ≈ 47.0 |

## I.3 Thống kê vấn đề

| P0 | P1 | P2 | Tổng mã BUG |
|---:|---:|---:|---:|
| 5 | 26 | 19 | 50 |

Theo loại (mỗi BUG một nhãn chính): `DEFECT` 23 · `DRIFT` 15 · `MISSING` **7** · `TECH DEBT` **5**. Số mục `UNVERIFIABLE`: **8** (U-01…U-08).

## I.4 Cổng phán quyết

# `REWORK REQUIRED`

Có 5 lỗi P0: bốn lỗi hành vi lõi (mất nội dung, phản chiếu sai) và một lỗi vỡ bố cục xuất hiện trong **cả hai PDF đang giao**. Ngưỡng `SHIP-READY` (0 P0, 0 P1, ≥ 95) còn rất xa.

---

# PHẦN II — MA TRẬN ĐỐI CHIẾU 1-1

Viết tắt: `C` = `pearson_physics_components.sty`, `PG` = `…_pages.sty`, `T` = `…_tokens.sty`, `V` = `…_vectors.sty`. `demo pN` / `show pN` = trang N của PDF XeLaTeX dựng lại. `UNV` = UNVERIFIABLE.

## II.1 Token, lưới, trang (plan-001 Step 1.1–1.2; D04)

| ID | Chuẩn gốc yêu cầu | Thực tế | Trạng thái | Mức | Mã lỗi | Đối chứng |
|---|---|---|---|---|---|---|
| G01 | Khổ 210×275mm | mọi PDF 210.0×275.0 | PASS (EXACT) | – | – | đo PyMuPDF |
| G02 | Lề trong/ngoài 36/38 (plan-001:26) | `T` 48/52 | PASS (ADR-DELTA) | – | – | ADR-1 |
| G03 | Lề trên/dưới 38/40 | `T:66` 40.5/45 + `includehead,includefoot`; mép trên khối chữ ≈67.5pt | DRIFT | P2 | BUG-44 | plan-003, chưa duyệt |
| G04 | Cột 65.5/3.5/31.0 | 325.87/17.41/154.23 trên 497.51pt | PASS (EXACT) | – | – | `probe` |
| G05 | 3 cột 31.2/3.2 | 155.22 = 0.312 | PASS (EXACT) | – | – | `probe` |
| G06 | Phản chiếu chẵn/lẻ | đúng khi hàng nằm trọn trang; **sai khi bị đẩy trang** | DEFECT | P0 | BUG-01 | `e01` |
| G07 | Khối full-width thẳng 2 mép | rule/box x=47.8–543.5 | PASS (EXACT) | – | – | test p2 drawings |
| G08 | Running header: số trang góc ngoài, kẻ 0.5pt `#B8C2CC` (D04:122-124) | `T:231-246` đúng cấu trúc | PASS (EXACT) | – | – | demo p5, p6 |
| G09 | Nội dung running head đúng ngữ cảnh | rò dấu giữa các phần | DEFECT | P1 | BUG-11 | demo p4–p10, p13 |
| G10 | Cỡ số trang 10.5pt, tên mục 8–8.2pt (D04:88) | 9.5 danh nghĩa, sans bị co | DRIFT | P1 | BUG-17 | đo cỡ hiệu dụng |
| G11 | Dòng bản quyền 6.8pt | 6.13bp (≈6.15pt) | DRIFT | P1 | BUG-17 | test p2 |
| G12 | Chuỗi bản quyền Pearson Australia | mặc định "Pearson Education 2026", đổi được bằng `\PTSetCopyright` | DRIFT | P2 | BUG-45 | `T:248` |
| C01 | `#0F3D5E #1B5E80 #E03C1F #C81E78 #0077B6 #475569 #B8C2CC #CBD5E1` | khớp | PASS (EXACT) | – | – | `T:88-108` |
| C02 | `#FDF7D5 #EBF5F8 #8FBED1 #EEF3F6 #F5FAFC #FDF2F0 #1A1A1A` | `#FAF6E6 #EEF6F9 #94BACB #F0F4F7 #F7FBFC #FCF4F2 #14171A` | DRIFT | P2 | BUG-38 | plan-003 |
| C03 | `#C8321A #7F520F #DB7B26` thay giá trị gốc | khớp | PASS (ADR-DELTA) | – | – | ADR-4 |
| C04 | Accent TOC `#1E7898`, ink TOC `#1E293B` (D02:62-63) | không có token | MISSING | P1 | BUG-22 | grep `.sty` |
| C05 | Xanh Summary `#3B82B6` (D11:49) | không có | MISSING | P2 | BUG-38 | – |
| F01 | Minion/Helvetica | EB Garamond / Source Sans | PASS (ADR-DELTA) | – | – | ADR-2 |
| F02 | Tương quan serif/sans theo thang đặc tả | `T:47` `MatchLowercase` co sans còn ≈0.9 | DRIFT | P1 | BUG-17 | x-height 4.40 = 4.40 |
| F03 | Body 10/13.5, justified, thụt ~14pt (D04:82) | 13.5pt, justified, 13.5pt (serif ×1.1 theo ADR-2) | PASS (ADR-DELTA) | – | – | `T:146-157` |
| F04 | 55–70 ký tự/dòng, nới 60–80 | 78.7 (min 75, max 82) | PASS (ADR-DELTA) | – | – | ADR-3; `colcheck` |
| F05 | pdfLaTeX dựng được tài liệu tiếng Việt | demo 553 lỗi, showcase 2791 lỗi | DEFECT | P1 | BUG-31 | log |
| F06 | Phông nhúng, không raster | 0 phông không nhúng, 0 ảnh | PASS (EXACT) | – | – | PyMuPDF |
| S01 | Hằng số gom về token (plan-001:42) | nhiều giá trị rời | DEFECT | P1 | BUG-26 | `type_audit` |
| S02 | Khoảng cách đứng bội 4.5 (ADR-5) | 39 giá trị lệch | DRIFT | P2 | BUG-43 | quét regex |

## II.2 Thành phần (plan-001 Step 2.1–2.7; D04–D10)

| ID | Chuẩn gốc yêu cầu | Thực tế | Trạng thái | Mức | Mã lỗi | Đối chứng |
|---|---|---|---|---|---|---|
| K01 | Caution rộng 65.5% (plan-001:63; D07:74) | `C:42` `width=\linewidth` → 495.7bp | DRIFT | P1 | BUG-12 | test p2 |
| K02 | Hai vạch 1.5pt `#E03C1F`, không viền trái/phải (D07:74; D10:107) | rail trái 2.5pt + vạch 0.5pt pha 45% | DRIFT | P1 | BUG-14 | drawings: 2.49 / 0.5 `#F1A79A` |
| K03 | Padding 8×10; nhãn+tiêu đề 9.5 | 9×10 (ADR-5); nhãn sans co | PASS (ADR-DELTA) | – | – | `C:41` (cỡ sans hiệu dụng: xem G10) |
| K04 | Strategy: nền, viền 0.75pt, băng ~20pt (D07:76) | băng 19.6pt đạt; viền 0.5 | DRIFT | P2 | BUG-33 | `C:61` |
| K05 | Bản 1 cột rộng 65.5% (D05:82) | `C:90` `\linewidth` → 100% | DRIFT | P1 | BUG-12 | demo p6 |
| K06 | Bản 2 cột 100%, 48.5/3/48.5 | khớp | PASS (EXACT) | – | – | `C:74-87` |
| K07 | Tên chủ đề Sans Regular (D05:63) | `\textnormal` → hiện serif | DEFECT | P2 | BUG-33 | demo p6 |
| K08 | 4 nhãn bước `#E03C1F` | `#C8321A` | PASS (ADR-DELTA) | – | – | ADR-4 |
| K09 | Khe bước 6pt | 4.5pt | PASS (ADR-DELTA) | – | – | ADR-5 |
| K10 | Example: vạch 1.2pt navy, MP sát phải | khớp, MP trong oval (D07:82) | PASS (EXACT) | – | – | `C:111-125` |
| K11 | Đề bài → `SOLUTION` → bước chảy liên tục qua 2 cột (D07:112-114; plan-001:71) | cột trái chỉ đề; toàn bộ lời giải ở phải; không chảy | DEFECT | P1 | BUG-16 | demo p6; show p9 |
| K12 | 48.5/3/48.5, không vạch dọc | 47.5 + vạch dọc 0.4 + 47.5 | DRIFT | P2 | BUG-42 | `C:128-135` |
| K13 | Tiêu đề ví dụ ~10pt; vạch đóng 0.75pt | 12.5; 0.6 | DRIFT | P2 | BUG-42 | `C:123,144` |
| K14 | Gạch đơn vị 45–60°, 0.6pt (D07:84) | nối góc–góc; đo ≈31° với "km" | DRIFT | P2 | BUG-42 | drawing 15.7×9.5 |
| K15 | `Continued` đỏ cam góc phải | có; phải bật tay | PASS (EXACT) | – | – | `C:144-145` |
| K16 | Example dài/ngắt trang được (D07:116) | không ngắt được, mất chữ | DEFECT | P0 | BUG-02 | `e03` |
| K17 | TYU: chỉ 2 vạch 0.75, không viền bên (D09:79) | rail navy 2.5pt, vạch 0.5 | DRIFT | P1 | BUG-15 | test p2 |
| K18 | Câu hỏi cùng dòng nhãn (D09:115) | `\par` sau nhãn | DEFECT | P1 | BUG-15 | `C:167` |
| K19 | Zebra rộng 100% **cột chính** (D08:94) | `C:187` `\linewidth` → 100% trang | DRIFT | P1 | BUG-13 | 47.8–543.5bp |
| K20 | Không kẻ dọc; cột 32/68 | 158.6/495.7 = 32.0% | PASS (EXACT) | – | – | drawings |
| K21 | Vạch hàng 0.6; đáy 1.0 | 0.5; 1.0 | DRIFT | P2 | BUG-41 | drawings |
| K22 | Hàng đầu ~20pt; chữ dữ liệu Sans 8.5 | ≈19.2pt; Sans 8.6 danh nghĩa, 7.76bp hiệu dụng | DRIFT | P2 | BUG-41 | test p2 |
| K23 | Tiêu đề `Table X.Y` + tên (D08:74,114) | không có lệnh | MISSING | P1 | BUG-23 | grep |
| K24 | `Note:` 8.2pt, "Note:" đậm | có dòng ghi chú; đậm do người gọi tự gõ | DRIFT | P2 | BUG-41 | `C:199-202` |
| K25 | Bảng dài không mất hàng | mất 24/60 hàng | DEFECT | P0 | BUG-04 | `e04` |
| K26 | Frontiers rộng 33% (D06:111) trong cột lề | 31% khi đặt trong `\PGRow`; gọi rời thì 100% | DRIFT | P2 | BUG-35 | `C:227` |
| K27 | Viền 0.75 navy; ảnh 42%; tên 10.5; thân 8.6; padding 10 | 0.5 navy 55%; 34%; 9.2; 8.5; 9 | DRIFT | P2 | BUG-35 | `C:220-248` |
| K28 | Placeholder không đè chữ | khung xám nhạt, không đè | PASS (EXACT) | – | – | demo p8; show p7 |
| K29 | Tiểu mục 11.2 Sans Bold (D06:71) | `\SubsectionHead` có | PASS (EXACT) | – | – | `PG:32-37` |
| K30 | Mục 1.1 ~14pt, số navy cách 8pt | 15.5 | PASS (ADR-DELTA) | – | – | ADR-5 |

## II.3 Mở đầu chương (D03; plan-001 Step 2.7, 4.2)

| ID | Chuẩn gốc yêu cầu | Thực tế | Trạng thái | Mức | Mã lỗi | Đối chứng |
|---|---|---|---|---|---|---|
| O01 | Trang lẻ: Goals **trái**, văn bản **phải**; chẵn ngược lại (D03:33,39) | `C:338-354` làm ngược | DEFECT | P1 | BUG-06 | demo p3/p4; show p5/p6 |
| O02 | Hero tràn lề trái, phải, trên (D03:114) | nằm trong lề (x 47.8–543.5), dưới header | DEFECT | P1 | BUG-07 | `C:313-318` |
| O03 | Hero 42% chiều cao | 328.6pt = 42% | PASS (EXACT) | – | – | `probe` |
| O04 | Vùng tiêu đề chương dưới hero; số đỏ cam trang chẵn (D03:21,130) | không thuộc `\ChapterOpenerKit`; chỉ có helper `\ChapterOpenerTitle` trong cột chữ, không có số | MISSING | P1 | BUG-08 | demo p3 không có tiêu đề |
| O05 | Tab `#CCCCCC`, không viền (D03:94) | `#E4E9EE`, gần như vô hình | DRIFT | P1 | BUG-09 | 1.22:1; `token_audit` FAIL |
| O06 | Tab 115×130, R≈140 | 125×150, R110 | PASS (ADR-DELTA) | – | – | ADR-6 |
| O07 | Số 70pt Serif Regular/Medium, tâm hơi **thấp** (D03:72,118) | Bold; dịch **lên** 7pt, ra ngoài 8pt | DRIFT | P2 | BUG-39 | `C:325-334` |
| O08 | Drop cap 3 dòng | đúng 3 dòng | PASS (EXACT) | – | – | demo p3 |
| O09 | Bullet tròn ~3.5pt | vuông 3.2pt | DEFECT | P2 | BUG-39 | `C:298` |
| O10 | Dòng dẫn "By studying…", kẻ đóng khối, kẻ dọc 0.5 giữa cột (D03:98-100,136) | thiếu cả ba | MISSING | P2 | BUG-39 | `C:288-305` |
| O11 | Không running head; số trang đậm ở **chân** (D03:33,146) | có running head, folio trên | DEFECT | P1 | BUG-10 | show p5, p6 |
| O12 | Nội dung dẫn dài không mất chữ | `Overfull \vbox` 89.9pt; trang 1 chỉ còn hero | DEFECT | P0 | BUG-03 | `e18` |

## II.4 Mục lục (D01, D02; plan-001 Step 4.1)

| ID | Chuẩn gốc yêu cầu | Thực tế | Trạng thái | Mức | Mã lỗi | Đối chứng |
|---|---|---|---|---|---|---|
| T01 | Mẫu **Brief Contents** (D01 toàn bộ; plan-001:123) | không có lệnh/môi trường; demo ghi "không có lệnh riêng" | MISSING | P1 | BUG-21 | grep 0 |
| T02 | Khối tiền đề trang vi (D02:112) | không có lệnh | MISSING | P1 | BUG-22 | grep |
| T03 | 2 cột, kẻ giữa 0.5 `#CBD5E1` | màu `#B8C2CC` | DRIFT | P2 | BUG-38 | `PG:88` |
| T04 | 3 trục ~14/72/14 | 13+2+71+2+12 | PASS (EXACT) | – | – | trong dải D02:41-45 |
| T05 | Part 11–12pt + vạch 1.0–1.5 navy | 11pt + 1.2 | PASS (EXACT) | – | – | `PG:66-70` |
| T06 | Tên chương và số trang chương màu accent (D02:62) | ink / navy | DEFECT | P1 | BUG-22 | `PG:75-77` |
| T07 | Tiêu đề 19–22pt | 24pt | PASS (ADR-DELTA) | – | – | ADR-5 |
| T08 | Không có kẻ ngang dưới tiêu đề | thêm vạch 1.2pt | DRIFT | P2 | BUG-38 | `PG:90` |
| T09 | Hai cột cùng đường bắt đầu (ADR plan-002 QG-5.1) | baseline lệch (Part có vạch, cột phải không) | DRIFT | P2 | BUG-43 | demo p2: kẻ trái y≠ chữ phải |
| T10 | Hàng `Summary`, `Exercises/Problems` | dùng `\TOCSection{}{…}` | PASS (EXACT) | – | – | `PG:79-81` |

## II.5 Hình vectơ (plan-001 Step 3.1–3.2; D04, D05, D08, D10, D12)

| ID | Chuẩn gốc yêu cầu | Thực tế | Trạng thái | Mức | Mã lỗi | Đối chứng |
|---|---|---|---|---|---|---|
| V01 | Thân 1.8 / kết quả 2.0–2.2 (D10:91-95) | 1.65 / 2.3 | DRIFT | P2 | BUG-40 | `V:29-32` |
| V02 | Fig 1.2 (a): 4 nhóm nhãn, đường gióng 0.5, gió + lực cản (D05:96-98) | 3 nhãn, không đường gióng, không "wind" | MISSING | P2 | BUG-40 | show p11 |
| V03 | Fig 1.2 (b): chấm ~6pt + nhãn "Gravitational force on ball is constant" | nhãn "Weight" | DRIFT | P2 | BUG-40 | `fig_1_2` |
| V04 | Fig 1.8: tay, thước, trụ 3.2:1 | có (tay dạng khối) | PASS (EXACT) | – | – | demo p9 |
| V05 | Fig 1.8: đoạn chú thích xanh, 2 gióng thẳng 0.5, mũi chấm bi **xuất phát từ đoạn chữ** (D08:106; blueprint L.2-3) | thiếu đoạn chữ và gióng thẳng; chấm bi lơ lửng, gần như không thấy | MISSING | P1 | BUG-20 | demo p9 |
| V06 | 1.12(b): A và B ngược chiều, phân biệt được (D10:117) | B vẽ **đè lên** A, cùng màu cùng đường | DEFECT | P1 | BUG-19 | `fig_1_12:17-18` |
| V07 | 1.14 PP1: hàng trên `A − B = A + (−B)` trực quan; hàng dưới nối đuôi (D10 blueprint 4) | −B đè nửa A ở cả 2 hàng; không có vế hình `A − B` | DEFECT | P1 | BUG-19 | `fig_1_14:11-16`; crop 170dpi |
| V08 | 1.13: 5 ô đều, kẻ 0.5 `#CBD5E1`, màu D/E | khớp | PASS (EXACT) | – | – | demo p9 |
| V09 | 1.13/1.14 rộng ~174mm | 497.28pt ≤ 497.51 | PASS (EXACT) | – | – | `probe` |
| V10 | Hình cột lề/bài tập vừa cột, **không bị co** (plan-001:113) | rộng 155.84pt > cột lề 154.23pt → `\FigIn` co lại | DEFECT | P2 | BUG-36 | warning show; `probe` |
| V11 | 1.33: nền `#D8E8D2`, đường, nhà, cây, la bàn, START/STOP | có đủ | PASS (EXACT) | – | – | demo p10 |
| V12 | 1.36/1.38 `#C81E5A` | `#C81E78` | PASS (ADR-DELTA) | – | – | ADR-4 |
| V13 | 5 sơ đồ Summary, ngoặc nhọn magenta | có | PASS (EXACT) | – | – | demo p11 |
| V14 | Nhãn hình ≥7pt | nhãn 8.5; chỉ số 6.5 (ngoại lệ chưa duyệt riêng) | PASS (ADR-DELTA) | – | – | ADR-7 + U-05 |
| V15 | Chú thích hình: số đậm navy + mô tả 8.5 | `\FigCaption` có | PASS (EXACT) | – | – | `V` |
| V16 | Không nhãn nào cắt thân mũi tên (400%) | toàn bộ 16 hình chưa soi 400% | UNVERIFIABLE | – | – | U-04 |

## II.6 Summary, Key Terms, Problems (D11, D12; plan-001 Step 4.4–4.5)

| ID | Chuẩn gốc yêu cầu | Thực tế | Trạng thái | Mức | Mã lỗi | Đối chứng |
|---|---|---|---|---|---|---|
| M01 | Một trang tổng kết, không trang thừa | thêm 1 trang kem gần trống | DEFECT | P0 | BUG-05 | demo p12; show p14 |
| M02 | Nền kem phủ trang, không rò | phủ đúng, nhiều trang vẫn giữ, trang sau sạch | PASS (EXACT) | – | – | `e17` |
| M03 | `CHAPTER 1` 10pt trên `SUMMARY` 21–24; kẻ 1.0 | xếp chồng đúng; 24; kẻ 1.2 | PASS (EXACT) | – | – | `PG:138-140` (lệch 0.2pt ghi ở BUG-38) |
| M04 | Số phương trình **sát mép phải cột** (D11:68; QG-4.4) | `PG:131` `\raggedright` → số nằm rải rác | DEFECT | P1 | BUG-18 | demo p11 |
| M05 | Hàng 48.5/3/48.5, kẻ 0.5 `#C8BFA8` | đúng tỷ lệ; `#C9BFA4` | DRIFT | P2 | BUG-38 | `T` |
| M06 | Không running head; số trang góc dưới phải (D11:21) | có running head, folio trên | DEFECT | P1 | BUG-10 | show p13 |
| M07 | Hộp Key Terms 48.5%, **2 tiểu cột** (D12:120 BP L.3) | 1 cột; comment vẫn ghi "two sub-columns" | MISSING | P1 | BUG-24 | `PG:149,163` |
| M08 | Hộp phẳng, không viền | viền 0.5 + vạch đỉnh 1.5 | DRIFT | P2 | BUG-37 | `PG:158-159` |
| M09 | Tiêu đề đáp án, `?` 18pt (D12:70,110) | không có lệnh; người gọi tự dựng | MISSING | P2 | BUG-37 | grep |
| M10 | `PROBLEMS` 16–18pt + vạch 1.2 | 19.5 + 1.2 | PASS (ADR-DELTA) | – | – | ADR-5 |
| M11 | Dòng dẫn MasteringPhysics (D12:116) | không có | MISSING | P2 | BUG-37 | – |
| M12 | Đề bài **justified** (D12:29) | `PG:178` `\raggedright` | DRIFT | P2 | BUG-37 | demo p13 |
| M13 | Số bài đậm, đề 8.5–9pt | đạt | PASS (EXACT) | – | – | `PG:189-192` |
| M14 | Đáy 3 cột thẳng trên trang đầy (QG-4.5) | chỉ có mẫu ít mục | UNVERIFIABLE | – | – | U-06 |

## II.7 Bao phủ Plan và deliverables

| ID | Hạng mục | Trạng thái | Mức | Mã lỗi | Đối chứng |
|---|---|---|---|---|---|
| P1-S1 | plan-001 Step 1.1–1.2 | DRIFT | – | xem G*, C* | II.1 |
| P1-S2 | Step 2.1–2.7 | DRIFT | – | xem K*, O* | II.2–II.3 |
| P1-S3 | Step 3.1–3.2 (16 tệp hình) | DRIFT | – | xem V* | đủ 16 tệp |
| P1-S4 | Step 4.1–4.5 (5 loại trang) | MISSING | P1 | BUG-21 | thiếu Brief Contents |
| P1-S5 | Step 5: 5 chỉ số; "mọi hình có nhãn Figure X.Y" | DRIFT | P2 | BUG-45 | `PHASE5_AUDIT_REPORT.md` lỗi thời; 6 hình 1.33–1.38 không mang số trong tệp |
| P2-0…6 | plan-002 Phase 0–6 đã báo đạt | DEFECT | P1 | BUG-27 | các gate nay trượt |
| P2-7 | QG-7.1 API đủ lệnh | DEFECT | P1 | BUG-29 | `api_audit` FAIL (8) |
| P2-7b | QG-7.3 ≥ 8.0 | DEFECT | P2 | BUG-45 | `reviews_02` = 7.5, nay lỗi thời |
| P3 | plan-003: 16 task (1.1–1.4, 2.1–2.5, 3.1–3.2, 4.1, 5.1–5.4) | DRIFT | P1 | BUG-28 | mã khớp snippet đã xem; chủ dự án **chưa duyệt** |
| P3-G1 | plan-003 Gate 2: không Overfull mới | DEFECT | P1 | BUG-27 | test Phase 1: 2 Overfull 13.5pt |
| P3-G2 | Gate 5: nền Summary không loang | PASS (EXACT) | – | – | `e17` (nhưng running head loang: BUG-11) |
| P3-G3 | Gate in đen trắng | UNVERIFIABLE | – | – | U-02 |
| D1 | API reference khớp mã | DEFECT | P1 | BUG-29 | còn lề 38/40, `#FDF7D5`, `ShipoutPictureBG*` |
| D2 | Demo mô tả đúng | DRIFT | P2 | BUG-45 | demo p1 ghi "inner 36pt, outer 38pt", "Times thay thế" |
| D3 | Showcase đạt trình bày | DEFECT | P1 | BUG-32 | show p1, p2–3, p11, p17 |
| D4 | Công cụ audit phát hiện được lỗi nặng | DEFECT | P2 | BUG-47 | không bắt BUG-04/05/19 |

## II.8 Ca biên và kiến trúc (Lớp 4, 5)

| ID | Ca | Kết quả | Trạng thái | Mức | Mã lỗi |
|---|---|---|---|---|---|
| E01 | `\PGRow` rơi qua trang chẵn | cột chính x≈65 (phải ≈232) | DEFECT | P0 | BUG-01 |
| E02 | `oneside` | vẫn phản chiếu trang 2 | DEFECT | P2 | BUG-30 |
| E03 | Example > 1 trang | `\vbox` thừa 704.7pt, p1 trống | DEFECT | P0 | BUG-02 |
| E04 | Zebra 60 hàng | còn 36 hàng | DEFECT | P0 | BUG-04 |
| E05 | `\StrategyBox[3]` | lặng lẽ thành 1 cột | DEFECT | P2 | BUG-34 |
| E06 | `StrategyBox[2]` trong `\PGRow` | `\hbox` thừa 171.6pt | DEFECT | P2 | BUG-34 |
| E07 | `\PGRow` dài chứa hộp breakable | `\vbox` thừa 1043pt | DEFECT | P0 | BUG-03 |
| E08 | `\label` sau Example | `\ref` trả "1" (số section), không cảnh báo | DEFECT | P1 | BUG-25 |
| E09 | `hyperref`+`cleveref` nạp sau | 0 lỗi | PASS (EXACT) | – | – |
| E10–E12 | xcolor/geometry nạp trước hoặc sau | 0 lỗi, không option clash | PASS (EXACT) | – | – |
| E13 | lớp `book` | dựng được, head hợp lệ | PASS (EXACT) | – | – |
| E14 | Tiêu đề 3 dòng | thân đạt; running head tràn 2 dòng | DEFECT | P2 | BUG-46 |
| E15 | `draft` | 0 lỗi | PASS (EXACT) | – | – |
| E16 | Summary 7 hàng thấp | 1 trang (BUG-05 chỉ hiện khi trang gần đầy) | PASS (EXACT) | – | – |
| E19 | Tên Frontiers rất dài | ngắt 3 dòng, không tràn | PASS (EXACT) | – | – |
| E20 | Nạp riêng gói vectors | 0 lỗi | PASS (EXACT) | – | – |
| A1 | Chế độ `print`/`screen` | không đặc tả nào yêu cầu; gói không có | UNVERIFIABLE | – | – |
| A2 | Không ghi đè toàn cục ngoài ý muốn | gói ép `\parindent`, penalties, `\raggedbottom`, pagestyle, math sizes | DRIFT | P2 | BUG-48 |
| A3 | Đặt tên nhất quán, metadata đúng | trộn `PT/PG/PC` với tên trần; header ghi "pdflatex"; `\ProvidesPackage` không đổi phiên bản sau plan-003 | DRIFT | P2 | BUG-49 |
| A4 | Token màu/nét tập trung | 6 màu hình khai trong `V`; kích thước tab trong `C`; nét vẽ không có token | DRIFT | P2 | BUG-50 |

---

# PHẦN III — SỔ LỖI ĐÓNG BĂNG

## III.0 Chỉ mục

- **P0 (5):** BUG-01…05.
- **P1 (26):** BUG-06…29, 31, 32.
- **P2 (19):** BUG-30, 33…50.
- `DEFECT` (23): 01–07, 10, 11, 16, 18, 19, 25, 27, 29–34, 36, 46, 47.
- `DRIFT` (15): 09, 12–15, 17, 28, 35, 37, 38, 40–44.
- `MISSING` (7): 08, 20–24, 39.
- `TECH DEBT` (5): 26, 45, 48–50.

Mỗi mục: **Chuẩn** · **Bằng chứng** · **Gốc rễ** · **Ảnh hưởng** · **Đạt khi**. (BUG-30 mang mã nhỏ nhưng thuộc P2, nên nằm đầu bảng §III.3.)

## III.1 P0 — BLOCKER

### BUG-01 — P0 — DEFECT — Phản chiếu sai khi `\PGRow` sang trang
- **Chuẩn:** plan-001:46-48; D04:27-41 (trang chẵn: cột lề trái, cột chính phải).
- **Bằng chứng:** `T:190-212`. `e01`: 44 dòng rồi một `\PGRow`; hàng rơi sang trang 2 (chẵn) nhưng `MAINCOL` ở x≈65, `MARGINCOL` x≈394 (bố cục trang lẻ).
- **Gốc rễ (suy luận từ mã và kết quả):** `\checkoddpage` ghi nhận tính chẵn lẻ tại vị trí **trước** khi minipage không ngắt được bị TeX chuyển trang.
- **Ảnh hưởng:** `\BodyRow`, mọi trang nội dung dài, `\FrontiersSidebar` trong hàng. `\ChapterOpenerKit` dùng cùng cơ chế (chưa tái hiện riêng). Demo không lộ vì mọi hàng ngắn.
- **Đạt khi:** cột lề luôn ở mép ngoài của đúng trang mà hàng được in, kể cả sau ngắt trang.

### BUG-02 — P0 — DEFECT — Worked Example dài làm mất nội dung
- **Chuẩn:** D07:25,116 (lời giải chảy tiếp, sang trang với `Continued`).
- **Bằng chứng:** `C:127-142` gồm minipage. `e03`: `Overfull \vbox 704.70pt`, trang 1 trống, phần dưới trang 2 vượt mép giấy.
- **Gốc rễ:** minipage không ngắt trang; `Continued` chỉ là nhãn tĩnh.
- **Ảnh hưởng:** mọi ví dụ thật nhiều phương trình. Show p9 đã gần đầy trang.
- **Đạt khi:** ví dụ dài bất kỳ giữ 100% nội dung trong vùng chữ.

### BUG-03 — P0 — DEFECT — `\PGRow`/`\BodyRow` và khối mở chương dài làm mất nội dung
- **Chuẩn:** plan-001 QG-4.3 và Step 4.2; QG-7.2 "không tràn".
- **Bằng chứng:** `e07`: 14 đoạn + CautionBox trong `\PGRow` → `\vbox` thừa 1043.3pt. `e18`: đoạn dẫn dài → thừa 89.9pt, trang 1 chỉ còn hero.
- **Gốc rễ:** thân trang được dựng bằng cặp minipage; `breakable` của tcolorbox bên trong mất tác dụng.
- **Ảnh hưởng:** kiến trúc trang nội dung lõi.
- **Đạt khi:** nội dung dài bất kỳ không bị cắt; không có `Overfull \vbox`.

### BUG-04 — P0 — DEFECT — Bảng zebra dài mất hàng
- **Chuẩn:** D08:94-96; plan-001 Step 2.5.
- **Bằng chứng:** `C:189-198` `tabular`. `e04`: 60 hàng, PDF chỉ chứa 36; bảng đè dòng bản quyền và chạy ra ngoài giấy; trang 1 trống.
- **Gốc rễ:** `tabular` không ngắt trang.
- **Ảnh hưởng:** mất dữ liệu không cảnh báo ngoài `\vbox`. Show p17 để trống gần hết trang vì bảng nguyên khối bị đẩy sang p18.
- **Đạt khi:** mọi hàng đều được in, đúng dải nền, không đè chân trang.

### BUG-05 — P0 — DEFECT — `ChapterSummary` sinh trang kem gần trống
- **Chuẩn:** D11:19-21 (một trang tổng kết); plan-002 QG-5.3.
- **Bằng chứng:** demo p12 và show p14: chỉ có running head và một vạch trên nền kem. Demo từ 12 trang (11-23 sáng) thành 13 trang.
- **Gốc rễ:** `PG:141-143` in vạch đóng thành đoạn riêng, được phép ngắt trang; `\ClearShipoutPictureBG` chỉ chạy sau `\clearpage`. Header mới và khe 6.75pt của plan-003 làm tăng chiều cao. Hồi quy (không có trước plan-003).
- **Ảnh hưởng:** cả hai PDF đang giao; đánh số trang và bảng "Trang Demo" của showcase.
- **Đạt khi:** không bao giờ có trang chỉ chứa vạch đóng.

## III.2 P1 — MAJOR

### BUG-06 — P1 — DEFECT — Đảo cột trang mở chương
- **Chuẩn:** D03:33,39,122-128,134.
- **Bằng chứng:** `C:338-354`: lẻ = chữ trái, Goals phải. Show p5 (lẻ), p6 (chẵn); demo p3, p4.
- **Gốc rễ:** theo cụm "cột ngoài" của plan-001 Step 2.7 mà không đối chiếu D03. Hai nguồn mâu thuẫn (IV.3) và chưa từng được quyết định.
- **Ảnh hưởng:** mọi trang mở chương; vị trí tiêu đề.
- **Đạt khi:** đúng D03, hoặc có ADR ghi rõ chọn nguồn nào.

### BUG-07 — P1 — DEFECT — Hero không tràn lề
- **Chuẩn:** D03:19,114.
- **Bằng chứng:** `C:313-318` rộng `\PGFullW`; PDF x 47.8–543.5, có lề trắng và header phía trên.
- **Gốc rễ:** hero vẽ trong khối chữ.
- **Ảnh hưởng:** O05, ảnh hero thật sau này, bản sắc trang mở chương.
- **Đạt khi:** hero chạm mép trên, trái, phải của trang.

### BUG-08 — P1 — MISSING — Không có vùng tiêu đề chương trong mẫu
- **Chuẩn:** D03:21,45,126-130.
- **Bằng chứng:** `\ChapterOpenerKit` 5 tham số không có tên chương; `C:283-286` helper rời, không có số đỏ cho trang chẵn. Demo p3/p4 không có tiêu đề.
- **Gốc rễ:** plan-001 bỏ sót vùng này; plan-003 thêm helper nhưng giữ nguyên chữ ký.
- **Ảnh hưởng:** running head, mục lục, API.
- **Đạt khi:** mẫu mở chương luôn có tiêu đề đúng vị trí và khoảng cách (~18pt/16pt).

### BUG-09 — P1 — DRIFT — Ô số chương gần như vô hình
- **Chuẩn:** D03:56,94 `#CCCCCC`.
- **Bằng chứng:** `T:108` `#E4E9EE` trên nền hero giả; 1.22:1, `token_audit` FAIL. Demo p3, show p5.
- **Gốc rễ:** plan-003 đổi màu hero giả (`PTRuleLight!60`) và tab, đồng thời bỏ viền.
- **Ảnh hưởng:** nhận diện chương.
- **Đạt khi:** màu theo đặc tả hoặc ADR; gate tương phản PASS.

### BUG-10 — P1 — DEFECT — Trang mở chương và Summary mang running head, thiếu folio chân trang
- **Chuẩn:** D03:25,86,146; D11:21,72.
- **Bằng chứng:** show p5, p6, p13; demo p3, p11.
- **Gốc rễ:** `T:231-246` chỉ có một page style.
- **Ảnh hưởng:** hai loại trang đặc biệt.
- **Đạt khi:** không running head; số trang đậm ở chân, phía ngoài.

### BUG-11 — P1 — DEFECT — Running head rò và sai ngữ cảnh
- **Chuẩn:** D04:122-124; D12 BP 5.
- **Bằng chứng:** demo p4, p6, p8, p10 vẫn ghi "Detailed Contents"; trang lẻ giữ "1.2 Solving Physics Problems" ở phần Vectơ; p13 ghi "CHAPTER 1 SUMMARY". `PG:85,137` `\markboth` không hoàn trả; `PG:23` hardcode chữ "CHAPTER" → show p17–19 "CHAPTER App.". Show p5 ghi "CHAPTER 0".
- **Gốc rễ:** dấu trang chỉ được đặt, không được khôi phục; không mẫu nào cho Problems/phụ lục.
- **Ảnh hưởng:** điều hướng toàn sách.
- **Đạt khi:** mỗi trang mang đúng chương/mục hiện hành.

### BUG-12 — P1 — DRIFT — Caution và Strategy 1 cột chiếm 100% trang
- **Chuẩn:** plan-001:63,67; D07:74; D05:82.
- **Bằng chứng:** `C:42,90`; test p2: Caution 47.8–543.5bp; demo p6: hộp 1 cột rộng bằng hộp 2 cột.
- **Gốc rễ:** plan-003 đổi `\PGMainW` thành `\linewidth`. Hồi quy.
- **Ảnh hưởng:** lưới 65.5/31; ký tự/dòng trong hộp vượt xa 80.
- **Đạt khi:** trong dòng chảy thường, hộp rộng đúng cột chính và nằm đúng phía theo trang.

### BUG-13 — P1 — DRIFT — Bảng zebra chiếm 100% trang
- **Chuẩn:** D08:23-25,94; plan-001:79.
- **Bằng chứng:** `C:187`; drawings 47.8–543.5bp; demo p8.
- **Gốc rễ:** như BUG-12. Hồi quy.
- **Ảnh hưởng:** lưới trang, cột lề.
- **Đạt khi:** rộng đúng cột chính.

### BUG-14 — P1 — DRIFT — CautionBox đổi ngôn ngữ thiết kế
- **Chuẩn:** D07:74,92; D10:83,107.
- **Bằng chứng:** `C:35-40` rail trái 2.5pt, vạch 0.5pt `#F1A79A`.
- **Gốc rễ:** plan-003 Task 2.1, lý do thẩm mỹ, không ADR.
- **Ảnh hưởng:** DNA họ hộp.
- **Đạt khi:** đúng đặc tả hoặc có ADR.

### BUG-15 — P1 — DRIFT — TYU thêm rail, tách nhãn khỏi câu hỏi
- **Chuẩn:** D09:79,115.
- **Bằng chứng:** `C:154-169`; test p2.
- **Gốc rễ:** plan-003 Task 2.4 (rail); `\par` có từ bản đầu.
- **Ảnh hưởng:** như BUG-14.
- **Đạt khi:** không viền bên; nhãn và câu hỏi cùng dòng mở đầu.

### BUG-16 — P1 — DEFECT — Cấu trúc 2 cột của Example sai
- **Chuẩn:** D07:25,112-114.
- **Bằng chứng:** `C:128-142`; show p9 cột trái trống ~75% chiều cao.
- **Gốc rễ:** gán cứng đề vào trái, lời giải vào phải.
- **Ảnh hưởng:** cân trang; liên đới BUG-02.
- **Đạt khi:** nội dung chảy trái → phải, hai cột cân.

### BUG-17 — P1 — DRIFT — Toàn bộ sans nhỏ hơn thang đặc tả ~7–10%
- **Chuẩn:** D04:80,88; D05:76; D03:86.
- **Bằng chứng:** `T:47`. Hiệu dụng: CAUTION 8.79bp (danh nghĩa 9.5pt), IDENTIFY 8.52bp (9.2), bản quyền 6.13bp (6.8), ghi chú bảng 7.40bp (8.2), ô bảng 7.76bp (8.6).
- **Gốc rễ:** plan-003 Task 1.1 khớp x-height sans theo serif (đo được: cả hai 4.40pt ở cỡ 10pt, tức lệnh chạy đúng ý định). Vì x-height của Source Sans lớn hơn, phông bị thu còn ≈0.9, trong khi token cỡ chữ không được chỉnh lại. Mục tiêu hài hòa x-height và cỡ điểm của đặc tả xung đột nhau mà chưa có quyết định.
- **Ảnh hưởng:** mọi nhãn, header, TOC, bảng, sidebar.
- **Đạt khi:** cỡ hiệu dụng sans khớp thang đặc tả (hoặc ADR).

### BUG-18 — P1 — DEFECT — Số phương trình Summary không canh phải
- **Chuẩn:** D11:68; plan-001 QG-4.4.
- **Bằng chứng:** `PG:131`; demo p11 các số (1.10)–(1.27) nằm ở nhiều hoành độ.
- **Gốc rễ:** plan-003 Task 5.3 đổi `\raggedleft` → `\raggedright`; không có cơ chế số riêng. Hồi quy.
- **Ảnh hưởng:** khả năng tra cứu trang ôn tập.
- **Đạt khi:** mọi số thẳng một trục ở mép phải cột.

### BUG-19 — P1 — DEFECT — Vectơ đè nhau làm sơ đồ khó đọc
- **Chuẩn:** D10:117 và blueprint 4; plan-001 QG-3.1.
- **Bằng chứng:** `fig_1_12.tikz:17-18`; `fig_1_14.tikz:11-16`; crop 170dpi: không thể thấy đầu mút A phía dưới B/−B.
- **Gốc rễ:** hai vectơ cộng tuyến vẽ trên cùng tung độ.
- **Ảnh hưởng:** hiểu sai vật lý (A trông ngắn lại); show p11.
- **Đạt khi:** từng vectơ thấy trọn gốc–ngọn.

### BUG-20 — P1 — MISSING — Figure 1.8 thiếu cơ chế chú giải
- **Chuẩn:** D08:62,106 và blueprint 2.
- **Bằng chứng:** `fig_1_8.tikz`; demo p9: không có đoạn chữ `#0077B6`, không có gióng thẳng; đường chấm bi sau khi đổi dash rất mờ.
- **Gốc rễ:** plan-002 QG-6.3 chỉ liệt kê tay, thước, callout.
- **Ảnh hưởng:** ý nghĩa sư phạm của hình.
- **Đạt khi:** đủ 3 lớp theo blueprint, đường chỉ dẫn nhìn rõ.

### BUG-21 — P1 — MISSING — Không có mẫu Brief Contents
- **Chuẩn:** D01; plan-001 Step 4.1.
- **Bằng chứng:** grep `.sty` = 0; demo p2 ghi dùng tạm `DetailedContents`.
- **Gốc rễ:** gộp hai loại trang thành một.
- **Ảnh hưởng:** thiếu một trong các trang bàn giao.
- **Đạt khi:** có mẫu đúng D01.

### BUG-22 — P1 — MISSING — TOC thiếu màu accent và khối tiền đề
- **Chuẩn:** D02:62-63,112.
- **Bằng chứng:** `PG:58-94`.
- **Gốc rễ:** bảng 14 màu của plan-001 không gồm màu TOC.
- **Ảnh hưởng:** phân cấp chương/mục.
- **Đạt khi:** đủ màu và khối tiền đề.

### BUG-23 — P1 — MISSING — Không có tiêu đề bảng
- **Chuẩn:** D08:74,114.
- **Bằng chứng:** `C:185` chỉ nhận 2 tiêu đề cột; demo p8 bảng không số, không tên.
- **Gốc rễ:** plan-001 Step 2.5 bỏ sót.
- **Ảnh hưởng:** tham chiếu bảng.
- **Đạt khi:** có `Table X.Y` + tên, tham chiếu được.

### BUG-24 — P1 — MISSING — Key Terms không chia 2 tiểu cột
- **Chuẩn:** D12 blueprint 1; plan-001 Step 4.5.
- **Bằng chứng:** `PG:147-163`.
- **Gốc rễ:** khai báo trong comment nhưng không hiện thực.
- **Ảnh hưởng:** trang cuối chương.
- **Đạt khi:** hai tiểu cột bằng nhau.

### BUG-25 — P1 — DEFECT — Không có bộ đếm; `\ref` trả sai trong im lặng
- **Chuẩn:** yêu cầu ca biên (reset bộ đếm, `\ref`); số X.Y trong D07, D09.
- **Bằng chứng:** 0 `\refstepcounter` trong 4 `.sty`; `e08` in "See 1." cho Example 1.1.
- **Gốc rễ:** mọi số do người dùng gõ tay.
- **Ảnh hưởng:** Example, Strategy, Table, Figure, TYU, Problems.
- **Đạt khi:** tham chiếu trả đúng số của khối.

### BUG-26 — P1 — TECH DEBT — Vi phạm SSOT cỡ chữ và kích thước
- **Chuẩn:** plan-001:42.
- **Bằng chứng:** `type_audit`: `C:115,208,209,244,245,291,297,299`; `PG:69,73,75,77,138,163,168,187`. Padding, độ dày nét, leading 12.5pt viết thẳng.
- **Gốc rễ:** snippet plan-003 dùng số trực tiếp.
- **Ảnh hưởng:** đổi thang một chỗ không lan truyền.
- **Đạt khi:** `type_audit` PASS; giá trị thiết kế đến từ token.

### BUG-27 — P1 — DEFECT — Hồi quy cổng chất lượng
- **Chuẩn:** plan-002 QG Phase 3/4/7; plan-003 Gate 2.
- **Bằng chứng:** `token_audit` FAIL (1), `type_audit` FAIL (16), `api_audit` FAIL (8); `qg_phase1_test.tex:21,24` `Overfull \hbox 13.5pt` trên cả 3 engine (13.5pt bằng `\parindent` mới trong `\PGRow`/`\PGThreeCol`).
- **Gốc rễ:** plan-003 chỉ chạy gate trên demo, không chạy test và audit của plan-002.
- **Ảnh hưởng:** mọi tuyên bố "đạt" trước 11-23 14:00 hết hiệu lực.
- **Đạt khi:** toàn bộ test và audit cũ PASS cùng thay đổi mới.

### BUG-28 — P1 — DRIFT — Thay đổi thiết kế không có quyết định duyệt
- **Chuẩn:** ADR-1…7.
- **Bằng chứng:** chủ dự án xác nhận **chưa duyệt** plan-003, trong khi mã đã áp. plan-003 đổi màu, lề dọc, sans, Caution, TYU, header; guardrail ghi cho "Gemini Flash / Haiku"; dẫn `reviews/rev-003_…` và `plans/plan-003_2026-11-23_…` đều **không tồn tại** đúng tên đó.
- **Gốc rễ:** không có sổ ADR.
- **Ảnh hưởng:** không phân biệt được cố ý và sai lệch.
- **Đạt khi:** mỗi khác biệt có quyết định được duyệt và truy vết.

### BUG-29 — P1 — DEFECT — API reference lệch mã
- **Chuẩn:** plan-002 QG-7.1.
- **Bằng chứng:** thiếu `ChapterOpenerTitle, ChapterMark, SubsectionHead, PTSizeSubhead, PTLeadSubhead, PTCopyrightText, PTSetCopyright, FigCaption`; API dòng 187/236 ghi lề 38/40; dòng 464 `…BG*`; dòng 549 `#FDF7D5`.
- **Gốc rễ:** plan-003 không có bước cập nhật tài liệu.
- **Ảnh hưởng:** người dùng gói.
- **Đạt khi:** API khớp mã cả tên lẫn giá trị.

### BUG-31 — P1 — DEFECT — pdfLaTeX hỏng với nội dung tiếng Việt
- **Chuẩn:** header `T:5` ghi engine pdflatex; ngôn ngữ nội dung dự án là tiếng Việt.
- **Bằng chứng:** demo 553 lỗi, showcase 2791 lỗi (`U+1ED5 not set up`). Bốn test (tiếng Anh) sạch.
- **Gốc rễ:** nhánh dự phòng không có fontenc tiếng Việt và không chặn sớm. ADR-2 chấp nhận "không có glyph" nhưng không chấp nhận hàng trăm lỗi khó hiểu.
- **Ảnh hưởng:** người dùng chọn sai engine.
- **Đạt khi:** hoặc dựng được, hoặc dừng một lỗi rõ ràng nêu engine yêu cầu.

### BUG-32 — P1 — DEFECT — Showcase vỡ trình bày
- **Chuẩn:** plan-001 QG-4.3, 5.5.
- **Bằng chứng:** show p1: nét đỏ chéo cắt ngang bìa và chữ (vectơ ở `example-001…tex:53-55` dùng toạ độ không đơn vị trong `overlay`); p2→p3 bảng màu rơi một hàng sang trang gần trống; p11 chú thích 1.1 đè nhãn hình; p17 gần trống; p20 chữ ISBN hiệu dụng 4.4pt; p19 tự tuyên bố "100%… độ phủ hoàn hảo" trái với kết quả kiểm toán này. `measure_pdf` FAIL p1, p8, p9, p15, p20.
- **Gốc rễ:** tài liệu mẫu không được duyệt mắt.
- **Ảnh hưởng:** sản phẩm trình diễn.
- **Đạt khi:** không đè, không cắt, không trang trống ngoài chủ ý, chữ đạt ngưỡng.

## III.3 P2 — MINOR

| Mã · Loại | Chuẩn | Bằng chứng | Gốc rễ | Ảnh hưởng | Đạt khi |
|---|---|---|---|---|---|
| BUG-30 · DEFECT | ca biên `twoside/oneside` | `T:77` ép `twoside`; `e02` trang 2 vẫn đổi cột | `\geometry` ép tùy chọn, không đọc tùy chọn lớp | bản screen/oneside | tôn trọng `oneside`, hoặc tuyên bố không hỗ trợ và cảnh báo |
| BUG-33 · DEFECT | D05:63; D07:76 | `C:61,76,91`; topic serif; viền 0.5 | `\textnormal` trả về họ serif; plan-003 đổi viền | hộp chiến lược | topic sans regular; viền đúng |
| BUG-34 · DEFECT | ca biên tham số | `e05` im lặng; `e06` thừa 171.6pt | chỉ kiểm `#1=2`; bản 2 cột dùng `\PGFullW` cố định | người dùng gói | báo lỗi/cảnh báo; không tràn |
| BUG-35 · DRIFT | D06:67-95 | `C:220-248` | plan-003 Task 3.1 | sidebar | khớp hoặc ADR |
| BUG-36 · DEFECT | plan-001:111-113 | hình 54mm = 155.84pt > 154.23pt | bề rộng hình cố định, cột tính theo tỷ lệ | mọi hình lề bị co, nét và chữ đổi cỡ | vừa cột không cần co |
| BUG-37 · DRIFT | D12:29,70,110,116 | `PG:155-181` | plan-001 rút gọn; plan-003 thêm viền | trang cuối chương | đủ thành phần, đúng căn lề |
| BUG-38 · DRIFT | D11:52,108; D01-D12 bảng màu; D02:92 | `T:88-108`, `PG:88-90,140` | plan-003 Task 1.3, 5.2 | sắc độ toàn sách | khớp hex/nét hoặc ADR |
| BUG-39 · MISSING | D03:72,98-106,118,136 | `C:288-334` | plan-001 rút gọn; plan-003 dịch số | trang mở chương | đủ chi tiết, đúng hình bullet |
| BUG-40 · DRIFT | D05:96-104; D10:91-95 | `V:29-34`, `fig_1_2` | plan-003 đổi nét; hình giản lược | hình lý thuyết | đúng nét và đủ nhãn/gióng |
| BUG-41 · DRIFT | D08:80,96,118 | `C:199-209` | số viết tay | bảng | 0.6pt, đệm 7×8, cỡ đúng |
| BUG-42 · DRIFT | D07:62,78,84,112 | `C:104-145` | plan-003 Task 2.3 | ví dụ | cột, nét, góc gạch đúng |
| BUG-43 · DRIFT | ADR-5; QG-5.1 | 39 giá trị: `C:44,65,126,142,225,229,244,246,247,285,293,296,297,340,351`; `PG:67,69,72,77,80,89,90,123,126,130,132,138,139,162,167,186,187`; `T:196,208,211,234` | plan-003 không giữ lưới | nhịp dọc, baseline TOC | là bội 4.5 hoặc có ngoại lệ duyệt |
| BUG-44 · DRIFT | plan-001:26 | `T:66-85` | plan-003 Task 1.2 | chiều cao vùng chữ, góp phần BUG-05 | khớp hoặc ADR |
| BUG-45 · TECH DEBT | SSOT tài liệu | demo p1; `PHASE5_AUDIT_REPORT.md`; `reviews_02`; `T:5` | không có bước đồng bộ | người đọc hiểu sai trạng thái | tài liệu đúng hiện trạng hoặc đánh dấu lỗi thời |
| BUG-46 · DEFECT | ca biên tiêu đề dài | `e14` head 2 dòng lấn vùng 13.5pt | dùng nguyên tiêu đề cho mark | trang tiêu đề dài | head một dòng, không lấn |
| BUG-47 · DEFECT | plan-002 nguyên tắc "đo số + duyệt mắt" | `measure_pdf` không bắt hàng mất, trang gần trống, vectơ đè; `type_audit` bỏ qua `tokens.sty`; `api_audit` so khớp chuỗi con | phạm vi công cụ hẹp | PASS giả | công cụ bắt được 3 lớp lỗi trên hoặc ghi rõ không bao phủ |
| BUG-48 · TECH DEBT | Lớp 5 | `T:146-157,231`; `V:45` | gói đóng vai class | tài liệu người dùng bị đổi | phạm vi tác động được tài liệu hóa/giới hạn |
| BUG-49 · TECH DEBT | Lớp 5 namespace | `\SigFig, \SectionHead, \CautionBox` trần cạnh `PT/PG/PC`; version không đổi | không có quy ước | nguy cơ trùng tên | quy ước nhất quán, version phản ánh thay đổi |
| BUG-50 · TECH DEBT | SSOT token | `V:17-22`; `C:260-267`; `V:29-41` | token chỉ gồm màu chữ/cỡ | đổi hệ thiết kế phải sửa nhiều tệp | nguồn tập trung |

## III.4 Đính chính kết luận cũ của chính tác tử này

| Tuyên bố cũ | Thực tế |
|---|---|
| Phase 6: "16 hình sạch, không còn nhãn/vectơ đè" | Sai với 1.12(b) và 1.14 (BUG-19). Lỗi hình học có từ trước, không được phát hiện |
| `reviews_02`: "không còn lỗi nghiêm trọng", 7.5/10 | Sai: BUG-01…04 là lỗi có sẵn trong kiến trúc, chưa từng được thử |
| QG-5.2 "cân đáy 3 cột đạt" | Chỉ thử mẫu 2 hàng; chưa chứng minh |
| QG-6.3 Figure 1.8 "đạt" | Thiếu chú giải theo D08 (BUG-20) |
| "Lưới 65.5/31 đạt" cho toàn hệ | Tỷ lệ token đúng nhưng hành vi sai sau ngắt trang (BUG-01) |

---

# PHẦN IV — CẦN XÁC MINH & ĐIỂM SÁNG

## IV.1 UNVERIFIABLE

| Mã | Mục | Cần cung cấp |
|---|---|---|
| U-01 | Độ khớp thị giác với sách gốc | PDF gốc các trang vi–xi, 1–3, 5, 7, 9, 10, 13, 27–31, 34 |
| U-02 | Độ bền in đen trắng, CMYK | bản in thử hoặc proof grayscale/CMYK và tiêu chí chấp nhận |
| U-03 | Hero, chân dung, Figure 1.1 thật | ảnh 300 DPI; log dựng khi có ảnh |
| U-04 | Nhãn không cắt mũi tên ở 400% cho cả 16 hình | biên bản soi từng hình (lần này chỉ soi crop 1.12/1.14) |
| U-05 | Ngoại lệ chỉ số hình 6.5pt (plan-002 Phase 6) có được duyệt không (phần hỏi về plan-003 đã đóng: **chưa duyệt**) | xác nhận của chủ dự án |
| U-06 | Cân đáy 3 cột, quy tắc không mồ côi tiêu đề (QG-4.3, 4.5) | chương mẫu đủ chữ ≥ 4 trang bài tập |
| U-07 | Mâu thuẫn giữa các đặc tả (IV.3) | quyết định chọn nguồn chuẩn |
| U-08 | LuaLaTeX cho showcase/demo ở mức thị giác; `e01…e20` trên pdfLaTeX/LuaLaTeX | demo và showcase đã dựng LuaLaTeX không lỗi nhưng chưa duyệt mắt; ca biên chỉ chạy XeLaTeX |

## IV.2 Điểm triển khai tốt cần bảo vệ

1. **Tỷ lệ lưới suy từ `\textwidth`:** 65.5/3.5/31.0 và 31.2/3.2 đo khớp tuyệt đối (G04, G05).
2. **Xuất bản vector sạch:** mọi PDF đúng 210×275mm, phông nhúng, 0 ảnh raster, demo/showcase 0 lỗi trên XeLaTeX và LuaLaTeX (G01, F06).
3. **Tương thích nạp gói:** `xcolor[table]`, `geometry`, `hyperref`+`cleveref`, `book`, `draft` đều không lỗi (E09–E15).
4. **Tách màu chữ nhỏ `#C8321A`:** đạt 4.84–5.35:1 trên mọi nền đã đo (`token_audit`).
5. **Nền kem Summary đa trang không rò:** `e17` giữ nền 3 trang, trang 4 sạch (M02).

## IV.3 Mâu thuẫn nội tại của nguồn chuẩn

| Chủ đề | Nguồn A | Nguồn B |
|---|---|---|
| Phía cột Goals | D03:33 (lẻ: trái) | plan-001 Step 2.7 "cột ngoài" |
| Vạch CAUTION | D04:96 0.75pt, nhãn navy | D07:74, D10:83 1.5pt đỏ cam |
| Cột lề trang Frontiers | D06:23-27 63.5/33 | lưới chung 65.5/31 |
| Vòng xoáy Figure 1.2 | D04:110 nét đứt | D05:94 nét liền |
| Lề trang | D02:49, D04:45, D07:31, D11:35 mỗi nơi một giá trị | plan-001:26 |

---

# SELF-AUDIT

- [x] **Không viết kế hoạch sửa hay mã vá.** "Đạt khi" chỉ mô tả trạng thái đích. Không tệp nguồn nào bị sửa (SHA-256 khớp).
- [x] **Mỗi phán quyết lỗi có cặp chuẩn ↔ thực tế và mã BUG.** Dòng PASS ghi bằng chứng đo hoặc vị trí. Các dòng gộp II.7 (P1-S1…S3) trỏ về dòng chi tiết thay vì mang mã riêng.
- [~] **Bao phủ:** đủ plan-001 Step 1.1–5, plan-002 Phase 0–7, plan-003 và D01–D12 ở mức hạng mục. **Không phải 100% từng câu đặc tả**: các tỷ lệ diện tích màu, "3 từ khóa cảm quan", whitespace ratio và một số spacing ±vài pt trong D01–D12 không được chấm riêng. Không có SCL nên không thể chứng minh đầy đủ theo ID.
- [x] **Thống kê:** đã đối chiếu tự động mức độ giữa Phần II và Phần III; 50 mã duy nhất.
- [!] **Tính độc lập:** không đạt (xem khai báo đầu tài liệu). Nên có người khác soát lại BUG-06 (mâu thuẫn nguồn).

---

# PHỤ LỤC A — ĐÍNH CHÍNH SAU PHASE 1 CỦA plan-004 (2026-11-27)

Phần trên giữ nguyên như lúc lập hồ sơ (điểm và thống kê **không** tính lại). Đo bổ sung cho thấy:

| Mục | Hồ sơ ghi | Đính chính |
|---|---|---|
| BUG-05 | "Hồi quy (không có trước plan-003)" | **Sai.** Cơ chế để lại trang trống có từ trước: fixture `w03` tái hiện trên bản trước plan-003. plan-003 chỉ làm lỗi lộ ra trong demo |
| V08 (hình 1.13) | PASS (EXACT) | **DEFECT** (BUG-53) |
| V11 (hình 1.33) | PASS (EXACT) | **DEFECT** (BUG-57) |
| V13 (5 sơ đồ Summary) | PASS (EXACT) | **DEFECT** (BUG-55, 56); chỉ S1 đạt |
| V16, U-04 | UNVERIFIABLE | đã soi 400%: 5 đạt / 11 không đạt (`reviews/checklists/figures.md`) |
| Hình 1.34 | không ghi nhận | **sai nội dung vật lý** (BUG-54) |
| Lớp 4 | – | thêm BUG-51 (đối số nhiều đoạn gây lỗi biên dịch), BUG-52 |

Hệ quả: điểm 47.0 là **cao hơn thực tế**, vì bỏ sót ít nhất 7 lỗi (4 P1, 3 P2). Chi tiết ở `plan-004` §8.


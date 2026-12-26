# HỒ SƠ KIỂM TOÁN PHÁP Y (TÁI KIỂM) — Pearson University Physics Design System

**Ngày:** 2026-11-27 · **Nhiệm vụ:** plan-004 task 8.5 · **Bản kiểm:** commit `74bc7eb`, cây làm việc sạch
**Phạm vi khóa:** chỉ đối chiếu, phát hiện, phân tích nguyên nhân, chấm điểm, lập bằng chứng. Không có kế hoạch sửa hay mã vá.

> **Tính độc lập.** Phiên này không viết mã, test hay tài liệu của dự án. Nhật ký plan-004, `tests/` và `reviews/checklists/figures.md` được coi là **tuyên bố cần kiểm**, không phải bằng chứng. Tác tử kiểm toán có thể cùng họ mô hình với tác tử viết mã, nên vẫn có thể chung điểm mù. Đây không thay cho người đọc soát.

---

# PHẦN I — BẢNG ĐIỂM & PHÁN QUYẾT

## I.1 Chế độ kiểm định và giới hạn quan sát

**Mode A (mã đối chiếu đặc tả), có đo và duyệt mắt trên PDF dựng lại.** Dự án không có PDF sách gốc, nên không đạt Mode C.

| Thành phần | Nội dung |
|---|---|
| Ground truth | `design/design_01…12` (`D07:74` = design_07 dòng 74), `plans/plan-001`, ADR-001…023 |
| Artifacts | 4 `.sty`, 16 `.tikz`, `api/`, `demos/`, `examples/example-002…`, `tests/`, `tools/` |
| Cách dựng | TeX Live trên Windows, XeLaTeX + LuaLaTeX; pdfLaTeX cho chính sách engine. Mọi bản dựng nằm ở thư mục tạm |
| Bộ kiểm có sẵn | `run_all --baseline`: **129 xanh / 0 đỏ / 129**, 0 hồi quy. Không được coi là bằng chứng đạt (xem §II.9) |
| Ca biên mới | Khoảng 1600 vị trí quét dòng chảy và hơn 50 ca lỗi riêng, chủ yếu XeLaTeX; ca hỏng chính được lặp trên LuaLaTeX |
| Thử đột biến | 4 nhóm: cố ý làm sai hình hoặc gỡ một bản sửa rồi chạy lại bộ kiểm |
| Toàn vẹn dự án | SHA-256 của mọi tệp ngoài `.git` trước và sau kiểm toán **trùng nhau** (chụp trước khi tạo hồ sơ này). Không commit, không đổi nhánh |

**Ký hiệu đối chứng** (dùng ở Phần II):

- **[Đ]** kiểm toán viên tự đo (PyMuPDF, log hoặc ca biên riêng).
- **[M]** duyệt mắt.
- **[T]** chỉ dựa vào ca có sẵn `eNN`, do kiểm toán viên chạy lại. **Không phải đo độc lập.**

## I.2 Bảng điểm 6 lớp

Điểm là phán đoán có trừ lỗi, không phải công thức tự động. Thang và trọng số giữ như `reviews_04`.

| Lớp | Trọng số | Điểm | Trạng thái | Nhận định cốt lõi |
|---|---:|---:|---|---|
| 1. Bao phủ & truy vết | 20% | 88 | DRIFT | Gần đủ mẫu trang và thành phần. Hình tóm tắt S2 thiếu vectơ B; thiếu kiểu đầu mục Summary |
| 2. SSOT & token | 15% | 90 | PASS có ghi chú | Bốn audit sạch. Chữ trong 3 loại hộp là đen thuần, không phải token mực |
| 3. Thị giác & vi typography | 25% | 68 | DEFECT | Trang chẵn không phản chiếu ngoài `\PGRow`; thân bài trong hàng mất dấu hiệu ngắt đoạn; lỗi đang thấy trong PDF giao |
| 4. Hành vi & ca biên | 20% | 52 | DEFECT | Mất nội dung không báo lỗi (footnote, hàng lồng trong hộp); tiêu đề PROBLEMS mồ côi; lưới bài tập đè chân trang |
| 5. Kiến trúc & vệ sinh | 15% | 80 | DRIFT | Nạp gói và tuỳ chọn ổn. Bộ chia cột tự viết không xử lý insert; đối số tuỳ chọn cuối nuốt chữ |
| 6. Hồi quy liên milestone | 5% | 70 | DRIFT | 129/129 xanh, nhưng phép đo có lỗ hổng chứng minh được |
| **Tổng có trọng số** | 100% | **74.0** | DEFECT | 17.60 + 13.50 + 17.00 + 10.40 + 12.00 + 3.50 = 74.00 |

**Điểm: 74/100** (`reviews_04`: 47.0, và phụ lục của hồ sơ đó ghi con số ấy cao hơn thực tế).

## I.3 Thống kê vấn đề (chỉ lỗi còn mở tại bản kiểm)

| P0 | P1 | P2 | Tổng |
|---:|---:|---:|---:|
| **2** | **7** | **10** | 19 (`BUG-65` … `BUG-83`) |

Theo nhãn chính: `DEFECT` 14 (65–72, 74–78, 80) · `DRIFT` 3 (79, 81, 82) · `MISSING` 1 (73) · `TECH DEBT` 1 (83).
Rủi ro phát hành `R-01` (pháp lý) **không** nằm trong số đếm. Mục `UNVERIFIABLE`: 11 (§IV.1).

## I.4 Cổng phán quyết

# `REWORK REQUIRED` — Cổng QG-8: **KHÔNG ĐẠT**

QG-8 đòi `run_all` xanh **và** 0 P0, 0 P1. Vế đầu đạt (129/129). Vế sau **không đạt**: còn 2 P0 và 7 P1.

Dù hạ toàn bộ nhóm "dùng lồng bất thường" (BUG-66) xuống P2, vẫn còn 1 P0 (BUG-65, cách dùng bình thường). Dù người đọc không đồng ý mức của từng P1, trong đó BUG-67, 68, 73 **đang thấy được trong PDF giao** (`example-002`).

Tuyên bố "theo sổ lỗi không còn mã mở" của plan-004 chỉ đúng với **sổ lỗi đó**.

---

# PHẦN II — MA TRẬN ĐỐI CHIẾU 1-1

`C` = components, `PG` = pages, `T` = tokens, `V` = vectors. `show pN` = trang vật lý N của showcase dựng lại. "ADR" trong cột trạng thái ghi theo mã tệp ở `plans/adr/`.

## II.1 Token, lưới, trang

| ID | Chuẩn | Thực tế | Trạng thái | Mức | Mã | Đối chứng |
|---|---|---|---|---|---|---|
| G01 | Khổ 210×275mm | 595.28×779.53bp | PASS (EXACT) | – | – | [Đ] |
| G02 | Lề trong/ngoài | 48/52pt (x = 47.8 / 543.5bp trang lẻ) | PASS (ADR-DELTA 001, 010) | – | – | [Đ] |
| G03 | Lề trên/dưới 38/40 | khớp token | PASS (ADR-DELTA 010) | – | – | [Đ] đọc `T` |
| G04 | Cột 65.5/3.5/31 | hộp cột chính 325.9pt; cột chính trang chẵn bắt đầu x=222.8 | PASS (EXACT) | – | – | [Đ] |
| G05 | 3 cột 31.2/3.2 | đúng | PASS (EXACT) | – | – | [T] e27, e41 |
| G06 | Phản chiếu chẵn/lẻ (D04:27-41) | đúng **trong** `\PGRow`; **sai** cho tiêu đề và hộp đặt ngoài hàng | DEFECT | P1 | BUG-67 | [Đ][M] |
| G07 | Khối full-width thẳng hai mép | đúng | PASS (EXACT) | – | – | [Đ] |
| G08–G09 | Running head: bố cục, đúng ngữ cảnh | đúng trên các trang đã xem | PASS (EXACT) | – | – | [M] + [T] e24, e38 |
| G10–G11 | Folio 10.5; head 8.2; bản quyền 6.8 | 8.20 / 6.80 hiệu dụng; folio theo e38 | PASS (EXACT) | – | – | [Đ] / [T] |
| G12 | Chuỗi bản quyền của đặc tả (D11 BP 4) | chuỗi khác, năm viết cứng | DRIFT | P2 | BUG-82 | [Đ] `T`; xem R-01 |
| C01–C02 | Bảng màu gốc (gồm `#FDF7D5`) | token khớp | PASS (EXACT) | – | – | [Đ] |
| C03 | 3 màu chỉnh cho tương phản | khớp | PASS (ADR-DELTA 004) | – | – | [Đ] |
| C04–C05 | `#1E7898`, `#1E293B`, `#3B82B6` | có và được dùng | PASS (ADR-DELTA 019) | – | – | [Đ] |
| C06 | Chữ thân hộp `#1A1A1A` (D04 bảng màu; D06:73) | `#000000` ở bước chiến lược, câu hỏi TYU, thân Frontiers | DEFECT | P2 | BUG-80 | [Đ] |
| F01 | Phông | EB Garamond / Source Sans / Libertinus | PASS (ADR-DELTA 002) | – | – | [Đ] |
| F02 | Sans theo đúng cỡ danh nghĩa | hiệu dụng = danh nghĩa | PASS (EXACT) | – | – | [Đ] |
| F03 | Thân bài: thụt đầu dòng ~14pt (D04 cấp 5; D06 cấp 5; D09 cấp 5) | trong `\PGRow` và phần dẫn mở chương: **không thụt, không giãn đoạn** | DEFECT | P1 | BUG-68 | [Đ][M] |
| F04 | 60–80 ký tự/dòng | cột chính trung bình 77.0 (68–82; 172 dòng đầy). Dòng ngoài hàng rộng 100%, chưa đo | PASS (ADR-DELTA 003) | – | – | [Đ] chương mẫu |
| F05 | Chính sách pdfLaTeX | tiếng Việt: đúng 1 lỗi ở cả 4 gói; `allowpdftex` không dấu: 0 lỗi; `allowpdftex` có dấu: 7 lỗi (ngoài phạm vi ADR) | PASS (ADR-DELTA 023) | – | – | [Đ] |
| F06 | Vectơ, phông nhúng | phông CID nhúng, 0 ảnh raster | PASS (EXACT) | – | – | [Đ] |
| S01–S02 | SSOT; khoảng cách bội 4.5 | 4 audit sạch; 51 khoảng cách | PASS (EXACT) | – | – | [T] (phạm vi audit: §II.9) |

## II.2 Thành phần sư phạm

| ID | Chuẩn | Thực tế | Trạng thái | Mức | Mã | Đối chứng |
|---|---|---|---|---|---|---|
| K01 | Caution rộng cột chính | 323pt, đúng rộng; sai phía ở trang chẵn | DEFECT | P1 | BUG-67 | [Đ] |
| K02–K03 | Vạch, đệm, cỡ | hai vạch 1.5pt | PASS (ADR-DELTA 009, 005) | – | – | [Đ] |
| K04, K07 | Băng Strategy ~20pt; chủ đề sans thường | 20.0pt; Regular 9.5 | PASS (EXACT) | – | – | [Đ] |
| K05 | Strategy 1 cột rộng cột chính | đúng rộng; sai phía ở trang chẵn | DEFECT | P1 | BUG-67 | [Đ] |
| K06 | Strategy 2 cột, ngắt trang | chữ thường: không mất ở 2×26 vị trí, cả hộp dài hơn một trang. Footnote: mất | DEFECT | P0 | BUG-65 | [Đ] |
| K08–K09 | Màu nhãn bước, khe bước | khớp | PASS (ADR-DELTA 004, 005) | – | – | [Đ] |
| K10, K13 | Vạch 1.2; tiêu đề ~10pt; vạch đáy 0.75 | khớp | PASS (EXACT) | – | – | [Đ] |
| K11, K16 | Lời giải chảy hai cột, ngắt trang, không mất | chữ, công thức, khối 140pt: không mất (hai dạng ví dụ × 21 vị trí). Footnote: mất | DEFECT | P0 | BUG-65 | [Đ] |
| K12, K14 | Không vạch dọc; gạch đơn vị 45–60° | đúng | PASS (EXACT) | – | – | [T] e37 + [M] |
| K15 | `Continued` | tự động, đúng phía; không đè chữ hay footnote (21 vị trí) | PASS (EXACT) | – | – | [Đ] |
| K31 | Chữ đứng sau ví dụ phải được in | chữ mở đầu bằng `[` ngay sau ví dụ **biến mất** | DEFECT | P1 | BUG-71 | [Đ] |
| K17–K18 | TYU 2 vạch 0.75; câu hỏi cùng dòng | đúng | PASS (EXACT) | – | – | [Đ] |
| K19 | Bảng rộng cột chính | đúng rộng; sai phía ở trang chẵn (`show p8`) | DEFECT | P1 | BUG-67 | [Đ][M] |
| K20–K24 | 32/68; 0.6/1.0; đầu 20pt, 8.5; `Table X.Y`; `Note:` đậm | khớp | PASS (EXACT) | – | – | [Đ] |
| K25 | Bảng dài không mất hàng | 80 hàng × 21 vị trí: đủ | PASS (EXACT) | – | – | [Đ] |
| K32 | Tiêu đề bảng không mồ côi | tiêu đề + hàng đầu bảng nằm một mình ở đáy trang | DEFECT | P2 | BUG-74 | [Đ][M] |
| K33 | Ô rất cao không mất chữ | một ô cao hơn trang: mất 29/60, chỉ có `Overfull \vbox` | DEFECT | P2 | BUG-75 | [Đ] |
| K26 | Frontiers 31% | 154.2pt | PASS (ADR-DELTA 016) | – | – | [Đ] |
| K27 | Cỡ và nét Frontiers | tên 10.5, thân 8.6, ảnh 42% [T]; kẻ phân tách là navy, D06 ghi `#94A3B8` | DRIFT | P2 | BUG-82 | [Đ][T] |
| K28–K29 | Placeholder; tiểu mục 11.2 | đạt | PASS (EXACT) | – | – | [Đ] |
| K30 | Cỡ đầu mục | 15.5 | PASS (ADR-DELTA 005) | – | – | [Đ] |

## II.3 Mở đầu chương

| ID | Chuẩn | Thực tế | Trạng thái | Mã | Đối chứng |
|---|---|---|---|---|---|
| O01 | Lẻ: Goals trái; chẵn: phải | đúng | PASS (ADR-DELTA 017) | – | [Đ][M] |
| O02–O03 | Hero tràn trên và hai bên, 42% | 0→595bp, cao 328.6bp | PASS (EXACT) | – | [Đ] |
| O04 | Vùng tiêu đề, số đỏ trang chẵn | có | PASS (EXACT) | – | [M] |
| O05–O06 | Màu, cỡ ô số | `#EEF1F4`, 125×150 | PASS (ADR-DELTA 018, 006) | – | [Đ] |
| O07–O11 | Số 70pt, drop cap, bullet tròn, các kẻ, không running head | đúng | PASS (EXACT) | – | [M] + [T] e39 |
| O12 | Nội dung dài không mất | goals 40 ý, intro 60 đoạn ở trang chẵn, tiêu đề 5 dòng, số 100: đủ | PASS (EXACT) | – | [Đ] |
| O13 | Đoạn dẫn nhiều đoạn phân biệt được | không thụt, không giãn | DEFECT (P1) | BUG-68 | [Đ] |

## II.4 Mục lục

| ID | Chuẩn | Thực tế | Trạng thái | Đối chứng |
|---|---|---|---|---|
| T01–T02 | Brief Contents; khối tiền đề | có; bố cục "hai cột" là cách hiểu của tác tử (U-09) | PASS (EXACT) | [M] |
| T03, T05–T06 | Kẻ cột `#CBD5E1`; Part ~11pt + vạch 1.2; màu accent/ink | khớp | PASS (EXACT) | [Đ][M] |
| T04, T08–T10 | 3 trục; không kẻ dưới tiêu đề; hai cột cùng baseline; Summary/Problems | đạt | PASS (EXACT) | [T] e40 + [M] |
| T07 | Tiêu đề 19–22pt | 24pt | PASS (ADR-DELTA 005) | [Đ] |

## II.5 Hình vectơ (16 hình, soi 400%; 1.13 và 1.14 chia đôi)

| ID | Hình | Thực tế | Trạng thái | Mức | Mã |
|---|---|---|---|---|---|
| V02–V03 | 1.2 | đủ nhãn, đường gióng, nhãn (b) | PASS (EXACT); vòng xoáy PASS (ADR-DELTA 021) | – | xem §IV.4 |
| V04 | 1.8 thước dây | "thước chu vi" là **dải thẳng dài đúng bằng** thước đường kính, ghi 424 mm so với 135 mm | DEFECT | P1 | BUG-72 |
| V05 | 1.8 chú giải | đoạn chữ xanh, 2 gióng, 2 mũi chấm bi | PASS (EXACT) | – | – |
| V06–V09 | 1.12, 1.13, 1.14 | toạ độ cộng vectơ của 5 ô 1.13 đã kiểm bằng số: đúng; không đè | PASS (EXACT) | – | – |
| V11–V12 | 1.33, 1.35–1.37 | cung khớp số đo | PASS (EXACT / ADR-DELTA 004) | – | – |
| V17 | 1.34, 1.38 | 1.34 không ghi góc cho C, D; số `60.0°` trong D12 không có ở hình nào; 1.38 đường tham chiếu nét đứt vẽ chồng lên trục liền | DRIFT | P2 | BUG-79 |
| V13-S1 | hình bình hành | R = A + B đúng; cạnh đối là nét đứt, D11 ghi "hai cặp mũi tên song song" | DRIFT | P2 | BUG-79 |
| V13-S2 | thành phần | **không có B, B_x, B_y** | MISSING | P1 | BUG-73 |
| V13-S3 | vectơ đơn vị | `A_x î` màu cam, `A_y ĵ` màu của A | DRIFT | P2 | BUG-79 |
| V13-S4 | tích vô hướng | cung φ vượt qua B khoảng 7° | DEFECT | P2 | BUG-77 |
| V13-S5 | tích có hướng | chiều A×B đúng quy tắc bàn tay phải trong phép chiếu | PASS (EXACT) | – | – |
| V10, V14–V15 | vừa cột; cỡ nhãn; chú thích | đạt | PASS (ADR-DELTA 022) | – | [T] e45, e46 |

## II.6 Summary, Key Terms, Problems

| ID | Chuẩn | Thực tế | Trạng thái | Mức | Mã | Đối chứng |
|---|---|---|---|---|---|---|
| M01–M02, M06 | Không trang thừa; nền không rò; kiểu trang đặc biệt | đạt | PASS (EXACT) | – | – | [M] + [T] e42 |
| M03, M05 | 10/24, kẻ 1.0; kẻ hàng 0.5 `#C8BFA8` | khớp | PASS (EXACT) | – | – | [Đ] |
| M04 | Số phương trình sát mép phải | đúng | PASS (EXACT) | – | – | [Đ][M] |
| M15 | Phương trình rộng không vượt cột | chạy ra lề ngoài, chỉ có `Overfull \hbox 40pt` | DEFECT | P2 | BUG-76 | [Đ] |
| M16 | Thân 9.2–9.5; đầu mục chủ đề Sans Bold (D11 cấp 3–4) | cột trái 10pt; không có lệnh đầu mục, `\textbf` ra serif | DRIFT | P2 | BUG-81 | [Đ] |
| M07–M09, M11–M13 | 2 tiểu cột; không viền; `?` 18pt; dòng dẫn; canh đều; 8.8pt | đạt | PASS (EXACT / ADR-DELTA 002) | – | – | [Đ][M][T] e41 |
| M10 | PROBLEMS 16–18 | 19.5 | PASS (ADR-DELTA 005) | – | – | [Đ] |
| M14 | Đáy 3 cột cân trên trang đầy | trang đầy của chương mẫu chấp nhận được | PASS (EXACT) | – | – | [M] |
| M17 | Tiêu đề PROBLEMS không mồ côi (plan-001 QG-4.3) | mồ côi ở 17/66 vị trí quét | DEFECT | P1 | BUG-69 | [Đ] |
| M18 | Lưới bài tập nằm trong vùng chữ | đè dòng bản quyền | DEFECT | P1 | BUG-70 | [Đ][M] |

## II.7 Bao phủ plan và deliverables

| ID | Tuyên bố | Kết quả tái kiểm | Trạng thái |
|---|---|---|---|
| P4-0 | Sao lưu, ADR | ADR-001…023 có đủ; chưa kiểm lại `archive/MANIFEST` và nguồn duyệt trong chat | UNVERIFIABLE (U-08) |
| P4-1 | Bộ kiểm đi trước | Có; fixture cũ `e01…e21`, `w01…w03` **không bị sửa** và không phép kiểm nào của 29 ca đầu bị gỡ | PASS (EXACT) |
| P4-3 | Hết mất nội dung | Đúng cho các ca đã có; sai cho BUG-65, 66, 71, 75 | DEFECT |
| P4-4 | Token tập trung | audit sạch | PASS (EXACT) |
| P4-5, 6 | QG-5, QG-6 đạt | Còn BUG-67, 68, 69, 70, 74 | DEFECT |
| P4-7 | "16/16 hình đạt" | Sai: S2, S4, 1.8 và các mục DRIFT ở §II.5 | DEFECT |
| P4-8 | API, showcase, duyệt mắt | PDF đã commit của demo và showcase **trùng chữ** với bản dựng lại. API không nhắc việc mất footnote. Duyệt mắt đã bỏ lọt BUG-67, 68 trên chính showcase | DRIFT |

### Trạng thái các mã cũ liên quan

| Mã cũ | Kết luận tái kiểm |
|---|---|
| BUG-01, 02, 04, 58 | Không tái hiện được với nội dung chữ thường [Đ] |
| BUG-03 | Hàng đơn đạt; hàng lồng hoặc hàng trong hộp vẫn mất (BUG-66) |
| BUG-12 | **Chỉ đóng một nửa.** `reviews_04` ghi "Đạt khi: … rộng đúng cột chính **và nằm đúng phía theo trang**". Vế sau chưa đạt (BUG-67). Ca `w01` chỉ đo bề rộng |
| BUG-47 | Đóng một phần (BUG-83) |
| BUG-56 | Lỗi nhãn đã hết; còn thiếu vectơ (BUG-73) |
| BUG-61, 63 | Đúng ca đã nêu; cùng họ lỗi còn ở tiêu đề PROBLEMS và bảng (BUG-69, 74) |
| BUG-64 | **Xác nhận đã sửa.** Gỡ `\penalty0` thì `e50` (18 `Overfull`) và `show` chuyển đỏ |
| Các mã còn lại | Không được đo lại riêng từng mã. Không phát hiện tái phát trong phạm vi các mục ở Phần II |

## II.8 Ca biên và kiến trúc

Quét mức đầy trang: mỗi khối được đặt sau đoạn đệm cao dần, cả sau chữ thường lẫn sau `\PGRow`.

| ID | Ca | Kết quả | Trạng thái | Mã |
|---|---|---|---|---|
| E31 | Caution, TYU, Strategy 1 và 2 cột, Strategy 2 cột dài có tiêu đề dài, ví dụ, bảng, sidebar | không mất mốc, không tràn đáy | PASS (EXACT) | – |
| E32 | SectionHead, tiểu mục, PGRow, PGRow có hình lề cao, PGRow + sidebar, PGThreeCol, KeyTerms | không mất, không tràn; hai loại đầu mục không mồ côi | PASS (EXACT) | – |
| E33 | Đầu mục ở đáy **trong** cột `\PGRow` (đầu mục, tiểu mục, ví dụ, nhóm bài, tiêu đề đáp án) | không mồ côi | PASS (EXACT) | – |
| E34 | Ví dụ nhiều trang có công thức và khối cao; bảng 80 hàng; ví dụ kèm footnote ngoài hộp; Summary + KeyTerms | không mất, nhãn không đè | PASS (EXACT) | – |
| E35 | `\ProblemsTitle` + `ProblemsGrid`, 4 biến thể × 66 vị trí | mồ côi 17/66 (hai biến thể có `\ProblemsTitle` đứng ngoài); tràn đáy 1/66 ở **cả 4** biến thể | DEFECT | BUG-69, 70 |
| E36 | Footnote trong 13 loại khối | mất ở ví dụ, Strategy 2 cột, PGThreeCol; 10 loại còn lại giữ được | DEFECT | BUG-65 |
| E37 | Khối lồng | `\PGRow` trong Caution mất 60/60; hàng trong hàng 35/60 và 50/60; bảng trong hàng lồng 41/60; PGThreeCol trong PGRow 26/60; Strategy 2 cột trong Caution 54/60 | DEFECT | BUG-66 |
| E38 | Ví dụ trong PGRow, Caution, multicols, itemize | đủ nội dung | PASS (EXACT) | – |
| E39 | `oneside`: mở chương + ví dụ dài | đủ; `Continued` đúng mép phải | PASS (ADR-DELTA 013) | – |
| E40 | `book` + hyperref + cleveref | 0 lỗi, số tham chiếu đúng theo chương | PASS (EXACT) | – |
| E41 | Tuỳ chọn lớp `twocolumn` | lỗi `paracol` rõ ràng, tài liệu không nói trước | UNVERIFIABLE (không đặc tả yêu cầu) | – |
| E42 | LuaLaTeX | demo, showcase, chương mẫu: cùng số trang, sai khác ảnh 40dpi dưới 1% mỗi trang. BUG-65, 66, 67 tái hiện; BUG-69 tái hiện 17/66 | – | – |

## II.9 Soi chính các phép đo

| ID | Phát hiện | Bằng chứng [Đ] |
|---|---|---|
| H01 | `chk_visible` bỏ qua **mọi** chữ có mép trên từ dòng bản quyền trở xuống (`w[1] >= foot_y-1`), chỉ trừ chữ vượt mép giấy | Trang thử in một dòng chữ ở y=766 (bản quyền y=733, trang 780): `chk_visible` trả về **rỗng**. Điều kiện này đã có từ Phase 1 |
| H02 | Dung sai góc quá rộng: chấp nhận cung thiếu tới `min(24, max(9, 20%))` độ | Sửa cung 1.37 từ 120° còn 105°, nhãn giữ `120°`: `e45` không báo hình 1.37. Cùng lần chạy, hai hình khác bị sai 8–9° theo chiều **thừa** thì bị bắt |
| H03 | Không kiểm hướng vectơ, vectơ thiếu, cung không gắn nhãn số | Quay B hình 1.37 sang 160° (nhãn 120°), xoá R khỏi S2, kéo cung S4 tới 85°, lật A×B hướng xuống: **không đột biến nào bị bắt vì chính nội dung đó**. `e45` chỉ đỏ ở một đột biến thứ năm (1.35) do nét vô tình cắt nhãn |
| H04 | Không ca nào kiểm phía của đầu mục hay hộp đặt ngoài hàng trên trang chẵn, thụt đầu dòng trong hàng, footnote, hàng trong hộp, quét đáy trang cho `\ProblemsTitle` | đọc `cases.json`; BUG-65…70 cùng tồn tại với 129/129 xanh |
| H05 | `chk_blank` coi trang có từ 3 từ trở lên là không trống | đọc mã; demo có các trang chỉ một tiêu đề và một dòng chú |
| H06 | Thay đổi phép đo so với Phase 1 | `token_audit` 26→29 màu (ADR-019, hợp lệ). `chk_visible` thêm ngoại lệ cho số trang cùng baseline bản quyền. 4 test `qg` thêm `allowpdftex` (ADR-023) và tên chương. Không thấy fixture cũ bị nới |
| H07 | `e50` phát hiện đúng BUG-64 | thử gỡ bản sửa |

`reviews/checklists/figures.md` do chính tác tử dựng hình soi; bảng "16 đạt" **không đứng vững** (§II.5).

---

# PHẦN III — SỔ LỖI ĐÓNG BĂNG

Mỗi mục: **Chuẩn · Bằng chứng · Gốc rễ · Ảnh hưởng · Đạt khi.** Mã tái hiện tối thiểu ở Phụ lục A. "Gốc rễ" là suy luận từ mã, trừ khi ghi đã thử.

## III.1 P0

### BUG-65 — P0 — DEFECT — Footnote biến mất, không báo gì
- **Chuẩn:** plan-001 QG-4.3 và tiêu chí xuyên suốt của plan-004 Phase 3/3b: không mất nội dung; ADR-015: không đặt được thì phải dừng bằng lỗi.
- **Bằng chứng:** A-1. Trong `\WorkedExample` (luồng hai cột mặc định), `\StrategyBox[2]`, `\PGThreeCol`: số chỉ chú thích vẫn in, chữ chú thích **không có trong PDF**. 0 lỗi, 0 cảnh báo gói. XeLaTeX và LuaLaTeX.
- **Gốc rễ:** ba khối dựng nội dung vào hộp dọc riêng (`\PT@galley`, `T`) rồi `\vsplit`. Insert nằm trong hộp dọc đó không được chuyển lên trang.
- **Ảnh hưởng:** chú thích nguồn, điều kiện bài toán, đơn vị có thể mất khỏi sách in mà người soạn không biết. Ví dụ giải mẫu là khối dùng nhiều nhất. `api/` §12 không nhắc.
- **Đạt khi:** mọi footnote trong ba khối được in, hoặc biên dịch dừng với lỗi rõ.

### BUG-66 — P0 — DEFECT — Khối nhiều cột lồng trong hộp hoặc hàng làm mất nội dung
- **Chuẩn:** như BUG-65.
- **Bằng chứng:** A-2, 60 đoạn có mốc: `\CautionBox{…\PGRow…}` mất **60/60**, trang 2 chỉ còn nền hồng chạy ra ngoài giấy, **không `Overfull \vbox`, không cảnh báo gói** (chỉ một `tcolorbox Warning`). `\PGRow` trong `\PGRow`: 35/60 (cột chính), 50/60 (cột lề). `\PGThreeCol` trong `\PGRow`: 26/60. `\StrategyBox[2]` trong Caution: 54/60.
- **Gốc rễ:** `\PT@boxedrow` lùi về cặp `minipage` không ngắt được (`T`).
- **Ảnh hưởng và cân nhắc mức:** cách lồng này ít gặp hơn cách dùng thường. Giới hạn "không ngắt được" **có** ghi trong `api/` §12 và plan-004, nhưng không ghi hệ quả là mất chữ, không có ADR chấp nhận, và trái nguyên tắc của ADR-015. Giữ P0 vì đây đúng lớp lỗi của BUG-02…04 và BUG-58.
- **Đạt khi:** giữ đủ nội dung, hoặc dừng với lỗi nêu tên lệnh.

## III.2 P1

### BUG-67 — P1 — DEFECT — Trang chẵn: đầu mục và hộp ngoài `\PGRow` nằm sai phía
- **Chuẩn:** D04:27-41 (trang chẵn: cột lề **trái**; cột chính **phải**, chứa đầu mục `1.1` và `CAUTION`); D09 BP 4; "Đạt khi" của BUG-12.
- **Bằng chứng:** A-3. Trang chẵn: `\CautionBox` ở x=53, bảng, Strategy 1 cột ở x≈52, đầu mục ở lề trái; chữ thân trong `\PGRow` cùng trang bắt đầu ở x=222.8. **Thấy trong PDF giao:** `example-002` trang vật lý 6 (đầu mục 1.1 và CAUTION vắt từ cột lề sang cột chính), trang 8 (Table 1.1). Chương mẫu trang 2 (tiểu mục nằm trên cột lề, đoạn nó đứng đầu nằm bên phải). `\FrontiersSidebar` gọi rời thì luôn ở trái, kể cả trang lẻ.
- **Gốc rễ:** các khối chỉ đặt bề rộng `\PGMainW`; không khối nào xét chẵn lẻ khi đứng trong dòng chảy một cột.
- **Ảnh hưởng:** phá lưới đặc trưng ở gần nửa số trang thân bài. Đặt khối vào trong `\PGRow` thì đúng, nhưng showcase và chương mẫu đều không làm vậy, và `\SectionHead` thường đứng ngoài hàng.
- **Mức:** một người đọc khác có thể xếp P0 (vỡ bố cục trong PDF giao). Tôi giữ P1 vì không mất nội dung và trùng mức BUG-12.
- **Đạt khi:** mọi đầu mục và hộp thuộc cột chính nằm đúng phía trang thật.

### BUG-68 — P1 — DEFECT — Trong `\PGRow`, các đoạn văn dính thành một khối
- **Chuẩn:** D04 cấp 5, D06 cấp 5, D09 cấp 5: thụt đầu dòng đoạn mới khoảng 14pt (trừ đoạn đầu sau tiêu đề).
- **Bằng chứng:** A-4. Dòng đầu đoạn hai có cùng x=222.8 với đoạn một, không giãn thêm. `show p6`, chương mẫu trang 2: chỉ nhận ra đoạn mới nhờ dòng trước ngắn.
- **Gốc rễ:** `\PTTwoColumnFlow` đặt `\parindent=0pt` cho cả hai cột (`T:370,372`), không đặt `\parskip`.
- **Ảnh hưởng:** `\PGRow` là dòng chảy thân bài chính và cũng dựng phần dẫn mở chương. Dòng `F03` của `reviews_04` ghi đạt thụt 13.5pt chỉ đúng với dòng chảy thường.
- **Đạt khi:** đoạn mới phân biệt được theo đặc tả, hoặc có ADR chọn kiểu khác.

### BUG-69 — P1 — DEFECT — Tiêu đề PROBLEMS đứng một mình ở đáy trang
- **Chuẩn:** plan-001 QG-4.3; cùng họ GAP-09, BUG-61.
- **Bằng chứng:** A-5. Quét 66 vị trí (đệm 360–620pt, bước 4pt): vạch, chữ `PROBLEMS` và dòng dẫn ở trang này, bài đầu tiên ở trang sau tại **17 vị trí** (từ 540pt). XeLaTeX và LuaLaTeX; xảy ra cả khi khối đứng sau `\PGRow` (5/26 ở lượt quét thưa).
- **Gốc rễ:** `\ProblemsTitle` (`PG`) không dành chỗ cho nội dung theo sau.
- **Ảnh hưởng:** xảy ra ở đúng chỗ mọi chương chuyển sang bài tập.
- **Đạt khi:** không vị trí quét nào tách tiêu đề khỏi bài đầu.

### BUG-70 — P1 — DEFECT — Lưới bài tập chạy xuống, đè dòng bản quyền
- **Chuẩn:** plan-001 QG-7.2 (không tràn); cùng loại BUG-60.
- **Bằng chứng:** A-5. Mỗi biến thể trong 4 biến thể có **1/66** vị trí mà dòng cuối cả ba cột nằm ở y≈734–736bp, dưới vùng chữ, in đè lên `Copyright…`. Kèm `Overfull \vbox` 1.5–11.5pt "while \output is active" (9–13 lần mỗi tệp quét; không phải lần nào cũng thấy đè).
- **Gốc rễ (chưa thử cô lập):** `multicols` bắt đầu sát đáy trang, tương tự điều ADR-020 đã mô tả cho ví dụ.
- **Ảnh hưởng:** chữ đè nhau trên trang in. Hiếm theo vị trí nhưng không tránh được bằng cách viết. Bộ kiểm **có** phép đo bắt được nó, nhưng không ca nào quét tới.
- **Đạt khi:** không vị trí quét nào có chữ dưới vùng chữ.

### BUG-71 — P1 — DEFECT — Đối số tuỳ chọn cuối của `\WorkedExample` nuốt chữ
- **Chuẩn:** không mất nội dung.
- **Bằng chứng:** A-6. Sau ví dụ, xuống một dòng (không dòng trống) rồi viết `[SWALLOWED interval 0 to 1] is the range…`: đoạn trong ngoặc **biến mất**, vạch đóng bị thay bằng nhãn `Continued`. 0 lỗi, 0 cảnh báo. Có dòng trống thì không bị.
- **Gốc rễ:** chữ ký kết thúc bằng `O{}`; nội dung của đối số này không bao giờ được in, chỉ dùng để chọn nhãn.
- **Ảnh hưởng:** khoảng số, trích dẫn `[1]` sau ví dụ. Điều kiện kích hoạt hẹp, nên không xếp P0.
- **Đạt khi:** chữ không phải đối số chủ ý không bị mất im lặng.

### BUG-72 — P1 — DEFECT — Hình 1.8 sai nội dung đo
- **Chuẩn:** D08 §5 và BP 2: thước thứ hai **ôm vòng quanh chu vi** thành bên; `424 mm` là chu vi, `135 mm` là đường kính.
- **Bằng chứng:** `fig_1_8.tikz`: cả hai thước là `rectangle` từ `\cx-\rx` đến `\cx+\rx`. Ở 400% đó là hai dải thẳng **dài bằng nhau**, một dải ghi 135, một dải ghi 424.
- **Gốc rễ:** thước chu vi được vẽ thẳng, không theo cung elip.
- **Ảnh hưởng:** người học thấy hai đoạn thẳng bằng nhau mang hai số chênh π lần, đúng ở hình dùng để minh hoạ π. Cùng loại với BUG-54. "Hai bàn tay" vẫn là các khối chữ nhật (ghi ở BUG-79).
- **Đạt khi:** hình thể hiện rõ thước quấn quanh thân.

### BUG-73 — P1 — MISSING — Hình tóm tắt thành phần thiếu vectơ B
- **Chuẩn:** D11:88 (sơ đồ 2: `A_x, B_x` dọc trục x; `A_y, B_y` dọc trục y; ngoặc ôm `R_x, R_y`).
- **Bằng chứng:** `fig_sum_2_components.tikz` chỉ vẽ A (kèm A_x, A_y) và R. Showcase đặt hình cạnh phương trình `R_x = A_x + B_x`.
- **Gốc rễ:** hình giản lược; các lần sửa BUG-56 chỉ xử lý nhãn.
- **Ảnh hưởng:** R xuất hiện không có nguồn gốc; không hình nào cho thấy phép cộng thành phần. `figures.md` ghi đạt, `reviews_04` V13 từng ghi PASS.
- **Đạt khi:** đủ các thành phần để đọc được phép cộng.

## III.3 P2

| Mã · Nhãn | Chuẩn | Bằng chứng | Gốc rễ | Ảnh hưởng | Đạt khi |
|---|---|---|---|---|---|
| BUG-74 · DEFECT | plan-001 QG-4.3 | tiêu đề bảng + hàng đầu bảng ở đáy, mọi hàng dữ liệu ở trang sau: bảng có tiêu đề 4/48 lượt, bảng không tiêu đề 1/48 (A-7) | không giữ hàng đầu bảng cùng hàng dữ liệu đầu, cả chế độ `longtable` lẫn trong cột | đầu bảng trơ trọi (chế độ thường lặp lại đầu bảng ở trang sau) | không còn vị trí mồ côi |
| BUG-75 · DEFECT | không mất nội dung; ADR-015 | một ô bảng cao hơn trang: mất 29/60, chỉ `Overfull \vbox 639pt` | ô `p{}` không ngắt được | hiếm | dừng bằng lỗi gói hoặc ngắt được |
| BUG-76 · DEFECT | plan-001 QG-4.4 | phương trình dài chạy quá mép phải vùng chữ; `Overfull \hbox 40pt` | `\PTEquation` một hộp cứng | dễ bỏ qua vì chỉ là cảnh báo hbox | nằm trong cột hoặc lỗi rõ |
| BUG-77 · DEFECT | D11 sơ đồ 4: cung φ giữa A và B | A ở 20.9°, B ở 49.8°; cung khai `21:58`, đầu mũi tên vượt qua B | số viết tay không suy từ vectơ | góc φ vẽ lớn hơn thật khoảng 7° | cung kết thúc tại B |
| BUG-78 · DEFECT | tính đúng của nội dung mẫu | demo dòng 172: gạch bỏ đơn vị của **đáp số** `5 km`; dòng 178: `v = m/s 10`, gạch chữ `m`. `qg_phase2_test.tex:23` có `\cancelunit{km} 5 km` | minh hoạ lệnh bằng ví dụ vô nghĩa | tài liệu mẫu dạy sai cách triệt tiêu đơn vị | mẫu đúng vật lý |
| BUG-79 · DRIFT | D11 sơ đồ 1, 3; D12:104; D08:62 | S1 nét đứt thay mũi tên song song; S3 màu hai thành phần lệch nhau; 1.34 thiếu góc cho C, D và thiếu `60.0°`; 1.38 nét đứt chồng trục; 1.8 "tay" là khối vuông | hình giản lược, không đối chiếu từng dòng | nhất quán màu; dữ liệu hình bài tập chưa đủ nếu đề cần C, D | khớp đặc tả hoặc ADR |
| BUG-80 · DEFECT | mực `#1A1A1A` | bước Strategy, câu hỏi TYU, thân Frontiers in `#000000` | `tcolorbox` đặt lại màu chữ, mẫu không đặt `colupper` | sắc độ lệch giữa hộp và thân bài | cùng token mực |
| BUG-81 · DRIFT | D11 cấp 3–4 | cột trái Summary 10pt (đặc tả 9.2–9.5); không có lệnh đầu mục chủ đề, `\textbf` ra serif màu mực | `\SummaryRow` dùng `\PTBase` | phân cấp trang ôn tập yếu | khớp hoặc ADR |
| BUG-82 · DRIFT | D02 và D12 (kẻ đầu trang), D06 (kẻ sidebar), chuỗi bản quyền D11 BP 4 | một màu `PTRule` cho mọi running head; kẻ sidebar navy thay `#94A3B8`; chuỗi bản quyền mặc định khác. Hai ý đầu không có ADR (ý một chỉ ghi là "giới hạn") | khác biệt chưa được quyết định | không phân biệt được cố ý và sai lệch | ADR hoặc khớp |
| BUG-83 · TECH DEBT | BUG-47 "công cụ bắt được lỗi nặng" | §II.9 H01–H05 | phép đo theo triệu chứng đã biết; dung sai rộng | "xanh toàn bộ" tạo cảm giác an toàn giả | công cụ bắt được các lớp lỗi này, hoặc ghi rõ không bao phủ |

---

# PHẦN IV — CẦN XÁC MINH, RỦI RO & ĐIỂM SÁNG

## IV.1 UNVERIFIABLE và phạm vi chưa kiểm

| Mã | Chưa kiểm | Cần |
|---|---|---|
| U-01 | Độ khớp với sách gốc | PDF gốc |
| U-02 | In thử đen trắng, CMYK | bản in hoặc proof và tiêu chí |
| U-03 | Ảnh hero, chân dung, ảnh Figure 1.1 thật (mới thử chỗ trống) | ảnh 300 DPI |
| U-04 | **Duyệt mắt LuaLaTeX:** chỉ so ảnh tự động 40dpi với XeLaTeX; không tự xem từng trang LuaLaTeX | người xem |
| U-05 | Duyệt mắt demo, showcase, chương mẫu làm ở khoảng 60dpi và phóng to chọn lọc; **không** soi 400% cả trang. Chỉ 16 hình được soi gần 400% | soi thêm |
| U-06 | Ca biên pdfLaTeX ngoài chính sách engine và các ca có sẵn | – |
| U-07 | Phần lớn quét mới chỉ chạy XeLaTeX. Quét dùng một dạng nội dung cho mỗi khối; không chứng minh hết các tổ hợp | – |
| U-08 | Nguồn duyệt của ADR (trích lời trong chat), `archive/MANIFEST`, git trước Phase 1 | chủ dự án xác nhận |
| U-09 | Các "cách hiểu do tác tử chọn" (ADR-015, ADR-016, bố cục Brief Contents) | chủ dự án duyệt |
| U-10 | `\marginpar`: chữ không thấy trong PDF ở ca thử, kể cả ngoài hàng; chưa phân biệt do gói, `paracol` hay vùng lề quá hẹp, nên **không cấp mã**. Float trong ví dụ gây lỗi `Float(s) lost` (có lỗi, không im lặng) | ca cô lập |
| U-11 | API reference không được đối chiếu giá trị từng dòng; không kiểm link ngoài | – |

Bao phủ đặc tả ở mức **hạng mục**, không phải từng câu: tỷ lệ diện tích màu, khoảng cách ±vài pt, D05 và D10 phần bố cục trang không được chấm riêng. Ở §II.1–II.4, nhiều dòng PASS gộp.

## IV.2 Điểm làm tốt cần bảo vệ

1. `\PGRow` đơn giữ đúng cột trên trang chẵn/lẻ và không mất chữ ở mọi vị trí đã quét.
2. Các khối đứng riêng (hộp, ví dụ, bảng nhiều hàng, sidebar, Strategy 2 cột) không mất chữ thường và không tràn đáy ở mọi vị trí đã quét.
3. Đầu mục, tiểu mục, tiêu đề ví dụ, nhóm bài tập, tiêu đề đáp án không mồ côi.
4. Mở chương chịu được mục tiêu dài, tiêu đề 5 dòng, intro nhiều trang.
5. BUG-64 được sửa đúng và có ca chặn thật.
6. Fixture cũ không bị sửa để lấy màu xanh.
7. Chính sách pdfLaTeX đúng "một lỗi" ở cả bốn gói.
8. Vectơ sạch, phông nhúng; cỡ chữ hiệu dụng khớp token.

## IV.3 Mâu thuẫn nguồn chuẩn

Năm mâu thuẫn ở `reviews_04` §IV.3 nay đều đã có ADR (009, 010, 016, 017, 021). Còn lại: D12:104 liệt kê các góc cho hình 1.34–1.38 mà không nói góc nào thuộc hình nào; D12:118 bắt buộc địa chỉ web Pearson, xung đột với R-01.

## IV.4 Soát tính đúng vật lý

Phạm vi: showcase, demo, 16 hình. Chương mẫu là chữ giữ chỗ, không có nội dung vật lý để chấm.

| Nội dung | Kết quả |
|---|---|
| 90 km/h = 25 m/s và chuỗi triệt tiêu đơn vị (showcase) | đúng |
| 3.00 km đông + 4.00 km bắc: 5.00 km, 53.1° từ đông về bắc | đúng |
| 4.24/1.35 = 3.14; 424/135 = 3.14; 27.153 + 138.2 = 165.4 | đúng |
| TYU 1.1 → (i); TYU 1.4 với A=3, B=4 → (i), (ii), (iii) | đúng |
| `A·B = AB cos φ`, `\|A×B\| = AB sin φ`, `R_x = A_x + B_x` | đúng |
| Toạ độ 1.12, 1.13, 1.14, S1 | đúng |
| Hình 1.8 | **sai** (BUG-72) |
| Hình S2; cung S4 | **thiếu / sai** (BUG-73, 77) |
| Mẫu `\cancelunit` trong demo | **sai** (BUG-78) |
| Hình 1.2(a): "lực cản và gió" vẽ nằm ngang, trong khi hướng chuyển động chếch lên | không cấp mã: hợp lực của cản **và gió** có thể theo hướng bất kỳ, nhưng người học dễ tưởng lực cản không ngược vận tốc; cần người biên tập chuyên môn quyết |
| Số liệu 1.34–1.38 | minh hoạ; chưa có đề bài gốc để đối chiếu |

Bài tập 1.1–1.20 trong showcase được đọc lướt, **không giải và không kiểm đáp số**.

## IV.5 R-01 — Rủi ro pháp lý (không tính vào điểm và số lỗi)

Đây là nhận định kỹ thuật, **không phải tư vấn pháp lý**. Tôi không biết chủ dự án có giấy phép hay quan hệ nào với Pearson.

| Dấu hiệu | Bằng chứng |
|---|---|
| Mặc định in `Copyright © 2026 Pearson Education. All rights reserved.` trên **mọi trang**, cả hai kiểu trang; năm viết cứng; không có tuỳ chọn gói để tắt (phải `\renewcommand{\PTCopyrightLine}`) | `T`, `\PTCopyrightLine` |
| Mặc định chỉ người đọc tới `www.pearson.com.au/masteringphysics` | `PG:303`, `\PTProblemsLead` |
| Huy hiệu `(MP)` (MasteringPhysics) viết cứng, **không có macro để đổi** | `C:411`. Showcase đã thay hai dòng trên nhưng **vẫn in `(MP)`** |
| PDF demo đã commit mang tên "Pearson" và địa chỉ trên (18 lần đếm chuỗi) | `demos/*.pdf` |
| Tên gói `pearson_physics_*`, bố cục, bảng màu, số hình và tiêu đề hình dựng theo bản giải mã từ PDF của *University Physics* (Pearson Australia) | phần đầu `design/*` |

**Rủi ro nếu người phát hành không phải chủ quyền:** (a) tài liệu của người dùng tự khẳng định bản quyền thuộc bên thứ ba; (b) dùng tên và nhãn hiệu gợi quan hệ bảo trợ không có thật; (c) dẫn người học tới dịch vụ của bên khác (tôi không truy cập để kiểm địa chỉ còn hoạt động); (d) bố cục và hình vẽ phái sinh từ sách có bản quyền. Người dùng **quên** ghi đè là đủ để (a) xảy ra, vì không có cảnh báo nào.

**Kiến nghị phán quyết:** không phân phối PDF hoặc bộ gói ra ngoài khi chủ dự án chưa xác nhận quyền, bất kể QG-8. Việc mặc định này theo đúng đặc tả D12 không làm giảm rủi ro.

---

# SELF-AUDIT

- [x] **Không có kế hoạch sửa hay mã vá.** "Đạt khi" chỉ mô tả trạng thái đích. Mã trong Phụ lục A chỉ để tái hiện.
- [x] **Không sửa dự án.** Tệp mới duy nhất là hồ sơ này.
- [x] **Mỗi mã có bằng chứng tái hiện:** ca tối thiểu (65–71, 74–76), hoặc tệp và dòng kèm hình dựng bằng `tests/edge/e45_figures.tex` (72, 73, 77, 79), dòng nguồn (78), phép đo màu hoặc mã (80–82), thử đột biến (83).
- [~] **Mức nghiêm trọng là phán đoán.** Chỗ dễ tranh luận: BUG-66 (P0 dù cách dùng lồng), BUG-67 (có thể là P0), BUG-71 (P1 dù là mất chữ), BUG-72 và 73 (P1 nội dung, theo tiền lệ BUG-54).
- [~] **Điểm** cũng là phán đoán có trừ lỗi.
- [~] **Nhiều dòng PASS dựa trên ca có sẵn** (ký hiệu [T]). Với các dòng đó, hồ sơ chưa độc lập.
- [!] **Chưa phủ hết:** §IV.1. Không thể suy ra "ngoài 19 mã này không còn lỗi". BUG-65 và 66 cho thấy vẫn có lớp lỗi mất nội dung chưa từng được thử.
- [!] **Một số lượt chạy của chính tôi sai lúc đầu** và đã làm lại: một bộ dò mồ côi dùng sai mẫu mốc; một đột biến gỡ BUG-64 không khớp chuỗi nên ban đầu cho xanh giả. Kết quả trong hồ sơ là của lần chạy đã sửa.

---

# PHỤ LỤC A — CA TÁI HIỆN TỐI THIỂU

Khung chung: `\documentclass{article}\usepackage{pearson_physics_pages}\begin{document} … \end{document}`; biên dịch 2–3 lần bằng `xelatex` hoặc `lualatex` trong **thư mục tạm**, `TEXINPUTS=.;<dự án>/src//;`.

**A-1 (BUG-65)** — tìm `GHICHU` trong PDF: không có.
```latex
\WorkedExample{}{Roi}{Tha vat.\footnote{GHICHU vi du.}}{a}{b}{c}
\StrategyBox[2]{}{T}{a\footnote{GHICHU hop.}}{b}{c}{d}
\PGThreeCol{A\footnote{GHICHU ba cot.}}{B}{C}
```

**A-2 (BUG-66)** — thay `…` bằng 60 đoạn `MKnnn ... một–hai dòng\par`; đếm mốc trong vùng chữ.
```latex
\CautionBox{T}{\PGRow{…}{side}}
\PGRow{\PGRow{…}{in}}{out}
```

**A-3 (BUG-67)** — xem trang 2.
```latex
x\newpage
\SectionHead{1.1}{Heading}
\CautionBox{T}{Body}
\PGRow{Main text here.}{margin}
```

**A-4 (BUG-68)**
```latex
\PGRow{FIRSTPARA words words words words words words words words words words words words.\par
       NEXTPARA words words words words words words words words words words words words.}{side}
```

**A-5 (BUG-69, 70)** — lặp, mỗi lần một `\clearpage`, `H` = 360, 364, …, 620.
```latex
\noindent FILL \rule{1pt}{H pt}\par
\ProblemsTitle{PROBLEMS}
\begin{ProblemsGrid}
  % 12 lần:
  \ProblemItem{}{Problem text that is long enough to need three lines in a narrow column of the grid.}
\end{ProblemsGrid}
\par TAILWORD after the block.\clearpage
```
Biến thể tràn đáy: thêm `[\ProblemSectionSpan{Exercises}]` sau `\begin{ProblemsGrid}`. Mồ côi bắt đầu từ `H` = 540. Tràn đáy xuất hiện ở đúng một giá trị `H` cho mỗi biến thể (ở bản quét này, trang 17, 21, 35 hoặc 16 tuỳ biến thể).

**A-6 (BUG-71)**
```latex
\WorkedExample{}{N}{p}{a}{b}{c}
[SWALLOWED interval 0 to 1] is the range used below.
```

**A-7 (BUG-74)** — đệm `H` = 480…620 bước 6, trong cả dòng chảy thường và `\PGRow`; mồ côi ví dụ ở `H` = 588 (thường) và 600–612 (trong hàng, bảng có tiêu đề), 618 (trong hàng, không tiêu đề).
```latex
\noindent FILL \rule{1pt}{H pt}\par
\begin{AcademicZebraTable}[Name]{HEADER}{B}
  % 10 lần \ZebraRow{k}{some data}
\end{AcademicZebraTable}
```

**BUG-83 (H01)** — dòng chữ dưới bản quyền mà `chk_visible` không báo:
```latex
Top text.\par\vspace*{\fill}\vbox to0pt{\vskip33pt\hbox{LOSTBELOWFOOT text}\vss}
```

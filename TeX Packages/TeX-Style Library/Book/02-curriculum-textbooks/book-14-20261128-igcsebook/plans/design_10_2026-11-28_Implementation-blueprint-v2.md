# MASTER IMPLEMENTATION BLUEPRINT & EXECUTION PLAN (v2)

- **Ngày lập:** 2026-11-28. **Đặc tả đầu vào:** `design/design_19_2026-11-28_SCL-v12-checkpoint.md` (sau đây gọi là **CHECKPOINT**, nguồn giá trị duy nhất). `design_01`–`05`, `design_08`, `design_11`, `design_13` và `design_15` là nhật ký bằng chứng; v11 (`design_18`), v10 (`design_17`), v9 (`design_16`), v8 (`design_14`), v7 (`design_12`) và v6 (`design_09`) chỉ còn là lịch sử.
- **Sửa đổi 2.1 (2026-11-28):** áp **Q1–Q4** đã duyệt từ `design_11` mục G (điểm ngắt đường lề, sau bước đo S1).
- **Sửa đổi 2.2 (2026-11-28):** áp **R1–R6** đã duyệt từ `design_13` mục F (khuôn investigation, sau bước đo S2).
- **Sửa đổi 2.3 (2026-11-28):** áp **T1–T8** đã duyệt từ `design_15` mục G (Callouts, sau bước đo S3); **chốt ADR-28**.
- **Sửa đổi 2.4 (2026-11-28):** theo yêu cầu của bạn, ghi **hiện trạng mã sau M5**: các sai lệch và mục còn treo từ **M3-A đến M5** (**Phần VI**); sửa các dòng trong Phần I–III không còn đúng với mã; đóng **WL-31**. Lượt này không sửa mã.
- **Sửa đổi 2.5 (2026-11-28):** theo yêu cầu của bạn, ghi **sai lệch và phát hiện của M6** (Mục lục, Index; **DV-24 → DV-36**) và sửa các dòng không còn đúng với mã. Không đóng thêm Watchlist nào. Lượt này không sửa mã.
- **Sửa đổi 2.6 (2026-11-28):** ghi việc bạn **chấp nhận ba nhóm ngoại lệ dung sai** của M7 (Phần V, mã M7-EX). Sai lệch khác của M7 được ghi ở bản 2.7.
- **Sửa đổi 2.7 (2026-11-28):** theo yêu cầu của bạn, ghi **sai lệch và phát hiện của M7** (**DV-37 → DV-42**) và sửa các dòng không còn đúng với mã. Không đóng thêm Watchlist nào. Lượt này không sửa mã.
- **Sửa đổi 2.8 (2026-11-28):** theo yêu cầu của bạn, ghi lần sửa **FIX-01** (hai lỗi của gói, sửa sau M7; **DV-43 → DV-45**) và sửa các dòng không còn đúng với mã. Lượt ghi này không sửa mã. **CHECKPOINT không đổi** (vẫn v12).
- **Thay thế** blueprint v1 (`design_07`, giữ làm lịch sử). v2 áp M0 và các đề xuất **P1–P8 đã duyệt ngày 2026-11-28**. CF-32 giữ nguyên quyết định cũ (đường lề trang lẻ x = 482.00).
- **Phạm vi lượt này:** chỉ lập kế hoạch. **Không có mã triển khai.**
- **Bố cục:** Phần I → V theo đề bài (đề bài ghi "6 phần" nhưng liệt kê 5). **Phần VI** thêm ở bản 2.4 để ghi sai lệch khi thi công; bổ sung ở 2.5, 2.7 và 2.8.

## 0. Ngữ cảnh đã chốt và đã kiểm trên máy

| Hạng mục | Kết quả |
|---|---|
| Sản phẩm | Class `igcsebook.cls` + các `.sty` tách lớp |
| Phân phối TeX | TeX Live 2025; LuaHBTeX 1.22.0; XeTeX có sẵn |
| Gói | `geometry`, `fontspec`, `xcolor`, `tikz`, `tcolorbox` 6.8.0, `tasks`, `multicol`, `unicode-math`, `mathtools`, `enumitem`, `hyperref`, `l3build`: đều có |
| Nhân LaTeX | Có `\LastMark` (tham số `O{page} m`) và lớp mark `2e-right-nonempty` |
| Công cụ | `pdfinfo`, `pdffonts`, `pdftoppm`, PyMuPDF, Pillow, NumPy, fontTools: có |
| **Font bản mẫu** | **Không tìm thấy** DIN, Officina Sans, Times Ten, Courier Std, Mathematical Pi, Frutiger trong `fc-list` và thư mục font Windows |
| Font có thể thay | TeX Gyre Termes, TeX Gyre Cursor, Fira Sans, STIX Two Math, TeX Gyre Termes Math; Windows có Bahnschrift. Barlow, D-DIN không có |
| Quyết định đã duyệt | Chuẩn hoá lỗi gốc (GR-12); làm đối xứng CF-18, 26, 27, 30; `1A–5A`; `P1–P8` |
| M0 (đã chạy) | PDF cả cuốn đo được; WL đóng 30/38; còn mở WL-01, 02, 31, 34–38 |
| S1 (đã chạy) | Đóng WL-38 (`design_11`); WL còn mở: 01, 02, 31, 34–37 |
| S2 (đã chạy) | Đóng WL-36 (`design_13`); WL còn mở: 01, 02, 31, 34, 35, 37 |
| S3 (đã chạy) | Đóng WL-37 (`design_15`); WL còn mở: 01, 02, 31, 34, 35 |
| Thi công | M1 → M7 đã xong. Definition of Done đạt nhờ chấp nhận ngoại lệ (M7-EX); 6 ID vẫn "không đạt" (`latex/tests/QA-report.md`). WL còn mở: **01, 02, 34, 35**. Sai lệch: Phần VI |
| Nguyên mẫu cơ chế đường lề | LuaLaTeX: thuộc tính node trên dòng chữ còn nguyên sau ngắt trang, đọc được ở `pre_shipout_filter` trong một lượt. **Chỉ thử đoạn văn thường**; chưa thử `tcolorbox`, chưa lấy toạ độ |

### 0.1 Đo độ khớp bề rộng của font thay thế

Đo bằng LuaLaTeX, HarfBuzz, trên chuỗi hiệu chuẩn của CHECKPOINT. **Tỷ lệ = bề rộng font thay ÷ bề rộng mẫu.** Bahnschrift được tách thành 4 instance tĩnh (wght 300/400/500/700) trong thư mục tạm để đo.

| Vai trò gốc | Ứng viên | Tỷ lệ đo được | Nhận định |
|---|---|---|---|
| DIN (8 chuỗi) | Bahnschrift | 0.974 – 1.020 | Lệch ≤ 2.6% |
| DIN (8 chuỗi) | Fira Sans | 0.945 – 1.022 | Lệch ≤ 2.4%, trừ Heavy thay Black: −5.5% |
| Officina Book (2) | Fira Sans Book | 1.088 – 1.094 | Ổn định; hệ số bù ≈ **0.916** |
| Times Ten (3) | TeX Gyre Termes | 0.925 – 0.929 | Rất ổn định; hệ số bù ngang ≈ **1.078** |
| Courier Std (1) | TeX Gyre Cursor | 1.001 | Gần trùng |

- **Giới hạn:** chỉ đo **bề rộng**, không đo hình dáng, x-height hay độ đậm. Chưa đo Officina Bold, Courier Bold, font toán.
- **Hệ quả:** có hệ số bù theo vai trò thì điểm ngắt dòng *có thể* gần mẫu; điều đó **chưa được kiểm trên đoạn văn**.

### 0.2 Kết quả rà soát đặc tả

| Mã | Phát hiện | Xử lý |
|---|---|---|
| AU-01 | CF-17 đã duyệt nhưng CMP-07, CMP-07R vẫn ghi y đo cũ | **Đã sửa trong CHECKPOINT** (44.3 / 52.3) |
| AU-02 | GR-14 không đặt tên pagestyle cho trang tiếp TOC; chưa có biến thể trang lẻ | ADR-12 |
| AU-03 | CHECKPOINT chưa có `textheight` | ADR-07 |
| AU-04 | CMP-24 chỉ có toạ độ trang chẵn | ADR-20 |
| AU-05 | Trang mở chương lẻ (Chapter 2 ở trang 13) chưa có hình học | ADR-13 |
| AU-06 | SHD-04 chưa có hình học | ADR-11 |
| AU-07 | Chế độ Multiply chỉ được kiểm cho SHD-01, 02 | ADR-11 |
| AU-08 | M0 bác bỏ ADR-22 và phần mặc định của ADR-14, 15, 20 | ADR-14, 15, 20, 22 đã viết lại |

---

# PHẦN I: KIỂM TOÁN ĐẶC TẢ & TRUY VẾT

## I.1 Ma trận truy vết

Ma trận đầy đủ nằm ở **Phụ lục A** cuối tài liệu. Nó được sinh và kiểm độ phủ bằng script đối chiếu với 8 file đặc tả (`design_01`–`06`, `08`, `09`).

**Quy ước trạng thái trong ma trận:** `[EXACT]`, `[ESTIMATED]`, `[HYPOTHESIS]`, `[QĐ]` (giá trị bạn đã duyệt, không phải số đo), `[OPEN]` / `[RESOLVED]` cho Watchlist. Ô có nhiều nhãn nghĩa là từng phần của mục đó có độ tin cậy khác nhau.

## I.2 Hồ sơ quyết định kiến trúc (ADR)

### A. Quyết định đã duyệt

Năm mục dưới đây ban đầu mang nhãn `[CẦN DUYỆT TRƯỚC KHI CODE]`. Phương án "Mặc định" của mỗi mục nay **có hiệu lực**.

#### ADR-01: Bộ font `[ĐÃ DUYỆT 2026-11-28: phương án 1A]`
- **Vấn đề:** không có font gốc trên máy (WL-01). Ảnh hưởng mọi trang, điểm ngắt dòng và ngắt trang.
- **Mặc định:** kiến trúc hai profile, chọn bằng `fontprofile=`.
  - `substitute` (làm trước): DIN → **Fira Sans** (DIN Black → Fira Heavy, bù ngang ≈ 1.058); Officina → Fira Sans, `Scale≈0.916`; Times Ten → Termes, `FakeStretch≈1.078`; Courier → Cursor; toán → TeX Gyre Termes Math, tập số nét rỗng từ STIX Two Math.
  - `licensed`: nạp file font do bạn cung cấp; chỉ khai báo tên file, không đổi module khác.
- **Phương án khác cho DIN:** Bahnschrift. Nó thuộc dòng chữ DIN nên có thể gần mẫu về hình hơn (**chưa so bằng mắt**). Đổi lại chỉ có trên Windows, là variable font phải tách instance; quyền tạo instance cần bạn tự kiểm.
- **Không làm:** trích font subset từ PDF mẫu.
- **Tác động:** profile `substitute` không đạt khớp hình chữ 100%.

#### ADR-02: Dùng PDF cả cuốn để đo bổ sung `[ĐÃ DUYỆT 2026-11-28: phương án 2A]`
> **M0 đã chạy.** Phần "Vấn đề" bên dưới là bối cảnh lúc duyệt; kết quả nằm ở `design_08`. Các bước đo tiếp theo: S1–S3 (III.0).
- **Vấn đề:** WL-22, WL-24 (mở chương lẻ, số 2 chữ số) chặn M3; WL-10, 11, 15, 32 ảnh hưởng M3, M4. Trong `raw/` có file PDF ≈39MB, tên cho thấy là cả cuốn sách; **chưa mở**, chưa biết có đo chính xác được không.
- **Mặc định:** cho phép đọc file này **chỉ để đo**, thành một bước "M0: Bổ sung đặc tả" trước M1: kiểm tra chất lượng file, đóng WL khả thi, phát hành CHECKPOINT v6.
- **Nếu từ chối:** các layout thiếu bằng chứng vẫn tham số hoá, và class phát cảnh báo `unverified layout`.

#### ADR-03: Engine `[ĐÃ DUYỆT 2026-11-28: phương án 3A]`
- **Vấn đề:** hỗ trợ cả XeLaTeX buộc nhân đôi đường mã cho `\vadjust`, thuộc tính trang (TrimBox, page group), tracking, co giãn font và script Lua.
- **Mặc định:** **chỉ LuaLaTeX**. XeLaTeX gặp lỗi rõ ràng ngay khi nạp class.

#### ADR-04: Mục tiêu sản phẩm `[ĐÃ DUYỆT 2026-11-28: phương án 4A]`
- **Vấn đề:** bản mẫu được chỉnh tay theo trang (HR-17). Một class tự dàn trang không thể vừa tự động vừa trùng điểm ngắt từng trang.
- **Mặc định:** **class soạn sách tự động**. Việc tái tạo trang mẫu chỉ nằm trong file test, dùng `\columnbreak`, `\enlargethispage`, `\tighten`. Không đưa chỉnh tay theo trang vào class.

#### ADR-05: Thành phần chưa quan sát `[ĐÃ DUYỆT 2026-11-28: phương án 5A]`
- **Vấn đề:** trang investigation/ICT (WL-15), đồ thị có trục (WL-11), công thức nhiều dòng và đánh số (WL-10), trang i, ii, v.
- **Mặc định:** **không tự thiết kế**. Chỉ giữ hành vi chuẩn của `amsmath` với font đã chọn. Không có option `solutions` vì mẫu không có lời giải. Bổ sung sau khi có mẫu (có thể nhờ ADR-02).
- **Cập nhật sau M0:** investigation, Callouts, đẳng thức căn `=`, đồ thị nay đã có mẫu; phạm vi mới do **ADR-27** quy định.

### B. Khoá tự động (đều đảo ngược được qua token hoặc key)

| ADR | Vấn đề | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-06 | Gói gợi ý trong đề bài | **Không nạp** `titlesec` (cần khoảng cách đúng theo baseline), `fancyhdr` (đồ trang trí neo tuyệt đối qua hook shipout), `amsthm` (không có định lý), `booktabs` (bảng viền chấm), `cleveref` (M0: tham chiếu chéo trong sách chỉ là chữ thường như "in Chapter 7"), `microtype` (protrusion đổi điểm ngắt dòng), `amssymb` (đụng `unicode-math`) | `[AUTO-LOCKED]` |
| ADR-07 | Khung dọc (CF-13) | `top=74`, `topskip=7.15`, `textheight=571.15` = 7.15 + 47 × 12. Baseline đầu 81.15 đúng số đo; baseline cuối 645.15. Trên 523 trang thân, **91.6%** không vượt 645.2; 44 trang vượt, sâu nhất 661.04. Số học chưa dựng thử. `\raggedbottom`; tiêu đề đầu trang hiệu chỉnh về 87.01; tràn có chủ ý bằng `\enlargethispage` | `[AUTO-LOCKED]`, bổ sung P6 |
| ADR-08 | In và màn hình | `mode=screen`: giấy = trim 535.75 × 697.32. `mode=print`: giấy 582.756 × 744.331, lệch **23.50** mỗi cạnh (đúng MediaBox mẫu), TrimBox = trim, BleedBox = trim + 8.50, dấu cắt theo GEO-01. Không dựng slug | `[AUTO-LOCKED]` |
| ADR-09 | Màu (WL-02, CF-01) | Token RGB theo vector. Key `pagegroup=none\|cmyk`, mặc định `none`. Có chỗ khai báo CMYK, để trống. Không tự quy đổi | `[AUTO-LOCKED]` |
| ADR-10 | Đường chấm (GR-10) | Một primitive TikZ duy nhất, tính bằng `\fpeval`; bảng gọi theo **từng cạnh ô**; cạnh dùng chung chỉ vẽ một lần | `[AUTO-LOCKED]` |
| ADR-11 | Bóng (AU-06, 07, WL-31) | Thử 1: fading PGF + blend multiply. Nghiệm thu: độ rộng 10–90% lệch ≤ 1bp. Nếu trượt: script sinh mặt nạ PNG từ token (không trích từ PDF mẫu). SHD-04 đo từ file P4 ở M4 (**đã đo ở M4-B**, DV-11). Mọi bóng dùng Multiply (ES) | `[AUTO-LOCKED]` |
| ADR-12 | Pagestyle | Sáu style: `igmempty`, `igmtopic`, `igmchapopen`, `igmmain`, `igmindex`, `igmtoc`. `igmtoc` trang lẻ: "CONTENTS" căn phải L+420, TYP-RUNHEAD `[HYPOTHESIS]`. **Trang trắng chèn thêm dùng `igmempty` và không in chữ** (P8) | `[ĐÃ DUYỆT]` |
| ADR-13 | Mở chương (P2) | Dùng số đo CMP-16, 17: khối **không lật gương**, mép phải L+78.3; cạnh trái bleed ngoài (chẵn) hoặc trim gáy (lẻ); số căn giữa L+34.0; tiêu đề L+102; 2 dòng bước 29.0, mọc lên, dòng cuối 85.88. Tiêu đề 3 dòng không có mẫu: tiếp tục mọc lên và phát cảnh báo | `[ĐÃ DUYỆT]` |
| ADR-14 | Panel Topic (P4) | `width`, `height`, `rule-right` là key. Mặc định width = dòng dài nhất + 11.76 + 35, **kẹp trong [294, 391]**; height = baseline cuối − 76.5 + 18.6; rule-right = 10. Tên 2 dòng: leading 38.02, đường chấm 2 = dòng cuối + 27. Công thức mặc định là đề xuất; chín giá trị đo được nằm ở CMP-10 | `[ĐÃ DUYỆT]` |
| ADR-15 | Syllabus, thẻ lịch sử (P5) | Syllabus chia mảnh bằng tay (`open=none\|top\|bottom`), vát 12 × 12. **Vị trí dọc của thẻ là key** (`bottom` hoặc `top`), mặc định `bottom=645` (ES); bao ảnh bằng `\parshape` với số dòng hẹp là key; COL-06 cố định | `[ĐÃ DUYỆT]` |
| ADR-16 | Quy tắc ngắt khối (CF-19, 22, 23; GR-16) | "(cont)" chỉ khi phần tiếp nằm ở trang chẵn (**quyết định bằng Lua lúc đẩy trang, một lượt; không dùng `.aux`**, DV-08), có key ép bật/tắt; `[HYPOTHESIS]`. Worked example không lặp tiêu đề; đệm đầu 26.5 khi mở bằng ví dụ con, 21.0 khi mở bằng đoạn văn; giữ thanh nhô 3 | `[AUTO-LOCKED]` |
| ADR-17 | Toán (CF-12, 14, WL-34) | `\bookfrac` theo MATH-06, trục 2.5, màu COL-01. Vạch 0.22 là key `thin`. Phần leading thêm tính từ chiều cao hộp toán, kẹp [0, 3], có lệnh chỉnh tay (`\IgmLineLead`; cơ chế: DV-02). Căn dùng glyph font toán với độ dày vạch chỉnh về ≈0.4 (ES), không vẽ lại path | `[AUTO-LOCKED]` |
| ADR-18 | Head trang lẻ (WL-33) | `\LastMark{2e-right}`; trang không có tiêu đề mục kế thừa mark trước. **Investigation (R4):** khi mở phần, mark mục = tên phần, nên trang lẻ chưa có mục hiện tên phần; tiêu đề bước không đặt mark | `[AUTO-LOCKED]` |
| ADR-19 | Index (MIC-16, 18, 19; WL-35) | Script Lua đọc `.idx`, tự sắp xếp và rút gọn trang, sinh `.ind`; cho ghi đè khoá sắp xếp. Thêm khi dựng: chữ trong ngoặc đơn không tính khi sắp (DV-30). Danh sách từ chức năng bị bỏ qua là token. Không dùng cấu hình `makeindex` mặc định | `[AUTO-LOCKED]` |
| ADR-20 | Student assessment (P3) | **Số reset theo chương** (mẫu 1–4), có key ghi đè. Hình học tính theo L trên cả hai parity; bắt đầu được giữa trang; ngắt trang với cạnh hở | `[ĐÃ DUYỆT]`, `[EXACT]` |
| ADR-21 | Màu hộp theo Topic (WL-20, 30) | Hộp bài tập và Syllabus dùng màu chức năng cố định | `[AUTO-LOCKED]` |
| ADR-22 | **Đường lề phân loại nội dung** (P1) | Viết lại, xem khối ADR-22 bên dưới bảng | `[ĐÃ DUYỆT]` |
| ADR-23 | Tài sản và quyền | Không trích ảnh, chân dung, tranh nhiệt kế, font từ PDF mẫu. Test dùng khung giữ chỗ đúng kích thước. Quyền dùng thiết kế và nội dung của sách thương mại khi **phát hành** là việc bạn cần tự xác nhận | `[AUTO-LOCKED]` |
| ADR-24 | Tiêu đề dài | TOC: cả cuốn không có mục 2 dòng; nếu có thì dòng 2 thụt treo tại X-CT, số trang ở dòng cuối (đề xuất). Panel: thụt 54. Tiêu đề chương: 2 dòng theo CMP-17 (đã đo); 3 dòng không có mẫu, phát cảnh báo | `[AUTO-LOCKED]`, cập nhật theo M0 |
| ADR-25 | Hình học còn ES | Khoá theo giá trị CHECKPOINT: GEO-05 (vị trí thẻ theo ADR-15), GEO-08, GEO-09 (132 / 12), CMP-12 (200 / 12), độ lệch SHD-01–03, vị trí dừng CMP-19 | `[AUTO-LOCKED]` |
| ADR-26 | Đầu sách (M0 đã quan sát) | Đánh số La Mã; tiêu đề đầu sách dùng khuôn CMP-01 thứ ba (TYP-CH tại L+108). Trang tên sách, bản quyền, sơ đồ hướng dẫn mang nội dung và nhận diện riêng: **không dựng** | `[AUTO-LOCKED]`, cập nhật theo M0 |

#### ADR-22 (viết lại): đường lề phân loại nội dung
- **Nghĩa:** COL-07 xanh = Core và Extended; COL-18 tím = chỉ Extended. Mặc định là `core`.
- **API:** môi trường `extended` và `core` (lồng được); key `coverage=core|extended` cho cả chương. Option `marginrule=false` chỉ để gỡ lỗi.
- **Cơ chế đề xuất:** LuaTeX attribute `igm@coverage` gán lên node trong phạm vi môi trường. Ở `pre_shipout_filter`, duyệt hộp trang, gom các dòng liên tiếp cùng giá trị thành đoạn dọc, rồi vẽ từng đoạn. Không cần `.aux`.
- **Mức chắc chắn:** nguyên mẫu tối thiểu cho thấy attribute sống qua ngắt trang. **Chưa chứng minh** với `tcolorbox breakable`, `tasks`, bảng, đồ vật đặt tuyệt đối, và việc lấy toạ độ dọc. Bước đầu tiên của M2-B là thử đủ các trường hợp đó, **bắt buộc gồm ca đổi coverage giữa hai câu bên trong hộp assessment** (Q3; mẫu có 12/64 chỗ đổi màu như vậy).
- **Dự phòng:** nếu thử không đạt, đánh dấu vị trí ở đầu và cuối môi trường, ghi qua `.aux` (cần ≥ 2 lượt).
- **Hình học trang:** đoạn đầu trang bắt đầu ở tâm 76.0 (mở chương: 129.91); đoạn cuối trang kéo tới 643.0; trang cuối chương dừng theo quy tắc đáy khối bên dưới. Hai đoạn kề cùng màu thì gộp. Mỗi đoạn tính chấm riêng theo GR-10.
- **Điểm ngắt (Q1, đã duyệt; đo ở S1):** **không có token khe**. Tâm cuối đoạn trước = đáy mực của khối trước − 2. Tâm đầu đoạn sau = đỉnh mực của khối sau + 2. Khe là hệ quả của khoảng cách giữa hai khối (mẫu: 2.67 → 35.5).
- **Phạm vi tắt (R3, đã duyệt):** **cả phần investigation** không có đường lề (26/26 trang mẫu), không chỉ trang mở.
- **Đáy và đỉnh mực (Q2, đã duyệt):** gom theo **khối hộp**, không chỉ theo dòng chữ. Hộp, thanh, hình, bảng: đáy và đỉnh **ngoài** (hộp ngắt trang: của từng mảnh). Dòng chữ: đáy là **baseline** (không dùng chiều sâu của hộp dòng); đỉnh là baseline − chiều cao chữ hoa của vai trò chữ.
- **Token:** chỉ độ lùi 2 và chiều cao chữ hoa theo vai trò. Dự kiến đọc chiều cao chữ hoa từ font đang nạp `[H, chưa thử]`; mốc đối chiếu từ mẫu ≈ 11.5 (DIN 16), ≈ 6.5 (chữ 9.5).
- **Toạ độ ngang:** chẵn 53.75, lẻ 482.00 (QĐ CF-18, giữ sau CF-32), đặt thành token.

#### ADR-27: phạm vi mở rộng sau M0 (P7)
- **Thêm:** Callouts (CMP-36) vào **M4-C**; investigation (CMP-37) vào **M3-C**; đẳng thức căn `=` (MATH-13) dùng `aligned` chuẩn trong **M3-A**.
- **Không thêm:** công cụ vẽ đồ thị. Đồ thị là file hình (CMP-28).
- **Điều kiện:** đo S2 (WL-36) trước M3-C: **đã xong** (`design_13`); đo S3 (WL-37) trước M4-C: **đã xong** (`design_15`). Không viết mã dựa trên ước đoán.
- **Chữ "TOPIC" dọc:** bản mẫu là path. Kế hoạch dàn chữ bằng font vai trò DIN đậm, xoay 90°, co vừa khung đo được (đề xuất, chưa dựng thử). **Vị trí (R6, đã duyệt):** cùng một chỗ so với L trên cả hai parity: x L−6.89 → L+5.42, y 42.94 → 86.47.

#### ADR-28: font cho Callouts `[ĐÃ DUYỆT]` (T8)
- ZemkeHand ITC là font thương mại và **không có trên máy này** (S3).
- **Profile `substitute`: Comic Neue Regular, cỡ 11.7bp (12 × 0.975), leading 13.** SIL OFL, có trong TeX Live. Đo trên 24 dòng của sách: bề rộng lệch trung bình 3.5%, lớn nhất 12.2%; chữ hoa 7.90 so với 8.18 của mẫu (ES, 6 ký tự).
- **Giới hạn đã biết:** chỉ có 10/59 ký tự tiếng Việt thử. Lời tiếng Việt sẽ thiếu chữ.
- **Profile `licensed`:** nạp file của bạn.

### C. Đối chiếu Watchlist với ADR (4 mục còn mở; WL-38 đóng ở S1, WL-36 ở S2, WL-37 ở S3, WL-31 ở M4-B)

| WL | 01 | 02 | 31 | 34 | 35 | 36 | 37 | 38 |
|---|---|---|---|---|---|---|---|---|
| ADR | 01 | 09 | 11 | 17 | 19 | 27 | 27, 28 | 22 |
| Đóng ở | bạn xác nhận | nhà in | **đã đóng (M4-B)** | còn mở (DV-03) | còn mở (DV-30) | **đã đóng (S2)** | **đã đóng (S3)** | **đã đóng (S1)** |


---

# PHẦN II: KIẾN TRÚC, CÂY THƯ MỤC & PHỤ THUỘC

## II.1 Cây thư mục và trách nhiệm đơn nhất

```text
latex/
├─ igcsebook.cls              option, kiểm engine, nạp module theo thứ tự (không chứa số đo)
├─ igm-tokens.sty             SSOT: mọi số đo, màu, nhịp, GRD-01, chuỗi cố định
├─ igm-fonts.sty              vai trò chữ TYP-* (chỉ tham chiếu token)
├─ igm-fontprofile-substitute.def   ánh xạ họ font và hệ số bù
├─ igm-fontprofile-licensed.def     ánh xạ file font có giấy phép
├─ igm-draw.sty               primitive: đường chấm, đa giác vát, bóng, gradient
├─ igm-layout.sty             khổ, lề, topskip, print/screen, TrimBox, dấu cắt
├─ igm-furniture.sty          6 pagestyle, head, tab, trang trí Index
├─ igm-coverage.sty           đường lề Core/Extended: môi trường, gán attribute, vẽ đoạn
├─ igm-coverage.lua           duyệt hộp trang, gom đoạn
├─ igm-text.sty               nhịp thân, bullet, keyterm, dòng dẫn, vi chi tiết chữ
├─ igm-lines.lua              thêm leading cho dòng có toán cao (DV-02)
├─ igm-math.sty               phân số, chấm tuần hoàn, tập số, căn, hàng đẳng thức
├─ igm-chapter.sty            bộ đếm, mở chương, tiêu đề mục, marks, ghi .toc
├─ igm-exercise.sty           Exercise, câu, lưới ý, (cont)
├─ igm-exercise.lua           "(cont)" lúc đẩy trang (DV-08)
├─ igm-tables.sty             bảng viền chấm
├─ igm-boxes.sty              Worked example, Student assessment
├─ igm-icons.sty              đĩa, bóng đĩa, mũi tên (tách từ boxes, DV-12)
├─ igm-callout.sty            Callouts và đường dẫn
├─ igm-callout.lua            đặt lời và vẽ đường lúc đẩy trang
├─ igm-investigation.sty      phần investigation và ICT
├─ igm-opener.sty             trang đôi Topic: môi trường, đặt khối, cảnh báo tràn
├─ igm-opener-panel.sty       trạng thái chung, tên chương, panel
├─ igm-opener-text.sty        Syllabus, thẻ lịch sử
├─ igm-opener-draw.sty        vẽ hai trang, ảnh nền (4 file: DV-17)
├─ igm-figures.sty            hình lề, hình trong câu, bảng cặp màu
├─ igm-toc.sty                Mục lục: bản ghi và từng dòng
├─ igm-toc-page.sty           Mục lục: nhịp và chia trang (tách, DV-24)
├─ igm-index.sty              lệnh lập chỉ mục, dàn Index 3 cột
├─ igm-compat.sty             bookmark, gói xung đột, đổi lề trong preamble (DV-38)
├─ README.md                  Public API v1.0, option, giới hạn
├─ tools/
│  ├─ igm-index.lua           sắp xếp và rút gọn trang
│  ├─ lint_ssot.py            cấm số đo ngoài igm-tokens.sty và profile font
│  ├─ check_log.py            đọc .log, áp ngưỡng lỗi và cảnh báo
│  ├─ extract_geometry.py     xuất baseline, hình, màu từ PDF thành JSON
│  └─ visual_diff.py          căn theo trim, so JSON, xuất ảnh chồng
├─ tests/
│  ├─ test-m1-tokens.tex … test-m7-integration.tex
│  ├─ expected/*.json         giá trị kỳ vọng lấy từ CHECKPOINT
│  └─ assets/                 ảnh giữ chỗ tự tạo
└─ latexmkrc                  lualatex, bước index, thư mục output
```

## II.2 Đồ thị phụ thuộc và thứ tự nạp

```text
tokens ──► fonts ──► draw ──► layout ──► furniture ──► coverage ──► text ──► math ──► chapter
                                                                         │
          ┌──────────────┬──────────────┬──────────────┬─────────────────┤
          ▼              ▼              ▼              ▼                 ▼
       exercise ──►   tables ──►     boxes          opener, figures   toc, index
```

**Bổ sung:** `investigation` phụ thuộc `chapter`, `math`; `callout` phụ thuộc `text`, `draw`. `coverage` không phụ thuộc hộp hay bài tập: nó chỉ đọc attribute trên node.

**Quy tắc:** mũi tên chỉ một chiều. Module sau được dùng API của module trước, không có chiều ngược. `furniture` không biết `chapter`: nó chỉ đọc mark và biến công khai (`topic colour`, `chapter number`, `chapter title`) khai báo sẵn trong `tokens`. `toc` chỉ đọc định dạng `.toc` mà `chapter` ghi.

| # | Nạp | Option | Lý do vị trí |
|---|---|---|---|
| 0 | `\NeedsTeXFormat`, `\ProvidesExplClass`, `\DeclareKeys`, `\ProcessKeyOptions` | | Đọc option trước mọi thứ |
| 1 | `iftex` | | Dừng nếu không phải LuaTeX |
| 2 | `\LoadClass{book}` | `10pt, twoside, openany` | `openany` theo HR-03 |
| 3 | `xcolor` | không ép model | Token định nghĩa màu; phải trước `tikz` |
| 4 | `igm-tokens` | | SSOT sẵn sàng cho mọi bước sau |
| 5 | `amsmath` → `mathtools` | | Phải trước `unicode-math` |
| 6 | `fontspec` → `unicode-math` | `no-math` cho fontspec qua `\PassOptionsToPackage` | Tránh fontspec đè font toán |
| 7 | `graphicx` | | |
| 8 | `tikz`; thư viện `calc`, `shadings`, `fadings` | | Trước `tcolorbox` |
| 9 | `tcolorbox` | chỉ `skins, breakable` | Không nạp `most` |
| 10 | `multicol`, `enumitem`, `tasks` | | |
| 11 | `igm-fonts` → `igm-draw` → `igm-layout` (tự nạp `geometry`) → `igm-furniture` → `igm-coverage` → `igm-text` → `igm-math` → `igm-chapter` → `igm-investigation` → `igm-exercise` → `igm-tables` → `igm-boxes` → `igm-callout` → `igm-opener` → `igm-figures` → `igm-toc` → `igm-index` → `igm-compat` | | Theo DAG |
| 12 | `hyperref` | `hidelinks`; chỉ khi `links=true` | Nạp cuối; TOC và Index tự viết phải đi qua `\contentsline` |

**Chống xung đột**

| Nguy cơ | Phòng thủ |
|---|---|
| Người dùng nạp `titlesec`, `fancyhdr`, `amssymb`, `microtype`, hoặc đổi lề | `\AddToHook{package/<tên>/before}`: `amssymb` phát lỗi, ba gói kia cảnh báo. `geometry` **đã được class nạp** nên hook không chạy: thay vào đó so các độ dài lề lúc bắt đầu tài liệu (DV-38) |
| Thứ tự trong `shipout/background` | Gán nhãn hook `igm/photo`, `igm/furniture`; khai báo `\DeclareHookRule`: ảnh → trang trí |
| Dấu cắt | Đặt ở `shipout/foreground` |
| `multicols` trong `tcolorbox breakable` | Cấm trong API (CMP-12 dùng mảnh tay) |
| `\raggedright` đặt lại `\parindent`, `\leftskip` | Khai báo kiểu đoạn riêng trong `igm-text`, không gọi chồng |
| `hyperref` đổi `\contentsline`, `\addcontentsline` | Giữ chữ ký 4 tham số; test cả `links=true` và `false` |
| Màu rò qua ngắt trang | Mọi lệnh màu nằm trong nhóm; test hộp ngắt trang |

**Điểm neo:** `begindocument/before` (kiểm font profile tồn tại), `begindocument/end` (thiết lập nhịp, `\lineskiplimit`), `shipout/background`, `shipout/foreground`, callback LuaTeX `pre_shipout_filter` (đường lề, ADR-22), `enddocument/afterlastpage` (nhắc chạy lại nếu "(cont)" đổi).

## II.3 Namespace, Token Contract và Public API

| Loại | Quy ước | Ví dụ |
|---|---|---|
| Hàm nội bộ expl3 | `\__igm_<module>_<việc>:<args>` | `\__igm_draw_dotted:nnnn` |
| Biến nội bộ | `\l__igm_…`, `\g__igm_…`, `\c__igm_…` | `\c__igm_page_trim_w_dim` |
| Truy cập token (liên module) | `\IgmDim{nhóm/tên}`, `\IgmNum{…}` | `\IgmDim{grid/body-offset}` |
| Màu | `igm<VaiTrò>`; chú thích ID cạnh khai báo | `igmInk` (COL-01), `igmTopic` (động) |
| Kiểu chữ | `\IgmFont{vai-trò}` ánh xạ 1-1 với TYP-* | `\IgmFont{syl-code}` |
| Khoá | `igm/<module>/<key>` | `igm/opener/panel-width` |

**Token Contract:** (1) mọi số đo và màu nằm trong `igm-tokens.sty`; hệ số bù font nằm trong file profile; (2) mỗi token ghi ID và trạng thái trong chú thích; (3) đơn vị chỉ `bp` hoặc `mm`, không dùng `pt`; (4) ngoại lệ lint: số `0`, hệ số không đơn vị trong công thức hình học thuần.

**Class options**

| Option | Giá trị (mặc định đứng đầu) | Tác dụng |
|---|---|---|
| `mode` | `screen`, `print` | ADR-08 |
| `fontprofile` | `substitute`, `licensed` | ADR-01 |
| `pagegroup` | `none`, `cmyk` | ADR-09 |
| `links` | `false`, `true` | Nạp `hyperref` |
| `marginrule` | `true`, `false` | Chỉ để gỡ lỗi (ADR-22) |
| `showframe` | `false`, `true` | Vẽ khung, cột, baseline |
| `draft` | chuẩn | Thay ảnh bằng khung, bỏ bóng |

`oneside` và `solutions` **không hỗ trợ**: `oneside` phát lỗi vì lề gương là bắt buộc (GEO-02). Không có chế độ "sao nguyên trạng" (GR-12).

**Public API**

| Nhóm | Lệnh / môi trường |
|---|---|
| Cấu trúc | `\frontmatter`, `\mainmatter`, `\backmatter`; `\topic{title}` (màu lấy theo số Topic); `\chapter[coverage=,short=]{title}`; `\section{title}`; `\IgmEndChapter` |
| Phạm vi chương trình | `extended` (env), `core` (env) |
| Investigation | `\investigation` (mở phần, số lấy từ Topic), `\investigationstep{nhãn}{tiêu đề}` (chỉ phần Topic 1 dùng), môi trường `invquestions[spaced]` |
| Callouts | `\calloutanchor{tên}` (đặt tại đích; viết giữa hai đoạn thì mốc chờ đến dòng chữ kế tiếp, DV-44); `\callout[to=tên]{lời}`; khoá `shift`, `bend`, `tail`, `tip` (chỉnh tay), `at={x,y}` (đặt trong cột thân) |
| Trang Topic | `topicopener[photo=,photo-y=,width=,height=,rule-right=]{title}` (env, **đã gồm `\topic`**); `\panelchapter[tên]{mã}`; `syllabus[open=none\|top\|bottom,chamfer-y=]` (env); `\sylentry{code}{text}`; `\sylcolumnbreak`; `historycard[bottom=\|top=,narrow=,pad=]{title}` (env); `\portrait[width=,height=,right=,top=]{file}{caption}`; trong thẻ: `\histvar{}`, `\histop{}` |
| Văn bản | `\keyterm{}`; `\IgmLeadIn{}`; `itemize`; `\IgmBodyColumn`, `\IgmFullWidth`, `fullwidth` (env); `\IgmLineLead{}`; `\IgmThinSpace`; `\degreesC`; `\IgmMinus` |
| Toán | `\bookfrac[thin,nolead]{}{}`; `\recur{}`; `\Nset`, `\Zset`, `\Qset`, `\Rset`; `eqrow` (env), `\eqsep`. **`\tighten` chưa dựng** |
| Bài tập | `exercise[cont=auto\|always\|never]` (env); `\question`; `parts` (env, số cột, `\task` viết trực tiếp); `workedexample[plural]` (env); `\example`; `assessment[number=]` (env) |
| Bảng, hình | `dottedtable[ladder\|xy\|bank\|widths=]` (env); `factorladder` (env); `\tblvar{}`; `\marginfig[width=,height=,x=,shift=]{file}`; `questionfigure[columns=,labels=]` (env) với `\figitem[width=,height=]{file}{caption}`; `\IgmImage{file}{rộng}{cao}`; tikz style `igm figure a` … `h` |
| Mục lục, Index | `\tableofcontents`; `\tocfront{tên}{trang}`; `\tocback{tên}{trang}` (trang để trống = trang hiện tại); `\idx[sort=,range=begin\|end]{mục!mục con}`; `\idxsee{mục}{đích}`; `\printbookindex`. **Lệnh `\index` chuẩn không dùng được** (DV-32) |

---

# PHẦN III: LỘ TRÌNH THI CÔNG

## III.0 Luật chung cho mọi milestone

- **Trần kích thước:** mỗi `.sty` ≤ 350 dòng; mỗi lượt sinh mã ≤ ~800 dòng mã mới. Milestone có nhãn **A/B** được làm thành hai lượt. Nếu ước tính vượt trần thì tách lượt, **không rút gọn mã**.
- **Cổng qua milestone:** biên dịch thật bằng LuaLaTeX; `check_log.py` đạt; `lint_ssot.py` đạt; test của các milestone trước chạy lại và đạt.
- **Ngưỡng log mặc định:** 0 lỗi; 0 `Missing character`; 0 `undefined`; 0 `Overfull \hbox` > 0.5bp; cảnh báo chỉ được phép nếu nằm trong danh sách cho phép của test.
- **Dung sai hình học (đo bằng `extract_geometry.py`):** toạ độ neo tuyệt đối và baseline neo ≤ 0.25bp; đường, hộp ≤ 0.3bp; màu vector sai ≤ 0.002 mỗi kênh. Dung sai này là **mục tiêu**, chưa được chứng minh khả thi.
- Số trong checklist dưới đây trích từ CHECKPOINT; khi lệch nhau, **CHECKPOINT thắng**.

| MS | Tên | Lượt | Phụ thuộc |
|---|---|---|---|
| M0 | Bổ sung đặc tả từ PDF cả cuốn | **Đã xong** | |
| M1 | Nền móng: class, token, font, primitive, công cụ kiểm | A, B | |
| M2 | A: khổ trang, pagestyle, trang trí. B: đường lề theo nội dung | A, B | M1; B cần S1 |
| M3 | A: văn bản, toán. B: chương, mục. C: investigation | A, B, C | M2; C cần S2 |
| M4 | A: Exercise, bảng. B: hộp. C: Callouts | A, B, C | M3; C cần S3 |
| M5 | Trang đôi Topic và hình | 1 | M2, M3 |
| M6 | Mục lục và Index | A, B | M3 |
| M7 | Tích hợp, hyperref, xử lý lỗi, đối chiếu toàn diện | 1 | M1–M6 |

**Ba bước đo bổ sung (không viết mã triển khai):**

| Bước | Đóng | Chạy trước | Nội dung |
|---|---|---|---|
| S1 | WL-38 | M2-B | **Đã chạy** (`design_11`): điểm ngắt bám mực của khối, không có khe cố định; x lệch không theo nội dung |
| S2 | WL-36 | M3-C | **Đã chạy** (`design_13`): dùng khuôn mở chương; chữ TOPIC cùng vị trí hai parity; câu hỏi có kiểu riêng; tiêu đề bước chỉ ở phần Topic 1 |
| S3 | WL-37 | M4-C | **Đã chạy** (`design_15`): đầu mũi tên và kiểu đường cong cố định; vị trí lời và hai đầu đường **đặt tay** trong sách |

```text
CHẠY <S1|S2|S3> (không viết mã triển khai). Đọc CHECKPOINT mới nhất và bảng bước đo ở blueprint III.0.
Chỉ đọc PDF cả cuốn trong raw/ để đo; ảnh render đặt ở thư mục tạm; không trích ảnh hay font.
Ghi file Delta mới trong design/ theo quy tắc đặt tên, cập nhật CHECKPOINT thành bản mới,
nêu rõ mẫu đã đo, mức phủ, và mọi chỗ bác bỏ kế hoạch hiện tại. Dừng.
```


---

## M1: NỀN MÓNG

### 1. Deliverables
- **M1-A:** `igcsebook.cls`, `igm-tokens.sty`, `igm-fonts.sty`, hai file `igm-fontprofile-*.def`.
- **M1-B:** `igm-draw.sty`, `tools/lint_ssot.py`, `check_log.py`, `extract_geometry.py`, `visual_diff.py`, `latexmkrc`, `tests/test-m1-tokens.tex`.
- **ID hoàn thành:** COL-01…18, COL-T1…T9, GRD-01; mọi TYP-* (gồm TYP-CALLOUT; việc chọn font thay cho vai trò này để ở M4-C, ADR-28); STR-01…12 (thông số); SHP-01…05, SHD-01…06 (thông số và primitive; SHD-04 để chỗ trống); MIC-01, 05, 07.

### 2. Tiên quyết
Phần V đã duyệt; dùng CHECKPOINT mới nhất.

### 3. Checklist
- Option theo II.3; từ chối XeTeX, pdfTeX, `oneside`.
- Token màu: nhập đúng rgb 3 chữ số của CHECKPOINT mục 1.3; `igmTopic` là bí danh đổi được trong nhóm.
- GRD-01: 11 mốc bước .1, khai báo bằng shading ngang; không nội suy 2 màu.
- Token số: toàn bộ GEO-*, RHY-*, STR-*, SHP-*, SHD-*, hình học CMP-*; mỗi dòng ghi ID.
- Chữ: mỗi TYP-* có cỡ, leading, màu, tracking. Tracking −20 = `LetterSpace=-2.0` chỉ cho `syl-code`, `syl-body`, `his-body` (GR-11).
- Profile `substitute`: hệ số khởi đầu Officina-role 0.916; Times-role FakeStretch 1.078; Courier-role 1.000; DIN-role Fira với bù Black ≈1.058. Chỉnh theo test hiệu chuẩn, mục tiêu **sai bề rộng ≤ 1%** mỗi vai trò; vai trò không đạt phải được liệt kê.
- Profile `licensed`: thiếu file → lỗi nêu tên file, không tự rơi về substitute.
- Tắt `calt`, kiểm `kern`, `liga` (MIC-01: có fi).
- Primitive đường chấm: vào (điểm đầu, điểm cuối, w, màu); `N=round(S/2w)`, `p=S/N` bằng `\fpeval`; chạy được ngang và dọc.
- Primitive đa giác vát: chọn góc, cx, cy, cạnh hở (`open=top|bottom|none`), tách riêng nét và nền.
- Primitive bóng theo ADR-11; primitive gradient theo GRD-01.
- `extract_geometry.py` quy mọi toạ độ về gốc trim bằng cách đọc dấu cắt hoặc TrimBox.

### 4. Cạm bẫy
| Cạm bẫy | Phòng thủ |
|---|---|
| Nhầm `pt` với `bp` (lệch 0.37%) | Lint cấm `pt` |
| Màu tên có dấu `-` bị `xcolor` hiểu là bù màu | Tên CamelCase |
| `FakeStretch` làm sai vị trí dấu thanh tiếng Việt | Test dấu chồng, xem ảnh phóng to |
| `LetterSpace` phá chữ ghép | Test chuỗi "finance" ở vai trò có tracking |
| `\fpeval` làm tròn sai tại x.5 (104.5) | Test N cho STR-01 = 105 |

### 5. Stress-test: `test-m1-tokens.tex`
1. **Hiệu chuẩn font:** in mọi chuỗi ở CHECKPOINT 1.4, `\typeout` bề rộng. Kỳ vọng: bảng tỷ lệ trong log, mọi vai trò ≤ ±1% hoặc được báo rõ.
2. **Đường chấm:** vẽ đủ STR-01, 02, 03, 05, 12 và cạnh ô 14.44. Kỳ vọng: p = 3.981; 7.911; 1.995; 7.986; 3.992; 2.062; số chấm đúng.
3. **Tiếng Việt và toán:** "Phương trình bậc hai: nghiệm kép, ước lượng, đường tròn ỗ ẵ ự" ở mọi vai trò, cùng công thức. Kỳ vọng: 0 `Missing character`; vai trò nào thiếu glyph phải được báo.
4. **Lỗi có chủ đích:** XeLaTeX, `oneside`, profile `licensed` thiếu file. Kỳ vọng: dừng với thông báo rõ.

### 6. Interface Snapshot
`\IgmDim`, `\IgmNum`, `\IgmFont`, tên màu `igm*`, `igmTopic`; chữ ký primitive đường chấm, đa giác, bóng, gradient; tên class option; định dạng JSON của `extract_geometry.py`.

### 7. Prompt kích hoạt

```text
THI CÔNG M1-A (đổi thành M1-B ở lượt sau).
Đọc: design/design_16_*SCL-v9-checkpoint.md (hoặc checkpoint mới hơn; nguồn giá trị duy nhất)
và plans/design_10_*Implementation-blueprint-v2.md mục 0, I.2, II, III.0, III-M1.
Quyết định đã duyệt: Phần V của blueprint v2.
Chỉ tạo/sửa file của đúng lượt này trong latex/ (xem M1 mục 1). Không sửa design/ và raw/.
Xuất ĐẦY ĐỦ từng file, không dùng "…" hay "tương tự". Số đo và màu chỉ nằm trong
igm-tokens.sty và file fontprofile. Nếu thiếu giá trị: dừng và hỏi, không tự đặt.
Biên dịch thật bằng LuaLaTeX, chạy stress-test của M1 (lượt B chạy đủ), báo nguyên văn
lỗi/cảnh báo, và liệt kê mục chưa đạt. Dừng sau lượt này.
```

---

## M2: KHỔ TRANG, LỀ, PAGESTYLE, ĐƯỜNG LỀ

### 1. Deliverables
- **M2-A:** `igm-layout.sty`, `igm-furniture.sty`, `tests/test-m2-layout.tex`, `expected/m2a.json`.
- **M2-B:** `igm-coverage.sty`, `igm-coverage.lua`, `tests/test-m2-coverage.tex`, `expected/m2b.json`, báo cáo thử nghiệm ngắn trong `tests/`.
- **ID:** (A) GEO-01, 02, 06, 08; M0-BLEED, M0-GROUP; CMP-07, 07R, 08, 08R, 30, 31, 32, 38; HR-05, 11, 13, 14, 23; GR-02, 05, 14. (B) CMP-19; HR-24.

### 2. Tiên quyết
M1 đạt. M2-B cần kết quả S1: **đã có** (`design_11`).

### 3. Checklist
**M2-A**
- Trim 189 × 246mm; inner 56; outer 59.75; textwidth 420; `top=74`, `topskip=7.15`, `textheight=571.15`; `\raggedbottom`.
- `mode=print`: giấy 582.756 × 744.331, lệch 23.50; TrimBox, BleedBox; dấu cắt dài 15, cách 8.5, đen 0.25 trên trắng 1.25.
- `pagegroup=cmyk` đặt group trang.
- 6 pagestyle theo ADR-12; trang trắng chèn thêm là `igmempty`, không chữ.
- Head: baseline 44.3, tâm đường 52.3; STR-01 từ L+1 → L+419. Chẵn: số L+1, tên HOA L+21. Lẻ: TYP-RH-R, phải L+420, `\LastMark{2e-right}`, kế thừa khi trang không có mục.
- Tab: chẵn x 59.75 → 79.59, lẻ 456.16 → 476.00; đỉnh 657.62; tràn tới 705.82; folio 667.22, tâm 69.67 / 466.08.
- CMP-30–32 theo toạ độ đối xứng của CHECKPOINT; nhãn xoay ±90.
- `showframe`: trim, bleed, khung chữ, cột L+96, L+108, lưới Index.

**M2-B**
- **Việc đầu tiên: thử cơ chế attribute** với đoạn văn, `tcolorbox breakable`, `tasks`, bảng TikZ, hộp lồng, trang chỉ có vật đặt tuyệt đối; **bắt buộc: đổi coverage giữa hai câu bên trong hộp assessment, cả khi hộp ngắt trang** (Q3). Lấy được toạ độ dọc của từng đoạn, gồm đỉnh và đáy ngoài của hộp; thử đọc chiều cao chữ hoa từ font đang nạp. Báo kết quả **trước khi** viết module. Không đạt thì chuyển sang phương án `.aux` và nói rõ lý do.
- Môi trường `extended`, `core`; mặc định theo chương; lồng nhau khôi phục đúng giá trị.
- Vẽ: x 53.75 (chẵn), 482.00 (lẻ); tâm đầu trang 76.0 (mở chương 129.91), tâm cuối trang 643.0; gộp đoạn cùng màu; mỗi đoạn tính N riêng.
- Điểm ngắt và đáy cuối chương (Q1, Q2): tâm cuối = đáy mực khối trước − 2; tâm đầu = đỉnh mực khối sau + 2. Hộp, thanh, hình, bảng dùng đáy và đỉnh ngoài; dòng chữ dùng baseline và chiều cao chữ hoa. **Không có token khe.**
- Đầu sách, Index, mở Topic, investigation: không vẽ.
- Chỉ pagestyle `igmmain` và `igmchapopen` kích hoạt đường lề.

### 4. Cạm bẫy
| Cạm bẫy | Phòng thủ |
|---|---|
| Parity lấy từ bộ đếm thay vì lúc shipout | Xét `page` lúc shipout; test 6 trang liên tiếp |
| Mark trang lẻ lấy mark đầu trang | `\LastMark`; test trang 4 tiêu đề |
| `geometry` làm tròn `textheight` | In `\the\textheight`, so 571.15bp |
| Attribute rò sang head, tab, footnote | Xoá attribute trong hộp trang trí; chỉ duyệt vùng thân |
| Dòng rỗng, glue, penalty tạo đoạn giả | Chỉ tính hlist có nội dung |
| Dùng chiều sâu hộp dòng hoặc chiều cao strut làm đáy, đỉnh mực | Chữ: baseline và chiều cao chữ hoa; hộp: kích thước ngoài (Q2); test so điểm ngắt có và không có nét xuống |
| Float di chuyển mang theo coverage cũ | Float giữ attribute tại nơi khai báo; test và ghi giới hạn |
| Đoạn quá ngắn không đủ 2 chấm | Quy tắc tối thiểu, phát cảnh báo |
| Xung đột callback với gói khác | Đăng ký qua `luatexbase`, đặt tên `igm.coverage` |

### 5. Stress-test
`test-m2-layout.tex`:
1. **8 trang chẵn lẻ liên tiếp.** Lề đổi đúng; tab đối xứng theo token.
2. **Head lẻ:** trang 4 `\section` và trang không có. Lấy mục cuối; trang rỗng kế thừa.
3. **Screen và print:** toạ độ theo trim trùng; TrimBox 535.75 × 697.32.

`test-m2-coverage.tex`:
1. **Đổi màu 3 lần trên một trang.** Đúng 4 đoạn, hai đầu mỗi chỗ ngắt đúng công thức Q1, chấm đúng GR-10.
2. **`extended` vắt qua 3 trang,** gồm hộp ngắt trang và lưới `tasks`. Màu liên tục, không mất đoạn.
3. **`core` lồng trong `extended`;** đổi đúng ở sát đỉnh và sát đáy trang. Không sinh đoạn thừa.
4. **Cuối chương giữa trang** và mở chương mới. Đoạn cuối chương theo quy tắc đáy khối; mở chương bắt đầu 129.91.
5. **Đổi coverage giữa hai câu trong hộp assessment** (Q3), một lần trọn trang và một lần hộp ngắt trang. Đúng màu, đúng số đoạn, hộp không đổi hình.
**Dung sai điểm ngắt (Q4),** đo trên trang test tự dựng, so với công thức Q1: khối là hộp, thanh, hình ±1bp; khối là chữ ±1.5bp.
Log: 0 lỗi, 0 overfull; nếu dùng `.aux` thì hội tụ sau số lượt cố định.

### 6. Interface Snapshot
Tên 6 pagestyle; hàm đặt mark; biến topic colour, chapter number, chapter title; hàm lấy `L` theo parity; môi trường `extended`, `core`; tên attribute; hàm đặt coverage mặc định của chương; cách một khối hộp khai báo đỉnh và đáy ngoài.

### 7. Prompt kích hoạt

```text
THI CÔNG M2-A (lượt sau: M2-B; kết quả S1 đã có ở design_11).
Đọc CHECKPOINT mới nhất và blueprint v2 mục III.0, III-M2, ADR-07, 08, 09, 12, 18, 22.
Đầu vào: latex/ đạt M1. M2-A chỉ tạo igm-layout.sty, igm-furniture.sty, test-m2-layout.tex,
expected/m2a.json. M2-B: thử cơ chế attribute theo checklist và BÁO KẾT QUẢ trước khi viết
module; sau đó mới tạo igm-coverage.sty, igm-coverage.lua, test-m2-coverage.tex, m2b.json.
Chỉ thêm token mới và dòng nạp; giữ Interface Snapshot M1. Xuất đủ mã, biên dịch,
chạy lại test M1, báo mọi sai lệch vượt dung sai. Dừng sau đúng một lượt.
```

## M3: VĂN BẢN, TOÁN CƠ BẢN, CHƯƠNG & MỤC

### 1. Deliverables
- **M3-A:** `igm-text.sty`, `igm-math.sty`.
- **M3-B:** `igm-chapter.sty`, `tests/test-m3-hierarchy.tex`, `expected/m3.json`.
- **M3-C:** `igm-investigation.sty`, `tests/test-m3-investigation.tex`, `expected/m3c.json`.
- **ID:** GEO-07; RHY-05; CMP-15–18, 20, 26, 29; MATH-01–13 và MATH-06b; CMP-37; HR-25; MIC-02, 03, 09–15; HR-03, 17; GR-01, 04, 13, 15.

### 2. Tiên quyết
M2-A, M2-B đạt. M3-C cần kết quả S2: **đã có** (`design_13`).

### 3. Checklist
- Thân 10/12, `parindent 0`, `parskip 6`, ragged right khoảng từ cố định, `\hyphenpenalty=10000` (ES), `\lineskiplimit=-4bp`, `\lineskip` 3bp (**H, tự chọn**; thay `-\maxdimen`, DV-01).
- Cột thân L+108 → L+420 **trên cả hai loại trang**; cột lề L → L+96 luôn trái. Cơ chế thụt phải tương thích hộp và danh sách.
- Tiêu đề mục: trước 26, sau 16 (baseline); đầu trang baseline 87.01; không số; `\nobreak`; ghi mark và `.toc`.
- Mở chương (ADR-13), cả hai parity: mép phải khối L+78.3, **không lật gương**; chẵn bleed ngoài, lẻ dừng tại trim gáy; SHD-03; số **căn giữa tại L+34.0**, baseline 85.88; tiêu đề L+102; 2 dòng bước 29.0 **mọc lên**, dòng cuối 85.88; mục đầu 140.93 khi dòng đầu là tiêu đề mục, **chữ thân đầu tiên 135.06** (R5, ES); không `openright`.
- Mở chương đặt coverage mặc định cho đường lề.
- Đẳng thức nhiều dòng (MATH-13): `aligned`, leading 12, không số.
- **M3-C:** CMP-37 theo CHECKPOINT: khuôn mở chương trên cả hai parity, số = số Topic, tiêu đề cố định xuống dòng sau "Mathematical"; chữ "TOPIC" dọc (ADR-27, R6); không tăng số chương; `.toc` loại `igminvestigation`.
  - **R1:** `\investigationstep{nhãn}{tiêu đề}`: DIN 16 tại L+108; nhãn là chuỗi tự do, màu Topic; tiêu đề COL-01; một khoảng trắng sau nhãn; trước 26 (ES), sau 14, dòng thứ hai bước 18; không đặt mark, không ghi `.toc`.
  - **R2:** `invquestions`: số và chữ ý TYP-INV-NUM (DIN Bold 11, màu Topic) tại L+108 và L+120; nội dung TYP-BODY 10/12 tại L+120, nội dung ý ≈L+133 (ES); giữa hai câu 12, khoá `spaced` cho 18. **Không dùng kiểu Exercise.**
  - **R3:** tắt đường lề cho cả phần, đến khi gặp chương hoặc Topic tiếp theo.
  - **R4:** mark mục lúc mở = tên phần. Head chẵn: số Topic + tên viết hoa.
- Bullet CMP-26: `•` L+108, chữ +12, item 12, trước sau 18. Dẫn nghiêng CMP-29.
- `\bookfrac`: số 8, vạch 0.375, tử +1.81, mẫu −6.53, đệm vạch 0.2 mỗi bên, trục 2.5; leading thêm [0,3] qua `igm-lines.lua` (DV-02).
- Chấm tuần hoàn đơn và kép cao 8.66; tập số rỗng; `eqrow` thụt 18; ngoặc lớn; phân số lồng.
- Display của `amsmath`: skip suy từ RHY-05 (24 trên, 18 dưới theo baseline).
- Dấu trừ toán học; khoảng mảnh U+2009; nháy đơn.
- Chuỗi `.toc`: loại `igmtopic`, `chapter`, `igminvestigation`, `igmfront`, `igmback`; tham số: nhãn, tiêu đề, trang, màu.

### 4. Cạm bẫy
| Cạm bẫy | Phòng thủ |
|---|---|
| `\vskip` quanh tiêu đề cộng dồn `\parskip` | Tính khoảng theo baseline, đo bằng JSON |
| `\vskip` bị bỏ ở đầu trang | Nhánh riêng đặt baseline đầu trang |
| `unicode-math` ghi đè font chữ số trong toán | Kiểm `pdffonts` và ảnh |
| Chuỗi tiêu đề bị viết hoa trong `.toc` | Viết hoa chỉ tại head, dùng `\MakeUppercase` mở rộng được |
| `\bookfrac` trong tiêu đề di chuyển | Khai báo robust; test trong head và TOC |
| Leading thêm mất trong `tabular` hoặc hộp | Lệnh chỉnh tay `\IgmLineLead`; phân số trong ô bảng **chưa thử** việc tự thêm |
| Dấu tiếng Việt va vạch phân số hoặc dòng trên | Test dòng có cả hai |

### 5. Stress-test: `test-m3-hierarchy.tex`
1. **Nhịp:** dãy đoạn, 4 tiêu đề, bullet. Kỳ vọng: Δ baseline đúng 12 / 18 / 26 / 16.
2. **Tiêu đề 3 dòng** (mục và chương, có tiếng Việt). Kỳ vọng: không tràn; chương phát cảnh báo ADR-24.
3. **Tiêu đề rơi sát đáy trang:** không mồ côi.
4. **Toán biên:** `\bookfrac` 3 chữ số, hỗn số, lồng, trong tiêu đề, trong dòng cuối trang. Kỳ vọng: không chạm dòng kề.
5. **Chương liên tiếp** chẵn rồi lẻ, số 9, 10, 37, tiêu đề 1 và 2 dòng. Kỳ vọng: khối, số, tiêu đề khớp CMP-16/17 ở cả hai parity; không trang trắng thừa.
6. **Investigation (M3-C)** mở trên trang chẵn và lẻ, số Topic 1 và 9, phần dài ≥ 3 trang. Kỳ vọng: **không trang nào có đường lề**, kể cả trang trong; đường lề trở lại ở chương kế; trang lẻ chưa có mục hiện tên phần; tiêu đề bước không vào head; câu hỏi sát 12 và `spaced` 18; chữ TOPIC đúng khung đo ở cả hai parity.

### 6. Interface Snapshot
`\chapter`, `\section`, `\topic`, bộ đếm `igmtopic`, `chapter`; kiểu đoạn thân và macro đặt cột; định dạng dòng `.toc`; `\bookfrac`, `\keyterm`.

### 7. Prompt kích hoạt

```text
THI CÔNG M3-A (lượt sau: M3-B, rồi M3-C sau khi có S2).
Đọc CHECKPOINT mới nhất và blueprint v2 III.0, III-M3, ADR-13, 17, 24, 27.
Đầu vào: latex/ đạt M2. Lượt A chỉ tạo igm-text.sty, igm-math.sty và test tạm cho chúng;
lượt B chỉ tạo igm-chapter.sty, tests/test-m3-hierarchy.tex, expected/m3.json.
Chỉ được thêm token vào igm-tokens.sty và thêm dòng nạp trong cls.
M3-C chỉ tạo igm-investigation.sty, test-m3-investigation.tex, expected/m3c.json.
Layout không có mẫu (ví dụ tiêu đề 3 dòng) phải phát cảnh báo, không được im lặng.
Xuất đủ mã, biên dịch, chạy lại test M1–M2 và test của lượt này, báo kết quả đo. Dừng.
```

---

## M4: EXERCISE, BẢNG, HỘP

### 1. Deliverables
- **M4-A:** `igm-exercise.sty`, `igm-tables.sty`.
- **M4-B:** `igm-boxes.sty`, `tests/test-m4-components.tex`, `expected/m4.json`.
- **M4-C:** `igm-callout.sty`, `tests/test-m4-callout.tex`, `expected/m4c.json`.
- **ID:** CMP-21–25, 36; TYP-CALLOUT; RHY-06–08; STR-06–11; SHD-04; HR-15, 16; GR-16.

### 2. Tiên quyết
M3-A, M3-B đạt. Đo SHD-04 từ file P4 **trước** M4-B và ghi vào token. M4-C cần S3 và việc duyệt font: **cả hai đã xong** (`design_15`, ADR-28).

### 3. Checklist
- Nhãn "Exercise c.k": phải L+96, chung baseline câu đầu; STR-06 L+1 → L+95, +4.0; "(cont)" theo ADR-16.
- Bộ đếm: `igmexercise` reset theo chương; câu reset theo exercise, tiếp tục qua trang; ý reset theo câu, `a`–`l` trở đi.
- Câu: số L+108, nội dung L+120, Times-role 9.5/11, câu 17.
- `parts`: **lưới tự dựng, không dùng `tasks`** (DV-07), theo hàng; bước (W+18)/n; W 300 (gốc L+120) hoặc 286 (gốc L+127); hàng tự cao theo toán.
- `workedexample`: thanh 20 tới L+423; thanh cuối 4 tới L+420; icon Ø18.6 tâm L+108.55; mũi tên 15.16 × 11.18; tiêu đề L+122, baseline = tâm + 5.0; chữ 9/11; không số; ngắt giữa ví dụ con.
- `assessment`: toạ độ CMP-24 theo L trên cả hai parity; viền 3 và thanh 21 dùng GRD-01; vát 12; icon Ø18.84; nội dung L+127 → L+413; **số reset theo chương** (ADR-20); bắt đầu được giữa trang; cạnh hở khi ngắt.
- Mọi hộp và Exercise phải giữ attribute coverage; test cùng `extended`.
- **Callout không tính vào đường lề** (lựa chọn khi dựng M4-C, DV-14).
- **M4-C:** CMP-36 theo CHECKPOINT. **Sách không có quy tắc vị trí** (đặt tay từng trang); mọi mặc định dưới đây là **do mình chọn** và đều có khoá ghi đè.
  - **Lời:** TYP-CALLOUT (profile substitute: ADR-28), leading **13** (**T7:** sửa token đang ghi 12), căn trái, cột lề bắt đầu tại L, rộng 96, màu COL-12.
  - **T1:** mặc định dòng đầu của lời **cùng baseline với dòng chứa neo** (khớp 3/9 khối mẫu); khoá `shift` chỉnh dọc.
  - **T2:** `\calloutanchor{tên}` đặt tại đích; `\callout[to=tên]{lời}`. Mốc viết khi TeX đang ở giữa hai đoạn được hoãn đến đầu dòng kế tiếp (DV-44).
  - **T3:** nét 1, đầu nét tròn, miter; Bézier bậc ba có **điểm điều khiển thứ nhất trùng điểm đầu**; tay nắm thứ hai tại **0.38** dây cung; khoá `bend` (độ phình, mặc định 0). **Đầu mũi tên (đo, 9/9):** hai cạnh 7.92, góc mở 40°, trục theo tiếp tuyến cuối, không tô.
  - **T4:** đuôi mặc định bên phải dòng cuối của lời, cách **2**; mũi tên dừng cách neo **6** (trung vị đo 6.2); khoá `tail`, `tip` ghi đè.
  - **T5:** khoá `at={x,y}` đặt lời trong cột thân (1 mẫu, folio 77).
  - **T6:** neo ở trang khác: cảnh báo, **không vẽ đường**; hai khối lời chồng nhau: cảnh báo.
- Bảng: nền COL-15/16; STR-07 hai lớp, chấm từng cạnh; 3 biến thể bề rộng của CMP-25; ô góc trống của thang thừa số.

### 4. Cạm bẫy
| Cạm bẫy | Phòng thủ |
|---|---|
| Nhãn lề tách khỏi câu đầu khi ngắt trang | Gắn nhãn vào cùng dòng đầu |
| Khoảng dọc của lưới ý trôi | Mọi khoảng là token, đo JSON |
| `\verb`, toán cao trong lưới ý | `\verb` không dùng được; hàng cao được đặt cách đáy hàng trên 3bp (H) |
| Gradient lệch giữa các mảnh ngắt | Shading tính theo bề ngang, không theo bounding box mảnh |
| Thanh đầu lặp ở mảnh sau | Worked example không dùng `tcolorbox`; thanh là vật liệu thường (DV-10) |
| Cạnh chung ô bảng vẽ hai lần làm đậm | Vẽ theo danh sách cạnh duy nhất |
| Hộp lồng hộp breakable | Phát lỗi rõ |

### 5. Stress-test: `test-m4-components.tex`
1. **Lưới n = 1…5**, 12 ý. Kỳ vọng: x cột đúng công thức, thứ tự theo hàng.
2. **Exercise vắt qua chẵn→lẻ và lẻ→chẵn.** Kỳ vọng: "(cont)" chỉ ở trường hợp sang trang chẵn; số câu liên tục; ổn định sau 2 lượt.
3. **Worked example dài 2 trang;** thanh đầu và cuối đúng một lần; không ví dụ con nào bị cắt.
4. **Assessment** 4 bài trong một chương rồi sang chương mới; một bài bắt đầu giữa trang lẻ và tràn trang. Kỳ vọng: số 1–4 rồi về 1; cạnh hở đúng; gradient liên tục.
6. **Callouts (M4-C):** 3 callout sát nhau, neo ở trang khác, lời dài 3 dòng, `bend` hai chiều, `at` trong cột thân, cả hai parity. Kỳ vọng: không chồng chữ khi đủ chỗ, chồng thì phát cảnh báo; neo khác trang phát cảnh báo và không vẽ đường; đầu mũi tên 7.92 / 40° theo tiếp tuyến; mặc định T1 và T4 đúng trong ±0.25bp; đường lề không đổi.
5. **Bảng** 11 cột, ô chứa phân số. Kỳ vọng: chấm đúng từng cạnh, không overfull.

### 6. Interface Snapshot
`exercise`, `\question`, `parts`, `workedexample`, `\example`, `assessment`, `dottedtable`, `factorladder`; bộ đếm; kiểu khung hở (M5 dùng lại cho Syllabus).

### 7. Prompt kích hoạt

```text
THI CÔNG M4-A (lượt sau: M4-B; M4-C sau S3 và sau khi duyệt font).
Đọc CHECKPOINT mới nhất, blueprint v2 III.0, III-M4, ADR-11, 16, 20, 21, 27, 28; bảng đo ở design_04.
Đầu vào: latex/ đạt M3. Lượt A chỉ tạo igm-exercise.sty, igm-tables.sty;
lượt B: đo SHD-04 từ raw/4.*Chapter content.pdf (chỉ đọc), rồi tạo igm-boxes.sty,
tests/test-m4-components.tex, expected/m4.json.
M4-C chỉ tạo igm-callout.sty, test-m4-callout.tex, expected/m4c.json.
Không trích ảnh hay font từ PDF mẫu. Chỉ thêm token mới. Xuất đủ mã, biên dịch ≥2 lượt,
chạy lại test M1–M3, báo kết quả đo và mục chưa đạt. Dừng.
```

---

## M5: TRANG ĐÔI TOPIC & HÌNH

### 1. Deliverables
`igm-opener.sty` (cùng `igm-opener-panel.sty`, `-text.sty`, `-draw.sty`; DV-17), `igm-figures.sty`, `tests/test-m5-opener.tex`, `expected/m5.json`, `tests/run_m5.py`, ảnh giữ chỗ tự tạo.
**ID:** GEO-05; RHY-02–04; CMP-09–14, 27, 28; COL-17; MATH-04, 05 (áp trong hộp và thẻ); HR-01, 02, 09, 10, 12, 22.

### 2. Tiên quyết
M2 (hook, parity), M3 (topic, toán), M4 (khung hở dùng chung).

### 3. Checklist
- Ép trang chẵn; chiếm đúng 2 trang; sau đó chương đầu ở trang Topic + 2.
- Ảnh: một file trang đôi, opacity 0.5, mỗi nửa đặt theo CMP-11, clip theo M0-BLEED; lớp ảnh dưới tab.
- Panel: đỉnh 76.5, trái L, chữ L+11.76, nhịp RHY-02, STR-02, SHP-02, SHD-01; kích thước ADR-14 (kẹp [294, 391]); tên 2 dòng leading 38.02, đường chấm 2 = dòng cuối + 27; dòng chương nối liền, thụt treo 54, nhóm mã không bị tách.
- Syllabus: rộng 420, cột L+4 và L+216, rộng 200; RHY-03; STR-03, 04; mảnh `open=`; chia cột bằng `\sylcolumnbreak`.
- Thẻ: L → L+420, SHD-02, RHY-04, `\parshape`, **vị trí dọc là key** (ADR-15); chân dung góc trên phải, caption thẳng mép ảnh, baseline +13.4.
- Hình lề: căn đỉnh theo dòng mốc, được tràn trái L; hình trong câu: 2 cột, chú thích dưới; 8 cặp màu COL-17.
- `draft`: ảnh thành khung, bỏ bóng, hình học không đổi.

### 4. Cạm bẫy
| Cạm bẫy | Phòng thủ |
|---|---|
| Opacity lan sang trang trí khác | Nhóm trong suốt riêng |
| Hai nửa ảnh hở ở gáy | Chồng 2.16 và clip tại trim |
| Chương sau bị đẩy lệch do float | Mọi khối đặt tuyệt đối, không float |
| Nội dung Syllabus tràn mảnh mà không báo | Đo chiều cao, phát cảnh báo kèm số bp |
| `\parshape` bị reset giữa các đoạn | Đặt lại theo từng đoạn với số dòng còn lại |
| Ảnh thiếu làm dừng biên dịch | Khung giữ chỗ + cảnh báo |

### 5. Stress-test: `test-m5-opener.tex`
1. **Chín khung panel** theo kích thước CMP-10 (**bản dựng chỉ kiểm tám theo CMP-10**, DV-23), cùng hai bố cục Syllabus (vắt trang như Topic 1; trọn trang lẻ như Topic 3) và thẻ ở ba vị trí dọc. Kỳ vọng: JSON khớp CMP-10, 12, 13.
2. **Tên Topic 3 dòng** và danh sách 12 chương có mã dài. Kỳ vọng: panel giãn theo key, cảnh báo nếu vượt trần.
3. **Opener được gọi ở trang lẻ.** Kỳ vọng: một trang đệm trống; opener ở trang chẵn.
4. **Syllabus và thẻ quá dài.** Kỳ vọng: cảnh báo tràn có tên mảnh, không đè im lặng.

### 6. Interface Snapshot
`topicopener`, `\panelchapter`, `syllabus`, `\sylentry`, `\sylcolumnbreak`, `historycard`, `\portrait`, `\histvar`, `\histop`, `\marginfig`, `questionfigure`, `\figitem`, `\IgmImage`; nhãn hook `igm/photo`, `igm/opener`.

### 7. Prompt kích hoạt

```text
THI CÔNG M5.
Đọc CHECKPOINT mới nhất, blueprint v2 III.0, III-M5, ADR-11, 14, 15, 23.
Đầu vào: latex/ đạt M4. Chỉ tạo igm-opener.sty, igm-figures.sty, tests/test-m5-opener.tex,
expected/m5.json, tests/assets/ (ảnh tự tạo). Không trích ảnh từ raw/.
Chỉ thêm token mới và dòng nạp. Xuất đủ mã, biên dịch, chạy lại test M1–M4, báo kết quả
đo và cảnh báo. Dừng.
```

---

## M6: MỤC LỤC & INDEX

### 1. Deliverables
- **M6-A:** `igm-toc.sty` (cùng `igm-toc-page.sty`, DV-24) và phần TOC của `tests/test-m6-toc-index.tex`; `expected/m6a.json`, `tests/run_m6a.py`.
- **M6-B:** `igm-index.sty`, `tools/igm-index.lua`, dữ liệu kiểm sắp xếp (`tests/test-m6-sort.lua`), phần Index của test, `expected/m6.json`, `tests/run_m6.py`; quy tắc `$makeindex` trong `latexmkrc`.
- **ID:** GEO-03, 04, 09, 10; RHY-01, 09; CMP-01–06, 33–35; MIC-04, 06, 08, 16–23; HR-04, 06, 07, 08, 18–21; GR-08, 09, 17.

### 2. Tiên quyết
M3 (định dạng `.toc`). M2 (`igmtoc`, `igmindex`).

### 3. Checklist
- TOC: cột GEO-03; nhịp 13 với 21 / 16 / 19; neo dòng đầu 100.73 / 85.63; không chấm dẫn; màu Topic chỉ ở nhãn; số trang mục đầu sách xám đậm, số trang Index đen thường.
- Khối Topic không tách trang (HYPOTHESIS trong CMP-03); tiêu đề dài theo ADR-24.
- Tiêu đề "Contents"/"Index": CMP-01 tại L+0, baseline 57.7; không dựng ký tự ẩn.
- Index: 3 cột, bước 144, khe 12; DIN-role 9/11; chữ cái 13 với 21/14; thụt 0 / 9 / dòng gãy 18; 3 khoảng trắng; neo đỉnh GEO-10 (trang mở 98.15 / 95.2).
- Không cột nào mở bằng dòng gãy; chữ cái không mồ côi; trang cuối cân cột.
- Lua: so theo từng chữ cái, bỏ khoảng trắng, gạch nối, hoa thường; mục con bỏ giới từ và mạo từ đầu (**danh sách là token**; **chữ trong ngoặc đơn không tính**, DV-30); rút gọn khoảng trang theo MIC-16 (**không tự gộp trang liền nhau**, DV-31); *see also* cuối nhóm; nhóm "Numbers"; bỏ nhóm rỗng; đầu ra ổn định; xử lý UTF-8.

### 4. Cạm bẫy
| Cạm bẫy | Phòng thủ |
|---|---|
| Rút gọn sai ở 10–19 | Bảng ca đơn vị: 13–14, 115–17, 310–11, 127–8, 105–6, 98–102 |
| Gộp nhầm trang La Mã với Ả Rập | Không tạo khoảng giữa hai hệ |
| Sắp xếp theo byte làm sai dấu tiếng Việt | Khoá sắp xếp tường minh; ghi rõ không hỗ trợ collation tiếng Việt tự động nếu chưa làm |
| `latexmk` không biết bước Lua | Khai báo quy tắc trong `latexmkrc`; mặc định không cần shell-escape |
| Nhịp TOC bị dòng 14bp phá | Đặt từng dòng đúng baseline, không qua bộ ngắt trang của TeX (DV-25) |
| `hyperref` làm hỏng `\contentsline` | Test cả hai chế độ |
| Lệnh toán trong mục từ bị bung lần nữa lúc ghi `.idx` | Ghi nguyên văn dạng chuỗi (DV-32) |
| Đặt chiều cao hộp dọc về 0 làm chữ tụt xuống | Bọc trong hộp ngang trước khi đặt kích thước |

### 5. Stress-test: `test-m6-toc-index.tex`
1. **TOC đầy đủ** 9 Topic, 37 chương, tạo bằng lệnh cấu trúc thật. Kỳ vọng: baseline theo RHY-01; ngắt trang giữa khối Topic.
2. **Tên chương 3 dòng, số trang 4 chữ số.** Không va nhau.
3. **Sắp xếp:** `right-angled triangles` < `right angle–hypotenuse–side` < `right angles`; `acute-angled triangles` < `acute angles`; nhóm "angles" đúng thứ tự ở mẫu.
4. **Index ≥ 6 trang** tổng hợp, mục dài 3 dòng. Kỳ vọng: không cột nào mở bằng dòng gãy; trang cuối cân.
Log: 0 lỗi; Lua thoát mã 0.

### 6. Interface Snapshot
`\tableofcontents`, `\tocfront`, `\tocback`, `\idx`, `\idxsee`, `\printbookindex`; định dạng `.toc` (giữ nguyên từ M3), `.idx` (`\indexentry{{loại}{mục}{khoá}{thêm}}{trang}`, loại `page`, `begin`, `end`, `see`, `config`) / `.ind` (môi trường `igmindex` với `\igmidxletter`, `\igmidxmain`, `\igmidxsub`, `\igmidxsee`).

### 7. Prompt kích hoạt

```text
THI CÔNG M6-A (lượt sau: M6-B).
Đọc CHECKPOINT mới nhất, blueprint v2 III.0, III-M6, ADR-19, 24.
Đầu vào: latex/ đạt M5. Lượt A chỉ tạo igm-toc.sty và phần TOC của test;
lượt B tạo igm-index.sty, tools/igm-index.lua, dữ liệu kiểm, phần Index, expected/m6.json.
Không đổi định dạng .toc đã chốt ở M3; nếu bắt buộc, dừng và giải thích trước.
Lua phải có kiểm thử đơn vị chạy bằng texlua. Xuất đủ mã, chạy lại test M1–M5. Dừng.
```

---

## M7: TÍCH HỢP & ĐỐI CHIẾU

### 1. Deliverables
`tests/test-m7-integration.tex`, các file tái tạo trang mẫu `tests/replica-*.tex` (cùng `replica_compare.py`, `run_m7.py`, `expected/m7.json`; DV-39), báo cáo `tests/QA-report.md`, tài liệu API `latex/README.md`; sửa lỗi trong các module (mỗi thay đổi ghi lý do).
**ID:** GR-03, 06, 07, 10, 11, 12; áp mọi ER-* và CF-*; kiểm lại toàn bộ ma trận.

### 2. Tiên quyết
M1–M6 đạt cổng.

### 3. Checklist
- Lệnh `links=true`: bookmark theo Topic → Chapter → mục; không đổi vị trí chữ.
- Hook cảnh báo gói xung đột (II.2); thông báo lỗi cho tham số sai.
- Tái tạo: TOC 2 trang; mở Topic 2–3, 248–249 và một Topic có tên 2 dòng (438–439); trang 4 và một mở chương lẻ (13); 5–12; trang đường lề hai màu (19, 23, 48); investigation 96–99; Index 544–549. Trang ngoài 5 file mẫu lấy tham chiếu từ PDF cả cuốn, **chỉ đọc để so**. Chỉnh tay chỉ nằm trong file replica (ADR-04). ~~Nội dung dùng đúng chuỗi mẫu để đo~~ **Không làm: replica dùng chữ tự đặt** (DV-37).
- Chạy `visual_diff.py` từng trang; xuất ảnh chồng 300dpi và bảng sai lệch.
- Rà ma trận Phụ lục A: mỗi ID ghi `đạt`, `đạt một phần`, `không đạt`, hoặc `không kiểm được`.

### 4. Cạm bẫy
| Cạm bẫy | Phòng thủ |
|---|---|
| Sửa cho khớp replica làm hỏng hành vi chung | Cấm hằng số theo trang trong module |
| So pixel bị nhiễu bởi page group | So vector và toạ độ trước, pixel chỉ để xem |
| So với toạ độ gốc ở chỗ đã chuẩn hoá | `expected/` chứa giá trị QĐ; bản đồ ngoại lệ liệt kê CF đã duyệt |
| Sai lệch do font bị tính là lỗi bố cục | Báo cáo tách hai nhóm theo profile |

### 5. Stress-test: `test-m7-integration.tex`
1. **Sách tổng hợp ≥ 60 trang** (front, 3 Topic, 6 chương, Index). Kỳ vọng: 0 lỗi, hội tụ sau số lượt cố định, không còn "rerun".
2. **Ma trận option:** `screen/print` × `links` × `draft`. Kỳ vọng: toạ độ theo trim không đổi.
3. **Biên:** chương rỗng, 2 chương liên tiếp, tiêu đề tiếng Việt dài, Index rỗng.
4. **Replica** đủ các trang trên, nộp báo cáo sai lệch.

### 6. Interface Snapshot
Public API II.3 đóng băng, đánh phiên bản `v1.0`.

### 7. Prompt kích hoạt

```text
THI CÔNG M7.
Đọc CHECKPOINT mới nhất, blueprint v2 III.0, III-M7, Phần IV.
Đầu vào: latex/ đạt M1–M6. Được sửa module chỉ để sửa lỗi có test tái hiện; ghi mỗi thay đổi.
Không thêm tính năng, không đổi Public API. Chỉnh tay chỉ đặt trong tests/replica-*.tex.
Không trích ảnh hay font từ raw/. Chạy toàn bộ test, visual_diff, lập tests/QA-report.md
ghi trạng thái từng ID, nêu thẳng mục không đạt hoặc không kiểm được.
```

---

# PHẦN IV: QA CUỐI & ĐỐI CHIẾU THỊ GIÁC

## IV.1 Checklist 1-1

| Lớp | Trang đối chiếu | Cách kiểm | Điều kiện đạt |
|---|---|---|---|
| Khổ, bleed, dấu cắt | Mọi file mẫu | `pdfinfo -box`, JSON | TrimBox đúng GEO-01; lệch ≤ 0.25 |
| Lề, cột | iii, iv, 4–12 | `showframe`, JSON | GEO-02, 06 |
| Nhịp dòng | 4–12 | Δ baseline | RHY-05–08 ≤ 0.25 (trừ chỗ chỉnh tay đã chuẩn hoá) |
| Màu | Mọi trang | So màu **vector** | ≤ 0.002 mỗi kênh |
| Head, tab | 5–12, iv | JSON | CMP-07/07R/08 theo giá trị QĐ |
| Đường lề Core/Extended | 5–12, 19, 23, 48 | So màu, số đoạn | So với mẫu: **chỉ yêu cầu màu và số đoạn đúng 100%** (mẫu có điểm ngắt đặt tay: 15/64 đáy lệch hơn 1.5bp). Điểm ngắt nghiệm thu trên trang test tự dựng: hộp ±1bp, chữ ±1.5bp so với công thức Q1 (Q4). x trang lẻ theo QĐ 482.00 (**khác mẫu có chủ ý**, CF-32) |
| Investigation | 96–99 | JSON + ảnh | CMP-37, RHY-10 (`design_13`) |
| Callouts | 112 | Ảnh chồng | CMP-36 (`design_15`): đầu mũi tên và nét; vị trí đặt tay nên không so tự động; hình chữ theo ADR-28 |
| Phân cấp, mở chương | 4 | JSON + ảnh chồng | GEO-07, CMP-16–18 |
| Mở Topic | 2–3, 248–249 | JSON + ảnh | CMP-10–14; ảnh nền chỉ kiểm khung và opacity |
| Mục lục | iii–iv | Baseline, x cột | RHY-01, GEO-03 |
| Index | 544–549 | Thứ tự mục, thụt, cột | CMP-33–35; thứ tự MIC-18 |
| Bộ đếm | 4–12 | So chuỗi | Exercise 1.1–1.11, số câu, chữ ý |
| Hộp, viền, vát, bóng | 6, 11, 12 | JSON; profile bóng | SHP, STR; nhoè ≤ 1bp |
| Bảng, hình | 6–7, 9–12 | JSON | CMP-25, 28 |
| Toán | 4, 5, 8–11 | Ảnh phóng 600dpi | Vạch, trục, chấm tuần hoàn; căn đánh giá bằng mắt |
| Chữ | Mọi trang | Bề rộng chuỗi, `pdffonts` | substitute: ≤ ±1% chuỗi hiệu chuẩn; font nhúng đủ |
| Điểm ngắt dòng | Trang replica | So từng dòng | licensed: báo tỷ lệ dòng trùng; substitute: chỉ báo cáo, không phải tiêu chí đạt |
| Bản in và màn hình | Bộ tổng hợp | So JSON; preflight | Trùng theo trim; print có TrimBox, BleedBox |

**Sai lệch được chấp nhận trước:** mọi CF đã chuẩn hoá và đối xứng hoá, ký tự ẩn và slug không dựng, ảnh giữ chỗ, hình dáng chữ ở profile substitute.

## IV.2 Definition of Done

1. Tất cả test M1–M7 biên dịch bằng LuaLaTeX: **0 lỗi**, 0 `Missing character`, 0 overfull > 0.5bp; cảnh báo còn lại đều nằm trong danh sách cho phép có giải thích.
2. `lint_ssot.py`: 0 vi phạm.
3. Mỗi ID ở Phụ lục A có trạng thái kiểm; không ID nào bỏ trống. Mục `không kiểm được` nêu lý do.
4. Dung sai hình học III.0 đạt, hoặc từng ngoại lệ được bạn chấp nhận.
5. Mọi layout `[HYPOTHESIS]` phát cảnh báo hoặc được ghi trong README.
6. Không file nào chứa tài sản trích từ PDF mẫu.
7. README mô tả Public API, option, giới hạn.

**Không tuyên bố "100%" hoặc "trên 95%" nếu không kèm số đo của báo cáo QA.** Với profile substitute, 100% hình chữ là không đạt được.

**Kết quả (bản 2.6):** đạt đủ 7 điều kiện, trong đó điều 4 đạt **nhờ chấp nhận ngoại lệ** (Phần V, M7-EX và các quyết định trước). Đạt Definition of Done **không** có nghĩa là mọi ID đạt: xem DV-42.

---

# PHẦN V: CÁC QUYẾT ĐỊNH ĐÃ DUYỆT

Không còn câu hỏi nào chờ trước M1. Quyết định font Callouts (ADR-28) đã duyệt sau bước S3.

| Mã | Quyết định (duyệt 2026-11-28) |
|---|---|
| 1A | Font thay thế Fira Sans + TeX Gyre Termes + TeX Gyre Cursor; chừa profile `licensed` |
| 2A | Đọc PDF cả cuốn chỉ để đo (M0 đã chạy) |
| 3A | Chỉ LuaLaTeX |
| 4A | Class soạn sách tự động; trang mẫu chỉ tái tạo trong test |
| 5A | Không tự thiết kế phần không có mẫu |
| GR-12 | Chuẩn hoá lỗi gốc; CF-18, 26, 27, 30 đối xứng |
| P1–P8 | ADR-07, 12, 13, 14, 15, 20, 22 cập nhật; ADR-27 mở rộng phạm vi |
| CF-32 | Không đổi: đường lề trang lẻ giữ x = 482.00 |
| M7-EX | Chấp nhận ngoại lệ dung sai (IV.2 mục 4): (1) tiêu đề hai dòng đặt tay, folio 96 lệch 2.00; (2) chiều cao ảnh nền Topic 3, lệch 0.72 ngoài vùng cắt; (3) ba chuỗi hiệu chuẩn quá 1%: "Index" +4.20%, tiêu đề panel −1.21% và +1.21% |

**Lệnh kế tiếp:** không còn milestone nào trong kế hoạch. M1 → M7 đã thi công; FIX-01 đã sửa. Việc còn lại nằm ở mục VI.7.

---

# PHẦN VI: SAI LỆCH VÀ MỤC TREO KHI THI CÔNG (M3-A → M7, FIX-01)

Ghi ở bản 2.4 (M3-A → M5), 2.5 (M6), 2.7 (M7) và 2.8 (FIX-01) theo yêu cầu của bạn. Đây là **hiện trạng của mã**. Mọi giá trị đánh dấu `tự chọn` là giá trị dựng, **không phải số đo hay quy tắc của sách**, và đều đổi được qua token hoặc khoá, trừ khi ghi khác. Mã `DV-nn` chỉ dùng trong blueprint và CHECKPOINT, không tính vào ma trận truy vết.

**Loại:** `KH` khác kế hoạch · `TC` giá trị hoặc hành vi tự chọn · `GH` giới hạn · `CD` chưa dựng hoặc chưa kiểm.

## VI.1 M3 (văn bản, toán, chương, investigation)

| Mã | Loại | Nội dung |
|---|---|---|
| DV-01 | KH, TC | `\lineskiplimit` = **−4bp**, `\lineskip` 3bp, thay cho `-\maxdimen`: ngưỡng cũ để hình hoặc hộp cao đè lên chữ phía trên. Dòng chữ và dòng phân số thường vẫn theo lưới 12; khối cao được TeX đẩy ra. Hai file test M2 đặt `\parskip` = 0 vì kiểm trên lưới 12; giá trị kỳ vọng và dung sai giữ nguyên |
| DV-02 | KH, TC | Leading thêm cho dòng có phân số (tối đa 3bp, một lần mỗi dòng) do `igm-lines.lua` làm, thay cho `\vadjust pre` |
| DV-03 | CD | **WL-34 còn mở.** Quét cả cuốn nhận ra 109 vạch phân số; trong 28 vạch mảnh có 19 tử số là chữ nghiêng, còn vạch thường chủ yếu đi với chữ số. Đó là xu hướng, **không phải quy tắc**: vạch mảnh vẫn chọn tay bằng khoá `thin` |
| DV-04 | KH | `igm-text.sty` vá `\@trivlist` của LaTeX để danh sách giữ cột thân |
| DV-05 | GH | Trong cột thân `\linewidth` vẫn là 420; vật rộng theo `\linewidth` tràn phải (dùng `\IgmDim{col/body-w}`). `\centering`, `center`, `flushleft`, `\raggedright` không theo cột thân. Tập số ℕ ℤ ℚ chưa so bề rộng với mẫu; dấu căn mới kiểm độ dày vạch. Tiêu đề mục ở đầu trang có chữ hoa chồng dấu ("ề", "Ầ") có baseline thấp hơn khoảng 2bp |
| DV-06 | TC, GH | Trang tiêu đề đầu và cuối sách: nội dung bên dưới bắt đầu ở 100.73, **mượn từ trang mục lục**, có cảnh báo một lần. Chữ "TOPIC" dọc dàn bằng font thay thế, mực trong sai số 0.5bp nhưng hình chữ khác. Số câu investigation hai chữ số lùi trái để cách nội dung 1.5bp (tự chọn). Khoảng quanh tiêu đề bước chỉ có 6 mẫu ở một phần |

## VI.2 M4 (Exercise, bảng, hộp, Callouts)

| Mã | Loại | Nội dung |
|---|---|---|
| DV-07 | KH | Lưới ý tự dựng thay cho gói `tasks`, để số câu và nhãn Exercise chung dòng với hàng ý đầu. Mỗi `\task` phải viết trực tiếp trong `parts` (giấu trong lệnh riêng thì báo lỗi); `\verb` không dùng được. Class vẫn nạp `tasks`. Hàng có phân số cách đáy hàng trên 3bp (tự chọn); hai hàng phân số liền nhau cách khoảng 17 |
| DV-08 | KH, GH | "(cont)" quyết định bằng Lua lúc đẩy trang, thay cho `.aux` và hai lượt. **Chưa thử** câu dài bị ngắt giữa đoạn văn |
| DV-09 | KH, GH | Sửa lệnh vẽ chấm của M1: số bước = `floor(S/2w + 0.501)`; phần 0.001 chống sai số `sp` phá ca hoà .5 (ca cạnh ô 27bp bị thiếu một chấm). Bảng rộng quá khung chữ có cảnh báo nhưng **chưa thử**; bảng không tự ngắt trang. Khoảng sau bảng (16) và sau Exercise (20.5, một mẫu) kém chắc |
| DV-10 | KH, GH | Worked example **không dùng `tcolorbox`**: hai thanh và văn bản thường. Một ví dụ con dài hơn một trang sẽ tràn. Không đặt được assessment trong hộp khác (báo lỗi) |
| DV-11 | TC | **SHD-04 đo từ ảnh render** (ES): mũi tên lệch (−2, −2), nhoè 4.1, khớp ra độ đục 0.27 nhưng **dùng 0.30**; "?" lệch (−2.85, +3), nhoè 6.8, độ đục 0.30. Bán kính dựng bóng 9.4 và 9. **WL-31 đóng** theo số đo này. Mảng tối bên trong đĩa "?" **chưa dựng** |
| DV-12 | KH, TC | Phần vẽ icon tách sang `igm-icons.sty` vì `igm-boxes.sty` vượt 350 dòng. Mũi tên là hình tự vẽ theo khung đo; "?" là glyph font thay thế co theo khung, dáng khác mẫu |
| DV-13 | TC | Assessment: khoảng trước giữa trang 18 (ES), sau hộp 18 (H), đỉnh mảnh ở trang sau 8 (H); đáy hộp cách dòng cuối 8.74 (một mẫu). Hộp đứng ngay sau khối chương có đỉnh 127.91, suy từ điểm bắt đầu đường lề (không có mẫu đã đo) |
| DV-14 | TC | **Lời Callout không tính vào đường lề** Core/Extended; đường lề giống nhau khi bật và tắt Callouts |
| DV-15 | GH | Callouts: đường có thể gạch ngang chữ thân (chỉnh `bend`, `tip`); đích nằm phía trên thì đường cắt qua chính lời (dùng `tail`); cảnh báo chồng chữ chỉ xét giữa các lời Callout, không xét nhãn Exercise trong cột lề; Comic Neue thiếu phần lớn chữ tiếng Việt (ADR-28). Mặc định vị trí lời và hai đầu đường là T1, T4 (tự chọn, đã duyệt) |
| DV-16 | KH | Bộ test M1 đổi theo vai trò chữ mới: số vai trò 43 → 45 (M3-C); ca "vai trò Callout bị chặn" thay bằng "vai trò không tồn tại bị từ chối" (M4-C) |

## VI.3 M5 (trang đôi Topic, hình)

| Mã | Loại | Nội dung |
|---|---|---|
| DV-17 | KH | `igm-opener` chia bốn file (`.sty`, `-panel`, `-text`, `-draw`): một file dài 748 dòng, vượt trần 350. Class chỉ nạp `igm-figures` và `igm-opener` |
| DV-18 | KH | Tên chương trong panel lấy từ `\chapter` qua `.aux` (CF-05), nên **cần hai lượt**. `igm-opener-panel.sty` bọc lệnh nội bộ `\__igm_mark_chapter:nn` của `igm-chapter` mà không sửa file đó. Tham số tuỳ chọn của `\panelchapter` ghi đè tên; số chương đếm tiếp từ chương hiện tại. `topicopener` đã gọi `\topic`; không viết cả hai |
| DV-19 | KH, GH | MATH-04: `igm-opener-text.sty` khai cỡ chỉ số cho **mọi công thức cỡ 8.5bp** trong tài liệu. Công thức: cỡ 5.7, nâng đo 3.06 (mẫu ≈2.8, trong dung sai 0.3). Chỉ số dạng chữ: 5.7, nâng 2.75 |
| DV-20 | TC | Thẻ: số dòng hẹp tự tính (dòng hẹp khi baseline cao hơn baseline caption cuối + 10; kiểm trên trang test, quy tắc khớp chỗ đổi bề rộng ở mẫu T3), khoá `narrow` ghi đè. Khe chữ–chân dung 7.2 (ES, khe nhỏ nhất của T1). Đệm đáy mặc định 6.77. Chân dung mặc định lấy cỡ và vị trí của T1; sách đặt tay từng ảnh. Trần đáy để cảnh báo: 645.32 (đáy thẻ sâu nhất đo được); dung sai làm tròn 0.1 **FIX-01 (DV-43):** cuối dòng trong thẻ có giới hạn co giãn |
| DV-21 | TC | Hình lề: mặc định mép phải tại L+96, **đỉnh ngang đầu chữ hoa** của dòng mốc (6.62 trên baseline, ES), khoá `shift`, `x`. Ba mẫu đo được **không theo một quy tắc dọc** (CMP-27 trong CHECKPOINT), và mặc định không khớp mẫu nào. `\marginfig` phải đặt ngay trước đoạn hoặc tiêu đề, hoặc ở đầu đoạn |
| DV-22 | TC | `questionfigure`: trước lưới 6, hình → chú thích 12, giữa hai hàng 12 (cả ba **H, chưa đo**). Khung giữ chỗ khi thiếu ảnh: nét 0.5, tỷ lệ cao/rộng 0.75 nếu không cho `height` (H) |
| DV-23 | CD, GH | Stress-test 1: **tám** panel kiểm theo CMP-10; panel thứ chín kiểm cỡ tự động (cao 236.45; số đo CMP-10 của Topic 9 là 294.28, **chưa dựng theo số đó**). Test dùng nội dung bịa và ảnh giữ chỗ tự tạo (ADR-23); so với trang mẫu 2–3 mới bằng mắt, trang 248–249 chưa so bằng mắt. Chữ Cursor trong thẻ trông nhạt hơn Courier Std |

## VI.4 M6 (Mục lục, Index)

| Mã | Loại | Nội dung |
|---|---|---|
| DV-24 | KH | M6 làm hai lượt. `igm-toc` chia hai file (`.sty`, `-page.sty`): một file dài 383 dòng, vượt trần 350. Lượt A có `expected/m6a.json`, `run_m6a.py` riêng. Hai lượt chung file test, nên bộ M6-A cũng biên dịch phần Index |
| DV-25 | KH | Mục lục **tự chia trang**: gom mọi dòng rồi đặt đúng baseline; không dùng bộ ngắt trang của TeX và không cần `\lineskiplimit=-\maxdimen`. 39 + 19 baseline của hai trang mẫu trùng (sai lệch lớn nhất 0.000); 4 chuỗi hiệu chuẩn của Mục lục lệch dưới 0.4% |
| DV-26 | TC, GH | `\tocfront`, `\tocback` có số trang nhập tay: ghi thẳng `\contentsline` **đúng định dạng 4 tham số của M3**, vì `\addcontentsline` luôn lấy trang hiện tại. Những dòng đó **không có liên kết** khi `links=true`. Để trống số trang thì lấy trang hiện tại |
| DV-27 | TC, GH | Khối Topic giữ trên một trang (CMP-03 vẫn là H). Khối dài hơn trang thì cảnh báo và chia giữa hai dòng; **không chống dòng lẻ loi** (ca thử: đúng một dòng chương sang trang sau) |
| DV-28 | TC, GH | Chừa 12 trước số trang khi tên phải xuống dòng (H), mỗi mục như vậy một cảnh báo (ADR-24). Dùng 649.74 làm đáy cho **mọi** trang, dù chỉ đo được ở trang mở (ES). Cặp dòng không có trong mẫu: dòng chương đứng ngay sau mục đầu sách, và mục đầu sách đứng sau một dòng không phải mục đầu sách, dùng 21; hai mục cuối sách liền nhau dùng 13. Không ép trang mở Mục lục sang trang lẻ; đầu trang tiếp ở trang lẻ chưa có mẫu (ADR-12) |
| DV-29 | KH | Index **tự chia cột**, không dùng `multicols` (class vẫn nạp gói này). Mỗi mục cùng các dòng gãy, và chữ cái đầu nhóm nếu có, là một khối không tách |
| DV-30 | TC, CD | Quy tắc sắp: **chữ trong ngoặc đơn không tính** (quy tắc mới, đặc tả cũ không có). Từ bỏ qua ở đầu mục con là token `of in a an the between at by with from within`; `on`, `to`, `for`, `and` không có bằng chứng nên không đưa vào. Chạy trên 6 trang mẫu: mục chính lệch 1/385 cặp liền kề (sách gõ "relfex" thay vì "reflex"), mục con 243/243 cặp. **Không phải kiểm chứng độc lập:** quy tắc ngoặc và danh sách giới từ rút ra từ chính 6 trang này. **WL-35 còn mở** |
| DV-31 | TC | **Không tự gộp trang liền nhau** thành khoảng: mẫu in "10, 11" bên cạnh "5–6". Khoảng trang chỉ có qua `range=begin` và `range=end`; chỉ số cuối được rút gọn theo MIC-16. Không tạo khoảng giữa số La Mã và Ả Rập |
| DV-32 | GH | `\idx` ghi tham số **nguyên văn**: macro không được bung lúc ghi (vòng lặp phải bung trước khi gọi). Lệnh `\index` chuẩn làm bước Lua báo lỗi. Tối đa 2 cấp. `see also` đặt dưới mục con không được in (có cảnh báo). Chữ Latin có dấu thường gặp được xếp như chữ gốc; tiếng Việt và chữ ngoài bảng cần `sort=` (có cảnh báo) |
| DV-33 | TC | Trang cuối cân cột bằng chia đôi giới hạn 16 lần; dung sai đáy cột 0.1. Trang mở: 98.15 / 95.2 áp theo **loại dòng đầu** cho cả ba cột, đáy 647.22 cho cả ba cột (ER-19 trong CHECKPOINT). Không ép Index sang trang chẵn. `\tocback` không tự chạy: đặt `\tocback{Index}{}` ngay trước `\printbookindex` (đã thử: đúng số trang, không thêm trang trắng) |
| DV-34 | CD | **Không đạt mục tiêu ±1% (IV.1):** tiêu đề "Index" rộng **1.042** lần mẫu. Vai trò TYP-CH còn đặt "Contents" (0.997), một hệ số không phục vụ được cả hai. Bộ test ghi thành sai lệch đã biết: kiểm rằng tỷ lệ vẫn là 1.042, **không** kiểm ±1% cho chuỗi này **Đã chấp nhận ở M7-EX** |
| DV-35 | TC, GH | `latexmkrc` gọi `texlua tools/igm-index.lua` qua `$makeindex`, không cần shell-escape. Class luôn gọi `\makeindex`, nên mọi tài liệu đều sinh `.idx`. Không dùng `latexmk` thì phải chạy script bằng tay |
| DV-36 | CD | Stress-test 4 dùng dữ liệu tổng hợp (8 trang Index). Mục lục và Index **chưa thử ở `mode=print`**. Liên kết: Mục lục chỉ kiểm đích ở các dòng chương của khối thử dài; Index chỉ kiểm chữ không đổi vị trí khi `links=true`, **không kiểm liên kết** **Cập nhật M7:** Mục lục và Index ở `mode=print` đã được kiểm trong ma trận option của sách tổng hợp (cùng vị trí theo trim) |

## VI.5 M7 (tích hợp, đối chiếu)

| Mã | Loại | Nội dung |
|---|---|---|
| DV-37 | KH, GH | **Replica dùng chữ tự đặt**, không dùng chuỗi của mẫu như III-M7 yêu cầu: làm vậy là sao lại phần lớn nội dung của một sách thương mại. Hệ quả: **điểm ngắt dòng không so được**; `visual_diff.py` chỉ ghép được chữ trùng chuỗi, nên bảng sai lệch lấy từ `replica_compare.py`, so **phần tử trang** (vị trí, cỡ, màu) |
| DV-38 | KH | Thêm module `igm-compat.sty` thay vì chỉ sửa module cũ. Bốn lỗi, mỗi lỗi có mục kiểm tái hiện: bookmark gần như phẳng khi `links=true`; Topic thứ 10 báo lỗi khó hiểu (sửa trong `igm-chapter.sty`); gói xung đột không có thông báo và `amssymb` dừng với lỗi không rõ; đổi lề trong preamble không có thông báo. Không thêm lệnh công khai |
| DV-39 | TC | Class đánh phiên bản **1.0**. M7 thêm hai mục kiểm token so với bảng của **CHECKPOINT mới nhất** (27 màu; cỡ, leading, tracking của 43 vai trò chữ) và kiểm rằng lệnh nêu trong README có trong module |
| DV-40 | CD, GH | **Chưa đối chiếu:** folio 549 (replica Index chỉ ra 544–548); Callouts folio 112; toán ở 600dpi; nhịp dòng, bộ đếm, hộp, bảng, hình chồng lên chính trang mẫu 4–12 (chỉ đo trên trang test). Thứ tự Core/Extended ở folio 19, 23, 48 **do soạn tay**, nên số đoạn đúng chỉ chứng tỏ cơ chế vẽ đúng điều được yêu cầu. 28 ảnh chồng đã xuất (ngoài dự án), **mới xem hai ảnh**. Ma trận option với `draft` chỉ so chữ. Profile `licensed` **chưa thử**. Vùng cắt ảnh nền (M0-BLEED) không có trong bộ test |
| DV-41 | CD | Ba chuỗi hiệu chuẩn quá 1%: "Index" +4.20% (TYP-CH), tiêu đề panel −1.21% và +1.21% (TYP-OP-TITLE). Hai chuỗi panel đã khai từ M1 nhưng không được nhắc lại cho đến M7. **Đã được chấp nhận** (M7-EX); hai ID vẫn "không đạt" |
| DV-42 | TC, CD | Ma trận 328 ID: **192 đạt, 54 đạt một phần, 6 không đạt, 76 không kiểm được** (54 trong số 76 là WL và ER, không phải yêu cầu dựng). Trạng thái do người thi công **gán tay**, chưa có người thứ hai rà. Sáu ID không đạt: COL-08, MATH-10 (theo ADR-17), CMP-38 (theo P8), TYP-CH, TYP-OP-TITLE (M7-EX), và **MATH-01: chưa dựng, chưa có quyết định** |

## VI.6 FIX-01: hai lỗi tìm thấy khi làm ví dụ (sau M7)

Cả hai được phát hiện khi dựng `examples/example_01_2026-11-28_full-package-showcase/`; **không bộ test nào của M1 → M7 bắt được**. Bài kiểm tái hiện được viết và chạy **trước khi sửa** (`tests/test-fix01-lines-anchor.tex`, `tests/run_fix01.py`): trên mã cũ đạt 5/10, sau khi sửa đạt 10/10.

| Mã | Loại | Nội dung |
|---|---|---|
| DV-43 | TC | **Lỗi:** trong thẻ lịch sử có chân dung, một dòng có thể bị ngắt rất sớm (trên chữ thử: bỏ trống tới 271 trên bề rộng ≈306). Nguyên nhân theo **suy luận** (lỗi hết khi giới hạn độ co giãn; cơ chế bên trong TeX không được truy vết): `\parshape` đi cùng cuối dòng co giãn vô hạn khiến nhiều cách ngắt có cùng chi phí. **Sửa** (`igm-opener-text.sty`): `\rightskip` co giãn tối đa **54** (`card/ragged-stretch`, H), `\tolerance` **9999** (`card/tolerance`, H), tắt báo underfull trong thẻ. Đã đo trên chữ thử: ô lưới ý và dòng chương trên panel (dùng `\hangindent`) **không bị**, không sửa. Thân bài được thử riêng khi làm ví dụ (37 đoạn từ hai dòng, chỉ xét dòng đầu): không đoạn nào bị. **Hệ quả:** thẻ có chân dung có thể xuống dòng khác trước |
| DV-44 | KH, GH | **Lỗi:** `\calloutanchor` viết giữa hai đoạn đánh dấu khoảng trống phía trên chữ (lệch ≈16). **Sửa** (`igm-callout.sty`): trong vertical mode, mốc được giữ lại và đặt khi dòng kế tiếp bắt đầu, kể cả dòng tiêu đề mục; chữ của `\callout` không nhận mốc đang chờ. Mốc không có chữ nào theo sau phát cảnh báo ở cuối tài liệu: **đường này chưa được chạy thử**. Mốc trước tiêu đề mục cũng **chưa có mục kiểm**. Không đổi tên lệnh |
| DV-45 | TC | Sau khi sửa, chạy lại cả 14 bộ: một mục của M5 (MATH-04 trong thẻ) trượt vì tìm dòng tham chiếu theo chữ đầu dòng, mà cách ngắt dòng đã đổi. Đã đổi sang tìm theo vị trí chỉ số trên; **giá trị kỳ vọng và dung sai giữ nguyên**. Kết quả: 13 bộ còn lại đạt đủ ở lượt chạy đầu (M1 40, M2-A 90, M2-B 51, M3-A 60, M3-B 79, M3-C 71, M4-A 95, M4 75, M4-C 141, M6-A 33, M6-B 36, M7 42, FIX-01 10), M5 đạt 105/105 sau khi sửa bài kiểm. `QA-report.md` được sinh ở M7 và **không được sinh lại** |

## VI.7 Việc chưa chốt

Các mục sau **chưa có quyết định**; mã đang giữ hiện trạng.

- **WL-34** (DV-03): điều kiện dùng vạch 0.22.
- **`\tighten`**: có trong kế hoạch API cũ, chưa dựng. ADR-04 vẫn dự kiến chỉ dùng trong file test.
- **Giá trị H và TC** ở DV-01, 07, 13, 22, 28: chưa đối chiếu được với mẫu.
- **Panel Topic 9** (DV-23): chưa kiểm theo số CMP-10.
- **WL-35** (DV-30): quy tắc sắp mục con chưa được kiểm trên dữ liệu độc lập; chưa có trang sách sau 549.
- **MATH-01** (DV-42): khoảng quanh toán tử trong công thức ở Syllabus chưa dựng.
- **Vị trí tiêu đề hai dòng:** CHECKPOINT v12 ghi sách đặt tay (ER-20). Class giữ 85.88; chưa có khoá chỉnh theo trang.
- **Chưa thử** (DV-40): profile `licensed`; M0-BLEED trong bộ test; folio 549 và 112; toán ở 600dpi; xem hết ảnh chồng.

---

# PHỤ LỤC A: MA TRẬN TRUY VẾT ĐẦY ĐỦ

**328 ID** (319 + HR-26, ER-14 từ S1 + TYP-INV-NUM, RHY-10, CF-35, CF-36, ER-15, ER-16 từ S2 + HR-27 từ S3). Cột mô tả được rút ngắn tự động; **thông số đầy đủ nằm ở dòng cùng ID trong CHECKPOINT**. "M1 (dùng Mx)": token định nghĩa ở M1, hoàn thiện hiển thị ở Mx.

### A. Geometry

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| GEO-01 | Trim 189 × 246mm (535.75 × 697.32); bleed 3mm (8.50). Dấu cắt dài 15,… | [EXACT] | igm-layout | geometry + thuộc tính TrimBox | M2 |
| GEO-02 | `twoside`; inner 56.00, outer 59.75, textwidth 420 (148.17mm) | [EXACT] | igm-layout | geometry twoside | M2 |
| GEO-03 | Cột TOC: X0 = 0; X-TL mép phải 90; X-TT 102; X-C 108; X-CT 168; X-PN… | [EXACT] [ESTIMATED] | igm-toc | hộp rộng cố định, neo baseline | M6 |
| GEO-04 | TOC: tiêu đề 57.73; dòng đầu 100.73 (mở) / 85.63 (tiếp); head 44.37;… | [EXACT] | igm-toc | hộp rộng cố định, neo baseline | M6 |
| GEO-05 | Trang đôi mở Topic: panel trên trang chẵn, đỉnh 76.5; Syllabus ngắt… | [EXACT] | igm-opener | TikZ overlay | M5 |
| GEO-06 | Thân chương, cả hai loại trang: cột lề L → L+96 (luôn bên trái); khe… | [EXACT] | igm-layout | geometry, topskip, macro cột | M2 |
| GEO-07 | Mở chương: số và dòng cuối tiêu đề baseline 85.88; mục đầu 140.93 (chữ thân: 135.06, CF-36) | [EXACT] [ESTIMATED] | igm-chapter | neo baseline tuyệt đối | M3 |
| GEO-08 | Thân chương: khung 74.0 → 645.0 (ES). Baseline đầu: 81.15 (10bp),… | [EXACT] [ESTIMATED] | igm-layout | geometry, topskip, macro cột | M2 |
| GEO-09 | Index: 3 cột tại L+0, L+144, L+288; rộng 132, khe 12 | [EXACT] [ESTIMATED] | igm-index | tự chia cột, neo baseline (DV-29) | M6 |
| GEO-10 | Index: trang tiếp baseline đầu 43.3 (9bp) hoặc 46.25 (13bp), tối đa… | [QĐ] [EXACT] | igm-index | tự chia cột, neo baseline (DV-29) | M6 |

### A. Sản xuất in

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| M0-BLEED | Ảnh nền trang đôi: clip trim + 3mm trên, dưới, ngoài; gáy không bleed | [EXACT] | igm-layout | pdfvariable pageattr, clip | M2 |
| M0-GROUP | Page group DeviceCMYK có ở các trang P2, P3, P5 và folio 6, 11, 12… | [EXACT] | igm-layout | pdfvariable pageattr, clip | M2 |

### A. Nhịp dọc

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| RHY-01 | TOC, cơ sở 13: mục đầu sách→TOPIC 21; TOPIC→con 16; con→con 13;… | [EXACT] | igm-toc | khoảng theo baseline | M6 |
| RHY-02 | Panel (y): TOPIC 132.35; kẻ 145.35; tên 196.35; kẻ 223.35; "Contents"… | [EXACT] | igm-opener | khoảng theo baseline | M5 |
| RHY-03 | Syllabus: đỉnh path→"Syllabus" 11.0; →kẻ 14.49; kẻ→mã đầu 11.5;… | [EXACT] | igm-opener | khoảng theo baseline | M5 |
| RHY-04 | Thẻ lịch sử: đỉnh→tiêu đề 12.87; →thân 13; leading 10; đoạn 16; đệm… | [EXACT] | igm-opener | khoảng theo baseline | M5 |
| RHY-05 | Thân: 12; đoạn 18; trước tiêu đề mục 26; sau 16; trước và sau bullet… | [EXACT] | igm-text | baselineskip, parskip, vadjust | M3 |
| RHY-06 | Exercise: trước 23.0 (có 22.67, 25.83, 28.34 sau dòng phân số);… | [EXACT] | igm-exercise | tasks/enumitem key | M4 |
| RHY-07 | Worked example: trước thanh 18 (sau hình ≈16.8); tâm thanh→dòng đầu… | [EXACT] | igm-boxes | tcolorbox key | M4 |
| RHY-08 | Assessment: tiêu đề→câu 1 22.0; leading 11; câu ≈17; hàng ý 11–18 | [EXACT] | igm-boxes | tcolorbox key | M4 |
| RHY-09 | Index: 11.0; trước chữ cái đầu nhóm 21; sau 14 | [EXACT] | igm-index | khoảng theo baseline | M6 |
| RHY-10 | Nhịp trong investigation (mục, câu hỏi, tiêu đề bước) | [EXACT] [ESTIMATED] | igm-investigation | khoảng theo baseline | M3-C |

### A. Màu

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| COL-01 | ink — `#000000` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M2–M7) |
| COL-02 | paper — `#FFFFFF` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M2–M7) |
| COL-03 | neutralGrey — `#6F7070` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M2·M6) |
| COL-04 | sylAccent — `#EE6300` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M5) |
| COL-05 | sylPaper — `#FFFDE1` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M5) |
| COL-06 | histInk — `#004E9E` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M5) |
| COL-07 | marginCore — `#008BD1` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M2-B) |
| COL-08 | mathObjInk — `#12120D` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M3) |
| COL-09 | exPurple — `#4F4193` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-10 | weBlue — `#6C99CE` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-11 | weIcon — `#B4007E` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-12 | saRed — `#E7000E` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-13 | saGold — `#FCC45A` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-14 | tblDot — `#00A1E5` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-15 | tblCream — `#FFFEEB` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-16 | tblHead — `#DCF1FC` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-17 | cặp màu hình — 8 cặp viền/nền | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M5) |
| COL-18 | marginExt — `#A34894` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M2-B) |
| COL-T1 | 1 Number | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T2 | 2 Algebra and graphs | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T3 | 3 Coordinate geometry | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T4 | 4 Geometry | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T5 | 5 Mensuration | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T6 | 6 Trigonometry | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T7 | 7 Vectors and transformations | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T8 | 8 Probability | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T9 | 9 Statistics | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |

### A. Gradient

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| GRD-01 | Gradient assessment, 11 mốc | [EXACT] | igm-tokens + igm-draw | pgfdeclarehorizontalshading | M1 (dùng M4) |

### A. Kiểu chữ

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| TYP-BODY | Times Ten Roman 10/12; `parindent` 0; `parskip` 6; ragged right;… | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M3) |
| TYP-BULLET | DIN Black 11 `•` — Dấu đầu dòng | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M3) |
| TYP-CALLOUT | ZemkeHand ITC Std 12, leading 13 — Callouts | [EXACT] | igm-fonts + igm-callout | fontspec; substitute = Comic Neue Regular (ADR-28) | M1 (khai báo) · M4-C |
| TYP-CAP | DIN Regular Italic 9/11 — Caption chân dung | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-CH | DIN Light 27 — "Contents", "Index", tiêu đề chương | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M3·M6) |
| TYP-CH-NUM | DIN Bold 60 — Số chương | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M3) |
| TYP-EX-BODY | Times Ten 9.5/11 — Bài tập, assessment | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |
| TYP-EX-LABEL | DIN Regular Italic 12 — "Exercise c.k" | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |
| TYP-EX-NUM | DIN Bold 9.5 — Số câu, chữ ý | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |
| TYP-INV-NUM | DIN Bold 11 — số câu, chữ ý trong investigation | [EXACT] | igm-fonts + igm-tokens | \IgmFont | M3-C |
| TYP-FIG | DIN Regular 9/11; nhãn hình lề Frutiger Light 8 — Hình | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-FOLIO | DIN Medium 8 — Folio | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M2) |
| TYP-HIS-BODY | Courier Std 8.5/10 (Oblique cho tên sách), trk −20 — Thân thẻ | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-HIS-HEAD | Courier Std Bold 16 — Tiêu đề thẻ | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-HIS-SC | CourierStd-SC700 5.95 — Small caps giả | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-IDX-ENTRY | DIN Regular 9/11; khoảng trắng 2.241 — Mục Index | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-IDX-LETTER | DIN Regular 13 — Chữ cái đầu nhóm | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-IDX-SIDE | DIN Regular Italic 10, xoay — "Index" bên mép | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M2) |
| TYP-IDX-XREF | DIN Regular Italic 9 — *see also* | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-KEY | Times Ten Bold 10 — Thuật ngữ | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M3) |
| TYP-MATH | Biến: Times Ten Italic. Toán tử: Symbol. Phân số: Times Ten 8. Tập… | [EXACT] | igm-fonts + igm-math | unicode-math | M1·M3 |
| TYP-OP-CHLABEL | DIN Bold 11/16 — Nhãn chương trên panel | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-OP-CHTITLE | DIN Medium 11/16 — Tên chương và mã trên panel | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-OP-HEAD | DIN Bold 18 — "Contents" trên panel | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-OP-TITLE | DIN Bold 36 — `TOPIC n`, tên Topic trên panel | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-RH-R | DIN Regular Italic 10 — Head thân, trang lẻ | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M2) |
| TYP-RH-V | DIN Black 10, hoa — Head thân, trang chẵn | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M2) |
| TYP-RUNHEAD | DIN Black 10, hoa — Head "CONTENTS" | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M2·M6) |
| TYP-SA-TITLE | DIN Bold 14 — Tiêu đề assessment | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |
| TYP-SEC | DIN Regular 16 — Tiêu đề mục | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M3) |
| TYP-SUMMARY | Times Ten Italic 10 — "In summary:" | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M3) |
| TYP-SYL-BODY | Times Ten 8.5/10, trk −20; co cục bộ −35, −55, −75 — Syllabus | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-SYL-CODE | DIN Bold 8.5, trk −20 — Mã `E1.x` | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-SYL-HEAD | DIN Bold 9 — "Syllabus" | [EXACT] [ESTIMATED] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-TBL | Dữ liệu Times Ten 9; đầu cột DIN Bold 9; biến Times Ten Bold Italic… | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |
| TYP-TOC-CLABEL | DIN Bold 11 — `Chapter n`, `Topic n` | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-TOC-CTITLE | Officina Sans Book 11 — Tên chương và số trang | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-TOC-FRONT | Officina Sans Bold 11 — Mục đầu sách và số; chữ "Index" | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-TOC-TITLE | Bí danh của TYP-CH (ER-06) | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-TOC-TLABEL | DIN Bold 14 — `TOPIC n` | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-TOC-TTITLE | DIN Regular 14 — Tên Topic và số trang | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-WE-BODY | Times Ten 9/11 — Thân Worked example | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |
| TYP-WE-LETTER | DIN Bold 9 — a, b, c | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |
| TYP-WE-TITLE | DIN Medium 14 — Tiêu đề Worked example | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |

### A. Nét

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| STR-01 | Đường chấm running head (TOC, thân) | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M2·M6) |
| STR-02 | Hai đường panel Topic | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M5) |
| STR-03 | Dưới "Syllabus" | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M5) |
| STR-04 | Viền Syllabus (liền) | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M5) |
| STR-05 | Đường chấm lề chương | [QĐ] | igm-draw + igm-coverage | TikZ, fpeval theo đoạn | M1 (dùng M2-B) |
| STR-06 | Gạch nhãn Exercise | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M4) |
| STR-07 | Viền bảng: trắng liền 1 + chấm 1 | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M4) |
| STR-08 | Thanh đầu Worked example (liền) | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M4) |
| STR-09 | Thanh cuối Worked example (liền) | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M4) |
| STR-10 | Viền assessment | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M4) |
| STR-11 | Thanh tiêu đề assessment | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M4) |
| STR-12 | Đường chấm bên Index | [QĐ] | igm-draw | TikZ, fpeval | M1 (dùng M2) |

### A. Hình

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| SHP-01 | Tab folio | [EXACT] | igm-draw | đa giác TikZ | M1 (dùng M2) |
| SHP-02 | Vát 8mm | [EXACT] | igm-draw | đa giác TikZ | M1 (dùng M3·M5) |
| SHP-03 | Vát 12 | [EXACT] | igm-draw | đa giác TikZ | M1 (dùng M4·M5) |
| SHP-04 | Hình tròn icon | [EXACT] | igm-draw | đa giác TikZ | M1 (dùng M4) |
| SHP-05 | Vát nhỏ | [EXACT] | igm-draw | đa giác TikZ | M1 (dùng M2) |

### A. Bóng

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| SHD-01 | Panel Topic: 40%, lệch +5.7, +5.65 | [EXACT] [ESTIMATED] | igm-draw | fading + multiply (ADR-11) | M1 (dùng M5) |
| SHD-02 | Thẻ lịch sử: 46%, lệch +1.9, +2.2 | [EXACT] [ESTIMATED] | igm-draw | fading + multiply (ADR-11) | M1 (dùng M5) |
| SHD-03 | Khối số chương: 40%, lệch +4.0, +4.0 | [EXACT] [ESTIMATED] | igm-draw | fading + multiply (ADR-11) | M1 (dùng M3) |
| SHD-04 | Icon: 30% (+75% ở "?"); lệch và nhoè đo ở M4-B | [EXACT] [ESTIMATED] | igm-draw | fading + multiply (ADR-11) | M1 (dùng M4 (đo + dùng)) |
| SHD-05 | Khối bên Index, trang chẵn: 40%, lệch +1.4, +1.4 | [QĐ] [EXACT] | igm-draw | fading + multiply (ADR-11) | M1 (dùng M2) |
| SHD-06 | Khối bên Index, trang lẻ: 40%, lệch −1.4, +1.4 | [QĐ] [EXACT] | igm-draw | fading + multiply (ADR-11) | M1 (dùng M2) |

### A. Thành phần

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| CMP-01 | Tiêu đề lớn không đánh số | [EXACT] | igm-toc | dòng mục lục tự viết | M6 |
| CMP-02 | TOC: mục đầu sách | [EXACT] | igm-toc | dòng mục lục tự viết | M6 |
| CMP-03 | TOC: mục Topic | [EXACT] | igm-toc | dòng mục lục tự viết | M6 |
| CMP-04 | TOC: mục chương | [EXACT] | igm-toc | dòng mục lục tự viết | M6 |
| CMP-05 | TOC: investigation | [EXACT] | igm-toc | dòng mục lục tự viết | M6 |
| CMP-06 | TOC: Index | [EXACT] | igm-toc | dòng mục lục tự viết | M6 |
| CMP-07 | Head trang chẵn | [QĐ] [EXACT] | igm-furniture | hook shipout, LastMark | M2-A |
| CMP-07R | Head trang lẻ | [QĐ] [EXACT] | igm-furniture | hook shipout, LastMark | M2-A |
| CMP-08 | Tab folio chẵn | [EXACT] | igm-furniture | hook shipout, LastMark | M2-A |
| CMP-08R | Tab folio lẻ | [EXACT] | igm-furniture | hook shipout, LastMark | M2-A |
| CMP-09 | Trang đôi mở Topic | [EXACT] | igm-opener | TikZ overlay, parshape, graphicx | M5 |
| CMP-10 | Panel Topic | [EXACT] | igm-opener | TikZ overlay, parshape, graphicx | M5 |
| CMP-11 | Ảnh nền trang đôi | [EXACT] | igm-opener | TikZ overlay, parshape, graphicx | M5 |
| CMP-12 | Syllabus | [EXACT] | igm-opener | TikZ overlay, parshape, graphicx | M5 |
| CMP-13 | Thẻ lịch sử (đủ 9 Topic) | [EXACT] | igm-opener | TikZ overlay, parshape, graphicx | M5 |
| CMP-14 | Chân dung và caption | [EXACT] | igm-opener | TikZ overlay, parshape, graphicx | M5 |
| CMP-15 | Trang mở chương | [EXACT] | igm-chapter | lệnh cấu trúc tự viết | M3 |
| CMP-16 | Khối số chương (không lật gương) | [EXACT] | igm-chapter | lệnh cấu trúc tự viết | M3 |
| CMP-17 | Tiêu đề chương | [EXACT] | igm-chapter | lệnh cấu trúc tự viết | M3 |
| CMP-18 | Tiêu đề mục | [EXACT] | igm-chapter | lệnh cấu trúc tự viết | M3 |
| CMP-19 | Đường lề phân loại nội dung | [QĐ] [EXACT] | igm-coverage (+ .lua) | LuaTeX attribute, pre_shipout_filter (ADR-22) | M2-B |
| CMP-20 | Thuật ngữ in đậm | [EXACT] | igm-text | lệnh ngữ nghĩa | M3 |
| CMP-21 | Nhãn Exercise | [EXACT] | igm-exercise | tasks, llap | M4 |
| CMP-22 | Câu và lưới ý | [EXACT] | igm-exercise | tasks, llap | M4 |
| CMP-23 | Worked example(s) | [EXACT] | igm-boxes | tcolorbox breakable + TikZ | M4 |
| CMP-24 | Student assessment `n` (reset theo chương, 1–4) | [EXACT] | igm-boxes | tcolorbox breakable + TikZ | M4 |
| CMP-25 | Bảng viền chấm | [EXACT] | igm-tables | TikZ theo cạnh ô | M4 |
| CMP-26 | Bullet | [EXACT] | igm-text | enumitem | M3 |
| CMP-27 | Hình lề | [EXACT] | igm-figures | graphicx, hộp tuyệt đối | M5 |
| CMP-28 | Hình trong thân, trong câu, đồ thị | [EXACT] | igm-figures | graphicx, hộp tuyệt đối | M5 |
| CMP-29 | Dòng dẫn nghiêng | [EXACT] | igm-text | lệnh ngữ nghĩa | M3 |
| CMP-30 | Khối bên Index | [QĐ] | igm-furniture | hook shipout, LastMark | M2-A |
| CMP-31 | Nhãn xoay "Index" | [QĐ] [EXACT] | igm-furniture | hook shipout, LastMark | M2-A |
| CMP-32 | Đường chấm bên Index | [QĐ] | igm-furniture | hook shipout, LastMark | M2-A |
| CMP-33 | Mục Index | [EXACT] | igm-index | kiểu đoạn treo | M6 |
| CMP-34 | Chữ cái đầu nhóm | [EXACT] [HYPOTHESIS] | igm-index | kiểu đoạn treo | M6 |
| CMP-35 | *see also* | [EXACT] | igm-index | kiểu đoạn treo | M6 |
| CMP-36 | Callouts: đầu mũi tên và kiểu đường cố định, vị trí đặt tay | [EXACT] [ESTIMATED] | igm-callout | TikZ overlay, vị trí lưu | M4-C |
| CMP-37 | Investigation và ICT | [EXACT] | igm-investigation | lệnh cấu trúc, rotatebox (ADR-27) | M3-C |
| CMP-38 | Trang trắng | [EXACT] [HYPOTHESIS] | igm-furniture | pagestyle igmempty, không chữ (ADR-12) | M2-A |

### A. Toán

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| MATH-01 | Quanh toán tử và quan hệ: khoảng trắng chữ (≈2.13 trong Syllabus… | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-02 | Nhóm định nghĩa tập hợp căn theo `=` (x ≈ L+25.4 trong Syllabus); vế… | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-03 | `{x: x is …}`; thân bài `{0, 1, 2, …}` có khoảng sau phẩy; toạ độ… | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-04 | Chỉ số trên 5.7 trong chữ 8.5 (0.67×); nâng ≈2.7–2.8 | [EXACT] | igm-math (dùng ở igm-opener) | unicode-math | M3·M5 |
| MATH-05 | Trong thẻ lịch sử: biến Times Italic, toán tử Symbol, `sin`, `cos` và… | [EXACT] | igm-math (dùng ở igm-opener) | unicode-math | M3·M5 |
| MATH-06 | Phân số nhỏ: chữ số 8; vạch 0.375; vạch rộng hơn chuỗi ≈0.4; tử… | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-06b | Có thêm vạch 0.22 (và một vạch 0.19); điều kiện dùng chưa rõ | [EXACT] [HYPOTHESIS] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-07 | Hàng đẳng thức: thụt 18 so với cột thân; không căn giữa, không số;… | [EXACT] [ESTIMATED] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-08 | ℕ ℤ ℚ (và ℝ) kiểu nét rỗng, Mathematical Pi Six; rộng ℕ 7.78, ℤ 6.67,… | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-09 | Chấm tuần hoàn: "." cỡ 10, cao 8.66; có dạng hai chấm | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-10 | Dấu căn là path đặc COL-08 (đơn ≈11.4–12.2 × 8.1–8.3); có căn bậc n,… | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-11 | Phân số lồng 3 tầng | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-12 | Ngoặc lớn quanh căn hoặc phân số, cỡ 11.45–11.75, mũ ngoài ngoặc | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-13 | Đẳng thức nhiều dòng căn theo `=`, leading 12, không đánh số | [EXACT] | igm-math | amsmath aligned | M3-A |

### A. Vi chi tiết

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| MIC-01 | Có chữ ghép fi (đã thấy ở Officina) | [EXACT] | igm-fonts | OpenType features | M1 |
| MIC-02 | Tên mục viết kiểu câu | [EXACT] | README (quy tắc biên tập) | không cưỡng chế bằng mã | M3 |
| MIC-03 | Không dấu phẩy Oxford (mẫu TOC) | [EXACT] | README (quy tắc biên tập) | không cưỡng chế bằng mã | M3 |
| MIC-04 | TOC: không dấu câu sau nhãn, tên, số trang | [EXACT] | igm-toc | định dạng dòng; MIC-08 theo dữ liệu | M6 |
| MIC-05 | Số thẳng hàng, bề rộng đều: 5.50 (Officina 11), 7.31 (DIN 14) | [EXACT] | igm-fonts | Numbers=Tabular | M1 |
| MIC-06 | `TOPIC`, `CONTENTS` viết hoa, không giãn chủ đích | [EXACT] [ESTIMATED] | igm-toc | định dạng dòng; MIC-08 theo dữ liệu | M6 |
| MIC-07 | Khoảng trắng Officina Book 11 = 3.256 | [EXACT] | igm-fonts | khoảng từ theo vai trò | M1 |
| MIC-08 | Chính tả Anh-Anh. P1 ghi H; các phần sau có "Recognise", "centre",… | [EXACT] | igm-toc | định dạng dòng; MIC-08 theo dữ liệu | M6 |
| MIC-09 | Nháy đơn ‘ ’; dấu câu nằm ngoài nháy | [EXACT] | igm-text | lệnh trợ giúp ký tự | M3 |
| MIC-10 | `…` là một glyph | [EXACT] | igm-text | lệnh trợ giúp ký tự | M3 |
| MIC-11 | Số + khoảng mảnh U+2009 (≈1.2) + `°C` | [EXACT] [ESTIMATED] | igm-text | lệnh trợ giúp ký tự | M3 |
| MIC-12 | Dấu trừ toán học; tiền âm `−$200` | [EXACT] | igm-text | lệnh trợ giúp ký tự | M3 |
| MIC-13 | Dấu thập phân là chấm; `p.m.`, `e.g.` | [EXACT] | igm-text | lệnh trợ giúp ký tự | M3 |
| MIC-14 | U+2009 cho nhóm số, giờ, đơn vị | [EXACT] | igm-text | lệnh trợ giúp ký tự | M3 |
| MIC-15 | Chỉ số trên không đổi leading | [EXACT] | igm-text | lệnh trợ giúp ký tự | M3 |
| MIC-16 | Khoảng trang rút gọn: `127–8`; hàng 10–19 giữ 2 chữ số: `13–14`,… | [EXACT] | tools/igm-index.lua | sắp xếp, rút gọn | M6 |
| MIC-17 | Index: 3 khoảng trắng giữa thuật ngữ và số trang | [EXACT] | tools/igm-index.lua | sắp xếp, rút gọn | M6 |
| MIC-18 | Xếp theo từng chữ cái, bỏ khoảng trắng, gạch nối, hoa thường | [EXACT] | tools/igm-index.lua | sắp xếp, rút gọn | M6 |
| MIC-19 | Mục con xếp bỏ qua giới từ, mạo từ đầu | [EXACT] [HYPOTHESIS] | tools/igm-index.lua | sắp xếp, rút gọn | M6 |
| MIC-20 | Biến nghiêng trong Index | [EXACT] | igm-index | dữ liệu mục + lệnh | M6 |
| MIC-21 | Ký hiệu trong ngoặc: (∅) (∩) (∪) (π) | [EXACT] | igm-index | dữ liệu mục + lệnh | M6 |
| MIC-22 | En dash cho cặp quan hệ; gạch nối cho từ ghép | [EXACT] | igm-index | dữ liệu mục + lệnh | M6 |
| MIC-23 | Tên người `Họ, Tên` | [EXACT] | igm-index | dữ liệu mục + lệnh | M6 |

### A. Quy tắc ẩn

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| HR-01 | Topic bắt đầu ở trang chẵn | [EXACT] | igm-opener | luật bố cục và test | M5 |
| HR-02 | Mở Topic chiếm trang đôi; chương đầu = trang Topic + 2 | [EXACT] | igm-opener | luật bố cục và test | M5 |
| HR-03 | Chương không `openright` | [EXACT] | igm-chapter | openany; không chỉnh tay trong class | M3 |
| HR-04 | Từ investigation đến Topic kế: 2–4 trang | [EXACT] | (quan sát dữ liệu) | không sinh mã | M6 |
| HR-05 | Mở TOC bỏ cả folio | [EXACT] | igm-furniture | pagestyle | M2 |
| HR-06 | Số trang mục đầu sách xám đậm; số trang Index đen thường | [EXACT] | igm-toc | kiểu dòng; không dựng ký tự ẩn | M6 |
| HR-07 | Trước dòng Index trong TOC: 19 | [EXACT] | igm-toc | kiểu dòng; không dựng ký tự ẩn | M6 |
| HR-08 | Ký tự ẩn trong file mẫu: không tái tạo. Glyph 60bp ở TOC là ô số… | [EXACT] [ESTIMATED] [HYPOTHESIS] | igm-toc | kiểu dòng; không dựng ký tự ẩn | M6 |
| HR-09 | Trang đôi Topic: chẵn mang định danh, lẻ mang nội dung đọc | [EXACT] | igm-opener | luật bố cục và test | M5 |
| HR-10 | Syllabus dài bắt đầu ở đáy trang chẵn; ngắn nằm trọn ở trang lẻ | [EXACT] [HYPOTHESIS] | igm-opener | luật bố cục và test | M5 |
| HR-11 | Khối nội dung theo khung chữ; chỉ ảnh nền và khối trang trí được bleed | [EXACT] | igm-furniture | pagestyle | M2 |
| HR-12 | Đỉnh panel và đỉnh Syllabus trang lẻ = 76.5 | [EXACT] | igm-opener | luật bố cục và test | M5 |
| HR-13 | Mở Topic, mở chương: có folio, không head | [EXACT] | igm-furniture | pagestyle | M2 |
| HR-14 | Cột lề luôn trái; đường lề và tab lật theo mép ngoài | [EXACT] | igm-furniture | pagestyle | M2 |
| HR-15 | Hộp bài tập dùng màu chức năng cố định | [EXACT] | igm-boxes | màu cố định; khối cuối chương | M4 |
| HR-16 | Chương kết bằng 1–4 Student assessment | [EXACT] | igm-boxes | màu cố định; khối cuối chương | M4 |
| HR-17 | Dàn trang có chỉnh tay theo trang | [ESTIMATED] | igm-chapter | openany; không chỉnh tay trong class | M3 |
| HR-18 | Cột Index không mở bằng dòng gãy | [EXACT] [ESTIMATED] | igm-index | tự chia cột (DV-29) | M6 |
| HR-19 | Cột Index được mở bằng mục con, không lặp mục chính | [EXACT] | igm-index | tự chia cột (DV-29) | M6 |
| HR-20 | Trang cuối Index: cột cân gần đúng | [EXACT] [ESTIMATED] | igm-index | tự chia cột (DV-29) | M6 |
| HR-21 | Đáy cột Index trang đầy không bắt buộc thẳng | [EXACT] | igm-index | tự chia cột (DV-29) | M6 |
| HR-22 | Cả 9 Topic có thẻ lịch sử ở trang Topic + 1 | [EXACT] | igm-opener | luật bố cục và test | M5 |
| HR-23 | Index không có running head | [EXACT] | igm-furniture | pagestyle | M2 |
| HR-24 | Màu đường lề mã hoá phạm vi chương trình, có thể đổi giữa trang | [EXACT] | igm-coverage (+ .lua) | LuaTeX attribute, pre_shipout_filter (ADR-22) | M2-B |
| HR-25 | Mỗi Topic kết thúc bằng một phần investigation dùng khuôn mở chương | [EXACT] | igm-investigation | lệnh cấu trúc, rotatebox (ADR-27) | M3-C |
| HR-26 | Mép chấm đầu, cuối của đoạn đường lề trùng đỉnh, đáy mực của khối | [ESTIMATED] | igm-coverage (+ .lua) | độ lùi 2 + đỉnh, đáy khối (ADR-22) | M2-B |
| HR-27 | Mỗi khối lời Callout có đúng một đường dẫn | [EXACT] | igm-callout | một lệnh = một lời + một đường | M4-C |

### A. Global Rules

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| GR-01 | Tiếng Anh; tiêu đề và tên mục viết sentence case | [EXACT] | README | quy tắc biên tập | M3 |
| GR-02 | Đặc tả và LaTeX dùng `bp`; khổ giấy ghi mm | [QĐ] | igm-layout + igm-furniture | lint bp; pagenumbering; pagestyle | M2 |
| GR-03 | Chỉ LuaLaTeX, `fontspec`; XeLaTeX báo lỗi khi nạp class | [QĐ] | igcsebook.cls | iftex (ADR-03) | M1·M7 |
| GR-04 | Phân cấp Topic (1–9) → Chapter (1–37 liên tục) → mục không số | [EXACT] | igm-chapter | bộ đếm | M3 |
| GR-05 | Đầu sách La Mã thường; từ thân đến backmatter số Ả Rập | [EXACT] | igm-layout + igm-furniture | lint bp; pagenumbering; pagestyle | M2 |
| GR-06 | Màu Topic: nhãn TOC; panel, khối số chương, tab, head thân, đường… | [EXACT] | toàn hệ thống | token + QA | M7 |
| GR-07 | DIN: định danh, tiêu đề, nhãn, head, folio, chữ hộp, chữ Index.… | [EXACT] | toàn hệ thống | token + QA | M7 |
| GR-08 | TOC và Index không chấm dẫn, không hộp. Trang mở Topic dùng ảnh,… | [EXACT] | igm-toc + igm-index | không leader | M6 |
| GR-09 | Không tái tạo ký tự ẩn và dòng slug | [QĐ đề xuất] | (không dựng) | loại khỏi mã | M6 |
| GR-10 | Mọi đường chấm theo `N = round(S/2w)`, `p = S/N` | [EXACT] | toàn hệ thống | token + QA | M7 |
| GR-11 | Tracking −20 chỉ cho chữ 8.5bp trong Syllabus (kể cả mã DIN) và thẻ… | [EXACT] | toàn hệ thống | token + QA | M7 |
| GR-12 | Lỗi bản gốc và chỉnh tay: chuẩn hoá. Sao nguyên trạng không phải mặc… | [QĐ] | toàn hệ thống | token + QA | M7 |
| GR-13 | Thân bài ragged right, khoảng từ cố định, không gạch nối | [EXACT] [ESTIMATED] | igm-text | kiểu đoạn ragged | M3 |
| GR-14 | Pagestyle: `empty` (mở TOC); `opener` = CMP-08 (mở Topic, mở chương;… | [EXACT] | igm-layout + igm-furniture | lint bp; pagenumbering; pagestyle | M2 |
| GR-15 | Số: Chapter liên tục; Exercise `chương.k`; câu theo Exercise; ý theo… | [EXACT] | igm-chapter | bộ đếm | M3 |
| GR-16 | Khối ngắt trong cùng trang đôi không lặp tiêu đề | [HYPOTHESIS] | igm-boxes + igm-exercise | khung hở | M4 |
| GR-17 | Chữ chạy cỡ nhỏ ở TOC, Index: ragged right, không chấm dẫn | [EXACT] | igm-toc + igm-index | không leader | M6 |

### A. Mâu thuẫn

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| CF-01 | Màu render khác vector khi trang có group CMYK (nguyên nhân đã xác… | [CONFLICT] ngoài GR-12 | igm-layout | pagegroup (ADR-09) | M2 |
| CF-02 | Vát Syllabus mảnh nối 12 × 8.77 | [CONFLICT] → [QĐ] đã duyệt | igm-opener | SHP-03 12×12 | M5 |
| CF-03 | Kích thước panel Topic không theo công thức | [CONFLICT] → [QĐ] đã duyệt | igm-opener | key panel (ADR-14) | M5 |
| CF-04 | "Chapter 9" sai độ đậm | [CONFLICT] → [QĐ] đã duyệt | igm-opener | nhãn đậm trọn | M5 |
| CF-05 | "Straight-line" (panel) so với "Straight line" (TOC) | [CONFLICT] → [QĐ] đã duyệt | igm-chapter | một nguồn tên, cho ghi đè | M3·M5 |
| CF-06 | Đáy thẻ lịch sử 637.16 / 645.02 | [CONFLICT] → [QĐ] đã duyệt | igm-opener | key đáy thẻ | M5 |
| CF-07 | `√2` cỡ 9; dấu `)` sai font; dấu trừ làm gạch giữa hai năm; BCE và CE | [CONFLICT] → [QĐ] đã duyệt | igm-math + igm-opener | sqrt, en dash | M3·M5 |
| CF-08 | Tracking thân 0, hộp −20 | [CONFLICT] ngoài GR-12 | igm-fonts | tracking theo vai trò | M1 |
| CF-09 | Đính chính: mã Syllabus −20 | [CONFLICT] ngoài GR-12 | igm-fonts | syl-code −20 | M1 |
| CF-10 | Bóng lệch 4.0 và 5.7 | [CONFLICT] ngoài GR-12 | igm-draw | token bóng riêng | M1 |
| CF-11 | TYP-CH hai vị trí | [CONFLICT] ngoài GR-12 | igm-chapter + igm-toc | hai khuôn đặt | M3·M6 |
| CF-12 | Vạch phân số cao 3.86 (inline) và 2.2–2.8 (display); màu `#12120D` | [CONFLICT] → [QĐ] đã duyệt | igm-math | trục 2.5 | M3 |
| CF-13 | Bác bỏ đáy chữ 645.0 | [CONFLICT] ngoài GR-12 | igm-layout | enlargethispage (ADR-07) | M2 |
| CF-14 | Leading dòng toán 11.71–15 | [CONFLICT] → [QĐ] đã duyệt | igm-math | leading thêm tự tính | M3 |
| CF-15 | Sau Exercise đến tiêu đề 23–28.5 | [CONFLICT] → [QĐ] đã duyệt | igm-exercise | glue co được | M4 |
| CF-16 | Tiêu đề Worked example Medium, assessment Bold | [CONFLICT] ngoài GR-12 | igm-fonts | hai token | M1 |
| CF-17 | Head chẵn và lẻ lệch 0.24 | [CONFLICT] → [QĐ] đã duyệt | igm-furniture | y 44.3/52.3 | M2 |
| CF-18 | Đường lề không đối xứng gương | [CONFLICT] → [QĐ] đã duyệt | igm-coverage | đối xứng | M2-B |
| CF-19 | "(cont)" lúc có lúc không | [CONFLICT] ngoài GR-12 | igm-exercise | ADR-16 | M4 |
| CF-20 | Gạch "(cont)" co theo nhãn | [CONFLICT] → [QĐ] đã duyệt | igm-exercise | gạch cố định | M4 |
| CF-21 | "1." thừa dấu chấm | [CONFLICT] → [QĐ] đã duyệt | igm-exercise | định dạng số | M4 |
| CF-22 | Đệm đầu Worked example 26.5 / 21.0 | [CONFLICT] ngoài GR-12 | igm-boxes | key đệm đầu | M4 |
| CF-23 | Thanh đầu Worked example dài hơn 3 | [CONFLICT] ngoài GR-12 | igm-boxes | giữ thanh nhô | M4 |
| CF-24 | Cột thang thừa số 26.25–27 | [CONFLICT] → [QĐ] đã duyệt | igm-tables | 27+27 | M4 |
| CF-25 | Dấu âm trích ra là gạch nối ở vài chỗ | [CONFLICT] → [QĐ] đã duyệt | igm-text | dấu trừ toán | M3 |
| CF-26 | Cột trang mở Index không thẳng đỉnh | [CONFLICT] → [QĐ] đã duyệt | igm-index | đỉnh cột | M6 |
| CF-27 | Bóng khối Index không đối xứng | [CONFLICT] → [QĐ] đã duyệt | igm-furniture | bóng đối xứng | M2 |
| CF-28 | TOC có head, Index không | [CONFLICT] ngoài GR-12 | igm-furniture | pagestyle igmindex | M2 |
| CF-29 | Khung trang chẵn Index dịch (−0.25, −0.72) | [CONFLICT] → [QĐ] đã duyệt | igm-layout | toạ độ chuẩn | M2 |
| CF-30 | Khối và đường chấm Index không gương | [CONFLICT] → [QĐ] đã duyệt | igm-furniture | đối xứng | M2 |
| CF-31 | In đậm khác lập chỉ mục | [CONFLICT] ngoài GR-12 | igm-text + igm-index | keyterm tách idx | M3·M6 |
| CF-32 | Cả cuốn dùng đường lề trang lẻ chủ yếu x 483.75 (46%; 482.00 chỉ 6%),… | [CONFLICT] ngoài GR-12 | igm-coverage | giữ x 482.00 theo QĐ | M2-B |
| CF-33 | Vị trí thẻ lịch sử khác nhau ở các Topic | [CONFLICT] ngoài GR-12 | igm-opener | key vị trí thẻ | M5 |
| CF-34 | Baseline tiêu đề mở chương và vị trí lệch ở một số trang | [CONFLICT] → [QĐ] đã duyệt | igm-chapter | chuẩn hoá baseline tiêu đề | M3-B |
| CF-35 | Folio 471–473: số câu in màu Topic 1 | [CONFLICT] → chuẩn hoá (GR-12) | igm-investigation | màu Topic | M3-C |
| CF-36 | Chữ ngay sau khối mở: 133.16 → 143.08, không chương nào ở 140.93 | [CONFLICT] → [QĐ] đã duyệt | igm-chapter | 135.06 (ES) | M3-B (sửa) |

### A. Watchlist

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| WL-01 | Giấy phép và biến thể: DIN, Officina Sans, Times Ten, Courier Std,… | [OPEN] | theo ADR | ADR-01 | M1 |
| WL-02 | CMYK hoặc spot gốc (PDF cả cuốn không cung cấp) | [OPEN] | theo ADR | ADR-09 | M1 |
| WL-03 | Running head: CMP-07, CMP-07R | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-04 | Bố cục mở chương: CMP-15 → 17 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-05 | TYP-BODY | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-06 | Khung dọc thân: GEO-08 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-07 | Phạm vi màu Topic: GR-06 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-08 | Không có quy tắc tint thống nhất; dùng giá trị đặc + GRD-01 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-09 | Exercise, Worked example, Assessment | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-10 | Đẳng thức căn `=` (MATH-13); không tìm thấy đánh số | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-11 | Đồ thị: CMP-28 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-12 | Bullet, lưới ý | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-13 | TOC cả cuốn không có mục 2 dòng | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-14 | Đầu sách và trang trắng: CMP-01, CMP-38 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-15 | Investigation: CMP-37 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-16 | Tham chiếu chéo là chữ thường; Callouts CMP-36 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-17 | Đủ 9 panel: CMP-10 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-18 | 9/9 Topic có thẻ; COL-06 cố định | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-19 | Syllabus chỉ ngắt ở Topic 1, 2 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-20 | Syllabus giữ màu cam ở Topic 9 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-21 | Thân không dùng −20 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-22 | Số chương căn giữa L+34.0 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-23 | Đường lề = Core / Extended | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-24 | Mở chương lẻ: CMP-16, 17 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-25 | Tiêu đề 2 dòng mọc lên, bước 29 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-26 | TYP-BODY, RHY-05 nhất quán | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-27 | In đậm độc lập với Index | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-28 | Một cấp tiêu đề mục | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-29 | Đáy trang: GEO-08 | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-30 | Thanh Worked example cùng màu ở 9 Topic | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-31 | Hình học bóng icon | [RESOLVED] | theo ADR | ADR-11 | M4-B |
| WL-32 | Assessment: reset theo chương, ngắt được | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-33 | Head kế thừa mark trước | [RESOLVED] | (đã đóng) | giá trị nằm trong token hoặc ADR | — |
| WL-34 | Khi nào dùng vạch 0.22 | [OPEN] | theo ADR | ADR-17 | M3-A |
| WL-35 | Index: quy tắc xếp mục con toàn bộ; trang sau 549 | [OPEN] | theo ADR | ADR-19 | M6-B |
| WL-36 | Đo chi tiết khuôn investigation: nhịp, bước, thụt lề, chữ TOPIC trang lẻ | [RESOLVED] | (đã đóng) | CMP-37, RHY-10 | — |
| WL-37 | Vị trí, đường dẫn, mũi tên của Callouts | [RESOLVED] | (đã đóng) | CMP-36; mặc định T1, T4 | — |
| WL-38 | Quy tắc điểm ngắt đoạn đường lề; các giá trị x lệch | [RESOLVED] | (đã đóng) | công thức trong ADR-22 (Q1, Q2) | — |

### A. Đính chính

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| ER-01 | Thay: P2: TYP-SYL-CODE tracking 0 | [ĐÃ ÁP] | igm-fonts | syl-code −20 | M1 |
| ER-02 | Thay: P3: 645.0 là ứng viên đáy vùng chữ | [ĐÃ ÁP] | igm-layout | textheight (ADR-07) | M2 |
| ER-03 | Thay: P2 (GR-11): −20 cho chữ thân serif nói chung | [ĐÃ ÁP] | igm-fonts | phạm vi tracking | M1 |
| ER-04 | Thay: P3: dòng có phân số = 12 + 3 cố định | [ĐÃ ÁP] | igm-math | leading biến thiên | M3 |
| ER-05 | Thay: P3: `\keyterm` có thể tự ghi `\index` | [ĐÃ ÁP] | igm-text | keyterm tách idx | M3 |
| ER-06 | Thay: P1: TYP-TOC-TITLE là token riêng | [ĐÃ ÁP] | igm-fonts | bí danh | M1 |
| ER-07 | Thay: P1 (GR-07, GR-08): không serif, phong cách phẳng | [ĐÃ ÁP] | toàn hệ thống | phạm vi quy tắc | M7 |
| ER-08 | Thay: P5, mục M1 ghi nhãn "[REFINED] CF-06 / GEO-08" | [ĐÃ ÁP] | (tài liệu) | sửa nhãn | — |
| ER-09 | Thay: ADR-22: đường lề là trang trí, bật tắt được | [ĐÃ ÁP] | igm-coverage | ADR-22 viết lại | M2-B |
| ER-10 | Thay: ADR-14: bề rộng panel kẹp trong [342, 420] | [ĐÃ ÁP] | igm-opener | kẹp [294, 391] | M5 |
| ER-11 | Thay: ADR-20: số assessment tăng liên tục | [ĐÃ ÁP] | igm-boxes | reset theo chương | M4-B |
| ER-12 | Thay: GEO-05, ADR-15: thẻ lịch sử neo đáy | [ĐÃ ÁP] | igm-opener | key vị trí thẻ | M5 |
| ER-13 | Thay: CMP-16: khối số neo theo góc trim | [ĐÃ ÁP] | igm-chapter | neo theo L | M3-B |
| ER-14 | Thay: ADR-22: khe giữa hai màu mặc định 18 | [ĐÃ ÁP] | igm-coverage | bỏ token khe; công thức Q1 (ADR-22 sửa) | M2-B |
| ER-15 | Thay: M3-B đặt chữ ngay sau khối mở ở 140.93 | [ĐÃ ÁP] | igm-chapter | 135.06 | M3-B (sửa) |
| ER-16 | Thay: chỉ trang mở investigation không có đường lề | [ĐÃ ÁP] | igm-coverage, igm-investigation | tắt cả phần | M3-C |

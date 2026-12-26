# MASTER SPEC: [CHECKPOINT] SCL v4 hợp nhất

**Mẫu:** *Mathematics for Cambridge Secondary 1, Book 1*. **Đích:** bộ `.cls`/`.sty` cho XeLaTeX hoặc LuaLaTeX.
**Phạm vi đã phân tích:** trang PDF 3–5, 7–37, 49, 319–320 (số trang PDF trùng folio ở các trang có folio).
**Hiệu lực:** file này **thay thế** mọi sổ cái trong `design/parts/`. Bốn file đó là hồ sơ phân tích theo thời điểm, giữ số đo chi tiết và lập luận. Khi hai bên khác nhau, dùng file này.

---

## 0. Quy ước

**Đơn vị:** `1U = \paperwidth / 1104`. Toạ độ ghi (x, y) từ góc trên trái trang. Ảnh mẫu 1104×1444 px, nên 1U = 1 px ảnh.

**Khổ làm việc:** 210×275 mm. `1U = 0,190217 mm = 0,541221 pt (TeX)`. Ảnh mẫu ứng với chiều cao 274,67 mm, nên **neo toạ độ dọc từ mép trên**.

**Sai số đo:** ±1–2U cho vị trí; ±3U cho bán kính bo góc.

**Thụt lề và tab** (ví dụ "tên tại +47") là vị trí **gốc chữ**. Mực của glyph có thể lệch thêm do khoảng hở bên; chữ số "1" của Times lệch ≈3U.

**Đối chiếu tự động:** các điểm đo trong `tests/fixtures/geometry.json` đã được đo lại trên trang gốc và khớp đặc tả trong ±2U (`python tests/scripts/compare_pages.py spec`). Chỉ các điểm đã khai được kiểm chứng theo cách này.

| Nhãn | Nghĩa |
|---|---|
| **E** (`[EXACT]`) | Đọc hoặc đo trực tiếp. Với màu, đây là trị điểm ảnh, không phải trị thiết kế gốc |
| **S** (`[ESTIMATED]`) | Ước lượng theo mốc quy chiếu, hoặc giá trị làm việc đã chuẩn hoá |
| **H** (`[HYPOTHESIS]`) | Chưa đủ bằng chứng |

Cột **Nguồn:** P1…P4 là bốn phần phân tích.

**Bản chất nguồn:** mọi trang là ảnh raster, lớp chữ OCR trong suốt. Tên font đều suy từ so khớp metric và quan sát bằng mắt. Font thế không phải font gốc.

---

## 1. Master TOC (địa chỉ cố định)

| Mã | Nhóm | ID chính | Tình trạng |
|---|---|---|---|
| M01 | Khổ, lề, lưới | `GEO-*` | Đủ cho mẫu đã xem |
| M02 | Nhịp dọc | `VR-*` | Đủ, khoảng giữa khối phải chỉnh tay |
| M03 | Màu | `COL-*`, `TINT-*` | Thiếu màu các chương 4–19 |
| M04 | Typography | `TYP-*` | Font slab, sans, bo tròn chưa xác định |
| M05 | Nét, hình học, hiệu ứng | `STR-*`, `RAD-*`, `FX-*` | Đủ |
| M06 | Thành phần chạy trang | `CMP-01, 03, 10` | Đủ |
| M07 | Frontmatter và ToC | `CMP-02, 04–09, 12, 15, 17` | Đủ |
| M08 | Mở chương | `CMP-18–21, 26` | Thiếu bản trang chẵn |
| M09 | Cấp mục | `CMP-11, 32` | Đủ |
| M10 | Hộp sư phạm | `CMP-22, 33, 34` | Thiếu hộp Puzzle |
| M11 | Bài tập, Consolidation, Review | `CMP-16, 27, 28` | Thiếu Review |
| M12 | Summary | `CMP-23–25` | Đủ |
| M13 | Toán | `TYP-MATH` | Thiếu toán phức tạp |
| M14 | Bảng, hình | `CMP-29–31, 35, 36` | Thiếu đồ thị trục toạ độ |
| M15 | Danh sách | `CMP-13, 14` | Đủ |
| M16 | Backmatter, Index | `CMP-37`, `GEO-IDX` | Đủ |
| M17 | Vi chi tiết | mục 12 | Đủ cho mẫu đã xem |
| M18 | Quy tắc toàn cục và xung đột | `GR-*`, `CF-*` | Đã hợp nhất |
| M19 | Kiến trúc triển khai | mục 15 | Đề xuất, chưa biên dịch |

---

## 2. M01: Hình học và lưới

| ID | Thông số (U) | TT | Nguồn |
|---|---|---|---|
| **GEO-PAGE** | 210×275 mm (người dùng chọn). Khổ in thật chưa biết | H | P1–P4 |
| **GEO-TEXT** | `twoside`. Lề trong **84** (15,98 mm), lề ngoài **101** (19,21 mm), khối chữ **919** (174,81 mm). Trang lẻ x=84–1003; trang chẵn x=101–1020 | E | P3 |
| **GEO-BODY** | Vùng thân y=**100–1400**. Không kéo giãn cho đầy trang. Folio nằm ngoài mép cột nên không chiếm chỗ | E | P3, P4 |
| **GEO-PCOL** | Cột nội dung: **442 + 35 + 442**. Đầu cột trang lẻ 84 và 561; trang chẵn 101 và 578. Khối có thể trải hết 919 | E | P2–P4 |
| **GEO-COL** | Cột ToC: 436 + 41 + 436 (đo 911–913). Mép phải là số trang, thụt ≈6 so với khối chữ | E | P1 |
| **GEO-IDX** | 4 cột ≈203, khe ≈35,7. Đầu cột lẻ 84, 322, 561, 800; chẵn 101, 339, 578, 817 | E | P4 |

**Toạ độ đứng đặc thù**

| Trang | Baseline đầu | Ghi chú |
|---|---|---|
| ToC trang đầu | 205 | Sau CMP-02 |
| ToC trang tiếp | 113 | |
| Introduction | 116 (cả hai cột) | Đáy hai cột 1236–1237 |
| Index có tiêu đề | 207 | Đáy 1339, bốn cột bằng nhau |
| Index trang tiếp | 111 | Đáy 1292±1 ở cột 1–3; cột 4 ngắn |

---

## 3. M02: Nhịp dọc

| ID | Quy tắc (U) | Phạm vi | TT | Nguồn |
|---|---|---|---|---|
| **VR-G** | Baseline 26,05; giữa hai khối đúng 2×26,05 | ToC | E | P1 |
| **VR-BODY** | Baseline **24,0** (12,99 pt), kể cả Introduction. Trị 24,13 ghi ở Phần 2 là sai: tại M5, so với mọi baseline của tr.5, nó lệch tới 6U, còn 24,0 lệch tối đa 2U | Văn xuôi, hộp, bài tập | E | P2–P4 |
| **VR-PAR** | Thêm **12** | Văn xuôi chương | E | P4 |
| | Thêm **15** (đo 11–16) | Introduction | S | P2 |
| **VR-PRELIST** | Thêm ≈12 giữa câu dẫn và list | Introduction | S | P2 |
| **VR-ITEM** | Thêm **6** | List Introduction, Objectives, danh sách Check out | E | P2, P3 |
| **VR-HEAD** | Baseline CMP-11A → thân: 30 | Introduction | E | P2 |
| **VR-NOTE** | Baseline cuối list → nhãn lời tác giả: 64 | Introduction | E | P2 |
| **VR-Q** | Thêm **11–12** giữa hai câu. Ý con liền nhau không thêm | Bài tập | E | P3 |
| **VR-DISP** | Thêm **12** trên và dưới toán riêng dòng | Chương | E | P4 |
| **VR-SEC** | CMP-32 → thân 29–31; CMP-11C → thân 30; tiêu đề 2 dòng giãn 27–28 | Chương | S | P4 |
| **VR-BLOCK** | Giữa các khối 23–40, không cố định | Chương | S | P4 |

- `\parindent=0`. Căn trái, lề phải so le. Không giãn dọc tự động (`\raggedbottom`), trừ Index trang đầu.
- Đệm đáy khối bài tập ≈17–22.
- Ngắt dòng bản gốc **không theo kiểu greedy**. Muốn trùng từng dòng phải ép ngắt.

---

## 4. M03: Màu

### 4.1. Bộ màu theo ngữ cảnh

| Ngữ cảnh | `base` | `accent` | Hoạ tiết trên dải |
|---|---|---|---|
| Frontmatter | COL-01 | COL-02 | Không |
| Chương 1 | COL-05 | COL-02 | Số chương |
| Chương 2 | COL-06 | COL-07 | Chỉ thấy ở nền mở chương |
| Chương 3 | COL-08 | COL-09 | Chỉ thấy ở nền mở chương |
| Backmatter | COL-22 | COL-23 | Không |

`accent` dùng cho: tab, folio, tiêu đề, viền hộp, bullet, số câu, đường chấm.

### 4.2. Đăng ký màu

| ID | HEX | Vai trò | TT | Nguồn |
|---|---|---|---|---|
| COL-01 | `#FFDE2F` | Base frontmatter | E | P1 |
| COL-02 | `#015584` | Accent frontmatter và chương 1 (ở P3 đo `#005985`, lệch ≤4 mức) | E | P1, P3 |
| COL-03 | `#000000` | Chữ | S | P1 |
| COL-04 | `#FFFFFF` | Nền, chữ trên tab, quầng | E | P1 |
| COL-05 | `#A8CF3E` | Base chương 1 | E | P3 |
| COL-06 | `#FAA725` | Base chương 2 | E | P3 |
| COL-07 | `#234CA2` | Accent chương 2 | E | P3 |
| COL-08 | `#5AC6C8` | Base chương 3 | E | P3 |
| COL-09 | `#B83135` | Accent chương 3 | E | P3 |
| COL-10 | `#E3DEDB` | Nền khối bài tập | E | P3 |
| COL-11 | `#8AC5DD` | Cột đậm bảng 29A | E | P3 |
| COL-12 | `#C2DFED` | Cột nhạt bảng 29A | E | P3 |
| COL-13 | `#B7DDC8` | Vùng tô hình toán | E | P3 |
| COL-14 | ≈`#BD2934` | Mũi tên và chữ nhấn đỏ | S | P3 |
| COL-15 | `#352065` | Technology: tab, URL | E | P4 |
| COL-16 | `#CBC8DD` | Technology: nền | E | P4 |
| COL-17 | `#008FBA` | Investigation: tab | E | P4 |
| COL-18 | `#D0E6F1` | Investigation: nền | E | P4 |
| COL-19 | `#D22C30` | Activity: tab | E | P4 |
| COL-20 | `#F6DCCF` | Activity: nền | E | P4 |
| COL-21 | `#E9E5E4` | Mẩu báo | E | P4 |
| COL-22 | `#9DB5BE` | Base backmatter | E | P4 |
| COL-23 | `#01265A` | Accent backmatter | E | P4 |
| COL-24 | ≈`#3DA3B4` | Chữ nhấn xanh lơ | S | P4 |
| COL-25 | ≈`#7A3775` | Mũi tên và chữ nhấn tím | S | P4 |

COL-10…21 và COL-24…25 mới thấy trong chương 1. Việc chúng cố định toàn sách là **H** (WL-27).

### 4.3. Tint theo base (khớp 3 chương trong khoảng ±5 mức)

| ID | Công thức | Dùng cho | Ch.1 / ch.2 / ch.3 | TT |
|---|---|---|---|---|
| TINT-PANEL | `base!42!white` | Nền hộp, panel trái | `#D9E8AF` / `#FED9A2` / `#BFE5E6` | S |
| TINT-CHECK | `base!23!white` | Panel Check in/out | `#EAF3D4` / `#FFEACD` / `#DDF1F0` | S |
| TINT-PATTERN | `base!81!white` | Hoạ tiết | `#B8D762` / `#FBB64F` / `#81CFD1` | S |

Nền CMP-33 gần tint 20–26% của màu tab nhưng lệch giữa các kênh, nên dùng HEX đo được.

---

## 5. M04: Typography

**Trị số đang dùng ở mục 18.** Bảng 5.2 giữ số đo và ước lượng tại thời điểm phân tích.

Cỡ ghi theo U; cột pt tính ở khổ 210×275. **Dùng trị số lẻ, không làm tròn.** Cỡ là cỡ của **font thế**.

### 5.1. Họ chữ

| Họ | Vai trò | Font thế | TT font gốc |
|---|---|---|---|
| Serif Times | Thân, bài tập, toán, ToC cấp mục, Index | TeX Gyre Termes (khớp metric tốt) | S |
| Slab đậm | ToC cấp chương, tab, tên chương, tab hộp | Roboto Slab; riêng chữ trắng trên tab dùng Alfa Slab One (ADR-004), **khác hình chữ** | H |
| Sans grotesque (dáng Franklin) | Tiêu đề trong trang, số câu, hộp | Libre Franklin | H |
| Sans bo tròn | Tiêu đề CMP-33 | QT VAGA Round (ADR-004) | H |
| Viết tay | Bóng thoại | Comic Neue; **chưa khớp bề rộng**, chờ duyệt (ADR-004) | H |

### 5.2. Đăng ký kiểu chữ

| ID | Dùng cho | Cỡ (U) | pt | Baseline (U) | Màu | TT | Nguồn |
|---|---|---|---|---|---|---|---|
| TYP-BODY | Văn xuôi, hộp, bài tập (Times) | **20,0** | 10,82 | 24 | COL-03 | E (cỡ) | P2–P4 |
| TYP-BODY-B | Thuật ngữ, nhãn lời tác giả (Times đậm). Nhãn đầu mục CMP-15 co ngang 0,963 (kiểu `runin`, M5) | 20,0 | 10,82 | 24 | COL-03 | S | P2 |
| TYP-TOC-SEC | ToC mục, Consolidation, Summary, Index (Times) | 18,97 | 10,27 | 26,05 | COL-03 | S | P1 |
| TYP-TOC-CH | ToC chương, About, Review (slab) | 18,67 | 10,10 | 26,05 | COL-03 | H | P1 |
| TYP-TOC-HERO | Chữ của mọi CMP-02 (slab) | ≈32; chữ hoa 23 | 17,32 | | accent / trắng | S | P1, P3 |
| TYP-TOC-TAB | Chữ mọi tab frontmatter (slab) | ≈19,8; chữ hoa 15 | 10,72 | | trắng | S | P1, P2 |
| TYP-RUNCH | Tab chạy chương: số đậm + tên slab thường | ≈16,5 | 8,93 | | trắng | S | P3 |
| TYP-CH | Tên chương (slab đậm) | 49,0 | 26,52 | | accent | S | P3 |
| TYP-BOXTAB | Tab CMP-22A/B (slab) | ≈31,4 | 16,99 | | trắng | S | P3 |
| TYP-EXTAB | "EXAMPLE n" (slab IN HOA) | chữ hoa ≈14 | | | accent | S | P4 |
| TYP-SECH | Tiêu đề mục (sans rất đậm) | ≈29,3 | 15,86 | 27–28 | accent | S | P4 |
| TYP-H-SANS | CMP-11A/B/C (sans rất đậm) | ≈23,5–23,9 (xem 5.3) | 12,7–12,9 | 28 | accent | S | P2–P4 |
| TYP-MINORH | CMP-11D | ≈18,0 | 9,74 | | accent | S | P4 |
| TYP-PANEL-H | "You should know …", "Check in/out" | ≈22,1 | 11,96 | | COL-03 | S | P3 |
| TYP-BOXSANS | Objectives, What's the point? | ≈18,8 (±0,4) | 10,17 | 24 | COL-03 | S | P3 |
| TYP-CALL | Chữ trong CMP-33 | ≈17,0 | 9,20 | 22 | COL-03 | S | P4 |
| TYP-CALLTITLE | Tiêu đề CMP-33 (bo tròn IN HOA) | ≈22 | 11,91 | | trắng | H | P4 |
| TYP-NUM | Số câu (sans đậm) | theo TYP-BODY | | | accent | E (kiểu) | P3 |
| TYP-SUB | `a b c`, `i ii` (sans đậm) | theo TYP-BODY | | | COL-03; trong CMP-33 là xanh | E (kiểu) | P3, P4 |
| TYP-QNUM | Số trong CMP-16 | chữ số ≈13 | | | accent / trắng | S | P2 |
| TYP-FOLIO | Folio (sans đậm) | chữ số 14 | | | trắng | S | P2 |
| TYP-SIGN | Chữ ký tác giả (sans đậm) | ≈18; chữ hoa 13 | 9,74 | | COL-03 | S | P2 |
| TYP-TABLE | Bảng 29A (sans hẹp) | chữ hoa 11–12,5 | | | COL-03 | S | P3 |
| TYP-MATH | Toán: biến nghiêng, số và toán tử đứng | theo TYP-BODY | | | COL-03 | S | P3 |
| TYP-HAND | Bóng thoại | chưa đo | | | COL-03 và màu nhấn | H | P3 |
| TYP-INDEX | Index (Times) | **15,97** | 8,64 | 20,04 | COL-03 | E (cỡ) | P4 |

ID giữ chỗ ở P1: `TYP-SEC` được thay bằng TYP-SECH. `TYP-CAP` **bị bỏ** vì mẫu không có caption.

### 5.3. Hiệu chỉnh M3 (thay cho mục "hiệu chỉnh khi hợp nhất")

Từ M3, cỡ chữ được khớp **đầu-cuối bằng LuaLaTeX** và đo dưới mức pixel. Với font thế, trị số trong `src/def/mcs-fontprofile-free.def` là **trị số hiện hành**; cột cỡ ở mục 5.2 (trừ Times) là ước lượng ban đầu trên font thế cũ.

1. **TYP-BODY = 20,0U.** Khớp 7 mẫu ra 20,01; bề rộng lệch trong ±0,3%. Trị số 19,9U của bản hợp nhất trước dựa trên phép đo làm tròn nguyên pixel.
2. **TYP-TOC-SEC = 18,97U** (M3 khớp 19,05U từ 3 mẫu; M4 khớp lại từ 131 dòng của tr.3–4). Chữ số của **số trang** trong ToC hẹp hơn: kiểu `toc-pnum`, `toc-pnum-ch`. TYP-INDEX 15,97U được xác nhận.
3. **TYP-H-SANS đã chốt:** ≈22,1U, giãn ngang 1,086 (Libre Franklin ExtraBold), khớp cả chiều cao và bề rộng.
4. **TYP-TABLE tách hai cỡ:** `table-sm` (tr.32) và `table` (tr.26); một cỡ không khớp được cả hai.
5. **Font thế:** slab đổi từ TeX Gyre Bonum sang **Roboto Slab**; bảng dùng Roboto Condensed; bo tròn dùng QT VAGA Round; viết tay dùng Comic Neue. Trạng thái **đã chấp nhận** (ADR-004): riêng chữ trắng trên tab (`toc-tab`, `boxtab`) dùng **Alfa Slab One**.
6. **Độ đậm nét:** chữ slab gốc đậm hơn Roboto Slab Bold (tỉ lệ 1,18 so với đối chứng), nhất là chữ trắng trên tab. Không font tự do đã khảo sát nào khớp hoàn toàn (Alfa Slab One: 0,92).

---

## 6. M05: Nét, góc bo, hiệu ứng

| ID | Đối tượng | Trị số (U) | TT | Nguồn |
|---|---|---|---|---|
| STR-01 | Viền hộp CMP-02A | 3,5 | E | P1 |
| STR-02 | Quầng trắng tab chạy | 4 | E | P1 |
| STR-03 | Viền CMP-16A, góc vuông | ≈2 | S | P2 |
| STR-04 | Vòng bullet CMP-13 | 4 | E | P2 |
| STR-05 | Đường chấm: chấm 2, chu kỳ 4, dày 2, accent | | E | P3 |
| STR-06 | Viền CMP-22 và vạch chia panel | 4 | E | P3 |
| STR-07 | Kẻ bảng, xám đậm | ≈1 | S | P3 |
| RAD-01 | Hai góc dưới CMP-01 | ≈27 | S | P1 |
| RAD-02 | Hộp CMP-02 | ≈23 | S | P1 |
| RAD-03 | Đầu phải thanh CMP-02 | ≈9 | S | P1 |
| RAD-04 | Tab CMP-03 | ≈12 | S | P1 |
| FX-01 | Bóng đổ mềm, nhoè ≈6–8. Dùng cho CMP-19, CMP-26, CMP-33 | | S | P3, P4 |
| FX-02 | Ảnh nghiêng ≈7° theo chiều kim đồng hồ, viền trắng ≈7, băng dính bán trong ≈133×30 | | E | P3 |

Bán kính khác ghi ngay trong từng thành phần.

---

## 7. M06: Thành phần chạy trang

### CMP-01: dải đầu trang
- **Hình:** x=55–1049 (≈994), y=0–54, chỉ bo hai góc dưới (RAD-01). Màu `base`. **E**
- **Hành vi:** căn giữa trang, không đổi theo chẵn lẻ. Chương 1 có hoạ tiết số "1". Không có ở trang mở chương. **E**
- **LaTeX:** TikZ trong hook shipout; hoạ tiết là asset.

### CMP-03: tab chạy
- **Hình:** nền `accent`, quầng STR-02, RAD-04, chữ trắng căn về **phía ngoài**. **E**

| Preset | x | y | Rộng | Đệm chữ phía ngoài |
|---|---|---|---|---|
| frontmatter, chẵn | 102–531 | 37–73 | 429 | 12 (tab "Contents") |
| frontmatter, lẻ | 571–999 | 37–73 | 428 | ≈17 |
| chương, chẵn | 102–503 | 34–70 | 401 | 17 |
| chương, lẻ | 571–999 | 34–70 | 428 | 17 |

- **Nội dung:** frontmatter ghi tên phần ("Contents", "Introduction"), độc lập với tiêu đề trong trang. Chương ghi **số + tên chương**. **E**
- **Phạm vi:** ToC trang tiếp, Introduction, thân chương, Consolidation, Summary. **Không có** ở ToC trang đầu, mở chương, và cả hai trang Index. **E**
- **Quy tắc:** khai preset riêng, không suy bằng đối xứng.

### CMP-10: folio đĩa
- **Hình:** đĩa `accent` Ø **50–51**, số trắng TYP-FOLIO ở giữa. **Quầng trắng ≈4U** quanh đĩa (đường kính ngoài ≈58, x 1026–1084 ở trang lẻ), đo trên tr.7, 37, 49 tại M2. Trên nền trắng quầng không nhìn thấy; việc nó có ở mọi trang là **H**. Tâm trang lẻ (1055,5; 1386,5); trang chẵn (50; 1386). **E**
- **Hành vi:** Ả Rập, liên tục từ frontmatter. Vừa số 1–3 chữ số. **Ẩn ở ToC**. Có ở trang mở chương. **E**

---

## 8. M07: Frontmatter, tiêu đề lớn, Introduction

**Cấu trúc sách theo ToC (E):** ToC (tr.3–4, suy luận số trang) → About this book (tr.5) → chương 1–6 → Review A → chương 7–12 → Review B → chương 13–18 → Review C → chương 19 → Index. Số mục theo chương 1–19: `14, 3, 8, 4, 4, 2, 8, 3, 2, 3, 3, 5, 3, 4, 4, 3, 8, 3, 5`.

### CMP-02: tiêu đề lớn
- **Quy tắc hình học:** hộp bo (RAD-02) **rộng bằng một cột nội dung** (441–443), x từ mép trái khối chữ; thanh cao 24 nối đến **mép phải khối chữ**, đầu phải RAD-03. y hộp 101–158, thanh y 117–141. Chữ cách mép hộp ≈22, baseline ≈141. **E**
- Ở ToC (trang lẻ): hộp x 84–≈527, thanh đến 1004.

| Biến thể | Hộp | Chữ | Thanh | Dùng cho |
|---|---|---|---|---|
| **02A** | Nền trắng, viền STR-01 accent | accent | accent | Contents, Consolidation |
| **02B** | Nền đặc COL-23, quầng COL-22 ≈4 | trắng | COL-22 | Index |

- **Hành vi:** bật theo **loại phần**, không theo "trang đầu" (Introduction không dùng). Hộp không co theo chữ. Tiêu đề dài: WL-31.

### CMP-04: lưới ToC
- Hai cột (GEO-COL). **Không tách một khối chương** qua cột. Không cân cột. Sức chứa quan sát được: 44 ô dòng (trang đầu), 47 (trang tiếp). Ngắt cột thủ công. Không chấm dẫn, không kẻ. **E**

### CMP-05…09: mục trong ToC

| ID | Mục | Kiểu | Số | Tên tại | Khi xuống dòng | TT |
|---|---|---|---|---|---|---|
| CMP-05 | Chương | TYP-TOC-CH | `N.` tại +0 | +47 (trang chẵn đo 46) | Dòng 2 thẳng tên (+0 thêm) | E |
| CMP-06 | Mục | TYP-TOC-SEC | `C.S` tại +0 | +47 | Dòng 2 thụt thêm **+22** | E |
| CMP-07 | Consolidation, Summary | TYP-TOC-SEC | không | +47 | chưa thấy | E |
| CMP-08 | About this book, Review A/B/C | TYP-TOC-CH | không | +0 | chưa thấy | E |
| CMP-09 | Index | TYP-TOC-SEC | không | +0 | chưa thấy | E |

- Số trang căn phải mép cột, nằm ở **dòng cuối** của mục. Tên không gạch nối. Chừa phải ≈40; dòng tên tối đa ≈349 (S).
- **LaTeX:** `titletoc` hoặc macro riêng; ngắt cột bằng `\addtocontents`.

### CMP-12: văn xuôi và nội dung hai cột
- GEO-PCOL, không kẻ. Đọc hết cột trái rồi cột phải. Đáy hai cột không buộc bằng nhau. **E**
- Introduction: list ngắt giữa hai item. Objectives: **một item được ngắt giữa chừng** qua cột. **E**
- Chương: khối 919 đặt ở đầu trang (tr.13, 28), hai cột tiếp bên dưới. Mục mới bắt đầu ở vị trí bất kỳ. **E**
- **LaTeX:** `paracol` hoặc hai hộp với ngắt tay.

### CMP-15: nhãn run-in
`Nhãn đậm` + khoảng trắng + `–` (nét thường) + mô tả. Dòng nối thẳng mép chữ item. Không đánh số. **E**

### CMP-17: lời tác giả
Nhãn TYP-BODY-B có `:` → 3 đoạn → chữ ký TYP-SIGN căn trái. Không khung. Cách list theo VR-NOTE; chữ ký cách đoạn theo VR-PAR (Introduction). **E**

---

## 9. M08: Mở chương

**Thứ tự (3/3 mẫu, 1 trang mỗi chương, đều trang lẻ):** CMP-18 → CMP-19 → CMP-20 + CMP-21 → Objectives → What's the point? → Before you start → CMP-10. Hộp Before you start **tiếp sang trang sau**.

`openany`: **S**. Số trang trong ToC cho thấy chương bắt đầu ở cả trang chẵn (114, 132, 154, 162).

**Hiệu chỉnh M9 (đo trên tr.7, 37, 49), U:** hộp CMP-22A khung 130–975; chữ cột trái từ x 160, cột phải từ 568; baseline đầu dưới đỉnh khung 77–78, baseline cuối cách đáy 33. Tab 326×50, đỉnh cao hơn khung 7, x 117–443; tab "Before you start" x 117 (tr.49: 120), cao hơn khung 5–7. CMP-14B: gạch thẳng mép chữ cấp một, chữ +16. Tên chương tr.49 baseline ≈231 (tr.7, 37: 227). Ảnh CMP-26 nghiêng ≈7° theo chiều kim đồng hồ. **S**

| ID | Cấu tạo và thông số | Hành vi | TT |
|---|---|---|---|
| **CMP-18** nền hoạ tiết | Nền `base` tràn lề; số chương rất lớn dạng viền lồng, TINT-PATTERN, lặp (bước ngang chương 1 ≈285) | Neo theo trang; không dải, không tab. Cần asset vector cho từng chương | E; bước lặp S |
| **CMP-19** thẻ trắng | x 84–1003, y 83–1361, bo ≈40, FX-01 | Cố định ở 3 trang lẻ | E; bo S |
| **CMP-20** số chương | Viền `base` → vòng trắng → lõi `base`. y 109–112 đến 228–232; x trái 132–136; mép phải 182/221/216 | Chữ dạng tròn riêng. Dùng asset | E |
| **CMP-21** tên chương | TYP-CH accent; x = mép phải CMP-20 + 26–33; baseline = đáy CMP-20 (±4) | Tên dài nhất đã thấy kết thúc x=904. Xuống dòng: WL-28 | E |
| **CMP-26** ảnh dán | Rộng ≈385, FX-02. Đỉnh trái cao hơn khung What's the point? ≈30; mép phải cách viền ≈37; cao ≈209 khi hộp 199, ≈285 khi hộp ≈257 | Đè lên hộp, vượt đáy. Không caption | S |

---

## 10. M09–M12: Tiêu đề, hộp, bài tập, Summary

### 10.1. Tiêu đề

**CMP-32, tiêu đề mục:** `C.S` + tên, TYP-SECH accent. Số tại đầu cột, tên tại **+72–73**. Dòng nối treo thẳng mép tên. Không khung. Đứng ở bất kỳ vị trí trong cột. **E**. LaTeX: `titlesec` kiểu `hang`.

**CMP-11, tiêu đề không đánh số** (accent, nằm trong một cột, không vào ToC):

| Biến thể | Dùng cho | Kiểu |
|---|---|---|
| 11A | "About this book" trong trang: x 84, baseline 116 | TYP-H-SANS |
| 11B | "Exercise n", đầu CMP-27 | TYP-H-SANS |
| 11C | Tiểu mục; dòng nối thẳng lề cột | TYP-H-SANS |
| 11D | Cấp nhỏ ("Time", "Money") | TYP-MINORH |

### 10.2. CMP-22: hộp khung có tab đè (viền STR-06)

| Thông số | **22A** mở chương | **22B** Summary | **22C** Example |
|---|---|---|---|
| Nền thân | TINT-PANEL (hoặc CMP-23) | CMP-23 | Trắng |
| Khung ngoài, x | 130–975 (845) | chẵn 101–1024; lẻ 84–1006 (≈923) | Một cột (442) |
| Bo khung | ≈30–33 (S) | ≈33 (S) | ≈28 (S) |
| Tab | 326 × 49–50, đặc accent, bo ≈16, quầng trắng 4 | rộng 193, cao 50, cùng kiểu | ≈156×33, nền trắng, viền accent 4, bo ≈14, quầng |
| Tab x | 117–443 | 100–293 | Nhô trái 9 |
| Đỉnh tab trên đỉnh khung | 2–9 (dùng 7) | ≈20 | ≈7 |
| Chữ tab | TYP-BOXTAB trắng, đệm 17 | TYP-BOXTAB trắng, đệm 17 | TYP-EXTAB accent, đệm 17 |

- **22A:** baseline đầu cách đỉnh khung ≈75; baseline cuối cách đáy ≈33; đáy hộp đến đỉnh tab dưới 42–47 (đến 72 khi ảnh chen). Tự co theo nội dung.
  - Objectives: TYP-BOXSANS 2 cột; bullet x 162 và 570, chữ 190 và 598.
  - What's the point?: một cột chữ tại x 162, bên phải là CMP-26.
  - Before you start: CMP-23.
- **22C:** đánh số `EXAMPLE n` liên tục trong chương (1–23 ở chương 1; reset theo chương: H). Đệm nội dung 13–15. Khi tách đề và lời giải, dùng STR-05 cách khung ≈14 trái, ≈20 phải. **Không thấy ngắt** qua cột hay trang (S).
- **Mảnh tiếp theo:** kế thừa **bề rộng và tỉ lệ chia** của mảnh đầu. Phần tiếp Before you start ở tr.8: x 101–955 (≈854), y 101–420, chia ≈420/431, số mục panel phải cách vạch 32 (Summary: 26), có ◁. **E**
- Tab tên chỉ có ở mảnh đầu.
- **LaTeX:** `tcolorbox` với `attach boxed title to top left`; hoặc TikZ khi cần toạ độ tuyệt đối.

### 10.3. Summary và panel đôi

**CMP-23, panel đôi:** trái TINT-PANEL ("You should know …"), phải TINT-CHECK ("Check in" ở đầu chương, "Check out" ở cuối). Vạch STR-06 suốt chiều cao. Hai bên **chung dãy số**. **E**

| Ngữ cảnh | Rộng trái / phải |
|---|---|
| Summary | 637 / 284, cố định |
| Before you start chương 1, 3 | ≈417 / 430 |
| Before you start chương 2 | ≈556 / 292 |

Trong Summary: số tại khung + ≈33, chữ tại số + 34.

**CMP-24, hàng đồng bộ:** STR-05 ngang **cả hai panel**, từ khung trái +33–34 đến khung phải −22–23. Mục cùng số bắt đầu cùng độ cao (±2). Chiều cao hàng theo bên dài hơn, có thể thêm trống. Baseline đầu hàng cách đường trên ≈25–29. Ngắt trang chỉ thấy **giữa các hàng**. **E**. LaTeX: macro đo hai hộp; chia trang tay.

**Hiệu chỉnh M8 (đo trên tr.8, 34–36), U:** đỉnh khung Summary 121, tab cao hơn khung 21, rộng 193, cao 50; tiêu đề panel baseline đỉnh+78; hàng đầu dưới tiêu đề đỉnh+108, ở mảnh không có tiêu đề ≈ đỉnh+45; hàng sau: baseline ≈ nét ngăn+29 (25–45 tuỳ hàng). Số mục tại khung+33, chữ +34; panel phải: số tại vạch+26 (tr.8: +32), chữ sau số +29 (tr.35: +34; tr.36: +35). Nét chấm từ khung+34 đến khung phải−23; mảnh tiếp "Before you start" trên tr.8 không có nét ngăn hàng. Bo khung 33. **S**

**CMP-25, nút tiếp trang:** đĩa accent Ø≈26, quầng 2–3, mũi tên trắng. **▷** trên viền phải, cao hơn đáy khung 27–30 (BYS chương 1 ≈13) khi còn trang sau. **◁** trên viền trái, thấp hơn đỉnh ≈24–31 khi tiếp từ trang trước. Không đổi bên theo chẵn lẻ. **E**. Chỉ dùng cho CMP-22, **không dùng cho CMP-27**.

### 10.4. Bài tập

**CMP-27, khối nền COL-10:** góc vuông, không viền, rộng 442 hoặc 919. **E**
- **Đánh số:** trong chương `Exercise 1A…1Y` (25 bài), số câu reset ở mỗi bài; có hậu tố "– mixed questions". Consolidation dùng `Exercise 1`, câu 1–21 liên tục.
- **Vị trí chữ:** tiêu đề cách mép trái ≈17–18; baseline tiêu đề ≈ đỉnh khối +33; lời dẫn thẳng tiêu đề. Trang có CMP-02: đỉnh khối y=172.
- **Ngắt:** qua cột và trang, kể cả giữa các ý của một câu. Mảnh sau **không lặp tiêu đề**, không "continued"; baseline đầu ≈ đỉnh +31. Hai khối cạnh nhau cao độc lập.
- **LaTeX:** `tcolorbox breakable, sharp corners, boxrule=0pt`; trang tĩnh tách tay.

**CMP-28, câu hỏi và ý con** (từ mép trái khối). **E**

| Thành phần | Vị trí |
|---|---|
| Số câu (TYP-NUM) | Chữ số đều bề rộng, căn phải. Khối có số câu hai chữ số: tại +39,5. Khối chỉ có số một chữ số: tại ≈+28,5 (đo trên tr.9, tr.15; M6) |
| Đề bài | +50–51 |
| Nhãn ý con (TYP-SUB) | +51 |
| Nội dung ý con | +85 |

Ý con a…n; cấp ba i, ii… Xếp 1–3 cột, tab tuỳ nội dung; nhiều cột đọc **theo hàng**. LaTeX: `enumitem` + `tasks` hoặc `tabularx`.

**CMP-16, câu đóng hộp:** ≈28×22–23, góc vuông, thay vị trí số câu (mép khối +17 đến +45). Đề vẫn tại +50–51. **16A:** viền STR-03, số accent (thử thách). **16B:** nền accent, số trắng (thử thách thêm). Inline: đỉnh ≈17 trên baseline, đáy ≈5–6 dưới, không giãn dòng. Trong các bài đã xem: câu thường → 16A → 16B ở cuối. **E**

### 10.5. CMP-33: hộp chức năng

| Biến thể | Icon | Màu tab / nền |
|---|---|---|
| 33A TECHNOLOGY | Máy tính xách tay | COL-15 / 16 |
| 33B INVESTIGATION | Mũi tên kép | COL-17 / 18 |
| 33C ACTIVITY | Tam giác phát | COL-19 / 20 |

- **Hình (S):** tab 278×36 bằng mép trái, góc trên phải bo ≈16. Icon đĩa Ø≈48, viền trắng ≈3, tâm x = mép trái +37, y = đỉnh tab +18. Chữ tiêu đề x +74. Thân ngay dưới tab, bo ≈16, không viền, FX-01. Đệm trái ≈18; baseline đầu ≈ đỉnh thân +28.
- **Đánh số:** hộp không số; ý con a…e; Activity có "The rules" 1–4.
- **Hành vi (E):** rộng một cột hoặc 919; tab giữ 278. Tự co; không thấy ngắt trang. URL màu COL-15, không gạch chân.

**Hiệu chỉnh M7 (đo trên tr.19, 24, 28), U:** đỉnh tab cách baseline đứng trước 8; baseline đầu của thân cách đỉnh tab 65; nhịp 22, giữa đoạn thêm 6; đáy cách baseline cuối 19; ý con: nhãn +18, chữ +53. Tâm biểu tượng (+37, +18,5), bán kính 25, vành trắng 3,5. Bóng thoại (CMP-31): bo 10, nét 1,2, baseline đầu dưới đỉnh 18 (cỡ nhỏ: 14, nhịp ≈15,6). Phím (CMP-35): 24×24, từ baseline−17 đến baseline+7. **S**

### 10.6. CMP-34: mẩu báo
Nền COL-21, mép dưới giấy xé, sans đậm đen cỡ lớn hơn thân. Một cột, giữa các đoạn. **E**

**Review A, B, C:** chưa có mẫu (WL-14).

---

## 11. M13–M16: Toán, bảng, hình, danh sách, Index

### 11.1. Toán

- **Số âm** mặc định dùng dấu trừ ngắn **nâng cao**, khác phép trừ. `\ng{n}`. Hiệu chỉnh trên tr.33 (M6), đơn vị U: rộng 7,5; dày 1,1; mép dưới cao 12,2 trên baseline; chừa 2,5 trước và 3 sau; nhạt hơn chữ (đen ≈65%). Trong bảng dữ liệu: rộng 5, cao 9. **S**
- **Dấu phép tính** của bản gốc rộng và mảnh hơn Times: bản dựng lấy `+ − × ÷ = →` từ Latin Modern Math (tỉ lệ 0,95; riêng × phóng 1,3, dò trên tr.9, 15, 33), khoảng cách hai ngôi 6mu, quan hệ 6,5mu. Bản gốc không nhất quán giữa các trang (hàng có × trên tr.15 hẹp hơn trên tr.33). **S**
- **Khối cao cố định** (khối bài tập, hộp EXAMPLE, bảng): đỉnh khối cách baseline đứng trước 8U; baseline sau khối cách đáy một nhịp dòng. **S**
- Kích thước dấu âm ghi ở trên thay cho ghi chú cũ "cần chồng ảnh hiệu chỉnh". Ngoại lệ trong nguồn: văn xuôi 1.10 ("7 + −3"), tr.31 câu 3h–3i, tr.36 câu 12d. Một số hình trục số dùng dấu nâng cao dài hơn.
- Toán tử `+ − × ÷ =` có khoảng đệm toán.
- **Phân số hai cỡ:** đầy đủ khi là đề bài; nhỏ khi trong dòng và hỗn số.
- **Toán riêng dòng:** căn giữa, sát trái hoặc thụt theo tab, chọn tay. Không đánh số phương trình.
- Chuỗi biến đổi căn theo `=`; chú giải ở cột phải.
- Đặt tính theo cột H T U, chữ số nhớ và mượn cỡ nhỏ.
- Chỗ trống: □ (rộng ≈14,5, cao ≈16, đáy dưới baseline 2, nét 1,1, đen ≈75%), đường kẻ dài, hoặc `_, _, _`.

### 11.2. CMP-29: bảng

| Biến thể | Cấu tạo | Ghi chú |
|---|---|---|
| **29A** dữ liệu | STR-07, **tô xen theo cột** COL-11/12, TYP-TABLE | `header=bold|plain` và căn lề khai theo từng bảng |
| **29B** lưới | Trắng hoặc trong suốt, kẻ đen mảnh, Times, đầu hàng/cột đậm; bản BIDMAS 2 cột có bullet | Bảng nhân, quy tắc |
| **29C** trục | Chỉ trục ngang và dọc; nhãn hàng xoay 90° | Bảng phép trừ |

Mẫu 29A: tr.32 ≈379×178, hàng ≈22, căn trái; tr.33 ≈361×145, hàng ≈29, căn giữa. Không số, không caption. Bảng có thể chia sang cột sau, không lặp tiêu đề. Ô trống giữ màu cột. LaTeX: `tabularray`.

### 11.3. Hình và đối tượng

| ID | Cấu tạo | Hành vi và LaTeX |
|---|---|---|
| CMP-30 hình toán | Nét đen mảnh; vùng tô (COL-13, xanh, cam nhạt); trục số, thang đo, nhiệt kế, khối trăm ô, sơ đồ nút, cung nhảy (đen, đỏ, tím), ngoặc nhọn | Trong luồng, không số, không caption. Thư viện `pic` TikZ |
| CMP-31 bóng thoại | Bóng trắng bo, viền đen, TYP-HAND; có hoặc không có nhân vật; chữ nhấn nhiều màu | Que chỉ nối tới dòng được giải thích. Asset + TikZ |
| CMP-35 phím máy tính | Ô bo góc viền đen | Inline. `tcbox` |
| CMP-36 hộp chú thích | Nền xanh nhạt, viền đen mảnh, mũi tên đỏ | Dưới trục số. Node TikZ |
| Ảnh và tranh thường | Vuông góc, không viền | Không caption |

**Hiệu chỉnh M7:** khoảng giữa "EXAMPLE" và số trên tab 22C là 3U (hẹp hơn khoảng trắng của font). Tên mục CMP-32 không phải luôn ở +73: mục "1.11" trên tr.23 đặt tên ở +93, trong khi "1.12" trên tr.24 ở +73; class nhận vị trí làm tham số.

### 11.4. Danh sách

| ID | Marker | Vị trí | Phạm vi | TT |
|---|---|---|---|---|
| CMP-13 | Vòng accent Ø≈13–14, STR-04, đáy trên baseline | Tại lề cột; chữ +28–30 | Introduction, Objectives (cấp 1) | E |
| CMP-14A | Đĩa đen Ø≈9,5, tâm cao 6 | Thẳng mép chữ cấp 1; chữ thêm ≈28 | Introduction (cấp 2) | E |
| CMP-14B | `–` đen | Thẳng mép chữ cấp 1; chữ thêm 16 | Objectives (cấp 2) | E |
| CMP-14C | Chấm nhỏ accent | Văn xuôi chương: đầu cột +≈4, chữ +29 | Nội dung chương, BYS, Summary, **mọi cấp** | E |

### 11.5. Index (CMP-37, lưới GEO-IDX)

| Cấp | Thụt từ đầu cột |
|---|---|
| Mục chính | 0 |
| Mục phụ | +16 |
| Cấp ba | +32 |
| Dòng nối (chính và phụ) | +49 |

- **Định dạng (E):** `từ khoá, 52`; en dash; số cuối thường rút gọn (`206–9`), có ngoại lệ (`23–24`, `192–202`); viết thường trừ tên riêng và viết tắt; "*see also*" nghiêng, nhiều đích ngăn bằng `;`.
- **Hành vi (E):** nhóm chữ cái không có chữ tiêu đề, thêm ≈10; tr.319 giãn thành 30–34U baseline để bốn cột bằng đáy; nhóm được tách qua cột, không lặp mục chính.
- **Trang:** CMP-01 (COL-22), CMP-10 (COL-23), **không CMP-03**; CMP-02B ở trang đầu.
- **LaTeX:** `multicols*{4}` hoặc 4 hộp ngắt tay; nhập dải trang nguyên văn.
- **Hiệu chỉnh M10:** đầu cột cách mép khối chữ 0, 238, 477, 716; nhịp 20,04; quầng 4U của CMP-02B nằm **trong** khung danh nghĩa 84–526 × 101–158; chữ tiêu đề bắt đầu x 105, baseline 141. Tr.320 các cột không bằng đáy tuyệt đối (≈1291–1293). **S**

---

## 12. M17: Vi chi tiết

| Chủ đề | Quy tắc |
|---|---|
| Ngôn ngữ | Anh–Anh, sentence case, không Oxford comma |
| Dấu nháy | Cong: `’`, `‘ ’`, `“ ”` |
| Tham chiếu | "Question **6**" (số sans đậm); "Example 13" (chữ thường); "part **c** of …"; "Technology box" (chữ thường) |
| Nhấn mạnh | Thuật ngữ mới đậm đen; "*For example:*" nghiêng, dòng riêng; chữ số được hỏi gạch chân; chữ đầu BIDMAS đỏ |
| Số và đơn vị | Thường dùng khoảng hẹp nhưng **không nhất quán**; giữ nguyên |
| Ký hiệu | `IGCSE®` (chỉ số trên) |
| Lời giải | Không có ký hiệu kết thúc |
| Liên kết | Không khung, không gạch chân (`hidelinks`) |
| Caption | Không có |

---

## 13. M18: Global Rules

| ID | Quy tắc | TT |
|---|---|---|
| GR-01 | Tiếng Anh kiểu Anh, sentence case, không Oxford comma | E |
| GR-02 | Chương 1–19 liên tục; mục `C.S` reset theo chương | E |
| GR-03 | Mỗi chương kết thúc bằng Consolidation rồi Summary, không đánh số. Consolidation mở trang mới | E |
| GR-04 | Review A, B, C sau chương 6, 12, 18 | E |
| GR-05 | ToC không chấm dẫn, không kẻ, chữ đen; **chỉ ToC ẩn folio** | E |
| GR-06 | Mọi kích thước định nghĩa theo U; pt và mm chỉ để tham khảo | Quy ước |
| GR-07 | Giao diện phẳng; ngoại lệ có bóng: CMP-19, CMP-26, CMP-33 | E |
| GR-08 | Giữ nguyên văn nội dung nguồn; lỗi nghi vấn chỉ ghi chú | Quy ước đề xuất |
| GR-09 | Nguồn raster: nhận diện font bằng so khớp metric, không tin lớp OCR | E |
| GR-10 | Họ chữ: Times, slab, sans; thêm bo tròn (CMP-33), viết tay (CMP-31), số trang trí (CMP-20) | E (phân nhóm); H (font) |
| GR-11 | Không thụt đầu đoạn, căn trái so le, tắt gạch nối; cho ngắt tay bằng `\-` ("mean-/ings") | E |
| GR-12 | Trang tĩnh được ép ngắt dòng, cột, trang để trùng mẫu | Quy ước đề xuất |
| GR-13 | Màu cấu trúc lấy từ bộ `base`/`accent` theo ngữ cảnh; CMP-33 có màu chức năng riêng | E (mẫu đã xem) |
| GR-14 | Số âm mặc định dùng dấu nâng cao; giữ ngoại lệ nguyên văn | E |
| GR-15 | Hộp CMP-22 nhiều trang chia thủ công, đánh dấu CMP-25. CMP-27 ngắt không dấu | E (hành vi nhìn thấy) |
| GR-16 | Hình, bảng, ảnh không caption, không đánh số | E (mẫu đã xem) |
| GR-17 | Example đánh số liên tục; Exercise trong chương đánh chữ; số câu reset theo Exercise | E (chương 1) |

**Quy tắc ẩn đáng nhớ:** CMP-01 căn theo trang, CMP-02 căn theo khối chữ · ToC xuống dòng bất đối xứng (chương +0, mục +22) · About và Review đậm, Index thường · khối chương trong ToC ưu tiên hơn cân cột · nhịp thường gặp giảng → Example → Exercise nhưng không bắt buộc · tên tab trên trang thật là "Before you start / Check in", dù Introduction gọi "Chapter Check in".

---

## 14. Nhật ký xung đột đã phân xử

Nguyên nhân chi tiết nằm trong file phần tương ứng.

| CF | Chủ đề | Quy tắc hiện hành | Xem tại |
|---|---|---|---|
| 01 | Bằng chứng khổ giấy (lần 1) | Gộp vào CF-16 | P2 |
| 02 | CMP-02 không theo "trang đầu" | Bật theo loại phần | P2 |
| 03 | Đệm chữ tab lệch | Khai theo preset CMP-03 | P2, P3 |
| 04 | Folio có/không | Chỉ ToC ẩn | P2 |
| 05 | CMP-01 không luôn vàng | Dải = `base` | P3 |
| 06 | COL-02 không toàn sách | Dùng `accent` | P3 |
| 07 | Có bóng đổ | GR-07 | P3 |
| 08 | Hình học tab chương khác | 4 preset | P3 |
| 09 | Cỡ chữ hero lệch theo chuỗi | ≈32U theo chiều cao chữ | P3 |
| 10 | Bề rộng khối chữ ToC | 919; ToC thụt phải ≈6 | P3 |
| 11 | Có gạch nối | GR-11 | P3 |
| 12 | Marker cấp 2 khác nhau | CMP-14A/B/C | P3 |
| 13 | Tên "Chapter Check in" | Theo trang thật | P3 |
| 14 | Baseline tên chương dao động | = đáy CMP-20 ±4 | P3 |
| 15 | Bằng chứng khổ giấy (lần 2) | Gộp vào CF-16 | P3 |
| 16 | Cỡ chữ nghiêng về 195×255 | **Không áp dụng:** người dùng giữ 210×275 | P4 |
| 17 | ToC "often" vs tiêu đề "of ten" | Giữ nguyên văn từng nơi (GR-08) trừ khi bạn quyết định sửa | P4 |
| 18 | Đáy vùng thân | y ≤ 1400 | P4 |
| 19 | Mảnh tiếp BYS hẹp hơn Summary | Kế thừa mảnh đầu | P4 |
| 20 | `parskip` 15 vs 12 | Theo loại trang | P4 |
| 21 | Thêm font bo tròn | Chỉ dùng cho CMP-33 | P4 |
| 22 | Index không có tab | Page style `index` | P4 |
| 23 | CMP-02 hộp đặc | Biến thể 02B | P4 |
| 24 | Bóng ở CMP-33 | GR-07 | P4 |
| 25 | Nhãn ý con màu xanh trong CMP-33 | Khoá màu riêng; cố định hay theo chương: H | P4 |
| 26 | Số âm dùng dấu thường | GR-14 | P4 |
| 27 | Tiêu đề bảng đậm hoặc thường | Khai theo bảng | P4 |
| 28 | Văn xuôi chương không dùng bullet vòng | CMP-14C | P4 |

---

## 15. M19: Kiến trúc triển khai

Tên gói là `mcs` (ADR-002). Bố trí theo `Book/AI_PROJECT_STRUCTURE_GUIDE.md` (nằm ở thư mục cha của dự án). API hiện hành: `docs/api-reference.md`. Đoạn mã bên dưới là phác thảo lúc phân tích; hiện thực nằm trong `src/`.

| File | Nội dung |
|---|---|
| `src/mcs.cls` | Lớp, `geometry`, tuỳ chọn class |
| `src/def/mcs-colors.def` | `COL-*`, `TINT-*` |
| `src/def/mcs-fontprofile-free.def` | Hồ sơ font tự do |
| `src/def/mcs-metrics.def` | `GEO-*`, `VR-*`, `STR-*`, `RAD-*` |
| `src/modules/mcs-core.sty` | `\mcsU`, cỡ chữ, lưới baseline, chọn bộ màu |
| `src/modules/mcs-pagedeco.sty` | CMP-01, 03, 10; page style |
| `src/modules/mcs-headings.sty` | CMP-02, 11, 32 |
| `src/modules/mcs-toc.sty` | CMP-04…09 |
| `src/modules/mcs-lists.sty` | CMP-12…15, 17 |
| `src/modules/mcs-exercises.sty` | CMP-16, 27, 28 |
| `src/modules/mcs-boxes.sty` | CMP-22…25, 33, 34 |
| `src/modules/mcs-math-figures.sty` | `\ng`, CMP-29…31, 35, 36 |
| `src/modules/mcs-opener.sty` | CMP-18…21, 26 |
| `src/modules/mcs-index.sty` | CMP-37 |
| `src/assets/` | Asset đồ hoạ |

```latex
\usepackage[paperwidth=210mm,paperheight=275mm,twoside]{geometry}
\newlength{\mcsU}
\setlength{\mcsU}{\dimexpr\paperwidth/1104\relax}
% Lề: inner = 84U, outer = 101U

\definecolor{mcsFrontBase}{HTML}{FFDE2F}
\definecolor{mcsFrontAccent}{HTML}{015584}
% \mcsTheme{<base>}{<accent>} đặt lại mcsBase, mcsAccent
\colorlet{mcsPanel}{mcsBase!42!white}
\colorlet{mcsCheck}{mcsBase!23!white}
\colorlet{mcsPattern}{mcsBase!81!white}
```

`\colorlet` tính màu ngay khi gọi, nên `\mcsTheme` phải **khai lại ba tint** sau khi đổi `mcsBase`.

**Page style cần có:** `toc-first` (CMP-01), `toc-cont` (CMP-01, 03), `front` (CMP-01, 03, 10), `opener` (CMP-10), `chapter` (CMP-01, 03, 10), `index` (CMP-01, 10).

**Asset còn thiếu (class đang dùng hình giữ chỗ hoặc không vẽ):** hoạ tiết nền và dải của từng chương · số chương trang trí · icon CMP-33 · nhân vật và tranh vẽ · ảnh. Tài nguyên từ sách gốc có thể có bản quyền; cần được phép trước khi tái sử dụng.

---

## 16. Watchlist

### Còn mở

| ID | Cần kiểm chứng | Nguồn đề xuất |
|---|---|---|
| WL-03 | Khổ in vật lý | Bản in hoặc nhà xuất bản |
| WL-06 | Màu của 19 chương; thứ tự; CMYK | File đầy đủ; nhà xuất bản |
| WL-07 | Font slab, sans, bo tròn, viết tay gốc | Font gốc |
| WL-09 | Căn, luỹ thừa, biểu thức nhiều tầng | Chương 2, 4, 8 |
| WL-12 | Hộp Puzzle | File đầy đủ |
| WL-14 | Review A, B, C | Tr.128, 220, 301 |
| WL-15 | Đồ thị trục toạ độ | Chương 11, 14 |
| WL-17 | Lỗi nguồn: giữ hay sửa | Quyết định của bạn |
| WL-18 | Khoảng 2 trang từ mở chương đến mục .1 | Tr.192–205 |
| WL-25 | Kiểu riêng của chương 19 | Tr.306–318 |
| WL-26 | Mở chương trang chẵn; trang trắng đệm | Tr.114, 132 |
| WL-27 | Màu bảng, hình, nhãn hộp có đổi theo chương không | Chương 2 trở đi |
| WL-28 | Số chương 2 chữ số; tên chương dài | Tr.181, 203 |
| WL-31 | CMP-02 với tiêu đề dài | Tr.128 |
| WL-33 | Example có reset không; mã Exercise ở chương khác | Chương 2 |
| WL-34 | Ký tự trong "Exercise 1O" (tr.19 trông như "10") | Bản in |

Số trang đề xuất suy từ ToC. File đầy đủ nằm trong `raw/`.

### Đã đóng

WL-01, 02, 04, 05, 08, 10, 11, 13, 16, 19, 20, 21, 22, 23, 24, 29, 30, 32. Một số chỉ đóng **trong phạm vi mẫu đã xem** (WL-04, 16, 21); phần dư của WL-05, 11 và 20 đã chuyển sang WL-26, WL-31 và Index.

### Danh sách lỗi nghi vấn (WL-17)

| Trang | Nội dung |
|---|---|
| ToC | Mục 1.7 "powers often" (tiêu đề tr.15 là "of ten"); mục 17.2 "Some of units of area" |
| 5 | "asses"; "to to"; "author ."; hai dấu cách ở "direct to&nbsp;&nbsp;websites"; "sports men"; "real–world" và "cross–over" (en dash); "thinking - all"; "review of chapter's key points"; "initial questions practice"; "too easy, say." |
| 18 | "1 d.p it is" |
| 21 (1.10) | "7 + −3" dùng dấu trừ thường |
| 26 | "⁻11 C" thiếu ký hiệu độ |
| 31 | 3f "17 – 12" (en dash); 3h, 3i dấu trừ thường |
| 34 | Nhãn "c" xuất hiện hai lần; "depending how many zeros" |
| 36 | "a sum&nbsp;&nbsp;is"; 12d "−14" |
| Nhiều trang | Khoảng cách trước "°C" và nhóm nghìn không nhất quán |

---

## 17. Mức sẵn sàng

Class đã hiện thực các thành phần có mẫu và được đối chiếu trên 20 trang đích. **Chưa thể cam kết một tỉ lệ giống toàn trang.** Số liệu từng trang, hạng mục chưa đạt và phần chưa kiểm chứng: `reviews/rev-001_2026-11-29_qa-audit.md`.

| Hạng mục | Tình trạng |
|---|---|
| Lề, lưới, tab, khung, màu, đánh số | Điểm đo A1, A2, A7 trên 20 trang đích đạt |
| Khổ in vật lý | Chưa kiểm chứng (WL-03) |
| Font | Font thế; chỉ Times khớp metric |
| Hoạ tiết, số chương, nhân vật, ảnh | Hình giữ chỗ; cần asset thật |
| Trang ngoài 20 trang đích | Chưa kiểm chứng |
| Review, đồ thị trục, toán phức tạp, chương 4–19 | Chưa lấy mẫu |

**Thứ tự hiệu chỉnh đã dùng:** khung trang → ToC → Introduction → thân chương → hộp → Summary → mở chương → Index.

---

<!-- sinh-tu-dong:bat-dau -->
## 18. Phụ lục: trị số hiện hành (sinh từ `src/def/`)

Phụ lục này do `tests/scripts/sync_spec.py --write` sinh ra; đừng sửa tay. Khi một trị số ở các mục trên khác với phụ lục, **phụ lục (tức mã nguồn) là trị số đang dùng**; trị số ở mục trên là số đo hoặc ước lượng tại thời điểm phân tích. Đơn vị U.

### 18.1. Kiểu chữ

| Kiểu | Mặt chữ | Cỡ | Nhịp | Giãn ngang |
|---|---|---|---|---|
| `body` | texgyretermes | 20 | 24 | 1 |
| `body-bold` | texgyretermes | 20 | 24 | 1 |
| `toc-sec` | texgyretermes | 18.97 | 26.05 | 1 |
| `index` | texgyretermes | 15.97 | 20.04 | 1 |
| `toc-ch` | RobotoSlab-Bold.otf | 18.82 | 26.05 | 1.1 |
| `toc-pnum` | texgyretermes | 18.97 | 26.05 | 0.973 |
| `toc-pnum-ch` | RobotoSlab-Bold.otf | 18.82 | 26.05 | 1.049 |
| `hero` | RobotoSlab-Bold.otf | 33.01 | 39.6 | 1.054 |
| `toc-tab` | AlphaSlabOne-Regular.otf | 19.88 | 24 | 0.992 |
| `boxtab` | AlphaSlabOne-Regular.otf | 30.35 | 36.4 | 0.999 |
| `extab` | RobotoSlab-Bold.otf | 20.08 | 24.1 | 1.061 |
| `ch` | RobotoSlab-Bold.otf | 49.45 | 59.3 | 1.089 |
| `runch` | RobotoSlab-Regular.otf | 18.61 | 22 | 0.938 |
| `h-sans` | LibreFranklin-ExtraBold.otf | 22.11 | 28 | 1.086 |
| `sec` | LibreFranklin-ExtraBold.otf | 27.62 | 27.5 | 1.077 |
| `minor` | LibreFranklin-ExtraBold.otf | 18.12 | 21.7 | 0.997 |
| `panel-h` | LibreFranklin-ExtraBold.otf | 21.85 | 26.2 | 1.029 |
| `boxsans` | LibreFranklin | 18.23 | 24 | 1.041 |
| `call` | LibreFranklin | 16.51 | 22 | 1.045 |
| `sign` | LibreFranklin-Bold.otf | 18.03 | 21.6 | 1.026 |
| `call-label` | LibreFranklin-Bold.otf | 16.51 | 22 | 1.045 |
| `folio` | LibreFranklin-Bold.otf | 20.35 | 22 | 0.927 |
| `table-sm` | RobotoCondensed-Regular.otf | 14.94 | 22 | 0.998 |
| `table` | RobotoCondensed-Regular.otf | 17.48 | 24 | 0.985 |
| `ch-badge` | QTVagaRound-Bold.otf | 60 | 60 | 1 |
| `calltitle` | QTVagaRound-Bold.otf | 25.9 | 31.1 | 1.008 |
| `body-intro` | texgyretermes | 20 | 24 | 1 |
| `runin` | texgyretermes | 20 | 24 | 0.963 |
| `qnum` | LibreFranklin-Bold.otf | 18 | 22 | 1 |
| `q-number` | LibreFranklin-ExtraBold.otf | 18 | 24 | 1 |
| `q-label` | LibreFranklin-Bold.otf | 18 | 24 | 1 |
| `runch-num` | LibreFranklin-Bold.otf | 19 | 22 | 1 |
| `hand` | ComicNeue-Regular.otf | 18 | 20 | 1 |
| `hand-sm` | ComicNeue-Regular.otf | 15 | 15.6 | 1 |

### 18.2. Màu

| Mã | HEX | Ghi chú |
|---|---|---|
| COL-01 | `#FFDE2F` | base frontmatter |
| COL-02 | `#015584` | accent frontmatter, chương 1 |
| COL-03 | `#000000` | chữ |
| COL-04 | `#FFFFFF` | nền, quầng |
| COL-05 | `#A8CF3E` | base chương 1 |
| COL-06 | `#FAA725` | base chương 2 |
| COL-07 | `#234CA2` | accent chương 2 |
| COL-08 | `#5AC6C8` | base chương 3 |
| COL-09 | `#B83135` | accent chương 3 |
| COL-10 | `#E3DEDB` | khối bài tập |
| COL-11 | `#8AC5DD` | bảng, cột đậm |
| COL-12 | `#C2DFED` | bảng, cột nhạt |
| COL-13 | `#B7DDC8` | vùng tô hình toán |
| COL-14 | `#BD2934` | đỏ nhấn (ước lượng) |
| COL-15 | `#352065` | Technology, tab |
| COL-16 | `#CBC8DD` | Technology, nền |
| COL-17 | `#008FBA` | Investigation, tab |
| COL-18 | `#D0E6F1` | Investigation, nền |
| COL-19 | `#D22C30` | Activity, tab |
| COL-20 | `#F6DCCF` | Activity, nền |
| COL-21 | `#E9E5E4` | mẩu báo |
| COL-22 | `#9DB5BE` | base backmatter |
| COL-23 | `#01265A` | accent backmatter |
| COL-24 | `#3DA3B4` | xanh lơ nhấn (ước lượng) |
| COL-25 | `#7A3775` | tím nhấn (ước lượng) |

Bộ màu (base, accent): `front` = COL-01, COL-02; `ch1` = COL-05, COL-02; `ch2` = COL-06, COL-07; `ch3` = COL-08, COL-09; `back` = COL-22, COL-23.

### 18.3. Số đo

| Khoá | Trị | Nhóm (ghi chú trong mã) |
|---|---|---|
| `geo/inner` | 84 | GEO — lưới trang |
| `geo/outer` | 101 | GEO — lưới trang |
| `geo/textwidth` | 919 | GEO — lưới trang |
| `geo/body-top` | 100 | GEO — lưới trang |
| `geo/body-bottom` | 1400 | GEO — lưới trang |
| `geo/first-baseline` | 116 | GEO — lưới trang |
| `geo/column` | 442 | GEO — lưới trang |
| `geo/gutter` | 35 | GEO — lưới trang |
| `vr/body` | 24 | VR — nhịp dọc |
| `vr/par` | 12 | VR — nhịp dọc |
| `vr/par-intro` | 15 | VR — nhịp dọc |
| `vr/item` | 6 | VR — nhịp dọc |
| `vr/question` | 12 | VR — nhịp dọc |
| `vr/display` | 12 | VR — nhịp dọc |
| `vr/toc` | 26.05 | VR — nhịp dọc |
| `str/hero` | 3.5 | STR, RAD — nét và góc bo |
| `str/halo` | 4 | STR, RAD — nét và góc bo |
| `str/qbox` | 2 | STR, RAD — nét và góc bo |
| `str/ring` | 4 | STR, RAD — nét và góc bo |
| `str/frame` | 4 | STR, RAD — nét và góc bo |
| `str/table` | 1 | STR, RAD — nét và góc bo |
| `rad/band` | 27 | STR, RAD — nét và góc bo |
| `rad/hero` | 23 | STR, RAD — nét và góc bo |
| `rad/herobar` | 9 | STR, RAD — nét và góc bo |
| `rad/tab` | 12 | STR, RAD — nét và góc bo |
| `band/left` | 55 | CMP-01 — dải đầu trang |
| `band/right` | 1049 | CMP-01 — dải đầu trang |
| `band/bottom` | 54 | CMP-01 — dải đầu trang |
| `tab/front-even/x0` | 102 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/front-even/x1` | 531 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/front-even/y0` | 37 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/front-even/y1` | 73 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/front-even/pad` | 12 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/front-even/base` | 63 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/front-odd/x0` | 571 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/front-odd/x1` | 999 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/front-odd/y0` | 37 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/front-odd/y1` | 73 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/front-odd/pad` | 17 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/front-odd/base` | 63 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/chapter-even/x0` | 102 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/chapter-even/x1` | 503 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/chapter-even/y0` | 34 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/chapter-even/y1` | 70 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/chapter-even/pad` | 17 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/chapter-even/base` | 59 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/chapter-odd/x0` | 571 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/chapter-odd/x1` | 999 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/chapter-odd/y0` | 34 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/chapter-odd/y1` | 70 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/chapter-odd/pad` | 17 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `tab/chapter-odd/base` | 59 | CMP-03 — bốn preset tab chạy: x0, x1, y0, y1, đệm chữ phía ngoài, baseline chữ |
| `folio/odd-x` | 1055.5 | CMP-10 — folio |
| `folio/odd-y` | 1386.5 | CMP-10 — folio |
| `folio/even-x` | 50 | CMP-10 — folio |
| `folio/even-y` | 1386 | CMP-10 — folio |
| `folio/radius` | 25.25 | CMP-10 — folio |
| `folio/halo` | 4 | CMP-10 — folio |
| `folio/digit-drop` | 7.5 | CMP-10 — folio |
| `hero/top` | 101 | CMP-02 — tiêu đề lớn (toạ độ y theo trang; x tính từ mép trái khối chữ) |
| `hero/bottom` | 158 | CMP-02 — tiêu đề lớn (toạ độ y theo trang; x tính từ mép trái khối chữ) |
| `hero/bar-top` | 117 | CMP-02 — tiêu đề lớn (toạ độ y theo trang; x tính từ mép trái khối chữ) |
| `hero/bar-bottom` | 141 | CMP-02 — tiêu đề lớn (toạ độ y theo trang; x tính từ mép trái khối chữ) |
| `hero/pad` | 22 | CMP-02 — tiêu đề lớn (toạ độ y theo trang; x tính từ mép trái khối chữ) |
| `hero/baseline` | 141 | CMP-02 — tiêu đề lớn (toạ độ y theo trang; x tính từ mép trái khối chữ) |
| `toc/column` | 436 | CMP-04…09 — mục lục (GEO-COL; thụt lề tính từ mép cột) |
| `toc/gutter` | 41 | CMP-04…09 — mục lục (GEO-COL; thụt lề tính từ mép cột) |
| `toc/label` | 47 | CMP-04…09 — mục lục (GEO-COL; thụt lề tính từ mép cột) |
| `toc/hang` | 22 | CMP-04…09 — mục lục (GEO-COL; thụt lề tính từ mép cột) |
| `toc/number` | 40 | CMP-04…09 — mục lục (GEO-COL; thụt lề tính từ mép cột) |
| `toc/first-hero` | 205 | CMP-04…09 — mục lục (GEO-COL; thụt lề tính từ mép cột) |
| `toc/first-cont` | 113 | CMP-04…09 — mục lục (GEO-COL; thụt lề tính từ mép cột) |
| `vr/body-intro` | 24 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `vr/prelist` | 12 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `vr/head` | 30 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `vr/note-extra` | 25 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `list/indent1` | 30 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `list/indent2` | 27 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `list/ring-x` | -22 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `list/ring-y` | 7 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `list/ring-r` | 5 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `list/disc-x` | -23 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `list/disc-y` | 6 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `list/disc-r` | 4.75 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `qbox/width` | 28 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `qbox/height` | 17 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `qbox/depth` | 5 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `qbox/depth-filled` | 6 | CMP-12…17 — hai cột, dấu đầu dòng, lời tác giả, hộp số câu |
| `sec/label` | 73 | CMP-32, CMP-11C/D — tiêu đề trong chương |
| `vr/sec-after` | 30 | CMP-32, CMP-11C/D — tiêu đề trong chương |
| `ex-block/pad` | 17 | CMP-27, CMP-28 — khối bài tập (toạ độ ngang tính từ mép trái khối) |
| `ex-block/title` | 33 | CMP-27, CMP-28 — khối bài tập (toạ độ ngang tính từ mép trái khối) |
| `ex-block/continued` | 31 | CMP-27, CMP-28 — khối bài tập (toạ độ ngang tính từ mép trái khối) |
| `ex-block/title-after` | 30 | CMP-27, CMP-28 — khối bài tập (toạ độ ngang tính từ mép trái khối) |
| `ex-block/bottom` | 19 | CMP-27, CMP-28 — khối bài tập (toạ độ ngang tính từ mép trái khối) |
| `q/number-right` | 39.5 | CMP-27, CMP-28 — khối bài tập (toạ độ ngang tính từ mép trái khối) |
| `q/digit-step` | 11 | Một chữ số hẹp hơn hai chữ số một bước này (đo trên tr.9, tr.15 so với tr.33). |
| `q/stem` | 50 | Một chữ số hẹp hơn hai chữ số một bước này (đo trên tr.9, tr.15 so với tr.33). |
| `q/box-left` | 17 | Một chữ số hẹp hơn hai chữ số một bước này (đo trên tr.9, tr.15 so với tr.33). |
| `math/ng-before` | 2.5 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `math/ng-width` | 7.5 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `math/ng-thick` | 1.1 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `math/ng-raise` | 12.2 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `math/ng-after` | 3 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `math/ng-table-width` | 5 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `math/ng-table-raise` | 9 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `math/blank-width` | 14.5 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `math/blank-height` | 16 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `math/blank-depth` | 2 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `math/blank-rule` | 1.1 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `math/blank-side` | 0 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `math/times-scale` | 1.3 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `math/times-drop` | 1 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `math/times-trim` | 2.9 | Toán: dấu âm viết cao và ô cần điền (đo trên tr.33, M6) |
| `table/pad` | 8 | CMP-29 |
| `ex-block/top` | 8 | Đỉnh khối nền xám hoặc khung hộp so với baseline đứng trước (đầu cột: 92 + 8 = 100). |
| `ex/pad` | 15 | CMP-22C — hộp Example |
| `ex/first` | 53 | CMP-22C — hộp Example |
| `ex/bottom` | 22 | CMP-22C — hộp Example |
| `ex/tab-width` | 156 | CMP-22C — hộp Example |
| `ex/tab-space` | 3 | Khoảng giữa chữ EXAMPLE và số, hẹp hơn khoảng trắng của font (đo trên tr.19, 23). |
| `ex/tab-height` | 33 | Khoảng giữa chữ EXAMPLE và số, hẹp hơn khoảng trắng của font (đo trên tr.19, 23). |
| `ex/tab-out` | 9 | Khoảng giữa chữ EXAMPLE và số, hẹp hơn khoảng trắng của font (đo trên tr.19, 23). |
| `ex/tab-up` | 7 | Khoảng giữa chữ EXAMPLE và số, hẹp hơn khoảng trắng của font (đo trên tr.19, 23). |
| `ex/tab-pad` | 17 | Khoảng giữa chữ EXAMPLE và số, hẹp hơn khoảng trắng của font (đo trên tr.19, 23). |
| `ex/tab-base` | 23 | Khoảng giữa chữ EXAMPLE và số, hẹp hơn khoảng trắng của font (đo trên tr.19, 23). |
| `ex/dots-above` | 22 | Khoảng giữa chữ EXAMPLE và số, hẹp hơn khoảng trắng của font (đo trên tr.19, 23). |
| `ex/dots-below` | 30 | Khoảng giữa chữ EXAMPLE và số, hẹp hơn khoảng trắng của font (đo trên tr.19, 23). |
| `ex/dots-left` | 14 | Khoảng giữa chữ EXAMPLE và số, hẹp hơn khoảng trắng của font (đo trên tr.19, 23). |
| `ex/dots-right` | 20 | Khoảng giữa chữ EXAMPLE và số, hẹp hơn khoảng trắng của font (đo trên tr.19, 23). |
| `rad/example` | 26 | Khoảng giữa chữ EXAMPLE và số, hẹp hơn khoảng trắng của font (đo trên tr.19, 23). |
| `rad/extab` | 13 | Khoảng giữa chữ EXAMPLE và số, hẹp hơn khoảng trắng của font (đo trên tr.19, 23). |
| `list/indent-dot` | 29 | CMP-14C — chấm accent của nội dung chương |
| `list/dot-x` | -21.5 | CMP-14C — chấm accent của nội dung chương |
| `list/dot-y` | 6 | CMP-14C — chấm accent của nội dung chương |
| `list/dot-r` | 3.5 | CMP-14C — chấm accent của nội dung chương |
| `call/tab-width` | 278 | CMP-33, hộp chức năng (đo trên tr.19) |
| `call/tab-height` | 36 | CMP-33, hộp chức năng (đo trên tr.19) |
| `rad/callout` | 16 | CMP-33, hộp chức năng (đo trên tr.19) |
| `call/icon-x` | 37 | CMP-33, hộp chức năng (đo trên tr.19) |
| `call/icon-y` | 18.5 | CMP-33, hộp chức năng (đo trên tr.19) |
| `call/icon-r` | 25 | CMP-33, hộp chức năng (đo trên tr.19) |
| `call/icon-ring` | 3.5 | CMP-33, hộp chức năng (đo trên tr.19) |
| `call/title-x` | 74 | CMP-33, hộp chức năng (đo trên tr.19) |
| `call/title-base` | 28 | CMP-33, hộp chức năng (đo trên tr.19) |
| `call/pad` | 18 | CMP-33, hộp chức năng (đo trên tr.19) |
| `call/first` | 65 | CMP-33, hộp chức năng (đo trên tr.19) |
| `call/par` | 6 | CMP-33, hộp chức năng (đo trên tr.19) |
| `call/bottom` | 19 | CMP-33, hộp chức năng (đo trên tr.19) |
| `call/part` | 35 | CMP-33, hộp chức năng (đo trên tr.19) |
| `clip/top` | 12 | CMP-34 |
| `clip/bottom` | 22 | CMP-34 |
| `str/bubble` | 1.2 | CMP-31 |
| `rad/bubble` | 10 | CMP-31 |
| `bubble/first` | 18 | CMP-31 |
| `str/key` | 1.5 | CMP-35 |
| `rad/key` | 6 | CMP-35 |
| `key/width` | 24 | CMP-35 |
| `key/height` | 17 | CMP-35 |
| `key/depth` | 7 | CMP-35 |
| `str/axis` | 1.1 | CMP-29C và CMP-30 |
| `axis/left` | 50 | CMP-29C và CMP-30 |
| `axis/right` | 77 | CMP-29C và CMP-30 |
| `axis/up` | 45 | CMP-29C và CMP-30 |
| `axis/down` | 77 | CMP-29C và CMP-30 |
| `axis/head-x` | 49 | CMP-29C và CMP-30 |
| `axis/head-y` | 25 | CMP-29C và CMP-30 |
| `axis/side-x` | 29 | CMP-29C và CMP-30 |
| `axis/side-y` | 46 | CMP-29C và CMP-30 |
| `axis/col0` | 20 | CMP-29C và CMP-30 |
| `axis/colsep` | 38 | CMP-29C và CMP-30 |
| `axis/row0` | 43 | CMP-29C và CMP-30 |
| `axis/rowsep` | 32 | CMP-29C và CMP-30 |
| `numline/tick` | 5 | CMP-29C và CMP-30 |
| `numline/label` | 23 | CMP-29C và CMP-30 |
| `numline/over` | 11 | CMP-29C và CMP-30 |
| `numline/below` | 27 | CMP-29C và CMP-30 |
| `note/pad` | 6 | CMP-36 |
| `dual/top` | 121 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/width` | 923 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/split` | 637 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `str/dual` | 4 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `rad/dual` | 33 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/head` | 78 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/first-head` | 108 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/first-plain` | 45 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/row-first` | 29 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/row-bottom` | 10 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/pad` | 33 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/left-text` | 34 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/right-num` | 26 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/right-text` | 29 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/inner` | 12 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `str/dualdot` | 2.2 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/sep-left` | 34 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/sep-right` | 23 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/tab-width` | 193 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/tab-height` | 50 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/tab-up` | 21 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `rad/dualtab` | 16 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/tab-pad` | 17 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/tab-base` | 36 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/button-r` | 13 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/prev` | 31 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `dual/next` | 27 | CMP-22B, 23, 24, 25 (đo trên tr.34–36) |
| `open/card-left` | 84 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/card-right` | 1003 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/card-top` | 83 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/card-bottom` | 1361 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `rad/card` | 40 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/num-left` | 133 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/num-top` | 111 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/num-height` | 118 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/num-width` | 50 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/title-gap` | 32 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/title-base` | 227 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/title-right` | 960 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/box-left` | 130 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/box-right` | 975 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/tab-left` | 117 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/tab-width` | 326 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/tab-up` | 7 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/first` | 78 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/last` | 33 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/text-left` | 160 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/text-right` | 568 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/col-width` | 392 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/single-width` | 400 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `open/dash-indent` | 16 | Trang mở chương: CMP-18…21, 22A (đo trên tr.7, 37, 49) |
| `idx/col1` | 0 | CMP-37, lưới GEO-IDX (đo trên tr.319, 320). Vị trí cột tính từ mép trái khối chữ. |
| `idx/col2` | 238 | CMP-37, lưới GEO-IDX (đo trên tr.319, 320). Vị trí cột tính từ mép trái khối chữ. |
| `idx/col3` | 477 | CMP-37, lưới GEO-IDX (đo trên tr.319, 320). Vị trí cột tính từ mép trái khối chữ. |
| `idx/col4` | 716 | CMP-37, lưới GEO-IDX (đo trên tr.319, 320). Vị trí cột tính từ mép trái khối chữ. |
| `idx/colwidth` | 210 | CMP-37, lưới GEO-IDX (đo trên tr.319, 320). Vị trí cột tính từ mép trái khối chữ. |
| `idx/sub` | 16 | CMP-37, lưới GEO-IDX (đo trên tr.319, 320). Vị trí cột tính từ mép trái khối chữ. |
| `idx/subsub` | 32 | CMP-37, lưới GEO-IDX (đo trên tr.319, 320). Vị trí cột tính từ mép trái khối chữ. |
| `idx/runover` | 49 | CMP-37, lưới GEO-IDX (đo trên tr.319, 320). Vị trí cột tính từ mép trái khối chữ. |
| `idx/group` | 10 | CMP-37, lưới GEO-IDX (đo trên tr.319, 320). Vị trí cột tính từ mép trái khối chữ. |
| `idx/pitch` | 20.04 | CMP-37, lưới GEO-IDX (đo trên tr.319, 320). Vị trí cột tính từ mép trái khối chữ. |
| `idx/top` | 111 | CMP-37, lưới GEO-IDX (đo trên tr.319, 320). Vị trí cột tính từ mép trái khối chữ. |

Tổng: 34 kiểu chữ, 25 màu, 240 số đo.
<!-- sinh-tu-dong:ket-thuc -->

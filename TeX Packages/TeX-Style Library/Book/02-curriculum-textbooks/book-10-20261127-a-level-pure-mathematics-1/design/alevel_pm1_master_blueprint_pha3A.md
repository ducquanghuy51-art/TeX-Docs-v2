# A-Level Pure Mathematics 1 (Cambridge) — MASTER BLUEPRINT · PHA 3A / 3B
**Hợp nhất Phần 1 → Phần 4** (chương mở đầu · nội dung chương · checklist + ôn tập cuối chương · mục lục) · SCL **v4 hợp nhất** · Đích: bộ `.cls`/`.sty` XeLaTeX/LuaLaTeX.
**Pha 3A (tài liệu này):** §0 Quy ước & sổ hợp nhất · §1 Khổ trang, lề, lưới, nhịp dọc · §2 Design Tokens · §3 Global Rules · §4 Bảng Rà soát Độ tin cậy.
**Pha 3B (gõ "TIẾP TỤC"):** Component Specs `CMP-*` + Micro-Details (Lớp 4) + Ngoại lệ (Lớp 5) + Dữ liệu cấu trúc sách + Kiến trúc triển khai.

---

## §0. Quy ước & sổ hợp nhất

| STT | Mục | Nội dung chốt |
|---|---|---|
| 1 | Đơn vị | **bp** (1 bp = 0,35278 mm = 0,99626 pt TeX). mm ghi kèm khi cần. LaTeX dùng trực tiếp `bp` |
| 2 | Hệ toạ độ | Gốc = góc trên-trái **TrimBox**, y hướng xuống. Toạ độ trim = toạ độ PDF − **8,504 bp**. Ghi "PDF" khi dùng toạ độ gốc của file |
| 3 | Nhãn tin cậy | `[EXACT]` đo trực tiếp / `[ESTIMATED]` suy từ mẫu / `[HYPOTHESIS]` suy luận chưa có dữ liệu kiểm. Mọi dòng chưa chắc đều được gom ở **§4** |
| 4 | Nguồn | **P1** Chương mở đầu (tr. 1) · **P2** Nội dung chương (tr. in 2–7) · **P3** Checklist + End-of-chapter Review (tr. 30–32) · **P4** Contents (tr. iii–v) |
| 5 | Nhiễu loại bỏ | Chữ chéo "Review Copy – Cambridge University Press" và dòng Helvetica 10 bp "Copyright Material - Review Only - Not for Redistribution" (baseline 789,4 PDF): **không dựng lại** (GR-9) |
| 6 | Quy tắc đánh số ID | Giữ nguyên ID cũ; ID mới nối tiếp; ID hợp nhất ghi rõ ở cột "Nguồn/lịch sử". Global Rules đánh `GR-1…GR-24` (GR-1…GR-10 = 10 dòng của Phần 1 theo thứ tự) |
| 7 | Hợp nhất GR trùng | GR-22 (P4) và GR-18 (P3) cùng nói về màu theo loại khối → **gộp vào GR-18**; GR-22 giữ làm bí danh trỏ tới GR-18 |

---

## §1. Khổ trang, lề, lưới, nhịp dọc

### 1.1 Khổ trang & bleed (`GEO-01`)

| STT | ID | Thuộc tính | Giá trị hợp nhất | Nhãn | Nguồn/lịch sử |
|---|---|---|---|---|---|
| 1 | GEO-01 | MediaBox / BleedBox / CropBox | 637,79 × 799,37 bp = **225,0 × 282,0 mm** | [EXACT] | P1; P4 xác nhận (mục lục cùng boxes) |
| 2 | GEO-01 | TrimBox | x 8,504 → 629,291; y 8,504 → 790,866 bp = **219,0 × 276,0 mm** (tỷ lệ 0,7935) | [EXACT] | P1, P2, P3, P4 |
| 3 | GEO-01 | Bleed | **3,0 mm (8,504 bp)** cả 4 cạnh; ảnh nền, dải header và tab đều tràn vào bleed | [EXACT] | P1; bleed toàn sách `RESOLVED` ở P2 (giữ nguyên ở mọi trang đã xem) |
| 4 | GEO-01 | Chế độ mặt in | **`twoside`**, lề gương; trang lẻ (recto) tab bên phải, trang chẵn (verso) tab bên trái | [EXACT] | P1 `[HYPOTHESIS]` → P2 `[PROMOTED]` |
| 5 | GEO-01 | Tỷ lệ chuyển đổi | mm = bp × 0,35278; bp = mm × 2,83465 | [EXACT] | P1 |

### 1.2 Bố cục dọc trang mở chương (`GEO-05`) — toạ độ trim

| STT | Vùng | y trên (bp / mm) | y dưới (bp / mm) | Cao (bp / mm) | % cao trim | Nhãn |
|---|---|---|---|---|---|---|
| 1 | Ảnh nền trần phía trên dải tối | 0 / 0 | 378,4 / 133,49 | 378,4 / 133,5 | 48,37% | [EXACT] |
| 2 | Dải tối tiêu đề (`CMP-03`) | 378,4 / 133,49 | 479,8 / 169,26 | 101,4 / 35,77 | 12,96% | [EXACT] |
| 3 | Panel mờ mục tiêu (`CMP-05`) | 479,8 / 169,26 | 652,0 / 230,01 | 172,2 / 60,75 | 22,01% | [EXACT] ±0,3 bp |
| 4 | Ảnh nền trần phía dưới panel | 652,0 / 230,01 | 782,36 / 276,0 | 130,4 / 45,99 | 16,66% | [EXACT] |

Cả 3 dải tràn từ mép trái bleed tới mép phải bleed. [EXACT] (P1). Mép trên tab = mép trên dải tối (y = 133,5 mm) và khẳng định tab **cố định y 133,5 → 142,5 mm ở mọi trang** (P2).

### 1.3 Lề, cột, trục căn trái

| STT | ID | Thông số | Giá trị hợp nhất | Nhãn | Nguồn/lịch sử |
|---|---|---|---|---|---|
| 1 | GEO-06 | Lề gương | **trong 20,00 mm (56,70 bp); ngoài 16,00 mm (45,40 bp)**. Trang lẻ: trái = trong. Trang chẵn: trái = ngoài. Vùng chữ rộng **183,0 mm (518,7 bp)** | [EXACT] (đo ở 6/6 trang P2; xác nhận 3/3 trang P3 và 3/3 trang P4) | P2 NEW |
| 2 | GEO-02 | Trục căn trái mở chương | x = **56,70 bp = 20,00 mm** từ trim trái (PDF 65,2); **= lề trong trang lẻ** → opener dùng đúng lề trong | [EXACT] | P1; P2 `[PROMOTED]` |
| 3 | GEO-03 | Hang indent trong panel mục tiêu | chữ ở x = 70,70 bp = **24,94 mm (≈ 25 mm)**; hang **14,0 bp** | [EXACT] | P1 |
| 4 | GEO-04 | Giới hạn phải chữ panel mục tiêu | ≈ **475,5 bp (167,7 mm)** từ trim trái (khoảng 474,2–476,7). Rộng hơn cột chữ chính 24,8 bp; chỉ lệch +3,1 bp với mép trái cột ghi chú trang lẻ (472,4 bp). **Thông số riêng của CMP-05/06**, không suy từ cột chính (WL-06 `RESOLVED` ở P2). Khối chữ rộng ≈ 418,8 bp (147,7 mm) tính từ trục trái; lề phải ≈ 51 mm. Cách suy: dòng dài nhất kết thúc 474,2; từ kế tiếp ("a", ≈ 7 bp) bị đẩy xuống | [ESTIMATED] ±1,3 bp | P1; P2 `[REFINED]` |
| 5 | GEO-07 | Đỉnh vùng chữ | **y = 79,4 bp PDF = 70,9 bp trim = 25,0 mm**: đỉnh nhãn hộp, đỉnh nhãn Exercise, đỉnh nhãn End-of-chapter Review, đỉnh tiêu đề mục | [EXACT] | P2 NEW; P3, P4 xác nhận |
| 6 | GEO-07 | **Quy tắc baseline dòng đầu** (thay thế công thức 0,66 × cỡ + 1,3 của P3) | **baseline dòng đầu = 78,7 + 0,77 × cỡ chữ (bp PDF)**, tức đỉnh hộp ascent của font = 78,7 PDF (70,2 trim). Khớp 4 cỡ: 13 → 88,7 (đo 89,1), 14 → 89,5 (đo 89,41), 17 → 91,8 (đo 92,0), 30 → 101,8 (đo 101,87); sai số ≤ 0,4 bp. (Hai mốc khác nhau: **79,4** là đỉnh *hộp/nhãn*, **78,7** là gốc ascent của *chữ*) | `ESTIMATED → EXACT` ±0,4 | P3 (0,66) → P4 `[PROMOTED]` |
| 7 | GEO-07 | **Đáy vùng chữ B** | **258,9 ≤ B < 263,1 mm** (tính từ đỉnh trim). Cận dưới: hộp Worked Example 1.1 kết thúc 742,5 PDF = 258,9 mm. Cận trên: ở trang iii, mục kế (Cross-topic review 1) sẽ có baseline 754,2 PDF = 745,7 trim = 263,1 mm nhưng bị đẩy sang trang sau. Dòng thấp nhất khác: baseline 737,9 PDF (trang 31) nằm trong khoảng (không mâu thuẫn). Hợp nhất P2 `≥ 258,9` và P4 `< 263,1`; không dùng cận 257,3 của P4 (yếu hơn cận P2) | [ESTIMATED] | P2 + P4 |
| 8 | GEO-08 | Cột | **cột chính 394,0 bp (139,0 mm)** bắt đầu tại lề trong; **cột ghi chú 103,0 bp (36,3 mm)** sát lề ngoài; **khe 21,7 bp (7,7 mm)**; tổng 518,7 bp | [EXACT] | P2 NEW |
| 9 | GEO-08 | Toạ độ cột (PDF → trim) | Trang lẻ: cột chính 65,2 → 459,2 PDF (56,7 → 450,7 trim); ghi chú 480,9 → 583,9 (472,4 → 575,4). Trang chẵn: cột chính 53,9 → 447,9 (45,4 → 439,4); ghi chú 469,6–470,1 → 572,6–573,1 (461,1–461,6 → 564,1–564,6) | [EXACT] | P2 |
| 10 | GEO-09 | Header | dải cao **39,0 bp = 13,76 mm** từ đỉnh trim (đáy 47,5 bp PDF, tràn lên bleed); chữ header baseline **27,8 bp trim (36,3 PDF)**; không đường kẻ; **không footer** | [EXACT] | P2 NEW (chi tiết ở CMP-07, Pha 3B) |
| 11 | GEO-10 | Bề rộng hộp | **hẹp = cột chính 394,0 bp**; **rộng = cả vùng chữ 518,7 bp**. Nét hộp 1,0 bp vẽ ở tâm nét (đường path nằm trong 0,5 bp so với mép ngoài) | [EXACT] | P2; ghi GR-20 |
| 12 | GEO-11 | **Hồ sơ thụt `ex`** (Exercise nX, trong mục) — từ lề trái cột chữ | số câu **+28,0**; chữ câu và nhãn ý a/b/c **+43,0**; nội dung ý **+58,5 bp**. Cột ý đặt theo độ rộng tự nhiên | [EXACT] | P2 NEW |
| 13 | GEO-13 | **Hồ sơ thụt `review`** (End-of-chapter Review) | số câu **+28,1–28,3**; chữ câu và nhãn ý (a, b, i, ii, iii) **+45,1–45,9 (≈ 45,3)**; chữ ý dòng đầu **+59,8–60,9 (≈ 60,3)**; **dòng nối tiếp của ý (hang) +61,4–61,6 (≈ 61,5)**; dòng nối tiếp của câu không ý +45,1–46,6. Số câu **căn trái** (số "10" bắt đầu cùng x với "1"). Chênh so với `ex`: +2,3 (chữ câu) và +3,0 (hang ý): **hai biến thể có chủ đích**, chọn theo loại khối (GR-16) | [EXACT] | P3 NEW; đo lại số liệu thụt sau hiệu chỉnh |
| 14 | GEO-12 | Công thức hiển thị | thụt trái ≈ **13,0 bp** (13,2 trang lẻ; 12,6 trang chẵn), **không căn giữa**; nhiều dòng **căn theo dấu "="** | [ESTIMATED] ±0,6 | P2 NEW |
| 15 | GEO-14 | Điểm "[n]" và dòng trích dẫn | **căn phải sát mép ngoài vùng chữ** (trang lẻ 583,9 PDF; trang chẵn 572,6–572,9), không bị thu hẹp bởi cột ghi chú | [EXACT] | P3 NEW |
| 16 | GEO-15 | Panel Checklist | x **53,9 → 572,6 PDF** (cả vùng chữ 518,7, đo ở trang chẵn), y **102,0 → 608,3 PDF** (trim 93,5 → 599,8 = 33,0 → 211,6 mm), cao **506,3 bp = 178,6 mm**; lề chữ trái trong panel **12,7 bp**. Phiên bản trang lẻ chưa quan sát: giả định gương (65,2 → 583,9) | [EXACT] (trang chẵn); [HYPOTHESIS] (gương) | P3 NEW |
| 17 | GEO-16 | Nền tô toàn trang (Checklist) | hình chữ nhật từ **đáy header (47,5 PDF) tới đáy bleed**, tràn bleed hai bên; header và tab vẽ đè lên | [EXACT] | P3 NEW |
| 18 | GEO-17 | **Khối Contents** | **354,3 bp = 125,0 mm** tính từ lề trong: lề trái chữ 65,20 (lẻ) / 53,86 (chẵn) PDF; mép phải số trang **419,53 (lẻ) / 408,19 (chẵn)**. Hẹp hơn cột chính 39,7 bp (14,0 mm) và vùng chữ (518,7): **CONFLICT có chủ đích** — thiết kế riêng cho mục lục. Quy tắc: bề rộng do từng thành phần quy định (GR-20) | [EXACT] | P4 NEW + CONFLICT |
| 19 | GEO-18 | Thụt số → chữ trong Contents | mục cấp 1 có số (chương): chữ bắt đầu **+14,0 bp** (số 1 chữ số + 2 dấu cách TNR Bold 14 = 7,0 + 3,5 + 3,5); mục cấp 2 (x.y): chữ bắt đầu **+22,0 bp** (dấu tab cố định, xác nhận ở 1.1, 2.1, 4.1, 5.5, 6.5); mục không số: **+0**. Số 2 chữ số chưa có trong mẫu | [EXACT] (1 chữ số); [HYPOTHESIS] (2 chữ số) | P4 NEW |
| 20 | GEO-19 | Số trang Contents | căn phải tại mép khối, không chấm dẫn, không đường kẻ; khoảng trống giữa chữ và số ≥ 38 bp ở dòng dài nhất | [EXACT] số trang; [ESTIMATED] khoảng 38 bp | P4 NEW |

### 1.4 Nhịp dọc (`SPC-*`)

| STT | ID | Thông số | Giá trị hợp nhất | Nhãn | Nguồn/lịch sử |
|---|---|---|---|---|---|
| 1 | SPC-01 | Leading danh sách panel mục tiêu | **13,5 bp (1,35 × 10)** chỉ cho `CMP-06` (`TYP-BODY`) | [EXACT] | P1; P2 CONFLICT tách `TYP-BODYC` |
| 2 | SPC-02 | Pitch mục danh sách panel | **14,9–15,0 bp** = 13,5 + ≈ 1,4 bp (0,14 em) | [EXACT] đo; tách [ESTIMATED] | P1 |
| 3 | SPC-03 | Baseline dải tối opener | baseline "Chapter 1" cách đỉnh dải **49,5 bp (17,46 mm)**; → baseline "Quadratics" **34,5 bp (= 1,15 × 30)**; baseline "Quadratics" cách đáy dải **17,4 bp (6,14 mm)** | [EXACT] | P1 |
| 4 | SPC-04 | Heading panel | đỉnh panel → baseline heading **22,3**; heading → mục 1 **19,5**; mục cuối → đáy panel **15,3 (±0,3)** | [EXACT] | P1 |
| 5 | SPC-05 | Đoạn văn trang thường | **leading 15,0 bp** (`TYP-BODYC`); `\parindent=0`; baseline giữa hai đoạn cách **20,67 bp = 15,0 + 5,67 bp (2,0 mm)** (4 mẫu: 20,6; 20,7; 20,67; 20,67). Con số 5,67 cũng xuất hiện ở SPC-07 (3 ngữ cảnh độc lập) | 15,0 [EXACT]; "= 2 mm" [ESTIMATED] | P2 |
| 6 | SPC-06 | Quanh tiêu đề mục | baseline tiêu đề → baseline thân đầu **16,4 bp** (16,0 giữa trang); đáy khối trên → baseline tiêu đề **24,0 bp** (sau hộp Prerequisite) và **26,0 bp** (sau rule cuối Exercise). Chưa tổng quát hoá | [EXACT] đo | P2 |
| 7 | SPC-07 | **Nhịp bài tập (đã sửa — CONFLICT P3 xử lý)** | **leading đề bài tập = 13,0 bp** (`TYP-EX`), **không phải 15,0** (P2 ghi sai vì chỉ đo hàng 1 dòng). Hàng ý (a, b, c…), đoạn và hàng từ số câu tới hàng ý đầu: **18,67 = 13,0 + 5,67**; từ hàng ý cuối sang số câu kế: **24,34 = 18,67 + 5,67**; hàng có phân số **30,0**; từ hàng phân số sang câu kế **27,17**; Q4 (số mũ cấp 2): 24,35 / 25,0 | [EXACT] | P2 (15,0 sai) → P3 CONFLICT |
| 8 | SPC-08 | Hộp ghi chú TIP / WEB LINK | header cao **19,0**; baseline thân đầu cách đáy header **14,6**; leading **13,0**; baseline cuối → đáy hộp **9,0–9,4**; xếp chồng cách nhau **14,9** | [EXACT] | P2 |
| 9 | SPC-09 | Nội dung hộp Worked Example / Explore | chữ thụt **12,3** từ mép ngoài trái hộp; cột lời bình cách mép ngoài phải **11,3** | [EXACT] | P2 |
| 10 | SPC-10 | Nhịp Checklist | dòng đơn **pitch 17,7 bp** (9 bp, không dòng gập); bullet cuối → tiêu đề nhóm **19,1**; tiêu đề nhóm → bullet đầu **17,6–17,7**; đoạn văn không bullet sau tiêu đề nhóm **18,7**. **Dòng chứa phân số không đổi pitch** (phân số tràn lên/xuống lấn dòng lân cận) | [EXACT] | P3 NEW |
| 11 | SPC-11 | Đệm panel Checklist | baseline dòng đầu cách đỉnh panel **14,9**; baseline bullet cuối → đỉnh bảng **15,1**; đáy bảng → đáy panel **36,0** (đệm đáy lớn hơn đệm đỉnh) | đo [EXACT]; quy tắc đệm [HYPOTHESIS] | P3 NEW |
| 12 | SPC-12 | Nhịp Review | baseline nhãn 93,2 → rule 100,1; rule → baseline câu 1 = **19,2** (trang 31) / **20,4** (đỉnh trang kế, câu 11) | [EXACT] | P3 NEW |
| 13 | SPC-12b | Hàng ý có nhãn chữ trong Review | pitch **19,1–19,2** (không phải 18,67); la mã/đoạn **18,7**; giữa câu **24,3–24,9**. Giải thích: nhãn Semibold cùng baseline với chữ Times làm hàng cao thêm ≈ 0,5 bp. Dùng 18,67 làm chuẩn, chấp nhận +0,5 ở hàng có nhãn chữ cái | [ESTIMATED] | P3 CONFLICT |
| 14 | SPC-13 | Pitch mục Contents cấp 2 và End-of-chapter | **17,667 bp (6,233 mm)**, không đổi trên 3 trang | [EXACT] | P4 NEW |
| 15 | SPC-14 | Pitch tới mục cấp 1 Contents | **30,18 bp (10,65 mm)** (30,17 / 30,19 / 30,17 / 30,15); mục cấp 1 → mục cấp 2 đầu **17,67**; ⇒ khoảng thêm **trước** mục cấp 1 = 30,18 − 17,67 = **12,51 bp**; giữa 3 mục tiền truyện 30,0–30,17 | [EXACT] | P4 NEW |
| 16 | SPC-15 | "Contents" → mục đầu | **30,03 bp** | [EXACT] | P4 NEW |
| 17 | SPC-16 | Ngắt trang Contents | khối chương không bị tách giữa hai trang (chương 8 gồm 7 dòng không vừa phần còn lại trang iv nên sang trang v; Cross-topic review 1 có baseline dự kiến 754,2 PDF, vượt đáy nên sang trang iv). Trang iv kết thúc baseline 682,0; trang v kết thúc 553,1 | [ESTIMATED] | P4 NEW |
| 18 | SPC-17 | Phân rã pitch Contents | 17,667 = 12,0 + 5,667; 30,18 = 17,667 + 12,51 (hoặc 24,5 + 5,667). Chưa phân biệt được leading 12,0 và 24,5 | [HYPOTHESIS] | P4 NEW |

### 1.5 Quy tắc trang (tóm tắt, chi tiết ở GR và CMP)

| STT | Quy tắc | Nhãn | Nguồn |
|---|---|---|---|
| 1 | Trang mở chương: **ẩn header, footer, số trang ở chân**; số trang chỉ nằm trong tab (CMP-04). Trang này có trong mẫu ở vị trí trang lẻ | [EXACT] cho trang quan sát | P1 |
| 2 | Chương mở ở **trang chẵn hoặc lẻ** (chương 3 ở tr. 70; chương 5 ở 116; chương 7 ở 190; chương 9 ở 238). **Giả thuyết "chương luôn mở ở trang lẻ" bị bác bỏ** → dùng `\clearpage`, không dùng `\cleardoublepage`; số trang liền mạch | chẵn/lẻ [EXACT]; "không trang trắng" [ESTIMATED] | P4 (WL-01′ RESOLVED) |
| 3 | Tiền truyện đánh số La Mã thường (i…); Contents ở iii–v; Series introduction vi, How to use this book viii, Acknowledgements x; chương 1 = trang 1 (arabic) | [EXACT] | P4 |
| 4 | Dạng trang mở chương ở trang chẵn (gương) chưa quan sát | — | WL-33 |

---

## §2. Design Tokens

### 2.1 Màu (`COL-*`)

| STT | ID | HEX / RGB | Tỷ lệ pha / nguồn | Vai trò & phạm vi hợp nhất | Nhãn | Nguồn/lịch sử |
|---|---|---|---|---|---|---|
| 1 | COL-01 | `#187893` (24,120,147) | fill vector (0,0931; 0,4693; 0,5756) khớp màu span | **Teal nhấn**: nhãn "Chapter N"; ô tab số trang; bullet ô vuông (opener) và bullet tròn (checklist); dải header trang lẻ và phần phải dải header trang chẵn; chữ tiêu đề mục (TYP-SEC); nét hình vẽ; tiêu đề "Contents", mục chương và mục tiền/hậu truyện trong Contents (cả số trang) | [EXACT] | P1; P2, P3, P4 `[REFINED]` |
| 2 | COL-02 | `#001722` (0,23,34) | fill (0; 0,08968; 0,13315); pixel (0,22,33) | **Navy**: dải tiêu đề opener (alpha 1,0); dải header **trang chẵn** từ mép trái bleed tới 154,0 mm (mainmatter) / 153,3 mm (frontmatter) | [EXACT] | P1; P2 `[REFINED]`; P4 CONFLICT (CMP-07) |
| 3 | COL-03 | `#FFFFFF` | span 0xFFFFFF | chữ tiêu đề chương, số trong tab, chữ header, chữ nhãn hộp, tiêu đề Checklist, nhãn Review | [EXACT] | P1 |
| 4 | COL-04 | `#231F20` (35,31,32) | span 0x231F20 | chữ thân và heading trong panel; thanh phân số 0,5 bp; nét vuông góc; lưới bảng Checklist; mục cấp 2 và End-of-chapter trong Contents | [EXACT] hex; gốc K100 CMYK [HYPOTHESIS] | P1; P2, P3, P4 |
| 5 | COL-05 | trắng α ≈ **0,84** (0,79–0,87 theo 5 vùng) | pixel panel so với ảnh nền: panel = α·255 + (1 − α)·ảnh; hồi quy kênh xanh hệ số 0,185 → α ≈ 0,815; trung bình 0,84. xcolor `white!84!<ảnh>`; TikZ `fill=white, fill opacity=0.84`. Mốc mẫu (225,230,243) trên ảnh (33,103,185) | **Lớp phủ panel opener** | [ESTIMATED] | P1 |
| 6 | COL-06 | — | ảnh nền, **không phải token màu** (xem IMG-01) | — | — | P1 |
| 7 | COL-07 | `#00B8CE` (0,184,206) | vector | khung và nhãn Worked Example | [EXACT] | P2 NEW |
| 8 | COL-08 | `#00AEEF` (0,174,239) | vector | lời giải Worked Example (chữ, nhãn a/b, mũi tên, đường nét đứt, viền pill B); **icon past-paper** (Review) | [EXACT] | P2 NEW; P3 `[REFINED]` |
| 9 | COL-09 | `#FED9B5` (254,217,181) | vector | nền ô lời bình và chấm dẫn | [EXACT] | P2 NEW |
| 10 | COL-10 | `#40AD49` (64,173,73) | vector | khung/nhãn Explore, viền pill A, chữ viết tay | [EXACT] | P2 NEW |
| 11 | COL-11 | `#F4A227` (244,162,39) | vector | ghi chú TIP; nhãn và đường kẻ Exercise (trong mục) | [EXACT] | P2 NEW |
| 12 | COL-12 | `#743381` (116,51,129) | vector | ghi chú WEB LINK | [EXACT] | P2 NEW |
| 13 | COL-13 | `#F15A29` (241,90,41) | vector | header và viền Key Point; chữ thuật ngữ in đậm ("completing the square") | [EXACT] | P2 NEW |
| 14 | COL-14 | `#FDDCC9` (253,220,201) | ≈ `COL-13!20!white` (R 0,14 / G 0,21 / B 0,25) | nền thân Key Point | hex [EXACT]; tỷ lệ [ESTIMATED] | P2 NEW |
| 15 | COL-15 | `#AF006E` (175,0,110) | vector | thanh nhãn và lưới bảng Prerequisite; **nhãn và rule End-of-chapter Review** (khối "ranh giới chương") | [EXACT] | P2 NEW; P3 `[REFINED]` |
| 16 | COL-16 | `#DDA7C2` (221,167,194) | ≈ `COL-15!40!white` (R 0,43 / G 0,35 / B 0,42) | nền hộp Prerequisite | hex [EXACT]; tỷ lệ [ESTIMATED] | P2 NEW |
| 17 | COL-17 | `#D7182A` (215,24,42) | vector | nhãn phương trình "(1)(2)(3)" và huy hiệu PS | [EXACT] | P2 NEW |
| 18 | COL-18 | `#EB1E3C` (235,30,60) | vector | viền pill C (Explore 1.2) | [EXACT] | P2 NEW |
| 19 | COL-19 | `#6695AC` (102,149,172) | không khớp một tỷ lệ pha đơn từ COL-01 (R 0,66 / G 0,78 / B 0,77) → **khai báo hex trực tiếp** | nền tô toàn trang Checklist; nền hàng tiêu đề bảng Checklist | [EXACT] | P3 NEW |
| 20 | COL-20 | `#E3EDEF` (227,237,239) | ≈ `COL-01!12!white` (R 0,12 / G 0,13 / B 0,15) | nền panel Checklist | hex [EXACT]; tỷ lệ [ESTIMATED] | P3 NEW |
| 21 | COL-21 | `#F47B20` (244,123,32) | vector/span | mục **Cross-topic review exercise** trong Contents (tên và số trang); **[HYPOTHESIS]** cũng là màu nhãn/rule của chính các trang Cross-topic | [EXACT] (Contents); [HYPOTHESIS] (trang Cross-topic) | P4 NEW |

**Bảng "màu theo loại khối" (hợp nhất GR-18/GR-22):** xanh lá COL-10 = khám phá · cyan COL-07/08 = lời giải mẫu · cam hổ phách COL-11 = mẹo / bài tập trong mục · tím COL-12 = liên kết web · đỏ cam COL-13 = trọng tâm · hồng/magenta COL-15 = kiến thức tiên quyết **và ranh giới cuối chương (Review)** · đỏ COL-17 = nhãn phương trình / PS · cam COL-21 = Cross-topic review · teal COL-01 = dải/nhãn chương, tiêu đề mục, TOC · COL-19/20 = Checklist. (Phần 1 ghi "màu nhấn duy nhất COL-01" chỉ đúng cho trang opener — xem CONFLICT ở §4.4.)

### 2.2 Chữ (`TYP-*`)

| STT | ID | Font | Cỡ / leading (bp) | Màu | Vai trò & ghi chú hợp nhất | Nhãn | Nguồn/lịch sử |
|---|---|---|---|---|---|---|---|
| 1 | TYP-CHNUM | Source Sans Pro **Bold** | **30** / 34,5 (tới TYP-CHTITLE) | COL-01 | "Chapter  1": text layer **2 dấu cách** giữa "Chapter" và "1"; ink+advance 133,1 bp | [EXACT] | P1 |
| 2 | TYP-CHTITLE | Source Sans Pro **Semibold** | **30** | COL-03 | "Quadratics" 146,0 bp. Nhãn dùng Bold, tiêu đề dùng Semibold | [EXACT] | P1 |
| 3 | TYP-TAB | Source Sans Pro Semibold | **8,5** | COL-03 | số trang trong tab; chữ số "1" rộng 4,3; **số La Mã thường** ("iii", "iv", "v") dùng cùng kiểu; baseline +16,0–16,1 bp dưới đỉnh tab (402,9–403,0 PDF); **tâm nhóm chữ cố định 14,75 bp từ mép ngoài trim** (1, 2 chữ số, La Mã; cả chẵn/lẻ) | [EXACT] | P1; P2, P3, P4 `[PROMOTED]` (CMP-04) |
| 4 | TYP-LOHEAD | Source Sans Pro **Bold** | **10,5** | COL-04 | "In this chapter you will learn how to:" 171,6 bp | [EXACT] | P1 |
| 5 | TYP-BODY | Times New Roman MT Std | **10 / 13,5** | COL-04 | **chỉ cho CMP-06** (danh sách mục tiêu); ragged-right; "solve quadratic equations, … in one unknown" 291,5 bp | [EXACT] | P1; P2 CONFLICT tách |
| 6 | TYP-BODYC | Times New Roman MT Std | **10 / 15,0** | COL-04 | **văn xuôi trang thường**; ragged-right; không gạch nối cuối dòng (0/39 dòng) | [EXACT] | P2 NEW |
| 7 | TYP-EX | Times New Roman MT Std | **10 / 13,0** | COL-04 | đề bài tập (Exercise) và Review (xem SPC-07, GR-17) | [EXACT] | P3 NEW |
| 8 | TYP-NOTE | Times New Roman MT Std (+Italic) | **9 / 13,0** | COL-04 | thân ghi chú lề; tiêu đề tài nguyên in nghiêng | [EXACT] | P2 NEW |
| 9 | TYP-CK | Times New Roman MT Std (+Italic, Symbol) | **9 / pitch 17,7** | COL-04 | nội dung Checklist; mũ 6,3 bp (0,7×) | [EXACT] | P3 NEW |
| 10 | TYP-CKT | Source Sans Pro **Bold** | **17** | COL-03 | "Checklist of learning and understanding" (rộng 285,6 bp), căn trái tại lề trái vùng chữ (53,9 PDF trang chẵn), baseline 92,0 | [EXACT] | P3 NEW |
| 11 | TYP-HDR | Source Sans Pro Semibold | **12** | COL-03 | header: chẵn = "Cambridge International AS & A Level Mathematics: Pure Mathematics 1" (căn trái lề ngoài); lẻ = `Chapter N: Tên` (căn phải lề ngoài, kết thúc 575,4 trim) hoặc **"Contents"** (trong ToC, x 538,2–583,9 PDF) | [EXACT] | P2 NEW; P4 `[REFINED]` |
| 12 | TYP-SEC | Source Sans Pro Semibold | **13** | COL-01 | số mục và tiêu đề cùng kiểu; giữa số và chữ **2 dấu cách**; không in đậm riêng | [EXACT] | P1 (ID trống) → P2 |
| 13 | TYP-LABEL | Source Sans Pro **Bold** | **10** | COL-03 | nhãn hộp CHỮ HOA: "EXPLORE 1.1", "WORKED EXAMPLE 1.1", "KEY POINT 1.1", "TIP", "WEB LINK", "PREREQUISITE KNOWLEDGE", "EXERCISE 1A", "END-OF-CHAPTER REVIEW EXERCISE 1" (rộng 169,8) | [EXACT] | P2 NEW; P3 `[REFINED]` |
| 14 | TYP-ITEM | Source Sans Pro **Semibold** | **10** | COL-04 | số câu và nhãn ý (a, b, i, ii, iii); trong lời giải Worked Example nhãn ý dùng COL-08 | [EXACT] | P2 NEW; P3 `[REFINED]` |
| 15 | TYP-ANS | Times New Roman MT Std **Bold** | **10** | COL-04 | chữ "Answer"; tiêu đề cột bảng Prerequisite; **tiêu đề nhóm Checklist** ("Quadratic equations can be solved by:" = 157,6 bp) | [EXACT] | P2 NEW; P3 `[REFINED]` |
| 16 | TYP-BI | Times New Roman MT Std **Bold Italic** | **10** | COL-04 | biến trong dòng nhóm đậm của Checklist ("ax² + bx + c = 0"); mũ Bold 7 | [EXACT] | P3 NEW |
| 17 | TYP-SOL | Times New Roman MT Std (+Italic, Symbol) | **10** | COL-08 | lời giải và lời dẫn lời giải ("Expanding the brackets…") | [EXACT] | P2 NEW |
| 18 | TYP-COMM | Times New Roman MT Std | **10** | COL-04 | lời bình trên nền COL-09, thụt trái 3,0 trong ô | [EXACT] | P2 NEW |
| 19 | TYP-HAND | **Tekton Pro** Regular + Oblique | **10** | COL-10 | lời giải viết tay của "Rosa" (Explore 1.1); biến in Oblique; "+", "−", "=" dùng Symbol | [EXACT] | P2 NEW |
| 20 | TYP-TERM | Times New Roman MT Std **Bold** | **10** | COL-13 | thuật ngữ mới trong thân | [EXACT] | P2 NEW |
| 21 | TYP-FIG | Times New Roman MT Std (+Italic) | **8** | COL-04 | nhãn cạnh hình vẽ; dấu trừ ở nhãn hình là **gạch en "–" có dấu cách** ("6x – 7") | [EXACT] | P2 NEW |
| 22 | TYP-KP | Times New Roman MT Std | **9** (mũ 6,3) | COL-04 | công thức trong Key Point nhỏ hơn thân 10 bp | [EXACT] | P2 NEW |
| 23 | TYP-MARK | Times New Roman MT Std **Bold** | **10** | COL-04 | điểm "[4]" (gồm ngoặc vuông), căn phải (GEO-14), trên baseline dòng cuối của câu (hoặc ý) | [EXACT] | P3 NEW |
| 24 | TYP-CITE | Times New Roman MT Std **Italic** | **10** | COL-04 | "Cambridge International AS & A Level Mathematics 9709 Paper 11 Q9 November 2011" căn phải (rộng 362,8); baseline cách dòng cuối câu 18,6–18,7; câu kế cách trích dẫn 24,8 | [EXACT] | P3 NEW |
| 25 | TYP-TOCT | Source Sans Pro Semibold | **30** | COL-01 | "Contents": x 65,2 → 178,4 (113,2 bp), baseline 101,87; chỉ ở trang đầu ToC | [EXACT] | P4 NEW |
| 26 | TYP-TOC1 | Times New Roman MT Std **Bold** | **14 / 30,18** | COL-01 | mục cấp 1 (chương, tiền truyện, hậu truyện); số trang cùng kiểu, cùng baseline. "Series introduction" = 109,9 bp (trừ dấu cách cuối 3,5); "Quadratics" = 64,9 | [EXACT] | P4 NEW |
| 27 | TYP-TOC1X | Times New Roman MT Std **Bold** | **14 / 30,18** | COL-21 | "Cross-topic review exercise 1" = 166,5 bp; không số chương; thụt 0 | [EXACT] | P4 NEW |
| 28 | TYP-TOC2 | Times New Roman MT Std Regular | **11 / 17,667** | COL-04 | mục "x.y Tên" và "End-of-chapter review exercise n" (153,4 bp); số trang cùng kiểu | [EXACT] | P4 NEW |
| 29 | TYP-MATH-I | Times New Roman MT Std **Italic** | 10 (11 trong TOC) | COL-04 | biến toán in nghiêng *a, b, c, x*; dấu "−" trong công thức dùng Symbol (U+2212) | [EXACT] | P1; P2 `[REFINED]` |
| 30 | TYP-MATH-OP | **Symbol**; **Mathematical Pi LT Std**; **MT-Extra** | 10 (11 trong TOC) | COL-04 (mũi tên COL-08) | Symbol cho + − = ≠ ÷ ° (advance "+" 5,4 bp ≈ 0,54 em). **Mathematical Pi LT Std** cho bất đẳng thức; mã glyph trong text layer: `,` = **<**, `.` = **>**, `ø` = **≤**, `ù` = **≥** (không phải ký tự thật). MT-Extra cho mũi tên chéo "ւց" (COL-08, 10 bp) | [EXACT] | P1; P2, P3 `[REFINED]` |
| 31 | TYP-SUP | Times New Roman MT Std | **0,7 × cỡ** | COL-04 | mũ cấp 1: 7 bp (cỡ 10), nâng **3,7 bp (0,37 em)**; mũ trong 11 bp: 7,69 nâng 4,18 (0,38 em); mũ trong 9 bp: 6,3; mũ Bold cỡ 10 = 7; **mũ của mũ 5 bp (0,5×)**; trong chỉ số mũ 7 bp có mũ con 4 bp (Explore 1.2); mũ sát biến (kerning 0,4) | [EXACT] | P1; P2, P3, P4 |
| 32 | TYP-BULLET | glyph "■" khai báo Source Sans Pro Regular 28 bp, advance 14,0; ink chỉ **5,5 × 5,5** | — | COL-01 | tái tạo bằng ô vuông vẽ tay thay vì glyph (opener). Bullet Checklist: STR-13 | hình học [EXACT]; cơ chế gốc [HYPOTHESIS] | P1 |
| 33 | TYP-TOC-MATH | TNR 11 + Symbol 11 + TNR Italic 11 | 11 | COL-04 | tiêu đề mục có toán: "5.1 Angles between 0° and 90°" ("°" Symbol 11, ngay sau số, không nâng); "6.1 Binomial expansion of (a + b)ⁿ" (a, b, n nghiêng; mũ n 7,69 nâng 4,18; "+" Symbol có khoảng trắng a→+ 3,4, +→b 3,1; ngoặc TNR 11). **CONFLICT:** mục 9.3 "(ax + b)ⁿ" dùng ngoặc **Symbol 12,2 bp** (≈ 1,11 ×) thấp hơn 0,34 bp, trong khi 6.1 dùng ngoặc TNR 11. Nguyên nhân: bản gốc không nhất quán (đặt tay). **Quy tắc:** dùng ngoặc TNR cùng cỡ mọi nơi; sai lệch < 1,2 bp bỏ qua | đo [EXACT]; quy tắc [ESTIMATED] | P4 NEW + CONFLICT |
| 34 | TYP-MATH (display) | `[CHƯA XUẤT HIỆN]` — công thức hiển thị dùng TNR Italic + Symbol (xem CMP-19) | — | — | `\abovedisplayskip` chưa chốt (WL-09′) | → WL-09′ | P1 |
| 35 | TYP-CAP | `[CHƯA XUẤT HIỆN]` | — | — | caption có số cho hình/bảng/đồ thị chưa xuất hiện | → WL-26 | P1 |
| 36 | Phân bậc leading tổng hợp | — | — | — | **15,0** văn xuôi (TYP-BODYC) · **13,5** danh sách mục tiêu (TYP-BODY) · **13,0** đề bài tập/Review (TYP-EX) · **13,0** ghi chú lề 9 bp (TYP-NOTE) · **pitch 17,7** Checklist 9 bp (TYP-CK) · **17,667 / 30,18** Contents (TYP-TOC2/TOC1) | [EXACT] | P1–P4 (CONFLICT TYP-BODY/BODYC/EX giải ở §4.4) |

### 2.3 Nét & hình (`STR-*`)

| STT | ID | Thông số hợp nhất | Nhãn | Nguồn/lịch sử |
|---|---|---|---|---|
| 1 | STR-01 | **Phạm vi: chỉ trang opener** — không đường kẻ, viền, bo góc, nét đứt; mọi hình chữ nhật góc vuông, không viền (bán kính 0). Các trang khác có nét 0,5–1,0 bp, nét đứt, pill bo góc (STR-05..15) | [EXACT] | P1 (scope hoá ở merge) |
| 2 | STR-02 | Tab số trang: hình chữ nhật đặc COL-01 **34,0 × 25,5 bp** kể cả bleed (12,0 × 9,0 mm); phần nhìn thấy trong trim **25,5 × 25,5 bp = 9,0 × 9,0 mm**; mép trên = mép trên dải tối (opener); mép ngoài kéo qua trim vào bleed. Trang lẻ x 603,8 → 637,8 PDF; trang chẵn 0 → 34,0 PDF; y 386,9 → 412,4 PDF (trim 133,5 → 142,5 mm) | [EXACT] | P1; P2, P4 |
| 3 | STR-03 | Bullet **ô vuông** của panel opener (CMP-06 duy nhất): vuông đặc **5,5 × 5,5** COL-01; mép trái cách trục trái **1,3**; đáy cách baseline dòng đầu **0,4 xuống dưới** (đứng trên baseline); mép phải ô → chữ **7,2** | [EXACT] | P1; P3 `[REFINED]` (không dùng chung) |
| 4 | STR-04 | Không padding trong dải tối opener; chữ đặt theo baseline (SPC-03) | [EXACT] | P1 |
| 5 | STR-05 | Khung hộp: nét **1,0 bp**, góc vuông, không bóng; nhãn tab là hình chữ nhật đặc cùng màu khung, **mép trái nhãn trùng mép ngoài trái khung, đáy nhãn trùng đỉnh khung** | [EXACT] | P2 |
| 6 | STR-06 | Pill (Explore): bo góc **bán kính 10,0**, cao **24,0** (Explore 1.1, rộng 141) hoặc **20,4** (Explore 1.2 A/B/C), nền trắng, viền **1,0** COL-10/COL-08/COL-18 | cao/bán kính (1.1) [EXACT]; (1.2) [ESTIMATED] | P2 |
| 7 | STR-07 | Lưới bảng Prerequisite: **0,5** COL-15; 3 cột bằng nhau **163,6**; lề trái chữ trong ô **5,7**; baseline hàng đầu cách đỉnh ô **12,9** | [EXACT] | P2 |
| 8 | STR-08 | Exercise: nhãn nét dày **20,5 × 69,2** COL-11; rule mảnh **0,5** COL-11 dài **394,0** ngay dưới nhãn + một rule tương tự cuối khối | [EXACT] | P2 |
| 9 | STR-09 | Nét đứt Worked Example 1.5: **0,75** COL-08, chu kỳ **2,1–2,3 on / 2,25 off** | [EXACT] | P2 |
| 10 | STR-10 | Chấm dẫn Worked Example: chấm tròn **Ø ≈ 2,9**, bước **6,05**, COL-09; **6 chấm đầu mờ dần (độ đục ≈ 0,2 → 1)**; tâm chấm cao hơn baseline 2,0; bắt đầu cách chữ toán 4,6–5,4; kéo tới mép trái ô lời bình và chui dưới ô ≈ 1,6 | chấm/bước [EXACT] (27 chấm); ramp [ESTIMATED] | P2 |
| 11 | STR-11 | Icon tròn đầu hộp ghi chú/Key Point: **Ø 20,2**, nền màu hộp, viền trắng 0,5, **tâm trên mép trái header** (lệch 0–0,4), biểu tượng trắng (bóng đèn / quả cầu / kính lúp). **Khe marker ở lề câu hỏi:** Ø **14,1**, **mép trái = mép trái cột chữ**, tâm cao hơn baseline dòng đầu **4,0–4,5**; huy hiệu PS (COL-17, chữ "PS") và past-paper (COL-08, icon) **chiếm cùng một khe** | [EXACT] | P2; P3 `[REFINED]` |
| 12 | STR-12 | Nét hình vẽ: COL-01 **1,0**; ký hiệu vuông góc **5,5 × 5,5** nét **0,5** COL-04; thanh phân số **0,5** COL-04 | [EXACT] | P2 |
| 13 | STR-13 | **Bullet tròn Checklist**: glyph ZapfDingbats ● cỡ **7,2 bp (0,8 × 9)**, COL-01; ink **Ø 5,12 bp** tại x 66,9–72,0 (lệch +0,3 so với lề chữ 66,6); tâm cao hơn baseline **2,44**; chữ bắt đầu cách điểm đầu bullet **14,2** (x = 80,8) | [EXACT] | P3 NEW |
| 14 | STR-14 | Bảng Checklist: lưới **0,75 COL-04**; hàng tiêu đề nền COL-19 cao **16,0**; hàng thân nền trắng cao **14,4–14,5**; 3 cột rộng **73,9 / 106,0 / 177,1** (tổng 357,0 = 125,9 mm); thụt trái so với panel **27,3**; chữ cột 2–3 căn trái đệm **4,0**, cột 1 căn giữa; baseline hàng thân +10,1 → +10,7 (≈ 10,4) từ đỉnh ô, hàng tiêu đề +11,6 | [EXACT] | P3 NEW |
| 15 | STR-15 | Rule Review: **0,75 COL-15** từ mép trái bleed tới mép phải bleed (0 → 637,8 PDF) tại y = **100,1 PDF (91,6 trim = 32,3 mm)**; nhãn đè lên rule (đáy nhãn 100,6) | [EXACT] | P3 NEW |

### 2.4 Lớp ảnh (`IMG-*`, z-order dưới → trên)

| STT | ID | Thành phần | Thông số | Nhãn | Nguồn |
|---|---|---|---|---|---|
| 1 | IMG-01 | Ảnh nền cả trang (opener) | JPEG CMYK **2659 × 3332 px, 300 ppi** = 637,9 × 799,4 bp, phủ MediaBox kể cả bleed. Cảnh: cầu vòm phát sáng ban đêm/chạng vạng, nửa dưới là mặt nước phản chiếu tối | [EXACT] | P1 |
| 2 | IMG-02 | Dải tối CMP-03 | vector fill COL-02, x 0 → 637,8, y 386,9 → 488,3 (PDF) | [EXACT] | P1 |
| 3 | IMG-03 | Tab CMP-04 | vector fill COL-01 | [EXACT] | P1 |
| 4 | IMG-04 | Panel CMP-05 | 6 ảnh ghép (4 mảnh 142 × 138 bp, 1 dải phải 71 × 173, 1 dải đáy 567 × 35), tất cả CMYK 300 ppi; mỗi mảnh **trùng khít từng pixel với ảnh nền cùng toạ độ**, đã pha trước trắng ≈ 84%, **không blur**; vết vòm cầu vẫn thấy. **Triển khai tương đương:** vẽ IMG-01, phủ hình chữ nhật trắng `opacity=0.84` đúng vùng panel (không tái tạo 6 mảnh) | ghép/trùng khít [EXACT]; α [ESTIMATED] | P1 |
| 5 | IMG-05 | Văn bản | trên cùng | [EXACT] | P1 |
| 6 | — | Các trang sau opener | **mọi hình là vector** (P2: không ảnh CMYK trừ chấm dẫn; P3, P4: không ảnh); màu khai báo RGB | [EXACT] | P2, P3, P4 |

---

## §3. Global Rules (hợp nhất `GR-1 … GR-24`)

| STT | ID | Quy tắc toàn cục đã chốt | Nhãn | Nguồn / xử lý khi hợp nhất |
|---|---|---|---|---|
| 1 | GR-1 | Ngôn ngữ nội dung **tiếng Anh Anh (en-GB)** ("recognise", "factorisation", "learnt") | [EXACT] | P1 |
| 2 | GR-2 | Đơn vị chuẩn **bp**; mm = bp × 0,35278 | [EXACT] | P1 |
| 3 | GR-3 | Gốc toạ độ: góc trên-trái TrimBox, y xuống; bleed 3 mm | [EXACT] | P1 |
| 4 | GR-4 | Số chương chữ số Ả Rập, nhãn "Chapter N", không số 0 đứng đầu, bộ đếm chương tăng liên tục | [EXACT] cho "Chapter 1" | P1 |
| 5 | GR-5 | Màu nhấn: **teal COL-01** là màu nhấn chính; nền tối COL-02; chữ thân COL-04. **Bản gốc P1 ("màu nhấn duy nhất") chỉ đúng cho trang opener**; các khối khác dùng bảng màu tín hiệu ở GR-18 | [EXACT] | P1 → scope hoá (xem §4.4 #8) |
| 6 | GR-6 | Font tiêu đề/nhãn: **Source Sans Pro** (Bold, Semibold, Regular — đời cũ, **không phải Source Sans 3**; `RESOLVED` ở P2); font thân: **Times New Roman MT Std** (Regular, Italic, Bold, Bold Italic) + **Symbol**; chuyên dụng: Mathematical Pi LT Std (bất đẳng thức), MT-Extra (mũi tên), **Tekton Pro** (viết tay), **ZapfDingbats Std** (bullet Checklist) | [EXACT] | P1; P2, P3 mở rộng |
| 7 | GR-7 | Hình trên **trang opener** góc vuông, không viền, không bóng. (Ngoài opener: pill bán kính 10 bp, nét 0,5–1,0 bp được phép — STR-01) | [EXACT] | P1 → scope hoá |
| 8 | GR-8 | Phong cách opener: ảnh nền tràn trang + dải tối đặc + panel kính mờ; chữ phẳng, không trang trí | [EXACT] cho opener | P1 |
| 9 | GR-9 | Watermark "Review Copy" và dòng Helvetica bản quyền **loại khỏi mọi tái tạo** | [EXACT] | P1 |
| 10 | GR-10 | Panel opener tái tạo bằng **lớp phủ trong suốt**, không dùng màu phẳng | [EXACT] | P1 |
| 11 | GR-11 | Sách **hai mặt (twoside)**, lề gương; mọi phần tử "ngoài/trong" đổi bên theo trang chẵn/lẻ | [EXACT] | P2 |
| 12 | GR-12 | Bộ đếm `chương.thứ-tự` riêng cho Explore, Worked Example, Key Point (reset theo chương — giả thuyết 1 chương); Exercise = chương + chữ cái ("1A"); mục = chương.mục; câu hỏi trong Review đánh số liên tục 1–12 xuyên trang | [EXACT]; reset sang chương 2 [HYPOTHESIS] | P2; P3 bổ sung Review |
| 13 | GR-13 | Toán dùng Times Italic + Symbol; dấu trừ U+2212 (trong nhãn hình: gạch en "–"); công thức hiển thị **không đánh số** | [EXACT] | P2 |
| 14 | GR-14 | **Ngắt từ tắt**, ragged-right cho mọi văn xuôi và danh sách (`\hyphenpenalty=10000`, `\exhyphenpenalty ≥ 5000`; 0/39 dòng P2 kết thúc gạch nối; URL không ngắt giữa "underground" và "mathematics.org") | [EXACT] | P2 `[PROMOTED]` |
| 15 | GR-15 | Font thay thế phải so metric bằng **chuỗi hiệu chuẩn** (Lớp 4: Pha 3B) | [EXACT] | P2 |
| 16 | GR-16 | **Bullet và thụt chọn theo thành phần**: opener = ô vuông STR-03; Checklist = chấm tròn STR-13; Exercise trong mục = hồ sơ `ex` (GEO-11); Review = hồ sơ `review` (GEO-13) | [EXACT] | P3 NEW |
| 17 | GR-17 | **Leading theo loại**: văn xuôi **15,0**; danh sách mục tiêu **13,5**; đề bài tập/Review **13,0**; ghi chú 9 bp **13,0**; Checklist 9 bp **pitch 17,7**; khoảng giữa hàng/đoạn trong câu bài tập = leading + **5,67 bp (2 mm)**; giữa các câu = + 5,67 nữa | [EXACT] | P3 NEW (sửa SPC-07) |
| 18 | GR-18 | **Màu theo loại khối** (gộp GR-22): COL-10 khám phá · COL-07/08 lời giải · COL-11 mẹo + bài tập trong mục · COL-12 liên kết web · COL-13 trọng tâm · COL-15 kiến thức tiên quyết + ranh giới cuối chương (Review) · COL-17 nhãn phương trình/PS · COL-21 Cross-topic · COL-01 chương/tiêu đề mục/mục lục (chương, tiền–hậu truyện) · COL-04 mục cấp 2 và End-of-chapter trong mục lục · COL-19/20 Checklist | [EXACT] (COL-21 cho trang Cross-topic [HYPOTHESIS]) | P3 GR-18 + P4 GR-22 |
| 19 | GR-19 | Điểm "[n]" và dòng trích dẫn nguồn đề **căn phải mép ngoài vùng chữ** | [EXACT] | P3 NEW |
| 20 | GR-20 | **Bề rộng nội dung do từng thành phần quy định**, không suy từ cột chính: Contents **125,0 mm**; panel Checklist **183,0 mm**; cột chính **139,0 mm**; hộp hẹp 394,0 / rộng 518,7 bp; panel opener ≈ 475,5 bp | [EXACT] | P4 NEW |
| 21 | GR-21 | **Số trang liền mạch; không ép chương mở ở trang lẻ** (`\clearpage`). La Mã thường cho tiền truyện (Contents bắt đầu iii), arabic từ chương 1 = trang 1 (`\frontmatter` → `\pagenumbering{roman}`; `\mainmatter` → `\pagenumbering{arabic}` đặt lại 1) | chẵn/lẻ [EXACT]; "không trang trắng" [ESTIMATED] | P4 NEW |
| 22 | GR-22 | **(bí danh)** → xem GR-18 | — | P4 |
| 23 | GR-23 | **Baseline dòng đầu** trong vùng chữ = 78,7 + 0,77 × cỡ chữ (PDF); thay công thức 0,66 × cỡ + 1,3 của P3 | `EXACT` ±0,4 | P4 |
| 24 | GR-24 | **Ligature chỉ fi và fl** (glyph ghép; ký tự thứ hai có advance ≈ 0–0,3 bp); **không có ff** (Bold 14: hai chữ f cách 4,78 bp = advance thường). ffi/ffl chưa quan sát. Cách tắt ff với font thay thế [HYPOTHESIS] | quan sát [EXACT]; cách tắt [HYPOTHESIS] | P4 NEW |

---

## §4. Bảng Rà soát Độ tin cậy cuối cùng

### 4.0 Mười một quyết định cần bạn xác nhận trước khi code

| STT | Câu hỏi | Mặc định đề xuất (nếu bạn không phản đối) | Liên quan |
|---|---|---|---|
| 1 | Có bản quyền/giấy phép dùng **Source Sans Pro + Times New Roman MT Std + Tekton Pro + Mathematical Pi LT Std + MT-Extra + ZapfDingbats Std** không, hay dùng font thay thế? | Thay thế: Source Sans 3 (SSP), TeX Gyre Termes hoặc STIX Two (TNR), font viết tay tự do thay Tekton, Termes Math/STIX Two Math cho toán; **bắt buộc hiệu chuẩn bằng chuỗi Lớp 4** | WL-28, GR-6, GR-15 |
| 2 | Có xuất bản **có bleed 3 mm** hay chỉ cắt về trim? | Cả hai: tuỳ chọn lớp `bleed=true/false`; mặc định `true` | GEO-01 |
| 3 | Đáy vùng chữ B (258,9 ≤ B < 263,1 mm) | **B = 261,0 mm** (chiều cao vùng chữ 236,0 mm); hiệu chỉnh khi so ngắt trang | WL-07′ |
| 4 | Trang mở chương ở **trang chẵn** (chương 3, 5, 7, 9) | gương hoá theo GR-11: tab bên trái, trục chữ theo lề ngoài trái; kiểm lại khi có mẫu | WL-33 |
| 5 | Ảnh nền opener: mỗi chương một ảnh hay một ảnh chung; màu theo chương | tham số `\chapterimage{}`; một bộ màu cho cả sách | WL-04, WL-05 |
| 6 | COL-04: RGB `#231F20` hay K100 CMYK | RGB cho màn hình; K100 khi in (`\definecolor` hai chế độ) | WL-19′ |
| 7 | Chấp nhận **5,67 bp = 2,0 mm** là khoảng cách chuẩn giữa đoạn | chấp nhận (đã xuất hiện ở 3 ngữ cảnh độc lập) | SPC-05, SPC-07 |
| 8 | Tắt ff, giữ fi/fl như bản gốc | bật `Ligatures=Common` rồi vô hiệu ff/ffi/ffl bằng quy tắc thay thế; kiểm thị giác trên "Differentiation" | GR-24, WL-18′ |
| 9 | Hộp rộng/hẹp: chọn thủ công hay tự động | tham số thủ công `[wide]`; mặc định hẹp | WL-22 |
| 10 | Ghi chú lề: neo theo đoạn hay tự do | `marginnote` neo đỉnh đoạn liên quan, dịch dọc tối đa theo khe xếp chồng 14,9 | WL-21 |
| 11 | Có cần backmatter (Answers, Glossary, Index) và tiền truyện trong lớp? | chỉ khung `\frontmatter/\mainmatter/\backmatter` + mục lục; trang cụ thể chờ mẫu | WL-14′, WL-27 |

### 4.1 Mục còn ở trạng thái `[ESTIMATED]`

| STT | ID | Mục | Giá trị hiện tại | Lý do chưa chốt | Đề xuất chốt |
|---|---|---|---|---|---|
| 1 | COL-05 | α phủ panel opener | 0,84 (0,79–0,87) | suy từ 5 vùng pixel | dùng 0,84; so mắt với mẫu |
| 2 | COL-14 | tỷ lệ pha | `COL-13!20!white` | chỉ hex chắc | khai báo hex `#FDDCC9` trực tiếp |
| 3 | COL-16 | tỷ lệ pha | `COL-15!40!white` | như trên | hex `#DDA7C2` |
| 4 | COL-20 | tỷ lệ pha | `COL-01!12!white` | như trên | hex `#E3EDEF` |
| 5 | GEO-04 | giới hạn phải panel opener | 475,5 ± 1,3 bp | suy từ ngắt dòng | dùng 475,5; kiểm khi có opener khác |
| 6 | GEO-07 | đáy vùng chữ B | 258,9 ≤ B < 263,1 mm | cận chứ không phải giá trị | mặc định 261,0 mm (quyết định #3) |
| 7 | GEO-12 | thụt công thức hiển thị | 13,0 ± 0,6 bp | đo từ baseline làm tròn | dùng 13,0 |
| 8 | SPC-02 | tách 13,5 + 1,4 | 14,9–15,0 | chỉ tổng đo được | dùng tổng 14,9 |
| 9 | SPC-05 | "5,67 bp = 2 mm" | 5,67 | số gần đúng 2 mm; xuất hiện ở SPC-05/07/12 | chấp nhận (#7) |
| 10 | SPC-12b | +0,5 bp ở hàng nhãn chữ cái | 19,1–19,2 | nghi hiệu ứng font Semibold | dùng 18,67 cho mọi hàng |
| 11 | SPC-16 | ngắt trang Contents: nhóm chương giữ nguyên | — | chưa có ca tách | `\nopagebreak` trong nhóm chương |
| 12 | GEO-19 | khoảng chữ–số trang ≥ 38 bp | 38 | chỉ biết cận dưới | không cần chấm dẫn; `\hfill` |
| 13 | STR-06 | pill Explore 1.2 cao 20,4 bp | 20,4 | chỉ 1 mẫu | dùng 20,4 |
| 14 | STR-10 | ramp 6 chấm mờ dần | 0,2 → 1 | đo thị giác | tuyến tính 6 bậc |
| 15 | TYP-TOC-MATH | quy tắc ngoặc TNR cùng cỡ | — | bản gốc không nhất quán | ngoặc TNR |
| 16 | CMP-19 | pitch công thức hiển thị (≈ 17; 20,6; 19,8) | — | đo từ baseline làm tròn | hiệu chỉnh bằng so khớp |
| 17 | CMP-19b | mũi tên minh hoạ TikZ | rộng ≈ 20,2 | thay glyph MT-Extra | TikZ 2 mũi tên |
| 18 | Lớp 4 (P1) | khoảng quanh "+ − =" | 2,7–3,2 / 3,6–4,4 bp | ánh xạ medmuskip/thickmuskip tăng 20–30% | `\medmuskip=3.0bp`, `\thickmuskip=4.0bp` thử |
| 19 | Lớp 4 (P1) | khoảng giữa chữ và toán inline | 2,5–4,2 bp | chưa đủ dữ liệu | mặc định TeX |
| 20 | Lớp 4 (P2) | khoảng mảnh số–đơn vị | ≈ 1,5 bp | ước lượng | `\,` |
| 21 | CMP-12 | cột phương trình viết tay Explore 1.1 | x ≈ 270–320 PDF | căn theo "=" | căn theo "=" |
| 22 | GR-21 / §12 | không có trang trắng; độ dài các khối suy từ hiệu số trang | — | chỉ suy từ số trang | xác nhận khi có mẫu |

### 4.2 Mục còn ở trạng thái `[HYPOTHESIS]`

| STT | ID | Giả thuyết | Dữ liệu cần để chốt | Xử lý mặc định |
|---|---|---|---|---|
| 1 | COL-04 | gốc là K100 CMYK | tệp màu/PDF in | quyết định #6 |
| 2 | TYP-BULLET | glyph "■" Source Sans Pro 28 bp bị cắt thành ô 5,5 | — | vẽ ô vuông 5,5 bp |
| 3 | CMP-03 | dải tối có chiều cao cố định 101,4 bp và neo thế nào khi tiêu đề 2 dòng | opener tiêu đề dài | neo đáy, dải cao thêm 34,5 bp mỗi dòng |
| 4 | CMP-02 | ảnh nền khác nhau mỗi chương; màu theo chương | opener khác | `\chapterimage` |
| 5 | CMP-13 | hộp hẹp/rộng do tác giả quyết định | nhiều Worked Example | tham số `[wide]` |
| 6 | CMP-15/16 | neo dọc lỏng của ghi chú | nhiều trang có ghi chú | quyết định #10 |
| 7 | GR-12 | bộ đếm reset theo chương | chương 2 | `\counterwithin` |
| 8 | SPC-11 | đệm panel Checklist (14,9 / 15,1 / 36,0) | Checklist khác | dùng số đo |
| 9 | SPC-17 | 17,667 = 12,0 + 5,667; 30,18 = 17,667 + 12,51 | — | dùng số đo, không dùng phân rã |
| 10 | GEO-15 | panel Checklist trang lẻ là ảnh gương | Checklist ở trang lẻ | gương |
| 11 | GEO-18 | thụt số–chữ khi số 2 chữ số | chương ≥ 10, mục x.10 | thụt cố định +14,0/+22,0 |
| 12 | CMP-07 | dải navy chẵn kết thúc 153,3 mm (frontmatter) so với 154,0 mm (mainmatter) do master page khác | trang tiền truyện khác | tham số `\hdrdarkend` theo phần |
| 13 | COL-21 | trang Cross-topic dùng nhãn/rule cam COL-21 | trang Cross-topic | cam COL-21 |
| 14 | GR-24 | cách tắt ff trên font thay thế | thử thị giác | quyết định #8 |
| 15 | WL-28 | font thay thế đủ gần metric | chuỗi hiệu chuẩn Lớp 4 | quyết định #1 |

### 4.3 Watchlist `[OPEN]` (26 mục, kế thừa từ SCL v4)

Mức ưu tiên: **C** = chặn code/ảnh hưởng nền tảng; **N** = nên chốt trước khi hoàn thiện; **T** = có thể trì hoãn.

| STT | ID | Mục cần kiểm chứng | Ưu tiên | Mặc định nếu không có dữ liệu |
|---|---|---|---|---|
| 1 | WL-04 | tiêu đề chương dài/2 dòng; chương ≥ 10; "Chapter 10+" | N | neo đáy, dải cao hơn |
| 2 | WL-05 | màu/ảnh khác nhau giữa chương | T | một bộ màu, ảnh tham số |
| 3 | WL-07′ | đáy vùng chữ B | **C** | 261,0 mm |
| 4 | WL-08′ | cấp tiêu đề dưới mục (x.y.z) | T | TOC 2 cấp; `\subsection*` cùng kiểu TYP-SEC |
| 5 | WL-09′ | `\abovedisplayskip`/`\belowdisplayskip`, ngắt công thức dài | N | hiệu chỉnh theo pitch CMP-19 |
| 6 | WL-14′ | trang tiền truyện (Series introduction vi, How to use this book viii, Acknowledgements x), trang tiêu đề i–ii | T | khung rỗng |
| 7 | WL-15′ | danh sách bullet/đánh số lồng nhau | T | dùng STR-13 |
| 8 | WL-17′ | chuỗi heading panel opener cố định mọi chương | T | hằng chuỗi |
| 9 | WL-18′ | ffi/ffl; cách tắt ff | N | quyết định #8 |
| 10 | WL-19′ | COL-04 K100 hay RGB | N | quyết định #6 |
| 11 | WL-20 | kích thước nhãn Explore (76,5 × 22,7 vs 79,4 × 23,3) | T | tự co theo chữ, đệm 8,5 bp |
| 12 | WL-21 | neo dọc ghi chú lề; xếp chồng; hết chỗ | N | quyết định #10 |
| 13 | WL-22 | hộp hẹp/rộng; hộp ngắt trang; hộp hai trang | N | tham số thủ công |
| 14 | WL-23 | chấm dẫn: ramp mờ dần; hàng không lời bình | T | tuyến tính 6 bậc |
| 15 | WL-24″ | Common errors / Summary / hộp cuối chương khác | T | chưa dựng |
| 16 | WL-25′ | Exercise 1B+, chữ cái theo mục, đáp án, rule đóng cuối khối | N | chữ cái tăng theo mục; rule đóng như STR-08 |
| 17 | WL-26 | caption có số cho hình/bảng/đồ thị | T | không caption |
| 18 | WL-27 | backmatter: Answers 286–316, Practice paper 284, Glossary 317, Index 319 (định dạng) | T | khung `\backmatter` |
| 19 | WL-28 | thay thế font | **C** | quyết định #1 |
| 20 | WL-29 | chiều cao panel Checklist: nội dung + 36,0 hay cố định 178,6 mm | N | nội dung + 36,0 |
| 21 | WL-30 | Checklist dài hơn 1 trang | T | không hỗ trợ |
| 22 | WL-31 | câu có cả marker PS và past-paper; số câu 2 chữ số | T | một marker/khe |
| 23 | WL-32 | trang Cross-topic review: dạng trang, nhãn/rule cam COL-21 | N | cam COL-21 theo dạng Review |
| 24 | WL-33 | trang mở chương ở trang chẵn (chương 3, 5, 7, 9) | **C** | gương hoá theo GR-11 |
| 25 | WL-34 | Contents với số 2 chữ số, tiêu đề gập dòng | T | thụt cố định +14,0/+22,0 |
| 26 | WL-35 | dải navy chẵn: 153,3 hay 154,0 mm | T | tham số theo phần |

### 4.4 Sổ xử lý `[CONFLICT]` đã gộp (không còn mâu thuẫn mở)

| STT | Xung đột | Nguyên nhân | Phương án hợp nhất (đã tích hợp) |
|---|---|---|---|
| 1 | SPC-07: leading bài tập 15,0 (P2) so với 13,0 (P3) | P2 chỉ đo hàng 1 dòng | 13,0 (TYP-EX); 18,67 = 13,0 + 5,67; 24,34 = 18,67 + 5,67 (SPC-07, GR-17) |
| 2 | TYP-BODY 13,5 / BODYC 15,0 / EX 13,0 | khác ngữ cảnh, có chủ đích | tách ba kiểu (TYP-BODY chỉ CMP-06; TYP-BODYC văn xuôi; TYP-EX đề bài tập) |
| 3 | GEO-07 công thức baseline (0,66 × cỡ + 1,3 so với 78,7 + 0,77 × cỡ) | công thức P3 sai 1,4 bp ở cỡ 30 | 78,7 + 0,77 × cỡ (GR-23) |
| 4 | GEO-07 đáy B: ≥ 258,9 (P2) / ≥ 257,3 (P4) | hai cận khác nhau | lấy 258,9 ≤ B < 263,1 |
| 5 | GEO-17 (Contents 354,3) so với cột chính 394,0 | thiết kế riêng cho mục lục | thành phần tự quy định bề rộng (GR-20) |
| 6 | GEO-11 (`ex`) so với GEO-13 (`review`) | hai loại khối, thụt chênh +2,3/+3,0 | hai hồ sơ (GR-16) |
| 7 | STR-03 ô vuông so với STR-13 chấm tròn | bullet theo thành phần | scope từng loại (GR-16) |
| 8 | GR-5 "màu nhấn duy nhất COL-01" (P1) | P1 chỉ có 1 trang | scope hoá về opener; GR-18 |
| 9 | CMP-07 dải navy chẵn 153,3 (Contents) vs 154,0 mm (chương) | master page khác (HYPOTHESIS) | tham số `\hdrdarkend` |
| 10 | TYP-TOC-MATH: ngoặc Symbol 12,2 (mục 9.3) vs TNR 11 (mục 6.1) | bản gốc không nhất quán | dùng TNR |
| 11 | WL-01: "chương luôn mở ở trang lẻ" | chương 3 mở ở tr. 70 | bác bỏ (GR-21) |
| 12 | SPC-12b: hàng ý Review 19,1–19,2 vs 18,67 | nhãn Semibold | chuẩn 18,67 |
| 13 | STR-01 "không có đường kẻ/bo góc" | chỉ đúng với opener | scope hoá |
| 14 | STR-11 hai kích thước (icon Ø 20,2; khe marker Ø 14,1) | hai thành phần dùng cùng ID | giữ cả hai trong cùng dòng, phân biệt theo ngữ cảnh |
| 15 | GR-7 "mọi hình góc vuông" | chỉ opener | scope hoá |
| 16 | GEO-09/CMP-04 cho trang đầu: header "Chapter N: Tên" so với "Contents" | running head phụ thuộc phần | TYP-HDR: giá trị theo phần |

---

**[CÒN TIẾP — GÕ "TIẾP TỤC" ĐỂ XUẤT PHA 3B]**
*(Pha 3B: Component Specs `CMP-01…CMP-24` · Micro-Details Lớp 4 (gồm toàn bộ chuỗi hiệu chuẩn) · Ngoại lệ Lớp 5 · Dữ liệu cấu trúc sách · Kiến trúc triển khai.)*

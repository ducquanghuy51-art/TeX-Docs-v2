# A-Level Pure Mathematics 1 (Cambridge) — Master Spec · PHẦN 2 / N · DELTA
**Phạm vi:** Nội dung chương (Chapter 1, trang in 2–7) · **Chế độ sổ cái:** `DELTA` (SCL v2 = SCL v1 + bảng delta bên dưới) · **Đơn vị:** bp (1 bp = 0,35278 mm); toạ độ theo **TrimBox** (gốc trên-trái trim, y hướng xuống = toạ độ PDF − 8,504 bp). Cùng bộ boxes như Phần 1 (Trim 219 × 276 mm, bleed 3 mm) trên cả 6 trang. Watermark "Review Copy" bị loại như Phần 1 (GR-9).

**Kiểm kê trang:**

| STT | Trang PDF | Trang in | Chẵn/lẻ | Nội dung | Ghi chú |
|---|---|---|---|---|---|
| 1 | 1 | 2 | verso (chẵn) | Hộp Prerequisite Knowledge, đoạn "Why do we study quadratics?", ghi chú WEB LINK | tab ở trái |
| 2 | 2 | 3 | recto (lẻ) | Mục 1.1, Explore 1.1, Worked Example 1.1, TIP | tab ở phải |
| 3 | 3 | 4 | verso | Worked Example 1.2, 1.3 (hộp rộng) | không có ghi chú lề |
| 4 | 4 | 5 | recto | Worked Example 1.4 (rộng, có hình), Explore 1.2, TIP | |
| 5 | 5 | 6 | verso | Exercise 1A, TIP, WEB LINK, bắt đầu mục 1.2 | |
| 6 | 6 | 7 | recto | Key Point 1.1, minh hoạ hoàn thiện bình phương, Worked Example 1.5 (rộng) | |

Lưu ý nguồn: file tên "contents" nhưng **không phải Mục lục sách**; đây là các trang nội dung chương. Mục lục (ToC) vẫn chưa xuất hiện.

---

## A. Giải mã Watchlist từ lượt trước

| STT | WL | Kết quả ở Phần 2 | Trạng thái |
|---|---|---|---|
| 1 | WL-01 (oneside/twoside, tab chẵn, trang trắng đệm) | **`twoside` xác nhận.** Lề đối xứng gương: lề trong 20,0 mm, lề ngoài 16,0 mm. Tab ở **mép trái trên trang chẵn, mép phải trên trang lẻ**. Header khác nhau chẵn/lẻ (xem CMP-07). Chương mở ở trang lẻ (trang 1) nhất quán nhưng chưa thấy chương mở ở trang chẵn; trang trắng đệm chưa thấy | `[RESOLVED]` phần twoside/tab; `[OPEN]` còn: trang trắng đệm, quy tắc "chương luôn mở ở trang lẻ" |
| 2 | WL-02 (header/footer thường) | Có **header** (dải cao 39,0 bp); **không có footer, không có số trang ở chân, không có đường kẻ**. Số trang chỉ nằm trong tab. Header lẻ hiện "Chapter 1: Quadratics" (không đổi theo mục 1.1/1.2); header chẵn hiện tên sách | `[RESOLVED]` |
| 3 | WL-03 (tab: số trang hay số chương; căn chữ số 2 chữ số) | Số trong tab là **số trang** (2, 3, 4, 5, 6, 7 trong khi chương = 1). Vị trí chữ số **đối xứng gương**: lệch 2,0–2,1 bp về phía mép trong của trang so với tâm phần nhìn thấy của tab. Chưa có số trang 2 chữ số | ngữ nghĩa `[RESOLVED]`; căn 2 chữ số `[OPEN]` |
| 4 | WL-04 (tiêu đề chương dài) | Không có trang mở chương mới | `[OPEN]` |
| 5 | WL-05 (màu/ảnh theo chương) | Chỉ 1 chương. Tuy nhiên COL-01 và COL-02 tái dùng trong header (dải teal / dải navy) | `[OPEN]` |
| 6 | WL-06 (giới hạn phải panel mục tiêu) | Cột chữ chính trên trang thường rộng 394,0 bp, kết thúc ở 450,7 bp từ trim trái (trang lẻ), cột ghi chú bắt đầu ở 472,4 bp. Panel mục tiêu (GEO-04 ≈ 475,5 bp) **rộng hơn cột chữ chính 24,8 bp** và gần mép trái cột ghi chú (xem CONFLICT C-3) | `[RESOLVED]` (là thông số riêng của CMP-05/06, tách khỏi cột chữ chính) |
| 7 | WL-07 (lề, khối chữ, vùng ghi chú, cột) | Lề trong 20,0 / ngoài 16,0 / đỉnh vùng chữ 25,0 mm; cột chữ 139,0 mm + cột ghi chú 36,3 mm + khe 7,7 mm. Lề đáy chưa xác định chính xác (≥ 258,9 mm tính từ đỉnh trim, tức lề dưới ≤ 17,1 mm) | `[RESOLVED]` trừ lề đáy → `[OPEN]` (ước lượng) |
| 8 | WL-08 (section/subsection) | Mục cấp 1 ("1.1  Solving…", "1.2  Completing the square") và tiêu đề không đánh số ("Why do we study quadratics?") cùng một kiểu chữ. Cấp 1.1.1 chưa xuất hiện | cấp 1 `[RESOLVED]`; cấp sâu hơn `[OPEN]` |
| 9 | WL-09 (công thức hiển thị, font toán) | Công thức hiển thị **không đánh số**, **lệch trái** (thụt ≈ 13 bp, không căn giữa), nhiều dòng **căn theo dấu "="**. Font toán Times Italic + Symbol; dấu bất đẳng thức lấy từ Mathematical Pi LT Std; mũi tên từ MT-Extra | `[RESOLVED]` định tính; `\abovedisplayskip` chính xác `[OPEN]` |
| 10 | WL-10 (hộp) | Đã thấy 6 loại: Prerequisite Knowledge, Explore, Worked Example, Key Point, TIP, WEB LINK. Chưa thấy: hộp ngắt trang, các hộp khác (lỗi thường gặp, tóm tắt…) | `[RESOLVED]` cho 6 loại; chung `[OPEN]` → WL-22, WL-24 |
| 11 | WL-11 (bài tập) | Đã thấy khối Exercise 1A: nhãn, quy tắc đường kẻ, đánh số câu, ý a–f theo cột, huy hiệu "PS". Chưa thấy Exercise 1B, đáp án | `[RESOLVED]` cấu trúc; chung `[OPEN]` → WL-25 |
| 12 | WL-12 (hình, bảng, caption) | Hình vẽ nét teal 1,0 bp không có caption; bảng Prerequisite có lưới 0,5 bp. Chưa thấy caption đánh số hay đồ thị có trục | `[OPEN]` → WL-26 |
| 13 | WL-13 (bộ đếm) | Bộ đếm theo kiểu `chương.thứ-tự`, riêng cho từng loại (Explore 1.1, 1.2; Worked Example 1.1–1.5; Key Point 1.1), **reset theo chương** (giả thuyết, 1 chương). Exercise 1A = chương + chữ cái | một phần `[RESOLVED]`; reset khi sang chương 2 `[OPEN]` |
| 14 | WL-14 (frontmatter, ToC) | Không xuất hiện | `[OPEN]` |
| 15 | WL-15 (danh sách khác, bullet ô vuông) | Không có bullet ô vuông trong trang nội dung. Có danh sách đánh số theo câu (số + chữ a–f nét Semibold). Danh sách lồng nhau dạng bullet chưa thấy | `[OPEN]` |
| 16 | WL-16 (tham chiếu chéo) | "Worked example 1.5" là chữ thường, không màu, không liên kết trực quan; nhãn phương trình "(1) (2) (3)" màu đỏ COL-17; URL ở ghi chú viết chữ thường dạng thuần | `[RESOLVED]` |
| 17 | WL-17 (heading cố định; khối "Before you start") | Khối **Prerequisite Knowledge** đặt ngay trang sau panel mở chương. Chuỗi heading panel ở chương khác chưa kiểm | khối `[RESOLVED]`; chuỗi cố định `[OPEN]` |
| 18 | WL-18 (ligature fi, bản Source Sans) | Text layer không có U+FB01 và các từ "fixed", "first", "coefficients" trích xuất bình thường; không kết luận được từ text. Tên font vẫn là `SourceSansPro-*` (**Source Sans Pro** đời cũ, không phải Source Sans 3) | bản Source Sans Pro `[RESOLVED]`; ligature `[OPEN]` |
| 19 | WL-19 (COL-04 K100; bleed toàn sách; hồ sơ màu) | Mọi hình ở 6 trang này là vector (không ảnh CMYK trừ chấm dẫn); màu khai báo RGB. TrimBox/Bleed 3 mm giữ nguyên ở cả 6 trang | bleed toàn sách `[RESOLVED]`; K100 `[OPEN]` |

---

## B. Nhật ký chi tiết Delta

### §1 — Khổ trang, lề, lưới, nhịp dọc

**Thẻ `[PROMOTED]` (HYPOTHESIS → EXACT):** "Chế độ mặt in" ở Phần 1 (1.1-4) → **`twoside`**.
**Thẻ `[PROMOTED]`:** GEO-02 (trục căn trái mở chương 20,0 mm) khớp với **lề trong trang lẻ = 20,0 mm** → quy tắc: opener dùng đúng lề trong.

| STT | Thẻ | ID | Thông số | Nhãn |
|---|---|---|---|---|
| 1 | `[NEW]` | GEO-06 | Lề gương: **trong 20,00 mm (56,70 bp); ngoài 16,00 mm (45,40 bp)**. Trang lẻ: trái = trong. Trang chẵn: trái = ngoài. Vùng chữ rộng **183,0 mm (518,7 bp)** | [EXACT] (đo ở 6/6 trang) |
| 2 | `[NEW]` | GEO-07 | Đỉnh vùng chữ: **y = 79,4 bp (PDF) = 70,9 bp trim = 25,0 mm**; đỉnh nhãn hộp, đỉnh nhãn Exercise và đỉnh tiêu đề mục đều ở đây. Đáy vùng chữ: hộp thấp nhất kết thúc ở 742,5 bp PDF = 258,9 mm trim → đáy vùng chữ **≥ 258,9 mm** | đỉnh [EXACT]; đáy [ESTIMATED] (cận dưới; mốc: Worked Example 1.1) |
| 3 | `[NEW]` | GEO-08 | Cột chữ chính **394,0 bp = 139,0 mm**, bắt đầu tại lề trong. Cột ghi chú **103,0 bp = 36,3 mm**, sát lề ngoài. Khe giữa hai cột **21,7 bp = 7,7 mm** | [EXACT] (trang lẻ: 65,2→459,2; ghi chú 480,9→583,9. Trang chẵn: 53,9→447,9; ghi chú 469,6–470,1→572,6–573,1) |
| 4 | `[NEW]` | GEO-09 | Header: dải cao **39,0 bp = 13,76 mm** từ đỉnh trim (47,5 bp PDF, tràn lên bleed). Chữ header: baseline **27,8 bp trim** (36,3 PDF) | [EXACT] |
| 5 | `[NEW]` | GEO-10 | Hộp có 2 bề rộng: **hẹp = cột chữ chính (394,0 bp)**, **rộng = cả vùng chữ (518,7 bp)**. Nét hộp 1,0 bp vẽ ở tâm nét (đường path nằm trong 0,5 bp so với mép ngoài) | [EXACT] |
| 6 | `[NEW]` | GEO-11 | Thụt đề bài tập (tính từ lề trái cột chữ): số câu **+28,0 bp**, chữ câu hỏi và nhãn a/b/c **+43,0 bp**, nội dung ý **+58,5 bp**. Cột ý a/b/c đặt theo độ rộng tự nhiên (xem CMP-17) | [EXACT] |
| 7 | `[NEW]` | GEO-12 | Công thức hiển thị thụt trái ≈ **13,0 bp** (13,2 trang lẻ; 12,6 trang chẵn) so với lề trái cột chữ, không căn giữa | [ESTIMATED] ± 0,6 bp |
| 8 | `[REFINED]` | GEO-04 | Giới hạn phải chữ panel mục tiêu ≈ 475,5 bp (167,7 mm): rộng hơn cột chữ chính (kết thúc 450,7 bp) 24,8 bp; chỉ lệch +3,1 bp so với mép trái cột ghi chú trang lẻ (472,4 bp). Giữ là thông số riêng | [ESTIMATED] |

**Nhịp dọc (`SPC-`):**

| STT | Thẻ | ID | Thông số | Nhãn |
|---|---|---|---|---|
| 1 | `[NEW]` | SPC-05 | Chữ thân trang thường: **leading 15,0 bp** (1,5 × 10). **Không thụt đầu dòng** (`\parindent=0`). Khoảng cách giữa đoạn: baseline cách nhau **20,67 bp** = 15,0 + **5,67 bp (2,0 mm)** (4 mẫu: 20,6; 20,7; 20,67; 20,67) | leading [EXACT]; 2 mm [ESTIMATED] |
| 2 | `[NEW]` | SPC-06 | Tiêu đề mục: baseline → baseline thân đầu tiên **16,4 bp** (16,0 giữa trang). Khoảng từ đáy khối phía trên tới baseline tiêu đề **24,0 bp** (sau hộp Prerequisite) và **26,0 bp** (sau đường kẻ cuối Exercise) | [EXACT] đo; chưa tổng quát hoá |
| 3 | `[NEW]` | SPC-07 | Nhịp bài tập: dòng **15,0**; hàng ý (a, b, c…) và từ số câu tới hàng ý đầu **18,67 bp** (= 15,0 + 3,67); từ hàng ý cuối sang số câu kế **24,34 bp** (= 18,67 + 5,67); hàng có phân số **30,0 bp**; từ hàng phân số sang câu kế 27,17 bp | [EXACT] (Q1 18,67 / 24,34; Q2 30,0 / 27,18; Q3 30,0 / 27,16; Q4 24,35 / 25,0 vì có số mũ cấp 2) |
| 4 | `[NEW]` | SPC-08 | Hộp ghi chú (TIP/WEB LINK): header cao **19,0 bp**; baseline thân đầu tiên cách đáy header **14,6 bp**; leading **13,0 bp**; từ baseline cuối tới đáy hộp **9,0–9,4 bp**. Hai ghi chú xếp chồng cách nhau **14,9 bp** (Exercise 1A) | [EXACT] |
| 5 | `[NEW]` | SPC-09 | Hộp Worked Example/Explore: chữ nội dung thụt **12,3 bp** từ mép ngoài trái hộp; cột lời bình cách mép ngoài phải **11,3 bp** | [EXACT] |
| 6 | `[CONFLICT]` | TYP-BODY / SPC-01 | Phần 1: leading **13,5 bp** (danh sách panel). Phần 2: thân trang thường **15,0 bp**. **Nguyên nhân:** hai ngữ cảnh khác nhau (danh sách mục tiêu trong panel mờ vs văn xuôi trang nội dung), do thiết kế có chủ đích. **Quy tắc tổng quát hoá:** `TYP-BODY` giữ 10/13,5 chỉ cho `CMP-06`; thêm **TYP-BODYC** 10/15,0 cho mọi văn xuôi còn lại; ghi chú lề dùng 9/13,0 (TYP-NOTE) | [EXACT] |

### §2 — Design tokens

**2.1 Màu (nối tiếp COL-05)**

| STT | Thẻ | ID | HEX / RGB | Vai trò | Nhãn |
|---|---|---|---|---|---|
| 1 | `[NEW]` | COL-07 | `#00B8CE` (0,184,206) | khung và nhãn Worked Example | [EXACT] vector |
| 2 | `[NEW]` | COL-08 | `#00AEEF` (0,174,239) | lời giải trong Worked Example (chữ, nhãn a/b, mũi tên, đường nét đứt, viền pill B) | [EXACT] |
| 3 | `[NEW]` | COL-09 | `#FED9B5` (254,217,181) | nền ô lời bình và chấm dẫn | [EXACT] |
| 4 | `[NEW]` | COL-10 | `#40AD49` (64,173,73) | khung/nhãn Explore, viền pill A, chữ viết tay | [EXACT] |
| 5 | `[NEW]` | COL-11 | `#F4A227` (244,162,39) | ghi chú TIP; nhãn và đường kẻ Exercise | [EXACT] |
| 6 | `[NEW]` | COL-12 | `#743381` (116,51,129) | ghi chú WEB LINK | [EXACT] |
| 7 | `[NEW]` | COL-13 | `#F15A29` (241,90,41) | header và viền Key Point; chữ thuật ngữ in đậm ("completing the square") | [EXACT] |
| 8 | `[NEW]` | COL-14 | `#FDDCC9` (253,220,201) | nền thân Key Point; ≈ `COL-13!20!white` | hex [EXACT]; tỷ lệ [ESTIMATED] (R 0,14 / G 0,21 / B 0,25) |
| 9 | `[NEW]` | COL-15 | `#AF006E` (175,0,110) | thanh nhãn và lưới bảng Prerequisite | [EXACT] |
| 10 | `[NEW]` | COL-16 | `#DDA7C2` (221,167,194) | nền hộp Prerequisite; ≈ `COL-15!40!white` | hex [EXACT]; tỷ lệ [ESTIMATED] (R 0,43 / G 0,35 / B 0,42) |
| 11 | `[NEW]` | COL-17 | `#D7182A` (215,24,42) | nhãn phương trình "(1)(2)(3)" và huy hiệu PS | [EXACT] |
| 12 | `[NEW]` | COL-18 | `#EB1E3C` (235,30,60) | viền pill C (Explore 1.2) | [EXACT] |
| 13 | `[REFINED]` | COL-01 | teal `#187893` còn dùng cho: dải header lẻ, phần phải dải header chẵn, tiêu đề mục (chữ), nét hình vẽ | [EXACT] |
| 14 | `[REFINED]` | COL-02 | navy `#001722` còn dùng cho dải header chẵn (0 → 154,0 mm) | [EXACT] |
| 15 | `[REFINED]` | COL-04 | `#231F20` còn dùng cho thanh phân số 0,5 bp và nét vuông góc | [EXACT] |

**2.2 Chữ (nối tiếp TYP-)**

| STT | Thẻ | ID | Font | Cỡ / leading | Màu | Ghi chú | Nhãn |
|---|---|---|---|---|---|---|---|
| 1 | `[NEW]` | TYP-HDR | Source Sans Pro Semibold | 12 | COL-03 | "Cambridge International AS & A Level Mathematics: Pure Mathematics 1" (chẵn) / "Chapter 1: Quadratics" (lẻ, định dạng `Chapter N: Tên`) | [EXACT] |
| 2 | `[NEW]` | TYP-SEC (đã có ID ở Phần 1, nay điền) | Source Sans Pro Semibold | **13** | COL-01 | số mục và tiêu đề cùng kiểu; giữa số và chữ có **2 dấu cách** (text layer); không in đậm riêng | [EXACT] |
| 3 | `[NEW]` | TYP-BODYC | Times New Roman MT Std | 10 / **15,0** | COL-04 | ragged-right, không gạch nối cuối dòng (0/39 dòng) | [EXACT] |
| 4 | `[NEW]` | TYP-LABEL | Source Sans Pro **Bold** | 10 | COL-03 | nhãn hộp CHỮ HOA: "EXPLORE 1.1", "WORKED EXAMPLE 1.1", "KEY POINT 1.1", "TIP", "WEB LINK", "PREREQUISITE KNOWLEDGE", "EXERCISE 1A" | [EXACT] |
| 5 | `[NEW]` | TYP-ITEM | Source Sans Pro **Semibold** | 10 | COL-04 | số câu hỏi (1, 2, …) và nhãn ý (a, b, …); trong lời giải Worked Example nhãn ý dùng COL-08 | [EXACT] |
| 6 | `[NEW]` | TYP-ANS | Times New Roman MT Std **Bold** | 10 | COL-04 | chữ "Answer" và tiêu đề cột bảng Prerequisite | [EXACT] |
| 7 | `[NEW]` | TYP-SOL | Times New Roman MT Std (+Italic, Symbol) | 10 | COL-08 | lời giải và lời dẫn của lời giải ("Expanding the brackets…") | [EXACT] |
| 8 | `[NEW]` | TYP-COMM | Times New Roman MT Std | 10 | COL-04 | lời bình trên nền COL-09, thụt trái 3,0 bp trong ô | [EXACT] |
| 9 | `[NEW]` | TYP-NOTE | Times New Roman MT Std (+Italic) | **9 / 13,0** | COL-04 | thân ghi chú lề; tiêu đề tài nguyên in nghiêng | [EXACT] |
| 10 | `[NEW]` | TYP-HAND | **Tekton Pro** Regular + Oblique | 10 | COL-10 | lời giải viết tay của "Rosa" trong Explore 1.1; biến in Oblique; "+", "−", "=" dùng Symbol | [EXACT] |
| 11 | `[NEW]` | TYP-TERM | Times New Roman MT Std **Bold** | 10 | COL-13 | thuật ngữ mới trong thân | [EXACT] |
| 12 | `[NEW]` | TYP-FIG | Times New Roman MT Std (+Italic) | **8** | COL-04 | nhãn cạnh hình vẽ; dấu trừ ở nhãn hình là **gạch en "–" có dấu cách** ("6x – 7") | [EXACT] |
| 13 | `[NEW]` | TYP-KP | Times New Roman MT Std | **9** (mũ 6,3) | COL-04 | công thức trong Key Point nhỏ hơn thân 10 bp | [EXACT] |
| 14 | `[REFINED]` | TYP-SUP | mũ cấp 1: 7 bp (0,7×); **mũ của mũ: 5 bp (0,5×) khi gốc 10 bp**; trong chỉ số mũ 7 bp có mũ con 4 bp (Explore 1.2) | [EXACT] |
| 15 | `[REFINED]` | TYP-MATH-OP | Symbol cho + − = ≠ ÷; **Mathematical Pi LT Std** cho `>`, `≤` (glyph ".", "ø"); **MT-Extra** cho mũi tên chéo "ւց" (COL-08, 10 bp) | [EXACT] |
| 16 | `[REFINED]` | TYP-TAB | số trong tab, trang chẵn: x 21,2–25,5, baseline 403,0 (PDF) | [EXACT] |

**2.3 Nét & hình (nối tiếp STR-)**

| STT | Thẻ | ID | Thông số | Nhãn |
|---|---|---|---|---|
| 1 | `[NEW]` | STR-05 | Khung hộp: nét **1,0 bp**, góc vuông, không bóng; nhãn tab dạng hình chữ nhật đặc cùng màu khung, **mép trái nhãn trùng mép ngoài trái khung, đáy nhãn trùng đỉnh khung** | [EXACT] |
| 2 | `[NEW]` | STR-06 | Pill (Explore): hình chữ nhật bo góc **bán kính 10,0 bp**, cao **24,0 bp** (Explore 1.1, rộng 141 bp) hoặc **20,4 bp** (Explore 1.2 A/B/C), nền trắng, viền **1,0 bp** COL-10/COL-08/COL-18 | cao/bán kính (Explore 1.1) [EXACT]; (1.2) [ESTIMATED] |
| 3 | `[NEW]` | STR-07 | Lưới bảng Prerequisite: **0,5 bp** COL-15; 3 cột bằng nhau (mỗi cột **163,6 bp**), lề trái chữ trong ô **5,7 bp**, baseline hàng đầu cách đỉnh ô **12,9 bp** | [EXACT] |
| 4 | `[NEW]` | STR-08 | Đường kẻ Exercise: nhãn là nét dày **20,5 bp** COL-11 dài 69,2 bp; đường kẻ mảnh **0,5 bp** COL-11 chạy **394,0 bp** (đúng bề rộng cột chính) ngay dưới nhãn và một đường tương tự ở cuối khối | [EXACT] |
| 5 | `[NEW]` | STR-09 | Đường nét đứt trong Worked Example 1.5: **0,75 bp** COL-08, chu kỳ **2,1–2,3 on / 2,25 off** | [EXACT] |
| 6 | `[NEW]` | STR-10 | Chấm dẫn Worked Example: chấm tròn **Ø ≈ 2,9 bp**, bước **6,05 bp**, màu COL-09; **6 chấm đầu mờ dần (độ đục tăng từ ≈ 0,2 tới 1)**, tâm chấm cao hơn baseline 2,0 bp; bắt đầu cách chữ toán 4,6–5,4 bp; kéo tới mép trái ô lời bình và chui dưới ô ≈ 1,6 bp | chấm/bước [EXACT] (27 chấm đo); ramp [ESTIMATED] |
| 7 | `[NEW]` | STR-11 | Icon tròn đầu hộp ghi chú/Key Point: **Ø 20,2 bp**, nền màu hộp, viền trắng 0,5 bp, **tâm đặt trên mép trái header** (lệch 0–0,4 bp); biểu tượng trắng (bóng đèn / quả cầu / kính lúp); huy hiệu PS: Ø **14,1 bp** COL-17 | [EXACT] |
| 8 | `[NEW]` | STR-12 | Nét hình vẽ: COL-01 **1,0 bp**; ký hiệu vuông góc ô vuông **5,5 × 5,5 bp**, nét **0,5 bp** COL-04; thanh phân số **0,5 bp** COL-04 | [EXACT] |

### §3 — Page furniture

| STT | Thẻ | ID | Nội dung | Nhãn |
|---|---|---|---|---|
| 1 | `[REFINED]` / `[PROMOTED]` | CMP-07 | **Header trang chẵn:** dải COL-02 từ mép trái (kể cả bleed) tới **154,0 mm** từ trim trái (436,5 bp trim), phần còn lại tới mép phải bleed là COL-01. Chữ TYP-HDR trắng, **căn trái tại lề ngoài 16,0 mm**, baseline 27,8 bp trim. **Header trang lẻ:** toàn dải COL-01, chữ TYP-HDR trắng **căn phải tại lề ngoài** (kết thúc ở 575,4 bp trim). Cao 39,0 bp, không đường kẻ. **Không footer.** Xác nhận (`HYPOTHESIS → EXACT`): không có footer và không có số trang ở chân | [EXACT] |
| 2 | `[REFINED]` | CMP-04 | **Tab số trang** hiện ở mọi trang, kích thước và vị trí dọc cố định: **y 133,5 → 142,5 mm trim** (đỉnh trùng đỉnh dải tối ở opener), 9,0 × 9,0 mm trong trim. Trang lẻ: sát mép phải; trang chẵn: sát mép trái (0 → 34,0 bp PDF, phần trong trim 25,5 bp). Chữ số TYP-TAB lệch **2,0–2,1 bp về phía trong** so với tâm tab nhìn thấy; baseline +16,1 bp dưới đỉnh tab. `HYPOTHESIS → EXACT` ngữ nghĩa: số trang | [EXACT] |
| 3 | `[REFINED]` | CMP-01 | trang opener (lẻ) cùng bộ màu, cùng vị trí tab → xác nhận tab là phần tử bố cục chung, không riêng opener | [EXACT] |

*Triển khai:* `fancyhdr` kèm TikZ nền; hoặc `eso-pic`/`atbegshi` vẽ dải header và tab bằng `\ifodd\value{page}`. Đổi dải theo chẵn/lẻ bằng `\ifodd\value{page}`, tab đặt bằng `current page.north west` ở y = 133,5 mm. Đơn vị `bp`.

### §5 — Tiêu đề mục

| STT | Thẻ | ID | Thông số | Nhãn |
|---|---|---|---|---|
| 1 | `[NEW]` | CMP-09 | Tiêu đề mục cấp 1: TYP-SEC, đỉnh dòng nằm ở đỉnh vùng chữ (baseline đầu trang 89,1 bp PDF = 9,7 bp dưới đỉnh vùng chữ). Định dạng `N.M␣␣Tiêu đề` (số mục reset: chương.mục). Dùng cả khi mục bắt đầu giữa trang (mục 1.2 ở trang chẵn, sau Exercise 1A). Biến thể **không đánh số** ("Why do we study quadratics?") cùng kiểu chữ | [EXACT] |
| 2 | — | — | tiêu đề không thụt, ragged-right, không hyphen; SPC-06 mô tả khoảng cách. Gợi ý: `titlesec` với `\titleformat{\section}`, `\titlespacing`; bản không số bằng `\section*` hoặc `\subsection*` cùng định dạng | [EXACT] |

### §6 / §7 — Văn bản và toán

| STT | Thẻ | Mục | Quy tắc | Nhãn |
|---|---|---|---|---|
| 1 | `[NEW]` | CMP-19 Công thức hiển thị | Không đánh số; thụt GEO-12; **các dòng suy diễn căn theo dấu "="** (ví dụ khối `x² + 10x = (x+5)² − 5²` / `x² + 10x = (x+5)² − 25`); pitch giữa dòng ≈ 17 bp; văn xuôi → dòng toán đầu ≈ 20,6 bp; dòng toán cuối → văn xuôi kế ≈ 19,8 bp | [ESTIMATED] (đo từ baseline làm tròn) |
| 2 | `[NEW]` | CMP-19b Mũi tên minh hoạ | cặp mũi tên chéo "ւց" từ số (ví dụ "10 ÷ 2 = 5") xuống hai hạng tử; glyph MT-Extra 10 bp COL-08, rộng ≈ 20,2 bp. Dùng TikZ hai mũi tên ngắn | hình học [EXACT]; mũi tên TikZ [ESTIMATED] |
| 3 | `[NEW]` | CMP-20 Thuật ngữ | chữ in đậm COL-13 (TYP-TERM) khi giới thiệu thuật ngữ; chữ in nghiêng cho từ khoá phụ ("trajectory", "Quadratics" trong WEB LINK) | [EXACT] |
| 4 | `[REFINED]` | TYP-MATH-I | biến in nghiêng giữ nguyên; dấu "−" trong công thức dùng Symbol (U+2212); trong nhãn hình dùng gạch en "–" | [EXACT] |
| 5 | `[REFINED]` | Inline math spacing | khoảng quanh "+ −" ≈ 2,7–3,2 bp; quanh "=" ≈ 3,6–4,4 bp (đo giữa hộp glyph). Lớn hơn khoảng mặc định của TeX ở 10 bp (medmuskip 2,2 bp, thickmuskip 2,8 bp) khoảng 20–30% → nên tăng `\medmuskip` và `\thickmuskip` tương ứng | [ESTIMATED] |
| 6 | `[NEW]` | Đơn vị | số và đơn vị cách nhau một khoảng mảnh (≈ 1,5 bp), ví dụ "90 cm²", "29 cm" | [ESTIMATED] |

### §8 — Hộp và ghi chú

**CMP-11 — Prerequisite Knowledge** `[NEW]`
- *Cấu tạo:* hộp **rộng cả vùng chữ (518,7 bp)** gồm: thanh nhãn COL-15 cao 22,0 bp (chữ TYP-LABEL trắng thụt 14,0 bp, baseline +14,3 bp từ đỉnh thanh), thân nền COL-16 cao tới 455,5 bp (PDF) và **bảng trắng 3 cột** bên trong cách mép trái 14,2 / phải 13,8 / trên 12,7 / dưới 15,5 bp. Tiêu đề cột "Where it comes from | What you should be able to do | Check your skills" (TYP-ANS). Cột 3 là danh sách câu hỏi (số TYP-ITEM + ý a–c).
- *Hàng:* cao 18,5 (tiêu đề), 73,2 / 54,0 / 92,4 / 87,8 bp theo nội dung (tự co giãn).
- *Hành vi:* hàng tự co theo nội dung; hộp không ngắt trang trong mẫu (chưa kiểm). Chữ trong ô thụt 5,7 bp.
- *Triển khai:* `tcolorbox` (enhanced) bọc `tabularx`/`tabularray` với `\arrayrulewidth=0.5bp`, `\arrayrulecolor{COL-15}`.

**CMP-12 — Explore n.m** `[NEW]`
- *Cấu tạo:* khung COL-10 1,0 bp; nhãn góc trên-trái COL-10 cao 22,7 (Explore 1.1) hoặc 23,3 (Explore 1.2) bp, rộng 76,5 / 79,4 bp (chữ "EXPLORE n.m", thụt trái 8,5 bp); pill phương trình ở đầu hộp (STR-06); đoạn chữ thân TYP-BODYC thụt 12,3 bp.
- *Biến thể:* (a) Explore 1.1 có lời giải "viết tay" của Rosa: 3 dòng chữ TYP-HAND COL-10, phần mô tả bên trái bắt đầu tại x = 98,5 bp PDF (thụt 33,3 bp so với mép ngoài trái hộp), phần phương trình bên phải căn theo dấu "=" quanh x ≈ 270–320 bp PDF [ESTIMATED]; (b) Explore 1.2 có 3 pill A/B/C viền 3 màu (COL-10 / COL-08 / COL-18) và câu hỏi đánh số 1–4 có ý a–c theo 3 cột.
- *Hành vi:* đếm riêng `chương.thứ-tự`. Hộp hẹp mặc định.

**CMP-13 — Worked Example n.m** `[NEW]`
- *Cấu tạo:* khung COL-07 1,0 bp; nhãn COL-07 **116,5 × 21,8 bp** (chữ thụt 8,5 bp, baseline +13,6 bp). Nội dung: đề bài (TYP-BODYC, thụt 12,3 bp), chữ "Answer" (TYP-ANS), rồi **các hàng lời giải**: bên trái toán (TYP-SOL, COL-08), nhãn ý a/b (TYP-ITEM COL-08) tại thụt 26,5 bp, **căn theo dấu "="**, bên phải **ô lời bình** COL-09 (rộng **210,5 bp**, cao tối thiểu **19,8 bp**, chữ thụt 3,0 bp, baseline +14,1 bp từ đỉnh ô), nối bằng chấm dẫn STR-10. Ô lời bình **cách mép ngoài phải hộp 11,3 bp** (hộp hẹp: cột 237,4–447,9 PDF; hộp rộng: cột bắt đầu 296,9 bp sau mép ngoài trái hộp).
- *Nhịp hàng:* đỉnh ô lời bình cách nhau 25,0–27,8 bp ở hàng 1 dòng; hàng có phân số cao hơn (ô lời bình cao 28,8 bp khi hàng chứa phân số, chữ căn giữa ô); hàng không có lời bình vẫn chiếm chiều cao hàng (nhảy tới 51,5 bp giữa hai ô liền kề).
- *Biến thể:* (a) **Worked Example 1.5 (đại số)**: không có ô lời bình, dùng lời dẫn COL-08 giữa các hàng và **nhãn phương trình đỏ "(1) (2) (3)" COL-17** nối bằng đường nét đứt STR-09; (b) hộp có **hình minh hoạ** ở góc phải trên (hình chữ nhật 83,8 × 32,2 bp, nhãn TYP-FIG); (c) lời giải có chữ lẫn lộn "Area = x(6x − 7) = …".
- *Rộng/hẹp (GEO-10):* hẹp khi nội dung nằm trong cột 394,0 bp (Worked Example 1.1), rộng khi nội dung vượt cột (1.2, 1.3, 1.4, 1.5). Quy tắc có chủ đích do tác giả/dàn trang quyết, không tự động theo ghi chú lề. `[HYPOTHESIS]` → WL-22.
- *Triển khai:* `tcolorbox` `enhanced, attach boxed title to top left, boxed title style={...}`; mỗi hàng lời giải bằng `tabularray`/`tabular` 3 cột (toán `r@{}c@{}l`, leader, ô lời bình `\colorbox`) hoặc dùng `\halign` + `\leaders`; chấm dẫn bằng `\xleaders` chứa hộp tròn 2,9 bp; độ mờ dần bằng 6 chấm tô `COL-09!20` … `COL-09`.

**CMP-14 — Key Point n.m** `[NEW]`
- *Cấu tạo:* header COL-13 cao **20,8 bp** bề rộng cột chính (394,0), chữ TYP-LABEL trắng thụt **14,2 bp** từ mép trái header; icon kính lúp Ø 20,2 bp (STR-11); thân nền COL-14, viền COL-13 1,0 bp, cao tối thiểu **29,3 bp**, công thức TYP-KP thụt **19,8 bp** từ mép trái; baseline công thức cách đáy thân 9,4 bp.
- *Hành vi:* hộp hẹp (cột chính). Đếm `chương.thứ-tự` (Key Point 1.1).

**CMP-15 — TIP** / **CMP-16 — WEB LINK** `[NEW]`
- *Cấu tạo:* hộp trong **cột ghi chú (103,0 bp)**; header cao 19,0 bp (TIP: COL-11; WEB LINK: COL-12) bề rộng 103,0 bp; chữ TYP-LABEL thụt 14,2 bp; icon STR-11 (bóng đèn / quả cầu) tâm ở mép trái header; thân viền 1,0 bp cùng màu, **không nền**, thân TYP-NOTE thụt **6,2–6,7 bp**; cao theo số dòng (xem SPC-08).
- *Hành vi:* ghi chú nằm tự do trong cột lề, không ghi số; đặt cạnh đoạn liên quan; có thể xếp chồng (khe 14,9 bp). Vị trí dọc: TIP/WEB LINK không trùng đỉnh với dòng neo (neo lỏng) `[HYPOTHESIS]` → WL-21.
- *Triển khai:* `marginnote` hoặc `sidenotes` với hộp `tcolorbox`; chẵn/lẻ tự đổi bên khi `twoside`.

**CMP-17 — Exercise nX** `[NEW]`
- *Cấu tạo:* nhãn "EXERCISE 1A" dạng nét dày COL-11 (20,5 × 69,2 bp, chữ thụt 5,6 bp, baseline +13,9 bp), đường kẻ mảnh 0,5 bp COL-11 chạy hết cột chính; khối đề (xem SPC-07, GEO-11); đường kẻ mảnh 0,5 bp đóng khối. Câu: số TYP-ITEM; ý a–f TYP-ITEM; nội dung TYP-BODYC.
- *Cột ý:* **bố cục theo độ rộng tự nhiên**: Q1 (3 cột) x = 96,9 / 230,2 / 363,5; Q2 (2 cột) 96,9 / 296,7; Q3, Q4 (3 cột) 96,9 / 223,1 / 353,4 (Q4 hàng 2: 222,2 / 353,5). Không phải lưới đều. 
- *Huy hiệu "PS" (Problem Solving):* hình tròn Ø 14,1 bp COL-17, chữ "PS" TYP-LABEL trắng, **đặt ở lề trái cột chữ, đứng trước số câu**, tâm cao hơn baseline 4,0 bp.
- *Hình kèm câu (Q5, Q6):* đặt phải trong cột chính (x ≥ 345 bp PDF), ghi chú TIP/WEB LINK ở cột lề cạnh.
- *Hành vi:* khối Exercise nằm giữa trang, tiếp ngay là mục 1.2 (không ngắt trang cưỡng bức).
- *Triển khai:* `enumitem` hai cấp (`\begin{enumerate}[label=\textbf{\arabic*}]` với `\SFSemi`) + `multicols`/`tabularx` cho cột ý; huy hiệu bằng `\tikz\node[circle,fill=...]` trong `\makebox[0pt][r]`.

**CMP-18 — Hình vẽ** `[NEW]`
- Tam giác vuông 100,2 × 55,1 bp, hình thang 67,1 × 51,8 bp, hình chữ nhật 83,8 × 32,2 bp: nét COL-01 1,0 bp, không tô, nhãn TYP-FIG; ký hiệu vuông góc 5,5 × 5,5 bp; không caption; đặt trong cột chính, cạnh đề bài. Triển khai: TikZ `\draw[line width=1bp, COL-01]`.

---

### Lớp 4 — Vi chi tiết (delta)

| STT | Thẻ | Mục | Quy tắc | Nhãn |
|---|---|---|---|---|
| 1 | `[NEW]` | Chữ viết tắt IGCSE | "IGCSE® / O Level" với ® ở TNR 7 bp nâng 3,7 bp | [EXACT] |
| 2 | `[NEW]` | URL trong ghi chú | "(www.underground mathematics.org)" xuống dòng không gạch nối giữa "underground" và "mathematics.org" | [EXACT] |
| 3 | `[NEW]` | Chính tả | en-GB toàn bộ ("factorisation", "Factorise", "learnt") | [EXACT] |
| 4 | `[NEW]` | Dấu nháy | dùng dấu nháy cong "’" (Galileo’s, Rosa’s) | [EXACT] |
| 5 | `[PROMOTED]` | Gạch nối cuối dòng | 0/39 dòng văn xuôi kết thúc bằng gạch nối → **không ngắt từ** (`\hyphenpenalty=10000`, `\exhyphenpenalty` ≥ 5000) | HYPOTHESIS → EXACT |
| 6 | `[NEW]` | Chuỗi hiệu chuẩn bổ sung | "Why do we study quadratics?" Semibold 13 bp = **161,3 bp**; "WORKED EXAMPLE 1.1" Bold 10 bp = **99,5 bp**; "Chapter 1: Quadratics" Semibold 12 bp = **109,5 bp**; "EXERCISE 1A" Bold 10 bp = **56,5 bp**; "At IGCSE / O Level, you will have learnt about straight-line graphs and their properties. " TNR 10 bp = **384,0 bp** | [EXACT] |

### Lớp 5 — Quy tắc ẩn & ngoại lệ (delta)

| STT | Thẻ | Quy tắc | Nhãn |
|---|---|---|---|
| 1 | `[NEW]` | Header đổi theo chẵn/lẻ: chẵn = tên sách (dải navy + teal), lẻ = tên chương (toàn teal) | [EXACT] |
| 2 | `[NEW]` | Mọi nhãn hộp cùng một họ: chữ Source Sans Pro Bold CHỮ HOA trắng; màu nền theo loại hộp (xem COL-07/10/11/12/13/15) | [EXACT] |
| 3 | `[NEW]` | Sáu màu "tín hiệu": xanh lá = khám phá (COL-10), cyan = lời giải mẫu (COL-07/08), cam = mẹo/bài tập (COL-11), tím = liên kết web (COL-12), đỏ cam = trọng tâm (COL-13), hồng = kiến thức tiên quyết (COL-15) | [EXACT] |
| 4 | `[NEW]` | Công thức trong Key Point nhỏ hơn thân (9 bp so với 10 bp) | [EXACT] |
| 5 | `[NEW]` | Ô vuông bullet của panel mở chương **không** tái dùng trong trang nội dung | [EXACT] |
| 6 | `[NEW]` | Ghi chú lề trong các trang không có ghi chú: hộp rộng vẫn dùng; cột lề để trống | [EXACT] |

---

## C. Đồng bộ Sổ cái — SCL v2 (DELTA)

### C.1 Registry (chỉ dòng mới hoặc sửa)

| STT | Thao tác | ID | Tên | Thông số cốt lõi | Nhãn |
|---|---|---|---|---|---|
| 1 | PROMOTED | GEO-01 | Chế độ mặt in | **twoside** (HYPOTHESIS → EXACT) | [EXACT] |
| 2 | NEW | GEO-06 | Lề gương | trong 20,00 / ngoài 16,00 mm; vùng chữ 183,0 mm | [EXACT] |
| 3 | NEW | GEO-07 | Đỉnh/đáy vùng chữ | đỉnh 25,0 mm; đáy ≥ 258,9 mm | đỉnh [EXACT]; đáy [ESTIMATED] |
| 4 | NEW | GEO-08 | Cột | chính 394,0 bp (139,0 mm); ghi chú 103,0 bp (36,3 mm); khe 21,7 bp (7,7 mm) | [EXACT] |
| 5 | NEW | GEO-09 | Header | cao 39,0 bp (13,76 mm); baseline 27,8 bp | [EXACT] |
| 6 | NEW | GEO-10 | Bề rộng hộp | hẹp 394,0 / rộng 518,7 bp | [EXACT] |
| 7 | NEW | GEO-11 | Thụt bài tập | số +28,0; chữ/nhãn +43,0; ý +58,5 bp | [EXACT] |
| 8 | NEW | GEO-12 | Thụt công thức hiển thị | ≈ 13,0 bp, căn theo "=" | [ESTIMATED] |
| 9 | REFINED | GEO-04 | Giới hạn phải panel | ≈ 475,5 bp (riêng của CMP-05/06), rộng hơn cột chính 24,8 bp | [ESTIMATED] |
| 10 | NEW | SPC-05 | Đoạn văn | leading 15,0; parindent 0; khoảng giữa đoạn 5,67 bp (2 mm) | 15,0 [EXACT]; 2 mm [ESTIMATED] |
| 11 | NEW | SPC-06 | Quanh tiêu đề mục | 16,4 bp sau; 24,0–26,0 bp trước | [EXACT] |
| 12 | NEW | SPC-07 | Nhịp bài tập | 15,0 / 18,67 / 24,34 / 30,0 bp (xem §1) | [EXACT] |
| 13 | NEW | SPC-08 | Hộp ghi chú | header 19,0; +14,6 baseline đầu; leading 13,0; đáy 9,0–9,4; khe xếp chồng 14,9 | [EXACT] |
| 14 | NEW | SPC-09 | Nội dung hộp | thụt trái 12,3; cột lời bình cách phải 11,3 bp | [EXACT] |
| 15 | CONFLICT | TYP-BODY | Chữ thân | split: `TYP-BODY` 10/13,5 chỉ cho CMP-06; **TYP-BODYC** 10/15,0 cho văn xuôi còn lại | [EXACT] |
| 16 | NEW | COL-07 | Cyan khung WE | `#00B8CE` | [EXACT] |
| 17 | NEW | COL-08 | Cyan lời giải | `#00AEEF` | [EXACT] |
| 18 | NEW | COL-09 | Peach lời bình | `#FED9B5` | [EXACT] |
| 19 | NEW | COL-10 | Xanh lá Explore | `#40AD49` | [EXACT] |
| 20 | NEW | COL-11 | Cam hổ phách | `#F4A227` | [EXACT] |
| 21 | NEW | COL-12 | Tím liên kết | `#743381` | [EXACT] |
| 22 | NEW | COL-13 | Đỏ cam Key Point | `#F15A29` | [EXACT] |
| 23 | NEW | COL-14 | Nền Key Point | `#FDDCC9` ≈ `COL-13!20!white` | hex [EXACT]; tỷ lệ [ESTIMATED] |
| 24 | NEW | COL-15 | Magenta Prerequisite | `#AF006E` | [EXACT] |
| 25 | NEW | COL-16 | Nền Prerequisite | `#DDA7C2` ≈ `COL-15!40!white` | hex [EXACT]; tỷ lệ [ESTIMATED] |
| 26 | NEW | COL-17 | Đỏ nhãn công thức / PS | `#D7182A` | [EXACT] |
| 27 | NEW | COL-18 | Đỏ pill C | `#EB1E3C` | [EXACT] |
| 28 | REFINED | COL-01 / COL-02 / COL-04 | tái dùng ở header, tiêu đề mục, hình, thanh phân số | — | [EXACT] |
| 29 | NEW | TYP-HDR | Header | Source Sans Pro Semibold 12, COL-03 | [EXACT] |
| 30 | REFINED | TYP-SEC | Tiêu đề mục | Source Sans Pro Semibold 13, COL-01, số + 2 dấu cách | [EXACT] |
| 31 | NEW | TYP-BODYC | Chữ thân trang thường | TNR MT Std 10/15,0 ragged-right, không hyphen | [EXACT] |
| 32 | NEW | TYP-LABEL | Nhãn hộp | Source Sans Pro Bold 10 CHỮ HOA trắng | [EXACT] |
| 33 | NEW | TYP-ITEM / TYP-ANS | Nhãn số câu / "Answer" | SSP Semibold 10 COL-04 / TNR Bold 10 | [EXACT] |
| 34 | NEW | TYP-SOL / TYP-COMM | Lời giải / lời bình | TNR 10 COL-08 / TNR 10 COL-04 trên COL-09 | [EXACT] |
| 35 | NEW | TYP-NOTE | Ghi chú | TNR 9/13,0 | [EXACT] |
| 36 | NEW | TYP-HAND | Viết tay | Tekton Pro Regular + Oblique 10, COL-10 | [EXACT] |
| 37 | NEW | TYP-TERM / TYP-FIG / TYP-KP | Thuật ngữ / nhãn hình / công thức KP | TNR Bold COL-13 / TNR 8 / TNR 9 | [EXACT] |
| 38 | REFINED | TYP-SUP / TYP-MATH-OP | mũ của mũ 5 bp; Mathematical Pi LT Std và MT-Extra cho > ≤ và mũi tên | — | [EXACT] |
| 39 | NEW | STR-05 | Khung hộp | nét 1,0 bp, nhãn tab flush trái/đỉnh | [EXACT] |
| 40 | NEW | STR-06 | Pill | bán kính 10,0 bp, cao 24,0 / 20,4 bp | [EXACT]/[ESTIMATED] |
| 41 | NEW | STR-07 | Lưới Prerequisite | 0,5 bp COL-15; 3 cột × 163,6 bp; pad trái 5,7 | [EXACT] |
| 42 | NEW | STR-08 | Đường kẻ Exercise | nhãn 20,5 × 69,2 bp; rule 0,5 bp dài 394,0 bp | [EXACT] |
| 43 | NEW | STR-09 | Nét đứt | 0,75 bp COL-08; 2,1–2,3 on / 2,25 off | [EXACT] |
| 44 | NEW | STR-10 | Chấm dẫn | Ø 2,9; bước 6,05; COL-09; 6 chấm đầu mờ dần | [EXACT]/[ESTIMATED] |
| 45 | NEW | STR-11 | Icon tròn | Ø 20,2; viền trắng 0,5; tâm trên mép trái header; PS Ø 14,1 | [EXACT] |
| 46 | NEW | STR-12 | Nét hình vẽ | COL-01 1,0 bp; vuông góc 5,5 bp; thanh phân số 0,5 bp | [EXACT] |
| 47 | REFINED/PROMOTED | CMP-04 | Tab | 9,0 × 9,0 mm, y 133,5–142,5 mm; trái ở trang chẵn, phải ở trang lẻ; **số trang**; chữ số lệch 2,0–2,1 bp về phía trong | [EXACT] (2 chữ số [OPEN]) |
| 48 | PROMOTED | CMP-07 | Header/footer | header chẵn = tên sách (navy→154 mm rồi teal); header lẻ = "Chapter N: Tên" (toàn teal); **không footer** | [EXACT] |
| 49 | NEW | CMP-09 | Tiêu đề mục | xem §5 | [EXACT] |
| 50 | NEW | CMP-11 | Prerequisite Knowledge | thanh COL-15 22,0 bp + thân COL-16 + bảng 3 cột; hộp rộng | [EXACT] |
| 51 | NEW | CMP-12 | Explore n.m | khung COL-10, nhãn 76,5–79,4 × 22,7–23,3 bp, pill, biến thể viết tay | [EXACT] |
| 52 | NEW | CMP-13 | Worked Example n.m | khung COL-07, nhãn 116,5 × 21,8, hàng lời giải + ô lời bình 210,5 × 19,8 + chấm dẫn; hẹp/rộng | [EXACT] |
| 53 | NEW | CMP-14 | Key Point n.m | header COL-13 20,8 bp, thân COL-14, công thức 9 bp; icon kính lúp | [EXACT] |
| 54 | NEW | CMP-15 / CMP-16 | TIP / WEB LINK | hộp cột ghi chú 103,0 bp; header 19,0; icon tròn Ø 20,2 | [EXACT] |
| 55 | NEW | CMP-17 | Exercise nX | xem §8; PS badge | [EXACT] |
| 56 | NEW | CMP-18 | Hình vẽ | nét COL-01 1,0 bp, không caption | [EXACT] |
| 57 | NEW | CMP-19 / 19b / CMP-20 | Công thức hiển thị / mũi tên / thuật ngữ | xem §6–§7 | [EXACT]/[ESTIMATED] |

### C.2 Global Rules (delta)

| STT | Thao tác | Quy tắc | Nhãn |
|---|---|---|---|
| 1 | NEW | GR-11: sách **hai mặt (twoside)**, lề gương; mọi phần tử "ngoài/trong" đổi bên theo trang chẵn/lẻ | [EXACT] |
| 2 | NEW | GR-12: bộ đếm theo kiểu `chương.thứ-tự` cho Explore, Worked Example, Key Point; Exercise = chương + chữ cái; mục = chương.mục | [EXACT] (reset sang chương 2 [OPEN]) |
| 3 | NEW | GR-13: toán dùng Times Italic/Symbol, dấu trừ U+2212; công thức hiển thị không đánh số | [EXACT] |
| 4 | NEW | GR-14: ngắt từ tắt, ragged-right cho mọi văn xuôi và danh sách | [EXACT] |
| 5 | NEW | GR-15: font hệ thống thay thế cần so metric bằng chuỗi hiệu chuẩn (Phần 1 §4.5 và Phần 2 Lớp 4 mục 6) | [EXACT] |

### C.3 Watchlist cập nhật cho Phần 3

| STT | ID | Mục cần kiểm chứng | Trạng thái |
|---|---|---|---|
| 1 | WL-01′ | Trang trắng đệm; chương luôn mở ở trang lẻ; header/tab trên trang trắng | `[OPEN]` (còn lại của WL-01) |
| 2 | WL-03′ | Căn chữ số tab với 2–3 chữ số | `[OPEN]` |
| 3 | WL-04 | Tiêu đề chương dài, chương ≥ 10 | `[OPEN]` |
| 4 | WL-05 | Màu/ảnh khác nhau giữa chương; COL-01/02 cố định? | `[OPEN]` |
| 5 | WL-07′ | Lề đáy chính xác | `[OPEN]` (ước lượng ≤ 17,1 mm) |
| 6 | WL-08′ | Cấp tiêu đề dưới mục (1.1.1) | `[OPEN]` |
| 7 | WL-09′ | `\abovedisplayskip`/`\belowdisplayskip` chính xác, công thức dài ngắt dòng | `[OPEN]` |
| 8 | WL-14 | Frontmatter, ToC, La Mã | `[OPEN]` |
| 9 | WL-15 | Danh sách bullet/số ở thân, lồng nhau | `[OPEN]` |
| 10 | WL-17′ | Chuỗi heading panel có đổi theo chương không | `[OPEN]` |
| 11 | WL-18 | Ligature "fi" | `[OPEN]` |
| 12 | WL-19′ | COL-04 K100 CMYK hay RGB; hồ sơ màu in | `[OPEN]` |
| 13 | WL-20 | Nhãn Explore: vì sao 76,5 × 22,7 bp (1.1) nhưng 79,4 × 23,3 bp (1.2) với cùng chữ; quy tắc co giãn | `[OPEN]` (nghi do dàn trang thủ công) |
| 14 | WL-21 | Quy tắc neo dọc ghi chú lề; xếp chồng; ghi chú khi không còn chỗ | `[OPEN]` |
| 15 | WL-22 | Hộp hẹp/rộng: do nội dung hay do thủ công; hộp ngắt trang; hộp hai trang | `[OPEN]` |
| 16 | WL-23 | Chấm dẫn Worked Example: ramp mờ dần chính xác; hàng không có lời bình | `[OPEN]` |
| 17 | WL-24 | Các hộp khác chưa thấy (lỗi thường gặp, tóm tắt, checklist, ôn tập cuối chương) | `[OPEN]` |
| 18 | WL-25 | Exercise 1B+, đáp án cuối sách, quy tắc chữ cái theo mục; trang bài tập kéo dài nhiều trang | `[OPEN]` |
| 19 | WL-26 | Caption và đánh số hình/đồ thị; trục toạ độ; bảng có caption | `[OPEN]` |
| 20 | WL-27 | Đáp án / lời giải / chỉ mục ở backmatter | `[OPEN]` |
| 21 | WL-28 | Thay thế font: Tekton Pro (chữ viết tay), Mathematical Pi LT Std, MT-Extra trong LuaLaTeX; ánh xạ ký hiệu > ≤ ≥ và mũi tên | `[OPEN]` |

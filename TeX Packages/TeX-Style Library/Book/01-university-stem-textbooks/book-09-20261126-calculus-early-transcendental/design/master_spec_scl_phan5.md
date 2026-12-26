# DELTA AUDIT + SCL v5 — PHẦN 5/N
**Nguồn:** Calculus Early Transcendentals 10e — Quick Check, Exercise Set, Focus on Concepts. 4 trang liên tiếp của mục 1.1 (trang sách 76–79): 76 = chẵn/verso, 77 = lẻ/recto, 78 = chẵn, 79 = lẻ. Khóa slug: "Sheet number 10–13" (= trang − 66, khớp Phần 4: 68–72 ↔ sheet 2–6).
**Chế độ:** Incremental Delta Auditor (chỉ delta so với Phần 1–4; xem `master_spec_scl_phan1..4.md`).
**Quy ước:** `[EXACT]` · `[ESTIMATED]` · `[HYPOTHESIS]`; thẻ `[NEW]` `[REFINED]` `[PROMOTED]` `[CONFLICT]`. Đơn vị bp; tọa độ từ góc trên-trái khổ cắt (612×738 bp); x trang chẵn = x trang lẻ − 16,2. "STT" = số thứ tự dòng trong mỗi bảng. Baseline = 846 − matrix_f − 54.
**Phương pháp:** pdfplumber (chars, lines, rects, curves), pdftoppm 110 dpi, đọc CMYK trực tiếp từ nội dung PDF. Hình là vector (không có ảnh raster).

---

## A. Giải mã Watchlist từ lượt trước (SCL v4, 29 mục)

| STT | ID | Kết quả | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Không có tiêu đề 2 dòng trong 4 trang | `[OPEN]` |
| 2 | WL-05 | Có **hai cột** thật ở phần bài tập: cột rộng **239,1–239,4 bp**, khe **23,9 bp** (504 = 2×240 + 24). Dòng chảy tuần tự (cột 1 đầy rồi sang cột 2), **không cân cột**: cuối cột lệch (trang 77 cột 1 kết ở b=662, cột 2 kết ở b=624…). Một bài (bài 4 của Quick Check) **bị cắt giữa hai cột** | `[RESOLVED]` |
| 3 | WL-06 | Không gặp heading cấp dưới tiểu mục. Nhãn run-in kiểu "17–20 True–False", "Writing" là loại khác (`TYP-EXRANGE`, `TYP-WRITING`) | `[OPEN]` |
| 4 | WL-08 | Thêm mẫu Formata cho tên khối: "EXERCISE SET 1.1" Medium 10 = 80,0 bp (63→143); "QUICK CHECK EXERCISES 1.1" Medium 10 = 134 (63→197); "QUICK CHECK ANSWERS 1.1" Medium 10 = 131 (79→210); "FOCUS ON CONCEPTS" Bold 7,5 (có giãn chữ) = 90 (68→158); "Graphing Utility" Regular 8 = 55; "CAS" Regular 8 = 14. Phông thay thế vẫn chưa chốt | `[OPEN]` |
| 5 | WL-10 | Quy luật đánh số: bài tập **liên tục 1–35** xuyên mọi nhóm (kể cả Focus on Concepts, Writing); hình bài tập `Figure Ex-n` và bảng `Table Ex-n` mang **số của bài tập** (không phải bộ đếm hình); Example liên tục trong mục ("Example 8"); hình văn bản `1.1.17`, `1.1.18` tiếp nối. Reset ở ranh giới mục/chương: chưa gặp | `[OPEN]` (thu hẹp) |
| 6 | WL-11 | Đã gặp **Focus on Concepts** (`CMP-39`). Định lý, cảnh báo, Historical Note: chưa gặp | `[OPEN]` (thu hẹp) |
| 7 | WL-12 | Dấu kết ví dụ ◀ đo thêm: cách chữ cuối **6,0 bp** (3 mẫu). Dấu kết chứng minh, ký hiệu toán đặc thù: chưa gặp. Dấu kết nhóm bài tập là ■ (`TYP-ENDMARK`) | `[OPEN]` (thu hẹp) |
| 8 | WL-13 | Hai kiểu đen K100 (0/0/0/1) và gray 0 xen kẽ **trong cùng một dòng** (VD "11–12 (i) Complete…" K100, số "1." gray 0). Kết luận: đó là artefact xuất bản, không phải thiết kế. Đề xuất một đen duy nhất `COL-04` | `[RESOLVED]` (quyết định thiết kế, `[HYPOTHESIS]`) |
| 9 | WL-14 | Đoạn đầu sau heading: không gặp thêm | `[OPEN]` |
| 10 | WL-15 | Kẻ STR-05 verso: không gặp | `[OPEN]` |
| 11 | WL-16 | Độ rộng dòng TOC: không gặp | `[OPEN]` |
| 12 | WL-17 | Keo dọc TOC: không gặp | `[OPEN]` |
| 13 | WL-18 | Phụ lục sang trang mới: không gặp | `[OPEN]` |
| 14 | WL-19 | Phần "icon Technology Exercises" đã gặp: **icon Graphing Utility** và **icon CAS** (`STR-24`, `CMP-40`). Phần `STR-06` (icon tiền phần) chưa gặp lại | `[RESOLVED]` (một nửa); phần còn lại → WL-19b |
| 15 | WL-22 | Mở chương trên trang chẵn: không gặp | `[OPEN]` |
| 16 | WL-23 | Neo khối đỏ chương 266,5: không gặp | `[OPEN]` |
| 17 | WL-24 | Nhãn hộp mới gặp: "QUICK CHECK EXERCISES", "EXERCISE SET", "FOCUS ON CONCEPTS", "Writing", "True–False". THEOREM/WARNING/NOTE: chưa | `[OPEN]` (thu hẹp) |
| 18 | WL-25 | Không gặp heading tiểu mục 2 dòng | `[OPEN]` |
| 19 | WL-26 | Hộp định nghĩa ngắt trang: không gặp. Nhưng **Focus on Concepts ngắt trang/cột** đã gặp (`STR-21`) | `[OPEN]` (thu hẹp) |
| 20 | WL-28 | Hộp tóm tắt chương: không gặp | `[OPEN]` |
| 21 | WL-29 | Bullet 2 cột: không gặp | `[OPEN]` |
| 22 | WL-30 | Bleed phải của STR-01: không gặp | `[OPEN]` |
| 23 | WL-31 | **Quy tắc tam giác nhãn hình:** mũi tam giác **luôn chỉ vào hình**; vị trí = cạnh còn trống: ▲ khi chú thích nằm dưới hình, ◀ khi nằm bên phải hình, ▶ khi nằm bên trái hình. Màu tam giác theo màu nhấn của khối chứa (B.4 mục 4) | `[RESOLVED]` |
| 24 | WL-32 | Dựng lại hình vector: không đo thêm | `[OPEN]` |
| 25 | WL-33 | Khoảng cách công thức hiển thị chưa có thêm đo lường mới ngoài **Solution → công thức = +17,7 bp** (B.2 mục 10) | `[OPEN]` |
| 26 | WL-34 | Ví dụ kết thúc bằng công thức: không gặp (Example 8 kết thúc bằng văn bản) | `[OPEN]` |
| 27 | WL-35 | Phông toán: thêm MathematicalPi-One, MathematicalPiOneOblique, NewCenturySchlbk-Italic, Helvetica-Bold | `[OPEN]` |
| 28 | WL-27b | Neo hộp bên lề: không gặp hộp bên lề mới. Hình 1.1.18 (panel lưới) nằm vùng trái, đỉnh cách dòng ví dụ… chưa kết luận | `[OPEN]` |
| 29 | WL-36 | Hộp bên lề xếp chồng: không gặp | `[OPEN]` |

---

## B. Nhật ký Delta

### B.1 — M2 Màu & M4 Nét

| STT | Thẻ | ID | Phát hiện |
|---|---|---|---|
| 1 | `[NEW]` | `COL-17` | Xám K40 CMYK 0/0/0/.4: lưới và viền khung hình 1.1.18 (0,5 bp) |
| 2 | `[NEW]` | `COL-18` | Xám K50 CMYK 0/0/0/.5: lưới trong các hình bài tập (0,5 bp) |
| 3 | `[NEW]` | `COL-19` | Xanh ngọc nhạt CMYK .5/0/.15/0: dấu kết nhóm bài tập ■ (ZapfDingbats 8) |
| 4 | `[NEW]` | `COL-20` | Vàng CMYK 0/.1/.3/0: nền icon Graphing Utility |
| 5 | `[NEW]` | `COL-21` | Xanh nhạt CMYK .2/0/.1/0: nền icon CAS |
| 6 | `[PROMOTED]` | `COL-14` | CMYK đọc trực tiếp = **.2/.08/0/0** (Phần 4 ghi .2/.1/0/0 từ mẫu pixel). Cập nhật thông số chính xác hơn; dùng cho ô tiêu đề bảng bài tập (`Table Ex-11/12`) |
| 7 | `[PROMOTED]` | `COL-16` | CMYK .1/0/.1/0 xác nhận từ nội dung PDF; dùng thêm làm **nền panel đồ thị** (`CMP-41`) |
| 8 | `[REFINED]` | `COL-02` | Dùng thêm: tiêu đề + thanh Quick Check/Answers, ✔, số đáp án, ◀ Figure Ex-4 |
| 9 | `[REFINED]` | `COL-03` | Dùng thêm: tiêu đề Exercise Set + thanh, nhãn dải bài ("1–10"), "Writing", khung/thanh nhãn Focus, tam giác ▲◀ ở hình bài tập, nhãn icon |
| 10 | `[REFINED]` | `COL-01` | Dùng thêm: "Solution (a) and (b)." (nhiều nhãn trong một ví dụ) |
| 11 | `[REFINED]` | `COL-06` | Trắng (gray 1): chữ "FOCUS ON CONCEPTS" trên thanh nhãn |

| STT | Thẻ | ID | Thông số nét |
|---|---|---|---|
| 1 | `[NEW]` | `STR-20` | **Thanh tiêu đề khối bài tập:** 1,99 bp, dài trọn khối chữ (47,1→549,3 verso; 63,3→565,4 recto), nằm ở **baseline tiêu đề + 7,0** (Quick Check b=494 → y=501,1; Answers b=660 → 666,9; Exercise Set b=69,0 → 76,0). Màu: `COL-02` (Quick Check, Answers), `COL-03` (Exercise Set). Là cùng kiểu 1,99 bp với `STR-16` nhưng dài trọn khối |
| 2 | `[NEW]` | `STR-21` | **Viền Focus on Concepts:** 0,5 bp `COL-03`, không nền; x 63,5→302,1 (rộng 238,6); cạnh trên y=300,2 (chỉ ở đầu khối); **hai cạnh bên chạy liền qua điểm ngắt cột** (y 300,5→596,4 ở cột 1; y 60,5→195,0 ở cột 2); cạnh dưới (y=194,8; x 326,3→565,4) chỉ ở cuối khối. Khối **hở** ở chỗ ngắt, nối tiếp sang cột kế |
| 3 | `[NEW]` | `STR-22` | **Thanh nhãn Focus:** nét dày 12,95 bp `COL-03`, x 63,3→162,9 (rộng 99,6), tâm y=302,5 (dải 296,0→309,0); chữ `TYP-FOCUSLBL` baseline 305,0 (đáy thanh = baseline + 4,0) |
| 4 | `[NEW]` | `STR-23` | **Panel đồ thị:** nền `COL-16`; lưới 0,5 bp `COL-18` (hình bài tập: bước **6,78 bp**; hình 1.1.18: bước **14,84 bp** với viền `COL-17` 0,5 bp); trục đen 0,5 bp. Chi tiết bố trí: `CMP-41` |
| 5 | `[NEW]` | `STR-24` | **Icon công nghệ:** ô vuông **8,8 × 9,0 bp**, viền gray 0 0,5 bp, nền `COL-20` (Graphing Utility, có đường cong vẽ trong) hoặc `COL-21` (CAS, chữ "C" Helvetica-Bold 6 pt) |
| 6 | `[NEW]` | `STR-25` | **Ô trống điền vào:** gạch chân 0,5 bp gray 0, dài **35,9 bp** (cố định), đặt sát baseline (y = baseline − 0,25). Dùng trong Quick Check (13 mẫu) |
| 7 | `[REFINED]` | `STR-17` | Tam giác nhãn 5,8×5,8: thêm hướng ◀ (hình ở bên trái) và màu theo khối (`COL-02` trong Quick Check, `COL-03` trong Exercise/văn bản). Vị trí ◀ cuối ví dụ: **cách chữ cuối 6,0 bp** (3 mẫu: 449,4→455,4; 381,8→387,8; 553,5→559,5; mẫu Example 8 là 7,7) |
| 8 | `[REFINED]` | `STR-14` | Lưới bảng: bảng bài tập `Table Ex-11/12` dùng cùng 0,5 bp `COL-02`; hàng tiêu đề + cột đầu tô `COL-14` |

### B.2 — M3 Typography

| STT | Thẻ | ID | Thông số |
|---|---|---|---|
| 1 | `[NEW]` | `TYP-QCHEAD` | Tiêu đề Quick Check: dấu ✔ ZapfDingbats **19 pt** `COL-02` (x=lề khối, rộng 16), + chữ HOA Formata-Medium **10 pt** `COL-02` (x = lề + 16,0), + chú dẫn "(See page 79 for answers.)" Formata-Regular 8 / Formata-Italic 8 `COL-02`, cách tiêu đề 15,0 bp, cùng baseline |
| 2 | `[NEW]` | `TYP-EXSETHEAD` | "EXERCISE SET 1.1": Formata-Medium 10 `COL-03`, HOA, baseline = đỉnh chữ trang + 2,0 (b=69,0 so với b=67,0 của heading tiểu mục) ; legend icon: icon cách tiêu đề 20,3, nhãn Formata-Regular 8 `COL-03` cách icon 3,9; icon thứ hai cách nhãn trước 14,4 |
| 3 | `[NEW]` | `TYP-EXRANGE` | Nhãn dải bài: Formata-Medium **9 pt** `COL-03` ("1–10", "11–12", "17–20 True–False", "21–26", "27–30"), cách nội dung 5,0 bp; kết nhóm bằng ■ `TYP-ENDMARK` cách chữ cuối 8,0 |
| 4 | `[NEW]` | `TYP-EXBODY` | Thân bài tập: Times-Roman **9,5 pt / pitch 11,45 bp (≈11,5 pt)**, canh đều hai bên; giữa hai bài: **+2,0 bp** (554,36 → 567,81 = 13,45) |
| 5 | `[NEW]` | `TYP-EXNUM` | Số bài: Times-Bold 9,5, **canh phải tại lề cột + 11,8** (VD "1." x68→75 trong cột x63,3); số hai chữ số bắt đầu sát lề cột ("10." x47→59, "13." x310→322); chữ bài bắt đầu tại **lề cột + 16,7** |
| 6 | `[NEW]` | `TYP-EXPART` | Phần con (a)(b)(c)(d): Times-Roman 9,5, x = lề cột + 16,7; lưới 2 cột (cột 2 tại lề cột + 129,7, ví dụ "(b)" x193 và x346); pitch dòng 15,0 bp (có chỉ số dưới); mục (i)(ii)(iii): x = lề cột + 21,7 đến + 22,0 |
| 7 | `[NEW]` | `TYP-WRITING` | "Writing": Formata-Medium 9 `COL-03`, nằm ngay sau số bài (+5,0) trên cùng dòng |
| 8 | `[NEW]` | `TYP-FOCUSLBL` | "FOCUS ON CONCEPTS": Formata-Bold 7,5 trắng `COL-06`, HOA, **có giãn chữ** (90 bp cho 17 ký tự), x=lề thanh + 4,7 |
| 9 | `[NEW]` | `TYP-ANS` | Đáp án Quick Check: số "n." Times-Bold 9,5 `COL-02`, nội dung Times-Roman 9,5 (MTMI cho biến), **một dòng duy nhất canh đều trọn khối** (x 63,3 → 565,4), các mục cách nhau bằng keo giãn |
| 10 | `[NEW]` | `TYP-ENDMARK` | ■ ZapfDingbats 8 pt `COL-19`, kết đoạn mô tả nhóm bài |
| 11 | `[REFINED]` | `TYP-FIGCAP` | Số hiệu hình/bảng của bài tập: "Figure Ex-n", "Table Ex-n" Times-Bold 8, n = số bài; tam giác theo `STR-17` |
| 12 | `[REFINED]` | `TYP-SOL` | "Solution (a) and (b)." : chữ "Solution" Times-BoldItalic 11 `COL-01`, ngoặc Times-Bold 11 thẳng, chữ cái phần Times-BoldItalic. Ví dụ nhiều phần có nhiều nhãn Solution; **pitch giữa các nhãn = 33,3 bp** khi mỗi nhãn kèm 1 công thức; công thức hiển thị **cách nhãn +17,7 bp** |
| 13 | `[REFINED]` | `TYP-EXLBL` | Lưới phần con của đề ví dụ: bốn cột, bước **72,0 bp** (x 211,5 / 283,2 / 355,4 / ≈427), pitch dòng 16,2 bp; "Example 8" cách nội dung 10,0 |
| 14 | `[REFINED]` | `TYP-MATH` | Chỉ số dưới giới hạn trong bài tập: MTMI/MTSYN **6,6 pt**; dấu ± và ∓ phía trên giới hạn MTSYN **4,8 pt**; "lim" Times-Roman 9,5. Thêm phông: MathematicalPi-One (phép ≈), MathematicalPiOneOblique, NewCenturySchlbk-Italic 7 ("v" trên trục hình), Helvetica-Bold 6 ("C" trong icon) |
| 15 | `[REFINED]` | `TYP-FIGLBL` | Nhãn trục xoay "Mass", "Length", "Speed": TradeGothic 8 |

### B.3 — M1 Hình học & vị trí

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` | **Hai cột bài tập:** cột 1 = lề trái khối → +239,1/239,4; cột 2 bắt đầu tại **lề + 263,0** (recto: 326,3→565,4; verso: 310,1→549,3); khe **23,9 bp**. Chiếm trọn khối chữ 504 (không còn vùng trái 144 như thân bài) |
| 2 | `[NEW]` | **Thứ tự khối cuối mục:** (1) văn bản/ví dụ → (2) Quick Check Exercises (tiêu đề cách dòng cuối ví dụ **26,0**: b=468 → 494) → (3) Exercise Set bắt đầu trên trang kế (đầu trang, b=69,0) → (4) Quick Check Answers **neo đáy trang cuối của Exercise Set** (tiêu đề b=660, thanh y=666,9, dòng đáp án b=686) |
| 3 | `[NEW]` | Dòng đầu danh sách sau thanh tiêu đề: **thanh + 18,9–19,1** (501,1 → 520,0; 666,9 → 686,0); riêng Exercise Set đoạn mô tả đầu cách thanh 18,2 (76,0 → 94,2) |
| 4 | `[NEW]` | Bài đầu tiên sau đoạn mô tả nhóm: cách **+15,0 bp** (117,1 → 132,1) |
| 5 | `[NEW]` | **Icon** treo ngoài cột: cạnh phải icon = lề cột − 3,9 (verso: x34,4→43,2 cạnh cột 47,1) hoặc − 4,3 (cột 2 recto: x313,2→322,0 cạnh cột 326,3); icon cao 9,0, đáy = baseline nhãn dải + 1,2 |
| 6 | `[NEW]` | **Panel hình bài tập:** rộng 108,9–140,6 bp, cao 47,4–77,3; cạnh trái = lề cột + 19,4…25,7 (không canh giữa); caption `◀ Figure Ex-n` nằm **bên phải đáy panel**, cách mép phải panel ≈ 14 bp |
| 7 | `[NEW]` | **Hình 1.1.17** (4 tiểu hình, chiều rộng cột chính): ▲ ở **mép trái hình** (x133,6), chữ caption +7,4. **Hình 1.1.18**: panel lưới 133,9×116,0 tại x45,2→179,1 (vùng trái, lệch 1,9 ra ngoài lề 47,1), caption ▲ tại x47,1 dưới panel |
| 8 | `[NEW]` | **Hộp Focus bên trong:** số bài ở lề hộp + 6,7 (x70→82), chữ bài ở hộp + 23,5 (x87): tức đệm trái **7,0** và cùng nhịp chữ như cột thường (cột + 16,7 + 7,0). Hình trong hộp canh giữa theo hộp |
| 9 | `[PROMOTED]` | `WL-04`: dòng cuối cột bài tập trang 78: b=692,0; đáy khối đáp án b=686 → đáy `\textheight` vẫn ≈ 694,0 (không đổi) |

### B.4 — `[CONFLICT]`

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[CONFLICT]` | **Cỡ chữ/độ giãn dòng:** thân bài = Times 10/12 (`TYP-BODY`), phần bài tập = **9,5/11,5** (pitch 11,45). *Nguyên nhân:* thiết kế có chủ đích — phần bài tập là khối phụ chạy hai cột, thu nhỏ ≈ 95%. *Quy tắc:* môi trường `exercises`/`quickcheck`/`focus` đặt `\fontsize{9.5}{11.5}` riêng; không áp lên thân bài |
| 2 | `[CONFLICT]` | **Khe cột:** `GEO-` khe cột giữa vùng bên lề và cột chính = 11,5; bài tập hai cột có khe **23,9**. *Nguyên nhân:* hai bố cục khác nhau: thân bài (vùng trái 144 + cột chính 359) so với bài tập (2 × 240). *Quy tắc:* `\columnsep=11.5bp` chỉ cho thân bài; môi trường `multicols` bài tập dùng `\columnsep=23.9bp`; vùng trái không tồn tại ở trang bài tập |
| 3 | `[CONFLICT]` | **Thanh 1,99 bp:** Phần 3 thanh tiêu đề mục (CMP-05) = 1,0 bp **tràn lề**, đỏ; Phần 5 thanh khối bài tập = 1,99 bp **trong khối chữ**, xanh dương/xanh ngọc. *Nguyên nhân:* hai cấp khác nhau: tiêu đề mục chính (trang trí chương) vs khối phụ cuối mục. *Quy tắc:* hai macro: `\sectionrule` (1,0 bp, bleed) và `\blockrule` (1,99 bp, trọn khối chữ) |
| 4 | `[CONFLICT]` | **Màu nhấn theo khối:** Phần 3–4 nhãn/tiêu đề dùng đỏ (ví dụ, mục) hoặc xanh dương (tiểu mục, định nghĩa). Phần 5: Quick Check = `COL-02` xanh dương, Exercise Set + Focus = `COL-03` xanh ngọc, tam giác nhãn hình đổi theo khối chứa. *Nguyên nhân:* thiết kế có chủ đích, màu nhấn gắn với **thành phần sư phạm**. *Quy tắc:* `\blockaccent` (Example=`COL-01`, QuickCheck=`COL-02`, Exercises/Focus=`COL-03`, Definition=`COL-02`); tam giác và rule lấy `\blockaccent` hiện hành |
| 5 | `[CONFLICT]` | **Tiền tố hình:** Phần 4 hình `1.1.n` (bộ đếm chương.mục.n); Phần 5 hình `Ex-n`, bảng `Ex-n` theo số bài, và vẫn có `1.1.17`, `1.1.18` ở thân bài trong cùng 4 trang. *Quy tắc:* hai bộ đếm: `figure` (c.s.n) và `exfigure` (= số bài hiện tại); `\caption` chọn nhãn theo môi trường |

### B.5 — M6/M7/M8/M10 Thành phần mới

| STT | Thẻ | ID | Mô tả |
|---|---|---|---|
| 1 | `[NEW]` | `CMP-34` | **Quick Check Exercises.** Tiêu đề `TYP-QCHEAD` + thanh `STR-20` (`COL-02`); danh sách đánh số (`TYP-EXNUM`) hai cột chảy tuần tự, bài có thể **bị cắt giữa hai cột**; chỗ điền = `STR-25`. Khoảng trên: 26,0 bp (baseline→baseline) từ dòng cuối ví dụ. *Gợi ý:* `multicols` (không `\raggedcolumns`), `enumitem` với `labelwidth=11.8bp, leftmargin=16.7bp, labelsep=4.9bp`, `\rule` 35,9bp cho blank |
| 2 | `[NEW]` | `CMP-35` | **Quick Check Answers.** Tiêu đề ✔ + chữ + thanh (`COL-02`) neo đáy trang cuối Exercise Set; một dòng đáp án canh đều trọn khối; số đáp án `COL-02` đậm. *Gợi ý:* `\vfill` + `\hbox to \textwidth` các mục cách nhau `\hfill` |
| 3 | `[NEW]` | `CMP-36` | **Exercise Set heading.** Đầu trang (b=69,0), thanh `STR-20` (`COL-03`), chú giải hai icon (`CMP-40`) cùng dòng tiêu đề. Có tên mục "1.1" |
| 4 | `[NEW]` | `CMP-37` | **Đoạn mô tả nhóm bài:** `TYP-EXRANGE` + văn bản + ■ (`TYP-ENDMARK`); chiếm đủ một cột, không thụt; cách bài đầu 15,0 bp. Nhãn dải đặt tại lề cột. *Gợi ý:* `\exgroup{1--10}{text}` |
| 5 | `[NEW]` | `CMP-38` | **Bài tập.** Số treo, chữ chính, phần con theo lưới 2 cột, hình/bảng kèm theo (panel `CMP-41`). Khoảng giữa bài 13,45 (+2,0). Bài có công thức tách dòng (bài 21–26): mục (i)(ii)(iii) tại +21,7 |
| 6 | `[NEW]` | `CMP-39` | **Focus on Concepts.** Thanh nhãn `STR-22` (chữ trắng `TYP-FOCUSLBL`) chồng lên cạnh trên khung `STR-21`; đệm trái 7,0; các bài số tiếp theo (31, 32); hình trong khối (Figure Ex-31, Ex-32) canh giữa hộp, caption ▲; **ngắt cột/trang**: hai cạnh bên liền, cạnh trên/dưới chỉ ở đầu/cuối. *Gợi ý:* `tcolorbox` `breakable, enhanced, boxrule=0.5bp, colframe=COL-03, colback=white, left=7bp, top=…` + `\overlay` thanh nhãn; `bottom hidden/top hidden` cho phần giữa |
| 7 | `[NEW]` | `CMP-40` | **Icon công nghệ:** (a) `Graphing Utility` (COL-20 + đường cong), (b) `CAS` (COL-21 + chữ C). Xuất hiện: legend ở tiêu đề Exercise Set; marker treo trước nhãn dải 11–12 (graph), 13–16 (CAS), bài 33 (graph, tại khe cột 2). *Gợi ý:* TikZ `\node[minimum size=8.8bp×9bp]`, đặt bằng `\llap`/`\marginpar` |
| 8 | `[NEW]` | `CMP-41` | **Panel đồ thị trên lưới:** nền `COL-16`, lưới `COL-18` 0,5 bp bước 6,78 (hình bài tập) hoặc 14,84 (hình 1.1.18 viền `COL-17`), đường cong đen 0,5–0,8 bp, điểm hở/đặc, nhãn trục `TYP-FIGLBL`; caption ◀ bên phải đáy (`Figure Ex-n`). *Gợi ý:* TikZ `\draw[step=6.78bp, COL-18, line width=0.5bp] grid` trên `\fill[COL-16]` |
| 9 | `[REFINED]` | `CMP-27` | **Example nhiều phần:** (1) đề bài có lưới phần con 4 cột (bước 72,0) cho các giới hạn; (2) nhiều nhãn "Solution (x) and (y)." trong một Example; (3) ◀ kết ví dụ cách chữ cuối **6,0 bp** — `[PROMOTED]` `HYPOTHESIS ≈6 → EXACT 6,0` (3/4 mẫu; mẫu Example 8 = 7,7: do chữ cuối là chữ nghiêng có kern phải, `[HYPOTHESIS]`) |
| 10 | `[REFINED]` | `CMP-29` | Bảng bài tập (`Table Ex-11`, `Ex-12`): 2 hàng × 18,25 bp (cao 36,5), cột đầu 26,8 bp, các cột giá trị đều (29,4 hoặc 33,95), tô `COL-14` cho hàng/cột tiêu đề, caption `▲ Table Ex-n` ở dưới-trái bảng; x bảng 51,4→281,9 (230,5) và 65,0→268,4 (203,4) |
| 11 | `[REFINED]` | `CMP-24` | Header trang chính văn xác nhận ở trang 76–79 (verso: folio + "Chapter 1 / Limits and Continuity"; recto: "1.1 Limits (An Intuitive Approach)" + folio, baseline 43,0). Không có footer; trang bài tập **không** đổi header |

### B.6 — Vi chi tiết

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` | Giới hạn lồng trong bài tập: `lim` + chỉ số dưới 6,6 pt; dấu ± nhỏ 4,8 pt phía trên chỉ số cho giới hạn một phía |
| 2 | `[NEW]` | Từ khoá điền chỗ trống: các cụm chữ nghiêng dài ("provided the values of") không đổi font, chỉ chèn blank 35,9 |
| 3 | `[NEW]` | Hình bài tập đặt **cạnh** bài tương ứng khi còn chỗ (cột kia), không bắt buộc ngay dưới bài; 2 hình chồng lên cột phải của trang 77 |
| 4 | `[NEW]` | Công thức inline lớn (căn thức, phân số) trong bài 13–16: kéo giãn pitch dòng lên ≈ 20–23 bp |
| 5 | `[NEW]` | Mảng "Table Ex-n" có ký hiệu "⋮" (MathematicalPi) trong một ô: không có |
| 6 | `[NEW]` | Slug trang in: "August 31, 2011 19:37 C01 Sheet number n Page number m cyan magenta yellow black" và dấu cắt — bỏ qua khi dựng lại |

---

## C. Đồng bộ SCL v5

### C1. Bảng Cập nhật Registry (chỉ dòng mới/sửa so với SCL v4)

| STT | Thao tác | ID | Thông số cốt lõi cập nhật | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| 1 | NEW | COL-17 | K40 (lưới/viền hình 1.1.18) | [EXACT] | P5 |
| 2 | NEW | COL-18 | K50 (lưới hình bài tập) | [EXACT] | P5 |
| 3 | NEW | COL-19 | .5/0/.15/0 (■ kết nhóm) | [EXACT] | P5 |
| 4 | NEW | COL-20 | 0/.1/.3/0 (icon Graphing) | [EXACT] | P5 |
| 5 | NEW | COL-21 | .2/0/.1/0 (icon CAS) | [EXACT] | P5 |
| 6 | PROMOTED | COL-14 | CMYK .2/.08/0/0 (thay .2/.1/0/0) | [EXACT] | P5 |
| 7 | PROMOTED | COL-16 | .1/0/.1/0 xác nhận; thêm nền panel đồ thị | [EXACT] | P5 |
| 8 | REFINED | COL-02/03/01/06 | Phạm vi dùng thêm theo khối (B.1) | [EXACT] | P5 |
| 9 | NEW | STR-20 | Thanh khối 1,99 bp, trọn khối chữ, baseline+7,0; COL-02/COL-03 | [EXACT] | P5 |
| 10 | NEW | STR-21 | Viền Focus 0,5 COL-03, hở ở chỗ ngắt | [EXACT] | P5 |
| 11 | NEW | STR-22 | Thanh nhãn 12,95 COL-03, x63,3→162,9 | [EXACT] | P5 |
| 12 | NEW | STR-23 | Panel đồ thị: lưới 0,5, bước 6,78/14,84 | [EXACT] | P5 |
| 13 | NEW | STR-24 | Icon 8,8×9,0 viền 0,5 | [EXACT] | P5 |
| 14 | NEW | STR-25 | Blank 35,9 bp 0,5 bp | [EXACT] | P5 |
| 15 | REFINED | STR-17 | Hướng ◀, màu theo khối, gap 6,0 | [EXACT] | P5 |
| 16 | REFINED | STR-14 | Bảng bài tập dùng chung lưới 0,5 COL-02 | [EXACT] | P5 |
| 17 | NEW | TYP-QCHEAD | ✔ Zapf 19 + Formata-Medium 10 + chú dẫn Formata 8 | [EXACT] | P5 |
| 18 | NEW | TYP-EXSETHEAD | Formata-Medium 10 COL-03, b=69,0 | [EXACT] | P5 |
| 19 | NEW | TYP-EXRANGE | Formata-Medium 9 COL-03, gap 5,0 | [EXACT] | P5 |
| 20 | NEW | TYP-EXBODY | Times 9,5/11,45; giữa bài +2,0 | [EXACT] | P5 |
| 21 | NEW | TYP-EXNUM | Bold 9,5 canh phải tại +11,8; chữ tại +16,7 | [EXACT] | P5 |
| 22 | NEW | TYP-EXPART | (a)(b) +16,7; cột 2 +129,7; pitch 15,0; (i) +21,7 | [EXACT] | P5 |
| 23 | NEW | TYP-WRITING | Formata-Medium 9 COL-03 | [EXACT] | P5 |
| 24 | NEW | TYP-FOCUSLBL | Formata-Bold 7,5 trắng, giãn chữ | [EXACT]/[ESTIMATED] | P5 |
| 25 | NEW | TYP-ANS | Đáp án một dòng canh đều, số COL-02 | [EXACT] | P5 |
| 26 | NEW | TYP-ENDMARK | ■ Zapf 8 COL-19 | [EXACT] | P5 |
| 27 | REFINED | TYP-FIGCAP | Figure/Table Ex-n theo số bài | [EXACT] | P5 |
| 28 | REFINED | TYP-SOL | Nhãn "Solution (x) and (y)."; pitch 33,3; công thức +17,7 | [EXACT] | P5 |
| 29 | REFINED | TYP-EXLBL | Lưới phần con 4 cột bước 72,0, pitch 16,2 | [EXACT] | P5 |
| 30 | REFINED | TYP-MATH | Sub 6,6; ± 4,8; thêm 4 phông | [EXACT] | P5 |
| 31 | REFINED | TYP-FIGLBL | Nhãn xoay TradeGothic 8 | [EXACT] | P5 |
| 32 | NEW | CMP-34 | Quick Check Exercises | [EXACT] | P5 |
| 33 | NEW | CMP-35 | Quick Check Answers (neo đáy trang cuối) | [EXACT]/[ESTIMATED] | P5 |
| 34 | NEW | CMP-36 | Exercise Set heading + legend icon | [EXACT] | P5 |
| 35 | NEW | CMP-37 | Đoạn mô tả nhóm bài | [EXACT] | P5 |
| 36 | NEW | CMP-38 | Bài tập (số treo, lưới phần con) | [EXACT] | P5 |
| 37 | NEW | CMP-39 | Focus on Concepts (khung hở, thanh nhãn) | [EXACT] | P5 |
| 38 | NEW | CMP-40 | Icon công nghệ (Graphing, CAS) | [EXACT] | P5 |
| 39 | NEW | CMP-41 | Panel đồ thị trên lưới | [EXACT] | P5 |
| 40 | REFINED | CMP-27 | Nhiều Solution; ◀ gap 6,0 | [EXACT] | P5 |
| 41 | REFINED | CMP-29 | Bảng bài tập 2×18,25 | [EXACT] | P5 |
| 42 | REFINED | CMP-24 | Header xác nhận 76–79 | [EXACT] | P5 |
| 43 | NEW | GEO-06 | Hai cột bài tập: cột 239,1–239,4, khe 23,9; cột 2 tại +263,0 | [EXACT] | P5 |
| 44 | NEW | GR-19 | Thứ tự khối cuối mục: ví dụ → Quick Check → (trang mới) Exercise Set → Answers neo đáy | [EXACT]/[ESTIMATED] | P5 |
| 45 | NEW | GR-20 | Màu nhấn gắn thành phần sư phạm (`\blockaccent`) | [EXACT] | P5 |
| 46 | NEW | GR-21 | Tam giác nhãn hình chỉ vào hình (▲◀▶) | [EXACT] | P5 |
| 47 | CONFLICT | TYP-BODY vs TYP-EXBODY | 10/12 vs 9,5/11,5 (có chủ đích) | [EXACT] | P1+P5 |
| 48 | CONFLICT | GEO (khe cột) | 11,5 (thân) vs 23,9 (bài tập) | [EXACT] | P1+P5 |
| 49 | CONFLICT | STR-05/CMP-05 vs STR-20 | 1,0 bleed đỏ vs 1,99 trọn khối xanh | [EXACT] | P3+P5 |
| 50 | CONFLICT | COL-01..03 | Màu nhấn theo khối | [EXACT] | P3–P5 |
| 51 | CONFLICT | Bộ đếm hình | `1.1.n` vs `Ex-n` | [EXACT] | P4+P5 |
| 52 | PROMOTED | COL-04/05 | Một đen duy nhất cho thân/số | [HYPOTHESIS] | P5 |

### C2. Watchlist cập nhật cho Phần 6
Đã bỏ các mục RESOLVED: `WL-05`, `WL-13`, `WL-31`; `WL-19` còn nửa `STR-06` → `WL-19b`.

| STT | ID | Nội dung | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Heading chương/mục/tiểu mục 2 dòng | OPEN |
| 2 | WL-06 | Heading cấp dưới tiểu mục | OPEN |
| 3 | WL-08 | Phông Formata thay thế (thêm mẫu độ rộng ở A mục 4) | OPEN |
| 4 | WL-10 | Reset bộ đếm ở ranh giới mục/chương (ví dụ, hình, bảng, bài, công thức) | OPEN |
| 5 | WL-11 | Hộp định lý, cảnh báo, Historical Note | OPEN |
| 6 | WL-12 | Dấu kết chứng minh; ký hiệu đặc thù | OPEN |
| 7 | WL-14 | Lệch 6 bp dòng đầu sau tiêu đề mở mục | OPEN |
| 8 | WL-15 | Kẻ STR-05 verso tràn 15,0 | OPEN |
| 9 | WL-16 | Độ rộng dòng TOC | OPEN |
| 10 | WL-17 | Keo dọc TOC | OPEN |
| 11 | WL-18 | Phụ lục sang trang mới | OPEN |
| 12 | WL-19b | Icon `STR-06` tiền phần | OPEN |
| 13 | WL-22 | Mở chương trên trang chẵn | OPEN |
| 14 | WL-23 | Neo khối đỏ chương x=266,5 | OPEN |
| 15 | WL-24 | Nhãn hộp THEOREM/WARNING/NOTE | OPEN |
| 16 | WL-25 | Heading tiểu mục 2 dòng; khoảng trên khi đứng sau hộp/hình | OPEN |
| 17 | WL-26 | Hộp định nghĩa ngắt trang | OPEN |
| 18 | WL-27b | Neo hộp bên lề | OPEN |
| 19 | WL-28 | Hộp tóm tắt chương | OPEN |
| 20 | WL-29 | Bullet 2 cột (cột 2 tại x=360,4) | OPEN |
| 21 | WL-30 | Bleed phải STR-01 | OPEN |
| 22 | WL-32 | Dựng lại hình vector TikZ | OPEN |
| 23 | WL-33 | Kiểm chứng `\abovedisplayskip` (chỉ có +17,7 mới) | OPEN |
| 24 | WL-34 | Ví dụ kết thúc bằng công thức: vị trí ◀ | OPEN |
| 25 | WL-35 | Phông toán thay thế (thêm MathematicalPi-One/Oblique, NewCenturySchlbk-Italic) | OPEN |
| 26 | WL-36 | Hộp bên lề xếp chồng | OPEN |
| 27 | WL-37 | Exercise Set có bắt buộc sang trang mới không (ở đây trang 76 đã đầy nên không phân biệt được) | OPEN (mới) |
| 28 | WL-38 | Quy tắc cắt bài giữa hai cột và độ rộng thấp nhất phần dư; Quick Check Answers khi trang cuối đầy | OPEN (mới) |
| 29 | WL-39 | Nhóm bài khác: "Technology Exercises", "Writing", "Discussion", đoạn mô tả có icon ở lề trái trang chẵn/lẻ (x treo −3,9/−4,3) | OPEN (mới) |
| 30 | WL-40 | Chi tiết trong hình: đường cong, điểm hở/đặc, mũi tên của panel đồ thị (độ dày, bán kính) chưa đo | OPEN (mới) |
| 31 | WL-41 | Khoảng giữa bài khi có hình chiếm cột (b=159→264 trang 77) và cân bằng hình/bài giữa hai cột | OPEN (mới) |

---

## D. Giới hạn của Phần 5
- Chỉ 4 trang đại diện; chưa gặp: Technology Exercises riêng, Discussion, Review, Supplementary exercises, đáp án cuối sách.
- Chi tiết bên trong hình (độ dày đường cong, kích thước chấm, đầu mũi tên) chưa đo; `CMP-41` chỉ chốt nền, lưới, trục, caption.
- `[HYPOTHESIS]`: nguyên nhân khoảng 7,7 (thay vì 6,0) trước ◀ ở Example 8; chọn một đen duy nhất (`COL-04`).

# Đánh giá thẩm mỹ & tính hài hòa — Pearson University Physics Design System

**Ngày:** 2026-11-22 · **Người đánh giá:** Art Director / Editorial Design Critic (vai trò được giao)

## Phạm vi và giới hạn bằng chứng (đọc trước)

Đánh giá dựa trên những gì **thực sự đã được dựng và nhìn thấy**: `demos/demo_01_*.pdf` (13 trang), `src/qg_phase1…4_test.pdf` và 16 hình `src/figures/*.tikz`. Tôi đã render và xem trực tiếp các trang này.

Ba giới hạn làm điểm số **chỉ mang tính tạm thời**:
1. Mọi trang dùng **nội dung giả** (một vài dòng mẫu). Nhịp điệu thật của một trang sách dày chữ chưa được thử.
2. **Không có ảnh thật** (hero, chân dung, ảnh Figure 1.1). Hero là khối xám phẳng.
3. Phông là **Times/Helvetica thay thế**, không phải Minion Pro/Helvetica Neue như thiết kế. Phần "nghệ thuật chữ" vì vậy bị đánh giá trên một bộ phông tạm.

Tôi **chưa so sánh** với trang sách gốc *University Physics*; mọi nhận xét về "đúng tinh thần gốc" chỉ dựa trên bản đặc tả trong `design/`.

---

## 1. Kết luận tổng hợp (Executive Aesthetic Verdict)

**Điểm trung bình: 6.1 / 10** (có trọng số thô, xem bảng §2).

Hệ thống có **một bộ xương tốt và một lớp da chưa hoàn thiện**. Bộ xương là lưới bất đối xứng 65.5/31.0, bảng màu nhất quán và vài hộp sư phạm có "DNA" chung (góc vuông, nét 0.75pt, thanh tiêu đề đặc). Lớp da — phông, đồ họa, chi tiết vi mô — đang ở mức *bản dựng kỹ thuật*, chưa phải *bản in*. Thiết kế **an toàn, sạch, đáng tin**, nhưng chưa có cá tính; và có vài lỗi thị giác thật (khối chân dung đen, nhãn sơ đồ tổng kết không đọc được) mà các bước "kiểm toán" trước đó đã **bỏ sót**, vì chúng chỉ đo kích thước, không nhìn trang.

---

## 2. Bảng chấm điểm 6 trụ cột

| # | Trụ cột | Điểm | Nhận định một dòng |
|---|---|---:|---|
| 1 | Bố cục & nhịp điệu không gian | 6.5 | Lưới tốt; các trang mật độ cao còn thưa và mất cân đối |
| 2 | Màu sắc & cảm xúc | 6.5 | Bộ ba navy–cam–kem hợp lý; màu nhấn quá nhiều và vài cặp tương phản yếu |
| 3 | Nghệ thuật chữ & phân cấp | 5.5 | Phân cấp rõ nhưng phông tạm, thiếu tinh chỉnh vi mô |
| 4 | Đồ họa kỹ thuật & hộp sư phạm | 5.5 | Hộp nhất quán; hình vector còn "phác thảo", có lỗi hiển thị |
| 5 | Nhất quán xuyên suốt | 6.5 | Họ trang thống nhất; nhưng trang Summary/Problems lệch tông |
| 6 | Trải nghiệm người đọc | 6.0 | Sạch, đáng tin, nhưng nhạt và chưa "truyền cảm hứng" |
| | **Trung bình** | **6.1** | |

---

## 3. Phân tích chi tiết

### Trụ cột 1 — Bố cục & nhịp điệu (6.5/10)

**Tốt:**
- Tỷ lệ 65.5 : 31.0 (≈ 2.11 : 1) cho cột chính : cột lề là lựa chọn cổ điển và hiệu quả. Ở 10pt, cột chính 343pt chứa ~75 ký tự/dòng — hơi dài so với mức lý tưởng 55–66, nhưng chấp nhận được cho sách tham khảo.
- Cơ chế phản chiếu hoạt động: số trang và cột lề đổi bên đúng ở các trang lẻ/chẵn (đã đo). Khi mở trang đôi, cột lề nằm ở **mép ngoài** của cả hai trang, đúng tinh thần biên tập.

**Chưa tốt:**
- **Khoảng trắng không được phân phối có chủ đích.** Đo trên demo: các trang 2, 3, 6, 8, 10–13 có **92–98% là nền trắng** (lượng "mực" cực thấp). Điều này một phần do nội dung giả, nhưng cũng cho thấy hệ thống **chưa có quy tắc lấp/cân trang**: trang Key Terms (demo tr.13) có hộp cao ~25mm rồi ~60% trang trống; cột bài tập không cân đáy.
- **Mục lục** (demo tr.3): tiêu đề `DETAILED CONTENTS` 22pt nằm *trong* cột trái của `multicols`, đẩy dòng nội dung đầu tiên xuống và để cột phải bắt đầu "cao hơn". Hai cột không cùng điểm bắt đầu → mất đối xứng. Ngắt từ `VEC-TORS` ở dòng chương in hoa justified, tạo khoảng cách chữ giãn xấu.
- **Lưới 3 cột bài tập** (demo tr.13): `Exercises` ở cột 1, `Problems` ở cột 3, không có hàng tiêu đề chung → mắt không tìm được "điểm bắt đầu". Văn bản căn trái (ragged) ở cột ~35 ký tự là đúng kỹ thuật, nhưng đặc tả yêu cầu justified; hai quyết định này mâu thuẫn và chưa được giải quyết.
- **Lỗi bố cục thật (demo tr.6):** hàng `\PGRow` trên trang chẵn có văn bản cột chính **chạy sát/tràn mép phải trang** (chữ "Chú thích" bị cắt). Đây là lỗi chứ không phải thẩm mỹ; xuất hiện khi biên dịch bằng XeLaTeX với phông `fontspec`, nên cần điều tra, không nên bỏ qua.
- **Trang Summary** (demo tr.12): 7 hàng chỉ lấp ~70% chiều cao; ~12% đáy trống mà các sơ đồ lại bị thu nhỏ cực nhỏ (xem trụ cột 4). Nghĩa là hệ thống đang **hy sinh độ đọc để nhét vừa trang không cần thiết**.

### Trụ cột 2 — Màu sắc & cảm xúc (6.5/10)

**Tốt:** navy `#0F3D5E` làm trục tiêu đề, cam `#E03C1F` làm điểm nhấn hành động, kem `#FDF7D5` đánh dấu "chế độ ôn tập" — ba vai trò rõ ràng, dễ học. Nền kem toàn trang Summary tạo đúng cảm giác "trang khác biệt".

**Chưa tốt (có số đo):**

| Cặp | Tương phản | Nhận xét |
|---|---:|---|
| Vermilion trên trắng | 4.34 : 1 | Dưới AA cho chữ nhỏ (nhãn `CAUTION`, `IDENTIFY`…) |
| Vermilion trên nền `#FDF2F0` / `#EBF5F8` / `#FDF7D5` | 3.96 / 3.92 / 4.02 : 1 | **Tệ hơn** trên nền hộp — đúng nơi dùng nhãn |
| Vectơ ochre `#B57C2A` trên trắng | 3.57 : 1 | Yếu cho nét mảnh/nhãn |
| Vectơ cam `#E68A3E` trên trắng | 2.60 : 1 | Quá nhạt; nằm sát ochre (1.37 : 1 giữa hai màu) → **khó phân biệt A và B** |
| Viền hộp `#8FBED1` / vạch header `#B8C2CC` trên trắng | 2.0 / 1.8 : 1 | Chấp nhận được cho trang trí, nhưng làm khung "mờ" |
| Navy `#0F3D5E` vs slate `#1B5E80` | 1.60 : 1 | Hai xanh đậm gần nhau: thừa một màu |

- **Quá nhiều màu nhấn:** trên một trang có thể xuất hiện đồng thời cam `#E03C1F`, hồng `#C81E78`, ochre `#B57C2A`, cam nhạt `#E68A3E`, xanh `#0077B6`, đỏ `#C81E5A` (crimson), và đỏ `#B91C1C` (bóng cricket). Cam `#E03C1F` và hồng `#C81E78` / crimson `#C81E5A` **gần như cùng họ đỏ** nhưng khác sắc độ — đứng gần nhau trên Summary và Problems trông như lỗi in, không như hệ màu có chủ đích.
- Vectơ kết quả dùng **cùng mã** `#E03C1F` với nhãn sư phạm (`CAUTION`, `IDENTIFY`). Màu mang hai nghĩa (cảnh báo/bước giải *và* kết quả vectơ) làm loãng "ngữ nghĩa" mà hệ thống tuyên bố.

### Trụ cột 3 — Nghệ thuật chữ & phân cấp (5.5/10)

**Tốt:** phân cấp 3 giây rõ: tiêu đề sans navy đậm → khái niệm serif → nhãn vermilion trong hộp → chú thích. Cặp serif thân bài + sans cho tiêu đề/nhãn là lựa chọn đúng, khớp tinh thần sách khoa học.

**Chưa tốt:**
- **Phông tạm làm mất cá tính.** Times + Helvetica là cặp "mặc định". Times ở 10pt trên cột hẹp trông gầy và hơi cứng; Helvetica đậm ở nhãn 9.5pt in hoa khá "thô". Minion Pro/Garamond sẽ ấm hơn nhiều. Đánh giá này **không công bằng với thiết kế gốc**, nhưng đúng với sản phẩm hiện có.
- **Số chương 70pt** (demo tr.4) dùng serif đậm đỏ trên khối xám nhạt `#CCCCCC` — hiệu ứng ổn nhưng ô xám nhạt, thiếu tương phản với hero xám-xanh phía sau: hai xám gần nhau làm ô số "chìm".
- **Tracking:** nhãn in hoa (`IDENTIFY`, `CAUTION`, `LEARNING GOALS`) **không có letter-spacing**. In hoa sans nhỏ luôn cần +2–4% tracking; hiện chúng dính và nặng.
- **Drop cap** (demo tr.4): chữ `T` cao 3 dòng nhưng các chữ kế tiếp `his` thành chữ hoa nhỏ lệch hàng với dòng 1–2, khoảng cách đến thân chữ chưa chỉnh (thiếu `findent`/`loversize`). Trông như nhãn dán hơn là drop cap biên tập.
- **Tên người trong Frontiers sidebar** (demo tr.9): `TÊN NHÀ NGHIÊN CỨU` bị justified → giãn chữ lớn ("TÊN      NHÀ"). Cột 54% của 162pt quá hẹp cho tên in hoa justified; nên ragged-left.
- **Leading cố định** (13.5pt cho 10pt; 12pt cho hộp) hợp lý, nhưng `\TOCRow` 8.5pt/11pt và ProblemItem dùng khoảng cách khác nhau mà không theo một lưới đường cơ sở chung → các cột cạnh nhau không thẳng hàng dòng.

### Trụ cột 4 — Đồ họa kỹ thuật & hộp sư phạm (5.5/10)

**Tốt:** các hộp thực sự chia sẻ DNA: góc 0px, thanh tiêu đề đặc, viền 0.75pt, hai vạch ngang cho dải (Caution, Test Your Understanding). `CautionBox` và `StrategyBox` cạnh nhau (demo tr.7) trông như cùng một họ. Đây là phần **mạnh nhất** của hệ thống.

**Chưa tốt — lỗi thật cần sửa:**
1. **Khối chân dung Frontiers sidebar là một hình chữ nhật ĐEN đặc** (demo tr.9). Nguyên nhân: placeholder dùng `\colorbox{PTRuleLight}{\rule{…}}`, mà `\rule` mặc định đen che hết nền xám. Đo trên PDF Phase 2 đã có fill `#000000` nhưng bị bỏ sót. Đây là lỗi hiển thị rõ nhất toàn dự án.
2. **Sơ đồ Summary (demo tr.12) không đọc được.** Hình gốc cao 36–40mm bị `\resizebox` thu về 17mm (tỷ lệ ~0.45): nhãn 8pt thành **~3.5pt**, nét mảnh thành sợi tóc. Với sách in, chữ nhỏ hơn ~5pt là không đạt. Kiểm toán Phase 5 chỉ ghi "vừa trang" mà không hỏi "có đọc được không".
3. **Sơ đồ vectơ còn mang tính phác thảo.** Quả cricket (Figure 1.2) và khối trụ (Figure 1.8) là hình học đơn giản, không có chiều sâu, **không có bàn tay**; nhãn dạng `\scriptsize` mảnh và nhỏ; khoảng trắng bên trong hình (nhất là `fig_1_13`, `fig_1_14`) quá rộng, vectơ bé xíu trong ô lớn.
4. **Hai vectơ cơ sở ochre và cam** (xem trụ cột 2) quá giống nhau trong `fig_sum_1`, `fig_1_13`.
5. **Hình rộng tràn trang trong demo** (tr.10: `fig_1_14`, `fig_1_13` tràn mép phải) — lỗi dàn trang demo, nhưng cho thấy hệ thống không có cơ chế bảo vệ chiều rộng.
6. **Ô số chương** `R = 50pt` thay vì 140pt, đã được ghi nhận; hiệu ứng "bo cong tinh xảo" chưa đạt — bán kính 50pt trên ô 115×130pt trông như bo góc thông thường, không có đường cong dài mượt đặc trưng.
7. **Bảng zebra** (demo tr.9): giữa các hàng có khe trắng nhỏ giữa dải nền và đường kẻ (cấu tạo `\colorbox` + `\rule` rời), làm bề mặt không liền khối; chỉ rộng 65.5% nên bên phải trống nửa trang.

### Trụ cột 5 — Nhất quán xuyên suốt (6.5/10)

Các trang Mục lục → Mở đầu → Nội dung → Summary → Problems **có cùng ngôn ngữ**: cùng header/footer, cùng navy/xám, cùng sans cho nhãn. Lật nhanh các trang demo, người xem nhận ra "một bộ".

**Nhưng:** Summary (nền kem toàn trang, tiêu đề 23.5pt) và Problems (trắng, tiêu đề nhóm 9.5pt) lệch tông mạnh — Summary "to và ấm", Problems "nhỏ và lạnh". Độ phân cấp tiêu đề **không có thang nhất quán**: `DETAILED CONTENTS` 22pt, `CHAPTER 1 / SUMMARY` 23.5pt, `Exercises` 9.5pt, `PROBLEMS` (đặc tả 19pt) không được thực hiện. Khoảng cách đứng trước tiêu đề (12/20/22pt) cũng rời rạc.

### Trụ cột 6 — Trải nghiệm người đọc (6.0/10)

Cảm giác tổng thể: **sạch, hiện đại vừa phải, đáng tin cậy**, đúng giọng sách giáo khoa đại học. Nhưng **nhạt và hơi "mẫu"**: thiếu một khoảnh khắc thị giác đáng nhớ nào (hero chỉ là khối xám, không có ảnh; đồ họa thiếu độ tinh xảo). Người đọc sẽ tin cậy cuốn sách nhưng không thấy bị hấp dẫn. Ở các trang dày đặc, chưa thể đánh giá vì chưa có nội dung thật.

---

## 4. Ba điểm sáng đắt giá nhất

1. **Lưới phản chiếu 65.5/31.0 với cột lề ra mép ngoài** — nền tảng biên tập đúng và có thể mở rộng.
2. **Họ hộp sư phạm có DNA chung** (góc vuông, thanh tiêu đề đặc, viền 0.75pt, vạch ngang đôi) — `CautionBox`, `StrategyBox`, `TestYourUnderstanding` đứng cạnh nhau trông như một hệ.
3. **Ba vai trò màu rõ ràng** (navy = cấu trúc, cam = hành động, kem = ôn tập) — dễ học và dễ mở rộng.

## 5. Hạt sạn thị giác & điểm bất hài hòa (trung thực, theo mức độ)

**Nghiêm trọng (lỗi hiển thị):**
- Khối chân dung Frontiers **đen đặc** thay vì xám placeholder.
- Sơ đồ Summary thu còn ~45% → nhãn ~3.5pt, **không đọc được**.
- `\PGRow` trên trang chẵn (XeLaTeX) có văn bản cột chính tràn mép phải.

**Đáng kể:**
- Vermilion chỉ đạt ~3.9–4.3 : 1 trên nền hộp ở đúng chỗ dùng nhãn nhỏ.
- Ochre `#B57C2A` và cam `#E68A3E` (1.37 : 1) khó phân biệt; cam `#E68A3E` chỉ 2.6 : 1 trên trắng.
- Quá nhiều màu nhấn đỏ/hồng gần nhau (`#E03C1F`, `#C81E5A`, `#C81E78`, `#B91C1C`).
- Mục lục: hai cột không cùng điểm bắt đầu; ngắt từ trong tên chương in hoa.
- Lưới 3 cột bài tập: không cân đáy, tiêu đề nhóm lệch cột.
- Tên in hoa justified trong Frontiers bị giãn chữ.
- Drop cap chưa chỉnh khớp thân đoạn.

**Nhỏ nhưng làm giảm cảm giác "xuất bản":**
- Nhãn in hoa không có tracking.
- Bảng zebra có khe trắng giữa các dải.
- Bán kính ô số chương 50pt (chưa đạt "đường cong chuẩn").
- Thang tiêu đề (22 / 23.5 / 9.5pt) không theo một tỷ lệ chung.
- Nội dung Summary lấp ~70% trang; ~12% đáy trống, trong khi hình bị thu nhỏ.

## 6. Đề xuất tinh chỉnh (định lượng, theo thứ tự ưu tiên)

| # | Việc cần làm | Giá trị đề xuất |
|---|---|---|
| 1 | Sửa placeholder chân dung | Dùng `\fcolorbox{PTRuleLight}{PTRuleLight}{\rule{\linewidth}{…}}` với `\color{PTRuleLight}` cho `\rule`, hoặc `\textcolor{PTRuleLight}{\rule…}`; không để mặc định đen |
| 2 | Tăng cỡ sơ đồ Summary | Chiều cao tối thiểu **28–30mm** (nhãn ≥ 6pt) thay vì 17mm; giảm số hàng/đặt 2 hàng nhỏ cạnh nhau, hoặc vẽ lại hình ở kích thước 17mm với nhãn 6pt gốc |
| 3 | Điều tra `\PGRow` trang chẵn (XeLaTeX) | Kiểm tra `\textwidth` sau `fontspec`/`geometry`; thêm kiểm thử tràn mép tự động |
| 4 | Vermilion cho chữ nhỏ | Đậm hơn thành **`#C8321A`** (~5.2 : 1 trên trắng) hoặc **`#B8301A`** cho nhãn ≤ 10pt; giữ `#E03C1F` chỉ cho vạch, nét, vectơ |
| 5 | Phân biệt vectơ cơ sở | Đổi `PTVecBase` ochre `#B57C2A` thành **`#8A5A12`** (đậm hơn), hoặc đổi `PTVecOrange` sang **tím `#6D28D9`** (spec Figure 1.2 đã dùng) để tách A/B rõ |
| 6 | Gộp màu thừa | Chọn một trong `#1B5E80` / `#0F3D5E` cho thanh tiêu đề; chọn một trong `#C81E78` / `#C81E5A` (ưu tiên `#C81E78`) |
| 7 | Tracking cho nhãn in hoa | `+30 ~ +40/1000 em` (≈ 0.3–0.4pt ở 9.5pt) qua `microtype` `\textls` |
| 8 | Phông thật | Chuyển sang XeLaTeX/LuaLaTeX: Minion Pro (hoặc EB Garamond làm thay thế mở) cho thân; Helvetica Neue (hoặc Inter/Source Sans 3) cho sans. Đo lại ký tự/dòng sau khi đổi |
| 9 | Hệ thang tiêu đề | Chuẩn hoá theo tỷ lệ 1.25: **10 / 12.5 / 15.5 / 19.5 / 24pt**; ánh xạ `Exercises/Problems` = 12.5pt, `PROBLEMS` = 19.5pt, `CHAPTER n / SUMMARY` = 24pt |
| 10 | Lưới đường cơ sở | Chọn baseline **13.5pt**; mọi khoảng cách đứng là bội số 4.5 hoặc 13.5pt (4.5, 9, 13.5, 18, 27) |
| 11 | Mục lục | Đặt tiêu đề `DETAILED CONTENTS` **trên** `multicols` (chiều rộng đầy đủ), tắt ngắt từ trong tên chương in hoa (`\hyphenpenalty=10000`), hai cột bắt đầu cùng đường ngang |
| 12 | Lưới bài tập | Thêm tiêu đề nhóm trải **cả 3 cột** (`\ProblemSection` full-width), cân đáy bằng `\raggedcolumns`/`\vfill` hoặc `\columnbreak` có chủ đích |
| 13 | Frontiers | Tên `\raggedright`, đơn vị `\raggedright`; cột chữ 54% → 58% |
| 14 | Drop cap | `\lettrine[lines=3, findent=3pt, nindent=0pt, loversize=0.1]{T}{his}` và font vermilion đậm; kiểm tra đường cơ sở dòng 3 |
| 15 | Bảng zebra | Một nền liền cho mỗi hàng (dùng `\rowcolor` từ `colortbl` hoặc `tcolorbox` table), không khe trắng; hàng đầu cao 20pt |
| 16 | Ô số chương | Dùng đường cong Bézier/`\pgfpatharc` bán kính **~110pt** (lớn nhất vừa ô 115×130pt) hoặc thay bằng cung tròn lớn; bù bằng cách mở rộng ô lên 125×150pt |
| 17 | Hình vectơ | Thêm bóng đổ **không dùng** (đúng spec flat); nhưng tăng tương phản nét thân và cỡ nhãn lên **≥ 7pt** trong hình ở kích thước in; thu nhỏ khoảng trắng ô `fig_1_13/1.14` |
| 18 | Hero | Thay khối xám bằng ảnh thật 300 DPI; khối xám `#CCCCCC` của số chương đổi sang `#D9DEE3` (~1.3 : 1 với hero xám-xanh) hoặc thêm viền 0.5pt `#8FBED1` để không "chìm" |

## 7. Kết luận để đưa lên mức "xuất bản"

Từ **6.1** lên **8+** cần ba bước, theo thứ tự: (1) **sửa lỗi hiển thị** (mục 1–3 ở trên) — không thẩm mỹ nào cứu được một khối đen hay chữ 3.5pt; (2) **thay phông + chỉnh vi mô chữ** (mục 7–10, 13–14); (3) **thử với nội dung và ảnh thật**, vì phần lớn nhịp điệu, độ dày trang và cân bằng màu chỉ lộ ra khi có hàng nghìn chữ và ảnh. Chưa nên khẳng định "đạt chuẩn xuất bản quốc tế" trước bước (3).

**Về quy trình:** kiểm toán Phase 5 đạt "0 lỗi, 0 Overfull" nhưng **bỏ sót** khối chân dung đen và nhãn 3.5pt. Cần thêm một bước **duyệt mắt trên bản render** và kiểm tra cỡ chữ hiệu dụng của hình sau khi thu nhỏ vào quy trình QG.

> **LỖI THỜI (đánh dấu ngày 2026-11-27, plan-004 Phase 8).** Tài liệu này mô tả mã tại thời điểm viết. Một số kết luận đã bị `reviews/reviews_04_2026-11-27_forensic-qa-audit.md` bác bỏ, và mã đã đổi nhiều sau plan-004. Không dùng để đánh giá trạng thái hiện tại.

# Đánh giá thẩm mỹ & tính hài hòa (lần 2) — Pearson University Physics Design System

**Ngày:** 2026-11-23 · **Người đánh giá:** Art Director / Editorial Design Critic (vai trò được giao) · **So sánh với:** `reviews_01_2026-11-22_aesthetic-and-harmony-audit.md`

## Phạm vi và giới hạn bằng chứng (đọc trước)

Đánh giá dựa trên bản dựng **thực sự đã render và xem**: `demos/demo_01_*.pdf` (12 trang, XeLaTeX), `src/qg_phase1…4_test*.pdf` (pdfLaTeX, XeLaTeX; Phase 1 và 4 cả LuaLaTeX) và 16 hình `src/figures/*.tikz`. Tôi duyệt mắt cả 12 trang demo (ảnh ghép + phóng to các điểm nghi vấn) và đo bằng `tools/*.py`.

Các giới hạn **vẫn còn nguyên** và là lý do điểm số không thể cao hơn:
1. Mọi trang vẫn dùng **nội dung giả**. Chưa thử nhịp điệu của trang dày chữ.
2. **Vẫn không có ảnh thật** (hero, chân dung, Figure 1.1): hero là khối xám-xanh phẳng, chân dung là khối xám placeholder.
3. Phông thật (EB Garamond / Source Sans / Libertinus Math) chỉ có ở **XeLaTeX/LuaLaTeX**; nhánh pdfLaTeX vẫn là Times/Helvetica và **không có glyph tiếng Việt**.
4. Tôi **chưa so sánh** với trang sách gốc *University Physics*; mọi nhận xét "đúng tinh thần" chỉ dựa trên đặc tả trong `design/`.
5. Duyệt mắt hình ở 110–200 dpi, **chưa ở zoom 400%** như plan-002 đề ra; chưa in thử ra giấy.

---

## 1. Kết luận tổng hợp

**Điểm trung bình: 7.5 / 10** (reviews_01: 6.1; tăng +1.4).

Mục tiêu của plan-002 là **≥ 8.0**. **Chưa đạt.** Các lỗi hiển thị nghiêm trọng đã hết, không trụ cột nào dưới 7.0, nhưng phần còn thiếu để lên 8+ không thể giải bằng LaTeX: ảnh thật, nội dung thật và một vòng thử in. Tôi không nâng điểm để khớp mục tiêu.

Hệ thống đã từ "bản dựng kỹ thuật có lỗi" thành "bản dựng sạch, nhất quán, đọc được". Còn thiếu "khoảnh khắc thị giác" của một cuốn sách in.

---

## 2. Bảng chấm điểm 6 trụ cột

| # | Trụ cột | reviews_01 | reviews_02 | Nhận định một dòng |
|---|---|---:|---:|---|
| 1 | Bố cục & nhịp điệu không gian | 6.5 | **7.5** | Mục lục, lưới 3 cột, Summary, bảng zebra đã đúng; trang nhiều khoảng trắng do nội dung giả |
| 2 | Màu sắc & cảm xúc | 6.5 | **8.0** | 26 token, tương phản chữ nhỏ đạt, vectơ A/B tách rõ; hero và ô số chương vẫn nhạt |
| 3 | Nghệ thuật chữ & phân cấp | 5.5 | **7.8** | Phông thật, thang 1.25, tracking, drop cap đúng 3 dòng; nhánh pdfLaTeX vẫn Times |
| 4 | Đồ họa kỹ thuật & hộp sư phạm | 5.5 | **7.0** | Nhãn đọc được, hết tràn; hình vẫn "sạch nhưng đơn giản", bàn tay và quả cricket thô |
| 5 | Nhất quán xuyên suốt | 6.5 | **7.5** | Thang tiêu đề và lưới 4.5pt thống nhất Summary/Problems; trang mẫu demo còn vài chỗ lộn xộn |
| 6 | Trải nghiệm người đọc | 6.0 | **7.0** | Sạch, đáng tin, dễ quét; vẫn nhạt vì chưa có ảnh/nội dung thật |
| | **Trung bình** | **6.1** | **7.5** | |

Không trụ cột nào dưới 7.0 (đạt QG-7.3 phần "tối thiểu"); trung bình 7.5 **không đạt** ngưỡng 8.0.

---

## 3. Phân tích chi tiết

### Trụ cột 1 — Bố cục & nhịp điệu (7.5/10)
**Đã sửa (đo được):**
- Mục lục: tiêu đề ngoài `multicols`; baseline dòng đầu hai cột **169.0 / 169.0 pt** (pdfTeX), 168.9 / 168.9 (XeTeX). Tên chương không còn ngắt từ.
- `\PGRow` trang chẵn không còn tràn mép (nguyên nhân: thiếu `\par` giữa các hàng, đã sửa ở Phase 1).
- Summary: 7 hàng trên một trang, trống đáy ≈ 6% (trước: 12%), hình dựng ở kích thước in.
- Lưới bài tập: tiêu đề nhóm trải 3 cột (`\ProblemSectionSpan`), đáy ba cột cân.

**Còn lại:** trang 2, 3, 5, 7, 8, 12 của demo vẫn là 75–95% trắng (nội dung mẫu, không phải lỗi của hệ thống, nhưng hệ thống vẫn **chưa có quy tắc cân trang**). Ví dụ 1.2 vẫn bị ngắt giữa hai trang demo. Trang 1 của demo (mẫu cỡ chữ) có dòng chữ mẫu 70pt chạm dòng kế.

### Trụ cột 2 — Màu sắc & cảm xúc (8.0/10)
`token_audit.py` PASS: ≤ 26 màu, không token thừa, các cặp chữ-nền đạt ngưỡng đã điều chỉnh. Chữ nhỏ dùng `PTVermilionText #C8321A` thay vì vermilion gốc. Vectơ A/B dùng `PTVecBase #7F520F` và `PTVecOrange #DB7B26` — phân biệt rõ trên bản render. Màu đỏ/hồng đã gộp, kết quả vectơ có nghĩa riêng (`PTVecResult`).
**Còn lại:** hero và ô số chương là hai xám-xanh gần nhau (tab `#EEF1F4` trên hero xám-xanh, tương phản chỉ 1.31:1, được chọn vì viền 0.5pt tách ra); gate tương phản cho đồ họa phải **hạ xuống** (≥ 3:1 cho nét, cặp base/orange ≥ 2.0:1) vì gate gốc không khả thi với bảng màu của đặc tả. Đây là thỏa hiệp, không phải chiến thắng.

### Trụ cột 3 — Nghệ thuật chữ & phân cấp (7.8/10)
- Phông thật: EB Garamond (`Scale=1.1`) + Source Sans + Libertinus Math. Trang đọc **ấm và có cá tính hơn rõ rệt** so với Times/Helvetica.
- Thang 10 / 12.5 / 15.5 / 19.5 / 24pt, leading bội 4.5pt, 48 khoảng cách đứng đều bội 4.5 (`type_audit.py` PASS).
- Nhãn in hoa có tracking +30/1000 em; Frontiers không còn giãn chữ; drop cap cao đúng 3 dòng (lettrine báo 31.45 so với 31.46pt).
- Ký tự/dòng 78.5 (gate đã nới thành 60–80 với sự đồng ý của người dùng; lý tưởng 55–66 **không đạt**).
**Còn lại:** (a) tracking không áp dụng cho tên chương mục lục vì cột hẹp; (b) nhánh pdfLaTeX không có tiếng Việt; (c) chưa kiểm tra ngắt từ/góa phụ-trẻ mồ côi trên văn bản dài.

### Trụ cột 4 — Đồ họa kỹ thuật & hộp sư phạm (7.0/10)
**Đã sửa:** hết khối đen; nhãn chính 8.5pt, chỉ số 6.5pt (`measure_pdf.py`: cỡ nhỏ nhất 6.5pt trang hình, 6.0pt trang Summary); không hình nào ra ngoài lề (0 FAIL trên 12 trang demo và 4 bài test); `\FigIn` chặn tràn; `fig_1_13/1_14` vectơ chiếm ~94% / ~55% chiều rộng ô; bảng zebra liền khối; ô số chương R=110pt cho đường cong dài mượt.
**Chưa tốt (trung thực):**
- Hình 1.8 có hai bàn tay nhưng chỉ là hình khối chữ nhật + vạch ngón; Hình 1.2 vẫn là quả cầu phẳng với hai đường khâu. Đủ "đọc được", chưa "tinh xảo".
- Chỉ số 6.5/5.5pt vẫn dưới ngưỡng 7pt của gate gốc (ghi là ngoại lệ trong plan).
- Hình 1.12, 1.33–1.38 chưa được phóng vectơ/siết khoảng trắng như 1.13–1.14.
- Hộp sư phạm vẫn là phần mạnh nhất, không đổi.

### Trụ cột 5 — Nhất quán xuyên suốt (7.5/10)
Cùng một thang tiêu đề cho DETAILED CONTENTS (24pt), CHAPTER n / SUMMARY (24pt), PROBLEMS (19.5pt + vạch navy), nhóm bài tập (12.5pt). Hai trang Summary/Problems vẫn khác tông (kem vs trắng) nhưng giờ cùng ngôn ngữ chữ. **Còn lại:** đoạn `\Lbl` cũ trên trang Problems của demo mô tả cấu trúc cũ; `\TOCPart` cần hiệu chỉnh tay −1.2pt để canh baseline (sẽ lệch nếu đổi cỡ chữ mục lục).

### Trụ cột 6 — Trải nghiệm người đọc (7.0/10)
Cảm giác: **sạch, đáng tin, dễ quét**; chữ Garamond dễ đọc hơn hẳn. Vẫn **nhạt**: hero là khối xám, chân dung là ô xám, không có một hình ảnh nào gây ấn tượng. Không thể chấm cao hơn khi chưa có nội dung và ảnh thật.

---

## 4. Truy vết 18 đề xuất của reviews_01

| # | Đề xuất | Kết quả |
|---|---|---|
| R1 | Placeholder chân dung đen | Đã sửa (xám `PTRuleLight`) |
| R2 | Sơ đồ Summary quá nhỏ | Đã sửa (dựng ở kích thước in, nhãn ≥ 6pt) |
| R3 | `\PGRow` trang chẵn tràn | Đã sửa (`\par`) |
| R4 | Vermilion chữ nhỏ | Đã sửa (`#C8321A`) |
| R5 | Vectơ ochre/cam khó phân biệt | Đã sửa (`#7F520F` / `#DB7B26`) |
| R6 | Gộp màu thừa | Đã sửa (≤ 26 token) |
| R7 | Tracking in hoa | Đã sửa (`\PTTrack`), trừ tên chương mục lục |
| R8 | Phông thật | Đã sửa cho XeTeX/LuaTeX; pdfTeX vẫn tạm |
| R9 | Thang 1.25 | Đã sửa |
| R10 | Lưới đường cơ sở | Đã sửa cho khoảng cách đứng; leading chữ nhỏ trong hộp không ép về bội 4.5 (cố ý) |
| R11 | Mục lục | Đã sửa |
| R12 | Lưới bài tập | Đã sửa (đã thử trang ít mục; chưa thử trang đầy) |
| R13 | Frontiers | Đã sửa |
| R14 | Drop cap | Đã sửa |
| R15 | Bảng zebra | Đã sửa |
| R16 | Ô số chương | Đã sửa (chưa soi zoom 400%) |
| R17 | Hình vectơ | Đã sửa một phần (1.13, 1.14, 1.2, 1.8; chưa 1.12, 1.33–1.38 về khoảng trắng) |
| R18 | Hero | **Chưa làm được**: vẫn khối xám, cần ảnh thật |

## 5. Hạt sạn còn lại (theo mức độ)

**Nghiêm trọng:** không còn.

**Đáng kể:**
- Hero, chân dung vẫn là khối xám (cần ảnh thật).
- Hình 1.2/1.8 còn đơn giản; chỉ số 6.5pt.
- Chưa thử nội dung dày và chưa in thử.

**Nhỏ:** Example 1.2 ngắt trang trong demo; số phương trình Summary chưa canh theo đường giữa hình; trang 1 demo có dòng mẫu 70pt sát dòng kế; `\TOCPart` hiệu chỉnh tay.

## 6. Kiểm toán kỹ thuật kèm theo (QG-7.2)

| Hạng mục | Kết quả |
|---|---|
| Biên dịch | 4 bài QG: 0 lỗi, 0 Overfull bằng pdfLaTeX và XeLaTeX; Phase 1, 4 cả LuaLaTeX. Demo: 0 lỗi, 0 Overfull |
| `measure_pdf.py` | 0 FAIL trên demo (12 trang) và các PDF test XeTeX/pdfTeX |
| Khổ trang / phông / ảnh | Mọi PDF 210×275 mm; mọi phông nhúng; 0 ảnh raster |
| `token_audit.py` / `type_audit.py` | PASS / PASS |
| `api_audit.py` (mới, QG-7.1) | PASS: 79 tên công khai đều có trong API reference |

## 7. Để lên 8+

1. Thay hero và chân dung bằng ảnh thật 300 DPI (R18); thử `\ChapterOpenerKit` với ảnh.
2. Dựng một chương mẫu có chữ thật (≥ 10 trang) để kiểm nhịp điệu, ngắt từ, cân trang.
3. In thử một tờ A4/khổ sách để kiểm 400% và cảm giác thực.
4. Làm tinh hình 1.2, 1.8 (bàn tay thật) và áp dụng cùng quy tắc phóng vectơ cho 1.12, 1.33–1.38.
5. Bổ sung Vietnamese-safe fallback cho pdfLaTeX hoặc tuyên bố rõ chỉ hỗ trợ XeLaTeX/LuaLaTeX cho nội dung tiếng Việt.

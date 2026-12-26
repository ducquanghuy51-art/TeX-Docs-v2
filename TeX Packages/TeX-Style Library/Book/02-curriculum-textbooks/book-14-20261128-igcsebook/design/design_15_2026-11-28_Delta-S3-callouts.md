# S3: CALLOUTS (đóng WL-37, đề xuất cho ADR-28; DELTA so với SCL v8)

- **Ngày lập:** 2026-11-28. **Mục đích:** chỉ đo. Không viết mã triển khai, không trích ảnh hay font, không chép đoạn nội dung dài.
- **Nguồn:** PDF cả cuốn trong `raw/` (chỉ đọc). Script, ảnh render và bảng so font nằm ở thư mục tạm.
- **Quy ước:** như CHECKPOINT (bp, gốc trim, y đi xuống, x tính từ L; chẵn L = 59.75, lẻ L = 56.00).

## 0. Mẫu đo và mức phủ

| Nội dung | Số lượng | Cách đo |
|---|---|---|
| Trang nội dung có Callout | **8/8**: folio 77, 78, 79, 112, 143, 228, 229, 235 | Tìm theo font ZemkeHand trên mọi trang |
| Khối lời | **9** (folio 112 có hai) | Gom theo từng ký tự |
| Đường dẫn | **9** | Path đỏ nét 1: một đường cong và một đầu mũi tên |
| Xem bằng mắt | cả 8 trang (ảnh cắt quanh khối lời) | Render |
| Trang hướng dẫn vi | Có hình minh hoạ thu nhỏ (chữ 3.6) | **Không dùng** làm số đo |

---

## A. CHỮ

| Thông số | Đo được | Nhãn |
|---|---|---|
| Font | ZemkeHand ITC Std, **12** | [EXACT] |
| Màu | COL-12 `#E7000E` | [EXACT] |
| **Leading** | **13** (12.99 → 13.04 trong một khối) | [EXACT] |
| Căn | Trái | [EXACT] |
| Cột | **Cột lề, bắt đầu tại L** (L−0.01 → L+0.01) ở 7/8 trang; rộng tối đa **96.0**, bằng bề rộng cột lề | [EXACT] |
| Ngoại lệ | Folio 77: khối đặt **trong cột thân**, tại L+332, rộng 87.4 | [EXACT, 1 mẫu] |
| Số dòng | 1 đến 3; folio 235 dài hơn, có công thức trong lời (phân số, chỉ số trên), khoảng dòng giãn tới 20 | [EXACT] |

## B. VỊ TRÍ DỌC: **không có quy tắc** `[E số đo]`
Chênh lệch giữa baseline dòng đầu của khối lời và baseline chữ thân gần nhất, theo 9 khối:
−0.11 (f112), +0.62 (f143), −2.34 (f112), −7.91 (f77), −8.92 (f228), +10.55 (f235), +12.95 (f229), +49.63 (f79), +65.38 (f78).
- Chỉ **3/9** nằm trong ±2.4. Ở f78 và f79, khối lời đi theo **hình**, không theo dòng chữ.
- Đích của mũi tên có thể là: một từ trong câu (f77), một dòng toán (f112, f143, f228, f235), một điểm trên đồ thị (f229), một hình sơ đồ (f78, f79).
- → Vị trí được **đặt tay theo từng trang** `[ES]` (phù hợp HR-17).

## C. ĐƯỜNG DẪN

### C1. Nét `[E]`
Nét **1**, màu COL-12, đầu nét **tròn**, góc nối nhọn (miter).

### C2. Đầu mũi tên: **hằng số** `[E, 9/9]`
- Hai đoạn thẳng, **không tô**.
- Mỗi cạnh dài **7.92**; góc mở **40°** (±20° quanh trục).
- Trục trùng **tiếp tuyến ở cuối đường cong** (sai lệch 0.0° ở cả 9).

### C3. Đường cong `[E cấu tạo]`
- Một đoạn Bézier bậc ba, **điểm điều khiển thứ nhất trùng điểm đầu** (9/9). Đường cong vì vậy chỉ có một "tay nắm" tự do.
- Tay nắm thứ hai nằm ở **0.35 → 0.66** chiều dài dây cung; **6/9 trong 0.35 → 0.38**.
- Độ phình sang bên: **−0.03 → +0.29** chiều dài dây cung (đường gần thẳng: 4/9, ≤ 0.03).
- Dây cung dài **25.7 → 150.7**. Góc đến của mũi tên: −81.6° → +10.6° (0° là sang phải, âm là hướng lên).

### C4. Hai đầu: **không có quy tắc** `[E số đo]`
- **Đầu mũi tên đến đích:** khoảng hở dọc theo hướng mũi tên **2.6 → 18.5** (8 mẫu đo được; trung vị 6.2; một mẫu không đo được).
- **Đầu đuôi:** bắt đầu gần một đầu dòng của lời; lệch ngang −1.1 → +6.3, lệch dọc −7.8 → +8.1 so với điểm đầu dòng gần nhất.

## D. [NEW] Quan sát ngoài phạm vi
Folio 112 tô **đỏ** một số biến trong công thức của lời giải (phần đang được biến đổi). Đây là nét trình bày của toán, không thuộc Callout. **Chưa đo**, chưa đưa vào phạm vi.

---

## E. FONT THAY THẾ (ADR-28)

**ZemkeHand ITC không có trên máy này** (đã tìm trong thư mục font Windows). Chỉ xét font **đã có sẵn**; không tải thêm.

Đo bằng LuaLaTeX (HarfBuzz) trên **24 dòng** lời của sách. "Hệ số" là tỷ lệ cỡ chữ để bề rộng trung vị khớp mẫu; "lệch" là sai lệch còn lại giữa các dòng sau khi đã áp hệ số.

| Font | Cỡ dùng (bp) | Lệch trung bình / lớn nhất | Cao chữ hoa (mẫu 8.18) | Tiếng Việt | Giấy phép |
|---|---|---|---|---|---|
| **Comic Neue Regular** | 11.7 (×0.975) | **3.5% / 12.2%** | 7.90 | 10/59 | SIL OFL, có trong TeX Live |
| Comic Neue Light | 11.6 (×0.967) | 3.6% / 12.2% | 7.83 | 10/59 | SIL OFL, TeX Live |
| Comic Neue Angular Light | 11.7 (×0.976) | 3.7% / 19.2% | 7.95 | 10/59 | SIL OFL, TeX Live |
| Comic Sans MS | 10.7 (×0.891) | 3.5% / 12.6% | 8.12 | 11/59 | Font Windows |
| Segoe Print | 9.7 (×0.808) | 3.9% / **8.5%** | 7.24 | 11/59 | Font Windows |
| TeX Gyre Chorus | 14.3 (×1.189) | 4.1% / 10.7% | 9.67 | **59/59** | GUST, TeX Live |
| Ink Free | 11.8 (×0.983) | 4.5% / 10.1% | 9.64 | 19/59 | Font Windows |
| MV Boli | 10.3 (×0.856) | 5.6% / 14.7% | 7.61 | 6/59 | Font Windows |

- "Tiếng Việt": số ký tự có trong bộ 59 ký tự thử (chữ thường và một phần chữ hoa có dấu).
- Cao chữ hoa của mẫu đo từ ảnh render, **chỉ 6 ký tự** `[ES]`. Chiều cao chữ thường đo không ổn định nên không dùng.

**Đề xuất:** **Comic Neue Regular 11.7bp, leading 13.** Lý do: bề rộng và chiều cao chữ hoa gần mẫu, dáng chữ viết tay in đứng, giấy phép OFL, đi kèm TeX Live nên máy khác cũng dựng được. **Hạn chế:** thiếu phần lớn chữ có dấu tiếng Việt; nét đều và hình chữ khác mẫu khi nhìn gần.
- Nếu cần lời tiếng Việt: phương án đã đo duy nhất đủ dấu là TeX Gyre Chorus, nhưng đó là kiểu **thư pháp nghiêng**, khác hẳn dáng mẫu.
- Việc chọn **cần bạn duyệt** (ADR-28).

---

## F. SỔ CÁI: THAY ĐỔI

| Thao tác | ID |
|---|---|
| Đóng | **WL-37** |
| Viết lại | CMP-36 |
| Sửa | TYP-CALLOUT (leading 13) |
| Mới | HR-27 (mỗi khối lời có đúng một đường dẫn, 9/9) |
| Không đổi | COL-12; WL-01 (giấy phép font gốc, gồm ZemkeHand) |

---

## G. ĐỀ XUẤT CHO M4-C (blueprint và mã **chưa sửa**)

| # | Nội dung | Đề xuất |
|---|---|---|
| T1 | Quy tắc vị trí | Blueprint ghi "lấy từ S3", nhưng **sách không có quy tắc**. Đề xuất mặc định **do mình chọn**: dòng đầu cùng baseline với dòng chứa neo (khớp 3/9); khoá `shift` để chỉnh dọc |
| T2 | API | `\calloutanchor{tên}` đặt tại đích; `\callout[to=tên]{lời}` đặt lời ở cột lề, bắt đầu tại L, rộng 96 |
| T3 | Đường dẫn | Bézier có điểm điều khiển thứ nhất trùng điểm đầu; tay nắm mặc định tại **0.38** dây cung; khoá `bend` (độ phình, mặc định 0); đầu mũi tên 7.92 / 40° theo tiếp tuyến |
| T4 | Hai đầu | Mặc định **do mình chọn**: đuôi ở bên phải dòng cuối của lời, cách 2; mũi tên dừng cách neo **6** (trung vị đo 6.2). Có khoá ghi đè cả hai điểm |
| T5 | Biến thể trong cột thân | Khoá `at={x,y}` (1 mẫu, folio 77) |
| T6 | Lỗi | Neo ở trang khác: cảnh báo, không vẽ đường. Hai khối lời chồng nhau: cảnh báo |
| T7 | Token | `TYP-CALLOUT` leading **13** (token hiện ghi 12) |
| T8 | Font (ADR-28) | Theo mục E, sau khi bạn duyệt |

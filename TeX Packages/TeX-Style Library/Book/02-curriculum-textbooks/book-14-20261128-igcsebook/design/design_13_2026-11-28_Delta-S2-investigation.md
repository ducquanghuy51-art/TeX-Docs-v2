# S2: KHUÔN INVESTIGATION (đóng WL-36, DELTA so với SCL v7)

- **Ngày lập:** 2026-11-28. **Mục đích:** chỉ đo. Không viết mã triển khai, không trích ảnh hay font, không chép đoạn nội dung dài.
- **Nguồn:** PDF cả cuốn trong `raw/` (chỉ đọc). Ảnh render và script đo nằm ở thư mục tạm.
- **Quy ước:** như CHECKPOINT (bp, gốc trim, y đi xuống, x tính từ L; chẵn L = 59.75, lẻ L = 56.00).

## 0. Mẫu đo và mức phủ

| Nội dung | Số lượng | Cách đo |
|---|---|---|
| Phần investigation | 9/9 | Tìm theo tiêu đề cỡ 27 |
| Trang | 26: folio 96–99, 245–246, 277–279, 341–343, 386–388, 436–437, 471–473, 498–500, 541–543 | Chữ, vector, ảnh |
| Trang mở | 9/9 (4 chẵn: 96, 386, 436, 498; 5 lẻ: 245, 277, 341, 471, 541) | Tự động |
| Xem bằng mắt | **cả 26 trang** (ảnh ghép) | Render |
| Đối chiếu thêm | 37 trang mở chương thường (dòng đầu dưới khối số) | Tự động |

**Giới hạn:** "chữ TOPIC" là path, nên font gốc không đọc được. Khoảng cách quanh tiêu đề bước chỉ có 6 mẫu, đều ở một phần.

---

## A. TRANG MỞ

### A1. Dùng nguyên khuôn mở chương `[E]`

| Yếu tố | Đo được | So với khuôn chương |
|---|---|---|
| Khối số | Chẵn (−8.50 … 138.00), lẻ (0 … 134.40); vát như CMP-16 | **Trùng** ở 9/9 |
| Số | Số Topic; tâm L+33.99 (6/9), L+33.48 → 33.49 (folio 341, 386) hoặc L+31.74 (folio 245); baseline 85.88 (8/9) | Trùng |
| Tiêu đề | `Mathematical investigations and ICT`, DIN Light 27, x = L+101.5 → 102.01 (8/9; folio 245: L+98.25) | Trùng |
| Xuống dòng | Sau "Mathematical" (8/9); folio 541 xuống sau "investigations" | Mặc định: sau "Mathematical" |
| Baseline 2 dòng | 56.88 / 85.88 (341, 386, 436); 57.88 / 86.88 (277, 471, 498); 58.88 / 87.87 (96, 245); 56.58 / 85.58 (541) | Lệch tay, **chuẩn hoá 56.88 / 85.88** (CF-34) |
| Đường lề | Không | |
| Mục đầu | baseline **140.925** ở 8/9 | Trùng GEO-07 |

Trang mở nằm ở cả hai parity: chẵn 96, 386, 436, 498; lẻ 245, 277, 341, 471, 541.

### A2. [RESOLVED] Chữ "TOPIC" dọc `[E hình học]`
- Một path trắng, đọc từ dưới lên.
- **Cùng vị trí so với L ở cả hai parity:** x **L−6.89 → L+5.42**, y **42.94 → 86.47** (rộng 12.31, cao 43.53). Vị trí x đúng ở 6/9; y đúng ở 8/9.
- Lệch: folio 341, 386 dịch −0.5; folio 245 dịch −5.55 (cùng số và tiêu đề của trang đó); folio 541 dịch y −2.30 (cùng số và tiêu đề). → lệch tay, chuẩn hoá.
- Quan hệ với số: chiều cao chữ "TOPIC" nằm đúng chiều cao chữ số (đỉnh 42.94, số baseline 85.88); mép phải cách mép trái số một chữ số 12.28.
- **Font gốc: không đọc được** (path). Giữ ADR-27: dàn bằng DIN đậm, xoay 90°, co vừa khung đo `[H về hình chữ]`.

---

## B. TRANG TRONG

### B1. Đường lề `[E]`
**Không trang nào trong 26 trang có đường lề.** Trước đây chỉ ghi "trang mở investigation không có". Quy tắc đúng: **cả phần** không có.

### B2. Head `[E]`

| Parity | Nội dung |
|---|---|
| Chẵn | Số Topic tại L+1, `MATHEMATICAL INVESTIGATIONS AND ICT` (8/8 trang chẵn trong phần) |
| Lẻ | Mục DIN 16 cuối cùng bắt đầu trên trang (8/8 trang lẻ có mục) |
| Lẻ, chưa có mục nào (folio 97) | **`Mathematical investigations and ICT`** `[E, 1 mẫu]` |

- Tiêu đề bước **không** vào head: folio 97 chỉ có tiêu đề bước nhưng head hiện tên phần.
- Hệ quả: tại trang mở, mark mục phải được đặt thành **tên phần**. (Khuôn chương ở M3-B đặt mark rỗng; với chương thường vẫn chưa có mẫu.)

### B3. Tiêu đề mục
- DIN Regular 16, màu COL-01, x = L+108: như CMP-18.
- Sau tiêu đề: **16** ở cả 30 mẫu `[E]`.
- Trước tiêu đề: sau khối mở 54.05 → 55.35 (RHY-05: 55.05). Giữa trang: 20 (2), 22 (4), 26 (4), 26.5 (2), 28 (1), 29.34 → 29.84 (2), 41.01 (1, sau hình). Không có giá trị duy nhất → **giữ 26** (RHY-05) `[ES]`.
- Đầu trang: baseline 87.01 (7 trang) `[E]`.

### B4. [NEW] Câu hỏi trong investigation: **khác Exercise** `[E]`

| Thông số | Đo được | So với Exercise |
|---|---|---|
| Số câu | **DIN Bold 11**, màu Tn, x = **L+108** (127/151) | Exercise: DIN Bold 9.5 |
| Nội dung | **TYP-BODY 10/12** (Times Ten), x = **L+120** (121 mẫu) | Exercise: 9.5/11 |
| Chữ ý | DIN Bold 11, màu Tn, x = L+120; nội dung ý x ≈ L+133 `[ES, 6 mẫu]` | |
| Khoảng giữa hai câu | **12** (sát) hoặc **18** (thoáng), tính từ dòng cuối câu trước | |

- Kiểu theo phần: **thoáng 18** ở các phần của Topic 3 (folio 278–279), 4 và 5; **sát 12** ở các phần còn lại. Lẻ loi: folio 498, 543 có một chỗ 18 trong danh sách sát.
- **Đề xuất:** môi trường câu hỏi có khoá `spaced`, mặc định sát 12.
- Nhãn "câu hỏi" được nhận bằng phông và vị trí số; chưa xét ngữ nghĩa.

### B5. [REFINED] Tiêu đề bước: **chỉ có ở phần Topic 1** `[E, 6 mẫu]`
- 6 tiêu đề trên folio 96–98: `1/2.`, `3.`, `4/5.`, `6.`, `7.`, `8.`. Tám phần còn lại **không có**.
- DIN Regular 16, x = L+108; **phần số màu Tn, phần chữ màu COL-01**. Số là chuỗi tự do.
- Trước: 26.0 (1), 29.01 (2), 29.5 (1); một ở sau hình (142.3), một ở đầu trang (baseline 87.30). → **26** `[ES]`.
- Sau: **14** (4/6; khác tiêu đề mục là 16). Hai ngoại lệ: 12.95, và 17.94 trước bảng.
- Hai dòng: bước **18**.
- Khoảng trắng sau số: không nhất quán ("6.Express"). → chuẩn hoá một khoảng trắng.

### B6. Thành phần dùng lại `[E]`
- Worked example (folio 96, 98): thanh đầu nét 20, L+108 → L+423; thanh cuối nét 4, L+108 → L+420. **Trùng STR-08, STR-09.**
- Bảng viền chấm (folio 97, 246, 499), phân số nhỏ, bullet, folio: như thân chương (xem mắt).
- Đầu trang trong: baseline đầu 87.01 (mục), 81.15 (chữ thân), 83.14 (dòng bắt đầu bằng số câu, 4 trang).

---

## C. [CONFLICT] CF-35: màu số câu sai ở Topic 7
Folio 471–473 (Topic 7, màu `#B4007E`) in số câu màu **`#A6C700`** (màu Topic 1); khối số và head của chính các trang đó vẫn đúng màu Topic 7. → lỗi nguồn `[ES]`. Theo GR-12: **dùng màu Tn**.

## D. [CONFLICT] CF-36: chữ ngay sau khối mở không nằm ở 140.93

Đối chiếu toàn bộ trang mở chương thường:

| Dòng đầu dưới khối | Số chương | Baseline |
|---|---|---|
| Tiêu đề mục 16 | 25 | **140.93** (14 và một ở 140.91); còn lại phân tán, ví dụ 149.08, 145.07, 148.94 |
| Chữ thân 10 | **12** | 133.16; 134.55; 134.74; **135.06 (4)**; **139.21 (4)**; 143.08. **Không chương nào ở 140.93** |

- Phần investigation Topic 1 (folio 96) cũng mở bằng chữ ở **135.06**.
- GEO-07 (140.93) chỉ đúng khi dòng đầu là **tiêu đề mục**.
- **Đề xuất:** chữ ngay sau khối mở đặt ở **135.06** `[ES]` (nhóm đông nhất khi tính cả folio 96).
- **Hệ quả:** M3-B đang đặt chữ ở 140.93. Đó là giả định khi dựng (đã ghi là chưa có số đo), nay **bị bác bỏ**.

---

## E. SỔ CÁI: THAY ĐỔI

| Thao tác | ID |
|---|---|
| Đóng | **WL-36** |
| Viết lại | CMP-37 |
| Sửa | CMP-19 (phạm vi không có đường lề), GEO-07 |
| Mới | TYP-INV-NUM, RHY-10, CF-35, CF-36, ER-15, ER-16 |
| Không đổi | CMP-16, CMP-17, CMP-18, CMP-23, STR-08, STR-09 |

---

## F. CHỖ KHÁC KẾ HOẠCH HIỆN TẠI (blueprint v2 và mã M3-B, **chưa sửa**)

| # | Nơi | Đang có | Đề xuất |
|---|---|---|---|
| R1 | Blueprint M3-C | `\investigationstep` coi như thành phần chung của phần | Giữ lệnh, ghi rõ chỉ Topic 1 dùng: số là chuỗi tự do, tô màu Tn; trước 26, sau 14, dòng 2 bước 18; không vào head và mục lục |
| R2 | Blueprint M3-C | Không nêu kiểu câu hỏi | Thêm môi trường câu hỏi investigation (B4), khoá `spaced`. **Không dùng** kiểu Exercise của M4 |
| R3 | ADR-22, M2-B | "Trang mở investigation không có đường lề" | **Cả phần** investigation tắt đường lề, kể cả trang trong |
| R4 | ADR-18, M3-C | Mark mục để trống khi mở chương | Với investigation: mark mục = tên phần |
| R5 | `igm-chapter.sty` (M3-B), GEO-07 | Chữ ngay sau khối chương ở 140.93 | Đổi thành **135.06** (CF-36); cập nhật `expected/m3.json` |
| R6 | ADR-27 | Chữ TOPIC trang lẻ chưa đo | Cùng vị trí so với L trên cả hai parity (A2) |

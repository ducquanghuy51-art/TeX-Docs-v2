# S1: ĐIỂM NGẮT ĐƯỜNG LỀ (đóng WL-38, DELTA so với SCL v6)

- **Ngày lập:** 2026-11-28. **Mục đích:** chỉ đo. Không viết mã triển khai, không trích ảnh hay font, không chép nội dung sách.
- **Nguồn:** PDF cả cuốn trong `raw/` (chỉ đọc). Ảnh render và script đo nằm ở thư mục tạm.
- **Quy ước:** như CHECKPOINT (bp, gốc trim, y đi xuống). "Tâm đầu / tâm cuối" = tâm chấm đầu / cuối của một đoạn. Đường lề là nét 4bp, nên mép chấm cách tâm 2.

## 0. Mẫu đo và mức phủ

| Nội dung | Số lượng | Cách đo |
|---|---|---|
| Trang có đường lề | 495 (đều có dấu cắt) | Tự động, mọi trang của PDF; lọc nét dọc 4bp, hai màu COL-07 / COL-18 |
| Đoạn | 564 (303 xanh, 261 tím) | Tâm đầu/cuối lấy từ path chấm đầu mút |
| Điểm ngắt trong trang | 69 = 64 đổi màu + 3 cùng màu + 2 ở bố cục hai cột | Tự động |
| Trang có cả hai màu | 60 | Tự động |
| Xem bằng mắt | 12 trang: 12, 23, 42, 93, 144, 164, 215, 276, 329, 468, 497, 508 | Render |

**Đối chiếu với M0** (562 đoạn, 302 xanh, 260 tím, 59 trang hai màu): chênh 2 đoạn là do folio 497 có đoạn ở x = 266, M0 không tính vì chỉ quét hai cột lề. Bỏ hai đoạn đó thì khớp.

**Giới hạn:** việc gán "khối trước / khối sau" dựa trên baseline chữ, đối tượng vector, ảnh và đường clip của hộp. Phân loại tự động; chỉ 12 trang được xem mắt. Chiều cao chữ hoa không đo trực tiếp từ glyph của font nguồn: nó được **suy ra** từ khoảng cách đo được.

---

## A. QUY TẮC ĐIỂM NGẮT

### A1. Đáy đoạn trước: bám đáy khối nội dung `[E ở nhóm chính]`

**Tâm cuối = đáy mực của khối trước − 2** (mép dưới chấm cuối trùng đáy mực).

| Khối trước | Đáy mực | Bằng chứng |
|---|---|---|
| Dòng chữ | **baseline** dòng cuối (không tính nét xuống) | Đổi màu: 31/64 trong ±0.7 của −2; trung vị nhóm chính −2.01 |
| Hộp Student assessment | đáy ngoài khung | Folio 12: khung 561.5 (CMP-24), tâm cuối 559.51 |
| Thanh cuối Worked example, hình, bảng | đáy ngoài | Xem mắt: folio 144, 329 |

- Đổi màu: **49/64** đáy nằm trong ±1.5bp của quy tắc.
- Đoạn cuối chương (ngắn hơn đáy trang): **29/39** trong ±1.5bp. Quy tắc này thay mô tả "dừng ở đáy nội dung" bằng một công thức.
- **15 trường hợp đổi màu lệch hơn** (folio 70, 88, 93, 145, 198, 215, 276, 295, 329, 336, 416, 444, 448, 508, 530). Phần đã xem mắt: khối trước kết thúc bằng hình, hoặc hai khối sát nhau nên điểm ngắt được đặt tay vào giữa khoảng trắng `[ES]`. Các trang chưa xem mắt: nguyên nhân `[H]`.

### A2. Đỉnh đoạn sau: bám đỉnh khối nội dung

**Tâm đầu = đỉnh mực của khối sau + 2** (mép trên chấm đầu trùng đỉnh mực).

| Khối sau | Đo được: baseline dòng đầu − tâm đầu | Số mẫu trong ±1 của trung vị | Trạng thái |
|---|---|---|---|
| Hộp Student assessment | **16.64** (tức đỉnh khung + 2, vì baseline tiêu đề = đỉnh + 18.64 theo CMP-24) | 19/21 | E |
| Tiêu đề mục DIN 16 | **9.57** (tức chữ hoa cao ≈ 11.5) | 13/18; lệch: 8.27 → 11.93 | ES |
| Câu hỏi hoặc đoạn văn 9–10bp | **4.42** (tức chữ hoa cao ≈ 6.5) | 11/22; lệch: −0.15 → 11.77 | ES |
| Thanh đầu Worked example, hộp Exercise | đỉnh thanh + 2.0 → 2.5 | 2 mẫu (folio 91, 527) | ES |

Với chữ, tỷ lệ khớp thấp hơn hộp. Nhiều ca lệch có phân số hoặc công thức ở dòng đầu, khi đó baseline không đại diện cho đỉnh mực `[H]`.

### A3. [CONFLICT] Không có "khe mặc định"

- Khe nhìn thấy (tâm đầu − tâm cuối − 4) ở 64 chỗ đổi màu: **2.67 → 35.5**, trung vị **15.0**.
- Khe là **hệ quả** của khoảng cách giữa hai khối, không phải hằng số.
- **Bác bỏ** giá trị "khe 18 (ES)" ở CMP-19 và ADR-22 (ghi **ER-14**). M0 chỉ đo 5 trang nên thấy dải hẹp 15.8 → 21.5.

### A4. Đổi màu ngay bên trong hộp `[E]`

- **12/64** chỗ đổi màu nằm **trong** một hộp Student assessment, giữa hai câu hỏi: folio 42, 60, 93, 145, 215, 276, 414, 416, 485, 486, 509, 531.
- Hệ quả: đơn vị phân loại nhỏ nhất là **từng câu**, kể cả trong hộp ngắt trang được. Cơ chế của M2-B phải hoạt động với môi trường `extended` đặt giữa các câu bên trong hộp.

### A5. Ngắt giữa hai đoạn cùng màu

3 chỗ: folio 468 (2 chỗ, khe ≈ 2.7 → 3), folio 145 (1 chỗ). Không thấy quy tắc. **Xử lý:** giữ quyết định gộp hai đoạn kề cùng màu.

---

## B. ĐỈNH VÀ ĐÁY TRANG

### B1. Đỉnh 76.0 / 78.5 / 80.0 `[E]`

- Đoạn đầu trang: 76.0 ở 321/495 trang; ngoài ra 78.5 (khoảng 63–70 trang tuỳ dung sai), 80.0 (20), nhóm trang mở chương 129 → 138.
- **Baseline đầu tiên giống hệt nhau** ở ba nhóm 76.0 / 78.5 / 80.0:

| Dòng đầu | Baseline (nhóm 76.0) | Nhóm 78.5 | Nhóm 80.0 |
|---|---|---|---|
| DIN Bold 10 | 81.90 (85 trang) | 81.90 (17) | không có |
| DIN Italic 12 | 81.87 (68) | 81.85 (12) | 81.88 (8) |
| DIN Regular 16 | 87.01 (36) | 87.01 (10) | 87.01 (2) |
| Times Ten 10 | 81.15 (26) | 81.15 (6) | 81.15 (3) |
| DIN Bold 14 (assessment) | 92.64 (16) | 92.64 (5) | 92.64 (2) |

- Kết luận: đỉnh 78.5 / 80.0 **không do nội dung** mà do khung lề đặt khác nhau `[ES]`. **Chuẩn hoá về 76.0** (đúng QĐ hiện hành). Không đổi quyết định.
- Bảng này cũng xác nhận thêm baseline đầu 81.15 và 87.01 mà M2-A đang dùng.

### B2. Đáy
643.0 ở 361 trang, 643.3 ở 58 trang. Giữ 643.0.

---

## C. TOẠ ĐỘ NGANG

| Parity | Giá trị chính | Giá trị khác (số đoạn) |
|---|---|---|
| Chẵn (281) | **53.75**: 198 | 54.15: 15; 52.95: 15; 49.97: 14; 53.73: 13; 51.75: 12 |
| Lẻ (283, gồm folio 497) | **483.75**: 130 | 483.2: 31; 482.00: 17; 482.85: 15; 484.70: 14; 482.95: 13; 482.72: 12 |

- Chỉ **3/495** trang có các đoạn khác x nhau: folio 81 (481.75 và 483.75), 106 (chênh 0.4), 497 (hai cột). Vậy x không phụ thuộc loại nội dung.
- Giá trị lệch đi theo **dải trang liên tiếp** (ví dụ chẵn 394–416 ở 49.97; lẻ 395–417 ở 484.70), nên nhiều khả năng do thiết lập khung của từng file dàn trang `[H]`.
- **Không có quy tắc nội dung** → theo GR-12 dùng một giá trị mỗi parity. QĐ CF-18 (53.75 / 482.00) giữ nguyên; **CF-32 vẫn đúng**: trong mẫu, trang lẻ dùng chủ yếu 483.75.

---

## D. KIỂM CHÉO KHÁC

- **GR-10** (bước chấm, w = 4): **563/564** đoạn khớp `N = round(S/8)`, sai lệch ≤ 0.02. Một đoạn không khớp (folio 73).

## E. [NEW] Bố cục hai cột (folio 497) `[E, 1 mẫu]`

Một trang Student assessment dàn hai cột, mỗi cột có đường lề riêng: x = 266 (giữa trang) và x = 483. Chỉ thấy 1 trang. **Ngoài phạm vi** (theo 5A: không dựng khuôn mới khi chưa duyệt).

---

## F. SỔ CÁI: THAY ĐỔI

| Thao tác | ID |
|---|---|
| Đóng | **WL-38** |
| Sửa | CMP-19 (quy tắc điểm ngắt; số liệu) |
| Mới | ER-14, HR-26 |
| Không đổi | CF-18, CF-32, STR-05, GR-10 |

---

## G. CHỖ BÁC BỎ KẾ HOẠCH HIỆN TẠI (blueprint v2, **chưa sửa**)

| # | Nơi | Kế hoạch đang ghi | Đề xuất |
|---|---|---|---|
| Q1 | ADR-22, prompt M2-B | "Khe và điểm ngắt theo token lấy từ S1", khe mặc định 18 | **Bỏ token khe.** Tính hai đầu từ nội dung: cuối = đáy mực khối trước − 2; đầu = đỉnh mực khối sau + 2. Token chỉ còn độ lùi 2 và chiều cao chữ hoa theo vai trò |
| Q2 | ADR-22 | Gom các **dòng** liên tiếp cùng giá trị | Gom cả **khối hộp**: dùng đáy ngoài của hộp, thanh, hình; với dòng chữ dùng baseline, không dùng chiều sâu của hộp dòng |
| Q3 | ADR-22, M2-B bước thử | Thử `tcolorbox breakable`, `tasks`, bảng | Thêm ca bắt buộc: **đổi coverage giữa hai câu bên trong hộp assessment** |
| Q4 | Bảng nghiệm thu (đường lề) | "Điểm ngắt trong dung sai chốt ở S1" | Dung sai đề xuất: hộp ±1bp; chữ ±1.5bp **so với quy tắc A1–A2** trên trang test tự dựng. So với mẫu: chỉ yêu cầu đúng màu và số đoạn, vì mẫu có điểm ngắt đặt tay (15/64 đáy lệch hơn 1.5bp) |

**Chiều cao chữ hoa theo vai trò** `[H]`: dự kiến đọc từ font đang nạp, để profile thay thế vẫn đặt chấm sát mực. Chưa thử; kiểm ở bước thử của M2-B. Mốc đối chiếu từ mẫu: ≈ 11.5 (DIN 16), ≈ 6.5 (chữ 9.5).

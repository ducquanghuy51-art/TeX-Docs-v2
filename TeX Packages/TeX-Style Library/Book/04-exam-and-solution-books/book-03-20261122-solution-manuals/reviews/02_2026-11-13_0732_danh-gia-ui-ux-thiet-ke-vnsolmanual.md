# UI/UX Design Audit — `vnsolmanual` (v1.2)

| Mục | Giá trị |
|---|---|
| Ngày | 2026-11-13 |
| Đối tượng | Giao diện **trang in/PDF** do `vnsolmanual.sty` dựng ra, đánh giá trên bản dựng của `demo_vnsolmanual.tex` (theme `aops`, style `full`, 21 trang) và các trang `compact`, `monochrome` |
| Bằng chứng | Ảnh render các trang 1, 2, 5, 7, 13 của demo (70 dpi), mã nguồn `vnsolmanual.sty`, và thống kê token đếm trực tiếp từ mã (mục 5) |
| Vai trò người đánh giá | Principal UI/UX Designer / Art Director |

> **Về phạm vi (đọc trước).** Dự án này **không có giao diện màn hình tương tác**: sản phẩm là một gói LaTeX tạo ra PDF. "UI" ở đây là
> thiết kế trang (typography, màu, khoảng trắng, khối nội dung, liên kết bấm được trong PDF). Mục 4 (micro-interaction) vì vậy được diễn giải
> lại thành *trạng thái liên kết của PDF và hành vi khi in*; các khái niệm hover/focus/transition được nêu là **không áp dụng** thay vì bịa ra.
> Các khuyến nghị dùng giá trị LaTeX/TikZ cụ thể (pt, `RGB`, key của `tcolorbox`), không phải CSS/Tailwind.
>
> Giọng văn ở mục 3 cố ý gay gắt theo yêu cầu. Đây là phê bình **thiết kế**, nền tảng kỹ thuật của gói (xem `reviews/01_...`) đã tốt hơn nhiều so với
> độ "chín" của lớp thị giác.

---

## 1. Blink Test — ấn tượng đầu tiên (3 giây nhìn trang 1)

**Cảm xúc tức thì:** *tự tin, nghiêm túc, hơi "ồn ào"*. Banner navy gradient + tab lề hổ phách + mã QR + ma trận đáp án màu cho cảm giác của một
**sản phẩm giáo dục trả phí** (kiểu luyện thi cao cấp), không phải đề photo. Đó là điểm cộng lớn so với sách lời giải LaTeX thông thường (chữ đen
trên nền trắng).

**Premium hay weekend prototype?** Ở **cấp bố cục** thì premium: lưới nhất quán, phân tầng rõ (banner → ma trận → phân tích → lời giải). Ở **cấp chi tiết**
thì đang ở mức *"đẹp có chủ đích nhưng chưa được mài"*, vì ba lý do cụ thể:

1. **Quá nhiều ngôn ngữ trang trí cùng lúc** trên một trang: gradient, viền dashed, thanh tiêu đề đặc, chip bo tròn, ngôi sao, huy hiệu điểm, vòng tròn chữ cái,
   bóng đèn, tia chớp. Mỗi khối có "tính cách" riêng, chúng không cùng một bộ token (xem mục 5).
2. **Màu semantics bị nén vào 4 màu** nên phải gánh quá nhiều nghĩa (đỏ vừa là "điểm cộng" vừa là "điểm trừ" vừa là "sai"; nâu cam vừa là "mẹo" vừa là nền chữ trắng, vừa là điểm nhấn).
3. **Chữ rất nhỏ ở khắp nơi** (10 cỡ literal từ 5,5 pt đến 28 pt, 7 pt xuất hiện 11 lần): cho cảm giác "tờ rơi dày đặc" thay vì "ấn phẩm thoáng".

**Điểm tổng quan:** **7,0 / 10** (Ý tưởng 9 · Thực thi chi tiết 6 · Tính nhất quán token 5 · Khả năng tiếp cận 6).

---

## 2. Phân tích thẩm mỹ và phân cấp thị giác

### 2.1. Typography

| Hạng mục | Hiện trạng | Đánh giá |
|---|---|---|
| Cặp phông | Serif Times (TeX Gyre Termes) cho nội dung toán; Sans Helvetica-clone (Nimbus Sans, scaled 0,92) đậm cho nhãn; Mono Courier-clone đậm cho số | **Hợp lý về vai trò** (nội dung / nhãn / số liệu). Nhưng Nimbus Sans scaled 0,92 + Termes cho x-height không ăn khớp: nhãn sans trông *nhỏ hơn* chữ serif cùng pt |
| Thang cỡ chữ | Literal: 5.5, 6.5, 6.8, 7, 7.5, 8 (`\scriptsize`), 8.5, 10.95, 19, 22, 28 pt. Không theo tỉ lệ | **Không có type scale.** `6.5` và `6.8` chỉ khác 0,3 pt (khác biệt không nhìn thấy nhưng vẫn là hai token) |
| Nhãn nhỏ viết hoa | `ĐỀ BÀI`, `ĐỊNH HƯỚNG TƯ DUY`, `BƯỚC n`... ở 7 đến 7,5 pt, sans đậm, không giãn chữ | Chữ Việt viết hoa có dấu chồng (Ị, Ư, Ợ, Ễ) ở 7,5 pt dễ dính dấu. Nên tăng letter-spacing nhẹ (≈ +0,04 em) hoặc nâng lên 8 pt |
| Line height | Lời giải: `\parskip=3pt`, bước giải có khoảng đệm 9 đến 10 pt; nội dung toán dùng baseline mặc định 13,6 pt (cỡ 10,95) | Mật độ ổn; **khoảng giữa các `\smstep` lớn hơn khoảng giữa dòng trong một step ~2,5 lần** nhưng không tạo nhịp rõ vì hộp `smBg` gần như cùng màu nền trang |
| Kerning / số | Dùng số Times (`lining`), tiếng Việt qua T5 | Tốt; không phát hiện lỗi dấu |

**Vấn đề lớn nhất:** thiếu bậc "H2/H3" thật. Hiện chỉ có: banner (22/19 pt) → huy hiệu `CÂU nn` (đoạn sans 11 pt trên nền navy) → mọi thứ còn lại ≈ 7 đến 11 pt.
Khoảng nhảy từ tiêu đề câu (≈ 11 pt đảo ngược màu) xuống tiêu đề bước (≈ 9 pt navy) rất nhỏ, nên **phân cấp dựa vào màu nền, không dựa vào cỡ chữ**.
Khi in đen trắng (theme `monochrome`) phân cấp yếu đi rõ rệt.

### 2.2. Bảng màu và tương phản

Bốn màu ngữ nghĩa (`smPrimary` navy · `smAnswer` emerald · `smScore` crimson · `smHack` hổ phách) cộng 3 màu giai đoạn (`smPhA/B/C`) và các nền tint:
**bảng màu gọn và có logic**, accent phân biệt tốt giữa xanh/đỏ/cam.

Tương phản đo bằng công thức WCAG (độ chói tương đối), chữ nhỏ cần ≥ 4,5:1:

| Cặp (chữ trên nền) | Tỉ lệ | Kết luận |
|---|---|---|
| Navy `smPrimary` trên trắng | ≈ 12:1 | Rất tốt |
| Trắng trên `smScore` (195,35,50) | ≈ 5,8:1 | Đạt |
| Trắng trên `smAnswer` (0,135,90) | ≈ 4,6:1 | Sát ngưỡng |
| Trắng trên `smHackText` (170,92,0) *(sửa ở v1.2)* | ≈ 4,95:1 | Đạt (trước đó `smHack` chỉ ≈ 3,1:1) |
| **`smAnswer` trên nền `smAnswer!7`** (nhãn `ĐÁP ÁN C`, 8 pt đậm) | **≈ 4,15:1** | **Trượt** |
| `smHackText` trên `smTipBg` (255,243,214) | ≈ 4,5:1 | Sát ngưỡng; mép |
| **`smPrimary!65`** (nhãn `ĐỀ BÀI` 7 pt, `ĐỊNH HƯỚNG TƯ DUY`...) trên trắng | **≈ 4,4:1** | **Trượt nhẹ**, và là chữ cỡ nhỏ nhất |
| `smScore` trên `smScore!8` | ≈ 5,3:1 | Đạt |

**Dark/Light mode:** không áp dụng cho PDF in. Gói có thay thế tốt hơn nhiều sản phẩm cùng loại: theme `monochrome` (thang xám + ký hiệu ✓/✗, nét đứt, dấu +/−).
Điểm yếu: ngữ nghĩa của màu bị **dịch nghĩa** giữa các theme (`zkai` biến "đúng" thành vàng gold, gần với `smHack`; người xem mất liên hệ "xanh = đúng").

**Dùng màu cho cùng một nghĩa mâu thuẫn:** điểm *cộng* (`+0.25 đ`) và điểm *trừ* (`−0.25 đ`) đều dùng crimson (cộng: viền đỏ nền hồng; trừ: nền đỏ đặc). Người đọc
quen với "đỏ = sai/lỗi" sẽ đọc điểm cộng như cảnh báo. Xem 3.2.

### 2.3. Khoảng trắng và bố cục

- **Lề trang** 1,8/2,0 cm, đầu trang/chân trang tách biệt: ổn. Cột nội dung 17,4 cm rộng; dòng dài ≈ 95 đến 105 ký tự ở 10,95 pt, **vượt vùng đọc thoải mái (45 đến 75)**, nhưng với lời giải toán nhiều biểu thức thì chấp nhận được.
- **Hệ thống đệm không theo lưới**: đếm từ mã, giá trị `left=`/`right=` (đệm trong hộp) gồm 10, 11, 8, 9, 12, 4, 5, 34, 6, 18, 14, 42, 15 pt; `\vspace/\vskip` gồm 3, 4, 5, 2, 1, 7, 8, 6, 9 pt; các `before skip/after skip` gồm 3, 3,5, 4, 5, 6, 7, 8, 9, 10, 12, 13. **Không có bội số chung** (4 pt hay 8 pt), nên các hộp cạnh nhau lệch nhịp vài pt, mắt không đọc được "nhịp điệu".
- **Khoảng trắng không phân nhóm**: gap giữa hai `\smstep` (≈ 0) và giữa step với hộp đáp án (≈ 10 pt) quá gần nhau; `smstep` có nền `smBg` (248,250,252) mà trang là trắng nên *ranh giới nhóm gần như vô hình*; nền này nhạt đến mức không in rõ ở máy in văn phòng.
- **Trang 7 (ảnh):** huy hiệu `TỔNG ĐIỂM 2.0 đ` thò ra phải **một mình** giữa hai khối, không thuộc nhóm nào (sát đáy barem nhưng không nằm trong nó).
- **Trang 13:** hình trong `\smimmini` chỉ chiếm 40% chiều ngang nhưng các chú thích `\smnote` đè lên chính đường cong và trục (xem 3.4).

### 2.4. Chiều sâu và affordance

PDF in không có bóng đổ; độ sâu đến từ **viền, nền tint và dải màu bên trái**.

| Cơ chế | Dùng ở | Nhận xét |
|---|---|---|
| Viền trái dày 2 đến 6 pt | Banner, đề bài, `smidea`, `smfasttip`, `smphase` | **Nhất quán và là chữ ký tốt nhất của thiết kế** |
| Nền tint 3 đến 10% | Hộp chốt, bẫy, mẹo, idea | Đủ để phân biệt, nhưng 9 mức tint nền khác nhau (`!3 !4 !5 !6 !7 !8 !9 !10 !12`) |
| Viền kín | Ma trận, `smextend`, rubric, hộp chốt | **9 độ dày khác nhau** (0,6 đến 2,6 pt) |
| Viền nét đứt đỏ + vát 2 góc | `smtrap` | Cầu kỳ nhất trong gói; xem 3.1 |

**Affordance:** trong PDF, các ô đáp án nhanh *bấm được* nhưng hoàn toàn **không có dấu hiệu** (liên kết dùng `hidelinks`, không gạch chân, không hover cuối cùng, không chú thích "bấm để xem"). Người dùng chỉ phát hiện khi con trỏ đổi hình. Nút `VỀ BẢNG ĐÁP ÁN` thì có hình dạng nút rõ ràng (tốt).

---

## 3. Lỗi nghiêm trọng và chi tiết "rẻ tiền" (The Roast)

### 3.1. Mười một bán kính bo góc khác nhau

Đếm từ mã: `rounded corners` = 1,3 / 1,5 / 2 / 2,5 / 2,6 / 3 / 3,2 / 4 / 5 / 6 / 7 pt; cộng thêm `arc` 3 / 4 / 5 pt. **Mười bốn token cho một khái niệm.**
Hậu quả nhìn thấy: ô đáp án (3,2 pt) cạnh chip (4 pt) cạnh huy hiệu điểm (5 pt) cạnh nút "Về bảng" (5 pt) cạnh pill tổng điểm (7 pt) — *gần giống nhưng không giống*, đó chính là thứ làm UI trông "gần chuyên nghiệp". Quy tắc chuyên nghiệp: **tối đa 3 bán kính** (nhỏ/vừa/pill).

### 3.2. Điểm cộng màu đỏ

Huy hiệu `+0.25 đ` (viền đỏ nền hồng) nằm cạnh `−0.25 đ` (đỏ đặc). Hai thông điệp trái ngược dùng chung một màu, khác nhau chỉ ở độ đặc. Đây là lỗi *semantic color* kinh điển. Dòng `TỔNG ĐIỂM TỐI ĐA 2.0 đ` trên thanh tiêu đề rubric rồi lại `TỔNG ĐIỂM 2.0 đ` ngay dưới là **thông tin trùng lặp**.

### 3.3. `smfasttip`: thanh tiêu đề nâu đặc

Thanh tiêu đề dùng `smHackText` (nâu cam đậm) làm nền full-width: trên trang trông như một **khối gạch nâu nặng** đè lên hộp kem nhạt, chip "⚡ MẸO GIẢI NHANH TRONG 15 GIÂY" bên trong còn nhỏ hơn thanh chứa nó (7,5 pt trong thanh ≈ 18 pt). Nâu + cam + kem là bộ ba "mờ đục" (muddy); nó là *khối nặng nhất trang* trong khi nội dung mẹo là thứ nhẹ nhất. Đảo ngược trọng lượng thị giác.

### 3.4. Chú thích hình đè lên dữ liệu

Trang 13: `\smnote` (nền kem + viền cam) đặt **đè lên đường cong và điểm cực trị** của đồ thị; chữ chú thích ở 6,8 pt (nâng lên 7,5 pt ở v1.2 nhưng hộp vẫn nhỏ). Đồ thị 40% chiều ngang cho nét vẽ 1,5 pt trông *thô* so với chữ sans mảnh.

### 3.5. `smtrap`: ba lớp trang trí cho một cảnh báo

Viền đỏ nét đứt + hai góc vát trắng + tiêu đề hồng nhạt + hai dòng con có nền đỏ/xanh nhạt riêng + biểu tượng tam giác + huy hiệu `−0.25 đ`. Trang 5 cho thấy hộp này *ồn* hơn cả nội dung toán nó cảnh báo. Dashed border khi in lên giấy thường hay bị "đứt" không đều ở 1,2 pt.

### 3.6. Phím Casio nội dòng

`ALPHA`, `x²`, `SHIFT` được dựng như nút 3D (gradient `top color/bottom color`, viền 0,4 pt) **đặt giữa dòng chữ 8,5 pt**: baseline lệch, hộp phím cao hơn dòng, dòng bước 3 thành "dải nút đỏ vàng" làm ngắt đọc. Đây là chỗ *skeuomorphism nhẹ nhưng sai tỉ lệ*: phím to hơn chữ giải thích quanh nó.

### 3.7. Nền `smBg` gần như vô hình

`smBg` = (248,250,252): chênh lệch với trắng chỉ 3 đến 7 trên thang 255 mỗi kênh. Trên màn hình tốt vẫn thấy; trên máy in laser/giấy ngả vàng gần như **biến mất**. Các `\smstep` vì vậy trông như text trần có chấm tròn + đường kẻ trái, không phải thẻ. (Thực ra đây là thứ tốt cho in tiết kiệm mực, nhưng nó làm hỏng nhóm hóa thị giác ở 2.3.)

### 3.8. Đen thuần và đen "chết"

Giá trị y của bảng biến thiên và các nút dùng `text=black` thuần, trong khi toàn bộ nhãn khác là navy. Trên trang, các chữ số y đen thuần xen giữa navy tạo "hai loại chữ" không có chủ đích. (Chữ thân bài mặc định đen thuần của LaTeX; với Times 11 pt in trên nền trắng không sao, nhưng cạnh các màu navy thì lệch tông.)

### 3.9. Header/footer quá nhỏ và quá nhiều

Đầu trang có 3 phần tử (nhãn thương hiệu, tab lề, tên đề) ở `\scriptsize`/6,5 pt; chân trang thêm 3 phần tử. Cộng tab lề → **sáu thông tin nhắc lại** (mã đề xuất hiện ở tab, chân trái, banner). Thừa 1 đến 2 lần.

### 3.10. Thiếu điều hướng

Gói không đặt **bookmark PDF** (không dùng `\section` nên hyperref không sinh outline) và không có mục lục. Một cuốn 400 trang không có dòng điều hướng nào trong viewer là lỗi UX nặng nhất của sản phẩm so với chất lượng thị giác của nó.

---

## 4. Trạng thái và vi tương tác (diễn giải cho PDF)

| Khái niệm UI | Tương đương trong PDF | Đánh giá |
|---|---|---|
| Hover | Con trỏ chuyển thành bàn tay trên ô đáp án và nút `VỀ BẢNG ĐÁP ÁN` | **Không có style nào** (hidelinks). Ô và chú thích không cho biết bấm được |
| Focus | Điều hướng bàn phím (Tab) giữa các liên kết | Viewer vẽ khung mặc định; gói không kiểm soát, không bị hỏng |
| Active / visited | Màu liên kết đã thăm | Không có (`hidelinks`) → không biết đã xem lời giải câu nào |
| Disabled | Ô đáp án không có đích | **Làm tốt**: ô không có lời giải thì *không được tạo liên kết* (không có liên kết chết) |
| Loading / transition | Không áp dụng | – |
| In đen trắng | "Trạng thái" chỉ có hiệu lực khi in | **Làm tốt**: theme `monochrome`, ký hiệu dự phòng (✓/✗, nét đứt, +/−) |
| In máy văn phòng | Vùng không in được 4 đến 5 mm ở mép | Chữ tab lề cách mép 3,7 mm → có thể bị cắt; đã có `thumbinset` nhưng mặc định 0 |

Kết luận: tương tác duy nhất của sản phẩm là **liên kết hai chiều**, và đó là điểm mạnh chức năng nhưng điểm yếu *khả năng khám phá* (discoverability).

---

## 5. Thống kê token đo từ mã nguồn (để thấy "nợ thiết kế" bằng số)

| Token | Số giá trị khác nhau | Danh sách (số lần dùng) |
|---|---|---|
| Cỡ chữ literal | **10** | 7 (×11), 7,5 (×10), 6,5 (×7), 6,8 (×2), 8,5, 5,5, 8, 19, 28, 22 |
| Bán kính bo góc (`rounded corners`) | **11** | 3 (×9), 4 (×7), 3,2 (×6), 5 (×5), 7 (×5), 1,5 (×3), 6 (×3), 2 (×2), 1,3, 2,6, 2,5 |
| `arc` (hộp) | 3 | 3 (×10), 4 (×5), 5 |
| `boxrule` | **9** | 0,9 (×4), 0 (×4), 1 (×3), 0,8 (×3), 0,7 (×2), 2,6, 1,6, 1,3, 0,6 |
| Đệm trái/phải hộp | **14** | 10 (×11), 11 (×9), 8 (×4), 9 (×4), 12 (×3), 4, 5, 34, 6, 18, 14, 42, 15 |
| `\sm@sp{...}` (khoảng đệm dọc) | 14 | 8 (×23), 10 (×14), 3 (×13), 0 (×13), 7 (×11), 3,5 (×8), 4, 6, 5, 9, 2, 0,8, 13, 12 |
| `\vspace/\vskip` | 9 | 3 (×16), 4 (×9), 5 (×9), 2 (×9), 1 (×4), 7 (×3), 8 (×3), 6 (×2), 9 (×1) |

Ý nghĩa: hệ thống **không có token thật**, chỉ có số được gõ tay 112 lần (bọc `\sm@sp` chỉ giải quyết *co giãn*, chưa giải quyết *giá trị*).

---

## 6. Lộ trình "Glow-Up"

> Đơn vị: pt (1 pt = 1/72,27 in). Màu theo mô hình `RGB` của `xcolor`. Mọi thay đổi nên giữ bản `monochrome` có biểu tượng dự phòng.

### Phase 1 — Quick wins (1 đến 2 ngày, sửa ~80% sự "ồn")

| # | Việc | Giá trị cụ thể |
|---|---|---|
| 1 | **Sửa các cặp màu trượt WCAG** | Thêm `smAnswerText` = `RGB 0,105,70` (≈ 6,2:1 trên `smAnswer!7`) cho nhãn `ĐÁP ÁN`, `CHỌN ĐÚNG`, `KẾT LUẬN`; đổi mọi `smPrimary!65` thành `smPrimary!78` (≈ 6,5:1 trên trắng) cho nhãn `ĐỀ BÀI`, `ĐỊNH HƯỚNG TƯ DUY`, chú thích hình |
| 2 | **Tách màu điểm cộng khỏi điểm trừ** | `+0.25 đ`: chữ `smPrimary`, viền `smPrimary!35`, nền `smPrimary!6`; chỉ `−0.25 đ` và `TRỪ` giữ crimson. Bỏ dòng `TỔNG ĐIỂM TỐI ĐA` trên tiêu đề rubric *hoặc* pill `TỔNG ĐIỂM` dưới rubric (chọn một) |
| 3 | **Gom bán kính về 3 token** | `\smr@s = 3pt` (chip, ô nhỏ, phím) · `\smr@m = 6pt` (hộp, thẻ) · pill = `\dimexpr0.5\height`. Thay hàng loạt 1,3/1,5/2/2,5/2,6/3,2/4 → 3; 5/6/7 (hộp) → 6 |
| 4 | **Gom độ dày viền về 3 token** | `0.5pt` (đường kẻ mảnh, ô nhỏ), `1pt` (hộp thường), `1.5pt` (hộp chốt đáp án/khung nhấn). Thay 0,6/0,7/0,8/0,9 → 1 (hoặc 0,5 cho divider); 1,3/1,6 → 1,5; bỏ 2,6 của LCD Casio hoặc giữ như ngoại lệ có chú thích |
| 5 | **Nhẹ hóa thanh tiêu đề `smfasttip`** | Bỏ nền đặc `smHackText`. Dùng nền `smTipBg`, viền trái `6pt smHack`, tiêu đề chip trắng-viền: `colbacktitle=smTipBg, coltitle=smHackText, colframe=smHack!35`. Chip hạ xuống 8 pt chữ + padding `4pt 8pt` |
| 6 | **Đơn giản hóa `smtrap`** | Bỏ viền nét đứt và hai góc vát. Dùng `colframe=smScore!55, boxrule=1pt, arc=6pt, colback=smScore!4`; giữ biểu tượng tam giác và dòng `SAI`/`CHUẨN`; bỏ nền riêng của từng dòng con (chỉ giữ icon + nhãn màu) |
| 7 | **Làm rõ nhóm hóa `smstep`** | Nền `smBg` → `RGB 243,246,250` (chênh 5 đến 12 thay vì 3 đến 7) *hoặc* thêm viền trái 1 pt `smPrimary!25`; khoảng cách giữa các step cố định `8pt`; giữa step cuối và hộp chốt `16pt` |
| 8 | **Nâng cỡ chữ nhãn tối thiểu** | `minfontsize=8` làm mặc định (hiện 7.5); `ĐỀ BÀI`, `BƯỚC`, nhãn chip: 8 pt, giãn chữ ≈ 0,3 pt |
| 9 | **Chú thích hình không đè dữ liệu** | `\smnote`: đặt ngoài vùng vẽ (offset ≥ 8 pt khỏi đường cong), nền `white` 92% mờ, `inner sep=3pt`, chữ ≥ 8 pt; nâng cột hình của `\smimmini` từ `0.40` lên `0.46` |
| 10 | **Thêm dấu hiệu bấm được** | Dòng phụ dưới tiêu đề `smquickkey`: `Bấm vào ô để xem lời giải` (8 pt, `smPrimary!78`, có biểu tượng con trỏ). Tuỳ chọn: chấm nhỏ 3 pt `smAnswer` ở góc ô có liên kết |
| 11 | **Bookmark PDF** | Trong `\smheader`: `\pdfbookmark[0]{Mã đề \sm@code: tên đề}{smhdr.\sm@code}`; trong `smsolution`: `\pdfbookmark[1]{Câu nn}{smsol.…}`. `\hypersetup{bookmarksopen=true,bookmarksnumbered=false}` |
| 12 | **Đen thuần → navy tối** | `text=black` → `text=smPrimary!92!black` ở bảng biến thiên và nút; chữ thân bài giữ đen (đủ tương phản) hoặc `\color{black!92}` toàn trang nếu muốn đồng tông |

### Phase 2 — Systematic overhaul (1 đến 2 tuần)

1. **Design token thật** (`\smtoken{radius/m}{6pt}`) thay vì số gõ tay: một file section "Tokens" ở đầu `.sty`:
   - **Spacing** (lưới 4 pt): `s1=4`, `s2=8`, `s3=12`, `s4=16`, `s5=24`, `s6=32` pt. Quy tắc: đệm trong hộp = `s3` (12); khoảng cách giữa khối cùng nhóm = `s2` (8); giữa nhóm = `s4` (16); giữa các câu = `s5` (24).
   - **Radius**: 3 / 6 / pill. **Border**: 0,5 / 1 / 1,5. **Tint**: chỉ 3 mức (`!6`, `!12`, `!20`).
   - **Type scale** (tỉ lệ 1,2 từ 8 pt): `8 · 9,6 · 11,5 · 13,8 · 16,6 · 19,9 · 23,9` làm tròn thành `8 / 9.5 / 11 / 13 / 16 / 20 / 24`; mỗi cỡ có tên (`caption`, `label`, `body`, `h4`, `h3`, `h2`, `h1`).
2. **Định nghĩa 3 kiểu container duy nhất** thay vì ~12 hộp riêng lẻ:
   - **Flat tint** (nền `smBg`, không viền, viền trái 2 pt): bước giải, ý tưởng.
   - **Outlined** (`1pt`, `arc=6pt`, nền tint 6%): đáp án, hộp chốt, mở rộng, kiểm tra hợp lý.
   - **Header-bar** (thanh tiêu đề đặc + thân trắng): công cụ (`smcasio`, `smrubric`, `smtwoways`).
   Mỗi hộp hiện hữu ánh xạ vào đúng một kiểu; sự khác biệt giữa chúng chỉ còn là **màu nhấn** và **icon**.
3. **Màu theo vai trò, không theo vị trí:** tách rõ cặp *điểm cộng* (navy) / *điểm trừ và sai* (crimson) / *đúng* (emerald) / *mẹo* (hổ phách); thêm `smInfo` (xanh dương nhạt, `RGB 33,100,170`) cho ghi chú trung tính để `smHack` không phải gánh vai "điểm nhấn chung". Tự kiểm tra tương phản bằng một script (mở rộng `tests/` với công thức WCAG) và ghi bảng tỉ lệ vào CI.
4. **Lại phân cấp typography:** đưa vào bậc **H2 thật** cho tiêu đề câu: `CÂU 01` ở 13 pt đậm trên nền navy, tiêu đề bước 9,5 pt đậm, nhãn 8 pt. Mục tiêu: chênh ≥ 1,2 lần giữa hai bậc liền kề, để phân cấp **không phụ thuộc màu** (giúp bản in đen trắng).
5. **Điều hướng và định hướng:**
   - Mục lục tự sinh của một cuốn sách nhiều đề (danh sách mã đề + tên + trang, có liên kết).
   - Bookmark theo `Đề → Phần → Câu`.
   - Thanh "breadcrumb" nhẹ ở đầu trang: `Mã đề 101 · Phần II · Câu 03` thay cho nhãn thương hiệu (nhãn thương hiệu chuyển xuống chân trang), giảm 6 phần tử header/footer còn 4.
6. **Hệ thống hình vẽ:** ba kích thước hình chuẩn (nhỏ 40% / vừa 46% / rộng 100%), bộ style TikZ (`sm axis`, `sm curve inc/dec`, `sm point`, `sm label`) để mọi hình thừa hưởng độ dày nét (1,25 pt) và cỡ chữ nhãn (8 pt); bỏ việc người dùng tự gõ `line width`.
7. **Kiểm thử thị giác tự động nâng cấp:** `tests/visual.ps1` hiện so hash PNG; thêm (a) bộ "gallery" mọi khối trên một trang để xem bằng mắt khi đổi token, (b) kiểm tra tương phản tự động đọc `\definecolor` của từng theme.
8. **Theme:** định nghĩa theme theo **vai trò** (`primary/success/danger/accent/info`) thay vì tên màu (`smPrimary/smAnswer/...`), để `zkai` không phải "dịch nghĩa" đúng thành vàng.

### Điểm chuẩn và nguồn cảm hứng

| Nguồn | Học gì |
|---|---|
| **Stripe Docs** (callout, code block, nhịp trang) | Callout chỉ có **một** biểu tượng + **một** màu + viền mảnh; khoảng trắng dọc hào phóng và đều; typography có bậc rõ |
| **Vercel / Geist Design System** | Token nhỏ gọn (ít bán kính, ít độ dày viền), tương phản được kiểm chứng, ngôn ngữ "viền 1 px thay cho bóng" (tương ứng `boxrule=1pt`) |
| **Apple Human Interface Guidelines** | Thang cỡ chữ có tên và có quy tắc dùng, phân cấp bằng **cỡ và độ đậm** trước, rồi mới đến màu |
| **Sách giáo khoa in cao cấp (ví dụ các bản in của OpenStax, tuyển tập AoPS)** | Với bản in: callout tiết chế, nền tint rất nhẹ, hình học có nét đều, nhiều khoảng trắng quanh biểu thức toán |

---

## 7. Tóm tắt điểm và ưu tiên

| Trụ cột | Điểm /10 | Ưu tiên sửa |
|---|---|---|
| Ấn tượng đầu (Blink) | 7,5 | Thấp (đã tốt) |
| Typography | 6,0 | **Cao**: type scale, bậc H2, cỡ nhãn |
| Màu và tương phản | 6,5 | **Cao**: 3 cặp trượt WCAG, điểm cộng/trừ cùng đỏ |
| Khoảng trắng và lưới | 5,5 | **Cao**: lưới 4 pt, gom nhóm |
| Chiều sâu / affordance | 6,0 | Trung bình: gom độ dày viền, dấu hiệu bấm được |
| Nhất quán token | 4,5 | **Cao nhất** (nền tảng cho mọi thứ khác) |
| Điều hướng / UX tài liệu | 4,5 | **Cao**: bookmark, mục lục |
| Tiếp cận (in đen trắng, in văn phòng) | 7,5 | Thấp (đã có `monochrome`, `thumbinset`) |
| **Tổng** | **6,0 đến 6,5** (ý tưởng 9, thực thi 6) | |

**Thứ tự đề xuất:** (1) Phase 1 mục 1 → 2 → 3 → 4 (sửa lỗi nhìn thấy ngay, rủi ro thấp), (2) mục 11 bookmark (thay đổi UX lớn nhất, chi phí thấp), (3) Phase 2 token và 3 kiểu container,
(4) Phase 2 mục lục và breadcrumb. Sau mỗi bước chạy `tests/run.ps1` và `tests/visual.ps1 -Save`, **xem lại bằng mắt** các trang 1, 2, 5, 7, 13 (đã dùng trong audit này) trước khi lưu ảnh chuẩn mới.

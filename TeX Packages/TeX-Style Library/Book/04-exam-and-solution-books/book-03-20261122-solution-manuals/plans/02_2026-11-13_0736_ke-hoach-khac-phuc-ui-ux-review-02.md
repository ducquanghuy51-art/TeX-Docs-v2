# Kế hoạch khắc phục các vấn đề UI/UX nêu trong review 02

| Mục | Giá trị |
|---|---|
| Số thứ tự kế hoạch | 02 |
| Thời điểm lập | 2026-11-13 07:36 |
| Căn cứ | [reviews/02_2026-11-13_0732_danh-gia-ui-ux-thiet-ke-vnsolmanual.md](../reviews/02_2026-11-13_0732_danh-gia-ui-ux-thiet-ke-vnsolmanual.md) |
| Đối tượng | `vnsolmanual.sty` (v1.2), `demo_vnsolmanual.tex`, `vnsolmanual-doc.tex`, `tests/` |
| Trạng thái | Chưa thực hiện. Đây là kế hoạch, chưa sửa mã. |
| Khác với kế hoạch 01 | Kế hoạch 01 sửa lỗi kỹ thuật và **giữ nguyên hình ảnh** (kiểm bằng hash). Kế hoạch này **cố ý thay đổi hình ảnh**, nên cổng kiểm soát chuyển từ "giống hệt từng điểm ảnh" sang "người duyệt đồng ý + số đo token + tương phản" |

Ký hiệu `R2-x.y` = mục x.y của review 02; `P1` đến `P7` = giai đoạn.

---

## 0. Nguyên tắc thực hiện

1. **Đo trước, đổi sau.** Dựng công cụ đo (tương phản, token, bộ trang mẫu) trước khi sửa, để mọi cải tiến có con số trước/sau.
2. **Tách "đổi hình" khỏi "đổi mã".** Trong một giai đoạn chỉ đổi một họ vấn đề (màu, token, từng thành phần...), để khi ảnh đổi biết ngay do đâu.
3. **Không phá cú pháp công khai.** Mọi thay đổi chỉ là hình thức hoặc thêm lệnh/khóa mới. Muốn giữ giao diện cũ thì có tùy chọn `look=classic` (xem D3).
4. **Ảnh chuẩn chỉ lưu sau khi duyệt bằng mắt.** `tests/visual.ps1 -Save` bị cấm chạy tự động trong giai đoạn đổi hình; dùng bảng so sánh cạnh nhau (T0.3) để duyệt.
5. **Mọi theme phải đi cùng.** Mỗi thay đổi màu phải kiểm tra cả `aops`, `zkai`, `cambridge`, `monochrome` (T0.2).
6. **Một nguồn sự thật cho token.** Sau P2 không còn số gõ tay cho bán kính, độ dày viền, khoảng cách, cỡ chữ trong thân macro.

---

## 1. Quyết định cần chốt trước khi bắt đầu

| # | Câu hỏi | Phương án mặc định (nếu không có ý kiến) | Ảnh hưởng |
|---|---|---|---|
| D1 | Chấp nhận **đổi diện mạo** của v1.2 (v1.3 nhìn khác) hay giữ nguyên mặc định và chỉ thêm tùy chọn? | Đổi mặc định, nhưng thêm `look=classic` khôi phục diện mạo v1.2 trong suốt v1.3 | Quyết định cách làm mọi giai đoạn từ P1 |
| D2 | Cỡ chữ tối thiểu mặc định (`minfontsize`) | **8 pt** (hiện 7,5) | R2-2.1, trang bị giãn nhẹ |
| D3 | Có giữ `look=classic` không? | Giữ đến v1.4 rồi bỏ | Chi phí kiểm thử gấp đôi trong P1 đến P6 |
| D4 | Breadcrumb ở đầu trang có thay nhãn thương hiệu `MASTER SOLUTION MANUAL`? | Thay; thương hiệu chuyển xuống chân trang giữa-trái, `\smsettext{brand}` vẫn đổi được | R2-3.9, thay đổi nhận diện |
| D5 | Mục lục tự sinh: phạm vi | Chỉ danh sách đề (mã, tên, trang); chưa mục lục theo câu | T4.2 |
| D6 | Đổi tên màu theo vai trò (`smSuccess`...) | Thêm tên vai trò mới, **giữ** `smPrimary/smAnswer/smScore/smHack` làm bí danh | P6, tương thích ngược |
| D7 | Cách làm tròn token (bán kính 3/6, viền 0,5/1/1,5) | Chấp nhận thay đổi nhỏ (≤ 1,5 pt) ở từng khối | P2 |
| D8 | Màu điểm cộng | Navy (`smPrimary`), không dùng xanh emerald (emerald đã là "đúng") | T1.2 |

D1 và D3 quyết định lượng việc: nếu **không** giữ `look=classic` thì giảm khoảng 20% thời gian P1 đến P6.

---

## 2. Tổng quan giai đoạn

| GĐ | Tên | Mục tiêu | Vấn đề review 02 | Ước lượng |
|---|---|---|---|---|
| P0 | Công cụ đo và duyệt | Script tương phản, thống kê token, trang gallery, bảng so sánh ảnh | Nền cho mọi bước | 1 ngày |
| P1 | Sửa màu và ngữ nghĩa | Tương phản WCAG, tách điểm cộng/trừ, bỏ đen thuần, thông tin trùng | R2-2.2, 3.2, 3.8 | 1 đến 1,5 ngày |
| P2 | Hệ token | Gom bán kính, viền, khoảng cách, tint, cỡ chữ về token có tên | R2-2.3, 3.1, mục 5 | 2 đến 3 ngày |
| P3 | Thiết kế lại thành phần | `smfasttip`, `smtrap`, `smstep`, `smnote`, phím Casio, `smimmini` | R2-3.3 đến 3.7, 2.3 | 3 đến 4 ngày |
| P4 | Điều hướng và khám phá | Bookmark PDF, mục lục, breadcrumb, dấu hiệu bấm được | R2-3.9, 3.10, mục 4 | 2 đến 3 ngày |
| P5 | Typography và phân cấp | Thang cỡ chữ có tên, bậc H2 thật, nhãn nhỏ | R2-2.1 | 2 đến 3 ngày |
| P6 | Theme theo vai trò, hệ thống hình | Màu theo vai trò, style TikZ chuẩn, kích thước hình | R2-2.2 (theme), 3.4 | 2 đến 3 ngày |
| P7 | Đóng gói | Tài liệu, test, changelog, phát hành v1.3 | Mọi mục | 1 đến 2 ngày |

Tổng ước lượng khoảng 14 đến 20 ngày làm việc tập trung cho một người (chưa tính thời gian duyệt). Có thể **phát hành `v1.3` sau P1 đến P2** vì hai giai đoạn này mang lại phần lớn giá trị và rủi ro thấp.

---

## 3. P0 — Công cụ đo và duyệt

**Mục tiêu:** có con số và công cụ so sánh để mọi bước đổi hình đều kiểm chứng được.

| Mã | Tác vụ | Chi tiết | Tiêu chí hoàn thành |
|---|---|---|---|
| T0.1 | Điểm mốc | Commit sạch, gắn thẻ `v1.2-ui-baseline`. Lưu bộ PNG 110 dpi các trang 1, 2, 5, 7, 13 (chính là các trang review 02 đã dùng) vào `tests/ui-baseline/` | Thẻ và ảnh có trong repo |
| T0.2 | `tests/contrast.py` | Đọc `\definecolor` của từng theme trong `vnsolmanual.sty` (RGB và gray). Danh sách **cặp (chữ, nền)** khai báo trong `tests/contrast_pairs.json` (≈ 30 cặp: `white/smAnswer`, `smAnswer/smAnswer!7`, `smPrimary!65/white`...). Hỗ trợ trộn tint `màu!N` và `màu!N!màu2`. Tính tỉ lệ WCAG, in bảng 4 theme x cặp, thoát 1 nếu cặp "chữ nhỏ" < 4,5:1 hoặc "chữ lớn" < 3:1 | Chạy được; **trên v1.2 báo đúng 3 cặp trượt** nêu trong review (khớp 4,15 và 4,4:1) |
| T0.3 | `tests/gallery.tex` + `tests/gallery.ps1` | Một tài liệu 2 trang gom **mọi khối** của gói (banner, ô đáp án, các hộp chốt, step, idea, fasttip, trap, extend, rubric, casio, twoways, tf, phase, bbt, note, figure) cho cả 4 theme x 2 style. Script xuất PNG và **bảng so sánh cạnh nhau** `trước | sau` cho người duyệt (ảnh ghép `montage` hoặc Python/Pillow) | `gallery.ps1` ra tệp `tests/build/_gallery/<thay-đổi>.png` |
| T0.4 | `tests/tokens.ps1` | Đếm số giá trị khác nhau của: bán kính, `arc`, `boxrule`, độ dày `line width`, `left/right/top/bottom`, `\vspace/\vskip`, tint `!N`, cỡ chữ literal. In bảng như mục 5 của review 02; ghi vào `tests/tokens-baseline.md` | Baseline khớp review (10 cỡ chữ, 11 bán kính, 9 độ dày viền...) |
| T0.5 | Chế độ ảnh chuẩn có kiểm soát | Sửa `tests/visual.ps1`: thêm `-Approve <lý do>` ghi nhật ký `tests/ui-approvals.md` (ngày, cấu hình, lý do, trang đổi). `-Save` trần bị từ chối nếu ảnh khác chuẩn mà chưa có `-Approve` | Không thể lưu ảnh chuẩn mới mà không có lý do |
| T0.6 | Ghi nhật ký quyết định | Tạo `plans/02-decisions.md` ghi D1 đến D8 đã chốt | Tệp có trong repo |

**Cổng:** `contrast.py` báo đúng 3 cặp trượt; `tokens.ps1` khớp review; gallery dựng ra không lỗi ở 8 cấu hình.

---

## 4. P1 — Sửa màu và ngữ nghĩa (R2-2.2, 3.2, 3.8)

Chỉ đổi **màu và nhãn**, không đổi kích thước, nên số trang không đổi.

### T1.1. Sửa 3 cặp trượt WCAG (R2-2.2)

| Vấn đề | Sửa | Mục tiêu |
|---|---|---|
| `smAnswer` trên `smAnswer!7` ≈ 4,15:1 (nhãn `ĐÁP ÁN`, `CHỌN ĐÚNG`, `KẾT LUẬN`, `KẾT QUẢ ĐÚNG/SAI`, nhãn dòng kết luận ý) | Thêm màu `smAnswerText` = `RGB 0,105,70` (≈ 6,2:1). Thay chữ **sát nền tint** bằng `smAnswerText`; giữ `smAnswer` cho nền, viền, vòng tròn lớn | ≥ 4,5:1 |
| `smPrimary!65` trên trắng ≈ 4,4:1 (nhãn `ĐỀ BÀI`, `ĐỊNH HƯỚNG TƯ DUY`, chú thích hình, nhãn nhỏ) | Đổi mọi `smPrimary!65`, `!70` (khi dùng làm màu chữ nhỏ) thành `smPrimary!78` (≈ 6,5:1) | ≥ 4,5:1 |
| `smHackText` trên `smTipBg` ≈ 4,5:1 (mép) | Giảm `smTipBg` về `RGB 255,246,224` hoặc đậm `smHackText` thêm 5% (`RGB 160,86,0`) | ≥ 5:1 |

Mỗi theme định nghĩa lại `smAnswerText` cho phù hợp (zkai, cambridge, monochrome) — thêm vào `\sm@theme...`. `contrast.py` phải xanh cho cả 4 theme.

### T1.2. Tách điểm cộng khỏi điểm trừ (R2-3.2, quyết định D8)

- `\sm@scorepill{+x}`: chữ `smPrimary`, viền `smPrimary!35`, nền `smPrimary!6`, dấu ✓ cùng màu `smPrimary`. `\sm@scorepill{-x}` giữ crimson đặc.
- `smrubric`: bỏ trùng lặp: giữ **hoặc** `TỔNG ĐIỂM TỐI ĐA` trên thanh tiêu đề **hoặc** pill `\smtotalscore` dưới bảng. Mặc định: giữ thanh tiêu đề, và khi `\smtotalscore` đi ngay sau `smrubric` thì không in pill (cờ `\sm@rubric@last`); `\smtotalscore` đứng riêng vẫn in như cũ.
- Cập nhật `\smtxt@totalscore` không đổi.

### T1.3. Bỏ đen thuần (R2-3.8)

- Giá trị y của `\smbbt` và nhãn nút: `text=black` → `text=smPrimary!92!black`.
- Chữ thân bài: giữ đen (đủ tương phản). Tùy chọn mới `bodycolor=black|ink` (`ink` = `RGB 24,28,36`) cho ai muốn đồng tông; mặc định `black`.

### T1.4. Gỡ thông tin trùng lặp ở header/footer (R2-3.9)

Chỉ làm phần **không cần quyết định D4**: bỏ lặp mã đề ở chân trang trái (đã có tab lề và banner). Chân trái chỉ còn khi `\sm@code` khác rỗng *và* trang không có tab (trường hợp `\smnoheader` chuyển sang tiêu đề). Việc thay brand bằng breadcrumb làm ở P4.

### T1.5. Cập nhật kiểm thử P1

- `contrast.py` xanh 4 theme.
- `run.ps1`: 0 lỗi, 0 cảnh báo; `run-neg.ps1`: 27 test đạt.
- Duyệt bằng gallery; `visual.ps1 -Approve "P1 mau va tuong phan"`.

**Cổng P1:** mọi cặp chữ nhỏ ≥ 4,5:1 ở 4 theme; điểm cộng không còn đỏ; gallery được duyệt; thẻ `v1.3-alpha1`.

**Rủi ro:** màu mới làm hộp trông tối hơn một chút; kiểm bằng gallery trước khi lưu chuẩn.

---

## 5. P2 — Hệ token (R2-2.3, 3.1, mục 5)

Đây là nền tảng; đổi **giá trị** chứ chưa đổi **cấu trúc** hộp.

### T2.1. Định nghĩa token (một khối đầu tệp)

```latex
% Khoảng cách (lưới 4pt)
\newcommand{\smS@1}{4pt}  \newcommand{\smS@2}{8pt}  \newcommand{\smS@3}{12pt}
\newcommand{\smS@4}{16pt} \newcommand{\smS@5}{24pt} \newcommand{\smS@6}{32pt}
% Bán kính
\newcommand{\smR@s}{3pt}  \newcommand{\smR@m}{6pt}      % pill = nửa chiều cao nút
% Độ dày viền / nét
\newcommand{\smB@hair}{0.5pt}  \newcommand{\smB@base}{1pt}  \newcommand{\smB@strong}{1.5pt}
% Tint nền
\newcommand{\smT@1}{6}  \newcommand{\smT@2}{12}  \newcommand{\smT@3}{20}
```

Mọi token là macro (đổi được bằng `\smsettoken{R@m}{8pt}`, thêm ở T2.5). `\sm@sp{}` (hệ số compact) giữ nguyên và áp lên các token khoảng cách dọc.

### T2.2. Ánh xạ giá trị cũ sang token (có kiểm soát)

Tạo `tests/token_map.json` ghi **từng giá trị cũ → token**, ví dụ:

| Loại | Giá trị cũ | Token mới |
|---|---|---|
| Bán kính | 1,3 / 1,5 / 2 / 2,5 / 2,6 / 3 / 3,2 / 4 | `\smR@s` (3 pt) |
| Bán kính | 5 / 6 / 7 (hộp, thẻ) | `\smR@m` (6 pt) |
| `arc` | 3 / 4 / 5 | `\smR@s` / `\smR@s` / `\smR@m` |
| `boxrule` | 0,6 / 0,7 / 0,8 / 0,9 | `\smB@base` (1 pt) hoặc `\smB@hair` cho đường kẻ mảnh |
| `boxrule` | 1,3 / 1,6 | `\smB@strong` |
| Đệm trái/phải hộp | 8 / 9 / 10 / 11 / 12 | `\smS@3` (12 pt) |
| Đệm trên/dưới hộp | 7 / 8 / 9 | `\smS@2` (8 pt) |
| `before/after skip` | 3 đến 10 | `\smS@2` hoặc `\smS@4` theo vai trò (cùng nhóm = 8, giữa nhóm = 16) |
| `\vspace/\vskip` | 2 / 3 / 4 / 5 | `\smS@1` (4 pt); 6 / 7 / 8 / 9 | `\smS@2` (8 pt) |

Ngoại lệ có chú thích (không thay): kích thước cố định theo hình học (tab lề, ô OMR, vòng tròn chữ cái, `left=34pt` của timeline).

Thực hiện bằng script thay có kiểm tra (như Phase 3 của kế hoạch 01): đếm số lần thay theo loại, in báo cáo, `git diff --stat`; **không thay nếu vị trí nằm trong danh sách ngoại lệ**.

### T2.3. Tint

Gom 9 mức tint nền (`!3 !4 !5 !6 !7 !8 !9 !10 !12`) về 3 mức `\smT@1/2/3` = 6 / 12 / 20. Ánh xạ: 3 đến 7 → 6; 8 đến 12 → 12; 20 đến 22 (nền điểm nhấn) → 20. Giữ nguyên `!N` dùng cho **chữ** (độ đậm nhạt), tách khỏi tint nền (T1.1 đã đổi chữ).

### T2.4. Cỡ chữ literal

Chưa đổi thang (để P5). Ở P2 chỉ thay `\sm@fs{x}{y}` rải rác bằng token tạm `\smF@caption` (8), `\smF@label` (8), `\smF@small` (9), ... để P5 đổi giá trị tại một chỗ. Bảng tạm:

| Cũ | Token tạm |
|---|---|
| 5,5 / 6,5 / 6,8 / 7 / 7,5 / 8 | `\smF@caption` (= `max(8, \smminfs)`) |
| 8,5 | `\smF@label` |
| 19 / 22 / 28 | giữ literal (hiển thị cỡ lớn, ngoại lệ có tên `\smF@display*`) |

### T2.5. `\smsettoken` và tương thích

`\smsettoken{<tên>}{<giá trị>}` đổi token trong preamble, kiểm tra tên tồn tại (`TOKEN-KEY` giống `TEXT-KEY`). Tùy chọn `look=classic`: nạp bộ token v1.2 (nhiều giá trị lẻ) — thực chất `look=classic` chỉ khôi phục bảng ánh xạ ngược cho các khối đã đổi ở P1 đến P3; giữ ở mức "gần giống" chứ không đảm bảo từng điểm ảnh (ghi rõ trong tài liệu). Nếu D3 = bỏ thì bỏ T2.5 phần `look`.

### T2.6. Kiểm thử P2

- `tokens.ps1`: **đích đo được**: bán kính ≤ 3 (cộng pill), `boxrule` ≤ 4, đệm trái/phải ≤ 4, tint nền = 3, cỡ chữ literal ≤ 5.
- `run.ps1`, `run-neg.ps1`, `l3build check` xanh. Số trang có thể đổi ±2 do padding; ghi lại.
- Gallery duyệt bằng mắt, đặc biệt: ô đáp án, chip, huy hiệu điểm (hay bị lệch khi đổi bán kính).

**Cổng P2:** `tokens.ps1` đạt đích; không còn số gõ tay ngoài ngoại lệ; thẻ `v1.3-alpha2`.

**Rủi ro:** đổi padding làm sót `Overfull` hoặc đẩy trang; xử lý bằng cách chạy ma trận sau **từng loại** thay (bán kính → viền → đệm → tint), mỗi loại một commit.

---

## 6. P3 — Thiết kế lại thành phần (R2-3.3 đến 3.7, 2.3, 2.4)

Mỗi thành phần: sửa → gallery → duyệt → commit riêng.

| Mã | Thành phần | Thay đổi | Chi tiết kỹ thuật |
|---|---|---|---|
| T3.1 | `smfasttip` (R2-3.3) | Bỏ thanh tiêu đề nâu đặc | `colbacktitle=smTipBg, coltitle=smHackText, colframe=smHack!35`; viền trái `6pt smHack` giữ; chip `⚡ MẸO GIẢI NHANH` chữ `smHackText` 8 pt, viền `smB@hair`, đệm `smS@1 smS@2`; tiêu đề mẹo 9,5 pt đậm `smHackText!70!black` |
| T3.2 | `smtrap` (R2-3.5) | Đơn giản hóa còn một lớp | Bỏ viền nét đứt và hai góc vát; `colframe=smScore!55, boxrule=\smB@base, arc=\smR@m, colback=smScore!4`; tiêu đề thanh mảnh `smScore!8`; hai dòng con **không nền riêng**, chỉ icon ✗/✓ + nhãn màu; giữ huy hiệu điểm trừ |
| T3.3 | `smstep` (R2-2.3, 3.7) | Nhóm hóa rõ | Nền `smBg` → `smStepBg` = `RGB 243,246,250` (chênh 5 đến 12); thêm viền trái `1pt smPrimary!25`; khoảng cách giữa các step `\smS@2` (8); step cuối → hộp chốt `\smS@4` (16) qua `\addvspace` trong `\smfinal*` |
| T3.4 | `\smnote`, `\smimmini`, hình (R2-3.4) | Chú thích không đè dữ liệu | `\smnote`: `fill=white,fill opacity=0.92,text opacity=1`, `inner sep=\smS@1`, chữ `\smF@caption`; khuyến nghị đặt ngoài vùng vẽ; thêm khóa `\smnote[... , auto]` thử chọn góc ít đè nhất (nếu khả thi, nếu không bỏ). `\smimmini` mặc định tỉ lệ cột hình `0.40` → `0.46` |
| T3.5 | Phím Casio (R2-3.6) | Đúng tỉ lệ với chữ quanh | `\sm@keyraw`: bỏ gradient (`top color/bottom color`), dùng màu phẳng; chiều cao khóa `= 1.15\baselineskip`, `inner ysep=1pt`, font `\smF@caption`; `\smalpha/\smshift` dùng **viền màu + chữ màu** thay cho nút đặc (bớt "dải nút đỏ vàng") |
| T3.6 | Hộp chốt, thẻ, chip | Chuẩn hóa theo token | Tất cả viền `smB@strong`/`smB@base`; nền `\smT@1`; bỏ hiệu ứng thừa |
| T3.7 | `smrubric` pill điểm | Đã xử lý ở T1.2; ở đây chỉ căn lề phải và dùng `smB@hair` | – |
| T3.8 | Quy ước 3 kiểu container (chuẩn bị P5) | Gán nhãn kiểu cho từng hộp trong chú thích mã (`% kieu: flat|outlined|headerbar`) | Dùng làm tài liệu sống, kiểm bằng `grep` |

**Kiểm thử P3:** gallery cho cả 4 theme (đặc biệt `monochrome`: các hộp bỏ màu vẫn phân biệt nhờ icon và độ dày viền); `contrast.py` xanh; `run.ps1` 0 cảnh báo; **không có `Overfull`**; số trang ±3.

**Cổng P3:** từng thành phần được duyệt; thẻ `v1.3-beta1`.

**Rủi ro:** `smtrap` mất nét đặc trưng "nguy hiểm" khi bỏ dashed; giảm bằng icon tam giác và màu viền đủ đậm (kiểm tra bằng gallery in đen trắng).

---

## 7. P4 — Điều hướng và khám phá (R2-3.9, 3.10, mục 4)

### T4.1. Bookmark PDF (R2-3.10)

- `\smheader`: `\pdfbookmark[0]{Mã đề \sm@curexam: <tên đề>}{smhdr.\sm@curexam}` (tên đề tiếng Việt cần `\texorpdfstring` hoặc chuỗi `\detokenize` an toàn; kiểm bằng `pdfinfo`/trích outline).
- `smsolution`, `smrealworldsol`: `\pdfbookmark[1]{Câu \sm@qnum (\sm@partname)}{smsol.\sm@curexam.\sm@lkey}`; nhóm theo phần nếu D5 cho phép (`[1]` Phần, `[2]` Câu).
- `\hypersetup{bookmarksopen=true,bookmarksnumbered=false,bookmarksopenlevel=1}` đặt sẵn; tắt bằng tùy chọn `bookmarks=false`.
- Kiểm thử: `pdftk`/Python `pypdf` đọc outline: đề 101 có đúng 11 bookmark câu (demo), thứ tự đúng, không ký tự lỗi.

### T4.2. Mục lục đề (R2-3.10, D5)

- `\smheader` ghi vào `.aux`: `\sm@regexam{<mã>}{<tên>}{\thepage}`.
- Lệnh mới `\smtableofexams[tiêu đề]` in bảng gồm mã đề, tên, trang, liên kết; đặt sau trang bìa. Lượt đầu chưa có `.aux` thì in khung rỗng (không lỗi).
- Test mới `pos_toc.tex`; mục lục đúng 3 đề của demo.

### T4.3. Breadcrumb (R2-3.9, D4)

- Thêm lớp marks thứ ba `\smpartmark` và `\smqmark`: `smsolution` đặt `\marks` (phần, số câu) ngay đầu khung.
- Đầu trang trái đổi thành `Mã đề 101 · Phần II · Câu 03` (cỡ `\smF@label`, màu `smPrimary!78`); thương hiệu chuyển xuống chân trang (D4).
- Với trang chưa có câu (banner): chỉ `Mã đề 101`. Với `\smnoheader`: tiêu đề trang.
- Kiểm thử: log + `pdftotext` khẳng định đầu trang từng trang của demo đúng.

### T4.4. Dấu hiệu bấm được và trạng thái liên kết (mục 4)

- Dòng phụ dưới tiêu đề `smquickkey`: `\smtxt@clickhint` = "Bấm vào ô để xem lời giải" (`\smF@caption`, màu `smPrimary!78`, biểu tượng con trỏ TikZ); tắt khi `\smlinksoff`.
- Chấm nhỏ 3 pt màu `smAnswer` ở góc trên phải ô **có liên kết** (chỉ vẽ khi đích tồn tại, tức lượt hai).
- "Đã xem" (visited) là chức năng của viewer, không kiểm soát được; ghi vào tài liệu như giới hạn của PDF.
- Chú thích trong tài liệu về tab lề khi in máy văn phòng: đề xuất `thumbinset=0.3cm`; **cân nhắc đổi mặc định `thumbinset` thành 0,25 cm** (chữ cách mép ≥ 6 mm) nếu D1 cho phép.

**Kiểm thử P4:** `pypdf` đếm bookmark; `pdftotext` đầu trang; test `pos_toc`, `pos_breadcrumb`, `pos_bookmarks`; `run.ps1` 0 cảnh báo (đặc biệt `pdfTeX warning` về bookmark/anchor trùng).

**Cổng P4:** mở demo trong viewer có ngăn bookmark đầy đủ; mục lục bấm được; thẻ `v1.3-beta2`.

**Rủi ro:** `\pdfbookmark` với chuỗi Unicode trong `pdfencoding=auto`; dùng `\texorpdfstring` và thử trên pdflatex lẫn lualatex (lualatex dùng `\bookmark`/`\pdfbookmark` của hyperref, cùng cú pháp).

---

## 8. P5 — Typography và phân cấp (R2-2.1)

### T5.1. Thang cỡ chữ có tên

| Token | Cỡ (pt) | Dùng cho |
|---|---|---|
| `\smF@caption` | 8 | chú thích hình, nhãn con, ghi chú nhỏ |
| `\smF@label` | 9 | nhãn chip, `ĐỀ BÀI`, `BƯỚC n` |
| `\smF@body` | 11 (theo lớp) | nội dung |
| `\smF@h4` | 13 | tiêu đề bước, tên mẹo |
| `\smF@h3` | 16 | tiêu đề hộp lớn (đáp án, kết luận) |
| `\smF@h2` | 20 | **`CÂU nn`** (huy hiệu câu), tên đề trên đầu trang |
| `\smF@h1` | 24 | tên đề trên banner |

Tỉ lệ ≈ 1,2 giữa các bậc liền kề. Giá trị trong bảng được kẹp bởi `\smminfs`. `\sm@fs{}` thay bằng `\smfs{<tên>}` (ví dụ `\smfs{label}`), không còn con số trong thân macro.

### T5.2. Bậc H2 thật (R2-2.1)

- `CÂU nn`: 13 pt đậm trên nền navy (từ 11 pt), chip phần 9 pt, mức độ 9 pt; chênh ≥ 1,2 so với tiêu đề bước (11 pt) → bậc rõ ngay cả khi in đen trắng.
- Tiêu đề bước 11 pt đậm; nhãn `BƯỚC n` 9 pt.
- Banner: tên đề 24 pt (từ 19).

### T5.3. Nhãn nhỏ viết hoa

Thêm giãn chữ nhẹ: `\addfontfeature{LetterSpace=4}` (lualatex/xelatex) và `\microtypesetup`-tương đương cho pdflatex bằng `\textls[40]{...}` nếu có `microtype` (thêm phụ thuộc tùy chọn; nếu không có, bỏ qua, ghi cảnh báo thân thiện). Nếu không muốn thêm phụ thuộc, nâng nhãn lên 9 pt (đã làm ở T5.1) và bỏ giãn chữ.

### T5.4. Ghép phông

Kiểm tra x-height: so Termes với Nimbus Sans `scaled=0.92` và với TeX Gyre Heros (cùng họ TeX Gyre với Termes); nếu Heros ghép tốt hơn, chuyển sans pdflatex sang `tgheros` với `scaled` đo được (mục tiêu x-height sans = x-height serif ± 3%). Quyết định bằng gallery, không bằng cảm tính.

### T5.5. Độ dài dòng

Giữ cột 17,4 cm (dòng toán) nhưng thêm tùy chọn `measure=narrow` cho cột 15,2 cm (lề 2,9 cm) cho người cần dòng ≤ 85 ký tự; ghi trong tài liệu. Không đổi mặc định.

**Kiểm thử P5:** gallery 4 theme; `monochrome` phải phân biệt được 3 bậc tiêu đề chỉ bằng cỡ chữ; tương phản xanh; số trang ghi lại (dự kiến tăng 3 đến 6%).

**Cổng P5:** thẻ `v1.3-rc1`.

**Rủi ro:** tăng cỡ chữ làm một số hộp tràn; dùng `Needspace` hiện có và kiểm tra `Overfull` toàn bộ ma trận.

---

## 9. P6 — Theme theo vai trò và hệ thống hình (R2-2.2, 3.4, mục 6 của review)

### T6.1. Màu theo vai trò (D6)

Thêm tên vai trò làm tên gốc, tên cũ làm bí danh (`\colorlet{smPrimary}{smRolePrimary}`):

| Vai trò | Tên cũ | Dùng cho |
|---|---|---|
| `smRolePrimary` | `smPrimary` | cấu trúc, tiêu đề, điểm cộng |
| `smRoleSuccess` (+ `smRoleSuccessText`) | `smAnswer` | đáp án, đúng, đồng biến |
| `smRoleDanger` | `smScore` | sai, điểm trừ, nghịch biến, lỗi |
| `smRoleAccent` (+ `smRoleAccentText`) | `smHack` | mẹo, nhấn mạnh |
| `smRoleInfo` | **mới** (`RGB 33,100,170`) | ghi chú trung tính, giai đoạn 1 |

Mỗi theme định nghĩa bảng vai trò. `zkai` giữ `smRoleSuccess` là **xanh lục tối** thay vì vàng gold (trả lại nghĩa "xanh = đúng", ngoại lệ ghi rõ nếu D1 giữ nguyên diện mạo `zkai`).

### T6.2. Style TikZ chuẩn cho hình

- `sm axis` (nét 0,75 pt, mũi tên `Stealth` 5 pt), `sm curve inc/dec` (1,25 pt, màu thành công/nguy hiểm, nét đứt khi `monochrome`), `sm point`, `sm label` (`\smF@caption`).
- `\smaxes`, `\smplot`, `\smhl`, `\smnote` viết lại trên các style này; người dùng tùy biến bằng `\tikzset{sm curve inc/.append style=...}`.
- Giữ chữ ký lệnh cũ; ảnh hình đổi nhẹ (1,5 pt → 1,25 pt).

### T6.3. Kích thước hình chuẩn

`\smimmini[small|medium|wide]` = cột hình 0,40 / 0,46 / toàn rộng; giá trị số cũ vẫn dùng được.

### T6.4. Kiểm thử P6

`contrast.py` mở rộng đọc tên vai trò; test `pos_roles.tex` kiểm tra bí danh cũ vẫn trả về cùng giá trị với vai trò; gallery 4 theme; `\smsetcolor` vẫn ghi đè được cả tên cũ lẫn tên vai trò.

**Cổng P6:** mọi tài liệu cũ (dùng `smPrimary`...) biên dịch nguyên vẹn; thẻ `v1.3-rc2`.

---

## 10. P7 — Đóng gói và tài liệu

| Mã | Tác vụ | Chi tiết |
|---|---|---|
| T7.1 | Tài liệu | Cập nhật `vnsolmanual-doc.tex` và `api/SOLUTION_MANUAL_DOCS.md`: token và `\smsettoken`, thang cỡ chữ, vai trò màu, breadcrumb, bookmark, `\smtableofexams`, `look=classic`, tùy chọn mới. Thêm mục **Hướng dẫn thiết kế**: quy tắc dùng 3 kiểu container, khi nào dùng màu nào |
| T7.2 | Bảng so sánh v1.2 / v1.3 | Ghi vào `CHANGELOG.md` kèm ảnh trước/sau của 5 trang review (đặt trong `tests/ui-baseline/` và `tests/ui-after/`) |
| T7.3 | Test | Bổ sung `pos_toc`, `pos_bookmarks`, `pos_breadcrumb`, `pos_roles`, `neg_token_key`; đưa `contrast.py` vào `README` như bước kiểm thử chuẩn |
| T7.4 | Đo lại hiệu năng | `tests/perf.py 10 50 100`; chấp nhận nếu giây/đề tăng ≤ 15% so với 2,2 đến 3,4 giây (bookmark và breadcrumb thêm việc) |
| T7.5 | Viết lại review 02 phần kết quả | Tệp `reviews/03_<ngày>_<giờ>_danh-gia-lai-ui-ux-sau-glowup.md`: chạy lại cùng khung audit, so điểm trước/sau và token trước/sau |
| T7.6 | Phát hành | `v1.3`, cập nhật `\ProvidesPackage`, thẻ git |

**Cổng P7:** `run.ps1`, `run-neg.ps1`, `l3build check`, `qr_test.py`, `contrast.py`, `tokens.ps1` đều xanh; review 03 hoàn tất.

---

## 11. Ánh xạ vấn đề review 02 sang tác vụ

| Vấn đề trong review 02 | Mức | Tác vụ |
|---|---|---|
| 1. Blink Test: quá nhiều ngôn ngữ trang trí | Cao | P2 (token), P3 (ba kiểu container), T3.8 |
| 2.1 Typography: không có thang, thiếu H2, nhãn nhỏ | Cao | T2.4, P5 (T5.1 đến T5.5) |
| 2.2 Màu: 3 cặp trượt WCAG, ngữ nghĩa bị dịch nghĩa giữa theme | Cao | T1.1, P6 (T6.1) |
| 2.3 Không theo lưới, nhóm không rõ, tổng điểm lẻ loi | Cao | T2.1 đến T2.3, T3.3, T1.2 |
| 2.4 Chiều sâu: 9 độ dày viền, 9 tint, affordance liên kết | Trung bình | T2.2, T2.3, T4.4 |
| 3.1 Mười một bán kính | Cao | T2.2 |
| 3.2 Điểm cộng đỏ, tổng điểm trùng lặp | Cao | T1.2 |
| 3.3 `smfasttip` thanh nâu đặc | Trung bình | T3.1 |
| 3.4 Chú thích hình đè dữ liệu | Trung bình | T3.4, T6.2, T6.3 |
| 3.5 `smtrap` quá nhiều lớp | Trung bình | T3.2 |
| 3.6 Phím Casio nội dòng sai tỉ lệ | Trung bình | T3.5 |
| 3.7 Nền `smBg` gần như vô hình | Trung bình | T3.3 |
| 3.8 Đen thuần | Thấp | T1.3 |
| 3.9 Header/footer quá nhiều | Trung bình | T1.4, T4.3 |
| 3.10 Thiếu điều hướng (bookmark, mục lục) | Cao | T4.1, T4.2 |
| 4. Trạng thái liên kết, in máy văn phòng | Trung bình | T4.4 (và ghi giới hạn PDF vào tài liệu) |
| 5. Nợ token đo bằng số | Cao | T0.4, T2.x, đích đo ở T2.6 |
| 6. Roadmap Phase 1 (12 việc) | – | 1→T1.1, 2→T1.2, 3→T2.2, 4→T2.2, 5→T3.1, 6→T3.2, 7→T3.3, 8→D2 và T5.1, 9→T3.4, 10→T4.4, 11→T4.1, 12→T1.3 |
| 6. Roadmap Phase 2 (8 việc) | – | 1→P2, 2→T3.8 và T3.x, 3→P6, 4→T5.2, 5→P4, 6→T6.2 và T6.3, 7→T0.2 và T0.3, 8→T6.1 |

Hai việc review 02 đề xuất nhưng kế hoạch này **không làm mặc định**: (1) đổi chữ thân bài sang `\color{black!92}` (chỉ làm tùy chọn `bodycolor=ink`); (2) giãn chữ tự động cho chữ viết hoa (phụ thuộc `microtype`, chỉ làm nếu D1 cho phép thêm phụ thuộc).

---

## 12. Chiến lược kiểm thử chung

| Lớp | Công cụ | Dùng khi |
|---|---|---|
| Hành vi và lỗi | `tests/run.ps1`, `run-neg.ps1`, `l3build check` | Mọi commit; **không được đỏ** |
| Tương phản | `tests/contrast.py` | Mọi thay đổi màu; cổng bắt buộc từ P1 |
| Token | `tests/tokens.ps1` | Sau P2 đến P6; có đích đo |
| Thị giác | `tests/gallery.ps1` + duyệt mắt + `visual.ps1 -Approve` | Từ P1; thay cho "giống hệt" |
| Điều hướng | `pypdf` (outline), `pdftotext` (đầu trang) | P4 |
| QR, hiệu năng | `qr_test.py`, `perf.py` | P7 |

Quy trình mỗi bước: sửa → `run.ps1` → `run-neg.ps1` → `contrast.py` (nếu đổi màu) → gallery → duyệt → `visual.ps1 -Approve "<lý do>"` → commit.

---

## 13. Rủi ro tổng thể

| Rủi ro | Khả năng | Tác động | Đối phó |
|---|---|---|---|
| Đổi diện mạo làm người dùng cũ khó chịu | TB | TB | `look=classic` (D3); bảng so sánh trước/sau trong CHANGELOG |
| Mất ngữ nghĩa khi gom màu/tint (ví dụ điểm cộng navy trùng cấu trúc) | TB | TB | Duyệt gallery; kiểm tra bản `monochrome`; D8 ghi nhận quyết định |
| Gom token làm lệch căn chỉnh (ô đáp án, chip, huy hiệu) | Cao | Thấp | Đổi từng loại token, mỗi loại một commit; so ảnh cạnh nhau |
| `\pdfbookmark`/breadcrumb gây cảnh báo hyperref hoặc `\marks` | TB | TB | Test `pos_bookmarks`, `pos_breadcrumb` trên pdflatex và lualatex; kiểm `pdfTeX warning` = 0 |
| Cỡ chữ tăng làm đẩy trang, `Overfull` | Cao | Thấp | `Needspace` sẵn có; ma trận 8 cấu hình, đích "0 Overfull" |
| Nhiều thay đổi cùng lúc khó truy vết | Cao | Cao | Quy tắc 2 (một họ vấn đề mỗi giai đoạn), thẻ git sau mỗi giai đoạn |
| Phạm vi lan rộng (P3 và P5 rất dễ phình) | Cao | TB | Cổng giai đoạn bắt buộc; phát hành `v1.3` ngay sau P2 nếu cần |
| Phụ thuộc mới (`microtype`) | Thấp | Thấp | Chỉ thêm tùy chọn, không bắt buộc |

---

## 14. Điểm phát hành

| Phiên bản | Sau giai đoạn | Nội dung chính |
|---|---|---|
| `v1.3-alpha1` | P1 | Sửa tương phản, tách điểm cộng/trừ, bỏ đen thuần |
| `v1.3-alpha2` | P2 | Hệ token, đích đo `tokens.ps1` |
| `v1.3` (khuyến nghị phát hành sớm) | P1 + P2 | Sửa lỗi nhìn thấy ngay và nền token; rủi ro thấp |
| `v1.3-beta1` | P3 | Thiết kế lại các thành phần |
| `v1.3-beta2` | P4 | Bookmark, mục lục, breadcrumb, dấu hiệu bấm được |
| `v1.3-rc1` | P5 | Thang cỡ chữ và bậc H2 |
| `v1.4` | P6 + P7 | Màu theo vai trò, hệ thống hình, tài liệu, review 03 |

---

## 15. Việc đầu tiên nên làm nếu bắt đầu ngay

1. Chốt D1 đến D8 (hoặc dùng mặc định) và ghi vào `plans/02-decisions.md` (T0.6).
2. T0.1 đến T0.4: điểm mốc, `contrast.py`, gallery, `tokens.ps1`; xác nhận `contrast.py` báo đúng 3 cặp trượt của review.
3. T1.1 và T1.2 (sửa tương phản và tách điểm cộng/trừ): hai thay đổi nhỏ, rủi ro thấp, đổi nhận thức rõ nhất.
4. Quyết định có phát hành `v1.3` sau P2 hay đi hết P7 mới phát hành.

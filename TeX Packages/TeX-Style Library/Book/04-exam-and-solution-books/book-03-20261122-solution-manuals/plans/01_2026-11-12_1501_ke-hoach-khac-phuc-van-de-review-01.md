# Kế hoạch khắc phục các vấn đề nêu trong review 01

| Mục | Giá trị |
|---|---|
| Số thứ tự kế hoạch | 01 |
| Thời điểm lập | 2026-11-12 15:01 |
| Căn cứ | [reviews/01_2026-11-12_1453_danh-gia-toan-dien-vnsolmanual-sty.md](../reviews/01_2026-11-12_1453_danh-gia-toan-dien-vnsolmanual-sty.md) |
| Đối tượng | `vnsolmanual.sty`, `demo_vnsolmanual.tex` |
| Trạng thái | Chưa thực hiện. Đây là kế hoạch, chưa sửa mã. |

Ký hiệu mã vấn đề: `R-3.1` nghĩa là mục 3.1 của review 01. Số dòng trích theo phiên bản `v1.0 2026/11/03` hiện tại và sẽ lệch sau mỗi giai đoạn, nên mỗi tác vụ nêu thêm tên macro để tìm lại.

---

## 0. Nguyên tắc thực hiện

1. **Làm trên bản sao có kiểm soát phiên bản.** Thư mục hiện không phải kho git. Việc đầu tiên (T0.1) là `git init` và commit bản gốc, để mỗi giai đoạn có điểm quay lui.
2. **Mỗi giai đoạn kết thúc bằng một lần chạy ma trận kiểm thử** (mục 2) và so với đường cơ sở. Không chuyển giai đoạn khi còn lỗi mới.
3. **Không thay đổi cú pháp công khai** của các lệnh và môi trường trong demo, trừ khi ghi rõ trong CHANGELOG. Các thay đổi chỉ thêm, hoặc chỉ biến lỗi im lặng thành cảnh báo, thì không phá vỡ tài liệu đã soạn.
4. **Thứ tự: đo trước, sửa sau.** Giai đoạn 0 dựng hạ tầng kiểm thử, rồi mới đụng vào mã.
5. **Quyết định cần người dùng** được gom ở mục 1. Kế hoạch ghi rõ phương án mặc định nếu không có ý kiến.

---

## 1. Quyết định cần chốt trước khi bắt đầu

| # | Câu hỏi | Phương án mặc định (nếu không có ý kiến) | Ảnh hưởng |
|---|---|---|---|
| D1 | Engine chính là pdflatex hay lualatex? | **Giữ pdflatex làm chính**, sửa phông bằng phông Times có T5 (T1.2). lualatex vẫn là engine phụ. | Quyết định hướng sửa R-3.1 và R-3.8 |
| D2 | Phông thân bài mong muốn? | Times-like (đúng ý đồ ghi trong tệp) | R-3.1 |
| D3 | Chấp nhận các giá trị Đ/S nào? | `Đ đ D d T t 1` là Đúng; `S s F f N n 0` là Sai; giá trị khác báo lỗi | R-3.3 |
| D4 | Giá trị Đ/S không hợp lệ: cảnh báo hay lỗi? | `\PackageError` (dừng biên dịch), vì đáp án sai là lỗi xuất bản | R-3.3 |
| D5 | Có tách gói thành `.cls` + `.sty` không? | **Hoãn** đến giai đoạn 5; trước mắt chỉ ghi rõ trong tài liệu | R-3.5 |
| D6 | Giấy phép? | LPPL 1.3c (chuẩn của hệ sinh thái LaTeX) | R-3.11 |
| D7 | Gói có hỗ trợ `externalize` TikZ không? | Không, chỉ đo hiệu năng ở giai đoạn 5 | R-3.7 |

Thay đổi đáng chú ý nhất theo D3/D4: hiện mọi giá trị lạ đều thành "Đúng". Sau khi sửa, tài liệu nào đang gõ giá trị lạ sẽ dừng biên dịch. Đây là hành vi cố ý.

---

## 2. Hạ tầng kiểm thử (dùng cho mọi giai đoạn)

### 2.1. Ma trận biên dịch chuẩn

Mỗi lần chạy, biên dịch `demo_vnsolmanual.tex` hai lượt với các tổ hợp sau và ghi: số lỗi, số cảnh báo (phân loại), số trang, thời gian.

| Engine | Theme | Style |
|---|---|---|
| pdflatex | aops | full |
| pdflatex | aops | compact |
| pdflatex | zkai | rubriconly |
| pdflatex | monochrome | full |
| pdflatex | cambridge | full |
| lualatex | cambridge | full |
| xelatex | aops | full |

### 2.2. Đường cơ sở (đo ngày 2026-11-12, TeX Live 2025)

| Cấu hình | Trang | Lỗi | Cảnh báo |
|---|---|---|---|
| pdflatex aops full | 23 | 0 | 5 |
| pdflatex aops compact | 18 | 0 | 5 |
| pdflatex zkai rubriconly | 20 | 0 | 4 |
| pdflatex monochrome full | 23 | 0 | 4 |
| lualatex cambridge full | 24 | 0 | 10 |
| xelatex aops full | 24 | 0 | 10 |

### 2.3. Kiểm tra tự động bổ sung

1. **Phông:** `pdffonts` trên PDF pdflatex. Tiêu chí đạt: không còn họ `VNR*` trong văn bản thân bài khi đã dùng phông Times; không có dòng `Font shape ... undefined` trong log.
2. **Đầu vào xấu:** bộ tệp `tests/neg_*.tex`, mỗi tệp chứa đúng một lỗi cố ý (xem bảng ở T2). Tiêu chí đạt: log chứa đúng thông báo mong đợi.
3. **Hồi quy hình ảnh:** chuyển trang PDF sang PNG (`pdftoppm`) và so sánh với bản chuẩn; chỉ dùng để phát hiện thay đổi ngoài ý muốn, người duyệt bằng mắt quyết định cuối.
4. **Đối chiếu số liệu trong tài liệu:** sau mỗi lần đổi, tính lại tỉ lệ tiết kiệm trang để sửa bảng tra cứu trong demo (T1.5).

Sản phẩm của giai đoạn 0 là một script `tests/run.ps1` (hoặc `l3build` ở giai đoạn 5) chạy toàn bộ mục trên và in bảng kết quả.

---

## 3. Tổng quan giai đoạn

| GĐ | Tên | Mục tiêu | Vấn đề giải quyết | Ước lượng |
|---|---|---|---|---|
| 0 | Chuẩn bị | Kiểm soát phiên bản, đường cơ sở, bộ test | Nền cho mọi bước | 0,5 ngày |
| 1 | Sửa nhanh, rủi ro thấp | Phông, siêu dữ liệu, tài liệu, số liệu sai | R-3.1, R-3.11 (một phần), R-2 | 1 đến 1,5 ngày |
| 2 | Chống lỗi im lặng | Kiểm tra đầu vào, đối chiếu đáp án | R-3.3, R-3.4 | 1,5 đến 2 ngày |
| 3 | Hợp nhất mã | Xóa mã chết, một định nghĩa mỗi lệnh, bỏ phụ thuộc nội bộ | R-3.2 | 2 đến 3 ngày |
| 4 | API và tính năng | Tùy biến công khai, `\smbbt`, cỡ chữ, tiếp cận | R-3.5, R-3.6, R-3.9, R-3.10 | 3 đến 4 ngày |
| 5 | Đóng gói và dài hạn | Test tự động, tài liệu, cấu trúc cls/sty, hiệu năng | R-3.7, R-3.8, R-3.11, R-5.3 | 3 đến 5 ngày |

Ước lượng là thời gian làm việc tập trung cho một người, chưa gồm thời gian chờ quyết định. Giai đoạn 1 và 2 mang lại phần lớn giá trị và nên làm trước, có thể phát hành ngay thành `v1.1`.

---

## 4. Giai đoạn 0: Chuẩn bị

**Mục tiêu:** có điểm quay lui và công cụ đo trước khi sửa.

| Mã | Tác vụ | Chi tiết | Tiêu chí hoàn thành |
|---|---|---|---|
| T0.1 | Khởi tạo git | `git init`, commit `vnsolmanual.sty`, `demo_vnsolmanual.tex`, `reviews/`, `plans/`. Thêm `.gitignore` cho `*.aux *.log *.out *.pdf` trong thư mục build (giữ lại PDF mẫu nếu muốn). Gắn thẻ `v1.0-baseline`. | `git log` có commit gốc và thẻ |
| T0.2 | Dựng script kiểm thử | Viết `tests/run.ps1`: sao chép nguồn sang thư mục build tạm, chạy ma trận 2.1 hai lượt mỗi cấu hình, thu số lỗi, số cảnh báo, số trang, thời gian, in bảng. | Chạy lại được đường cơ sở 2.2 với kết quả trùng |
| T0.3 | Lưu đường cơ sở | Lưu bảng kết quả vào `tests/baseline.md`; lưu PDF cơ sở của 2 cấu hình (aops full, monochrome full) làm ảnh chuẩn. | Tệp có trong repo |
| T0.4 | Tạo khung bộ test âm | Thư mục `tests/neg/` với một tệp mỗi lỗi ở T2 (để trống nội dung mong đợi, điền khi làm T2). | Thư mục tồn tại |

**Cổng chuyển giai đoạn:** script chạy xanh trên bản gốc.

---

## 5. Giai đoạn 1: Sửa nhanh, rủi ro thấp

### T1.1. Sửa phông thân bài (R-3.1) [Cao]

**Vấn đề:** `newtxtext` không có tệp `.fd` cho mã hóa T5, nên chữ thân bài rơi về `T5/cmr` (VNR) còn toán là Times.

**Thực hiện (theo quyết định D1 = pdflatex):**

1. **Khảo sát (nửa giờ).** Trên TeX Live 2025, kiểm tra bằng `kpsewhich` các tệp: `t5ptm.fd` (Times qua psnfss/vntex), `t5qtm.fd` (TeX Gyre Termes), `t5lmr.fd`, `t5cmr.fd`. Ghi lại tệp nào tồn tại, và liệu `newtxmath` còn dùng được với họ chữ thân bài đã chọn (`newtxmath` có thể nạp riêng, không cần `newtxtext`).
2. **Chọn phương án theo kết quả khảo sát**, theo thứ tự ưu tiên:
   - (a) Họ chữ Times có T5 (`t5ptm.fd` hoặc `t5qtm.fd`) cho chữ thân bài, kèm `newtxmath` (tùy chọn `[timesmath]`/`[libertine]` không áp dụng; dùng cấu hình mặc định hoặc `[upright]` tùy so sánh). Đặt `\renewcommand{\rmdefault}` tương ứng sau khi nạp `fontenc`.
   - (b) Nếu không có Times T5: dùng `lmodern` cho chữ và toán (nhất quán, không phải Times), đổi comment đầu tệp cho đúng.
3. **Sửa logic chọn phông** (dòng 44 đến 54, nhánh `\else` của `\ifsm@unicode`): chỉ nạp `newtxtext` khi `\IfFileExists{\sm@enc ntxtlf.fd}` (nếu T5 không có thì bỏ qua), ngược lại dùng phương án (a)/(b) và `\PackageWarning` rõ lý do.
4. **Giữ nguyên** Sans (Nimbus Sans Vn) và Mono (Nimbus Mono Vn) vì `pdffonts` cho thấy chúng đã đúng.
5. **Kiểm tra bằng mắt:** in 1 trang có cả chữ và công thức, so sánh độ đậm và chiều cao chữ x giữa chữ thường và công thức (ví dụ trang lời giải câu 1).

**Tiêu chí hoàn thành:**

- Log pdflatex không còn `Font shape T5/ntxtlf ... undefined`.
- `pdffonts` không còn `VNR10/12/8` cho chữ thân bài (nếu chọn (a)); hoặc toàn bộ là họ `LM`/`VNR` nhất quán (nếu chọn (b)) và toán cùng họ.
- Số trang và ma trận 2.1 không có lỗi mới. Số trang có thể đổi nhẹ do độ rộng phông; ghi lại.

**Rủi ro:** độ rộng chữ đổi làm hộp tràn lề (`Overfull`) hoặc tiêu đề huy hiệu lệch. Đối phó: xem log `Overfull` sau khi đổi và xem lại 6 trang có hộp dày nhất (câu 8, 9, 10, 11 và trang cuối).

### T1.2. Sửa nhánh unicode cho nhất quán (R-3.8) [Thấp]

1. Nạp `unicode-math` khi có (`\IfFileExists{unicode-math.sty}`) và chọn phông toán cùng họ với `\setmainfont` (ví dụ TeX Gyre Termes Math khi chính là Termes; ngược lại `Latin Modern Math` đi cùng Latin Modern).
2. Thay thế `Liberation Serif` bằng phông có sẵn trong TeX Live (TeX Gyre Termes) làm lựa chọn đầu để giảm phụ thuộc vào phông hệ điều hành.
3. Kiểm tra các glyph `∫ ⇔ ² √` hiển thị trong phông sans/mono được chọn; nếu thiếu, khai báo phông dự phòng bằng `\newfontfamily\smsymfont` chỉ dùng cho nhãn phím.

**Tiêu chí:** lualatex và xelatex không còn cảnh báo `OML/cmm size not available`; chữ và toán cùng họ trong ảnh PDF.

### T1.3. Cập nhật siêu dữ liệu gói (R-3.11) [Trung bình]

1. Đổi tiêu đề đầu tệp từ "BƯỚC 1/5" thành mô tả đúng: "Vietnamese Master Solution Manual", liệt kê các thành phần hiện có.
2. Đổi `\ProvidesPackage{vnsolmanual}[2026/11/12 v1.1 ...]` theo ngày phát hành thực.
3. Sửa danh sách "Các gói cần có" cho đầy đủ (thêm `needspace`, `hyperref`, `graphicx`, `etoolbox`, `unicode-math` khi dùng).
4. Tạo `CHANGELOG.md` với mục `v1.0` (gốc) và `v1.1` (điền dần).

### T1.4. Sửa chuỗi cứng và thông báo (R-3.5, R-3.11) [Thấp]

1. Đưa chuỗi cứng *"Trọng số thời gian mỗi câu: ..."* (dòng ~1740) vào macro `\smtxt@exweights`, tham số hóa tên bốn mức qua `\smtxt@lvNB` v.v.
2. Đưa `pdftitle` thành `\smtxt@pdftitle` hoặc để tùy chọn gói `pdftitle=`.
3. Đưa nhãn `Math` của LCD thành `\smtxt@lcdlabel`.
4. Viết lại các `\PackageWarning` và `\PackageError` có dấu tiếng Việt (nhận cả tiếng Việt UTF-8 trong log) hoặc song ngữ.

### T1.5. Sửa số liệu và mô tả sai trong demo (R-2, R-3.11) [Thấp]

1. Dòng `style=compact` trong bảng tra cứu: thay "khoảng 28%" bằng giá trị đo được sau T1.1 (hiện 21,7%, vì giảm 23 xuống 18 trang). Tốt hơn: ghi "khoảng 20 đến 25% tùy nội dung".
2. Dòng `labels`: sửa câu "Mọi nhãn cố định đều là macro" cho khớp thực tế sau T1.4, và thêm hướng dẫn `\makeatletter` nếu API công khai (T4.1) chưa làm.
3. Thêm một dòng ghi chú "biên dịch ít nhất 2 lượt" vào bảng tra cứu (cho liên kết, tab lề).

**Cổng chuyển giai đoạn 1:** ma trận 2.1 xanh; T1.1 đạt tiêu chí `pdffonts`; commit và gắn thẻ `v1.1-alpha1`.

---

## 6. Giai đoạn 2: Chống lỗi im lặng

Tất cả tác vụ đều **chỉ thêm kiểm tra**, không đổi hình thức đầu ra khi đầu vào hợp lệ.

### T2.1. Kiểm tra giá trị Đ/S (R-3.3) [Cao]

**Vị trí:** `\sm@tfif`, `\sm@tfchk`, `\sm@tfnorm` (dòng ~304 đến 309).

1. Viết lại `\sm@tfchk` thành so khớp hai tập tường minh theo D3. Giá trị đầu tiên (token) được phân loại thành `đúng`, `sai`, hoặc `lạ`.
2. Với `lạ`: gọi `\PackageError{vnsolmanual}{Gia tri Dung/Sai khong hop le: `#1'}{Dung D, T hoac 1 cho Dung; S, F hoac 0 cho Sai}` (D4).
3. Lưu ý mã hóa UTF-8: `Đ` đến từ `inputenc` thành macro/hai byte. Phải kiểm tra bằng `\detokenize` (hiện làm vậy) và **thử riêng trên pdflatex lẫn lualatex**, vì `Đ` và `đ` đại diện khác nhau ở hai nhánh.
4. Đưa cả `\sm@tfnorm` vào chỗ duy nhất; `\smkeytf`, `\smfinaltf` và `\smtfitem` đều đi qua đó.

**Kiểm thử:** `tests/neg/tf_bad.tex` (giá trị `X`), `tf_ok.tex` (`Đ đ D S s 0 1 T F`).

### T2.2. Kiểm tra độ dài đáp số TLN (R-3.3) [Cao]

**Vị trí:** `\smkeysaq`, `\sm@saqparse` (dòng ~358, 378), và `\sm@fsaqparse`, `\smfinalsaq`.

1. Trước khi phân tích, đếm số token của tham số (dùng `\detokenize` rồi đếm bằng vòng lặp `\foreach` hoặc `\ifx` theo vị trí).
2. Nếu số ký tự vượt 4, gọi `\PackageWarning` kèm giá trị và số câu; đồng thời hiển thị 4 ký tự đầu như cũ.
3. Nếu rỗng, cảnh báo.
4. Dùng chung một macro `\sm@checksaq{#1}` cho cả ma trận nhanh và hộp chốt.

### T2.3. Kiểm tra mức độ, số ý, thẻ chiến lược (R-3.3) [Trung bình]

| Mục | Vị trí | Hành động |
|---|---|---|
| `mucdo` lạ | `\sm@setlevel` | Cảnh báo, giữ mặc định TH |
| `smtfitem` > 4 | `\smtfitem` | `\PackageError` (ô tràn lề, không dùng được) |
| `smtfsolution` < 4 ý | `\sm@tfsummary` | `\PackageWarning` (chỉ cảnh báo, vì có thể cố ý) |
| `smstrategy` thứ 4 trở đi | `\smstrategy` | `\PackageWarning` + bỏ qua |
| Số câu không phải số nguyên | `smsolution` đầu | `\PackageError` thân thiện thay vì lỗi `\numexpr` |
| Thiếu `phan` | `smsolution` | `\PackageWarning` nói rõ liên kết ô đáp án sẽ không hoạt động |
| `smexamreport` tổng 0 | môi trường | `\PackageError` yêu cầu khai `nb, th, vd, vdc` |
| `\smbbt` danh sách lệch nhau | `\smbbt` | Kiểm tra: `#3` có `n-1` phần tử, `#4` có `n`; n >= 2; `\PackageError` nếu sai |
| Thiếu `\smheader` trước `smquickkey` | `\sm@curexam` rỗng | `\PackageWarning` |

Mỗi dòng của bảng có một tệp trong `tests/neg/` và một thông báo chuẩn hóa dạng `[Mã] mô tả; cách sửa`.

### T2.4. Đối chiếu đáp án giữa ma trận nhanh và hộp chốt (R-3.4) [Cao]

**Thiết kế:**

1. Trong mỗi `\smfinalmcq`, `\smfinaltf`, `\smfinalsaq`: ghi vào `.aux` một bản ghi `\sm@regans{<đề>}{<phần>-<số>}{<giá trị chuẩn hóa>}`. Phần và số lấy từ `\sm@phan` và số câu hiện tại của `smsolution` (cần lưu `\sm@qnumraw`).
2. Trong mỗi `\smkeymcq`, `\smkeytf`, `\smkeysaq`: ở lượt 2, tra bản ghi cùng khóa. Nếu có và khác giá trị đã nhập thì `\PackageWarning{... Cau X phan Y: ma tran ghi A, loi giai ghi B}`.
3. Chuẩn hóa so sánh: TN so chữ cái; Đ/S so bốn ký hiệu đã chuẩn hóa bởi `\sm@tfnorm`; TLN so chuỗi sau khi bỏ khoảng trắng.
4. Nếu câu có trong ma trận nhưng không có lời giải và liên kết đang bật, cảnh báo ở lượt 2 (khác với trường hợp `\smlinksoff`, không cảnh báo).
5. **Giai đoạn mở rộng, tùy chọn:** khi không có `\smkey*`, tự sinh ô từ `.aux` (lệnh `\smautokey`). Đề xuất để sau T2.4 ổn định, vì cần thay đổi hành vi hiển thị.

**Kiểm thử:** `tests/neg/ans_mismatch.tex` có một câu lệch cố ý; kiểm tra log báo đúng câu đó. Chạy trên demo chuẩn: không có cảnh báo.

**Rủi ro:** `\smtfitem` lưu giá trị theo từng ý trong `smtfsolution` thay vì `\smfinaltf`; với câu dùng `smtfsolution`, bản ghi đáp án phải sinh từ bốn ý chứ không phải từ `\smfinaltf`. Cần xử lý cả hai đường vào.

### T2.5. Kiểm tra mã đề, URL (R-3.7) [Thấp]

1. Cảnh báo nếu mã đề chứa ký tự ngoài `[A-Za-z0-9]`.
2. Cảnh báo nếu hai `\smheader` có cùng mã (đích `hypertarget` trùng).
3. Ghi vào bộ test: URL có `%20`, `&`, `#`, `_` (xem T5.5).

**Cổng chuyển giai đoạn 2:** toàn bộ `tests/neg/*` cho kết quả mong đợi; ma trận 2.1 xanh và demo không phát sinh cảnh báo mới; commit và thẻ `v1.1-beta1`.

---

## 7. Giai đoạn 3: Hợp nhất mã (R-3.2)

Rủi ro cao nhất về hồi quy, nên chỉ làm sau khi có bộ test ở giai đoạn 0 và 2. Làm theo từng bước nhỏ, mỗi bước một commit và một lần chạy ma trận.

### T3.1. Lập bản đồ định nghĩa trùng

Lập bảng tất cả lệnh được định nghĩa nhiều lần, bản nào đang sống, ai gọi bản cũ:

| Đối tượng | Bản sống | Bản chết cần xóa | Người gọi bản cũ |
|---|---|---|---|
| `smsolution` | Dòng ~1971 (bản 3) | Bản 1 (~441) | Không |
| `smsolution` bản 2 (~1613) | Chỉ còn sống qua `\sm@flatinner` (compact) | Có thể giữ làm thân của compact (xem T3.3) | `compact` |
| `smquickkey` | ~1580 | ~261 | Không |
| `\sm@tfsummary` | ~1092 | ~1020 | Không |
| `\sm@refresh` | ~2018 | ~126 | Không |
| `\smscore`, `\smtotalscore` | ~2004, ~2005 | ~679, ~685 | Không |
| Tiêu đề câu hỏi | `\sm@solhead` | Hai bản chép tay trong bản 1, 2 | Không |

Xác nhận từng mục bằng tìm kiếm (`\sm@orig@`, `\let\sm@...`) trước khi xóa.

### T3.2. Xóa mã chết, gộp định nghĩa

1. Xóa các bản chết ở bảng T3.1, từng mục một. Mỗi mục: xóa, chạy ma trận, so ảnh PDF với bản chuẩn.
2. Với các lệnh được "bọc" (`\smheader`, `\smkeymcq/tf/saq`, `\smbbt`): gộp thân bản gốc và bản bọc thành một định nghĩa. `\sm@orig@...` biến mất.
3. Dùng `\NewDocumentCommand` / `\NewDocumentEnvironment` cho các lệnh có tham số tùy chọn để bỏ thủ thuật `\csname\string\smsolution\endcsname` và `\csname\string\smbbt\endcsname`.
4. Sửa các chú thích "Toàn bộ mã của các bước trước được giữ nguyên" và "ghi đè" cho khớp thực tế.
5. Đổi tên các phần theo chức năng thay vì theo bước: "Phần 1. Khởi tạo", "Phần 2. Trang và header", v.v.

**Tiêu chí:** số dòng giảm khoảng 150; ảnh PDF của mọi cấu hình trong ma trận không đổi (hoặc chỉ đổi do T1.1).

### T3.3. Bỏ phụ thuộc nội bộ của tcolorbox (R-3.2)

**Vấn đề 1: `compact` ghi đè phím tcolorbox qua `\kvtcb@top`... (dòng ~1873 đến 1892).**

1. Thay bằng hệ số khoảng cách của chính gói: `\newcommand{\smspacescale}{1}` và macro `\sm@sp{#1}` tính `\dimexpr(#1)*\smspacescale\relax`. Trong `compact`, đặt `\smspacescale` thành `0.5`.
2. Mọi tham số `top=`, `bottom=`, `toptitle=`, `bottomtitle=`, `before skip=`, `after skip=` trong gói viết qua `\sm@sp{...}`. Việc này cần một lượt thay thế hàng loạt có kiểm soát: dùng tìm và thay có xem xét, rồi so ảnh PDF của cấu hình `aops full` phải **giống hệt** bản trước (hệ số bằng 1).
3. Xóa khối `\tcbset{top/.code=...}`.

**Vấn đề 2: `breakable@false` (dòng ~1988).**

1. Dùng cách công khai của tcolorbox: đặt `unbreakable` bằng phím `breakable=false` trong từng hộp con thông qua một style của gói, ví dụ `\tcbset{sm inner/.style={...,unbreakable}}`, rồi áp `sm inner` cho các hộp được lồng trong `smsolution`.
2. Nếu có hộp con được gọi trực tiếp ở ngoài `smsolution` (vẫn cho phép ngắt), dùng cờ `\ifsm@insol` để chọn style.

**Vấn đề 3: `\csname\string\smsolution\endcsname`.** Đã giải quyết ở T3.2 bước 3.

**Tiêu chí:** `grep` không còn `kvtcb@`, `tcb@`, `breakable@false`, `\\smsolution` trong `.sty`. Ảnh PDF `aops full` trùng bản trước T3.3; ảnh `compact` không đổi quá mức chấp nhận (khác biệt nhỏ do làm tròn là chấp nhận được; ghi lại).

### T3.4. Bỏ bản chép của tiêu đề câu hỏi

Chỉ giữ `\sm@solhead` và `\sm@solheadcont`, và gộp phần chung (huy hiệu câu, chip phần, sao, dạng) vào một macro `\sm@solbadges` được cả hai dùng.

### T3.5. Chuẩn hóa tiền tố và thứ tự nạp

1. Nạp tất cả `\RequirePackage` ở đầu tệp theo một thứ tự cố định (ghi chú lý do), `hyperref` vẫn nạp cuối.
2. Bảo đảm mọi cờ boolean khai báo ở chỗ tập trung.
3. Đối chiếu danh sách tên công khai với bảng tra cứu trong demo; thêm lệnh thiếu, xóa lệnh không còn.

**Cổng chuyển giai đoạn 3:** ma trận xanh; ảnh `aops full` không đổi so với trước giai đoạn 3; không còn phụ thuộc nội bộ; commit và thẻ `v1.1-rc1`.

---

## 8. Giai đoạn 4: API và tính năng

### T4.1. API tùy biến công khai (R-3.5) [Trung bình]

1. `\smsettext{<khóa>}{<giá trị>}`: ánh xạ khóa (`trap`, `extend`, `quickkey`, `code`, ...) sang macro `\smtxt@<khóa>`. Báo lỗi khi khóa không tồn tại. Liệt kê khóa hợp lệ trong tài liệu.
2. `\smsetcolor{<tên>}{<mô hình>}{<giá trị>}`: đặt màu **sau** khi theme áp dụng. Cơ chế: lưu vào danh sách `\sm@coloroverrides` và chạy ngay sau `\sm@applytheme` trong `\AtBeginDocument`. Giải quyết việc theme ghi đè màu người dùng.
3. Cho phép truyền khóa vào `\smsetup`: `hyperref={colorlinks}`, `geometry={...}`, `pdftitle=`. Hoãn nạp `hyperref` và `geometry` về `\AtBeginDocument` khi có thể, hoặc đọc tùy chọn từ khóa gói trước khi nạp. Nếu người dùng đã nạp `hyperref` trước, kiểm tra `\@ifpackageloaded` và bỏ qua nạp lại.
4. `\smresetpage`: đặt lại bộ đếm trang về 1 tại `\smheader`, bật bằng khóa `resetpage=true` (mặc định `false` để giữ hành vi cũ).
5. Giữ `\smtxt@...` hoạt động như cũ.

### T4.2. Mở rộng bảng biến thiên `\smbbt` (R-3.6) [Trung bình]

Thiết kế thêm, không phá cú pháp hiện có:

1. **Dấu đặc biệt trong danh sách dấu y':** `+`, `-` (hiện có), thêm `0` (y' = 0 không đổi dấu) và `||` hoặc `d` (điểm gián đoạn).
2. **Khai báo điểm gián đoạn:** khóa tùy chọn `[asym={2}]` chỉ vị trí mốc (chỉ số) là tiệm cận đứng. Tại mốc đó, vẽ vạch đôi cả hai hàng y' và y, giá trị y ghi hai phía (`-\infty` / `+\infty`), mũi tên không nối qua mốc.
3. **Giữ số 0 ở điểm y' = 0 không đổi dấu** (bằng ký hiệu `0` trong danh sách dấu).
4. **Kiểm tra logic:** cảnh báo khi giá trị y ngược chiều với dấu y' (ví dụ y' dương nhưng giá trị sau nhỏ hơn giá trị trước, chỉ kiểm tra khi các giá trị là số thuần).
5. **Cột hẹp:** nếu khoảng cách mốc tính ra nhỏ hơn 0,9 cm, tự giảm cỡ chữ về `\footnotesize` thay vì để chữ chồng; ngoài ra cảnh báo.
6. Cập nhật demo: thêm một ví dụ cho hàm phân thức (câu 6) để thể hiện khả năng mới.

**Kiểm thử:** `tests/bbt_*.tex` gồm hàm bậc ba (đã có), hàm phân thức bậc nhất, hàm phân thức bậc hai, hàm có điểm dừng không cực trị.

### T4.3. Thang cỡ chữ cho `compact` (R-3.5) [Trung bình]

1. Trong `\sm@compact`, đặt lại cả `\footnotesize` (8,5 pt), `\scriptsize` (7 pt), `\tiny` về tỉ lệ nhất quán với `\normalsize` mới, bảo đảm `\scriptsize < \footnotesize < \small < \normalsize`.
2. Thêm khẳng định kiểm tra trong bộ test (đọc kích thước từ log hoặc `\showthe\f@size`).
3. Sửa `smexamreport` dùng thang đã chuẩn hóa.

### T4.4. Khả năng đọc và in ấn (R-3.9) [Trung bình]

1. **Cỡ chữ tối thiểu:** đặt `\newcommand{\smminfs}{7.5}` và nâng các nhãn đang dùng 6,5 và 7 pt lên ít nhất mức này; kiểm tra ảnh để chắc không tràn khung (đặc biệt `\smtxt@statement`, `\smtxt@idea`, nhãn trong `smtfsolution`, `smexamreport`). Tùy chọn gói `fontscale=large` để người dùng cần chữ lớn hơn.
2. **Tương phản `smHack`:** đưa màu thứ hai `smHackText` (cam đậm hơn, ví dụ RGB 170,92,0, tương phản khoảng 4,6:1 với trắng) và dùng làm màu nền khi chữ trắng nằm lên (nhãn mã đề, huy hiệu MẸO, tab lề). Giữ `smHack` gốc cho đường viền và điểm nhấn. Tính lại tương phản các theme `zkai` và `cambridge` và ghi vào bảng trong tài liệu.
3. **Tab lề an toàn khi in văn phòng:** thêm khóa `thumbinset=<chiều dài>` (mặc định 0 cm), dịch tâm chữ vào trong thêm giá trị này; ghi chú trong tài liệu: dùng 0,3 cm khi in máy in văn phòng.
4. **Theme `zkai`:** xem lại ý nghĩa màu `smAnswer`; cân nhắc đổi thành tông xanh lục tối thay vì vàng để giữ nghĩa "đúng", hoặc giữ nhưng ghi rõ. Cần quyết định thẩm mỹ của người dùng; mặc định giữ nguyên và chỉ ghi chú.
5. **Tiếp cận PDF (tùy chọn):** thêm văn bản thay thế cho mã QR qua `\pdftooltip` hoặc để trống nếu không khả thi, và ghi vào tài liệu giới hạn của PDF chưa gắn thẻ.

### T4.5. Giảm hạn chế cú pháp (R-3.10) [Thấp]

1. **`\smexplain` nhiều dòng:** thêm biến thể `\smexplain*{...}{...}` (hoặc khóa tùy chọn `[align]`) cho phép biểu thức nhiều dòng dạng `aligned`; hoặc thêm `\smexplainwide{biểu thức}{giải thích}` đặt biểu thức ở dòng trên, giải thích ở dòng dưới. Không đổi hành vi bản hiện có.
2. **Lệnh kết luận Đ/S nhỏ:** `\smconc{a)}{Đ}{Giải thích}` để thay thủ thuật `\smexplain{\text{a) Đúng}}{...}` trong demo.
3. **Hộp quá cao trong `\smimmini`:** nếu chiều cao khối lớn hơn `\textheight`, báo `\PackageWarning` và quay về xếp hai cột nối tiếp (hình dưới lời giải) thay vì mất nội dung.
4. **`smcasio` thiếu `\smscreen`:** thử nghiệm hành vi; nếu cột phải trống thì dùng cờ để tự chuyển sang hộp một cột. Ghi kết quả thử nghiệm vào CHANGELOG.
5. **Cờ ẩn không tiết kiệm thời gian (`\sm@hideopen`):** thay đổi cách làm bằng gói `comment`/`environ` để bỏ qua hẳn nội dung thay vì xếp vào hộp, **nếu** kiểm thử xác nhận không phá `\smscore` và `\label` bên trong. Nếu rủi ro, giữ nguyên và ghi trong tài liệu rằng nội dung ẩn vẫn được biên dịch.
6. **Tài liệu hạn chế:** ghi rõ trong bảng tra cứu rằng `\verb`/`lstinline` không dùng được trong đối số, `\smscreen` chỉ ASCII, `smcasio` cần `\smscreen`.

### T4.6. Gọn `tcolorbox` (R-3.10) [Thấp]

Đổi `\RequirePackage[most]{tcolorbox}` thành danh sách thư viện thực dùng (`skins`, `breakable`, `hooks`, `fitting` nếu cần), đo thời gian nạp và xác nhận mọi cấu hình vẫn chạy.

**Cổng chuyển giai đoạn 4:** ma trận xanh; kiểm thử bổ sung của T4.2; bản xem trước của các thay đổi hình thức được người dùng duyệt (T4.4); commit và thẻ `v1.2-beta1`.

---

## 9. Giai đoạn 5: Đóng gói và dài hạn

### T5.1. Bộ test tự động chính thức (R-5.3.1)

1. Chuyển `tests/run.ps1` sang `l3build` (cấu hình `build.lua`): `checkengines = {"pdftex", "luatex", "xetex"}`, mỗi tệp `.lvt` chạy một nhóm lệnh, so sánh tệp `.tlg`.
2. Thêm bộ test âm (T2) vào `l3build` dưới dạng kiểm tra log.
3. Thêm kiểm tra hồi quy ảnh dưới dạng bước tùy chọn (`pdftoppm` + so sánh), không bắt buộc cho `l3build check`.
4. Gắn vào quy trình thủ công trước mỗi phát hành: `l3build check` phải xanh.

### T5.2. Tài liệu đi kèm (R-3.11)

1. `README.md`: giới thiệu, cài đặt, phụ thuộc, ví dụ tối thiểu, hướng dẫn theme/style, ảnh minh họa.
2. `LICENSE` (LPPL 1.3c) và tiêu đề giấy phép trong `.sty`.
3. `CHANGELOG.md` hoàn chỉnh từ `v1.0` đến bản phát hành.
4. Chuyển trang "Tra cứu nhanh cú pháp" trong demo thành tài liệu chính thức `vnsolmanual-doc.tex`, tách khỏi ví dụ (để demo chỉ giữ ví dụ đề thi).
5. Mục "Câu hỏi thường gặp": 2 lượt biên dịch, lỗi `T5`, `\makeatletter`, URL đặc biệt, in văn phòng.
6. Bảng phụ thuộc có kiểm tra khi nạp: gói báo thiếu từng gói cụ thể (đã làm một phần cho `needspace`, `newtx`).

### T5.3. Quyết định tách `.cls` và `.sty` (R-3.5) [Theo D5]

1. **Lập danh sách tác động toàn cục** của việc nạp gói: `\parindent`, `\parskip`, kiểu trang, khổ giấy, phông, `\sectionmark`. Ghi trong tài liệu (làm ngay, không chờ quyết định).
2. Nếu quyết định tách: `vnsolmanual.cls` nạp `article` (tùy chọn `11pt`), đặt khổ giấy, lề, phông, kiểu trang; `vnsolmanual.sty` giữ phần khối nội dung (hộp, barem, Casio, v.v.) và không động đến trang.
3. Giữ `\usepackage{vnsolmanual}` hoạt động như cũ (gọi hàm nạp đầy đủ) để tương thích ngược.

### T5.4. Đo hiệu năng trên tài liệu lớn (R-3.7) [D7]

1. Sinh một tài liệu thử gồm 50 và 100 đề (nhân bản nội dung demo, đổi mã đề) và đo thời gian biên dịch, số trang, bộ nhớ.
2. Lập đồ thị thời gian theo số đề. Nếu tăng tuyến tính chấp nhận được (dưới khoảng 5 phút cho 100 đề), ghi lại làm số liệu tham khảo.
3. Nếu quá chậm: đánh giá `tikz externalize` cho các thẻ ma trận và hộp chốt, hoặc gộp nhiều thẻ vào một `tikzpicture` mỗi dòng.
4. Ghi kết quả vào tài liệu.

### T5.5. Kiểm thử URL cho mã QR (R-3.7)

1. Thêm bộ test `tests/qr_*.tex` với các URL có `%20`, `&`, `#`, `_`, `~`, `?a=1&b=2`.
2. Với mỗi URL: biên dịch, quét thử mã QR từ PDF bằng một công cụ giải mã (ví dụ `zbarimg` nếu có, hoặc điện thoại), xác nhận nội dung giải mã bằng URL gốc.
3. Nếu có URL gây lỗi: bọc `#4` bằng `\detokenize` hoặc `\url` trong `\smheader`, hoặc ghi cách viết đúng (`\%`, `\#`) vào tài liệu.

### T5.6. Kiểm thử nhiều phiên bản TeX Live

1. Nếu có thể, kiểm tra trên TeX Live 2023 và 2024 (cùng ma trận 2.1) để phát hiện chỗ phụ thuộc vào kernel mới, đặc biệt sau T3.3 đã bỏ phụ thuộc nội bộ.
2. Ghi phiên bản tối thiểu hỗ trợ vào README. Nếu không cài được các bản cũ, ghi rõ "chỉ kiểm tra trên TeX Live 2025".

**Cổng chuyển giai đoạn 5:** `l3build check` xanh; README, LICENSE, CHANGELOG đầy đủ; phát hành `v1.2`.

---

## 10. Ánh xạ vấn đề review 01 sang tác vụ

| Vấn đề trong review | Mức | Tác vụ xử lý |
|---|---|---|
| 3.1 Phông thân bài sai | Cao | T1.1 |
| 3.2 Định nghĩa chồng, mã chết, phụ thuộc nội bộ | Cao | T3.1 đến T3.5 |
| 3.3 Lỗi im lặng | Cao đến TB | T2.1 đến T2.3 |
| 3.4 Đáp án nhập hai lần | Cao | T2.4 |
| 3.5 Tùy biến và API | TB | T1.4, T4.1, T4.3, T5.3 |
| 3.6 `\smbbt` hạn chế | TB | T2.3 (kiểm tra), T4.2 |
| 3.7 Ma trận, liên kết, QR | Thấp đến TB | T2.5, T5.4, T5.5 |
| 3.8 Engine phụ | Thấp | T1.2 |
| 3.9 Đọc, in ấn, tiếp cận | TB | T4.4 |
| 3.10 Hạn chế cú pháp | Thấp | T4.5, T4.6 |
| 3.11 Tài liệu và đóng gói | TB | T1.3, T1.5, T5.2 |
| Số liệu "28%" sai (mục 2) | Thấp | T1.5 |
| Lộ trình dài hạn 5.3 (test, tách gói, dữ liệu khai báo, URL, hiệu năng) | | T5.1, T5.3, T5.4, T5.5, T2.4 (bước 5) |

Mọi mục trong review đều có tác vụ tương ứng. Hai điều chỉnh có chủ ý: (1) "mô hình khai báo đáp án sinh ma trận" (review 5.3.3) được làm ở dạng nhẹ trong T2.4 bước 5 và để tùy chọn, vì thay đổi hành vi hiển thị; (2) "tách `.cls`" chỉ làm khi người dùng chấp thuận (D5).

---

## 11. Rủi ro tổng thể và đối phó

| Rủi ro | Khả năng | Tác động | Đối phó |
|---|---|---|---|
| Đổi phông làm lệch bố cục, hộp tràn | Cao | TB | Xem log `Overfull` sau T1.1; xem ảnh 6 trang dày nhất; điều chỉnh hộp nếu cần |
| Hợp nhất mã gây hồi quy hình ảnh | TB | Cao | Mỗi bước một commit; so ảnh PDF; làm sau khi có bộ test |
| Kiểm tra Đ/S nghiêm làm hỏng tài liệu hiện có của người dùng | TB | TB | D3/D4 chốt trước; ghi rõ trong CHANGELOG; cho tùy chọn `strict=false` hạ lỗi thành cảnh báo |
| `Đ` mã hóa khác nhau giữa pdflatex và lualatex | TB | TB | Thử trên cả hai (T2.1 bước 3) |
| Thay hệ số khoảng cách làm `aops full` khác bản cũ | TB | TB | Hệ số = 1 phải cho ảnh giống hệt; so ảnh |
| Phụ thuộc vào công cụ ngoài (`pdftoppm`, `zbarimg`) không có sẵn | Thấp | Thấp | Bước tùy chọn, ghi lại nếu bỏ qua |
| Phạm vi lan rộng | TB | TB | Cổng chuyển giai đoạn bắt buộc; phát hành sớm sau GĐ1, GĐ2 |

---

## 12. Điểm phát hành

| Phiên bản | Sau giai đoạn | Nội dung chính |
|---|---|---|
| `v1.1` | 1, 2 | Phông đúng, kiểm tra đầu vào, đối chiếu đáp án, siêu dữ liệu và tài liệu đã sửa |
| `v1.2` | 3, 4, 5 | Mã đã hợp nhất, API tùy biến công khai, `\smbbt` mở rộng, test tự động, đóng gói đầy đủ |

---

## 13. Việc đầu tiên nên làm (nếu bắt đầu ngay)

1. Chốt D1 đến D4 (mục 1); nếu không có ý kiến, dùng mặc định.
2. T0.1 đến T0.3 (git, script, đường cơ sở).
3. Khảo sát `kpsewhich` cho T1.1 bước 1 để biết có Times T5 hay không, vì kết quả quyết định cách làm của mục quan trọng nhất.
4. T1.1, rồi T2.1 và T2.4 (hai mục giảm rủi ro xuất bản lớn nhất).

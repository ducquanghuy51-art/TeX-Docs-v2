# Đánh giá toàn diện gói `vnsolmanual.sty`

| Mục | Giá trị |
|---|---|
| Số thứ tự báo cáo | 01 |
| Thời điểm lập | 2026-11-12 14:53 |
| Đối tượng | `vnsolmanual.sty` (2027 dòng, khai báo `v1.0 2026/11/03`) và `demo_vnsolmanual.tex` (743 dòng) |
| Môi trường kiểm thử | TeX Live 2025, Windows 11 |
| Phương pháp | Đọc toàn bộ mã nguồn, biên dịch demo bằng 3 engine và 4 theme/style, tính tỉ lệ tương phản màu, kiểm tra lại toán học trong demo |
| Giới hạn | Chưa xem trực quan từng trang PDF. Các nhận xét về bố cục dựa trên mã, log biên dịch và số trang đo được. |

---

## 1. Tóm tắt điều hành

`vnsolmanual` là một hệ thống thiết kế hoàn chỉnh cho sách lời giải đề thi THPT môn Toán theo cấu trúc 2025 (12 TN, 4 Đ/S, 6 TLN). Gói gồm banner có QR, ma trận đáp án nhanh có liên kết hai chiều, lời giải từng bước, barem, mẹo giải nhanh, quy trình bấm Casio, câu Đúng/Sai chi tiết từng ý, bảng biến thiên màu, bài toán thực tế 3 giai đoạn, và 3 chế độ in cùng 4 theme.

**Điểm mạnh nổi bật:** ngôn ngữ thiết kế nhất quán, API đặt tên đều tay, nhiều cơ chế phòng thủ (kiểm tra tổng barem, không tạo link chết, tự thu nhỏ hình, tránh mồ côi dòng khi ngắt trang), và toàn bộ demo biên dịch sạch trên cả 3 engine.

**Điểm yếu lớn nhất** nằm ở nền móng, không nằm ở tính năng:

1. **Phông chữ thân bài sai.** Chữ tiếng Việt trong thân bài đang dùng Computer Modern (VNR), còn công thức toán dùng Times (newtx). Đây là lỗi phông thật, đã xác nhận trong PDF (mục 3.1).
2. **Kiến trúc "vá chồng vá".** Nhiều lệnh được định nghĩa 2 đến 3 lần, bản sau ghi đè bản trước. Khoảng 150 dòng là mã chết, và chế độ `compact` phải bám vào nội bộ của tcolorbox và hạt nhân LaTeX (mục 3.2).
3. **Nhiều lỗi im lặng.** Giá trị Đ/S gõ sai bị coi là "Đúng", đáp số TLN quá 4 ký tự bị cắt, mức độ gõ sai không cảnh báo (mục 3.3).
4. **Dữ liệu đáp án nhập hai lần** (ma trận nhanh và hộp chốt cuối mỗi câu), không có cơ chế đối chiếu. Đây là rủi ro lớn nhất khi mở rộng lên sách hàng trăm câu.
5. **Tài liệu và đóng gói còn sơ sài:** chưa có README, giấy phép, changelog, test; tiêu đề tệp vẫn ghi "BƯỚC 1/5".

**Đánh giá chung: 7,5/10.** Phần giao diện và ý tưởng đạt mức rất tốt (8,5 đến 9/10). Phần độ bền kỹ thuật và khả năng bảo trì chỉ ở mức khá (5,5 đến 6/10).

### Bảng điểm theo tiêu chí

| Tiêu chí | Điểm /10 | Ghi chú |
|---|---|---|
| Thiết kế trực quan và nhất quán | 9 | Hệ màu có ngữ nghĩa, biểu tượng vẽ bằng TikZ, thang phông 3 tầng |
| Độ phủ tính năng cho đề thi VN | 9 | Đủ 3 phần đề 2025, quy tắc điểm Đ/S 0,1 / 0,25 / 0,5 / 1,0 đúng |
| Độ đúng của đầu ra | 6 | Lỗi phông thân bài; còn lại biên dịch sạch |
| Độ bền và xử lý lỗi | 5,5 | Nhiều lỗi im lặng, thiếu kiểm tra đầu vào |
| Bảo trì và kiến trúc mã | 5,5 | Định nghĩa trùng, phụ thuộc nội bộ gói khác |
| Khả năng tùy biến | 6,5 | Có theme/style, nhưng nhãn và màu tùy biến chưa thân thiện |
| Tài liệu | 6,5 | Demo có bảng tra cứu rất tốt, nhưng thiếu tài liệu đi kèm gói |
| Khả năng in ấn và tiếp cận | 7 | Có theme đơn sắc, nhưng chữ rất nhỏ và tương phản màu cam thấp |
| Hiệu năng | 8 | 23 trang biên dịch hai lượt hết khoảng 12 giây (pdflatex) |

---

## 2. Kết quả kiểm thử thực tế

Toàn bộ chạy 2 lượt (cần cho tab lề, liên kết và `remember picture`), mỗi lần trên một bản sao của demo, bằng cách thay tùy chọn gói.

| Cấu hình | Engine | Trang | Thời gian (2 lượt) | Lỗi | Cảnh báo |
|---|---|---|---|---|---|
| aops + full | pdflatex | 23 | 12 giây | 0 | 5 |
| aops + compact | pdflatex | 18 | 9 giây | 0 | 5 |
| zkai + rubriconly | pdflatex | 20 | 9 giây | 0 | 4 |
| monochrome + full | pdflatex | 23 | 10 giây | 0 | 4 |
| cambridge + full | lualatex | 24 | 20 giây | 0 | 10 |
| aops + full | xelatex | 24 | 28 giây | 0 | 10 |

Nhận xét:

- **Không có lỗi biên dịch nào**, không có `Overfull \hbox`, chỉ 1 `Underfull \hbox` (dòng 74 đến 77 của demo). Chất lượng dàn trang theo log là tốt.
- Cảnh báo của pdflatex chủ yếu là **`Font shape T5/ntxtlf undefined`** (xem 3.1).
- Cảnh báo của lualatex và xelatex là `OML/cmm ... size <7.5> not available`: toán dùng phông Computer Modern cỡ nhỏ lẻ. Chỉ là lệch chất lượng nhẹ, không gây hỏng (xem 3.8).
- **Số liệu "tiết kiệm khoảng 28% số trang" của `style=compact` ghi trong demo không khớp đo đạc:** 23 xuống 18 trang là giảm 21,7% (rubriconly giảm 13%). Con số 28% cần sửa hoặc giải thích điều kiện đo.
- Toàn bộ toán học trong demo (cực trị, diện tích, hình học Oxyz, hộp tôn, lợi nhuận, các bài tự luyện) đã được tính lại tay và đều đúng. Chỉ là chưa phát hiện sai sót nào, không có nghĩa nội dung demo đã được thẩm định chuyên môn.

---

## 3. Phát hiện chi tiết

Mức độ: **Cao** (sai đầu ra hoặc dễ gây hỏng sản phẩm), **Trung bình** (rủi ro hoặc bất tiện rõ), **Thấp** (cải thiện).

### 3.1. Phông chữ thân bài sai [Cao]

**Dòng 44 đến 54.** Nhánh pdflatex nạp `[T5]{fontenc}` rồi `newtxtext` + `newtxmath`. Log cho thấy `T5ntxtlf.fd` không tồn tại, nên LaTeX thay `T5/ntxtlf/m/n` bằng `T5/cmr/m/n`. Kết quả `pdffonts` trên PDF xác nhận:

- Chữ thân bài: `VNR10`, `VNR12`, `VNR8` (Computer Modern, bản vntex).
- Toán: `NewTXMI`, `txsym`, `txexs`, `TeXGyreTermesX` (Times).
- Sans: `VnNimbusSansL`, mono: `VnNimbusMonoL` (đúng ý đồ).

Nghĩa là văn bản đi kèm công thức là chữ có chân kiểu LaTeX cổ điển, còn công thức là Times. Hai họ chữ lệch nhau về nét, độ đậm và chiều cao chữ x, ngay trong cùng một dòng. Comment ở đầu tệp nói "newtxtext + newtxmath" nên rõ ràng ý đồ là Times thống nhất, và đã không đạt được.

Cảnh báo `Font shape ... undefined` là dấu hiệu duy nhất, và gói không báo lỗi nào.

**Gợi ý khắc phục:**

- Dùng một họ có hỗ trợ T5 sẵn: `vntex` đi kèm phông Times tương thích T5 (ví dụ `\usepackage{mathptmx}` kèm các bản Vn của Times) hoặc dùng `tgtermes` có T5 (kiểm tra `t5qtm.fd`) cùng `newtxmath` cho toán.
- Hoặc chọn hẳn pdflatex + Latin Modern (`lmodern`) cho cả chữ và toán, chấp nhận chữ thân bài kiểu LaTeX nhưng nhất quán.
- Hoặc đặt lualatex làm engine chính với `fontspec` + `unicode-math` (Times/STIX/TeX Gyre Termes), bỏ T5. Cách này giải quyết luôn vấn đề `\DeclareUnicodeCharacter` thủ công ở dòng 783 đến 796.
- Dù chọn hướng nào, thêm kiểm tra `\IfFontExistsTF`-tương đương cho nhánh pdflatex: nếu `T5ntxtlf.fd` không có thì không nạp `newtxtext` mà dùng phương án khác.

### 3.2. Kiến trúc "vá chồng vá" và mã chết [Cao về bảo trì]

Gói được viết theo từng bước, và các bước sau **ghi đè** bước trước thay vì sửa tại chỗ. Hệ quả:

| Đối tượng | Số lần định nghĩa | Dòng | Ghi chú |
|---|---|---|---|
| `smsolution` | 3 | 441, 1613, 1971 | Bản 1 là mã chết. Bản 2 chỉ còn sống vì được chụp vào `\sm@flatinner` (dòng 1968) cho `compact`. |
| `smquickkey` | 2 | 261, 1580 | Bản 1 là mã chết. |
| `\sm@tfsummary` | 2 | 1020, 1092 | Bản 1 là mã chết (đã tự thừa nhận lỗi ở dòng 1074 đến 1077). |
| `\sm@refresh` | 2 | 126, 2018 | Bản 1 là mã chết. |
| `\smscore`, `\smtotalscore` | 2 | 679, 685, 2004, 2005 | Bản 1 là mã chết. |
| `\smheader`, `\smkeymcq/tf/saq`, `\smbbt` | 2 | Gốc + bọc lại | Bọc lại hợp lý, nhưng vẫn là hai tầng. |
| Dòng tiêu đề câu hỏi | 3 bản chép tay | 449 đến 459, 1623 đến 1640, 1932 đến 1964 | Gần như trùng lặp. |

Ước lượng mã chết hoặc trùng khoảng 150 dòng (7% tệp). Mỗi lần sửa một lệnh phải nhớ sửa đúng "bản đang sống", và tên bước ("Bước 1/5", "Module 2 (Phần 1)", "Hoàn thiện Phần 2") không còn phản ánh cấu trúc thật.

**Phụ thuộc vào nội bộ gói khác (dễ vỡ khi cập nhật TeX Live):**

- `\kvtcb@top`, `\kvtcb@bottom`, `\iftcb@minipage`, `\tcb@parfillskip@check` (dòng 1877 đến 1892): ghi đè phím của tcolorbox để halve khoảng cách trong `compact`.
- Kiểu `breakable@false` (dòng 1988): tên nội bộ của tcolorbox để tắt ngắt trang cho hộp lồng trong.
- `\csname\string\smsolution\endcsname` (dòng 1968) và `\csname\string\smbbt\endcsname` (dòng 2008): lấy macro bên trong của `\newcommand` có tham số tùy chọn. Hiện hoạt động trên TeX Live 2025 nhưng không phải API công khai.

Tôi không tìm thấy bằng chứng chúng đã hỏng; đây là rủi ro tương lai. Nhưng với gói có ý định phát hành lâu dài, nên có test hồi quy (xem 5.3).

**Gợi ý khắc phục:** hợp nhất một lần (consolidation pass). Mỗi lệnh chỉ còn một định nghĩa cuối cùng, `compact` thực hiện qua một cờ boolean (`\ifsm@compact`) thay vì ghi đè môi trường. Dùng `\NewDocumentEnvironment`/`\NewDocumentCommand` (kernel mới) để bỏ trò `\\smsolution`. Phần "thu hẹp khoảng cách" của compact có thể chuyển thành các `\newlength` hệ số (`\smspacescale`) dùng ngay trong mọi `top=`, `bottom=` thay vì ghi đè phím tcolorbox.

### 3.3. Lỗi im lặng, thiếu kiểm tra đầu vào [Cao đến Trung bình]

| Vấn đề | Dòng | Hậu quả | Đề xuất |
|---|---|---|---|
| Giá trị Đ/S: chỉ `S s F f N n 0` là Sai, **mọi giá trị khác (kể cả gõ nhầm) thành Đúng** | 304 đến 309 | Sai đáp án mà không có cảnh báo | Chấp nhận một danh sách tường minh (`Đ đ D d T t 1` và `S s F f N n 0`); giá trị khác thì `\PackageError` |
| `\smkeysaq`: chuỗi đáp số > 4 ký tự bị cắt im lặng, ví dụ `-0,25` mất chữ `5` | 358 đến 359, 378 | Phiếu ghi sai đáp số | Đếm ký tự, `\PackageWarning` nếu > 4 |
| `mucdo` gõ sai (ví dụ `VDc`) hiển thị nguyên chuỗi và 2 sao | 434 đến 439 | Nhãn sai, không báo | Cảnh báo khi không khớp NB/TH/VD/VDC |
| `\smbbt`: số phần tử ba danh sách không khớp thì lỗi `\csname` khó đọc; n = 1 gây chia cho 0 | 1251 | Thông báo lỗi khó hiểu | Kiểm tra độ dài, báo rõ |
| `\smexamreport`: nếu `nb=th=vd=vdc=0` (mặc định khi quên khóa) thì chia cho 0 | 1713 đến 1718 | Lỗi pgfmath | Kiểm tra tổng > 0 |
| `\smtfitem` > 4 ý hoặc < 4 ý | 990, 1032 | Ô tràn lề phải; dải quy tắc điểm luôn in 4 ô | Cảnh báo khi vượt 4 |
| `\smstrategy` thẻ thứ 4 trở đi | 1750 đến 1761 | Hành vi không định nghĩa (chiều cao cố định 3,0 cm) | Giới hạn hoặc cảnh báo |
| Số câu phải là số nguyên (dùng `\numexpr`), `\two@digits` | 1618, 1619 | "5a", "3.1" gây lỗi | Ghi rõ trong tài liệu hoặc thêm kiểm tra |
| Câu không khai `phan` thì mục tiêu liên kết là `smsol.<đề>.<số>`, còn ô đáp án trỏ tới `smsol.<đề>.<phần>-<số>` | 1562 đến 1577, 1619 | Liên kết âm thầm không xuất hiện | Cảnh báo, hoặc bắt buộc `phan` |

Thiết kế chung: gói đã có tiền lệ tốt (kiểm tra tổng barem ở dòng 706 đến 709 ghi cảnh báo vào log). Nên áp dụng tinh thần đó cho tất cả các đầu vào trên.

### 3.4. Rủi ro dữ liệu đáp án nhập hai lần [Cao về quy mô]

Đáp án của mỗi câu xuất hiện ở hai nơi do người soạn nhập tay: `\smkeymcq/tf/saq` trong `smquickkey`, và `\smfinalmcq/tf/saq` cuối lời giải. Trong demo, 11 câu đều khớp nhau (tôi đã đối chiếu), nhưng với sách có vài trăm câu thì lệch đáp án giữa ma trận và lời giải là lỗi xuất bản nghiêm trọng nhất và rất khó phát hiện bằng mắt.

**Gợi ý:** ghi đáp án vào `.aux` ở lượt 1 từ các hộp chốt (`\smfinal*`), rồi:

- Ở lượt 2, tự điền ma trận nhanh từ `.aux` (người soạn không cần gõ `\smkeymcq` nữa), hoặc
- Giữ cách gõ hiện tại, nhưng so khớp hai nguồn và `\PackageWarning` kèm số câu khi lệch.

Cơ chế đăng ký target qua `.aux` đã có sẵn (`\sm@regtarget`, dòng 1562), nên chi phí bổ sung thấp.

### 3.5. Khả năng tùy biến và API công khai [Trung bình]

- **Nhãn chữ đổi được nhưng không thân thiện.** Tài liệu nói "mọi nhãn cố định là macro `\smtxt@...`", nhưng tên có `@` nên người dùng phải bọc `\makeatletter ... \makeatother`. Nên có API công khai kiểu `\smsettext{trap}{BẪY MẤT ĐIỂM}` hoặc khóa trong `\smsetup`.
- **Khẳng định "mọi nhãn" chưa đúng:** dòng 1740 đến 1742 chứa chuỗi cứng *"Trọng số thời gian mỗi câu: NB ... VDC"* không qua `\smtxt@`. Ngoài ra `pdftitle` (dòng 1527) và nhãn `Math` của màn hình LCD (dòng 900) cũng cố định.
- **Tùy biến màu bị theme ghi đè:** theme áp dụng ở `\AtBeginDocument` (dòng 1922). Với `zkai`, `cambridge`, `monochrome`, mọi `\definecolor{smPrimary}{...}` do người dùng đặt trong preamble sẽ bị ghi đè âm thầm. `aops` là no-op nên không bị.
- **`hyperref` bị nạp với tùy chọn cố định** (dòng 1526). Người dùng gõ `\usepackage[colorlinks]{hyperref}` trước gói sẽ gặp *option clash*. Cần cho phép truyền tùy chọn hoặc dùng `\hypersetup`.
- **`geometry` nạp với tùy chọn cố định** (dòng 92 đến 95), tương tự. Dùng `\geometry{...}` sau gói thì được, nhưng `compact` lại gọi `\newgeometry` đè lên.
- **Gói thực chất là một lớp (class):** nó đặt phông toàn tài liệu, khổ giấy A4, lề, `\parindent`, `\parskip`, kiểu trang `smstyle` và `plain`, và vô hiệu `\sectionmark`. Nên tách thành `vnsolmanual.cls` (trang, phông, header/footer) và `vnsolmanual.sty` (các khối), hoặc ít nhất ghi rõ trong tài liệu rằng nạp gói sẽ thay đổi toàn bộ trang.
- **Chỉ số trang liên tục qua các đề** trong cùng một tệp (demo: trang đề 102 tiếp tục từ đề 101). Cần `\smresetpage` hoặc tùy chọn đặt lại số trang cho mỗi `\smheader`.
- **Kích thước font cố định.** `compact` đặt lại `\normalsize` thành 9,5 pt và `\small` thành 8,5 pt, nhưng `\footnotesize` giữ nguyên 9 pt của lớp 11pt, tức **lớn hơn `\small`** của compact. `smexamreport` dùng `\footnotesize` nên ở chế độ compact phần thân bảng chiến lược lớn hơn chữ lời giải. Cần đặt lại cả thang cỡ chữ.

### 3.6. Bảng biến thiên `\smbbt` [Trung bình]

Rất đẹp và tự tính độ cao từ dấu y', nhưng phạm vi hẹp so với nhu cầu đề thi:

- Chỉ biểu diễn dấu `+` và `-`; **không có điểm gián đoạn / tiệm cận đứng** (vạch đôi `||`, "không xác định"). Dạng hàm phân thức bậc nhất trên bậc nhất (như câu 6 trong demo) và hàm hữu tỉ rất phổ biến trong đề, nên đây là hạn chế đáng kể. Demo né vấn đề bằng cách không dùng `\smbbt` cho câu 6.
- Chỉ in số 0 ở chỗ y' đổi dấu; **không xử lý điểm y' = 0 mà không đổi dấu** (điểm uốn kiểu y' = 3x²).
- Không kiểm tra thứ tự độ lớn của giá trị y so với dấu y' (người dùng gõ số liệu sai logic vẫn ra bảng).
- Cột hẹp: trong `\smimmini[0.40]` hộp trái rộng khoảng 9,9 cm, bảng vẫn thoáng. Nhưng nếu đặt `\smbbt` vào cột phải 6,96 cm với n ≥ 7 mốc thì khoảng cách mốc xuống dưới ~0,64 cm.

### 3.7. Ma trận đáp án, liên kết và QR [Thấp đến Trung bình]

- Thiết kế căn chỉnh thẻ theo số cột (`\smkeymcqcols`) có trừ `\cols pt` làm dự phòng làm tròn: **làm rất cẩn thận**, không tìm thấy dòng nào bị tràn trong demo.
- Mỗi thẻ là một `tikzpicture` riêng. Với 22 thẻ/đề ổn, nhưng sách có hàng trăm đề thì tổng thời gian biên dịch tăng tuyến tính. Chưa đo, nên chỉ đánh dấu để theo dõi.
- `\qrcode[height=2.3cm]{#4}` nhận URL qua đối số macro. URL chứa `%`, `#`, `&`, `_` có thể gây rắc rối (cả ở mức TeX đọc đối số lẫn mức qrcode). **Chưa kiểm thử**; nên thêm trường hợp kiểm tra với URL có tham số truy vấn thực tế.
- Link hai chiều chỉ xuất hiện từ lượt 2 và chỉ khi có đích (`\sm@maybelink`): thiết kế đúng, không tạo link chết. Cần nhắc rõ "biên dịch ít nhất 2 lượt" trong tài liệu.
- Mã đề trùng ở hai `\smheader` sẽ tạo đích `hypertarget` trùng.

### 3.8. Engine phụ (lualatex / xelatex) [Thấp]

Nhánh unicode dùng `fontspec` với Liberation Serif/Sans và DejaVu Sans Mono, rơi về Latin Modern nếu thiếu (có kiểm tra `\IfFontExistsTF`: tốt). Nhưng:

- Không nạp `unicode-math`, nên toán vẫn là Computer Modern, lệch với chữ Liberation Serif. Tương tự lỗi 3.1.
- Các ký tự đặc biệt trong nhãn phím (`∫`, `⇔`, `²`, `√`) phụ thuộc phông mono/sans được chọn có glyph hay không. Nhánh pdflatex xử lý bằng `\DeclareUnicodeCharacter`, nhánh unicode thì không.
- Hai engine này biên dịch chậm hơn pdflatex 1,7 đến 2,3 lần (20 và 28 giây so với 12 giây).

Tài liệu ở đầu tệp đã đúng khi gọi hai engine này là "phụ, chỉ để xem thử bố cục". Nếu chuyển sang hướng lualatex làm chính (gợi ý ở 3.1) thì mục này cần làm lại cho đúng.

### 3.9. Khả năng đọc, in ấn và tiếp cận [Trung bình]

- **Chữ rất nhỏ:** nhiều nhãn ở 6,5 đến 7,5 pt (`ĐỀ BÀI`, `ĐỊNH HƯỚNG TƯ DUY`, tiêu đề nhóm barem, chú thích hình, nhãn trong bảng tổng kết). Chữ in hoa tiếng Việt có dấu chồng (Ị, Ư, Ợ, Ễ) mất độ rõ ở cỡ này, nhất là khi in đen trắng.
- **Tương phản của màu hổ phách `smHack`** (215,125,10): tôi tính được khoảng **3,1:1** với chữ trắng, dưới ngưỡng 4,5:1 cho chữ nhỏ. Ảnh hưởng nhãn mã đề, huy hiệu "MẸO GIẢI NHANH" (7,5 pt trắng trên cam), nhãn mức độ trên nền trắng. `smAnswer` đạt khoảng 4,6:1 (sát ngưỡng), `smScore` khoảng 5,8:1 (tốt). Có thể làm `smHack` đậm hơn khi dùng làm nền chữ trắng.
- Theme `monochrome` được làm cẩn thận (thang xám tương phản, đường cong giảm đổi sang nét đứt, vẫn giữ dấu tích và dấu x) nên đáng khen. Tuy nhiên trong `zkai`, `smAnswer` (nghĩa "đúng") là vàng đậm chứ không còn xanh lá, gần với `smHack`; ý nghĩa màu không còn trực quan.
- **Tab lề:** tâm chữ cách mép giấy 0,37 cm, chữ cao khoảng 0,35 cm, tức vùng chữ chiếm 0,2 đến 0,55 cm tính từ mép. Máy in văn phòng thường không in được 0,4 đến 0,5 cm sát mép, nên chữ có thể bị cắt. In máy in chuyên nghiệp có tràn lề thì ổn. Nên thêm khóa đẩy tab vào trong khi in tại văn phòng.
- PDF chưa gắn thẻ (tagged), mã QR không có văn bản thay thế. Không phải yêu cầu bắt buộc, nhưng đáng ghi nhận nếu sách cần phát hành cho người dùng cần công nghệ hỗ trợ.

### 3.10. Hạn chế cú pháp [Thấp]

- Gần như mọi lệnh nhận nội dung qua đối số, nên **`\verb`, `\lstinline` và môi trường verbatim không dùng được** bên trong `\smstep`, `\smexplain`, `\smfasttip`... Đây là hạn chế thông thường của macro nhận đối số nhưng nên ghi trong tài liệu.
- `\smexplain` là biểu thức một dòng (`$\displaystyle #1$` trong minipage 58,5%), không có cách tự nhiên cho biến đổi nhiều dòng; demo phải dùng `\text{a) Đúng}` để lách cho phần kết luận Đ/S.
- `\smscreen` dùng `\detokenize`, nên nội dung chỉ nên là ASCII (đã ghi trong comment dòng 892).
- `\smimmini` đo chiều cao hai cột rồi `\Needspace` cả khối; hộp rất cao (cao hơn một trang) sẽ không bao giờ vừa. Chưa có cảnh báo.
- `\sm@hideopen` (dòng 1857) xếp nội dung ẩn vào hộp bỏ đi, nên **mã nguồn ẩn vẫn được biên dịch** (chi phí thời gian không giảm: rubriconly 9 giây so với 12 giây của full) và các tác dụng phụ như `\protected@write` vẫn chạy.
- `\smcasio` không gọi `\smscreen` thì hộp có cột phải rỗng (chưa kiểm tra hành vi `sidebyside` khi thiếu `\tcblower`).
- `tcolorbox` nạp `[most]` (dòng 104) kéo theo nhiều thư viện không dùng; chỉ cần `skins`, `breakable`, (`hooks` nếu muốn dùng `AtBeginEnvironment` an toàn) là đủ. Giảm thời gian nạp.

### 3.11. Tài liệu và đóng gói [Trung bình]

Điểm tốt: `demo_vnsolmanual.tex` có hẳn trang cuối "Tra cứu nhanh cú pháp" với đủ lệnh, cú pháp, mô tả (khoảng 70 dòng). Rất hữu ích và là hình mẫu cho tài liệu của một gói.

Còn thiếu:

- Tiêu đề tệp vẫn ghi "(BƯỚC 1/5)" và `\ProvidesPackage` ghi *"v1.0 ... Step 1"* dù gói đã có đủ 5 bước trở lên. Ngày `2026/11/03` và số phiên bản cần cập nhật theo từng phát hành, và nên có CHANGELOG.
- Chưa có README, giấy phép (LPPL hoặc MIT), danh sách phụ thuộc có kiểm tra (`vntex`, `newtx`, `tcolorbox`, `qrcode`, `needspace`, `fancyhdr`, `hyperref`...).
- Chú thích mã và thông báo cảnh báo viết **tiếng Việt không dấu**. Tiện cho tệp ASCII nhưng khó đọc; thông báo `\PackageWarning` nên có dấu hoặc song ngữ vì log mở được bằng UTF-8.
- Một số mô tả trong bảng tra cứu chưa chính xác (xem 2, 3.5).
- Chưa có bộ test.

---

## 4. Những điểm làm tốt (nên giữ)

1. **Ngôn ngữ thiết kế nhất quán:** 5 màu có vai trò rõ (Navy = cấu trúc, Emerald = đáp án/đúng, Crimson = điểm/sai, Hổ phách = mẹo/nhấn, Nền xám xanh), ba tầng phông (serif nội dung, sans đậm nhãn, mono số liệu). Người đọc học được quy ước một lần và áp dụng cho cả sách.
2. **Biểu tượng vẽ bằng TikZ** (bóng đèn, tia chớp, kính lúp, dấu tích, dấu x, ngôi sao) nên không cần tệp ảnh và co giãn theo theme.
3. **Phòng thủ tốt:** phát hiện engine, kiểm tra `t5enc.def`, `newtx`, `lmodern`, `needspace`, `newmarks`; `\IfFontExistsTF` cho nhánh unicode; kiểm tra tổng barem so với tổng khai báo.
4. **Liên kết hai chiều không tạo link chết** nhờ ghi đích vào `.aux`, có `\smlinksoff/\smlinkson` cho đề không có lời giải.
5. **Ngắt trang có ý thức:** `\Needspace`, `lines before break=3`, tiêu đề "(Tiếp theo trang trước)" cho hộp lời giải dài, `\smimmini` đảm bảo hai cột cùng đỉnh.
6. **Quy tắc điểm Đ/S 0,1 / 0,25 / 0,5 / 1,0 tự in** cuối `smtfsolution` đúng quy chế mới; `\smrubric` cảnh báo khi lệch tổng.
7. **Bộ ba theme + ba style** phục vụ ba nhu cầu thực: bản học sinh đầy đủ, bản gọn tiết kiệm giấy, bản chỉ cho hội đồng chấm.
8. **Theme `monochrome`** vừa đổi màu sang thang xám vừa giữ ký hiệu (dấu tích/x, nét đứt, dấu +/−), đây là cách làm đúng cho in đen trắng.
9. **Tên lệnh có tiền tố thống nhất** (`sm`, `sm@`, `smtxt@`), ít nguy cơ xung đột với gói khác.
10. **Demo là bộ kiểm thử bao phủ rộng:** gồm đủ các môi trường chính, toán học bên trong chính xác.

---

## 5. Lộ trình đề xuất

### 5.1. Việc nên làm ngay (ưu tiên cao)

1. **Sửa phông thân bài** (3.1): chọn một trong ba hướng, bắt đầu bằng việc xác nhận bằng `pdffonts` rằng không còn `VNR*` lẫn với `NewTX*`.
2. **Thêm kiểm tra đầu vào** (3.3): giá trị Đ/S, độ dài TLN, `mucdo`, số ý tối đa. Đây là những thay đổi nhỏ, ít rủi ro, giảm lỗi xuất bản.
3. **Đối chiếu đáp án** (3.4): cảnh báo khi ma trận nhanh lệch hộp chốt.
4. **Sửa số liệu "28%"** trong bảng tra cứu thành giá trị đo được, hoặc ghi rõ điều kiện.
5. **Cập nhật tiêu đề, phiên bản, ngày** trong tệp.

### 5.2. Việc nên làm tiếp (ưu tiên trung bình)

1. **Hợp nhất mã** (3.2): xóa mã chết, mỗi lệnh một định nghĩa; thay `compact` bằng cờ và hệ số khoảng cách, không đè phím nội bộ của tcolorbox.
2. **API tùy biến công khai** (3.5): `\smsettext`, `\smsetcolor`, cho `hyperref` và `geometry` nhận tùy chọn, `\smresetpage`.
3. **Mở rộng `\smbbt`**: điểm gián đoạn, ô "không xác định", y' = 0 không đổi dấu, kiểm tra độ dài danh sách.
4. **Đồng bộ thang cỡ chữ** trong compact (`\footnotesize`, `\scriptsize`).
5. **Tăng tương phản `smHack`** khi dùng làm nền chữ trắng; cân nhắc cỡ chữ tối thiểu 7,5 đến 8 pt cho nhãn quan trọng.

### 5.3. Dài hạn

1. **Bộ test hồi quy** bằng `l3build`: biên dịch demo cho từng (engine × theme × style), so sánh log (không lỗi, số cảnh báo) và có thể so ảnh PDF. Đảm bảo không vỡ khi cập nhật TeX Live (đặc biệt các điểm phụ thuộc nội bộ ở 3.2).
2. **Tách gói thành lớp + gói** (`vnsolmanual.cls`/`.sty`) và đóng gói bằng `.dtx/.ins` hoặc ít nhất README + LICENSE + CHANGELOG.
3. **Chuyển dữ liệu sang mô hình khai báo:** khai báo đáp án một lần, sinh ma trận, hộp chốt và kiểm tra tự động (mở rộng 3.4). Có thể cân nhắc thêm đầu vào từ tệp CSV/YAML cho sách lớn.
4. **Kiểm thử URL phức tạp cho QR** và các ký tự đặc biệt.
5. **Đo hiệu năng trên tài liệu lớn** (ví dụ 100 đề) để xem cần gộp tikzpicture hay dùng `externalize` hay không.

---

## 6. Phụ lục

### 6.1. Cấu trúc tệp (theo dòng)

| Dòng | Nội dung |
|---|---|
| 13 đến 67 | Khởi tạo, phát hiện engine, phông |
| 79 đến 100 | Lệnh phông công khai, bảng màu, khổ giấy |
| 102 đến 246 | TikZ/tcolorbox/QR, nhãn, marks, header/footer/tab lề, `\smheader` |
| 249 đến 381 | Ma trận đáp án nhanh (TN, Đ/S, TLN) |
| 384 đến 631 | Lời giải từng bước: `smsolution`, `\smidea`, `\smstep`, `\smexplain`, 4 hộp chốt |
| 633 đến 771 | Barem: `\smscore`, `smrubric`, `smtwoways` |
| 773 đến 941 | Mẹo nhanh, phím và màn hình Casio |
| 943 đến 1116 | Câu Đ/S từng ý (`smtfsolution`) |
| 1118 đến 1298 | `\smimmini`, `\smfigure`, `\smaxes/\smplot/\smhl/\smnote`, `\smbbt` |
| 1300 đến 1415 | `smtrap`, `smextend`, `\smsimilar` |
| 1417 đến 1512 | `smrealworldsol`, `\smphase`, `\smcheck` |
| 1514 đến 1761 | Hyperlink hai chiều, `smexamreport` |
| 1763 đến 2025 | Tùy chọn gói, theme, style, ngắt trang, chỉnh sửa muộn |

### 6.2. Cách tái hiện các số liệu

- Số trang, thời gian, cảnh báo: biên dịch bản sao của `demo_vnsolmanual.tex` hai lượt với `pdflatex`, rồi thay `theme=aops,style=full` trong `\usepackage` bằng các tổ hợp ở mục 2 (hai engine còn lại dùng `lualatex`, `xelatex`).
- Xác nhận phông: chạy `pdffonts demo_vnsolmanual.pdf` và đối chiếu `VNR10/12` với `NewTXMI`/`TeXGyreTermesX`.
- Tỉ lệ tương phản: công thức WCAG, độ chói tương đối của (215,125,10) bằng 0,291, tỉ lệ với trắng là (1,05)/(0,291+0,05) ≈ 3,1.

### 6.3. Những gì chưa được kiểm tra

- Hình dạng thực tế của từng trang PDF (không xem ảnh).
- Hành vi với URL QR có ký tự đặc biệt.
- Hành vi khi thiếu `\smscreen` trong `smcasio`, khi `smimmini` cao hơn một trang, khi `smtfsolution` có hơn 4 ý.
- Biên dịch trên TeX Live phiên bản khác 2025 (đặc biệt các điểm phụ thuộc nội bộ tcolorbox/kernel).
- Chất lượng in thực tế (tab lề, tương phản màu cam trên giấy).

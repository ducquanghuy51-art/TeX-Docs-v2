# Đánh giá toàn diện gói `olympiadbook.sty`

| | |
|---|---|
| **Thời điểm đánh giá** | 2026-11-09 09:52 (UTC+7) |
| **Đối tượng** | `Books_Olympiad/olympiadbook.sty` — khai báo **v2.0 (Master Edition)**, 1.424 dòng, 65.111 byte, 27 mục |
| **Môi trường** | TeX Live 2025 (XeTeX, LuaTeX, pdfTeX), latexmk 4.87, Windows 11 |
| **So sánh thêm** | Bản **v3.1** trong `olympiadbook-design-verification-v3.1.zip` |
| **Phạm vi tác động** | Tại thời điểm đánh giá, mọi phép thử chạy trong thư mục tạm và `olympiadbook.sty`, `main.tex` chưa bị sửa (đã đối chiếu SHA-256). |
| **Trạng thái vá** | **Đợt 1: 2026-11-09 10:02; đợt 2: 10:16; đợt 3: 11:13; đợt 4: 11:38; đợt 5: 11:53 (UTC+7), trên v2.0.** Xem mục “Trạng thái vá” ngay dưới đây. Bản trước đợt 1: `olympiadbook.sty.bak-2026-11-09`; trước các đợt 2, 3, 4, 5: `…-dot1`, `…-dot2`, `…-dot3`, `…-dot4`. |

---

## Trạng thái vá (cập nhật 2026-11-09)

Theo quyết định của chủ dự án, các bản vá được áp **trên v2.0**, không chuyển sang v3.1. Khai báo trong gói vẫn ghi v2.0. Các mục 1–7 giữ nguyên nhận định và điểm số tại thời điểm đánh giá, tức là mô tả bản **trước khi vá**; số dòng trong các bảng cũng theo bản đó.

| ID | Nội dung | Trạng thái | Bản vá | Kiểm chứng sau vá |
|---|---|:---:|:---:|---|
| B1 | `[` đầu lời giải bị nuốt thành tiêu đề | ✅ Đã vá | F1 | `[0,1]` in đúng |
| B2 | `similarprob[Tên]` in `.code` | ✅ Đã vá | F3 | In đúng tên |
| B3 | `similarprob` mất đáp số khi in tại chỗ | ✅ Đã vá | F2 | Đáp số, tiêu đề hiện đúng |
| B4 | `examonly` lộ lời giải ngoài `problem` | ✅ Đã vá | F10 | Không còn trong PDF |
| B5 | Liên kết bài toán sai trang | ✅ Đã vá | F5 | 8/25 → 0/25 |
| B6 | `problem` ngoài `examset`; in lời giải trước đề | ✅ Đã vá | F11 | Báo lỗi / có cảnh báo |
| B7 | `dokho` sai gây lỗi TeX | ✅ Đã vá | F7 | Cảnh báo, coi như 0 |
| B8 | Xung đột tên | ✅ Đã vá | F6, F12 | `siunitx`, `\lcm`, `\abs`, `\R`, `\newtheorem{lemma}` (cả đếm chung), `{remark}` đều qua |
| B9 | Đếm điểm trùng (`tabularx`, `\score` + `\markitem`) | ✅ Đã vá | F13 | `tabularx` đếm 1 lần; `\score` và `\markitem` đối chiếu riêng |
| B10 | `\printexamstats` khi chưa có đề | ✅ Đã vá | F9 | 0 lỗi |
| B11 | `\printallhints` + `\printallsolutions` trùng nhãn | ✅ Đã vá | F14 | pdfTeX: 0 nhãn trùng, 0 đích trùng |
| B12 | `lemma` trong đề bài trùng đích PDF | ✅ Đã vá | F15 | pdfTeX: 0 đích trùng |
| B13 | Đề không có lời giải vẫn có banner rỗng | ✅ Đã vá | F16 | Không còn banner rỗng và nút dẫn tới đó |
| B14 | Tuỳ chọn `font`, `examstart`, `printmodel` sai không báo | ✅ Đã vá | F17 | Cả 3 báo lỗi rõ giá trị sai |
| B15 | Điểm không phải số; `tongdiem` không đối chiếu | ✅ Đã vá | F18 | Có cảnh báo; `tongdiem={14 diem}` đúng thì không cảnh báo |
| B16 | Số thập phân không nhất quán | ✅ Đã vá | F8, F19 | Tổng in `6,5đ`; `diem=1,5` không ngoặc được nhận thành 1,5 điểm; `dokho=2,5` vẫn báo lỗi rõ. `tongdiem` vẫn phải đặt trong ngoặc |
| B17 | Không kiểm tra lớp tài liệu | ✅ Đã vá | F20 | `article` (có cảnh báo, kèm bảng cuối sách) và `memoir` đều biên dịch được, 0 lỗi |
| B18 | Tên đề dài tràn đầu trang | ✅ Đã vá | F21 | Khoá `tenngan`/`shorttitle`; tên quá dài chỉ in “Đề số N” và cảnh báo; hết cảnh báo fancyhdr |
| B19 | `mode=inline` bị overfull | ✅ Đã vá | F22 | 3–4 overfull → 0 trên cả 3 engine; số trang 26 → 24 |
| B20 | `\predisplaypenalty` ngược chú thích | ✅ Đã vá | F23 | Đặt 10000; số trang `main.tex` không đổi |
| B21 | `\Needspace` trong hộp | ✅ Đã vá (phòng ngừa) | F24 | Chưa dựng lại được lỗi; file thử cho số trang giống trước |
| B22 | Đầu trang sai ở `examstart=flow` | ✅ Đã vá | F25, F26 | Đã dựng lại cả hai trường hợp (bài mới và đuôi bài bị ngắt trước đề mới): “Đề số 2” → “Đề số 1”, phân trang không đổi |
| D1 | Khoảng cách từ trên bìa và trang Phần | ✅ Đã vá | F4 | Đã xem lại ảnh |
| D2 | Mục lục lặp mỗi đề hai lần | ✅ Đã vá | F27 | Mỗi đề một dòng; dấu trang PDF ở Phần 2 vẫn giữ |
| D3 | `font=pagella` lệch font toán, sans | ✅ Đã vá | F28 | XeTeX, LuaTeX: Pagella Math + Heros, 0 thiếu glyph, 0 overfull |
| D4 | Thiếu bleed, TrimBox/BleedBox, dấu xén | ✅ Đã vá | F29 | Tuỳ chọn mới `bleed`, `cropmarks`; hộp đúng trên cả 3 engine, 3 khổ; cắt về khổ thành phẩm khớp bản thường (lệch dưới 0,2% điểm ảnh) |
| D5 | Thiếu `/Lang`; PDF chưa gắn thẻ | 🟡 Một phần | F30 | `/Lang` đã có. **Chưa gắn thẻ**: cần `\DocumentMetadata` trước `\documentclass`, ngoài tầm một gói |
| D6 | Trang trắng khi đọc màn hình | ✅ Đã vá | F31 | Tuỳ chọn `screen=true`: 30 → 23 trang; mặc định không đổi |
| D7 | Tên Phần ngắt để lại từ lẻ | ✅ Đã vá | F32 | “HƯỚNG DẪN / & LỜI GIẢI”; `\\` của người dùng được tôn trọng |
| D8 | Tương phản khi in xám | 🟡 Một phần | F33 | Tương phản tính toán của màu nhấn trên nền trắng từ 3,2–5,3 lên 5,74, trên nền nhạt từ 2,8–4,4 lên 4,75. **Chưa in thử trên giấy** |
| A1 | Kiểm tra ngữ cảnh sử dụng | ✅ Đã vá | F34 | Lồng `examset`, lồng `problem` báo lỗi; đề sau lệnh in có cảnh báo |
| A2 | Bộ phân phối `cap/ren/skip` | ✅ Đã vá | F35 | Chính sách tách riêng trong `\ob@setnmode`; đầu ra không đổi |
| A3 | Mã thừa | ✅ Đã vá | F36 | Bỏ `\ob@anchor`, `\ob@nname`, chú thích mồ côi |
| A4 | `xparse` thừa | ✅ Đã vá | F37 | Bỏ; đầu ra không đổi |
| A5 | Quy ước tên expl3 | ✅ Đã vá | F38 | Biến và hàm chỉ dùng trong expl3 mang `__ob_`; hàm được mã LaTeX2e gọi giữ `\ob@…` theo quy ước ghi trong gói |
| A6 | Thông báo lỗi tập trung theo `lang` | ✅ Đã vá | F39 | Một bảng, hai ngôn ngữ, không còn thông báo rải rác. Tiếng Việt **cố ý không dấu** vì đi qua console và log |
| A7 | API thiếu tiền tố | 🟡 Một phần | F40 | Có `mathmacros=false`. `\score`, `\markitem` vẫn không có tiền tố để không làm hỏng tài liệu đã viết |
| A8 | Tài liệu người dùng | ✅ Đã làm | – | `HuongDan_olympiadbook.md` |
| A9 | Kiểm thử hồi quy | ✅ Đã làm | – | `tests/run_tests.py`: 76 ca, đạt 76/76; bản v2.0 gốc không đạt 39 trên 50 ca (không tính ma trận, trước khi thêm 1 ca) |
| A10 | Tệp phụ làm đầy thư mục | 🟡 Một phần | F41 | Tuỳ chọn `auxdir`, mặc định không đổi, thư mục phải có sẵn vì TeX không tạo hoặc kiểm tra được. **Chưa gộp tệp** và tệp cũ chưa tự xoá (dùng `latexmk -c`) |

**Hồi quy sau đợt 5:** bộ `tests/run_tests.py` đạt 76/76 trên chính file đã cài (51 ca chức năng và 25 cấu hình `main.tex`). So chữ của 5 cấu hình `main.tex` với trước đợt 5: không khác dòng nào.

**Hồi quy sau đợt 4:** 28/28 cấu hình `main.tex` (20 cũ và 8 mới cho `bleed`, `cropmarks`, `screen`, Pagella trên LuaTeX) không lỗi, không cảnh báo của gói. So với trước đợt 4, bản mặc định chỉ đổi đúng 2 trang: mục lục và trang Phần 2; bìa giữ nguyên. Các bản `inline` có 24 trang (trước đợt 3 là 26, do F22). Liên kết bài toán sai 0/25. Trong 73 file thử (61 file cũ và 12 file mới), các file còn báo lỗi gồm: giới hạn verbatim đã ghi ở mục 4 (3 file) và các lỗi có chủ đích: khoá sai (3 file, gồm `dokho=2,5`), 3 tuỳ chọn sai giá trị (F17), `problem` ngoài `examset` (F11).

**Thay đổi hành vi do bản vá:**

- `[…]` làm tiêu đề phải nằm ngay trên dòng `\begin{solution}` (F1).
- Định nghĩa của người dùng cho `\R`, `\lcm`… được ưu tiên hơn của gói (F6).
- `problem` ngoài `examset` giờ dừng với lỗi thay vì mất lời giải trong im lặng (F11).
- Nếu người dùng tự định nghĩa `lemma`, `claim`, thì bản của họ được dùng. Nếu tự định nghĩa `remark`, `extension`, `commentary`, `generalization`, `similarprob`, gói sẽ cảnh báo và nội dung đó **ở lại Phần 1**, không chuyển sang Phần 2 (F12).
- `\score` và `\markitem` trong cùng lời giải giờ được xem là hai cách ghi cùng một thang điểm, mỗi tổng đối chiếu riêng với điểm của bài (F13).
- Khi gọi cả `\printallhints` và `\printallsolutions`, nút “Lời giải” trỏ tới lần in đầu tiên (F14).
- Nút và số trang lời giải dựa vào `.aux`, nên chỉ xuất hiện từ lượt biên dịch thứ hai (F16).
- Khoá sai của `problem` giờ báo bằng thông điệp của gói, liệt kê các khoá hợp lệ (F19).
- Tên đề rộng hơn dòng đầu trang mà không có `tenngan` thì đầu trang chỉ in “Đề số N” (F21).
- Ở `mode=inline`, vạch trái của đề nằm ra ngoài khối chữ 5pt để chữ giữ đủ bề rộng (F22).
- `\predisplaypenalty=10000` cấm ngắt trang ngay trước công thức; tài liệu dài có thể đổi vị trí ngắt trang ở vài chỗ (F23).
- Mục lục không còn dòng từng đề dưới Phần 2; số trang lời giải vẫn nằm ở dòng của đề (F27).
- `font=pagella` trên XeTeX/LuaTeX nạp `unicode-math` và đổi chữ không chân sang TeX Gyre Heros (F28).
- Với `cropmarks=true`, trang PDF lớn hơn khổ thành phẩm 2×(bleed + 7mm) mỗi chiều (F29).
- Bản `print=true` xám dùng màu nhấn và chữ phụ đậm hơn; các theme vì thế gần nhau hơn khi in xám (F33).
- Lồng `examset` hoặc `problem` giờ báo lỗi (F34).
- Với `lang=en`, thông báo lỗi và cảnh báo của gói chuyển sang tiếng Anh (F39).

`main.pdf` trong thư mục chưa được biên dịch lại sau khi vá.

---

## 1. Kết luận

**Tổng điểm: 6,5/10.** Đây là điểm nhận định của người đánh giá, không phải số đo.

Gói có kiến trúc tốt, thiết kế đẹp và chạy ổn định với tài liệu viết đúng mẫu: 20/20 cấu hình biên dịch không lỗi, kể cả sách 60 đề. Điểm yếu nằm ở **các đường đi lệch khỏi file mẫu**. Một số lỗi làm **sai nội dung mà không báo gì**, nguy hiểm hơn lỗi biên dịch vì chỉ phát hiện được khi đọc kỹ bản in.

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|:---:|---|
| Kiến trúc luồng dữ liệu | 8,5 | Ghi nguyên văn ra tệp phụ rồi nạp lại; bền, chịu được tải lớn |
| Tính đúng của nội dung | 5,5 | 6 lỗi mức cao, phần lớn âm thầm |
| Chịu lỗi người dùng | 4,5 | Nhiều giá trị sai không được kiểm tra hoặc báo lỗi rất khó hiểu |
| Tương thích gói/lớp | 6 | Gói phổ biến phần lớn chạy được; xung đột `siunitx` và lệnh tự định nghĩa |
| Thiết kế, chữ | 8 | Đồng bộ, 4 theme tốt; bìa và trang Phần có lỗi khoảng cách từ |
| Sẵn sàng in công nghiệp | 5,5 | Quy đổi màu đúng; thiếu bleed, TrimBox |
| Hiệu năng, quy mô | 8 | 333 trang: 99 giây lượt đầu, 36–44 giây các lượt sau |
| Bảo trì, tài liệu, kiểm thử | 4 | Không có tài liệu hướng dẫn và bộ kiểm thử đi kèm trong thư mục |

### Quyết định cần làm trước tiên

Thư mục `Books_Olympiad` đang chứa **v2.0**, trong khi tệp zip cạnh đó đã có **v3.1** (khoảng 105 KB, thêm `olympiadbook-design.sty` và `olympiadbook-semantic.sty`). Tệp v2.0 có ngày sửa 05/11, muộn hơn zip (03/11), nhưng phần khai báo vẫn ghi ngày 30/10.

**Khuyến nghị:** lấy v3.1 làm nền, chuyển sang đó các chỉnh sửa ngày 05/11 (nếu có), rồi vá những lỗi mà v3.1 vẫn còn (cột “v3.1” ở mục 4). v3.1 đã tự sửa được neo liên kết, kiểm tra tuỳ chọn `font`/`examstart`, mục lục trùng lặp và font toán của preset. Vá trực tiếp trên v2.0 sẽ làm hai nhánh càng lệch nhau.

---

## 2. Cách kiểm chứng

| Hạng mục | Quy mô | Kết quả |
|---|---|---|
| Ma trận biên dịch `main.tex` | 20 cấu hình: 3 engine; `mode`, `print`, `paper`, `lang`, `theme`, `font`, `examstart`, `marks`/`tags` | **20/20 không lỗi**, không thiếu glyph |
| File thử nhắm từng nghi vấn | 61 file, chạy trên cả v2.0 và v3.1 | Kết quả ở mục 4 và 7 |
| Sách lớn | 60 đề, 360 bài, 1.440 tệp phụ | 333 trang, 0 lỗi, PDF 1,1 MB |
| Tên tệp có dấu cách; `latexmk -outdir` | 2 trường hợp | Đều đúng |
| Đích liên kết | So trang của `\label` với trang của đích PDF | Xem B5 |
| Hệ màu | Đếm toán tử màu trong PDF | `print=true`: không còn RGB |
| Xem trực quan | Toàn bộ 30 trang bản đầy đủ | Xem mục 6 |
| Thử bản vá | 9 nhóm bản vá trên bản sao, chạy lại 61 file + 5 cấu hình `main.tex` | Xem mục 8 |

Các mức trong báo cáo: **Xác nhận** là đã dựng lại được; **Suy luận** là chỉ rút ra từ đọc mã.

---

## 3. Điểm mạnh nên giữ

1. **Luồng ghi nguyên văn** (mục 17). Chỉ một `\newwrite`, mở rồi đóng ngay cho từng bản ghi: 1.440 bản ghi không cạn file handle. `\verb`, `listings`, `#`, `%` và ký tự Việt ở đầu lời giải đều qua được (đã thử cả pdfLaTeX).
2. **Soạn đề và lời giải cùng một chỗ**, tự gom sang Phần 2, nên một nguồn sinh được ba sản phẩm qua `mode`.
3. **Cơ chế chấm điểm:** tự đối chiếu tổng `\score` với điểm của bài và cảnh báo khi lệch; `\ifmeasuring@` chặn đếm đôi trong `align`/`gather`.
4. **Tra cứu:** mục lục kép, bảng thống kê, bảng chuyên đề, nút liên kết hai chiều.
5. **Hệ màu theo token:** 4 theme; `print=true` quy đổi sạch sang xám hoặc CMYK.
6. **Đa engine thực sự:** số trang XeTeX, LuaTeX, pdfTeX trùng nhau (30 trang).
7. **Tương thích khá:** `babel`, `polyglossia`, `unicode-math`, `cleveref`, `physics`, `tkz-euclide`, `pgfplots`, `tabularx`, `mdframed` đều nạp được sau gói (mới kiểm tra biên dịch, chưa kiểm tra chức năng).

---

## 4. Lỗi đã phát hiện

Cột v3.1: **Còn** / **Đã sửa** / **–** (chưa đo). Cột “Vá” cho biết bản vá ở mục 8 đã chạy thử hay chưa.

### Mức cao — sai nội dung, rò đáp án, liên kết sai

| ID | Vấn đề | Vị trí | Bằng chứng | v3.1 | Vá |
|---|---|---|---|:---:|:---:|
| **B1** | Lời giải có dòng đầu bắt đầu bằng `[` bị nuốt thành tiêu đề, **không báo lỗi** | dòng 1041–1042, 1055 | Dòng `[0,1] la doan` in thành `Lời giải (0,1) la doan`: mất dấu ngoặc và mất nội dung | Còn | F1 ✔ |
| **B2** | `similarprob[Tên riêng]` in ra chữ **`.code`** thay vì tên | 1074 | `\def` giữ tham chiếu tới `\pgfkeyscurrentname`, biến này đổi khi tcolorbox xử lý khoá | Còn | F3 ✔ |
| **B3** | Ở chế độ in tại chỗ, `similarprob[dapso=…]` **mất đáp số**, tiêu đề thành `.code`. Lỗi có ngay trong `main.tex` với `mode=inline` | 1031 | pgfkeys nhận macro `\ob@nopt` chưa khai triển, coi như một khoá lạ | Còn | F2 ✔ |
| **B4** | `mode=examonly` **làm lộ lời giải** nếu `solution` đặt ngoài `problem`, trái với mô tả “mọi lời giải bị loại bỏ” | 995–1003 | Chuỗi đánh dấu xuất hiện trong PDF bản chỉ-đề | Còn | F10 ✔ |
| **B5** | Liên kết tới bài toán **nhảy sang trang trước**: neo đặt trước quyết định ngắt trang | 891, 902–903 | Sách mẫu 25 bài: **8/25 neo sai trang** | Đã sửa | F5 ✔ |
| **B6** | Bài toán ngoài `examset`, hoặc `\printallanswers` gọi trước các đề: **lời giải biến mất, không cảnh báo** | 887, 1268 | 1 trang, 0 cảnh báo | Còn | F11 ✔ |

### Mức trung bình — dừng biên dịch, báo lỗi khó hiểu, số liệu sai

| ID | Vấn đề | Vị trí | Bằng chứng | v3.1 | Vá |
|---|---|---|---|:---:|:---:|
| **B7** | `dokho=2.5`, `dokho=` hoặc chữ gây lỗi TeX thô (`Missing = inserted for \ifnum`), trong khi `\ob@dadd` lại chấp nhận số thập phân | 460–471, 878, 890 | 2–4 lỗi mỗi trường hợp | Còn | F7 ✔ |
| **B8** | Xung đột tên: nạp `siunitx` sau gói báo `\ang already defined`; người dùng tự định nghĩa `\lcm`, `\abs`, `\R` cũng lỗi. `\newtheorem{lemma}`, `{remark}` lỗi | 1399–1423, 1064, 1104 | 6 trường hợp | Còn | F6, F12 ✔ |
| **B9** | Đếm điểm trùng: `\score` trong `tabularx` bị cộng 3 lần; `\score` và `\markitem` cùng một lời giải bị cộng dồn | 1148, 1172 | Bài 1 điểm báo tổng 3; bài 1,5 điểm báo 2,25 | Còn | F13 ✔ |
| **B10** | `\printexamstats` khi chưa có đề: 100 lỗi `Misplaced \noalign`, **không ra PDF** | 1376–1377 | 100 lỗi, 0 trang | Còn (2 lỗi) | F9 ✔ |
| **B11** | Gọi `\printallhints` rồi `\printallsolutions` (hai lệnh được tài liệu hoá): nhãn trùng | 1218 | `Label ob@pans@1.1 multiply defined` | Còn | F14 ✔ |
| **B12** | `lemma` đặt trong đề bài: đích PDF trùng tên giữa các bài vì `ob@uid` chưa tăng | 979, 1109 | pdfTeX: `destination with the same identifier` | – | F15 ✔ |
| **B13** | Đề không có lời giải vẫn có banner rỗng ở Phần 2 và nút “Xem lời giải” dẫn tới trang đó | 786, 1249–1263 | Banner “LỜI GIẢI \| ĐỀ SỐ 1” không có nội dung | – | F16 ✔ |
| **B14** | `font`, `examstart`, `printmodel` sai giá trị bị bỏ qua âm thầm, trong khi `theme`, `paper`, `lang`, `mode` có kiểm tra | 47, 52, 73, 224–227 | 0 lỗi, 0 cảnh báo | Sửa 2/3 (`printmodel` còn) | F17 ✔ |
| **B15** | Điểm không phải số (`diem={7 điểm}`) bị loại khỏi thống kê không báo; `tongdiem` không được đối chiếu với tổng điểm các bài (`tongdiem=20`, bài 7 điểm: 0 cảnh báo) | 410–419, 759 | 0 cảnh báo | Còn | F18 ✔ |
| **B16** | Số thập phân không nhất quán: nhập `+3,25đ` nhưng tổng in `6.5đ`. Viết `diem=1,5` không có ngoặc thì báo khoá lạ `/ob/prob/5` | 401, 433–434 | Xem đầu ra `Tổng: 6.5đ` | Còn | F8, F19 ✔ |
| **B17** | Lớp tài liệu không được kiểm tra: `article` + `\printexamstats` báo `Undefined control sequence`; `memoir` báo xung đột tuỳ chọn `changepage` | 121, 1284 | Đã dựng lại | Còn | F20 ✔ |

### Mức thấp

| ID | Vấn đề | Vị trí | Trạng thái |
|---|---|---|---|
| **B18** | Tiêu đề đề thi dài làm tràn đầu trang: fancyhdr đòi `headheight` 47pt, không có tên rút gọn | 823, 184 | Xác nhận; v3.1 có `shorttitle`. Đã vá (F21) |
| **B19** | `mode=inline` có 3–4 overfull, tối đa 19pt, do hộp đề thụt vào 12pt | 843 | Xác nhận. Đã vá (F22) |
| **B20** | `\predisplaypenalty=9000` thấp hơn giá trị mặc định 10000, nên *cho phép* ngắt nhiều hơn, ngược với chú thích “tránh” | 207 | Suy luận từ mã. Đã vá (F23) |
| **B21** | `\Needspace` đặt trong hộp `tcolorbox` (ví dụ `probfigure` trong đề) tính theo trạng thái trang ngoài, có thể quyết định sai | 1127 | Suy luận, chưa dựng lại được. Đã thêm phòng ngừa (F24) |
| **B22** | `examstart=flow`: `\rightmark` lấy mark đầu trang nên trang lẻ có đề mới có thể mang tên đề mới dù trang mở đầu bằng đuôi đề cũ | 568, 823 | Đã dựng lại khi vá. Đã vá (F25, F26) |

### Giới hạn của cơ chế verbatim cần ghi vào tài liệu

Chú thích ở dòng 13 viết “an toàn tuyệt đối”, nhưng thực tế còn các giới hạn sau:

- Chữ đứng sau `\end{hint}` trên cùng dòng **bị mất**. *(Đính chính: LaTeX có ghi `Characters dropped after \end{...}` vào log; bản đầu của báo cáo ghi nhầm là “không báo”.)*
- `\end{hint}\begin{solution}` trên một dòng gây **16 lỗi**.
- Dòng `\end{solution}` nằm trong khối `verbatim` của lời giải làm kết thúc sớm: 7 lỗi.
- Không bọc được `solution` trong macro: `File ended while scanning`.

Nên phát hiện trường hợp có chữ thừa và đưa ra cảnh báo, đồng thời sửa lại chú thích.

---

## 5. Kiến trúc và chất lượng mã

> Trạng thái A1–A10 sau khi vá: xem mục “Trạng thái vá” ở đầu báo cáo.

| # | Nhận xét | Đề xuất |
|---|---|---|
| A1 | Không kiểm tra thứ tự sử dụng (`problem` ngoài `examset`, in lời giải trước đề) | Thêm kiểm tra ngữ cảnh, báo `\PackageError` bằng tiếng Việt có hướng dẫn sửa |
| A2 | Bộ phân phối `cap/ren/skip` chỉ dựa vào `\ifob@inprob`, không phân biệt loại nội dung | Tách quy tắc: `sol`/`hint` luôn `skip` khi `examonly`; `note` tuỳ chính sách |
| A3 | `\ob@anchor` là lệnh rỗng còn gọi ở 4 chỗ; `\ob@nname` gán nhưng không dùng; chú thích mồ côi dòng 450 | Dọn bỏ |
| A4 | `\RequirePackage{xparse}` thừa với mốc LaTeX 2022 mà gói yêu cầu | Bỏ |
| A5 | expl3 dùng tên `\ob@…` lẫn `\g_ob_…`, không theo quy ước `__ob_` | Thống nhất khi tái cấu trúc |
| A6 | Thông báo lỗi tiếng Việt không dấu, tiếng Anh lẫn lộn | Tập trung một bảng thông báo, theo `lang` |
| A7 | API thiếu tiền tố (`\score`, `\markitem`, `\R`, `\ang`) | Đẩy macro toán sang tuỳ chọn `mathmacros=true|false` |
| A8 | Không có tài liệu người dùng; `main.tex` là nguồn hướng dẫn duy nhất | Viết README hoặc `.dtx`: tuỳ chọn, môi trường, giới hạn |
| A9 | Không có kiểm thử hồi quy trong `Books_Olympiad` | Đưa các file thử (mục 7, bước 4) thành bộ test |
| A10 | Hàng nghìn tệp `*-ob-*` nằm cạnh nguồn; tệp cũ không tự xoá khi bớt lời giải | Chuyển vào thư mục con hoặc gộp một tệp cho mỗi đề |

**Tính năng còn thiếu, xếp theo giá trị:**

1. In lời giải theo từng đề (`\printexamanswers{n}`) và đặt lời giải ngay sau đề.
2. Môi trường `theorem`, `definition`, `corollary`.
3. Tên rút gọn đề thi cho đầu trang và mục lục (`shorttitle`). *Đã có cho đầu trang (F21); mục lục chưa dùng.*
4. Tuỳ chọn trắc nghiệm hoặc nhiều ý có điểm riêng.
5. Tuỳ chọn bản màn hình (`openany`, bỏ trang trắng). *Đã có: `screen=true` (F31).*

---

## 6. Thiết kế và in ấn

| # | Vấn đề | Trạng thái | Đề xuất |
|---|---|---|---|
| D1 | **Bìa và trang Phần: khoảng cách giữa các từ gần như biến mất** (“Họcsinhgiỏi”). TikZ `align=left` đặt `\spaceskip.3333em` theo cỡ chữ lúc mở node, nên chữ 34pt vẫn dùng khoảng trắng của chữ 11pt | Xác nhận; nguồn ở `tikz.code.tex:1167` | F4 ✔ (đã xem lại ảnh, khoảng cách đúng) |
| D2 | Mục lục liệt kê mỗi đề hai lần với cùng cặp số trang (Phần 1 và Phần 2) | Xác nhận; v3.1 đã bỏ. Đã vá (F27) | Bỏ dòng ở Phần 2 hoặc chỉ hiện trang giải |
| D3 | `font=pagella` trên XeTeX/LuaTeX: chữ Palatino nhưng toán vẫn Computer Modern, sans vẫn Latin Modern | Xác nhận bằng `pdffonts`; v3.1 có preset đầy đủ. Đã vá (F28) | Dùng `unicode-math` + TeX Gyre Pagella Math |
| D4 | Bìa và trang Phần tô tràn mép nhưng **không có bleed**; PDF không có TrimBox/BleedBox | Xác nhận. Đã vá (F29) | Thêm `bleed=3mm`, đặt TrimBox/BleedBox, tuỳ chọn dấu xén |
| D5 | Thiếu `/Lang` trong PDF; PDF chưa gắn thẻ | Xác nhận. Vá một phần (F30) | `\hypersetup{pdflang=vi}`; dùng lớp ngữ nghĩa của v3.1 cho bản tiếp cận |
| D6 | 6/30 trang của mẫu trắng do `openright` | Đúng chuẩn sách in, lãng phí khi đọc màn hình. Đã thêm `screen=true` (F31) | Xem tính năng 5 ở mục 5 |
| D7 | Tiêu đề 2 cấp dùng chung sans bold; “HƯỚNG DẪN & LỜI / GIẢI” ngắt dòng để lại một từ lẻ | Quan sát. Đã vá (F32) | Giảm cỡ chữ hoặc cho phép ngắt thủ công qua tham số tuỳ chọn |
| D8 | In xám: `ob@accent` và `ob@gray` có thể gần nhau, chú thích màu nhạt | Đã chỉnh theo tính toán (F33); chưa đo trên giấy | In thử trước khi chốt theme |

---

## 7. Lộ trình đề xuất

**Bước 1 — Chốt nền.** ✅ Đã chốt: vá trên v2.0.

**Bước 2 — Vá lỗi sai nội dung (P0).** ✅ Đã xong: B1, B2, B3, B4, B5, B6.

**Bước 3 — Chặn lỗi người dùng (P1).** ✅ Đã xong: B7, B8, B10, B11, B13, B14, B15, D1. B16, B17 và B18–B22 đã xong. Còn lại: cảnh báo cho chữ thừa sau `\end{…}`.

**Bước 4 — Nền móng bảo trì (P1).** ✅ Đã có `HuongDan_olympiadbook.md` và `tests/run_tests.py`. Từ nay chạy lại bộ kiểm thử mỗi lần sửa gói.

**Bước 5 — In ấn (P2).** ✅ D4 và `/Lang` của D5 đã xong. Còn lại: in thử trên giấy, kiểm tra PDF với yêu cầu cụ thể của nhà in, gắn thẻ PDF nếu cần.

**Bước 6 — Tính năng (P2).** Theo danh sách ở mục 5. (B9, B12 đã vá ở đợt 2.)

---

## 8. Bản vá đã áp dụng

F1–F11 (đợt 1), F12–F18 (đợt 2), F19–F25 (đợt 3), F26–F33 (đợt 4) và F34–F41 (đợt 5), bốn đợt sau ở cuối mục này, đã được áp vào `olympiadbook.sty` v2.0 sau khi chạy thử trên bản sao. Kết quả xem mục “Trạng thái vá” ở đầu báo cáo.

**F1 — `[` đầu dòng không bị coi là tiêu đề** (B1). Dấu `!` cấm xparse bỏ qua khoảng trắng và xuống dòng. `[Cách 1]` viết ngay sau `\begin{solution}` vẫn hoạt động.

```latex
\NewDocumentEnvironment{solution}{!O{}}{\ob@env@begin{sol}{solution}{#1}}{\ob@env@end}
\NewDocumentEnvironment{hint}{!O{}}{\ob@env@begin{hint}{hint}{#1}}{\ob@env@end}
% trong \ob@defpublic:
\NewDocumentEnvironment{#1}{!O{}}{\ob@env@begin{note}{#1}{##1}}{\ob@env@end}
```

**F2 — truyền đúng tham số khi in tại chỗ** (B3), thay dòng 1031:

```latex
\edef\ob@tmp{\noexpand\begin{\ob@nrenv}[{\unexpanded\expandafter{\ob@nopt}}]}\ob@tmp
```

**F3 — chốt giá trị tiêu đề** (B2), thay dòng 1074:

```latex
/ob/sim/.unknown/.code={\expandafter\def\expandafter\ob@s@title\expandafter{\pgfkeyscurrentname}}}
```

**F4 — khôi phục khoảng cách từ trong node TikZ** (D1), thêm trước `\sffamily` ở tiêu đề bìa (dòng 671) và trang Phần (dòng 629):

```latex
{\spaceskip\z@\xspaceskip\z@\sffamily\bfseries\fontsize{34}{40}\selectfont\ob@booktitle\par}%
```

**F5 — đặt neo sau quyết định ngắt trang** (B5). Trong `\ob@problem@begin`, chuyển `\Needspace{6\baselineskip}\begin{ob@pbox}` lên **trước** `\refstepcounter{problem}`. Kết quả: 8/25 neo sai giảm còn 0/25.

**F6 — trì hoãn macro toán tới cuối phần mở đầu** (B8). Bọc mục 26 trong `\AtEndPreamble{…}` và đổi `\DeclareMathOperator{\lcm}{lcm}` thành `\providecommand*\lcm{\operatorname{lcm}}` (tương tự `\ord`, `\rad`, `\sgn`, `\id`). Kết quả: `siunitx` và các lệnh người dùng tự định nghĩa đều qua. Lưu ý: khi đó định nghĩa của người dùng được ưu tiên.

**F7 — kiểm tra độ khó** (B7). Gọi `\ob@checkdiff` ngay sau `\pgfkeys{/ob/prob/.cd,#1}`:

```latex
\ExplSyntaxOn
\cs_new_protected:Npn \ob@checkdiff
  {
    \exp_args:NnV \regex_match:nnF { \A [0-5] \Z } \ob@q@diff
      {
        \PackageWarning { olympiadbook }
          { dokho~phai~la~so~nguyen~0..5;~bo~qua~gia~tri~`\ob@q@diff' }
        \def \ob@q@diff {0}
      }
  }
\ExplSyntaxOff
```

**F8 — dấu phẩy thập phân khi `lang=vi`** (B16). Thay `\ob@msshow`, `\ob@sumshow`, `\ob@totshow` bằng lệnh `protected` gọi hàm sau (`\ob@sumshow` chỉ dùng trong ô bảng nên an toàn):

```latex
\cs_new_protected:Npn \ob@showdec #1
  {
    \tl_set:Ne \l_ob_tmp_tl { \fp_eval:n {#1} }
    \str_if_eq:eeT { \OB@lang } { vi } { \tl_replace_all:Nnn \l_ob_tmp_tl { . } { , } }
    \l_ob_tmp_tl
  }
```

**F9 — bảng thống kê khi chưa có đề** (B10). Chuyển `\setcounter{ob@ie}{0}` ra **trước** `\begin{longtable}`.

**F10 — chặn lời giải ngoài `problem` ở `mode=examonly`** (B4), nhánh `\else` của `\ifob@inprob` trong `\ob@env@begin`:

```latex
\else
  \def\ob@nmode{ren}%
  \ifob@answers\else\ifob@inline\else
    \ifdefstring{\ob@nkind}{note}{}{\def\ob@nmode{skip}}%
  \fi\fi
\fi
```

**F11 — báo lỗi khi dùng sai thứ tự** (B6):

```latex
% đầu \ob@problem@begin
\ifnum\c@exam=0
  \PackageError{olympiadbook}{Moi problem phai nam trong examset}%
    {Dat \string\begin{problem} ben trong \string\begin{examset}; neu khong, loi giai se bi mat.}%
\fi

% đầu \ob@printall
\ifnum\value{exam}=0
  \PackageWarning{olympiadbook}{Chua co de thi nao truoc lenh in loi giai; khong co gi de in.\MessageBreak Hay dat lenh nay sau cac examset}%
\fi
```

### Đợt 2

| Bản vá | Lỗi | Cách làm |
|---|---|---|
| **F12** | B8 | Khai báo `lemma`, `claim` và các môi trường ghi chú trong `\AtEndPreamble`, bỏ qua nếu người dùng đã định nghĩa; `\ob@zerocnt` chỉ đặt lại bộ đếm khi nó tồn tại |
| **F13** | B9 | `\ob@ifdry` bỏ qua các lượt đo của amsmath và lượt thử của `tabularx`; tách tổng `\score` và tổng `\markitem`, đối chiếu từng tổng bằng `\ob@checkonesum`; `\markitem` không phải số có cảnh báo |
| **F14** | B11 | Neo và nhãn `ob@pans@…` chỉ tạo ở lần in đầu của mỗi bài |
| **F15** | B12 | Gọi `\ob@ans@reset` khi mở mỗi bài, nên `lemma`/`claim` trong đề có mã định danh riêng |
| **F16** | B13 | `\ob@printexam` kiểm tra nội dung trước khi in banner; nút, mục lục, bảng thống kê và bảng chuyên đề chỉ hiện trang giải khi nhãn tồn tại |
| **F17** | B14 | `\ob@checkchoice` kiểm tra `font`, `examstart`, `printmodel`; giá trị sai báo lỗi rồi dùng mặc định |
| **F18** | B15 | `\ob@ptscheck` cảnh báo điểm không phải số; `\ob@examptscheck` đối chiếu `tongdiem` (lấy số ở đầu chuỗi, ví dụ `21 điểm`) với tổng điểm các bài khi kết thúc đề |

### Đợt 3

| Bản vá | Lỗi | Cách làm |
|---|---|---|
| **F19** | B16 | Khoá lạ của `problem` đi qua `\ob@prob@unknown`: nếu là chữ số và khoá ngay trước là `diem` thì ghép lại thành `1,5`; ngược lại báo lỗi của gói |
| **F20** | B17 | Dùng `\strictpagecheck` thay tuỳ chọn `[strict]` (hết xung đột với `memoir`); lớp không có `\chapter` thì cảnh báo và bảng cuối sách dùng `\section*` |
| **F21** | B18 | Khoá `tenngan`/`shorttitle`; `\ob@setexammark` đo tên trước khi đặt đầu trang |
| **F22** | B19 | Chỉ ở `mode=inline`: bỏ `boxsep`, `boxrule`, lề trái của hộp đề, đặt vạch ra ngoài 5pt |
| **F23** | B20 | `\predisplaypenalty=10000` |
| **F24** | B21 | `\ob@needspace` bỏ qua `\Needspace` khi `\ifinner`, dùng cho `probfigure`, tiêu đề lời giải, `markscheme` |
| **F25** | B22 | Ở `examstart=flow`, đặt lại mark của đề ở đầu mỗi bài, sau khoảng cách trên hộp để không đổi phân trang |

### Đợt 4

| Bản vá | Lỗi | Cách làm |
|---|---|---|
| **F26** | B22 | Ở `examstart=flow`, nếu banner đề mới nằm giữa trang (`\pagetotal>0`) thì đặt lại mark đề cũ trước, để mark đầu tiên của trang là đề cũ |
| **F27** | D2 | Bỏ dòng mục lục ở Phần 2, thay bằng `\pdfbookmark` |
| **F28** | D3 | Với `font=pagella` trên XeTeX/LuaTeX: `unicode-math` + TeX Gyre Pagella Math, chữ không chân TeX Gyre Heros |
| **F29** | D4 | Tuỳ chọn `bleed`, `cropmarks`; geometry dùng `layout…` để giữ khổ thành phẩm; bìa và trang Phần tính theo toạ độ thành phẩm, phần tô tràn ra vùng bleed; TrimBox/BleedBox theo từng engine |
| **F30** | D5 | `\hypersetup{pdflang=…}` theo `lang` |
| **F31** | D6 | Tuỳ chọn `screen=true`: `\cleardoublepage` thành `\clearpage` |
| **F32** | D7 | `\ob@balancetitle` thu hẹp cột khi tên Phần dài hơn một dòng và không có `\\` |
| **F33** | D8 | Khi `print=true` hệ xám: `ob@accent` = 0,40; `ob@gray` = 0,33; tính lại `ob@tinta` |

### Đợt 5

| Bản vá | Mục | Cách làm |
|---|---|---|
| **F34** | A1 | Cờ `\ifob@inexam`, `\ifob@printed`; báo lỗi khi lồng, cảnh báo khi có đề sau lệnh in |
| **F35** | A2 | `\ob@setnmode` gom toàn bộ chính sách định tuyến vào một chỗ |
| **F36** | A3 | Xoá mã thừa |
| **F37** | A4 | Bỏ `\RequirePackage{xparse}` |
| **F38** | A5 | Đổi `\g_ob_`, `\l_ob_` thành `\g__ob_`, `\l__ob_`; `\ob@isnum`, `\ob@normnum`, `\ob@checkonesum` thành hàm `__ob_` |
| **F39** | A6 | Bảng `\ob@defmsg`; các lệnh `\ob@warn`, `\ob@warnnl`, `\ob@info`, `\ob@err` thay mọi lời gọi trực tiếp |
| **F40** | A7 | Tuỳ chọn `mathmacros` |
| **F41** | A10 | Tuỳ chọn `auxdir` |

---

## 9. Các nghi vấn đã kiểm tra và loại bỏ

| Nghi vấn | Kết quả |
|---|---|
| Cạn `\write` hoặc bộ nhớ ở sách lớn | Không: 1.440 tệp phụ, 333 trang |
| Token đầu lời giải bị đọc trước làm hỏng `\verb`, `#`, chữ có dấu | Không, kể cả pdfLaTeX |
| Dòng đầu là chú thích `%` | Không ảnh hưởng nội dung |
| Tên tệp có dấu cách; `latexmk -outdir` | Hoạt động đúng |
| Mẫu ngắt từ tiếng Anh ngắt sai tiếng Việt | Không thấy ở các từ đã thử và trong 5 PDF mẫu; chỉ ngắt từ ngoại lai (“Dirich-let”) |
| `\score` đếm đôi trong `gather` | Không |

---

## 10. Giới hạn của đánh giá

- Chưa in thử trên giấy; nhận định in ấn chỉ dựa trên cấu trúc PDF và ảnh dựng.
- Chưa kiểm tra PDF/X, PDF/UA, trình đọc màn hình.
- Tương thích gói mới ở mức nạp gói và biên dịch tài liệu nhỏ.
- Cột v3.1 chỉ phản ánh các file thử trong báo cáo, chưa phải đánh giá toàn diện v3.1 (bản đó có thêm hệ thiết kế và lớp ngữ nghĩa).
- Điểm số ở mục 1 là nhận định; các lỗi trong mục 4 là phần có bằng chứng.

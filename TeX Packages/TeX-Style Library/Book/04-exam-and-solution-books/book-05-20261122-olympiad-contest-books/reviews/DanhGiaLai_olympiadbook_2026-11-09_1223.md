# Đánh giá lại `olympiadbook.sty` sau các đợt vá

| | |
|---|---|
| **Thời điểm đánh giá** | 2026-11-09 12:23 (UTC+7) |
| **Đối tượng** | `Books_Olympiad/olympiadbook.sty`, khai báo v2.0, 1.775 dòng, 82.131 byte, SHA-256 bắt đầu bằng `82bf66ba6cfbac2e` |
| **Mốc so sánh** | [Báo cáo lần đầu](DanhGia_olympiadbook_2026-11-09_0952.md), đánh giá bản gốc lúc 09:52 |
| **Môi trường** | TeX Live 2025 (XeTeX, LuaTeX, pdfTeX), latexmk 4.87, Windows 11 |
| **Phạm vi tác động** | Tại thời điểm đánh giá, mọi phép thử chạy trong thư mục tạm và tệp này là thay đổi duy nhất trong dự án. |
| **Trạng thái vá** | **R1, R2 vá lúc 13:10; R3–R9 lúc 13:23; R10–R16 lúc 13:30 (2026-11-09).** Gói hiện khai báo v2.1. Xem mục ngay dưới đây. Mọi bản sao lưu nay nằm trong `_backups/`: trước R1, R2 là `olympiadbook.sty.bak-2026-11-09-dot5`; trước R3–R9 là `…-dot6`; trước R10–R16 là `…-dot7`. |

---

## Trạng thái vá (cập nhật 2026-11-09 13:30)

Điểm số và nhận định ở các mục 1–7 mô tả bản **trước khi vá R1–R16**.

| ID | Trạng thái | Cách làm | Kiểm chứng sau vá |
|---|:---:|---|---|
| R1 | ✅ Đã vá | Trong các hộp của gói và `probfigure`, `table`/`figure` được đặt ngay tại chỗ, vẫn có `\caption` và `\label` | Đề bài, lời giải `inline`, `hint`, `remark`, `probfigure`: hết lỗi, nội dung và chú thích có trong PDF. Float ở ngoài hộp vẫn trôi như bình thường |
| R2 | ✅ Đã vá | Gọi `\selectcolormodel` sau khi nạp `xcolor` | `xcolor` nạp trước, `print=true`: 0 toán tử RGB ở cả xám và CMYK |
| R3 | ✅ Đã vá | Đo khối chữ bìa, tên sách tự giảm từ 34pt xuống tối đa 18pt | Tên sách 10 dòng nằm gọn vùng màu; không vừa thì cảnh báo. Bìa mẫu giống hệt từng điểm ảnh |
| R4 | ✅ Đã vá | Giá trị rộng hơn dòng thì được xuống dòng | Overfull 219pt → 0 |
| R5 | ✅ Đã vá | Sửa ví dụ trong tài liệu; ví dụ được đưa vào bộ kiểm thử | Biên dịch không cảnh báo |
| R6 | ✅ Đã vá | Kiểm tra `bleed`, `binding`; sai thì báo một lỗi rõ và dùng mặc định | `abc`, `-3mm` đều báo lỗi đúng tên tuỳ chọn. Đơn vị `em`, `ex` và biểu thức `\dimexpr` không được nhận |
| R7 | ✅ Đã vá | Khoá `examset` qua `.unknown`, theo `lang`; `tongdiem=20,5` được ghép lại | Số đứng sau khoá khác vẫn báo lỗi |
| R8 | ✅ Đã vá | Độ khó trung bình dùng `\ob@showdec` | `lang=vi`: `2,5`; `lang=en`: `2.5` |
| R9 | ✅ Đã vá | Với môi trường của gói, cảnh báo nêu rõ chữ bị bỏ; chỉ có chú thích `%` thì không báo | Môi trường khác giữ cảnh báo gốc của LaTeX |
| R10 | ✅ Đã vá | Đầu trang, chân trang, nhãn lề có nhánh riêng cho `oneside` | Hết cảnh báo fancyhdr; nhãn điểm nằm lề phải |
| R11 | ✅ Đã vá | Khai báo v2.1, ngày 2026/11/09; sửa chú thích đầu tệp; thêm `CHANGELOG.md` | Log ghi đúng phiên bản. Chữ “v2.0” trong nội dung minh hoạ của `main.tex` chưa đổi |
| R12 | ✅ Đã vá | Xoá macro thừa | – |
| R13 | ✅ Đã vá | Từ lần in thứ hai, `\label` của bản ghi bị bỏ qua | In hai lần: 0 nhãn trùng, kể cả nhãn trong `align` |
| R14 | ✅ Đã vá | Tuỳ chọn `fullref=true` (mặc định tắt) | `\ref` ra `2.1`, bổ đề ra `2.1.1`; khi tắt giữ số cũ |
| R15 | ✅ Đã vá | Phần 2 dùng `\cleardoublepage` khi `examstart=right` | Lời giải mỗi đề mở ở trang lẻ; mẫu `xe_right` từ 32 lên 34 trang |
| R16 | ✅ Đã xử lý | Chuyển 8 bản sao lưu vào `_backups/`, không xoá. Chưa đưa dự án vào git | Thư mục chính không còn tệp `.bak` |
| R17 | ⬜ Chưa vá | – | – |

**Đính chính R9:** mục 4 và báo cáo lần đầu ghi chữ sau `\end{...}` “mất không báo” là **sai**. LaTeX vẫn ghi `Characters dropped after \end{...}` vào log; phép thử lúc đó chỉ đếm cảnh báo của gói. Vấn đề thực là cảnh báo chung chung và báo nhầm khi sau `\end{...}` chỉ là chú thích `%`.

**Hồi quy:** `tests/run_tests.py` đạt **109/109** (84 ca chức năng và 25 cấu hình `main.tex`). Trước khi vá R1, R2: 8 trong 11 ca mới không đạt; trước R3–R9: 12 trong 16 ca mới không đạt; trước R10–R15: 5 trong 6 ca mới không đạt. So với trước khi vá, chữ của `main.tex` chỉ khác ở các số độ khó trung bình (R8).

**Thay đổi hành vi:**

- `table`/`figure` trong đề bài và trong các hộp không còn trôi, và tham số vị trí như `[ht]` bị bỏ qua. Nội dung nằm đúng chỗ viết.
- Tên sách dài được tự giảm cỡ chữ.
- `bleed`, `binding` âm hoặc sai đơn vị giờ báo lỗi.
- `examstart=right` giờ có thể thêm trang trắng ở Phần 2.

**Phát hiện thêm khi vá (R17, mức thấp):** chú thích in “Table 1”, “Figure 1” bằng tiếng Anh khi `lang=vi` nếu không dùng `babel`/`polyglossia`, vì gói chưa đặt `\tablename`, `\figurename`. Chưa vá.

Về điều kiện gửi nhà in ở mục 1: R2 đã xử lý xong, **vẫn cần in thử trên giấy**.

---

## 1. Kết luận

**Tổng điểm: 7,8/10** (lần đầu: 6,5/10). Đây là điểm nhận định, không phải số đo.

Mọi lỗi đã ghi ở lần đầu đều đã được xử lý hoặc có ghi rõ phần còn lại, và không phép thử nào cho thấy bản vá làm hỏng tính năng cũ. Tuy nhiên, thử ở các vùng trước đây chưa chạm tới đã phát hiện **thêm 3 lỗi mức cao hoặc trung bình-cao**. Gói đủ tốt để chế bản nội dung theo mẫu; **chưa nên gửi nhà in** khi chưa xử lý R2 và chưa in thử trên giấy.

| Tiêu chí | Lần đầu | Hiện tại | Lý do |
|---|:---:|:---:|---|
| Kiến trúc luồng dữ liệu | 8,5 | 8,5 | Giữ nguyên thiết kế tốt; định tuyến rõ hơn |
| Tính đúng của nội dung | 5,5 | 8 | 6 lỗi mức cao đã hết; còn R1 |
| Chịu lỗi người dùng | 4,5 | 7,5 | Có kiểm tra ngữ cảnh và thông báo theo `lang`; còn vài đường báo lỗi thô (R6, R7) |
| Tương thích gói, lớp | 6 | 7,5 | Hết xung đột đã biết; còn R2 |
| Thiết kế, chữ | 8 | 8 | Bìa, trang Phần, mục lục tốt hơn; còn tràn khi nội dung dài (R3, R4) |
| Sẵn sàng in công nghiệp | 5,5 | 7 | Có bleed, dấu xén, TrimBox/BleedBox; chưa in thử giấy, còn R2 |
| Hiệu năng, quy mô | 8 | 8 | 60 đề vẫn biên dịch tốt; xem mục 2 |
| Bảo trì, tài liệu, kiểm thử | 4 | 7,5 | Đã có tài liệu và bộ kiểm thử; thông tin phiên bản lỗi thời (R11) |

---

## 2. Số liệu đo lại

| Hạng mục | Lần đầu | Hiện tại |
|---|---|---|
| Bộ kiểm thử `tests/run_tests.py` | Bản gốc: 11/50 ca chức năng đạt | **76/76 đạt** (51 ca chức năng, 25 cấu hình) |
| Ma trận `main.tex` (20 cấu hình) | 20/20 không lỗi | 20/20 không lỗi |
| Liên kết tới bài toán sai trang | 8/25 | 0/25 |
| Overfull `mode=inline` | 3–4 cái, tối đa 19pt | 0 |
| `print=true` xám, cmyk | Không có RGB | Không có RGB, khi `xcolor` không nạp trước (xem R2) |
| Thiếu glyph | 0 | 0 |
| PDF có `/Lang` | Không | Có |
| Sách 60 đề, 360 bài | 331–333 trang, 0 lỗi | 331 trang, 0 lỗi |
| `main.pdf` trong thư mục | Bản cũ | Biên dịch 11:57, sau bản vá cuối: 30 trang, 0 lỗi, 0 cảnh báo của gói |

**Thời gian biên dịch:** không kết luận được. Đo xen kẽ bản gốc và bản hiện tại với sách 60 đề cho 71 và 133 giây (bản gốc), 118 và 125 giây (bản hiện tại). Cùng một bản dao động gần gấp đôi, nên độ nhiễu của máy lớn hơn chênh lệch cần đo. Chưa thấy dấu hiệu chậm rõ rệt, nhưng cũng chưa chứng minh được là không chậm.

---

## 3. Trạng thái các lỗi của lần đánh giá đầu

| Nhóm | Trạng thái |
|---|---|
| B1–B21 | Đã vá |
| B22 | Đã vá, gồm cả trường hợp đuôi bài bị ngắt |
| D1–D4, D6, D7 | Đã vá |
| D5 | Một phần: có `/Lang`, chưa gắn thẻ PDF |
| D8 | Một phần: đã nâng tương phản theo tính toán, chưa in thử trên giấy |
| A1–A6, A8, A9 | Đã làm |
| A7 | Một phần: có `mathmacros`, `\score` và `\markitem` chưa có tiền tố |
| A10 | Một phần: có `auxdir`, chưa gộp tệp, tệp cũ chưa tự xoá |

---

## 4. Vấn đề mới phát hiện

Các phép thử dưới đây đều đã dựng lại được, trừ mục ghi “Suy luận”. Hướng sửa **chưa chạy thử**.

### Mức cao

| ID | Vấn đề | Bằng chứng | Hướng sửa |
|---|---|---|---|
| **R1** | `table`/`figure` trong đề bài, hoặc trong lời giải khi `mode=inline`, gây `Float(s) lost`; **nội dung bảng biến mất khỏi PDF**. Cùng nguồn đó chạy được với lời giải ở `mode=full`, nên lỗi chỉ lộ khi đổi chế độ | Chuỗi đánh dấu xuất hiện 0 lần trong cả hai trường hợp | Trong `ob@pbox`, đổi float thành khối đặt tại chỗ (`\centering` + `\captionof`, hoặc đặt lại `\@float`/`\end@float`); tối thiểu là báo lỗi có hướng dẫn |
| **R2** | `\usepackage{xcolor}` đặt **trước** gói làm `print=true` **vẫn xuất màu RGB, không báo gì**, vì `\PassOptionsToPackage` đến quá muộn | PDF có 35 toán tử `rg`, 31 `RG`; bản không nạp `xcolor` trước có 0 | `\@ifpackageloaded{xcolor}{\selectcolormodel{gray}}{...}` (tương tự `cmyk`) trước khi định nghĩa màu |

### Mức trung bình

| ID | Vấn đề | Bằng chứng | Hướng sửa |
|---|---|---|---|
| **R3** | Tên sách dài trên bìa tràn qua vùng màu: dòng cuối bị đè, phụ đề và các dòng sau là chữ trắng trên nền trắng nên **không đọc được** | Xem ảnh dựng thử với 10 dòng | Đo chiều cao node, cảnh báo hoặc tự giảm cỡ chữ |
| **R4** | `kythi`, `nguon` dài trong banner nằm trong `\mbox` nên không xuống dòng, tràn ra ngoài trang | Overfull 219pt, chữ bị cắt ở mép | Bỏ `\mbox` cho giá trị, hoặc dùng `\parbox` với độ rộng tối đa |
| **R5** | Ví dụ mở đầu trong `HuongDan_olympiadbook.md` sinh cảnh báo vì `tongdiem={21 điểm}` nhưng chỉ có một bài 7 điểm | Biên dịch đúng ví dụ trong tài liệu | Sửa thành `{7 điểm}` |
| **R6** | `bleed=abc`, `binding=abc` gây 6 lỗi `Missing number`; `bleed=-3mm` được chấp nhận không báo | Đã dựng lại | Kiểm tra độ dài, báo qua bảng thông báo |
| **R7** | Khoá sai của `examset` và `tongdiem=20,5` không ngoặc vẫn báo bằng lỗi thô của pgfkeys, không theo `lang` | Đã dựng lại | Dùng cơ chế `.unknown` như của `problem` |
| **R8** | Độ khó trung bình vẫn in dấu chấm (`2.5`) khi `lang=vi`, trong khi các tổng điểm đã dùng dấu phẩy | Bảng thống kê | Dùng `\ob@showdec` cho `\ob@davgshow`, `\ob@tdavgshow` |
| **R9** | Chữ sau `\end{hint}` trên cùng dòng vẫn **mất không báo**. Đã ghi vào tài liệu nhưng chưa có cảnh báo | Mục còn lại từ lần đầu | Kiểm tra phần dư của dòng kết thúc, phát cảnh báo |

### Mức thấp

| ID | Vấn đề | Trạng thái |
|---|---|---|
| **R10** | Lớp `oneside`: fancyhdr cảnh báo vì gói dùng `LE`/`RO` | Xác nhận |
| **R11** | Gói vẫn khai báo **v2.0, ngày 30/10** dù đã qua 41 bản vá và có tuỳ chọn mới; phần đầu tệp còn ghi “an toàn tuyệt đối” (dòng 13), mâu thuẫn với giới hạn trong tài liệu | Xác nhận |
| **R12** | `\ob@geomcommon` là macro thừa do đợt vá D4 để lại | Xác nhận |
| **R13** | Gọi `\printallanswers` hai lần: nhãn người dùng trong lời giải bị trùng | Xác nhận |
| **R14** | `\ref` tới bài toán chỉ ra số bài (`1`), và bổ đề đánh `1.1` trùng nhau giữa các đề, gây mơ hồ trong sách nhiều đề | Xác nhận |
| **R15** | `examstart=right` không áp dụng cho Phần 2, luôn dùng `\clearpage` | Suy luận từ mã |
| **R16** | Thư mục có 5 bản sao lưu `.sty.bak*` | Xác nhận |

### Về bộ kiểm thử

Bộ kiểm thử đạt 76/76 nhưng **không bắt được R1–R4**, nên con số đó chỉ nói lên phạm vi đã phủ. Ma trận chỉ kiểm tra lỗi và cảnh báo, chưa có đối chiếu bản dựng hình ảnh. Nên thêm các ca R1–R8 trước khi vá, và một bộ ảnh mốc cho bìa, trang Phần, trang đề.

---

## 5. Đã kiểm tra, không có vấn đề

| Vùng | Kết quả |
|---|---|
| `\input`, `\include`, `\includeonly` | Đúng |
| `longtable` trong lời giải và hướng dẫn, kể cả `inline` | Đúng |
| `\footnote` trong đề và lời giải | Đúng |
| `enumerate` ba cấp | Đúng |
| `nguon` dài của bài toán, chuyên đề dài | Không tràn |
| `\usepackage[dvipsnames]{xcolor}` sau gói | Không xung đột |
| `\part*`, bìa thiếu thông tin | Không lỗi |
| Đối chiếu tài liệu với mã | Đủ 17 tuỳ chọn, các môi trường và lệnh công khai |
| Thông báo trực tiếp | Chỉ còn trong 4 hàm của bảng thông báo |

---

## 6. Hướng cải thiện

**Ưu tiên 1 — trước khi in hoặc phát hành**

1. ✅ R2 đã sửa, đã kiểm tra không còn `rg`/`RG` trong bản in.
2. ✅ R1 đã sửa.
3. In thử trên giấy, gồm bản xám, để chốt D8.
4. Lấy yêu cầu cụ thể của nhà in (PDF/X, ICC, độ phủ mực); hiện gói chưa tạo PDF/X.

**Ưu tiên 2 — chất lượng**

5. ✅ R3, R4 đã sửa, có ca kiểm thử nội dung dài.
6. ✅ R5–R8 và R12 đã sửa.
7. ✅ R9 đã sửa.
8. ✅ Đã tăng lên v2.1, cập nhật ngày, sửa chú thích đầu tệp, viết `CHANGELOG.md`.

**Ưu tiên 3 — định hướng**

9. Quyết định số phận nhánh **v3.1**. Bản v2.0 đã vá và v3.1 đang tách xa nhau: v3.1 có hệ thiết kế và lớp ngữ nghĩa, v2.0 đã vá có các sửa lỗi mà v3.1 chưa có. Hoặc chuyển các bản vá sang v3.1, hoặc lấy các phần cần từ v3.1 về; giữ cả hai sẽ tốn công gấp đôi. Nếu cần PDF có gắn thẻ (D5), v3.1 là điểm xuất phát tốt hơn.
10. Bổ sung tính năng còn thiếu: in lời giải theo từng đề, `theorem`/`definition`/`corollary`, tên rút gọn trong mục lục, trắc nghiệm, nhãn bài có kèm số đề (R14).
11. Thêm kiểm thử ảnh mốc; đưa dự án vào git để thay thế các tệp `.bak` (R16).

---

## 7. Giới hạn của đánh giá

- Chưa in thử giấy; chưa kiểm tra PDF/X, PDF/UA, trình đọc màn hình.
- Tương thích gói mới ở mức biên dịch tài liệu nhỏ.
- Các hướng sửa ở mục 4 chưa chạy thử.
- Thời gian biên dịch chưa đo được đáng tin cậy.
- v3.1 không được đánh giá lại trong lần này.

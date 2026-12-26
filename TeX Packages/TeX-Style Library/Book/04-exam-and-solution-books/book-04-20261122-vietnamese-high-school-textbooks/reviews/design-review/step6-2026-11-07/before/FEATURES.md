# Bản đồ tính năng — demo 2.3

| Nhóm | API / thành phần | Nơi xem |
| --- | --- | --- |
| Bìa vector | `makebookcover`, `SetBookCoverTitle`, `SetBookSeries`, `SetBookAuthor`, `SetBookEdition`, `SetBookImprint` | Trang đầu; các lệnh được giải thích ở phụ lục. Imprint để trống nhằm không gắn tên nhà xuất bản không có thật. |
| Thông tin sách | `SetBookTitle`, `SetBookSubtitle`, `SetBookYear`, `SetBookRunningTitle` | Bìa, đầu trang, metadata và phần đầu của main.tex |
| Cấu trúc sách | `part`, `partdescription`, mục lục, bookmark, số trang hai mặt | Ba phần của sách; mục lục liên kết đến hai đề và lời giải |
| Đề mới | `examtest`, `exampart`, `format=new`, mã đề, trường, năm, môn, thời gian, hình thức | Đề 01 có 12 MCQ + 4 TFQ + 6 SAQ |
| Đề cũ / đánh số liên tục | `format=old`, `lientuc=true`, MCQ và tự luận | Đề 02, câu 1–6 liên tục qua hai phần |
| Mức độ / nguồn / điểm | `mucdo=NB/TH/VD/VDC`, `nguon`, `diem` | Hiển thị nhãn trong teacher.pdf; ma trận vẫn có trong bản học sinh |
| Lựa chọn thích ứng | `choices`, `True`, `vnthptchoicesforce` | Đề 01 tự động; đề 02 cưỡng bức 4, 2 và 1 cột |
| Đúng / Sai | `tfq`, `tfchoices`, `tfsol`, hai dạng `tfitem` | Đề 01, phần II và lời giải; dạng tự đọc key và dạng khai báo a/D/nội dung |
| Trả lời ngắn | `saq`, `drawsaqbox` | Các đáp án `12`, `-1,5`, `0,75`, `2026`, `8`, `2,5`; phụ lục gọi ô độc lập |
| Tự luận / chấm điểm | `essayq`, `scoring` | Đề 02, phần B; điểm từng bước trong lời giải |
| Hình cạnh chữ | `immini` và đối số tỷ lệ tùy chọn | Đề 02, câu 4; đồ thị TikZ không cần hình ngoài |
| Hướng dẫn / lời giải | `hint`, `solution`, `printallsolutions` | Đáp án và lời giải tự tách cuối sách; teacher hiện thêm ngay dưới câu |
| Lời giải nhiều cột | `vnthptsolcols` | Đề 01 một cột; đề 02 hai cột, đầu phần toàn chiều ngang; có tùy chọn nối tiếp trong cùng luồng cột |
| Hộp hỗ trợ | `casio`, `pitfall`, `remarkbox` | Các lời giải và phụ lục bảng màu |
| Đáp án và điều hướng | `vnthptprintkeys`, `vnthptgetkey`, `vnthptnkeys`, `vnthptformattf`, `vnthptanschar`, `vnthptdisptf` | Bảng key đầu lời giải và ví dụ dữ liệu ở phụ lục; bấm số câu để đi/về |
| Ma trận | `vnthptprintmatrix`, `vnthptmatrixcount`, `vnthptmatrixtotal` | Đầu lời giải từng đề và ví dụ độc lập ở phụ lục; đề 02 có một câu chưa phân loại |
| Tự đánh giá | `vnthptscorecardtrue/false`, `vnthptprintscorecard` | Sau đề 01. Cơ cấu điểm mẫu là 3 + 4 + 3 = 10; đề 02 tắt scorecard |
| Phiếu trả lời | `vnthptomrtrue/false`, `vnthptomrposition`, `printanswersheet` | Sau đề 01; biến thể omr-start.pdf đặt đầu đề. Cỡ ô giữ rõ, cột tự giảm theo chiều rộng |
| Màu sắc | `vnthptsettheme` với ocean, forest, crimson, monochrome | Bốn hộp ở phụ lục; theme cũng đổi màu bìa khi gọi trước makebookcover |
| Tiện ích toán | `R/Z/N/Q/C`, `vec`, `Oxy/Oxyz`, `heva/hebpt/hoac` | Đề và phụ lục; các môi trường amsmath/mathtools vẫn dùng bình thường |
| Chế độ xuất bản | `mode=student/teacher/keyonly`, `print`, `paper=19x27/a4` | main.pdf, teacher.pdf, keyonly.pdf, print.pdf, a4.pdf |
| Tùy chọn nâng cao | `bindingoffset`, `dispmath`, `legacyvec`, `autofont` | Giữ nguyên API của 2.2; ví dụ cấu hình trong README.md |

## Các API hỗ trợ tác giả

Các hook `vnthptexamstart/end`, `vnthptsolstart`, `vnthptomrstart`, `vnthptcontinuous`, các biến số cột và khoảng cách có thể được điều chỉnh bằng `renewcommand`. Các lệnh metadata, duyệt key và callback đọc tệp `.vnsol` được giữ lại cho tích hợp tùy biến; không cần gọi riêng trong tài liệu thông thường. Demo dùng vòng gọi lời giải chuẩn thay vì ghi đè bộ ghi đáp án.

“Đầy đủ tính năng” ở đây bao gồm các nhóm chức năng công khai dùng khi biên soạn sách. Không đồng nghĩa chứng nhận mọi tổ hợp engine, class, font và gói LaTeX bên ngoài.

## Bổ sung 2.4

- `vnthptsetup`: cấu hình tập trung cho mật độ, đơn vị khoảng cách, độ dày nét và ghi chú tự đánh giá.
- Ba vai trò chữ nội dung phụ/nhãn/đầu mục và hai vai trò tiêu đề dùng chung giữa các thành phần.
- Ba bản so sánh: main.pdf (balanced), compact.pdf, relaxed.pdf.
- Trang tự đánh giá có vùng làm lại câu sai, ghi kiến thức và đặt mục tiêu lần sau.
- Tệp layout-comparison.json so sánh số trang và vị trí các khối chính trước/sau trên cùng nội dung demo.

## Bổ sung 2.5

- Font toán Latin Modern Math, giữ hệ font cũ qua mathfont=legacy.
- Phân số textstyle, cặp dấu co giãn, chuẩn vectơ và vi phân đứng qua các lệnh tiền tố vn.
- Khoảng cách toán và display nhất quán; không viết đè frac/dfrac/tfrac.
- Bảo vệ hai dòng mở đầu/kết thúc đoạn trong câu hỏi và lời giải.
- argumentblock + conclusion cho bước cuối và kết luận; hỗ trợ cả lời giải một và hai cột.
- Kiểm tra ranh giới trang bằng semantic-test.tex và semantic-validation.json.

## Bổ sung 2.6

- Khe cột 2,2 em; cấu hình column-gap.
- solution[auto/short/flow], với ngưỡng short-solution-lines; giữ nội dung ngắn bằng một lần sắp chữ.
- wideformula cho display toàn chiều ngang và tự tiếp tục cột, không thu nhỏ chữ.
- Hướng dẫn nghiêng, nhận xét không khung, lưu ý một vạch nhấn, mẹo máy tính nền nhẹ.
- Khối lời giải giáo viên bỏ lớp khung bao; bớt khung lồng nhau.
- columns-validation.json xác thực vị trí khối ngắn, số lần thực thi và nhãn sau công thức rộng.

- guidance cho hướng dẫn độc lập; trang minh họa bốn vai trò trong phụ lục.

## Bổ sung 2.7

- Mẫu ô đáp án chung, số câu cùng vị trí, chiều cao đồng nhất theo từng phần.
- Nhóm mặc định 6/2/3 cột; tự giảm cột khi cần; không ép nhỏ chữ.
- Đáp án trả lời ngắn trong bảng không bị cắt ở bốn ký tự.
- Ma trận năm hàng NB/TH/VD/VDC/CPL, có dòng Tổng và mẫu số được ghi rõ.
- Làm tròn một chữ số thập phân bằng phần dư lớn nhất, tổng 100,0%.
- vnthptmatrixpercent và analytics-validation.json; kiểm tra thêm trường hợp tổng 0 và toàn bộ chưa phân loại.

## Bổ sung 2.8

- Trang học tập độc lập, có bảng lỗi–nguyên nhân, nội dung cần ôn và kế hoạch làm lại.
- Nhánh tự chấm ngắn vẫn có qua scorecard-notes=false.
- Phiếu dài lặp tiêu đề, mã đề, tên đề và chỉ báo tiếp trang.
- Ô tròn 11 pt và ô viết vuông 6 mm, nhất quán giữa 19×27 và A4.
- omr-validation.json kiểm tra toàn bộ 576 ô tròn, 12 nhóm ô viết trong mỗi biến thể dữ liệu dài.

## 2.9 — Navigation & identity

| Nhóm | Kiểm tra |
|---|---|
| Mục lục + bookmark | `main.pdf`: ba loại điểm đến; bookmark theo phần/đề/loại nội dung |
| Nhận biết vị trí | Đầu trang vai trò/số đề/mã đề, chân trang chuyển phần; hoạt động cả lời giải hai cột |
| Liên kết hai chiều | Số câu đề ↔ lời giải; đề ↔ thẻ đáp án trong `keyonly.pdf` |
| Không có đích | `navigation-minimal.pdf`, ba lượt biên dịch, không có liên kết lỗi |
| Bộ nhận diện | Bìa trước, bìa sau, trang tên sách, thông tin xuất bản |
| Đồ thị bìa | Parabol và tiếp tuyến chính xác; dùng cùng panel trong bìa đơn và bìa trải |
| Gáy + bleed | `jacket.pdf`, `jacket-a4.pdf`, `jacket-thin.pdf`; TrimBox đúng; gáy mỏng bỏ chữ |
| Đen trắng | `print.pdf`, `jacket-print.pdf` |

## 3.0 — Bìa thích ứng và chính sách xuất bản

| Nhóm | Tệp kiểm chứng |
|---|---|
| Tên dài, phụ đề dài, nhiều tác giả, nhiều tập | `cover-long*.pdf`, `cover-dense.pdf`, `cover-crowded.pdf` |
| Giới hạn cỡ chữ, không ép ngang | Thông số `COVER-FIT` trong bản ghi biên dịch; đầy đủ tên ở bìa và trang tên sách |
| Vùng chữ theo milimét | Lưới 19 × 27 và A4 trong README; cùng cỡ chữ không phóng theo khổ |
| Thu gọn họa tiết khi dày chữ | `cover-crowded.pdf` |
| Bản màn hình | `main.pdf`, `a4.pdf`: một mặt, liên kết ở chân trang, nền bìa tối |
| Bản in hai mặt | `print.pdf`, `print-a4.pdf`: nền trắng, nét rõ, lề gáy, trang mở đầu bên phải, bìa sau bên trái |
| Bản in một mặt | `print-simplex.pdf`: không ép trang mở đầu chẵn–lẻ |
| Đo lề thật và vị trí số trang | `profile-metrics*.pdf` |
| Bìa trải thích ứng | `jacket-long.pdf`, `jacket-long-print.pdf` |
| Tương thích | Các fixture teacher/keyonly, hai cột, toán, phiếu nhiều trang và ma trận từ 2.9 |

## 3.1 — Khả năng tiếp cận và cấu trúc nội bộ

| Nhóm | Kiểm tra |
|---|---|
| Ngôn ngữ và văn bản thay thế | `vi-VN`, ActualText Unicode, `VNMathText`, `VNActualText` |
| Hình và đồ thị | `VNFigure` có mô tả nhìn thấy được; `VNGraphic` cho hình cũ; Alt được kiểm tra trong PDF |
| Thứ tự đọc | `reading.pdf`, `reading-a4.pdf`, `reading-keyonly.pdf`; phương án dọc, đáp án chữ, lời giải một cột |
| Không phụ thuộc màu | Đúng/Sai, nhãn hộp hỗ trợ, mã/tên mức độ; kiểm tra văn bản sau khi trích xuất |
| Kiểm chứng nội dung | `accessibility-test.pdf`: marker thứ tự, dấu tiếng Việt, công thức thay thế, mô tả hình |
| Lõi mô-đun | 9 mô-đun; dữ liệu không có lệnh vẽ/font/khoảng cách trang; không còn vá chuỗi runtime |
| Cấu hình | `vnthptsetup`, `SetExamSolutionColumns`; kiểm tra cấu hình chữ không hợp lệ bị từ chối |
| Dữ liệu | API truy vấn metadata câu; `.vndata` và `tools/export-data.py`; cùng dữ liệu dưới hai thiết kế |
| Bản độc lập | `standalone/vnthptbook.sty`, được sinh từ cùng nguồn và kiểm tra render tương đương |
| Giới hạn | Chưa có cây cấu trúc đầy đủ, chưa chứng nhận PDF/UA; xem README và báo cáo kiểm chứng |

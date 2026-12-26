# HƯỚNG DẪN SỬ DỤNG (`book-04`)

> Hợp nhất từ `GUIDE-v3.0.md`, `FEATURES.md`, và `docs/README.md`.

---

# VNTHPTBOOK 3.0 — Bìa thích ứng, màn hình và bản in

Gói tích hợp toàn bộ tính năng 2.9 và bổ sung hệ thống dàn bìa theo nội dung, cùng hai chính sách xuất bản riêng. Biên dịch bằng **XeLaTeX, ít nhất ba lượt**. Không cần shell escape, ảnh ngoài hay font thương mại.

## Chạy ngay

- `main.tex` → bản màn hình đầy đủ.
- `print.tex` → bản in hai mặt, mở phần/đề/lời giải ở trang phải.
- `a4.tex`, `print-a4.tex` → hai cấu hình trên khổ A4.
- `print-simplex.tex` → in một mặt, không chèn trang trắng để mở bên phải.
- `cover-long.tex` → tên dài, phụ đề dài, tám tác giả, Tập II/IV.
- `cover-dense.tex` → tiêu đề dài hơn và 12 tác giả.
- `cover-long-a4.tex`, `cover-long-print.tex`, `cover-long-a4-print.tex` → đối chiếu khổ giấy và chế độ.
- `jacket-long.tex`, `jacket-long-print.tex` → cùng dữ liệu bìa dài trên bìa trải riêng.

Trên Overleaf: chọn Compiler = XeLaTeX; Main document = tệp cần thử. Hoặc chạy `./build.sh main`, `./build.sh print`; trên Windows dùng `./build.ps1 -Target print`.

## Hai chính sách xuất bản

```tex
\usepackage[output=screen,paper=19x27]{vnthptbook}
% hoặc
\usepackage[output=print,paper=19x27]{vnthptbook}
```

| Thành phần | `output=screen` | `output=print` |
|---|---|---|
| Mặt trang mặc định | Một mặt, đọc liên tục | Hai mặt, lề đối xứng theo gáy |
| Bìa | Nền mực tối, chữ sáng | Nền trắng, chữ và hình đen |
| Trang phân phần | Màu nền nhẹ và số phần lớn | Nền trắng, nhãn phần gọn |
| Điều hướng | Chân trang có liên kết chuyển phần | Bỏ thanh điều hướng ở chân trang; giữ số trang và nhận diện đầu trang |
| Mục lục, bookmark, liên kết câu | Đầy đủ, liên kết có màu tương phản | Vẫn có đích PDF; màu liên kết được ẩn khi in; mục lục ghi số trang |
| Nét mảnh / nét chuẩn | 0,3 / 0,45 pt | 0,45 / 0,6 pt |
| Lề bổ sung cho gáy | 0 mm | 8 mm |
| Mở phần, đề, lời giải | Trang kế tiếp | Trang phải; trang đệm hoàn toàn trống |
| Bìa sau trong bản hai mặt | Không ép chẵn–lẻ | Kết thúc ở trang trái |
| Bố cục mặc định khi mở PDF | OneColumn | TwoPageRight; bản một mặt dùng OneColumn |

Cỡ chữ văn bản và kích thước ô tô/ô viết giữ nguyên giữa hai chính sách. Bản in không chỉ là bản màu đổi sang xám: nền bìa, trang phân phần, độ dày nét, phần điều hướng và hình học lề đều thay đổi.

### Lề vật lý mặc định

Các số dưới đây đã bao gồm phần bù gáy:

| Khổ / chính sách | Lề trong | Lề ngoài | Lề trên / dưới |
|---|---:|---:|---:|
| 19 × 27, màn hình | 20 mm | 20 mm | 23 / 23 mm |
| 19 × 27, in hai mặt | 28 mm | 18 mm | 25 / 26 mm |
| A4, màn hình | 22 mm | 22 mm | 25 / 25 mm |
| A4, in hai mặt | 31 mm | 20 mm | 27 / 28 mm |

`heightrounded` làm tròn chiều cao vùng chữ theo dòng cơ sở. Lề thực tế theo chiều dọc có thể tăng nhẹ tương ứng; không thay đổi khổ giấy.

```tex
% In một mặt
\usepackage[output=print,sides=one,openings=any]{vnthptbook}
% In hai mặt nhưng mở đề ngay trang tiếp theo để tiết kiệm giấy
\usepackage[output=print,sides=two,openings=any,bindingoffset=6mm]{vnthptbook}
```

`sides=auto|one|two`, `openings=auto|recto|any`, `bindingoffset=auto|<độ dài>` điều khiển quy tắc. `recto` cần `sides=two`. Cấu hình của gói quản lý hình học trang và chính sách một/hai mặt, kể cả khi class có tùy chọn khác. Tùy chọn cũ `print` vẫn là bí danh của `output=print`; nếu có cả hai, `print` được ưu tiên.

## Dữ liệu và quy tắc bìa

```tex
\SetBookTitle{Tên đầy đủ dùng cho thông tin sách và PDF}
\SetBookCoverTitle[64]{Tên dài tự xuống dòng theo chiều rộng thực tế}
\SetBookSubtitle{Phụ đề có thể dài nhiều dòng}
\SetBookAuthors{Nguyễn Minh An (Chủ biên); Trần Thu Hà; Lê Hoàng Nam}
\SetBookVolume{II}{IV}{Giải tích và ứng dụng}
\SetBookSpineTitle{TƯ DUY TOÁN HỌC · TẬP II}
\SetBookSeries{TỦ SÁCH TOÁN HỌC}
\SetBookYear{2026}
\SetBookEdition{Ấn bản tham khảo}
\SetBookImprint{Tên đơn vị xuất bản}
```

- `SetBookCoverTitle` nhận cỡ chữ **tối đa**, không phải cỡ bắt buộc. Hệ thống đo khối chữ thật và giảm từng 1 pt đến khi vừa vùng dành riêng. Không kéo dãn hoặc ép ngang chữ. Có thể dùng `\\` để đặt một ngắt dòng có chủ ý; mặc định để gói tự xuống dòng.
- Tên bìa không tự cắt bớt, không thêm dấu ba chấm và không làm mất tên tác giả. Khi vượt vùng bố cục ở cỡ tối thiểu, gói báo lỗi rõ ràng; lúc đó dùng một tên bìa ngắn hơn qua `SetBookCoverTitle`, giữ tên đầy đủ trong `SetBookTitle`.
- Cỡ tối thiểu: tên bìa 25 pt, phụ đề 12 pt, tác giả 9 pt, thông tin tập 9 pt. Tiêu đề gáy giảm từ 11 đến 8 pt, rồi yêu cầu tên ngắn hơn nếu vẫn không vừa.
- `SetBookAuthors` dùng dấu chấm phẩy để phân tách danh sách; tự ngắt dòng trong vùng tác giả. Lệnh `SetBookAuthor` cũ vẫn hoạt động cho một tác giả hoặc một khối ghi công riêng.
- Thông tin tập nằm giữa tên tủ sách và tên sách. Có thể để trống tổng số tập hoặc tên tập: `\SetBookVolume{2}{}{}`. Tên gáy mặc định có thêm nhãn tập; đặt `SetBookSpineTitle` để kiểm soát cách ghi ngắn gọn.
- Họa tiết toán nằm trong khoảng trống còn lại sau khi đo chữ. Khi vùng còn lại nhỏ, gói thay đồ thị bằng dấu hiệu công thức nhỏ, giữ khoảng thở quanh văn bản.
- Trang tên sách dùng cùng nội dung và các khối chữ đã đo. Bìa đơn và bìa trải dùng chung panel, nên không cần sửa hai thiết kế riêng.

### Lưới theo khổ giấy

| Vùng | 19 × 27 cm | A4 |
|---|---:|---:|
| Lề bìa trái/phải | 18 mm | 22 mm |
| Đỉnh khối tên sách | 47 mm | 52 mm |
| Chiều cao tối đa tên sách | 91 mm | 104 mm |
| Chiều cao tối đa phụ đề | 32 mm | 36 mm |
| Chiều cao tối đa tác giả và ấn bản | 28 mm | 32 mm |

Đây là các vị trí và vùng chữ theo milimét cho từng khổ, không phải phóng toàn bộ thiết kế A4 từ khổ 19 × 27. Chữ và độ dày nét không bị phóng theo tỷ lệ giấy.

## Bộ nhận diện và thông tin xuất bản

Gọi `\makebookcover`, `\makebooktitlepage`, `\makebookpublicationpage` ở đầu tài liệu, `\makebookbackcover` ở cuối. Gói hỗ trợ:

```tex
\SetBookPublication{
 publisher={Tên đơn vị xuất bản},editor={Tên người biên tập},
 design={Tên đơn vị thiết kế},isbn={Mã ISBN được cấp},
 rights={Thông tin quyền tác giả},print-info={Thông tin cơ sở in},
 notice={Ghi chú của ấn bản}
}
\SetBookBackCover{Tiêu đề bìa sau}{Đoạn giới thiệu}{Nội dung nổi bật}
```

Các trường trống được bỏ qua. Bản mẫu không tự tạo ISBN, tên nhà xuất bản hoặc dữ liệu pháp lý giả. Những tên tác giả trong các ca thử bìa dài là dữ liệu minh họa.

### Bìa trải

Trong tài liệu riêng, đặt trước `\begin{document}`:

```tex
\BookJacketLayout{spine=12mm,bleed=3mm}
```

Sau đó gọi `\makebookjacket`. PDF có TrimBox; khổ trang là hai mặt bìa + gáy + bleed hai phía. Gáy từ 7 mm trở xuống không có chữ. Gáy 12 mm trong demo chỉ minh họa bố cục: khi sản xuất, nhập giá trị do nhà in xác nhận theo số trang, giấy và kiểu đóng sách. In ở Actual size / 100% để giữ đúng kích thước ô và khổ giấy.

## Các tính năng tích hợp

Các chế độ `mode=student|teacher|keyonly`; lựa chọn một/hai/bốn cột; Đúng/Sai, trả lời ngắn, tự luận; lời giải một/hai cột; công thức toàn chiều ngang; hộp hướng dẫn/nhận xét/cảnh báo/mẹo; bảng đáp án và ma trận; phiếu trả lời nhiều trang; nhật ký sau bài làm; ngắt trang theo ý nghĩa; mục lục, bookmark và liên kết hai chiều từ 2.9 đều được giữ lại.

`SetBookNavigation{Tên mục}` đặt nhãn đầu trang cho các mục tự viết. Biên dịch lại ít nhất ba lượt sau khi thay đổi số câu, chế độ hoặc cấu trúc trang; dùng một tên tệp chính riêng cho từng bản xuất như các wrapper đã cung cấp.

## Kiểm chứng

Các fixture `profile-metrics*.tex` đo lề thật của hai trang liên tiếp; các fixture `omr-long*.tex` kiểm tra ô phiếu và dấu hiệu chuyển trang. `validation.json` ghi cấu hình, trang, liên kết và các phép đo. Các công cụ Python trong `checks/` cần `pymupdf` và `numpy`; chỉ là kiểm tra bổ sung, không cần cho biên dịch LaTeX.

---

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

---

# VNTHPTBOOK 3.1 — PDF dễ tiếp cận hơn, lõi mô-đun

Giữ các chức năng 3.0; bổ sung bản đọc tuyến tính, văn bản thay thế và mô tả hình; thay các lớp định nghĩa ghi đè bằng một tập mô-đun có thứ tự tải rõ ràng.

## Chạy ngay

Chọn **XeLaTeX**, biên dịch ít nhất ba lượt:

- `main.tex`: demo đầy đủ, giữ phiếu trả lời và trang tự đánh giá.
- `print.tex`: bản in hai mặt, lề gáy và trang mở đầu bên phải.
- `reading.tex`: bản đọc tuyến tính, phương án A–D xếp dọc, đáp án dạng chữ, lời giải một cột. Wrapper này chủ động bỏ các phiếu viết tay; `main.pdf` vẫn có đầy đủ.
- `reading-a4.tex`, `reading-keyonly.tex`: biến thể đọc trên A4 và chỉ đáp án.
- `accessibility-test.tex`: kiểm chứng Unicode, công thức có văn bản thay thế, hình có mô tả và thứ tự đọc.
- `design-test.tex`: đổi giao diện bằng cấu hình tập trung, không vá thân renderer.
- `data-proof-a.tex`, `data-proof-b.tex`: cùng nội dung dưới hai thiết kế, xuất cùng dữ liệu ngữ nghĩa.

`GUIDE-v3.0.md` giữ hướng dẫn đầy đủ về bìa thích ứng, nhiều tác giả/nhiều tập, bìa trải, màn hình/in và các thông số lề vật lý.

## Cài đặt và nguồn duy nhất

Có hai cách dùng:

1. **Bản mô-đun:** đặt `vnthptbook.sty` và tất cả `vnthptbook-*.code.tex` cùng thư mục tài liệu. Đây là nguồn chính để bảo trì.
2. **Bản độc lập:** chép `standalone/vnthptbook.sty` cạnh tài liệu. Chỉ cần một tệp gói như cách cũ. Bản này được tạo tự động bằng `python build-standalone.py`, không sửa tay.

Hai cách dùng có cùng API và được kiểm tra bằng cùng một fixture. Không trộn bản `.sty` của phiên bản này với mô-đun phiên bản khác.

| Mô-đun | Trách nhiệm |
|---|---|
| `options` | Chế độ, khổ giấy, chính sách một/hai mặt, màn hình/in |
| `foundation` | Phụ thuộc, font, hình học trang, các công cụ chung |
| `data` | Mã đề, siêu dữ liệu, số câu, đáp án, ma trận, cache và ghi tệp dữ liệu |
| `questions` | Môi trường câu hỏi, cách bố trí phương án và ô trả lời |
| `solutions` | Bảng đáp án, luồng lời giải một/hai cột |
| `support` | Hộp hỗ trợ, ma trận hiển thị, phiếu trả lời, tự đánh giá |
| `editorial` | Điều hướng, mục lục, bìa và trang đầu sách |
| `config` | Các khóa thiết kế và vai trò chữ/nét/màu tập trung |
| `accessibility` | Chính sách đọc tuyến tính, ngôn ngữ PDF, văn bản thay thế, mô tả hình |

Không còn `patchcmd`, `pretocmd` hoặc `apptocmd` trong mã thực thi của gói. Các điểm mở rộng nội bộ đã được viết trực tiếp vào định nghĩa hiệu lực duy nhất. Các nhánh chính sách in/màn hình là lựa chọn cấu hình, không phải các lớp vá thân hàm.

## Cấu hình tập trung

```tex
\usepackage[output=screen,paper=19x27,accessibility=standard]{vnthptbook}
\vnthptsetup{
  theme=ocean,
  density=balanced,
  title-size=24, title-leading=29,
  section-size=13, section-leading=17,
  label-size=11, label-leading=14,
  meta-size=9, meta-leading=12,
  choice-columns=auto,
  solution-columns=2,
  column-gap=2.2em,
  short-solution-lines=8,
  omr-cell-size=6mm,
  omr-mark-size=11pt
}
```

Đặt riêng cho từng đề bằng `\SetExamSolutionColumns{1}{1}` và `\SetExamSolutionColumns{2}{2}`; không cần vá macro riêng. Chính sách đọc tuyến tính vẫn ưu tiên một cột.

### Quy tắc giữ khối và ngắt trang

`\vnthptsetup{solution-openings=adaptive}` là mặc định: từ đề thứ hai trong luồng lời giải màn hình thông thường, gói cho phép mở phần đáp án kế tiếp trên trang hiện tại nếu còn ít nhất khoảng 65% chiều cao vùng chữ cộng khoảng cách chuyển tiếp. Trang có hai đề ghi cả hai số đề/mã đề ở đầu trang và các liên kết phân biệt ở chân trang. Lần mở đầu tiên, bản in, chính sách mở bên phải, bản đọc tuyến tính và chế độ chỉ đáp án vẫn mở trang riêng. Đặt `solution-openings=page` để giữ cách mở trang riêng cho mọi đề như trước.

Các ý Đúng/Sai vẫn được ngắt giữa các hộp thay vì giữ cứng cả câu. Khi sang trang, gói thêm `Câu … (tiếp)`; nếu một ý dài tự ngắt qua nhiều trang, phần tiếp có cả số câu và ký hiệu ý. Gói dùng `zref-abspage` để đối chiếu trang thực; biên dịch ít nhất ba lượt và tiếp tục nếu còn thông báo cần chạy lại. `\tfitem` chấp nhận giải thích nhiều đoạn trong cả cú pháp một và ba đối số.

Trong lời giải hai cột, khối gắn `[short]` nhưng cao hơn 80% vùng chữ được thả cho ngắt bình thường thay vì giữ thành một khối quá khổ. Nội dung được xử lý một lần. Các khối tác giả chủ động giữ bằng `argumentblock`, hình không ngắt hoặc công thức nguyên khối vẫn cần đủ nhỏ để đặt vừa trang.

Bằng chứng trước/sau và giới hạn của lần tinh chỉnh này nằm trong `design-review/step2-2026-11-07/REVIEW.md`; bộ chuẩn của Bước 1 được giữ nguyên.

### Luồng một/hai cột và chuyển tiếp

Lời giải tự luận mặc định dùng một cột để giữ mạch gợi ý, lập luận và kết luận. Các dạng câu khác kế thừa số cột của đề. Dùng `\vnthptsetup{essay-solution-columns=inherit}` để tự luận cũng kế thừa cấu hình đề như trước; có thể chọn riêng `1` hoặc `2`.

Chọn theo nội dung tại ranh giới phần/câu, trước khi gọi `\printallsolutions`:

```tex
\SetExamSolutionColumns{2}{2}           % Nền của đề thứ hai: hai cột
\SetPartSolutionColumns{2}{1}{1}       % Phần thứ nhất: một cột
\SetQuestionSolutionColumns{2}{1}{3}{2} % Riêng câu 3: hai cột
\SetQuestionSolutionColumns{2}{1}{4}{2} % Câu 4 tiếp tục hai cột
```

Các ID đề/phần là số thứ tự nội bộ, không phải mã đề hoặc chữ La Mã. Số câu là số lưu trong phần tương ứng; dạng đề đánh số liên tục vẫn dùng số liên tục đó. Thứ tự ưu tiên: cấu hình đề → chính sách tự luận → cấu hình phần → cấu hình câu. Bản đọc tuyến tính luôn ưu tiên một cột. Cấu hình riêng của một đề không còn truyền nhầm sang đề sau không có cấu hình riêng.

Lựa chọn cột có hiệu lực từ nhãn câu và cả gợi ý của câu; không chỉ từ thân lời giải. Nhãn và nội dung lời giải ngắn được giữ chung khi cân bằng cột. Không tự suy đoán độ khó hay độ rộng công thức để đổi cột: với chứng minh dài hoặc công thức rộng cần giữ cùng lời dẫn, chọn một cột cho cả câu. `\wideformula` tiếp tục dùng được cho công thức riêng cần trải ngang giữa một luồng hai cột; phần nối lại hai cột chỉ cần chỗ cho bốn dòng cơ sở, đồng thời dự trữ cả công thức và khoảng cách hiển thị.

`solution-sections=fullwidth` vẫn giữ tiêu đề phần trải ngang; `solution-sections=flow` cho tiêu đề đi trong cột khi phần kế tiếp tiếp tục hai cột. Nếu phần/câu kế tiếp chọn một cột, gói kết thúc luồng hai cột trước khi đặt tiêu đề. Khoảng cách, font, màu và nét không đổi.

`design-review/step3-2026-11-07/REVIEW.md` lưu bằng chứng và kết quả kiểm tra của bước này. Trong demo, phần có công thức rộng dùng một cột và cặp lời giải ngắn dùng hai cột; câu mô tả chuyển tiếp trong nguồn được cập nhật cho đúng bố cục mới, không đổi nội dung toán.

### Nhịp khoảng cách

Các khoảng cách nội dung dùng chung đơn vị `unit` (mặc định 4 pt), theo vai trò: chữ–phương án 0,5 đơn vị; tiêu đề–nội dung hỗ trợ 0,75; nội dung liên quan 1; trước/sau khối hỗ trợ 2/1; trước/sau cụm tiêu đề phần 3/2. Các khoảng cách riêng trong tiêu đề đề và bảng đáp án cũng đi theo đơn vị này. Khoảng cách nội dung không thay thế kích thước vật lý của bìa, ô viết tay hoặc lề trang.

| Mật độ | Giữa đoạn văn | Giữa đoạn lời giải | Trước câu hỏi | Trước câu lời giải |
|---|---:|---:|---:|---:|
| compact | 2 pt | 1,5 pt | 6 pt | 3 pt |
| balanced | 3 pt | 2 pt | 8 pt | 4 pt |
| relaxed | 4 pt | 3 pt | 10 pt | 6 pt |

Đây là giá trị tự nhiên khi `unit=4pt`, chưa tính phần co giãn hoặc khoảng cách dòng. Chọn mật độ và đơn vị bằng `\vnthptsetup{density=balanced,unit=4pt}`. Các giá trị theo đơn vị cập nhật cùng nhau; thay đơn vị có thể đổi vị trí ngắt trang. Font, cỡ chữ và giãn dòng chữ không đổi.

Khoảng cách công thức ở cỡ chữ thường theo đơn vị: trước/sau 2/2; biến thể ngắn 1/1,5; giữa các dòng biến đổi 1. Mật độ không tự ép hẹp công thức. Lời giải dùng khoảng cách đoạn riêng theo mật độ, thay cho giá trị cố định trước đây. Đổi mật độ ngay trong luồng lời giải cũng dùng đúng vai trò này; sau `\printallsolutions`, cấu hình ngoài luồng được khôi phục.

Hướng dẫn/Nhận xét và Lưu ý/Mẹo máy tính dùng cùng khoảng cách tiêu đề–nội dung. Với khối chữ mở, gói bỏ phần `parskip` bị cộng thêm ở đoạn đầu; những đoạn tiếp theo vẫn giữ khoảng cách theo mật độ. Nền, viền, biểu tượng và màu không đổi. Các ý Đúng/Sai giữ nhịp nhóm nhỏ riêng, tránh nới mỗi ý như một khối hỗ trợ độc lập.

`design-review/step4-2026-11-07/REVIEW.md` lưu bản đối chiếu, phép đo trực tiếp trên PDF và các kiểm tra hồi quy của bước này.

### Đúng/Sai và họ hộp hỗ trợ

Lời giải Đúng/Sai mặc định dùng nhãn chữ đậm màu trầm trên nền rất nhạt, thay cho nhãn nền đặc. Chữ ĐÚNG/SAI và ký hiệu ý luôn hiện rõ; đường nhấn bên dùng nét chung `rule`, không dùng nét nhấn lớn của tiêu đề. Cỡ nhãn theo vai trò `meta` (mặc định 9 pt), cùng hệ chữ với tiêu đề hỗ trợ.

```tex
\vnthptsetup{tf-label-style=plain}     % Mặc định: nhãn chữ
\vnthptsetup{tf-label-style=softbadge} % Nhãn có nền nhạt, chữ đậm màu trầm
```

Hướng dẫn, Nhận xét, Lưu ý và Mẹo máy tính dùng chung cách dựng: lề chữ trái/phải 2 đơn vị, đệm trên/dưới 1,5 đơn vị, khoảng tiêu đề–nội dung 0,75 đơn vị và nhịp trước/sau 2/1 đơn vị. Hướng dẫn/Nhận xét giữ nền trắng và hình thức mở; Lưu ý có nền nhẹ và nét bên gấp đôi `rule`; Mẹo máy tính giữ biểu tượng và nền nhẹ với nét bên `rule`. Các ý Đúng/Sai dùng cùng lề chữ nhưng đệm đứng 1 đơn vị và nhịp nhóm nhỏ riêng. Đoạn thứ hai trở đi trong hộp giữ khoảng cách đoạn của ngữ cảnh gọi hộp.

Các màu trạng thái và cảnh báo được làm trầm hơn. Khi dùng bản in hoặc theme monochrome, các vai trò này dùng xám; đổi theme bằng `\vnthptsetup` hoặc `\vnthptsettheme` cập nhật cả bảng màu hỗ trợ. Nội dung vẫn phân biệt được bằng chữ, biểu tượng và kiểu nhấn. Khối lời giải giáo viên dùng cùng kiểu cơ sở nhưng giữ lề riêng của cấp nội dung mẹ.

`design-review/step5-2026-11-07/REVIEW.md` có ảnh hai kiểu nhãn, bản màu/đen trắng, phép đo căn chỉnh và tương phản, cùng kết quả kiểm tra.

### Nhãn, nét và điều hướng

Nhãn câu vẫn dùng vai trò label; nhãn A–D và dấu chọn Đúng/Sai giữ cỡ chữ và kích thước hình hiện có. Nét vòng A–D và ô Đúng/Sai dùng `rule` (mặc định 0,45 pt); ô trả lời ngắn dùng 1,5 lần rule. Vòng chọn trên màn hình được làm rõ hơn, trong khi bản in giữ màu nét đậm. Nhãn mức độ và nguồn trong bản giáo viên dùng vai trò meta, mặc định 9 pt, với màu chữ đậm hơn. Các chữ phụ ở bảng đáp án, ma trận và phiếu học tập cũng dùng màu phụ đã tăng độ rõ.

Đầu trang, chân trang và dòng liên kết trong mục lục dùng vai trò điều hướng riêng, mặc định 9/12 pt. Font thân bài, khoảng cách dòng và lề không đổi. Có thể chỉnh trong phạm vi 8–12 pt, leading không nhỏ hơn cỡ chữ và không quá 16 pt:

```tex
\vnthptsetup{navigation-size=9,navigation-leading=12}
```

Chân trang chỉ hiện mục có đích thật: Mục lục, Đề bài, Đáp án, Lời giải. Các mục cách nhau 2,5 đơn vị; không hiển thị chữ giống liên kết khi phần tương ứng chưa được xuất. Bản in tiếp tục bỏ menu chân trang và giữ số trang. Trang có hai đề ghi rõ cả hai mã và có liên kết phân biệt; chuyển về ngữ cảnh chung bằng `\SetBookNavigation` không tạo số đề 00. Dùng `\SetBookRunningTitle` để chọn tên chạy ngắn khi tên sách dài.

Nét đầu trang dùng đúng hairline (mặc định 0,3 pt), với màu rõ hơn trên màn hình. Bìa, đồ thị và các kích thước ô viết tay không được thu/phóng theo thay đổi này. `design-review/step6-2026-11-07/REVIEW.md` lưu đối chiếu, phép đo vùng bấm/nét và kết quả kiểm tra.

Các cỡ chữ/leading trên dùng số pt, không thêm hậu tố. Cỡ chữ cần nằm trong 8–96 pt; leading không nhỏ hơn cỡ chữ. Khi tăng cỡ chữ, đặt cả hai khóa trong cùng lần cấu hình. Số cột lựa chọn: `auto`, `1`, `2`, `4`; số cột lời giải: `1`, `2`.

Khổ giấy, chế độ, chính sách in và lề gáy là tùy chọn lúc nạp gói. Chính sách `accessibility` chỉ đổi trong preamble. `accessibility=enhanced` ưu tiên bố cục tuyến tính, nên phương án và lời giải giữ một cột ngay cả khi nguồn cũ chọn nhiều cột. Các API `SetBook...`, `examtest`, `mcq`, `tfq`, `saq`, `essayq`, `solution` và các tùy chọn trước vẫn dùng được.

## Nội dung PDF và khả năng tiếp cận

### Văn bản và công thức

PDF khai báo ngôn ngữ `vi-VN`, hiển thị tên tài liệu và dùng font Unicode đã nhúng. Với XeTeX, gói bật cơ chế ActualText của engine khi có. Những công thức hoặc đoạn ngắn cần cách sao chép cụ thể có thể được tác giả ghi rõ:

```tex
\VNMathText{f(x) = x^2; đạo hàm f'(x) = 2x.}{f(x)=x^2,\quad f'(x)=2x}
\VNActualText{Văn bản Unicode dùng khi sao chép}{\textbf{Văn bản hiển thị}}
```

Đối số thứ nhất là **văn bản thuần**, không phải mã định dạng LaTeX. Nó được lưu trong `/ActualText` dưới dạng Unicode. Không tự suy đoán cách đọc toán học từ mã LaTeX. Các lệnh này tạo một khối ngắn không ngắt trang; không dùng để bọc cả trang, bảng dài hoặc một lời giải nhiều đoạn.

### Hình và đồ thị

```tex
\VNFigure{Tên hình ngắn}
  {Mô tả bằng chữ: trục, điểm, quan hệ, miền cần xét và dữ kiện quan trọng.}
  {\begin{tikzpicture} ... \end{tikzpicture}}
```

Lệnh giữ hình và phần mô tả liền nhau, ghi mô tả `/Alt` vào nội dung PDF và đặt **mô tả nhìn thấy được** ngay dưới hình. Các nhãn rời trong đồ thị không bị đọc lặp trước đoạn mô tả. Hình quá cao được báo lỗi, không tự thu nhỏ đến mức mất khả năng đọc.

Với hình cũ đang nằm cạnh chữ, có thể bọc riêng phần vẽ bằng `\VNGraphic{Mô tả đầy đủ}{Phần vẽ}`. Lệnh không thêm chú thích nhìn thấy được hoặc đổi kích thước hình; bản sao chép dùng mô tả thay các nhãn rời của hình. Với nội dung mới, ưu tiên `VNFigure` để cả người nhìn và người dùng công nghệ hỗ trợ đều có mô tả.

`\VNDecorative{Phần trang trí}` đánh dấu đồ trang trí một trang. Những họa tiết toán trang trí trên bìa đã được đánh dấu Artifact; tiêu đề và tác giả bìa vẫn là văn bản. Mô tả ý nghĩa toán học của bộ bìa vẫn có trên trang thông tin xuất bản.

### Thứ tự và màu

- `accessibility=enhanced` xếp phương án theo thứ tự A–B–C–D từ trên xuống, xếp phần chữ/hình cũ theo chiều dọc và giữ lời giải một cột.
- Bảng đáp án mặc định trong luồng lời giải được thay bằng danh sách theo phần và số câu. Có thể gọi `\printanswertext{mã-thứ-tự-đề}` để xuất riêng; đối số là số thứ tự đề (ví dụ `1`), không phải mã đề `101`.
- Câu hỏi, đáp án chữ và lời giải vẫn có liên kết hai chiều.
- Đúng/Sai được ghi bằng chữ; các hộp có tiêu đề Hướng dẫn/Nhận xét/Lưu ý/Mẹo máy tính; mức độ dùng mã và tên, không chỉ dùng màu.
- Bản đọc `reading.tex` bỏ phiếu viết tay bằng cấu hình wrapper rõ ràng. Các phiếu giấy trong bản đầy đủ chưa phải biểu mẫu PDF có trường nhập liệu tương tác.

### Mức hỗ trợ thực tế

**Chưa tuyên bố đạt PDF/UA hoặc WCAG.** Bản phát hành này chưa tạo cây cấu trúc đầy đủ cho toàn sách; chưa tự gắn nhãn chuẩn cho mọi bảng, tiêu đề, công thức và liên kết. `/Alt` và `/ActualText` ở mức nội dung không thay thế một cây cấu trúc PDF hoàn chỉnh. Không thêm cờ chứng nhận PDF/UA hoặc cờ Marked để tạo cảm giác đã đạt chuẩn.

Các phép kiểm tra đã thực hiện gồm thứ tự marker qua Poppler ở chế độ thông thường và `-raw`, nội dung Unicode của ActualText/Alt, đích liên kết và ngôn ngữ PDF. Cách trích xuất ActualText có thể khác giữa các thư viện/trình xem; bản UTF-8 `reading-text.txt` được cung cấp làm bản sao chép tham chiếu. Trong môi trường kiểm tra, MuPDF/PyMuPDF còn chia hoặc lặp ký tự ở một số span ActualText; không coi phép trích xuất của thư viện này là bằng chứng sao chép đồng nhất. Chưa thay thế việc thử với trình đọc màn hình cụ thể và một bộ kiểm định PDF/UA khi cần xuất bản theo chuẩn đó.

## Dữ liệu đề độc lập với thiết kế

```tex
\vnthptexammeta{1}{code}
\vnthptquestionmeta{1}{1}{1}{type}   % mcq
\vnthptquestionmeta{1}{1}{1}{level}  % NB / TH / VD / VDC / rỗng
\vnthptquestionmeta{1}{1}{1}{points}
\vnthptquestionmeta{1}{1}{1}{source}
\vnthptgetkey{1}{1}{1}
```

Kho dữ liệu lưu theo ID đề/phần/câu; renderer truy vấn dữ liệu qua các hàm này. Mô-đun dữ liệu không chứa lệnh vẽ, chọn font hay khoảng cách trang. Mỗi lần biên dịch có tệp `tên-tài-liệu.vndata` với các bản ghi đề, siêu dữ liệu câu và đáp án. Có thể xuất JSON bằng công cụ không thực thi TeX:

```sh
python tools/export-data.py main.vndata main-data.json
```

Tệp xuất giữ mã đề, tên đề, dạng câu, mức độ, điểm, nguồn và đáp án. Đây **không phải ngân hàng toàn bộ lời văn, hình vẽ và lời giải**; phần nội dung toán vẫn được tác giả viết trong nguồn LaTeX. Cơ chế `.vnsol` lưu lời giải và cache cũ vẫn được giữ để tương thích.

Hai fixture `data-proof-a/b` sử dụng cùng nội dung nhưng khác theme, cỡ tiêu đề, mật độ và số cột. Kiểm tra yêu cầu dữ liệu `.vndata` giống hệt, đồng thời bố cục hiển thị thực sự khác.

## Kiểm chứng và bảo trì

`validation.json`, `accessibility-validation.json`, `architecture-validation.json` cùng các công cụ trong `checks/` ghi bằng chứng. Các kiểm tra Python cần `pymupdf`, `pypdf`, `numpy` và Poppler; không cần chúng để biên dịch sách. Tệp `refactor-report.json` ghi các định nghĩa cũ và thao tác vá đã được loại bỏ. Đối chiếu API và các tính năng trước với `FEATURES.md`, `GUIDE-v3.0.md`.

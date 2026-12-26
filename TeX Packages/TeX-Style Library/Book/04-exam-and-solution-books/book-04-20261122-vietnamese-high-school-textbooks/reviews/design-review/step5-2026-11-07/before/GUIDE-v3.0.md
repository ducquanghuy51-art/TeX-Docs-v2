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

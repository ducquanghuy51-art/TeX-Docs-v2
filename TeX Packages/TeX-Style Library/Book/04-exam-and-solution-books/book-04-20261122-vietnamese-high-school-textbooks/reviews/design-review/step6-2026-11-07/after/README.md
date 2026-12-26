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

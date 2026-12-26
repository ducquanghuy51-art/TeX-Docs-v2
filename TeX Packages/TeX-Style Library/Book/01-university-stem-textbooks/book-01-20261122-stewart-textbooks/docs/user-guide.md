# In sách hai mặt với stewartvn

```tex
\documentclass[11pt,a4paper]{article}
\usepackage[
  marginfix,
  twoside,
  openright,
  inner=2cm,
  outer=5.2cm,
  bindingoffset=4mm
]{stewartvn}
```

- `twoside`: ghi chú ở lề ngoài; đầu và chân trang mở rộng về lề ngoài; số trang ở góc ngoài.
- `oneside`: ghi chú ở bên phải như trước. Nếu không chọn, gói kế thừa chế độ của lớp tài liệu.
- `inner`: lề phía gáy trước khi cộng phần chừa đóng gáy.
- `bindingoffset`: phần cộng thêm cho đóng gáy; ví dụ trên có lề gáy tổng cộng 24 mm. Mặc định là 0 mm để giữ bố cục tài liệu cũ. Chọn giá trị thực tế theo nhà in và độ dày sách.
- `outer`: tổng lề ngoài tính từ thân bài, bao gồm cột ghi chú 38 mm, khoảng cách 6 mm và khoảng trắng sát mép giấy. Với 52 mm, khoảng trắng sát mép giấy là 8 mm.
- `openright`: chương bắt đầu ở trang lẻ (bên phải). Trang chẵn chèn thêm hoàn toàn trắng, không có đầu trang, chân trang hay số trang.
- `openany`: chương có thể bắt đầu ở bất kỳ trang nào; đây là mặc định. `openright` chỉ có hiệu lực trong chế độ hai mặt.

`\stmainmatter` bảo đảm trang 1 của phần chính nằm bên phải khi in hai mặt, kể cả khi mục lục dài nhiều trang.

Biên dịch ít nhất hai lần, và chạy thêm nếu LaTeX yêu cầu cập nhật nhãn. Việc xác định phía của các thanh tiêu đề rộng dựa trên vị trí trang sau khi ngắt trang.

Bản demo đã bật chế độ hai mặt và chừa đóng gáy 4 mm. Để trở lại bản một mặt, dùng `\usepackage[marginfix,oneside,openany]{stewartvn}`.

Khi in, chọn lật cạnh dài trên giấy A4 và kích thước thực (100%).

## Đầu trang và tên rút gọn

```tex
\stchapter[Khảo sát hàm số]{1}{Khảo sát hàm số và các ứng dụng}{Nội dung ứng dụng}{Mã TikZ}
\stsection[Cực trị hàm số]{1.1}{Cực trị của hàm số bậc hai và bậc ba}
```

Phần trong ngoặc vuông chỉ dùng ở đầu trang. Tiêu đề trong bài và mục lục vẫn dùng tên đầy đủ. Cú pháp cũ không có ngoặc vuông tiếp tục hoạt động; khi đó đầu trang dùng tên đầy đủ.

Trong bản hai mặt, trang trái ghi tên chương, trang phải ghi tên bài; trước bài đầu tiên, trang phải dùng tên chương. Trong bản một mặt, đầu trang ghi tên bài và dùng tên chương nếu chưa có bài. Trang mở chương không có đầu trang. Mục lục xóa thông tin chương/bài cũ.

Đầu trang giữ cách viết hoa/thường của tên đã nhập, không giãn chữ. Mỗi trang chỉ có một vùng tên, giới hạn trong chiều rộng đầu trang; tên vượt quá vùng này được rút bằng dấu ba chấm, không thu nhỏ cỡ chữ. Nên chủ động đặt tên rút gọn dễ hiểu.

Tên đầu trang được lưu bằng dấu mốc gắn với nội dung trang. Trang có nhiều bài dùng tên bài đầu tiên bắt đầu trên trang đó; trang tiếp nối dùng tên bài đang tiếp tục. Bài bị đẩy sang trang sau không đổi đầu trang của trang trước.

## Cỡ chữ theo vai trò đọc

| Vai trò | Mặc định | Áp dụng |
| --- | --- | --- |
| Nội dung chính | Cỡ thân bài của lớp tài liệu (demo 11 pt) | Đề bài, lời giải, nội dung lý thuyết, các mệnh đề Đúng/Sai |
| Nội dung hỗ trợ | 9,5 pt / khoảng dòng 12,5 pt | Ghi chú lề, cảnh báo, tiểu sử, phân tích tư duy, chú thích, giải thích hướng dẫn |
| Nhãn định vị | 8 pt / khoảng dòng 10 pt | Đầu trang, mức độ, nhãn nhóm, nhãn công cụ, tham chiếu trang |

Giữ nguyên phông, màu sắc và cấp tiêu đề lớn. Cỡ chữ trong các hình vẽ và màn hình máy tính minh họa không thuộc quy tắc văn bản này. Các cỡ nêu trên là cỡ chữ mục tiêu sau khi tính hệ số phông. Helvetica vẫn giữ tỷ lệ 0,92 của thiết kế gốc; gói tự bù cỡ khai báo cho các vai trò chữ đọc.

Có thể điều chỉnh tập trung trước `\begin{document}`:

```tex
\stsetsupportfont{10}{13}
\stsetlabelfont{8.5}{10.5}
```

Hai lệnh chỉ đặt cỡ chữ và khoảng dòng; không đặt họ phông, độ đậm hoặc màu. Có thể dùng `\stbodyfont`, `\stsupportfont`, `\stlabelfont` trong nhóm `{...}` của văn bản tự soạn. Các cỡ chữ ghi rõ trong nội dung của tác giả vẫn được tôn trọng.

## Ngắt trang theo đơn vị ý nghĩa

- Tiêu đề bài và tiêu đề mục giữ chỗ theo chiều cao thực của tên, cộng phần mở đầu; ví dụ giữ banner, tên và những dòng đầu, không giữ cả lời giải.
- Hộp lý thuyết giữ nhãn mở đầu cùng nội dung. Phương pháp dài có thể tách giữa các bước; cặp giải thích Sai/Đúng được giữ nguyên từng cặp.
- Hộp mẹo, phương pháp và lỗi thường gặp không còn giữ trước khoảng cố định 6–7,5 cm.
- Câu hỏi được thu vào khối dàn một lần, rồi quyết định ngắt theo chiều cao thật. Câu ngắn giữ nguyên khối; câu dài hơn 65% chiều cao vùng văn bản có thể tách ở đoạn văn, có nhãn “Câu n (tiếp)”. Nhóm lựa chọn vẫn gắn với phần cuối đề bài. Câu hỏi `full` xác định lại phía lề ngoài ở từng đoạn trang.
- Lời giải trong ví dụ, cuối sách và bản giáo viên có nhãn “Lời giải tiếp” khi qua trang. Ở cuối sách, nhãn kèm số câu.
- Các khối `align` dài trong lời giải có thể tách tại ranh giới dòng; dùng `\\*` nếu hai dòng bắt buộc đi cùng nhau.

Để giữ phép tính cuối và kết luận ngắn cùng trang, dùng:

```tex
\stresult{%
  \[ V_{\max}=128\ \text{dm}^3. \]
}{Cắt các hình vuông cạnh $x=2\ \text{dm}$ để thể tích lớn nhất.}
```

`\stresult` là một đơn vị ngắn không tách trang, nên chỉ đặt phép tính cuối và kết luận trong đó. Với một kết luận sau đoạn văn, dùng `\stconclusion{...}` để thêm nhãn và hạn chế ngắt ngay trước kết luận. Muốn bảo đảm kết luận đi cùng công thức trước đó, ưu tiên `\stresult`.

Hình vẽ, bảng và các khối giữ bố cục hai cột vẫn là đơn vị nguyên khối. Khối lời giải chuyển sang bố cục dọc có thể chạy qua trang; công thức hoặc hình riêng lẻ rộng hơn toàn bộ thân bài vẫn cần được chia dòng hoặc xử lý khi biên soạn.

Trong lời giải có tiêu đề bước riêng, dùng `\stsolstep{Bước 1. Điều kiện...}` thay cho một dòng `\textbf` độc lập. Lệnh giữ tiêu đề bước với nội dung theo sau. Bản demo đã áp dụng cho ví dụ chứa tham số.

## Lời giải và phân tích thích ứng

Mặc định, `\stexplain` và `\sttwocolsol` dùng `auto`. Cú pháp cũ tiếp tục hoạt động.

- `auto`: thử dàn ở cột hẹp; chuyển sang bố cục dọc khi công thức của `\stexplain` không vừa cột, phát hiện dòng quá rộng, hoặc chiều cao phần lời giải/phân tích vượt ngưỡng đọc phù hợp.
- `columns`: giữ bố cục hai cột hiện có.
- `stacked`: lời giải ở trên, phân tích ở dưới với dải nhãn nền xanh nhạt. Nội dung chạy theo luồng đoạn văn, nên có thể qua trang trong `stsolution` và nhận nhãn “Lời giải tiếp”.

Chọn mặc định chung cho tài liệu:

```tex
\stsetsolutionlayout{auto} % auto | columns | stacked
```

Lệnh này đặt mặc định cho toàn tài liệu, kể cả khi gọi trong một nhóm. Chọn riêng từng lần gọi:

```tex
\stexplain[layout=stacked]
  {f'(x)=3x^2-6x}
  {Phân tích dài đặt dưới công thức.}

\sttwocolsol[Phân tích][layout=stacked]
  {Lời giải, các đoạn văn và công thức.}
  {Giải thích cách chọn phương pháp và kiểm tra kết quả.}
```

Đối số ngoặc vuông đầu của `\sttwocolsol` vẫn là tên phần phân tích; ngoặc vuông thứ hai mới chứa `layout=...`. Có thể dùng `\sttwocolsol[][layout=stacked]{...}{...}` nếu không cần tên.

Quy tắc tự động: phân tích của `\stexplain` cao hơn 100 pt; phân tích của `\sttwocolsol` cao hơn 112,5 pt; hoặc lời giải ở cột hẹp cao hơn 32% chiều cao thân trang sẽ chuyển sang dọc. Chế độ tự động đo thử nội dung, bảo vệ nhãn tham chiếu, chỉ mục, lệnh ghi nội dung và khôi phục các bộ đếm LaTeX trước khi dàn thật. Có thể đăng ký trạng thái tùy biến hoặc bỏ đo thử theo hướng dẫn dưới đây.

Không thu nhỏ phông để ép vừa. Nếu một công thức vẫn dài hơn cả thân trang, tác giả cần ngắt công thức bằng `aligned`, `split` hoặc `multline`. Hình vẽ và bảng riêng lẻ vẫn giữ nguyên khối.

## Đánh số và tra cứu toàn sách

Chọn một chính sách trong phần khai báo trước nội dung:

```tex
\stnumbering{section}    % mặc định: 1.2.1, 1.2.2, ... trong Bài 1.2
% \stnumbering{chapter}    % 1.1, 1.2, ... trong Chương 1
% \stnumbering{continuous} % 1, 2, 3, ... toàn sách
```

Ví dụ và nhóm lý thuyết (định nghĩa, định lý, hệ quả, tính chất) có dãy riêng theo cùng chính sách. Công thức đóng khung và phương trình đánh số dùng chung dãy `equation`. Các công thức `align*`, `equation*`, `\[...\]` không đánh số vẫn giữ nguyên.

Công thức tự động và nhãn bền vững:

```tex
\stformula[eq:lagrange]{auto}{f'(c)=\frac{f(b)-f(a)}{b-a}}
Xem công thức~\eqref{eq:lagrange}.
```

Cú pháp `\stformula{1.2}{...}` cũ tiếp tục dùng được; đó là số do tác giả chỉ định và vẫn chiếm một vị trí trong dãy phương trình. Nên dùng `auto` cho sách mới. Đặt nhãn theo ý nghĩa, tránh tên phụ thuộc thứ tự như `congthuc3`.

```tex
\stsection{2.1}{Tên bài}\label{sec:don-dieu}
\begin{stexample}[id=ex:parabol-dinh]{Đỉnh parabol}
  Nội dung...
\end{stexample}
\begin{sttheorem}[Điều kiện cực trị]\label{thm:cuc-tri}
  Nội dung...
\end{sttheorem}
```

`\ref`, `\eqref`, `\nameref`, `\autoref` liên kết theo nhãn. Khi đổi thứ tự nội dung, giữ nguyên các khóa nhãn và biên dịch lại. Các lệnh đặt lại số thủ công `\stresetex` và `\stresethm` vẫn hoạt động; định danh PDF của các đối tượng này không trùng khi đặt lại số. Hai lệnh cũ `\stthmsectionnumbers` và `\stthmplainnumbers` chỉ ghi đè chính sách cho nhóm lý thuyết; lệnh thứ hai hiện đánh số liên tục thật sự qua các bài.

Bài tập vẫn đặt lại số câu ở mỗi phần. Dùng nhãn riêng và tham chiếu có ngữ cảnh:

```tex
\begin{stmcq}[id=q:dao-ham-tich]
  Đề bài...
  \choices{\True A}{B}{C}{D}
  \loigiai{Lời giải...}
\end{stmcq}
Xem \stqref{q:dao-ham-tich}.
```

`\ref{q:...}` vẫn trả số câu ngắn. `\stqref{q:...}` ghi đủ Chương – Bài tập – Phần – Câu và dẫn tới đề. Lời giải cuối sách luôn kèm nguồn; nhãn tiếp nối cũng có nguồn và số câu. Bảng đáp án và lời giải giữ đúng từng phần do tác giả khai báo, kể cả nhiều phần cùng loại câu hỏi.

Cây dấu trang PDF theo cấp Chương → Bài → Mục/Bài tập → Phần. Các tiêu đề và mục lục có đích liên kết riêng, không mượn đích của đối tượng đứng trước. Có dấu trang cho mục lục và các nhóm đáp án.

Nếu không dùng trang bìa, `\tableofcontents` tự bắt đầu phần đầu sách bằng số La Mã. Có thể gọi `\stfrontmatter` để bắt đầu phần này rõ ràng; `\stmainmatter` chuyển về trang 1 ở bên phải, tránh trùng định danh trang giữa mục lục và nội dung chính.

## Trục căn hàng ở trang chẵn

Nhãn ví dụ, tên ví dụ, khối tiêu đề bài và tiêu đề mục lục giữ trục theo thân bài ở cả trang chẵn và lẻ. Phần đường kẻ hoặc nền có thể kéo sang cột lề ngoài, nhưng không kéo chữ theo. Cơ chế xác định trang vẫn dùng nhãn vị trí sau khi ngắt trang, nên cần biên dịch lại khi LaTeX yêu cầu.

Tiêu đề phần bài tập ở chế độ thường theo trục thân bài. Với bài tập `full`, tiêu đề phần và câu hỏi cùng dùng toàn bộ vùng thân bài cộng cột lề. Banner Bài tập và trang mở chương tiếp tục sử dụng bố cục trải rộng riêng.

## Gia cố dàn thử và câu hỏi nhiều trang

Câu hỏi không còn chạy toàn bộ nội dung hai lần để đo chiều cao. Khối đã dàn được giữ lại và tách trang trực tiếp; nhãn tham chiếu, lời giải và số câu được tạo ở lần dàn thật. Việc nhận diện `\True` trong các mệnh đề Đúng/Sai chỉ xét dấu đánh dấu, không chạy lại mệnh đề. Đo độ rộng phương án trắc nghiệm sử dụng cơ chế đo thử có bảo vệ.

Bài tập `full` mở sang phải ở trang lẻ và sang trái ở trang chẵn cho từng đoạn trang, kể cả khi câu bắt đầu ở trang chẵn. Lời giải bản giáo viên áp dụng cùng nguyên tắc. Không cần chèn lệnh đổi lề thủ công trong câu hỏi.

Chú thích chân trang trong câu hỏi được đánh số theo dãy `footnote` thông thường và đặt ở cuối khối câu hỏi. Trong phép đo thử lời giải, nội dung chú thích không được ghi thêm vào khối đang dàn; lần dàn thật giữ một bản chú thích.

Có thể bỏ phép đo bố cục cho riêng một khối:

```tex
\sttwocolsol[Phân tích][trial=false]{Lời giải...}{Phân tích...}
\stexplain[trial=false]{x=1}{Phân tích...}
```

Nếu `layout=auto`, `trial=false` dùng bố cục dọc. Có thể chọn thẳng `layout=columns` hoặc `layout=stacked` khi đã quyết định bố cục.

Bỏ các phép đo thử bố cục và độ rộng phương án trên toàn tài liệu:

```tex
\stsettrialmode{off}
% Bật lại:
\stsettrialmode{guarded}
```

Khi tắt đo thử, lời giải tự động dùng bố cục dọc và phương án trắc nghiệm dùng một cột. Mặc định vẫn là `guarded`.

Với lệnh tùy biến thay đổi trạng thái toàn cục, đăng ký các thanh ghi đếm hoặc macro cần khôi phục sau mỗi phép đo:

```tex
\newcount\mycount
\def\mystate{initial}
\stregistertrialcount{\mycount}
\stregistertrialmacro{\mystate}
```

Bộ đếm tạo bằng `\newcounter` được khôi phục sẵn. Nhãn, chỉ mục, ghi mục lục, nội dung chú thích và các lệnh `\write` trực tiếp (kể cả `\immediate\write`) không được phát ra từ phép đo thử.

Dành lệnh có tác động phụ chỉ cho lần dàn thật:

```tex
\stfinalonly{\MyExportCommand}
```

Hoặc thay nội dung phức tạp bằng phần đại diện chỉ trong lần đo:

```tex
\stmeasureas{Đoạn văn đại diện có độ dài gần tương đương.}{\MyComplexContent}
```

Cơ chế này không cách ly mọi lệnh TeX tùy ý. Các thao tác mở/đóng tệp, gọi chương trình ngoài, sửa thanh ghi khác hoặc thay đổi trạng thái ngoài các mục đã đăng ký cần đặt trong `\stfinalonly`, biểu diễn qua `\stmeasureas`, hoặc dùng chế độ tắt đo thử.

## Hiệu chỉnh theo phông thực tế

Times và Helvetica có thông số riêng cho chữ hỗ trợ và nhãn. Với Helvetica (họ `phv`), gói chia cỡ mục tiêu cho 0,92 trước khi chọn phông, nên chữ xuất ra đạt cỡ mục tiêu thay vì bị giảm thêm 8%.

| Vai trò | Times: cỡ khai báo | Helvetica: cỡ khai báo bù | Cỡ mục tiêu | Khoảng dòng |
| --- | --- | --- | --- | --- |
| Nội dung hỗ trợ | 9,5 pt | khoảng 10,3261 pt | 9,5 pt | 12,5 pt |
| Nhãn định vị | 8 pt | khoảng 8,6957 pt | 8 pt | 10 pt |

Các giá trị là đơn vị pt của TeX. PDF dùng đơn vị điểm 1/72 inch, nên công cụ đọc PDF báo khoảng 9,4645 và 7,9701 tương ứng; đó là chuyển đổi đơn vị, không phải chữ bị thu nhỏ lại.

Các lệnh cũ `\stsetsupportfont{cỡ}{khoảng dòng}` và `\stsetlabelfont{cỡ}{khoảng dòng}` đặt cùng mục tiêu cho cả hai họ phông. Có thể hiệu chỉnh riêng:

```tex
\stsetsupportserif{9.5}{12.5}
\stsetsupportsans{9.5}{12.5}
\stsetlabelserif{8}{10}
\stsetlabelsans{8}{10}
```

Đầu vào là cỡ mục tiêu, không cần tự chia cho 0,92. Chọn Helvetica mục tiêu 10 pt bằng `\stsetsupportsans{10}{13}`; Times vẫn giữ cấu hình của nó.

Đổi giữa `\rmfamily`, `\sffamily`, `\ttfamily` trong cùng một vai trò đọc sẽ giữ cỡ mục tiêu tương ứng. Khi tác giả gọi cỡ chữ rõ ràng qua `\fontsize`, `\small`, `\normalsize`, v.v., cơ chế theo vai trò kết thúc để giữ thông số tác giả đã chọn. Các tiêu đề lớn và cỡ chữ chỉ định riêng trong hình vẽ giữ cách chọn cỡ trước đây.

Điểm xuống dòng ở dấu phẩy và dấu `|` trong danh sách tùy chọn của bảng hướng dẫn được bổ sung để chữ lớn hơn vẫn nằm trong cột. Không thu nhỏ chữ để ép vừa.

Có bản mẫu `build-duplex/kiem-tra-co-chu.pdf` để in ở kích thước thực (100%), gồm chữ thường, đậm, nghiêng, dấu tiếng Việt và ghi chú lề. Việc đo cỡ phông trong PDF đã được kiểm tra; đánh giá trên giấy thực tế còn phụ thuộc giấy và thiết bị in.

## Tổ chức mã trong một tệp (v4.10)

`stewartvn.sty` vẫn là một gói độc lập trong một tệp. Các khối dưới đây là ranh giới tổ chức nội bộ, không phải các tệp cần nạp thêm và không tạo phạm vi TeX riêng.

Tìm `[Mxx]` để tới khối; tìm `[xx.yy]` để tới thành phần trong khối. Đầu mỗi khối ghi vai trò, giao diện công khai, trạng thái sở hữu, phụ thuộc và nội dung cần kiểm chứng.

| Dấu tìm | Khối | Nơi chỉnh chính |
| --- | --- | --- |
| `[M01]` | Cấu hình | Tùy chọn và mặc định |
| `[M02]` | Nền tảng | Các gói phụ thuộc |
| `[M03]` | Nhận diện | Vai trò chữ, cấu hình phông, bảng màu |
| `[M04]` | Hình học | Lề, trục căn hàng, khối trải rộng |
| `[M05]` | Trạng thái và số | Trạng thái sách, bộ đếm, chính sách số, công tắc |
| `[M06]` | Điều hướng | Đầu/chân trang, mục lục |
| `[M07]` | Cấu trúc sách | Bìa, chương, bài, mục, tiêu đề khối dùng chung |
| `[M08]` | Lý thuyết | Định nghĩa, định lý, công thức, chứng minh |
| `[M09]` | Ví dụ và lời giải | Mức độ, bố cục thích ứng, đo thử, luyện tập |
| `[M10]` | Hỗ trợ và trực quan | Ghi chú, mô hình, dự án, bảng, hình, chiến lược |
| `[M11]` | Bài tập | Banner, phần, luồng câu hỏi, các loại câu |
| `[M12]` | Đáp án | Kho dữ liệu, ngữ cảnh nguồn, bảng đáp án, lời giải |
| `[M13]` | Tổng kết và hướng dẫn | Tổng kết chương, sơ đồ tư duy, bảng tra lệnh |
| `[M14]` | Khởi tạo | Hook phông, đặt lại số câu, kiểu trang, tích hợp PDF |

Lệnh có `@` là nội bộ; tên và cú pháp các lệnh dành cho người soạn được giữ nguyên. M05 khai báo trạng thái sách và các bộ đếm; M07 cập nhật thông tin chương/bài, M06 xóa thông tin tiêu đề khi mở mục lục. M12 sở hữu kho đáp án; M11 ghi các trường câu hỏi theo giao thức của kho này.

Một số lệnh được định nghĩa trước helper mà chúng gọi; helper phải có sẵn khi dàn tài liệu, không nhất thiết phải có tại thời điểm định nghĩa lệnh. Các điểm gọi trước/định nghĩa sau có chủ ý được ghi ở đầu khối. Hook và lệnh vá được đăng ký ở M14 sau khi các lệnh đích đã tồn tại.

Hai ngoại lệ nạp thư viện được ghi rõ: `kvoptions` ở M01 để phân tích tùy chọn, `hyperref` ở M14 để giữ thứ tự tích hợp cuối gói. Tùy chọn `marginfix` vẫn đăng ký nạp bằng `AtEndOfPackage` trong M01.

Đợt sắp xếp v4.10 giữ nguyên các dòng mã thực thi (ngoại trừ nhãn phiên bản), chỉ đổi vị trí và chú thích tổ chức. Các giới hạn chức năng đã nêu trong đánh giá trước vẫn là công việc riêng.

## Kiểm tra dữ liệu đầu vào (v4.11)

Đầu vào không hợp lệ gây lỗi `Package stewartvn Error` kèm mã `STV-*`, tên tham số và cách sửa. Nên biên dịch bằng `pdflatex -halt-on-error` để dừng ngay tại lỗi đầu tiên. Nếu tiếp tục ở chế độ nonstop, một số thành phần có giá trị dự phòng để hạn chế lỗi dây chuyền; PDF từ lượt biên dịch có lỗi chưa được dùng làm bản phát hành.

| Nội dung | Quy tắc |
| --- | --- |
| Trắc nghiệm `stmcq` | Có đúng một lệnh `\choices`, bốn phương án có nội dung và đúng một phương án chứa dấu `\True` trực tiếp |
| Đúng/Sai `sttfq` | Có đúng một khối `\tfchoices` đủ bốn ý có nội dung; cho phép cả bốn đúng hoặc cả bốn sai |
| Trả lời ngắn `stsaq` | Không rỗng, tối đa bốn ký tự; chỉ chữ số, dấu âm đầu chuỗi và dấu phẩy thập phân tùy chọn |
| Mức độ `mucdo` | `NB`, `TH`, `VD`, `VDC` |
| Chế độ và chủ đề | `student/teacher/keyonly`; `stewart/cambridge/oxford/monochrome` |
| Điểm tự luận `diem` | Số không âm, dùng dấu chấm cho phần thập phân của tham số |
| Icon | `cas`, `graph`, `real`; tỷ lệ icon dương |
| Phông chữ | Cỡ và khoảng dòng dương; khoảng dòng không nhỏ hơn cỡ mục tiêu |
| Lề | `inner` và `outer` dương; `bindingoffset` không âm; `outer` chứa đủ cột lề và khoảng cách (ít nhất 4,4 cm); tổng lề để lại vùng chữ rộng hơn 2,15 cm trên A4 để chứa nhãn và tên bài |
| `immini` | `ratio` và `gap` không âm, tổng nhỏ hơn 1; phần văn bản còn bề rộng dương; `align=auto/t/c/b` |
| `stgraph` | Các giới hạn là số, cận dưới nhỏ hơn cận trên, `unit` dương, `ticks=true/false`; khi bật ticks, cận phải viết bằng số nguyên |
| `stbbt` | `colw`, `lw` dương; ít nhất hai nhãn x, n-1 dấu cho n nhãn x và n giá trị y; dấu khoảng chỉ là `+` hoặc `-`; hệ số mẫu `a=+/-` |
| Khung hình | Chiều cao hình lề và hình dự án dương |
| Lĩnh vực mô hình | `Kinh tế`, `Vật lý`, `Sinh học`, `Kỹ thuật` |

Đáp số ngắn hợp lệ: `0`, `9999`, `-123`, `0,5`, `-1,5`, `2026`. Khoảng trắng ở hai đầu được bỏ trước khi lưu. Đáp số `12345`, `-12,5`, `1.5`, `1,`, dấu âm đứng riêng hoặc công thức LaTeX không được chấp nhận. Dùng chuỗi đáp số đã tính xong, không đặt lời tính hoặc biểu thức toán vào ô đáp số. Đáp số sai không còn bị cắt âm thầm thành bốn ký tự.

Các kích thước nhận số có đơn vị TeX (`cm`, `mm`, `pt`, v.v.), thanh ghi độ dài tạo bằng `\newlength`, hoặc tỷ lệ của các độ dài chuẩn như `0.5\linewidth`. Với biểu thức kích thước phức tạp, tính trước vào một thanh ghi độ dài rồi truyền thanh ghi đó. Các tham số tỷ lệ, cỡ phông, khoảng dòng và tọa độ số không nhận chuỗi tên hoặc đơn vị tùy ý.

Ví dụ một câu trắc nghiệm hợp lệ:

```tex
\begin{stmcq}[mucdo=TH, id=q:dao-ham]
  Đạo hàm của $f(x)=x^2$ là gì?
  \choices{$x$}{\True $2x$}{$x^2$}{$2$}
  \loigiai{Ta có $f'(x)=2x$.}
\end{stmcq}
```

Các phép kiểm tra dùng chung nằm tại `[02.02]`; điểm gọi kiểm tra được đặt ở khối sở hữu đầu vào tương ứng. Chức năng này kiểm tra cấu trúc và miền giá trị dữ liệu, không xác minh tính đúng của nội dung toán học hoặc của đáp án mà tác giả đã đánh dấu.

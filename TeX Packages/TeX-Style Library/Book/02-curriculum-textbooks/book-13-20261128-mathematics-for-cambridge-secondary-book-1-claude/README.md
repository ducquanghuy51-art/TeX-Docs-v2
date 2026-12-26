# Class sách Toán trung học (`mcs`)

Class LuaLaTeX tái tạo hình thức một sách giáo khoa Toán trung học cơ sở, dựa trên đặc tả đo từ trang mẫu.

**Trạng thái:** class mới có **khung trang** (dải đầu trang, tab chạy, số trang, khối chữ, bộ màu). Đã có tiêu đề lớn, mục lục hai cột, trang giới thiệu (hai cột, danh sách, hộp số câu). Chưa có hộp sư phạm hay khối bài tập. Font là font thế: bề rộng đã hiệu chỉnh, hình chữ và độ đậm còn khác bản gốc (ADR-004).

- Đặc tả: [design/master-spec.md](design/master-spec.md)
- Kế hoạch: [plans/plan-001_2026-11-29_mcs-class-blueprint.md](plans/plan-001_2026-11-29_mcs-class-blueprint.md)
- Quyết định kiến trúc: [docs/adr/](docs/adr/)

**Bản quyền:** sách mẫu là tài liệu của bên thứ ba. Không commit trang gốc, ảnh trích từ trang gốc, đồ hoạ của sách hay trang chép nguyên văn (xem mục 3 của plan-001).

## Quy ước đặt tên thư mục dự án
- Định dạng chuẩn: `book-XX-YYYYMMDD-<slug-viet-thuong-gach-ngang>` (không khoảng trắng, không dấu, không chữ hoa).
- Ví dụ: `book-15-20261129-linear-algebra-strang`

## Cấu trúc thư mục
- `src/`: Mã nguồn chính (`<pkg>.cls`, `<pkg>.sty`, `modules/`, `lua/`, `def/`, `assets/`).
- `docs/`: Tài liệu hướng dẫn (`user-guide.md`), API (`api-reference.md`), và `adr/`.
- `design/`: Đặc tả thiết kế (`master-spec.md`, `parts/`, `layouts/`).
- `plans/`: Kế hoạch triển khai theo mốc (`plan-001_YYYY-MM-DD_<ten>.md`).
- `reviews/`: Báo cáo kiểm toán QA (`rev-001_YYYY-MM-DD_<ten>.md`).
- `examples/`: Tài liệu mẫu (`showcase.tex`, `showcase.pdf`).
- `tests/`: Bộ kiểm thử tự động (`cases/`, `fixtures/`, `expected/`, `scripts/`).
- `build/`: Đầu ra biên dịch tạm (bị `.gitignore` bỏ qua).
- `raw/`: Tài liệu tham chiếu gốc (bị `.gitignore` bỏ qua).

## Dùng class
```latex
\documentclass{mcs}            % hoặc [trim=195x255]
\begin{document}
\mcsTheme{ch1}                 % front, ch1, ch2, ch3, back; bắt đầu trang mới
\mcsRunningChapter{1}{Chapter title}
\pagestyle{mcs-chapter}        % đặt sau hai lệnh trên
Text.
\end{document}
```
Mục lục khai bằng tay, hai cột do tác giả tự chia:
```latex
\mcsRunningTitle{Contents}
\pagestyle{mcs-toc-first}
\mcsHero{Contents}
\mcsTocPage[205]{%            % 205: baseline dòng đầu dưới tiêu đề lớn; bỏ trống ở trang tiếp
  \mcsTocUnit{Preface}{5}
  \mcsTocGap
  \mcsTocChapter{1}{Chapter title}{7}
  \mcsTocSection{1.1}{Section title}{8}
  \mcsTocClosing{Summary}{12}
}{%                           % cột phải
  \mcsTocBack{Index}{99}
}
```

Trang văn xuôi hai cột (kiểu trang giới thiệu):
```latex
\mcsIntroRhythm
\mcsColumns{%
  \mcsUnitHeading{Heading}
  Prose.\par
  \begin{mcsbullets}
    \mcsFeature{Label} description.
    \item Item with a boxed question number \mcsQBox{1} or \mcsQBox*{2}.
  \end{mcsbullets}
}{%
  \mcsNoteLabel{A note:}
  More prose.\par
  \mcsSignature{Name}
}
```

Nội dung chương (M6). Số mục, số bài, số ví dụ lấy theo số chương của `\mcsRunningChapter`:
```latex
\mcsTheme{ch1}
\mcsRunningChapter{1}{Chapter name}
\pagestyle{mcs-chapter}
\mcsColumns{%
  \mcsSection{A section title\\on two lines}
  Prose with a negative number \ng 4 and a box \mcsBlank.\par
  \mcsAdjust{12}
  \begin{mcsexample}
    Work out $\ng 2 + 5$.\par
    \mcsSolution
    $\ng 2 + 5 = 3$\par
  \end{mcsexample}
}{%
  \begin{mcsexercise}
    \mcsq{Work out:}
    \begin{mcsparts}{51/85,232/266}
      \mcsp{$8 \times 7$}\mcsp{$63 \div 9$}
    \end{mcsparts}
    \mcsq[extend]{A harder question.}
    \mcsq[challenge]{A harder one still.}
  \end{mcsexercise}
  \mcsAdjust{20}
  \begin{mcsdots}
    \item A fact.
    \item Another fact.
  \end{mcsdots}
}
```
- `mcsexercise[continued,digits=2,full,height=<U>,suffix=...]`: `continued` là mảnh tiếp (không lặp tiêu đề, giữ số câu); `digits=2` cho khối có số câu từ 10.
- `mcsexample[<chiều cao khung, U>]`: bỏ trống thì khung tự co.
- `mcsparts{<x nhãn>/<x chữ>,...}`: toạ độ từ mép trái khối, đơn vị U; tuỳ chọn `inline`, `roman`. `\mcsmore` là dòng nối, `\mcsnewrow` kết thúc hàng sớm.
- Bảng: `mcsdatatable[<kiểu chữ>]{<colspec tabularray>}{<cao hàng, U>}` (29A), `mcsgridtable{<colspec>}{<cao hàng, U>}` (29B).
- Khối bài tập, hộp và bảng không tự ngắt qua cột; chia tay bằng mảnh `continued`.

Hộp và hình toán (M7):
```latex
\mcsTheme{ch1}
\mcsRunningChapter{1}{Chapter name}
\pagestyle{mcs-chapter}
\mcsColumns{%
  \begin{mcscallout}{tech}
    Visit the website.\par
    \mcsurl{www.example.org}\par
  \end{mcscallout}
  \mcsAdjust{20}
  \begin{mcscallout}{invest}
    \mcsboxpart{a}{A first task,\\on two lines.}
    \mcsboxpart{b}{A second task.}
  \end{mcscallout}
  \mcsAdjust{20}
  Press \mcskey{5} \mcskey{$=$} on your calculator.\par
}{%
  \begin{mcsclipping}
    A short news item.
  \end{mcsclipping}
  \mcsAdjust{120}
  \hbox{\kern30\mcsU\mcsnumberline{36}{0,1,2,3,4,5,6,7,8,9,10}{\mcsjump{7}{2}{34}{$-5$}}}
  \mcsAdjust{150}
  \hbox{\kern70\mcsU\mcsaxistable{Second\\number}{First\\number}{0/0/1,1/0/4,0/1/2,1/1/5}}
  \mcsAdjust{140}
  \hbox{\mcscellgrid{3}{3}{40}{mcs-col-13}\qquad\mcsnote{A note}}
}
\mcsbubble{620}{900}{800}{950}{700}{980}{First line\\second line}
```
- `mcscallout[column|full]{tech|invest|activity}`; trong hộp dùng `\mcsboxpart`, `\mcsboxhead`, `\mcsurl`. Hộp tự co, không ngắt trang.
- `\mcsbubble[<kiểu chữ>][<baseline đầu, U>]{x0}{y0}{x1}{y1}{đuôi x}{đuôi y}{chữ}`: toạ độ **trang**, không chiếm chỗ. Nhân vật là tranh, không thuộc class.
- `\mcsnumberline`, `\mcsaxistable`: gốc tại vị trí hiện thời, không chiếm chỗ; chừa khoảng bằng `\mcsAdjust`.
- `\mcsSection[<vị trí tên, U>]{...}`: dùng khi số mục dài.
- `\mcsColumns` đặt cột tính từ vị trí hiện thời: nếu trang có hộp toàn khối ở trên hai cột, gọi `\mcsColumns[<baseline>]` trước rồi mới đến hộp.

Panel đôi của Summary và "Before you start" (M8). Hộp đặt theo toạ độ trang, không chiếm chỗ trong dòng chảy; chia qua trang bằng tay, giữa các hàng:
```latex
\mcsTheme{ch1}
\mcsRunningChapter{1}{Chapter name}
\setcounter{page}{34}\pagestyle{mcs-chapter}
\begin{mcsdual}[part=first,tab=Summary,lefthead=You should know,righthead=Check out]
  \mcsPair{A first fact,\\on two lines.}{A first question.}
  \mcsPair[200]{A second fact.}{A second question.}
\end{mcsdual}
\clearpage
\begin{mcsdual}[part=last,top=101]
  \mcsPair{A third fact.}{A third question.}
\end{mcsdual}
```
- `part=only|first|middle|last` quyết định nút ▷ ◁ và tab; mảnh `middle`, `last` kế thừa `width` và `split`.
- `\mcsPair[<chiều cao hàng>][<baseline đầu dưới đỉnh hàng>]{trái}{phải}`; `\mcsPair*` không đánh số. Hàng cao theo bên dài hơn; chiều cao khai chỉ làm hàng cao thêm.
- Khoá khác: `top`, `left`, `bottom`, `next`, `righttext`, `rightnum`, `norules` (không vẽ nét ngăn hàng).
- Hộp vượt vùng thân, hoặc cao hơn `bottom` đã khai, làm bản dựng **dừng với lỗi**.

Trang mở chương (M9). Mọi khối đặt theo toạ độ trang; hoạ tiết nền, hình số chương và ảnh là hình **giữ chỗ**:
```latex
\mcsTheme{ch2}
\setcounter{page}{37}
\mcsChapterOpener[85]{2}{Chapter name}
\mcsOpenBoxTwo[bottom=620]{296}{Objectives}
  {\begin{mcsbullets}\item A first aim.\end{mcsbullets}}
  {\begin{mcsbullets}\item A second aim:
     \begin{mcsdashes}\item with a detail.\end{mcsdashes}
   \end{mcsbullets}}
\mcsOpenBox[bottom=900]{660}{What's the point?}{One column of text,\\on two lines.}
\mcsPinnedPhoto{730}{780}{387}{250}{7}
\begin{mcsdual}[part=first,tab=Before you start,tabwidth=326,tabshift=-9,tabup=5,head=74,
                left=126,top=960,width=853,split=420,bottom=1300,lefthead=You should know,righthead=Check in]
  \mcsPair[0][105]{A fact.}{A question.}
\end{mcsdual}
```
- `\mcsChapterOpener[<rộng hình số>][<x tên chương>]{số}{tên}` đặt bộ đếm, tab chạy và dùng page style `mcs-opener` cho trang đó; trang sau phải gọi `\pagestyle{mcs-chapter}`.
- `\mcsOpenBox`, `\mcsOpenBoxTwo`: khoá `bottom`, `first`. Bỏ `bottom` thì hộp tự co. Cao quá đáy đã khai, hoặc ra ngoài thẻ trắng, làm bản dựng dừng với lỗi.
- Phần tiếp của "Before you start" ở trang sau dùng `mcsdual[part=last]`.

Chỉ mục (M10). Mỗi trang bốn cột, tác giả tự chia mục vào cột:
```latex
\mcsTheme{back}
\setcounter{page}{319}\pagestyle{mcs-index}
\mcsHero[filled]{Index}
\mcsIndexPage[top=207,bottom=607]
  {\mcsentry{alpha, 10--12}
   \mcsentry[1]{first kind, 11}
   \mcsentry[1]{a longer sub-entry,\\14--18}
   \mcsindexgap
   \mcsentry{beta, 20--4}}
  {\mcsentry{gamma, 31}\mcsindexgap\mcsentry{delta, 42}\mcsseealso{alpha}}
  {\mcsentry{epsilon}\mcsindexgap\mcsentry{zeta, 55}}
  {\mcsindexragged\mcsentry{eta, 60}}
```
- `\mcsentry[0|1|2]{...}`: mục chính, mục phụ, cấp ba; dòng nối tự treo. Nhập dải trang nguyên văn.
- `bottom=` làm các cột kết thúc cùng baseline bằng cách giãn `\mcsindexgap`; `\mcsindexragged` bỏ một cột ra. Cột không có khoảng ngăn giữ nhịp thường.
- Cột cao quá đáy đã khai, hoặc quá vùng thân, làm bản dựng dừng với lỗi.
- `\mcsHero[filled]` là tiêu đề nền đặc (02B); mặc định `outline`.

Page style: `mcs-toc-first`, `mcs-toc-cont`, `mcs-front`, `mcs-opener`, `mcs-chapter`, `mcs-index`. Chỉ hỗ trợ LuaLaTeX.

## Tài liệu

- [Hướng dẫn dùng](docs/user-guide.md) · [Tra cứu API](docs/api-reference.md) · [Ví dụ đầy đủ](examples/showcase.tex)
- [Báo cáo kiểm toán chất lượng](reviews/rev-001_2026-11-29_qa-audit.md): kết quả đo, ngoại lệ, hạng mục **chưa đạt**.

Biên dịch ví dụ đầy đủ:
```powershell
latexmk examples/showcase.tex
```

## Kiểm tra class
Kiểm tài liệu: showcase, độ phủ API, thang đo và phụ lục đặc tả (không cần `raw/`):
```powershell
python tests/scripts/verify_showcase.py
```
Sau khi đổi `src/def/`, ghi lại phụ lục của đặc tả:
```powershell
python tests/scripts/sync_spec.py --write
```
Phần so với trang gốc cần `raw/`; phần còn lại chạy được không cần.
```powershell
python tests/scripts/verify_mechanics.py
```
```powershell
python tests/scripts/verify_frame.py
```
Nội dung chương: hành vi, rồi so tr.33, 15, 9. **Phần so trang hiện chưa đạt** (xem plan-001, M6); thêm `--behaviour-only` để chỉ chạy hành vi:
```powershell
python tests/scripts/verify_chapter.py
```
Hộp và hình toán: hành vi, rồi so tr.19, 23, 24, 28. **Phần so trang hiện chưa đạt** (plan-001, M7):
```powershell
python tests/scripts/verify_boxes.py
```
Summary và Consolidation: hành vi (gồm các ca phải báo lỗi), rồi so tr.8, 32–36. **Phần so trang hiện chưa đạt** (plan-001, M8):
```powershell
python tests/scripts/verify_dual.py
```
Trang mở chương: hành vi, rồi so tr.7, 37, 49. **Phần so trang hiện chưa đạt** (plan-001, M9):
```powershell
python tests/scripts/verify_opener.py
```
Chỉ mục: hành vi, rồi so tr.319, 320. **Phần so trang hiện chưa đạt** (plan-001, M10):
```powershell
python tests/scripts/verify_index.py
```
Trang giới thiệu: hành vi và so từng dòng với tr.5:
```powershell
python tests/scripts/verify_intro.py
```
Mục lục: hành vi và so từng dòng với tr.3–4 (có 3 ngoại lệ bề rộng; xem plan-001, M4):
```powershell
python tests/scripts/verify_toc.py
```
Bề rộng chữ so với trang gốc, kèm tờ mẫu trong `build/specimen/` (cần `raw/` và `raw/calibration/type-samples.json`):
```powershell
python tests/scripts/verify_type.py --sheet
```
Khảo sát lại font thế, rồi tạo tờ so các lựa chọn:
```powershell
python tests/scripts/survey_fonts.py
```
```powershell
python tests/scripts/compare_choices.py
```

## Đối chiếu với trang gốc
Cần Python với PyMuPDF, Pillow, NumPy, SciPy, và file sách gốc trong `raw/` (không được commit). Chạy từ gốc dự án.

Kiểm tra chính bộ đo:
```powershell
python tests/scripts/verify_harness.py
```
Đo lại trang gốc và so với trị số đặc tả:
```powershell
python tests/scripts/compare_pages.py spec
```
So một bản dựng với trang gốc 3 và 4:
```powershell
python tests/scripts/compare_pages.py candidate build/toc.pdf --pages 3,4
```
Mã thoát: `0` đạt, `1` không đạt, `2` cấu hình sai, `77` bỏ qua vì không có `raw/`. Báo cáo và ảnh chồng nằm trong `build/compare/`.

## Biên dịch nhanh
Áp dụng khi đã có `examples/showcase.tex` (mốc M11).
```powershell
latexmk examples/showcase.tex
```
Kết quả PDF và tệp trung gian sẽ được xuất vào `build/`.

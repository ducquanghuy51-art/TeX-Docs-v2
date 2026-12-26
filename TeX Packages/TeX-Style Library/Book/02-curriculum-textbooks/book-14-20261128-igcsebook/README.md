# igcsebook v1.0

Class LaTeX soạn sách toán theo khuôn đo từ một sách IGCSE. Tài liệu này mô tả Public API, option, cảnh báo và giới hạn. Đặc tả số đo nằm ở CHECKPOINT mới nhất trong `design/`; quyết định và sai lệch nằm ở blueprint trong `plans/`.

> **Quyền sử dụng.** Mã không chứa ảnh, font hay chữ trích từ sách mẫu; ảnh trong `tests/assets/` là ảnh tự tạo. Quyền dùng **thiết kế** và nội dung của một sách thương mại khi **phát hành** là việc bạn cần tự xác nhận (ADR-23).

## 1. Yêu cầu và cách biên dịch

- **Chỉ LuaLaTeX**; đã kiểm trên TeX Live 2025. XeLaTeX và pdfLaTeX dừng với thông báo lỗi.
- Font của profile `substitute` có sẵn trong TeX Live: Fira Sans, Fira, TeX Gyre Termes, TeX Gyre Cursor, TeX Gyre Termes Math, STIX Two Math, Comic Neue.
- Dùng `latexmk` với file cấu hình đi kèm. Nó tự thêm thư mục này vào đường tìm gói, chạy đủ số lượt và chạy bước Index. Không cần shell-escape. Kết quả nằm trong `build/`.

```powershell
latexmk -r duong-dan\latex\latexmkrc ten-tai-lieu.tex
```

Không dùng `latexmk` thì cần đặt `TEXINPUTS`, biên dịch ít nhất hai lượt và tự chạy `texlua tools/igm-index.lua ten.idx`.

```latex
\documentclass{igcsebook}
\begin{document}
\frontmatter
\tableofcontents
\tocfront{Introduction}{v}
\mainmatter
\topic{Numbers}
\chapter{Number and language}
\section{Sets of numbers}
A \keyterm{natural number}\idx{natural numbers} is used for counting.
\backmatter
\tocback{Index}{}
\printbookindex
\end{document}
```

## 2. Option của class

| Option | Giá trị (mặc định đứng đầu) | Tác dụng |
|---|---|---|
| `mode` | `screen`, `print` | `print`: giấy lớn hơn trim 23.50 mỗi cạnh, có TrimBox, BleedBox và dấu cắt |
| `fontprofile` | `substitute`, `licensed` | `licensed` nạp file font **do bạn cung cấp** (tên file trong `igm-fontprofile-licensed.def`). **Profile này chưa được thử** |
| `pagegroup` | `none`, `cmyk` | Page group DeviceCMYK |
| `links` | `false`, `true` | Nạp `hyperref`; bookmark Topic → chương, investigation → mục |
| `marginrule` | `true`, `false` | Chỉ để gỡ lỗi |
| `showframe` | `false`, `true` | Vẽ khung và cột |
| `draft` | | Ảnh thành khung, bỏ bóng; vị trí không đổi |

`oneside` bị từ chối: lề gương là bắt buộc.

Toạ độ tính theo khổ trim 535.75 × 697.32bp (189 × 246mm) giống nhau ở mọi tổ hợp `mode` × `links` × `draft`.

## 3. Public API (v1.0)

### Cấu trúc
| Lệnh | Ghi chú |
|---|---|
| `\topic{tên}` | Tối đa **9** Topic; màu theo số Topic. Không viết cùng `topicopener` |
| `\chapter[coverage=core\|extended, short=tên ngắn]{tên}` | `\\` trong tên để tự ngắt dòng |
| `\section{tên}` | Một cấp, không đánh số |
| `\IgmEndChapter` | Gọi **trước** lệnh ngắt trang do bạn đặt ở cuối chương, để đường lề dừng theo nội dung |
| `core`, `extended` (môi trường) | Màu đường lề: Core và Extended, hoặc chỉ Extended |
| `\investigation`; `\investigationstep{nhãn}{tiêu đề}`; `invquestions[spaced]` | `\investigation` cần có `\topic` trước |

### Trang đôi mở Topic
```latex
\begin{topicopener}[photo=,photo-y=,width=,height=,rule-right=]{Tên Topic}
  \panelchapter[tên ghi đè]{E1.1, E1.2}      % tên mặc định lấy từ \chapter (cần 2 lượt)
  \begin{syllabus}[open=none|top|bottom, chamfer-y=]
    \sylentry{E1.1}{nội dung} \sylcolumnbreak \sylentry{E1.2}{nội dung}
  \end{syllabus}
  \begin{historycard}[bottom=|top=, narrow=, pad=]{Tiêu đề}
    \portrait[width=,height=,right=,top=]{file}{chú thích}   % viết đầu tiên
    Các đoạn văn. \histvar{x}, \histop{=}
  \end{historycard}
\end{topicopener}
```
Luôn bắt đầu ở trang chẵn và chiếm đúng hai trang. `open=bottom` là mảnh Syllabus ở chân trang trái; `open=top` là mảnh nối ở đầu trang phải. Không khối nào tự co: khối tràn sẽ có cảnh báo nêu tên và số bp.

### Văn bản và toán
`\keyterm{}` · `\IgmLeadIn{}` · `itemize` · `\IgmBodyColumn`, `\IgmFullWidth`, `fullwidth` · `\IgmLineLead{}` · `\IgmThinSpace`, `\degreesC`, `\IgmMinus` · `\bookfrac[thin,nolead]{a}{b}` (biến viết `{$x$}`) · `\recur{3}` · `\Nset \Zset \Qset \Rset` · `eqrow`, `\eqsep`

### Bài tập, bảng, hộp
| Lệnh | Ghi chú |
|---|---|
| `exercise[cont=auto\|always\|never]`, `\question` | "(cont)" tự thêm ở trang chẵn |
| `parts{n}` với `\task` | `\task` phải viết trực tiếp trong `parts`; không dùng `\verb` |
| `dottedtable[ladder\|xy\|bank\|widths={...}, align=, x=, rowheight=, headheight=, headrow=, headcol=]` | Không tự ngắt trang |
| `factorladder`, `\tblvar{}` | |
| `workedexample[plural]`, `\example` | Chỉ ngắt trang trước một `\example` |
| `assessment[number=]` | Đánh số lại ở mỗi chương |

### Callout và hình
| Lệnh | Ghi chú |
|---|---|
| `\calloutanchor{tên}`, `\callout[to=,shift=,bend=,width=,at={x,y},tail={x,y},tip={x,y}]{lời}` | Lời và đích phải cùng trang. Mốc viết giữa hai đoạn sẽ chờ đến dòng chữ kế tiếp |
| `\marginfig[width=,height=,x=,shift=]{file}` | Viết ngay trước đoạn hoặc tiêu đề liên quan |
| `questionfigure[columns=,labels=]`, `\figitem[width=,height=]{file}{chú thích}` | |
| `\IgmImage{file}{rộng}{cao}` | Thiếu file: khung giữ chỗ và cảnh báo |
| tikz style `igm figure a` … `h` | 8 cặp màu hình |

### Mục lục và Index
| Lệnh | Ghi chú |
|---|---|
| `\tableofcontents`, `\tocfront{tên}{trang}`, `\tocback{tên}{trang}` | Trang để trống = trang hiện tại. Dòng nhập số trang bằng tay không có liên kết |
| `\idx[sort=khoá, range=begin\|end]{mục!mục con}` | Tối đa 2 cấp. Ghi **nguyên văn**: macro không được bung |
| `\idxsee{mục}{đích}` | "see also" |
| `\printbookindex` | Đặt `\tocback{Index}{}` ngay trước nếu muốn có trong Mục lục |

**Không dùng `\index` chuẩn.** Index xếp theo từng chữ cái; chữ trong ngoặc đơn không tính; mục con bỏ qua mạo từ và một số giới từ ở đầu. **Tiếng Việt phải có `sort=`.** Hai trang liền nhau không tự gộp thành khoảng.

## 4. Gói xung đột và thông báo lỗi

| Trường hợp | Phản ứng |
|---|---|
| `amssymb` | Lỗi: `unicode-math` đã có các ký hiệu |
| `titlesec`, `fancyhdr`, `microtype` | Cảnh báo: vị trí và điểm ngắt dòng không còn được kiểm |
| Đổi lề hoặc khổ trong preamble (`\geometry`, độ dài) | Cảnh báo |
| Khoá hoặc giá trị không hợp lệ | Lỗi, nêu tên khoá |
| Topic thứ 10 | Lỗi |

## 5. Bố cục chưa có mẫu (giả thuyết) và giá trị tự chọn

Những chỗ sau **không phải quy tắc đo được từ sách**. "Có cảnh báo" nghĩa là class tự báo khi bạn rơi vào trường hợp đó; các mục còn lại chỉ được ghi ở đây.

| Chỗ | Cảnh báo |
|---|---|
| Tiêu đề chương từ ba dòng | Có |
| Trang tiêu đề đầu, cuối sách (vị trí chữ bên dưới) | Có |
| Dòng Mục lục xuống dòng; khối Topic dài hơn một trang | Có |
| Khối trang mở Topic bị tràn | Có |
| Giữ khối Topic của Mục lục trên một trang | Không |
| Đầu trang tiếp của Mục lục ở trang lẻ | Không |
| "(cont)" chỉ ở trang chẵn | Không |
| Chữ cái đầu nhóm Index đi cùng mục đầu | Không |
| Quy tắc sắp mục con (rút ra từ 6 trang mẫu) | Không |
| Đỉnh hình lề ngang đầu chữ hoa; khoảng cách trong lưới hình của câu hỏi | Không |
| Giãn dòng khi có hộp hoặc hình cao (`\lineskiplimit` −4bp); khoảng quanh assessment | Không |
| Vị trí mặc định của lời Callout và hai đầu đường dẫn (sách đặt tay) | Không |

## 6. Giới hạn đã biết

- **Không giống hình chữ của sách:** profile `substitute` dùng font thay thế. Ba chuỗi đối chiếu không đạt mục tiêu 1%: "Index" rộng hơn mẫu 4.2%; hai chuỗi tiêu đề trên panel Topic lệch −1.2% và +1.2%. Comic Neue (Callout) thiếu phần lớn chữ tiếng Việt.
- **Không tự khớp từng trang mẫu:** sách được chỉnh tay theo trang (điểm ngắt đường lề, vị trí tiêu đề hai dòng, thẻ lịch sử, lời Callout).
- Trong cột thân, `\linewidth` vẫn là 420bp; `\centering`, `center`, `\raggedright` không theo cột thân. Dùng `\IgmDim{col/body-w}`.
- Một ví dụ con dài hơn một trang sẽ tràn; assessment không đặt trong hộp khác.
- Đường dẫn Callout có thể cắt qua chữ; chỉnh bằng `bend`, `tail`, `tip`. Cảnh báo chồng chữ chỉ xét giữa các lời Callout.
- Màu là RGB theo vector của sách mẫu; chưa có giá trị CMYK của nhà in.
- `\tighten` trong kế hoạch ban đầu **không được dựng**.

Danh sách đầy đủ: blueprint Phần VI và `tests/QA-report.md`.

## 7. Cấu trúc và kiểm thử

- `igm-tokens.sty` là nơi **duy nhất** chứa số đo và màu (hệ số bù font nằm trong file profile). `tools/lint_ssot.py` kiểm điều này.
- Chạy một bộ test: `python tests/run_<tên>.py` với tên `m1`, `m2`, `m2b`, `m3a`, `m3`, `m3c`, `m4a`, `m4`, `m4c`, `m5`, `m6a`, `m6`, `m7`, `fix01`. Cần Python, PyMuPDF, Pillow và `pdffonts`.
- `run_m5`, `run_m6a`, `run_m6` và `run_m7` dùng số đo từ sách; `run_m7` còn đọc sách mẫu trong `raw/` (chỉ để đo).
- Ảnh chồng với sách mẫu: `python tests/run_m7.py --overlay <thư-mục-ngoài-dự-án>`. Ảnh này chứa hình trang sách mẫu, **không** đưa vào dự án.

# Hướng dẫn sử dụng `olympiadbook.sty`

Gói chế bản sách tuyển tập đề thi Olympic và học sinh giỏi. Đề bài và lời giải được soạn cùng một chỗ; gói tự gom lời giải sang Phần 2, tạo mục lục, bảng thống kê và bảng tra cứu theo chuyên đề.

## 1. Bắt đầu nhanh

```latex
\documentclass[11pt,twoside,openright]{book}
\usepackage[theme=navy,paper=17x24]{olympiadbook}
\booktitle{Tuyển tập Đề thi}
\bookauthor{Ban biên soạn}

\begin{document}
\frontmatter
\makecover
\maketitlepage
\tableofcontents
\mainmatter

\part{Đề thi}
\begin{examset}[nam=2025, kythi=VMO, thoigian={180 phút}, tongdiem={7 điểm}]{Ngày thứ nhất}
\begin{problem}[diem=7, dokho=3, chuyende={Số học, Đa thức}]
Nội dung đề bài.

\begin{hint}
Gợi ý.
\end{hint}

\begin{solution}[Cách 1]
Lời giải.\score{7}
\end{solution}

\begin{remark}
Nhận xét.
\end{remark}
\end{problem}
\end{examset}

\OBifanswers{%
\part{Hướng dẫn \& Lời giải}
\printallanswers
}{}

\backmatter
\printexamstats
\printtopicindex
\end{document}
```

Biên dịch ba lượt để mục lục, liên kết và nhãn lề ổn định:

```bash
latexmk -xelatex main.tex
```

Khuyến nghị XeLaTeX hoặc LuaLaTeX. pdfLaTeX cần có `vntex`. Gói được thiết kế cho lớp `book`; `report`, `scrbook`, `memoir` biên dịch được; `article` có cảnh báo và các bảng cuối sách dùng `\section*`.

## 2. Tuỳ chọn gói

| Tuỳ chọn | Giá trị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `theme` | `navy`, `crimson`, `emerald`, `monochrome` | `navy` | Bảng màu |
| `paper` | `17x24`, `b5`, `a4` | `17x24` | Khổ thành phẩm |
| `lang` | `vi`, `en` | `vi` | Nhãn trong sách và thông báo lỗi |
| `font` | `lm`, `pagella`, `none` | `lm` | Bộ font; `none` để tự đặt font |
| `mode` | `full`, `examonly`, `inline` | `full` | Xem mục 3 |
| `problemlabel` | chữ | theo `lang` | Thay chữ “Bài”, ví dụ `Câu` |
| `binding` | độ dài | `5mm` | Lề gáy |
| `examstart` | `new`, `right`, `flow` | `new` | Đề mới bắt đầu ở trang mới, trang lẻ, hay nối tiếp. Ở Phần 2, `right` mở lời giải mỗi đề ở trang lẻ, còn lại luôn sang trang mới |
| `marks` | `true`, `false` | `true` | Hiện mốc `\score` ở lề |
| `tags` | `true`, `false` | `true` | Hiện chuyên đề dưới tiêu đề bài |
| `print` | `true`, `false` | `false` | Quy đổi màu, tắt màu liên kết, đặt TrimBox/BleedBox |
| `printmodel` | `gray`, `cmyk` | `gray` | Hệ màu khi `print=true` |
| `bleed` | độ dài | `0pt` | Phần tràn lề, thường là `3mm` |
| `cropmarks` | `true`, `false` | `false` | Dấu xén; trang PDF rộng thêm 7mm mỗi bên |
| `screen` | `true`, `false` | `false` | Bản đọc màn hình, không chèn trang trắng |
| `mathmacros` | `true`, `false` | `true` | Các macro toán ở mục 7 |
| `fullref` | `true`, `false` | `false` | `\ref` tới bài và số bổ đề có kèm số đề, ví dụ `2.1` và `2.1.1` |
| `auxdir` | tên thư mục | trống | Nơi đặt tệp phụ; xem mục 8 |

Đổi tuỳ chọn không cần sửa tệp nếu nguồn dùng `\OBopts` như `main.tex` mẫu:

```bash
xelatex "\def\OBopts{mode=examonly}\input{main}"
```

Bản gửi nhà in:

```latex
\usepackage[print=true,printmodel=cmyk,bleed=3mm,cropmarks=true]{olympiadbook}
```

## 3. Chế độ biên dịch

| `mode` | Kết quả |
|---|---|
| `full` | Phần 1 là đề; lời giải được gom sang Phần 2 |
| `examonly` | Chỉ có đề; mọi `hint` và `solution` bị loại bỏ |
| `inline` | Lời giải nằm ngay dưới đề, có watermark bản nháp |

`\OBifanswers{<có Phần 2>}{<ngược lại>}` chỉ in nội dung đầu khi `mode=full`.

## 4. Cấu trúc đề và bài

**`examset`** — mọi `problem` phải nằm trong một `examset`.

| Khoá | Khoá tiếng Anh | Ý nghĩa |
|---|---|---|
| `nam` | `year` | Năm |
| `kythi` | `contest` | Kỳ thi |
| `thoigian` | `time` | Thời gian |
| `nguon` | `source` | Nguồn |
| `mota` | `desc` | Mô tả ngắn |
| `tongdiem` | `points` | Tổng điểm; nếu bắt đầu bằng số sẽ được đối chiếu với tổng điểm các bài |
| `tenngan` | `shorttitle` | Tên rút gọn cho đầu trang |

**`problem`**

| Khoá | Khoá tiếng Anh | Ý nghĩa |
|---|---|---|
| `diem` | `points` | Điểm, nhập được `7`, `1.5`, `1,5` |
| `dokho` | `difficulty` | Số nguyên 0 đến 5, hiện bằng sao |
| `chuyende` | `topics` | Danh sách chuyên đề, cách nhau dấu phẩy, đặt trong ngoặc nhọn |
| `nguon` | `source` | Nguồn của bài |

`\settopicorder{Đại số, Số học, Hình học, Tổ hợp}` đặt thứ tự trong bảng tra cứu; khai báo trước các đề.

**Hình cạnh đề bài**

```latex
\begin{probfigure}[0.38]{ <mã tikz> }
Nội dung bên trái.
\end{probfigure}

\probfig[0.38]{ nội dung }{ <mã tikz> }
```

**Thông tin sách:** `\booktitle`, `\bookshorttitle`, `\booksubtitle`, `\bookauthor`, `\bookedition`, `\bookpublisher`. Trang bìa: `\makecover`, `\maketitlepage`. Mô tả cho trang Phần: `\partdescription{...}` đặt trước `\part`. Có thể ngắt tên Phần bằng `\\`, ví dụ `\part[Hướng dẫn \& Lời giải]{Hướng dẫn\\\& Lời giải}`.

## 5. Môi trường đáp án

| Môi trường | Ý nghĩa | Tham số tuỳ chọn |
|---|---|---|
| `hint` | Hướng dẫn | Tiêu đề phụ |
| `solution` | Lời giải | Tiêu đề phụ, ví dụ `[Cách 1]` |
| `remark`, `extension`, `commentary`, `generalization` | Ghi chú | Tiêu đề thay thế |
| `similarprob` | Bài tương tự | `[dapso={...}, tieude={...}]` hoặc `[Tên]` |
| `lemma`, `claim` | Bổ đề, khẳng định | Tên |
| `proofofclaim` | Chứng minh khẳng định | Tiêu đề |

Đặt ở cấp bài toán thì được chuyển sang Phần 2. Đặt trong `solution` thì nằm trong lời giải.

**In lời giải:** `\printallanswers` (tất cả), `\printallsolutions` (không có hướng dẫn), `\printallhints` (chỉ hướng dẫn). Đặt sau toàn bộ các `examset`.

**Bảng cuối sách:** `\printexamstats`, `\printtopicindex`.

## 6. Chấm điểm

```latex
\begin{solution}
Bước một.\score{3} Bước hai.\score{4}
\end{solution}

\begin{markscheme}
\markitem{3}{Chứng minh bổ đề.}
\markitem{4}{Kết luận.}
\end{markscheme}
```

Gói đối chiếu riêng tổng `\score` và tổng `\markitem` của một lời giải với `diem` của bài, rồi ghi cảnh báo vào log nếu lệch. `\score` đặt được trong đoạn văn, `align`, `gather`, `tabular`, `tabularx`.

## 7. Macro toán

Bật khi `mathmacros=true`. Nếu tài liệu đã tự định nghĩa một lệnh trùng tên, định nghĩa đó được giữ.

`\R \N \Z \Q \C \Np \Rp \eps \divides \ndivides \ang{..} \sumcyc \prodcyc \sumsym \lcm \ord \rad \sgn \id \abs{..} \norm{..} \floor{..} \ceil{..} \equivmod{a}{b}{m} \nequivmod{a}{b}{m}`

## 8. Tệp phụ

Mỗi hướng dẫn, lời giải, ghi chú được ghi ra một tệp `<jobname>-ob-E-P-<loại><k>.tex` rồi nạp lại ở Phần 2. Các tệp được ghi lại ở mỗi lượt; xoá chúng bằng `latexmk -c`.

Để không làm đầy thư mục nguồn, dùng `auxdir=obaux`. **Thư mục phải được tạo trước**, vì TeX không tự tạo được và sẽ dừng với lỗi `I can't write on file`. Có thể để latexmk làm việc này trong `.latexmkrc`:

```perl
mkdir 'obaux' unless -d 'obaux';
$clean_ext .= " obaux/%R-ob-*.tex";
```

## 9. Giới hạn cần biết

Lời giải được đọc theo từng dòng, nên:

- `\end{solution}` phải đứng **riêng trên một dòng**. Chữ đứng sau nó trên cùng dòng bị bỏ đi và có cảnh báo trong log; riêng chú thích `%` thì không sao.
- Không viết `\end{hint}\begin{solution}` trên cùng một dòng.
- Không đặt dòng `\end{solution}` bên trong một khối `verbatim` của chính lời giải đó.
- Không bọc `solution` trong một macro do bạn tự định nghĩa.
- Tiêu đề `[...]` phải nằm ngay trên dòng `\begin{solution}`. Ở dòng sau, nó được coi là nội dung.
- Trên bìa, tên sách tự giảm cỡ chữ cho vừa vùng màu; nếu vẫn không vừa, gói cảnh báo trong log.
- `bleed`, `binding` nhận độ dài không âm với đơn vị tuyệt đối (`mm`, `cm`, `pt`...).
- Nếu tự định nghĩa `remark`, `extension`, `commentary`, `generalization` hoặc `similarprob`, nội dung các môi trường đó ở lại Phần 1.
- `table`, `figure` trong đề bài, `hint`, ghi chú, `probfigure` và lời giải khi `mode=inline` được đặt ngay tại chỗ, không trôi; tham số vị trí như `[ht]` bị bỏ qua.
- PDF có `/Lang` nhưng chưa gắn thẻ cấu trúc.

## 10. Kiểm thử

Chạy trước khi sửa gói hoặc phát hành, từ thư mục chứa gói:

```bash
python tests/run_tests.py
```

Dùng `-k <chuỗi>` để chạy một phần, `--no-matrix` để bỏ ma trận tuỳ chọn. Mã thoát khác 0 nghĩa là có ca không đạt. Cần `pypdf` cho ca kiểm tra đích liên kết.

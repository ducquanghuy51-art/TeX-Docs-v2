# Hướng dẫn dùng class `mcs`

Class dựng sách Toán trung học theo bố cục **trang tĩnh**: tác giả quyết định chỗ ngắt dòng, ngắt cột, ngắt trang và vị trí các khối lớn. Class lo hình dạng, màu, đánh số và báo lỗi khi một hộp không vừa.

Danh sách đầy đủ lệnh: [api-reference.md](api-reference.md). Ví dụ dùng mọi thành phần: [examples/showcase.tex](../examples/showcase.tex).

## 1. Yêu cầu và biên dịch

- LuaLaTeX (TeX Live 2025 đã thử). XeLaTeX không được hỗ trợ.
- Font đều là font tự do có trong TeX Live (ADR-004). Đây là **font thế**: chỉ Times (TeX Gyre Termes) khớp metric; slab, sans, bo tròn và viết tay khác hình chữ và bề rộng so với sách mẫu.
- Biên dịch từ gốc dự án để `.latexmkrc` đặt đường dẫn và đưa đầu ra vào `build/`:

```powershell
latexmk examples/showcase.tex
```

## 2. Tài liệu đầu tiên

```latex
\documentclass{mcs}
\begin{document}
\mcsTheme{ch1}
\mcsRunningChapter{1}{First chapter}
\setcounter{page}{9}\pagestyle{mcs-chapter}
\mcsColumns{%
  \mcsSection{A first section}
  Text in the left column.\par
}{%
  \begin{mcsexercise}
    \mcsq{Work out:}
    \begin{mcsparts}{51/85,232/266}
      \mcsp{$2 + 3$}\mcsp{$4 \times 5$}
    \end{mcsparts}
  \end{mcsexercise}
}
\end{document}
```

## 3. Cách nghĩ về trang

**Đơn vị U.** Mọi số đo tính bằng `1U = \paperwidth/1104`. Đổi khổ giấy thì mọi thứ co giãn theo.

**Hai loại khối.**

| Loại | Ví dụ | Cách đặt |
|---|---|---|
| Trong dòng chảy | đoạn văn, tiêu đề mục, bài tập, Example, hộp chức năng, bảng | theo thứ tự viết, chỉnh bằng `\mcsAdjust` |
| Theo toạ độ trang | panel đôi, hộp mở chương, chỉ mục, bóng thoại, ảnh dán, tiêu đề lớn | khai toạ độ; không đẩy nội dung khác |

Khối theo toạ độ trang không chiếm chỗ: nội dung trong dòng chảy trên cùng trang phải tự chừa khoảng.

**Class không tự ngắt khối lớn.** Bài tập, hộp và bảng không ngắt qua cột hay trang. Để chia:

- bài tập: mở mảnh `mcsexercise[continued]`;
- panel đôi: `mcsdual[part=first]` rồi `mcsdual[part=last]`, chia **giữa các hàng**.

**Báo lỗi và cảnh báo.** Panel đôi, hộp mở chương và cột chỉ mục không vừa thì bản dựng **dừng với lỗi**. Cột văn xuôi (`\mcsColumns`) và cột mục lục chỉ **cảnh báo** trong log, nên hãy đọc log.

## 4. Những chỗ dễ vấp

- **Khoảng đứng ở đầu trang bị bỏ.** Sau `\mcsHero` hay `\clearpage`, viết `\null\mcsAdjust{80}` thay vì chỉ `\mcsAdjust{80}`.
- **`\mcsColumns` tính từ vị trí hiện thời.** Nếu trang có một khối rộng cả khối chữ nằm trên hai cột, gọi `\mcsColumns[<baseline>]` **trước** rồi mới đến khối đó.
- **`\mcsIntroRhythm` có hiệu lực lâu dài.** Bọc trang giới thiệu trong `\begingroup … \endgroup`.
- **Số câu hai chữ số.** Khối có câu từ 10 cần `digits=2`.
- **Hình không chiếm chỗ.** Trục số, thang đo, bảng trục cần `\mcsAdjust` để chừa khoảng. Lưới ô thì có kích thước thật và vẽ từ baseline lên.
- **Số âm** viết `\ng 4`, không viết `-4`: sách dùng dấu viết cao, khác dấu trừ.

## 5. Từng loại trang

### Mục lục

```latex
\documentclass{mcs}
\begin{document}
\mcsTheme{front}\mcsRunningTitle{Contents}
\setcounter{page}{3}\pagestyle{mcs-toc-first}
\mcsHero{Contents}
\mcsTocPage[205]{%
  \mcsTocChapter{1}{First chapter}{7}
  \mcsTocSection{1.1}{A first section}{8}
}{%
  \mcsTocBack{Index}{24}
}
\end{document}
```

### Mở chương

Hoạ tiết nền, hình số chương và ảnh dán là **hình giữ chỗ**.

```latex
\documentclass{mcs}
\begin{document}
\mcsTheme{ch2}\setcounter{page}{37}
\mcsChapterOpener[85]{2}{Second chapter}
\mcsOpenBoxTwo[bottom=600]{296}{Objectives}
  {\begin{mcsbullets}\item A first aim.\end{mcsbullets}}
  {\begin{mcsbullets}\item A second aim.\end{mcsbullets}}
\mcsOpenBox{660}{Why}{One column of text.}
\mcsPinnedPhoto{730}{750}{380}{240}{7}
\clearpage\pagestyle{mcs-chapter}
\mcsColumns{A page of the chapter.\par}{}
\end{document}
```

### Tóm tắt chương (panel đôi)

```latex
\documentclass{mcs}
\begin{document}
\mcsTheme{ch1}\mcsRunningChapter{1}{First chapter}
\setcounter{page}{34}\pagestyle{mcs-chapter}
\begin{mcsdual}[part=first,tab=Summary,lefthead=You should know,righthead=Check out]
  \mcsPair{A fact.}{A question.}
\end{mcsdual}
\clearpage
\begin{mcsdual}[part=last,top=101]
  \mcsPair{Another fact.}{Another question.}
\end{mcsdual}
\end{document}
```

### Chỉ mục

Chia mục vào bốn cột bằng tay, nhập dải trang nguyên văn.

```latex
\documentclass{mcs}
\begin{document}
\mcsTheme{back}\setcounter{page}{319}\pagestyle{mcs-index}
\mcsHero[filled]{Index}
\mcsIndexPage[top=207,bottom=300]
  {\mcsentry{alpha, 10}\mcsindexgap\mcsentry{beta, 11}}
  {\mcsentry{gamma, 12}\mcsindexgap\mcsentry{delta, 13}}
  {\mcsentry{epsilon, 14}\mcsindexgap\mcsentry{zeta, 15}}
  {\mcsindexragged\mcsentry{eta, 16}}
\end{document}
```

## 6. Điều chỉnh

- **Số đo:** `src/def/mcs-metrics.def`. Đổi tạm trong tài liệu bằng `\mcsSetMetric`.
- **Màu:** `src/def/mcs-colors.def`; thêm bộ màu mới bằng một dòng `\mcs@declaretheme`.
- **Font:** `src/def/mcs-fontprofile-free.def`. Đổi font sẽ làm thay đổi bề rộng dòng, nên phải ngắt lại các trang tĩnh.
- **Asset thật:** thay hoạ tiết giữ chỗ trong `src/assets/`; hình số chương và ảnh dán hiện vẽ trong `src/modules/mcs-opener.sty`. Tài sản lấy từ sách gốc đặt ở `raw/assets/` (không commit), trừ khi bạn có quyền sử dụng.

## 7. Giới hạn đã biết

Kết quả đo so với sách mẫu và những hạng mục **chưa đạt** nằm ở [báo cáo kiểm toán](../reviews/rev-001_2026-11-29_qa-audit.md). Tóm tắt:

- khổ in thật chưa kiểm chứng;
- font thế làm nhiều dòng lệch bề rộng, nhất là dấu phép tính, chữ trên tab và chữ viết tay;
- các số đo trên từng trang đích được đối chiếu bằng nguồn hiệu chỉnh có chỉnh tay, nên chưa chứng minh class khớp trên trang khác;
- chưa có mẫu cho chương 4–19 và trang Review.

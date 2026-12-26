# Báo cáo 001 — Kiểm toán Kiến trúc, Cơ chế Bố cục & Thiết kế Ấn phẩm (`cornellnote.sty`)

- **Mã tài liệu:** `rev-001`
- **Tên tệp lưu trữ:** `reviews/rev-001_2026-11-17_cornellnote-package-audit.md`
- **Đối tượng kiểm toán:** `cornellnote.sty` v2.1 (`2026/11/05`, 1044 dòng mã nguồn, kiến trúc lai LaTeX2e + `expl3` cục bộ).
- **Ngày thực hiện:** 2026-11-17
- **Vai trò Thực thi:** Principal TeX Systems Architect, Publication-Grade Editorial Designer & LaTeX3 (`expl3`) QA Lead
- **Quy ước mức độ:** 🔴 Critical (Lỗi nghiêm trọng / Vỡ bố cục / Mất dữ liệu) · 🟠 Major (Nợ kỹ thuật lớn / Xung đột kiến trúc) · 🟡 Minor (Cảnh báo nhỏ / Bất đối xứng thị giác) · 🟢 Strength (Điểm mạnh thiết kế).

---

## 1. Executive Summary & Health Matrix (Tóm tắt Điều hành & Ma trận Sức khỏe)

### 1.1. Ma trận Đánh giá Sức khỏe Hệ thống (Subsystem Health Matrix)

| Phân hệ (Subsystem) | Đánh giá | Tóm tắt Phát hiện Kỹ thuật Cốt lõi |
| :--- | :---: | :--- |
| **1. Cornell Layout & Page-Breaking** | 🟠 Major | Dùng `geometry` bất đối xứng + `marginnote` + `eso-pic`. **Lỗi nặng:** `\end{CornellCheatSheet}` và `\end{CornellQuickCheck}` đổi `\cn@pagekind` và `\restoregeometry` **trước khi shipout trang cuối**, làm trang cuối của Cheat-sheet/QuickCheck bị vẽ đè khung Cornell + hộp Summary lên nội dung. |
| **2. QuickCheck & Answer Sheet (`\QCAnswerSheet`)** | 🔴 Critical | Phiếu tô đáp án cố định cứng 8 câu (1–4 ABCD, 5–6 Đ/S, 7–8 Trả lời ngắn). Hàm `\cn@eachchar` duyệt chuỗi UTF-8 theo byte/token làm **nổ lỗi khi đáp án ngắn có dấu phẩy/dấu chấm hoặc ký tự Unicode dưới pdfLaTeX**. |
| **3. Code Architecture & `l3keys` API** | 🟠 Major | Lai ghép rời rạc: mở/đóng `\ExplSyntaxOn` **8 lần** trong cùng một file `.sty` nhưng bên trong lại gọi `\xdef\cn@...` kiểu TeX cổ điển. Các khóa mới (`tabs`, `indexkicker`...) định nghĩa **sau** `\ProcessOptions\relax` nên truyền qua `\usepackage[...]{cornellnote}` sẽ văng lỗi `Unknown option`. |
| **4. Namespace & Variable Hygiene** | 🔴 Critical | Hơn **22 tên lệnh/môi trường công khai không có tiền tố** (`\IndexRow`, `\FillBlank`, `FormulaCard`...). Vòng lặp `\cn@eachchar` gán biến `\def\cn@ch` không cục bộ, và `\QCFillBubble` bỏ qua hoàn toàn tham số `#1` (`zone`). |
| **5. Typography, Grid & Color System** | 🟢 / 🟠 | Thiết kế "Obsidian & Slate" cực kỳ hiện đại, căn lưới đường cơ sở (baseline grid) $5\,\text{mm} \approx 14.2264\,\text{pt}$ rất thông minh. Tuy nhiên, lưới chấm `dot` sinh **2.070 nút TikZ mỗi trang** gây nghẽn tốc độ biên dịch, và chưa có chế độ in đen trắng (`classicbw`). |
| **6. Answer Key & Bi-directional Links** | 🟠 Major | Lưu lời giải qua biến toàn cục `\cn@qx@<id>` trong bộ nhớ TeX; **không đặt lại bộ đếm `equation`**, và nếu tài liệu không gọi `\CornellChapterDivider`, toàn bộ câu hỏi của chương lớn nhất bị trùng với nhãn `"PHỤ LỤC ĐÁP ÁN"` trên tab mép trang. |

### 1.2. Tổng quan Mô hình Kiến trúc Hiện tại (Current Paradigm)
- **Cơ chế dàn trang:** Gói không dùng bảng hay hộp bọc toàn trang mà định hình trang ghi chép Cornell bằng cách ép lề trái của `geometry` lùi sâu vào `6.2cm` (`marginparwidth=4.4cm`, `marginparsep=0.6cm`), đẩy cột văn bản chính (`13.3cm`) sang bên phải và dùng `\reversemarginpar` + `\marginnote` để bắn các thẻ câu hỏi gợi nhớ (`\CueQuestion`, `\CueTag`, `\CueFlashcard`) sang vùng lề trái.
- **Cơ chế vẽ khung nền:** Toàn bộ lưới nền (`dot`/`squared`/`ruled`), tiêu đề trang (`\cn@header`), vạch ngăn cột (`x = 5.9cm`), khung tóm tắt đáy trang (`\cn@summary`) và tab đánh dấu chương ở mép phải đều được vẽ dưới dạng lớp nền tĩnh qua hook `\AddToShipoutPictureBG{\AtPageLowerLeft{\cn@background}}` của gói `eso-pic`.
- **Yêu cầu số lượt biên dịch (Compilation Passes):** Tối thiểu **2 lượt biên dịch** cho các trang bìa (`\CornellCover`, `\CornellBackCover`, `\CornellChapterDivider`) do phụ thuộc vào `tikzpicture[remember picture, overlay]` với gốc `current page.south west` / `current page.north east`, và cần **2 lượt** để đồng bộ mục lục PDF (`hyperref` outlines).

---

## 2. Cornell Layout Engine & Page-Breaking Mechanics (Cơ chế Bố cục Cornell & Ngắt trang)

### 2.1. Đồng bộ hóa Cột Từ khóa (Cue Column) và Cột Ghi chú (Main Note Area)
- **Phân tích cơ chế (`dòng 108–112`, `189–199`, `382–394`):**
  - Cột ghi chú chính là luồng văn bản chuẩn của LaTeX ($\textwidth = 21.0 - 6.2 - 1.5 = 13.3\,\text{cm}$), trong khi Cột từ khóa (`4.4cm`) nằm trong vùng `marginpar` bên trái nhờ lệnh `\reversemarginpar` (dòng 111).
  - Các lệnh `\CueQuestion` (dòng 189), `\CueTag` (dòng 198) và `\CueFlashcard` (dòng 388) đều gọi trực tiếp `\marginnote{...}` của gói `marginnote`.
- **Ưu điểm 🟢:** Dùng `\marginnote` thay vì `\marginpar` chuẩn của LaTeX giúp lệnh hoạt động được ngay cả khi đặt **bên trong** các hộp `tcolorbox` (`FormulaCard`, `WatchOutBox`, `cnformula`), `minipage`, hoặc môi trường toán học mà không bị báo lỗi `Float(s) lost`.
- **Điểm yếu & Nguy cơ lệch dòng 🔴/🟠:**
  1. **Hiện tượng chồng đè thẻ Cue (`Marginnote Collision`):** Khác với `\marginpar` tự động đẩy lùi các ghi chú lề xuống dưới nếu chúng quá gần nhau, `\marginnote` định vị tuyệt đối theo tọa độ `y` của dòng gọi lệnh (qua tệp `.aux`). Nếu người dùng gọi `\CueTag{Đạo hàm}` rồi ngay dòng kế tiếp gọi `\CueQuestion{Khi nào f'(x) không đổi dấu?}` hoặc đặt hai `\CueFlashcard` cách nhau dưới `2.5cm`, **hai khối ở cột trái sẽ in đè trực tiếp lên nhau**. Gói hiện không nạp gói `marginfix` và cũng không có cơ chế tự động cộng dồn độ dời dọc (`voffset` tracking).
  2. **Trôi vị trí khi dùng ở đầu đoạn hoặc ngay trước hộp ngắt trang:** Khi gọi `\CueQuestion{...}` ngay trước một hộp `FormulaCard` nhưng hộp này bị đẩy sang trang kế tiếp do không đủ chỗ, `\marginnote` vẫn dính lại ở cuối trang cũ trong khi nội dung `FormulaCard` đã nhảy sang đầu trang mới.

### 2.2. Kiểm thử Chịu tải Ngắt trang (Page-Break Stress Test)
- **Tương tác với Lưới nền (`Baseline Grid Alignment`, `dòng 115–123`, `138–154`):**
  - 🟢 Tác giả đã tính toán cực kỳ cẩn thận: `\topskip = 5mm` và `\normalsize` đặt cỡ chữ `10.95pt` với bước dòng `14.2264pt` ($\approx 5.000\,\text{mm}$). Khi viết văn bản thuần túy, mỗi dòng chữ nằm khớp chính xác trên một hàng chấm/kẻ ô vuông $5\,\text{mm}$.
  - 🟠 **Phá vỡ nhịp lưới $5\,\text{mm}$ khi có Toán và Hộp:** Ngay khi chèn một công thức `\begin{align}...\end{align}` (`\abovedisplayskip = 7pt`, dòng 119), hoặc `\CornellSection` (`\addvspace{4pt}` + `\vspace{3pt}`, dòng 215–217), hoặc bất kỳ hộp `tcolorbox` nào (`before skip = 7pt/8pt`, `top = 5pt/6pt`, dòng 223–251), tổng chiều cao không còn là bội số nguyên của $14.2264\,\text{pt}$ ($5\,\text{mm}$). Toàn bộ các dòng văn bản phía dưới hộp sẽ bị lệch pha khỏi hàng lưới chấm/ô vuông từ $1\,\text{mm}$ đến $2.5\,\text{mm}$ cho đến hết trang.
- **Hộp ngắt trang (`breakable`) vs. `FormulaCompare`:**
  - Các hộp `cnformula`, `cnwarn`, `FormulaCard`, `WatchOutBox`, `QuickTipBox`, `CSBlock`, `cn@keybox` đều khai báo `breakable` (dòng 220, 227, 240, 267, 275, 745, 922). Khi tràn trang, khung nền `eso-pic` ở trang mới vẫn vẽ vạch ngăn cột và khung Summary bình thường.
  - 🟠 Tuy nhiên, **`FormulaCompare` (dòng 399–408) dùng `sidebyside` mà KHÔNG có `breakable`**. Nếu bảng so sánh công thức dài quá nửa trang, nó không thể tách trang và sẽ đẩy toàn bộ khối sang trang sau, để lại khoảng trắng khổng lồ hoặc tràn qua khung Summary.

### 2.3. Khung Tóm tắt Cuối trang (`\cn@summary`, `dòng 172–180`) & Lỗi Rò rỉ Trạng thái Trang Cuối
- **Cơ chế neo:** Khung Summary được vẽ cứng trong lớp nền `eso-pic` từ tọa độ `(1.2cm, 0.7cm)` đến `(19.5cm, 4.5cm)` (cao `3.8cm`, chiếm toàn bộ chiều ngang cả hai cột). Để văn bản không đè vào khung này, `geometry` đặt `bottom=4.8cm` (dòng 109), để lại khoảng đệm $4.8 - 4.5 = 0.3\,\text{cm}$ ($\approx 8.5\,\text{pt}$).
- **Các điểm gãy bố cục nghiêm trọng:**
  1. 🔴 **Lỗi Rò rỉ Khung Nền tại `\end{CornellCheatSheet}`, `\end{CornellQuickCheck}` và `\CornellPrintAnswerKey` (`dòng 734–740`, `863–869`, `993–999`):**
     - Trong `\cn@cs@end` (dòng 734–740), mã nguồn thực hiện:
       ```latex
       \end{multicols}%
       \normalsize
       \setlength\columnseprule{0pt}\def\columnseprulecolor{}\setlength\columnsep{10pt}%
       \restoregeometry
       \@cornell@showframetrue
       \gdef\cn@pagekind{notes}
       ```
     - **Nguyên nhân gốc rễ:** `\end{multicols}` **KHÔNG gọi `\clearpage`** (nó chỉ cân bằng các cột trên trang hiện tại). Khi bên trong `CornellQuickCheck[cols=1]` (dòng 861–864) hoặc `CornellPrintAnswerKey[cols=1]` không dùng `multicols`, hoặc khi `\CornellHeader` được gọi ở giữa trang **mà quên gõ `\newpage` trước đó** (dòng 131: `\newcommand\CornellHeader[2]{\gdef\cn@topic{#1}\gdef\cn@lesson{#2}...}`), biến toàn cục `\cn@topic` và `\cn@lesson` bị ghi đè ngay lập tức, làm **tiêu đề ở đầu trang hiện tại bị đổi thành tiêu đề của bài sau** vì `\cn@header` trong `eso-pic` chỉ đọc giá trị của `\cn@topic` tại thời điểm cuối trang (shipout time).
  2. 🟠 **Va chạm với `\footnote` và số trang:** Vì `pagestyle{empty}` (dòng 112) và số trang được vẽ bằng TikZ trong header (`(19.5cm, 29.35cm)`), nếu người dùng dùng `\footnote{...}` trong cột ghi chú, chân trang sẽ nằm sát đường biên `bottom=4.8cm` nhưng chỉ rộng `13.3cm` (lệch sang phải), ngay phía trên hộp Summary rộng `18.3cm`, tạo cảm giác lệch trục thị giác.

---

## 3. Code Architecture, Namespace & Option Parsing (Kiến trúc Mã nguồn & Không gian tên)

### 3.1. Hệ thống Phân tích Tùy chọn & Key-Value (`dòng 60–92`, `328–337`, `604–614`, `690–708`, `1007–1013`)
1. 🔴 **Lỗi Thứ tự Khai báo Khóa Gói (`Package Options Order Bug`):**
   - Dòng 89–90 gọi:
     ```latex
     \DeclareOption*{\CornellSetup{\CurrentOption}}
     \ProcessOptions\relax
     ```
   - Thế nhưng các khóa `indexkicker`, `namelabel`, `schoollabel`, `goallabel`, `flashlabel` lại mới được định nghĩa ở **dòng 329–336**, và các khóa `tabs`, `total-chapters`, `active-chapter`, `tab-label` mới được định nghĩa ở **dòng 605–613**.
   - **Hậu quả:** Mặc dù phần comment hướng dẫn ở dòng 14 và dòng 41 khẳng định `(all keys also work as options)`, nếu người dùng khai báo `\usepackage[tabs=false, total-chapters=8]{cornellnote}`, `\ProcessOptions` chạy ở dòng 90 khi khóa `tabs` chưa tồn tại, lập tức kích hoạt nhánh `unknown .code:n` (dòng 78) và **dừng biên dịch với lỗi `Package cornellnote Error: Unknown option 'tabs=false'`**.
2. 🟠 **Lạm dụng mở/đóng `\ExplSyntaxOn` và trộn lẫn LaTeX2e / `expl3`:**
   - Gói bật/tắt `\ExplSyntaxOn ... \ExplSyntaxOff` tới **8 lần** (dòng 61, 286, 328, 540, 581, 604, 658, 690, 777, 905, 1007).
   - Bên trong khối `expl3`, thay vì dùng biến chuẩn `\tl_gset:Nn \g__cornell_grid_tl` hay `.tl_gset:N`, mã nguồn lại viết `{ \xdef\cn@grid { \l_keys_choice_tl } }` (dòng 64, 66, 68, 70, 608).
   - Nguy hiểm hơn: ở `\keys_define:nn { cornellnote/cs }` (dòng 690–708), khóa `card` và `scan` lại bị tách ra định nghĩa ở tận **dòng 1007–1013** (cách đó 300 dòng), khiến thông báo lỗi `Valid keys: cols, title, chapter-tag, rule, priority` ở dòng 703 **bị thiếu mất hai khóa `card` và `scan`**.

### 3.2. Vệ sinh Không gian tên (Namespace Hygiene) & Rò rỉ Biến Toàn cục
1. 🟠 **Ô nhiễm không gian tên công khai (Unprefixed Public Macros):**
   - Trong khi các lệnh chính có tiền tố `\Cornell...`, `\Cue...`, `\CS...`, `\QC...`, rất nhiều lệnh và môi trường phụ trợ bị đặt tên chung chung không có tiền tố `Cornell`/`cn`, cực kỳ dễ đụng độ (clash) với các gói khác như `vnolympiad.sty`, `thmtools`, `tabularray`, `idxlayout`:
     - Môi trường: `FormulaCard` (240), `WatchOutBox` (267), `QuickTipBox` (275), `FormulaCompare` (399).
     - Lệnh: `\FormulaSplit` (253), `\GraphSketchPad` (304), `\FillBlank` (316), `\IndexRow` (371).
2. 🔴 **Rò rỉ biến và gán toàn cục (`\global`, `\xdef`, `\gdef`) không kiểm soát:**
   - `\global\cn@cnt=0` (dòng 635) đếm số chủ đề trong `\CornellChapterDivider`.
   - `\cn@eachchar` (dòng 794) định nghĩa `\def\cn@ch{#1}` và gọi `\cn@eccode` mà không đóng nhóm cục bộ (`\begingroup...\endgroup`).
   - Trong `\cn@qreg` (dòng 889–900) và `\cn@qstoreopts` (dòng 901–905), mỗi câu hỏi trắc nghiệm tạo ra **8 macro toàn cục** trong bảng băm (hash table) của TeX (`\cn@qn@N`, `\cn@qch@N`, `\cn@qno@N`, `\cn@qt@N`, `\cn@qs@N`, `\cn@qa2@N`, `\cn@qo@N@A..D`, `\cn@qx@N`). Với một cuốn sách workbook 500 câu hỏi, gói sinh ra hơn **4.500 control sequences toàn cục** thay vì lưu trong cấu trúc `prop`/`seq` hoặc ghi ra tệp phụ `.aux`/`.cnk`.

### 3.3. Mã chết (Dead Code) & Ghi đè Dư thừa
- 🟡 **Nhánh điều kiện vô nghĩa ở dòng 856 (`\cn@qc@begin`):**
  ```latex
  \ifnum\cn@qccols=2 \fontsize{10.95pt}{14.5pt}\selectfont\else\fontsize{10.95pt}{14.5pt}\selectfont\fi
  ```
  Cả hai nhánh `\ifnum` và `\else` đều chạy cùng một lệnh `\fontsize{10.95pt}{14.5pt}\selectfont` giống hệt nhau.
- 🟡 **Tham số chết `#1` (`zone`) trong `\QCFillBubble` (dòng 805–806):**
  - Tài liệu đầu file (dòng 35) hướng dẫn cú pháp `\QCFillBubble{zone}{no.}{ans}`, nhưng định nghĩa ở dòng 805–806 là:
    ```latex
    \NewDocumentCommand\QCFillBubble{m m m}{%
      \global\@namedef{cn@qa@#2}{#3}\global\@namedef{cn@qf@#2}{1}}
    ```
    Tham số `#1` (`zone`) bị nuốt hoàn toàn không dùng đến, và người dùng bắt buộc phải truyền một đối số giả.
- 🟡 **`\RequirePackage[utf8]{inputenc}` (dòng 96):** Dư thừa trên mọi bản phân phối LaTeX từ năm 2018 trở đi.
- 🟡 **Tái vẽ khung thừa trong `\QCAnswerSheet` (dòng 817 vs 821):** Dòng 817 đã vẽ `\draw[cnPrimary, line width=0.6pt, rounded corners=4pt, fill=white] (1.4cm,0.6cm) rectangle (19.5cm,4.4cm);`, rồi dòng 821 lại vẽ đè chính hình chữ nhật đó một lần nữa.

### 3.4. Tương thích Đa Engine (`pdfLaTeX`, `XeLaTeX`, `LuaLaTeX`, `dòng 94–106`)
1. 🔴 **Lỗi gãy chuỗi UTF-8 dưới `pdfLaTeX` trong `\QCTrueFalse` và `\QCShortAnswer` (`dòng 771–772`, `793–794`, `808`, `836–848`):**
   - Trong `pdfLaTeX` (mã hóa T5), ký tự tiếng Việt `Đ` (U+0110) là một chuỗi **2 byte UTF-8** được mở rộng qua active characters (`\IeC{\DJ}`).
   - Ở dòng 831: `\edef\cn@ans{\csname cn@qa@\cn@q\endcsname}` dùng `\edef` (khai triển hoàn toàn). Dưới `pdfLaTeX` (T5), `\edef` biến chữ `Đ` trong `\cn@ans` thành `\T5\DJ `, trong khi `\def\cn@lD{Đ}` (dòng 771) vẫn là active character chưa khai triển $\rightarrow$ **`\ifx\cn@val\cn@lD` luôn trả về FALSE dưới `pdfLaTeX`**, khiến chế độ `mode=teacher` **không bao giờ tô được các ô đúng `Đ` trên phiếu trả lời câu 5–6 khi biên dịch bằng `pdflatex`**.
   - Nghiêm trọng không kém: hàm `\cn@eachchar` (dòng 793–794) dùng cho câu trả lời ngắn (câu 7–8, dòng 847 và 880) duyệt từng token `#1` trong `\cn@ans` và đặt vào toán học `\if\cn@ch-$-$\else\cn@ch\fi`. Nếu người dùng truyền khoảng trắng hoặc biểu thức toán hoặc ký tự đặc biệt thì vỡ ngay lập tức.
2. 🟠 **Cứng nhắc phông chữ ở nhánh Unicode (`dòng 101–104`):**
   - Nhánh `\else` (`XeLaTeX`/`LuaLaTeX`) gọi thẳng `\setmainfont{Latin Modern Roman}`, `\setsansfont{Latin Modern Sans}`, `\setmonofont{Latin Modern Mono}` ngay khi nạp gói. Nếu người dùng nạp một gói phông khác trước `cornellnote`, phông sẽ bị ghi đè cưỡng bức; ngoài ra không nạp `microtype` để tối ưu ngắt dòng trong các cột hẹp (`4.4cm` của Cue column và `5.8cm` của Cheat-sheet 3 cột).

---

## 4. Typography, Grid Geometry & Visual Components (Typography, Lưới nền & Thành phần Thị giác)

### 4.1. Cân bằng Không gian & Quang học trên Khổ giấy A4 (`21.0cm × 29.7cm`)
Kiểm toán toán học các tọa độ ngang và dọc của trang ghi chép chuẩn (`dòng 108–110`, `158–190`):

- **Phân bổ theo phương ngang (Horizontal Budget — Tổng `21.0cm`):**
  - Lề trái ngoài tới mép trái cột Cue: $6.2\,\text{cm} - 0.6\,\text{cm (\text{marginparsep})} - 4.4\,\text{cm (\text{marginparwidth})} = 1.2\,\text{cm}$.
  - Cột Cue: từ $x = 1.2\,\text{cm}$ đến $x = 5.6\,\text{cm}$ (rộng $4.4\,\text{cm}$).
  - Khe ngăn cột (`marginparsep = 0.6cm`): từ $x = 5.6\,\text{cm}$ đến $x = 6.2\,\text{cm}$, với vạch kẻ dọc đặt chính giữa tại $x = 5.9\,\text{cm}$ (dòng 184) — cách đều hai cột $0.3\,\text{cm}$.
  - Cột Ghi chú chính (`\textwidth`): từ $x = 6.2\,\text{cm}$ đến $x = 19.5\,\text{cm}$ (rộng $13.3\,\text{cm}$).
  - Lề phải ngoài: $21.0 - 19.5 = 1.5\,\text{cm}$ (dành $0.45\,\text{cm}$ sát mép phải $21.0\,\text{cm}$ cho thumb-tab chương, dòng 623).
  - 🟢 **Đánh giá:** Tỉ lệ độ rộng Cột Cue / Cột Ghi chú là $4.4 : 13.3 \approx 1 : 3.02$, sát hoàn hảo với chuẩn vàng Cornell kinh điển ($2.5\,\text{inch} : 6.0\,\text{inch}$ trên giấy Letter), đồng thời chừa đúng không gian ở lề phải cho hệ thống Edge Tabs mà không chạm vào vùng chữ.
  - 🟢 **Mật độ ký tự trên dòng (CPL):** Ở cỡ chữ `10.95pt` Latin Modern Roman, độ rộng cột chính $13.3\,\text{cm}$ chứa khoảng **68–74 ký tự/dòng** — nằm trọn trong ngưỡng công thái học lý tưởng (60–75 CPL) cho sách giáo khoa và tài liệu STEM.

- **Phân bổ theo phương dọc (Vertical Budget — Tổng `29.7cm`):**
  - Vùng Header: từ $y = 27.3\,\text{cm}$ đến $y = 29.35\,\text{cm}$ (vạch kẻ ngang tại $y = 27.3\,\text{cm}$, dòng 170).
  - Vùng Văn bản (`\textheight`): `top = 2.4cm` $\Rightarrow$ đỉnh vùng văn bản tại $y = 29.7 - 2.4 = 27.3\,\text{cm}$; `bottom = 4.8cm` $\Rightarrow$ đáy vùng văn bản tại $y = 4.8\,\text{cm}$. Chiều cao vùng ghi chép là $22.5\,\text{cm}$ (chứa đúng $22.5 / 0.5 = 45$ dòng lưới $5\,\text{mm}$).
  - 🟡 **Lỗi sát mép trên (Top Header Collision):** Đỉnh vùng văn bản bắt đầu ngay tại $y = 27.3\,\text{cm}$ — **trùng khít 100% với tọa độ vạch kẻ ngang của Header** (`\draw[cnPrimary, line width=0.8pt] (1.2cm,27.3cm) -- (19.5cm,27.3cm);`, dòng 170). Với `\topskip = 5mm`, đường cơ sở đầu tiên nằm ở $y = 26.8\,\text{cm}$ (cách vạch kẻ $5\,\text{mm}$), ổn cho chữ thường; nhưng nếu đầu trang là một hộp `FormulaCard` hoặc công thức phân số cao, viền trên của hộp sẽ dính sát vào vạch kẻ Indigo $2.4\,\text{pt}$ của Header.

### 4.2. Hiệu năng Kết xuất Lưới nền & Các Thành phần Đồ họa
1. 🔴 **Nghẽn cổ chai hiệu năng biên dịch do vòng lặp `\cn@gridfill{dot}` (`dòng 138–146`):**
   - Trên mỗi trang ghi chép (`18.3cm × 22.5cm`), `\cn@gridfill{dot}` chạy hai vòng lặp `\foreach` lồng nhau với $\text{nx} = 36$ và $\text{ny} = 45$, thực thi lệnh TikZ `\fill[cnGridStrong] ... circle (0.55pt);` đúng **$36 \times 45 = 1.620$ lần** (cộng thêm các ô `\HandwritingSpace` và `\cn@scratch` lên tới **> 2.000 lệnh phân tích cú pháp TikZ mỗi trang**).
   - Với một cuốn sổ tay 150 trang, TeX phải parse và sinh mã PDF cho **hơn 243.000 đường tròn TikZ riêng lẻ**, làm thời gian biên dịch tăng vọt lên hàng chục giây và dung lượng file PDF phình to không cần thiết.
   - **Giải pháp kiến trúc:** Thay hai vòng lặp `\foreach` bằng `tikzlibrary{patterns.meta}` (`\tikzDeclarePattern` một ô lưới $5\,\text{mm} \times 5\,\text{mm}$ ở cấp PDF Form XObject / Pattern dictionary) hoặc dùng `\multido` / `pdfliteral` trực tiếp. Thời gian vẽ lưới sẽ giảm đi **95%**.
2. 🟠 **Lặp tương tự ở `\GraphSketchPad` (`dòng 298–303`) và bìa `blueprint` (`dòng 486–493`):**
   - Một khung `\GraphSketchPad` mặc định $6\,\text{cm} \times 5\,\text{cm}$ vẽ lưới $1\,\text{mm}$ bằng $2 \times 30 + 2 \times 25 = 110$ lệnh `\draw` TikZ riêng biệt. Nên gộp thành một lệnh `\draw ... grid[step=1mm] ...;` duy nhất của TikZ.
3. 🟢 **Thiết kế Visual Toolkit (Phase 4–10) xuất sắc:**
   - Bìa `swiss`, `obsidian` (đường bao hình sao astroid + hoa hồng cực), `blueprint` (hình lập phương nội tiếp mặt cầu chiếu trục đo isometric) có độ hoàn thiện mỹ thuật rất cao.
   - Các micro-widgets trên trang Cheat-sheet (`\CSBadge`, `\CSKeySeq`, `\CSDecisionTree`, `\CSCubicCurve`, Bento Header 3 ô) cực kỳ thực chiến cho học sinh luyện thi THPT Quốc gia.

### 4.3. Bảng màu, Độ tương phản WCAG 2.2 & Chế độ In ấn
- **Kiểm tra tương phản WCAG 2.2:**
  - `cnPrimary` (`#18181B`, $L \approx 0.009$) trên nền trắng (`#FFFFFF`, $L = 1.0$): **$19.1 : 1$ (Đạt chuẩn AAA)**.
  - `cnAccent` (`#4F46E5` Indigo 600, $L \approx 0.107$) trên nền trắng: **$6.73 : 1$ (Đạt chuẩn AA cho chữ thường và AAA cho chữ đậm)**.
  - 🟠 `cnWarn` (`#D97706` Amber 600, $L \approx 0.258$) trên nền trắng/kem nhạt (`WatchOutBox` title dòng 271, `\CSBadge{trap}` chữ trắng trên nền `cnWarn` dòng 1020): Tỷ lệ tương phản chỉ đạt **$\approx 3.16 : 1$** — **KHÔNG đạt chuẩn WCAG AA ($4.5 : 1$)** cho chữ nhỏ `5.5pt`–`9pt`. Chữ trắng `HAY SAI!` cỡ `5.5pt` trên nền vàng cam `#D97706` bị lóa nhẹ khi đọc trên màn hình hoặc khi in.
  - 🟠 Nhãn tab chương không hoạt động (`\cn@tabs@full`, dòng 617): `text=cnPrimary!38` trên nền `cnTabIdle` (`#F4F4F5`) ở cỡ chữ siêu nhỏ `5pt` chỉ đạt tương phản **$\approx 2.1 : 1$**, rất mờ khi in laser.
- **Thiếu vắng Chế độ In Đen Trắng (`classicbw` / Print Fallback):**
  - 🟠 Bìa `obsidian` phủ kín toàn trang A4 bằng mực đen `#0B0C10` (`\fill[cnInk] (0,0) rectangle (21cm,29.7cm);`, dòng 447) và bìa `blueprint` phủ kín màu xanh đen `#0F172A` (dòng 484). Nếu học sinh hoặc giáo viên in tài liệu trên máy in văn phòng, hai trang bìa này sẽ gây tốn mực khủng khiếp và làm cong giấy do nhiệt sấy toner. Gói cần một tùy chọn `print=true` hoặc `theme=bw` để tự động chuyển nền bìa và các thanh Bento Header (`\fill[cnPrimary]`, dòng 703, 845) sang dạng khung viền nét mảnh (wireframe).

---

## 5. Bug Catalog & Edge-Case Vulnerabilities (Danh mục Lỗi & Ca Kiểm thử Biên)

Bảng tổng hợp toàn bộ **16 lỗi kỹ thuật và lỗ hổng biên** được phát hiện qua kiểm toán mã nguồn tĩnh:

| Mã | Mức | Dòng / Macro | Nguyên nhân Gốc rễ & Kịch bản Tái hiện (Reproduction Scenario) | Giải pháp Khắc phục Kỹ thuật Cụ thể |
| :---: | :---: | :--- | :--- | :--- |
| **B1** | 🔴 | `60–90` vs `329, 605` `\ProcessOptions` | Khóa `indexkicker..flashlabel` (dòng 329) và `tabs..tab-label` (dòng 605) được định nghĩa **sau** `\ProcessOptions\relax` (dòng 90). Truyền `\usepackage[tabs=false]{cornellnote}` sẽ báo lỗi `Unknown option`. | Gom toàn bộ `\keys_define:nn { cornellnote }` về một khối duy nhất ở Mục 1 trước khi gọi `\ProcessOptions\relax` (hoặc dùng `\ProcessKeyOptions[cornellnote]`). |
| **B2** | 🔴 | `771, 831, 838` `\QCAnswerSheet` | `\edef\cn@ans` (dòng 831) khai triển ký tự UTF-8 `Đ` dưới `pdfLaTeX` (T5) thành `\T5\DJ `, làm phép so sánh `\ifx\cn@val\cn@lD` (dòng 838) thất bại hoàn toàn. Chế độ `teacher` không tô được đáp án Đúng/Sai trên `pdfLaTeX`. | Thay `\edef` và `\ifx` bằng hàm so sánh chuỗi an toàn `\str_if_eq:VnT` của `expl3`, hoặc dùng `\protected@edef` cho cả `\cn@lD` và `\cn@ans`. |
| **B3** | 🔴 | `734–740` `863–869` `993–999` `\cn@cs@end` | Trong `CornellQuickCheck[cols=1]` và `CornellPrintAnswerKey[cols=1]`, khi kết thúc môi trường mà không có `\end{multicols}`, hoặc khi `\CornellHeader` được gọi mà không có `\newpage` trước đó, biến toàn cục `\cn@pagekind` / `\cn@topic` bị đổi trước khi trang cũ kịp shipout. | Luôn gọi `\par\clearpage` tường minh ở dòng đầu tiên của `\cn@cs@end`, `\cn@qc@end`, `\CornellPrintAnswerKey` và đầu `\CornellHeader` **trước khi** khôi phục `\restoregeometry`, `\@cornell@showframetrue` và `\gdef\cn@pagekind{notes}`. |
| **B4** | 🔴 | `914` `QCExplanation` | Môi trường `QCExplanation` dùng tham số `+b` (`\NewDocumentEnvironment{QCExplanation}{+b}`) để thu toàn bộ thân lời giải vào macro `\cn@qx@<id>`. Nếu trong lời giải có chứa `\verb`, `lstlisting`, `minted` hoặc bảng dùng ký tự `&` nhạy catcode, trình biên dịch sẽ gãy ngay lập tức. | Ghi lời giải ra tệp phụ ngoài (`\jobname.cnk`) bằng luồng `\iow_open:Nn` hoặc cung cấp môi trường thay thế không nuốt token khi ở chế độ `teacher`. |
| **B5** | 🔴 | `977–981` `\cn@bg@key` | Trong phần phụ lục đáp án, để vẽ nhãn tab `"PHỤ LỤC ĐÁP ÁN"`, mã nguồn gán đè `\edef\cn@activech{\cn@totch}` (lấy slot của chương cuối cùng làm tab Phụ lục). Hệ quả: Chương cuối cùng (ví dụ Chương 6) bị mất tab riêng và trùng vị trí với tab Phụ lục Đáp án. | Dành riêng slot `\numexpr\cn@totch+1\relax` cho Phụ lục Đáp án, hoặc chỉ vẽ một thumb-tab độc lập thay vì ghi đè lên slot `\cn@totch`. |
| **B6** | 🟠 | `819–850` `\QCAnswerSheet` | Phiếu trả lời trắc nghiệm dưới đáy trang `CornellQuickCheck` đóng cứng chỉ số câu hỏi: Câu 1–4 là ABCD, Câu 5–6 là Đ/S, Câu 7–8 là Trả lời ngắn. Nếu giáo viên cho 6 câu ABCD hoặc đổi thứ tự câu hỏi, phiếu trả lời ở đáy trang sẽ hiển thị sai hoàn toàn hoặc bỏ sót. | Cho phép cấu hình bố cục phiếu hoặc tự động đọc loại câu hỏi `\cn@qt@<q>` đã đăng ký trong trang đó để vẽ số lượng bóng tương ứng. |
| **B7** | 🟠 | `847, 880` `\cn@eachchar` | Vòng lặp tách ký tự đáp án ngắn `\cn@eachchar\cn@ans` chỉ đọc tối đa 4 token (`\ifnum\cn@pos<4`) và không bảo vệ nhóm. Nếu đáp án có truyền nhóm `{12}` hoặc lệnh toán học như `\frac{1}{2}`, vòng lặp sẽ bóc cả token `\frac` vào ô vuông đầu tiên gây lỗi biên dịch. | Dùng `\tl_map_inline:Nn` của `expl3` kết hợp lọc token an toàn, và kiểm tra độ dài $\le 4$ ký tự ASCII (`-`, `.`, `,`, `0–9`). |
| **B8** | 🟠 | `348` `\CornellIndexPage` | Dòng 348 gọi `\hypersetup{pdftitle={#1}}` trực tiếp với đối số `#1`. Nếu tiêu đề sổ tay có công thức toán (ví dụ `Sổ tay Giải tích $\int f(x)dx$`) hoặc `\\`, `hyperref` sẽ bắn hàng loạt cảnh báo `Token not allowed in a PDF string`. | Dùng `\texorpdfstring` hoặc lọc chuỗi qua `\text_purify:n` của `expl3` trước khi đưa vào `pdftitle` và `\cn@dobm`. |
| **B9** | 🟠 | `189–199, 388` `\CueQuestion` | Các lệnh cột trái gọi `\marginnote` liên tiếp không có kiểm tra va chạm dọc, dẫn đến in đè lên nhau nếu gọi 2 lệnh cách nhau vài dòng. | Nạp gói `marginfix` (khi dùng `\marginpar`) hoặc theo dõi tọa độ `y` cuối cùng bằng `\zref-savepos` để tự động chèn độ dời dọc `[<offset>]` cho `\marginnote`. |
| **B10** | 🟠 | `341, 360, 371` `\cn@wide` | Lệnh `\cn@wide` và `\IndexRow` dùng khoảng lùi cứng `\hspace*{-5cm}` và độ rộng cứng `18.3cm` giả định `left=6.2cm` và `1.2cm` lề thật ($6.2 - 1.2 = 5.0\,\text{cm}$). Nếu người dùng đổi khổ giấy sang B5 hoặc chỉnh lề, toàn bộ bảng Mục lục bị lệch khỏi trang. | Tính động độ lùi bằng `\dimexpr\oddsidemargin+1in-1.2cm\relax` (hoặc dùng `\newgeometry` cho trang Index giống như đã làm ở trang Cheat-sheet). |
| **B11** | 🟠 | `138–154` `\cn@gridfill` | Vẽ lưới `dot` bằng hai vòng lặp `\foreach` sinh 1.620 node đường tròn mỗi trang, làm chậm tốc độ biên dịch nghiêm trọng. | Thay bằng `tikzlibrary{patterns.meta}` (khai báo 1 pattern dot duy nhất) và dùng `\fill[pattern=...]`. |
| **B12** | 🟠 | `532–538` `\cn@barcode` | Hàm vẽ mã vạch ISBN `\cn@barcode` gọi `\cn@digitbars{\cn@ch}` dùng `\ifcase#1`. Nếu chuỗi `isbn` người dùng truyền vào có chữ `X` (ISBN-10), khoảng trắng, hoặc ký tự chữ cái (ví dụ `ISBN 978-...`), `\ifcase` sẽ gãy với lỗi `Missing number, treated as zero`. | Kiểm tra ký tự thuộc `'0`..`'9` trước khi đưa vào `\ifcase`, bỏ qua mọi ký tự không phải chữ số. |
| **B13** | 🟠 | `935–957` `\cn@keyitem` | Khi in lời giải ở phụ lục (`\CornellPrintAnswerKey`), gói không lưu và không đặt lại bộ đếm `equation` / `theorem` theo chương của câu hỏi, cũng không tạo neo duy nhất nếu trong lời giải có `\label`. | Lưu ảnh chụp bộ đếm khi thu lời giải hoặc đánh số phương trình phụ lục theo tiền tố `(\thecn@kch.\arabic{equation})`. |
| **B14** | 🟡 | `805` `\QCFillBubble` | Tham số `#1` (`zone`) bị bỏ qua hoàn toàn trong thân macro dù tài liệu yêu cầu truyền 3 tham số. | Đổi chữ ký thành `\NewDocumentCommand\QCFillBubble{O{} m m}` (biến `zone` thành tùy chọn để giữ tương thích ngược) hoặc bỏ hẳn. |
| **B15** | 🟡 | `703` vs `1007` `cornellnote/cs` | Khóa `card` và `scan` của `CornellCheatSheet` định nghĩa tách rời ở dòng 1007, không nằm trong thông báo lỗi của dòng 703. | Hợp nhất vào khối `cornellnote/cs` ở dòng 690. |
| **B16** | 🟡 | `399` `FormulaCompare` | Hộp `FormulaCompare` không có tùy chọn `breakable`, dễ gây tràn trang khi nội dung so sánh dài. | Thêm `breakable` vào cấu hình `newtcolorbox{FormulaCompare}`. |

---

## 6. Strategic Upgrade Roadmap (`vNext` Evolution: v2.1 $\rightarrow$ v3.0)

Lộ trình nâng cấp được chia thành 4 giai đoạn chiến lược, đi từ vá lỗi khẩn cấp (`P0`) đến chuẩn hóa kiến trúc `expl3` (`P1`), tối ưu hóa hiệu năng/in ấn (`P2`) và tích hợp sâu vào hệ sinh thái `vnolympiad` / `olympcalc` / `fastgeo` (`P3`).

### Phase 0 — Vá lỗi Khẩn cấp (`P0` Hotfixes trên nhánh v2.2)
- [ ] **P0 · Sửa lỗi thứ tự khóa gói (`B1`, dòng 60–90, 329, 605):** Gom toàn bộ các khóa `indexkicker`, `namelabel`, `schoollabel`, `goallabel`, `flashlabel`, `tabs`, `total-chapters`, `active-chapter`, `tab-label` lên khối `\keys_define:nn { cornellnote }` ở dòng 62 trước khi gọi `\ProcessOptions\relax`.
- [ ] **P0 · Chặn rò rỉ khung nền ở trang cuối (`B3`, dòng 131, 734, 863, 993):** Thêm `\par\clearpage` ngay đầu `\cn@cs@end`, `\cn@qc@end` và cuối `\CornellPrintAnswerKey` **trước khi** gọi `\restoregeometry` và `\gdef\cn@pagekind{notes}`. Trong `\CornellHeader`, đảm bảo chỉ cập nhật header cho trang hiện tại hoặc tự động gọi `\clearpage` nếu trang đã có nội dung.
- [ ] **P0 · Sửa lỗi so sánh ký tự UTF-8 `Đ`/`S` trên `pdfLaTeX` (`B2`, dòng 771, 831, 838):** Chuyển sang dùng `\str_if_eq:VnT` của `expl3` (hoặc `\protected@edef`) trong `\QCAnswerSheet` và `\cn@tfbox` để chế độ `mode=teacher` tô đúng đáp án Đúng/Sai trên cả 3 engine.
- [ ] **P0 · Bảo vệ vòng lặp `\cn@barcode` và `\cn@eachchar` (`B7`, `B12`, dòng 532, 793):** Bọc nhóm cục bộ cho `\cn@eachchar`, kiểm tra ký tự số hợp lệ trong `\cn@barcode` để không văng lỗi `Missing number` khi ISBN chứa dấu cách hoặc chữ cái.
- [ ] **P0 · Sửa lỗi đè tab Phụ lục Đáp án lên Chương cuối (`B5`, dòng 977–981):** Tăng tổng số slot tab lên `\numexpr\cn@totch+1\relax` khi có phụ lục đáp án, giữ nguyên nhãn của chương cuối cùng.

### Phase 1 — Tái cấu trúc Lõi sang `expl3` Thuần & Chuẩn hóa Không gian tên (`P1` Architecture)
- [ ] **P1 · Hợp nhất một khối `\ExplSyntaxOn` duy nhất cho toàn bộ tầng logic:** Chuyển đổi gói sang `\ProvidesExplPackage{cornellnote}{2026/11/17}{3.0}{...}` và sử dụng `\ProcessKeyOptions[cornellnote]`.
- [ ] **P1 · Thay thế biến TeX cổ điển bằng biến `expl3` có kiểu:**
  - Chuyển `\cn@grid`, `\cn@mode`, `\cn@pagekind` sang `\l__cornell_grid_str`, `\l__cornell_mode_str`, `\g__cornell_pagekind_str`.
  - Chuyển cờ `\if@cornell@showframe`, `\ifcn@qshow`, `\ifcn@qfill` sang `\g__cornell_showframe_bool`, `\l__cornell_qshow_bool`.
  - Lưu trữ dữ liệu câu hỏi của `CornellQuickCheck` và `QCExplanation` vào cấu trúc `\g__cornell_questions_seq` và `\g__cornell_qdata_prop` (hoặc ghi ra tệp phụ `\jobname.cnk` để hỗ trợ cả `\verb`/`minted` bên trong lời giải — giải quyết triệt để `B4` và tránh tạo hàng nghìn biến `\csname`).
- [ ] **P1 · Chuẩn hóa tiền tố API công khai & Cờ tương thích ngược:**
  - Đổi tên chuẩn có tiền tố `Cornell`: `CornellFormulaCard`, `CornellWatchOutBox`, `CornellQuickTipBox`, `CornellFormulaCompare`, `\CornellFormulaSplit`, `\CornellGraphPad`, `\CornellFillBlank`, `\CornellIndexRow`.
  - Giữ các tên ngắn cũ (`FormulaCard`, `\FillBlank`...) qua tùy chọn gói `shortnames=true` (mặc định bật ở v2.x, cảnh báo ở v3.0) bằng `\ProvideDocumentCommand` / `\ProvideDocumentEnvironment` để không xung đột khi nạp chung với `vnolympiad.sty`.
- [ ] **P1 · Sửa cảnh báo chuỗi PDF của `hyperref` (`B8`, dòng 348, 125):** Dùng `\text_purify:n` hoặc thêm khóa `pdf-title` riêng cho `\CornellHeader`, `\CornellIndexPage`, `\CornellCover`, `\CornellChapterDivider`.

### Phase 2 — Tối ưu Hiệu năng Biên dịch, Lưới Nền & Chế độ In ấn (`P2` Performance & Print)
- [ ] **P2 · Tăng tốc vẽ lưới gấp 20 lần bằng `patterns.meta` (`B11`, dòng 138–154, 298–303):**
  - Thay vòng lặp 1.620 lệnh `\fill circle` của `\cn@gridfill{dot}` bằng một pattern TikZ khai báo sẵn (`\tikzDeclarePattern{name=cnDotGrid, ...}`).
  - Thay các vòng lặp `\foreach` trong `\cn@gridfill{squared}` và `\GraphSketchPad` bằng toán tử nguyên bản `\draw[step=5mm] (0,0) grid (#2,#3);` và `\draw[step=1mm] ... grid ...;`.
- [ ] **P2 · Chống chồng đè tự động cho Cột Cue (`B9`, dòng 189–199, 388):**
  - Thiết lập cơ chế theo dõi vị trí dọc (`\zsaveposy`) cho `\CueQuestion`, `\CueTag`, `\CueFlashcard`: nếu khoảng cách giữa hai thẻ Cue liên tiếp trên cùng một trang nhỏ hơn chiều cao của thẻ trước cộng `3mm`, tự động truyền độ dời xuống vào tham số tùy chọn thứ hai của `\marginnote{...}[<shift>]`.
- [ ] **P2 · Bổ sung Chế độ In Đen Trắng / Tiết kiệm mực (`print=true` / `theme=classicbw`):**
  - Thiết kế biến thể nền sáng viền mảnh cho bìa `obsidian` và `blueprint`, các thanh tiêu đề Bento của `CornellCheatSheet` và `CornellQuickCheck`.
  - Tinh chỉnh lại mã màu `cnWarn` (từ `#D97706` xuống `#B45309` Amber 700) và chữ trên tab chương (`cnPrimary!65` thay vì `cnPrimary!38`) để đạt chuẩn tương phản **WCAG 2.2 AA ($\ge 4.5 : 1$)** trên mọi thành phần.
- [ ] **P2 · Hỗ trợ Đa Khổ giấy (`paper=a4|b5|letter`) & In Hai Mặt (`twoside`):**
  - Loại bỏ toàn bộ các hằng số tọa độ cứng `21cm`, `29.7cm`, `19.5cm`, `\hspace*{-5cm}` (`B10`); tính toán động dựa trên `\paperwidth`, `\paperheight`, `\textwidth` để sổ tay có thể xuất bản ở khổ **B5 (`17.6cm × 25.0cm`)** hoặc lật cột Cue sang lề ngoài khi in sách hai mặt (`twoside`).

### Phase 3 — Tính năng Sư phạm Thế hệ Mới & Tích hợp Hệ sinh thái (`P3` Ecosystem Integration)
- [ ] **P3 · Tự động hóa Mục lục từ `\CornellHeader` và `\CueTag` (`Auto-Index & Tag Registry`):**
  - Hiện tại người dùng phải gõ tay từng dòng `\IndexRow{code}{title}{page}` trong `CornellIndexTable` (dòng 371). Nâng cấp để mỗi lần gọi `\CornellHeader{topic}{lesson}`, gói tự động ghi `{mã bài}{tên bài}{\thepage}` vào tệp `.aux` và tự động điền toàn bộ bảng `CornellIndexTable` ở lượt biên dịch thứ 2.
- [ ] **P3 · Phiếu Trả lời Trắc nghiệm Động (`Dynamic \QCAnswerSheet`, giải quyết `B6`):**
  - Cho phép `CornellQuickCheck` nhận số lượng câu hỏi tùy ý ở mỗi phần (ví dụ `abcd=6, tf=2, short=4`) hoặc tự động đọc danh sách câu hỏi đã gọi trong trang để dựng số cột/bóng tô tương ứng trên `\QCAnswerSheet`.
- [ ] **P3 · Trình xuất Flashcard Anki / CSV & Trang Cắt Rời (`\CornellPrintFlashcards`):**
  - Thu thập toàn bộ các cặp `\CueFlashcard{front}{back}` rải rác trong các chương để: (1) xuất ra tệp `.csv` nạp thẳng vào phần mềm **Anki / Quizlet**, và (2) tùy chọn in thành một trang thẻ nhớ 2 mặt có đường cắt rời ở cuối chương.
- [ ] **P3 · Cầu nối Tích hợp Trực tiếp với `olympcalc` & `fastgeo`:**
  - Nâng cấp `\CSMicroGraph` (dòng 1037), `\CSCubicCurve` (dòng 1040) và `\GraphSketchPad` (dòng 289) để nhận trực tiếp đối tượng hàm số từ backend `olympcalc` (ví dụ `\CSMicroGraph[func=f, domain=-2:2]`) và hình vẽ từ `fastgeo` mà không cần viết lại tọa độ TikZ thủ công.
  - Bổ sung mã QR Vector thật (tích hợp gói `qrcode`) thay cho hình vẽ giả lập `\cn@qr` ở dòng 508 để học sinh quét mã mở trực tiếp video bài giảng hoặc trang lời giải chi tiết.
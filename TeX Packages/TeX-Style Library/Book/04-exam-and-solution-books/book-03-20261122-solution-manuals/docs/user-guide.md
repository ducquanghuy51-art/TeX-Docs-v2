<div align="center">

# `vnsolmanual`

### Gói LaTeX dựng **sách lời giải** đề thi Toán THPT

`v1.2` · LPPL 1.3c · pdflatex (chính) · lualatex / xelatex (phụ)

</div>

> **Phạm vi của tài liệu này.** Mọi nội dung dưới đây được trích từ mã nguồn [`vnsolmanual.sty`](../vnsolmanual.sty)
> (2353 dòng) và kiểm chứng bằng cách biên dịch. Gói **không** định nghĩa lại `\chapter`, `\section`, `\subsection`;
> **không** có môi trường `Definition`/`Theorem`/`Lemma`/`Remark`; **không** dùng `expl3`, `enumitem`, `booktabs`,
> `tabularx`. Các mục tương ứng trong đề cương được ghi rõ là "gói không có" kèm thành phần thay thế thực sự có trong gói,
> không suy diễn thêm.

---

## Mục lục

1. [Tổng quan và cài đặt](#1-tổng-quan-và-cài-đặt)
2. [Cấu trúc phân cấp tài liệu](#2-cấu-trúc-phân-cấp-tài-liệu)
3. [Môi trường và hộp văn bản](#3-môi-trường-và-hộp-văn-bản)
4. [Công cụ toán học và hình học](#4-công-cụ-toán-học-và-hình-học)
5. [Bảng biểu, danh sách và dàn trang](#5-bảng-biểu-danh-sách-và-dàn-trang)
6. [Mẫu tài liệu tổng hợp](#6-mẫu-tài-liệu-tổng-hợp)
7. [Phụ lục: tùy chọn, màu, nhãn chữ, thông báo](#7-phụ-lục)

---

## 1. Tổng quan và cài đặt

### 1.1. Triết lý thiết kế

`vnsolmanual` là một **hệ thống thiết kế hoàn chỉnh cho sách lời giải** (cấu trúc đề 2025: 12 trắc nghiệm nhiều lựa chọn,
4 câu Đúng/Sai, 6 câu trả lời ngắn), chứ không phải một gói nhỏ bổ trợ. Ba nguyên tắc xuyên suốt trong mã nguồn:

| Nguyên tắc | Cách thể hiện trong gói |
|---|---|
| **Màu có ngữ nghĩa** | Navy `smPrimary` = cấu trúc; Emerald `smAnswer` = đáp án, đúng; Crimson `smScore` = điểm, sai; Hổ phách `smHack` = mẹo, nhấn mạnh |
| **Phông ba tầng** | Serif (Times) cho nội dung toán; Sans đậm cho nhãn, bước giải, barem, mẹo; Mono đậm cho điểm số, mã đề, số câu |
| **Phụ kiện tự vẽ** | Mọi biểu tượng (bóng đèn, tia chớp, dấu tích, dấu x, kính lúp, ngôi sao) vẽ bằng TikZ, không dùng ảnh ngoài |

Gói đóng vai trò cả **lớp trang** (khổ giấy, lề, phông, đầu/chân trang, tab lề) lẫn **thư viện khối nội dung**; xem
[mục 5.1](#51-tác-động-toàn-cục-khi-nạp-gói).

### 1.2. Phụ thuộc

Kiểm tra trên **TeX Live 2025** (chưa kiểm tra bản cũ hơn).

| Nhóm | Gói | Ghi chú |
|---|---|---|
| Lõi (luôn nạp) | `etoolbox`, `amsmath`, `pgfkeys`, `xcolor`, `geometry`, `tikz` (+ `calc`, `shapes.geometric`, `arrows.meta`), `tcolorbox` (thư viện `skins`, `breakable`), `qrcode`, `fancyhdr`, `graphicx`, `hyperref` | `geometry`, `hyperref` không nạp lại nếu bạn đã nạp trước |
| Phông, pdflatex | `fontenc` **T5** (cần `vntex`), `inputenc` utf8; chữ thân bài: `newtxtext` (nếu có `.fd` cho mã hóa) → `tgtermes` → Nimbus Roman (`t5ptm`) → `lmodern`; toán: `newtxmath`; sans: `helvet` (scaled 0,92) nếu có `t5phv.fd`; mono: `pcr` | Tự lùi và báo `PackageWarning` khi thiếu |
| Phông, lualatex/xelatex | `fontspec`, `unicode-math`; TeX Gyre Termes / Heros / Termes Math; DejaVu Sans Mono (×0,86) | Lùi về Liberation hoặc Latin Modern |
| Có điều kiện | `needspace` (nếu thiếu, `\Needspace` thành lệnh rỗng), `amssymb` (chỉ khi chưa có `\mathbb`) | |

Gói chỉ dùng **một** hàm của LaTeX3 là `\fpeval` (có sẵn trong nhân LaTeX) để tính cỡ chữ tối thiểu; không có mã `expl3`
tự định nghĩa.

### 1.3. Nạp gói

```latex
\documentclass[11pt,a4paper]{article}
\usepackage[theme=aops, style=full]{vnsolmanual}
```

Các tùy chọn (đều có thể đổi bằng `\smsetup{...}` trong preamble):

| Tùy chọn | Giá trị | Mặc định | Tác dụng |
|---|---|---|---|
| `theme` | `aops` · `zkai` · `cambridge` · `monochrome` | `aops` | Bảng màu ([7.2](#72-bảng-màu)) |
| `style` | `full` · `compact` · `rubriconly` | `full` | Chế độ in ([5.4](#54-ba-chế-độ-in-style)) |
| `look` | `modern` · `classic` | `modern` | Diện mạo: `classic` giữ đúng giao diện v1.2 (dùng khi cần sách cũ không đổi); `modern` là mặc định từ v1.3 (chữ đạt WCAG 4,5:1, điểm cộng màu navy, không lặp mã đề ở chân trang) |
| `strict` | `true` · `false` | `true` | `false`: lỗi đầu vào (đánh dấu `*` ở [7.4](#74-thông-báo-của-gói)) hạ xuống cảnh báo |
| `checkmissing` | `true` · `false` | `false` | Cảnh báo câu có trong ma trận đáp án mà thiếu hộp chốt trong lời giải |
| `resetpage` | `true` · `false` | `false` | Đặt lại số trang về 1 ở mỗi `\smheader` |
| `measure` | `narrow` / `wide` | `wide` | `narrow`: cột chữ 15,2 cm (lề 2,9 cm) cho dòng ≤ 85 ký tự (không áp dụng cho `style=compact`) |
| `bookmarks` | bool | `true` | Tạo mục lục bên (outline) trong PDF: mã đề cấp 0, từng câu cấp 1; `false` để tắt |
| `thumbinset` | độ dài | `0.25cm` (modern) / `0cm` (classic) | Đẩy chữ của tab lề vào trong (in máy văn phòng: `0.3cm`) |
| `minfontsize` | số (pt) | `7.5` | Cỡ chữ tối thiểu của các nhãn nhỏ |
| `geometry` | `{...}` | – | Chuyển cho `\geometry` |
| `hyperref` | `{...}` | – | Chuyển cho `\hypersetup` (hoặc thêm vào tùy chọn nạp) |
| `pdftitle` | `{...}` | `Master Solution Manual` | Tiêu đề PDF |

```latex
\usepackage[theme=cambridge, style=compact, strict=false,
            geometry={left=1.5cm,right=1.5cm}, pdftitle={Sach loi giai 2026}]{vnsolmanual}
```

**Biên dịch ít nhất hai lượt** (`pdflatex` hai lần): lượt đầu ghi tab lề, đích liên kết và đáp án vào `.aux`; lượt hai mới đặt đúng.

---

## 2. Cấu trúc phân cấp tài liệu

### 2.1. Điều gói *không* làm

Gói **không** định nghĩa lại `\chapter`, `\section`, `\subsection` (và không đụng tới bộ đếm, định dạng số hay quy tắc trang trí của
chúng). Điều duy nhất gói làm với phân đoạn chuẩn là vô hiệu hóa `\sectionmark` và `\subsectionmark` (để đầu trang luôn hiển thị
tên đề, không phải tên mục). Lời giải không dùng các lệnh phân đoạn của LaTeX mà dùng cây thành phần riêng dưới đây.

### 2.2. Cây thành phần của một đề

```
Đề (một lần \smheader)
├── \smheader{mã}{tên}{quy cách}{link QR}           banner đầu đề, đặt mã đề cho header/footer/tab lề
├── smquickkey                                       ma trận đáp án nhanh (PHẦN I / II / III)
│   ├── \smkeysection{...}                           tiêu đề từng phần
│   └── \smkeymcq · \smkeytf · \smkeysaq             ô đáp án (bấm được, nhảy tới lời giải)
├── smexamreport                                     bảng phân tích độ khó và chiến lược thời gian
│   └── \smstrategy{mốc}{lời khuyên}                 tối đa 3 thẻ
└── Lời giải từng câu: smsolution  |  smrealworldsol
    ├── (tiêu đề)  huy hiệu CÂU nn · chip PHẦN · sao mức độ · mức độ · Dạng: ... · nút VỀ BẢNG ĐÁP ÁN
    ├── (đề bài)   khung ĐỀ BÀI
    ├── \smidea            định hướng tư duy
    ├── \smstep × n        các bước (trục thời gian dọc)  ── chứa \smexplain, \smscore, \smbbt, \smfigure ...
    │   hoặc smtfsolution → \smtfitem × 4 (từng ý a, b, c, d) + dải tổng kết tự sinh
    │   hoặc \smphase 1·2·3 (bài toán thực tế) + \smcheck
    ├── \smfinalmcq | \smfinaltf | \smfinalsaq | \smfinalessay    hộp chốt đáp án
    ├── smrubric + \smtotalscore                     barem (tự luận)
    └── smfasttip · smcasio · smtrap · smextend      mẹo, máy tính, bẫy mất điểm, mở rộng
\smnoheader{tiêu đề}                                 trang không thuộc đề nào (mục lục, tra cứu)
```

### 2.3. Hình thức của từng cấp

| Cấp | Thành phần | Hình thức (theo mã nguồn) |
|---|---|---|
| **Đề** | `\smheader` | Hộp `tcolorbox` nền gradient navy (từ `smPrimary!55!black` sang `smPrimary!92!white`), viền trái 6 pt màu hổ phách; dòng chữ nhỏ hổ phách `HƯỚNG DẪN GIẢI CHI TIẾT & BAREM CHẤM THI`; huy hiệu `MÃ ĐỀ nnn` (nền `smHackText`); tên đề cỡ 19/23 pt, đậm, trắng; quy cách; nếu có link: thẻ trắng bo góc chứa **mã QR vector** (cao 2,3 cm) và dòng `QUÉT MÃ XEM VIDEO CHỮA ĐỀ` |
| **Phần** (chip) | `phan=1..4` của lời giải | Chip nhỏ nền `smPrimary!10`: `PHẦN I` (trắc nghiệm), `PHẦN II` (Đúng/Sai), `PHẦN III` (trả lời ngắn), `TỰ LUẬN` |
| **Câu** | `smsolution`, `smrealworldsol` | Dòng tiêu đề: huy hiệu navy `CÂU 05` · chip phần · 4 ngôi sao (đặc = mức độ) · tên mức độ · nhãn `Dạng: ...` · đường kẻ mảnh · nút `↑ VỀ BẢNG ĐÁP ÁN`; ngắt trang tự động với tiêu đề `CÂU nn  (Tiếp theo trang trước)` |
| **Bước** | `\smstep`, `\smtfstep` | Hộp nền `smBg`, đường dọc mảnh bên trái và chấm tròn ở đầu mỗi bước (trục thời gian); huy hiệu `BƯỚC n` |
| **Dòng biến đổi** | `\smexplain` | Biểu thức bên trái (58,5%), chú thích có dấu `▷` bên phải (38,5%) |

Đánh số: số câu hiển thị hai chữ số (`CÂU 05`) và phải là **số nguyên**; số câu **khởi động lại theo từng phần** (đúng như phiếu trả lời).
`id=Q1` tạo `\label{sm:Q1}` mà `\ref{sm:Q1}` trả về số câu.

### 2.4. Đầu trang, chân trang, tab lề (mỗi trang)

| Vị trí | Nội dung |
|---|---|
| Đầu trái | Ô vuông hổ phách + `MASTER SOLUTION MANUAL` (sans đậm, navy) |
| Đầu giữa | **Tab lề** vẽ bằng TikZ ở mép trang: trang lẻ ở lề phải (chữ đọc từ trên xuống), trang chẵn ở lề trái (chữ đọc từ dưới lên); chứa `MÃ ĐỀ nnn`. Kích thước: `\smthumbtop`=3,3 cm từ mép trên, `\smthumbheight`=4,8 cm, phần nhìn thấy `\smthumbwidth`=0,85 cm |
| Đầu phải | Tên đề hiện tại |
| Chân trái | `MÃ ĐỀ nnn` |
| Chân giữa | Số trang trong "viên thuốc" navy bo góc |
| Chân phải | `Lời giải chi tiết · Barem chấm thi` |
| Đường kẻ | Đầu trang: navy 0,9 pt; chân trang: navy!35 0,4 pt |

Mã đề và tên đề được truyền cho header bằng `\marks`, nên trang nào có `\smheader` thì hiện mã của đề đó; trang tiếp theo giữ mã cũ.

---

## 3. Môi trường và hộp văn bản

> Quy ước chung: tham số tùy chọn trong `[...]`; **nội dung nằm trong đối số của macro nên không dùng được** `\verb`,
> `\lstinline` hay môi trường `verbatim` bên trong các khối dưới đây.

### 3.1. Đề, ma trận đáp án, phân tích đề

#### `\smheader{mã}{tên đề}{quy cách}{link QR}`

| Đối số | Ý nghĩa |
|---|---|
| `mã` | Chỉ chữ và số (dùng làm tên liên kết); trùng mã hoặc ký tự lạ bị báo (`EXAM-DUP`, `EXAM-CODE`) |
| `tên đề` | Tiêu đề lớn trên banner và ở đầu trang |
| `quy cách` | Dòng thời gian, thang điểm... |
| `link QR` | URL; **để trống** thì không có thẻ QR. Gõ `%` thành `\%`, `#` thành `\#` (xem [FAQ](#faq)) |

```latex
\smheader{101}{Đề thi tham khảo THPT --- Môn Toán}
         {Thời gian 90 phút \ $\bullet$ \ Thang điểm 10}
         {https://example.com/video-chua-de-101}
```

#### `smquickkey` — ma trận đáp án nhanh

`\begin{smquickkey}[tiêu đề]` (mặc định `MA TRẬN ĐÁP ÁN NHANH`) là khung navy chứa các ô; các ô xếp liên tiếp, tự xuống dòng.

| Lệnh | Cú pháp | Hình thức |
|---|---|---|
| `\smkeysection` | `{tên phần}` | Dòng tiêu đề nhỏ có đường kẻ |
| `\smkeymcq` | `{số câu}{A\|B\|C\|D}` | Ô chia đôi: nửa trái navy (số câu), nửa phải trắng (đáp án xanh emerald); 8 ô/dòng |
| `\smkeytf` | `{số câu}{a}{b}{c}{d}` | Thẻ có tiêu đề `Câu n` và 4 huy hiệu `a Đ`/`b S`... xanh (Đúng) hoặc đỏ (Sai); 4 thẻ/dòng. Mỗi ý nhập `Đ` hoặc `S` |
| `\smkeysaq` | `{số câu}{đáp số}` | 4 ô vuông kiểu phiếu OMR, điền sẵn (ví dụ `-1,5`); **tối đa 4 ký tự**; 4 thẻ/dòng |

Giá trị Đúng/Sai hợp lệ: Đúng = `Đ đ D d T t 1 Đúng Dung True` (và dạng thường); Sai = `S s F f N n 0 Sai False`. Giá trị khác báo
`TF-VALUE`. Số ô mỗi dòng đổi bằng `\renewcommand{\smkeymcqcols}{8}`, `\smkeytfcols`, `\smkeysaqcols`.

Mỗi ô **bấm được** tới lời giải tương ứng (khi lời giải có `phan`) và được **đối chiếu** với hộp chốt (xem [3.9](#39-liên-kết-và-đối-chiếu-đáp-án)).

```latex
\begin{smquickkey}
  \smkeysection{PHẦN I. TRẮC NGHIỆM NHIỀU LỰA CHỌN}
  \smkeymcq{1}{C}\smkeymcq{2}{B}\smkeymcq{3}{D}
  \smkeysection{PHẦN II. TRẮC NGHIỆM ĐÚNG / SAI}
  \smkeytf{1}{Đ}{Đ}{S}{Đ}
  \smkeysection{PHẦN III. TRẢ LỜI NGẮN}
  \smkeysaq{1}{1,33}\smkeysaq{2}{-2}
\end{smquickkey}
```

#### `smexamreport` và `\smstrategy` — phân tích độ khó, chiến lược thời gian

`\begin{smexamreport}[nb=6,th=6,vd=6,vdc=4,time=90]`

| Khóa | Ý nghĩa | Mặc định |
|---|---|---|
| `nb`, `th`, `vd`, `vdc` | Số câu Nhận biết / Thông hiểu / Vận dụng / Vận dụng cao | `0` (tổng 0 → lỗi `EXAM-ZERO`) |
| `time` | Tổng thời gian (phút) | `90` |

Hiển thị thanh tiến trình theo tỉ lệ (xanh emerald, xanh dương, hổ phách, đỏ) kèm số câu, phần trăm và số phút gợi ý
(chia theo trọng số `\smwNB`=1, `\smwTH`=1,5, `\smwVD`=2,5, `\smwVDC`=4; đổi bằng `\renewcommand`). `\smstrategy{mốc}{lời khuyên}`
tạo thẻ chiến lược (xanh / hổ phách / đỏ); **tối đa 3 thẻ**.

```latex
\begin{smexamreport}[nb=6,th=6,vd=6,vdc=4,time=90]
  \smstrategy{7.0+}{Làm chắc 12 câu NB và TH trong khoảng $30$ phút.}
  \smstrategy{8.5+}{Giữ nhịp NB và TH để dành thời gian cho VD.}
  \smstrategy{9.5+}{Làm đủ VD và dành $31$ phút cho VDC.}
\end{smexamreport}
```

#### `\smnoheader{tiêu đề}`

Trang không thuộc đề nào (mục lục, trang tra cứu): ẩn tab lề và mã đề ở chân trang, đầu trang hiện tiêu đề.

### 3.2. Khung lời giải: `smsolution`

`\begin{smsolution}[khóa]{số câu}{đề bài} ... \end{smsolution}`

| Khóa | Giá trị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `mucdo` | `NB` · `TH` · `VD` · `VDC` | `TH` | 1 đến 4 sao và nhãn mức độ (gõ sai báo `LEVEL`) |
| `phan` | `1` · `2` · `3` · `4` | – | Phần của câu; **cần** để ô đáp án nhanh nhảy tới lời giải (thiếu báo `NO-PHAN`) |
| `id` | tên | – | Tạo `\label{sm:id}` |
| `dang` | `{văn bản}` | – | Nhãn `Dạng: ...` bo tròn ở dòng tiêu đề |

Đối số thứ ba (`đề bài`) để trống thì chỉ có tiêu đề. Khung là `tcolorbox` **tự ngắt trang**; các hộp con bên trong được dựng không ngắt
để giữ đúng kích thước. Tiêu đề trang sau là bản rút gọn `CÂU nn (Tiếp theo trang trước)`.

```latex
\begin{smsolution}[mucdo=VD, id=Q1, phan=1, dang={Cực trị hàm số}]{1}{%
  Tìm $m$ để hàm số $y=x^3-3x^2+mx-1$ có hai điểm cực trị.
  \par\smallskip
  \textbf{A.} $m\ge 3$. \quad \textbf{B.} $m>3$. \quad \textbf{C.} $m<3$. \quad \textbf{D.} $m\le 3$.}
  ... nội dung lời giải ...
\end{smsolution}
```

### 3.3. Bước giải và chú thích

| Lệnh | Cú pháp | Hình thức |
|---|---|---|
| `\smidea` | `{nội dung}` | Hộp nền vàng kem `smIdeaBg`, viền trái 3,5 pt hổ phách, **bóng đèn TikZ**, nhãn `ĐỊNH HƯỚNG TƯ DUY` |
| `\smstep` | `{số}{tiêu đề}{nội dung}` | Hộp nền `smBg` có trục thời gian dọc, chấm tròn navy; huy hiệu `BƯỚC n` + tiêu đề navy; **tự ngắt trang** |
| `\smexplain` | `{biểu thức}{giải thích}` | Biểu thức `\displaystyle` (trái) và giải thích có `▷` (phải); **một dòng** |
| `\smexplainwide` | `{biểu thức nhiều dòng}{giải thích}` | Biểu thức ở hàng trên (dùng được `aligned`), giải thích ở hàng dưới |
| `\smconc` | `{a)}{Đ\|S}{lý do}` | Dòng kết luận từng ý Đúng/Sai (`a) Đúng` / `b) Sai`) kèm giải thích |
| `\smscore` | `{0.25}` | Huy hiệu điểm sát lề phải dòng hiện tại; số **âm** → điểm trừ (nền đỏ đặc, dấu ×) |
| `\smtotalscore` | `{2.0}` | Huy hiệu `TỔNG ĐIỂM 2.0 đ` |

```latex
\smidea{Hàm bậc ba có hai cực trị khi $y'=0$ có hai nghiệm phân biệt.}
\smstep{1}{Tìm đạo hàm}{%
  \smexplain{y'=3x^{2}-6x+m}{Đạo hàm của đa thức bậc ba.}}
\smstep{2}{Lập điều kiện}{%
  \smexplain{\Delta'=9-3m>0}{Hai nghiệm phân biệt.} \smscore{0.25}}
```

### 3.4. Hộp chốt đáp án (khung xanh emerald)

Bốn hộp cùng viền emerald 1,3 pt, nền `smAnswer!7`, bo góc 5 pt, có dấu tích tròn.

| Lệnh | Cú pháp | Hình thức |
|---|---|---|
| `\smfinalmcq` | `{A\|B\|C\|D}{giải thích}` | Vòng tròn emerald lớn chứa chữ cái (28 pt) bên trái, `ĐÁP ÁN A` |
| `\smfinaltf` | `{a}{b}{c}{d}` | Bốn ô `a ĐÚNG` / `c SAI`: xanh (đúng) hoặc đỏ (sai), tiêu đề `KẾT QUẢ ĐÚNG / SAI` |
| `\smfinalsaq` | `{đáp số}` | Bốn ô vuông OMR lớn, điền sẵn, `ĐÁP SỐ ĐIỀN VÀO PHIẾU`; tối đa 4 ký tự |
| `\smfinalessay` | `{biểu thức}` | Khung viền đôi, nền `smAnswer!8`, công thức `\displaystyle` cỡ `\large`, `KẾT LUẬN` |

```latex
\smfinalmcq{C}{Hàm số có hai điểm cực trị $\iff \Delta'>0 \iff m<3$.}
\smfinaltf{Đ}{Đ}{S}{Đ}
\smfinalsaq{1,33}
\smfinalessay{S=\dfrac{4}{3}\ \text{(đơn vị diện tích)}}
```

### 3.5. Barem và giải hai cách

#### `smrubric` — bảng barem (viền đỏ `smScore`, chữ sans)

`\begin{smrubric}[tiêu đề]{tổng điểm}` (tiêu đề mặc định `BAREM CHẤM ĐIỂM (THEO HƯỚNG DẪN CHẤM CỦA BỘ GD&ĐT)`).

| Lệnh | Cú pháp | Ý nghĩa |
|---|---|---|
| `\smrubrichead` | `{nhóm mốc}` | Dòng tiêu đề nhóm (nền `smScore!8`) |
| `\smrubricitem` | `{điểm}{mô tả}` | Mốc cộng điểm; huy hiệu `✓ +0.25 đ` |
| `\smrubricdeduct` | `{điểm}{điều kiện}` | Mốc **trừ** điểm; huy hiệu `✗ −0.25 đ` |

Cuối bảng gói tự kiểm tra: **tổng các `\smrubricitem` ≠ tổng khai báo** → `PackageWarning` (các mốc trừ không tính vào tổng).

```latex
\begin{smrubric}{2.0}
  \smrubrichead{CÁC MỐC CHẤM ĐIỂM}
  \smrubricitem{0.50}{Giải đúng $y'=0$ và chọn nghiệm thuộc đoạn.}
  \smrubricitem{1.50}{Tính đúng các giá trị và kết luận.}
  \smrubrichead{ĐIỂM TRỪ}
  \smrubricdeduct{0.25}{Không kiểm tra nghiệm có thuộc đoạn hay không.}
\end{smrubric}
\smtotalscore{2.0}
```

#### `smtwoways` — hai cách giải song song

`\begin{smtwoways}{Cách 1: ...}{Cách 2: ...} nội dung 1 \smwaybreak nội dung 2 \end{smtwoways}`

Khung hai cột bằng nhau (`sidebyside`): thanh tiêu đề navy (cách 1) và emerald (cách 2), đường chia nét đứt; `\smwaybreak` ngăn hai cột.

### 3.6. Mẹo giải nhanh và máy tính Casio

#### `smfasttip` — hộp mẹo (nền kem vàng, viền trái hổ phách, toàn chữ sans)

`\begin{smfasttip}[time=15 giây]{tên mẹo} ... \end{smfasttip}` — huy hiệu `⚡ MẸO GIẢI NHANH TRONG 15 GIÂY` (không có `time` thì bỏ phần "TRONG ...").

| Trợ giúp | Cú pháp | Ý nghĩa |
|---|---|---|
| `\smformula` | `{công thức}` | Công thức nhanh trong khung hổ phách, cùng dòng với chữ |
| `\smopt` | `{A}{nội dung}{ok\|no}` | Phương án thử ngược: vòng tròn chữ cái + dấu ✓ (`ok`) hoặc ✗ (`no`) |

```latex
\begin{smfasttip}[time=15 giây]{Hàm bậc ba có hai cực trị $\iff b^{2}-3ac>0$}
  Ở đây $a=1,\ b=-3,\ c=m$ nên \smformula{9-3m>0}.\par\smallskip
  \smopt{A}{$m=3$: $y'=3(x-1)^2\ge0$ $\Rightarrow$ loại}{no}\quad
  \smopt{C}{$m=0$: $y'=3x(x-2)$ có hai nghiệm}{ok}
\end{smfasttip}
```

#### `smcasio` — quy trình bấm máy (hộp xám đen, tiêu đề có biểu tượng máy tính và nhãn `CASIO`)

`\begin{smcasio}{fx-580VN X / fx-880BTG} ... \end{smcasio}` — chia đôi: **trái** là các bước, **phải** là màn hình LCD.

| Lệnh | Cú pháp | Ý nghĩa |
|---|---|---|
| `\smcstep` | `{số}{mô tả}` | Bước đánh số (vòng tròn tối) |
| `\smkey` | `{CALC}` | Phím bấm (nút xám, viền mảnh) |
| `\smshift` | `{SOLVE}` | Phím `SHIFT` (vàng) rồi phím chức năng (chữ vàng) |
| `\smalpha` | `{X}` | Phím `ALPHA` (đỏ) rồi phím chức năng (chữ đỏ) |
| `\smthen` | – | Mũi tên nối giữa các phím |
| `\smscreen` | `{nhập}{kết quả}` | Màn hình LCD (nền xanh xám); **chỉ ASCII**; gọi nhiều lần thì xếp dọc ở cột phải; chỉ dùng trong `smcasio` |

Không có `\smscreen` thì cột phải để trống với đường đứt (vẫn biên dịch được).

```latex
\begin{smcasio}{CALC kiểm tra dấu của $y'$ --- fx-580VN X}
  \smcstep{1}{Nhập $y'$ với $m=4$:\par\smallskip
    \smkey{3}\smalpha{X}\smkey{x²}\smkey{-}\smkey{6}\smalpha{X}\smkey{+}\smkey{4}}
  \smcstep{2}{Bấm \smkey{CALC}\smthen nhập $X=1$\smthen\smkey{=}.}
  \smscreen{3X^2-6X+4}{1}
\end{smcasio}
```

### 3.7. Câu Đúng/Sai từng ý: `smtfsolution`

`\begin{smtfsolution} \smtfitem ... \end{smtfsolution}` — gom bốn ý; **cuối môi trường tự in** dải tổng kết 4 ý và quy tắc tính điểm
(`Đúng 1 ý = 0,1 đ · 2 ý = 0,25 đ · 3 ý = 0,5 đ · 4 ý = 1,0 đ`). Hơn 4 ý báo `TF-ITEMS`, ít hơn báo `TF-COUNT`.

| Lệnh | Cú pháp | Hình thức |
|---|---|---|
| `\smtfitem` | `{a)}{phát biểu}{Đ\|S}{chứng minh}` | Khối viền xanh (đúng) hoặc đỏ (sai): dòng tiêu đề nền nhạt có huy hiệu `Ý a)`, phát biểu in nghiêng, huy hiệu `✓ CHỌN ĐÚNG` / `✗ CHỌN SAI` sát lề phải; dòng kết `⇒ Kết luận: ý a) ĐÚNG.` |
| `\smtfstep` | `{số}{tiêu đề}` | Nhãn bước nhỏ trong khối chứng minh |
| `\smtfwhy` | `{nội dung}` | Khung `LÝ DO ĐÚNG:` (xanh) hoặc `CHỖ SAI:` (đỏ), tự chọn theo ý hiện tại |

```latex
\begin{smtfsolution}
  \smtfitem{a)}{Tập xác định là $D=\mathbb{R}\setminus\{1\}$.}{Đ}{%
    \smtfstep{1}{Tìm điều kiện xác định}
    Mẫu thức khác $0$: $x-1\neq0\iff x\neq1$.
    \smtfwhy{Điều kiện duy nhất là $x\neq1$.}}
  \smtfitem{b)}{Hàm số nghịch biến trên tập xác định.}{S}{%
    \smtfwhy{Chỉ nghịch biến trên \emph{từng khoảng} $(-\infty;1)$ và $(1;+\infty)$.}}
  ...
\end{smtfsolution}
```

### 3.8. Bẫy mất điểm, mở rộng, bài toán thực tế

#### `smtrap` — cảnh báo bẫy mất điểm (nền hồng nhạt, viền đỏ nét đứt, hai góc vát)

`\begin{smtrap}{tên lỗi sai} ... \end{smtrap}` — tiêu đề `⚠ BẪY MẤT ĐIỂM · tên lỗi`.

| Lệnh | Cú pháp | Ý nghĩa |
|---|---|---|
| `\smwrong` | `[điểm trừ]{lập luận sai}` | Dòng nền đỏ nhạt, nhãn `SAI:`, huy hiệu điểm trừ tùy chọn |
| `\smright` | `{cách trình bày chuẩn}` | Dòng nền xanh nhạt, nhãn `CHUẨN:` |

```latex
\begin{smtrap}{Quên bỏ dấu giá trị tuyệt đối khi tính diện tích}
  \smwrong[0.25]{Tính thẳng $\int_1^3 (x^2-4x+3)\,dx=-\frac43$ rồi kết luận $S=-\frac43$.}
  \smright{Xét dấu để bỏ giá trị tuyệt đối: $S=\int_1^3 (-x^2+4x-3)\,dx=\frac43$.}
\end{smtrap}
```

#### `smextend` — mở rộng và tổng quát hóa (viền navy, tiêu đề có biểu tượng mũi tên)

`\begin{smextend}{hướng phát triển} ... \end{smextend}` — đặt cuối câu vận dụng cao. **Bị ẩn** ở `style=compact` và `rubriconly`.

| Lệnh | Cú pháp | Ý nghĩa |
|---|---|---|
| `\smgeneral` | `[nhãn]{công thức}` | Khung công thức tổng quát (nhãn mặc định `CÔNG THỨC TỔNG QUÁT`) |
| `\smsimilar` | `{đề tương tự}{đáp số nhanh}` | Bài tự luyện đánh số tự động (`TỰ LUYỆN 1, 2, ...`) + dòng `ĐÁP SỐ NHANH:` |

```latex
\begin{smextend}{Từ một bài toán đến công thức tổng quát}
  Với parabol $y=ax^{2}+bx+c$ cắt trục hoành tại $x_1<x_2$:
  \smgeneral{S=\dfrac{|a|\,(x_2-x_1)^{3}}{6}}
  \smsimilar{Diện tích giới hạn bởi $y=-x^2+2x+3$ và trục hoành.}{$S=\dfrac{32}{3}$}
\end{smextend}
```

#### `smrealworldsol` — bài toán thực tế (mô hình hóa 3 giai đoạn)

`\begin{smrealworldsol}[linhvuc=..., mucdo=VDC, id=..., phan=3]{số câu}{đề bài}` — dùng lại tiêu đề, sao và khung đề bài của `smsolution`,
nhãn `Lĩnh vực:` thay cho `Dạng:` và `ĐỀ BÀI THỰC TẾ`.

| Lệnh | Cú pháp | Hình thức |
|---|---|---|
| `\smphase` | `{1\|2\|3}{TIÊU ĐỀ}{nội dung}` | Ba hộp, **mỗi giai đoạn một màu**: 1 xanh dương (`smPhA`, mô hình hóa), 2 tím (`smPhB`, giải tích), 3 xanh ngọc (`smPhC`, đối chiếu); mũi tên nhỏ nối giữa các hộp |
| `\smcheck` | `{nội dung}` | Hộp `KIỂM TRA ĐỘ HỢP LÝ CỦA KẾT QUẢ` (xanh ngọc, biểu tượng kính lúp) |
| `\smplaus` | `{đại lượng}{giá trị}{cách ước lượng}{ok\|no}` | Một dòng kiểm tra: ✓/✗, đại lượng, giá trị, ước lượng in nghiêng |

### 3.9. Liên kết và đối chiếu đáp án

Cơ chế tự động, không cần lệnh riêng:

| Hành vi | Điều kiện |
|---|---|
| Ô trong `smquickkey` **bấm được** tới `smsolution` cùng `phan` và số câu | Lời giải có `phan`; từ lượt biên dịch thứ hai; không tạo liên kết chết |
| Nút `↑ VỀ BẢNG ĐÁP ÁN` ở mỗi câu | Có `\smheader` |
| Đối chiếu ma trận với hộp chốt: `ANS-MISMATCH` | Hai bên ghi đáp án khác nhau (trắc nghiệm, Đúng/Sai, trả lời ngắn) |
| `ANS-DUP` | Một câu có hai hộp chốt ghi khác nhau |
| `ANS-MISSING` | Chỉ khi `checkmissing=true` |
| Tắt liên kết và đối chiếu cho đề không có lời giải | `\smlinksoff` ... `\smlinkson` |

---

## 4. Công cụ toán học và hình học

### 4.1. Macro toán học

Gói **không** định nghĩa macro toán kiểu `\R`, `\N`, `\vect`..., cũng không có hàm tính toán `expl3`. Phần "toán" của gói gồm:

| Thành phần | Mô tả |
|---|---|
| Phông toán | pdflatex: `newtxmath` (Times) khi có phông Times T5; lualatex/xelatex: `unicode-math` với TeX Gyre Termes Math (hoặc Latin Modern Math). Thiếu thì lùi về `lmodern` |
| `\mathbb` | Nạp `amssymb` nếu chưa có `\mathbb` |
| `\smexplain`, `\smexplainwide`, `\smfinalessay`, `\smformula`, `\smgeneral` | Đưa biểu thức vào chế độ `\displaystyle` |
| Ký tự Unicode (chỉ nhánh pdflatex) | `∫ ⇔ → √ ≤ ≥ ≠ ≈ ∞ π − ²` được khai báo bằng `\DeclareUnicodeCharacter` để dùng trong nhãn phím máy tính và mô tả |
| Cỡ chữ tối thiểu | `\fpeval{max(cỡ, \smminfs)}` cho các nhãn nhỏ |

### 4.2. Hình vẽ và đồ thị (TikZ)

TikZ nạp thư viện `calc`, `shapes.geometric`, `arrows.meta`. Các lệnh sau dùng **bên trong** `tikzpicture`:

| Lệnh | Cú pháp | Chức năng |
|---|---|---|
| `\smaxes` | `{xmin}{xmax}{ymin}{ymax}` | Hai trục tọa độ có mũi tên, nhãn `x`, `y`, `O` |
| `\smplot` | `[màu]{a}{b}{biểu thức theo \x}` | Đường cong dày 1,5 pt (60 mẫu, mặc định màu `smPrimary`); dùng `smAnswer` cho đoạn đồng biến, `smScore` cho nghịch biến |
| `\smhl` | `{(x,y)}` | Khoanh tròn vàng (hổ phách) điểm cực trị hoặc giao điểm |
| `\smnote` | `[rộng]{(đích)}{(vị trí chữ)}{nội dung}` | Chú thích nền kem có mũi tên chỉ vào hình (rộng mặc định 2,4 cm) |

Kiểu TikZ định nghĩa sẵn: `smnote` (khung chú thích), `sm star` (ngôi sao 5 cánh cho mức độ). Với `theme=monochrome`, `\smplot` vẽ đường **nghịch biến nét đứt** để
phân biệt khi in đen trắng.

| Hộp chứa hình | Cú pháp | Chức năng |
|---|---|---|
| `\smfigure` | `[chú thích]{tikzpicture}` | Khung hình viền mảnh; **tự thu nhỏ** nếu hình rộng hơn cột; chú thích in nghiêng |
| `\smimmini` | `[tỉ lệ cột hình = 0.40]{các bước}{hình vẽ}` | Bố cục hai cột căn theo đỉnh: lời giải (trái) và hình (phải); không ngắt giữa khối; **cao hơn một trang** → xếp tiếp và báo `IMMINI-TALL` |

```latex
\smimmini[0.40]{%
  \smstep{1}{Chứng minh $BC\perp(SAB)$}{$BC\perp AB$ và $BC\perp SA$.}
}{%
  \smfigure[Hình chóp $S.ABCD$.]{%
    \begin{tikzpicture}[x=1.05cm,y=1.05cm,line join=round]
      \coordinate (S) at (0,3); \coordinate (A) at (0,0);
      \coordinate (B) at (3,0); \coordinate (C) at (4.2,0.9);
      \draw[smPrimary,line width=1.1pt] (S) -- (A) -- (B) -- (C) -- (S) (S) -- (B);
      \smhl{(S)}
      \smnote[2.2cm]{(B)}{(3.2,2.4)}{$AB\perp BC$}
    \end{tikzpicture}}%
}
```

### 4.3. Bảng biến thiên: `\smbbt`

`\smbbt[tùy chọn]{các mốc x}{dấu y'}{giá trị y}`

| Đối số | Nội dung |
|---|---|
| `tùy chọn` | Tên hàm (`y` mặc định → nhãn `y'`, `y`; `f` → `f'(x)`, `f(x)`) và các khóa bên dưới |
| `{x}` | Các mốc, cách nhau dấu phẩy: `{$-\infty$,$0$,$2$,$+\infty$}` |
| `{dấu y'}` | **Đúng n−1** dấu `+` hoặc `-`: `{-,+,-}` |
| `{giá trị y}` | n giá trị, **cộng thêm một giá trị cho mỗi mốc `asym`** (bên trái, bên phải) |

| Khóa | Ý nghĩa |
|---|---|
| `asym={i,...}` | Mốc thứ `i` là **tiệm cận đứng** (vạch đôi; mỗi nhánh được chuẩn hóa riêng). Phải nằm trong khoảng 2 đến n−1 |
| `zero={i,...}` | Mốc có $y'=0$ nhưng **không đổi dấu** (ghi `0`, không khoanh tròn) |

Hình thức: lưới navy bo góc, ba hàng `x`, `y'`, `y`; mũi tên **xanh emerald** (đồng biến), **đỏ** (nghịch biến); cực trị khoanh tròn vàng và
ghi `0` trên hàng `y'`; độ cao các giá trị **tự tính** từ dấu của `y'`. Sai số phần tử báo `BBT-LIST` và bảng bị bỏ qua.

```latex
\smbbt{$-\infty$,$0$,$2$,$+\infty$}{-,+,-}{$+\infty$,$-1$,$3$,$-\infty$}
\smbbt[f,asym={2}]{$-\infty$,$1$,$+\infty$}{-,-}{$2$,$-\infty$,$+\infty$,$2$}   % (2x+1)/(x-1)
\smbbt[zero={2}]{$-\infty$,$0$,$+\infty$}{+,+}{$-\infty$,$0$,$+\infty$}         % x^3
```

---

## 5. Bảng biểu, danh sách và dàn trang

### 5.1. Tác động toàn cục khi nạp gói

| Hạng mục | Giá trị |
|---|---|
| Khổ giấy / lề (`geometry`) | A4; trái = phải = **1,8 cm**, trên = dưới = **2,0 cm**; `includehead`, `includefoot`; `headheight=14pt`, `headsep=0,45cm`, `footskip=0,75cm` |
| Đoạn văn | `\parindent=0pt`; `\parskip=3pt plus 1pt minus 1pt` |
| Kiểu trang | `\pagestyle{smstyle}` (đầu/chân trang, tab lề); kiểu `plain` bị định nghĩa lại giống `smstyle` |
| Phân đoạn | `\sectionmark`, `\subsectionmark` bị vô hiệu |
| Phông | Thân bài Times, sans Helvetica clone (scaled 0,92), mono Courier clone (thay đổi `\rmdefault`, `\sfdefault`, `\ttdefault`) |
| `hyperref` | Nạp với `hidelinks,unicode,pdfencoding=auto` (không vẽ khung liên kết) |

Có thể đổi lề bằng `geometry={...}` hoặc `\geometry`; nếu bạn nạp `geometry` trước thì gói giữ nguyên.

### 5.2. Bảng biểu

Gói **không** dùng `booktabs`/`tabularx` và không định nghĩa kiểu bảng chung. Các thành phần dạng bảng do gói tự dựng bằng TikZ/`tcolorbox`:
ma trận đáp án nhanh (3.1), dải kết quả và quy tắc điểm của `smtfsolution` (3.7), bảng barem `smrubric` (3.5), bảng biến thiên `\smbbt` (4.3),
thanh tiến trình của `smexamreport` (3.1). Các bảng thông thường trong lời giải (ví dụ bảng biến thiên viết tay bằng `tabular`) dùng
`tabular` chuẩn của LaTeX; tài liệu đi kèm `vnsolmanual-doc.tex` tự nạp `longtable`, `array`, `colortbl` cho bảng tra cứu của nó.

### 5.3. Danh sách

Gói **không** dùng `enumitem` và không đổi định dạng `enumerate`/`itemize`. Danh sách đáp án được trình bày bằng các thành phần riêng
(ô đáp án, `\smtfitem`, `\smsimilar` đánh số bằng bộ đếm `smsim`, thẻ `\smstrategy` đánh số bằng bộ đếm `smstrat`).

### 5.4. Ba chế độ in (`style`)

| Chế độ | Hiển thị | Ghi chú |
|---|---|---|
| `full` | Tất cả | Mặc định |
| `compact` | Ẩn `smextend`; `\normalsize` = 9,5 pt, `\small` = 8,5 pt, `\footnotesize` = 8 pt, `\scriptsize` = 7 pt, `\tiny` = 5,5 pt; lề 1,4 cm (trái/phải) và 1,6 cm (trên/dưới); `\linespread{0.94}`; `\parskip=2pt plus 1pt minus 1pt`; khoảng cách dọc của các hộp **nhân 1/2**; lời giải ngắt trang bằng hộp con (không có tiêu đề "Tiếp theo trang trước") | Tiết kiệm khoảng 20 đến 25% số trang |
| `rubriconly` | Ẩn `smextend`, `smfasttip`, `smcasio`, `smidea`, `smexamreport` | Bản hướng dẫn chấm; nội dung ẩn **vẫn được biên dịch** (không nhanh hơn) |

### 5.5. Bốn giao diện màu (`theme`)

| Theme | Đặc điểm |
|---|---|
| `aops` | Mặc định: navy, emerald, crimson, hổ phách |
| `zkai` | Xám than, vàng gold sẫm, đỏ Nhật, vàng cam |
| `cambridge` | Xanh cổ vịt, xanh lục, đỏ sẫm, nâu hổ phách |
| `monochrome` | Thang xám tương phản cao cho in đen trắng; ngữ nghĩa giữ bằng **biểu tượng** (dấu ✓/✗), nét đứt, dấu `+`/`−` |

---

## 6. Mẫu tài liệu tổng hợp

Tệp sau biên dịch được bằng `pdflatex` (hai lượt), gồm: banner đề (thay cho "chương"), ma trận đáp án, một bài toán hình học có hình vẽ
và lời giải từng bước với hộp chốt, một câu Đúng/Sai và một bài có bảng biến thiên.

```latex
\documentclass[11pt,a4paper]{article}
\usepackage[theme=aops,style=full]{vnsolmanual}

\begin{document}

% ---------- Đề (tương đương một "chương") ----------
\smheader{101}{Đề thi thử --- Môn Toán}
         {Thời gian làm bài: 90 phút \ $\bullet$ \ Thang điểm 10}
         {https://example.com/video-chua-de-101}

\begin{smquickkey}
  \smkeysection{PHẦN I. TRẮC NGHIỆM NHIỀU LỰA CHỌN}
  \smkeymcq{1}{B}\smkeymcq{2}{C}
  \smkeysection{PHẦN II. TRẮC NGHIỆM ĐÚNG / SAI}
  \smkeytf{1}{Đ}{Đ}{S}{Đ}
  \smkeysection{PHẦN III. TRẢ LỜI NGẮN}
  \smkeysaq{1}{1,33}
\end{smquickkey}

\begin{smexamreport}[nb=1,th=1,vd=1,vdc=0,time=30]
  \smstrategy{7.0+}{Làm chắc các câu nhận biết và thông hiểu trước.}
\end{smexamreport}

\clearpage

% ---------- Bài toán hình học + hình vẽ + lời giải ----------
\begin{smsolution}[mucdo=VD, id=Q1, phan=1, dang={Khoảng cách trong hình chóp}]{1}{%
  Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=a$.
  Khoảng cách từ $A$ đến $(SBC)$ bằng
  \par\smallskip
  \textbf{A.} $a$. \quad \textbf{B.} $\dfrac{a\sqrt2}{2}$. \quad
  \textbf{C.} $\dfrac{a\sqrt3}{2}$. \quad \textbf{D.} $\dfrac a2$.}

\smidea{Dựng đường vuông góc hạ từ $A$ xuống $(SBC)$: vì $BC\perp(SAB)$ nên kẻ $AH\perp SB$.}

\smimmini[0.40]{%
  \smstep{1}{Chứng minh $BC\perp(SAB)$}{%
    $BC\perp AB$ và $BC\perp SA$.
    \smexplain{BC\perp(SAB)\ \Rightarrow\ BC\perp AH}{$AH$ nằm trong $(SAB)$.}}
  \smstep{2}{Tính $AH$}{%
    \smexplain{\dfrac1{AH^{2}}=\dfrac1{SA^{2}}+\dfrac1{AB^{2}}=\dfrac2{a^{2}}}
              {Hệ thức lượng trong tam giác vuông $SAB$.}
    \smexplain{AH=\dfrac{a\sqrt2}{2}}{Lấy căn.} \smscore{0.25}}%
}{%
  \smfigure[Hình chóp $S.ABCD$ với $AH\perp SB$.]{%
    \begin{tikzpicture}[x=1.05cm,y=1.05cm,line join=round]
      \coordinate (S) at (0,3);   \coordinate (A) at (0,0);
      \coordinate (B) at (3,0);   \coordinate (C) at (4.2,0.9);
      \coordinate (D) at (1.2,0.9); \coordinate (H) at (1.5,1.5);
      \draw[smPrimary!55,dashed] (A) -- (D) -- (C) (S) -- (D);
      \draw[smPrimary,line width=1.1pt] (S) -- (A) -- (B) -- (C) -- (S) (S) -- (B);
      \draw[smAnswer,line width=1.8pt] (A) -- (H);
      \smhl{(H)}
      \node[above] at (S) {$S$};  \node[below left] at (A) {$A$};
      \node[below right] at (B) {$B$}; \node[right] at (C) {$C$};
      \smnote[2.4cm]{(H)}{(3.2,2.7)}{$AH\perp SB$ và $AH\perp BC$ nên $AH\perp(SBC)$}
    \end{tikzpicture}}%
}

\smfinalmcq{B}{Khoảng cách cần tìm bằng $AH=\dfrac{a\sqrt2}{2}$.}

\begin{smfasttip}[time=20 giây]{Khoảng cách từ chân đường cao}
  Với $SA\perp(ABCD)$, đáy vuông: \smformula{d=\dfrac{SA\cdot AB}{\sqrt{SA^{2}+AB^{2}}}}.
\end{smfasttip}
\end{smsolution}

% ---------- Câu Đúng/Sai ----------
\begin{smsolution}[mucdo=TH, id=Q2, phan=2, dang={Khảo sát hàm số}]{1}{%
  Cho $f(x)=x^{3}-3x+2$. Xét tính đúng sai: \textbf{a)} $f'(x)=3x^2-3$.
  \textbf{b)} Hàm số nghịch biến trên $(-1;1)$.
  \textbf{c)} Hàm số đạt cực đại tại $x=1$. \textbf{d)} Giá trị cực tiểu bằng $0$.}
\begin{smtfsolution}
  \smtfitem{a)}{$f'(x)=3x^{2}-3$.}{Đ}{\smtfwhy{Đạo hàm của đa thức.}}
  \smtfitem{b)}{Hàm số nghịch biến trên $(-1;1)$.}{Đ}{%
    \smbbt{$-\infty$,$-1$,$1$,$+\infty$}{+,-,+}{$-\infty$,$4$,$0$,$+\infty$}
    \smtfwhy{$f'(x)<0$ trên $(-1;1)$.}}
  \smtfitem{c)}{Hàm số đạt cực đại tại $x=1$.}{S}{\smtfwhy{Tại $x=1$ là điểm cực \emph{tiểu}.}}
  \smtfitem{d)}{Giá trị cực tiểu bằng $0$.}{Đ}{\smtfwhy{$f(1)=0$.}}
\end{smtfsolution}
\end{smsolution}

% ---------- Trả lời ngắn có barem ----------
\begin{smsolution}[mucdo=NB, id=Q3, phan=3]{1}{Tính diện tích hình phẳng giới hạn bởi
  $y=x^2-4x+3$ và trục hoành, làm tròn hai chữ số thập phân.}
\smstep{1}{Tính tích phân}{%
  \smexplain{S=\int_1^3(-x^2+4x-3)\,dx=\dfrac43\approx1{,}33}{Bỏ giá trị tuyệt đối.} \smscore{0.50}}
\smfinalsaq{1,33}
\end{smsolution}

\end{document}
```

> **Lưu ý khi dùng mẫu.** Mẫu có `\smkeymcq{2}{C}`, `\smkeytf{1}...`, `\smkeysaq{1}...` đều khớp hộp chốt trong lời giải;
> câu 2 của phần trắc nghiệm chưa có lời giải nên **không** báo lỗi (cảnh báo thiếu hộp chốt mặc định tắt, bật bằng `checkmissing=true`).

---

## 7. Phụ lục

### 7.1. Lệnh cấu hình

| Lệnh | Cú pháp | Chức năng |
|---|---|---|
| `\smsetup` | `{khóa=giá trị,...}` | Đổi tùy chọn gói trong preamble |
| `\smsetcolor` | `{tên màu}{mô hình}{giá trị}` | Đặt màu **sau khi** theme áp dụng (không bị theme ghi đè). Ví dụ `\smsetcolor{smPrimary}{RGB}{20,50,95}` |
| `\smtableofexams` | `[tiêu đề]` | Mục lục các đề có liên kết (cần 2 lượt biên dịch; chuỗi `toc`, `tocempty`) |
| `\smsettoken` | `{token}{giá trị}` | Đổi token thiết kế (chỉ với `look=modern`): `R@s`=3pt, `R@m`=6pt (bán kính); `B@hair`=0,5pt, `B@base`=1pt, `B@strong`=1,5pt (viền); `S@1..S@4`=3/5,5/9/12pt (khoảng cách, lưới 3pt); `T@1..T@3`=6/12/20 (% tint nền); `F@caption`=8, `F@label`=9 (cỡ chữ nhỏ), `F@h2`=13 (huy hiệu CÂU), `F@h1`=20 (tên đề banner). Token sai → `TOKEN-KEY` |
| `\smsettext` | `{khóa}{chữ}` | Đổi nhãn cố định `\smtxt@khóa` không cần `\makeatletter`. Khóa sai báo `TEXT-KEY` |
| `\smresetpage` | – | Sang trang mới, đặt lại số trang về 1 (dùng thủ công nên `\hypersetup{pageanchor=false}`) |
| `\smlinksoff` · `\smlinkson` | – | Tắt / bật liên kết và đối chiếu đáp án cho các đề sau đó |
| `\smsffont` · `\smmonofont` | – | Chọn phông sans đậm / mono đậm (dạng có đối số: `\smsf{...}`, `\smmono{...}`) |
| `\smthumbtop` · `\smthumbheight` · `\smthumbwidth` | độ dài | Vị trí, chiều cao, phần nhìn thấy của tab lề (`\renewcommand`) |
| `\smkeymcqcols` · `\smkeytfcols` · `\smkeysaqcols` | số | Số ô trên một dòng của ma trận đáp án |
| `\smwNB` · `\smwTH` · `\smwVD` · `\smwVDC` | số | Trọng số thời gian mỗi câu của `smexamreport` |

### 7.2. Bảng màu

| Tên | `aops` (RGB) | Vai trò |
|---|---|---|
| `smPrimary` | 20, 50, 95 | Navy: cấu trúc, tiêu đề, khung |
| `smAnswer` | 0, 135, 90 | Emerald: đáp án, đúng, đồng biến |
| `smScore` | 195, 35, 50 | Crimson: điểm, sai, nghịch biến, barem |
| `smHack` | 215, 125, 10 | Hổ phách: mẹo, nhấn mạnh, cực trị |
| `smHackText` | 170, 92, 0 | Hổ phách đậm (tương phản ≈ 5:1) cho chữ trắng trên nền cam và chữ cam trên nền trắng |
| `smBg` | 248, 250, 252 | Nền xám xanh cực nhẹ |
| `smIdeaBg` · `smTipBg` | 255, 248, 228 · 255, 243, 214 | Nền hộp định hướng tư duy · hộp mẹo |
| `smCasioDark` · `smCasioKey` · `smLcd` · `smLcdText` | 36,41,53 · 62,68,82 · 205,216,192 · 28,34,26 | Máy tính Casio |
| `smPhA` · `smPhB` · `smPhC` | 33,100,170 · 118,66,160 · 0,125,130 | Ba giai đoạn của bài toán thực tế |

Các theme khác định nghĩa lại cùng các tên này; các màu nêu trên dùng được trong mã TikZ của bạn.

### 7.3. Nhãn chữ cố định (rút gọn)

Mọi nhãn là macro `\smtxt@...`, đổi bằng `\smsettext{khóa}{chữ}`. Một số nhãn thường đổi:

| Khóa | Mặc định | Dùng ở |
|---|---|---|
| `code` | `MÃ ĐỀ` | Banner, tab lề, chân trang |
| `brand` | `MASTER SOLUTION MANUAL` | Đầu trang trái |
| `footr` | `Lời giải chi tiết · Barem chấm thi` | Chân trang phải |
| `eyebrow` | `HƯỚNG DẪN GIẢI CHI TIẾT & BAREM CHẤM THI` | Banner |
| `quickkey` | `MA TRẬN ĐÁP ÁN NHANH` | `smquickkey` |
| `qbig`, `statement`, `dang` | `CÂU`, `ĐỀ BÀI`, `Dạng:` | Khung lời giải |
| `lvNB`, `lvTH`, `lvVD`, `lvVDC` | `NHẬN BIẾT` ... `VẬN DỤNG CAO` | Mức độ |
| `idea`, `step`, `answer` | `ĐỊNH HƯỚNG TƯ DUY`, `BƯỚC`, `ĐÁP ÁN` | Hộp ý tưởng, bước, chốt |
| `fasttip`, `trap`, `extend`, `similar` | `MẸO GIẢI NHANH`, `BẪY MẤT ĐIỂM`, `MỞ RỘNG & TỔNG QUÁT HÓA`, `TỰ LUYỆN` | Các hộp tương ứng |
| `rubric` | `BAREM CHẤM ĐIỂM (THEO HƯỚNG DẪN CHẤM CỦA BỘ GD&ĐT)` | Tiêu đề `smrubric` |
| `partI` ... `partIV` | `PHẦN I`, `PHẦN II`, `PHẦN III`, `TỰ LUẬN` | Chip phần |

Danh sách đầy đủ: tìm `\smtxt@` trong `vnsolmanual.sty`.

### 7.4. Thông báo của gói

Dạng `Package vnsolmanual Warning|Error: [MÃ] ...` (viết không dấu vì pdfTeX ngắt dòng log theo byte). `*` = lỗi, hạ xuống cảnh báo bằng `strict=false`.

| Mã | Ý nghĩa |
|---|---|
| `TF-VALUE`* | Giá trị Đúng/Sai không hợp lệ |
| `SAQ-LEN`, `SAQ-EMPTY` | Đáp số trả lời ngắn quá 4 ký tự (bị cắt) hoặc để trống |
| `LEVEL` | `mucdo` không phải NB/TH/VD/VDC |
| `QNUM`*, `NO-PHAN` | Số câu không phải số nguyên; thiếu `phan` |
| `TF-ITEMS`*, `TF-COUNT` | `smtfsolution` có hơn / ít hơn 4 ý |
| `STRATEGY`, `EXAM-ZERO`* | Thẻ `\smstrategy` thứ 4; `smexamreport` không khai số câu |
| `BBT-LIST`* | Sai số phần tử danh sách của `\smbbt` hoặc `asym` sai chỗ |
| `EXAM-CODE`*, `EXAM-DUP`, `NO-HEADER` | Mã đề rỗng/ký tự lạ; trùng mã; `smquickkey` trước `\smheader` |
| `ANS-MISMATCH`, `ANS-DUP`, `ANS-MISSING` | Đối chiếu đáp án ([3.9](#39-liên-kết-và-đối-chiếu-đáp-án)) |
| `TEXT-KEY`, `TOKEN-KEY` | `\smsettext` / `\smsettoken` với khóa không tồn tại |
| `IMMINI-TALL` | `\smimmini` cao hơn một trang |

### FAQ

**Gõ URL cho mã QR thế nào?** `%` → `\%`, `#` → `\#`. Các ký tự `& _ ~ ? = -` gõ trần được (đã giải mã kiểm tra bằng OpenCV).

**Liên kết, tab lề hoặc đối chiếu đáp án không chạy?** Biên dịch lượt thứ hai.

**Chữ Việt khác phông với công thức?** Kiểm tra `tex-gyre`/`vntex`; dùng `pdffonts` xác nhận không còn họ `VNR`.

**Không dùng được `\verb` trong lời giải?** Đúng: nội dung các khối nằm trong đối số macro.

**Biên dịch nhanh hay chậm?** Khoảng 2,2 đến 3,4 giây/đề (khoảng 4 trang/đề, pdflatex, TeX Live 2025). Sách nhiều đề nên tách tệp mỗi 30 đến 50 đề.

---

<div align="center">

Tài liệu tương ứng với `vnsolmanual` v1.2 · tài liệu đầy đủ hơn kèm bảng tra cứu cú pháp: [`vnsolmanual-doc.tex`](../vnsolmanual-doc.tex)

</div>


## Phụ lục: màu theo vai trò (P6)

Tên gốc: `smRolePrimary` (= `smPrimary`), `smRoleSuccess` (= `smAnswer`), `smRoleDanger` (= `smScore`), `smRoleAccent` (= `smHack`), `smRoleInfo` (mới, ghi chú trung tính). Tên cũ là bí danh. `\smsetcolor` nhận cả hai. Style TikZ cho hình: `sm axis`, `sm label`, `sm curve` (`sm curve inc` / `sm curve dec`), `sm point`. `\smimmini[small|medium|wide]` = 0,40 / 0,46 / 0,58.

## Phụ lục: hướng dẫn thiết kế (v1.3)

**Ba kiểu hộp** (dùng cho mọi thành phần mới, kiểm bằng `grep "% kieu:" vnsolmanual.sty`):
- *flat*: nền nhạt, không viền (bước giải, ghi chú) — nội dung phụ, đọc lướt.
- *outlined*: viền mảnh 1 pt, nền trắng (hộp đáp án, bẫy) — điểm cần chú ý.
- *headerbar*: thanh tiêu đề đặc màu (ma trận, mẹo Casio) — khối độc lập có tên.

**Màu theo vai trò:** `Primary` = cấu trúc, tiêu đề; `Success` = đáp án đúng, đồng biến; `Danger` = sai, điểm trừ, nghịch biến; `Accent` = mẹo, nhấn mạnh; `Info` = ghi chú trung tính. Không dùng màu `Success` cho thứ không phải "đúng", và không dùng màu làm tín hiệu duy nhất (luôn kèm biểu tượng hoặc chữ).

**Khoảng cách và chữ:** dùng token (`\smsettoken`) thay vì số; khoảng cách `S@1..S@4` = 3 / 5,5 / 9 / 12 pt; tint nền `T@1..T@3` = 6 / 12 / 20 %; chữ nhỏ ≥ 8 pt (`minfontsize`).

**Chuyển từ v1.2:** thêm `look=classic` để giữ nguyên diện mạo cũ từng điểm ảnh.
# Báo cáo 003 — Kiểm toán tính năng chuyên ngành (Toán Olympic & Đồ hoạ)

- **Đối tượng:** macro ký hiệu (dòng 406–419), `feqlist` (772–795), TikZ hình học (427–509), đồ thị & lưới (514–658), `olympex`/`\olymphint`/`\olympsol`/`\printolympguide` (875–1030, 1167–1212).
- **Phương pháp:** đọc mã + biên dịch các bản thử (hình học, lưới, cobweb, `feqlist`, hai khối bài tập). Các phát hiện gắn nhãn **[đã kiểm chứng]** đã được tái hiện bằng `pdflatex`; nhãn **[suy luận]** rút ra từ mã nhưng chưa chạy.
- **Mức độ:** 🔴 nghiêm trọng · 🟠 đáng kể · 🟡 nhỏ · 🟢 điểm mạnh.

---

## 0. Tóm tắt điều hành

| Hạng mục | Đánh giá |
|---|---|
| Macro ký hiệu Toán (`\ord`, `\lcm`, `\vp`, `\legendre`…) | 🟠 Đúng ngữ nghĩa, thiếu chuẩn hoá (`\DeclareMathOperator`), vài kiểu dùng dễ vỡ |
| `feqlist` / `\feqsub` | 🟠 Ý tưởng tốt, nhưng không xuống dòng, không ngắt trang, nhãn không duy nhất |
| TikZ hình học | 🟠 Nền tảng đúng; bộ macro quá nhỏ so với nhu cầu Olympic, nhiều giá trị cứng |
| `olympplot`, `\olympcobweb` | 🟠 Chạy được; phụ thuộc `compat=newest`, độ chính xác pgfmath, biến toàn cục |
| `olympgrid`, `olympbrick` | 🟠 Gọn, nhưng cú pháp `r/c/màu/chữ` bị vỡ khi chữ chứa `/`, trạng thái rò rỉ |
| Gợi ý/lời giải + liên kết | 🔴 **Hai lỗi đã tái hiện:** nhãn trùng khi có nhiều khối bài tập; số phương trình trong lời giải sai ngữ cảnh |

---

## 1. Macro ký hiệu Toán (dòng 406–419)

### 1.1 Số học

| Macro | Định nghĩa | Đánh giá |
|---|---|---|
| `\ord` | `\providecommand{\ord}{\operatorname{ord}}` (408) | 🟡 Hoạt động. `\providecommand` **im lặng nhường** nếu gói khác đã định nghĩa `\ord` với nghĩa khác (ví dụ `\ord` trong một số gói tô-pô/thứ tự). Nên dùng `\DeclareMathOperator` và báo lỗi khi xung đột |
| `\lcm` | `\providecommand{\lcm}{\operatorname{lcm}}` (409) | 🟢 Đúng (amsmath có `\gcd` nhưng không có `\lcm`). 🟡 Cùng vấn đề `\providecommand` |
| `\vp` | `\newcommand{\vp}[1][p]{v_{#1}}` (410) | 🟠 Xem 1.2 |
| `\legendre` | `\left(\frac{#1}{#2}\right)` (411) | 🟠 Xem 1.3 |

### 1.2 `\vp` — cú pháp dễ vỡ

- `\vp(n)` → `v_p(n)`, `\vp[2](n)` → `v_2(n)`. **[đã kiểm chứng]** (ảnh biên dịch cho `v_p(n)` và `v_2(n)`).
- 🟠 Macro **không nhận đối số `n`**: `\vp{n}` cho `v_p n`, không phải `v_p(n)`. Dấu ngoặc `()` do người dùng tự gõ nên khoảng cách trước ngoặc phụ thuộc cách viết.
- 🟠 Tham số tuỳ chọn `[p]` xung đột với văn bản có `[`: `$\vp [a,b]$` bị hiểu là tham số tuỳ chọn.
- Khuyến nghị: `\NewDocumentCommand{\vp}{O{p} d()}{v_{#1}\IfValueT{#2}{(#2)}}` để vừa gọn vừa tránh nhầm. Thêm `\vpn` hoặc `\val` cho trường hợp ký hiệu `v_p`/`\operatorname{ord}_p` thay thế nhau.

### 1.3 `\legendre` — kích thước dòng

`\left(\frac{#1}{#2}\right)` (411):
- 🟠 Trong dòng (inline), `\left…\right` kéo cao dòng và **cấm ngắt dòng** bên trong; phân số tự thu về cỡ `\scriptstyle` nên chữ `a`, `p` rất nhỏ (ảnh biên dịch cho thấy ký hiệu nhỏ, khó đọc ở cỡ 11 pt).
- Khuyến nghị: `\genfrac(){0.4pt}{}{a}{p}` (cho thanh phân số 0,4 pt, đúng ký hiệu Legendre) kết hợp `\mathchoice` để dùng cỡ `\textstyle` ở inline. Thêm bí danh `\jacobi`, `\kronecker`.

### 1.4 Hình học

| Macro | Dòng | Đánh giá |
|---|---|---|
| `\pow` | 413 | 🟡 `\mathcal{P}`; tên `\pow` dễ nhầm với "luỹ thừa" và có thể đụng macro người dùng. Nên là `\ppow` hoặc `\operatorname{Pow}` |
| `\radaxis` | 414 | 🟠 `\operatorname{rad}` trùng ký hiệu `rad(n)` = căn (radical) của số nguyên trong số học. Cần tách: `\radaxis` (trục đẳng phương, thường viết `\ell`/`\operatorname{rad}(\omega_1,\omega_2)`) và `\rad` số học |
| `\crossratio` | 415 | 🟢 `\left(A,B;C,D\right)` đúng ký hiệu |
| `\directedangle` | 416 | 🟢 `\measuredangle`; nhánh XeTeX/LuaTeX dựa vào `unicode-math` (có sẵn) |

### 1.5 Đại số & tổ hợp

- `\cyc` = `\sum_{\text{cyc}}` (418), `\sym` = `\sum_{\text{sym}}` (419). 🟠 **Hạn chế:** không có `\prod_{cyc}`; không thay được chỉ số (cần `\sum_{cyc}` nhưng với cận trong bất đẳng thức như `\sum_{\text{cyc}} f(a,b,c)` thường viết dưới tổng); khi dùng trong `\frac{\cyc …}{…}` ký hiệu `cyc` thành chỉ số chữ thường nhỏ xíu. Nên khai báo bằng `\DeclareMathOperator*{\cycsum}{\sum_{cyc}}` hoặc `\NewDocumentCommand{\cyc}{s}{\IfBooleanTF{#1}{\prod}{\sum}_{\text{cyc}}}`.
- Hai tên `\cyc`, `\sym` không tiền tố (xem `rev-001`, mục 2.2).

### 1.6 Bảng so sánh với thực tế soạn đề Olympic

Các ký hiệu thường gặp mà gói **chưa có**: `\mathbb{N,Z,Q,R,C}` (có thể do `amssymb` nhưng chưa có alias `\N`, `\Z`, `\Q`, `\R`, `\C`), `\floor`, `\ceil`, `\fracpart`, `\binom` biến thể, `\divides`/`\ndivides` (`\mid`, `\nmid`), `\equiv … \pmod`, `\tau`, `\varphi`, `\sigma` hàm số học (`\operatorname{\sigma}`), ký hiệu đồ thị `\deg`, `\chi`, `\omega(n)`, `\Omega(n)`, `\mathrm{d}`. Gợi ý nhóm gọn `\olympsetup{notation=full}`.

---

## 2. Phương trình hàm — `feqlist` / `\feqsub` (dòng 772–795)

### 2.1 Điểm mạnh 🟢

- Bảng thẳng cột: `(1)  x ← 0  ⟹  f(f(y)) = y` với bốn cột `l r c l`; đúng phong cách bài giải phương trình hàm (ảnh biên dịch: các dấu `⟹` thẳng hàng). Có tiêu đề cột nghiêng và đường kẻ mảnh.
- Đánh số `olfeq` đặt lại theo `olthm` (779) và theo từng lời giải (dòng 1018, 1182). `\feqsub[nhãn]` cho phép `\ref`. **[đã kiểm chứng]** `\ref{lab1}` → "2".

### 2.2 Lỗi và hạn chế

1. 🟠 **Không xuống dòng.** Bố cục `tabular` với cột `l r c l` không có chiều rộng cố định: phép thế hoặc hệ quả dài (ví dụ `f(x+f(y))=f(x)+y+f(f(y))-\dots`) gây `Overfull \hbox`, tràn ra lề. Cột 4 nên là `p{…}` hoặc dùng `\begin{alignedat}` kết hợp `\shortintertext`.
2. 🟠 **Không ngắt trang.** `tabular` là hộp không ngắt: danh sách 15–20 phép thế dài (thường gặp ở bài FE khó) bị đẩy nguyên sang trang sau để lại khoảng trống lớn. Cần `longtable`/`xltabular` (đã nạp `longtable` ở dòng 1107) hoặc `align` có `\allowdisplaybreaks`.
3. 🟠 **Nhãn không duy nhất khi tham chiếu chéo:** `\theolfeq` = `\arabic{olfeq}` (780). Sau khi bộ đếm đặt lại theo từng bài, hai bài đều có "(1)", "(2)": `\ref` trong lời giải bài khác đọc "(2)" mơ hồ. Nên `\renewcommand{\theolfeq}{\theolthm.\arabic{olfeq}}` hoặc tách `\theolfeq` (hiển thị) và `\ref` (đầy đủ).
4. 🟠 **Neo hyperref [suy luận]:** `\refstepcounter{olfeq}` ở trong ô của `tabular` (793) mà không `\phantomsection`; liên kết `\ref` có thể nhảy về đầu trang thay vì đúng hàng.
5. 🟡 `$#2$` và `$#3$` ép chế độ toán (794): không chèn được chữ như "với mọi $x$" mà không dùng `\text`. Hợp lý, nhưng phải ghi trong tài liệu.
6. 🟡 Mũi tên cố định `\Longrightarrow`: không diễn đạt được "⟺" khi phép thế là tương đương, hoặc ghi chú *injective/surjective*.
7. 🟡 Tiêu đề cột cứng tiếng Việt ("Phép thế trong", "Hệ quả suy ra", dòng 786–787).
8. 🟡 Thiếu macro đi kèm thường dùng trong lời giải FE: `\feqassert{P(x,y)}{…}` (phát biểu gốc), nhãn `\inj`/`\surj`, ghi "(đặt $y=0$)".

---

## 3. TikZ hình học Euclid

### 3.1 Cấu hình nền (dòng 427–439)

- 🟢 Thư viện nạp đủ: `calc, intersections, through, angles, quotes, backgrounds, arrows.meta`.
- 🟢 Bộ style có ngữ nghĩa: `olympline` (xanh navy 0,8 pt), `olympaux` (nét đứt), `olympcircle` (đỏ 0,75 pt), `olympconcyclic` (chấm, teal), `olympradaxis` (chấm gạch), `olympangle`, `olymplabel`.
- 🟢 **Quyết định thiết kế quan trọng và đúng:** `olympscale/.style={x=#1,y=#1}` (438) thay cho `[scale=…]`. `scale` phóng đại cả độ dày nét, bán kính chấm và nhãn; đặt `x`,`y` chỉ co toạ độ, nên chấm 1,6 pt và nét luôn đúng kích thước. Comment dòng 423–425 giải thích rõ. Đây là điểm kỹ thuật thể hiện hiểu biết TikZ tốt.

### 3.2 `\olymppoint` (dòng 443–446)

```latex
\newcommand{\olymppoint}[3]{%
  \path[fill=olNavy,draw=white,line width=0.35pt] (#1) circle (0.8pt);%
  \node[#3,olymplabel] at (#1) {$#2$};%
}
```

| Vấn đề | Mức | Chi tiết |
|---|---|---|
| Bán kính chấm cứng `0.8pt` | 🟠 | Không đổi được theo tỉ lệ hình hoặc theo nhu cầu (chấm to cho bản chiếu, nhỏ cho đề in) |
| Nhãn luôn là `$#2$` | 🟡 | Không nhãn chữ thường như "A'" dạng văn bản, hay nhãn có `\text`; chấp nhận vì là toán |
| Thứ tự `#3,olymplabel` | 🟠 | `olymplabel` đặt **sau** `#3` nên `inner sep=2.4pt` và `font=\small` **ghi đè** mọi tuỳ chỉnh của người dùng truyền ở `#3` (ví dụ `above,inner sep=6pt` bị mất `inner sep`). Nên đảo thứ tự `olymplabel,#3` |
| Không đặt tên node | 🟠 | Điểm chỉ là toạ độ; không thể tham chiếu `(A.north)` hay `\draw (A) -- (B)` với anchor. (Người dùng phải tự `\coordinate`.) |
| Nhãn rỗng | 🟡 | `\olymppoint{A}{}{}` vẫn tạo node rỗng và `[,olymplabel]` |
| Không hỗ trợ vector hướng nhãn theo góc | 🟡 | Chỉ dùng `above left`…; không `label=60:$A$` kiểu tự động tránh các cạnh |

### 3.3 Dựng hình: `\olympcircumcenter`, `\olymporthocenter`, `\olympfoot`, `\olympcircumcircle` (dòng 462–480)

**Đúng đắn toán học: 🟢** (đã kiểm chứng trên tam giác (0,0), (4,0), (1,3): đường tròn ngoại tiếp đi qua ba đỉnh, trực tâm `H` và tâm `O` nằm đúng vị trí trong ảnh).

- `\olympcircumcenter`: lấy hai trung điểm, quay 90° để có hai điểm trên đường trung trực, giao hai đường bằng `intersection of`. Chính xác về hình học.
- `\olymporthocenter`: dùng công thức Euler `H = A + B + C − 2·O` (471). Chính xác.
- `\olympfoot`: dùng phép chiếu `($(#3)!(#2)!(#4)$)` (474). Chính xác; thứ tự tham số `{tên}{điểm}{đầu đoạn}{cuối đoạn}`.
- `\olympcircumcircle`: tính bán kính bằng `veclen` trong `let…in` (478). Chính xác và độc lập tỉ lệ vì toạ độ `\p` trả về theo `pt` tuyệt đối.

**Khả năng mở rộng (scalability): 🟠 hạn chế**

1. 🔴 **Thiếu chốt chặn suy biến.** Ba điểm gần thẳng hàng làm hai đường trung trực song song hoặc gần song song → giao điểm ở rất xa; TeX báo `Dimension too large` (giới hạn 16383,99 pt ≈ 5,8 m) hoặc `Missing number`. Không có `\PackageError` hướng dẫn. Giải pháp: kiểm tra định thức, hoặc dùng công thức giải tích bằng FPU (`\usetikzlibrary{fpu}`), hoặc lùi về `\tkzCircumCenter`.
2. 🟠 **Tên toạ độ tạm dùng chung** (`ol@m1`, `ol@m2`, `ol@p1`, `ol@p2`, `ol@o`, `ol@cc`; dòng 463–479): ghi đè mỗi lần gọi; nếu người dùng gọi lồng (hai lệnh trong cùng `\coordinate` biểu thức) có thể đụng nhau. Nên đóng gói trong `scope` và `\expandafter`-tạo tên theo `#1`, hoặc tính trực tiếp bằng công thức.
3. 🟠 **Chỉ dựng cho tam giác.** Thiếu: `\olympmidpoint`, `\olympcentroid`, `\olympincenter`, `\olympexcenter`, `\olympreflect` (đối xứng), `\olympinvert` (nghịch đảo), `\olymptangentpoint`, `\olympcircleintersect` (giao đường tròn–đường tròn / đường thẳng–đường tròn), `\olympisogonal`, `\olympmiquel`, `\olympparallel`, `\olympperpbisector`, `\olympbisector`.
4. 🟠 **Thiếu đánh dấu chuẩn Olympic:** đoạn bằng nhau (gạch/số vạch trên đoạn), đoạn song song (mũi tên `>>`), nhãn số đo góc (`60^\circ`), đánh dấu cung bằng nhau trên đường tròn. Đây là thành phần bắt buộc trong ~80% hình vẽ lời giải IMO/VMO.
5. 🟠 **Không có `\olympline`/`\olympsegment`/`\olymptriangle`** dạng macro; chỉ có style. Người dùng phải viết `\draw[olympline] (A)--(B)--(C)--cycle;` (đã dùng trong ảnh thử). Chấp nhận, nhưng thiếu macro kéo dài đường thẳng qua hai điểm (`\olympextline`), thứ cần thiết cho trục đẳng phương và đường thẳng Euler.
6. 🟡 Không có biểu đồ lưới/`pgfmath` FPU: độ chính xác của `calc` là 1 sp ≈ 1,5·10⁻⁵ pt; đủ cho hình vẽ nhưng không dùng được để *tính* toạ độ rồi so sánh (ví dụ kiểm tra bốn điểm đồng viên).

### 3.4 `\olympright` và `\olympangle` (dòng 449–459)

```latex
\newcommand{\olympright}[4][2.2mm]{\path pic[olympangle,angle radius=#1]{right angle=#2--#3--#4};}
\newcommand{\olympangle}[5][1]{\foreach \olI in {1,...,#1}{%
  \edef\olR{\the\dimexpr#5+0.9mm*\numexpr\olI-1\relax\relax}%
  \path pic[olympangle,angle radius=\olR]{angle=#2--#3--#4};}}
```

- 🟢 Cấu trúc ổn: góc vuông + nhiều cung đồng tâm để đánh dấu góc bằng nhau, đúng quy ước.
- 🟠 **Phụ thuộc thứ tự tham số.** Thư viện `angles` vẽ góc **ngược chiều kim đồng hồ** từ `QP` đến `QR`; nếu người dùng nhập `{R}{Q}{P}` sẽ nhận **góc phản xạ (360° − θ)** ở phía ngoài. Comment dòng 448, 453 nhắc, nhưng không có cơ chế tự chọn. Gợi ý: tính dấu tích có hướng bằng `let` và hoán đổi `#2`,`#4` khi cần, để luôn vẽ góc nhỏ hơn 180° (`\olympangle*` cho góc lớn).
- 🟠 **Khoảng cách giữa các cung cứng `0.9mm`** (456) và **bán kính bắt buộc** (tham số `#5`, không tuỳ chọn): người dùng phải nhập `6mm` mỗi lần. Đề xuất đặt `#5` làm tuỳ chọn mặc định `5mm`.
- 🟠 **Đơn vị cứng.** `\dimexpr#5+…` đòi `#5` có đơn vị TeX (`mm`, `pt`); truyền `0.6` (đơn vị TikZ) gây lỗi. Nên dùng `\pgfmathsetlength`.
- 🟠 **Không hỗ trợ nhãn số đo, màu riêng cho từng lớp góc bằng nhau.** Mọi cung cùng style `olympangle` (olSlate 0,5 pt); thực tế cần phân biệt "góc α", "góc β" bằng số cung hoặc màu.
- 🟡 Biến `\olI`, `\olR` rò rỉ vào không gian tên người dùng (xem `rev-001`, 2.3).

### 3.5 Bố cục hình–văn bản (dòng 484–509)

- `\olympimmini[0.44]{văn bản}{hình}`: hai `minipage` cạnh nhau với tỉ lệ `\dimexpr\linewidth-#1\linewidth-0.03\linewidth\relax` (486), toán học đúng. 🟠 `minipage` **không ngắt trang**: hình cao hơn phần còn lại của trang bị đẩy sang trang sau. Khe hở `0.03\linewidth` cứng. Cần `\parbox` có `\vfill`-aware hoặc `wrapfig`/`tcolorbox` `sidebyside`.
- `olympfigure` + `\olympcaption` dùng bộ đếm `olfig` riêng (496–509): 🟢 chú thích đúng chuẩn; 🟠 nhưng **không phải `float`** (không `\listoffigures`, không `\ref` có neo nếu quên `\label` sau `\refstepcounter`).
- 🟠 Không có cơ chế tự co hình vào chiều rộng cột. `olympscale` phải đặt tay; cần `\olympfit{0.44\linewidth}{…}` tính `x=y=…` từ chiều rộng hình qua hai lượt, hoặc `adjustbox` với `scale` nhưng cảnh báo độ dày nét.

---

## 4. Đồ thị hàm số & lưới tổ hợp

### 4.1 `olympplot` và các lệnh đi kèm (dòng 514–566)

- 🟢 `olympaxis` (527–541): trục giữa có mũi tên `Stealth`, lưới mảnh `olSlate!14`, `samples=120`, nhãn trục đặt đúng góc. Ảnh biên dịch cho đồ thị sạch và đọc được.
- 🟠 `\pgfplotsset{compat=newest}` (516): **không tái lập được** — mỗi lần nâng `pgfplots` kết quả có thể đổi. Nên ghim `compat=1.18` (hoặc phiên bản đang dùng).
- 🟠 `olympplot` (543): chỉ nhận một tham số tuỳ chọn truyền cho `axis`; **không** truyền được tuỳ chọn cho `tikzpicture` (ví dụ `baseline`, `scale only axis`, `trim axis left`). Nên `\NewDocumentEnvironment{olympplot}{O{} O{}}`.
- 🟠 Thiếu mặc định hữu ích cho Olympic: `axis equal image` (để đồ thị hàm giữ tỉ lệ), `restrict y to domain=-10:10` và `unbounded coords=jump` (hàm có tiệm cận như `1/x`, `tan x`), `smooth` đúng nghĩa. Chỉ có `samples=120`.
- 🟡 `olympcurve` có `smooth` (520): chỉ có tác dụng cho `coordinates`, không cho biểu thức; vô hại.
- 🟠 **Thiếu tính năng:** tô miền giữa hai đường cong (`fillbetween`), bất đẳng thức hai biến (miền), tham số hoá, toạ độ cực, tiệm cận (`\olympasymptote`), điểm đánh dấu có nhãn (`\olympmarker`), thang log.

### 4.2 `\olymptangent` (dòng 549–553)

```latex
\addplot[olymptangent,domain=#5:#6,samples=2,#1] {#2(#4)+#3(#4)*(x-#4)};
```
- 🟢 Đúng toán học: `y = f(x₀) + f′(x₀)(x − x₀)`.
- 🟠 Người dùng **phải tự cung cấp đạo hàm** `df` dưới dạng hàm đã `declare function`; không có đạo hàm số. Dễ thêm: `(f(x0+h)-f(x0-h))/(2*h)`.
- 🟡 Tên macro trùng tên style `olymptangent` (xem `rev-001`, 2.2).

### 4.3 `\olympcobweb` (dòng 555–566)

- 🟢 Ý tưởng đúng: mỗi bước vẽ hai đoạn (thẳng đứng tới đồ thị, ngang tới đường y = x), mũi tên ở vị trí 0,55 đoạn; ảnh biên dịch cho thấy mũi tên Stealth nhỏ.
- 🔴 **Rò rỉ trạng thái toàn cục:** `\xdef\olCx`, `\xdef\olCy` (557–563). Dùng trong `groupplot`/lồng nhiều hình sẽ ghi đè lẫn nhau (mỗi lệnh khởi tạo lại nhưng nếu `#2(\olCx)` tham chiếu biến người dùng cùng tên thì xung đột).
- 🟠 **Độ chính xác `pgfmath`:** số thực cố định ~5 chữ số; với ánh xạ hỗn loạn (ví dụ logistic r = 3,9) sau ~20 bước sai lệch đáng kể so với giá trị thật; với `|x| > 16383` tràn. Cần `\usetikzlibrary{fpu}` hoặc `\pgfplotsset{… fpu=true}` cho phép tính.
- 🟠 Mỗi bước phát sinh 2 lệnh `\addplot` (đọc dữ liệu rồi vẽ): 50 bước = 100 `\addplot` → biên dịch chậm. Nên gom toạ độ vào một danh sách rồi gọi một `\addplot`.
- 🟡 `#4` (số bước) phải là số nguyên, không kiểm tra.

### 4.4 Lưới tổ hợp: `\olympgrid`, `\olympgridmod`, `\olympbrick` (dòng 568–638)

**Điểm mạnh 🟢:** gốc toạ độ ở góc trên trái, hàng đánh số từ trên xuống (đúng cách người đọc bàn cờ); tuỳ chọn `chess`, `swap`, `cell`, `dark`, `light` qua `pgfkeys` có không gian tên (577–584); `\olympbrick` ghép hình chữ nhật từ ô `(r1,c1)` đến `(r2,c2)` với lề 0,08 ô tính theo đơn vị ô (đúng, tự co theo `cell`).

**Hạn chế:**

1. 🔴 **Cú pháp `r/c/màu/chữ` vỡ khi chữ chứa `/`** (594–615) **[suy luận từ mã]:** `\ol@parsecell#1/#2/#3/#4/#5\relax` — nếu ô chứa phân số `1/2` (trọng số phổ biến trong bài tổ hợp), `#4` chỉ nhận `1`, phần còn lại rơi vào `#5` và **bị bỏ lặng lẽ**. Ví dụ `2/3/-/1/2` in ra "1". Cần dấu phân cách khác (`|`, `:`) hoặc `l3keys`.
2. 🟠 **Trạng thái rò rỉ.** `\olympbrick` (634) dùng `\ol@gcell` đặt bởi lần gọi `\olympgrid`/`\olympgridmod` gần nhất (`\ol@gridsetup`, 586) — biến cục bộ theo nhóm `tikzpicture`. Hậu quả: (a) dùng `\olympbrick` trước mọi `\olympgrid` → `\ol@gcell` chưa định nghĩa; (b) hai lưới khác `cell=` trong cùng hình → `\olympbrick` dùng kích thước lưới sau. Nên gắn brick vào tên lưới.
3. 🟠 **Neo gốc cố định.** Hai lưới cạnh nhau cùng gốc (0,0) chồng lên nhau trừ khi bọc `scope[shift=…]`. Thiếu tham số `at={(x,y)}`.
4. 🟠 **`\olympgridmod` chỉ k ≤ 4** (620): `\ifcase` có 4 màu, `\else white` ⇒ k ≥ 5 các ô còn lại **trắng và nhãn vẫn in** — âm thầm sai. Và chỉ tô theo `(r+c) mod k`, không `(r−c) mod k`, `(r+2c)`, hay cặp `(r mod 2, c mod 2)` (tô 4 màu bàn cờ kinh điển).
5. 🟠 **Thiếu:** nhãn hàng/cột (a–h, 1–8), đường đi (vua, mã, xe), mũi tên giữa ô, ô khuyết, lưới không vuông, lưới lục giác/tam giác, ô chữ nhật (chiều rộng ≠ chiều cao), khung bảng `m×n` với tiêu đề.
6. 🟡 `\ifodd\numexpr\olr+\olc\relax` (606): đúng (giá trị `\olr`,`\olc` là số nguyên do `\foreach` đặt).

### 4.5 Đồ thị (lý thuyết đồ thị)

`\olympngon`/`\olympngonat` (653–659): 🟢 đặt n đỉnh đều trên đường tròn, đánh số theo chiều kim đồng hồ, kiểu `gvertex`. 🟠 Thiếu lệnh nối cạnh (`\olympedges`, `\olympcomplete`), trọng số, cạnh hướng, đồ thị hai phía tự động (kiểu `gvertex A/B` có sẵn nhưng không có macro gán), tên kiểu `gvertex`, `gedge`, `garc` quá ngắn (xem `rev-001`).

---

## 5. Tách "Gợi ý" và "Lời giải" — `\olymphint`, `\olympsol`, `\printolympguide`

### 5.1 Kiến trúc hiện tại (dòng 948–1030, 1167–1212)

- Trong `olympex`, `\olymphint{…}` và `\olympsol{…}` **không in ngay**: nội dung được `\xappto` vào `\ol@allhints` / `\ol@allsols` (958–965; bản có chế độ ở 1185–1209) cùng số bài, mức độ, nguồn đề; `\printolympguide` (1022–1030) in hai phân khu cuối tài liệu.
- Liên kết 3 chiều (hyperref): Đề → Gợi ý → Lời giải → Đề, qua `\hypertarget{olex@N}`, `\hypertarget{olhint@N}`, `\hypertarget{olsol@N}` và `\ol@link` (952) hiển thị "[Xem … (tr. N)]" với `\pageref`. 🟢 **Thiết kế UX rất tốt:** người đọc nhảy qua lại, kèm số trang cho bản in.
- Bốn chế độ `mode=full|hintsonly|problemsonly|inline` (1172–1212); `inline` đệm vào `\ol@inlbuf` và in ngay sau `olympex` bằng `\AfterEndEnvironment` (1210–1212). 🟢 Thiết kế gọn.
- `\unexpanded\expandafter{\ol@exsrc}` (959): kỹ thuật chốt giá trị `\ol@exsrc` rồi giữ nguyên dạng; 🟢 đúng.

### 5.2 Lỗi nghiêm trọng đã tái hiện

#### 🔴 L1. Nhãn và neo trùng khi có nhiều khối bài tập **[đã kiểm chứng]**

`\newcounter{olex}` (877) **không** có đối số `[section]`; `\olympexercises` (913) chỉ `\setcounter{olex}{0}`. Do đó mỗi khối bài tập đều bắt đầu lại từ 1, trong khi neo là `olex@\theolex`, `olhint@\theolex`, `olsol@\theolex` (987, 1004, 1012) — **không chứa mục/chuyên đề**.

Bản thử gồm hai mục, mỗi mục một `\olympexercises` với một bài (log `e.log`):

```
LaTeX Warning: Label `olex@1' multiply defined.
LaTeX Warning: Label `olsol@1' multiply defined.
LaTeX Warning: There were multiply-defined labels.
```

Hậu quả: trong chuyên khảo nhiều chương, mọi liên kết "Xem Lời giải" của bài 1 các chương đều trỏ về **cùng một đích** (bài 1 của chương cuối hoặc đầu), `\pageref` trả sai trang; trong văn bản, hai lời giải mang cùng tiêu đề "Lời giải Bài tập 1" không phân biệt chương. *Chỉ gói với một khối bài tập duy nhất mới an toàn.*

**Sửa:** đánh số `\theolex` theo `\thesection.\arabic{olex}` hoặc tạo `olex@\thesection.\theolex`; bộ đếm `\newcounter{olex}[section]`.

#### 🔴 L2. Số phương trình/bộ đếm trong lời giải sai ngữ cảnh **[đã kiểm chứng]**

Do nội dung lời giải được lưu **chưa khai triển** và chỉ được typeset ở `\printolympguide` (cuối tài liệu), mọi bộ đếm tham chiếu bởi nội dung lấy giá trị **ở thời điểm in**. Bản thử: lời giải bài thuộc Mục 1 có phương trình `x=1`, lời giải bài thuộc Mục 2 có `y=2`. Kết quả in ra:

```
Lời giải. Lg A:   (2.1)   x=1
Lời giải. Lg B:   (2.2)   y=2
```

Cả hai đều mang số mục **2** (mục cuối tại thời điểm in), dù Lời giải A thuộc Mục 1; `\eqref{eqA}` trả "(2.1)". Hậu quả: (i) số phương trình trong lời giải sai chương, có thể trùng nhau; (ii) `\ref` đến định lý/khẳng định định nghĩa trong lời giải mang ngữ cảnh sai; (iii) `\thesection` trong chuỗi nội dung đổi theo vị trí in.

Dòng 1018 và 1343 chỉ đặt lại `claim` và `olfeq`; **không** đặt lại `section`, `equation`, `olthm`.

**Sửa:** ghi vào `.aux`/tệp ngoài lượt đầu rồi nạp lại (cách `answers`/`exam`), hoặc lưu thêm ảnh chụp bộ đếm (`\thesection`, `\value{equation}`) khi gọi `\olympsol` và đặt lại khi in.

### 5.3 Các hạn chế khác

| # | Mức | Vấn đề | Dòng |
|---|---|---|---|
| H1 | 🟠 | **Không thể dùng nội dung "nhạy catcode"** trong `\olymphint`/`\olympsol`: `\verb`, `lstlisting`, `minted` bên trong đối số không hoạt động (đối số bị token hoá một lần rồi lưu) | 956–966 |
| H2 | 🟠 | **Không in theo chương.** `\printolympguide` in toàn bộ bộ đệm tích luỹ, không có `\printolympguide[section]` hay đặt lại; chuyên khảo thường cần "Gợi ý & Lời giải" cuối từng chương | 1022–1030 |
| H3 | 🟠 | **Không in trước vị trí khai báo.** Muốn in lời giải ở phụ lục *trước* khi định nghĩa bài toán (hoặc trong tập riêng), không được; cần cơ chế `.aux` | 949 |
| H4 | 🟠 | **Gọi hai lần** `\printolympguide` in trùng và trùng nhãn | 1022 |
| H5 | 🟡 | `\olymphint` gọi ngoài `olympex` dùng `\theolex` và `\ol@exlevel` cũ/rỗng; không kiểm tra ngữ cảnh | 956 |
| H6 | 🟡 | `\xappto` copy toàn bộ bộ đệm mỗi lần nối: độ phức tạp O(n²) theo số bài; ổn với vài trăm bài nhưng dễ chạm giới hạn bộ nhớ TeX khi mỗi lời giải dài | 958, 964 |
| H7 | 🟡 | `\ol@exlinks` (969–971) dùng `\ifx\ol@hashint\@empty` lồng 2–3 tầng, khó đọc; dùng cờ boolean | 969–977 |
| H8 | 🟡 | Tiêu đề lời giải trong chế độ không có `\ol@exsrc` chỉ có số bài; không thể phân biệt hai chương (xem L1) | 1014 |
| H9 | 🟡 | `\hypertarget{olex@N}{}` đặt **trong** hộp `tcolorbox` (987) sau `\tcolorbox[...]`: hoạt động nhưng neo trong hộp ngắt trang có thể trỏ lệch dòng đầu hộp | 987 |
| H10 | 🟡 | `\olympex` ở BW (dòng 1336–1345) lặp lại logic `\ol@solitem`: dễ lệch | 1336 |

### 5.4 Đánh giá độ "vững" của siêu liên kết

- 🟢 Dùng đúng `\hypertarget`/`\hyperlink` thay vì `\ref` thuần, kèm `\pageref`; `plainpages=false` (1039) tránh trùng tên trang giữa số La Mã/Ả Rập; `bookmarksnumbered`.
- 🔴 Nhưng **độ vững bằng 0 khi có nhiều khối bài tập** (L1) và **tham chiếu chéo sai chương** khi lời giải có `\label` (L2).
- 🟠 Không có kiểm tra "bài có gợi ý nhưng không có lời giải" (và ngược lại) ngoài logic `\ifcsname ol@hassol@#1` (1007) – và **chính khoá này cũng trùng** giữa các khối (L1).

---

## 6. Danh sách phát hiện (tổng hợp)

| # | Mức | Dòng | Phát hiện | Trạng thái |
|---|---|---|---|---|
| D1 | 🔴 | 877, 913, 987, 1004, 1012 | Neo/nhãn `olex@N`, `olsol@N`, `olhint@N` trùng giữa các khối bài tập | **Đã kiểm chứng** |
| D2 | 🔴 | 958–965, 1018, 1022 | Số phương trình/`\ref` trong lời giải theo ngữ cảnh cuối tài liệu | **Đã kiểm chứng** |
| D3 | 🔴 | 594–615 | Ô lưới chứa `/` bị cắt lặng lẽ | Suy luận |
| D4 | 🔴 | 462–468 | Không chặn suy biến tam giác thẳng hàng | Suy luận |
| D5 | 🔴 | 557–563 | `\xdef\olCx/\olCy` toàn cục | Đọc mã |
| D6 | 🟠 | 443–446 | `olymplabel` ghi đè tuỳ chỉnh nhãn; chấm cứng 0,8 pt | Đọc mã |
| D7 | 🟠 | 449–459 | Góc phụ thuộc chiều (ra góc phản xạ nếu nhập ngược) | Đọc mã |
| D8 | 🟠 | 620 | `\olympgridmod` k ≥ 5 âm thầm trắng | Đọc mã |
| D9 | 🟠 | 634 | `\olympbrick` dùng `\ol@gcell` rò rỉ | Đọc mã |
| D10 | 🟠 | 516 | `compat=newest` | Đọc mã |
| D11 | 🟠 | 780 | `\theolfeq` không duy nhất giữa các bài | Đọc mã |
| D12 | 🟠 | 785–795 | `feqlist` không xuống dòng, không ngắt trang | Suy luận |
| D13 | 🟠 | 414 | `\radaxis` = `rad` (trùng `rad(n)`) | Đọc mã |
| D14 | 🟡 | 411 | `\legendre` cỡ chữ inline | Quan sát ảnh |
| D15 | 🟡 | 410 | `\vp` không nhận đối số, `[` dễ nhầm | Đọc mã |

*Tiếp theo:* `rev-004` — tổng hợp thành lộ trình nâng cấp có thứ tự ưu tiên.

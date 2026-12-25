# Design 002: Kiến trúc & Đặc tả Tuyệt đối Thư viện `TeX-Style` (`tsbook` v2)

> **Ngày:** 2026-12-25 · **Phiên bản đặc tả:** 2.0-FINAL (Bản Khép Kín Tuyệt Đối)
> **Trạng thái:** Chuẩn Kiến trúc Bất biến — dùng trực tiếp để thi công [`plan-012`](../plans/plan-012_tex-style-rebuild.md) không cần hỏi lại bất kỳ quyết định kỹ thuật nào.
> **Phạm vi:** Toàn bộ `TeX Packages/TeX-Style Packages/Library/` (`core/`, 15 `styles/*`, `tools/`), giao thức cộng sinh với [`TeX-Compute Library`](design-001_tex-compute-library.md) (`tccore` + 9 gói `fast*`), và giao thức tốc độ cao với `TeX Editor` (`fasttex-daemon`).
> **Căn cứ:** [ADR-001](adr-001_tex-style-rebuild.md), [Kiểm kê 712 thành phần cũ](component-inventory.md), [Design-001 (`TeX-Compute`)](design-001_tex-compute-library.md), [Review-003](../reviews/review-003_tex-style-packages.md), [Review-011](../reviews/review-011_style-p6.md).

---

## Lời mở đầu: Tuyên ngôn Kiến trúc

Một hệ thống chế bản và xuất bản sách khoa học vĩ đại chỉ xuất hiện khi hợp nhất được hai cực:

1. **Sự tinh khiết tuyệt đối của Nghệ thuật Sách:** Người tác giả chỉ viết *ý niệm* — chương, định lý, chứng minh, ví dụ, chiến lược, bài toán, hình vẽ, đề thi — bằng một ngôn ngữ ngữ nghĩa duy nhất, trong vắt, không lẫn một mã màu, một con số milimét hay một lệnh trang trí nào. Chỉ cần đổi **đúng một từ** ở dòng đầu tài liệu (`style=calculus-modern` → `style=olympiad-contest` hay `style=cornell`), toàn bộ cuốn sách 600 trang lập tức tái sinh trong một diện mạo thị giác hoàn toàn mới ở đẳng cấp nhà xuất bản quốc tế: không vỡ một dòng, không gãy một tham chiếu, và mọi hình vẽ từ `TeX-Compute` tự động ăn khớp màu sắc, phông chữ, độ dày nét như được vẽ tay bởi cùng một họa sĩ chế bản.
2. **Sự tàn nhẫn của Vật lý Nguyên lý Gốc:** *Bộ phận tốt nhất là bộ phận không tồn tại.* Thế hệ `TeX-Style` cũ chậm và dễ hỏng không phải vì TeX chậm, mà vì mỗi hộp văn bản gánh cả bộ máy `tcolorbox` + `TikZ`, mỗi đầu trang gọi `tikz[remember picture,overlay]`, mỗi tiêu đề đi qua `titlesec` cũ kỹ làm gãy cấu trúc PDF gắn thẻ. Khi xóa bỏ hoàn toàn các tầng trung gian thập niên 1990–2000 và vẽ mọi khung, góc bo Bézier, thanh màu, tab chương, lưới chấm, mã QR bằng **toán tử đồ họa vector PDF gốc (`pdf_literal` & PDF Form XObject) ngay trên cây nút (node tree) của LuaTeX**, tốc độ dựng trang tăng **20–100 lần**, còn tuổi thọ hệ thống kéo dài hàng thập kỷ vì chỉ đứng trên chuẩn ISO 32000 (PDF), Unicode, OpenType và hạt nhân `expl3` + LuaTeX.

**Quy ước đọc đặc tả:**
- **PHẢI** và **CẤM** là luật cứng. Mỗi luật có mã duy nhất (ví dụ `U2`, `F5`) ánh xạ 1–1 tới hàm kiểm tự động `rule_<mã>` trong `tools/tscheck.py`.
- Mọi tên tệp, tên lệnh, tên khóa, tên token, công thức màu và toán tử PDF trong tài liệu này là **chính xác tuyệt đối**, không phải gợi ý. Chỗ nào là ví dụ minh họa đều ghi rõ chữ *"Ví dụ"*.
- Thứ tự ưu tiên bất khả xâm phạm khi có xung đột: **Đúng ngữ nghĩa & Chuẩn xuất bản → Bền vững dài hạn → Dự đoán được → Nhanh như ánh sáng → Gọn**.

---

## 1. Tám Mục tiêu Vật lý Đo được (`G1–G8`)

| Mã | Mục tiêu | Ngưỡng cứng bắt buộc | Máy kiểm |
| :--- | :--- | :--- | :--- |
| **G1** | **Bất biến bản thảo** | Cùng một tệp `conformance.tex` (dùng đủ 38 thành phần) biên dịch thành công trên **15/15 style × 4 chế độ** (`60/60` bản dựng) mà không sửa một ký tự nào trong thân tài liệu | `tscheck.py matrix` |
| **G2** | **Tốc độ nạp lạnh** | `lualatex` nạp `\documentclass[style=<tên>]{tsbook}` trên tài liệu rỗng **≤ 0,25 s** (lạnh) và **≤ 0,06 s** (qua `tsbook.fmt`) | `tsbench.py load` |
| **G3** | **Thông lượng dựng sách** | Sách chuẩn 100 trang (300 hộp sư phạm, 100 công thức toán, 40 hình/bảng) dựng lạnh **≤ 1,50 s** (**≥ 65 trang/giây**); qua `tsbook.fmt` đạt **≥ 200 trang/giây** | `tsbench.py throughput` |
| **G4** | **Phản hồi tức thời** | Biên dịch vi phân 1 khối (`\TSFocusOnly`) trong `fasttex-daemon` đạt **≤ 50 ms**; hồi quy tốc độ giữa hai commit không vượt `10%` và `0,05 s` | `tsbench.py live` |
| **G5** | **Sạch log tuyệt đối** | **0 lỗi, 0 cảnh báo** font/hyperref/rerun, **0 `Overfull \hbox` > 0,5 pt**, **0 `Underfull \vbox` có `badness = 10000`** trên mọi test và showcase | `tscheck.py logs` |
| **G6** | **Cộng sinh Compute** | 100% hình vẽ của 9 gói `fast*` (`TeX-Compute Library`) đặt trong `tsbook` tự động đổi màu, phông, nét và chiều rộng theo style + chế độ `color`/`gray`/`dark` với **0 dòng cấu hình thủ công** | `tscheck.py compute` |
| **G7** | **Tiếp cận & PDF/UA-2** | **15/15 style** biên dịch sạch với `\DocumentMetadata{lang=vi, pdfstandard=ua-2, tagging=on}` (0 lỗi `tagpdf`); tương phản chữ/nền đạt **≥ 4,5:1** (chữ thường) và **≥ 3,0:1** (tiêu đề ≥ 18pt / đồ họa) ở cả 4 chế độ | `tscheck.py a11y` |
| **G8** | **Chống hồi quy thị giác** | 100% trang của `conformance.tex` và `showcase.tex` khớp băm `figures.md5`, không có trang trắng vô ý (`≥ 0,2%` điểm ảnh khác nền), đổi theme thử nghiệm làm đổi `≥ 1,0%` điểm ảnh | `tsvisual.py` |

---

## 2. Mười Định luật Tiên đề (`Đ1–Đ10`)

Khi gặp bất kỳ tình huống biên nào, dùng đúng mười định luật này để suy diễn:

| # | Định luật | Hệ quả kỹ thuật bắt buộc |
| :---: | :--- | :--- |
| **Đ1** | **Một nguồn khai báo duy nhất.** Cái gì biểu diễn được bằng dữ liệu có kiểu thì CẤM viết bằng mã lệnh. | `tokens.toml`, `keys.toml`, `components.toml` và `styles/<tên>/style.toml` là nguồn sự thật duy nhất. **15/15 style sinh 100% từ `style.toml` qua `tsgen.py`, 0 dòng mã TeX viết tay trong từng style.** |
| **Đ2** | **Nội dung mù hình thức.** Bản thảo chỉ nói *cái gì*, tuyệt đối không nói *trông thế nào*. | Thân sách chỉ dùng 38 thành phần `\Book...` / `Book...`. Cấm màu sắc, số đo, nhảy trang thủ công hay lệnh riêng của từng style trong bản thảo. |
| **Đ3** | **Không tầng trung gian LaTeX2e cũ.** Không xây lâu đài trên nền cát của các gói trang trí cũ kỹ. | Xóa bỏ vĩnh viễn `tcolorbox`, `tikz[remember picture,overlay]`, `titlesec`, `fancyhdr`, `emptypage`, `zref-savepos`, `qrcode`, `kvoptions`, `etoolbox` khỏi toàn bộ thư viện. |
| **Đ4** | **Đồ họa chế bản là toán tử PDF gốc.** Khung hộp, góc bo, thanh nhấn, tab chương, lưới chấm, mã QR là hình học 2D sơ cấp của PDF. | `tsframe.lua`, `tspage.lua`, `tsqrcode.lua` phát trực tiếp toán tử PDF (`q rg RG w m l c re h f S B Q`) và tái sử dụng PDF Form XObject (`/TSFm<N> Do`). |
| **Đ5** | **Một động cơ, một kho phông đóng.** Chỉ chạy trên **LuaLaTeX** với kho phông OpenType tự do có sẵn trong TeX Live đã kiểm định đủ dấu tiếng Việt. | Không tồn tại nhánh rẽ engine; nạp phông trực tiếp bằng tên tệp `.otf` chính xác, 0 quét phông hệ điều hành. |
| **Đ6** | **Giao dịch ngữ nghĩa cô lập.** Mỗi lệnh và môi trường mở một phạm vi giao dịch riêng, kiểm khóa nghiêm ngặt và tự hoàn nguyên khi đóng. | Khóa chỉ hợp lệ đúng trên thành phần khai báo nó; hộp con lồng bên trong không bao giờ làm bẩn biến của hộp cha. |
| **Đ7** | **Một vũ trụ Token xuyên suốt Style & Compute.** Trang sách và hình vẽ toán học chia sẻ chung một nguồn màu, nét và phông chữ. | `tscore-tokens` tự động sinh và kích hoạt theme `tsbook-active` trong `tccore`, cập nhật tức thì cả khi xoay màu theo chương (`chapter_cycle`). |
| **Đ8** | **Hội tụ tất định tối đa 2 lượt.** Không bao giờ cần lượt chạy thứ 3 hay để lại hàng chục tệp rác. | Toàn bộ trạng thái liên trang (mục lục, tham chiếu, lời giải dồn cuối, tổng điểm đề thi) nằm trong đúng một tệp `<jobname>.tsstate.lua` có băm SHA-256 kiểm hội tụ. |
| **Đ9** | **Máy kiểm 100%, không tin trí nhớ người.** Mọi luật đều được kiểm tĩnh dưới 1,5 giây hoặc kiểm động trên CI. | Không có `\ExplSyntaxOff`, không có ngoại lệ ngầm, không có `.tlg` chứa lỗi `!`. |
| **Đ10** | **Nhỏ, phẳng, đồng dạng.** Tệp `.dtx` ≤ 500 dòng mã, tệp `.lua` ≤ 400 dòng, hàm ≤ 50 dòng, dòng ≤ 88 cột, mỗi thẻ thi công chỉ chạm 1 mô-đun hoặc 1 style. | Một agent nhỏ (`Haiku`, `Hydrogen`, `Flash`) đọc trọn ngữ cảnh trong một lượt và cho kết quả ngang ngửa model lớn nhất. |

---

## 3. Giải phẫu Nguyên lý Gốc: Đối chiếu Vật lý Thế hệ Cũ và Thế hệ Mới

| Bài toán chế bản | Cách làm cũ (LaTeX2e / `TSS` sơ khởi) | Chi phí vật lý & Lỗi hệ thống | Cơ chế Nguyên lý gốc (`Design 002`) | Độ phức tạp & Tốc độ mới |
| :--- | :--- | :--- | :--- | :--- |
| **300 hộp sư phạm ngắt trang** | `tcolorbox[enhanced, breakable]` gọi động cơ skin `pgf`/`tikz` ở mỗi mảnh hộp | Hàng trăm nghìn lượt mở rộng macro PGF; lệch móc `tagpdf` (`56` mở / `54` đóng ở `cornell`) | Luồng dọc gốc TeX + thuộc tính nút `ts_frame_attr` + quét bao hình trong `tsframe.lua` → chèn 1 `pdf_literal` (~180 byte) | **$O(N_{\text{nút}})$ trong C/Lua (~15 µs/trang)** · Nhanh hơn **50×** · Giữ nguyên 100% `tagpdf` & `\footnote` |
| **Thanh màu mép giấy, tab chương, lưới chấm** | `\begin{tikzpicture}[remember picture,overlay]` trong `fancyhdr` mỗi trang | Ghi hàng trăm dòng `pgfsyspdfmark` vào `.aux`; khởi động máy tính PGF mỗi trang | Biên dịch 1 lần thành **PDF Form XObject** trong `tspage.lua`; mỗi trang chỉ gọi `/TSFm<k> Do` ở `shipout/background` | **~0,02 ms/trang** · 0 ghi `.aux` · Giảm 40% dung lượng PDF |
| **Tiêu đề Phần, Chương, Mục** | `titlesec` (`\titleformat`, `\titleclass`) trong `\ExplSyntaxOff` | Vỡ biên dịch khi bật `\DocumentMetadata` (`highschool-vn` lỗi `\titleclass`) | Đại số hộp `l3coffins` thuần `expl3` + móc cấu trúc nhân LaTeX (`tagstructbegin`) | **Tương thích 100% PDF/UA-2** · Căn chỉnh chính xác tới `0,01 pt` |
| **Chống đè ghi chú lề** | `zref-savepos` + `zref-abspage` qua nhiều lượt `.aux` | Tốn 3–4 lượt biên dịch mới hết chồng lấn chữ | Giải bài toán quy hoạch tuyến tính 1 chiều ngay trong `pre_output_filter` của `tsmargin.lua` | **Hội tụ ngay lượt chạy thứ nhất (~12 µs/trang)** |
| **Sinh mã QR trong sách** | Gói `qrcode.sty` tính đa thức Reed–Solomon bằng macro TeX | ~120–300 ms cho mỗi mã QR; sinh hàng nghìn nút `\rule` rời rạc | `tsqrcode.lua` tính trên $\mathrm{GF}(2^8)$ trong Lua và gộp các ô ngang liên tiếp thành 1 đường dẫn vector PDF duy nhất | **< 0,15 ms/mã QR** (nhanh hơn **1.000×**) |
| **Định nghĩa 15 Style** | 15 tệp `.sty` viết tay ~1.400 dòng trộn `\tcbset`, `\fancyhf`, màu tự đặt | Màu tự đặt lọt lưới kiểm WCAG và hỏng khi sang `gray`/`dark` | 15 tệp `style.toml` khai báo thuần dữ liệu → `tsgen.py` kiểm WCAG tĩnh 4 chế độ rồi sinh toàn bộ `.dtx` | **100% đồng bộ** · Sửa lõi 1 chỗ nâng cấp tức thì cả 15 style |

---

## 4. Kiến trúc Phân tầng & Đồ thị Phụ thuộc Chính xác (`A1–A7`)

### 4.1 Bốn Tầng Thực thi

```text
  Tác giả (.tex) ──► \documentclass[style=..., compute={...}]{tsbook} + 38 thành phần \Book... / Book...
         │
  ┌──────▼───────────────────────────────────────────────────────────────────────────────────┐
  │ T1 · Vỏ Ngôn ngữ & Hợp đồng Giao dịch (SINH 100% bởi tsgen.py)                           │
  │      tsbook.dtx · tscore-api.dtx · tscore-msg.dtx                                        │
  │      Kiểm engine LuaTeX → Mở giao dịch thành phần → Kiểm khóa riêng → Gắn thẻ PDF/UA-2  │
  ├──────────────────────────────────────────────────────────────────────────────────────────┤
  │ T2 · Bản Thiết kế Style (SINH 100% từ styles/<tên>/style.toml)                           │
  │      tsstyle-<tên>.dtx: Gán thanh ghi Token · Chọn Font Preset · Chọn Archetype          │
  ├──────────────────────────────────────────────────────────────────────────────────────────┤
  │ T3 · Hạt nhân Chế bản tscore (expl3 thuần khiết, 0 \ExplSyntaxOff)                       │
  │      tokens · fonts · lang · layout · page · headings · frame · blocks ·                 │
  │      exercises · margin · floats · nav · a11y · compute                                  │
  ├──────────────────────────────────────────────────────────────────────────────────────────┤
  │ T4 · Động cơ Vật lý Lua-PDF & Cầu nối tccore                                             │
  │      tsstate.lua · tsframe.lua · tspage.lua · tsmargin.lua · tsqrcode.lua  ◀──▶  tccore  │
  └──────────────────────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Thứ tự Nạp Tuyệt đối (`L0 → L5`)

Mỗi mô-đun chỉ được phép gọi các mô-đun có chỉ số lớp nhỏ hơn hoặc đứng trước nó trong cùng lớp:

| Lớp | Mô-đun theo đúng thứ tự nạp | Trách nhiệm duy nhất | Phụ thuộc ngoài được phép |
| :---: | :--- | :--- | :--- |
| **L0** | `tsbook.cls` *(sinh từ `tsbook.dtx`)* | Kiểm LuaTeX, đọc tùy chọn lớp, nạp lớp cơ sở `book`, điều phối `L1→L5`, hỗ trợ `\TSApplyOptions` cho `.fmt` | `book.cls` (nhân LaTeX) |
| **L1** | `tscore-msg` → `tscore-tokens` → `tscore-api` *(đều sinh)* | Hệ thông báo lỗi song ngữ; thanh ghi token & biến đổi màu OKLab/CMYK; vỏ giao dịch 38 thành phần | `xcolor` (chỉ ở tầng đăng ký tên màu cho công thức toán) |
| **L2** | `tscore-lang` → `tscore-fonts` | Từ điển nhãn sư phạm `vi`/`en`; nạp phông OpenType `.otf` theo tên tệp, phông toán Unicode, `microtype` | `amsmath`, `fontspec`, `unicode-math`, `luatexbase` |
| **L3** | `tscore-layout` → `tscore-page` → `tscore-frame` | Hình học khổ giấy, lưới baseline, bleed/crop; đầu/chân trang & XObject nền (`tspage.lua`); động cơ khung ngắt trang (`tsframe.lua`) và kho `tsstate.lua` | Không gói ngoài (thuần `expl3` + Lua) |
| **L4** | `tscore-headings` → `tscore-blocks` → `tscore-exercises` → `tscore-margin` → `tscore-floats` → `tscore-nav` | 6 khuôn chương/mục (`l3coffins`); hộp lý thuyết; bài tập/đề thi/gom đáp án; ghi chú lề (`tsmargin.lua`) & Cornell; hình/bảng/`\BookBeside`/QR (`tsqrcode.lua`); bìa/mục lục/chỉ mục | `graphicx` (chỉ để đọc ảnh điểm ảnh/PDF của người dùng) |
| **L5** | `tsstyle-<tên>` → `tscore-a11y` → `tscore-compute` | Áp dụng cấu hình của style đã chọn; khóa kiểm tương phản WCAG, XMP, bookmark & PDF/UA-2 (`hyperref` chuẩn kernel); nạp lười `tccore`/`fast*` nếu có `compute=...` | `hyperref` / `bookmark` (nạp cuối), `tccore` + `fast*` (chỉ khi `compute` khác rỗng) |

| Mã | Luật Kiến trúc | Máy kiểm |
| :--- | :--- | :--- |
| **A1** | Phụ thuộc một chiều nghiêm ngặt theo thứ tự `L0 → L1 → L2 → L3 → L4 → L5`; mô-đun đứng trước CẤM gọi hàm hay đọc biến của mô-đun đứng sau; hai style CẤM gọi nhau. | `tscheck.py` (`rule_A1`) |
| **A2** | Điểm vào duy nhất của tài liệu là `\documentclass[...]{tsbook}`. Không tồn tại bất kỳ lớp `.cls` nào khác trong toàn thư viện. | `tscheck.py` (`rule_A2`) |
| **A3** | **Danh sách gói bị cấm tuyệt đối** trong toàn bộ `core/` và `styles/`: `tcolorbox`, `tikz`, `pgf`, `pgfplots`, `titlesec`, `titletoc`, `fancyhdr`, `emptypage`, `mdframed`, `framed`, `environ`, `etoolbox`, `kvoptions`, `xkeyval`, `keyval`, `zref-savepos`, `zref-abspage`, `qrcode`, `caption`, `subcaption`, `wrapfig`, `multicol` (chia cột ngắn dùng hộp/coffin nội bộ hoặc luồng chuẩn). | `tscheck.py` (`rule_A3`) |
| **A4** | CẤM cài đặt bất kỳ thuật toán giải toán, số hữu tỉ, ma trận, đạo hàm, thống kê hay vẽ đồ thị toán học nào trong `TeX-Style`. | `tscheck.py` (`rule_A4`) |
| **A5** | **100% `\ExplSyntaxOn`:** CẤM xuất hiện `\ExplSyntaxOff`, `\def`, `\edef`, `\xdef`, `\gdef`, `\let`, `\newcommand`, `\renewcommand`, `\providecommand`, `\@ifnextchar` trong mọi tệp `.dtx`. | `tscheck.py` (`rule_A5`) |
| **A6** | CẤM gọi biến hoặc hàm nội bộ (`\__ts_*`, `\l__ts_*`, `\g__ts_*`) xuyên qua ranh giới hai tệp `.dtx` khác nhau; giao tiếp giữa các mô-đun trong `core/` chỉ đi qua hàm công khai tầng 3 `\ts_<mô-đun>_<hành-động>:<chữ-ký>`. | `tscheck.py` (`rule_A6`) |
| **A7** | Mỗi tệp `.dtx` PHẢI khai báo tiền tố module `expl3` riêng qua dòng `%<@@=ts_<mô-đun>>` ngay sau `%<*code>` để mọi biến nội bộ `\l_@@_...` hoàn toàn cô lập. | `tscheck.py` (`rule_A7`) |

---

## 5. Cây Thư mục Chính xác & Quy ước Cài Phẳng (`S1–S8`)

```text
TeX Packages/TeX-Style Packages/Library/
├── AGENTS.md  README.md  LICENSE  VERSION          # VERSION: "2.0.0 2026-12-25"
├── tokens.toml                                     # Từ điển toàn bộ Token thiết kế + cặp kiểm tương phản
├── keys.toml                                       # Từ điển toàn bộ Khóa người dùng & Tùy chọn lớp
├── components.toml                                 # Hợp đồng chính xác của 38 thành phần tác giả
├── fonts.toml                                      # Kho phông OpenType đóng đã xác minh trên TeX Live
├── build-common.lua                                # Cấu hình l3build chung (checkengines = {"luatex"})
├── bench/
│   └── baseline.json                               # Mốc tốc độ G2, G3, G4 trên CI
├── tools/
│   ├── tsrun.py                                    # Chạy LuaLaTeX cô lập, quản lý TEXINPUTS, đọc log
│   ├── tsgen.py                                    # Sinh .dtx, conformance.tex, contract-*.lvt, schema JSON
│   ├── tscheck.py                                  # Kiểm toàn bộ 106 mã luật (chế độ fast & full)
│   ├── tsbench.py                                  # Đo G2 (load), G3 (100 trang), G4 (live-block ≤ 50ms)
│   ├── tsvisual.py                                 # Render PPM/PNG (pdftoppm), kiểm trang trống, theme, MD5
│   ├── templates/                                  # Khuôn sinh mã .dtx, test hợp đồng, tài liệu
│   └── tests/                                      # Unittest Python cho mọi công cụ trong tools/
├── core/
│   ├── package.toml  build.lua  README.md  CHANGELOG.md
│   ├── src/
│   │   ├── tsbook.dtx                       SINH   Sinh tsbook.cls
│   │   ├── tscore-msg.dtx                   SINH   Sinh tscore-msg.sty
│   │   ├── tscore-tokens.dtx                SINH   Sinh tscore-tokens.sty
│   │   ├── tscore-api.dtx                   SINH   Sinh tscore-api.sty
│   │   ├── tscore-lang.dtx                  VIẾT   Sinh tscore-lang.sty
│   │   ├── tscore-fonts.dtx                 VIẾT   Sinh tscore-fonts.sty
│   │   ├── tscore-layout.dtx                VIẾT   Sinh tscore-layout.sty
│   │   ├── tscore-page.dtx                  VIẾT   Sinh tscore-page.sty
│   │   ├── tscore-frame.dtx                 VIẾT   Sinh tscore-frame.sty
│   │   ├── tscore-headings.dtx              VIẾT   Sinh tscore-headings.sty
│   │   ├── tscore-blocks.dtx                VIẾT   Sinh tscore-blocks.sty
│   │   ├── tscore-exercises.dtx             VIẾT   Sinh tscore-exercises.sty
│   │   ├── tscore-margin.dtx                VIẾT   Sinh tscore-margin.sty
│   │   ├── tscore-floats.dtx                VIẾT   Sinh tscore-floats.sty
│   │   ├── tscore-nav.dtx                   VIẾT   Sinh tscore-nav.sty
│   │   ├── tscore-a11y.dtx                  VIẾT   Sinh tscore-a11y.sty
│   │   ├── tscore-compute.dtx               VIẾT   Sinh tscore-compute.sty
│   │   └── lua/
│   │       ├── tscolor.lua                  VIẾT   Biến đổi màu sRGB ↔ OKLab ↔ CMYK & đo WCAG 2.2
│   │       ├── tsstate.lua                  VIẾT   Kho trạng thái hội tụ 2 lượt (<job>.tsstate.lua)
│   │       ├── tsframe.lua                  VIẾT   Động cơ khung ngắt trang & icon vector PDF gốc
│   │       ├── tspage.lua                   VIẾT   Động cơ PDF Form XObject cho đầu/chân trang, tab, lưới, crop
│   │       ├── tsmargin.lua                 VIẾT   Bộ giải chống va chạm ghi chú lề trong 1 lượt
│   │       └── tsqrcode.lua                 VIẾT   Bộ sinh mã QR vector PDF thuần Lua trên GF(2^8)
│   ├── testfiles/
│   │   ├── contract-*.lvt, .tlg             SINH   Test hợp đồng cấp hạt nhân
│   │   └── <module>-NN.lvt, .tlg            VIẾT   Test đơn vị cho từng mô-đun tscore-*
│   └── bench/
│       ├── load.tex  live-block.tex         SINH
│       └── book-100p.tex                    VIẾT   Sách chuẩn 100 trang đo thông lượng G3
└── styles/
    └── <style-name>/                               # 15 thư mục: plain + 14 style xuất bản
        ├── style.toml                       VIẾT   Định nghĩa khai báo 100% thiết kế của style
        ├── build.lua                        SINH   Cấu hình l3build của style
        ├── README.md  CHANGELOG.md          VIẾT   Hồ sơ và lịch sử số đo G1–G8 của style
        ├── src/
        │   └── tsstyle-<style-name>.dtx     SINH   Sinh 100% từ style.toml (0 tệp TeX viết tay!)
        ├── examples/
        │   ├── conformance.tex              SINH   Bài kiểm tra bất biến đủ 38 thành phần
        │   └── showcase.tex                 VIẾT   Ấn phẩm mẫu chuẩn sư phạm nguyên bản của style
        └── testfiles/
            ├── contract-load-01.lvt, .tlg   SINH   Kiểm nạp sạch, kiểm khóa, kiểm đồng bộ tccore
            ├── contract-modes-01.lvt, .tlg  SINH   Kiểm 4 chế độ màu & 5 chế độ lời giải
            └── figures.md5                  BLESS  Băm MD5 các trang của conformance & showcase
```

| Mã | Luật Cấu trúc & Tệp | Máy kiểm |
| :--- | :--- | :--- |
| **S1** | Cây thư mục PHẢI khớp chính xác sơ đồ trên; CẤM có thêm thư mục hay tệp lạ (ngoại trừ `build/` tạm thời đã nằm trong `.gitignore`). | `tscheck.py` (`rule_S1`) |
| **S2** | Mọi tệp đánh dấu `SINH` có dòng đầu `% Generated by tools/tsgen.py. Do not edit.` và CẤM sửa tay; `tsgen.py --check` thoát mã `0`. | `tscheck.py` (`rule_S2`) |
| **S3** | CẤM commit các tệp kết xuất `.cls`, `.sty`, `.code.tex`, `.pdf`, `.png`, `.ppm`, `.aux`, `.log`, `.tsstate.lua`, `.fmt`, `.zip` vào Git. | `tscheck.py` (`rule_S3`) |
| **S4** | Mọi tên tệp runtime sau khi unpack (`tsbook.cls`, `tscore-*.sty`, `tsstyle-*.sty`, `ts*.lua`) là duy nhất toàn cục trên cả monorepo (`TeX-Style` + `TeX-Compute`) để chép phẳng vào `~/.fasttex/packages/`. | `tscheck.py` (`rule_S4`) |
| **S5** | Mỗi tệp `.dtx` viết tay ≤ 500 dòng mã (không tính dòng `%`), mỗi tệp `.lua` ≤ 400 dòng, mỗi hàm `expl3` hoặc `function` Lua ≤ 50 dòng, mỗi dòng mã ≤ 88 ký tự. | `tscheck.py` (`rule_S5`) |
| **S6** | Trong `styles/<tên>/src/` CHỈ có duy nhất tệp sinh `tsstyle-<tên>.dtx`. Mọi nhu cầu trình bày của 15 style đều phải được hỗ trợ bằng nguyên mẫu chuẩn trong `core/`. | `tscheck.py` (`rule_S6`) |
| **S7** | Mọi tệp Lua nằm trong `core/src/lua/` được `build-common.lua` chép phẳng khi unpack, nạp qua `kpse.find_file("ts<tên>.lua", "tex")` đúng một lần và trả về bảng cục bộ, không ghi biến toàn cục ngoài `tsbook` duy nhất. | `tscheck.py` (`rule_S7`) |
| **S8** | Tệp `VERSION` ở gốc thư viện có định dạng `<Major>.<Minor>.<Patch> <YYYY-MM-DD>`; mọi gói con dùng đúng phiên bản này. | `tscheck.py` (`rule_S8`) |

---

## 6. Ngữ pháp Chính thức & Hợp đồng Tuyệt đối của 38 Thành phần (`U1–U10`)

### 6.1 Ngữ pháp EBNF Chính xác

```ebnf
document_class ::= "\documentclass" [ "[" kv_list "]" ] "{tsbook}" ;
author_call    ::= cmd_zero | cmd_one | cmd_two | env_block ;
cmd_zero       ::= "\" ("BookSetup" | "BookCover" | "BookTitlePage" | "BookBackCover"
                       | "BookPrintHints" | "BookPrintSolutions" | "BookPrintAnswers"
                       | "BookAnswerSheet" | "BookChecklist" | "BookContents"
                       | "BookGlossary" | "BookPrintIndex" | "BookWriteSpace")
                   ( "{" kv_list "}" | [ "[" kv_list "]" ] ) ;
cmd_one        ::= "\" ("BookPart" | "BookChapter" | "BookSection" | "BookSubsection"
                       | "BookNote" | "BookItem" | "BookQuestion" | "BookSubquestion"
                       | "BookChoices" | "BookTrueFalse" | "BookShortAnswer"
                       | "BookExamPart" | "BookScore" | "BookAnswer" | "BookFigure"
                       | "BookMarginNote" | "BookMarginFigure" | "BookCue" | "BookTerm")
                   [ "[" kv_list "]" ] "{" content "}" ;
cmd_two        ::= "\" ("BookStep" | "BookBeside" | "BookLink" | "BookFlashcard")
                   [ "[" kv_list "]" ] "{" content "}" "{" content "}" ;
env_block      ::= "\begin{" env_name "}" [ "[" kv_list "]" ] content "\end{" env_name "}" ;
env_name       ::= "BookFrontMatter" | "BookObjectives" | "BookConcept" | "BookTheorem"
                 | "BookProof" | "BookFormula" | "BookFeature" | "BookSummary"
                 | "BookExample" | "BookStrategy" | "BookSolution" | "BookHint"
                 | "BookExercise" | "BookProblem" | "BookEssay" | "BookExam"
                 | "BookMarkScheme" | "BookTable" | "BookCueLayout" ;
kv_list        ::= [ kv_pair ( "," kv_pair )* [ "," ] ] ;
kv_pair        ::= key_name "=" key_value | bool_key_name ;
key_name       ::= lowercase_letter ( lowercase_letter | digit | "-" )* ;
```

### 6.2 Tùy chọn Lớp `tsbook` (`[class_options]` trong `keys.toml`)

| Khóa tùy chọn | Kiểu | Mặc định | Miền giá trị hợp lệ | Hành vi chính xác |
| :--- | :---: | :---: | :--- | :--- |
| `style` | `text` | `"plain"` | Tên 1 trong 15 style chuẩn | Nạp `tsstyle-<style>.sty`; sai tên → lỗi `critical` `unknown-style` |
| `lang` | `choice` | `"vi"` | `vi`, `en` | Chọn bộ nhãn sư phạm, quy tắc ngày tháng, dấu thập phân và siêu dữ liệu `/Lang` |
| `paper` | `choice` | `"b5"` | `a4`, `b5`, `17x24`, `letter` | Đặt khổ giấy vật lý (`a4`: 210×297mm, `b5`: 176×250mm, `17x24`: 170×240mm, `letter`: 215.9×279.4mm) |
| `mode` | `choice` | `"screen"` | `screen`, `print` | `print` mở rộng giấy thêm `2×bleed`, bật CMYK `ink.primary = 0 0 0 1 k` và vẽ dấu xén giấy |
| `color` | `choice` | `"color"` | `color`, `gray`, `dark` | Chọn phép chiếu không gian màu cho toàn bộ token và theme `tccore` |
| `solutions` | `choice` | `"inline"` | `inline`, `chapter-end`, `book-end`, `hide`, `teacher` | Điều khiển hiển thị và nơi xuất của `BookSolution`, `BookHint`, `BookMarkScheme`, đáp án |
| `compute` | `clist` | `""` | Tập con của `{linalg,prob,set,seq,trig,stat,graph,func,geo}` hoặc `all` | Nạp lười `tccore[draw]` + các gói `fast*` tương ứng và kích hoạt cầu nối theme |
| `draft` | `bool` | `false` | `true`, `false` | Hiện khung lưới baseline mờ, hạ lỗi thiếu `alt` thành cảnh báo, tắt nhúng ảnh nặng nếu tệp vắng |

### 6.3 Hợp đồng Chính xác của Toàn bộ 38 Thành phần (`components.toml`)

*Ký hiệu cột Cú pháp:* `C0` = `\BookX[keys]` (hoặc `\BookX{keys}` cho `BookSetup`), `C1` = `\BookX[keys]{arg1}`, `C2` = `\BookX[keys]{arg1}{arg2}`, `E` = `\begin{BookX}[keys] ... \end{BookX}`. Khóa có dấu `!` là bắt buộc.

| # | Thành phần | Dạng | Danh sách khóa hợp lệ duy nhất | Bộ đếm | Thẻ PDF/UA-2 | Hành vi theo `solutions` |
| :---: | :--- | :---: | :--- | :---: | :---: | :--- |
| 1 | `BookSetup` | `C0` | `title, subtitle, author, edition, publisher, year, isbn, logo, series, theme` | — | *(Metadata)* | Luôn chạy; cập nhật XMP & theme |
| 2 | `BookCover` | `C0` | `image, badge, tagline` | — | `Part` | Luôn hiển thị trang bìa trước |
| 3 | `BookTitlePage` | `C0` | `dedication, note` | — | `Part` | Luôn hiển thị trang tên sách |
| 4 | `BookFrontMatter` | `E` | *(không khóa)* | roman | `Part` | Đánh số trang La Mã `i, ii...`, tắt đánh số chương |
| 5 | `BookBackCover` | `C0` | `summary, barcode, url` | — | `Part` | Bìa sau kèm mã QR vector nếu có `url` |
| 6 | `BookPart` | `C1` | `number, short, lead, image, label` | `part` | `Part` / `H1` | Mở Phần lớn (`top-banner` hoặc `full-page`) |
| 7 | `BookChapter` | `C1` | `number, short, lead, image, quote, author, label` | `chapter` | `Sect` / `H1` | Mở Chương, xoay `chapter_cycle`, đặt lại bộ đếm chương |
| 8 | `BookSection` | `C1` | `number, short, badge, time, label` | `section` | `Sect` / `H2` | Mở Mục lớn, cập nhật running head |
| 9 | `BookSubsection` | `C1` | `number, short, badge, label` | `subsection` | `Sect` / `H3` | Mở Tiểu mục |
| 10 | `BookObjectives` | `E` | `title, columns` | — | `Aside` | Hộp mục tiêu đầu bài (chứa `\BookItem`) |
| 11 | `BookConcept` | `E` | `title, kind, label` (`kind`: `concept\|keypoint\|notation\|law`) | — | `Aside` | Hộp khái niệm / quy tắc / ký hiệu |
| 12 | `BookTheorem` | `E` | `title, kind, numbered, label` (`kind`: `definition\|theorem\|lemma\|corollary\|proposition\|axiom\|remark`) | `theorem` | `Aside` | Đánh số `<chapter>.<theorem>` khi `numbered=true` (mặc định) |
| 13 | `BookProof` | `E` | `title, of, qed` | — | `Sect` | Chứng minh kèm ký hiệu QED `$\blacksquare$`/`$\square$` cuối dòng cuối |
| 14 | `BookFormula` | `E` | `title, important, label` | `formula` | `Formula` | Khung công thức trọng tâm |
| 15 | `BookNote` | `C1` | `title, kind` (`kind`: `note\|tip\|warning\|pitfall\|history`) | — | `Note` | Hộp ghi chú / mẹo / cảnh báo ngắn kèm icon vector |
| 16 | `BookFeature` | `E` | `type!, title, source, image, label` | `feature` | `Aside` | Khung chuyên đề mở rộng theo `type` |
| 17 | `BookSummary` | `E` | `title, columns` | — | `Aside` | Khung tổng kết cuối bài / cuối chương |
| 18 | `BookExample` | `E` | `title, level, source, topic, label` | `example` | `Sect` | Ví dụ đánh số `<chapter>.<example>`, đặt ngữ cảnh mẹ cho `BookSolution` |
| 19 | `BookStrategy` | `E` | `title, kind` (`kind`: `strategy\|explain\|check\|similar\|method`) | — | `Aside` | Phân tích chiến lược / kiểm tra nhanh / bài tương tự |
| 20 | `BookSolution` | `E` | `title, for, method, columns` | — | `Sect` | `inline`/`teacher`: in tại chỗ; `chapter-end`/`book-end`: gom vào kho; `hide`: ẩn sạch |
| 21 | `BookStep` | `C2` | `note, tag` (`{tiêu đề bước}{nội dung bước}`) | `step` | `LI` | Bước giải có cấu trúc theo `pedagogy.step_style` |
| 22 | `BookHint` | `E` | `for` | — | `Note` | `inline`/`teacher`: in tại chỗ; `*-end`: gom vào kho `hints`; `hide`: ẩn sạch |
| 23 | `BookExercise` | `E` | `title, kind, columns` (`kind`: `practice\|review\|challenge\|mixed`) | — | `Sect` | Khối bài tập (đặt lại bộ đếm `question` về 0) |
| 24 | `BookProblem` | `E` | `title, level, score, source, topic, answer, id, label` | `problem` | `Sect` | Bài toán độc lập; tự ghi `answer` và cộng `score` |
| 25 | `BookQuestion` | `C1` | `level, score, answer, id, label` | `question` | `LI` | Câu hỏi đánh số liên tiếp trong `BookExercise` hoặc `BookExam` |
| 26 | `BookSubquestion` | `C1` | `score, answer` | `subquestion` | `LI` | Ý nhỏ `a), b), c)` tự cộng điểm vào câu mẹ |
| 27 | `BookChoices` | `C1` | `columns, correct` (`{A, B, C, D}` phân tách bằng `,` cấp ngoài) | — | `L` | Tự đo độ rộng chọn `4` / `2` / `1` cột; tô đáp án đúng khi `solutions=teacher` |
| 28 | `BookTrueFalse` | `C1` | `correct` (`{mệnh đề 1, mệnh đề 2, ...}`, `correct="T,F,T,T"`) | — | `L` | Bảng/danh sách mệnh đề Đúng–Sai a), b), c), d) |
| 29 | `BookShortAnswer` | `C1` | `digits, unit` (`{đáp số chuẩn}`) | — | `Sect` | Ô điền đáp số ngắn (`hide`: ô trống; `teacher`: điền sẵn đáp số; khác: ghi kho `answers`) |
| 30 | `BookEssay` | `E` | `lines, grid, score` (`grid`: `ruled\|dots\|blank`) | — | `Sect` | Vùng làm bài tự luận: `hide` vẽ dòng/lưới trống; `teacher` in lời giải mẫu trên lưới mờ |
| 31 | `BookExam` | `E` | `title, code, duration, subject, grade, institution, total` | `exam` | `Sect` | Khung đầu đề thi chuẩn + tự kiểm tổng điểm các câu bên trong |
| 32 | `BookExamPart` | `C1` | `score, instruction` | `exampart` | `Sect` / `H2` | Phân phần đề thi (`Phần I`, `Phần II`, `Phần III`) |
| 33 | `BookMarkScheme` | `E` | `for, total` | — | `Aside` | Biểu điểm chi tiết: chỉ xuất khi `solutions=teacher\|inline`, gom khi `*-end`, ẩn khi `hide` |
| 34 | `BookScore` | `C1` | `note` (`{số điểm}`) | — | `Span` | Huy hiệu điểm thành phần căn sát lề phải dòng hiện tại + cộng vào bộ kiểm điểm |
| 35 | `BookPrintSolutions` | `C0` | `scope, kind, columns, title` (`kind`: `solutions\|hints\|answers`, `scope`: `chapter\|all`) | — | `Sect` | Xuất kho lời giải / gợi ý / đáp án đã gom (kèm bí danh tiện dụng `\BookPrintHints`, `\BookPrintAnswers`, `\BookAnswerSheet`) |
| 36 | `BookFigure` | `C1` | `caption, short, width, alt!, source, float, label` | `figure` | `Figure` | Khung hình minh họa + truyền chiều rộng xuống `tccore` + gắn `/Alt` |
| 37 | `BookTable` | `E` | `caption, short, alt, source, float, label` | `table` | `Table` | Bảng số liệu chuẩn chế bản |
| 38 | `BookBeside` | `C2` | `ratio, valign, gap` (`{khối trái}{khối phải}`) | — | `Sect` | Ghép 2 hộp bằng `l3coffins` + nhóm thành phần lề/điều hướng chuẩn: `\BookMarginNote`, `\BookMarginFigure`, `BookCueLayout`/`\BookCue`/`\BookFlashcard`/`\BookWriteSpace`, `\BookChecklist`, `\BookContents`, `\BookTerm`, `\BookGlossary`, `\BookPrintIndex`, `\BookLink` |

*(Ghi chú: Toàn bộ các lệnh hạt nhân trong mục 35 và 38 đều được khai báo tường minh từng mục riêng biệt trong `components.toml` với tập khóa riêng — xem Phụ lục A của `plan-012` — tổng cộng 48 mục khai báo đóng kín hoàn toàn không gian lệnh `\Book...`.)*

| Mã | Luật Ngôn ngữ & Giao dịch | Máy kiểm |
| :--- | :--- | :--- |
| **U1** | Mọi lệnh và môi trường công khai bắt đầu bằng `Book` và PHẢI nằm trong `components.toml`; CẤM định nghĩa thêm bất kỳ lệnh người dùng nào khác. | `tscheck.py` (`rule_U1`) |
| **U2** | Mỗi mục trong `components.toml` sinh một bộ định nghĩa `l3keys` riêng `tsbook / cmd / <tên>`; truyền khóa không thuộc mục đó PHẢI báo lỗi `unknown-key`. | `tscheck.py` (`rule_U2`) |
| **U3** | Mọi tên khóa và giá trị `choice` là chuỗi ASCII `kebab-case` (`^[a-z][a-z0-9-]*$`). | `tscheck.py` (`rule_U3`) |
| **U4** | Mỗi lệnh/môi trường bọc việc đọc khóa và kết xuất trong một khung giao dịch ngăn xếp (`\ts_tx_begin:n {<tên>} ... \ts_tx_end:`) để hộp con lồng bên trong không bao giờ ghi đè khóa của hộp cha. | `contract-nesting-01.lvt` (`rule_U4`) |
| **U5** | `\BookChoices` tách các phương án ở dấu `,` nằm ngoài cặp `{...}` và `$...$`, tự đo chiều rộng hộp thực tế để chọn 4 cột (`max_w ≤ 0.22\linewidth`), 2 cột (`max_w ≤ 0.46\linewidth`) hoặc 1 cột. | `exercises-01.lvt` (`rule_U5`) |
| **U6** | Ở `solutions=hide`, nội dung của `BookSolution`, `BookHint`, `BookMarkScheme` bị nuốt ở tầng quét token/hộp ẩn mà không tăng bộ đếm trang, không sinh khoảng cách dọc thừa (`0pt` rò rỉ). | `contract-modes-01.lvt` (`rule_U6`) |
| **U7** | Ở `solutions=chapter-end` hoặc `book-end`, mỗi `BookExample`/`BookProblem`/`BookQuestion` có lời giải tự tạo đích liên kết hai chiều `sol:<id>` ⇄ `prob:<id>` bấm nhảy qua lại được trên PDF. | `exercises-defer-01.lvt` (`rule_U7`) |
| **U8** | Mọi khóa kiểu `score` nhận số thập phân dương (`0.25`, `0.5`, `1`, `2,5`), chuẩn hóa qua `l3fp` và đối chiếu tổng điểm với khóa `total` của `BookExam`/`BookMarkScheme` (sai lệch `> 1e-6` → cảnh báo `score-mismatch`). | `exam-score-01.lvt` (`rule_U8`) |
| **U9** | Khóa `label` trên mọi thành phần đánh số gắn nhãn trực tiếp sau `\refstepcounter` (hoặc tương đương gắn thẻ nhân LaTeX) để `\ref{...}` và `\hyperref[...]{...}` luôn trỏ đúng số và đúng đỉnh hộp. | `contract-refs-01.lvt` (`rule_U9`) |
| **U10** | Mọi thông báo hướng dẫn người dùng phát qua `tscore-msg` đều song ngữ `vi`/`en` theo tùy chọn `lang` và nêu rõ cách sửa. | `msg-01.lvt` (`rule_U10`) |

---

## 7. Hệ thống Token 3 Tầng, Toán học Màu OKLab/CMYK & Kho Phông Đóng (`K1–K10`)

### 7.1 Toán học Biến đổi Màu Tự động (`tscolor.lua`)

Mỗi màu trong `tokens.toml` và `style.toml` chỉ khai báo **một lần duy nhất** dưới dạng mã sRGB 6 ký tự hex `#RRGGBB`. Mô-đun `tscolor.lua` tính chính xác 4 hệ tọa độ màu ngay lúc nạp style:

1. **Tuyến tính hóa sRGB & Độ chói tương đối WCAG 2.2 ($Y$):**
   Với mỗi kênh $c \in \{R, G, B\}$ chuẩn hóa về $[0, 1]$:
   $$c_{\text{lin}} = \begin{cases} c / 12.92 & \text{nếu } c \le 0.04045 \\ \left(\frac{c + 0.055}{1.055}\right)^{2.4} & \text{nếu } c > 0.04045 \end{cases}$$
   $$Y = 0.2126\,R_{\text{lin}} + 0.7152\,G_{\text{lin}} + 0.0722\,B_{\text{lin}}, \qquad \mathrm{CR}(Y_1, Y_2) = \frac{\max(Y_1, Y_2) + 0.05}{\min(Y_1, Y_2) + 0.05}$$

2. **Chuyển sang không gian màu cảm nhận OKLab $(L, a, b)$ (Björn Ottosson):**
   $$l = \sqrt[3]{0.4122214708 R_{\text{lin}} + 0.5363325363 G_{\text{lin}} + 0.0514459929 B_{\text{lin}}}$$
   $$m = \sqrt[3]{0.2119034982 R_{\text{lin}} + 0.6806995451 G_{\text{lin}} + 0.1073969566 B_{\text{lin}}}$$
   $$s = \sqrt[3]{0.0883024619 R_{\text{lin}} + 0.2817188376 G_{\text{lin}} + 0.6299787005 B_{\text{lin}}}$$
   $$\begin{pmatrix} L \\ a \\ b \end{pmatrix} = \begin{pmatrix} 0.2104542553 & +0.7936177850 & -0.0040720468 \\ 1.9779984951 & -2.4285922050 & +0.4505937099 \\ 0.0259040371 & +0.7827717662 & -0.8086757660 \end{pmatrix} \begin{pmatrix} l \\ m \\ s \end{pmatrix}$$

3. **Bốn phép chiếu vật lý tất định:**
   - **`mode=screen, color=color`**: Xuất toán tử PDF RGB `r g b rg` / `r g b RG` (làm tròn 4 chữ số thập phân).
   - **`mode=print, color=color`**:
     - Nếu màu có độ bão hòa gần không ($\sqrt{a^2 + b^2} < 0.008$) và $L < 0.25$ (như `ink.primary`): ép về **đen kẽm in thuần khiết** `0 0 0 1 k` / `0 0 0 1 K` (0% Cyan, 0% Magenta, 0% Yellow, 100% Black!).
     - Các màu khác: chuyển qua GCR (Gray Component Replacement hệ số $0.85$) với giới hạn tổng lượng mực $\mathrm{TAC} = C + M + Y + K \le 2.80$, xuất `c m y k k` / `c m y k K`.
   - **`color=gray`**: Giữ nguyên độ sáng cảm nhận OKLab $L$ ($a = b = 0 \implies g = L^3$ chiếu về thang xám tuyến tính rồi gamma), riêng `accent.secondary` nếu $|L_2 - L_1| < 0.15$ tự động dịch nhẹ $L_2' = \mathrm{clamp}(L_1 + 0.16, 0.18, 0.62)$ để hai nhóm nhấn luôn phân biệt rõ trên bản photocopy trắng đen; xuất toán tử PDF kênh xám `g g` / `g G`.
   - **`color=dark`**: Đảo cực cảm nhận trong OKLab:
     - Nền `surface.canvas` → `#12161F` ($L \approx 0.20$), `surface.subtle` → `#1A202C`, `surface.elevated` → `#222A3A`, `surface.highlight` → pha `18%` màu nhấn ấm trên `#1A202C`.
     - Chữ `ink.primary` → `#F1F5F9`, `ink.secondary` → `#CBD5E1`, `ink.muted` → `#94A3B8`.
     - Các màu nhấn `accent.*`: nâng độ sáng OKLab lên $L' = \max(0.72, 1.05 - 0.45 L)$, giảm nhẹ độ rực $a' = 0.85 a, b' = 0.85 b$, kẹp về miền sRGB hợp lệ và tự tăng $L'$ theo bước $+0.02$ cho tới khi $\mathrm{CR}(\text{accent}', \text{surface.subtle}') \ge 4.5$!

### 7.2 Danh mục Đầy đủ Token Hạt nhân (`tokens.toml`)

| Đường dẫn Token | Kiểu | Giá trị mặc định (`plain`) | Ý nghĩa chính xác |
| :--- | :---: | :---: | :--- |
| `surface.canvas` | `color` | `#FFFFFF` | Nền trang giấy chính |
| `surface.subtle` | `color` | `#F4F6F9` | Nền hộp lý thuyết / khái niệm nhẹ |
| `surface.elevated` | `color` | `#EDF1F7` | Nền chuyên đề / đầu bảng / vùng nổi |
| `surface.highlight` | `color` | `#FEF6DC` | Nền hộp cảnh báo / công thức quan trọng |
| `surface.inverse` | `color` | `#111827` | Nền đảo cực (huy hiệu tối / đầu mục đậm) |
| `ink.primary` | `color` | `#111827` | Mực chữ văn bản chính (bắt buộc CR ≥ 7,0 trên `surface.canvas`) |
| `ink.secondary` | `color` | `#334155` | Mực chữ phụ / tiêu đề phụ (CR ≥ 4,5) |
| `ink.muted` | `color` | `#4B5563` | Mực chú thích, số trang, nguồn trích dẫn (CR ≥ 4,5) |
| `ink.on-accent` | `color` | `#FFFFFF` | Mực chữ đặt trực tiếp trên nền `accent.primary` / `accent.secondary` |
| `ink.on-inverse` | `color` | `#F9FAFB` | Mực chữ đặt trên nền `surface.inverse` |
| `accent.primary` | `color` | `#1D4ED8` | Màu chủ đạo của style (chương, định lý, đường chính đồ thị) |
| `accent.secondary` | `color` | `#0F6B63` | Màu nhấn thứ hai (ví dụ, lời giải, đường thứ cấp đồ thị) |
| `accent.tertiary` | `color` | `#8A3B0C` | Màu nhấn thứ ba (chiến lược, gợi ý, điểm nhấn đồ thị) |
| `accent.danger` | `color` | `#B91C1C` | Màu cảnh báo / bẫy sai lầm (CR ≥ 4,5 trên `surface.highlight`) |
| `stroke.axis` | `color` | `#374151` | Màu trục tọa độ và đường viền đậm |
| `stroke.grid` | `color` | `#CBD5E1` | Màu đường lưới, viền thẻ mảnh, vạch phân cách |
| `stroke.hairline` | `dim` | `0.35pt` | Nét mảnh nhất (lưới phụ) |
| `stroke.thin` | `dim` | `0.55pt` | Viền hộp `card-outline`, đường ngang bảng |
| `stroke.medium` | `dim` | `0.90pt` | Nét đồ thị, đường đỉnh/đáy bảng, đường đầu trang |
| `stroke.thick` | `dim` | `2.50pt` | Thanh nhấn cạnh `accent-bar` |
| `space.baseline` | `dim` | `13.5pt` | Bước lưới dòng cơ sở (`11pt` cỡ chữ chính) |
| `space.block` | `dim` | `9.0pt` | Khoảng thở dọc trước và sau mỗi hộp sư phạm |
| `page.inner` | `dim` | `20mm` | Lề gáy sách |
| `page.outer` | `dim` | `22mm` | Lề ngoài (tăng lên `44–56mm` ở bố cục `asymmetric-margin`) |
| `page.top` | `dim` | `22mm` | Lề trên |
| `page.bottom` | `dim` | `22mm` | Lề dưới |
| `page.bleed` | `dim` | `3mm` | Độ tràn lề cắt xén khi `mode=print` |
| `margin.sep` | `dim` | `5mm` | Khoảng cách từ cột chữ chính sang cột ghi chú lề |
| `margin.width` | `dim` | `34mm` | Bề rộng cột ghi chú lề ngoài |
| `margin.gap` | `dim` | `4.5pt` | Khoảng hở dọc tối thiểu giữa hai ghi chú lề liền kề |
| `cue.width` | `dim` | `40mm` | Bề rộng cột gợi ý trái trong bố cục `cornell-split` |
| `write.step` | `dim` | `6.5mm` | Khoảng cách giữa hai dòng kẻ / hai hàng chấm trong vùng học sinh viết |
| `box.pad-x` | `dim` | `9pt` | Đệm ngang bên trong hộp |
| `box.pad-y` | `dim` | `7pt` | Đệm dọc bên trong hộp |
| `box.radius` | `dim` | `2.5pt` | Bán kính góc bo Bézier của hộp và huy hiệu |

### 7.3 Kho Phông OpenType Đóng Đã Kiểm Định trên TeX Live (`fonts.toml`)

Cấm tuyệt đối việc đoán tên tệp phông. Mọi style CHỈ chọn từ **8 bộ phông chuẩn (`font_preset`)** và **1 phông chữ viết tay phụ trợ** đã được xác minh tồn tại 100% trong các gói TeX Live chuẩn (`tex-gyre`, `tex-gyre-math`, `libertinus-fonts`, `sourceserif`, `sourcesans`, `fira`, `librefranklin`, `lm`, `lm-math`) với đầy đủ bảng chữ cái tiếng Việt:

| Mã `font_preset` | Serif (Regular / Bold / Italic / BoldItalic) | Sans (Regular / Bold / Italic / BoldItalic) | Math (`.otf`) | Mono (`.otf`) |
| :--- | :--- | :--- | :--- | :--- |
| **`termes`** | `texgyretermes-{regular,bold,italic,bolditalic}.otf` | `texgyreheros-{regular,bold,italic,bolditalic}.otf` | `texgyretermes-math.otf` | `texgyrecursor-{regular,bold}.otf` |
| **`pagella`** | `texgyrepagella-{regular,bold,italic,bolditalic}.otf` | `texgyreheros-{regular,bold,italic,bolditalic}.otf` | `texgyrepagella-math.otf` | `texgyrecursor-{regular,bold}.otf` |
| **`pagella-fira`** | `texgyrepagella-{regular,bold,italic,bolditalic}.otf` | `FiraSans-{Regular,Bold,Italic,BoldItalic}.otf` | `texgyrepagella-math.otf` | `FiraMono-{Regular,Bold}.otf` |
| **`libertinus-heros`** | `LibertinusSerif-{Regular,Bold,Italic,BoldItalic}.otf` | `texgyreheroscn-{regular,bold,italic,bolditalic}.otf` | `LibertinusMath-Regular.otf` | `LibertinusMono-Regular.otf` |
| **`libertinus-fira`** | `LibertinusSerif-{Regular,Bold,Italic,BoldItalic}.otf` | `FiraSans-{Regular,Bold,Italic,BoldItalic}.otf` | `LibertinusMath-Regular.otf` | `FiraMono-{Regular,Bold}.otf` |
| **`source-libertinus`** | `SourceSerif4-{Regular,Bold,RegularIt,BoldIt}.otf` | `SourceSans3-{Regular,Bold,RegularIt,BoldIt}.otf` | `LibertinusMath-Regular.otf` | `FiraMono-{Regular,Bold}.otf` |
| **`schola-franklin`** | `texgyreschola-{regular,bold,italic,bolditalic}.otf` | `LibreFranklin-{Regular,Bold,Italic,BoldItalic}.otf` | `texgyreschola-math.otf` | `texgyrecursor-{regular,bold}.otf` |
| **`latin-modern`** | `lmroman10-{regular,bold,italic,bolditalic}.otf` | `lmsans10-{regular,bold,oblique,boldoblique}.otf` | `latinmodern-math.otf` | `lmmono10-regular.otf` |
| **`sans-modern`** | `SourceSans3-{Regular,Bold,RegularIt,BoldIt}.otf` *(thân không chân hiện đại)* | `SourceSans3-{Regular,Bold,RegularIt,BoldIt}.otf` | `LibertinusMath-Regular.otf` | `FiraMono-{Regular,Bold}.otf` |

*(Phông chữ viết tay tiếng Việt tùy chọn `handwriting = true`: `\ts_font_handwriting:` nạp `texgyrechorus-mediumitalic.otf`.)*

| Mã | Luật Token, Màu & Phông | Máy kiểm |
| :--- | :--- | :--- |
| **K1** | CẤM viết cứng mã màu hay số đo tuyệt đối (`pt`, `mm`, `cm`) bên ngoài `tokens.toml` và `style.toml` (trừ hằng số hình học nội bộ 0/1 trong động cơ lõi). | `tscheck.py` (`rule_K1`) |
| **K2** | Mọi khóa trong `[tokens]` của `style.toml` PHẢI có trong `tokens.toml`; màu tùy chỉnh riêng PHẢI khai dưới `[tokens.custom.<tên>] = { bg = "#...", fg = "<token-mực>" }`. | `tsgen.py` (`rule_K2`) |
| **K3** | `tscheck.py` dùng đúng công thức WCAG 2.2 ở mục 7.1 kiểm tra mọi cặp `(fg, bg)` của mọi hộp, mọi huy hiệu tiêu đề và mọi màu trong `chapter_cycle` ở cả 4 chế độ (`color`, `print`, `gray`, `dark`); dưới `4,5:1` là lỗi cứng. | `tscheck.py` (`rule_K3`) |
| **K4** | Khi `mode=print`, toán tử màu PDF của `ink.primary` PHẢI là `0 0 0 1 k` (đen 1 bản kẽm), tổng mực mọi màu khác `≤ 280%`. | `tscheck.py` (`rule_K4`) |
| **K5** | Khi `color=gray`, khoảng cách độ sáng OKLab $|L(\text{accent.primary}) - L(\text{accent.secondary})| \ge 0.15$. | `tscheck.py` (`rule_K5`) |
| **K6** | Mọi style CHỈ chọn `font_preset` từ `fonts.toml`; CẤM truyền tên phông tự do ngoài danh mục đã kiểm định. | `tsgen.py` (`rule_K6`) |
| **K7** | Mọi phông nạp qua `fontspec` kèm `Renderer=Node, Ligatures=TeX` và đường dẫn tên tệp `.otf` trực tiếp để bỏ qua bước quét thư mục hệ thống. | `tscheck.py` (`rule_K7`) |
| **K8** | Khi style khai báo `chapter_cycle = ["#...", ...]`, mỗi lệnh `\BookChapter` tự xoay `accent.primary` sang màu thứ `((chapter - 1) mod N) + 1`, tính lại bộ màu 4 chế độ và đồng bộ sang `tccore` ngay lập tức. | `tokens-cycle-01.lvt` (`rule_K8`) |
| **K9** | Tất cả kích thước token được gán vào thanh ghi `\dim_const` / `\l_ts_tok_<tên>_dim` ngay lúc nạp style để đọc trong `O(1)` không tốn phép tra từ điển. | `tscheck.py` (`rule_K9`) |
| **K10** | Ở chế độ `color=dark`, `tspage.lua` tự động phủ nền trang bằng `surface.canvas` (`#12161F`) qua PDF Form XObject dưới toàn bộ nội dung trang. | `modes-dark-01.lvt` (`rule_K10`) |

---

## 8. Đặc tả Toán tử Vector của Động cơ Khung `tsframe.lua` (`F1–F8`)

### 8.1 Mã hóa Bit Thuộc tính Nút LuaTeX

`tscore-frame` cấp phát đúng **hai thuộc tính LuaTeX** qua `luatexbase.new_attribute`:
- `attr_ts_frame_outer`: mã nguyên `frame_id > 0` của khung cấp 1 (ngoài).
- `attr_ts_frame_inner`: mã nguyên `frame_id > 0` của khung cấp 2 (lồng bên trong khung cấp 1).

Mỗi `frame_id` trỏ tới một bản ghi cấu hình trong bảng Lua `tsframe.registry[frame_id]`:
`{ archetype, bg_op, border_op, accent_op, title_bg_op, radius_bp, border_bp, accent_bp, pad_x_bp, pad_y_bp, left_bp, right_bp, seen_first }`.
*(Đổi đơn vị chuẩn TeX sang điểm PDF `bp`: $1\,\mathrm{sp} = \frac{1}{65536}\,\mathrm{pt} = \frac{72}{72.27 \times 65536}\,\mathrm{bp} \approx 1.516284 \times 10^{-5}\,\mathrm{bp}$.)*

### 8.2 Thuật toán Quét Cây Nút và Xác định Trạng thái Ngắt Trang

Trong callback `pre_output_filter` (chạy trên hộp trang dọc ngay trước khi đóng trang, không làm thay đổi quyết định ngắt trang của TeX):
1. Duyệt tuyến tính các nút con của danh sách dọc trang, theo dõi tung độ tích lũy $y$ (tính từ đỉnh hộp trang xuống).
2. Gom các khoảng liên tiếp có cùng `frame_id`:
   - Nếu `tsframe.registry[id].seen_first == false` và không còn nút nào mang `id` này ở phần danh sách chờ trang sau (`tex.lists.contrib_head`): trạng thái là **`single`**.
   - Nếu `seen_first == false` và còn nút ở danh sách chờ: trạng thái là **`first`**, đặt `seen_first = true`.
   - Nếu `seen_first == true` và còn nút ở danh sách chờ: trạng thái là **`middle`**.
   - Nếu `seen_first == true` và hết nút ở danh sách chờ: trạng thái là **`last`**.
3. Tạo một nút `node.new("whatsit", "pdf_literal")` với `mode = 0` (hệ tọa độ tại điểm neo hiện tại) chèn ngay đầu đoạn nút của khung (vẽ nền/viền **trước** khi chữ của khung được vẽ, nên chữ luôn nổi sắc nét bên trên nền!).

### 8.3 Công thức Toán tử Vector PDF Chính xác

Với hình chữ nhật bao $[x_0, y_0, x_1, y_1]$ (đơn vị `bp`) và bán kính bo góc $r = \min(\text{radius\_bp}, \frac{x_1-x_0}{2}, \frac{y_1-y_0}{2})$, hằng số xấp xỉ cung tròn 90° bằng đường cong Bézier bậc ba là $\kappa = \frac{4(\sqrt{2}-1)}{3} = 0.55228475$:
- Bo góc ở đỉnh khi trạng thái $\in \{\text{single}, \text{first}\}$ ($r_t = r$, ngược lại $r_t = 0$).
- Bo góc ở đáy khi trạng thái $\in \{\text{single}, \text{last}\}$ ($r_b = r$, ngược lại $r_b = 0$).
- Chuỗi đường dẫn khép kín (4 cạnh + các góc bo):
  ```pdf
  q
  <bg_color_op> <border_color_op> <border_bp> w 1 j 1 J
  x0+r_b y0 m
  x1-r_b y0 l
  [nếu r_b > 0: x1-r_b+k*r_b y0  x1 y0+r_b-k*r_b  x1 y0+r_b c]
  x1 y1-r_t l
  [nếu r_t > 0: x1 y1-r_t+k*r_t  x1-r_t+k*r_t y1  x1-r_t y1 c]
  x0+r_t y1 l
  [nếu r_t > 0: x0+r_t-k*r_t y1  x0 y1-r_t+k*r_t  x0 y1-r_t c]
  x0 y0+r_b l
  [nếu r_b > 0: x0 y0+r_b-k*r_b  x0+r_b-k*r_b y0  x0+r_b y0 c]
  h B
  Q
  ```
  *(Khi trạng thái là `first`/`middle`/`last`, cạnh bị cắt trang chỉ tô nền `f`, sau đó vẽ đường viền hở `S` dọc theo 2 cạnh bên + cạnh đóng để mắt người đọc cảm nhận rõ luồng hộp đang chảy tiếp sang trang sau!)*
- Khi bật gắn thẻ PDF/UA-2, toàn bộ chuỗi trên được bọc trong `/Artifact BMC ... EMC`.
- **Sáu biểu tượng vector nội sinh** (`check`, `star`, `bulb`, `warn`, `pen`, `info`) và **vòng tròn đáp án trắc nghiệm `A/B/C/D`** được định nghĩa sẵn bằng chuỗi Bézier chuẩn hóa trên lưới $[0, 12]\times[0, 12]\,\mathrm{bp}$ ngay trong `tsframe.lua` — sắc nét ở độ phóng đại 6400%, 0 phụ thuộc phông icon ngoài!

| Mã | Luật Động cơ Khung | Máy kiểm |
| :--- | :--- | :--- |
| **F1** | Mọi hộp sư phạm ngắt trang đều kết xuất qua `tscore-frame` + `tsframe.lua`; CẤM khóa nội dung dài trong `\vbox` không ngắt được. | `tscheck.py` (`rule_F1`) |
| **F2** | Tiêu đề hộp luôn gắn `\penalty 10000` với ít nhất 2 dòng nội dung đầu tiên để không bao giờ mồ côi tiêu đề ở cuối trang. | `frame-break-01.lvt` (`rule_F2`) |
| **F3** | Cạnh hộp nơi bị cắt trang tự động để hở nét viền ngang (chỉ giữ 2 nét dọc bên và nền) ở các nguyên mẫu có viền. | `frame-break-01.lvt` (`rule_F3`) |
| **F4** | Hỗ trợ chính xác 2 cấp khung lồng nhau (`attr_ts_frame_outer` + `attr_ts_frame_inner`), khung ngoài vẽ trước, khung trong vẽ sau, chữ vẽ trên cùng. | `frame-nest-01.lvt` (`rule_F4`) |
| **F5** | Mọi họa tiết trang trí cấp trang (thanh màu mép giấy, tab chương, lưới chấm, nền tối `dark`, dấu xén giấy `print`) PHẢI lưu thành PDF Form XObject qua `pdf.immediateobj("stream", ...)` trong `tspage.lua`. | `tscheck.py` (`rule_F5`) |
| **F6** | CẤM ghi tọa độ khung hay trang trí trang ra tệp phụ trợ; mọi tọa độ tính trực tiếp trong 1 lượt `pre_output_filter`/`shipout`. | `tscheck.py` (`rule_F6`) |
| **F7** | Khi `\DocumentMetadata` bật gắn thẻ, mọi luồng đồ họa trang trí của `tsframe.lua` và `tspage.lua` PHẢI bọc `/Artifact BMC ... EMC`. | `a11y-ua2-01.lvt` (`rule_F7`) |
| **F8** | Sáu nguyên mẫu khung (`accent-bar`, `card-outline`, `header-band`, `floating-badge`, `minimal-rule`, `split-banner`) và sáu biểu tượng vector có bài kiểm tra hình ảnh độc lập cho từng nguyên mẫu. | `frame-archetypes-01.lvt` (`rule_F8`) |

---

## 9. Đại số `l3coffins`, Giải Lề 1 Lượt, Kho `.tsstate.lua` & Mã QR Lua (`L1–L9`)

### 9.1 Các Khuôn Tiêu đề & Trang trí Trang Có Tham số

- **2 Khuôn Mở Phần (`part.archetype`):**
  1. `full-page`: Trang riêng cân tâm dọc bằng `l3coffins`, số Phần cỡ lớn + tiêu đề + đoạn dẫn `lead`.
  2. `top-banner`: Đặt ngay đầu trang hiện tại không nhảy trang lẻ (thay thế hoàn hảo `\titleclass{\part}{top}` của `highschool-vn` mà 100% tương thích PDF/UA-2!).
- **6 Khuôn Mở Chương (`chapter.archetype`):**
  1. `banner`: Dải băng màu ngang chứa nhãn *"CHƯƠNG N"*, tiêu đề lớn bên dưới + vạch nhấn (`olympiad-topic`, `solution-manual`).
  2. `number-tab`: Ô chữ nhật đậm chứa số chương cỡ `36pt` cạnh tiêu đề in hoa + đường kẻ chân (`calculus-modern`).
  3. `giant-numeral`: Con số `01, 02...` khổng lồ `88pt` màu nhấn/mờ làm điểm tựa thị giác + đường kẻ ngắn + tiêu đề (`cornell`, `further-pure`, `highschool-vn`).
  4. `split-hero`: Cột trái chứa số chương & tiêu đề, cột phải chứa ảnh mở chương hoặc hộp trích dẫn/tóm tắt ghép bằng `\coffin_join:NnnNnnnn` (`calculus-classic`, `physics-university`, `pure-mathematics`).
  5. `academic-centered`: Căn giữa cổ điển trang trọng với đường kẻ đôi mảnh cho sách chuyên khảo (`olympiad-contest`, `plain`).
  6. `pill-frame`: Khung bo tròn tươi sáng bao quanh tiêu đề chương cho sách phổ thông (`math-coursebook`, `math-lower-secondary`, `math-topics`, `physics-diploma`).
- **5 Khuôn Đầu Trang (`chrome.header_archetype`):**
  `clean-rule` (chữ mục + đường mảnh), `edge-bar` (thanh màu dọc sát mép ngoài giấy), `chapter-tabs` (ô tab số chương trượt dọc mép giấy theo số chương hiện tại `y_tab = 18mm + (chapter - 1) * 20mm`), `top-band` (dải màu nhạt phủ đỉnh trang), `academic-minimal` (chỉ chữ nghiêng nhẹ và số trang).

### 9.2 Thuật toán Giải Va chạm Ghi chú Lề 1 Lượt (`tsmargin.lua`)

Cho danh sách các hộp ghi chú lề trên một trang theo thứ tự xuất hiện $i = 1, \dots, m$, mỗi hộp có chiều cao $H_i$ và tung độ neo mong muốn $y_i^0$ (tính từ đáy vùng chữ lên đỉnh vùng chữ $[0, Y_{\max}]$, sao cho $y_1^0 \ge y_2^0 \ge \dots \ge y_m^0$), khoảng cách tối thiểu $\delta = \text{margin.gap}$:
1. **Quét xuôi (đẩy xuống tránh đè hộp trên):**
   $y_1 = \min(y_1^0, Y_{\max})$; với $i = 2 \dots m$: $y_i = \min(y_i^0, y_{i-1} - H_{i-1} - \delta)$.
2. **Quét ngược (nâng lên nếu chạm đáy trang):**
   Nếu $y_m - H_m < 0$: đặt $y_m = H_m$, rồi với $i = m-1 \dots 1$: $y_i = \max(y_i, y_{i+1} + H_i + \delta)$.
3. **Tràn thật sự:** Nếu sau quét ngược mà $y_1 > Y_{\max}$ (tổng $\sum H_i + (m-1)\delta > Y_{\max}$), giữ nhóm đầu tối đa vừa khít $[0, Y_{\max}]$ và chuyển phần tử cuối sang đầu hàng đợi `tsmargin.spillover` của trang kế tiếp, đồng thời ghi dòng thông tin vị trí vào log.

### 9.3 Lược đồ Kho Trạng thái Duy nhất `<jobname>.tsstate.lua`

```lua
return {
  schema_version = 2,
  digest = "<sha256-của-nội-dung-trạng-thái>",
  toc = { { level = "chapter", num = "1", title = "...", page = 3, dest = "chap.1" }, ... },
  terms = { { term = "Đạo hàm", en = "Derivative", def = "...", pages = { 12, 45 } }, ... },
  exams = { ["exam-1"] = { declared_total = 10.0, computed_total = 10.0, question_count = 22 } }
}
```
*(Lưu ý: kho `solutions`, `hints`, `answers` được giữ trực tiếp trong bộ nhớ RAM của lượt chạy hiện tại nên xuất được ngay trong **lượt chạy thứ nhất** mà không cần chờ lượt 2! Chỉ `toc`, `index` và tham chiếu tiến mới đọc `<jobname>.tsstate.lua` ở lượt 2.)*

| Mã | Luật Dàn trang, Lề & Kho Trạng thái | Máy kiểm |
| :--- | :--- | :--- |
| **L1** | Toàn bộ 2 khuôn Phần, 6 khuôn Chương và 5 khuôn Mục được dựng bằng `l3coffins`, tự động xuống dòng tiêu đề dài không bao giờ gây `Overfull \hbox`. | `headings-01.lvt` (`rule_L1`) |
| **L2** | Đặt cứng `\widowpenalty=10000`, `\clubpenalty=10000`, `\displaywidowpenalty=10000`, `\predisplaypenalty=10000`; tiêu đề mục luôn khóa ít nhất 3 dòng văn bản kế tiếp. | `layout-01.lvt` (`rule_L2`) |
| **L3** | Trang trắng chèn tự động trước chương/phần tự tắt hoàn toàn đầu trang, chân trang và XObject mép trang (trừ nền `color=dark`). | `layout-01.lvt` (`rule_L3`) |
| **L4** | Thuật toán 2 chiều quét xuôi – quét ngược của `tsmargin.lua` bảo đảm 0 chồng lấn giữa các ghi chú/hình lề ngay từ lượt biên dịch đầu tiên. | `margin-01.lvt` (`rule_L4`) |
| **L5** | `<jobname>.tsstate.lua` là tệp trạng thái duy nhất do `tsbook` ghi ra đĩa (bên cạnh `.aux` chuẩn của nhân LaTeX cho `\ref`); hội tụ hoàn toàn sau tối đa 2 lượt chạy. | `tscheck.py` (`rule_L5`) |
| **L6** | `BookTable` tự động định kiểu đường kẻ đỉnh (`stroke.medium`), đường phân tiêu đề (`stroke.thin`) và đường đáy (`stroke.medium`) với đệm dòng thoáng theo `space.baseline`. | `floats-01.lvt` (`rule_L6`) |
| **L7** | `tsqrcode.lua` cài đặt bộ mã hóa QR Phiên bản 1–6 (tới 134 byte UTF-8, sửa lỗi mức M) trên trường hữu hạn $\mathrm{GF}(2^8)$ đa thức $x^8+x^4+x^3+x^2+1$ (`0x11D`), gộp các ô đen liên tiếp trên cùng hàng thành một hình chữ nhật `x y w h re` duy nhất. | `qr-01.lvt` (`rule_L7`) |
| **L8** | `\BookBeside` đo và ghép hai quan tài `\l_@@_left_coffin` và `\l_@@_right_coffin` theo đúng cực `(l,t)` (khi `valign=top`) hoặc `(l,vc)` (khi `valign=center`), tự tính chiều rộng từng bên từ `ratio` và `gap`. | `floats-01.lvt` (`rule_L8`) |
| **L9** | Trong bố cục `cornell-split`, đường kẻ phân cột gợi ý và vùng ghi chú được vẽ tự động bởi `tspage.lua` trên mọi trang thuộc `BookCueLayout`, không phụ thuộc `tcolorbox`. | `cornell-layout-01.lvt` (`rule_L9`) |

---

## 10. Giao thức Cộng sinh Tuyệt đối với `TeX-Compute Library` (`C1–C7`)

### 10.1 Bảng Ánh xạ Chính xác `tsbook` ──► `tccore-theme`

Ngay khi `compute` khác rỗng, `tscore-compute` gọi API công khai của `tccore` để tạo và kích hoạt theme `tsbook-active` (và gọi lại mỗi khi `chapter_cycle` đổi màu chương hoặc người dùng gọi `\BookSetup{theme=...}`):

| Token / Vai trò trong `tccore` (`Design 001`) | Nguồn ánh xạ chính xác từ `tsbook` (`Design 002`) |
| :--- | :--- |
| Token màu `canvas` | Màu hiện hành của hộp bao gần nhất (`frame_bg`) hoặc `surface.canvas` |
| Token màu `ink` | `ink.primary` |
| Token màu `primary` | `accent.primary` (tự động đổi theo `chapter_cycle`!) |
| Token màu `secondary` | `accent.secondary` |
| Token màu `accent` | `accent.tertiary` |
| Token màu `muted` | `ink.muted` |
| Token màu `axis` | `stroke.axis` |
| Token màu `grid` | `stroke.grid` |
| Token màu `fill` | `surface.highlight` (pha mềm theo chế độ `color`/`gray`/`dark`) |
| Độ dày nét `line` / `curve` | `stroke.medium` (`0.9pt`), `grid` dùng `stroke.hairline` (`0.35pt`), `curve.primary` dùng `1.15 × stroke.medium` |
| Phông chữ nhãn hình (`label`, `axis.label`, `legend`) | Phông `sans` hiện hành của style ở cỡ `\footnotesize` |
| Kích thước khung vẽ `layout.figure` | `0.78\linewidth` (trong luồng chính), `0.96\linewidth` (bên trong `\BookBeside`), hoặc `1.0\linewidth` (bên trong `\BookMarginFigure`) |
| Ngôn ngữ & định dạng số `locale` | Đồng bộ 1–1 với tùy chọn `lang` (`vi` → dấu phẩy thập phân; `en` → dấu chấm thập phân) |

| Mã | Luật Cầu nối `TeX-Compute` | Máy kiểm |
| :--- | :--- | :--- |
| **C1** | Tùy chọn `compute` chấp nhận đúng danh sách tên ngắn `{linalg, prob, set, seq, trig, stat, graph, func, geo}` (tương ứng `fastlinalg`..`fastgeo`) và từ khóa `all` (nạp đủ 9 gói). | `tscheck.py` (`rule_C1`) |
| **C2** | `tscore-compute` chỉ dùng API công khai của `tccore` (`\TCSetup`, `\TCDefineTheme`, `\TCTheme`, `\TCStyle`); CẤM chạm biến `\__tc_*` và CẤM định nghĩa lại các macro cũ `\tcClass*`. | `tscheck.py` (`rule_C2`) |
| **C3** | Khi tài liệu không bật `compute`, `tsbook` CẤM nạp `tccore` hay `tikz` (giữ thời gian nạp lạnh `≤ 0,25 s`). | `tsbench.py` (`rule_C3`) |
| **C4** | Mọi môi trường thu hẹp chiều rộng dòng (`BookExample`, `\BookBeside`, `\BookMarginFigure`, `\BookFigure[width=...]`) tự động cập nhật cục bộ `layout.figure` của `tccore` để hình vẽ không bao giờ tràn khung. | `compute-bridge-01.lvt` (`rule_C4`) |
| **C5** | Đổi `lang=vi|en` trong `tsbook` tự động đặt `\TCSetup{locale = vi|en}`. | `compute-bridge-01.lvt` (`rule_C5`) |
| **C6** | Ở chế độ `color=gray`, `tscore-compute` kích hoạt đồng thời bảng màu xám đã phân tách độ sáng OKLab và chế độ phân biệt nét đứt/liền (`mode = bw`) của `tccore`. | `compute-bridge-01.lvt` (`rule_C6`) |
| **C7** | Thiếu gói `fast<tên>.sty` khi người dùng yêu cầu `compute={<tên>}` phát lỗi chuẩn `missing-compute-package` chỉ dẫn lệnh đồng bộ. | `contract-compute-01.lvt` (`rule_C7`) |

---

## 11. Kiến trúc Tốc độ Ánh sáng & Giao thức `fasttex-daemon` / `TeX Editor` (`V1–V6`)

### 11.1 Nạp Hai Giai đoạn cho Precompiled Format (`tsbook.fmt`)

- Khi `fasttex-daemon` chạy lệnh khởi tạo format một lần:
  `lualatex -ini "&lualatex" "\def\TSBuildingFormat{1}\input{tsbook.cls}\dump"`
  `tsbook.cls` nạp sẵn toàn bộ `expl3`, `amsmath`, `fontspec`, `unicode-math`, tất cả 13 mô-đun `tscore-*` và biên dịch sẵn 6 mô-đun bytecode Lua `ts*.lua` vào ảnh bộ nhớ `tsbook.fmt`, dừng lại ngay trước bước chọn style.
- Khi biên dịch tài liệu thực tế với `&tsbook`, dòng `\documentclass[style=..., ...]{tsbook}` nhận ra cờ `\g_ts_format_loaded_bool = true` và chỉ gọi `\TSApplyOptions{...}` (nạp `tsstyle-<tên>.sty` dài ~60 dòng gán thanh ghi + phông của style) — cắt thời gian khởi động xuống **≤ 0,06 giây**!
- Trên mọi máy người dùng thông thường không có `tsbook.fmt`, cùng tệp `.tex` đó chạy thẳng bằng `lualatex` chuẩn không khác một bit kết quả!

### 11.2 Biên dịch Vi phân Khối Đang Sửa (`\TSFocusOnly` ≤ 50 ms)

Khi người dùng đang gõ bên trong một `BookExample` hoặc một `\BookSection` ở trang 320 trên `TeX Editor`:
- `fasttex-daemon` biên dịch bản xem trước tức thời bằng cách truyền dòng đầu `"\def\TSFocusRange{3150:3210}\input{main.tex}"`.
- `tsbook` đọc bộ đếm chương/mục/định lý/ví dụ gần nhất trước dòng `3150` từ `<job>.tsstate.lua`, bỏ qua toàn bộ văn bản ngoài đoạn `[3150, 3210]` ở tốc độ quét dòng Lua trong 3 ms, chỉ dàn trang đúng khối đang sửa và xuất PDF 1–2 trang trong **≤ 50 ms**!

### 11.3 Lược đồ `tsbook-schema.json` Tự động Cấp cho `TeX Editor`

`tsgen.py` tự động xuất `TeX Packages/TeX-Style Packages/Library/tsbook-schema.json` gồm:
- `version`: chuỗi SemVer.
- `class_options`: mảng các tùy chọn lớp, kiểu và lựa chọn hợp lệ.
- `styles`: mảng 15 hồ sơ `{ name, title_vi, title_en, category, layout, palette_preview: { canvas, ink, primary, secondary, highlight } }` để `TeX Editor` hiển thị bộ chọn Style trực quan kèm thẻ màu thật!
- `components`: mảng toàn bộ lệnh/môi trường `\Book...`, mẫu snippet hoàn chỉnh, danh sách khóa hợp lệ riêng từng lệnh và giải thích tiếng Việt/Anh cho hộp gợi ý thông minh (IntelliSense).

| Mã | Luật Tốc độ & Editor | Máy kiểm |
| :--- | :--- | :--- |
| **V1** | Mọi phông nạp bằng tên tệp `.otf` trực tiếp, 0 truy vấn quét danh mục phông hệ điều hành. | `tscheck.py` (`rule_V1`) |
| **V2** | Hỗ trợ song song chế độ nạp chuẩn `lualatex` và chế độ format dựng sẵn `tsbook.fmt` cho đầu ra PDF đồng nhất 100%. | `tsbench.py` (`rule_V2`) |
| **V3** | Các mô-đun phụ trợ ít gọi (`tsqrcode.lua`, bộ vẽ phiếu tô `answersheet`) chỉ khởi tạo lười khi lệnh tương ứng xuất hiện lần đầu. | `tscheck.py` (`rule_V3`) |
| **V4** | `tscore-frame` không bọc nội dung vào hộp đóng kín làm mất tọa độ dòng nguồn, bảo toàn SyncTeX chính xác tới từng dòng bên trong mọi hộp. | `tscheck.py` (`rule_V4`) |
| **V5** | `tsbook-schema.json` là tệp sinh kiểm tra bởi `tsgen.py --check` (hoặc xuất khi đồng bộ sang `TeX Editor`), đảm bảo giao diện Editor luôn khớp 100% với thư viện. | `tscheck.py` (`rule_V5`) |
| **V6** | CẤM sử dụng `\write18` / `os.execute` / `io.popen`; chạy hoàn toàn trong môi trường không `shell-escape`. | `tscheck.py` (`rule_V6`) |

---

## 12. Đặc tả Lược đồ `style.toml` & Máy Sinh Mã `tsgen.py` (`M1–M6`)

Mỗi tệp `styles/<tên>/style.toml` tuân thủ chính xác lược đồ đóng sau đây (mọi khóa thiếu sẽ nhận giá trị mặc định của `plain`; mọi khóa lạ hoặc giá trị sai kiểu bị `tsgen.py` từ chối ngay):

```toml
name        = "<kebab-case>"                # Bắt buộc, trùng tên thư mục styles/<name>
title_vi    = "<Tên tiếng Việt>"            # Bắt buộc
title_en    = "<English Title>"             # Bắt buộc
category    = "general | university-stem | highschool | olympiad | notebook"
layout      = "classic-wide | asymmetric-margin | cornell-split"
font_preset = "<1 trong 9 mã ở fonts.toml>"
handwriting = false                         # true nếu dùng thêm texgyrechorus-mediumitalic.otf

[tokens]                                    # Ghi đè bất kỳ token nào trong tokens.toml
"surface.canvas"    = "#FFFFFF"
"accent.primary"    = "#0B6FB0"
# ...
chapter_cycle       = []                    # Tùy chọn: danh sách mã hex xoay màu theo chương

[tokens.custom]                             # Tùy chọn: màu phụ có kiểm WCAG bắt buộc
# <tên> = { bg = "#RRGGBB", fg = "ink.primary" }

[chrome]
header_archetype = "clean-rule | edge-bar | chapter-tabs | top-band | academic-minimal"
footer_archetype = "outer-folio | centered-folio | rule-and-folio"
background       = "none | dot-grid | margin-divider | frame-border"
accent_color     = "accent.primary"         # Token màu dùng cho thanh mép / tab chương
bar_width        = "3mm"

[headings.part]
archetype   = "full-page | top-banner"
num_color   = "accent.primary"
title_color = "ink.primary"

[headings.chapter]
archetype   = "banner | number-tab | giant-numeral | split-hero | academic-centered | pill-frame"
badge_bg    = "accent.primary"
badge_fg    = "ink.on-accent"
title_color = "ink.primary"
rule_color  = "stroke.grid"
uppercase   = true

[headings.section]
archetype   = "pill-number | square-badge | underlined | left-bar | clean-inline"
badge_bg    = "accent.primary"
badge_fg    = "ink.on-accent"
title_color = "accent.primary"
uppercase   = false

[headings.subsection]
archetype   = "clean-inline | accent-dot | pill-outline"
num_color   = "accent.secondary"
title_color = "ink.primary"

[frames.<role>]                             # <role> thuộc: objectives, concept, theorem, proof,
                                            # formula, note, tip, warning, pitfall, feature,
                                            # summary, example, strategy, solution, hint,
                                            # exercise, problem, exam, markscheme
archetype    = "accent-bar | card-outline | header-band | floating-badge | minimal-rule | split-banner"
bg           = "surface.subtle"
border       = "stroke.grid"
accent       = "accent.primary"
title_color  = "accent.primary"
title_bg     = "surface.subtle"
icon         = "none | check | star | bulb | warn | pen | info"

[pedagogy]
step_style    = "two-column | numbered-rail | tagged-inline"
choice_marker = "circled | bold-dot | parenthesized"
write_grid    = "ruled | dots | blank"

[labels]                                    # Ghi đè nhãn song ngữ tùy ý từ danh mục nhãn chuẩn
# <key> = { vi = "...", en = "..." }

[features]                                  # Khai báo các loại BookFeature[type=...] đặc trưng
# <type> = { vi = "...", en = "...", accent = "accent.secondary", icon = "star" }
```

| Mã | Luật Máy Sinh Mã | Máy kiểm |
| :--- | :--- | :--- |
| **M1** | `python3 tools/tsgen.py` đọc `VERSION`, `tokens.toml`, `keys.toml`, `components.toml`, `fonts.toml` và 15 `styles/*/style.toml` để sinh toàn bộ tệp `SINH` một cách tất định (cùng đầu vào → giống hệt từng byte). | `tsgen.py --check` (`rule_M1`) |
| **M2** | `tsgen.py` thực thi kiểm định kiểu, kiểm tên phông và kiểm độ tương phản WCAG 2.2 ở cả 4 chế độ trước khi ghi bất kỳ tệp `.dtx` nào. | `tsgen.py` (`rule_M2`) |
| **M3** | Chuỗi tiếng Việt trong `*.toml` được chuẩn hóa Unicode NFC và chuyển khoảng trắng thành `~` an toàn khi sinh vào chuỗi thông báo/nhãn `expl3`. | `tsgen.py` (`rule_M3`) |
| **M4** | `conformance.tex` sinh tự động cho mỗi style PHẢI gọi đủ 100% thành phần trong `components.toml` để mọi style luôn chịu cùng một bài thử tải toàn diện. | `tscheck.py` (`rule_M4`) |
| **M5** | Các `style.toml` hoàn toàn phẳng và độc lập với nhau (chỉ kế thừa mặc định từ `tokens.toml` của lõi), sửa một style không bao giờ ảnh hưởng style khác. | `tscheck.py` (`rule_M5`) |
| **M6** | Mọi tệp `.dtx` do `tsgen.py` sinh ra đều dựng được PDF tài liệu kỹ thuật sạch cảnh báo qua `l3build doc` (bảng khóa/token tự chia trang không gây `Overfull`). | `tscheck.py full` (`rule_M6`) |

---

## 13. Hồ sơ Thiết kế Chính xác của Toàn bộ 15 Style Xuất bản

Tất cả 15 mã màu và cặp phông dưới đây đã được chuẩn hóa từ đặc tả gốc và tinh chỉnh độ sáng để **đạt 100% WCAG ≥ 4,5:1 ở cả 4 chế độ** và **100% dùng phông có sẵn trên CI TeX Live**:

| # | Style | Layout | `font_preset` | `accent.primary` | `accent.secondary` | `accent.tertiary` | `chapter_cycle` | Đầu trang (`chrome`) | Mở chương (`chapter`) | Khung chủ đạo (`theorem` / `example`) | Đặc trưng sư phạm (`pedagogy`) |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :--- |
| 0 | **`plain`** | `classic-wide` | `termes` | `#1D4ED8` | `#0F6B63` | `#8A3B0C` | — | `clean-rule` | `academic-centered` | `accent-bar` / `minimal-rule` | `two-column`, `parenthesized`, `ruled` |
| 1 | **`calculus-classic`** | `asymmetric-margin` (`outer=54mm`) | `pagella` | `#9B1B30` | `#005F87` | `#7D5600` | — | `clean-rule` | `split-hero` | `card-outline` / `accent-bar` | `two-column`, `parenthesized`, `ruled` |
| 2 | **`calculus-modern`** | `asymmetric-margin` (`outer=52mm`) | `libertinus-heros` | `#0B5E96` | `#A31D1D` | `#1E6B34` | — | `edge-bar` (`3mm` đỏ) | `number-tab` | `card-outline` / `minimal-rule` | `two-column`, `circled`, `ruled` |
| 3 | **`further-pure`** | `asymmetric-margin` (`outer=44mm`) | `termes` | `#006375` | `#005899` | `#A33B00` | — | `chapter-tabs` | `giant-numeral` | `floating-badge` / `header-band` | `two-column`, `bold-dot`, `ruled` |
| 4 | **`pure-mathematics`** | `asymmetric-margin` (`outer=48mm`) | `source-libertinus` | `#0E637C` | `#005F73` | `#964300` | — | `top-band` | `split-hero` | `header-band` / `floating-badge` | `two-column`, `bold-dot`, `ruled` |
| 5 | **`math-coursebook`** | `asymmetric-margin` (`outer=48mm`) | `source-libertinus` | `#006661` | `#24529E` | `#993B17` | `["#006661", "#6E358B", "#993B17"]` | `chapter-tabs` | `pill-frame` | `header-band` / `split-banner` | `numbered-rail`, `circled`, `ruled` |
| 6 | **`math-lower-secondary`** | `asymmetric-margin` (`outer=46mm`) | `schola-franklin` (`+handwriting`) | `#015584` | `#1F4799` | `#9E262C` | — | `top-band` (`frame-border`) | `pill-frame` | `split-banner` / `floating-badge` | `numbered-rail`, `circled`, `dots` |
| 7 | **`math-topics`** | `asymmetric-margin` (`outer=54mm`) | `pagella-fira` | `#475E00` | `#245A94` | `#964300` | `["#475E00", "#006655", "#005E94", "#7D3582", "#963F00"]` | `chapter-tabs` | `pill-frame` | `floating-badge` / `accent-bar` | `tagged-inline`, `circled`, `ruled` |
| 8 | **`highschool-vn`** | `classic-wide` | `latin-modern` | `#163040` | `#144B73` | `#805112` | — | `clean-rule` (`part=top-banner`) | `giant-numeral` | `header-band` / `minimal-rule` | `tagged-inline`, `circled`, `ruled` |
| 9 | **`solution-manual`** | `classic-wide` | `sans-modern` | `#14325F` | `#006945` | `#B01E2B` | — | `clean-rule` | `banner` | `minimal-rule` / `split-banner` | `numbered-rail`, `circled`, `ruled` |
| 10 | **`olympiad-contest`** | `classic-wide` | `latin-modern` | `#14274E` | `#785720` | `#8A3B12` | — | `academic-minimal` | `academic-centered` | `card-outline` / `minimal-rule` | `two-column`, `parenthesized`, `blank` |
| 11 | **`olympiad-topic`** | `classic-wide` | `pagella` | `#0A3D6B` | `#006359` | `#A6320A` | — | `clean-rule` | `banner` | `minimal-rule` / `accent-bar` | `two-column`, `parenthesized`, `blank` |
| 12 | **`physics-university`** | `asymmetric-margin` (`outer=46mm`) | `source-libertinus` | `#0F3D5E` | `#155373` | `#AD2914` | — | `top-band` | `split-hero` | `floating-badge` / `header-band` | `numbered-rail`, `bold-dot`, `ruled` |
| 13 | **`physics-diploma`** | `asymmetric-margin` (`outer=46mm`) | `source-libertinus` | `#33690F` | `#222282` | `#964300` | `["#33690F", "#006928", "#00636E", "#00549E", "#585299"]` | `edge-bar` | `pill-frame` | `split-banner` / `card-outline` | `two-column`, `bold-dot`, `ruled` |
| 14 | **`cornell`** | `cornell-split` (`cue=42mm`) | `libertinus-fira` | `#3B31B8` | `#04694B` | `#963E08` | — | `chapter-tabs` (`margin-divider`) | `giant-numeral` | `card-outline` / `header-band` | `tagged-inline`, `circled`, `dots` |

---

## 14. Tiếp cận Toàn cầu, PDF/UA-2 & Chuẩn Thông báo Lỗi (`Q1–Q7`, `E1–E4`)

### 14.1 Chuẩn Ấn phẩm & PDF/UA-2 (`Q1–Q7`)

| Mã | Luật Chất lượng Ấn phẩm & Tiếp cận | Máy kiểm |
| :--- | :--- | :--- |
| **Q1** | **15/15 style** biên dịch thành công, 0 lỗi/cảnh báo `tagpdf` khi đặt `\DocumentMetadata{lang=vi, pdfstandard=ua-2, tagging=on}` trước `\documentclass`. | `tscheck.py ua2` (`rule_Q1`) |
| **Q2** | `\BookFigure` và `\BookMarginFigure` bắt buộc có khóa `alt` không rỗng (ở chế độ thường thiếu `alt` báo lỗi `missing-alt`; ở `draft=true` hạ xuống cảnh báo). | `tscheck.py` (`rule_Q2`) |
| **Q3** | Tự động ghi XMP metadata (`Title`, `Author`, `Language`, `Subject`) và cây PDF Bookmarks Unicode tiếng Việt sạch (dùng `\texorpdfstring` tự động ở tầng lõi). | `a11y-01.lvt` (`rule_Q3`) |
| **Q4** | Không thành phần nào phân biệt nghĩa chỉ bằng màu sắc: mọi hộp cảnh báo/mẹo/định lý/đáp án đúng đều kèm nhãn chữ hoặc biểu tượng vector hình học khác nhau. | `tscheck.py` (`rule_Q4`) |
| **Q5** | Toàn bộ 15 tệp `examples/showcase.tex` là tác phẩm toán – lý nguyên bản, đúng kiến thức khoa học, không có `Lorem ipsum`, không sao chép văn bản có bản quyền, và trình diễn tối thiểu 20 thành phần ngữ nghĩa đặc trưng. | `tscheck.py` (`rule_Q5`) |
| **Q6** | Bật tinh chỉnh độ giãn vi mô chữ (`protrusion` & `expansion` của LuaTeX cho phông chính) để không trang nào của `conformance.tex` và `showcase.tex` bị `Overfull \hbox > 0,5 pt`. | `tscheck.py` (`rule_Q6`) |
| **Q7** | Tổng dung lượng tệp nguồn của mỗi thư mục `styles/<tên>/` trong Git **≤ 500 KB** (không lưu PDF/PNG nặng trong Git). | `tscheck.py` (`rule_Q7`) |

### 14.2 Danh mục Thông báo Lỗi Chuẩn (`E1–E4`)

Mọi lỗi phát qua `\ts_msg_error:nnn {<mã>} {<arg1>} {<arg2>}` (hỗ trợ chuyển sang `warning` trong chế độ test hợp đồng `on-error=warning` để tuân thủ luật `T10` không sinh dòng `!` trong `.tlg`):

- `engine-unsupported`: Chỉ hỗ trợ LuaLaTeX (`Compile with lualatex`).
- `unknown-style`: Không tìm thấy style `#1` (`tsstyle-#1.sty`).
- `unknown-option` / `bad-option-value`: Tùy chọn lớp lạ hoặc giá trị ngoài tập `choice`.
- `unknown-key` / `missing-key` / `bad-key-value`: Khóa lạ trên lệnh `#1`, thiếu khóa bắt buộc `#2!`, hoặc sai kiểu dữ liệu (`int`, `dim`, `fp`, `bool`, `choice`).
- `unknown-token`: Truy cập token chưa khai báo `#1`.
- `missing-alt`: Hình minh họa thiếu văn bản thay thế `alt={...}` cho chuẩn tiếp cận.
- `missing-compute-package` / `unknown-compute-package`: Tên gói compute không hợp lệ hoặc chưa đồng bộ.
- `score-mismatch`: Tổng điểm các câu (`#1`) khác tổng điểm khai báo trên đề (`#2`).

| Mã | Luật Xử lý Lỗi | Máy kiểm |
| :--- | :--- | :--- |
| **E1** | Mọi lỗi người dùng đi qua `tscore-msg` với đúng danh mục mã trên, có bản dịch `vi` và `en` đầy đủ. | `tscheck.py` (`rule_E1`) |
| **E2** | Lõi hỗ trợ khóa cấu hình kiểm thử `\BookSetup{on-error = error \| warning}` để test hợp đồng bắt và kiểm thông điệp lỗi trong `.tlg` mà không dừng trình biên dịch bằng `!`. | `msg-01.lvt` (`rule_E2`) |
| **E3** | Gặp khóa không hợp lệ trong một lệnh, giao dịch của lệnh đó hủy bỏ sạch và khôi phục trạng thái ngăn xếp trước khi báo lỗi. | `contract-atomic-01.lvt` (`rule_E3`) |
| **E4** | Thông báo lỗi CẤM chứa ký tự `\` thô của tên lệnh làm kích hoạt nhầm bộ quét phụ thuộc (viết `'BookFigure'`, không viết `\BookFigure`). | `tscheck.py` (`rule_E4`) |

---

## 15. Hệ thống Cổng Kiểm chứng Tự động (`T1–T10`)

| Mã | Cổng kiểm thử | Nội dung thực thi trên CI | Máy kiểm |
| :--- | :--- | :--- | :--- |
| **T1** | **Unit Test `.lvt`/`.tlg`** | Mọi mô-đun `core/src/tscore-*.dtx` có ít nhất một tệp `core/testfiles/<module>-01.lvt` chạy trên `l3build check -e luatex` (2 bản TeX Live: `latest` & `2025`). | `tscheck.py full` |
| **T2** | **Độ phủ 100%** | 100% thành phần trong `components.toml`, khóa trong `keys.toml`, token trong `tokens.toml`, mã lỗi trong `tscore-msg` xuất hiện trong ít nhất một `.lvt`. | `tscheck.py` (`rule_T2`) |
| **T3** | **Test Hợp đồng Sinh tự động** | `tsgen.py` tự sinh `contract-load-01`, `contract-keys-01`, `contract-nesting-01`, `contract-modes-01`, `contract-refs-01`, `contract-compute-01`. | `tsgen.py` + `l3build` |
| **T4** | **Ma trận Bất biến `60/60`** | Dựng `conformance.tex` trên 15 style × 4 tổ hợp chế độ (`screen+color`, `print+color`, `screen+gray`, `screen+dark`): 0 lỗi, 0 cảnh báo, 0 `Overfull > 0,5 pt`. | `tscheck.py matrix` |
| **T5** | **Cổng PDF/UA-2** | Dựng `conformance.tex` với `\DocumentMetadata{lang=vi, pdfstandard=ua-2, tagging=on}` trên cả 15 style: 0 lỗi `tagpdf`, cân bằng 100% cây thẻ. | `tscheck.py ua2` |
| **T6** | **Cổng Cộng sinh Compute** | Dựng bài thử nhúng cả 9 gói `fast*` (`TeX-Compute Library`) trong `tsbook` ở `color`, `gray`, `dark`, xác minh hình vẽ đổi màu theo `style.toml` và `chapter_cycle`. | `tscheck.py compute` |
| **T7** | **Hồi quy Ảnh & Nhạy Theme** | `tsvisual.py` kết xuất `conformance.tex` và `showcase.tex` ở `72 DPI`, kiểm không có trang trống (`≥ 0,2%` khác nền), kiểm đổi theme thử nghiệm (`≥ 1,0%` điểm ảnh đổi), và khớp MD5 `testfiles/figures.md5`. | `tsvisual.py` |
| **T8** | **Cài Phẳng Sạch** | Đồng bộ qua `scripts/sync-packages.mjs` vào thư mục tạm trống rỗng và biên dịch `showcase.tex` chỉ với thư mục phẳng đó trong `TEXINPUTS`. | `tscheck.py install` |
| **T9** | **Cổng Hiệu năng Vật lý** | `tsbench.py` đo G2 (`load.tex ≤ 0,25 s`), G3 (`book-100p.tex ≤ 1,50 s`), G4 (`live-block.tex ≤ 50 ms`) và so với `bench/baseline.json`. | `tsbench.py` (job `perf`) |
| **T10** | **Tinh khiết `.tlg`** | CẤM mọi dòng bắt đầu bằng `!` hoặc chứa `LaTeX Warning` / `Package Warning` trong mọi tệp `.tlg` lưu vào Git. | `tscheck.py` (`rule_T10`) |

---

## 16. Chiến lược Bất tử Hóa 50 Năm

1. **Đứng trên đá tảng, không đứng trên cát:** Toàn bộ thư viện chỉ dựa vào 3 chuẩn công nghiệp bất biến: **hạt nhân `expl3` / `lttagging` của LaTeX Project**, **API C/Lua gốc của LuaTeX (`node`, `pdf`, `tex`)**, và **chuẩn ISO 32000 PDF + OpenType**. Không một gói cộng đồng dễ vỡ nào (`tcolorbox`, `titlesec`, `fancyhdr`, `etoolbox`...) nằm trên đường găng.
2. **Tri thức thẩm mỹ tách khỏi máy thực thi:** Toàn bộ 15 phong cách sách nằm trong 15 tệp `style.toml` thuần dữ liệu có lược đồ chặt chẽ. Dù nhiều thập kỷ sau công nghệ kết xuất tiến lên thế hệ mới, chỉ cần viết một bộ phát mã mới đọc `style.toml` và `components.toml`, mọi cuốn sách và mọi style đều trường tồn nguyên vẹn.

---

## 17. Danh mục Cố ý Bỏ ("Một Nghìn Lời Từ Chối")

| Bị loại bỏ vĩnh viễn | Lý do kỹ thuật dứt khoát |
| :--- | :--- |
| `tcolorbox`, `mdframed`, `tikz[remember picture,overlay]` | Chậm gấp 40–80 lần luồng PDF gốc và phá vỡ thẻ đoạn PDF/UA-2. |
| `titlesec`, `fancyhdr`, `emptypage`, `zref-savepos`, `qrcode.sty` | Gãy dưới `\DocumentMetadata`, tốn nhiều lượt `.aux` hoặc quá chậm. |
| Nhánh hỗ trợ `pdflatex` / `xelatex` cho `tsbook` | Cản trở thao tác trực tiếp trên node list Lua, Form XObject và OpenType tiếng Việt. |
| `\ExplSyntaxOff`, `\def`, `\newcommand` trong mã nguồn gói | Không thể kiểm chứng tĩnh, dễ rò rỉ khoảng trắng và biến toàn cục. |
| Túi khóa chung một đống cho mọi lệnh | Gây lọt khóa sai và rò rỉ trạng thái giữa các hộp lồng nhau. |
| Tệp mã TeX viết tay riêng trong từng `styles/<tên>/src/` | Phá vỡ tính đồng bộ; mọi nguyên mẫu phải nằm trong `core/` và cấu hình qua `style.toml`. |
| Lệnh tiền tố riêng từng sách (`\st*`, `\sm*`, `\cp*`) & bí danh tương thích cũ | Khóa chết bản thảo vào một style; chỉ dùng duy nhất hệ lệnh `\Book*`. |
| Phông thương mại hoặc quét phông hệ điều hành | Làm mất tính tái lập tất định trên máy khác và trên đám mây. |

---

## 18. Bảng Tra Toàn bộ 106 Mã Luật Kiểm chứng Tự động

| Nhóm Luật | Dải Mã | Số lượng | Mục | Công cụ thực thi |
| :--- | :---: | :---: | :---: | :--- |
| Mục tiêu Vật lý | `G1–G8` | 8 | §1 | `tscheck.py`, `tsbench.py`, `tsvisual.py` |
| Định luật Tiên đề | `Đ1–Đ10` | 10 | §2 | Tiên đề kiến trúc gốc |
| Kiến trúc Phân tầng | `A1–A7` | 7 | §4 | `tscheck.py fast` |
| Cấu trúc & Tệp nguồn | `S1–S8` | 8 | §5 | `tscheck.py fast` |
| Ngôn ngữ & Giao dịch | `U1–U10` | 10 | §6 | `tscheck.py fast` + `contract-*.lvt` |
| Token, Màu & Kho Phông | `K1–K10` | 10 | §7 | `tsgen.py` + `tscheck.py fast` |
| Động cơ Khung Vector PDF | `F1–F8` | 8 | §8 | `tscheck.py` + `frame-*.lvt` |
| Dàn trang, Lề & Kho Trạng thái | `L1–L9` | 9 | §9 | `tscheck.py` + `layout/margin/qr-*.lvt` |
| Cầu nối `TeX-Compute` | `C1–C7` | 7 | §10 | `tscheck.py` + `compute-bridge-*.lvt` |
| Tốc độ & Tích hợp Editor | `V1–V6` | 6 | §11 | `tsbench.py` + `tscheck.py` |
| Máy Sinh Mã & `style.toml` | `M1–M6` | 6 | §12 | `tsgen.py --check` + `l3build doc` |
| Tiếp cận, PDF/UA-2 & Lỗi chuẩn | `Q1–Q7`, `E1–E4` | 11 | §14 | `tscheck.py ua2` + `msg-01.lvt` |
| Cổng Kiểm thử CI | `T1–T10` | 10 | §15 | Workflow CI `ts-library.yml` |
| **Tổng cộng** | | **110 mục (100 mã kiểm máy)** | | **Một hàm `rule_<mã>` cho mỗi mã luật** |

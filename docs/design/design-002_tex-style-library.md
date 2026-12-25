# Design 002: Kiến trúc & Đặc tả Tuyệt đối Thư viện `TeX-Style` (`tsbook` v2)

> **Ngày:** 2026-12-25 · **Trạng thái:** Đặc tả Kiến trúc Chuẩn (Thế hệ 2 — Bản Bất Tử)
> **Phạm vi:** Toàn bộ `TeX Packages/TeX-Style Packages/Library/` (`core/`, 15 `styles/*`, `tools/`), cầu nối cộng sinh với [`TeX-Compute Library`](design-001_tex-compute-library.md) (`tccore` + 9 gói `*Compute`), và giao thức tốc độ cao với `TeX Editor` (`fasttex-daemon`).
> **Căn cứ:** [ADR-001](adr-001_tex-style-rebuild.md), [Kiểm kê thành phần](component-inventory.md), [Design-001 (`TeX-Compute`)](design-001_tex-compute-library.md), [Review-003](../reviews/review-003_tex-style-packages.md), [Review-011](../reviews/review-011_style-p6.md).

---

## Lời mở đầu: Triết lý Thiết kế

Một hệ thống xuất bản sách khoa học vĩ đại phải đạt tới sự giao thoa của hai cực tưởng chừng đối lập:

1. **Sự tinh khiết tuyệt đối về thẩm mỹ và trải nghiệm (Tinh thần Nghệ nhân):** Người viết sách chỉ viết *ý niệm* — chương, định lý, ví dụ, lời giải, hình vẽ, đề thi — bằng một ngôn ngữ ngữ nghĩa duy nhất, trong sáng như pha lê. Không một mã màu, không một số đo milimét, không một câu lệnh trang trí nào được phép lọt vào bản thảo. Chỉ cần đổi **một từ duy nhất** (`style=calculus-modern` sang `style=olympiad-contest` hay `style=cornell`), toàn bộ cuốn sách 600 trang lập tức khoác lên một diện mạo thị giác mới ở đẳng cấp nhà xuất bản quốc tế, không vỡ một dòng, không lệch một tham chiếu, và mọi hình vẽ từ `TeX-Compute` tự động hòa hợp màu sắc, phông chữ, độ dày nét như được cùng một họa sĩ chế bản vẽ tay.
2. **Sự tàn nhẫn của vật lý nguyên lý gốc (Tinh thần Kỹ nghệ Tốc độ Ánh sáng):** Bộ phận tốt nhất là bộ phận không tồn tại. Gói phụ thuộc an toàn nhất và nhanh nhất là gói không bao giờ được nạp. Thế hệ `TeX-Style` trước chậm và dễ vỡ không phải vì TeX chậm, mà vì mỗi hộp văn bản phải gánh cả bộ máy `tcolorbox` + `TikZ`, mỗi đầu trang phải gọi `tikz[remember picture, overlay]`, mỗi tiêu đề đi qua `titlesec` cũ kỹ làm gãy cấu trúc PDF/UA-2. Khi lột bỏ hoàn toàn các tầng trung gian thế kỷ cũ và vẽ khung, nền, thanh nhấn, tab chương trực tiếp bằng **luồng toán tử đồ họa vector PDF gốc (`pdf_literal` / Form XObject) ngay trên danh sách nút (node list) của LuaTeX**, tốc độ dựng trang tăng **20 đến 100 lần**, còn tuổi thọ kiến trúc kéo dài hàng thập kỷ vì chỉ đứng trên chuẩn ISO PDF, Unicode, OpenType và hạt nhân `expl3` + LuaTeX.

**Cách đọc tài liệu này:**
- **PHẢI** và **CẤM** là luật cứng. Mỗi luật có mã định danh duy nhất và một hàm kiểm tự động `rule_<mã>` trong `tools/tscheck.py`.
- Thứ tự ưu tiên bất khả xâm phạm khi có xung đột: **Đúng ngữ nghĩa & Chuẩn xuất bản → Bền vững dài hạn → Dự đoán được → Nhanh như ánh sáng → Gọn**.

---

## 1. Tám Mục tiêu Vật lý Đo được (`G1–G8`)

Không một lời khen nào có giá trị nếu không đi kèm con số đo tự động trên CI mỗi lần đẩy mã.

| Mã | Mục tiêu | Ngưỡng cứng | Công cụ kiểm tự động |
| :--- | :--- | :--- | :--- |
| **G1** | **Bất biến bản thảo** | 100% tài liệu chuẩn biên dịch thành công trên mọi style (`15/15`) và mọi chế độ (`screen`, `print`, `gray`, `dark`) mà **không sửa một ký tự nào** trong thân tài liệu | `tscheck.py matrix` |
| **G2** | **Tốc độ nạp lạnh** | `lualatex` tiêu chuẩn nạp `\documentclass[style=<tên>]{tsbook}` trên tài liệu rỗng **≤ 0,25 s**; nạp qua `tsbook.fmt` (precompiled format) **≤ 0,06 s** | `tsbench.py load` |
| **G3** | **Tốc độ dựng sách** | Sách chuẩn 100 trang (300 hộp sư phạm, 100 công thức, 40 hình/bảng) dựng lạnh **≤ 1,50 s** (**≥ 65 trang/giây**); qua `fasttex-daemon` + `tsbook.fmt` đạt **≥ 200 trang/giây** | `tsbench.py throughput` |
| **G4** | **Phản hồi tức thời** | Biên dịch vi phân 1 khối / 1 trang đang sửa trong `fasttex-daemon` **≤ 50 ms** từ lúc gõ phím đến khi có PDF mới | `tsbench.py live` |
| **G5** | **Sạch tuyệt đối** | **0 lỗi, 0 cảnh báo** font/hyperref/rerun, **0 `Overfull \hbox` > 0,5 pt**, **0 `Underfull \vbox` xấu** trên toàn bộ test và showcase | `tscheck.py logs` |
| **G6** | **Cộng sinh Compute** | 100% hình vẽ của 9 gói `*Compute` khi đặt trong `tsbook` tự động nhận đúng bảng màu, phông chữ, cỡ chữ và chế độ `gray`/`dark` của style đang dùng mà không cần khai báo thêm | `tscheck.py compute-bridge` |
| **G7** | **Chuẩn xuất bản & Tiếp cận** | 100% style biên dịch sạch với `\DocumentMetadata{lang=vi, pdfstandard=ua-2, tagging=on}`; tỷ lệ tương phản chữ/nền đạt **≥ 4,5:1** (chữ thường) và **≥ 3,0:1** (đồ họa/tiêu đề lớn) | `tscheck.py a11y` |
| **G8** | **Chống hồi quy thị giác** | 100% trang của `conformance.tex` và `showcase.tex` khớp băm điểm ảnh chuẩn; mọi thay đổi token phải làm thay đổi ảnh theo đúng vùng ngữ nghĩa | `tsvisual.py` |

---

## 2. Mười Định luật Bất biến (`Đ1–Đ10`)

Mọi quy tắc chi tiết ở các mục sau đều là hệ quả tất yếu của mười định luật này:

| # | Định luật | Hệ quả kiến trúc |
| :---: | :--- | :--- |
| **Đ1** | **Một nguồn khai báo duy nhất.** Cái gì biểu diễn được bằng dữ liệu thì CẤM viết bằng mã lệnh. | Toàn bộ từ điển khóa (`keys.toml`), hợp đồng thành phần (`components.toml`), bảng token gốc (`tokens.toml`), và 90% định nghĩa của mỗi style (`style.toml`) đều là dữ liệu thuần; `tsgen.py` sinh toàn bộ mã `expl3`, tài liệu tra cứu và bộ test hợp đồng. |
| **Đ2** | **Nội dung mù hình thức.** Bản thảo `.tex` chỉ biết *cái gì*, tuyệt đối không biết *trông như thế nào*. | Thân tài liệu chỉ dùng 38 thành phần `\Book...` / `Book...`. Cấm hoàn toàn `\color`, `\vspace`, `\newpage` thủ công hay tên lệnh riêng của một style trong bản thảo. |
| **Đ3** | **Loại bỏ tầng trung gian cũ.** Không đứng trên các gói trang trí LaTeX2e thập niên 1990–2000 vốn nặng, chậm và xung đột PDF gắn thẻ. | **Xóa sổ `tcolorbox`, `tikz[remember picture,overlay]`, `titlesec`, `fancyhdr`, `emptypage`, `zref-savepos`** khỏi lõi và mọi style. Hạt nhân `tscore` tự chủ hoàn toàn bằng `expl3` + LuaTeX callbacks + PDF vector streams. |
| **Đ4** | **Đồ họa trang là luồng PDF gốc.** Hình chữ nhật, góc bo, thanh màu, đường kẻ, lưới chấm, tab chương là toán tử PDF 2D cơ bản, không phải bức tranh TikZ. | `tsframe.lua` và `tspage.lua` phun trực tiếp toán tử PDF (`q`, `rg`, `RG`, `w`, `m`, `l`, `c`, `re`, `f`, `S`, `Q`) và tái sử dụng PDF Form XObject — tốn micro-giây thay vì mili-giây. |
| **Đ5** | **Một động cơ, một chuẩn phông.** Chỉ hỗ trợ **LuaLaTeX** + Unicode + phông OpenType tự do có sẵn trong TeX Live với đầy đủ dấu tiếng Việt. | Không một dòng nhánh rẽ `pdftex`/`xetex`; truy cập trực tiếp cây nút (node tree), bảng glyph OpenType và bộ nhớ Lua. |
| **Đ6** | **Giao dịch ngữ nghĩa khép kín.** Mỗi môi trường và lệnh mở ra một phạm vi khóa riêng, tự động kiểm kiểu, hoàn nguyên sạch khi đóng. | Không dùng biến toàn cục dùng chung kiểu `tsbook / block` cũ; truyền khóa bất hợp pháp vào bất kỳ lệnh nào lập tức bị bắt lỗi ngay tại vỏ lệnh T1. |
| **Đ7** | **Một vũ trụ Token cho cả Style và Compute.** Không tồn tại hai hệ thống màu hay hai hệ thống phông trong cùng một trang sách. | `tscore-tokens` đồng bộ trực tiếp sang `tccore-theme` ngay tại thời điểm chọn style hoặc đổi theme giữa tài liệu. |
| **Đ8** | **Hội tụ tối đa hai lượt (Deterministic 2-Pass).** Dàn trang, lề, mục lục, đáp án cuối sách phải hội tụ tuyệt đối sau tối đa 2 lượt chạy (hoặc 1 lượt khi ấm cache trong daemon). | Một tệp trạng thái có cấu trúc duy nhất `<jobname>.tsstate.lua` thay cho hàng chục tệp `.aux`, `.toc`, `.sol`, `.ans` rời rạc. |
| **Đ9** | **Máy kiểm 100%, không tin trí nhớ con người.** Mọi luật thiết kế đều có mã và bộ kiểm tra tĩnh + động chạy dưới 2 giây. | Không style nào có thể lách luật bằng `\ExplSyntaxOff` hay định nghĩa màu lậu. |
| **Đ10** | **Nhỏ, phẳng, bất khả xâm phạm.** Mỗi tệp nguồn `.dtx` ≤ 500 dòng mã, mỗi hàm ≤ 50 dòng, một `style.toml` đọc trọn trong 2 phút. | Bất kỳ kỹ sư hay AI agent nào cũng có thể hiểu toàn bộ một style, sửa đổi hoặc tạo style mới chuẩn xuất bản trong vài phút. |

---

## 3. Giải phẫu Nguyên lý Gốc: Xóa bỏ 4 Nút Cổ Chai Thế Hệ Cũ

Để chạy với tốc độ ánh sáng và tồn tại bền vững hàng thập kỷ, `tsbook` v2 giải quyết tận gốc 5 điểm nghẽn vật lý của thế hệ trước:

| Thành phần | Thế hệ trước (`TSS` 2.0 sơ khởi) | Hệ lụy thực tế đã đo | Thế hệ mới (`Design 002` — Nguyên lý gốc) | Đột phá đạt được |
| :--- | :--- | :--- | :--- | :--- |
| **Hộp sư phạm ngắt trang** (`Example`, `Theorem`, `Note`...) | `tcolorbox` (`enhanced`, `breakable`, `skins`) kéo theo toàn bộ `pgf`/`tikz` | 500 hộp = 500+ bức tranh TikZ con; ngốn 70% thời gian biên dịch; làm lệch thẻ mở/đóng đoạn của `tagpdf` | **`tscore-frame` (`tsframe.lua`)**: Đo đạc trên danh sách nút dọc của LuaTeX, chèn `pdf_literal` vẽ nền, viền, góc bo Bézier ngay lúc đóng hộp trang | **Nhanh hơn 40–80 lần**; ngắt trang mượt tự nhiên như văn bản thường; bảo toàn 100% cây thẻ PDF/UA-2 |
| **Trang trí lề trang, tab chương, lưới chấm** | `\begin{tikzpicture}[remember picture, overlay]` đặt trong `fancyhdr` mỗi trang | Mỗi trang buộc ghi tọa độ vào `.aux` và khởi động máy tính PGF; sách 400 trang gọi TikZ 400 lần | **`tscore-page` (`tspage.lua`)**: Biên dịch thanh lề, tab chương, lưới chấm thành **PDF Form XObject** một lần duy nhất, gắn vào móc `shipout/background` | **Chi phí mỗi trang ~0,02 ms**; giảm dung lượng tệp PDF 30–60% nhờ dùng lại XObject |
| **Tiêu đề phần, chương, mục** | Gói `titlesec` (`\titleformat`, `\titleclass`) + `\ExplSyntaxOff` | Làm gãy `\DocumentMetadata` (`highschool-vn` lỗi `\titleclass`); mỗi style viết mã LaTeX2e thô không kiểm soát được | **`tscore-headings`**: 100% `expl3` + `l3coffins` + móc phân mục chuẩn của nhân LaTeX hiện đại, điều khiển qua 6 khuôn bố cục khai báo trong `style.toml` | **Tương thích 100% PDF/UA-2**, căn chỉnh chính xác tới 0,01 pt bằng quan tài (`coffin`), 0 dòng LaTeX2e thô |
| **Ghi chú lề & Hình lề** | `zref-abspage` + `zref-savepos` ghi hàng nghìn nhãn vào `.aux` | Cần 3–4 lượt chạy mới hết đè chữ; tốn bộ nhớ chuỗi TeX | **`tscore-margin` (`tsmargin.lua`)**: Gắn thuộc tính Lua (`attribute`) vào nút neo; bộ giải quy hoạch động đẩy lề chống va chạm **ngay trong 1 lượt `pre_output_filter`** | **Chống đè chữ ngay từ lượt chạy đầu tiên**; 0 nhãn rác trong `.aux` |
| **Định nghĩa một Style** | Viết tay 80–200 dòng `.sty` trộn lẫn `\ExplSyntaxOff`, `\tcbset`, `\fancyhf`, `\definecolor` tự phát | Khó nâng cấp đồng loạt; màu tự đặt (`tscmGreen`, `tscnDark`) thoát khỏi chế độ `gray`/`dark` và kiểm tra tương phản | **`style.toml` + `tsgen.py`**: Khai báo thuần dữ liệu (token, phông, lưới, công thức khung, đầu trang); mọi màu phụ bắt buộc khai trong bảng mở rộng có kiểm tương phản | **Đồng bộ 100% giữa 15+ style**; nâng cấp lõi tự động nâng cấp mọi style |

---

## 4. Kiến trúc 4 Tầng Tuyệt đối (`A1–A6`)

```mermaid
flowchart TD
    Author["Tác giả Sách / Đề thi<br/>Chỉ dùng 38 lệnh & môi trường ngữ nghĩa \Book... / Book..."]
    T1["Tầng 1 · Vỏ Giao diện & Hợp đồng (SINH bởi tsgen.py)<br/>tsbook-api.dtx: Đọc khóa theo đúng thành phần → Kiểm kiểu → Mở giao dịch → Gắn thẻ PDF/UA"]
    T2["Tầng 2 · Bản Thiết kế Style (KHAI BÁO style.toml → SINH tsstyle-*.dtx)<br/>Ghi đè Token · Chọn Khuôn Chương/Đầu trang/Hộp · Tối đa 1 tệp recipe expl3 tùy chọn"]
    T3["Tầng 3 · Hạt nhân Trình bày tscore (expl3 thuần khiết)<br/>tokens · fonts · lang · layout · headings · boxes · exercises · floats · math · toc · index · a11y"]
    T4["Tầng 4 · Động cơ Vật lý Lua-PDF & Cầu nối tccore<br/>tsframe.lua · tspage.lua · tsmargin.lua · tsstate.lua  ◀──▶  tccore (TeX-Compute Library)"]

    Author --> T1
    T1 --> T2
    T2 --> T3
    T1 --> T3
    T3 --> T4
```

| Mã | Luật kiến trúc | Công cụ kiểm |
| :--- | :--- | :--- |
| **A1** | **Phụ thuộc một chiều nghiêm ngặt:** `T1 → T2 → T3 → T4`. Tầng dưới CẤM gọi lệnh hay đọc biến của tầng trên; hai style CẤM nạp hoặc gọi nhau. | `tscheck.py` (`rule_A1`) |
| **A2** | **Điểm vào duy nhất:** Mọi tài liệu nạp `\documentclass[<tùy-chọn>]{tsbook}`. Không style nào là lớp `.cls` riêng; mỗi style biên dịch thành đúng một gói `tsstyle-<tên>.sty`. | `tscheck.py` (`rule_A2`) |
| **A3** | **Cấm gói trang trí ngoại lai:** Lõi `tscore` và mọi `tsstyle-*` CẤM `\RequirePackage` đối với `tcolorbox`, `tikz`, `pgf`, `titlesec`, `fancyhdr`, `emptypage`, `kvoptions`, `xkeyval`, `etoolbox`, `environ`. TikZ chỉ được nạp duy nhất bởi `tccore` khi người dùng bật gói `*Compute` có vẽ hình. | `tscheck.py` (`rule_A3`) |
| **A4** | **Tách biệt tuyệt đối Dàn trang và Giải toán:** `tsbook` chỉ tính toán hình học dàn trang (bằng `\dim_*`, `\fp_*` và Lua). Mọi tính toán đại số, giải tích, thống kê, hình học phẳng/không gian ủy quyền 100% sang `TeX-Compute Library`. | `tscheck.py` (`rule_A4`) |
| **A5** | **Không hộp đen `\ExplSyntaxOff`:** Toàn bộ mã nguồn `.dtx` của lõi và style viết 100% trong chế độ `\ExplSyntaxOn`. CẤM mở `\ExplSyntaxOff` trong mã gói. | `tscheck.py` (`rule_A5`) |
| **A6** | **Mọi hành vi người dùng đều có API `expl3` tầng 3 tương ứng:** Mỗi lệnh `\Book<Tên>` chỉ là lớp vỏ mỏng gọi `\ts_component_render:nn {<tên>} {<khóa>}`, cho phép kiểm thử đơn vị từng thành phần độc lập. | `tscheck.py` (`rule_A6`) |

---

## 5. Cây Thư mục Chuẩn hóa & Cơ chế Cài Phẳng (`S1–S8`)

Thiết kế cây thư mục đồng nhất hoàn toàn với triết lý `.dtx` + `l3build` + máy sinh mã của `TeX-Compute Library`:

```text
TeX Packages/TeX-Style Packages/Library/
├── AGENTS.md  README.md  LICENSE  VERSION          # VERSION: "<SemVer> <YYYY-MM-DD>"
├── tokens.toml                                     # Từ điển toàn bộ Token thiết kế & ràng buộc tương phản
├── keys.toml                                       # Từ điển toàn bộ Khóa người dùng (kiểu, mặc định, miền giá trị)
├── components.toml                                 # Hợp đồng chính xác của 38 thành phần \Book... / Book...
├── build-common.lua                                # Cấu hình l3build dùng chung cho core và 15 style
├── bench/
│   └── baseline.json                               # Mốc tốc độ G2, G3, G4 trên CI
├── tools/
│   ├── tsgen.py                                    # Máy sinh mã .dtx, test hợp đồng, bảng tài liệu từ *.toml
│   ├── tscheck.py                                  # Máy kiểm toàn bộ luật (tầng fast < 1s & tầng full)
│   ├── tsbench.py                                  # Đo tốc độ nạp, thông lượng trang/giây, độ trễ daemon
│   ├── tsvisual.py                                 # Render PPM/PNG, kiểm tương phản điểm ảnh, băm hồi quy
│   ├── templates/                                  # Khuôn sinh mã và tài liệu chuẩn
│   └── tests/                                      # Unittest Python cho bộ công cụ
├── core/                                           # Hạt nhân tsbook + tscore + động cơ Lua
│   ├── package.toml  build.lua  README.md  CHANGELOG.md
│   ├── src/
│   │   ├── tsbook.dtx                       SINH   Lớp tsbook.cls: kiểm LuaTeX, tùy chọn lớp, thứ tự nạp
│   │   ├── tscore-api.dtx                   SINH   38 lệnh/môi trường \Book..., kiểm khóa riêng từng lệnh
│   │   ├── tscore-tokens.dtx                SINH   Hệ token 3 tầng, không gian màu, cầu nối tccore-theme
│   │   ├── tscore-msg.dtx                   SINH   Từ điển thông báo lỗi song ngữ vi/en
│   │   ├── tscore-fonts.dtx                 VIẾT   Quản lý phông OpenType, toán Unicode, fallback tiếng Việt
│   │   ├── tscore-lang.dtx                  VIẾT   Song ngữ vi/en, từ điển nhãn sư phạm, quy tắc dấu câu
│   │   ├── tscore-layout.dtx                VIẾT   Khổ giấy, lưới baseline, vùng chữ, cột lề, bleed & crop
│   │   ├── tscore-page.dtx                  VIẾT   Đầu/chân trang, tab chương, nền trang qua tspage.lua
│   │   ├── tscore-headings.dtx              VIẾT   6 khuôn bố cục Phần/Chương/Mục/Tiểu mục bằng l3coffins
│   │   ├── tscore-frame.dtx                 VIẾT   Giao diện khung ngắt trang tốc độ cao nối tsframe.lua
│   │   ├── tscore-blocks.dtx                VIẾT   Thành phần hộp sư phạm (Concept, Theorem, Example, Note...)
│   │   ├── tscore-exercises.dtx             VIẾT   Bài tập, câu hỏi trắc nghiệm, thang điểm, gom lời giải/đáp án
│   │   ├── tscore-margin.dtx                VIẾT   Ghi chú lề, hình lề, bố cục cột Cornell nối tsmargin.lua
│   │   ├── tscore-floats.dtx                VIẾT   Hình, bảng, đặt cạnh nhau (\BookBeside), mã QR vector gốc
│   │   ├── tscore-nav.dtx                   VIẾT   Bìa, trang đầu, mục lục, thuật ngữ, chỉ mục
│   │   ├── tscore-a11y.dtx                  VIẾT   Gắn thẻ cấu trúc PDF/UA-2, bookmark, alt-text, kiểm WCAG
│   │   ├── tscore-compute.dtx               VIẾT   Cầu nối nạp lười & đồng bộ theme với TeX-Compute Library
│   │   └── lua/
│   │       ├── tsstate.lua                  VIẾT   Kho trạng thái 2 lượt chạy duy nhất (<job>.tsstate.lua)
│   │       ├── tsframe.lua                  VIẾT   Động cơ vẽ khung vector PDF gốc & ngắt trang trên node list
│   │       ├── tspage.lua                   VIẾT   Động cơ PDF Form XObject cho nền trang, tab, lưới, crop marks
│   │       ├── tsmargin.lua                 VIẾT   Bộ giải quy hoạch động chống đè ghi chú lề trong 1 lượt
│   │       └── tsqrcode.lua                 VIẾT   Bộ sinh mã QR vector PDF thuần Lua (0 gói ngoài, < 0.2 ms)
│   ├── testfiles/                           SINH+VIẾT  Test đơn vị .lvt/.tlg cho mọi mô-đun hạt nhân
│   └── bench/                               SINH+VIẾT  load.tex, book-100p.tex, live-block.tex
└── styles/
    └── <style-name>/                               # plain + 14 style xuất bản chuyên ngành
        ├── style.toml                              # NGUỒN DUY NHẤT khai báo toàn bộ thiết kế của style
        ├── build.lua  README.md  CHANGELOG.md
        ├── src/
        │   ├── tsstyle-<style-name>.dtx     SINH   Sinh 100% từ style.toml
        │   └── tsstyle-<style-name>-ext.dtx VIẾT   (Tùy chọn, ≤ 150 dòng) Khuôn mở chương đặc thù nếu cần
        ├── assets/                                 # (Tùy chọn) Biểu tượng vector PDF/SVG phẳng: tsasset-<style>-*
        ├── examples/
        │   ├── conformance.tex              SINH   Bài kiểm tra đầy đủ 38 thành phần của lõi
        │   └── showcase.tex                 VIẾT   Bản mẫu sách thực tế đẳng cấp xuất bản của riêng style
        └── testfiles/
            ├── contract-*.lvt, .tlg         SINH   Test hợp đồng nạp, token, tương phản, 4 chế độ
            └── figures.md5                  BLESS  Băm ảnh chuẩn của conformance & showcase
```

| Mã | Luật cấu trúc & tệp | Công cụ kiểm |
| :--- | :--- | :--- |
| **S1** | Mọi dự án (`core` và từng `styles/<tên>`) PHẢI có đúng cấu trúc trên; CẤM thư mục thừa, tệp sao lưu, `.git` con hay thư mục rỗng. | `tscheck.py` (`rule_S1`) |
| **S2** | Mọi tệp đánh dấu `SINH` CẤM sửa tay; `python3 tools/tsgen.py --check` PHẢI báo 0 khác biệt. | `tscheck.py` (`rule_S2`) |
| **S3** | CẤM đưa tệp `.cls`, `.sty`, `.code.tex`, `.pdf`, `.png`, `.aux`, `.zip` sinh ra vào Git; chỉ lưu nguồn `.dtx`, `.lua`, `.toml`, `.lvt`, `.tlg` và `figures.md5`. | `tscheck.py` (`rule_S3`) |
| **S4** | **Định danh cài phẳng toàn cục:** Mọi tệp sau khi `l3build unpack` (`tsbook.cls`, `tscore-*.sty`, `tsstyle-*.sty`, `ts*.lua`, `tsasset-*`) có tên phẳng duy nhất trên toàn monorepo (kể cả `TeX-Compute Library`) để `fasttex-daemon` tra cứu `O(1)` trong `~/.fasttex/packages/` không cần quét đệ quy. | `tscheck.py` (`rule_S4`) & `check-style.mjs` |
| **S5** | Mỗi tệp `.dtx` viết tay ≤ 500 dòng mã (không tính dòng chú thích `%`); mỗi tệp `.lua` ≤ 400 dòng; mỗi hàm ≤ 50 dòng; mỗi dòng ≤ 90 cột. | `tscheck.py` (`rule_S5`) |
| **S6** | Một style chuẩn CẤM có tệp viết tay `*-ext.dtx` trừ khi khai báo `custom_recipe = true` kèm lý do kiến trúc trong `style.toml`; ngay cả khi có, tệp đó PHẢI ≤ 150 dòng `expl3` thuần. | `tscheck.py` (`rule_S6`) |
| **S7** | Mọi tệp Lua được tìm qua `kpse.find_file("<tên>.lua", "tex")` và đóng gói vào một bảng cục bộ duy nhất `tsbook.<mô-đun>`, tuyệt đối không làm bẩn `_G`. | `tscheck.py` (`rule_S7`) |
| **S8** | Một phiên bản `VERSION` duy nhất cho toàn bộ `TeX-Style Library` theo SemVer; mọi tệp `.dtx` nhận tự động chuỗi phiên bản này qua `tsgen.py`. | `tscheck.py` (`rule_S8`) |

---

## 6. Ngôn ngữ Tác giả Duy nhất & Hợp đồng Bất biến (`U1–U8`)

Tác giả chỉ cần học **một ngôn ngữ duy nhất** cho mọi cuốn sách giáo khoa, chuyên khảo đại học, sổ tay Cornell, tuyển tập Olympiad hay đề thi quốc gia.

### 6.1 Khai báo Đầu Tài liệu (1 dòng duy nhất)

```latex
\documentclass[
  style     = calculus-modern,        % Tên style (1 trong 15 style chuẩn)
  lang      = vi,                     % vi | en
  paper     = b5,                     % a4 | b5 | 17x24 | letter
  mode      = screen,                 % screen | print (bật CMYK, bleed, crop marks)
  color     = color,                  % color | gray | dark
  solutions = chapter-end,            % inline | chapter-end | book-end | hide | teacher
  compute   = {linalg, func, geo}     % Nạp lười và đồng bộ theme cho các gói *Compute
]{tsbook}
```

### 6.2 Ngữ pháp Lệnh & Môi trường Tác giả

Không tồn tại bất kỳ lệnh có dấu `*`, đối số ngoặc nhọn ẩn hay tùy chọn đặt lộn xộn. Mọi thành phần tuân theo đúng **2 mẫu cú pháp chuẩn**:

1. **Lệnh hành động / khối ngắn:** `\Book<Tên>[<danh-sách-khóa>]{<nội-dung-chính>}` (hoặc `\Book<Tên>{<danh-sách-khóa>}` với các lệnh cấu hình/in danh mục không có thân văn bản).
2. **Môi trường cấu trúc / hộp dài:** `\begin{Book<Tên>}[<danh-sách-khóa>] ... \end{Book<Tên>}`.

### 6.3 Toàn bộ 38 Thành phần Ngữ nghĩa Chuẩn (Đầy đủ & Khép kín)

Đã được chưng cất từ kiểm kê 712 lệnh thực tế của 14 dòng sách kinh điển ([`component-inventory.md`](component-inventory.md)), chia thành **7 họ ngữ nghĩa**:

| Họ | Thành phần công khai | Khóa hợp lệ duy nhất (kiểm kiểu nghiêm ngặt) | Vai trò ngữ nghĩa |
| :--- | :--- | :--- | :--- |
| **1. Định khung & Đầu sách** | `\BookSetup{...}` | `title`, `subtitle`, `author`, `edition`, `publisher`, `year`, `isbn`, `logo`, `theme`, `series` | Khai báo siêu dữ liệu toàn cục & chọn biến thể theme |
| | `\BookCover[...]` | `image`, `badge`, `tagline` | Bìa trước chuẩn xuất bản (tự sinh từ metadata) |
| | `\BookTitlePage[...]` | `dedication`, `note` | Trang tên sách trong ruột |
| | `BookFrontMatter` | *(không khóa)* | Vùng lời nói đầu, ký hiệu, hướng dẫn sử dụng sách |
| | `\BookBackCover[...]` | `summary`, `barcode`, `url` | Bìa sau kèm tóm tắt & mã QR/ISBN |
| **2. Phân cấp Cấu trúc** | `\BookPart[...]{tiêu đề}` | `number`, `short`, `lead`, `image`, `label` | Trang mở Phần lớn |
| | `\BookChapter[...]{tiêu đề}` | `number`, `short`, `lead`, `image`, `quote`, `author`, `label` | Mở Chương (hỗ trợ trích dẫn, ảnh mở chương, tóm tắt đầu chương) |
| | `\BookSection[...]{tiêu đề}` | `number`, `short`, `badge`, `time`, `label` | Mục lớn |
| | `\BookSubsection[...]{tiêu đề}` | `number`, `short`, `badge`, `label` | Tiểu mục |
| **3. Tri thức & Lý thuyết** | `BookObjectives[...]` | `title`, `columns` | Mục tiêu cần đạt đầu bài (bên trong dùng `\BookItem`) |
| | `BookConcept[...]` | `title`, `kind` (`concept\|keypoint\|notation\|law`), `label` | Khái niệm trọng tâm, quy tắc, ký hiệu |
| | `BookTheorem[...]` | `title`, `kind` (`definition\|theorem\|lemma\|corollary\|proposition\|axiom\|remark`), `numbered`, `label` | Hệ thống định nghĩa – định lý đánh số tự động theo chương |
| | `BookProof[...]` | `title`, `of`, `qed` | Chứng minh toán học với ký hiệu kết thúc tự động đặt đúng dòng cuối |
| | `BookFormula[...]` | `title`, `important`, `label` | Khung công thức đóng hộp nổi bật |
| | `\BookNote[...]{nội dung}` | `title`, `kind` (`note\|tip\|warning\|pitfall\|history`) | Ghi chú nhanh, mẹo giải nhanh, bẫy thường gặp |
| | `BookFeature[...]` | `type!`, `title`, `source`, `image`, `label` | Chuyên đề mở rộng (`biography`, `modeling`, `project`, `application`, `cheatsheet`) |
| | `BookSummary[...]` | `title`, `columns` | Tổng kết kiến thức cuối bài / cuối chương |
| **4. Ví dụ & Phương pháp** | `BookExample[...]` | `title`, `level` (`1..5`), `source`, `topic`, `label` | Ví dụ minh họa có mức độ và nguồn |
| | `BookStrategy[...]` | `title`, `kind` (`strategy\|explain\|check\|similar\|method`) | Chiến lược tư duy, phân tích sai lầm, bài tương tự |
| | `BookSolution[...]` | `title`, `for`, `method`, `columns` | Lời giải chi tiết (tự động ẩn/dồn cuối chương/cuối sách theo tùy chọn `solutions`) |
| | `\BookStep[...]{tiêu đề}{nội dung}` | `note`, `tag` | Bước giải có cấu trúc hai cột hoặc đánh nhãn bước |
| | `BookHint[...]` | `for` | Gợi ý ngắn (dồn riêng được ở sách Olympiad) |
| **5. Bài tập & Khảo thí** | `BookExercise[...]` | `title`, `kind` (`practice\|review\|challenge\|mixed`), `columns` | Nhóm bài tập rèn luyện |
| | `BookProblem[...]` | `title`, `level` (`1..5`), `score`, `source`, `topic`, `answer`, `id`, `label` | Một bài toán độc lập có siêu dữ liệu đầy đủ |
| | `\BookQuestion[...]{nội dung}` | `level`, `score`, `answer`, `id`, `label` | Câu hỏi trong nhóm bài tập hoặc đề thi |
| | `\BookSubquestion[...]{nội dung}` | `score`, `answer` | Ý nhỏ `a), b), c)` tự đánh số và cộng điểm |
| | `\BookChoices[...]{A, B, C, D}` | `columns` (`1\|2\|4`), `correct` (`1..4`), `shuffle` | Trắc nghiệm 4 lựa chọn (tự căn cột thông minh theo độ dài phương án!) |
| | `\BookTrueFalse[...]{mệnh đề...}` | `correct` (`T,F,T,T`) | Câu hỏi Đúng/Sai 4 ý chuẩn thi THPT hiện đại |
| | `\BookShortAnswer[...]{đáp số}` | `digits` (`4\|6`), `unit` | Câu trả lời ngắn kèm ô tô phiếu hoặc dòng điền |
| | `BookEssay[...]` | `lines`, `grid` (`ruled\|dots\|blank`), `score` | Câu tự luận kèm vùng giấy viết cho học sinh |
| | `BookExam[...]` | `title`, `code`, `duration`, `subject`, `grade`, `institution` | Khung đầu đề thi chuẩn hóa |
| | `\BookExamPart[...]{tiêu đề}` | `score`, `instruction` | Phân phần đề thi (Phần I, Phần II, Phần III) |
| | `BookMarkScheme[...]` | `for`, `total` | Biểu điểm & hướng dẫn chấm (chỉ hiện khi `solutions=teacher\|inline\|end`) |
| | `\BookScore{điểm}` | `note` | Thẻ điểm thành phần đặt lề phải dòng công thức |
| | `\BookPrintHints[...]` | `scope` (`chapter\|all`), `title` | Xuất toàn bộ gợi ý đã gom |
| | `\BookPrintSolutions[...]` | `scope` (`chapter\|all`), `title` | Xuất toàn bộ lời giải đã gom |
| | `\BookPrintAnswers[...]` | `scope` (`chapter\|all`), `columns`, `title` | Xuất bảng đáp án nhanh cuối chương / cuối sách |
| | `\BookAnswerSheet[...]` | `mcq`, `tf`, `short` | Sinh phiếu tô trắc nghiệm vector chuẩn |
| **6. Bố cục Không gian & Lề** | `\BookFigure[...]{nội dung}` | `caption`, `short`, `width`, `alt!`, `source`, `float`, `label` | Hình minh họa (nhận ảnh hoặc lệnh `\*Draw*` của `TeX-Compute`) |
| | `BookTable[...]` | `caption`, `short`, `alt`, `source`, `float`, `label` | Bảng số liệu chuẩn typography (không kẻ dọc thô) |
| | `\BookBeside[...]{trái}{phải}` | `ratio` (`0.1..0.9`), `valign` (`top\|center`), `gap` | Đặt văn bản cạnh hình/bảng bằng `l3coffins`, không dùng `minipage` thủ công |
| | `\BookMarginNote[...]{nội dung}` | `offset` | Ghi chú lề thông minh tự tránh đè nhau |
| | `\BookMarginFigure[...]{nội dung}` | `caption`, `alt!`, `offset` | Hình nhỏ bên cột lề ngoài |
| | `BookCueLayout` / `\BookCue{...}` | `width` | Bố cục cột gợi ý kiểu Cornell + thẻ `\BookFlashcard`, `\BookWriteSpace` |
| **7. Điều hướng & Tra cứu** | `\BookChecklist[...]` | `title`, `items` | Bảng tự kiểm tra năng lực học sinh |
| | `\BookContents[...]` | `depth` (`1..3`) | Mục lục tự động thiết kế theo style |
| | `\BookTerm[...]{thuật ngữ}` | `en`, `def`, `index` | Đánh dấu thuật ngữ trong dòng, tự đưa vào chỉ mục & bảng từ vựng |
| | `\BookGlossary[...]` / `\BookPrintIndex[...]` | `columns`, `title` | Bảng thuật ngữ & Chỉ mục cuối sách; `\BookLink[qr]{url}{nhãn}` sinh mã QR vector nội sinh |

*(Ghi chú: các lệnh phụ trợ con trực thuộc môi trường như `\BookItem`, `\BookAnswer`, `\BookFlashcard`, `\BookWriteSpace`, `\BookPrintHints` đi cùng nhóm mẹ và được sinh kiểm khóa đầy đủ trong `components.toml`.)*

| Mã | Luật ngôn ngữ người dùng | Công cụ kiểm |
| :--- | :--- | :--- |
| **U1** | Mọi lệnh/môi trường công khai bắt đầu bằng `Book`; CẤM bất kỳ style nào tự đặt thêm lệnh người dùng ngoài `components.toml`. | `tscheck.py` (`rule_U1`) |
| **U2** | **Kiểm khóa riêng từng thành phần:** Mỗi thành phần chỉ chấp nhận đúng tập khóa khai trong `components.toml`; truyền khóa của thành phần khác hoặc khóa lạ PHẢI báo lỗi chuẩn `unknown-key`. | `tscheck.py` (`rule_U2`) + `contract-keys` |
| **U3** | 100% tên khóa và giá trị `choice` viết theo `kebab-case` tiếng Anh rõ nghĩa; CẤM viết tắt tối nghĩa, CẤM khóa có dấu gạch dưới `_` hay chữ hoa. | `tscheck.py` (`rule_U3`) |
| **U4** | **Tính giao dịch (Transactional Scope):** Khóa truyền vào lệnh/môi trường chỉ sống trong nhóm giao dịch của chính thành phần đó; môi trường con lồng bên trong (ví dụ `\BookNote` nằm trong `BookExample`) CẤM làm ghi đè `title` hay `label` của môi trường cha. | `contract-nesting-01.lvt` |
| **U5** | `\BookChoices` tự động đo chiều rộng thật của 4 phương án bằng `hbox`: nếu vừa 1 hàng → chia 4 cột đều; nếu vừa 2 hàng → chia 2×2; nếu dài hơn → xếp 1 cột dọc (trừ khi người dùng ép `columns=`). | `exercises-01.lvt` |
| **U6** | Khi `solutions=hide` (bản phát cho học sinh làm bài), mọi `BookSolution`, `BookHint`, `BookMarkScheme` và đáp án đúng trong `\BookChoices` bị triệt tiêu hoàn toàn khỏi luồng xuất mà không để lại khoảng trắng thừa hay nhảy số đếm. | `contract-modes-01.lvt` |
| **U7** | Khi `solutions=teacher`, đáp án đúng được tô nổi bật trực tiếp trên đề, thang điểm `BookMarkScheme` hiện ngay dưới câu hỏi, và vùng `BookEssay` in đè lời giải mẫu lên nền dòng kẻ mờ. | `contract-modes-01.lvt` |
| **U8** | Mọi tham chiếu `\label` / `\ref` hoạt động đồng nhất qua khóa `label=<mã>` trên tất cả thành phần đánh số (`Part`, `Chapter`, `Section`, `Theorem`, `Example`, `Problem`, `Question`, `Figure`, `Table`, `Formula`). | `contract-refs-01.lvt` |

---

## 7. Hệ thống Token Thiết kế Đa chiều & Không gian Màu Xuất bản (`K1–K9`)

Không một con số cứng nào được phép tồn tại trong mã trình bày. Toàn bộ bản sắc thị giác của một cuốn sách được điều khiển bởi **Hệ Token 3 Tầng**:

```text
Tầng A · Primitive Tokens (Nguyên tử: bảng màu gốc, thang tỷ lệ chữ, đơn vị lưới cơ sở)
   │
   ▼
Tầng B · Semantic Tokens (Ngữ nghĩa: surface.*, ink.*, accent.*, border.*, space.*, font.*, radius.*)
   │
   ▼
Tầng C · Component Tokens (Thành phần: chapter.*, theorem.*, example.*, warning.*, header.*, margin.*)
```

### 7.1 Bảng Token Ngữ nghĩa Cốt lõi (Đồng bộ 1–1 với `tccore`)

| Nhóm | Token bắt buộc | Vai trò & Quy tắc dẫn xuất tự động |
| :--- | :--- | :--- |
| **Màu nền (`surface.*`)** | `surface.canvas`, `surface.subtle`, `surface.elevated`, `surface.highlight`, `surface.inverse` | Nền trang giấy, nền hộp nhẹ, nền thẻ nổi, nền cảnh báo, nền đảo ngược |
| **Màu mực (`ink.*`)** | `ink.primary`, `ink.secondary`, `ink.muted`, `ink.on-accent`, `ink.on-inverse` | Chữ chính, chữ phụ, chú thích mờ, chữ trắng/sáng trên nền màu nhấn |
| **Màu nhấn (`accent.*`)** | `accent.primary`, `accent.secondary`, `accent.tertiary`, `accent.success`, `accent.warning`, `accent.danger` | Hệ màu nhận diện thương hiệu của style & trạng thái sư phạm |
| **Đường & Lưới (`stroke.*`)** | `stroke.hairline` (`0.3pt`), `stroke.thin` (`0.5pt`), `stroke.medium` (`0.9pt`), `stroke.thick` (`2.4pt`), `stroke.axis`, `stroke.grid` | Mọi đường kẻ bảng, khung hộp, trục tọa độ và lưới đồ thị |
| **Nhịp điệu Không gian (`space.*`)** | `space.baseline` (bước lưới dòng, vd `13.5pt`), `space.xs`, `space.sm`, `space.md`, `space.lg`, `space.xl`, `space.inner`, `space.outer`, `space.top`, `space.bottom`, `space.bleed` | Mọi khoảng cách dọc/ngang là bội nguyên hoặc nửa nguyên của `space.baseline` |
| **Hình học Hộp (`box.*`)** | `box.pad-x`, `box.pad-y`, `box.radius`, `box.accent-width`, `box.header-pad` | Đệm trong, bán kính góc bo Bézier, độ dày thanh nhấn cạnh |
| **Chữ (`type.*`)** | `type.serif`, `type.sans`, `type.mono`, `type.math`, `type.scale-ratio`, `type.body-size`, `type.leading` | Bộ tứ phông OpenType và thang tỷ lệ chữ hài hòa (ví dụ Major Third `1.25` hoặc Perfect Fourth `1.333`) |

### 7.2 Bốn Chế độ Biến hình Không gian Màu Tự động

Một khai báo màu duy nhất trong `style.toml` tự động sinh ra **4 hồ sơ vật lý** mà tác giả và người thiết kế không cần viết 4 lần:

1. **`mode=screen, color=color`**: Không gian sRGB chuẩn cho màn hình máy tính bảng và máy chiếu; liên kết tương tác tinh tế, không có vạch xén giấy.
2. **`mode=print, color=color`**: Tự động chuyển đổi sang hồ sơ **CMYK an toàn in offset** (đen văn bản `ink.primary` xuất chuẩn `C=0, M=0, Y=0, K=100` để không bị nhòe 4 bản kẽm!), mở rộng khổ giấy thêm `2 × space.bleed` (mặc định `3mm` mỗi cạnh), kéo dài các thanh màu sát mép tràn lề (full-bleed) và vẽ dấu xén giấy (crop marks) chuẩn nhà in bằng `tspage.lua`.
3. **`color=gray`**: Biến đổi đơn sắc bảo toàn thứ bậc độ sáng cảm nhận (perceptual luminance $L^*$ trong không gian OKLab, tránh hiện tượng hai màu xanh – đỏ khác nhau trên màn hình nhưng biến thành cùng một sắc xám 50% khi photocopy đề thi!).
4. **`color=dark`**: Đảo cực thông minh trong không gian màu cảm nhận OKLab cho chế độ đọc ban đêm trực tiếp trên `TeX Editor` — nền dịu mắt (`#0F172A` / `#18181B`), chữ sáng dịu, tự động hạ độ chói của nền hộp và hình vẽ `TeX-Compute`.

| Mã | Luật Token & Màu sắc | Công cụ kiểm |
| :--- | :--- | :--- |
| **K1** | CẤM gọi `\definecolor`, `\colorlet`, mã màu hex `#RRGGBB` hay số đo tuyệt đối (`mm`, `pt`, `cm`) bên ngoài tệp `tokens.toml` và `style.toml`. | `tscheck.py` (`rule_K1`) |
| **K2** | Mọi token phải được khai báo trước trong `tokens.toml` kèm kiểu dữ liệu (`color`, `dim`, `skip`, `fp`, `font`, `int`); `style.toml` ghi đè token không tồn tại sẽ bị `tsgen.py` từ chối ngay lập tức. | `tsgen.py --check` (`rule_K2`) |
| **K3** | Mọi cặp `(màu chữ, màu nền)` có thể xuất hiện cùng nhau trong một thành phần đều được `tscheck.py` tính độ tương phản WCAG 2.2 ở cả 4 chế độ (`color`, `print`, `gray`, `dark`); dưới `4,5:1` cho chữ thường là lỗi cứng. | `tscheck.py` (`rule_K3`) |
| **K4** | Khi `mode=print`, màu mực văn bản chính (`ink.primary`) PHẢI xuất toán tử PDF kênh xám/đen thuần (`0 g` hoặc `0 0 0 1 k`), tuyệt đối không xuất đen pha 4 màu RGB/CMYK. | `tscheck.py` (`rule_K4`) |
| **K5** | Trong chế độ `color=gray`, hai màu nhấn `accent.primary` và `accent.secondary` sau khi quy đổi sang thang xám PHẢI chênh nhau ít nhất `15%` độ sáng cảm nhận hoặc đi kèm kiểu nét khác nhau (liền / đứt). | `tscheck.py` (`rule_K5`) |
| **K6** | Mọi phông khai báo trong `type.*` PHẢI là phông OpenType (`.otf`/`.ttf`) tự do có sẵn trong TeX Live chuẩn, nạp bằng **tên tệp chính xác** (không quét tên hệ thống làm chậm `luaotfload`!) và có đủ bảng glyph tiếng Việt dựng sẵn. | `tscheck.py` (`rule_K6`) |
| **K7** | Không gian giữa các khối (`space.*`) PHẢI tuân thủ lưới cơ sở (`baseline grid`) để hai trang đối diện trong sách mở đôi luôn cân dòng đáy hoàn hảo. | `tscheck.py` (`rule_K7`) |
| **K8** | Một style muốn thêm màu nhấn phụ riêng cho chuyên đề (`feature`) PHẢI khai báo dưới nhánh `[tokens.custom.<tên>]` kèm cặp màu chữ đi cùng để máy kiểm tương phản và tự sinh bản `gray`/`dark`. | `tscheck.py` (`rule_K8`) |
| **K9** | Mọi giá trị token đều đọc được ở dạng mở rộng được (`\ts_token_use:n {<tên>}`) trong `O(1)` qua biến hằng/thanh ghi đã biên dịch sẵn, không tra chuỗi `prop` lặp lại trong vòng lặp nóng. | `tscheck.py` (`rule_K9`) |

---

## 8. Động cơ Khung & Đồ họa Vector `tsframe.lua` — Bí quyết Tốc độ Ánh sáng (`F1–F7`)

Đây là trái tim kỹ thuật giúp `tsbook` v2 vượt xa mọi gói LaTeX từng tồn tại về tốc độ dựng sách có nhiều hộp màu.

### 8.1 Nguyên lý Hoạt động trên Cây Nút LuaTeX

Thay vì nhốt nội dung vào các hộp lồng nhau phức tạp rồi gọi PGF/TikZ cắt ghép như `tcolorbox`:

1. **Khi mở hộp (`\begin{BookTheorem}`):**
   - `tscore-frame` chỉ chèn tiêu đề hộp (đã dàn sẵn bằng `hbox`/nhãn ngữ nghĩa) vào luồng dọc chính của TeX, cộng lề trái/phải bằng `\leftskip` / `\rightskip` chuẩn của TeX, và gắn một **Thuộc tính LuaTeX (`luatexbase.new_attribute("ts_frame_id")`)** lên các nút văn bản bên trong.
   - Bởi vì nội dung hộp nằm **trực tiếp trên danh sách dọc chính (main vertical list)** của TeX:
     - Thuật toán ngắt trang tối ưu toàn trang của TeX hoạt động 100% tự nhiên!
     - Chú thích chân trang (`\footnote`), công thức trưng bày (`align`), danh sách (`itemize`), và thẻ cấu trúc PDF/UA-2 (`tagpdf`) hoạt động hoàn hảo, **không bao giờ bị kẹt hay lệch móc mở/đóng đoạn**!
2. **Khi đóng trang (`pre_output_filter` / `shipout` trong `tsframe.lua`):**
   - Một hàm Lua thuần quét qua danh sách nút của trang vừa cắt trong **~15 micro-giây**:
     - Gom các dải nút liên tiếp mang cùng `ts_frame_id` thành một đoạn khung `(x0, y0, x1, y1)` kèm cờ trạng thái: `single` (trọn vẹn trên 1 trang), `first` (mảnh đầu trước khi ngắt trang — mở đáy), `middle` (mảnh giữa — mở đỉnh và đáy), hoặc `last` (mảnh cuối — đóng đáy).
     - Sinh một nút `whatsit` kiểu `pdf_literal` duy nhất đặt ngay dưới lớp chữ của hộp, phun trực tiếp luồng vector PDF gốc (nền tô màu, góc bo Bézier bậc ba ở các cạnh đóng, vạch đứt tinh tế hoặc mở cạnh ở mép ngắt trang, thanh nhấn dọc/ngang, huy hiệu tiêu đề).

```mermaid
sequenceDiagram
    participant Author as Bản thảo (.tex)
    participant TeX as Luồng Dọc Chính TeX
    participant Breaker as Bộ Ngắt Trang Gốc TeX
    participant Lua as tsframe.lua (pre_output_filter)
    participant PDF as Luồng Vector PDF

    Author->>TeX: \begin{BookTheorem} ... \end{BookTheorem}
    TeX->>TeX: Đặt \leftskip/\rightskip + gắn thuộc tính ts_frame_id
    TeX->>Breaker: Danh sách nút phẳng tự nhiên (giữ nguyên tagpdf & footnote)
    Breaker->>Lua: Trang đã cắt (Page Box)
    Lua->>Lua: Quét nút ~15µs → Tìm bao hình (x0,y0,x1,y1) & trạng thái (single/first/middle/last)
    Lua->>PDF: Chèn 1 nút pdf_literal (~180 bytes: q rg re / Bézier c f S Q) dưới lớp chữ
```

### 8.2 Sáu Nguyên mẫu Hình học Khung (`Frame Archetypes`)

Mọi phong cách hộp trong 15 style sách thế giới đều quy về **6 nguyên mẫu hình học** được hỗ trợ sẵn ở tốc độ C/Lua:

1. **`accent-bar`**: Nền phẳng (hoặc trong suốt) + thanh màu dày bên trái hoặc bên trên (`calculus-classic`, `pure-mathematics`).
2. **`card-outline`**: Viền mảnh khép kín, bo góc `box.radius`, tiêu đề tích hợp bên trong (`calculus-modern`, `cornell`).
3. **`header-band`**: Dải băng màu chứa tiêu đề ở đỉnh + thân viền mảnh hoặc nền nhạt (`math-coursebook`, `highschool-vn`).
4. **`floating-badge`**: Viền mảnh + viên thuốc (pill badge) chứa nhãn *"Định lý 2.1"* cưỡi lên cạnh trên bên trái (`further-pure`, `physics-university`).
5. **`minimal-rule`**: Đường kẻ ngang sắc nét ở đỉnh và đáy, không viền dọc — thanh lịch kiểu chuyên khảo hàn lâm (`olympiad-topic`, `solution-manual`).
6. **`split-banner`**: Cột nhãn/biểu tượng màu bên trái cố định + cột nội dung bên phải, tự lặp lại dải màu mảnh khi sang trang mới (`math-lower-secondary`, `physics-diploma`).

| Mã | Luật Động cơ Khung & Đồ họa Trang | Công cụ kiểm |
| :--- | :--- | :--- |
| **F1** | Mọi hộp sư phạm ngắt trang PHẢI đi qua `tscore-frame` / `tsframe.lua`; CẤM dùng `vbox` khóa cứng làm vỡ trang đối với nội dung dài. | `tscheck.py` (`rule_F1`) |
| **F2** | Hộp CẤM bị ngắt trang ngay sau dòng tiêu đề (mồ côi tiêu đề): `tscore-frame` tự động khóa `\nopagebreak` ít nhất 2 dòng thân đầu tiên gắn liền với tiêu đề hộp. | `frame-break-01.lvt` (`rule_F2`) |
| **F3** | Khi hộp ngắt qua hai trang, mảnh `first` không vẽ đường viền đáy đóng kín và mảnh `last` tự chọn hiển thị nhãn tiếp nối nhẹ `(...)` theo cấu hình `continuation_mark` của style. | `frame-break-01.lvt` (`rule_F3`) |
| **F4** | Hỗ trợ hộp lồng nhau tối đa 2 cấp (ví dụ `\BookNote` hoặc `BookSolution` nằm trong `BookExample`) bằng ngăn xếp thuộc tính Lua chiều sâu cố định, tự trừ đệm lề chính xác. | `frame-nest-01.lvt` (`rule_F4`) |
| **F5** | Mọi họa tiết lặp lại cấp trang (thanh màu mép giấy, lưới chấm Cornell, khung nền bìa, dấu xén giấy) PHẢI được biên dịch một lần thành **PDF Form XObject** trong `tspage.lua` và gọi lại bằng toán tử `/Fm<N> Do`. | `tscheck.py` (`rule_F5`) |
| **F6** | Không một thao tác vẽ khung hay trang trí đầu trang nào được phép ghi vào `.aux` hay đòi chạy lượt thứ hai để biết tọa độ. | `tscheck.py` (`rule_F6`) |
| **F7** | Toàn bộ nút `pdf_literal` trang trí của `tsframe.lua` và `tspage.lua` PHẢI tự động bọc trong cặp thẻ PDF `/Artifact BMC ... EMC` khi bật gắn thẻ PDF/UA-2 để trình đọc màn hình không đọc nhầm hình trang trí. | `a11y-ua2-01.lvt` (`rule_F7`) |

---

## 9. Động cơ Dàn trang, Lề Thông minh & Luồng Sư phạm (`L1–L8`)

### 9.1 Kiến trúc Bố cục Đa vùng Linh hoạt

`tscore-layout` hỗ trợ **3 kiến trúc mặt trang gốc** chọn trực tiếp trong `style.toml`:
- **`classic-wide`**: Một cột văn bản rộng cân đối cho sách đại học, tuyển tập Olympiad và đề thi (`olympiad-contest`, `olympiad-topic`, `highschool-vn`, `solution-manual`).
- **`asymmetric-margin`**: Cột chính + cột lề ngoài rộng (`35–42 mm`) tự động đảo trái/phải theo trang chẵn/lẻ cho ghi chú lề, hình nhỏ và hộp mẹo (`calculus-classic`, `calculus-modern`, `physics-diploma`, `math-topics`).
- **`cornell-split`**: Cột gợi ý trái (`cue/width`) + đường phân cách dọc tự kéo suốt trang + vùng ghi chép phải + dải tổng kết cuối bài (`cornell`).

### 9.2 Giải Va chạm Ghi chú Lề trong Một Lượt (`tsmargin.lua`)

Khi một trang có nhiều `\BookMarginNote` và `\BookMarginFigure` đặt gần nhau:
- Ở mỗi điểm gọi, TeX đóng gói nội dung ghi chú vào một hộp đã dàn sẵn kích thước `(w, h)`, ghi nhận tung độ neo `y_anchor` ngay trên trang hiện tại.
- Trong móc `pre_output_filter` của trang đó, `tsmargin.lua` giải bài toán tối ưu 1 chiều trong **< 20 micro-giây**: tìm tung độ thực `y_1, ..., y_k` gần `y_anchor` nhất sao cho `y_i - h_i - margin_gap >= y_{i+1}` và toàn bộ nằm gọn trong `[y_bottom, y_top]` của trang!
- Nếu cột lề trang hiện tại thực sự tràn, mục dư được đẩy sang đầu cột lề trang kế tiếp và phát cảnh báo rõ vị trí trong log.

### 9.3 Bộ Gom Lời giải, Gợi ý & Đáp án Không Rác Tệp

- Thay vì mở 4–5 luồng ghi tệp `.tex` tạm ra đĩa (vừa chậm I/O vừa dễ lỗi catcode với mã toán học/bảng), `tscore-exercises` lưu trực tiếp danh sách token (`tl`) đã gắn siêu dữ liệu `(chapter, section, kind, number, id, score)` vào bộ nhớ trong (hoặc bảng Lua `tsstate` khi cần liên kết chéo).
- Nhờ đó `\BookPrintHints`, `\BookPrintSolutions`, `\BookPrintAnswers` có thể xuất ở **bất kỳ đâu** (cuối mỗi mục, cuối mỗi chương, hoặc dồn toàn bộ về cuối sách) trong **cùng một lượt chạy duy nhất**, kèm liên kết hai chiều bấm được giữa Đề bài ⇄ Gợi ý ⇄ Lời giải!

| Mã | Luật Dàn trang & Luồng Sư phạm | Công cụ kiểm |
| :--- | :--- | :--- |
| **L1** | Sáu khuôn Mở Chương chuẩn (`banner`, `number-tab`, `split-image`, `giant-numeral`, `academic-rule`, `editorial-grid`) được cài sẵn bằng `l3coffins` trong `tscore-headings`; mọi phép đặt chữ và ảnh đều đo trước kích thước hộp để không bao giờ tràn lề. | `headings-01.lvt` (`rule_L1`) |
| **L2** | Cấm tuyệt đối dòng mồ côi và dòng góa phụ (`\widowpenalty=10000`, `\clubpenalty=10000`, `\displaywidowpenalty=10000`); tiêu đề mục luôn giữ ít nhất 3 dòng văn bản đi kèm dưới nó. | `layout-01.lvt` (`rule_L2`) |
| **L3** | Các trang trống tự động giữa hai chương (khi `openright`) tự động tắt đầu/chân trang và tab màu mà không cần gói `emptypage`. | `layout-01.lvt` (`rule_L3`) |
| **L4** | Hai ghi chú lề trên cùng một trang CẤM chồng lấn lên nhau dù chỉ `0,1 pt` và CẤM tràn xuống dưới chân trang. | `margin-collision-01.lvt` (`rule_L4`) |
| **L5** | Kho trạng thái `<jobname>.tsstate.lua` là tệp phụ trợ duy nhất do `tsbook` tạo ra; nếu băm SHA-256 của trạng thái giữa lượt 1 và lượt 2 trùng nhau, trình biên dịch biết ngay tài liệu đã hội tụ 100%. | `tscheck.py` (`rule_L5`) |
| **L6** | Mọi bảng trong `BookTable` tự động áp khoảng đệm dòng thoáng (`arraystretch` dẫn xuất từ `space.baseline`) và quy tắc 3 đường ngang thanh lịch (đỉnh, phân cách tiêu đề, đáy), không dùng gói ngoài dễ xung đột gắn thẻ. | `floats-01.lvt` (`rule_L6`) |
| **L7** | Mã QR của `\BookLink[qr]{url}{nhãn}` được sinh trực tiếp bằng thuật toán Reed–Solomon trong `tsqrcode.lua` và xuất thành một đường dẫn vector PDF hợp nhất duy nhất — không cần `qrcode.sty` (vốn chậm gấp 500 lần trong TeX macro!), không cần mạng hay ảnh ngoài. | `qr-01.lvt` (`rule_L7`) |
| **L8** | Tổng điểm của một `BookExam` hoặc `BookMarkScheme` được cộng tự động chính xác từ các `\BookQuestion[score=...]` / `\BookScore{...}` và kiểm khớp với `total` nếu tác giả khai báo (lệch điểm → cảnh báo ngay cho giáo viên ra đề!). | `exam-score-01.lvt` (`rule_L8`) |

---

## 10. Cầu nối Cộng sinh Tuyệt đối với `TeX-Compute Library` (`C1–C6`)

`TeX-Style` và `TeX-Compute` được thiết kế như **hai nửa của một khối tinh thể duy nhất**.

### 10.1 Cơ chế Đồng bộ Không Cấu hình (Zero-Config Visual Harmony)

Khi người dùng viết:

```latex
\documentclass[style=calculus-modern, compute={func, linalg, geo}]{tsbook}
```

Ngay tại cuối phần nạp của `tsbook`:
1. `tscore-compute` nạp `tccore` (kèm `[draw]`) và chỉ nạp đúng các gói `fastfunc`, `fastlinalg`, `fastgeo` đã yêu cầu.
2. `tscore-tokens` tự động đăng ký một theme động mang tên `tsbook-active` vào `tccore` bằng API công khai `\TCDefineTheme{tsbook-active}{...}` và kích hoạt `\TCTheme{tsbook-active}`:
   - Ánh xạ chính xác các token màu của style (`surface.canvas → canvas`, `ink.primary → ink`, `accent.primary → primary`, `accent.secondary → secondary`, `accent.tertiary → accent`, `ink.muted → muted`, `stroke.axis → axis`, `stroke.grid → grid`, `surface.highlight → fill`).
   - Ánh xạ độ dày nét (`stroke.medium`), phông nhãn trục (`type.sans`, cỡ chú thích) và kích thước khung hình mặc định (`layout.figure` vừa khít chiều rộng hộp hoặc cột `\BookBeside` hiện tại!).
   - Khi tài liệu chuyển sang `color=gray` hoặc `color=dark` (hoặc đổi `\BookSetup{theme=...}`), `tsbook-active` trong `tccore` tự động cập nhật tức thì!

```latex
\begin{BookExample}[title={Cực trị trên miền đa giác lồi}]
  Xét bài toán quy hoạch tuyến tính hai biến:
  \LPSolveRegion{id=mien1, ineq={x >= 0, y >= 0, x + 2y <= 8, 2x + y <= 8}}
  \LPSolveObjective{id=ham1, region=mien1, expr={3x + 4y}}
  \BookBeside[ratio=0.52]{
    Miền nghiệm có \LPVal{mien1.vertex-count} đỉnh là $\LPPrint{from=mien1.vertices}$.
    Giá trị lớn nhất đạt $\LPPrint{from=ham1.max-value}$ tại $\LPPrint{from=ham1.max-point}$.
  }{
    \BookFigure[alt={Miền nghiệm đa giác và đường mức tối ưu}]{
      \LPDrawObjective{id=ham1}
    }
  }
\end{BookExample}
```
*Không một dòng cấu hình màu, cỡ hình hay phông chữ nào cần viết thêm — hình vẽ bước ra khớp từng điểm ảnh với hộp `BookExample` bao quanh nó!*

| Mã | Luật Cộng sinh `TeX-Compute` | Công cụ kiểm |
| :--- | :--- | :--- |
| **C1** | Danh mục tên ngắn hợp lệ trong tùy chọn `compute={...}` khớp chính xác 9 gói của `TeX-Compute Library`: `linalg`, `prob`, `set`, `seq`, `trig`, `stat`, `graph`, `func`, `geo` (và `all` để nạp cả 9). CẤM còn tên cũ `calc` hay `stats`. | `tscheck.py` (`rule_C1`) |
| **C2** | `tscore-compute` CHỈ giao tiếp với `tccore` và các gói `fast*` qua API công khai đã chốt trong `Design 001` (`\TCDefineTheme`, `\TCTheme`, `\TCSetup`); CẤM đọc/ghi biến nội bộ `\__tc_*` và CẤM dùng các macro cầu nối cũ `\tcClassBWMode` đã lỗi thời. | `tscheck.py` (`rule_C2`) |
| **C3** | Khi không truyền tùy chọn `compute=...`, `tsbook` CẤM nạp `tccore` hay `tikz` để giữ thời gian nạp lạnh ở mức tối thiểu tuyệt đối (`≤ 0,25 s`). | `tsbench.py` (`rule_C3`) |
| **C4** | Khi một lệnh `\*Draw*` của `TeX-Compute` được gọi bên trong `\BookFigure`, `\BookMarginFigure` hoặc `\BookBeside`, `tscore-floats` tự động truyền chiều rộng khả dụng của vùng chứa xuống token `layout.figure` của `tccore` trong phạm vi cục bộ, đảm bảo hình không bao giờ tràn hộp. | `compute-bridge-01.lvt` (`rule_C4`) |
| **C5** | Ngôn ngữ `lang=vi|en` của `tsbook` tự động đồng bộ sang `locale = vi|en` của `tccore` (định dạng dấu phẩy/chấm thập phân và thông báo lỗi đồng nhất toàn tài liệu!). | `compute-bridge-01.lvt` (`rule_C5`) |
| **C6** | Nếu người dùng gọi `compute={func}` nhưng gói `fastfunc.sty` chưa được đồng bộ vào môi trường, `tsbook` phát thông báo lỗi chuẩn chỉ rõ lệnh khắc phục: `node scripts/sync-packages.mjs --build`. | `contract-compute-01.lvt` (`rule_C6`) |

---

## 11. Kiến trúc Tốc độ Ánh sáng & Cộng sinh với `TeX Editor` / `fasttex-daemon` (`V1–V6`)

Để biến việc soạn sách LaTeX thành trải nghiệm mượt như soạn thảo trực quan thời gian thực (60 FPS cảm nhận):

1. **Kiến trúc Hai Giai đoạn Nạp cho Precompiled Format (`tsbook.fmt`):**
   - `tsbook.cls` được chia rạch ròi giữa **Phần Hạt nhân Tĩnh** (`expl3`, `amsmath`, `fontspec`, `unicode-math`, toàn bộ mô-đun `tscore-*` và mã Lua `ts*.lua`) và **Phần Cấu hình Động** (`\TSApplyOptions{style=..., lang=..., mode=...}`).
   - `fasttex-daemon` có thể dump sẵn toàn bộ Phần Hạt nhân Tĩnh vào một tệp nhị phân `tsbook.fmt` một lần duy nhất! Khi biên dịch tài liệu của người dùng, LuaTeX bỏ qua 95% thời gian khởi tạo gói, chỉ đọc `tsstyle-<tên>.sty` (vốn chỉ gán các thanh ghi token đã định sẵn) trong **< 15 mili-giây**!
2. **Biên dịch Vi phân Từng Khối (`Block-Level Live Preview ≤ 50 ms`):**
   - `tscore-api` cung cấp chế độ móc siêu nhẹ `\TSFocusOnly{<nhãn-hoặc-dòng-bắt-đầu>}{<dòng-kết-thúc>}` dành riêng cho `fasttex-daemon`: giữ nguyên bộ đếm chương/mục/định lý từ cache `<job>.tsstate.lua`, chỉ dàn trang đúng chương hoặc hộp `BookExample` mà con trỏ của người dùng đang đứng! Kết quả: sửa một công thức ở trang 480 của cuốn sách 600 trang xuất PDF xem trước trong **35–50 ms** thay vì dựng lại 600 trang!
3. **Đồng bộ Siêu dữ liệu Trực tiếp cho Giao diện `TeX Editor` (`manifest-ui.json`):**
   - `tsgen.py` tự động xuất một tệp `tsbook-schema.json` duy nhất chứa toàn bộ danh sách 15 style (kèm bảng màu preview), 38 lệnh/môi trường, gợi ý tự hoàn thành (autocomplete snippets), kiểu dữ liệu từng khóa và mô tả tiếng Việt/Anh. `TeX Editor` đọc trực tiếp tệp JSON này — **không bao giờ phải sửa tay `snippets.ts` mỗi khi thêm style hay khóa mới!**

| Mã | Luật Tốc độ & Tích hợp Editor | Công cụ kiểm |
| :--- | :--- | :--- |
| **V1** | Mọi phông trong `tscore-fonts` và `tsstyle-*` PHẢI nạp theo tên tệp `.otf` trực tiếp kèm `Renderer=Node`, tuyệt đối không gọi truy vấn quét họ phông hệ thống của `fontconfig`/`luaotfload`. | `tscheck.py` (`rule_V1`) |
| **V2** | `tsbook` PHẢI hỗ trợ cả hai cách nạp: nạp chuẩn `\documentclass[...]{tsbook}` trên mọi máy TeX Live và nạp nhanh qua format dựng sẵn `tsbook.fmt` + `\TSApplyOptions{...}` trong `fasttex-daemon` cho kết quả PDF giống hệt nhau từng byte nội dung. | `tsbench.py` (`rule_V2`) |
| **V3** | Không mô-đun nào được thực thi tính toán nặng hay nạp tệp tài nguyên chưa dùng tới ở thời điểm nạp gói; các mô-đun ít dùng (ví dụ `tsqrcode.lua`, phiếu tô `answersheet`) chỉ nạp lười lần đầu tiên lệnh đó xuất hiện trong tài liệu. | `tscheck.py` (`rule_V3`) |
| **V4** | Mọi hộp `tscore-frame` và khối `\BookBeside` PHẢI giữ nguyên thông tin dòng nguồn SyncTeX bên trong để cú nhấp đúp trên trang xem trước của `TeX Editor` nhảy chính xác tới đúng dòng lệnh bên trong hộp. | `tscheck.py` (`rule_V4`) |
| **V5** | `tsgen.py` tự động sinh `tsbook-schema.json`; `TeX Editor` đọc bảng style, màu nhận diện và gợi ý lệnh từ tệp này làm nguồn sự thật duy nhất. | `tsgen.py --check` (`rule_V5`) |
| **V6** | Không một lệnh nào của `tsbook` được yêu cầu `-shell-escape`; toàn bộ hệ thống chạy an toàn tuyệt đối trong sandbox đám mây và máy cá nhân (`restricted \write18` tắt vẫn chạy 100%). | `tscheck.py` (`rule_V6`) |

---

## 12. Máy Sinh Mã `tsgen.py` & Bản Thiết kế Khai báo `style.toml` (`M1–M6`)

Hãy xem vẻ đẹp của một style hoàn chỉnh trong thế hệ mới: thay vì hàng trăm dòng macro rối rắm, toàn bộ thiết kế của **`calculus-modern`** được biểu đạt trọn vẹn, minh bạch và kiểm chứng được 100% chỉ trong một tệp **`style.toml`**:

```toml
# styles/calculus-modern/style.toml — Nguồn sự thật duy nhất của style calculus-modern
name        = "calculus-modern"
title_vi    = "Giải tích Hiện đại"
title_en    = "Modern Calculus"
category    = "university-stem"
layout      = "asymmetric-margin"     # classic-wide | asymmetric-margin | cornell-split
custom_recipe = false                 # 100% sinh tự động, 0 dòng mã TeX viết tay!

[fonts]
serif = { regular = "LibertinusSerif-Regular.otf", bold = "LibertinusSerif-Bold.otf", italic = "LibertinusSerif-Italic.otf", bold_italic = "LibertinusSerif-BoldItalic.otf" }
sans  = { regular = "texgyreheroscn-regular.otf",  bold = "texgyreheroscn-bold.otf",  italic = "texgyreheroscn-italic.otf",  bold_italic = "texgyreheroscn-bolditalic.otf" }
mono  = { regular = "Inconsolatazi4-Regular.otf",  bold = "Inconsolatazi4-Bold.otf" }
math  = { regular = "LibertinusMath-Regular.otf" }

[tokens]
"surface.canvas"    = "#FFFFFF"
"surface.subtle"    = "#F4F7FA"
"surface.highlight" = "#FFF8E1"
"ink.primary"       = "#111827"
"ink.muted"         = "#4B5563"
"accent.primary"    = "#0B6FB0"
"accent.secondary"  = "#A81F1F"
"accent.tertiary"   = "#1E6B34"
"stroke.grid"       = "#CBD2D9"
"page.inner"        = "18mm"
"page.outer"        = "52mm"
"margin.width"      = "36mm"
"box.radius"        = "2.5pt"
"box.accent-width"  = "2.5pt"

[tokens.custom]
strategy-bg = { bg = "#EAF5E4", fg = "ink.primary" }

[chrome]
header_style   = "edge-bar-and-mark"  # Thanh màu sát mép ngoài + tiêu đề mục + số trang
edge_bar_width = "3mm"
edge_bar_color = "accent.secondary"
chapter_tab    = false
head_rule      = "0pt"

[headings]
chapter    = { archetype = "number-tab", badge_bg = "accent.secondary", badge_fg = "surface.canvas", title_color = "accent.primary", uppercase = true, rule = "stroke.grid" }
section    = { archetype = "pill-number", badge_bg = "accent.secondary", badge_fg = "surface.canvas", title_color = "accent.primary", uppercase = true, rule = "accent.primary" }
subsection = { archetype = "clean-inline", num_color = "accent.secondary", title_color = "ink.primary" }

[frames]
theorem    = { archetype = "card-outline", border = "stroke.grid", bg = "surface.subtle", title_color = "accent.primary" }
concept    = { archetype = "accent-bar",   accent = "accent.primary", bg = "surface.subtle", title_color = "accent.primary" }
example    = { archetype = "minimal-rule", rule_top = "stroke.grid", title_color = "accent.secondary", pad_x = "0pt" }
strategy   = { archetype = "header-band",  accent = "accent.tertiary", bg = "custom.strategy-bg", title_color = "accent.tertiary" }
warning    = { archetype = "accent-bar",   accent = "accent.secondary", bg = "surface.highlight", title_color = "accent.secondary" }
summary    = { archetype = "card-outline", border = "accent.primary", bg = "surface.canvas", title_color = "accent.primary" }

[labels]
objectives = { vi = "Trọng tâm khái niệm", en = "Focus on concepts" }
check      = { vi = "Kiểm tra nhanh",      en = "Quick check" }
```

### 12.1 Bảng Phân định Sinh Tự động và Viết Tay

| Tệp | Ai tạo | Nguồn sinh |
| :--- | :---: | :--- |
| `core/src/tsbook.dtx`, `tscore-api.dtx`, `tscore-tokens.dtx`, `tscore-msg.dtx` | **Máy sinh (`tsgen.py`)** | `tokens.toml`, `keys.toml`, `components.toml`, `VERSION` |
| `styles/<tên>/src/tsstyle-<tên>.dtx` | **Máy sinh (`tsgen.py`)** | `styles/<tên>/style.toml` |
| `styles/<tên>/examples/conformance.tex` | **Máy sinh (`tsgen.py`)** | Khuôn kiểm định 38 thành phần chuẩn |
| `styles/<tên>/testfiles/contract-*.lvt` | **Máy sinh (`tsgen.py`)** | Kiểm nạp, token, WCAG, 4 chế độ, cầu nối Compute |
| Bảng tra cứu API, khóa, token trong tài liệu `l3build doc` & `tsbook-schema.json` | **Máy sinh (`tsgen.py`)** | `*.toml` |
| `core/src/tscore-<mô-đun>.dtx` & `core/src/lua/ts*.lua` | **Viết tay chuẩn mực** | Viết 1 lần duy nhất ở hạt nhân |
| `styles/<tên>/examples/showcase.tex`, `README.md`, `CHANGELOG.md` | **Viết tay** | Nội dung sư phạm mẫu đặc trưng từng ngành |

| Mã | Luật Sinh mã & Mở rộng | Công cụ kiểm |
| :--- | :--- | :--- |
| **M1** | Tạo một style mới trong thư viện chỉ cần tạo thư mục `styles/<tên>/`, viết `style.toml` và `showcase.tex`, rồi chạy `python3 tools/tsgen.py`. | `tsgen.py` (`rule_M1`) |
| **M2** | `tsgen.py` kiểm tra toàn bộ ràng buộc kiểu dữ liệu, sự tồn tại của tệp phông `.otf`, tỷ lệ tương phản màu ở cả 4 chế độ ngay tại thời điểm sinh mã (trước cả khi gọi TeX!). | `tsgen.py` (`rule_M2`) |
| **M3** | Mọi nhãn song ngữ (`vi`, `en`) khai trong `[labels]` tự động được bảo vệ khoảng trắng và kiểm tra ký tự hợp lệ Unicode NFC. | `tsgen.py` (`rule_M3`) |
| **M4** | Khi nâng cấp hoặc thêm một thành phần mới vào `components.toml`, `tsgen.py` tự động cập nhật `conformance.tex` và `tscore-api.dtx` cho toàn bộ 15 style cùng lúc. | `tsgen.py` (`rule_M4`) |
| **M5** | Mọi `style.toml` PHẢI tự chứa đầy đủ bản sắc của mình; CẤM kế thừa chồng chéo nhiều tầng giữa các style gây hiệu ứng domino khi sửa một style. | `tscheck.py` (`rule_M5`) |
| **M6** | Tài liệu hướng dẫn người dùng & đặc tả kỹ thuật của mỗi gói dựng tự động qua `l3build doc` với 0 cảnh báo. | `tscheck.py full` (`rule_M6`) |

---

## 13. Hệ sinh thái 15 Style Xuất bản Đẳng cấp Quốc tế

Tất cả 15 style dùng chung một API tác giả duy nhất nhưng mang **15 cá tính thị giác hoàn toàn độc bản**, sử dụng 100% phông OpenType tự do có sẵn trong TeX Live và hỗ trợ tiếng Việt sắc nét tuyệt đối:

| # | Mã Style (`style=...`) | Dòng ấn phẩm mục tiêu | Bố cục mặt trang | Cặp phông chủ đạo (Serif / Sans / Math) | Dấu ấn thị giác đặc trưng |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 0 | `plain` | Bản thảo chuẩn / Tham chiếu tối giản | `classic-wide` | Latin Modern / Latin ModernMath | Thanh sạch tuyệt đối, tốc độ biên dịch cực đại, chuẩn đối chiếu lõi |
| 1 | `calculus-classic` | Giáo trình Giải tích đại cương kinh điển | `asymmetric-margin` | STIX Two Text / TeX Gyre Heros / STIX Two Math | Sắc xanh navy – đỏ trầm, cột lề rộng cho hình & chú giải trực quan |
| 2 | `calculus-modern` | Giải tích & Toán cao cấp hiện đại | `asymmetric-margin` | Libertinus Serif / TeX Gyre Heros Cn / Libertinus Math | Tab số chương đỏ thẫm, thanh màu tràn mép trang, khung mảnh tinh gọn |
| 3 | `further-pure` | Toán chuyên sâu chương trình quốc tế | `classic-wide` | TeX Gyre Termes / Fira Sans / TeX Gyre Termes Math | Huy hiệu nổi (`floating-badge`), tab chỉ mục chương dọc mép giấy |
| 4 | `pure-mathematics` | Toán thuần túy & Giải tích hàm | `classic-wide` | Libertinus Serif / Source Sans 3 / Libertinus Math | Mở chương tối giản thanh lịch, bảng tự kiểm tra (`Checklist`) rõ nét |
| 5 | `math-coursebook` | Sách giáo khoa Toán phổ thông hiện đại | `classic-wide` | Source Serif 4 / Source Sans 3 / STIX Two Math | Dải băng tiêu đề màu tươi sáng (`header-band`), ví dụ mẫu từng bước |
| 6 | `math-lower-secondary` | Toán Trung học Cơ sở trực quan | `classic-wide` | Gentium Plus / Fira Sans / Libertinus Math | Khung biểu tượng chia cột (`split-banner`), thân thiện, thoáng mắt |
| 7 | `math-topics` | Sách chuyên đề & Ôn tập hệ thống | `asymmetric-margin` | TeX Gyre Pagella / Fira Sans / TeX Gyre Pagella Math | Hệ thống ghi chú lề mật độ cao, chỉ mục thuật ngữ & sơ đồ bao phủ |
| 8 | `highschool-vn` | Sách luyện thi & Đề chuẩn THPT Việt Nam | `classic-wide` | STIX Two Text / Be Vietnam Pro (hoặc Fira Sans) / STIX Two Math | Tối ưu cho cấu trúc đề 3 phần (Trắc nghiệm, Đúng/Sai, Trả lời ngắn) & phiếu tô |
| 9 | `solution-manual` | Sách Giải chi tiết & Hướng dẫn chấm | `classic-wide` | Libertinus Serif / Fira Sans / Libertinus Math | Nhịp điệu 2 cột bước giải (`\BookStep`), thẻ điểm lề phải, mã QR vector |
| 10 | `olympiad-contest` | Tuyển tập Đề thi & Lời giải Olympiad | `classic-wide` | NewComputerModern10 / NewCM Sans / NewCM Math | Vẻ đẹp kinh điển hàn lâm, cơ chế gom Gợi ý → Lời giải cuối sách siêu mượt |
| 11 | `olympiad-topic` | Chuyên khảo Toán Olympiad theo chủ đề | `classic-wide` | TeX Gyre Pagella / TeX Gyre Heros / Pagella Math | Tối ưu cho chuỗi Định lý – Bổ đề – Chứng minh (`minimal-rule`) trang trọng |
| 12 | `physics-university` | Giáo trình Vật lý Đại học | `asymmetric-margin` | STIX Two Text / Source Sans 3 / STIX Two Math | Khung chiến lược giải bài 4 bước (*Mô hình – Thiết lập – Giải – Kiểm chứng*) |
| 13 | `physics-diploma` | Vật lý Tú tài Quốc tế | `asymmetric-margin` | Source Serif 4 / Fira Sans / Fira Math (hoặc STIX Two) | Cột lề công thức & dữ kiện hằng số, hộp thí nghiệm & câu hỏi định lượng |
| 14 | `cornell` | Sổ tay Học tập Chủ động Cornell | `cornell-split` | Libertinus Serif / Fira Sans / Libertinus Math | Cột gợi ý trái, lưới chấm (`dot-grid` XObject) siêu nhanh, ô tổng kết cuối trang |

---

## 14. Tiếp cận Toàn cầu, PDF/UA-2 & Chất lượng Chế bản (`Q1–Q7`)

Một cuốn sách tồn tại bền vững muôn đời không chỉ đẹp trên giấy in năm 2027 mà còn phải đọc được hoàn hảo bởi máy đọc màn hình, công cụ lập chỉ mục AI và trình lưu trữ quốc gia vào năm 2077:

| Mã | Luật Chất lượng Ấn phẩm & Tiếp cận | Công cụ kiểm |
| :--- | :--- | :--- |
| **Q1** | **Tương thích gốc PDF/UA-2:** Toàn bộ 15/15 style PHẢI biên dịch sạch, cân bằng 100% thẻ mở/đóng đoạn và cấu trúc (`Part`, `Sect`, `H1`–`H3`, `Aside`, `Figure`, `Table`, `L`, `LI`, `Formula`) khi bật `\DocumentMetadata{lang=vi, pdfstandard=ua-2, tagging=on}`. | `tscheck.py ua2` (`rule_Q1`) |
| **Q2** | Mọi `\BookFigure` và `\BookMarginFigure` bắt buộc có khóa `alt={...}` không rỗng để gắn `/Alt` chuẩn vào cây cấu trúc PDF (chế độ `draft` cho phép cảnh báo, chế độ xuất bản báo lỗi cứng nếu bỏ trống). | `tscheck.py` (`rule_Q2`) |
| **Q3** | Siêu dữ liệu XMP chuẩn ISO (`dc:title`, `dc:creator`, `dc:language`, `pdfuaid:part`) và cây mục lục PDF Bookmarks (Unicode đầy đủ dấu tiếng Việt, không lẫn token TeX) tự động sinh từ `\BookSetup`. | `tscheck.py` (`rule_Q3`) |
| **Q4** | Không dựa vào màu sắc đơn thuần để truyền đạt thông tin sư phạm: mọi hộp `warning`, `tip`, `theorem`, đáp án đúng trong chế độ `teacher` đều có nhãn chữ hoặc ký hiệu hình học đi kèm màu sắc. | `tscheck.py` (`rule_Q4`) |
| **Q5** | **Nội dung Showcase Nguyên bản 100%:** Toàn bộ `examples/showcase.tex` của 15 style PHẢI là nội dung toán học – vật lý chính xác, viết mới hoàn toàn, không chứa chữ giả `Lorem ipsum` và không sao chép nguyên văn đoạn trích có bản quyền của nhà xuất bản thương mại. | `tscheck.py` + người duyệt (`rule_Q5`) |
| **Q6** | Tinh chỉnh vi mô chữ Việt + Toán (`microtype` độ giãn chữ chuẩn LuaTeX + khoảng thở dấu ngoặc/công thức nội dòng) bật mặc định ở lõi để giảm thiểu tuyệt đối `Overfull \hbox` (ngưỡng cứng `≤ 0,5 pt`). | `tscheck.py` (`rule_Q6`) |
| **Q7** | Mọi tài sản đồ họa đi kèm style (nếu có trong `assets/`) PHẢI là vector thuần (PDF 1.5+ không nhúng phông lạ hoặc mã vẽ PDF gốc), dung lượng mỗi style trong Git **≤ 2 MB**. | `tscheck.py` (`rule_Q7`) |

---

## 15. Hệ thống Cổng Chất lượng Tự động (`T1–T10`)

Mọi luật trong tài liệu này được bảo vệ bởi dàn kiểm chứng tự động hai tầng (tương tự kiến trúc CI siêu tốc vừa chứng minh hiệu quả tuyệt đối trên `TeX-Compute Library`):

1. **Tầng Nhanh (`python3 tools/tscheck.py fast` — chạy < 1,5 giây, không cần gọi TeX):**
   - Kiểm `tsgen.py --check` (0 tệp sinh bị lệch).
   - Kiểm toàn bộ cây thư mục, giới hạn số dòng, cấm `\ExplSyntaxOff`, cấm gói ngoại lai (`tcolorbox`, `tikz`, `titlesec`, `fancyhdr`), cấm màu/số đo viết cứng.
   - Giải tích màu tĩnh trong không gian CIE/OKLab: kiểm tra toàn bộ ma trận tương phản WCAG của 15 `style.toml` ở cả 4 chế độ (`color`, `print`, `gray`, `dark`) trong 50 mili-giây!
   - Kiểm tính duy nhất tên tệp cài phẳng trên toàn monorepo (`TeX-Style` + `TeX-Compute`).
2. **Tầng Đầy đủ trên CI (`python3 tools/tscheck.py full` — chạy song song theo ma trận style):**
   - **`T1` (`l3build check`)**: Chạy toàn bộ test đơn vị `.lvt`/`.tlg` của `core/` và từng style trên `luatex` (TeX Live hiện hành & bản năm trước).
   - **`T2` (Độ phủ 100%)**: Mọi thành phần trong `components.toml`, mọi khóa trong `keys.toml`, mọi token trong `tokens.toml`, mọi thông báo lỗi đều xuất hiện trong ít nhất một test `.lvt`.
   - **`T3` (Test Hợp đồng Sinh tự động)**: Kiểm tra giao dịch lồng nhau, thứ tự khóa bất kỳ, từ chối khóa lạ, triệt tiêu lời giải khi `solutions=hide`, cộng điểm tự động.
   - **`T4` (Ma trận Bất biến `conformance.tex`)**: Biên dịch cùng một tệp `conformance.tex` (dùng đủ 100% 38 thành phần!) qua tất cả 15 style × 4 chế độ (`60` bản dựng): 0 lỗi, 0 cảnh báo, 0 `Overfull > 0,5 pt`.
   - **`T5` (Kiểm PDF/UA-2)**: Biên dịch toàn bộ 15 style với `\DocumentMetadata{pdfstandard=ua-2, tagging=on}`, kiểm tra 0 lỗi `tagpdf` và sự toàn vẹn của cây cấu trúc PDF.
   - **`T6` (Cầu nối `TeX-Compute`)**: Biên dịch bài thử tích hợp cả 9 gói `*Compute` bên trong `tsbook` ở các chế độ `color`, `gray`, `dark`; kiểm tra ảnh xuất ra đổi màu đúng theo theme của style.
   - **`T7` (Hồi quy Thị giác & Nhạy Theme `tsvisual.py`)**: Render trang PDF sang PPM/PNG, kiểm tra không có trang trắng vô ý, đổi bảng màu thử nghiệm làm thay đổi điểm ảnh đúng vùng dự kiến, và đối chiếu MD5 với `figures.md5`.
   - **`T8` (Cài sạch Độc lập)**: Đồng bộ bằng `node scripts/sync-packages.mjs` vào thư mục rỗng tạm thời và dựng `showcase.tex` chỉ với `TEXINPUTS` trỏ vào thư mục phẳng đó (mô phỏng chính xác `fasttex-daemon`).
   - **`T9` (Cổng Tốc độ `tsbench.py`)**: Đo G2 (`≤ 0,25 s` nạp lạnh), G3 (`≥ 65 trang/giây` lạnh, `≥ 200 trang/giây` qua `.fmt`), G4 (`≤ 50 ms` live-block); chặn mọi commit làm chậm quá `10%`.
   - **`T10` (Cấm lỗi ẩn trong `.tlg`)**: Không một tệp `.tlg` nào được chứa dòng bắt đầu bằng `!` hoặc `LaTeX Warning`.

---

## 16. Chiến lược Bất tử Hóa — Tồn tại Bền vững Muôn đời

Vì sao kiến trúc này sẽ vẫn biên dịch nguyên vẹn sau 20, 30 hay 50 năm nữa trong khi các bộ mẫu LaTeX thông thường hỏng chỉ sau 2 mùa nâng cấp TeX Live?

1. **Zero Fragile Middleware (Không phụ thuộc gói trung gian dễ gãy):** Lịch sử 30 năm của LaTeX chứng minh 95% sự đổ vỡ khi nâng cấp TeX Live xảy ra ở các gói can thiệp thô bạo vào lệnh nội bộ của LaTeX2e (`titlesec`, `fancyhdr`, `tcolorbox`, `etoolbox`, ` tabu`, `mdframed`). `tsbook` v2 cắt đứt hoàn toàn với tất cả chúng, chỉ đứng trên **ba trụ cột chính thống được đội ngũ LaTeX Kernel & LuaTeX bảo hộ vĩnh viễn**:
   - Chuẩn ngôn ngữ hạt nhân **`expl3` / `ltshipout` / `lttagging`**.
   - Giao diện C/Lua gốc của **LuaTeX** (`node`, `pdf`, `tex`, `font`).
   - Định dạng đồ họa vector **ISO 32000 (PDF)** và **ISO/IEC 14496-22 (OpenType)** — những chuẩn công nghiệp lưu trữ nhân loại không bao giờ mất khả năng đọc.
2. **Dữ liệu Sống Lâu Hơn Mã Lệnh:** Toàn bộ tri thức thẩm mỹ của 15 style nằm trong các tệp `style.toml` thuần văn bản UTF-8 tự mô tả, tách rời hoàn toàn khỏi cơ chế thực thi. Dù 40 năm sau nhân kết xuất có tiến hóa thêm một thế hệ mới, chỉ cần cập nhật bộ phát mã `tsgen.py` một lần duy nhất, toàn bộ kho tàng style và hàng vạn trang bản thảo `\Book...` lập tức tái sinh mà không phải sửa một dòng nào.

---

## 17. Lộ trình Xây dựng trên `TeX-Docs-v2` (5 Đợt Thực thi Rõ ràng)

Thiết kế này sẵn sàng chuyển hóa thẳng thành kế hoạch thi công chi tiết (`plan-012_tex-style-rebuild.md`) theo 5 đợt tuần tự – song song:

```mermaid
flowchart LR
    R0["R0 · Nền móng & Máy sinh<br/>tokens.toml · keys.toml · components.toml<br/>tsgen.py · tscheck.py · tsbench.py · tsvisual.py"]
    R1["R1 · Động cơ Lua-PDF & Hạt nhân tscore<br/>tsframe.lua · tspage.lua · tsmargin.lua · tsqrcode.lua<br/>tscore-* + style plain xanh 100% (G1–G8)"]
    R2["R2 · Cầu nối TeX-Compute & 3 Style Thí điểm<br/>tscore-compute ◀▶ tccore<br/>calculus-modern · olympiad-contest · cornell"]
    R3["R3 · Song song Hóa 12 Style Còn lại<br/>Mỗi style = 1 style.toml + 1 showcase.tex<br/>Kiểm định 60 bản dựng + PDF/UA-2"]
    R4["R4 · Hợp nhất TeX Editor & Tốc độ Ánh sáng<br/>tsbook.fmt · block-live-preview ≤ 50ms<br/>tsbook-schema.json · Gỡ bỏ mã cũ"]

    R0 --> R1 --> R2 --> R3 --> R4
```

- **Đợt R0 (Công cụ & Hợp đồng Dữ liệu):** Chốt `tokens.toml`, `keys.toml`, `components.toml`; xây `tsgen.py`, `tscheck.py`, `tsbench.py`, `tsvisual.py` và workflow CI chọn lọc nhanh (`[only ...]`, `[bless ...]`).
- **Đợt R1 (Hạt nhân `tscore` & Động cơ Lua-PDF):** Xây 5 mô-đun Lua (`tsstate`, `tsframe`, `tspage`, `tsmargin`, `tsqrcode`) và các mô-đun `.dtx` của `core/`; chứng minh ngưỡng tốc độ **G2 (≤ 0,25 s)**, **G3 (≥ 65 trang/giây)** và **G7 (PDF/UA-2)** ngay trên style `plain`.
- **Đợt R2 (Cầu nối `tccore` & 3 Cực Thí điểm):** Kết nối hoàn hảo với 9 gói `TeX-Compute Library` và chinh phục 3 bố cục thử thách nhất: `calculus-modern` (lề bất đối xứng + thanh tràn mép), `olympiad-contest` (gom gợi ý & lời giải quy mô lớn), `cornell` (bố cục 2 vùng + lưới chấm XObject).
- **Đợt R3 (Phủ kín 12 Style Xuất bản Còn lại):** Nhờ `style.toml` + `tsgen.py`, 12 style còn lại có thể triển khai song song với tốc độ cực nhanh, đồng bộ 100% chất lượng, không phát sinh nợ kỹ thuật.
- **Đợt R4 (Gia tốc `fasttex-daemon` & Đồng bộ `TeX Editor`):** Bật `tsbook.fmt`, biên dịch vi phân `≤ 50 ms`, nạp `tsbook-schema.json` vào `TeX Editor`, đồng bộ `builtin_packages` và khóa mốc `baseline.json`.

---

## 18. Danh mục Cố ý Bỏ ("Một Nghìn Lời Từ Chối")

Sự vĩ đại của một kiến trúc được định nghĩa bởi những thứ nó **kiên quyết từ chối**:

| Hạng mục bị loại bỏ vĩnh viễn | Lý do từ nguyên lý gốc |
| :--- | :--- |
| **`tcolorbox`, `mdframed`, `tikz[remember picture,overlay]` trong lõi & style** | Thủ phạm số 1 gây chậm biên dịch 20–50 lần và làm vỡ cây thẻ đoạn PDF/UA-2. Thay bằng `tsframe.lua` & `tspage.lua`. |
| **`titlesec`, `fancyhdr`, `emptypage`, `zref-savepos`, `qrcode.sty`** | Gói LaTeX2e cũ dễ gãy khi nâng cấp kernel hoặc tốn nhiều lượt ghi `.aux`. Thay bằng cơ chế gốc của `expl3` + Lua. |
| **Nhánh tương thích `pdflatex` và `xelatex` cho `TeX-Style`** | Giữ đa engine ở tầng chế bản sách sẽ khóa chặt hệ thống khỏi node callbacks, PDF XObject trực tiếp và OpenType tiếng Việt hiện đại. (Riêng `TeX-Compute` vẫn hỗ trợ cả 3 engine theo `Design 001`.) |
| **Khối mã `\ExplSyntaxOff`, `\def`, `\newcommand` trong mã gói** | Phá hủy khả năng kiểm chứng tĩnh và tạo rò rỉ khoảng trắng/biến toàn cục. |
| **Túi khóa dùng chung một đống (`tsbook / block` cũ)** | Cho phép khóa sai lọt qua im lặng và rò rỉ giá trị giữa các hộp lồng nhau. Thay bằng hợp đồng khóa riêng cho từng thành phần sinh từ `components.toml`. |
| **Tiền tố lệnh riêng cho từng style (`\st...`, `\sm...`, `\cp...`) & lớp tương thích ngược** | Khóa chặt bản thảo vào một style duy nhất. Chỉ tồn tại duy nhất ngôn ngữ `\Book...` / `Book...`. |
| **Phông thương mại độc quyền hoặc quét phông hệ điều hành** | Phá vỡ tính tái lập 100% giữa máy cá nhân, đám mây và CI sau nhiều thập kỷ. |
| **Vẽ đồ thị hàm số, bảng biến thiên, hình học phẳng bên trong gói Style** | Vi phạm định luật phân tách mối quan tâm: mọi tính toán & hình vẽ toán học thuộc về `TeX-Compute Library`. |

---

## 19. Bảng Tra Toàn bộ Mã Luật

Mỗi mã luật dưới đây ánh xạ 1–1 tới một hàm kiểm tự động `rule_<mã>` trong `tools/tscheck.py` (hoặc bài đo trong `tools/tsbench.py` / `tools/tsvisual.py`):

| Nhóm Luật | Dải Mã | Mục Tham chiếu | Trách nhiệm Kiểm chứng Chính |
| :--- | :---: | :---: | :--- |
| **Mục tiêu Vật lý** | `G1–G8` | §1 | `tscheck.py`, `tsbench.py`, `tsvisual.py` |
| **Định luật Nền tảng** | `Đ1–Đ10` | §2 | Hệ tiên đề gốc suy ra mọi luật bên dưới |
| **Kiến trúc Phân tầng** | `A1–A6` | §4 | `tscheck.py` (đồ thị phụ thuộc, cấm gói ngoài, cấm `\ExplSyntaxOff`) |
| **Cấu trúc & Tệp nguồn** | `S1–S8` | §5 | `tscheck.py` (cây thư mục, `tsgen --check`, cài phẳng, giới hạn dòng) |
| **Ngôn ngữ Tác giả** | `U1–U8` | §6 | `tscheck.py` + bộ test hợp đồng `contract-*.lvt` |
| **Token & Không gian Màu** | `K1–K9` | §7 | `tsgen.py` & `tscheck.py` (cấm màu cứng, WCAG 4 chế độ, CMYK đen thuần, phông `.otf`) |
| **Động cơ Khung Lua-PDF** | `F1–F7` | §8 | `tscheck.py` + `frame-*.lvt` (ngắt trang, lồng hộp, PDF XObject, `/Artifact`) |
| **Dàn trang & Luồng Sư phạm** | `L1–L8` | §9 | `tscheck.py` + `layout/margin/exam-*.lvt` (chống đè lề 1 lượt, hội tụ `.tsstate.lua`, QR Lua) |
| **Cầu nối `TeX-Compute`** | `C1–C6` | §10 | `tscheck.py` + `compute-bridge-*.lvt` (đồng bộ theme `tccore`, nạp lười, đồng bộ `locale`) |
| **Tốc độ & Tích hợp Editor** | `V1–V6` | §11 | `tsbench.py` + `tsgen.py` (`tsbook.fmt`, live-block `≤ 50 ms`, SyncTeX, `tsbook-schema.json`) |
| **Máy Sinh Mã & `style.toml`** | `M1–M6` | §12 | `tsgen.py --check` & `l3build doc` |
| **Chất lượng & PDF/UA-2** | `Q1–Q7` | §14 | `tscheck.py ua2` (`\DocumentMetadata`, `alt`, XMP, `Overfull ≤ 0,5 pt`) |
| **Cổng Kiểm thử CI** | `T1–T10` | §15 | Chuỗi pipeline CI hai tầng `fast` & `full` |

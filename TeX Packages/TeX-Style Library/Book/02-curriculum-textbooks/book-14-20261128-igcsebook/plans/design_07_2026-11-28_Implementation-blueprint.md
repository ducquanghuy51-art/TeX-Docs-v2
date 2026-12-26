# MASTER IMPLEMENTATION BLUEPRINT & EXECUTION PLAN

- **Ngày lập:** 2026-11-28. **Đặc tả đầu vào:** `design/design_06_2026-11-28_SCL-v5-checkpoint.md` (sau đây gọi là **CHECKPOINT**, nguồn giá trị duy nhất). `design_01` … `design_05` là nhật ký bằng chứng.
- **Phạm vi lượt này:** chỉ lập kế hoạch. **Không có mã triển khai.**
- **Bố cục:** Phần I → V. Đề bài ghi "6 phần" nhưng liệt kê 5; tài liệu theo đúng 5 phần được liệt kê.

## 0. Ngữ cảnh đã chốt và đã kiểm trên máy

| Hạng mục | Kết quả |
|---|---|
| Sản phẩm | Class `igcsebook.cls` + các `.sty` tách lớp |
| Phân phối TeX | TeX Live 2025; LuaHBTeX 1.22.0; XeTeX có sẵn |
| Gói | `geometry`, `fontspec`, `xcolor`, `tikz`, `tcolorbox` 6.8.0, `tasks`, `multicol`, `unicode-math`, `mathtools`, `enumitem`, `hyperref`, `l3build`: đều có |
| Nhân LaTeX | Có `\LastMark` (tham số `O{page} m`) và lớp mark `2e-right-nonempty` |
| Công cụ | `pdfinfo`, `pdffonts`, `pdftoppm`, PyMuPDF, Pillow, NumPy, fontTools: có |
| **Font bản mẫu** | **Không tìm thấy** DIN, Officina Sans, Times Ten, Courier Std, Mathematical Pi, Frutiger trong `fc-list` và thư mục font Windows |
| Font có thể thay | TeX Gyre Termes, TeX Gyre Cursor, Fira Sans, STIX Two Math, TeX Gyre Termes Math; Windows có Bahnschrift. Barlow, D-DIN không có |
| Quyết định đã duyệt | Chuẩn hoá lỗi gốc (GR-12); làm đối xứng CF-18, 26, 27, 30 |

### 0.1 Đo độ khớp bề rộng của font thay thế

Đo bằng LuaLaTeX, HarfBuzz, trên chuỗi hiệu chuẩn của CHECKPOINT. **Tỷ lệ = bề rộng font thay ÷ bề rộng mẫu.** Bahnschrift được tách thành 4 instance tĩnh (wght 300/400/500/700) trong thư mục tạm để đo.

| Vai trò gốc | Ứng viên | Tỷ lệ đo được | Nhận định |
|---|---|---|---|
| DIN (8 chuỗi) | Bahnschrift | 0.974 – 1.020 | Lệch ≤ 2.6% |
| DIN (8 chuỗi) | Fira Sans | 0.945 – 1.022 | Lệch ≤ 2.4%, trừ Heavy thay Black: −5.5% |
| Officina Book (2) | Fira Sans Book | 1.088 – 1.094 | Ổn định; hệ số bù ≈ **0.916** |
| Times Ten (3) | TeX Gyre Termes | 0.925 – 0.929 | Rất ổn định; hệ số bù ngang ≈ **1.078** |
| Courier Std (1) | TeX Gyre Cursor | 1.001 | Gần trùng |

- **Giới hạn:** chỉ đo **bề rộng**, không đo hình dáng, x-height hay độ đậm. Chưa đo Officina Bold, Courier Bold, font toán.
- **Hệ quả:** có hệ số bù theo vai trò thì điểm ngắt dòng *có thể* gần mẫu; điều đó **chưa được kiểm trên đoạn văn**.

### 0.2 Kết quả rà soát đặc tả

| Mã | Phát hiện | Xử lý |
|---|---|---|
| AU-01 | CF-17 đã duyệt nhưng CMP-07, CMP-07R vẫn ghi y đo cũ | **Đã sửa trong CHECKPOINT** (44.3 / 52.3) |
| AU-02 | GR-14 không đặt tên pagestyle cho trang tiếp TOC; chưa có biến thể trang lẻ | ADR-12 |
| AU-03 | CHECKPOINT chưa có `textheight` | ADR-07 |
| AU-04 | CMP-24 chỉ có toạ độ trang chẵn | ADR-20 |
| AU-05 | Trang mở chương lẻ (Chapter 2 ở trang 13) chưa có hình học | ADR-13 |
| AU-06 | SHD-04 chưa có hình học | ADR-11 |
| AU-07 | Chế độ Multiply chỉ được kiểm cho SHD-01, 02 | ADR-11 |

---

# PHẦN I: KIỂM TOÁN ĐẶC TẢ & TRUY VẾT

## I.1 Ma trận truy vết

Ma trận đầy đủ nằm ở **Phụ lục A** cuối tài liệu. Nó được sinh và kiểm độ phủ bằng script đối chiếu với cả 6 file đặc tả.

**Quy ước trạng thái trong ma trận:** `[EXACT]`, `[ESTIMATED]`, `[HYPOTHESIS]`, `[QĐ]` (giá trị bạn đã duyệt, không phải số đo), `[OPEN]` / `[RESOLVED]` cho Watchlist. Ô có nhiều nhãn nghĩa là từng phần của mục đó có độ tin cậy khác nhau.

## I.2 Hồ sơ quyết định kiến trúc (ADR)

### A. Quyết định đã duyệt

Năm mục dưới đây ban đầu mang nhãn `[CẦN DUYỆT TRƯỚC KHI CODE]`. Phương án "Mặc định" của mỗi mục nay **có hiệu lực**.

#### ADR-01: Bộ font `[ĐÃ DUYỆT 2026-11-28: phương án 1A]`
- **Vấn đề:** không có font gốc trên máy (WL-01). Ảnh hưởng mọi trang, điểm ngắt dòng và ngắt trang.
- **Mặc định:** kiến trúc hai profile, chọn bằng `fontprofile=`.
  - `substitute` (làm trước): DIN → **Fira Sans** (DIN Black → Fira Heavy, bù ngang ≈ 1.058); Officina → Fira Sans, `Scale≈0.916`; Times Ten → Termes, `FakeStretch≈1.078`; Courier → Cursor; toán → TeX Gyre Termes Math, tập số nét rỗng từ STIX Two Math.
  - `licensed`: nạp file font do bạn cung cấp; chỉ khai báo tên file, không đổi module khác.
- **Phương án khác cho DIN:** Bahnschrift. Nó thuộc dòng chữ DIN nên có thể gần mẫu về hình hơn (**chưa so bằng mắt**). Đổi lại chỉ có trên Windows, là variable font phải tách instance; quyền tạo instance cần bạn tự kiểm.
- **Không làm:** trích font subset từ PDF mẫu.
- **Tác động:** profile `substitute` không đạt khớp hình chữ 100%.

#### ADR-02: Dùng PDF cả cuốn để đo bổ sung `[ĐÃ DUYỆT 2026-11-28: phương án 2A]`
- **Vấn đề:** WL-22, WL-24 (mở chương lẻ, số 2 chữ số) chặn M3; WL-10, 11, 15, 32 ảnh hưởng M3, M4. Trong `raw/` có file PDF ≈39MB, tên cho thấy là cả cuốn sách; **chưa mở**, chưa biết có đo chính xác được không.
- **Mặc định:** cho phép đọc file này **chỉ để đo**, thành một bước "M0: Bổ sung đặc tả" trước M1: kiểm tra chất lượng file, đóng WL khả thi, phát hành CHECKPOINT v6.
- **Nếu từ chối:** các layout thiếu bằng chứng vẫn tham số hoá, và class phát cảnh báo `unverified layout`.

#### ADR-03: Engine `[ĐÃ DUYỆT 2026-11-28: phương án 3A]`
- **Vấn đề:** hỗ trợ cả XeLaTeX buộc nhân đôi đường mã cho `\vadjust`, thuộc tính trang (TrimBox, page group), tracking, co giãn font và script Lua.
- **Mặc định:** **chỉ LuaLaTeX**. XeLaTeX gặp lỗi rõ ràng ngay khi nạp class.

#### ADR-04: Mục tiêu sản phẩm `[ĐÃ DUYỆT 2026-11-28: phương án 4A]`
- **Vấn đề:** bản mẫu được chỉnh tay theo trang (HR-17). Một class tự dàn trang không thể vừa tự động vừa trùng điểm ngắt từng trang.
- **Mặc định:** **class soạn sách tự động**. Việc tái tạo trang mẫu chỉ nằm trong file test, dùng `\columnbreak`, `\enlargethispage`, `\tighten`. Không đưa chỉnh tay theo trang vào class.

#### ADR-05: Thành phần chưa quan sát `[ĐÃ DUYỆT 2026-11-28: phương án 5A]`
- **Vấn đề:** trang investigation/ICT (WL-15), đồ thị có trục (WL-11), công thức nhiều dòng và đánh số (WL-10), trang i, ii, v.
- **Mặc định:** **không tự thiết kế**. Chỉ giữ hành vi chuẩn của `amsmath` với font đã chọn. Không có option `solutions` vì mẫu không có lời giải. Bổ sung sau khi có mẫu (có thể nhờ ADR-02).

### B. Khoá tự động (đều đảo ngược được qua token hoặc key)

| ADR | Vấn đề | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-06 | Gói gợi ý trong đề bài | **Không nạp** `titlesec` (cần khoảng cách đúng theo baseline), `fancyhdr` (đồ trang trí neo tuyệt đối qua hook shipout), `amsthm` (không có định lý), `booktabs` (bảng viền chấm), `cleveref` (WL-16 chưa có tham chiếu chéo), `microtype` (protrusion đổi điểm ngắt dòng), `amssymb` (đụng `unicode-math`) | `[AUTO-LOCKED]` |
| ADR-07 | Khung dọc (AU-03, WL-29, CF-13) | `top=74`, `topskip=7.15`, `textheight=571.15` = 7.15 + 47 × 12. Baseline đầu = 81.15 đúng số đo; baseline cuối = 645.15. Số học này khớp khung 74 → 645 (ES), nhưng chưa dựng thử. `\raggedbottom`. Tiêu đề ở đầu trang dùng hiệu chỉnh để baseline = 87.01. Tràn có chủ ý: `\enlargethispage` | `[AUTO-LOCKED]` |
| ADR-08 | In và màn hình | `mode=screen`: giấy = trim 535.75 × 697.32. `mode=print`: giấy 582.756 × 744.331, lệch **23.50** mỗi cạnh (đúng MediaBox mẫu), TrimBox = trim, BleedBox = trim + 8.50, dấu cắt theo GEO-01. Không dựng slug | `[AUTO-LOCKED]` |
| ADR-09 | Màu (WL-02, CF-01) | Token RGB theo vector. Key `pagegroup=none\|cmyk`, mặc định `none`. Có chỗ khai báo CMYK, để trống. Không tự quy đổi | `[AUTO-LOCKED]` |
| ADR-10 | Đường chấm (GR-10) | Một primitive TikZ duy nhất, tính bằng `\fpeval`; bảng gọi theo **từng cạnh ô**; cạnh dùng chung chỉ vẽ một lần | `[AUTO-LOCKED]` |
| ADR-11 | Bóng (AU-06, 07, WL-31) | Thử 1: fading PGF + blend multiply. Nghiệm thu: độ rộng 10–90% lệch ≤ 1bp. Nếu trượt: script sinh mặt nạ PNG từ token (không trích từ PDF mẫu). SHD-04 đo từ file P4 ở M4. Mọi bóng dùng Multiply (ES) | `[AUTO-LOCKED]` |
| ADR-12 | Pagestyle (AU-02) | Sáu style: `igmempty`, `igmtopic`, `igmchapopen` (= tab + CMP-19), `igmmain`, `igmindex`, `igmtoc`. `igmtoc` trang lẻ: "CONTENTS" căn phải L+420, kiểu TYP-RUNHEAD `[HYPOTHESIS]` | `[AUTO-LOCKED]` |
| ADR-13 | Mở chương lẻ, số 2 chữ số, tiêu đề 2 dòng (WL-22, 24, 25; AU-05) | Ưu tiên bằng chứng từ ADR-02. Nếu không có: toạ độ là key, mặc định dùng bố trí tương đối của trang chẵn, phát cảnh báo `unverified layout`. **Không coi giá trị mặc định này là đúng thiết kế** | Phụ thuộc ADR-02 |
| ADR-14 | Panel Topic (CF-03, WL-17) | `width`, `height`, `rule-right` là key. Mặc định: width = dòng dài nhất + 11.76 + 35, kẹp trong [342, 420]; height = baseline cuối − 76.5 + 18.6; rule-right = 10. Là đề xuất, không phải quy tắc đo được | `[AUTO-LOCKED]` |
| ADR-15 | Syllabus, thẻ lịch sử (CF-02, CF-06, WL-18, 19) | Syllabus chia mảnh bằng tay (`open=none\|top\|bottom`), vát 12 × 12. Thẻ neo đáy 637.16, key hạ tới 645.02; bao ảnh bằng `\parshape` với số dòng hẹp là key; COL-06 cố định | `[AUTO-LOCKED]` |
| ADR-16 | Quy tắc ngắt khối (CF-19, 22, 23; GR-16) | "(cont)" chỉ khi phần tiếp nằm ở trang chẵn (dựa vào `.aux`, cần chạy ≥ 2 lần), có key ép bật/tắt; `[HYPOTHESIS]`. Worked example không lặp tiêu đề; đệm đầu 26.5 khi mở bằng ví dụ con, 21.0 khi mở bằng đoạn văn; giữ thanh nhô 3 | `[AUTO-LOCKED]` |
| ADR-17 | Toán (CF-12, 14, WL-34) | `\bookfrac` theo MATH-06, trục 2.5, màu COL-01. Vạch 0.22 là key `thin`. Phần leading thêm tính từ chiều cao hộp toán, kẹp [0, 3], có lệnh chỉnh tay. Căn dùng glyph font toán với độ dày vạch chỉnh về ≈0.4 (ES), không vẽ lại path | `[AUTO-LOCKED]` |
| ADR-18 | Head trang lẻ (WL-33) | `\LastMark{2e-right}`; trang không có tiêu đề mục kế thừa mark trước | `[AUTO-LOCKED]` |
| ADR-19 | Index (MIC-16, 18, 19; WL-35) | Script Lua đọc `.idx`, tự sắp xếp và rút gọn trang, sinh `.ind`; cho ghi đè khoá sắp xếp. Danh sách từ chức năng bị bỏ qua là token. Không dùng cấu hình `makeindex` mặc định | `[AUTO-LOCKED]` |
| ADR-20 | Assessment (WL-32; AU-04) | Toạ độ tính tương đối theo L nên dùng được cả hai loại trang; ngắt được với cạnh hở như Syllabus; số tăng liên tục, có key ghi đè. `[HYPOTHESIS]` | `[AUTO-LOCKED]` |
| ADR-21 | Màu hộp theo Topic (WL-20, 30) | Hộp bài tập và Syllabus dùng màu chức năng cố định | `[AUTO-LOCKED]` |
| ADR-22 | Đường chấm lề (WL-23) | Coi là trang trí chương: key `marginrule=on\|off`, màu COL-07. Không gán ý nghĩa Core/Extended | `[AUTO-LOCKED]` |
| ADR-23 | Tài sản và quyền | Không trích ảnh, chân dung, tranh nhiệt kế, font từ PDF mẫu. Test dùng khung giữ chỗ đúng kích thước. Quyền dùng thiết kế và nội dung của sách thương mại khi **phát hành** là việc bạn cần tự xác nhận | `[AUTO-LOCKED]` |
| ADR-24 | Tiêu đề dài (WL-13, 25) | TOC: dòng 2 thụt treo tại X-CT, số trang ở dòng cuối. Panel: thụt 54. Tiêu đề chương: xuống dòng tại L+102, kèm cảnh báo | `[AUTO-LOCKED]` |
| ADR-25 | Hình học còn ES | Khoá theo giá trị CHECKPOINT: GEO-05 (neo đáy), GEO-08, GEO-09 (132 / 12), CMP-12 (200 / 12), độ lệch SHD-01–03, vị trí dừng CMP-19 | `[AUTO-LOCKED]` |
| ADR-26 | Đầu sách i, ii, v (WL-14) | Hỗ trợ đánh số La Mã; không dựng layout riêng | `[AUTO-LOCKED]` |

### C. Đối chiếu 23 mục Watchlist còn mở với ADR

| WL | 01 | 02 | 10 | 11 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADR | 01 | 09 | 02, 05 | 05 | 24 | 26 | 05 | 06 | 14 | 15 | 15 | 21 |

| WL | 22 | 23 | 24 | 25 | 29 | 30 | 31 | 32 | 33 | 34 | 35 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ADR | 13 | 22 | 13 | 13, 24 | 07 | 21 | 11 | 20 | 18 | 17 | 19 |

---

# PHẦN II: KIẾN TRÚC, CÂY THƯ MỤC & PHỤ THUỘC

## II.1 Cây thư mục và trách nhiệm đơn nhất

```text
latex/
├─ igcsebook.cls              option, kiểm engine, nạp module theo thứ tự (không chứa số đo)
├─ igm-tokens.sty             SSOT: mọi số đo, màu, nhịp, GRD-01, chuỗi cố định
├─ igm-fonts.sty              vai trò chữ TYP-* (chỉ tham chiếu token)
├─ igm-fontprofile-substitute.def   ánh xạ họ font và hệ số bù
├─ igm-fontprofile-licensed.def     ánh xạ file font có giấy phép
├─ igm-draw.sty               primitive: đường chấm, đa giác vát, bóng, gradient
├─ igm-layout.sty             khổ, lề, topskip, print/screen, TrimBox, dấu cắt
├─ igm-furniture.sty          6 pagestyle, head, tab, đường lề, trang trí Index
├─ igm-text.sty               nhịp thân, bullet, keyterm, dòng dẫn, vi chi tiết chữ
├─ igm-math.sty               phân số, chấm tuần hoàn, tập số, căn, hàng đẳng thức
├─ igm-chapter.sty            bộ đếm, mở chương, tiêu đề mục, marks, ghi .toc
├─ igm-exercise.sty           Exercise, câu, lưới ý, (cont)
├─ igm-tables.sty             bảng viền chấm
├─ igm-boxes.sty              Worked example, Student assessment
├─ igm-opener.sty             trang đôi Topic: ảnh, panel, Syllabus, thẻ
├─ igm-figures.sty            hình lề, hình trong câu, bảng cặp màu
├─ igm-toc.sty                dàn Mục lục
├─ igm-index.sty              dàn Index 3 cột
├─ tools/
│  ├─ igm-index.lua           sắp xếp và rút gọn trang
│  ├─ lint_ssot.py            cấm số đo ngoài igm-tokens.sty và profile font
│  ├─ check_log.py            đọc .log, áp ngưỡng lỗi và cảnh báo
│  ├─ extract_geometry.py     xuất baseline, hình, màu từ PDF thành JSON
│  └─ visual_diff.py          căn theo trim, so JSON, xuất ảnh chồng
├─ tests/
│  ├─ test-m1-tokens.tex … test-m7-integration.tex
│  ├─ expected/*.json         giá trị kỳ vọng lấy từ CHECKPOINT
│  └─ assets/                 ảnh giữ chỗ tự tạo
└─ latexmkrc                  lualatex, bước index, thư mục output
```

## II.2 Đồ thị phụ thuộc và thứ tự nạp

```text
tokens ──► fonts ──► draw ──► layout ──► furniture ──► text ──► math ──► chapter
                                                                         │
          ┌──────────────┬──────────────┬──────────────┬─────────────────┤
          ▼              ▼              ▼              ▼                 ▼
       exercise ──►   tables ──►     boxes          opener, figures   toc, index
```

**Quy tắc:** mũi tên chỉ một chiều. Module sau được dùng API của module trước, không có chiều ngược. `furniture` không biết `chapter`: nó chỉ đọc mark và biến công khai (`topic colour`, `chapter number`, `chapter title`) khai báo sẵn trong `tokens`. `toc` chỉ đọc định dạng `.toc` mà `chapter` ghi.

| # | Nạp | Option | Lý do vị trí |
|---|---|---|---|
| 0 | `\NeedsTeXFormat`, `\ProvidesExplClass`, `\DeclareKeys`, `\ProcessKeyOptions` | | Đọc option trước mọi thứ |
| 1 | `iftex` | | Dừng nếu không phải LuaTeX |
| 2 | `\LoadClass{book}` | `10pt, twoside, openany` | `openany` theo HR-03 |
| 3 | `xcolor` | không ép model | Token định nghĩa màu; phải trước `tikz` |
| 4 | `igm-tokens` | | SSOT sẵn sàng cho mọi bước sau |
| 5 | `amsmath` → `mathtools` | | Phải trước `unicode-math` |
| 6 | `fontspec` → `unicode-math` | `no-math` cho fontspec qua `\PassOptionsToPackage` | Tránh fontspec đè font toán |
| 7 | `graphicx` | | |
| 8 | `tikz`; thư viện `calc`, `shadings`, `fadings` | | Trước `tcolorbox` |
| 9 | `tcolorbox` | chỉ `skins, breakable` | Không nạp `most` |
| 10 | `multicol`, `enumitem`, `tasks` | | |
| 11 | `igm-fonts` → `igm-draw` → `igm-layout` (tự nạp `geometry`) → `igm-furniture` → `igm-text` → `igm-math` → `igm-chapter` → `igm-exercise` → `igm-tables` → `igm-boxes` → `igm-opener` → `igm-figures` → `igm-toc` → `igm-index` | | Theo DAG |
| 12 | `hyperref` | `hidelinks`; chỉ khi `links=true` | Nạp cuối; TOC và Index tự viết phải đi qua `\contentsline` |

**Chống xung đột**

| Nguy cơ | Phòng thủ |
|---|---|
| Người dùng nạp lại `titlesec`, `fancyhdr`, `geometry`, `amssymb`, `microtype` | `\AddToHook{package/<tên>/before}` phát lỗi hoặc cảnh báo có hướng dẫn |
| Thứ tự trong `shipout/background` | Gán nhãn hook `igm/photo`, `igm/furniture`; khai báo `\DeclareHookRule`: ảnh → trang trí |
| Dấu cắt | Đặt ở `shipout/foreground` |
| `multicols` trong `tcolorbox breakable` | Cấm trong API (CMP-12 dùng mảnh tay) |
| `\raggedright` đặt lại `\parindent`, `\leftskip` | Khai báo kiểu đoạn riêng trong `igm-text`, không gọi chồng |
| `hyperref` đổi `\contentsline`, `\addcontentsline` | Giữ chữ ký 4 tham số; test cả `links=true` và `false` |
| Màu rò qua ngắt trang | Mọi lệnh màu nằm trong nhóm; test hộp ngắt trang |

**Điểm neo:** `begindocument/before` (kiểm font profile tồn tại), `begindocument/end` (thiết lập nhịp, `\lineskiplimit`), `shipout/background`, `shipout/foreground`, `enddocument/afterlastpage` (nhắc chạy lại nếu "(cont)" đổi).

## II.3 Namespace, Token Contract và Public API

| Loại | Quy ước | Ví dụ |
|---|---|---|
| Hàm nội bộ expl3 | `\__igm_<module>_<việc>:<args>` | `\__igm_draw_dotted:nnnn` |
| Biến nội bộ | `\l__igm_…`, `\g__igm_…`, `\c__igm_…` | `\c__igm_page_trim_w_dim` |
| Truy cập token (liên module) | `\IgmDim{nhóm/tên}`, `\IgmNum{…}` | `\IgmDim{grid/body-offset}` |
| Màu | `igm<VaiTrò>`; chú thích ID cạnh khai báo | `igmInk` (COL-01), `igmTopic` (động) |
| Kiểu chữ | `\IgmFont{vai-trò}` ánh xạ 1-1 với TYP-* | `\IgmFont{syl-code}` |
| Khoá | `igm/<module>/<key>` | `igm/opener/panel-width` |

**Token Contract:** (1) mọi số đo và màu nằm trong `igm-tokens.sty`; hệ số bù font nằm trong file profile; (2) mỗi token ghi ID và trạng thái trong chú thích; (3) đơn vị chỉ `bp` hoặc `mm`, không dùng `pt`; (4) ngoại lệ lint: số `0`, hệ số không đơn vị trong công thức hình học thuần.

**Class options**

| Option | Giá trị (mặc định đứng đầu) | Tác dụng |
|---|---|---|
| `mode` | `screen`, `print` | ADR-08 |
| `fontprofile` | `substitute`, `licensed` | ADR-01 |
| `pagegroup` | `none`, `cmyk` | ADR-09 |
| `links` | `false`, `true` | Nạp `hyperref` |
| `marginrule` | `true`, `false` | ADR-22 |
| `showframe` | `false`, `true` | Vẽ khung, cột, baseline |
| `draft` | chuẩn | Thay ảnh bằng khung, bỏ bóng |

`oneside` và `solutions` **không hỗ trợ**: `oneside` phát lỗi vì lề gương là bắt buộc (GEO-02). Không có chế độ "sao nguyên trạng" (GR-12).

**Public API**

| Nhóm | Lệnh / môi trường |
|---|---|
| Cấu trúc | `\frontmatter`, `\mainmatter`, `\backmatter`; `\topic[color=T1]{title}`; `\chapter{title}`; `\section{title}` |
| Trang Topic | `topicopener` (env, key panel); `\paneltopicchapters`; `syllabus` (env, `open=`); `\sylentry{code}{text}`; `\sylcolumnbreak`; `historycard` (env); `\portrait[key]{file}{caption}` |
| Văn bản | `\keyterm{}`; `summarylead`; `booklist` (env) |
| Toán | `\bookfrac[thin]{}{}`; `\recur{}`; `\natset`, `\intset`, `\ratset`, `\realset`; `eqrow` (env); `\degC{}`; `\tighten[]{}` |
| Bài tập | `exercise` (env); `\question`; `parts` (env, số cột); `workedexample` (env, `plural`); `\example`; `assessment` (env) |
| Bảng, hình | `dottedtable` (env); `factorladder` (env); `\marginfig[]{}`; `questionfigure` (env) |
| Mục lục, Index | `\tableofcontents`; `\tocfront{}{}`; `\tocback{}{}`; `\idx[sort=]{}`; `\idxsee{}{}`; `\printbookindex` |

---

# PHẦN III: LỘ TRÌNH THI CÔNG

## III.0 Luật chung cho mọi milestone

- **Trần kích thước:** mỗi `.sty` ≤ 350 dòng; mỗi lượt sinh mã ≤ ~800 dòng mã mới. Milestone có nhãn **A/B** được làm thành hai lượt. Nếu ước tính vượt trần thì tách lượt, **không rút gọn mã**.
- **Cổng qua milestone:** biên dịch thật bằng LuaLaTeX; `check_log.py` đạt; `lint_ssot.py` đạt; test của các milestone trước chạy lại và đạt.
- **Ngưỡng log mặc định:** 0 lỗi; 0 `Missing character`; 0 `undefined`; 0 `Overfull \hbox` > 0.5bp; cảnh báo chỉ được phép nếu nằm trong danh sách cho phép của test.
- **Dung sai hình học (đo bằng `extract_geometry.py`):** toạ độ neo tuyệt đối và baseline neo ≤ 0.25bp; đường, hộp ≤ 0.3bp; màu vector sai ≤ 0.002 mỗi kênh. Dung sai này là **mục tiêu**, chưa được chứng minh khả thi.
- Số trong checklist dưới đây trích từ CHECKPOINT; khi lệch nhau, **CHECKPOINT thắng**.

| MS | Tên | Lượt | Phụ thuộc |
|---|---|---|---|
| M0 *(đã duyệt chạy, 2A)* | Bổ sung đặc tả từ PDF cả cuốn; phát hành CHECKPOINT v6. Không viết mã | 1 | Duyệt Q2 |
| M1 | Nền móng: class, token, font, primitive, công cụ kiểm | A, B | Phần V |
| M2 | Khổ trang, lề, pagestyle, đồ trang trí | 1 | M1 |
| M3 | Văn bản, toán cơ bản, chương và mục | A, B | M2 |
| M4 | Exercise, bảng, hộp | A, B | M3 |
| M5 | Trang đôi Topic và hình | 1 | M2, M3 |
| M6 | Mục lục và Index | A, B | M3 |
| M7 | Tích hợp, hyperref, xử lý lỗi, đối chiếu toàn diện | 1 | M1–M6 |

---

## M1: NỀN MÓNG

### 1. Deliverables
- **M1-A:** `igcsebook.cls`, `igm-tokens.sty`, `igm-fonts.sty`, hai file `igm-fontprofile-*.def`.
- **M1-B:** `igm-draw.sty`, `tools/lint_ssot.py`, `check_log.py`, `extract_geometry.py`, `visual_diff.py`, `latexmkrc`, `tests/test-m1-tokens.tex`.
- **ID hoàn thành:** COL-01…17, COL-T1…T9, GRD-01; mọi TYP-*; STR-01…12 (thông số); SHP-01…05, SHD-01…06 (thông số và primitive; SHD-04 để chỗ trống); MIC-01, 05, 07.

### 2. Tiên quyết
Đã trả lời Phần V. Nếu chạy M0, dùng CHECKPOINT v6.

### 3. Checklist
- Option theo II.3; từ chối XeTeX, pdfTeX, `oneside`.
- Token màu: nhập đúng rgb 3 chữ số của CHECKPOINT mục 1.3; `igmTopic` là bí danh đổi được trong nhóm.
- GRD-01: 11 mốc bước .1, khai báo bằng shading ngang; không nội suy 2 màu.
- Token số: toàn bộ GEO-*, RHY-*, STR-*, SHP-*, SHD-*, hình học CMP-*; mỗi dòng ghi ID.
- Chữ: mỗi TYP-* có cỡ, leading, màu, tracking. Tracking −20 = `LetterSpace=-2.0` chỉ cho `syl-code`, `syl-body`, `his-body` (GR-11).
- Profile `substitute`: hệ số khởi đầu Officina-role 0.916; Times-role FakeStretch 1.078; Courier-role 1.000; DIN-role Fira với bù Black ≈1.058. Chỉnh theo test hiệu chuẩn, mục tiêu **sai bề rộng ≤ 1%** mỗi vai trò; vai trò không đạt phải được liệt kê.
- Profile `licensed`: thiếu file → lỗi nêu tên file, không tự rơi về substitute.
- Tắt `calt`, kiểm `kern`, `liga` (MIC-01: có fi).
- Primitive đường chấm: vào (điểm đầu, điểm cuối, w, màu); `N=round(S/2w)`, `p=S/N` bằng `\fpeval`; chạy được ngang và dọc.
- Primitive đa giác vát: chọn góc, cx, cy, cạnh hở (`open=top|bottom|none`), tách riêng nét và nền.
- Primitive bóng theo ADR-11; primitive gradient theo GRD-01.
- `extract_geometry.py` quy mọi toạ độ về gốc trim bằng cách đọc dấu cắt hoặc TrimBox.

### 4. Cạm bẫy
| Cạm bẫy | Phòng thủ |
|---|---|
| Nhầm `pt` với `bp` (lệch 0.37%) | Lint cấm `pt` |
| Màu tên có dấu `-` bị `xcolor` hiểu là bù màu | Tên CamelCase |
| `FakeStretch` làm sai vị trí dấu thanh tiếng Việt | Test dấu chồng, xem ảnh phóng to |
| `LetterSpace` phá chữ ghép | Test chuỗi "finance" ở vai trò có tracking |
| `\fpeval` làm tròn sai tại x.5 (104.5) | Test N cho STR-01 = 105 |

### 5. Stress-test: `test-m1-tokens.tex`
1. **Hiệu chuẩn font:** in mọi chuỗi ở CHECKPOINT 1.4, `\typeout` bề rộng. Kỳ vọng: bảng tỷ lệ trong log, mọi vai trò ≤ ±1% hoặc được báo rõ.
2. **Đường chấm:** vẽ đủ STR-01, 02, 03, 05, 12 và cạnh ô 14.44. Kỳ vọng: p = 3.981; 7.911; 1.995; 7.986; 3.992; 2.062; số chấm đúng.
3. **Tiếng Việt và toán:** "Phương trình bậc hai: nghiệm kép, ước lượng, đường tròn ỗ ẵ ự" ở mọi vai trò, cùng công thức. Kỳ vọng: 0 `Missing character`; vai trò nào thiếu glyph phải được báo.
4. **Lỗi có chủ đích:** XeLaTeX, `oneside`, profile `licensed` thiếu file. Kỳ vọng: dừng với thông báo rõ.

### 6. Interface Snapshot
`\IgmDim`, `\IgmNum`, `\IgmFont`, tên màu `igm*`, `igmTopic`; chữ ký primitive đường chấm, đa giác, bóng, gradient; tên class option; định dạng JSON của `extract_geometry.py`.

### 7. Prompt kích hoạt

```text
THI CÔNG M1-A (đổi thành M1-B ở lượt sau).
Đọc: design/design_06_*SCL-v5-checkpoint.md (hoặc checkpoint mới nhất; nguồn giá trị duy nhất)
và design/design_07_*Implementation-blueprint.md mục 0, I.2, II, III.0, III-M1.
Quyết định Phần V của tôi: <dán câu trả lời>.
Chỉ tạo/sửa file của đúng lượt này trong latex/ (xem M1 mục 1). Không sửa design/ và raw/.
Xuất ĐẦY ĐỦ từng file, không dùng "…" hay "tương tự". Số đo và màu chỉ nằm trong
igm-tokens.sty và file fontprofile. Nếu thiếu giá trị: dừng và hỏi, không tự đặt.
Biên dịch thật bằng LuaLaTeX, chạy stress-test của M1 (lượt B chạy đủ), báo nguyên văn
lỗi/cảnh báo, và liệt kê mục chưa đạt. Dừng sau lượt này.
```

---

## M2: KHỔ TRANG, LỀ, PAGESTYLE

### 1. Deliverables
`igm-layout.sty`, `igm-furniture.sty`, `tests/test-m2-layout.tex`, `expected/m2.json`.
**ID:** GEO-01, 02, 06, 08; M0-BLEED, M0-GROUP; CMP-07, 07R, 08, 08R, 19, 30, 31, 32; HR-05, 11, 13, 14, 23; GR-02, 05, 14.

### 2. Tiên quyết
M1 đạt; primitive đường chấm, đa giác, bóng ổn định.

### 3. Checklist
- Trim 189 × 246mm; inner 56; outer 59.75; textwidth 420; `top=74`, `topskip=7.15`, `textheight=571.15`; `\raggedbottom`.
- `mode=print`: giấy 582.756 × 744.331, lệch 23.50; TrimBox, BleedBox; dấu cắt dài 15, cách 8.5, đen 0.25 trên trắng 1.25.
- `pagegroup=cmyk` đặt group trang.
- 6 pagestyle theo ADR-12.
- Head: baseline 44.3, tâm đường 52.3; STR-01 từ L+1 → L+419. Chẵn: số L+1, tên HOA L+21 (TYP-RH-V). Lẻ: TYP-RH-R, phải L+420, `\LastMark{2e-right}`.
- Tab: chẵn x 59.75 → 79.59, lẻ 456.16 → 476.00; đỉnh 657.62; tràn tới 705.82; folio baseline 667.22, tâm 69.67 / 466.08; màu theo phần (xám / Topic).
- CMP-19: x 53.75 / 482.00; tâm 76.0 → 643.0; biến thể mở chương 129.91 → 643.0; trang cuối chương nhận đáy nội dung qua vị trí lưu (cần 2 lượt), tâm cuối = đáy − 2.
- CMP-30–32 theo toạ độ đối xứng của CHECKPOINT; nhãn xoay ±90.
- `\cleardoublepage` dùng cho trang Topic: trang đệm sinh ra mang `igmempty`.
- `showframe`: trim, bleed, khung chữ, cột L+96, L+108, lưới Index.

### 4. Cạm bẫy
| Cạm bẫy | Phòng thủ |
|---|---|
| Parity lấy từ biến đếm trong thân thay vì lúc shipout | Xét `page` trong hook shipout; test 6 trang liên tiếp |
| `\pagenumbering` roman làm sai parity | Test chuyển front → main |
| Mark trang lẻ lấy mark đầu trang | Dùng `\LastMark`, test trang có 4 tiêu đề |
| `geometry` làm tròn `textheight` | In `\the\textheight`, so 571.15bp |
| Nội dung hook đẩy dòng chữ | Hook chỉ dùng overlay kích thước 0 |
| Print mode làm lệch toạ độ trang trí | Mọi toạ độ tính từ gốc trim; so JSON hai mode |

### 5. Stress-test: `test-m2-layout.tex`
1. **8 trang chẵn lẻ liên tiếp** ở `igmmain`. Kỳ vọng: lề đổi đúng; tab và đường lề đối xứng theo token; JSON trong dung sai.
2. **Head lẻ:** một trang 4 `\section`, một trang không có. Kỳ vọng: lấy mục cuối; trang rỗng kế thừa.
3. **So screen và print:** toạ độ theo trim trùng nhau; `pdfinfo -box` cho TrimBox 535.75 × 697.32.
4. **Chuyển 6 pagestyle** và trang đệm: trang đệm không có trang trí.
Log: 0 lỗi, 0 overfull; sau lượt 2 không còn cảnh báo chạy lại.

### 6. Interface Snapshot
Tên 6 pagestyle; hàm đặt mark chương và mục; biến công khai topic colour, chapter number, chapter title; hàm xin đáy trang cuối chương; hàm lấy `L` theo parity.

### 7. Prompt kích hoạt

```text
THI CÔNG M2.
Đọc checkpoint mới nhất trong design/ và blueprint mục III.0, III-M2, ADR-07, 08, 09, 12, 18, 22.
Đầu vào mã: latex/ đã đạt M1. Chỉ tạo igm-layout.sty, igm-furniture.sty,
tests/test-m2-layout.tex, tests/expected/m2.json; chỉ sửa igcsebook.cls ở dòng nạp module.
Thiếu token thì thêm vào igm-tokens.sty và liệt kê token đã thêm; không đổi token cũ.
Giữ nguyên Interface Snapshot M1. Xuất đủ mã, biên dịch, chạy lại test M1, chạy test M2,
so JSON, báo mọi sai lệch vượt dung sai. Dừng sau M2.
```

---

## M3: VĂN BẢN, TOÁN CƠ BẢN, CHƯƠNG & MỤC

### 1. Deliverables
- **M3-A:** `igm-text.sty`, `igm-math.sty`.
- **M3-B:** `igm-chapter.sty`, `tests/test-m3-hierarchy.tex`, `expected/m3.json`.
- **ID:** GEO-07; RHY-05; CMP-15–18, 20, 26, 29; MATH-01–12 và MATH-06b; MIC-02, 03, 09–15; HR-03, 17; GR-01, 04, 13, 15.

### 2. Tiên quyết
M2 đạt. Biết kết quả ADR-02 hoặc chấp nhận cảnh báo ADR-13.

### 3. Checklist
- Thân 10/12, `parindent 0`, `parskip 6`, ragged right khoảng từ cố định, `\hyphenpenalty=10000` (ES), `\lineskiplimit=-\maxdimen`.
- Cột thân L+108 → L+420 **trên cả hai loại trang**; cột lề L → L+96 luôn trái. Cơ chế thụt phải tương thích hộp và danh sách.
- Tiêu đề mục: trước 26, sau 16 (baseline); đầu trang baseline 87.01; không số; `\nobreak`; ghi mark và `.toc`.
- Mở chương: đa giác CMP-16, SHD-03, số baseline 85.88, tiêu đề L+102, mục đầu 140.93; không `openright`.
- Bullet CMP-26: `•` L+108, chữ +12, item 12, trước sau 18. Dẫn nghiêng CMP-29.
- `\bookfrac`: số 8, vạch 0.375, tử +1.81, mẫu −6.53, đệm vạch 0.2 mỗi bên, trục 2.5; leading thêm [0,3] qua `\vadjust pre`.
- Chấm tuần hoàn đơn và kép cao 8.66; tập số rỗng; `eqrow` thụt 18; ngoặc lớn; phân số lồng.
- Display của `amsmath`: skip suy từ RHY-05 (24 trên, 18 dưới theo baseline).
- Dấu trừ toán học; khoảng mảnh U+2009; nháy đơn.
- Chuỗi `.toc`: loại `igmtopic`, `chapter`, `igminvestigation`, `igmfront`, `igmback`; tham số: nhãn, tiêu đề, trang, màu.

### 4. Cạm bẫy
| Cạm bẫy | Phòng thủ |
|---|---|
| `\vskip` quanh tiêu đề cộng dồn `\parskip` | Tính khoảng theo baseline, đo bằng JSON |
| `\vskip` bị bỏ ở đầu trang | Nhánh riêng đặt baseline đầu trang |
| `unicode-math` ghi đè font chữ số trong toán | Kiểm `pdffonts` và ảnh |
| Chuỗi tiêu đề bị viết hoa trong `.toc` | Viết hoa chỉ tại head, dùng `\MakeUppercase` mở rộng được |
| `\bookfrac` trong tiêu đề di chuyển | Khai báo robust; test trong head và TOC |
| `\vadjust` mất khi trong `tabular` hoặc hộp | Phát hiện ngữ cảnh, cung cấp lệnh chỉnh tay |
| Dấu tiếng Việt va vạch phân số hoặc dòng trên | Test dòng có cả hai |

### 5. Stress-test: `test-m3-hierarchy.tex`
1. **Nhịp:** dãy đoạn, 4 tiêu đề, bullet. Kỳ vọng: Δ baseline đúng 12 / 18 / 26 / 16.
2. **Tiêu đề 3 dòng** (mục và chương, có tiếng Việt). Kỳ vọng: không tràn; chương phát cảnh báo ADR-24.
3. **Tiêu đề rơi sát đáy trang:** không mồ côi.
4. **Toán biên:** `\bookfrac` 3 chữ số, hỗn số, lồng, trong tiêu đề, trong dòng cuối trang. Kỳ vọng: không chạm dòng kề.
5. **Chương liên tiếp** chẵn rồi lẻ, số 9, 10, 37. Kỳ vọng: không trang trắng thừa; trang lẻ có cảnh báo nếu chưa có bằng chứng.

### 6. Interface Snapshot
`\chapter`, `\section`, `\topic`, bộ đếm `igmtopic`, `chapter`; kiểu đoạn thân và macro đặt cột; định dạng dòng `.toc`; `\bookfrac`, `\keyterm`.

### 7. Prompt kích hoạt

```text
THI CÔNG M3-A (lượt sau: M3-B).
Đọc checkpoint mới nhất và blueprint III.0, III-M3, ADR-13, 17, 24.
Đầu vào: latex/ đạt M2. Lượt A chỉ tạo igm-text.sty, igm-math.sty và test tạm cho chúng;
lượt B chỉ tạo igm-chapter.sty, tests/test-m3-hierarchy.tex, expected/m3.json.
Chỉ được thêm token vào igm-tokens.sty và thêm dòng nạp trong cls.
Layout chưa có bằng chứng phải phát cảnh báo "unverified layout", không được im lặng.
Xuất đủ mã, biên dịch, chạy lại test M1–M2 và test của lượt này, báo kết quả đo. Dừng.
```

---

## M4: EXERCISE, BẢNG, HỘP

### 1. Deliverables
- **M4-A:** `igm-exercise.sty`, `igm-tables.sty`.
- **M4-B:** `igm-boxes.sty`, `tests/test-m4-components.tex`, `expected/m4.json`.
- **ID:** CMP-21–25; RHY-06–08; STR-06–11; SHD-04; HR-15, 16; GR-16.

### 2. Tiên quyết
M3 đạt (cột, toán, bộ đếm). Đo SHD-04 từ file P4 **trước** khi viết M4-B và ghi vào token.

### 3. Checklist
- Nhãn "Exercise c.k": phải L+96, chung baseline câu đầu; STR-06 L+1 → L+95, +4.0; "(cont)" theo ADR-16.
- Bộ đếm: `igmexercise` reset theo chương; câu reset theo exercise, tiếp tục qua trang; ý reset theo câu, `a`–`l` trở đi.
- Câu: số L+108, nội dung L+120, Times-role 9.5/11, câu 17.
- `parts`: dựa trên `tasks`, theo hàng; bước (W+18)/n; W 300 (gốc L+120) hoặc 286 (gốc L+127); hàng tự cao theo toán.
- `workedexample`: thanh 20 tới L+423; thanh cuối 4 tới L+420; icon Ø18.6 tâm L+108.55; mũi tên 15.16 × 11.18; tiêu đề L+122, baseline = tâm + 5.0; chữ 9/11; không số; ngắt giữa ví dụ con.
- `assessment`: toạ độ CMP-24 viết theo L; viền 3 và thanh 21 dùng GRD-01; vát 12; icon Ø18.84; nội dung L+127 → L+413; ADR-20.
- Bảng: nền COL-15/16; STR-07 hai lớp, chấm từng cạnh; 3 biến thể bề rộng của CMP-25; ô góc trống của thang thừa số.

### 4. Cạm bẫy
| Cạm bẫy | Phòng thủ |
|---|---|
| Nhãn lề tách khỏi câu đầu khi ngắt trang | Gắn nhãn vào cùng dòng đầu |
| `tasks` đổi khoảng dọc ngầm | Đặt mọi key khoảng bằng token, đo JSON |
| `\verb`, toán cao trong `tasks` | Test; ghi giới hạn vào tài liệu API |
| Gradient lệch giữa các mảnh ngắt | Shading tính theo bề ngang, không theo bounding box mảnh |
| Thanh đầu lặp ở mảnh sau | Dùng overlay `unbroken and first` |
| Cạnh chung ô bảng vẽ hai lần làm đậm | Vẽ theo danh sách cạnh duy nhất |
| Hộp lồng hộp breakable | Phát lỗi rõ |

### 5. Stress-test: `test-m4-components.tex`
1. **Lưới n = 1…5**, 12 ý. Kỳ vọng: x cột đúng công thức, thứ tự theo hàng.
2. **Exercise vắt qua chẵn→lẻ và lẻ→chẵn.** Kỳ vọng: "(cont)" chỉ ở trường hợp sang trang chẵn; số câu liên tục; ổn định sau 2 lượt.
3. **Worked example dài 2 trang;** thanh đầu và cuối đúng một lần; không ví dụ con nào bị cắt.
4. **Assessment** trọn trang, tràn sang trang 2, bắt đầu trang lẻ. Kỳ vọng: cạnh hở đúng; gradient liên tục.
5. **Bảng** 11 cột, ô chứa phân số. Kỳ vọng: chấm đúng từng cạnh, không overfull.

### 6. Interface Snapshot
`exercise`, `\question`, `parts`, `workedexample`, `\example`, `assessment`, `dottedtable`, `factorladder`; bộ đếm; kiểu khung hở (M5 dùng lại cho Syllabus).

### 7. Prompt kích hoạt

```text
THI CÔNG M4-A (lượt sau: M4-B).
Đọc checkpoint mới nhất, blueprint III.0, III-M4, ADR-11, 16, 20, 21; bảng đo ở design_04.
Đầu vào: latex/ đạt M3. Lượt A chỉ tạo igm-exercise.sty, igm-tables.sty;
lượt B: đo SHD-04 từ raw/4.*Chapter content.pdf (chỉ đọc), rồi tạo igm-boxes.sty,
tests/test-m4-components.tex, expected/m4.json.
Không trích ảnh hay font từ PDF mẫu. Chỉ thêm token mới. Xuất đủ mã, biên dịch ≥2 lượt,
chạy lại test M1–M3, báo kết quả đo và mục chưa đạt. Dừng.
```

---

## M5: TRANG ĐÔI TOPIC & HÌNH

### 1. Deliverables
`igm-opener.sty`, `igm-figures.sty`, `tests/test-m5-opener.tex`, `expected/m5.json`, ảnh giữ chỗ tự tạo.
**ID:** GEO-05; RHY-02–04; CMP-09–14, 27, 28; COL-17; MATH-04, 05 (áp trong hộp và thẻ); HR-01, 02, 09, 10, 12, 22.

### 2. Tiên quyết
M2 (hook, parity), M3 (topic, toán), M4 (khung hở dùng chung).

### 3. Checklist
- Ép trang chẵn; chiếm đúng 2 trang; sau đó chương đầu ở trang Topic + 2.
- Ảnh: một file trang đôi, opacity 0.5, mỗi nửa đặt theo CMP-11, clip theo M0-BLEED; lớp ảnh dưới tab.
- Panel: đỉnh 76.5, trái L, chữ L+11.76, nhịp RHY-02, STR-02, SHP-02, SHD-01; kích thước ADR-14; dòng chương nối liền, thụt treo 54, nhóm mã không bị tách.
- Syllabus: rộng 420, cột L+4 và L+216, rộng 200; RHY-03; STR-03, 04; mảnh `open=`; chia cột bằng `\sylcolumnbreak`.
- Thẻ: L → L+420, SHD-02, RHY-04, `\parshape`, đáy theo ADR-15; chân dung góc trên phải, caption thẳng mép ảnh, baseline +13.4.
- Hình lề: căn đỉnh theo dòng mốc, được tràn trái L; hình trong câu: 2 cột, chú thích dưới; 8 cặp màu COL-17.
- `draft`: ảnh thành khung, bỏ bóng, hình học không đổi.

### 4. Cạm bẫy
| Cạm bẫy | Phòng thủ |
|---|---|
| Opacity lan sang trang trí khác | Nhóm trong suốt riêng |
| Hai nửa ảnh hở ở gáy | Chồng 2.16 và clip tại trim |
| Chương sau bị đẩy lệch do float | Mọi khối đặt tuyệt đối, không float |
| Nội dung Syllabus tràn mảnh mà không báo | Đo chiều cao, phát cảnh báo kèm số bp |
| `\parshape` bị reset giữa các đoạn | Đặt lại theo từng đoạn với số dòng còn lại |
| Ảnh thiếu làm dừng biên dịch | Khung giữ chỗ + cảnh báo |

### 5. Stress-test: `test-m5-opener.tex`
1. **Hai bố cục** dạng Topic 1 (Syllabus vắt trang) và Topic 3 (trọn trang lẻ). Kỳ vọng: JSON khớp CMP-10, 12, 13.
2. **Tên Topic 3 dòng** và danh sách 12 chương có mã dài. Kỳ vọng: panel giãn theo key, cảnh báo nếu vượt trần.
3. **Opener được gọi ở trang lẻ.** Kỳ vọng: một trang đệm trống; opener ở trang chẵn.
4. **Syllabus và thẻ quá dài.** Kỳ vọng: cảnh báo tràn có tên mảnh, không đè im lặng.

### 6. Interface Snapshot
`topicopener`, `syllabus`, `\sylentry`, `\sylcolumnbreak`, `historycard`, `\portrait`, `\marginfig`, `questionfigure`; nhãn hook `igm/photo`.

### 7. Prompt kích hoạt

```text
THI CÔNG M5.
Đọc checkpoint mới nhất, blueprint III.0, III-M5, ADR-11, 14, 15, 23.
Đầu vào: latex/ đạt M4. Chỉ tạo igm-opener.sty, igm-figures.sty, tests/test-m5-opener.tex,
expected/m5.json, tests/assets/ (ảnh tự tạo). Không trích ảnh từ raw/.
Chỉ thêm token mới và dòng nạp. Xuất đủ mã, biên dịch, chạy lại test M1–M4, báo kết quả
đo và cảnh báo. Dừng.
```

---

## M6: MỤC LỤC & INDEX

### 1. Deliverables
- **M6-A:** `igm-toc.sty` và phần TOC của `tests/test-m6-toc-index.tex`.
- **M6-B:** `igm-index.sty`, `tools/igm-index.lua`, dữ liệu kiểm sắp xếp, phần Index của test, `expected/m6.json`.
- **ID:** GEO-03, 04, 09, 10; RHY-01, 09; CMP-01–06, 33–35; MIC-04, 06, 08, 16–23; HR-04, 06, 07, 08, 18–21; GR-08, 09, 17.

### 2. Tiên quyết
M3 (định dạng `.toc`). M2 (`igmtoc`, `igmindex`).

### 3. Checklist
- TOC: cột GEO-03; nhịp 13 với 21 / 16 / 19; neo dòng đầu 100.73 / 85.63; không chấm dẫn; màu Topic chỉ ở nhãn; số trang mục đầu sách xám đậm, số trang Index đen thường.
- Khối Topic không tách trang (HYPOTHESIS trong CMP-03); tiêu đề dài theo ADR-24.
- Tiêu đề "Contents"/"Index": CMP-01 tại L+0, baseline 57.7; không dựng ký tự ẩn.
- Index: 3 cột, bước 144, khe 12; DIN-role 9/11; chữ cái 13 với 21/14; thụt 0 / 9 / dòng gãy 18; 3 khoảng trắng; neo đỉnh GEO-10 (trang mở 98.15 / 95.2).
- Không cột nào mở bằng dòng gãy; chữ cái không mồ côi; trang cuối cân cột.
- Lua: so theo từng chữ cái, bỏ khoảng trắng, gạch nối, hoa thường; mục con bỏ giới từ và mạo từ đầu; rút gọn khoảng trang theo MIC-16; *see also* cuối nhóm; nhóm "Numbers"; bỏ nhóm rỗng; đầu ra ổn định; xử lý UTF-8.

### 4. Cạm bẫy
| Cạm bẫy | Phòng thủ |
|---|---|
| Rút gọn sai ở 10–19 | Bảng ca đơn vị: 13–14, 115–17, 310–11, 127–8, 105–6, 98–102 |
| Gộp nhầm trang La Mã với Ả Rập | Không tạo khoảng giữa hai hệ |
| Sắp xếp theo byte làm sai dấu tiếng Việt | Khoá sắp xếp tường minh; ghi rõ không hỗ trợ collation tiếng Việt tự động nếu chưa làm |
| `latexmk` không biết bước Lua | Khai báo quy tắc trong `latexmkrc`; mặc định không cần shell-escape |
| Nhịp TOC bị dòng 14bp phá | `\lineskiplimit=-\maxdimen` trong nhóm |
| `hyperref` làm hỏng `\contentsline` | Test cả hai chế độ |

### 5. Stress-test: `test-m6-toc-index.tex`
1. **TOC đầy đủ** 9 Topic, 37 chương, tạo bằng lệnh cấu trúc thật. Kỳ vọng: baseline theo RHY-01; ngắt trang giữa khối Topic.
2. **Tên chương 3 dòng, số trang 4 chữ số.** Không va nhau.
3. **Sắp xếp:** `right-angled triangles` < `right angle–hypotenuse–side` < `right angles`; `acute-angled triangles` < `acute angles`; nhóm "angles" đúng thứ tự ở mẫu.
4. **Index ≥ 6 trang** tổng hợp, mục dài 3 dòng. Kỳ vọng: không cột nào mở bằng dòng gãy; trang cuối cân.
Log: 0 lỗi; Lua thoát mã 0.

### 6. Interface Snapshot
`\tableofcontents`, `\tocfront`, `\tocback`, `\idx`, `\idxsee`, `\printbookindex`; định dạng `.idx` / `.ind`.

### 7. Prompt kích hoạt

```text
THI CÔNG M6-A (lượt sau: M6-B).
Đọc checkpoint mới nhất, blueprint III.0, III-M6, ADR-19, 24.
Đầu vào: latex/ đạt M5. Lượt A chỉ tạo igm-toc.sty và phần TOC của test;
lượt B tạo igm-index.sty, tools/igm-index.lua, dữ liệu kiểm, phần Index, expected/m6.json.
Không đổi định dạng .toc đã chốt ở M3; nếu bắt buộc, dừng và giải thích trước.
Lua phải có kiểm thử đơn vị chạy bằng texlua. Xuất đủ mã, chạy lại test M1–M5. Dừng.
```

---

## M7: TÍCH HỢP & ĐỐI CHIẾU

### 1. Deliverables
`tests/test-m7-integration.tex`, các file tái tạo trang mẫu `tests/replica-*.tex`, báo cáo `tests/QA-report.md`, tài liệu API `latex/README.md`; sửa lỗi trong các module (mỗi thay đổi ghi lý do).
**ID:** GR-03, 06, 07, 10, 11, 12; áp mọi ER-* và CF-*; kiểm lại toàn bộ ma trận.

### 2. Tiên quyết
M1–M6 đạt cổng.

### 3. Checklist
- Lệnh `links=true`: bookmark theo Topic → Chapter → mục; không đổi vị trí chữ.
- Hook cảnh báo gói xung đột (II.2); thông báo lỗi cho tham số sai.
- Tái tạo: TOC 2 trang; mở Topic 2–3 và 248–249; trang 4; 5–12; Index 544–549. Chỉnh tay chỉ nằm trong file replica (ADR-04). Nội dung dùng đúng chuỗi mẫu để đo, **chỉ dùng kiểm thử nội bộ**.
- Chạy `visual_diff.py` từng trang; xuất ảnh chồng 300dpi và bảng sai lệch.
- Rà ma trận Phụ lục A: mỗi ID ghi `đạt`, `đạt một phần`, `không đạt`, hoặc `không kiểm được`.

### 4. Cạm bẫy
| Cạm bẫy | Phòng thủ |
|---|---|
| Sửa cho khớp replica làm hỏng hành vi chung | Cấm hằng số theo trang trong module |
| So pixel bị nhiễu bởi page group | So vector và toạ độ trước, pixel chỉ để xem |
| So với toạ độ gốc ở chỗ đã chuẩn hoá | `expected/` chứa giá trị QĐ; bản đồ ngoại lệ liệt kê CF đã duyệt |
| Sai lệch do font bị tính là lỗi bố cục | Báo cáo tách hai nhóm theo profile |

### 5. Stress-test: `test-m7-integration.tex`
1. **Sách tổng hợp ≥ 60 trang** (front, 3 Topic, 6 chương, Index). Kỳ vọng: 0 lỗi, hội tụ sau số lượt cố định, không còn "rerun".
2. **Ma trận option:** `screen/print` × `links` × `draft`. Kỳ vọng: toạ độ theo trim không đổi.
3. **Biên:** chương rỗng, 2 chương liên tiếp, tiêu đề tiếng Việt dài, Index rỗng.
4. **Replica** đủ các trang trên, nộp báo cáo sai lệch.

### 6. Interface Snapshot
Public API II.3 đóng băng, đánh phiên bản `v1.0`.

### 7. Prompt kích hoạt

```text
THI CÔNG M7.
Đọc checkpoint mới nhất, blueprint III.0, III-M7, Phần IV.
Đầu vào: latex/ đạt M1–M6. Được sửa module chỉ để sửa lỗi có test tái hiện; ghi mỗi thay đổi.
Không thêm tính năng, không đổi Public API. Chỉnh tay chỉ đặt trong tests/replica-*.tex.
Không trích ảnh hay font từ raw/. Chạy toàn bộ test, visual_diff, lập tests/QA-report.md
ghi trạng thái từng ID, nêu thẳng mục không đạt hoặc không kiểm được.
```

---

# PHẦN IV: QA CUỐI & ĐỐI CHIẾU THỊ GIÁC

## IV.1 Checklist 1-1

| Lớp | Trang đối chiếu | Cách kiểm | Điều kiện đạt |
|---|---|---|---|
| Khổ, bleed, dấu cắt | Mọi file mẫu | `pdfinfo -box`, JSON | TrimBox đúng GEO-01; lệch ≤ 0.25 |
| Lề, cột | iii, iv, 4–12 | `showframe`, JSON | GEO-02, 06 |
| Nhịp dòng | 4–12 | Δ baseline | RHY-05–08 ≤ 0.25 (trừ chỗ chỉnh tay đã chuẩn hoá) |
| Màu | Mọi trang | So màu **vector** | ≤ 0.002 mỗi kênh |
| Head, tab, đường lề | 5–12, iv | JSON | CMP-07/07R/08/19 theo giá trị QĐ |
| Phân cấp, mở chương | 4 | JSON + ảnh chồng | GEO-07, CMP-16–18 |
| Mở Topic | 2–3, 248–249 | JSON + ảnh | CMP-10–14; ảnh nền chỉ kiểm khung và opacity |
| Mục lục | iii–iv | Baseline, x cột | RHY-01, GEO-03 |
| Index | 544–549 | Thứ tự mục, thụt, cột | CMP-33–35; thứ tự MIC-18 |
| Bộ đếm | 4–12 | So chuỗi | Exercise 1.1–1.11, số câu, chữ ý |
| Hộp, viền, vát, bóng | 6, 11, 12 | JSON; profile bóng | SHP, STR; nhoè ≤ 1bp |
| Bảng, hình | 6–7, 9–12 | JSON | CMP-25, 28 |
| Toán | 4, 5, 8–11 | Ảnh phóng 600dpi | Vạch, trục, chấm tuần hoàn; căn đánh giá bằng mắt |
| Chữ | Mọi trang | Bề rộng chuỗi, `pdffonts` | substitute: ≤ ±1% chuỗi hiệu chuẩn; font nhúng đủ |
| Điểm ngắt dòng | Trang replica | So từng dòng | licensed: báo tỷ lệ dòng trùng; substitute: chỉ báo cáo, không phải tiêu chí đạt |
| Bản in và màn hình | Bộ tổng hợp | So JSON; preflight | Trùng theo trim; print có TrimBox, BleedBox |

**Sai lệch được chấp nhận trước:** mọi CF đã chuẩn hoá và đối xứng hoá, ký tự ẩn và slug không dựng, ảnh giữ chỗ, hình dáng chữ ở profile substitute.

## IV.2 Definition of Done

1. Tất cả test M1–M7 biên dịch bằng LuaLaTeX: **0 lỗi**, 0 `Missing character`, 0 overfull > 0.5bp; cảnh báo còn lại đều nằm trong danh sách cho phép có giải thích.
2. `lint_ssot.py`: 0 vi phạm.
3. Mỗi ID ở Phụ lục A có trạng thái kiểm; không ID nào bỏ trống. Mục `không kiểm được` nêu lý do.
4. Dung sai hình học III.0 đạt, hoặc từng ngoại lệ được bạn chấp nhận.
5. Mọi layout `[HYPOTHESIS]` phát cảnh báo hoặc được ghi trong README.
6. Không file nào chứa tài sản trích từ PDF mẫu.
7. README mô tả Public API, option, giới hạn.

**Không tuyên bố "100%" hoặc "trên 95%" nếu không kèm số đo của báo cáo QA.** Với profile substitute, 100% hình chữ là không đạt được.

---

# PHẦN V: XÁC NHẬN NHANH (khoảng 30 giây)

> **KẾT QUẢ (2026-11-28): đã duyệt `1A 2A 3A 4A 5A`.** Bước kế tiếp là **M0**, chưa chạy. Các phương án B, C bên dưới chỉ còn giá trị lưu vết.

Trả lời gọn, ví dụ `1A 2A 3A 4A 5A`. Chữ **A** là mặc định đề xuất.

| # | Câu hỏi | A (đề xuất) | B | C |
|---|---|---|---|---|
| **1** | Font (ADR-01) | Thay thế: Fira Sans + Termes + Cursor; chừa sẵn profile licensed | Như A nhưng DIN dùng Bahnschrift (chỉ Windows) | Tôi có font gốc có giấy phép (gửi đường dẫn) |
| **2** | PDF cả cuốn (ADR-02) | Cho phép đọc **chỉ để đo**, chạy M0 trước M1 | Không đọc; layout thiếu bằng chứng sẽ có cảnh báo | |
| **3** | Engine (ADR-03) | Chỉ LuaLaTeX | Thêm XeLaTeX (tăng khối lượng, một số tính năng có thể kém hơn) | |
| **4** | Mục tiêu (ADR-04) | Class soạn sách tự động; trang mẫu chỉ tái tạo trong test | Ưu tiên trùng từng trang mẫu, chấp nhận lệnh chỉnh tay trong class | |
| **5** | Phần chưa có mẫu (ADR-05) | Không tự thiết kế | Thiết kế ngoại suy, đánh dấu rõ là suy đoán | |

Sau khi bạn trả lời: nếu chọn **2A**, lệnh đầu tiên là M0; nếu **2B**, dùng prompt M1-A.

**Prompt M0 (khi chọn 2A):**

```text
CHẠY M0 (không viết mã). Đọc file PDF cả cuốn trong raw/ chỉ để đo.
Trước tiên báo: số trang, có mã hoá không, còn dấu cắt / vector / font không.
Nếu đo được: đóng các WL khả thi, ưu tiên WL-22, 24, 25, 32, 10, 11, 15, 14, 23;
ghi file design/design_08_<ngày>_Delta-fullbook.md và CHECKPOINT v6.
Không trích ảnh, font hay chép nội dung dài. Đề xuất cập nhật ADR bị ảnh hưởng.
```

---

# PHỤ LỤC A: MA TRẬN TRUY VẾT ĐẦY ĐỦ

**300 ID.** Cột mô tả được rút ngắn tự động; **thông số đầy đủ nằm ở dòng cùng ID trong CHECKPOINT**. "M1 (dùng Mx)": token định nghĩa ở M1, hoàn thiện hiển thị ở Mx.

### A. Geometry

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| GEO-01 | Trim 189 × 246mm (535.75 × 697.32); bleed 3mm (8.50). Dấu cắt dài 15,… | [EXACT] | igm-layout | geometry + thuộc tính TrimBox | M2 |
| GEO-02 | `twoside`; inner 56.00, outer 59.75, textwidth 420 (148.17mm) | [EXACT] | igm-layout | geometry twoside | M2 |
| GEO-03 | Cột TOC: X0 = 0; X-TL mép phải 90; X-TT 102; X-C 108; X-CT 168; X-PN… | [EXACT] [ESTIMATED] | igm-toc | hộp rộng cố định, neo baseline | M6 |
| GEO-04 | TOC: tiêu đề 57.73; dòng đầu 100.73 (mở) / 85.63 (tiếp); head 44.37;… | [EXACT] | igm-toc | hộp rộng cố định, neo baseline | M6 |
| GEO-05 | Trang đôi mở Topic: panel trên trang chẵn, đỉnh 76.5; Syllabus ở đáy… | [EXACT] [ESTIMATED] | igm-opener | TikZ overlay | M5 |
| GEO-06 | Thân chương, cả hai loại trang: cột lề L → L+96 (luôn bên trái); khe… | [EXACT] | igm-layout | geometry, topskip, macro cột | M2 |
| GEO-07 | Mở chương: số và tiêu đề baseline 85.88; mục đầu 140.93; đường lề tâm… | [EXACT] | igm-chapter | neo baseline tuyệt đối | M3 |
| GEO-08 | Thân chương: khung 74.0 → 645.0 (ES). Baseline đầu: 81.15 (10bp),… | [EXACT] [ESTIMATED] | igm-layout | geometry, topskip, macro cột | M2 |
| GEO-09 | Index: 3 cột tại L+0, L+144, L+288; rộng 132, khe 12 | [EXACT] [ESTIMATED] | igm-index | multicol, hiệu chỉnh đỉnh cột | M6 |
| GEO-10 | Index: trang tiếp baseline đầu 43.3 (9bp) hoặc 46.25 (13bp), tối đa… | [QĐ] [EXACT] | igm-index | multicol, hiệu chỉnh đỉnh cột | M6 |

### A. Sản xuất in

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| M0-BLEED | Ảnh nền trang đôi: clip trim + 3mm trên, dưới, ngoài; gáy không bleed | [EXACT] | igm-layout | pdfvariable pageattr, clip | M2 |
| M0-GROUP | Page group DeviceCMYK có ở các trang P2, P3, P5 và folio 6, 11, 12… | [EXACT] | igm-layout | pdfvariable pageattr, clip | M2 |

### A. Nhịp dọc

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| RHY-01 | TOC, cơ sở 13: mục đầu sách→TOPIC 21; TOPIC→con 16; con→con 13;… | [EXACT] | igm-toc | khoảng theo baseline | M6 |
| RHY-02 | Panel (y): TOPIC 132.35; kẻ 145.35; tên 196.35; kẻ 223.35; "Contents"… | [EXACT] | igm-opener | khoảng theo baseline | M5 |
| RHY-03 | Syllabus: đỉnh path→"Syllabus" 11.0; →kẻ 14.49; kẻ→mã đầu 11.5;… | [EXACT] | igm-opener | khoảng theo baseline | M5 |
| RHY-04 | Thẻ lịch sử: đỉnh→tiêu đề 12.87; →thân 13; leading 10; đoạn 16; đệm… | [EXACT] | igm-opener | khoảng theo baseline | M5 |
| RHY-05 | Thân: 12; đoạn 18; trước tiêu đề mục 26; sau 16; trước và sau bullet… | [EXACT] | igm-text | baselineskip, parskip, vadjust | M3 |
| RHY-06 | Exercise: trước 23.0 (có 22.67, 25.83, 28.34 sau dòng phân số);… | [EXACT] | igm-exercise | tasks/enumitem key | M4 |
| RHY-07 | Worked example: trước thanh 18 (sau hình ≈16.8); tâm thanh→dòng đầu… | [EXACT] | igm-boxes | tcolorbox key | M4 |
| RHY-08 | Assessment: tiêu đề→câu 1 22.0; leading 11; câu ≈17; hàng ý 11–18 | [EXACT] | igm-boxes | tcolorbox key | M4 |
| RHY-09 | Index: 11.0; trước chữ cái đầu nhóm 21; sau 14 | [EXACT] | igm-index | khoảng theo baseline | M6 |

### A. Màu

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| COL-01 | ink — `#000000` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M2–M7) |
| COL-02 | paper — `#FFFFFF` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M2–M7) |
| COL-03 | neutralGrey — `#6F7070` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M2·M6) |
| COL-04 | sylAccent — `#EE6300` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M5) |
| COL-05 | sylPaper — `#FFFDE1` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M5) |
| COL-06 | histInk — `#004E9E` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M5) |
| COL-07 | marginDot — `#008BD1` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M2) |
| COL-08 | mathObjInk — `#12120D` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M3) |
| COL-09 | exPurple — `#4F4193` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-10 | weBlue — `#6C99CE` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-11 | weIcon — `#B4007E` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-12 | saRed — `#E7000E` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-13 | saGold — `#FCC45A` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-14 | tblDot — `#00A1E5` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-15 | tblCream — `#FFFEEB` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-16 | tblHead — `#DCF1FC` | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M4) |
| COL-17 | cặp màu hình — 8 cặp viền/nền | [EXACT] | igm-tokens | definecolor rgb | M1 (dùng M5) |
| COL-T1 | 1 Number | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T2 | 2 Algebra and graphs | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T3 | 3 Coordinate geometry | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T4 | 4 Geometry | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T5 | 5 Mensuration | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T6 | 6 Trigonometry | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T7 | 7 Vectors and transformations | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T8 | 8 Probability | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |
| COL-T9 | 9 Statistics | [EXACT] | igm-tokens | definecolor; bí danh igmTopic | M1 (dùng M2·M3·M5·M6) |

### A. Gradient

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| GRD-01 | Gradient assessment, 11 mốc | [EXACT] | igm-tokens + igm-draw | pgfdeclarehorizontalshading | M1 (dùng M4) |

### A. Kiểu chữ

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| TYP-BODY | Times Ten Roman 10/12; `parindent` 0; `parskip` 6; ragged right;… | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M3) |
| TYP-BULLET | DIN Black 11 `•` — Dấu đầu dòng | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M3) |
| TYP-CAP | DIN Regular Italic 9/11 — Caption chân dung | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-CH | DIN Light 27 — "Contents", "Index", tiêu đề chương | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M3·M6) |
| TYP-CH-NUM | DIN Bold 60 — Số chương | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M3) |
| TYP-EX-BODY | Times Ten 9.5/11 — Bài tập, assessment | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |
| TYP-EX-LABEL | DIN Regular Italic 12 — "Exercise c.k" | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |
| TYP-EX-NUM | DIN Bold 9.5 — Số câu, chữ ý | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |
| TYP-FIG | DIN Regular 9/11; nhãn hình lề Frutiger Light 8 — Hình | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-FOLIO | DIN Medium 8 — Folio | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M2) |
| TYP-HIS-BODY | Courier Std 8.5/10 (Oblique cho tên sách), trk −20 — Thân thẻ | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-HIS-HEAD | Courier Std Bold 16 — Tiêu đề thẻ | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-HIS-SC | CourierStd-SC700 5.95 — Small caps giả | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-IDX-ENTRY | DIN Regular 9/11; khoảng trắng 2.241 — Mục Index | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-IDX-LETTER | DIN Regular 13 — Chữ cái đầu nhóm | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-IDX-SIDE | DIN Regular Italic 10, xoay — "Index" bên mép | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M2) |
| TYP-IDX-XREF | DIN Regular Italic 9 — *see also* | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-KEY | Times Ten Bold 10 — Thuật ngữ | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M3) |
| TYP-MATH | Biến: Times Ten Italic. Toán tử: Symbol. Phân số: Times Ten 8. Tập… | [EXACT] | igm-fonts + igm-math | unicode-math | M1·M3 |
| TYP-OP-CHLABEL | DIN Bold 11/16 — Nhãn chương trên panel | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-OP-CHTITLE | DIN Medium 11/16 — Tên chương và mã trên panel | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-OP-HEAD | DIN Bold 18 — "Contents" trên panel | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-OP-TITLE | DIN Bold 36 — `TOPIC n`, tên Topic trên panel | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-RH-R | DIN Regular Italic 10 — Head thân, trang lẻ | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M2) |
| TYP-RH-V | DIN Black 10, hoa — Head thân, trang chẵn | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M2) |
| TYP-RUNHEAD | DIN Black 10, hoa — Head "CONTENTS" | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M2·M6) |
| TYP-SA-TITLE | DIN Bold 14 — Tiêu đề assessment | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |
| TYP-SEC | DIN Regular 16 — Tiêu đề mục | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M3) |
| TYP-SUMMARY | Times Ten Italic 10 — "In summary:" | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M3) |
| TYP-SYL-BODY | Times Ten 8.5/10, trk −20; co cục bộ −35, −55, −75 — Syllabus | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-SYL-CODE | DIN Bold 8.5, trk −20 — Mã `E1.x` | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-SYL-HEAD | DIN Bold 9 — "Syllabus" | [EXACT] [ESTIMATED] | igm-fonts | fontspec; \IgmFont | M1 (dùng M5) |
| TYP-TBL | Dữ liệu Times Ten 9; đầu cột DIN Bold 9; biến Times Ten Bold Italic… | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |
| TYP-TOC-CLABEL | DIN Bold 11 — `Chapter n`, `Topic n` | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-TOC-CTITLE | Officina Sans Book 11 — Tên chương và số trang | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-TOC-FRONT | Officina Sans Bold 11 — Mục đầu sách và số; chữ "Index" | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-TOC-TITLE | Bí danh của TYP-CH (ER-06) | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-TOC-TLABEL | DIN Bold 14 — `TOPIC n` | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-TOC-TTITLE | DIN Regular 14 — Tên Topic và số trang | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M6) |
| TYP-WE-BODY | Times Ten 9/11 — Thân Worked example | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |
| TYP-WE-LETTER | DIN Bold 9 — a, b, c | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |
| TYP-WE-TITLE | DIN Medium 14 — Tiêu đề Worked example | [EXACT] | igm-fonts | fontspec; \IgmFont | M1 (dùng M4) |

### A. Nét

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| STR-01 | Đường chấm running head (TOC, thân) | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M2·M6) |
| STR-02 | Hai đường panel Topic | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M5) |
| STR-03 | Dưới "Syllabus" | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M5) |
| STR-04 | Viền Syllabus (liền) | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M5) |
| STR-05 | Đường chấm lề chương | [QĐ] | igm-draw | TikZ, fpeval | M1 (dùng M2·M3) |
| STR-06 | Gạch nhãn Exercise | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M4) |
| STR-07 | Viền bảng: trắng liền 1 + chấm 1 | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M4) |
| STR-08 | Thanh đầu Worked example (liền) | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M4) |
| STR-09 | Thanh cuối Worked example (liền) | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M4) |
| STR-10 | Viền assessment | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M4) |
| STR-11 | Thanh tiêu đề assessment | [EXACT] | igm-draw | TikZ, fpeval | M1 (dùng M4) |
| STR-12 | Đường chấm bên Index | [QĐ] | igm-draw | TikZ, fpeval | M1 (dùng M2) |

### A. Hình

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| SHP-01 | Tab folio | [EXACT] | igm-draw | đa giác TikZ | M1 (dùng M2) |
| SHP-02 | Vát 8mm | [EXACT] | igm-draw | đa giác TikZ | M1 (dùng M3·M5) |
| SHP-03 | Vát 12 | [EXACT] | igm-draw | đa giác TikZ | M1 (dùng M4·M5) |
| SHP-04 | Hình tròn icon | [EXACT] | igm-draw | đa giác TikZ | M1 (dùng M4) |
| SHP-05 | Vát nhỏ | [EXACT] | igm-draw | đa giác TikZ | M1 (dùng M2) |

### A. Bóng

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| SHD-01 | Panel Topic: 40%, lệch +5.7, +5.65 | [EXACT] [ESTIMATED] | igm-draw | fading + multiply (ADR-11) | M1 (dùng M5) |
| SHD-02 | Thẻ lịch sử: 46%, lệch +1.9, +2.2 | [EXACT] [ESTIMATED] | igm-draw | fading + multiply (ADR-11) | M1 (dùng M5) |
| SHD-03 | Khối số chương: 40%, lệch +4.0, +4.0 | [EXACT] [ESTIMATED] | igm-draw | fading + multiply (ADR-11) | M1 (dùng M3) |
| SHD-04 | Icon: 30% (+75% ở "?"), lệch chưa đo | [EXACT] | igm-draw | fading + multiply (ADR-11) | M1 (dùng M4 (đo + dùng)) |
| SHD-05 | Khối bên Index, trang chẵn: 40%, lệch +1.4, +1.4 | [QĐ] [EXACT] | igm-draw | fading + multiply (ADR-11) | M1 (dùng M2) |
| SHD-06 | Khối bên Index, trang lẻ: 40%, lệch −1.4, +1.4 | [QĐ] [EXACT] | igm-draw | fading + multiply (ADR-11) | M1 (dùng M2) |

### A. Thành phần

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| CMP-01 | Tiêu đề lớn đầu phần phụ | [EXACT] | igm-toc | dòng mục lục tự viết | M6 |
| CMP-02 | TOC: mục đầu sách | [EXACT] | igm-toc | dòng mục lục tự viết | M6 |
| CMP-03 | TOC: mục Topic | [EXACT] | igm-toc | dòng mục lục tự viết | M6 |
| CMP-04 | TOC: mục chương | [EXACT] | igm-toc | dòng mục lục tự viết | M6 |
| CMP-05 | TOC: investigation | [EXACT] | igm-toc | dòng mục lục tự viết | M6 |
| CMP-06 | TOC: Index | [EXACT] | igm-toc | dòng mục lục tự viết | M6 |
| CMP-07 | Head trang chẵn | [QĐ] [EXACT] | igm-furniture | hook shipout, LastMark | M2 |
| CMP-07R | Head trang lẻ | [QĐ] [EXACT] | igm-furniture | hook shipout, LastMark | M2 |
| CMP-08 | Tab folio chẵn | [EXACT] | igm-furniture | hook shipout, LastMark | M2 |
| CMP-08R | Tab folio lẻ | [EXACT] | igm-furniture | hook shipout, LastMark | M2 |
| CMP-09 | Trang đôi mở Topic | [EXACT] | igm-opener | TikZ overlay, parshape, graphicx | M5 |
| CMP-10 | Panel Topic | [EXACT] | igm-opener | TikZ overlay, parshape, graphicx | M5 |
| CMP-11 | Ảnh nền trang đôi | [EXACT] | igm-opener | TikZ overlay, parshape, graphicx | M5 |
| CMP-12 | Syllabus | [EXACT] | igm-opener | TikZ overlay, parshape, graphicx | M5 |
| CMP-13 | Thẻ lịch sử | [EXACT] | igm-opener | TikZ overlay, parshape, graphicx | M5 |
| CMP-14 | Chân dung và caption | [EXACT] | igm-opener | TikZ overlay, parshape, graphicx | M5 |
| CMP-15 | Trang mở chương | [EXACT] | igm-chapter | lệnh cấu trúc tự viết | M3 |
| CMP-16 | Khối số chương | [EXACT] | igm-chapter | lệnh cấu trúc tự viết | M3 |
| CMP-17 | Tiêu đề chương | [EXACT] | igm-chapter | lệnh cấu trúc tự viết | M3 |
| CMP-18 | Tiêu đề mục | [EXACT] | igm-chapter | lệnh cấu trúc tự viết | M3 |
| CMP-19 | Đường chấm lề chương | [QĐ] | igm-furniture | hook shipout, LastMark | M2 |
| CMP-20 | Thuật ngữ in đậm | [EXACT] | igm-text | lệnh ngữ nghĩa | M3 |
| CMP-21 | Nhãn Exercise | [EXACT] | igm-exercise | tasks, llap | M4 |
| CMP-22 | Câu và lưới ý | [EXACT] | igm-exercise | tasks, llap | M4 |
| CMP-23 | Worked example(s) | [EXACT] | igm-boxes | tcolorbox breakable + TikZ | M4 |
| CMP-24 | Student assessment `n` | [EXACT] | igm-boxes | tcolorbox breakable + TikZ | M4 |
| CMP-25 | Bảng viền chấm | [EXACT] | igm-tables | TikZ theo cạnh ô | M4 |
| CMP-26 | Bullet | [EXACT] | igm-text | enumitem | M3 |
| CMP-27 | Hình lề | [EXACT] | igm-figures | graphicx, hộp tuyệt đối | M5 |
| CMP-28 | Hình trong thân, trong câu | [EXACT] | igm-figures | graphicx, hộp tuyệt đối | M5 |
| CMP-29 | Dòng dẫn nghiêng | [EXACT] | igm-text | lệnh ngữ nghĩa | M3 |
| CMP-30 | Khối bên Index | [QĐ] | igm-furniture | hook shipout, LastMark | M2 |
| CMP-31 | Nhãn xoay "Index" | [QĐ] [EXACT] | igm-furniture | hook shipout, LastMark | M2 |
| CMP-32 | Đường chấm bên Index | [QĐ] | igm-furniture | hook shipout, LastMark | M2 |
| CMP-33 | Mục Index | [EXACT] | igm-index | kiểu đoạn treo | M6 |
| CMP-34 | Chữ cái đầu nhóm | [EXACT] [HYPOTHESIS] | igm-index | kiểu đoạn treo | M6 |
| CMP-35 | *see also* | [EXACT] | igm-index | kiểu đoạn treo | M6 |

### A. Toán

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| MATH-01 | Quanh toán tử và quan hệ: khoảng trắng chữ (≈2.13 trong Syllabus… | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-02 | Nhóm định nghĩa tập hợp căn theo `=` (x ≈ L+25.4 trong Syllabus); vế… | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-03 | `{x: x is …}`; thân bài `{0, 1, 2, …}` có khoảng sau phẩy; toạ độ… | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-04 | Chỉ số trên 5.7 trong chữ 8.5 (0.67×); nâng ≈2.7–2.8 | [EXACT] | igm-math (dùng ở igm-opener) | unicode-math | M3·M5 |
| MATH-05 | Trong thẻ lịch sử: biến Times Italic, toán tử Symbol, `sin`, `cos` và… | [EXACT] | igm-math (dùng ở igm-opener) | unicode-math | M3·M5 |
| MATH-06 | Phân số nhỏ: chữ số 8; vạch 0.375; vạch rộng hơn chuỗi ≈0.4; tử… | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-06b | Có thêm vạch 0.22 (và một vạch 0.19); điều kiện dùng chưa rõ | [EXACT] [HYPOTHESIS] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-07 | Hàng đẳng thức: thụt 18 so với cột thân; không căn giữa, không số;… | [EXACT] [ESTIMATED] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-08 | ℕ ℤ ℚ (và ℝ) kiểu nét rỗng, Mathematical Pi Six; rộng ℕ 7.78, ℤ 6.67,… | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-09 | Chấm tuần hoàn: "." cỡ 10, cao 8.66; có dạng hai chấm | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-10 | Dấu căn là path đặc COL-08 (đơn ≈11.4–12.2 × 8.1–8.3); có căn bậc n,… | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-11 | Phân số lồng 3 tầng | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |
| MATH-12 | Ngoặc lớn quanh căn hoặc phân số, cỡ 11.45–11.75, mũ ngoài ngoặc | [EXACT] | igm-math | unicode-math, hộp tự dựng | M3 |

### A. Vi chi tiết

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| MIC-01 | Có chữ ghép fi (đã thấy ở Officina) | [EXACT] | igm-fonts | OpenType features | M1 |
| MIC-02 | Tên mục viết kiểu câu | [EXACT] | README (quy tắc biên tập) | không cưỡng chế bằng mã | M3 |
| MIC-03 | Không dấu phẩy Oxford (mẫu TOC) | [EXACT] | README (quy tắc biên tập) | không cưỡng chế bằng mã | M3 |
| MIC-04 | TOC: không dấu câu sau nhãn, tên, số trang | [EXACT] | igm-toc | định dạng dòng; MIC-08 theo dữ liệu | M6 |
| MIC-05 | Số thẳng hàng, bề rộng đều: 5.50 (Officina 11), 7.31 (DIN 14) | [EXACT] | igm-fonts | Numbers=Tabular | M1 |
| MIC-06 | `TOPIC`, `CONTENTS` viết hoa, không giãn chủ đích | [EXACT] [ESTIMATED] | igm-toc | định dạng dòng; MIC-08 theo dữ liệu | M6 |
| MIC-07 | Khoảng trắng Officina Book 11 = 3.256 | [EXACT] | igm-fonts | khoảng từ theo vai trò | M1 |
| MIC-08 | Chính tả Anh-Anh. P1 ghi H; các phần sau có "Recognise", "centre",… | [EXACT] | igm-toc | định dạng dòng; MIC-08 theo dữ liệu | M6 |
| MIC-09 | Nháy đơn ‘ ’; dấu câu nằm ngoài nháy | [EXACT] | igm-text | lệnh trợ giúp ký tự | M3 |
| MIC-10 | `…` là một glyph | [EXACT] | igm-text | lệnh trợ giúp ký tự | M3 |
| MIC-11 | Số + khoảng mảnh U+2009 (≈1.2) + `°C` | [EXACT] [ESTIMATED] | igm-text | lệnh trợ giúp ký tự | M3 |
| MIC-12 | Dấu trừ toán học; tiền âm `−$200` | [EXACT] | igm-text | lệnh trợ giúp ký tự | M3 |
| MIC-13 | Dấu thập phân là chấm; `p.m.`, `e.g.` | [EXACT] | igm-text | lệnh trợ giúp ký tự | M3 |
| MIC-14 | U+2009 cho nhóm số, giờ, đơn vị | [EXACT] | igm-text | lệnh trợ giúp ký tự | M3 |
| MIC-15 | Chỉ số trên không đổi leading | [EXACT] | igm-text | lệnh trợ giúp ký tự | M3 |
| MIC-16 | Khoảng trang rút gọn: `127–8`; hàng 10–19 giữ 2 chữ số: `13–14`,… | [EXACT] | tools/igm-index.lua | sắp xếp, rút gọn | M6 |
| MIC-17 | Index: 3 khoảng trắng giữa thuật ngữ và số trang | [EXACT] | tools/igm-index.lua | sắp xếp, rút gọn | M6 |
| MIC-18 | Xếp theo từng chữ cái, bỏ khoảng trắng, gạch nối, hoa thường | [EXACT] | tools/igm-index.lua | sắp xếp, rút gọn | M6 |
| MIC-19 | Mục con xếp bỏ qua giới từ, mạo từ đầu | [EXACT] [HYPOTHESIS] | tools/igm-index.lua | sắp xếp, rút gọn | M6 |
| MIC-20 | Biến nghiêng trong Index | [EXACT] | igm-index | dữ liệu mục + lệnh | M6 |
| MIC-21 | Ký hiệu trong ngoặc: (∅) (∩) (∪) (π) | [EXACT] | igm-index | dữ liệu mục + lệnh | M6 |
| MIC-22 | En dash cho cặp quan hệ; gạch nối cho từ ghép | [EXACT] | igm-index | dữ liệu mục + lệnh | M6 |
| MIC-23 | Tên người `Họ, Tên` | [EXACT] | igm-index | dữ liệu mục + lệnh | M6 |

### A. Quy tắc ẩn

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| HR-01 | Topic bắt đầu ở trang chẵn | [EXACT] | igm-opener | luật bố cục và test | M5 |
| HR-02 | Mở Topic chiếm trang đôi; chương đầu = trang Topic + 2 | [EXACT] | igm-opener | luật bố cục và test | M5 |
| HR-03 | Chương không `openright` | [EXACT] | igm-chapter | openany; không chỉnh tay trong class | M3 |
| HR-04 | Từ investigation đến Topic kế: 2–4 trang | [EXACT] | (quan sát dữ liệu) | không sinh mã | M6 |
| HR-05 | Mở TOC bỏ cả folio | [EXACT] | igm-furniture | pagestyle | M2 |
| HR-06 | Số trang mục đầu sách xám đậm; số trang Index đen thường | [EXACT] | igm-toc | kiểu dòng; không dựng ký tự ẩn | M6 |
| HR-07 | Trước dòng Index trong TOC: 19 | [EXACT] | igm-toc | kiểu dòng; không dựng ký tự ẩn | M6 |
| HR-08 | Ký tự ẩn trong file mẫu: không tái tạo. Glyph 60bp ở TOC là ô số… | [EXACT] [ESTIMATED] [HYPOTHESIS] | igm-toc | kiểu dòng; không dựng ký tự ẩn | M6 |
| HR-09 | Trang đôi Topic: chẵn mang định danh, lẻ mang nội dung đọc | [EXACT] | igm-opener | luật bố cục và test | M5 |
| HR-10 | Syllabus dài bắt đầu ở đáy trang chẵn; ngắn nằm trọn ở trang lẻ | [EXACT] [HYPOTHESIS] | igm-opener | luật bố cục và test | M5 |
| HR-11 | Khối nội dung theo khung chữ; chỉ ảnh nền và khối trang trí được bleed | [EXACT] | igm-furniture | pagestyle | M2 |
| HR-12 | Đỉnh panel và đỉnh Syllabus trang lẻ = 76.5 | [EXACT] | igm-opener | luật bố cục và test | M5 |
| HR-13 | Mở Topic, mở chương: có folio, không head | [EXACT] | igm-furniture | pagestyle | M2 |
| HR-14 | Cột lề luôn trái; đường lề và tab lật theo mép ngoài | [EXACT] | igm-furniture | pagestyle | M2 |
| HR-15 | Hộp bài tập dùng màu chức năng cố định | [EXACT] | igm-boxes | màu cố định; khối cuối chương | M4 |
| HR-16 | Chương kết bằng Student assessment | [EXACT] | igm-boxes | màu cố định; khối cuối chương | M4 |
| HR-17 | Dàn trang có chỉnh tay theo trang | [ESTIMATED] | igm-chapter | openany; không chỉnh tay trong class | M3 |
| HR-18 | Cột Index không mở bằng dòng gãy | [EXACT] [ESTIMATED] | igm-index | penalty, raggedcolumns | M6 |
| HR-19 | Cột Index được mở bằng mục con, không lặp mục chính | [EXACT] | igm-index | penalty, raggedcolumns | M6 |
| HR-20 | Trang cuối Index: cột cân gần đúng | [EXACT] [ESTIMATED] | igm-index | penalty, raggedcolumns | M6 |
| HR-21 | Đáy cột Index trang đầy không bắt buộc thẳng | [EXACT] | igm-index | penalty, raggedcolumns | M6 |
| HR-22 | Mỗi Topic có nội dung lịch sử ở trang Topic + 1 (3, 101, 249, 281,… | [EXACT] [ESTIMATED] | igm-opener | luật bố cục và test | M5 |
| HR-23 | Index không có running head | [EXACT] | igm-furniture | pagestyle | M2 |

### A. Global Rules

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| GR-01 | Tiếng Anh; tiêu đề và tên mục viết sentence case | [EXACT] | README | quy tắc biên tập | M3 |
| GR-02 | Đặc tả và LaTeX dùng `bp`; khổ giấy ghi mm | [QĐ] | igm-layout + igm-furniture | lint bp; pagenumbering; pagestyle | M2 |
| GR-03 | Chỉ LuaLaTeX, `fontspec` (ADR-03) | [QĐ] | igcsebook.cls | iftex (ADR-03) | M1·M7 |
| GR-04 | Phân cấp Topic (1–9) → Chapter (1–37 liên tục) → mục không số | [EXACT] | igm-chapter | bộ đếm | M3 |
| GR-05 | Đầu sách La Mã thường; từ thân đến backmatter số Ả Rập | [EXACT] | igm-layout + igm-furniture | lint bp; pagenumbering; pagestyle | M2 |
| GR-06 | Màu Topic: nhãn TOC; panel, khối số chương, tab, head thân, đường… | [EXACT] | toàn hệ thống | token + QA | M7 |
| GR-07 | DIN: định danh, tiêu đề, nhãn, head, folio, chữ hộp, chữ Index.… | [EXACT] | toàn hệ thống | token + QA | M7 |
| GR-08 | TOC và Index không chấm dẫn, không hộp. Trang mở Topic dùng ảnh,… | [EXACT] | igm-toc + igm-index | không leader | M6 |
| GR-09 | Không tái tạo ký tự ẩn và dòng slug | [QĐ đề xuất] | (không dựng) | loại khỏi mã | M6 |
| GR-10 | Mọi đường chấm theo `N = round(S/2w)`, `p = S/N` | [EXACT] | toàn hệ thống | token + QA | M7 |
| GR-11 | Tracking −20 chỉ cho chữ 8.5bp trong Syllabus (kể cả mã DIN) và thẻ… | [EXACT] | toàn hệ thống | token + QA | M7 |
| GR-12 | Lỗi bản gốc và chỉnh tay: chuẩn hoá. Sao nguyên trạng không phải mặc… | [QĐ] | toàn hệ thống | token + QA | M7 |
| GR-13 | Thân bài ragged right, khoảng từ cố định, không gạch nối | [EXACT] [ESTIMATED] | igm-text | kiểu đoạn ragged | M3 |
| GR-14 | Pagestyle: `empty` (mở TOC); `opener` = CMP-08 (mở Topic, mở chương;… | [EXACT] | igm-layout + igm-furniture | lint bp; pagenumbering; pagestyle | M2 |
| GR-15 | Số: Chapter liên tục; Exercise `chương.k`; câu theo Exercise; ý theo… | [EXACT] | igm-chapter | bộ đếm | M3 |
| GR-16 | Khối ngắt trong cùng trang đôi không lặp tiêu đề | [HYPOTHESIS] | igm-boxes + igm-exercise | khung hở | M4 |
| GR-17 | Chữ chạy cỡ nhỏ ở TOC, Index: ragged right, không chấm dẫn | [EXACT] | igm-toc + igm-index | không leader | M6 |

### A. Mâu thuẫn

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| CF-01 | Màu render khác vector khi trang có group CMYK (nguyên nhân đã xác… | [CONFLICT] ngoài GR-12 | igm-layout | pagegroup (ADR-09) | M2 |
| CF-02 | Vát Syllabus mảnh nối 12 × 8.77 | [CONFLICT] → [QĐ] đã duyệt | igm-opener | SHP-03 12×12 | M5 |
| CF-03 | Kích thước panel Topic không theo công thức | [CONFLICT] → [QĐ] đã duyệt | igm-opener | key panel (ADR-14) | M5 |
| CF-04 | "Chapter 9" sai độ đậm | [CONFLICT] → [QĐ] đã duyệt | igm-opener | nhãn đậm trọn | M5 |
| CF-05 | "Straight-line" (panel) so với "Straight line" (TOC) | [CONFLICT] → [QĐ] đã duyệt | igm-chapter | một nguồn tên, cho ghi đè | M3·M5 |
| CF-06 | Đáy thẻ lịch sử 637.16 / 645.02 | [CONFLICT] → [QĐ] đã duyệt | igm-opener | key đáy thẻ | M5 |
| CF-07 | `√2` cỡ 9; dấu `)` sai font; dấu trừ làm gạch giữa hai năm; BCE và CE | [CONFLICT] → [QĐ] đã duyệt | igm-math + igm-opener | sqrt, en dash | M3·M5 |
| CF-08 | Tracking thân 0, hộp −20 | [CONFLICT] ngoài GR-12 | igm-fonts | tracking theo vai trò | M1 |
| CF-09 | Đính chính: mã Syllabus −20 | [CONFLICT] ngoài GR-12 | igm-fonts | syl-code −20 | M1 |
| CF-10 | Bóng lệch 4.0 và 5.7 | [CONFLICT] ngoài GR-12 | igm-draw | token bóng riêng | M1 |
| CF-11 | TYP-CH hai vị trí | [CONFLICT] ngoài GR-12 | igm-chapter + igm-toc | hai khuôn đặt | M3·M6 |
| CF-12 | Vạch phân số cao 3.86 (inline) và 2.2–2.8 (display); màu `#12120D` | [CONFLICT] → [QĐ] đã duyệt | igm-math | trục 2.5 | M3 |
| CF-13 | Bác bỏ đáy chữ 645.0 | [CONFLICT] ngoài GR-12 | igm-layout | enlargethispage (ADR-07) | M2 |
| CF-14 | Leading dòng toán 11.71–15 | [CONFLICT] → [QĐ] đã duyệt | igm-math | leading thêm tự tính | M3 |
| CF-15 | Sau Exercise đến tiêu đề 23–28.5 | [CONFLICT] → [QĐ] đã duyệt | igm-exercise | glue co được | M4 |
| CF-16 | Tiêu đề Worked example Medium, assessment Bold | [CONFLICT] ngoài GR-12 | igm-fonts | hai token | M1 |
| CF-17 | Head chẵn và lẻ lệch 0.24 | [CONFLICT] → [QĐ] đã duyệt | igm-furniture | y 44.3/52.3 | M2 |
| CF-18 | Đường lề không đối xứng gương | [CONFLICT] → [QĐ] đã duyệt | igm-furniture | đối xứng | M2 |
| CF-19 | "(cont)" lúc có lúc không | [CONFLICT] ngoài GR-12 | igm-exercise | ADR-16 | M4 |
| CF-20 | Gạch "(cont)" co theo nhãn | [CONFLICT] → [QĐ] đã duyệt | igm-exercise | gạch cố định | M4 |
| CF-21 | "1." thừa dấu chấm | [CONFLICT] → [QĐ] đã duyệt | igm-exercise | định dạng số | M4 |
| CF-22 | Đệm đầu Worked example 26.5 / 21.0 | [CONFLICT] ngoài GR-12 | igm-boxes | key đệm đầu | M4 |
| CF-23 | Thanh đầu Worked example dài hơn 3 | [CONFLICT] ngoài GR-12 | igm-boxes | giữ thanh nhô | M4 |
| CF-24 | Cột thang thừa số 26.25–27 | [CONFLICT] → [QĐ] đã duyệt | igm-tables | 27+27 | M4 |
| CF-25 | Dấu âm trích ra là gạch nối ở vài chỗ | [CONFLICT] → [QĐ] đã duyệt | igm-text | dấu trừ toán | M3 |
| CF-26 | Cột trang mở Index không thẳng đỉnh | [CONFLICT] → [QĐ] đã duyệt | igm-index | đỉnh cột | M6 |
| CF-27 | Bóng khối Index không đối xứng | [CONFLICT] → [QĐ] đã duyệt | igm-furniture | bóng đối xứng | M2 |
| CF-28 | TOC có head, Index không | [CONFLICT] ngoài GR-12 | igm-furniture | pagestyle igmindex | M2 |
| CF-29 | Khung trang chẵn Index dịch (−0.25, −0.72) | [CONFLICT] → [QĐ] đã duyệt | igm-layout | toạ độ chuẩn | M2 |
| CF-30 | Khối và đường chấm Index không gương | [CONFLICT] → [QĐ] đã duyệt | igm-furniture | đối xứng | M2 |
| CF-31 | In đậm khác lập chỉ mục | [CONFLICT] ngoài GR-12 | igm-text + igm-index | keyterm tách idx | M3·M6 |

### A. Watchlist

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| WL-01 | Giấy phép và biến thể: DIN, Officina Sans, Times Ten, Courier Std,… | [OPEN] | theo ADR | ADR-01 | M1 |
| WL-02 | CMYK hoặc spot gốc | [OPEN] | theo ADR | ADR-09 | M1 |
| WL-03 | Running head: CMP-07, CMP-07R | [RESOLVED] | (đã đóng) | giá trị nằm trong token | — |
| WL-04 | Bố cục mở chương: CMP-15 → 17 | [RESOLVED] | (đã đóng) | giá trị nằm trong token | — |
| WL-05 | TYP-BODY | [RESOLVED] | (đã đóng) | giá trị nằm trong token | — |
| WL-06 | Khung dọc thân: GEO-08 | [RESOLVED] | (đã đóng) | giá trị nằm trong token | — |
| WL-07 | Phạm vi màu Topic: GR-06 | [RESOLVED] | (đã đóng) | giá trị nằm trong token | — |
| WL-08 | Không có quy tắc tint thống nhất; dùng giá trị đặc + GRD-01 | [RESOLVED] | (đã đóng) | giá trị nằm trong token | — |
| WL-09 | Exercise, Worked example, Assessment | [RESOLVED] | (đã đóng) | giá trị nằm trong token | — |
| WL-10 | Công thức nhiều dòng, căn `=`, đánh số | [OPEN] | theo ADR | ADR-02, ADR-05 | M0·M3 |
| WL-11 | Đồ thị có trục | [OPEN] | theo ADR | ADR-05 | ngoài phạm vi |
| WL-12 | Bullet, lưới ý | [RESOLVED] | (đã đóng) | giá trị nằm trong token | — |
| WL-13 | TOC tên 2 dòng, giữ khối | [OPEN] | theo ADR | ADR-24 | M6 |
| WL-14 | Trang i, ii, v; trang trắng đệm | [OPEN] | theo ADR | ADR-26 | M2 |
| WL-15 | Trang investigation và ICT (ví dụ 96–99) | [OPEN] | theo ADR | ADR-05 | ngoài phạm vi |
| WL-16 | Tham chiếu chéo trong thân, icon khác | [OPEN] | theo ADR | ADR-06 | M7 |
| WL-17 | Quy tắc kích thước panel; tên Topic dài | [OPEN] | theo ADR | ADR-14 | M5 |
| WL-18 | Bố cục thẻ ở 7 Topic còn lại; COL-06 | [OPEN] | theo ADR | ADR-15 | M5 |
| WL-19 | Ngưỡng ngắt Syllabus; vát mảnh nối | [OPEN] | theo ADR | ADR-15 | M5 |
| WL-20 | Màu Syllabus ở Topic 9 | [OPEN] | theo ADR | ADR-21 | M5 |
| WL-21 | Thân không dùng −20 | [RESOLVED] | (đã đóng) | giá trị nằm trong token | — |
| WL-22 | Số chương 2 chữ số | [OPEN] | theo ADR | ADR-13 | M3 |
| WL-23 | Ý nghĩa đường chấm lề; có đổi màu không | [OPEN] | theo ADR | ADR-22 | M2 |
| WL-24 | Mở chương ở trang lẻ | [OPEN] | theo ADR | ADR-13 | M3 |
| WL-25 | Tiêu đề chương 2 dòng | [OPEN] | theo ADR | ADR-13, ADR-24 | M3 |
| WL-26 | TYP-BODY, RHY-05 nhất quán | [RESOLVED] | (đã đóng) | giá trị nằm trong token | — |
| WL-27 | In đậm độc lập với Index | [RESOLVED] | (đã đóng) | giá trị nằm trong token | — |
| WL-28 | Một cấp tiêu đề mục | [RESOLVED] | (đã đóng) | giá trị nằm trong token | — |
| WL-29 | Giới hạn đáy chữ; chiến lược co trang | [OPEN] | theo ADR | ADR-07 | M2 |
| WL-30 | Màu hộp ở Topic khác | [OPEN] | theo ADR | ADR-21 | M4·M5 |
| WL-31 | Hình học bóng icon | [OPEN] | theo ADR | ADR-11 | M4 |
| WL-32 | Assessment: đánh số, nhiều bài, ngắt trang, trang lẻ | [OPEN] | theo ADR | ADR-20 | M4 |
| WL-33 | Head trang lẻ khi không có tiêu đề mục | [OPEN] | theo ADR | ADR-18 | M2 |
| WL-34 | Khi nào dùng vạch 0.22 | [OPEN] | theo ADR | ADR-17 | M3 |
| WL-35 | Index: quy tắc xếp mục con toàn bộ; trang sau 549 | [OPEN] | theo ADR | ADR-19 | M6 |

### A. Đính chính

| ID | Mô tả ngắn | Trạng thái | Module / file | Cơ chế / gói | Milestone |
|---|---|---|---|---|---|
| ER-01 | Thay: P2: TYP-SYL-CODE tracking 0 | [ĐÃ ÁP] | igm-fonts | syl-code −20 | M1 |
| ER-02 | Thay: P3: 645.0 là ứng viên đáy vùng chữ | [ĐÃ ÁP] | igm-layout | textheight (ADR-07) | M2 |
| ER-03 | Thay: P2 (GR-11): −20 cho chữ thân serif nói chung | [ĐÃ ÁP] | igm-fonts | phạm vi tracking | M1 |
| ER-04 | Thay: P3: dòng có phân số = 12 + 3 cố định | [ĐÃ ÁP] | igm-math | leading biến thiên | M3 |
| ER-05 | Thay: P3: `\keyterm` có thể tự ghi `\index` | [ĐÃ ÁP] | igm-text | keyterm tách idx | M3 |
| ER-06 | Thay: P1: TYP-TOC-TITLE là token riêng | [ĐÃ ÁP] | igm-fonts | bí danh | M1 |
| ER-07 | Thay: P1 (GR-07, GR-08): không serif, phong cách phẳng | [ĐÃ ÁP] | toàn hệ thống | phạm vi quy tắc | M7 |
| ER-08 | Thay: P5, mục M1 ghi nhãn "[REFINED] CF-06 / GEO-08" | [ĐÃ ÁP] | (tài liệu) | sửa nhãn | — |

# CAMBRIDGE IGCSE MATHEMATICS — MASTER IMPLEMENTATION BLUEPRINT & EXECUTION PLAN

Tài liệu này **không chứa code triển khai**. Nó là kế hoạch thi công cho bộ `igcsemath.cls` + các `.sty`, truy vết toàn bộ hồ sơ đặc tả: Phần 1–5 (Delta/SCL v1–v5), Master Blueprint 3A/3B.

**Điền sẵn mục 2 của chỉ thị (các ô `[VD: …]`)**
- Sản phẩm đích: `igcsemath.cls` + 17 `.sty` tách lớp + bộ asset sinh bằng script + bộ test, mô phỏng sách mẫu (Chương 1 và 2, frontmatter iii–viii, TOC, Summary, Examination practice).
- Engine: **LuaLaTeX** (ADR-01), LaTeX kernel ≥ 2021-06 (dùng hook kernel), TeX Live ≥ 2022.
- Font: Dax, Formata, Minion Pro **có giấy phép** (người dùng xác nhận). Raster **dựng lại** bằng script (người dùng xác nhận).
- Gói bên thứ ba: `fontspec`, `luaotfload`, `xcolor`, `geometry`, `tikz` (+ libraries), `tcolorbox` (giới hạn), `enumitem`, `array`, `graphicx`, `etoolbox`, `unicode-math` (có điều kiện). **Không dùng** `titlesec`, `eso-pic`, `marginnote`, `multicol`, `microtype`, `fancyhdr` (lý do ở ADR-11, 12, 13, 14).

**Chú ý đã phát hiện khi kiểm toán hồ sơ (ảnh hưởng thi công)**
1. Mẫu chỉ có **Chương 1 (teal), Chương 2 (tím)**; màu chương 3–4, chương hai chữ số, Exam nhiều trang, Extended trong thân **chưa có mẫu** → quyết định mặc định ở ADR-08, 16, 17.
2. `COL-31` đã huỷ (= `COL-25`); `COL-34..36` chỉ là giả thuyết → không phát hành ở M1.
3. `CMP-34`, `CMP-35`, `CMP-36`, `CMP-43` là **alias** của `CMP-15`, `CMP-13/14`, `CMP-16`, `CMP-17` (đã gộp ở 3B). Không tạo module riêng.
4. `RUL-TBL`, `RUL-WE`, `RUL-EXT`, `ART-SHW` là ID cấp khi hợp nhất (không có trong SCL gốc) — vẫn truy vết đầy đủ ở dưới.
5. Hồ sơ có các điểm cần thi công cẩn thận vì chưa chốt: offset nội dung sau nhãn con (a) trong Exercise (`≈229.5`, ESTIMATED), màu số mục danh sách divisibility (CMP-17, ESTIMATED), `E-01…E-17` ở 3A §5.1.
6. Từ hồ sơ rút ra **bộ kiểm chuẩn độ rộng chuỗi** dùng làm "oracle" xác nhận font ngay ở M1 (xem M1 §5), vì chúng là đo trực tiếp từ PDF mẫu.

---

# PHẦN I: KIỂM TOÁN ĐẶC TẢ & MA TRẬN TRUY VẾT

## I.1 Ma trận truy vết đầy đủ

Quy ước cột: **Mod** = file chịu trách nhiệm (xem II.1); **Cơ chế** = gói/kỹ thuật; **MS** = milestone (M1…M7, mô tả ở Phần III).
Trạng thái: E = `[EXACT]`, Es = `[ESTIMATED]`, Hy = `[HYPOTHESIS]`, W = Watchlist `[OPEN]`.

### GEO — hình học
| ID | Mô tả | TT | Mod | Cơ chế | MS |
|---|---|---|---|---|---|
| GEO-01 | Khổ 637.795×799.37 pt, bleed ~−1.1…−2.13 | E | tokens, geometry | `geometry` paper size; bleed qua overlay | M1/M2 |
| GEO-02 | Lề 53.86/48.19; khung 535.74; đáy khung 731.34 | E | tokens, geometry | `geometry` twoside | M1/M2 |
| GEO-03 | TOC: lề +75 pt, 2 cột bước 237.64, rộng ≈205 | E/Es | tokens, frontmatter | `\parbox`/TikZ node tuyệt đối | M1/M4 |
| GEO-04 | Hanging 21.0/26.0/22.0 | E | frontmatter | `enumitem`-free, `\hangindent` | M4 |
| GEO-05 | Nhịp dọc TOC (16.67, 20.2, 24.09…) | E | frontmatter | khoảng tường minh | M4 |
| GEO-06 | Rule chân trang 758.26, lề đáy 41.07 | E | pagestyles | TikZ overlay | M2 |
| GEO-07 | Lưới 3 vùng sidebar/khe/cột chính (+biến thể 136.23) | E | geometry, sidenotes | `geometry` + overlay đặt sidebar | M2/M3 |
| GEO-08 | Nhịp thân 12; parskip 6/5.67; 14.83; 17.71… | E | tokens, body | `\baselineskip`, `\parskip` | M1/M3 |
| GEO-09 | Layout dọc trang mở đầu chương | E | headings | TikZ node tuyệt đối | M5 |
| GEO-10 | Trang thân: khung, header thấp, hộp | E | geometry, pagestyles | như trên | M2/M6 |
| GEO-11 | Summary 2 cột x=48.19/343.19 | E/Es | endchapter | 2 `minipage` | M7 |
| GEO-12 | Exam: bảng trắng 535.75×652.46, lề trong bảng | E | endchapter | TikZ rect + `tcolorbox`-free | M7 |

### COL — màu (CMYK)
| ID | Mô tả | TT | Mod | Cơ chế | MS |
|---|---|---|---|---|---|
| COL-01 | Mực chữ K100 | E (R-04 → ADR-04) | colors | `xcolor` cmyk | M1 |
| COL-02…07 | Unit 1…6 | E | colors | cmyk | M1 |
| COL-08…11 | Chapter A…D (3,4 chưa thấy ở thân) | E / Hy(ứng dụng) | colors | cmyk + chu kỳ `\igcChapterColor` | M1 |
| COL-12 | Olive: rule/ bullet frontmatter | E | colors | cmyk | M1 |
| COL-13 | Trắng | E | colors | cmyk | M1 |
| COL-14…17 | Magenta ghi chú, nền Hint, chữ Hint, cam Tip | E | colors | cmyk | M1 |
| COL-18, 20 | Thanh Key words = tint 80% COL-08/09 | E (derived) | colors | tint | M1 |
| COL-19, 21 | Thân Key words ch1/ch2 | E | colors | cmyk độc lập | M1 |
| COL-22, 23 | Gradient hộp "In this chapter" | Es | colors, boxes | shading TikZ | M1/M5 |
| COL-24 | Bóng cứng | E | colors | cmyk | M1 |
| COL-25 | Từ khoá (RGB Es, CMYK E) | E/Es | colors | cmyk | M1 |
| COL-26 | Dải Extended = COL-09!5 | E | colors | tint | M1 |
| COL-27 | Nền WE = COL-05!30 | E (derived) | colors | tint | M1 |
| COL-28 | Tab/viền WE (= giá trị COL-05) | E | colors | cmyk | M1 |
| COL-29 | Tiêu đề cấp 2/3 = COL-08!60 | E (derived) | colors | tint | M1 |
| COL-30 | Nền hàng tiêu đề bảng | E | colors | cmyk | M1 |
| COL-31 | **Huỷ** (alias COL-25) | — | colors | `\colorlet` alias để tương thích | M1 |
| COL-32 | Khối minh hoạ tím | E | figures | cmyk | M1/M7 |
| COL-33 | Nền Exam | E | colors | cmyk | M1 |
| COL-34…36 | Exam nền chương 2–4 | Hy | colors | chỉ khai báo sau ADR-15 | M1(đ.k.) |

### TYP — kiểu chữ
| ID | Mô tả | TT | Mod | MS |
|---|---|---|---|---|
| TYP-TTL | Dax-Bold 24 (màu theo ngữ cảnh) | E; màu olive Es | fonts/tokens | M1 |
| TYP-FRONT, TYP-UNIT, TYP-CHAP, TYP-SEC, TYP-BM, TYP-BMSUB, TYP-SUP | TOC | E | fonts | M1 |
| TYP-FOOT, TYP-FOLIO | Chân trang | E | fonts | M1 |
| TYP-BODY, TYP-NOTE, TYP-NOTEL, TYP-HINT, TYP-TIPT, TYP-BUL, TYP-RUNIN, TYP-ARW | Thân và hộp lề | E | fonts | M1 |
| TYP-NUM, TYP-CHT, TYP-KWH, TYP-LRH, TYP-KWI, TYP-CAP, TYP-KEY, TYP-EXT | Mở đầu chương | E; TYP-LRH Hy (K-1) | fonts | M1 |
| TYP-SEC1, SECN, SEC2, SEC3, EXH, QN, SUB, WET, WEQ, WEA, MATH, FIG | Chapter content | E | fonts | M1 |
| TYP-SUMH, SUMB, QN2, MARK, SRC | Summary/Exam | E | fonts | M1 |
Ghi chú: TYP-FF đã huỷ (= TYP-NOTE). Tất cả TYP khai báo ở M1 (SSOT); component dùng ở milestone riêng.

### RUL — nét
| ID | Mô tả | TT | Mod | MS |
|---|---|---|---|---|
| RUL-UNIT | 2.0 pt, màu Unit | E | frontmatter | M4 |
| RUL-FOOT | 0.5 pt y=758.26 | E | pagestyles | M2 |
| RUL-NOTE | 0.5 pt COL-14, +5.92 | E | sidenotes | M3 |
| RUL-TIP | ≈1.74 pt "[" | E/Es | sidenotes | M3 |
| RUL-TBL | 0.5 pt COL-08 | E | boxes | M6 |
| RUL-WE | 0.5 pt viền + 3.0 pt ngăn ô | E | boxes | M6 |
| RUL-EXT | 0.5 pt ngoặc Extended | E | headings | M5 |

### ART — raster/đồ họa (dựng lại)
| ID | Mô tả | TT | Mod | Cơ chế | MS |
|---|---|---|---|---|---|
| ART-H1 | Header cao (olive/teal/tím) | E(kích thước)/Es(hoạ tiết) | art + assets | script sinh PDF vector + mask | M2 |
| ART-H2 | Header thấp | như trên | art | như trên | M2 |
| ART-HL | Dải trái recto frontmatter | E | art | cắt từ H2 | M2 |
| ART-C | Góc ngoài-dưới (gương) | E | art | PDF + `\reflectbox`/ma trận | M2 |
| ART-SH | Bóng hình chương | E | art | TikZ `fadings` | M5 |
| ART-FIG | Hình chương (ví dụ ảnh p.1, tranh p.22) | E | figures | **không tái tạo** nội dung hình; placeholder | M5 |
| ART-SH2 | Bóng bảng trắng Exam | E | art | TikZ fading | M7 |
| ART-SHW | Bóng hộp WE | E | art | TikZ fading | M6 |

### CMP — thành phần
| ID | Mô tả | TT | Mod | Cơ chế | MS |
|---|---|---|---|---|---|
| CMP-01 | Header trang trí | E/Es | art | overlay | M2 |
| CMP-02 | Chân trang (rule, nhãn, folio, ART-C) | E | pagestyles | hook shipout | M2 |
| CMP-03 | Tiêu đề mở đầu phần | E | frontmatter | node | M4 |
| CMP-04…10 | Mục TOC / Unit / chapter / mục / khối Unit / Exam line / backmatter | E; CMP-08 Hy (Unit 3) | frontmatter | node tuyệt đối + `\parbox` | M4 |
| CMP-11 | Đoạn thân | E | body | `\raggedright` | M3 |
| CMP-12 | Cột sidebar (neo, đẩy xuống) | E; WL-17 | sidenotes | `\igcSide` hàng đợi + overlay | M3 |
| CMP-13/14 | Rewind / Fast forward (+ CMP-35) | E/Es | sidenotes | TikZ gradient | M3 |
| CMP-15 | Hint (+ CMP-34) | E | sidenotes | `\fcolorbox`-free rect | M3 |
| CMP-16 | Tip (+ CMP-36) | E/Es | sidenotes | TikZ path | M3 |
| CMP-17 | Bullet (+ CMP-43), danh sách số Es | E/Es | lists | `enumitem` | M3 |
| CMP-18 | Running header | E | pagestyles | hook | M2 |
| CMP-19 | Khối ghi công | E | frontmatter | text | M3 |
| CMP-20 | Run-in | E | body | `\runin` | M3 |
| CMP-21…23 | Trang chương, số chương (outline), tiêu đề | E | headings | TikZ + `\textpdfrender`/`luaotfload` | M5 |
| CMP-24 | Key words | E/Es (bo góc) | boxes | TikZ path | M5 |
| CMP-25 | Hộp "In this chapter" | E/Es | boxes | TikZ gradient + shadow | M5 |
| CMP-26 | Hình + bóng + chú thích | E | figures | node | M5 |
| CMP-27 | Extended | E | headings | TikZ overlay | M5 |
| CMP-28, 29 | Tiêu đề L1, L2/L3 | E | headings | lệnh riêng | M5 |
| CMP-30 | Exercise heading | E | headings | `\llap` + overlay | M6 |
| CMP-31 | Danh sách câu hỏi | E/Es | lists | `enumitem` | M6 |
| CMP-32 | Worked example | E | boxes | TikZ path + node tuyệt đối | M6 |
| CMP-33 | Bảng định nghĩa | E | boxes | `array` | M6 |
| CMP-34, 35, 36, 43 | Alias của CMP-15, 13/14, 16, 17 | — | sidenotes/lists | alias | M3 |
| CMP-37 | Chú thích hình | E/Es | figures | `\captionof`-free | M7 |
| CMP-38 | Phím máy tính | E; raster/vector W (WL-26) | math | TikZ | M6 |
| CMP-39 | BODMAS | E/Es(màu) W (WL-27) | figures | text | M7 |
| CMP-40 | Hộp số | E | boxes | `\fbox` tuỳ biến | M6 |
| CMP-41 | Công thức | E | math | `unicode-math`/`fontspec` | M7 |
| CMP-42 | Đồ thị/bảng vector | E | figures | PGFPlots-free TikZ | M7 |
| CMP-44 | Summary | E | endchapter | 2 `minipage` | M7 |
| CMP-45 | Bảng trắng Exam | E | endchapter | TikZ | M7 |
| CMP-46, 47 | Danh sách câu hỏi thi; điểm & nguồn | E | endchapter | `enumitem` | M7 |
| CMP-48 | Phân số Exam | E (không tái tạo lỗi che) | math | — | M7 |

### BR, C, K
| ID | Nội dung | Mod | MS |
|---|---|---|---|
| BR-01…09 | Ngôn ngữ, đánh số, cấu trúc 6×4, màu, chân trang, TOC, đơn vị, font | cls/tokens/frontmatter | M1/M4 |
| BR-10…15 | openany; mở đầu phần; header; sidebar; neo hộp lề; hằng số 2.83 | cls/pagestyles/sidenotes | M2/M3 |
| BR-16…20 | La Mã→Ả Rập, nhãn Unit, màu theo ngữ cảnh, Extended, số chương rỗng | cls/pagestyles/headings | M2/M5 |
| BR-21…26 | Exercise, counters, WE không ngắt, hộp lề đẩy, từ khoá, ragged | headings/counters/boxes | M3/M6 |
| BR-27…30 | Cuối chương, page style exam, bảng trắng 1 trang, điểm/nguồn | endchapter | M7 |
| C-1…C-5, K-1…K-8, K-11…K-15 | Xung đột đã chốt | theo ADR (I.2) | tất cả |

### WL — Watchlist còn mở
WL-02, 08b, 10, 11, 12a (đóng: dựng lại), 13 (đóng: có license), 14, 15, 17, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30 → xử lý ở ADR dưới.

## I.2 Hồ sơ Quyết định Kiến trúc (ADR)

| ADR | Vấn đề & tác động | Phương án mặc định | Khoá |
|---|---|---|---|
| ADR-01 | Engine: số chương chữ rỗng, đo font, hook shipout | **LuaLaTeX** only; `fontspec` + `luaotfload` | AUTO-LOCKED |
| ADR-02 | Tên tệp font: người dùng có licence nhưng tên PostScript/tệp chưa biết | `igcse-fonts.sty` đọc đường dẫn từ biến `\igcFontPath` + bảng ánh xạ (Dax-Regular…); lệnh `\igcFontProbe` kiểm tồn tại + đo độ rộng chuỗi chuẩn | AUTO-LOCKED |
| ADR-03 | Raster dựng lại: độ giống hoạ tiết spirograph | Tiêu chí: tông ±6 ΔE tại 5 điểm lấy mẫu, mask gradient đúng, kích thước khung chính xác; không yêu cầu bằng nét | **CẦN DUYỆT** |
| ADR-04 | `COL-01`: K100 vs Separation Black (R-04) | K100 `cmyk` (`0,0,0,1`) | AUTO-LOCKED |
| ADR-05 | Glyph toán: SymbolStd/Symbol/MT-Extra/STIXGeneral/Times có không? | Bảng dự phòng: toán tử `− × ÷ =` → SymbolStd nếu có, ngược lại glyph Minion Pro; căn = vẽ gạch ngang + `√` Minion; ◻ → TikZ; Times New Roman → tuỳ chọn. Quyết định theo `\igcFontProbe` | **CẦN DUYỆT** |
| ADR-06 | Số câu hỏi Formata Bold vs Medium (K-8/H-13) | Medium cho mọi số (TYP-QN); không mô phỏng Bold | AUTO-LOCKED |
| ADR-07 | `TYP-LRH` Bold/Medium (K-1) | Medium mặc định; option `lrhbold` cho p.1 | AUTO-LOCKED |
| ADR-08 | Màu chương 3–4 và chương ≥10 chưa có mẫu (WL-20) | Chu kỳ `COL-08..11`; số chương hai chữ số dùng cùng quy tắc, căn x theo cạnh trái sidebar+35.09 và **phải** căn thế nào chưa có mẫu → căn theo cạnh trái | **CẦN DUYỆT** |
| ADR-09 | Gradient `COL-22/23` ESTIMATED (E-05) | dùng `0,15,35,0 → 0,10,18,0`, hằng trong tokens, thay được 1 chỗ | AUTO-LOCKED |
| ADR-10 | Bán kính bo góc ≈8.5 (E-04) | 8.5 pt, token `\igcRadTab` | AUTO-LOCKED |
| ADR-11 | Cơ chế sidebar: `marginnote`/`\marginpar` vs overlay (K-7, WL-17) | **Overlay TikZ tuyệt đối + hàng đợi tự viết**: neo vào baseline dòng, đỉnh = baseline − 6.6; đụng nhau đẩy xuống khe 12.7; không tách đôi; tràn → sang trang sau | AUTO-LOCKED |
| ADR-12 | Titlesec/ fancyhdr / eso-pic xung đột | Bỏ cả ba: tiêu đề bằng lệnh riêng, header/footer bằng `\AddToHook{shipout/background}` | AUTO-LOCKED |
| ADR-13 | `microtype`, hyphenation | Không nạp `microtype`; `\hyphenpenalty=10000`, `\exhyphenpenalty=10000`, ragged-right | AUTO-LOCKED |
| ADR-14 | Thin space "22 000" | U+202F hoặc `\,` cỡ 1/6 em Minion; đo độ rộng so với mẫu ở test | AUTO-LOCKED |
| ADR-15 | Nền Exam theo chương (Hy-01) | `COL-33` cho mọi chương cho tới khi có mẫu; `COL-34..36` để sẵn nhưng = `COL-33` | **CẦN DUYỆT** |
| ADR-16 | Exam nhiều trang / bảng trắng ngắt trang (WL-28) | Bảng trắng một trang; nếu tràn → báo lỗi rõ + tuỳ chọn tách bảng trắng ở dòng ngắt | **CẦN DUYỆT** |
| ADR-17 | ◄ ► : Wingdings 3 có license? | TikZ tam giác 9 pt (độc lập font) | AUTO-LOCKED |
| ADR-18 | Header hai biến thể recto/verso + dải phải/trái | Sinh 2 PDF vector (R/V) mỗi tông (olive, teal, tím, cam, crimson) + `ART-H2` và dải | AUTO-LOCKED |
| ADR-19 | Màu số mục danh sách divisibility (CMP-17, Es) | Dùng `COL-25` cho số mục; đo lại tại test | AUTO-LOCKED |
| ADR-20 | TOC ngắt dòng cưỡng bức, Unit 3 tách 11.2 | Dữ liệu TOC khai báo theo ô cột/dòng tường minh (file dữ liệu) | AUTO-LOCKED |
| ADR-21 | `hyperref` (mẫu không có annots) | Chỉ nạp khi option `links`; mặc định không | AUTO-LOCKED |
| ADR-22 | Khoảng trước L1/L2/L3 biến thiên (E-08) | Giá trị mặc định 36.4 trước L1, 28–33 trước L2/L3 (token); override bằng `\igcSkipBefore{…}` | AUTO-LOCKED |
| ADR-23 | Hộp WE rộng toàn khung vs cột chính | Rộng toàn khung (48.44→583.69 V; recto theo mẫu) mặc định; option `wecolumn` | AUTO-LOCKED |
| ADR-24 | Dòng đầu thân trang không tiêu đề (E-16) | 102.9 + mở rộng theo nội dung; baseline đầu cột chính cố định | AUTO-LOCKED |
| ADR-25 | Lớp cơ sở | `book` (twoside, openany), **không** dùng tuỳ chọn cỡ chữ; mọi cỡ do TYP | AUTO-LOCKED |
| ADR-26 | `unicode-math` + Minion Pro | Không dùng chế độ toán full; toán là **chữ văn bản** (Minion + SymbolStd), vì mẫu chỉ có inline đơn giản | **CẦN DUYỆT** |

---

# PHẦN II: KIẾN TRÚC HỆ THỐNG, CÂY THƯ MỤC & PHỤ THUỘC

## II.1 Cây thư mục & trách nhiệm đơn nhất

```
igcse/
├─ igcsemath.cls            # khung lớp, options, nạp .sty theo thứ tự cố định (không chứa thông số)
├─ igcse-tokens.sty         # SSOT: mọi GEO/RUL/kích cỡ/leading/khoảng cách/bán kính (không có hardcode ở nơi khác)
├─ igcse-colors.sty         # COL-01..33 + alias + chu kỳ chương/Unit
├─ igcse-fonts.sty          # fontspec, TYP-* (tên+cỡ+leading lấy từ tokens), \igcFontProbe
├─ igcse-geometry.sty       # geometry, sidebar/khe/cột chính, recto/verso, khung
├─ igcse-art.sty            # ART-* (nạp PDF asset), shadow TikZ, overlay shipout
├─ igcse-pagestyles.sty     # CMP-01/02/18: header/footer/folio/rule, style front|chapter|body|exam|plain
├─ igcse-body.sty           # CMP-11, CMP-20; \raggedright, parskip, run-in, ngắt dòng cưỡng bức \igcbr
├─ igcse-lists.sty          # CMP-17/43, CMP-31, CMP-46 (khung, bộ đếm câu hỏi)
├─ igcse-sidenotes.sty      # CMP-12..16 (+34,35,36), hàng đợi sidebar, Rewind/FF/Hint/Tip
├─ igcse-frontmatter.sty    # CMP-03..10, CMP-19; TOC từ file dữ liệu
├─ igcse-counters.sty       # BR-22: chapter/exercise/workedexample, nhãn
├─ igcse-headings.sty       # CMP-21..23, 27..30 (chapter opener, sections, exercise heading, Extended)
├─ igcse-boxes.sty          # CMP-24, 25, 32, 33, 38, 40
├─ igcse-math.sty           # CMP-41, 48, TYP-MATH, phân số, căn, chỉ số, phím máy tính (38) phần glyph
├─ igcse-figures.sty        # CMP-26, 37, 39, 42, ART-FIG placeholder
├─ igcse-endchapter.sty     # CMP-44..47, GEO-11/12
├─ assets/
│   ├─ gen_header.py        # ART-H1/H2/HL (5 tông × R/V)
│   ├─ gen_corner.py        # ART-C
│   ├─ gen_shadows.py       # ART-SH/SH2/SHW (nếu không dùng fading TikZ)
│   └─ out/*.pdf
├─ data/
│   ├─ toc-data.tex         # 24 chapter / 108 mục, ngắt dòng cưỡng bức, cột gán tay
│   └─ ack-data.tex         # khối ghi công
├─ tests/
│   ├─ fontprobe.tex, test-m1-*.tex … test-m7-*.tex
│   ├─ sample-full.tex      # dựng lại toàn bộ trang mẫu theo thứ tự folio
│   ├─ audit.py             # pdfplumber: so toạ độ chữ/rect với bảng tham chiếu (JSON)
│   ├─ reference.json       # toạ độ EXACT trích từ hồ sơ (một nguồn cho audit)
│   └─ compare.py           # pdftoppm 110 dpi + diff vùng
└─ README.md
```
Mỗi file một trách nhiệm; không file nào định nghĩa thông số của file khác. Token chỉ tồn tại trong `igcse-tokens.sty` và `igcse-colors.sty`.

## II.2 Thứ tự nạp & phòng chống xung đột (DAG)

```
cls ──► tokens ──► colors ──► fonts ──► geometry ──► art ──► pagestyles
                                              │                 │
                                              ▼                 ▼
                       body ──► lists ──► sidenotes ──► counters ──► frontmatter
                                                          │
                                         headings ──► boxes ──► math ──► figures ──► endchapter
```
Quy tắc phụ thuộc: module chỉ `\RequirePackage` module **đứng trước** nó trong DAG; không có phụ thuộc vòng. Thứ tự nạp trong `igcsemath.cls`:

1. `\LoadClass[twoside,openany]{book}` (trước đó `\PassOptionsToPackage{cmyk}{xcolor}`, `\PassOptionsToPackage{table=false}{xcolor}` nếu cần).
2. `iftex`/`etoolbox`/`xparse` (kernel), kiểm LuaLaTeX → lỗi rõ nếu engine khác.
3. `igcse-tokens` → `igcse-colors` (`xcolor` đã có option) → `igcse-fonts` (`fontspec`, `luaotfload`; `unicode-math` chỉ khi ADR-26 duyệt).
4. `geometry` (một lần, trong `igcse-geometry`) → `tikz` + libraries `calc, positioning, fadings, shadows.blur(nếu dùng), decorations.pathreplacing(không), shapes.geometric(không)` → `igcse-art` (hook shipout kernel, **không** `eso-pic`).
5. `igcse-pagestyles` → `igcse-body` → `array`, `enumitem` → `igcse-lists` → `igcse-sidenotes` → `igcse-counters` → `igcse-frontmatter` → `igcse-headings` → `tcolorbox` (chỉ `skins`, `breakable=false` mặc định; hạn chế dùng) → `igcse-boxes` → `igcse-math` → `igcse-figures` → `igcse-endchapter`.
6. `hyperref` **cuối cùng** và chỉ khi option `links` (`bookmarks=false`, `pdfborder={0 0 0}`, không annot mặc định).
Phòng xung đột:
- Cấm `titlesec`, `fancyhdr`, `eso-pic`, `multicol`, `marginnote`, `microtype`, `parskip`, `setspace`, `caption`, `float`.
- `xcolor` nạp 1 lần (trong colors) với `cmyk`; không dùng option `dvipsnames`.
- Mọi TikZ style bắt đầu bằng `igc/`; mọi `\tikzset` nằm trong `igcse-art` hoặc `igcse-boxes`.
- Hook: `\AddToHook{shipout/background}` (header, bóng, nền Exam), `\AddToHook{shipout/foreground}` (sidebar, chân trang, ART-C), `\AddToHook{begindocument/end}` (kiểm font, kiểm option). Không `\AtBeginDocument` rải rác.

## II.3 Namespace, Token Contract & Public API

**Namespace**
- Nội bộ: `\igc@…` (macro), `\g__igc_…` / `\l__igc_…` (expl3).
- Công khai: `\igc<CamelCase>`.
- Màu: `COL01…COL33` (không dấu gạch).
- Chữ: `\igcTyp<ID>` (vd `\igcTypTTL`) = chuyển font + cỡ + leading; `\igcTypBody`.
- Kích thước: `\igcDim{<tên>}` đọc từ token; `\igcSetDim{<tên>}{<giá trị>}` chỉ gọi trong `igcse-tokens`.
- Nét: `\igcRul<ID>`; ART: `\igcArt<ID>`.

**Token Contract:** mỗi hằng có 1 tên duy nhất trong tokens (ví dụ `page.w`, `margin.in`, `margin.out`, `frame.w`, `sidebar.w`, `gap.sb`, `main.w`, `footer.rule.y`, `base`, `parskip.front`, `parskip.body`, `list.pitch`, `hint.pitch`, `wet.tab.h`, …). Component chỉ tham chiếu tên, không số.

**Public API (tác giả dùng)**
- Cấu trúc: `\chapter{Title}` (kèm `\igcUnit{n}{Topic}` đặt ngữ cảnh Unit/chủ đề), `\section` (CMP-28), `\subsection`/`\subsubsection` (CMP-29), `\livingmaths`.
- Mở đầu chương: `\begin{chapteropener}…` với `\keywords{…}`, `\learnbox{…}`, `\chapterfigure{…}{…}`, `\extendedmark{…}`.
- Hộp lề: `\rewind{…}`, `\fastforward{…}`, `\hint{…}`, `\tip{…}`.
- Nội dung: `\begin{exercise}`, `\begin{workedexample}{…}`, `\wecell`, `\definitiontable`, `\keyword{…}`, `\calckey{…}`, `\numberbox{…}`.
- Cuối chương: `\begin{chaptersummary}`, `\begin{exampractice}`, `\pastpaper{…}{nguồn}{điểm}`.
- Front: `\igcTOC` (đọc `data/toc-data.tex`), `\begin{acknowledgements}`.
- Ngắt dòng cưỡng bức: `\igcbr` (không dấu gạch, để dùng ở tiêu đề TOC/mục tiêu).

**Class Options:** `proof` (tắt raster, dựng nhanh), `debuggrid` (vẽ khung GEO, cột, baseline), `links` (hyperref), `lrhbold` (ADR-07), `wecolumn` (ADR-23), `chaptercolor=<1–4>` (ép màu cho test), `examtint=<chap>` (khi ADR-15 mở).
Không có `oneside` (BR-10); `draft` không hỗ trợ.

---

# PHẦN III: LỘ TRÌNH THI CÔNG THEO MILESTONE

**Nguyên tắc chung cho mọi Milestone**
- Giới hạn kích thước (chống cắt xén): mỗi `.sty` ≤ 350 dòng; mỗi lượt code ≤ 3 `.sty` + 1 test; nếu vượt, tách thêm file chứ không rút gọn.
- Mỗi Milestone kết thúc bằng `audit.py` đạt dung sai: `[EXACT]` ≤ 0.1 pt; `[ESTIMATED]` ≤ 0.5 pt; màu CMYK trùng toán tử PDF; font nhúng đúng.
- Oracle độ rộng chuỗi (từ PDF mẫu, đã đo trực tiếp), dùng từ M1 để xác nhận font:

| Chuỗi | Font / cỡ | Rộng (pt) |
|---|---|---|
| "Contents" | Dax-Bold 24 | 92.69 |
| "Summary" | Dax-Bold 24 | 101.6 |
| "Examination practice" | Dax-Bold 24 | 222.8 |
| "Unit 1" | Dax-Black 11 | 31.24 |
| "Different types of numbers" | Dax-Bold 14.5 | 174.46 |
| "Using symbols to link numbers" | Dax-Medium 12.5 | 165.67 |
| "Past paper questions" | Dax-Medium 12.5 | 112.4 |
| "Exam-style questions" | Dax-Medium 12.5 | 114.5 |
| "Exercise 1.1" | Dax-Bold 13 | 67.55 |
| "Worked example 1" | Dax-Bold 12.5 | 102.79 |
| "Unit 1: Number" | Formata-Regular 9 | 62.3 |
| "Reviewing number concepts" | Formata-Regular 9 | 113.4 |
| "Do you know the following?" | MinionPro-Bold 11 | 128.5 |
| "Are you able to . . . ?" | MinionPro-Bold 11 | 91.5 |
Dung sai ±0.3 pt (kerning/ghép chữ).

---

## MILESTONE 1 — Khung lớp, Design Tokens, Màu, Font

### 1. Phạm vi & Sản phẩm
- Tạo: `igcsemath.cls` (khung), `igcse-tokens.sty`, `igcse-colors.sty`, `igcse-fonts.sty`, `tests/fontprobe.tex`, `tests/test-m1-tokens.tex`, `tests/reference.json` (phần token), `tests/audit.py` (bộ khung).
- ID hoàn thiện: **GEO-01…12 (hằng số)**, **COL-01…33** (+ alias COL-31→COL25, COL-34..36 = COL33), **TYP-\*** toàn bộ (định nghĩa, chưa dùng), **RUL-\*** (hằng số).

### 2. Điều kiện tiên quyết
- Người dùng cung cấp đường dẫn thư mục font (ADR-02) và xác nhận ADR-05 (font glyph toán), ADR-26.
- Không có milestone trước.

### 3. Implementation Checklist
**3.1 Class:** nền `book`, `twoside`, `openany`; kiểm engine LuaLaTeX; option `proof`, `debuggrid`, `links`, `lrhbold`, `wecolumn`, `chaptercolor`, `examtint` (khai báo, chưa dùng); cấm `\LoadClass` cỡ 10pt/11pt/12pt override (cỡ do TYP).

**3.2 Tokens (tên → giá trị):**
- Page: `page.w=637.795pt`, `page.h=799.37pt`, `bleed=1.1pt` (tới 2.13).
- Lề/khung: `margin.in=53.86pt`, `margin.out=48.19pt`, `frame.w=535.74pt`, `frame.bottom=731.34pt`.
- Sidebar: `sidebar.w=136.06pt`, `gap.sb=14.17pt`, `main.w=385.52pt`, `main.x.verso=198.42pt`, `main.x.recto=204.10pt`, `sidebar.x.verso=48.19pt`, `sidebar.x.recto=53.86pt`; `sidebar.w.chapter=136.23pt`.
- TOC: `toc.left.off=75pt`, `toc.col.pitch=237.64pt`, `toc.col.w=205pt` (Es), `toc.hang.1=21.0pt`, `toc.hang.10=26.0pt`, `toc.hang.sub=22.0pt`, các khoảng 16.67/20.2/24.09/18.61/13.83, leading 11/12.
- Chân trang: `footer.rule.y=758.26pt`, `footer.rule.w=0.5pt`, `footer.label.x.verso=79.94pt`, `footer.label.x1.recto=556.23pt`, `folio.x.verso=48.19pt`, `folio.x1.recto=589.61pt`, baseline label 777.13/777.22, folio 778.72/778.11, `runhead.base=45.91pt`.
- Nhịp: `base=12pt`, `parskip.front=6pt`, `parskip.body=5.67pt`, `list.pitch=14.83pt`, `kw.pitch=13.83pt`, `hint.pitch=10pt`, `note.pitch=12pt`, `ex.stem=18pt`, `ex.row=12pt`, `ex.q=23.66pt`/`19pt`, `title.to.text=17.71pt`, `fm.title.to.text=26.5pt`.
- Hộp: `tab.h=19.88pt`, `tab.radius=8.5pt` (Es), `wet.tab.w=142.58pt`, `we.cell.gap=3pt`, `we.cell.row.gap=7.13pt`, `we.pad.left=11.59pt`, `we.cell.top=38.9pt`, `we.cell.bottom=12.25pt`, `learn.w=132.39pt`, `learn.shadow=3.68pt`, `kw.w=136.23pt`.
- Chapter opener (GEO-09): `num.base=173.50pt`, `title.base1=175.58pt`, `title.lead=47pt`, `fig.top=251.85pt`, `kwbar.y=199.28pt`…
- Exam/Summary: `sum.col2.x=343.19pt`, `exam.panel=(53.86,78.88,535.75,652.46)`, `exam.qnum.x=87.9pt`…
- Nét: RUL-UNIT 2.0, RUL-FOOT 0.5, RUL-NOTE 0.5, RUL-TIP 1.74, RUL-TBL 0.5, RUL-WE 0.5/3.0, RUL-EXT 0.5.
- Toàn bộ hằng còn lại ở Blueprint 3A §1.2–1.5 và 3B §6 nhập 1-1 vào tokens (kiểm bằng `reference.json`).

**3.3 Colors:** 33 màu `COL01…COL33` đúng CMYK ở 3A §2.1 (bao gồm tint tính sẵn bằng `\colorlet` dạng `COL08!80!white`, COL05!30!white, COL08!60!white, COL09!5!white), chu kỳ `\igcChapterColor{n}` = `COL08..11[(n−1) mod 4]`, `\igcUnitColor{u}` = `COL02..07`, `\igcSetContext{front|chapter}` chọn olive (COL12) hay màu chương/Unit cho rule, bullet, header, tiêu đề.

**3.4 Fonts:** nạp Dax (Regular, Medium, MediumItalic, Bold, Black, Italic), Formata (Light, LightItalic, Regular, Italic, Medium, Bold, BoldCondensed), Minion Pro (Regular, It, Bold); `\igcTyp<ID>` cho toàn bộ TYP với size/leading từ tokens; `TYP-NUM` Formata-Medium 113 pt (chế độ outline ở M5); `TYP-SUP` tính 58.3%; ADR-05: `\igcFontProbe` báo glyph nào có (`SymbolStd`, `Symbol`, `MT-Extra`, `STIXGeneral`, `Times New Roman`).
**3.5 Biên:** thiếu font → lỗi dừng với tên tệp; font cùng tên file khác phiên bản → cảnh báo; không nạp `microtype`, không `\usepackage[T1]`.

### 4. Cạm bẫy & Phòng thủ
- Tên PostScript khác tên tệp → ánh xạ qua bảng, probe in đủ.
- `xcolor` tint nhân đúng cả kênh K (kiểm `COL08!80!white` = `80,0,36,25.6`).
- `\fontsize` leading bị `\baselineskip` ghi đè → mỗi TYP đặt cả hai.
- Kerning/ligature (ﬁ) phải bật: kiểm bằng oracle.
- Không hardcode số ngoài tokens (grep kiểm).

### 5. Stress-Test
- `fontprobe.tex`: in oracle (bảng trên) trong hộp rỗng; log `Width= x.xx`.
- Ca 1 — **Độ rộng chuỗi**: 14 chuỗi, lệch ≤ 0.3 pt.
- Ca 2 — **Tint**: in 33 ô màu; `audit.py` đọc toán tử PDF → CMYK trùng bảng (±0.05).
- Ca 3 — **Biên font**: đổi `\igcFontPath` sai → lỗi dừng, thông báo tên file; log: 0 error ở đường dẫn đúng, 0 warning `Font shape`.
- Log kỳ vọng: 0 errors, 0 overfull; tối đa 1 cảnh báo `\igcFontProbe` về glyph vắng (ADR-05).

### 6. Interface Snapshot
`\igcDim{…}`, `\igcSetContext{…}`, `\igcChapterColor{n}`, `\igcUnitColor{u}`, `COL01…COL33`, `\igcTypTTL … \igcTypSRC` (đủ 52 TYP), `\igcFontProbe`, class options.

### 7. Prompt kích hoạt
> Bạn là Publication Architect. Đầu vào: `plan_A.md`, `plan_B.md`, `MASTER_BLUEPRINT_pha3A/3B.md`, đường dẫn font: `<điền>`. Nhiệm vụ: chỉ tạo `igcsemath.cls`, `igcse-tokens.sty`, `igcse-colors.sty`, `igcse-fonts.sty`, `tests/fontprobe.tex`, `tests/test-m1-tokens.tex` đúng Milestone 1. Không sửa ngoài phạm vi. Xuất ĐẦY ĐỦ code (không "tương tự"), mỗi file ≤ 350 dòng, kèm log mong đợi và bảng oracle. Nếu thiếu thông tin, ghi giả định ở đầu file, không hỏi.

---

## MILESTONE 2 — Khổ trang, Lưới, Header/Footer, Asset đồ họa

### 1. Phạm vi & Sản phẩm
- Tạo: `igcse-geometry.sty`, `igcse-art.sty`, `igcse-pagestyles.sty`, `assets/gen_header.py`, `gen_corner.py`, `out/*.pdf`, `tests/test-m2-pages.tex`.
- ID: **GEO-01,02,06,07,10**; **CMP-01, 02, 18**; **ART-H1, H2, HL, C**; **RUL-FOOT**; BR-05, 10…13, 16, 17, 18, 28 (phần style).

### 2. Tiên quyết
M1 pass (tokens, colors, fonts, `\igcSetContext`).

### 3. Checklist
**Geometry:** `geometry` với `paperwidth=637.795pt`, `paperheight=799.37pt`; recto 53.86→589.60; verso 48.19→583.94; `\textwidth=385.52pt` cho cột chính, sidebar bằng overlay; `\oddsidemargin`/`\evensidemargin` theo 72/70 mm; bảng GEO-07 hai mặt; kiểm `\ifodd\value{page}` đúng với số La Mã (trang iii là recto).
**Pagestyles:** 5 style: `front`, `chapter`, `body`, `exam`, `empty`.
- Footer (CMP-02): rule 0.5 pt y=758.26 (recto 53.86→637.8; verso 0→583.94), màu `COL12` (front) / Unit (chapter, body); nhãn Formata 9 (front: tên phần; chapter: "Unit N: Topic"); folio Formata 11 La Mã→Ả Rập; recto folio flush 589.61 (b 778.72), nhãn x1 556.23 (b 777.13); verso folio x0 48.19 (b 778.11), nhãn x0 79.94 (b 777.22); `ART-C` ở góc ngoài-dưới, chữ nằm trên.
- Running header (CMP-18): "N Title" Formata 12 + 9, baseline 45.91; verso canh trái (48.19 / 57.8), recto canh phải 589.6; vắng ở trang mở đầu phần/chương; style `exam` giữ header, bỏ rule/ART-C/header art.
- Header art (CMP-01): cao (mở đầu) vs thấp (còn lại); biến thể R/V; `ART-HL` chỉ recto frontmatter header thấp; dải phải 35/34/66 px ở trang thân/Summary; tông olive (front), teal, tím, cam, crimson.
**Assets (ADR-03, 18):** script sinh PDF vector kích thước đúng 639.2×137.1 và 639.2×70.0, bleed −1.1, mask gradient tuyến tính đỉnh→đáy, tint 25–45%; cho 5 tông × R/V; `ART-C` 82.0×43.0, gương bằng ma trận.
**Nhãn trang:** `\igcSetPageContext{front|chapter|body|exam}`; số trang `\pagenumbering{roman}` → `arabic` tại Chương 1.

### 4. Cạm bẫy
- Hook shipout vẽ nền trước chữ (background) và ART-C/sidebar sau (foreground) — đảo gây che chữ.
- Trang chẵn/lẻ lệch 5.67 pt khi đổi `\evensidemargin`; kiểm bằng `debuggrid`.
- Raster/vector mask làm tăng cỡ PDF: dùng 1 PDF/asset, tái dùng object.
- `\pagenumbering` đặt lại làm sai `\ifodd` → luôn dùng bộ đếm vật lý `\thepage` thật; dùng `\value{page}` sau khi đổi.

### 5. Stress-Test (`test-m2-pages.tex`)
- Ca 1: 6 trang liên tiếp iii…viii (R,V,R,V,R,V), kiểm folio/nhãn/rule/ART-C đúng mặt; `audit.py` so `reference.json`.
- Ca 2: trang đầu chương 1 (recto) + chương 2 (verso) liên tiếp: header cao đúng tông, không running header; folio chuyển La Mã → Ả Rập.
- Ca 3: style `exam`: nền không có header art, không rule, nhưng có running header (đặt trước nền COL33 ở M7 — chỉ kiểm style ở đây).
- Log: 0 errors, 0 overfull, 0 `Underfull \vbox` do hook.

### 6. Interface Snapshot
`\igcSetPageContext`, `\igcArt{H1|H2|HL|C}{tông}{mặt}`, `\igcPageSide` (recto/verso), `\igcMainX`, `\igcSidebarX`, page styles `front|chapter|body|exam`, `\igcRunningHead{…}`, `\igcFooterLabel{…}`.

### 7. Prompt
> Đầu vào: kế hoạch, code M1 (`igcse-tokens/colors/fonts.sty`), Blueprint 3A §1–2 và 3B §6.A. Chỉ tạo/sửa: `igcse-geometry.sty`, `igcse-art.sty`, `igcse-pagestyles.sty`, `assets/*.py`, `tests/test-m2-pages.tex`. Không đổi tên token. Xuất đầy đủ code + log kỳ vọng.

---

## MILESTONE 3 — Thân sách, Danh sách, Hộp lề, Trang Introduction/Acknowledgements

### 1. Phạm vi
- Tạo: `igcse-body.sty`, `igcse-lists.sty` (phần bullet), `igcse-sidenotes.sty`, `igcse-counters.sty` (chỉ khung), `data/ack-data.tex`, `tests/test-m3-intro.tex`.
- ID: **GEO-08**; **CMP-11, 12, 13, 14, 15, 16, 17, 19, 20** (+ alias 34, 35, 36, 43); TYP-BODY/NOTE/NOTEL/HINT/TIPT/BUL/RUNIN/ARW/RUNIN; RUL-NOTE, RUL-TIP; BR-14, 15, 24, 26.

### 2. Tiên quyết: M1, M2.

### 3. Checklist
- **Body:** `\raggedright`; hyphenation off; `\parindent=0`; `\parskip` 6.0 (front) / 5.67 (chương); khoảng 24.0 sau khối đệm; mục danh sách 14.83; trước danh sách 20.83, sau 17.95; `\runin{Hints}` bold + ":" thường (CMP-20); nháy cong/gạch en như 3B §7 (không chuẩn hoá ký tự nguồn); ligature bật.
- **Lists:** cấp 1 `•` 18 pt (COL12 front / màu chương), +5.66, chữ +19.84, hạ 2.0; cấp 2 `–` +19.84, chữ +34.0; `itemsep` 2.83; danh sách số (CMP-17 số mục màu COL25 ADR-19, Es).
- **Sidenotes (ADR-11):** hàng đợi theo neo; đỉnh hộp = baseline neo − 6.6 (Rewind 6.70, FF 6.58, Hint 6.55, Tip 7.27); khe đẩy xuống 12.7 khi đụng; không tách đôi; hộp không vừa → sang trang kế.
  - Rewind (CMP-13): tam giác trái 9.43×11.41 (x 48.52→57.95), khe 1.2, thanh gradient 59.1→184.25 cao 11.41 (COL14 100%→≈5%), nhãn Dax-Medium 8 hoa trắng x 63.35 giữa thanh, văn bản Formata-Light 9/12 x 48.52, baseline đầu +10.66 dưới đáy thanh, ◄ (TikZ 9 pt COL14), RUL-NOTE +5.92.
  - Fast forward (CMP-14): gương; thanh 48.19 (≈2%)→100%; tam giác phải 174.90→184.32; nhãn x1 169.36, baseline +8.57 từ đỉnh thanh; văn bản +10.92; ►; RUL-NOTE.
  - Hint (CMP-15): rect COL15 136.06 × (14.85 + 10(n−1) + 8.49), không viền, chữ Formata-Light 8.5/10 COL16, x +5.0; nghiêng LightItalic; danh sách trong hộp bullet Formata-Light 16.
  - Tip (CMP-16): path "[" COL17 1.74 pt theo toạ độ 3B §6.C; "!" nêm + chấm Ø10.0; "Tip" Dax-Medium 16 x 71.25; text x 72.07; cao 97.3 (6 dòng) → động theo số dòng.
- **Intro/Ack:** trang vi (V), vii (R), viii (V): tiêu đề Dax-Bold 24 baseline 120.89; chữ đầu +26.5; vii dòng đầu baseline 78.14; Ack toàn khung 48.19; khối ghi công theo CMP-19 (18 / 24 / 12).
- **Counters:** khung `chapter`, `exercise`, `workedexample` (BR-22), chưa dùng.

### 4. Cạm bẫy
- Hộp lề đè lên nhau/trang kế → hàng đợi phải tính theo vị trí neo thực (dùng `\pdfsavepos`/Lua `node` hoặc `\savepos`); không dùng `\marginpar`.
- Sidebar bên trái ở recto: toạ độ x khác 5.67.
- Bullet 18 pt làm đổi `\baselineskip` dòng → bọc `\raisebox`+`\smash`.
- Overfull ở ngắt dòng khi tắt hyphenation → ragged-right đủ; ghi nhận.

### 5. Stress-Test (`test-m3-intro.tex`)
- Ca 1: dựng lại p.vi–viii; `audit.py` so baseline (120.89, 147.39, 78.14, 147.39/159.39/177.39/201.39…297.39).
- Ca 2: 4 hộp lề cách nhau < 20 pt (ép đụng) → đẩy xuống 12.7, không chồng chữ.
- Ca 3: Tip 3 dòng, 6 dòng, 10 dòng → cao đúng công thức; ở trang recto toạ độ +5.67.
- Log: 0 errors, ≤ 2 overfull nhỏ < 1 pt (ghi chú), 0 `Package tikz Warning`.

### 6. Snapshot
`\rewind{}`, `\fastforward{}`, `\hint{}`, `\tip{}`, `\igcSideAnchor`, `\runin{}`, `\keyword{}`(chuẩn bị), list `igcbullet`, `\igcbr`.

### 7. Prompt
> Đầu vào: code M1–M2, Blueprint 3B §6.C, §7. Chỉ tạo: `igcse-body.sty`, `igcse-lists.sty`, `igcse-sidenotes.sty`, `igcse-counters.sty`, `data/ack-data.tex`, `tests/test-m3-intro.tex`. Không dùng `\marginpar`/`marginnote`. Xuất đầy đủ code và log.

---

## MILESTONE 4 — Frontmatter: Mục lục, Unit, Chapter, Backmatter

### 1. Phạm vi
`igcse-frontmatter.sty`, `data/toc-data.tex`, `tests/test-m4-toc.tex`. ID: **GEO-03, 04, 05**; **CMP-03…10**; **RUL-UNIT**; TYP-TTL/FRONT/UNIT/CHAP/SEC/BM/BMSUB/SUP; BR-01…09, 06, 07.

### 2. Tiên quyết: M1–M3.

### 3. Checklist
- Dữ liệu TOC **tường minh** (ADR-20): 24 chapter/108 mục, số mục 7,5,6,3,6,4,3,5,3,2,4,5,5,8,8,1,3,6,5,2,7,3,5,2; ngắt dòng cưỡng bức `\igcbr`; cột gán tay; Unit 3: chapter 11 tách 11.2 | 11.3.
- Layout: lề trái +75 pt (128.98 R / 122.83 V; iii/v), mép phải 589.60/583.90; bước cột 237.64, cột phải 366.61 (R) / 360.47 (V); hanging 21.0 (ch 1–9), 26.0 (≥10), "Chapter N:␣␣" hai dấu cách; trang iii leading 11, iv 12; khoảng 16.67/20.2/24.09/18.61/13.83; "Contents" baseline 120.49.
- RUL-UNIT 2.0 pt tâm = baseline nhãn −1.0, bắt đầu x_phải_nhãn +5.08.
- Trang v: backmatter 16.67/12.0; "4–6" Dax-Medium giữa dòng Bold.
- `TYP-SUP`: x² Dax-Medium 5.25 nâng 2.99.
- Không dùng `\tableofcontents`: TOC là dữ liệu tĩnh theo mẫu (hoặc sinh từ `.toc` nếu sau này cần: ngoài phạm vi).

### 4. Cạm bẫy
- Ký tự U+2019, U+2013, ligature trong dữ liệu; lưu UTF-8.
- Không cho `multicol` cân bằng; hai `\parbox` cố định chiều cao.
- Sai lệch vi mô (3B §8): **không mô phỏng**.

### 5. Stress-Test
- Ca 1: 3 trang iii–v khớp toạ độ.
- Ca 2: đổi dữ liệu: chapter 12 chữ số (ch ≥ 10) hanging 26.0; tiêu đề 3 dòng.
- Ca 3: thêm Unit 7 giả → cảnh báo (BR-03: 6 Unit).
- Log: 0 errors, 0 overfull > 0.3 pt.

### 6. Snapshot
`\igcTOC`, `\igcFrontTitle{…}`, `\igcUnitBlock{n}{…}`, `\igcChapLine`, `\igcSecLine`, data keys.

### 7. Prompt
> Đầu vào: M1–M3, `toc.txt` (dữ liệu gốc). Chỉ tạo `igcse-frontmatter.sty`, `data/toc-data.tex`, `tests/test-m4-toc.tex`. Dữ liệu TOC khai báo tường minh; ghi lại mọi ngắt dòng cưỡng bức. Xuất đầy đủ.

---

## MILESTONE 5 — Mở đầu chương, Tiêu đề mục, Key words, Learn box, Extended

### 1. Phạm vi
`igcse-headings.sty`, `igcse-boxes.sty` (phần CMP-24/25), `igcse-figures.sty` (phần CMP-26), `tests/test-m5-chapter.tex`. ID: **GEO-09**; **CMP-21, 22, 23, 24, 25, 26, 27, 28, 29**; ART-SH; RUL-EXT; BR-19, 20; TYP-NUM/CHT/KWH/LRH/KWI/CAP/KEY/EXT/SEC1/SECN/SEC2/SEC3.

### 2. Tiên quyết: M1–M4 (và gen header màu chương).

### 3. Checklist
- **Chapter opener:** header cao tông chương; số chương `TYP-NUM` (outline đen 2.0 → tô trắng; LuaLaTeX `\textpdfrender`) x = sidebar +35.09 (88.95 R / 83.28 V), baseline 173.50; tiêu đề Dax-Medium 45.36/47.0, baselines 175.58/222.58, x cột chính; ngắt dòng tham lam (có `\igcbr`).
- **Key words (CMP-24):** x 48.19 (V)/53.86 (R) rộng 136.23; thanh 19.88 (y 199.28→219.16) COL18/20 chỉ bo góc trên-phải 8.5; tiêu đề Formata-Bold 11 trắng baseline +13.55, lệch −3.3; thân COL19/21 không bóng; mục bullet +8.50, chữ +19.84, baseline đầu +12.63, pitch 13.83, đáy +13.5.
- **Learn box (CMP-25):** rộng 132.39; bóng cứng COL24 (+3.68,+3.68); gradient COL22→COL23; tiêu đề `TYP-LRH` (Medium mặc định, ADR-07); baseline đầu 17.36; dòng 2 → mục 16.67; pitch 13.83; đáy 8.4–8.5.
- **Hình+bóng+chú thích (CMP-26):** đỉnh hình 251.85; canh giữa cột chính (p.1); bóng ART-SH tỏa 12 pt phải/dưới (+0.90); chú thích Minion Bold 8.5/11 cách đáy hình ≈ 21.70/19.58.
- **Extended (CMP-27):** nhãn dọc x 38.02, ngoặc x 39.88 cánh 20.08, chân 5.53/5.10, dải COL26 x 54.40→174.49.
- **Sections:** L1 (Dax-Bold 14.5 + số Formata-BoldCondensed 18 canh phải 184.2/189.9, +1.0, dòng đầu +17.71), L2 (Dax-Medium 12.5 COL29), L3 và Living maths (Dax-MediumItalic 11 COL29); khoảng trước 36.4/28–33 (ADR-22).
- Đoạn mở đầu chương (parskip 5.67), baseline 668.77/619.75; baseline cuối 716.77.

### 4. Cạm bẫy
- Outline số chương: cần màu trắng phủ chính xác, tránh viền đen dày hơn 1.0 pt.
- Gradient TikZ shading bị tách khi ghi PDF; dùng `shading` + clip.
- Bo góc một góc: path riêng, không `tcolorbox arc` toàn bộ.
- Tiêu đề chương dài → 3 dòng: kiểm hình tụt.

### 5. Stress-Test
- Ca 1: p.1 và p.22 (ch.1 teal R, ch.2 tím V + Extended); audit toạ độ GEO-09.
- Ca 2: tiêu đề chương 3 dòng + 13 từ khoá Key words → thân 411.14; hộp learn 287 pt.
- Ca 3: số chương 10 (hai chữ số) — theo ADR-08.
- Log: 0 errors, 0 overfull; shading không cảnh báo.

### 6. Snapshot
`chapteropener` (env), `\keywords`, `\learnbox`, `\chapterfigure`, `\extendedmark`, `\section`/`\subsection`/`\subsubsection`, `\livingmaths`.

### 7. Prompt
> Đầu vào: M1–M4, Blueprint 3B §6.D–E (CMP-21…29). Chỉ tạo `igcse-headings.sty`, `igcse-boxes.sty` (CMP-24/25), `igcse-figures.sty` (CMP-26), test. Xuất đầy đủ.

---

## MILESTONE 6 — Nội dung chương: Exercise, Worked example, Bảng, Hộp số, Phím

### 1. Phạm vi
Hoàn thiện `igcse-boxes.sty` (CMP-32, 33, 40), `igcse-lists.sty` (CMP-31), `igcse-headings.sty` (CMP-30), `igcse-counters.sty`, `igcse-math.sty` (phím máy tính — phần hiển thị), `tests/test-m6-content.tex`. ID: **CMP-30, 31, 32, 33, 38, 40**; ART-SHW; RUL-TBL, RUL-WE; BR-21, 22, 23, 25; TYP-EXH/QN/SUB/WET/WEQ/WEA.

### 2. Tiên quyết: M1–M5.

### 3. Checklist
- **Exercise heading (CMP-30):** canh phải 184.3/189.9, baseline = câu hỏi 1; hộp lề tiếp theo bị đẩy xuống.
- **Câu hỏi (CMP-31):** `enumerate` 2 cấp; số Formata-Medium 10 COL08 x 198.4/204.1 (không Bold); chữ câu hỏi x 212.55 (V); nhãn (a) MinionPro-Bold 10 x 212.55; nội dung mục con sau nhãn: 229.5 (Es); xếp ngang theo tab 2–5 cột (p.2: 212.5/305/396); nhịp: stem→hàng 18.0, hàng↔hàng 12.0, câu hỏi 23.66.
- **WE (CMP-32):** theo 3B §6.E: hộp fill COL27 viền 0.5 COL28; tab 142.58×19.88 COL28 bo góc trên-phải 8.5 chạm đỉnh hộp; tiêu đề Dax-Bold 12.5 trắng +9.25, baseline đáy tab −5.45; đề bài Formata-Medium 9 baseline +15.9; ô trắng cách đỉnh 38.9; cột nhãn +11.59; ô trái 158.75 / phải 331.80 cách 3.0 (COL27); giữa hàng 7.13; đáy 12.25; cao ô = 12.0n + 3.1; bóng ART-SHW ≈4; khoảng giữa hai hộp 36.0; không ngắt trang; 4 biến thể (1 hàng, nhiều hàng nhãn, ô cây thừa số, ô phím).
- **Bảng định nghĩa (CMP-33):** cột 95.40/192.95/96.64; hàng tiêu đề 18.27 COL30 Minion Bold 10 giữa; hàng thân 41.77/29.77/29.77/30.0/30.27; viền 0.5 COL08; từ khoá Bold COL25.
- **Hộp số (CMP-40):** 332.6×20.5, viền 0.5 đen.
- **Phím máy tính (CMP-38):** TikZ ô bo nhẹ gradient xanh-tím, Formata 8–9; (WL-26).
- **Counters:** `exercise` = chapter.N tuần tự; `workedexample` không reset; hiển thị "Exercise 1.7", "Worked example 7".

### 4. Cạm bẫy
- Hộp WE chiều cao biến thiên: tính chiều cao ô từ số dòng; dùng `\vbox` đo trước vẽ nền.
- Tab bo một góc chồng viền: vẽ viền sau cùng.
- Cột chia tab: dùng `\hskip` đặt tuyệt đối thay `tabular` để khớp x.
- Đếm `exercise` lệch khi chèn hộp lề: không gắn counter vào hộp lề.

### 5. Stress-Test
- Ca 1: dựng lại p.2 (bảng + Exercise 1.1), p.4 (WE1, WE2, Exercise 1.3/1.4), p.5 (WE 3).
- Ca 2: WE với 5 dòng giải thích, WE có ô cây (WE5), WE nằm sát đáy trang → đẩy sang trang sau (không ngắt).
- Ca 3: Exercise có 12 câu hỏi nhãn (a)…(o) xếp 5 cột; câu số 10+.
- Log: 0 errors, ≤ 3 overfull < 1 pt.

### 6. Snapshot
`workedexample`, `\wecell`, `exercise`, `\definitiontable`, `\numberbox`, `\calckey`, counters `igcExercise`, `igcWE`.

### 7. Prompt
> Đầu vào: M1–M5, 3B §6.E, Phần 4 delta. Chỉ sửa/tạo các file liệt kê. Không đổi API M5. Xuất đầy đủ code + test.

---

## MILESTONE 7 — Toán, Hình, Cuối chương, Tích hợp & Kiểm thử toàn cục

### 1. Phạm vi
`igcse-math.sty` (còn lại), `igcse-figures.sty` (CMP-37, 39, 42), `igcse-endchapter.sty`, `igcsemath.cls` (hoàn thiện), `tests/sample-full.tex`, `tests/test-m7-*.tex`. ID: **GEO-11, 12**; **CMP-37, 39, 41, 42, 44, 45, 46, 47, 48**; ART-SH2; TYP-MATH/FIG/SUMH/SUMB/QN2/MARK/SRC; BR-27…30; COL-33.

### 2. Tiên quyết: M1–M6.

### 3. Checklist
- **Toán (CMP-41, ADR-05/26):** chữ + SymbolStd cho − × ÷ =; chỉ số 58%; phân số inline Minion 5.78; phân số lớn Formata 8 + gạch 0.5; căn: gạch ngang vector + √ (MT-Extra hoặc Minion).
- **Hình/đồ thị (CMP-37/42):** chú thích Minion Bold 8.5 cách ≈13; vector sàng (lưới 10×10, đường cong), đồ thị nhiệt độ, log (Times 9/12).
- **BODMAS (CMP-39):** chữ cái đầu Times 24 màu riêng (WL-27), phần còn lại 18.
- **Summary (CMP-44, GEO-11):** x 48.19/343.19; "Summary" b 89.71 COL08; tiêu đề cột Minion Bold 11 (112.21/118.61 + `\vspace` 6.4); bullet; trang verso; header thấp, ART-C, rule.
- **Exam (CMP-45…47, GEO-12):** nền COL33 + bảng trắng 535.75×652.46 tại (53.86,78.88), bóng ART-SH2; tiêu đề Dax-Bold 24 COL08 b 106.30 x 85.0; Dax-Medium 12.5 COL29; số Minion Bold 10 x 87.9; chữ 104.9; mục con 121.9; "[n]" x1 575.4; nguồn Minion Italic 8 x1 575.5; nhịp 18/12/19/27/20.5; style `exam`.
- **Tích hợp:** `\chapter` end → `\clearpage` (BR-27); `hyperref` khi `links`; `sample-full.tex` dựng toàn bộ trang mẫu.

### 4. Cạm bẫy
- Phân số bị che ở Exam Q2(b): **không tái tạo**.
- Overfull ở đồ thị TikZ có nhiều đường → dùng `\pgfplotsset`-free; tách thành hai node.
- Exam tràn trang (ADR-16): cảnh báo.
- Cỡ PDF lớn do raster/ART-SH2.

### 5. Stress-Test
- Ca 1: `sample-full.tex` toàn bộ (iii–viii, 1–18, 20–22): `audit.py` 0 sai lệch EXACT > 0.1 pt.
- Ca 2: Exam với 20 câu (tràn) → thông báo ADR-16; Summary 25 mục không cân.
- Ca 3: chương 12 (màu chu kỳ, số 2 chữ số): kiểm sanity theo quy tắc, không so mẫu.
- Log: 0 errors, ≤ 5 overfull < 1 pt toàn tài liệu; 0 font fallback; PDF/A không yêu cầu.

### 6. Snapshot cuối
Toàn bộ API Phần II.3 ổn định (v1.0).

### 7. Prompt
> Đầu vào: toàn bộ code M1–M6 + tests. Chỉ tạo/sửa các file liệt kê ở M7. Sau đó chạy `audit.py` mô phỏng và báo cáo sai lệch từng trang.

---

# PHẦN IV: MA TRẬN KIỂM THỬ TÍCH HỢP & ĐỐI CHIẾU THỊ GIÁC

**Checklist 1-1 (PDF dựng lại vs PDF mẫu)**
| Lớp | Cách kiểm |
|---|---|
| Khổ/lề/khung | `pdfinfo`; `audit.py` x0/x1 khung và đáy 731.34 |
| Nhịp dòng | baseline từng khối (3A §1.5) |
| Màu | CMYK toán tử PDF (33 màu + tint) |
| Header/footer | y 758.26; nhãn/folio R/V; ART-C |
| Running header | b 45.91, x R/V |
| Tiêu đề | độ rộng oracle; baseline |
| Bộ đếm | Exercise 1.1…1.16; WE 1…13 |
| Hộp/viền/bo góc | rect/path toạ độ; bán kính |
| Bảng/hình/toán | toạ độ ô; ký hiệu |
| In vs màn hình | `proof` (không raster) vs đầy đủ; bleed |
| Thị giác | `compare.py` 110 dpi: sai khác ≤ ngưỡng ở khung chữ; vùng raster được loại |

**Definition of Done**
1. `sample-full.tex` biên dịch 0 errors; ≤ 5 overfull < 1 pt; không font fallback.
2. `audit.py`: 100% mục `[EXACT]` ≤ 0.1 pt; `[ESTIMATED]` ≤ 0.5 pt; màu CMYK đúng.
3. Các sai lệch vi mô (3B §8) **không** hiện diện.
4. Mỗi ID trong I.1 có test truy vết (tên test trong `reference.json`).
5. README liệt kê API, options, giới hạn đã biết (ADR chưa mở).

---

# PHẦN V: XÁC NHẬN NHANH (≈30 giây)

Trả lời theo mẫu `1A 2B …` (mặc định đánh dấu ★):
1. **ADR-03 (raster dựng lại):** A★ chấp nhận tương đương thị giác (tông ±6 ΔE, mask đúng); B yêu cầu mẫu hoạ tiết gần nét hơn (tốn thêm 1 vòng tinh chỉnh).
2. **ADR-05 (glyph toán):** A★ dùng SymbolStd/Symbol/MT-Extra nếu có, ngược lại fallback Minion + TikZ; B bắt buộc đúng 100% (cần bạn cung cấp các font đó).
3. **ADR-08 (chương 3–4, 2 chữ số):** A★ chu kỳ COL-08..11, số chương căn trái; B bạn cung cấp trang mẫu chương 3/10 trước khi code M5.
4. **ADR-15 (nền Exam):** A★ dùng COL-33 cho mọi chương; B bạn cung cấp mẫu chương 2.
5. **ADR-16 (Exam nhiều trang):** A★ một trang, cảnh báo khi tràn; B bạn cung cấp trang mẫu nhiều trang.
6. **ADR-26 (toán):** A★ toán là chữ văn bản (Minion + SymbolStd) vì mẫu chỉ có inline; B cần chế độ toán đầy đủ (`unicode-math`).
Ngoài ra: **đường dẫn font** (ADR-02) cần bạn cung cấp trước M1.

---

# PHẦN VI: PHỤ LỤC (KIỂM TOÁN CUỐI & RỦI RO)

**Tự kiểm duyệt**
- Mọi ID: GEO-01…12, COL-01…36, TYP (52 mã), RUL-7, ART-8, CMP-01…48, BR-01…30, C-1…5, K-1…15, WL còn mở đều có trong Phần I.1/ADR.
- Nạp gói: `hyperref` cuối, `xcolor` một lần, `fontspec`/`unicode-math` trước geometry, cấm `titlesec`/`fancyhdr`/`eso-pic`.
- Mỗi Milestone có đủ 7 tiểu mục, test ≥ 3 ca, prompt copy-paste.
- Phần V gọn trong một tin nhắn.

**Rủi ro tích luỹ**
| Rủi ro | Giảm thiểu |
|---|---|
| Spirograph không giống nét | ADR-03, tiêu chí tương đương |
| Font tên khác | `\igcFontProbe` |
| Overfull do tắt hyphenation | chấp nhận, chỉ ghi nhận < 1 pt |
| Sai lệch 5.67 recto/verso | `debuggrid` + `audit.py` |
| Hộp lề đè | hàng đợi (ADR-11) |
| AI cắt xén code | giới hạn dòng, một file/ID rõ |

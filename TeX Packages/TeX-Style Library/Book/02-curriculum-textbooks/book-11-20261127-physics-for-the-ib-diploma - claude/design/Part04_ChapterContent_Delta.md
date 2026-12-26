# PHẦN 4/N: Chapter content · Delta trên SCL v3 → SCL v4 (chế độ DELTA)

**Cơ sở đo**
- 28 trang. Ảnh 1569×2032 px; `bp = px × 0.39006` (CAL-A, vẫn là giả thuyết).
- **File "content 1":** trang sách 2–18 (Chapter 1, xanh lá), trùng từng byte với PDF 11–27 của sách đầy đủ.
- **File "content 2":** trang sách 109–119 (Chapter 3, xanh mòng két), trùng PDF 118–128.
- Số trang **chẵn là verso, lẻ là recto**. Cột chữ: recto 391→1403, verso 424→1436.
- Hai file không mã hoá (`pdfinfo`: `Encrypted: no`). Công cụ đọc PDF báo nhầm là có mật khẩu, nên phân tích đi từ ảnh trang trích bằng PyMuPDF.

---

## A. Giải mã Watchlist

| WL | Trạng thái | Kết quả |
|---|---|---|
| WL-01 Khổ in | [OPEN] | Không có dữ liệu mới. |
| WL-02 Font | [OPEN] | Tên font chưa rõ. Thêm: H4 serif đậm, toán serif và toán sans. |
| WL-03 `\textheight`, lề dưới, footer | **[RESOLVED]** | Không footer (28/28). Đỉnh chữ ở y = 180–181; nét thấp nhất trang thường ≤ 1924. Đáy không ép bằng (raggedbottom). |
| WL-05 Bleed | [OPEN] | Ảnh và hộp trong thân không tràn lề. |
| WL-07 Tiêu đề 2 dòng | **[RESOLVED]** (H2, H3, phụ đề, tiêu đề NoS) | Xem VR-38. Tiêu đề chương và tên mục 2 dòng chuyển sang WL-28. |
| WL-08 Header thân chương | **[RESOLVED]** | CMP-11. |
| WL-14 Hộp, bộ đếm | **[RESOLVED]** (cấu tạo, bộ đếm) | CMP-28..32. Ngắt trang chuyển sang WL-32. |
| WL-15 Công thức | **[RESOLVED]** (bố cục) | CMP-32, CMP-34. Tên font toán thuộc WL-02. |
| WL-16 Hình, bảng, caption | **[RESOLVED]** | CMP-26, 27, 35. |
| WL-18 Câu hỏi thi, đáp án | [OPEN] | |
| WL-19 Backmatter | [OPEN] | |
| WL-20 Appendix | [OPEN] | |
| WL-22 Danh sách số, cấp 2 | **[RESOLVED]** (trong hộp) | 3 cấp `1 / a / i` (CMP-29). Thân bài ngoài hộp không có danh sách số trong mẫu. |
| WL-24 Cột lề verso, icon | **[RESOLVED]** | Vật thể lề dịch theo khối trang, vẫn ở bên trái. Xem CMP-20/21/37. |
| WL-27 Màu cố định ở chương khác | [OPEN] (chỉ còn Essential Ideas) | NoS, thuật ngữ, bảng, caption, dải công thức **giữ màu cố định** ở Ch 3. Ô H2 thì đổi (CF-10). |
| WL-28 Openright, trang đệm, mở chương verso, số chương 2 chữ số | [OPEN] | Không có trang mở mới. |
| WL-29 Dấu hiệu AHL | [OPEN] | Ch 1 và Ch 3 đều là Core. |
| WL-30 Bảng ngắt trang, bảng hẹp, caption dài | [OPEN] (chỉ còn ngắt trang) | Bảng hẹp, bảng đôi và caption dài đã giải quyết. |
| WL-31 Mục s ↔ ý thứ s | **[RESOLVED]** | 1.1, 1.2, 1.3 khớp ý 1, 2, 3 (nội dung). Câu chữ không trùng tuyệt đối (CF-15). |

---

## B. Nhật ký Delta

## §1. Geometry và nhịp dọc

### [PROMOTED] PAGE-04: lề dọc trang thân
| Mốc | px | bp |
|---|---|---|
| Đỉnh chữ đầu trang | 180–181 | 70.4 |
| Baseline thân đầu trang (đo trên p8, p115) | 200 | 78.0 |
| Baseline thân thấp nhất quan sát | 1912–1913 | 746 |
| Nét thấp nhất trang thường | 1924 | 750.5 |
| Nét thấp nhất trang mở chương (Phần 3) | 1946 | 759 |

- **Đề xuất `[ESTIMATED]`:** `top=67.3bp` (với `\topskip=10.7bp`), `\textheight≈679bp`, suy ra `bottom≈46bp`, kèm `\raggedbottom`.
- Trang mở chương cần `\enlargethispage{9bp}` (CF-17).
- Thay giá trị `top=66bp, bottom=55bp` của Phần 2.

### [PROMOTED] VR-17..19 trong thân chương → EXACT
Đoạn → item đầu 38; item → item 38–39; item 2 dòng → item kế 70 (= 31+39); item cuối → đoạn 46.

### [NEW] Nhịp mới (px)
| ID | Chuyển tiếp | px | Quy tắc bp | Trạng thái |
|---|---|---|---|---|
| VR-33 | Công thức hiển thị không nền: trên, giữa các công thức, dưới | pitch 53–54 | 12 + **9** | EXACT px |
| VR-34a | Dải công thức: đỉnh dải = baseline trước + 29.5; baseline sau = đáy dải + 53 | 29.5 / 53 | | EXACT (3 mẫu, p11) |
| VR-34b | Dải định nghĩa nhiều dòng: đỉnh = baseline trước + 23; baseline sau = đáy + 47 | 23 / 47 | | ESTIMATED (1 mẫu) |
| VR-35 | H4: trước; sau | 53; 38–39 | 12+9; 12+3. H4 → danh sách = 46 (12+3+3) | EXACT px |
| VR-36 | Hộp: baseline trước → đỉnh hộp; đáy hộp → baseline sau | 36–52; 50–54 | trước 14–20; sau ≈20 | ESTIMATED (không cố định) |
| VR-36b | Worked example → hộp câu hỏi liền sau | 32 | 12.5 | EXACT (1 mẫu) |
| VR-37 | Đáy hộp → baseline tiêu đề mục mới giữa trang (p6) | 116 | 45 | EXACT (1 mẫu) |
| VR-38 | Leading tiêu đề ngắt dòng: H2 41; H3 42; phụ đề mục 34; tiêu đề NoS 31 | | 16; 16.4; 13.3; 12 | EXACT px |
| VR-39 | Trong hộp, giữa đoạn hoặc câu: sans 26 → 41; serif 31 → 46 | +15 | **+6** | EXACT px |

**Canh thụt khi ngắt dòng `[EXACT]`:** H2 treo tại gốc chữ (+17.4 bp). H3, phụ đề mục và tiêu đề NoS về mép trái cột.

**[REFINED] Quy tắc không thụt đầu dòng** (CMP-15): không thụt sau tiêu đề, danh sách, **công thức, dải nền, hộp và hình**.

## §2.1 Màu

Pixel lõi, sai số ±3. Cột "Công thức xcolor" là màu tính ra, đã đối chiếu với số đo (lệch ≤ 4 đơn vị mỗi kênh).

| Thẻ | ID | HEX | Công thức xcolor | Vai trò |
|---|---|---|---|---|
| [NEW] | COL-18 | #EE750C | — | Tiêu đề và phụ đề ToK |
| [NEW] | COL-19 | #FFFBC1 | — | Nền ToK |
| [NEW] | COL-20 | #9E007D | — | Nhãn, tiêu đề, số câu của hộp chuyên đề |
| [NEW] | COL-21 | #EEDDED / #EFDEEE | ≈ `COL-20!14!white` | Nền hộp chuyên đề |
| [NEW] | COL-22 | #D2E7BE | ≈ `COL-03!30!white` | Dải công thức/định nghĩa. **Cố định**, giống nhau ở Ch 3 |
| [NEW] | COL-23 | #774E9C | — | Icon bàn tay |
| [NEW] | COL-24 | #222282 | — | Khung, nhãn, số câu của Worked example |
| [NEW] | COL-25 | #D2D0E8 | ≈ `COL-24!20!white` | Nền lời giải |
| [NEW] | COL-26 | #D5EFFC | ≈ `COL-11!16!white` | Nền hộp câu hỏi |
| [NEW] | COL-27 | #8EC2E7 | — | Rule trên/dưới hộp câu hỏi (nét mảnh nên HEX chỉ gần đúng) |

### [CONFLICT] CF-10 · Màu ô vuông H2 (COL-17)
- **Ch 1:** ô tint #93C975, trong khi bullet dùng màu chương đậm #67B52D.
- **Ch 3:** ô và bullet **cùng** màu đặc #009DB0.
- **Nguyên nhân:** có thể bảng màu của từng chương định nghĩa riêng "màu ô H2" `[HYPOTHESIS]`. Công thức tint "70% của màu chương" ở Phần 3 **không còn là quy tắc chung**.
- **Quy tắc:** khai báo tham số `ibChSquare` cho từng chương. Ch 1 = COL-17, Ch 3 = COL-05. Chương khác mặc định lấy màu đặc, chờ kiểm (WL-34).

### [CONFLICT] CF-11 · Màu thuật ngữ khoá trên nền dải
- Trên nền trắng: #0084D5 / #0A88D6 (COL-16).
- Trong dải COL-22: #06A2E8 – #0AA3E8, tức gần COL-11.
- **Nguyên nhân:** hai swatch khác nhau, hoặc khác cách phối màu in trên nền `[HYPOTHESIS]`.
- **Quy tắc:** `\ibkey` trong môi trường dải tự chuyển sang COL-11.

### [PROMOTED] Phân nhóm màu (GR-15: ESTIMATED → EXACT với 2 chương)
| Theo chương (RULE-COLOR) | Cố định |
|---|---|
| Rule header, folio, tiêu đề mục, bullet thân bài, ô H2 (có biến thể CF-10) | Thuật ngữ, NoS, bảng (cyan), caption (đỏ), dải công thức, Worked example, câu hỏi, ToK, hộp chuyên đề, icon |

## §2.2 Chữ
Cỡ là cỡ font thay thế (SSP / EBG), `[ESTIMATED]`.

| Thẻ | ID | Thông số (bp) | Dùng cho |
|---|---|---|---|
| [NEW] | TYP-BOX | SSP Regular **8.4 / 10** (đo 21.5 px; leading 26 px) | Câu hỏi, Worked example, ToK. TYP-TAB-BODY thành bí danh |
| [NEW] | TYP-BOX-IT | Italic cùng cỡ | Phần dẫn của ToK |
| [NEW] | TYP-WE-LABEL | SSP Bold ≈10.4, trắng (cap 18 px) | "Worked example" |
| [NEW] | TYP-TOK-TITLE | SSP Bold ≈11.2, COL-18 (cap 20 px) | "ToK Link" |
| [NEW] | TYP-TOK-SUB | SSP Bold, cỡ TYP-BOX, COL-18 | Chủ đề ToK |
| [NEW] | TYP-PANEL-LABEL | SSP Bold ≈10 / 10, trắng, canh giữa | "Additional Perspectives", "Utilizations" |
| [NEW] | TYP-PANEL-TITLE | SSP Regular ≈14, COL-20 | Tiêu đề hộp chuyên đề. Thân hộp dùng TYP-BODY |
| [NEW] | TYP-H4 | **Serif đậm** (EBG SemiBold) **11.4** / 12, đen | Cấp L4 |
| [NEW] | TYP-MATH | Toán serif lớp Garamond. Biến *italic*, số đứng, Δ đứng; vector **đậm đứng** (**P**, **Q**, **A**) | Thân bài |
| [NEW] | TYP-MATH-BOX | Toán sans, biến *italic* | Trong hộp, bảng |
| [PROMOTED] | TYP-HDR | SSP Light Italic 10.9 (rộng đo 361 px) | Header chương. ESTIMATED, 2 ngữ cảnh |
| [PROMOTED] | TYP-BODY | Leading 31 px trên mọi trang. Mép phải so le | EXACT (nhịp, canh lề) |

**Gợi ý toán `[HYPOTHESIS]`:** `unicode-math` với `Garamond-Math.otf` (có trong TeX Live trên máy này). Chưa dựng thử so khớp chữ.

## §2.3 Hình học

### [CONFLICT] CF-14 · Độ dày rule header (GEO-01)
- **Phần 1:** 6 px (2.34 bp), tính theo hộp bao gồm cả pixel khử răng cưa.
- **Đo theo độ phủ:** Ch 1 = 5.09, Ch 3 = 5.25, Intro = 5.17, TOC = 5.62 px.
- **Nguyên nhân:** khác phương pháp đo.
- **Quy tắc:** GEO-01 = **5.2 px = 2.0 bp**, y = 137.3→142.5. Bằng GEO-09. Thanh móc NoS đo được 5.09–5.14 px, nên GEO-06 cũng là 2.0 bp.

| Thẻ | ID | Thông số |
|---|---|---|
| [NEW] | GEO-11 | Khung Worked example: 2.6 px (**1.0 bp**), COL-24, góc vuông |
| [NEW] | GEO-12 | Rule hộp câu hỏi: ≈1.3 px (**0.5 bp**), chỉ trên và dưới |
| [REFINED] | GEO-10 | Dùng cho mọi bảng ở cả hai chương |

## §3.2 Header chạy

### [REFINED] CMP-11 · Header thân chương (`[EXACT]`, 28/28)
| | Verso | Recto |
|---|---|---|
| Rule (màu chương, GEO-01) | x 165.5→1436 | x 132→1403 |
| Chữ (TYP-HDR, đen, baseline 130) | `<số chương> <tên chương>`, mực từ x = 170 | `<C.s> <tên mục>`, kết thúc tại 1402 |
| Folio (đậm, **màu chương**) | mép mực trái 107–109 | mép mực phải 1458–1461 |

- Folio neo theo mép ngoài với 1, 2 và 3 chữ số.
- Không có chữ "Chapter". Giữa số chương và tên có khe ≈12 px.
- Mục 1.2 bắt đầu giữa trang 6 (verso), và từ recto trang 7 header mang tên nó. Mẫu **không có** recto nào mở mục mới giữa trang, nên chưa phân biệt được header lấy mục ở đầu trang hay mục đầu tiên bắt đầu trong trang `[HYPOTHESIS]`. Đề xuất dùng `\rightmark` mặc định.
- Trang chỉ có hình hoặc trang cuối chương ngắn (p18) vẫn giữ header.
- **[PROMOTED]** Verso FM chỉ có folio là **ngoại lệ của FM**. Verso thân chương **có** chữ chạy.
- **LaTeX:** `\chaptermark` → `\thechapter\ #1`; `\sectionmark` → `\thesection\ #1`; mark chỉ nhận tên ngắn, không kèm essential idea; `\fancyhead[LE]`, `\fancyhead[RO]`; folio đặt như CMP-13; `\fancyhfoffset[L]{101.4bp}`; xoá footer.

## §3.4 Tiêu đề

- **[PROMOTED] CMP-24:** mục mới **không sang trang**. Nó nằm giữa trang (p6) hoặc đầu trang (p15). Leading phụ đề 34 px ở 3/3 mẫu.

### [CONFLICT] CF-15 · Phụ đề mục không theo một quy tắc chữ
- 1.1 và 1.2 viết thường chữ đầu; **1.3 viết hoa** ("– Some quantities…").
- 1.2 viết "because of the", còn Essential Ideas viết "due to the".
- **Nguyên nhân:** lỗi biên tập `[ESTIMATED]`.
- **Quy tắc:** `idea` ở CMP-24 là **tham số văn bản tự do, nhập riêng**, không sinh tự động từ CMP-23. Sửa gợi ý "nhập một lần" ở Phần 3.

### [NEW] CMP-33 · H4 serif
- **Mẫu:** "Rules for uncertainties in calculations"; "Graphical method"; "Trigonometric method"; "Using computer spreadsheets…"; "Exchanges of thermal energy".
- **Cấu tạo:** TYP-H4, thụt 0, không ô vuông, không số.
- **Hành vi:** VR-35; đoạn sau không thụt.
- **LaTeX:** macro `\ibsubsubhead` theo mẫu `\ibHead` (VR cộng dồn).

## §3.10 Danh sách

### [REFINED] CMP-16
- Ô 15 px mang **màu chương** (Ch 1 #67B52D; Ch 3 #009DB0). Ở FM là xám.
- Item là mảnh câu thì viết thường và không dấu câu; chỉ item cuối có dấu chấm.
- Danh sách trong cột hẹp hoạt động như thường.

## §3.5 và §3.6 Khối nội dung
Toạ độ là px; "L" là mép trái cột chữ (391 recto, 424 verso), "R" = L + 1012.

### [NEW] CMP-28 · Worked example
- **Cấu tạo:**
  - Khung GEO-11, phủ từ L đến R (lệch ≤ ±3 px giữa các mẫu).
  - Nhãn nền COL-24 gắn **góc trên trái trong khung**: cao 40 px (15.6 bp), rộng ≈222 px (86.6 bp), chữ cách mép trái khung ≈9 px.
  - Đề bài trên nền trắng, TYP-BOX. Số đậm COL-24 ở L+9, chữ ở L+42 (**16.4 bp**). Ý `a, b, c` có chữ đậm COL-24 thẳng cột với chữ đề.
  - **Panel lời giải** COL-25, không viền: thụt trái và phải ≈15–18 px (6–7 bp). Đáy cách khung 8–13 px.
- **Đánh số:** số trần, **reset theo chương** `[EXACT]` (Ch 1: 1–6; Ch 3: 1–3). Tham chiếu: `Worked example 1`.
- **Hành vi:**
  - Một hộp chứa một ví dụ.
  - Đề và lời giải có thể chứa công thức canh trái, thụt ≈43 px.
  - **Biến thể có hình (p18):** panel chỉ chiếm nửa trái (x = 442→888), hình và caption ở nửa phải; ô caption mang COL-24.
  - Không mẫu nào ngắt trang (WL-32).
- **LaTeX:** `tcolorbox` (`enhanced, sharp corners, boxrule=1bp`); nhãn là `overlay` ở `frame.north west`; phần dưới `\tcblower` đặt trong một `tcolorbox` lồng nền COL-25. Bộ đếm `ibexample[chapter]`, hiển thị `\arabic`.

### [NEW] CMP-29 · Hộp câu hỏi tự đánh giá (không có nhãn tiêu đề)
- **Cấu tạo:** nền COL-26 từ L đến R; GEO-12 trên và dưới; **không viền bên, không tiêu đề**.

| Cấp | Nhãn | Vị trí nhãn | Gốc chữ |
|---|---|---|---|
| 1 | số đậm COL-11, **canh phải** theo hộp số (1 và 2 chữ số) | mép phải ≈ L+26; số 2 chữ số bắt đầu ở L+9 | L+42 (16.4 bp) |
| 2 | `a b c` đậm COL-11 | L+41 | L+63 (24.6 bp) |
| 3 | `i ii` đậm COL-11 | gốc chữ cấp 2 | thụt thêm một bậc |

- Câu chỉ có ý con thì `a` nằm **cùng dòng** với số (p110).
- Dòng đầu: baseline cách đỉnh 29 px (11.3 bp). Dòng cuối: cách đáy ≈19 px (7.4 bp). Leading 26; giữa các câu VR-39.
- **Đánh số:** liên tục trong chương, **reset theo chương** `[EXACT]` (Ch 1: 1–8; Ch 3: 1–22). Một chương có nhiều hộp. Tham chiếu: `question 16`.
- **Hành vi:** có thể mở đầu bằng câu dẫn không số, đặt ở L+9. Có thể chứa hình và ảnh, kể cả bố cục 2 cột (p112, p117); ô caption bên trong mang **cyan**. Không mẫu nào ngắt trang.
- **LaTeX:** `tcolorbox` (`frame hidden`, `borderline north/south={0.5bp}{0pt}{ibQrule}`) và `enumitem` 3 cấp với `align=right` ở cấp 1. Bộ đếm `ibq[chapter]` cùng `resume`.

### [NEW] CMP-30 · ToK Link
- **Cấu tạo:** nền COL-19, không viền. Đệm trong 15–16 px (6 bp).

| Dòng | Style | Baseline tính từ đỉnh (px) |
|---|---|---|
| "ToK Link" | TYP-TOK-TITLE | 36 |
| Chủ đề | TYP-TOK-SUB | 69–70 |
| Dẫn đề | TYP-BOX-IT | 98–99, leading 26 |
| Thân | TYP-BOX | cách đoạn VR-39 |

  Baseline cuối cách đáy 15–16 px. Trích dẫn có tên tác giả canh phải (p7).
- **Đánh số:** không.
- **Hai bề rộng `[EXACT]`:**
  - **Hẹp:** đúng cột chữ, 1 cột (p3, p7, p18, p111).
  - **Rộng:** cả khối trang 495.8 bp, **2 cột** (p2): cột trái từ đệm 15 px, cột phải bắt đầu ở x = 816 (verso); mỗi cột ≈604 px, khe ≈32 px (12.5 bp).
- **Hành vi:** chọn bề rộng thủ công. Quy tắc chọn có thể theo độ dài nội dung `[HYPOTHESIS]`.
- **LaTeX:** `\begin{ibToK}[wide]`, dùng `multicols` hoặc `tcbraster`. Bản `wide` đẩy trái 101.4 bp.

### [NEW] CMP-31 · Hộp chuyên đề (Additional Perspectives, Utilizations)
- **Cấu tạo:** nền COL-21 phủ **cả khối trang** (recto 132.5→1403; verso 165.5→1436).
  - **Nhãn trong cột lề:** nền COL-20, x từ mép khối +14 px, rộng 218.5 px (85 bp). Cách đỉnh 15 px. Cao **60.5 px** (2 dòng) hoặc **34 px** (1 dòng).
  - Tiêu đề TYP-PANEL-TITLE tại cột chữ, baseline cách đỉnh 38 px.
  - Thân **serif** TYP-BODY. **Đoạn không thụt, cách đoạn +6 bp**, khác thân bài thường.
  - Câu hỏi serif: số màu COL-20 tại L, ý con tại L+37 (14.4 bp), chữ ý tại L+74 (28.8 bp).
- **Đánh số:** **reset theo từng hộp** `[EXACT]` (cả hai hộp mẫu bắt đầu từ 1), độc lập với CMP-29.
- **Hành vi:** hình bên trong có chữ chạy quanh (p113, p118). Hộp có thể cao gần trọn trang. Không mẫu nào ngắt trang.
- **LaTeX:** `tcolorbox` rộng 495.8 bp, `grow to left by=101.4bp`, nhãn bằng `overlay`. Chữ chạy quanh hình bên trong dùng `wrapfig2` hoặc chia `minipage` thủ công.

### [NEW] CMP-32 · Dải nhấn công thức và định nghĩa
- **Cấu tạo:** nền COL-22 từ L đến R, không viền, không nhãn.
- **Hai biến thể:**

| | Công thức / câu ngắn | Định nghĩa nhiều dòng |
|---|---|---|
| Thụt chữ từ L | **84 px = 32.8 bp** (p11, p15, p110) | **25 px = 9.8 bp** (p111, p114) |
| Đỉnh dải → baseline đầu | 29.5 px | 29 px |
| Baseline cuối → đáy | 11 px (1 dòng); 34 px (phân số) | 9 px |
| Chiều cao mẫu | 40.5 (1 dòng); 73.5 (phân số) | 69 (2 dòng) |

  Quy tắc "ngắn thì thụt 84, đoạn thì thụt 25": `[HYPOTHESIS]` (WL-35).
- **Đánh số:** **không bao giờ đánh số công thức** `[EXACT]` trong 28 trang.
- **Hành vi:** thuật ngữ bên trong theo CF-11. Khoảng ngoài theo VR-34. Đoạn sau không thụt.
- **LaTeX:** `\newtcolorbox{ibBand}` (`blanker, interior engine=standard, colback=ibEq`), tuỳ chọn `eq`/`def`.

### [NEW] CMP-34 · Công thức hiển thị không nền
- **Cấu tạo:** **canh trái, thụt đúng 36–37 px (bằng `\parindent` 14.2 bp)** `[EXACT]`, không canh giữa. Chuỗi công thức mỗi dòng một công thức, canh trái chung.
- **Đánh số:** không.
- **Hành vi:** VR-33. Chữ nối (`and`, `so that`) đứng riêng, thụt 0.
- **LaTeX:** `fleqn` với `\mathindent=14.2bp`; `\abovedisplayskip=\belowdisplayskip=9bp`, đặt cả bản `short`.

## §3.8 Hình

### [NEW] CMP-35 · Hình và 6 chế độ đặt
| Mã | Chế độ | Caption | Mẫu |
|---|---|---|---|
| M1 | Trong cột chữ | Ở lề, **đỉnh canh đỉnh hình** | 1.8, 1.9, 1.11, 1.13, 3.4, 3.12, 3.13 |
| M2 | Rộng cả khối, đơn hoặc cặp | **Dưới** từng hình | 1.2+1.3, 1.5, 1.7, 3.7+3.8, 3.10+3.11, 3.16+3.17 |
| M3 | Trong cột lề | Dưới hình, trong lề | 1.10 |
| M4 | Cột trái rộng (148→≈585) + cột chữ hẹp (627→1403; 303 bp; khe ≈16 bp) | Dưới hình | p109 |
| M5 | Nửa phải cột chữ, chữ chạy quanh | Dưới hình | 1.4, 1.6, 1.12, 1.14 |
| M6 | Trong hộp | Dưới hình hoặc ở lề; ô vuông theo màu hộp | 1.15, 3.5, 3.6, 3.9, 3.14, 3.15 |

- **Đánh số:** `Figure C.n`, reset theo chương `[EXACT]`. Hình ghép dùng nhãn **a, b** in đậm hoặc thường bằng sans ở góc trên trái (trắng khi đặt trên ảnh tối). Tham chiếu `Figure 1.10a`.
- **Hành vi:** ảnh không viền, không bo góc, không bóng. Đồ thị dùng nhãn sans ≈8 bp, trục đen có mũi tên, tên trục tung xoay 90°, lưới cyan, đường dữ liệu đỏ hoặc cyan, thanh sai số xanh lá trên nền xanh nhạt `[ESTIMATED]`. Bảng tính 1.7 là ảnh có font riêng, coi như hình.
- **LaTeX:** đặt tại chỗ (`[H]` hoặc không float). Macro riêng cho M1–M5; M4 dùng cặp `minipage` ngoài cột; M5 dùng `wrapfig2` hoặc `paracol` thủ công. Đồ thị vẽ lại bằng `pgfplots` với style `ibplot`.

### [CONFLICT] CF-12 · Sửa CMP-26 (suy luận của Phần 3 sai hai điểm)
1. **Nhãn không nằm riêng một dòng theo quy tắc.** Nhãn và mô tả là **một đoạn liền, tự ngắt dòng** trong bề rộng hẹp: "Table 1.2 Some / named derived units"; "Figure 3.4 One / hand is…". Chữ đầu mô tả không còn đủ chỗ thì mới xuống dòng ("Table 1.1 / Fundamental units").
2. **"Canh đáy" không phải mặc định.** 
- **Nguyên nhân:** Phần 3 chỉ có một mẫu, đó là bảng toàn khổ đã chiếm cột lề.
- **Quy tắc mới `[EXACT]`:**

| Đối tượng | Vị trí caption |
|---|---|
| Nằm trong cột chữ | Ở lề, **đỉnh ô vuông = đỉnh rule đầu bảng** (kiểm trên 1.2, 1.3, 1.4, 3.1, 3.2) hoặc đỉnh hình |
| Chiếm cả cột lề, ở đáy trang (Table 1.1) | Ở lề, phía trên, đáy canh 2 dòng thân cuối |
| Chiếm cả khối, còn chỗ bên dưới | Dưới đối tượng: đỉnh ô vuông cách đáy đối tượng **24–25 px (9.6 bp)** |

- **[REFINED]** CMP-26 trở thành caption chung cho bảng và hình. Leading 12 bp (31–32 px). Bề rộng ở lề ≈ x từ mép khối +16 đến +231. Ô vuông: COL-15 trong luồng chính, đổi theo màu hộp khi nằm trong hộp. Verso: x = 181.

## §3.9 Bảng

### [REFINED] CMP-27
- **Ba bề rộng:**
  - trong cột chữ, **rộng theo nội dung, canh trái** (415, 432, 491, 659 px) hoặc đủ cột (1013);
  - toàn khối (147→1403);
  - **cặp song song** 148→759 và 784→1402, khe 25 px (9.8 bp), mỗi bảng một caption dưới.
- Chữ chạy cạnh bảng hẹp: p3 có cột chữ phải bắt đầu ≈ x 886.
- Cột số: canh giữa, canh phải hoặc canh theo hàng đơn vị tuỳ bảng. Tiêu đề cột dạng `Đại lượng/đơn vị` (`Mass/kg`).
- **LaTeX:** `tabularray`, cột `Q` rộng tự nhiên; tham số `dense=compact|relaxed`.

### [CONFLICT] CF-13 · Hai mật độ hàng
| Mật độ | Pitch hàng đơn | Bảng |
|---|---|---|
| compact | **31 px = 12 bp** | 1.1, 1.2, 1.3 |
| relaxed | **36–37 px = 14.2 bp** | 1.4, 1.5, 1.6, 3.1, 3.2 |

- **Nguyên nhân:** chọn theo từng bảng, có thể để lấp trang `[HYPOTHESIS]`.
- **Quy tắc:** mặc định `relaxed`; bảng dài hoặc chật dùng `compact`. Công thức `31+26(n−1)` của Phần 3 chỉ đúng cho `compact`.

## §3.11 Cột lề

- **[PROMOTED] CMP-19:** verso x = 165→402, rộng 237 px, móc ở mép trái: EXACT. Thanh chạy qua cả hình và **tới baseline cuối của caption** (p119). Tiêu đề NoS được phép 2 dòng (p113).
- **[PROMOTED] CMP-20/21:** vật thể lề dịch 33 px theo parity và vẫn ở bên trái. Gears verso x = 324→399, recto 290/291→366. Khe tới cột chữ 25 px trên cả hai mặt: EXACT.
- **[REFINED] CF-07:** địa cầu recto lặp lại ở cả hai vị trí: mép phải 353 (p3) và 366 (p109). Giữ tham số tay.

### [NEW] CMP-37 · Icon bàn tay (trỏ tới tài nguyên website)
- **Cấu tạo:** hình tròn COL-23 đường kính 53 px (20.7 bp), bàn tay trắng kiểu con trỏ. Recto x = 306→359; đỉnh ≈ baseline − 22 px.
- **Đánh số, nhãn:** không.
- **Hành vi:** neo vào đoạn nhắc tới tài liệu trên website. Chức năng này suy từ 1 mẫu `[HYPOTHESIS]`.
- **LaTeX:** cùng `\ibMargin`.

## §3.4/§3.10 Bố cục

### [NEW] CMP-36 · Vùng 2 cột cục bộ
- M4 và M5 ở CMP-35 làm đổi bề rộng chữ **giữa trang**. H2, đoạn và dải nền đều đi theo bề rộng hẹp, rồi trở lại cột đầy (p109: từ y ≈ 1340).
- **LaTeX:** khai báo thủ công từng vùng; không tự động hoá bằng float.

## §4. Vi chi tiết

| Thẻ | ID | Chi tiết |
|---|---|---|
| [NEW] | MIC-20 | Đơn vị kép ngăn bằng **khoảng mảnh, luỹ thừa âm**: `m s⁻¹`, `kg m s⁻²`, `J kg⁻¹ K⁻¹`. Không dùng `m/s` (sách nói rõ). Số và đơn vị cách khoảng mảnh. `%` dính số |
| [NEW] | MIC-21 | `±`, `×` có khoảng cách. Dấu trừ trong sans trông như en dash (`–39 °C`) |
| [NEW] | MIC-22 | Đại lượng/đơn vị bằng gạch chéo: `T/K = θ/°C + 273` |
| [NEW] | MIC-23 | Tham chiếu: `(Table 1.2)`, `Figure 1.8`, `(see page 127)`, `question 23`, `Worked example 1`. Chữ đen, không đổi màu |
| [REFINED] | MIC-18 | Thuật ngữ khoá có thể gồm cả ngoặc đơn hoặc ký hiệu (`Celsius scale (°C)`, `kelvin, K`) |
| [NEW] | MIC-24 | `etc.`, `…` (ký tự ba chấm), `and/or`, `intercept(s)` |

## §5. Quy tắc ẩn và ngoại lệ

- **[NEW]** **Serif = giảng giải; sans = hoạt động và tra cứu.** Ngoại lệ: hộp chuyên đề dùng serif, vì là bài đọc mở rộng.
- **[NEW]** Mọi hộp **góc vuông, không đổ bóng**. Chỉ Essential Ideas bo góc.
- **[NEW]** Chỉ hai khối phủ cả cột lề: hộp chuyên đề và ToK rộng (cùng bảng và hình toàn khổ).
- **[NEW]** Bộ đếm: Figure, Table, Worked example, câu hỏi reset theo chương; câu trong hộp chuyên đề reset theo hộp; công thức không đếm.
- **[NEW]** Trang cuối chương để trống phần dưới (p18), không giãn nội dung.
- **[CONFLICT] CF-17 · Đáy trang:** trang mở chương xuống tới 1946 px, trang thường ≤ 1924. Nguyên nhân: bảng toàn khổ được ép vào trang mở `[HYPOTHESIS]`. Quy tắc: dùng `\enlargethispage`, không nới `\textheight`.
- **[CONFLICT] CF-16 · Lỗi biên tập trong bản gốc** (không đưa vào class): `0 °C` (Ch 3) so với `23°C` (Ch 1, p8); "indispensible" (p18); "there a few countries" (p109); "if is not possible" (p118). Nguyên nhân: sai sót soát lỗi `[ESTIMATED]`. Quy tắc: nội dung đi theo dữ liệu; `siunitx` mặc định thống nhất.

## §6. LaTeX

**[REFINED]** Phần cần thêm so với Phần 2–3:

```latex
\usepackage[most]{tcolorbox}
\usepackage{unicode-math,siunitx,tabularray}
\setmathfont{Garamond-Math.otf}            % HYPOTHESIS
\sisetup{per-mode=power, inter-unit-product=\,, quantity-product=\,}
\raggedbottom
\newcounter{ibexample}[chapter]  \newcounter{ibq}[chapter]
% hiển thị số trần cho ví dụ và câu hỏi; figure/table giữ dạng C.n
```
Khối này chưa biên dịch thử.

**Đã dựng thử hình khối bằng TikZ và so vùng màu** (không gồm chữ):

| Khối | IoU |
|---|---|
| Worked example: khung và nhãn / panel (bỏ vùng chữ nhãn) | 0.990 / 0.994 |
| Hộp câu hỏi: nền | 0.996 |
| Rule header | 1.000 |
| 3 dải công thức | 0.999 |
| Hộp chuyên đề: nền / nhãn. **Chỉ so phần cột lề**, bỏ cả vùng nội dung và vùng chữ nhãn | 0.999 / 1.000 |

Chưa dựng thử: ToK, bảng hoàn chỉnh, hình, chữ, công thức, bố cục 2 cột và khoảng cách quanh hộp. Phép so này chỉ xác nhận toạ độ và màu trên từng trang mẫu. Nó chưa chứng minh môi trường LaTeX co giãn đúng.

---

## C. SCL v4 (DELTA)

### C1. Registry
| ID | Tên | Thông số chốt | Trạng thái | Thao tác |
|---|---|---|---|---|
| PAGE-04 | Dọc trang | first baseline 78.0; textheight ≈679; bottom ≈46; ragged | ESTIMATED | PROMOTED |
| VR-17..19 | Danh sách | 3/3/6 | EXACT | PROMOTED |
| VR-33..39 | Công thức, dải, H4, hộp, ngắt dòng | xem §1 | EXACT trừ 34b, 36 | NEW |
| COL-18..27 | ToK, panel, band, hand, WE, Q | xem §2.1 | ESTIMATED | NEW |
| COL-17 | Ô H2 | tham số theo chương | HYPOTHESIS | CONFLICT |
| COL-16 | Thuật ngữ | trong dải đổi sang COL-11 | EXACT (quan sát) | CONFLICT |
| TYP-BOX (bí danh TAB-BODY), BOX-IT | Sans nhỏ | 8.4/10 | ESTIMATED | NEW |
| TYP-WE-LABEL, TOK-TITLE, TOK-SUB, PANEL-LABEL, PANEL-TITLE | Hộp | 10.4; 11.2; 8.4; 10; 14 | ESTIMATED | NEW |
| TYP-H4 | H4 serif | SemiBold 11.4 | ESTIMATED | NEW |
| TYP-MATH, MATH-BOX | Toán | serif / sans | HYPOTHESIS (font) | NEW |
| TYP-HDR, BODY | | 10.9; 10.7/12 | ESTIMATED | PROMOTED |
| GEO-01, 06 | Rule header, móc | **2.0 bp** (thay 2.35) | EXACT (độ phủ px) | CONFLICT |
| GEO-10 | Rule bảng | 1.07 / 0.55 | EXACT | REFINED |
| GEO-11, 12 | Khung WE, rule Q | 1.0; 0.5 | EXACT (px) | NEW |
| CMP-11 | Header | verso: chương; recto: mục; folio và rule màu chương | EXACT | REFINED |
| CMP-15 | Đoạn | không thụt sau display, band, box, hình | EXACT | REFINED |
| CMP-16 | Bullet | màu chương | EXACT | REFINED |
| CMP-19, 20, 21 | Vật thể lề | dịch theo parity | EXACT | PROMOTED |
| CMP-24 | Mục + idea | idea là văn bản tự do | EXACT | CONFLICT |
| CMP-26 | Caption bảng và hình | một đoạn tự ngắt; 3 vị trí | EXACT | CONFLICT |
| CMP-27 | Bảng | 3 bề rộng; compact 12 / relaxed 14.2 | EXACT (px) | CONFLICT |
| CMP-28 | Worked example | khung 1 bp, panel COL-25 | EXACT | NEW |
| CMP-29 | Câu hỏi | nền COL-26, 3 cấp, reset theo chương | EXACT | NEW |
| CMP-30 | ToK | hẹp 1 cột / rộng 2 cột | EXACT | NEW |
| CMP-31 | Hộp chuyên đề | full block, nhãn lề, reset theo hộp | EXACT | NEW |
| CMP-32 | Dải nhấn | thụt 32.8 / 9.8 | EXACT (px); quy tắc chọn HYPOTHESIS | NEW |
| CMP-33 | H4 | VR-35 | EXACT | NEW |
| CMP-34 | Display | canh trái, thụt 14.2, không số | EXACT | NEW |
| CMP-35 | Hình M1–M6 | `Figure C.n` | EXACT | NEW |
| CMP-36 | 2 cột cục bộ | thủ công | EXACT (quan sát) | NEW |
| CMP-37 | Icon tay | Ø20.7, COL-23 | EXACT (px); chức năng HYPOTHESIS | NEW |
| MIC-18, 20..24 | Vi chi tiết | xem §4 | EXACT | REFINED / NEW |
| CF-07 | x icon địa cầu | tham số tay (353 hoặc 366) | HYPOTHESIS | REFINED |
| CF-10..17 | Mâu thuẫn mới | CF-10 H2; 11 thuật ngữ; 12 caption; 13 mật độ bảng; 14 rule; 15 phụ đề; 16 biên tập; 17 đáy trang | như từng mục | CONFLICT |

### C1b. Global Rules
| ID | Quy tắc | Trạng thái | Thao tác |
|---|---|---|---|
| GR-04 | FM La Mã, thân Ả Rập | EXACT | PROMOTED |
| GR-05, 15 | Nhóm màu theo chương và nhóm cố định (bảng §2.1) | EXACT (Ch 1, 3), trừ Essential Ideas | PROMOTED |
| GR-06 | Serif giảng giải (kể cả hộp chuyên đề); sans cho cấu trúc, hoạt động, tra cứu | EXACT | REFINED |
| GR-07 | Phẳng, góc vuông; ngoại lệ duy nhất là Essential Ideas | EXACT | REFINED |
| GR-12 | Cột lề trái trên cả hai mặt | EXACT | PROMOTED |
| GR-16 | Figure/Table `C.n`; ví dụ và câu hỏi số trần reset theo chương | EXACT | PROMOTED |
| GR-18 | Không đánh số công thức | EXACT (28 trang) | NEW |
| GR-19 | Không footer | EXACT | NEW |
| GR-20 | Bố cục hình, bảng, 2 cột đặt thủ công | Quy ước | NEW |

### C2. Watchlist cho Phần 5
| ID | Cần kiểm chứng |
|---|---|
| WL-01 | Khổ in thật |
| WL-02 | Tên font sans, serif, toán, nhãn Essential Ideas; ligature; số tabular |
| WL-05 | Bleed |
| WL-18 | **Câu hỏi thi, đáp án:** lưới, đánh số, điểm số, so với CMP-29 |
| WL-19 | Backmatter: Glossary, Acknowledgements, Index |
| WL-20 | Appendix |
| WL-27 | Essential Ideas ở chương khác có giữ màu cam không |
| WL-28 | Openright, trang đệm, mở chương verso, số chương 2 chữ số, tiêu đề chương hoặc mục 2 dòng |
| WL-29 | Dấu hiệu AHL |
| WL-30 | Bảng ngắt trang |
| WL-32 | Hộp (CMP-28..31) và thanh móc NoS có ngắt qua trang không, hình dạng ra sao |
| WL-33 | Chuyển tiếp cuối chương sang phần câu hỏi thi (sau p18) |
| WL-34 | Quy tắc màu ô H2 (CF-10) |
| WL-35 | Quy tắc chọn thụt trong dải nhấn |
| WL-36 | Chức năng icon bàn tay; có icon ToK hoặc icon khác không |

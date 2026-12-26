# Cambridge IGCSE Mathematics Core & Extended Coursebook — MASTER BLUEPRINT — PHA 3B

Tiếp nối Pha 3A (§1 Hình học, §2 Tokens, §3 BR, §4 Xung đột, §5 Rà soát). Pha 3B: **§6 Component Specs `CMP-01..48`** · **§7 Vi chi tiết (Lớp 4)** · **§8 Ngoại lệ (Lớp 5)** · **§9 Kiến trúc triển khai**.
Quyết định của bạn đã áp dụng: **R-07 = có giấy phép Dax, Formata, Minion Pro** (dùng font gốc, không thay thế); **R-02 = dựng lại raster** (không dùng lại ảnh trích từ PDF mẫu).
Quy ước giữ nguyên Pha 3A (y từ mép trên, pt, `[EXACT]/[ESTIMATED]/[HYPOTHESIS]`). Mọi `x` mô tả cho **verso**; recto = verso + 5.67 trừ khi nói khác (sidebar và cột chính). Đã áp dụng hiệu chỉnh H-1…H-14.

---

## 6. COMPONENT SPECS

### 6.A Page furniture

**`CMP-01` Header trang trí** (`ART-H1` cao / `ART-H2` thấp / `ART-HL`)
- Spirograph mạng nhện, mờ về trắng ở đáy; nằm phía sau chữ; trang mở đầu phần/chương dùng **cao** (639.2 × 137.1; y −1.1→136–137), trang còn lại dùng **thấp** (639.2 × 70.0; y −1.1→68.9; trang thân 638.5×71 từ −2.13).
- Tông theo ngữ cảnh: olive (frontmatter), teal (ch.1: `COL-08`), tím (ch.2: `COL-09`) `[EXACT]`; ch.3 cam, ch.4 crimson `[HYPOTHESIS]` (WL-20). Mỗi mặt trang có biến thể riêng (K-5); `ART-HL` chỉ ở **recto header thấp frontmatter**; dải phải 35/34/66 px ở mép phải (trang thân/Summary).
- Dựng lại (R-02): xem §9.3 (sinh vector bằng script).

**`CMP-02` Chân trang**
- `RUL-FOOT` y = 758.26; nhãn `TYP-FOOT`; folio `TYP-FOLIO`; `ART-C` ở góc ngoài-dưới; chữ nằm trên ảnh.
- Recto: folio flush phải 589.61 (b 778.72); nhãn kết thúc cố định x1 = **556.23** (b 777.13); khoảng 33.38.
- Verso: folio flush trái 48.19 (b 778.11); nhãn bắt đầu cố định x0 = **79.94** (b 777.22/777.23); khoảng 31.75.
- Nội dung nhãn: frontmatter = tên phần đang chạy ("Contents", "Introduction", "Acknowledgements"); trong chương = **"Unit N: Chủ đề"**.
- Rule: `COL-12` frontmatter; màu Unit trong chương; hình học: recto 53.86→637.8; verso 0→583.94; **không có** ở trang Exam practice.
- Baseline nhãn cách rule 18.83 (777.13 vs 758.26 → thực tế 18.87); folio 20.42 `[EXACT]`.
- Triển khai: `fancyhdr`/page style tự định nghĩa + `\ifodd\value{page}`; rule và `ART-C` bằng TikZ overlay (`\AddToShipoutPictureBG*`).

**`CMP-18` Running header**
- "N Tên chương" (vd "1 Reviewing number concepts"): số chương Formata-Regular 12, chữ Formata-Regular 9, `COL-01`, baseline **45.91**, nằm trên header thấp.
- Recto: **canh phải** x1 = 589.6 (số chương x≈466.6 trong ví dụ Exam); verso: **canh trái**: số chương x = 48.19, chữ x = 57.8 (`BR-12`).
- Không có trên trang mở đầu phần/chương; frontmatter recto: chữ = tên phần ("Introduction"), Formata 9.
- Trang Exam: có (recto).

**`CMP-03` Tiêu đề mở đầu phần** — `TYP-TTL` (Contents, Introduction x=198.42; Acknowledgements x=48.19; baseline 120.49/120.89). Contents chỉ ở p.iii.

### 6.B Frontmatter / TOC

**`CMP-04` Mục frontmatter TOC** — "Introduction", "Acknowledgements": `TYP-FRONT`, x = 128.98, không số trang.
**`CMP-05` Dải Unit** — "Unit N" `TYP-UNIT` + `RUL-UNIT`; không ngắt trang; mỗi trang chứa trọn 3 Unit.
**`CMP-06` Dòng đầu chapter** — `Chapter␣N:␣␣Title`, toàn dòng `TYP-CHAP`, màu chu kỳ 4; dòng tiếp về x_trái.
**`CMP-07` Dòng mục** — `N.M` + tab + Title; tab đến +21.0 (ch 1–9) hoặc +26.0; hanging indent.
**`CMP-08` Khối Unit hai cột** — Unit 1,2,4,5,6: cột trái = 2 chapter đầu; Unit 3: chapter 11 tách 11.2 | 11.3 (không "continued") `[HYPOTHESIS]`; chiều cao = cột cao hơn; dùng hai `minipage` (~205 pt, bước 237.64) hoặc `paracol` gán tay; **không** `multicol` tự cân bằng.
**`CMP-09` "Examination practice: structured questions for Units 1–3"** — p.iii, `TYP-SEC` (không đậm), x=128.98, cách 24.09 dưới Unit 3.
**`CMP-10` Danh sách backmatter** — p.v: `TYP-BM` cho Examination practice (Units 4–6), Exercise Answers, Supplementary materials, Glossary, Index; 4 mục phụ `TYP-BMSUB` (Coverage grid, Calculator support, Core revision worksheets and answers, Extended revision worksheets and answers); "4–6" Dax-Medium không đậm giữa dòng Bold.

### 6.C Thân sách & hộp lề

**`CMP-11` Đoạn thân** — `TYP-BODY` 10/12, ragged-right, `\parindent` 0, `\parskip` 6.0 (frontmatter) / 5.67 (thân). Nhấn mạnh: đậm cho từ khoá, nghiêng cho tên sách/nhấn nhẹ; thuật ngữ khoá lần đầu `TYP-KEY` (`COL-25`) `[REFINED]`. Trong bảng/thân: từ khoá "Natural number", "Integer", "Prime number" là Bold `COL-25`.

**`CMP-12` Cột hộp lề (sidebar)** — vị trí `GEO-07`; hộp neo vào dòng của cột chính, đỉnh hộp = baseline neo − 6.6 (`BR-14`); khoảng tối thiểu đo ở frontmatter 20.13 (Rewind→FF); trong thân khi đụng nhau đẩy xuống với khe ≈ 12.7 (K-7). Hộp có thể sang trang kế theo neo, không tách đôi (WL-17: ngắt giữa hộp chưa thấy).
- Chồng hộp trong thân (CMP-34 gộp): hộp Hint 136.06 rộng, chiều cao 63.36 (7 dòng) / 43.36 (4 dòng) = đệm đỉnh→baseline đầu 14.85 + 10.0×(n−1) + 8.49.

**`CMP-13` Rewind** — `COL-14`.
- Tam giác trái 9.43×11.41 tại x 48.52→57.95; khe ≈1.2; thanh gradient x≈59.1→184.25, cao **11.41** (K-15), gradient 100%→≈5% `[ESTIMATED]`.
- "REWIND": `TYP-NOTEL`, x 63.35, giữa thanh theo chiều dọc (baseline 227.16 ở mẫu Phần 2).
- Văn bản `TYP-NOTE` 9/12 x=48.52; baseline đầu **10.66** dưới đáy thanh; kết thúc " ◄" (`TYP-ARW`, thay bằng tam giác TikZ cùng cỡ 9 pt `COL-14` nếu không dùng Wingdings 3).
- `RUL-NOTE` 5.92 dưới baseline cuối; khối cao 39.99 với 2 dòng.
- Trong thân: Rewind ở p.10 (văn bản 4 dòng: "In section 1.1 you learned that the product obtained when an integer is multiplied by itself is a square number."), bar nằm trên text.

**`CMP-14` Fast forward** — đảo gương Rewind: thanh từ 48.19 (≈2%) đến đầu phải (100%); tam giác phải x 174.90→184.32 (9.42×11.41); nhãn "FAST FORWARD" canh phải kết thúc x 169.36; baseline nhãn = đỉnh thanh + 8.57 (287.38 vs 278.81→290.22); văn bản baseline đầu 10.92 dưới đáy thanh; dấu cuối ► ; rule 5.92 dưới baseline cuối (H-2).

**`CMP-15` Hint (gồm CMP-34)** — nền `COL-15` 136.06 × (14.85 + 10.0(n−1) + 8.49); không viền; `TYP-HINT` x = 53.19 (hộp + 5.0); in nghiêng Formata-LightItalic; danh sách trong hộp: bullet Formata-Light 16 `COL-16`, chữ thụt (p.13).

**`CMP-16` Tip (gồm CMP-36)** — `COL-17`, hộp "[" mở bên phải, nét ≈1.74.
- Cạnh trên x 53.81→189.90 tại y 70.87 (verso/recto khác 5.67); cạnh phải đến y 147.24 rồi dừng (khe ≈19.9 so với cạnh dưới); cạnh trái x 57.95→≈59.7, y 115.30→168.17; cạnh dưới x 57.95→189.85, y 166.33→168.07.
- "!" trên cạnh trái, tâm x ≈58.9: nêm y 70.87→≈97 (rộng ≈10 ở đỉnh) `[ESTIMATED]` + chấm Ø 10.0 (x 54.04→64.04, y 100.03→109.98).
- "Tip" `TYP-TIPT` x 71.25, baseline 89.22 (18.35 dưới đỉnh); text `TYP-BODY` x 72.07, baseline đầu 12.0 dưới tiêu đề; cao 97.3 với 6 dòng (baseline cuối 5.1 trên cạnh dưới). Trong thân: Tip dùng cùng khuôn (p.8, p.10), cao thay theo số dòng.
- Triển khai: TikZ path "[" + `!`; không dùng khung `tcolorbox` chuẩn.

**`CMP-17` Danh sách bullet (gồm CMP-43)**
- Cấp 1: `•` (`TYP-BUL`) tại cột chữ + 5.66, chữ ở +19.84 (7.0 mm), bullet hạ 2.0; dòng tiếp thụt như chữ.
- Cấp 2: `–` Minion 10 đen tại +19.84, chữ +34.0 (hang 14.17).
- Màu bullet: `COL-12` (frontmatter), màu chương (thân p.14, Summary, hộp Key words/Learn).
- Trong thân p.14: bullet 18 pt màu chương, chữ cách 14.21 (Summary: 48.19/62.4).
- Danh sách số (divisibility tests p.10): số Minion Regular `COL-05`? → số mục là Minion màu **xanh `COL-25`-ish** `[ESTIMATED]` (đo từ render; chưa đo CMYK).
- `enumitem`: `leftmargin`, `labelsep`, `itemsep=2.83pt`.

**`CMP-19` Khối ghi công** — câu dẫn Bold 2 dòng (b 147.39/159.39) → +18 đoạn thường (177.39) → +24 khối nguồn 8 dòng (201.39…297.39, pitch 12.0); toàn khung; `p. N Nguồn;` / `pp. N, M, K Nguồn;` phân cách "; "; `©` giữ nguyên; dòng cuối không chấm.

**`CMP-20` Đoạn run-in** — "Hints"/"Tip" đậm + ":" thường + câu; pitch 14.83.

### 6.D Mở đầu chương

**`CMP-21` Trang mở đầu chương** — header cao theo màu chương; số chương, tiêu đề, Key words, "In this chapter", hình + bóng + chú thích, đoạn mở; khung `GEO-07`/`GEO-09`. Hộp lề + số chương trong cột lề; tiêu đề, hình, chú thích, thân trong cột chính.
**`CMP-22` Số chương** — `TYP-NUM`; gốc chữ x = **88.95 (R) / 83.28 (V)** (= mép trái sidebar + 35.09), baseline 173.50 (cao hơn baseline tiêu đề dòng 1 là 2.08). Vẽ nét 2.0 đen rồi tô trắng (viền ngoài ≈1.0). LuaLaTeX: `\textpdfrender`/`luaotfload` `mode=outline`; XeLaTeX `\special{pdf:literal}`. Hai chữ số chưa thấy (WL-20).
**`CMP-23` Tiêu đề chương** — `TYP-CHT`; x = mép trái cột chính; baseline 175.58 và 222.58; ngắt tham lam theo 385.52; không có chữ "Chapter N:".
**`CMP-24` Hộp Key words** — x 48.19→184.42 (V) / 53.86→190.09 (R), rộng 136.23. Thanh cao 19.88 (y 199.28→219.16), `COL-18`/`COL-20`, **chỉ bo góc trên-phải** R≈8.5 `[ESTIMATED]`; chữ `TYP-KWH` baseline 212.83 (13.55 dưới đỉnh thanh), lệch −3.3 so với tâm hộp; thân `COL-19`/`COL-21`, không bóng, không viền. Mục: bullet +8.50, chữ +19.84; baseline đầu 231.75 (12.63 dưới đỉnh thân); pitch 13.83; baseline cuối cách đáy 13.4–13.6; **cao thân = 12.63 + 13.83×(n−1) + ≈13.5**.
**`CMP-25` Hộp "In this chapter you will learn how to:"** — rộng **132.39** (không gồm bóng), bóng cứng `COL-24` lệch (+3.68,+3.68) (tổng 136.07); gradient ngang `COL-22`→`COL-23` (mọi chương); tiêu đề `TYP-LRH` hai dòng x = hộp + 8.50, baseline đầu 17.36 dưới đỉnh; baseline dòng 2 → mục đầu **16.67**; mục `TYP-KWI` bullet +8.50 (màu chương), chữ +19.84, pitch 13.83; baseline cuối cách đáy 8.4–8.5; ngắt dòng mục cưỡng bức; chiều rộng chữ ≈105–112 `[ESTIMATED]`.
**`CMP-26` Hình + bóng + chú thích** — p.1: ảnh x 284.19→509.52 (225.33 = 79.5 mm), y 251.85→589.81 (337.96 = 119.2 mm), canh giữa cột chính (tâm 396.86); p.22: tranh x ≈199.8→575.7, y 251.9→567.9. Bóng `ART-SH`: bắt đầu +0.90, tỏa ≈12 ra phải/dưới; có thể tràn 3.5 pt ra ngoài cột (p.22). Chú thích `TYP-CAP`, x = mép trái cột chính, baseline đầu cách đáy ảnh **21.70** (p.1) / **19.58** (p.22) (K-6); chú thích → đoạn thân 35.26 (3 dòng) / 32.27 (1 dòng).
**`CMP-27` Dấu hiệu Extended** — nhãn "EXTENDED" `TYP-EXT` baseline x = 38.02, chạy từ y 724.40 lên 692.87; ngoặc `RUL-EXT` dọc x = 39.88, hai cánh dài 20.08 (y 677.87→697.95 và 713.95→734.05), chân ngắn vào 5.53 tới x = 45.41 (cách hộp 2.78) tại mép trên/dưới dải nền, chân gập ra 5.10 (x = 34.78) ở đầu cánh; dải nền `COL-26` x 54.40→174.49, y 698.21→713.71, đối xứng lề 6.1–6.2. Quy tắc `BR-19`. TikZ overlay + `\rotatebox{90}`.

### 6.E Chapter content

**`CMP-28` Tiêu đề mục L1** — "N.M Title": `TYP-SECN` + `TYP-SEC1`; số canh phải vào x = 184.2 (V)/189.9 (R), tiêu đề tại cột chính (198.4/204.1); baseline số = tiêu đề + 1.0; dòng thân đầu +17.71; khoảng trước biến thiên (xem §1.5c); có thể là đầu trang (b 85.19).
**`CMP-29` Tiêu đề L2/L3/"Living maths"** — không số, cột chính: L2 `TYP-SEC2`, L3 và "Living maths" `TYP-SEC3` (đều `COL-29`).
**`CMP-30` Exercise heading** — `TYP-EXH`: "Exercise 1.1" canh phải trong cột lề (x1 = 184.3 V / 189.9 R), baseline = baseline câu hỏi 1; hộp lề kế tiếp bị đẩy xuống dưới.
**`CMP-31` Danh sách câu hỏi** — `enumerate` hai cấp: số `TYP-QN` x = 198.4/204.1 (chữ tại +14.17? → chữ câu hỏi ở 212.55 V `[EXACT]`: nhãn (a) tại 212.55; nội dung sau nhãn ~ 229.5); nhãn con `TYP-SUB`; nội dung MinionPro-Regular 10; mục con xếp ngang theo tab (2–5 cột; p.2 ba cột x 212.5, 305, 396); nhịp ở §1.5c. Số câu hỏi tối đa 2 chữ số.
**`CMP-32` Worked example** — chi tiết:
- Hộp: fill `COL-27`, viền 0.5 `COL-28`; verso x 48.44→583.69 (535.25) hoặc cột chính (recto 204.1→583.7); chiều cao biến thiên (WE 1: 136.56).
- Tab: 142.58×19.88, `COL-28`, **chỉ bo góc trên-phải** ≈8.5; đáy tab chạm đỉnh hộp (90.52/90.46); tiêu đề `TYP-WET` x = hộp + 9.25, baseline = đáy tab − 5.45.
- Dòng đề bài `TYP-WEQ`: baseline đỉnh hộp + 15.9 (106.36 so với đỉnh 90.46); nhãn (a)(b) trong hộp Formata-Medium 9 tại hộp + 11.59 (60.03); pitch đề bài 12.0.
- Ô trắng (`COL-13`): cách đỉnh hộp **38.9**; cột nhãn tại hộp + 11.59; ô trái x 79.43→238.17 (158.75), ô phải 238.17→569.98 (331.80), cách nhau 3.0 (`RUL-WE`); giữa hai hàng ô 7.13; đáy ô cuối → đáy hộp 12.25; ô cao = 12.0×(số dòng) + 3.1; chữ ô: `TYP-WEA` (Formata-Regular 9) / số liệu Medium.
- Biến thể: (i) 1 hàng (WE 1: hai hàng (a),(b); WE 2, 4, 6, 7: không nhãn con); (ii) có nhãn (a)(b)(c) (WE 3, 8, 9, 13); (iii) ô cây thừa số (WE 5): ô trái chứa hình cây, ô phải mô tả; (iv) ô phím bấm (WE 8, 12).
- Khoảng giữa hai hộp liền nhau: 36.0 (p.9: 475.77→588.95 trên cùng trang); sau hộp → Exercise heading ≈34.3; bóng `ART-SHW` ≈4 pt phải/dưới.
- Số hộp tuần tự (`BR-22`); không ngắt trang (`BR-23`); tiêu đề "Worked example N" không đổi theo mục.
- Triển khai: `tcolorbox` enhanced hoặc TikZ path, ô trắng bằng `tabular` hoặc `tcolorbox` lồng; tab riêng vẽ bằng TikZ.

**`CMP-33` Bảng định nghĩa** — 3 cột 95.40/192.95/96.64 (198.4→583.9); hàng tiêu đề cao 18.27, nền `COL-30`, chữ MinionPro-Bold 10 canh giữa; hàng thân cao 41.77, 29.77, 29.77, 30.0, 30.27…; viền `RUL-TBL`; thuật ngữ nhấn mạnh Bold `COL-25`, thuật ngữ khác Regular; chữ trong ô: MinionPro Regular 10 + chỉ số.
**`CMP-37` Chú thích hình** — `TYP-CAP` MinionPro-Bold 8.5, cách đáy hình ≈13 `[ESTIMATED]`, cùng cột hình.
**`CMP-38` Phím máy tính** — ô chữ nhật bo nhẹ, gradient xanh-tím nhạt, viền 0.5, chữ Formata 8–9; xuất hiện trong thân, WE 8/12 và hộp lề (p.11). Dựng lại bằng TikZ (raster/vector chưa xác minh, WL-26).
**`CMP-39` BODMAS** — chữ cái đầu Times New Roman 24 (màu riêng từng chữ theo render: B navy, O cam, D đỏ, M đỏ, A tím, S tím `[ESTIMATED]`), phần còn lại Times 18; mỗi dòng cách 36 pt (p.15) `[ESTIMATED]`.
**`CMP-40` Hộp số** — Exercise 1.10: khung 332.6 × 20.5 (x 198.7→531.3), viền 0.5 đen, nền trắng; các số cách đều bằng tab.
**`CMP-41` Công thức** — inline Minion 10; phân số inline cỡ nhỏ (Minion 5.78); phân số lớn trong WE: gạch ngang 0.5 + Formata 8; chỉ số ≈58%; căn: glyph MT-Extra + gạch ngang vector.
**`CMP-42` Đồ thị/bảng vector** — sàng Eratosthenes (lưới 10×10; 138 đường + 80 đường cong), chữ TimesNewRoman 9/12, đường lưới xanh nhạt 0.25, chấm đỏ; đồ thị nhiệt độ lưới xanh/đỏ (p.14); đồ thị log (p.7) trục TimesNewRoman 9.

### 6.F Cuối chương

**`CMP-44` Trang Summary** — `TYP-TTL` "Summary" (b 89.71, x 48.19, `COL-08`), hai cột bullet độc lập (x 48.19 & 343.19), `TYP-SUMH` + `TYP-SUMB`; cột trái 10 mục, cột phải 7 mục; không ngắt cột tự động; bullet theo `CMP-17`; header thấp + `ART-C` + `RUL-FOOT` như trang thân; trang để trống ~35% dưới (không độn).
**`CMP-45` Bảng trắng Exam** — nền `COL-33`; bảng trắng 535.75×652.46 tại (53.86, 78.88); bóng `ART-SH2`: nhô trái 7.65, phải 11.8, đáy 11.7.
**`CMP-46` Danh sách câu hỏi thi** — số `TYP-QN2` x=87.9 (≥10: 2 chữ số, chiều rộng 10.0), chữ 104.9, mục con 121.9 (nhãn (a) tại 104.9 khi liền câu hỏi; "(i)", "(iii)" tại 121.9 dưới (c)); nhãn con xếp ngang theo tab (Q1 cột 104.9, 193.9, 313.9; Q9 121.9, 205.9, 313.9); nhịp §1.5d.
**`CMP-47` Dòng điểm & nguồn** — "[n]" `TYP-MARK` x1 = 575.4 cùng baseline dòng cuối câu; nguồn `TYP-SRC` x1 = 575.5, cách baseline nội dung cuối ≈ 20.5.
**`CMP-48` Phân số Exam** — vector: gạch ngang rect 0.5–1.1, chữ Minion 10 màu CMYK `(0,0,0,1)` (khác mực thân) → dùng `COL-01` K100; (b) bị che một phần trong bản gốc là lỗi, **không tái tạo** (`Hy-05`).

---

## 7. VI CHI TIẾT TYPOGRAPHY (Lớp 4) — hợp nhất

**Dấu và ký tự**
- Nháy cong đơn `‘…’` cho thuật ngữ (‘Rewind’, ‘drill’, ‘speak’, ‘product’, ‘sum’), `’` (U+2019) làm sở hữu (Pythagoras’ theorem, authors’). Trong một số hộp lề dùng nháy thẳng `'` ("'difference'", "'sum'" p.2, p.3) — **giữ nguyên ký tự nguồn** (không chuẩn hoá).
- Gạch en `–` (U+2013) không dấu cách trong dải số ("1–3", "4–6"); có dấu cách ở hai đầu trong câu ("Extended – to offer"); trong thân Introduction "Units 1-3", "units 4-6" dùng gạch nối `-` (C-3).
- Dấu độ sát số, không cách: "90° and 180°"; trong thân toán: "4 °C", "10 °C" dùng khoảng mảnh giữa số và đơn vị ("22 000", "10 cm", "25 m", "4 °C", "$450.00") `[ESTIMATED: thin space U+2009]`.
- Ligature `ﬁ`, `ﬂ` (coefﬁcient, ﬁnd, reﬂect); Minion Pro cần bật `liga` (mặc định).
- Dấu ba chấm Summary: ". . ." (có khoảng) trong "Are you able to . . . ?"; trong bảng định nghĩa "1, 2, 3, 4, 5, . . ." tương tự.
- Số mũ: TOC Dax-Medium 5.25 nâng 2.99; thân Minion 5.78/5.83 (≈58%); Formata chỉ số 5.22–5.25 trong WE; phân số inline Minion 5.78.
- Không có dấu chấm cuối ở mục TOC; mục tiêu học tập (Key words/Learn): câu động từ nguyên mẫu, dấu chấm chỉ ở mục cuối.
- Dấu cuối ghi chú: ◄ (Rewind), ► (Fast forward), 9 pt `COL-14`, cách chữ 1 dấu cách.
- Khoảng trắng sau `Chapter N:`: thường 2 dấu cách (4.83 = 2×2.41); Chapter 6: 3 và Chapter 8: 1 `[ESTIMATED]` (E-14).
- Khoảng trống ngàn: "122 488", "10 000", "202 008" (khoảng mảnh); số 4 chữ số không có khoảng ("1000", "4000", "9123").
- Mục (a)(b)(c): nhãn MinionPro-Bold, nội dung Regular; số câu hỏi: xem `TYP-QN`/`TYP-QN2`.
- Dấu `*` trong "2 * 3" là toán tử tuỳ định (SymbolStd/Minion `*`).

**Lỗi nội dung của bản gốc (ghi cho bộ test, không "sửa")**
- Câu cuối trang vii không có dấu chấm ("support and advice"); "IGSCE" thay vì "IGCSE" ở vii.
- Q "5 Is 149 a prime number?" v.v. đúng; Past paper Q2(b) phân số bị che.
- Trong hộp lề p.3: "Remember that the ‘difference’ …" dùng nháy thẳng (xem trên).

**Kerning/tracking**: mặc định; tiêu đề chương Dax-Medium 45.36 có kerning bật; chữ hoa nhãn Dax-Medium 8 (REWIND/FAST FORWARD) không tracking.

---

## 8. QUY TẮC ẨN & NGOẠI LỆ (Lớp 5) — hợp nhất

**Ký tự/khung ẩn**
- p.iv, v: ký tự khoảng trắng ẩn 12 pt và 9 pt (Formata) tại y ≈ 36.9/39.2: x = 48.19 (iv), 584.35 (v) = vết running head ẩn; header frontmatter không có chữ.
- Hộp Hint: viền 0.5 `COL-14` khai báo nhưng không hiển thị (`Hy-06`) → không dựng.

**Sai lệch vi mô — KHÔNG mô phỏng**
- Nhãn "Unit 4" lệch +0.48; rule Unit 1 bắt đầu cách nhãn 4.18 (khác 5.05–5.08); cột phải Unit 3 bắt đầu 366.99 (thay 366.61); baseline hai cột trang iii lệch ±0.22–0.39; trang v mép trái 128.50 (thay 128.98).
- Lệch ±0.17 của sidebar 136.23 so với 136.06; lệch 0.33 giữa Rewind (48.52) và FF (48.19).
- Khác biệt khoảng cách giữa đoạn trên trang thân (17.67/18.00); khoảng cách câu hỏi Exam 19.0/20.0/20.5 (K-13).
- Phân số bị che ở Past paper Q2(b); các glyph rỗng lặp ("Workedexampple" là lỗi trích xuất, không có trong render).

**Ngoại lệ có chủ đích**
- "Examination practice" (TOC): đậm ở p.v, không đậm ở p.iii; bị đẩy sang p.v dù p.iv còn ~80 pt trống (WL-11).
- Hộp Key words **không bóng**, hộp "In this chapter" **có bóng cứng** (khác nhau có chủ đích).
- Trang 22 có "EXTENDED", trang 1 không; mục tiêu cuối ch.2 là Extended.
- Số chương là chữ rỗng; trang Exam bỏ header art/rule/corner (K-14); Summary hai khung độc lập (K-11).
- Trang vi/vii/Summary có khoảng trống đáy; không có "blank" hay chữ độn.
- Một số hộp WE rộng cột chính, một số rộng toàn khung (tuỳ trang) — theo vị trí trên trang (verso: 48.44→583.69).
- Q2 trên p.2 có số Formata-Bold (bất thường) — không mô phỏng (H-13).
- Lề trái Tip ở trang vii vs trang thân khác 5.67 theo mặt trang.

---

## 9. KIẾN TRÚC TRIỂN KHAI

### 9.1 Engine & font (quyết định đã chốt)
- **LuaLaTeX** (bắt buộc cho `\textpdfrender`/outline số chương, `luaotfload`, fallback `\directlua` tính toán nhịp). XeLaTeX hỗ trợ phụ, không bắt buộc.
- Font: dùng **font gốc có giấy phép** (OTF/Type 1): Dax (Regular, Medium, MediumItalic, Bold, Black, Italic), Formata (Light, LightItalic, Regular, Italic, Medium, Bold, BoldCondensed), Minion Pro (Regular, It, Bold). Tải bằng `fontspec` theo tên tệp (`Path=`); kiểm tra tồn tại ở đầu `igcse-fonts.sty`, báo lỗi rõ nếu thiếu.
- Chi tiết cần xác nhận khi có font thực: tên PostScript chính xác (`Dax-Medium`, `Formata-BoldCondensed`…), `liga`/kerning, tỉ lệ x-height khớp 10/12.
- Glyph toán & ký hiệu (WL-13): `SymbolStd` (−, ×, ÷, =, ≠…), `Symbol`, `MT-Extra` (căn), `STIXGeneral` (◻), `TimesNewRomanPSMT`, `Wingdings3`, `Webdings`. Nếu bạn có `SymbolStd`/`Symbol`/`MT-Extra` thì dùng; nếu không, **dựng bằng TikZ/unicode-math** (căn: tự vẽ gạch ngang + glyph √ Minion). Với ◄ ► thay bằng tam giác TikZ (không phụ thuộc Wingdings 3).
- Toán: `unicode-math` + `\setmathfont` cho Minion (nếu có MinionMath) và nạp riêng toán tử SymbolStd cho `\times`, `-`, `\div`, `=` để khớp. Chỉ số cỡ 58%.

### 9.2 Cây tệp
```
igcse/
├─ igcsemath.cls                % lớp: option (chapter-colour, unit-number), nạp các .sty theo thứ tự §9.4
├─ igcse-base.sty               % \newlength/\newcommand hằng số GEO; kiểm engine
├─ igcse-colors.sty             % COL-01..36 (cmyk), tint, chu kỳ chương/Unit
├─ igcse-fonts.sty              % fontspec, \DaxBold..., TYP-* (tên + cỡ + leading)
├─ igcse-geometry.sty           % geometry, sidebar bên trái 2 mặt, frame bounds
├─ igcse-art.sty                % ART-* gọi asset + overlay; chọn biến thể theo trang/màu
├─ igcse-pagestyles.sty         % front, chapter, body, exam; header/footer/folio/label
├─ igcse-frontmatter.sty        % TOC (CMP-03..10), intro, acknowledgements (CMP-11,19,20)
├─ igcse-headings.sty           % chapter opener (21..27), sections (28..29), exercise heading (30)
├─ igcse-sideboxes.sty          % sidebar stack, Rewind/FF/Hint/Tip (12..16, 34..36)
├─ igcse-boxes.sty              % Key words, learn box, WE, tables (24,25,32,33,40)
├─ igcse-lists.sty              % bullets, question lists, counters (17,31,43,46)
├─ igcse-math.sty               % TYP-MATH, fractions/roots/superscripts, calculator keys (38,41)
├─ igcse-figures.sty            % captions, shadow, vector graphs (26,37,42), BODMAS (39)
├─ igcse-endchapter.sty         % Summary, Exam panel (44..48)
├─ assets/
│   ├─ gen_header.py            % sinh spirograph tint theo màu → PDF vector
│   ├─ gen_corner.py            % ART-C (82×43 pt)
│   ├─ gen_shadows.py           % ART-SH/SH2/SHW (hoặc TikZ fading)
│   └─ out/*.pdf
├─ tests/
│   ├─ t01_toc.tex … t11_exam.tex   % mỗi tệp tái tạo 1 trang mẫu
│   ├─ audit.py                 % so toạ độ pdfplumber với bảng EXACT, dung sai 0.1 pt
│   └─ compare.py               % pdftoppm 110 dpi + sai khác pixel
└─ README.md
```

### 9.3 Dựng lại raster (R-02)
Phát sinh bằng script vector, **không dùng lại ảnh từ PDF mẫu**:
- **`ART-H1/H2`** — spirograph (lưới wire-mesh): hai họ đường cong hypotrochoid/epitrochoid hoặc lưới xoắn ốc; mỗi họ một nét 0.25–0.4 pt; tint theo màu chương (olive / `COL-08..11`) ở mức 25–45%; mặt nạ gradient tuyến tính từ 100% (đỉnh) → 0% (đáy: 137 hoặc 70 pt); khung xuất 639.2×137.1 / 639.2×70.0 pt, bleed −1.1; biến thể recto/verso lật gương. Chấp nhận: **không giống từng nét** với mẫu; tiêu chí ≈ tông trung bình `#BBDDD6`/`#DAC6E7`/olive tương đương ±6 ΔE tại 5 điểm lấy mẫu, mật độ nét tương đương.
- **`ART-HL`** (17.5×69.1) và dải phải 35/34/66 px: tái tạo bằng cùng thuật toán cắt mép; chỉ dùng ở trang quy định.
- **`ART-C`** (82×43): cùng hoạ tiết, bản gương cho recto/verso; chữ đặt trên.
- **`ART-SH/SH2/SHW`**: TikZ `fadings` hoặc `shadows.blur`; thông số: tỏa 12 pt phải/dưới (SH), 11.7/11.8/7.65 (SH2), 4 pt (SHW); màu đậm nhất `#7B7979` (SH) hoặc bóng xám tương ứng.
- Kiểm tra: `compare.py` đo tương quan histogram vùng header và độ lệch mép; ngưỡng chấp nhận lưu trong `tests/`.
- Alpha (R-02 cũ, WL-12a): vì dựng lại, không cần xác minh — dùng soft-mask `transparency` của TikZ.

### 9.4 Thứ tự nạp & chống xung đột
1. `igcse-base` → `igcse-colors` (xcolor, `cmyk`; **không** nạp `xcolor` hai lần với option khác) → `igcse-fonts` (fontspec, unicode-math sau fontspec) → `igcse-geometry` (`geometry` một lần, `\geometry{...}` trong `.sty`).
2. `igcse-art` (TikZ + `eso-pic`/`atbegshi`) trước `igcse-pagestyles`.
3. `igcse-headings` dùng `titlesec` **hoặc** lệnh tự định nghĩa (đề xuất tự định nghĩa để tránh xung đột `titlesec`/`fancyhdr` và đặt số mục bằng `\llap`).
4. `igcse-boxes` (`tcolorbox` hoặc TikZ), `igcse-lists` (`enumitem`), `igcse-sideboxes` (đặt sau `igcse-geometry`; dùng một cơ chế margin duy nhất, `marginnote` **hoặc** TikZ overlay, tuyệt đối không trộn với `\marginpar` nổi).
5. `igcse-math`, `igcse-figures`, `igcse-endchapter` sau cùng.
- Tránh: nạp `fancyhdr` lẫn `scrlayer-scrpage`; `tcolorbox` skin `enhanced` cùng TikZ library xung đột `\tikzset` — đặt tiền tố `igcse/`.
- `hyperref` nạp **cuối cùng**, `bookmarks=false` (mẫu không có annots); `\pdfstringdef` không cần.

### 9.5 Thứ tự xây dựng ưu tiên
| Pha | Nội dung | Kiểm thử |
|---|---|---|
| P0 | `base`, `colors`, `fonts`, `geometry` | in bảng màu + mẫu chữ từng TYP; kiểm font tồn tại |
| P1 | `pagestyles` + ART (header/corner/rule) | trang trống recto/verso: rule 758.26, folio, nhãn, header |
| P2 | `frontmatter` (TOC iii–v) | `t01_toc`: toạ độ khớp §1.5b |
| P3 | `lists` + `sideboxes` + Intro/Ack | `t02_intro`, `t03_ack` |
| P4 | `headings` + chapter opener (CMP-21..27) | `t04_ch1`, `t05_ch2` |
| P5 | `boxes` (WE, table) + `math` + `figures` | p.2–p.18 mẫu |
| P6 | `endchapter` | p.20, p.21 |
| P7 | Đồng bộ toàn sách (24 chapter) + test chương 2 chữ số | WL-20/28/29 |

### 9.6 Giao diện người dùng (API)
- Môi trường: `\begin{chapter}{Title}{Unit label}{Unit colour}`; `\section{…}` → CMP-28; `\subsection` → L2; `\subsubsection` → L3; `\livingmaths`; `\begin{workedexample}`; `\begin{exercise}`; `\begin{sidenote}` (Hint), `\rewind{}`, `\fastforward{}`, `\tip{}`; `\keyword{}`; `\begin{summarypage}`, `\begin{exampractice}`.
- Counters theo `BR-22`; `\setchapter{n}` cập nhật màu theo `(n−1) mod 4` và Unit theo `⌈n/4⌉`.

### 9.7 Điều kiện nghiệm thu
- Mỗi trang mẫu (p.iii–viii, 1, 2–18, 20, 21, 22): toạ độ chữ/hộp nằm trong **0.1 pt** của bảng `[EXACT]`, 0.5 pt cho `[ESTIMATED]`; màu CMYK đúng toán tử PDF; font nhúng đúng danh sách.
- Raster dựng lại: chỉ yêu cầu tương đương thị giác (xem §9.3), không yêu cầu bằng nhau theo pixel.
- Các sai lệch vi mô ở §8 **không** được tái tạo (kiểm bằng danh sách).

### 9.8 Việc còn lại trước khi code (từ Pha 3A §5)
- Xác nhận E-01…E-17, Hy-01…Hy-07 và WL còn mở. Với bạn đã có font và quyết định R-02, các mục ảnh hưởng nhất: **E-04** (bán kính bo góc), **E-05** (gradient hộp "In this chapter"), **WL-20** (màu chương 3/4), **WL-12a** (nay không cần), **WL-26** (phím máy tính raster hay vector), **R-04** (mực thân K100 vs Separation Black).

`[KẾT THÚC MASTER BLUEPRINT — PHA 3A + 3B]`

<!-- Đặc tả thiết kế — Phần 2/4. Nguồn mẫu: raw/2 (Introduction): trang PDF 5.
     Bản ghi theo thời điểm phân tích: trị số có thể bị phần sau thay thế. Chưa hợp nhất (CHECKPOINT). -->

# PHẦN 2: INTRODUCTION (DELTA so với SCL v1)

**Chế độ:** `DELTA`. Gọi trang mới là **P5**.

**Nguồn:** 1 trang ảnh 1104×1444, nét hơn trang TOC. Ảnh **trùng điểm ảnh với trang PDF 5** của file đầy đủ (so ảnh với trang 1–14), và folio in trên trang cũng là **5**.

Đơn vị vẫn là `1U = paperwidth/1104`. pt tính theo khổ làm việc 210×275.

---

# A. GIẢI MÃ WATCHLIST

| WL | Trạng thái | Kết quả từ P5 |
|---|---|---|
| WL-01 | `[RESOLVED]` | Folio 5 trùng trang PDF 5. Frontmatter đánh số Ả Rập. Suy ra TOC là trang 3–4 và ẩn folio |
| WL-02 | `[OPEN]` | Thêm một trang lẻ có lề trái 84U; folio và tab nằm phía ngoài. Chưa có trang chẵn văn xuôi |
| WL-03 | `[OPEN]` | Không thấy ghi chú lề. Có **bằng chứng mới về khổ giấy** (CF-01) |
| WL-04 | `[OPEN]`, giải một phần | Đã có baseline thân, parindent, parskip, itemsep. Còn công thức và caption |
| WL-05 | `[OPEN]` | P5 không phải trang mở chương |
| WL-06 | `[OPEN]` | Vẫn chỉ COL-01…04, không có tint |
| WL-07 | `[OPEN]` | Có thêm chữ để so ("Introduction"), nhưng font slab vẫn chưa xác định |
| WL-08 | `[OPEN]`, giải một phần | Đã có TYP-BODY. Còn TYP-CH, SEC, CAP |
| WL-09 | `[OPEN]` | Chưa có toán |
| WL-10 | `[RESOLVED]` cho frontmatter | Dải vàng và tab lặp lại; tab đổi bên. Phần thân sách chuyển sang WL-20 |
| WL-11 | `[OPEN]` | P5 không dùng hộp lớn (CF-02) |
| WL-12 | `[OPEN]` | Mới biết tên một số hộp |
| WL-13 | `[OPEN]`, giải một phần | Đã có bullet 2 cấp và 2 kiểu hộp số câu |
| WL-14, WL-15 | `[OPEN]` | Chưa xuất hiện |
| WL-16 | `[OPEN]`, giải một phần | Đã có dấu nháy cong. Còn tham chiếu chéo và công thức |
| WL-17 | `[OPEN]` | Có thêm lỗi nghi vấn ở P5 |
| WL-18, WL-19 | `[OPEN]` | Chưa xuất hiện |

---

# B. NHẬT KÝ DELTA

## Xung đột

### CF-01 `[CONFLICT]` M01: Bằng chứng nghiêng về khổ 195×255, không phải 210×275
Cỡ chữ thân đo rất ổn định: **19,88U ± 0,05** trên 11 dòng. Baseline thân là **24,13U**.

| Đại lượng | Ở 210×275 | Ở 195×255 |
|---|---|---|
| Chữ thân / baseline (bp = point PDF, 1/72 inch) | 10,72 / 13,01 | **9,95 / 12,08**, tức gần **10/12** |
| Chữ mục TOC / baseline (bp) | 10,14 / 14,05 | 9,41 / 13,04, tức gần 9,5/13 |
| itemsep 6U | 3,2 bp | **3,0 bp** |

- **Nguyên nhân:** 210×275 chỉ là khổ chọn tạm. Tỉ lệ ảnh vốn đã khớp 195×255 sát hơn.
- **Đánh giá:** các bộ trị số tròn thường gặp trong dàn trang ủng hộ 195×255. Đây vẫn là suy luận `[ESTIMATED]`, không thay cho việc đo bản in.
- **Quy tắc đề xuất:** giữ mọi trị số theo U. Tôi **vẫn dùng 210×275** cho đến khi bạn đổi. Nếu đổi: `1U = 0,176630 mm = 0,50254 pt (TeX)`.

### CF-02 `[CONFLICT]` M06 và M18: Quy tắc "trang đầu dùng hộp lớn" bị bác bỏ
- Phần 1 ghi: trang đầu dùng CMP-02, trang sau dùng CMP-03.
- P5 là trang đầu, và có vẻ là trang duy nhất, của phần Introduction. Trang này **chỉ dùng tab CMP-03**, không có CMP-02. `[EXACT]`
- **Nguyên nhân nhiều khả năng:** CMP-02 phụ thuộc **loại phần**, không phụ thuộc vị trí trang. `[HYPOTHESIS]`
- **Quy tắc thay thế:** kiểu trang mặc định là CMP-01 + CMP-03. CMP-02 chỉ bật bằng lệnh riêng, hiện mới dùng ở trang đầu TOC.

### CF-03 `[CONFLICT]` M06: Đệm chữ trong tab không đối xứng
- P4 đệm trái **12U**; P5 đệm phải **≈17U**. `[EXACT]`
- Khung tab cũng không đối xứng gương tuyệt đối:

| Trang | Toạ độ x của phần xanh | Cách mép ngoài giấy |
|---|---|---|
| P4 (trái) | 102–531 | 102U |
| P5 (phải) | 571–999 | 105U |

- **Nguyên nhân:** có thể do khoảng hở hai bên của glyph hoặc đặt khung thủ công. Chưa kết luận được.
- **Quy tắc:** rộng 428,5U, cách mép ngoài 103,5U. Đệm chữ khai riêng: trang chẵn 12U, trang lẻ 17U.

### CF-04 `[CONFLICT]` M07 và M06: Folio
- P3 và P4 không có folio; P5 có folio. `[EXACT]`
- **Nguyên nhân:** khác ngữ cảnh trang.
- **Quy tắc:** page style `toc` để trống. Trang nội dung thường dùng CMP-10.

---

## M01: Hình học và lưới
- `[REFINED]` GEO-TEXT:
  - Lề trái P5 là **84U**, trùng P3. `[EXACT]`
  - Cột phải bắt đầu tại x=**562**, cách đầu cột trái 478U, khớp bước cột của TOC (477U). `[EXACT]`
- `[NEW]` **GEO-PCOL (cột văn xuôi):**
  - Dòng dài nhất trải 443U ở cột trái và 439U ở cột phải, nên bề rộng cột **≥443U**. `[EXACT]`
  - Giá trị làm việc: **445U**, khe 33U, mép phải khối chữ ≈1007U, lề phải ≈97U. `[ESTIMATED]`
  - Con số 913U của Phần 1 nên hiểu là bề rộng **của TOC**.
- `[NEW]` Baseline dòng đầu của **cả hai cột** là y=**116U**. `[EXACT]` P4 là 113U.
- `[NEW]` Baseline cuối là 1237U (trái) và 1236U (phải), tức **đáy hai cột bằng nhau**. `[EXACT]` Chưa rõ do chủ ý hay trùng hợp. `[HYPOTHESIS]` → WL-21.
- `[PROMOTED]` `twoside`: `HYPOTHESIS → ESTIMATED`. Tab nằm trái ở P4 và phải ở P5; folio trang lẻ nằm phía phải.

## M02: Nhịp dọc văn xuôi
| ID | Quy tắc | Trị số | Thẻ |
|---|---|---|---|
| **VR-BODY** | Baseline thân | **24,13U** (13,06 pt) | `[NEW]` `[EXACT]` |
| **VR-PAR** | Phần thêm giữa hai đoạn | Chuẩn **15U** (đo được 11–16U) | `[NEW]` `[ESTIMATED]` |
| **VR-PRELIST** | Phần thêm giữa câu dẫn "Features of the book:" và list | ≈12U | `[NEW]` `[ESTIMATED]` |
| **VR-ITEM** | Phần thêm giữa các item, cả hai cấp, kể cả trước sub-list | **6U** (3,25 pt) | `[NEW]` `[EXACT]` |
| **VR-HEAD** | Baseline CMP-11 → baseline dòng thân | 30U (thêm ≈6U) | `[NEW]` `[EXACT]` |
| **VR-NOTE** | Baseline cuối list → baseline "A note…" | 64U (thêm ≈40U) | `[NEW]` `[EXACT]` |

- `[NEW]` `\parindent = 0`, **căn trái, lề phải so le**, không tự ngắt từ. `[EXACT]`
- `[NEW]` Phần thêm giữa các đoạn ở cột trái dao động, còn cột phải đều 15U. Có thể bản gốc chỉnh tay để hai đáy bằng nhau. `[HYPOTHESIS]`
- `[REFINED]` VR-G (26,05U) **chỉ áp dụng cho ToC**; văn xuôi dùng VR-BODY. `[EXACT]`
- `[NEW]` **Ngắt dòng không theo kiểu tham lam (greedy).** Ở cột phải, thêm chữ "this" vào dòng "that after working through" chỉ cần ≈424U, nhỏ hơn bề rộng cột. Bản gốc vẫn ngắt trước chữ đó. `[ESTIMATED]` theo metric Termes. Nguyên nhân có thể là bộ dàn dòng theo đoạn hoặc ngắt tay.
  - **Kỹ thuật:** để giống bản mẫu từng dòng, dùng `\linebreak` hoặc `\\` trên các trang tĩnh. TeX tự dàn sẽ không đảm bảo trùng.

## M04: Typography

| ID | Dùng cho | Font và cỡ | Thẻ |
|---|---|---|---|
| **TYP-BODY** | Văn xuôi, list | Times → Termes, **19,88U** (10,76 pt), đen. Chữ hoa cao 13U, khớp metric | `[NEW]` cỡ `[EXACT]`, họ font `[ESTIMATED]` |
| **TYP-BODY-B** | Nhãn run-in, "A note from the author:" | Times Bold, cùng cỡ (đo 19,77U) | `[NEW]` `[ESTIMATED]` |
| **TYP-H-SANS** | "About this book" trong trang | **Sans grotesque rất đậm**, COL-02; chữ hoa ≈15,5–16U; rộng 184U | `[NEW]` |
| **TYP-SIGN** | Chữ ký tác giả | Sans đậm, đen; chữ hoa 13U; rộng 139U | `[NEW]` |
| **TYP-FOLIO** | Số trang | Sans đậm, trắng; chữ số cao 14U | `[NEW]` |
| **TYP-QNUM** | Số trong hộp câu hỏi | Sans đậm; chữ số cao ≈13U | `[NEW]` |

- `[NEW]` **Xuất hiện họ font thứ ba: sans.** Dáng gần nhóm Franklin Gothic. `[HYPOTHESIS]` Font thế đề xuất là Libre Franklin:

| Vai trò | Cách dựng |
|---|---|
| TYP-H-SANS | ExtraBold ≈21,5U, kéo giãn ngang ≈1,10 để khớp cả chiều cao lẫn bề rộng |
| TYP-SIGN | Bold ≈18U, không kéo giãn |

  Tôi đã so bằng mắt: dáng gần đúng nhưng chưa trùng. Tôi chưa so được với Franklin Gothic Demi hay Heavy gốc.
- `[REFINED]` TYP-TOC-TAB thực chất là **kiểu chữ tab dùng chung**. "Introduction" khớp Bonum 19,94U, so với 19,6U của "Contents"; chuẩn hoá **19,8U**. Giữ nguyên ID. `[ESTIMATED]`
- `[NEW]` Cỡ chữ thân lớn hơn chữ mục TOC khoảng 1,058 lần. `[EXACT]`

## M05: Nét

| ID | Đối tượng | Trị số | Thẻ |
|---|---|---|---|
| **STR-03** | Viền hộp số câu, góc **vuông** | ≈2U (≈1,1 pt), COL-02 | `[NEW]` `[ESTIMATED]` |
| **STR-04** | Bề dày vòng bullet | 4U (≈2,2 pt) | `[NEW]` `[EXACT]` |

## M06: Thành phần chạy trang

### CMP-01 `[PROMOTED]`: `ToC-only chưa rõ → dùng cả ở Introduction` `[EXACT]`
Trên P5 đo được x=55–1050, y=0–55, khớp Phần 1 trong ±1U. Dải **không đổi theo trang chẵn/lẻ**.

### CMP-03 `[PROMOTED]`: đổi bên theo trang, `HYPOTHESIS → EXACT` trên P4 và P5
- Tab nằm ở **phía ngoài**; chữ căn về phía ngoài (P4 trái, P5 phải).
- `[REFINED]` Phần xanh: x=571–999, y=37–73. Chữ ở y=47–63, **trùng đúng toạ độ dọc của P4**.
- `[REFINED]` Chữ trên tab là tên phần ("Introduction"), khác tiêu đề trong trang ("About this book"). Vì vậy lớp cần **hai tham số riêng**.
- **LaTeX:** `\mcsrunningtitle{Introduction}`; dùng `\ifodd\value{page}` trong hook shipout để chọn bên.

### CMP-10 `[NEW]`: Folio tròn
- **Cấu tạo** `[EXACT]`: đĩa đặc COL-02 đường kính **51U** (≈9,7 mm); tâm tại **(1055,5; 1386,5)**, tức cách mép phải 48,5U và mép dưới 57,5U. Số trắng TYP-FOLIO nằm giữa đĩa. Không có chữ footer.
- **Đánh số:** Ả Rập, liên tục từ frontmatter.
- **Hành vi:** neo theo trang, nằm ngoài khối chữ, đĩa vươn quá mép chữ ra phía lề ngoài. Ở trang chẵn đối xứng tại x=48,5U. `[HYPOTHESIS]` Số 3 chữ số có vừa đĩa không thì chưa kiểm chứng. → WL-22.
- **LaTeX:** TikZ overlay trong hook shipout, vẽ `circle (25.5\mcsU)`. Neo theo mép trên, nhất quán với lưu ý 0,33 mm.

## M09: Tiêu đề trong trang

### CMP-11 `[NEW]`: Tiêu đề phần kiểu sans
- **Cấu tạo** `[EXACT]`: TYP-H-SANS, COL-02, căn trái tại x=84, baseline 116. Không khung, không gạch, không icon.
- **Đánh số:** không.
- **Hành vi:** nằm trong **một cột**, không trải hai cột. Khoảng dưới theo VR-HEAD. Tiêu đề 2 dòng và khoảng phía trên khi đứng giữa trang chưa quan sát được. → WL-23.
- **LaTeX:** `titlesec` hoặc macro riêng. Chưa gán cố định vào cấp `\section`.

## M07 và M10: Khối của trang giới thiệu

### CMP-12 `[NEW]`: Văn xuôi hai cột
- **Cấu tạo:** lưới GEO-PCOL, không kẻ phân cách. `[EXACT]`
- **Đánh số:** không.
- **Hành vi:** list chảy sang cột phải, **ngắt giữa hai item**; cột phải bắt đầu ngay bằng bullet. `[EXACT]` Chưa thấy ngắt giữa một item.
- **LaTeX:** `paracol` hoặc hai `minipage` với ngắt thủ công.

### CMP-15 `[NEW]`: Nhãn run-in trong item
- **Cấu tạo** `[EXACT]`: `Nhãn đậm` + khoảng trắng + `–` (en dash, nét thường) + khoảng trắng + mô tả chữ thường. Không dùng dấu hai chấm.
- **Đánh số:** không.
- **Hành vi:** mô tả chảy tiếp cùng dòng; dòng nối thẳng mép chữ của item. Dấu `–` có thể nằm cuối dòng ("question style –").
- **LaTeX:** `\newcommand\feat[1]{\item \textbf{#1}~-- }`

### CMP-17 `[NEW]`: Khối lời tác giả
- **Cấu tạo** `[EXACT]`: nhãn TYP-BODY-B **có dấu hai chấm** → 3 đoạn TYP-BODY → chữ ký TYP-SIGN căn trái. Không khung, không nền.
- **Đánh số:** không.
- **Hành vi:** cách list phía trên theo VR-NOTE; chữ ký cách đoạn trên theo VR-PAR.
- **LaTeX:** môi trường `authornote` có tham số chữ ký.

## M15: Danh sách

### CMP-13 `[NEW]`: Bullet cấp 1 dạng vòng
- **Cấu tạo** `[EXACT]`:
  - Vòng COL-02 đường kính ngoài **14U**, nét STR-04, lỗ trắng ≈6U.
  - Đáy vòng **nằm trên baseline**.
  - Mép trái vòng trùng lề cột (84/85 hoặc 562).
  - Chữ bắt đầu cách lề cột **29–30U**.
- **Đánh số:** không.
- **Hành vi:** thụt treo, khoảng cách item theo VR-ITEM.
- **LaTeX:** `enumitem` với `leftmargin=29.5\mcsU, itemsep=6\mcsU, parsep=0pt`. Nhãn vẽ bằng TikZ: vòng bán kính tâm nét 5U, `line width=4\mcsU`.

### CMP-14 `[NEW]`: Bullet cấp 2 dạng đĩa
- **Cấu tạo** `[EXACT]`: đĩa **đen**, đường kính 9–10U, tâm cao hơn baseline ≈6U. Mép trái đĩa tại ≈113U, **thẳng mép chữ cấp 1**. Chữ cấp 2 tại 141U, tức thêm ≈28U.
- **Đánh số:** không.
- **Hành vi:** chỉ xuất hiện dưới một item. Hai câu con viết chữ thường đầu dòng; câu đầu **không có dấu kết**, câu cuối có dấu chấm.
- **LaTeX:** `enumitem` cấp 2.

## M11: Bài tập

### CMP-16 `[NEW]`: Hộp số câu mở rộng

| Biến thể | Cấu tạo `[EXACT]` | Ý nghĩa ghi trên trang |
|---|---|---|
| **16A** | Khung STR-03, nền trắng, số COL-02; ≈28×22U (x 345–373) | Thử thách cho học sinh trung bình |
| **16B** | Nền đặc COL-02, số trắng; ≈28×23U (x 391–419) | Thử thách thêm cho học sinh khá hơn |

- **Đánh số:** số câu Ả Rập, không dấu chấm.
- **Hành vi** `[EXACT]`: đáy hộp thấp hơn baseline ≈5–6U, đỉnh cao hơn ≈17U. Hộp nằm inline và **không làm giãn dòng**. Hộp của câu thường chưa thấy. → WL-13.
- **LaTeX:** một node TikZ dùng chung, tham số `filled`, bọc `\smash`.

## M17: Vi chi tiết

| Chi tiết | Thẻ và nhãn |
|---|---|
| Dấu nháy cong: apostrophe `’`, nháy đơn `‘bad at maths’`, `‘training’` | `[NEW]` `[EXACT]` |
| `IGCSE®`, ký hiệu ® đặt chỉ số trên | `[NEW]` `[EXACT]` |
| Câu dẫn list kết bằng `:`, không có khoảng trắng phía trước | `[NEW]` `[EXACT]` |
| "e.g." đứng ngay trước hộp inline, không có dấu phẩy | `[NEW]` `[EXACT]` |

`[REFINED]` **Lỗi nghi vấn mới.** Theo GR-08, giữ nguyên văn:
- Chính tả và lặp từ: "to **asses** whether", "you **to to** assess".
- Khoảng trắng: "author **.**", "direct to&nbsp;&nbsp;websites" (hai dấu cách), "**sports men**".
- Gạch: "real**–**world" và "cross**–**over" dùng en dash thay hyphen; "thinking **-** all" dùng hyphen làm dấu ngắt.
- Câu chữ: "review of chapter's key points" (có vẻ thiếu "the"), "initial questions practice", "too easy, **say.**" (có vẻ câu bị cụt).

## M18: Quy tắc ẩn
1. `[NEW]` Dải vàng cố định; **tab và folio đổi theo phía ngoài**. Bằng chứng cho folio mới có một trang.
2. `[NEW]` COL-02 là màu nhấn duy nhất cho điều hướng và dấu hiệu: tab, folio, tiêu đề, vòng bullet, hộp số. Bullet cấp 2 lại **đen**. `[EXACT]`
3. `[NEW]` Trang này nêu tên các thành phần mà phần sau cần kiểm chứng: **Objectives, What's the point?, Chapter Check in, Notes and worked examples, Exercises, Technology boxes, Investigation and puzzle boxes, Consolidation, Summary and Check out, Review exercises**. Chưa cấp ID khi chưa thấy hình. → WL-12, WL-24.
4. `[NEW]` Chương 19 là **chương bổ sung**, ngoài khung chương trình Secondary 1. `[EXACT]` theo nội dung. Có kiểu trình bày riêng hay không: → WL-25.

---

# C. SCL v2 (DELTA)

*E = EXACT, S = ESTIMATED, H = HYPOTHESIS. Nguồn: P2 (trang PDF 5).*

### C1. Registry: chỉ dòng mới hoặc bị sửa

| ID | Thao tác | Thông số cốt lõi (U) | Trạng thái |
|---|---|---|---|
| GEO-PAGE | CONFLICT | Đang dùng 210×275; bằng chứng mới nghiêng về 195×255 | H |
| GEO-TEXT | REFINED | 913 là của TOC; trang lẻ có lề trái 84 | E |
| GEO-PCOL | NEW | Đầu cột tại 84 và 562; rộng 445 (đo ≥443); khe 33; baseline đầu 116 | E / S |
| VR-G | REFINED | Chỉ dùng cho ToC | E |
| VR-BODY | NEW | 24,13 | E |
| VR-PAR / PRELIST | NEW | +15 / +12 | S |
| VR-ITEM / HEAD / NOTE | NEW | +6 / baseline cách 30 / baseline cách 64 | E |
| TYP-BODY / BODY-B | NEW | Termes 19,88, thường / đậm | S |
| TYP-H-SANS | NEW | Sans rất đậm, COL-02, chữ hoa 15,5–16 | H (font) |
| TYP-SIGN / FOLIO / QNUM | NEW | Sans đậm; cao 13 / 14 / 13 | S / H |
| TYP-TOC-TAB | REFINED | Dùng chung cho mọi tab, 19,8 | S |
| STR-03 / 04 | NEW | 2 / 4 | S / E |
| CMP-01 | PROMOTED | Dùng cả ở Introduction | E |
| CMP-02 | CONFLICT | Phụ thuộc loại phần, không theo "trang đầu" | H |
| CMP-03 | PROMOTED + CONFLICT | Phía ngoài; rộng 428,5; cách mép 103,5; đệm chẵn 12, lẻ 17 | E / S |
| CMP-10 | NEW | Folio đĩa Ø51, tâm (1055,5; 1386,5) trên trang lẻ | E |
| CMP-11 | NEW | Tiêu đề sans trong cột | E |
| CMP-12 | NEW | Văn xuôi 2 cột, list ngắt giữa item | E |
| CMP-13 | NEW | Vòng Ø14, thụt chữ 29,5 | E |
| CMP-14 | NEW | Đĩa đen Ø9,5, thụt thêm 28 | E |
| CMP-15 | NEW | **Nhãn** – mô tả | E |
| CMP-16A/B | NEW | Hộp số rỗng / đặc ≈28×22–23 | E |
| CMP-17 | NEW | Nhãn, lời tác giả, chữ ký | E |

### C1b. Global Rules: delta

| ID | Thao tác | Quy tắc | Trạng thái |
|---|---|---|---|
| GR-05 | REFINED | Không folio **chỉ ở ToC**; trang thường dùng CMP-10 | E |
| GR-07 | REFINED | Thêm hình tròn (folio, bullet) và hộp góc vuông (số câu); vẫn phẳng | E |
| GR-10 | NEW | Ba họ chữ: Times (thân), slab (ToC, tab), sans (tiêu đề trong trang, folio, số câu, chữ ký) | E (phân nhóm) |
| GR-11 | NEW | Văn xuôi không thụt đầu đoạn, căn trái so le, không ngắt từ | E |
| GR-12 | NEW | Trang tĩnh được ép ngắt dòng và ngắt cột để trùng bản mẫu | Quy ước đề xuất |

### C2. Watchlist cho Phần 3 (Chapter page)

| ID | Cần kiểm chứng |
|---|---|
| WL-02 | Lề trang chẵn; trị `inner`/`outer` thật |
| WL-03 | Khổ in vật lý (210×275 hay 195×255); cột ghi chú lề |
| WL-04 | Nhịp quanh công thức và caption; VR-BODY, VR-PAR có giữ ở thân sách không |
| WL-05 | Trang mở chương: `openany`, header, folio |
| WL-06 | Màu mới, màu theo chương, tint |
| WL-07 | Font slab gốc |
| WL-08 | TYP-CH, TYP-SEC, TYP-CAP |
| WL-09 | Font toán |
| WL-11 | CMP-02 dùng cho loại phần nào; xử lý tiêu đề dài |
| WL-12 | Hộp sư phạm: cấu tạo, đánh số, ngắt trang |
| WL-13 | Hộp số câu **thường**; cấp (a), (b); khoảng cách giữa các câu |
| WL-14 | Thiết kế Consolidation, Summary, Review |
| WL-15 | Bảng, hình, đồ thị |
| WL-16 | Tham chiếu chéo, ngắt công thức, kết thúc lời giải |
| WL-17 | Lỗi nghi vấn ở TOC và P5: giữ hay sửa |
| WL-18 | Khoảng 2 trang từ mở chương đến mục .1 ở chương 11 và 12 |
| WL-19 | Cấu trúc Index |
| WL-20 *(mới, tách từ WL-10)* | Dải vàng, tab, folio ở thân sách và Index; chữ trên tab là gì |
| WL-21 *(mới)* | Hai cột có luôn bằng đáy không; parskip co giãn hay cố định |
| WL-22 *(mới)* | Folio trang chẵn; số 2–3 chữ số trong đĩa Ø51 |
| WL-23 *(mới)* | CMP-11 khi đứng giữa trang hoặc dài 2 dòng |
| WL-24 *(mới)* | Hình thức Objectives, What's the point?, Chapter Check in |
| WL-25 *(mới)* | Chương 19 có kiểu riêng không |

---

**Mức sẵn sàng:** SCL v1 cùng Delta này đủ để thử dựng bố cục TOC và Introduction. Tôi chưa biên dịch hay chồng ảnh để so, nên **chưa thể khẳng định đạt trên 95%**. Chênh lệch lớn nhất sẽ nằm ở font slab, font sans và khổ giấy. Bộ delta này cũng chưa đủ cho thân chương.

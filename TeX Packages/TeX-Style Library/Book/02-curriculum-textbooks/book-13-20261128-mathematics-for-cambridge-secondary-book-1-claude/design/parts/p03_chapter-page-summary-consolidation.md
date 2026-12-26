<!-- Đặc tả thiết kế — Phần 3/4. Nguồn mẫu: raw/3, 4, 5: trang PDF 7, 32–37, 49.
     Bản ghi theo thời điểm phân tích: trị số có thể bị phần sau thay thế. Chưa hợp nhất (CHECKPOINT). -->

# PHẦN 3: CHAPTER PAGE, SUMMARY, CONSOLIDATION (DELTA so với SCL v2)

**Chế độ:** `DELTA`. Cả 8 ảnh đều **trùng điểm ảnh** với trang tương ứng của file đầy đủ, nên số trang là chắc chắn.

| Loại | Trang |
|---|---|
| Mở chương | 7, 37, 49 (chương 1, 2, 3) |
| Consolidation | 32 (chẵn), 33 (lẻ) |
| Summary | 34 (chẵn), 35 (lẻ), 36 (chẵn) |

Đơn vị là U = paperwidth/1104, khổ làm việc 210×275. `[E]`, `[S]`, `[H]` là EXACT, ESTIMATED, HYPOTHESIS.

---

# A. GIẢI MÃ WATCHLIST

| WL | Trạng thái | Kết quả |
|---|---|---|
| WL-02 | `[RESOLVED]` | **Lề trong 84U, lề ngoài 101U, khối chữ rộng 919U**, đối xứng gương |
| WL-03 | `[OPEN]` | Bằng chứng cho 195×255 mạnh hơn (CF-15) |
| WL-04 | `[OPEN]`, giải một phần | Baseline 24U giữ trong mọi hộp. Chưa thấy caption và công thức riêng dòng trong bài giảng |
| WL-05 | `[RESOLVED]` về thiết kế | Trang mở chương phủ màu kín, không dải chạy và tab, **có folio**. Trang trắng đệm: WL-26 |
| WL-06 | `[OPEN]`, giải một phần | **Mỗi chương một bộ màu**, có công thức tint. Mới thấy 3 bộ; CMYK chưa biết |
| WL-07 | `[OPEN]` | Đã thấy chữ slab cỡ lớn nhưng vẫn chưa xác định được font |
| WL-08 | `[OPEN]`, giải một phần | Có TYP-CH và các tiêu đề hộp. Còn SEC, CAP |
| WL-09 | `[OPEN]`, giải một phần | Có ký hiệu toán, phân số, dấu âm nâng cao |
| WL-11 | `[RESOLVED]` về phạm vi dùng | CMP-02 dùng cho cả Consolidation. Tiêu đề dài: WL-31 |
| WL-12 | `[OPEN]`, giải một phần | Có hộp khung tab và khối xám. Chưa thấy Technology, Investigation |
| WL-13 | `[RESOLVED]` | Số câu thường **không đóng hộp**; ý con dùng `a b c`, `i ii` |
| WL-14 | `[OPEN]`, giải một phần | Consolidation và Summary đã xong. Còn Review |
| WL-15 | `[OPEN]`, giải một phần | Có bảng, trục số, hình tô, ảnh. Chưa thấy đồ thị và caption |
| WL-16 | `[OPEN]`, giải một phần | Có tham chiếu "Question **16**" |
| WL-17 | `[OPEN]` | Thêm lỗi nghi vấn (M17) |
| WL-18, 19 | `[OPEN]` | Chưa xuất hiện |
| WL-20 | `[RESOLVED]` cho thân chương | Dải theo màu chương có hoạ tiết; tab ghi "số + tên chương". Index: WL-19 |
| WL-21 | `[RESOLVED]` cho khối bài tập | Hai khối **không buộc bằng đáy** (lệch tới 107U) |
| WL-22 | `[RESOLVED]` | Folio chẵn có tâm (50; 1386); số 2 chữ số vừa đĩa. Số 3 chữ số: WL-32 |
| WL-23, 25 | `[OPEN]` | Chưa xuất hiện |
| WL-24 | `[RESOLVED]` | Trang mở chương gồm Objectives, What's the point?, Before you start (có "Check in") |

---

# B. NHẬT KÝ DELTA

## M01: Hình học và lưới

### GEO-TEXT `[PROMOTED]`: `ESTIMATED → EXACT`

| | Mép trái khối | Mép phải khối | Lề trong | Lề ngoài |
|---|---|---|---|---|
| Trang lẻ (33) | 84 | 1003 | **84** | **101** |
| Trang chẵn (32) | 101 | 1020 | **84** | **101** |

- Ở 210 mm: lề trong **15,98 mm**, lề ngoài **19,21 mm**, khối chữ **174,81 mm**.
- `[PROMOTED]` `twoside`: `ESTIMATED → EXACT`.
- `[REFINED]` GEO-PCOL: hai cột **442U**, khe **35U** (442 + 35 + 442 = 919). Giá trị này thay cho 445/33.
- `[NEW]` Vùng thân trên trang nội dung bắt đầu tại y=**100–101U**. Đáy thấp nhất quan sát được là ≈**1298U**. Khối không bị kéo giãn cho đầy trang. `[E]`
- `[CONFLICT]` **CF-10:** TOC đo được 911–913U. **Nguyên nhân:** mép phải của TOC là số trang, thụt hơn mép khối chữ khoảng 6–7U. **Quy tắc:** mọi trang dùng 919U; riêng ToC thêm `rightskip` ≈6U.

## M03: Màu

### Bộ màu theo chương `[NEW]` `[E]` theo điểm ảnh

| Bộ | ID nền (base) | ID nhấn (accent) |
|---|---|---|
| Frontmatter | COL-01 `#FFDE2F` | COL-02 `#015584` |
| Chương 1 | **COL-05** `#A8CF3E` | COL-02 (đo được `#005985`, lệch ≤4 mức do ảnh) |
| Chương 2 | **COL-06** `#FAA725` | **COL-07** `#234CA2` |
| Chương 3 | **COL-08** `#5AC6C8` | **COL-09** `#B83135` |

### Công thức tint `[NEW]` `[S]`, khớp cả 3 chương trong khoảng ±5 mức

| Token | Công thức | Dùng cho | Mẫu ch.1 / ch.2 / ch.3 |
|---|---|---|---|
| **TINT-PANEL** | `base!42!white` | Nền hộp, panel trái | `#D9E8AF` / `#FED9A2` / `#BFE5E6` |
| **TINT-CHECK** | `base!23!white` | Panel Check in, Check out | `#EAF3D4` / `#FFEACD` / `#DDF1F0` |
| **TINT-PATTERN** | `base!81!white` | Hoạ tiết trên nền | `#B8D762` / `#FBB64F` / `#81CFD1` |

### Màu nội dung `[NEW]`

| ID | HEX | Vai trò |
|---|---|---|
| COL-10 | `#E3DEDB` | Nền khối bài tập (xám ấm) |
| COL-11 / 12 | `#8AC5DD` / `#C2DFED` | Cột đậm / nhạt của bảng |
| COL-13 | `#B7DDC8` | Vùng tô trong hình toán |
| COL-14 | ≈`#BD2934` `[S]` | Mũi tên, chữ nhấn đỏ |

- COL-10 đến COL-13 mới chỉ thấy ở chương 1. Chưa rõ chúng có đổi theo chương không. → WL-27.

```latex
\colorlet{mcsPanel}{mcsBase!42!white}
\colorlet{mcsCheck}{mcsBase!23!white}
\colorlet{mcsPattern}{mcsBase!81!white}
% \mcsChapterTheme{<base>}{<accent>}: đặt lại mcsBase, mcsAccent mỗi chương
```

### Xung đột màu
- `[CONFLICT]` **CF-05 (CMP-01):** dải đầu trang không luôn vàng. Ở chương 1 nó là COL-05, có hoạ tiết số "1".
  - **Nguyên nhân:** khác ngữ cảnh, và là chủ ý định vị theo chương.
  - **Quy tắc:** dải = `base`. Frontmatter không có hoạ tiết. Hoạ tiết số chương mới xác nhận ở chương 1.
- `[CONFLICT]` **CF-06 (COL-02):** COL-02 không phải màu nhấn toàn sách. **Quy tắc:** tab, folio, tiêu đề, viền, bullet vòng và số câu dùng `accent`. Từ nay mọi chỗ SCL cũ ghi COL-02 cho các thành phần này phải hiểu là `accent`.

## M04: Typography

| ID | Thẻ | Dùng cho | Font thế và trị số (U) |
|---|---|---|---|
| TYP-BODY | `[PROMOTED]` `ESTIMATED → EXACT (cỡ)` | Chữ trong hộp và bài tập | Termes **19,91 ± 0,07** (7 dòng, 4 trang); baseline 24 |
| **TYP-BOXSANS** | `[NEW]` | Objectives, What's the point? | Sans thường, đen; Libre Franklin Regular ≈**18,8** (±0,4, chưa khớp metric); baseline 24 |
| **TYP-CH** | `[NEW]` | Tên chương | Slab đậm, accent; Bonum Bold **49,0 ± 0,3** (sai lệch giữa các chuỗi 0,5%) |
| **TYP-BOXTAB** | `[NEW]` | Chữ trên tab hộp | Slab đậm trắng; Bonum Bold ≈**31,4** |
| **TYP-RUNCH** | `[NEW]` | Tab chạy của chương | Số **đậm** (dáng sans đậm) + tên **slab thường** ≈16,5, trắng |
| **TYP-PANEL-H** | `[NEW]` | "You should know …", "Check in/out" | Sans rất đậm, đen, ≈22 |
| TYP-H-SANS | `[REFINED]` | Thêm "Exercise 1" (accent) | ≈23,9, khớp cỡ của "About this book" |
| **TYP-NUM** | `[NEW]` | Số câu | Sans đậm, **accent** |
| **TYP-SUB** | `[NEW]` | `a b c`, `i ii` | Sans đậm, **đen** |
| **TYP-TABLE** | `[NEW]` | Chữ trong bảng | Sans hẹp, đen; chữ hoa ≈11 (tr.32) và ≈12,5 (tr.33) `[S]` |
| **TYP-MATH** | `[NEW]` | Toán | Times; biến *nghiêng*, số và toán tử đứng |
| **TYP-HAND** | `[NEW]` | Bóng thoại | Kiểu viết tay `[H]` |

- `[CONFLICT]` **CF-09:** bề rộng chữ suy ra cỡ "Consolidation" là 33,1U, còn "Contents" là 30,8U, nhưng **chiều cao chữ hoa bằng nhau** (≈23U).
  - **Nguyên nhân:** font thế Bonum không giữ đúng tỉ lệ rộng của font gốc trên chuỗi ngắn.
  - **Quy tắc:** TYP-TOC-HERO, dùng chung cho mọi CMP-02, chốt ≈**32U**. Trang tĩnh có thể chỉnh bề rộng riêng từng chuỗi.

## M05: Nét và hiệu ứng

| ID | Thẻ | Thông số |
|---|---|---|
| **STR-05** | `[NEW]` `[E]` | Đường **chấm** ngăn hàng: chấm 2U, chu kỳ 4U, dày 2U, màu accent |
| **STR-06** | `[NEW]` `[E]` | Viền hộp và vạch chia panel: **4U**, liền, accent |
| **STR-07** | `[NEW]` `[S]` | Kẻ bảng ≈1U, xám đậm |
| **FX-01** | `[NEW]` `[S]` | Bóng đổ mềm của thẻ trắng: lệch xuống, nhoè ≈8U |
| **FX-02** | `[NEW]` `[E]` | Ảnh nghiêng **≈7° theo chiều kim đồng hồ**, viền trắng ≈7U, có bóng; băng dính bán trong suốt ≈133×30U |

`[CONFLICT]` **CF-07 (GR-07):** kết luận "không có bóng" bị bác bỏ. **Nguyên nhân:** TOC và Introduction không dùng trang trí dạng ảnh. **Quy tắc:** giao diện cấu trúc thì phẳng; chỉ thẻ mở chương và ảnh dán dùng FX-01 và FX-02.

## M06: Thành phần chạy trang

### CMP-03: tab chạy của chương `[REFINED]`
- Nội dung gồm **số chương + tên chương**, lấy tự động theo chương. `[E]`
- `[CONFLICT]` **CF-08:** hình học tab khác frontmatter.

| Ngữ cảnh | x | y | Rộng |
|---|---|---|---|
| Frontmatter, chẵn / lẻ | 102–531 / 571–999 | 37–73 | ≈429 |
| Chương, **chẵn** | **102–503** | **34–70** | **401** |
| Chương, lẻ | 571–999 | 34–70 | 428 |

  - **Nguyên nhân:** chưa xác định; có thể do các trang master dựng riêng. `[H]`
  - **Quy tắc:** khai 4 preset `{front,chapter} × {even,odd}`, không suy bằng phép đối xứng.
- `[PROMOTED]` CF-03: ở tab chương, đệm chữ phía ngoài là **17U cả hai bên**. Trị 12U chỉ còn là ngoại lệ của tab "Contents".

### CMP-10: folio `[PROMOTED]` `HYPOTHESIS → EXACT`
- Trang chẵn: tâm (50; 1386). Trang lẻ: tâm (1055,5; 1386,5). Đường kính 50–51U.
- Nền đĩa theo **accent** của chương.

## M07 và M08: Mở chương

**Công thức trang** (3/3 giống nhau, mỗi chương đúng 1 trang):
`CMP-18 → CMP-19 → CMP-20 + CMP-21 → Objectives → What's the point? → Before you start → CMP-10`

### CMP-18 `[NEW]`: Nền hoạ tiết toàn trang
- **Cấu tạo:** nền `base` tràn lề, trên đó là chữ số chương cỡ rất lớn dạng viền lồng, màu TINT-PATTERN, lặp nhiều lần. `[E]` Bước lặp ngang ở chương 1 ≈**285U** `[S]`.
- **Đánh số:** hình dạng hoạ tiết theo số chương.
- **Hành vi:** neo theo trang, không có CMP-01 hay CMP-03.
- **LaTeX:** dùng **asset PDF vector** cho từng chương. Dựng hoạ tiết bằng chữ sẽ không đạt độ trùng khớp.

### CMP-19 `[NEW]`: Thẻ trắng
- **Cấu tạo:** x=**84–1003**, y=**83–1361** (≈919×1278U), góc bo ≈40U `[S]`, có FX-01. `[E]` cho vị trí.
- **Đánh số:** không.
- **Hành vi:** vị trí như nhau trên 3 trang lẻ; rộng đúng bằng khối chữ trang lẻ. Bản trang chẵn chưa thấy. → WL-26.
- **LaTeX:** TikZ overlay; bóng bằng `shadows.blur`.

### CMP-20 `[NEW]`: Số chương trang trí
- **Cấu tạo** `[E]`: ba lớp gồm viền ngoài `base`, vòng trắng, lõi `base`. Đỉnh y=109–112, đáy 228–232 (cao ≈118U), mép trái x=132–136. Mép phải đổi theo chữ số: 182 / 221 / 216.
- **Đánh số:** Ả Rập, không dấu chấm.
- **Hành vi:** chữ dạng tròn, không thuộc các họ chữ khác. Số 2 chữ số chưa thấy. → WL-28.
- **LaTeX:** asset vector cho từng số.

### CMP-21 `[NEW]`: Tên chương
- **Cấu tạo** `[E]`: TYP-CH, màu accent. x = mép phải số chương **+26 đến 33U**.
- **Đánh số:** số nằm ở CMP-20.
- **Hành vi:**
  - `[CONFLICT]` **CF-14:** baseline dao động ≈224–231U. **Nguyên nhân:** nhiều khả năng đặt tay. **Quy tắc:** baseline = đáy CMP-20, chênh tối đa 4U.
  - Tên dài nhất đã thấy kết thúc ở x=904. Cách xuống dòng chưa biết. → WL-28.
- **LaTeX:** node neo `base west` theo chiều rộng đo được của số.

### CMP-22 `[NEW]`: Hộp khung có tab đè
Đây là thành phần dùng cho Objectives, What's the point?, Before you start và Summary.

- **Cấu tạo** `[E]`: khung STR-06, nền TINT-PANEL, góc bo ≈30–33U `[S]`. Tab đặc màu accent cao **49–50U**, bo ≈16U `[S]`, quầng trắng ≈4U, chữ TYP-BOXTAB căn trái.

| Thông số | **22A: mở chương** | **22B: Summary** |
|---|---|---|
| Khung ngoài, x | 130–975 (845) | chẵn 101–1024; lẻ 84–1006 (≈923) |
| Tab, x | 117–443 (326, cố định) | 100–293 (193) |
| Tab so với mép trái khung | Nhô ra **13U** | Bằng mép |
| Đỉnh tab so với đỉnh khung | Cao hơn 2–9U | Cao hơn **20U** |
| Đệm chữ trái | 17U | 17U |

- Ở 22A, độ nhô tab đo được là Objectives 7U, What's the point? 9U, Before you start 2–6U. Sai lệch này nhiều khả năng do đặt tay; giá trị làm việc là 7U.
- **Đánh số:** tab không đánh số.
- **Hành vi** `[E]`:
  - Chiều cao tự co theo nội dung.
  - Với hộp Objectives: baseline đầu cách đỉnh khung ≈**75U**; baseline cuối cách đáy ≈**33U**.
  - Khoảng từ đáy hộp trên đến đỉnh tab dưới là **42–47U**. Có thể tới 72U khi ảnh chen vào.
  - Khung rộng hơn khối chữ ≈3U (923 so với 919).
- **LaTeX:** `tcolorbox` với `enhanced`, `attach boxed title to top left={xshift=..., yshift=...}`; hoặc macro TikZ khi cần toạ độ tuyệt đối.

**Ba nội dung của 22A:**

| Hộp | Bố cục bên trong |
|---|---|
| Objectives | TYP-BOXSANS, 2 cột; cột 1 có bullet x=162, chữ 190; cột 2 có bullet 570, chữ 598 |
| What's the point? | TYP-BOXSANS một cột bên trái (x=162); CMP-26 bên phải |
| Before you start | CMP-23 |

- `[REFINED]` CMP-12: trong Objectives, **một item được ngắt giữa chừng** từ cột 1 sang cột 2 (chương 1). `[E]`
- `[REFINED]` CMP-13: bullet vòng Ø≈13U màu accent; item cách nhau 24 + 6U, đúng VR-ITEM.
- `[CONFLICT]` **CF-11 (GR-11):** chương 2 có gạch nối "mean-/ings". **Nguyên nhân:** cột hẹp, nhiều khả năng ngắt tay. **Quy tắc:** mặc định tắt gạch nối; chỉ cho phép ngắt thủ công bằng `\-`.
- `[CONFLICT]` **CF-12 (CMP-14):** cấp 2 có ba kiểu marker. **Nguyên nhân:** khác ngữ cảnh.

| Biến thể | Ngữ cảnh | Marker | Vị trí |
|---|---|---|---|
| 14A | Introduction | Đĩa đen Ø9,5U | Thẳng mép chữ cấp 1 |
| 14B | Objectives | `–` đen | Thẳng mép chữ cấp 1; chữ thụt thêm 16U |
| 14C | BYS và Summary | Chấm nhỏ **accent** | Dưới đề mục số |

### CMP-23 `[NEW]`: Panel đôi
- **Cấu tạo** `[E]`: hai panel trong một khung CMP-22. Trái nền TINT-PANEL, tiêu đề "You should know …". Phải nền TINT-CHECK, tiêu đề "Check in" hoặc "Check out". Vạch chia STR-06 chạy hết chiều cao.
- **Đánh số:** số 1…n, hai bên dùng **cùng dãy số**.
- **Hành vi:** tỉ lệ chia là tham số.

| Ngữ cảnh | Rộng trái / phải (U) |
|---|---|
| Summary, cả 3 trang | **637 / 284**, cố định (≈69/31) |
| BYS chương 1 và 3 | ≈417 / 430 |
| BYS chương 2 | ≈556 / 292 |

- Trong Summary: số trái tại khung + ≈33U, chữ tại số + 34U.
- **LaTeX:** hai `minipage[t]`, nền và vạch chia vẽ bằng TikZ sau khi đo chiều cao.

### CMP-24 `[NEW]`: Hàng đồng bộ
- **Cấu tạo** `[E]`: đường STR-05 chạy ngang **cả hai panel**, từ khung trái + 33–34U đến khung phải − 22–23U.
- **Đánh số:** mỗi hàng là một cặp số *n* ↔ *n*.
- **Hành vi** `[E]`:
  - Hai mục cùng số bắt đầu cùng độ cao (lệch ≤2U).
  - Chiều cao hàng đủ cho bên dài hơn, có thể thêm khoảng trống tuỳ ý.
  - Baseline đầu hàng cách đường chấm phía trên ≈25–29U.
  - Chỉ quan sát thấy ngắt trang **giữa các hàng**.
  - Trong BYS với một cặp mục thì không có đường chấm.
- **LaTeX:** `\mcsPair{trái}{phải}` đo hai box rồi lấy chiều cao lớn hơn. Chia trang **thủ công**. `tcolorbox sidebyside` không ngắt trang được.

### CMP-25 `[NEW]`: Nút tiếp trang
- **Cấu tạo** `[E]`: đĩa accent Ø≈26U, quầng trắng 2–3U, mũi tên trắng.
- **Đánh số:** không.
- **Hành vi** `[E]`:

| Nút | Điều kiện | Vị trí |
|---|---|---|
| ▷ | Hộp còn tiếp trang sau | Trên viền **phải**, tâm cao hơn đáy khung 27–30U (BYS chương 1 ≈13U) |
| ◁ | Hộp tiếp từ trang trước | Trên viền **trái**, tâm thấp hơn đỉnh khung ≈30U |

  - Không đổi bên theo trang chẵn lẻ.
  - Tab tên chỉ có ở mảnh đầu.
  - Trang giữa có cả hai nút; trang cuối chỉ có ◁.
  - Before you start trên cả 3 trang mở chương có ▷, nên **hộp này tiếp sang trang sau**.
- **LaTeX:** ba kiểu mảnh `first/middle/last`.

### CMP-26 `[NEW]`: Ảnh dán
- **Cấu tạo:** ảnh chữ nhật rộng ≈**385U** với FX-02.
- **Đánh số:** không có số, không có caption. `[E]`
- **Hành vi** `[S]`:
  - Đè lên hộp What's the point?.
  - Góc trên trái cao hơn đỉnh khung ≈30U; mép phải cách viền phải ≈37U.
  - Chiều cao co theo hộp: ≈209U khi hộp cao 199U, ≈285U khi hộp cao ≈257U.
  - Đáy ảnh vượt đáy khung.
- **LaTeX:** một node TikZ với `rotate=-7`; băng dính là hình chữ nhật có `opacity`.

## M11 và M12: Consolidation và Summary

**Cuối chương 1:** Consolidation (tr.32–33), Summary (tr.34–36), rồi mở chương 2 (tr.37). `[E]`

### CMP-02 `[PROMOTED]` và `[REFINED]`
- `HYPOTHESIS → EXACT`: CMP-02 dùng cho tiêu đề phần, gồm **Contents và Consolidation**.
- **Quy tắc hình học mới:** hộp viền **rộng bằng một cột** (441–443U), thanh đặc kéo đến **mép phải khối chữ** (x=1020 trên trang chẵn).
- Điều này giải thích phần "vượt lề 7U" đo được ở Phần 1.
- Màu theo accent; y=101–157, thanh y=117–141.
- Summary **không** dùng CMP-02 mà dùng CMP-22B.

### CMP-27 `[NEW]`: Khối bài tập nền xám
- **Cấu tạo** `[E]`: hình chữ nhật COL-10 **góc vuông**, không viền, rộng đúng một cột (442U).
  - Trang có tiêu đề CMP-02: đỉnh khối y=172, cách đáy hộp tiêu đề 15U.
  - Trang tiếp theo: đỉnh y=100.
- **Đánh số:** "Exercise 1" (CMP-11B).
- **Hành vi** `[E]`:
  - Hai cột là hai khối độc lập, đáy tự nhiên (1264/1269 và 1298/1191).
  - Một câu **được phép tách giữa hai khối**: câu 6 có bảng ở khối trái, còn ảnh và ý a–d ở khối phải.
  - Tiêu đề "Exercise" chỉ có ở khối đầu; lề trong ≈18U, baseline ≈ đỉnh khối + 33U.
  - Ở khối tiếp theo, baseline dòng đầu ≈ đỉnh khối + 31U.
- **LaTeX:** `tcolorbox` với `sharp corners, boxrule=0pt`, đặt trong hai cột có ngắt tay.

### CMP-11 `[REFINED]`: biến thể 11B
"Exercise *n*": TYP-H-SANS, màu accent, nằm trong CMP-27.

### CMP-28 `[NEW]`: Danh sách câu hỏi và ý con
- **Cấu tạo** `[E]`, toạ độ tính từ mép trái khối:

| Thành phần | Vị trí |
|---|---|
| Số câu | **Căn phải** tại +39–40U |
| Đề bài | +50–51U |
| Nhãn ý con | +51U |
| Nội dung ý con | +85U |

- **Đánh số:** câu 1…21 **liên tục qua cột và trang**; ý con a…l; ý cấp ba dùng i, ii… (đến ix ở chương 2).
- **Hành vi** `[E]`:
  - Ý con xếp 1, 2 hoặc 3 cột với tab tuỳ nội dung.
  - Với 2–3 cột thì đọc **theo hàng**. Danh sách một cột đọc từ trên xuống.
  - Ví dụ tab 3 cột (nhãn / nội dung, tính từ mép khối 84): 51/85, 183/214, 317/347.
- **LaTeX:** `enumitem` cho cấp câu. Ý con dùng `tasks` hoặc `tabularx` khai số cột cho từng câu.

**Phân biệt:** CMP-16A/B (đóng hộp) là câu mở rộng. CMP-28 là câu thường. Không thấy hộp CMP-16 trên 8 trang này.

## M02: Nhịp dọc (bổ sung)

| ID | Thẻ | Quy tắc |
|---|---|---|
| VR-BODY | `[PROMOTED]` | **24U** trong hộp, khối bài tập, Summary |
| VR-ITEM | `[REFINED]` | +6U cũng áp dụng cho danh sách phép tính trong Check out (bước 30U) |
| **VR-Q** | `[NEW]` `[E]` | Giữa hai câu trong CMP-27: **+11–12U** |

`[REFINED]` Ý con liền nhau trong CMP-27 cách đúng 24U, không cộng thêm.

## M13 và M14: Toán, bảng, hình

### Toán `[NEW]` `[E]`
- **Số âm dùng dấu trừ ngắn nâng cao** (⁻2) và khác với phép trừ (−). Đây là quy ước nội dung, phải giữ.
  ```latex
  \newcommand{\ng}[1]{{}^{\scalebox{0.6}[1]{$-$}}#1} % kích thước cần hiệu chỉnh bằng chồng ảnh
  ```
- Trong hình trục số, dấu âm nâng cao có dáng dài hơn ở một số hình (tr.35, mục 8). Nhãn cung "–3", "–5" lại dùng gạch đặt ngang giữa dòng.
- Toán tử `+ − × ÷ =` có khoảng đệm hai bên theo kiểu toán.
- **Phân số có hai cỡ:** chữ số cỡ đầy đủ khi đứng làm đề bài (3/10); cỡ nhỏ khi nằm trong dòng và trong hỗn số (1⁶⁄₁₀).
- Ô cần điền là **□ rỗng**, cạnh ≈14U `[S]`.
- Nhóm nghìn **không nhất quán**: có "48 653" và "574 516" (khoảng hẹp), cũng có "92146" và "234814" (liền). Giữ nguyên.

### CMP-29 `[NEW]`: Bảng dữ liệu
- **Cấu tạo** `[E]`: lưới kẻ đủ bằng STR-07; **tô xen theo cột** COL-11 và COL-12, không xen theo hàng. Dòng tiêu đề không in đậm, không tô khác.

| Mẫu | Rộng × cao | Cao mỗi hàng | Căn lề |
|---|---|---|---|
| Tr.32 (4 cột, 8 hàng) | ≈379×178U | ≈22U | Trái |
| Tr.33 (2 cột, 5 hàng) | ≈361×145U | ≈29U | Giữa |

- **Đánh số:** không số, không caption.
- **Hành vi:** nằm trong luồng của câu hỏi.
- **LaTeX:** `tabularray` với `colspec` và màu theo cột. Không dùng `booktabs`.

### CMP-30 `[NEW]`: Hình toán nội dòng
- **Cấu tạo** `[E]`: nét đen mảnh, vùng tô COL-13 hoặc xanh nhạt; mũi tên chỉ giá trị màu COL-14; nhãn Times. Gồm trục số, thang đo, hình chia phần, sơ đồ nút, cung nhảy. Ô giá trị trên trục số có nền xanh nhạt và viền đen.
- **Đánh số:** không.
- **Hành vi:** không float, không caption.
- **LaTeX:** TikZ với một bộ style chung.

### CMP-31 `[NEW]`: Nhân vật và bóng thoại
- **Cấu tạo** `[E]`: tranh vẽ nhân vật + bóng trắng bo góc, viền đen, chữ TYP-HAND.
- **Đánh số:** không.
- **Hành vi:** nằm cạnh hình mà nó giải thích.
- **LaTeX:** asset ảnh. Bóng thoại có thể dựng bằng TikZ `callouts`.

## M17: Vi chi tiết
- `[NEW]` `[E]` Tham chiếu chéo: "Question **16**", chữ "Question" thường, số sans đậm đen.
- `[NEW]` `[E]` "*For example:*" in nghiêng, đứng riêng một dòng.
- `[NEW]` `[E]` Thuật ngữ in đậm trong câu: **commutative law**, **associative law**, **distributive law**.
- `[NEW]` `[E]` Chữ đầu trong BIDMAS tô đỏ.
- `[NEW]` `[E]` Chữ số được hỏi được gạch chân.
- `[NEW]` `[E]` Tiêu đề "You should know …" có dấu ba chấm, cách chữ trước một khoảng.
- `[REFINED]` **Lỗi nghi vấn** (WL-17):
  - Tr.34, Check out mục 1: **nhãn "c" xuất hiện hai lần**.
  - Tr.34: "depending how many zeros" có vẻ thiếu "on".
  - Tr.36: "a sum&nbsp;&nbsp;is" có hai dấu cách.
  - Tr.36, mục 12d: "−14" dùng dấu trừ thường thay vì dấu âm nâng cao.

## M18: Quy tắc ẩn và xung đột khác
1. `[NEW]` Một biến chủ đề chương điều khiển nền mở chương, dải chạy, tint, accent và folio.
2. `[CONFLICT]` **CF-13:** Introduction gọi là "Chapter Check in", còn trang thật ghi tab "Before you start" và tiêu đề panel "Check in". **Nguyên nhân:** lời giới thiệu gọi theo chức năng. **Quy tắc:** chuỗi hiển thị lấy theo trang thật.
3. `[NEW]` "You should know ↔ Check" xuất hiện ở đầu chương (*in*) và cuối chương (*out*), cùng dùng CMP-23.
4. `[CONFLICT]` **CF-15 (GEO-PAGE):** chữ thân 19,91U và baseline 24,0U ở khổ 195×255 cho **9,97 / 12,02 bp**, gần như đúng **10/12**. Ở 210×275 là 10,74 / 12,94 bp.
   - **Nguyên nhân:** 210×275 chỉ là khổ chọn tạm.
   - **Quy tắc:** vẫn giữ lựa chọn của bạn và giữ mọi số theo U. Tôi đánh giá 195×255 khả năng cao hơn rõ rệt `[S]`; nên đo bản in trước khi đóng băng `.cls`.

---

# C. SCL v3 (DELTA)

### C1. Registry

| ID | Thao tác | Cốt lõi (U) | TT |
|---|---|---|---|
| GEO-PAGE | CONFLICT | Giữ 210×275; bằng chứng nghiêng mạnh về 195×255 | H |
| GEO-TEXT | PROMOTED | Trong 84, ngoài 101, rộng 919; đỉnh thân 100 | E |
| GEO-PCOL | REFINED | 442 + 35 + 442 | E |
| VR-BODY / ITEM / Q | PROMOTED / REFINED / NEW | 24 / +6 / +12 | E |
| COL-01, 02 | CONFLICT | Là bộ màu frontmatter; chương 1 dùng lại COL-02 | E |
| COL-05…09 | NEW | Base và accent chương 1–3 | E (điểm ảnh) |
| COL-10…14 | NEW | Xám, 2 màu bảng, mint, đỏ | E / S |
| TINT-PANEL / CHECK / PATTERN | NEW | base!42 / !23 / !81 | S |
| TYP-BODY | PROMOTED | Termes 19,91 | E (cỡ) |
| TYP-BOXSANS / PANEL-H / NUM / SUB / TABLE | NEW | Sans: 18,8 / 22 / số accent / ý con đen / hẹp | S / H |
| TYP-CH / BOXTAB / RUNCH | NEW | Slab: 49 / 31,4 / 16,5 | S / H |
| TYP-MATH / HAND | NEW | Times / viết tay | S / H |
| TYP-H-SANS | REFINED | Thêm "Exercise n" | S |
| TYP-TOC-HERO | CONFLICT | ≈32, dùng chung CMP-02 | S |
| STR-05 / 06 / 07 | NEW | Chấm 2/4; viền 4; kẻ bảng 1 | E / E / S |
| FX-01 / 02 | NEW | Bóng thẻ; ảnh nghiêng 7° | S / E |
| CMP-01 | CONFLICT | Dải = base; chương 1 có hoạ tiết số | E |
| CMP-02 | PROMOTED | Hộp rộng một cột + thanh đến mép khối chữ | E |
| CMP-03 | CONFLICT | 4 preset; tab chương y34–70; chẵn rộng 401 | E |
| CMP-10 | PROMOTED | Chẵn (50; 1386); màu accent | E |
| CMP-11 | REFINED | Thêm 11B | E |
| CMP-12 / 13 | REFINED | Item được ngắt qua cột trong hộp; vòng accent | E |
| CMP-14 | CONFLICT | 14A, 14B, 14C | E |
| CMP-18 / 19 / 20 / 21 | NEW | Nền, thẻ, số chương, tên chương | E / S |
| CMP-22A / B | NEW | Hộp khung tab đè | E |
| CMP-23 / 24 / 25 | NEW | Panel đôi, hàng đồng bộ, nút tiếp trang | E |
| CMP-26 | NEW | Ảnh dán | S |
| CMP-27 / 28 | NEW | Khối xám, danh sách câu hỏi | E |
| CMP-29 / 30 / 31 | NEW | Bảng, hình toán, bóng thoại | E |

### C1b. Global Rules (delta)

| ID | Thao tác | Quy tắc | TT |
|---|---|---|---|
| GR-07 | CONFLICT | Phẳng, trừ FX-01 và FX-02 | E |
| GR-10 | REFINED | Ba họ chữ chính; thêm số trang trí và chữ viết tay dạng asset hoặc cục bộ | E |
| GR-11 | CONFLICT | Tắt gạch nối mặc định, cho ngắt tay | E |
| GR-13 | NEW | Màu cấu trúc trong chương lấy từ bộ `base`/`accent` | E (chương 1–3) |
| GR-14 | NEW | Số âm dùng dấu nâng cao, khác dấu trừ | E |
| GR-15 | NEW | Hộp nhiều trang chia thủ công, đánh dấu bằng CMP-25 | E (hành vi nhìn thấy) |

### C2. Watchlist cho Phần 4

| ID | Cần kiểm chứng |
|---|---|
| WL-03 | Khổ in thật |
| WL-04 | Caption, công thức riêng dòng, nhịp trong bài giảng |
| WL-06 | Thứ tự bộ màu của 19 chương; CMYK |
| WL-07 | Font slab gốc (và font sans gốc) |
| WL-08 | TYP-SEC, TYP-CAP, cấp tiểu mục |
| WL-09 | Font toán trong bài giảng: phân số, căn, luỹ thừa |
| WL-12 | Hộp ví dụ, ghi chú, Technology, Investigation, Puzzle; cách ngắt trang |
| WL-14 | Review A, B, C |
| WL-15 | Đồ thị, hình học, caption |
| WL-16 | Tham chiếu chéo khác; trình bày lời giải và dấu kết thúc |
| WL-17 | Danh sách lỗi nghi vấn: giữ hay sửa |
| WL-18 | Khoảng 2 trang ở chương 11 và 12 |
| WL-19 | Index: dải, tab, số cột |
| WL-23 | CMP-11 giữa trang hoặc dài 2 dòng |
| WL-25 | Kiểu riêng của chương 19 |
| WL-26 *(mới)* | Mở chương trên **trang chẵn** (6, 8, 9…): vị trí thẻ, folio; có trang trắng đệm không |
| WL-27 *(mới)* | COL-10…13 có đổi theo chương không |
| WL-28 *(mới)* | Số chương 2 chữ số; tên chương dài |
| WL-29 *(mới)* | Trang ngay sau mở chương: phần tiếp của Before you start (▷ và ◁) |
| WL-30 *(mới)* | CMP-16 (câu đóng hộp) trong bài tập thật |
| WL-31 *(mới)* | CMP-02 với tiêu đề dài |
| WL-32 *(mới)* | Folio 3 chữ số |

---

## Mức sẵn sàng dựng lại
**Chưa thể cam kết trên 95%.** Tôi chưa biên dịch hay chồng ảnh để đo độ trùng. Theo đánh giá định tính:

| Phần | Tình trạng |
|---|---|
| Lề, cột, hộp, tab, màu nền | Đủ thông số để dựng và đem chồng ảnh hiệu chỉnh |
| Chữ | Times khớp tốt. **Slab và sans mới là font thế**, nên hình chữ và chỗ ngắt dòng sẽ lệch |
| Hoạ tiết nền, số chương, ảnh, tranh nhân vật | **Cần asset**; thông số chữ viết không thay được |
| Bên trong hộp (đệm từng hàng, tab của ý con, hình toán) | Phải đo riêng từng trang nếu cần trùng từng dòng |
| Bài giảng trong chương | Chưa phân tích; thuộc Chapter content |

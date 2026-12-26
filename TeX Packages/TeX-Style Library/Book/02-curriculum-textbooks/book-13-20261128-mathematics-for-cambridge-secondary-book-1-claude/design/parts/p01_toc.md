<!-- Đặc tả thiết kế — Phần 1/4. Nguồn mẫu: raw/1 (TOC): trang PDF 3–4.
     Bản ghi theo thời điểm phân tích: trị số có thể bị phần sau thay thế. Chưa hợp nhất (CHECKPOINT). -->

# PHẦN 1/N: GIẢI PHẪU MỤC LỤC (TOC)

*(Thư mục `raw/` có 7 file đánh số từ 1 đến 7, nên có thể N = 7.)*

## 0. Hiệu chuẩn

**Nguồn dữ liệu**
- File gồm 2 trang, khung trang 1104×1444 pt. Mỗi trang là **một ảnh JPEG 1104×1444 px** phủ kín. `[EXACT]`
- Lớp chữ trong PDF là chữ OCR trong suốt (font giả `Untitled`, cỡ nhảy 11–30 trong cùng một dòng). **Không dùng nó để suy ra font hay cỡ chữ.**
- Bạn không cung cấp Ground Truth. Màu và hình học được đo từ điểm ảnh.
- Tôi có mở file sách đầy đủ (322 trang) để đọc metadata, khổ trang 1–12 và so ảnh. Hai trang TOC **trùng điểm ảnh với trang PDF 3 và 4**. Tôi không phân tích nội dung phần khác. Dưới đây gọi hai trang là **P3** và **P4**.

**Đơn vị chuẩn:** `1U = \paperwidth / 1104`. Mọi kích thước ghi bằng U, nên khi đổi khổ giấy chỉ cần sửa một macro.

| Khổ giả định | Sai lệch tỉ lệ so với ảnh | 1U | Cỡ chữ mục / bước dòng |
|---|---|---|---|
| 210×275 mm (đang tạm dùng) | ~0,12% | 0,1902 mm = 0,5412 pt (TeX) | ≈10,17 / 14,1 pt |
| 195×255 mm | ~0,02% | 0,1766 mm = 0,5025 pt | ≈9,45 / 13,1 pt |

Cả hai đều `[HYPOTHESIS]`. Tỉ lệ ảnh không đủ để chọn giữa hai khổ. Các số "pt" bên dưới tính theo 210×275.

**Quy ước nhãn:** `[EXACT]` kèm số đo U nghĩa là đo trực tiếp trên ảnh, sai số ±1–2U (bán kính bo góc ±3U).

---

# A. KHUNG MASTER SPEC (địa chỉ cố định)

| Mã | Nhóm | Trạng thái sau Phần 1 |
|---|---|---|
| **M01** | Khổ trang, lề, lưới | Một phần |
| **M02** | Nhịp dọc (dòng, đoạn, công thức, float, list) | Chỉ có TOC |
| **M03** | Màu | 4 màu |
| **M04** | Typography | Chỉ TOC và tiêu đề TOC |
| **M05** | Nét và hình học | Một phần |
| **M06** | Running elements (header, footer, folio, tab, band) | Một phần |
| **M07** | Frontmatter và ToC | **Chính của Phần 1** |
| **M08** | Mở chương | Chưa xuất hiện |
| **M09** | Cấp mục (section, subsection) | Chỉ biết cách đánh số |
| **M10** | Hộp sư phạm (định nghĩa, ví dụ, ghi nhớ…) | Chưa xuất hiện |
| **M11** | Bài tập, Consolidation, Review | Chỉ biết tên |
| **M12** | Summary | Chỉ biết tên |
| **M13** | Toán (inline, display, ký hiệu) | Chưa xuất hiện |
| **M14** | Bảng, hình, đồ thị, caption | Chưa xuất hiện |
| **M15** | Danh sách | Chưa xuất hiện |
| **M16** | Backmatter và Index | Chỉ có mục "Index" trong ToC |
| **M17** | Vi chi tiết typography | Một phần |
| **M18** | Quy tắc ẩn và ngoại lệ | Một phần |
| **M19** | Kiến trúc `.cls` / `.sty` | Đề xuất sơ bộ |

---

# B. GIẢI PHẪU CHI TIẾT PHẦN 1

## Lớp 1: Khổ trang, lề, lưới, nhịp dọc

### M01. Hình học trang

| Thông số | P3 | P4 | Nhãn |
|---|---|---|---|
| Lề trái của khối chữ | 84U (16,0 mm) | 102U (19,4 mm) | `[EXACT]` |
| Lề phải của khối chữ | 107U (20,4 mm) | 91U (17,3 mm) | `[EXACT]` |
| Bề rộng khối chữ | 913U (0,827W) | 911U (0,825W) | `[EXACT]` |
| Độ rộng mỗi cột | 436U | 435U | `[EXACT]` |
| Khe giữa hai cột | 41U | 42U | `[EXACT]` |
| Baseline dòng đầu, tính từ mép trên | 205U | 113U | `[EXACT]` |
| Baseline thấp nhất | 1324U | 1311U | `[EXACT]` |

- **Chuẩn hoá để dựng:** khối chữ 913U = 436 + 41 + 436. `[ESTIMATED]`
- **In hai mặt:** khối chữ lệch giữa hai trang. Nếu P3 là trang lẻ (bên phải) thì lề trong ≈84–91U và lề ngoài ≈102–107U, tức `twoside`. `[HYPOTHESIS]` → WL-02.
- Vùng ghi chú lề: không có trên 2 trang này. `[CHƯA XUẤT HIỆN Ở PHẦN 1 → WL-03]`
- Bleed: dải vàng chạm mép trên. File không khai bleed (các box PDF trùng nhau), nên khi in cần tự thêm bleed. `[ESTIMATED]`

### M02. Nhịp dọc
- **Lưới baseline G = 26,05U (≈14,1 pt)**, khoảng 1,385 lần cỡ chữ mục. Khớp trên cả 4 cột; phần dư tối đa 3,1U, đo trên toạ độ OCR vốn có nhiễu. `[EXACT]`
- **Giữa hai khối:** luôn đúng một dòng trống, tức baseline cách nhau 2G. Quy tắc này áp dụng cho cả About, Review và Index. `[EXACT]`
- **Trong khối:** tên chương → mục đầu, dòng nối khi xuống dòng, và mục → mục đều cách đúng 1G. Chương không có đệm thêm. `[EXACT]`
- **Không dùng co giãn dọc.** Cột kết thúc ở độ cao tự nhiên: P3 có 39 và 44 ô dòng, P4 có 47 và 46 ô. Do đó dùng `\raggedbottom` và không dùng glue `plus`/`minus`. `[EXACT]` về hành vi nhìn thấy.
- **Khoảng đứng ở phần đầu trang:**

| Trang | Khoảng | Giá trị |
|---|---|---|
| P3 | Đáy dải vàng → đỉnh hộp tiêu đề | 46U |
| P3 | Đáy hộp (y=158) → baseline dòng đầu | 47U |
| P4 | Đáy tab (y=73) → baseline dòng đầu | 40U |

- `\parindent`, `\parskip`, khoảng quanh công thức, caption, list: `[CHƯA XUẤT HIỆN Ở PHẦN 1 → WL-04]`
- Mở chương và trang trắng đệm: chưa thấy trực tiếp (→ WL-05). Tuy vậy, số trang trong ToC cho thấy chương bắt đầu ở cả trang lẻ (7, 37, 49) lẫn trang chẵn (114, 132, 154, 162). Vậy nhiều khả năng sách dùng **`openany`**. `[ESTIMATED]`

### M07. Frontmatter và cấu trúc ToC
- ToC dài 2 trang, **không có folio, không có footer** trên cả hai. `[EXACT]`
- "About this book" ở trang 5, đánh số Ả Rập. `[EXACT]` Frontmatter có thể dùng chung dãy số với mainmatter, không có dãy La Mã, và ToC là trang 3–4. `[HYPOTHESIS]` → WL-01.
- **Không có dấu chấm dẫn**, không có đường kẻ giữa cột hay giữa các dòng. `[EXACT]`
- Chỉ có 2 cấp (chương, mục). Phân cấp bằng **kiểu chữ**; số mục thẳng lề với số chương. `[EXACT]`
- **Cấu trúc sách theo ToC** `[EXACT]`:
  - About this book (5).
  - Chương 1–6, rồi **Review A** (128).
  - Chương 7–12, rồi **Review B** (220).
  - Chương 13–18, rồi **Review C** (301).
  - Chương 19 (306), rồi **Index** (319).
- Số mục theo chương, từ 1 đến 19: `14, 3, 8, 4, 4, 2, 8, 3, 2, 3, 3, 5, 3, 4, 4, 3, 8, 3, 5`. `[EXACT]`
- Cả 19 chương đều kết thúc bằng **Consolidation → Summary**. `[EXACT]`

---

## Lớp 2: Design tokens

### M03. Màu

| ID | HEX (RGB) | Vai trò | Nhãn |
|---|---|---|---|
| **COL-01** | `#FFDE2F` (255,222,47) | Dải vàng đầu trang | Điểm ảnh `[EXACT]`; trị màu thiết kế gốc `[ESTIMATED]` |
| **COL-02** | `#015584` (1,85,132) | Chữ "Contents", viền hộp, thanh ngang, nền tab | Như trên |
| **COL-03** | `#000000` | Toàn bộ chữ mục lục và số trang | `[ESTIMATED]`: lõi nét ≈0, trung vị ≈43 do khử răng cưa |
| **COL-04** | `#FFFFFF` | Nền, chữ trên tab, viền quầng tab | `[EXACT]` |

- Không thấy biến thể pha nhạt hay đậm (`!NN!white`) trong TOC. Không tự đặt thêm. `[EXACT]`
- Công thức CMYK gốc chưa biết. → WL-06.

```latex
\definecolor{mcsYellow}{HTML}{FFDE2F} % COL-01
\definecolor{mcsBlue}{HTML}{015584}   % COL-02
```

### M04. Typography

**Cách nhận diện:** so bề rộng thực đo của nhiều dòng với metric của các font ứng viên. Độ lệch chuẩn của cỡ chữ suy ra càng nhỏ thì khớp càng tốt.

- **Chữ thường:** Times khớp rất sát (9 dòng, 18,78U ± 0,12). Hình chữ nhìn cũng là Times. Dùng **TeX Gyre Termes**. `[ESTIMATED]`
- **Chữ đậm:** là serif đậm kiểu **slab**, chưa xác định được họ font; nhóm Glypha/Serifa chỉ là phỏng đoán. `[HYPOTHESIS]`
  - **TeX Gyre Bonum Bold** khớp bề rộng tốt nhất trong các font đã thử (8 dòng, 18,67U ± 0,12), chiều cao chữ hoa 12,7U so với 12U đo được.
  - Nhưng **hình chữ không giống**: chân chữ của Bonum có bo nối, còn bản mẫu là chân vuông.
  - Roboto Slab Bold giống dáng hơn. Ở cỡ khớp bề rộng, chữ hoa cao 14,6U, tức cao quá. Muốn dùng phải thu nhỏ rồi kéo giãn ngang.
  - Vì vậy **chưa đạt mức "100%"** nếu không có font gốc. → WL-07.

| ID | Dùng cho | Font | Cỡ (U / pt) | Baseline | Màu |
|---|---|---|---|---|---|
| **TYP-TOC-HERO** | "Contents" ở P3 | Slab đậm (thế bằng Bonum Bold) | ≈30,8U / 16,7; chữ C cao 23U; chữ rộng 146U | Cách đỉnh hộp 41U | COL-02 |
| **TYP-TOC-TAB** | "Contents" ở P4 | Như trên | ≈19,6U / 10,6; chữ C cao 15U; chữ rộng 93U | Cách đỉnh tab ≈25U | COL-04 |
| **TYP-TOC-CH** | Số và tên chương, số trang chương; About; Review | Slab đậm | ≈18,7U / 10,1; chữ hoa cao 12U | 1G | COL-03 |
| **TYP-TOC-SEC** | Số và tên mục, số trang; Consolidation; Summary; Index | Times Regular | ≈18,8U / 10,2; chữ hoa cao ≈12,4U | 1G | COL-03 |
| **TYP-BODY, CH, SEC, CAP, MATH** | Nội dung sách | Chưa xuất hiện | | | → WL-08, WL-09 |

- Cả hai kiểu chữ mục có cỡ danh nghĩa gần bằng nhau (≈1,0×). Cấp chương nổi lên nhờ **độ đậm và họ font**, không nhờ cỡ. `[EXACT]`
- Tiêu đề viết kiểu sentence case, không SmallCaps, không viết hoa toàn bộ, không thấy chữ nghiêng. `[EXACT]`
- TYP-TOC-HERO / TYP-TOC-TAB ≈ 1,57. `[EXACT]`

### M05. Nét và hình học

| ID | Đối tượng | Thông số | Nhãn |
|---|---|---|---|
| **STR-01** | Viền hộp tiêu đề | 3,5U (≈1,9 pt), liền, COL-02 | `[EXACT]` |
| **STR-02** | Quầng trắng quanh tab | 4U (≈2,2 pt), COL-04 | `[EXACT]` |
| **RAD-01** | Hai góc dưới dải vàng | ≈27U (≈14,6 pt) | `[ESTIMATED]` dò theo hàng điểm ảnh |
| **RAD-02** | Góc ngoài hộp tiêu đề | ≈23U (≈12,4 pt) | `[ESTIMATED]` |
| **RAD-03** | Đầu phải thanh ngang | ≈9U (≈4,9 pt) | `[ESTIMATED]` |
| **RAD-04** | Góc tab (phần xanh) | ≈12U (≈6,5 pt) | `[ESTIMATED]` |

Không thấy nét đứt, đổ bóng hay chuyển màu. `[EXACT]`

---

## Lớp 3: Thành phần

Toạ độ ghi theo (x, y) bằng U, gốc ở **góc trên trái trang**.

### CMP-01. Dải vàng đầu trang (M06)
- **Cấu tạo:** hình chữ nhật COL-01 từ x=55 đến 1049 (rộng 994U ≈ 0,90W), y=0 đến 54. Hai góc trên vuông và chạm mép giấy; hai góc dưới bo theo RAD-01. Không có chữ. `[EXACT]`
- **Đánh số:** không có.
- **Hành vi:** vị trí **giống hệt nhau** trên P3 và P4, căn giữa trang (hai bên đều ≈55U). Dải này **không** lệch theo lề gáy. Đây là vật trang trí neo theo trang, không chiếm chỗ trong dòng chảy nội dung. `[EXACT]` Phạm vi dùng ngoài ToC → WL-10.
- **LaTeX:** TikZ qua hook `shipout/background`, neo vào `current page.north`. Dùng `rounded corners` cho riêng hai góc dưới.

### CMP-02. Tiêu đề lớn "Contents" (trang đầu ToC)
- **Cấu tạo** `[EXACT]`:

| Phần tử | Toạ độ và kích thước |
|---|---|
| Hộp viền, nền trắng | x 84→≈527, y 100→158 (≈443×58U); STR-01, RAD-02 |
| Chữ | Căn trái, bắt đầu x=106 (đệm 22U), baseline y≈141 |
| Thanh đặc COL-02 | Nối từ cạnh phải hộp đến x=1004, y 117→141 (cao 24U); đầu phải bo RAD-03 |

- Thanh ngang căn giữa theo chiều dọc với hộp (cùng tâm y=129). `[EXACT]`
- Mép trái hộp trùng lề trái khối chữ. Thanh ngang **vượt lề phải ≈7U**. Hộp rộng hơn cột trái ≈7U. `[EXACT]`
- **Đánh số:** không có.
- **Hành vi:** hộp rộng cố định, không co theo chữ (chữ chỉ chiếm ≈1/3). Chỉ có ở trang đầu ToC. Không ngắt trang. Cách xử lý tiêu đề dài chưa biết (→ WL-11).
- **LaTeX:** một macro TikZ vẽ thanh trước, rồi vẽ hộp đè lên. Không cần `tcolorbox`.

### CMP-03. Tab chạy "Contents" (trang tiếp theo)
- **Cấu tạo** `[EXACT]`:
  - Phần xanh: x 102→531, y 38→73 (429×35U), nền COL-02, bo RAD-04.
  - Quầng trắng STR-02 bao quanh, nên khung ngoài là x 98→535, y 34→77.
  - Chữ trắng, căn trái, bắt đầu x=114 (đệm 12U).
- **Vị trí:** đè lên dải vàng và thò xuống dưới đáy dải 19U. Quầng trắng tách tab khỏi nền vàng. `[EXACT]`
- **Neo ngang:** mép trái trùng lề trái khối chữ của P4; mép phải ngắn hơn cột trái ≈6U. `[EXACT]`
- **Hành vi:** đây là dạng "tiêu đề tiếp theo" thay cho CMP-02, giúp nội dung bắt đầu cao hơn ≈92U (≈3,5G). `[EXACT]` Việc tab đổi bên theo trang chẵn/lẻ, và có dùng làm header thân sách hay không, là `[HYPOTHESIS]` → WL-10.
- **LaTeX:** TikZ overlay, `line width` của quầng bằng hai lần phần quầng muốn thấy (vẽ viền trước rồi tô đè). Chuyển CMP-02 sang CMP-03 bằng page style.

### CMP-04. Lưới ToC hai cột
- **Cấu tạo:** 2 cột đều nhau, không kẻ phân cách (M01). `[EXACT]`
- **Thứ tự đọc:** hết cột trái rồi sang cột phải. `[EXACT]`
- **Hành vi** `[EXACT]` trên 4 cột quan sát được:
  - **Không tách một khối chương** qua cột hoặc trang. Cả 4 cột đều mở đầu bằng một mục đậm.
  - **Không cân bằng cột.** Chiều cao hai cột chênh tới 5 dòng.
  - Sức chứa quan sát được: tối đa 47 ô dòng ở trang tiếp theo, 44 ô ở trang đầu.
- **LaTeX:** dùng hai `minipage[t]` hoặc `paracol` và **ngắt cột thủ công**. `multicol` mặc định sẽ cân cột nên không phù hợp. Nếu sinh từ `.toc`, chèn lệnh ngắt cột bằng `\addtocontents{toc}{...}`.

### CMP-05. Mục cấp chương
- **Cấu tạo:** 3 trường: `[số.]`, tên và số trang. Tất cả dùng TYP-TOC-CH. `[EXACT]`
  - Số căn trái tại lề cột.
  - Tên bắt đầu ở **+47U** (P4 đo được 46U), khoảng 2,5 em.
  - Số trang **căn phải** tại mép cột.
- **Đánh số:** dạng `N.` **có dấu chấm cuối**, Ả Rập, chạy liên tục 1–19. Review không làm đứt hay reset dãy số. `[EXACT]`
- **Tên dài** (chương 12, 13) `[EXACT]`:
  - Dòng 2 **thẳng mép với tên** (thụt thêm 0U), vẫn đậm.
  - Số trang nằm ở **dòng cuối**.
  - Không gạch nối từ.
- **Ngắt trang:** không tách khỏi các mục con (CMP-04).
- **LaTeX:** macro riêng với `\hangindent=47U`, `\raggedright`, `\hyphenpenalty=10000`, chừa phải khoảng 40U. Cũng có thể dùng `titletoc`: `\titlecontents` kèm `\contentslabel{47U}`.

### CMP-06. Mục cấp section
- **Cấu tạo:** như CMP-05 nhưng dùng TYP-TOC-SEC. Cùng vị trí số (+0) và tên (+47U). `[EXACT]`
- **Đánh số:** dạng `C.S`, **không có dấu chấm cuối**, reset theo chương. Số hai chữ số (`1.10`, `19.5`) vẫn nằm trong ô 47U. `[EXACT]`
- **Tên dài** (1.7, 4.4, 7.7) `[EXACT]`:
  - Dòng 2 **thụt thêm +22U** (≈1,2 em) so với tên, tức +69U so với lề cột. Khác với CMP-05.
  - Số trang ở dòng cuối.
- **Ngưỡng xuống dòng:** dòng tên rộng tối đa ≈**349U** (= 436 − 47 − ≈40). Dòng 12.4 dài ≈347U vẫn nằm trên một dòng, cách số trang ≈14U. `[ESTIMATED]`
- **LaTeX:** `\leftskip=47U`, `\parindent=-47U`, `\rightskip=40U plus 1fil`. Dòng nối thụt thêm bằng `\hangindent=69U`; khi đó không dùng đồng thời `\leftskip=47U`. `\parfillskip=-40U` đẩy số trang về đúng mép.

### CMP-07. Mục đóng chương: Consolidation và Summary
- **Cấu tạo:** TYP-TOC-SEC, **không có số**, tên thẳng cột tên (+47U), số trang căn phải. `[EXACT]`
- **Đánh số:** không đánh số, không tăng bộ đếm section.
- **Hành vi:** luôn theo thứ tự Consolidation rồi Summary, ở cuối mỗi chương và không có dòng trống phía trước. `[EXACT]`
- **LaTeX:** dạng sao, kèm `\addcontentsline{toc}{closing}{...}`.

### CMP-08. Mục đặc biệt đậm: About this book và Review A/B/C
- **Cấu tạo:** TYP-TOC-CH. Tên bắt đầu **sát lề cột (+0U)**, không dùng ô số. Số trang đậm, căn phải. `[EXACT]`
- **Đánh số:** Review dùng chữ cái in hoa A, B, C, đứng sau mỗi 6 chương. About không đánh số. `[EXACT]`
- **Hành vi:** là một khối độc lập, cách trên và dưới một dòng trống. `[EXACT]`
- **LaTeX:** một cấp ToC riêng (`unit`).

### CMP-09. Mục hậu phần: Index
- **Cấu tạo:** **Times Regular**, sát lề cột (+0U), số trang thường; cách khối trên một dòng trống. `[EXACT]`
- **Đánh số:** không.
- **Hành vi:** là mục cấp đỉnh duy nhất **không in đậm**, ngược với CMP-08. `[EXACT]`
- **LaTeX:** cấp ToC riêng (`backmatter`).

### Thành phần chưa xuất hiện
Folio, footer, mở chương, các hộp sư phạm, bảng, hình, công thức, list: `[CHƯA XUẤT HIỆN Ở PHẦN 1 → WL-04, 05, 08–15]`

### M19. Kiến trúc triển khai sơ bộ `[ESTIMATED]`

| Việc | Công cụ |
|---|---|
| Engine | LuaLaTeX hoặc XeLaTeX |
| Phân file | `mcsbook.cls`, nạp `mcs-tokens.sty`, `mcs-pagedeco.sty`, `mcs-toc.sty` |
| Khổ và lề | `geometry` (`twoside`, đặt `inner`/`outer`) |
| Font | `fontspec`; lệnh font slab tách riêng để thay khi có font gốc |
| Trang trí | TikZ và hook shipout |

```latex
\newlength{\mcsU}
\setlength{\mcsU}{\dimexpr\paperwidth/1104\relax} % làm tròn theo sp
% Trong vùng ToC:
\setlength{\baselineskip}{26.05\mcsU}
\setlength{\parskip}{0pt}
```

Với font thế, nên đặt cỡ theo U (`Scale` hoặc `\fontsize` tính từ `\mcsU`), không đặt cứng theo pt. Các đoạn mã và cơ chế trên chưa được biên dịch thử.

---

## Lớp 4: Vi chi tiết typography (M17)

| Chi tiết | Quan sát | Nhãn |
|---|---|---|
| Dấu sau số | Chương: `1.`; mục: `1.1` | `[EXACT]` |
| Chữ số | Lining. Số trang thẳng mép phải. Có vẻ cùng bề rộng (tabular) | Hai ý đầu `[EXACT]`, tabular `[ESTIMATED]` |
| Dấu phẩy liệt kê | Không dùng Oxford comma: "Length, mass and capacity" | `[EXACT]` |
| Gạch nối | "Real-life graphs" dùng hyphen. Không tự ngắt từ ở cuối dòng | `[EXACT]` |
| Dấu hỏi | "What is area?", không có khoảng trắng trước `?` | `[EXACT]` |
| Chính tả | Kiểu Anh: "formulae", "Rounding" | `[EXACT]` |
| Liên kết | Không có màu hay khung liên kết. Nếu dùng `hyperref` thì đặt `hidelinks` | `[EXACT]` về hình thức |
| Ligature | "Reflection" có vẻ dùng nối chữ `fl` | `[ESTIMATED]` |
| Dấu kết thúc chứng minh, ngoặc kép, ký hiệu toán, ngắt công thức | Chưa xuất hiện → WL-13, WL-16 | |

**Nội dung nghi vấn.** Hãy giữ nguyên văn cho đến khi bạn quyết định:
1. Mục **1.7** hiển thị "…by powers / **often**". Nhiều khả năng ý đúng là "powers **of ten**". Cần đối chiếu tiêu đề ở trang 15. → WL-17
2. Mục **17.2** ghi "**Some of units of area**", có vẻ thừa chữ "of". → WL-17

## Lớp 5: Quy tắc ẩn và ngoại lệ (M18)

1. **Hai trạng thái tiêu đề:** trang đầu dùng hộp lớn kèm thanh ngang (CMP-02), trang sau dùng tab nhỏ (CMP-03). `[EXACT]`
2. **Dải vàng căn theo trang, còn tiêu đề căn theo khối chữ.** Khi đổi lề, hai thứ này dịch chuyển độc lập. `[EXACT]`
3. **Xuống dòng bất đối xứng:** chương thụt +0U, mục thụt +22U. `[EXACT]`
4. **Mục cấp đỉnh không đồng nhất:** About và Review in đậm, Index in thường. `[EXACT]`
5. **Khối quan trọng hơn cân cột:** cột được phép hụt để giữ nguyên chương. `[EXACT]`
6. **Ẩn hoàn toàn folio** ở ToC. `[EXACT]`
7. **Khoảng từ trang mở chương đến mục .1 không cố định.** Thường là 1 trang, nhưng chương 11 là 192→194 và chương 12 là 203→205. Hai chương này có thể có phần dẫn nhập dài hơn. Số liệu `[EXACT]`, lời giải thích `[HYPOTHESIS]` → WL-18.

---

# C. SỔ CÁI NHẤT QUÁN SCL v1

*Đơn vị U = paperwidth/1104. Viết tắt nhãn: **E** = EXACT, **S** = ESTIMATED, **H** = HYPOTHESIS. Nguồn của mọi dòng: **P1** (TOC, trang PDF 3–4).*

### C1. Token và Component Registry

| ID | Tên | Thông số đã chốt | Trạng thái | Nguồn |
|---|---|---|---|---|
| GEO-PAGE | Trang | Tỉ lệ 1104:1444. Khổ tạm 210×275 mm (phương án 195×255) | E / H | P1 |
| GEO-TEXT | Khối chữ | Rộng 913; P3 trái 84, phải 107; P4 trái 102, phải 91 | E | P1 |
| GEO-COL | Cột ToC | 436 + 41 + 436 | E | P1 |
| VR-G | Lưới baseline ToC | 26,05; giữa khối 2G | E | P1 |
| COL-01 | Vàng | #FFDE2F | E (điểm ảnh) | P1 |
| COL-02 | Xanh | #015584 | E (điểm ảnh) | P1 |
| COL-03 | Chữ | #000000 | S | P1 |
| COL-04 | Trắng | #FFFFFF | E | P1 |
| TYP-TOC-SEC | Chữ thường | Times → Termes, 18,8 | S | P1 |
| TYP-TOC-CH | Chữ đậm | Slab gốc chưa rõ; thế bằng Bonum Bold 18,7 | H | P1 |
| TYP-TOC-HERO | Tiêu đề lớn | Slab đậm 30,8, COL-02 | S / H | P1 |
| TYP-TOC-TAB | Chữ trên tab | Slab đậm 19,6, trắng | S / H | P1 |
| STR-01 / 02 | Viền / quầng | 3,5 / 4 | E | P1 |
| RAD-01…04 | Bo góc | 27 / 23 / 9 / 12 | S | P1 |
| CMP-01 | Dải vàng | x55–1049, y0–54, bo 2 góc dưới, giữa trang | E | P1 |
| CMP-02 | Tiêu đề lớn | Hộp x84–527, y100–158; thanh y117–141 đến x1004 | E | P1 |
| CMP-03 | Tab | x102–531, y38–73, quầng 4 | E | P1 |
| CMP-04 | Lưới 2 cột | Không tách chương, không cân cột | E | P1 |
| CMP-05 | Mục chương | `N.`, ô số 47, dòng nối +0, trang ở dòng cuối | E | P1 |
| CMP-06 | Mục section | `C.S`, ô số 47, dòng nối +22 | E | P1 |
| CMP-07 | Consolidation, Summary | Không số, thụt 47, chữ thường | E | P1 |
| CMP-08 | About, Review | Đậm, thụt 0 | E | P1 |
| CMP-09 | Index | Chữ thường, thụt 0 | E | P1 |

### C2. Global Rules

| ID | Quy tắc | Trạng thái |
|---|---|---|
| GR-01 | Tiếng Anh kiểu Anh, sentence case, không Oxford comma | E |
| GR-02 | Chương 1–19 liên tục; section `C.S` reset theo chương | E |
| GR-03 | Mỗi chương kết thúc bằng Consolidation rồi Summary, không đánh số | E |
| GR-04 | Review A, B, C sau chương 6, 12, 18 | E |
| GR-05 | ToC không chấm dẫn, không kẻ, không folio, chữ và số trang màu đen | E |
| GR-06 | Mọi kích thước tính bằng U; pt chỉ để tham khảo | Quy ước |
| GR-07 | Phong cách phẳng: mảng màu đặc, góc bo, không bóng, không chuyển màu | E (phạm vi P1) |
| GR-08 | Giữ nguyên văn nội dung nguồn, lỗi nghi vấn chỉ ghi chú | Quy ước đề xuất |
| GR-09 | Nguồn là raster: nhận diện font bằng so khớp metric, không tin lớp OCR | E |

### C3. Watchlist

| ID | Cần kiểm chứng | Gợi ý nguồn |
|---|---|---|
| WL-01 | Folio của ToC có phải 3–4 không; frontmatter đánh số Ả Rập hay La Mã | Introduction |
| WL-02 | `twoside`: trị `inner`/`outer` thật, lệch do thiết kế hay do cắt ảnh | Cặp trang chẵn/lẻ |
| WL-03 | Khổ in vật lý; cột lề và ghi chú lề | Người dùng / Content |
| WL-04 | Lưới thân sách có phải 26,05 không; parindent, parskip, đệm công thức, caption, list | Content |
| WL-05 | `openany`, trang trắng, header/footer và folio ở trang mở chương | Chapter page |
| WL-06 | CMYK gốc; có màu theo chương hoặc theo Unit không; có tint không | Mọi phần |
| WL-07 | Họ font slab gốc (cần so các chữ `a`, `g`, `R`, `y`, `1` ở cỡ lớn) | Chapter page |
| WL-08 | TYP-BODY, TYP-CH, TYP-SEC, TYP-CAP | Chapter page, Content |
| WL-09 | Font toán: biến, chữ số, phân số, ký hiệu | Content |
| WL-10 | Dải vàng và tab có lặp ở thân sách, Index không; tab có đổi bên theo trang không | Introduction, Index |
| WL-11 | Tiêu đề lớn ngoài ToC: bề rộng hộp cố định hay co, khi chữ dài thì sao | Introduction, Index |
| WL-12 | Hộp sư phạm: có ngắt trang không, đánh số thế nào | Content |
| WL-13 | Cấu trúc bài tập, danh sách, đánh số câu | Content, Consolidation |
| WL-14 | Thiết kế Consolidation, Summary, Review | Phần 4, 5 và nội dung sách |
| WL-15 | Bảng, hình, đồ thị: nét, màu, caption | Content |
| WL-16 | Dấu ngoặc, tham chiếu chéo, ngắt công thức, dấu kết thúc lời giải | Content |
| WL-17 | "powers often" và "Some of units of area": lỗi nguồn hay không | Content trang 15, 275 |
| WL-18 | Vì sao chương 11 và 12 cách 2 trang từ mở chương đến mục .1 | Content |
| WL-19 | Index: số cột, kiểu chữ, vị trí tiêu đề | Index |

---

# PHỤ LỤC: CHỌN KHỔ LÀM VIỆC (sau Phần 1)

Tôi đã chốt tạm khổ **210×275 mm** và ghi lựa chọn này vào bộ nhớ dự án. Các số đo gốc tính bằng U giữ nguyên.

## Cập nhật SCL v1

**Hệ số quy đổi:** `1U = 210/1104 mm = 0,190217 mm = 0,541221 pt (TeX)`

| ID | Tên | Thông số cốt lõi | Trạng thái | Nguồn |
|---|---|---|---|---|
| GEO-PAGE | Khổ làm việc | **210×275 mm** | `[HYPOTHESIS]`: đã chọn để dùng tạm, chưa kiểm chứng | Người dùng chọn |

## Bảng quy đổi

| Đối tượng | U | mm | pt (TeX) |
|---|---|---|---|
| Lề P3: trái / phải | 84 / 107 | 15,98 / 20,35 | |
| Lề P4: trái / phải | 102 / 91 | 19,40 / 17,31 | |
| Bề rộng khối chữ | 913 | 173,67 | |
| Cột / khe | 436 / 41 | 82,93 / 7,80 | |
| Baseline dòng đầu: P3 / P4 | 205 / 113 | 39,00 / 21,49 | |
| Dải vàng: x đầu / rộng / cao | 55 / 994 / 54 | 10,46 / 189,08 / 10,27 | |
| Lưới baseline G | 26,05 | | 14,10 |
| TYP-TOC-SEC / TYP-TOC-CH | 18,8 / 18,67 | | 10,17 / 10,10 |
| TYP-TOC-HERO / TYP-TOC-TAB | 30,8 / 19,6 | | 16,67 / 10,61 |
| STR-01 / STR-02 | 3,5 / 4 | | 1,89 / 2,16 |
| RAD-01 / 02 / 03 / 04 | 27 / 23 / 9 / 12 | | 14,61 / 12,45 / 4,87 / 6,49 |
| Ô số / thụt thêm dòng nối / chừa phải | 47 / 22 / 40 | | 25,44 / 11,91 / 21,65 |

Cỡ font ở trên tính theo font thế (Termes và Bonum), không phải cỡ gốc của nhà thiết kế.

```latex
\usepackage[paperwidth=210mm,paperheight=275mm,twoside]{geometry}
```

Với bề rộng 210 mm, ảnh mẫu chỉ cao tương đương 274,67 mm, ngắn hơn khổ 275 mm khoảng **0,33 mm**. Vì vậy hãy neo mọi toạ độ dọc từ **mép trên**, để phần chênh nằm ở đáy trang.

**WL-03 vẫn mở.** Nếu sau này bạn đo được khổ thật trên bản in, chỉ cần đổi khổ giấy và hệ số U. Các giá trị tính bằng U không đổi.

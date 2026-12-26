<!-- Đặc tả thiết kế — Phần 4/4. Nguồn mẫu: raw/6, 7: trang PDF 8–31, 319–320.
     Bản ghi theo thời điểm phân tích: trị số có thể bị phần sau thay thế. Chưa hợp nhất (CHECKPOINT). -->

# PHẦN 4: CHAPTER CONTENT VÀ INDEX (DELTA so với SCL v3)

**Chế độ:** `DELTA`. **Nguồn:** 24 trang nội dung (**tr.8–31**, trọn thân chương 1) và 2 trang Index (**tr.319** lẻ, **tr.320** chẵn). Cả 26 ảnh **trùng điểm ảnh** với trang tương ứng của file đầy đủ.

Tôi đã xem đủ 26 trang. Số đo lấy mẫu trên các trang đại diện, **không đo từng thành phần ở mọi trang**. Đơn vị `U = paperwidth/1104`, khổ làm việc 210×275. `[E]`, `[S]`, `[H]` là EXACT, ESTIMATED, HYPOTHESIS.

---

# A. GIẢI MÃ WATCHLIST

| WL | Trạng thái | Kết quả |
|---|---|---|
| WL-03 | `[OPEN]` | Bằng chứng cho 195×255 rất mạnh (CF-16) nhưng vẫn là suy luận |
| WL-04 | `[RESOLVED]` trong phạm vi mẫu | Toán riêng dòng đệm +12U; hình và bảng **không có caption** |
| WL-06 | `[OPEN]`, giải một phần | Thêm bộ màu Index. Thứ tự màu 19 chương và CMYK chưa biết |
| WL-07 | `[OPEN]` | Font slab và sans gốc vẫn chưa xác định |
| WL-08 | `[RESOLVED]` | Có 3 cấp tiêu đề trong chương. Không có TYP-CAP vì không có caption |
| WL-09 | `[OPEN]`, thu hẹp | Chương 1 chưa có căn, luỹ thừa, biểu thức nhiều tầng |
| WL-12 | `[OPEN]`, thu hẹp | Xong Example, Technology, Investigation, Activity. Chưa thấy hộp Puzzle |
| WL-14 | `[OPEN]` | Review A, B, C không có trong mẫu |
| WL-15 | `[OPEN]`, thu hẹp | Có bảng 3 kiểu, hình, ảnh. Chưa thấy đồ thị trục toạ độ |
| WL-16 | `[RESOLVED]` trong phạm vi mẫu | Quy tắc tham chiếu và lời giải ở M17 |
| WL-17 | `[OPEN]`, giải một phần | Lỗi "often" đã rõ (CF-17); các lỗi khác chờ bạn quyết định |
| WL-18, 25 | `[OPEN]` | Không có chương 11, 12, 19 |
| WL-19 | `[RESOLVED]` | Index 4 cột |
| WL-23 | `[RESOLVED]` | Tiêu đề phụ đứng giữa cột, có bản 2 dòng |
| WL-26, 28 | `[OPEN]` | Chưa thấy mở chương trang chẵn, số chương 2 chữ số |
| WL-27 | `[OPEN]` | Mới thấy nội dung của chương 1 |
| WL-29 | `[RESOLVED]` | Tr.8 là phần tiếp của Before you start (CF-19) |
| WL-30 | `[RESOLVED]` | CMP-16A và 16B dùng trong bài tập thật |
| WL-31 | `[OPEN]` | "Index" là tiêu đề ngắn |
| WL-32 | `[RESOLVED]` | Folio 319 và 320 vừa đĩa Ø≈51U |

---

# B. NHẬT KÝ DELTA

## M01: Hình học, lưới, dòng chảy

- `[REFINED]` `[E]` **Trang nội dung là hai dòng chảy độc lập**, theo GEO-PCOL: đọc hết cột trái rồi sang cột phải; đáy hai cột không cần bằng nhau.
- `[NEW]` `[E]` **Khối trải hết 919U** (CMP-27, CMP-33C) xuất hiện ở đầu trang 13 và 28. Hai cột tiếp tục bên dưới.
- `[NEW]` `[E]` Thứ tự trong chương: mở chương → phần tiếp BYS → các mục 1.1…1.14 → Consolidation. Tr.31 chỉ dùng cột trái và để trống phần còn lại; **Consolidation sang trang mới**.
- `[NEW]` `[E]` Mục mới **bắt đầu ở bất kỳ vị trí nào** trong cột, không ép sang cột hay trang.
- `[CONFLICT]` **CF-18 (đáy vùng thân):** Phần 3 ghi ≈1298U. Khối xám ở tr.15 và tr.22 xuống tới ≈**1394–1398U**; Index xuống 1339U.
  - **Nguyên nhân:** 1298 chỉ là giá trị lớn nhất của mẫu cũ. Folio nằm ngoài mép cột về phía lề, nên không chiếm chỗ của cột.
  - **Quy tắc:** vùng thân là y=**100–1400U**; không kéo giãn để lấp đầy.

## M02: Nhịp dọc

- `[CONFLICT]` **CF-20 (VR-PAR):** Introduction đo +15U; văn xuôi trong chương đo **+12U** (tr.14, 15, 29: baseline cách 36U).
  - **Nguyên nhân:** khác loại trang.
  - **Quy tắc:** `parskip` chương = **12U**, riêng Introduction = 15U. VR-PAR của chương bằng VR-Q.
- `[NEW]` `[E]` **VR-DISP:** toán riêng dòng đệm **+12U** trên và dưới (tr.21).
- `[NEW]` `[S]` **VR-SEC:**

| Quan hệ | Trị số (U) |
|---|---|
| Baseline dòng cuối của CMP-32 → baseline thân | 29–31 |
| Baseline CMP-11C → baseline thân | 30 |
| Giãn dòng của tiêu đề 2 dòng | ≈27–28 |

- `[NEW]` `[S]` **VR-BLOCK:** khoảng giữa các khối (khối xám, Example, tiêu đề) nằm trong **23–40U** và không cố định. Dàn trang tĩnh cần chỉnh tay từng chỗ.
- `[REFINED]` Đệm đáy khối xám: ≈**17–22U** dưới dòng hoặc bảng cuối. `[S]`

## M03: Màu

Các hộp chức năng dưới đây dùng màu khác bộ màu chương 1. `[E]` theo điểm ảnh. Vì mới thấy trong chương 1, việc chúng **cố định toàn sách** là `[H]`.

| ID | HEX | Vai trò |
|---|---|---|
| COL-15 / 16 | `#352065` / `#CBC8DD` | Technology: tab và URL / nền |
| COL-17 / 18 | `#008FBA` / `#D0E6F1` | Investigation: tab / nền |
| COL-19 / 20 | `#D22C30` / `#F6DCCF` | Activity: tab / nền |
| COL-21 | `#E9E5E4` | Mẩu báo |
| **COL-22** | `#9DB5BE` | **Base của backmatter**: dải, thanh, quầng |
| **COL-23** | `#01265A` | **Accent của backmatter**: hộp Index, folio |
| COL-24 | ≈`#3DA3B4` `[S]` | Chữ nhấn xanh lơ, cặp với đỏ (tr.29) |
| COL-25 | ≈`#7A3775` `[S]` | Mũi tên tím và chữ nhấn trong bóng thoại |

- `[REFINED]` GR-13: có **4 loại bộ màu**: frontmatter, từng chương, backmatter, và màu chức năng của hộp.
- Nền các hộp chức năng ứng với tint khoảng 20–26% màu tab, nhưng sai lệch giữa các kênh lớn. Vì vậy dùng HEX đo được, không đặt công thức.

## M04: Typography

| ID | Thẻ | Dùng cho | Font thế và trị số (U) |
|---|---|---|---|
| TYP-BODY | `[PROMOTED]` | Văn xuôi chương | Termes **20,00** (2 dòng mẫu), khớp 19,91 trong hộp |
| **TYP-SECH** | `[NEW]` | Tiêu đề mục 1.1… | Sans rất đậm, accent; Libre Franklin ExtraBold ≈**29,3** (±0,5) |
| TYP-H-SANS | `[REFINED]` | Dùng thêm cho **tiểu mục** và "Exercise 1A" | Tiểu mục ≈23,8; Exercise **23,48 ± 0,04** |
| **TYP-MINORH** | `[NEW]` | "Time", "Money", "Sea Level" | Cùng họ, ≈18,0 |
| **TYP-CALL** | `[NEW]` | Chữ trong hộp chức năng | Sans thường; Libre Franklin ≈**17,0**, baseline **22** |
| **TYP-CALLTITLE** | `[NEW]` | "TECHNOLOGY"… | **Sans bo tròn**, đậm, IN HOA, trắng, ≈22 `[H]` |
| **TYP-EXTAB** | `[NEW]` | "EXAMPLE 1" | Slab đậm, IN HOA, accent; chữ hoa ≈14 |
| **TYP-INDEX** | `[NEW]` | Mục Index | Termes **15,97 ± 0,06**, baseline **20,04** |

- `[CONFLICT]` **CF-21 (GR-10):** có thêm **họ chữ bo tròn**. **Nguyên nhân:** nhận diện riêng của hộp chức năng. **Quy tắc:** khai một lệnh font riêng, chỉ dùng trong CMP-33.
- Font bo tròn chưa được so metric. Ứng viên thay thế cần bạn duyệt bằng mắt.

## M06: Thành phần chạy trang

- `[REFINED]` CMP-01 và CMP-03 giữ ổn định trên cả 24 trang thân chương. `[E]`
- `[REFINED]` CMP-01 ở backmatter: COL-22, **không hoạ tiết**.
- `[REFINED]` CMP-10 ở backmatter: nền COL-23.
- `[CONFLICT]` **CF-22 (CMP-03):** Index **không có tab ở cả hai trang**, kể cả trang tiếp theo (tr.320). TOC trang tiếp theo thì có tab.
  - **Nguyên nhân:** có vẻ do thiết kế riêng của backmatter. `[H]`
  - **Quy tắc:** page style `index` gồm dải và folio. Không áp quy tắc "trang tiếp theo thì có tab" cho mọi phần.

## M07 và M16: Index

### CMP-02 `[CONFLICT]` **CF-23:** biến thể **02B**

| Thuộc tính | 02A (Contents, Consolidation) | **02B (Index)** |
|---|---|---|
| Hộp | Nền trắng, viền accent | **Nền đặc COL-23, quầng COL-22** ≈4U |
| Chữ | Accent | Trắng |
| Thanh nối | Accent | COL-22 |
| Hình học | Rộng một cột, thanh đến mép khối chữ | Giữ nguyên: khung ngoài x≈84–526; thanh đến 1003; y 101–158 |

- **Nguyên nhân:** chủ ý nhận diện backmatter.
- **Quy tắc:** CMP-02 nhận tham số `style=outline|filled`.

### GEO-IDX `[NEW]`: lưới 4 cột `[E]`

| Thuộc tính | Trị số (U) |
|---|---|
| Cột × khe | 4 × ≈203, khe ≈35,7; tổng 919 |
| Đầu cột, trang lẻ | 84, 322, 561, 800 |
| Đầu cột, trang chẵn | 101, 339/340, 578/579, 817 |
| Baseline đầu | **207** (trang có tiêu đề); **111** (trang tiếp) |
| Baseline cuối | **1339** (tr.319); **1292±1** (tr.320, ba cột đầu; cột 4 ngắn) |

### CMP-37 `[NEW]`: danh sách chỉ mục
- **Cấu tạo** `[E]`:

| Cấp | Thụt từ đầu cột |
|---|---|
| Mục chính | 0 |
| Mục phụ | +16U |
| Mục cấp ba | +32U |
| Dòng nối | **+49U** (≈3 em), dùng chung cho mục chính và mục phụ |

- **Đánh số và định dạng** `[E]`:
  - `từ khoá, 52`; dải trang dùng en dash.
  - Số cuối thường **rút gọn** (`206–9`, `313–15`) nhưng có ngoại lệ (`23–24`, `192–202`).
  - Mục viết thường, trừ tên riêng và từ viết tắt.
  - "*see also*" in nghiêng; nhiều đích ngăn bằng `;`.
- **Hành vi** `[E]`:
  - Nhóm chữ cái **không có tiêu đề chữ**, chỉ thêm ≈**10U** (nửa dòng).
  - Ở tr.319 khoảng giữa nhóm được giãn (30–34U) để **bốn cột bằng đáy**. Tr.320 không bằng đáy ở cột 4.
  - Nhóm được tách qua cột. Mục "charts" ở đáy cột 1 và mục phụ ở đầu cột 2, **không lặp lại mục chính**.
- **LaTeX:** `multicols*{4}` kết hợp `\columnsep=35.7\mcsU`, hoặc 4 hộp ngắt tay để trùng bản mẫu. Dùng `\indexspace` = 10U (thêm glue nếu muốn bằng đáy). Dải trang nên nhập tay nguyên văn, vì `makeindex` không tự rút gọn kiểu này.

## M09: Tiêu đề trong chương

### CMP-32 `[NEW]`: tiêu đề mục
- **Cấu tạo** `[E]`: `C.S` và tên, cùng TYP-SECH màu accent. Số tại đầu cột, **tên tại +72–73U**. Không khung, không gạch.
- **Đánh số:** `1.1`…`1.14`, khớp với ToC.
- **Hành vi** `[E]`:
  - Nằm trong một cột.
  - Tên dài xuống dòng, **treo thẳng mép tên** (+73U), căn trái, không gạch nối.
  - Số 2 chữ số vẫn dùng cùng ô.
- **LaTeX:** `titlesec` với `hang` và nhãn rộng `73\mcsU`.

### CMP-11 `[REFINED]`: thêm 11C và 11D

| Biến thể | Vai trò | Đặc điểm |
|---|---|---|
| 11C | Tiểu mục ("Rounding decimals") | ≈23,8U; dòng nối thẳng lề cột |
| 11D | Cấp nhỏ ("Money") | ≈18U |

Cả hai **không đánh số**, không xuất hiện trong ToC, màu accent. `[E]`

## M10: Hộp sư phạm

### CMP-22 `[REFINED]`: biến thể **22C Example**
- **Cấu tạo** `[E]`:

| Phần | Thông số (U) |
|---|---|
| Khung | Rộng đúng một cột (442), STR-06 4U, **nền trắng**, bo ≈28 `[S]` |
| Tab | ≈**156×33**, nền trắng, **viền accent** ≈4, bo ≈14 `[S]`, quầng trắng |
| Vị trí tab | **Nhô trái 9**; đỉnh cao hơn đỉnh khung ≈7 |
| Đệm | Chữ tab cách mép tab ≈17; nội dung cách khung 13–15 |

- **Đánh số** `[E]`: `EXAMPLE 1`…`23` liên tục trong chương 1. Việc reset theo chương là `[H]`.
- **Hành vi** `[E]`:
  - Khi tách đề và lời giải, ngăn bằng **STR-05**, cách khung ≈14U bên trái và ≈20U bên phải. Example chỉ minh hoạ thì không có đường này.
  - Chiều cao tự co. Chứa được hình, trục số, bóng thoại.
  - **Không thấy Example nào bị ngắt** qua cột hay trang, nên mặc định không ngắt `[S]`.
- **LaTeX:** `tcolorbox` không `breakable`, `colback=white`, tab gắn bằng `attach boxed title to top left={xshift=-9\mcsU,...}`. Đường chấm vẽ riêng, đừng dùng `\tcblower` mặc định.

### CMP-33 `[NEW]`: hộp chức năng

| Biến thể | Icon | Màu | Xuất hiện |
|---|---|---|---|
| 33A TECHNOLOGY | Máy tính xách tay | COL-15/16 | Tr.19, 24 |
| 33B INVESTIGATION | Mũi tên kép | COL-17/18 | Tr.20, 23, 24, 27 |
| 33C ACTIVITY | Tam giác phát | COL-19/20 | Tr.28 |

- **Cấu tạo** `[S]`, toạ độ so với mép trái hộp:

| Phần | Thông số (U) |
|---|---|
| Tab | **278 × 36**, bằng mép trái, góc trên phải bo ≈16 |
| Icon | Đĩa màu tab, viền trắng ≈3, **Ø≈48**; tâm x +37, tâm y = đỉnh tab +18; nhô trên tab |
| Chữ tiêu đề | x +74 |
| Thân | Ngay dưới tab, bo ≈16, không viền, bóng FX-01 |
| Đệm thân | Trái ≈18; baseline đầu ≈ đỉnh thân +28 |

- **Đánh số:** hộp không đánh số. Ý con a…e; Activity có "The rules" đánh số 1–4.
- **Hành vi** `[E]`:
  - Hai bề rộng: **một cột** hoặc **toàn khối**. Tab giữ nguyên 278U.
  - Chiều cao tự co; không thấy ngắt trang.
  - URL cùng cỡ chữ thân hộp, màu COL-15, **không gạch chân**.
- **LaTeX:** một `tcolorbox` với khoá `tech|invest|activity`; icon là asset PDF hoặc TikZ; `\url` với `\urlstyle{same}`.
- `[CONFLICT]` **CF-24 (GR-07):** FX-01 còn xuất hiện ở CMP-33. **Quy tắc:** bóng áp cho thẻ mở chương, ảnh dán và hộp chức năng.
- `[CONFLICT]` **CF-25 (TYP-SUB):** nhãn ý con trong CMP-33 **màu xanh đậm**, không đen. **Nguyên nhân:** khác ngữ cảnh. **Quy tắc:** màu TYP-SUB đen trong bài tập; trong CMP-33 dùng khoá `calllabel` ≈accent. Chưa rõ nó đổi theo chương hay cố định. `[H]`

### CMP-34 `[NEW]`: mẩu báo
- **Cấu tạo** `[E]`: nền COL-21, mép dưới kiểu giấy xé; chữ sans đậm đen, cỡ lớn hơn thân.
- **Đánh số:** không.
- **Hành vi:** một cột, nằm giữa các đoạn văn (tr.17).
- **LaTeX:** `tcolorbox` kèm đường mép TikZ hoặc asset.

## M11: Bài tập

### CMP-27 `[REFINED]`
- **Đánh số** `[E]`: `Exercise 1A`…`1Y`, **25 bài**, chữ cái liên tục; số câu **reset về 1** ở mỗi bài.
  - Bài tổng hợp có hậu tố: "Exercise 1W – mixed questions".
  - Tr.19 trông giống "Exercise **10**". Theo dãy 1N → ? → 1P, đây phải là chữ **O**. Hình dạng glyph không đủ để xác nhận. `[H]`
- **Cấu tạo** `[E]`: thêm biến thể rộng 919U. Khi có lời dẫn, lời dẫn thẳng mép tiêu đề; tiêu đề tại đỉnh khối + ≈33U.
- **Hành vi** `[E]`:
  - Khối **ngắt qua cột và trang**, kể cả giữa các ý của một câu (câu 3, bài 1Y, từ tr.30 sang tr.31).
  - Mảnh tiếp theo **không lặp tiêu đề**, không ghi "continued", **không dùng CMP-25**.
- **LaTeX:** `tcolorbox breakable` không tiêu đề ở mảnh sau; trang tĩnh thì tách tay.

### CMP-16 `[PROMOTED]`
- Hộp thay vị trí số câu: x ≈ mép khối +17 đến +45U; đề vẫn bắt đầu tại +50–51U. `[E]`
- Trong các bài quan sát được, thứ tự luôn là **câu thường → 16A → 16B ở cuối bài**. `[E]`

## M13: Toán

- `[NEW]` `[E]` Toán riêng dòng **không có một kiểu căn chung**: căn giữa cột (tr.21), sát trái (tr.23), thụt theo tab (tr.28). Không đánh số phương trình. **LaTeX:** khai ba môi trường căn, chọn bằng tay.
- `[NEW]` `[E]` Chuỗi biến đổi **căn thẳng theo dấu `=`**, mỗi bước một dòng. Cột chú giải đặt bên phải ("Brackets first", "Then Multiplication").
- `[NEW]` `[E]` Phép đặt tính: cột H T U, số nhớ và số mượn là chữ số nhỏ đặt chỉ số dưới hoặc trên.
- `[NEW]` `[E]` Chỗ trống có ba dạng: □, đường kẻ dài, và `_, _, _` trong dãy số.
- `[CONFLICT]` **CF-26 (GR-14):** không phải số âm nào cũng dùng dấu nâng cao. Văn xuôi mục 1.10 viết "7 + −3" bằng dấu thường; tr.31, câu 3h và 3i cũng vậy.
  - **Nguyên nhân:** có thể là lỗi nhất quán của bản gốc. `[H]`
  - **Quy tắc:** dùng `\ng{}` theo mặc định; giữ nguyên các ngoại lệ trên.

## M14: Bảng, hình, asset

### CMP-29 `[REFINED]`: ba kiểu bảng

| Biến thể | Cấu tạo `[E]` | Dùng cho |
|---|---|---|
| 29A | Tô xen theo cột, sans hẹp | Dữ liệu |
| **29B** `[NEW]` | Nền trắng hoặc trong suốt, kẻ đen mảnh, Times, đầu hàng và cột đậm | Bảng nhân; bảng BIDMAS hai cột có bullet |
| **29C** `[NEW]` | Chỉ có trục ngang và dọc, nhãn hàng xoay 90° | Bảng phép trừ (tr.24) |

- `[CONFLICT]` **CF-27:** SCL v3 ghi tiêu đề bảng 29A không in đậm. Tr.20, 25, 26, 28 có tiêu đề **đậm**; các bảng ở tr.26 (City) và tr.33 (Town) thì không.
  - **Nguyên nhân:** định dạng khác nhau theo từng bảng.
  - **Quy tắc:** `header=bold|plain` và căn lề trái hoặc giữa khai theo từng bảng.
- **Đánh số:** không số, không caption.
- **Hành vi:** ô trống để học sinh điền vẫn giữ màu cột. Bảng 29A ở tr.26 được **chia sang cột sau** và không lặp dòng tiêu đề.
- **LaTeX:** `tabularray` với ba theme.

### Các thành phần khác

| ID | Cấu tạo | Đánh số | Hành vi | LaTeX |
|---|---|---|---|---|
| CMP-30 `[REFINED]` | Thêm nhiệt kế, khối trăm ô, vòng và ô số, mũi tên đỏ hoặc tím, ngoặc nhọn | Không caption, không số `[E]` | Nằm trong luồng, rộng tối đa một cột hoặc một khối | Thư viện `pic` TikZ |
| CMP-31 `[REFINED]` | Bóng thoại **có hoặc không có nhân vật** (hộp "Remember:"); chữ nhấn nhiều màu | Không | Có que chỉ nối tới dòng được giải thích | Asset nhân vật + TikZ |
| **CMP-35** `[NEW]` | Phím máy tính: ô bo góc viền đen, inline | Không | Cao hơn dòng chữ một chút | `tcbox` inline |
| **CMP-36** `[NEW]` | Hộp chú thích hình: nền xanh nhạt, viền đen mảnh, mũi tên đỏ | Không | Đặt dưới trục số | Node TikZ |
| Ảnh và tranh | Ảnh phẳng, vuông góc, không viền | Không caption | Không nghiêng (khác CMP-26) | `\includegraphics` |

## M15: Danh sách
- `[CONFLICT]` **CF-28 (CMP-13, CMP-14C):** văn xuôi chương **không dùng bullet vòng**. Nó dùng **chấm nhỏ accent** làm bullet cấp 1.
  - **Nguyên nhân:** SCL v3 gán 14C là cấp 2 từ ngữ cảnh hẹp.
  - **Quy tắc:** 14C là "chấm accent" dùng cho nội dung chương, ở mọi cấp. CMP-13 chỉ dùng cho Introduction và Objectives.
  - Vị trí: chấm tại đầu cột + ≈4U, chữ tại +29U. `[E]`

## M17: Vi chi tiết

- `[REFINED]` `[E]` Tham chiếu chéo:

| Dạng | Định dạng |
|---|---|
| "Question **6**" | Số sans đậm |
| "Example 13" | Chữ thường toàn bộ |
| "part **c** of …" | Nhãn ý sans đậm |
| "Technology box" | Chữ thường |

- `[NEW]` `[E]` Thuật ngữ mới in **đậm đen**, không màu.
- `[NEW]` `[E]` Có cả nháy kép cong “ ” và nháy đơn ‘ ’.
- `[NEW]` `[E]` Số lớn và đơn vị thường dùng khoảng hẹp ("13 284", "2.7 cm") nhưng không nhất quán. Giữ nguyên.
- `[NEW]` `[E]` Lời giải **không có ký hiệu kết thúc**.
- `[CONFLICT]` **CF-17 (WL-17):** ToC ghi "powers **often**", còn tiêu đề mục 1.7 ở tr.15 ghi "powers **of ten**".
  - **Nguyên nhân:** lỗi mất khoảng trắng ở ToC.
  - **Quy tắc:** theo GR-08, ToC dựng lại giữ nguyên văn, tiêu đề dùng "of ten". Nếu muốn sửa lỗi, đó là quyết định của bạn.
- `[REFINED]` Lỗi nghi vấn mới:
  - Tr.18: "1 d.p it is" thiếu dấu chấm.
  - Tr.26: "⁻11 C" thiếu ký hiệu độ.
  - Tr.31, câu 3f: "17 – 12" dùng en dash thay dấu trừ.
  - Khoảng cách trước "°C" không đều giữa các trang.

## M18: Quy tắc ẩn và xung đột còn lại
1. `[NEW]` Nhịp thường gặp là **giảng → Example → Exercise**, nhưng không bắt buộc (tr.28 không có Exercise).
2. `[CONFLICT]` **CF-19 (CMP-22):** phần tiếp BYS ở tr.8 rộng **≈854U** (x 101–955), không phải 923U như khung Summary.
   - **Nguyên nhân:** hộp giữ bề rộng của khung mở chương (≈850) và tỉ lệ chia ≈420/431.
   - **Quy tắc:** mảnh tiếp theo **kế thừa bề rộng và tỉ lệ của mảnh đầu**. Mảnh này căn theo mép trái khối chữ và có ◁.
3. `[CONFLICT]` **CF-16 (GEO-PAGE):** quy đổi theo khổ 195×255 cho ba bộ trị số gần tròn:

| Văn bản | Đo (U) | **195×255** (bp) | 210×275 (bp) |
|---|---|---|---|
| Index | 15,97 / 20,04 | **7,99 / 10,03 (≈8/10)** | 8,61 / 10,81 |
| Thân | 20,00 / 24,0 | **10,01 / 12,02 (≈10/12)** | 10,78 / 12,94 |
| ToC | 18,8 / 26,05 | **9,41 / 13,04 (≈9,5/13)** | 10,14 / 14,05 |

   - **Nguyên nhân:** 210×275 chỉ là khổ chọn tạm.
   - **Đánh giá:** 195×255 `[S]`, độ tin cậy cao. Đây chưa phải số đo bản in. Nếu đổi: `1U = 0,176630 mm = 0,50254 pt (TeX)`. Mọi số theo U giữ nguyên.

---

# C. SCL v4 (DELTA)

### C1. Registry

| ID | Thao tác | Cốt lõi (U) | TT |
|---|---|---|---|
| GEO-PAGE | CONFLICT | Đang 210×275; đề xuất 195×255 | S |
| GEO-BODY | CONFLICT | y 100–1400 | E |
| GEO-IDX | NEW | 4 cột 203, khe 35,7 | E |
| VR-PAR | CONFLICT | Chương +12; Intro +15 | E / S |
| VR-DISP / SEC / BLOCK | NEW | +12 / ≈29–31 / 23–40 | E / S / S |
| COL-15…23 | NEW | Hộp chức năng, mẩu báo, backmatter | E (điểm ảnh) |
| COL-24, 25 | NEW | Xanh lơ, tím | S |
| TYP-BODY | PROMOTED | 20,00 | E (cỡ) |
| TYP-SECH / MINORH / CALL / EXTAB / INDEX | NEW | 29,3 / 18 / 17 trên 22 / cao 14 / 15,97 trên 20,04 | S |
| TYP-CALLTITLE | NEW | Sans bo tròn ≈22 | H |
| TYP-H-SANS | REFINED | Tiểu mục và Exercise ≈23,5–23,8 | S |
| TYP-SUB | CONFLICT | Đen trong bài tập; xanh trong CMP-33 | E |
| CMP-01, 10 | REFINED | Bộ màu backmatter | E |
| CMP-02B | CONFLICT | Hộp đặc + quầng | E |
| CMP-03 | CONFLICT | Index không có tab | E |
| CMP-11C / 11D | REFINED | Tiểu mục, cấp nhỏ | E |
| CMP-14C | CONFLICT | Bullet chấm accent của nội dung chương | E |
| CMP-16 | PROMOTED | Xác nhận trong bài tập | E |
| CMP-22C | REFINED | Example, tab 156×33, nhô 9 | E / S |
| CMP-22 (mảnh tiếp) | CONFLICT | Kế thừa bề rộng mảnh đầu | E |
| CMP-27 | REFINED | 1A…1Y; toàn khối; ngắt không tiêu đề | E |
| CMP-29A / B / C | CONFLICT + REFINED | 3 kiểu bảng | E |
| CMP-30, 31 | REFINED | Thư viện hình, bóng thoại | E |
| CMP-32 | NEW | Tiêu đề mục, tên tại +73 | E |
| CMP-33A / B / C | NEW | Technology, Investigation, Activity | E / S |
| CMP-34 / 35 / 36 | NEW | Mẩu báo, phím, hộp chú thích | E |
| CMP-37 | NEW | Danh sách chỉ mục | E |

### C1b. Global Rules (delta)

| ID | Thao tác | Quy tắc | TT |
|---|---|---|---|
| GR-07 | CONFLICT | Phẳng, trừ thẻ mở chương, ảnh dán, CMP-33 | E |
| GR-10 | CONFLICT | Thêm họ chữ bo tròn cho CMP-33 | H (font) |
| GR-13 | REFINED | Bốn loại bộ màu | E / H |
| GR-14 | CONFLICT | Mặc định dấu âm nâng cao; giữ ngoại lệ nguyên văn | E |
| GR-15 | REFINED | CMP-25 dùng cho CMP-22 nhiều trang; **không** dùng cho CMP-27 | E |
| GR-16 | NEW | Hình, bảng, ảnh không caption, không đánh số | E (mẫu đã xem) |
| GR-17 | NEW | Example đánh số liên tục; Exercise đánh chữ; câu hỏi reset theo Exercise | E (chương 1) |

### C2. Watchlist còn mở

| ID | Cần kiểm chứng | Nguồn cần có |
|---|---|---|
| WL-03 | Khổ in vật lý | Bản in |
| WL-06 | Màu của 19 chương; CMYK | File đầy đủ / nhà xuất bản |
| WL-07 | Font slab, sans, bo tròn gốc | Font gốc |
| WL-09 | Căn, luỹ thừa, biểu thức nhiều tầng | Chương 2, 4, 8 |
| WL-12 | Hộp Puzzle | File đầy đủ |
| WL-14 | Review A, B, C | Tr.128, 220, 301 |
| WL-15 | Đồ thị trục toạ độ | Chương 11, 14 |
| WL-17 | Lỗi nguồn: giữ hay sửa | Quyết định của bạn |
| WL-18 | Khoảng 2 trang ở chương 11, 12 | Tr.192–205 |
| WL-25 | Chương 19 | Tr.306–318 |
| WL-26 | Mở chương trang chẵn | Ví dụ tr.114, 132 |
| WL-27 | Màu bảng, hình, nhãn hộp có đổi theo chương không | Chương 2 trở đi |
| WL-28 | Số chương 2 chữ số, tên chương dài | Tr.181, 203 |
| WL-31 | CMP-02 với tiêu đề dài | Tr.128 |
| WL-33 *(mới)* | Example có reset theo chương không; Exercise đặt mã thế nào ở chương khác | Chương 2 |
| WL-34 *(mới)* | Ký tự trong "Exercise 1O" | Bản in |

File đầy đủ 322 trang đã nằm trong `raw/`, nên phần lớn mục trên có thể kiểm chứng ngay mà không cần thêm mẫu.

---

## Mức sẵn sàng

**Chưa thể cam kết một lập trình viên dựng lại đúng trên 95%.** Tôi chưa biên dịch hay chồng ảnh để đo.

| Hạng mục | Đánh giá định tính |
|---|---|
| Lề, lưới, tab, hộp, màu, hệ đánh số | Đủ để viết `.cls` bản đầu và hiệu chỉnh bằng chồng ảnh |
| Chữ Times | Khớp metric tốt |
| Slab, sans, bo tròn | **Chỉ có font thế hoặc chưa chọn được font**. Đây là nguồn lệch chính |
| Hoạ tiết, số chương, icon, nhân vật, ảnh | **Cần asset riêng** |
| Trùng từng dòng | Cần ngắt dòng, cột, trang và chỉnh khoảng cách bằng tay |
| Phần chưa lấy mẫu | Review, đồ thị, toán phức tạp, chương 19 |

**Về sổ cái:** SCL hiện nằm rải trong **bốn bản** và có nhiều dòng bị bản sau thay thế. Trước khi giao cho người khác hoặc viết `.cls`, hãy yêu cầu **`[CHECKPOINT]`** để hợp nhất thành một bản, bỏ các trị số đã lỗi thời (ví dụ khổ cột 445/33 và đáy thân 1298).

---

# PHỤ LỤC: GIỮ KHỔ 210×275 (sau Phần 4)

Tôi sẽ giữ khổ **210×275 mm** khi dựng bộ LaTeX và không hỏi lại, trừ khi có bằng chứng trực tiếp mới, chẳng hạn số đo từ bản in. Lựa chọn này đã được ghi vào bộ nhớ dự án.

## Cập nhật SCL v4

| ID | Thao tác | Thông số | Trạng thái |
|---|---|---|---|
| GEO-PAGE | Chốt khổ làm việc | **210×275 mm**; `1U = 0,190217 mm = 0,541221 pt (TeX)` | `[HYPOTHESIS]` đối với khổ in thật |

**Với CF-16:** quy tắc đề xuất đổi sang 195×255 **không được áp dụng**. Số đo và phân tích vẫn được lưu để tham chiếu.

## Cỡ chữ ở khổ 210×275

| Văn bản | Cỡ / baseline (U) | pt (TeX) |
|---|---|---|
| Chữ thân | 20,00 / 24,00 | **10,82 / 12,99** |
| Mục lục (chữ mục con) | 18,80 / 26,05 | **10,17 / 14,10** |
| Index | 15,97 / 20,04 | **8,64 / 10,85** |

- Dùng đúng các trị số lẻ này, **không làm tròn thành 10/12 hay 8/10**. Làm tròn xuống sẽ khiến chữ nhỏ đi so với trang, và chỗ ngắt dòng sẽ lệch bản mẫu.
- Nếu định nghĩa mọi kích thước theo U, **tỉ lệ bố cục trên trang không phụ thuộc khổ giấy đã chọn**. Khác biệt là kích thước thật khi in.
- Chiều cao ảnh mẫu quy đổi được 274,67 mm, ngắn hơn khổ giấy khoảng **0,33 mm**. Vì vậy hãy neo toạ độ dọc từ mép trên.

**WL-03 vẫn mở** cho đến khi có số đo từ bản in hoặc thông số từ nhà xuất bản.

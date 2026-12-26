# KẾ HOẠCH KHẮC PHỤC PHẪU THUẬT — `calcet`

Ngày: 2026-11-26. Đầu vào: `docs/QA-audit-2026-11-26.md` (Frozen Register: 54 lỗi, 13 `UNVERIFIABLE`), `plans/blueprint_cls_calculus_et.md` (BP), `design/master_spec_scl_tong_hop.md` (Spec).
**Lượt này không viết code vá và không sửa mã nguồn.** Các thử nghiệm chẩn đoán chỉ chạy trên bản sao trong thư mục tạm.

Viết tắt file: `CLS` calcet.cls · `TOK` tokens · `FNT` fonts · `LAY` layout · `PRI` primitives · `PGS` pagestyles · `HIE` hierarchy · `OPN` opener · `FM` frontmatter · `ICO` icons · `TOC` toc · `CNT` counters · `BOX` boxes · `MATH` math · `FLT` floats · `GFX` graphics · `EX` exercises · `HLP` helpers · `CMPT` compat (mỗi tên ứng với `calcet-<tên>.sty`).

---

## 0. ĐÍNH CHÍNH VÀ BỔ SUNG CHO HỒ SƠ ĐÓNG BĂNG

Chẩn đoán trước khi lập kế hoạch cho 6 kết quả. File kiểm toán được giữ nguyên; các thay đổi ghi ở đây và có hiệu lực cho kế hoạch.

| Mã | Nội dung | Bằng chứng |
|---|---|---|
| E-1 | **BUG-01 đã rõ nguyên nhân.** `EX:16` dựng hộp bằng `\setbox` thô, trong đó `\color` không được bọc nhóm màu riêng. Lệnh trả màu thoát ra ngoài hộp, nên lệnh đẩy màu nằm trong hộp không có lệnh trả tương ứng | Bọc thêm một nhóm TeX quanh phần màu (hoặc dùng dạng `\textcolor`): chữ sau khối trở về (0,0,0,1). Thay bề rộng hộp bằng số: vẫn rò |
| E-2 | **BUG-05: suy luận cũ chỉ đúng một nửa.** Đúng là do thụt treo của `\exercise`, nhưng nó **vẫn còn sau khi đoạn đã kết thúc**. Thêm `\par`, `\noindent` hay `before=` không chữa được | Sau `\par`, `\the\hangindent` = 16,76262pt. Đặt lại hang trước khung: lệch 0,0. Gỡ hang trong `\exercise`: lệch 0,0. Khung không có `\exercise` bên trong vẫn lệch 16,7. Cơ chế TeX giữ hang qua `\par`: **chưa xác định** |
| **ADD-01** | **Lỗi hồ sơ bỏ sót (`P1`, `DEFECT`), cùng gốc E-2.** Mọi phần tử đứng sau một `\exercise` đều lệch phải 16,7 bp: nhãn dải, phần con (a)(b), mục (i)(ii). Các hàng `TYP-EXRANGE`, `TYP-EXPART` ghi `PASS` trong ma trận II.2 là **sai**, phải đọc là `DRIFT` | `t7-exercises` trang 2: "11–12" tại x 63,8 (đúng 47,1); (a) tại 80,5 (đúng 63,8); (i) tại 85,5 (đúng 68,8) |
| E-3 | **BP/ADR-15 mâu thuẫn với PDF gốc.** Trang 79: bài 32 bị cắt giữa hai cột, trong khung Focus. Kiểm toán bỏ sót điểm này | Ảnh render trang 79 của bản trích Quick Check / Exercise Set. Xem quyết định D5 |
| E-4 | **Tiền đề của ADR-02 sai.** TeX Gyre Termes Regular và Bold đều có `smcp` và `c2sc`. Chính ADR-02 yêu cầu dùng `+smcp` khi phông có | `otfinfo -f` trên TeX Live 2025 |
| E-5 | **Giới hạn đã tái hiện cho BUG-02.** Đổi `multicols*` sang `multicols` làm dòng chảy hoạt động lại. Nhưng khi cân cột ở trang cuối, `tcolorbox` Focus **không được chia** sang cột 2 | Thử trên bản sao: `t7-hard` trang 3 cột phải trống; `t-all` Answers lên cùng trang, số trang 6→5. Xem D4 |

**Rủi ro tiềm ẩn cùng gốc E-1.** Còn 4 chỗ dùng `\setbox` thô mà lệnh đặt màu không được bọc: `OPN:20`, `BOX:73`, `FLT:45`, `FLT:80`, cùng `TOC:45` (màu đỏ). Hiện chưa thấy rò nhìn được. Chúng được gia cố trong Batch 1.

---

# PHẦN I — TRIAGE VÀ ĐỒ THỊ PHỤ THUỘC

## I.1 Cụm nguyên nhân gốc

| Cụm | Gốc chung | Thành viên | Sửa gốc giải quyết hoặc mở khóa |
|---|---|---|---|
| RC-A Lưới an toàn & quản trị | Không có assert, không có sổ quyết định | 29, 54, 52 | Mở khóa mọi batch |
| RC-B Nhóm màu | `\setbox` thô chứa `\color` | 01 (+4 chỗ tiềm ẩn) | Chỉ sau đó mới so được màu chữ các trang sau khối |
| RC-C Dòng chảy khối | `multicols*`, `\clearpage` | 02, 03 | Mở khóa 10, 14, 15, 30; đổi phân trang của mọi test M7 |
| RC-D Thụt treo bám lại | `\hangindent` của `\exercise` | 05, ADD-01 | Cho phép gỡ `\hfuzz` (một phần 28) |
| RC-E Overlay Focus | Chỉ có `overlay first`, sai gốc tọa độ dọc | 04, 12 | Sửa chung một macro style |
| RC-F Che chẩn đoán | `\vbadness`, `\hbadness`, `\hfuzz` | 28 | Mở khóa số liệu log tin được |
| RC-G Heading tự vẽ | Thiếu đoạn trong node, thiếu cơ chế sectioning | 06, 08, 40 | Cùng cụm macro trong `HIE` |
| RC-H Small caps giả | Duyệt từng token | 09 | Dùng `smcp` thật (E-4), xóa luôn nguồn gốc lỗi |
| RC-I Ngữ nghĩa khối bài tập | Bộ đếm, khối không cắt, chiều cao dải | 07, 47, 10 | Phải xong trước 20 |
| RC-J Đơn vị & token nền | Lead bp ghi thành pt; token hỏng | 43, 44 | Phải xong trước 30, 35, 45 |
| RC-K Accent | Màu cứng ở thành phần phụ | 11, 13, 16 | Một cơ chế alias màu |
| RC-L Key & hộp bảng/hình | Key rò, nội dung giãn `\hsize` | 18, 19, 20 | 19 phải sửa trước 20 |
| RC-M Giá trị "estimated" khi Spec đã có số | Token hiệu chỉnh tay | 30, 31, 32, 35 | Cùng nguyên tắc, khác module |
| RC-N Hợp đồng công khai | API viết theo code, chuỗi nhãn cứng | 49, 39 | Làm sau khi mọi macro đã ổn định |
| RC-O Hằng số rải rác | Không có cổng chặn | 27 | Làm cuối, là refactor thuần |

## I.2 Đồ thị phụ thuộc

```text
B0 Lưới an toàn + sổ ADR
 ├─► B1 Màu + dòng chảy (P0)
 │     └─► B2 Thụt treo + Focus + gỡ che (P0)
 │            └─► B4 Ngữ nghĩa khối bài tập (P0/P1)
 ├─► B3 Biên dịch + heading (P0)
 └─► B5 Token nền, phông, option, parity            (sau B2, B3)
        ├─► B6 Phân cấp, header, TOC                (sau B1, B3)
        ├─► B7 Thành phần khối bài tập              (sau B4, B5)
        ├─► B8 Bảng, hình, đồ họa                   (sau B4, B5)
        └─► B9 Hộp, ví dụ, tham chiếu               (sau B3, B5)
               └─► B10 Toán, danh sách, tiền phần
                      └─► B11 API + bản địa hóa     (sau B6–B10)
                             └─► B12 Dọn SSOT
                                    └─► Tái kiểm toán
```

**Hai chỗ xếp thứ tự khác quy ước tầng, có lý do:**
- BUG-29, 52, 54 (tầng 5 theo nhãn) nằm ở **B0**. Không có assert và sổ quyết định thì không chứng minh được "không hồi quy".
- BUG-28 nằm ở **B2**. `\hfuzz` đang che đúng lỗi P0 BUG-05.

**Tầng 1 không có option clash.** Thứ tự nạp gói hiện biên dịch được trên cả hai engine, nên bị khóa. Ngoại lệ duy nhất là thêm gói `url` ở B6, trước `hyperref`.

## I.3 Ma trận phân bổ 100% `BUG-XX`

Mọi batch còn được ghi vào `tests/` và `docs/` của riêng nó. Không có mục nào `[DEFERRED]`. BUG-50 là mục **có điều kiện** theo D1.

| Mã | Mức | Nguyên nhân gốc | Batch | File được sửa | Rủi ro |
|---|---|---|---|---|---|
| BUG-01 | P0 | `\setbox` thô chứa màu | B1 | EX, OPN, BOX, FLT, TOC (chỉ các dòng nêu) | TB |
| BUG-02 | P0 | `multicols*` | B1 | EX, TOK | **Cao** |
| BUG-03 | P0 | `\clearpage` cứng, `exset` chết | B1 | EX, TOK | TB |
| BUG-04 | P0 | thiếu overlay trạng thái không ngắt | B2 | EX | Thấp |
| BUG-05 | P0 | hang bám lại (E-2) | B2 | EX | TB |
| BUG-06 | P0 | node thiếu đoạn; kẻ neo dòng 1 | B3 | HIE, TOK | TB |
| BUG-07 | P0 | bộ đếm hình độc lập | B4 | EX | TB |
| BUG-08 | P0 | thiếu tham số tùy chọn | B3 | HIE | Thấp |
| BUG-09 | P0 | small caps giả | B3 | FNT, BOX | TB |
| BUG-10 | P0 | chiều cao dải tĩnh | B4 | EX, TOK | **Cao** |
| BUG-11 | P1 | màu cứng | B7 | EX, FLT, HLP | TB |
| BUG-12 | P1 | nhầm độ lệch tâm với cạnh trên | B2 | EX, TOK | Thấp |
| BUG-13 | P1 | không gọi legend | B7 | EX | Thấp |
| BUG-14 | P1 | không đặt mark | B6 | EX, PGS | TB |
| BUG-15 | P1 | chuỗi cứng, thiếu chú dẫn | B7 | EX, TOK | TB |
| BUG-16 | P1 | sai TYP ID | B7 | EX, TOK | Thấp |
| BUG-17 | P1 | TYP-LIST không kích hoạt | B10 | FM | Thấp |
| BUG-18 | P1 | khoảng giãn nằm ngoài ô | B8 | FLT, TOK | TB |
| BUG-19 | P1 | key không cục bộ | B8 | FLT | TB |
| BUG-20 | P1 | chỉ có một bố cục | B8 | FLT, EX, TOK | **Cao** |
| BUG-21 | P2 | không nhận file ảnh | B8 | FLT | Thấp |
| BUG-22 | P1 | thiếu tên tham chiếu | B9 | BOX, CNT, CMPT | TB |
| BUG-23 | P1 | node không giới hạn rộng | B6 | OPN, TOK | TB |
| BUG-24 | P1 | `setlist` toàn cục | B7 | EX | Thấp |
| BUG-25 | P1 | option không hiện thực | B5 | CLS, HLP, PRI, TOK | TB |
| BUG-26 | P1 | ◀ mở đoạn riêng | B9 | BOX | TB |
| BUG-27 | P1 | hằng số rải rác | B12 | mọi `.sty`, CLS, `tests/check-hardcode.sh` | **Cao** |
| BUG-28 | P1 | che chẩn đoán | B2 | LAY, TOC, EX | TB |
| BUG-29 | P1 | không có hồi quy tự động | B0 | `tests/` | Thấp |
| BUG-30 | P2 | token đầu khối hiệu chỉnh tay | B7 | EX, TOK | TB |
| BUG-31 | P2 | khoảng TOC "estimated" | B6 | TOC, TOK | TB |
| BUG-32 | P2 | hằng `-4.5bp` | B10 | MATH, TOK | Thấp |
| BUG-33 | P2 | Bold và sans mặc định không gán | B5 | FNT, ICO, TOK | TB |
| BUG-34 | P1 | RGB chuyển tự động | B5 | CLS, TOK | TB |
| BUG-35 | P2 | `EX/before` chưa theo §P6 | B9 | TOK, BOX | TB |
| BUG-36 | P2 | nhãn Solution một kiểu | B9 | BOX | Thấp |
| BUG-37 | P2 | khối bullet 2 cột không có điểm kết | B10 | HIE | TB |
| BUG-38 | P2 | hộp số cố định | B6 | OPN, HIE, TOK | Thấp |
| BUG-39 | P2 | nhãn cứng | B11 | HLP, BOX, FLT, EX | TB |
| BUG-40 | P2 | subsection không neo | B3 | HIE | TB |
| BUG-41 | P2 | thiếu cỡ toán khối phụ | B10 | MATH, BOX, TOK | TB |
| BUG-42 | P2 | thiếu quy tắc URL, Supplements | B6 | FM, CLS, CMPT, TOK | TB |
| BUG-43 | P2 | lẫn pt/bp | B5 | TOK | **Cao** |
| BUG-44 | P2 | vệ sinh token | B5 | TOK, FLT | Thấp |
| BUG-45 | P2 | skip display cộng strut | B9 | BOX | TB |
| BUG-46 | P2 | thiếu style | B8 | GFX, TOK | Thấp |
| BUG-47 | P1 | không giữ khối bài | B4 | EX | **Cao** |
| BUG-48 | P1 | vô hiệu link khi lấy tiêu đề | B6 | TOC | **Cao** |
| BUG-49 | P1 | API lệch BP | B11 | HIE, OPN, BOX, FLT, PRI, LAY, EX, TOC, HLP | TB |
| BUG-50 | P1 | thiếu `proof` (theo ADR-12) | B9 | BOX | Thấp |
| BUG-51 | P1 | chiều cao hộp không truyền sang mục | B6 | OPN, HIE, TOK | TB |
| BUG-52 | P1 | quyết định không vào sổ ADR | B0 | `docs/adr/` | Thấp |
| BUG-53 | P2 | parity lúc xử lý | B5 | LAY, BOX, FLT | **Cao** |
| BUG-54 | P2 | thiếu hard case | B0 | `tests/` | Thấp |
| ADD-01 | P1 | hang bám lại (E-2) | B2 | EX | TB |

**Số lỗi mỗi batch:** B0 3 · B1 3 · B2 4 (+ADD-01) · B3 4 · B4 3 · B5 6 · B6 7 · B7 6 · B8 5 · B9 6 · B10 4 · B11 2 · B12 1. **Tổng 54, cộng ADD-01.**

## I.4 Lịch đóng `UNVERIFIABLE`

"Đóng" nghĩa là có kết luận `PASS`, mở `BUG` mới, hoặc ghi nhận giới hạn bằng ADR. Thiếu tư liệu thì giữ `UNVERIFIABLE`, **không** được đổi thành `PASS`.

| Mã | Nội dung | Đóng tại | Cần gì | Chặn batch |
|---|---|---|---|---|
| U-01 | Duyệt ADR-03/04/12/18/23 | Cổng ra B0 | Trả lời D1 | B3 (ADR-03/04), B9 (12), B5 (23), B6 (18) |
| U-02 | ADR-26/27/28 và sửa ADR đã khóa | Cổng ra B0 | Trả lời D2 | B1 |
| U-03 | Màu ≤ 3% | Sau B5 | Công cụ đọc toán tử màu CMYK trên PDF gốc và PDF xuất. PDF gốc dạng vector nên so được trị CMYK; mẫu pixel cần quy trình quản lý màu | Không chặn; cần cho IV |
| U-04 | Chồng ảnh 600 dpi | Sau B10 | 4 trang tái dựng cùng chữ với gốc (mở chương, trang 72, trang 79, trang 128). Chữ do người dùng cung cấp hoặc gõ lại để kiểm nội bộ | Cổng IV |
| U-05 | `fonts=licensed` | Chỉ khi có Formata | File phông có giấy phép | Không chặn |
| U-06 | `math=stix`, công thức cao | Cổng ra B10 | Test mới và số đo | B11 |
| U-07 | Icon STR-06 | Cổng ra B6 | Vector trích từ gốc, hoặc duyệt ADR-18 | Không chặn nếu D1 duyệt ADR-18 |
| U-08 | Hộp lề sai trang/parity | **Đầu B5**, trước khi sửa 53 | Test quét điểm ngắt trên trang chẵn và lẻ | B5 |
| U-09 | CMP-09, CMP-11, TYP-BI12 | Cổng ra B10 | Test mới | B11 |
| U-10 | Biến thể hộp tiểu sử | Cổng ra B9 | Test recto và test tràn; trang gốc chỉ có mẫu verso | B10 |
| U-11 | Thứ tự toán tử GR-16 | Cổng ra B6 | Dump content stream trang mở chương | B7 |
| U-12 | Dấu ⋮ chạm kẻ | Cổng ra B8 | Render ≥ 600 dpi | B9 |
| U-13 | Watchlist chưa có mẫu | IV | Trang mẫu gốc (có thể tìm trong bản PDF 1318 trang; khổ file đó là 240×336 nên **không** dùng để đo tọa độ) | Không chặn |

---

# PHẦN II — RÀO CHẮN CHỐNG HỒI QUY

## II.1 Tọa độ vàng

Đơn vị bp, dung sai ±0,2. B0 chuyển bảng này thành assert. Chỉ được đổi một dòng khi batch có ghi rõ và kèm số Spec.

**Chưa phải mọi số đều do kiểm toán viên tự đo.** Một số giá trị lấy từ `frozen-api` (ví dụ G-04 phần thân 179,0; G-05 hình học ô; G-07 dòng ngắn 7,2; G-10 chiều cao 188,4). B0 phải đo lại từng dòng trên mã hiện tại. Dòng nào không khớp thì ghi XFAIL và báo người dùng; **không** được nới dung sai hay sửa số để thành PASS.

| ID | Giá trị phải giữ | Nguồn test | Batch được phép làm đổi |
|---|---|---|---|
| G-01 | Header 42,9; dòng đầu 67,0; folio mở chương 709,8 | t2-pagestyles | Không |
| G-02 | Cột recto 206,7→565,4; verso 190,6→549,3 | t2-grid | Không |
| G-03 | Số chương 78,0; tên 126,9; mục đầu 436,5; intro 460,4 | t3-opener | B6 chỉ khi tóm tắt dài |
| G-04 | Khối đỏ tiền phần x 206,7–278,4, y −10,7–96,9; tiêu đề 128,8; thân 179,0 | t3-frontmatter | B6 chỉ với tiêu đề ≥ 2 dòng |
| G-05 | Mục 1 dòng: ô x 63,3–87,2, đỉnh 422,5; kẻ = baseline + 5,5 | t3-hierarchy | Không (B3 chỉ đổi ca ≥ 2 dòng) |
| G-06 | TOC trang 1: 128,8 / 242,4 / 257,3 / 271,2 / 351,4; tổng 5 trang | t4-toc | Không |
| G-07 | Công thức thấp: 19,3 / 19,4 / 17,9 / dòng ngắn 7,2 | t6-math | Không |
| G-08 | Hộp định nghĩa verso x 190,6–549,3; 2 dòng cao 33,6; số x +7,0 | t5-boxes | B9 chỉ với ca kết bằng display |
| G-09 | Tiểu sử verso: wrap x 89,0; khung ảnh 35,2–85,2 | t5-boxes | Không |
| G-10 | Tiểu sử 16 dòng cao 188,4 | t5-boxes | B5 phải hiệu chỉnh lại sau BUG-43 |
| G-11 | Cột bài tập 2 tại x 310,1 (verso); số "1." đầu cột 1 tại 51,8 | t7-exercises | Không |
| G-12 | Head đầu trang baseline 69,0 | t7-exercises | Không |
| G-13 | Dải MC: x −16,6→631,4; đỉnh 79,9 | t-all | Không. **Chiều cao 392,6 không còn được khóa** (BUG-10) |
| G-14 | Chữ thân màu CMYK (0,0,0,1) | mọi test | Không (assert này đang FAIL tới hết B1) |

## II.2 Vùng khóa

| Vùng | Quy định |
|---|---|
| `design/`, `plans/blueprint_*.md`, `docs/QA-audit-*.md` | Cấm sửa. Quyết định mới ghi vào `docs/adr/` |
| `docs/frozen-api-M1…M7.md` | Chỉ **thêm** mục ở cuối, kèm số ADR |
| Tên token, tên màu, macro công khai đã đóng băng | Không đổi tên, không đổi nghĩa, không xóa. Chỉ thêm |
| Khối `\RequirePackage` trong CLS và thứ tự `unicode-math`, `hyperref`, `bookmark`, `cleveref` | Giữ nguyên. Ngoại lệ: `url` ở B6 |
| `PGS:17–47` định nghĩa `ps@calcet-*` | Khóa; B6 chỉ đụng `\chaptermark`/`\sectionmark` hoặc thêm helper mark |
| `LAY:20–37` geometry | Khóa toàn bộ chuỗi |
| `MATH:15–20` display skips | Khóa; `DISP/*` không đổi |
| `TOC` công thức đặt hàng chương và mục (`:20–47`) | Khóa trừ các dòng batch nêu đích danh |
| Giá trị CMYK COL-01…23 | Khóa tuyệt đối |

## II.3 Bất biến mọi batch

1. **Chụp trạng thái trước batch.** Dự án chưa có Git (xem D9). Không có bản chụp thì không được bắt đầu.
2. Biên dịch toàn bộ test bằng **LuaLaTeX và XeLaTeX**, trên cùng TeX Live 2025 và cùng bộ phông. 0 error, trừ `t1-neg`.
3. Mọi assert vàng đang PASS phải tiếp tục PASS. Assert của lỗi trong batch chuyển từ XFAIL sang PASS. XFAIL của batch sau không được tự nhiên đổi trạng thái mà không giải thích.
4. **So ảnh 150 dpi** các trang không thuộc phạm vi batch. Có khác biệt thì phải giải trình từng trang.
5. Số dòng của `check-hardcode.sh` (hiện **68**) không được tăng. Giá trị mới vào `TOK`, có trạng thái đúng lược đồ.
6. **Cấm thêm** `\hfuzz`, `\vbadness`, `\hbadness`, `\vfuzz` để qua cổng.
7. Mọi `\setbox` mới có đặt màu hoặc đổi TYP phải bọc nhóm màu.
8. Không cập nhật baseline cho tới khi cổng ra đạt và người dùng đã xem trang thay đổi.
9. Xuất đầy đủ nội dung đã sửa, không rút gọn. Ngoài phạm vi cho phép thì dừng và báo, không tự mở rộng.

---

# PHẦN III — CÁC ĐỢT VÁ

## BATCH 0 — Lưới an toàn và sổ quyết định

**1. Mục tiêu:** BUG-29, BUG-54, BUG-52. Đóng U-01, U-02.

**2. Phạm vi**
- Được sửa: `tests/**` (không ghi đè PDF baseline cũ), tạo `docs/adr/ADR-register-addendum.md`.
- Cấm: mọi `calcet*`, `design/`, `plans/`.

**3. Đặc tả**
- Tạo bản chụp ban đầu (theo D9).
- Tạo một lệnh chạy hồi quy duy nhất. Lệnh này: biên dịch trong thư mục build tách biệt trên 2 engine; đọc tọa độ và màu bằng `pdfplumber`, link bằng `pypdf`; so với file kỳ vọng; trả mã thoát khác 0 khi có FAIL hoặc XPASS ngoài dự kiến.
- Ghi dấu môi trường: phiên bản TeX, tên PostScript của mọi phông nhúng. Khác dấu thì dừng.
- Chuyển G-01…G-14 thành assert.
- Dựng `tests/probes/p01…p23` từ phụ lục hồ sơ. Bản trong thư mục tạm có thể đã mất, không được dựa vào nó. Thêm `p24` cho ADD-01. Mỗi probe có assert, đánh dấu XFAIL kèm mã lỗi.
- BUG-54: thêm ca test `lang=vietnamese` với 20 chữ dấu chồng; `fonts=licensed` thiếu phông; subsection ép ở cuối trang; toán 8,5 trong `remark`; công thức `split`; Table Ex-11; bảng toàn khối **ép** ở trang chẵn; `graphpanel` thứ ba.
- Baseline mới chỉ chứa các trang được khai là sạch. Trang dính lỗi đã biết **không** được làm baseline.
- BUG-52: sổ phụ lục ADR, mỗi mục có bối cảnh, quyết định, trạng thái, người duyệt, ngày. Ghi theo D1/D2: ADR-03/04/12/18/23; ADR-26, 27; **ADR-28 bị bác** (mâu thuẫn BUG-48); các sửa đổi ADR-08 (639→637), ADR-14 (`needspace` 55→150 bp); kiến trúc không dùng `fancyhdr`/`titlesec`/`titletoc`; `microtype protrusion=false`; thứ tự `babel`/`amsmath`; namespace token. Mục chưa được duyệt ghi "PENDING", **không** tự gán "APPROVED". Nếu D2 chọn hoàn tác một mục, phần code được thực hiện ở B5.

**4. Side-effect:** Không đụng mã nguồn. Rủi ro chính là assert sai làm khóa nhầm lỗi; phòng bằng cách chỉ khóa giá trị có số Spec hoặc số đo gốc.

**5. Kiểm thử:** Chạy trên mã hiện tại: G-01…G-13 được đo lại và PASS (dòng không khớp xử lý theo ghi chú ở II.1); G-14 và mọi probe lỗi ra XFAIL; 0 XPASS. Đảo thử một giá trị kỳ vọng thì lệnh phải trả mã lỗi.

**6. Cổng ra:** Một lệnh cho kết quả lặp lại giống nhau qua 2 lần chạy; sổ ADR đầy đủ mục; có bản chụp.

**7. Lệnh kích hoạt**
```text
Thi công BATCH 0 theo docs/REMEDIATION-PLAN-2026-11-26.md (Phần II và Batch 0). Chỉ xử lý BUG-29, BUG-54, BUG-52.
Được tạo/sửa: tests/** (không ghi đè tests/baseline/*.pdf cũ), docs/adr/ADR-register-addendum.md. CẤM sửa calcet*, design/, plans/, docs/QA-audit-*, docs/frozen-api-*.
Yêu cầu: lệnh hồi quy duy nhất (LuaLaTeX + XeLaTeX, assert tọa độ/màu/link, khóa môi trường phông); G-01..G-14 thành assert; dựng lại probes p01..p23 từ phụ lục hồ sơ kiểm toán và thêm p24 cho ADD-01, gắn XFAIL theo mã lỗi; thêm đủ hard case của BUG-54; ghi sổ ADR theo quyết định D1/D2 của tôi: <điền>. Mục tôi chưa duyệt ghi PENDING.
Cổng ra: đo lại G-01..G-13 trên mã hiện tại (dòng không khớp thì để XFAIL và báo tôi, không sửa số), G-14 và mọi probe lỗi XFAIL, 0 XPASS, hai lần chạy giống nhau. Báo cáo kết quả thật, không cập nhật baseline cho trang dính lỗi.
```

---

## BATCH 1 — Nhóm màu và dòng chảy khối (P0)

**1. Mục tiêu:** BUG-01, BUG-02, BUG-03.

**2. Phạm vi**
- Được sửa: `EX` (`\calcet@xshead`, `\calcet@xsfirst`, `calcet@xscols`, các môi trường `quickcheck`, `quickcheckanswers`, `exerciseset`, `chapterreview`, `makingconnections`); `TOK` (chỉ thêm); riêng việc bọc nhóm màu: `OPN:20`, `BOX:73`, `FLT:45`, `FLT:80`, `TOC:45`.
- Cấm: `LAY`, `PGS`, `HIE`, `PRI`, `MATH`; style `calcetfocus` (để B2); `\exercise`.

**3. Đặc tả**
- **BUG-01:** nội dung hộp head ở `EX:16` được dựng trong một nhóm màu riêng nằm **bên trong** hộp, tương đương ngữ nghĩa lưu hộp chuẩn của LaTeX. Áp cùng quy tắc cho 5 chỗ tiềm ẩn. Không thay bằng cách đặt lại màu đen sau khối.
- **BUG-02** (theo D3, mặc định A): bỏ dạng sao, dùng `multicols` với `\raggedcolumns`, `\columnsep` giữ `GEO-06/col-sep`. Cân cột chỉ xảy ra ở trang cuối của khối; các trang trước vẫn đổ tuần tự. `\multicolsep=0` giữ nguyên. Thêm token ngưỡng chỗ tối thiểu để head không mồ côi cuối trang (đủ head, thanh và 2 dòng bài).
- **BUG-03:** `exerciseset` đọc `\calcet@opt@exset`: `newpage` thì xuống trang mới; `flow` thì đặt theo dòng chảy. `chapterreview` **luôn** theo dòng chảy, không phụ thuộc `exset`. `makingconnections` giữ trang riêng.
- Khoảng dọc khi đứng giữa trang (baseline→baseline): trước Quick Check 26,0; trước Review 35,4 sau dòng đáp án; Answers `XS/ans-before` (36,2 plus 32). Giữa trang cho Exercise Set: dùng `XS/before` và gắn `estimated` (Spec không có mẫu).
- Khi head rơi đúng đầu trang (kể cả ở chế độ `flow`), baseline phải là 69,0. Cần hai nhánh: đầu trang và giữa trang.
- Không đụng nhịp từ thanh tới dòng đầu (BUG-30 thuộc B7).

**4. Side-effect**
- Phân trang của mọi test M7 và `t-all` sẽ đổi. Đây là thay đổi dự kiến.
- **E-5:** Focus trong trang cân cột có thể không chia sang cột 2. B1 chấp nhận và ghi XFAIL; B2 xử lý theo D4. Nếu xuất hiện **mất chữ, chữ vượt trang, hoặc chữ chồng** thì dừng batch.
- Cảnh báo tràn dải MC vẫn sai (B4).
- Bọc nhóm ở `TOC:45` phải giữ G-06.

**5. Kiểm thử**
- Hết lỗi: p08 (`flow` và `newpage` cho hai số trang đúng), p09 (`AFTERQC.` cùng trang 1, màu đen), `t7-hard-off` "Text after." đen. Thêm ca: chữ sau Review, sau MC, sau Answers đều đen.
- Ca dòng chảy: Answers ngay sau Exercise Set ngắn; Review bắt đầu giữa trang; Exercise Set rơi sát đáy trang.
- Hồi quy: G-01…G-14 (G-14 chuyển sang PASS); G-11, G-12.

**6. Cổng ra:** 0 chữ thân khác màu K100 trên mọi test, cả 2 engine; p08, p09 PASS; không mất ký tự nào so với bản trước (so tập chữ trích từ PDF, bỏ header/folio).

**7. Lệnh kích hoạt**
```text
Thi công BATCH 1 theo docs/REMEDIATION-PLAN-2026-11-26.md. Chỉ xử lý BUG-01, BUG-02, BUG-03 (đọc mục 0: E-1, E-5). Quyết định D3 = <A|B>.
Được sửa: calcet-exercises.sty (xshead, xsfirst, calcet@xscols, 5 môi trường khối), calcet-tokens.sty (chỉ thêm); và CHỈ để bọc nhóm màu: calcet-opener.sty:20, calcet-boxes.sty:73, calcet-floats.sty:45 và :80, calcet-toc.sty:45. CẤM sửa layout, pagestyles, hierarchy, primitives, math, style calcetfocus, \exercise.
Làm đúng mục 3 của Batch 1; giữ bất biến II.3; chụp trạng thái trước khi sửa. Không thêm hfuzz/badness, không thêm số cứng.
Cổng ra: mọi chữ thân K100 trên 2 engine; p08 và p09 PASS; G-01..G-14 PASS; không mất chữ. Nếu có chữ tràn, chồng hoặc mất thì dừng và báo. Chạy lệnh hồi quy và báo kết quả thật.
```

---

## BATCH 2 — Thụt treo, Focus on Concepts, gỡ che chẩn đoán (P0)

**1. Mục tiêu:** BUG-04, BUG-05, BUG-12, BUG-28, ADD-01. Đây cũng là nơi quyết định D4.

**2. Phạm vi**
- Được sửa: `EX` (`\exercise`, `\exgroup`, `exparts`, `\exroman`, `\exfigure` phần đầu vào, `calcet@xscols`, style `calcetfocus`, `focusonconcepts`); `TOK` (nhóm FOC); `LAY:43`; `TOC:70`.
- Cấm: `LAY` các dòng khác; `BOX`; bộ đếm `exfig` (B4); màu accent (B7).

**3. Đặc tả**
- **BUG-05 và ADD-01:** tạo **một** helper nội bộ "kết thúc ngữ cảnh bài tập", đưa hang về 0 và hangafter về 1. Gọi helper ở đầu `\exgroup`, `focusonconcepts`, `exparts`, `\exroman`, `\exfigure` và khi đóng `calcet@xscols`. `\exercise` tự đặt lại hang của nó như cũ.
- **Không đặt lại hang trong `\par` nói chung.** Đoạn thứ hai và phần chữ sau công thức trong cùng một bài hiện canh đúng tại +16,7 nhờ chính hiện tượng này. Hành vi đó phải được giữ, và phải có assert **trước khi** sửa.
- Vị trí đích (so lề cột): nhãn dải 0; phần con 16,7; (i) 21,7; STR-21 mép trái +0,2, rộng 238,6; số bài trong khung tại hộp + 6,7.
- Gỡ `\hfuzz=17bp` ở `focusonconcepts`.
- **BUG-04:** nhãn và thanh phải có ở trạng thái `unbroken` giống `first`; không có ở `middle`, `last`.
- **BUG-12:** giữ `FOC/bar-dy`=2,3 với nghĩa đúng "tâm thanh nằm dưới cạnh khung". Cạnh trên thanh = cạnh khung − (h/2 − dy), tức cao hơn khung khoảng 4,2. Cạnh trái thanh tại lề cột. Baseline nhãn = đáy thanh − 4,0. Tăng khoảng trước hộp đủ để thanh không chạm dòng trên.
- **D4:** nếu chọn A, ghi ADR giới hạn và giữ `tcolorbox`. Nếu chọn B, trước hết làm thử nghiệm cô lập trong thư mục tạm cho khung hở an toàn với `multicols` (hai cạnh bên theo đoạn cột, cạnh trên chỉ ở đầu, cạnh dưới chỉ ở cuối). **Tính khả thi của B chưa được kiểm chứng.** Thử nghiệm thất bại thì dừng và hỏi lại. Tên môi trường `focusonconcepts` không đổi.
- **BUG-28:** xóa `\vbadness=10000` ở `LAY:43`, giữ `\flushbottom` và `\emergencystretch` (M1 cho phép). `TOC:70`: bỏ `\hbadness=10000`; `\hfuzz` thu về đúng 18,5 bp, đưa vào token, chỉ trong phạm vi mô tả web (ADR M4 cho phép URL tràn). Cảnh báo lộ ra được **liệt kê** vào danh sách kỳ vọng có lý do; không được bịt lại.

**4. Side-effect:** Đặt lại hang sai chỗ sẽ làm đoạn tiếp theo của bài tụt về mép cột. Gỡ `\vbadness` có thể sinh nhiều `Underfull \vbox` ở trang thân; mỗi cái là một phát hiện, nếu do khoảng cách cứng thì ghi nhận, không sửa lan sang module khác.

**5. Kiểm thử**
- Hết lỗi: p13 (khung ngắn có nhãn), p24 (nhãn dải, (a), (i) sau bài đúng x), t7-exercises và t7-hard trên trang chẵn và lẻ: khung không vượt cột.
- Ca mới: bài 2 đoạn; bài có công thức rồi chữ tiếp theo; `exparts` đứng liền sau bài.
- Hồi quy: G-06, G-11; hình học thanh nhãn 99,6×12,95.

**6. Cổng ra:** 0 `Overfull` từ `focusonconcepts` khi không có `hfuzz`; nhãn xuất hiện đúng 1 lần mỗi khối; mọi x ở mục 3 sai ≤ 0,3; danh sách cảnh báo còn lại được liệt kê đủ.

**7. Lệnh kích hoạt**
```text
Thi công BATCH 2 theo docs/REMEDIATION-PLAN-2026-11-26.md. Chỉ xử lý BUG-04, BUG-05, BUG-12, BUG-28, ADD-01 (đọc mục 0: E-2, E-5). Quyết định D4 = <A|B>.
Được sửa: calcet-exercises.sty (exercise, exgroup, exparts, exroman, đầu vào exfigure, calcet@xscols, calcetfocus, focusonconcepts), calcet-tokens.sty (nhóm FOC + token hfuzz mô tả web), calcet-layout.sty CHỈ dòng 43, calcet-toc.sty CHỈ dòng 70. CẤM sửa file khác, bộ đếm exfig, màu accent.
Bắt buộc: viết assert cho bài 2 đoạn (đoạn 2 tại +16,7) TRƯỚC khi sửa; không reset hang trong \par toàn cục; không thêm hfuzz/badness mới. Nếu D4=B, thử nghiệm khả thi trong thư mục tạm trước, thất bại thì dừng và hỏi.
Cổng ra: p13, p24 PASS; 0 Overfull từ Focus; vị trí đúng ±0,3; liệt kê mọi cảnh báo mới lộ ra. Giữ bất biến II.3.
```

---

## BATCH 3 — Lỗi biên dịch và heading (P0)

**1. Mục tiêu:** BUG-06, BUG-08, BUG-09, BUG-40.

**2. Phạm vi**
- Được sửa: `HIE` (`\section*`, `\calcet@sectionhead`, `\subsection*`), `BOX:24–25` và lời gọi nhãn, `FNT:49–57`, `TOK` (chỉ thêm).
- Cấm: hình học hộp định nghĩa; `OPN`; `TOC`; `\sectionintro` (trừ khi cần neo).

**3. Đặc tả**
- **BUG-06** (ADR-13): tiêu đề trong node kết thúc đoạn bên trong để nhận giãn dòng TYP-SEC 16,2 (= 13,5×1,2). Dòng sau thẳng cột dòng đầu. Ô vuông và số **ở lại dòng đầu** (M3 pitfall d). Kẻ ngang nằm tại baseline **dòng cuối** + 5,5. Khoảng sau heading tính từ baseline dòng cuối (29,9 / 23,9). Số dòng đo từ hộp thực, không đoán theo độ dài chuỗi. Với 1 dòng, mọi tọa độ trùng hệt hiện tại. Giữ z-order: ô vẽ đè kẻ.
- **BUG-08:** `\subsection` nhận đủ dạng `[ngắn]{dài}`, `{dài}`, `*{dài}`. Tiêu đề ngắn dùng cho bookmark và `\nameref`.
- **BUG-40:** dạng không sao tạo neo đích và bookmark cấp 2, ghi dòng `subsection` vào `.toc` (TOC vẫn không in vì `tocdepth=1`). **Không** đánh số và không hiện số (CMP-22). `\ref` tới nhãn đặt sau subsection nhảy đúng vị trí. Dạng sao không tạo bookmark.
- **BUG-09** (E-4): thay toàn bộ small caps giả bằng tính năng `smcp` thật của TeX Gyre Termes (đậm thật), đúng mệnh đề của ADR-02. Không còn `\edef` tiêu đề và không duyệt từng ký tự. Giữ tên `\calcetsc`, `\calcetscbf`. Nhãn mặc định nhập chữ thường ("definition"); tiêu đề do tác giả nhập giữ chữ hoa đầu từ. Math và lệnh trong tiêu đề đi qua nguyên vẹn. Nếu phông được chọn thiếu `smcp`: cảnh báo một lần và dùng chữ thường đậm, không quay lại cách duyệt token. Ghi bổ sung ADR-02a.

**4. Side-effect:** `smcp` làm đổi bề rộng nhãn, nên vị trí chữ thân sau nhãn và có thể số dòng hộp đổi. G-08 (mép hộp, x số) phải giữ. Heading nhiều dòng đẩy nội dung xuống, có thể đổi phân trang của `t3-stress`, `t3-hierarchy`.

**5. Kiểm thử:** p01, p03, p04 PASS; thêm tiêu đề `theorem` chứa phân số và macro người dùng; tiếng Việt có dấu trong small caps, 0 `Missing character`; mục 2 và 3 dòng: không nét nào giao với hộp chữ (assert hình học); `\ref`, `\nameref`, bookmark cho subsection. Hồi quy G-03, G-05, G-08.

**6. Cổng ra:** 3 probe biên dịch trên 2 engine; không có giao cắt kẻ–chữ; nhãn dùng glyph small caps thật (kiểm bằng `pdffonts` và ảnh).

**7. Lệnh kích hoạt**
```text
Thi công BATCH 3 theo docs/REMEDIATION-PLAN-2026-11-26.md. Chỉ xử lý BUG-06, BUG-08, BUG-09, BUG-40 (đọc mục 0: E-4).
Được sửa: calcet-hierarchy.sty (section, sectionhead, subsection), calcet-boxes.sty (chỉ macro nhãn small caps và lời gọi), calcet-fonts.sty (chỉ khối small caps), calcet-tokens.sty (chỉ thêm), bổ sung ADR-02a vào docs/adr/. CẤM sửa hình học hộp, opener, toc.
Heading nhiều dòng: pitch 16,2; ô vuông ở dòng đầu; kẻ ở baseline dòng cuối +5,5; 1 dòng phải trùng tọa độ cũ. Dùng smcp thật, xóa small caps giả, giữ tên \calcetsc và \calcetscbf. Subsection không đánh số nhưng có neo và bookmark.
Cổng ra: p01, p03, p04 PASS trên 2 engine; không kẻ cắt chữ; G-03, G-05, G-08 PASS. Giữ bất biến II.3.
```

---

## BATCH 4 — Ngữ nghĩa khối bài tập

**1. Mục tiêu:** BUG-07, BUG-47, BUG-10.

**2. Phạm vi**
- Được sửa: `EX` (`exfig`, `\exfigure`, `\exercise` phần giữ khối, `makingconnections`), `TOK` (nhóm XS, MC).
- Cấm: `PRI` (dùng `\calcetlayer` như hiện có), `FLT`.

**3. Đặc tả**
- **BUG-07:** số của `Figure Ex-n` = số bài hiện hành. Không còn bộ đếm tăng độc lập. `\label` sau `\exfigure` trả "Ex-n". Neo hyperref phân biệt theo khối, vì mỗi khối đánh lại từ 1. Gọi `\exfigure` khi chưa có bài nào là lỗi có thông báo rõ. Hình thứ hai của cùng một bài giữ cùng số, neo riêng (Spec không quy định hậu tố).
- **BUG-47** (theo D5, mặc định A): ngoài Quick Check, các dòng của một bài, gồm phần con, (i)(ii), hình của bài và công thức trong bài, không được tách cột hoặc trang. Cơ chế dùng penalty cục bộ; **không** đổi `\exercise` thành môi trường (API đóng băng). Phải thêm lối cho phép cắt từng bài (khóa mới, cộng thêm). Bài cao hơn một cột thì cho cắt và ghi cảnh báo, không được tràn.
- **BUG-10** (ADR-17): chiều cao dải = (đáy nội dung + 12,2) − 79,9. Dòng đầu = đỉnh dải + 15,0. Đáy nội dung đo sau khi khối hai cột đóng, từ vị trí thật. Xóa `MC/band-h` khỏi logic (giữ token, ghi `deprecated`) và bỏ cảnh báo so với 392,6. Khối nhiều trang (WL-49, chưa có mẫu): mọi trang của khối có dải; trang giữa kéo tới đáy khối chữ 694,0 + 12,2; trang cuối theo nội dung. Ghi ADR trạng thái `hypothesis`. Dải vẫn ở layer 1.

**4. Side-effect:** Giữ khối làm cột bị hụt (cần `\raggedcolumns` từ B1) và có thể tăng số trang. Tương tác giữa giữ khối và cân cột cần thử với 1, 2, 3 bài. Đo chiều cao dải có thể cần 2 lượt biên dịch; kiểm hội tụ.

**5. Kiểm thử:** p07 ("Ex-5" sau bài 5), `\ref` đúng; t7-hard và t7-exercises: không cột nào bắt đầu bằng dòng nối tiếp (assert: dòng đầu mỗi cột bắt đầu bằng số bài, nhãn dải hoặc khung Focus); bài cao hơn cột; p16 (11 bài dài) có dải đủ mọi trang; MC 1 bài ngắn có dải ngắn. Hồi quy G-11, G-12, G-13.

**6. Cổng ra:** 0 bài bị cắt ngoài Quick Check và ngoại lệ đã khai; không dòng MC nào nằm ngoài dải; log hội tụ sau ≤ 3 lượt.

**7. Lệnh kích hoạt**
```text
Thi công BATCH 4 theo docs/REMEDIATION-PLAN-2026-11-26.md. Chỉ xử lý BUG-07, BUG-47, BUG-10. Quyết định D5 = <A|B>.
Được sửa: calcet-exercises.sty (exfig, exfigure, exercise phần giữ khối, makingconnections), calcet-tokens.sty (nhóm XS, MC), docs/adr/ (ghi quy tắc dải nhiều trang là hypothesis). CẤM sửa primitives, floats. Không đổi \exercise thành môi trường.
Figure Ex-n lấy số bài; \ref trả Ex-n; neo duy nhất theo khối. Dải MC cao = đáy nội dung +12,2, mọi trang của khối có dải.
Cổng ra: p07, p16 PASS; không cột nào mở đầu bằng dòng nối tiếp; G-11..G-13 PASS; không tràn. Giữ bất biến II.3.
```

---

## BATCH 5 — Token nền, phông, màu, tùy chọn, parity

**1. Mục tiêu:** BUG-43, BUG-44, BUG-33, BUG-34, BUG-25, BUG-53. Đầu batch đóng U-08.

**2. Phạm vi**
- Được sửa: `TOK`, `FNT:15–40`, `ICO:31`, `CLS` (khối option), `HLP`, `PRI` (chỉ thêm dấu cắt), `LAY:13–17`, `BOX` và `FLT` (chỉ lời gọi vị trí tuyệt đối, và `FLT:66`).
- Cấm: `LAY:20–37`; giá trị CMYK; `PGS` (header tính parity lúc xuất trang đã đúng).
- Thực hiện thành 3 bước có cổng con: (a) 43+44, (b) 33+34+25, (c) 53. Không đạt bước nào thì dừng ở bước đó.

**3. Đặc tả**
- **BUG-43:** pitch phải bằng số **bp** của Spec: bài tập 11,45 (EXBODY, EXNUM, EXPART, ANS), tiểu sử 10,95. Cỡ chữ giữ theo pt. Vì `\calcettyp` hiểu lead là pt, token lưu giá trị đã đổi (≈11,49 pt và ≈10,99 pt) kèm chú thích bp gốc. Sau đó hiệu chỉnh lại `BIO/pad-*` để G-10 còn 188,4 và đáy 694,0.
- **BUG-44:** đưa `RM/gap` ra khỏi chú thích; chính thức hóa trạng thái `calibrated` trong lược đồ ở dòng 8; thêm token `GEO-05a`; `\marginfigure` tái dùng thanh ghi hộp thay vì cấp mới mỗi lần mà vẫn giữ nội dung tới lúc xuất trang. **Không** xóa `calcet-guidealt` (màu đã công bố).
- **BUG-33:** gán tường minh mặt đậm của sans là Fira Sans **Bold** qua token phông; chữ "C" của icon CAS dùng TeX Gyre Heros Bold (ADR-05). Sau sửa, `pdffonts` không còn ExtraBold và LMSans.
- **BUG-34:** ở `screen`, định nghĩa RGB tường minh từ HEX Spec cho COL-01 B1221F, 02 127BCA, 03 00ABBF, 04 231F20, 07 4DC3BB, 08 FFF8D7, 09 BDBCBC, 13 CFE8F2, 15 FFFCCC, 16 E6F6E5, 22 E08417. HEX của COL-14 trong Spec gắn với CMYK cũ nên không dùng. Màu không có HEX giữ chuyển đổi tự động, gắn `estimated`. `print` không đổi một giá trị nào.
- **BUG-25:** `trim=crop` theo ADR-10 và STR-04: khổ giấy 720×846, khổ cắt lệch vào 54 mỗi cạnh, dấu 0,398 bp dài 18 cách khổ cắt 17,3. Mọi tọa độ lớp tuyệt đối vẫn tính từ khổ cắt. `draft`: in bảng trạng thái token vào log và **không** làm tắt hyperref (truyền tùy chọn trước khi nạp). `trim=none` cho đầu ra như cũ.
- **BUG-53:** trước tiên viết test quét: `\marginbox`, `\marginfigure`, `\marginphoto`, hộp tiểu sử đặt lệch dần quanh điểm ngắt trang, cả chẵn→lẻ và lẻ→chẵn. Ghi kết quả U-08. Sau đó mọi vị trí tuyệt đối trong **thân** lấy parity và trang đích từ vị trí thật (cơ chế `\checkoddpage`/nhãn, theo M2 pitfall a), gồm cả việc hộp phải xuất cùng trang với điểm neo. Nếu D2 yêu cầu hoàn tác ADR-08 hoặc ADR-14 thì làm ở bước (a), kèm cập nhật G.

**4. Side-effect:** BUG-43 đổi chiều cao mọi cột bài tập và hộp tiểu sử. Đổi mặt đậm làm đổi bề rộng header; mép phải phải còn đúng 565,4. BUG-53 chạm hàng đợi lớp, phải giữ xếp chồng 12,0.

**5. Kiểm thử:** đo pitch bài tập và tiểu sử; `pdffonts`; đọc màu RGB ở `screen`, CMYK ở `print`; p15 mở rộng (crop, draft có link); test quét parity. Hồi quy: G-01, G-02, G-09, G-10, G-11; `t4-toc` (G-06) vì đổi phông đậm.

**6. Cổng ra:** pitch sai ≤ 0,03 bp; bản `print` không đổi trị màu nào; test quét 0 hộp sai trang hay sai lề; tất cả G PASS.

**7. Lệnh kích hoạt**
```text
Thi công BATCH 5 theo docs/REMEDIATION-PLAN-2026-11-26.md, theo 3 bước có cổng con: (a) BUG-43, BUG-44; (b) BUG-33, BUG-34, BUG-25; (c) BUG-53 (chạy test quét U-08 TRƯỚC khi sửa).
Được sửa: calcet-tokens.sty, calcet-fonts.sty (khối sans), calcet-icons.sty:31, calcet.cls (khối option), calcet-helpers.sty, calcet-primitives.sty (chỉ thêm dấu cắt), calcet-layout.sty:13-17, calcet-boxes.sty và calcet-floats.sty (chỉ lời gọi vị trí tuyệt đối và cấp phát hộp). CẤM sửa geometry (layout:20-37), pagestyles, mọi trị CMYK.
Pitch 11,45bp và 10,95bp; giữ hộp tiểu sử 188,4 đáy 694,0. Không xóa tên màu hay token công khai.
Cổng ra: pitch đúng, pdffonts không còn ExtraBold/LMSans, print không đổi màu, quét parity 0 lỗi, G-01..G-14 PASS. Giữ bất biến II.3.
```

---

## BATCH 6 — Phân cấp, header, mục lục, tiền phần

**1. Mục tiêu:** BUG-48, BUG-31, BUG-14, BUG-23, BUG-51, BUG-38, BUG-42. Đóng U-07, U-11.

**2. Phạm vi**
- Được sửa: `TOC:12–18` và các dòng `\l@*` liên quan link/khoảng; `TOK`; `EX` (chỉ đặt mark trong `chapterreview`, `makingconnections`); `PGS` (chỉ cụm mark); `OPN`; `HIE` (vị trí mục đầu và số trong ô); `FM`; `CLS`/`CMPT` (chỉ nạp `url`).
- Cấm: `ps@calcet-*`; công thức đặt kẻ và ô TOC; heading nhiều dòng của B3.

**3. Đặc tả**
- **BUG-48:** việc lấy nhãn (đo) vẫn không có link; việc **sắp chữ** giữ link của hyperref. Phép viết hoa chỉ áp cho chữ tiêu đề, không áp cho đích link. Mọi dòng sinh từ `\chapter`/`\section` có 1 link đúng đích. Dòng nhập tay bằng `\calcettocitem` không có đích thì không tạo link giả.
- **BUG-31:** đích đo từ PDF gốc: APPENDICES→mục A 17,0; Index→tiêu đề web 46,5; tiêu đề web→mô tả 14,9; dòng mô tả cuối→mục web đầu 16,3. Token riêng cho từng chuyển tiếp, chuyển `estimated`→`exact`. Dữ liệu test thêm lần ngắt thành 2 dòng như gốc. Giữ 5 trang.
- **BUG-14:** `chapterreview` đặt mark recto "Chapter n Review Exercises", `makingconnections` đặt "Chapter n Making Connections"; mark verso không đổi. Quy tắc "mark theo trang": trang mà Review bắt đầu giữa chừng được phép còn tên mục cũ; mọi trang tiếp nối mang tên khối. Sang section hoặc chương mới thì mark tự trở lại. Không nâng chuỗi "Quick Check" thành mark.
- **BUG-23:** tiêu đề mở mục tiền phần giới hạn rộng 358,7, pitch 32,4 (= 27×1,2, ADR-13), không gạch nối; thân bắt đầu = 179,0 + (số dòng − 1)×32,4. Ca 1 dòng trùng G-04.
- **BUG-51:** baseline mục đầu = max(436,5; đáy hộp tóm tắt + khoảng hở). Khoảng hở = 14 (đỉnh ô) + token `CH/summ-clear` gắn `hypothesis`, đủ để mẫu 7 dòng vẫn ra 436,5. Cũng xét đáy tên chương nhiều dòng. Nội dung quá cao để còn chỗ cho mục trên trang thì cảnh báo và chuyển mục sang trang sau.
- **BUG-38:** số chương và số mục co **chỉ khi** rộng hơn hộp trừ đệm 2 bp mỗi bên. 1–2 chữ số giữ nguyên cỡ.
- **BUG-42:** nạp `url` kèm cho ngắt sau "/" và khoảng nhỏ quanh "/" (§P1 Lớp 4 mục 6), trước `hyperref`. Thêm môi trường tiền phần Supplements: không thụt đầu dòng, `parskip` 6 bp (API cộng thêm), dòng thân đầu 185,0.

**4. Side-effect:** BUG-48 dễ làm vỡ `\MakeUppercase` và `.toc` cũ; xóa file phụ và chạy 3 lượt. Ở `screen` link có màu, `print` ẩn. Thêm `url` có thể gây option clash, kiểm log.

**5. Kiểm thử:** p22 (số link = số dòng tự sinh, đích đúng trang); tiêu đề TOC chứa math và dấu; đo 4 khoảng; p12, p23 PASS; chương 123; Review giữa trang kéo 2 trang kiểm header recto. Hồi quy G-01, G-03, G-04, G-06.

**6. Cổng ra:** link đủ và đúng; 4 khoảng TOC sai ≤ 0,3; không chồng lấn ở tóm tắt 1/7/13/22 dòng; U-07, U-11 có kết luận.

**7. Lệnh kích hoạt**
```text
Thi công BATCH 6 theo docs/REMEDIATION-PLAN-2026-11-26.md. Chỉ xử lý BUG-48, BUG-31, BUG-14, BUG-23, BUG-51, BUG-38, BUG-42; đóng U-07, U-11.
Được sửa: calcet-toc.sty (macro strip và dòng l@ liên quan), calcet-tokens.sty, calcet-exercises.sty (chỉ đặt mark), calcet-pagestyles.sty (chỉ cụm mark, CẤM ps@calcet-*), calcet-opener.sty, calcet-hierarchy.sty (vị trí mục đầu, số trong ô), calcet-frontmatter.sty, calcet.cls/calcet-compat.sty (chỉ nạp url trước hyperref).
Làm đúng mục 3. Ca 1 dòng và tóm tắt ngắn giữ nguyên tọa độ.
Cổng ra: p12, p22, p23 PASS; khoảng TOC 17,0/46,5/14,9/16,3 ±0,3; G-01, G-03, G-04, G-06 PASS; không option clash. Giữ bất biến II.3.
```

---

## BATCH 7 — Thành phần khối bài tập

**1. Mục tiêu:** BUG-11, BUG-13, BUG-15, BUG-16, BUG-24, BUG-30.

**2. Phạm vi**
- Được sửa: `EX`, `TOK`, `HLP` (alias màu), `FLT:18–20` (chỉ màu tam giác).
- Cấm: dòng chảy B1, thụt treo B2, giữ khối B4; `setlist` toàn cục ở `HIE`.

**3. Đặc tả**
- **BUG-11:** thêm alias "màu tam giác hình", **mặc định teal** để hình thân sách không đổi (accent mặc định ngoài khối là đỏ, không dùng trực tiếp). Quick Check = xanh dương; Exercise Set = teal; Review = đỏ; MC = cam. ■: Exercise Set COL-19, Review COL-23; MC không có mẫu nên dùng accent, ghi `hypothesis`. "Writing" lấy accent của khối chứa. Focus luôn teal. Khôi phục accent sau khối phải theo phạm vi nhóm.
- **BUG-13:** head Review có legend, cùng khoảng 20,3 / 3,9 / 14,4.
- **BUG-16:** thêm TYP ID `EXLEGEND`: sans Regular 8, màu accent. `FIGLBL` giữ nguyên cho nhãn hình.
- **BUG-15:** head thêm số mục hiện hành ("QUICK CHECK EXERCISES n.m", "QUICK CHECK ANSWERS n.m"). Chú dẫn "(See page N for answers.)": Formata Regular/Italic 8, cách tiêu đề 15,0, cùng baseline, accent. N lấy từ nhãn tự sinh ở trang Answers cùng mục. Không hiện khi `solutions=off` hoặc không có khối Answers; không được in "??" ở lượt cuối.
- **BUG-24:** cấu hình list **cục bộ** trong khối: bullet bắt đầu tại +16,7, `topsep`, `itemsep`, `parsep` 0 cộng nhịp EXBODY. Sau list, chữ của bài trở lại +16,7. List thân sách không đổi.
- **BUG-30:** tâm thanh = baseline head + 7,0 ở cả 4 loại head, **không phụ thuộc** chiều sâu nội dung head. Từ tâm thanh tới dòng đầu: Quick Check/Answers 19,0; Review 18,9; mô tả Exercise Set 18,2; MC dòng đầu = đỉnh dải + 15,0. Mô tả nhóm → bài đầu 15,0. Thay các hằng hiệu chỉnh tay (`XS/head-corr`, `MC/first`) bằng phép tính từ hộp đã khử chiều cao/sâu.

**4. Side-effect:** Đổi alias màu có thể lan sang hình thân sách; có assert tam giác teal ngoài khối. BUG-30 làm xê dịch toàn cột; G-12 phải giữ.

**5. Kiểm thử:** p14, p20; đọc màu từng thành phần ở 4 khối; đo thanh và dòng đầu ở đầu trang và giữa trang; `solutions=on/off`. Hồi quy G-11, G-12, G-13, `t6-floats`.

**6. Cổng ra:** bảng màu khớp §P7; mọi khoảng sai ≤ 0,3; chú dẫn đúng số trang.

**7. Lệnh kích hoạt**
```text
Thi công BATCH 7 theo docs/REMEDIATION-PLAN-2026-11-26.md. Chỉ xử lý BUG-11, BUG-13, BUG-15, BUG-16, BUG-24, BUG-30.
Được sửa: calcet-exercises.sty, calcet-tokens.sty, calcet-helpers.sty (alias màu), calcet-floats.sty:18-20 (chỉ màu). CẤM sửa hierarchy (setlist toàn cục), logic dòng chảy/thụt treo/giữ khối đã xong.
Alias màu tam giác mặc định teal. Thanh = baseline +7,0; dòng đầu theo mục 3; bỏ hằng hiệu chỉnh tay.
Cổng ra: p14, p20 PASS; màu đúng bảng ở 4 khối; hình thân vẫn teal; khoảng cách ±0,3; G-11..G-13 PASS. Giữ bất biến II.3.
```

---

## BATCH 8 — Bảng, hình, đồ họa

**1. Mục tiêu:** BUG-19, BUG-18, BUG-20, BUG-21, BUG-46. Đóng U-12.

**2. Phạm vi**
- Được sửa: `FLT`, `GFX`, `TOK`, `EX` (chỉ `\exfigure` và ngữ cảnh khối cho bảng).
- Cấm: logic số Ex-n của B4; hàng đợi `\calcetlayer`.
- Thứ tự bắt buộc: 19 → 18 → 20 → 21, 46.

**3. Đặc tả**
- **BUG-19:** mỗi lần gọi đặt lại mặc định (`align=right`, `dir=u`, `size=9`, `width` rỗng) trong nhóm cục bộ, rồi mới áp key. `\calcetfigure` đặt hình và caption trong khối rộng bằng nội dung thật để `align` có tác dụng. Mặc định `align` của `\calcetfigure` giữ kết quả nhìn thấy hiện tại là sát trái, và ghi rõ trong tài liệu.
- **BUG-18:** khi có `width`, bề rộng được phân vào **trong** cột: nội dung giữa ô, nền ô phủ trọn ô, tổng rộng đúng `width`. Không dùng khoảng giãn giữa cột.
- **BUG-20** (ADR-16): trong khối bài tập, bảng mang nhãn "Table Ex-k" với k là số bài, **không** tăng counter `table`. Exercise Set: canh giữa cột, caption ▲ dưới-trái, hàng 18,25, cột đầu 26,8. Review: sát phải, không caption, cột đầu 26,8 tô COL-14. `align=` tường minh thắng mặc định. Panel hình bài tập đặt lệch trái 19,4 so lề cột (dải Spec 19,4–25,7, cho đổi bằng khóa), caption ◀ bên phải đáy cách mép panel 14. Thân sách: `\calcetfigure` hỗ trợ caption bên trái (▶) hoặc bên phải (◀); mũi luôn chỉ vào hình (GR-21).
- **BUG-21:** thêm lệnh đặt file ảnh cho `\marginphoto`, cùng kiểu `\biographyimage`; chữ ký cũ giữ nguyên; thiếu file thì giữ khung 131,9×109,8.
- **BUG-46:** style tô vùng COL-13; style mũi tên gióng COL-12 0,6 bp đầu đặc; style nhãn hình sans Medium 7,5 (thay TradeGothic) kèm biến thể xoay; nhãn trục "v" dùng TeX Gyre Schola Italic (ADR-05).

**4. Side-effect:** Mặc định theo khối đổi vị trí bảng trong test M7. Bảng thân sách và G-07 không được đổi. Counter `table` thân sách sẽ không còn bị khối bài tập tiêu số.

**5. Kiểm thử:** p06 (không rò), Table Ex-11/12, bảng Review, bảng toàn khối trang chẵn x 48,7→548,9 (nền trọn ô), ảnh thật và ảnh thiếu, 3 `graphpanel`. U-12: render 600 dpi.

**6. Cổng ra:** p06 PASS; bảng 1.1.x giữ vị trí và số; không `Overfull` mới.

**7. Lệnh kích hoạt**
```text
Thi công BATCH 8 theo docs/REMEDIATION-PLAN-2026-11-26.md, đúng thứ tự BUG-19, BUG-18, BUG-20, BUG-21, BUG-46; đóng U-12.
Được sửa: calcet-floats.sty, calcet-graphics.sty, calcet-tokens.sty, calcet-exercises.sty (chỉ exfigure và ngữ cảnh khối cho bảng). CẤM sửa logic số Ex-n, hàng đợi calcetlayer. API chỉ được cộng thêm.
Làm đúng mục 3 (ADR-16: giữa trong Exercise Set, phải trong Review).
Cổng ra: p06 PASS; nền bảng toàn khối phủ trọn ô; bảng bài tập không tăng counter table; bảng thân không đổi; G-07 PASS. Giữ bất biến II.3.
```

---

## BATCH 9 — Hộp, ví dụ, tham chiếu

**1. Mục tiêu:** BUG-22, BUG-26, BUG-45, BUG-35, BUG-36, BUG-50. Đóng U-10.

**2. Phạm vi**
- Được sửa: `BOX`, `CNT`, `CMPT` (chỉ tên tham chiếu), `TOK` (nhóm EX, DEF).
- Cấm: `\calcet@mbplace` (đã khóa sau B5), hình học tiểu sử, small caps của B3.

**3. Đặc tả**
- **BUG-22:** `\cref`/`\Cref` in đúng Definition, Theorem, Warning, Note, Example (và Proof nếu có), dù dùng chung counter `defn`: mỗi môi trường khai loại tham chiếu riêng. Số không đổi.
- **BUG-26:** sau `\exampledisplayend`, ◀ gắn vào **cuối đoạn văn kế tiếp**, cách chữ cuối 6,0. Đoạn kế nằm trong môi trường thì ◀ ở cuối đoạn đó. Môi trường đóng ngay sau display thì ◀ gắn vào cuối đoạn đầu tiên sau môi trường, đúng một lần. Nếu sau đó là heading hoặc hết tài liệu thì ◀ đứng riêng và ghi cảnh báo.
- **BUG-45:** hộp kết bằng display: khoảng từ baseline cuối của công thức tới đáy khung = 8,4 (±1,0 do chiều sâu công thức), đáy không cộng `belowdisplayskip`. Ca kết bằng chữ giữ nguyên.
- **BUG-35:** baseline văn bản → baseline nhãn Example = 34,2, token chuyển `exact`. Kiểm công thức trừ sau hộp (`EX/before − DEF/after`) không tạo khoảng chồng; khoảng hộp→ví dụ giữ giá trị hiện tại bằng token riêng, `estimated`.
- **BUG-36:** "Solution" BoldItalic; ngoặc đơn Bold **thẳng**; chữ cái phần BoldItalic; `\solution[(a) and (b)]` giữ cú pháp.
- **BUG-50** (chỉ khi D1 duyệt ADR-12 mặc định A): `proof` suy ra từ họ Definition, breakable. Dấu kết chứng minh chưa có mẫu (WL-12): không tự chế dấu, để móc tùy chỉnh. Nếu D1 chọn B thì `proof` phải báo lỗi rõ và đóng BUG bằng ADR.

**4. Side-effect:** Móc một-lần cho ◀ có thể dính vào đoạn trong list, caption hoặc footnote; phải thử. Đổi 36→34,2 làm đổi phân trang `t5-*`.

**5. Kiểm thử:** p02, p17, p18, p21; đo ba khoảng; ví dụ ngay sau hộp; hộp ngắt trang kết bằng display. U-10: tiểu sử recto và tràn trang.

**6. Cổng ra:** 0 "??"; ◀ đúng 1 lần mỗi ví dụ; G-08, G-09, G-10 PASS.

**7. Lệnh kích hoạt**
```text
Thi công BATCH 9 theo docs/REMEDIATION-PLAN-2026-11-26.md. Chỉ xử lý BUG-22, BUG-26, BUG-45, BUG-35, BUG-36, BUG-50 (theo D1 cho ADR-12: <A|B>); đóng U-10.
Được sửa: calcet-boxes.sty, calcet-counters.sty, calcet-compat.sty (chỉ tên cref), calcet-tokens.sty (nhóm EX, DEF). CẤM sửa calcet@mbplace, hình học tiểu sử, small caps.
Làm đúng mục 3.
Cổng ra: p02, p17, p21 PASS; không còn ??; mỗi ví dụ đúng một dấu kết; G-08..G-10 PASS. Giữ bất biến II.3.
```

---

## BATCH 10 — Toán, danh sách, tiền phần

**1. Mục tiêu:** BUG-32, BUG-41, BUG-37, BUG-17. Đóng U-06, U-09.

**2. Phạm vi**
- Được sửa: `MATH` (`\calcetann`, khai cỡ toán), `BOX` (chỉ thiết lập toán trong `remark`), `HIE:75–78`, `FM:15–18`, `TOK`.
- Cấm: `\calcet@dispskips`, token `DISP/*`.

**3. Đặc tả**
- **BUG-32:** baseline nhãn = baseline công thức + 15,2; dòng kế = baseline nhãn + 17,9. Dùng `ANN/dy1`, `ANN/dy2`, bỏ hằng `-4.5bp`; nhãn phải chiếm chỗ thật để dòng sau được đẩy đúng.
- **BUG-41:** trong `remark`: toán 8,5, số công thức 8, khoảng quanh công thức 15,6/15,7; chỉ cục bộ.
- **BUG-37:** thêm điểm kết cho chuỗi `\calcetbulletrow`: hàng cuối cách đoạn sau như list 1 cột (23,9) và đoạn sau theo quy tắc không thụt (§P4 B.3 mục 7). Ưu tiên tự nhận biết; nếu cần môi trường bao thì thêm mới, cách gọi cũ vẫn chạy.
- **BUG-17:** `reviewers` dùng TYP-LIST 8,5/11 **bp**; ragged, không gạch nối, hanging 11,9. `\reviewer` nhận tên và đơn vị (đơn vị là tham số tùy chọn, in nghiêng) để cách gọi một tham số vẫn chạy.
- **U-06:** test công thức phân số cao (8,0 / 26,0 / 21–24) trên `math=termes` và `math=stix`. Chỉ **ghi** kết quả; lệch thì mở BUG mới, không chỉnh `DISP/*` trong batch này.

**4. Side-effect:** Khai cỡ toán mới có thể đổi chỉ số 9 pt. **5. Kiểm thử:** đo hai khoảng annotation; remark có công thức đánh số; bullet 2 cột; 3 cột reviewer x 63,3/234,4/406,0. Hồi quy G-07.

**6. Cổng ra:** số đo sai ≤ 0,3; G-07 PASS; U-06, U-09 có kết luận.

**7. Lệnh kích hoạt**
```text
Thi công BATCH 10 theo docs/REMEDIATION-PLAN-2026-11-26.md. Chỉ xử lý BUG-32, BUG-41, BUG-37, BUG-17; đóng U-06, U-09.
Được sửa: calcet-math.sty (calcetann, cỡ toán), calcet-boxes.sty (chỉ toán trong remark), calcet-hierarchy.sty:75-78, calcet-frontmatter.sty:15-18, calcet-tokens.sty. CẤM sửa calcet@dispskips và DISP/*.
Cổng ra: annotation 15,2/17,9; remark 8,5/8; bullet và reviewer đúng mục 3 ±0,3; G-07 PASS; công thức cao chỉ ghi số đo. Giữ bất biến II.3.
```

---

## BATCH 11 — Hợp đồng API và bản địa hóa

**1. Mục tiêu:** BUG-49, BUG-39.

**2. Phạm vi**
- Được sửa: `HIE`, `OPN`, `BOX`, `FLT`, `PRI`, `LAY` (chỉ thêm `\calcetcol`), `EX`, `TOC`, `HLP`, `TOK`; phụ lục ở cuối `frozen-api`.
- Cấm: đổi hành vi hay đầu ra của lệnh sẵn có.

**3. Đặc tả**
- **BUG-49** (theo D7, mặc định A, chỉ cộng thêm): bổ sung `\calcetcol`, `\calcetoverlay`, `\calcetrule`, `\frontmattertitle`, môi trường `chaptersummary`, anchor `calcet.chapter.<n>`, style TOC `calcet-toc`, `\widefigure`, `\calcetfig`, khóa `accent=`/`title=`, dạng môi trường cho `marginbox`/`techmastery`. Chỗ trùng tên khác chữ ký (`\chaptersummary` lệnh và môi trường cùng tên; `\calcetfigcap`; `\exparts` và môi trường `exparts`; `marginbox` lệnh và môi trường) **không thể có cả hai mà không đổi nghĩa**: phải ghi ADR giữ chữ ký đã đóng băng, không tự đè. Mỗi mục có test gọi.
- **BUG-39** (theo D8, mặc định A): một bảng chuỗi nhãn theo ngôn ngữ trong `HLP`, ghi đè được: Example, Solution, Definition, Theorem, Warning, Note, Proof, Figure, Table, Chapter (header), Exercise Set, Quick Check Exercises/Answers, chú dẫn trang, Focus on Concepts, Chapter Review Exercises, Making Connections, Writing, Technology Mastery, Graphing Utility. Bản tiếng Anh cho ra chuỗi y hệt hiện tại. Dấu tiếng Việt trong small caps và chữ hoa phải đúng; bề rộng thanh Focus phải co theo nhãn dài.

**4. Side-effect:** `\newcommand` trùng tên gói khác; dùng kiểm tra tồn tại. **5. Kiểm thử:** một file gọi mọi API mới và cũ; build `lang=vietnamese` đầy đủ; build `english` so chữ trích xuất không đổi.

**6. Cổng ra:** so ảnh bản tiếng Anh 0 khác biệt; mọi API trong BP II.3 hoặc tồn tại, hoặc có ADR.

**7. Lệnh kích hoạt**
```text
Thi công BATCH 11 theo docs/REMEDIATION-PLAN-2026-11-26.md. Chỉ xử lý BUG-49, BUG-39. Quyết định D7 = <A|B>, D8 = <A|B>.
Được sửa: hierarchy, opener, boxes, floats, primitives, layout (chỉ thêm calcetcol), exercises, toc, helpers, tokens (đều là calcet-*.sty), thêm phụ lục cuối docs/frozen-api-*, docs/adr/. CẤM đổi chữ ký hay đầu ra của lệnh đã đóng băng; xung đột chữ ký thì ghi ADR.
Cổng ra: build tiếng Anh giống hệt ảnh trước batch; build tiếng Việt không còn nhãn tiếng Anh; mỗi API BP II.3 tồn tại hoặc có ADR. Giữ bất biến II.3.
```

---

## BATCH 12 — Dọn SSOT

**1. Mục tiêu:** BUG-27.

**2. Phạm vi:** mọi `calcet*`, `tests/check-hardcode.sh`. Cấm mọi thay đổi hành vi.

**3. Đặc tả**
- Chuyển giá trị thiết kế còn nằm ngoài `TOK` thành token có ID và trạng thái. Đếm lại đầu batch, vì số 68 sẽ đã đổi.
- Theo D6 (mặc định B): tọa độ nội bộ của hình vẽ vector (icon, tam giác, dấu ✔) được phép nằm trong module, với danh sách cho phép liệt kê theo file và tên macro.
- Token công bố mà không dùng: hoặc nối vào code (nhóm `GR-22/*`, `GEO-06/*`, `GEO-07/*`, `EX/tri`, `FIG/tri`, `STR-23/step-*`), hoặc ghi `deprecated`/`reference-only`. Không xóa.
- TYP ID không được gọi: nối hoặc ghi lý do.
- `check-hardcode.sh`: thành cổng chặn (mã thoát ≠ 0), ghi kết quả vào thư mục build thay vì `/tmp`, nhận cả đơn vị `em`.
- Chia theo module, **mỗi module một lần so ảnh**.

**4. Side-effect:** Sai đơn vị pt/bp khi chuyển và lỗi khai triển token trong ngữ cảnh TikZ. **5. Kiểm thử:** so ảnh 150 dpi toàn bộ test = **0 khác biệt**; đổi thử 5 token bằng `\calcetsetup` và xác nhận đầu ra đổi theo.

**6. Cổng ra:** 0 dòng ngoài danh sách cho phép; 0 pixel khác; toàn bộ hồi quy PASS.

**7. Lệnh kích hoạt**
```text
Thi công BATCH 12 theo docs/REMEDIATION-PLAN-2026-11-26.md. Chỉ xử lý BUG-27, refactor thuần. Quyết định D6 = <A|B>.
Được sửa: calcet*.sty, calcet.cls, tests/check-hardcode.sh. Làm từng module, sau mỗi module so ảnh 150 dpi toàn bộ test trên 2 engine: phải 0 khác biệt. Không đổi tên, không xóa token, không sửa lỗi khác (phát hiện thì ghi lại).
Cổng ra: check-hardcode 0 ngoài allowlist; calcetsetup đổi 5 token thấy tác dụng; toàn bộ hồi quy PASS.
```

---

# PHẦN IV — TÁI KIỂM TOÁN CUỐI

## IV.1 Điều kiện trước khi chạy lại Prompt 1

1. 54 lỗi và ADD-01 ở trạng thái đóng, mỗi mã trỏ tới assert hoặc ADR.
2. Không còn XFAIL, trừ giới hạn đã có ADR được duyệt.
3. Đã dựng 4 trang tái dựng cho U-04.
4. Chỉ cập nhật baseline sau khi người dùng đã xem từng trang đổi.

## IV.2 Gói artifact phải nộp

| STT | Artifact | Nội dung |
|---|---|---|
| 1 | Mã nguồn | `calcet*`, `tests/`, bản chụp B0 để so khác biệt |
| 2 | Chuẩn | `design/`, `plans/blueprint_*.md`, `docs/adr/`, `docs/frozen-api-*` |
| 3 | PDF | Toàn bộ test, **LuaLaTeX và XeLaTeX**; thêm `print`, `screen`, `oneside`, `trim=crop`, `solutions=off`, `lang=vietnamese`, `math=stix` |
| 4 | Log | `.log` đầy đủ của mọi lượt cuối, không lọc; danh sách cảnh báo kỳ vọng kèm lý do |
| 5 | Hồi quy | Báo cáo của lệnh hồi quy, dấu môi trường, kết quả `check-hardcode.sh`, `pdffonts` |
| 6 | Thị giác | PDF gốc trong `Raw/…`; ảnh chồng 600 dpi của 4 trang; bảng so CMYK (U-03) |
| 7 | Truy vết | Bảng mã lỗi → batch → file đổi → test → ADR; hồ sơ kiểm toán cũ và kế hoạch này |

## IV.3 Cách chạy

- Chạy Prompt 1 trong **phiên mới**, để kiểm toán viên không mang giả định của người thi công. Đính kèm gói trên.
- Yêu cầu kiểm lại **cả vùng từng PASS**, gồm toàn bộ G, và tự viết ca biên mới ngoài bộ probe.
- Cổng `SHIP-READY`: 0 P0, 0 P1, điểm ≥ 95. DoD của BP còn yêu cầu ≥ 95% checklist IV.1, lưới lệch ≤ 1 bp, màu lệch ≤ 3%.
- **Kế hoạch này không bảo đảm đạt 95 điểm.** Lớp 3 phụ thuộc U-03, U-04, và Watchlist chưa có trang mẫu (U-13) vẫn là giả thuyết. Thiếu tư liệu thì kiểm toán phải giữ nhãn `UNVERIFIABLE`.

---

# PHẦN V — QUYẾT ĐỊNH CẦN NGƯỜI DÙNG

Trả lời dạng `1A 2A 3A 4B 5A 6B 7A 8A 9A`. **A/B in đậm là khuyến nghị.** "OK" = chọn toàn bộ khuyến nghị, **kể cả duyệt 5 ADR ở D1 theo mặc định của BP**.

| # | Cần trước | Câu hỏi | Lựa chọn và đánh đổi |
|---|---|---|---|
| D1 | B0 | Duyệt ADR-03 (Fira Sans), 04 (Termes Math), 12 (hộp suy từ Definition, gồm `proof`), 18 (icon TikZ), 23 (neo hộp lề thủ công)? | **A.** Duyệt cả 5 theo mặc định BP. B. Duyệt từng cái, ghi rõ ngoại lệ. Với ADR-04, code đang dùng `\varepsilon` thay cho `\epsilon` ghi trong ADR; chọn A kèm chấp nhận sai khác này (glyph ε U+03B5) |
| D2 | B0 | Hợp thức các sai khác đã thi công (tự viết heading/header/TOC; textheight 637; `needspace` 150 bp; `protrusion=false`; thứ tự nạp; namespace), và bác ADR-28? | **A.** Hợp thức bằng ADR mới: không đụng nền đang PASS. B. Quay về đúng BP (`fancyhdr`, `titlesec`, `titletoc`): sát Plan nhưng phải làm lại M2–M4 và mất các G đang đạt |
| D3 | B1 | Cân cột ở trang cuối của khối | **A.** `multicols` cân cột trang cuối: nội dung sau chảy tiếp, khớp Quick Check trang 76 và lời văn M7. Đổi lại, trang cuối Review không còn lệch cột như trang 129. B. Cơ chế đổ tuần tự tự viết, chọn cân hay lệch theo khối: sát gốc hơn, phức tạp và rủi ro cao hơn |
| D4 | B2 | Khung Focus khi cột được cân (E-5) | A. Giữ `tcolorbox`, chấp nhận khung không chia ở trang cân cột (có thể trống cột 2): rẻ, ổn định. **B.** Viết khung hở an toàn với `multicols`: tái hiện được trang 79. **Khả thi chưa được kiểm chứng**; có thử nghiệm trước, thất bại thì quay về A |
| D5 | B4 | ADR-15 "không cắt bài" so với PDF gốc có cắt (E-3) | **A.** Giữ ADR-15 làm mặc định, thêm khóa cho phép cắt từng bài: tuân Plan, vẫn tái hiện được trang 79 bằng tay. B. Sửa ADR-15, cho cắt tự do như gốc: sát gốc, dễ sinh dòng mồ côi |
| D6 | B12 | DoD #5 "0 số cứng" | A. Tuyệt đối, kể cả tọa độ đường vẽ icon: đúng chữ DoD, token phình, khó đọc. **B.** Cho phép tọa độ hình vector trong danh sách khai báo (cần ADR sửa DoD) |
| D7 | B11 | API lệch BP | **A.** Chỉ cộng thêm, giữ chữ ký đã đóng băng; chỗ xung đột ghi ADR: không vỡ tài liệu cũ. B. Đổi theo đúng BP: sạch hơn, phá `frozen-api` |
| D8 | B11 | `lang=vietnamese` | **A.** Bản địa hóa mọi nhãn. B. Chỉ hỗ trợ dấu, ghi rõ nhãn tiếng Anh |
| D9 | **B0** | Quản lý phiên bản (dự án chưa có Git) | **A.** `git init` cục bộ, một commit mỗi batch, không có remote, không push. B. Chụp thư mục `.snapshots/B<k>/`: không cần Git, so khác biệt và hoàn tác kém hơn |

**Thứ cần trả lời ngay:** D1, D2, D9 để chạy Batch 0. D3 trước Batch 1. Các mục còn lại trả lời trước batch tương ứng.

---

# SELF-AUDIT CỦA KIẾN TRÚC SƯ

- [x] 54/54 mã `BUG-XX` có trong ma trận I.3, mỗi mã đúng một batch. ADD-01 được khai riêng là bổ sung. 13/13 mục `U` có thời điểm đóng hoặc lý do giữ mở.
- [x] Thứ tự đi từ lưới an toàn, P0, token và tùy chọn nền, phân cấp, thành phần, tới dọn nợ. Hai ngoại lệ được giải thích ở I.2.
- [x] Mỗi batch B0–B12 có đủ 7 tiểu mục. Vùng khóa chung ở II, vùng khóa riêng ở mục 2 của từng batch.
- [x] Không có code vá. Mã nguồn dự án không bị sửa ở lượt này.
- **Giới hạn:** đã thử nghiệm xác nhận nguyên nhân của BUG-01, BUG-05/ADD-01, giới hạn E-5 và sự tồn tại của `smcp`. Đặc tả các lỗi còn lại dựa trên bằng chứng của hồ sơ kiểm toán; cách vá của chúng **chưa được chạy thử**. Rủi ro lớn nhất chưa kiểm chứng là D4-B, BUG-47 khi kết hợp cân cột, BUG-10 nhiều trang, BUG-48 và BUG-53.

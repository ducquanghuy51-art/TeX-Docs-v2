# DELTA AUDIT + SCL v7 — PHẦN 7/N
**Nguồn:** Calculus Early Transcendentals 10e — Chapter Review Exercises, Chapter Making Connections. 3 trang liên tiếp cuối chương 1 (trang sách **128** verso, **129** recto, **130** verso; sheet 62–64 = trang − 66, khớp Phần 4–6).
**Chế độ:** Incremental Delta Auditor (chỉ delta so với Phần 1–6; xem `master_spec_scl_phan1..6.md`).
**Quy ước:** `[EXACT]` · `[ESTIMATED]` · `[HYPOTHESIS]`; thẻ `[NEW]` `[REFINED]` `[PROMOTED]` `[CONFLICT]`. Đơn vị bp; tọa độ từ góc trên-trái khổ cắt (612×738 bp); baseline = 846 − matrix_f − 54. "STT" = số thứ tự dòng trong mỗi bảng.
**Phương pháp:** pdfplumber (chars, lines, rects, curves), pdftoppm 110 dpi, đọc CMYK từ nội dung PDF. Không có ảnh raster; hình là vector.
**Đính chính Phần 5 (phát hiện ở Phần 7):** bản Phần 5 ghi sai hai điểm về khối Quick Check Answers: (1) "một dòng canh đều trọn khối" → thực tế **canh trái, các mục cách nhau 11,8–12,0 bp**; (2) "neo đáy trang cuối" → thực tế **đặt theo dòng chảy, sau nội dung Exercise Set** (xem B.3). File `master_spec_scl_phan5.md` đã được sửa và gửi lại.

---

## A. Giải mã Watchlist từ lượt trước (SCL v6, 34 mục)

| STT | ID | Kết quả | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Không gặp tiêu đề 2 dòng | `[OPEN]` |
| 2 | WL-06 | Không gặp heading cấp dưới tiểu mục | `[OPEN]` |
| 3 | WL-08 | Thêm mẫu: "CHAPTER 1 REVIEW EXERCISES" Formata-Medium 10 = 142,8 bp (47,1→189,9); "CHAPTER 1 MAKING CONNECTIONS" Formata-Medium 10 = 165,7 bp (47,1→212,8). Phông thay thế chưa chốt | `[OPEN]` |
| 4 | WL-10b | **Bộ đếm bài tập và hình/bảng bài tập reset theo khối:** Chapter Review đánh số 1–37, Making Connections đánh số lại 1–4; "Figure Ex-1" xuất hiện ở cả hai khối (Review và Making Connections). Hình `1.x.y`, bảng và định nghĩa: chưa quan sát ranh giới | `[RESOLVED]` (bài tập + Figure Ex-n); phần còn lại → WL-10c |
| 5 | WL-11 | Không gặp định lý, cảnh báo | `[OPEN]` |
| 6 | WL-12 | Không gặp dấu kết chứng minh riêng | `[OPEN]` |
| 7 | WL-14 | Không gặp | `[OPEN]` |
| 8 | WL-15 | Không gặp | `[OPEN]` |
| 9 | WL-16 | Không gặp | `[OPEN]` |
| 10 | WL-17 | Không gặp | `[OPEN]` |
| 11 | WL-18 | Không gặp | `[OPEN]` |
| 12 | WL-19b | Không gặp icon `STR-06` | `[OPEN]` |
| 13 | WL-22 | Không gặp mở chương trên trang chẵn | `[OPEN]` |
| 14 | WL-23 | Không gặp | `[OPEN]` |
| 15 | WL-24 | Thêm hai nhãn khối chương: "CHAPTER 1 REVIEW EXERCISES", "CHAPTER 1 MAKING CONNECTIONS" (`CMP-44`, `CMP-45`). THEOREM/WARNING/NOTE: chưa | `[OPEN]` (thu hẹp) |
| 16 | WL-25 | Không gặp | `[OPEN]` |
| 17 | WL-26 | Không gặp | `[OPEN]` |
| 18 | WL-27b | Không gặp hộp bên lề | `[OPEN]` |
| 19 | WL-28 | Không gặp | `[OPEN]` |
| 20 | WL-29 | Không gặp | `[OPEN]` |
| 21 | WL-30 | Dải nền `COL-08` của Making Connections bleed **−16,6 (trái) và +19,4 (phải)** quanh khổ cắt (x −16,6→631,4); không phải kẻ STR-01, giữ WL-30 mở cho STR-01 | `[OPEN]` (thu hẹp) |
| 22 | WL-32 | Hình vector: không đo chi tiết | `[OPEN]` |
| 23 | WL-34 | Không gặp ví dụ kết thúc bằng công thức | `[OPEN]` |
| 24 | WL-35 | Glyph ε của MTMI vẫn là `(cid:4)`; glyph "≠" là `(cid:2)=` (MTSYN) | `[OPEN]` |
| 25 | WL-36 | Không gặp | `[OPEN]` |
| 26 | WL-37 | **Chapter Review Exercises không bắt buộc sang trang mới:** bắt đầu giữa trang 128, sau Quick Check Answers 1.6. Câu hỏi còn lại: Exercise Set (Phần 5) có bắt buộc sang trang mới không (trang 76 đã đầy nên không phân biệt được) | `[OPEN]` (thu hẹp) |
| 27 | WL-38 | **Vị trí Quick Check Answers:** đặt theo dòng chảy, sau nội dung Exercise Set, cách dòng cuối cột **36,2 bp** (baseline→baseline); không neo đáy trang (đính chính Phần 5). Còn lại: bài bị cắt giữa hai cột — không gặp trong Phần 7 → WL-46 | `[RESOLVED]` (vị trí Answers) |
| 28 | WL-39 | Icon công nghệ lại xuất hiện ở bài 3, 4, 23, 30 (Review) dưới dạng marker treo; nhóm Technology Exercises/Discussion riêng vẫn chưa gặp | `[OPEN]` (thu hẹp) |
| 29 | WL-40 | Không đo chi tiết hình | `[OPEN]` |
| 30 | WL-41 | Không gặp | `[OPEN]` |
| 31 | WL-42 | Không gặp hộp tiểu sử | `[OPEN]` |
| 32 | WL-43 | Không gặp | `[OPEN]` |
| 33 | WL-44 | Không gặp hộp nhận xét thanh dọc | `[OPEN]` |
| 34 | WL-45 | Không gặp | `[OPEN]` |

---

## B. Nhật ký Delta

### B.1 — M2 Màu & M4 Nét

| STT | Thẻ | ID | Phát hiện |
|---|---|---|---|
| 1 | `[NEW]` | `COL-23` | Đỏ nhạt CMYK 0/.45/.45/.15: dấu kết nhóm bài ■ (ZapfDingbats 8) của Chapter Review. Cùng vai trò `COL-19` (xanh ngọc nhạt) ở Exercise Set |
| 2 | `[PROMOTED]` | `COL-22` | Cam .1/.5/1/0 (Phần 6: khung ảnh) nay còn là **màu nhấn của khối Making Connections**: chữ tiêu đề Formata-Medium 10, thanh 1,99 bp, tam giác ◀ trước "Figure Ex-n" |
| 3 | `[REFINED]` | `COL-01` | Nhấn của **Chapter Review Exercises**: tiêu đề, thanh 1,99 bp, nhãn dải bài ("5–10", "13–20"), chữ legend icon, ◀ "Figure Ex-1" |
| 4 | `[REFINED]` | `COL-08` | Dải nền trải ngang trang của Making Connections (nền 392,6 bp cao) — cùng token với hộp tiểu sử và hộp tóm tắt chương |
| 5 | `[REFINED]` | `COL-14` / `COL-02` | Bảng trong bài 2 (Review): ô tiêu đề (cột đầu) tô `COL-14`, lưới 0,5 bp `COL-02` |

| STT | Thẻ | ID | Thông số nét/hình |
|---|---|---|---|
| 1 | `[REFINED]` | `STR-20` | Thanh tiêu đề khối: **bốn màu theo khối**: `COL-02` (Quick Check, Answers), `COL-03` (Exercise Set), `COL-01` (Chapter Review), `COL-22` (Making Connections); luôn 1,99 bp, trọn khối chữ (47,1→549,3 verso), tại baseline tiêu đề + **7,0** (247,6 → 254,6; 69,0 → 76,0) |
| 2 | `[NEW]` | `STR-29` | **Dải nền trải ngang trang:** `COL-08`, x −16,6→631,4 (rộng 648,0; bleed 16,6 trái, 19,4 phải), y 79,9→472,5 (cao 392,6); đỉnh = tâm thanh tiêu đề (76,0) + 3,9; là một nét lw=392,53 trong PDF |
| 3 | `[REFINED]` | `STR-23` | Hình trong Making Connections vẽ **không có panel `COL-16`/lưới**, trực tiếp lên nền `COL-08`; Review ex.1 cũng không có panel (khác hình bài tập Phần 5) |
| 4 | `[REFINED]` | `STR-17` | Tam giác ◀ trước "Figure Ex-n": đáy = baseline chữ caption (357,3: tam giác y 351,5→357,3); chữ caption cách tam giác **2,0** (192,6 → 194,6); màu theo khối: `COL-01` (Review), `COL-22` (Making Connections) |
| 5 | `[REFINED]` | `STR-14` | Bảng bài tập Review: hàng 2 × 18,25 (cao 36,5), cột đầu **26,8 bp** (79,7→106,5; 57,1→83,9), các cột sau **rộng theo nội dung** (bảng 1: 40,6/36,0/31,5/27,1/22,5/22,9; bảng 2: 31,9/36,4/40,8/36,1/31,6/27,1) |
| 6 | `[NEW]` | `STR-30` | Thanh phân số 0,43 bp gray 0 (đường kẻ phân số trong công thức nội dòng); dài theo nội dung |

### B.2 — M3 Typography

| STT | Thẻ | ID | Thông số |
|---|---|---|---|
| 1 | `[REFINED]` | `TYP-EXSETHEAD` | Tiêu đề khối bài tập kiểu **"CHAPTER n …"** (HOA, Formata-Medium 10): "CHAPTER 1 REVIEW EXERCISES" b=247,6 (giữa trang) và "CHAPTER 1 MAKING CONNECTIONS" b=69,0 (đầu trang). Chú giải icon cho Review: chữ "Graphing Utility"/"CAS" Formata-Regular 8 cùng màu tiêu đề (`COL-01`); khoảng cách và vị trí giống Phần 5 (tiêu đề → icon 20,3–20,6; icon → nhãn 3,9) |
| 2 | `[REFINED]` | `TYP-EXRANGE` | Màu nhãn dải **theo màu nhấn của khối**: "5–10", "13–20" Formata-Medium 9 `COL-01` trong Review (Phần 5: `COL-03`); ■ `COL-23` |
| 3 | `[REFINED]` | `TYP-WRITING` | "Writing" (bài 70, 71) trang 128 vẫn `COL-03` vì thuộc Exercise Set 1.6 (khối trước) — nhãn Writing theo khối chứa |
| 4 | `[REFINED]` | `TYP-EXNUM` | Số bài **đánh lại từ 1** ở mỗi khối (Review, Making Connections); quy tắc canh phải tại lề cột + 11,9 và chữ tại + 16,6 giữ nguyên (VD "1." x 51,9→59,0, chữ 63,7) |
| 5 | `[REFINED]` | `TYP-EXBODY` | Making Connections dùng cùng Times 9,5/11,45 (pitch 94,9→106,4→117,8→129,3→140,7: 11,45) |
| 6 | `[REFINED]` | `TYP-ANS` | **Đính chính:** các mục cách nhau **11,8** (182,5→194,3; 251,4→263,2; 289,5→301,3) , canh trái, không giãn; số đáp án `COL-02` đậm |
| 7 | `[REFINED]` | `TYP-RUNHEAD` | Recto (trang 129): chữ đầu trang = **"Chapter 1 Review Exercises"** (Formata-Medium 9, x 425,4→539,9) + folio Formata-Bold 9 (x 549,9→565,4), cách nhau 10,0; verso (128, 130): "folio + Chapter 1 / Limits and Continuity" như cũ. Quy tắc: nhãn recto = tên khối hiện hành |
| 8 | `[REFINED]` | `TYP-EXPART` | Bài 1 (Review): lưới 3 cột có **cạnh trái không đều** (x 63,7 / 141,1 / 214,5): cột tính theo nội dung, không theo bước cố định |
| 9 | `[REFINED]` | `TYP-MATH` | Hai chữ số mũ/chỉ số: 6,6 (chỉ số lim), 6,0 (một số số mũ), 4,8 (dấu ± phía trên), 7,5–8,0 (nhãn hình); "e^{tan t}" dùng số mũ 6,6 |

### B.3 — M1 Hình học & vị trí

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[PROMOTED]` | `GEO-06` hai cột bài tập: xác nhận trên 3 trang: cột 1 = 47,1→286,2 (verso) / 63,3→302,4 (recto); cột 2 = 310,2→549,3 / 326,3→565,4 (cột 239,1–239,2, khe 23,9). `ESTIMATED -> EXACT` cho cả verso và recto |
| 2 | `[NEW]` | **Khối Review xuất hiện giữa trang:** Quick Check Answers 1.6 (tiêu đề b=186,4, thanh y=193,4, dòng đáp án b=212,2) → "CHAPTER 1 REVIEW EXERCISES" b=247,6 (cách dòng đáp án **35,4**) → thanh y=254,6 → bài đầu b=273,5 (thanh + **18,9**, như Quick Check) |
| 3 | `[PROMOTED]` | `GR-19` / `CMP-35`: **bác bỏ** `HYPOTHESIS` "Answers neo đáy trang". Thực tế: Answers đặt sau nội dung (cách dòng cuối của cột trái, "the Squeezing Theorem.", b≈150,2 → tiêu đề Answers b=186,4: **36,2**). Ở Phần 5 khoảng cách là ~68 bp: khoảng trống **là keo dọc co giãn**, không cố định (`[HYPOTHESIS]` nguyên nhân: keo `\vfill` hoặc phụ thuộc khoảng còn lại của trang) |
| 4 | `[NEW]` | **Making Connections** (`CMP-45`): trang riêng (đầu trang 130): tiêu đề b=69,0, thanh y=76,0 (như `GR-19` Exercise Set đầu trang); dải nền `STR-29` bắt đầu **3,9 bp** dưới tâm thanh; dòng chữ đầu **b=94,9 = đỉnh dải + 15,0**; dòng chữ cuối **b=460,3 = đáy dải − 12,2**; nội dung **hai cột** 47,1→286,2 và 310,2→549,3 (cùng `GEO-06`) bên trong dải |
| 5 | `[NEW]` | Hình trong Making Connections: ◀ "Figure Ex-1" (x 186,8→192,6) đặt **bên phải đáy** hình; "Figure Ex-2" ở cột 2 (x 450,4; caption 458,3→498,7); chữ trong hình TradeGothic 7,5 ("Secant circle" b 315,3 / 323,3, pitch 8,0) |
| 6 | `[NEW]` | **Bảng trong bài 2 (Review)** nằm **sát mép phải cột** (cạnh phải 287,1 và 287,8, vượt mép cột 286,2 khoảng 0,9–1,6 bp), không canh giữa; cạnh trái 79,7 và 57,1 (rộng 207,4 và 230,7); không có caption "Table Ex-n" |
| 7 | `[REFINED]` | `GEO-04` | Dòng đầu trang tiếp nối: 67,0/67,1 (xác nhận trang 129); dòng cuối cột phải trang 129 ở b≈ 638 (bài 37), phần đáy trang trống (≈ 56 bp) vì Making Connections bắt đầu trang mới |

### B.4 — `[CONFLICT]`

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[CONFLICT]` | **Màu nhấn khối bài tập:** Phần 5 gắn Exercise Set + Focus với `COL-03`; Phần 7: Review = `COL-01`, Making Connections = `COL-22`. *Nguyên nhân:* thiết kế có chủ đích — màu nhấn gắn với **thành phần sư phạm**, đã ghi ở `GR-20` (Phần 5). *Quy tắc tổng quát hóa:* bảng ánh xạ `\blockaccent`: Quick Check/Answers=`COL-02`, Exercise Set/Focus=`COL-03`, Chapter Review=`COL-01`, Making Connections=`COL-22`, Example=`COL-01`; mọi thành phần phụ (thanh, nhãn dải, ■, ◀, legend) tự lấy màu từ `\blockaccent` |
| 2 | `[CONFLICT]` | **Vị trí Quick Check Answers:** Phần 5 giả thuyết "neo đáy trang cuối" (khoảng cách 68 bp); Phần 7: ngay sau Exercise Set (36,2 bp). *Nguyên nhân:* lỗi quy kết của Phần 5 (một mẫu); khối nằm theo dòng chảy với keo dọc co giãn. *Quy tắc:* dùng `\vspace{0pt plus Nfil}` trước Answers; không dùng `\vfill` neo đáy |
| 3 | `[CONFLICT]` | **Canh bảng bài tập:** Phần 5 (`Table Ex-11/12`) **canh giữa cột** (tâm 166,65 trên cột 47,1→286,2); Phần 7 (Review ex. 2) **sát mép phải** (cạnh phải 287,1/287,8). *Nguyên nhân chưa xác định:* khác khối (Exercise Set vs Review) hoặc khác vị trí tương đối với dòng chữ bài. `[HYPOTHESIS]`: tham số riêng cho từng khối. *Quy tắc:* tham số `\extablealign` (`center` cho Exercise Set, `right` cho Review) |
| 4 | `[CONFLICT]` | **Caption bảng:** Phần 5 có "▲ Table Ex-n" dưới bảng; Phần 7 (Review ex. 2) **không có caption** cho hai bảng. *Nguyên nhân:* bảng Review là một phần của bài tập (không phải hình/bảng đánh số). *Quy tắc:* caption bảng chỉ có khi khối là Exercise Set (cấu hình `\excaptiontables`) |
| 5 | `[CONFLICT]` | **Nhãn recto:** Phần 4–5 recto = "n.m Tên mục"; Phần 7 recto = "Chapter 1 Review Exercises". *Nguyên nhân:* nhãn theo khối hiện hành. *Quy tắc:* `\markright` do khối cuối chương đặt (`CMP-44`), còn verso giữ "Chapter n / Tên chương" |
| 6 | `[CONFLICT]` | **Nền vàng:** hộp tiểu sử Phần 6 (502,2 bp, trong khối chữ + ảnh treo ra lề) so với dải Making Connections (648,0 bp, **bleed hai bên**). *Nguyên nhân:* cùng `COL-08`, hai thành phần khác nhau (hộp inline vs nền trang cả khối). *Quy tắc:* `\bleedband` cho khối chương, `tcolorbox` inline cho tiểu sử |

### B.5 — M6/M7/M8/M10 Thành phần mới

| STT | Thẻ | ID | Mô tả |
|---|---|---|---|
| 1 | `[NEW]` | `CMP-44` | **Chapter Review Exercises.** Tiêu đề `TYP-EXSETHEAD` (HOA, "CHAPTER n REVIEW EXERCISES", `COL-01`) + legend icon + thanh `STR-20` (`COL-01`); bài đánh số từ 1; nhóm bằng nhãn dải `COL-01` ("5–10 Find the limits. ■"); ■ `COL-23`; hai cột `GEO-06`; bài có phần con, bảng (`STR-14`, `CMP-29` biến thể Review), hình `Figure Ex-n` (▶/◀ `COL-01`); tiếp theo trang kế bằng header recto đổi nhãn. Không bắt buộc sang trang mới (bắt đầu giữa trang sau Answers). *Gợi ý:* môi trường `exercises[accent=COL-01, title=Chapter~1~Review~Exercises]`, `\markright{Chapter 1 Review Exercises}` |
| 2 | `[NEW]` | `CMP-45` | **Chapter Making Connections.** Trang riêng: tiêu đề `COL-22` + thanh `STR-20`; dải nền `STR-29` (`COL-08`, bleed hai bên); đoạn mở (chữ thường, thuật ngữ BoldItalic "osculating circle" như `TYP-BI`), sau đó bài đánh số 1–4 (cùng `TYP-EXNUM`); hai cột; hình không có panel/lưới, caption ◀ `COL-22`; công thức có nội dung ngoặc vuông cỡ lớn (MTEX 9,5); nội dung rất dày. Dải chỉ cao bằng nội dung (392,6) rồi trống dưới. *Gợi ý:* `tikz` overlay `\fill[COL-08] (-16.6bp,0) rectangle (631.4bp,-392.6bp)` hoặc `adjustbox`/`pagecolor` cục bộ, nội dung `multicols` |
| 3 | `[REFINED]` | `CMP-35` | Answers: đặt theo dòng chảy sau Exercise Set (đính chính Phần 5); đáp án canh trái, gap 11,8 |
| 4 | `[REFINED]` | `CMP-38` / `CMP-40` | Bài có icon treo (Review ex. 3: Graphing, ex. 4: CAS; ex. 23, 30: Graphing) — cùng quy tắc hung treo −3,9/−4,3 của Phần 5 `[ESTIMATED]` (đo từ ảnh, chưa đo vector) |
| 5 | `[REFINED]` | `CMP-29` | Bảng Review: không caption, sát mép phải, cột đầu 26,8 tô `COL-14`, cột sau rộng theo nội dung (B.1 mục 5) |
| 6 | `[REFINED]` | `CMP-24` | Recto nhãn khối hiện hành (B.2 mục 7) |

### B.6 — Vi chi tiết

| STT | Thẻ | Phát hiện |
|---|---|---|
| 1 | `[NEW]` | Slug: "August 31, 2011 19:37 C01 Sheet number 62/63/64 Page number 128/129/130 cyan magenta yellow black" + dấu cắt (bỏ qua) |
| 2 | `[NEW]` | Ngoặc vuông lớn trong công thức (Making Connections ex. 3): MTEX 9,5 pt hai đầu; phân số hiển thị bên trong; thanh phân số 0,43 bp |
| 3 | `[NEW]` | Hệ phương trình từng khúc (ex. 12(b), 33): ngoặc nhọn MTEX 9,5, hai dòng căn lề trái cạnh |
| 4 | `[NEW]` | Chuỗi tên sách in nghiêng "The *College Mathematics Journal*" (Times-Italic) trong bài 71 |
| 5 | `[NEW]` | Số mũ và chỉ số lồng: "(1 + 3/x)^{−x}" dùng MTSYN cho dấu "−" chỉ số trên cỡ 6,6 |

---

## C. Đồng bộ SCL v7

### C1. Bảng Cập nhật Registry (chỉ dòng mới/sửa so với SCL v6)

| STT | Thao tác | ID | Thông số cốt lõi cập nhật | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| 1 | NEW | COL-23 | CMYK 0/.45/.45/.15 (■ Review) | [EXACT] | P7 |
| 2 | PROMOTED | COL-22 | Màu nhấn Making Connections (tiêu đề, thanh, ◀) | [EXACT] | P7 |
| 3 | REFINED | COL-01 | Màu nhấn Chapter Review | [EXACT] | P7 |
| 4 | REFINED | COL-08 | Dải nền Making Connections | [EXACT] | P7 |
| 5 | REFINED | STR-20 | 4 màu theo khối; baseline + 7,0 | [EXACT] | P7 |
| 6 | NEW | STR-29 | Dải nền bleed: x −16,6→631,4; y 79,9→472,5 | [EXACT] | P7 |
| 7 | REFINED | STR-23 | Hình MC/Review không panel | [EXACT] | P7 |
| 8 | REFINED | STR-17 | ◀ đáy = baseline caption; gap 2,0; màu theo khối | [EXACT] | P7 |
| 9 | REFINED | STR-14 | Bảng Review: cột đầu 26,8; cột sau theo nội dung | [EXACT] | P7 |
| 10 | NEW | STR-30 | Thanh phân số 0,43 bp | [EXACT] | P7 |
| 11 | REFINED | TYP-EXSETHEAD | "CHAPTER n …"; Review b=247,6 mid-page; MC b=69,0 | [EXACT] | P7 |
| 12 | REFINED | TYP-EXRANGE | Nhãn dải theo màu khối; ■ COL-23 | [EXACT] | P7 |
| 13 | REFINED | TYP-EXNUM | Đánh số lại từ 1 mỗi khối | [EXACT] | P7 |
| 14 | REFINED | TYP-ANS | Đính chính: canh trái, gap 11,8 | [EXACT] | P7 |
| 15 | REFINED | TYP-RUNHEAD | Recto = tên khối hiện hành | [EXACT] | P7 |
| 16 | REFINED | TYP-EXPART | Lưới 3 cột theo nội dung (63,7/141,1/214,5) | [EXACT] | P7 |
| 17 | REFINED | TYP-MATH | Thêm cỡ 6,0/6,6; MTEX 9,5 ngoặc lớn | [EXACT] | P7 |
| 18 | PROMOTED | GEO-06 | Cột bài tập xác nhận verso+recto, 3 trang | [EXACT] | P7 |
| 19 | PROMOTED | GR-19 / CMP-35 | Bác bỏ "Answers neo đáy"; theo dòng chảy, keo co giãn (36,2 ↔ 68) | [EXACT]/[HYPOTHESIS] | P7 |
| 20 | NEW | CMP-44 | Chapter Review Exercises | [EXACT] | P7 |
| 21 | NEW | CMP-45 | Chapter Making Connections (dải bleed) | [EXACT] | P7 |
| 22 | REFINED | CMP-29 | Bảng Review sát phải, không caption | [EXACT] | P7 |
| 23 | REFINED | CMP-38 / CMP-40 | Icon treo trong Review | [ESTIMATED] | P7 |
| 24 | REFINED | CMP-24 | Recto nhãn khối | [EXACT] | P7 |
| 25 | PROMOTED | GR-20 | Bảng ánh xạ `\blockaccent` đầy đủ (4 khối + Example) | [EXACT] | P7 |
| 26 | NEW | GR-25 | Bộ đếm bài tập và Figure Ex-n reset theo khối | [EXACT] | P7 |
| 27 | CONFLICT | GR-20 | Màu nhấn theo thành phần (COL-01/02/03/22) | [EXACT] | P5+P7 |
| 28 | CONFLICT | GR-19 | Vị trí Answers (đính chính) | [EXACT] | P5+P7 |
| 29 | CONFLICT | CMP-29 | Canh bảng: giữa (P5) vs sát phải (P7) | [EXACT]/[HYPOTHESIS] | P5+P7 |
| 30 | CONFLICT | CMP-29 / TYP-FIGCAP | Caption bảng có (P5) vs không (P7) | [EXACT] | P5+P7 |
| 31 | CONFLICT | CMP-24 | Nhãn recto "n.m Tên" vs "Chapter n Review Exercises" | [EXACT] | P4+P7 |
| 32 | CONFLICT | COL-08 | Hộp inline (P6) vs dải bleed (P7) | [EXACT] | P6+P7 |

### C2. Watchlist cập nhật cho Phần 8
Đã bỏ các mục RESOLVED: `WL-38` (phần Answers), `WL-10b`; thu hẹp và thêm mới như bên dưới.

| STT | ID | Nội dung | Trạng thái |
|---|---|---|---|
| 1 | WL-02 | Heading chương/mục/tiểu mục 2 dòng | OPEN |
| 2 | WL-06 | Heading cấp dưới tiểu mục | OPEN |
| 3 | WL-08 | Phông Formata thay thế (mẫu độ rộng ở Phần 4, 5, 7) | OPEN |
| 4 | WL-10c | Reset bộ đếm hình `c.s.n`, bảng, định nghĩa ở ranh giới mục/chương | OPEN |
| 5 | WL-11 | Hộp định lý, cảnh báo | OPEN |
| 6 | WL-12 | Dấu kết chứng minh riêng; ký hiệu đặc thù | OPEN |
| 7 | WL-14 | Lệch 6 bp dòng đầu sau tiêu đề mở mục | OPEN |
| 8 | WL-15 | Kẻ STR-05 verso tràn 15,0 | OPEN |
| 9 | WL-16 | Độ rộng dòng TOC | OPEN |
| 10 | WL-17 | Keo dọc TOC | OPEN |
| 11 | WL-18 | Phụ lục sang trang mới | OPEN |
| 12 | WL-19b | Icon STR-06 | OPEN |
| 13 | WL-22 | Mở chương trên trang chẵn | OPEN |
| 14 | WL-23 | Neo khối đỏ chương 266,5 | OPEN |
| 15 | WL-24 | Nhãn THEOREM/WARNING/NOTE | OPEN |
| 16 | WL-25 | Heading tiểu mục 2 dòng; khoảng trên sau hộp/hình | OPEN |
| 17 | WL-26 | Hộp định nghĩa ngắt trang | OPEN |
| 18 | WL-27b | Neo hộp bên lề | OPEN |
| 19 | WL-28 | Hộp tóm tắt chương thay đổi theo chương | OPEN |
| 20 | WL-29 | Bullet 2 cột | OPEN |
| 21 | WL-30 | Bleed phải STR-01 biến thiên 640–649 (nay có thêm dải `STR-29` bleed −16,6/+19,4) | OPEN |
| 22 | WL-32 | Dựng lại hình vector TikZ | OPEN |
| 23 | WL-34 | Ví dụ kết thúc bằng công thức: vị trí ◀ | OPEN |
| 24 | WL-35 | Phông toán thay thế (ε `(cid:4)`, ≠ `(cid:2)=`) | OPEN |
| 25 | WL-36 | Hộp bên lề xếp chồng | OPEN |
| 26 | WL-37 | Exercise Set (không phải Review) có bắt buộc sang trang mới không | OPEN |
| 27 | WL-39 | Technology Exercises/Discussion riêng; đo vector icon treo ở Review | OPEN |
| 28 | WL-40 | Chi tiết trong hình (độ dày đường cong, chấm, mũi tên) | OPEN |
| 29 | WL-41 | Khoảng giữa bài khi hình chiếm cột | OPEN |
| 30 | WL-42 | Hộp tiểu sử: neo đáy hay theo dòng chảy; ảnh bên phải khi recto | OPEN |
| 31 | WL-43 | Khe 11,5 (P1) vs 12,0 (P6): một hằng hay hai | OPEN |
| 32 | WL-44 | Hộp nhận xét thanh dọc: điều kiện dùng, ngắt trang | OPEN |
| 33 | WL-45 | Biến thể hộp tiểu sử | OPEN |
| 34 | WL-46 | Quy tắc cắt bài giữa hai cột (chưa gặp trong Phần 5–7) | OPEN (mới) |
| 35 | WL-47 | Keo dọc giữa Exercise Set và Answers (36,2 ↔ 68): công thức hay co giãn tự do; có hay không `\vfill` | OPEN (mới) |
| 36 | WL-48 | Canh bảng bài tập: `center` (P5) vs `right` (P7) do khối hay do vị trí | OPEN (mới) |
| 37 | WL-49 | Dải Making Connections: chiều cao theo nội dung; khi nội dung lớn hơn một trang thì ngắt thế nào; trang chẵn/lẻ | OPEN (mới) |
| 38 | WL-50 | Khoảng cách giữa các bài trong Review (ex. với hình/bảng/công thức lớn) chưa lập bảng quy tắc | OPEN (mới) |

---

## D. Giới hạn của Phần 7
- 3 trang: mọi quy tắc về khối cuối chương là **một mẫu**; đặc biệt `CMP-45` chỉ có một trang.
- Vị trí icon treo ở Review chỉ ước lượng từ ảnh, chưa đo vector.
- Không đo chi tiết hình (đường cong osculating circle, mũi tên, chấm).
- Nguyên nhân chênh lệch canh bảng (giữa/phải) và caption bảng chưa xác định (`[HYPOTHESIS]`).

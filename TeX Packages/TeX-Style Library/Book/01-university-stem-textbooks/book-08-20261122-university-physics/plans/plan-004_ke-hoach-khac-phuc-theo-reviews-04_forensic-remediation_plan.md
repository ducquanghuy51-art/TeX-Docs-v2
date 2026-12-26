# KẾ HOẠCH KHẮC PHỤC THEO `reviews_04` (Forensic Remediation Plan)

- **Mã:** `plan-004` · **Ngày:** 2026-11-27
- **Nguồn lỗi:** `reviews/reviews_04_2026-11-27_forensic-qa-audit.md` (50 mã: P0 5 · P1 26 · P2 19; điểm 47.0)
- **Chuẩn gốc:** `design/design_01…12`, `plans/plan-001`; quyết định ADR-1…7 (reviews_04 §I.1)
- **Điều kiện tiên quyết:** `plan-003` **CHƯA ĐƯỢC DUYỆT** (chủ dự án xác nhận 2026-11-27)
- **Trạng thái:** Phase 0–7, 3b và task 8.1–8.4 đã xong (2026-11-27). **Còn task 8.5** (tái kiểm độc lập, `reviews_05`); cổng QG-8 chưa kết luận.

---

## 0. TÓM TẮT

| Phase | Nội dung | Đóng mã | Chặn bởi |
|---|---|---|---|
| 0 | Bảo toàn bản sao, chốt quyết định | – | – |
| 1 | Dựng lưới kiểm thử **trước khi sửa** | 47 | 0 |
| 2 | Hoàn tác `plan-003` | 12, 13, 14, 17, 18, 26, 27, 28, 29, 43, 44 | 0 (D-01), 1 |
| 3 | Kiến trúc dòng chảy trang (P0) | 01, 02, 03, 04, 05, 16, 30 | 2 |
| 4 | Token tập trung, vệ sinh gói | 48, 49, 50 | 3 |
| 5 | Thành phần sư phạm, bộ đếm, tham chiếu | 15, 23, 25, 33, 34, 35, 41, 42 | 4 |
| 6 | Mẫu trang | 06–11, 21, 22, 24, 37, 38, 39, 46 | 5 |
| 7 | Hình vectơ | 19, 20, 36, 40 | 4 |
| 8 | Engine, tài liệu, showcase, tái kiểm | 31, 32, 45 | 3–7 |

**Thứ tự có lý do:**
- Kiểm thử đi trước, vì bộ công cụ cũ đã báo PASS giả (BUG-47).
- Hoàn tác đi trước mọi bản sửa, để không vá chồng lên mã chưa duyệt.
- Kiến trúc trang đi trước thành phần, vì cách ngắt trang quyết định cách viết mọi hộp.
- Phase 7 chỉ phụ thuộc token nên có thể chạy song song với Phase 5–6, miễn không sửa chung tệp.

---

## 1. BẰNG CHỨNG VỀ KHẢ NĂNG HOÀN TÁC (đã đo 2026-11-27)

Dự án không dùng git. Lịch sử tệp của phiên làm việc, tại `C:\Users\nguye\.claude\file-history\1c106554-5a4a-4a67-963a-17ba08461542\`, còn bản **ngay trước** `plan-003`:

| Tệp đích | Bản lịch sử | SHA-256 (16 ký tự đầu) |
|---|---|---|
| `pearson_physics_tokens.sty` | `ed52a3167fd0b1e1@v7` | `a2038da78a931ea5` |
| `pearson_physics_components.sty` | `430a1b056dbd048c@v6` | `3983f97225d38580` |
| `pearson_physics_pages.sty` | `0341098a00dca06c@v6` | `dce888a08b87ea37` |
| `pearson_physics_vectors.sty` | `f3ddc6645e33afa8@v4` | `d0f45e0cc2a2611c` |

> ⚠️ Thư mục này **nằm ngoài dự án và có thể bị dọn**. Phải sao lưu ở Task 0.1 trước mọi việc khác.

**Kết quả dựng thử trong scratchpad bằng 4 tệp trên (XeLaTeX):**

| Phép đo | Kết quả |
|---|---|
| 4 test so với PDF cũ dựng trước `plan-003` (19 trang, 60 dpi, ngưỡng sai khác mẫu 24/255) | **0 trang khác biệt** |
| 4 test | 0 lỗi, 0 Overfull |
| `demo_01` | 0 lỗi, 0 Overfull, **12 trang**, không trang gần trống |
| `token_audit`, `type_audit`, `api_audit` | không mục FAIL/MISSING |
| Ca `e01`, `e03`, `e04`, `e07`, `e18` | **vẫn hỏng** (`e04` còn 40/60 hàng): BUG-01…04 có từ trước `plan-003` |
| `examples/example-001` | **18 lỗi biên dịch**: showcase phụ thuộc API của `plan-003` |

Các tệp `.tikz` không bị `plan-003` thay đổi (mốc sửa cuối đều trước 04:10). Phép so ảnh chỉ bao phủ XeLaTeX và 4 test.

---

## 2. QUYẾT ĐỊNH CẦN CHỦ DỰ ÁN CHỐT

Mỗi quyết định được ghi thành ADR mới trong `plans/adr/`. "Đề xuất" **không phải** là đã duyệt.

**Trạng thái 2026-11-27:** D-01 (ADR-008), D-03 (ADR-009), D-10 (ADR-010) **đã duyệt**, đều theo đề xuất. D-02, D-04…D-09 **còn chờ**. Sổ quyết định: [`plans/adr/README.md`](adr/README.md).

| Mã | Câu hỏi | Đề xuất | Lý do | Cần trước |
|---|---|---|---|---|
| D-01 | Cách hoàn tác `plan-003` | Khôi phục **nguyên khối** 4 `.sty`; phần nào đặc tả đòi hỏi thì làm lại thành hạng mục GAP (§3) | Có bản sao đã kiểm chứng; gỡ chọn lọc trong mã chưa duyệt dễ sót | Phase 2 |
| D-02 | Phía cột `LEARNING GOALS` | Theo D03 (trang lẻ: trái) | D03 mô tả vị trí cụ thể cho cả hai trang; plan-001 chỉ ghi "cột ngoài" | Phase 6 |
| D-03 | Vạch `CAUTION` | 1.5pt đỏ cam | D07, D10, plan-001 thống nhất; chỉ D04 khác | Phase 2 |
| D-04 | Bề rộng cột Frontiers | Giữ lưới chung 31% | Một lưới cho toàn sách; ghi khác biệt với D06 | Phase 5 |
| D-05 | Vòng xoáy Figure 1.2 | Nét liền | D05 chi tiết hơn D04 | Phase 7 |
| D-06 | Màu ô số chương | Giữ bản trước `plan-003` (`#EEF1F4` + viền 0.5) và ghi ADR; phương án khác: `#CCCCCC` theo D03 | Bản cũ đã qua cổng plan-002 QG-3.4 | Phase 6 |
| D-07 | Chính sách pdfLaTeX | Dừng bằng **một** lỗi rõ ràng, kèm tùy chọn gói cho phép dùng pdfTeX với tài liệu không dấu | Đạt BUG-31 mà vẫn giữ được test tiếng Anh | Phase 8 |
| D-08 | `oneside` | Hỗ trợ (cột lề luôn ở bên phải) | Là ca biên bắt buộc | Phase 3 |
| D-09 | Chỉ số trong hình 6.5pt | Chấp nhận, ngưỡng chỉ số ≥ 6pt | Đạt 7pt cho chỉ số sẽ phải tăng nhãn chính | Phase 7 |
| D-10 | Mâu thuẫn lề giữa các đặc tả | Giữ plan-001 (trên/dưới 38/40) + ADR-1 (trong/ngoài 48/52) | Đúng trạng thái đã duyệt | Phase 2 |

---

## 3. KHOẢNG TRỐNG DO HOÀN TÁC (GAP)

Các yêu cầu đặc tả dưới đây hiện đạt **nhờ mã chưa duyệt**. Hoàn tác sẽ làm mất. Chúng được làm lại **vì đặc tả đòi hỏi**, viết mới theo token và không chép snippet của `plan-003`. Chép lại chỉ khi có ADR cho phép.

| Mã | Yêu cầu | Chuẩn | Dòng reviews_04 | Làm ở |
|---|---|---|---|---|
| GAP-01 | Running head: số trang và tên cùng neo ở mép ngoài | D04:122-124 | G08 | Phase 6 |
| GAP-02 | Mục `\SectionHead` tự cập nhật running head; có cơ chế dấu chương; tiêu đề mục không bị thụt đầu dòng | D04:124; D12 BP 5 | G09 | Phase 6 |
| GAP-03 | Mục lục: vạch 1.0–1.5pt ở Part; tên chương 9.5–10pt | D02:76,94 | T05 | Phase 6 |
| GAP-04 | Header Summary hai tầng `CHAPTER n` / `SUMMARY` | D11:108 | M03 | Phase 6 |
| GAP-05 | Cấp tiểu mục 11.2pt sans đậm | D06:71 | K29 | Phase 5 |
| GAP-06 | Lệnh chú thích hình | D04:86 | V15 | Phase 7 |
| GAP-07 | Chữ lưới bài tập 8.5–9pt (bản cũ 10pt) | D12:76 | M13 | Phase 6 |
| GAP-08 | Băng tiêu đề Strategy cao ~20pt, đệm 5×10 (bản cũ dùng `boxed title style` không có tác dụng) | D05:84,120 | K04 | Phase 5; đo lại sau Phase 2 |
| GAP-09 | Vạch trên và tiêu đề của ví dụ không bị tách sang hai trang (phát hiện khi duyệt mắt ở Phase 2: demo p6 còn vạch đơn độc, tiêu đề ở p7) | plan-001 QG-4.3 | – (không có trong reviews_04) | Phase 3, task 3.5 |

---

## PHASE 0: BẢO TOÀN & CHỐT QUYẾT ĐỊNH

- **0.1** Sao lưu vào `archive/` trong dự án: (a) 4 `.sty` hiện hành vào `archive/2026-11-27_with-plan-003/`; (b) 4 bản lịch sử ở §1 vào `archive/2026-11-23_pre-plan-003/`; (c) mọi PDF/log hiện có trong `src/`, `demos/`, `examples/`. Ghi SHA-256 đầy đủ vào `archive/MANIFEST.txt`. Việc (c) phải xong trước mọi lần dựng, vì PDF cũ trong `src/` là ảnh chuẩn trước `plan-003`.
- **0.2** Đề nghị khởi tạo git cục bộ, **chỉ khi chủ dự án đồng ý**. Nếu không, mỗi phase kết thúc bằng một bản chụp trong `archive/`.
- **0.3** Chốt D-01…D-10, ghi vào `plans/adr/ADR-xxx.md`; gom lại ADR-1…7 đã có.
- **Cổng QG-0:** hash trong `archive/` khớp bảng §1; D-01, D-03, D-10 đã chốt.

---

## PHASE 1: LƯỚI KIỂM THỬ TRƯỚC KHI SỬA

Mục tiêu: mọi lỗi P0/P1 đo được phải **đỏ trước, xanh sau**.

- **1.1** Đưa 20 ca biên vào `tests/edge/` dưới dạng tệp bền. Viết lại từ mô tả ở reviews_04 §II.8; bản trong scratchpad không bền.
- **1.2** `tools/run_all.py`: một lệnh dựng test, ca biên, demo trên XeLaTeX và LuaLaTeX (pdfLaTeX cho test tiếng Anh), ra thư mục tạm, **không ghi đè** PDF tham chiếu.
- **1.3** Bổ sung phát hiện (BUG-47):
  - `Overfull \vbox`, và nét/chữ vượt mép dưới vùng chữ;
  - mất nội dung: đếm các mốc đánh số trong PDF so với nguồn;
  - trang gần trống ngoài danh sách cho phép;
  - vị trí cột chính theo tính chẵn lẻ của trang vật lý;
  - bề rộng hộp so với cột chính / toàn trang;
  - `api_audit` so khớp **tên nguyên vẹn** (hiện khớp chuỗi con); `type_audit` quét cả `tokens.sty` và `vectors.sty`.
- **1.4** Vectơ đè nhau không đo tự động đáng tin cậy được: lập **biên bản duyệt mắt** `reviews/checklists/figures.md`, mỗi hình một dòng, soi ở 400%.
- **Cổng QG-1:** trên mã hiện hành, bộ kiểm phải **báo đỏ** cho `e01`, `e03`, `e04`, `e07`, `e18`, BUG-05, BUG-12, BUG-13, BUG-18. Ca nào không đỏ thì công cụ chưa đạt.

---

## PHASE 2: HOÀN TÁC `plan-003` (theo D-01)

- **2.1** Chép 4 bản lịch sử (từ `archive/`) đè lên `src/`.
- **2.2** Kiểm API: `api/` khớp mã khôi phục (đã đạt khi đo thử; xác nhận lại bằng `api_audit` đã nâng cấp). Lỗi mới do công cụ mới phát hiện được ghi sổ, không sửa lén.
- **2.3** `examples/example-001`: đánh dấu **không tương thích**, giữ nguyên tệp; viết lại ở Phase 8.
- **2.4** `plan-003` và `reviews_03`: thêm dòng đầu "KHÔNG ĐƯỢC DUYỆT, không thực thi"; không xóa.
- **2.5** Đo lại từng mã trong bảng dưới, ghi kết quả thật.

| Mã | Dự kiến sau hoàn tác | Mức chắc chắn hiện tại |
|---|---|---|
| 05, 27 | đóng | **đã đo** (demo 12 trang; test 0 Overfull; audit sạch) |
| 26, 29 | đóng theo công cụ cũ; kiểm lại bằng công cụ mới | đã đo bằng công cụ cũ |
| 12, 13, 14 | đóng (`\PGMainW`, vạch 1.5pt) | đọc mã + ảnh test trùng khớp bản cũ; chưa đo bề rộng riêng |
| 17, 18, 43, 44 | đóng (không `MatchLowercase`; số canh phải; lưới và lề cũ) | đọc mã; chưa đo riêng |
| 28 | đóng (không còn thay đổi chưa duyệt trong `src/`) | hệ quả trực tiếp |
| 09, 11, 15, 33, 35, 38, 40, 42 | **chỉ hết một phần**: phần còn lại xử lý ở Phase 5–7. Riêng BUG-42, bản cũ đặt tiêu đề ví dụ 15.5pt, **lệch hơn** | đọc mã/đặc tả |

- **Cổng QG-2:** 4 test và demo: 0 lỗi, 0 Overfull; 19 trang test trùng ảnh PDF tham chiếu; bộ kiểm Phase 1 chuyển xanh cho 05, 12, 13, 18 và **vẫn đỏ** cho `e01`, `e03`, `e04`, `e07`, `e18`. Danh sách GAP được xác nhận lại bằng đo.
- **Rủi ro:** mất phần đúng (đã liệt kê §3); showcase tạm hỏng (chủ đích).

---

## PHASE 3: KIẾN TRÚC DÒNG CHẢY TRANG (P0)

Gốc chung của BUG-01…04: thân trang, ví dụ và bảng là **hộp không ngắt được**, còn tính chẵn lẻ được quyết định trước khi biết hộp nằm ở trang nào. Vá từng macro không giải quyết được.

- **3.1 Thử nghiệm so sánh trong scratchpad** (chưa đụng `src/`). Khả năng của từng gói phải được **kiểm bằng ca thử**, không suy từ tài liệu.

| Phương án | Ý tưởng | Điểm cần chứng minh |
|---|---|---|
| A | Dòng chảy chính là khối chữ rộng bằng cột chính; vùng lề do `geometry` phản chiếu tự nhiên; nội dung lề đặt bằng cơ chế ghi chú lề | khối full-width qua ranh giới trang chẵn/lẻ; hộp lề cao; float lề không đè nhau |
| B | Gói chia cột song song ngắt trang được, có chế độ phản chiếu hai mặt | đổi bên đúng sau ngắt trang; tương thích `tcolorbox` breakable, `multicol`, header |
| C | Giữ `\PGRow`, chỉ cho hàng ngắn; báo lỗi khi vượt trang | phương án lùi; **không** đóng được BUG-02, 03 cho nội dung dài |

- **3.2 Tiêu chí chọn** (tất cả bắt buộc, trừ khi có ADR):
  1. `e01`: cột chính đúng bên ở trang vật lý thực, kể cả sau ngắt trang; chạy 2–3 lượt thì hội tụ.
  2. `e07`: 14 đoạn + CautionBox, đủ 100% nội dung, 0 `Overfull \vbox`.
  3. Khối full-width thẳng hai mép (sai số ≤ 0.5pt) trên cả trang chẵn và lẻ.
  4. Giữ tỷ lệ 65.5/3.5/31.0.
  5. `oneside` theo D-08.
  6. Không option clash với `hyperref`, `cleveref`, lớp `article` và `book`.
- **3.3** Ghi ADR chọn phương án, kèm kết quả đo của từng phương án. Nếu A và B cùng trượt thì **dừng và báo chủ dự án**, không tự hạ xuống C.
- **3.4** Hiện thực trong `src/`, giữ tên lệnh công khai (`\PGRow`, `\BodyRow`, `PGFullWidth`, `\FullSpan`). Nếu buộc đổi cú pháp thì cần ADR và ghi chú di trú.
- **3.5** `\WorkedExample` ngắt trang được, nội dung **chảy trái → phải** (BUG-16), nhãn `Continued` xuất hiện **tự động** khi ngắt trang; vẫn nhận đối số tùy chọn cũ.
- **3.6** `AcademicZebraTable` ngắt trang được, lặp hàng tiêu đề, giữ dải nền xen kẽ.
- **3.7** Phần chữ của `\ChapterOpenerKit` chảy được sang trang sau.
- **Cổng QG-3:** `e01`–`e04`, `e07`, `e18` xanh trên XeLaTeX **và** LuaLaTeX; số mốc trong PDF bằng số trong nguồn (60/60 hàng); duyệt mắt mọi trang ca biên; demo và test không thêm Overfull.
- **Rủi ro:** cao nhất toàn kế hoạch. Giảm thiểu: spike trước, chụp bản sao trước 3.4, thay từng khối và chạy `run_all` sau mỗi khối.

---

## PHASE 4: TOKEN TẬP TRUNG & VỆ SINH GÓI

- **4.1** Đưa vào `tokens.sty`: độ dày nét, đệm hộp, leading, kích thước ô số chương, 6 màu hình, thông số đầu mũi tên (BUG-50).
- **4.2** Quy ước tên: lệnh nội bộ `PC*`/`PT*`; lệnh công khai không tiền tố được liệt kê và giữ để tương thích; cập nhật `\ProvidesPackage` và header engine (BUG-49).
- **4.3** Liệt kê mọi thiết lập toàn cục gói áp đặt (`\parindent`, penalties, `\raggedbottom`, pagestyle, math sizes); phần nào tắt được thì cung cấp tùy chọn gói (BUG-48).
- **Cổng QG-4:** `type_audit` mới PASS trên cả 4 tệp; `token_audit` PASS; ảnh test **không đổi** so với cuối Phase 3 (đây là tái cấu trúc thuần).

---

## PHASE 5: THÀNH PHẦN SƯ PHẠM

| Task | Việc | Mã | Tiêu chí đo |
|---|---|---|---|
| 5.1 | TYU: nhãn và câu hỏi cùng dòng mở đầu; không viền bên | 15 | D09:79,115 |
| 5.2 | Bộ đếm cho Example, Strategy, Table, Figure, TYU, Problem; reset theo chương; `\label`/`\ref`/`\cref` đúng; đối số số tay hiện có vẫn dùng được | 25 | `e08` trả đúng số; thử đổi chương |
| 5.3 | Tiêu đề bảng `Table X.Y` + tên | 23 | D08:114 |
| 5.4 | Bảng: vạch 0.6pt, đệm 7×8, đầu bảng 20pt, chữ 8.5, `Note:` đậm tự động | 41 | đo drawings và cỡ hiệu dụng |
| 5.5 | Strategy: tên chủ đề sans thường; tham số cột ngoài {1,2} phải báo lỗi; bản 2 cột trong cột hẹp không tràn; băng tiêu đề ~20pt (GAP-08) | 33, 34 | `e05` báo lỗi; `e06` 0 Overfull hoặc lỗi rõ |
| 5.6 | Example: tiêu đề ~10pt, vạch đóng 0.75, cột 48.5/3/48.5 không vạch dọc, góc gạch đơn vị 45–60° với mọi độ dài đơn vị | 42 | đo góc trên `km`, `km/h`, `min` |
| 5.7 | Frontiers theo D06 và D-04 | 35 | đo tỷ lệ |
| 5.8 | Cấp tiểu mục (GAP-05) | – | D06:71 |

**Cổng QG-5:** mọi dòng K* trong reviews_04 §II.2 đạt PASS hoặc ADR-DELTA có số ADR.

---

## PHASE 6: MẪU TRANG

| Task | Việc | Mã | Tiêu chí đo |
|---|---|---|---|
| 6.1 | Hai kiểu trang: thường và đặc biệt (không running head, số trang ở chân phía ngoài) cho mở chương và Summary | 10 | D03:146, D11:21 |
| 6.2 | Running head: bố cục (GAP-01), tự cập nhật (GAP-02), không rò sang phần khác, không cố định chữ "CHAPTER", tiêu đề dài vẫn một dòng | 11, 46 | đọc head **từng trang** demo; `e14` |
| 6.3 | Mở chương: phía cột theo D-02; hero tràn lề; vùng tiêu đề chương (có số cho trang chẵn); ô số theo D-06; số 70pt Regular/Medium hơi thấp hơn tâm; bullet tròn; dòng dẫn, kẻ đóng khối, kẻ dọc | 06, 07, 08, 09, 39 | đo toạ độ trang lẻ và chẵn; mọi dòng O* |
| 6.4 | Mẫu Brief Contents | 21 | D01 |
| 6.5 | Mục lục: màu accent và ink riêng, khối tiền đề, vạch Part và cỡ chương (GAP-03), hai cột cùng đường bắt đầu | 22 | baseline hai cột ±0.5pt; mọi dòng T* |
| 6.6 | Summary: header hai tầng (GAP-04); số phương trình một trục mép phải bằng cơ chế riêng; vạch đóng không bao giờ lẻ trang | (giữ 05, 18 xanh) | thử Summary với độ cao quét quanh ngưỡng đầy trang |
| 6.7 | Key Terms 2 tiểu cột; tiêu đề đáp án, `?` 18pt; bài tập justified; dòng dẫn MasteringPhysics; chữ 8.5–9 (GAP-07) | 24, 37 | D12 |
| 6.8 | Sắc độ còn lệch: xanh Summary, màu kẻ cột, vạch thừa dưới tiêu đề mục lục | 38 | so hex với đặc tả |

**Cổng QG-6:** duyệt mắt 5 loại trang ở cả chẵn và lẻ; một chương mẫu đủ chữ **≥ 10 trang** để kiểm cân đáy ba cột và mồ côi tiêu đề (đóng U-06).

---

## PHASE 7: HÌNH VẼ VECTƠ

| Task | Việc | Mã | Tiêu chí đo |
|---|---|---|---|
| 7.1 | 1.12(b), 1.14: tách tung độ để mỗi vectơ thấy trọn gốc–ngọn; 1.14 phương pháp 1 có vế hình `A − B = A + (−B)` | 19 | biên bản 400% |
| 7.2 | 1.8: đoạn chú thích xanh, 2 đường gióng thẳng, mũi chấm bi xuất phát từ đoạn chữ và nhìn rõ | 20 | D08 BP 2 |
| 7.3 | Hình cột lề/bài tập vừa cột mà **không cần co** | 36 | 0 cảnh báo `\FigIn` |
| 7.4 | 1.2: đủ nhãn, đường gióng, nhãn (b) theo D05; vòng xoáy theo D-05; độ dày nét theo D10 | 40 | D05:90-104 |
| 7.5 | Lệnh chú thích hình (GAP-06), nối bộ đếm Phase 5 | – | D04:86 |

**Cổng QG-7:** biên bản đủ 16 hình ở 400% (đóng U-04); cỡ hiệu dụng nhãn ≥ 7pt, chỉ số theo D-09.

---

## PHASE 8: ENGINE, TÀI LIỆU, SHOWCASE, TÁI KIỂM

- **8.1** pdfLaTeX theo D-07 (BUG-31). Thử: tài liệu tiếng Việt cho đúng **một** lỗi dễ hiểu; test tiếng Anh với tùy chọn cho phép vẫn dựng được.
- **8.2** Cập nhật `api/`, demo (bỏ chữ "36pt/38pt", "Times thay thế"), đánh dấu `PHASE5_AUDIT_REPORT.md` và `reviews_02` lỗi thời (BUG-45).
- **8.3** Viết lại showcase trên API đã duyệt (BUG-32): bìa không nét thừa, không đè chú thích, không trang gần trống, bảng phụ lục ngắt trang, chữ nhỏ nhất ≥ 6pt, **bỏ mọi tuyên bố "100%"** không có bằng chứng.
- **8.4** Duyệt mắt **mọi trang** trên XeLaTeX và LuaLaTeX (đóng phần LuaLaTeX của U-08).
- **8.5** Tái kiểm theo đúng khung 4 phần của reviews_04, xuất `reviews/reviews_05_<ngày>_forensic-qa-audit.md`. **Nên do người hoặc phiên khác thực hiện** để có tính độc lập.
- **Cổng QG-8 (đóng BUG-27 vĩnh viễn):** `run_all` xanh toàn bộ; 0 P0, 0 P1.

---

## 4. LUẬT THỰC THI

1. Một phase một lần; chỉ sang phase sau khi cổng PASS và **chủ dự án đồng ý**.
2. Chạy `run_all` **toàn bộ** sau mỗi task chạm `.sty`, kể cả test và audit cũ (bài học BUG-27).
3. Mỗi cổng gồm cả **đo số** và **duyệt mắt**; mục chưa kiểm ghi rõ "chưa kiểm", không ghi PASS.
4. Khác bản gốc phải có ADR **được duyệt trước khi** viết mã (bài học BUG-28).
5. Không hạ ngưỡng cổng khi chưa được chủ dự án đồng ý.
6. Lỗi mới phát hiện được cấp mã `BUG-51` trở đi; không sửa lén ngoài phạm vi task.
7. Cuối mỗi phase: chụp bản sao, ghi nhật ký vào cuối tệp này.

---

## 5. BẢNG TRUY VẾT 50 MÃ

Mỗi mã có **một** phase chịu trách nhiệm đóng. "Đo lại" là các phase sau phải giữ xanh.

| Mã | Mức | Phase đóng | Task | Ghi chú / đo lại |
|---|---|---|---|---|
| BUG-01 | P0 | 3 | 3.1–3.4 | đo lại 6, 8 |
| BUG-02 | P0 | 3 | 3.5 | đo lại 5.6 |
| BUG-03 | P0 | 3 | 3.4, 3.7 | đo lại 6.3 |
| BUG-04 | P0 | 3 | 3.6 | đo lại 5.4 |
| BUG-05 | P0 | 3 | 3.4 | chuyển từ Phase 2 (ADR-012, R-1); đo lại 6.6 |
| BUG-06 | P1 | 6 | 6.3 | D-02 |
| BUG-07 | P1 | 6 | 6.3 | |
| BUG-08 | P1 | 6 | 6.3 | |
| BUG-09 | P1 | 6 | 6.3 | D-06 |
| BUG-10 | P1 | 6 | 6.1 | |
| BUG-11 | P1 | 6 | 6.2 | GAP-01, 02 |
| BUG-12 | P1 | 2 | 2.1 | đo lại 3, 5 |
| BUG-13 | P1 | 2 | 2.1 | đo lại 3.6, 5.4 |
| BUG-14 | P1 | 2 | 2.1 | D-03 |
| BUG-15 | P1 | 5 | 5.1 | rail hết ở Phase 2 |
| BUG-16 | P1 | 3 | 3.5 | |
| BUG-17 | P1 | 2 | 2.1 | đo cỡ hiệu dụng |
| BUG-18 | P1 | 2 | 2.1 | đo lại 6.6 |
| BUG-19 | P1 | 7 | 7.1 | |
| BUG-20 | P1 | 7 | 7.2 | |
| BUG-21 | P1 | 6 | 6.4 | |
| BUG-22 | P1 | 6 | 6.5 | |
| BUG-23 | P1 | 5 | 5.3 | |
| BUG-24 | P1 | 6 | 6.7 | |
| BUG-25 | P1 | 5 | 5.2 | |
| BUG-26 | P1 | 2 | 2.1, 2.2 | công cụ mới có thể lộ thêm; đo lại 4 |
| BUG-27 | P1 | 2 | 2.5 | giữ bằng luật 2; xác nhận cuối ở 8 |
| BUG-28 | P1 | 2 | 2.1, 2.4 | |
| BUG-29 | P1 | 2 | 2.2 | đo lại 8.2 |
| BUG-30 | P2 | 3 | 3.2 | D-08 |
| BUG-31 | P1 | 8 | 8.1 | D-07 |
| BUG-32 | P1 | 8 | 8.3 | |
| BUG-33 | P2 | 5 | 5.5 | |
| BUG-34 | P2 | 5 | 5.5 | |
| BUG-35 | P2 | 5 | 5.7 | D-04 |
| BUG-36 | P2 | 7 | 7.3 | |
| BUG-37 | P2 | 6 | 6.7 | |
| BUG-38 | P2 | 6 | 6.8 | phần lớn hết ở Phase 2 |
| BUG-39 | P2 | 6 | 6.3 | |
| BUG-40 | P2 | 7 | 7.4 | D-05 |
| BUG-41 | P2 | 5 | 5.4 | |
| BUG-42 | P2 | 5 | 5.6 | |
| BUG-43 | P2 | 2 | 2.1 | đo lại baseline mục lục ở 6.5 |
| BUG-44 | P2 | 2 | 2.1 | D-10 |
| BUG-45 | P2 | 8 | 8.2 | |
| BUG-46 | P2 | 6 | 6.2 | |
| BUG-47 | P2 | 1 | 1.3, 1.4 | |
| BUG-48 | P2 | 4 | 4.3 | |
| BUG-49 | P2 | 4 | 4.2 | |
| BUG-50 | P2 | 4 | 4.1 | |

---

## 6. ĐIỀU KIỆN "XONG" VÀ GIỚI HẠN

- **Mục tiêu kế hoạch này đạt được bằng mã:** 0 P0, 0 P1, các P2 đóng hoặc có ADR chấp nhận.
- **`SHIP-READY` (điểm ≥ 95) không được hứa.** Một số mục cần vật liệu từ chủ dự án:

| Mục | Cần |
|---|---|
| U-01 | PDF sách gốc để so trực quan |
| U-02 | bản in thử đen trắng/CMYK và tiêu chí chấp nhận |
| U-03 | ảnh hero, chân dung, Figure 1.1 ở 300 DPI |
| U-07 | quyết định D-02…D-05, D-10 |

## 7. RỦI RO

| Rủi ro | Khả năng / Tác động | Giảm thiểu |
|---|---|---|
| Mất lịch sử tệp trước khi sao lưu | thấp / rất cao | Task 0.1 làm đầu tiên |
| Không phương án kiến trúc nào đạt đủ 6 tiêu chí | trung bình / rất cao | spike trước; cổng dừng ở 3.3 |
| Đổi kiến trúc làm vỡ mẫu trang đã đúng | cao / cao | ảnh tham chiếu + `run_all` sau từng khối |
| Bộ đếm phá cú pháp số tay hiện có | trung bình / trung bình | giữ đối số cũ; thử demo không sửa |
| Làm lại GAP bị coi là khôi phục `plan-003` | thấp / trung bình | mỗi GAP dẫn chuẩn gốc; viết mới; chủ dự án duyệt §3 |

---

## 8. SỔ LỖI BỔ SUNG (phát hiện ở Phase 1)

Không có trong `reviews_04`. Cấp mã theo luật 6. Tổng sau bổ sung: **57 mã** (P0 5 · P1 30 · P2 22).

| Mã | Mức | Mô tả và bằng chứng | Chuẩn | Có từ trước plan-003? | Phase đề xuất | Đạt khi |
|---|---|---|---|---|---|---|
| BUG-51 | P1 | `\WorkedExample`, `\StrategyBox` báo lỗi biên dịch khi đối số có đoạn văn mới (`Paragraph ended before…`). Ca `e21` | D07:112 (lời giải nhiều đoạn) | Có (đỏ trên cả hai bản) | 3 (cùng task 3.5) | `e21` xanh, đủ 4 mốc |
| BUG-52 | P2 | Tên dài trong Frontiers gây `Overfull \hbox` 8.6pt trên **bản trước plan-003**. Ca `e19`. Sẽ xuất hiện lại sau Phase 2 | D06:119 | Có (chỉ bản cũ) | 5 (task 5.7) | `e19` xanh |
| BUG-53 | P1 | Hình 1.13: ô (b) thiếu nhãn B; ô (c) thiếu nhãn C và nhãn R đặt xa vectơ R; ô (a) nhãn B/C dễ gán nhầm | D10 blueprint 3 | Có | 7 | biên bản 400% đạt |
| BUG-54 | P1 | Hình 1.34: cung 90°→120° (30°) ghi nhãn `120°`. **Sai nội dung vật lý** | D12:104; plan-001 Step 3.2 | Có | 7 | cung và số đo khớp nhau |
| BUG-55 | P1 | Sơ đồ tích vô hướng: nhãn A đặt cạnh đầu mút B | D11:88 | Có | 7 | mỗi nhãn gắn đúng vectơ |
| BUG-56 | P2 | Sơ đồ Summary S2, S3, S5: nhãn bị nét cắt; vectơ đơn vị đè thành phần cùng màu | plan-001 QG-3.1 | Có | 7 | biên bản 400% đạt |
| BUG-57 | P2 | Hình 1.2 (cung xoáy cắt vectơ trọng lực), 1.8 (vạch chia thò ra, chạm tay), 1.33 (la bàn, nhãn START đè) | plan-001 QG-3.1 | Có (hình 1.8 có tay từ plan-002) | 7 | biên bản 400% đạt |

| BUG-58 | P0 | `\StrategyBox[2]` dài hơn một trang **mất nội dung gần như im lặng** (0/20 mốc hiện trong vùng chữ; chỉ có `tcolorbox Warning`, không `Overfull \vbox`) | plan-001 QG-4.3 | Có (khối không đổi cấu trúc) | 3b (đã đóng) | 20/20 mốc |
| BUG-59 | P1 | `\SummaryRow` đơn lẻ, `\KeyTermsBlock`, `\PGThreeCol` có nội dung dài hơn một trang bị mất (5, 5 và 9 trên 20 mốc hiện được; có `Overfull \vbox`) | plan-001 QG-4.3 | Có | 3b (đã đóng) | đủ mốc, hoặc dừng bằng lỗi rõ ràng |

---

## 9. ĐIỀU CHỈNH SAU PHASE 1 — ĐÃ DUYỆT (ADR-012)

**Đã duyệt 2026-11-27.** Các đề nghị dưới đây thay thế nội dung tương ứng ở §0, §5 và cổng QG-2.

Phase 1 đo được kết quả trái với giả định khi lập kế hoạch.

| # | Giả định cũ | Số đo | Đề nghị |
|---|---|---|---|
| R-1 | BUG-05 do plan-003 gây ra và đóng ở Phase 2 | `w03` (quét 81 chiều cao) vẫn sinh trang trống trên **bản trước plan-003**. Hoàn tác chỉ làm mất triệu chứng trong demo | Chuyển BUG-05 sang **Phase 3**; Phase 6 task 6.6 giữ xanh. QG-2 chỉ yêu cầu `demo` xanh, `w03` được phép đỏ |
| R-2 | Sau hoàn tác, `type_audit` và các audit sạch (BUG-26 đóng) | Công cụ đã siết: bản cũ còn **1** mục (`vectors.sty` `ontsize{8.5}`) | BUG-26 chỉ đóng một phần ở Phase 2, đóng hẳn ở Phase 4 |
| R-3 | Cổng QG-2: bộ kiểm đỏ cho `e01, e03, e04, e07, e18` | Trên bản cũ còn đỏ: `e01 e02 e03 e04 e05 e06 e07 e08 e18 e19 e21 w03` và `type_audit` | QG-2 lấy **đúng tập này** làm tập đỏ được phép; mọi ca đỏ khác là hồi quy |
| R-4 | 50 mã | thêm BUG-51…57 | Duyệt phân phase ở §8 |

---

## 10. QUYẾT ĐỊNH VỀ BUG-58, 59 — ĐÃ CHỌN PHƯƠNG ÁN A (ADR-015)

BUG-58 và BUG-59 cùng loại với BUG-02…04 (mất nội dung) nhưng nằm ở bốn khối chưa task nào phụ trách. Chúng **chưa** được đưa vào `tests/cases.json` để không tự ý nới `baseline_red.json`.

| Phương án | Nội dung |
|---|---|
| A (đề xuất) | Làm **Phase 3b** trước Phase 4: Strategy 2 cột và `\PGThreeCol` ngắt trang được; `\SummaryRow`, `\KeyTermsBlock` (vốn là khối ngắn) dừng bằng lỗi rõ ràng khi quá dài |
| B | Gộp vào Phase 5 (thành phần sư phạm) |
| C | Ghi thành giới hạn đã biết |

---

## NHẬT KÝ THỰC HIỆN
### Phase 0 — 2026-11-27

| Task | Kết quả |
|---|---|
| 0.1 Sao lưu | `archive/2026-11-23_pre-plan-003/` (4 .sty), `archive/2026-11-27_with-plan-003/` (4 .sty + figures), `archive/2026-11-27_reference-outputs/` (PDF, log, tex của src, demos, examples). `archive/MANIFEST.txt`: 54 mục, `sha256sum -c` đạt |
| 0.2 Git | Chủ dự án đồng ý (ADR-011); kho cục bộ, không remote; commit gốc `3cd5da0` (182 tệp). `.gitattributes` `* -text` và `core.autocrlf=false` để giữ nguyên byte; 54/54 mục manifest khớp khi trích từ commit |
| 0.3 Quyết định | D-01, D-03, D-10 đã duyệt; ADR-001…011 đã ghi; 7 câu còn chờ |

**Cổng QG-0: ĐẠT.**
- Hash 4 tệp pre-plan-003 trong `archive/` khớp bảng §1.
- D-01, D-03, D-10 đã chốt.
- Kiểm thêm: dựng 4 test (XeLaTeX) chỉ từ `archive/`: 0 lỗi, 0 Overfull; 19/19 trang trùng ảnh PDF tham chiếu (60 dpi, ngưỡng 24/255).
- 29 tệp tham chiếu trùng từng byte với bản gốc lúc sao lưu.

**Giới hạn:** PDF demo trước `plan-003` đã bị ghi đè từ trước nên **không có** trong ảnh tham chiếu; chỉ 4 test có ảnh chuẩn. Phép so ảnh chưa làm với pdfLaTeX và LuaLaTeX.

**Chưa làm (đúng phạm vi):** `src/` chưa được hoàn tác; việc đó thuộc Phase 2, sau Phase 1.


### Phase 1 — 2026-11-27

| Task | Kết quả |
|---|---|
| 1.1 | `tests/edge/` 21 ca (20 ca cũ + `e21`), `tests/fixtures/` 3 fixture, danh mục `tests/cases.json`. Các ca dễ mất nội dung có mốc `MKxxx` |
| 1.2 | `tools/run_all.py`: XeLaTeX + LuaLaTeX (4 test thêm pdfLaTeX); từ chối ghi vào dự án; `--src` để kiểm bản khác; khoảng 1 phút |
| 1.3 | Phát hiện: `Overfull`, nội dung vượt vùng chữ, mất mốc, trang gần trống, chẵn/lẻ, bề rộng hộp, số phương trình, running head, `ef`, đối số sai. `api_audit` khớp nguyên tên; `type_audit` quét 4 tệp và `ontsize` |
| 1.4 | `reviews/checklists/figures.md`: 16 hình, **5 đạt / 11 không đạt** |

**Cổng QG-1: ĐẠT** trên mã hiện hành: 9/9 đích đỏ đúng lý do trên cả hai engine.

| Bản kiểm | Xanh / Đỏ (65 lượt) | Tập đỏ |
|---|---|---|
| `src/` (còn plan-003) | 29 / 36 | demo, e01–e08, e14, e18, e21, qg1, w01–w03, 3 audit |
| trước plan-003 (đối chứng âm) | 40 / 25 | e01–e08, e18, e19, e21, w03, type_audit |

**Đối chứng âm:** trên bản cũ, `w01` (BUG-12, 13), `w02` (BUG-18), `demo`, `qg1`, `token_audit`, `api_audit` chuyển xanh, nên các phép đo đó phân biệt được. `e14` cũng xanh trên bản cũ **chỉ vì** bản cũ không đặt dấu running head; đó không phải bằng chứng BUG-46 đã hết.

**Hai lỗi của chính bộ kiểm, đã sửa trong phase:** (1) `e03` ban đầu đỏ do fixture không biên dịch được mà cổng vẫn tính đạt → nay ca có lỗi `compile`/`harness` không được tính; (2) `w03` ban đầu xanh vì dải quét không đi qua ngưỡng trang → đã mở rộng.

**Độ bao phủ tự động:** 18/57 mã (01–05, 09, 12, 13, 18, 25, 26, 27, 29, 30, 34, 46, 51, 52). Các mã còn lại cần đo riêng hoặc duyệt mắt; bộ kiểm xanh **không** chứng minh chúng đã đóng. Một số mã chỉ được phủ một phần (09: chỉ qua cổng tương phản; 26: chỉ cỡ chữ và khoảng cách đứng; 27: chỉ test, demo, audit).

### Phase 2 — 2026-11-27

| Task | Kết quả |
|---|---|
| 2.1 | 4 `.sty` trong `src/` trùng từng byte với `archive/2026-11-23_pre-plan-003/`; tệp hình không đổi |
| 2.2 | `api_audit` (bản đã siết) PASS. Công cụ này chỉ kiểm **tên**, không kiểm giá trị ghi trong API |
| 2.3 | `examples/README.md` đánh dấu showcase không tương thích; giữ nguyên 2 tệp. Dựng thử với mã khôi phục: 18 lỗi |
| 2.4 | `plan-003`, `reviews_03` có dòng đầu "KHÔNG ĐƯỢC DUYỆT, không thực thi" |
| 2.5 | Bảng đo bên dưới |
| Thêm | Dựng lại `demos/demo_01*.pdf`: 0 lỗi, 0 Overfull, 12 trang. Bản có plan-003 còn trong `archive/` |

**Cổng QG-2 (theo ADR-012): ĐẠT.**
- `run_all --baseline tests/baseline_red.json`: 40 xanh / 25 đỏ; **0 hồi quy**, 0 mục mới xanh. Chuỗi lý do trùng hoàn toàn với lần chạy đối chứng ở Phase 1.
- 4 test và demo: 0 lỗi; `Overfull` bằng 0.
- So ảnh với PDF chuẩn (60 dpi, ngưỡng 24/255): **10 PDF / 49 trang** (pdfLaTeX, XeLaTeX, LuaLaTeX). 47 trang trùng; 19 trang XeLaTeX mà cổng yêu cầu đều trùng. 2 trang lệch (`qg_phase3_test.pdf` p2, p3, pdfLaTeX): PDF chuẩn dựng 04:09:02, **trước** hai lần sửa hình (`fig_1_13` 04:09:16; `fig_1_36/37` 04:10:44). Hoàn lại đúng hai sửa đổi đó trong scratchpad thì 0 trang lệch, nên khác biệt không do `.sty`.
- Duyệt mắt 12 trang demo ở 60 dpi: không trang trống, không vỡ bố cục nặng; phát hiện GAP-09.

#### Kết quả đo theo mã

| Mã | Kết quả | Số đo |
|---|---|---|
| 12, 13 | **ĐÓNG** | `w01` xanh (XeLaTeX, LuaLaTeX) |
| 14 | **ĐÓNG** | 2 vạch 1.49bp `#E03C1F`, rộng đúng cột chính (47.8–372.5bp); khớp ADR-009 |
| 17 | **ĐÓNG** | sans hiệu dụng bằng 100% cỡ danh nghĩa (9.5→9.46bp; 6.8→6.77bp) |
| 18 | **ĐÓNG** | `w02` xanh |
| 27 | **ĐÓNG** (trong phạm vi bộ kiểm) | test, demo, `token_audit`, `api_audit` xanh; các mục đỏ còn lại đều thuộc baseline |
| 28 | **ĐÓNG** | `src/` bằng bản trước plan-003 |
| 29 | **ĐÓNG** (tên) | `api_audit` PASS |
| 43 | **ĐÓNG** (trong phạm vi công cụ) | 48 khoảng cách được kiểm đều là bội 4.5; baseline mục lục 168.9 / 168.9 |
| 44 | **ĐÓNG** | lề 38/40/48/52 (ADR-010) |
| 05 | chưa đóng (chuyển Phase 3) | `demo` xanh; `w03` đỏ |
| 26 | một phần (Phase 4) | `type_audit` còn 1 mục: `vectors.sty:46` |
| 09 | một phần | ô số `#EEF1F4`; vẫn khác D03 `#CCCCCC`, chờ D-06 |
| 11 | một phần | hết rò; nhưng **cả 12 trang demo chỉ còn số trang, không có tên chương/mục** (GAP-01, 02) |
| 15 | một phần | hết viền bên; nhãn và câu hỏi vẫn hai dòng |
| 33 | một phần | viền 0.75bp đạt; tên chủ đề vẫn là serif |
| 35 | chưa đóng | ảnh chân dung 48.1/152.2bp (≈32% bề rộng hộp, ≈38% lòng hộp; đặc tả 42%) |
| 38 | một phần | màu token trở về giá trị trước plan-003; xanh Summary `#3B82B6` (C05) vẫn chưa có. Các mục khác của BUG-38 chưa đo lại |
| 40 | một phần | nét 1.8 / 2.1pt đạt; thiếu nhãn và đường gióng (chưa đo lại) |
| 42 | một phần, **một ý lệch hơn** | góc gạch 50° đạt; tiêu đề ví dụ 15.44bp (đặc tả ≈10pt) |
| 46 | **chưa xác định** | `e14` xanh chỉ vì không còn chữ trong head; phải đo lại sau task 6.2 |
| 52 | đỏ trở lại (đúng dự kiến) | `e19`: `Overfull` 8.6pt |

**Mã đóng ở Phase 2: 10** (12, 13, 14, 17, 18, 27, 28, 29, 43, 44).

#### GAP đã xác nhận bằng đo

| GAP | Số đo |
|---|---|
| 01, 02 | head 12 trang demo chỉ có số trang |
| 03 | tên chương 8.47bp; 0 vạch Part |
| 04 | `CHAPTER 1 / SUMMARY` một dòng |
| 05, 06 | không có `\SubsectionHead`, `\FigCaption` trong `src/` |
| 07 | chữ bài tập 10.96bp (đặc tả 8.5–9pt) |
| 08 | băng tiêu đề Strategy 16.0bp (đặc tả ≈20pt) |
| 09 | vạch ví dụ đơn độc ở demo p6 (duyệt mắt) |

**Chưa làm:** hình vẽ chưa soi lại 400% với nét mới (để ở QG-7); showcase chưa viết lại (Phase 8).

### Phase 3 — 2026-11-27

| Task | Kết quả |
|---|---|
| 3.1–3.3 | Spike trong scratchpad. B (`paracol` + `\twosided[pc]`) đạt 6/6 tiêu chí; A (`marginnote`) trượt tiêu chí 2 (2/12 mốc). Ghi ở ADR-014. D-08 ghi ở ADR-013 |
| 3.4 | `\PGRow`/`\BodyRow` dùng `paracol`; `PGFullWidth`, `\FullSpan` bỏ `minipage`; `oneside` theo ADR-013; BUG-05: chỉ cho ngắt trang **giữa** các hàng Summary |
| 3.5 | `\WorkedExample`: `multicols` chảy trái → phải, ngắt trang, nhãn `Continued` tự động theo **trang vật lý**, tiêu đề và vạch không bị bỏ lại (GAP-09), nhãn SOLUTION đi cùng bước đầu, nhận nhiều đoạn (BUG-51, cả `\StrategyBox`) |
| 3.6 | Bảng: `longtable` có lặp tiêu đề ở dòng chảy thường; từng hàng độc lập trong cột/hộp |
| 3.7 | Phần chữ `\ChapterOpenerKit` chảy sang trang sau |
| Tài liệu | API reference thêm phụ lục dòng chảy trang; `api_audit` PASS |
| Bộ kiểm | Thêm `e22`–`e25`, `w04` và 6 phép đo (`two_columns`, `continued`, `orphan_rule`, `main_flow`, `cream_all_but_last`, `running_heads`) |

**Cổng QG-3: ĐẠT.**
- `e01`–`e04`, `e07`, `e18` xanh trên XeLaTeX và LuaLaTeX; số mốc đủ (60/60 hàng bảng).
- Toàn bộ: **66 xanh / 9 đỏ của 75**, 0 hồi quy. Đã gỡ 16 mục khỏi `baseline_red.json`; còn được phép đỏ: `e05`, `e06`, `e08`, `e19`, `type_audit`.
- `e01`, `e03`, `e04`, `e07`, `e18`, `e22`–`e25` dựng thêm bằng pdfLaTeX: 9/9 đạt.
- Duyệt mắt các trang ca biên, demo và 9 cặp trang test so với ảnh chuẩn (ảnh thu nhỏ 45–75 dpi).
- Đối chứng âm: chạy trên bản trước plan-003, `demo`, `e03`, `e07`, `e17`, `e22`, `e23`, `w04` đều đỏ vì các phép đo mới. Riêng `two_columns` phải viết lại vì bản đầu không phân biệt được; bản viết lại đỏ trên mã cũ.

**Đóng ở Phase 3:** BUG-01, 02, 03, 04, 05, 16, 30, 51 và GAP-09.

**Hồi quy phát sinh trong phase, đã sửa trước khi commit:**
1. `paracol` làm rơi mọi mark của TeX: running head mất trên **mọi** trang. **Bộ kiểm không bắt được**; phát hiện khi so mắt trang 3 của test 1 với ảnh chuẩn. Sửa bằng sổ mark theo trang vật lý trong `.aux`; thêm `e24`.
2. Nhãn `Continued` dựa trên số trang in nên hiện nhầm khi số trang lặp lại (tái hiện bằng `e25`: nhãn ở trang 1, 2, 4, 5 thay vì 4, 5). Sửa sang trang vật lý.
3. Lỗi trung gian: `array` không nhận macro làm mô tả cột; vạch trong `longtable` giãn hết trang và chặn ngắt trang; nhãn SOLUTION trơ trọi ở đáy cột (cần `\clubpenalty` và `\needspace{11\baselineskip}`, đo trên `w04`).

**Gap thêm:** GAP-10 — nền kem Summary chỉ có ở trang đầu sau hoàn tác (`e17`); đã sửa trong 3.4.

**Thay đổi nhìn thấy trên đầu ra cũ (chủ đích):** lời giải ví dụ chảy hai cột; đoạn chính cạnh hình lề giờ canh **đỉnh** (trước canh theo đáy hình); danh sách LEARNING GOALS căn trái (D03:84).

**Giới hạn còn lại:**
- `\PGRow` trong hộp hoặc lồng trong hàng khác: lùi về `minipage`, không ngắt trang.
- Bảng trong cột `paracol`/`multicols`: **không** lặp hàng tiêu đề.
- Ví dụ trong hộp hoặc trong hàng hai cột: một cột.
- `oneside` mới được đo trên `\PGRow`; mở chương và nhãn `Continued` ở `oneside` chưa có ca riêng.
- `Continued` và running head cần biên dịch 2 lần.
- `\needspace{11}` được chọn từ một dạng ví dụ trong `w04`, không bảo đảm cho mọi độ dài đề.
- Còn mất nội dung ở 4 khối khác: BUG-58, 59.

### Phase 3b — 2026-11-27

| Việc | Kết quả |
|---|---|
| Ca kiểm viết trước | `e26`–`e29`: **đỏ trên mã cuối Phase 3**. `e30` (Caution, TYU, Strategy 1 cột, Frontiers với nội dung dài): xanh sẵn, không lỗi. `w05` (90 khối ngắn quét qua đáy trang): rào chắn hồi quy, xanh sẵn |
| BUG-58 | `\StrategyBox[2]`: tách hai cột song song theo trang. `e26`: 24/24 mốc |
| BUG-59 | `\PGThreeCol`: tách ba cột song song (`e27`: 45/45 mốc, đúng làn). `\SummaryRow`, `\KeyTermsBlock`: lỗi gói nêu tên lệnh (`e28`, `e29`) |
| Bộ kiểm | thêm 6 ca và 2 phép đo (`columns`, `clear_error`) |

**Kết quả cổng:** **78 xanh / 9 đỏ của 87** (XeLaTeX, LuaLaTeX; pdfLaTeX cho 4 test), 0 hồi quy; tập đỏ không đổi (`e05`, `e06`, `e08`, `e19`, `type_audit`). `e26`–`e30`, `w05` dựng thêm bằng pdfLaTeX: 6/6 đạt.

**Không đổi bố cục thường:** demo và 4 test (XeLaTeX, 31 trang, 80 dpi, ngưỡng 24/255) trùng hoàn toàn với bản dựng từ mã commit cuối Phase 3: **0 trang khác**.

**Hai lỗi fixture đã sửa trong lúc làm (`w05`):** trang chỉ có chữ "filler" bị tính là gần trống; khoảng đệm quét 623–641pt tự chiếm hết một trang.

**Đóng:** BUG-58, BUG-59.

**Giới hạn:** hai khối tách được không tách khi nằm trong hộp hoặc trong cột `\PGRow`; mỗi lát chừa một dòng trống ở đáy; hộp tách ra không có chữ báo "tiếp theo"; `w05` chỉ quét một dạng nội dung cho mỗi khối. "Không còn mất nội dung" chỉ đúng cho **các khối và dạng nội dung đã có ca kiểm**.

### Phase 4 — 2026-11-27

| Task | Kết quả |
|---|---|
| 4.1 Token tập trung (BUG-50, BUG-26) | 34 token mới (leading, 6 độ dày nét, đệm, ô số chương, thông số hình); 6 màu hình chuyển về `tokens.sty`. Công cụ mới `tools/literal_audit.py`: **99 chỗ vi phạm trên mã trước phase, 0 sau phase**; đã đưa vào `run_all` |
| 4.2 Quy ước tên, metadata (BUG-49) | 4 gói ghi phiên bản `2026/11/27 v1.1`; sửa ghi chú engine; API liệt kê 32 lệnh công khai không tiền tố được giữ tương thích và quy ước `PT/PG/PC`. Kiểu cột `Z` không còn rò ra ngoài bảng |
| 4.3 Thiết lập toàn cục (BUG-48) | Tuỳ chọn `nobodydefaults`, `nopagestyle`, `nomathsizes`; API liệt kê phần luôn áp dụng. Tuỳ chọn sai tên gây lỗi; tuỳ chọn nạp muộn gây cảnh báo (kiểm thủ công, chưa có ca tự động) |
| Bộ kiểm | thêm `e31`–`e34`, `tools/compare_pdfs.py` (so chữ, nét vẽ tới 0.02bp và ảnh 80 dpi; tự thử: bắt được một nét lệch 0.1pt) |

**Cổng QG-4: ĐẠT.**
- `type_audit` PASS trên cả 4 tệp; `token_audit`, `literal_audit`, `api_audit` PASS.
- **Đầu ra không đổi** so với bản dựng từ commit cuối Phase 3b: `compare_pdfs`: 84 PDF, 843 trang, **0 khác biệt** (XeLaTeX, LuaLaTeX; pdfLaTeX cho 4 test). Phép so gồm mọi PDF có trong bản mốc; ca mới `e31`–`e34` không có mốc.
- Được phép đỏ còn lại trong baseline: `e05`, `e06`, `e08`, `e19` (Phase 5).

**Đóng:** BUG-26, 48, 49, 50.

**Phát hiện và sửa trong phase:** `e34` (ghi đè token ở phần khai báo) cho thấy kích thước ô số chương và `\DeclareMathSizes` chỉ đọc token **một lần lúc nạp gói**; đã chuyển sang đọc lúc dùng.

**Giới hạn:**
- `\PTMargin*` vẫn đọc lúc nạp gói (ghi trong API).
- Tệp hình `.tikz` còn giá trị viết cứng; thuộc Phase 7.
- Khoảng cách dọc vẫn là số viết trực tiếp theo lưới 4.5pt (`type_audit` kiểm bội số); tỷ lệ cột và các đệm tính toán nội bộ không đưa vào token.
- `literal_audit` dò theo mẫu: một cách viết giá trị mới ngoài các mẫu đã liệt kê sẽ không bị bắt.
- Ca ghi đè token đo 5 độ dày nét và bề rộng ô số, không đo từng token một.

### Phase 5 — 2026-11-27

D-04 chốt "giữ 31%" (ADR-016).

| Task | Kết quả |
|---|---|
| 5.1 TYU (BUG-15) | Câu hỏi bắt đầu trên cùng dòng nhãn; chỉ hai vạch ngang |
| 5.2 Đánh số (BUG-25) | 6 bộ đếm theo chương, `\PTSetChapter`; đối số trống = tự đánh, số gõ tay giữ nguyên; `\ref`, `\cref`, `hyperref` trả đúng (`e35`, `e08`). Thử thêm bằng tay: lớp `report` (reset theo `\chapter`), bảng trong cột `paracol`, số tay không kết thúc bằng chữ số |
| 5.3, 5.4 Bảng (BUG-23, 41) | Tiêu đề `Table X.Y` + tên; hàng đầu 20pt; sans 8.5pt; đệm ngang 8pt, đệm dọc khoảng 7pt; vạch 0.6 / đáy 1.0pt; “Note:” tự đậm |
| 5.5 Strategy (BUG-33, 34, GAP-08) | Tên chủ đề sans thường; số cột ngoài {1,2} báo lỗi gói; `[2]` trong cột hẹp cảnh báo và dựng một cột; thanh tiêu đề đo 20pt |
| 5.6 Example (BUG-42) | Tiêu đề 10pt; “Continued” đậm nghiêng; đo lại: vạch trên 1.2pt, đáy 0.75pt, cột phải bắt đầu ở 51.5% bề rộng (48.5 + 3); góc gạch đơn vị trong khoảng 45–60° với `km`, `km/h`, `min` |
| 5.7 Frontiers (BUG-35, 52) | Ảnh 42% phần trong, tỷ lệ 3:4; tên 10.5pt; thân 8.6pt; tên có từ dài tự thu cỡ (`e19`) |
| 5.8 Tiểu mục (GAP-05) | `\PTSubsection`, sans đậm 11.2pt |

**Bộ kiểm:** thêm `e35`–`e37` (chạy đỏ trước khi sửa). Toàn bộ: **102 xanh, 0 đỏ**, gồm 4 kiểm toán. `tests/baseline_red.json` giờ rỗng. Trong lúc làm, tôi sửa kỳ vọng sai của chính các test mới ở 3 chỗ: nhãn bảng khi không có số chương là “Table 1”; ô đầu bảng dài tự xuống dòng nên test đo chiều cao dùng tiêu đề một dòng; phần trong của sidebar phải trừ cả viền và `boxsep`.

**Cổng QG-5:** các dòng K trong reviews_04 §II.2 ở trạng thái PASS hoặc ADR-DELTA (K03, K08, K09: ADR-004/005; K02: ADR-009; K26: ADR-016). Mức kiểm không đồng đều: các dòng của Phase 5 được đo bằng `e35`–`e37` và phép đo drawings; các dòng đã đóng ở Phase 2–3 dựa vào bộ kiểm đang xanh, không đo lại riêng; đã xem bằng mắt `e37`, các trang demo 4–9 và một tài liệu thử tạm. Đây là tự kiểm của tác tử viết mã, chưa phải thẩm định độc lập.

**Đóng:** BUG-15, 23, 25, 33, 34, 35, 41, 42, 52; GAP-05, GAP-08.

**Giới hạn:**
- `\cancelunit` giữ góc 50° theo D07 nên nét gạch có độ dài cố định ở giữa: với đơn vị dài (`km/h`, `m/s`) nó **không phủ hết** đơn vị.
- Số tự động tiếp nối số gõ tay theo các chữ số cuối; trộn hai kiểu trong một chương có thể tạo số trùng.
- Nếu đã gọi `\PTSetChapter` thì số đó được ưu tiên hơn `\chapter` về sau.
- Thanh tiêu đề lặp lại của bảng chỉ có ở chế độ `longtable` (như Phase 3); tiêu đề `Table X.Y` không lặp ở trang sau.
- Lỗi “số cột” mới được kiểm với giá trị 3; đối số không phải số vẫn gây lỗi TeX thô.

### Phase 6 — 2026-11-27

Quyết định: D-02 (ADR-017), D-06 (ADR-018), nâng giới hạn màu 26 → 29 (ADR-019), bộ chia cột cho ví dụ (ADR-020).

| Task | Kết quả |
|---|---|
| 6.1 Hai kiểu trang (BUG-10) | `PTspecial` cho mở chương, trang đầu mục lục, mọi trang Summary |
| 6.2 Running head (BUG-11, 46; GAP-01, 02) | Số trang và tên cùng ở mép ngoài; `\SectionHead`, mở chương, nhóm bài tập tự đặt dấu; mục lục xoá dấu khi kết thúc; `\PTRunningHead`, `\PTChapterLabel`; tên dài thu nhỏ còn một dòng |
| 6.3 Mở chương (BUG-06–09, 39) | Hero tràn lề; `\ChapterOpenerKit[tên]...`; trang lẻ Goals trái; ô số ở mép ngoài, số không đậm, hơi thấp; dòng dẫn, bullet tròn, hai kẻ ngang, kẻ dọc |
| 6.4, 6.5 Mục lục (BUG-21, 22; GAP-03) | `PTBriefContents`; khối tiền đề; màu accent và mực riêng; vạch Part 1.2pt; hai cột cùng đường bắt đầu; bỏ dòng "Page vi" |
| 6.6 Summary (GAP-04) | Tiêu đề hai tầng, kẻ 1.0pt, `\PTEquation`; quét 16 mức đầy trang (`e42`) |
| 6.7 Cuối chương (BUG-24, 37; GAP-07) | Key Terms hai tiểu cột, hộp không viền; tiêu đề đáp án và `?` 18pt; dòng dẫn MasteringPhysics; đề bài canh đều, 8.8pt danh nghĩa |
| 6.8 Sắc độ (BUG-38) | Thêm `PTTocAccent`, `PTTocInk`, `PTVecSummary`; kẻ cột mục lục `#CBD5E1`; ba hình Summary dùng xanh mới |

**Lỗi mới, đã sửa trong phase:**

| Mã | Mức | Nội dung | Phát hiện bằng | Sửa |
|---|---|---|---|---|
| BUG-60 | P1 | Cột ví dụ tràn xuống chân trang, chữ đè nhãn "Continued" | chương mẫu; `e43` | ADR-020 |
| BUG-61 | P1 | Vạch đóng ví dụ đứng một mình ở trang sau | chương mẫu; `e43` (5/40 vị trí) | ADR-020 |
| BUG-62 | P2 | Dòng ở cột chính của `\PGRow` tràn ra khe cột 13.8pt | chương mẫu; `e44` | cột 0 có `emergencystretch` |
| BUG-63 | P2 | Tiêu đề nhóm bài tập đứng lẻ cuối cột (`needspace` đo theo trang) | chương mẫu `qg6` (`e44` không dựng lại được) | dành chỗ bằng stretch + penalty; `clubpenalty` |

BUG-60 và 62 cho **cùng con số** với nguồn Phase 5 (8.55pt, 13.77pt), tức là có từ trước Phase 6. BUG-61, 63 có trong cùng đoạn mã cũ.

**Bộ kiểm:** thêm `e38`–`e44` và `qg6` (chương mẫu 14 trang, `tests/sample_chapter.tex`). **118 xanh, 0 đỏ**; baseline rỗng.
Thay đổi ở chính bộ kiểm: số trang nằm cùng đường cơ sở với dòng bản quyền được tính là chân trang; giới hạn `token_audit` 29 màu (ADR-019). Ba phép đo được thêm **sau khi duyệt mắt** vì bộ kiểm đầu bỏ lọt: số chương nằm ngoài ô ở trang chẵn, dấu mục lục rò sang trang sau, cột đáp án lệch hộp Key Terms. Thêm phép đo thẳng hàng hai cột ví dụ.

**Cổng QG-6:** đã xem bằng mắt cả trang lẻ và chẵn của mở chương, mục lục, thân bài, Summary, cuối chương; chương mẫu 14 trang không còn tiêu đề lẻ, đáy ba cột trên các trang đầy lệch không quá ba dòng (đóng U-06). Đây là tự kiểm của tác tử viết mã, chưa phải thẩm định độc lập.

**Đóng:** BUG-06–11, 21, 22, 24, 37, 38, 39, 46, 60–63; GAP-01–04, 07; U-06.

**Giới hạn và khác biệt còn lại:**
- Thay đổi cách gọi: `ChapterSummary`, mục lục và mở chương **tự bắt đầu trang mới**. Mở chương không có tên chương sẽ cảnh báo.
- Kẻ dưới running head dùng một màu `PTRule` cho cả sách; D02 ghi `#CBD5E1` và D12 ghi `#94A3B8`.
- Brief Contents được dựng theo cách hiểu "hai cột"; D01 chỉ mô tả "lưới đa cột/nhiều cụm".
- Tên chạy quá dài bị thu nhỏ, có thể rất khó đọc; nên truyền tên ngắn cho `\SectionHead`.
- `\PTEquation` chỉ cho phương trình một dòng.
- Ví dụ: hai dòng dưới cột luôn được chừa; đoạn cuối ngắn có thể chỉ nằm ở cột trái do quy tắc dòng mồ côi.
- Cỡ chữ serif ghi theo trị danh nghĩa; EB Garamond được nhân 1.1 (ADR-002).

### Phase 7 — 2026-11-27

Quyết định: D-05 (ADR-021, cung Spin nét liền), D-09 (ADR-022, chỉ số ≥ 6pt).

| Task | Kết quả |
|---|---|
| 7.1 (BUG-19) | 1.12(b) và 1.14: mỗi vectơ có tung độ riêng; 1.14 có hàng hình `A − B = A + (−B)` |
| 7.2 (BUG-20) | 1.8: đoạn chú thích `#0077B6`, hai đường gióng thẳng 0.5pt, hai mũi chấm tròn 1pt xuất phát từ đoạn chữ |
| 7.3 (BUG-36) | **Gốc rễ:** các tệp hình không quá rộng; ký tự xuống dòng sau `\end{tikzpicture}` thêm khoảng 2.2pt. Thêm `%`; `\FigIn` giờ cảnh báo khi co |
| 7.4 (BUG-40) | 1.2 theo D05: đủ nhãn, đường gióng, nhãn (b); bóng 16mm. Độ dày vectơ theo bộ chung D10 (1.8 / 2.1pt) |
| 7.5 (GAP-06) | `\PTFigCaption`, nối bộ đếm hình |
| BUG-53–57 | Xem `reviews/checklists/figures.md`, lần soi thứ hai |

**Bộ kiểm:** thêm `e45` (16 hình) và `e46` (chú thích, cảnh báo co hình), cả hai chạy đỏ trước khi sửa. **122 xanh, 0 đỏ**; baseline rỗng. Ba chỗ của chính bộ dò được sửa trong lúc dựng, vì bỏ lọt lỗi đã biết: nhãn góc bị tách thành hai mảnh hoặc dính dấu vectơ (bỏ lọt BUG-54), và chữ có mũi tên vectơ không được nhận ra.

**Cổng QG-7:** biên bản đủ 16 hình ở 400%, **16 đạt** (đóng U-04); nhãn ≥ 7pt, chỉ số theo ADR-022. Bộ dò không thấy nét cắt nét và nhãn gắn nhầm; lần soi đầu bằng mắt, **sau khi `e45` đã xanh**, còn tìm ra ba lỗi (1.13 hai chỗ, 1.8 một chỗ) và một nhãn thiếu ở S2. Người soi là tác tử dựng hình, soi trên màn hình, chưa in.

**Đóng:** BUG-19, 20, 36, 40, 53–57; GAP-06; U-04.

**Khác biệt còn lại:**
- D05 ghi vectơ Figure 1.2 dày 1.3pt; plan-004 7.4 yêu cầu theo D10 nên dùng bộ chung. D04 ghi cung Spin nét đứt (không áp dụng, ADR-021).
- Bàn tay ở 1.8 vẫn là khối phẳng đơn giản; màu tay dùng `PTRuleLight` thay cho `#E2E8F0`.
- Chữ giải thích trong 1.8 và 1.14 là tiếng Anh mẫu do tác tử viết. Số liệu vectơ ở 1.34–1.38 là minh hoạ, cần đối chiếu đề bài.
- Chiều cao 1.2, 1.8, 1.14 tăng, có thể làm dịch ngắt trang trong tài liệu đang dùng.
- Ghi chú màu trong demo phần G còn ghi mã màu cũ (dọn ở Phase 8).

### Phase 8 (task 8.1–8.4) — 2026-11-27

Quyết định: D-07 (ADR-023).

| Task | Kết quả |
|---|---|
| 8.1 pdfLaTeX (BUG-31) | Tài liệu tiếng Việt: đúng **một** lỗi (trước đó 12 lỗi ở ca thử). `allowpdftex` dựng được tài liệu không dấu dùng đủ thành phần (`e48`). Bốn test tiếng Anh cũ nay khai báo tuỳ chọn này |
| 8.2 Tài liệu (BUG-45) | API viết lại thành một bản v1.1 thống nhất, bảng màu và token sinh từ nguồn; `api/README.md` mới; sửa chữ cũ trong demo; đánh dấu lỗi thời cho `PHASE5_AUDIT_REPORT.md`, `reviews_02`, `reviews_03` |
| 8.3 Showcase (BUG-32) | Viết mới `examples/example-002…` (13 trang) trên API v1.1; bỏ tuyên bố "100%", tên tác giả và nhà xuất bản hư cấu; số trang mục lục và thuật ngữ lấy bằng `\pageref`. Bản cũ chuyển vào `archive/2026-11-27_with-plan-003/showcase/` |
| 8.4 Duyệt mắt | Đã xem mọi trang của showcase (13), demo (17) và chương mẫu (14) trên XeLaTeX và LuaLaTeX: 88 lượt trang, ở độ phân giải đủ để thấy lỗi bố cục, không phải soi 400%. Đóng phần LuaLaTeX của U-08 |

**Lỗi mới, đã sửa:**

| Mã | Mức | Nội dung | Bằng chứng | Sửa |
|---|---|---|---|---|
| BUG-64 | **P0** | Khối không ngắt được đứng sau `\PGRow` **chạy xuống ngoài trang** thay vì sang trang mới | Showcase tràn 76.9pt. Quét: với đệm là khối thường 0/24 vị trí lỗi, với `\PGRow` 8/24; `e50` trước khi sửa: 18 lần `Overfull \vbox` | `\penalty0` sau `\end{paracol}`; `e50` xanh |

BUG-64 có từ Phase 3 (ADR-014) và **đi qua mọi cổng của Phase 3–7**: không ca nào đặt khối không ngắt được ngay sau một hàng ở đáy trang. Đây là lý do không coi bộ kiểm xanh là bằng chứng không còn lỗi P0.

**Bộ kiểm:** thêm loại engine `pdf`, các ca `e47`–`e50` và `show`. **129 xanh, 0 đỏ** (ghi ở cuối phase); baseline rỗng.

**Sổ lỗi:** BUG-01…64 đều có dòng đóng. BUG-47 được xử lý bằng bộ kiểm ở Phase 1 nhưng đến nay mới ghi dòng đóng.

**Đóng:** BUG-31, 32, 45, 47, 64.

**Cổng QG-8: CHƯA KẾT LUẬN.**
- Đạt: `run_all` xanh toàn bộ.
- "0 P0, 0 P1": theo sổ lỗi của chính kế hoạch thì không còn mã mở, nhưng đây là **tự đánh giá** của tác tử viết mã. Cần task 8.5 do người hoặc phiên khác thực hiện.

**Việc còn cần chủ dự án (không đóng được bằng mã):** U-01 (PDF sách gốc), U-02 (in thử), U-03 (ảnh 300 DPI).

**Rủi ro cần cân nhắc trước khi phát hành:** mặc định của gói in dòng `Copyright © 2026 Pearson Education. All rights reserved.` và dòng dẫn có địa chỉ `pearson.com.au` (theo đặc tả D12). Nếu sản phẩm không phải của Pearson, đổi bằng `\renewcommand{\PTCopyrightLine}` và `\PTProblemsLead` như showcase đã làm, hoặc cho phép đổi mặc định.

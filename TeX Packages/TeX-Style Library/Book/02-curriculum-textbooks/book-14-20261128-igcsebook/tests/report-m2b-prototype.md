# M2-B, bước 1: thử cơ chế attribute cho đường lề

- **Ngày:** 2026-11-28. **Môi trường:** TeX Live 2025, LuaHBTeX, class `igcsebook` (M2-A).
- **Kết luận bước thử:** **đạt.** Dùng LuaTeX attribute + `pre_shipout_filter`. **Không cần phương án `.aux`.**
- Mã thử nằm ở thư mục tạm, không đưa vào dự án. Module được viết sau đó: xem mục 8.

## 1. Cách thử

- Hai attribute: `igmcov` (1 = core, 2 = extended) và `igmblock` (mốc khối).
- Ở `pre_shipout_filter`, duyệt đệ quy hộp trang, tính toạ độ từng nút, ghi mọi hộp ngang có glyph.
- Đối chiếu toạ độ tính được với toạ độ trích từ PDF (PyMuPDF).

## 2. Kết quả theo checklist

| Ca | Giá trị coverage | Ghi chú |
|---|---|---|
| Đoạn văn, `core` lồng trong `extended` | Đúng | Khôi phục đúng sau khi ra khỏi môi trường |
| `tabular` | Đúng | |
| TikZ có node chữ | Đúng | Toạ độ khớp; chỉ thử phép tịnh tiến |
| `tcolorbox` ngắt trang | Đúng ở cả hai mảnh | Dòng sang trang sau giữ đúng giá trị |
| `tasks` trong hộp | Đúng | |
| **Đổi coverage giữa hai câu trong hộp, trọn trang và ngắt trang (Q3)** | **Đúng** | |
| Hộp lồng hộp | Đúng | |
| Hộp trong `minipage` | Đúng | |
| Float khai báo trong `extended` | Đúng: giữ `extended` dù trôi lên đầu trang | Đoạn đường lề sẽ đổi màu theo nơi float **đứng**, với màu của nơi **khai báo** |
| Trang chỉ có vật đặt tuyệt đối (overlay của người dùng) | **Mang coverage** | Xem mục 4 |

### Toạ độ

- **Chiều dọc:** baseline tính từ cây node trùng PDF ở mọi dòng đem so (29 dòng ở lượt thử thứ hai, trong đó có dòng trong `tcolorbox`, `tasks`, TikZ).
- **Chiều ngang:** 4 ô `tabular` lệch 5.98bp (đúng bằng `\tabcolsep`, do cách mã thử cộng glue). Đường lề chỉ dùng toạ độ dọc.
- **Một lượt:** xoá `.aux`, so lượt 1 với lượt 2: chỉ khác một dòng là node `remember picture` (LaTeX vốn cần 2 lượt cho loại này). Mọi toạ độ còn lại giống hệt.

## 3. Đỉnh và đáy ngoài của khối (Q2)

Đỉnh và đáy hộp **không đọc được trực tiếp** từ các dòng chữ: khung do pgf vẽ. Hai cách khai báo đã thử, đều được:

| Loại khối | Cách khai báo | Sai lệch so với PDF |
|---|---|---|
| `tcolorbox`, mọi mảnh | `underlay`: hai node rỗng tại `frame.north west` và `frame.south west`, mỗi node chứa `\hbox attr` | **0.00bp** ở 4 khung đem so (hộp trọn, mảnh đầu, mảnh cuối, hộp ngoài của cặp lồng) |
| Hình, vạch, bảng không có khung `tcolorbox` | Bọc nội dung trong `\hbox attr` (lấy chiều cao và chiều sâu của hộp) | Vạch: 0.00. TikZ: 0.2bp, bằng nửa nét vẽ |

Lưu ý: số đưa vào `\hbox attr` phải là **số hiệu** của attribute (`luatexbase.attributes.igmblock`), không phải thanh ghi do `\newattribute` tạo (nếu dùng thanh ghi sẽ báo `Bad register code`).

## 4. Việc module phải xử lý

| # | Phát hiện | Cách xử lý | Đã thử |
|---|---|---|---|
| F1 | Đầu trang, tab số trang mang coverage của thân bài | `\unsetattribute` bên trong `\IgmPageOverlay` (sửa `igm-layout.sty` của M2-A) | Đạt: giá trị về 0 |
| F2 | Chú thích chân trang mang coverage, sẽ bị tính như nội dung | `\unsetattribute` trong `\@makefntext` | Đạt: giá trị về 0 |
| F3 | Vật đặt tuyệt đối do người dùng vẽ vẫn mang coverage | Cung cấp lệnh loại trừ và ghi giới hạn | Chưa thử |
| F4 | Chỉ số trên, tử số, mẫu số là hộp con có baseline riêng | Mỗi dòng đoạn văn tính **một** lần (hlist loại "line"), không đi tiếp vào trong; ô bảng, node TikZ xử lý riêng | Chưa thử |
| F5 | Tiêu đề hộp mang coverage lúc **mở** hộp. Nếu câu đầu là `extended` thì sẽ bị tách đoạn ngay dưới tiêu đề | Đề xuất: đỉnh hộp và tiêu đề **nhận coverage của dòng nội dung đầu tiên**. Mốc khối cũng không dùng attribute của chính nó để chọn màu | Chưa thử |

## 5. Chiều cao chữ hoa

Đọc được từ font đang nạp. `\fontcharht\font`\``H` (TeX) và `font.getfont(..).characters[72].height` (Lua) cho cùng kết quả:

| Vai trò | Cỡ (bp) | Cao chữ hoa, profile substitute (bp) |
|---|---|---|
| sec | 16 | 11.02 |
| ex-num | 9.5 | 6.58 |
| ex-body | 9.5 | 6.29 |
| body | 10 | 6.62 |
| ex-label | 12 | 8.27 |
| sa-title | 14 | 9.70 |
| we-title | 14 | 9.67 |

So với giá trị suy ra từ mẫu (S1): chữ 9.5 ≈ 6.5 (khớp trong 0.2); DIN 16 ≈ 11.5 (profile substitute thấp hơn khoảng 0.5). Cả hai nằm trong dung sai chữ ±1.5bp.

## 6. Chưa thử

- Nội dung xoay hoặc co giãn (ma trận PDF): toạ độ từ cây node nhiều khả năng sai; phải khai báo khối bọc ngoài.
- `multicols`, `longtable`, hai khối đặt cạnh nhau có coverage khác nhau trên cùng độ cao.
- Đổi coverage giữa dòng (trong cùng một đoạn).
- Phần vẽ đường chấm, gộp đoạn, và mọi dung sai Q4: thuộc bước viết module.
- Hộp assessment thật chưa tồn tại (M4); phép thử dùng `tcolorbox` mô phỏng.

## 7. Thiết kế đề xuất cho module

1. `igm-coverage.sty`: attribute, môi trường `extended` / `core`, mặc định theo chương, khoá `tcolorbox` để khai báo khối, lệnh bọc khối cho hình, xử lý F1, F2.
2. `igm-coverage.lua`: duyệt hộp trang; lập danh sách (đỉnh mực, đáy mực, coverage); áp công thức Q1; gộp; vẽ ở lề theo parity.
3. Chỉ pagestyle `igmmain` và `igmchapopen` kích hoạt.

## 8. Kết quả module (sau khi duyệt, 2026-11-28)

*Mục 1–7 là kết quả bước thử, giữ nguyên làm nhật ký.*

- **Đã viết:** `igm-coverage.sty`, `igm-coverage.lua`, `tests/test-m2-coverage.tex`, `tests/expected/m2b.json`, `tests/run_m2b.py`; thêm dòng nạp trong class. Token: bỏ `rule/colour-gap` (Q1), thêm `rule/ink-inset`.
- **Nghiệm thu:** `run_m2b.py` 51/51; tâm chấm lệch tối đa 0.01bp so với vị trí tính độc lập (baseline và khung lấy từ PDF, chiều cao chữ hoa do TeX báo). M1 40/40, M2-A 90/90, lint SSOT đạt.
- **F1:** xử lý bằng một hook chạy trước `igm/furniture`; **không phải sửa `igm-layout.sty`**.
- **F2, F3, F4, F5:** đã làm và có ca test (chú thích chân trang, `\IgmNoCoverage`, phân số và chỉ số trên, tiêu đề hộp).
- **Thử nhanh ngoài bộ test** (không có kiểm tự động): hộp lồng, float, `links=true` cùng `draft`.
- **Sửa khi chạy test:** nạp Lua bằng `kpse.find_file` (chỉ cần `TEXINPUTS`); lệnh vẽ đặt ở **đầu** hộp trang (đặt cuối thì trang có hộp ngắt bị lệch cả đường lề).

**Quy tắc đoạn rất ngắn (quyết định khi viết, khác blueprint):** một câu một dòng cho khoảng cách hai tâm ≈ 2.4bp, nhỏ hơn một chấm. Nếu bỏ qua thì câu đó mất màu, nên module vẽ **một chấm** giữa dòng và chỉ ghi vào log, không phát cảnh báo (blueprint ghi "phát cảnh báo").

**Interface Snapshot:** môi trường `core`, `extended`; `\IgmSetCoverage`, `\IgmNoCoverage`, `\IgmBlockBox`, `\IgmBlockMark`, `\IgmCoverageEnd`; khoá `tcolorbox` `igm block`; attribute `igmcoverageattr`, `igmblockattr`; option `marginrule`.

**Cách dùng cần nhớ:**
- Hình **không có chữ** và không bọc `\IgmBlockBox` thì đường lề không tính đến.
- Hộp thiếu khoá `igm block` thì mép hộp không được tính.
- `\IgmCoverageEnd` phải gọi ngay sau nội dung cuối chương; lệnh chương của M3 sẽ phải gọi nó. Lệnh không tự chạy ở cuối tài liệu.

**Giới hạn còn lại:** chưa thử `multicols`, `longtable`, nội dung xoay hoặc co giãn; hai khối khác màu cạnh nhau chỉ có cảnh báo, không có ca test; đổi coverage giữa dòng thì cả dòng lấy màu của chữ đầu tiên. Chưa đối chiếu màu và số đoạn với trang mẫu (cần trang dựng lại, thuộc M7).

# Bộ Prompt Mẫu cho AI trên Máy Cục bộ

Sao chép nguyên mẫu prompt bên dưới, thay phần trong dấu `<...>` rồi gửi cho AI trên máy tính của bạn.

---

## 1. Prompt kéo repo về một thư mục chỉ định

```text
Hãy kéo repository https://github.com/ducquanghuy51-art/TeX-Docs-v2.git về thư mục <ĐƯỜNG_DẪN_THƯ_MỤC_CỦA_TÔI> (ví dụ: D:\Projects hoặc ~/Projects).
- Nếu thư mục chưa có repo: clone nhánh `main` vào đó.
- Nếu đã có repo: kiểm tra `git status`, sau đó chuyển sang nhánh `main` và chạy `git pull origin main`.
- Báo lại đường dẫn đầy đủ, commit HEAD hiện tại (8 ký tự) và xác nhận hai thư mục `TeX Packages/TeX-Compute Library` và `TeX Packages/TeX-Style Library` đều tồn tại.
```

---

## 2. Prompt đồng bộ các gói vào `~/.fasttex/packages/`

```text
Tại thư mục gốc repo TeX-Docs-v2 (<ĐƯỜNG_DẪN_REPO>), hãy build và đồng bộ toàn bộ gói TeX-Compute Library và TeX-Style Library vào `~/.fasttex/packages/`:
1. Kiểm tra `node --version` và `l3build --version` (yêu cầu Node.js + TeX Live).
2. Chạy `node scripts/sync-packages.mjs --build` (script sẽ tự kiểm tra hậu đồng bộ và báo lỗi ngay nếu thiếu tệp cốt lõi).
3. Báo lại số gói/tệp đã đồng bộ và xác nhận đủ `tsbook.cls`, `tsstyle-cornell.sty`, `tccore.sty`, `fastfunc.sty` trong `~/.fasttex/packages/`.
Lưu ý: không sửa trực tiếp các tệp trong `TeX Editor/builtin_packages/`.
```

---

## 3. Prompt soạn tài liệu theo bộ hướng dẫn `plan-013` (tiết kiệm token)

```text
Hãy soạn tài liệu LaTeX mới tại <ĐƯỜNG_DẪN_TỆP.tex> theo yêu cầu:
- Loại tài liệu: <chọn từ bảng Loại tài liệu bên dưới>
- Style mong muốn: <chọn từ bảng 15 Style bên dưới, hoặc để "tự chọn">
- Gói tính toán (`compute=`): <ví dụ func, geo, hoặc "tự chọn nếu có tính toán/vẽ hình">
- Tùy chọn thêm: lang=vi, paper=<a4|b5>, mode=<screen|print>, color=<color|gray|dark>, solutions=<inline|chapter-end|book-end|hide|teacher>
- Chủ đề & nội dung: <chọn từ bảng Chủ đề gợi ý hoặc ghi ngắn gọn chủ đề, số câu/bài, phần cần tính toán/vẽ hình>

QUY TẮC BẮT BUỘC (tiết kiệm token & đảm bảo chính xác):
1. Đọc `docs/ai-guides/INDEX.md` trước, sau đó mở đúng các tệp cần dùng:
   - `tex-style-core.md` (khi dùng `tsbook`)
   - `tex-compute-core.md` + đúng thẻ `compute/<pkg>.md` (nếu có tính toán/vẽ hình)
   - `recipes/<mẫu>.tex` hoặc `style-catalog.md` (nếu cần đổi style)
2. TUYỆT ĐỐI KHÔNG đọc mã nguồn `.dtx`, `.toml`, `testfiles/` hay tài liệu khác ngoài `docs/ai-guides/`.
3. Nếu tài liệu có đồ thị/hình học/sơ đồ: BẮT BUỘC dùng gói `TeX-Compute` (`compute={func|geo|...}`); CẤM tự vẽ bằng `\begin{picture}` hoặc `\qbezier` tay.
4. Dùng lớp `tsbook` và biên dịch 2 lượt bằng wrapper 1 lệnh từ thư mục gốc repo:
   `node scripts/ts-compile.mjs <ĐƯỜNG_DẪN_TỆP.tex>`
   (Nếu báo thiếu `tsbook.cls` hoặc `tsstyle-*.sty`, chạy `node scripts/sync-packages.mjs --build` trước.)
5. Báo cáo cuối tách rõ 2 mục:
   - (a) Biên dịch: exit code, số trang PDF, danh sách gói/style đã nạp.
   - (b) Kiểm tra toán học & đồ thị: xác nhận đồ thị/kết quả được sinh từ gói `fast*` nào (hoặc kiểm tra trực quan PDF nếu có viewer/pdftoppm).
```

---

## Bảng chọn nhanh (chỉ cần copy vào Prompt 3)

### A. Loại tài liệu (kèm khuôn mẫu sẵn có)
| Loại tài liệu | Khuôn mẫu (`docs/ai-guides/recipes/`) | Style gợi ý mặc định |
| :--- | :--- | :--- |
| Sách giáo khoa / bài giảng phổ thông | `coursebook.tex` | `math-coursebook` |
| Đề thi THPT Việt Nam (3 phần + phiếu trả lời) | `exam-vn.tex` | `highschool-vn` |
| Đề & chuyên đề Olympic (tách gợi ý / lời giải) | `olympiad.tex` | `olympiad-contest` |
| Sổ tay ghi chú Cornell (cột gợi ý + lưới chấm) | `cornell.tex` | `cornell` |
| Sách hướng dẫn lời giải (thang điểm + QR/link) | `solution-qr.tex` | `solution-manual` |
| Giáo trình Toán / Vật lý đại học | *(dùng `coursebook.tex` rồi đổi style)* | `calculus-modern` / `physics-university` |

### B. Danh sách 15 Style (`style=<tên>`)
| Nhóm | Style | Đặc trưng ngắn gọn |
| :--- | :--- | :--- |
| **Phổ thông** | `math-coursebook` | Sách giáo khoa Toán hiện đại, có lề ghi chú, khung bo tròn |
| | `math-lower-secondary` | Toán THCS thân thiện, dễ đọc, có lưới/không gian làm bài |
| | `math-topics` | Sách chuyên đề Toán, màu nhấn theo chương |
| | `further-pure` | Toán nâng cao (chương trình quốc tế), lề rộng |
| | `pure-mathematics` | Toán thuần túy, trình bày lý thuyết chặt chẽ |
| | `highschool-vn` | Chuẩn đề thi THPT Việt Nam (A4, font Latin Modern) |
| | `solution-manual` | Sách giải bài tập chi tiết, font sans hiện đại, thang điểm |
| | `physics-diploma` | Vật lý phổ thông / IB, có khung thí nghiệm |
| **Đại học** | `calculus-modern` | Giải tích hiện đại, lề ghi chú bất đối xứng, thanh màu cạnh |
| | `calculus-classic` | Giải tích cổ điển, font Pagella sang trọng |
| | `physics-university` | Vật lý đại học, tiêu đề chương `split-hero` |
| **Olympic** | `olympiad-contest` | Đề thi Olympic gọn gàng, tách gợi ý & lời giải |
| | `olympiad-topic` | Chuyên đề bồi dưỡng học sinh giỏi Olympic |
| **Ghi chú & Chung** | `cornell` | Bố cục chia đôi kiểu Cornell + lưới chấm ghi chép |
| | `plain` | Tối giản, sạch sẽ, phù hợp bản nháp hoặc kiểm thử nhanh |

### C. Gợi ý chủ đề cơ bản (copy nhanh 1 dòng)
| Chủ đề | Gói tính toán (`compute=`) | Style gợi ý | Nội dung gợi ý ngắn |
| :--- | :--- | :--- | :--- |
| **Hàm số bậc hai / khảo sát hàm** | `compute={func}` | `math-coursebook` | Lý thuyết đỉnh, cực trị, vẽ đồ thị + 3 bài tập có lời giải |
| **Đạo hàm, tiếp tuyến & tích phân** | `compute={func}` | `calculus-modern` | Định lý, 2 ví dụ tính đạo hàm/tích phân, 4 bài tập tự luyện |
| **Hình học tam giác & tọa độ phẳng** | `compute={geo}` | `math-lower-secondary` | Công thức diện tích, vẽ tam giác minh họa + 3 bài tập |
| **Hệ phương trình & ma trận** | `compute={linalg}` | `further-pure` | Giải hệ bằng Gauss/Cramer, ví dụ minh họa + 4 bài tập |
| **Xác suất (bốc bi, cây xác suất)** | `compute={prob}` | `math-topics` | Công thức xác suất, sơ đồ cây/bình + 3 bài toán thực tế |
| **Thống kê mô tả (trung bình, độ lệch chuẩn)** | `compute={stat}` | `math-coursebook` | Mẫu số liệu, tính trung bình/phương sai + biểu đồ |
| **Dãy số & cấp số cộng/nhân** | `compute={seq}` | `math-topics` | Công thức số hạng tổng quát, tính tổng + 3 bài tập |
| **Tập hợp & khoảng/đoạn số thực** | `compute={set}` | `math-lower-secondary` | Hợp/giao/hiệu, biểu diễn trên trục số + 4 câu hỏi |
| **Lượng giác trong tam giác** | `compute={trig}` | `math-coursebook` | Định lý sin/cos, giải tam giác + 3 bài tập ứng dụng |
| **Đề thi thử Toán THPT 15–45 phút** | `compute={func,geo}` | `highschool-vn` | 4 câu Phần I, 2 câu Phần II, 2 câu Phần III + phiếu trả lời |
| **Chuyên đề BĐT / Số học Olympic** | *(không cần)* | `olympiad-topic` | 3 định lý nền tảng, 5 bài tập có `BookHint` & `BookSolution` |
| **Ghi chú ôn thi 1 chương** | *(tùy chọn)* | `cornell` | Tóm tắt công thức cột trái, ví dụ cột phải, ô ghi chép lưới chấm |

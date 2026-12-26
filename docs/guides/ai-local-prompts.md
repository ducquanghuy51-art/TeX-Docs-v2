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
Tại thư mục gốc repo TeX-Docs-v2 (<ĐƯỜNG_DẪN_REPO>), hãy đồng bộ toàn bộ gói TeX-Compute Library và TeX-Style Library vào `~/.fasttex/packages/`:
1. Kiểm tra `node --version` (yêu cầu Node.js).
2. Chạy `node scripts/sync-packages.mjs --dry-run` để xem trước danh sách tệp.
3. Nếu không có lỗi/trùng lặp, chạy `node scripts/sync-packages.mjs` để đồng bộ thật (hoặc `.\scripts\sync-packages.ps1` trên Windows PowerShell).
4. Báo lại tổng số gói và tệp đã đồng bộ vào `~/.fasttex/packages/`.
Lưu ý: không sửa trực tiếp các tệp trong `TeX Editor/builtin_packages/`.
```

---

## 3. Prompt soạn tài liệu theo bộ hướng dẫn `plan-013` (tiết kiệm token)

```text
Hãy soạn tài liệu LaTeX mới tại <ĐƯỜNG_DẪN_TỆP.tex> theo yêu cầu:
- Loại tài liệu: <giáo trình / đề thi THPT / chuyên đề Olympic / ghi chú Cornell / sách lời giải>
- Style mong muốn: <tên style hoặc để AI tự chọn>
- Nội dung: <mô tả ngắn chủ đề, số câu/bài, phần cần tính toán/vẽ hình>

QUY TẮC BẮT BUỘC (tiết kiệm token):
1. Chỉ đọc `docs/ai-guides/INDEX.md` trước, sau đó chỉ mở đúng 1–2 tệp cần dùng trong `docs/ai-guides/` (`tex-style-core.md`, `tex-compute-core.md`, `compute/<pkg>.md`, `style-catalog.md`, hoặc khung mẫu `recipes/*.tex`).
2. TUYỆT ĐỐI KHÔNG đọc mã nguồn `.dtx`, `.toml`, `testfiles/` hay tài liệu khác ngoài `docs/ai-guides/`.
3. Dùng lớp `tsbook`, bắt buộc biên dịch 2 lượt bằng `lualatex` (`lualatex <tệp>.tex` × 2).
4. Sau khi viết xong, kiểm tra và báo lại: đường dẫn tệp `.tex`, danh sách gói đã dùng và kết quả biên dịch (nếu có `lualatex` trên máy).
```

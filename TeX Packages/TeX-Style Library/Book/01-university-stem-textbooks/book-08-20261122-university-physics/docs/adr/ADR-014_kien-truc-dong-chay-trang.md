# ADR-014 — Kiến trúc dòng chảy trang (plan-004 task 3.3)

- **Trạng thái:** ĐÃ CHỌN theo quy trình đã duyệt (plan-004 task 3.1–3.3); không phải quyết định thiết kế thị giác.
- **Ngày:** 2026-11-27

## Quyết định
Dùng **phương án B**: gói `paracol` (bản 1.37, 2025/07/14) với `	wosided[pc]` cho hàng hai cột (`\PGRow`, `\BodyRow`) và phần chữ của `\ChapterOpenerKit`.

## Số đo spike (scratchpad)
| Tiêu chí (task 3.2) | B: paracol | A: lề bằng marginnote |
|---|---|---|
| 1. Cột đúng bên sau ngắt trang | đạt (XeLaTeX, LuaLaTeX; pdfLaTeX kiểm ca ngắt trang) | chưa đo (đã trượt tiêu chí 2) |
| 2. Nội dung dài, đủ 100% | đạt: 15/15 và 16/16 mốc, 0 `Overfull box`; `tcolorbox` breakable tách đúng trong cột | **trượt: 2/12 mốc** |
| 3. Full-width thẳng hai mép | đạt: 47.82–543.47 (lẻ), 51.81–547.45 (chẵn) | chưa đo |
| 4. Tỷ lệ 65.5/3.5/31 | đạt (lấy từ token) | – |
| 5. oneside | đạt (không gọi `	wosided`) | – |
| 6. hyperref, cleveref, book | đạt: 18/18 mốc | – |

Chỉ `	wosided[c]` thì cột đổi bên nhưng lề trang chẵn lệch 4bp; cần cả `p`.
Phương án C (giữ minipage, báo lỗi khi vượt trang) không được dùng.

## Ràng buộc phát hiện
- `longtable` **không chạy** trong `paracol` (`longtable not in 1-column mode`). Bảng dài dùng `longtable` ở dòng chảy một cột (lặp hàng tiêu đề); trong cột `paracol`, `multicols` hoặc hộp thì dựng từng hàng độc lập (ngắt trang được, **không** lặp tiêu đề).
- `paracol` không dùng được trong hộp; khi đó `\PGRow` lùi về cặp minipage cũ (không ngắt trang).

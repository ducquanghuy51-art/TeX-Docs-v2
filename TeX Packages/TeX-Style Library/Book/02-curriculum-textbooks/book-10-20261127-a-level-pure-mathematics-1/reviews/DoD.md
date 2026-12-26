# Báo cáo Definition of Done (plan-001, IV.2)

Ngày 2026-11-27. Cấu hình: LuaHBTeX 1.22 (TeX Live 2025), `fonts=free`.
Lệnh: `bash tests/py/run_all.sh` trên thư mục `build/` sạch.

## Kết luận

**Chưa đạt Definition of Done.** Điều kiện 5 (so pixel 13 trang demo) **không đạt**. Điều kiện 3 và 4 **không đo được theo đúng định nghĩa của plan**. Chín điều kiện còn lại đạt.

| # | Điều kiện | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | 7 milestone; mỗi `test-m*.tex` biên dịch 0 lỗi | ĐẠT | 10 tệp .tex biên dịch, không lỗi, không Overfull/Underfull |
| 2 | `apm-demo.tex` 13 trang, ≥ 2 lượt, 0 Overfull | ĐẠT | `.toc` giống nhau ở lượt 2 và 3 |
| 3 | ≥ 98% mục `[EXACT]` trong `spec.json` đạt dung sai | KHÔNG ĐO ĐƯỢC | Script đo theo phần tử trên trang, không chấm từng token. `spec.json` có 412 token (347 EXACT) |
| 4 | ≥ 95% mục `[ESTIMATED]` trong ± 1,5 bp | KHÔNG ĐO ĐƯỢC | Như trên (62 token ESTIMATED; gồm cả hệ số font và đệm không có số đo mẫu) |
| 5 | Pixel khác < 5% **mỗi** trang demo | **KHÔNG ĐẠT** | 11/13 trang dưới 5%; trang 11 và 12 chưa đạt (bảng dưới) |
| 6 | `[HYPOTHESIS]` đang dùng có mặc định trong ADR.md và cảnh báo `draft` | ĐẠT | [ADR.md](ADR.md); `APM-W14` nổ đúng một lần khi `draft` |
| 7 | 21 chuỗi CAL ± 1,5% | ĐẠT | 21/21 |
| 8 | 4 tổ hợp `print/screen × bleed/nobleed` | ĐẠT | test tích hợp: khổ giấy, số trang, mực COL-04 |
| 9 | Font nhúng, không Type 3, không Helvetica | ĐẠT | `pdffonts` trên demo |
| 10 | Thứ tự nạp II.2.a; không fancyhdr/tocloft/sidenotes | ĐẠT | nạp thử gây `APM-E07`; khác biệt tuỳ chọn gói ghi ở M1-notes (thêm `babel`, `graphicx`, `etoolbox`) |
| 11 | Không còn `[CONFLICT]` mở; AUD-01…05 đóng | ĐẠT | test M2 (AUD-01, 03, 05), M4 (AUD-02), M3 (AUD-04) |
| 12 | Interface Snapshot M7 và ADR.md cập nhật | ĐẠT | [README.md](README.md), [ADR.md](ADR.md) |

## Điều kiện 5: so pixel từng trang

144 dpi, kênh màu lệch > 48 tính là khác, bỏ dải dòng bản quyền ở đáy mẫu. Trang mẫu còn watermark "Review Copy". Trang 4 dùng ảnh nền trích tạm từ mẫu vào `build/`.

| Trang demo | Số trang | Trước khi chỉnh | Hiện tại | Ghi chú |
|---|---|---|---|---|
| 1–3 | iii–v | 3,01 / 2,79 / 2,43% | không đổi | dữ liệu mẫu |
| 4 | 1 | 3,62% | 3,62% | dữ liệu mẫu |
| 5 | 2 | 5,43% | 4,59% | dời ghi chú; vẫn thiếu phần lớn văn xuôi dưới hộp Prerequisite |
| 6 | 3 | 9,55% | 4,19% | ép chữ một câu, thêm ghi chú TIP (chữ thay thế) |
| 7 | 4 | 11,14% | 2,53% | chỉnh tay khoảng quanh phân số |
| 8 | 5 | 7,02% | 2,73% | chỉnh tay; hai chỗ chừa trống 44 và 51 bp thay cho chữ bị lược |
| 9 | 6 | 4,53% | 3,69% | thêm hai hình và hai ghi chú |
| 10 | 7 | 5,00% | 3,44% | chỉnh tay; **chừa trống 281,5 bp** thay cho phần suy dẫn bị lược |
| 11 | 30 | **5,04%** | **5,04%** | chữ thay thế; chữ bảng giả (GAP-01) |
| 12 | 31 | **7,11%** | **5,43%** | chỉnh tay khoảng dọc; chữ thay thế ngắn hơn mẫu |
| 13 | 32 | 2,62% | 2,62% | chữ thay thế |

### Cách đọc các số "Hiện tại"

- Mức giảm đến chủ yếu từ **chỉnh tay trong `tests/apm-demo.tex`**, đo theo từng trang mẫu. Nó **không chứng minh lớp tự dàn đúng** khi gặp nội dung khác.
- Chỗ chừa trống chỉ đưa phần phía dưới về đúng vị trí. Vùng trống không giống mẫu; trang vẫn dưới 5% vì chỉ số này ít phạt chữ bị thiếu.
- Lớp chỉ thêm ba móc chỉnh tay: `\apmfirstbase`, `\apmsolskip`, `\apmanswer[thêm]`. Không dùng thì kết quả như cũ.
- Không làm quy tắc tự động cho khoảng quanh phân số: số đo trên mẫu cho cùng một tình huống dao động (thêm 1,7 đến 6 bp).
- Câu ở Explore 1.1: trên mẫu, chính dòng này bị ép chữ (khoảng trắng 1,75 bp, đa số dòng khác 2,5 bp). Demo ép tương tự bằng `LetterSpace`.

Nguyên nhân còn lại ở trang 11 và 12: chữ trong demo là chữ thay thế. Tôi không chỉnh thêm để ép số xuống dưới ngưỡng.

Chỉ số này **cũng không chứng minh độ trung thực** ở trang đạt ngưỡng: trang nhiều khoảng trắng dễ dưới 5% dù chữ khác. Bằng chứng mạnh hơn là các phép đo toạ độ ở từng milestone.

Để so đúng, cần toàn văn các trang nội dung và cuối chương do người có quyền dùng nội dung cung cấp, rồi đo lại và chỉnh tay lại (các số chỉnh hiện tại gắn với nội dung demo hiện tại).

## Số phép đo theo milestone

| Bước | Kết quả |
|---|---|
| M1 hiệu chuẩn font | 21/21 |
| M2 khổ trang, header, tab | 1843/1843 |
| M3 trang mở chương | 87/87 |
| M4 toán, hình | 46/46 |
| M5 hộp | 292/292 |
| M6 bài tập, checklist | 377/377 |
| M7 mục lục | 540/540 |
| M7 tích hợp | 64/64 |
| M7 demo | 66/68 (2 phép trượt là so pixel, trang 11 và 12) |
| M7 SSOT | đạt |

Dung sai và những đại lượng **chỉ ghi nhận** (không chấm) được nêu trong ghi chú từng milestone.

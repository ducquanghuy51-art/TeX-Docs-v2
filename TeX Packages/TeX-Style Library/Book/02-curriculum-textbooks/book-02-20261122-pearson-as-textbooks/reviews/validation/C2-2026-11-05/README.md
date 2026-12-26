# C2 — Phân cấp nhãn

Hoàn thành ngày 05/11/2026. [Quy chuẩn và API](../../BADGE-ROLES.md).

## Thay đổi

- Tách ba lệnh vai trò tại `cp-badges`: cấu trúc, thông tin phụ, phân loại câu hỏi. Các tên lệnh cũ tiếp tục nhận cùng đối số.
- Nhãn cấu trúc giữ nền đặc; nhãn phụ chuyển sang nền rất nhạt, chữ đậm nhỏ hơn, góc nhỏ và viền nhẹ. Huy hiệu câu hỏi thu gọn từ chiều cao 4,8 xuống 4,2 mm, chiều rộng tối thiểu từ 6,5 xuống 5,5 mm, nét từ 0,8 xuống 0,5 pt.
- Các nơi gọi trong chapter/example/exercise/review và kiểu overlay chuyển sang tên vai trò; thông số và vai trò chữ nằm trong core. Gói đơn tệp dựng lại từ mô-đun.
- Không thay nội dung sách, cơ chế đếm câu hoặc phân biệt riêng từng loại callout của C4. Không đổi tên và cấu trúc ví dụ của C5.

## Xác nhận

| Hạng mục | Kết quả |
|---|---|
| Components / pagination / typography | 11 / 20 / 1 trang, ổn định sau 3 lượt sạch |
| Bộ thử C1 | 6 trang; căn dòng tiếp, ngắt chủ động, ca sát đáy, nhãn và tên ngắn mục lục tiếp tục đạt |
| Bộ nhãn mới | 1 trang; đủ ba vai trò, P/E/E/P, tên cũ và màu tím tùy chọn; có tích hợp vào câu hỏi, Watch out, Links, Challenge |
| Mẫu chính | 11 trang; một lượt dùng lại tham chiếu đã ổn định |
| Chữ thực trong PDF | Cấu trúc 10,9589 điểm PDF; nhãn phụ/huy hiệu 8,7671 điểm PDF, đúng quy đổi từ 11/8,8 TeX pt |
| Tương phản chữ nhãn phụ | Xanh 5,63:1, nâu 8,27:1, tím 7,28:1 trên nền tương ứng |
| Nhật ký | Không Overfull ở ba bộ hồi quy cũ hoặc bộ nhãn mới; giữ Underfull context 1024, hai cảnh báo unicode-math/mathtools và bốn Overfull mục lục S06 của bộ C1 |

Đã xem bản màu/xám của trang nhãn, trang 2 mẫu chính và bản xám trang 9: nhãn phụ nhẹ hơn rõ ràng; huy hiệu không chạm số câu; cả ba vai trò còn nhận ra khi bỏ màu. Ảnh các trang 8–9 mẫu chính cũng được lưu. Không suy rộng thành nghiệm thu bản in thật hoặc mọi màu tùy chọn.

Các vấn đề Q02–Q04 và S01–S06 vẫn theo các bước tương ứng; Q01 của C1 tiếp tục đạt trên bộ thử. Các hồ sơ C1/B6/A4 không bị ghi đè. `before.pdf` giữ mẫu chính trước C2.

## Tệp và chạy lại

- `label-checks.json`: đo cỡ chữ từ PDF, tương phản và số trang.
- `heading-checks.json`: kiểm tra hồi quy C1.
- `build-result.json`, `sample-build.json`: biên dịch ổn định và chẩn đoán cuối.
- `labels-color.png`, `labels-gray.png`: ảnh mẫu nhãn 144 dpi; `sample-page-*.png`: ảnh tích hợp.

`python tests/visual/build.py --out validation/C2-2026-11-05 --documents components pagination typography section-headings labels`

`python validation/C2-2026-11-05/update-sample.py`

`python validation/C2-2026-11-05/check-labels.py`

`python validation/C2-2026-11-05/check-headings.py`

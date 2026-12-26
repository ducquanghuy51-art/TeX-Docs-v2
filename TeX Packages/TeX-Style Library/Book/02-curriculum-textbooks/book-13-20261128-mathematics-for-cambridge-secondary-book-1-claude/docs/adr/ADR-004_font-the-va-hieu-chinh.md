# ADR-004: Font thế và cách hiệu chỉnh

- **Ngày:** 2026-11-29
- **Trạng thái:** Chấp nhận ngày 2026-11-29 (cổng M3). Người dùng chọn **"Alfa cho tab"**.

## Bối cảnh
Trang mẫu là ảnh raster, không có font gốc. Chỉ dùng font có giấy phép tự do trong TeX Live (OFL, Apache, GFL, GPL, LPPL; theo `tlmgr info`).

## Cách chọn
- Mỗi kiểu chữ được dựng bằng LuaLaTeX rồi đo **cùng một cách** với trang gốc.
- Cỡ khớp theo chiều cao glyph đầu; độ giãn ngang khớp theo bề rộng. Times không giãn.
- Ứng viên được chấm theo: số mẫu trong ngưỡng bề rộng, độ giống hình chữ (IoU) và độ đậm nét so với đối chứng Times–Times (`tests/scripts/survey_fonts.py`).

## Số liệu khảo sát

| Vai trò | Font | Giống (IoU) | Trong ngưỡng | Độ đậm gốc/thế (1,00 = bằng) |
|---|---|---|---|---|
| Times | TeX Gyre Termes | 0,554 | 14/14 | 1,00 (đối chứng) |
| Slab đậm | Roboto Slab Bold | 0,673 | 18/18 | 1,18 (thế **nhạt** hơn) |
| Slab thường | Roboto Slab | 0,530 | 2/2 | chưa tính riêng ở bảng này |
| Sans rất đậm | Libre Franklin ExtraBold | 0,655 | 11/13 | 1,09 |
| Sans thường | Libre Franklin | thấp hơn Heros | 6/7 | |
| Sans đậm | Libre Franklin Bold | 0,685 | 5/5 | |
| Sans hẹp (bảng) | Roboto Condensed | 0,539 | 4/4 | |
| Sans bo tròn | QT VAGA Round Bold | 0,727 | 2/2 | 1,16 |
| Viết tay | Comic Neue | không đo | không đo | chọn bằng mắt |

## Quyết định
1. **Slab đậm:** Alfa Slab One **chỉ cho chữ trắng trên tab** (`toc-tab`, `boxtab`; mặt chữ `slab-black`). Mọi kiểu slab đậm khác, kể cả `extab`, giữ Roboto Slab Bold. Tab chạy của chương (`runch`) giữ Roboto Slab thường vì Alfa không có độ đậm này. Khi khớp lại, `toc-tab` là 19,88U giãn 0,992 và `boxtab` là 30,35U giãn 0,999.
2. **Sans thường:** Libre Franklin. TeX Gyre Heros có IoU và số mẫu trong ngưỡng cao hơn (7/7), nhưng Libre Franklin giống dáng và độ đậm hơn khi phóng to.
3. **Sans rất đậm:** Libre Franklin ExtraBold. Bản Black khớp độ đậm hơn (1,00) nhưng chỉ 10/13 mẫu trong ngưỡng.
4. **Viết tay:** Comic Neue (chọn bằng mắt); QT Handwriting quá mảnh.

Mục 2 và 4 được chấp nhận theo mặc định: người dùng được báo rằng không phản hồi nghĩa là đồng ý.

## Hệ quả
- Hệ số nằm trong `src/def/mcs-fontprofile-free.def`; đổi font chỉ sửa file này.
- Một trang có thể dùng hai dáng slab (Alfa trên tab, Roboto ở tiêu đề). Đây là đánh đổi để tab gần bản gốc.
- Ba mẫu vượt ngưỡng A6 là ngoại lệ có ghi nhận (`tests/fixtures/type-exceptions.json`); người dùng đã được báo và chưa bác.
- `runch-num` và `hand` chưa có số đo khớp.
- Cổng M3 đã qua: các mốc sau được phép bắt đầu.

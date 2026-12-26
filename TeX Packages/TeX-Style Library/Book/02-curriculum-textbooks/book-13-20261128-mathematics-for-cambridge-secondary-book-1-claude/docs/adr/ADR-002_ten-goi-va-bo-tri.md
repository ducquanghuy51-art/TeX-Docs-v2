# ADR-002: Tên gói `mcs` và bố trí mã nguồn

- **Ngày:** 2026-11-29
- **Trạng thái:** Chấp nhận (theo plan-001, quyết định D1, D4, D5)

## Bối cảnh
`Book/AI_PROJECT_STRUCTURE_GUIDE.md` (nằm ở thư mục cha của dự án) quy định tiền tố gói `<pkg>`, entry point trong `src/`, module trong `src/modules/`, token và dữ liệu trong `src/def/`.

## Quyết định
- `<pkg>` là `mcs`; entry point là `src/mcs.cls`.
- Module: `src/modules/mcs-<chuc-nang>.sty`.
- Token màu, số đo và hồ sơ font: `src/def/mcs-*.def`.
- Font chỉ đi qua hồ sơ font, để thay font gốc không phải sửa module.

## Hệ quả
Đề xuất cũ đặt `mcs-tokens.sty` trong `src/modules/` (và tên `mcsbook`) không còn hiệu lực. Mục 15 của `design/master-spec.md` đã được cập nhật.

#!/usr/bin/env python3
"""gen_header.py -- sinh ART-H1, ART-H2, ART-HL (5 tông x R/V) -> out/*.pdf

ADR-03/18: chỉ yêu cầu tương đương thị giác. Hoạ tiết là lưới dây dựng bằng
toán (headermesh.py); nền là lưới tông thưa (tonegrids.py, tỉ lệ tint của màu
gốc), hiệu chỉnh một lần theo bản render mẫu. KHÔNG dùng lại ảnh của mẫu.
Theo quan sát mẫu: mọi header là cửa sổ cắt từ MỘT bức vẽ, lệch ngang theo
(loại, tông, mặt). Tông nền hai mặt xấp xỉ gương nhau (mỗi mặt một lưới
riêng); hoạ tiết không lật. Khác mô tả "lật gương" ở 3B §9.3.
"""
import artlib
import headermesh
from tonegrids import GRIDS

TONES = {"olive": "COL12", "teal": "COL08", "purple": "COL09",
         "orange": "COL10", "crimson": "COL11"}

# nền đặt thấp hơn tông đo được vì nét lưới cộng thêm độ đậm
BACKGROUND_SCALE = 0.91
# hệ số đậm chung cho mọi lớp nét (so mắt thường với mẫu)
LINE_STRENGTH = 0.84
# độ lệch ngang (bp) của cửa sổ trên bức vẽ chung, đo trên mẫu:
# (loại, nhóm tông, mặt); "chapter" = teal, purple, orange, crimson
SHIFT = {
    ("H1", "olive", "R"): 0.0, ("H1", "olive", "V"): 69.0,
    ("H1", "chapter", "R"): 0.0, ("H1", "chapter", "V"): 37.0,
    ("H2", "olive", "R"): 0.0, ("H2", "olive", "V"): 69.0,
    ("H2", "chapter", "R"): 36.0, ("H2", "chapter", "V"): 37.0,
}
# header thấp: cùng bức vẽ, bề ngang giữ nguyên nhưng NÉN DỌC rồi kéo lên
# (đo trên mẫu: dải gân -> đáy vòng 70 bp ở header cao, 49 bp ở header thấp)
LOW_SCALE_Y = 0.70
LOW_DROP = 26.7
LOW_BOOST = 0.85


def window(layers, dx, dy=0.0, scale_y=1.0, strength=1.0):
    """Biến đổi bức vẽ: nén dọc, rồi đưa cửa sổ (dx, dy) về gốc của asset."""
    return [([[(x - dx, y * scale_y - dy) for x, y in c] for c in curves],
             boost * strength, width)
            for curves, boost, width in layers]


def build(path, grid, base, w, h, layers):
    bg = [[t * BACKGROUND_SCALE for t in row] for row in grid]
    drawing = chr(10).join(
        artlib.stroke_curves(curves, bg, base, w, h, width, boost * LINE_STRENGTH)
        for curves, boost, width in layers)
    artlib.write_pdf(path, w, h, artlib.mesh_shading(bg, base, w, h), drawing)


def main():
    width = artlib.token("art.header.w")
    h1 = artlib.token("art.h1.h")
    h2 = artlib.token("art.h2.h")
    hl_w, hl_h = artlib.token("art.hl.w"), artlib.token("art.hl.h")
    # ART-HL phủ lên header thấp recto nên cắt đúng chỗ đó để liền nét
    hl_dx = artlib.token("art.hl.x") - artlib.token("art.header.x.recto")
    hl_dy = artlib.token("art.hl.y") - artlib.token("art.header.y")
    mesh = headermesh.build()
    count = 0
    for tone, colour in TONES.items():
        base = artlib.cmyk(colour)
        group = tone if tone == "olive" else "chapter"
        for side in ("R", "V"):
            for kind, h, fit in (
                    ("H1", h1, (0.0, 1.0, 1.0)),
                    ("H2", h2, (LOW_DROP, LOW_SCALE_Y, LOW_BOOST))):
                g = GRIDS[kind, group, side]
                build(artlib.OUT / f"igc-{kind}-{tone}-{side}.pdf", g, base,
                      width, h, window(mesh, SHIFT[kind, group, side], *fit))
                count += 1
            dx = SHIFT["H2", group, "R"]
            g = [[artlib.interp(GRIDS["H2", group, "R"],
                               (hl_dx + hl_w * i / 8) / width, j / 4)
                  for i in range(9)] for j in range(5)]
            build(artlib.OUT / f"igc-HL-{tone}-{side}.pdf", g, base, hl_w, hl_h,
                  window(mesh, dx + hl_dx, LOW_DROP + hl_dy,
                         LOW_SCALE_Y, LOW_BOOST))
            count += 1
    print(f"gen_header.py: {count} PDF -> {artlib.OUT}")


if __name__ == "__main__":
    main()

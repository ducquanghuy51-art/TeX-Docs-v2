#!/usr/bin/env python3
"""gen_corner.py -- sinh ART-C (82 x 43 bp) -> out/igc-C-<màu>.pdf

Một hình gốc cho mặt VERSO (mép ngoài bên trái); mặt recto do LaTeX lật gương.
Ảnh góc trong mẫu đổi tông theo màu đường kẻ chân trang, nên sinh theo
COL12 (frontmatter) và COL02..COL07 (Unit 1..6).
"""
import math

import artlib

COLOURS = ["COL12"] + [f"COL{n:02d}" for n in range(2, 8)]
# lưới tông: trái (mép ngoài) -> phải (trắng); đo từ bản render mẫu
GRID_C = [
    [0.26, 0.24, 0.26, 0.22, 0.20, 0.16, 0.10, 0.04, 0.0],
    [0.26, 0.24, 0.24, 0.18, 0.16, 0.14, 0.10, 0.02, 0.0],
    [0.24, 0.22, 0.20, 0.14, 0.10, 0.12, 0.08, 0.02, 0.0],
]


def curves(w, h):
    out = []
    # các cung tròn đồng tâm quanh một tâm nằm ngoài góc
    for k in range(9):
        r = 20.0 + 9.0 * k
        out.append([(-12 + r * math.cos(a), h + 14 - r * math.sin(a))
                    for a in (math.pi * i / 80 for i in range(81))])
    # hai chùm nan cong cắt nhau
    for n in range(-6, 24):
        x0 = 4.2 * n
        out.append([(x0 + 17 * (i / 30) ** 2, h * i / 30) for i in range(31)])
        out.append([(x0 + 26 - 21 * (i / 30) ** 1.6, h * i / 30) for i in range(31)])
    return out


def main():
    w, h = artlib.token("art.c.w"), artlib.token("art.c.h")
    for colour in COLOURS:
        base = artlib.cmyk(colour)
        artlib.write_pdf(
            artlib.OUT / f"igc-C-{colour}.pdf", w, h,
            artlib.mesh_shading(GRID_C, base, w, h, 32, 12),
            artlib.stroke_curves(curves(w, h), GRID_C, base, w, h, 0.25, 0.16))
    print(f"gen_corner.py: {len(COLOURS)} PDF -> {artlib.OUT}")


if __name__ == "__main__":
    main()

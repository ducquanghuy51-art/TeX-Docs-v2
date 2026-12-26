"""Anh so bang mat cho Giai doan 6: tren = trang goc, duoi = ban dung, tung vung.

Chay: python side_math.py <thu muc xuat>  (anh co chua noi dung trang goc: chi de soat).
"""
import pathlib
import sys

from PIL import Image, ImageDraw

from compare import BUILD, reference, render

# ten: (trang in, vung (x0, y0, x1, y1))
REGIONS = {
    "mt-115": (115, (385, 205, 1000, 350)),
    "mt-14": (14, (420, 500, 1100, 610)),
    "mt-16": (16, (420, 1420, 1000, 1530)),
    "mt-band1": (11, (385, 1415, 1000, 1470)),
    "mt-band2": (11, (385, 1570, 1000, 1658)),
    "mt-band3": (11, (385, 1726, 1000, 1815)),
    "mt-box116": (116, (420, 180, 1000, 620)),
}

if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1])
    blocks = []
    for name, (page, box) in REGIONS.items():
        ref = Image.fromarray(reference(page + 9).astype("uint8")).crop(box)
        new = Image.fromarray(render(BUILD / (name + ".pdf")).astype("uint8")).crop(box)
        w, h = ref.size
        c = Image.new("RGB", (2 * w + 12, h + 22), (230, 0, 0))
        c.paste(ref, (0, 22))
        c.paste(new, (w + 12, 22))
        d = ImageDraw.Draw(c)
        d.text((4, 5), name + "  TRAI: goc   PHAI: ban dung", fill=(255, 255, 255))
        blocks.append(c)
        c.save(out / ("side-%s.png" % name))
    W = max(b.width for b in blocks)
    sheet = Image.new("RGB", (W, sum(b.height + 8 for b in blocks)), (60, 60, 60))
    y = 0
    for b in blocks:
        sheet.paste(b, (0, y))
        y += b.height + 8
    sheet.save(out / "side-math.png")
    print(sheet.size)

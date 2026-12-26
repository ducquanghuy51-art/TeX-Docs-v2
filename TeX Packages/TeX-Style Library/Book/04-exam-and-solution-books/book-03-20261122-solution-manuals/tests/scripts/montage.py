#!/usr/bin/env python3
"""Ghep anh cho viec duyet thiet ke bang mat (P0 cua ke hoach 02). Can Pillow.

  python tests/montage.py sheet  <thu muc anh trang> <ra.png> [--cols 4]
      Ghep cac p-N.png trong thu muc thanh mot luoi (tong quan mot cau hinh).
  python tests/montage.py compare <thu muc truoc> <thu muc sau> <thu muc ra> [--label "ten cau hinh"]
      Moi trang N: mot anh [TRUOC | SAU | KHAC BIET]; in ty le diem anh thay doi cua tung trang.
      Thoat 0 neu khong co khac biet, 1 neu co (de script goi biet co can duyet khong).
"""
import os, re, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont

GAP = 12
BG = (232, 234, 238)


def pages(d):
    names = [f for f in os.listdir(d) if re.match(r"p-\d+\.png$", f)]
    names.sort(key=lambda s: int(re.findall(r"\d+", s)[0]))
    return [os.path.join(d, n) for n in names]


def font(size=16):
    for f in ("arial.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def sheet(src, out, cols=4):
    ims = [Image.open(p).convert("RGB") for p in pages(src)]
    if not ims:
        raise SystemExit(f"khong co anh trong {src}")
    w, h = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * w + (cols + 1) * GAP, rows * h + (rows + 1) * GAP), BG)
    for i, im in enumerate(ims):
        r, c = divmod(i, cols)
        canvas.paste(im, (GAP + c * (w + GAP), GAP + r * (h + GAP)))
    canvas.save(out)
    print(f"da ghi {out} ({len(ims)} trang)")


def blank(size):
    return Image.new("RGB", size, (200, 200, 200))


def compare(before, after, outdir, label=""):
    os.makedirs(outdir, exist_ok=True)
    pb, pa = pages(before), pages(after)
    n = max(len(pb), len(pa))
    changed_any = False
    f = font(18)
    for i in range(n):
        b = Image.open(pb[i]).convert("RGB") if i < len(pb) else None
        a = Image.open(pa[i]).convert("RGB") if i < len(pa) else None
        size = (b or a).size
        b = b or blank(size)
        a = a or blank(size)
        if a.size != b.size:
            a = a.resize(b.size)
        diff = ImageChops.difference(b, a)
        bbox = diff.getbbox()
        gray = diff.convert("L")
        hist = gray.point(lambda v: 255 if v > 24 else 0)
        changed = sum(1 for v in hist.getdata() if v) / (size[0] * size[1])
        if changed > 0 or (i >= len(pb)) or (i >= len(pa)):
            changed_any = True
        # panel khac biet: nen trang, diem doi mau do dam
        vis = Image.new("RGB", size, (255, 255, 255))
        red = Image.new("RGB", size, (220, 30, 60))
        vis.paste(red, (0, 0), hist)
        w, h = size
        head = 30
        canvas = Image.new("RGB", (3 * w + 4 * GAP, h + head + 2 * GAP), BG)
        d = ImageDraw.Draw(canvas)
        for k, (title, im) in enumerate((("TRUOC", b), ("SAU", a), (f"KHAC BIET ({changed*100:.2f}% diem anh)", vis))):
            x = GAP + k * (w + GAP)
            d.text((x, GAP), f"{label} trang {i+1}: {title}", fill=(20, 20, 20), font=f)
            canvas.paste(im, (x, GAP + head))
        outp = os.path.join(outdir, f"p-{i+1:02d}_compare.png")
        canvas.save(outp)
        flag = "KHAC" if changed > 0 else "giong"
        print(f"  trang {i+1:2d}: {flag}  {changed*100:6.2f}%  -> {outp}")
    return 1 if changed_any else 0


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd == "sheet":
        cols = 4
        if "--cols" in argv:
            cols = int(argv[argv.index("--cols") + 1])
        sheet(argv[2], argv[3], cols)
        return 0
    if cmd == "compare":
        label = ""
        if "--label" in argv:
            label = argv[argv.index("--label") + 1]
        return compare(argv[2], argv[3], argv[4], label)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))

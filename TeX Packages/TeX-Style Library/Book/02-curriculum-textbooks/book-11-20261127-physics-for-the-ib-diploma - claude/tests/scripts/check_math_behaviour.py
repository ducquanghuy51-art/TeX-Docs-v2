"""Kiem hanh vi toan (Giai doan 6) tren tests/build/behmath.{log,pdf}."""
import re
import sys

import numpy as np
import pymupdf

from compare import BUILD, render

ok_all = True


def check(label, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print("%-4s %s %s" % ("DAT" if cond else "LOI", label, info))


def color_runs(a, columns, top=170):
    """Khoang hang [dau, cuoi] cua tung muc theo thu tu mau R, G, B lap lai."""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    masks = [(r > 150) & (g < 110) & (b < 110),
             (g > 100) & (r < 90) & (b < 90),
             (b > 150) & (r < 110) & (g < 110)]
    x0, x1 = columns
    tag = np.zeros(a.shape[0], dtype=int)
    both = 0
    for k, m in enumerate(masks, 1):
        rows = m[top:1960, x0:x1].sum(1) > 0
        idx = np.where(rows)[0] + top
        both += int((tag[idx] != 0).sum())
        tag[idx] = k
    seq, y = [], 0
    while y < len(tag):
        if tag[y]:
            e, last = y, y
            while e < len(tag) and (tag[e] == tag[y] or (tag[e] == 0 and e - last < 40)):
                if tag[e] == tag[y]:
                    last = e
                e += 1
            seq.append((int(tag[y]), y, last))
            y = last + 1
        else:
            y += 1
    return seq, both


log = (BUILD / "behmath.log").read_text(encoding="utf-8", errors="ignore")
check("khong thieu ky tu", "Missing character" not in log)
check("khong co Overfull", "Overfull" not in log)

# so muc mong doi va vung cot (bo nhan/khung mau cua hop)
# trang hop: bo 232 hang dau (nhan "Worked example": rang cua chu trang tren nen navy)
for page, n, cols, top, title in [(0, 11, (380, 1450), 170, "than bai"),
                                  (1, 6, (475, 1330), 232, "trong hop Worked example"),
                                  (2, 3, (380, 1450), 170, "dai nhan")]:
    a = render(BUILD / "behmath.pdf", page)
    seq, both = color_runs(a, cols, top)
    order = [s[0] for s in seq]
    want = [(i % 3) + 1 for i in range(n)]
    gaps = [b[1] - a_[2] - 1 for a_, b in zip(seq, seq[1:])]
    check("%s: %d muc dung thu tu, khong chung hang" % (title, n), order == want and both == 0,
          "(thu tu %s, hang chung %d)" % (order, both))
    check("%s: moi cap lien nhau cach >= 2 px" % title, gaps and min(gaps) >= 2,
          "(khe nho nhat %s px)" % (min(gaps) if gaps else None))

h = {k: float(v) for k, v in re.findall(r"HEIGHT (\w+) ([\d.]+)pt", log)}
check("dai: so mu KHONG lam dai cao them", abs(h["bandsup"] - h["bandplain"]) < 0.05,
      "(%.2f / %.2f pt)" % (h["bandsup"], h["bandplain"]))
grow = (h["bandfrac"] - h["bandplain"]) / (612 / 1569 * 72.27 / 72)
check("dai: phan so lam dai cao them 30..38 px (p11: +15 tren, +18 duoi)", 30 <= grow <= 38,
      "(+%.1f px)" % grow)

doc = pymupdf.open(BUILD / "behmath.pdf")
spans = [(s["font"], s["text"]) for b in doc[3].get_text("dict")["blocks"]
         for ln in b.get("lines", []) for s in ln["spans"]]


def fonts_between(a, b):
    """Ten font xuat hien giua hai moc (theo thu tu doc)."""
    i = next(k for k, (_, t) in enumerate(spans) if a in t)
    j = next((k for k, (_, t) in enumerate(spans) if b and b in t), len(spans))
    return {f.split("+")[-1] for f, _ in spans[i:j]}


body, box, after = (fonts_between("BODYMARK", "BOXMARK"), fonts_between("BOXMARK", "AFTERMARK"),
                    fonts_between("AFTERMARK", None))
for label, f in (("than truoc hop", body), ("than sau hop", after)):
    check("%s: toan Garamond, don vi EB Garamond, khong lan sans" % label,
          any("Garamond-Math" in x or "GaramondMath" in x for x in f)
          and not any("Lete" in x for x in f), str(sorted(f)))
check("trong hop: toan Lete Sans Math, don vi Source Sans",
      any("Lete" in x for x in box) and any("SourceSans" in x for x in box), str(sorted(box)))
# phan so long: moi pixel muc cua tu nam tren vach, cua mau nam duoi (khe >= 1 px)
a = render(BUILD / "behmath.pdf", 4)
r, g, bl = a[..., 0], a[..., 1], a[..., 2]
red = (r > 150) & (g < 110) & (bl < 110)
blue = (bl > 150) & (r < 110) & (g < 110)
# vach manh: khu rang cua lam nhat mau (LuaLaTeX: RGB ~118,198,118) nen xet "nga luc"
green = (g > r + 30) & (g > bl + 30)
rows = np.where(green.sum(1) > 20)[0]          # hang cua vach (mau luc trong hop)
if len(rows):
    y0, y1 = rows.min(), rows.max()
    xs = np.where(green[rows].any(0))[0]
    col = slice(xs.min(), xs.max() + 1)
    top = np.where(red[y0 - 80:y1 + 80, col].any(1))[0] + y0 - 80
    bot = np.where(blue[y0 - 80:y1 + 80, col].any(1))[0] + y0 - 80
    check("phan so long: tu va mau khong cham vach", top.max() < y0 - 1 and bot.min() > y1 + 1,
          "(vach %d..%d, day tu %d, dinh mau %d)" % (y0, y1, top.max(), bot.min()))
else:
    check("phan so long: tim thay vach", False)
sys.exit(0 if ok_all else 1)

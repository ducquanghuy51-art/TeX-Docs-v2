"""So mep cot cua trang dung thu voi trang goc (Blueprint 7.4, Giai doan 1).

Hai anh cung be rong 1569 px. Cac phep do:
  text-left     mep trai muc chu pho bien nhat, do CUNG MOT CACH tren hai anh
  column left   goc = text-left        ; dung = dau trai thanh chuan magenta
  column right  goc = dau phai rule header ; dung = dau phai thanh magenta
  block         goc = hai dau rule header  ; dung = thanh chuan xanh duong
Trang goc lay tu sach day du trong raw/ (trang PDF = trang in + 9; viii -> PDF 8).
"column left" so mep HINH HOC voi mep MUC nen mang them dem ben cua chu (1-2 px).
Chi bao cao, khong tinh dat/khong dat.
"""
import collections
import io
import pathlib
import sys

import numpy as np
import pymupdf
from PIL import Image, ImageFile
from reportlog import rec, rec_iou

ImageFile.LOAD_TRUNCATED_IMAGES = True
ROOT = pathlib.Path(__file__).resolve().parents[1]
BOOK = ROOT / "raw" / "514057187-Physics-for-the-IB-Diploma-PDFDrive.pdf"
BUILD = ROOT / "tests" / "build"
W, TOL = 1569, 2.0
PAGES = {"page-viii": (8, "verso"), "page-002": (11, "verso"), "page-003": (12, "recto")}
SPEC_L = {"recto": 391, "verso": 424}   # tam cua so tim mep, rong +-20 px


def reference(pdf_page):
    with pymupdf.open(BOOK) as d:
        x = d[pdf_page - 1].get_images()[0][0]
        im = Image.open(io.BytesIO(d.extract_image(x)["image"])).convert("RGB")
    assert im.width == W, im.size
    return np.array(im).astype(int)


def render(path, index=0):
    with pymupdf.open(path) as d:
        p = d[index]
        z = W / p.rect.width
        pm = p.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False)
    return np.array(Image.frombytes("RGB", (pm.width, pm.height), pm.samples)).astype(int)


def text_left(a, side):
    """Mode cua cot muc dau tien tren tung dong chu, trong cua so quanh mep cot."""
    x0 = SPEC_L[side] - 20
    part = a[170:1950, x0:x0 + 60]
    ink = ((765 - part.sum(2)) > 250) & ((part.max(2) - part.min(2)) < 40)  # bo o mau
    rows, y, firsts = ink.any(1), 0, []
    while y < len(rows):
        if rows[y]:
            e = y
            while e < len(rows) and rows[e]:
                e += 1
            if e - y >= 12:
                firsts.append(int(np.where(ink[y:e].any(0))[0][0]) + x0)
            y = e
        else:
            y += 1
    assert firsts, "khong thay dong chu"
    c = collections.Counter(firsts)
    best = max(c, key=lambda k: c[k - 1] + c[k] + c[k + 1])
    near = [v for v in firsts if abs(v - best) <= 1]
    return float(np.mean(near)), len(near)


def header_rule(a):
    ink = (765 - a[134:147].sum(2)) > 90
    xs = np.where(ink[int(ink.sum(1).argmax())])[0]
    assert len(xs) > 1100, "khong thay rule header"
    return float(xs.min()), float(xs.max() + 1)


def bar(a, rgb):
    """Hai dau cua thanh chuan, tinh ca do phu o pixel bien."""
    m = np.abs(a - np.array(rgb)).sum(2) < 120
    ys = np.where(m.sum(1) > 200)[0]
    assert len(ys), f"khong thay thanh {rgb}"
    y = ys[len(ys) // 2]
    xs = np.where(m[y])[0]
    lo, hi = xs.min(), xs.max()
    cov = lambda x: float(np.clip((255 - a[y, x, 1]) / 255, 0, 1))  # G = 0 o ca hai mau
    return lo - cov(lo - 1), hi + 1 + cov(hi + 1)


def main():
    failed = 0
    print(f"nguong +-{TOL} px, anh rong {W} px")
    for name, (pdf_page, side) in PAGES.items():
        ref, ours = reference(pdf_page), render(BUILD / f"{name}.pdf")
        (rl, rn), (ol, on) = text_left(ref, side), text_left(ours, side)
        h0, h1 = header_rule(ref)
        c0, c1 = bar(ours, (255, 0, 255))
        b0, b1 = bar(ours, (0, 0, 255))
        print(f"\n{name} ({side}); so dong dung de do text-left: goc {rn}, dung {on}")
        for label, r, o, gate in [("text-left   ", rl, ol, True), ("column left ", rl, c0, False),
                                  ("column right", h1, c1, True), ("block left  ", h0, b0, True),
                                  ("block right ", h1, b1, True)]:
            ok = abs(o - r) <= TOL
            failed += gate and not ok
            if gate:
                rec(pdf_page, label.strip(), o, r, ok)
            tag = ("DAT" if ok else "KHONG DAT") if gate else "(tham khao)"
            print(f"  {label} goc {r:7.1f}  dung {o:7.1f}  lech {o - r:+5.1f}  {tag}")
        if ref.shape == ours.shape:
            Image.fromarray(((ref + ours) // 2).astype(np.uint8)).save(BUILD / f"{name}-overlay.png")
        else:
            print(f"  kich thuoc anh: goc {ref.shape[:2]}, dung {ours.shape[:2]}")
    print(f"\nso phep kiem khong dat: {failed}")
    return failed


if __name__ == "__main__":
    sys.exit(1 if main() else 0)

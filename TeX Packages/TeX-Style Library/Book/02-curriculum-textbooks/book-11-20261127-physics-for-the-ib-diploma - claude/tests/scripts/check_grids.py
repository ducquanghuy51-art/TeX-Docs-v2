"""Kiem PAGE-01..07 va he doc tren grids.pdf (so voi gia tri dac ta, +-2 px)."""
import pathlib
import sys

import numpy as np
import pymupdf
from PIL import Image

B = pathlib.Path(__file__).resolve().parent / "build"
W, TOL, PX = 1569, 2.0, 612 / 1569


def render(page):
    z = W / page.rect.width
    pm = page.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False)
    return np.array(Image.frombytes("RGB", (pm.width, pm.height), pm.samples)).astype(int)


def bars(a, rgb):
    """Tat ca doan ngang dai >200 px mang mau rgb: tap cac (x0, x1)."""
    m = np.abs(a - np.array(rgb)).sum(2) < 120
    found = set()
    for y in np.where(m.sum(1) > 200)[0]:
        xs = np.where(m[y])[0]
        cut = np.where(np.diff(xs) > 1)[0]
        for lo, hi in zip(np.r_[xs[0], xs[cut + 1]], np.r_[xs[cut], xs[-1]]):
            if hi - lo > 200 and not any(abs(lo - p) <= 2 and abs(hi + 1 - q) <= 2 for p, q in found):
                found.add((int(lo), int(hi) + 1))
    return sorted(found)


L0 = {1: 132.0, 0: 165.2}                       # recto, verso
EXPECT = {   # so trang in -> (mau, [(x0 tinh tu L0, x1 tinh tu L0)])
    "c3": [(0, 399.5), (435.5, 835.5), (871, 1271)],
    "c2": [(0, 618), (653, 1271)],
    "col": [(258, 1271)],
    "full": [(0, 1271)],
}
PLAN = [  # (chi so PDF, so trang in, [(mau, loai)])
    (0, 549, [((255, 0, 255), "c3")]), (1, 550, [((255, 0, 255), "c3")]),
    (2, 551, [((255, 0, 255), "c2")]), (3, 552, [((255, 0, 255), "c2")]),
    (4, 553, [((255, 0, 255), "col"), ((0, 0, 255), "full")]),
    (5, 554, [((255, 0, 255), "col"), ((0, 0, 255), "full")]),
]
failed = 0
with pymupdf.open(B / "grids.pdf") as doc:
    if len(doc) != 6:
        print(f"so trang {len(doc)} khac 6")
        failed += 1
    for idx, folio, kinds in PLAN:
        a = render(doc[idx])
        for rgb, kind in kinds:
            got = bars(a, rgb)
            want = [(L0[folio % 2] + p, L0[folio % 2] + q) for p, q in EXPECT[kind]]
            ok = len(got) == len(want) and all(
                abs(g[0] - w[0]) <= TOL and abs(g[1] - w[1]) <= TOL for g, w in zip(got, want))
            failed += not ok
            print(f"trang {folio} {kind:4s} dung {got}  dac ta "
                  f"{[(round(p), round(q)) for p, q in want]}  {'DAT' if ok else 'KHONG DAT'}")
    # header phai nam dung khoi trang ke ca khi ibColumns / ibFullBlock doi luoi
    for idx, folio, _ in PLAN:
        a = render(doc[idx])
        xs = np.where((765 - a[134:147].sum(2)).max(0) > 150)[0]
        runs = np.split(xs, np.where(np.diff(xs) > 1)[0] + 1)
        run = max(runs, key=len)
        want = (L0[folio % 2], L0[folio % 2] + 1271)
        ok = abs(run[0] - want[0]) <= TOL and abs(run[-1] + 1 - want[1]) <= TOL
        low = int(((765 - a[1960:].sum(2)) > 60).sum())
        failed += (not ok) + (low > 0)
        print(f"trang {folio} header rule ({run[0]}, {run[-1] + 1}) {'DAT' if ok else 'KHONG DAT'}; "
              f"muc o chan trang: {low}")
    # he doc: baseline dong dau va nhip dong o trang 553
    ys = sorted({round(ln['spans'][0]['origin'][1] * W / doc[4].rect.width, 1)
                 for bl in doc[4].get_text('dict')['blocks'] for ln in bl.get('lines', [])})
    first, pitch = ys[0], ys[1] - ys[0]
# trang 553 mo dau bang thanh chuan nen kiem baseline dau tren trang hieu chuan
with pymupdf.open(B / "page-003.pdf") as doc:
    pg = doc[0]
    ys = sorted({round(ln['spans'][0]['origin'][1] * W / pg.rect.width, 1)
                 for bl in pg.get_text('dict')['blocks'] for ln in bl.get('lines', [])})
    ys = [v for v in ys if v > 150]   # bo baseline header (y=130)
    size = (round(pg.rect.width, 2), round(pg.rect.height, 2))
for label, got, want in [("baseline dau", ys[0], 200.0), ("nhip 12.125bp", ys[1] - ys[0], 12.125 / PX)]:
    ok = abs(got - want) <= TOL
    failed += not ok
    print(f"{label:13s} dung {got:.1f}  dac ta {want:.1f}  {'DAT' if ok else 'KHONG DAT'}")
print("kho trang PDF (pt):", size)
print("so phep kiem khong dat:", failed)
sys.exit(1 if failed else 0)

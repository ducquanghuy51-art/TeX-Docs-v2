"""Do dong chu theo TUNG COT tren trang nhieu cot (PAGE-06, PAGE-07) 1569 px.
Dung CUNG MOT ham cho anh goc va anh dung.

O nhip 28.5 px, hai dong ke nhau co the cham muc nen khong tach theo dai muc:
baseline = cum DAY cua cac manh chu (thanh phan lien thong), loai cum yeu (so mu,
chu duoi) nam sat cum manh hon.
"""
import numpy as np
from scipy import ndimage

L0 = {1: 132, 0: 165}
# goc cot tinh tu L0 (px), be rong cot
GRIDS = {3: ([0, 435, 870], 405), 2: ([0, 652], 625), 1: ([258], 1016)}


def column_lines(a, parity, ncols, col, y0=150, y1=1960):
    """[(baseline, x0, x1)] voi x tinh tu goc cot."""
    origins, width = GRIDS[ncols]
    left = L0[parity] + origins[col]
    part = a[y0:y1, left - 5:left + width]
    ink = (765 - part.sum(2)) > 220
    lab, _ = ndimage.label(ink, structure=np.ones((3, 3)))
    comps = []
    for s in ndimage.find_objects(lab):
        h, w = s[0].stop - s[0].start, s[1].stop - s[1].start
        if 9 <= h <= 70 and w < 200:
            comps.append((s[0].stop + y0, s[0].start + y0, s[1].start - 5, s[1].stop - 5))
    if not comps:
        return []
    bottoms = np.bincount([c[0] for c in comps], minlength=y1 + 80)
    weight = np.convolve(bottoms, [1, 1, 1], mode="same")
    order = sorted(np.where(weight > 0)[0], key=lambda y: (-weight[y], -bottoms[y], y))
    picked = []
    for y in order:
        if all(abs(y - p) >= 19 for p in picked):
            picked.append(int(y))
    out = []
    for b in sorted(picked):
        near = [c for c in comps if abs(c[0] - b) <= 2]
        if len(near) < 1:
            continue
        # moi muc nam trong dai chu x cua dong
        band = ink[max(0, b - y0 - 11):b - y0 - 1]
        cols = np.where(band.any(0))[0]
        if not len(cols):
            continue
        x0, x1 = int(cols.min()) - 5, int(cols.max()) + 1 - 5
        if x1 - x0 < 9:
            # chu cai dau muc I, J, T, Y: dai x chi con mot net dung. Giu neu co
            # mot chu HOA du cao va du rong dung tren baseline nay
            caps = [c for c in near if c[0] - c[1] >= 15 and c[3] - c[2] >= 3]
            if x0 < 12 and caps:
                x0 = min(c[2] for c in caps)
                x1 = max(c[3] for c in caps)
                out.append((b, x0, x1))
            continue
        out.append((b, x0, x1))
    return out


def segments(a, parity, ncols, col, base, gap=14):
    """Cac cum muc theo chieu ngang trong dai chu x cua mot dong."""
    origins, width = GRIDS[ncols]
    left = L0[parity] + origins[col]
    part = a[base - 17:base + 1, left - 5:left + width]
    cols = np.where(((765 - part.sum(2)) > 220).any(0))[0] - 5
    if not len(cols):
        return []
    cut = np.where(np.diff(cols) > gap)[0]
    start = [0] + list(cut + 1)
    end = list(cut) + [len(cols) - 1]
    return [(int(cols[s]), int(cols[e]) + 1) for s, e in zip(start, end)]

"""Do rule bang (COL-11, GEO-10) va dong chu trong o tren anh trang 1569 px.
Dung CUNG MOT ham cho anh goc va anh dung.

Rule = doan ngang mau cyan dai >= 150 px. Tam va be day tinh theo DO PHU
(trong so theo muc nga mau tren tung hang) nen khong phu thuoc nguong rang cua.
"""
import numpy as np
from scipy import ndimage

RULE = np.array((0, 158, 231))


def blueness(a):
    """Do phu mau rule tren nen trang: 0 (trang) .. 1 (mau rule dac)."""
    r = a[..., 0].astype(float)
    cyan = (a[..., 2] - a[..., 0] > 25) & (a[..., 1] - a[..., 0] > 10)
    return np.where(cyan, np.clip((255 - r) / 255.0, 0, 1), 0.0)


def rules(a, area, minlen=150):
    """[(x0, x1, y_tam, day)] trong vung (x0, y0, x1, y1), xep theo (x, y)."""
    x0, y0, x1, y1 = area
    cov = blueness(a[y0:y1, x0:x1])
    m = ndimage.binary_opening(cov > 0.12, structure=np.ones((1, minlen)))
    lab, _ = ndimage.label(m, structure=np.ones((3, 3)))
    out = []
    for s in ndimage.find_objects(lab):
        h, w = s[0].stop - s[0].start, s[1].stop - s[1].start
        if h > 7 or w < minlen:
            continue
        top, bot = max(0, s[0].start - 1), min(cov.shape[0], s[0].stop + 1)
        col = np.median(cov[top:bot, s[1].start + 3:s[1].stop - 3], axis=1)
        thick = float(col.sum())
        yc = float((col * np.arange(len(col))).sum() / max(1e-9, col.sum()))
        out.append((x0 + s[1].start, x0 + s[1].stop, y0 + top + yc + 0.5, thick))
    return sorted(out, key=lambda r: (r[0] // 40, r[2]))


def cell_lines(a, area):
    """Cac dong chu (muc toi, khong tinh rule) trong vung: [(baseline, x0, x1)]."""
    x0, y0, x1, y1 = area
    part = a[y0:y1, x0:x1].astype(int)
    ink = ((765 - part.sum(2)) > 280) & ((part.max(2) - part.min(2)) < 70)
    rows = ink.sum(1)
    out, y = [], 0
    while y < len(rows):
        if rows[y]:
            e = y
            while e < len(rows) and rows[e]:
                e += 1
            if e - y >= 10:
                seg = rows[y:e]
                base = max(i for i in range(len(seg)) if seg[i] >= seg.max() * 0.4) + y + y0 + 1
                cols = np.where(ink[y:e].any(0))[0]
                out.append((base, int(cols[0]) + x0, int(cols[-1]) + 1 + x0))
            y = e
        else:
            y += 1
    return out

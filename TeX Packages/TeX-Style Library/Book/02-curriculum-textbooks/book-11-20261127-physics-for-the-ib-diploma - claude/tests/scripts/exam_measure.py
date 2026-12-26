"""Do dong chu cua phan cau hoi thi (luoi toan khoi PAGE-05) tren anh 1569 px.
Dung CUNG MOT ham cho anh goc va anh dung.

Toa do ngang tinh tu L0 (mep khoi): trang le 132, trang chan 165.
"""
import numpy as np
from scipy import ndimage

L0 = {1: 132, 0: 165}


def ink(part):
    return (765 - part.sum(2)) > 250


def segments(cols, gap=14):
    """Cac cum muc theo chieu ngang: [(x0, x1)]."""
    if not len(cols):
        return []
    cut = np.where(np.diff(cols) > gap)[0]
    start = [0] + list(cut + 1)
    end = list(cut) + [len(cols) - 1]
    return [(int(cols[s]), int(cols[e]) + 1) for s, e in zip(start, end)]


def lines(a, parity, y0=150, y1=1960, skip=()):
    """[(baseline, [cum muc theo x tinh tu L0])]. skip: [(y0, y1)] vung bo qua."""
    x0 = L0[parity] - 4
    part = a[y0:y1, x0:x0 + 1284]
    m = ink(part)
    for s0, s1 in skip:
        m[max(0, s0 - y0):max(0, s1 - y0)] = False
    rows = m.sum(1)
    out, y = [], 0
    while y < len(rows):
        if rows[y]:
            e = y
            while e < len(rows) and rows[e]:
                e += 1
            if e - y >= 10:
                cols = np.where(m[y:e].any(0))[0]
                seg = rows[y:e]
                base = max(i for i in range(len(seg)) if seg[i] >= seg.max() * 0.4) + y + y0 + 1
                out.append((base, [(s - 4, t - 4) for s, t in segments(cols)]))
            y = e
        else:
            y += 1
    return out


def starts(line):
    """Goc cac cum dau dong: (x cum 1, x cum 2 hoac None)."""
    segs = line[1]
    return segs[0][0], (segs[1][0] if len(segs) > 1 else None)


def title_square(a, parity, rgb):
    """O vuong tieu de phan thi (GEO-13): (x0, x1, y0, y1)."""
    x0 = L0[parity] - 6
    part = a[150:260, x0:x0 + 60]
    m = np.abs(part - np.array(rgb)).sum(2) < 90
    lab, _ = ndimage.label(m)
    for i, s in enumerate(ndimage.find_objects(lab), 1):
        h, w = s[0].stop - s[0].start, s[1].stop - s[1].start
        if 26 <= w <= 40 and abs(w - h) <= 3 and (lab[s] == i).mean() > 0.9:
            return (s[1].start + x0, s[1].stop + x0, s[0].start + 150, s[0].stop + 150)
    return None


def grid(a, area):
    """Luoi do thi den trang: (trai, phai, tren, duoi, buoc ngang giua duong chinh)."""
    x0, y0, x1, y1 = area
    s = a[y0:y1, x0:x1]
    g = s.sum(2)
    line = g < 600
    cols = np.where(line.sum(0) > s.shape[0] * 0.45)[0]
    rows = np.where(line.sum(1) > s.shape[1] * 0.45)[0]
    if not (len(cols) and len(rows)):
        return None
    return (int(cols.min()) + x0, int(cols.max()) + x0 + 1,
            int(rows.min()) + y0, int(rows.max()) + y0 + 1)

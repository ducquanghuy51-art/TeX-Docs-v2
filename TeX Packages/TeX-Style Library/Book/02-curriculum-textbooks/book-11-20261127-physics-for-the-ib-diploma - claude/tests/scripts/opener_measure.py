"""Do cac khoi mo trang (CMP-01, 02, 22, 23) tren anh trang 1569 px.
Dung CUNG MOT ham cho anh goc va anh dung.
"""
import numpy as np
from scipy import ndimage

GRAY = (110, 111, 115)      # COL-02
GREEN = (103, 181, 45)      # COL-03 (chuong 1)
ORANGE = (233, 88, 21)      # COL-10


def mask(a, rgb, tol=60):
    return np.abs(a - np.array(rgb)).sum(2) < tol


def block(a, rgb):
    """Khoi mo trang: thanh phan lon nhat cham mep tren. Tra ve (x0, x1, y0, y1)
    va mat na DAC (lo trong do chu so trang duoc lap)."""
    m = mask(a[:300, :500], rgb)
    # chi giu cot gan nhu dac o phan tren cung de khong dinh chu tieu de cung mau
    cols = np.where(m[2:90].mean(0) > 0.9)[0]
    x0, x1 = int(cols.min()), int(cols.max()) + 1
    rows = np.where(m[:, x0 + 2:x0 + 30].mean(1) > 0.9)[0]
    y0, y1 = int(rows.min()), int(rows.max()) + 1
    full = np.zeros(a.shape[:2], bool)
    full[y0:y1, x0:x1] = ndimage.binary_fill_holes(m[y0:y1, x0:x1])
    return (x0, x1, y0, y1), full


def ink_box(a, area, test):
    """Hop bao cua muc thoa test(vung) trong area = (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = area
    m = test(a[y0:y1, x0:x1])
    ys, xs = np.where(m)
    if not len(xs):
        return None
    return (int(xs.min()) + x0, int(xs.max()) + x0 + 1,
            int(ys.min()) + y0, int(ys.max()) + y0 + 1)


def white(s):
    return s.sum(2) > 690


def coloured(rgb, tol=150):
    return lambda s: mask(s, rgb, tol)


def dark(s):
    return (s.sum(2) < 380) & ((s.max(2) - s.min(2)) < 60)


def baseline(a, area, test):
    """Baseline = hang ngay duoi hang day nhat o nua duoi cua dong chu."""
    x0, y0, x1, y1 = area
    rows = test(a[y0:y1, x0:x1]).sum(1)
    ys = np.where(rows)[0]
    if not len(ys):
        return None
    seg = rows[ys.min():ys.max() + 1]
    return int(max(i for i in range(len(seg)) if seg[i] >= seg.max() * 0.4)
               + ys.min() + y0 + 1)


def text_lines(a, area, test, minh=8):
    """[(baseline, x0, x1)] cac dong muc trong area."""
    x0, y0, x1, y1 = area
    m = test(a[y0:y1, x0:x1])
    rows = m.sum(1)
    out, y = [], 0
    while y < len(rows):
        if rows[y]:
            e = y
            while e < len(rows) and rows[e]:
                e += 1
            if e - y >= minh:
                seg = rows[y:e]
                base = max(i for i in range(len(seg)) if seg[i] >= seg.max() * 0.4) + y + y0 + 1
                cols = np.where(m[y:e].any(0))[0]
                out.append((base, int(cols[0]) + x0, int(cols[-1]) + 1 + x0))
            y = e
        else:
            y += 1
    return out


def essential(a):
    """Hop Essential Ideas: mat na mau cam (da lap chu trang trong tab), hop bao
    tab + thanh, rule day, o bullet."""
    m = mask(a, ORANGE, 90)
    lab, _ = ndimage.label(m)
    comps = [(i, s) for i, s in enumerate(ndimage.find_objects(lab), 1)
             if (lab[s] == i).sum() > 100]
    head = max(comps, key=lambda c: (lab[c[1]] == c[0]).sum())
    i, s = head
    solid = np.zeros_like(m)
    solid[s] = ndimage.binary_fill_holes(lab[s] == i)
    hbox = (s[1].start, s[1].stop, s[0].start, s[0].stop)
    rules, bullets = [], []
    for i, s in comps:
        w, h = s[1].stop - s[1].start, s[0].stop - s[0].start
        if w > 500 and h <= 8:
            rules.append((s[1].start, s[1].stop, s[0].start, s[0].stop))
        elif 10 <= w <= 16 and abs(w - h) <= 2:
            bullets.append((s[1].start, s[1].stop, s[0].start, s[0].stop))
    return hbox, solid, rules, sorted(bullets, key=lambda b: b[2])


def iou(m1, m2):
    return float((m1 & m2).sum()) / max(1, int((m1 | m2).sum()))

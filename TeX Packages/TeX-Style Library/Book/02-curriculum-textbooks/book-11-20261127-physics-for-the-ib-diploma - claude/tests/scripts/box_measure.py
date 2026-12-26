"""Do hop noi dung tren anh trang 1569 px. Dung CUNG MOT ham cho anh goc va anh dung."""
import numpy as np
from scipy import ndimage

FILL = {
    "weframe": (34, 34, 130),     # COL-24
    "wefill": (210, 208, 232),    # COL-25
    "q": (213, 239, 252),         # COL-26
    "tok": (255, 251, 193),       # COL-19
    "panel": (238, 221, 237),     # COL-21
    "plabel": (158, 0, 125),      # COL-20
    "band": (210, 231, 190),      # COL-22
}


def fill_mask(a, key, tol=None):
    tol = tol or {"band": 16, "wefill": 14, "q": 14, "tok": 22, "panel": 13,
                  "weframe": 70, "plabel": 50}[key]
    return np.abs(a - np.array(FILL[key])).sum(2) < tol


def regions(a, key, min_w=250, min_h=25):
    """Hop bao cac vung mau dac lon: danh sach (x0, y0, x1, y1), tren xuong."""
    m = fill_mask(a, key)
    m[:170] = False
    closed = ndimage.binary_closing(np.pad(m, 20), structure=np.ones((17, 17)))[20:-20, 20:-20]
    lab, _ = ndimage.label(closed)
    out = []
    for i, s in enumerate(ndimage.find_objects(lab), 1):
        sub = m[s] & (lab[s] == i)
        if s[1].stop - s[1].start < min_w or s[0].stop - s[0].start < min_h:
            continue
        # mep: hang/cot co du pixel dung mau (bo vien rang cua)
        cols = np.where(sub.sum(0) > 0.35 * sub.shape[0])[0]
        rows = np.where(sub.sum(1) > 0.35 * sub.shape[1])[0]
        if len(cols) < min_w * 0.6 or len(rows) < 5:
            continue
        out.append((int(s[1].start + cols.min()), int(s[0].start + rows.min()),
                    int(s[1].start + cols.max() + 1), int(s[0].start + rows.max() + 1)))
    return sorted(out, key=lambda b: (b[1], b[0]))


def frame_tops(m):
    """Cac hang bat dau mot net ngang dai (> 800 px) trong mat na khung."""
    wide = m.sum(1) > 800
    return [int(y) for y in np.where(wide & ~np.r_[False, wide[:-1]])[0]]


def frame(a, top_hint):
    """Khung Worked example co dinh gan top_hint: (x0, y0, x1, y1) mep ngoai."""
    m = fill_mask(a, "weframe")          # tinh MOT lan
    y0 = min(frame_tops(m), key=lambda y: abs(y - top_hint))
    cols = np.where(m[y0 + 1])[0]
    x0, x1 = int(cols.min()), int(cols.max()) + 1
    y = y0
    while y + 1 < a.shape[0] and m[y + 1, x0 + 1]:
        y += 1
    return (x0, y0, x1, int(y + 1))


def inner_lines(a, box, bg, inset=3, min_h=8, xlim=None):
    """Dong chu ben trong hop: [(baseline, x0)] -- x0 tinh tu mep trai hop."""
    x0, y0, x1, y1 = box
    if xlim:
        x0, x1 = xlim
    part = a[y0 + inset:y1 - inset, x0 + inset:x1 - inset]
    ink = np.abs(part - np.array(bg)).sum(2) > 170
    rows = ink.sum(1)
    out, y = [], 0
    while y < len(rows):
        if rows[y]:
            e = y
            while e < len(rows) and rows[e]:
                e += 1
            if e - y >= min_h:
                seg = rows[y:e]
                base = max(i for i in range(len(seg)) if seg[i] >= seg.max() * 0.4) + y + y0 + inset + 1
                cols = np.where(ink[y:e].any(0))[0]
                out.append((int(base), int(cols[0]) + inset))
            y = e
        else:
            y += 1
    return out


def solid(a, key, box):
    """Hinh dac cua vung mau trong hop (moi hang lay tu pixel mau dau toi cuoi)."""
    x0, y0, x1, y1 = box
    m = fill_mask(a, key)[y0 - 6:y1 + 6, x0 - 6:x1 + 6]
    out = np.zeros_like(m)
    for r in range(m.shape[0]):
        xs = np.where(m[r])[0]
        if len(xs) > 0.3 * (x1 - x0):
            out[r, xs.min():xs.max() + 1] = True
    return out

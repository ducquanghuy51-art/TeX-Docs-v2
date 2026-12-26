"""Do dong muc luc va nhan mau tren anh trang 1569 px.
Dung CUNG MOT ham cho anh goc va anh dung.
"""
import numpy as np
from scipy import ndimage

L = {1: 391, 0: 424}                    # mep muc cot chu: trang le / chan
L0 = {1: 132, 0: 165}


def rows(a, parity, y0=170, y1=1960):
    """Cac dong chu trong cot chu: [(baseline, x0, x1, loai mau, so trang)].
    so trang = (x0, x1) cua cum muc roi rac o truc ben phai, hoac None."""
    x0, x1 = L[parity] - 4, L[parity] + 1016
    part = a[y0:y1, x0:x1]
    ink = (765 - part.sum(2)) > 200
    r = ink.sum(1)
    out, y = [], 0
    while y < len(r):
        if r[y]:
            e = y
            while e < len(r) and r[e]:
                e += 1
            if e - y >= 10:
                cols = np.where(ink[y:e].any(0))[0]
                # tach so trang: khoang trong lon va nam gan mep phai
                gaps = np.where(np.diff(cols) > 60)[0]
                num = None
                if len(gaps) and cols[gaps[-1] + 1] > 860:
                    num = (int(cols[gaps[-1] + 1]) + x0, int(cols[-1]) + 1 + x0)
                    cols = cols[:gaps[-1] + 1]
                elif cols[0] > 860:
                    num, cols = (int(cols[0]) + x0, int(cols[-1]) + 1 + x0), cols[:0]
                if len(cols):
                    seg = ink[y:e, cols[0]:cols[-1] + 1].sum(1)
                    px = part[y:e][:, cols[0]:cols[-1] + 1][ink[y:e, cols[0]:cols[-1] + 1]]
                    dk = px[np.argsort(px.sum(1))[:max(1, len(px) // 4)]].mean(0)
                    tx0, tx1 = int(cols[0]) + x0, int(cols[-1]) + 1 + x0
                else:
                    seg = r[y:e]
                    dk = np.zeros(3)
                    tx0 = tx1 = None
                base = max(i for i in range(len(seg)) if seg[i] >= seg.max() * 0.4) + y + y0 + 1
                out.append((base, tx0, tx1, tuple(int(v) for v in dk), num))
            y = e
        else:
            y += 1
    return out


def tabs(a, parity):
    """Nhan mau o cot le: [(x0, x1, y0, y1, mau)]."""
    zone = a[150:1990, L0[parity] - 6:L0[parity] + 246].astype(int)
    # nhan tim co do bao hoa ~74: nguong phai thap hon han
    sat = ((zone.max(2) - zone.min(2)) > 50)
    sat = ndimage.binary_opening(sat, structure=np.ones((5, 5)))
    sat = ndimage.binary_closing(np.pad(sat, 8), structure=np.ones((9, 9)))[8:-8, 8:-8]
    lab, _ = ndimage.label(sat)
    out = []
    for i, s in enumerate(ndimage.find_objects(lab), 1):
        h, w = s[0].stop - s[0].start, s[1].stop - s[1].start
        if w > 180 and h > 40:
            mid = zone[s[0].start + 4, s[1].start + 4]
            out.append((s[1].start + L0[parity] - 6, s[1].stop + L0[parity] - 6,
                        s[0].start + 150, s[0].stop + 150, tuple(int(v) for v in mid)))
    return sorted(out, key=lambda t: t[2])


def tab_text(a, tab):
    """Hop muc trang trong nhan (chu Option X) hoac None."""
    x0, x1, y0, y1, _ = tab
    reg = a[y0 + 4:y1 - 4, x0 + 4:x1 - 4]
    ys, xs = np.where(reg.sum(2) > 640)
    if len(xs) < 30:
        return None
    return (int(xs.min()) + x0 + 4, int(xs.max()) + x0 + 5,
            int(ys.min()) + y0 + 4, int(ys.max()) + y0 + 5)

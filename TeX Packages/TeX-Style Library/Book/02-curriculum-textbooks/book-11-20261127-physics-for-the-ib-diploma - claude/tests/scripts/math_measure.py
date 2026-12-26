"""Do hinh hoc phan so tren anh trang 1569 px. Dung CUNG MOT ham cho anh goc va anh dung.

Vach phan so = doan muc ngang, day <= 4 px, dai 18..320 px, tren va duoi deu trong.
Tu so / mau so: baseline cua muc nam NGAY tren / duoi vach trong cung be ngang.
Dong chinh: baseline cua muc ngay ben TRAI vach (dau '=' va ve trai).
"""
import numpy as np
from scipy import ndimage


def ink_mask(a, thresh=200):
    """Muc toi so voi nen cuc bo (nen trang hoac nen hop)."""
    g = a.sum(2).astype(float)
    bg = ndimage.maximum_filter(g, size=(15, 15))
    return (bg - g) > thresh


def rules(a, area):
    """Cac vach phan so trong vung (x0, y0, x1, y1): [(x0, x1, y_tam, day)]."""
    x0, y0, x1, y1 = area
    m = ink_mask(a, 150)[y0:y1, x0:x1]
    opened = ndimage.binary_opening(m, structure=np.ones((1, 18)))
    lab, _ = ndimage.label(opened)
    out = []
    for s in ndimage.find_objects(lab):
        h, w = s[0].stop - s[0].start, s[1].stop - s[1].start
        if h > 4 or not 18 <= w <= 320:
            continue
        # vach phai co khoang trong ngay tren va duoi phan lon be ngang
        above = m[max(0, s[0].start - 3):max(0, s[0].start - 1), s[1]]
        below = m[s[0].stop + 1:s[0].stop + 3, s[1]]
        if above.mean() > 0.2 or below.mean() > 0.2:
            continue
        # be day: trong so do phu cua cac hang quanh vach (khu rang cua)
        g = a[y0 + s[0].start - 2:y0 + s[0].stop + 2, x0 + s[1].start + 2:x0 + s[1].stop - 2]
        col = np.median(g.sum(2), axis=1)
        bg, dark = col.max(), col.min()
        cover = (bg - col) / max(1.0, bg - 0)
        thick = float(cover.sum())
        yc = float((cover * np.arange(len(col))).sum() / max(1e-9, cover.sum()))
        out.append((x0 + s[1].start, x0 + s[1].stop, y0 + s[0].start - 2 + yc + 0.5, thick))
    return sorted(out, key=lambda r: (r[2], r[0]))


def baseline(m):
    """Baseline (hang ngay duoi day chu) cua mot khoi muc 2D: hang day pho bien nhat."""
    lab, n = ndimage.label(m)
    bottoms = [s[0].stop for s in ndimage.find_objects(lab)
               if s[0].stop - s[0].start >= 8]
    if not bottoms:
        return None
    vals, cnt = np.unique(bottoms, return_counts=True)
    return int(vals[np.argmax(cnt)])


def tallest_bottom(a, rule, reach=48):
    """Day cua manh muc CAO NHAT phia tren vach, tinh tu tam vach. Dung cho tu so
    co chu duoi (Delta-y): manh cao nhat la chu Delta, ngoi dung tren baseline."""
    x0, x1, y, _ = rule
    top = int(y) - 3
    lab, _ = ndimage.label(ink_mask(a)[top - reach:top, x0 - 2:x1 + 2])
    objs = ndimage.find_objects(lab)
    s = max(objs, key=lambda s: s[0].stop - s[0].start)
    return top - reach + s[0].stop - y


def first_band(profile, reverse=False):
    """Khoi hang co muc dau tien (tu tren, hoac tu duoi neu reverse), gop khe 1 px."""
    idx = np.where(profile)[0]
    if not len(idx):
        return None
    if reverse:
        idx = idx[::-1]
    run = [idx[0]]
    for i in idx[1:]:
        if abs(int(i) - int(run[-1])) > 3:
            break
        run.append(i)
    return min(run), max(run) + 1


def fraction(a, rule, reach=48):
    """(num, den, main): baseline tu so, mau so, dong chinh, tinh tu tam vach (px)."""
    x0, x1, y, _ = rule
    m = ink_mask(a)
    top, bot = int(y) - 3, int(y) + 3
    res = []
    for (ya, yb, rev) in ((top - reach, top, True), (bot, bot + reach, False)):
        part = m[ya:yb, x0 - 2:x1 + 2]
        band = first_band(part.any(1), reverse=rev)
        if band is None:
            res.append(None)
            continue
        b = baseline(part[band[0]:band[1]])
        res.append(None if b is None else ya + band[0] + b - y)
    # dong chinh: muc trong 60 px ben trai vach, quanh vach +-22 px
    part = m[int(y) - 22:int(y) + 30, x0 - 90:x0 - 4]
    lab, _ = ndimage.label(part)
    bottoms = [s[0].stop for s in ndimage.find_objects(lab) if s[0].stop - s[0].start >= 9]
    main = None
    if bottoms:
        vals, cnt = np.unique(bottoms, return_counts=True)
        main = int(y) - 22 + int(vals[np.argmax(cnt)]) - y
    return res[0], res[1], main

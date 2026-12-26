"""Do vat the cot le tren mot anh trang (rong 1569 px): nhan NoS + thanh moc,
icon, o vuong chu thich. Dung CUNG MOT ham cho anh goc va anh dung.
"""
import numpy as np
from scipy import ndimage

from lines import lines

GREEN = (75, 173, 50)       # COL-12
ICON = {"globe": (0, 94, 176), "gears": (241, 131, 8), "hand": (119, 78, 156)}
RED = (224, 0, 27)          # COL-15


def mask(a, rgb, tol):
    return np.abs(a - np.array(rgb)).sum(2) < tol


def nos(a, folio):
    """Cac nhan NoS: hop (x0, x1, y0, y1), thanh moc (x0, x1) va day thanh."""
    l0 = 132 if folio % 2 else 165
    # nguong hep de khong an mau chuong COL-03 (#67B52D, cach COL-12 ~41)
    zone = mask(a[:, l0 - 6:l0 + 246], GREEN, 36)
    # chu trang che nhieu co the cat doi hop: dong khe <= 3 hang
    cnt = np.where(ndimage.binary_closing(np.pad(zone.sum(1) >= 90, 4),
                                          structure=np.ones(4))[4:-4], 90, 0)
    out, y = [], 0
    while y < len(cnt):
        if cnt[y] >= 90:
            e = y
            while e < len(cnt) and cnt[e] >= 90:
                e += 1
            if e - y >= 35:
                row = np.where(zone[e - 3])[0] + l0 - 6
                x0, x1 = int(row.min()), int(row.max()) + 1
                col = zone[:, x0 - (l0 - 6) + 2]
                end = e
                while end < len(col) and col[end]:
                    end += 1
                sx = np.where(zone[min(e + 30, len(col) - 1), :40])[0] + l0 - 6
                out.append(dict(box=(x0, x1, y, e), stem_bottom=int(end),
                                stem_x=(int(sx.min()), int(sx.max()) + 1) if len(sx) else None))
            y = e
        else:
            y += 1
    return out


def icons(a, folio, kind):
    l = 391 if folio % 2 else 424
    part = a[150:1990, l - 135:l - 12]
    m = mask(part, ICON[kind], 100)
    lab, _ = ndimage.label(ndimage.binary_dilation(m, structure=np.ones((9, 9))))
    out = []
    for i, s in enumerate(ndimage.find_objects(lab), 1):
        sub = m[s] & (lab[s] == i)
        if sub.sum() < 600:
            continue
        ys, xs = np.where(sub)
        out.append((int(xs.min()) + s[1].start + l - 135, int(xs.max()) + s[1].start + l - 135 + 1,
                    int(ys.min()) + s[0].start + 150, int(ys.max()) + s[0].start + 151))
    return sorted(out, key=lambda b: b[2])


def squares(a, rgb=RED):
    """O vuong chu thich: (x, y, canh)."""
    m = mask(a, rgb, 110)
    lab, _ = ndimage.label(m)
    out = []
    for i, s in enumerate(ndimage.find_objects(lab), 1):
        h, w = s[0].stop - s[0].start, s[1].stop - s[1].start
        if 12 <= w <= 18 and abs(w - h) <= 1 and (lab[s] == i).sum() / (w * h) > 0.9:
            out.append((s[1].start, s[0].start, w))
    return sorted(out, key=lambda t: (t[1], t[0]))


def anchor_baseline(a, folio, top, offset=19.5):
    """Baseline cua dong cot chu gan nhat voi (dinh icon + offset)."""
    ls = lines(a, folio)
    return min((l[0] for l in ls), key=lambda b: abs(b - (top + offset)))

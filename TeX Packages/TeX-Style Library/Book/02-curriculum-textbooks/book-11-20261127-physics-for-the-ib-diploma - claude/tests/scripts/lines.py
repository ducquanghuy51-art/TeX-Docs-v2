"""Tach dong chu trong cot chu cua mot anh trang (be rong 1569 px).

Moi dong: (baseline, dinh, day, x0, x1) voi x tinh tu mep cot L.
Dung chung cho anh goc va anh dung, nen sai so cua phep do triet tieu nhau.
"""
import numpy as np

L = {1: 391, 0: 424}           # mep muc cot chu: trang le (recto) / chan (verso)


def lines(a, folio, y0=150, y1=1960):
    x0 = L[folio % 2] - 4
    part = a[y0:y1, x0:x0 + 1024]
    ink = (765 - part.sum(2)) > 200
    rows = ink.sum(1)
    out, y = [], 0
    while y < len(rows):
        if rows[y]:
            e = y
            while e < len(rows) and rows[e]:
                e += 1
            if e - y >= 8:
                seg = rows[y:e]
                base = max(i for i in range(len(seg)) if seg[i] >= seg.max() * 0.4) + y + y0 + 1
                cols = np.where(ink[y:e].any(0))[0]
                out.append((base, y + y0, e + y0, int(cols[0]) - 4, int(cols[-1]) + 1 - 4))
            y = e
        else:
            y += 1
    return out

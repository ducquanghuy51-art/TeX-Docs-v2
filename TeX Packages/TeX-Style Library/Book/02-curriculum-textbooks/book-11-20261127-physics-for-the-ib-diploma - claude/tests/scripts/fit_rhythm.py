"""Khop hang so nhip doc tren so do cua trang goc (binh phuong toi thieu)."""
import numpy as np

from compare import reference
from lines import lines
from structure import PAGES, expand

NAMES = ["leading", "list_item", "list_after", "pre_h2", "pre_h3", "post_head"]
SPEC = dict(leading=12, list_item=3, list_after=6, pre_h2=10, pre_h3=7, post_head=3)
PX = 612 / 1569


def collect():
    A, y, meta = [], [], []
    for name, (pdf, folio, blocks) in PAGES.items():
        rows = expand(blocks)
        meas = lines(reference(pdf), folio)
        # bo dong ngoai cau truc (tieu de mo, hop, hinh): chon theo neo
        idx, picked = 0, []
        for gap, t, ind, anchor in rows:
            if anchor is not None:
                idx = min(range(len(meas)), key=lambda i: abs(meas[i][0] - anchor))
                assert abs(meas[idx][0] - anchor) <= 1, (name, anchor)
            picked.append(meas[idx])
            idx += 1
        bad_ind = [(m[0], m[3], ind) for m, (g, t, ind, a) in zip(picked, rows)
                   if t in ("text", "cont", "item") and abs(m[3] - ind) > 3]
        meta.append((name, len(rows), bad_ind))
        for i, (gap, t, ind, anchor) in enumerate(rows):
            if gap is None:
                continue
            A.append([1] + [gap.count(n) for n in NAMES[1:]])
            y.append(picked[i][0] - picked[i - 1][0])
    return np.array(A, float), np.array(y, float), meta


if __name__ == "__main__":
    A, y, meta = collect()
    for name, n, bad in meta:
        print(f"{name}: {n} dong khop cau truc; thut le sai: {bad}")
    sol, *_ = np.linalg.lstsq(A, y, rcond=None)
    spec = np.array([SPEC[n] / PX for n in NAMES])
    print(f"\n{len(y)} khoang duoc khop")
    print(f"{'hang so':11s} {'dac ta bp':>9s} {'khop px':>8s} {'khop bp':>8s} {'so mau':>6s}")
    for i, n in enumerate(NAMES):
        print(f"{n:11s} {SPEC[n]:9.2f} {sol[i]:8.2f} {sol[i] * PX:8.2f} {int((A[:, i] > 0).sum()):6d}")
    for lab, p in [("dac ta", spec), ("khop", sol)]:
        r = A @ p - y
        print(f"sai so tung khoang ({lab}): trung binh {r.mean():+.2f} px, |max| {np.abs(r).max():.2f} px")

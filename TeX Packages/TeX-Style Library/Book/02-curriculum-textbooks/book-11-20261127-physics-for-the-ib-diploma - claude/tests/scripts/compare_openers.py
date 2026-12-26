"""Giai doan 8: cac khoi mo trang so voi trang goc (iv, vii, trang 1).

Cung mot ham do cho anh goc va anh dung. Thieu hay THUA mot thanh phan deu truot.

Cong dat:
  IoU khoi mau (lap lo chu)          >= 0.98   (Blueprint 7.4)
  mep khoi                           <= 2 px
  baseline (tieu de, so, y, muc)     <= 2 px
  chu: mep trai muc                  <= 3 px;  be rong muc tieu de <= 6 px
  chu so, nhan ESSENTIAL IDEAS: chieu cao <= 3 px, be rong muc nhan <= 6 px
  rule day: mep <= 2 px; IoU >= 0.90 (net cao 5 px: lech 1 hang mat 0.2)
  o bullet                           <= 2 px
KHONG so: hinh chu so (font khac: "1" goc khong co chan), chu cua y va idea.
"""
import sys

import numpy as np

from compare import BUILD, reference, render
from opener_measure import (GRAY, GREEN, baseline, block, coloured, dark, essential,
                            ink_box, iou, mask, text_lines, white)
from reportlog import rec, rec_iou

PAGES = {"op-ch1": (10, GREEN), "op-iv": (4, GRAY), "op-vii": (7, GRAY)}
KNOWN = {}


def main():
    total = failed = known = 0
    for name, (pdf, colour) in PAGES.items():
        path = BUILD / f"{name}.pdf"
        if not path.exists():
            print(f"  {name}: KHONG CO PDF  TRUOT")
            failed += 1
            continue
        src, our = reference(pdf), render(path)
        msgs = []

        def check(label, got, want, tol):
            nonlocal total, failed, known
            total += 1
            rec(pdf, label, got, want,
                got is not None and want is not None and abs(got - want) <= tol,
                KNOWN.get((name, label)))
            if got is not None and want is not None and abs(got - want) <= tol:
                return
            if (name, label) in KNOWN:
                known += 1
                msgs.append(f"{label}: goc {want} dung {got}  (ngoai le: {KNOWN[name, label]})")
            else:
                failed += 1
                msgs.append(f"{label}: goc {want} dung {got}  TRUOT")

        def at_least(label, got, want):
            nonlocal total, failed
            total += 1
            ok = got >= want
            rec_iou(pdf, label, got, ok)
            failed += not ok
            msgs.append(f"[do] {label} IoU {got:.3f}" + ("" if ok else f" < {want}  TRUOT"))

        def box_check(label, got, want, tols):
            if got is None or want is None:
                check(label + " ton tai", None, 1, 0)
                return
            for k, (part, tol) in enumerate(zip(("trai", "phai", "dinh", "day"), tols)):
                if tol is not None:
                    check(f"{label} {part}", got[k], want[k], tol)

        (bs, ms), (bo, mo) = block(src, colour), block(our, colour)
        box_check("khoi", bo, bs, (2, 2, 2, 2))
        at_least("khoi mo", iou(ms, mo), 0.98)
        if name == "op-ch1":
            area = (bs[0] + 3, 40, bs[1] - 3, 238)
            ds, do = ink_box(src, area, white), ink_box(our, area, white)
            check("chu so cao", do[3] - do[2], ds[3] - ds[2], 3)
            check("chu so tam x", (do[0] + do[1]) / 2, (ds[0] + ds[1]) / 2, 3)
            check("chu so baseline", do[3], ds[3], 2)
            area, test = (380, 150, 1450, 240), coloured(GREEN)
        else:
            area = (397 if name == "op-vii" else 400, 150, 900, 250)
            test = coloured(GRAY)
            if name == "op-vii":          # bo phan khoi xam de lay muc chu
                area = (400, 150, 900, 250)
        ts, to = ink_box(src, area, test), ink_box(our, area, test)
        check("tieu de mep trai", to[0], ts[0], 3)
        check("tieu de be rong", to[1] - to[0], ts[1] - ts[0], 6)
        check("tieu de baseline", baseline(our, area, test), baseline(src, area, test), 2)
        if name == "op-vii":
            ls = text_lines(src, (385, 265, 1450, 390), dark)[:4]
            lo = text_lines(our, (385, 265, 1450, 390), dark)[:4]
            check("so dong than", len(lo), len(ls), 0)
            # mau chu than: muc dam nhat phai den nhu ban goc (loi mau tran)
            def darkest(a):
                reg = a[265:390, 385:1450].reshape(-1, 3)
                return float(np.sort(reg.sum(1))[:150].mean())
            check("than: do dam muc", darkest(our), darkest(src), 70)
            for i, (s, o) in enumerate(zip(ls, lo)):
                check(f"than dong {i} baseline", o[0], s[0], 2)
                check(f"than dong {i} mep trai", o[1], s[1], 3)
        if name == "op-ch1":
            hs, ss, rs, bul_s = essential(src)
            ho, so, ro, bul_o = essential(our)
            box_check("tab+thanh", ho, hs, (2, 2, 2, 2))
            at_least("tab+thanh", iou(ss, so), 0.98)
            check("so rule day", len(ro), len(rs), 0)
            if len(ro) == len(rs) == 1:
                box_check("rule day", ro[0], rs[0], (2, 2, 2, 2))
                a, b = rs[0], ro[0]
                m1, m2 = (np.zeros(src.shape[:2], bool) for _ in range(2))
                m1[a[2]:a[3], a[0]:a[1]] = True
                m2[b[2]:b[3], b[0]:b[1]] = True
                at_least("rule day", iou(m1, m2), 0.90)
            # chu nhan: muc trang NAM TRONG tab
            def label(a, solid):
                inner = np.zeros_like(solid)
                inner[290:332, 395:786] = True
                ys, xs = np.where(white(a) & solid & inner)
                return (xs.min(), xs.max() + 1, ys.min(), ys.max() + 1)
            ks, ko = label(src, ss), label(our, so)
            check("nhan mep trai", ko[0], ks[0], 3)
            check("nhan be rong", ko[1] - ko[0], ks[1] - ks[0], 6)
            check("nhan cao", ko[3] - ko[2], ks[3] - ks[2], 3)
            check("nhan baseline", ko[3], ks[3], 2)
            check("so o bullet", len(bul_o), len(bul_s), 0)
            for i, (s, o) in enumerate(zip(bul_s, bul_o)):
                box_check(f"bullet {i}", o, s, (2, 2, 2, 2))
            for tag, area, test in (
                    ("y", (412, 340, 1450, 575), dark),
                    ("muc", (380, 620, 1450, 750), lambda q: (765 - q.sum(2)) > 250),
                    ("H2 va than", (420, 765, 1450, 815), dark)):
                ls, lo = text_lines(src, area, test), text_lines(our, area, test)
                check(f"{tag}: so dong", len(lo), len(ls), 0)
                for i, (s, o) in enumerate(zip(ls, lo)):
                    check(f"{tag} dong {i} baseline", o[0], s[0], 2)
                    check(f"{tag} dong {i} mep trai", o[1], s[1], 3)
        bad = [m for m in msgs if "TRUOT" in m]
        print(f"  {name:8s} {'DAT' if not bad else 'TRUOT'}")
        for m in msgs:
            print("        " + m)
    print(f"  {total} phep do, {failed} truot, {known} ngoai le nguon")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

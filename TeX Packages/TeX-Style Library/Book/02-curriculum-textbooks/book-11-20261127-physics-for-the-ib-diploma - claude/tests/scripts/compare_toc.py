"""Giai doan 9: muc luc so voi trang iv, v, vi (nhip VR-01..14).

Cung mot ham do cho anh goc va anh dung. So dong chu va so nhan phai BANG NHAU
(thieu hay thua deu truot).

Cong dat (px):
  baseline moi dong          <= 2
  mep trai chu               <= 3
  loai mau cua dong          phai trung (den / xam / mau chu ky / xanh URL)
  so trang: co hay khong     phai trung; mep phai <= 4 (dem ben chu so khac font)
  nhan mau: 4 mep            <= 2; mau sai khac <= 40
  chu "Option X": tam x, y   <= 3
KHONG so: noi dung chu (chu gia), be rong dong.
"""
import sys

import numpy as np

from compare import BUILD, reference, render
from toc_measure import rows, tab_text, tabs
from reportlog import rec, rec_iou

# ten: (trang PDF, parity, y0 cua vung do)
PAGES = {"toc-iv": (4, 0, 260), "toc-v": (5, 1, 170), "toc-vi": (6, 0, 170)}
COLOURS = {"den": (0, 0, 0), "xam": (108, 108, 111), "C1": (100, 180, 40),
           "C2": (0, 152, 56), "C3": (1, 156, 172), "C4": (1, 91, 170),
           "C5": (95, 90, 160), "C6": (102, 42, 132), "C7": (173, 0, 19),
           "C8": (232, 87, 20)}
KNOWN = {}


def kind(c):
    return min(COLOURS, key=lambda k: sum(abs(a - b) for a, b in zip(c, COLOURS[k])))


def has_url(a, row):
    part = a[row[0] - 18:row[0] + 4, row[1]:row[2]]
    blue = np.abs(part - np.array((0, 158, 231))).sum(2) < 90
    return int(blue.sum()) > 60


def main():
    total = failed = known = 0
    for name, (pdf, par, y0) in PAGES.items():
        path = BUILD / f"{name}.pdf"
        if not path.exists():
            print(f"  {name}: KHONG CO PDF  TRUOT")
            failed += 1
            continue
        src, our = reference(pdf), render(path)
        msgs = []
        dmax = 0

        def check(label, ok, got, want):
            nonlocal total, failed, known
            total += 1
            rec(pdf, label, got, want, ok, KNOWN.get((name, label)))
            if ok:
                return
            if (name, label) in KNOWN:
                known += 1
                msgs.append(f"{label}: goc {want} dung {got} (ngoai le: {KNOWN[name, label]})")
            else:
                failed += 1
                msgs.append(f"{label}: goc {want} dung {got}  TRUOT")

        def near(label, got, want, tol):
            check(label, abs(got - want) <= tol, got, want)

        rs, ro = rows(src, par, y0), rows(our, par, y0)
        check("so dong", len(rs) == len(ro), len(ro), len(rs))
        if len(rs) == len(ro):
            for i, (s, o) in enumerate(zip(rs, ro)):
                near(f"dong {i} baseline", o[0], s[0], 2)
                dmax = max(dmax, abs(o[0] - s[0]))
                if s[1] is not None and o[1] is not None:
                    near(f"dong {i} mep trai", o[1], s[1], 3)
                    # dong co URL tron hai mau: chi doi hoi ca hai cung co mau URL
                    us, uo = has_url(src, s), has_url(our, o)
                    check(f"dong {i} co URL", us == uo, uo, us)
                    if not us:
                        check(f"dong {i} loai mau", kind(s[3]) == kind(o[3]),
                              kind(o[3]), kind(s[3]))
                check(f"dong {i} co so trang", (s[4] is None) == (o[4] is None),
                      o[4], s[4])
                if s[4] and o[4]:
                    near(f"dong {i} so trang mep phai", o[4][1], s[4][1], 4)
        ts, to = tabs(src, par), tabs(our, par)
        check("so nhan mau", len(ts) == len(to), len(to), len(ts))
        if len(ts) == len(to):
            for i, (s, o) in enumerate(zip(ts, to)):
                for k, part in enumerate(("trai", "phai", "dinh", "day")):
                    near(f"nhan {i} {part}", o[k], s[k], 2)
                check(f"nhan {i} mau", sum(abs(a - b) for a, b in zip(s[4], o[4])) <= 40,
                      o[4], s[4])
                a, b = tab_text(src, s), tab_text(our, o)
                check(f"nhan {i} co chu", (a is None) == (b is None), b, a)
                if a and b:
                    near(f"nhan {i} chu tam x", (b[0] + b[1]) / 2, (a[0] + a[1]) / 2, 3)
                    near(f"nhan {i} chu tam y", (b[2] + b[3]) / 2, (a[2] + a[3]) / 2, 3)
        bad = [m for m in msgs if "TRUOT" in m]
        print(f"  {name:7s} {len(rs)} dong, {len(ts)} nhan, baseline lech toi da {dmax} px  "
              f"{'DAT' if not bad else 'TRUOT'}")
        for m in msgs[:40]:
            print("        " + m)
    print(f"  {total} phep do, {failed} truot, {known} ngoai le nguon")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

"""Giai doan 7: bang, hinh, do thi so voi trang goc.

Cung mot ham do cho anh goc va anh dung. Thieu hay THUA mot rule, mot dong o bang,
mot o vuong deu tinh la truot (khong bo qua am tham).

Cong dat (px):
  rule bang      : so luong bang nhau; mep trai, phai <= 2; tam so voi rule DAU <= 1;
                   be day <= 0.6; rule dau (diem neo) <= 1.5
  dong trong o   : so luong bang nhau; baseline <= 2; goc chu <= 4 (hinh chu khac font)
  o vuong        : x, y <= 2
  hinh (khoi xam): do trong o vuong; kich thuoc hinh la DAU VAO nen khong so
  hinh ben       : mep trai chu M4 <= 3; mep phai chu M5, M6 cach hinh >= 15
  do thi         : rong, cao vung luoi <= 2; buoc luoi chinh <= 1; mep trai truc <= 8;
                   dinh luoi <= 3

KNOWN = ngoai le nguon, van in ra va dem rieng. KHONG so: noi dung hinh, chu trong o
ngoai goc trai, khoang cach truoc/sau bang (nguon khong deu; in de tham khao).
"""
import sys

import numpy as np

from compare import BUILD, reference, render
from lines import lines
from margin_measure import squares
from table_measure import cell_lines, rules
from reportlog import rec, rec_iou

RED = (224, 0, 27)
WE = (34, 34, 130)

# ten: (trang PDF, vung rule, [vung dong o], so o vuong lay)
TABLES = {
    "tf-2":   (11, (380, 730, 1500, 1150), [(425, 757, 700, 1127), (700, 757, 1000, 1127)]),
    "tf-3":   (12, (380, 640, 830, 1450), [(392, 669, 515, 1070)]),
    "tf-5a":  (14, (380, 440, 830, 905), [(392, 459, 650, 892), (692, 459, 823, 892)]),
    "tf-5b":  (14, (130, 930, 1420, 1390), [(150, 948, 560, 1381), (600, 948, 759, 1381),
                                            (786, 948, 1190, 1381), (1200, 948, 1402, 1381)]),
    "tf-114": (123, (380, 1405, 1100, 1735), [(425, 1431, 700, 1719), (743, 1431, 1080, 1719)]),
}
# o vuong chu thich cho moi trang: [(x, y) tren anh goc]; None = tim tu dong
SQUARES = {
    "tf-2": (11, [(181, 754)]), "tf-3": (12, None), "tf-5a": (14, [(149, 457)]),
    "tf-5b": (14, [(149, 1407), (785, 1407)]), "tf-114": (123, [(182, 1430)]),
    "fg-m1a": (22, [(148, 959)]), "fg-m1b": (23, [(182, 1116)]),
    "fg-m2": (21, [(181, 1706)]), "fg-m2p": (128, [(765, 1505), (153, 1506)]),
    "fg-m2c": (123, [(425, 697), (966, 699)]), "fg-m3": (24, [(141, 1214)]),
    "fg-m4": (118, [(149, 519)]), "fg-m5a": (25, [(990, 1330)]),
    "fg-m5b": (26, [(966, 1338)]), "fg-m6": (27, [(936, 473)]),
}
# (trang thu, nhan phep do): ly do
KNOWN = {
    ("tf-3", "cot 0 dong 3 baseline"):
        "phep do tren anh goc bi lech vi o co nhieu chu duoi (hang ke ben dung nhip)",
    ("fg-m2p", "o vuong 0 x"): "trang 119 thut o chu thich 3 px so voi mep hinh",
    ("fg-m2p", "o vuong 1 x"): "trang 119 thut o chu thich 2-3 px so voi mep hinh",
}
# cot so canh theo hang don vi: goc chu doi theo so chu so, chi so baseline
RAGGED = {("tf-114", 1)}
GRAPHS = {
    # ten: (trang PDF, vung do (x0, y0, x1, y1))
    "fg-m1a": (22, (420, 950, 1070, 1445)),
    "fg-m1b": (23, (460, 1110, 1120, 1795)),
}


def runs(v, off=0):
    g = []
    for i in np.where(v)[0]:
        if g and i - g[-1][-1] <= 1:
            g[-1].append(int(i))
        else:
            g.append([int(i)])
    return [(float(np.mean(q)) + off + 0.5, len(q)) for q in g]


def grid(a, area):
    """Vung luoi cua do thi: (truc trai x, mep phai, mep tren, truc duoi y, buoc chinh)."""
    x0, y0, x1, y1 = area
    s = a[y0:y1, x0:x1]
    cyan = (s[..., 2] - s[..., 0] > 20) & (s[..., 1] - s[..., 0] > 6)
    black = s.sum(2) < 220
    cols = runs(cyan.sum(0) > s.shape[0] * 0.45, x0)
    rows = runs(cyan.sum(1) > s.shape[1] * 0.45, y0)
    bc = runs(black.sum(0) > s.shape[0] * 0.45, x0)
    br = runs(black.sum(1) > s.shape[1] * 0.45, y0)
    if not (cols and rows and bc and br):
        return None
    left, bottom = bc[0][0], br[-1][0]
    # vach chia nho ra ngoai truc tung = vi tri cac duong luoi chinh theo y
    ax = int(left) - x0 - 5
    # vach chia manh, khu rang cua: nguong nong hon truc
    ticks = [t[0] for t in runs(s[:, ax].sum(1) < 500, y0)]
    step = None
    if len(ticks) >= 3:
        d = np.diff(ticks)
        unit = d.min()
        step = float((ticks[-1] - ticks[0]) / sum(round(v / unit) for v in d))
    return dict(left=left, right=cols[-1][0], top=rows[0][0], bottom=bottom, step=step)


def main():
    total = failed = known = 0
    for name, (pdf, sqsrc) in SQUARES.items():
        path = BUILD / f"{name}.pdf"
        if not path.exists():
            print(f"  {name}: KHONG CO PDF  TRUOT")
            failed += 1
            continue
        our = render(path)
        src = reference(pdf)
        msgs = []

        def check(label, got, want, tol):
            nonlocal total, failed, known
            total += 1
            rec(pdf, label, got, want, abs(got - want) <= tol, KNOWN.get((name, label)))
            if abs(got - want) <= tol:
                return
            if (name, label) in KNOWN:
                known += 1
                msgs.append(f"{label}: goc {want:.1f} dung {got:.1f}  (ngoai le nguon: "
                            f"{KNOWN[name, label]})")
            else:
                failed += 1
                msgs.append(f"{label}: goc {want:.1f} dung {got:.1f}  TRUOT")

        def same_count(label, got, want):
            nonlocal total, failed
            total += 1
            if got != want:
                failed += 1
                msgs.append(f"{label}: so luong goc {want} dung {got}  TRUOT")
                return False
            return True

        n0 = total
        if name in TABLES:
            _, area, cells = TABLES[name]
            rs, ro = rules(src, area), rules(our, area)
            if same_count("so rule", len(ro), len(rs)):
                first = {}
                dmax = 0.0
                for i, (s, o) in enumerate(zip(rs, ro)):
                    key = s[0] // 40
                    first.setdefault(key, (s[2], o[2]))
                    check(f"rule {i} trai", o[0], s[0], 2)
                    check(f"rule {i} phai", o[1], s[1], 2)
                    if first[key] == (s[2], o[2]):
                        check(f"rule {i} dau y", o[2], s[2], 1.5)
                    d = (o[2] - first[key][1]) - (s[2] - first[key][0])
                    dmax = max(dmax, abs(d))
                    check(f"rule {i} y tuong doi", o[2] - first[key][1], s[2] - first[key][0], 1.0)
                    check(f"rule {i} day", o[3], s[3], 0.6)
                msgs.append(f"[so do] {len(rs)} rule, lech tuong doi lon nhat {dmax:.2f} px")
            for k, c in enumerate(cells):
                ls, lo = cell_lines(src, c), cell_lines(our, c)
                if same_count(f"cot {k}: so dong", len(lo), len(ls)):
                    for i, (s, o) in enumerate(zip(ls, lo)):
                        check(f"cot {k} dong {i} baseline", o[0], s[0], 2)
                        if (name, k) not in RAGGED:
                            check(f"cot {k} dong {i} goc", o[1], s[1], 4)
        if name in GRAPHS:
            _, area = GRAPHS[name]
            gs, go = grid(src, area), grid(our, area)
            if gs is None or go is None:
                same_count("luoi do thi", int(go is not None), int(gs is not None) or 1)
            else:
                check("luoi rong", go["right"] - go["left"], gs["right"] - gs["left"], 2)
                check("luoi cao", go["bottom"] - go["top"], gs["bottom"] - gs["top"], 2)
                check("buoc chinh", go["step"] or 0, gs["step"] or -9, 1)
                check("truc trai x", go["left"], gs["left"], 8)
                check("dinh luoi y", go["top"], gs["top"], 3)
                msgs.append("[so do] truc trai lech %+.1f px (phu thuoc be rong nhan)"
                            % (go["left"] - gs["left"]))
        # o vuong chu thich (mau do; M6 trong Worked example la mau hop)
        colour = WE if name == "fg-m6" else RED
        found = [q for q in squares(our, colour)]
        if sqsrc is None:
            sqsrc = [(q[0], q[1]) for q in squares(src, colour)]
        if same_count("so o vuong", len(found), len(sqsrc)):
            fs = sorted(found, key=lambda q: (q[0], q[1]))
            for i, (s, o) in enumerate(zip(sorted(sqsrc), fs)):
                check(f"o vuong {i} x", o[0], s[0], 2)
                check(f"o vuong {i} y", o[1], s[1], 2)
        # bo tri chu canh hinh
        if name == "fg-m4":
            xs = [l[3] for l in lines(our, 109, 180, 500) if l[3] > 150]
            check("chu cot hep: mep trai", min(xs) if xs else -999, 238, 3)
        if name in ("fg-m5a", "fg-m5b"):
            g = _grey(our)
            part = our[g[2]:g[3], 380:g[0] - 1]
            ink = np.where(((765 - part.sum(2)) > 250).any(0))[0]
            gap = g[0] - (380 + int(ink.max()) + 1) if len(ink) else -1
            total += 1
            if not gap >= 15:
                failed += 1
                msgs.append(f"khe chu -> hinh {gap} px  TRUOT")
            else:
                msgs.append(f"[so do] khe chu -> hinh {gap} px")
        bad = [m for m in msgs if "TRUOT" in m]
        print(f"  {name:8s} {total - n0:4d} phep do  {'DAT' if not bad else 'TRUOT'}")
        for m in msgs:
            print("        " + m)
    print(f"  {total} phep do, {failed} truot, {known} ngoai le nguon")
    return 1 if failed else 0


def _grey(a):
    """Hop cua khoi xam (hinh gia) lon nhat: (x0, x1, y0, y1)."""
    m = (np.abs(a - 219).sum(2) < 12)
    ys = np.where(m.sum(1) > 80)[0]
    xs = np.where(m.sum(0) > 40)[0]
    return int(xs.min()), int(xs.max()) + 1, int(ys.min()), int(ys.max()) + 1


if __name__ == "__main__":
    sys.exit(main())

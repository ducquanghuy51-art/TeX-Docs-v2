"""Giai doan 6: hinh hoc cong thuc so voi trang goc (them vao phep "so bang mat").

Dung CUNG MOT ham do cho hai anh.
  vach phan so : so luong bang nhau; y +-2; tu, mau +-2
  baseline     : dong chinh cua cong thuc va dong chu ke can +-2
  dai nhan     : 4 mep +-2
Vi tri NGANG cua vach va be rong phu thuoc FONT (cong don do rong chu dung truoc):
chi BAO CAO lech, khong tinh dat/truot (Blueprint 7.4, GD6: ghi sai lech font).
"""
import sys

from box_measure import regions
from compare import BUILD, reference, render
from math_measure import baseline, fraction, ink_mask, rules, tallest_bottom
from reportlog import rec, rec_iou

# ten: (trang in, vung do vach, [(y goc, x0, x1)] cua tung dong can so)
CASES = {
    "mt-115": (115, (391, 240, 900, 320), [(231, 391, 450), (283, 427, 462), (337, 391, 480)]),
    "mt-14": (14, (424, 490, 1100, 560),
              [(480, 424, 480), (533, 460, 560), (588, 460, 560), (630, 424, 520),
               (754, 424, 520), (807, 460, 560), (861, 460, 560), (914, 424, 520)]),
    "mt-16": (16, (424, 1420, 640, 1490),
              [(1405, 424, 500), (1458, 460, 530), (1512, 460, 560), (1565, 424, 520),
               (1777, 424, 520), (1830, 460, 640)]),
    "mt-band1": (11, None, [(1452, 470, 520)]),
    "mt-band2": (11, (440, 1580, 1000, 1650), [(1622, 470, 520)]),
    "mt-band3": (11, (440, 1736, 1000, 1806), [(1779, 470, 520)]),
    "mt-box116": (116, (468, 340, 900, 590),
                  [(376, 505, 530), (424, 468, 530), (458, 505, 560), (506, 468, 520),
                   (539, 505, 530), (588, 505, 600)]),
}
BOXES = {"mt-band1": ("band", 1423), "mt-band2": ("band", 1577), "mt-band3": ("band", 1733),
         "mt-box116": ("wefill", 334)}
# phan so Delta-y / y: tu do bang chu Delta; MAU chi co chu "y" (khong co chu nao
# ngoi tren baseline, net duoi dut khi do) -> KHONG DO DUOC, khong tinh vao so dat
DESCENDER = {("mt-band2", 1), ("mt-band3", 0)}
KNOWN = {
    ("mt-14", "dong@630"): "p14: dong chu sau cong thuc chi cach 42 px; moi mau khac 53-55",
}


def line_at(a, y, x0, x1):
    m = ink_mask(a)[y - 20:y + 7, x0:x1]
    b = baseline(m)
    return None if b is None else y - 20 + b


def frac_list(a, area):
    out = []
    if area is None:
        return out
    for r in rules(a, area):
        num, den, _ = fraction(a, r)
        if num is not None and den is not None and -24 < num < -2 and 12 < den < 40:
            out.append((r, num, den))
    return sorted(out, key=lambda f: (round(f[0][2] / 20), f[0][0]))


def main(verbose=False):
    total = bad = known = unmeasured = 0
    for name, (page, area, checks) in CASES.items():
        ref, out = reference(page + 9), render(BUILD / (name + ".pdf"))
        res, widths, xs = [], [], []
        fr, fo = frac_list(ref, area), frac_list(out, area)
        res.append(("so vach phan so", len(fr), len(fo), len(fr) == len(fo)))
        for i, ((r, rn, rd), (o, on, od)) in enumerate(zip(fr, fo)):
            res.append(("vach%d y" % i, round(r[2], 1), round(o[2], 1), abs(r[2] - o[2]) <= 2))
            if (name, i) in DESCENDER:
                rn, on = tallest_bottom(ref, r), tallest_bottom(out, o)
                unmeasured += 1
            else:
                res.append(("vach%d mau" % i, round(rd, 1), round(od, 1), abs(rd - od) <= 2))
            res.append(("vach%d tu" % i, round(rn, 1), round(on, 1), abs(rn - on) <= 2))
            widths.append((o[1] - o[0]) - (r[1] - r[0]))
            xs.append(o[0] - r[0])
        for y, x0, x1 in checks:
            a, b = line_at(ref, y, x0, x1), line_at(out, y, x0, x1)
            res.append(("dong@%d" % y, a, b, a is not None and b is not None and abs(a - b) <= 2))
        if name in BOXES:
            key, top = BOXES[name]
            rb = [b for b in regions(ref, key) if abs(b[1] - top) < 12]
            ob = [b for b in regions(out, key) if abs(b[1] - top) < 12]
            if not rb or not ob:
                res.append(("hop", rb, ob, False))
            else:
                for lab, a, b in zip(("left", "top", "right", "bottom"), rb[0], ob[0]):
                    res.append(("box " + lab, a, b, abs(a - b) <= 2))
        for r in res:
            rec(page + 9, r[0], r[2], r[1], r[3], KNOWN.get((name, r[0])))
        fails = [r for r in res if not r[3]]
        real = [r for r in fails if (name, r[0]) not in KNOWN]
        total += len(res)
        bad += len(real)
        known += len(fails) - len(real)
        w = ("[font] vach lech ngang %s, be rong %s px" % (xs, widths)) if widths else ""
        print("%-10s %2d phep do  %-18s %s" % (
            name, len(res), "DAT" if not fails else
            ("NGOAI LE NGUON" if not real else "TRUOT %d" % len(real)), w))
        for r in (res if verbose else fails):
            tag = "" if r[3] else ("  [ngoai le: %s]" % KNOWN[(name, r[0])]
                                   if (name, r[0]) in KNOWN else "  <-- LECH")
            print("     %-16s goc %s dung %s%s" % (r[0], r[1], r[2], tag))
    print("\n%d phep do, %d truot, %d ngoai le nguon, %d mau so khong do duoc (chi co chu y)"
          % (total, bad, known, unmeasured))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main("-v" in sys.argv) else 0)

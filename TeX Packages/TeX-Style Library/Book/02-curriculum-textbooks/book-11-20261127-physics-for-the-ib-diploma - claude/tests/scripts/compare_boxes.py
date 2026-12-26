"""Nghiem thu Giai doan 5: hop dung cua class so voi hop tren trang goc.

Dung CUNG MOT ham do (box_measure) cho hai anh. Nguong (Blueprint 7.4):
  mep hop va baseline : +-2 px ; x dau dong : +-3 px (chu gia khac chu cai dau)
  nen phang           : IoU >= 0.98
Chay: python compare_boxes.py [-v]
"""
import sys

import numpy as np

from box_measure import FILL, fill_mask, frame, frame_tops, inner_lines, regions, solid
from compare import BUILD, reference, render
from reportlog import rec, rec_iou

TOL_Y, TOL_X, IOU_MIN = 2, 3, 0.98
# khung co hinh o nua phai: chi do dong chu o nua trai (be rong px)
LEFT_ONLY = {"bx-we18": 440, "bx-q112": 590}
# dong "goc" thuc ra la anh, chu thich le hoac khoi dong dinh anh (khong mo phong)
REF_ART = {"bx-q112": ((551, 773),),      # truc do thi va chu thich hinh
           "bx-panel113": ((459, 459), (913, 913)),
           "bx-panel118": ((748, 748), (1138, 1199))}
# hang bi anh che trong hop goc (bo khoi IoU)
SKIP = {"bx-panel118": ((730, 1180),)}

# ten: (trang in, [(loai, y dinh)], tuy chon)
CASES = {
    "bx-q116": (116, [("q", 1048)]),
    "bx-q6": (6, [("q", 479)]),
    "bx-q118": (118, [("q", 181)]),
    "bx-we6": (6, [("weframe", 181), ("wefill", 282)]),
    "bx-we11": (11, [("weframe", 181), ("wefill", 334)]),
    "bx-we18": (18, [("weframe", 181), ("wefill", 412)]),
    "bx-we4": (4, [("weframe", 181), ("wefill", 395)]),
    "bx-we10": (10, [("weframe", 995), ("wefill", 1174)]),
    "bx-q112": (112, [("q", 181)]),
    "bx-tok18": (18, [("tok", 633)]),
    "bx-tok111": (111, [("tok", 1641)]),
    "bx-banddef": (111, [("band", 409)]),
    "bx-bandchain": (11, [("band", 1423)]),
    "bx-panel113": (113, [("panel", 181)]),
    "bx-panel118": (118, [("panel", 470)]),
}
# Ngoai le NGUON: trang goc lech khoi chinh quy tac cua no (cung loai hop, mau khac).
# khoa: (ten, loai, phep do) ; gia tri: ly do
KNOWN = {
    ("bx-we6", "weframe", "bottom"): "p6: day khung cach panel 11 px; cac mau khac 15-20",
    ("bx-we11", "wefill", "bottom"): "p11: dem day panel 22 px; p6/p18/p116 la 14-15",
    ("bx-we11", "wefill", "IoU"): "he qua cua day panel p11",
    ("bx-we11", "weframe", "bottom"): "he qua cua day panel p11",
    ("bx-q6", "q", "bottom"): "p6: dem day 18 px; p116/p118 la 14",
    ("bx-tok111", "tok", "IoU"): "he qua cua dem day p111",
    ("bx-tok111", "tok", "bottom"): "p111: dem day 22 px; cac mau khac 15-16",
    ("bx-panel113", "panel", "bottom"): "p113: dem day 28 px; p118 la 16",
    ("bx-we4", "weframe", "x@292"): "dong cong thuc mo dau bang P nghieng (dem ben khac font)",
    ("bx-we4", "weframe", "x@512"): "dong mo dau bang chu i (dem ben khac font thay the)",
    ("bx-we4", "wefill", "x@512"): "dong mo dau bang chu i (dem ben khac font thay the)",
    ("bx-q112", "q", "bottom"): "p112: chieu cao hop do chu thich hinh ben phai quyet dinh",
    ("bx-q112", "q", "IoU"): "he qua cua day hop p112",
}


def find(a, kind, top):
    if kind == "weframe":
        tops = [y for y in frame_tops(fill_mask(a, kind)) if abs(y - top) < 12]
        return frame(a, top) if tops else None
    c = [b for b in regions(a, kind) if abs(b[1] - top) < 12]
    return min(c, key=lambda b: abs(b[1] - top)) if c else None


def lines_of(a, kind, box, width=None):
    if kind == "weframe":
        xlim = (box[0], box[0] + width) if width else None
        return inner_lines(a, box, (255, 255, 255), inset=5 if xlim else 4, xlim=xlim)
    if width:           # chi nua trai (nua phai la anh)
        return inner_lines(a, box, FILL[kind], inset=5, xlim=(box[0], box[0] + width))
    return inner_lines(a, box, FILL[kind])


def run(m):
    """So pixel lien tiep dung mau ke tu dau mang."""
    return int(np.argmin(np.r_[m, False]))


def frame_parts(a, box):
    """Nhan navy goc tren-trai (rong, cao) va be day net khung trai."""
    x0, y0, x1, y1 = box
    m = fill_mask(a, "weframe")
    return (("label_w", 8 + run(m[y0 + 5, x0 + 8:x1])), ("label_h", run(m[y0:y1, x0 + 6])),
            ("stroke", run(m[(y0 + y1) // 2, x0:x0 + 20])))


def iou(ref, out, kind, box, skip=None):
    a, b = solid(ref, kind, box), solid(out, kind, box)
    for y0, y1 in SKIP.get(skip, ()):   # hang co anh: khong phai nen phang
        a[y0 - box[1] + 6:y1 - box[1] + 6] = False
        b[y0 - box[1] + 6:y1 - box[1] + 6] = False
    return (a & b).sum() / max(1, (a | b).sum())


def main(verbose=False):
    n = bad = known = 0
    for name, (page, boxes) in CASES.items():
        ref = reference(page + 9)
        out = render(BUILD / (name + ".pdf"))
        for kind, top in boxes:
            rb, ob = find(ref, kind, top), find(out, kind, top)
            if rb is None or ob is None:
                print("%-13s %-8s KHONG TIM THAY hop (goc %s, dung %s)" % (name, kind, rb, ob))
                bad += 1
                continue
            res = []
            for label, r, o, tol in zip(("left", "top", "right", "bottom"), rb, ob,
                                        (TOL_Y,) * 4):
                res.append((label, r, o, abs(r - o) <= tol))
            # IoU: luoi 1px o mep lam IoU cua hop rat thap tut manh -> van giu nguong
            if kind == "weframe":      # net manh: so kich thuoc, khong dung IoU
                v = float("nan")
                for (label, r), (_, o) in zip(frame_parts(ref, rb), frame_parts(out, ob)):
                    res.append((label, r, o, abs(r - o) <= (1 if label == "stroke" else TOL_Y)))
            else:
                v = iou(ref, out, kind, rb, name)
                res.append(("IoU", IOU_MIN, round(float(v), 4), v >= IOU_MIN))
            # dong chu: ghep moi dong cua ban dung voi dong goc gan nhat
            w = LEFT_ONLY.get(name)
            rl, ol = lines_of(ref, kind, rb, w), lines_of(out, kind, ob, w)
            matched = 0
            for y, x in ol:
                c = [(abs(ry - y), ry, rx) for ry, rx in rl if abs(ry - y) <= 8]
                if not c:   # dong cua ban dung KHONG co dong goc tuong ung: TRUOT
                    res.append(("le@%d" % y, "-", y, False))
                    continue
                _, ry, rx = min(c)
                matched += 1
                res.append(("base@%d" % ry, ry, y, abs(ry - y) <= TOL_Y))
                res.append(("x@%d" % ry, rx, x + ob[0] - rb[0], abs(rx - x - ob[0] + rb[0]) <= TOL_X))
            # chieu nguoc lai: moi dong goc phai co dong dung, tru dong dinh anh/chu thich
            for ry, rx in rl:
                if any(abs(y - ry) <= 8 for y, _ in ol):
                    continue
                if not any(a <= ry <= b for a, b in REF_ART.get(name, ())):
                    res.append(("thieu@%d" % ry, ry, "-", False))
            for r in res:
                exc = KNOWN.get((name, kind, r[0]))
                if r[0] == "IoU":
                    rec_iou(page + 9, f"hop {kind}", r[2], r[3], exc)
                else:
                    rec(page + 9, f"hop {kind} {r[0]}", r[2], r[1], r[3], exc)
            fails = [r for r in res if not r[3]]
            real = [r for r in fails if (name, kind, r[0]) not in KNOWN]
            n += len(res)
            bad += len(real)
            known += len(fails) - len(real)
            dy = [abs(r[2] - r[1]) for r in res if r[0].startswith("base")]
            print("%-13s %-8s hop goc %s dung %s | dong khop %d/%d (goc %d) lech max %s | IoU %.4f | %s"
                  % (name, kind, rb, ob, matched, len(ol), len(rl), max(dy) if dy else "-", v,
                     "DAT" if not fails else ("NGOAI LE NGUON" if not real else "TRUOT %d" % len(real))))
            for r in (res if verbose else fails):
                print("      %-12s goc %s dung %s%s" % (r[0], r[1], r[2],
                      "" if r[3] else ("  [ngoai le: %s]" % KNOWN[(name, kind, r[0])]
                                       if (name, kind, r[0]) in KNOWN else "  <-- LECH")))
    # chuoi VR-34a: baseline dong KE TIEP sau dai (p11: 1516)
    out = render(BUILD / "bx-bandchain.pdf")
    band = find(out, "band", 1423)
    after = [] if band is None else inner_lines(
        out, (390, band[3] + 3, 1000, band[3] + 90), (255, 255, 255), inset=0)
    got = after[0][0] if after else None
    ok = got is not None and abs(got - 1516) <= TOL_Y
    n += 1
    bad += not ok
    rec(20, "VR-34a baseline sau dai", got, 1516, ok)
    print("VR-34a: baseline sau dai goc 1516 dung %s -> %s" % (got, "DAT" if ok else "TRUOT"))
    # ToK rong (CMP-30): chi mep ngang va hai cot (chieu cao do noi dung)
    out = render(BUILD / "bx-tokwide.pdf")
    ref = reference(11)
    rb, ob = find(ref, "tok", 1415), find(out, "tok", 1415)
    for label, i in (("left", 0), ("top", 1), ("right", 2)):
        ok = abs(rb[i] - ob[i]) <= TOL_Y
        n += 1
        bad += not ok
        rec(11, f"ToK rong {label}", ob[i], rb[i], ok)
        print("ToK rong %-5s goc %d dung %d %s" % (label, rb[i], ob[i], "" if ok else "<-- LECH"))
    print("\n%d phep do, %d truot, %d ngoai le nguon" % (n, bad, known))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main("-v" in sys.argv))

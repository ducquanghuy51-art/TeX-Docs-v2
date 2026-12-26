"""Giai doan 11: phan cuoi sach so voi trang goc, theo TUNG COT.

Cung mot ham do cho anh goc va anh dung. So dong cua moi cot phai BANG NHAU.

Cong dat (px), theo tieu chi "cot va nhip +-2 px" (Blueprint 7.4):
  baseline dong DAU moi cot                      <= 2  (trang tiep theo <= 4)
  NHIP: khoang giua hai dong lien tiep           lech <= 2
  mep trai moi dong (thut le, goc cot)           <= 3
  tieu de mo: baseline <= 2, mep trai <= 3, be rong <= 10 (font thay the)
  hop ghi chu vang: 4 mep                        <= 2
Do lech CONG DON (baseline tuyet doi) duoc in ra, khong dung lam cong: nguon dan
cot bang tay nen mot cho bat thuong day moi dong ben duoi.
KNOWN = ngoai le nguon, in ra va dem rieng.
KHONG so: noi dung chu, be rong dong.
"""
import sys

import numpy as np

from col_measure import column_lines
from gen_back import GL_MORE
from compare import BUILD, reference, render
from reportlog import rec, rec_iou, rec_skip

# ten: (trang PDF, parity, so cot, [y dau vung do cua tung cot], dong tieu de)
PAGES = {
    "bm-548": (557, 0, 3, [330], [227, 300]),
    "bm-561": (570, 1, 2, [330, 330], [227, 300]),
    "bm-565": (574, 1, 2, [330, 330], [227, 307]),
    "bm-577": (586, 1, 2, [180, 180], []),
    "bm-581": (590, 1, 1, [270], [227]),
    "bm-583": (592, 1, 3, [270, 270, 270], [227]),
    "bm-551": (560, 1, 3, [150, 150, 150], []),
    "bm-562": (571, 0, 2, [150, 150], []),
    "bm-563": (572, 1, 2, [150, 150], []),
    "bm-582": (591, 0, 1, [150], []),
    "bm-584": (593, 0, 3, [150, 150, 150], []),
    "bm-585": (594, 1, 3, [150, 150, 150], []),
}
CONTINUATION = {("bm-577", 1), ("bm-584", 0), ("bm-584", 1), ("bm-584", 2)}
# Khoi phan so xep chong (ten, cot) -> (dong dau, dong cuoi). Trang thu chi giu so
# dong, nen KHONG SO nhip va mep trai trong khoi va nhip ngay sau khoi. Dem rieng.
SKIP = {("bm-562", 0): [(33, 34)], ("bm-562", 1): [(1, 3), (35, 37), (41, 43)],
        ("bm-563", 0): [(17, 23)]}
CONTINUATION |= {("bm-%d" % f, c) for f in (551, 562, 563) for c in range(3)}
CONTINUATION |= {("bm-582", 0), ("bm-585", 0), ("bm-585", 1), ("bm-585", 2)}
for _f in GL_MORE:
    PAGES["bm-g%d" % _f] = (_f + 9, _f % 2, 2, [150, 150], [])
    CONTINUATION |= {("bm-g%d" % _f, 0), ("bm-g%d" % _f, 1)}
# (trang, cot, chi so dong[, "x"]): ly do. Da XEM ANH CAT tung truong hop.
_DIGIT = "dong mo dau bang chu so 1 (dem ben cua font goc rong hon)"
_T = "dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the)"
_CHGAP = ("khoang truoc tieu de chuong trong goc dan tay: %d px (mac dinh hai cot 83;"
          " khop 6 trong 9 cho)")
_ENTRY34 = ("trang 551: khoang giua hai muc 34 px; tren trang nay khoang cung loai phan"
            " lon 31..32")
_LOW = "cot goc bat dau thap hon mot dong (26..27 px) so voi cac cot trang tiep khac"
_BLOCK = ("trang 568: khoi cong thuc trong muc Equations of motion duoc dan rieng"
          " (khoang them truoc, sau va giua cac dong)")
_LETTER = ("trang 579: khoang truoc chu cai 31 px; 36 trong 40 khoang cung loai"
           " tren cac trang Glossary la 28..29")
KNOWN = {
    ("bm-548", 0, 0, "x"): _DIGIT,
    ("bm-561", 0, 0, "x"): _DIGIT,
    ("bm-561", 1, 28): "trang 561: muc 3c in bang co chu lon hon cac muc khac",
    ("bm-561", 1, 29): "trang 561: muc 3c in bang co chu lon hon cac muc khac",
    ("bm-565", 0, 0, "x"): _T,
    ("bm-565", 0, 18, "x"): _DIGIT,
    ("bm-565", 0, 41, "x"): _DIGIT,
    ("bm-565", 1, 52, "x"): _T,
    ("bm-577", 0, 1, "x"): _T,
    ("bm-577", 0, 51): "dong cong thuc co phan so xep chong cao hon dong thuong",
    ("bm-577", 0, 56, "x"): "dong 1/C_series trong goc duoc thut them bang tay",
    ("bm-577", 1, 23, "x"): _T,
    ("bm-581", 0, 13, "x"): _T,
    ("bm-581", 0, 14, "x"): _T,
    ("bm-584", 0, 58, "x"): _DIGIT,
    ("bm-582", 0, 6, "x"): "dong mo dau bang chu W hoa (dem ben khac font thay the)",
    ("bm-582", 0, 26, "x"): ("dong mo dau bang dau gach duoi, ham do bo qua net thap nen"
                             " mep tinh tu chu F"),
    # trang dap an 551, 561..563 (da XEM ANH COT tung truong hop)
    ("bm-561", 0, 5): _CHGAP % 71,
    ("bm-562", 1, 9): _CHGAP % 63,
    ("bm-563", 1, 14): _CHGAP % 76,
    ("bm-551", 0, 12): "trang 551: muc 'a i, ii' in bang co chu lon hon cac muc khac",
    ("bm-551", 0, 14): "trang 551: muc 'a i, ii' in bang co chu lon hon cac muc khac",
    ("bm-551", 0, 15): "trang 551: muc 'a i, ii' in bang co chu lon hon cac muc khac",
    ("bm-551", 2, 25): _ENTRY34,
    ("bm-551", 2, 31): _ENTRY34,
    ("bm-562", 1, 15): "trang 562 cot 2: khoang quanh 'Paper 2' bi nen lai 5..6 px",
    ("bm-562", 1, 16): "trang 562 cot 2: khoang quanh 'Paper 2' bi nen lai 5..6 px",
    ("bm-563", 1, 41): "trang 563: doan 1a cuoi trang duoc dan nhip 31 px thay vi 28.5",
    ("bm-563", 1, 43): "trang 563: doan 1a cuoi trang duoc dan nhip 31 px thay vi 28.5",
    ("bm-562", 0, 2, "x"): _T,
    ("bm-562", 0, 6, "x"): "trang 562: cham dau lech trai 7 px so voi cham thu hai (dan tay)",
    ("bm-562", 0, 7, "x"): "trang 562: cham dau lech trai 7 px so voi cham thu hai (dan tay)",
    ("bm-562", 0, 17, "x"): "trang 562: cac dong noi cua y 3a lui phai 4..5 px so voi cot noi dung",
    ("bm-562", 1, 4, "x"): "trang 562: nhan 'ii' trong goc bi keo sang trai 10 px (dan tay)",
    ("bm-563", 0, 24, "x"): "trang 563: chu cua y d, e dat lech trai 6 px so voi cac y khac",
    ("bm-563", 0, 25, "x"): "trang 563: chu cua y d, e dat lech trai 6 px so voi cac y khac",
    ("bm-563", 1, 14, "x"): _DIGIT,
    ("bm-563", 1, 35, "x"): _DIGIT,
    ("bm-563", 1, 38, "x"): "dong luoi dap an mo dau bang chu so 7 (dem ben khac font thay the)",
    # cac trang Glossary them o dot so tiep (da XEM ANH CAT tung truong hop)
    ("bm-g566", 0, 28, "x"): _T,
    ("bm-g568", 0, 3, "x"): _T,
    ("bm-g569", 1, 43, "x"): _T,
    ("bm-g570", 0, 44, "x"): _T,
    ("bm-g571", 0, 51, "x"): _T,
    ("bm-g571", 1, 7, "x"): _T,
    ("bm-g571", 1, 23, "x"): _T,
    ("bm-g574", 1, 38, "x"): _T,
    ("bm-g575", 0, 34, "x"): _T,
    ("bm-g576", 0, 0, "x"): _T,
    ("bm-g576", 0, 1, "x"): _T,
    ("bm-g576", 0, 3, "x"): _T,
    ("bm-g576", 0, 6, "x"): _T,
    ("bm-g576", 0, 7, "x"): _T,
    ("bm-g578", 0, 10, "x"): _T,
    ("bm-g580", 0, 6, "x"): _T,
    ("bm-g580", 0, 48, "x"): _T,
    ("bm-g580", 0, 50, "x"): _T,
    ("bm-g580", 0, 52, "x"): _T,
    ("bm-g580", 0, 54, "x"): _T,
    ("bm-g580", 1, 5, "x"): _T,
    ("bm-g571", 0, 40, "x"): _DIGIT,
    ("bm-g573", 0, 11, "x"): _DIGIT,
    ("bm-g580", 0, 9, "x"): _DIGIT,
    ("bm-g576", 0, 30, "x"): "dong cong thuc G = ... trong goc duoc thut them bang tay",
    ("bm-g573", 0, 0): _LOW,
    ("bm-g573", 1, 0): _LOW,
    ("bm-g574", 0, 0): _LOW,
    ("bm-g568", 0, 24): _BLOCK,
    ("bm-g568", 0, 25): _BLOCK,
    ("bm-g568", 0, 27): _BLOCK,
    ("bm-g568", 0, 28): _BLOCK,
    ("bm-g579", 0, 29): _LETTER,
    ("bm-g579", 0, 39): _LETTER,
    ("bm-g576", 1, 21): "trang 576: mot khoang 31 px giua hai dong thuong, khong thay nguyen nhan",
    ("bm-g580", 0, 37): "dong cong thuc co phan so xep chong cao hon dong thuong",
}


def title_lines(a, bottom=325):
    """Dong chu xam cua tieu de mo: [(baseline, x0, x1)]."""
    part = a[150:bottom, 100:1450]
    m = (np.abs(part - np.array((110, 111, 115))).sum(2) < 90)
    rows = m.sum(1) > 0
    out, y = [], 0
    while y < len(rows):
        if rows[y]:
            e = y
            while e < len(rows) and rows[e]:
                e += 1
            if e - y >= 20:
                seg = m[y:e].sum(1)
                base = max(i for i in range(len(seg)) if seg[i] >= seg.max() * 0.4)
                cols = np.where(m[y:e].any(0))[0]
                out.append((base + y + 151, int(cols[0]) + 100, int(cols[-1]) + 101))
            y = e
        else:
            y += 1
    return out


def note_box(a):
    part = a[150:700, 100:1500]
    m = (np.abs(part - np.array((255, 251, 193))).sum(2) < 24)
    ys = np.where(m.sum(1) > 200)[0]
    xs = np.where(m.sum(0) > 30)[0]
    if not len(ys):
        return None
    return (int(xs.min()) + 100, int(xs.max()) + 101, int(ys.min()) + 150,
            int(ys.max()) + 151)


def main():
    total = failed = known = skipped = 0
    used = set()
    for name, (pdf, par, ncols, starts, titles) in PAGES.items():
        path = BUILD / f"{name}.pdf"
        if not path.exists():
            print(f"  {name}: KHONG CO PDF  TRUOT")
            failed += 1
            continue
        src, our = reference(pdf), render(path)
        msgs, drift = [], []

        def check(label, got, want, tol, key=None):
            nonlocal total, failed, known
            total += 1
            rec(pdf, label, got, want,
                got is not None and want is not None and abs(got - want) <= tol,
                KNOWN.get(key))
            if got is not None and want is not None and abs(got - want) <= tol:
                return
            if key in KNOWN:
                known += 1
                used.add(key)
                msgs.append(f"{label}: goc {want} dung {got} (ngoai le: {KNOWN[key]})")
            else:
                failed += 1
                msgs.append(f"{label}: goc {want} dung {got}  TRUOT")

        nlines = 0
        for c, y0 in enumerate(starts):
            ls = column_lines(src, par, ncols, c, y0)
            lo = column_lines(our, par, ncols, c, y0)
            check(f"cot {c + 1} so dong", len(lo), len(ls), 0)
            if len(ls) != len(lo):
                continue
            nlines += len(ls)
            check(f"cot {c + 1} dong dau baseline", lo[0][0], ls[0][0],
                  4 if (name, c) in CONTINUATION else 2, (name, c, 0))
            for i in range(len(ls)):
                blocks = SKIP.get((name, c), [])
                inside = any(s <= i <= e for s, e in blocks)
                if i and (inside or any(i == e + 1 for _, e in blocks)):
                    rec_skip(pdf, f"cot {c + 1} dong {i} nhip")
                elif i:
                    check(f"cot {c + 1} dong {i} nhip", lo[i][0] - lo[i - 1][0],
                          ls[i][0] - ls[i - 1][0], 2, (name, c, i))
                if inside:
                    rec_skip(pdf, f"cot {c + 1} dong {i} mep trai")
                    skipped += 1
                    continue
                check(f"cot {c + 1} dong {i} mep trai", lo[i][1], ls[i][1], 3,
                      (name, c, i, "x"))
            drift.append(max(abs(o[0] - s[0]) for o, s in zip(lo, ls)))
        if titles:
            end = max(titles) + 22
            ts, to = title_lines(src, end), title_lines(our, end)
            check("tieu de so dong", len(to), len(ts), 0)
            if len(ts) == len(to):
                for i, (s, o) in enumerate(zip(ts, to)):
                    check(f"tieu de {i} baseline", o[0], s[0], 2)
                    check(f"tieu de {i} mep trai", o[1], s[1], 3)
                    check(f"tieu de {i} be rong", o[2] - o[1], s[2] - s[1], 10,
                          (name, "tw", i))
        if name in ("bm-565", "bm-577"):
            bs, bo = note_box(src), note_box(our)
            if bs is None or bo is None:
                check("hop ghi chu ton tai", None, 1, 0)
            else:
                for k, part in enumerate(("trai", "phai", "dinh", "day")):
                    check(f"hop ghi chu {part}", bo[k], bs[k], 2, (name, "box", k))
        bad = [m for m in msgs if "TRUOT" in m]
        print(f"  {name}: {nlines} dong, lech cong don toi da theo cot {drift}  "
              f"{'DAT' if not bad else 'TRUOT'}")
        for m in msgs[:30]:
            print("        " + m)
        if len(msgs) > 30:
            print(f"        ... va {len(msgs) - 30} dong nua")
    unused = sorted(str(k) for k in KNOWN if k not in used)
    if unused:
        failed += len(unused)
        print("  NGOAI LE KHAI BAO MA KHONG DUNG:", unused)
    print(f"  {total} phep do, {failed} truot, {known} ngoai le nguon; "
          f"{skipped} dong trong khoi phan so khong so")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

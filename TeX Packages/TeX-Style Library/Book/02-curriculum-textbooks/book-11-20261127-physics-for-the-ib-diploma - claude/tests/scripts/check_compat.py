"""Giai doan 12: tung muc compat bat / tat dung (pages/cp-off, cp-on, cp-mix)."""
import sys

import numpy as np
import pymupdf

from col_measure import GRIDS, L0
from lines import L
from compare import BUILD, render

PT = 612 / 1569
failed = 0


def check(label, ok, detail=""):
    global failed
    failed += not ok
    print(f"    {'DAT' if ok else 'LOI'}  {label}{'' if ok else '  ' + str(detail)}")


def load(name):
    path = BUILD / f"{name}.pdf"
    with pymupdf.open(path) as d:
        n = d.page_count
        words = [[(w[0] / PT, w[3] / PT, w[2] / PT, w[4]) for w in p.get_text("words")]
                 for p in d]
        text = [" ".join(p.get_text().split()) for p in d]
    return [render(path, i) for i in range(n)], words, text


def header(words):
    """Chu tren dai header (baseline < 150 px)."""
    return [w for w in words if w[1] < 150]


def num_edges(words, folio):
    """{so: (trai, phai)} cua cac so cau o cot 1 (px tu goc cot)."""
    left = L0[folio % 2] + GRIDS[3][0][0]
    out = {}
    for x0, y, x1, t in words:
        if t.startswith("108"):
            t = "108"
        if t in ("7", "45", "108", "9") and x0 - left < 34 and y > 160:
            out[t] = (round(x0 - left), round(x1 - left))
    return out


def stem(a, right):
    """(day thanh moc NoS, mep phai hop nhan) tren trang mo phan dau sach.
    Chi do cot le (x < right): chu tieu de cung mau xanh bat dau tai L."""
    m = (np.abs(a - np.array((75, 173, 50))).sum(2) < 60)[250:900, 100:right]
    ys, xs = np.where(m)
    return int(ys.max()) + 250 + 1, int(xs.max()) + 100 + 1, int(ys.min()) + 250


def main():
    off, on, mix = load("cp-off"), load("cp-on"), load("cp-mix")
    check("ba cau hinh deu 8 trang", len(off[0]) == len(on[0]) == len(mix[0]) == 8,
          (len(off[0]), len(on[0]), len(mix[0])))
    diff = [i + 1 for i, (a, b) in enumerate(zip(off[0], mix[0]))
            if a.shape != b.shape or int((a != b).sum())]
    check("compat-source + tat tung khoa = KHONG compat, giong tung pixel", not diff, diff)
    changed = [i for i, (a, b) in enumerate(zip(off[0], on[0])) if int((a != b).sum())]
    # chi so trang: 1 = trang muc luc tiep theo dau tien, 5 = trang trong, 7 = dap an
    check("compat-source chi doi dung ba trang (v, ix, dap an)", changed == [1, 5, 7],
          changed)

    # R-08
    for cfg, pages, want in (("off", off, 1), ("on", on, 2)):
        h = [w[3] for w in header(pages[1][1])]
        check(f"R-08 ({cfg}): trang v co {want} chu 'Contents' o header",
              h.count("Contents") == want, h)
    h = [w[3] for w in header(on[1][2])]
    check("R-08: trang muc luc ke tiep (vi) khong bi in doi",
          h.count("Contents") == 0 and len(h) == 1, h)

    # R-11
    h_off, h_on = off[2][5], on[2][5]
    check("R-11 (off): trang trong mang ten phan hien hanh",
          "Dummy introduction" in h_off and "Contents" not in h_off, h_off)
    check("R-11 (on): trang trong mang 'Contents'",
          "Contents" in h_on and "Dummy introduction" not in h_on, h_on)
    check("R-11: khong lam doi mark cac trang sau",
          np.array_equal(off[0][6], on[0][6]))

    # R-14
    a, b = num_edges(off[1][7], 11), num_edges(on[1][7], 11)
    check("R-14 (off): so cau canh trai tai goc cot",
          len(a) == 4 and max(abs(v[0]) for v in a.values()) <= 2, a)
    check("R-14 (on): so 1 va 2 chu so thang mep phai",
          len(b) == 4 and abs(b["7"][1] - b["45"][1]) <= 1 and b["7"][0] > 5, b)
    check("R-14: so 3 chu so khong loi ra ngoai cot", b.get("108", (-9, 0))[0] >= -2, b)
    check("R-14: \\ibansnumalign{left} doi lai giua chung",
          abs(b.get("9", (9, 0))[0]) <= 2, b)

    # R-12 la du lieu: giong nhau o moi cau hinh
    s = stem(off[0][3], L[1] - 8)          # trang vii: le
    words = off[1][3]
    with pymupdf.open(BUILD / "cp-off.pdf") as d:      # baseline that, khong phai
        base = next(sp["origin"][1] / PT               # day hop cua tu
                    for b in d[3].get_text("dict")["blocks"]
                    for ln in b.get("lines", []) for sp in ln["spans"]
                    if "topic" in sp["text"])
    bottom, right, _ = s
    check("R-12: \\ibNoSStem{24.2} thanh moc dung ~24.2 bp duoi baseline tieu de",
          abs((bottom - base) - 24.2 * 1569 / 612) <= 3, (bottom, base))
    check("R-12: hop nhan hep 227 px", abs(right - (L0[1] + 227)) <= 3, right)
    last = next(w[1] for w in words if w[3] == "six.")
    check("R-12: thanh dung truoc dong cuoi cua noi dung", bottom < last - 40,
          (bottom, last))
    # R-10 la du lieu
    check("R-10: so trang ghi tay trong muc luc giu nguyen o moi cau hinh",
          all("vi" in t[2][0] for t in (off, on, mix)))
    print(f"  so phep kiem khong dat: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

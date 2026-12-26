"""Giai doan 12: HANH VI khi moi thanh phan o chung mot tai lieu."""
import re
import sys

import numpy as np
import pymupdf

from compare import BUILD, render
from gen_integration import PANEL_N

failed = 0
PT = 612 / 1569
PURPLE = np.array((158, 0, 125))
RED = np.array((224, 0, 27))


def check(label, ok, detail=""):
    global failed
    failed += not ok
    print(f"    {'DAT' if ok else 'LOI'}  {label}{'' if ok else '  ' + str(detail)}")


def load(name):
    path = BUILD / f"{name}.pdf"
    with pymupdf.open(path) as d:
        text = [" ".join(p.get_text().split()) for p in d]
    return path, text


def main():
    # ---- 1. quet hop chuyen de
    path, text = load("behpanel")

    def at(s):
        return [i for i, t in enumerate(text) if s in t]

    split_head, split_cap, moved = [], [], 0
    for k in range(len(PANEL_N)):
        title, para = at("PT%02d" % k), at("PA%02d" % k)
        cap, after = at("PC%02d" % k), at("PB%02d" % k)
        if title != para:
            split_head.append((PANEL_N[k], title, para))
        if len(cap) != 1:
            split_cap.append((PANEL_N[k], cap))
            continue
        # hinh (khoi xam) phai cung trang voi chu thich: dem khoi xam tren trang
        a = render(path, cap[0])
        grey = int((np.abs(a - 219).sum(2) < 10).sum())
        if grey < 60000:
            split_cap.append((PANEL_N[k], "hinh khong cung trang", grey))
        fill_page = max(i for i in range(title[0] + 1) if "Filler line" in text[i])
        moved += fill_page != title[0]
    check(f"quet hop: {len(PANEL_N)} vi tri, tieu de luon cung trang voi doan dau",
          not split_head, split_head[:4])
    check("quet hop: chu thich le va hinh luon cung trang", not split_cap, split_cap[:4])
    check(f"quet hop: co vi tri phai chuyen tieu de sang trang ({moved})", moved > 0)

    # ---- 2. tai lieu tich hop
    path, text = load("integ")
    n = len(text)
    log = (BUILD / "integ.log").read_text(encoding="utf-8", errors="replace")
    probs = re.findall(r"^(?:! .*|Overfull.*|Missing character.*|LaTeX Warning: "
                       r"(?:Reference|There were).*)$", log, re.M)
    check("khong loi, khong Overfull, khong thieu ky tu, khong tham chieu hong",
          not probs, probs[:3])
    pages = [render(path, i) for i in range(n)]
    low = []
    for i, a in enumerate(pages):
        ys = np.where(((765 - a.sum(2)) > 90).any(1))[0]
        if len(ys) and ys.max() > 1932:
            low.append((i + 1, int(ys.max())))
    check("khong trang nao co muc duoi day vung chu", not low, low)

    # so trang in tren moi trang: doc tu header; trang mo khong co
    def find(s, start=0):
        return next((i for i in range(start, n) if s in text[i]), None)

    first_arabic = find("Measuring things", 3)

    def folio(i):
        return str(i - first_arabic + 1)

    toc = " ".join(text[:2])
    wrong = []
    for entry, marker in (("Answers to dummy questions", "Answers to dummy questions"),
                          ("Glossary", "Standard level"),
                          ("Acknowledgements", "Photo credits"),
                          ("Index", "dummy subentry")):
        i = find(marker, 3)
        m = re.search(re.escape(entry) + r" (\d+)", toc)
        if i is None or not m or m.group(1) != folio(i):
            wrong.append((entry, m and m.group(1), i is not None and folio(i)))
    check("muc luc: so trang phan cuoi sach dung voi trang that", not wrong, wrong)
    for entry, marker in (("Chapter 1 Measurement in a dummy world", "ESSENTIAL IDEAS"),
                          ("2.1 Motion", "REFS")):
        pass
    m = re.search(r"Chapter 2 Mechanics (\d+)", toc)
    i = find("A second dummy chapter about mechanics", 3)
    check("muc luc: chuong 2 dung trang, dung ten ngan",
          bool(m) and i is not None and m.group(1) == folio(i), (m and m.group(1), i))
    refs = re.search(r"REFS (.*?) ENDREFS", " ".join(text))
    check("tham chieu: bang, hinh, cau hoi dung so va dat lai theo chuong",
          bool(refs) and refs.group(1).split() == ["1.1", "1.1", "2.1", "1", "1"],
          refs and refs.group(1))

    # nhan tim cua hop khong bi chu thich le de len: o vuong do cua chu thich
    # khong duoc nam trong hop bao cua nhan
    hit = []
    for i, a in enumerate(pages):
        lab = (np.abs(a - PURPLE).sum(2) < 40)[:, 120:420]
        ys, xs = np.where(lab)
        if len(ys) < 3000:
            continue
        red = (np.abs(a[ys.min():ys.max(), 120:420] - RED).sum(2) < 60)
        if int(red.sum()) > 60:
            hit.append((i + 1, int(red.sum())))
    check("chu thich le khong de len nhan hop chuyen de", not hit, hit)
    blank = [i + 1 for i, a in enumerate(pages)
             if int(((765 - a[170:].sum(2)) > 90).sum()) < 200]
    check("dung mot trang trong (trang \\ibblankpage)", len(blank) == 1, blank)
    print(f"  so phep kiem khong dat: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

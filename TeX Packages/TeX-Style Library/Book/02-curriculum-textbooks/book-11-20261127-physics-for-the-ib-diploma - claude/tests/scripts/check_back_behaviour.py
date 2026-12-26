"""Giai doan 11: HANH VI phan cuoi sach."""
import re
import sys

import numpy as np
import pymupdf

from col_measure import GRIDS, L0, column_lines
from compare import BUILD, render
from gen_back import SWEEP, SWEEP_N

failed = 0
PT = 612 / 1569


def check(label, ok, detail=""):
    global failed
    failed += not ok
    print(f"    {'DAT' if ok else 'LOI'}  {label}{'' if ok else '  ' + str(detail)}")


def column_of(page, word, ncols, folio):
    """Cot (0..) chua tu 'word' tren trang PDF, hoac None."""
    for w in page.get_text("words"):
        if word in w[4]:
            x = w[0] / PT - L0[folio % 2]
            origins = GRIDS[ncols][0]
            return max(i for i, o in enumerate(origins) if x >= o - 8)
    return None


def locate(doc, word, ncols, first_folio=1):
    for i in range(doc.page_count):
        c = column_of(doc[i], word, ncols, first_folio + i)
        if c is not None:
            return (i, c)
    return None


def main():
    # ---- 1. quet: tieu de khong bi bo lai mot minh o day cot
    ncols = {"chapter": 3, "paper": 3, "glletter": 2, "ixletter": 3, "sub": 2}
    for kind in SWEEP:
        with pymupdf.open(BUILD / f"behbk-{kind}.pdf") as d:
            bad, moved, deep = [], 0, []
            for k in range(len(SWEEP_N)):
                h = locate(d, "HD%02d" % k, ncols[kind])
                e = locate(d, "EN%02d" % k, ncols[kind])
                if h is None or e is None or h != e:
                    bad.append((SWEEP_N[k], h, e))
                elif h[1] > 0:
                    moved += 1
            for i, p in enumerate(d):
                ys = [w[3] for w in p.get_text("words")]
                if ys and max(ys) > 755:
                    deep.append(i + 1)
        check(f"quet '{kind}': {len(SWEEP_N)} vi tri, tieu de luon cung cot voi dong sau",
              not bad, bad[:4])
        check(f"quet '{kind}': co vi tri day tieu de sang cot khac ({moved})", moved > 0)
        check(f"quet '{kind}': khong trang nao tran day", not deep, deep[:4])

    # ---- 2. phan dai nhieu trang
    path = BUILD / "behback.pdf"
    with pymupdf.open(path) as d:
        n = d.page_count
        text = [" ".join(p.get_text().split()) for p in d]
        order = []
        for i, p in enumerate(d):
            folio = 11 + i
            marks = []
            for w in p.get_text("words"):
                m = re.match(r"MARK(\d{3})", w[4])
                if m:
                    c = column_of(p, w[4], 3, folio)
                    marks.append((c, w[1], int(m.group(1))))
            order += [m[2] for m in sorted(marks)]
        two = locate(d, "TWOA", 3, 11), locate(d, "TWOC", 3, 11)
    pages = [render(path, i) for i in range(n)]
    log = (BUILD / "behback.log").read_text(encoding="utf-8", errors="replace")
    check("khong loi, khong Overfull", "Overfull" not in log and "\n! " not in log,
          re.findall(r"Overfull.*", log)[:2])
    check("160 dap an doc dung thu tu cot 1 -> 2 -> 3 qua cac trang",
          order == list(range(1, 161)), (len(order), order[:12]))
    ans_pages = [i for i, t in enumerate(text) if "MARK" in t]
    check("phan dap an trai it nhat 3 trang", len(ans_pages) >= 3, ans_pages)

    low = []
    for i in ans_pages:
        ys = np.where(((765 - pages[i].sum(2)) > 60).any(1))[0]
        if ys.max() > 1928:
            low.append((i + 1, int(ys.max())))
    check("khong trang nao tran day vung chu", not low, low)
    head = pages[0][100:160, 100:1500]
    check("trang mo khong co header", int(((765 - head.sum(2)) > 60).sum()) == 0)
    wrong = []
    for i in ans_pages[1:]:
        folio = 11 + i
        want = "Long answer part" if folio % 2 else "Answers"
        if want not in text[i][:60]:
            wrong.append((folio, text[i][:60]))
    check("header trang tiep theo dung ca hai mat", not wrong, wrong)
    off = []
    for i in ans_pages[1:-1]:
        folio = 11 + i
        for c in range(3):
            ls = column_lines(pages[i], folio % 2, 3, c, 170)
            x = min(l[1] for l in ls) if ls else None
            if x is None or not -2 <= x <= 5:
                off.append((folio, c, x))
    check("ba cot day du va dung goc tren trang chan lan trang le", not off, off[:5])
    # trang cuoi KHONG can cot: cot 1 day hon han cot cuoi
    last = ans_pages[-1]
    lens = [len(column_lines(pages[last], (11 + last) % 2, 3, c, 170)) for c in range(3)]
    check("trang cuoi do tuan tu, khong can cot", lens[0] > 20 and lens[0] > lens[2] + 5,
          lens)
    all_text = " ".join(text)
    check("khoa trac nghiem 4 cap moi hang, danh so tu 7",
          "7 A 8 B 9 C 10 D" in all_text and "15 A 16 B" in all_text,
          re.findall(r"7 A.{0,40}", all_text)[:1])
    check("hai y song song cung mot dong", two[0] == two[1], two)
    flat = all_text.replace("’", "'")
    check("ghi nguon chay lien, ';' giua trang, ',' cung trang",
          "p.4 l First source, r Second source; p.8 Third source" in flat,
          re.findall(r"p\.4.{0,80}", flat)[:1])
    k = next(i for i, t in enumerate(text) if "BODYAFTER" in t)
    folio = 11 + k
    ls = column_lines(pages[k], folio % 2, 1, 0, 170)
    check("sau phan cuoi sach chu tro ve cot chu, con thut dau dong 14.2 bp",
          bool(ls) and 33 <= ls[0][1] <= 41, (ls[:1], text[k][:60]))
    print(f"  so phep kiem khong dat: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

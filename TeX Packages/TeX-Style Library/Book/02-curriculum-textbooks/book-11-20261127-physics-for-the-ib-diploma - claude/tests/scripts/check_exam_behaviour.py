"""Giai doan 10: HANH VI phan cau hoi thi (pages/behexam.tex)."""
import re
import sys

import numpy as np
import pymupdf

from compare import BUILD, render
from exam_measure import L0, lines
from gen_exam import SWEEP_KINDS, SWEEP_LINES

failed = 0


def check(label, ok, detail=""):
    global failed
    failed += not ok
    print(f"    {'DAT' if ok else 'LOI'}  {label}{'' if ok else '  ' + str(detail)}")


def main():
    path = BUILD / "behexam.pdf"
    with pymupdf.open(path) as d:
        n = d.page_count
        text = [" ".join(p.get_text().split()) for p in d]
    pages = [render(path, i) for i in range(n)]
    log = (BUILD / "behexam.log").read_text(encoding="utf-8", errors="replace")
    check("khong loi, khong Overfull", "Overfull" not in log and "\n! " not in log,
          re.findall(r"Overfull.*", log)[:2])

    def page_of(s):
        return [i for i, t in enumerate(text) if s in t]

    first = page_of("Paper one")[0]
    last = page_of("QS25")[0]
    exam = list(range(first, last + 1))
    check("phan thi bat dau o trang moi", "Body of the chapter" not in text[first]
          and first > 0, first)
    check("phan thi trai nhieu trang (du de thu ngat trang)", len(exam) >= 4, len(exam))

    # 1. khong cau nao bi tach qua hai trang
    split = []
    for k in range(1, 25):
        s, e = page_of("QS%02d" % k), page_of("QE%02d" % k)
        if len(s) != 1 or len(e) != 1 or s != e:
            split.append((k, s, e))
    check("khong cau nao bi tach qua hai trang (24 cau)", not split, split[:6])

    # 2. khong muc tran day vung chu; cac dong khong chong
    low, tight = [], []
    for i in exam:
        ys = np.where(((765 - pages[i].sum(2)) > 60).any(1))[0]
        if ys.max() > 1923:
            low.append((i + 1, int(ys.max())))
    check("khong trang thi nao tran day vung chu", not low, low)

    # 3. header: recto ghi "Examination questions", verso ghi ten chuong
    wrong = []
    for i in exam:
        folio = i + 1
        head = text[i][:70]
        want = "Examination questions" if folio % 2 else "1 First dummy chapter"
        if want not in head:
            wrong.append((folio, head))
    check("header trang le / chan dung (ca trang dau phan thi)", not wrong, wrong[:3])

    # 4. luoi toan khoi: nhan Qn tai L0 o ca hai mat
    off = []
    for i in exam:
        folio = i + 1
        ls = lines(pages[i], folio % 2, 170, 1925)
        x = min(l[1][0][0] for l in ls)
        if not -1 <= x <= 5:
            off.append((folio, x))
    check("nhan cau tai mep khoi L0 tren moi trang thi", not off, off)

    # 5. so cau noi tiep qua hai danh sach, dat lai theo chuong
    all_text = " ".join(text)
    m = re.search(r"REFS (\d+) ENDREFS", all_text)
    check("so cau noi tiep qua hai 'Paper' (cau cuoi la 25)", bool(m) and m.group(1) == "25",
          m and m.group(1))
    p99 = page_of("QS99")[0]
    check("so cau dat lai o chuong sau", re.search(r"Q1 QS99", text[p99]) is not None,
          text[p99][:120])
    check("danh sach thu hai tiep so (QS13 mang nhan Q13)",
          "Q13 QS13" in all_text)
    check("tieu de tuy chon", "Second selection" in text[p99])

    # 6. phan thi khong vao muc luc
    aux = (BUILD / "behexam.aux").read_text(encoding="utf-8", errors="replace")
    toc = [ln for ln in aux.splitlines() if "contentsline" in ln]
    check("muc luc chi co hai chuong", len(toc) == 2 and not any("Exam" in t for t in toc),
          toc)

    # 7. sau phan thi, luoi cot chu tro lai
    k = page_of("Body after the exam section")[0]
    folio = k + 1
    bl = [ln for ln in lines(pages[k], folio % 2, 260, 700)]
    col = min(l[1][0][0] for l in bl)
    check("sau phan thi chu tro ve cot chu (L0 + 258)", 250 <= col <= 300, col)

    # 8. dong ghi nguon cung trang voi bang va canh phai mep khoi
    bad = []
    for k in (8, 12, 16, 22):
        i = page_of("QE%02d" % k)[0]
        folio = i + 1
        ls = lines(pages[i], folio % 2, 170, 1925)
        right = [l[1][-1][1] for l in ls if l[1][0][0] > 900]
        if not right or any(abs(r - 1270) > 4 for r in right):
            bad.append((k, right))
    check("dong ghi nguon canh phai mep khoi", not bad, bad)
    # 9. quet vi tri: moi kieu cau o moi vi tri quanh day trang
    with pymupdf.open(BUILD / "behexsweep.pdf") as d:
        sw = [" ".join(p.get_text().split()) for p in d]
        deep = []
        for i, p in enumerate(d):
            ys = [b[3] for b in p.get_text("blocks")] + [r["rect"].y1
                                                         for r in p.get_drawings()]
            if ys and max(ys) > 755:
                deep.append(i + 1)

    def at(s):
        return [i for i, t in enumerate(sw) if s in t]

    per = len(SWEEP_LINES)
    for j, kind in enumerate(SWEEP_KINDS):
        ids = range(j * per + 1, (j + 1) * per + 1)
        bad = [k for k in ids if len(at("QS%03d" % k)) != 1
               or at("QS%03d" % k) != at("QE%03d" % k)]
        moved = 0
        for k in ids:
            s_page = at("QS%03d" % k)[0]
            fill = max(i for i in range(s_page + 1) if "filler" in sw[i])
            moved += s_page != fill
        check(f"quet '{kind}': 24 vi tri, khong cau nao bi tach", not bad, bad[:5])
        # phep quet chi co nghia khi that su co cau bi day sang trang sau
        check(f"quet '{kind}': co vi tri buoc phai chuyen trang ({moved})", moved > 0)
    check("quet: khong trang nao tran day vung chu", not deep, deep[:5])
    a, b = at("QS900"), at("QE900")
    check("\\ibexambreak cho ngat trang dung cho da dat",
          len(a) == 1 and len(b) == 1 and b[0] == a[0] + 1, (a, b))
    print(f"  so phep kiem khong dat: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

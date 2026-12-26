"""Giai doan 9: HANH VI muc luc tren mot cuon thu nho (pages/behtoc.tex, 3 luot).

Tep .toc o day do \\chapter, \\ibsection va cac lenh cong khai tao ra that.
So trang trong muc luc duoc doi chieu voi vi tri that cua tung tieu de trong PDF.
"""
import sys

import numpy as np
import pymupdf

from compare import BUILD, render
from toc_measure import L, L0, rows, tabs

failed = 0


def check(label, ok, detail=""):
    global failed
    failed += not ok
    print(f"    {'DAT' if ok else 'LOI'}  {label}{'' if ok else '  ' + str(detail)}")


def pdf_lines(page):
    """[(y, chu)] gom cac doan cung hang theo baseline."""
    out = {}
    for b in page.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            for sp in ln["spans"]:
                key = round(sp["origin"][1] / 3)
                out.setdefault(key, []).append((sp["origin"][0], sp["text"]))
    return [(k * 3, " ".join(" ".join(t for _, t in sorted(v)).split()))
            for k, v in sorted(out.items())]


def main():
    path = BUILD / "behtoc.pdf"
    doc = pymupdf.open(path)
    n = doc.page_count
    text = [" ".join(p.get_text().split()) for p in doc]
    toc_pages = [0, 1]
    pages = [render(path, i) for i in range(n)]

    log = (BUILD / "behtoc.log").read_text(encoding="utf-8", errors="replace")
    check("khong loi, khong Overfull", "Overfull" not in log and "\n! " not in log)
    check("muc luc dung 2 trang (trang 3 da la phan mo dau sach)",
          "Dummy chapter 1" in text[0] and "Back matter" in text[1]
          and "Back matter" not in text[2], [t[:40] for t in text[:3]])
    blank = [i + 1 for i in range(n) if int(((765 - pages[i].sum(2)) > 60).sum()) < 300]
    check("khong trang nao trong", not blank, blank)

    allrows = [pdf_lines(doc[i]) for i in toc_pages]
    toc = [t for pg in allrows for _, t in pg]

    def entry(start):
        hit = [t for t in toc if t.startswith(start)]
        return hit[0] if hit else None

    def folio_of(i):
        """So trang in cua trang PDF i (than bai bat dau tu trang chuong 1)."""
        first = next(k for k in range(2, n) if "1.1 Section 1 of chapter 1" in text[k])
        return str(i - first + 1)

    def page_with(s, start=2):
        return next((k for k in range(start, n) if s in text[k]), None)

    # 1. so trang cua muc va chuong trung voi vi tri that
    for tag in ("1.1 Section 1 of chapter 1", "1.2 Section 2 of chapter 1",
                "1.3 Section 3 of chapter 1", "2.1 Section 1 of chapter 2",
                "2.2 Section 2 of chapter 2", "5.1 Its only section"):
        k = page_with(tag)
        e = entry(tag)
        check(f"so trang cua '{tag[:3]}' dung", e is not None and k is not None
              and e.split()[-1] == folio_of(k), (e, k and folio_of(k)))
    for tag, opener in (("Chapter 1 Dummy chapter 1", "1.1 Section 1"),
                        ("Chapter 2 Dummy chapter 2", "2.1 Section 1")):
        k = page_with(opener)
        e = entry(tag)
        check(f"so trang cua '{tag[:9]}' dung", bool(e) and e.split()[-1] == folio_of(k), e)
    check("muc L1 dau co so trang La Ma cua trang mo", (entry("Dummy introduction") or "")
          .endswith(" iii"), entry("Dummy introduction"))

    # 2. chuong Option: khong so trang o chuong lan muc; chuong sau co lai so trang
    check("chuong Option khong so trang", entry("Chapter 3 An option chapter")
          == "Chapter 3 An option chapter", entry("Chapter 3"))
    check("muc cua chuong Option khong so trang", entry("3.1 An option section")
          == "3.1 An option section", entry("3.1"))
    check("chuong sau Option co lai so trang, dung ten ngan",
          (entry("Chapter 4 Short name") or "").split()[-1].isdigit(), entry("Chapter 4"))
    check("co nhan 'Option A'", any("Option A" in t for t in toc))
    check("Appendix va dong con khong so trang",
          "Appendix" in toc and "Appendix entry one" in toc,
          [t for t in toc if "Appendix" in t])
    check("URL co dau _ trong ghi chu hien dung",
          any("www.example.org/dummy_x" in t for t in toc))

    # 3. muc dai: so trang nam tren baseline dong CUOI
    pg2 = allrows[1]
    i_last = next((i for i, (_, t) in enumerate(pg2) if "two lines in the list" in t
                   or t.endswith("list 9")), None)
    check("muc L1 dai: so trang o dong cuoi", i_last is not None
          and pg2[i_last][1].split()[-1].isdigit()
          and not pg2[i_last - 1][1].split()[-1].isdigit(),
          pg2[-3:])

    # 4. thu tu doc, khong chong, khong tran day
    for k, (par, y0) in ((0, (1, 260)), (1, (0, 170))):
        rr = rows(pages[k], par, y0)
        gaps = np.diff([r[0] for r in rr])
        check(f"trang muc luc {k + 1}: cac dong khong chong (khe >= 28 px)",
              len(gaps) > 3 and gaps.min() >= 28, gaps.min() if len(gaps) else None)
        ys = np.where(((765 - pages[k].sum(2)) > 60).any(1))[0]
        check(f"trang muc luc {k + 1}: khong tran day vung chu", ys.max() <= 1923, ys.max())

    # 5. nhan mau: dung mat giay, khong cham nhau, mau theo chuong
    for k, par, want in ((0, 1, ["C1", "C2"]), (1, 0, ["C3", "C4", "C5", "C1"])):
        tb = tabs(pages[k], par)
        cols = {"C1": (103, 181, 45), "C2": (0, 154, 60), "C3": (0, 157, 176),
                "C4": (0, 94, 176), "C5": (97, 91, 165)}
        got = [min(cols, key=lambda c: sum(abs(a - b) for a, b in zip(cols[c], t[4])))
               for t in tb]
        check(f"trang muc luc {k + 1}: so nhan va mau theo chuong", got == want,
              (got, want))
        gaps = [b[2] - a[3] for a, b in zip(tb, tb[1:])]
        check(f"trang muc luc {k + 1}: cac nhan khong cham nhau (khe >= 10 px)",
              bool(gaps) and min(gaps) >= 10, gaps)
        check(f"trang muc luc {k + 1}: nhan tai L0",
              all(abs(t[0] - L0[par]) <= 2 for t in tb), [t[0] for t in tb])

    # 6. trang mo muc luc khong header; trang thu hai (chan) chi co folio
    head = pages[0][100:160, 420:1560]
    check("trang mo muc luc khong co header", int(((765 - head.sum(2)) > 60).sum()) == 0)
    check("trang muc luc thu hai (chan) khong in chu Contents o header",
          "Contents" not in text[1] and int(((765 - pages[1][137:145, 700:900].sum(2)) > 60)
                                            .sum()) > 100, text[1][:30])
    # 7. trang tiep theo dung nhip rieng va dinh trang
    rr = rows(pages[1], 0, 170)
    check("sau \\ibtocbreak: nhom dau trang co baseline ~208", abs(rr[0][0] - 208) <= 3,
          rr[0][0])
    print(f"  so phep kiem khong dat: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

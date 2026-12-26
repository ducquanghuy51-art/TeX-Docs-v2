"""Vat the le goi ben trong hop (pages/behmbox.tex): moi icon phai co MEP PHAI tai
L - 39 px (CF-07, mac dinh cua \\ibglobe), tren ca trang le va chan.

Thieu hay thua icon deu tinh la loi.
"""
import sys

import pymupdf
from scipy import ndimage

from compare import BUILD, render
from margin_measure import ICON, mask

L = {1: 391, 0: 424}
RIGHT = -39
WHERE = ["cot chu", "ibPanel", "ibQuestions", "de Worked example", "loi giai",
         "ToK hep", "ToK rong, dong dan", "ToK rong, cot phai", "dai nhan", "cot chu (cuoi)"]


def globes(a):
    m = mask(a, ICON["globe"], 100)
    lab, _ = ndimage.label(ndimage.binary_dilation(m, iterations=4))
    out = []
    for i, s in enumerate(ndimage.find_objects(lab), 1):
        sub = m[s] & (lab[s] == i)
        if sub.sum() < 600:
            continue
        xs = sub.any(0).nonzero()[0]
        out.append((s[0].start, s[1].start + int(xs.max()) + 1))
    return sorted(out)


def main():
    path = BUILD / "behmbox.pdf"
    failed = 0
    for page in (0, 1):
        folio = page + 1
        found = globes(render(path, page))
        if len(found) != len(WHERE):
            failed += 1
            print(f"    LOI  trang {folio}: can {len(WHERE)} icon, thay {len(found)}: {found}")
            continue
        for name, (_, x1) in zip(WHERE, found):
            d = x1 - (L[folio % 2] + RIGHT)
            ok = abs(d) <= 2
            failed += not ok
            print(f"    {'DAT' if ok else 'LOI'}  trang {folio} {name:20s} lech {d:+d} px")
    # hop ngat trang: icon nam o phan noi tiep
    with pymupdf.open(path) as d:
        n = d.page_count
        text = [" ".join(p.get_text().split()) for p in d]
    for tag in ("continuation of a panel", "continuation of a question",
                "carried over by a long"):
        hit = [i for i, t in enumerate(text) if tag in t]
        found = globes(render(path, hit[0])) if len(hit) == 1 else []
        if len(found) != 1:
            failed += 1
            print(f"    LOI  {tag}: trang {hit}, icon {found}, tong {n} trang")
            continue
        folio = hit[0] + 1
        # phan noi tiep phai thuc su o trang sau trang mo hop
        key = ("A long panel" if "panel" in tag else
               "Filler item" if "question" in tag else "filler words go here")
        start = next(i for i in range(2, n) if key in text[i])
        broke = hit[0] > start
        d = found[0][1] - (L[folio % 2] + RIGHT)
        ok = abs(d) <= 2 and broke
        failed += not ok
        mark = "DAT" if ok else "LOI"
        print(f"    {mark}  trang {folio} {tag}: lech {d:+d} px, da ngat {broke}")
    print(f"  so phep kiem khong dat: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

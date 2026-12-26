"""Giai doan 7: HANH VI bang va hinh (pages/behfloat.tex), kiem tren anh va log.

Chu mau R/G/B, vat the gia mau tO = (0,110,110).
"""
import re
import sys

import numpy as np
import pymupdf
from scipy import ndimage

from compare import BUILD, render
from margin_measure import squares

ROOT = BUILD.parent
BOTTOM = 1923          # day vung chu: (67.3 + 682) bp = 1921.1 px, them 2 px rang cua
L = {1: 391, 0: 424}
L0 = {1: 133, 0: 166}
failed = 0


def check(label, ok, detail=""):
    global failed
    failed += not ok
    print(f"    {'DAT' if ok else 'LOI'}  {label}{'' if ok or not detail else '  ' + str(detail)}")


def masks(a):
    r, g, b = (a[..., i] for i in range(3))
    red = (r > g + 90) & (r > b + 90) & (g < 60 + (r - g) // 2) & (b < 140)
    text = {"R": (r > 150) & (g < 90) & (b < 90),
            "G": (g > r + 60) & (g > b + 60),
            "B": (b > r + 60) & (b > g + 60)}
    teal = (np.abs(a - np.array((0, 110, 110))).sum(2) < 30)
    return text, teal


def boxes(m, minpx=1500):
    lab, _ = ndimage.label(m)
    out = []
    for i, s in enumerate(ndimage.find_objects(lab), 1):
        if (lab[s] == i).sum() >= minpx:
            out.append((s[1].start, s[1].stop, s[0].start, s[0].stop))
    return sorted(out, key=lambda t: t[2])


def textlines(a):
    """[(mau, y0, y1, x0, x1)] cua chu mau, trong cot chu va ben phai."""
    text, _ = masks(a)
    sq = squares(a)
    out = []
    for k, m in text.items():
        m = m.copy()
        for x, y, w in sq:          # o vuong chu thich cung mau do, khong phai chu
            m[y - 2:y + w + 2, x - 2:x + w + 2] = False
        m = m[150:2000, 370:1450]
        rows = m.sum(1) > 0
        lab, _ = ndimage.label(rows)
        for s in ndimage.find_objects(lab):
            if s[0].stop - s[0].start >= 10:
                cols = np.where(m[s[0]].any(0))[0]
                if len(cols) > 100:
                    out.append((k, s[0].start + 150, s[0].stop + 150,
                                int(cols[0]) + 370, int(cols[-1]) + 371))
    return sorted(out, key=lambda t: t[1])


def main():
    path = BUILD / "behfloat.pdf"
    doc = pymupdf.open(path)
    pages = [render(path, i) for i in range(doc.page_count)]
    texts = [doc[i].get_text() for i in range(doc.page_count)]
    log = (BUILD / "behfloat.log").read_text(encoding="utf-8", errors="replace")

    def page_of(s):
        hit = [i for i, t in enumerate(texts) if s in " ".join(t.split())]
        return hit[0] if hit else None

    check("so trang = 12", len(pages) == 12, len(pages))

    # 1. khong muc nao tran xuong duoi vung chu
    low = []
    for i, a in enumerate(pages):
        ys = np.where(((765 - a.sum(2)) > 60).any(1))[0]
        if len(ys) and ys.max() > BOTTOM:
            low.append((i + 1, int(ys.max())))
    check("khong trang nao co muc duoi day vung chu", not low, low)

    # 2. chu khong de len hinh / chu thich
    hits = []
    for i, a in enumerate(pages[:8]):
        text, teal = masks(a)
        allt = text["R"] | text["G"] | text["B"]
        # bo o vuong chu thich (do dac) khoi muc chu do
        for x, y, w in squares(a):
            allt[y - 2:y + w + 2, x - 2:x + w + 2] = False
        n = int((ndimage.binary_dilation(allt, iterations=3) & teal).sum())
        if n:
            hits.append((i + 1, n))
    check("chu mau khong cham vat the nao", not hits, hits)

    # 3. thu tu doc va khong de nhau o trang 1
    tl = textlines(pages[0])
    seq = []
    for k, *_ in tl:
        if not seq or seq[-1] != k:
            seq.append(k)
    check("thu tu doc trang 1 R G B R G B R G", "".join(seq) == "RGBRGBRG", "".join(seq))
    bad = [(p, q) for p, q in zip(tl, tl[1:]) if q[1] <= p[2]]
    check("cac dong chu trang 1 khong chong nhau", not bad, bad[:2])
    # chu sau hinh ben phai bat dau duoi chu thich cua hinh do
    sq = squares(pages[0])
    side = [q for q in sq if q[0] > 900]
    check("trang 1 co hai o chu thich cua hinh ben", len(side) == 2, sq)
    if len(side) == 2:
        after = [t for t in tl if t[0] == "B" and t[1] > side[0][1]]
        check("doan sau hinh cao hon chu nam duoi chu thich hinh",
              bool(after) and after[0][1] > side[0][1] + side[0][2] + 8,
              (side[0], after[:1]))
    # hinh thap hon chu: chu ben canh khong lan vao hinh, doan sau ve rong day du
    narrow = [t for t in tl if t[0] == "R" and t[1] > 700]
    check("chu canh hinh ben phai dung truoc hinh", bool(narrow) and
          max(t[4] for t in narrow) <= 1403 - 420 - 15, [t[4] for t in narrow])

    # 4. khoi khong vua chuyen NGUYEN sang trang sau
    for label, tag in (("hinh M1", "Moves as a whole"), ("hinh ben", "Side block moves"),
                       ("bang", "Table moves")):
        i = page_of(tag)
        if i is None:
            check(f"{label}: tim thay chu thich", False)
            continue
        a = pages[i]
        _, teal = masks(a)
        sq = squares(a)
        top_sq = sq[0][1] if sq else 9999
        if label == "hinh M1":
            top = boxes(teal)[0][2] if boxes(teal) else 9999
        else:
            top = None
        prev_t = masks(pages[i - 1])[1].sum()
        check(f"{label}: trang truoc khong chua phan nao cua vat the", prev_t == 0, int(prev_t))
        if label == "hinh M1":
            check("hinh M1: dinh hinh o dau trang moi", top <= 200, top)
        elif label == "bang":
            check("bang: dinh bang o dau trang moi", top_sq <= 200, top_sq)
        else:
            check("hinh ben: dinh hinh o dau trang moi",
                  bool(boxes(teal)) and boxes(teal)[0][2] <= 215, boxes(teal)[:1])

    # 5. vi tri ngang theo trang chan (2) va le (3)
    for i, folio in ((1, 2), (2, 3)):
        a = pages[i]
        p = folio % 2
        sq = squares(a)
        obj = boxes(masks(a)[1])
        name = "le" if p else "chan"
        check(f"trang {name}: 3 hinh, 3 o chu thich", len(obj) == 3 and len(sq) == 3,
              (len(obj), len(sq)))
        if len(obj) != 3 or len(sq) != 3:
            continue
        check(f"trang {name}: M1 hinh tai L", abs(obj[0][0] - L[p]) <= 2, obj[0])
        check(f"trang {name}: M1 o chu thich tai L0+16", abs(sq[0][0] - (L0[p] + 16)) <= 2, sq[0])
        check(f"trang {name}: M3 hinh va o chu thich tai L0+8.5",
              abs(obj[1][0] - (L0[p] + 9)) <= 2 and abs(sq[1][0] - (L0[p] + 9)) <= 2,
              (obj[1], sq[1]))
        check(f"trang {name}: M3 nam tron trong cot le", obj[1][1] <= L[p] - 8, obj[1])
        check(f"trang {name}: M4 hinh tai L0+15", abs(obj[2][0] - (L0[p] + 15)) <= 2, obj[2])
        beside = [t for t in textlines(a) if t[0] == "R" and obj[2][2] - 10 < t[1] < obj[2][3]]
        check(f"trang {name}: M4 chu cot hep tai L+238",
              bool(beside) and abs(min(t[3] for t in beside) - (L[p] + 238)) <= 4, beside[:1])
        # M3 khong chiem cho: hai dong G, B cach nhau dung mot leading
        t = [t for t in textlines(a) if t[0] in "GB"][:2]
        check(f"trang {name}: M3 khong day chu xuong",
              len(t) == 2 and abs((t[1][1] - t[0][1]) - 31) <= 2, t)

    # 6. chu thich le cho hinh trong hop
    mb = [i for i, t in enumerate(texts) if "Caption set in the" in " ".join(t.split())]
    check("hai trang co chu thich le trong hop", len(mb) == 2, mb)
    for i in mb:
        folio = i + 1
        sq = [q for q in squares(pages[i])]
        check(f"trang {folio}: o chu thich cua hop tai L0+16",
              len(sq) == 1 and abs(sq[0][0] - (L0[folio % 2] + 16)) <= 2, sq)

    # 7. bo dem va tham chieu
    m = re.search(r"REFS(.*?)ENDREFS", " ".join(" ".join(t.split()) for t in texts))
    got = m.group(1).split() if m else []
    check("tham chieu Figure/Table dung so, hai bo dem doc lap",
          got == ["4.1", "4.1", "4.2", "4.11", "4.12", "4.2"], got)

    # 8. hang nhieu dong cao them dung 26 px moi dong (CMP-27)
    h = {k: float(v) for k, v in re.findall(r"HEIGHT (\w+) ([\d.]+)pt", log)}
    px = lambda pt: pt / 72.27 * 72 * 1569 / 612
    for d in ("compact", "relaxed"):
        extra = px(h.get(d + "3", 0) - h.get(d + "1", 0))
        check(f"{d}: o 3 dong cao hon o 1 dong 2 x 26 px", abs(extra - 51.9) <= 1, round(extra, 2))
    check("preset exam dung duoc", h.get("exam2", 0) > 0)
    check("log khong co Overfull", "Overfull" not in log,
          re.findall(r"Overfull.*", log)[:3])

    print(f"  so phep kiem khong dat: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

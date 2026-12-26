"""Giai doan 8: HANH VI cac khoi mo trang (pages/behopen.tex va ban grid)."""
import re
import sys

import numpy as np
import pymupdf

from compare import BUILD, render
from opener_measure import ORANGE, block, mask, text_lines

COL = {"gray": (110, 111, 115), 1: (103, 181, 45), 2: (0, 154, 60), 12: (0, 94, 176)}
failed = 0


def check(label, ok, detail=""):
    global failed
    failed += not ok
    print(f"    {'DAT' if ok else 'LOI'}  {label}{'' if ok else '  ' + str(detail)}")


def load(name):
    path = BUILD / f"{name}.pdf"
    with pymupdf.open(path) as d:
        n = d.page_count
        text = [" ".join(p.get_text().split()) for p in d]
    return [render(path, i) for i in range(n)], text


def darkest(a, y0, y1, x0=380, x1=1450):
    reg = a[y0:y1, x0:x1].reshape(-1, 3)
    return reg[np.argsort(reg.sum(1))[:120]].mean(0)


def baselines(a, y0, y1):
    return [l[0] for l in text_lines(a, (385, y0, 1450, y1),
                                     lambda q: (765 - q.sum(2)) > 250)]


def orange_rows(a, minw=500):
    m = mask(a, ORANGE, 90)
    ys = np.where(m.sum(1) > minw)[0]
    return ys


def main():
    pages, text = load("behopen")
    grid, _ = load("behopengrid")
    check("so trang = 15 (ca hai ban)", len(pages) == 15 and len(grid) == 15,
          (len(pages), len(grid)))

    # 1. khoi mo FM tren hai mat, hai che do opener-parity
    for idx, folio in ((0, 1), (3, 4)):
        want_src = 133 if folio % 2 == 0 else 166     # CF-02: hoan doi
        want_grid = 132 if folio % 2 else 165
        for pg, want, tag in ((pages, want_src, "source"), (grid, want_grid, "grid")):
            b = block(pg[idx], COL["gray"])[0]
            check(f"FM trang {folio} ({tag}): mep khoi {want} px", abs(b[0] - want) <= 2, b)

    # 2. khoi mo chuong: vi tri theo mat giay, mau theo chuong, khong header
    for idx, ch, folio in ((4, 1, 1), (7, 2, 4), (9, 12, 6)):
        a = pages[idx]
        b = block(a, COL[ch])[0]
        want = 132 if folio % 2 else 165
        check(f"chuong {ch} (trang {folio}): khoi tai L0 = {want}, cao 244",
              abs(b[0] - want) <= 2 and b[2] == 0 and abs(b[3] - 244) <= 2, b)
        head = a[100:160, 420:1560]
        check(f"chuong {ch}: trang mo khong co header",
              int(((765 - head.sum(2)) > 60).sum()) == 0,
              int(((765 - head.sum(2)) > 60).sum()))
        # so chuong (muc trang) nam tron trong khoi, cach mep >= 10 px
        reg = a[40:238, b[0] + 2:b[1] - 2]
        ys, xs = np.where(reg.sum(2) > 690)
        check(f"chuong {ch}: so chuong nam trong khoi",
              len(xs) > 0 and xs.min() >= 10 and (b[1] - b[0] - 4) - xs.max() >= 6,
              (xs.min(), xs.max()) if len(xs) else None)

    # 3. trang tiep theo co header, rule dung mau chuong
    for idx, ch in ((5, 1), (6, 1), (8, 2), (10, 12)):
        rule = pages[idx][139:141, 700:900].reshape(-1, 3).mean(0)
        check(f"trang {idx + 1}: rule header mau chuong {ch}",
              np.abs(rule - COL[ch]).sum() < 60, rule.round())

    # 4. mau chu than: den o moi trang mo (loi mau tran)
    for idx, y0 in ((0, 260), (3, 260), (5, 180)):
        d = darkest(pages[idx], y0, 400)
        check(f"trang {idx + 1}: chu than mau den", d.sum() < 90, d.round())

    # 5. chu thich khong lam ro mau
    i = next((k for k, t in enumerate(text) if "Black line after the group" in t), None)
    if i is None:
        check("tim thay trang chu mau", False)
    else:
        a = pages[i]
        lines = text_lines(a, (385, 175, 1450, 600),
                           lambda q: (765 - q.sum(2)) > 250)
        kinds = []
        for base, x0, x1 in lines:
            reg = a[base - 22:base + 6, x0:x1].reshape(-1, 3)
            c = reg[np.argsort(reg.sum(1))[:60]].mean(0)
            kinds.append("R" if c[0] > 150 and c[1] < 90 else
                         "K" if c.sum() < 90 else "?")
        # hang dau: do; vat the gia; chu do sau; chu den sau nhom
        check("chu do truoc/sau chu thich giu mau, chu sau nhom mau den",
              kinds[0] == "R" and kinds[-2] == "R" and kinds[-1] == "K", kinds)

    # 6. hop Essential Ideas o cuoi trang chuyen NGUYEN sang trang sau
    i = next(k for k, t in enumerate(text) if "Dummy idea number 4." in t and k > 10)
    check("tab, y va rule cung mot trang", "ESSENTIAL IDEAS" in text[i], text[i][:60])
    check("trang truoc khong con phan nao cua hop",
          len(orange_rows(pages[i - 1], 20)) == 0, len(orange_rows(pages[i - 1], 20)))
    check("hop cuoi trang co rule day", (np.diff(orange_rows(pages[i])) > 5).any(), "")

    # 7. rule day cach dong cuoi 10 px; tieu de muc sau hop cach day rule 88 px
    a = pages[4]
    rows = orange_rows(a, 900)
    rule_top = int(rows[rows > rows.min() + 60].min())
    rule_bot = int(rows.max()) + 1
    last = max(b for b in baselines(a, 345, rule_top))
    check("rule day cach baseline cuoi ~10 px", 8 <= rule_top - last <= 12, rule_top - last)
    sec = baselines(a, rule_bot + 5, rule_bot + 130)[0]
    check("tieu de muc ngay sau hop: 88 px duoi rule", abs(sec - rule_bot - 88) <= 3,
          sec - rule_bot)
    # co chu chen giua: khoang MAC DINH cua \ibsection (24 bp [HYPOTHESIS] tu GD3;
    # chu tieu de cao hon leading nen TeX dung lineskip: do duoc ~103 px)
    a = pages[7]
    bl = baselines(a, 700, 1500)
    t_i = next(k for k in range(1, len(bl)) if bl[k] - bl[k - 1] > 60)
    check("co chu chen giua: dung khoang mac dinh (~103 px), khong dung 88 px sau rule",
          abs(bl[t_i] - bl[t_i - 1] - 103) <= 4, bl[t_i] - bl[t_i - 1])
    # khoang truyen tay thang khoang rieng cua hop
    a = pages[9]
    rows = orange_rows(a, 900)
    rb = int(rows.max()) + 1
    sec = baselines(a, rb + 5, rb + 220)[0]
    check("khoang truyen tay duoc ton trong (40 bp, ~134 px)",
          abs(sec - rb - 134) <= 8, sec - rb)

    # 8. ten dai tu xuong dong, dong dau tai 213, khong tran le, hop nam duoi
    tl = text_lines(a, (410, 150, 1500, 400), lambda q: mask(q, COL[12], 150))
    check("ten chuong dai: 3 dong, dong dau baseline 213",
          len(tl) == 3 and abs(tl[0][0] - 213) <= 2, tl)
    check("ten dai khong tran mep phai", bool(tl) and max(t[2] for t in tl) <= 1440, tl)
    tab = int(orange_rows(a, 200).min())
    check("tab Essential Ideas cach baseline cuoi cua ten 69 px",
          bool(tl) and abs(tab - tl[-1][0] - 69) <= 3, (tab, tl[-1][0] if tl else None))

    # 9. bo dem theo chuong va muc luc
    allt = " ".join(text)
    m = re.search(r"REFS (.*?) ENDREFS", allt)
    got = m.group(1).split() if m else []
    check("Figure, cau hoi dat lai theo chuong", got == ["1.1", "1", "2.1", "1"], got)
    aux = (BUILD / "behopen.aux").read_text(encoding="utf-8", errors="replace")
    ch = re.findall(r"contentsline \{chapter\}\{\\numberline \{(\d+)\}([^}]*)\}", aux)
    check("muc luc: 3 chuong 1, 2, 12; dung ten ngan",
          [c[0] for c in ch] == ["1", "2", "12"] and ch[1][1] == "Short two", ch)

    log = (BUILD / "behopen.log").read_text(encoding="utf-8", errors="replace")
    check("log khong co Overfull", "Overfull" not in log,
          re.findall(r"Overfull.*", log)[:3])
    print(f"  so phep kiem khong dat: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

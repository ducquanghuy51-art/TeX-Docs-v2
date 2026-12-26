"""Kiem hanh vi cot le tren mg-beh-on.pdf / mg-beh-off.pdf (hai luot tu trang thai sach)."""
import re
import sys

import numpy as np
import pymupdf

from compare import BUILD, render
from margin_measure import GREEN, icons, mask

failed = 0


def check(label, ok, detail=""):
    global failed
    failed += not ok
    print(f"  {'DAT      ' if ok else 'KHONG DAT'}  {label}  {detail}")


def words(path, pages=(0, 1)):
    with pymupdf.open(path) as d:
        return [(p, round(w[0], 2), round(w[1], 2), w[4])
                for p in pages for w in d[p].get_text("words")]


print("vi tri ngang cua icon")
for page, folio, L in [(0, 1, 391), (1, 2, 424)]:
    a = render(BUILD / "mg-beh-on.pdf", page)
    for kind, right, n in [("globe", -39, 4), ("gears", -25, 1), ("hand", -32, 1)]:
        got = [b[1] - L for b in icons(a, folio, kind)]
        ok = len(got) == n and all(abs(g - right) <= 2 for g in got)
        check(f"trang {folio} ({'le' if folio % 2 else 'chan'}) {kind}: {n} icon cung mep phai "
              f"L{right:+d}", ok, f"(do {got})")

print("vat the le khong day chu")
on = [w for w in words(BUILD / "mg-beh-on.pdf")]
off = [w for w in words(BUILD / "mg-beh-off.pdf")]
same = len(on) == len(off) and all(
    a[0] == b[0] and a[3] == b[3] and abs(a[1] - b[1]) < 0.05 and abs(a[2] - b[2]) < 0.05
    for a, b in zip(on, off))
check("co va khong icon: moi tu o cung mot cho", same, f"({len(on)} va {len(off)} tu)")

print("chu thich va bo dem")
text = " ".join(w[3] for w in words(BUILD / "mg-beh-on.pdf", (0,)))
nums = re.findall(r"(Figure|Table)\s*(\d+\.\d+)", text)
want = [("Figure", "3.1"), ("Figure", "3.2"), ("Table", "3.1"), ("Figure", "3.3")]
check("bo dem tang dung mot lan moi chu thich", nums[:4] == want, f"({nums[:5]})")
check("\\ref toi hinh co nhan", "see figure 3.3" in text or "see figure 3.6" in text,
      f"({re.findall(r'see figure \S+', text)})")

print("so luot bien dich")
log = (BUILD / "mg-beh-on.log").read_text(errors="ignore")
check("luot 2 tu trang thai sach khong con canh bao vi tri",
      "Vat the le chua co vi tri" not in log)

print("thanh moc vat qua hai trang [HYPOTHESIS, WL-32]")
stems = []
for page, folio in [(2, 3), (3, 4)]:
    a = render(BUILD / "mg-beh-on.pdf", page)
    l0 = 132 if folio % 2 else 165
    col = mask(a[:, l0:l0 + 6], GREEN, 60).any(1)
    ys = np.where(col[175:1975])[0] + 175
    stems.append((int(ys.min()), int(ys.max()) + 1) if len(ys) else None)
check("trang dau: thanh chay toi day vung chu (px 1921)",
      stems[0] is not None and abs(stems[0][1] - 1921) <= 3, f"({stems[0]})")
with pymupdf.open(BUILD / "mg-beh-on.pdf") as d:
    pg = d[3]
    base = [ln["spans"][0]["origin"][1] * 1569 / pg.rect.width
            for b in pg.get_text("dict")["blocks"] for ln in b.get("lines", [])
            if ln["spans"][0]["text"].startswith("Qin")]
check("trang sau: thanh tu dinh vung chu toi baseline dong cuoi cua noi dung",
      stems[1] is not None and base and abs(stems[1][0] - 180) <= 3
      and abs(stems[1][1] - max(base)) <= 3,
      f"({stems[1]}, baseline cuoi {max(base) if base else None:.0f})")
print(f"\nso phep kiem khong dat: {failed}")
sys.exit(1 if failed else 0)

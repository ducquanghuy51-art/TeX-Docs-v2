"""Characters per line per column. Usage: python -I tools/colcheck.py file.pdf"""
import sys
import pymupdf as fitz
doc = fitz.open(sys.argv[1])
p = doc[0]
W = p.rect.width
rows = {}
for b in p.get_text("dict")["blocks"]:
    for ln in b.get("lines", []):
        txt = "".join(s["text"] for s in ln["spans"])
        if len(txt.strip()) < 15:
            continue
        x0 = ln["bbox"][0]
        rows.setdefault(round(ln["bbox"][1]), []).append((x0, ln["bbox"][2], len(txt.strip()), ln["spans"][0]["size"]))
groups = {"main(65.5%)": [], "margin(31%)": [], "3col": []}
for y, items in rows.items():
    items.sort()
    if len(items) >= 3:
        groups["3col"] += [i[2] for i in items]
    else:
        for x0, x1, n, sz in items:
            w = x1 - x0
            (groups["main(65.5%)"] if w > 250 else groups["margin(31%)"]).append(n)
for k, v in groups.items():
    if v:
        print(f"{k:14s} lines={len(v):3d} mean chars/line={sum(v)/len(v):5.1f} min={min(v)} max={max(v)}")

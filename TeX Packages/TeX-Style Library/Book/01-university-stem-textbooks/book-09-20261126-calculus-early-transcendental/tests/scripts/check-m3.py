#!/usr/bin/env python3
"""check-m3.py <pdf> [page...] : baseline/x/rect/line report (y from top, bp)."""
import sys,collections,pdfplumber
pdf=pdfplumber.open(sys.argv[1]); pages=[int(a) for a in sys.argv[2:]] or range(1,len(pdf.pages)+1)
for n in pages:
    p=pdf.pages[n-1]; H=float(p.height); print(f"--- page {n}")
    L=collections.defaultdict(list)
    for c in p.chars:
        if c['text'].strip(): L[round(H-c['matrix'][5],1)].append(c)
    for y in sorted(L):
        cs=sorted(L[y],key=lambda c:c['x0']); print(f"base {y:6.1f} x {cs[0]['x0']:6.1f}-{cs[-1]['x1']:6.1f} sz {cs[0]['size']:5.1f} {''.join(c['text'] for c in cs)[:28]!r}")
    for r in p.rects:
        w=r['x1']-r['x0'];h=r['bottom']-r['top']
        if w>3 and h>3 and w<700: print(f"rect x {r['x0']:.1f}-{r['x1']:.1f} y {r['top']:.1f}-{r['bottom']:.1f}")
    for l in p.lines: print(f"line y {l['top']:.1f}")

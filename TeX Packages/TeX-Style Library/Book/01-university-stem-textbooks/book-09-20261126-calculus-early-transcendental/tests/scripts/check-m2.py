#!/usr/bin/env python3
"""M2 geometry checker: baselines (top-origin, bp), x extents, rules.  usage: check-m2.py file.pdf"""
import sys, pdfplumber, collections
pdf = pdfplumber.open(sys.argv[1])
for n, p in enumerate(pdf.pages, 1):
    H = float(p.height)
    lines = collections.defaultdict(list)
    for c in p.chars:
        if c['text'].strip() == '' : continue
        lines[round(H - c['matrix'][5], 1)].append(c)
    print(f"--- pdf page {n}  size {p.width}x{H}")
    ys = sorted(lines)
    show = ys if len(ys) <= 6 else ys[:3] + ['...'] + ys[-3:]
    for y in show:
        if y == '...': print('   ...'); continue
        cs = lines[y]; txt = ''.join(c['text'] for c in sorted(cs, key=lambda c: c['x0']))[:38]
        print(f"   baseline {y:7.1f}  x0 {min(c['x0'] for c in cs):6.1f}  x1 {max(c['x1'] for c in cs):6.1f}  {txt!r}")
    for l in p.lines[:0]: pass
    for l in p.lines:
        print(f"   line x {l['x0']:.1f}-{l['x1']:.1f} y {l['top']:.1f}-{l['bottom']:.1f} w {l.get('linewidth')}")
    for r in p.rects:
        w, h = r['x1'] - r['x0'], r['bottom'] - r['top']
        if (w > 3 and h > 3 and w < 700) or h < 2:
            print(f"   rect x {r['x0']:.1f}-{r['x1']:.1f} y {r['top']:.1f}-{r['bottom']:.1f} ({w:.1f}x{h:.1f})")

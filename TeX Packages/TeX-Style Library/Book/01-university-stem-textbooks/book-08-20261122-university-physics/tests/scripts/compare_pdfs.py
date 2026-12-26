"""Exact comparison of two run_all build folders (plan-004 gate QG-4: a refactor
must not change any output).

Usage: python -I tools/compare_pdfs.py OLD_BUILD NEW_BUILD

For every <case>_<engine>/<case>_<engine>.pdf found in OLD_BUILD it compares,
page by page: every word with its position, every vector path (rectangle, fill,
stroke, width) and a 80 dpi rendering. Positions are compared to 0.02 bp.
Exit code 1 on any difference or missing file.
"""
import glob
import os
import sys

import pymupdf


def sig(page):
    words = [(w[4], tuple(round(v / 0.02) for v in w[:4])) for w in page.get_text("words")]
    paths = []
    for d in page.get_drawings():
        paths.append((tuple(round(v / 0.02) for v in d["rect"]),
                      tuple(round(c, 3) for c in d["fill"]) if d.get("fill") else None,
                      tuple(round(c, 3) for c in d["color"]) if d.get("color") else None,
                      round(d["width"], 3) if d.get("width") else None,
                      d.get("dashes"), len(d["items"])))
    return words, paths, page.get_pixmap(dpi=80).samples


def main():
    old, new = sys.argv[1], sys.argv[2]
    files = sorted(glob.glob(os.path.join(old, "*_*latex", "*.pdf")))
    if not files:
        sys.exit("no PDFs found in " + old)
    bad = pages = 0
    for a in files:
        rel = os.path.relpath(a, old)
        b = os.path.join(new, rel)
        if not os.path.exists(b):
            print("MISSING in new build:", rel)
            bad += 1
            continue
        A, B = pymupdf.open(a), pymupdf.open(b)
        if len(A) != len(B):
            print(f"PAGES differ: {rel} {len(A)} -> {len(B)}")
            bad += 1
            continue
        for i in range(len(A)):
            pages += 1
            sa, sb = sig(A[i]), sig(B[i])
            what = [n for n, x, y in zip(("text", "paths", "pixels"), sa, sb) if x != y]
            if what:
                bad += 1
                if bad <= 12:
                    print(f"DIFF {rel} page {i + 1}: {', '.join(what)}")
    print(f"compared {len(files)} PDFs, {pages} pages: {bad} difference(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

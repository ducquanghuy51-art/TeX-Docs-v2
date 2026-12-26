"""Measure layout defects in a PDF (plan-002, Step 0.2).
Usage: python -I tools/measure_pdf.py file.pdf [file2.pdf ...]
Reports per page: white fraction, smallest effective text size, text beyond the
page margins, black-filled rectangles. Exit code 1 if any defect is found.
Thresholds: MIN_SIZE 5.5pt, MARGIN 34pt, BLACK area > 100 sq pt."""
import sys
import pymupdf as fitz

MIN_SIZE = 5.5
MARGIN = 34.0
BLACK_AREA = 100.0

def page_report(page, no):
    issues = []
    W, H = page.rect.width, page.rect.height
    pix = page.get_pixmap(dpi=30, colorspace=fitz.csGRAY)
    white = sum(1 for b in pix.samples if b > 245) / len(pix.samples)
    sizes = []
    for blk in page.get_text("dict")["blocks"]:
        for ln in blk.get("lines", []):
            for sp in ln["spans"]:
                if sp["text"].strip():
                    sizes.append((sp["size"], sp["text"].strip()[:20]))
    min_size = min(sizes) if sizes else (0, "")
    if sizes and min_size[0] < MIN_SIZE:
        small = sorted(set(round(s, 1) for s, _ in sizes if s < MIN_SIZE))
        issues.append(f"small text {small} pt (e.g. '{min_size[1]}')")
    over = [w for w in page.get_text("words") if w[2] > W - MARGIN + 2 or w[0] < MARGIN - 2]
    if over:
        issues.append(f"{len(over)} word(s) beyond margins, max x1={max(w[2] for w in over):.1f} (page {W:.1f})")
    blacks = []
    for d in page.get_drawings():
        f = d.get("fill")
        r = d["rect"]
        if f and max(f) < 0.02 and r.width * r.height > BLACK_AREA:
            blacks.append(r)
    if blacks:
        issues.append(f"{len(blacks)} black fill(s), e.g. {blacks[0]}")
    return white, min_size[0], issues

def main(paths):
    bad = 0
    for path in paths:
        doc = fitz.open(path)
        print(f"== {path} ({len(doc)} pages)")
        for i, pg in enumerate(doc, 1):
            white, ms, issues = page_report(pg, i)
            flag = "FAIL" if issues else "ok"
            print(f"  p{i:02d} white={white:.2f} min_size={ms:.1f} {flag}")
            for s in issues:
                print(f"       - {s}")
            bad += bool(issues)
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

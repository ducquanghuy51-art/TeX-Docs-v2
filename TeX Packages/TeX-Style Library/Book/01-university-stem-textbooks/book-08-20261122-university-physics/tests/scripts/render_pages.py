"""Render every page of a PDF to PNG. Usage: python -I render_pages.py in.pdf out_dir prefix [dpi]"""
import sys, os
import pymupdf as fitz
pdf, out, prefix = sys.argv[1], sys.argv[2], sys.argv[3]
dpi = int(sys.argv[4]) if len(sys.argv) > 4 else 75
os.makedirs(out, exist_ok=True)
doc = fitz.open(pdf)
for i, p in enumerate(doc, 1):
    p.get_pixmap(dpi=dpi).save(os.path.join(out, f"{prefix}_p{i:02d}.png"))
print(f"{pdf}: {len(doc)} pages -> {out}")

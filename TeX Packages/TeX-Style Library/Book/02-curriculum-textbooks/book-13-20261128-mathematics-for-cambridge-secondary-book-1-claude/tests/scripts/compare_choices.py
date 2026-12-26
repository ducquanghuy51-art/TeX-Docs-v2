#!/usr/bin/env python3
"""Tờ so các lựa chọn font cần người duyệt (cổng M3). Đầu ra: build/specimen/choice-*.png.

Cần raw/ (mã 77 nếu thiếu). Ảnh có cắt từ sách gốc nên chỉ nằm trong build/.
"""

import sys

sys.dont_write_bytecode = True

import numpy as np
import pymupdf
from PIL import Image, ImageDraw

import measure_probes as mp
import measure_type as mt
import survey_fonts as sf

if not (mp.RAW_PDF.is_file() and mt.SAMPLES.is_file()):
    print("BO QUA: thieu tai lieu goc hoac chuoi mau trong raw/.")
    sys.exit(mp.EXIT_SKIP)

types = mt.load_samples(); orig = mt.original_inks(types)

def row_images(role, fonts, picks):
    """picks: (kiểu, mẫu). Trả về danh sách hàng: (nhãn, [ảnh gốc, ảnh font 1, ảnh font 2...])."""
    columns = []
    for label, f in fonts:
        fit = sf.fit_role(role, label, f, types, orig)
        bodies = [sf.body(f, fit[n]['size'], fit[n]['stretch'], types[n]['samples'][i]['text']) for n, i in picks]
        columns.append(mt.render_strips('choices', sf.PREAMBLE, bodies))
    rows = []
    with pymupdf.open(mp.RAW_PDF) as doc:
        for j, (n, i) in enumerate(picks):
            s = types[n]['samples'][i]; x0, y0, x1, y1 = s['box']
            page = mp.fit_height(mp.decode_image(mp.raw_page_bytes(doc, s['page'])), 'p')
            images = [Image.fromarray(page[y0:y1, x0:x1])]
            for strips in columns:
                a = strips[j]; ys, xs = (a.sum(2) < 384).nonzero()
                top = mt.BASELINE_Y - (y1 - y0) + int(0.3 * (y1 - y0))
                images.append(Image.fromarray(a[top:top + (y1 - y0), max(xs.min() - 4, 0): xs.max() + 5]))
            rows.append((n, images))
    return rows

def compose(title, headers, rows, path, k=2):
    colw = [max(r[1][c].width for r in rows) * k + 30 for c in range(len(headers))]
    heights = [max(i.height for i in r[1]) * k + 12 for r in rows]
    sheet = Image.new('RGB', (sum(colw), sum(heights) + 44), 'white'); d = ImageDraw.Draw(sheet)
    d.text((6, 4), title, fill=(0, 0, 0))
    x = 0
    for c, h in enumerate(headers):
        d.text((x + 6, 24), h, fill=(190, 0, 0)); x += colw[c]
    y = 44
    for (name, images), height in zip(rows, heights):
        x = 0
        for c, im in enumerate(images):
            sheet.paste(im.resize((im.width * k, im.height * k), Image.LANCZOS), (x + 6, y + 4)); x += colw[c]
        y += height; d.line((0, y - 3, sheet.width, y - 3), fill=(190, 190, 190))
    sheet.save(path); print(path, sheet.size)

out = mp.PROJECT / 'build' / 'specimen'; out.mkdir(parents=True, exist_ok=True)
compose('LUA CHON 1 - slab dam', ['ban goc', 'A: Roboto Slab Bold (tieu de, muc luc)', 'B: Alfa Slab One (chu tren tab)'],
        row_images('slab-bold', [('Roboto', 'RobotoSlab-Bold.otf'), ('Alfa', 'AlphaSlabOne-Regular.otf')],
                   [('hero', 1), ('ch', 1), ('boxtab', 1), ('toc-ch', 0), ('toc-tab', 1), ('extab', 0)]),
        out / 'choice-1-slab.png')
compose('LUA CHON 2 - sans thuong', ['ban goc', 'A: Libre Franklin (dang dung)', 'B: TeX Gyre Heros'],
        row_images('sans-regular', [('LF', 'LibreFranklin-Regular.otf'), ('Heros', 'texgyreheros-regular.otf')],
                   [('boxsans', 0), ('boxsans', 1), ('call', 0), ('call', 2)]),
        out / 'choice-2-sans.png')

# Chu viet tay: khong khop so do, chi de duyet bang mat. Van ban tu viet.
texts = ['Line up the units first!', 'Remember: 10 mm = 1 cm']
fonts = [('Comic Neue (dang dung)', 'ComicNeue-Regular.otf'), ('QT Handwriting', 'QTHandwriting.otf')]
bodies = [sf.body(f, 20, 1.0, t) for _, f in fonts for t in texts]
strips = mt.render_strips('choices', sf.PREAMBLE, bodies)
with pymupdf.open(mp.RAW_PDF) as doc:
    page = mp.fit_height(mp.decode_image(mp.raw_page_bytes(doc, 8)), 'p')
bubble = Image.fromarray(page[708:782, 368:526])
sheet = Image.new('RGB', (1100, 330), 'white'); d = ImageDraw.Draw(sheet)
d.text((6, 4), 'LUA CHON 3 - chu viet tay (bong thoai): ban goc | hai ung vien', fill=(0, 0, 0))
sheet.paste(bubble.resize((bubble.width * 2, bubble.height * 2), Image.LANCZOS), (6, 30))
for fi, (label, _) in enumerate(fonts):
    d.text((350, 30 + fi * 140), ('A: ' if fi == 0 else 'B: ') + label, fill=(190, 0, 0))
    for ti in range(len(texts)):
        a = strips[fi * len(texts) + ti]; ys, xs = (a.sum(2) < 384).nonzero()
        crop = Image.fromarray(a[mt.BASELINE_Y - 22: mt.BASELINE_Y + 9, 24: xs.max() + 5])
        sheet.paste(crop.resize((crop.width * 2, crop.height * 2), Image.LANCZOS), (350, 48 + fi * 140 + ti * 56))
sheet.save(out / 'choice-3-hand.png'); print(out / 'choice-3-hand.png')

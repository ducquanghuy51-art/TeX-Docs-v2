"""Measure B4 PDFs and render equal-scale evidence, without editing them."""
from pathlib import Path
import hashlib
import json
import re

import pymupdf
from PIL import Image, ImageDraw

repo = Path(__file__).resolve().parents[2]
output = repo / 'validation/B4-2026-11-05'
build = json.loads((output / 'build-result.json').read_text())
analysis = {'method': 'Exact TeX points; 10pt book ladder scaled uniformly; fixed fontsize calls and geometry unchanged.', 'profiles': {}}

def lines(page):
    return [l for b in page.get_text('dict')['blocks'] if 'lines' in b for l in b['lines']]

def text(line):
    return ''.join(s['text'] for s in line['spans'])

def paragraph(document):
    for index, page in enumerate(document):
        ls = lines(page)
        for i, line in enumerate(ls):
            if text(line).startswith('You can find solutions to the equation'):
                selected = []
                for next_line in ls[i:]:
                    selected.append(text(next_line))
                    joined = re.sub(r'-\s+', '', ' '.join(selected))
                    if 'complex numbers.' in joined:
                        return {'page': index + 1, 'line_count': len(selected), 'lines': selected}
    raise RuntimeError('Common paragraph not found')

for profile, item in build['profiles'].items():
    size = float(item['body_pt'])
    summary = {'body_tex_pt': size, 'documents': {}}
    for name in ['components', 'pagination', 'typography']:
        folder = output / profile / name
        pdf = pymupdf.open(folder / f'{name}.pdf')
        log = (folder / f'{name}.log').read_text(encoding='utf-8', errors='replace')
        metrics = {'pages': len(pdf),
                   'overfull': len(re.findall(r'^Overfull ', log, re.M)),
                   'underfull': len(re.findall(r'^Underfull ', log, re.M)),
                   'missing_characters': len(re.findall(r'^Missing character:', log, re.M)),
                   'font_warnings': len(re.findall(r'^LaTeX Font Warning:', log, re.M)),
                   'stable': item['documents'][name]['stable'],
                   'geometry_tex_pt': dict(re.findall(r'^\* \\(paperwidth|paperheight|textwidth|textheight|oddsidemargin|evensidemargin|topmargin|headheight|headsep|footskip)=([-\d.]+)pt', log, re.M)),
                   'size_log': re.search(r'VT-PROFILE: ([^\n]+)', log).group(1),
                   'diagnostics': item['documents'][name]['diagnostics']}
        metrics['continuation_pages'] = [i + 1 for i, p in enumerate(pdf) if 'continued' in p.get_text()]
        if name == 'components':
            metrics['common_paragraph'] = paragraph(pdf)
            markers = {}
            for i, page in enumerate(pdf):
                for line in lines(page):
                    label = text(line)
                    if line['bbox'][1] > 50 and re.match(r'^(Example [1-6]|Exercise 1[A-C]|Mixed exercise 1|Summary of key points)', label):
                        markers.setdefault(label, []).append(i + 1)
            metrics['content_markers'] = markers
        if name == 'typography':
            span = next(s for p in pdf for l in lines(p) for s in l['spans'] if s['text'].startswith('REGULAR:'))
            metrics['measured_body_pdf_pt'] = span['size']
            metrics['body_font'] = span['font']
            assert abs(span['size'] - size * 72 / 72.27) < .02
        if name == 'pagination':
            numbers = [int(s['text'].strip()) for i in [7, 8] for l in lines(pdf[i]) for s in l['spans']
                       if s['text'].strip().isdigit() and s['color'] == 0x006B80 and s['size'] > size * .98]
            assert numbers == list(range(1, 36)), numbers
            metrics['long_summary_numbers'] = numbers
            texts = [p.get_text() for p in pdf]
            assert 'Example 1' not in texts[0] and 'Example 1' in texts[1]
            assert 'Summary of key points' not in texts[5] and 'Summary of key points' in texts[6]
            assert 'Reference checks: 1.1, 2.1, 3.1.' in texts[-1]
        # Full page color images, and both color/gray contact sheets.
        images = []
        for i, page in enumerate(pdf):
            pix = page.get_pixmap(dpi=120, alpha=False)
            image = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
            dest = folder / 'color'; dest.mkdir(exist_ok=True)
            image.save(dest / f'page-{i + 1:02d}.png')
            images.append(image)
        for mode in ['color', 'gray']:
            for start in range(0, len(images), 9):
                count = min(9, len(images) - start)
                sheet = Image.new('RGB', (810, 390 * ((count + 2) // 3)), '#E2E5E8')
                for j in range(count):
                    image = images[start + j].copy()
                    if mode == 'gray': image = image.convert('L').convert('RGB')
                    image.thumbnail((250, 355)); x = j % 3 * 270 + 10; y = j // 3 * 390 + 10
                    sheet.paste(image, (x, y))
                    ImageDraw.Draw(sheet).text((x, y + 360), f'{size:g} pt / {start + j + 1}', fill='black')
                sheet.save(folder / f'contact-{mode}-{start // 9 + 1:02d}.png')
        summary['documents'][name] = metrics
    analysis['profiles'][profile] = summary

geometries = [p['documents'][n]['geometry_tex_pt'] for p in analysis['profiles'].values() for n in ['components', 'pagination', 'typography']]
assert geometries[0] and all(g == geometries[0] for g in geometries)
analysis['all_geometries_identical'] = True
analysis['all_inputs_unchanged'] = all(hashlib.sha256((repo / p).read_bytes()).hexdigest() == h for p, h in build['input_sha256'].items())
assert analysis['all_inputs_unchanged']

# Equal-scale 100% reading comparison: same page crop in all three PDFs,
# no fit-to-width enlargement of the smaller text.
probe_docs = [pymupdf.open(output / p / 'typography/typography.pdf') for p in ['10p5', '11', '12']]
top = min(l['bbox'][1] for d in probe_docs for l in lines(d[0]) if text(l).startswith('REGULAR:')) - 8
bottom = max(l['bbox'][3] for d in probe_docs for l in lines(d[0]) if l['bbox'][3] < 680) + 12
comparison = Image.new('RGB', (3 * 1010, int((bottom - top) * 2) + 80), '#E2E5E8')
for column, profile in enumerate(['10p5', '11', '12']):
    document = pymupdf.open(output / profile / 'typography/typography.pdf')
    crop = document[0].get_pixmap(dpi=144, clip=pymupdf.Rect(45, top, 540, bottom), alpha=False)
    image = Image.frombytes('RGB', (crop.width, crop.height), crop.samples)
    comparison.paste(image, (column * 1010 + 10, 55))
    ImageDraw.Draw(comparison).text((column * 1010 + 10, 20), f'{analysis["profiles"][profile]["body_tex_pt"]:g} TeX pt / 144 dpi', fill='black')
comparison.save(output / 'reading-comparison.png')
(output / 'comparison.json').write_text(json.dumps(analysis, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
for profile, item in analysis['profiles'].items():
    c = item['documents']['components']; p = item['documents']['pagination']
    print(profile, 'pages', c['pages'], p['pages'], 'overfull', c['overfull'], p['overfull'],
          'underfull', c['underfull'], p['underfull'], 'paragraph lines', c['common_paragraph']['line_count'])

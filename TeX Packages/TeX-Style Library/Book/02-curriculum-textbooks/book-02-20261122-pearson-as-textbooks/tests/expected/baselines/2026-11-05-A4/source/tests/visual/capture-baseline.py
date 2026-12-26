"""Freeze an existing stable visual build; never overwrite an earlier baseline."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import shutil
from datetime import datetime, timezone, timedelta

import pymupdf
from PIL import Image, ImageDraw

repo = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser()
parser.add_argument('--build', default='validation/A3-2026-11-05')
parser.add_argument('--out', default='baselines/2026-11-05-A4')
args = parser.parse_args()
build = (repo / args.build).resolve()
target = (repo / args.out).resolve()
if target.exists():
    raise SystemExit('Refusing to overwrite baseline: ' + str(target))
result = json.loads((build / 'build-result.json').read_text(encoding='utf-8'))
for path, digest in result['input_sha256'].items():
    if hashlib.sha256((repo / path).read_bytes()).hexdigest() != digest:
        raise SystemExit('Input differs from build: ' + path)
for name in ['components', 'pagination']:
    if not result[name]['stable']:
        raise SystemExit('References are not stable: ' + name)
target.mkdir(parents=True, exist_ok=False)

def copy(source, relative):
    dest = target / relative
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, dest)

for path in result['input_sha256']:
    copy(repo / path, Path('source') / path)
for name in ['build.py', 'prepare-fixtures.py', 'capture-baseline.py',
             'A3-NOTES.md', 'fixtures/provenance.json']:
    copy(repo / 'tests/visual' / name, Path('source/tests/visual') / name)
copy(build / 'build-result.json', 'build-result.json')
copy(build / 'coverage-observations.json', 'A3-coverage-observations.json')
inventory = {}
diagnostics = {}
for name in ['components', 'pagination']:
    last = result[name]['passes'][-1]['pass']
    for source, dest in [(f'{name}.pdf', f'{name}.pdf'),
                         (f'pass-{last}.log', 'final.log'),
                         (f'pass-{last}.aux', 'final.aux'),
                         (f'pass-{last}.console.txt', 'final.console.txt')]:
        copy(build / name / source, Path(name) / dest)
    log = (target / name / 'final.log').read_text(encoding='utf-8', errors='replace')
    diagnostics[name] = {
        'warnings': re.findall(r'^.*Warning:.*$', log, re.M),
        'overfull': len(re.findall(r'^Overfull ', log, re.M)),
        'underfull': len(re.findall(r'^Underfull ', log, re.M)),
        'missing_characters': len(re.findall(r'^Missing character:', log, re.M)),
        'undefined_references': bool(re.search(r'undefined references|Reference .* undefined', log)),
        'rerun_requested': bool(re.search(r'Rerun to get|Label\(s\) may have changed|Please rerun', log)),
        'final_pass': last,
    }
    document = pymupdf.open(target / name / f'{name}.pdf')
    pages = []
    for index, page in enumerate(document):
        pix = page.get_pixmap(dpi=144, alpha=False, colorspace=pymupdf.csRGB)
        rgb = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
        for mode, im in [('color', rgb), ('gray', rgb.convert('L'))]:
            dest = target / name / mode / f'page-{index + 1:02d}.png'
            dest.parent.mkdir(exist_ok=True)
            im.save(dest)
        pages.append({'page': index + 1, 'size_pt': [page.rect.width, page.rect.height],
                      'pixels': [pix.width, pix.height],
                      'text_sha256': hashlib.sha256(page.get_text().encode('utf-8')).hexdigest(),
                      'example_continued': 'Example' in page.get_text() and 'continued' in page.get_text(),
                      'summary_continued': 'Summary of key points' in page.get_text() and 'continued' in page.get_text()})
    # A real book spread: page 1 on the right, then 2|3, 4|5, etc.
    for even in range(0, len(document) + 1, 2):
        if even == len(document) and even % 2 == 0 and not len(document) % 2:
            pass  # Last even page is intentionally shown opposite blank paper.
        spread = Image.new('RGB', (1106 * 2 + 24, 1503), '#FFFFFF')
        included = []
        for side, page_number in [(0, even), (1, even + 1)]:
            if 1 <= page_number <= len(document):
                with Image.open(target / name / 'color' / f'page-{page_number:02d}.png') as im:
                    im = im.convert('RGB'); im.thumbnail((1106, 1503))
                    spread.paste(im, (side * (1106 + 24), 0))
                included.append(str(page_number))
        dest = target / name / 'spreads'
        dest.mkdir(exist_ok=True)
        spread.save(dest / ('spread-' + '-'.join(included) + '.png'))
    for mode in ['color', 'gray']:
        for start in range(0, len(document), 9):
            count = min(9, len(document) - start)
            sheet = Image.new('RGB', (810, 390 * ((count + 2) // 3)), '#E2E5E8')
            for offset in range(count):
                page_number = start + offset + 1
                with Image.open(target / name / mode / f'page-{page_number:02d}.png') as im:
                    im = im.convert('RGB'); im.thumbnail((250, 355))
                    x = offset % 3 * 270 + 10; y = offset // 3 * 390 + 10
                    sheet.paste(im, (x, y))
                    ImageDraw.Draw(sheet).text((x, y + 360), f'{name} / {page_number}', fill='black')
            sheet.save(target / name / f'contact-{mode}-{start // 9 + 1:02d}.png')
    inventory[name] = {'page_count': len(document), 'pages': pages}

(target / 'inventory.json').write_text(json.dumps(inventory, indent=2) + '\n', encoding='utf-8')
(target / 'diagnostics.json').write_text(json.dumps(diagnostics, indent=2) + '\n', encoding='utf-8')
files = {p.relative_to(target).as_posix(): {'bytes': p.stat().st_size,
         'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}
         for p in sorted(target.rglob('*')) if p.is_file()}
manifest = {'created_at': datetime.now(timezone(timedelta(hours=7))).isoformat(timespec='seconds'),
            'step': 'A4', 'build_source': str(build), 'dpi': 144, 'renderer': pymupdf.VersionBind,
            'color': 'RGB', 'gray': 'Pillow RGB-to-L conversion; not a print ICC simulation',
            'files': files}
(target / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'baseline': str(target), 'pages': {n: v['page_count'] for n, v in inventory.items()},
                  'captured_files': len(files), 'diagnostics': diagnostics}, indent=2))

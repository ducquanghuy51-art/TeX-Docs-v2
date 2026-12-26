"""Check that page-dependent continuation labels have settled after pass 3."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
import json
import hashlib
import pymupdf as pdf

r = Path(__file__).resolve().parent
a = r / 'after'

def page_hashes(path):
    return [hashlib.sha256(p.get_pixmap().samples).hexdigest() for p in pdf.open(path)]

def check(name):
    aux = (a / f'{name}.aux').read_bytes()
    pages = page_hashes(a / f'{name}.pdf')
    result = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', name+'.tex'],
                            cwd=a, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (a / f'{name}-pass4.txt').write_bytes(result.stdout)
    assert result.returncode == 0, name
    assert aux == (a / f'{name}.aux').read_bytes(), (name, 'labels changed')
    assert pages == page_hashes(a / f'{name}.pdf'), (name, 'layout changed')
    return {'case': name, 'aux_unchanged': True, 'all_pages_pixel_unchanged': True}

with ThreadPoolExecutor(max_workers=3) as pool:
    results = list(pool.map(check, ['main', 'print', 'reading', 'columns-test', 'column-transitions-flow', 'pageflow-regression', 'compact', 'relaxed', 'main-softbadge', 'support-proof-print-softbadge', 'navigation-proof', 'navigation-proof-no-toc', 'navigation-proof-large']))
(r / 'convergence.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
print('PASS: pass 3 and pass 4 have identical labels and rendered pages in 13 cases.')

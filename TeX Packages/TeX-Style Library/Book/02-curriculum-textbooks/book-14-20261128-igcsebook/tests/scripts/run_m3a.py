#!/usr/bin/env python3
"""Run the temporary M3-A acceptance checks. Exit status 0 only if all pass.

Usage: python latex/tests/run_m3a.py
"""
import json
import pathlib
import re
import subprocess
import sys

import pymupdf

TESTS = pathlib.Path(__file__).resolve().parent
LATEX = TESTS.parent
BUILD = TESTS / 'build'
sys.path.insert(0, str(LATEX / 'tools'))
sys.path.insert(0, str(TESTS))
import check_log  # noqa: E402
import extract_geometry  # noqa: E402
from run_m2 import latexmk  # noqa: E402

EXP = json.loads((TESTS / 'expected' / 'm3a.json').read_text(encoding='utf-8'))
JOB = 'test-m3a-text-math'
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  -- {detail}' if detail else ''))


def near(a, b, tol=None):
    return a is not None and abs(a - b) <= (EXP['tolerance_bp'] if tol is None else tol)


class Page:
    def __init__(self, data, raw):
        self.data, self.raw = data, raw
        self.ox, self.oy = data['trim_origin']['x'], data['trim_origin']['y']
        self.spans = []
        for s in raw.get_texttrace():
            chars = s['chars']
            self.spans.append({'text': ''.join(chr(c[0]) for c in chars), 'font': s['font'], 'size': s['size'],
                               'x': chars[0][2][0] - self.ox, 'x1': chars[-1][3][2] - self.ox,
                               'base': chars[0][2][1] - self.oy, 'chars': chars})

    def key(self, key):
        """(x, baseline) of the test line that starts with this key."""
        for t in self.data['texts']:
            if t['text'].lstrip().startswith(key):
                return t['x0'], t['baseline']
        return None, None

    def bars(self):
        """Horizontal black rules: (x0, x1, centre y, thickness)."""
        found = []
        for d in self.raw.get_drawings():
            r = d['rect']
            if d['type'] == 's' and r.height < 0.01 and r.width < 150 and max(d['color'] or [1]) < 0.01:
                found.append((r.x0 - self.ox, r.x1 - self.ox, r.y0 - self.oy, d['width']))
            elif d['type'] == 'f' and r.height < 1 and r.width < 150 and max(d['fill'] or [1]) < 0.01:
                found.append((r.x0 - self.ox, r.x1 - self.ox, (r.y0 + r.y1) / 2 - self.oy, r.height))
        return sorted(found, key=lambda b: (b[2], b[0]))


def deltas(page, pairs):
    for name, a, b, want in pairs:
        ya, yb = page.key(a)[1], page.key(b)[1]
        got = None if ya is None or yb is None else yb - ya
        if isinstance(want, list):
            ok = got is not None and want[0] <= got <= want[1]
        else:
            ok = near(got, want)
        check(f'{name}: {a} -> {b} = {want}', ok, f'got {None if got is None else round(got, 3)}')


def lefts(page, items):
    for key, want in items:
        x = page.key(key)[0]
        check(f'left edge of {key} = {want}', near(x, want), f'got {x}')


def fraction_checks(page, spec):
    bars = page.bars()
    lines = {k: page.key(k)[1] for k in ('la-1', 'lb-1', 'lc-1', 'ld-1', 'le-1', 'lf-1', 'lg-1', 'lh-1', 'li-1', 'lj-1')}
    deltas(page, [tuple(row) for row in spec['pitch']])
    on_line = [b for b in bars if abs(lines['lc-1'] - spec['axis'] - b[2]) < 0.1]
    check('one bar, centred 2.5 above the baseline', len(on_line) == 1, str([round(b[2], 2) for b in bars[:3]]))
    if not on_line:
        return
    x0, x1, y, w = on_line[0]
    check('bar thickness 0.375', near(w, spec['rule'], 0.02), f'{w:.3f}')
    shown = spec['size'] * spec['face_stretch']  # the text trace reports the horizontal size
    figures = [s for s in page.spans if abs(s['size'] - shown) < 0.05 and x0 - 1 < s['x'] < x1 + 1
               and abs(s['base'] - y) < 9]
    above = [s for s in figures if s['base'] < y]
    below = [s for s in figures if s['base'] > y]
    ok = len(above) == 1 and len(below) == 1
    check('numerator 1.81 above and denominator 6.53 below the bar centre',
          ok and near(y - above[0]['base'], spec['num'], 0.06) and near(below[0]['base'] - y, spec['den'], 0.06),
          f"{[round(y - s['base'], 3) for s in above]} / {[round(s['base'] - y, 3) for s in below]}")
    if ok:
        widest = max(s['x1'] - s['x'] for s in above + below)
        check('bar longer than the wider part by 0.4', near(x1 - x0 - widest, 2 * spec['overhang'], 0.08),
              f'{x1 - x0 - widest:.3f}')
        mids = [(s['x'] + s['x1']) / 2 for s in above + below]
        check('both parts centred on the bar', all(near(m, (x0 + x1) / 2, 0.15) for m in mids))
    thin = [b for b in bars if abs(lines['lf-1'] - spec['axis'] - b[2]) < 0.1]
    check('key "thin" gives a 0.22 bar', len(thin) == 1 and near(thin[0][3], spec['thin'], 0.02),
          str([round(b[3], 3) for b in thin]))


def nesting_check(page):
    """The three bars of the nested fraction: no part may touch a bar or a neighbouring line."""
    y = page.key('md-1')[1]
    nest = [b for b in page.bars() if abs(b[2] - y) < 32 and b[0] > page.key('md-1')[0]]
    nest = [b for b in nest if y - 20 < b[2] < y + 20 and b[3] < 0.5]
    check('nested fraction draws three bars', len(nest) == 3, f'{len(nest)}')
    ink = []
    for s in page.raw.get_text('rawdict')['blocks']:
        for line in s.get('lines', []):
            for span in line['spans']:
                for c in span['chars']:
                    ink.append((c['c'], c['origin'][0] - page.ox, c['origin'][1] - page.oy, span['size']))
    # digit ink: from the baseline up to 0.68 em
    touching = []
    for x0, x1, by, w in nest:
        for ch, x, base, size in ink:
            if ch.isdigit() and x0 - 0.5 < x < x1 and base - 0.66 * size + 0.05 < by + w / 2 and base - 0.05 > by - w / 2:
                touching.append((ch, round(x, 1), round(base, 2), round(by, 2)))
    check('no figure of the nested fraction overlaps a bar', not touching, str(touching[:3]))


def main():
    BUILD.mkdir(exist_ok=True)
    lint = subprocess.run([sys.executable, str(LATEX / 'tools' / 'lint_ssot.py'), str(LATEX)],
                          capture_output=True, text=True)
    check('SSOT lint', lint.returncode == 0, lint.stdout.strip().splitlines()[-1])
    code, log = latexmk(JOB)
    check('build through latexmk', code == 0, f'exit {code}')
    if code:
        print('\n'.join(l for l in log.splitlines() if re.match(r'^!|^.*\.(tex|sty|cls|lua):\d+:', l))[:3000])
    else:
        report = check_log.analyse(log, EXP['log_allow'])
        bad = {k: v[:3] for k, v in report.items() if v and k != 'allowed'}
        check('log thresholds', not bad, str(bad) if bad else '')
        pt = {m.group(1): float(m.group(2)) * 72 / 72.27 for m in re.finditer(r'^REPORT\|(\w+)\|(-?[\d.]+)pt', log, re.M)}
        for key, want in EXP['settings'].items():
            check(f'setting {key} = {want}', near(pt.get(key), want, 0.005), f'{pt.get(key)}')
        pdf = BUILD / f'{JOB}.pdf'
        geo = extract_geometry.extract(str(pdf))
        doc = pymupdf.open(str(pdf))
        check('page count', len(geo['pages']) == EXP['pages'], f"{len(geo['pages'])}")
        pages = [Page(g, doc[i]) for i, g in enumerate(geo['pages'])]
        for index, spec in ((0, EXP['page1']), (1, EXP['page2']), (3, EXP['page4'])):
            deltas(pages[index], [tuple(row) for row in spec.get('deltas', [])])
            lefts(pages[index], spec.get('left', []))
        for key, mark, x in EXP['bullets']:
            index = 0 if key.startswith('b') else 1
            page = pages[index]
            tx, base = page.key(key)
            dots = [s for s in page.spans if s['text'] == '•' and near(s['base'], base)]
            check(f'bullet of {key} at x={x}, text 12 further', len(dots) == 1 and near(dots[0]['x'], x)
                  and near(tx - dots[0]['x'], mark), f"{[round(s['x'], 2) for s in dots]} text {tx}")
        # aligned rows: three baselines 12 apart, equals signs in one column
        signs = sorted((c[2][1] - pages[3].oy, c[2][0] - pages[3].ox)
                       for span in pages[3].spans for c in span['chars'] if c[0] == 61)[-3:]
        rows, xs = [y for y, _ in signs], [x for _, x in signs]
        check('aligned equations: leading 12 and one column of "="', len(signs) == 3
              and near(rows[1] - rows[0], 12) and near(rows[2] - rows[1], 12) and max(xs) - min(xs) < 0.4,
              f'rows {[round(v, 2) for v in rows]}, x {[round(v, 2) for v in xs]}')
        # a \[ \] display centres in the body column (164 .. 476 on this recto page)
        y = pages[0].key('pf-1')[1] + 24
        row = [c for span in pages[0].spans for c in span['chars'] if abs(c[2][1] - pages[0].oy - y) < 0.3]
        mid = (min(c[3][0] for c in row) + max(c[3][2] for c in row)) / 2 - pages[0].ox if row else None
        check('display centred in the body column', near(mid, 320.0, 1.0), f'centre {None if mid is None else round(mid, 2)}')
        head = ' '.join(s['text'] for s in pages[2].spans if s['base'] < 50)
        check('a fraction in a running-head mark prints in the head', 'Half' in head and '1' in head and '2' in head,
              repr(head))
        fraction_checks(pages[2], EXP['fraction'])
        nesting_check(pages[2])
        radicals = [b for b in pages[2].bars() if near(b[3], EXP['radical_rule'], 0.012)]
        check('radical rule 0.4', len(radicals) >= 2, f'{len(radicals)} rules of 0.4')
        fonts = sorted({s['font'] for p in pages for s in p.spans})
        print('fonts used:', ', '.join(fonts))
        digits = {s['font'] for s in pages[2].spans if abs(s['size'] - 8 * 1.078) < 0.05 and s['text'].isdigit()}
        check('fraction figures come from the serif text face', digits and all('Termes' in f and 'Math' not in f for f in digits),
              str(digits))
    failures = [n for n, good in results if not good]
    print(f'\nM3-A: {len(results) - len(failures)}/{len(results)} checks passed')
    for name in failures:
        print('  failed:', name)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())

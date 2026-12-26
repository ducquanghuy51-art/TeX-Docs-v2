#!/usr/bin/env python3
"""Run the temporary M4-A acceptance checks. Exit status 0 only if all pass.

Usage: python latex/tests/run_m4a.py
"""
import json
import math
import os
import pathlib
import re
import shutil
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
import run_m2b  # noqa: E402

EXP = json.loads((TESTS / 'expected' / 'm4a.json').read_text(encoding='utf-8'))
TOL = EXP['tolerance_bp']
JOB = 'test-m4a-exercise'
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  -- {detail}' if detail else ''))


def near(a, b, tol=TOL):
    return a is not None and abs(a - b) <= tol


def same_colour(c, name):
    return c is not None and all(abs(a - b) <= EXP['colour_tolerance'] for a, b in zip(c, EXP['colours'][name]))


def side(page_number):
    return EXP['L']['recto' if page_number % 2 else 'verso']


class Page:
    def __init__(self, data, raw, number):
        self.data, self.raw, self.number = data, raw, number
        ox, oy = data['trim_origin']['x'], data['trim_origin']['y']
        self.ox, self.oy = ox, oy
        self.spans = [{'text': ''.join(chr(c[0]) for c in s['chars']), 'x': s['chars'][0][2][0] - ox,
                       'x1': s['chars'][-1][3][2] - ox, 'base': s['chars'][0][2][1] - oy, 'size': s['size'],
                       'font': s['font']} for s in raw.get_texttrace()]
        self.keys = {}
        for t in data['texts']:
            m = re.match(r'\s*([a-z][a-z]-(?:\d+|[a-z]))\b', t['text'])
            if m and t['baseline'] > 60:
                self.keys.setdefault(m.group(1), (t['x0'], t['baseline']))

    def y(self, key):
        return self.keys.get(key, (None, None))[1]

    def x(self, key):
        return self.keys.get(key, (None, None))[0]

    def labels(self):
        return [s for s in self.spans if s['text'].replace(' ', '').startswith('Exercise')]


def label_checks(pages):
    for number, which, key in EXP['labels']:
        page, L = pages[number - 1], side(number)
        base = page.y(key)
        got = [s for s in page.labels() if s['text'].replace(' ', '') == 'Exercise' + which]
        check(f'label {which}: ends at L+96 on the baseline of its first line',
              len(got) == 1 and near(got[0]['x1'], L + 96, 0.1) and near(got[0]['base'], base, 0.05),
              str([(round(s['x1'] - L, 2), round(s['base'], 2), base) for s in got]))
        rules = [d for d in page.data['drawings'] if d['dots'] and base is not None
                 and near(d['dots'][0][1], base + 4) and same_colour(d['stroke'], 'purple')]
        ok = len(rules) == 1
        if ok:
            xs = [p[0] for p in rules[0]['dots']]
            ok = near(min(xs), L + 1) and near(max(xs), L + 95) and len(xs) == math.floor(94 / 4 + 0.5) + 1
        check(f'label {which}: dotted rule L+1..L+95, 4 below the baseline (STR-06)', ok,
              str([(round(d['dots'][0][0] - L, 2), round(d['dots'][-1][0] - L, 2), len(d['dots'])) for d in rules]))
    for number, which, key, why in EXP['continuation']:
        page, L = pages[number - 1], side(number)
        got = [s for s in page.labels()]
        ok = (len(got) == 1 and got[0]['text'].replace(' ', '') == f'Exercise{which}(cont)'
              and near(got[0]['x1'], L + 96, 0.1) and near(got[0]['base'], page.y(key), 0.05))
        dots = [d for d in page.data['drawings'] if d['dots'] and same_colour(d['stroke'], 'purple')]
        ok = ok and len(dots) == 1 and near(min(p[0] for p in dots[0]['dots']), L + 1)
        check(f'(cont) {which} on page {number} ({why}), fixed rule (CF-20)', ok,
              str([(s['text'], round(s['x1'] - L, 2), round(s['base'], 2)) for s in got]))
    for number, why in EXP['no_continuation']:
        got = pages[number - 1].labels()
        check(f'no (cont) on page {number} ({why})', not got, str([s['text'] for s in got]))


def grid_checks(pages):
    g = EXP['grids']
    page, L = pages[g['page'] - 1], side(g['page'])
    for prefix, n, count in g['sets']:
        pitch = (g['width'] + g['gutter']) / n
        if prefix == 'gf':
            items = [('gf-a', 0), ('gf-b', 1)]
        else:
            items = [(f'{prefix}-{c}', i) for i, c in enumerate(g['letters'][:count])]
        bad = []
        rows = {}
        for key, i in items:
            x, y = page.x(key), page.y(key)
            want = L + g['origin_from_L'] + (i % n) * pitch + 12
            if not near(x, want):
                bad.append((key, 'x', x, round(want, 2)))
            rows.setdefault(i // n, set()).add(None if y is None else round(y, 2))
        bases = [min(v, key=lambda a: a or 0) for _, v in sorted(rows.items())]
        row_ok = all(len(v) == 1 for v in rows.values()) and all(near(b - a, 11) for a, b in zip(bases, bases[1:]))
        check(f'grid of {n} column(s): pitch (300+18)/{n}, filled along the rows, 11 between rows',
              not bad and row_ok, str(bad[:3]) + ('' if row_ok else f' rows {bases}'))
    letters = [s for s in page.spans if len(s['text']) == 1 and s['text'] in g['letters'] and 'Bold' in s['font']]
    ok = bool(letters) and all(near(s['x'] % 1, s['x'] % 1) for s in letters)
    starts = {round(L + g['origin_from_L'] + k * (318 / n), 1) for _, n, _ in g['sets'] for k in range(n)}
    ok = ok and all(any(near(s['x'], a) for a in starts) for s in letters)
    check('part letters stand at the column starts', ok and len(letters) == 50, f'{len(letters)} letters')


def overlap_checks(pages):
    page = pages[2]
    rows = {}
    for key in ('ta-1', 'ta-4', 'ta-7'):
        rows[key] = page.y(key)
    column = [s for s in page.spans if rows['ta-1'] is not None and rows['ta-1'] - 8 < s['base'] < rows['ta-7'] + 3
              and side(3) + 132 < s['x'] < side(3) + 180]
    bars = sorted((d['rect'].y0 - page.oy) for d in page.raw.get_drawings()
                  if d['type'] == 's' and d['rect'].height < 0.01 and d['rect'].width < 30 and max(d['color']) < 0.01)
    digits = [(s['base'] - 0.68 * s['size'], s['base']) for s in column if s['size'] < 9]
    digits.sort()
    clashes = [(a, b) for a, b in zip(digits, digits[1:]) if b[0] < a[1] - 0.05]
    check('rows with fractions open up without touching each other', not clashes and len(digits) >= 4,
          f'rows {[rows[k] for k in rows]}, clashes {clashes[:2]}')
    pitches = [rows['ta-4'] - rows['ta-1'], rows['ta-7'] - rows['ta-4']]
    check('rows with fractions keep a pitch inside the observed 11..25 (RHY-06)',
          all(11 <= p <= 25 for p in pitches), str([round(p, 2) for p in pitches]))


def cells_of(page):
    fills = []
    for d in page.data['drawings']:
        for name in ('cream', 'head'):
            if same_colour(d['fill'], name):
                fills.append((d['bbox'], name))
    return fills


def table_checks(pages):
    t = EXP['tables']
    page, L = pages[t['page'] - 1], side(t['page'])
    fills = cells_of(page)
    blocks = []
    for box, name in sorted(fills, key=lambda f: (f[0][1], f[0][0])):
        for block in blocks:
            if box[1] <= block['y1'] + 0.05:
                block['cells'].append((box, name))
                block['y1'] = max(block['y1'], box[3])
                break
        else:
            blocks.append({'cells': [(box, name)], 'y1': box[3]})
    check('three tables on the page', len(blocks) == 3, f'{len(blocks)}')
    if len(blocks) != 3:
        return
    edges = [d for d in page.data['drawings'] if d['dots'] and same_colour(d['stroke'], 'tbldot')]
    whites = [d for d in page.data['drawings'] if d['stroke'] and same_colour(d['stroke'], 'white')
              and near(d['width'], 1, 0.01)]
    for name, block in zip(('ladder', 'xy', 'bank'), blocks):
        spec = t[name]
        cells = block['cells']
        xs = sorted({round(v, 2) for b, _ in cells for v in (b[0], b[2])})
        ys = sorted({round(v, 2) for b, _ in cells for v in (b[1], b[3])})
        if name == 'xy':
            want_w = [spec['first']] + [(spec['right'] - spec['x'] - spec['first']) / 10] * 10
        else:
            want_w = spec['widths']
        want_x = [L + spec['x']]
        for w in want_w:
            want_x.append(want_x[-1] + w)
        check(f'{name}: columns {[round(w, 2) for w in want_w][:4]} from L+{spec["x"]}',
              len(xs) == len(want_x) and all(near(a, b) for a, b in zip(xs, want_x)),
              str([round(v - L, 2) for v in xs]))
        heights = [b - a for a, b in zip(ys, ys[1:])]
        if 'rows' in spec:
            ok = len(heights) == len(spec['rows']) and all(near(a, b) for a, b in zip(heights, spec['rows']))
        else:
            ok = len(heights) == 2 and all(h >= spec['rows_min'] - TOL for h in heights)
        check(f'{name}: row heights', ok, str([round(h, 2) for h in heights]))
        heads = [b for b, kind in cells if kind == 'head']
        if name == 'ladder':
            check('ladder: no head cells; the empty top left cell is filled like the rest (sample folio 6)',
                  not heads and len(cells) == len(heights) * 2, f'{len(cells)} cells, heads {len(heads)}')
            inside = [s for s in page.spans if ys[0] < s['base'] < ys[-1] and xs[0] <= s['x'] < xs[-1]]
            for col in (0, 1):
                mine_text = [s for s in inside if xs[col] <= s['x'] < xs[col + 1]]
                ends = [s['x1'] for s in mine_text]
                widest = max(mine_text, key=lambda s: s['x1'] - s['x'])
                check(f'ladder column {col + 1}: figures end together, the widest one centred',
                      max(ends) - min(ends) < 0.1
                      and near((widest['x'] + widest['x1']) / 2, (xs[col] + xs[col + 1]) / 2, 0.3),
                      f'ends {sorted({round(e - L, 2) for e in ends})}')
            check('ladder: figures in the data face', all('Termes' in s['font'] and 'Bold' not in s['font'] for s in inside))
        elif spec['head'] == 'col':
            check(f'{name}: the first column holds the heads', bool(heads) and all(near(b[0], xs[0]) for b in heads))
        else:
            check(f'{name}: the first row holds the heads', len(heads) == len(want_w)
                  and all(near(b[1], ys[0]) for b in heads))
        mine = [d for d in edges if d['bbox'][1] >= ys[0] - 1.2 and d['bbox'][3] <= ys[-1] + 1.2]
        segs = []
        for d in mine:
            pts = d['dots']
            a, b = pts[0], pts[-1]
            span = math.dist(a, b)
            segs.append((tuple(round(v, 1) for v in a), tuple(round(v, 1) for v in b), span, len(pts)))
        rows_n, cols_n = len(ys) - 1, len(xs) - 1
        total = rows_n * (cols_n + 1) + cols_n * (rows_n + 1)
        check(f'{name}: every cell edge drawn exactly once, as its own run of dots (STR-07)',
              len(segs) == total and len({(s[0], s[1]) for s in segs}) == total, f'{len(segs)} runs, {total} edges')
        bad = [s for s in segs if s[3] != max(1, math.floor(s[2] / 2 + 0.5)) + 1]
        check(f'{name}: dot count of each edge follows GR-10 with width 1', not bad, str(bad[:2]))
        under = [d for d in whites if d['bbox'][1] >= ys[0] - 1.2 and d['bbox'][3] <= ys[-1] + 1.2]
        check(f'{name}: a white line under every dotted edge', len(under) == total, f'{len(under)}')
        digits = sorted({round(s['base'] - ys[0], 2) for s in page.spans
                         if ys[0] < s['base'] < ys[1] and s['x'] >= xs[0] - 1})
        if name != 'xy':
            check(f'{name}: first baseline 10.43 below the top edge', digits and near(digits[0], 10.43), str(digits))
        if name == 'ladder':
            check('ladder: top edge 10 below the baseline above', near(ys[0] - page.y(spec['above']), 10, 0.2),
                  f"{ys[0] - page.y(spec['above']):.2f}")
            check('ladder: next baseline 16 below the bottom edge', near(page.y(spec['below']) - ys[-1], 16, 0.2),
                  f"{page.y(spec['below']) - ys[-1]:.2f}")
        if name == 'bank':
            texts = [s for s in page.spans if ys[0] < s['base'] < ys[-1] and xs[0] <= s['x'] < xs[1]]
            check('bank: the first column is set 4 from its left edge',
                  texts and all(near(s['x'], xs[0] + 4) for s in texts), str([round(s['x'] - xs[0], 2) for s in texts]))


def rule_checks(pages):
    page = pages[2]
    got = run_m2b.rules(page.data)
    colours = [s['cov'] for s in got]
    check('an Extended exercise keeps its coverage: core, extended, core', colours == ['core', 'ext', 'core'],
          str([(s['cov'], s['ys'][0], s['ys'][-1]) for s in got]))
    if colours == ['core', 'ext', 'core']:
        check('the Extended stretch ends 2 above the last baseline of the exercise',
              near(got[1]['ys'][-1], page.y('wr-3') + 11 - 2, 0.1), f"{got[1]['ys'][-1]}")


def main():
    BUILD.mkdir(exist_ok=True)
    lint = subprocess.run([sys.executable, str(LATEX / 'tools' / 'lint_ssot.py'), str(LATEX)],
                          capture_output=True, text=True)
    check('SSOT lint', lint.returncode == 0, lint.stdout.strip().splitlines()[-1])
    # one single pass from a clean state: "(cont)" must not depend on .aux data
    single = BUILD / 'single-m4a'
    shutil.rmtree(single, ignore_errors=True)
    single.mkdir(parents=True)
    env = dict(os.environ, TEXINPUTS=f'.;{LATEX.as_posix()}//;')
    first = subprocess.run(['lualatex', '-interaction=nonstopmode', '-halt-on-error',
                            f'-output-directory={single.as_posix()}', f'{JOB}.tex'],
                           cwd=TESTS, env=env, capture_output=True, text=True, errors='ignore', timeout=900)
    check('one clean lualatex pass', first.returncode == 0, f'exit {first.returncode}')
    code, log = latexmk(JOB)
    check('build through latexmk', code == 0, f'exit {code}')
    if code:
        print('\n'.join(l for l in log.splitlines() if re.match(r'^!|^.*\.(tex|sty|cls|lua):\d+:', l))[:3000])
    else:
        report = check_log.analyse(log, EXP['log_allow'])
        bad = {k: v[:3] for k, v in report.items() if v and k != 'allowed'}
        check('log thresholds', not bad, str(bad) if bad else '')
        pdf = BUILD / f'{JOB}.pdf'
        geo = extract_geometry.extract(str(pdf))
        doc = pymupdf.open(str(pdf))
        check('page count', len(geo['pages']) == EXP['pages'], f"{len(geo['pages'])}")
        if len(geo['pages']) == EXP['pages']:
            pages = [Page(g, doc[i], i + 1) for i, g in enumerate(geo['pages'])]
            if first.returncode == 0:
                alone = pymupdf.open(str(single / f'{JOB}.pdf'))
                same = [a.get_text('words') == b.get_text('words') for a, b in zip(alone, doc)]
                check('a single pass already sets every word where the settled build does', all(same)
                      and len(alone) == len(doc), f'pages that differ: {[i + 1 for i, v in enumerate(same) if not v]}')
            for name, number, a, b, want in EXP['deltas']:
                ya, yb = pages[number - 1].y(a), pages[number - 1].y(b)
                got = None if ya is None or yb is None else yb - ya
                check(f'{name}: {a} -> {b} = {want}', near(got, want), f'{None if got is None else round(got, 3)}')
            for key, number, want in EXP['left_from_L']:
                got = pages[number - 1].x(key)
                check(f'{key} starts at L+{want}', near(got, side(number) + want),
                      f'{None if got is None else round(got - side(number), 3)}')
            for name, number, key, want in EXP['baselines']:
                got = pages[number - 1].y(key)
                check(f'{name}: {key} at {want}', near(got, want), f'{got}')
            for number, key, want in EXP['question_numbers']:
                page, L = pages[number - 1], side(number)
                got = [s['text'] for s in page.spans if near(s['base'], page.y(key), 0.05) and near(s['x'], L + 108)]
                check(f'question {want} of {key} stands at L+108, without a full stop', got == [want], str(got))
            label_checks(pages)
            grid_checks(pages)
            overlap_checks(pages)
            table_checks(pages)
            rule_checks(pages)
    failures = [n for n, good in results if not good]
    print(f'\nM4-A: {len(results) - len(failures)}/{len(results)} checks passed')
    for name in failures:
        print('  failed:', name)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())

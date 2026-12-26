#!/usr/bin/env python3
"""Run the M4-A/B acceptance suite (expected/m4.json). Exit status 0 only if all pass.

Usage: python latex/tests/run_m4.py
"""
import json
import math
import pathlib
import re
import subprocess
import sys

import numpy as np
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
from run_m4a import Page  # noqa: E402

EXP = json.loads((TESTS / 'expected' / 'm4.json').read_text(encoding='utf-8'))
TOL, DTOL = EXP['tolerance_bp'], EXP['draw_tolerance_bp']
JOB = 'test-m4-components'
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  -- {detail}' if detail else ''))


def near(a, b, tol=TOL):
    return a is not None and abs(a - b) <= tol


def same(c, name):
    return c is not None and all(abs(a - b) <= EXP['colour_tolerance'] for a, b in zip(c, EXP['colours'][name]))


def side(n):
    return EXP['L']['recto' if n % 2 else 'verso']


def bars(page, height):
    return sorted((d['bbox'] for d in page.data['drawings']
                   if same(d['fill'], 'we') and near(d['bbox'][3] - d['bbox'][1], height, 0.05)), key=lambda b: b[1])


def discs(page, colour, diameter):
    return [d['bbox'] for d in page.data['drawings'] if same(d['fill'], colour)
            and near(d['bbox'][2] - d['bbox'][0], diameter, 0.15) and near(d['bbox'][3] - d['bbox'][1], diameter, 0.15)]


def white_ink(page, centre, radius):
    """Size of the white ink inside an icon disc, from a 960 dpi rendering."""
    cx, cy = centre[0] + page.ox, centre[1] + page.oy
    scale = 12
    pm = page.raw.get_pixmap(matrix=pymupdf.Matrix(scale, scale), alpha=False,
                             clip=pymupdf.Rect(cx - radius, cy - radius, cx + radius, cy + radius))
    img = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, pm.n)[:, :, :3]
    yy, xx = np.mgrid[0:pm.height, 0:pm.width]
    inside = np.hypot((xx + pm.x + 0.5) / scale - cx, (yy + pm.y + 0.5) / scale - cy) < radius - 0.15
    white = inside & (img.min(axis=2) > 225)
    if not white.any():
        return None
    ys, xs = np.nonzero(white)
    return ((xs.max() - xs.min() + 1) / scale, (ys.max() - ys.min() + 1) / scale)


def shadow_profile(page, centre, radius):
    """Mean darkness on white paper left of an icon, at 0.8, 2 and 4 bp beyond its rim."""
    cx, cy = centre[0] + page.ox, centre[1] + page.oy
    pm = page.raw.get_pixmap(matrix=pymupdf.Matrix(8, 8), clip=pymupdf.Rect(cx - 26, cy - 22, cx + 2, cy + 22),
                             alpha=False)
    img = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, pm.n)[:, :, :3].astype(float)
    yy, xx = np.mgrid[0:pm.height, 0:pm.width]
    px, py = (xx + pm.x + 0.5) / 8 - cx, (yy + pm.y + 0.5) / 8 - cy
    rad = np.hypot(px, py)
    use = ((img.max(axis=2) - img.min(axis=2)) < 14) & (px < -1.5)
    dark = (255 - img.mean(axis=2)) / 255
    return [float(dark[use & (np.abs(rad - radius - k) < 0.4)].mean()) for k in (0.8, 2, 4)]


def worked_checks(pages):
    for box in EXP['we_boxes']:
        page, L = pages[box['page'] - 1], side(box['page'])
        label = f"{box['title']} (page {box['page']})"
        titles = [s for s in page.spans if s['text'] == box['title'].replace(' ', ' ')
                  or s['text'].replace(' ', '') == box['title'].replace(' ', '')]
        top = [b for b in bars(page, 20) if near(b[1], page.y(box['above']) + 18)]
        check(f'{label}: top bar L+108..L+423, 20 high, 18 below the baseline above (STR-08)',
              len(top) == 1 and near(top[0][0], L + 108, DTOL) and near(top[0][2], L + 423, DTOL), str(top))
        if not top:
            continue
        centre = (top[0][1] + top[0][3]) / 2
        mine = [t for t in titles if near(t['base'], centre + 5)]
        check(f'{label}: title at L+122, baseline = bar centre + 5', len(mine) == 1 and near(mine[0]['x'], L + 122),
              str([(round(t['x'] - L, 2), round(t['base'] - centre, 2)) for t in titles]))
        icon = [d for d in discs(page, 'weicon', 18.6) if near((d[1] + d[3]) / 2, centre + 0.32, DTOL)]
        ok = len(icon) == 1 and near((icon[0][0] + icon[0][2]) / 2, L + 108.55, DTOL)
        ink = white_ink(page, (L + 108.55, centre + 0.32), 9.3)
        check(f'{label}: icon 18.6 at L+108.55, 0.32 below the bar centre, arrow 15.16 x 11.18',
              ok and ink is not None and near(ink[0], 15.16, 0.3) and near(ink[1], 11.18, 0.3),
              f'{icon} ink {None if ink is None else (round(float(ink[0]), 2), round(float(ink[1]), 2))}')
        end = [b for b in bars(page, 4) if near((b[1] + b[3]) / 2, page.y(box['last']) + 8.3)]
        check(f'{label}: end bar L+108..L+420, 4 high, centre 8.3 below the last line (STR-09, CF-23)',
              len(end) == 1 and near(end[0][0], L + 108, DTOL) and near(end[0][2], L + 420, DTOL), str(end))
        if icon:
            got = shadow_profile(page, (L + 108.55, centre + 0.32), 9.3)
            want = EXP['shadow_sample']['arrow']
            check(f'{label}: icon shadow falls off like the sample (SHD-04)',
                  all(abs(a - b) <= EXP['shadow_tolerance'] for a, b in zip(got, want)),
                  f'{[round(v, 3) for v in got]} sample {want}')
    page, L = pages[0], side(1)
    letters = [s for s in page.spans if s['text'] in ('a', 'b') and 'Bold' in s['font']]
    check('sub-example letters at L+108', len(letters) == 2 and all(near(s['x'], L + 108) for s in letters),
          str([round(s['x'] - L, 2) for s in letters]))
    table_top = min(d['bbox'][1] for d in page.data['drawings'] if d['fill'] and near(d['bbox'][2] - d['bbox'][0], 27, 0.1))
    check('table in a worked example: 10 below the baseline above', near(table_top, page.y('wa-2') + 10, DTOL),
          f"{table_top - page.y('wa-2'):.2f}")


def long_box_checks(pages):
    spec = EXP['long_box']
    first, last = pages[spec['first_page'] - 1], pages[spec['last_page'] - 1]
    check('two-page box: one top bar, on the first page only',
          len(bars(first, 20)) == 1 and not bars(last, 20), f'{len(bars(first, 20))}, {len(bars(last, 20))}')
    check('two-page box: one end bar, on the last page only',
          not bars(first, 4) and len(bars(last, 4)) == 1, f'{len(bars(first, 4))}, {len(bars(last, 4))}')
    titles = [(n, s['text']) for n in (spec['first_page'], spec['last_page']) for s in pages[n - 1].spans
              if s['text'].replace(' ', '') == 'Workedexamples']
    check('two-page box: the title is not repeated (ADR-16)', [n for n, _ in titles] == [spec['first_page']], str(titles))
    ok = all(k in first.keys for k in spec['together_first']) and all(k in last.keys for k in spec['together_last'])
    check('two-page box: no sub-example is cut', ok,
          f"first page has {[k for k in spec['together_first'] if k in first.keys]}, "
          f"last page has {[k for k in spec['together_last'] if k in last.keys]}")


def frame_pieces(page):
    """Boxes of assessment pieces: the clip outlines of the gradient frame, about 312 wide."""
    found = []
    for d in page.raw.get_drawings(extended=True):
        if d['type'] == 'clip':
            r = d['scissor']
            if near(r.width, 312, 0.6) and r.height > 20:
                b = (r.x0 - page.ox, r.y0 - page.oy, r.x1 - page.ox, r.y1 - page.oy)
                if not any(all(abs(a - c) < 0.1 for a, c in zip(b, o)) for o in found):
                    found.append(b)
    return sorted(found, key=lambda b: b[1])


def pixel(page, x, y):
    pm = page.raw.get_pixmap(matrix=pymupdf.Matrix(8, 8), alpha=False,
                             clip=pymupdf.Rect(page.ox + x - 0.2, page.oy + y - 0.2, page.ox + x + 0.2, page.oy + y + 0.2))
    return pm.pixel(pm.width // 2, pm.height // 2)


def coloured(p):
    return p[0] > 190 and p[2] < 150


def assessment_checks(pages):
    seen = []
    for n in sorted({a[0] for a in EXP['assessments']}):
        for s in sorted(pages[n - 1].spans, key=lambda s: s['base']):
            m = re.match(r'Student\s*assessment\s*(\d+)$', s['text'])
            if m:
                seen.append([n, m.group(1)])
    check('assessment numbers 1-4 in a chapter, then 1 again; number= by hand (ADR-20)',
          seen == EXP['assessments'], str(seen))

    w = EXP['whole_box']
    page, L = pages[w['page'] - 1], side(w['page'])
    pieces = frame_pieces(page)
    check('whole box: outer edges L+108..L+420, top at 74', len(pieces) == 2 and near(pieces[0][0], L + 108, DTOL)
          and near(pieces[0][2], L + 420, DTOL) and near(pieces[0][1], w['top'], DTOL), str(pieces))
    if len(pieces) == 2:
        x0, y0, x1, y1 = pieces[0]
        check('whole box: bottom 8.74 below the last baseline', near(y1, page.y(w['last']) + 8.74, DTOL),
              f"{y1 - page.y(w['last']):.2f}")
        title = [s for s in page.spans if s['text'].replace(' ', '') == 'Studentassessment1']
        check('title at L+125, baseline 92.64; first question 22 below it',
              len(title) == 1 and near(title[0]['x'], L + 125) and near(title[0]['base'], w['title_base'])
              and near(page.y(w['first']), w['first_base']), str([(round(t['x'] - L, 2), t['base']) for t in title]))
        number = [s for s in page.spans if s['text'] == '1' and near(s['base'], w['first_base'], 0.05)]
        check('question number at L+115 in red, text at L+127', len(number) == 1 and near(number[0]['x'], L + 115),
              str([round(s['x'] - L, 2) for s in number]))
        bar = [d['scissor'] for d in page.raw.get_drawings(extended=True) if d['type'] == 'clip'
               and near(d['scissor'].height, 21, 0.1)]
        check('title bar L+111..L+418, y 76.64..97.64 (STR-11)', bool(bar)
              and near(bar[0].x0 - page.ox, L + 111, DTOL) and near(bar[0].x1 - page.ox, L + 418, DTOL)
              and near(bar[0].y0 - page.oy, 76.64, DTOL),
              str([(round(r.x0 - page.ox - L, 2), round(r.x1 - page.ox - L, 2), round(r.y0 - page.oy, 2)) for r in bar[:1]]))
        icon = [d for d in discs(page, 'purple', 18.84) if near((d[1] + d[3]) / 2, 85.72, DTOL)]
        ink = white_ink(page, (L + 113.73, 85.72), 9.42)
        check('icon 18.84 at (L+113.73, 85.72), question mark about 9.62 x 16.96',
              len(icon) == 1 and near((icon[0][0] + icon[0][2]) / 2, L + 113.73, DTOL) and ink is not None
              and near(ink[0], 9.62, 0.9) and near(ink[1], 16.96, 0.9),
              f'ink {None if ink is None else (round(ink[0], 2), round(ink[1], 2))}')
        got = shadow_profile(page, (L + 113.73, 85.72), 9.42)
        # the frame's own red left edge starts at L+108: only paper left of it is measured
        want = EXP['shadow_sample']['quest']
        check('question icon shadow falls off like the sample (SHD-04)',
              all(abs(a - b) <= EXP['shadow_tolerance'] for a, b in zip(got, want)),
              f'{[round(v, 3) for v in got]} sample {want}')
        edges = {'left': pixel(page, x0 + 1.5, y1 - 30), 'right': pixel(page, x1 - 1.5, y1 - 30),
                 'bottom': pixel(page, (x0 + x1) / 2, y1 - 1.5)}
        check('frame is closed: left, right and bottom edges painted', all(coloured(p) for p in edges.values()), str(edges))
        left, right = pixel(page, x0 + 1.5, y1 - 30), pixel(page, x1 - 1.5, y1 - 30)
        check('gradient runs from red (left) to gold (right) (GRD-01)', left[1] < 70 and right[1] > 160,
              f'left {left} right {right}')
        corner, along = pixel(page, x1 - 2.5, y1 - 2.5), pixel(page, x1 - 18, y1 - 1.5)
        slope = pixel(page, x1 - 1.5 - 5.6, y1 - 1.5 - 5.6)
        check('bottom right corner is cut at 12 x 12 (SHP-03)', min(corner) > 240 and coloured(along)
              and coloured(slope), f'corner {corner}, slope {slope}')
        check('second box in mid page starts 18 below the first', near(pieces[1][1], y1 + 18, DTOL),
              f'{pieces[1][1] - y1:.2f}')

    m = EXP['mid_page']
    page = pages[m['page'] - 1]
    pieces = frame_pieces(page)
    check('a box starting in mid page: top 18 below the baseline above',
          len(pieces) == 1 and near(pieces[0][1], page.y(m['above']) + 18, DTOL), str(pieces))

    b = EXP['broken_box']
    first, last = pages[b['first_page'] - 1], pages[b['last_page'] - 1]
    a, z = frame_pieces(first), frame_pieces(last)
    check('broken box: one piece on each page, the second at the top of the text area',
          len(a) == 1 and len(z) == 1 and near(z[0][1], 74.0, DTOL), f'{a} {z}')
    if len(a) == 1 and len(z) == 1:
        mid = (a[0][0] + a[0][2]) / 2
        open_end = pixel(first, mid, a[0][3] - 1.5)
        sides = [pixel(first, a[0][0] + 1.5, a[0][3] - 4), pixel(first, a[0][2] - 1.5, a[0][3] - 4)]
        check('first piece: open at the foot, both sides run on', min(open_end) > 240 and all(map(coloured, sides)),
              f'foot {open_end} sides {sides}')
        mid = (z[0][0] + z[0][2]) / 2
        open_top = pixel(last, mid, z[0][1] + 1.5)
        foot = pixel(last, mid, z[0][3] - 1.5)
        check('last piece: open at the top, closed at the foot', min(open_top) > 240 and coloured(foot),
              f'top {open_top} foot {foot}')
        lefts = [pixel(first, a[0][0] + 1.5, a[0][3] - 10), pixel(last, z[0][0] + 1.5, z[0][1] + 10)]
        check('gradient is the same on both pieces', all(abs(p - q) < 6 for p, q in zip(*lefts)), str(lefts))
        titles = [s for s in last.spans if 'assessment' in s['text']]
        numbers = [k for k in last.keys if k.startswith('qc-')]
        check('the title is not repeated and the questions continue', not titles and 'qc-26' in numbers,
              f'{len(titles)} titles, {len(numbers)} questions')

    o = EXP['below_opener']
    pieces = frame_pieces(pages[o['page'] - 1])
    check('a box straight below a chapter opener starts at 127.91 (the rule at 129.91)',
          bool(pieces) and near(pieces[0][1], o['top'], DTOL), str(pieces[:1]))


def coverage_checks(pages):
    page = pages[4]
    got = run_m2b.rules(page.data)
    check('coverage changes between two questions inside a box',
          [s['cov'] for s in got] == ['core', 'ext', 'core'], str([(s['cov'], s['ys'][0], s['ys'][-1]) for s in got]))
    page = pages[EXP['broken_box']['last_page'] - 1]
    check('a broken box keeps the margin rule', [s['cov'] for s in run_m2b.rules(page.data)] == ['core'])


def grid_checks(pages):
    g = EXP['grids']
    page, L = pages[g['page'] - 1], side(g['page'])
    for prefix, n, letters in g['sets']:
        pitch = (g['width'] + g['gutter']) / n
        bad, rows = [], {}
        for i, c in enumerate(letters):
            key = f'{prefix}-{c}'
            x, y = page.x(key), page.y(key)
            want = L + g['origin_from_L'] + (i % n) * pitch + 12
            if not near(x, want) or y is None:
                bad.append((key, x, round(want, 2)))
            else:
                rows.setdefault(i // n, set()).add(round(y, 2))
        bases = [min(v) for _, v in sorted(rows.items())]
        check(f'grid of {n} column(s): pitch (300+18)/{n}, row by row, 11 apart',
              not bad and all(len(v) == 1 for v in rows.values())
              and all(near(q - p, 11) for p, q in zip(bases, bases[1:])), str(bad[:3]) + str(bases))


def table_checks(pages):
    t = EXP['wide_table']
    page, L = pages[t['page'] - 1], side(t['page'])
    edges = [d for d in page.data['drawings'] if d['dots'] and same(d['stroke'], 'tbldot')]
    total = t['rows'] * (t['columns'] + 1) + t['columns'] * (t['rows'] + 1)
    runs = {(tuple(round(v, 1) for v in d['dots'][0]), tuple(round(v, 1) for v in d['dots'][-1])) for d in edges}
    check('table of 11 columns with fractions: every edge once', len(edges) == total and len(runs) == total,
          f'{len(edges)} of {total}')
    bad = [d for d in edges if len(d['dots']) != max(1, math.floor(math.dist(d['dots'][0], d['dots'][-1]) / 2 + 0.501)) + 1]
    check('each edge has its own GR-10 count', not bad, str(len(bad)))
    xs = [d['dots'][0][0] for d in edges] + [d['dots'][-1][0] for d in edges]
    check('the table spans L+120.5..L+359.75', near(min(xs), L + t['x']) and near(max(xs), L + t['right']),
          f'{min(xs) - L:.2f}..{max(xs) - L:.2f}')


def continuation_checks(pages):
    c = EXP['continuation']
    page, L = pages[c['label_page'] - 1], side(c['label_page'])
    got = page.labels()
    check('exercise from a right-hand to a left-hand page carries "(cont)" at L+96',
          len(got) == 1 and '(cont)' in got[0]['text'] and near(got[0]['x1'], L + 96, 0.1)
          and near(got[0]['base'], page.y(c['label_key']), 0.05), str([s['text'] for s in got]))
    check('from a left-hand to a right-hand page: no label', not pages[c['silent_page'] - 1].labels())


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
        check('log thresholds (no overfull box, no missing character)', not bad, str(bad) if bad else '')
        pdf = BUILD / f'{JOB}.pdf'
        geo = extract_geometry.extract(str(pdf))
        doc = pymupdf.open(str(pdf))
        check('page count', len(geo['pages']) == EXP['pages'], f"{len(geo['pages'])}")
        if len(geo['pages']) == EXP['pages']:
            pages = [Page(g, doc[i], i + 1) for i, g in enumerate(geo['pages'])]
            for name, n, a, b, want in EXP['deltas']:
                ya, yb = pages[n - 1].y(a), pages[n - 1].y(b)
                got = None if ya is None or yb is None else yb - ya
                check(f'{name}: {a} -> {b} = {want}', near(got, want), f'{None if got is None else round(got, 3)}')
            for key, n, want in EXP['left_from_L']:
                got = pages[n - 1].x(key)
                check(f'{key} starts at L+{want}', near(got, side(n) + want),
                      f'{None if got is None else round(got - side(n), 3)}')
            worked_checks(pages)
            long_box_checks(pages)
            assessment_checks(pages)
            coverage_checks(pages)
            grid_checks(pages)
            table_checks(pages)
            continuation_checks(pages)
    code, log = latexmk('smoke-m4-nested', '\\documentclass{igcsebook}\n\\begin{document}\\mainmatter\n'
                        '\\begin{assessment}\\question a\\begin{assessment}\\question b\\end{assessment}\\end{assessment}\n'
                        '\\end{document}\n')
    check('a box inside a box is refused with a clear message',
          code != 0 and 'cannot be put inside' in ' '.join(log.split()).replace('(igm-boxes) ', ''), f'exit {code}')
    code, log = latexmk('smoke-m4-draft', '\\documentclass[draft]{igcsebook}\n\\begin{document}\\mainmatter\n'
                        '\\begin{workedexample}a\\end{workedexample}\\begin{assessment}\\question b\\end{assessment}\n'
                        '\\end{document}\n')
    ok = code == 0
    if ok:
        page = extract_geometry.extract_page(pymupdf.open(str(BUILD / 'smoke-m4-draft.pdf'))[0], 1)
        ok = not [d for d in page['drawings'] if (d['fill_opacity'] or 1) < 1]
    check('draft mode drops the icon shadows', ok, f'exit {code}')
    failures = [n for n, good in results if not good]
    print(f'\nM4: {len(results) - len(failures)}/{len(results)} checks passed')
    for name in failures:
        print('  failed:', name)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())

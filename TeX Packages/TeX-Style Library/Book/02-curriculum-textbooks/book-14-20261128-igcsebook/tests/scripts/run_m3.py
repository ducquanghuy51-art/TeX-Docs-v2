#!/usr/bin/env python3
"""Run the M3-B acceptance suite (expected/m3.json). Exit status 0 only if all pass.

Usage: python latex/tests/run_m3.py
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
import run_m2b  # noqa: E402

EXP = json.loads((TESTS / 'expected' / 'm3.json').read_text(encoding='utf-8'))
TOL, DTOL = EXP['tolerance_bp'], EXP['draw_tolerance_bp']
JOB = 'test-m3-hierarchy'
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  -- {detail}' if detail else ''))


def near(a, b, tol=TOL):
    return a is not None and abs(a - b) <= tol


def same_colour(c, name):
    return c is not None and all(abs(a - b) <= EXP['colour_tolerance'] for a, b in zip(c, EXP['colours'][name]))


def keys_of(page):
    found = {}
    for t in page['texts']:
        m = re.match(r'([a-zM][a-z]-\d+)', t['text'].lstrip())
        if m and t['baseline'] > 50:
            found.setdefault(m.group(1), (t['x0'], t['baseline']))
    return found


def spans_of(doc, geo, index):
    ox, oy = geo['pages'][index]['trim_origin']['x'], geo['pages'][index]['trim_origin']['y']
    return [{'text': ''.join(chr(c[0]) for c in s['chars']), 'size': s['size'], 'x': s['chars'][0][2][0] - ox,
             'x1': s['chars'][-1][3][2] - ox, 'base': s['chars'][0][2][1] - oy} for s in doc[index].get_texttrace()]


def opener_checks(doc, geo, spec):
    index = spec['page'] - 1
    page = geo['pages'][index]
    parity = 'recto' if spec['page'] % 2 else 'verso'
    L, label = EXP['L'][parity], f"opener of chapter {spec['number']} (page {spec['page']}, {parity})"
    blocks = [d for d in page['drawings'] if same_colour(d['fill'], spec['colour']) and d['bbox'][1] < 0]
    got = []
    for d in blocks[:1]:
        for item in d['points']:
            for x, y in item[1:]:
                if not any(near(x, a, 0.01) and near(y, b, 0.01) for a, b in got):
                    got.append((x, y))
    want = EXP['block'][parity]
    check(f'{label}: block outline, topic colour {spec["colour"]}', len(blocks) == 1 and len(got) == len(want)
          and all(any(near(a, x, DTOL) and near(b, y, DTOL) for a, b in got) for x, y in want),
          str([(round(a, 2), round(b, 2)) for a, b in got]))
    shadows = [d for d in page['drawings'] if d['fill'] == [0.0, 0.0, 0.0] and (d['fill_opacity'] or 1) < 1]
    check(f'{label}: block shadow', len(shadows) >= 20, f'{len(shadows)} layers')
    spans = spans_of(doc, geo, index)
    spec_n, spec_t = EXP['number'], EXP['title']
    number = [s for s in spans if abs(s['size'] - spec_n['size']) < 2]
    centre = (min(s['x'] for s in number) + max(s['x1'] for s in number)) / 2 - L if number else None
    check(f'{label}: number {spec["number"]} centred at L+34, baseline 85.88',
          ''.join(s['text'] for s in number) == spec['number'] and near(centre, spec_n['centre_from_L'])
          and near(number[0]['base'], spec_n['base']),
          f"'{''.join(s['text'] for s in number)}' centre {None if centre is None else round(centre, 2)}")
    # the trace puts several lines into one span: read every glyph's own origin
    ox, oy = page['trim_origin']['x'], page['trim_origin']['y']
    title = [(c[2][1] - oy, c[2][0] - ox) for s in doc[index].get_texttrace() if abs(s['size'] - spec_t['size']) < 2
             for c in s['chars']]
    bases = sorted({round(y, 2) for y, _ in title})
    wanted = [spec_t['base'] - spec_t['lead'] * i for i in range(spec['title_lines'])][::-1]
    lefts = [min(x for y, x in title if abs(y - b) < 0.1) for b in bases]
    check(f'{label}: {spec["title_lines"]} title line(s) growing up from 85.88, at L+102',
          len(bases) == len(wanted) and all(near(a, b) for a, b in zip(bases, wanted))
          and all(near(x, L + spec_t['x_from_L']) for x in lefts), f'baselines {bases}, left {[round(x, 2) for x in lefts]}')
    furniture = [t for t in page['texts'] if abs(t['baseline'] - 44.3) < 1]
    check(f'{label}: no running head, folio tab present', not furniture
          and any(abs(d['bbox'][1] - 657.62) < 0.5 for d in page['drawings']), str([t['text'] for t in furniture]))


def toc_checks(toc):
    rows = re.findall(r'\\contentsline \{(\w+)\}\{\\IgmTocText \{([^}]*)\}\{(.*?)\}\{(\w+)\}\}\{(\w+)\}', toc)
    wanted = [tuple(map(str, row)) for row in EXP['toc']]
    got = [r for r in rows if r[0] != 'section']
    check('.toc: topic and chapter records with label, title, colour and page', got == wanted,
          str(next(((a, b) for a, b in zip(got, wanted) if a != b), f'{len(got)} of {len(wanted)}')))
    sections = [r for r in rows if r[0] == 'section']
    check('.toc: sections are recorded without a number', len(sections) >= 10 and all(r[1] == '' for r in sections),
          f'{len(sections)} section lines')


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
        warned = re.findall(r'igm-chapter Warning: The title of chapter (\d+) takes', log)
        check('the three-line chapter title, and only it, warns (ADR-24)',
              set(warned) == {EXP['long_title_warning_chapter']}, str(warned))
        pdf = BUILD / f'{JOB}.pdf'
        geo = extract_geometry.extract(str(pdf))
        doc = pymupdf.open(str(pdf))
        count = len(geo['pages'])
        check('page count: openers on either parity, no blank or extra page (HR-03)', count == EXP['pages'], f'{count}')
        if count == EXP['pages']:
            for spec in EXP['openers']:
                opener_checks(doc, geo, spec)
            keys = [keys_of(p) for p in geo['pages']]
            for name, page, key, want in EXP['baselines']:
                got = keys[page - 1].get(key, (None, None))[1]
                check(f'{name}: {key} at {want}', near(got, want), f'page {page}: {got}')
            for name, page, a, b, want in EXP['deltas']:
                ya, yb = keys[page - 1].get(a, (None, None))[1], keys[page - 1].get(b, (None, None))[1]
                got = None if ya is None or yb is None else yb - ya
                check(f'{name}: {a} -> {b} = {want}', near(got, want), f'{None if got is None else round(got, 3)}')
            for key, page in EXP['same_page']:
                where = [i + 1 for i, k in enumerate(keys) if key in k]
                check(f'{key} is on page {page}', where == [page], str(where))
            for key, page in EXP['section_left']:
                want = EXP['L']['recto' if page % 2 else 'verso'] + 108
                got = keys[page - 1].get(key, (None, None))[0]
                check(f'heading {key} at L+108', near(got, want), f'{got}')
            cap = float(re.search(r'^REPORT\|cap\|([\d.]+)pt', log, re.M).group(1)) * 72 / 72.27
            for name, page, top, last in EXP['rule_ends']:
                got = run_m2b.rules(geo['pages'][page - 1])
                end = keys[page - 1][last][1] - 2
                check(f'margin rule, {name}: from {top} to the last baseline - 2',
                      len(got) == 1 and abs(got[0]['ys'][0] - top) < 0.05 and abs(got[0]['ys'][-1] - end) < 0.1,
                      f"{[(s['ys'][0], s['ys'][-1]) for s in got]}, expected end {end:.2f}")
            for page, colour in EXP['rule_colours']:
                got = [s['cov'] for s in run_m2b.rules(geo['pages'][page - 1])]
                check(f'chapter coverage on page {page}: {colour}', got == [colour], str(got))
            head = [t['text'] for t in geo['pages'][12]['texts'] if abs(t['baseline'] - 44.3) < 1]
            check('recto page without a section of its own carries the last one (ADR-18)',
                  'Reflection' in ' '.join(head), str(head))
            head = ' '.join(t['text'] for t in geo['pages'][2]['texts'] if abs(t['baseline'] - 44.3) < 1)
            check('recto head shows the section that starts on the page', 'hb-1' in head, repr(head))
            data = geo['pages'][7]
            heading = [c[2][1] - data['trim_origin']['y'] for s in doc[7].get_texttrace()
                       if abs(s['size'] - 16 * 0.977) < 0.8 for c in s['chars']]
            below = keys[7]['re-1'][1]
            last = max(y for y in heading if y < below - 1)
            check('16 below the last line of a heading of several lines', near(below - last, 16),
                  f'{below - last:.2f}')
            rights = [s['x1'] for s in spans_of(doc, geo, 7) if 60 < s['base'] < 645]
            check('long and fraction headings stay inside the body column',
                  max(rights) <= EXP['L']['verso'] + 420 + 0.5, f'rightmost {max(rights):.2f}')
        toc = (BUILD / f'{JOB}.toc').read_text(encoding='utf-8')
        toc_checks(toc)
    failures = [n for n, good in results if not good]
    print(f'\nM3-B: {len(results) - len(failures)}/{len(results)} checks passed')
    for name in failures:
        print('  failed:', name)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())

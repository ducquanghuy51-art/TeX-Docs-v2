#!/usr/bin/env python3
"""Run the M3-C acceptance suite (expected/m3c.json). Exit status 0 only if all pass.

Usage: python latex/tests/run_m3c.py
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

EXP = json.loads((TESTS / 'expected' / 'm3c.json').read_text(encoding='utf-8'))
M3 = json.loads((TESTS / 'expected' / 'm3.json').read_text(encoding='utf-8'))
TOL = EXP['tolerance_bp']
JOB = 'test-m3-investigation'
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  -- {detail}' if detail else ''))


def near(a, b, tol=TOL):
    return a is not None and abs(a - b) <= tol


def colour_is(hexcode, name):
    got = [int(hexcode[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return all(abs(a - b) <= 0.006 for a, b in zip(got, EXP['topic_colours'][name]))


def keys_of(page):
    """key -> (left edge of the text span that starts with the key, baseline)."""
    found = {}
    for t in page['texts']:
        m = re.match(r'\s*([a-z][a-z]-\d+)', t['text'])
        if m and t['baseline'] > 50:
            found.setdefault(m.group(1), (t['x0'], t['baseline']))
    return found


def glyphs(doc, page, index):
    ox, oy = page['trim_origin']['x'], page['trim_origin']['y']
    return [(chr(c[0]), c[2][0] - ox, c[2][1] - oy, c[3][2] - ox, s['size'])
            for s in doc[index].get_texttrace() for c in s['chars']]


def label_ink(doc, page, index, left):
    """Bounding box of the white ink beside the number, from a 576 dpi rendering (trim, bp)."""
    ox, oy = page['trim_origin']['x'], page['trim_origin']['y']
    scale = 8
    clip = pymupdf.Rect(ox + left - 12, oy + 35, ox + left + 12, oy + 95)
    pm = doc[index].get_pixmap(matrix=pymupdf.Matrix(scale, scale), clip=clip, alpha=False)
    white = [(x, y) for y in range(pm.height) for x in range(pm.width) if min(pm.pixel(x, y)) > 235]
    if not white:
        return None
    xs, ys = [p[0] for p in white], [p[1] for p in white]
    x0, y0 = pm.x / scale - ox, pm.y / scale - oy
    return (x0 + min(xs) / scale, x0 + (max(xs) + 1) / scale, y0 + min(ys) / scale, y0 + (max(ys) + 1) / scale)


def opener_checks(doc, geo, spec):
    index = spec['page'] - 1
    page = geo['pages'][index]
    parity = 'recto' if spec['page'] % 2 else 'verso'
    L, label = EXP['L'][parity], f"opener of topic {spec['number']} (page {spec['page']}, {parity})"
    colour = EXP['topic_colours'][spec['colour']]
    blocks = [d for d in page['drawings'] if d['fill'] and all(abs(a - b) <= 0.002 for a, b in zip(d['fill'], colour))
              and d['bbox'][1] < 0]
    got = []
    for d in blocks[:1]:
        for item in d['points']:
            for x, y in item[1:]:
                if not any(near(x, a, 0.01) and near(y, b, 0.01) for a, b in got):
                    got.append((x, y))
    want = M3['block'][parity]
    check(f'{label}: chapter block in the topic colour', len(blocks) == 1 and len(got) == len(want)
          and all(any(near(a, x, 0.3) and near(b, y, 0.3) for a, b in got) for x, y in want),
          str([(round(a, 2), round(b, 2)) for a, b in got]))
    g = glyphs(doc, page, index)
    number = [c for c in g if c[4] > 50]
    centre = (min(c[1] for c in number) + max(c[3] for c in number)) / 2 - L if number else None
    check(f'{label}: topic number centred at L+34, baseline 85.88',
          ''.join(c[0] for c in number) == spec['number'] and near(centre, 34.0) and near(number[0][2], 85.88),
          f"'{''.join(c[0] for c in number)}' centre {None if centre is None else round(centre, 2)}")
    title = [c for c in g if 24 < c[4] < 30]
    lines = {}
    for ch, x, y, _, _ in title:
        lines.setdefault(round(y, 2), []).append((x, ch))
    got = [(y, ''.join(c for _, c in row).replace(' ', ''), min(x for x, _ in row)) for y, row in sorted(lines.items())]
    ok = len(got) == 2 and all(near(y, wy) and text == wt and near(x, L + 102)
                               for (y, text, x), (wy, wt) in zip(got, EXP['title_lines']))
    check(f'{label}: fixed title on two lines at L+102', ok, str([(y, t, round(x, 2)) for y, t, x in got]))
    ink, w = label_ink(doc, page, index, L), EXP['label_ink']
    ok = ink is not None and all(near(a, b, EXP['ink_tolerance_bp']) for a, b in zip(
        ink, (L + w['dx0'], L + w['dx1'], w['y0'], w['y1'])))
    check(f'{label}: ink of the vertical word fills the measured box (L{w["dx0"]}..L+{w["dx1"]})', ok,
          None if ink is None else f'x L{ink[0] - L:+.2f}..L{ink[1] - L:+.2f}, y {ink[2]:.2f}..{ink[3]:.2f}')
    letters = [c for c in g if c[0] in 'TOPIC' and 10 < c[4] < 30 and c[1] < L + 12 and 40 < c[2] < 95]
    ys = [c[2] for c in sorted(letters, key=lambda c: 'TOPIC'.index(c[0]))]
    check(f'{label}: the word reads from bottom to top', len(ys) == 5 and all(a > b for a, b in zip(ys, ys[1:])),
          str([round(v, 1) for v in ys]))
    check(f'{label}: no running head', not [t for t in page['texts'] if abs(t['baseline'] - 44.3) < 1])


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
        pdf = BUILD / f'{JOB}.pdf'
        geo = extract_geometry.extract(str(pdf))
        doc = pymupdf.open(str(pdf))
        count = len(geo['pages'])
        check('page count', count == EXP['pages'], f'{count}')
        if count == EXP['pages']:
            for spec in EXP['openers']:
                opener_checks(doc, geo, spec)
            keys = [keys_of(p) for p in geo['pages']]
            for name, page, key, want in EXP['baselines']:
                got = keys[page - 1].get(key, (None, None))[1]
                check(f'{name}: {key} at {want}', near(got, want), f'{got}')
            for name, page, a, b, want in EXP['deltas']:
                ya, yb = keys[page - 1].get(a, (None, None))[1], keys[page - 1].get(b, (None, None))[1]
                got = None if ya is None or yb is None else yb - ya
                check(f'{name}: {a} -> {b} = {want}', near(got, want), f'{None if got is None else round(got, 3)}')
            for key, page, want in EXP['text_left']:
                L = EXP['L']['recto' if page % 2 else 'verso']
                got = keys[page - 1].get(key, (None, None))[0]
                check(f'text of {key} starts at L+{want}', near(got, L + want), f'{None if got is None else got - L}')
            for key, page, mark, want in EXP['numbers']:
                L = EXP['L']['recto' if page % 2 else 'verso']
                base = keys[page - 1][key][1]
                spans = [t for t in geo['pages'][page - 1]['texts']
                         if t['text'].strip() == mark and near(t['baseline'], base)]
                colour = 'T1' if page < 8 else 'T9'
                ok = (len(spans) == 1 and near(spans[0]['x0'], L + want) and colour_is(spans[0]['colour'], colour)
                      and 'Bold' in spans[0]['font'] and near(spans[0]['size'], 11, 0.1))
                check(f'label "{mark}" of {key}: bold 11, topic colour, at L+{want}', ok,
                      str([(t['x0'] - L, t['colour'], t['font'], t['size']) for t in spans]))
            w = EXP['wide_number']
            data = geo['pages'][w['page'] - 1]
            base, textx = keys[w['page'] - 1]['qb-2'][1], keys[w['page'] - 1]['qb-2'][0]
            ten = [c for c in glyphs(doc, data, w['page'] - 1) if c[0] in w['text'] and near(c[2], base) and c[1] < textx]
            gap = textx - max(c[3] for c in ten) if ten else None
            check('a two-digit number ends just before its text (gap 1.5)', gap is not None and w['gap_min'] <= gap <= w['gap_max'],
                  f'gap {None if gap is None else round(gap, 2)}')
            for key, page, mark, colour in EXP['step_keys']:
                base = keys[page - 1][key][1]
                row = [t for t in geo['pages'][page - 1]['texts'] if near(t['baseline'], base)]
                labels = [t for t in row if t['text'].strip() == mark]
                title = [t for t in row if key in t['text']]
                L = EXP['L']['recto' if page % 2 else 'verso']
                ok = (len(labels) == 1 and near(labels[0]['x0'], L + 108) and colour_is(labels[0]['colour'], colour)
                      and len(title) == 1 and title[0]['colour'] == '#000000')
                check(f'step "{mark}": label at L+108 in the topic colour, title in ink', ok,
                      str([(t['text'][:12], t['colour']) for t in row]))
            for page, want, why in EXP['heads']:
                parts = sorted((t for t in geo['pages'][page - 1]['texts'] if abs(t['baseline'] - 44.3) < 1),
                               key=lambda t: t['x0'])
                got = ' '.join(t['text'].strip() for t in parts)
                check(f'head on page {page} ({why})', got.replace(' ', '') == want.replace(' ', ''), repr(got))
            for page in EXP['no_rule_pages']:
                check(f'page {page} (investigation): no margin rule', not run_m2b.rules(geo['pages'][page - 1]))
            for page in EXP['rule_pages']:
                check(f'page {page} (chapter): margin rule present', bool(run_m2b.rules(geo['pages'][page - 1])))
        toc = (BUILD / f'{JOB}.toc').read_text(encoding='utf-8')
        rows = re.findall(r'\\contentsline \{(\w+)\}\{\\IgmTocText \{([^}]*)\}\{(.*?)\}\{\w+\}\}\{(\w+)\}', toc)
        got = [r for r in rows if r[0] in ('igminvestigation',) or r[:2] == ('chapter', '2')]
        check('.toc: investigations as "Topic n", chapter numbering unaffected (CMP-05)',
              got == [tuple(map(str, r)) for r in EXP['toc']], str(got))
        check('.toc: step headings are not recorded', not re.search(r'(sa-1|sb-1|sc-1|si-1|sj-1)', toc))
    code, log = latexmk('smoke-m3c-notopic',
                        '\\documentclass{igcsebook}\n\\begin{document}\n\\mainmatter\\investigation\n\\end{document}\n')
    check('\\investigation without a \\topic is refused with a clear message',
          code != 0 and 'takes its number from the topic' in ' '.join(log.split()).replace('(igm-investigation) ', ''),
          f'exit {code}')
    failures = [n for n, good in results if not good]
    print(f'\nM3-C: {len(results) - len(failures)}/{len(results)} checks passed')
    for name in failures:
        print('  failed:', name)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())

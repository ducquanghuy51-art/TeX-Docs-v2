#!/usr/bin/env python3
"""Run the M2-A acceptance suite (expected/m2a.json). Exit status 0 only if all pass.

Usage: python latex/tests/run_m2.py
Builds test-m2-layout.tex twice: screen mode through latexmk, and print mode through a
two-line wrapper; also smoke-builds the showframe, pagegroup=cmyk and draft options.
"""
import json
import os
import pathlib
import re
import subprocess
import sys

import pymupdf

TESTS = pathlib.Path(__file__).resolve().parent
LATEX = TESTS.parent
BUILD = TESTS / 'build'
sys.path.insert(0, str(LATEX / 'tools'))
import check_log  # noqa: E402
import extract_geometry  # noqa: E402

EXP = json.loads((TESTS / 'expected' / 'm2a.json').read_text(encoding='utf-8'))
TOL, DTOL = EXP['tolerance_bp'], EXP['draw_tolerance_bp']
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  -- {detail}' if detail else ''))


def near(a, b, tol=TOL):
    return abs(a - b) <= tol


def same_colour(c, name):
    return c is not None and all(abs(a - b) <= EXP['colour_tolerance'] for a, b in zip(c, EXP['colours'][name]))


def latexmk(job, source=None):
    if source is not None:
        (TESTS / f'{job}.tex').write_text(source, encoding='utf-8')
    try:
        run = subprocess.run(['latexmk', '-r', str(LATEX / 'latexmkrc'), '-g', f'{job}.tex'], cwd=TESTS,
                             capture_output=True, text=True, errors='ignore', timeout=900)
    finally:
        if source is not None:
            (TESTS / f'{job}.tex').unlink()
    log_file = BUILD / f'{job}.log'
    log = log_file.read_text(encoding='utf-8', errors='ignore') if log_file.exists() else run.stdout
    return run.returncode, log


def wrapper(options):
    return f'\\PassOptionsToClass{{{options}}}{{igcsebook}}\n\\input{{test-m2-layout.tex}}\n'


def text(page, needle):
    return [t for t in page['texts'] if t['text'].strip() == needle]


def head_texts(page):
    return [t for t in page['texts'] if near(t['baseline'], EXP['head']['base'], 1.0)]


def right_edge(doc, number, baseline):
    """True right edge of the text on one baseline, in trim coordinates. The text trace is used
    because the 'dict' extraction counts FakeStretch twice in a glyph's advance."""
    ox = extract_geometry.extract_page(doc[number - 1], number)['trim_origin']
    edges = [span['chars'][-1][3][2] - ox['x'] for span in doc[number - 1].get_texttrace()
             if abs(span['chars'][0][2][1] - ox['y'] - baseline) < 1.0]
    return max(edges, default=-1)


def folio_text(page):
    return [t for t in page['texts'] if near(t['baseline'], EXP['folio']['base'], 1.0)]


def tabs(page):
    return [d for d in page['drawings'] if d['fill'] and near(d['bbox'][1], EXP['tab']['top'], 1.0)]


def head_rules(page):
    return [d for d in page['drawings'] if d['dots'] and near(d['dots'][0][1], EXP['head']['rule_y'], 1.0)]


def check_tab_and_folio(page, parity, colour, folio, label):
    t, f = tabs(page), folio_text(page)
    ok = len(t) == 1 and len(f) == 1
    detail = f'tabs {len(t)}, folios {len(f)}'
    if ok:
        box, want = t[0]['bbox'], EXP['tab']
        mid = (f[0]['x0'] + f[0]['x1']) / 2
        ok = (near(box[0], want[parity][0], DTOL) and near(box[2], want[parity][1], DTOL)
              and near(box[1], want['top'], DTOL) and near(box[3], want['bottom'], DTOL)
              and same_colour(t[0]['fill'], colour) and f[0]['text'] == folio
              and near(f[0]['baseline'], EXP['folio']['base']) and near(mid, EXP['folio']['centre'][parity])
              and near(f[0]['size'], EXP['folio']['size'], 0.05) and f[0]['colour'] == '#FFFFFF')
        detail = f"x {box[0]}..{box[2]}, folio '{f[0]['text']}' base {f[0]['baseline']} centre {mid:.2f}"
    check(f'{label}: folio tab and folio', ok, detail)


def check_head_rule(page, parity, colour, label):
    rules, h = head_rules(page), EXP['head']
    L = EXP['L'][parity]
    ok = len(rules) == 1 and len(rules[0]['dots']) == h['dots']
    detail = f'rules {len(rules)}'
    if ok:
        first, last = rules[0]['dots'][0], rules[0]['dots'][-1]
        ok = (near(first[0], L + h['rule_from_L']) and near(last[0], L + h['rule_to_L'])
              and near(first[1], h['rule_y']) and same_colour(rules[0]['stroke'], colour))
        detail = f"{len(rules[0]['dots'])} dots x {first[0]}..{last[0]} y {first[1]}"
    check(f'{label}: head rule', ok, detail)


def check_main_head(doc, page, parity, colour, label, chapter=None, section=None):
    check_head_rule(page, parity, colour, label)
    h, L = EXP['head'], EXP['L'][parity]
    got = head_texts(page)
    shown = [(g['text'], g['x0'], g['x1'], g['baseline']) for g in got]
    if parity == 'verso':
        number, title = chapter
        a, b = text(page, number), text(page, title.upper())
        a = [t for t in a if near(t['baseline'], h['base'])]
        ok = (len(a) == 1 and len(b) == 1 and near(a[0]['x0'], L + h['num_from_L'])
              and near(b[0]['x0'], L + h['title_from_L']) and near(b[0]['baseline'], h['base'])
              and near(b[0]['size'] / h['face_stretch'] ** 0.5, h['size'], 0.06))
        check(f'{label}: chapter number at L+1, capital title at L+21', ok, str(shown))
    else:
        joined = ' '.join(g['text'].strip() for g in got)
        right = right_edge(doc, page['page'], h['base'])
        ok = joined == section and near(right, L + h['recto_right_from_L']) \
            and all(near(g['baseline'], h['base']) for g in got)
        check(f'{label}: section head "{section}" ending at L+420', ok, str(shown))


def no_furniture(page, label):
    marks = tabs(page) + head_rules(page)
    extra = head_texts(page) + folio_text(page)
    check(f'{label}: no furniture at all', not marks and not extra and not page['drawings'],
          f"drawings {len(page['drawings'])}, head or folio texts {len(extra)}")


def check_side(page, parity, label):
    s = EXP['side']
    lab = [t for t in page['texts'] if t['text'].strip() == 'Index']
    want = s['label'][parity]
    ok = len(lab) == 1 and lab[0]['dir'] == [float(v) for v in want['dir']]
    detail = f'labels {len(lab)}'
    if lab:
        # rotated text: the PDF origin is not in the extract, so use the extent along the line
        ok = ok and near(lab[0]['size'], s['label']['size'], 0.06)
        detail = f"dir {lab[0]['dir']}, size {lab[0]['size']}"
    check(f'{label}: rotated side label', ok, detail)
    rules = [d for d in page['drawings'] if len(d['dots']) == s['rule']['dots']]
    ok = len(rules) == 1
    if ok:
        pts = rules[0]['dots']
        ok = (near(pts[0][0], s['rule'][parity]) and near(min(p[1] for p in pts), s['rule']['top'])
              and near(max(p[1] for p in pts), s['rule']['bottom']) and same_colour(rules[0]['stroke'], 'neutral'))
    check(f'{label}: side dotted rule at x={s["rule"][parity]}', ok, f'rules {len(rules)}')
    blocks = [d for d in page['drawings'] if same_colour(d['fill'], 'neutral') and d['bbox'][1] < 40 and d['bbox'][3] < 90]
    got = []
    if blocks:
        for item in blocks[-1]['points']:
            for x, y in item[1:]:
                if not any(near(x, a, 0.01) and near(y, b, 0.01) for a, b in got):
                    got.append((x, y))
    want = s['block_vertices'][parity]
    ok = len(got) == len(want) and all(any(near(a, x, DTOL) and near(b, y, DTOL) for a, b in got) for x, y in want)
    check(f'{label}: side block outline', ok, str([(round(a, 2), round(b, 2)) for a, b in got]))
    shadows = [d for d in page['drawings'] if d['fill'] == [0.0, 0.0, 0.0] and (d['fill_opacity'] or 1) < 1]
    check(f'{label}: side block shadow layers present', len(shadows) >= 20, f'layers {len(shadows)}')


def check_label_origin(doc, number, parity, label):
    """Read the baseline origin of the rotated label from the raw PDF text trace."""
    want, origin = EXP['side']['label'][parity], None
    for span in doc[number - 1].get_texttrace():
        if ''.join(chr(c[0]) for c in span['chars']) == 'Index':
            origin = span['chars'][0][2]
    geo = extract_geometry.extract_page(doc[number - 1], number)['trim_origin']
    got = None if origin is None else (origin[0] - geo['x'], origin[1] - geo['y'])
    check(f'{label}: side label baseline origin', got is not None and near(got[0], want['x']) and near(got[1], want['y']),
          f'got {None if got is None else (round(got[0], 3), round(got[1], 3))}, expected {(want["x"], want["y"])}')


def screen_checks(log, pdf):
    dims = {m.group(1): float(m.group(2)) for m in re.finditer(r'^REPORT\|(\w+)\|(-?[\d.]+)', log, re.M)}
    for key, want in EXP['dimensions'].items():
        check(f'dimension {key}', near(dims.get(key, -1), want, 0.01), f'{dims.get(key)} expected {want}')
    geo = extract_geometry.extract(str(pdf))
    pages = geo['pages']
    check('page count (blank pages exactly where expected)', len(pages) == EXP['pages'], f'{len(pages)}')
    if len(pages) != EXP['pages']:
        return geo
    page = lambda n: pages[n - 1]
    doc = pymupdf.open(str(pdf))
    check('trim size of the screen page', near(page(1)['size'][0], 535.748, 0.1) and near(page(1)['size'][1], 697.323, 0.1),
          str(page(1)['size']))
    # contents style, front matter, neutral grey, roman folios, both parities
    for n, parity, folio in ((1, 'recto', 'i'), (2, 'verso', 'ii')):
        label = f'p{n} igmtoc {parity}'
        check_head_rule(page(n), parity, 'neutral', label)
        got = text(page(n), 'CONTENTS')
        edge = (right_edge(doc, n, EXP['head']['base']) if parity == 'recto' else got[0]['x0']) if got else -1
        want = EXP['L'][parity] + (420 if parity == 'recto' else 1)
        check(f'{label}: CONTENTS head', len(got) == 1 and near(edge, want), f'edge {edge}, expected {want}')
        check_tab_and_folio(page(n), parity, 'neutral', folio, label)
    # eight consecutive main pages
    for n in range(3, 11):
        folio = str(n - 2)
        parity = 'recto' if (n - 2) % 2 else 'verso'
        label = f'p{n} main {parity}'
        probe = [t for t in page(n)['texts'] if t['text'].strip() in ('rectomargin', 'versomargin')]
        if probe:
            check(f'{label}: text left edge at L, first baseline 81.15',
                  near(probe[0]['x0'], EXP['L'][parity], 0.05) and near(probe[0]['baseline'], EXP['first_baseline'], 0.05),
                  f"x0 {probe[0]['x0']}, baseline {probe[0]['baseline']}")
        if parity == 'verso':
            check_main_head(doc, page(n), parity, 'T1', label, chapter=('1', 'Number and language'))
        else:
            check_main_head(doc, page(n), parity, 'T1', label, section='Square numbers')
        check_tab_and_folio(page(n), parity, 'T1', folio, label)
    lines = [t for t in page(9)['texts'] if t['text'].startswith('line')]
    bases = sorted({t['baseline'] for t in lines})
    check('a full page holds 48 lines of 12 bp', len(bases) == EXP['lines_per_full_page']
          and near(bases[0], EXP['first_baseline'], 0.05) and near(bases[-1], 81.15 + 47 * 12, 0.05),
          f'{len(bases)} lines, {bases[0] if bases else None} to {bases[-1] if bases else None}')
    # marks
    check_main_head(doc, page(11), 'recto', 'T1', 'p11 four sections', section='Last section of the page')
    check_main_head(doc, page(12), 'verso', 'T3', 'p12 topic 3', chapter=('21', 'Straight-line graphs'))
    check_main_head(doc, page(13), 'recto', 'T3', 'p13 no section of its own', section='Last section of the page')
    # page styles in turn
    for n, parity, name, folio in ((14, 'verso', 'igmtopic', '12'), (15, 'recto', 'igmchapopen', '13')):
        check_tab_and_folio(page(n), parity, 'T3', folio, f'p{n} {name}')
        check(f'p{n} {name}: no running head', not head_rules(page(n)) and not head_texts(page(n)))
    no_furniture(page(16), 'p16 igmempty')
    for n in (19, 21):
        no_furniture(page(n), f'p{n} inserted blank page')
        check(f'p{n}: no text on the blank page', not page(n)['texts'], str([t['text'] for t in page(n)['texts']]))
    check('p20 follows the blank on a verso with the main style', len(head_rules(page(20))) == 1
          and bool(text(page(20), 'aftercleartoverso')) and folio_text(page(20))[0]['text'] == '18')
    for n, parity in ((22, 'verso'), (23, 'recto')):
        label = f'p{n} igmindex {parity}'
        check(f'{label}: no running head', not head_rules(page(n)) and not head_texts(page(n)))
        check_tab_and_folio(page(n), parity, 'neutral', str(n - 2), label)
        check_side(page(n), parity, label)
        check_label_origin(doc, n, parity, label)
    return geo


def print_checks(screen, pdf):
    p = EXP['print']
    doc = pymupdf.open(str(pdf))
    page = doc[2]
    check('print sheet size', near(page.mediabox.width, p['sheet'][0], p['box_tolerance'])
          and near(page.mediabox.height, p['sheet'][1], p['box_tolerance']), str(page.mediabox))
    raw = doc.xref_object(page.xref, compressed=True)
    boxes = {k: [float(v) for v in m.split()] for k, m in re.findall(r'/(TrimBox|BleedBox)\s*\[([^\]]+)\]', raw)}
    tw, th = p['trimbox_size']
    trim, bleed = boxes.get('TrimBox'), boxes.get('BleedBox')
    ok = trim is not None and near(trim[2] - trim[0], tw, p['box_tolerance']) \
        and near(trim[3] - trim[1], th, p['box_tolerance']) and near(trim[0], p['offset'], p['box_tolerance'])
    check('TrimBox is the trim size at the print offset', ok, str(trim))
    ok = bleed is not None and trim is not None and all(near(a, b, p['box_tolerance']) for a, b in zip(
        bleed, [trim[0] - p['bleed'], trim[1] - p['bleed'], trim[2] + p['bleed'], trim[3] + p['bleed']]))
    check('BleedBox is the trim plus 3 mm', ok, str(bleed))
    geo = extract_geometry.extract(str(pdf))
    check('geometry origin of the print build is the TrimBox',
          geo['pages'][2]['trim_origin']['source'] in ('trimbox', 'cropmarks')
          and near(geo['pages'][2]['trim_origin']['x'], p['offset'], 0.05), str(geo['pages'][2]['trim_origin']))
    worst, count, unmatched = 0.0, 0, 0
    for a, b in zip(screen['pages'], geo['pages']):
        for t in a['texts']:
            c = [abs(t['baseline'] - u['baseline']) + abs(t['x0'] - u['x0']) for u in b['texts'] if u['text'] == t['text']]
            if c:
                worst, count = max(worst, min(c)), count + 1
            else:
                unmatched += 1
        for g in a['drawings']:
            c = [max(abs(m - n) for m, n in zip(g['bbox'], h['bbox'])) for h in b['drawings']
                 if h['fill'] == g['fill'] and h['stroke'] == g['stroke'] and h['width'] == g['width']]
            if c:
                worst, count = max(worst, min(c)), count + 1
            else:
                unmatched += 1
    check('screen and print agree in trim coordinates', unmatched == 0 and worst <= 0.05,
          f'{count} items, unmatched {unmatched}, worst {worst:.4f} bp')
    marks = [d for d in geo['pages'][2]['drawings'] if d['width'] == 0.25 and d['stroke'] == [0.0, 0.0, 0.0]]
    segments = [i for d in marks for i in d['points'] if i[0] == 'l']
    lengths = [abs(i[2][0] - i[1][0]) + abs(i[2][1] - i[1][1]) for i in segments]
    gaps = []
    for _, (x1, y1), (x2, y2) in segments:
        if abs(y1 - y2) < 0.01:
            gaps.append(-max(x1, x2) if max(x1, x2) < 1 else min(x1, x2) - tw)
        else:
            gaps.append(-max(y1, y2) if max(y1, y2) < 1 else min(y1, y2) - th)
    ok = len(segments) == 8 and all(near(v, p['mark_length'], 0.02) for v in lengths) \
        and all(near(v, p['mark_gap'], 0.05) for v in gaps)
    check('eight crop marks, 15 bp long, 8.5 bp outside the trim', ok,
          f'segments {len(segments)}, gaps {sorted({round(g, 2) for g in gaps})}')


def option_smoke():
    source = ('\\documentclass[showframe,pagegroup=cmyk,draft]{igcsebook}\n\\begin{document}\n'
              '\\mainmatter\\null\\newpage\\null\\newpage\\backmatter\\pagestyle{igmindex}\\null\n\\end{document}\n')
    code, log = latexmk('smoke-m2-options', source)
    check('showframe + pagegroup=cmyk + draft compile', code == 0, f'exit {code}')
    if code:
        return
    doc = pymupdf.open(str(BUILD / 'smoke-m2-options.pdf'))
    group = doc.xref_get_key(doc[0].xref, 'Group')
    raw = doc.xref_object(doc[0].xref, compressed=True)
    check('pagegroup=cmyk sets one DeviceCMYK page group', 'DeviceCMYK' in str(group) and len(re.findall(r'/Group\s*(?:<<|\d+ 0 R)', raw)) == 1,
          str(group)[:80])
    page = extract_geometry.extract_page(doc[0], 1)
    guides = [d for d in page['drawings'] if d['stroke'] and abs(d['stroke'][0] - 0.85) < 0.002]
    check('showframe draws guides', len(guides) >= 1, f'guide paths {len(guides)}')
    index = extract_geometry.extract_page(doc[2], 3)
    check('draft drops shadow layers', not [d for d in index['drawings'] if (d['fill_opacity'] or 1) < 1])


def main():
    BUILD.mkdir(exist_ok=True)
    lint = subprocess.run([sys.executable, str(LATEX / 'tools' / 'lint_ssot.py'), str(LATEX)],
                          capture_output=True, text=True)
    check('SSOT lint', lint.returncode == 0, lint.stdout.strip().splitlines()[-1])
    code, log = latexmk('test-m2-layout')
    check('screen build through latexmk', code == 0, f'exit {code}')
    if code == 0:
        report = check_log.analyse(log, EXP['log_allow'])
        bad = {k: v[:3] for k, v in report.items() if v and k != 'allowed'}
        check('log thresholds (screen)', not bad, str(bad) if bad else f"allowed warnings {len(report['allowed'])}")
        check('no rerun request left in the log', 'Rerun to get' not in log)
        screen = screen_checks(log, BUILD / 'test-m2-layout.pdf')
        code, log = latexmk('test-m2-print', wrapper('mode=print'))
        check('print build through latexmk', code == 0, f'exit {code}')
        if code == 0:
            report = check_log.analyse(log, EXP['log_allow'])
            bad = {k: v[:3] for k, v in report.items() if v and k != 'allowed'}
            check('log thresholds (print)', not bad, str(bad) if bad else '')
            print_checks(screen, BUILD / 'test-m2-print.pdf')
    else:
        print('\n'.join(l for l in log.splitlines() if re.match(r'^!|^.*\.(tex|sty|cls):\d+:', l))[:3000])
    option_smoke()
    failures = [n for n, good in results if not good]
    print(f'\nM2-A: {len(results) - len(failures)}/{len(results)} checks passed')
    for name in failures:
        print('  failed:', name)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())

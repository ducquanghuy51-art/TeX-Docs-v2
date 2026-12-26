#!/usr/bin/env python3
"""Run the M2-B acceptance suite (expected/m2b.json). Exit status 0 only if all pass.

Usage: python latex/tests/run_m2b.py
The expected dot positions are computed independently of the module under test: from the
text baselines and drawings found in the PDF, and the cap height reported by TeX.
"""
import json
import math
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

EXP = json.loads((TESTS / 'expected' / 'm2b.json').read_text(encoding='utf-8'))
JOB = 'test-m2-coverage'
results, deviations = [], {'text': [0.0], 'box': [0.0], 'fixed': [0.0]}


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  -- {detail}' if detail else ''))


def coverage_of(colour):
    for name, ref in EXP['colours'].items():
        if colour and all(abs(a - b) <= 0.003 for a, b in zip(colour, ref)):
            return name
    return None


def rules(page):
    """Margin rule segments of one extracted page, from top to bottom."""
    found = [{'cov': coverage_of(d['stroke']), 'x': d['dots'][0][0], 'ys': [p[1] for p in d['dots']]}
             for d in page['drawings']
             if d['dots'] and abs((d['width'] or 0) - EXP['width']) < 0.01 and coverage_of(d['stroke'])]
    return sorted(found, key=lambda s: s['ys'][0])


def key_lines(page):
    """key -> (x0, baseline) for every test line on the page."""
    keys = {}
    for t in page['texts']:
        m = re.match(r'([a-i][a-z]-\d+|nr-[a-z]+)', t['text'].strip())
        if m and m.group(1) not in keys:
            keys[m.group(1)] = (t['x0'], t['baseline'])
    return keys


def same_colour(c, ref):
    return c is not None and all(abs(a - b) <= 0.003 for a, b in zip(c, ref))


def landmark(spec, keys, cap, page, art):
    """(expected dot centre, kind of tolerance) for one end of a segment."""
    kind = spec[0]
    if kind == 'top':
        return EXP['top'], 'fixed'
    if kind == 'opener':
        return EXP['opener_top'], 'fixed'
    if kind == 'bottom':
        return EXP['bottom'], 'fixed'
    if kind == 'first':
        return keys[spec[1]][1] - cap + EXP['inset'], 'text'
    if kind == 'last':
        return keys[spec[1]][1] - EXP['inset'], 'text'
    if kind in ('boxtop', 'boxbottom'):
        frames = [d['bbox'] for d in page['drawings'] if same_colour(d['fill'], EXP['box_frame_colour'])]
        if not frames:
            return -1, 'box'
        if kind == 'boxtop':
            return min(f[1] for f in frames) + EXP['inset'], 'box'
        return max(f[3] for f in frames) - EXP['inset'], 'box'
    # the art block is a 150 x 52 bp black rule
    if not art:
        return -1, 'box'
    return (art[1] + EXP['inset'], 'box') if kind == 'arttop' else (art[3] - EXP['inset'], 'box')


def gr10(ys):
    span = ys[-1] - ys[0]
    if len(ys) == 1:
        return True
    count = max(1, math.floor(span / (2 * EXP['width']) + 0.5))
    return len(ys) == count + 1 and all(abs(y - (ys[0] + span * i / count)) < 0.01 for i, y in enumerate(ys))


def page_checks(geo, doc, cap):
    pages = geo['pages']
    lines = [key_lines(p) for p in pages]
    used = set()
    for want in EXP['pages']:
        name = want['name']
        candidates = [i for i, k in enumerate(lines) if want['key'] in k]
        if len(candidates) != 1:
            check(f'{name}: page found', False, f"key {want['key']} on {len(candidates)} pages")
            continue
        n = candidates[0]
        used.add(n)
        page, keys = pages[n], lines[n]
        got = rules(page)
        colours = [s['cov'] for s in got]
        wanted = [s[0] for s in want['segments']]
        check(f'{name} (page {n + 1}): colours and number of segments', colours == wanted,
              f'got {colours}')
        if colours != wanted:
            for s in got:
                print(f"        {s['cov']} {s['ys'][0]:.2f} .. {s['ys'][-1]:.2f} ({len(s['ys'])} dots)")
            continue
        art = None
        for d in doc[n].get_drawings():
            r = d['rect']
            if abs(r.width - 150) < 0.5 and abs(r.height - 52) < 0.5:
                o = page['trim_origin']
                art = (r.x0 - o['x'], r.y0 - o['y'], r.x1 - o['x'], r.y1 - o['y'])
        bad = []
        for index, (segment, (_, start, end)) in enumerate(zip(got, want['segments'])):
            a, ka = landmark(start, keys, cap, page, art)
            b, kb = landmark(end, keys, cap, page, art)
            if b - a < EXP['width']:  # one dot in the middle of a very short stretch
                ends = [((a + b) / 2, 'text', segment['ys'][0])]
                if len(segment['ys']) != 1:
                    bad.append(f'segment {index + 1}: expected one dot, got {len(segment["ys"])}')
            else:
                ends = [(a, ka, segment['ys'][0]), (b, kb, segment['ys'][-1])]
            for expected, tolerance, actual in ends:
                off = abs(actual - expected)
                deviations[tolerance].append(off)
                if off > EXP[f'tolerance_{tolerance}_bp']:
                    bad.append(f'segment {index + 1}: dot at {actual:.2f}, expected {expected:.2f} ({tolerance})')
        check(f'{name} (page {n + 1}): both ends of every segment', not bad, '; '.join(bad[:4]))
        parity = 'recto' if (n + 1) % 2 else 'verso'
        check(f'{name} (page {n + 1}): x = {EXP["x"][parity]} ({parity}) and GR-10 spacing',
              all(abs(s['x'] - EXP['x'][parity]) <= EXP['tolerance_fixed_bp'] and gr10(s['ys']) for s in got),
              str(sorted({s['x'] for s in got})))
    for key in EXP['no_rule_keys']:
        found = [i for i, k in enumerate(lines) if key in k]
        check(f'no rule on the page "{key}"', len(found) == 1 and not rules(pages[found[0]]),
              f'pages {[i + 1 for i in found]}')


def signature(geo):
    return [[(s['cov'], round(s['x'], 2), [round(y, 2) for y in s['ys']]) for s in rules(p)] for p in geo['pages']]


def agree(a, b, tol=0.05):
    if len(a) != len(b):
        return False
    for pa, pb in zip(a, b):
        if len(pa) != len(pb):
            return False
        for (c, x, ys), (d, u, vs) in zip(pa, pb):
            if c != d or abs(x - u) > tol or len(ys) != len(vs) or any(abs(i - j) > tol for i, j in zip(ys, vs)):
                return False
    return True


def log_check(log, label):
    report = check_log.analyse(log, EXP['log_allow'])
    bad = {k: v[:3] for k, v in report.items() if v and k != 'allowed'}
    check(f'log thresholds ({label})', not bad, str(bad) if bad else '')


def variant(job, options):
    return latexmk(job, f'\\PassOptionsToClass{{{options}}}{{igcsebook}}\n\\input{{{JOB}.tex}}\n')


def main():
    BUILD.mkdir(exist_ok=True)
    lint = subprocess.run([sys.executable, str(LATEX / 'tools' / 'lint_ssot.py'), str(LATEX)],
                          capture_output=True, text=True)
    check('SSOT lint', lint.returncode == 0, lint.stdout.strip().splitlines()[-1])

    # one single pass from a clean state: the rule must not depend on .aux data
    single = BUILD / 'single'
    shutil.rmtree(single, ignore_errors=True)
    single.mkdir(parents=True)
    env = dict(__import__('os').environ, TEXINPUTS=f'.;{LATEX.as_posix()}//;')
    run = subprocess.run(['lualatex', '-interaction=nonstopmode', '-halt-on-error',
                          f'-output-directory={single.as_posix()}', f'{JOB}.tex'],
                         cwd=TESTS, env=env, capture_output=True, text=True, errors='ignore', timeout=900)
    check('one clean lualatex pass', run.returncode == 0, f'exit {run.returncode}')

    code, log = latexmk(JOB)
    check('screen build through latexmk', code == 0, f'exit {code}')
    if code:
        print('\n'.join(l for l in log.splitlines() if re.match(r'^!|^.*\.(tex|sty|cls|lua):\d+:', l))[:3000])
    else:
        log_check(log, 'screen')
        m = re.search(r'^CAP\|body\|([\d.]+)pt', log, re.M)
        cap = float(m.group(1)) * 72 / 72.27
        pdf = BUILD / f'{JOB}.pdf'
        geo = extract_geometry.extract(str(pdf))
        page_checks(geo, pymupdf.open(str(pdf)), cap)
        if run.returncode == 0:
            first = extract_geometry.extract(str(single / f'{JOB}.pdf'))
            check('single pass draws the same rule as the settled build', agree(signature(first), signature(geo)))

        code, log = variant('test-m2b-print', 'mode=print')
        check('print build', code == 0, f'exit {code}')
        if code == 0:
            log_check(log, 'print')
            printed = extract_geometry.extract(str(BUILD / 'test-m2b-print.pdf'))
            check('print and screen agree in trim coordinates', agree(signature(geo), signature(printed)))
        code, log = variant('test-m2b-off', 'marginrule=false')
        check('marginrule=false build', code == 0, f'exit {code}')
        if code == 0:
            off = extract_geometry.extract(str(BUILD / 'test-m2b-off.pdf'))
            check('marginrule=false draws no rule', not any(signature(off)) and len(off['pages']) == len(geo['pages']))

    print('\nlargest deviation from the expected centre: '
          + ', '.join(f'{k} {max(v):.2f} bp' for k, v in deviations.items()))
    failures = [n for n, good in results if not good]
    print(f'M2-B: {len(results) - len(failures)}/{len(results)} checks passed')
    for name in failures:
        print('  failed:', name)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())

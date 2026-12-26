#!/usr/bin/env python3
"""Run the M1 acceptance suite. Exit status 0 only if every check passes.

Usage: python latex/tests/run_m1.py          (output goes to latex/tests/build/)
Checks: SSOT lint, compile through latexmk, log thresholds, font calibration,
tabular figures, word spaces, dotted lines, chamfered shapes, shadow profiles,
gradient colours, Vietnamese coverage, ligatures, and the intended failures.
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

EXP = json.loads((TESTS / 'expected' / 'm1.json').read_text(encoding='utf-8'))
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  -- {detail}' if detail else ''))


def env():
    e = dict(os.environ)
    e['TEXINPUTS'] = str(LATEX).replace('\\', '/') + '//' + os.pathsep
    e['max_print_line'] = '10000'
    return e


def compile_suite():
    run = subprocess.run(['latexmk', '-r', str(LATEX / 'latexmkrc'), '-g', 'test-m1-tokens.tex'],
                         cwd=TESTS, capture_output=True, text=True, errors='ignore', timeout=900)
    check('compile through latexmk', run.returncode == 0, f'exit {run.returncode}')
    log = (BUILD / 'test-m1-tokens.log').read_text(encoding='utf-8', errors='ignore')
    return run.returncode == 0, log


def check_thresholds(log):
    report = check_log.analyse(log, EXP['log_allow'])
    bad = {k: v[:3] for k, v in report.items() if v and k != 'allowed'}
    check('log thresholds (errors, missing chars, undefined, overfull, warnings)', not bad,
          f"allowed warnings {len(report['allowed'])}" + (f'; {bad}' if bad else ''))


def check_calibration(log):
    got = {m.group(1): float(m.group(2)) for m in re.finditer(r'^FIT\|([\w-]+)\|[\w-]+\|(-?[\d.]+)', log, re.M)}
    limit, known = EXP['calibration_tolerance_percent'], EXP['calibration_known_failures']
    print('      id            target     got    error')
    over, ceiling_broken = [], []
    for key, target in EXP['calibration'].items():
        error = 100 * (got[key] / target - 1)
        print(f'      {key:12s} {target:8.2f} {got[key]:8.2f} {error:+6.2f}%')
        if abs(error) > limit:
            over.append(key)
            if key not in known or abs(error) > EXP['calibration_known_failure_ceiling_percent']:
                ceiling_broken.append(key)
    check('calibration: every string within 1% or a declared failure', not ceiling_broken,
          f"outside 1%: {over}" + (f'; undeclared: {ceiling_broken}' if ceiling_broken else ''))
    for face in ('din', 'off'):
        a, b = got[f'dig-{face}-0'], got[f'dig-{face}-1']
        check(f'tabular figures ({face}) MIC-05', abs(a - b) < 0.01, f'{a:.3f} vs {b:.3f}')
    for key, (em, size) in EXP['word_space_em'].items():
        space = got[f'{key}-with'] - got[f'{key}-without']
        check(f'word space {key} MIC-07', abs(space - em * size) <= EXP['word_space_tolerance_bp'],
              f'{space:.3f} bp, expected {em * size:.3f}')


def relative(page):
    """Position of the origin marker on a page, and the other drawings."""
    for g in page['drawings']:
        # the marker is the only hairline of 0.01 bp (its colour is converted on output)
        if g['width'] is not None and g['width'] <= 0.011 and g['stroke'] is not None:
            return g['bbox'][0], g['bbox'][1], [d for d in page['drawings'] if d is not g]
    raise RuntimeError('origin marker not found on page %d' % page['page'])


def check_dots(log, geo):
    reported = {m.group(1): (int(m.group(2)), float(m.group(3)))
                for m in re.finditer(r'^DOT\|(\w+)\|(\d+)\|([\d.]+)', log, re.M)}
    _, _, drawings = relative(geo['pages'][1])
    tol = EXP['dot_pitch_tolerance']
    for key, want in EXP['dots'].items():
        match = [d for d in drawings if d['width'] == want['width'] and d['dots']
                 and all(abs(a - b) < 0.002 for a, b in zip(d['stroke'], want['colour']))
                 and len(d['dots']) == want['count']]
        count, pitch = reported.get(key, (None, None))
        ok = count == want['count'] and abs(pitch - want['pitch']) <= tol and bool(match)
        detail = f'reported {count} dots, p={pitch}; expected {want["count"]}, p={want["pitch"]}'
        if match:
            pts = match[0]['dots']
            steps = [((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 for (x1, y1), (x2, y2) in zip(pts, pts[1:])]
            spread = max(abs(s - want['pitch']) for s in steps)
            ok = ok and spread <= 0.01 and match[0]['cap'] is not None and match[0]['cap'][0] == 1
            detail += f'; in PDF {len(pts)} dots, worst step error {spread:.4f}'
        check(f'dotted line {key}', ok, detail)


def check_shapes(geo):
    ox, oy, drawings = relative(geo['pages'][2])
    tol = EXP['geometry_tolerance_bp']

    def verts(d):
        out = []
        for item in d['points']:
            for x, y in item[1:]:
                p = (x - ox, y - oy)
                if not any(abs(p[0] - q[0]) < 0.01 and abs(p[1] - q[1]) < 0.01 for q in out):
                    out.append(p)
        return out

    panel = [d for d in drawings if d['fill'] and abs(d['fill'][0] - 0.652) < 0.002]
    got = verts(panel[0]) if panel else []
    ok = len(got) == len(EXP['panel_vertices']) and all(
        any(abs(a - x) <= tol and abs(b - y) <= tol for a, b in got) for x, y in EXP['panel_vertices'])
    check('panel outline with 8 mm cut', ok, str([(round(a, 2), round(b, 2)) for a, b in got]))
    strokes = sorted((d for d in drawings if d['type'] == 's' and d['width'] == 1), key=lambda d: d['bbox'][1])
    check('two open frames stroked', len(strokes) == 2, f'found {len(strokes)}')
    if len(strokes) == 2:
        for d, edge, label in ((strokes[0], 450, 'open bottom'), (strokes[1], 470, 'open top')):
            horizontal = [i for i in d['points'] if i[0] == 'l'
                          and abs(i[1][1] - oy - edge) < tol and abs(i[2][1] - oy - edge) < tol]
            check(f'{label}: that edge is not stroked', not horizontal, f'segments on y={edge}: {len(horizontal)}')


def profile_width(samples, full):
    """samples: [(position, alpha)] falling from inside to outside; 10-90 width and 50% point."""
    def cross(level):
        for (p0, a0), (p1, a1) in zip(samples, samples[1:]):
            if a0 >= level * full > a1:
                return p0 + (p1 - p0) * (a0 - level * full) / (a0 - a1)
        return None
    hi, mid, lo = cross(0.9), cross(0.5), cross(0.1)
    return (None, None) if None in (hi, mid, lo) else (lo - hi, mid)


def check_shadows(doc, geo):
    ox, oy, _ = relative(geo['pages'][3])
    origin = geo['pages'][3]['trim_origin']
    ox, oy = ox + origin['x'], oy + origin['y']
    page, dpi = doc[3], 1440
    scale = dpi / 72
    for name, s in EXP['shadows'].items():
        for axis in ('x', 'y'):
            edge = (s['right'] + s['dx']) if axis == 'x' else (s['bottom'] + s['dy'])
            inner, outer = edge - 12, edge + 12
            if axis == 'x':
                clip = pymupdf.Rect(ox + inner, oy + s['probe_y'], ox + outer, oy + s['probe_y'] + 0.05)
            else:
                clip = pymupdf.Rect(ox + s['probe_x'], oy + inner, ox + s['probe_x'] + 0.05, oy + outer)
            pix = page.get_pixmap(dpi=dpi, clip=clip, colorspace=pymupdf.csGRAY)
            n = pix.width if axis == 'x' else pix.height
            values = [pix.samples[i] if axis == 'x' else pix.samples[i * pix.stride] for i in range(n)]
            samples = [(inner + (i + 0.5) / scale, 1 - v / 255) for i, v in enumerate(values)]
            width, mid = profile_width(samples, s['opacity'])
            ok = width is not None and abs(width - s['blur']) <= EXP['shadow_blur_tolerance_bp'] \
                and abs(mid - edge) <= EXP['shadow_edge_tolerance_bp']
            check(f'shadow {name} ({axis}) 10-90% width and edge', ok,
                  'profile not found' if width is None else
                  f'width {width:.2f} (target {s["blur"]}), 50% at {mid:.2f} (target {edge:.2f})')


def check_gradient(doc, geo):
    g = EXP['gradient']
    ox, oy, _ = relative(geo['pages'][4])
    origin = geo['pages'][4]['trim_origin']
    ox, oy = ox + origin['x'], oy + origin['y']

    def pixel(x, y):
        clip = pymupdf.Rect(ox + x - 0.25, oy + y - 0.25, ox + x + 0.25, oy + y + 0.25)
        pix = doc[4].get_pixmap(dpi=288, clip=clip, colorspace=pymupdf.csRGB)
        return pix.pixel(pix.width // 2, pix.height // 2)

    def near(got, hexcode):
        want = tuple(int(hexcode[i:i + 2], 16) for i in (0, 2, 4))
        return max(abs(a - b) for a, b in zip(got, want))

    worst = 0
    for i, stop in enumerate(g['stops']):
        x = g['x0'] + (g['x1'] - g['x0']) * i / 10
        x = min(max(x, g['x0'] + 0.5), g['x1'] - 0.5)
        worst = max(worst, near(pixel(x, g['y']), stop))
    check('gradient: 11 stops at their positions', worst <= g['channel_tolerance'], f'worst channel error {worst}')
    left = near(pixel(g['ring_left_x'], g['ring_probe_y']), g['stops'][0])
    right = near(pixel(g['ring_right_x'], g['ring_probe_y'] + 20), g['stops'][-1])
    check('gradient: flat ends outside the colour range', max(left, right) <= g['channel_tolerance'],
          f'left error {left}, right error {right}')
    hole = pixel(*g['hole_probe'])
    check('gradient: even-odd ring leaves the hole empty', min(hole) >= 250, f'pixel {hole}')


def check_text(log, doc):
    roles = re.findall(r'^ROLE\|([\w-]+)', log, re.M)
    check('Vietnamese sample set in every role except callout', len(roles) == 45 and 'Missing character' not in log,
          f'{len(roles)} roles, missing-character lines {log.count("Missing character")}')
    seen = {}
    for span in [s for number in range(5, len(doc)) for s in doc[number].get_texttrace()]:
        text = ''.join(chr(c[0]) for c in span['chars'])
        if 'finance' in text or text.startswith('ﬁ') or 'fi' in text:
            seen[span['font'].split('+')[-1]] = any(c[1] == -1 for c in span['chars'])
    print('      fi ligature by font (tracked roles may legitimately differ):', seen)
    check('fi ligature present in an untracked role (MIC-01)', any(seen.values()))
    # group glyphs by line: the PDF layer may report consecutive lines as one span
    rows = {}
    for number in range(5, len(doc)):
        for s in doc[number].get_texttrace():
            if 'Cursor' in s['font']:
                for c in s['chars']:
                    if chr(c[0]).strip():
                        rows.setdefault((number, s['font'], round(s['size']), round(c[2][1], 1)), []).append(c)
    words = [v for v in rows.values() if ''.join(chr(c[0]) for c in v).endswith('nance')]
    cells = [len({round(c[2][0], 2) for c in v}) for v in words]
    check('monospaced roles keep one cell per letter (no fi ligature)', len(words) == 4 and cells == [7] * 4,
          f'distinct cells in the four "finance" lines: {cells}')
    # zoomed image for the visual check of stacked diacritics under horizontal stretch
    doc[5].get_pixmap(dpi=300, clip=pymupdf.Rect(0, 0, doc[5].rect.width, doc[5].rect.height * 0.75)) \
        .save(str(BUILD / 'm1-diacritics.png'))


def check_failures():
    cases = [
        ('XeLaTeX is refused', '', '', 'xelatex', r'This class needs LuaLaTeX'),
        ('oneside is refused', '[oneside]', 'x', 'lualatex', r"Option 'oneside' is not supported"),
        ('unknown option is refused', '[solutions]', 'x', 'lualatex', r"Unknown class option 'solutions'"),
        ('licensed profile names the missing file', '[fontprofile=licensed]', 'x', 'lualatex',
         r"needs the file\s*'DIN-Light\.otf'"),
        ('an unknown type role is refused', '', '{\\IgmFont{nosuchrole}x}', 'lualatex', r'Unknown\s+type\s+role'),
        ('unmeasured icon shadow is refused', '',
         '\\begin{tikzpicture}\\IgmShadow{icon}{x0=0bp,y0=0bp,x1=1bp,y1=1bp}\\end{tikzpicture}', 'lualatex', r'WL-31'),
    ]
    for number, (name, options, body, engine, pattern) in enumerate(cases):
        job = f'fail{number}'
        (BUILD / f'{job}.tex').write_text(
            f'\\documentclass{options}{{igcsebook}}\n\\begin{{document}}\n{body or "x"}\n\\end{{document}}\n',
            encoding='utf-8')
        run = subprocess.run([engine, '-interaction=nonstopmode', '-halt-on-error', f'{job}.tex'], cwd=BUILD,
                             env=env(), capture_output=True, text=True, errors='ignore', timeout=600)
        text = (BUILD / f'{job}.log').read_text(encoding='utf-8', errors='ignore')
        flat = re.sub(r'\n\([\w-]+\)\s+', ' ', text).replace('\n', '')
        check(name, run.returncode != 0 and re.search(pattern, flat), f'exit {run.returncode}')


def main():
    BUILD.mkdir(exist_ok=True)
    lint = subprocess.run([sys.executable, str(LATEX / 'tools' / 'lint_ssot.py'), str(LATEX)],
                          capture_output=True, text=True)
    check('SSOT lint', lint.returncode == 0, lint.stdout.strip().splitlines()[-1])
    ok, log = compile_suite()
    if ok:
        pdf = BUILD / 'test-m1-tokens.pdf'
        check_thresholds(log)
        check_calibration(log)
        geo = extract_geometry.extract(str(pdf))
        doc = pymupdf.open(str(pdf))
        check_dots(log, geo)
        check_shapes(geo)
        check_shadows(doc, geo)
        check_gradient(doc, geo)
        check_text(log, doc)
    else:
        print('\n'.join(l for l in log.splitlines() if re.match(r'^!|^.*\.(tex|sty|cls):\d+:', l))[:2000])
    check_failures()
    failures = [n for n, good in results if not good]
    print(f'\nM1: {len(results) - len(failures)}/{len(results)} checks passed')
    for name in failures:
        print('  failed:', name)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())

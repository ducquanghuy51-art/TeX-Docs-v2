#!/usr/bin/env python3
"""Run the M4-C acceptance suite (expected/m4c.json). Exit status 0 only if all pass.

Usage: python latex/tests/run_m4c.py
Where a leader must end is worked out from the PDF itself: from where the word just after
\\calloutanchor was set, not from anything the module reports.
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

EXP = json.loads((TESTS / 'expected' / 'm4c.json').read_text(encoding='utf-8'))
TOL, ATOL = EXP['tolerance_bp'], EXP['angle_tolerance_deg']
JOB = 'test-m4-callout'
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  -- {detail}' if detail else ''))


def near(a, b, tol=TOL):
    return a is not None and abs(a - b) <= tol


def red(c):
    return c is not None and all(abs(a - b) <= 0.003 for a, b in zip(c, EXP['colour']))


def side(n):
    return EXP['L']['recto' if n % 2 else 'verso']


class Page:
    def __init__(self, doc, index):
        self.raw, self.number = doc[index], index + 1
        origin = extract_geometry.extract_page(doc[index], index + 1)['trim_origin']
        self.ox, self.oy = origin['x'], origin['y']
        self.chars, self.callout = [], []
        for s in self.raw.get_texttrace():
            for c in s['chars']:
                item = (c[2][0] - self.ox, c[2][1] - self.oy, c[3][2] - self.ox, chr(c[0]), s['size'], s['font'],
                        list(s['color']))
                (self.callout if EXP['face'] in s['font'] else self.chars).append(item)

    def lines(self, items):
        rows = {}
        for ch in sorted(items, key=lambda c: (round(c[1], 1), c[0])):
            key = next((k for k in rows if abs(k - ch[1]) < 0.6), ch[1])
            rows.setdefault(key, []).append(ch)
        return rows

    def find(self, text, items):
        """(x, baseline) where this string starts."""
        for base, row in self.lines(items).items():
            row = sorted(row, key=lambda c: c[0])
            joined = ''.join(c[3] for c in row)
            at = joined.find(text)
            if at >= 0:
                return row[at][0], base
        return None

    def word_on_line(self, word, base):
        row = sorted((c for c in self.chars if abs(c[1] - base) < 0.6), key=lambda c: c[0])
        joined = ''.join(c[3] for c in row)
        at = joined.rfind(word) if len(word) > 1 else joined.find(word, 4)
        return None if at < 0 else row[at][0]

    def block(self, key):
        """The lines of one callout: from the line with the key, 13 apart, same left edge."""
        start = self.find(key, self.callout)
        if start is None:
            return None
        x, base = start
        rows = self.lines(self.callout)
        found = []
        y = base
        while True:
            match = next((k for k in rows if abs(k - y) < 0.4), None)
            row = None if match is None else [c for c in rows[match] if x - 0.5 <= c[0] < x + 97]
            if not row or (found and abs(min(c[0] for c in row) - x) > 0.4):
                break
            found.append((match, min(c[0] for c in row), max(c[2] for c in row if c[3] != ' '), row))
            y = match + EXP['leading']
        return found

    def leaders(self):
        curves, heads = [], []
        for d in self.raw.get_drawings():
            if not (red(d.get('color')) and near(d.get('width') or 0, EXP['stroke'], 0.02)):
                continue
            kinds = [i[0] for i in d['items']]
            pts = [[(p.x - self.ox, p.y - self.oy) for p in i[1:]] for i in d['items']]
            if kinds == ['c']:
                curves.append({'p': pts[0], 'cap': d.get('lineCap')})
            elif kinds == ['c', 'l', 'l']:   # one path: curve, then the two arms
                curves.append({'p': pts[0], 'cap': d.get('lineCap')})
                heads.append([pts[1][0], pts[1][1], pts[2][1]])
            elif kinds == ['l', 'l']:
                heads.append([pts[0][0], pts[0][1], pts[1][1]])
        return curves, heads


def angle(dx, dy):
    return math.degrees(math.atan2(dy, dx))


def turn(a, b):
    return abs((a - b + 180) % 360 - 180)


def text_checks(page, spec):
    L = side(page.number)
    lines = page.block(spec['text'])
    label = f"{spec['text']} (page {page.number})"
    if not lines:
        check(f'{label}: text found in the callout face', False)
        return None
    chars = [c for line in lines for c in line[3]]
    check(f'{label}: Comic Neue {EXP["size"]}, red, lines 13 apart',
          all(near(c[4], EXP['size'], 0.02) and red(c[6]) for c in chars)
          and all(near(b[0] - a[0], EXP['leading'], 0.05) for a, b in zip(lines, lines[1:])),
          f"{len(lines)} line(s), size {sorted({round(c[4], 2) for c in chars})}")
    width = spec.get('width', 96)
    want_x = L + spec['at'][0] if 'at' in spec else L
    check(f'{label}: left edge at {"at= x" if "at" in spec else "L"}, no wider than {width}',
          all(near(line[1], want_x) for line in lines) and max(line[2] for line in lines) <= want_x + width + TOL,
          f'x {round(lines[0][1] - L, 2)}, widest {max(line[2] - line[1] for line in lines):.2f}')
    if 'at' in spec:
        check(f'{label}: first baseline where at= puts it (T5)', near(lines[0][0], spec['at'][1]), f'{lines[0][0]:.2f}')
    else:
        line = page.find(spec['line'], page.chars)
        want = None if line is None else line[1] + spec.get('shift', 0)
        check(f'{label}: first baseline on the anchor line{" + shift" if "shift" in spec else ""} (T1)',
              want is not None and near(lines[0][0], want), f'{lines[0][0]:.2f} wanted {want}')
    return lines


def leader_checks(page, spec, lines, curves, heads, used):
    L = side(page.number)
    label = f"{spec['text']} (page {page.number})"
    last = lines[-1]
    if 'tail' in spec:
        want_tail = (L + spec['tail'][0], spec['tail'][1])
    else:
        want_tail = (last[2] + EXP['tail_gap'], last[0] - EXP['aim_height'])
    found = [c for c in curves if math.dist(c['p'][0], want_tail) <= TOL + 0.1]
    check(f'{label}: one leader starts {"where tail= says" if "tail" in spec else "2 right of the last line"} (T4)',
          len(found) == 1, f'wanted ({want_tail[0]:.2f}, {want_tail[1]:.2f}), nearest '
          + str(min(([round(v, 2) for v in c['p'][0]] for c in curves),
                    key=lambda p: math.dist(p, want_tail), default=None)))
    if len(found) != 1:
        return
    p0, p1, p2, p3 = found[0]['p']
    used.add(curves.index(found[0]))
    check(f'{label}: stroke 1 with round caps, first control point on the start (T3)',
          math.dist(p0, p1) < 0.01 and tuple(found[0]['cap']) == (1, 1, 1), f'{math.dist(p0, p1):.3f} cap {found[0]["cap"]}')
    dx, dy = p3[0] - p0[0], p3[1] - p0[1]
    chord = math.hypot(dx, dy)
    along = ((p2[0] - p0[0]) * dx + (p2[1] - p0[1]) * dy) / chord ** 2
    across = (-(p2[0] - p0[0]) * dy + (p2[1] - p0[1]) * dx) / chord
    check(f'{label}: free handle 0.38 along the chord, bow {spec.get("bend", 0)}',
          abs(along - EXP['handle']) < 0.004 and near(across, spec.get('bend', 0), 0.05),
          f'along {along:.3f}, across {across:.2f}')
    tangent = angle(p3[0] - p2[0], p3[1] - p2[1])
    mine = [h for h in heads if math.dist(h[1], p3) < 0.05]
    ok = len(mine) == 1
    detail = f'{len(mine)} head(s)'
    if ok:
        wing_a, tip, wing_b = mine[0]
        arms = [math.dist(wing_a, tip), math.dist(wing_b, tip)]
        back = [angle(w[0] - tip[0], w[1] - tip[1]) for w in (wing_a, wing_b)]
        spread = turn(back[0], back[1])
        axis = angle(sum(math.cos(math.radians(a)) for a in back), sum(math.sin(math.radians(a)) for a in back))
        ok = all(near(a, EXP['head'], 0.02) for a in arms) and abs(spread - EXP['head_angle']) < ATOL \
            and turn(axis + 180, tangent) < ATOL
        detail = f'arms {[round(a, 3) for a in arms]}, spread {spread:.2f}, off the tangent {turn(axis + 180, tangent):.2f}'
    check(f'{label}: open head 7.92 / 40 degrees along the end tangent', ok, detail)
    if 'tip' in spec:
        want = (L + spec['tip'][0], spec['tip'][1])
        check(f'{label}: tip where tip= says', math.dist(p3, want) <= TOL, f'({p3[0]:.2f}, {p3[1]:.2f})')
        return
    word_line = page.find(spec['line'], page.chars) if 'line' in spec else None
    if word_line is None:   # the at= case: the word's own line is the one above the note
        word = page.find(spec['word'], page.chars)
        base, x = (word[1], word[0]) if word else (None, None)
    else:
        base = word_line[1]
        x = page.word_on_line(spec['word'], base)
    if x is None:
        check(f'{label}: target word found', False, spec['word'])
        return
    aim = (x, base - EXP['aim_height'])
    distance = math.dist(p3, aim)
    heading = angle(aim[0] - p3[0], aim[1] - p3[1])
    check(f'{label}: stops 6 short of its target, pointing at it (T4)',
          near(distance, EXP['tip_gap'], 0.3) and turn(heading, tangent) < 3,
          f'distance {distance:.2f}, off the line to the target {turn(heading, tangent):.2f} deg')


def page_checks(doc, log):
    pages = [Page(doc, i) for i in range(len(doc))]
    for n, page in enumerate(pages, 1):
        specs = [s for s in EXP['callouts'] if s['page'] == n]
        curves, heads = page.leaders()
        used = set()
        for spec in specs:
            lines = text_checks(page, spec)
            if lines:
                leader_checks(page, spec, lines, curves, heads, used)
        check(f'page {n}: one leader and one head per placed callout, nothing else (HR-27)',
              len(curves) == len(specs) and len(heads) == len(specs) and len(used) == len(specs),
              f'{len(specs)} callouts, {len(curves)} curves, {len(heads)} heads')
    o = EXP['orphan']
    page = pages[o['page'] - 1]
    lines = page.block(o['text'])
    own = page.find(o['line'], page.chars)
    check('a callout whose anchor is on another page: text beside its own line, at L, and no leader (T6)',
          lines is not None and near(lines[0][0], own[1]) and near(lines[0][1], side(o['page']))
          and not page.leaders()[0], f'{None if not lines else (lines[0][1], lines[0][0])}, own line {own}')
    flat = ' '.join(log.split()).replace('(igm-callout) ', '')
    check('... and it warns', f"anchor '{o['anchor']}' is not on page {o['page']}" in flat)
    pairs = [list(p) for p in re.findall(r"texts of the callouts to '(\w+)' and '(\w+)' overlap", flat)]
    check('overlapping texts warn, and only they; the ones moved apart with shift= do not (T6)',
          sorted({tuple(p) for p in pairs}) == [tuple(p) for p in EXP['overlap_pairs']], str(pairs))


def words(doc, skip_face=True):
    """Positions of every word that is not part of a callout."""
    out = []
    for page in doc:
        keep = [''.join(chr(c[0]) for c in s['chars']) + f"@{s['chars'][0][2][0]:.2f},{s['chars'][0][2][1]:.2f}"
                for s in page.get_texttrace() if not (skip_face and EXP['face'] in s['font'])]
        out.append(sorted(keep))
    return out


def leaders_signature(doc):
    result = []
    for i in range(len(doc)):
        curves, heads = Page(doc, i).leaders()
        result.append(sorted(tuple(round(v, 2) for pt in c['p'] for v in pt) for c in curves))
    return result


def main():
    BUILD.mkdir(exist_ok=True)
    lint = subprocess.run([sys.executable, str(LATEX / 'tools' / 'lint_ssot.py'), str(LATEX)],
                          capture_output=True, text=True)
    check('SSOT lint', lint.returncode == 0, lint.stdout.strip().splitlines()[-1])
    single = BUILD / 'single-m4c'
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
        check('log thresholds (only the two intended callout warnings)', not bad, str(bad) if bad else '')
        check('no direction warning from the nodes made in Lua', 'forcing bad dir' not in log)
        doc = pymupdf.open(str(BUILD / f'{JOB}.pdf'))
        check('page count', len(doc) == EXP['pages'], f'{len(doc)}')
        if len(doc) == EXP['pages']:
            page_checks(doc, log)
            if first.returncode == 0:
                alone = pymupdf.open(str(single / f'{JOB}.pdf'))
                check('a single pass already places every callout and leader',
                      leaders_signature(alone) == leaders_signature(doc) and words(alone, False) == words(doc, False))
            # the same document with every callout switched off
            source = (TESTS / f'{JOB}.tex').read_text(encoding='utf-8').replace(
                '\\begin{document}', '\\RenewDocumentCommand\\callout{O{} +m}{\\ignorespaces}\n\\begin{document}')
            code, _ = latexmk('test-m4c-off', source)
            check('control build without callouts', code == 0, f'exit {code}')
            if code == 0:
                off = pymupdf.open(str(BUILD / 'test-m4c-off.pdf'))
                a, b = words(doc), words(off)
                check('callouts and anchors take no space: every other word stays where it is', a == b,
                      f'pages that differ: {[i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]}')
                one = [[(s['cov'], s['ys']) for s in run_m2b.rules(p)]
                       for p in extract_geometry.extract(str(BUILD / f'{JOB}.pdf'))['pages']]
                two = [[(s['cov'], s['ys']) for s in run_m2b.rules(p)]
                       for p in extract_geometry.extract(str(BUILD / 'test-m4c-off.pdf'))['pages']]
                check('the margin rule is the same with and without callouts', one == two)
            code, plog = latexmk('test-m4c-print', f'\\PassOptionsToClass{{mode=print}}{{igcsebook}}\n\\input{{{JOB}.tex}}\n')
            check('print build', code == 0, f'exit {code}')
            if code == 0:
                a, b = leaders_signature(doc), leaders_signature(pymupdf.open(str(BUILD / 'test-m4c-print.pdf')))
                worst = max((abs(u - v) for x, y in zip(a, b) for s, t in zip(x, y) for u, v in zip(s, t)), default=0)
                check('print and screen leaders agree in trim coordinates',
                      [len(x) for x in a] == [len(y) for y in b] and worst <= 0.05, f'worst {worst:.4f} bp')
    code, log = latexmk('smoke-m4c-noto', '\\documentclass{igcsebook}\n\\begin{document}\\mainmatter\n'
                        'a\\callout{b}\n\\end{document}\n')
    check('\\callout without to= is refused with a clear message',
          code != 0 and "needs 'to=<name>'" in ' '.join(log.split()).replace('(igm-callout) ', ''), f'exit {code}')
    failures = [n for n, good in results if not good]
    print(f'\nM4-C: {len(results) - len(failures)}/{len(results)} checks passed')
    for name in failures:
        print('  failed:', name)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())

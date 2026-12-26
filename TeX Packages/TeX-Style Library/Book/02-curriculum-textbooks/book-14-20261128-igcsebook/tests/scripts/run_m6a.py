#!/usr/bin/env python3
"""Run the M6-A acceptance suite (expected/m6a.json). Exit status 0 only if all pass.

Usage: python latex/tests/run_m6a.py
Positions are measured in the PDF. The expected baselines of the first two contents pages
are those measured on the sample, so spacing and page break are checked against the book.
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
from run_m2 import latexmk  # noqa: E402

EXP = json.loads((TESTS / 'expected' / 'm6a.json').read_text(encoding='utf-8'))
TOL, LTOL, CTOL = EXP['tolerance_bp'], EXP['label_tolerance_bp'], EXP['colour_tolerance']
COL = EXP['columns']
JOB = 'test-m6-toc-index'
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  -- {detail}' if detail else ''))


def near(a, b, tol=TOL):
    return a is not None and b is not None and abs(a - b) <= tol


def tokens_colours():
    text = (LATEX / 'igm-tokens.sty').read_text(encoding='utf-8')
    found = {name: [float(v) for v in rgb.split(',')]
             for name, rgb in re.findall(r'\\__igm_rgb:nn \{ (igm\w+) \}\s*\{([^}]*)\}', text)}
    return found


def side(n):
    return EXP['L']['recto' if n % 2 else 'verso']


class Page:
    def __init__(self, doc, index):
        self.raw, self.n, self.L = doc[index], index + 1, side(index + 1)
        chars = []
        for s in self.raw.get_texttrace():
            for c in s['chars']:
                chars.append((c[2][0], c[2][1], c[3][2], chr(c[0]), s['size'], s['font'], tuple(s['color'])))
        self.chars = chars

    def rows(self, lo=70, hi=652):
        """{baseline: [characters, left to right]} of the text between lo and hi."""
        rows = {}
        for c in sorted((c for c in self.chars if lo < c[1] < hi and c[3] != ' '), key=lambda c: (c[1], c[0])):
            key = next((k for k in rows if abs(k - c[1]) < 0.4), c[1])
            rows.setdefault(key, []).append(c)
        return {k: sorted(v, key=lambda c: c[0]) for k, v in sorted(rows.items())}


def parts(row, L):
    """Split an entry line at the TOC columns: label, title, page number."""
    right = max(c[2] for c in row)
    # the page number is the last run of characters, cut at the widest gap before it
    cut = len(row) - 1
    while cut > 0 and row[cut][0] - row[cut - 1][2] < 8:
        cut -= 1
    number, rest = row[cut:], row[:cut]
    first = ''.join(c[3] for c in rest)
    if first.startswith('TOPIC'):
        split = next(i for i, c in enumerate(rest) if c[0] > L + COL['tlabel_right'] + 4)
    elif re.match(r'(Chapter|Topic)\d', first):
        split = next((i for i, c in enumerate(rest) if c[0] > L + COL['ctitle'] - 1), len(rest))
    else:
        split = 0
    return rest[:split], rest[split:], number, right


def text_of(chars):
    return ''.join(c[3] for c in chars)


def colour_is(chars, want):
    return all(len(c[6]) >= 3 and all(abs(a - b) <= CTOL for a, b in zip(c[6], want)) for c in chars)


def check_replica(doc, colours):
    for n, key in [(1, 'sample_page_1'), (2, 'sample_page_2')]:
        page = Page(doc, n - 1)
        got = list(page.rows())[:len(EXP[key])]
        worst = max((abs(a - b) for a, b in zip(got, EXP[key])), default=99)
        check(f'page {n}: the {len(EXP[key])} baselines of the sample contents',
              len(got) == len(EXP[key]) and worst <= TOL, f'largest difference {worst:.3f}')
    first = Page(doc, 0)
    check('page 1: nothing of the sample page 2 slips back: Topic 6 starts page 2 (block kept whole)',
          len(first.rows()) == len(EXP['sample_page_1'])
          and text_of(list(Page(doc, 1).rows().values())[0]).startswith('TOPIC6'),
          f'{len(first.rows())} lines on page 1')

    problems = {k: [] for k in ('columns', 'right', 'colour', 'face', 'numbering')}
    chapters, topic, per_topic = [], 0, []
    for n in (1, 2):
        page = Page(doc, n - 1)
        L = page.L
        for base, row in list(page.rows().items())[:len(EXP[f'sample_page_{n}'])]:
            label, title, number, right = parts(row, L)
            lab, line = text_of(label), text_of(row)
            if not near(right, L + COL['page_right'], LTOL):
                problems['right'].append((n, round(base), round(right, 2)))
            if lab.startswith('TOPIC'):
                topic = int(lab[5:])
                per_topic.append(0)
                ok = near(label[-1][2], L + COL['tlabel_right'], LTOL) and near(title[0][0], L + COL['ttitle'])
                want = colours[f'igmTopicT{topic}']
                ink = colour_is(title + number, colours['igmInk'])
                face = all('FiraSans-Bold' in c[5] for c in label) and \
                    all('FiraSans-Regular' in c[5] for c in title + number)
            elif lab:
                ok = near(label[0][0], L + COL['c']) and near(title[0][0], L + COL['ctitle'])
                want = colours[f'igmTopicT{topic}']
                ink = colour_is(title + number, colours['igmInk'])
                face = all('FiraSans-Bold' in c[5] for c in label) and \
                    all('FiraSans-Book' in c[5] for c in title + number)
                if lab.startswith('Chapter'):
                    chapters.append(int(lab[7:]))
                    per_topic[-1] += 1
            else:
                ok = near(title[0][0], L + COL['c'])
                want = colours['igmNeutral']
                back = text_of(title) == 'Index'
                ink = colour_is(title, colours['igmNeutral']) \
                    and colour_is(number, colours['igmInk' if back else 'igmNeutral'])
                face = all('FiraSans-Bold' in c[5] for c in title) and \
                    all(('FiraSans-Book' if back else 'FiraSans-Bold') in c[5] for c in number)
            if not ok:
                problems['columns'].append((n, line[:20]))
            if (label and not colour_is(label, want)) or not ink:
                problems['colour'].append((n, line[:20]))
            if not face:
                problems['face'].append((n, line[:20]))
    check('GEO-03: labels, titles and numbers at their columns', not problems['columns'], str(problems['columns'][:4]))
    check('every page number ends at L+420', not problems['right'], str(problems['right'][:4]))
    check('GR-06, HR-06: topic colour on the labels only; front entries grey; Index word grey, number black',
          not problems['colour'], str(problems['colour'][:4]))
    check('type roles: bold labels, regular topic names, book chapter names, bold front matter',
          not problems['face'], str(problems['face'][:4]))
    check('CMP-04: chapters numbered 1 to 37 without a gap, in the topics of the sample',
          chapters == list(range(1, 38)) and per_topic == EXP['chapters_per_topic'], str(per_topic))
    every = ' '.join(doc[i].get_text() for i in range(EXP['toc_pages']))
    check('only two levels: sections are not listed', 'se-1' not in every)


def check_furniture(doc, colours):
    first = Page(doc, 0)
    title = [c for c in first.chars if c[1] < 70]
    check('CMP-01: "Contents" at L, baseline 57.73',
          text_of(title).replace(' ', '') == 'Contents' and near(title[0][0], first.L + EXP['title']['x'])
          and near(title[0][1], EXP['title']['base']), f'{title[0][0]:.2f} {title[0][1]:.2f}')
    check('HR-05: the opening page has no head, no folio, no tab and no rule',
          not first.raw.get_drawings() and not [c for c in first.chars if c[1] > 655])
    check('GR-08: no leader dots or rules in the entries',
          all(d['rect'].y1 < 60 or d['rect'].y0 > 650 for i in range(EXP['toc_pages'])
              for d in doc[i].get_drawings()))
    h = EXP['head']
    for n in (2, 3):
        page = Page(doc, n - 1)
        head = [c for c in page.chars if near(c[1], h['base'])]
        dots = [d for d in page.raw.get_drawings() if d['type'] == 's' and near(d['rect'].y0, h['rule_y'])]
        recto = n % 2
        place = near(max(c[2] for c in head), page.L + COL['page_right'], LTOL) if recto \
            else near(head[0][0], page.L + h['x'], LTOL)
        folio = [c for c in page.chars if near(c[1], 667.22, .5)]
        check(f'page {n}: continuation head CONTENTS, {h["dots"]} grey dots, folio on its tab',
              text_of(head).replace(' ', '') == 'CONTENTS' and place and dots
              and len(dots[0]['items']) == h['dots'] and folio, text_of(folio))
    for n in range(2, EXP['toc_pages'] + 1):
        base = min(Page(doc, n - 1).rows())
        if not near(base, EXP['first_cont']):
            check(f'page {n}: first baseline of a continuation page', False, f'{base:.2f}')
            return
    check('GEO-04: every continuation page starts at 85.63', True)


def check_stress(doc):
    pages = [Page(doc, i) for i in range(EXP['toc_pages'])]
    deepest = max(max(p.rows()) for p in pages)
    check('no line lies below the deepest baseline of the sample (649.74)', deepest <= EXP['max_base'] + TOL,
          f'{deepest:.2f}')
    page = pages[1]
    L, rows = page.L, list(page.rows().items())
    start = next(i for i, (_, r) in enumerate(rows) if text_of(r).startswith('Chapter38'))
    end = next(i for i, (_, r) in enumerate(rows) if text_of(r).startswith('Chapter39'))
    long = rows[start:end]
    steps = [long[i + 1][0] - long[i][0] for i in range(len(long) - 1)]
    check('long name: at least three lines, 13 apart', len(long) >= 3 and all(near(s, EXP['lead']) for s in steps),
          f'{len(long)} lines')
    check('long name: further lines hang at the column of the name (ADR-24)',
          all(near(r[0][0], L + COL['ctitle'], LTOL) for _, r in long[1:]),
          str(sorted({round(r[0][0] - L, 2) for _, r in long[1:]})))
    ok, detail = True, []
    for base, row in [long[-1], rows[end + 1]]:
        _, _, number, right = parts(row, L)
        before = [c for c in row if c[0] < number[0][0]]
        gap = number[0][0] - max(c[2] for c in before)
        ok &= text_of(number) in ('1234', '1240') and near(right, L + COL['page_right'], LTOL)
        detail.append(f'{text_of(number)} gap {gap:.1f}')
    check('four-figure page numbers stand on the last line, right aligned at L+420', ok, ', '.join(detail))
    clash = []
    for _, row in long + rows[end:end + 2]:
        number_left = L + COL['page_right'] - 22.5
        body = [c for c in row if not (c[3].isdigit() and c[0] > number_left - 1)]
        if body and max(c[2] for c in body) > number_left - EXP['num_gap'] + TOL:
            clash.append(round(max(c[2] for c in body) - L, 2))
    check('no line of a long name comes closer than 12 to a four-figure number', not clash, str(clash))
    after = [text_of(r) for _, r in pages[2].rows().items()]
    last = [text_of(r) for _, r in pages[3].rows().items()]
    check('a block longer than a page starts a new page and is split between lines',
          after[0].startswith('TOPIC2') and last[0].startswith('Chapter83'), f'{after[0][:16]} | {last[0][:16]}')
    check('an empty page argument prints the current page', last[-1] == 'Lastpages1400', last[-1])
    check('the contents take exactly the expected pages',
          doc[EXP['toc_pages']].get_text().strip().startswith('2'), doc[EXP['toc_pages']].get_text()[:12])


def check_calibration(doc):
    """Widths of the calibration strings of the sample, as set in these contents."""
    found, detail, ok = {}, [], True
    for i in range(EXP['toc_pages']):
        page = Page(doc, i)
        runs = {}
        for c in page.chars:
            runs.setdefault((round(c[1], 1), c[5]), []).append(c)
        for run in runs.values():
            run.sort(key=lambda c: c[0])
            joined = text_of(run)
            for item in EXP['calibration']:
                key = item['text'].replace(' ', '')
                bare = joined.replace(' ', '')
                if item['text'] not in found and bare.startswith(key):
                    glyphs = [c for c in run if c[3] != ' '][:len(key)]
                    if bare == key or item['text'] == 'Mathematical investigations and ICT':
                        found[item['text']] = glyphs[-1][2] - glyphs[0][0]
    for item in EXP['calibration']:
        width = found.get(item['text'])
        ratio = width / item['width'] if width else 0
        ok &= abs(ratio - 1) <= EXP['calibration_tolerance']
        detail.append(f"{item['text'][:14]} {ratio:.4f}")
    check('substitute faces: calibration strings within 1 per cent of the sample', ok, '; '.join(detail))


def check_records():
    toc = (BUILD / (JOB + '.toc')).read_text(encoding='utf-8').splitlines()
    pattern = re.compile(r'^\\contentsline \{\w+\}\{\\IgmTocText \{.*\}\{.*\}\{\w*\}\}\{\w*\}\{[^{}]*\}%? ?$')
    bad = [line for line in toc if not pattern.match(line)]
    check('.toc: every record keeps the four-argument format fixed in M3', not bad, str(bad[:2]))


def check_links():
    code, log = latexmk('test-m6-links', '\\PassOptionsToClass{links=true}{igcsebook}\n\\input{test-m6-toc-index.tex}\n')
    check('links=true build', code == 0, f'exit {code}')
    if code:
        return
    doc, plain = pymupdf.open(BUILD / 'test-m6-links.pdf'), pymupdf.open(BUILD / (JOB + '.pdf'))
    moved = [i + 1 for i in range(EXP['toc_pages'])
             if [(round(c[0], 1), round(c[1], 1), c[3]) for c in Page(doc, i).chars]
             != [(round(c[0], 1), round(c[1], 1), c[3]) for c in Page(plain, i).chars]]
    check('links=true: the contents do not move', not moved, str(moved))
    wrong, total = [], 0
    for i in range(EXP['toc_pages']):
        page = Page(doc, i)
        for link in doc[i].get_links():
            if link.get('page', -1) < 0:
                continue
            r = link['from']
            words = ''.join(c[3] for c in page.chars if r.x0 - .5 <= c[0] < r.x1 and r.y0 - 1 <= c[1] <= r.y1 + 1)
            target = doc[link['page']].get_text().replace(' ', '').replace('\n', '')
            m = re.match(r'(?:Filler.*?page)?(\d{4})$', words.replace(' ', ''))
            total += 1
            if words.startswith('Filler') and m and f'page{m.group(1)}' not in target:
                wrong.append((i + 1, words))
    check('links=true: entries carry links, and the filler entries lead to their chapters',
          total >= 150 and not wrong, f'{total} links, {len(wrong)} wrong {wrong[:2]}')


def main():
    for old in list(BUILD.glob(JOB + '.*')) + list(BUILD.glob('test-m6-links.*')):
        old.unlink()
    code, log = latexmk(JOB)
    check('screen build from a clean start', code == 0, f'exit {code}')
    if code:
        return finish()
    report = check_log.analyse(log, EXP['log_allow'])
    bad = {k: v for k, v in report.items() if k != 'allowed' and v}
    check('log: no errors, missing characters, overfull boxes or unexpected warnings', not bad,
          json.dumps(bad)[:600] if bad else '')
    doc = pymupdf.open(BUILD / (JOB + '.pdf'))
    colours = tokens_colours()
    colours.setdefault('igmInk', [0, 0, 0])
    check_replica(doc, colours)
    check_furniture(doc, colours)
    check_stress(doc)
    check_calibration(doc)
    check_records()
    check_links()
    lint = subprocess.run([sys.executable, str(LATEX / 'tools' / 'lint_ssot.py'), str(LATEX)],
                          capture_output=True, text=True)
    check('SSOT lint', lint.returncode == 0, lint.stdout.strip().splitlines()[-1])
    sizes = {p.name: len(p.read_text(encoding='utf-8').splitlines()) for p in LATEX.glob('*.sty')}
    check('every module has at most 350 lines', all(v <= 350 for v in sizes.values()),
          str({k: v for k, v in sizes.items() if k.startswith('igm-toc')}))
    control = [p.name for p in list(LATEX.glob('igm-*')) + [TESTS / (JOB + '.tex')]
               if re.search(r'[\x00-\x08\x0b-\x1f]', p.read_text(encoding='utf-8'))]
    check('no stray control characters in the sources', not control, str(control))
    return finish()


def finish():
    passed = sum(ok for _, ok in results)
    print(f'\nM6-A: {passed}/{len(results)} checks passed')
    return 0 if passed == len(results) else 1


if __name__ == '__main__':
    sys.exit(main())

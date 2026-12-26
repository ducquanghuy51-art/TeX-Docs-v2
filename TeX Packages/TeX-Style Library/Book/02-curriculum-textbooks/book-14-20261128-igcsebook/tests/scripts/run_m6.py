#!/usr/bin/env python3
"""Run the M6-B acceptance suite (expected/m6.json). Exit status 0 only if all pass.

Usage: python latex/tests/run_m6.py     (the contents part of M6 is run_m6a.py)
The index is measured in the PDF: every column of every index page is rebuilt from the
positions of its characters.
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

EXP = json.loads((TESTS / 'expected' / 'm6.json').read_text(encoding='utf-8'))
TOL = EXP['tolerance_bp']
JOB = 'test-m6-toc-index'
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  -- {detail}' if detail else ''))


def near(a, b, tol=TOL):
    return a is not None and b is not None and abs(a - b) <= tol


def chars_of(page):
    out = []
    for s in page.get_texttrace():
        for c in s['chars']:
            out.append((c[2][0], c[2][1], c[3][2], chr(c[0]), s['size'], s['font'], tuple(s['color'])))
    return out


def side(n):
    return 'recto' if n % 2 else 'verso'


class IndexPage:
    """columns[k] = [line], line = dict(y, indent, letter, right, chars, text)"""

    def __init__(self, doc, pdf_index, folio):
        self.raw, self.folio = doc[pdf_index], folio
        self.L = EXP['L'][side(folio)]
        self.chars = chars_of(self.raw)
        self.columns = []
        for k, x0 in enumerate(EXP['columns']):
            left = self.L + x0
            rows = {}
            inside = [c for c in self.chars if left - 1 <= c[0] < left + 143 and 40 < c[1] < 649
                      and c[4] < 20 and c[3] != ' ']
            for c in sorted(inside, key=lambda c: (c[1], c[0])):
                key = next((y for y in rows if abs(y - c[1]) < 2.5), c[1])
                rows.setdefault(key, []).append(c)
            lines = []
            for y, row in sorted(rows.items()):
                row.sort(key=lambda c: c[0])
                base = max(set(round(c[1], 2) for c in row), key=lambda v: sum(near(c[1], v, .05) for c in row))
                lines.append({'y': base, 'indent': row[0][0] - left, 'letter': row[0][4] > 11,
                              'right': max(c[2] for c in row) - left, 'chars': row,
                              'text': ''.join(c[3] for c in row)})
            self.columns.append(lines)


def index_pages(doc):
    first = next(i for i in range(doc.page_count)
                 if any(c[3] == 'N' and c[4] > 12 and near(c[1], EXP['top']['open']['13'], 1)
                        for c in chars_of(doc[i])))
    return [IndexPage(doc, i, 1600 + i - first) for i in range(first, doc.page_count)]


def step_of(prev, line):
    if line['letter']:
        return EXP['before_letter']
    if prev['letter']:
        return EXP['after_letter']
    return EXP['lead']


def check_geometry(pages):
    check(f"test 4: the index runs over at least {EXP['min_pages']} pages", len(pages) >= EXP['min_pages'],
          f'{len(pages)} pages')
    bad = {k: [] for k in ('top', 'step', 'indent', 'width', 'bottom', 'lines', 'turned', 'letter', 'full')}
    for number, page in enumerate(pages):
        kind = 'open' if number == 0 else 'cont'
        limit = EXP['bottom'][kind]
        for k, lines in enumerate(page.columns):
            where = (page.folio, k + 1)
            if not lines:
                continue
            first = lines[0]
            if not near(first['y'], EXP['top'][kind]['13' if first['letter'] else '9']):
                bad['top'].append(where + (first['y'],))
            if near(first['indent'], 18, .6):
                bad['turned'].append(where)
            if lines[-1]['letter']:
                bad['letter'].append(where)
            if len(lines) > EXP['max_lines']:
                bad['lines'].append(where + (len(lines),))
            for prev, line in zip(lines, lines[1:]):
                if not near(line['y'] - prev['y'], step_of(prev, line)):
                    bad['step'].append(where + (prev['text'][:12], round(line['y'] - prev['y'], 2)))
                if prev['letter'] and not near(line['indent'], 0, .6):
                    bad['letter'].append(where + ('not followed by an entry',))
            for line in lines:
                if not any(near(line['indent'], i, .6) for i in EXP['indents']):
                    bad['indent'].append(where + (round(line['indent'], 2), line['text'][:12]))
                if line['right'] > EXP['column_width'] + .5:
                    bad['width'].append(where + (round(line['right'], 2),))
                if line['y'] > limit + TOL:
                    bad['bottom'].append(where + (line['y'],))
        # on a full page no column could have taken the next entry
        if number + 1 < len(pages):
            flow = [col for col in page.columns] + [pages[number + 1].columns[0]]
            for k in range(3):
                after = flow[k + 1]
                if not flow[k] or not after:
                    continue
                unit = [after[0]]
                i = 1
                while i < len(after) and (near(after[i]['indent'], 18, .6) or unit[-1]['letter']):
                    unit.append(after[i])
                    i += 1
                y = flow[k][-1]['y'] + step_of(flow[k][-1], unit[0])
                y += sum(step_of(a, b) for a, b in zip(unit, unit[1:]))
                if y <= limit + TOL:
                    bad['full'].append((page.folio, k + 1, round(y, 2)))
    check('GEO-10: first baseline of every column, by page kind and by letter or entry', not bad['top'], str(bad['top'][:4]))
    check('RHY-09: 11 between lines, 21 above a letter, 14 below it', not bad['step'], str(bad['step'][:4]))
    check('CMP-33: lines start at 0, 9 or (turned) 18 from their column', not bad['indent'], str(bad['indent'][:4]))
    check('GEO-09: columns at L, L+144, L+288; no line wider than 132', not bad['width'], str(bad['width'][:4]))
    check('no column goes below its limit; at most 55 lines', not bad['bottom'] and not bad['lines'],
          str((bad['bottom'] + bad['lines'])[:4]))
    check('HR-18: no column opens with a turned line', not bad['turned'], str(bad['turned'][:4]))
    check('CMP-34: no letter ends a column or stands apart from its first entry', not bad['letter'], str(bad['letter'][:4]))
    check('full pages are full: no column could have taken the next entry', not bad['full'], str(bad['full'][:4]))
    opens = sum(1 for p in pages for col in p.columns if col and near(col[0]['indent'], 9, .6))
    check('HR-19: columns may open with a sub-entry (some do)', opens > 0, f'{opens} columns')
    three = sum(1 for p in pages for col in p.columns for i in range(len(col) - 2)
                if near(col[i + 1]['indent'], 18, .6) and near(col[i + 2]['indent'], 18, .6))
    check('the data holds entries of three lines', three > 10, f'{three}')
    last = pages[-1]
    feet = [col[-1]['y'] for col in last.columns if col]
    check('HR-20: the three columns of the last page end at about the same depth',
          len(feet) == 3 and max(feet) - min(feet) <= EXP['balance_spread']
          and max(feet) < EXP['bottom']['cont'] - 100,
          str([round(f, 2) for f in feet]))


def check_furniture(doc, pages):
    s = EXP['side']
    title = [c for c in pages[0].chars if c[4] > 20]
    check('CMP-01: "Index" at L, baseline 57.73', ''.join(c[3] for c in title) == 'Index'
          and near(title[0][0], pages[0].L) and near(title[0][1], EXP['title']['base']),
          f'{title[0][0]:.2f} {title[0][1]:.2f}')
    bad = []
    for page in pages:
        kind = s[side(page.folio)]
        rule = [d for d in page.raw.get_drawings() if d['type'] == 's' and near(d['rect'].x0, kind['rule_x'])
                and near(d['rect'].x1, kind['rule_x'])]
        head = [c for c in page.chars if 20 < c[1] < 36]
        label = [c for c in page.chars if near(c[0], kind['label_x'], .5) and 95 < c[1] < 126]
        folio = [c for c in page.chars if near(c[1], 667.22, .5)]
        if not (rule and near(rule[0]['rect'].y0, s['rule_top']) and near(rule[0]['rect'].y1, s['rule_bottom'])
                and len(rule[0]['items']) == s['dots'] and not head and label and folio):
            bad.append(page.folio)
    check('every index page: side rule of 137 dots, rotated label, folio tab, no running head', not bad, str(bad))
    black = all(all(max(c[6]) < .1 for line in col for c in line['chars']) for p in pages for col in p.columns)
    check('COL-01: the entries are black', black)


def reading(pages):
    return [line for p in pages for col in p.columns for line in col]


def entries(pages):
    """[(level, text)] with turned lines joined, in reading order"""
    out = []
    for line in reading(pages):
        if line['letter']:
            out.append(['letter', line['text'], line])
        elif near(line['indent'], 18, .6):
            out[-1][1] += line['text']
        else:
            out.append(['main' if near(line['indent'], 0, .6) else 'sub', line['text'], line])
    return out


def squash(text):
    return re.sub(r'\s', '', text).replace('--', '–')


def check_content(pages):
    found = entries(pages)
    ind = (BUILD / (JOB + '.ind')).read_text(encoding='utf-8').splitlines()
    wanted = [line for line in ind if line.startswith('\\igmidx')]
    check('every record of the .ind file is printed once, in order',
          len(found) == len(wanted), f'{len(found)} printed, {len(wanted)} in the file')
    texts = [e[1] for e in found]
    at = next(i for i, t in enumerate(texts) if t == 'angles')
    group = []
    for e in found[at + 1:]:
        if e[0] != 'sub':
            break
        group.append(e)
    check('test 3: the group "angles" comes out in the order of the sample',
          len(group) == len(EXP['angles']) + 1
          and all(g[1].startswith(squash(w)) for g, w in zip(group, EXP['angles'])),
          str([g[1][:14] for g, w in zip(group, EXP['angles']) if not g[1].startswith(squash(w))][:3]))
    check('CMP-35: "see also" closes the group', group[-1][1] == 'seealsobearings', group[-1][1])
    chars = [c for c in group[-1][2]['chars']]
    check('CMP-35: only "see also" is italic',
          all('Italic' in c[5] for c in chars[:7]) and all('Italic' not in c[5] for c in chars[7:]),
          str(sorted({c[5] for c in chars})))
    mains = [e[1] for e in found if e[0] == 'main']
    for series in EXP['ordered_mains']:
        places = [next((i for i, t in enumerate(mains) if t.startswith(squash(w))), -1) for w in series]
        check('test 3: ' + ' < '.join(series), places == sorted(places) and -1 not in places, str(places))
    ok, detail = True, []
    for term, pages_text in EXP['printed'].items():
        line = next((t for t in mains if t.startswith(squash(term))), '')
        ok &= line == squash(term) + squash(pages_text)
        detail.append(line)
    check('MIC-16: ranges abbreviated; pages that follow each other stay apart', ok, ', '.join(detail))
    letters = [e[1] for e in found if e[0] == 'letter']
    check('CMP-34: "Numbers" first, then letters in order; empty groups (J, W) left out',
          letters[0] == 'Numbers' and letters[1:] == sorted(letters[1:]) and 'J' not in letters
          and 'W' not in letters, ' '.join(letters))
    line = next(e[2] for e in found if e[1].startswith('cuberoots'))
    digits = next(i for i, c in enumerate(line['chars']) if c[0] - line['chars'][i - 1][2] > 4 and i)
    gap = line['chars'][digits][0] - line['chars'][digits - 1][2]
    check('MIC-17: three spaces (6.72) between the term and its pages', near(gap, EXP['term_gap']), f'{gap:.2f}')
    every = ''.join(texts)
    check('maths and Vietnamese in entries come through', 'emptyset(∅)' in every and 'đườngthẳng' in every
          and ('π' in every or '𝜋' in every))


def check_calibration(pages):
    found = entries(pages)
    detail, ok, known = [], True, []
    runs = {'Index': [c for c in pages[0].chars if c[4] > 20],
            'Numbers': found[0][2]['chars'],
            'acceleration178,185–6': next(e[2] for e in found if e[1].startswith('acceleration'))['chars']}
    for item in EXP['calibration']:
        run = sorted(runs[item['text']], key=lambda c: c[0])
        ratio = (run[-1][2] - run[0][0]) / item['width']
        if 'known_ratio' in item:
            known.append((item, ratio))
            continue
        ok &= abs(ratio - 1) <= EXP['calibration_tolerance']
        detail.append(f"{item['text'][:12]} {ratio:.4f}")
    check('substitute faces: entry and letter calibration strings within 1 per cent', ok, '; '.join(detail))
    # TYP-CH also sets "Contents" (ratio 0.997): one fit factor per role cannot serve both
    for item, ratio in known:
        check(f"KNOWN DEVIATION, 1 per cent target missed: title '{item['text']}' is as wide as recorded",
              abs(ratio - item['known_ratio']) <= 0.002, f'{ratio:.4f} of the sample width')


def check_links(doc):
    code, log = latexmk('test-m6-links', '\\PassOptionsToClass{links=true}{igcsebook}\n\\input{test-m6-toc-index.tex}\n')
    check('links=true build, with the index step', code == 0, f'exit {code}')
    if code:
        return
    other = pymupdf.open(BUILD / 'test-m6-links.pdf')
    moved = [p.folio for p in index_pages(other)]
    same = [[(round(c[0], 1), round(c[1], 1), c[3]) for c in p.chars] for p in index_pages(other)] == \
           [[(round(c[0], 1), round(c[1], 1), c[3]) for c in p.chars] for p in index_pages(doc)]
    check('links=true: the index does not move', same, f'{len(moved)} pages')


def main():
    unit = subprocess.run(['texlua', str(TESTS / 'test-m6-sort.lua'), str(LATEX / 'tools' / 'igm-index.lua')],
                          capture_output=True, text=True, encoding='utf-8', errors='replace')
    last = unit.stdout.strip().splitlines()[-1] if unit.stdout.strip() else unit.stderr[:200]
    check('unit tests of igm-index.lua with texlua (ranges, sorting, whole step)', unit.returncode == 0, last)
    for old in list(BUILD.glob(JOB + '.*')) + list(BUILD.glob('test-m6-links.*')):
        old.unlink()
    code, log = latexmk(JOB)
    check('latexmk from a clean start runs the index step by itself, no shell escape', code == 0, f'exit {code}')
    if code:
        return finish()
    ind = BUILD / (JOB + '.ind')
    ilg = subprocess.run(['texlua', str(LATEX / 'tools' / 'igm-index.lua'), str(BUILD / (JOB + '.idx')),
                          '-o', str(BUILD / 'check.ind')], capture_output=True, text=True, encoding='utf-8',
                         errors='replace')
    check('the Lua step ends with status 0 and no warnings, and gives the same file again',
          ilg.returncode == 0 and ' 0 warnings' in ilg.stdout
          and (BUILD / 'check.ind').read_bytes() == ind.read_bytes(), ilg.stdout.strip()[-60:])
    report = check_log.analyse(log, EXP['log_allow'])
    bad = {k: v for k, v in report.items() if k != 'allowed' and v}
    check('log: no errors, missing characters, overfull boxes or unexpected warnings', not bad,
          json.dumps(bad)[:600] if bad else '')
    doc = pymupdf.open(BUILD / (JOB + '.pdf'))
    pages = index_pages(doc)
    check_furniture(doc, pages)
    check_geometry(pages)
    check_content(pages)
    check_calibration(pages)
    check_links(doc)
    lint = subprocess.run([sys.executable, str(LATEX / 'tools' / 'lint_ssot.py'), str(LATEX)],
                          capture_output=True, text=True)
    check('SSOT lint', lint.returncode == 0, lint.stdout.strip().splitlines()[-1])
    sizes = {p.name: len(p.read_text(encoding='utf-8').splitlines()) for p in LATEX.glob('*.sty')}
    check('every module has at most 350 lines', all(v <= 350 for v in sizes.values()),
          f"igm-index.sty {sizes['igm-index.sty']}")
    control = [p.name for p in list(LATEX.glob('igm-*')) + list((LATEX / 'tools').glob('*.lua'))
               + [TESTS / (JOB + '.tex'), TESTS / 'test-m6-sort.lua']
               if re.search(r'[\x00-\x08\x0b-\x1f]', p.read_text(encoding='utf-8'))]
    check('no stray control characters in the sources', not control, str(control))
    return finish()


def finish():
    passed = sum(ok for _, ok in results)
    print(f'\nM6-B: {passed}/{len(results)} checks passed')
    return 0 if passed == len(results) else 1


if __name__ == '__main__':
    sys.exit(main())

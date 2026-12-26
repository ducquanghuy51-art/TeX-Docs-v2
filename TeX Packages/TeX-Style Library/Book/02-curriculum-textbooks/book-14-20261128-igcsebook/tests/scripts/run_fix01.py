#!/usr/bin/env python3
"""Regression suite for two defects found with the first example. Exit status 0 if all pass.

Usage: python latex/tests/run_fix01.py
A line counts as broken early when the first word of the next line would still have fitted
on it AND more than a quarter of its room was left empty. Ragged text may leave a word's
room at the end of a line; it must not leave a hole like that.
"""
import json
import pathlib
import re
import sys

import pymupdf

TESTS = pathlib.Path(__file__).resolve().parent
LATEX = TESTS.parent
BUILD = TESTS / 'build'
sys.path.insert(0, str(LATEX / 'tools'))
sys.path.insert(0, str(TESTS))
import check_log  # noqa: E402
from run_m2 import latexmk  # noqa: E402

JOB = 'test-fix01-lines-anchor'
HOLE = 0.25
L = {1: 56.0, 0: 59.75}
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  -- {detail}' if detail else ''))


def chars_of(page, keep):
    out = []
    for span in page.get_texttrace():
        for c in span['chars']:
            item = (c[2][0], c[2][1], c[3][2], chr(c[0]), span['size'], span['font'])
            if keep(item):
                out.append(item)
    return out


def rows(chars):
    """[(baseline, [chars left to right])]"""
    found = []
    for c in sorted(chars, key=lambda c: (c[1], c[0])):
        if found and abs(found[-1][0] - c[1]) < 0.5:
            found[-1][1].append(c)
        else:
            found.append((c[1], [c]))
    return [(y, sorted(r, key=lambda c: c[0])) for y, r in found]


def words(row):
    """[(x0, x1)] of the words of a row; the gaps between words are glue, not characters"""
    out = []
    for c in row:
        if c[3] == ' ':
            continue
        if out and c[0] - out[-1][1] < 1.2:
            out[-1][1] = c[2]
        else:
            out.append([c[0], c[2]])
    return out


def early(paragraph, room):
    """lines of one paragraph that were broken early; room(i, baseline, row) = (left, right)"""
    found = []
    for i in range(len(paragraph) - 1):
        base, row = paragraph[i]
        left, right = room(i, base, row)
        here, following = words(row), words(paragraph[i + 1][1])
        if not here or not following:
            continue
        free = right - here[-1][1]
        space = min((b[0] - a[1] for a, b in zip(here, here[1:])), default=3)
        if free > following[0][1] - following[0][0] + space and free > HOLE * (right - left):
            found.append((round(base, 1), round(free, 1), round(right - left, 1)))
    return found


def split_by_gap(found, step, extra=1.5):
    """paragraphs: a new one starts where the baselines are more than a line apart"""
    out = []
    for item in found:
        if out and item[0] - out[-1][-1][0] < step + extra:
            out[-1].append(item)
        else:
            out.append([item])
    return out


def check_cards(doc):
    bad, count, lines = [], 0, 0
    for number in (3, 5):
        page = doc[number - 1]
        left = L[number % 2]
        picture = next(i['bbox'] for i in page.get_image_info() if i['bbox'][2] - i['bbox'][0] < 200)
        caption = rows(chars_of(page, lambda c: 'Italic' in c[5] and 'Cursor' not in c[5]))
        limit = caption[-1][0] + 10
        text = rows(chars_of(page, lambda c: 'Cursor' in c[5] and 7 < c[4] < 12))
        narrow, full = picture[0] - 7.2, left + 420 - 2.83

        def room(i, base, row):
            return left + 2.83, narrow if base < limit else full
        for paragraph in split_by_gap(text, 10):
            count += 1
            lines += len(paragraph)
            bad += early(paragraph, room)
            wide = [base for base, row in paragraph if row[-1][2] > room(0, base, row)[1] + 0.5]
            bad += [('past its room', b) for b in wide]
    check('history cards: no line beside the picture or below it is broken early or too long',
          count >= 12 and not bad, f'{count} paragraphs, {lines} lines, bad {bad[:5]}')


def check_panel(doc):
    page = doc[5 + 1 - 1]
    number = 6
    left = L[number % 2]
    text = rows(chars_of(page, lambda c: 10 < c[4] < 12 and 'Fira' in c[5] and 270 < c[1] < 600))
    right = left + 342.19 - 10
    entries = []
    for base, row in text:
        if ''.join(c[3] for c in row).startswith('Chapter'):
            entries.append([(base, row)])
        else:
            entries[-1].append((base, row))
    bad = []
    for entry in entries:
        bad += early(entry, lambda i, base, row: (left + 11.76 + (54 if i else 0), right))
    turned = sum(len(e) > 1 for e in entries)
    check('panel chapter lines (hanging indent): none is broken early', len(entries) == 5 and turned >= 4 and not bad,
          f'{len(entries)} entries, {turned} turned, bad {bad}')


def check_cells(doc):
    bad, cells = [], 0
    for number, page in enumerate(doc, 1):
        if number < 8:
            continue
        left = L[number % 2]
        body = chars_of(page, lambda c: 'Termes' in c[5] and 8.5 < c[4] < 11)
        letters = [c for c in chars_of(page, lambda c: 'Fira' in c[5] and 'Bold' in c[5] and c[3] in 'abcdefgh'
                                        and 9 < c[4] < 10)]
        for letter in letters:
            # the letters of one grid: the column width follows from the nearest neighbour
            same = sorted(o[0] for o in letters if abs(o[1] - letter[1]) < 0.5)
            pitch = (300 + 18) / (3 if len(same) == 3 or (len(same) > 1 and same[1] - same[0] < 120) else 2)
            width = pitch - 18
            below = [o[1] for o in letters if abs(o[0] - letter[0]) < 1 and o[1] > letter[1] + 1]
            bottom = min(below, default=letter[1] + 80)
            mine = rows([c for c in body if letter[0] + 11 <= c[0] < letter[0] + width + 3
                         and letter[1] - 1 < c[1] < bottom - 8])
            paragraph = split_by_gap(mine, 11, 1.0)[0] if mine else []
            if not paragraph:
                continue
            cells += 1
            bad += early(paragraph, lambda i, base, row: (letter[0] + 12, letter[0] + width))
    check('parts cells (hanging indent): no line is broken early', cells >= 12 and not bad,
          f'{cells} cells, bad {bad[:5]}')


def check_anchors(doc, log):
    wanted = [('ba-1', 'xaone'), ('bb-1', 'xbtwo'), ('bc-1', 'xcthree'), ('bd-1', 'xdfour'), ('be-1', 'xefive')]
    anchors = {m[0]: (float(m[1]), float(m[2])) for m in
               re.findall(r'igm-callout: (\w+) page \d+ tail \S+ tip \S+ anchor ([-\d.]+),([-\d.]+)', log)}
    lines = {}
    for page in doc:
        everything = rows(chars_of(page, lambda c: True))
        for base, row in everything:
            joined = ''.join(c[3] for c in row).replace(' ', '')
            for key, text in wanted:
                at = joined.find(key)
                if at >= 0:
                    glyphs = [c for c in row if c[3] != ' ']
                    lines[key] = (glyphs[at][0], base)
                at = joined.find(text)
                if at >= 0:
                    lines[text] = (row[0][0], base)
    for key, text in wanted:
        name = key[:2]
        line, anchor, note = lines.get(key), anchors.get(name), lines.get(text)
        ok = bool(line and anchor and note) and abs(anchor[1] - line[1]) <= 0.25 and abs(note[1] - line[1]) <= 0.25
        if name != 'be' and ok:
            ok = abs(anchor[0] - line[0]) <= 0.25
        check(f'anchor "{name}": on the baseline of its line' + ('' if name == 'be' else ', before its first word')
              + '; the callout starts on that baseline', ok,
              f'line {line and (round(line[0], 2), round(line[1], 2))}, anchor {anchor}, text {note and round(note[1], 2)}')


def main():
    for old in BUILD.glob(JOB + '.*'):
        old.unlink()
    code, log = latexmk(JOB)
    check('build', code == 0, f'exit {code}')
    if code:
        return finish()
    report = check_log.analyse(log, ['unicode-math Warning: I\'m going to overwrite the following commands',
                                     'unicode-math Warning: Using \\\\overbracket and \\\\underbracket from'])
    bad = {k: v for k, v in report.items() if k != 'allowed' and v}
    check('log: no errors, warnings or overfull boxes', not bad, json.dumps(bad)[:400] if bad else '')
    doc = pymupdf.open(BUILD / (JOB + '.pdf'))
    check_cards(doc)
    check_panel(doc)
    check_cells(doc)
    check_anchors(doc, log)
    return finish()


def finish():
    passed = sum(ok for _, ok in results)
    print(f'\nFIX-01: {passed}/{len(results)} checks passed')
    return 0 if passed == len(results) else 1


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""Run the M5 acceptance suite (expected/m5.json). Exit status 0 only if all pass.

Usage: python latex/tests/run_m5.py
Blocks, dots, pictures and text are measured in the PDF itself. What the module writes to the
log is only used to read the overflow amounts, which are then compared with the PDF.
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

EXP = json.loads((TESTS / 'expected' / 'm5.json').read_text(encoding='utf-8'))
TOL, CTOL = EXP['tolerance_bp'], EXP['colour_tolerance']
JOB = 'test-m5-opener'
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  -- {detail}' if detail else ''))


def near(a, b, tol=TOL):
    return a is not None and b is not None and abs(a - b) <= tol


def colour(c, want):
    return c is not None and len(c) == 3 and all(abs(a - b) <= CTOL for a, b in zip(c, want))


def side(n):
    return EXP['L']['recto' if n % 2 else 'verso']


def topic_colours():
    text = (LATEX / 'igm-tokens.sty').read_text(encoding='utf-8')
    return {int(n): [float(v) for v in rgb.split(',')]
            for n, rgb in re.findall(r'\{ igmTopicT(\d) \}\s*\{([^}]*)\}', text)}


class Page:
    """Screen mode: the sheet is the trim, so PDF coordinates are trim coordinates."""

    def __init__(self, doc, number):
        self.raw, self.n, self.L = doc[number - 1], number, side(number)
        self.drawings = self.raw.get_drawings()
        self.images = [i['bbox'] for i in self.raw.get_image_info()]
        self.chars = []
        for s in self.raw.get_texttrace():
            for c in s['chars']:
                self.chars.append((c[2][0], c[2][1], c[3][2], chr(c[0]), s['size'], s['font']))

    def lines(self, keep=lambda c: True):
        """[(baseline, x0, x1, text)] from the characters that 'keep' accepts."""
        rows = []
        for c in sorted(filter(keep, self.chars), key=lambda c: (c[1], c[0])):
            if rows and abs(rows[-1][0] - c[1]) < 0.4:
                rows[-1][1].append(c)
            else:
                rows.append((c[1], [c]))
        out = []
        for base, row in rows:
            row.sort(key=lambda c: c[0])
            out.append((base, row[0][0], max(c[2] for c in row), ''.join(c[3] for c in row).replace(' ', '')))
        return out

    def line(self, key, keep=lambda c: True):
        key = key.replace(' ', '')
        return next((r for r in self.lines(keep) if r[3].startswith(key)), None)

    def fills(self, want):
        return [g for g in self.drawings if g['type'] in ('f', 'fs') and colour(g.get('fill'), want)
                and (g.get('fill_opacity') or 1) > 0.99]

    def dots(self, y, want):
        for g in self.drawings:
            r = g['rect']
            if g['type'] == 's' and colour(g.get('color'), want) and near(r.y0, y) and near(r.y1, y):
                return r.x0, r.x1, len(g['items'])
        return None


def vertices(g):
    pts = []
    for item in g['items']:
        if item[0] == 'l':
            for p in item[1:]:
                if not any(abs(p.x - q[0]) < .05 and abs(p.y - q[1]) < .05 for q in pts):
                    pts.append((p.x, p.y))
        elif item[0] == 're':
            r = item[1]
            pts += [(r.x0, r.y0), (r.x1, r.y0), (r.x1, r.y1), (r.x0, r.y1)]
    return pts


def chamfer(g):
    """(cut along x, cut along y) at the bottom right corner of a filled outline."""
    pts, r = vertices(g), g['rect']
    bottom = max((x for x, y in pts if near(y, r.y1, .05)), default=None)
    rightmost = max((y for x, y in pts if near(x, r.x1, .05)), default=None)
    return (r.x1 - bottom, r.y1 - rightmost) if bottom is not None else (None, None)


def panel_of(page, colours, topic):
    found = [g for g in page.fills(colours[topic]) if g['rect'].width > 200]
    return found[0] if found else None


def syllabus_of(page):
    """Outer box (frame line included) of the syllabus piece on a page, and its fill."""
    s = EXP['syllabus']
    for g in page.fills(s['paper']):
        r, i = g['rect'], s['frame_inset']
        stroke = next(d for d in page.drawings if d['type'] in ('s', 'fs') and colour(d.get('color'), s['accent'])
                      and d['rect'].width > 300 and d['rect'].height > 5)
        return {'g': g, 'stroke': stroke, 'x0': r.x0 - i, 'x1': r.x1 + i, 'r': r}
    return None


def check_panels(doc, colours):
    p = EXP['panel']
    for topic, (page_no, size) in enumerate(zip(EXP['openers'][:8], p['sizes']), start=1):
        page = Page(doc, page_no)
        g = panel_of(page, colours, topic)
        r = g['rect'] if g else None
        check(f'panel {topic}: {size[0]} x {size[1]} at L, 76.5, in the topic colour',
              g and near(r.x0, page.L) and near(r.y0, p['top']) and near(r.width, size[0]) and near(r.height, size[1]),
              r and f'{r.x0:.2f},{r.y0:.2f} {r.width:.2f}x{r.height:.2f}')
        cx, cy = chamfer(g) if g else (None, None)
        check(f'panel {topic}: 8 mm chamfer at the bottom right', near(cx, p['chamfer']) and near(cy, p['chamfer']),
              f'{cx} x {cy}')
    nine = Page(doc, EXP['openers'][8])
    g = panel_of(nine, colours, 9)
    last = max(r[0] for r in nine.lines(lambda c: c[1] < 600))
    check('panel 9 (automatic): width held at 294, height = last baseline - 76.5 + 18.6',
          g and near(g['rect'].width, p['ninth_width']) and near(g['rect'].y1, last + p['auto_bottom']),
          g and f"{g['rect'].width:.2f}, bottom {g['rect'].y1:.2f}, last {last:.2f}")


def check_panel_inside(doc, colours):
    p = EXP['panel']
    page = Page(doc, 2)
    x = page.L + p['text_x']
    wanted = [('TOPIC1', p['label_base']), ('Number', p['title_base']), ('Contents', p['head_base']),
              ('Chapter2', p['list_base']), ('Chapter3', p['list_base'] + p['lead']),
              ('Chapter4', p['list_base'] + 2 * p['lead'])]
    got = [page.line(k) for k, _ in wanted]
    check('panel text: RHY-02 baselines, all at L+11.76',
          all(g and near(g[0], y) and near(g[1], x) for g, (_, y) in zip(got, wanted)),
          ', '.join(f'{g[0]:.2f}' if g else '-' for g in got))
    check('panel: chapter names come from \\chapter, the optional argument overrides',
          got[3] and got[3][3] == 'Chapter2Chapterfromthebookitself(E1.1,E1.3,E1.4)'
          and got[5] and got[5][3] == 'Chapter4Panelnamebyhand(E1.6,E1.13)',
          f'{got[3] and got[3][3]} | {got[5] and got[5][3]}')
    for page_no, rr, count, tag in [(2, p['rule_right'], p['dots_t1'], 'T1'),
                                    (10, p['rule_right_t3'], p['dots_t3'], 'T3')]:
        page = Page(doc, page_no)
        width = p['sizes'][0 if tag == 'T1' else 2][0]
        ok, detail = True, []
        for y in (p['rule1'], p['rule2']):
            d = page.dots(y, [1, 1, 1])
            ok &= bool(d) and near(d[0], page.L + p['text_x'] + 2) and near(d[1], page.L + width - rr - 2) \
                and d[2] == count
            detail.append(str(d and (round(d[0], 2), round(d[1], 2), d[2])))
        check(f'panel rules {tag}: STR-02 ends and {count} dots', ok, ' '.join(detail))


def check_long_panel(doc, colours):
    p = EXP['panel']
    page = Page(doc, EXP['openers'][9])
    panel = panel_of(page, colours, 1)
    x = page.L + p['text_x']
    title = [r for r in page.lines(lambda c: c[4] > 30) if r[0] > p['label_base'] + 5]
    steps = [title[i + 1][0] - title[i][0] for i in range(len(title) - 1)]
    check('long panel: three title lines 38.02 apart', len(title) == 3 and near(title[0][0], p['title_base'])
          and all(near(s, p['title_lead']) for s in steps), f'{len(title)} lines, {steps}')
    rule = title[-1][0] + p['rule_after_title'] if title else 0
    check('long panel: second rule 27 below the last title line', page.dots(rule, [1, 1, 1]) is not None)
    items = [r for r in page.lines(lambda c: 10 < c[4] < 14) if r[0] > rule + 45]
    turned = [r for r in items if not r[3].startswith('Chapter')]
    check('long panel: turned lines hang at 54, every line 16 apart',
          len(items) > 12 and turned and all(near(r[1], x + p['hang']) for r in turned)
          and all(near(items[i + 1][0] - items[i][0], p['lead']) for i in range(len(items) - 1)),
          f'{len(items)} lines, {len(turned)} turned')
    check('long panel: a group of codes is never split',
          all(r[3].count('(') == r[3].count(')') for r in items))
    r = panel['rect'] if panel else None
    check('long panel: width clamped at 391, height = last baseline + 18.6',
          panel and near(r.width, 391) and near(r.y1, items[-1][0] + p['auto_bottom']),
          r and f'{r.width:.2f} bottom {r.y1:.2f} last {items[-1][0]:.2f}')
    check('long panel: no line passes the right margin of the panel',
          panel and all(i[2] <= r.x1 - p['rule_right'] + .5 for i in items))


def check_sequence(doc):
    check(f"{EXP['pages']} pages", doc.page_count == EXP['pages'], str(doc.page_count))
    check('HR-01: every opener starts on an even page',
          all(n % 2 == 0 and any(r[3].startswith('TOPIC') for r in Page(doc, n).lines()) for n in EXP['openers']))
    blank = [n for n in EXP['blank_fillers']
             if not doc[n - 1].get_text().strip() and not doc[n - 1].get_drawings()
             and not doc[n - 1].get_image_info()]
    check('an opener called on an odd page leaves one empty filler page', blank == EXP['blank_fillers'], str(blank))
    check('no filler when the opener already falls on an even page', doc[12].get_text().strip().startswith('13'))
    after = [any(r[3].startswith(('Chapter', 'Warm')) or r[0] < 100 for r in Page(doc, n).lines())
             and n - 2 in EXP['openers'] for n in EXP['chapter_pages']]
    names = ['Chapterfromthebookitself', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine',
             'Longpanelfollows', 'Aftertheoverflow']
    got = [names[i] in doc[n - 1].get_text().replace(' ', '').replace('\n', '')
           for i, n in enumerate(EXP['chapter_pages'])]
    check('HR-02: the first chapter stands on topic page + 2', all(after) and all(got), str(got))
    heads = [n for n in EXP['openers'][:9] if any(r[0] < 60 for r in Page(doc, n).lines())
             or any(r[0] < 60 for r in Page(doc, n + 1).lines())]
    folios = all(any(near(r[0], 667.22, .5) and r[3] == str(m) for r in Page(doc, m).lines())
                 for n in EXP['openers'][:9] for m in (n, n + 1))
    check('CMP-09: no running head, folio on both pages', not heads and folios, str(heads))


def check_photo(doc, colours):
    f = EXP['photo']
    for first, y in [(2, f['y']), (6, f['y']), (10, f['y_t3'])]:
        ok, detail = True, []
        for n, x in [(first, f['verso_x']), (first + 1, f['recto_x'])]:
            boxes = [b for b in Page(doc, n).images if b[2] - b[0] > 800]
            ok &= len(boxes) == 1 and near(boxes[0][0], x) and near(boxes[0][2] - boxes[0][0], f['width']) \
                and near(boxes[0][1], y, .35) and near(boxes[0][3] - boxes[0][1], f['height'])
            detail.append(str([round(v, 2) for v in boxes[0]]) if boxes else '-')
        check(f'CMP-11: photo pages {first}-{first + 1}: one picture, placed for each half', ok, ' '.join(detail))
    verso, recto = f['verso_x'] + f['width'] / 2, f['recto_x'] + f['width'] / 2
    check('CMP-11: the middle of the picture falls on the spine on both pages',
          near(verso, 535.75, .35) and near(recto, 0, .35), f'{verso:.2f} / {recto:.2f}')

    def pixel(n, x, y):
        pix = doc[n - 1].get_pixmap(dpi=72, clip=pymupdf.Rect(x, y, x + 2, y + 2), alpha=False)
        return pix.pixel(0, 0)

    def like(a, b, tol=4):
        return all(abs(i - j) <= tol for i, j in zip(a, b))

    samples = [(pixel(2, 20, 30), (230, 153, 153)), (pixel(3, 500, 300), (153, 166, 230)),
               (pixel(2, 520, 300), (128, 128, 128)), (pixel(3, 12, 300), (128, 128, 128))]
    check('CMP-11: shown at 50 per cent over white, continuous across the spine',
          all(like(a, b) for a, b in samples), str([a for a, _ in samples]))
    full = tuple(round(v * 255) for v in colours[1])
    tab, panel, paper = pixel(2, 62, 680), pixel(2, 62, 300), pixel(3, 440, 636)
    check('the opacity stays with the picture: tab, panel and card are opaque, tab above the photo',
          like(tab, full) and like(panel, full) and like(paper, (255, 255, 255)), f'{tab} {panel} {paper}')


def check_syllabus(doc):
    s = EXP['syllabus']

    def body(c):
        return c[4] > 7

    pieces = {n: syllabus_of(Page(doc, n)) for n in (2, 3, 7, 11)}
    check('syllabus: 420 wide from L on all pieces',
          all(v and near(v['x0'], side(n)) and near(v['x1'], side(n) + EXP['text_width']) for n, v in pieces.items()))

    # first piece, left page
    page, box = Page(doc, 2), pieces[2]
    L, r = page.L, box['r']
    top, bottom = r.y0 - s['frame_inset'], r.y1
    rows = lambda lo, hi: page.lines(lambda c: body(c) and L + lo - 1 <= c[0] < L + hi and top < c[1] < bottom + 1)
    one, two = rows(0, 214), rows(214, 420)
    check('syllabus left piece: foot at 637.16, open (no frame line along the foot)',
          near(bottom, s['verso_bottom']) and len(box['stroke']['items']) == 3, f"{bottom:.2f}, {len(box['stroke']['items'])} strokes")
    head, rest = one[0], one[1:]
    check('syllabus head: 11 below the top at L+4; dotted rule 14.49 below with 207 dots',
          near(head[0], top + s['head']) and near(head[1], L + s['col1'])
          and page.dots(top + s['rule'], s['accent']) is not None
          and page.dots(top + s['rule'], s['accent'])[2] == s['dots'],
          f"{head[0] - top:.2f}, {page.dots(top + s['rule'], s['accent'])}")
    steps = [round(rest[i + 1][0] - rest[i][0], 2) for i in range(len(rest) - 1)]
    want = [10, 10, 14, 10, 10, 12, 14, 10]
    check('syllabus RHY-03: code +10, lines +10, paragraph +12, entry +14',
          near(rest[0][0], top + s['first_code']) and len(steps) == len(want)
          and all(near(a, b) for a, b in zip(steps, want)), f'{rest[0][0] - top:.2f} {steps}')
    check('syllabus columns at L+4 and L+216 start on the same baseline',
          all(near(x[1], L + s['col1']) for x in rest) and all(near(x[1], L + s['col2']) for x in two)
          and near(two[0][0], rest[0][0]))
    check('syllabus left piece: 4.35 under the last baseline', near(bottom - max(rest[-1][0], two[-1][0]), s['pad_broken']),
          f'{bottom - rest[-1][0]:.2f}')

    # continuation and whole boxes
    for n, first, pad, cut_y, opened, tag in [(3, s['cont_first'], s['pad_top'], s['chamfer'], True, 'continuation'),
                                              (7, s['cont_first'], None, s['chamfer_y_t2'], True, 'chamfer-y piece'),
                                              (11, s['head'], s['pad_whole'], s['chamfer'], False, 'whole box')]:
        page, box = Page(doc, n), pieces[n]
        r = box['r']
        top = r.y0 if opened else r.y0 - s['frame_inset']
        bottom = r.y1 + s['frame_inset']
        text = page.lines(lambda c: body(c) and top < c[1] < bottom)
        check(f'syllabus {tag}: outer top at 76.5, first baseline +{first}',
              near(top, s['recto_top']) and near(text[0][0], top + first), f'{top:.2f}, {text[0][0] - top:.2f}')
        cx, cy = chamfer(box['g'])
        check(f'syllabus {tag}: chamfer 12 x {cut_y}', near(cx, s['chamfer']) and near(cy, cut_y), f'{cx:.2f} x {cy:.2f}')
        if pad:
            check(f'syllabus {tag}: {pad} under the last baseline', near(bottom - text[-1][0], pad),
                  f'{bottom - text[-1][0]:.2f}')
        if opened:
            check(f'syllabus {tag}: no head, three-sided frame is open at the top',
                  not any(t[3] == 'Syllabus' for t in text) and len(box['stroke']['items']) == 4,
                  str(len(box['stroke']['items'])))


def card_of(page):
    found = [g for g in page.fills([1, 1, 1]) if near(g['rect'].width, EXP['text_width'], 1)]
    return found[0]['rect'] if found else None


def check_cards(doc):
    c = EXP['card']
    for n, key, value, portrait in [(3, 'bottom', c['bottom_t1'], c['portrait_t1']),
                                    (7, 'bottom', c['bottom_t2'], c['portrait_t2']),
                                    (11, 'top', c['top_t3'], c['portrait_t2'])]:
        page = Page(doc, n)
        r = card_of(page)
        L = page.L
        check(f'card page {n}: L to L+420, {key} at {value}',
              r and near(r.x0, L) and near(r.x1, L + 420) and near(r.y1 if key == 'bottom' else r.y0, value),
              r and f'{r.x0:.2f},{r.y0:.2f} -> {r.x1:.2f},{r.y1:.2f}')
        mono = page.lines(lambda ch: 'Cursor' in ch[5] and ch[4] > 7 and ch[1] > r.y0)
        head, text = mono[0], mono[1:]
        check(f'card page {n}: title +12.87, text +25.87, both at L+2.83',
              near(head[0], r.y0 + c['head']) and near(text[0][0], r.y0 + c['first_body'])
              and near(head[1], L + c['text_x']) and all(near(t[1], L + c['text_x']) for t in text),
              f'{head[0] - r.y0:.2f} {text[0][0] - r.y0:.2f}')
        steps = [text[i + 1][0] - text[i][0] for i in range(len(text) - 1)]
        check(f'card page {n}: lines 10 apart, paragraphs 16',
              all(near(s, c['lead']) or near(s, c['para']) for s in steps) and any(near(s, c['para']) for s in steps),
              str(sorted({round(s, 2) for s in steps})))
        image = next(b for b in page.images if b[2] - b[0] < 200)
        ix = L + 420 - portrait['right'] - portrait['width']
        check(f'card page {n}: portrait {portrait["width"]} x {portrait["height"]} in the top right corner',
              near(image[0], ix) and near(image[2] - image[0], portrait['width'])
              and near(image[1], r.y0 + portrait['top']) and near(image[3] - image[1], portrait['height']),
              str([round(v, 2) for v in image]))
        cap = page.lines(lambda ch: 'Italic' in ch[5] and 'Cursor' not in ch[5] and 'Termes' not in ch[5]
                         and ch[1] > r.y0)
        check(f'card page {n}: caption 13.4 under the picture, level with its left edge, leading 11',
              len(cap) == 2 and near(cap[0][0], image[3] + c['caption']) and near(cap[0][1], image[0])
              and near(cap[1][0] - cap[0][0], c['caption_lead']),
              str([(round(x[0] - image[3], 2), round(x[1] - image[0], 2)) for x in cap]))
        limit = image[0] - c['wrap_gap'] + .3
        beside = [t for t in text if t[0] < cap[-1][0] + c['lead']]
        below = [t for t in text if t[0] >= cap[-1][0] + c['lead']]
        check(f'card page {n}: lines beside picture and caption keep clear of them',
              beside and all(t[2] <= limit for t in beside), f'{len(beside)} lines, widest {max(t[2] for t in beside):.2f} <= {limit:.2f}')
        if n == 11:
            check('card page 11: lines below the caption use the full width',
                  below and max(t[2] for t in below) > limit and all(t[2] <= L + 420 - c['text_x'] + .3 for t in below),
                  f'{len(below)} lines, widest {max((t[2] for t in below), default=0):.2f}')
        check(f'card page {n}: height follows text or caption, 6.77 below the lower one',
              near(r.y1 - max(text[-1][0], cap[-1][0]), c['pad']), f'{r.y1 - max(text[-1][0], cap[-1][0]):.2f}')
    page = Page(doc, 15)
    image = next(b for b in page.images if b[2] - b[0] < 200)
    limit = image[0] - c['wrap_gap'] + .3
    text = page.lines(lambda ch: 'Cursor' in ch[5] and ch[4] > 7 and ch[4] < 12)
    n = c['narrow_by_hand']
    check("card 'narrow=3': three narrow lines, then the full width",
          all(t[2] <= limit for t in text[:n]) and any(t[2] > limit for t in text[n:]),
          str([round(t[2], 1) for t in text[:6]]))
    plain = Page(doc, 19)
    text = plain.lines(lambda ch: 'Cursor' in ch[5] and ch[4] < 12)
    check('card without a portrait: full width from the first line', max(t[2] for t in text[:2]) > 330
          and not plain.images, f'{max(t[2] for t in text[:2]):.2f}')


def check_math(doc):
    left, right = Page(doc, 2), Page(doc, 3)
    line = left.line('sdashortone', lambda c: c[4] > 7)
    sup = [c for c in left.chars if c[4] < 7 and line and abs(c[1] - line[0]) < 5 and c[1] < line[0] - 1]
    text_sup = [c for c in sup if c[3] == '2']
    check('MATH-04 in the syllabus: text superscript 5.7 (times the face fit), raised 2.75',
          text_sup and near(text_sup[0][4], 5.7 * 1.0884, .1) and near(line[0] - text_sup[0][1], 2.75),
          str([(c[3], round(c[4], 2), round(line[0] - c[1], 2)) for c in sup]))
    card = [c for c in right.chars if 'Cursor' in c[5] and near(c[4], 5.7, .05) and c[3] == '2']
    # the line the superscript belongs to is the first one below it, however the card breaks
    under = [r for r in right.lines(lambda c: c[4] > 7 and 'Cursor' in c[5]) if card and r[0] > card[0][1]]
    base = under[0] if under else None
    check('MATH-04 in the card: Courier superscript 5.7, raised 2.75',
          card and base and near(base[0] - card[0][1], 2.75), card and base and f'{base[0] - card[0][1]:.2f}')
    power = [c for c in left.chars if c[3] in 'n𝑛' and c[4] < 7]
    check('MATH-04 in a formula: script size 5.7, raised 2.8',
          power and near(power[0][4], 5.7, .05) and near(line[0] - power[0][1], 2.8),
          str([(round(c[4], 2), round(line[0] - c[1], 2)) for c in power]))
    letters = [c for c in right.chars if c[3] in 'AB𝐴𝐵' and 'Termes' in c[5] and 'Italic' in c[5]]
    plus = [c for c in right.chars if c[3] == '+' and 'Math' in c[5]]
    check('MATH-05: card variables in the italic serif, operators from the maths font',
          len(letters) >= 2 and plus, f'{len(letters)} letters, {len(plus)} operators')


def check_figures(doc):
    f = EXP['figures']
    page = Page(doc, 37)
    L = page.L
    pics = sorted(page.images, key=lambda b: b[1])
    check('three margin pictures from files, one placeholder for the missing file', len(pics) == 3, str(len(pics)))
    a, b, h = pics
    first = page.line('mf-1', lambda c: c[0] > L + 100)
    check('CMP-27: right edge at L+96, top 6.62 above the first baseline, 96 wide',
          near(a[2], L + f['margin_right']) and near(a[2] - a[0], 96) and near(first[0] - a[1], f['margin_rise'])
          and near(a[3] - a[1], 72), f'{[round(v, 2) for v in a]} base {first[0]:.2f}')
    check('CMP-27: the figure takes no room: text starts where a chapter text starts', near(first[0], 135.06),
          f'{first[0]:.2f}')
    second = page.line('mf-2', lambda c: c[0] > L + 100)
    check('CMP-27: x=-16.1 reaches left of the text frame, 104.9 wide',
          near(b[0], L + f['wide']['x']) and near(b[2] - b[0], f['wide']['width'])
          and near(second[0] - b[1], f['margin_rise']), str([round(v, 2) for v in b]))
    heading = page.line('se-1', lambda c: c[4] > 14)
    k = f['heading']
    check('CMP-27 beside a heading: same alignment, shift=3 moves it down',
          near(h[2], L + f['margin_right']) and near(h[2] - h[0], k['width']) and near(h[3] - h[1], k['height'])
          and near(h[1], heading[0] - f['margin_rise'] + k['shift']), f'{[round(v, 2) for v in h]} base {heading[0]:.2f}')
    missing = page.line('mf-4', lambda c: c[0] > L + 100)
    stub = [d['rect'] for d in page.drawings if near(d['rect'].width, 60, .6) and near(d['rect'].height, 40, .6)]
    check('missing file: a 60 x 40 frame in the same place',
          stub and near(stub[0].x1, L + f['margin_right']) and near(stub[0].y0, missing[0] - f['margin_rise']),
          stub and str([round(v, 2) for v in stub[0]]))

    page = Page(doc, 38)
    L = page.L
    pics = sorted(page.images, key=lambda b: (round(b[1]), b[0]))
    pitch = (f['grid_width'] + f['gutter']) / 2
    xs = [L + f['grid_origin'] + f['label_gap'] + k * pitch for k in (0, 1, 0, 1)]
    heights = [f['cell_h'], f['cell_h'], f['cell_h'], f['fourth_h']]
    check('CMP-28: two columns of the parts grid, picture beside the letter',
          len(pics) == 4 and all(near(p[0], x) and near(p[2] - p[0], f['cell_w']) and near(p[3] - p[1], hh)
                                 for p, x, hh in zip(pics, xs, heights)),
          str([(round(p[0], 2), round(p[3] - p[1], 2)) for p in pics]))
    letters = [next(c for c in page.chars if c[3] == k and 'Bold' in c[5] and near(c[0], x - f['label_gap']))
               for k, x in zip('abcd', xs)]
    check('CMP-28: letters a-d top left, picture top 6.62 above their baseline',
          all(near(l[1] - p[1], f['margin_rise']) for l, p in zip(letters, pics)),
          str([round(l[1] - p[1], 2) for l, p in zip(letters, pics)]))
    keys = ['fa-1', 'fb-1', 'fc-1', 'fd-1']
    caps = [page.line(k, lambda c, x=x: x - 1 < c[0] < x + 130) for k, x in zip(keys, xs)]
    check('CMP-28: caption under its picture, level with its left edge',
          all(c and near(c[1], p[0]) and near(c[0] - p[3], f['caption_gap']) for c, p in zip(caps, pics)),
          str([c and round(c[0] - p[3], 2) for c, p in zip(caps, pics)]))
    wrapped = page.lines(lambda c: xs[1] - 1 < c[0] and caps[1][0] - 1 < c[1] < pics[3][1])
    deepest = max(r[0] for r in wrapped)
    gap = letters[2][1] - deepest
    question = page.line('2qb-1') or next(r for r in page.lines() if 'qb-1' in r[3])
    check('CMP-28: the next row clears the deepest caption; the next question follows below',
          len(wrapped) >= 3 and f['row_gap'] < gap < f['row_gap'] + 12 and question[0] > caps[3][0] + 8,
          f'{len(wrapped)} caption lines, gap {gap:.2f}, next question {question[0]:.2f}')


def check_overflow(doc, colours, log):
    amounts = {}
    flat = re.sub(r'\n\(igm-opener\)\s+', ' ', log)
    for text, value in re.findall(r'igm-opener Warning: (Topic .+?) by (-?[\d.]+)bp', flat):
        amounts[text] = float(value)
    check('overflow warnings: exactly the four expected, each naming the piece',
          sorted(amounts) == sorted(EXP['overflow']), str(sorted(amounts)))
    inset = EXP['syllabus']['frame_inset']
    page = Page(doc, 40)
    panel = panel_of(page, colours, 1)['rect']
    top = syllabus_of(page)['r'].y0 - inset
    check('overflow amount: panel and left piece, as measured in the PDF',
          near(amounts.get(EXP['overflow'][0]), panel.y1 - top), f'{panel.y1 - top:.2f}')
    page = Page(doc, 45)
    syl = syllabus_of(page)['r'].y1 + inset
    card = card_of(page)
    want = [syl - EXP['limit'], EXP['syllabus']['recto_top'] - card.y0, syl - card.y0]
    check('overflow amounts: foot limit, card above the text, piece on card, as measured in the PDF',
          all(near(amounts.get(k), v) for k, v in zip(EXP['overflow'][1:], want)), str([round(v, 2) for v in want]))


def check_draft(doc):
    code, log = latexmk('test-m5-draft', '\\PassOptionsToClass{draft}{igcsebook}\n\\input{test-m5-opener.tex}\n')
    check('draft build', code == 0, f'exit {code}')
    if code:
        return
    draft = pymupdf.open(BUILD / 'test-m5-draft.pdf')
    check('draft: same number of pages, no picture is included',
          draft.page_count == doc.page_count and not any(p.get_image_info() for p in draft))
    moved = []
    for n in range(1, doc.page_count + 1):
        a = [(round(c[0], 1), round(c[1], 1), c[3]) for c in Page(doc, n).chars]
        b = [(round(c[0], 1), round(c[1], 1), c[3]) for c in Page(draft, n).chars]
        if sorted(a) != sorted(b):
            moved.append(n)
    check('draft: not one character moves', not moved, str(moved[:8]))
    faint = sum(1 for p in draft for g in p.get_drawings()
                if g['type'] == 'f' and (g.get('fill_opacity') or 1) < 0.1)
    check('draft: no shadows', faint == 0, str(faint))


def main():
    for old in BUILD.glob(JOB + '.*'):
        old.unlink()
    code, log = latexmk(JOB)
    check('screen build (from a clean start: chapter names settle by themselves)', code == 0, f'exit {code}')
    if code:
        return finish()
    report = check_log.analyse(log, EXP['log_allow'])
    bad = {k: v for k, v in report.items() if k != 'allowed' and v}
    check('log: no errors, missing characters, overfull boxes or unexpected warnings', not bad,
          json.dumps(bad)[:600] if bad else '')
    doc = pymupdf.open(BUILD / (JOB + '.pdf'))
    colours = topic_colours()
    for step in (lambda: check_sequence(doc), lambda: check_panels(doc, colours),
                 lambda: check_panel_inside(doc, colours), lambda: check_long_panel(doc, colours),
                 lambda: check_photo(doc, colours), lambda: check_syllabus(doc), lambda: check_cards(doc),
                 lambda: check_math(doc), lambda: check_figures(doc), lambda: check_overflow(doc, colours, log),
                 lambda: check_draft(doc)):
        step()
    lint = subprocess.run([sys.executable, str(LATEX / 'tools' / 'lint_ssot.py'), str(LATEX)],
                          capture_output=True, text=True)
    check('SSOT lint', lint.returncode == 0, lint.stdout.strip().splitlines()[-1])
    sizes = {n: len((LATEX / n).read_text(encoding='utf-8').splitlines()) for n in sorted(p.name for p in LATEX.glob('igm-opener*.sty')) + ['igm-figures.sty']}
    over = {p.name: len(p.read_text(encoding='utf-8').splitlines()) for p in LATEX.glob('*.sty')}
    check('every module has at most 350 lines', all(v <= 350 for v in over.values()),
          str(sizes) + ' over: ' + str({k: v for k, v in over.items() if v > 350}))
    control = [p.name for p in list(LATEX.glob('igm-*')) + [TESTS / (JOB + '.tex')]
               if re.search(r'[\x00-\x08\x0b-\x1f]', p.read_text(encoding='utf-8'))]
    check('no stray control characters in the sources', not control, str(control))
    return finish()


def finish():
    passed = sum(ok for _, ok in results)
    print(f'\n{passed}/{len(results)} checks passed')
    return 0 if passed == len(results) else 1


if __name__ == '__main__':
    sys.exit(main())

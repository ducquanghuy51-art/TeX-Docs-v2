#!/usr/bin/env python3
"""Page furniture of a PDF page as named numbers, and the comparison of two pages.

Only positions, sizes and colours are read: no string of the reference is kept, except the
figures of a folio, whose position is what is measured. Used by run_m7.py for the replica
pages. The reference book is opened read only.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'tools'))
import extract_geometry as geom  # noqa: E402

WHITE, BLACK = [1, 1, 1], [0, 0, 0]
PAPER = [1, 0.991, 0.882]        # COL-05
NEUTRAL = [0.434, 0.441, 0.438]  # COL-03


def same(c, want, tol=0.004):
    return c is not None and len(c) == 3 and all(abs(a - b) <= tol for a, b in zip(c, want))


def union(boxes):
    return [min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)]


def segments(strokes):
    """vertical strokes of one colour that touch or overlap are one segment"""
    out = []
    for colour in sorted({tuple(s['stroke']) for s in strokes}):
        boxes = sorted((s['bbox'] for s in strokes if tuple(s['stroke']) == colour), key=lambda b: b[1])
        for b in boxes:
            if out and out[-1][0] == colour and b[1] <= out[-1][2] + 1:
                out[-1][2] = max(out[-1][2], b[3])
            else:
                out.append([colour, b[1], b[3], b[0]])
    return sorted(out, key=lambda s: s[1])


def furniture(page, number):
    g = geom.extract_page(page, number)
    found = {}
    filled = [d for d in g['drawings'] if d['type'] in ('f', 'fs') and d['fill'] is not None]
    stroked = [d for d in g['drawings'] if d['type'] in ('s', 'fs') and d['stroke'] is not None]

    def wide(d):
        return d['bbox'][2] - d['bbox'][0]

    tab = [d for d in filled if 655 < d['bbox'][1] < 660 and 15 < wide(d) < 25]
    if tab:
        found['tab'] = tab[0]['bbox'][:3]
        found['tab colour'] = tab[0]['fill']
    folio = [t for t in g['texts'] if 664 < t['baseline'] < 670 and t['text'].strip().isdigit()]
    if folio:
        found['folio'] = [(folio[0]['x0'] + folio[0]['x1']) / 2, folio[0]['baseline']]
    rule = [d['bbox'] for d in stroked if abs((d['width'] or 0) - 2) < .05 and 50 < d['bbox'][1] < 55
            and d['bbox'][3] - d['bbox'][1] < .1]
    if rule:
        found['head rule'] = union(rule)[:3]
    # an index page has no running head: text up there is the first line of a column
    index_page = any(same(d['fill'], NEUTRAL) and abs(d['bbox'][1] - 36.52) < 1 for d in filled)
    head = [t for t in g['texts'] if 40 < t['baseline'] < 47 and t['size'] < 12]
    if index_page:
        found.pop('head base', None)
        if head:
            found['column top'] = [min(t['baseline'] for t in head)]
    elif head:
        recto = number % 2
        found['head base'] = [head[0]['baseline']]
        found['head edge'] = [max(t['x1'] for t in head)] if recto else [min(t['x0'] for t in head if t['text'].strip())]
    margin = [d for d in stroked if abs((d['width'] or 0) - 4) < .05 and d['bbox'][2] - d['bbox'][0] < .1
              and d['bbox'][3] - d['bbox'][1] > 0]
    if margin:
        found['margin segments'] = segments(margin)
    block = [d for d in filled if abs(d['bbox'][3] - 118.11) < .5 and not same(d['fill'], BLACK) and wide(d) > 100]
    if block:
        found['chapter block'] = block[0]['bbox']
        found['chapter block colour'] = block[0]['fill']
    # the centre of the figures and the origin of the rotated word do not depend on how wide
    # or tall the substitute glyphs are; the tab that precedes the figures in the book is left out
    ox, oy = g['trim_origin']['x'], g['trim_origin']['y']
    big, turned = [], []
    for span in page.get_texttrace():
        for ch in span['chars']:
            if span['size'] > 50 and chr(ch[0]).isdigit():
                big.append((ch[2][0] - ox, ch[3][2] - ox, ch[2][1] - oy))
            elif abs(span['dir'][1]) > .9 and 9 < span['size'] < 11:
                turned.append((ch[2][0] - ox, ch[2][1] - oy))
    if big:
        found['chapter number'] = [(min(b[0] for b in big) + max(b[1] for b in big)) / 2, big[0][2]]
    title = [t for t in g['texts'] if 25 < t['size'] < 29 and 50 < t['baseline'] < 100]
    if title and block:
        first = {}
        for t in title:
            first[t['baseline']] = min(first.get(t['baseline'], 999), t['x0'])
        found['chapter title'] = [v for base in sorted(first) for v in (first[base], base)]
    panel = [d for d in filled if abs(d['bbox'][1] - 76.5) < .5 and wide(d) > 200
             and not same(d['fill'], PAPER) and not same(d['fill'], BLACK) and not same(d['fill'], WHITE)]
    if panel:
        found['panel'] = panel[0]['bbox']
        found['panel colour'] = panel[0]['fill']
        white = [d['bbox'] for d in stroked if same(d['stroke'], WHITE) and abs((d['width'] or 0) - 4) < .05
                 and d['bbox'][3] - d['bbox'][1] < .1]
        for i, y in enumerate(sorted({round(b[1]) for b in white})):
            found[f'panel rule {i + 1}'] = union([b for b in white if round(b[1]) == y])[:3]
        words = [t for t in g['texts'] if t['colour'] == '#FFFFFF' and t['size'] > 16]
        bases = sorted({round(t['baseline'], 2) for t in words if t['baseline'] < panel[0]['bbox'][3]})
        found['panel baselines'] = bases
        found['panel text x'] = [min(t['x0'] for t in words)] if words else []
    paper = [d['bbox'] for d in filled if same(d['fill'], PAPER) and wide(d) > 300]
    if paper:
        found['syllabus box'] = union(paper)
    card = [d['bbox'] for d in filled if same(d['fill'], WHITE) and 415 < wide(d) < 425
            and d['bbox'][1] > 200 and d['bbox'][3] - d['bbox'][1] > 100]
    if card:
        found['card'] = card[0]
    photo = [i['bbox'] for i in g['images'] if i['bbox'][2] - i['bbox'][0] > 400]
    if photo:
        found['photo'] = union(photo)
    side = [d for d in filled if same(d['fill'], NEUTRAL) and abs(d['bbox'][1] - 36.52) < 1]
    if side:
        found['side block'] = side[0]['bbox']
    srule = [d['bbox'] for d in stroked if same(d['stroke'], NEUTRAL) and abs((d['width'] or 0) - 2) < .05
             and d['bbox'][2] - d['bbox'][0] < .1]
    if srule:
        found['side rule'] = union(srule)
    if turned:
        found['side label'] = list(turned[0])
    return found


def anchored(key, value, folio):
    """The part of an item that is set by the class. Heights that follow the amount of text,
    and the inner edge of a photograph half, are left out."""
    verso = folio % 2 == 0
    if key == 'syllabus box':      # a piece at the foot (left page) or at the head (right page)
        return [value[0], value[2], value[3]] if verso else [value[0], value[1], value[2]]
    if key == 'card':
        return [value[0], value[2], value[3]]
    if key == 'photo':             # one picture per spread in the build, halves in the book
        return [value[0] if verso else value[2], value[1], value[3]]
    return value


def compare(ref, built, folio):
    """{item: (largest difference or None if it cannot be compared, reference, built)}.
    The margin rule is compared apart: colours in order, number of segments, x and ends."""
    out = {}
    for key in sorted(set(ref) | set(built)):
        if key == 'margin segments':
            a, b = ref.get(key, []), built.get(key, [])
            colours = [s[0] for s in a] == [s[0] for s in b] or                 (len(a) == len(b) and all(same(list(x[0]), list(y[0])) for x, y in zip(a, b)))
            out['margin colours and count'] = (0.0 if colours else None, a, b)
            if a and b:
                out['margin x'] = (max(abs(x[3] - y[3]) for x in a for y in b), [a[0][3]], [b[0][3]])
                out['margin ends'] = (max(abs(a[0][1] - b[0][1]), abs(a[-1][2] - b[-1][2])),
                                      [a[0][1], a[-1][2]], [b[0][1], b[-1][2]])
            continue
        a, b = ref.get(key), built.get(key)
        if a is None or b is None:
            out[key] = (None, a, b)
            continue
        a, b = anchored(key, a, folio), anchored(key, b, folio)
        if len(a) != len(b):
            out[key] = (None, a, b)
        else:
            out[key] = (max((abs(x - y) for x, y in zip(a, b)), default=0.0), a, b)
    return out

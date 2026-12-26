#!/usr/bin/env python3
"""Export text baselines, vector drawings, colours and images of a PDF as JSON.

All coordinates are in bp from the TRIM top-left corner, y downwards.
The trim origin is taken, in this order, from: crop marks (0.25 bp lines running
past the page), a TrimBox different from the MediaBox, otherwise the page box.
Usage: extract_geometry.py FILE.pdf [--pages 1,3-5] [-o out.json]
JSON layout (schema 1, part of the M1 interface snapshot):
  {schema, file, pages:[{page, size, trim_origin:{x,y,source},
     texts:[{text,font,size,colour,x0,x1,baseline,dir}],
     drawings:[{type,bbox,fill,stroke,width,dash,cap,fill_opacity,points,dots}],
     images:[{bbox,pixels,colourspace}]}]}
"""
import argparse
import json
import sys

import pymupdf

SCHEMA = 1


def colour(c):
    return None if c is None else [round(v, 4) for v in c]


def trim_origin(page, drawings):
    for g in drawings:
        if g.get('width') and abs(g['width'] - 0.25) < 0.01 and g['rect'].width > page.rect.width:
            hs = [i[1].y for i in g['items'] if i[0] == 'l' and abs(i[1].y - i[2].y) < 0.01]
            vs = [i[1].x for i in g['items'] if i[0] == 'l' and abs(i[1].x - i[2].x) < 0.01]
            if hs and vs:
                return min(vs), min(hs), 'cropmarks'
    trim, media = page.trimbox, page.mediabox
    if any(abs(a - b) > 0.01 for a, b in zip(trim, media)):
        return trim.x0 - page.cropbox.x0, trim.y0 - page.cropbox.y0, 'trimbox'
    return 0.0, 0.0, 'page'


def drawing_record(g, ox, oy):
    r = g['rect']
    points, dots = [], []
    for item in g['items']:
        if item[0] == 're':
            q = item[1]
            seq = [(q.x0, q.y0), (q.x1, q.y0), (q.x1, q.y1), (q.x0, q.y1)]
        else:
            seq = [(p.x, p.y) for p in item[1:] if hasattr(p, 'x')]
        pts = [[round(x - ox, 3), round(y - oy, 3)] for x, y in seq]
        if item[0] == 'l' and abs(seq[0][0] - seq[1][0]) < 1e-3 and abs(seq[0][1] - seq[1][1]) < 1e-3:
            dots.append(pts[0])
        points.append([item[0]] + pts)
    return {
        'type': g['type'],
        'bbox': [round(r.x0 - ox, 3), round(r.y0 - oy, 3), round(r.x1 - ox, 3), round(r.y1 - oy, 3)],
        'fill': colour(g.get('fill')), 'stroke': colour(g.get('color')),
        'width': None if g.get('width') is None else round(g['width'], 3),
        'dash': g.get('dashes'), 'cap': g.get('lineCap'),
        'fill_opacity': None if g.get('fill_opacity') is None else round(g['fill_opacity'], 5),
        'points': points, 'dots': dots,
    }


def extract_page(page, number):
    drawings = page.get_drawings()
    ox, oy, source = trim_origin(page, drawings)
    texts = []
    for block in page.get_text('dict')['blocks']:
        for line in block.get('lines', []):
            for span in line['spans']:
                if not span['text'].strip():
                    continue
                x0, _, x1, _ = span['bbox']
                texts.append({
                    'text': span['text'], 'font': span['font'].split('+')[-1], 'size': round(span['size'], 3),
                    'colour': '#%06X' % span['color'], 'x0': round(x0 - ox, 3), 'x1': round(x1 - ox, 3),
                    'baseline': round(span['origin'][1] - oy, 3), 'dir': [round(v, 3) for v in line['dir']],
                })
    images = [{'bbox': [round(i['bbox'][0] - ox, 3), round(i['bbox'][1] - oy, 3),
                        round(i['bbox'][2] - ox, 3), round(i['bbox'][3] - oy, 3)],
               'pixels': [i['width'], i['height']], 'colourspace': i['cs-name']} for i in page.get_image_info()]
    return {'page': number, 'size': [round(page.rect.width, 3), round(page.rect.height, 3)],
            'trim_origin': {'x': round(ox, 3), 'y': round(oy, 3), 'source': source},
            'texts': texts, 'drawings': [drawing_record(g, ox, oy) for g in drawings], 'images': images}


def parse_pages(spec, count):
    if not spec:
        return list(range(1, count + 1))
    out = []
    for part in spec.split(','):
        a, _, b = part.partition('-')
        out += range(int(a), int(b or a) + 1)
    return [p for p in out if 1 <= p <= count]


def extract(path, pages=None):
    doc = pymupdf.open(path)
    return {'schema': SCHEMA, 'file': str(path),
            'pages': [extract_page(doc[n - 1], n) for n in parse_pages(pages, len(doc))]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf')
    parser.add_argument('--pages')
    parser.add_argument('-o', '--output')
    args = parser.parse_args()
    data = json.dumps(extract(args.pdf, args.pages), ensure_ascii=False)
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as handle:
            handle.write(data)
    else:
        sys.stdout.write(data)
    return 0


if __name__ == '__main__':
    sys.exit(main())

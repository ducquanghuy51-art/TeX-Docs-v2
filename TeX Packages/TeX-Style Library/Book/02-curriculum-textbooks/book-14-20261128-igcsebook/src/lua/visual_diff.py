#!/usr/bin/env python3
"""Compare a built PDF with a reference PDF, aligned on their trim origins.

Text: every reference string is matched to the nearest identical built string;
baseline and left-edge deviations are reported. Drawings: matched by type and
colour to the nearest bounding box. Optionally writes overlay PNGs in which the
reference is red, the build is cyan, and coinciding ink is dark.
Usage: visual_diff.py REF.pdf BUILT.pdf --pages 4:1,5:2 [--tol 0.25] [--overlay DIR]
Exit status 1 when a matched item exceeds the tolerance or a reference item has no match.
Reference files are read only; nothing is extracted from them into the project.
"""
import argparse
import os
import pathlib
import sys

import pymupdf

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import extract_geometry as geom  # noqa: E402

TRIM = (535.748, 697.323)  # GEO-01, 189 x 246 mm in bp (tool default, overridable)


def nearest(item, pool, key):
    best = None
    for i, other in enumerate(pool):
        d = key(item, other)
        if d is not None and (best is None or d < best[0]):
            best = (d, i)
    return best


def compare_page(ref, built, tol, draw_tol):
    result = {'text_matched': 0, 'text_unmatched': [], 'text_over': [], 'draw_matched': 0,
              'draw_unmatched': 0, 'draw_over': [], 'max_text': 0.0, 'max_draw': 0.0}
    pool = list(built['texts'])
    for t in ref['texts']:
        hit = nearest(t, pool, lambda a, b: abs(a['baseline'] - b['baseline']) + abs(a['x0'] - b['x0'])
                      if a['text'].strip() == b['text'].strip() else None)
        if hit is None:
            result['text_unmatched'].append(t['text'])
            continue
        other = pool.pop(hit[1])
        dev = max(abs(t['baseline'] - other['baseline']), abs(t['x0'] - other['x0']))
        result['text_matched'] += 1
        result['max_text'] = max(result['max_text'], dev)
        if dev > tol:
            result['text_over'].append((t['text'][:40], round(dev, 3)))
    pool = list(built['drawings'])
    for g in ref['drawings']:
        hit = nearest(g, pool, lambda a, b: max(abs(p - q) for p, q in zip(a['bbox'], b['bbox']))
                      if (a['type'], a['fill'], a['stroke']) == (b['type'], b['fill'], b['stroke']) else None)
        if hit is None:
            result['draw_unmatched'] += 1
            continue
        pool.pop(hit[1])
        result['draw_matched'] += 1
        result['max_draw'] = max(result['max_draw'], hit[0])
        if hit[0] > draw_tol:
            result['draw_over'].append((g['type'], g['bbox'], round(hit[0], 3)))
    return result


def overlay(ref_doc, ref_geo, built_doc, built_geo, path, dpi, trim):
    from PIL import Image
    layers = []
    for doc, g in ((ref_doc, ref_geo), (built_doc, built_geo)):
        ox, oy = g['trim_origin']['x'], g['trim_origin']['y']
        clip = pymupdf.Rect(ox, oy, ox + trim[0], oy + trim[1])
        pix = doc[g['page'] - 1].get_pixmap(dpi=dpi, clip=clip, colorspace=pymupdf.csGRAY)
        layers.append(Image.frombytes('L', (pix.width, pix.height), pix.samples))
    size = (min(i.width for i in layers), min(i.height for i in layers))
    a, b = (i.crop((0, 0) + size) for i in layers)
    Image.merge('RGB', (b, a, a)).save(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reference')
    parser.add_argument('built')
    parser.add_argument('--pages', default='1:1', help='ref:built pairs, comma separated')
    parser.add_argument('--tol', type=float, default=0.25)
    parser.add_argument('--draw-tol', type=float, default=0.3)
    parser.add_argument('--overlay')
    parser.add_argument('--dpi', type=int, default=300)
    parser.add_argument('--trim', type=float, nargs=2, default=TRIM)
    args = parser.parse_args()
    ref_doc, built_doc = pymupdf.open(args.reference), pymupdf.open(args.built)
    bad = False
    for pair in args.pages.split(','):
        r, _, b = pair.partition(':')
        ref_geo = geom.extract_page(ref_doc[int(r) - 1], int(r))
        built_geo = geom.extract_page(built_doc[int(b or r) - 1], int(b or r))
        res = compare_page(ref_geo, built_geo, args.tol, args.draw_tol)
        over = res['text_over'] or res['draw_over'] or res['text_unmatched'] or res['draw_unmatched']
        bad = bad or bool(over)
        print(f"page {r} vs {b or r}: text matched {res['text_matched']}, unmatched {len(res['text_unmatched'])}, "
              f"over tolerance {len(res['text_over'])}, max {res['max_text']:.3f} | drawings matched "
              f"{res['draw_matched']}, unmatched {res['draw_unmatched']}, over {len(res['draw_over'])}, "
              f"max {res['max_draw']:.3f}")
        for item in (res['text_over'] + res['draw_over'])[:10]:
            print('    over:', item)
        if args.overlay:
            os.makedirs(args.overlay, exist_ok=True)
            out = os.path.join(args.overlay, f'overlay_{r}_{b or r}.png')
            overlay(ref_doc, ref_geo, built_doc, built_geo, out, args.dpi, args.trim)
            print('    overlay:', out)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())

"""Compare rendered B6 fixtures against the immutable B5 outputs."""
from pathlib import Path
import json
import pymupdf as fitz
import numpy as np

out = Path(__file__).resolve().parent
repo = out.parents[1]
results = {}
for name in ['components', 'pagination', 'typography', 'sample']:
    old = (out/'before.pdf') if name == 'sample' else repo/f'validation/B5-2026-11-05/{name}/{name}.pdf'
    new = repo/'sample.pdf' if name == 'sample' else out/f'{name}/{name}.pdf'
    a,b = fitz.open(old),fitz.open(new)
    pages=[]
    for x,y in zip(a,b):
        wx,wy=x.get_text('words'),y.get_text('words')
        same_words=len(wx)==len(wy) and all(u[4:]==v[4:] for u,v in zip(wx,wy))
        delta=max((abs(u[j]-v[j]) for u,v in zip(wx,wy) for j in range(4)),default=0)
        px,py=x.get_pixmap(dpi=120),y.get_pixmap(dpi=120)
        changed=int(np.count_nonzero(np.any(np.frombuffer(px.samples,dtype=np.uint8).reshape(-1,3)!=np.frombuffer(py.samples,dtype=np.uint8).reshape(-1,3),axis=1)))
        pages.append({'same_words_and_order':same_words,'max_coordinate_delta_pt':delta,
                      'changed_pixels_120dpi':changed,'page_size':x.rect == y.rect,
                      'within_rounding_tolerance':same_words and delta<0.002 and changed<=40 and x.rect==y.rect})
    results[name]={'before_pages':len(a),'after_pages':len(b),'pages':pages,
                   'equal':len(a)==len(b) and all(p['within_rounding_tolerance'] for p in pages)}
    if name=='sample':
        for n in [1,4,8,9]:
            b[n].get_pixmap(dpi=120).save(out/f'sample-page-{n+1:02}.png')
(out/'comparison-to-B5.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps({k:{'pages':v['after_pages'],'equal':v['equal']} for k,v in results.items()},indent=2))
assert all(v['equal'] for v in results.values())

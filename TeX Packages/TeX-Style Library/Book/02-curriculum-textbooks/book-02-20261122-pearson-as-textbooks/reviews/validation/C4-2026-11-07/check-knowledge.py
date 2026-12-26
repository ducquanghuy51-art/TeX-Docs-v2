"""Check actual C3 PDF text, split content, shared fill, and render for review."""
from pathlib import Path
import json,re
import pymupdf as pdf

out=Path(__file__).resolve().parent
repo=out.parents[1]
doc=pdf.open(out/'knowledge/knowledge.pdf')
text='\n'.join(p.get_text() for p in doc)
for mark in ['K01:','K02:','K03:','K04:','K05:','KEND:']:
    assert text.count(mark)==1,(mark,text.count(mark))
items=[int(n) for n in re.findall(r'KLONG-(\d+)',text)]
assert items==list(range(1,33)),items
long_pages=[i+1 for i,p in enumerate(doc) if 'KLONG-' in p.get_text()]
assert len(long_pages)>1
expected=[237/255,245/255,247/255]
fills=[]
for path in doc[0].get_drawings():
    fill=path.get('fill')
    if fill and len(fill)==3 and max(abs(a-b) for a,b in zip(fill,expected))<0.001:
        fills.append(list(path['rect']))
assert len(fills)>=3,fills
sample=pdf.open(repo/'sample.pdf')
before=pdf.open(out/'before.pdf')
inventory={name:len(pdf.open(out/f'{name}/{name}.pdf')) for name in
           ['components','pagination','typography','section-headings','labels','knowledge']}
for n in [0,1,len(doc)-1]:
    doc[n].get_pixmap(dpi=120).save(out/f'knowledge-page-{n+1:02}.png')
doc[0].get_pixmap(dpi=144,colorspace=pdf.csGRAY).save(out/'knowledge-gray.png')
sample[1].get_pixmap(dpi=144).save(out/'sample-page-02.png')
sample[1].get_pixmap(dpi=144,colorspace=pdf.csGRAY).save(out/'sample-page-02-gray.png')
before[1].get_pixmap(dpi=144).save(out/'sample-before-page-02.png')
report={'pages':inventory,'sample_before_pages':len(before),'sample_after_pages':len(sample),
        'all_markers_once':True,'long_items_in_order':items,'long_panel_pages':long_pages,
        'first_page_knowledge_fill_rects':fills,'shared_fill_RGB':expected}
(out/'knowledge-checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))

"""Verify the rendered heading columns and the intentional page-edge cases."""
from pathlib import Path
import json
import pymupdf as pdf

out=Path(__file__).resolve().parent
repo=out.parents[1]
doc=pdf.open(out/'section-headings/section-headings.pdf')
def groups(page):
    lines=[]
    for block in page.get_text('dict')['blocks']:
        for line in block.get('lines',[]):
            spans=[s for s in line['spans'] if 14<s['size']<18]
            if spans:
                lines.append({'x':spans[0]['bbox'][0],'y':spans[0]['bbox'][1],
                              'bottom':max(s['bbox'][3] for s in spans),
                              'text':''.join(s['text'] for s in spans)})
    lines.sort(key=lambda l:l['y'])
    result=[]
    for line in lines:
        if not result or line['y']-result[-1][-1]['y']>25:
            result.append([])
        result[-1].append(line)
    return result
gs=groups(doc[0])
assert len(gs)==4,gs
assert all(max(l['x'] for l in g)-min(l['x'] for l in g)<0.02 for g in gs)
assert len(gs[1])>=3 and len(gs[3])==2
assert gs[1][0]['x']>gs[2][0]['x']+20
marker_pages={}
for marker in ['BODY-SHORT','BODY-LONG','BODY-STAR:','BODY-FORCED','BODY-EDGE','BODY-STAR-EDGE']:
    found=[i+1 for i,p in enumerate(doc) if marker in p.get_text()]
    assert len(found)==1,(marker,found)
    marker_pages[marker]=found[0]
assert marker_pages['BODY-EDGE']==3 and marker_pages['BODY-STAR-EDGE']==5
for index in [2,4]:
    assert len(groups(doc[index]))==1
    assert doc[index].get_text().count('The first paragraph')==1
    assert not groups(doc[index-1])
aux=(out/'section-headings/section-headings.aux').read_text()
assert '\\newlabel{c1:short}{{12.10}{1}' in aux
assert '\\newlabel{c1:long}{{12.11}{1}' in aux
assert '\\newlabel{c1:edge}{{12.13}{3}' in aux
toc=(out/'section-headings/section-headings.toc').read_text()
assert all(s in toc for s in ['Short title','Long title','Forced line','Near bottom'])
results={'targeted_pages':len(doc),'first_page_heading_groups':gs,
         'marker_pages':marker_pages,'aligned_continuations':True,
         'numbered_and_star_edge_cases_move_with_body':True,
         'labels_and_short_toc_titles':True,'fixtures':{}}
for name in ['components','pagination','typography']:
    a=pdf.open(repo/f'validation/C3-2026-11-05/{name}/{name}.pdf')
    b=pdf.open(out/f'{name}/{name}.pdf')
    results['fixtures'][name]={'C3_pages':len(a),'C4_pages':len(b)}
    if name=='pagination':
        page=b[10]
        assert len(groups(page)[0])>=3
        assert max(l['x'] for l in groups(page)[0])-min(l['x'] for l in groups(page)[0])<0.02
        page.get_pixmap(dpi=144).save(out/'p06-after.png')
        gray=page.get_pixmap(dpi=144,colorspace=pdf.csGRAY)
        gray.save(out/'p06-after-gray.png')
        a[10].get_pixmap(dpi=144).save(out/'p06-before.png')
for n in [0,2,4]:
    doc[n].get_pixmap(dpi=120).save(out/f'headings-page-{n+1:02}.png')
sample=pdf.open(repo/'sample.pdf')
results['sample_pages']=len(sample)
sample[1].get_pixmap(dpi=120).save(out/'sample-page-02.png')
(out/'heading-checks.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps({k:v for k,v in results.items() if k!='first_page_heading_groups'},indent=2))

"""Validate C4 rendered labels and placement routes; render colour/gray QA."""
from pathlib import Path
import json
import pymupdf as pdf

out=Path(__file__).resolve().parent
repo=out.parents[1]
doc=pdf.open(out/'callouts/callouts.pdf')
text='\n'.join(p.get_text() for p in doc)
for i in range(1,11):
    mark=f'C4{i:02}:'
    assert text.count(mark)==1,(mark,text.count(mark))
for label in ['Notation','Watch out','Hint','Problem-solving','Custom note']:
    assert label in text,label
spans=[s for b in doc[0].get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans']]
hint=[s for s in spans if 'Hint' in s['text']]
assert hint and all('Italic' in s['font'] for s in hint),hint
assert '!' in doc[0].get_text()
paths=doc[0].get_drawings()
dashed=[p for p in paths if p.get('dashes') not in [None,'','[] 0']]
assert dashed,'strategy edge must remain dashed in the rendered PDF'
pages={n:len(pdf.open(out/f'{n}/{n}.pdf')) for n in ['components','pagination','typography','section-headings','labels','knowledge','callouts']}
for i,page in enumerate(doc):
    page.get_pixmap(dpi=120).save(out/f'callouts-page-{i+1:02}.png')
    page.get_pixmap(dpi=120,colorspace=pdf.csGRAY).save(out/f'callouts-page-{i+1:02}-gray.png')
sample=pdf.open(repo/'sample.pdf')
before=pdf.open(out/'before.pdf')
for i in [1,5,8]:
    sample[i].get_pixmap(dpi=120).save(out/f'sample-page-{i+1:02}.png')
    sample[i].get_pixmap(dpi=120,colorspace=pdf.csGRAY).save(out/f'sample-page-{i+1:02}-gray.png')
before[1].get_pixmap(dpi=120).save(out/'sample-before-page-02.png')
report={'pages':pages,'sample_before_pages':len(before),'sample_after_pages':len(sample),
        'all_10_markers_once':True,'all_role_labels_and_custom_label':True,
        'hint_italic_font':[s['font'] for s in hint],
        'warning_exclamation_present':True,'strategy_dashed_edges':len(dashed)}
(out/'callout-checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))

"""C2: rendered font hierarchy, colour contrast, content and page inventory."""
from pathlib import Path
import json
import pymupdf as pdf

out=Path(__file__).resolve().parent
repo=out.parents[1]
doc=pdf.open(out/'labels/labels.pdf')
spans=[s for p in doc for b in p.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans']]
def size_of(text):
    candidates=[s['size'] for s in spans if s['text'].strip()==text]
    assert candidates,text
    return candidates[0]
structure,secondary,question=size_of('Example 12'),size_of('Notation'),size_of('E/P')
assert structure>secondary and abs(secondary-question)<0.01
text='\n'.join(p.get_text() for p in doc)
for expected in ['Links','Notation','Watch out','Hint','Problem-solving','Challenge',
                 'Custom structure','Custom secondary','E/P']:
    assert expected in text,expected
def lum(rgb):
    def linear(x): return x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4
    return sum(w*linear(c) for w,c in zip([0.2126,0.7152,0.0722],rgb))
contrasts={}
for name,h in [('cpStructure','006B80'),('cpExplanationText','60430D'),('cpPurple','7030A0')]:
    ink=tuple(int(h[i:i+2],16)/255 for i in [0,2,4])
    fill=tuple(0.06*c+0.94 for c in ink)
    ratio=(lum(fill)+0.05)/(lum(ink)+0.05)
    assert ratio>=4.5
    contrasts[name]=ratio
inventory={}
for name in ['components','pagination','typography','section-headings','labels']:
    d=pdf.open(out/f'{name}/{name}.pdf')
    inventory[name]=len(d)
    for i in ([0] if name=='labels' else []):
        d[i].get_pixmap(dpi=144).save(out/'labels-color.png')
        d[i].get_pixmap(dpi=144,colorspace=pdf.csGRAY).save(out/'labels-gray.png')
sample=pdf.open(repo/'sample.pdf')
for i in [1,7,8]:
    sample[i].get_pixmap(dpi=120).save(out/f'sample-page-{i+1:02}.png')
    sample[i].get_pixmap(dpi=120,colorspace=pdf.csGRAY).save(out/f'sample-page-{i+1:02}-gray.png')
results={'pages':inventory,'sample_pages':len(sample),
         'actual_PDF_font_size':{'structure':structure,'secondary':secondary,'question':question},
         'secondary_text_contrast_sRGB':contrasts,'labels_and_legacy_commands_present':True}
(out/'label-checks.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))

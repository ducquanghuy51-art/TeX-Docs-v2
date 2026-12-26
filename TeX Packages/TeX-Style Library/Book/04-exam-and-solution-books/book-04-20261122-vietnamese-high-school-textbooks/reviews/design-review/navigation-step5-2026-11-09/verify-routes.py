from pathlib import Path
import json,re,subprocess,sys,unicodedata
from itertools import combinations
import pymupdf as pdf

root=Path(sys.argv[1])
cases='main print reading a4 keyonly reading-keyonly navigation-minimal navigation-proof navigation-proof-no-toc navigation-proof-large'.split()
report={}
def norm(text):
    return re.sub(r'\s+','',unicodedata.normalize('NFC',text)).casefold()

for case in cases:
    aux=(root/'after'/f'{case}.aux').read_text(encoding='utf-8')
    labels={(role,int(exam)):dest for role,exam,dest in re.findall(
        r'\\newlabel\{exam:(prob|key|detail):(\d+)\}\{\{[^}]*\}\{[^}]*\}\{[^}]*\}\{([^}]+)\}',aux)}
    with pdf.open(root/'after'/f'{case}.pdf') as doc:
        names=doc.resolve_names()
        footer_count=0
        rows=[]
        for p in doc:
            links=p.get_links()
            footer=[]
            for link in links:
                dest=link.get('nameddest')
                assert dest is None or dest in names,(case,p.number,dest)
                if dest and (dest.startswith('vnthpt.nav.') or dest=='vnthpt.toc') and link['from'].y0>p.rect.height-65:
                    footer.append(link)
            assert all(p.rect.contains(l['from']) for l in footer),(case,p.number)
            for a,b in combinations(footer,2):
                assert (a['from'] & b['from']).is_empty,(case,p.number,a,b)
            number_boxes=[
                pdf.Rect(line['bbox'])
                for block in p.get_text('dict')['blocks'] for line in block.get('lines',[])
                if ''.join(span['text'] for span in line['spans']).strip().isdigit() and line['bbox'][1]>p.rect.height-65]
            assert all((link['from'] & number).is_empty for link in footer for number in number_boxes), (case,p.number)
            footer_count+=len(footer)
            if 'MIXED-TAIL.' in p.get_text():
                expected=['vnthpt.nav.problem.1','vnthpt.nav.key.1','vnthpt.nav.problem.2','vnthpt.nav.key.2']
                if case!='navigation-proof-no-toc': expected.insert(0,'vnthpt.toc')
                assert [l['nameddest'] for l in footer]==expected,(case,footer)
            if norm(p.get_text().splitlines()[0] if p.get_text().splitlines() else '')!='mụclục':
                continue
            row=None
            for l in links:
                text=norm(p.get_textbox(l['from']+(-2,-2,2,2)))
                heading=re.match(r'đề(\d+)/',text)
                if heading:
                    exam=int(heading[1])
                    assert l['nameddest'] in {labels.get((role,exam)) for role in ('prob','key')}
                    row={}
                    rows.append(row)
                elif row is not None:
                    badge=re.fullmatch(r'(đề|đápán|lờigiải)\d+',text)
                    if badge:
                        role={'đề':'prob','đápán':'key','lờigiải':'detail'}[badge[1]]
                        dest=l['nameddest']
                        assert role not in row and dest==labels[role,exam],(case,text,dest,exam)
                        row[role]={'name':dest,'page':names[dest]['page']+1,'y':round(names[dest]['to'][1],2)}
            expected_roles={role for role,_ in labels}
            assert rows and all(set(row)==expected_roles for row in rows),(case,rows)
        for (role,exam),dest in labels.items():
            alias=f'vnthpt.nav.{dict(prob="problem",key="key",detail="detail")[role]}.{exam}'
            assert names[alias]['page']==names[dest]['page'],(case,role,exam)
            if role=='detail':
                p=doc[names[dest]['page']]
                expected=f'lờigiải⋅đề{exam:02}'
                assert expected in norm(p.get_text()),(case,exam,p.number+1)
        assert case!='print' or footer_count==0
        assert 'keyonly' not in case or not any(role=='detail' for role,_ in labels)
        assert case!='navigation-minimal' or (footer_count==1 and set(labels)=={('prob',1)})
        report[case]={'pages':len(doc),'toc_rows':rows,'footer_links':footer_count}
previous=root.parent/'page-hierarchy-step4-2026-11-09'/'after'/'reading.pdf'
for mode in ([],['-raw']):
    def extract(path):
        return norm(subprocess.check_output(['pdftotext',*mode,'-enc','UTF-8',str(path),'-']).decode())
    assert extract(previous)==extract(root/'after'/'reading.pdf'),mode
(root/'routes.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print('Verified',len(report),'variants and matching reading order in two extraction modes')


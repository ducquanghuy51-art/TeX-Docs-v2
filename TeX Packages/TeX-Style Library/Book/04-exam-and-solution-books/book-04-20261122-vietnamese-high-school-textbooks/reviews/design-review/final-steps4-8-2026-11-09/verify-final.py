from pathlib import Path
import json,re
import pymupdf as pdf

root=Path(__file__).resolve().parent
sources=root/'after'
prior=root.parent/'support-roles-step7-2026-11-09'/'after'
assertions={}
for log in sorted(sources.glob('*-pass3.txt')):
    case=log.name.removesuffix('-pass3.txt')
    text=log.read_text(encoding='utf-8',errors='replace')
    assert 'Output written on' in text
    assert not any(w in text for w in ('Overfull','Missing character','undefined references','Rerun to get cross-references right','has been referenced but does not exist')),(case,text[-2000:])
    with pdf.open(sources/f'{case}.pdf') as d:
        names=d.resolve_names()
        assert all(1<=row[2]<=len(d) for row in d.get_toc())
        links=[(p,l) for p in d for l in p.get_links()]
        for p,l in links:
            assert (p.rect+(-1,-1,1,1)).contains(l['from']),(case,p.number,l)
            if l.get('nameddest'):
                assert l['nameddest'] in names,(case,p.number,l)
        if case in ('main','print','reading','a4','teacher'):
            with pdf.open(prior/f'{case}.pdf') as before:
                assert len(before)==len(d) and before.get_toc()==d.get_toc(),case
                previous=before.resolve_names()
                assert set(previous)==set(names),case
                assert all(previous[k]['page']==names[k]['page'] for k in names if k.startswith('question.')),case
            assert (prior/f'{case}.vndata').read_bytes()==(sources/f'{case}.vndata').read_bytes(),case
        if case in ('print','print-a4'):
            assert all((names[k]['page']+1)%2 for k in ('vnthpt.nav.problem.1','vnthpt.nav.problem.2','vnthpt.nav.key.1','vnthpt.nav.key.2'))
            assert d.get_toc()[-1]==[1,'Bìa sau',len(d)] and len(d)%2==0
            for p in d:
                if not p.get_text().strip():
                    assert min(p.get_pixmap(matrix=pdf.Matrix(.25,.25),colorspace=pdf.csGRAY).samples)==255,(case,p.number+1)
            assert not any(l.get('nameddest','').startswith('vnthpt.nav.') and l['from'].y0>p.rect.height-65 for p,l in links)
        if case.startswith('jacket'):
            p=d[0]
            w,h=(210,297) if case=='jacket-a4' else (190,270)
            spine=6 if case=='jacket-thin' else 12
            mm=lambda pt:pt*25.4/72
            for actual,expected in [(p.rect.width,2*w+spine+6),(p.rect.height,h+6),(p.trimbox.width,2*w+spine),(p.trimbox.height,h)]:
                assert abs(mm(actual)-expected)<.025,(case,actual,expected)
            assert all(abs(mm(x)-3)<.025 for x in (p.trimbox.x0,p.trimbox.y0,p.rect.width-p.trimbox.x1,p.rect.height-p.trimbox.y1))
            assert p.bleedbox==p.mediabox
            if spine==6:
                assert not any(abs(l['dir'][1])>.9 for b in p.get_text('dict')['blocks'] for l in b.get('lines',[]))
        assertions[case]={'pages':len(d),'links':len(links),'bookmarks':len(d.get_toc())}
(root/'validation.json').write_text(json.dumps(assertions,ensure_ascii=False,indent=2),encoding='utf-8')
print('Verified',len(assertions),'variants with',sum(x['links'] for x in assertions.values()),'PDF links')

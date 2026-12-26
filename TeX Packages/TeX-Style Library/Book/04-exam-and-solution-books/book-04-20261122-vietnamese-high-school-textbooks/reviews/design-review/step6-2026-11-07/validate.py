"""Validate rendered column transitions, data, destinations and frozen design."""
from pathlib import Path
import hashlib
import json
import re
import pymupdf as pdf

r = Path(__file__).resolve().parent
project = r.parent.parent
cases = ['main', 'print', 'reading', 'a4', 'print-a4', 'reading-a4', 'teacher',
         'keyonly', 'accessibility-test', 'columns-test', 'semantic-test',
         'pageflow-regression', 'column-transitions', 'column-transitions-flow',
         'column-transitions-reading', 'column-transitions-inherit', 'compact', 'relaxed',
         'spacing-proof', 'spacing-proof-compact', 'spacing-proof-relaxed', 'spacing-proof-unit5', 'spacing-proof-custom', 'support-proof', 'support-proof-softbadge',
         'support-proof-crimson', 'support-proof-forest', 'support-proof-print',
         'support-proof-print-softbadge', 'main-softbadge', 'navigation-minimal', 'navigation-empty', 'navigation-proof',
         'navigation-proof-no-toc', 'navigation-proof-print', 'navigation-proof-forest',
         'navigation-proof-teacher', 'navigation-proof-large', 'main-rule-proof']
result = {'cases': {}, 'checks': {}}

for case in cases:
    log = (r / 'after' / f'{case}-pass3.txt').read_text(encoding='utf-8', errors='replace')
    warnings = [line for line in log.splitlines() if any(t in line for t in
                ['Warning', 'Overfull', 'Underfull', 'Missing character', '! '])]
    assert not warnings, (case, warnings)
    doc = pdf.open(r / 'after' / f'{case}.pdf')
    names = doc.resolve_names()
    links = 0
    for i, page in enumerate(doc):
        for link in page.get_links():
            if link.get('nameddest'):
                assert link['nameddest'] in names, (case, link)
            if link.get('page', -1) >= 0:
                assert link['page'] < len(doc), (case, link)
            assert (page.rect + (-1, -1, 1, 1)).contains(link['from']), (case, i, link)
            links += 1
    result['cases'][case] = {'pages': len(doc), 'links_checked': links, 'warnings': warnings}

for name in ['main', 'print', 'reading']:
    before = pdf.open(r / 'before' / f'{name}.pdf')
    after = pdf.open(r / 'after' / f'{name}.pdf')
    assert (r/'before'/f'{name}.vndata').read_text(encoding='utf-8') == (
        r/'after'/f'{name}.vndata').read_text(encoding='utf-8'), name
    for prefix in ['question.P.', 'question.S.', 'vnthpt.key.']:
        assert {k for k in before.resolve_names() if k.startswith(prefix)} == {
            k for k in after.resolve_names() if k.startswith(prefix)}, (name, prefix)
    same = [i+1 for i,(a,b) in enumerate(zip(before,after))
            if a.get_pixmap().samples == b.get_pixmap().samples]
    assert before[0].get_pixmap().samples == after[0].get_pixmap().samples
    assert before[-1].get_pixmap().samples == after[-1].get_pixmap().samples
    deltas = []
    for key,old in before.resolve_names().items():
        if key.startswith('question.P.'):
            new = after.resolve_names()[key]
            assert old['page']==new['page'], (name,key,old,new)
            if old.get('to') and new.get('to'):
                delta=max(abs(x-y) for x,y in zip(old['to'],new['to']))
                assert delta<2, (name,key,delta)
                deltas.append(delta)
    blanks_before = [i+1 for i,p in enumerate(before) if not p.get_text().strip()]
    blanks_after = [i+1 for i,p in enumerate(after) if not p.get_text().strip()]
    if name == 'print':
        for key,dest in after.resolve_names().items():
            if re.fullmatch(r'vnthpt\.nav\.(problem|key)\.\d+',key):
                assert (dest['page']+1)%2==1, (key,dest)
    for word in ['ĐÚNG','SAI']:
        assert sum(p.get_text().count(word) for p in before)==sum(p.get_text().count(word) for p in after),(name,word)
    result['checks'][name] = {'before_pages': len(before), 'after_pages': len(after),
        'identical_page_indices': same, 'blank_pages': blanks_after, 'max_question_anchor_delta_pt':max(deltas,default=0),
        'data_and_question_key_destinations_unchanged': True}
    # Lead, full-width formula and following explanation remain on one page.
    texts = [re.sub(r'\s+', '', p.get_text()) for p in after]
    lead = [i+1 for i,t in enumerate(texts) if 'Vì𝑓(−𝑥)' in t]
    tail = [i+1 for i,t in enumerate(texts) if 'Saucôngthứcrộng,mạchlậpluận' in t]
    assert len(tail) == 1, (name, tail)
    assert 'toànchiềungang' in texts[tail[0]-1], name
    result['checks'][name]['full_width_argument_page'] = tail[0]

expected = {'E1-P1-Q1':1, 'E2-P1-Q1':2, 'E2-P1-Q2':1, 'E2-P1-Q3':2,
            'E2-P2-Q1-HINT':1, 'E2-P2-Q1':1, 'E2-P2-Q2':2,
            'E2-P3-Q1':1, 'E2-P3-Q2':2}
for case in ['column-transitions', 'column-transitions-flow',
             'column-transitions-reading', 'column-transitions-inherit']:
    log = (r/'after'/f'{case}-pass3.txt').read_text(encoding='utf-8')
    rows = re.findall(r'FLOW-PROBE=([^;]+);columns=(\d);width=([\d.]+)pt', log)
    assert len(rows) == len(expected), (case, rows)
    targets = dict(expected)
    if case.endswith('-reading'):
        targets = {k:1 for k in targets}
    if case.endswith('-inherit'):
        targets['E2-P2-Q1'] = targets['E2-P2-Q1-HINT'] = 2
    assert {k:int(c) for k,c,_ in rows} == targets, (case, rows)
    widths = {c: {round(float(w),3) for key,n,w in rows if int(n)==c and not key.endswith('-HINT')} for c in [1,2]}
    assert len(widths[1]) == 1
    if widths[2]:
        assert len(widths[2]) == 1 and min(widths[1]) > 1.8 * max(widths[2])
    observed={key:float(width) for key,_,width in rows}
    assert abs(observed['E2-P2-Q1']-observed['E2-P2-Q1-HINT']-16)<.05,(case,observed)
    assert 'TRANSITION-SINGLE-PASS=1' in log
    doc = pdf.open(r/'after'/f'{case}.pdf')
    joined = ''.join(p.get_text() for p in doc)
    for marker in ['ISOLATED-SHORT.', 'FULL-BEGIN.', 'FULL-END.', 'RETURN-TWO.',
                   'ESSAY-BEGIN.', 'ESSAY-END.', 'PART-ONE.', 'QUESTION-TWO.']:
        assert joined.count(marker) == 1, (case, marker)
    # A one-answer column run must not balance the label into the other column.
    p = next(p for p in doc if 'ISOLATED-SHORT.' in p.get_text())
    body = p.search_for('ISOLATED-SHORT.')[0]
    headings = [w for w in p.get_text('words') if w[4]=='Câu' and w[3] < body.y0]
    heading = max(headings, key=lambda w:w[1])
    assert abs(heading[0]-body.x0) < 3 and body.y0-heading[3] < 25, (case, heading, body)
    result['checks'][case] = {'column_probes': rows, 'content_once': True,
        'isolated_short_heading_same_column': True}

columns = pdf.open(r/'after/columns-test.pdf')
text = '\n'.join(p.get_text() for p in columns)
log = (r/'after/columns-test-pass3.txt').read_text(encoding='utf-8')
assert 'SINGLE-PASS-COUNT=1' in log and text.count('FOOTNOTE-CHECK') == 1
for start,end in [('S1-BEGIN','S1-END'),('S2-BEGIN','S2-END')]:
    assert [i for i,p in enumerate(columns) if start in p.get_text()] == [
        i for i,p in enumerate(columns) if end in p.get_text()]
aux = (r/'after/columns-test.aux').read_text(encoding='utf-8')
refs = [re.search(r'\\newlabel\{'+name+r'\}\{\{([^}]*)\}',aux).group(1)
        for name in ['before-wide','after-wide']]
assert refs[0] == refs[1] == '3', refs
result['checks']['wide_formula_and_single_execution'] = True

semantic = pdf.open(r/'after/semantic-test.pdf')
markers = {word:[i+1 for i,p in enumerate(semantic) if word in p.get_text()]
           for word in ['OPENING-A','OPENING-B','LAST-STEP','CONCLUSION',
                        'Boundary fixture for the final argument.']}
assert all(len(v)==1 for v in markers.values())
assert markers['OPENING-A'] == markers['OPENING-B']
assert markers['LAST-STEP'] == markers['CONCLUSION'] > markers['Boundary fixture for the final argument.']
result['checks']['semantic_boundaries'] = True

fixture = pdf.open(r/'after/pageflow-regression.pdf')
text = re.sub(r'\s+', '', '\n'.join(p.get_text() for p in fixture))
assert sorted(map(int,re.findall(r'TF-PAR-(\d+)\.',text))) == list(range(1,39))
assert sorted(map(int,re.findall(r'SHORT-PAR-(\d+)\.',text))) == list(range(1,45))
assert 'PAGINATION-SINGLE-PASS=1' in (r/'after/pageflow-regression-pass3.txt').read_text(encoding='utf-8')
result['checks']['step2_long_content_regression'] = True

modular = pdf.open(r/'after/main.pdf'); standalone = pdf.open(r/'standalone/main.pdf')
assert len(modular) == len(standalone)
assert all(a.get_pixmap().samples == b.get_pixmap().samples for a,b in zip(modular,standalone))
assert (r/'after/main.vndata').read_text(encoding='utf-8') == (r/'standalone/main.vndata').read_text(encoding='utf-8')
result['checks']['standalone_parity'] = True
manifest = json.loads((r/'before-manifest.json').read_text(encoding='utf-8'))
assert all(hashlib.sha256((r/'before'/e['file']).read_bytes()).hexdigest()==e['sha256'] for e in manifest)
result['checks']['step5_snapshot_intact'] = True
baseline = r.parent/'baseline-2026-11-07'
manifest = json.loads((baseline/'manifest.json').read_text(encoding='utf-8'))
assert all(hashlib.sha256((baseline/e['snapshot']).read_bytes()).hexdigest()==e['sha256'] for e in manifest['files'])
result['checks']['step1_baseline_intact'] = True

# Measure the rendered distances, including any unwanted accumulated parskip.
spacing = {}
for case in ['spacing-proof','spacing-proof-compact','spacing-proof-relaxed','spacing-proof-unit5']:
    samples = {}
    for phase in ['after']:
        doc = pdf.open(r/phase/f'{case}.pdf')
        gaps = {}
        for head,body in [('HƯỚNG DẪN','G-BODY.'),('NHẬN XÉT','R-BODY.'),
                          ('LƯU Ý','P-BODY.'),('MẸO MÁY TÍNH','C-BODY.')]:
            page = doc[0]
            gaps[head] = page.search_for(body)[0].y0-page.search_for(head)[0].y1
        pairs = {}
        for first,second in [('PAR-A.','PAR-B.'),('SOL-A.','SOL-B.'),('LIVE-A.','LIVE-B.'),
                             ('OUTSIDE-A.','OUTSIDE-B.'),('G-BODY.','G-NEXT.')]:
            hits = [(p.search_for(first),p.search_for(second)) for p in doc
                    if p.search_for(first) and p.search_for(second)]
            assert len(hits)==1, (case,phase,first)
            pairs[first] = hits[0][1][0].y0-hits[0][0][0].y0
        samples[phase] = {'heading_body_glyph_gaps_pdf_pt':gaps, 'paragraph_baseline_distances_pdf_pt':pairs}
    current = samples['after']
    gaps = list(current['heading_body_glyph_gaps_pdf_pt'].values())
    assert max(gaps)-min(gaps) < .05, (case,gaps)
    pairs = current['paragraph_baseline_distances_pdf_pt']
    assert abs(pairs['PAR-A.']-pairs['OUTSIDE-A.']) < .05, (case,pairs)
    assert abs(pairs['PAR-A.']-pairs['G-BODY.']) < .05, (case,pairs)
    spacing[case] = samples
for first in ['PAR-A.','SOL-A.']:
    heights = [spacing[n]['after']['paragraph_baseline_distances_pdf_pt'][first]
               for n in ['spacing-proof-compact','spacing-proof','spacing-proof-relaxed']]
    assert heights == sorted(heights) and len(set(round(x,2) for x in heights))==3, heights
assert spacing['spacing-proof-unit5']['after']['paragraph_baseline_distances_pdf_pt']['SOL-A.'] > spacing['spacing-proof']['after']['paragraph_baseline_distances_pdf_pt']['SOL-A.']


reference = spacing['spacing-proof-relaxed']['after']['paragraph_baseline_distances_pdf_pt']['SOL-A.']
for name in ['spacing-proof','spacing-proof-compact','spacing-proof-relaxed']:
    assert abs(spacing[name]['after']['paragraph_baseline_distances_pdf_pt']['LIVE-A.']-reference)<.05
custom = pdf.open(r/'after/spacing-proof-custom.pdf')
custom_pairs = {}
for first,second in [('PAR-A.','PAR-B.'),('OUTSIDE-A.','OUTSIDE-B.'),('G-BODY.','G-NEXT.')]:
    page = next(p for p in custom if p.search_for(first) and p.search_for(second))
    custom_pairs[first] = page.search_for(second)[0].y0-page.search_for(first)[0].y0
assert max(custom_pairs.values())-min(custom_pairs.values())<.05
assert custom_pairs['PAR-A.'] > spacing['spacing-proof-relaxed']['after']['paragraph_baseline_distances_pdf_pt']['PAR-A.']
result['checks']['manual_parskip_preserved_and_restored'] = custom_pairs

result['checks']['rendered_spacing'] = spacing

# Check PDF text colors against the actual vector background behind each label.
def spans(page):
    return [s for b in page.get_text('dict')['blocks'] for line in b.get('lines',[])
            for s in line.get('spans',[])]

def rgb(value):
    return ((value>>16 & 255)/255, (value>>8 & 255)/255, (value & 255)/255)

def background(page, span):
    box = pdf.Rect(span['bbox'])
    point = pdf.Point((box.x0+box.x1)/2, (box.y0+box.y1)/2)
    fills = [d for d in page.get_drawings() if d['fill'] is not None and d['rect'].contains(point)]
    return tuple(min(fills,key=lambda d:d['rect'].get_area())['fill']) if fills else (1,1,1)

def luminance(color):
    values = [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in color]
    return sum(a*b for a,b in zip(values,[.2126,.7152,.0722]))

def contrast(a,b):
    high,low = sorted([luminance(a),luminance(b)],reverse=True)
    return (high+.05)/(low+.05)

support = {}
for case in ['support-proof','support-proof-softbadge','support-proof-crimson',
             'support-proof-forest','support-proof-print','support-proof-print-softbadge']:
    doc = pdf.open(r/'after'/f'{case}.pdf')
    assert len(doc)==3, case
    samples = []
    for index,page in enumerate(doc):
        content = spans(page)
        important = [s for s in content if any(k in s['text'] for k in
                     ['ĐÚNG','SAI','HƯỚNG','NHẬN','LƯU','MẸO'])]
        assert len(important)>=6, (case,index)
        ratios = []
        for item in important:
            fg,bg = rgb(item['color']),background(page,item)
            ratio = contrast(fg,bg)
            assert ratio >= 4.5, (case,index,item['text'],ratio,fg,bg)
            if index==1 or 'print' in case:
                assert max(fg)-min(fg)<.01 and max(bg)-min(bg)<.01,(case,index,fg,bg)
            ratios.append(ratio)
        labels = [s for s in content if 'ĐÚNG' in s['text'] or 'SAI' in s['text']]
        assert len(labels)==2 and min(s['size'] for s in labels)>8.5,(case,index)
        if index!=1 and 'print' not in case:
            assert any(max(rgb(s['color']))-min(rgb(s['color']))>.1 for s in labels)
        bodies = [next(s for s in content if tag in s['text'])
                  for tag in ['G-BODY.','R-BODY.','P-BODY.','C-BODY.']]
        regular = [s['origin'][0] for s in bodies[1:]]
        assert max(regular)-min(regular)<.05,(case,index,regular)
        # Italic G retains the font's small optical protrusion.
        assert abs(bodies[0]['origin'][0]-regular[0])<1.5,(case,index)
        samples.append({'page':index+1,'minimum_text_contrast':min(ratios),
                        'body_origins':[s['origin'][0] for s in bodies]})
    support[case] = samples
for case in ['main','main-softbadge']:
    doc=pdf.open(r/'after'/f'{case}.pdf')
    baseline=pdf.open(r/'before/main.pdf')
    assert (r/'after'/f'{case}.vndata').read_text(encoding='utf-8') == (r/'before/main.vndata').read_text(encoding='utf-8')
    for word in ['ĐÚNG','SAI']:
        assert sum(p.get_text().count(word) for p in doc)==sum(p.get_text().count(word) for p in baseline)
result['checks']['support_alignment_contrast_and_monochrome'] = support

navigation = {}
for case in cases:
    doc=pdf.open(r/'after'/f'{case}.pdf')
    footer_count=0
    for index,page in enumerate(doc):
        links=sorted([l for l in page.get_links() if l['from'].y0>page.rect.height-60],key=lambda l:l['from'].x0)
        footer_count+=len(links)
        for first,second in zip(links,links[1:]):
            assert first['from'].x1 < second['from'].x0,(case,index,first,second)
        footer_spans=[s for s in spans(page) if s['bbox'][1]>page.rect.height-60]
        for link in links:
            inside=[s for s in footer_spans if link['from'].contains(pdf.Point(
                    (s['bbox'][0]+s['bbox'][2])/2,(s['bbox'][1]+s['bbox'][3])/2))]
            assert inside,(case,index,link)
            assert min(s['size'] for s in inside)>8.5,(case,index,inside)
            assert all(contrast(rgb(s['color']),(1,1,1))>=4.5 for s in inside),(case,index)
        if links:
            numbers=[s for s in footer_spans if s['text'].strip().isdigit() and s['bbox'][0]>page.rect.width*.8]
            if numbers:assert links[-1]['from'].x1+3 < min(s['bbox'][0] for s in numbers),(case,index)
        header_spans=[s for s in spans(page) if s['bbox'][1]>15 and s['bbox'][3]<58]
        for item in header_spans:
            assert contrast(rgb(item['color']),(1,1,1))>=4.5,(case,index,item)
    navigation[case]={'footer_links_checked':footer_count}

for case in ['navigation-proof','navigation-proof-no-toc','navigation-proof-forest','navigation-proof-large']:
    doc=pdf.open(r/'after'/f'{case}.pdf')
    page=next(p for p in doc if 'MIXED-TAIL.' in p.get_text())
    header=re.sub(r'\s+','',page.get_text(clip=pdf.Rect(0,0,page.rect.width,60)))
    assert 'Đề01–02' in header and 'MX-2026-A' in header and 'MX-2026-B' in header,(case,header)
    links=sorted([l for l in page.get_links() if l['from'].y0>page.rect.height-60],key=lambda l:l['from'].x0)
    expected=['vnthpt.nav.problem.1','vnthpt.nav.key.1','vnthpt.nav.problem.2','vnthpt.nav.key.2']
    if case!='navigation-proof-no-toc':expected.insert(0,'vnthpt.toc')
    assert [l.get('nameddest') for l in links]==expected,(case,links)
    generic=next(p for p in doc if 'GENERIC-NAV.' in p.get_text())
    header=generic.get_text(clip=pdf.Rect(0,0,generic.rect.width,60))
    assert 'Trang chuyển tiếp' in header and 'Mã đề' not in header and '00' not in header,(case,header)
    if case=='navigation-proof-large':
        selected=[s for s in spans(page) if s['bbox'][1]>page.rect.height-60 and not s['text'].strip().isdigit()]
        assert selected and min(s['size'] for s in selected)>10.5

doc=pdf.open(r/'after/navigation-minimal.pdf');p=doc[0]
footer=re.sub(r'\s+','',p.get_text(clip=pdf.Rect(0,p.rect.height-60,p.rect.width,p.rect.height)))
assert 'Đềbài' in footer and all(x not in footer for x in ['Mụclục','Đápán','Lờigiải'])
doc=pdf.open(r/'after/navigation-empty.pdf');p=doc[0]
assert not p.get_links()
assert p.get_text(clip=pdf.Rect(0,p.rect.height-60,p.rect.width,p.rect.height)).strip()=='1'
for case in ['print','print-a4','navigation-proof-print']:
    assert navigation[case]['footer_links_checked']==0,case

# Measure visible strokes, keeping the choice-label shape's physical size.
strokes={}
for case,weight in [('main',.45),('main-rule-proof',.6)]:
    doc=pdf.open(r/'after'/f'{case}.pdf')
    circles=[d for d in doc[6].get_drawings() if 12<d['rect'].width<16 and 12<d['rect'].height<16 and 's' in d['type']]
    cells=[d for d in doc[8].get_drawings() if 16<d['rect'].width<20 and 16<d['rect'].height<20 and 's' in d['type']]
    assert len(circles)>=4 and len(cells)>=4,(case,len(circles),len(cells))
    assert all(abs(d['width']-weight*72/72.27)<.01 for d in circles),(case,circles)
    assert all(abs(d['width']-1.5*weight*72/72.27)<.01 for d in cells),(case,cells)
    strokes[case]={'choice_line_pdf_pt':circles[0]['width'],'answer_cell_line_pdf_pt':cells[0]['width'],
                   'choice_diameter_pdf_pt':circles[0]['rect'].width}
old_doc=pdf.open(r/'before/main.pdf')
old_circle=next(d for d in old_doc[6].get_drawings() if 12<d['rect'].width<16 and 12<d['rect'].height<16 and 's' in d['type'])
assert abs(old_circle['rect'].width-strokes['main']['choice_diameter_pdf_pt'])<.01

teacher=pdf.open(r/'after/navigation-proof-teacher.pdf')
levels=[]
for page in teacher:
    for item in spans(page):
        if item['text'].strip() in ['NB','TH','VD','VDC']:
            assert item['size']>8.5 and contrast(rgb(item['color']),background(page,item))>=4.5,item
            levels.append(item['text'].strip())
assert set(levels)=={'NB','TH','VD','VDC'},levels
result['checks']['navigation'] = navigation
result['checks']['visible_strokes'] = strokes
result['checks']['metadata_levels_readable'] = True


result['source_hashes'] = {p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                           for p in project.glob('vnthptbook*') if p.is_file()}
result['passed'] = True
(r/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print('PASS: 39 cases; navigation targets/contrast/geometry, labels/strokes, previous spacing and column rules, data and standalone.')

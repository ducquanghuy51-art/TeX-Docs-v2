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
         'spacing-proof', 'spacing-proof-compact', 'spacing-proof-relaxed', 'spacing-proof-unit5', 'spacing-proof-custom']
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
    assert len(before) == len(after), name
    assert (r/'before'/f'{name}.vndata').read_text(encoding='utf-8') == (
        r/'after'/f'{name}.vndata').read_text(encoding='utf-8'), name
    for prefix in ['question.P.', 'question.S.', 'vnthpt.key.']:
        assert {k for k in before.resolve_names() if k.startswith(prefix)} == {
            k for k in after.resolve_names() if k.startswith(prefix)}, (name, prefix)
    same = [i+1 for i,(a,b) in enumerate(zip(before,after))
            if a.get_pixmap().samples == b.get_pixmap().samples]
    protected = ([1,2,3,6,7,8,9,10,11,12,13,14,21] if name == 'main' else
                 [1,2,3,4,7,8,9,10,11,12,13,14,15,16,17,18,27,28,33,34] if name == 'print' else
                 [1,2,3,6,7,8,9,10,11,12,13,21,26])
    assert set(protected).issubset(same), (name, set(protected)-set(same))
    blanks_before = [i+1 for i,p in enumerate(before) if not p.get_text().strip()]
    blanks_after = [i+1 for i,p in enumerate(after) if not p.get_text().strip()]
    assert blanks_before == blanks_after, name
    result['checks'][name] = {'before_pages': len(before), 'after_pages': len(after),
        'identical_page_indices': same, 'blank_pages': blanks_after,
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
    widths = {c: {round(float(w),3) for _,n,w in rows if int(n)==c} for c in [1,2]}
    assert len(widths[1]) == 1
    if widths[2]:
        assert len(widths[2]) == 1 and min(widths[1]) > 1.8 * max(widths[2])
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
result['checks']['step3_snapshot_intact'] = True
baseline = r.parent/'baseline-2026-11-07'
manifest = json.loads((baseline/'manifest.json').read_text(encoding='utf-8'))
assert all(hashlib.sha256((baseline/e['snapshot']).read_bytes()).hexdigest()==e['sha256'] for e in manifest['files'])
result['checks']['step1_baseline_intact'] = True

# Measure the rendered distances, including any unwanted accumulated parskip.
spacing = {}
for case in ['spacing-proof','spacing-proof-compact','spacing-proof-relaxed','spacing-proof-unit5']:
    samples = {}
    for phase in ['control','after']:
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
assert max(spacing['spacing-proof']['control']['heading_body_glyph_gaps_pdf_pt'].values())-min(spacing['spacing-proof']['control']['heading_body_glyph_gaps_pdf_pt'].values()) > 2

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

result['source_hashes'] = {p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                           for p in project.glob('vnthptbook*') if p.is_file()}
result['passed'] = True
(r/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print('PASS: 23 cases; spacing measurements, density, unit scaling, previous column rules, data and standalone.')

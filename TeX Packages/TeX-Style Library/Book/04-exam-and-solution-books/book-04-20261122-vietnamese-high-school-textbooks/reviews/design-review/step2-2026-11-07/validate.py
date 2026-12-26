"""Verify compiled pagination changes against the same-machine baseline."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import pymupdf as pdf

r = Path(__file__).resolve().parent
project = r.parent.parent
baseline = r.parent / 'baseline-2026-11-07'
cases = ['main', 'print', 'reading', 'main-page', 'a4', 'print-a4',
         'reading-a4', 'teacher', 'keyonly', 'pageflow-regression',
         'accessibility-test', 'columns-test', 'semantic-test']
result = {'engine': subprocess.check_output(['xelatex', '--version']).decode(errors='replace').splitlines()[0],
          'cases': {}, 'checks': {}}

for case in cases:
    log = (r / 'after' / f'{case}-pass3.txt').read_text(encoding='utf-8', errors='replace')
    warnings = [line for line in log.splitlines() if any(token in line for token in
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
    for prefix in ['question.P.', 'question.S.', 'vnthpt.key.']:
        assert {k for k in before.resolve_names() if k.startswith(prefix)} == {
            k for k in after.resolve_names() if k.startswith(prefix)}, (name, prefix)
    assert (r / 'before' / f'{name}.vndata').read_text(encoding='utf-8') == (
        r / 'after' / f'{name}.vndata').read_text(encoding='utf-8'), name
    identical = [i + 1 for i in range(min(len(before), len(after)))
                 if before[i].get_pixmap().samples == after[i].get_pixmap().samples]
    result['checks'][name] = {'before_pages': len(before), 'after_pages': len(after),
                             'identical_page_indices': identical,
                             'data_and_question_key_destinations_unchanged': True}
    if name == 'reading':
        assert len(before) == len(after) and len(identical) == len(after)
    if name == 'print':
        assert len(before) == len(after) and set(range(1, len(after)+1)) - set(identical) == {22}
    if name == 'main':
        assert len(after) == len(before) - 1
        assert set([1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 13, 14]).issubset(identical)
        shared = after[18].get_text()
        assert '101 / 202' in shared and 'Đáp án 01' in shared and 'Đáp án 02' in shared

assert len(pdf.open(r / 'after/main-page.pdf')) == len(pdf.open(r / 'before/main.pdf'))
strict = pdf.open(r / 'after/main-page.pdf')
original = pdf.open(r / 'before/main.pdf')
strict_changed = [i+1 for i,(a,b) in enumerate(zip(strict, original))
                  if a.get_pixmap().samples != b.get_pixmap().samples]
assert strict_changed == [18], strict_changed
result['checks']['explicit_page_policy_changed_pages'] = strict_changed
for name, index in [('main', 17), ('print', 21)]:
    assert 'Câu 2 (tiếp)' in pdf.open(r / 'after' / f'{name}.pdf')[index].get_text()
result['checks']['continuation_context_and_page_policy'] = True

columns = pdf.open(r / 'after/columns-test.pdf')
columntext = '\n'.join(p.get_text() for p in columns)
assert 'SINGLE-PASS-COUNT=1' in (r / 'after/columns-test-pass3.txt').read_text(encoding='utf-8')
assert columntext.count('FOOTNOTE-CHECK') == 1
for start, end in [('S1-BEGIN', 'S1-END'), ('S2-BEGIN', 'S2-END')]:
    assert [i for i,p in enumerate(columns) if start in p.get_text()] == [
        i for i,p in enumerate(columns) if end in p.get_text()]
result['checks']['columns_single_execution_and_footnote_once'] = True

semantic = pdf.open(r / 'after/semantic-test.pdf')
markers = {word: [i+1 for i,p in enumerate(semantic) if word in p.get_text()]
           for word in ['OPENING-A', 'OPENING-B', 'LAST-STEP', 'CONCLUSION',
                        'Boundary fixture for the final argument.']}
assert all(len(v) == 1 for v in markers.values()), markers
assert markers['OPENING-A'] == markers['OPENING-B']
assert markers['LAST-STEP'] == markers['CONCLUSION'] > markers['Boundary fixture for the final argument.']
result['checks']['semantic_boundaries'] = markers

fixture = pdf.open(r / 'after/pageflow-regression.pdf')
text = '\n'.join(p.get_text() for p in fixture)
compact = re.sub(r'\s+', '', text)
for token in ['TF-LONG-BEGIN.', 'TF-LONG-END.', 'SHORT-LONG-BEGIN.', 'SHORT-LONG-END.']:
    assert compact.count(token) == 1, token
assert sorted(map(int, re.findall(r'TF-PAR-(\d+)\.', compact))) == list(range(1,39))
assert sorted(map(int, re.findall(r'SHORT-PAR-(\d+)\.', compact))) == list(range(1,45))
assert 'PAGINATION-SINGLE-PASS=1' in (r / 'after/pageflow-regression-pass3.txt').read_text(encoding='utf-8')
continued = [i+1 for i,p in enumerate(fixture) if 'Câu 1 (tiếp) · ý a' in p.get_text()]
assert len(continued) >= 2
assert 'TF-B-END.' in text
assert not any('Câu 1 (tiếp)\nb)' in p.get_text() for p in fixture)
result['checks']['oversized_short_and_multiparagraph_tf'] = {
    'tf_paragraphs_once': 38, 'short_paragraphs_once': 44,
    'continued_tf_pages': continued, 'content_executed_once': True}

standalone = pdf.open(r / 'standalone/main.pdf')
modular = pdf.open(r / 'after/main.pdf')
assert len(standalone) == len(modular)
assert all(a.get_pixmap().samples == b.get_pixmap().samples for a,b in zip(standalone,modular))
assert (r / 'standalone/main.vndata').read_text(encoding='utf-8') == (r / 'after/main.vndata').read_text(encoding='utf-8')
result['checks']['standalone_pixel_and_data_parity'] = True

manifest = json.loads((baseline / 'manifest.json').read_text(encoding='utf-8'))
assert all(hashlib.sha256((baseline / entry['snapshot']).read_bytes()).hexdigest() == entry['sha256']
           for entry in manifest['files'])
result['checks']['baseline_76_files_intact'] = True
result['checks']['convergence'] = json.loads((r / 'convergence.json').read_text(encoding='utf-8'))
result['source_hashes'] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                           for p in project.glob('vnthptbook*') if p.is_file()}
result['passed'] = True
(r / 'validation.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
print('PASS: 13 compiled cases, layout/data/link checks, standalone parity, baseline intact.')

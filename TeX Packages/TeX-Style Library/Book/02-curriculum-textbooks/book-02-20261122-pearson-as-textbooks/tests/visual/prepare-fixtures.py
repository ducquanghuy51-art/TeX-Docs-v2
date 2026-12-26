"""Explicitly refresh frozen visual-test content from the real sample.tex."""
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).resolve().parents[2]
source = root / 'sample.tex'
text = source.read_text(encoding='utf-8')
dest = Path(__file__).resolve().parent / 'fixtures'
dest.mkdir(exist_ok=True)
body = text.split(r'\begin{document}', 1)[1].rsplit(r'\end{document}', 1)[0]
(dest / 'sample-body.tex').write_text('% Frozen verbatim body of sample.tex.\n' + body, encoding='utf-8')

def blocks(environment):
    return list(re.finditer(r'\\begin\{' + environment + r'\}.*?\\end\{' + environment + r'\}', text, re.S))

examples = blocks('WorkedExample')
summary = blocks('ChapterSummary')[0]
items = summary.group().split(r'\begin{ChapterSummary}', 1)[1].rsplit(r'\end{ChapterSummary}', 1)[0]
methods = re.findall(r'\\begin\{ExMethodBlock\}.*?\\end\{ExMethodBlock\}', examples[3].group(), re.S)
assert len(examples) == 6 and len(methods) == 2
parts = ['% Frozen excerpts from sample.tex; see provenance.json.\n']
excerpts = []
for name, match in [('VTShortExample', examples[0]), ('VTTwoMethods', examples[3]),
                    ('VTProductExample', examples[4]), ('VTMatrixReview', blocks('ReviewExercise')[0])]:
    fragment = match.group().replace(r'\begin{WorkedExample}[][ex:surds]', r'\begin{WorkedExample}')
    parts.append('\\newcommand{\\' + name + '}{%\n' + fragment + '\n}\n')
    excerpts.append({'command': name, 'sample_start_line': text[:match.start()].count('\n') + 1,
                     'sample_end_line': text[:match.end()].count('\n') + 1,
                     'adaptation': 'Remove original ex:surds label for safe repetition; math unchanged.' if name == 'VTShortExample' else 'None.'})
parts += ['\\newcommand{\\VTSummaryItems}{%\n' + items + '\n}\n',
          '\\newcommand{\\VTMethodOne}{%\n' + methods[0] + '\n}\n',
          '\\newcommand{\\VTMethodTwo}{%\n' + methods[1] + '\n}\n']
(dest / 'shared-content.tex').write_text('\n'.join(parts), encoding='utf-8')
manifest = {'source': 'sample.tex', 'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
            'body': 'Complete document body, without abridgment.', 'excerpts': excerpts,
            'summary_lines': [text[:summary.start()].count('\n') + 1, text[:summary.end()].count('\n') + 1],
            'stress_policy': 'Only pagination.tex repeats or recombines genuine source material; stress-only headings and identifiers are labelled.'}
manifest['fixture_sha256'] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                             for p in [dest / 'sample-body.tex', dest / 'shared-content.tex']}
(dest / 'provenance.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
print('Prepared full sample body and genuine excerpt fixtures.')

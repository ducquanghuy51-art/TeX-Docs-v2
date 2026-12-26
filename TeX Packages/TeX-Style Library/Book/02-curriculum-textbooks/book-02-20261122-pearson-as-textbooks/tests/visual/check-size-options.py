"""B5 size-option matrix for package/class entry points and error handling."""
from pathlib import Path
import json
import re
import shutil
import subprocess

repo = Path(__file__).resolve().parents[2]
output = repo / 'validation/B5-2026-11-05/options'
output.mkdir(parents=True, exist_ok=True)
cases = [
    ('sty-default', 'book', '10pt,twoside,openany', '', 11),
    ('sty-book11-default', 'book', '11pt,twoside,openany', '', 11),
    ('sty-book12-default', 'book', '12pt,twoside,openany', '', 11),
    ('sty-10', 'book', '10pt,twoside,openany', 'fontsize=10', 10),
    ('sty-10p5', 'book', '10pt,twoside,openany', 'fontsize=10.5', 10.5),
    ('sty-11', 'book', '10pt,twoside,openany', 'fontsize=11', 11),
    ('sty-12', 'book', '10pt,twoside,openany', 'fontsize=12', 12),
    ('cls-default', 'pearson-cp1', '', '', 11),
    ('cls-10', 'pearson-cp1', '10pt', '', 10),
    ('cls-10p5', 'pearson-cp1', '10.5pt', '', 10.5),
    ('cls-11', 'pearson-cp1', '11pt', '', 11),
    ('cls-12', 'pearson-cp1', '12pt', '', 12),
    ('cls-key-10p5', 'pearson-cp1', 'fontsize=10.5', '', 10.5),
    ('cls-last-key', 'pearson-cp1', '12pt,fontsize=10.5', '', 10.5),
    ('cls-last-alias', 'pearson-cp1', 'fontsize=10.5,12pt', '', 12),
    ('sty-a4-review', 'book', '10pt', 'a4,fontsize=11,reviewcolor=cpPurple', 11),
    ('cls-a4-review', 'pearson-cp1', 'a4,fontsize=11,reviewcolor=cpPurple', '', 11),
    ('sty-invalid', 'book', '10pt', 'fontsize=13', None),
    ('cls-invalid', 'pearson-cp1', 'fontsize=13', '', None),
]
results = {}
for name, cls, cls_options, package_options, expected in cases:
    folder = output / name
    folder.mkdir(exist_ok=True)
    source = '\\documentclass' + ('[' + cls_options + ']' if cls_options else '') + '{' + cls + '}\n'
    if cls == 'book':
        source += '\\usepackage' + ('[' + package_options + ']' if package_options else '') + '{pearson-cp1}\n'
    source += r'''
\makeatletter
\AtBeginDocument{%
  \typeout{CP-CHECK: body=\f@size; leading=\the\baselineskip; option=\cpBodySize}%
  \begingroup\small\typeout{CP-SMALL: size=\f@size; leading=\the\baselineskip}\endgroup
  \begingroup\footnotesize\typeout{CP-FOOT: size=\f@size; leading=\the\baselineskip}\endgroup
}
\makeatother
\begin{document}
REGULAR: Complex numbers contain a real and an imaginary part.

\textbf{BOLD: An imaginary number.}
\textit{ITALIC: Complex numbers.}
\textbf{\textit{BOLD ITALIC: Complex roots.}}
\[z=\frac{-b\pm\sqrt{b^2-4ac}}{2a}.\]
\end{document}
'''
    driver = folder / 'driver.tex'
    driver.write_text(source, encoding='utf-8')
    run = subprocess.run(['lualatex', '-interaction=nonstopmode', '-halt-on-error',
                          '-jobname=check', f'-output-directory={folder}', driver.relative_to(repo).as_posix()],
                         cwd=repo, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (folder / 'console.txt').write_bytes(run.stdout)
    log = (folder / 'check.log').read_text(encoding='utf-8', errors='replace')
    if expected is None:
        passed = run.returncode != 0 and 'Unsupported fontsize 13' in log
        record = {'passed': passed, 'expected_rejection': True, 'exit_code': run.returncode}
    else:
        match = re.search(r'CP-CHECK: body=([\d.]+); leading=([\d.]+)pt; option=([\d.]+)', log)
        small = re.search(r'CP-SMALL: size=([\d.]+); leading=([\d.]+)pt', log)
        foot = re.search(r'CP-FOOT: size=([\d.]+); leading=([\d.]+)pt', log)
        values = list(map(float, match.groups())) if match else []
        small_values = list(map(float, small.groups())) if small else []
        foot_values = list(map(float, foot.groups())) if foot else []
        passed = (run.returncode == 0 and len(values) == 3
                  and abs(values[0] - expected) < .001 and abs(values[1] - 1.2 * expected) < .001
                  and abs(values[2] - expected) < .001
                  and len(small_values) == 2 and abs(small_values[0] - .9 * expected) < .001
                  and len(foot_values) == 2 and abs(foot_values[0] - .8 * expected) < .001
                  and 'Unknown option' not in log and 'Unused global option' not in log)
        record = {'passed': passed, 'expected_body': expected, 'actual_body_leading_option': values,
                  'small': small_values, 'footnote': foot_values, 'exit_code': run.returncode}
    results[name] = record
    print(f'{name}: {"PASS" if passed else "FAIL"}', flush=True)
    if not passed:
        break

# A full same-content class build also checks geometry and pagination parity.
if all(r['passed'] for r in results.values()):
    folder = output / 'components-class'; folder.mkdir(exist_ok=True)
    source = (repo / 'tests/visual/components.tex').read_text(encoding='utf-8')
    source = source.replace(r'\documentclass[10pt,twoside,openany]{book}', r'\documentclass{pearson-cp1}')
    source = source.replace(r'\usepackage{pearson-cp1}', '')
    driver = folder / 'driver.tex'; driver.write_text(source, encoding='utf-8')
    previous = None; stable = False
    for number in range(1, 6):
        run = subprocess.run(['lualatex', '-interaction=nonstopmode', '-halt-on-error',
                              '-jobname=components-class', f'-output-directory={folder}', driver.relative_to(repo).as_posix()],
                             cwd=repo, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        (folder / f'pass-{number}.console.txt').write_bytes(run.stdout)
        state = (folder / 'components-class.aux').read_bytes()
        log = (folder / 'components-class.log').read_text(encoding='utf-8', errors='replace')
        stable = run.returncode == 0 and state == previous and 'Rerun to get' not in log
        print(f'components-class pass {number}: stable={stable}', flush=True)
        if stable or run.returncode:
            break
        previous = state
    results['components-class'] = {'passed': stable}
(output / 'results.json').write_text(json.dumps(results, indent=2) + '\n')
raise SystemExit(0 if len(results) == len(cases) + 1 and all(r['passed'] for r in results.values()) else 1)

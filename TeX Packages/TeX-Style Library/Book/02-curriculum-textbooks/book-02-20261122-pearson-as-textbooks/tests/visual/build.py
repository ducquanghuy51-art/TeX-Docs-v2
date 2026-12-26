"""Build both visual fixtures to stable references without changing sample.pdf."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import shutil
import subprocess

repo = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser()
parser.add_argument('--out', default='validation/A3-2026-11-05')
parser.add_argument('--documents', nargs='+', choices=['components', 'pagination', 'typography', 'section-headings', 'labels', 'knowledge', 'callouts'],
                    default=['components', 'pagination'])
args = parser.parse_args()
output = (repo / args.out).resolve()
output.mkdir(parents=True, exist_ok=True)
results = {}
for name in args.documents:
    target = output / name
    target.mkdir(exist_ok=True)
    previous = None
    passes = []
    stable = False
    for number in range(1, 6):
        result = subprocess.run(
            ['lualatex', '-interaction=nonstopmode', '-halt-on-error',
             '-file-line-error', '-recorder', f'-output-directory={target}',
             f'tests/visual/{name}.tex'],
            cwd=repo, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        (target / f'pass-{number}.console.txt').write_bytes(result.stdout)
        for ext in ['log', 'aux', 'fls']:
            path = target / f'{name}.{ext}'
            if path.exists():
                shutil.copy2(path, target / f'pass-{number}.{ext}')
        state = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                 for p in sorted(target.glob(f'{name}.*'))
                 if p.suffix in ['.aux', '.toc', '.out', '.lof', '.lot']}
        logfile = target / f'{name}.log'
        log = logfile.read_text(encoding='utf-8', errors='replace') if logfile.exists() else ''
        rerun = any(t in log for t in ['Rerun to get', 'Label(s) may have changed',
                                    'Rerun for', 'Please rerun', 'undefined references'])
        stable = result.returncode == 0 and state == previous and not rerun
        passes.append({'pass': number, 'exit_code': result.returncode,
                       'reference_hashes': state, 'rerun_requested': rerun, 'stable': stable})
        print(f'{name} pass {number}: exit={result.returncode}, stable={stable}', flush=True)
        if stable or result.returncode:
            break
        previous = state
    results[name] = {'stable': stable, 'passes': passes,
                     'diagnostics': [line for line in log.splitlines()
                                     if re.search(r'Warning:|Overfull|Underfull|Missing character|^!', line)]}
    if not stable:
        break
input_paths = [repo / n for n in ['pearson-cp1.sty', 'pearson-cp1.cls', 'sample.tex', 'sample.pdf']]
input_paths += sorted((repo / 'modules').glob('*.sty'))
input_paths += sorted((repo / 'tests/visual').rglob('*.tex'))
results['input_sha256'] = {p.relative_to(repo).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                         for p in input_paths}
(output / 'build-result.json').write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')
raise SystemExit(0 if all(results.get(n, {}).get('stable') for n in args.documents) else 1)

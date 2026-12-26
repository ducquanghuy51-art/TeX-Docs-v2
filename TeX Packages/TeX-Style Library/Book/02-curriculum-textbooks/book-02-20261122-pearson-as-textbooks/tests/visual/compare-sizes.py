"""B4 controlled size comparison; no edits to the production package or sample."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import shutil
import subprocess

repo = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser()
parser.add_argument('--out', default='validation/B4-2026-11-05')
args = parser.parse_args()
output = (repo / args.out).resolve()
output.mkdir(parents=True, exist_ok=True)
inputs = [repo / n for n in ['pearson-cp1.sty', 'pearson-cp1.cls', 'sample.tex', 'sample.pdf']]
inputs += sorted((repo / 'modules').glob('*.sty'))
inputs += sorted((repo / 'tests/visual').rglob('*.tex'))
inputs += [repo / 'tests/visual/size-comparison.sty', Path(__file__).resolve()]
initial = {p.relative_to(repo).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs}
results = {'input_sha256': initial, 'profiles': {}}
failed = False
for profile, size in [('10p5', '10.5'), ('11', '11'), ('12', '12')]:
    documents = {}
    for name in ['components', 'pagination', 'typography']:
        target = output / profile / name
        target.mkdir(parents=True, exist_ok=True)
        driver = target / 'driver.tex'
        driver.write_text(
            '\\def\\VTBodySize{' + size + '}\n'
            '\\AddToHook{package/pearson-cp1/after}{\\RequirePackage{tests/visual/size-comparison}}\n'
            '\\input{tests/visual/' + name + '.tex}\n', encoding='utf-8')
        previous = None
        passes = []
        stable = False
        for number in range(1, 6):
            run = subprocess.run(
                ['lualatex', '-interaction=nonstopmode', '-halt-on-error', '-file-line-error',
                 '-recorder', f'-jobname={name}', f'-output-directory={target}', driver.relative_to(repo).as_posix()],
                cwd=repo, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            (target / f'pass-{number}.console.txt').write_bytes(run.stdout)
            for ext in ['log', 'aux', 'fls']:
                path = target / f'{name}.{ext}'
                if path.exists():
                    shutil.copy2(path, target / f'pass-{number}.{ext}')
            state = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                     for p in sorted(target.glob(f'{name}.*'))
                     if p.suffix in ['.aux', '.toc', '.out', '.lof', '.lot']}
            logfile = target / f'{name}.log'
            log = logfile.read_text(encoding='utf-8', errors='replace') if logfile.exists() else run.stdout.decode('utf-8', errors='replace')
            rerun = any(t in log for t in ['Rerun to get', 'Label(s) may have changed',
                                        'Please rerun', 'undefined references'])
            stable = run.returncode == 0 and previous == state and not rerun
            passes.append({'pass': number, 'exit_code': run.returncode,
                           'references': state, 'rerun': rerun, 'stable': stable})
            print(f'{size}pt / {name} / pass {number}: exit={run.returncode}, stable={stable}', flush=True)
            if stable or run.returncode:
                break
            previous = state
        documents[name] = {'stable': stable, 'passes': passes,
                           'diagnostics': [line for line in log.splitlines()
                                           if re.search(r'Warning:|Overfull|Underfull|Missing character|^!', line)]}
        if not stable:
            failed = True
            break
    results['profiles'][profile] = {'body_pt': size, 'documents': documents}
    (output / 'build-result.json').write_text(json.dumps(results, indent=2) + '\n')
    if failed:
        break
results['production_and_test_inputs_unchanged'] = all(
    hashlib.sha256((repo / p).read_bytes()).hexdigest() == digest for p, digest in initial.items())
(output / 'build-result.json').write_text(json.dumps(results, indent=2) + '\n')
raise SystemExit(1 if failed or not results['production_and_test_inputs_unchanged'] else 0)

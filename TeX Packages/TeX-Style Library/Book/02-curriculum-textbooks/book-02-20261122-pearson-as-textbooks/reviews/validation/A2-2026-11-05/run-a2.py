from pathlib import Path
import hashlib
import json
import shutil
import subprocess

root = Path(__file__).resolve().parent
records = []
previous = None
stable = False
for number in range(1, 6):
    result = subprocess.run(
        ['lualatex', '-interaction=nonstopmode', '-halt-on-error', '-file-line-error', '-recorder', 'sample.tex'],
        cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    (root / f'pass-{number}.console.txt').write_bytes(result.stdout)
    for ext in ['log', 'aux', 'fls']:
        path = root / f'sample.{ext}'
        if path.exists():
            shutil.copy2(path, root / f'pass-{number}.{ext}')
    state = {
        p.name: hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(root.glob('sample.*'))
        if p.suffix in ['.aux', '.toc', '.out', '.lof', '.lot']
    }
    log = (root / 'sample.log').read_text(encoding='utf-8', errors='replace')
    rerun = any(s in log for s in [
        'Rerun to get', 'Label(s) may have changed', 'Rerun for',
        'Please rerun', 'undefined references',
    ])
    stable = result.returncode == 0 and previous == state and not rerun
    records.append({'pass': number, 'exit_code': result.returncode,
                    'reference_hashes': state, 'rerun_requested': rerun,
                    'references_stable': stable})
    print(f'Pass {number}: exit={result.returncode}, rerun={rerun}, stable={stable}', flush=True)
    if result.returncode != 0 or stable:
        break
    previous = state
(root / 'build-result.json').write_text(
    json.dumps({'stable': stable, 'passes': records}, indent=2) + '\n', encoding='utf-8')
raise SystemExit(0 if stable else 1)

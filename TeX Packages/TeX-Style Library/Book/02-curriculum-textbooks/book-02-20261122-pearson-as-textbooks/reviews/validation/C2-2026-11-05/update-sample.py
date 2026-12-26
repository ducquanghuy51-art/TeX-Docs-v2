"""Rebuild the main preview after B3 until labels/positions stop changing."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess

output = Path(__file__).resolve().parent
repo = output.parents[1]
previous = hashlib.sha256((repo / 'sample.aux').read_bytes()).hexdigest() if (repo / 'sample.aux').exists() else None
passes = []
stable = False
for number in range(1, 6):
    run = subprocess.run(['lualatex', '-interaction=nonstopmode', '-halt-on-error', 'sample.tex'],
                         cwd=repo, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (output / f'sample-pass-{number}.console.txt').write_bytes(run.stdout)
    shutil.copy2(repo / 'sample.log', output / f'sample-pass-{number}.log')
    log = (repo / 'sample.log').read_text(encoding='utf-8', errors='replace')
    current = hashlib.sha256((repo / 'sample.aux').read_bytes()).hexdigest()
    stable = run.returncode == 0 and previous == current and not any(t in log for t in ['Rerun to get', 'Label(s) may have changed', 'undefined references'])
    passes.append({'pass': number, 'exit_code': run.returncode, 'aux_sha256': current, 'stable': stable})
    print(f'Sample pass {number}: exit={run.returncode}, stable={stable}', flush=True)
    if stable or run.returncode:
        break
    previous = current
(output / 'sample-build.json').write_text(json.dumps({'stable': stable, 'passes': passes}, indent=2) + '\n')
raise SystemExit(0 if stable else 1)

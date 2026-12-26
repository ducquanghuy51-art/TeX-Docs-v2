"""Build review cases in an isolated directory; retain each pass's output."""
from pathlib import Path
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

folder = Path(sys.argv[1]).resolve()
cases = sys.argv[2:] or ['main', 'print', 'reading']

def build(case):
    for turn in range(1, 4):
        result = subprocess.run(
            ['xelatex', '-interaction=nonstopmode', '-halt-on-error', case + '.tex'],
            cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        (folder / f'{case}-pass{turn}.txt').write_bytes(result.stdout)
        if result.returncode:
            raise RuntimeError(f'{case}, pass {turn}: see saved output')
    print(f'{case}: 3 passes OK', flush=True)

with ThreadPoolExecutor(max_workers=3) as pool:
    list(pool.map(build, cases))

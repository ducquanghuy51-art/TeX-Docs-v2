"""API coverage audit (plan-002 Step 7.1): every public command/environment/token defined in src/*.sty
must be mentioned in api/pearson-physics-api-reference.md.  Usage: python -I tools/api_audit.py"""
import glob
import re
import sys

BS = chr(92)
api = open('api/pearson-physics-api-reference.md', encoding='utf-8').read()
pat = re.compile(re.escape(BS) + r'(?:newcommand|providecommand|NewDocumentCommand|newenvironment|newtcolorbox|newlength|newcounter)\*?\{?' + re.escape(BS) + r'?([A-Za-z@]+)\}?')
miss = []
total = 0
for f in sorted(glob.glob('src/pearson_physics_*.sty')):
    for line in open(f, encoding='utf-8').read().split('\n'):
        code = line.split('%')[0]
        for m in pat.finditer(code):
            name = m.group(1)
            if '@' in name or name.startswith('PC') and not name.startswith('PCLabel'):
                continue  # internal helpers (PC* lengths/macros, @-macros)
            total += 1
            if not re.search(r'(?<![A-Za-z])' + re.escape(name) + r'(?![A-Za-z])', api):  # whole name, not a substring
                miss.append((f, name))
print(f'public names checked: {total}')
for f, n in miss:
    print(f'  MISSING in API: {n}  ({f})')
print('RESULT:', 'PASS' if not miss else f'FAIL ({len(miss)})')
sys.exit(1 if miss else 0)

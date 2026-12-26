"""Typography audit (plan-002 Steps 4.1 and 4.2).
Usage: python -I tools/type_audit.py
 4.1  no numeric font sizes in \\PTSetSize{...}{...} in components/pages (tokens only);
      heading tokens equal the 1.25 scale 10 / 12.5 / 15.5 / 19.5 / 24 pt.
 4.2  every vertical gap (vspace, addvspace, parskip, top=/bottom= padding) is a multiple of 4.5 pt;
      no raw \\smallskip / \\medskip / \\bigskip.
Exit code 1 on any failure."""
import glob
import re
import sys

BS = chr(92)
files = ['src/pearson_physics_tokens.sty', 'src/pearson_physics_components.sty',
         'src/pearson_physics_vectors.sty', 'src/pearson_physics_pages.sty']
fails = 0

def is_multiple(value, unit=4.5):
    k = value / unit
    return abs(k - round(k)) < 1e-6

# ---------------------------------------------------------------- 4.1
print('4.1 numeric font sizes in PTSetSize / fontsize (all four style files):')
size_pat = re.compile(re.escape(BS) + r'(?:PTSetSize\{([0-9.]+)pt\}|fontsize\{([0-9.]+)(?:pt)?\})')
for f in files:
    for n, line in enumerate(open(f, encoding='utf-8').read().split('\n'), 1):
        code = line.split('%')[0]
        for m in size_pat.finditer(code):
            print(f'  FAIL {f}:{n}: literal size {m.group(1) or m.group(2)}pt (use a token)')
            fails += 1
tok = open('src/pearson_physics_tokens.sty', encoding='utf-8').read()
scale = {'PTBase': '10pt', 'PTSizeGroup': '12.5pt', 'PTSizeSection': '15.5pt',
         'PTSizeProblems': '19.5pt', 'PTSizeChapterTitle': '24pt'}
for name, want in scale.items():
    m = re.search(re.escape(BS + 'newcommand{' + BS + name + '}') + r'\{([0-9.]+pt)\}', tok)
    got = m.group(1) if m else None
    ok = got == want
    fails += (not ok)
    print(f'  {"PASS" if ok else "FAIL"} {name} = {got} (want {want})')
for name, want in {'PTLeadGroup': 13.5, 'PTLeadSection': 18, 'PTLeadProblems': 22.5, 'PTLeadChapterTitle': 27}.items():
    m = re.search(re.escape(BS + 'newcommand{' + BS + name + '}') + r'\{([0-9.]+)pt\}', tok)
    v = float(m.group(1)) if m else -1
    ok = is_multiple(v)
    fails += (not ok)
    print(f'  {"PASS" if ok else "FAIL"} {name} = {v}pt multiple of 4.5')

# ---------------------------------------------------------------- 4.2
print('\n4.2 vertical gaps (multiples of 4.5 pt):')
gap_pats = [
    re.compile(re.escape(BS + 'vspace') + r'\*?\{([0-9.]+)pt\}'),
    re.compile(re.escape(BS + 'addvspace') + r'\{([0-9.]+)pt\}'),
    re.compile(re.escape(BS + 'setlength{' + BS + 'parskip}') + r'\{([0-9.]+)pt\}'),
    re.compile(re.escape(BS + 'setlength{' + BS + 'PCCalloutGap}') + r'\{([0-9.]+)pt\}'),
    re.compile(r'\b(?:top|bottom)=([0-9.]+)pt'),
]
raw_skip = re.compile(re.escape(BS) + r'(?:small|med|big)skip\b')
checked = 0
for f in files:
    for n, line in enumerate(open(f, encoding='utf-8').read().split('\n'), 1):
        code = line.split('%')[0]
        for pat in gap_pats:
            for m in pat.finditer(code):
                v = float(m.group(1))
                if v == 0:
                    continue
                checked += 1
                if not is_multiple(v):
                    print(f'  FAIL {f}:{n}: {v}pt is not a multiple of 4.5')
                    fails += 1
        if raw_skip.search(code):
            print(f'  FAIL {f}:{n}: raw skip macro')
            fails += 1
print(f'  checked {checked} gap values')
print('\nRESULT:', 'PASS' if not fails else f'FAIL ({fails})')
sys.exit(1 if fails else 0)

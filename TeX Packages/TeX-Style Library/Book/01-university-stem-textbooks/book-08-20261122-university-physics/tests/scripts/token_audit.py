"""Token & contrast audit (plan-002 Steps 3.3 and 3.5).
Usage: python -I tools/token_audit.py
 - counts definecolor entries and flags colour tokens that are defined but never used
 - computes WCAG contrast for key text/background and graphic pairs
Exit code 1 if a gate fails."""
import glob, re, sys

BS = chr(92)
DEF = re.compile(re.escape(BS + 'definecolor') + r'\{(\w+)\}\{HTML\}\{([0-9A-Fa-f]{6})\}')
LET = re.compile(re.escape(BS + 'colorlet') + r'\{(\w+)\}\{(\w+)\}')

def lum(h):
    c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)

files = glob.glob('src/*.sty') + glob.glob('src/figures/*.tikz') + glob.glob('src/qg_*.tex') + glob.glob('demos/*.tex')
text = {f: open(f, encoding='utf-8', errors='ignore').read() for f in files}
colors, aliases = {}, {}
for f in glob.glob('src/*.sty'):
    for m in DEF.finditer(text[f]):
        colors[m.group(1)] = m.group(2).upper()
    for m in LET.finditer(text[f]):
        aliases[m.group(1)] = m.group(2)
for a, b in aliases.items():
    colors[a] = colors[b]
n_define = sum(len(DEF.findall(text[f])) for f in glob.glob('src/*.sty'))
print(f'definecolor entries: {n_define} (+{len(aliases)} colorlet aliases)')
unused = []
for name in colors:
    uses = sum(len(re.findall(r'(?<![A-Za-z])' + name + r'(?![A-Za-z])', t)) for t in text.values())
    if uses <= 1:   # only the definition itself
        unused.append(name)
print('unused colour tokens:', unused or 'none')

fails = 0
def gate(label, value, minimum):
    global fails
    ok = value >= minimum
    fails += (not ok)
    print(f'  {"PASS" if ok else "FAIL"}  {label:58s} {value:5.2f}:1 (min {minimum})')

C = colors
print('\nSmall text (>=4.5:1):')
for bg in ['PTCautionBg', 'PTIceCyan', 'PTSummaryCream', 'PTZebraEven', 'PTFrontierBg']:
    gate(f'PTVermilionText on {bg}', cr(C['PTVermilionText'], C[bg]), 4.5)
gate('PTVermilionText on white', cr(C['PTVermilionText'], 'FFFFFF'), 4.5)
gate('PTInk on PTIceCyan', cr(C['PTInk'], C['PTIceCyan']), 4.5)
gate('PTInk on PTSummaryCream', cr(C['PTInk'], C['PTSummaryCream']), 4.5)
gate('PTInkMuted on white', cr(C['PTInkMuted'], 'FFFFFF'), 4.5)
gate('white on PTSlateBlue', cr('FFFFFF', C['PTSlateBlue']), 4.5)
gate('PTNavy on PTSummaryCream', cr(C['PTNavy'], C['PTSummaryCream']), 4.5)
for n in ['PTTocAccent', 'PTTocInk']:
    gate(f'{n} text on white', cr(C[n], 'FFFFFF'), 4.5)
print('\nGraphics on white (>=3:1, WCAG 1.4.11):')
for n in ['PTVecBase', 'PTVecOrange', 'PTVecAux', 'PTVecResult', 'PTMagenta', 'PTVecSummary']:
    gate(f'{n} {C[n]} on white', cr(C[n], 'FFFFFF'), 3.0)
print('\nAdjacent base/orange vector pair (>=2.0):')
gate('PTVecBase vs PTVecOrange', cr(C['PTVecBase'], C['PTVecOrange']), 2.0)
print('\nHero tab (>=1.3 vs hero; large numeral >=3):')
gate('PTHeroGrey vs hero placeholder PTRuleLight', cr(C['PTHeroGrey'], C['PTRuleLight']), 1.3)
gate('PTVermilion numeral (70pt) on PTHeroGrey', cr(C['PTVermilion'], C['PTHeroGrey']), 3.0)
ok = n_define + 0 <= 29  # ADR-019 (was 26, plan-002 QG-3.3)
print('\nGate: <=29 definecolor entries ->', 'PASS' if ok else 'FAIL')
fails += (not ok)
print('Gate: no unused tokens ->', 'PASS' if not unused else 'FAIL')
fails += bool(unused)
sys.exit(1 if fails else 0)

"""Single-source-of-truth audit (plan-004 task 4.1, BUG-26 / BUG-50).
Usage: python -I tools/literal_audit.py      (run from the project root)

Design values must come from tokens in pearson_physics_tokens.sty. Flags, in
all four style files, a literal number used as: a type size or leading, a rule
or stroke width, a tcolorbox rule or side padding, an arrowhead size, a chapter
tab dimension; and any \\definecolor outside the tokens file.
Out of scope (checked elsewhere or layout arithmetic): vertical gaps (grid rule,
type_audit), column ratios, zero values, zero-width struts, figure .tikz files.
"""
import re
import sys

B = re.escape(chr(92))
NUM = r"(?!0(?:\.0+)?(?:pt|bp|mm)?(?![0-9.]))[0-9]+(?:\.[0-9]+)?"      # any non-zero number
FILES = ["src/pearson_physics_%s.sty" % n for n in ("tokens", "components", "vectors", "pages")]
RULES = [
    ("type size/leading", B + r"PTSetSize\{" + NUM + r"pt\}|" + B + r"PTSetSize\{[^{}]*(?:\{[^{}]*\})?[^{}]*\}\{" + NUM + r"pt\}|" + B + r"fontsize\{" + NUM),
    ("rule width", B + r"rule\{" + B + r"(?:linewidth|PGFullW|PGMainW|headwidth)\}\{" + NUM + r"pt\}"),
    ("rule width", B + r"hrule height " + NUM + r"pt"),
    ("rule width", r"(?:columnseprule\}\{|columnseprule=|headrulewidth\}\{)" + NUM + r"pt"),
    ("stroke width", r"line width=" + NUM + r"pt"),
    ("box rule", r"boxrule=" + NUM + r"pt"),
    ("box rule", r"borderline (?:north|south|west|east)=\{" + NUM + r"pt\}"),
    ("box padding", r"(?<![A-Za-z])(?:left|right|top|bottom)=" + NUM + r"pt"),
    ("cell padding", r"tabcolsep\}\{" + NUM + r"pt\}"),
    ("arrowhead", r"Stealth\[length=" + NUM),
    ("tab size", B + r"setlength\{" + B + r"PCTab[WHR]\}\{" + NUM),
]
# lines that DEFINE a token are the one place where numbers belong
TOKEN_DEF = re.compile(r"^\s*" + B + r"newcommand\{" + B + r"PT[A-Za-z]+\}\{[^{}]*\}\s*$")


def main():
    fails = 0
    for f in FILES:
        for n, line in enumerate(open(f, encoding="utf-8").read().replace("\r", "").split("\n"), 1):
            code = re.split(r"(?<!\\)%", line)[0]
            if TOKEN_DEF.match(code):
                continue
            hits = [label for label, rx in RULES if re.search(rx, code)]
            if "definecolor" in code and not f.endswith("tokens.sty"):
                hits.append("colour outside tokens")
            for label in sorted(set(hits)):
                fails += 1
                print(f"  FAIL {f}:{n}: literal {label}: {code.strip()[:80]}")
    print("RESULT:", "PASS" if not fails else f"FAIL ({fails})")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

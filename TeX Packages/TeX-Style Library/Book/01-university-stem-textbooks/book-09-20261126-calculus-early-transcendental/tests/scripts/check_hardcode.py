#!/usr/bin/env python3
"""Single source of truth (BP II.3): design values live in calcet-tokens.sty only.

Reports every literal length (bp pt mm cm in em ex mu) in the other class files, except the places declared below.
Exit status 1 if there is any, 0 if there is none.  The report is also written to tests/_build/hardcode.txt.

    python tests/check_hardcode.py [project dir]
"""
import re
import sys
from pathlib import Path

LITERAL = re.compile(r"(?<![#\d.])(\d+(?:\.\d+)?|\.\d+)\s*(bp|pt|mm|cm|in|em|ex|mu)(?![a-zA-Z])")
COMMENT = re.compile(r"(?<!\\)%.*")

# D6 = B (ADR-49): the coordinates INSIDE a vector drawing may stay in the macro that draws it.
DRAWINGS = {
    "calcet-icons.sty": ["calcet@icon@mouse", "calcet@icon@sunrise", "techicon", "calcet@techicon@graph", "calcet@techicon@cas"],
    "calcet-boxes.sty": ["calcet@tri"],                       # the red triangles of an example
    "calcet-exercises.sty": ["calcet@check"],                 # the check mark of Quick Check
    "calcet-floats.sty": ["calcet@captri", "calcetvdots"],    # caption triangles, vertical dots
}
# Not design values: fixed by TeX or LaTeX.  (file, text the line must contain, why)
FIXED = [
    ("calcet.cls", "\\LoadClass[10pt,", "size option of the book class, read before any token exists"),
    ("calcet-layout.sty", "-1in\\relax", "TeX measures the page from (1in, 1in)"),
    ("calcet-toc.sty", "\\dimexpr1in+\\voffset", "TeX measures the page from (1in, 1in)"),
]


def braces(line):
    code = re.sub(r"\\[{}\\%]", "", COMMENT.sub("", line))
    return code.count("{") - code.count("}")


def drawing_lines(lines, name):
    """line numbers (0-based) of the definition of macro `name', found by brace balance"""
    start = re.compile(r"\\(?:newcommand|NewDocumentCommand|def)\*?\{?\\" + re.escape(name) + r"(?![A-Za-z@])"
                       r"|\\expandafter\\def\\csname " + re.escape(name) + r"\\endcsname")
    for i, line in enumerate(lines):
        if start.search(line):
            depth, j = braces(line), i
            while depth > 0 and j + 1 < len(lines):
                j += 1
                depth += braces(lines[j])
            return set(range(i, j + 1))
    raise SystemExit(f"allowed drawing macro \\{name} not found: update the list")


def scan(root):
    """[(file name, line number, [literals], line)] outside the declared places"""
    root = Path(root)
    found = []
    for path in sorted(root.glob("calcet*.sty")) + [root / "calcet.cls"]:
        if path.name == "calcet-tokens.sty":
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        allowed = set()
        for macro in DRAWINGS.get(path.name, []):
            if any(("\\" + macro) in x or ("csname " + macro + "\\endcsname") in x for x in lines):
                allowed |= drawing_lines(lines, macro)
        for i, line in enumerate(lines):
            hits = [m.group(0) for m in LITERAL.finditer(COMMENT.sub("", line))]
            if not hits or i in allowed:
                continue
            if any(path.name == f and text in line for f, text, _ in FIXED):
                continue
            found.append((path.name, i + 1, hits, line.strip()))
    return found


def main(argv):
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    found = scan(root)
    report = [f"{f}:{n}: {', '.join(h)}: {line[:160]}" for f, n, h, line in found]
    report.append(f"hardcoded literal lines outside the allowed places: {len(found)}")
    out = root / "tests" / "_build"
    out.mkdir(parents=True, exist_ok=True)
    (out / "hardcode.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
    print("\n".join(report))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

#!/usr/bin/env python3
"""SSOT lint (blueprint II.3, Token Contract).

Measurements and colour definitions may only appear in igm-tokens.sty and in the
font profile files. The unit 'pt' is forbidden everywhere (specification unit is bp).
A line is exempt only if its comment contains 'lint-ok: <reason>'.
Exit status: 0 clean, 1 violations, 2 usage error.
"""
import pathlib
import re
import sys

TOKEN_FILES = re.compile(r'^(igm-tokens\.sty|igm-fontprofile-[\w-]+\.def)$')
COMMENT = re.compile(r'(?<!\\)%')
MEASURE = re.compile(r'(?<![\w@.#])(-?(?:\d+(?:\.\d*)?|\.\d+))\s*(bp|mm|cm|pt|em|ex|in|pc|sp|dd|cc)(?![a-zA-Z])')
COLOUR = [
    (re.compile(r'\\(definecolor|DefineNamedColor|definecolorset)\b'), 'colour definition'),
    (re.compile(r'\{\s*(rgb|RGB|HTML|cmyk|gray)\s*\}'), 'literal colour model'),
]


def scan(path):
    is_tokens = bool(TOKEN_FILES.match(path.name))
    problems, exempt = [], 0
    for number, raw in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        parts = COMMENT.split(raw, maxsplit=1)
        code, comment = parts[0], parts[1] if len(parts) > 1 else ''
        found = []
        for m in MEASURE.finditer(code):
            if m.group(2) == 'pt':
                found.append(f"unit 'pt' ({m.group(0).strip()})")
            elif not is_tokens and float(m.group(1)) != 0:
                found.append(f'measurement outside the token layer ({m.group(0).strip()})')
        if not is_tokens:
            found += [label for rx, label in COLOUR if rx.search(code)]
        if not found:
            continue
        if 'lint-ok:' in comment:
            exempt += 1
        else:
            problems += [(number, f, code.strip()) for f in found]
    return problems, exempt


def main(argv):
    root = pathlib.Path(argv[1]) if len(argv) > 1 else pathlib.Path(__file__).resolve().parents[1]
    files = sorted(p for p in root.iterdir() if p.suffix in ('.cls', '.sty', '.def'))
    if not files:
        print(f'lint_ssot: no .cls/.sty/.def files in {root}')
        return 2
    total = exempted = 0
    for path in files:
        problems, exempt = scan(path)
        exempted += exempt
        for number, what, code in problems:
            print(f'{path.name}:{number}: {what}: {code[:100]}')
        total += len(problems)
    print(f'lint_ssot: {len(files)} files, {total} violation(s), {exempted} exempted line(s)')
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))

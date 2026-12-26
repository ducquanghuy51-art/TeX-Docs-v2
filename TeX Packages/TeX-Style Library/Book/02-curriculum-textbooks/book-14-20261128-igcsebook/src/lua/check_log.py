#!/usr/bin/env python3
"""Apply the log thresholds of blueprint III.0 to a LaTeX .log file.

Fails on: errors, missing characters, undefined references or control sequences,
overfull boxes wider than --overfull bp, and warnings not matched by the allow list.
Usage: check_log.py FILE.log [--allow allow.json] [--overfull 0.5]
The allow list is a JSON list of regular expressions, or an object with key "log_allow".
Compile with max_print_line=10000 (see latexmkrc) so that messages are not wrapped.
"""
import argparse
import json
import pathlib
import re
import sys

PT_TO_BP = 72 / 72.27


def analyse(text, allow=(), overfull_limit=0.5):
    lines = text.splitlines()
    report = {'errors': [], 'missing_characters': [], 'undefined': [], 'overfull': [], 'warnings': [], 'allowed': []}
    for line in lines:
        if line.startswith('! ') or re.match(r'^(?:\.{0,2}/|[A-Za-z]:/).*?\.(?:tex|sty|cls|def|ltx):\d+: ', line):
            report['errors'].append(line)
        if 'Missing character' in line:
            report['missing_characters'].append(line)
        if re.search(r'undefined on input line|There were undefined references|Undefined control sequence', line):
            report['undefined'].append(line)
        m = re.match(r'^Overfull \\[hv]box \(([\d.]+)pt too (?:wide|high)\)', line)
        if m and float(m.group(1)) * PT_TO_BP > overfull_limit:
            report['overfull'].append(line)
        if re.match(r'^(?:LaTeX|Package|Class|Module)\b.*\bWarning\b', line):
            key = 'allowed' if any(re.search(a, line) for a in allow) else 'warnings'
            report[key].append(line)
    return report


def failed(report):
    return any(report[k] for k in ('errors', 'missing_characters', 'undefined', 'overfull', 'warnings'))


def load_allow(path):
    if not path:
        return []
    data = json.loads(pathlib.Path(path).read_text(encoding='utf-8'))
    return data.get('log_allow', []) if isinstance(data, dict) else data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('log')
    parser.add_argument('--allow')
    parser.add_argument('--overfull', type=float, default=0.5, help='limit in bp')
    args = parser.parse_args()
    text = pathlib.Path(args.log).read_text(encoding='utf-8', errors='ignore')
    report = analyse(text, load_allow(args.allow), args.overfull)
    for key, items in report.items():
        print(f'{key}: {len(items)}')
        if key != 'allowed':
            for item in items[:20]:
                print('   ', item[:200])
    print('check_log:', 'FAIL' if failed(report) else 'PASS')
    return 1 if failed(report) else 0


if __name__ == '__main__':
    sys.exit(main())

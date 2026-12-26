#!/usr/bin/env python3
"""Run the M7 acceptance suite (expected/m7.json). Exit status 0 only if all pass.

Usage: python latex/tests/run_m7.py [--overlay DIR] [--report FILE.json]
--overlay writes, through tools/visual_diff.py, one 300 dpi overlay per replica page.
The overlays contain renderings of the reference book: DIR must lie outside the project.
The reference book in raw/ is only opened to measure.
"""
import argparse
import json
import os
import pathlib
import re
import subprocess
import sys

import pymupdf

TESTS = pathlib.Path(__file__).resolve().parent
LATEX = TESTS.parent
PROJECT = LATEX.parent
BUILD = TESTS / 'build'
sys.path.insert(0, str(LATEX / 'tools'))
sys.path.insert(0, str(TESTS))
import check_log  # noqa: E402
import extract_geometry as geom  # noqa: E402
import replica_compare as rc  # noqa: E402

EXP = json.loads((TESTS / 'expected' / 'm7.json').read_text(encoding='utf-8'))
TOL = EXP['tolerance_bp']
JOB = 'test-m7-integration'
results, report = [], {}


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f'  -- {detail}' if detail else ''))


def build(job, source=None):
    """(exit status, log, number of LaTeX runs)"""
    if source is not None:
        (TESTS / f'{job}.tex').write_text(source, encoding='utf-8')
    try:
        for old in BUILD.glob(job + '.*'):
            old.unlink()
        run = subprocess.run(['latexmk', '-r', str(LATEX / 'latexmkrc'), '-g', f'{job}.tex'], cwd=TESTS,
                             capture_output=True, text=True, errors='ignore', timeout=900)
    finally:
        if source is not None:
            (TESTS / f'{job}.tex').unlink()
    log_file = BUILD / f'{job}.log'
    log = log_file.read_text(encoding='utf-8', errors='ignore') if log_file.exists() else run.stdout
    runs = len(re.findall(r"^Running 'lualatex", run.stdout + run.stderr, re.M))
    return run.returncode, log, runs


def clean(log, allow=()):
    found = check_log.analyse(log, list(EXP['log_allow']) + list(allow))
    return {k: v for k, v in found.items() if k != 'allowed' and v}


def short(text):
    return ' '.join(text.split())


# ---------------------------------------------------------------- 1. the whole book
def check_integration():
    code, log, runs = build(JOB)
    check('test 1: the integration book builds from a clean start', code == 0, f'exit {code}')
    if code:
        return None
    check(f"test 1: settles in at most {EXP['max_latex_runs']} LaTeX runs, no rerun asked for",
          0 < runs <= EXP['max_latex_runs'] and 'Rerun to get' not in log, f'{runs} runs')
    bad = clean(log)
    check('test 1: no errors, no warnings beyond the two of unicode-math, no overfull box', not bad,
          json.dumps(bad)[:500] if bad else '')
    doc = pymupdf.open(BUILD / (JOB + '.pdf'))
    check(f"test 1: at least {EXP['min_integration_pages']} pages",
          doc.page_count >= EXP['min_integration_pages'], f'{doc.page_count} pages')
    texts = [p.get_text() for p in doc]

    def folio(i):
        words = [w for w in doc[i].get_text('words') if 664 < w[3] < 672]
        return words[0][4] if words else ''
    # the contents also hold these words, but the title of the panel comes with its list of chapters
    openers = [i for i, t in enumerate(texts) if re.search(r'^TOPIC \d', t, re.M) and 'Contents' in t
               and 'Introduction' not in t]
    chapters = [folio(i + 2) for i in openers]
    check('three topic spreads, each on an even folio, a chapter two pages later',
          len(openers) == 3 and all(int(folio(i)) % 2 == 0 and int(c) == int(folio(i)) + 2
                                    for i, c in zip(openers, chapters)),
          str([(folio(i), c) for i, c in zip(openers, chapters)]))
    every = ''.join(texts)
    parts = ['Contents', 'Worked examples', 'Student assessment', 'Exercise', 'investigations', 'a short note',
             'A made up story', 'Syllabus', 'Index', 'Numbers and the way we name them']
    check('every component appears in the book', all(w in every for w in parts),
          str([w for w in parts if w not in every]))
    fonts = subprocess.run(['pdffonts', str(BUILD / (JOB + '.pdf'))], capture_output=True, text=True, errors='ignore')
    rows = [r for r in fonts.stdout.splitlines()[2:] if r.strip()]
    loose = [r.split()[0] for r in rows if r.split()[-5] != 'yes']
    check('IV.1: every font is embedded (pdffonts)', rows and not loose, f'{len(rows)} fonts, not embedded {loose}')
    report['integration'] = {'pages': doc.page_count, 'runs': runs, 'fonts': len(rows)}
    return doc


# ---------------------------------------------------------------- 2. the option matrix
def signature(doc, draft):
    """per page: characters and drawings in trim coordinates; shadows, pictures, picture
    frames and crop marks are left out"""
    pages = []
    for number, page in enumerate(doc, 1):
        drawings = page.get_drawings()
        ox, oy, _ = geom.trim_origin(page, drawings)
        chars = sorted((round(c[2][0] - ox, 1), round(c[2][1] - oy, 1), c[0])
                       for s in page.get_texttrace() for c in s['chars']
                       if -1 < c[2][0] - ox < 537 and -1 < c[2][1] - oy < 699)
        shapes = []
        if not draft:
            for d in drawings:
                r = d['rect']
                w = d.get('width') or 0
                if r.x1 - ox < -9 or r.x0 - ox > 545 or r.y1 - oy < -9 or r.y0 - oy > 707:
                    continue
                if abs(w - .25) < .01 or abs(w - 1.25) < .01:          # crop marks
                    continue
                if (d.get('fill_opacity') or 1) < .999 and d['type'] == 'f':   # shadow layers
                    continue
                shapes.append((d['type'], round(r.x0 - ox, 1), round(r.y0 - oy, 1), round(r.x1 - ox, 1),
                               round(r.y1 - oy, 1)))
        pages.append((chars, sorted(shapes)))
    return pages


def differences(a, b, with_shapes):
    moved = []
    if len(a) != len(b):
        return [f'{len(a)} against {len(b)} pages']
    for n, ((ca, sa), (cb, sb)) in enumerate(zip(a, b), 1):
        if len(ca) != len(cb) or any(x[2] != y[2] or abs(x[0] - y[0]) > .15 or abs(x[1] - y[1]) > .15
                                     for x, y in zip(ca, cb)):
            moved.append(f'text p{n}')
        if with_shapes:
            if len(sa) != len(sb) or any(x[0] != y[0] or max(abs(p - q) for p, q in zip(x[1:], y[1:])) > .15
                                         for x, y in zip(sa, sb)):
                moved.append(f'shapes p{n}')
    return moved


def check_matrix(base):
    reference = {False: signature(base, False)}
    reference[True] = [(c, []) for c, _ in reference[False]]
    done = []
    for mode in ('screen', 'print'):
        for links in ('false', 'true'):
            for draft in (False, True):
                if (mode, links, draft) == ('screen', 'false', False):
                    continue
                options = f'mode={mode},links={links}' + (',draft' if draft else '')
                job = f"test-m7-{mode}-{links}-{'draft' if draft else 'final'}"
                code, log, _ = build(job, f'\\PassOptionsToClass{{{options}}}{{igcsebook}}\n\\input{{{JOB}.tex}}\n')
                if code:
                    check(f'test 2: {options} builds', False, f'exit {code}')
                    continue
                doc = pymupdf.open(BUILD / (job + '.pdf'))
                moved = differences(reference[draft], signature(doc, draft), not draft)
                bad = clean(log)
                check(f'test 2: {options}: same trim positions' + (' (text only)' if draft else ' (text, drawings)'),
                      not moved and not bad, str(moved[:5]) + (json.dumps(bad)[:200] if bad else ''))
                done.append(options)
                if mode == 'print' and links == 'false' and not draft:
                    page = doc[0]
                    t, b = page.trimbox, page.bleedbox
                    check('print: TrimBox 535.75 x 697.32, BleedBox 3 mm outside it (GEO-01)',
                          abs(t.width - 535.75) < .05 and abs(t.height - 697.32) < .05
                          and abs((b.width - t.width) / 2 - 8.5) < .05, f'trim {t.width:.2f}x{t.height:.2f}')
                if links == 'true' and mode == 'screen' and not draft:
                    check_bookmarks(doc, log)
                    toc = (BUILD / (job + '.toc')).read_text(encoding='utf-8')
                    anchored = len(re.findall(r'\\contentsline \{(?:igmtopic|chapter|igminvestigation|igmfront|igmback)\}'
                                              r'.*\{[^{}]+\}%?$', toc, re.M))
                    found = sum(len(p.get_links()) for p in doc)
                    check('test 2: links=true: two links (name and page) for every contents line with an anchor',
                          anchored >= 13 and found == 2 * anchored, f'{found} links, {anchored} lines')
    report['matrix'] = done


def check_bookmarks(doc, log):
    marks = doc.get_toc()
    levels = [(m[0], short(m[1])) for m in marks]
    topics = [t for lv, t in levels if lv == 1 and re.match(r'\d ', t)]
    chapters = [t for lv, t in levels if lv == 2 and re.match(r'\d ', t)]
    inv = [t for lv, t in levels if lv == 2 and t.startswith('Topic')]
    sections = [t for lv, t in levels if lv == 3]
    check('bookmarks: topics, below them chapters and investigations, below those sections',
          len(topics) == 3 and len(chapters) == 6 and len(inv) == 3 and len(sections) == 12
          and 'bookmark level for unknown' not in log,
          f'{len(topics)}/{len(chapters)}/{len(inv)}/{len(sections)}')


# ---------------------------------------------------------------- 3. edge cases and wrong input
EDGE = r'''\documentclass{igcsebook}
\begin{document}
\frontmatter\tableofcontents\mainmatter
\topic{Edges}\null
\chapter{An empty chapter}
\chapter{Two chapters in a row}
\chapter{Một tiêu đề chương rất dài bằng tiếng Việt có nhiều dấu chồng như Ầ Ế Ỗ Ở}
ed-1 text.
\section{Một tiêu đề mục rất dài bằng tiếng Việt để kiểm tra việc xuống dòng trong cột thân}
ed-2 text.
\backmatter\printbookindex
\end{document}
'''


def check_edges():
    code, log, _ = build('test-m7-edge', EDGE)
    # the two long-title warnings are the intended answer to a three-line title (ADR-24)
    bad = clean(log, ['igm-index Warning: The index is empty', 'igm-toc Warning: The contents entry',
                      'igm-chapter Warning: The title of chapter 3 takes 3 lines'])
    check('test 3: empty chapter, chapters in a row, long Vietnamese titles, empty index', code == 0 and not bad,
          f'exit {code} ' + (json.dumps(bad)[:300] if bad else ''))
    check('test 3: the empty index says so', 'The index is empty' in log)
    check('test 3: a three-line chapter title is reported (ADR-24)', 'takes 3 lines' in log)
    if code == 0:
        doc = pymupdf.open(BUILD / 'test-m7-edge.pdf')
        text = ''.join(p.get_text() for p in doc)
        check('test 3: Vietnamese titles are set in full', 'tiếng Việt' in text and 'Ỗ' in text)


def check_errors():
    failed = []
    for name, spec in EXP['wrong_input'].items():
        body, wanted = spec[0], spec[1]
        option = f'\\PassOptionsToClass{{{spec[2]}}}{{igcsebook}}\n' if len(spec) > 2 else ''
        code, log, _ = build('test-m7-wrong', option + f'\\documentclass{{igcsebook}}\n\\begin{{document}}\n{body}\n\\end{{document}}\n')
        message = re.sub(r'\n\([\w-]+\)\s+', ' ', log)
        errors = [line for line in message.splitlines() if re.search(r'Error|^! |:\d+: ', line)]
        if code == 0 or not any(wanted in line for line in errors):
            failed.append((name, code, errors[:1]))
    check(f"wrong parameters: {len(EXP['wrong_input'])} cases stop with a message that names the input",
          not failed, str(failed)[:500])
    wrong = []
    for package, kind in EXP['packages'].items():
        code, log, _ = build('test-m7-wrong', f'\\documentclass{{igcsebook}}\n\\usepackage{{{package}}}\n\\begin{{document}}\nx\n\\end{{document}}\n')
        said = re.search(rf"igm-compat {kind.title()}: The package '{package}'", log)
        if not said or (kind == 'error') != (code != 0):
            wrong.append((package, code))
    check('II.2: clashing packages are reported by name (amssymb stops the run)', not wrong, str(wrong))
    code, log, _ = build('test-m7-wrong', '\\documentclass{igcsebook}\n\\geometry{textwidth=300bp}\n\\begin{document}\nx\n\\end{document}\n')
    check('II.2: a change of the page layout in the preamble is reported', 'The page layout was changed' in log)
    code, log, _ = build('test-m7-wrong', '\\documentclass{igcsebook}\n\\usepackage{geometry}\n\\begin{document}\nx\n\\end{document}\n')
    check('II.2: loading geometry again without options changes nothing and stays quiet',
          code == 0 and 'page layout was changed' not in log)


# ---------------------------------------------------------------- 4. replicas
def folios(doc):
    out = {}
    for i, page in enumerate(doc):
        words = [w for w in page.get_text('words') if 664 < w[3] < 672]
        if words and words[0][4].isdigit():
            out.setdefault(int(words[0][4]), i)
    return out


def allowed(item, folio, diff, ref, ours):
    for e in EXP['exceptions']:
        if item in e['items'] and folio in e['folios'] and diff <= e['max']:
            if 'ref' in e and not (e['ref'][0] <= ref[0] <= e['ref'][1] and e['ours'][0] <= ours[0] <= e['ours'][1]):
                continue
            return e['id']
    return None


def check_replicas(overlay):
    books = list((PROJECT / 'raw').glob('ric-*.pdf'))
    check('the reference book is there to be measured', len(books) == 1)
    if len(books) != 1:
        return
    reference = pymupdf.open(books[0])
    totals = {'items': 0, 'within': 0, 'exception': {}, 'not_criterion': 0, 'open': []}
    pages = []
    for job, wanted in EXP['replica_pages'].items():
        code, log, _ = build(job)
        bad = clean(log)
        check(f'test 4: {job} builds cleanly', code == 0 and not bad, f'exit {code} ' + str(bad)[:200] if bad or code else '')
        if code:
            continue
        doc = pymupdf.open(BUILD / (job + '.pdf'))
        where = folios(doc)
        missing = [f for f in wanted if f not in where]
        check(f'test 4: {job} holds the folios asked for', not missing, str(missing))
        for folio in (f for f in wanted if f in where):
            a = rc.furniture(reference[folio + 9], folio)
            b = rc.furniture(doc[where[folio]], folio)
            row = {'folio': folio, 'items': 0, 'within': 0, 'exceptions': [], 'open': [], 'max_within': 0.0}
            for item, (diff, ref, ours) in rc.compare(a, b, folio).items():
                if item in EXP['not_criteria']:
                    totals['not_criterion'] += 1
                    continue
                row['items'] += 1
                if diff is not None and diff <= TOL:
                    row['within'] += 1
                    row['max_within'] = max(row['max_within'], diff)
                    continue
                ident = None if diff is None else allowed(item, folio, diff, ref, ours)
                if ident:
                    row['exceptions'].append((item, ident, round(diff, 2)))
                    totals['exception'][ident] = totals['exception'].get(ident, 0) + 1
                else:
                    row['open'].append((item, None if diff is None else round(diff, 2), str(ref)[:80], str(ours)[:80]))
            totals['items'] += row['items']
            totals['within'] += row['within']
            totals['open'] += [(folio,) + o for o in row['open']]
            pages.append(row)
            if overlay:
                subprocess.run([sys.executable, str(LATEX / 'tools' / 'visual_diff.py'), str(books[0]),
                                str(BUILD / (job + '.pdf')), '--pages', f'{folio + 10}:{where[folio] + 1}',
                                '--overlay', str(overlay)], capture_output=True, text=True)
    report['replica'] = {'pages': pages, 'totals': totals}
    excused = sum(totals['exception'].values())
    check(f"test 4: page furniture of {len(pages)} pages: within {TOL} or a listed exception",
          pages and not totals['open'],
          f"{totals['items']} items: {totals['within']} within, {excused} listed exceptions, "
          f"{len(totals['open'])} unexplained {totals['open'][:4]}")
    # contents pages against the two sample pages: every baseline
    toc = BUILD / 'test-m6-toc-index.pdf'
    code, _, _ = build('test-m6-toc-index')
    if code == 0:
        built = pymupdf.open(toc)
        worst = 0.0
        for page_no in (0, 1):
            def bases(page, number):
                got = sorted(t['baseline'] for t in geom.extract_page(page, number)['texts']
                             if 70 < t['baseline'] < 652 and t['size'] < 20 and t['colour'] != '#FFFFFF')
                out = []
                for v in got:
                    if not out or v - out[-1] > 1:
                        out.append(v)
                return out
            sample = pymupdf.open(next((PROJECT / 'raw').glob('1.*.pdf')))
            a, b = bases(sample[page_no], page_no + 1), bases(built[page_no], page_no + 1)[:None]
            b = b[:len(a)]
            worst = max(worst, max(abs(x - y) for x, y in zip(a, b)) if len(a) == len(b) else 99)
        report['toc_worst'] = worst
        check('test 4: contents iii-iv, every baseline of the two sample pages', worst <= 0.25, f'{worst:.3f}')


# ---------------------------------------------------------------- tokens against the specification
def check_tokens():
    """Colour and type tokens against the tables of the newest CHECKPOINT, read as text; for
    colours also whether the value is really used in a built PDF."""
    spec = sorted((PROJECT / 'design').glob('design_*checkpoint*.md'))[-1].read_text(encoding='utf-8')
    tokens = (LATEX / 'igm-tokens.sty').read_text(encoding='utf-8')
    declared = {}
    for m in re.finditer(r'\__igm_rgb:nn \{ (\w+) \}\s*\{([^}]*)\}\s*%% (COL-\w+)', tokens):
        declared[m[3]] = [float(v) for v in m[2].split(',')]
    for m in re.finditer(r'\__igm_hex:nn \{ (\w+) \}\s*\{\s*([0-9A-F]{6})\s*\}\s*%% (COL-\w+)', tokens):
        declared[m[3]] = [int(m[2][i:i + 2], 16) / 255 for i in (0, 2, 4)]
    pairs = re.findall(r'\{[a-h]\}\{([0-9A-F]{6})\}\{([0-9A-F]{6})\}', tokens)
    used = set()
    for path in BUILD.glob('*.pdf'):
        doc = pymupdf.open(path)
        for page in list(doc)[:70]:
            for d in page.get_drawings():
                for c in (d.get('fill'), d.get('color')):
                    if c and len(c) == 3:
                        used.add(tuple(round(v, 3) for v in c))
            for span in page.get_texttrace():
                if len(span['color']) == 3:
                    used.add(tuple(round(v, 3) for v in span['color']))

    def appears(rgb):
        return any(all(abs(a - b) <= 0.0025 for a, b in zip(rgb, u)) for u in used)
    colours = {}
    for m in re.finditer(r'(?m)^\| (COL-(?:\d\d|T\d)) \|(.*)$', spec):
        ident, cells = m[1], m[2]
        hexes = re.findall(r'`#([0-9A-F]{6})`', cells)
        if ident == 'COL-17':
            have = [h for pair in pairs for h in pair]
            rgbs = [[int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)] for h in have]
            colours[ident] = {'value': have == hexes, 'used': sum(appears(c) for c in rgbs), 'of': len(rgbs)}
            continue
        if not hexes or ident not in declared:
            colours[ident] = {'value': False, 'used': 0, 'of': 1}
            continue
        want = [int(hexes[0][i:i + 2], 16) for i in (0, 2, 4)]
        same_value = all(abs(round(v * 255) - w) <= 1 for v, w in zip(declared[ident], want))
        colours[ident] = {'value': same_value, 'used': int(appears(declared[ident])), 'of': 1}
    roles = {}
    for m in re.finditer(r'\__igm_role:nnnnnn \{([\w-]+)\}\s*\{([\w-]+)\}\{([\d.]+)bp\}\{([\d.]+)bp\}\{\w+\}\{(-?\d+)\}\s*%% (TYP-[\w-]+)', tokens):
        roles.setdefault(m[6].rstrip(':'), (float(m[3]), float(m[4]), int(m[5])))
    types = {}
    for m in re.finditer(r'(?m)^\| (TYP-[A-Z-]+)[^|]*\|([^|]*)\|', spec):
        ident, text = m[1], m[2]
        if ident not in roles:
            continue
        # not the number inside a face name such as 'SC700', nor a tracking value
        size = re.search(r'(?<![−\-\dA-Za-z.])(\d+(?:\.\d+)?)(?:/(\d+(?:\.\d+)?))?', text)
        track = -20 if re.search(r'trk[ *]*−20', text) else 0
        if not size:
            continue
        got = roles[ident]
        wrong = []
        if abs(got[0] - float(size[1])) > .001:
            wrong.append(f'size {got[0]} / {size[1]}')
        lead = size[2] or (re.search(r'leading (\d+)', text) or [None, None])[1]
        if lead and abs(got[1] - float(lead)) > .001:
            wrong.append(f'leading {got[1]} / {lead}')
        if got[2] != track:
            wrong.append(f'tracking {got[2]} / {track}')
        types[ident] = wrong
    bad_value = [k for k, v in colours.items() if not v['value']]
    unused = {k: f"{v['used']}/{v['of']}" for k, v in colours.items() if v['used'] < v['of']}
    check('tokens: every colour of the CHECKPOINT table has its value', len(colours) == 27 and not bad_value,
          f'{len(colours)} colours, wrong {bad_value}')
    check('tokens: size, leading and tracking of the type roles match the CHECKPOINT table',
          len(types) >= 30 and not any(types.values()),
          f'{len(types)} roles, wrong ' + str({k: v for k, v in types.items() if v}))
    report['colours'], report['colour_unused'], report['types'] = colours, unused, types
    print('       colours not seen in any built PDF:', unused or 'none')


# ---------------------------------------------------------------- the project itself
def check_project(overlay):
    lint = subprocess.run([sys.executable, str(LATEX / 'tools' / 'lint_ssot.py'), str(LATEX)],
                          capture_output=True, text=True)
    check('DoD 2: SSOT lint', lint.returncode == 0, lint.stdout.strip().splitlines()[-1])
    sizes = {p.name: len(p.read_text(encoding='utf-8').splitlines()) for p in LATEX.glob('*.sty')}
    check('III.0: every module has at most 350 lines', all(v <= 350 for v in sizes.values()),
          str({k: v for k, v in sizes.items() if v > 350}))
    cls = (LATEX / 'igcsebook.cls').read_text(encoding='utf-8')
    readme = (LATEX / 'README.md').read_text(encoding='utf-8')
    check('interface snapshot: class version 1.0, README with the public API',
          '{1.0}' in cls and 'igcsebook v1.0' in readme)
    commands = set(re.findall(r'`\\([A-Za-z]+)', readme))
    sources = ''.join(p.read_text(encoding='utf-8') for p in list(LATEX.glob('*.sty')) + [LATEX / 'igcsebook.cls'])
    # LaTeX's own commands, names README says are not to be used or not built, and a delimiter
    builtin = {'documentclass', 'frontmatter', 'mainmatter', 'backmatter', 'chapter', 'section', 'linewidth',
               'centering', 'raggedright', 'index', 'geometry', 'tighten', 'task', 'verb', 'figitem', 'begin',
               'item', 'lineskiplimit', 'histvar', 'histop'}
    unknown = sorted(c for c in commands - builtin if not re.search(r'\\' + c + r'(?![A-Za-z])', sources))
    check('README: every command it names exists in the modules', not unknown, str(unknown))
    stray = [str(p.relative_to(LATEX)) for p in LATEX.rglob('*')
             if p.suffix.lower() in ('.pdf', '.png', '.jpg', '.jpeg', '.otf', '.ttf')
             and 'build' not in p.parts and not (p.parent.name == 'assets' and p.suffix == '.png')]
    assets = sorted(p.name for p in (TESTS / 'assets').iterdir())
    check('DoD 6: no picture, PDF or font in the project beyond the three self-made test pictures',
          not stray and assets == ['figure.png', 'photo-spread.png', 'portrait.png'], f'{stray} {assets}')
    control = [p.name for p in list(LATEX.glob('igm*')) + list(TESTS.glob('*.tex'))
               if re.search(r'[\x00-\x08\x0b-\x1f]', p.read_text(encoding='utf-8'))]
    check('no stray control characters in the sources', not control, str(control))
    if overlay:
        check('overlays lie outside the project', PROJECT not in pathlib.Path(overlay).resolve().parents)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--overlay')
    parser.add_argument('--report')
    args = parser.parse_args()
    if args.overlay and PROJECT in pathlib.Path(args.overlay).resolve().parents:
        parser.error('--overlay must point outside the project: overlays show the reference pages')
    base = check_integration()
    if base is not None:
        check_matrix(base)
    check_edges()
    check_errors()
    check_replicas(args.overlay)
    check_tokens()
    check_project(args.overlay)
    for old in BUILD.glob('test-m7-wrong.*'):
        old.unlink()
    passed = sum(ok for _, ok in results)
    print(f'\nM7: {passed}/{len(results)} checks passed')
    report['checks'] = results
    if args.report:
        pathlib.Path(args.report).write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding='utf-8')
    return 0 if passed == len(results) else 1


if __name__ == '__main__':
    sys.exit(main())

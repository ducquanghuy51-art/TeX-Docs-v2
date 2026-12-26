"""Full regression runner (plan-004 Phase 1).

Usage (from the project root):
  python -I tools/run_all.py                       # test the sources in src/
  python -I tools/run_all.py --src archive/2026-11-23_pre-plan-003
  python -I tools/run_all.py --only e01,w01 --engines xelatex
  python -I tools/run_all.py --gate                # also evaluate gate QG-1
All build output goes to a temporary folder; nothing in the project is written
(except --json if given). Exit code 0 only when every case is green
(with --gate: only when every QG-1 target is red for the expected reason).

What it does NOT detect: overlapping vectors/labels inside figures (see
reviews/checklists/figures.md), colour or type choices that differ from the
design specs, and anything on pdfLaTeX for non-English documents.
"""
import argparse
import concurrent.futures as cf
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata

import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BP = 72 / 72.27                      # TeX pt -> PDF bp
INNER, OUTER = 48 * BP, 52 * BP      # page margins (ADR-001)
FOOTER_WORDS = ("Copyright", "Bản quyền")


# ---------------------------------------------------------------- page model
class Page:
    def __init__(self, page):
        self.p = page
        self.w, self.h = page.rect.width, page.rect.height
        self.drawings = page.get_drawings()
        self.lines = [ln for b in page.get_text("dict")["blocks"] for ln in b.get("lines", [])]
        self.words = page.get_text("words")
        # header rule: highest long thin horizontal line near the top
        rules = [d["rect"] for d in self.drawings
                 if d["rect"].width > 300 and d["rect"].height < 1.5 and d["rect"].y0 < 75]
        self.head_y = min(r.y0 for r in rules) if rules else 0
        foot = [ln for ln in self.lines
                if any(k in "".join(s["text"] for s in ln["spans"]) for k in FOOTER_WORDS)
                and ln["bbox"][1] > self.h * 0.85]
        base = [ln["spans"][0]["origin"][1] for ln in foot]
        self.foot_y = min(ln["bbox"][1] for ln in foot) if foot else None
        self.foot_boxes = [ln["bbox"] for ln in self.lines if any(abs(ln["spans"][0]["origin"][1] - b) < 0.6 for b in base)]

    def body_words(self):
        bottom = self.foot_y if self.foot_y else self.h
        return [w for w in self.words if w[1] > self.head_y and w[3] <= bottom + 1]

    def body_drawings(self):
        bottom = self.foot_y if self.foot_y else self.h
        return [d for d in self.drawings
                if d["rect"].width < self.w - 5 and d["rect"].y0 > self.head_y + 1.5 and d["rect"].y1 <= bottom]


# ---------------------------------------------------------------- detectors
def chk_visible(pages):
    out = []
    for i, pg in enumerate(pages, 1):
        limit = pg.foot_y if pg.foot_y else pg.h
        infoot = lambda w: any(w[0] >= f[0] - 0.5 and w[2] <= f[2] + 0.5 and w[1] >= f[1] - 0.5 and w[3] <= f[3] + 0.5 for f in pg.foot_boxes)
        bad_t = [w for w in pg.words
                 if (w[3] > limit + 1 and not (pg.foot_y and w[1] >= pg.foot_y - 1) and not infoot(w)) or w[3] > pg.h + 0.5]
        bad_d = [d for d in pg.drawings if d["rect"].y1 > limit + 1 and d["rect"].height < pg.h - 20]
        if bad_t or bad_d:
            low = max([w[3] for w in bad_t] + [d["rect"].y1 for d in bad_d])
            out.append(f"visible p{i}: {len(bad_t)} word(s), {len(bad_d)} drawing(s) below the text area (lowest y={low:.0f}, page {pg.h:.0f})")
    return out


def chk_blank(pages):
    out = []
    for i, pg in enumerate(pages, 1):
        words = pg.body_words()
        if any("NEXTPAGE" in w[4] for w in words):
            continue
        if len(words) < 3 and not pg.p.get_images():
            out.append(f"blank p{i}: near-blank page ({len(words)} body words)")
    return out[:6] + ([f"blank: {len(out) - 6} more near-blank page(s)"] if len(out) > 6 else [])


def chk_markers(pages, lo, hi):
    seen = set()
    for pg in pages:
        limit = (pg.foot_y if pg.foot_y else pg.h) + 1
        for w in pg.words:
            m = re.search(r"MK(\d{3})", w[4])
            if m and w[3] <= limit and w[3] <= pg.h and 0 <= w[0] and w[2] <= pg.w:
                seen.add(int(m.group(1)))
    lost = [n for n in range(lo, hi + 1) if n not in seen]
    if lost:
        return [f"markers: {len(lost)} of {hi - lo + 1} not visible inside the text area (first MK{lost[0]:03d})"]
    return []


def chk_parity(pages, oneside):
    for i, pg in enumerate(pages, 1):
        hit = [w for w in pg.words if w[4].startswith("MAINCOL")]
        if not hit:
            continue
        x0 = hit[0][0]
        odd = oneside or (i % 2 == 1)
        text_w = pg.w - INNER - OUTER
        edge = INNER if odd else OUTER + (0.310 + 0.035) * text_w
        if not (edge - 5 <= x0 <= edge + 18):
            return [f"parity{'_oneside' if oneside else ''} p{i}: main column starts at x={x0:.0f}, expected about {edge:.0f}"] \
                if not oneside else [f"parity_oneside p{i}: main column starts at x={x0:.0f}, expected about {edge:.0f}"]
    if not any(w[4].startswith("MAINCOL") for pg in pages for w in pg.words):
        return ["parity: marker MAINCOL not found"]
    return []


def chk_head_one_line(pages):
    out = []
    for i, pg in enumerate(pages, 1):
        ys = sorted({round(ln["spans"][0]["origin"][1]) for ln in pg.lines if pg.head_y and ln["bbox"][3] <= pg.head_y + 0.5})
        groups = [y for k, y in enumerate(ys) if k == 0 or y - ys[k - 1] > 3]
        if len(groups) > 1:
            out.append(f"head_one_line p{i}: running head uses {len(groups)} lines")
    return out


def chk_last_no_cream(pages):
    pg = pages[-1]
    if any(d.get("fill") and d["rect"].width > pg.w - 5 and d["rect"].height > pg.h - 5 for d in pg.drawings):
        return ["last_page_no_cream: full-page background leaked onto the last page"]
    return []


def chk_widths(pages):
    out = []
    for i, pg in enumerate(pages, 1):
        d = pg.body_drawings()
        if not d:
            out.append(f"widths p{i}: no box drawing found")
            continue
        extent = max(x["rect"].x1 for x in d) - min(x["rect"].x0 for x in d)
        full = pg.w - INNER - OUTER
        if extent > 0.655 * full + 3:
            out.append(f"widths p{i}: component spans {extent:.0f}bp = {100 * extent / full:.0f}% of the text width (main column is 65.5%)")
    if len(pages) < 3:
        out.append(f"widths: expected 3 pages, got {len(pages)}")
    return out


def chk_eqnum(pages):
    pg = pages[0]
    right = pg.w - OUTER
    xs = [w[2] for w in pg.words if re.fullmatch(r"\(1\.\d+\)", w[4])]
    if len(xs) < 5:
        return [f"eqnum: expected 5 equation numbers, found {len(xs)}"]
    off = [x for x in xs if abs(x - right) > 3]
    if off:
        return [f"eqnum: {len(off)} of {len(xs)} numbers not flush with the right edge {right:.0f} (right ends: {', '.join(f'{x:.0f}' for x in xs)})"]
    return []


def _lines(pg):
    bottom = pg.foot_y if pg.foot_y else pg.h
    return [ln for ln in pg.lines if ln["bbox"][1] > pg.head_y and ln["bbox"][3] <= bottom + 1]


def chk_main_flow(pages):
    """Every page that carries long row text must set it on the correct (mirrored) side."""
    out, checked = [], 0
    for i, pg in enumerate(pages, 1):
        long = [ln for ln in _lines(pg) if ln["bbox"][2] - ln["bbox"][0] > 200]
        if len(long) < 3:
            continue
        checked += 1
        x0 = min(ln["bbox"][0] for ln in long)
        edge = INNER if i % 2 == 1 else OUTER + 0.345 * (pg.w - INNER - OUTER)
        if not (edge - 2.5 <= x0 <= edge + 3):
            out.append(f"main_flow p{i}: long lines start at x={x0:.1f}, main column edge is {edge:.1f}")
    return out if checked >= 2 else out + [f"main_flow: only {checked} page(s) carried long text"]


def chk_two_columns(pages):
    """D07:112-114: the solution must run on from the left column into the right one.
    Fixture contract: MK001-008 are the prompt, MK009 and up belong to the solution."""
    for pg in pages:
        for w in pg.words:
            m = re.match(r"MK(\d{3})", w[4])
            if m and int(m.group(1)) >= 9 and w[0] < pg.w / 2 - 100:
                return []
    return ["two_columns: no solution text ever appears in the left column (prompt | solution are locked apart)"]


def chk_continued(pages):
    """Pages on which the example goes on must carry the label; its last page must not."""
    having = [i for i, pg in enumerate(pages, 1) if any(w[4] == "Continued" for w in pg.words)]
    marked = [i for i, pg in enumerate(pages, 1) if any(re.match(r"MK\d{3}", w[4]) for w in pg.words)]
    if len(marked) < 2:
        return [f"continued: the example does not break across pages (marker pages {marked})"]
    if having != marked[:-1]:
        return [f"continued: label on pages {having}, expected {marked[:-1]}"]
    return []


def chk_orphan_rule(pages):
    """A 1.2pt navy example rule must never be the last thing on a page."""
    out = []
    for i, pg in enumerate(pages, 1):
        for d in pg.body_drawings():
            r, col = d["rect"], d.get("color") or d.get("fill")
            thick = max(r.height, d.get("width") or 0)
            navy = col and abs(col[0] - 0.059) < 0.02 and abs(col[1] - 0.239) < 0.02 and abs(col[2] - 0.369) < 0.02
            if navy and r.width > 400 and 1.0 < thick < 1.35 and not any(w[1] > r.y1 for w in pg.body_words()):
                out.append(f"orphan_rule p{i}: example rule at y={r.y0:.0f} has no text below it")
    return out[:5]


def chk_cream_all_but_last(pages):
    def cream(pg):
        return any(d.get("fill") and d["rect"].width > pg.w - 5 and d["rect"].height > pg.h - 5 for d in pg.drawings)
    miss = [i for i, pg in enumerate(pages[:-1], 1) if not cream(pg)]
    return [f"cream_all_but_last: summary page(s) {miss} lack the cream background"] if miss else []


def chk_running_heads(pages):
    """Fixture contract: HEADAAA is marked on page 1, HEADBBB on the page with 'New section text'."""
    switch = next((i for i, pg in enumerate(pages, 1) if "New section text" in pg.p.get_text()), None)
    got = []
    for pg in pages:
        top = " ".join(sp["text"] for ln in pg.lines if pg.head_y and ln["bbox"][3] <= pg.head_y + 0.5 for sp in ln["spans"])
        m = re.findall(r"HEAD(?:AAA|BBB)", top)
        got.append(m[0] if m else "-")
    if switch is None:
        return ["running_heads: switch page not found"]
    want = ["HEADAAA"] * (switch - 1) + ["HEADBBB"] * (len(pages) - switch + 1)
    return [] if got == want else [f"running_heads: per page {got}, expected {want}"]


def chk_columns(pages, firsts):
    """Independent columns: on the first page each column's first marker must appear, left to right."""
    pos = {}
    for w in pages[0].words:
        m = re.match(r"MK(\d{3})", w[4])
        if m and int(m.group(1)) in firsts:
            pos[int(m.group(1))] = w[0]
    if len(pos) != len(firsts):
        return [f"columns: first markers {firsts} not all on page 1 (found {sorted(pos)})"]
    xs = [pos[n] for n in firsts]
    if any(b - a < 100 for a, b in zip(xs, xs[1:])):
        return [f"columns: first markers are not in separate columns left to right (x = {[round(x) for x in xs]})"]
    out = []
    for i, pg in enumerate(pages, 1):                       # later pages keep every column in its own lane
        for w in pg.words:
            m = re.match(r"MK(\d{3})", w[4])
            if m:
                col = max(k for k, f in enumerate(firsts) if int(m.group(1)) >= f)
                if abs(w[0] - xs[col]) > 60:
                    out.append(f"columns p{i}: MK{m.group(1)} left its column (x={w[0]:.0f}, column starts at {xs[col]:.0f})")
    return out[:4]


# ---------------------------------------------------------------- style measurements (design specs)
def _spans(pg):
    return [s for ln in pg.lines for s in ln["spans"]]


def _span(pages, text):
    for pg in pages:
        for s in _spans(pg):
            if text in s["text"]:
                return pg, s
    return None, None


def _hex(c):
    return "#%02X%02X%02X" % tuple(int(round(v * 255)) for v in c) if c else None


def _near(out, label, got, want, tol, unit="pt"):
    if got is None or abs(got - want) > tol:
        out.append(f"style: {label} is {'missing' if got is None else f'{got:.2f}{unit}'}, spec {want}{unit}")


def _type(out, pages, text, label, size=None, family=None, bold=None, italic=None):
    pg, s = _span(pages, text)
    if s is None:
        out.append(f"style: {label} text '{text}' not found")
        return None, None
    if size is not None:
        _near(out, label + " size", s["size"] / BP, size, 0.12)
    if family and family not in s["font"]:
        out.append(f"style: {label} is set in {s['font']}, spec {family}")
    if bold is not None and ("Bold" in s["font"]) != bold:
        out.append(f"style: {label} weight is {s['font']}, spec {'bold' if bold else 'regular'}")
    if italic is not None and (("Italic" in s["font"]) or s["font"].rstrip().endswith("It")) != italic:
        out.append(f"style: {label} slant is {s['font']}, spec {'italic' if italic else 'upright'}")
    return pg, s


def style_table(pages):
    out = []
    _type(out, pages, "Table 1", "table label", 9.5, "SourceSans", True)
    _type(out, pages, "Using Significant Figures", "table name", 9.5, "SourceSans", True)
    pg, head = _type(out, pages, "Operation", "header cell", 8.8, "SourceSans", True)
    _, cell = _type(out, pages, "SINGLELINE", "data cell", 8.5, "SourceSans", False)
    _type(out, pages, "Note:", "'Note:' word", 8.2, "SourceSans", True)
    _type(out, pages, "In this book", "note text", 8.2, "SourceSans", False)
    if not head or not cell:
        return out
    if sum(s["text"].count("Note:") for s in _spans(pg)) != 1:
        out.append("style: the word 'Note:' must appear exactly once")
    fills = [d for d in pg.drawings if d.get("fill") and d["rect"].width > 40]
    hf = [d["rect"] for d in fills if _hex(d["fill"]) == "#1B5E80" and d["rect"].height > 5]
    _near(out, "header row height", (hf[0].height / BP) if hf else None, 20, 0.8)
    row = [d["rect"] for d in fills if _hex(d["fill"]) in ("#EBF5F8", "#F5FAFC") and d["rect"].y0 <= cell["origin"][1] <= d["rect"].y1]
    if row:
        h = row[0].height / BP
        _near(out, "single-line row height (7pt padding)", h, 22.4, 1.6)
        x_left = min(r["rect"].x0 for r in fills if _hex(r["fill"]) in ("#EBF5F8", "#F5FAFC"))
        _, first = _span(pages, "ROWONE")
        _near(out, "cell side padding", (first["bbox"][0] - x_left) / BP, 8, 0.6)
    else:
        out.append("style: no row band under the first data cell")
    _, last = _span(pages, "LASTWORD")
    if last:
        rules = sorted(d["rect"].y0 for d in pg.drawings
                       if _hex(d.get("fill") or d.get("color")) in ("#8FBED1", "#1B5E80") and d["rect"].width > 40
                       and d["rect"].height < 2 and d["rect"].y0 > last["origin"][1])
        gap = (rules[0] - last["bbox"][3]) / BP if rules else None
        if gap is None or gap < 4:
            out.append(f"style: padding under the last line of a tall cell is {'?' if gap is None else f'{gap:.1f}pt'}, spec about 7pt")
    thick = [round(max(d["rect"].height, d.get("width") or 0) / BP, 2) for d in pg.drawings
             if _hex(d.get("fill") or d.get("color")) == "#8FBED1" and d["rect"].width > 40]
    if not thick or any(abs(t - 0.6) > 0.05 for t in thick):
        out.append(f"style: row separators are {sorted(set(thick))}pt, spec 0.6pt")
    return out


def style_components(pages):
    out = []
    pg = pages[0]
    # strategy box: topic in regular sans, bar about 20pt (D05:63, 84)
    _, topic = _type(out, pages, "TOPICNAME", "strategy topic", 9.5, "SourceSans", False)
    if topic:
        bar = [d["rect"] for d in pg.drawings if _hex(d.get("fill")) == "#1B5E80" and d["rect"].y0 <= topic["origin"][1] <= d["rect"].y1]
        _near(out, "strategy title bar height", (bar[0].height / BP) if bar else None, 20, 0.8)
    # worked example (D07:58, 62, 68)
    _type(out, pages, "EXAMPLENAME", "example name", 10, "SourceSans", True)
    _type(out, pages, "Example 1.1", "example label", 10, "SourceSans", True)
    _type(out, pages, "Continued", "Continued label", 8.5, "SourceSans", True, True)
    strokes = []
    for d in pg.drawings:
        r = d["rect"]
        if _hex(d.get("color")) == "#E03C1F" and 2 < r.width < 30 and 2 < r.height < 30:
            strokes.append(math.degrees(math.atan2(r.height, r.width)))
    if len(strokes) != 3 or any(not 45 <= a <= 60 for a in strokes):
        out.append(f"style: unit-cancel strokes at {[round(a) for a in strokes]} degrees, need three between 45 and 60")
    # test band: question on the heading line, no side rule (D09:79, 115)
    _, h = _span(pages, "Test Your Understanding of Section 1.5")
    _, q = _span(pages, "QUESTIONSTART")
    if not h or not q or abs(h["origin"][1] - q["origin"][1]) > 0.6:
        out.append("style: the question does not start on the Test Your Understanding heading line")
    # sub-section heading (D06:71)
    _type(out, pages, "SUBHEADING", "sub-section heading", 11.2, "SourceSans", True)
    # Frontiers sidebar (D06:111-121)
    _, name = _type(out, pages, "MICHAEL", "researcher name", 10.5, "SourceSans", True)
    _type(out, pages, "AFFILIATION", "affiliation", 8.5, "SourceSans", False, True)
    _type(out, pages, "SIDEBODY", "sidebar body", 8.6, "SourceSans", False)
    for pg in pages:
        box = [d["rect"] for d in pg.drawings if _hex(d.get("fill")) == "#EEF3F6" and d["rect"].width > 100]
        pic = [d["rect"] for d in pg.drawings if _hex(d.get("fill")) == "#CBD5E1" and 30 < d["rect"].width < 90 and d["rect"].height > 40]
        if box and pic:
            inner = box[0].width / BP - 20 - 2 * 2.845 - 1.5   # side padding, 1mm boxsep, frame
            _near(out, "portrait share of the box interior", 100 * (pic[0].width / BP) / inner, 42, 1.5, "%")
            _near(out, "portrait height/width", pic[0].height / pic[0].width, 4 / 3, 0.03, "")
            _near(out, "sidebar width (ADR-016: 31% grid)", 100 * box[0].width / (pg.w - INNER - OUTER), 31, 0.6, "%")
            break
    else:
        out.append("style: Frontiers box or portrait not found")
    return out


# ---------------------------------------------------------------- page templates (design_01..03, 11, 12)
def _find(pg, text, exact=False):
    for s in _spans(pg):
        if (s["text"].strip() == text) if exact else (text in s["text"]):
            return s
    return None


def _headtext(pg):
    spans = [s for s in _spans(pg) if s["origin"][1] < 56 * BP]
    spans.sort(key=lambda s: s["bbox"][0])
    return re.sub(r"\s+", " ", " ".join(s["text"] for s in spans)).strip(), spans


def _folio_foot(pg, n):
    return next((s for s in _spans(pg) if s["origin"][1] > pg.h - 60 and s["text"].strip() == str(n)), None)


def style_heads(pages):
    out = []
    if len(pages) != 11:
        out.append(f"heads: {len(pages)} pages, the fixture needs exactly 11")
    want = {1: None, 2: "2 Detailed Contents", 3: None, 4: "4 CHAPTER 1 Alpha Title", 5: "1.1 First topic 5",
            6: "6 CHAPTER 1 Alpha Title", 7: "1.1 First topic 7", 8: None, 9: "Exercises 9", 10: "10 Appendix A Units"}
    left, right = {True: INNER, False: OUTER}, {True: OUTER, False: INNER}
    for i, pg in enumerate(pages, 1):
        text, spans = _headtext(pg)
        odd = i % 2 == 1
        if i in want:
            if want[i] is None:
                if text or pg.head_y:
                    out.append(f"heads p{i}: special page must have no running head or rule, found '{text}'")
            elif text != want[i]:
                out.append(f"heads p{i}: '{text}', expected '{want[i]}'")
        if spans:
            x0, x1 = min(s["bbox"][0] for s in spans), max(s["bbox"][2] for s in spans)
            if x0 < left[odd] - 1.5 or x1 > pg.w - right[odd] + 1.5:
                out.append(f"heads p{i}: head runs from x={x0:.0f} to {x1:.0f}, outside the text width")
            if odd and abs(x1 - (pg.w - right[odd])) > 2:
                out.append(f"heads p{i}: name and folio must end at the outer (right) edge")
            if not odd and abs(x0 - left[odd]) > 2:
                out.append(f"heads p{i}: folio and name must start at the outer (left) edge")
            if len({round(s["origin"][1]) for s in spans}) > 1:
                out.append(f"heads p{i}: running head is not on one line")
            folio = next((s for s in spans if s["text"].strip() == str(i)), None)
            if not folio or "Bold" not in folio["font"] or abs(folio["size"] / BP - 10.5) > 0.15:
                out.append(f"heads p{i}: folio must be sans bold 10.5pt")
    for i in (3, 8):
        if i <= len(pages):
            pg, s = pages[i - 1], _folio_foot(pages[i - 1], i)
            if not s or "Bold" not in s["font"]:
                out.append(f"heads p{i}: bold folio missing at the foot of a special page")
            elif (i % 2 == 1 and s["bbox"][0] < pg.w / 2) or (i % 2 == 0 and s["bbox"][0] > pg.w / 2):
                out.append(f"heads p{i}: foot folio is not on the outer side")
    if len(pages) >= 4 and _folio_foot(pages[3], 4):
        out.append("heads p4: a normal page must not repeat the folio at the foot")
    return out


def style_opener(pages):
    out = []
    if len(pages) != 2:
        return [f"opener: {len(pages)} pages, expected 2"]
    for i, pg in enumerate(pages, 1):
        odd = i == 1
        L = INNER if odd else OUTER
        full = pg.w - INNER - OUTER
        main_x = L + (0.32 * full if odd else 0)
        side_x = L + (0 if odd else 0.72 * full)
        hero = [d["rect"] for d in pg.drawings if _hex(d.get("fill")) == "#CBD5E1" and d["rect"].width > pg.w - 2 and d["rect"].height > 200]
        if not hero:
            out.append(f"opener p{i}: no hero covering the full page width")
            continue
        h = hero[0]
        if h.y0 > 0.5 or h.x0 > 0.5 or abs(h.height - 0.42 * pg.h) > 1:
            out.append(f"opener p{i}: hero box {h.x0:.0f},{h.y0:.0f} height {h.height:.0f}; must bleed top and sides, 42% = {0.42 * pg.h:.0f}")
        tab = [d["rect"] for d in pg.drawings if _hex(d.get("fill")) == "#EEF1F4"]
        if not tab or tab[0].y0 > 0.8 or (odd and abs(tab[0].x1 - pg.w) > 0.8) or (not odd and tab[0].x0 > 0.8):
            out.append(f"opener p{i}: number tab must touch the top and the outer page edge")
        num = next((s for s in _spans(pg) if s["text"].strip() == str(i) and s["size"] / BP > 60), None)
        if not num:
            out.append(f"opener p{i}: 70pt chapter numeral not found")
        else:
            if "Bold" in num["font"]:
                out.append(f"opener p{i}: numeral weight {num['font']}, spec Regular or Medium")
            if tab:
                mid = num["origin"][1] - 0.32 * num["size"]          # visual middle of a lining figure
                low = mid - (tab[0].y0 + tab[0].y1) / 2
                cx = (num["bbox"][0] + num["bbox"][2]) / 2
                if abs(cx - (tab[0].x0 + tab[0].x1) / 2) > 14:
                    out.append(f"opener p{i}: numeral centre x={cx:.0f} is not in the tab ({tab[0].x0:.0f}..{tab[0].x1:.0f})")
                if not 1 <= low <= 16:
                    out.append(f"opener p{i}: numeral middle is {low:.0f}pt below the tab centre, spec slightly below (1..16)")
        title = _find(pg, "ALPHA" if odd else "DELTA")
        if not title:
            out.append(f"opener p{i}: upper-case chapter title not found")
        else:
            _near(out, f"opener p{i} title size", title["size"] / BP, 24, 0.2)
            if "Bold" not in title["font"]:
                out.append(f"opener p{i}: title must be sans bold")
            gap = (title["origin"][1] - 0.66 * title["size"] - h.y1) / BP
            if not 12 <= gap <= 26:
                out.append(f"opener p{i}: gap hero to title is {gap:.0f}pt, spec about 18pt")
            n = next((s for s in _spans(pg) if s["text"].strip() == str(i) and 20 < s["size"] / BP < 30), None)
            tx = title["bbox"][0]
            if odd:
                if abs(tx - main_x) > 3:
                    out.append(f"opener p{i}: title starts at {tx:.0f}, text column is {main_x:.0f}")
                if n:
                    out.append(f"opener p{i}: the odd page must not repeat the number before the title")
            elif not n or abs(n["bbox"][0] - main_x) > 3 or abs(n["origin"][1] - title["origin"][1]) > 0.6:
                out.append(f"opener p{i}: even page needs the red number before the title, same line, at the text column edge")
        goals = _find(pg, "LEARNING")
        if not goals or abs(goals["bbox"][0] - side_x) > 3:
            out.append(f"opener p{i}: LEARNING GOALS at x={goals['bbox'][0] if goals else -1:.0f}, expected {side_x:.0f} (ADR-017)")
        if not _find(pg, "By studying this chapter"):
            out.append(f"opener p{i}: lead-in line 'By studying this chapter ...' missing")
        dots = [d["rect"] for d in pg.drawings if _hex(d.get("fill")) == "#E03C1F" and 2.8 <= d["rect"].width <= 4.2
                and abs(d["rect"].width - d["rect"].height) < 0.3 and any(it[0] == "c" for it in d["items"])]
        if len(dots) != 2:
            out.append(f"opener p{i}: {len(dots)} round bullets of about 3.5pt, expected 2")
        goalrules = [d for d in pg.drawings if _hex(d.get("color") or d.get("fill")) == "#B8C2CC" and d["rect"].height < 1.2 and 80 < d["rect"].width < 0.35 * full]
        if len(goalrules) < 2:
            out.append(f"opener p{i}: need rules above and below the goals block, found {len(goalrules)}")
        vr = [d["rect"] for d in pg.drawings if _hex(d.get("color") or d.get("fill")) == "#CBD5E1" and d["rect"].width < 1.2 and d["rect"].height > 80]
        gx = L + (0.30 if odd else 0.70) * full
        if not vr or abs(vr[0].x0 - gx) > 4:
            out.append(f"opener p{i}: vertical gutter rule near x={gx:.0f} missing")
        if _headtext(pg)[0].replace(str(i), "").strip() and any(s["origin"][1] < 40 and s["size"] < 12 for s in _spans(pg)):
            out.append(f"opener p{i}: opener must not carry a running head")
    return out


def style_contents(pages):
    out = []
    allt = [(pg, s) for pg in pages for s in _spans(pg)]
    def first(text):
        return next(((pg, s) for pg, s in allt if text in s["text"]), (None, None))
    def colour(s):
        return "#%06X" % s["color"]
    def want(text, label, hexcol=None, size=None, bold=None):
        pg, s = first(text)
        if not s:
            out.append(f"contents: {label} '{text}' not found")
            return pg, s
        if hexcol and colour(s) != hexcol:
            out.append(f"contents: {label} colour {colour(s)}, spec {hexcol}")
        if size:
            _near(out, f"contents {label} size", s["size"] / BP, size, 0.15)
        if bold is not None and ("Bold" in s["font"]) != bold:
            out.append(f"contents: {label} weight {s['font']}")
        return pg, s
    for i, pg in enumerate(pages, 1):
        if _find(pg, "AFTERTOC") and "Contents" in _headtext(pg)[0]:
            out.append(f"contents p{i}: running head '{_headtext(pg)[0]}' leaked onto the page after the contents")
    if len(pages) != 3:
        out.append(f"contents: {len(pages)} pages, expected 3 (brief, detailed, text): a stray page was produced or lost")
    want("BRIEF CONTENTS", "brief title", "#0F3D5E", 24, True)
    want("Preface", "brief front matter")
    want("Mechanics", "brief part", "#0F3D5E", 12.5, True)
    want("BRIEFCHAPTER", "brief chapter name", "#1A1A1A", 9.5)
    want("1070", "brief chapter page", "#1E7898")
    want("About the Authors", "front matter")
    want("CHAPNAMEALPHA", "chapter name", "#1E7898", 9.5, True)
    want("901", "chapter page", "#1E7898", None, True)
    pg, sec = want("Section title 1", "section name", "#1E293B", 8.5, False)
    if any("Page vi" in s["text"] for _, s in allt):
        out.append("contents: the stray 'Page vi' line is not in the design")
    if not pg:
        return out
    rule = [d["rect"] for d in pg.drawings if _hex(d.get("color") or d.get("fill")) == "#CBD5E1" and d["rect"].width < 1.2 and d["rect"].height > 100]
    if not rule:
        out.append("contents: column rule #CBD5E1 not found")
        return out
    mid = rule[0].x0
    part = _find(pg, "MECHANICS")
    top = min((s for s in _spans(pg) if s["bbox"][0] > mid and s["origin"][1] > 56 * BP), key=lambda s: s["origin"][1], default=None)
    if part and top:
        d = abs(part["origin"][1] - top["origin"][1])
        if d > 0.5:
            out.append(f"contents: first baselines of the two columns differ by {d:.1f}pt (max 0.5)")
    thick = [round((d.get("width") or d["rect"].height) / BP, 1) for d in pg.drawings
             if _hex(d.get("color") or d.get("fill")) == "#0F3D5E" and 100 < d["rect"].width < pg.w / 2 and d["rect"].height < 2]
    if not any(1.0 <= t <= 1.5 for t in thick):
        out.append(f"contents: part rule 1.0-1.5pt navy missing (found {thick})")
    if any(_hex(d.get("color") or d.get("fill")) == "#0F3D5E" and d["rect"].width > 0.7 * pg.w and d["rect"].height < 2 for p in pages for d in p.drawings):
        out.append("contents: there must be no full-width rule under the contents title")
    return out


def style_endmatter(pages):
    out = []
    s1 = pages[0]
    kicker, big = _find(s1, "CHAPTER 1", True), _find(s1, "SUMMARY", True)
    if not kicker or not big or kicker["origin"][1] >= big["origin"][1] - 8:
        out.append("endmatter: summary header must be 'CHAPTER 1' above 'SUMMARY' on two lines")
    else:
        _near(out, "summary kicker size", kicker["size"] / BP, 10, 0.15)
        _near(out, "summary title size", big["size"] / BP, 24, 0.2)
        r = [d for d in s1.drawings if _hex(d.get("color") or d.get("fill")) == "#0F3D5E" and d["rect"].width > 400
             and d["rect"].y0 > big["origin"][1]]
        t = (r[0].get("width") or r[0]["rect"].height) / BP if r else None
        _near(out, "rule under the summary header", t, 1.0, 0.08)
    right = s1.w - OUTER
    ends = [w[2] for w in s1.words if re.fullmatch(r"\(1\.1[01]\)", w[4])]
    if len(ends) != 2 or any(abs(x - right) > 1.5 for x in ends):
        out.append(f"endmatter: equation numbers end at {[round(x) for x in ends]}, right edge is {right:.0f}")
    pg = next((p for p in pages if _find(p, "term01")), None)
    if not pg:
        return out + ["endmatter: key terms not found"]
    xs = sorted({round(w[0]) for w in pg.words if re.fullmatch(r"term\d\d,", w[4])})
    if len(xs) != 2:
        out.append(f"endmatter: key terms use {len(xs)} sub-column(s), expected 2")
    kt = _find(pg, "Key Terms")
    if not kt:
        out.append("endmatter: heading 'Key Terms' in title case not found")
    else:
        _near(out, "Key Terms heading size", kt["size"] / BP, 10.5, 0.15)
    _, ts = _span(pages, "term01")
    _near(out, "key term size", ts["size"] / BP if ts else None, 8, 0.15)
    q = next((s for s in _spans(pg) if s["text"].strip() == "?"), None)
    if not q or abs(q["size"] / BP - 18) > 0.3 or "#%06X" % q["color"] not in ("#E03C1F", "#C8321A"):
        out.append("endmatter: red 18pt '?' beside the opening answer is missing")
    ah = _find(pg, "Answer to Chapter Opening")
    if ah and kt and abs(ah["origin"][1] - kt["origin"][1]) > 12:
        out.append(f"endmatter: answer column heading is {ah['origin'][1] - kt['origin'][1]:.0f}pt below the 'Key Terms' heading (the columns must start together)")
    first = _find(pg, "OPENANSWER")
    if q and first and abs(q["origin"][1] - first["origin"][1]) > 2:
        out.append(f"endmatter: '?' baseline differs from the first answer line by {q['origin'][1] - first['origin'][1]:.1f}pt")
    if not ah or "Bold" not in ah["font"]:
        out.append("endmatter: bold heading of the opening answer missing")
    lead = next((s for p in pages for s in _spans(p) if "assigned homework" in s["text"]), None)
    if not lead or not ("Italic" in lead["font"] or lead["font"].endswith("It")):
        out.append("endmatter: italic MasteringPhysics lead line under PROBLEMS missing")
    for p in pages:
        start = _find(p, "PROBSTART")
        if not start:
            continue
        _near(out, "problem text size (8.8 nominal, EB Garamond Scale=1.1)", start["size"] / BP, 8.8 * 1.1, 0.15)
        full = p.w - INNER - OUTER
        col = [ln for ln in _lines(p) if abs(ln["bbox"][0] - start_x(p, start)) < 3 and ln["bbox"][1] >= start["bbox"][1] - 2]
        edge = start_x(p, start) + 0.312 * full
        short = [ln for ln in col[:6] if abs(ln["bbox"][2] - edge) > 2.5]
        if len(col) < 6 or short:
            out.append(f"endmatter: problem text is not justified ({len(short)} of the first {min(len(col), 6)} lines miss the column edge)")
        break
    else:
        out.append("endmatter: first problem not found")
    return out


def start_x(pg, span):
    odd = pg.p.number % 2 == 0
    return INNER if odd else OUTER


def style_sweep(pages):
    out = []
    for i, pg in enumerate(pages, 1):
        words = [w for w in pg.words if w[1] > 20 and (not pg.foot_y or w[3] <= pg.foot_y + 1) and not w[4].isdigit()]
        if len(words) < 2:
            out.append(f"sweep p{i}: summary page without any row text (stray closing rule or blank page)")
    return out[:5]


def style_sample(pages):
    """QG-6: at least 10 pages; no heading stranded at the foot of a column; the three
    problem columns of every full page end close to each other (closes U-06)."""
    out = []
    if len(pages) < 10:
        out.append(f"sample: only {len(pages)} pages, need at least 10")
    full_checked = 0
    for i, pg in enumerate(pages, 1):
        lines = _lines(pg)
        left = INNER if i % 2 == 1 else OUTER
        width = pg.w - INNER - OUTER
        # headings: sans bold lines of at least 10.8pt that are not problem numbers
        for ln in lines:
            sp = ln["spans"][0]
            if "Bold" in sp["font"] and "Sans" in sp["font"] and sp["size"] / BP >= 11 and len(sp["text"].strip()) > 3:
                x0, x1, y = ln["bbox"][0], ln["bbox"][2], ln["bbox"][3]
                below = [o for o in lines if o["bbox"][1] >= y - 1 and o["bbox"][0] < x1 + 60 and o["bbox"][2] > x0]
                if len(below) < 2:
                    out.append(f"sample p{i}: heading '{sp['text'][:30]}' is stranded at the foot of its column")
        probs = [ln for ln in lines if abs(ln["spans"][0]["size"] / BP - 9.68) < 0.2]
        cols = [[ln for ln in probs if abs(ln["bbox"][0] - (left + k * 0.344 * width)) < 45] for k in range(3)]
        if all(len(c) > 25 for c in cols) and i < len(pages):
            full_checked += 1
            ends = [max(ln["bbox"][3] for ln in c) for c in cols]
            if max(ends) - min(ends) > 3 * 11 * BP:
                out.append(f"sample p{i}: problem columns end {max(ends) - min(ends):.0f}pt apart (limit: three lines)")
    if full_checked == 0:
        out.append("sample: no full three-column problem page to measure")
    return out[:8]


def style_examplefoot(pages):
    out = []
    for i, pg in enumerate(pages, 1):
        lines = _lines(pg)
        for d in pg.drawings:                       # closing rule: navy, 0.75pt, full width
            r = d["rect"]
            if _hex(d.get("color")) == "#0F3D5E" and r.width > 400 and abs((d.get("width") or 0) / BP - 0.75) < 0.1:
                if not any(ln["bbox"][3] <= r.y0 + 1 for ln in lines):
                    out.append(f"examplefoot p{i}: closing rule with no example text above it")
        head = next((ln for ln in lines if ln["spans"][-1]["text"].strip() == "(MP)" or ln["spans"][0]["text"].strip() == "(MP)"), None)
        if head:                                    # body starts close under the title, both columns level
            y = head["spans"][0]["origin"][1]
            under = [ln for ln in lines if ln["spans"][0]["origin"][1] > y + 5]
            mid = pg.w / 2 - 6
            left = min((ln["spans"][0]["origin"][1] for ln in under if ln["bbox"][0] < mid - 100), default=None)
            right = min((ln["spans"][0]["origin"][1] for ln in under if ln["bbox"][0] > mid - 15), default=None)
            if left and left - y > 22:
                out.append(f"examplefoot p{i}: {left - y:.1f}pt from the title baseline to the first body line (max 22)")
            if left and right and abs(left - right) > 1.2:
                out.append(f"examplefoot p{i}: first lines of the two columns differ by {abs(left - right):.1f}pt")
        lab = next((w for w in pg.words if w[4] == "Continued"), None)
        if lab:
            hit = [w for w in pg.words if w is not lab and w[4] != "Continued" and not (pg.foot_y and w[1] >= pg.foot_y - 1)
                   and w[2] > lab[0] and w[0] < lab[2] and w[3] > lab[1] + 0.5 and w[1] < lab[3] - 0.5]
            if hit:
                out.append(f"examplefoot p{i}: text '{hit[0][4]}' collides with the Continued label")
    return out[:6] + ([f"examplefoot: {len(out) - 6} more"] if len(out) > 6 else [])


def style_probheads(pages):
    out, seen = [], 0
    for i, pg in enumerate(pages, 1):
        lines = _lines(pg)
        for ln in lines:
            if not ln["spans"][0]["text"].startswith("Section group"):
                continue
            seen += 1
            x0, y1 = ln["bbox"][0], ln["bbox"][3]
            below = [o for o in lines if o["bbox"][1] >= y1 - 1 and abs(o["bbox"][0] - x0) < 40]
            if len(below) < 2:
                out.append(f"probheads p{i}: '{ln['spans'][0]['text']}' has {len(below)} line(s) under it in its column")
    if seen < 10:
        out.append(f"probheads: only {seen} headings found")
    return out[:6]


# ---------------------------------------------------------------- figures (plan-004 Phase 7)
FIG_ORDER = ['1.2', '1.8', '1.12', '1.13', '1.14', '1.33', '1.34', '1.35', '1.36', '1.37', '1.38', 'S1', 'S2', 'S3', 'S4', 'S5']
# widest a figure may be without being shrunk (TeX pt): margin / problem column, full width, summary column
FIG_LIMIT = dict({k: 154.2 for k in FIG_ORDER[:3] + FIG_ORDER[5:11]}, **{'1.13': 497.6, '1.14': 497.6},
                 **{k: 241.3 for k in FIG_ORDER[11:]})


def _segments(d):
    """straight pieces of one drawing (curves are sampled)"""
    out = []
    for it in d["items"]:
        if it[0] == "l":
            out.append(((it[1].x, it[1].y), (it[2].x, it[2].y)))
        elif it[0] == "c":
            p0, p1, p2, p3 = [(q.x, q.y) for q in it[1:5]]
            pts = [tuple((1 - u) ** 3 * p0[k] + 3 * (1 - u) ** 2 * u * p1[k] + 3 * (1 - u) * u ** 2 * p2[k] + u ** 3 * p3[k]
                         for k in (0, 1)) for u in [i / 16 for i in range(17)]]
            out += list(zip(pts, pts[1:]))
        elif it[0] == "re":
            r = it[1]
            c = [(r.x0, r.y0), (r.x1, r.y0), (r.x1, r.y1), (r.x0, r.y1), (r.x0, r.y0)]
            out += list(zip(c, c[1:]))
    return out


def _seg_hits_box(a, b, box, pad):
    x0, y0, x1, y1 = box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad
    n = max(2, int(math.dist(a, b) / 0.4) + 1)
    for i in range(n + 1):
        x, y = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n
        if x0 < x < x1 and y0 < y < y1:
            return True
    return False


def _labels(pg):
    out = []
    for ln in pg.lines:
        for s in ln["spans"]:
            t = s["text"].strip()
            if not t or t.startswith("W[") or all(unicodedata.combining(c) or c in "⃗→ˆ^" for c in t):
                continue
            x0, x1 = s["bbox"][0], s["bbox"][2]
            top, bot = s["origin"][1] - 0.62 * s["size"], s["origin"][1] + 0.04 * s["size"]
            out.append((t, (x0 + 0.5, top, x1 - 0.5, bot), s))
    return out


def _white(c):
    return c is not None and min(c) > 0.96


def fig_collisions(pg):
    """a label must not be cut by a line or touched by an arrow head"""
    out = []
    labels = _labels(pg)
    for d in pg.drawings:
        stroke = d.get("color") if "s" in d["type"] else None
        head = d["type"] == "f" and d["rect"].width < 9 and d["rect"].height < 9
        if not head and (stroke is None or _white(stroke)):
            continue
        half = (d.get("width") or 0) / 2 if stroke is not None else 0
        segs = _segments(d)
        for t, box, s in labels:
            if any(_seg_hits_box(a, b, box, half - 0.15) for a, b in segs):
                out.append(f"label '{t[:18]}' is cut by a line near ({box[0]:.0f},{box[1]:.0f})")
    return sorted(set(out))


def fig_crowding(pg):
    """two labels must not be printed on top of each other"""
    out, labels = [], _labels(pg)
    for i, (t, a, s) in enumerate(labels):
        for u, b, v in labels[i + 1:]:
            dx = min(a[2], b[2]) - max(a[0], b[0])
            dy = min(a[3], b[3]) - max(a[1], b[1])
            if dx > 1.2 and dy > 1.5:
                out.append(f"labels '{t[:12]}' and '{u[:12]}' overlap near ({a[0]:.0f},{a[1]:.0f})")
    return out


def fig_overlaps(pg):
    """two vectors must not be drawn on top of each other: each needs a visible tail and tip"""
    shafts = []
    for k, d in enumerate(pg.drawings):
        if "s" in d["type"] and (d.get("width") or 0) >= 1.4 * BP and not _white(d.get("color")) and (d.get("width") or 0) < 2.5:
            shafts += [(k, a, b) for a, b in _segments(d) if len(d["items"]) <= 2 and math.dist(a, b) > 4]
    out = []
    for i, (k, a, b) in enumerate(shafts):
        L = math.dist(a, b)
        ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        for m, c, e in shafts[i + 1:]:
            if m == k:
                continue
            off = [abs((q[0] - a[0]) * -uy + (q[1] - a[1]) * ux) for q in (c, e)]
            if max(off) > 1.2:
                continue
            t = sorted((q[0] - a[0]) * ux + (q[1] - a[1]) * uy for q in (c, e))
            common = min(L, t[1]) - max(0, t[0])
            if common > 2:
                out.append(f"two vectors share {common:.0f}pt of the same line near ({a[0]:.0f},{a[1]:.0f})")
    return sorted(set(out))


def _circle(p, q, r):
    ax, ay, bx, by, cx, cy = *p, *q, *r
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(d) < 1e-6:
        return None
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return ux, uy


def fig_angles(pg):
    """every printed angle must equal the sweep of an arc drawn in the figure"""
    sweeps = []
    for d in pg.drawings:
        if d["type"] != "s" or not d["items"] or any(i[0] != "c" for i in d["items"]):
            continue
        segs = _segments(d)
        pts = [segs[0][0]] + [b for _, b in segs]
        c = _circle(pts[0], pts[len(pts) // 2], pts[-1])
        if not c:
            continue
        total = 0.0
        for u, v in zip(pts, pts[1:]):
            a = math.atan2(u[1] - c[1], u[0] - c[0])
            b = math.atan2(v[1] - c[1], v[0] - c[0])
            total += (b - a + math.pi) % (2 * math.pi) - math.pi
        sweeps.append(abs(math.degrees(total)))
    out = []
    for word in pg.p.get_text("words"):        # the degree sign is a separate span but the same word
        m = re.fullmatch("([0-9]+(?:[.][0-9]+)?)[°∘]", "".join(c for c in word[4] if not unicodedata.combining(c)))
        if m:
            t = word[4]
            want = float(m.group(1))
            # the arrow head shortens the drawn arc a little
            if not any(-1 <= want - got <= 24 and want - got <= max(9, 0.2 * want) for got in sweeps):
                out.append(f"angle label {t}: no arc with that sweep (arcs: {', '.join(f'{x:.0f}' for x in sweeps)})")
    return out


def _text(pg):
    t = " ".join(s["text"] for s in _spans(pg) if not s["text"].startswith("W["))
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", t))


FIG_WORDS = {
    '1.2': ['Spin', 'Air resistance', 'and wind', 'Gravitational force', 'Direction', 'of motion',
            'Gravitational force on', 'is constant', 'A real cricket ball', 'idealised model'],
    '1.8': ['135', '424', 'circumference', 'diameter'],
    '1.14': ['Method 1', 'Method 2'],
}
# vector letters each panel of 1.13 must carry (D10 blueprint 3); panels are fifths of the width
PANEL_LETTERS = ['ABC', 'ABCDR', 'ABCER', 'ABCR', 'ABCR']


def style_figures(pages):
    out = []
    if len(pages) != len(FIG_ORDER):
        return [f"figures: {len(pages)} pages, expected {len(FIG_ORDER)}"]
    for name, pg in zip(FIG_ORDER, pages):
        msgs = []
        m = re.search(r"W\[([\d.]+)pt\]", pg.p.get_text())
        if not m:
            msgs.append("width marker missing")
        elif float(m.group(1)) > FIG_LIMIT[name] + 0.05:
            msgs.append(f"natural width {float(m.group(1)):.1f}pt exceeds the column ({FIG_LIMIT[name]}pt): it would be shrunk")
        for t, box, s in _labels(pg):
            size = s["size"] / BP
            script = len(t) <= 2 and size < 6.9
            if size < (6.0 if script else 7.0) - 0.05:
                msgs.append(f"label '{t[:12]}' is {size:.2f}pt")
        msgs += fig_collisions(pg) + fig_crowding(pg) + fig_overlaps(pg) + fig_angles(pg)
        text = _text(pg)
        for w in FIG_WORDS.get(name, []):
            if w not in text:
                msgs.append(f"missing text '{w}'")
        if name == '1.2' and 'Weight' in text:
            msgs.append("(b) must read 'Gravitational force on ball is constant', not 'Weight'")
        if name == '1.8':
            blue = [s for s in _spans(pg) if "#%06X" % s["color"] == "#0077B6" and len(s["text"]) > 8]
            if len(blue) < 2:
                msgs.append("blue explanation text (#0077B6) missing")
            dots = [d for d in pg.drawings if _hex(d.get("color")) == "#0077B6" and d.get("dashes") not in (None, "[] 0")]
            if len(dots) < 2:
                msgs.append("two dotted callouts in #0077B6 expected")
            else:
                top = min(s["bbox"][1] for s in blue) if blue else 0
                loose = [d for d in dots if blue and abs(max(it[-1].y if it[0] != "re" else d["rect"].y1 for it in d["items"]) - top) > 7
                         and abs(d["rect"].y1 - top) > 7]
                if loose:
                    msgs.append(f"{len(loose)} dotted callout(s) do not start at the explanation text")
            lead = [d for d in pg.drawings if _hex(d.get("color")) == "#1A1A1A" and abs((d.get("width") or 0) - 0.5 * BP) < 0.08
                    and d["rect"].width < 0.3 and d["rect"].height > 6]
            if len(lead) < 2:
                msgs.append(f"two straight vertical leader lines 0.5pt expected, found {len(lead)}")
        if name == '1.13':
            x0 = min(d["rect"].x0 for d in pg.drawings)
            cell = 174 * 72 / 25.4 / 5
            left = INNER
            for k, want in enumerate(PANEL_LETTERS):
                got = [t for t, box, s in _labels(pg) if left + k * cell <= (box[0] + box[2]) / 2 < left + (k + 1) * cell and box[1] > 56 * BP + 14]
                letters = ["".join(c for c in unicodedata.normalize("NFKD", t) if c.isascii() and c.isalpha()) for t in got]
                miss = [c for c in want if c not in letters]
                if miss:
                    msgs.append(f"panel ({'abcde'[k]}) lacks the label(s) {', '.join(miss)}")
        out += [f"figure {name}: {x}" for x in msgs[:4]] + ([f"figure {name}: {len(msgs) - 4} more"] if len(msgs) > 4 else [])
    return out


def style_caption(pages):
    out = []
    pg = pages[0]
    for key, lead in (("CAPAUTO", "1.1"), ("CAPMANUAL", "Figure 1.33"), ("CAPNEXT", "1.34")):
        s = _find(pg, key)
        if not s:
            out.append(f"caption: {key} not found")
            continue
        _near(out, f"caption {key} size", s["size"] / BP, 8.5, 0.15)
        num = next((x for x in _spans(pg) if x["text"].strip() == lead and abs(x["origin"][1] - s["origin"][1]) < 0.6), None)
        if not num or "Bold" not in num["font"] or "#%06X" % num["color"] != "#0F3D5E":
            out.append(f"caption: '{lead}' must be bold navy on the first line of {key}")
        if "Bold" in s["font"] or "#%06X" % s["color"] != "#1A1A1A":
            out.append(f"caption: description of {key} must be regular ink")
    return out


def style_showcase(pages):
    """BUG-32: readable sizes, no unsupported claims, no two lines of text printed over each other."""
    out = []
    for i, pg in enumerate(pages, 1):
        for s in _spans(pg):
            t = s["text"].strip()
            size = s["size"] / BP
            if t and size < 6.0 - 0.05:
                out.append(f"showcase p{i}: '{t[:20]}' is {size:.1f}pt (min 6)")
            if "100%" in t or "100 %" in t:
                out.append(f"showcase p{i}: unsupported '100%' claim")
        lines = [ln for ln in pg.lines if "".join(s["text"] for s in ln["spans"]).strip()]
        boxes = []
        for ln in lines:
            sp = max(ln["spans"], key=lambda s: len(s["text"].strip()))
            if len(sp["text"].strip()) < 4:
                continue
            y = sp["origin"][1]
            boxes.append((sp["bbox"][0], y - 0.55 * sp["size"], sp["bbox"][2], y, sp["text"]))
        for k, a in enumerate(boxes):
            for b in boxes[k + 1:]:
                if min(a[2], b[2]) - max(a[0], b[0]) > 4 and min(a[3], b[3]) - max(a[1], b[1]) > 1.5:
                    out.append(f"showcase p{i}: '{a[4][:18]}' and '{b[4][:18]}' are printed over each other")
    return out[:8]


def chk_refs(pages, spec):
    text = "".join(pg.p.get_text() for pg in pages).replace(chr(10), "").replace(chr(160), " ")
    out = []
    for item in spec.split(","):
        key, want = item.split("=")
        want = want.replace("~", " ")
        got = re.search(r"R\[" + key + r"=(.*?)\]", text)
        if not got or got.group(1).strip() != want:
            out.append(f"refs: {key} printed '{got.group(1) if got else '?'}', expected '{want}'")
    return out


# ---------------------------------------------------------------- build & evaluate
def build(case, engine, work, out_root):
    job = f"{case['id']}_{engine}"
    outdir = os.path.join(out_root, job)
    os.makedirs(outdir, exist_ok=True)
    tex = os.path.join(ROOT, case["tex"])
    if case["tex"].startswith("src/"):
        tex = os.path.join(ROOT, case["tex"])          # the test source; style files come from TEXINPUTS
    local = os.path.join(outdir, os.path.basename(tex))
    shutil.copy(tex, local)
    env = dict(os.environ, TEXINPUTS=".;" + os.path.join(work, "src").replace("\\", "/") + "//;")
    for _ in range(case.get("passes", 2)):
        try:
            subprocess.run([engine, "-interaction=nonstopmode", f"-jobname={job}", os.path.basename(local)],
                           cwd=outdir, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=400)
        except subprocess.TimeoutExpired:
            return job, outdir, "timeout"
    return job, outdir, None


def evaluate(case, job, outdir, fail):
    if fail:
        return [f"compile: {fail}"]
    logp, pdfp = os.path.join(outdir, job + ".log"), os.path.join(outdir, job + ".pdf")
    if not os.path.exists(logp):
        return ["compile: no log produced"]
    log = open(logp, encoding="utf-8", errors="replace").read()
    errors = [ln for ln in log.split("\n") if ln.startswith("!")]
    checks = case["checks"]
    reasons = []
    clear = [c for c in checks if c.startswith("clear_error:")]
    if clear:                       # content that cannot fit must fail loudly and name the macro
        name = clear[0].split(":")[1]
        flat = log.replace(chr(10), "")
        if not re.search(r"! Package pearson_physics_\w+ Error: " + re.escape(chr(92) + name), flat):
            reasons.append(f"clear_error: no package error naming {chr(92)}{name} ({len(errors)} other error(s))")
        return reasons
    single = [c for c in checks if c.startswith("one_error:")]
    if single:
        text = single[0].split(":", 1)[1]
        if len(errors) != 1:
            return [f"one_error: {len(errors)} errors, expected exactly one" + (f" (first: {errors[0][:90]})" if errors else "")]
        flat = re.sub(r"\s+", " ", re.sub(r"\n\([A-Za-z_]+\)\s+", " ", log))
        return [] if text in flat else [f"one_error: the error does not say '{text}'"]
    want = [c for c in checks if c.startswith("expect_error:")]
    if want:
        text = want[0].split(":", 1)[1]
        return [] if any(text in e for e in errors) else [f"expect_error: no error containing '{text}' ({len(errors)} error(s))"]
    if "bad_arg" in checks:
        if not errors and not re.search(r"(Package|Class) pearson_physics\w* (Warning|Error)", log):
            reasons.append("bad_arg: invalid argument accepted silently (no error, no package warning)")
        return reasons
    if "compile" in checks and errors:
        reasons.append(f"compile: {len(errors)} error(s), first: {errors[0][:90]}")
    if "vbox" in checks:
        m = re.findall(r"Overfull \\vbox \(([0-9.]+)pt", log)
        if m:
            reasons.append(f"vbox: {len(m)} Overfull \\vbox, worst {max(map(float, m)):.1f}pt")
    if "hbox" in checks:
        m = re.findall(r"Overfull \\hbox \(([0-9.]+)pt", log)
        if m:
            reasons.append(f"hbox: {len(m)} Overfull \\hbox, worst {max(map(float, m)):.1f}pt")
    if not os.path.exists(pdfp):
        return reasons + ["compile: no PDF produced"]
    doc = pymupdf.open(pdfp)
    pages = [Page(p) for p in doc]
    for c in checks:
        if c == "visible":
            reasons += chk_visible(pages)
        elif c == "blank":
            reasons += chk_blank(pages)
        elif c.startswith("markers:"):
            lo, hi = map(int, c.split(":")[1].split("-"))
            reasons += chk_markers(pages, lo, hi)
        elif c == "parity":
            reasons += chk_parity(pages, False)
        elif c == "parity_oneside":
            reasons += chk_parity(pages, True)
        elif c.startswith("ref:"):
            want = c.split(":")[1]
            text = "".join(p.p.get_text() for p in pages).replace("\n", "")
            got = re.search(r"REFVALUE\[(.*?)\]", text)
            if not got or got.group(1).strip() != want:
                reasons.append(f"ref: \\ref printed '{got.group(1) if got else '?'}', expected '{want}'")
        elif c == "head_one_line":
            reasons += chk_head_one_line(pages)
        elif c == "last_page_no_cream":
            reasons += chk_last_no_cream(pages)
        elif c == "main_flow":
            reasons += chk_main_flow(pages)
        elif c == "two_columns":
            reasons += chk_two_columns(pages)
        elif c == "continued":
            reasons += chk_continued(pages)
        elif c == "orphan_rule":
            reasons += chk_orphan_rule(pages)
        elif c == "cream_all_but_last":
            reasons += chk_cream_all_but_last(pages)
        elif c == "running_heads":
            reasons += chk_running_heads(pages)
        elif c.startswith("columns:"):
            reasons += chk_columns(pages, [int(x) for x in c.split(":")[1].split(",")])
        elif c.startswith("probe_lacks:"):
            _, key, text = c.split(":", 2)
            found = dict(re.findall(r"PROBE ([\w-]+)=([^\r\n]*)", log))
            if key not in found or text in found[key]:
                reasons.append(f"probe: {key} is '{found.get(key, '?').strip()}', it must not contain '{text}'")
        elif c.startswith("probe:"):
            found = dict(re.findall(r"PROBE ([\w-]+)=([^\r\n]*)", log))
            for item in c.split(":", 1)[1].split(","):
                k, v = item.split("=")
                if found.get(k, "?").strip() != v:
                    reasons.append(f"probe: {k} is '{found.get(k, '?').strip()}', expected '{v}'")
        elif c in ("no_footer", "has_footer"):
            has = any(pg.foot_y for pg in pages)
            if has != (c == "has_footer"):
                reasons.append(f"{c}: copyright footer {'present' if has else 'missing'}")
        elif c.startswith("stroke:"):
            seen = set()
            for pg in pages:
                for d in pg.drawings:
                    r = d["rect"]
                    for v in (d.get("width"), r.height if r.height < 8 else None, r.width if r.width < 8 else None):
                        if v:
                            seen.add(round(v / BP, 1))          # PDF bp -> TeX pt
            for item in c.split(":", 2)[2].split(","):
                name, val = item.split("=")
                if not any(abs(v - float(val)) <= 0.051 for v in seen):
                    reasons.append(f"stroke: no line of the overridden {name} width {val}pt in the output")
        elif c.startswith("tabwidth:"):
            want = float(c.split(":")[1]) * BP
            if not any(abs(d["rect"].width - want) < 1.5 for d in pages[0].drawings):
                reasons.append(f"tabwidth: chapter tab does not follow the overridden width {c.split(':')[1]}pt")
        elif c == "style:heads":
            reasons += style_heads(pages)
        elif c == "style:opener":
            reasons += style_opener(pages)
        elif c == "style:contents":
            reasons += style_contents(pages)
        elif c == "style:endmatter":
            reasons += style_endmatter(pages)
        elif c == "style:sweep":
            reasons += style_sweep(pages)
        elif c == "style:sample":
            reasons += style_sample(pages)
        elif c == "style:examplefoot":
            reasons += style_examplefoot(pages)
        elif c == "style:probheads":
            reasons += style_probheads(pages)
        elif c == "style:figures":
            reasons += style_figures(pages)
        elif c == "style:caption":
            reasons += style_caption(pages)
        elif c.startswith("no_log:"):
            if c.split(":", 1)[1] in log.replace(chr(10), ""):
                reasons.append(f"log: unwanted message containing \"{c.split(":", 1)[1]}\"")
        elif c == "style:showcase":
            reasons += style_showcase(pages)
        elif c == "style:table":
            reasons += style_table(pages)
        elif c == "style:components":
            reasons += style_components(pages)
        elif c.startswith("refs:"):
            reasons += chk_refs(pages, c.split(":", 1)[1])
        elif c == "widths":
            reasons += chk_widths(pages)
        elif c == "eqnum":
            reasons += chk_eqnum(pages)
    return reasons


def run_audits(work):
    res = {}
    for name in ("token_audit", "type_audit", "api_audit", "literal_audit"):
        r = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", name + ".py")],
                           cwd=work, capture_output=True, text=True, encoding="utf-8", errors="replace")
        bad = [ln.strip() for ln in r.stdout.split("\n") if re.match(r"\s*(FAIL|MISSING)\b|.*->\s*FAIL", ln)]
        reasons = [f"{name}: {len(bad)} failing item(s); first: {bad[0][:100]}"] if bad else []
        if r.returncode and not bad:
            reasons = [f"{name}: exit code {r.returncode}: {(r.stderr or r.stdout).strip()[-120:]}"]
        res[name] = reasons
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="src", help="folder holding the four pearson_physics_*.sty files")
    ap.add_argument("--only", help="comma-separated case ids")
    ap.add_argument("--engines", help="comma-separated engines to keep")
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--out", help="build folder (default: new temporary folder)")
    ap.add_argument("--json", help="write results to this file")
    ap.add_argument("--gate", action="store_true", help="evaluate gate QG-1 (targets must be red)")
    ap.add_argument("--baseline", help="JSON of allowed red checks; any other red check is a regression (gate QG-2)")
    a = ap.parse_args()
    spec = json.load(open(os.path.join(ROOT, "tests", "cases.json"), encoding="utf-8"))

    out_root = os.path.abspath(a.out) if a.out else tempfile.mkdtemp(prefix="pp_runall_")
    if os.path.normcase(out_root + os.sep).startswith(os.path.normcase(ROOT + os.sep)):
        sys.exit("--out must be outside the project folder")
    work = os.path.join(out_root, "_work")
    shutil.rmtree(work, ignore_errors=True)
    src = os.path.abspath(os.path.join(ROOT, a.src))
    os.makedirs(os.path.join(work, "src"))
    stys = [f for f in os.listdir(src) if re.fullmatch(r"pearson_physics_\w+\.sty", f)]
    if len(stys) != 4:
        sys.exit(f"{src}: expected 4 style files, found {len(stys)}")
    for f in stys:
        shutil.copy(os.path.join(src, f), os.path.join(work, "src", f))
    figs = os.path.join(src, "figures")
    shutil.copytree(figs if os.path.isdir(figs) else os.path.join(ROOT, "src", "figures"), os.path.join(work, "src", "figures"))
    shutil.copytree(os.path.join(ROOT, "api"), os.path.join(work, "api"))

    want = set(a.only.split(",")) if a.only else None
    keep = set(a.engines.split(",")) if a.engines else None
    jobs = []
    for case in spec["cases"]:
        if want and case["id"] not in want:
            continue
        engines = ["pdflatex"] if case["engines"] == "pdf" else ["xelatex", "lualatex"] + (["pdflatex"] if case["engines"] == "all3" else [])
        jobs += [(case, e) for e in engines if not keep or e in keep]

    results = {}
    with cf.ThreadPoolExecutor(max_workers=a.jobs) as pool:
        futs = {pool.submit(build, c, e, work, out_root): (c, e) for c, e in jobs}
        for fut in cf.as_completed(futs):
            c, e = futs[fut]
            try:
                job, outdir, fail = fut.result()
                results[(c["id"], e)] = evaluate(c, job, outdir, fail)
            except Exception as exc:                       # a crashing detector must never look green
                results[(c["id"], e)] = [f"harness: {type(exc).__name__}: {exc}"]
    audits = {} if want else run_audits(work)

    print(f"sources: {os.path.relpath(src, ROOT)}   build folder: {out_root}")
    red = 0
    order = [c["id"] for c in spec["cases"]]
    for (cid, eng), reasons in sorted(results.items(), key=lambda kv: (order.index(kv[0][0]), kv[0][1])):
        red += bool(reasons)
        bugs = ",".join(next(c for c in spec["cases"] if c["id"] == cid)["bugs"])
        print(f"{'RED  ' if reasons else 'green'} {cid:5s} {eng:9s} {('[BUG ' + bugs + ']') if bugs else ''}")
        for r in reasons:
            print(f"        - {r}")
    for name, reasons in audits.items():
        red += bool(reasons)
        print(f"{'RED  ' if reasons else 'green'} audit {name}")
        for r in reasons:
            print(f"        - {r}")
    total = len(results) + len(audits)
    print(f"SUMMARY: {total - red} green, {red} red of {total}")
    if a.json:
        json.dump({"src": a.src, "cases": {f"{k[0]}/{k[1]}": v for k, v in sorted(results.items())}, "audits": audits},
                  open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    if a.baseline:
        allowed = json.load(open(os.path.join(ROOT, a.baseline), encoding="utf-8"))["allowed_red"]
        now = {f"{k[0]}/{k[1]}": v for k, v in results.items()}
        now.update({"audit/" + k: v for k, v in audits.items()})
        new, gone = [], []
        for key, reasons in sorted(now.items()):
            kinds = {re.match(r"[a-z_]+", r).group(0) for r in reasons}
            extra = kinds - set(allowed.get(key, []))
            if extra:
                new.append(f"{key}: {', '.join(sorted(extra))}")
            if key in allowed and not kinds:
                gone.append(key)
        print()
        print("BASELINE CHECK (only listed checks may be red)")
        for n in new:
            print("  REGRESSION", n)
        for g in gone:
            print("  now green (remove from baseline):", g)
        print("BASELINE:", "FAIL" if new else "PASS", f"({len(new)} regression(s), {len(gone)} newly green)")
        return 1 if new else 0
    if not a.gate:
        return 1 if red else 0
    print("\nGATE QG-1 (each target must be RED for the expected reason, on every engine run)")
    ok_all = True
    for g in spec["gate_qg1"]:
        per_engine = {}
        for (cid, eng), reasons in results.items():
            if re.fullmatch(g["case"], cid):
                broken = any(r.startswith(("compile:", "harness:")) for r in reasons)   # a broken build proves nothing
                hit = not broken and any(re.search(g["reason"], r) for r in reasons)
                per_engine[eng] = per_engine.get(eng, False) or hit
        ok = bool(per_engine) and all(per_engine.values())
        ok_all &= ok
        detail = " ".join(f"{e}={'red' if v else 'NOT-RED'}" for e, v in sorted(per_engine.items())) or "not run"
        print(f"  {'ok  ' if ok else 'MISS'} {g['target']:14s} {detail}")
    print("GATE QG-1:", "PASS" if ok_all else "FAIL")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())

"""All checks.  A check returns (passed, detail).  Raising pdflib.Missing means "could not measure" = ERROR.

ids: G-xx golden coordinates (plan II.1) | GUARD-* behaviour that works today and must survive
     BUG-xx / ADD-01 the defect is gone | INV-* invariants of every batch
Reference numbers live in golden.json; this file holds only how to measure them.
"""
import re
from pathlib import Path

import pdflib as L

CHECKS = []


def check(cid, bug=None):
    def wrap(fn):
        CHECKS.append((cid, bug, fn))
        return fn
    return wrap


def near(measured, expected, tol):
    return abs(measured - expected) <= tol


def compare(pairs, tol):
    """pairs: [(label, measured, expected)] -> (all ok, text)"""
    bad = [f"{n}={m:.2f} (ref {e})" for n, m, e in pairs if not near(m, e, tol)]
    shown = ", ".join(f"{n}={m:.2f}" for n, m, _ in pairs)
    return (not bad, shown if not bad else "off: " + "; ".join(bad))


def rect_where(page, pred, what):
    hits = [r for r in L.shapes(page) if pred(r)]
    if not hits:
        raise L.Missing(what)
    return hits[0]


CMYK_BLACK = (0.0, 0.0, 0.0, 1.0)
CMYK_BLUE = (1.0, 0.4, 0.0, 0.0)
CMYK_RED = (0.0, 0.9, 0.9, 0.3)
CMYK_TEAL = (1.0, 0.0, 0.3, 0.0)
CMYK_YELLOW = (0.0, 0.02, 0.15, 0.0)
CMYK_ORANGE = (0.1, 0.5, 1.0, 0.0)


def column_left(page):
    """left edge of the first exercise column: recto 63.3, verso 47.1"""
    return 63.3 if page.page_number % 2 else 47.1


def dx_in_column(page, x):
    """distance from x to the start of the exercise column that holds it (column 2 = column 1 + 263.0)"""
    first = column_left(page)
    return x - (first + 263.0 if x >= first + 255 else first)


def page_with(doc, key):
    """(page, line) of the first line containing key.  Used where block flow decides the page number."""
    n, ln = L.find_anywhere(doc, key)
    return doc.page(n), ln


# =============================== golden coordinates ===============================
@check("G-01")
def g01(ctx):
    g, d = ctx.gold["G-01"], ctx.doc("t2-pagestyles")
    header = opener = first = None
    for p in d.pages:
        ls = L.lines(p)
        if not ls:
            continue
        big = any(x.size > 50 for x in ls)
        if big:
            opener = ls[-1].base
        elif len(ls) > 30 and header is None and ls[0].base < 50 and ls[1].base < 80:
            header, first = ls[0].base, ls[1].base
    if None in (header, opener, first):
        raise L.Missing("header/opener/continuation page")
    return compare([("header", header, g["header"]), ("first", first, g["first"]),
                    ("openerFolio", opener, g["opener_folio"])], ctx.tol)


@check("G-02")
def g02(ctx):
    g, d = ctx.gold["G-02"], ctx.doc("t2-grid")
    seen = {}
    for p in d.pages:
        body = [x for x in L.lines(p) if x.font == "TeXGyreTermes-Regular" and near(x.size, 10, 0.2)]
        if len(body) < 40:
            continue
        key = "recto" if min(x.x0 for x in body) > 198 else "verso"
        seen.setdefault(key, (min(x.x0 for x in body), max(x.x1 for x in body)))
    if set(seen) != {"recto", "verso"}:
        raise L.Missing("need a full recto and verso page")
    return compare([("rectoL", seen["recto"][0], g["recto"][0]), ("rectoR", seen["recto"][1], g["recto"][1]),
                    ("versoL", seen["verso"][0], g["verso"][0]), ("versoR", seen["verso"][1], g["verso"][1])], ctx.tol)


@check("G-03")
def g03(ctx):
    g, p = ctx.gold["G-03"], ctx.doc("t3-opener").page(1)
    ls = L.lines(p)
    num = next(x for x in ls if x.size > 50)
    name = L.find(p, "BEFORE")
    sec = L.find(p, "FUNCTIONS")
    intro = next(x for x in ls if x.base > sec.base and x.font == "TeXGyreTermes-Italic")
    return compare([("num", num.base, g["number"]), ("name", name.base, g["name"]),
                    ("section", sec.base, g["section"]), ("intro", intro.base, g["intro"])], ctx.tol)


@check("G-04")
def g04(ctx):
    g, p = ctx.gold["G-04"], ctx.doc("t3-frontmatter").page(1)
    title = L.find(p, "PREFACE")
    body = next(x for x in L.lines(p) if x.base > title.base)
    block = rect_where(p, lambda r: near(r["width"], 71.7, 1) and r["height"] > 90, "front red block")
    return compare([("title", title.base, g["title"]), ("body", body.base, g["body"]),
                    ("blockX0", block["x0"], g["block"][0]), ("blockX1", block["x1"], g["block"][1]),
                    ("blockTop", block["top"], g["block"][2]), ("blockBot", block["bottom"], g["block"][3])], ctx.tol)


@check("G-05")
def g05(ctx):
    g, p = ctx.gold["G-05"], ctx.doc("t3-opener").page(1)
    sec = L.find(p, "FUNCTIONS")
    sq = rect_where(p, lambda r: near(r["width"], 23.9, 0.5) and near(r["height"], 23.9, 0.5), "section square")
    rules = [o for o in p.lines + L.shapes(p)
             if o["width"] > 600 and o["height"] < 2 and sec.base < o["top"] < sec.base + 12]
    if not rules:
        raise L.Missing("section rule")
    return compare([("sqX0", sq["x0"], g["square_x"][0]), ("sqX1", sq["x1"], g["square_x"][1]),
                    ("sqTop", sq["top"], g["square_top"]),
                    ("ruleBelowBaseline", rules[0]["top"] - sec.base, g["rule_dy"])], ctx.tol + 0.3)


@check("G-06")
def g06(ctx):
    g, d = ctx.gold["G-06"], ctx.doc("t4-toc")
    ls = L.lines(d.page(1))
    got = [L.find(d.page(1), "CONTENTS").base]
    got.append(L.find(d.page(1), "BEFORECALCULUS").base)
    got += [L.find(d.page(1), "0.1Functions").base, L.find(d.page(1), "0.2NewFunctions").base,
            L.find(d.page(1), "LIMITSANDCONTINUITY").base]
    ok, txt = compare([(f"b{i}", m, e) for i, (m, e) in enumerate(zip(got, g["baselines"]))], ctx.tol)
    return ok and len(d.pages) == g["pages"] and bool(ls), f"{txt}; pages={len(d.pages)}"


@check("G-07")
def g07(ctx):
    g, p = ctx.gold["G-07"], ctx.doc("t6-math").page(1)
    before = L.find(p, "Fulllinebeforeaone-line")
    after = L.find(p, "Paragraphafterthedisplay")
    formula = next(x for x in L.lines(p) if before.base < x.base < after.base)
    rows = [L.find(p, "(3)"), L.find(p, "(4)")]
    return compare([("textToDisplay", formula.base - before.base, g["before"]),
                    ("displayToText", after.base - formula.base, g["after"]),
                    ("alignPitch", rows[1].base - rows[0].base, g["pitch"])], ctx.tol)


@check("G-07-short")
def g07short(ctx):
    g, p = ctx.gold["G-07-short"], ctx.doc("h9_short_line_display").page(1)
    short = L.find(p, "Short.")
    formula = next(x for x in L.lines(p) if x.base > short.base)
    gap = formula.base - short.base
    return g["range"][0] - ctx.tol <= gap <= g["range"][1] + ctx.tol, f"shortLineToDisplay={gap:.2f}"


def verso_definition(ctx):
    p = ctx.doc("t5-boxes").page(2)
    frame = rect_where(p, lambda r: near(r["x0"], 190.6, 3) and near(r["width"], 358.7, 3)
                       and 20 < r["height"] < 60, "verso definition frame")
    return p, frame


@check("G-08")
def g08(ctx):
    g = ctx.gold["G-08"]
    p, f = verso_definition(ctx)
    number = L.find(p, "INTERMEDIATE") if any("INTERMEDIATE" in x.text for x in L.lines(p)) else L.find(p, "0.1.3")
    return compare([("x0", f["x0"], g["x"][0]), ("x1", f["x1"], g["x"][1]), ("height", f["height"], g["height"]),
                    ("numberDx", number.at("0.1.3")[0]["x0"] - f["x0"], g["number_dx"])], ctx.tol)


@check("G-09")
def g09(ctx):
    g, p = ctx.gold["G-09"], ctx.doc("t5-boxes").page(2)
    head = L.find(p, "KarlWeierstrass")
    tail = [x for x in L.lines(p) if x.base >= head.base and near(x.size, 9, 0.3)]
    frame = rect_where(p, lambda r: near(r["width"], 49.9, 1) and near(r["height"], 62.3, 1.5), "portrait frame")
    return compare([("wrapX", head.x0, g["wrap_x"]), ("line7X", tail[6].x0, g["line7_x"]),
                    ("frameX0", frame["x0"], g["frame_x"][0]), ("frameX1", frame["x1"], g["frame_x"][1])], ctx.tol)


@check("G-10")
def g10(ctx):
    g, p = ctx.gold["G-10"], ctx.doc("h10_biography16").page(2)
    box = rect_where(p, lambda r: L.same_color(L.color(r), CMYK_YELLOW) and r["width"] > 400, "biography panel")
    left = [x for x in L.lines(p, x_to=300) if box["top"] < x.base < box["bottom"] and near(x.size, 9, 0.3)]
    ok, txt = compare([("height", box["height"], g["height"])], g["tol"])
    return ok and len(left) == g["lines"], f"{txt}; column1Lines={len(left)} (ref {g['lines']})"


@check("G-11")
def g11(ctx):
    g, p = ctx.gold["G-11"], ctx.doc("t7-exercises").page(2)
    one = L.find(p, "1.Evaluate")
    second = next((x for x in L.lines(p, x_from=300) if re.match(r"\d\d\.Shortexercise", x.text)), None)
    if second is None:
        raise L.Missing("two-digit exercise number in column 2")
    return compare([("num1X", one.x0, g["num1_x"]), ("col2X", second.x0, g["col2_x"])], ctx.tol)


@check("G-12")
def g12(ctx):
    g, p = ctx.gold["G-12"], ctx.doc("t7-exercises").page(2)
    return compare([("headBaseline", L.find(p, "EXERCISESET").base, g["head"])], ctx.tol)


def mc_band(doc):
    for p in doc.pages:
        hits = [r for r in L.shapes(p) if L.same_color(L.color(r), CMYK_YELLOW) and r["width"] > 600]
        if hits:
            return p, hits[0]
    raise L.Missing("Making Connections band")


@check("G-13")
def g13(ctx):
    g = ctx.gold["G-13"]
    _, band = mc_band(ctx.doc("t-all"))
    return compare([("x0", band["x0"], g["x"][0]), ("x1", band["x1"], g["x"][1]), ("top", band["top"], g["top"])],
                   ctx.tol)


@check("G-14", bug="BUG-01+ADD-02")
def g14(ctx):
    """10 pt roman body text is CMYK K100 (COL-04, ADR-06) in every main test except the swatch test."""
    bad = []
    for name in ctx.main_tests:
        if name == "t1-tokens":
            continue
        for n, p in enumerate(ctx.doc(name).pages, 1):
            for ln in L.lines(p):
                body = [c for c in ln.chars if L.clean_font(c["fontname"]) == "TeXGyreTermes-Regular"
                        and near(c["size"], 10, 0.05)]
                if body and any(not L.same_color(L.color(c), CMYK_BLACK) for c in body):
                    bad.append(f"{name} p{n} '{ln.text[:18]}' {L.color(body[0])}")
    return not bad, f"{len(bad)} coloured body lines" + (": " + "; ".join(bad[:3]) if bad else "")


# =============================== compile guards / invariants ===============================
@check("INV-compile")
def inv_compile(ctx):
    expected_failures = set(ctx.gold["compile"]["known_failures"])
    bad = [n for n in ctx.main_tests + ctx.hardcases if not ctx.compiled(n) and n not in expected_failures]
    return not bad, "all main tests and hard cases compile" if not bad else "failed: " + ", ".join(bad)


@check("INV-negative-option")
def inv_negative(ctx):
    log = ctx.doc("t1-neg").log
    ok = "mutually" in log and not ctx.compiled("t1-neg")
    return ok, "print,screen raises the intended error" if ok else "negative test did not fail as designed"


@check("INV-hardcode-ratchet")
def inv_hardcode(ctx):
    n, limit = ctx.hardcode_count(), ctx.gold["hardcode_max"]
    return n <= limit, f"{n} literal lines (ratchet {limit})"


@check("INV-no-new-masks")
def inv_masks(ctx):
    found = {}
    for f in ctx.sources():
        code = "\n".join(re.sub(r"(?<!\\)%.*", "", line) for line in f.read_text(encoding="utf-8").splitlines())
        for key in ("hfuzz", "vfuzz", "hbadness", "vbadness"):
            c = len(re.findall(r"\\" + key + r"\b", code))
            if c:
                found[f"{f.name}:{key}"] = c
    allowed = ctx.gold["masks_max"]
    bad = {k: v for k, v in found.items() if v > allowed.get(k, 0)}
    return not bad, f"masks={found}" if not bad else f"new masks: {bad}"


@check("INV-no-missing-glyph")
def inv_glyph(ctx):
    bad = [n for n in ctx.all_tests if ctx.compiled(n) and "Missing character" in ctx.doc(n).log]
    return not bad, "no Missing character" if not bad else ", ".join(bad)


# =============================== behaviour guards (work today) ===============================
@check("GUARD-accent-title")
def guard_p04(ctx):
    return ctx.compiled("p04_defaccent"), "accented definition title compiles"


@check("GUARD-viet-diacritics")
def guard_viet(ctx):
    t = L.text_of(ctx.doc("h1_vietnamese"))
    ok = all(w in t for w in ("nghiệm", "tượng", "đạo", "ặ", "ẫ"))
    return ok, "stacked diacritics extract" if ok else "diacritics lost"


@check("GUARD-licensed-fallback")
def guard_licensed(ctx):
    log = ctx.doc("h2_licensed_fallback").log
    n = log.count("fonts=licensed but Formata not found")
    return ctx.compiled("h2_licensed_fallback") and n == 1, f"fallback warnings={n}"


@check("GUARD-subsection-not-orphaned")
def guard_orphan(ctx):
    d = ctx.doc("h3_subsection_page_bottom")
    head_page, _ = L.find_anywhere(d, "BOTTOMHEADING")
    body_page, _ = L.find_anywhere(d, "FOLLOWBODY")
    return head_page == body_page, f"heading p{head_page}, first body line p{body_page}"


@check("GUARD-split-fits-column")
def guard_split(ctx):
    p = ctx.doc("h5_split_formula").page(1)
    first = L.find(p, "(1)")
    worst = max(x.x1 for x in L.lines(p) if first.base - 30 < x.base < first.base + 30)
    return worst <= 565.4 + 0.5, f"rightmost={worst:.1f}"


@check("GUARD-blocktable-verso")
def guard_blocktable(ctx):
    d = ctx.doc("h7_blocktable_verso")
    p = d.page(2)
    xs = [o["x0"] for o in L.shapes(p) + p.lines if 150 > o["top"] > 55]
    xe = [o["x1"] for o in L.shapes(p) + p.lines if 150 > o["top"] > 55]
    if not xs:
        raise L.Missing("table rules")
    return compare([("x0", min(xs), 48.7), ("x1", max(xe), 548.9)], 0.6)


@check("GUARD-graphpanels")
def guard_panels(ctx):
    p = ctx.doc("h8_graphpanels").page(1)
    panels = [r for r in L.shapes(p) if near(r["width"], 100, 0.6) and near(r["height"], 80, 0.6)
              and L.same_color(L.color(r), (0.1, 0.0, 0.1, 0.0))]
    return len(panels) >= 3, f"filled panels={len(panels)}"


@check("GUARD-marginbox-anchor")
def guard_mbox(ctx):
    d = ctx.doc("p10_marginbox_pagebreak")
    a, _ = L.find_anywhere(d, "MARGINPROBE")
    b, _ = L.find_anywhere(d, "ANCHORPARA")
    return a == b, f"box p{a}, anchor p{b}"


@check("GUARD-breakable-definition")
def guard_p11(ctx):
    return ctx.compiled("p11_defpage") and len(ctx.doc("p11_defpage").pages) >= 3, "long definition breaks"


@check("GUARD-solutions-off")
def guard_p18(ctx):
    t = L.text_of(ctx.doc("p18_solutions_off"))
    return "SECRETANSWER" not in t and "KEPTSOLUTION" in t, "answers hidden, inline solution kept"


@check("GUARD-unknown-option")
def guard_p19(ctx):
    return ctx.doc("p19_unknown_option").log.count("Unknown option") >= 2, "unknown options warn"


@check("GUARD-nested-boxes")
def guard_p21(ctx):
    return ctx.compiled("p21_nested_box"), "nested boxes compile"


@check("GUARD-exercise-second-paragraph")
def guard_second_par(ctx):
    """Plan, batch 2: paragraph 2 of an exercise stays aligned with paragraph 1 (col + 16.7)."""
    p, second = page_with(ctx.doc("p24_hang_after_exercise"), "SECONDPARA")
    return compare([("secondParaDx", dx_in_column(p, second.at("SECONDPARA")[0]["x0"]), 16.7)], 0.4)


# =============================== one check per defect ===============================
@check("BUG-01", bug="BUG-01")
def b01(ctx):
    got = []
    for name, key in (("p09_flow_qc", "AFTERQC"), ("p08_exset_flow", "AFTERSET")):
        _, ln = L.find_anywhere(ctx.doc(name), key)
        got.append((key, L.color(ln.chars[-1])))
    leaked = []
    for name in ctx.main_tests:
        if name == "t1-tokens":  # prints coloured swatch text on purpose
            continue
        for n, p in enumerate(ctx.doc(name).pages, 1):
            for ch in p.chars:
                if (L.clean_font(ch["fontname"]) == "TeXGyreTermes-Regular" and near(ch["size"], 10, 0.05)
                        and L.color(ch) in (CMYK_BLUE, CMYK_TEAL, CMYK_ORANGE, CMYK_RED)):
                    leaked.append(f"{name} p{n}")
                    break
    probes_ok = all(L.same_color(c, CMYK_BLACK) for _, c in got)
    return probes_ok and not leaked, f"{got}; main tests with leaked body colour: {sorted(set(leaked))}"


@check("BUG-02", bug="BUG-02")
def b02(ctx):
    d = ctx.doc("p09_flow_qc")
    a, _ = L.find_anywhere(d, "BEFOREQC")
    b, _ = L.find_anywhere(d, "AFTERQC")
    return a == b, f"before p{a}, after p{b}"


@check("BUG-03", bug="BUG-03")
def b03(ctx):
    d = ctx.doc("p08_exset_flow")
    a, _ = L.find_anywhere(d, "BEFOREEXSET")
    b, _ = L.find_anywhere(d, "EXERCISESET0.1")
    return a == b, f"text p{a}, exercise set p{b} with exset=flow"


@check("BUG-04", bug="BUG-04")
def b04(ctx):
    n = L.text_of(ctx.doc("p13_focus_short")).count("FOCUSONCONCEPTS")
    return n == 1, f"label occurrences={n}"


def frame_parts(page):
    """(vertical side rules, horizontal rules, label bar) of the Focus on Concepts frame on one page"""
    objs = page.lines + page.curves + page.rects
    sides = [o for o in objs if o["width"] < 0.6 and o["height"] > 8 and L.same_color(L.color(o, True), CMYK_TEAL)]
    horiz = [o for o in objs if 236 < o["width"] < 241 and o["height"] < 0.6
             and L.same_color(L.color(o, True), CMYK_TEAL)]
    bars = [o for o in page.rects + page.curves if near(o["width"], 99.6, 0.5) and near(o["height"], 12.95, 0.4)]
    return sides, horiz, bars


def first_frame(doc):
    for p in doc.pages:
        sides, horiz, bars = frame_parts(p)
        if bars:
            return p, sides, horiz, bars[0]
    raise L.Missing("Focus frame in " + doc.name)


def frame_top(horiz, bar):
    hits = [h for h in horiz if abs(h["x0"] - bar["x0"]) < 1 and 0 < h["top"] - bar["top"] < 8]
    if not hits:
        raise L.Missing("top rule under the label bar")
    return hits[0]


@check("BUG-05", bug="BUG-05")
def b05(ctx):
    """STR-21 on a recto and a verso page: left rule at column + 0.2, width 238.6."""
    got = []
    for name in ("t-all", "t7-exercises", "t7-hard", "p13_focus_short"):
        p, _, horiz, bar = first_frame(ctx.doc(name))
        top = frame_top(horiz, bar)
        got += [(name + ":dx", dx_in_column(p, top["x0"]), 0.2), (name + ":w", top["x1"] - top["x0"], 238.6)]
    return compare(got, 0.3)


@check("BUG-06", bug="BUG-06")
def b06(ctx):
    p = ctx.doc("t3-hierarchy").page(1)
    first = L.find(p, "ASECTIONWHOSE")
    second = L.find(p, "SECONDLINE")
    cap = 0.7 * second.size
    cut = [o["top"] for o in p.lines + L.shapes(p)
           if o["width"] > 600 and o["height"] < 2 and first.base < o["top"] < second.base
           and o["top"] > second.base - cap]
    return not cut, f"title baselines {first.base}/{second.base}, rules through line 2 at {cut}"


@check("BUG-07", bug="BUG-07")
def b07(ctx):
    _, ln = L.find_anywhere(ctx.doc("p07_exfigure_num"), "FigureEx-")
    return "FigureEx-5" in ln.text, ln.text


@check("BUG-08", bug="BUG-08")
def b08(ctx):
    return ctx.compiled("p01_subsec_opt"), "compiles" if ctx.compiled("p01_subsec_opt") else "compile error"


@check("BUG-09", bug="BUG-09")
def b09(ctx):
    return ctx.compiled("p03_defmath"), "compiles" if ctx.compiled("p03_defmath") else "compile error"


@check("BUG-10", bug="BUG-10")
def b10(ctx):
    d = ctx.doc("p16_mc_long")
    outside = []
    for n, p in enumerate(d.pages[1:], 2):
        text = [x for x in L.lines(p) if x.base > 80]
        if not text:
            continue
        bands = [r for r in L.shapes(p) if L.same_color(L.color(r), CMYK_YELLOW) and r["width"] > 600]
        bottom = bands[0]["bottom"] if bands else 0
        c = sum(1 for x in text if x.base > bottom)
        if c:
            outside.append((n, c))
    return not outside, f"(page, lines outside band)={outside}"


@check("BUG-11", bug="BUG-11")
def b11(ctx):
    p, _ = page_with(ctx.doc("p14_review_blocks"), "Writing")
    writing = L.find(p, "Writing").at("Writing")[0]
    tri = rect_where(p, lambda r: near(r["width"], 5.8, 0.3) and near(r["height"], 5.8, 0.3), "figure triangle")
    got = {"writing": L.color(writing), "triangle": L.color(tri)}
    return all(L.same_color(c, CMYK_RED) for c in got.values()), str(got)


@check("BUG-12", bug="BUG-12")
def b12(ctx):
    """STR-22: the bar straddles the top rule (top 4.2 above it), starts at the column edge, label 4.0 up."""
    p, _, horiz, bar = first_frame(ctx.doc("t7-exercises"))
    top = frame_top(horiz, bar)
    label = L.find(p, "FOCUSONCONCEPTS").at("FOCUSONCONCEPTS")[0]
    base = float(p.height) - label["matrix"][5]
    return compare([("rise", top["top"] - bar["top"], 4.2), ("barDx", dx_in_column(p, bar["x0"]), 0.0),
                    ("labelAboveBarBottom", bar["bottom"] - base, 4.0)], 0.3)


@check("BUG-13", bug="BUG-13")
def b13(ctx):
    ok = "GraphingUtility" in L.text_of(ctx.doc("p14_review_blocks"))
    return ok, "legend present" if ok else "no legend on Chapter Review head"


@check("BUG-14", bug="BUG-14")
def b14(ctx):
    d = ctx.doc("t7-exercises")
    review, connect, verso = (L.lines(d.page(i))[0].text for i in (3, 5, 4))
    ok = "ReviewExercises" in review and "MakingConnections" in connect and "Chapter0/Exercises" in verso
    return ok, f"recto 3='{review}', recto 5='{connect}', verso 4='{verso}'"


@check("BUG-15", bug="BUG-15")
def b15(ctx):
    _, ln = L.find_anywhere(ctx.doc("t7-exercises"), "QUICKCHECKEXERCISES")
    return "EXERCISES0.1" in ln.text and "Seepage" in ln.text, ln.text


@check("BUG-16", bug="BUG-16")
def b16(ctx):
    _, ln = L.find_anywhere(ctx.doc("t-all"), "GraphingUtility")
    c = ln.at("GraphingUtility")[0]
    f = L.clean_font(c["fontname"])
    return f.startswith("FiraSans-Regular"), f"legend font={f} size={c['size']:.1f}"


@check("BUG-17", bug="BUG-17")
def b17(ctx):
    ln = L.find(ctx.doc("t3-frontmatter").page(1), "AliceAlpha")
    return near(ln.size, 8.5, 0.2), f"reviewer size={ln.size:.1f}"


@check("BUG-18", bug="BUG-18")
def b18(ctx):
    p = ctx.doc("h7_blocktable_verso").page(2)
    head = L.find(p, "ABC")
    fills = [r for r in L.shapes(p) if L.same_color(L.color(r), (0.2, 0.08, 0.0, 0.0))]
    plain = L.find(p, "VERSOPAGE")
    covered = sum(r["width"] for r in fills if r["top"] < head.base < r["bottom"] + 2)
    centred = abs((head.at("A")[0]["x0"] - 48.9)) > 30
    return bool(plain) and centred and (not fills or covered > 400), \
        f"first cell x={head.x0:.1f}, shaded width={covered:.1f}"


@check("BUG-19", bug="BUG-19")
def b19(ctx):
    _, ln = L.find_anywhere(ctx.doc("p06_keyleak"), "LEAK")
    right = max(x["x1"] for p in ctx.doc("p06_keyleak").pages for x in L.shapes(p) + p.lines
                if abs(x["top"] - (ln.base - 3)) < 14 and x["x1"] < 600)
    return near(right, 565.4, 1.0), f"default-aligned table right edge={right:.1f} (ref 565.4)"


@check("BUG-20", bug="BUG-20")
def b20(ctx):
    t = L.text_of(ctx.doc("h6_exercise_table"))
    return "TableEx-1" in t, "Table Ex-1" if "TableEx-1" in t else "exercise table numbered as body table"


@check("BUG-22", bug="BUG-22")
def b22(ctx):
    _, ln = L.find_anywhere(ctx.doc("p02_cref"), "X:")
    return "??" not in ln.text and "Theorem" in ln.text, ln.text


@check("BUG-23", bug="BUG-23")
def b23(ctx):
    p = ctx.doc("p12_front_long").page(1)
    title = L.find(p, "ACKNOWLEDG")
    return title.x1 <= 565.9, f"title right edge={title.x1:.1f}"


@check("BUG-24", bug="BUG-24")
def b24(ctx):
    p, item = page_with(ctx.doc("p20_itemize_ex"), "ITEMA")
    bullet = item.chars[item.chars.index(item.at("ITEMA")[0]) - 1]
    dx = dx_in_column(p, bullet["x0"])
    return dx >= 16.7 - 0.5, f"bullet at column + {dx:.1f} (ref >= 16.7)"


@check("BUG-25", bug="BUG-25")
def b25(ctx):
    d = ctx.doc("p15_screen")
    box, links = L.media_box(d), L.link_count(d)
    return box == (720.0, 846.0) and links > 0, f"mediabox={box}, links={links}"


@check("BUG-26", bug="BUG-26")
def b26(ctx):
    p = ctx.doc("p17_exdisplay").page(1)
    nxt = L.find(p, "NEXTPARA")
    marks = [r for r in L.shapes(p) if near(r["width"], 5.8, 0.3) and L.same_color(L.color(r), CMYK_RED)
             and r["top"] > L.find(p, "Solution").base]
    if not marks:
        raise L.Missing("end-of-example triangle")
    dy = nxt.base - marks[-1]["bottom"]
    return abs(dy) < 2, f"triangle bottom vs next paragraph baseline: {dy:.1f}"


@check("BUG-27", bug="BUG-27")
def b27(ctx):
    n = ctx.hardcode_count()
    return n == 0, f"{n} literal lines"


@check("BUG-28", bug="BUG-28")
def b28(ctx):
    layout = (ctx.root / "calcet-layout.sty").read_text(encoding="utf-8")
    ex = (ctx.root / "calcet-exercises.sty").read_text(encoding="utf-8")
    left = [k for k, hit in (("vbadness=10000", r"\vbadness=10000" in layout),
                             ("hfuzz=17bp", r"\hfuzz=17bp" in ex)) if hit]
    return not left, f"masks left: {left}"


@check("BUG-30", bug="BUG-30")
def b30(ctx):
    out = []
    for key in ("QUICKCHECKEXERCISES", "EXERCISESET", "CHAPTER0REVIEW", "CHAPTER0MAKING"):
        p, head = page_with(ctx.doc("t-all"), key)
        rules = [o for o in L.shapes(p) + p.lines if o["width"] > 400
                 and head.base < o["top"] < head.base + 14
                 and (near(o["height"], 1.99, 0.2) or (o["height"] < 0.1 and near(o.get("linewidth", 0), 1.99, 0.2)))]
        if not rules:
            raise L.Missing("block rule " + key)
        out.append((key[:8], (rules[0]["top"] + rules[0]["bottom"]) / 2 - head.base))
    return compare([(k, v, 7.0) for k, v in out], 0.3)


@check("BUG-31", bug="BUG-31")
def b31(ctx):
    p = ctx.doc("t4-toc").page(5)
    a = L.find(p, "APPENDICES")
    first = L.find(p, "TRIGONOMETRYREVIEW")
    idx = L.find(p, "INDEX")
    web = L.find(p, "WEBAPPENDICES")
    desc = L.find(p, "Availablefordownload")
    last = L.find(p, "andinWileyPLUS")
    item = L.find(p, "ROTATIONOFAXES")
    return compare([("headToItem", first.base - a.base, 17.0), ("indexToWeb", web.base - idx.base, 46.5),
                    ("webToDesc", desc.base - web.base, 14.9), ("descToItem", item.base - last.base, 16.3)], 0.3)


@check("BUG-32", bug="BUG-32")
def b32(ctx):
    p = ctx.doc("t6-math").page(1)
    formula = L.find(p, "(1)")
    label = L.find(p, "sum")
    return compare([("annotDrop", label.base - formula.base, 15.2)], 0.4)


@check("BUG-33", bug="BUG-33")
def b33(ctx):
    bad = set()
    for name in ("t-all", "t7-exercises"):
        bad |= {f for f in L.pdf_fonts(str(ctx.doc(name).pdf_path)) if "ExtraBold" in f or f.startswith("LMSans")}
    return not bad, f"unexpected fonts={sorted(bad)}"


@check("BUG-34", bug="BUG-34")
def b34(ctx):
    p = ctx.doc("p15_screen").page(1)
    c = L.color(L.find(p, "PROBE").chars[0])
    ref = (0x12 / 255, 0x7B / 255, 0xCA / 255)
    return L.same_color(c, ref), f"screen blue={c} (ref {tuple(round(v, 3) for v in ref)})"


@check("BUG-35", bug="BUG-35")
def b35(ctx):
    v = ctx.token("EX/before")
    return v == "34.2bp", f"EX/before={v}"


@check("BUG-36", bug="BUG-36")
def b36(ctx):
    ln = L.find(ctx.doc("p27_solution_parts").page(1), "Solution")
    f = L.clean_font(ln.at("(")[0]["fontname"])
    return f.endswith("-Bold"), f"parenthesis font={f}"


@check("BUG-37", bug="BUG-37")
def b37(ctx):
    p = ctx.doc("t3-opener").page(2)
    last = L.find(p, "Verbally")
    nxt = next(x for x in L.lines(p) if x.base > last.base)
    return compare([("gapAfterGrid", nxt.base - last.base, 23.9)], 0.5)


@check("BUG-38", bug="BUG-38")
def b38(ctx):
    p = ctx.doc("t3-stress").page(3)
    num = next(x for x in L.lines(p) if x.size > 40)
    block = rect_where(p, lambda r: near(r["width"], 71.7, 1) and r["height"] > 90, "chapter block")
    return num.x0 >= block["x0"] and num.x1 <= block["x1"], \
        f"number {num.x0:.1f}-{num.x1:.1f}, block {block['x0']:.1f}-{block['x1']:.1f}"


@check("BUG-39", bug="BUG-39")
def b39(ctx):
    t = L.text_of(ctx.doc("p05_defviet"))
    left = [w for w in ("Example1", "Solution.") if w in t]
    return not left, f"English labels left: {left}"


@check("BUG-40", bug="BUG-40")
def b40(ctx):
    titles = L.outline_titles(ctx.doc("p25_subsec_anchor"))
    return any("Anchored" in t for t in titles), f"bookmarks={titles}"


@check("BUG-41", bug="BUG-41")
def b41(ctx):
    p = ctx.doc("h4_remark_math").page(1)
    num = L.find(p, "(1)")
    number = num.at("(1)")[0]["size"]
    glyphs = [ch for ch in p.chars if ch["text"] in ("𝑦", "y") and "Math" in ch["fontname"]]
    if not glyphs:
        raise L.Missing("math y in remark")
    return compare([("mathSize", glyphs[0]["size"], 8.5), ("numberSize", number, 8.0)], 0.2)


@check("BUG-42", bug="BUG-42")
def b42(ctx):
    log = ctx.doc("t4-toc").log
    ok = re.search(r"[/\\](xurl|url)\.sty", log) is not None and "xurl.sty" in log
    return ok, "xurl loaded" if ok else "no URL breaking package"


def column_pitch(ctx, doc, page, key_font, size, x_to):
    ls = [x for x in L.lines(ctx.doc(doc).page(page), x_to=x_to) if x.font.startswith(key_font)
          and near(x.size, size, 0.2)]
    # line keys are rounded to 0.1 bp; the pitch needs the unrounded baseline of a glyph on each line
    h = float(ctx.doc(doc).page(page).height)
    raw = [h - x.chars[0]["matrix"][5] for x in ls]
    gaps = [b - a for a, b in zip(raw, raw[1:]) if 9 < b - a < 12.5]
    if not gaps:
        raise L.Missing("consecutive text lines")
    return sum(gaps) / len(gaps)


@check("BUG-43", bug="BUG-43")
def b43(ctx):
    ex = column_pitch(ctx, "t7-hard", 2, "TeXGyreTermes", 9.5, 300)
    bio = column_pitch(ctx, "t5-boxes", 2, "TeXGyreTermes", 9.0, 300)
    return compare([("exercisePitch", ex, 11.45), ("bioPitch", bio, 10.95)], 0.025)


@check("BUG-44", bug="BUG-44")
def b44(ctx):
    defined = ctx.token("RM/gap") is not None
    return defined, "RM/gap defined" if defined else "RM/gap swallowed by a comment"


@check("BUG-45", bug="BUG-45")
def b45(ctx):
    p = ctx.doc("t6-math").page(2)
    frame = rect_where(p, lambda r: near(r["x0"], 190.6, 3) and near(r["width"], 358.7, 3) and r["height"] > 30,
                       "definition ending with a display")
    lim = L.find(p, "lim")
    pad = frame["bottom"] - lim.base
    return pad <= 8.4 + 6, f"last display baseline to frame bottom={pad:.1f}"


def column_openers(doc):
    """(page, column, text) of the first line of every exercise column on pages that continue a block"""
    for n, p in enumerate(doc.pages, 1):
        ls = L.lines(p)
        if any(x.size > 50 for x in ls) or any(("EXERCISESET" in x.text or "CHAPTER0" in x.text) and x.base < 80
                                               and x.base > 60 for x in ls):
            continue  # chapter opener, or a page that starts with a block heading
        left = 63.3 if p.page_number % 2 else 47.1
        for col, (lo, hi) in enumerate(((left - 20, left + 250), (left + 255, left + 520)), 1):
            body = [x for x in L.lines(p, x_from=lo, x_to=hi) if x.base > 60]
            # a column whose first line is far down belongs to a block that starts mid-page
            if body and body[0].base < 80:
                yield n, col, body[0].text


@check("BUG-47", bug="BUG-47")
def b47(ctx):
    bad, seen = [], 0
    for name in ("t7-exercises", "t7-hard", "t7-hard-off"):
        for n, col, text in column_openers(ctx.doc(name)):
            seen += 1
            if not re.match(r"(\d+\.|\d+–\d+|FOCUSONCONCEPTS)", text):
                bad.append(f"{name} p{n} col{col}: '{text[:28]}'")
    if seen < 6:
        raise L.Missing(f"only {seen} continued columns found")
    return not bad, f"{seen} columns checked; opening with a continuation line: {bad}"


@check("BUG-48", bug="BUG-48")
def b48(ctx):
    n = L.link_count(ctx.doc("p22_toclinks"))
    return n >= 3, f"link annotations={n} (3 TOC rows expected)"


@check("BUG-49", bug="BUG-49")
def b49(ctx):
    log = ctx.doc("p28_api").log
    found = re.findall(r"APICHECK (\w+): (present|missing)", log)
    if len(found) != 6:
        raise L.Missing("API check lines")
    missing = [n for n, s in found if s == "missing"]
    return not missing, f"missing={missing}"


@check("BUG-50", bug="BUG-50")
def b50(ctx):
    ok = ctx.compiled("p26_proof")
    return ok, "proof compiles" if ok else "proof environment undefined"


@check("BUG-51", bug="BUG-51")
def b51(ctx):
    p = ctx.doc("p23_summary_long").page(1)
    box = rect_where(p, lambda r: L.same_color(L.color(r), CMYK_YELLOW) and r["x0"] > 190, "summary box")
    sq = rect_where(p, lambda r: near(r["width"], 23.9, 0.5) and near(r["height"], 23.9, 0.5), "section square")
    clash = sq["top"] < box["bottom"] and sq["page_number"] == box["page_number"]
    return not clash, f"summary bottom={box['bottom']:.1f}, section square top={sq['top']:.1f}"


@check("ADD-01", bug="ADD-01")
def add01(ctx):
    d = ctx.doc("p24_hang_after_exercise")
    got = []
    for label, key, ref in (("groupDx", "2–3", 0.0), ("partDx", "(a)", 16.7), ("partRow2Dx", "(c)", 16.7),
                            ("romanDx", "(i)", 21.7)):
        p, ln = page_with(d, key)
        got.append((label, dx_in_column(p, ln.at(key)[0]["x0"]), ref))
    return compare(got, 0.5)


# =============================== batch 1: block flow ===============================
@check("BUG-02-answers-follow", bug="BUG-02")
def b02_answers(ctx):
    d = ctx.doc("p29_block_flow")
    pages = {k: L.find_anywhere(d, k)[0] for k in ("SHORTSETITEM", "QUICKCHECKANSWERS", "BETWEENTEXT", "REVIEWHEADMARK")}
    return len(set(pages.values())) == 1, str(pages)


@check("BUG-03-review-midpage", bug="BUG-03")
def b03_review(ctx):
    d = ctx.doc("p30_review_midpage")
    pa, answers = L.find_anywhere(d, "ANSWERLINE")
    pr, head = L.find_anywhere(d, "CHAPTER0REVIEWEXERCISES")
    ok, txt = compare([("answersToReviewHead", head.base - answers.base, 35.4)], 0.6)
    return ok and pa == pr, f"{txt}; pages {pa}/{pr}"


@check("GUARD-flow-exset-newpage")
def b03_newpage(ctx):
    d = ctx.doc("p31_exset_newpage")
    a, _ = L.find_anywhere(d, "BEFORENEWPAGE")
    b, head = L.find_anywhere(d, "EXERCISESET0.1")
    ok, txt = compare([("headAtTop", head.base, 69.0)], 0.2)
    return ok and b == a + 1, f"text p{a}, set p{b}; {txt}"


@check("GUARD-flow-set-near-bottom")
def b03_bottom(ctx):
    """A set starting near the page bottom moves on as a whole: the heading is never left alone."""
    d = ctx.doc("p32_set_near_bottom")
    h, head = L.find_anywhere(d, "EXERCISESET0.1")
    first, _ = L.find_anywhere(d, "BOTTOMITEM")
    return h == first and abs(head.base - 69.0) < 0.2, f"head p{h} y={head.base}, first exercise p{first}"


@check("BUG-01-after-every-block", bug="BUG-01")
def b01_every(ctx):
    d = ctx.doc("p33_text_after_blocks")
    got = {}
    for key in ("AFTERQUICK", "AFTERSETX", "AFTERANSWERS", "AFTERREVIEW", "AFTERMC"):
        _, ln = L.find_anywhere(d, key)
        got[key] = L.color(ln.at(key)[0])
    bad = {k: v for k, v in got.items() if not (L.same_color(v, CMYK_BLACK) or v == (0.0,))}
    return not bad, f"coloured after blocks: {bad}" if bad else "text after all five blocks is black"


@check("BUG-02-answers-gap", bug="BUG-02")
def b02_gap(ctx):
    """GR-19: previous line -> Answers heading is 36.2 baseline to baseline when the page is not stretched (a page broken early stretches this glue: 36.2 plus 32)."""
    got = []
    for label, doc, before in (("afterText", "p30_review_midpage", "Text."),
                               ("afterColumns", "p29_block_flow", "SHORTSETITEM")):
        d = ctx.doc(doc)
        _, prev = L.find_anywhere(d, before)
        _, head = L.find_anywhere(d, "QUICKCHECKANSWERS")
        got.append((label, head.base - prev.base, 36.2))
    return compare(got, 0.6)


# =============================== batch 2 ===============================
@check("GUARD-exercise-continuation")
def guard_continuation(ctx):
    """Text that continues an exercise stays at column + 16.7 after a display, sub-parts and roman items."""
    d = ctx.doc("p34_exercise_continuation")
    got = []
    for key in ("AFTERDISPLAY", "AFTERPARTS", "AFTERROMAN"):
        p, ln = page_with(d, key)
        got.append((key, dx_in_column(p, ln.at(key)[0]["x0"]), 16.7))
    return compare(got, 0.4)


@check("GUARD-focus-break-rules", bug="BUG-04")
def guard_focus_break(ctx):
    """A frame broken over columns and a page: one label, one top rule, one bottom rule, sides in every column."""
    d = ctx.doc("t7-hard")
    labels = tops = columns = horizontals = 0
    for p in d.pages:
        sides, horiz, bars = frame_parts(p)
        labels += len(bars)
        horizontals += len(horiz)
        columns += len({round(o["x0"]) for o in sides}) // 2
    ok = labels == 1 and horizontals == 2 and columns == 4
    return ok, f"labels={labels}, horizontal rules={horizontals}, columns with side rules={columns} (ref 1/2/4)"


@check("BUG-05-vertical", bug="BUG-05")
def b05_vertical(ctx):
    """p.79: previous baseline 36.2 above the top rule, first line 22.9 below, last line 7.3 above the bottom
    rule, next line 19.4 below it."""
    d = ctx.doc("p35_focus_vertical")
    p, _, horiz, bar = first_frame(d)
    top = frame_top(horiz, bar)["top"]
    bottom = max(h["top"] for h in horiz)
    keys = ("PREVLINE", "FIRSTLINE", "LASTLINE", "NEXTLINE")
    b = {k: L.find(p, k).base for k in keys}
    return compare([("before", top - b["PREVLINE"], 36.2), ("first", b["FIRSTLINE"] - top, 22.9),
                    ("bottomPad", bottom - b["LASTLINE"], 7.3), ("after", b["NEXTLINE"] - bottom, 19.4)], 0.5)


@check("GUARD-web-desc-overrun")
def guard_toc_overfull(ctx):
    """BUG-28: with the masks gone, the table of contents must still not report an overfull box."""
    log = ctx.doc("t4-toc").log
    n = len(re.findall(r"(?m)^Overfull", log))
    return n == 0, f"overfull boxes in t4-toc={n}"


@check("INV-expected-warnings")
def inv_warnings(ctx):
    """Over/underfull boxes per test are listed in golden.json with a reason; anything new fails."""
    allowed = ctx.gold.get("box_warnings", {})
    found = {}
    for name in ctx.main_tests + ctx.hardcases:
        if not ctx.compiled(name):
            continue
        n = len(re.findall(r"(?m)^(?:Over|Under)full ", ctx.doc(name).log))
        if n:
            found[name] = n
    over = {k: v for k, v in found.items() if v > allowed.get(k, {}).get("max", 0)}
    return not over, f"box warnings={found}" if not over else f"unlisted box warnings: {over}"


@check("GUARD-focus-two-frames", bug="BUG-04")
def guard_two_frames(ctx):
    d = ctx.doc("p36_focus_two")
    labels = horizontals = 0
    for p in d.pages:
        _, horiz, bars = frame_parts(p)
        labels += len(bars)
        horizontals += len(horiz)
    rerun = "Rerun to get the Focus" in d.log
    return labels == 2 and horizontals == 4 and not rerun,         f"labels={labels}, horizontal rules={horizontals}, rerun warning left on the last pass={rerun}"


@check("GUARD-focus-outside-block")
def guard_focus_outside(ctx):
    ok = not ctx.compiled("p37_focus_outside") and "outsideanexerciseblock" in "".join(ctx.doc("p37_focus_outside").log.split())
    return ok, "clear error" if ok else "no error outside an exercise block"


# =============================== batch 3 ===============================
PT = 72 / 72.27  # one TeX point in bp


def heading_geometry(page, min_lines, body_key, after_ref):
    """baselines of ALL title lines, square, rule and the following text of the one section heading on a page"""
    lines_ = [x for x in L.lines(page) if x.chars[-1]["size"] > 13 and x.chars[-1]["size"] < 15.5
              and L.clean_font(x.chars[-1]["fontname"]) == "FiraSans-Medium"]
    if len(lines_) < min_lines:
        raise L.Missing(f"expected at least {min_lines} title lines, found {len(lines_)}")
    first, last = lines_[0].base, lines_[-1].base
    square = rect_where(page, lambda r: near(r["width"], 23.9, 0.5) and near(r["height"], 23.9, 0.5)
                        and first - 20 < r["top"] < first, "section square")
    rules = [o for o in page.lines + L.shapes(page)
             if o["width"] > 600 and o["height"] < 2 and first - 5 < o["top"] < last + 14]
    if len(rules) != 1:
        raise L.Missing(f"expected one section rule, found {len(rules)}")
    got = [("pitch%d" % i, b.base - a.base, 16.2 * PT) for i, (a, b) in enumerate(zip(lines_, lines_[1:]), 1)]
    got += [("squareAboveFirst", first - square["top"], 14.0), ("ruleBelowLast", rules[0]["top"] - last, 5.5),
            ("textAfterLast", L.find(page, body_key).base - last, after_ref)]
    title_x = lines_[-1].x0
    got += [("indent%d" % i, ln.x0 - title_x, 0.0) for i, ln in enumerate(lines_[1:-1], 2)]
    crossing = [o["top"] for o in rules if o["top"] < last]
    got.append(("rulesAboveLastBaseline", float(len(crossing)), 0.0))
    return got


@check("BUG-06-two-lines", bug="BUG-06")
def b06_two(ctx):
    p = ctx.doc("t3-hierarchy").page(1)
    return compare(heading_geometry(p, 2, "Loremipsumdolorsit", 29.9), 0.35)


@check("BUG-06-many-lines-intro", bug="BUG-06")
def b06_many(ctx):
    p = ctx.doc("p38_section_3lines").page(1)
    return compare(heading_geometry(p, 3, "INTROTEXT", 23.9), 0.35)


@check("BUG-08-forms", bug="BUG-08")
def b08_forms(ctx):
    d = ctx.doc("p39_subsection_forms")
    toc = (d.log_path.with_suffix(".toc")).read_text(encoding="utf-8", errors="replace")
    _, ref = L.find_anywhere(d, "REFLINE")
    entries = [k for k in ("ShortOne", "PlainTwo heading") if k in toc]
    ok = (entries == ["ShortOne", "PlainTwo heading"] and "StarThree" not in toc and "LongOne" not in toc
          and "0.1" in ref.text and "ShortOne" in ref.text)
    return ok, f".toc entries={entries}; ref line='{ref.text}'"


@check("BUG-40-targets", bug="BUG-40")
def b40_targets(ctx):
    d = ctx.doc("p39_subsection_forms")
    titles = L.outline_titles(d)
    heading_page, _ = L.find_anywhere(d, "LONGONEHEADING")
    ref_page, _ = L.find_anywhere(d, "REFLINE")
    reader = L.PdfReader(d.pdf_path)
    targets = set()
    for ref in reader.pages[ref_page - 1].get("/Annots") or []:
        a = ref.get_object()
        dest = a.get("/Dest") or (a.get("/A") or {}).get("/D")
        if dest is None:
            continue
        named = reader.named_destinations.get(str(dest))
        if named is not None:
            targets.add(reader.get_destination_page_number(named) + 1)
    printed = "".join(ln.text for ln in L.lines(d.page(1)))
    ok = ("ShortOne" in titles and "PlainTwo heading" in titles and not any("StarThree" in t for t in titles)
          and targets == {heading_page} and "ShortOne" not in printed and "PlainTwo" not in printed)
    return ok, f"bookmarks={titles}; link targets pages={sorted(targets)} (heading p{heading_page})"


@check("BUG-09-labels", bug="BUG-09")
def b09_labels(ctx):
    d = ctx.doc("p40_smallcaps_titles")
    if not ctx.compiled("p40_smallcaps_titles"):
        return False, "compile error"
    p = d.page(1)
    blue = [c for c in p.chars if c["text"].strip() and L.clean_font(c["fontname"]) == "TeXGyreTermes-Bold"
            and L.same_color(L.color(c), CMYK_BLUE)]
    sizes = sorted({round(c["size"], 1) for c in blue})
    text = L.text_of(d)
    # case-insensitive: XeTeX writes small-capital glyphs to the PDF text layer as capitals (ADR-02a), LuaTeX
    # keeps the typed case.  The requirement is that the whole title is set, with real small capitals.
    ok = sizes == [10.0] and "calculus" in text.casefold() and "Missing character" not in d.log
    return ok, f"label glyph sizes={sizes} (synthetic small caps would add 8.0)"


# =============================== batch 4 ===============================
@check("BUG-07-references", bug="BUG-07")
def b07_refs(ctx):
    d = ctx.doc("p41_exfigure_refs")
    _, ref = L.find_anywhere(d, "REFS:")
    text = L.text_of(d)
    ok = (ref.text.startswith("REFS:Ex-2;Ex-2;Ex-1") and text.count("FigureEx-2") == 2 and "FigureEx-1" in text
          and "destination with the same identifier" not in d.log)
    return ok, f"'{ref.text}'; Figure Ex-2 captions={text.count('FigureEx-2')}"


@check("GUARD-exfigure-before-exercise")
def guard_exfig_error(ctx):
    log = "".join(ctx.doc("p42_exfigure_early").log.split())
    ok = not ctx.compiled("p42_exfigure_early") and "beforethefirst" in log
    return ok, "clear error" if ok else "no error"


@check("BUG-47-starred-may-break", bug="BUG-47")
def b47_star(ctx):
    """\\exercise* is the opt-in: the same long exercise breaks when starred and not otherwise."""
    result = {}
    for name in ("p43_split_starred", "p44_split_plain"):
        spots = []
        for n, p in enumerate(ctx.doc(name).pages, 1):
            for col, (lo, hi) in enumerate(((20, 300), (305, 580)), 1):
                if any("TAILWORD" in x.text for x in L.lines(p, x_from=lo, x_to=hi)):
                    spots.append((n, col))
        result[name] = spots
    ok = len(result["p43_split_starred"]) == 2 and len(result["p44_split_plain"]) == 1
    return ok, f"(page, column) holding the long exercise: {result}"


@check("GUARD-oversized-exercise")
def guard_oversized(ctx):
    d = ctx.doc("p45_oversized_exercise")
    low = max(x.base for p in d.pages for x in L.lines(p) if x.base < 705)
    off = [x.base for p in d.pages for x in L.lines(p) if x.base > 720]
    warned = "taller than a column" in "".join(d.log.splitlines())
    first_page = d.page(1)
    previous = L.find(first_page, "1.first", x_to=300)
    nxt = next(x for x in L.lines(first_page, x_to=300) if x.base > previous.base)
    pitch = nxt.base - previous.base
    if not near(pitch, 13.4, 0.35):
        return False, f"baseline distance before the released exercise = {pitch:.2f} (ref 13.4: 11.45 + 2.0)"
    words = L.text_of(d).count("OVERSIZE")
    return warned and not off and words == 160, f"warned={warned}, OVERSIZE words={words}/160, below page={off[:3]}"


@check("GUARD-footnote-in-exercise")
def guard_footnote(ctx):
    d = ctx.doc("p46_exercise_footnote")
    text = L.text_of(d)
    ok = "FOOTNOTEONE" in text and "FOOTNOTETWO" in text
    return ok, "both footnote texts printed" if ok else "footnote text lost"


def block_band_pages(doc):
    """(page, band, text lines inside the block) for every page that has a Making Connections band"""
    for n, p in enumerate(doc.pages, 1):
        bands = [r for r in L.shapes(p) if L.same_color(L.color(r), CMYK_YELLOW) and r["width"] > 600]
        if bands:
            yield n, bands, [x for x in L.lines(p) if x.base > bands[0]["top"] + 2 and x.base < 705]


@check("BUG-10-fits-content", bug="BUG-10")
def b10_fit(ctx):
    got = []
    for name in ("t-all", "t7-exercises"):
        pages = list(block_band_pages(ctx.doc(name)))
        if len(pages) != 1 or len(pages[0][1]) != 1:
            raise L.Missing(f"{name}: expected one band on one page, got {[(n, len(b)) for n, b, _ in pages]}")
        _, bands, ls = pages[0]
        got += [(name + ":first", ls[0].base - bands[0]["top"], 15.0),
                (name + ":last", bands[0]["bottom"] - ls[-1].base, 12.2)]
    return compare(got, 0.7)


@check("BUG-10-all-pages", bug="BUG-10")
def b10_pages(ctx):
    d = ctx.doc("p16_mc_long")
    pages = list(block_band_pages(d))
    block = [n for n in range(2, len(d.pages) + 1)]
    ok = [n for n, _, _ in pages] == block and all(len(b) == 1 for _, b, _ in pages)
    inside = all(ls and ls[-1].base <= b[0]["bottom"] for _, b, ls in pages)
    return ok and inside, f"block pages={block}, banded={[(n, round(b[0]['top'], 1), round(b[0]['bottom'], 1)) for n, b, _ in pages]}"


# =============================== batch 5 ===============================
@check("BUG-44-hygiene", bug="BUG-44")
def b44_hygiene(ctx):
    d = ctx.doc("p47_marginfigure_slots")
    t = L.text_of(d)
    per_page = ["".join(x.text for x in L.lines(p)) for p in d.pages]
    placed = "FIGONE" in per_page[0] and "FIGTWO" in per_page[0] and "FIGTHREE" in per_page[1] and "FIGFOUR" in per_page[1]
    missing = [k for k in ("GEO-05a/toc-line-right", "RM/gap") if ctx.token(k) is None]
    ok = placed and "FIGSLOTS reused" in d.log and not missing
    return ok, f"figures on their pages={placed}, slots reused={'FIGSLOTS reused' in d.log}, missing tokens={missing}"


@check("BUG-25-crop-geometry", bug="BUG-25")
def b25_crop(ctx):
    """trim=crop only enlarges the sheet: every glyph, rule and fill moves by exactly (54, 54), marks are added,
    links keep working with draft."""
    a, b = ctx.doc("p48_crop_off"), ctx.doc("p49_crop_on")
    if len(a.pages) != len(b.pages):
        return False, "page counts differ"
    box = L.media_box(b)
    worst = 0.0
    unmatched = []
    marks = []
    for pa, pb in zip(a.pages, b.pages):
        ga = sorted((c["text"], round(c["x0"] + 54, 1), round(c["top"] + 54, 1)) for c in pa.chars)
        gb = sorted((c["text"], round(c["x0"], 1), round(c["top"], 1)) for c in pb.chars)
        if len(ga) != len(gb):
            return False, f"glyph counts differ {len(ga)}/{len(gb)}"
        worst = max([worst] + [abs(x[1] - y[1]) + abs(x[2] - y[2]) for x, y in zip(ga, gb)])
        shapes_b = [(o["x0"], o["top"], o["width"], o["height"]) for o in L.shapes(pb) + pb.lines]
        for o in L.shapes(pa) + pa.lines:
            want = (o["x0"] + 54, o["top"] + 54, o["width"], o["height"])
            if not any(all(abs(u - v) < 0.4 for u, v in zip(want, got)) for got in shapes_b):
                unmatched.append((pa.page_number, tuple(round(v, 1) for v in want)))
        marks.append(sum(1 for o in pb.lines if near(max(o["width"], o["height"]), 18, 0.5)
                         and (o["x1"] < 54 - 16 or o["x0"] > 666 + 16 or o["bottom"] < 54 - 16 or o["top"] > 792 + 16)))
    rows = b.log.count("CALCETTOKEN ")
    links = L.link_count(b)
    ok = box == (720.0, 846.0) and worst < 0.25 and not unmatched and all(m == 8 for m in marks) and rows > 200 and links > 0
    return ok, f"mediabox={box}, max glyph error={worst:.2f}, shapes not shifted={unmatched[:3]}, marks per page={marks}, token rows={rows}, links={links}"


@check("BUG-34-screen-colours", bug="BUG-34")
def b34_all(ctx):
    d = ctx.doc("p15_screen")
    p = d.page(1)
    red = rect_where(p, lambda r: near(r["width"], 23.9, 0.8) and near(r["height"], 23.9, 0.8), "section square")
    ref = (0xB1 / 255, 0x22 / 255, 0x1F / 255)
    return L.same_color(L.color(red), ref), f"screen red={L.color(red)}"


@check("BUG-33-bold-is-bold", bug="BUG-33")
def b33_bold(ctx):
    fonts = set()
    for name in ("t-all", "t2-pagestyles", "t5-boxes"):
        fonts |= set(L.pdf_fonts(str(ctx.doc(name).pdf_path)))
    heros = any(f.startswith("TeXGyreHeros") for f in L.pdf_fonts(str(ctx.doc("t-all").pdf_path)))
    ok = "FiraSans-Bold" in fonts and "FiraSans-ExtraBold" not in fonts and heros
    return ok, f"bold sans={sorted(f for f in fonts if 'Bold' in f and f.startswith('Fira'))}, Heros embedded={heros}"


@check("BUG-53", bug="BUG-53")
def b53_sweep(ctx):
    """U-08: margin items called at stepped distances from the page bottom, from odd and even pages.  Each must
    ship on the page of the paragraph that follows the call, at the same place relative to that page's margin.
    The biography is part of the text flow: only its side is checked, against the page it is on."""
    d = ctx.doc("p50_margin_sweep")
    where = {}
    for p in d.pages:
        for w in p.extract_words(use_text_flow=True):
            for pre in ("ANCH", "TAG", "SECOND"):
                i = w["text"].find(pre)
                if i >= 0:
                    cid = w["text"][i + len(pre):i + len(pre) + 3]
                    where.setdefault((pre, cid), (p.page_number, w["x0"], w["bottom"]))
    cases = sorted(cid for pre, cid in where if pre == "ANCH")
    wrong_page, dx, close = [], {}, []
    for cid in cases:
        a, t = where[("ANCH", cid)], where.get(("TAG", cid))
        if t is None:
            wrong_page.append(cid + " missing")
            continue
        recto = a[1] > 198
        if t[0] != a[0]:
            if cid[0] != "G":
                wrong_page.append(f"{cid} p{t[0]} anchor p{a[0]}")
            recto = recto if (a[0] - t[0]) % 2 == 0 else not recto
        dx.setdefault(cid[0], []).append(t[1] - (63.3 if recto else 47.1))
        s = where.get(("SECOND", cid))
        if s is not None:
            if s[0] != a[0]:
                wrong_page.append(f"{cid} second p{s[0]} anchor p{a[0]}")
            if cid[2] == "b" and s[2] - t[2] < 22:   # at the top of a page there is room: they must stack
                close.append(cid)
    spread = {k: round(max(v) - min(v), 2) for k, v in dx.items()}
    ok = len(cases) == 76 and not wrong_page and not close and all(v < 0.5 for v in spread.values())
    return ok, f"cases={len(cases)}, wrong page={len(wrong_page)} {wrong_page[:3]}, side spread={spread}, overlapping={close}"


@check("GUARD-margin-stays")
def b53_stays(ctx):
    """The other half of the rule: an item stays on the page of its call when something followed it there, or the
    break was forced.  STAY<x> must be on the page of "Case <n>", before the page of NEXT<x> (E: same page)."""
    d = ctx.doc("p51_margin_stays")
    pages = [p.extract_text() or "" for p in d.pages]
    def page_of(t):
        return next((i for i, s in enumerate(pages, 1) if t in s.replace(" ", "")), None)
    got = {}
    for x, word in zip("ABCDE", ("Caseone", "Casetwo", "Casethree", "Casefour", "Casefive")):
        got[x] = (page_of("STAY" + x), page_of(word), page_of("NEXT" + x))
    ok = all(a is not None and a == b for a, b, _ in got.values()) and all(got[x][2] > got[x][1] for x in "ABCD")
    return ok, "item/call/next paragraph pages: " + ", ".join(f"{k}={v}" for k, v in got.items())


@check("BUG-48-destinations", bug="BUG-48")
def b48_dest(ctx):
    """One link per generated row, to the right page; rows typed by hand (calcettocitem) get no link."""
    links = L.link_targets(ctx.doc("p22_toclinks"))
    got = [(page, target) for page, _, target in links]
    typed = [t for _, kind, t in L.link_targets(ctx.doc("t4-toc")) if kind != "uri"]
    ok = got == [(1, 3), (1, 3), (1, 4)] and not typed
    return ok, f"(row page, target page)={got}; links on hand-typed rows={len(typed)}"


@check("BUG-23-body-follows", bug="BUG-23")
def b23_body(ctx):
    p = ctx.doc("p12_front_long").page(1)
    title = [x for x in L.lines(p) if x.size > 25]
    body = L.find(p, "Bodytextfirstline")
    right = max(x.x1 for x in title)
    pitch = (title[-1].base - title[0].base) / max(1, len(title) - 1)
    ok = len(title) > 1 and right <= 565.6 and near(pitch, 32.28, 0.15) and near(body.base, 179.0 + (len(title) - 1) * 32.28, 0.3)
    return ok, f"title lines={len(title)}, right={right:.1f}, pitch={pitch:.2f}, body={body.base:.1f}"


@check("BUG-42-supplements-urls", bug="BUG-42")
def b42_supp(ctx):
    d = ctx.doc("p52_supplements_url")
    p = d.page(1)
    one, two = L.find(p, "SUPPONE"), L.find(p, "SUPPTWO")
    above = [x for x in L.lines(p) if one.base <= x.base < two.base][-1]
    url = [x for x in L.lines(p) if x.base > two.base and x.base < 700]
    inside = all(x.x1 <= x.chars[0]["x0"] + 120.5 for x in url)
    ok = (near(one.base, 185.0, 0.3) and near(two.base - above.base, 17.95, 0.3) and near(two.chars[0]["x0"], one.chars[0]["x0"], 0.2)
          and len(url) >= 2 and inside and "Overfull" not in d.log)
    return ok, f"first={one.base:.1f}, between paragraphs={two.base - above.base:.1f}, url lines={len(url)}, inside box={inside}"


@check("BUG-51-all-lengths", bug="BUG-51")
def b51_all(ctx):
    d = ctx.doc("p54_opener_clearance")
    want = {"SECTITLEA": 436.5, "SECTITLEB": 436.5}
    bad, got = [], {}
    for key in ("SECTITLEA", "SECTITLEB", "SECTITLEC", "SECTITLED", "SECTITLEE", "SECTITLEF"):
        page, ln = L.find_anywhere(d, key)
        p = d.page(page)
        sq = rect_where(p, lambda r: near(r["width"], 23.9, 0.5) and near(r["height"], 23.9, 0.5), "section square")
        above = [o["bottom"] for o in L.shapes(p) if L.same_color(L.color(o), CMYK_YELLOW) and o["x0"] > 150]
        above += [x.base for x in L.lines(p) if 25 < x.size < 40]
        got[key] = (page, round(ln.base, 1))
        if key in want and not near(ln.base, want[key], 0.2):
            bad.append(f"{key} moved to {ln.base:.1f}")
        if above and sq["top"] - max(above) < 11.5:
            bad.append(f"{key} gap {sq['top'] - max(above):.1f}")
    deferred = got["SECTITLEE"][1] < 100 and "leaves no room" in d.log
    return not bad and deferred, f"(page, baseline)={list(got.values())}; problems={bad}; 45-line case deferred with warning={deferred}"


@check("BUG-38-section-square", bug="BUG-38")
def b38_square(ctx):
    d = ctx.doc("t3-stress")
    p = d.page(3)
    sq = rect_where(p, lambda r: near(r["width"], 23.9, 0.5) and near(r["height"], 23.9, 0.5), "section square")
    digits = [c for c in p.chars if sq["top"] < c["top"] < sq["bottom"] and c["x0"] < sq["x1"] + 3 and c["x1"] > sq["x0"] - 3]
    inside = digits and min(c["x0"] for c in digits) >= sq["x0"] + 1.5 and max(c["x1"] for c in digits) <= sq["x1"] - 1.5
    normal = L.find(ctx.doc("t3-opener").page(1), "FUNCTIONS").chars
    sizes = {round(c["size"], 1) for c in ctx.doc("t3-opener").page(1).chars if c["text"].isdigit() and 420 < c["top"] < 446}
    ok = bool(inside) and sizes == {11.6} and bool(normal)   # SECNUM 11 pt x sans scale 1.06
    return ok, f"3-digit number inside square={bool(inside)}, ordinary number size={sorted(sizes)}"


# =============================== batch 7: components of the exercise blocks ===============================
BLOCK_COLOURS = {"QC": (1.0, 0.4, 0.0, 0.0), "ES": (1.0, 0.0, 0.3, 0.0), "CR": (0.0, 0.9, 0.9, 0.3), "MC": (0.1, 0.5, 1.0, 0.0)}
END_MARKS = {"QC": BLOCK_COLOURS["QC"], "ES": (0.5, 0.0, 0.15, 0.0), "CR": (0.0, 0.45, 0.45, 0.15), "MC": BLOCK_COLOURS["MC"]}


@check("BUG-11-colour-table", bug="BUG-11")
def b11_table(ctx):
    """Writing, the figure triangle and the end mark of each block take the block's colours; Focus stays teal;
    a figure in the body after the blocks stays teal."""
    d = ctx.doc("p56_block_colours")
    wrong, seen = [], 0
    for key in ("QC", "ES", "CR", "MC"):
        p, group = page_with(d, "GROUP" + key)
        marks = [r for r in L.shapes(p) if near(r["width"], 5.2, 0.15) and near(r["height"], 5.2, 0.15)
                 and r["top"] < group.base + 2 and r["bottom"] > group.base - 7]
        tris = sorted((r for r in L.shapes(p) if near(r["width"], 5.8, 0.15) and near(r["height"], 5.8, 0.15)
                       and r["top"] > group.base), key=lambda r: r["top"])
        words = [ln.at("Writing")[0] for ln in L.lines(p) if "Writing" in ln.text]
        words += [ln.at("Writing")[0] for ln in L.lines(p, x_from=300) if "Writing" in ln.text]
        word = min((w for w in words if w["top"] > group.base - 7), key=lambda w: w["top"], default=None)
        if not marks or not tris or word is None:
            wrong.append(f"{key}: missing mark/triangle/Writing")
            continue
        for what, got, ref in (("end mark", L.color(marks[0]), END_MARKS[key]), ("triangle", L.color(tris[0]), BLOCK_COLOURS[key]),
                               ("Writing", L.color(word), BLOCK_COLOURS[key])):
            seen += 1
            if not L.same_color(got, ref):
                wrong.append(f"{key} {what}={got}")
    p, body = page_with(d, "BODYFIGURE")
    tri = [r for r in L.shapes(p) if near(r["width"], 5.8, 0.15) and near(r["height"], 5.8, 0.15)
           and abs(r["bottom"] - body.base) < 7]
    if not tri or not L.same_color(L.color(tri[0]), BLOCK_COLOURS["ES"]):
        wrong.append(f"body figure triangle={L.color(tri[0]) if tri else None}")
    labels = []
    for page in d.pages:
        labels += [c for ln in L.lines(page) + L.lines(page, x_from=300) if "FOCUSONCONCEPTS" in ln.text for c in ln.at("FOCUSONCONCEPTS")[:1]]
    bars = [r for page in d.pages for r in L.shapes(page) if near(r["height"], 13.0, 0.3) and near(r["width"], 99.6, 0.5)]
    if len(labels) < 3 or not bars or any(not L.same_color(L.color(r), BLOCK_COLOURS["ES"]) for r in bars):
        wrong.append(f"focus bars={[L.color(r) for r in bars][:3]}, labels={len(labels)}")
    return seen == 12 and not wrong, f"marks checked={seen}, wrong={wrong[:5]}"


def legend_gaps(page, key, colour):
    head = L.find(page, key)
    icons = sorted((r for r in L.shapes(page) if near(r["width"], 8.8, 0.7) and near(r["height"], 9.0, 0.7)
                    and r["top"] < head.base + 2 and r["bottom"] > head.base - 8), key=lambda r: r["x0"])
    words = {w: head.at(w) for w in ("GraphingUtility", "CAS")}
    first, second = icons[0], icons[-1]
    title_end = max(c["x1"] for c in head.chars if c["x1"] < first["x0"])
    g, cas = words["GraphingUtility"], words["CAS"]
    fonts = {L.clean_font(c["fontname"]).split("(")[0] for c in g + cas if c["text"].strip()}
    colours = all(L.same_color(L.color(c), colour) for c in g + cas if c["text"].strip())
    return first["x0"] - title_end, g[0]["x0"] - first["x1"], second["x0"] - g[-1]["x1"], fonts, round(g[0]["size"], 2), colours


@check("BUG-13-review-legend", bug="BUG-13")
def b13_legend(ctx):
    p, _ = page_with(ctx.doc("p56_block_colours"), "REVIEWEXERCISES")
    a, b, c, fonts, size, colours = legend_gaps(p, "REVIEWEXERCISES", BLOCK_COLOURS["CR"])
    ok, text = compare([("titleToIcon", a, 20.3), ("iconToLabel", b, 3.9), ("labelToIcon", c, 14.4)], 0.3)
    return ok and colours, f"{text}; label colour is the block's={colours}"


@check("BUG-16-legend-type", bug="BUG-16")
def b16_type(ctx):
    p, _ = page_with(ctx.doc("p56_block_colours"), "EXERCISESET")
    *_, fonts, size, colours = legend_gaps(p, "EXERCISESET", BLOCK_COLOURS["ES"])
    ok = all(f.startswith("FiraSans-Regular") for f in fonts) and near(size, 8 * 0.99626 * 1.06, 0.1) and colours
    return ok, f"legend fonts={sorted(fonts)}, size={size}, block colour={colours}"


@check("BUG-15-note", bug="BUG-15")
def b15_note(ctx):
    d = ctx.doc("p56_block_colours")
    qpage, head = page_with(d, "QUICKCHECKEXERCISES")
    apage, ans = page_with(d, "QUICKCHECKANSWERS")
    number = d.pages.index(apage) + 1
    chars = head.chars
    start = next(i for i, c in enumerate(chars) if c["text"] == "(")
    gap = chars[start]["x0"] - chars[start - 1]["x1"]
    note = chars[start:]
    italic = "Italic" in L.clean_font(note[2]["fontname"]) and "Italic" not in L.clean_font(note[0]["fontname"])
    blue = all(L.same_color(L.color(c), BLOCK_COLOURS["QC"]) for c in note if c["text"].strip())
    off = L.text_of(ctx.doc("p57_note_off"))
    ok = (f"(Seepage{number}foranswers.)" in head.text and "EXERCISES0.1" in head.text and "ANSWERS0.1" in ans.text
          and qpage != apage and near(gap, 15.0, 0.4) and italic and blue and "??" not in L.text_of(d)
          and "Seepage" not in off and "HIDDEN" not in off)
    return ok, (f"note='{head.text[-26:]}', answers on page {number}, gap={gap:.2f}, upright '(' + italic text={italic}, "
                f"blue={blue}, note without answers={'Seepage' in off}")


@check("BUG-24-lists", bug="BUG-24")
def b24_lists(ctx):
    d = ctx.doc("p55_lists_in_exercises")
    p = d.page(1)
    left = column_left(p)
    col = {k: L.find(p, k, x_to=300) for k in ("onto", "ITEMA", "ITEMB", "AFTERLIST")}
    seq = [col["onto"], col["ITEMA"], col["ITEMB"]]
    bullet = col["ITEMA"].chars[col["ITEMA"].chars.index(col["ITEMA"].at("ITEMA")[0]) - 1]
    after = col["AFTERLIST"]
    ordered = sorted((x for x in L.lines(p, x_to=300) if col["ITEMB"].base <= x.base <= after.base), key=lambda x: x.base)
    pitches = [b.base - a.base for a, b in zip(seq, seq[1:])] + [b.base - a.base for a, b in zip(ordered, ordered[1:])]
    nested = L.find(p, "NESTED", x_from=300)   # the left column has a line on the same baseline
    enum_b, last = L.find(p, "ENUMB"), L.find(p, "LASTEX")
    body = L.find(p, "BODYITEM")
    nb = [c for c in nested.chars if c["text"] == "•"][0]
    ok1, text = compare([("bullet", bullet["x0"] - left, 16.7), ("textAfterList", after.chars[0]["x0"] - left, 16.7)], 0.3)
    ok = (ok1 and all(near(v, 11.45, 0.15) for v in pitches) and near(nested.base - enum_b.base, 11.45, 0.15)
          and near(last.base - nested.base, 13.45, 0.25) and near(body.chars[0]["x0"], 206.7, 0.3)
          and 30 < nb["x0"] - (left + 263.1) < 37)
    return ok, f"{text}; pitches={[round(v, 2) for v in pitches]}, after nested={last.base - nested.base:.2f}, body bullet x={body.chars[0]['x0']:.1f}"


@check("BUG-30-first-lines", bug="BUG-30")
def b30_first(ctx):
    """Rule centre = heading baseline + 7.0 and first baseline = rule centre + spec value, at the top of a page and
    in the middle of one; group description -> first exercise = 15.0."""
    want = {"QUICKCHECKEXERCISES": 19.0, "QUICKCHECKANSWERS": 19.0, "EXERCISESET": 18.2, "REVIEWEXERCISES": 18.9, "MAKINGCONNECTIONS": 18.9}
    bad, count, groups = [], 0, []
    for name in ("t-all", "t7-exercises", "t7-hard", "p31_exset_newpage", "p14_review_blocks"):
        for p in ctx.doc(name).pages:
            ls = L.lines(p)
            for r in L.shapes(p) + p.lines:
                if not (r["width"] > 400 and (near(r["height"], 1.99, 0.25) or (r["height"] < 0.1 and near(r.get("linewidth", 0), 1.99, 0.25)))):
                    continue
                centre = (r["top"] + r["bottom"]) / 2
                head = [x for x in ls if 0 < centre - x.base < 20]
                kind = next((k for k in want if head and k in head[-1].text), None)
                if kind is None:
                    continue
                first = min((x for x in L.lines(p, x_to=300) if x.base > centre + 2 and x.size > 8.4), key=lambda x: x.base)
                count += 1
                if not near(centre - head[-1].base, 7.0, 0.3) or not near(first.base - centre, want[kind], 0.3):
                    bad.append(f"{name} {kind[:9]} rule={centre - head[-1].base:.2f} first={first.base - centre:.2f}")
    for name, key in (("t7-hard", "Grouptext"), ("p14_review_blocks", "Find.")):
        p, desc = page_with(ctx.doc(name), key)
        nxt = min((x for x in L.lines(p, x_to=300) if x.base > desc.base + 2 and x.size > 8.4), key=lambda x: x.base)
        groups.append(round(nxt.base - desc.base, 2))
    ok = count >= 12 and not bad and all(near(v, 15.0, 0.3) for v in groups)
    return ok, f"headings checked={count}, wrong={bad[:4]}, description->first={groups}"


# =============================== batch 8: tables, figures, graphics ===============================
TABLE_HEAD = (0.2, 0.08, 0.0, 0.0)


def small_squares(page, size=5.8):
    return sorted((r for r in L.shapes(page) if near(r["width"], size, 0.2) and near(r["height"], size, 0.2)),
                  key=lambda r: (r["top"], r["x0"]))


def vrules(page, near_base, reach=45):
    return sorted({round(o["x0"] + o["width"] / 2, 2) for o in L.shapes(page) + page.lines
                   if o["width"] < 0.8 and 10 < o["height"] < 45 and abs(o["top"] - near_base) < reach})


@check("BUG-18-cells-filled", bug="BUG-18")
def b18_filled(ctx):
    """width= is shared out inside the columns: every shaded head cell reaches both of its rules, the head text is
    centred in its cell and the table is exactly as wide as asked."""
    p = ctx.doc("h7_blocktable_verso").page(2)
    head = L.find(p, "ABC")
    rules = vrules(p, head.base, 20)
    fills = sorted((r for r in L.shapes(p) if L.same_color(L.color(r), TABLE_HEAD) and r["height"] > 8
                    and r["top"] < head.base < r["bottom"] + 3), key=lambda r: r["x0"])
    cells = list(zip(rules, rules[1:]))
    if len(fills) != 3 or len(cells) != 3:
        return False, f"fills={len(fills)}, cells={len(cells)}"
    gaps = [max(abs(f["x0"] - a), abs(f["x1"] - b)) for f, (a, b) in zip(fills, cells)]
    centre = [abs((c["x0"] + c["x1"]) / 2 - (a + b) / 2) for c, (a, b) in zip([x for x in head.chars if x["text"] in "ABC"], cells)]
    width = rules[-1] - rules[0] + 0.5
    ok = max(gaps) < 0.8 and max(centre) < 0.8 and near(width, 500.2, 0.6)
    return ok, f"width={width:.1f}, fill-to-rule gaps={[round(g, 2) for g in gaps]}, text off centre={[round(c, 2) for c in centre]}"


@check("BUG-19-independent-calls", bug="BUG-19")
def b19_calls(ctx):
    """align and dir act on the call that names them and on no later call."""
    d = ctx.doc("p60_figure_sides")
    want = {1: [(206.7, 306.7), (206.7, 306.7), (465.4, 565.4)], 2: [(319.8, 419.8), (449.3, 549.3)]}
    got, ok = [], True
    for page, boxes in want.items():
        found = sorted((r for r in L.shapes(d.page(page)) if near(r["width"], 100, 0.6) and near(r["height"], 40, 0.6)),
                       key=lambda r: r["top"])
        got += [(round(r["x0"], 1), round(r["x1"], 1)) for r in found]
        ok = ok and len(found) == len(boxes) and all(near(r["x0"], a, 0.5) and near(r["x1"], b, 0.5) for r, (a, b) in zip(found, boxes))
    return ok, f"figure boxes={got}"


@check("BUG-20-caption-sides", bug="BUG-20")
def b20_sides(ctx):
    p = ctx.doc("p60_figure_sides").page(1)
    boxes = sorted((r for r in L.shapes(p) if near(r["width"], 100, 0.6) and near(r["height"], 40, 0.6)), key=lambda r: r["top"])
    tris = small_squares(p)
    if len(boxes) != 3 or len(tris) != 3:
        return False, f"boxes={len(boxes)}, triangles={len(tris)}"
    under, right, left = zip(boxes, tris)
    a = under[1]["top"] > under[0]["bottom"] and near(under[1]["x0"], under[0]["x0"], 0.5)
    gap_r = right[1]["x0"] - right[0]["x1"]
    gap_l = left[0]["x0"] - left[1]["x1"]
    cap_r, cap_l = L.find(p, "RIGHTCAP"), L.find(p, "LEFTCAP")
    ok = (a and near(gap_r, 14, 0.4) and near(gap_l, 14, 0.4) and cap_r.chars[0]["x0"] > right[1]["x1"]
          and cap_l.x1 < left[1]["x0"] and near(cap_r.base, right[0]["bottom"], 0.5) and near(cap_l.base, left[0]["bottom"], 0.5))
    return ok, f"under={a}, gap right of figure={gap_r:.2f}, gap left of figure={gap_l:.2f}"


@check("BUG-20-exercise-tables", bug="BUG-20")
def b20_tables(ctx):
    """Table Ex-k with the number of the exercise; set: centred, first column 26.8, rows 18.25, caption under the left
    edge; Review: flush right, no caption, first column shaded; the table counter of the book is not used up."""
    d = ctx.doc("p59_exercise_tables")
    text = L.text_of(d)
    p1 = d.page(1)
    head = L.find(p1, "TABA", x_from=300)
    rules = vrules(p1, head.base, 25)
    left, right = rules[0] - 0.25, rules[-1] + 0.25
    column = column_left(p1) + 263.1
    ys = sorted({round((o["top"] + o["bottom"]) / 2, 2) for o in L.shapes(p1) + p1.lines
                 if o["height"] < 0.8 and near(o["width"], right - left, 1.5) and abs(o["top"] - head.base) < 30})
    rows = [b - a for a, b in zip(ys, ys[1:])]
    tri = [t for t in small_squares(p1) if 0 < t["top"] - head.base < 45]
    after = L.find(p1, "AFTERTABLE", x_from=300)
    p3 = d.page(3)
    review = L.find(p3, "TABR", x_from=300)
    rrules = vrules(p3, review.base, 25)
    shade = [r for r in L.shapes(p3) if L.same_color(L.color(r), TABLE_HEAD) and abs(r["top"] - review.base) < 25]
    checks_ = {
        "labels": "TableEx-11" in text and "TableEx-12" in text and "TableEx-13" not in text,
        "body counter": "Table0.1.1" in text and "Table0.1.2" not in text,
        "centred": near((left + right) / 2, column + 239.2 / 2, 0.8),
        "first column 26.8": near(rules[1] - rules[0], 26.8, 0.3),
        "rows 18.25": bool(rows) and all(near(v, 18.25, 0.25) for v in rows),
        "caption under left edge": bool(tri) and near(tri[0]["x0"], left, 0.6),
        "text after table": near(after.chars[0]["x0"] - column, 16.7, 0.4),
        "review flush right": near(rrules[-1] + 0.25, column_left(p3) + 263.1 + 239.2, 0.8),
        "review first column": near(rrules[1] - rrules[0], 26.8, 0.3),
        "review shaded cells": len(shade) == 2 and all(near(r["x0"], rrules[0], 0.8) and near(r["x1"], rrules[1], 0.8) for r in shade),
    }
    bad = [k for k, v in checks_.items() if not v]
    return not bad, f"wrong={bad}; first column={rules[1] - rules[0]:.2f}, rows={[round(v, 2) for v in rows]}"


@check("BUG-20-exercise-panels", bug="BUG-20")
def b20_panels(ctx):
    d = ctx.doc("p59_exercise_tables")
    p = d.page(2)
    left = column_left(p)
    got, ok = [], True
    for w, h, column, dx, side in ((110, 50, 0, 19.4, True), (190, 30, 263.1, 19.4, False), (100, 30, 263.1, 25.7, True)):
        box = rect_where(p, lambda r: near(r["width"], w, 0.6) and near(r["height"], h, 0.6), "panel")
        marks = small_squares(p)
        if side:
            tri = [t for t in marks if near(t["x0"] - box["x1"], 14, 0.5) and abs(t["bottom"] - box["bottom"]) < 8]
        else:
            tri = [t for t in marks if near(t["x0"], box["x0"], 0.6) and 0 < t["top"] - box["bottom"] < 12]
        got.append((round(box["x0"] - left - column, 1), bool(tri)))
        ok = ok and near(box["x0"] - left - column, dx, 0.4) and bool(tri)
    ok = ok and "no room beside the figure" in d.log and "FigureEx-13" in L.text_of(d)
    return ok, f"(offset from column, caption in its place)={got}"


@check("BUG-21-margin-photo", bug="BUG-21")
def b21_photo(ctx):
    d = ctx.doc("p60_figure_sides")
    p = d.page(3)
    frames = [r for r in L.shapes(p) if near(r["width"], 131.9, 0.6) and near(r["height"], 109.8, 0.6)
              and L.same_color(L.color(r), (0.0, 0.0, 0.0, 0.3))]
    images = len(p.images)
    warned = "no-such-picture" in d.log and "not found" in d.log
    return images == 1 and len(frames) == 2 and warned, f"images placed={images}, grey frames={len(frames)}, warning={warned}"


@check("BUG-46-styles", bug="BUG-46")
def b46_styles(ctx):
    d = ctx.doc("p61_graphics_styles")
    p = d.page(1)
    area = [r for r in L.shapes(p) if near(r["width"], 60, 0.6) and near(r["height"], 30, 0.6)
            and L.same_color(L.color(r), (0.1, 0.0, 0.0, 0.1))]
    sans = L.find(p, "SANSLABEL").at("SANSLABEL")[0]
    turned = [c for c in p.chars if c["text"] in "TURNED" and abs(c["matrix"][1]) > 0.9]
    fonts = L.pdf_fonts(str(d.pdf_path))
    ok = (bool(area) and L.clean_font(sans["fontname"]).startswith("FiraSans-Medium") and near(sans["size"], 7.5 * 0.99626 * 1.06, 0.15)
          and len(turned) >= 6 and any(f.startswith("TeXGyreSchola-Italic") for f in fonts))
    return ok, (f"area filled={bool(area)}, label={L.clean_font(sans['fontname'])} {sans['size']:.2f}, turned glyphs={len(turned)}, "
                f"Schola italic={any(f.startswith('TeXGyreSchola-Italic') for f in fonts)}")


@check("GUARD-vdots-clear-of-rule")
def guard_vdots(ctx):
    """U-12: neither kind of vertical dots reaches the bottom rule of an open table."""
    p = ctx.doc("p58_vdots").page(1)
    rule = max((o for o in L.shapes(p) + p.lines if 15 < o["width"] < 200 and o["height"] < 0.8 and 55 < o["top"] < 700),
               key=lambda o: o["top"])
    top = (rule["top"] + rule["bottom"]) / 2 - 0.25
    dots = [o for o in p.curves if 0.7 < o["width"] < 1.5 and 0.7 < o["height"] < 1.5 and 0 < top - o["top"] < 30]
    clear = top - max(o["bottom"] for o in dots) if dots else None
    return clear is not None and clear > 1.0, f"clearance of the lowest drawn dot={clear}"


# =============================== batch 9: boxes, examples, references ===============================
EXAMPLE_RED = (0.0, 0.9, 0.9, 0.3)


def end_marks(page):
    """[(text on the line before the mark, gap)] for every end mark; the triangle in front of "Example n" is not one"""
    out = []
    for o in L.shapes(page):
        if not (near(o["width"], 5.8, 0.2) and near(o["height"], 5.8, 0.2) and L.same_color(L.color(o), EXAMPLE_RED)):
            continue
        chars = [c for c in page.chars if c["text"].strip() and abs((float(page.height) - c["matrix"][5]) - o["bottom"]) < 2]
        if any(c["text"] == "E" and 0 <= c["x0"] - o["x1"] < 7 for c in chars):
            continue
        before = sorted((c for c in chars if c["x1"] <= o["x0"] + 0.3), key=lambda c: c["x0"])
        out.append(("".join(c["text"] for c in before), o["x0"] - before[-1]["x1"] if before else None))
    return out


@check("BUG-26-places", bug="BUG-26")
def b26_places(ctx):
    """After a final display the mark stands 6.0 behind the next paragraph of text - in a list, a definition or after
    margin items, figures and footnotes - once per example; before a heading, a new example or the end of the
    document it stands alone, with a warning."""
    d = ctx.doc("p62_endmark_places")
    want = {"A": ["TAKEA"], "B": ["TAKEB"], "C": ["TAKEC"], "D": ["TAKED"], "E": ["TAKEE"], "F": [None],
            "G": [None, "nextexample."], "H": ["TAKEH"], "I": ["TAKEI"], "J": ["TAKEJ"], "K": [None]}
    wrong, seen = [], 0
    for page in d.pages:
        found = re.search(r"CASE([A-K])", (page.extract_text() or "").replace(" ", ""))
        if not found:
            continue
        case = found.group(1)
        seen += 1
        marks = end_marks(page)
        ok = len(marks) == len(want[case])
        for (text, gap), expected in zip(marks, want[case]):
            ok = ok and ((gap is None) if expected is None else (text.endswith(expected) and near(gap, 6.0, 0.3)))
        if not ok:
            wrong.append(f"{case}: {[(t[-12:], g if g is None else round(g, 1)) for t, g in marks]}")
    warned = d.log.count("No paragraph could take the end mark")
    return seen == 11 and not wrong and warned == 3, f"cases={seen}, wrong={wrong[:4]}, fallback warnings={warned}"


@check("BUG-22-all-names", bug="BUG-22")
def b22_names(ctx):
    d = ctx.doc("p63_box_display_ends")
    text = L.text_of(d)
    want = "REFS:Definition0.1.8;Theorem0.1.3;Warning0.1.4;Note0.1.5;Proof0.1.6;Example1."
    ok = want in text and "Theorem0.1.3startsasentence." in text and "??" not in text
    return ok, "all six names and Cref" if ok else text[text.find("REFS"):][:110]


@check("BUG-45-box-bottoms", bug="BUG-45")
def b45_bottoms(ctx):
    """Frame bottom 8.4 below the last formula baseline (+-1 for the depth of the formula); a formula too deep for
    that keeps clear of the frame."""
    d = ctx.doc("p63_box_display_ends")
    got, bad = {}, []
    for page in d.pages:
        for f in (o for o in L.shapes(page) if near(o["width"], 358.7, 0.5) and o["height"] > 15):
            inside = [x for x in L.lines(page) if f["top"] < x.base < f["bottom"]]
            if not inside:
                continue
            key = next((k for k in ("TEXTEND", "SHALLOW", "LIMIT", "FRAC", "ALIGN") if k in inside[0].text), None)
            if key is None or key in got:
                continue
            if key == "LIMIT":
                base = next(x for x in inside if x.text.startswith("lim")).base
            else:
                base = max(x.base for x in inside)
            got[key] = (round(f["bottom"] - base, 2), round(f["bottom"] - max(c["bottom"] for x in inside for c in x.chars), 2))
    for key in ("TEXTEND", "SHALLOW", "LIMIT", "ALIGN"):
        if key not in got or not near(got[key][0], 8.4, 1.0):
            bad.append(key)
    if "FRAC" not in got or not (-0.3 <= got["FRAC"][1] <= 4):
        bad.append("FRAC")
    return not bad, f"(baseline to frame bottom, clear under glyph boxes)={got}; wrong={bad}"


@check("BUG-35-distances", bug="BUG-35")
def b35_distances(ctx):
    d = ctx.doc("p63_box_display_ends")
    got = {}
    for page in d.pages:
        ls = sorted(L.lines(page), key=lambda x: x.base)
        for i, x in enumerate(ls):
            if "AFTERTEXT" in x.text:
                got["text->label"] = round(x.base - ls[i - 1].base, 2)
            if "AFTERBOX" in x.text:
                bottom = max(o["bottom"] for o in L.shapes(page) if near(o["width"], 358.7, 0.5) and o["bottom"] < x.base)
                got["frame->label"] = round(x.base - bottom, 2)
    ok = near(got.get("text->label", 0), 34.2, 0.2) and near(got.get("frame->label", 0), 25.55, 0.3)
    return ok, f"{got}"


@check("BUG-36-parts", bug="BUG-36")
def b36_parts(ctx):
    d = ctx.doc("p63_box_display_ends")
    _, ln = L.find_anywhere(d, "PARTS.")
    chars = [c for c in ln.chars if c["x0"] < ln.at("PARTS")[0]["x0"] and c["text"].strip()]
    parens = {L.clean_font(c["fontname"]).split("-")[-1] for c in chars if c["text"] in "()"}
    others = {L.clean_font(c["fontname"]).split("-")[-1] for c in chars if c["text"] not in "()"}
    label = "".join(c["text"] for c in chars)
    ok = parens == {"Bold"} and others == {"BoldItalic"} and label == "Solution(a)and(b)."
    return ok, f"label={label!r}, parentheses={sorted(parens)}, rest={sorted(others)}"


@check("BUG-50-family", bug="BUG-50")
def b50_family(ctx):
    d = ctx.doc("p63_box_display_ends")
    # LuaLaTeX keeps the lower case of real small capitals in the text layer, XeTeX writes capitals (ADR-02a)
    text = L.text_of(d).upper()
    star = next(x for p in d.pages for x in L.lines(p) if "STARBODY" in x.text)
    ok = ("0.1.6PROOFPROOFBODY" in text and "0.1.7PROOFHOOKBODY" in text and "0.1.8DEFINITION" in text
          and star.text.upper().startswith("PROOFOFTHELEMMA") and "QEDHOOK" in text)
    return ok, f"numbered proofs and next definition in order, unnumbered proof* ='{star.text[:34]}', end hook set={'QEDHOOK' in text}"


@check("GUARD-biography-pages")
def guard_bio(ctx):
    """U-10: on a recto page the panel and portrait take the recto edges; a biography that does not fit the rest of its
    page moves to the next page as a whole.  (One longer than a page still runs off it: recorded, ADR-46.)"""
    d = ctx.doc("p64_biography_variants")
    panels = [(p.page_number, r) for p in d.pages for r in L.shapes(p) if r["width"] > 400 and L.same_color(L.color(r), CMYK_YELLOW)]
    pages = sorted({n for n, _ in panels})
    recto_ok = bool(panels) and pages[0] % 2 == 1 and near(panels[0][1]["x0"], 63.3, 0.4) and near(panels[0][1]["x1"], 565.4, 0.4)
    whole = len(pages) == 2 and all(r["bottom"] <= 705 for _, r in panels)
    return recto_ok and whole, f"panels on pages {pages}, first panel x={panels[0][1]['x0']:.1f}..{panels[0][1]['x1']:.1f}, all inside the page={whole}"


# =============================== batch 10: annotations, remarks, bullet grid, reviewers ===============================
def first_line(page, key, **kw):
    return L.find(page, key, **kw)


@check("BUG-32-next-lines", bug="BUG-32")
def b32_next(ctx):
    """Label 15.2 under the formula (display, alignment, in the line); the next line - text or the next row - 17.9
    under the label."""
    p = ctx.doc("p65_annotation_spacing").page(1)
    ls = sorted(L.lines(p), key=lambda x: x.base)
    got = []
    for key, formula_key, after_key in (("f(x)L", "=", "TEXTAFTER"), ("FIRSTLABEL", "=", "NEXTROW"), ("inline", "Intheline", None)):
        label = next(x for x in ls if key in x.text and x.size < 8)
        # the brace is a line of its own, about 2 bp under the formula: skip it
        formula = [x for x in ls if x.base < label.base - 8 and x.size > 9 and x.text.strip(chr(0x23DF))][-1]
        got.append((f"{key[:5]}: formula->label", label.base - formula.base, 15.2))
        if after_key:
            after = next(x for x in ls if after_key in x.text.replace("\U0001d441", "N").replace("\U0001d438", "E")
                         or (after_key == "NEXTROW" and x.base > label.base and x.size > 9))
            got.append((f"{key[:5]}: label->next", after.base - label.base, 17.9))
    return compare(got, 0.3)


@check("BUG-41-remark-spacing", bug="BUG-41")
def b41_spacing(ctx):
    p = ctx.doc("h4_remark_math").page(1)
    before, number, after = L.find(p, "Remarktext"), L.find(p, "(1)"), L.find(p, "After.")
    num = number.at("(1)")[0]
    ok, text = compare([("textToFormula", number.base - before.base, 15.6), ("formulaToText", after.base - number.base, 15.7)], 0.3)
    roman = L.clean_font(num["fontname"]).startswith("TeXGyreTermes-Regular")
    return ok and roman, f"{text}; number in roman serif={roman}"


@check("BUG-37-list-spacing", bug="BUG-37")
def b37_list(ctx):
    d = ctx.doc("p66_bullets_two_columns")
    p = d.page(1)
    k = {w: L.find(p, w) for w in ("LEADTEXT", "ROWONE", "ROWTWO", "AFTERGRID", "SECONDPARA", "ROWDEEP", "secondlineofitshalf",
                                   "ROWNEXT", "AHEADING")}
    ok, text = compare([("textToGrid", k["ROWONE"].base - k["LEADTEXT"].base, 23.9),
                        ("rowPitch", k["ROWTWO"].base - k["ROWONE"].base, 14.94),
                        ("gridToText", k["AFTERGRID"].base - k["ROWTWO"].base, 23.9),
                        ("afterWrappedRow", k["ROWNEXT"].base - k["secondlineofitshalf"].base, 14.94),
                        ("gridToHeading", k["AHEADING"].base - k["ROWNEXT"].base, 42.0),
                        ("noIndent", k["AFTERGRID"].chars[0]["x0"], 206.7),
                        ("nextParagraphIndented", k["SECONDPARA"].chars[0]["x0"], 218.1)], 0.3)
    p2 = d.page(2)
    listed = L.find(p2, "LISTAFTER").base - L.find(p2, "ROWLAST").base
    return ok and near(listed, 23.9, 0.3), f"{text}; grid->list={listed:.2f}"


@check("BUG-17-columns", bug="BUG-17")
def b17_columns(ctx):
    p = ctx.doc("p67_reviewers_units").page(1)
    words = [w for w in p.extract_words() if w["text"].startswith("NAME")]
    xs = sorted({round(w["x0"], 1) for w in words})
    first = L.find(p, "NAMEONE")
    below = sorted({round(c["matrix"][5], 2) for c in p.chars if 63 < c["x0"] < 230 and 8 < c["size"] < 9}, reverse=True)
    pitches = [a - b for a, b in zip(below, below[1:])]
    unit = first.at("UNITONE")[0]
    name = first.at("NAMEONE")[0]
    fonts_ok = "Italic" in L.clean_font(unit["fontname"]) and "Italic" not in L.clean_font(name["fontname"])
    plain = "NAMETHREEGamma,PlainForm" in L.text_of(ctx.doc("p67_reviewers_units"))
    ok = (len(xs) == 3 and all(abs(a - b) <= 0.31 for a, b in zip(xs, (63.3, 234.4, 406.0))) and near(name["size"], 8.5, 0.1)
          and bool(pitches) and all(near(v, 11.0, 0.15) for v in pitches) and fonts_ok and plain)
    return ok, f"column x={xs}, size={name['size']:.2f}, pitches={[round(v, 2) for v in pitches][:3]}, name roman/unit italic={fonts_ok}, one-argument form={plain}"


@check("GUARD-isbn-lines")
def guard_isbn(ctx):
    """U-09, CMP-11: hard-broken lines are not indented and have no space between them."""
    p = ctx.doc("p67_reviewers_units").page(1)
    one, two = L.find(p, "ISBNONE"), L.find(p, "ISBNTWO")
    return compare([("x1", one.chars[0]["x0"], 206.7), ("x2", two.chars[0]["x0"], 206.7), ("pitch", two.base - one.base, 11.955)], 0.3)


# =============================== batch 11: API names and labels ===============================
@check("BUG-49-calls", bug="BUG-49")
def b49_calls(ctx):
    d = ctx.doc("p71_api_calls")
    text = L.text_of(d)
    front, body = d.page(1), None
    for page in d.pages:
        if any("COLVALUE" in x.text for x in L.lines(page)):
            body = page
    title = L.find(front, "FOREWORD")
    shapes = L.shapes(body) + body.lines
    rules = [o for o in shapes if o["height"] < 1.5 and o["width"] > 450]
    overlay = [r for r in L.shapes(body) if near(r["width"], 40, 0.5) and near(r["height"], 20, 0.5) and near(r["x0"], 300, 0.5) and near(r["top"], 640, 0.5)]
    wide = [r for r in L.shapes(body) if near(r["width"], 400, 0.6) and near(r["height"], 20, 0.6)]
    key = L.find(body, "KEYBOX")
    lemma = key.chars[0]
    links = [t for _, kind, t in L.link_targets(d) if kind == "goto"]
    heads = {}
    for page in d.pages:
        for ln in L.lines(page):
            for word in ("PRACTICESET", "WARMUP", "LOOKINGBACK", "BRIDGES"):
                if word in ln.text and word not in heads and ln.base > 60:   # not the running head
                    heads[word] = L.color(ln.at(word)[0])
    want = {"PRACTICESET": (1.0, 0.4, 0.0, 0.0), "WARMUP": (1.0, 0.4, 0.0, 0.0), "LOOKINGBACK": CMYK_RED, "BRIDGES": (1.0, 0.0, 0.3, 0.0)}
    checks_ = {
        "front title": near(title.base, 128.8, 0.2),
        "calcetcol": "COLVALUE=206.7" in text or "COLVALUE=190.6" in text,
        "rules": any(near(o["top"], 600, 1) for o in rules) and any(near(o["top"], 620, 1) for o in rules),
        "overlay": len(overlay) >= 1,
        "calcetfig and widefigure": "PLAINFIG" in text and bool(wide) and wide[0]["x0"] < 66,
        "chapter anchor": len(links) >= 1 and links[0] == body.page_number,
        "title= and accent=": "Lemma" in text.replace("LEMMA", "Lemma") and L.same_color(L.color(lemma), CMYK_RED),
        "a title with = stays a title": "EQUALSBOX" in text and ("CASE" in text.upper()),
        "block keys": all(w in heads and L.same_color(heads[w], c) for w, c in want.items()),
        "bracket on a new line is text": "[BRACKETTEXT]" in text,
        "label override": "OVERRIDDEN" in text and "Writing" not in text,
        "no replaced heading left": "EXERCISESET0.1" in text and text.count("EXERCISESET0.1") == 1,
    }
    bad = [k for k, v in checks_.items() if not v]
    return not bad, f"wrong={bad}"


VIETNAMESE = ("Ví dụ", "Lời giải", "định nghĩa", "định lý", "cảnh báo", "chú ý", "chứng minh", "Hình", "Bảng", "Chương",
              "BÀI TẬP", "CÂU HỎI KIỂM TRA NHANH", "ĐÁP ÁN KIỂM TRA NHANH", "Xem đáp án ở trang", "TRỌNG TÂM KHÁI NIỆM",
              "BÀI TẬP ÔN CHƯƠNG", "Ôn tập chương", "LIÊN HỆ KIẾN THỨC CHƯƠNG", "Liên hệ kiến thức chương", "Viết",
              "LÀM CHỦ CÔNG NGHỆ", "Công cụ vẽ đồ thị", "Mục lục")
ENGLISH = ("Example", "Solution", "Definition", "definition", "Theorem", "theorem", "Warning", "warning", "proof", "Proof",
           "Figure", "Table", "Chapter", "chapter", "EXERCISESET", "QUICKCHECK", "Seepage", "FOCUSONCONCEPTS",
           "REVIEWEXERCISES", "ReviewExercises", "MAKINGCONNECTIONS", "MakingConnections", "Writing", "TECHNOLOGYMASTERY",
           "GraphingUtility", "Contents", "CONTENTS")


@check("BUG-39-all-labels", bug="BUG-39")
def b39_all(ctx):
    """Every label in Vietnamese, none in English, diacritics intact (compared without case and spacing: the two
    engines write small capitals differently into the text layer)."""
    import unicodedata
    d = ctx.doc("p69_vietnamese_labels")

    def norm(t):
        return unicodedata.normalize("NFC", t).replace(" ", "").replace("\n", "").lower()
    got = norm("".join(p.extract_text() or "" for p in d.pages))
    missing = [w for w in VIETNAMESE if norm(w) not in got]
    left = [w for w in ENGLISH if norm(w) in got]
    joined = all(norm(w) in got for w in ("Địnhlý0.1.2vàVídụ1", "Hình0.1.1"))
    glyphs = "Missing character" not in d.log
    return not missing and not left and joined and glyphs, f"missing={missing}, English left={left}, cross references={joined}, all glyphs present={glyphs}"


@check("BUG-39-focus-bar", bug="BUG-39")
def b39_bar(ctx):
    """The Focus bar covers its label in both languages and keeps the spec width in English."""
    got = {}
    ok = True
    for name, word in (("p69_vietnamese_labels", "TRỌNG"), ("p70_english_labels", "FOCUSONCONCEPTS")):
        d = ctx.doc(name)
        page = next(p for p in d.pages if any(near(r["height"], 13.0, 0.3) and r["width"] > 80 and L.same_color(L.color(r), (1.0, 0.0, 0.3, 0.0))
                                              for r in L.shapes(p)))
        bar = next(r for r in L.shapes(page) if near(r["height"], 13.0, 0.3) and r["width"] > 80 and L.same_color(L.color(r), (1.0, 0.0, 0.3, 0.0)))
        white = [c for c in page.chars if bar["top"] < (c["top"] + c["bottom"]) / 2 < bar["bottom"] and bar["x0"] - 1 < c["x0"] < bar["x0"] + 200]
        right = max(c["x1"] for c in white)
        got[name[:3]] = (round(bar["width"], 2), round(bar["x1"] - right, 2))
        ok = ok and right <= bar["x1"] - 3
    return ok and near(got["p70"][0], 99.6, 0.3) and got["p69"][0] > 99.6, f"(bar width, space right of the label)={got}"


# =============================== batch 12: one source for the design values ===============================
@check("BUG-27-gate", bug="BUG-27")
def b27_gate(ctx):
    """The shell gate itself: exit status 0 on this tree, and a literal put into a module is reported."""
    import sys as _sys
    _sys.path.insert(0, str(ctx.root / "tests"))
    import check_hardcode
    import shutil
    import tempfile
    clean = check_hardcode.scan(ctx.root)
    with tempfile.TemporaryDirectory() as tmp:
        for f in list(ctx.root.glob("calcet*.sty")) + [ctx.root / "calcet.cls"]:
            shutil.copy(f, tmp)
        target = Path(tmp) / "calcet-boxes.sty"
        target.write_text(target.read_text(encoding="utf-8") + "\\newcommand\\planted{\\kern7bp\\hskip2em}\n", encoding="utf-8")
        planted = check_hardcode.scan(tmp)
    ok = not clean and len(planted) == 1 and planted[0][2] == ["7bp", "2em"]
    return ok, f"literals in the tree={len(clean)}, planted literal reported={[h for _, _, h, _ in planted]}"


@check("BUG-27-tokens-act", bug="BUG-27")
def b27_act(ctx):
    """Five values that were literals now follow \\calcetsetup."""
    def values(name):
        p = ctx.doc(name).page(1)
        run = L.find(p, "AFTERRUNIN")
        part = L.find(p, "PARTTEXT")
        i = part.chars.index(part.at("PARTTEXT")[0])
        marks = [r["width"] for r in L.shapes(p) if abs(r["width"] - r["height"]) < 0.05 and 4 < r["width"] < 14]
        curve = [o.get("linewidth", 0) for o in p.curves + p.lines if o.get("linewidth", 0) and abs(o["width"] - 80) < 3]
        grid = [o for o in p.curves + p.lines if abs(o.get("linewidth", 0) - 0.5) < 0.05 and o["height"] < 0.05 and 99 < o["width"] < 101]
        return [run.at("AFTERRUNIN")[0]["x0"] - run.at("RUNHEAD")[-1]["x1"], part.chars[i]["x0"] - part.chars[i - 1]["x1"],
                max(marks), max(curve), len(grid)]
    a, b = values("p72_tokens_default"), values("p73_tokens_changed")
    want_a, want_b = [10, 4, 5.2, 0.75, 12], [40, 24, 12, 4, 5]
    ok = all(near(x, y, 0.1) for x, y in zip(a, want_a)) and all(near(x, y, 0.1) for x, y in zip(b, want_b))
    return ok, f"default={[round(v, 2) for v in a]}, changed={[round(v, 2) for v in b]}"


@check("GUARD-unread-tokens-marked")
def guard_unread(ctx):
    """Every published token is read by a module, or its status says reference-only."""
    tok = "\n".join(re.sub(r"(?<!\\)%.*", "", x) for x in (ctx.root / "calcet-tokens.sty").read_text(encoding="utf-8").splitlines())
    code = "\n".join(re.sub(r"(?<!\\)%.*", "", x) for f in sorted(ctx.root.glob("calcet*.sty")) + [ctx.root / "calcet.cls"]
                     if f.name != "calcet-tokens.sty" for x in f.read_text(encoding="utf-8").splitlines())
    marked = set()
    for group in re.findall(r"\\calcetreferenceonly\{([^{}#]+)\}", tok):
        marked |= set(group.split(","))
    keys = dict.fromkeys(re.findall(r"\\calcetset\{([^{}#]+)\}", tok))
    typs = re.findall(r"\\calcetdeftyp\{([A-Z0-9]+)\}", tok)

    def read(key):
        k = re.escape(key)
        return bool(re.search(r"\\calcet(tok|num)\{" + k + r"\}", tok)) or ("{" + key + "}") in code or ("calcet@tok@" + key) in code
    unmarked = [k for k in keys if not read(k) and k not in marked]
    unmarked += [f"TYP-{t}" for t in typs if ("{" + t + "}") not in code and f"TYP-{t}/size" not in marked]
    stale = [k for k in marked if not k.startswith("TYP-") and read(k)]
    return not unmarked and not stale, f"marked={len(marked)}, unread and unmarked={unmarked[:5]}, marked but read={stale[:5]}"


# =============================== after batch 12: the chapter opener keeps its own space ===============================
@check("LEAD-01-clear-of-opener", bug="LEAD-01")
def lead01(ctx):
    """Whatever follows the chapter command, nothing of it lies above the baseline of the first heading (436.5)."""
    d = ctx.doc("p74_chapter_lead_text")
    bad, seen = [], 0
    for n in range(1, len(d.pdf.pages) + 1):
        p = d.page(n)
        lines = L.lines(p)
        if not any(25 < x.size < 40 for x in lines):
            continue                                   # not an opener page
        seen += 1
        name = max(x.base for x in lines if 25 < x.size < 40)
        # body-size text between the head of the page and the first-heading baseline = text on top of the opener
        early = [x for x in lines if x.size < 20 and x.base < 436.4]
        if early:
            bad.append((n, round(early[0].base, 1), early[0].text[:14]))
    return seen == 13 and not bad, f"openers={seen}, text above 436.5 on (page, baseline, text)={bad[:4]}; count={len(bad)}"


@check("LEAD-01-next-section", bug="LEAD-01")
def lead01_next(ctx):
    """A section after such text follows it at the normal distance; it is not pushed down a second time."""
    d = ctx.doc("p74_chapter_lead_text")
    page, tail = L.find_anywhere(d, "TAILPARA")
    first = L.find(d.page(page), "SECONDPARA")
    head = L.find(d.page(page), "AFTERPARA")
    gap = head.base - first.base
    return 12 < gap < 60, f"last lead line -> next heading baseline = {gap:.1f} bp"


@check("LEAD-01-glue-is-not-content", bug="LEAD-01")
def lead01_glue(ctx):
    """A label and a 20 bp vspace before the first section move it by exactly 20 bp, as before."""
    page, head = L.find_anywhere(ctx.doc("p74_chapter_lead_text"), "AFTERSPACE")
    return near(head.base, 456.5, 0.3), f"heading baseline = {head.base:.1f}"


# =============================== after batch 12: five defects the full demo brought out ===============================
def _flat(doc):
    return " ".join(ln.text for p in doc.pdf.pages for ln in L.lines(doc.page(p.page_number))).upper().replace(" ", "")


@check("LEAD-02-label-after-table", bug="LEAD-02")
def lead02(ctx):
    """A label written after a table gives the number and the kind of that table."""
    t = _flat(ctx.doc("p75_table_labels"))
    want = ["REFA0.1.1;TABLE0.1.1.", "REFB0.1.2;TABLE0.1.2.", "REFC0.1.3;0.1.1;EX-2."]
    missing = [w for w in want if w not in t]
    got = [t[t.find(k):t.find(k) + 28] for k in ("REFA", "REFB", "REFC")]
    return not missing, f"printed={got}"


@check("LEAD-03-subfig-centred", bug="LEAD-03")
def lead03(ctx):
    p = ctx.doc("p76_subfig_bullets").page(1)
    bars = sorted((r for r in L.shapes(p) if near(r["height"], 30, 0.2) and r["width"] > 80), key=lambda r: r["x0"])
    off = []
    for bar, key in zip(bars, ("(aaaa)", "(bbbb)")):
        ln = L.find(p, key)
        cs = ln.at(key)
        off.append((cs[0]["x0"] + cs[-1]["x1"]) / 2 - (bar["x0"] + bar["x1"]) / 2)
    return len(off) == 2 and all(abs(o) <= 0.5 for o in off), f"label centre - panel centre = {[round(o, 2) for o in off]}"


@check("LEAD-04-bullet-gutter", bug="LEAD-04")
def lead04(ctx):
    """Nothing of the left cell comes closer than 8 bp to the bullet of the right cell."""
    p = ctx.doc("p76_subfig_bullets").page(2)
    right = [c for c in p.chars if c["text"] == "•"]
    x2 = max(c["x0"] for c in right)
    x1 = min(c["x0"] for c in right)
    rows = [c["top"] for c in right if near(c["x0"], x2, 0.5)]
    below = [c for c in p.chars if c["text"].strip() and x1 + 1 < c["x0"] < x2 - 0.5 and c["top"] > min(rows) - 3
             and c["top"] < max(rows) + 45]
    gap = x2 - max(c["x1"] for c in below)
    return gap >= 8, f"smallest room left of the right-hand bullet = {gap:.2f} bp"


@check("LEAD-04-endmark-not-in-cell", bug="LEAD-04")
def lead04_mark(ctx):
    p = ctx.doc("p76_subfig_bullets").page(2)
    nxt = L.find(p, "NEXTPARA")
    marks = [o for o in L.shapes(p) if near(o["width"], 5.8, 0.2) and near(o["height"], 5.8, 0.3)
             and L.color(o) and o["x0"] > 100]
    ends = sorted(marks, key=lambda o: o["top"])[-1]
    last = max(ln.base for ln in L.lines(p) if ln.base < nxt.base + 30)
    return len(marks) == 2 and ends["top"] > nxt.base - 12, \
        f"triangles={len(marks)}, lowest one at y={ends['bottom']:.1f}, paragraph after the grid at {nxt.base:.1f}"


@check("LEAD-05-headings-keep", bug="LEAD-05")
def lead05(ctx):
    """15 headings placed where each of them used to be left alone at the bottom of a page."""
    d = ctx.doc("p77_heading_breaks")
    text = ["".join(c["text"] for c in d.page(i + 1).chars if c["text"].strip()).upper() for i in range(len(d.pdf.pages))]
    heads = [i for i, t in enumerate(text) if "ANSWERS" in t]
    alone = []
    for n in range(15):
        b = next((i for i, t in enumerate(text) if "BQ%02dQ" % n in t), None)
        a = heads[0] if n == 14 else next((i for i, t in enumerate(text) if "HQ%02dQ" % n in t), None)
        if a is None or b is None or a != b:
            alone.append((n, a, b))
    return not alone, f"heading and what follows on different pages: {alone}"

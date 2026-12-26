"""Sinh trang thu Giai doan 4 tu SO DO tren trang goc (khong chua chu cua sach).

NoS    : neo DUY NHAT baseline dong tieu de; so dong va thut le cua noi dung lay
         tu trang goc. Vi tri hop, thanh va cac baseline con lai la ket qua cua class.
Icon   : neo mot dong chu tai baseline cua dong goc canh icon; x dat theo CF-07,
         y la MAC DINH cua class.
Caption: neo DINH (hoac DAY) vat the gia tai so do cua rule/hinh goc -- so do nay
         doc lap voi o vuong caption.
"""
import json
import pathlib

import numpy as np

from compare import reference
from lines import lines
from margin_measure import anchor_baseline, icons, mask, nos, squares

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "pages"
NL = "\\newline\n"
FILL = "Hold the line here."

NOS = {"mg-nos2": (11, 2), "mg-nos6": (15, 6), "mg-nos15": (24, 15),
       "mg-nos13": (22, 13), "mg-nos1": (10, 1)}
# ten: (trang PDF, so trang, loai, mep phai icon so voi L)  -- CF-07
ICONS = {"mg-globe3": (12, 3, "globe", -39), "mg-globe15": (24, 15, "globe", -39),
         "mg-globe1": (10, 1, "globe", -39), "mg-globe109": (118, 109, "globe", -25),
         "mg-globe7": (7, 7, "globe", -25), "mg-gears117": (126, 117, "gears", -25),
         "mg-gears115": (124, 115, "gears", -25), "mg-hand13": (22, 13, "hand", -32)}
CYAN = (0, 158, 231)


def doc(folio, body, roman=False):
    t = ["% Sinh tu tests/gen_margin.py -- khong sua tay", "\\documentclass{ib-physics}",
         "\\input{rhythm-body}", "\\begin{document}"]
    if roman:
        t.append("\\pagenumbering{roman}")
    ch = 3 if folio > 100 else 1
    t += ["\\setcounter{page}{%d}\\thispagestyle{empty}" % folio,
          "\\ibSetChapterColors{%d}\\setcounter{chapter}{%d}" % (ch, ch),
          body, "\\null", "\\end{document}", ""]
    return "\n".join(t)


def at(y, content, before="0pt"):
    return "\\ibAtBaseline{%d}{%s}{%%\n%s}" % (y, before, content)


def at_top(y, content):
    """Dinh cua vat the DAU TIEN trong content nam tai y px."""
    return ("\\null\\par\\nointerlineskip\\vbox to0pt{\\kern\\dimexpr\\ibpx{%d}-\\ibTopMargin-"
            "\\topskip\\relax\\nointerlineskip\\vbox{%%\n\\hsize=\\textwidth \\linewidth=\\textwidth\n%s}\\vss}"
            % (y, content))


def nos_page(name, pdf, folio, expect):
    a = reference(pdf)
    n = nos(a, folio)[0]
    ls = [l for l in lines(a, folio) if n["box"][2] - 5 <= l[0] <= n["stem_bottom"] + 8]
    head, rest = ls[0], ls[1:]
    paras, cur = [], []
    for k, l in enumerate(rest):
        indented = 25 <= l[3] <= 50
        if cur and indented:
            paras.append(cur)
            cur = []
        cur.append(l)
    paras.append(cur)
    body = ""
    for i, p in enumerate(paras):
        # doan dau theo sau tieu de: de class tu bo thut. Dong lech xa (trich dan
        # canh giua) duoc dat bang \hspace* dung do lech do duoc.
        rows = []
        for l in p:
            rows.append(("\\hspace*{\\ibpx{%d}}" % l[3] if l[3] > 60 else "") + FILL)
        body += NL.join(rows) + "\\par\n"
    env = "\\begin{ibNoS}{Topic heading}\n%s\\end{ibNoS}\n" % body
    (OUT / (name + ".tex")).write_text(doc(folio, at(head[0], env, "\\ibPreNoS")), encoding="utf-8")
    expect[name] = dict(kind="nos", pdf=pdf, folio=folio, nos=n, baselines=[l[0] for l in ls])


def icon_page(name, pdf, folio, kind, right, expect):
    a = reference(pdf)
    L = 391 if folio % 2 else 424
    boxes = [b for b in icons(a, folio, kind) if abs((b[1] - L) - right) <= 3]
    box = boxes[-1]
    base = anchor_baseline(a, folio, box[2])
    # xen mot dong thut dau dong: vi tri ngang khong duoc phu thuoc thut le
    content = "\\ib%s[%d]%s Text beside the icon.\\par\n" % (
        {"globe": "globe", "gears": "gears", "hand": "hand"}[kind], right, "")
    (OUT / (name + ".tex")).write_text(
        doc(folio, at(base, content), roman=(folio == 7 and pdf == 7)), encoding="utf-8")
    expect[name] = dict(kind="icon", pdf=pdf, folio=folio, icon=kind, box=box, base=base)


def rule_tops(a, x0, x1):
    """Dinh cac rule cyan DAM dai trong khoang x."""
    m = mask(a[:, x0:x1], CYAN, 150)
    ys = np.where(m.sum(1) > 0.85 * (x1 - x0))[0]
    groups = []
    for y in ys:
        if groups and y - groups[-1][1] <= 1:
            groups[-1][1] = int(y)
        else:
            groups.append([int(y), int(y)])
    return groups


def caption_pages(expect):
    # (1) caption le, dinh canh dinh bang: bang 1.2 (trang 2) va 1.3 (trang 3)
    for name, pdf, folio, x0, x1 in [("mg-captop2", 11, 2, 430, 1420),
                                     ("mg-captop3", 12, 3, 400, 795),
                                     ("mg-captop114", 123, 114, 430, 1070)]:
        a = reference(pdf)
        L = 391 if folio % 2 else 424
        # rule dau cua BANG (trang 114 co net cyan cua hinh o nua tren)
        first = [g for g in rule_tops(a, x0, x1) if g[0] > (1300 if folio == 114 else 0)][0]
        sq = min((s for s in squares(a) if s[0] < L - 150), key=lambda s: abs(s[1] - first[0]))
        top = first[0]
        body = at_top(top, "\\ibWithMarginCaption{table}{Short description of the table shown}"
                    "{\\hbox{\\color{ibCyan}\\rule{\\ibpx{300}}{\\ibpx{3}}}\\kern\\ibpx{200}}")
        (OUT / (name + ".tex")).write_text(doc(folio, body), encoding="utf-8")
        expect[name] = dict(kind="captop", pdf=pdf, folio=folio, top=top, square=sq)
    # (2) caption duoi: hai bang song song trang 5, do day rule cuoi
    a = reference(14)
    groups = [g for g in rule_tops(a, 160, 750) if g[1] < 1400]
    bottom = groups[-1][1] + 1
    sq = min(squares(a), key=lambda s: abs(s[1] - bottom - 25) + abs(s[0] - 148))
    obj = "\\hbox{\\color{ibCyan}\\rule{\\ibpx{611}}{\\ibpx{2}}}"
    body = at_top(bottom - 2,
                  "\\begin{ibFullBlock}\\leftskip=\\ibpx{16}"
                  "\\ibWithCaptionBelow{table}{A description below the table}{%s}"
                  "\\end{ibFullBlock}\n" % obj)
    (OUT / "mg-capbelow5.tex").write_text(doc(5, body), encoding="utf-8")
    expect["mg-capbelow5"] = dict(kind="capbelow", pdf=14, folio=5, bottom=bottom, square=sq)
    # (3) caption le canh day: bang 1.1 o trang mo chuong
    a = reference(10)
    prev = [l for l in lines(a, 1) if 1560 <= l[0] <= 1610]
    capsq = min((s for s in squares(a) if s[0] < 200), key=lambda s: abs(s[1] - 1558))
    body = at(prev[0][0], "\\noindent Text above.\\newline Last line.\\par\n"
              "\\ibMarginCaptionAtBaseline{table}{Short units}\n")
    (OUT / "mg-capbase1.tex").write_text(doc(1, body), encoding="utf-8")
    expect["mg-capbase1"] = dict(kind="capbase", pdf=10, folio=1, square=capsq,
                                 baselines=[l[0] for l in prev])


def main():
    expect = {}
    for name, (pdf, folio) in NOS.items():
        nos_page(name, pdf, folio, expect)
    for name, spec in ICONS.items():
        icon_page(name, *spec, expect=expect)
    caption_pages(expect)
    (ROOT / "margin_expect.json").write_text(
        json.dumps(expect, indent=1, default=int), encoding="utf-8")
    print("da sinh", len(expect), "trang")


if __name__ == "__main__":
    main()

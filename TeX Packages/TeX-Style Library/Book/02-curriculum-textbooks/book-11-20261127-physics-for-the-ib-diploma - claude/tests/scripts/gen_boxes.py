"""Sinh trang thu Giai doan 5. KHONG chua chu cua sach: chu gia chi mo phong cau truc
(loai khoi, so dong, cap thut). Neo DUY NHAT dinh hop tai y do tren trang goc; moi
baseline, mep va chieu cao con lai la ket qua cua class.

Khoang do NOI DUNG quyet dinh (cho cua hinh, dong cong thuc) duoc dua vao bang
\\vskip va danh dau "gia lap" -- phep so qua cac khoang do khong kiem class.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "pages"
BS = "\\"
NL = BS + "newline\n"
W = "Hold the line here."


def lines(n):
    return NL.join([W] * n)


def gap(px):
    """Gia lap khoang do noi dung (px tren trang goc)."""
    return "\\par\\vskip\\ibpx{%s}\n" % px


def items(env, entries):
    return "\\begin{%s}\n" % env + "".join("\\item %s\n" % e for e in entries) + "\\end{%s}" % env


def parts(entries):
    return items("ibparts", entries)


def at_top(y, content):
    return ("\\null\\par\\nointerlineskip\\vbox to0pt{\\kern\\dimexpr\\ibpx{%d}-\\ibTopMargin-"
            "\\topskip\\relax\\nointerlineskip\\vbox{%%\n\\hsize=\\textwidth \\linewidth=\\textwidth\n%s}\\vss}"
            % (y, content))


def env(name, body, args=""):
    return "\\begin{%s}%s\n%s\n\\end{%s}" % (name, args, body, name)


def doc(folio, body, extra=""):
    ch = 3 if folio > 100 else 1
    return "\n".join([
        "% Sinh tu tests/gen_boxes.py -- khong sua tay", "\\documentclass{ib-physics}",
        "\\input{rhythm-body}", "\\begin{document}",
        "\\setcounter{page}{%d}\\thispagestyle{empty}" % folio,
        "\\ibSetChapterColors{%d}\\setcounter{chapter}{%d}" % (ch, ch),
        "\\ibType{BODY}\\ibRagged" + extra, body, "\\null", "\\end{document}", ""])


# ---------------- cac trang ----------------
def q116():
    qs = [2, 2, 2, 1, 3, 2, 2, 3, 2, 2]
    body = env("ibQuestions", "".join("\\item %s\n" % lines(n) for n in qs), "[%s]" % W)
    return doc(116, at_top(1048, body), "\\setcounter{ibq}{5}")


def q6():
    one = lambda n, k: "%s\n%s" % (lines(n), parts([W] * k))
    body = env("ibQuestions", "".join("\\item %s\n" % one(n, k)
                                      for n, k in [(1, 4), (1, 4), (1, 3), (2, 3)]))
    return doc(6, at_top(479, body))


def q118():
    body = env("ibQuestions", "".join("\\item %s\n" % lines(2) for _ in range(3)), "[%s]" % W)
    return doc(118, at_top(181, body), "\\setcounter{ibq}{19}")


def we6():
    sol = env("ibSolution", W + "\\par\n\\vskip-\\parskip" + gap(7) + "\\ibBoxIndent " + W
              + gap(22) + "\\vskip-\\parskip\n" + lines(2))
    return doc(6, at_top(181, env("ibExample", W + "\n" + sol)), "\\setcounter{ibexample}{1}")


def we11():
    sol = env("ibSolution", lines(4) + "\n\n" + lines(3))
    return doc(11, at_top(181, env("ibExample", lines(3) + "\n" + sol)))


def we18():
    # hinh o nua phai: de bai va panel loi giai chi chiem nua trai
    q = lines(4) + "\n" + parts([W, W])
    sol = env("ibSolution", parts([lines(2)]) + "\n\\vskip\\ibBoxPar\n"
              + "\\begin{ibparts}[start=2]\n\\item %s\n\\end{ibparts}" % lines(2), "[446]")
    return doc(18, at_top(181, env("ibExample", q + "\n" + sol)), "\\setcounter{ibexample}{5}")


# trang 4, 10: hop vi du co cong thuc THAT (cong thuc vat li chuan)
def we4():
    q = (W + "\n" + "\\ibBoxEq{P=\\frac{mgh}{t}}\n" + lines(2))
    sol = env("ibSolution", "\\ibBoxEq{P=\\frac{mgh}{t}=\\frac{1.5\\times9.81\\times1.128}{4.79}}\n"
              + lines(3) + "\\par\n\\ibBoxEq{P=\\qty{3.5}{\\watt}}")
    return doc(4, at_top(181, env("ibExample", q + "\n" + sol)))


def we10():
    q = lines(1) + "\n" + parts([W, W, W])
    nxt = "\n\\vskip\\ibBoxPar\n\\begin{ibparts}[start=%d]\n\\item %s\n\\end{ibparts}"
    sol = env("ibSolution", parts([W]) + nxt % (2, W)
              + nxt % (3, "Hold the line $\\ibfrac{1}{50}$"))
    return doc(10, at_top(995, env("ibExample", q + "\n" + sol)), "\\setcounter{ibexample}{2}")


def q112():
    # hinh va chu thich o giua (354 -> 825) la cho gia lap; chu canh anh chi do nua trai
    narrow = ("\\begin{ibparts}\n\\item %s\n\\begin{ibparts}\n\\item %s\n\\item %s\n"
              "\\end{ibparts}\n\\item %s\n\\item %s\n\\end{ibparts}"
              % (lines(2), W, W, lines(3), lines(2)))
    q = ["%s\n%s" % (lines(1), parts([W, W])),
         lines(3) + "\\par" + gap(445) + narrow, lines(6)]
    body = env("ibQuestions", "".join("\\item %s\n" % e for e in q))
    return doc(112, at_top(181, body), "\\setcounter{ibq}{2}")


def tok(folio, y, lead, n):
    body = env("ibToK", "\\ibToKLead{%s}\n%s" % (lines(lead), lines(n)), "{%s}" % W)
    return doc(folio, at_top(y, body))


def band_def():
    body = env("ibBandBox", "\\ibkey{Hold} the line here." + NL + W, "[def]")
    return doc(111, at_top(409, body))


def band_chain():
    # 1393: dong than TRUOC dai; dinh dai va dong ke tiep do class quyet dinh (VR-34a)
    c = "\\ibAtBaseline{1393}{0pt}{%%\n\\noindent %s\\par\n%s\n\\noindent %s\\par}" % (
        W, env("ibBandBox", "If the line holds here."), W)
    return doc(11, c)


def panel118():
    qs = items("ibpanelq", [items("ibpanelparts", [lines(n) for n in (3, 6, 2, 4, 1)])])
    # khoang 702 -> 1230 la cho cua hinh (gia lap): 528 - 31 - 14.9
    b = lines(6) + "\\par\\vskip-\\parskip" + gap(497) + lines(3) + "\\par\n" + qs
    return doc(118, at_top(470, env("ibPanel", b, "{Utilizations}{%s}" % W)))


def panel113():
    # 396,428 la doan 2; 428 -> 970 la cho cua hinh (gia lap)
    b = (lines(4) + "\n\n" + lines(2) + "\\par\\vskip-\\parskip" + gap(526)
         + items("ibpanelq", [lines(3)]))
    return doc(113, at_top(181, env("ibPanel", b, "{Additional\\\\Perspectives}{%s}" % W)))


def tok_wide():
    long = " ".join([W] * 26)
    body = env("ibToK", "\\ibToKLead{%s}\n%s" % (W, long), "[wide]{%s}" % W)
    return doc(2, at_top(1415, body))


PAGES = {
    "bx-q116": q116(), "bx-q6": q6(), "bx-q118": q118(),
    "bx-we6": we6(), "bx-we11": we11(), "bx-we18": we18(),
    "bx-tok18": tok(18, 633, 1, 6), "bx-tok111": tok(111, 1641, 2, 4),
    "bx-banddef": band_def(), "bx-bandchain": band_chain(),
    "bx-panel113": panel113(), "bx-panel118": panel118(),
    "bx-tokwide": tok_wide(),
    "bx-we4": we4(), "bx-we10": we10(), "bx-q112": q112(),
}

if __name__ == "__main__":
    for name, text in PAGES.items():
        (OUT / (name + ".tex")).write_text(text, encoding="utf-8")
    print("wrote", len(PAGES), "pages")

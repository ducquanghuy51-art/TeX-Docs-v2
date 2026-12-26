"""Sinh trang thu Giai doan 7 (bang, hinh, do thi) tu SO DO tren trang goc.

KHONG chua chu cua sach: o bang la chu gia, hinh la khoi xam co kich thuoc do tren
anh goc (ke ca phan dem trong anh). Moi trang neo DUNG MOT diem; kich thuoc vat the
va be rong cot la dau vao, con vi tri chu thich, rule, chu trong o la ket qua cua class.

Chay:  python gen_floats.py  (ghi pages/tf-*.tex, pages/fg-*.tex)
"""
import pathlib

from gen_margin import at, at_top

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "pages"
B = chr(92)


def doc(folio, body, extra=""):
    ch = 3 if folio > 100 else 1
    t = ["% Sinh tu tests/gen_floats.py -- khong sua tay",
         r"\documentclass{ib-physics}", r"\input{rhythm-body}", extra,
         r"\begin{document}",
         r"\setcounter{page}{%d}\thispagestyle{empty}" % folio,
         r"\ibSetChapterColors{%d}\setcounter{chapter}{%d}" % (ch, ch),
         body, r"\null", r"\end{document}", ""]
    return "\n".join(t)


def table(opts, cols, head, rows):
    return ("\\begin{ibtable}[%s]{%s}{%s}\n" % (opts, cols, head)
            + "".join(r + " \\\\\n" for r in rows) + "\\end{ibtable}")


def words(n, ncol):
    """n hang du lieu gia; cot dau la chu, cot sau la so mu."""
    a = ["name", "nominal", "mean", "number", "mass unit", "metre run", "measure"]
    out = []
    for i in range(n):
        cells = [a[i % len(a)]]
        for c in range(1, ncol):
            cells.append("margin" if c == 1 and ncol == 3 else r"10\textsuperscript{%d}" % (3 + i))
        out.append(" & ".join(cells))
    return out


def ph(w, h, pad=0):
    s = r"\ibPlaceholder{%s}{%s}" % (w, h)
    return (r"\hbox{\kern\ibpx{%s}%s}" % (pad, s)) if pad else s


PAGES = {}


def page(name, folio, body, extra=""):
    PAGES[name] = doc(folio, body, extra)


# ---------------------------------------------------------------- bang
# at_top nhan y cua MEP TREN rule dau = tam - nua be day (1.4 px)
page("tf-2", 2, at_top(753, (
    r"\ibtablefloat{Short description of units}{%" "\n"
    + table("dense=compact,width=column", "L{336}L{437}L{240}",
            "Derived & Name & Combined", words(11, 3))
    + "}\n" r"\noindent Text after the table.\par")))

page("tf-3", 3, at_top(666, (
    r"\ibtablefloat{Short description of prefixes}{%" "\n"
    + table("dense=compact,width=416", "L{130}L{170}L{99}", "Name & Mark & Value",
            words(12, 3)) + "}")))

page("tf-5a", 5, at_top(456, (
    r"\ibtablefloat{Short description of the masses listed}{%" "\n"
    + table("dense=relaxed,width=433", "L{312}L{121}", "Name & Mass", words(11, 2))
    + "}")))

page("tf-5b", 5, at_top(945, (
    r"\ibtablepair[offset=636]{The range of the first set of values}{%" "\n"
    + table("dense=relaxed,width=612", "L{491}L{121}", "Name & \\hspace*{-\\ibpx{16}}Size", words(11, 2))
    + "}{The range of the second set of values}{%\n"
    + table("dense=relaxed,width=619", "L{479}L{140}", "Name & \\hspace*{-\\ibpx{49}}Interval", words(11, 2))
    + "}\n" r"\noindent Text after.\par")))

page("tf-114", 114, at_top(1428, (
    r"\ibtablefloat{Some short description of values for materials}{%" "\n"
    + table("dense=relaxed,width=659", "L{320}L{322}", "Material & Value", words(7, 2))
    + "}\n" r"\noindent Text after the table.\par")))

# ---------------------------------------------------------------- do thi (M1)


def graph(w, h, opts):
    return ("\\begin{tikzpicture}\\begin{axis}[ibplot, ibsize={%d}{%d}, %s]\n" % (w, h, opts)
            + "\\addplot[ibdata,domain=0:5] {x*x/2};\n\\end{axis}\\end{tikzpicture}")


page("fg-m1a", 13, at_top(960, (
    r"\ibfigure{Showing a short description of the graph}{%" "\n"
    + graph(583, 478, "xmin=0,xmax=11,ymin=0,ymax=45, xtick distance=1, ytick distance=5,"
            " minor tick num=4, xlabel={Time/s}, ylabel={Distance/m},"
            " xtick={0,1,2,3,4,5,6,7,8,9,10,11}, xticklabels={0,1,2,3,4,5,6,7,8,9,10,{}},"
            " ytick={0,5,10,15,20,25,30,35,40,45},"
            " yticklabels={0,5,10,15,20,25,30,35,40,{}}")
    + "}")))

page("fg-m1b", 14, at_top(1116, (
    r"\ibfigure{Finding two limits for the gradient of a graph in an experiment}{%" "\n"
    + graph(589, 662, "xmin=0,xmax=8,ymin=0,ymax=90, xtick distance=1, ytick distance=10,"
            " minor tick num=9, ibylabel=62, xlabel={Length/cm}, ylabel={Force/N}")
    + "}")))

# ---------------------------------------------------------------- M2
page("fg-m2", 12, at_top(1305, (
    r"\ibfigure[mode=M2]{Using a sheet to calculate several values in one experiment}{%" "\n"
    + ph(1257, 377) + "}\n" r"\noindent Text after.\par")))

page("fg-m2p", 119, at_top(1046, (
    r"\ibfigurepair[shift=2,offset=613]{A short description of the first picture}{%" "\n"
    + ph(579, 435) + "}{A longer description of the second picture that has to wrap}{%\n"
    + ph(637, 435) + "}")))

page("fg-m2c", 114, at_top(185, (
    r"\ibfigurepair[span=column]{A typical graph of one quantity against another one}{%"
    "\n" + ph(503, 488) + "}{A second typical graph of a quantity for an object that"
    " changes slowly}{%\n" + ph(446, 488) + "}")))

# ---------------------------------------------------------------- M3: neo baseline
page("fg-m3", 15, at(630, (
    r"\noindent Text beside the margin figure.\par" "\n"
    r"\ibfigure[mode=M3,before=-30]{Forces drawn as short arrows}{%" "\n"
    + ph(227, 591, 6.5) + "}")))

# ---------------------------------------------------------------- M4
page("fg-m4", 109, at_top(180, (
    r"\begin{ibfigureside}[mode=M4,drop=-16]{This picture taken with a camera, with a"
    r" description long enough to wrap over several lines under it}{" + ph(438, 320) + "}\n"
    r"\noindent " + "Narrow column text that fills the line beside the figure. " * 5
    + "\\par\n\\end{ibfigureside}")))

# ---------------------------------------------------------------- M5
page("fg-m5a", 16, at_top(1030, (
    r"\begin{ibfigureside}[drop=13]{Short}{" + ph(448, 252) + "}\n"
    r"\noindent " + "Text that wraps to the left of the figure on the right side. " * 7
    + "\\par\n\\end{ibfigureside}")))

page("fg-m5b", 17, at_top(1041, (
    r"\begin{ibfigureside}[drop=13]{Resolving a vector into two parts at right angles}{"
    + ph(437, 248) + "}\n"
    r"\noindent " + "Text that wraps to the left of the figure on the right side. " * 7
    + "\\par\n\\end{ibfigureside}")))

# ---------------------------------------------------------------- M6
page("fg-m6", 18, at_top(181, (
    "\\begin{ibExample}\n"
    r"A question about the figure beside it." "\n"
    r"\begin{ibfigureside}[mode=M6,drop=12]{{}}{" + ph(483, 168.5) + "}\n"
    r"Short text beside the figure, a few lines long, wrapping on the left." "\n"
    r"\end{ibfigureside}" "\n\\end{ibExample}")))


def main():
    for name, tex in PAGES.items():
        (OUT / (name + ".tex")).write_text(tex, encoding="utf-8")
    print("da sinh", len(PAGES), "trang")


if __name__ == "__main__":
    main()

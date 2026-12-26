"""Sinh trang thu Giai doan 8 (cac khoi mo trang).

Chu than va chu cua y/idea la CHU GIA (ngat dong cuong buc, so dong lay tu trang
goc). Rieng ten ba trang mo ("Contents", "Introduction", ten chuong 1) dung dung
de hieu chuan va so be rong tieu de.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "pages"
NL = "\\newline\n"


def lines(n, text):
    return NL.join([text] * n)


def doc(body, opts="", folio=1, roman=False):
    t = ["% Sinh tu tests/gen_openers.py -- khong sua tay",
         "\\documentclass%s{ib-physics}" % ("[%s]" % opts if opts else ""),
         "\\begin{document}"]
    if roman:
        t.append("\\pagenumbering{roman}")
    t += ["\\setcounter{page}{%d}" % folio, body, "\\end{document}", ""]
    return "\n".join(t)


CHAPTER = "\n".join([
    r"\ibchapter{Measurements and uncertainties}",
    r"\begin{ibessential}",
    r"\item " + lines(3, "Short dummy idea line for the test page"),
    r"\item " + lines(3, "Short dummy idea line for the test page"),
    r"\item " + lines(2, "Short dummy idea line for the test page"),
    r"\end{ibessential}",
    r"\ibsection{Dummy section title here}{dummy idea" + NL
    + "Second line of the dummy idea text" + NL + "Third line of the dummy idea text}",
    r"\ibHtwo{Dummy second level heading}",
    r"\noindent " + lines(4, "Dummy body text under the heading.") + r"\par",
])

PAGES = {
    "op-ch1": doc(CHAPTER, folio=1),
    "op-iv": doc("\\ibfmtitle{Contents}\n\\null", folio=4, roman=True),
    "op-vii": doc("\\ibfmtitle{Introduction}\n"
                  "\\noindent " + lines(3, "Dummy opening paragraph line.") + "\\par\n"
                  + "Second dummy paragraph with an indent.\\par", folio=7, roman=True),
}


def main():
    for name, tex in PAGES.items():
        (OUT / (name + ".tex")).write_text(tex, encoding="utf-8")
    # ban opener-parity=grid cua trang kiem hanh vi, sinh tu cung mot nguon
    beh = (OUT / "behopen.tex").read_text(encoding="utf-8")
    plain = "\\documentclass{ib-physics}"
    assert plain in beh
    (OUT / "behopengrid.tex").write_text(
        beh.replace(plain, "\\documentclass[opener-parity=grid]{ib-physics}"),
        encoding="utf-8")
    print("da sinh", len(PAGES), "trang")


if __name__ == "__main__":
    main()

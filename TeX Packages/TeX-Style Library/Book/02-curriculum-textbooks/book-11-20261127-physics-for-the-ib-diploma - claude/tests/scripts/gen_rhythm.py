"""Sinh trang thu Giai doan 3 tu structure.py. Chu la CHU GIA; ngat dong cuong buc
de moi khoi co dung so dong cua trang goc. Doan dau sau mot vat the cua giai doan
khac duoc neo tuyet doi tai baseline cua trang goc.
"""
import pathlib

from structure import PAGES, VALIDATION

OUT = pathlib.Path(__file__).resolve().parent / "pages"
WORDS = ["Hold the line and measure here", "Mind the edge of each block",
         "Keep the same rhythm below", "Note how the lines are spaced"]
NL = "\\newline\n"


def sentence(i):
    return WORDS[i % len(WORDS)] + "."


def block_tex(block, first):
    kind = block[0]
    if kind == "P":
        # Chi doan DAU CUA DOAN NEO duoc ep \noindent. Doan "khong thut" sau tieu de
        # hay danh sach KHONG ep: bo thut la hanh vi cua class va phai duoc kiem.
        head = "\\noindent " if first and not block[2] else ""
        return head + NL.join(sentence(i) for i in range(block[1])) + "\\par\n"
    if kind == "L":
        items = "".join("\\item %s\n" % "\\newline ".join(sentence(i + j) for j in range(n))
                        for i, n in enumerate(block[1]))
        return "\\begin{ibbullets}\n%s\\end{ibbullets}\n" % items
    if kind in ("H2", "H3", "H4"):
        name = {"H2": "ibHtwo", "H3": "ibHthree", "H4": "ibHfour"}[kind]
        return "\\%s{Heading of this level}\n" % name
    if kind == "SEC":
        idea = "\\newline ".join(["a short idea that follows the title"] +
                                 [sentence(i) for i in range(block[1] - 1)])
        return "\\ibsection[0pt]{Section title}{%s}\n" % idea
    raise ValueError(kind)


# khoang class tu cong TRUOC dong dau cua doan neo, theo loai khoi
BEFORE = {"P": "0pt", "SEC": "0pt", "L": "\\ibListSkip", "H2": "\\ibPreHtwo",
          "H3": "\\ibPreHthree", "H4": "\\ibPreHfour"}


def segments(blocks):
    segs = []
    for b in blocks:
        if b[0] == "AT":
            segs.append((b[1], []))
        else:
            segs[-1][1].append(b)
    return segs


def main():
    for name, (_, folio, blocks) in {**PAGES, **VALIDATION}.items():
        t = ["% Sinh tu tests/gen_rhythm.py -- khong sua tay",
             "\\documentclass{ib-physics}", "\\input{rhythm-body}", "\\begin{document}"]
        if name in ("vii", "viii"):
            t.append("\\pagenumbering{roman}")
        t.append("\\setcounter{page}{%d}\\thispagestyle{empty}" % folio)
        if name not in ("vii", "viii"):
            ch = 3 if folio > 100 else 1
            t.append("\\ibSetChapterColors{%d}\\setcounter{chapter}{%d}" % (ch, ch))
        for y, segs in segments(blocks):
            body = "".join(block_tex(b, k == 0) for k, b in enumerate(segs))
            t.append("\\ibAtBaseline{%d}{%s}{%%\n%s}" % (y, BEFORE[segs[0][0]], body))
        t += ["\\null", "\\end{document}", ""]
        (OUT / ("rh-%s.tex" % name)).write_text("\n".join(t), encoding="utf-8")
    print("da sinh", len(PAGES) + len(VALIDATION), "trang")


if __name__ == "__main__":
    main()

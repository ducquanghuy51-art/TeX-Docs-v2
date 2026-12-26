"""Sinh trang thu phan cuoi sach (Giai doan 11): cau truc trang 548, 561, 565,
577, 581, 583.

KHONG chua noi dung sach. Tung cot duoc mo ta bang CAU TRUC (loai muc va so
dong cua moi muc) lay tu anh goc; khoang cach la ket qua cua class. Chi cac
tieu de chung (ten phan, "Paper 1", "Standard level", ...) dung dung.
Rieng cot cua trang Index: loai dong (muc chinh, muc con, dong noi, chu cai)
doc tu thut le tren anh goc.
"""
import pathlib

from col_measure import column_lines
from compare import reference

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "pages"
NL = "\\newline\n"
W = "word"


def txt(n, s="dummy answer text"):
    return NL.join([s] * n)


def a(num, part, n=1):
    return "\\ans{%s}{%s}{%s}" % (num, part, txt(n))


def ai(num, part, sub, n=1):
    return "\\ansi{%s}{%s}{%s}{%s}" % (num, part, sub, txt(n))


def two(num, p, q, tab=200):
    return "\\anstwo[%d]{%s}{%s}{value}{%s}{value}" % (tab, num, p, q)


def keys(n):
    return "\\ibkeygrid{%s}" % ",".join("ABCD"[i % 4] for i in range(n))


def doc(body, folio, heads=None, extra=""):
    t = ["% Sinh tu tests/gen_back.py -- khong sua tay",
         "\\documentclass{ib-physics}", extra, "\\begin{document}",
         "\\setcounter{page}{%d}" % folio]
    if heads:
        t.append("\\ibBackMatterHeads{%s}{%s}" % heads)
    return "\n".join(t + body + ["\\end{document}", ""])


def p561():
    c1 = ["\\ibanschapter{1}{Dummy chapter name" + NL + "second line}", "\\ibpaper{1}",
          keys(10), "\\ibanschapter{2}{Dummy name}", "\\ibpaper{1}", keys(19),
          "\\ibpaper{2}",
          a(1, "a", 3), ai("", "b", "i"), ai("", "c", "i"), ai("", "", "ii"),
          a("", "d", 5), a(2, "a"), a("", "b", 4), ai("", "a", "i"),
          ai("", "", "ii", 8), ai("", "", "iii", 4), a("", "b"), ai("", "c", "i"),
          ai("", "", "ii")]
    c2 = [ai("", "", "iii", 3), a(4, "a", 3), a("", "b"),
          "\\ibanschapter{3}{Dummy name}", "\\ibpaper{1}", keys(10),
          "\\ibpaper{2}", a(1, "a"), a("", "b", 3), ai("", "a", "i", 4),
          ai("", "", "ii"), ai("", "b", "i"), ai("", "", "ii", 4), a(3, "a"),
          a("", "b"), a("", "c", 2),
          "\\ibanschapter{4}{Dummy}", "\\ibpaper{1}", keys(13), "\\ibpaper{2}",
          ai(1, "a", "i"), ai("", "", "ii", 2), ai("", "b", "i")]
    body = ["\\ibbackmattertitle[scale=1.028]{Answers to examination\\\\questions in Chapters 1 to 12}",
            "\\begin{ibBackColumns}{2}"] + c1 + ["\\columnbreak"] + c2 \
        + ["\\end{ibBackColumns}"]
    return doc(body, 561)


def p548():
    c1 = ["\\ibanschapter{1}{Dummy chapter" + NL + "name}",
          two(1, "a", "c", 165), two("", "b", "d", 165), two(2, "a", "c", 165),
          two("", "b", "d", 165), a(3, "a"), a("", "b"), a("", "c"), a(4, "a", 2),
          a("", "b", 2), a("", "c", 2), two(5, "a", "b", 210), two(6, "a", "c", 210),
          two("", "b", "d", 210), a(7, ""),
          "\\ibanschapter{2}{Dummy}", a(1, "a", 4), a("", "b"), a("", "c"), a("", "d"),
          a(2, "c", 2), a(4, "", 5), a(5, "a, c", 7), a("", "b", 2), a("", "d"),
          a("", "e", 2), a(6, "a", 2)]
    body = ["\\ibbackmattertitle[scale=1.028]{Answers to self-assessment questions in\\\\"
            "Chapters 1 to 12}", "\\begin{ibBackColumns}{3}"] + c1 \
        + ["\\end{ibBackColumns}"]
    return doc(body, 548)


def block(n):
    """Khoi phan so xep chong: chi giu SO DONG, khong dung cong thuc. Cac phep do
    trong khoi nay duoc danh dau KHONG SO trong compare_back."""
    return "\\ansline[C]{%s}" % txt(n, "formula")


def ch(num, *lines):
    return "\\ibanschapter{%s}{%s}" % (num, NL.join(lines))


def kg(n, per=5):
    return "\\ibkeygrid[per=%d]{%s}" % (per, ",".join("ABCD"[i % 4] for i in range(n)))


P1, P2 = "\\ibpaper{1}", "\\ibpaper{2}"


def answers(folio, ncols, columns, heads):
    body = ["\\begin{ibBackColumns}{%d}" % ncols]
    for i, c in enumerate(columns):
        body += (["\\columnbreak"] if i else []) + c
    return doc(body + ["\\end{ibBackColumns}"], folio, heads)


def p551():
    c1 = [ch(3, "Dummy chapter"), two(1, "a", "b", 245), two(2, "a", "b", 245),
          a(3, "a", 6), a("", "b", 3), ai("", "a", "i", 3), ai("", "", "ii", 2),
          a("", "b", 2), a("", "c", 4), a(5, "", 7)] \
        + [a(n, "") for n in range(6, 16)] \
        + [a(16, "a"), a("", "b", 2), a("", "c", 2), a("", "d"), a("", "e", 2),
           a("", "f", 5), a(17, ""), a(18, "a")]
    c2 = [a("", "b", 4)] + [a(n, "") for n in range(19, 23)] \
        + [a(23, "a"), a("", "b"), a("", "c", 3), a(24, "a"), a("", "b", 3),
           a("", "c", 3), a(25, "a"), a("", "b"), a("", "c", 3), a(26, "a"),
           a("", "b", 5), a("", "c", 2), a(27, ""), a(28, ""), a(29, ""),
           a(30, "", 3), ai(31, "a", "i"), a("", "b", 4), a(32, "a", 6),
           a("", "b"), a("", "c", 2), a("", "d", 2), a(33, ""), a(34, ""), a(35, "")]
    c3 = [a(36, "a"), a("", "b"), a("", "c", 2), a(37, "", 2), a(38, "a", 7),
          a("", "b", 2), a(39, "a"), a("", "b"), a("", "c"), two(40, "a", "b", 188),
          a(41, "a"), a("", "b"), a("", "c"), a("", "d"), a(42, "a"), a("", "b"),
          a(43, "a"), a("", "b"), a("", "c"), a(44, "a"), a("", "b"), a("", "c")] \
        + [a(n, "") for n in range(45, 49)] \
        + [two(49, "a", "b", 251), a(50, ""), a(51, "a"), a("", "b", 2), a(52, "a"),
           a("", "b", 4), a("", "c", 3), a(53, ""), a(54, ""), a(55, ""),
           a(56, "", 6)]
    return answers(551, 3, [c1, c2, c3],
                   ("Answers", "Answers to self-assessment questions in Chapters 1 to 12"))


def p562():
    c1 = [ai("", "", "ii", 5), "\\ans{2}{a}{\\ansdot %s}" % txt(3)]
    c1 += ["\\ansbullet{%s}" % txt(3), ai("", "c", "i", 3), ai("", "", "ii"),
           a(3, "a", 3), a("", "b"), ch(5, "Dummy chapter name"), P1, kg(15), P2,
           a(1, "a", 5), a("", "b", 3), block(2), ai("", "", "ii"), a("", "b", 4),
           a(3, "a", 3), a("", "b"), a(4, "a"), a("", "b", 2),
           ch(6, "Dummy chapter name"), P1, kg(7, 7)]
    c2 = [P2, block(3), ai("", "", "ii"), a(2, "a"), a("", "b"), a("", "c", 2),
          ch(7, "Dummy chapter", "name here"), P1, kg(13), P2, ai(1, "a", "i", 7),
          ai("", "", "ii", 3), ai("", "b", "i"), ai("", "", "ii", 3),
          ai("", "", "iii"), ai("", "", "iv", 2), ai(2, "a", "i"),
          ai("", "", "ii"), block(3), ai("", "b", "i", 2), ai("", "", "ii"),
          block(3), ai("", "", "iii", 5), ai("", "c", "i", 2), ai("", "", "ii", 2)]
    return answers(562, 2, [c1, c2], ("Answers", "Answers"))


def p563():
    c1 = [ch(8, "Dummy chapter"), P1, kg(10), P2, a(1, "a"), a("", "b", 2),
          a("", "c", 2), a("", "d", 2), ai(2, "a", "i"), ai("", "", "ii", 4),
          block(7), ai("", "d", "i"), a("", "e"), ch(9, "Dummy chapter"), P1,
          kg(12), P2, a(1, "a", 2), a("", "b", 3), ai("", "c", "i"),
          ai("", "", "ii", 2), a(2, "a"), a("", "b", 3), a("", "c"), a(3, "a", 6)]
    c2 = ["\\ansline{%s}" % txt(2), a("", "b", 3), a("", "c", 4), a("", "d", 2),
          a(4, "a", 2), ai("", "b", "i"), ch(10, "Dummy name"), P1, kg(8, 4), P2,
          a(1, "a", 2), a("", "b"), a("", "c"), ai(2, "a", "i", 2),
          ai("", "", "ii", 2), a("", "b"), a(3, "a", 4),
          # ban goc go nham: chu cua y dat o cot SO cau
          a("b", ""), a("c", ""), a("d", ""),
          ch(11, "Dummy chapter name"), P1, kg(13, 7), P2, a(1, "a", 5),
          a("", "b", 2)]
    return answers(563, 2, [c1, c2],
                   ("Answers", "Answers to examination questions in Chapters 1 to 12"))


def gl(n):
    return "\\gl{Dummy term}{" + txt(n, "means a dummy thing") + "}"


def glossary_structure(pdf, parity, col, y0):
    """Cac muc cua mot cot glossary, doc tu anh goc: ('letter', ten) hoac
    ('entry', so dong). Dong sat goc cot mo muc moi; dong thut la dong noi."""
    src = reference(pdf)
    out = []
    for b, x0, x1 in column_lines(src, parity, 2, col, y0):
        if x1 - x0 < 30 and x0 < 8:
            out.append(["letter", 1])
        elif x0 <= 10:
            out.append(["entry", 1])
        elif out and out[-1][0] == "entry":
            out[-1][1] += 1
        else:
            out.append(["cont", 1])
    return out


def glossary_column(pdf, parity, col, y0, letters, skip=0):
    body = []
    for kind, n in glossary_structure(pdf, parity, col, y0)[skip:]:
        if kind == "letter":
            body.append("\\ibglletter{%s}" % next(letters))
        else:
            body.append(gl(n))
    return body


NOTE = "\\ibglnote{" + NL.join(["A dummy note about this list of terms"] * 3) + "}"


def p565():
    letters = iter("ABCDEFG")
    body = ["\\ibbackmattertitle[level=Standard level]{Glossary}",
            "\\begin{ibBackColumns}{2}", NOTE] \
        + glossary_column(574, 1, 0, 460, letters) + ["\\columnbreak"] \
        + glossary_column(574, 1, 1, 330, letters) + ["\\end{ibBackColumns}"]
    return doc(body, 565, ("Glossary", "Glossary"))


# trang 577: sang trang cho cap do moi, co header
def p577():
    letters = iter("ABCDEFG")
    body = ["\\begin{ibBackColumns}{2}", "\\ibgllevel{Higher level}", NOTE] \
        + glossary_column(586, 1, 0, 370, letters) + ["\\columnbreak"] \
        + glossary_column(586, 1, 1, 180, letters) + ["\\end{ibBackColumns}"]
    return doc(body, 577, ("Glossary", "Glossary"))


# Cac trang Glossary con lai: KHONG hieu chinh rieng trang nao (kiem doc lap).
GL_MORE = [*range(566, 577), 578, 579, 580]
# chu cai dau muc cua tung trang, doc bang mat. Phai dung chu that vi hinh chu
# (duoi cua Q) doi diem day ma ham do coi la baseline
GL_LETTERS = {566: "C", 567: "DE", 568: "F", 569: "GHI", 570: "JKLM", 571: "NOP",
              572: "", 573: "QR", 574: "S", 575: "T", 576: "UVWZ",
              578: "FGHIJLM", 579: "NOPQ", 580: "STUWXY"}


def glossary_page(folio):
    r"""Ca trang hai cot. Muc vat qua cot duoc viet LIEN voi \columnbreak o giua
    (class phai tu giu thut treo). Dong noi tu trang truoc dung \ibglsub."""
    pdf, par = folio + 9, folio % 2
    items, brk = [], None
    for col in range(2):
        for k, (kind, n) in enumerate(glossary_structure(pdf, par, col, 150)):
            if kind == "cont":
                if items and items[-1][0] == "entry" and col and k == 0 and brk is None:
                    brk = len(items) - 1
                    items[-1] = ["split", items[-1][1], 0]
                    items[-1][2] += n
                elif items and items[-1][0] == "split" and items[-1][2] and col:
                    items[-1][2] += n
                elif items and items[-1][0] == "sub":
                    items[-1][1] += n
                else:
                    items.append(["sub", n])
            else:
                if col and k == 0:
                    items.append(["colbreak", 0])
                items.append([kind, n])
    found = sum(it[0] == "letter" for it in items)
    assert found == len(GL_LETTERS[folio]), (folio, found, GL_LETTERS[folio])
    letters = iter(GL_LETTERS[folio])
    body = ["\\begin{ibBackColumns}{2}"]
    for it in items:
        if it[0] == "entry":
            body.append(gl(it[1]))
        elif it[0] == "letter":
            body.append("\\ibglletter{%s}" % next(letters))
        elif it[0] == "sub":
            body.append("\\ibglsub{%s}" % txt(it[1], "dummy continued line"))
        elif it[0] == "colbreak":
            body.append("\\columnbreak")
        else:
            head = txt(it[1], "means a dummy thing")
            tail = txt(it[2], "means a dummy thing")
            body.append("\\gl{Dummy term}{%s\\columnbreak\\newline\n%s}" % (head, tail))
    return doc(body + ["\\end{ibBackColumns}"], folio, ("Glossary", "Glossary"))


def index_structure(pdf=592, parity=1, y0=270):
    """Loai tung dong cua 3 cot mot trang Index, doc tu anh goc:
    'letter' | 0 (muc chinh) | 1 (muc con) | 'cont' (dong noi)."""
    src = reference(pdf)
    cols = []
    for c in range(3):
        kinds = []
        for b, x0, x1 in column_lines(src, parity, 3, c, y0):
            if x1 - x0 < 30 and x0 < 8:
                kinds.append("letter")
            elif x0 > 40:
                kinds.append("cont")
            else:
                kinds.append(1 if x0 > 12 else 0)
        cols.append(kinds)
    return cols


def index_body(structure, letters):
    body = ["\\ibindexstyle"]
    for c, kinds in enumerate(structure):
        if c:
            body.append("\\columnbreak\\ibindexstyle")
        i = 0
        while i < len(kinds):
            k = kinds[i]
            if k == "letter":
                body.append("\\ibixletter{%s}" % next(letters))
                i += 1
                continue
            extra = 0
            while i + 1 + extra < len(kinds) and kinds[i + 1 + extra] == "cont":
                extra += 1
            cmd = "\\ibixsub" if k == 1 else "\\ibix"
            term = "dummy entry" + NL.join([""] + ["next part"] * extra) if extra \
                else "dummy entry"
            body.append("%s{%s}{12, 34}" % (cmd, term))
            i += 1 + extra
    return body


def p583():
    # first=75: khoang tieu de 1 dong -> dau cot, hieu chuan tren trang nay
    body = ["\\ibbackmattertitle{Index}", "\\begin{ibBackColumns}[top=196,first=75]{3}"] \
        + index_body(index_structure(), iter("ABCDEFGH"))
    return doc(body + ["\\end{ibBackColumns}"], 583, ("Index", "Index"))


# trang tiep theo (chan): KHONG hieu chuan rieng, kiem dinh cot doc lap
def p584():
    body = ["\\begin{ibBackColumns}[top=196]{3}"] \
        + index_body(index_structure(593, 0, 150), iter("CDEFGHIJ"))
    return doc(body + ["\\end{ibBackColumns}"], 584, ("Index", "Index"))


def p581():
    # 49 dong chay lien duoi tieu de phu. Trang thu ep moi muc mot dong bang cach
    # dinh nghia lai dau ngan; trong tai lieu that cac muc chay lien
    lines = ["\\ibcreditentry{%d}{l}{Dummy source of a picture used in the book}"
             % (i + 1) for i in range(50)]
    body = ["\\ibbackmattertitle[origin=text]{Acknowledgements}",
            "\\renewcommand\\ibcreditsep{;\\newline}",
            "\\ibbmsub{Photo credits}", "\\begin{ibcredits}"] + lines \
        + ["\\end{ibcredits}"]
    return doc(body, 581)


def p582():
    # trang tiep theo cua phan ghi nguon: KHONG chen khoang tay nao
    def par(n):
        return ["\\begin{ibackpar}", txt(n, "dummy credit text of this paragraph"),
                "\\end{ibackpar}"]
    body = par(32) + par(1) + par(5) \
        + ["\\ibbmsub{Artwork credits}"] + par(1) \
        + ["\\ibbmsub{Examination questions}"] + par(2)
    return doc(body, 582, ("Acknowledgements", "Acknowledgements"))


def p585():
    body = ["\\begin{ibBackColumns}[top=196]{3}"] \
        + index_body(index_structure(594, 1, 150), iter("F"))
    return doc(body + ["\\end{ibBackColumns}"], 585, ("Index", "Index"))


# ---------------------------------------------------------------- hanh vi
SWEEP = ("chapter", "paper", "glletter", "ixletter", "sub")
SWEEP_N = range(46, 68)            # so dong dem trong cot 1 (suc chua ~60)


def fill_lines(n, word="filler"):
    return (word + "\\newline ") * (n - 1) + word


def sweep_doc(kind):
    """Moi truong hop mot trang moi: n dong dem, roi tieu de HDkk va dong theo
    sau ENkk. Hai dong phai nam CUNG MOT COT."""
    t = []
    for k, n in enumerate(SWEEP_N):
        tag, ent = "HD%02d" % k, "EN%02d" % k
        if kind == "chapter":
            t += ["\\begin{ibBackColumns}{3}", "\\ans{}{}{%s}" % fill_lines(n),
                  "\\ibanschapter{2}{%s}" % tag, "\\ans{1}{a}{%s}" % ent]
        elif kind == "paper":
            t += ["\\begin{ibBackColumns}{3}", "\\ans{}{}{%s}" % fill_lines(n),
                  "\\ibpaper{%s}" % tag, "\\ibkeygrid{%s,B,C}" % ent]
        elif kind == "glletter":
            t += ["\\begin{ibBackColumns}{2}", "\\gl{x}{%s}" % fill_lines(n),
                  "\\ibglletter{%s}" % tag, "\\gl{%s}{meaning}" % ent]
        elif kind == "ixletter":
            t += ["\\begin{ibBackColumns}{3}", "\\ibindexstyle",
                  "\\ibix{%s}{1}" % fill_lines(n),
                  "\\ibixletter{%s}" % tag, "\\ibix{%s}{2}" % ent]
        else:
            t += ["\\begin{ibBackColumns}{2}", "\\gl{x}{%s}" % fill_lines(n),
                  "\\ibbmsub{%s}" % tag, "\\begin{ibackpar}%s\\end{ibackpar}" % ent]
        t.append("\\end{ibBackColumns}")
    return doc(t, 1, ("Verso name", "Recto name"))


def beh_doc():
    """Mot phan dap an dai qua nhieu trang, roi tro lai chu thuong."""
    body = ["\\ibBackMatterHeads{Answers}{Long answer part}",
            "\\ibbackmattertitle{Dummy long\\\\answer part}",
            "\\begin{ibBackColumns}{3}", "\\ibanschapter{1}{A long chapter name that"
            " has to wrap inside its column}", "\\ibpaper{1}",
            "\\ibkeygrid[per=4,start=7]{A,B,C,D,A,B,C,D,A,B}", "\\ibpaper{2}"]
    for i in range(1, 161):
        body.append("\\ans{%d}{a}{MARK%03d answer text that is long enough to need a"
                    " second line in a narrow column}" % (i, i))
    body += ["\\anstwo{200}{a}{TWOA}{c}{TWOC}", "\\ans{201}{a, c}{RUNIN label text"
             " that continues on to a second line of this answer}",
             "\\ansbullet{BULLET point}", "\\end{ibBackColumns}",
             "\\ibbackmattertitle[origin=text]{Dummy credits}", "\\ibbmsub{Photo list}",
             "\\begin{ibcredits}", "\\ibcreditentry{4}{l}{First source}",
             "\\ibcreditalso{r}{Second source}", "\\ibcreditentry{8}{}{Third source}",
             "\\end{ibcredits}", "\\clearpage", "\\ibChapterHeads{1}{Back to a chapter}",
             "BODYAFTER normal text after the back matter.\\par"]
    return doc(body, 11)



PAGES = {"bm-548": p548, "bm-561": p561, "bm-565": p565, "bm-577": p577,
         "bm-581": p581, "bm-583": p583,
         "bm-582": p582, "bm-584": p584, "bm-585": p585,
         "bm-551": p551, "bm-562": p562, "bm-563": p563}


def main():
    for name, fn in PAGES.items():
        (OUT / (name + ".tex")).write_text(fn(), encoding="utf-8")
    (OUT / "behback.tex").write_text(beh_doc(), encoding="utf-8")
    for kind in SWEEP:
        (OUT / ("behbk-%s.tex" % kind)).write_text(sweep_doc(kind), encoding="utf-8")
    for folio in GL_MORE:
        (OUT / ("bm-g%d.tex" % folio)).write_text(glossary_page(folio), encoding="utf-8")
    print("da sinh", len(PAGES) + len(GL_MORE), "trang")


if __name__ == "__main__":
    main()

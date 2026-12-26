"""Sinh trang thu cau hoi thi (Giai doan 10) mo phong CAU TRUC trang 19, 20.

De bai, phuong an va so lieu la CHU GIA (cau hoi goc thuoc ban quyen IB). So dong
moi cau, vi tri do thi, bang va dong ghi nguon lay tu trang goc. Hai tieu de
chung ("Examination questions", "Paper 1 ...") va "(c) IB Organization" dung dung
de so be rong. Hai trang nam trong MOT tai lieu: trang 20 la phan noi tiep that.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "pages"

STEM = "Which dummy statement about the test page is the correct one here?"
NL = "\\newline\n"


def q(nstem, opts=("dummy option text",) * 4, extra=""):
    stem = NL.join([STEM] * nstem)
    body = "\\item %s\n" % stem
    if extra:
        body += extra
    if opts:
        body += "\\begin{ibopts}\n" + "".join("\\item %s\n" % o for o in opts) \
            + "\\end{ibopts}\n"
    return body


GRAPH = r"""\ibexamfigure{%
\begin{tikzpicture}\begin{axis}[ibplot exam, xmin=0, xmax=5, ymin=0, ymax=50,
  xtick={0,1,2,3,4,5}, xticklabels={0,1.0,2.0,3.0,4.0,5.0}, ytick={0,10,...,50},
  xlabel={Mass/kg}, ylabel={Weight/N}]
\iberrorcross{1}{12}{0.1}{1}\iberrorcross{3}{33}{0.1}{1}
\end{axis}\end{tikzpicture}}
\noindent Dummy text that follows the graph and leads to the options:\par
"""

# dau cong tru kieu chu (nhu ban goc); $\pm$ cua font toan nam thap hon \2 px
TABLE = r"""\ibexamtable{%
\begin{ibtable}[dense=exam]{A{157}E{337}E{281}}{%
 & \ibhshift{-60}Absolute dummy value & \ibhshift{-69}Percentage dummy value}
A & \textpm\ 0.02 A & \textpm\ 1\% \\
B & \textpm\ 0.01 A & \textpm\ 0.5\% \\
C & \textpm\ 0.02 A & \textpm\ 0.01\% \\
D & \textpm\ 0.01 A & \textpm\ 0.005\% \\
\end{ibtable}}
\ibcredit{IB Organization}
"""


def exam_doc():
    t = ["% Sinh tu tests/gen_exam.py -- khong sua tay",
         r"\documentclass{ib-physics}", r"\begin{document}",
         r"\ibChapterHeads{1}{Dummy chapter title}\setcounter{chapter}{1}",
         # trang dung truoc: nhu trong sach that, dau chuong nam o trang truoc
         r"\setcounter{page}{18}\null",
         r"\begin{ibExamSection}",
         r"\ibexampaper{Paper 1 IB questions and IB style questions}",
         r"\begin{ibexam}",
         q(2), q(1), q(1),
         "\\item " + NL.join([STEM] * 2) + "\n" + GRAPH
         + "\\begin{ibopts}\n" + "\\item dummy option text\n" * 4 + "\\end{ibopts}\n",
         q(1), q(2),
         r"\newpage",
         q(1),
         # NGOAI LE NGUON (VR-40e): Q7 -> Q8 tren trang 20 chi 44 px, moi cho khac
         # 46.8; dat tay trong trang thu de phan con lai so duoc
         r"\ibexamadjust{-2.8}",
         "\\item " + NL.join([STEM] * 2) + "\n" + TABLE,
         q(1, opts=(r"10\textsuperscript{3} kg", r"10\textsuperscript{5} kg",
                    r"10\textsuperscript{7} kg", r"10\textsuperscript{9} kg")),
         q(1, opts=(r"\unit{\kilogram\metre\per\second}",
                    r"\unit{\kilogram\metre\squared\per\second}",
                    r"\unit{\kilogram\metre\per\second\squared}",
                    r"\unit{\kilogram\metre\squared\second\squared}"))
         + "\\ibcredit{IB Organization}\n",
         r"\end{ibexam}", r"\end{ibExamSection}", r"\end{document}", ""]
    return "\n".join(t)


def beh_doc():
    """Cuon thu: moi cau co the QxxS (de) ... QxxE (cuoi) de kiem khong bi tach trang."""
    def tag(k, kind, extra=""):
        opts = "".join("\\item option %d\n" % i for i in range(1, 4))
        head = "\\item QS%02d stem line.\n" % k
        if kind == "paras":          # de nhieu DOAN
            body = "".join("\\par Extra paragraph %d of this question.\n" % i
                           for i in range(1, 5))
        elif kind == "graph":
            body = ("\\ibexamfigure{\\ibPlaceholder{360}{330}}\n"
                    "\\noindent Text after the figure.\\par\n")
        elif kind == "table":
            body = ("\\ibexamtable{\\begin{ibtable}[dense=exam]{A{157}E{337}E{281}}"
                    "{ & Head one & Head two}\n"
                    "A & 1 & 2 \\\\\nB & 3 & 4 \\\\\n\\end{ibtable}}\n"
                    "\\ibcredit{Dummy Source}\n")
            return head + body.replace("\\ibcredit{Dummy Source}\n",
                                       "\\ibcredit{QE%02d Source}\n" % k)
        else:
            body = "Second stem line\\newline and a third one.\n"
        return (head + body + "\\begin{ibopts}\n" + opts
                + "\\item QE%02d last option\n\\end{ibopts}\n" % k)

    kinds = ["plain", "plain", "paras", "plain", "graph", "plain", "paras", "table",
             "plain", "paras", "graph", "table", "plain", "paras", "plain", "table",
             "paras", "graph", "plain", "paras", "plain", "table", "paras", "plain"]
    t = ["% Sinh tu tests/gen_exam.py -- khong sua tay",
         r"\documentclass{ib-physics}", r"\begin{document}",
         r"\chapter{First dummy chapter}", r"Body of the chapter.\par",
         r"\begin{ibExamSection}", r"\ibexampaper{Paper one}", r"\begin{ibexam}"]
    t += [tag(i + 1, k) for i, k in enumerate(kinds[:12])]
    t += [r"\end{ibexam}", r"\ibexampaper{Paper two}", r"\begin{ibexam}"]
    t += [tag(i + 13, k) for i, k in enumerate(kinds[12:])]
    t += [r"\item\label{exq:last} QS25 the very last one.",
          r"\end{ibexam}", r"\end{ibExamSection}",
          r"\chapter{Second dummy chapter}", r"Body after the exam section, "
          r"with enough words to start at the normal column edge.\par",
          r"REFS \ref{exq:last} ENDREFS\par",
          r"\begin{ibExamSection}[Second selection]", r"\begin{ibexam}",
          r"\item QS99 numbering restarts here.", r"\end{ibexam}",
          r"\end{ibExamSection}", r"\end{document}", ""]
    return "\n".join(t)


SWEEP_KINDS = ("plain", "paras", "graph", "table")
SWEEP_LINES = range(28, 52)


def sweep_doc():
    """Quet mot cau qua moi vi tri quanh day trang, bon kieu cau. Cau thu k co
    the QSkkk o dau va QEkkk o cuoi. Cuoi cung: mot cau dai co \\ibexambreak."""
    def question(kind, k):
        opts = "".join("\\item option %d\n" % i for i in range(1, 4))
        head = "\\item QS%03d stem line.\n" % k
        if kind == "paras":
            body = "".join("\\par Extra paragraph %d.\n" % i for i in range(1, 6))
        elif kind == "graph":
            body = ("\\ibexamfigure{\\ibPlaceholder{360}{330}}\n"
                    "\\noindent Text after the figure.\\par\n")
        elif kind == "table":
            return (head + "\\ibexamtable{\\begin{ibtable}[dense=exam]"
                    "{A{157}E{337}E{281}}{ & Head one & Head two}\nA & 1 & 2 \\\\\n"
                    "B & 3 & 4 \\\\\n\\end{ibtable}}\n\\ibcredit{QE%03d Source}\n" % k)
        else:
            body = "Second stem line\\newline and a third.\n"
        return (head + body + "\\begin{ibopts}\n" + opts
                + "\\item QE%03d last\n\\end{ibopts}\n" % k)

    t = ["% Sinh tu tests/gen_exam.py -- khong sua tay",
         "\\documentclass{ib-physics}", "\\begin{document}",
         "\\ibChapterHeads{1}{Dummy}\\setcounter{chapter}{1}"]
    k = 0
    for kind in SWEEP_KINDS:
        for n in SWEEP_LINES:
            k += 1
            filler = "\\item filler" + "\\newline filler" * (n - 1) + "\n"
            t += ["\\begin{ibExamSection}", "\\begin{ibexam}", filler,
                  question(kind, k), "\\end{ibexam}", "\\end{ibExamSection}"]
    t += ["\\begin{ibExamSection}", "\\begin{ibexam}",
          "\\item QS900 very long question" + "\\newline long line" * 40,
          "\\ibexambreak", "QE900 second part" + "\\newline long line" * 30,
          "\\end{ibexam}", "\\end{ibExamSection}", "\\end{document}", ""]
    return "\n".join(t)


def main():
    (OUT / "ex-p19.tex").write_text(exam_doc(), encoding="utf-8")
    (OUT / "behexam.tex").write_text(beh_doc(), encoding="utf-8")
    (OUT / "behexsweep.tex").write_text(sweep_doc(), encoding="utf-8")
    print("da sinh ex-p19 (2 trang), behexam, behexsweep")


if __name__ == "__main__":
    main()

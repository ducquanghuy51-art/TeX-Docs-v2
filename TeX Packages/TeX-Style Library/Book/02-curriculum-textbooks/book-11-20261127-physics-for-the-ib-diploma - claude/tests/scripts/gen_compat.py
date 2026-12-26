"""Sinh trang kiem tung muc compat (Giai doan 12): cung mot noi dung, ba cau hinh.

  cp-off   khong compat
  cp-on    tuy chon class compat-source
  cp-mix   compat-source nhung tat tung muc bang \\ibcompat
"""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "pages"

BODY = r"""\begin{document}
\pagenumbering{roman}
\setcounter{page}{4}
% trang 4: mo muc luc; trang 5, 6: hai trang tiep theo
\ibfmtitle{Contents}
\begin{ibtoclist}
\contentsline{ibfm}{Dummy first entry}{vi}{}
\makeatletter\ib@tocbreakline\makeatother
\contentsline{ibfm}{Dummy second entry}{1}{}
\makeatletter\ib@tocbreakline\makeatother
\contentsline{ibfm}{Dummy third entry}{2}{}
\end{ibtoclist}
% trang 7: mo phan Introduction, hop NoS hep voi thanh moc cut (du lieu)
\ibfmtitle{Dummy introduction}
Text before the margin label.\par
\ibNoSStem{24.2}
\begin{ibNoS}[Nature of Science][227]{Dummy topic}
Line one.\newline Line two.\newline Line three.\newline Line four.\newline
Line five.\newline Line six.
\end{ibNoS}
\newpage
Page eight.\par
\ibblankpage
Page ten.\par
\clearpage
% dap an: so mot va hai chu so
\pagenumbering{arabic}\setcounter{page}{11}
\ibBackMatterHeads{Answers}{Dummy answers}
\begin{ibBackColumns}{3}
\ans{7}{a}{first answer}
\ans{45}{a}{second answer}
\ans{108}{}{third answer}
\ibansnumalign{left}
\ans{9}{a}{fourth answer}
\end{ibBackColumns}
\end{document}
"""


def main():
    head = "% Sinh tu tests/gen_compat.py -- khong sua tay\n"
    variants = {
        "cp-off": (r"\documentclass{ib-physics}", ""),
        "cp-on": (r"\documentclass[compat-source]{ib-physics}", ""),
        "cp-mix": (r"\documentclass[compat-source]{ib-physics}",
                   r"\ibcompat{toc-double-head=false, blank-page-head=false,"
                   r" answer-right=false}"),
    }
    for name, (cls, pre) in variants.items():
        (OUT / (name + ".tex")).write_text(
            head + cls + "\n" + pre + "\n" + BODY, encoding="utf-8")
    print("da sinh", len(variants), "trang compat")


if __name__ == "__main__":
    main()

"""Sinh trang thu muc luc (Giai doan 9) mo phong CAU TRUC trang iv, v, vi.

Ten chuong va ten muc la CHU GIA; loai dong, thu tu, so muc moi chuong, so dong
cua muc dai lay tu trang goc. Cac dong duoc goi qua dung lenh ma tep .toc goi.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "pages"
B = chr(92)


def ch(n, page, nsec, secpages=True, title="Dummy chapter name"):
    out = [r"\contentsline{chapter}{\numberline{%d}%s}{%s}{}" % (n, title, page)]
    for i in range(1, nsec + 1):
        out.append(r"\contentsline{section}{\numberline{%d.%d}Dummy section name}{%s}{}"
                   % (n, i, page if secpages else ""))
    return out


def doc(folio, body, opening=False):
    t = ["% Sinh tu tests/gen_toc.py -- khong sua tay",
         r"\documentclass{ib-physics}", r"\begin{document}",
         r"\pagenumbering{roman}\setcounter{page}{%d}" % folio]
    if opening:
        t += [r"\ibfmtitle{Contents}", r"\begin{ibtoclist}"] + body + [r"\end{ibtoclist}"]
    else:
        # trang tiep theo: cung chuoi lenh nhu \ibtocbreak ghi trong .toc
        t += [r"\ibFrontMatterHeads{Contents}", r"\begin{ibtoclist}",
              r"\makeatletter\gdef\ib@tocfirstdelta{}\ib@tocmetricsnext"
              r"\global\ib@toctoptrue\makeatother"] + body + [r"\end{ibtoclist}"]
    return "\n".join(t + [r"\end{document}", ""])


def raw(cmd):
    return r"\makeatletter" + cmd + r"\makeatother"


iv = [r"\contentsline{ibfm}{Introduction}{vi}{}",
      raw(r"\ib@tocgroupline{69}{Core}")]
for n, pg, k in ((1, 1, 3), (2, 21, 4), (3, 108, 2), (4, 141, 5), (5, 202, 4),
                 (6, 259, 2), (7, 282, 3), (8, 332, 2)):
    iv += ch(n, pg, k)

v = [raw(r"\ib@tocgroupline{69}{Additional higher level (AHL)}")]
for n, pg, k in ((9, 381, 5), (10, 423, 2), (11, 460, 3), (12, 507, 2)):
    v += ch(n, pg, k)
v += [raw(r"\ib@tocgroupline{108}{Options}"),
      raw(r"\ib@tocnoteline{Available on the website with this book: "
          r"\iburl{www.example.org/dummy}}")]
for letter, n, k in (("A", 13, 5), ("B", 14, 4), ("C", 15, 4)):
    v += [raw(r"\ib@tocoptionline{%s}" % letter)] + ch(n, "", k, False)

vi = [raw(r"\ib@tocoptionline{D}")] + ch(16, "", 5, False)
vi += [raw(r"\ib@tocappline{Appendix}"),
       raw(r"\ib@tocplainline{Dummy appendix entry}"),
       raw(r"\ib@tocplainline{Another dummy appendix entry}"),
       raw(r"\ib@tocgroupline{68}{Answers, glossary and index}"),
       raw(r"\ib@tocnoteline{Dummy note first line that explains where the answers are"
           r"\newline dummy note second line about the options and the website"
           r"\newline third line: \iburl{www.example.org/dummy}.}"),
       r"\contentsline{ibfm}{Answers to a dummy long entry that\newline wraps once}{548}{}",
       r"\contentsline{ibfm}{Answers to another long entry that\newline wraps once}{561}{}",
       r"\contentsline{ibfm}{Glossary}{565}{}",
       r"\contentsline{ibfm}{Acknowledgements}{581}{}",
       r"\contentsline{ibfm}{Index}{583}{}"]

PAGES = {"toc-iv": doc(4, iv, opening=True), "toc-v": doc(5, v), "toc-vi": doc(6, vi)}

# trang kiem HANH VI: mot cuon thu nho dung dung cac lenh cong khai va .toc that
BEH = [r"\documentclass{ib-physics}", r"\begin{document}",
       r"\pagenumbering{roman}", r"\tableofcontents", r"\clearpage",
       r"\ibtocentry{Dummy introduction}", r"\ibfmtitle{Dummy introduction}",
       "Body.\\par", r"\clearpage", r"\pagenumbering{arabic}",
       r"\ibtocgroup{Core}"]
for n, k in ((1, 3), (2, 2)):
    BEH += [r"\chapter{Dummy chapter %d}" % n]
    for i in range(k):
        BEH += [r"\ibsection{Section %d of chapter %d}{idea}" % (i + 1, n), "Body.\\par",
                r"\newpage"]
BEH += [r"\ibtocbreak", r"\ibtocgroup[108]{Options}",
        r"\ibtocnote{Dummy note with \iburl{www.example.org/dummy_x}.}",
        r"\ibtocoption{A}", r"\chapter{An option chapter}",
        r"\ibsection{An option section}{idea}", "Body.\\par",
        r"\chapter[Short name]{A very long dummy chapter title that keeps going so that"
        r" the contents line has to wrap onto a second line of its own}",
        "Body.\\par",
        r"\chapter{Another very long dummy chapter title without any short name so that"
        r" its contents line must wrap onto a second line}",
        r"\ibsection{Its only section}{idea}", "Body.\\par",
        r"\ibtocappendix", r"\ibtocplain{Appendix entry one}",
        r"\ibtocgroup{Back matter}", r"\clearpage",
        r"\ibtocentry{A back matter entry with a title long enough that it certainly"
        r" needs two lines in the list}", "Last page.\\par",
        r"\end{document}", ""]


def main():
    for name, tex in PAGES.items():
        (OUT / (name + ".tex")).write_text(tex, encoding="utf-8")
    (OUT / "behtoc.tex").write_text("\n".join(BEH), encoding="utf-8")
    print("da sinh", len(PAGES) + 1, "trang")


if __name__ == "__main__":
    main()

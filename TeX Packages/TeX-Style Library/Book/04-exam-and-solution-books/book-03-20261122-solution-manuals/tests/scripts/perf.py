#!/usr/bin/env python3
"""Do thoi gian bien dich tren tai lieu lon (T5.4 cua ke hoach 01).

Sinh tai lieu gom N de (moi de: banner co QR, ma tran dap an 22 o, bang phan tich, 5 cau loi giai
gom TN co buoc/meo/Casio, Dung/Sai 4 y, bang bien thien, TLN thuc te), bien dich 2 luot bang pdflatex
va ghi thoi gian, so trang, kich thuoc PDF.

Chay:  python tests/perf.py 10 50          (mac dinh 10 50 100)
Ket qua in ra bang Markdown; ghi them vao tests/perf.md neu dung --write.
"""
import os, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "tests", "build", "perf")

EXAM = r"""
\clearpage
\smheader{%(code)s}{De thi thu so %(n)s --- Mon Toan}{Thoi gian: 90 phut}{https://example.com/video/%(code)s}
\begin{smquickkey}
  \smkeysection{PHAN I}
  \smkeymcq{1}{A}\smkeymcq{2}{B}\smkeymcq{3}{C}\smkeymcq{4}{D}\smkeymcq{5}{A}\smkeymcq{6}{B}
  \smkeymcq{7}{C}\smkeymcq{8}{D}\smkeymcq{9}{A}\smkeymcq{10}{B}\smkeymcq{11}{C}\smkeymcq{12}{D}
  \smkeysection{PHAN II}
  \smkeytf{1}{Đ}{S}{Đ}{S}\smkeytf{2}{Đ}{Đ}{S}{S}\smkeytf{3}{S}{S}{Đ}{Đ}\smkeytf{4}{Đ}{Đ}{Đ}{Đ}
  \smkeysection{PHAN III}
  \smkeysaq{1}{1,33}\smkeysaq{2}{-2}\smkeysaq{3}{74,1}\smkeysaq{4}{36}\smkeysaq{5}{0,9}\smkeysaq{6}{4,75}
\end{smquickkey}
\begin{smexamreport}[nb=6,th=6,vd=6,vdc=4,time=90]
  \smstrategy{7.0+}{Lam chac NB va TH.}
  \smstrategy{8.5+}{Giu nhip NB, TH duoi 30 phut.}
  \smstrategy{9.5+}{Lam du VD va danh thoi gian cho VDC.}
\end{smexamreport}
\begin{smsolution}[mucdo=VD, phan=1, dang={Cuc tri}]{1}{Tim $m$ de ham so $y=x^3-3x^2+mx-1$ co hai cuc tri.}
\smidea{Hai cuc tri khi $y'=0$ co hai nghiem phan biet.}
\smstep{1}{Dao ham}{\smexplain{y'=3x^2-6x+m}{Dao ham da thuc.}}
\smstep{2}{Dieu kien}{\smexplain{\Delta'=9-3m>0}{Hai nghiem phan biet.}\smscore{0.25}}
\smfinalmcq{C}{$m<3$.}
\begin{smfasttip}[time=15 giay]{Hai cuc tri}
  Dung \smformula{b^2-3ac>0}.
\end{smfasttip}
\begin{smcasio}{Kiem tra}
  \smcstep{1}{Bam \smkey{CALC}\smthen\smkey{=}.}
  \smscreen{3X^2-6X+4}{1}
\end{smcasio}
\end{smsolution}
\begin{smsolution}[mucdo=TH, phan=2, dang={Khao sat}]{1}{Cho $f(x)=\frac{2x+1}{x-1}$. Xet dung sai.}
\begin{smtfsolution}
  \smtfitem{a)}{Tap xac dinh la $\mathbb{R}\setminus\{1\}$.}{Đ}{\smtfwhy{Mau khac 0.}}
  \smtfitem{b)}{Ham nghich bien tren tap xac dinh.}{S}{\smtfwhy{Chi nghich bien tren tung khoang.}}
  \smtfitem{c)}{Co tiem can ngang $y=2$.}{Đ}{\smtfwhy{Gioi han bang 2.}}
  \smtfitem{d)}{Co dung hai diem nguyen.}{S}{\smtfwhy{Co bon diem nguyen.}}
\end{smtfsolution}
\end{smsolution}
\begin{smsolution}[mucdo=VDC, phan=3, dang={Bien luan}]{1}{Dien tich hinh phang gioi han boi parabol va truc hoanh, lam tron hai chu so.}
\smimmini[0.40]{%%
  \smstep{1}{Hoanh do giao diem}{\smexplain{x^2-4x+3=0\iff x\in\{1;3\}}{Nghiem.}}
  \smstep{2}{Bang bien thien}{\smbbt[f,asym={2}]{$-\infty$,$1$,$+\infty$}{-,-}{$2$,$-\infty$,$+\infty$,$2$}}%%
}{%%
  \smfigure[Do thi]{\begin{tikzpicture}[x=1cm,y=0.6cm]\smaxes{-1}{4}{-2}{3}\smplot[smAnswer]{0}{4}{\x*\x-4*\x+3}\end{tikzpicture}}%%
}
\smfinalsaq{1,33}
\begin{smtrap}{Quen dau gia tri tuyet doi}
  \smwrong[0.25]{Tinh thang tich phan roi ket luan am.}
  \smright{Xet dau de bo gia tri tuyet doi.}
\end{smtrap}
\end{smsolution}
"""

DOC = r"""\documentclass[11pt,a4paper]{article}
\usepackage{vnsolmanual}
\begin{document}
%s
\end{document}
"""


def build(n):
    d = os.path.join(BUILD, f"n{n}")
    if os.path.isdir(d):
        shutil.rmtree(d)
    os.makedirs(d)
    shutil.copy(os.path.join(ROOT, "vnsolmanual.sty"), d)
    body = "".join(EXAM % {"code": f"{1000+i}", "n": i} for i in range(1, n + 1))
    with open(os.path.join(d, "t.tex"), "w", encoding="utf-8") as f:
        f.write(DOC % body)
    t0 = time.time()
    for _ in range(2):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "t.tex"], cwd=d, capture_output=True)
    dt = time.time() - t0
    log = open(os.path.join(d, "t.log"), encoding="utf-8", errors="replace").read()
    pages = "?"
    for line in log.splitlines():
        if line.startswith("Output written on"):
            pages = line.split("(")[1].split(" pages")[0]
    errs = sum(1 for l in log.splitlines() if l.startswith("!"))
    size = os.path.getsize(os.path.join(d, "t.pdf")) / 1e6 if os.path.exists(os.path.join(d, "t.pdf")) else 0
    return dt, pages, size, errs


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    ns = [int(a) for a in args] or [10, 50, 100]
    rows = ["| So de | Trang | Giay (2 luot) | Giay/de | PDF (MB) | Loi |", "|---|---|---|---|---|---|"]
    for n in ns:
        dt, pages, size, errs = build(n)
        rows.append(f"| {n} | {pages} | {dt:.0f} | {dt/n:.1f} | {size:.1f} | {errs} |")
        print(rows[-1], flush=True)
    out = "\n".join(rows)
    print(out)
    if "--write" in sys.argv:
        with open(os.path.join(ROOT, "tests", "perf.md"), "w", encoding="utf-8") as f:
            f.write("# Hieu nang bien dich (pdflatex, 2 luot)\n\n" + out + "\n")


if __name__ == "__main__":
    main()

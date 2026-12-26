"""Sinh trang thu Giai doan 6. Chi dung cong thuc vat li chuan; chu dan la chu gia.

Moi trang neo DUY NHAT baseline dong dan (hoac dinh hop); moi vi tri cong thuc,
vach phan so, tu, mau va dong ke tiep la ket qua cua class.
"""
import pathlib

from gen_boxes import W, at_top, doc, env, lines

OUT = pathlib.Path(__file__).resolve().parent / "pages"


def at(y, content):
    return "\\ibAtBaseline{%d}{0pt}{%%\n%s}" % (y, content)


def text_then(*eqs, tail=True):
    return ("\\noindent " + W + "\\par\n" + "".join("\\ibEq{%s}\n" % e for e in eqs)
            + ("\\noindent " + W + "\\par\n" if tail else ""))


E14 = [r"\text{force constant}=\text{gradient}=\frac{90-0}{6.6-1.9}="
       r"\qty{19}{\newton\per\centi\metre}",
       r"\text{original length}=x\text{-intercept}=\qty{1.9}{\centi\metre}"]
E16 = [r"\tan\theta=\frac{3.0}{5.0}", r"\theta=\ang{31}"]
E16b = [r"\ibvec{P}-\ibvec{Q}=\ibvec{P}+(-\ibvec{Q})"]
E115 = [r"c=\frac{Q}{m\Delta T}"]
BANDS11 = [
    r"\text{If}\quad y=a\pm b\quad\text{then}\quad\Delta y=\Delta a+\Delta b",
    r"\text{If}\quad y=\frac{ab}{c}\quad\text{then}\quad\frac{\Delta y}{y}="
    r"\frac{\Delta a}{a}+\frac{\Delta b}{b}+\frac{\Delta c}{c}",
    r"\text{If}\quad y=a^n\quad\text{then}\quad\frac{\Delta y}{y}="
    r"|n\!\left(\frac{\Delta a}{a}\right)\!|"]


def band(y, eq):
    """Moi dai mot trang: neo dinh chi dung duoc MOT lan tren moi trang."""
    return doc(11, at_top(y, env("ibBandBox", "\\ibBandEq{%s}" % eq)))


def box116():
    sol = "\n".join([
        r"\ibBoxEq{c=\frac{Q}{m\Delta T}}",
        r"and\par", r"\ibBoxEq{Q=Pt}",
        r"so,\par",
        r"\ibBoxEq{c=\frac{18\times(5\times60)}{1.5\times(27.5-18.0)}}",
        r"\ibBoxEq{=\qty{380}{\joule\per\kilogram\per\degreeCelsius}}"])
    return doc(116, at_top(181, env("ibExample", lines(3) + "\n" + env("ibSolution", sol))),
               "\\setcounter{ibexample}{1}")


def specimen():
    """Trang soat bang mat: don vi va ky hieu theo MIC-15, 16, 19-22."""
    body = r"""\noindent Units in text: \unit{\metre\per\second}, \unit{\kilogram\metre\per\second\squared},
\unit{\joule\per\kilogram\per\kelvin}, \qty{19}{\newton\per\centi\metre},
\qty{14}{\percent}, \qty{22}{\degreeCelsius}, \num{299792458}, \num{50000}, \num{1960},
\qty{2.00}{\ampere} $\pm$ \qty{0.02}{\ampere}, \qty[uncertainty-mode=separate]{19(9)}{\newton}.\par
\noindent Inline: $E=mc^2$, $v=u+at$, $\Delta Q=mc\Delta T$, $\theta$, $\lambda$, $\mu$, $\pi$,
$\ibvec{A}_{\symup{H}}=\ibvec{A}\cos\theta$, $\sqrt{2gh}$, $\frac{1}{2}mv^2$.\par
\ibEq{s=ut+\frac{1}{2}at^2}
\ibEq{T=2\pi\sqrt{\frac{l}{g}}}
\noindent Standard amsmath display:
\[ \sum_{i=1}^{n} F_i = \frac{\Delta p}{\Delta t} \]
\noindent after the display.\par
\begin{ibQuestions}\item In a box: \qty{3.87}{\kilogram}, \qty{456}{\joule\per\kilogram\per\kelvin},
$E=mc^2$, $\Delta T=\frac{Q}{mc}$, $\theta=$ \ang{31}, \num{170000}.\end{ibQuestions}
\noindent Back in the body: $E=mc^2$, \qty{456}{\joule\per\kilogram\per\kelvin}."""
    return doc(2, body)


PAGES = {
    "mt-115": doc(115, at(231, text_then(*E115))),
    "mt-14": doc(14, at(480, text_then(*E14, tail=False)) + "\n"
                 + at(754, text_then(*E14))),
    "mt-16": doc(16, at(1405, text_then(*E16)) + "\n" + at(1777, text_then(*E16b, tail=False))),
    **{"mt-band%d" % (i + 1): band(y, e)
       for i, (y, e) in enumerate(zip((1423, 1577, 1733), BANDS11))},
    "mt-box116": box116(),
    "mt-spec": specimen(),
}

if __name__ == "__main__":
    for name, text in PAGES.items():
        (OUT / (name + ".tex")).write_text(text, encoding="utf-8")
    print("wrote", len(PAGES), "pages")

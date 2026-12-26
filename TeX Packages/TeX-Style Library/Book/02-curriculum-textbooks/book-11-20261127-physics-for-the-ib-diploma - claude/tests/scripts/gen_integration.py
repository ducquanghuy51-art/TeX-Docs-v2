"""Sinh trang thu TICH HOP (Giai doan 12).

  behpanel   quet mot hop chuyen de co chu thich le qua moi vi tri quanh day
             trang: tieu de, chu thich le va hinh phai di cung nhau
  integ      ban sao examples/ib-sample.tex (moi thanh phan, trinh tu ca cuon)
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "pages"
PANEL_N = range(30, 56)


def panel_doc():
    t = ["% Sinh tu tests/gen_integration.py -- khong sua tay",
         r"\documentclass{ib-physics}", r"\begin{document}",
         r"\ibChapterHeads{1}{Dummy}"]
    for k, n in enumerate(PANEL_N):
        filler = " ".join([r"Filler line.\par"] * n)
        t += [r"\clearpage", filler,
              r"\begin{ibPanel}{Additional\\Perspectives}{PT%02d title}" % k,
              r"PA%02d first paragraph of the panel.\par" % k,
              r"\ibmargincaptionhere{figure}{PC%02d caption}" % k,
              r"\centerline{\ibPlaceholder{300}{260}}",
              r"PB%02d text after the picture.\par" % k, r"\end{ibPanel}"]
    return "\n".join(t + [r"\end{document}", ""])


def main():
    (OUT / "behpanel.tex").write_text(panel_doc(), encoding="utf-8")
    sample = (ROOT.parent / "examples" / "ib-sample.tex").read_text(encoding="utf-8")
    (OUT / "integ.tex").write_text(
        "% Sinh tu examples/ib-sample.tex -- khong sua tay\n" + sample, encoding="utf-8")
    print("da sinh behpanel, integ")


if __name__ == "__main__":
    main()

"""Hanh vi sua o dot phu 23 trang: cong thuc trong PHAN DE cua hop vi du, phan so
trong dong o cuoi hop, va \\ansbullet / \\ansdot. Tu bien dich trang thu rieng.

Dung: python check_boxeq_behaviour.py [lualatex|xelatex]   (mac dinh: engine cua
lan bien dich gan nhat trong build/, doc tu build/integ.log)
"""
import os
import pathlib
import subprocess
import sys

import pymupdf

ROOT = pathlib.Path(__file__).resolve().parents[1]
BUILD = ROOT / "tests" / "build"
TEXDIR = ROOT / "tex"

F = r"\ibBoxEq{a=\frac{b}{c}}"
DOCS = {
    # A: cong thuc CUOI phan de; B: cung hop nhung chu cuoi phan de (moc so sanh)
    "eqlast": r"\begin{ibExample}{QFIRST}\par " + F
              + r"\begin{ibSolution}SOLONE\end{ibSolution}\end{ibExample}",
    # hai cong thuc lien tiep trong phan de va trong loi giai
    "eqchain": r"\begin{ibExample}{QFIRST}\par " + F + F + r"QAFTER\par "
               r"\begin{ibSolution}" + F + F + r"SAFTER\end{ibSolution}\end{ibExample}",
    # phan so trong dong o dong cuoi hop; hop chu thuong de so sanh
    "deep": r"\begin{ibExample}{QFIRST}\begin{ibSolution}LASTLINE $\ibfrac{1}{50}$"
            r"\end{ibSolution}\end{ibExample}",
    "bullet": r"\begin{ibBackColumns}{2}\ans{1}{a}{ENTRY}"
              r"\ansbullet{DOTA word word word word word word word word word word word"
              r" word word word word CONTA}\ans{2}{a}{\ansdot DOTB\newline CONTB}"
              r"\end{ibBackColumns}",
}


def engine():
    if len(sys.argv) > 1:
        return sys.argv[1]
    log = BUILD / "integ.log"
    return ("xelatex" if log.exists() and "This is XeTeX" in
            log.read_text(errors="ignore")[:200] else "lualatex")


def build(name, body, eng):
    (BUILD / f"behq-{name}.tex").write_text(
        "\\documentclass{ib-physics}\\begin{document}\n" + body + "\n\\end{document}\n",
        encoding="utf-8")
    env = dict(os.environ)
    env["TEXINPUTS"] = os.pathsep.join([str(TEXDIR), str(ROOT / "tex"), ""])
    for _ in range(2):
        r = subprocess.run([eng, "-interaction=nonstopmode", "-halt-on-error",
                            f"behq-{name}.tex"], cwd=BUILD, env=env, capture_output=True)
    if r.returncode:
        raise SystemExit(f"khong bien dich duoc behq-{name}")
    return pymupdf.open(BUILD / f"behq-{name}.pdf")[0]


def spans(page):
    """[(chu, x0, baseline)] don vi bp."""
    return [(s["text"], s["bbox"][0], s["origin"][1])
            for b in page.get_text("dict")["blocks"] for l in b.get("lines", [])
            for s in l["spans"]]


def at(sp, word):
    return next((x, y) for t, x, y in sp if word in t)


def word_x(page, word):
    return next((w[0], w[3]) for w in page.get_text("words") if word in w[4])


def main():
    eng = engine()
    bad = 0

    def check(label, ok, info=""):
        nonlocal bad
        bad += not ok
        print(f"  {'DAT ' if ok else 'TRUOT'}  {label} {info}")

    px = 612 / 1569
    p = build("eqlast", DOCS["eqlast"], eng)
    fills = sorted((d["rect"] for d in p.get_drawings()
                    if d.get("fill") and d["rect"].height > 12 and d["rect"].width > 300),
                   key=lambda r: r.y0)
    # day mau so cua phan de (baseline "c") den dinh khung loi giai
    cy = max(y for t, x, y in spans(p) if t.strip() in ("c", "\U0001d450"))
    panel = [r for r in fills if r.y0 > cy]
    gap = (panel[0].y0 - cy) / px if panel else None
    check("cong thuc cuoi phan de: khung loi giai khong de, khong ho (15..45 px)",
          gap is not None and 15 <= gap <= 45, f"(mau so -> khung {gap and round(gap, 1)} px)")

    p = build("eqchain", DOCS["eqchain"], eng)
    ays = sorted(y for t, x, y in spans(p) if t.startswith(("a=", "\U0001d44e")))
    if len(ays) == 4:
        q, s = (ays[1] - ays[0]) / px, (ays[3] - ays[2]) / px
        check("hai cong thuc lien tiep: nhip o phan de bang nhip trong loi giai (+-2 px)",
              abs(q - s) <= 2, f"(de {q:.1f}, giai {s:.1f} px)")
    else:
        check("hai cong thuc lien tiep: tim du bon cong thuc", False, str(len(ays)))

    p = build("deep", DOCS["deep"], eng)
    dy = max(y for t, x, y in spans(p) if "50" in t)
    below = [d["rect"].y1 for d in p.get_drawings()
             if d.get("fill") and d["rect"].width > 300 and d["rect"].height > 12
             and d["rect"].y1 > dy]
    room = (min(below) - dy) / px if below else None
    check("phan so o dong cuoi: day khung cach baseline mau so >= 12 px",
          room is not None and room >= 12, f"({room and round(room, 1)} px)")

    p = build("bullet", DOCS["bullet"], eng)
    dots = sorted((w for w in p.get_text("words") if w[4].startswith("•")),
                  key=lambda w: w[1])
    a, ca = word_x(p, "DOTA"), word_x(p, "CONTA")
    first_a = [w for w in p.get_text("words") if w[4] == "word" and w[1] > a[1] - 4]
    cont_x = min(w[0] for w in first_a) if first_a else None
    b, cb = word_x(p, "DOTB"), word_x(p, "CONTB")
    check("hai cham tron thang cot (+-0.5 bp)",
          len(dots) == 2 and abs(dots[0][0] - dots[1][0]) <= 0.5)
    check("\\ansbullet: dong noi thut treo thang chu dau (+-0.5 bp)",
          cont_x is not None and abs(cont_x - a[0]) <= 0.5 and ca[1] > a[1] + 5,
          f"(chu {a[0]:.1f}, noi {cont_x and round(cont_x, 1)})")
    check("\\ansdot: dong noi thang chu sau cham (+-0.5 bp)", abs(cb[0] - b[0]) <= 0.5,
          f"(chu {b[0]:.1f}, noi {cb[0]:.1f})")
    print(f"  engine {eng}; so phep kiem khong dat: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

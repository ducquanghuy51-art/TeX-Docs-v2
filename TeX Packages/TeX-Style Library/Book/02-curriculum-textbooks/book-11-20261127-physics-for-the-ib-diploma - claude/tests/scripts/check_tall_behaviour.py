"""Hai loi lo ra khi dung vi du tich phan:
  1. \\ibsection ghi muc luc va header o trang TRUOC khi tieu de bi day sang trang
     (quet moi vi tri gan day trang);
  2. cong thuc cao hon phan so (tich phan co can) de len dong chu phia tren, va
     mau so cua cong thuc cuoi hop cham day khung.
Tu bien dich trang thu rieng.
Dung: python check_tall_behaviour.py [lualatex|xelatex] [thu muc tex khac]
"""
import pathlib
import sys

import numpy as np
import pymupdf

import check_boxeq_behaviour as base

BUILD = base.BUILD
N = range(40, 64)          # so dong dem truoc tieu de muc


def sweep_doc():
    t = ["\\tableofcontents\\clearpage", "\\chapter{Dummy}"]
    for k, n in enumerate(N):
        t += ["\\clearpage",
              "\\noindent " + "filler\\newline " * (n - 1) + "filler\\par",
              "\\ibsection{SEC%02dX}{idea}" % k, "AFTER%02d text.\\par" % k]
    return "\n".join(t)


# cong thuc to DO de tach khoi chu den khi do khe
INT = r"{\color{red}\int_{0}^{1} x^{2}\,\mathrm{d}x=\frac{1}{3}}"
TALL = {
    "body": r"gpqy gpqy gpqy gpqy gpqy gpqy gpqy gpqy\par" "\n"
            r"\ibEq{" + INT + r"}" "\n" r"\noindent AFTERWORD bdfhk bdfhk\par",
    "box": r"\begin{ibExample}{Q}\begin{ibSolution}gpqy gpqy gpqy gpqy gpqy\par"
           "\n" r"\ibBoxEq{" + INT + r"}\ibBoxEq{" + INT + r"}\end{ibSolution}"
           r"\end{ibExample}",
}


def compile_(name, body, eng, passes):
    for ext in ("aux", "toc"):
        (BUILD / f"behq-{name}.{ext}").unlink(missing_ok=True)
    for _ in range(passes - 1):
        base.build(name, body, eng)
    base.build(name, body, eng)
    return pymupdf.open(BUILD / f"behq-{name}.pdf")


def clearance(page, word):
    """Khe (px thang 1569) tu day muc DEN cua dong chua `word` den dinh muc DO ngay
    duoi, trong cac cot cua dong chu do. Am = de len nhau."""
    r = page.search_for(word)[0]
    z = 1569 / 612
    clip = pymupdf.Rect(r.x0 - 2, r.y0, r.x0 + 260, r.y1 + 50)
    pm = page.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=clip)
    a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, pm.n)
    a = a[:, :, :3].astype(int)
    black = (a.sum(2) < 250)
    red = (a[:, :, 0] > 170) & (a[:, :, 1] < 110) & (a[:, :, 2] < 110)
    red_top = np.where(red.any(1))[0][0]
    # chi muc den thuoc CHINH dong chu do (khung chu cua dong), khong lay dong duoi
    own = int((r.y1 - r.y0) * z) + 1
    text_bottom = np.where(black[:own].any(1))[0].max()
    return int(red_top - text_bottom - 1)


def main():
    eng = base.engine() if len(sys.argv) < 2 else sys.argv[1]
    if len(sys.argv) > 2:          # chay tren mot ban class khac (de thu phep kiem)
        base.TEXDIR = pathlib.Path(sys.argv[2])
    bad = 0

    def check(label, ok, info=""):
        nonlocal bad
        bad += not ok
        print(f"  {'DAT ' if ok else 'TRUOT'}  {label} {info}")

    d = compile_("secsweep", sweep_doc(), eng, 3)
    toc = (BUILD / "behq-secsweep.toc").read_text(encoding="utf-8")
    wrong, moved = [], 0
    for k in range(len(N)):
        tag = "SEC%02dX" % k
        line = next(l for l in toc.splitlines() if tag in l and "{section}" in l)
        listed = int(line.rsplit("}{}", 1)[0].rsplit("{", 1)[1])
        # trang that cua tieu de: trang co ca tieu de va dong theo sau (bo trang muc luc)
        real = [p for p in d if "AFTER%02d" % k in p.get_text() and p.search_for(tag)]
        if not real:
            wrong.append((tag, "tieu de tach khoi chu"))
            continue
        folio = real[0].get_label() or ""
        words = real[0].get_text().split("\n")
        num = next(int(w) for w in words if w.strip().isdigit())
        filler_here = "filler" in real[0].get_text()
        moved += not filler_here
        if num != listed:
            wrong.append((tag, f"muc luc {listed}, trang that {folio or num}"))
    check(f"{len(N)} vi tri tieu de muc: muc luc ghi dung trang cua tieu de",
          not wrong, str(wrong[:4]) if wrong else "")
    check("phep quet co cham diem ngat trang (co ca truong hop sang trang va khong)",
          0 < moved < len(N), f"({moved}/{len(N)} tieu de sang trang moi)")

    for name, body in TALL.items():
        p = compile_("tall" + name, body, eng, 2)[0]
        gap = clearance(p, "gpqy")
        label = f"{name}: dau tich phan cach dong chu phia tren >= 3 px"
        if eng == "xelatex" and name == "box":
            # LOI DA BIET: XeTeX voi LeteSansMath o co chu hop (8.2 pt) ve tich phan
            # CO NHO trong cong thuc dung rieng (tai hien duoc trong tai lieu toi
            # gian, khong dung class). Khong de chu. Bao TRUOT neu loi tu het
            check("box (XeLaTeX, LOI DA BIET: tich phan co nho): khong de chu; "
                  "khe van < 3 px", 0 <= gap < 3, f"(khe {gap} px)")
        else:
            check(label, gap >= 3, f"(khe {gap} px)")
    fills = [r["rect"] for r in p.get_drawings()
             if r.get("fill") and r["rect"].width > 300 and r["rect"].height > 30]
    den = max(s[2] for s in base.spans(p) if s[0].strip() == "3")
    below = [r.y1 for r in fills if r.y1 > den]
    room = (min(below) - den) / (612 / 1569) if below else None
    check("cong thuc cuoi hop: baseline mau so cach day khung >= 7 px",
          room is not None and room >= 7, f"({room and round(room, 1)} px)")
    print(f"  engine {eng}; so phep kiem khong dat: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

"""Đo hiệu năng backend fastgeo so với TikZ (plan-002, 4.2).

Dùng:  FASTGEO_DIR=<thư mục fastgeo> python tools/perf_geo.py [--figs 60] [--repeat 3] [--limit 1.5]
Mỗi hình: 3 điểm nhập + 4 lệnh dựng + 2 ký hiệu + 6 điểm. Ngưỡng: thời gian geo=fastgeo <= limit * geo=tikz.
Trả mã thoát 1 nếu vượt ngưỡng.
"""
import argparse, os, shutil, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIG = (r"\begin{tikzpicture}[olympscale=0.5cm]" "\n"
       r" \coordinate (A) at (%.3f,4.6);\coordinate (B) at (0,0);\coordinate (C) at (6,0);" "\n"
       r" \olympcircumcenter{O}{A}{B}{C}\olymporthocenter{H}{A}{B}{C}\olympfoot{D}{A}{B}{C}\olympcircumcircle{A}{B}{C}" "\n"
       r" \draw[olympline] (A)--(B)--(C)--cycle;" "\n"
       r" \olympright{A}{D}{C}\olympangle[2]{B}{A}{C}{5mm}" "\n"
       r" \olymppoint{A}{A}{above}\olymppoint{B}{B}{below}\olymppoint{C}{C}{below}"
       r"\olymppoint{O}{O}{right}\olymppoint{H}{H}{left}\olymppoint{D}{D}{below}" "\n"
       r"\end{tikzpicture}" "\n")


def run(opt, n, geo_dir):
    d = Path(tempfile.mkdtemp(prefix="perfgeo_"))
    try:
        body = "".join((FIG % (1.0 + 0.05 * i)) + ("\\par\n" if i % 4 == 3 else "\\quad\n") for i in range(n))
        (d / "t.tex").write_text(
            "\\documentclass[12pt,a4paper]{article}\n\\usepackage[%s]{vnolympiad}\n\\begin{document}\n%s\\end{document}\n" % (opt, body),
            encoding="utf-8")
        env = dict(os.environ, TEXINPUTS=f"{ROOT.as_posix()};{geo_dir};")
        t0 = time.time()
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "t.tex"], cwd=d, env=env, capture_output=True)
        dt = time.time() - t0
        log = (d / "t.log").read_text(encoding="utf-8", errors="replace")
        errs = sum(1 for l in log.splitlines() if l.startswith("!"))
        return dt, errs
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--figs", type=int, default=60)
    ap.add_argument("--repeat", type=int, default=3)
    ap.add_argument("--limit", type=float, default=1.5)
    a = ap.parse_args()
    geo_dir = os.environ.get("FASTGEO_DIR")
    if not geo_dir:
        print("Cần biến môi trường FASTGEO_DIR"); return 2
    res = {}
    for opt in ("geo=tikz", "geo=fastgeo"):
        runs = [run(opt, a.figs, geo_dir) for _ in range(a.repeat)]
        if any(e for _, e in runs):
            print(f"{opt}: có lỗi TeX"); return 1
        res[opt] = min(t for t, _ in runs)
        print(f"{opt:12} {res[opt]:6.2f} s (nhỏ nhất trong {a.repeat} lượt, {a.figs} hình)")
    ratio = res["geo=fastgeo"] / res["geo=tikz"]
    ok = ratio <= a.limit
    print(f"tỉ lệ fastgeo/tikz = {ratio:.2f}  (ngưỡng {a.limit})  {'ĐẠT' if ok else 'KHÔNG ĐẠT'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

"""Bien dich moi trang thu (Giai doan 1-12).  Dung: python tests/run_phase1.py [lualatex|xelatex]"""
import os
import pathlib
import subprocess
import sys

import pymupdf

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGES = sorted(p.stem for p in (pathlib.Path(__file__).parent / "pages").glob("mg-*.tex")) + sorted(
    p.stem for p in (pathlib.Path(__file__).parent / "pages").glob("bx-*.tex")
    if p.stem != "bx-smoke") + sorted(
    p.stem for p in (pathlib.Path(__file__).parent / "pages").glob("mt-*.tex")) + sorted(
    p.stem for g in ("tf-*.tex", "fg-*.tex", "op-*.tex", "toc-*.tex", "ex-*.tex", "bm-*.tex", "behbk-*.tex", "cp-*.tex")
    for p in (pathlib.Path(__file__).parent / "pages").glob(g)) + [
    "behpanel", "integ", "behfloat", "behmbox", "behopen", "behopengrid", "behtoc", "behexam", "behexsweep", "behback", "behmath", "behbox", "behaviour", "page-viii", "page-002", "page-003", "grids", "specimen",
         "hdr-v", "hdr-v-compat", "hdr-002", "hdr-003", "hdr-019", "hdr-020",
         "hdr-549", "hdr-550", "hdr-109", "hdr-110", "hdr-viii"] + [
    "rh-" + n for n in ["vii", "viii", "p7", "p9", "ch1-open", "p11", "p16", "p117",
                       "p4", "p8", "p10", "p112"]]  # hdr-*: Giai doan 2
engine = sys.argv[1] if len(sys.argv) > 1 else "lualatex"
build = ROOT / "tests" / "build"
build.mkdir(exist_ok=True)
env = dict(os.environ)
env["TEXINPUTS"] = os.pathsep.join([str(ROOT / "tex"), str(ROOT / "tests" / "pages"), ""])
bad = 0
for name in PAGES:
    (build / f"{name}.pdf").unlink(missing_ok=True)
    if name in ("behtoc", "integ"):   # muc luc that: bat dau tu trang thai sach
        for ext in ("aux", "toc"):
            (build / f"{name}.{ext}").unlink(missing_ok=True)
    for _ in range(3 if name in ("behtoc", "integ") else 2 if name.startswith(("mg-", "bx-", "behbox", "mt-", "behmath",
                                          "tf-", "fg-", "behfloat", "behmbox", "op-", "behopen", "ex-", "behex",
                                          "cp-", "behpanel")) else 1):
        r = subprocess.run(
            [engine, "-interaction=nonstopmode", "-halt-on-error",
             f"-output-directory={build}", f"{name}.tex"],
            cwd=ROOT / "tests" / "pages", env=env, capture_output=True)
    logfile = build / f"{name}.log"
    log = logfile.read_text(errors="ignore") if logfile.exists() else ""
    warn = [ln for ln in log.splitlines()
            if ln.startswith(("! ", "Overfull", "Missing character"))
            or "Font Warning" in ln or "fontspec Warning" in ln]
    pages = 0
    if r.returncode == 0:
        with pymupdf.open(build / f"{name}.pdf") as d:
            pages = len(d)
    print(f"{engine} {name}: exit {r.returncode}, {pages} trang, canh bao {len(warn)}")
    for ln in warn[:8]:
        print("    ", ln)
    if r.returncode:
        bad += 1
        print(r.stdout.decode(errors="ignore")[-2000:])
        break
sys.exit(bad)

"""Đo hiệu năng biên dịch (Phase 1.D.8): 300 bài tập có gợi ý + lời giải.

Dùng:  python -I tools/perf_test.py [tag-cũ]     (mặc định so với tag v2.1)
So sánh gói hiện tại với bản ở tag git (vnolympiad.sty cũ). Thời gian tính cho 2 lượt pdflatex.
"""
import os, shutil, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
tag = sys.argv[1] if len(sys.argv) > 1 else "v2.1"

lines = [r"\documentclass[11pt,a4paper]{article}", r"\usepackage{vnolympiad}", r"\begin{document}"]
for sec in range(1, 6):
    lines.append(r"\olympsection{Mục %d}\olympexercises" % sec)
    for i in range(60):
        lines.append(
            r"\begin{olympex}[level=%d,source={Nguồn %d}] Chứng minh $a^2+b^2\ge 2ab$ với mọi $a,b$ thực, bài %d."
            r"\olymphint{Gợi ý: khai triển $(a-b)^2\ge0$.}"
            r"\olympsol{Ta có \begin{align}(a-b)^2&\ge0\\ a^2+b^2&\ge 2ab.\end{align} Dấu bằng khi $a=b$. "
            r"Lời giải kéo dài thêm vài câu để chiếm bộ nhớ, lặp lại lặp lại lặp lại.}\end{olympex}" % (i % 4 + 1, i, i))
lines += [r"\printolympguide", r"\end{document}"]
doc = "\n".join(lines) + "\n"


def run(label, sty_bytes):
    d = Path(tempfile.mkdtemp(prefix="vnoperf_"))
    (d / "vnolympiad.sty").write_bytes(sty_bytes)
    (d / "perf.tex").write_text(doc, encoding="utf-8")
    env = dict(os.environ, TEXINPUTS=str(d).replace("\\", "/") + os.pathsep)
    t0 = time.time()
    for _ in range(2):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "perf.tex"], cwd=d, env=env, capture_output=True)
    dt = time.time() - t0
    log = (d / "perf.log").read_text(encoding="utf-8", errors="replace")
    errs = sum(1 for l in log.splitlines() if l.startswith("!"))
    pages = 0
    try:
        out = subprocess.run(["pdfinfo", "perf.pdf"], cwd=d, capture_output=True, text=True).stdout
        pages = int([l for l in out.splitlines() if l.startswith("Pages")][0].split()[1])
    except Exception:
        pass
    print(f"{label:10} {dt:6.1f}s (2 lượt)  {pages} trang  {errs} lỗi")
    shutil.rmtree(d, ignore_errors=True)
    return dt


old = subprocess.run(["git", "show", f"{tag}:vnolympiad.sty"], cwd=ROOT, capture_output=True).stdout
dt_old = run(tag, old)
dt_new = run("hiện tại", (ROOT / "vnolympiad.sty").read_bytes())
print(f"Tỉ lệ hiện tại / {tag}: {dt_new / dt_old:.2f}")

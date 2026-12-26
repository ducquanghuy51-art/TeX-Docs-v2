"""So sánh ảnh trang PDF (PNG) với golden.  Dùng: python -I tools/compare.py A_dir B_dir [--threshold 0.002]

Chỉ số: tỉ lệ điểm ảnh có |Δ| > 24 (thang xám 0..255). Số trang phải khớp.
"""
import sys, argparse, glob, os
from PIL import Image, ImageChops


def page_files(d):
    return sorted(glob.glob(os.path.join(d, "page-*.png")),
                  key=lambda p: int(os.path.basename(p)[5:-4]))


def diff_ratio(a, b):
    ia, ib = Image.open(a).convert("L"), Image.open(b).convert("L")
    if ia.size != ib.size:
        return 1.0
    d = ImageChops.difference(ia, ib).point(lambda v: 255 if v > 24 else 0)
    hist = d.histogram()
    return hist[255] / float(ia.size[0] * ia.size[1])


def compare_dirs(cur, gold, threshold=0.002):
    """Trả về (ok, thông điệp)."""
    pc, pg = page_files(cur), page_files(gold)
    if len(pc) != len(pg):
        return False, f"số trang khác: {len(pc)} so với golden {len(pg)}"
    worst = 0.0
    worst_page = 0
    for i, (a, b) in enumerate(zip(pc, pg), 1):
        r = diff_ratio(a, b)
        if r > worst:
            worst, worst_page = r, i
    if worst > threshold:
        return False, f"khác golden: trang {worst_page}, {worst:.4%} điểm ảnh (ngưỡng {threshold:.4%})"
    return True, f"khớp golden (khác biệt lớn nhất {worst:.4%})"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("current"); ap.add_argument("golden")
    ap.add_argument("--threshold", type=float, default=0.002)
    a = ap.parse_args()
    ok, msg = compare_dirs(a.current, a.golden, a.threshold)
    print(("OK  " if ok else "DIFF ") + msg)
    sys.exit(0 if ok else 1)

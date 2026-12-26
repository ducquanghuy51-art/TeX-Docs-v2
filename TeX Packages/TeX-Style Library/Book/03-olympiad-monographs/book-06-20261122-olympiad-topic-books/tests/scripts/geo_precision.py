"""Đối chiếu độ chính xác tâm ngoại tiếp O và trực tâm H (plan-002, 5.5/5.6).

Dùng:  FASTGEO_DIR=<fastgeo> python tools/geo_precision.py [--seed 1] [--n 200]
Ca thử: tam giác gần thẳng hàng (h = 0.5, 0.05, 0.0125, 0.003), toạ độ lớn (x100), nhỏ (x0.01), ngẫu nhiên (hạt giống cố định).
Điểm tạo bằng \\GeoPoint (16 chữ số) -> tiêu chí: sai số tương đối của geo=fastgeo <= --tol (mặc định 1e-9, ca thường);
geo=tikz đo từ \\coordinate (cm) chỉ để so sánh (ghi nhận, không bắt buộc đạt).
"""
import argparse, math, os, random, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BS = chr(92)


def exact(a, b, c):
    ax, ay = a; bx, by = b; cx, cy = c
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay) + (cx**2 + cy**2) * (ay - by)) / d
    uy = ((ax**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax - cx) + (cx**2 + cy**2) * (bx - ax)) / d
    return (ux, uy), (ax + bx + cx - 2 * ux, ay + by + cy - 2 * uy)


def cases(seed, n):
    out = []
    for h in (0.5, 0.05, 0.0125, 0.003):
        out.append((f"near-collinear h={h}", (0.0, 0.0), (4.0, h), (8.0, 0.0), True))
    out.append(("large x100", (0.0, 0.0), (600.0, 0.0), (300.0, 200.0), False))
    out.append(("small x0.01", (0.0, 0.0), (0.06, 0.0), (0.03, 0.02), False))
    rnd = random.Random(seed)
    for i in range(n):
        while True:
            p = [(round(rnd.uniform(-5, 5), 4), round(rnd.uniform(-5, 5), 4)) for _ in range(3)]
            area = abs((p[1][0] - p[0][0]) * (p[2][1] - p[0][1]) - (p[2][0] - p[0][0]) * (p[1][1] - p[0][1]))
            if area > 0.5:
                break
        out.append((f"random {i}", p[0], p[1], p[2], False))
    return out


def tex(cs, geo):
    L = [r"\documentclass{article}", r"\usepackage[geo=%s]{vnolympiad}" % geo, r"\begin{document}"]
    for i, (_, a, b, c, _) in enumerate(cs):
        if geo == "fastgeo":
            L.append(r"\GeoPoint{id=A,pos={%r,%r}}\GeoPoint{id=B,pos={%r,%r}}\GeoPoint{id=C,pos={%r,%r}}" % (a + b + c))
            L.append(r"\GeoCircumcenterFromPoints{O}{A,B,C}\GeoOrthocenter{H}{A}{B}{C}")
            L.append(r"\typeout{RES %d \GeoVal{O.x} \GeoVal{O.y} \GeoVal{H.x} \GeoVal{H.y}}" % i)
        else:
            L.append(r"\begin{tikzpicture}[olympscale=1cm]\coordinate (A) at (%r,%r);\coordinate (B) at (%r,%r);\coordinate (C) at (%r,%r);" % (a + b + c))
            L.append(r"\olympcircumcenter{O}{A}{B}{C}\olymporthocenter{H}{A}{B}{C}")
            L.append(r"\pgfpointanchor{O}{center}\edef\ox{\the\pgf@x}\edef\oy{\the\pgf@y}\pgfpointanchor{H}{center}\edef\hx{\the\pgf@x}\edef\hy{\the\pgf@y}")
            L.append(r"\typeout{RES %d \ox\space\oy\space\hx\space\hy}\end{tikzpicture}" % i)
    L.append(r"\end{document}")
    return "\n".join(L).replace("\\makeatletter", "")


def run(cs, geo, geo_dir):
    d = Path(tempfile.mkdtemp(prefix="geoprec_"))
    try:
        src = tex(cs, geo)
        src = src.replace(r"\begin{document}", r"\makeatletter" + "\n" + r"\begin{document}", 1)
        (d / "t.tex").write_text(src, encoding="utf-8")
        env = dict(os.environ, TEXINPUTS=f"{ROOT.as_posix()};{geo_dir};")
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "t.tex"], cwd=d, env=env, capture_output=True)
        log = (d / "t.log").read_text(encoding="utf-8", errors="replace")
    finally:
        shutil.rmtree(d, ignore_errors=True)
    errs = [l for l in log.splitlines() if l.startswith("!")]
    res = {}
    for m in re.finditer(r"^RES (\d+) (\S+) (\S+) (\S+) (\S+)\s*$", log, re.M):
        v = [float(x.rstrip("pt")) for x in m.groups()[1:]]
        if geo == "tikz":
            v = [x / 28.45274 for x in v]
        res[int(m.group(1))] = v
    return res, errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--tol", type=float, default=1e-9)
    a = ap.parse_args()
    geo_dir = os.environ.get("FASTGEO_DIR")
    if not geo_dir:
        print("Cần biến môi trường FASTGEO_DIR"); return 2
    cs = cases(a.seed, a.n)
    bad = 0
    stats = {}
    for geo in ("fastgeo", "tikz"):
        res, errs = run(cs, geo, geo_dir)
        stats[geo] = {"worst": 0.0, "missing": 0, "errors": len(errs)}
        for i, (name, p1, p2, p3, hard) in enumerate(cs):
            (ox, oy), (hx, hy) = exact(p1, p2, p3)
            scale = max(1.0, abs(ox), abs(oy), abs(hx), abs(hy))
            if i not in res:
                stats[geo]["missing"] += 1
                if geo == "fastgeo":
                    print("THIẾU kết quả:", name); bad += 1
                continue
            v = res[i]
            err = max(abs(v[0] - ox), abs(v[1] - oy), abs(v[2] - hx), abs(v[3] - hy)) / scale
            if not hard:
                stats[geo]["worst"] = max(stats[geo]["worst"], err)
            if geo == "fastgeo" and err > a.tol:
                print(f"SAI {name}: sai số tương đối {err:.2e} > {a.tol:g}"); bad += 1
    for g, s in stats.items():
        print(f"geo={g:8} ca thường: sai số tương đối lớn nhất {s['worst']:.2e}; thiếu {s['missing']}; lỗi TeX {s['errors']}")
    print("KẾT QUẢ:", "ĐẠT" if bad == 0 and stats["fastgeo"]["errors"] == 0 else "KHÔNG ĐẠT")
    return 0 if bad == 0 and stats["fastgeo"]["errors"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

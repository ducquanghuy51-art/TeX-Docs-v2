"""Kiểm tra tương phản WCAG 2.x của bảng màu 4 theme (Phase 2.A.9).

Đọc các bộ giá trị của khoá `vnolympiad / palette` (egmo, springer, aops, classicbw) trong vnolympiad.sty và
tính tỉ lệ tương phản của 4 màu "mực" (olNavy, olCrimson, olTeal, olSlate) so với nền trắng và nền olIvory của
chính theme đó. Ngưỡng 4,5 : 1 (chữ thường).

Dùng:  python -I tools/contrast_check.py      (mã thoát 1 nếu có màu không đạt)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THRESH = 4.5
INK = ["olNavy", "olCrimson", "olTeal", "olSlate"]
THEMES = ["egmo", "springer", "aops", "classicbw"]


def lin(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def lum(rgb):
    r, g, b = (lin(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def parse_palette():
    src = (ROOT / "vnolympiad.sty").read_text(encoding="utf-8")
    per = {}
    for theme in THEMES:
        # khối từ "<theme> .meta:n =" đến trước khoá .meta kế tiếp hoặc "unknown"
        pat = r"\n\s*" + theme + r"\s+\.meta:n\s*=(.*?)(?=\n\s*(?:\w+\s+\.meta:n|unknown))"
        m = re.search(pat, src, re.S)
        assert m, theme
        cols = {}
        for key, model, val in re.findall(
                r"(navy|crimson|teal|slate|ivory|cream)\s*=\s*\{(RGB|gray):([^}]*)\}", m.group(1)):
            if model == "RGB":
                rgb = tuple(int(x) for x in val.split(","))
            else:
                g = round(float(val) * 255)
                rgb = (g, g, g)
            cols["ol" + key.capitalize()] = rgb
        assert len(cols) == 6, (theme, cols)
        per[theme] = cols
    return per


def main():
    pal = parse_palette()
    bad = 0
    print(f"{'theme':10} {'màu':10} {'/trắng':>8} {'/ivory':>8}")
    for theme, cols in pal.items():
        for ink in INK:
            r_w = ratio(cols[ink], (255, 255, 255))
            r_i = ratio(cols[ink], cols["olIvory"])
            ok = min(r_w, r_i) >= THRESH
            bad += not ok
            print(f"{theme:10} {ink:10} {r_w:8.2f} {r_i:8.2f}  {'OK' if ok else 'THẤP < %.1f' % THRESH}")
    print("Kết quả:", "ĐẠT" if not bad else f"{bad} màu không đạt")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

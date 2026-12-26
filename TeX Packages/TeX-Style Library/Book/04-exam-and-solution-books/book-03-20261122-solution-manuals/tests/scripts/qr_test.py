#!/usr/bin/env python3
r"""Kiem thu ma QR cua \smheader voi URL co ky tu dac biet (T5.5 cua ke hoach 01).

Moi truong hop: viet URL DUNG NHU NGUOI DUNG GO trong .tex, bien dich bang pdflatex (2 luot),
ve trang 1 thanh anh, giai ma QR bang OpenCV, so voi chuoi mong doi.

Chay:  python tests/qr_test.py            (can: pdflatex, pdftoppm trong PATH; pip install opencv-python)
Thoat 1 neu co truong hop SAI.
Quy tac go URL: `%` phai la `\%`, `#` phai la `\#` (go tho se loi: `%` la ky tu chu thich cua TeX,
`#` lam hong dinh nghia macro). `~` go tho van dung. Xem README.
"""
import os, shutil, subprocess, sys, tempfile

try:
    import cv2
except ImportError:
    print("Can opencv-python (pip install opencv-python)")
    sys.exit(2)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "tests", "build", "qr")

# (ten, URL go trong .tex, chuoi mong doi sau khi giai ma)
CASES = [
    ("co_ban",        r"https://example.com/video/101",              "https://example.com/video/101"),
    ("tham_so",       r"https://example.com/watch?v=abc123&t=90",    "https://example.com/watch?v=abc123&t=90"),
    ("gach_duoi",     r"https://example.com/a_b_c",                  "https://example.com/a_b_c"),
    ("phan_tram",     r"https://example.com/a\%20b",                 "https://example.com/a%20b"),
    ("thang_rao",     r"https://example.com/page\#top",              "https://example.com/page#top"),
    ("tilde_string",       r"https://example.com/\string~user",           "https://example.com/~user"),
    ("tilde_tho",     r"https://example.com/~user",                  "https://example.com/~user"),
    ("dau_gach_ngang", r"https://example.com/de-thi-2025-toan",      "https://example.com/de-thi-2025-toan"),
    ("dai",           r"https://example.com/" + "x" * 80,            "https://example.com/" + "x" * 80),
]

TEMPLATE = r"""\documentclass{article}
\usepackage{vnsolmanual}
\begin{document}
\smheader{101}{Test QR}{x}{%s}
\end{document}
"""


def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, errors="replace")


def main():
    if os.path.isdir(BUILD):
        shutil.rmtree(BUILD)
    os.makedirs(BUILD)
    det = cv2.QRCodeDetector()
    bad = 0
    for name, typed, expected in CASES:
        d = os.path.join(BUILD, name)
        os.makedirs(d)
        shutil.copy(os.path.join(ROOT, "vnsolmanual.sty"), d)
        with open(os.path.join(d, "t.tex"), "w", encoding="utf-8") as f:
            f.write(TEMPLATE % typed)
        for _ in range(2):
            r = run(["pdflatex", "-interaction=nonstopmode", "t.tex"], d)
        log = open(os.path.join(d, "t.log"), encoding="utf-8", errors="replace").read()
        errs = [l for l in log.splitlines() if l.startswith("!")]
        if not os.path.exists(os.path.join(d, "t.pdf")):
            print(f"{name:16} LOI BIEN DICH (khong co PDF): {errs[:1]}")
            bad += 1
            continue
        run(["pdftoppm", "-r", "220", "-png", "-f", "1", "-l", "1", "t.pdf", "p"], d)
        img = cv2.imread(os.path.join(d, "p-1.png"))
        if img is None:
            print(f"{name:16} khong ve duoc anh")
            bad += 1
            continue
        h, w = img.shape[:2]
        crop = img[: h // 2, w // 2 :]           # QR nam goc tren phai banner
        got, _, _ = det.detectAndDecode(crop)
        if not got:
            got, _, _ = det.detectAndDecode(img)
        status = "DAT " if got == expected and not errs else "SAI "
        if status == "SAI ":
            bad += 1
        extra = f" loi TeX: {errs[0]}" if errs else ""
        print(f"{name:16} {status} typed={typed!r} -> giai ma={got!r}{extra}")
    print(f"{len(CASES)} truong hop, {bad} sai")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

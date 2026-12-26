#!/usr/bin/env python3
"""Biên dịch test-spike-mechanics.tex rồi đo bản xuất để xác nhận các cơ chế LaTeX.

Không cần raw/. Mã thoát: 0 đạt · 1 không đạt · 2 không biên dịch được.
"""

from __future__ import annotations

import re
import sys

sys.dont_write_bytecode = True

import numpy as np
import pymupdf

import build_cases
import measure_probes as mp

FAILURES: list[str] = []


def check(name: str, condition: bool, detail: str) -> None:
    print(f"  [{'ok' if condition else 'HỎNG'}] {name}: {detail}")
    if not condition:
        FAILURES.append(name)


def ink_extent(image: np.ndarray, x0: int, y0: int, x1: int, y1: int) -> tuple[int, int, int, int]:
    dark = image[y0:y1, x0:x1].astype(int).sum(axis=2) < 384
    rows, cols = np.flatnonzero(dark.any(axis=1)), np.flatnonzero(dark.any(axis=0))
    if not len(rows):
        raise mp.MeasureError("vùng đo trống")
    return x0 + int(cols[0]), y0 + int(rows[0]), x0 + int(cols[-1]) + 1, y0 + int(rows[-1]) + 1


def main() -> int:
    try:
        pdf, log = build_cases.compile_case("test-spike-mechanics")
    except build_cases.BuildError as error:
        print(f"Không biên dịch được:\n{error}")
        return mp.EXIT_CONFIG
    with pymupdf.open(pdf) as doc:
        image = mp.render_pdf_page(doc, 0)

    error_sp = int(re.search(r"SPIKE-UERR=(-?\d+)", log).group(1))
    check("đơn vị U: sai số trên cả bề rộng trang", abs(error_sp) <= 1104,
          f"{error_sp} sp = {abs(error_sp) / 65536 / 0.541221:.4f}U")

    x0, y0, x1, y1 = ink_extent(image, 60, 60, 360, 240)
    check("định vị tuyệt đối theo trang",
          max(abs(x0 - 100), abs(y0 - 100), abs(x1 - 300), abs(y1 - 200)) <= 1,
          f"mong 100,100,300,200; đo {x0},{y0},{x1},{y1}")

    below = float(image[204, 700:800].mean())
    far = float(image[240, 700:800].mean())
    check("bóng mờ lệch xuống", below < 250 and far > 253, f"độ sáng dưới mép {below:.1f}, xa mép {far:.1f}")

    bases = []
    for n in range(6):
        expected = 316 + 24 * n
        bases.append(ink_extent(image, 90, expected - 18, 200, expected + 4)[3])
    steps = np.diff(bases)
    check("lưới baseline 24U", abs(bases[0] - 316) <= 1 and (np.abs(steps - 24) <= 1).all()
          and abs((bases[-1] - bases[0]) - 120) <= 1, f"baseline {bases}")

    plain = ink_extent(image, 90, 505, 700, 545)
    faked = ink_extent(image, 90, 565, 700, 605)
    ratio = (faked[2] - faked[0]) / (plain[2] - plain[0])
    check("FakeStretch 1,10", abs(ratio - 1.10) <= 0.012, f"tỉ lệ đo {ratio:.3f}")

    gray = np.abs(image.astype(int) - 115).max(axis=2) <= 12
    rows, cols = np.nonzero(gray[660:760, 60:300])
    if len(rows):
        box = (60 + cols.min(), 660 + rows.min(), 60 + cols.max() + 1, 660 + rows.max() + 1)
        check("tab đè khung tcolorbox: nhô trái 9, cao hơn 7",
              max(abs(box[0] - 91), abs(box[1] - 693), abs(box[2] - 247), abs(box[3] - 726)) <= 2,
              f"mong 91,693,247,726; đo {','.join(str(int(v)) for v in box)}")
    else:
        check("tab đè khung tcolorbox", False, "không thấy tab")

    print("Kết luận: " + ("mọi cơ chế đạt." if not FAILURES else f"{len(FAILURES)} cơ chế KHÔNG ĐẠT."))
    return mp.EXIT_PASS if not FAILURES else mp.EXIT_FAIL


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

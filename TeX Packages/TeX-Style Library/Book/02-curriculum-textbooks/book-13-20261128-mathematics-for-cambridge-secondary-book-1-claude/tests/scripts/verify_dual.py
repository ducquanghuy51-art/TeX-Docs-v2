#!/usr/bin/env python3
"""Nghiệm thu mốc M8: Summary và Consolidation (panel đôi CMP-22B, 23, 24, 25).

A. Hành vi, trên ca thử nội dung tự viết (không cần raw/), gồm các ca PHẢI báo lỗi.
B. Tr.8 và 32–36 so với trang gốc: điểm đo của fixture, rồi baseline (A3) và mép trái (A4) của
   từng đoạn chữ. M8 không chấm bề rộng.

Mã thoát: 0 đạt · 1 không đạt · 77 phần B bị bỏ qua (phần A đạt).
"""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import numpy as np
import pymupdf
from scipy import ndimage

import build_cases
import measure_probes as mp

TARGETS = (8, 32, 33, 34, 35, 36)
ACCENT, PANEL, CHECK = "#015584", "#D9E8AF", "#EAF3D4"
FAILURES: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    print(f"  [{'ok' if condition else 'HỎNG'}] {name}" + (f": {detail}" if detail else ""))
    if not condition:
        FAILURES.append(name)


def mask_of(image: np.ndarray, color: str, tol: int = 14) -> np.ndarray:
    return np.abs(image.astype(int) - mp.hex_to_rgb(color)).sum(axis=2) <= tol


def extent(mask: np.ndarray, x0=0, y0=0, x1=mp.PAGE_W, y1=mp.PAGE_H):
    rows, cols = np.nonzero(mask[y0:y1, x0:x1])
    if not len(rows):
        return None
    return x0 + int(cols.min()), y0 + int(rows.min()), x0 + int(cols.max()) + 1, y0 + int(rows.max()) + 1


def largest(mask: np.ndarray, y0: int = 0):
    labels, count = ndimage.label(mask[y0:])
    if not count:
        return None
    best = int(np.argmax(np.bincount(labels.ravel())[1:])) + 1
    rows, cols = ndimage.find_objects(labels)[best - 1]
    return cols.start, y0 + rows.start, cols.stop, y0 + rows.stop


def near(value, expected, tol=2) -> bool:
    return value is not None and abs(value - expected) <= tol


def text_rows(image, x0, x1, y0, y1) -> list[int]:
    """Đáy mực của từng dòng chữ đen trong một cột."""
    dark = (image[y0:y1, x0:x1].astype(int).sum(axis=2) < 200).any(axis=1)
    rows = np.flatnonzero(dark)
    if not len(rows):
        return []
    return [y0 + int(g[-1]) + 1 for g in np.split(rows, np.flatnonzero(np.diff(rows) > 1) + 1) if len(g) > 6]


def separators(image, x) -> list[float]:
    """Tung độ các nét chấm ngang, dò trong một dải rộng 40U tại hoành độ x."""
    strip = mask_of(image, ACCENT, 200)[:, x:x + 40]
    rows = np.flatnonzero((strip.sum(axis=1) >= 8) & (strip.sum(axis=1) <= 30))
    if not len(rows):
        return []
    return [float(g.mean()) for g in np.split(rows, np.flatnonzero(np.diff(rows) > 1) + 1) if len(g) <= 4]


def button(image, cx, cy) -> bool:
    """Nút tiếp trang: đĩa màu accent đường kính 26 quanh (cx, cy), có tam giác trắng."""
    region = mask_of(image, ACCENT, 90)[cy - 14:cy + 15, cx - 14:cx + 15]
    white = (image[cy - 7:cy + 8, cx - 7:cx + 8].astype(int).sum(axis=2) > 650).sum()
    return region.mean() > 0.45 and white > 15


def check_dual(pages: list[np.ndarray]) -> None:
    one, two, three, four, five = pages
    # ---- khung, vạch chia, hai màu nền (trang chẵn: trái 101)
    frame = extent(mask_of(one, ACCENT, 60), 90, 119, 1100, 800)
    panel, tint = extent(mask_of(one, PANEL), 0, 130), largest(mask_of(one, CHECK), 130)    # dưới dải đầu trang; vùng liền lớn nhất, bỏ viền khử răng cưa
    check("CMP-22B: khung rộng 923 tại mép trái 101", frame is not None and near(frame[0], 100, 2)
          and near(frame[2], 1034, 4), str(frame))
    check("CMP-23: panel trái đến vạch chia 101+637, panel phải đến mép khung",
          panel is not None and tint is not None and near(panel[2], 736, 2) and near(tint[0], 740, 2)
          and near(tint[2], 1020, 3), f"{panel} {tint}")
    divider = mask_of(one, ACCENT, 60)[300:310, 730:746].any(axis=0)
    columns = np.flatnonzero(divider) + 730
    check("CMP-23: vạch chia rộng 4 tại x=738", len(columns) > 0 and near(columns.mean(), 738, 1)
          and 3 <= len(columns) <= 5, str(columns.tolist()))
    tab = extent(mask_of(one, ACCENT, 60), 96, 96, 300, 118)
    check("CMP-22B: tab đặc tại mép trái − 1, đỉnh cao hơn khung 21",
          tab is not None and near(tab[0], 100, 1) and near(tab[1], 100, 2), str(tab))

    # ---- CMP-24: hàng đồng bộ
    # hai dải không có chữ trong ca thử
    left_seps, right_seps = separators(one, 480), separators(one, 930)
    check("CMP-24: ba nét ngăn, chạy qua cả hai panel ở cùng độ cao",
          len(left_seps) == 3 and len(right_seps) == 3
          and all(near(a, b, 1) for a, b in zip(left_seps, right_seps)), f"{left_seps} / {right_seps}")
    if len(left_seps) == 3:
        starts = [229] + [s + 29 for s in left_seps]
        left = text_rows(one, 168, 230, 210, 700)
        right = text_rows(one, 793, 860, 210, 700)
        for i, base in enumerate(starts):
            a = any(near(v, base, 2) for v in left)
            b = any(near(v, base, 2) for v in right)
            check(f"CMP-24: mục {i + 1} hai bên bắt đầu cùng baseline {base:.0f}", a and b, f"trái {left} phải {right}")
        # hàng 1 cao theo bên trái (4 dòng), hàng 2 theo bên phải (5 dòng), hàng 3 theo trị khai 150
        first_top = 229 - 108 + 0
        check("CMP-24: hàng cao theo bên dài hơn",
              near(left_seps[0] - first_top, 108 + 3 * 24 + 10, 2)
              and near(left_seps[1] - left_seps[0], 29 + 4 * 24 + 10, 2), f"{left_seps}")
        check("CMP-24: chiều cao khai lớn hơn nội dung được giữ", near(left_seps[2] - left_seps[1], 150, 2),
              f"{left_seps[2] - left_seps[1]:.1f}")

    # ---- CMP-25: nút theo mảnh
    def bottom_of(image, x0, x1):
        box = extent(mask_of(image, ACCENT, 60), x0, 90, x1, 1400)
        return box[3] if box else 0

    b1 = bottom_of(one, 400, 600)
    check("CMP-25 first: có ▷ trên viền phải, cao hơn đáy 27", button(one, 1022, b1 - 27), f"đáy {b1}")
    check("CMP-25 first: không có ◁", not button(one, 103, 152))
    b2 = bottom_of(two, 300, 600)
    check("CMP-25 middle: có ◁ thấp hơn đỉnh 31", button(two, 86, 132))
    check("CMP-25 middle: có ▷", button(two, 1005, b2 - 27), f"đáy {b2}")
    b3 = bottom_of(three, 400, 600)
    check("CMP-25 last: có ◁, không có ▷", button(three, 103, 132) and not button(three, 1022, b3 - 27), f"đáy {b3}")
    check("khoá bottom cố định đáy khung", near(b3, 600, 2), str(b3))
    check("hộp một mảnh: không nút nào", not button(four, 86, 132)
          and not button(four, 936, bottom_of(four, 300, 600) - 27))

    # ---- kế thừa bề rộng và tỉ lệ
    for label, image, left in (("middle kế thừa 923/637", two, 84), ("last kế thừa 923/637", three, 101)):
        box = extent(mask_of(image, PANEL), 0, 110, mp.PAGE_W, 700)
        tint = extent(mask_of(image, CHECK), 0, 110, mp.PAGE_W, 700)
        check(label, box is not None and tint is not None and near(box[2] - left, 635, 3)
              and near(tint[2] - left, 919, 4), f"{box} {tint}")
    box = extent(mask_of(five, PANEL), 0, 105, mp.PAGE_W, 400)
    tint = extent(mask_of(five, CHECK), 0, 105, mp.PAGE_W, 400)
    check("last sau hộp 854/420 kế thừa 854/420", box is not None and tint is not None
          and near(box[2] - 101, 418, 3) and near(tint[2] - 101, 850, 4), f"{box} {tint}")


ERROR_CASES = {
    "hộp vượt vùng thân": (r"\begin{mcsdual}\mcsPair[1300]{A}{B}\end{mcsdual}", "tràn quá vùng thân"),
    "nội dung cao hơn đáy đã khai": (r"\begin{mcsdual}[bottom=300]\mcsPair[400]{A}{B}\end{mcsdual}", "cao quá đáy"),
    "mảnh tiếp không có mảnh đầu": (r"\begin{mcsdual}[part=last]\mcsPair{A}{B}\end{mcsdual}", "mảnh~đầu|mảnh đầu"),
}


def check_errors() -> None:
    """Mỗi ca phải làm bản dựng dừng với đúng lỗi; biên dịch được là hỏng."""
    folder = mp.PROJECT / "build" / "errors"
    folder.mkdir(parents=True, exist_ok=True)
    for index, (name, (body, expected)) in enumerate(ERROR_CASES.items()):
        source = folder / f"err-dual-{index}.tex"
        source.write_text("\\documentclass{mcs}\n\\begin{document}\n\\setcounter{page}{10}\n" + body
                          + "\n\\end{document}\n", encoding="utf-8")
        import compare_lines as cl
        try:
            cl.compile_calibration(source, source.read_text(encoding="utf-8"))
        except build_cases.BuildError as error:
            text = " ".join(str(error).split())
            check(f"phải báo lỗi: {name}", any(part in text for part in expected.split("|")), text[:150])
        else:
            check(f"phải báo lỗi: {name}", False, "biên dịch được")


def main() -> int:
    print("A. Hành vi")
    try:
        pdf, log = build_cases.compile_case("test-dual-sample")
    except build_cases.BuildError as error:
        check("biên dịch test-dual-sample", False, str(error))
    else:
        noisy = build_cases.dirty_lines(log)
        check("biên dịch sạch test-dual-sample", not noisy, "; ".join(noisy[:4]))
        with pymupdf.open(pdf) as doc:
            check("ca thử có 5 trang", len(doc) == 5, str(len(doc)))
            pages = [mp.render_pdf_page(doc, i) for i in range(len(doc))]
            numbers = [" ".join(doc[i].get_text().split()) for i in range(len(doc))]
        check("hai bên chung dãy số; mảnh tiếp đánh số nối", "5" in numbers[1] and "6" in numbers[2],
              f"{numbers[1][:60]} | {numbers[2][:60]}")
        if len(pages) == 5:
            check_dual(pages)
    check_errors()
    skipped = False
    if "--behaviour-only" not in sys.argv:
        import detect_lines
        skipped = not detect_lines.run_targets(check, TARGETS, widths=False)
    if FAILURES:
        print(f"Kết luận: {len(FAILURES)} kiểm tra HỎNG.")
        return mp.EXIT_FAIL
    if skipped:
        print("Kết luận: phần A đạt; phần B chưa chạy.")
        return mp.EXIT_SKIP
    print("Kết luận: mọi kiểm tra M8 đạt." if "--behaviour-only" not in sys.argv else "Kết luận: phần hành vi đạt.")
    return mp.EXIT_PASS


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

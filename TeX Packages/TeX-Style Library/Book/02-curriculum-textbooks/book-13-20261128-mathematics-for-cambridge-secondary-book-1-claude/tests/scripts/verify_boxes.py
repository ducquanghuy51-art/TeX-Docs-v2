#!/usr/bin/env python3
"""Nghiệm thu mốc M7: hộp chức năng và hình toán.

A. Hành vi, trên ca thử nội dung tự viết (không cần raw/).
B. Tr.19, 23, 24, 28 so với trang gốc: điểm đo của fixture, rồi baseline (A3) và mép trái (A4)
   của từng đoạn chữ. M7 không chấm bề rộng.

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

TARGETS = (19, 23, 24, 28)
FAILURES: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    print(f"  [{'ok' if condition else 'HỎNG'}] {name}" + (f": {detail}" if detail else ""))
    if not condition:
        FAILURES.append(name)


def mask_of(image: np.ndarray, color: str, tol: int = 14) -> np.ndarray:
    return np.abs(image.astype(int) - mp.hex_to_rgb(color)).sum(axis=2) <= tol


def largest(mask: np.ndarray, area: int = 400):
    """Hộp bao (x0, y0, x1, y1) của các vùng liền đủ lớn, lớn nhất trước."""
    labels, _ = ndimage.label(mask)
    found = []
    for i, (rows, cols) in enumerate(ndimage.find_objects(labels), 1):
        size = int((labels[rows, cols] == i).sum())
        if size >= area:
            found.append((size, (cols.start, rows.start, cols.stop, rows.stop)))
    return [box for _, box in sorted(found, reverse=True)]


def extent(mask: np.ndarray, y0: int, y1: int):
    """Hộp bao của mọi điểm trong dải hàng: tab bị biểu tượng chia thành nhiều vùng."""
    rows, cols = np.nonzero(mask[y0:y1])
    if not len(rows):
        return None
    return int(cols.min()), y0 + int(rows.min()), int(cols.max()) + 1, y0 + int(rows.max()) + 1


def ink(image: np.ndarray, x0: int, y0: int, x1: int, y1: int, contrast: int = 150):
    region = image[y0:y1, x0:x1].astype(int)
    background = np.median(region.reshape(-1, 3), axis=0)
    mask = np.abs(region - background).sum(axis=2) > contrast
    rows, cols = np.flatnonzero(mask.any(axis=1)), np.flatnonzero(mask.any(axis=0))
    if not len(rows):
        return None
    return x0 + int(cols[0]), y0 + int(rows[0]), x0 + int(cols[-1]) + 1, y0 + int(rows[-1]) + 1


def near(value, expected, tol=2) -> bool:
    return value is not None and abs(value - expected) <= tol


def line_check(image, name, x, base, width=90) -> None:
    box = ink(image, x - 4, base - 16, x + width, base + 2)
    check(name, box is not None and near(box[0], x) and near(box[3], base, 1), f"mong x={x}, baseline={base}; đo {box}")


def check_geometry(one: np.ndarray, two: np.ndarray) -> None:
    left, top = 84, 116 + 8                         # đỉnh khối = baseline trước + 8
    for label, tab_color, fill, start in (("TECHNOLOGY", "#352065", "#CBC8DD", top),):
        tab = extent(mask_of(one, tab_color), start - 10, start + 36)
        # đĩa biểu tượng cùng màu tab và nhô lên trên: đo mép trên, dưới ở bên phải đĩa
        flat = extent(mask_of(one, tab_color)[:, left + 70:left + 262], start - 10, start + 36)
        if tab and flat:
            tab = (tab[0], flat[1], tab[2], flat[3])
        body = largest(mask_of(one, fill))
        check(f"CMP-33 {label}: tab tại mép cột, rộng 278, cao 36",
              tab is not None and near(tab[0], left, 1) and near(tab[2] - tab[0], 278, 1)
              and near(tab[1], start, 1) and near(tab[3], start + 36, 1), str(tab))
        check(f"CMP-33 {label}: thân rộng một cột, bắt đầu ngay dưới tab",
              bool(body) and near(body[0][0], left, 1) and near(body[0][2] - body[0][0], 442, 1)
              and near(body[0][1], start + 36, 1), str(body[:1]))
        # vành trắng của biểu tượng nhô lên trên tab; tâm tại (+37, +18,5)
        ring = one[start + 18 - 23, left + 37]
        check("CMP-33: biểu tượng có vành trắng, tâm tại (+37, +18)", int(ring.sum()) > 730, str(ring.tolist()))
        title = ink(one, left + 66, start + 4, left + 270, start + 33, 200)
        check("CMP-33: tên hộp tại +74, baseline = đỉnh tab + 28",
              title is not None and near(title[0], left + 74) and near(title[3], start + 28, 1), str(title))
        line_check(one, "CMP-33: dòng đầu tại +18, baseline = đỉnh tab + 65", left + 18, start + 65)
        line_check(one, "CMP-33: đoạn kế cách 22 + 6", left + 18, start + 93)
        if body:
            check("CMP-33: hộp tự co, đáy = baseline cuối + 19", near(body[0][3], start + 93 + 19, 1), str(body[0]))
        url = one[start + 93 - 15:start + 94, left + 16:left + 80].astype(int)
        check("CMP-33: địa chỉ web màu COL-15",
              int((np.abs(url - mp.hex_to_rgb("#352065")).sum(axis=2) < 90).sum()) > 20)
        shadow = one[(body[0][3] + 2) if body else 0, left + 200]
        check("FX-01: có bóng đổ dưới thân hộp", 150 < int(shadow.sum()) < 740, str(shadow.tolist()))

    invest = largest(mask_of(one, "#D0E6F1"))
    check("CMP-33 INVESTIGATION: nền riêng, rộng một cột", bool(invest) and near(invest[0][2] - invest[0][0], 442, 1),
          str(invest[:1]))
    if invest:
        y0 = invest[0][1] - 36
        line_check(one, "ý con trong hộp: nhãn tại +18", left + 18, y0 + 65, 20)
        line_check(one, "ý con trong hộp: chữ tại +53", left + 53, y0 + 65)
        line_check(one, "ý con trong hộp: dòng nối treo thẳng chữ", left + 53, y0 + 87)

    # CMP-35: hàng có phím không làm giãn dòng
    rows = np.flatnonzero((one[:, left:left + 36].astype(int).sum(axis=2) < 250).any(axis=1))
    rows = rows[rows > (invest[0][3] if invest else 400)]
    groups = np.split(rows, np.flatnonzero(np.diff(rows) > 1) + 1) if len(rows) else []
    bottoms = [int(g[-1]) + 1 for g in groups if len(g) > 8]
    check("CMP-35: phím cao hơn chữ nhưng không làm giãn dòng",
          len(bottoms) >= 2 and near(bottoms[1] - bottoms[0], 36, 1), f"baseline {bottoms}")
    if bottoms:
        base = bottoms[0]
        # cửa sổ chỉ chứa phím: bỏ hai cụm chữ hai bên
        columns = (one[base - 24:base + 12, left:left + 130].astype(int).sum(axis=2) < 500).any(axis=0)
        edges = np.flatnonzero(np.diff(np.r_[0, columns.astype(int), 0]))
        runs = [(a + left, b + left) for a, b in zip(edges[::2], edges[1::2]) if 20 <= b - a <= 28]
        key = ink(one, runs[0][0] - 1, base - 24, runs[0][1] + 1, base + 12) if runs else None
        check("CMP-35: phím 24×24, từ baseline-17 đến baseline+7",
              key is not None and near(key[2] - key[0], 24, 2) and near(key[1], base - 17, 1)
              and near(key[3], base + 7, 1), str(key))

    clip = largest(mask_of(one, "#E9E5E4", 6))
    check("CMP-34: mẩu báo rộng một cột", bool(clip) and near(clip[0][0], 561, 1) and near(clip[0][2], 1003, 1), str(clip[:1]))
    if clip:
        x0, _, x1, y1 = clip[0]
        column = mask_of(one, "#E9E5E4", 6)[clip[0][1]:y1, x0 + 2:x1 - 2]
        depth = np.array([np.flatnonzero(c)[-1] if c.any() else 0 for c in column.T])
        check("CMP-34: mép dưới gồ ghề như giấy xé", int(depth.max() - depth.min()) >= 6, f"chênh {depth.max() - depth.min()}")

    # CMP-31: bóng 600..760 × 1250..1300, hai dòng canh giữa
    border = ink(one, 585, 1240, 780, 1299, 200)
    check("CMP-31: khung bóng đúng toạ độ trang", border is not None and near(border[0], 600, 1)
          and near(border[2], 760, 1) and near(border[1], 1250, 1), str(border))
    first, second = ink(one, 606, 1255, 754, 1269), ink(one, 606, 1276, 754, 1289)
    check("CMP-31: hai dòng canh giữa, cách nhau 20", first is not None and second is not None
          and near((first[0] + first[2]) / 2, 680, 2) and near((second[0] + second[2]) / 2, 680, 2)
          and near(second[3] - first[3], 20, 1), f"{first} {second}")
    tail = ink(one, 645, 1305, 680, 1340, 200)
    check("CMP-31: đuôi bóng chĩa tới điểm khai", tail is not None and near(tail[3], 1330, 3), str(tail))

    teal = largest(mask_of(one, "#B7DDC8"), 200)
    cells = mask_of(one, "#B7DDC8")
    ys, xs = np.nonzero(cells)
    check("CMP-30: lưới 3×3 ô cạnh 40", bool(teal) and near(xs.max() - xs.min() + 1, 120, 4)
          and near(ys.max() - ys.min() + 1, 120, 4), f"{xs.max() - xs.min() + 1}×{ys.max() - ys.min() + 1}" if len(xs) else "")

    # trang 2: hộp rộng cả khối chữ, tab giữ bề rộng
    tab = extent(mask_of(two, "#D22C30"), 95, 134)
    body = largest(mask_of(two, "#F6DCCF"))
    check("CMP-33 ACTIVITY full: thân rộng 919", bool(body) and near(body[0][0], 101, 1) and near(body[0][2], 1020, 1), str(body[:1]))
    check("CMP-33 full: tab vẫn rộng 278", tab is not None and near(tab[2] - tab[0], 278, 1)
          and near(tab[0], 101, 1), str(tab))


def main() -> int:
    print("A. Hành vi")
    try:
        pdf, log = build_cases.compile_case("test-boxes-sample")
    except build_cases.BuildError as error:
        check("biên dịch test-boxes-sample", False, str(error))
    else:
        noisy = build_cases.dirty_lines(log)
        check("biên dịch sạch test-boxes-sample", not noisy, "; ".join(noisy[:4]))
        with pymupdf.open(pdf) as doc:
            check("ca thử có 2 trang", len(doc) == 2, str(len(doc)))
            pages = [mp.render_pdf_page(doc, i) for i in range(len(doc))]
            second = " ".join(doc[len(doc) - 1].get_text().split())
        check("CMP-33: ý đánh số trong hộp Activity giữ nhãn tác giả", "1 HHH" in second, second[:80])
        if len(pages) >= 2:
            check_geometry(pages[0], pages[1])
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
    print("Kết luận: mọi kiểm tra M7 đạt." if "--behaviour-only" not in sys.argv else "Kết luận: phần hành vi đạt.")
    return mp.EXIT_PASS


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

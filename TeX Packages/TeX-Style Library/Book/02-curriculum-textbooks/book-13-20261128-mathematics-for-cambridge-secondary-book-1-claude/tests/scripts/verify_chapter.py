#!/usr/bin/env python3
"""Nghiệm thu mốc M6: thành phần nội dung chương.

A. Hành vi, trên ca thử nội dung tự viết (không cần raw/).
B. Từng trang đích so với trang gốc, bằng cách tự dò dòng chữ (detect_lines.py).
   Cần raw/ và nguồn chép nguyên văn raw/calibration/calib-page-<số>.tex (không commit).

Mã thoát: 0 đạt · 1 không đạt · 77 phần B bị bỏ qua (phần A đạt).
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
GRAY, ACCENT, TABLE_DARK, TABLE_LIGHT = "#E3DEDB", "#015584", "#8AC5DD", "#C2DFED"


def check(name: str, condition: bool, detail: str = "") -> None:
    print(f"  [{'ok' if condition else 'HỎNG'}] {name}" + (f": {detail}" if detail else ""))
    if not condition:
        FAILURES.append(name)


def color_mask(image: np.ndarray, color: str, tol: int = 12) -> np.ndarray:
    return np.abs(image.astype(int) - mp.hex_to_rgb(color)).sum(axis=2) <= tol


def regions(mask: np.ndarray, min_area: int = 2000) -> list[tuple[int, int, int, int]]:
    """Hộp bao các vùng liền (x0, y0, x1, y1), sắp theo cột rồi theo y."""
    from scipy import ndimage
    labels, _ = ndimage.label(mask)
    out = []
    for i, (rows, cols) in enumerate(ndimage.find_objects(labels), 1):
        if (labels[rows, cols] == i).sum() >= min_area:
            out.append((cols.start, rows.start, cols.stop, rows.stop))
    return sorted(out)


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


def line_check(image, name, x, base, left_pad=4, width=40) -> None:
    box = ink(image, x - left_pad, base - 17, x + width, base + 2)
    check(name, box is not None and near(box[0], x) and near(box[3], base, 1), f"mong x={x}, baseline={base}; đo {box}")


def check_numbering(doc) -> None:
    text = [re.sub(r"EXAMPLE ?(?=\d)", "EXAMPLE ", " ".join(doc[i].get_text().split()))
            for i in range(len(doc))]
    check("ca thử có 3 trang", len(text) == 3, str(len(text)))
    one, two, three = (text + ["", "", ""])[:3]
    check("Exercise đánh chữ liên tục theo chương (3A, 3B)", "Exercise 3A" in one and "Exercise 3B" in one)
    check("mảnh tiếp không lặp tiêu đề Exercise", "Exercise" not in two, two[:80])
    check("Example đánh số liên tục qua trang", "EXAMPLE 1" in one and "EXAMPLE 2" in two)
    check("sang chương mới: Exercise về 4A, Example về 1", "Exercise 4A" in three and "EXAMPLE 1" in three, three[:90])
    check("mục đánh số theo chương", "3.1" in one and "3.2" in one)
    words = {i: [w for w in doc[i].get_text("words")] for i in range(len(doc))}
    unit = 210 / 25.4 * 72 / mp.PAGE_W

    def numbers(page, x_max):
        return [w[4] for w in sorted(words[page], key=lambda w: (w[1], w[0]))
                if w[4].isdigit() and w[2] / unit <= x_max]
    # Trang 1, cột trái: câu 1,2 và hộp 3,4. Trang 2: mảnh tiếp của bài 3B đánh câu 2.
    check("số câu chạy 1-4 trong một bài (gồm hai câu đóng hộp)", numbers(0, 150)[:4] == ["1", "2", "3", "4"],
          str(numbers(0, 150)))
    check("mảnh tiếp giữ số câu đang đếm (câu 2 của bài 3B)", "2" in numbers(1, 150), str(numbers(1, 150)))
    check("bài mới đánh lại từ câu 1", "1" in numbers(2, 150), str(numbers(2, 150)))


def check_geometry(pages: list[np.ndarray]) -> None:
    one, two = pages[0], pages[1]
    left, right = 84, 561
    # ---- CMP-32
    line_check(one, "CMP-32: số mục tại mép cột, baseline 116", left, 116)
    # chữ rất đậm: cửa sổ rộng để trung vị vẫn là màu nền
    line_check(one, "CMP-32: tên tại +73", left + 73, 116, width=150)
    line_check(one, "thân cách tiêu đề 30", left, 146)
    second = ink(one, right - 4, 125, right + 440, 150)
    check("CMP-32: tên dài xuống dòng, treo thẳng +73", second is not None and near(second[0], right + 73), str(second))

    # ---- CMP-27
    gray = regions(color_mask(one, GRAY))
    check("hai khối bài tập nền xám", len(gray) == 2, str(gray))
    if len(gray) == 2:
        x0, y0, x1, y1 = gray[0]
        check("CMP-27: rộng đúng một cột (442)", near(x0, left, 1) and near(x1 - x0, 442, 1), f"{gray[0]}")
        title = ink(one, x0 + 4, y0 + 10, x0 + 300, y0 + 36)
        check("CMP-27: tiêu đề thụt 17, baseline = đỉnh + 33",
              title is not None and near(title[0], x0 + 17) and near(title[3], y0 + 33, 1), str(title))
        first = y0 + 33 + 30
        number = ink(one, x0 + 10, first - 17, x0 + 45, first + 2)
        check("CMP-28: số một chữ số căn phải tại +28,5, màu accent",
              number is not None and near(number[2], x0 + 28) and color_mask(
                  one[number[1]:number[3], number[0]:number[2]], ACCENT, 120).sum() > 10, str(number))
        line_check(one, "CMP-28: đề bài tại +50", x0 + 50, first)
        line_check(one, "CMP-28: nhãn ý tại +51", x0 + 51, first + 24)
        line_check(one, "CMP-28: chữ ý tại +85", x0 + 85, first + 24)
        line_check(one, "CMP-28: cột thứ hai: nhãn +267", x0 + 267, first + 24)
        line_check(one, "CMP-28: cột thứ hai: chữ +298", x0 + 298, first + 24)
        line_check(one, "CMP-28: hàng ý tiếp theo cách 24", x0 + 85, first + 48)
        line_check(one, "VR-Q: câu kế cách thêm 12", x0 + 50, first + 84)
        line_check(one, "câu đóng hộp 16A không làm giãn dòng", x0 + 50, first + 120)
        line_check(one, "câu đóng hộp 16B không làm giãn dòng", x0 + 50, first + 156)
        bottom = first + 156 + 19
        check("CMP-27: đáy khối = baseline cuối + 19", near(y1, bottom, 1), f"đáy {y1}, mong {bottom}")
        for label, base, filled in (("16A", first + 120, False), ("16B", first + 156, True)):
            area = color_mask(one[base - 19:base + 9, x0 + 14:x0 + 48], ACCENT, 90)
            rows, cols = np.nonzero(area)
            ok = len(cols) > 0 and near(x0 + 14 + cols.min(), x0 + 17, 1) and near(cols.max() - cols.min() + 1, 28, 1)
            share = float(area[rows.min():rows.max() + 1, cols.min():cols.max() + 1].mean()) if len(cols) else 0
            check(f"CMP-{label}: hộp tại +17..45 thay chỗ số câu",
                  ok and (share > 0.55 if filled else share < 0.45), f"tỉ lệ màu {share:.2f}")
        # khối thứ hai: ý nằm cùng dòng với số câu
        x0, y0, _, _ = gray[1]
        line_check(one, "mcsparts[inline]: ý đầu cùng dòng với số câu", x0 + 51, y0 + 63)
        line_check(one, "mcsparts[inline]: ý thứ hai ở dòng kế", x0 + 51, y0 + 87)

    # ---- CMP-22C
    frame = regions(color_mask(one, ACCENT, 60) & (np.arange(mp.PAGE_W)[None, :] >= right - 12), 1500)
    frames = [r for r in frame if r[2] - r[0] > 400 and r[1] > 100]
    check("CMP-22C: thấy khung Example", bool(frames), str(frame))
    if frames:
        x0, y0, x1, y1 = max(frames, key=lambda r: r[3] - r[1])
        check("CMP-22C: khung rộng đúng một cột", near(x0, right, 1) and near(x1, right + 442, 1), f"x {x0}..{x1}")
        frame_top = y0
        # quầng trắng tách tab khỏi khung nên tab là một vùng riêng
        tabs = [r for r in regions(color_mask(one, ACCENT, 60), 300)
                if near(r[0], right - 9, 2) and near(r[1], frame_top - 7, 2)]
        check("CMP-22C: tab nhô trái 9, cao hơn khung 7, rộng 156, cao 33",
              len(tabs) == 1 and near(tabs[0][2] - tabs[0][0], 156, 1) and near(tabs[0][3] - tabs[0][1], 33, 1),
              str(tabs))
        line_check(one, "CMP-22C: dòng đầu = đỉnh khung + 53, thụt 15", right + 15, frame_top + 53)
        dots = np.flatnonzero(color_mask(one[frame_top + 60:y1 - 8, right + 100:right + 300], ACCENT, 140)
                              .sum(axis=1) > 60) + frame_top + 60
        check("đường chấm cách dòng đề 22", len(dots) > 0 and near(float(dots.mean()), frame_top + 53 + 22 - 0, 2),
              f"chấm tại {dots.tolist()}")
        if len(dots):
            row = color_mask(one[dots[0]:dots[0] + 1, right + 14:right + 422], ACCENT, 170)[0]
            starts = np.flatnonzero(np.diff(np.r_[0, row.astype(int)]) == 1)
            check("STR-05: chấm cách đều 4U", len(starts) > 80 and abs(float(np.median(np.diff(starts))) - 4) <= 0.5,
                  f"{len(starts)} chấm")
        line_check(one, "lời giải cách đường chấm 30", right + 15, frame_top + 53 + 22 + 30)
        check("CMP-22C: đáy khung = baseline cuối + 22", near(y1, frame_top + 105 + 22, 2),
              f"đáy {y1}, mong {frame_top + 127}")

    # ---- CMP-14C
    dot_rows = regions(color_mask(one, ACCENT, 90) & (np.arange(mp.PAGE_W)[None, :] < right + 14)
                       & (np.arange(mp.PAGE_W)[None, :] >= right), 12)
    dots14 = [r for r in dot_rows if r[2] - r[0] <= 9 and r[3] - r[1] <= 9]
    check("CMP-14C: hai chấm accent Ø≈7 gần mép cột, cách nhau 24",
          len(dots14) == 2 and near(abs(dots14[1][1] - dots14[0][1]), 24, 1)
          and near(dots14[0][0], right + 4), str(dots14))

    # ---- toán, ô điền, bảng (trang 2)
    base_line = None
    # chỉ nhìn phần dưới khung Example (y > 245) để không lẫn chữ màu accent; nét ô là đen 75%
    blank_like = regions(color_mask(two, "#000000", 300) & (np.arange(mp.PAGE_H)[:, None] > 245), 25)
    squares = [r for r in blank_like if 13 <= r[2] - r[0] <= 17 and 14 <= r[3] - r[1] <= 18 and r[0] < 560]
    check("ô cần điền ≈15x16 (cả trong văn bản và trong toán)", len(squares) == 2, str(squares))
    if squares:
        base_line = squares[0][3] - 2
        marks = [r for r in regions(color_mask(two, "#000000", 520)
                 & (np.arange(mp.PAGE_H)[:, None] >= base_line - 15) & (np.arange(mp.PAGE_H)[:, None] <= base_line - 9)
                 & (np.arange(mp.PAGE_W)[None, :] < 560), 4)]
        short = [r for r in marks if 7 <= r[2] - r[0] <= 10 and r[3] - r[1] <= 3]
        check("GR-14: dấu âm là gạch ngắn ≈8U viết cao ≈12U trên baseline (cả hai chế độ)", len(short) >= 2,
              f"baseline {base_line}, {marks}")
    cells = regions(color_mask(two, TABLE_DARK), 500) + regions(color_mask(two, TABLE_LIGHT), 500)
    dark = regions(color_mask(two, TABLE_DARK), 500)
    light = regions(color_mask(two, TABLE_LIGHT), 500)
    check("CMP-29A: tô xen theo cột, không theo hàng",
          bool(dark) and bool(light) and max(r[2] for r in dark) <= min(r[0] for r in light) + 2
          and len({r[0] for r in dark}) == 1, f"đậm {dark}, nhạt {light}")
    if cells:
        top, bottom = min(r[1] for r in cells), max(r[3] for r in cells)
        check("CMP-29A: hàng cao 29", near(bottom - top, 2 * 29, 2), f"hai hàng cao {bottom - top}")


# ------------------------------------------------------------ B. trang đích

def part_b() -> bool:
    """Trả về False nếu không có gì để so (bỏ qua)."""
    import detect_lines
    return detect_lines.run_targets(check)


def main() -> int:
    print("A. Hành vi")
    try:
        pdf, log = build_cases.compile_case("test-chapter-sample")
    except build_cases.BuildError as error:
        check("biên dịch test-chapter-sample", False, str(error))
    else:
        noisy = build_cases.dirty_lines(log)
        check("biên dịch sạch test-chapter-sample", not noisy, "; ".join(noisy[:4]))
        with pymupdf.open(pdf) as doc:
            check_numbering(doc)
            pages = [mp.render_pdf_page(doc, i) for i in range(len(doc))]
        if len(pages) >= 2:
            check_geometry(pages)
    skipped = False
    if "--behaviour-only" not in sys.argv:
        skipped = not part_b()
    if FAILURES:
        print(f"Kết luận: {len(FAILURES)} kiểm tra HỎNG.")
        return mp.EXIT_FAIL
    if skipped:
        print("Kết luận: phần A đạt; phần B chưa chạy.")
        return mp.EXIT_SKIP
    print("Kết luận: mọi kiểm tra M6 đạt." if "--behaviour-only" not in sys.argv else "Kết luận: phần hành vi đạt.")
    return mp.EXIT_PASS


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

#!/usr/bin/env python3
"""Nghiệm thu mốc M2: class biên dịch sạch, khối chữ đúng lưới, khung trang khớp trang gốc.

Phần so với trang gốc cần raw/; thiếu thì bỏ qua và thoát mã 77.
Mã thoát: 0 đạt · 1 không đạt · 77 phần so trang gốc bị bỏ qua (phần còn lại đạt).
"""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import numpy as np
import pymupdf

import build_cases
import compare_pages
import measure_probes as mp

PAGES = "3,4,5,7,8,9,32,33,37,49,319,320"
FAILURES: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    print(f"  [{'ok' if condition else 'HỎNG'}] {name}" + (f": {detail}" if detail else ""))
    if not condition:
        FAILURES.append(name)


def build(name: str, expect_clean: bool = True):
    try:
        pdf, log = build_cases.compile_case(name)
    except build_cases.BuildError as error:
        check(f"biên dịch {name}", False, str(error))
        return None, ""
    if expect_clean:
        noisy = build_cases.dirty_lines(log)
        check(f"biên dịch sạch {name}", not noisy, "; ".join(noisy[:4]))
    return pdf, log


def page_size_mm(pdf) -> list[tuple[float, float]]:
    with pymupdf.open(pdf) as doc:
        return [(p.rect.width * 25.4 / 72, p.rect.height * 25.4 / 72) for p in doc]


def check_sizes(pdf, width: float, height: float) -> None:
    sizes = page_size_mm(pdf)
    ok = len(sizes) == 12 and all(abs(w - width) < 0.05 and abs(h - height) < 0.05 for w, h in sizes)
    check(f"12 trang khổ {width:g}x{height:g} mm", ok, f"{len(sizes)} trang, trang đầu {sizes[0]}")


def dark_box(image: np.ndarray, x0: int, y0: int, x1: int, y1: int):
    dark = image[y0:y1, x0:x1].astype(int).sum(axis=2) < 384
    rows, cols = np.flatnonzero(dark.any(axis=1)), np.flatnonzero(dark.any(axis=0))
    if not len(rows):
        return None
    return x0 + int(cols[0]), y0 + int(rows[0]), x0 + int(cols[-1]) + 1, y0 + int(rows[-1]) + 1


def check_layout(pdf) -> None:
    with pymupdf.open(pdf) as doc:
        images = [mp.render_pdf_page(doc, i) for i in range(len(doc))]
    check("ca bố cục có 2 trang", len(images) == 2, str(len(images)))
    # \pagestyle{empty}: phần đầu trang và hai góc dưới phải trắng hoàn toàn.
    clean = all((img[0:90].min() > 250) and (img[1405:1444].min() > 250) for img in images)
    check("\\pagestyle{empty} tắt dải, tab và folio", clean)
    for image, side, left, right in ((images[0], "lẻ", 84, 1003), (images[1], "chẵn", 101, 1020)):
        rule = dark_box(image, 0, 1300, mp.PAGE_W, mp.PAGE_H)
        check(f"trang {side}: khối chữ x {left}..{right} (GEO-TEXT)",
              rule is not None and abs(rule[0] - left) <= 1 and abs(rule[2] - right) <= 1, str(rule))
        # Baseline: dòng đầu 116, bốn dòng cách 24, đoạn sau cộng thêm parskip 12.
        expected = [116, 140, 164, 188, 224]
        found = []
        for base in expected:
            box = dark_box(image, left - 10, base - 18, left + 120, base + 4)
            found.append(box[3] if box else None)
        check(f"trang {side}: baseline {expected} (VR-BODY, VR-PAR)",
              all(f is not None and abs(f - e) <= 1 for f, e in zip(found, expected)), str(found))


def check_folio_halo(pdf) -> None:
    """Quầng trắng của folio chỉ thấy được trên nền màu."""
    with pymupdf.open(pdf) as doc:
        image = mp.render_pdf_page(doc, 0)
    for side, lo, hi, expected in (("first", 1018, 1031, 1026), ("last", 1079, 1092, 1084)):
        probe = {"axis": "x", "at": 1386, "from": lo, "to": hi, "side": side, "color": "#FFFFFF", "tol": 40}
        try:
            got = mp.measure_edge(image, probe)
        except mp.MeasureError as error:
            check(f"quầng trắng folio, mép {side}", False, str(error))
            continue
        check(f"quầng trắng folio, mép {side} tại {expected}", abs(got - expected) <= 2, f"đo {got:g}")


def main() -> int:
    print("A. Biên dịch và bố cục")
    frame, _ = build("test-frame-pages")
    small, _ = build("test-frame-pages-195")
    layout, _ = build("test-frame-layout")
    build("test-type-ligatures")   # mọi kiểu chữ phải giữ ligature TeX (-- thành en dash)
    if frame:
        check_sizes(frame, 210, 275)
    if small:
        check_sizes(small, 195, 255)
    if layout:
        check_layout(layout)
    halo, _ = build("test-frame-foliohalo")
    if halo:
        check_folio_halo(halo)
    long_pdf, log = build("test-frame-longtitle", expect_clean=False)
    if long_pdf:
        check("tên quá dài trên tab sinh cảnh báo", "Class mcs Warning" in log)

    print("B. Khung trang so với trang gốc (chỉ nhóm 'frame')")
    skipped = not mp.RAW_PDF.is_file()
    if skipped:
        print("  BỎ QUA: không có tài liệu gốc trong raw/.")
    else:
        for label, pdf in (("210x275", frame), ("195x255", small)):
            if not pdf:
                continue
            out = mp.OUT_DIR / f"frame-{label}"
            code = compare_pages.main(["--out", str(out), "candidate", str(pdf),
                                       "--pages", PAGES, "--only", "frame"])
            check(f"khung trang khổ {label} đạt A1, A2, A7", code == mp.EXIT_PASS, f"mã {code}")

    if FAILURES:
        print(f"Kết luận: {len(FAILURES)} kiểm tra HỎNG.")
        return mp.EXIT_FAIL
    if skipped:
        print("Kết luận: phần A đạt; phần B chưa chạy.")
        return mp.EXIT_SKIP
    print("Kết luận: mọi kiểm tra M2 đạt.")
    return mp.EXIT_PASS


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

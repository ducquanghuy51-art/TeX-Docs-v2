#!/usr/bin/env python3
"""Nghiệm thu mốc M9: trang mở chương (CMP-18…21, 22A, 26).

A. Hành vi, trên ca thử nội dung tự viết (không cần raw/): đổi bộ màu giữa ba chương, tint cập
   nhật đúng; bộ đếm đặt lại; các ca PHẢI báo lỗi.
B. Tr.7, 37, 49 so với trang gốc: điểm đo của fixture, rồi baseline (A3) và mép trái (A4) của
   từng đoạn chữ. M9 không chấm bề rộng. Hoạ tiết, hình số chương và ảnh là asset giữ chỗ, bị che.

Mã thoát: 0 đạt · 1 không đạt · 77 phần B bị bỏ qua (phần A đạt).
"""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import numpy as np
import pymupdf

import build_cases
import compare_lines as cl
import measure_probes as mp

TARGETS = (7, 37, 49)
# base, accent, TINT-PANEL, TINT-CHECK đo trên trang gốc (đặc tả mục 4)
THEMES = {
    7: ("#A8CF3E", "#015584", "#D9E8AF", "#EAF3D4"),
    37: ("#FAA725", "#234CA2", "#FED9A2", None),
    49: ("#5AC6C8", "#B83135", "#BFE5E6", None),
}
FAILURES: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    print(f"  [{'ok' if condition else 'HỎNG'}] {name}" + (f": {detail}" if detail else ""))
    if not condition:
        FAILURES.append(name)


def close(image, x, y, color, tol=6) -> bool:
    """Trung vị một ô 5×5 quanh (x, y) khớp màu trong tol mức mỗi kênh."""
    patch = np.median(image[y - 2:y + 3, x - 2:x + 3].reshape(-1, 3), axis=0)
    return int(np.abs(patch - mp.hex_to_rgb(color)).max()) <= tol


def got(image, x, y) -> str:
    return mp.rgb_to_hex(np.median(image[y - 2:y + 3, x - 2:x + 3].reshape(-1, 3), axis=0))


def extent(image, color, x0, y0, x1, y1, tol=40):
    mask = np.abs(image[y0:y1, x0:x1].astype(int) - mp.hex_to_rgb(color)).sum(axis=2) <= tol
    rows, cols = np.nonzero(mask)
    if not len(rows):
        return None
    return x0 + int(cols.min()), y0 + int(rows.min()), x0 + int(cols.max()) + 1, y0 + int(rows.max()) + 1


def near(value, expected, tol=2) -> bool:
    return value is not None and abs(value - expected) <= tol


def check_page(number: int, image: np.ndarray) -> None:
    base, accent, panel, tint = THEMES[number]
    print(f"  -- trang mở chương {number}")
    check("CMP-18: nền base tràn tới mép giấy", close(image, 6, 700, base) or close(image, 70, 740, base),
          f"{got(image, 70, 740)}")
    check("CMP-19: thẻ trắng trong 84..1003", close(image, 95, 700, "#FFFFFF", 3)
          and close(image, 992, 700, "#FFFFFF", 3) and not close(image, 78, 700, "#FFFFFF", 3))
    check("CMP-22A: nền hộp là TINT-PANEL của bộ màu", close(image, 548, 430 - 90, panel),
          f"mong {panel}, đo {got(image, 548, 340)}")
    frame = extent(image, accent, 100, 400, 1020, 640)
    check("CMP-22A: khung rộng 130..975 màu accent", frame is not None and near(frame[0], 130)
          and near(frame[2], 975), str(frame))
    # bề ngang đo dưới nét khung (bên phải tab còn nét khung ở đỉnh); đỉnh đo riêng
    tab = extent(image, accent, 100, 303, 470, 342)
    top = extent(image, accent, 300, 280, 400, 296)
    check("CMP-22A: tab đặc 117..443, cao hơn khung 7", tab is not None and top is not None
          and near(tab[0], 117) and near(tab[2], 443) and near(top[1], 289), f"{tab} {top}")
    text = image[300:332, 130:260].astype(int).sum(axis=2)
    check("chữ tab màu trắng trên nền accent", int((text > 700).sum()) > 80)
    badge = extent(image, base, 120, 100, 240, 240)
    check("CMP-20: hình giữ chỗ màu base, cao 118 tại x=133", badge is not None and near(badge[0], 133)
          and near(badge[3] - badge[1], 118), str(badge))
    title = extent(image, accent, 190, 160, 960, 240, 90)
    check("CMP-21: tên chương màu accent, baseline 227", title is not None and near(title[3], 227), str(title))
    grey = np.abs(image[640:1000, 500:980].astype(int) - 166).sum(axis=2) <= 6
    rows, cols = np.nonzero(grey)
    highest = 500 + int(np.median(cols[rows == rows.min()])) if len(rows) else None
    check("CMP-26: ảnh giữ chỗ nghiêng theo chiều kim đồng hồ (đỉnh cao nhất ở bên trái)",
          highest is not None and highest < 700, str(highest))
    check("CMP-10: folio theo màu accent", close(image, 1040, 1387, accent), got(image, 1040, 1387))
    if tint:
        check("CMP-23: panel phải của Before you start là TINT-CHECK", close(image, 900, 1220, tint),
              got(image, 900, 1220))
    else:
        check("CMP-23: panel phải nhạt hơn panel trái",
              int(image[1220, 900].astype(int).sum()) > int(image[1220, 300].astype(int).sum()) + 8)


ERROR_CASES = {
    "nội dung hộp cao hơn đáy đã khai": (r"\mcsOpenBox[bottom=400]{300}{A}{B\\B\\B\\B\\B}", "cao quá đáy"),
    "hộp mở chương ra ngoài thẻ trắng": (r"\mcsOpenBox{1340}{A}{B}", "ngoài thẻ"),
}


def check_errors() -> None:
    folder = mp.PROJECT / "build" / "errors"
    folder.mkdir(parents=True, exist_ok=True)
    for index, (name, (body, expected)) in enumerate(ERROR_CASES.items()):
        source = folder / f"err-opener-{index}.tex"
        source.write_text("\\documentclass{mcs}\n\\begin{document}\n\\mcsTheme{ch1}\\setcounter{page}{7}\n"
                          "\\mcsChapterOpener{1}{A}\n" + body + "\n\\end{document}\n", encoding="utf-8")
        try:
            cl.compile_calibration(source, source.read_text(encoding="utf-8"))
        except build_cases.BuildError as error:
            text = " ".join(str(error).split())
            check(f"phải báo lỗi: {name}", expected in text, text[:140])
        else:
            check(f"phải báo lỗi: {name}", False, "biên dịch được")


def main() -> int:
    print("A. Hành vi")
    try:
        pdf, log = build_cases.compile_case("test-opener-sample")
    except build_cases.BuildError as error:
        check("biên dịch test-opener-sample", False, str(error))
    else:
        noisy = build_cases.dirty_lines(log)
        check("biên dịch sạch test-opener-sample", not noisy, "; ".join(noisy[:4]))
        with pymupdf.open(pdf) as doc:
            check("ca thử có 6 trang (mở chương + trang kế, ba chương)", len(doc) == 6, str(len(doc)))
            pages = [mp.render_pdf_page(doc, i) for i in range(len(doc))]
            texts = [" ".join(doc[i].get_text().split()) for i in range(len(doc))]
        if len(pages) == 6:
            for index, number in enumerate(THEMES):
                check_page(number, pages[2 * index])
                following = texts[2 * index + 1]
                chapter = index + 1
                check(f"chương {chapter}: mục và Exercise đánh lại từ đầu",
                      f"{chapter}.1" in following and f"Exercise {chapter}A" in following, following[:80])
                check(f"chương {chapter}: trang sau dùng lại khung trang chương",
                      close(pages[2 * index + 1], 70, 20, THEMES[number][0], 8),
                      got(pages[2 * index + 1], 70, 20))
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
    print("Kết luận: mọi kiểm tra M9 đạt." if "--behaviour-only" not in sys.argv else "Kết luận: phần hành vi đạt.")
    return mp.EXIT_PASS


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

#!/usr/bin/env python3
"""Nghiệm thu mốc M10: chỉ mục (CMP-37, CMP-02B).

A. Hành vi, trên ca thử nội dung tự viết (không cần raw/), gồm các ca PHẢI báo lỗi.
B. Tr.319, 320 so với trang gốc: điểm đo của fixture, rồi từng dòng (A3, A4, A5, A6).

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

TARGETS = (319, 320)
BASE, ACCENT = "#9DB5BE", "#01265A"
FAILURES: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    print(f"  [{'ok' if condition else 'HỎNG'}] {name}" + (f": {detail}" if detail else ""))
    if not condition:
        FAILURES.append(name)


def near(value, expected, tol=2) -> bool:
    return value is not None and abs(value - expected) <= tol


def rows_of(image, x, width=236, y0=96, y1=1340) -> list[tuple[int, int]]:
    """(baseline, thụt từ đầu cột) của từng dòng chữ đen trong một cột. Chữ mẫu không có nét thò."""
    dark = image[y0:y1, x - 4:x + width].astype(int).sum(axis=2) < 330
    rows = np.flatnonzero(dark.any(axis=1))
    if not len(rows):
        return []
    out = []
    for group in np.split(rows, np.flatnonzero(np.diff(rows) > 1) + 1):
        if len(group) >= 6:
            columns = np.flatnonzero(dark[group].any(axis=0))
            out.append((y0 + int(group[-1]) + 1, int(columns[0]) - 4))
    return out


def close(image, x, y, color, tol=8) -> bool:
    patch = np.median(image[y - 2:y + 3, x - 2:x + 3].reshape(-1, 3), axis=0)
    return int(np.abs(patch - mp.hex_to_rgb(color)).max()) <= tol


def check_layout(one: np.ndarray, two: np.ndarray) -> None:
    # ---- CMP-02B
    check("CMP-02B: hộp nền đặc màu accent", close(one, 400, 128, ACCENT))
    check("CMP-02B: quầng màu base quanh hộp", close(one, 300, 103, BASE) and close(one, 86, 129, BASE))
    check("CMP-02B: thanh nối màu base đến 1003", close(one, 700, 129, BASE) and close(one, 998, 129, BASE)
          and close(one, 1010, 129, "#FFFFFF"))
    title = one[108:150, 100:330].astype(int).sum(axis=2)
    check("CMP-02B: chữ trắng trong hộp", int((title > 700).sum()) > 100)
    check("trang chỉ mục không có tab chạy", close(one, 800, 44, BASE) and close(two, 200, 44, BASE))

    # ---- CMP-37, trang lẻ: đầu cột 84, 322, 561, 800
    columns = [rows_of(one, x, y0=180) for x in (84, 322, 561, 800)]
    first = columns[0]
    check("GEO-IDX: dòng đầu bốn cột ở baseline 207, đúng đầu cột",
          all(c and near(c[0][0], 207, 1) and near(c[0][1], 0, 3) for c in columns), str([c[:1] for c in columns]))
    indents = [indent for _, indent in first]
    check("CMP-37: thụt cấp 2 là 16, cấp 3 là 32", len(indents) >= 3 and near(indents[1], 16, 2)
          and near(indents[2], 32, 2), str(indents))
    check("CMP-37: dòng nối tự xuống treo tại +49, chung cho mọi cấp",
          sum(near(i, 49, 2) for i in indents) >= 1, str(indents))
    check("nhịp dòng 20", len(first) >= 3 and near(first[1][0] - first[0][0], 20, 1)
          and near(first[2][0] - first[1][0], 20, 1), str(first[:3]))
    check("bằng đáy: cột có khoảng ngăn kết thúc ở baseline 607",
          all(columns[i] and near(columns[i][-1][0], 607, 1) for i in (0, 1)),
          str([c[-1] for c in columns[:2] if c]))
    gaps = [b - a for (a, _), (b, _) in zip(first, first[1:]) if b - a > 24]
    check("bằng đáy: hai khoảng ngăn nhóm được giãn bằng nhau", len(gaps) == 2 and near(gaps[0], gaps[1], 1), str(gaps))
    check("cột không có khoảng ngăn giữ nhịp thường", len(columns[2]) == 2
          and near(columns[2][1][0], 227, 1), str(columns[2]))
    check("\\mcsindexragged: cột không bị kéo bằng đáy, khoảng ngăn giữ 10",
          len(columns[3]) == 2 and near(columns[3][1][0], 237, 1), str(columns[3]))

    # ---- trang chẵn: đầu cột 101; không khai top thì baseline đầu 111
    even = [rows_of(two, x, y0=94) for x in (101, 339, 578, 817)]
    check("trang tiếp: baseline đầu 111, đầu cột 101, 339, 578, 817",
          all(c and near(c[0][0], 111, 1) and near(c[0][1], 0, 3) for c in even), str([c[:1] for c in even]))
    check("\\\\ trong mục tạo dòng nối tại +49", len(even[0]) >= 3 and near(even[0][2][1], 49, 2), str(even[0]))
    check("không khai bottom: cột cao tự nhiên", len(even[0]) == 4 and near(even[0][3][0], 111 + 3 * 20 + 10, 1),
          str(even[0]))


ERROR_CASES = {
    "cột thấp hơn đáy đã khai": (r"\mcsIndexPage[top=207,bottom=240]{\e\e\e\e}{}{}{}", "thấp hơn đáy"),
    "cột tràn vùng thân": (r"\mcsIndexPage[top=1370]{\e\e\e}{}{}{}", "tràn vùng thân"),
    "cấp mục không tồn tại": (r"\mcsIndexPage{\mcsentry[3]{A}}{}{}{}", "Cấp mục"),
    "kiểu tiêu đề không tồn tại": (r"\mcsHero[solid]{A}", "Kiểu tiêu đề"),
}


def check_errors() -> None:
    folder = mp.PROJECT / "build" / "errors"
    folder.mkdir(parents=True, exist_ok=True)
    for index, (name, (body, expected)) in enumerate(ERROR_CASES.items()):
        source = folder / f"err-index-{index}.tex"
        source.write_text("\\documentclass{mcs}\n\\newcommand\\e{\\mcsentry{A}}\n\\begin{document}\n"
                          "\\mcsTheme{back}\\setcounter{page}{9}\n" + body + "\n\\end{document}\n",
                          encoding="utf-8")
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
        pdf, log = build_cases.compile_case("test-index-sample")
    except build_cases.BuildError as error:
        check("biên dịch test-index-sample", False, str(error))
    else:
        noisy = build_cases.dirty_lines(log)
        check("biên dịch sạch test-index-sample", not noisy, "; ".join(noisy[:4]))
        with pymupdf.open(pdf) as doc:
            check("ca thử có 2 trang", len(doc) == 2, str(len(doc)))
            pages = [mp.render_pdf_page(doc, i) for i in range(len(doc))]
            check("'see also' in nghiêng", any("italic" in f[3].lower() or "Italic" in f[3]
                                               for f in doc[0].get_fonts()))
        if len(pages) == 2:
            check_layout(*pages)
    check_errors()
    skipped = False
    if "--behaviour-only" not in sys.argv:
        import detect_lines
        skipped = not detect_lines.run_targets(check, TARGETS)
    if FAILURES:
        print(f"Kết luận: {len(FAILURES)} kiểm tra HỎNG.")
        return mp.EXIT_FAIL
    if skipped:
        print("Kết luận: phần A đạt; phần B chưa chạy.")
        return mp.EXIT_SKIP
    print("Kết luận: mọi kiểm tra M10 đạt." if "--behaviour-only" not in sys.argv else "Kết luận: phần hành vi đạt.")
    return mp.EXIT_PASS


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

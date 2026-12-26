#!/usr/bin/env python3
"""Nghiệm thu mốc M4: mục lục.

A. Hành vi, trên ca thử nội dung tự viết (không cần raw/).
B. Tr.3-4 so với trang gốc: mọi điểm đo của fixture, rồi so TỪNG DÒNG
   (baseline, điểm bắt đầu, bề rộng tên, số mục, số trang). Cần raw/ và
   raw/calibration/toc-lines.json (nội dung chép nguyên văn, không commit).

Mã thoát: 0 đạt · 1 không đạt · 77 phần B bị bỏ qua (phần A đạt).
"""

from __future__ import annotations

import json
import sys

sys.dont_write_bytecode = True

import numpy as np
import pymupdf

import build_cases
import compare_lines as cl
import compare_pages
import measure_probes as mp
import measure_type as mt

LINES = mp.PROJECT / "raw" / "calibration" / "toc-lines.json"
# Ngoại lệ chỉ ghi vị trí (trang, cột, dòng, đoạn, chỉ số), không chứa chữ của sách.
EXCEPTIONS = mp.PROJECT / "tests" / "fixtures" / "toc-exceptions.json"
GRID = 26.05
COLUMN = 436
SOURCE_NAME = "calib-toc-pages"
FAILURES: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    print(f"  [{'ok' if condition else 'HỎNG'}] {name}" + (f": {detail}" if detail else ""))
    if not condition:
        FAILURES.append(name)


def dark_box(image: np.ndarray, x0: int, y0: int, x1: int, y1: int):
    dark = image[y0:y1, x0:x1].astype(int).sum(axis=2) < 384
    rows, cols = np.flatnonzero(dark.any(axis=1)), np.flatnonzero(dark.any(axis=0))
    if not len(rows):
        return None
    return x0 + int(cols[0]), y0 + int(rows[0]), x0 + int(cols[-1]) + 1, y0 + int(rows[-1]) + 1


# ------------------------------------------------------------ A. hành vi

def check_behaviour(pdf) -> None:
    with pymupdf.open(pdf) as doc:
        pages = [mp.render_pdf_page(doc, i) for i in range(len(doc))]
    check("ca thử có 2 trang", len(pages) == 2, str(len(pages)))

    def row(image, column_x, slot, first, lo, hi):
        base = round(first + slot * GRID)
        return dark_box(image, column_x + lo, base - 18, column_x + hi, base + 2), base

    def near(got, expected, tol=2):
        return got is not None and abs(got - expected) <= tol

    one = pages[0]
    left, right = 84, 84 + COLUMN + 41
    # Cột trái: 0 unit, 1 trống, 2 chương, 3 mục, 4-5 mục dài, 6-7 chương dài, 8 đóng chương.
    unit, base = row(one, left, 0, 205, -10, 200)
    check("baseline dòng đầu trang có tiêu đề = 205", unit is not None and near(unit[3], base, 1), str(unit))
    check("CMP-08 sát lề cột", unit is not None and near(unit[0], left), str(unit))
    gap, base = row(one, left, 1, 205, -10, 440)
    check("khoảng cách khối là một dòng trống", gap is None, str(gap))
    for slot, label, start in ((2, "CMP-05", 47), (3, "CMP-06", 47)):
        name, base = row(one, left, slot, 205, 40, 200)
        check(f"{label}: tên tại +47, đúng lưới", name is not None and near(name[0], left + start) and near(name[3], base, 1),
              str(name))
    wrapped, _ = row(one, left, 5, 205, -10, 300)
    check("mục dài tự xuống dòng, dòng nối thụt +69", wrapped is not None and near(wrapped[0], left + 69), str(wrapped))
    chapter, _ = row(one, left, 7, 205, -10, 300)
    check("chương dài tự xuống dòng, dòng nối thẳng tên (+47)", chapter is not None and near(chapter[0], left + 47),
          str(chapter))
    closing, _ = row(one, left, 8, 205, -10, 200)
    check("CMP-07 thẳng cột tên (+47)", closing is not None and near(closing[0], left + 47), str(closing))
    for slot, what in ((0, "một dòng"), (5, "xuống dòng: số ở dòng cuối"), (7, "chương xuống dòng")):
        number, _ = row(one, left, slot, 205, COLUMN - 40, COLUMN + 12)
        check(f"số trang căn phải sát mép cột ({what})", number is not None and near(number[2], left + COLUMN),
              str(number))
    first_line, _ = row(one, left, 4, 205, COLUMN - 36, COLUMN + 12)
    check("dòng đầu của mục dài không mang số trang và không lấn ô số", first_line is None, str(first_line))
    forced, _ = row(one, right, 1, 205, -10, 300)
    check("ngắt dòng bằng \\\\ cũng thụt +69", forced is not None and near(forced[0], right + 69), str(forced))
    back, _ = row(one, right, 2, 205, -10, 200)
    check("CMP-09 sát lề cột", back is not None and near(back[0], right), str(back))

    two = pages[1]
    cont, base = row(two, 101, 0, 113, 40, 200)
    check("trang chẵn tiếp theo: lề 101, baseline 113", cont is not None and near(cont[0], 101 + 47) and near(cont[3], base, 1),
          str(cont))


# ------------------------------------------------------------ B. so từng dòng

def tex_source(data: dict) -> str:
    commands = {"unit": "\\mcsTocUnit{%(title)s}{%(page)s}", "back": "\\mcsTocBack{%(title)s}{%(page)s}",
                "closing": "\\mcsTocClosing{%(title)s}{%(page)s}",
                "chapter": "\\mcsTocChapter{%(num)s}{%(title)s}{%(page)s}",
                "section": "\\mcsTocSection{%(num)s}{%(title)s}{%(page)s}"}
    out = ["% SINH TỰ ĐỘNG bởi verify_toc.py từ toc-lines.json. Chép nguyên văn từ sách: không commit.",
           r"\documentclass{mcs}", r"\begin{document}", r"\mcsTheme{front}", r"\mcsRunningTitle{Contents}"]
    for page in data["pages"]:
        out += [r"\clearpage", r"\setcounter{page}{%d}" % page["page"],
                r"\pagestyle{mcs-toc-%s}" % ("first" if page["hero"] else "cont")]
        if page["hero"]:
            out.append(r"\mcsHero{%s}" % page["hero"])
        columns = []
        for column in page["columns"]:
            rows = []
            for e in column["entries"]:
                if e["kind"] == "gap":
                    rows.append(r"\mcsTocGap")
                else:
                    title = "\\\\ ".join(mt.tex_escape(t) for t in e["lines"])
                    rows.append(commands[e["kind"]] % {"num": e["num"], "title": title, "page": e["page"]})
            columns.append("\n".join(rows))
        out.append("\\mcsTocPage[%d]{%%\n%s\n}{%%\n%s\n}" % (page["first"], columns[0], columns[1]))
    out.append(r"\end{document}")
    return "\n".join(out) + "\n"


def line_segments(data: dict) -> list[dict]:
    """Mỗi đoạn chữ của hai trang mục lục, với cửa sổ đo suy từ lưới."""
    out = []
    for page in data["pages"]:
        for c, column in enumerate(page["columns"]):
            x, slot = column["x"], 0
            for e in column["entries"]:
                if e["kind"] == "gap":
                    slot += 1
                    continue
                bold = e["kind"] in ("unit", "chapter")
                metric = "A6" if bold else "A5"
                for i, text in enumerate(e["lines"]):
                    base = round(page["first"] + slot * GRID)
                    y0, y1 = base - 18, base + 7
                    indent = 0 if e["kind"] in ("unit", "back") else 47
                    if i and e["kind"] == "section":
                        indent = 69
                    # Số trang slab đậm rộng ≈34U nên ô số của dòng đậm rộng hơn.
                    split = COLUMN - (46 if bold else 34)
                    common = {"page": page["page"], "column": c + 1, "slot": slot, "label": text[:28], "text": text}
                    out.append({**common, "segment": "title", "width": metric,
                                "window": (x + indent - 8, y0, x + split, y1)})
                    if e["num"] and i == 0:
                        out.append({**common, "segment": "label", "window": (x - 8, y0, x + 41, y1)})
                    if i == len(e["lines"]) - 1:
                        # Số trang căn phải nên so mép phải.
                        out.append({**common, "segment": "number", "width": metric, "edge": "end", "bottom": True,
                                    "window": (x + split - 2, y0, x + COLUMN + 12, y1)})
                    slot += 1
    return out


def sensitivity(rows: list[dict]) -> None:
    """Chỉ để tham khảo khi bàn về ngưỡng; kết luận luôn dùng ngưỡng của plan-001."""
    widths = [r for r in rows if r["metric"] in ("A5", "A6") and "gap" in r]
    table = ", ".join(f"{floor:g}U: {sum(abs(r['gap']) <= max(r['share'], floor) + 1e-9 for r in widths)}/{len(widths)}"
                      for floor in (1.0, 1.5, 2.0))
    print(f"  Tham khảo, số đoạn đạt theo ngưỡng sàn bề rộng: {table}")


def part_b() -> None:
    print("B. Tr.3-4 so với trang gốc")
    data = json.loads(LINES.read_text(encoding="utf-8"))
    try:
        pdf, log = cl.compile_calibration(LINES.parent / f"{SOURCE_NAME}.tex", tex_source(data))
    except build_cases.BuildError as error:
        check("biên dịch nguồn hiệu chỉnh", False, str(error))
        return
    noisy = build_cases.dirty_lines(log)
    check("biên dịch sạch nguồn hiệu chỉnh", not noisy, "; ".join(noisy[:4]))
    out = mp.OUT_DIR / "toc"
    code = compare_pages.main(["--out", str(out), "candidate", str(pdf), "--pages", "3,4"])
    check("mọi điểm đo của fixture trên tr.3-4 (không lọc nhóm)", code == mp.EXIT_PASS, f"mã {code}")

    with pymupdf.open(pdf) as doc:
        built = {n: mp.render_pdf_page(doc, i) for i, n in enumerate((3, 4))}
    refs = {n: mp.decode_image(mp.REF_DIR / f"p{n:03d}.png") for n in (3, 4)}
    segments = line_segments(data)
    cl.check_comparator(segments, refs, check)
    rows = cl.compare(segments, refs, built)
    cl.source_noise(segments, refs)
    cl.judge_rows(rows, EXCEPTIONS, out / "lines.json", check)
    sensitivity(rows)
    print(f"  Ảnh chồng và ảnh lệch (A8, cần người duyệt): {out}")


def main() -> int:
    print("A. Hành vi")
    cl.check_exception_rules(check)
    for name, expect_clean in (("test-toc-sample", True), ("test-toc-overflow", False)):
        try:
            pdf, log = build_cases.compile_case(name)
        except build_cases.BuildError as error:
            check(f"biên dịch {name}", False, str(error))
            continue
        if expect_clean:
            noisy = build_cases.dirty_lines(log)
            check(f"biên dịch sạch {name}", not noisy, "; ".join(noisy[:4]))
            check_behaviour(pdf)
        else:
            check("cột tràn sinh cảnh báo", "mục lục tràn" in " ".join(log.split()))
            check("tiêu đề lớn quá rộng sinh cảnh báo", "dài hơn hộp" in " ".join(log.split()))
    skipped = not (mp.RAW_PDF.is_file() and LINES.is_file())
    if skipped:
        print("B. BỎ QUA: thiếu tài liệu gốc hoặc raw/calibration/toc-lines.json.")
    else:
        part_b()
    if FAILURES:
        print(f"Kết luận: {len(FAILURES)} kiểm tra HỎNG.")
        return mp.EXIT_FAIL
    if skipped:
        print("Kết luận: phần A đạt; phần B chưa chạy.")
        return mp.EXIT_SKIP
    print("Kết luận: mọi kiểm tra M4 đạt.")
    return mp.EXIT_PASS


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

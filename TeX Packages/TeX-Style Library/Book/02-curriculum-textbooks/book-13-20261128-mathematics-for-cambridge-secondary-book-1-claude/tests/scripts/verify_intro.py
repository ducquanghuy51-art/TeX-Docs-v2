#!/usr/bin/env python3
"""Nghiệm thu mốc M5: trang giới thiệu (hai cột, dấu đầu dòng, tiêu đề, lời tác giả, hộp số câu).

A. Hành vi, trên ca thử nội dung tự viết (không cần raw/).
B. Tr.5 so với trang gốc: mọi điểm đo của fixture, rồi so từng dòng và từng dấu đầu dòng.
   Cần raw/ và raw/calibration/intro-lines.json (chép nguyên văn, không commit).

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

LINES = mp.PROJECT / "raw" / "calibration" / "intro-lines.json"
# Ngoại lệ chỉ ghi vị trí, không chứa chữ của sách.
EXCEPTIONS = mp.PROJECT / "tests" / "fixtures" / "intro-exceptions.json"
SOURCE_NAME = "calib-intro-page"
INDENT1, INDENT2 = 30, 57
FAILURES: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    print(f"  [{'ok' if condition else 'HỎNG'}] {name}" + (f": {detail}" if detail else ""))
    if not condition:
        FAILURES.append(name)


def ink_box(image: np.ndarray, x0: int, y0: int, x1: int, y1: int):
    """Hộp bao của mọi điểm khác trắng (cả chữ đen lẫn nét màu)."""
    mask = (255 - image[y0:y1, x0:x1].astype(int)).sum(axis=2) > 300
    rows, cols = np.flatnonzero(mask.any(axis=1)), np.flatnonzero(mask.any(axis=0))
    if not len(rows):
        return None
    return x0 + int(cols[0]), y0 + int(rows[0]), x0 + int(cols[-1]) + 1, y0 + int(rows[-1]) + 1


# ------------------------------------------------------------ A. hành vi

def check_behaviour(pdf) -> None:
    with pymupdf.open(pdf) as doc:
        image = mp.render_pdf_page(doc, 0)
    left, right = 84, 561

    def text(column, indent, base):
        return ink_box(image, column + indent - 4, base - 17, column + indent + 30, base + 1)

    def line(name, column, indent, base):
        box = text(column, indent, base)
        check(f"{name}: baseline {base}, thụt {indent}",
              box is not None and abs(box[3] - base) <= 1 and abs(box[0] - (column + indent)) <= 2, str(box))

    line("tiêu đề CMP-11A ở dòng đầu cột", left, 0, 116)
    line("thân cách tiêu đề 30", left, 0, 146)
    line("baseline thân 24", left, 0, 170)
    line("khoảng cách đoạn +15", left, 0, 209)
    line("câu dẫn đến danh sách +12", left, INDENT1, 245)
    line("dòng nối thẳng mép chữ", left, INDENT1, 269)
    line("khoảng cách item +6", left, INDENT1, 299)
    line("cấp 2 thụt 57, hộp số câu không làm giãn dòng", left, INDENT2, 329)
    line("item cấp 2 kế tiếp", left, INDENT2, 359)
    line("trở lại cấp 1", left, INDENT1, 389)
    line("đoạn thường sau danh sách", left, 0, 428)
    line("cột mở đầu bằng danh sách vẫn ở baseline 116", right, INDENT1, 116)
    line("nhãn lời tác giả cách 64", right, 0, 210)
    line("đoạn sau nhãn", right, 0, 249)
    line("chữ ký giữ đúng nhịp đoạn", right, 0, 288)

    ring = ink_box(image, left - 8, 245 - 18, left + 22, 245 + 5)
    check("CMP-13: vòng Ø14 tại mép cột+1, đáy trên baseline",
          ring is not None and abs(ring[0] - (left + 1)) <= 1 and abs(ring[2] - ring[0] - 14) <= 1
          and abs(ring[3] - 245) <= 1, str(ring))
    if ring:
        centre = image[(ring[1] + ring[3]) // 2, (ring[0] + ring[2]) // 2]
        check("CMP-13: vòng rỗng ở giữa", int(centre.sum()) > 700, str(centre.tolist()))
    disc = ink_box(image, left + 24, 329 - 18, left + 46, 329 + 5)
    check("CMP-14A: đĩa đen Ø≈9,5 thẳng mép chữ cấp 1",
          disc is not None and abs(disc[0] - (left + 29)) <= 2 and 9 <= disc[2] - disc[0] <= 11
          and abs((disc[1] + disc[3]) / 2 - 323) <= 1.5, str(disc))

    # Hộp số câu: tìm vùng màu accent trong từng dòng.
    for label, base, depth, filled in (("16A", 299, 5, False), ("16B", 329, 6, True)):
        region = image[base - 24:base + 12, left + 20:left + 300].astype(int)
        accent = np.abs(region - mp.hex_to_rgb("#015584")).sum(axis=2) < 90
        accent[:, :INDENT2 - 20 + 10] = False          # bỏ dấu đầu dòng ở lề
        rows, cols = np.nonzero(accent)
        if not len(rows):
            check(f"CMP-{label}: thấy hộp", False)
            continue
        width, top, bottom = cols.max() - cols.min() + 1, rows.min() + base - 24, rows.max() + base - 24 + 1
        check(f"CMP-{label}: rộng 28, từ baseline-17 đến baseline+{depth}",
              abs(width - 28) <= 1 and abs(top - (base - 17)) <= 1 and abs(bottom - (base + depth)) <= 1,
              f"rộng {width}, y {top}..{bottom}")
        share = accent[rows.min():rows.max() + 1, cols.min():cols.max() + 1].mean()
        check(f"CMP-{label}: {'nền đặc' if filled else 'chỉ có viền'}",
              share > 0.6 if filled else share < 0.45, f"tỉ lệ màu {share:.2f}")


# ------------------------------------------------------------ B. so với tr.5

def tex_source(data: dict) -> str:
    def joined(lines):
        return "\\\\\n".join(text for _, text in lines)

    def items(block):
        out = [r"\begin{mcsbullets}"]
        for item in block["items"]:
            head = "\\mcsFeature{%s} " % item["feature"] if item["feature"] else r"\item "
            out.append(head + joined(item["lines"]))
            if item["sub"]:
                out.append(r"\begin{mcsbullets}")
                out += [r"\item " + joined(lines) for lines in item["sub"]]
                out.append(r"\end{mcsbullets}")
        return "\n".join(out + [r"\end{mcsbullets}"])

    columns = []
    for column in data["columns"]:
        parts = []
        for block in column["blocks"]:
            kind = block["kind"]
            if kind == "adjust":
                parts.append(r"\mcsAdjust{%s}" % block["u"])
            elif kind == "bullets":
                parts.append(items(block))
            elif kind == "heading":
                parts.append(r"\mcsUnitHeading{%s}" % block["lines"][0][1])
            elif kind == "note":
                parts.append(r"\mcsNoteLabel{%s}" % block["lines"][0][1])
            elif kind == "sign":
                parts.append(r"\mcsSignature{%s}" % block["lines"][0][1])
            else:
                parts.append(joined(block["lines"]) + r"\par")
        columns.append("\n".join(parts))
    return "\n".join([
        "% SINH TỰ ĐỘNG bởi verify_intro.py từ intro-lines.json. Chép nguyên văn từ sách: không commit.",
        r"\documentclass{mcs}", r"\begin{document}", r"\mcsTheme{front}", r"\mcsRunningTitle{Introduction}",
        r"\setcounter{page}{%d}\pagestyle{mcs-front}" % data["page"], r"\mcsIntroRhythm",
        "\\mcsColumns{%%\n%s\n}{%%\n%s\n}" % tuple(columns), r"\end{document}"]) + "\n"


def line_segments(data: dict) -> list[dict]:
    """Mỗi dòng chữ và mỗi dấu đầu dòng, với cửa sổ đo quanh baseline đo trên trang gốc."""
    out = []
    for c, column in enumerate(data["columns"], 1):
        x = column["x"]
        right = 548 if c == 1 else 1030
        count = 0

        def add(base, label, indent, metric, segment="title", window=None, bottom=False, above=17, below=6):
            out.append({"page": data["page"], "column": c, "slot": count, "segment": segment,
                        "label": label[:28], "text": label, "width": metric, "bottom": bottom,
                        "window": window or (x + indent - (14 if indent == 0 else 6), base - above, right,
                                             base + below)})

        def text_line(line, indent, metric="A5"):
            nonlocal count
            # Tiêu đề không có dòng phía trên; dòng chứa hộp số câu cao hơn chữ.
            above, below = (20, 8) if metric == "A6" and line[0] < 130 else (18, 8)
            if "mcsQBox" in line[1]:
                above, below = 20, 9
            add(line[0], line[1], indent, metric, above=above, below=below)
            count += 1

        for block in column["blocks"]:
            if block["kind"] == "adjust":
                continue
            if block["kind"] == "bullets":
                for item in block["items"]:
                    first = item["lines"][0]
                    # Vòng tròn: đáy trên baseline, nên đo baseline theo đáy mực.
                    add(first[0], "(vòng)", 0, "A5", "marker", (x - 8, first[0] - 18, x + 22, first[0] + 5), True)
                    label = f"{item['feature']} {first[1]}" if item["feature"] else first[1]
                    text_line([first[0], label], INDENT1)
                    for line in item["lines"][1:]:
                        text_line(line, INDENT1)
                    for sub in item["sub"]:
                        add(sub[0][0], "(đĩa)", 0, "A5", "marker",
                            (x + 24, sub[0][0] - 18, x + 46, sub[0][0] + 5), True)
                        for line in sub:
                            text_line(line, INDENT2)
            else:
                metric = "A6" if block["kind"] in ("heading", "sign") else "A5"
                for line in block["lines"]:
                    text_line(line, 0, metric)
    return out


def part_b() -> None:
    print("B. Tr.5 so với trang gốc")
    data = json.loads(LINES.read_text(encoding="utf-8"))
    try:
        pdf, log = cl.compile_calibration(LINES.parent / f"{SOURCE_NAME}.tex", tex_source(data))
    except build_cases.BuildError as error:
        check("biên dịch nguồn hiệu chỉnh", False, str(error))
        return
    noisy = build_cases.dirty_lines(log)
    check("biên dịch sạch nguồn hiệu chỉnh", not noisy, "; ".join(noisy[:4]))
    out = mp.OUT_DIR / "intro"
    code = compare_pages.main(["--out", str(out), "candidate", str(pdf), "--pages", "5"])
    check("mọi điểm đo của fixture trên tr.5 (không lọc nhóm)", code == mp.EXIT_PASS, f"mã {code}")
    with pymupdf.open(pdf) as doc:
        built = {5: mp.render_pdf_page(doc, 0)}
    refs = {5: mp.decode_image(mp.REF_DIR / "p005.png")}
    segments = line_segments(data)
    cl.check_comparator(segments, refs, check)
    cl.judge_rows(cl.compare(segments, refs, built), EXCEPTIONS, out / "lines.json", check)
    print(f"  Ảnh chồng và ảnh lệch (A8, cần người duyệt): {out}")


def main() -> int:
    print("A. Hành vi")
    cl.check_stray_rule(check)
    try:
        pdf, log = build_cases.compile_case("test-intro-sample")
    except build_cases.BuildError as error:
        check("biên dịch test-intro-sample", False, str(error))
    else:
        noisy = build_cases.dirty_lines(log)
        check("biên dịch sạch test-intro-sample", not noisy, "; ".join(noisy[:4]))
        check_behaviour(pdf)
    skipped = not (mp.RAW_PDF.is_file() and LINES.is_file())
    if skipped:
        print("B. BỎ QUA: thiếu tài liệu gốc hoặc raw/calibration/intro-lines.json.")
    else:
        part_b()
    if FAILURES:
        print(f"Kết luận: {len(FAILURES)} kiểm tra HỎNG.")
        return mp.EXIT_FAIL
    if skipped:
        print("Kết luận: phần A đạt; phần B chưa chạy.")
        return mp.EXIT_SKIP
    print("Kết luận: mọi kiểm tra M5 đạt.")
    return mp.EXIT_PASS


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

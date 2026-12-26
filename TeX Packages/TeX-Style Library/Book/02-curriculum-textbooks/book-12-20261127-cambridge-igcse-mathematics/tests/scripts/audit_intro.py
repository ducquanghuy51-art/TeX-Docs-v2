#!/usr/bin/env python3
"""audit_intro.py -- kiểm Milestone 3 (được audit.py gọi).

So từng dòng của p.vi-viii với PDF mẫu (đọc tại chỗ qua gen_m3_fixture),
khung các hộp lề với reference.json, hàng đợi qua log IGC-SIDE, và rò màu.
"""
import re
import unicodedata

import pdfplumber

import gen_m3_fixture

PAGES = ("vi", "vii", "viii")


def norm(text):
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", text))


def line_at(page, base, lo, hi, tol):
    cs = sorted((c for c in page.chars
                 if abs(page.height - c["matrix"][5] - base) <= tol
                 and lo <= c["x0"] < hi), key=lambda c: c["x0"])
    visible = [c for c in cs if c["text"].strip()]
    return (visible[0]["x0"] if visible else None), norm("".join(c["text"] for c in cs))


def check_lines(ref, pdf, check, tol):
    _, refs = gen_m3_fixture.build()
    if not refs:
        print("  [bỏ qua] không có PDF mẫu: không so được dòng")
        return
    known = ref["m3"]["known_line_mismatch"]
    for index, key in enumerate(PAGES):
        page, data = pdf.pages[index], refs[key]
        left = ref["m3"]["main_left"][key]
        rows = [(b, x, t, left - 0.6, 700) for b, x, t in data["main"]]
        rows += [(b, None, t, 40, 196) for b, t in data["notes"]]
        for base, x, text, lo, hi in rows:
            ox, ours = line_at(page, base, lo, hi, tol)
            ok = ours == norm(text) and (x is None or (ox is not None and abs(ox - x) <= tol))
            if f"{key}@{base:.2f}" in known:
                check("m3-known", not ok, f"{key} b={base}: đã khớp, xoá khỏi danh sách")
            else:
                # chỉ báo vị trí, không in lại chữ của sách mẫu
                check("m3-line", ok, f"{key} baseline {base}: dòng khác mẫu")


def boxes(page):
    out = []
    for obj in page.rects + page.curves + page.lines:
        out.append((obj["x0"], obj["top"], obj["x1"], obj["bottom"]))
    return out


def check_shapes(ref, pdf, check):
    tol = ref["tolerance"]["shape"]
    for index, key in enumerate(PAGES):
        got = boxes(pdf.pages[index])
        for name, want in ref["m3"]["shapes"].get(key, {}).items():
            best = min(got, key=lambda g: max(abs(a - b) for a, b in zip(g, want)))
            error = max(abs(a - b) for a, b in zip(best, want))
            check("m3-shape", error <= tol,
                  f"{key} {name}: {[round(v, 2) for v in best]} != {want}")


def parse_side(log):
    rows = []
    for line in log.splitlines():
        if not line.startswith("IGC-SIDE|"):
            continue
        parts = line.split("|")
        row = {"page": parts[1], "kind": parts[3], "carried": parts[4] == "carried",
               "id": int(parts[2])}
        if not row["carried"]:
            row.update((k, float(v)) for k, v in (p.split("=") for p in parts[4:]))
        rows.append(row)
    return rows


def check_queue(ref, log, check):
    spec, tol = ref["m3"], ref["tolerance"]["shape"]
    gap, bottom = spec["side_gap"], spec["frame_bottom"]
    rows = parse_side(log)
    placed = [r for r in rows if not r["carried"]]
    check("m3-queue", len(placed) >= 12, f"chỉ đặt được {len(placed)} hộp")
    by_page = {}
    for row in placed:
        by_page.setdefault(row["page"], []).append(row)
    for page, items in by_page.items():
        for prev, cur in zip(items, items[1:]):
            check("m3-queue", cur["top"] - prev["bottom"] >= gap - 0.02,
                  f"trang {page}: khe {cur['top'] - prev['bottom']:.2f} < {gap}")
            if cur["top"] > cur["natural"] + 0.02:  # bị đẩy: khe đúng 12.7
                check("m3-queue", abs(cur["top"] - prev["bottom"] - gap) <= 0.02,
                      f"trang {page}: hộp bị đẩy nhưng khe khác {gap}")
        for row in items:
            check("m3-queue", row["bottom"] <= bottom + 0.02,
                  f"trang {page}: hộp vượt đáy khung ({row['bottom']})")
    pushed = [r for r in placed if r["top"] > r["natural"] + 0.02]
    check("m3-queue", len(pushed) >= 3, f"ca ép đụng: chỉ {len(pushed)} hộp bị đẩy")
    # hộp Tip: cao theo số dòng
    heights = sorted(round(r["bottom"] - r["top"], 2) for r in placed if r["kind"] == "tip")
    for lines in spec["tip_lines"]:
        want = spec["tip_height_base"] + 12 * (lines - 1)
        check("m3-tip", any(abs(h - want) <= tol for h in heights),
              f"Tip {lines} dòng: cần cao {want:.2f}, có {heights}")
    # hộp không vừa trang -> sang trang kế đúng một lần, không mất
    moved = [r for r in rows if r["carried"]]
    check("m3-queue", len(moved) >= 1, "ca 4: không có hộp nào sang trang")
    for row in moved:
        after = [r for r in placed if r["id"] == row["id"]]
        check("m3-queue", len(after) == 1 and after[0]["page"] != row["page"],
              f"hộp {row['id']} bị chuyển nhưng không được đặt lại")


def check_colour(ref, pdf, check):
    """Chữ cột chính chỉ được dùng mực COL-01, từ khoá/số mục COL-25 (rò màu)."""
    allowed = [[v / 100 for v in ref["colors_pct"][n]] for n in ("COL01", "COL25")]
    for number, page in enumerate(pdf.pages, 1):
        side_left = min((c["x0"] for c in page.chars if c["x0"] > 190), default=198)
        bad = 0
        for c in page.chars:
            base = page.height - c["matrix"][5]
            size = round(c["size"], 1)
            if not (c["x0"] >= max(side_left, 198) and 75 < base < 740 and size == 10.0
                    and c["text"].strip()):
                continue
            colour = list(c["non_stroking_color"] or ())
            bad += not any(len(colour) == 4 and all(
                abs(a - b) < 0.001 for a, b in zip(colour, ok)) for ok in allowed)
        check("m3-colour", bad == 0, f"trang PDF {number}: {bad} ký tự thân sai màu")


def audit(ref, pdf_path, log, check):
    check("m3-log", "TikZ Warning" not in log and "tikz Warning" not in log,
          "có cảnh báo TikZ")
    check("m3-log", "Package igcse-sidenotes Warning: Side notes left over" not in log,
          "còn hộp lề chưa đặt")
    with pdfplumber.open(pdf_path) as pdf:
        check_lines(ref, pdf, check, ref["tolerance"]["exact"])
        check_shapes(ref, pdf, check)
        check_colour(ref, pdf, check)
    check_queue(ref, log, check)

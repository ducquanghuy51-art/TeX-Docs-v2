#!/usr/bin/env python3
"""audit_content.py -- kiểm Milestone 6 (được audit.py gọi).

So từng đoạn chữ và khung hộp/bảng của p.2, p.4, p.5 với PDF mẫu (đọc tại chỗ),
rồi kiểm các ca ép tải. Ngoại lệ khai báo theo vị trí trong reference.json.
"""
import re
import subprocess
import unicodedata

import pdfplumber
from PIL import Image

import gen_m6_fixture as gen

FOLIOS = ("2", "4", "5")


def norm(text):
    return re.sub(r"[\s_]+", "", unicodedata.normalize("NFKC", text)).replace("−", "-")


def segment_at(page, base, x, text, tol):
    """Đoạn chữ của bản dựng bắt đầu tại (x, base) và mở đầu giống mẫu?"""
    chars = sorted((c for c in page.chars
                    if abs(page.height - c["matrix"][5] - base) <= tol
                    and c["size"] > 6.5 and c["text"].strip() and c["x0"] >= x - 0.6),
                   key=lambda c: c["x0"])
    return (bool(chars) and norm("".join(c["text"] for c in chars)).startswith(norm(text)[:12])
            and abs(chars[0]["x0"] - x) <= tol)


def check_lines(ref, pdf, check):
    spec, tol = ref["m6"], ref["tolerance"]["exact"]
    _, refs = gen.build()
    if not refs:
        print("  [bỏ qua] không có PDF mẫu: không so được p.2, p.4, p.5")
        return
    for index, folio in enumerate(FOLIOS):
        page = pdf.pages[index]
        for base, x, text in refs[folio]:
            if not norm(text):
                continue
            tag = f"{folio}@{base:.2f}@{x:.0f}"
            known = spec["line_exceptions"].get(tag)
            if known is None:
                check("m6-line", segment_at(page, base, x, text, tol),
                      f"{tag}: đoạn khác mẫu")
            else:
                check("m6-known", not segment_at(page, base, x, text, tol),
                      f"{tag}: đã khớp, xoá khỏi danh sách ngoại lệ")


def boxes_of(page):
    return [(o["x0"], o["top"], o["x1"], o["bottom"]) for o in page.rects + page.curves]


def check_shapes(ref, pdf, check):
    """Mọi ô tô của hộp ví dụ, bảng, hộp lề trên mẫu phải có hình tương ứng."""
    tol = ref["tolerance"]["shape"]
    found = sorted(gen.RAW.glob("5.*.pdf"))
    if not found:
        return
    fills = [[v / 100 for v in ref["colors_pct"][n]]
             for n in ("COL13", "COL15", "COL27", "COL28", "COL30")]
    with pdfplumber.open(found[0]) as sample:
        for index, (folio, source) in enumerate(gen.PAGES):
            ours = boxes_of(pdf.pages[index])
            for o in sample.pages[source].rects + sample.pages[source].curves:
                colour = o.get("non_stroking_color") or ()
                if not isinstance(colour, (tuple, list)):  # mực một thành phần
                    colour = ()
                if not (o.get("fill") and len(colour) == 4 and o["width"] > 30
                        and o["height"] > 8 and 55 < o["top"] < 740
                        and any(all(abs(a - b) < 0.003 for a, b in zip(colour, f))
                                for f in fills)):
                    continue
                want = (o["x0"], o["top"], o["x1"], o["bottom"])
                best = min(ours, key=lambda b: max(abs(a - c) for a, c in zip(b, want)))
                error = max(abs(a - b) for a, b in zip(best, want))
                tag = f"{folio}@{want[0]:.0f},{want[1]:.0f}"
                limit = ref["m6"]["shape_exceptions"].get(tag, tol)
                check("m6-shape", error <= limit,
                      f"{tag}: lệch {error:.2f} (mẫu {[round(v, 2) for v in want]})")


def check_shadow(ref, pdf_path, check):
    """ART-SHW: độ sáng ra ngoài mép phải và mép dưới hộp 1 trên p.4."""
    spec = ref["m6"]["shadow"]
    stem = pdf_path.with_name("we-shadow")
    subprocess.run(["pdftoppm", "-r", "144", "-f", "2", "-l", "2", "-singlefile",
                    "-png", str(pdf_path), str(stem)], check=True)
    image = Image.open(str(stem) + ".png").convert("L")
    right, bottom = spec["edge"]
    for name, spots in (("phải", [(right + t + 0.5, 180) for t in range(10)]),
                        ("dưới", [(300, bottom + t + 0.5) for t in range(10)])):
        got = [image.getpixel((int(x * 2), int(y * 2))) for x, y in spots]
        worst = max(abs(a - b) for a, b in zip(got, spec["gray"]))
        check("m6-shadow", worst <= spec["tolerance"],
              f"bóng mép {name}: lệch tối đa {worst} mức xám; {got}")


def has(page, text):
    return norm(text) in norm(page.extract_text() or "")


def white_cells(page):
    return [r for r in page.rects if r["width"] > 100 and r["height"] > 10
            and tuple(r.get("non_stroking_color") or ()) == (0, 0, 0, 0)]


def check_stress(pdf, check):
    check("m6-stress", len(pdf.pages) == 7, f"{len(pdf.pages)} trang != 7")
    if len(pdf.pages) < 7:
        return
    first, moved, exercise, column = pdf.pages[3:7]
    heights = sorted({round(r["height"], 2) for r in white_cells(first)})
    check("m6-stress", any(abs(h - 63.14) < 0.1 for h in heights),
          f"ô 5 dòng phải cao 63.14: {heights}")
    check("m6-stress", any(abs(h - 75) < 0.1 for h in heights),
          f"ô hình phải giữ chiều cao tối thiểu 75: {heights}")
    # BR-23: hộp không vừa sang trang sau nguyên khối
    check("m6-stress", not has(first, "must move") and has(moved, "must move")
          and has(moved, "Worked example 7"), "hộp không vừa phải sang trang kế")
    cells = sorted({round(r["height"], 2) for r in white_cells(moved)})
    check("m6-stress", any(abs(h - 75.14) < 0.1 for h in cells)
          and any(abs(h - 39.14) < 0.1 for h in cells),
          f"hộp chuyển trang phải đủ hai ô 6 và 3 dòng: {cells}")
    # hộp số 332.6 x 20.5, ba phím 21.46, câu số 10, 15 mục năm cột
    frame = [o for o in exercise.rects + exercise.lines
             if abs(o["width"] - 333.1) < 0.7 and o["top"] < 120]
    check("m6-stress", len(frame) >= 2, f"hộp số: {len(frame)} cạnh ngang")
    keys = [o for o in exercise.curves if abs(o["width"] - 21.46) < 0.05]
    check("m6-stress", len(keys) == 3, f"{len(keys)} phím")
    check("m6-stress", has(exercise, "10 tenth question") and has(exercise, "(o)"),
          "câu số 10 hoặc nhãn (o) bị thiếu")
    labels = sorted({round(c["x0"], 1) for c in exercise.chars
                     if c["text"] == "(" and "Bold" in c["fontname"]})
    check("m6-stress", len(labels) == 5, f"15 mục phải xếp 5 cột: {labels}")
    # option column: hộp chỉ rộng bằng cột chính (trang recto)
    spans = [(r["x0"], r["x1"]) for r in column.rects if r["width"] > 300]
    check("m6-stress", any(abs(a - 204.35) < 0.15 and abs(b - 589.37) < 0.15
                           for a, b in spans), f"hộp column: {spans[:3]}")


def check_colour(ref, pdf, check):
    allowed = [[v / 100 for v in ref["colors_pct"][n]] for n in ("COL01", "COL25")]
    for number, page in enumerate(pdf.pages, 1):
        bad = 0
        for c in page.chars:
            if not (c["x0"] > 195 and round(c["size"], 1) == 10.0
                    and "Minion" in c["fontname"] and c["text"].strip()):
                continue
            value = list(c["non_stroking_color"] or ())
            bad += not any(len(value) == 4 and all(
                abs(a - b) < 0.001 for a, b in zip(value, ok)) for ok in allowed)
        check("m6-colour", bad == 0, f"trang PDF {number}: {bad} ký tự thân sai màu")


def audit(ref, pdf_path, log, check):
    noisy = [m for m in re.findall(r"(?:Package|Class) igcse[\w-]* Warning: [^\n]*", log)
             if "PostScript" not in m and "Optional symbol" not in m]
    check("m6-log", not noisy, f"cảnh báo: {noisy[:3]}")
    with pdfplumber.open(pdf_path) as pdf:
        check_lines(ref, pdf, check)
        check_shapes(ref, pdf, check)
        check_colour(ref, pdf, check)
        check_stress(pdf, check)
    check_shadow(ref, pdf_path, check)

#!/usr/bin/env python3
"""audit_chapter.py -- kiểm Milestone 5 (được audit.py gọi): mở đầu chương, tiêu đề.

So từng dòng p.1 và p.22 với PDF mẫu (đọc tại chỗ), khung hộp/Extended/hình với
reference.json, rồi kiểm các ca ép tải và nhịp tiêu đề mục.
"""
import re
import subprocess
import unicodedata
import zlib

import pdfplumber
from PIL import Image

import gen_m5_fixture as gen


def norm(text):
    return re.sub(r"[\s•]+", "", unicodedata.normalize("NFKC", text))


def on_base(page, base, lo=0, hi=700, tol=0.1):
    cs = sorted((c for c in page.chars
                 if abs(page.height - c["matrix"][5] - base) <= tol
                 and lo <= c["x0"] < hi and c["size"] < 100
                 and c["text"].strip() and c["text"] != "•"),
                key=lambda c: c["x0"])
    return cs


def check_lines(ref, pdf, check):
    spec, tol = ref["m5"], ref["tolerance"]["exact"]
    _, refs = gen.build()
    if not refs:
        print("  [bỏ qua] không có PDF mẫu: không so được trang mở đầu chương")
        return
    for index, key in enumerate(("1", "22")):
        page = pdf.pages[index]
        for base, x, text in refs[key]:
            if not norm(text):
                continue
            tag = f"{key}@{base:.2f}" + ("L" if x < 195 else "R")
            chars = on_base(page, base, *((0, 195) if x < 195 else (195, 700)))
            ok = norm("".join(c["text"] for c in chars)) == norm(text)
            check("m5-line", ok, f"{tag}: dòng khác mẫu hoặc sai baseline")
            if ok:
                limit = spec["x_exceptions"].get(tag, tol)
                dx = abs(chars[0]["x0"] - x)
                check("m5-x", dx <= limit, f"{tag}: x lệch {dx:.2f}")


def check_shapes(ref, pdf, check):
    tol = ref["tolerance"]["shape"]
    for index, key in enumerate(("1", "22")):
        page = pdf.pages[index]
        # LuaTeX xuất nét mảnh thành đường kẻ: toạ độ là tim nét, như path của mẫu
        boxes = [(o["x0"], o["top"], o["x1"], o["bottom"])
                 for o in page.rects + page.curves + page.lines]
        for name, want in ref["m5"]["shapes"][key].items():
            if name.startswith("ext-bracket"):
                # mẫu vẽ một đường; bản dựng ghép bốn nét: so khung bao hợp nhất
                parts = [b for b in boxes if b[0] >= want[0] - 0.5 and b[2] <= want[2] + 0.5
                         and b[1] >= want[1] - 0.5 and b[3] <= want[3] + 0.5]
                best = (min(p[0] for p in parts), min(p[1] for p in parts),
                        max(p[2] for p in parts), max(p[3] for p in parts)) if parts else (0,) * 4
            else:
                best = min(boxes, key=lambda b: max(abs(a - c) for a, c in zip(b, want)))
            limit = ref["m5"]["shape_exceptions"].get(f"{key}:{name}", tol)
            error = max(abs(a - b) for a, b in zip(best, want))
            check("m5-shape", error <= limit,
                  f"{key} {name}: {[round(v, 2) for v in best]} != {want}")
    label = [c for c in pdf.pages[1].chars if abs(c["matrix"][1]) > 0.5]
    if label:
        height = pdf.pages[1].height
        got = (label[0]["matrix"][4], height - max(c["matrix"][5] for c in label))
        check("m5-shape", abs(got[0] - 38.02) <= 0.1 and abs(got[1] - 692.87) <= 0.3,
              f"nhãn EXTENDED tại {got[0]:.2f}, {got[1]:.2f}")
    else:
        check("m5-shape", False, "không thấy nhãn EXTENDED")


def check_shadow(ref, pdf_path, check):
    """ART-SH: độ sáng theo từng bp ra ngoài mép phải và mép dưới hình p.22."""
    spec = ref["m5"]["shadow"]
    stem = pdf_path.with_name("shadow")
    subprocess.run(["pdftoppm", "-r", "144", "-f", "2", "-l", "2", "-singlefile",
                    "-png", str(pdf_path), str(stem)], check=True)
    image = Image.open(str(stem) + ".png").convert("L")
    x_edge, y_edge = spec["edge"]
    for name, spots in (("phải", [(x_edge + t, 400) for t in range(14)]),
                        ("dưới", [(400, y_edge + t) for t in range(14)])):
        got = [image.getpixel((int((x + 0.5 * (name == "phải")) * 2),
                               int((y + 0.5 * (name == "dưới")) * 2)))
               for x, y in spots]
        worst = max(abs(a - b) for a, b in zip(got, spec["gray"]))
        check("m5-shadow", worst <= spec["tolerance"],
              f"bóng mép {name}: lệch tối đa {worst} mức xám; {got}")


def check_number(pdf, pdf_path, check):
    """BR-20: số chương rỗng = hai lượt cùng chỗ, lượt đầu chỉ vẽ nét."""
    for index in range(4):
        big = [c for c in pdf.pages[index].chars if c["size"] > 100]
        spots = {(round(c["x0"], 2), round(c["top"], 2)) for c in big}
        check("m5-num", big and len(big) == 2 * len(spots),
              f"trang {index + 1}: {len(big)} ký tự số, {len(spots)} vị trí")
    data = pdf_path.read_bytes()
    streams = []
    for match in re.finditer(rb"stream\r?\n(.*?)endstream", data, re.S):
        try:
            streams.append(zlib.decompressobj().decompress(match.group(1)))
        except zlib.error:
            pass
    strokes = sum(s.count(b"1 Tr 1.99") + s.count(b"1 Tr 2") for s in streams)
    check("m5-num", strokes >= 4, f"chỉ thấy {strokes} lượt vẽ nét (1 Tr)")


def check_colour(ref, pdf, check):
    """Chữ thân 10 pt chỉ được dùng COL-01 hoặc COL-25 (bắt lỗi rò màu)."""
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
        check("m5-colour", bad == 0, f"trang PDF {number}: {bad} ký tự thân sai màu")


def check_stress(ref, pdf, check):
    spec, tol = ref["m5"], ref["tolerance"]["exact"]
    check("m5-stress", len(pdf.pages) == 6, f"{len(pdf.pages)} trang != 6")
    if len(pdf.pages) < 6:
        return
    # ca 2: 13 từ khoá -> đáy thân hộp 411.14..411.25
    bottoms = [o["bottom"] for o in pdf.pages[2].rects if abs(o["top"] - 219.16) < 0.1]
    check("m5-stress", bottoms and abs(bottoms[0] - spec["kw13_bottom"]) <= 0.15,
          f"hộp 13 từ khoá: đáy {bottoms}")
    # ca 3: số hai chữ số không vượt cột lề, không đè tiêu đề
    page = pdf.pages[3]
    right = max(c["x0"] + c["adv"] for c in page.chars if c["size"] > 100)
    title = min(c["x0"] for c in page.chars if abs(c["size"] - 45.36) < 0.1)
    check("m5-stress", right <= 48.19 + 136.23 + 0.2 and right < title,
          f"số chương 10: mép phải {right:.2f}, tiêu đề {title:.2f}")
    # ca 4: [trang, baseline tiêu đề, baseline dòng thân kế]
    for number, base, following in spec["headings"]:
        page = pdf.pages[number - 1]
        check("m5-heading", bool(on_base(page, base)), f"trang {number}: không có tiêu đề ở {base}")
        check("m5-heading", bool(on_base(page, following)),
              f"trang {number}: dòng sau tiêu đề không ở {following}")
    for number, base, edge in spec["section_numbers"]:
        chars = [c for c in on_base(pdf.pages[number - 1], base)
                 if "Condensed" in c["fontname"]]
        check("m5-heading", chars and abs(chars[-1]["x1"] - edge) <= tol,
              f"trang {number}: số mục canh {chars and round(chars[-1]['x1'], 2)} != {edge}")


def audit(ref, pdf_path, log, check):
    check("m5-log", "Package igcse" not in log.replace("Package igcse Warning: File", "")
          .replace("Package igcse Warning: Optional", ""), "có cảnh báo từ module igcse")
    with pdfplumber.open(pdf_path) as pdf:
        check_lines(ref, pdf, check)
        check_shapes(ref, pdf, check)
        check_number(pdf, pdf_path, check)
        check_colour(ref, pdf, check)
        check_stress(ref, pdf, check)
    check_shadow(ref, pdf_path, check)

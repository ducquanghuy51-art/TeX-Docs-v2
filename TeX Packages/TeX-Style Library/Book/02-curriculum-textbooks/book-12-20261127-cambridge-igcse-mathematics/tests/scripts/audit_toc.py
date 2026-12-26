#!/usr/bin/env python3
"""audit_toc.py -- kiểm Milestone 4 (được audit.py gọi): mục lục.

So từng dòng và đường kẻ Unit của p.iii-v với PDF mẫu (đọc tại chỗ), rồi kiểm
các ca ép tải và dữ liệu giữ chỗ. Ngoại lệ khai báo trong reference.json.
"""
import re
import unicodedata

import pdfplumber

import gen_m4_fixture as gen

KEYS = ("iii", "iv", "v")
SPLIT = (355, 350, 10000)


def norm(text):
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", text))


def colour(chars):
    first = next(c for c in chars if c["text"].strip())
    value = list(first["non_stroking_color"])
    # mẫu ghi mực đen một thành phần: giá trị là lượng mực (1.0 = đen, H-14)
    return [0, 0, 0, value[0]] if len(value) == 1 else value


def unit_rules(page):
    found = [o for o in page.lines + page.rects
             if o["x1"] - o["x0"] > 300 and 55 < o["top"] < 750]
    out = []
    for o in sorted(found, key=lambda o: o["top"]):
        if o["height"] > 0:
            out.append((o["x0"], o["x1"], (o["top"] + o["bottom"]) / 2,
                        o["height"], o["non_stroking_color"]))
        else:
            out.append((o["x0"], o["x1"], o["top"], o["linewidth"], o["stroking_color"]))
    return out


def check_pages(ref, pdf, check):
    spec, tol = ref["m4"], ref["tolerance"]["exact"]
    _, refs = gen.build()
    if not refs:
        print("  [bỏ qua] không có PDF mẫu: không so được mục lục")
        return
    worst = {"x": 0.0, "y": 0.0, "medium": 0.0, "bold": 0.0}
    with pdfplumber.open(sorted(gen.RAW.glob("1.*.pdf"))[0]) as sample:
        for index, key in enumerate(KEYS):
            ours = gen.page_lines(pdf.pages[index], SPLIT[index])
            check("m4-line", len(ours) == len(refs[index]),
                  f"{key}: {len(ours)} dòng, mẫu {len(refs[index])}")
            used = set()
            for line in refs[index]:
                tag = f"{key}@{line['base']:.2f}"
                found = [(abs(o["base"] - line["base"]), n) for n, o in enumerate(ours)
                         if n not in used and o["second"] == line["second"]
                         and norm(o["text"]) == norm(line["text"])]
                if not found:
                    check("m4-line", False, f"{tag}: thiếu dòng")
                    continue
                n = min(found)[1]
                used.add(n)
                mine = ours[n]
                dx, dy = abs(mine["x"] - line["x"]), abs(mine["base"] - line["base"])
                width = abs((mine["x1"] - mine["x"]) - (line["x1"] - line["x"]))
                limit_x = spec["x_exceptions"].get(
                    tag, spec["x_exceptions"].get(key + "@*", tol))
                check("m4-x", dx <= limit_x, f"{tag}: x lệch {dx:.2f}")
                check("m4-y", dy <= spec["y_tolerance"], f"{tag}: y lệch {dy:.2f}")
                medium = "Medium" in line["font"] or "Italic" in line["font"]
                limit_w = spec["width_medium"] if medium else spec["width_bold"]
                limit_w = spec["width_exceptions"].get(tag, limit_w)
                check("m4-width", width <= limit_w, f"{tag}: bề rộng lệch {width:.2f}")
                check("m4-colour", all(abs(a - b) < 0.002 for a, b in
                                       zip(colour(mine["chars"]), colour(line["chars"]))),
                      f"{tag}: màu khác mẫu")
                if limit_x == tol:
                    worst["x"] = max(worst["x"], dx)
                worst["y"] = max(worst["y"], dy)
                if tag not in spec["width_exceptions"]:
                    kind = "medium" if medium else "bold"
                    worst[kind] = max(worst[kind], width)
            want, got = unit_rules(sample.pages[index]), unit_rules(pdf.pages[index])
            want = [r for r in want if r[3] > 1.5]
            got = [r for r in got if r[3] > 1.5]
            check("m4-rule", len(got) == len(want), f"{key}: {len(got)}/{len(want)} rule")
            for number, (a, b) in enumerate(zip(got, want)):
                tag = f"{key}#{number}"
                limit = spec["rule_x0_exceptions"].get(tag, tol)
                check("m4-rule", abs(a[0] - b[0]) <= limit,
                      f"{tag}: x0 {a[0]:.2f} != {b[0]:.2f}")
                check("m4-rule", abs(a[1] - b[1]) <= tol, f"{tag}: x1 {a[1]:.2f}")
                check("m4-rule", abs(a[2] - b[2]) <= spec["y_tolerance"],
                      f"{tag}: y {a[2]:.2f} != {b[2]:.2f}")
                check("m4-rule", abs(a[3] - b[3]) <= 0.01, f"{tag}: dày {a[3]}")
                check("m4-rule", all(abs(p - q) < 0.002 for p, q in zip(a[4], b[4])),
                      f"{tag}: màu")
    print("  mục lục, lệch lớn nhất: x %.2f (trừ ngoại lệ), y %.2f, rộng Bold %.2f,"
          " rộng Medium %.2f" % (worst["x"], worst["y"], worst["bold"], worst["medium"]))


def starts(page, base):
    """x của ký tự đầu mỗi cụm chữ trên một baseline."""
    cs = sorted((c for c in page.chars if c["text"].strip()
                 and abs(page.height - c["matrix"][5] - base) < 0.1),
                key=lambda c: c["x0"])
    return [c["x0"] for i, c in enumerate(cs)
            if i == 0 or c["x0"] - cs[i - 1]["x1"] > 8]


def check_stress(ref, pdf, log, check):
    geo = ref["m4"]["geometry"]
    check("m4-stress", len(pdf.pages) == 8, f"{len(pdf.pages)} trang != 8")
    if len(pdf.pages) < 8:
        return
    # dữ liệu giữ chỗ (trang 4..6): đủ 24 chương, 108 mục
    # PDF của TeX không có ký tự dấu cách: so chuỗi đã bỏ khoảng trắng
    text = "\n".join(norm(p.extract_text()) for p in pdf.pages[3:6])
    chapters = len(re.findall(r"Chaptertitle\d+", text))
    sections = len(re.findall(r"Sectiontitle", text))
    check("m4-stress", (chapters, sections) == (24, 108),
          f"dữ liệu giữ chỗ: {chapters} chương, {sections} mục")
    # ca 2, trang 7 (verso, folio 4): hanging 26.0 (>= 10) và 21.0 (< 10)
    page = pdf.pages[6]
    lines = gen.page_lines(page, 350)
    left = [ln for ln in lines if not ln["second"]]
    right = [ln for ln in lines if ln["second"]]
    x0, x1 = geo["x_verso"], geo["x_verso"] + geo["col_pitch"]
    wrapped = [ln for ln in left if norm(ln["text"]).startswith("continued")]
    other = [ln for ln in right if norm(ln["text"]).startswith("continued")]
    for name, found, want in (("ch>=10", wrapped, x0 + 26.0), ("ch<10", other, x1 + 21.0)):
        ok = found and abs(found[0]["x"] - want) <= 0.1
        check("m4-stress", ok, f"hang {name}: {found and found[0]['x']} != {want:.2f}")
    title = [ln for ln in left if norm(ln["text"]) in ("secondlineofit", "third")]
    check("m4-stress", len(title) == 2 and all(abs(t["x"] - x0) <= 0.1 for t in title)
          and abs(title[1]["base"] - title[0]["base"] - 11) <= 0.1,
          "tiêu đề ba dòng: không thụt, leading 11")
    # ca 3 và cảnh báo
    warnings = re.findall(r"Package igcse-frontmatter Warning: (.*)", log)
    check("m4-stress", len(warnings) == 1 and warnings[0].startswith("Unit 7"),
          f"cần đúng 1 cảnh báo Unit 7, có: {warnings}")


def audit(ref, pdf_path, log, check):
    with pdfplumber.open(pdf_path) as pdf:
        check_pages(ref, pdf, check)
        check_stress(ref, pdf, log, check)

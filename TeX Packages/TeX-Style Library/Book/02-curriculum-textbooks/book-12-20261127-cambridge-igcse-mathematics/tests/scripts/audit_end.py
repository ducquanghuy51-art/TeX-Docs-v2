#!/usr/bin/env python3
"""audit_end.py -- kiểm Milestone 7 (được audit.py gọi).

p.20, p.21: so từng đoạn chữ với PDF mẫu (đọc tại chỗ); nền, bảng trắng, bóng,
gạch phân số theo toạ độ trong reference.json. Toán, hình, chương 12, option
links và sample-full: kiểm theo quy tắc.
"""
import re
import subprocess

import pdfplumber
from PIL import Image

import audit_content as ac
import gen_m7_fixture as gen
import gen_m8_fixture as gen8
import gen_m9_fixture as gen9
import gen_m10_fixture as gen10
import gen_m11_fixture as gen11
import gen_m12_fixture as gen12
import gen_m13_fixture as gen13


def check_lines(pdf, pages, check, group, tol):
    _, refs = gen.build()
    if not refs:
        print("  [bỏ qua] không có PDF mẫu: không so được p.20, p.21")
        return
    for folio, index in pages.items():
        page = pdf.pages[index]
        for base, x, text in refs[folio]:
            if ac.norm(text):
                check(group, ac.segment_at(page, base, x, text, tol),
                      f"{folio}@{base:.2f}@{x:.0f}: đoạn khác mẫu")


def near(got, want, tol):
    return all(abs(a - b) <= tol for a, b in zip(got, want))


def colour_is(obj, cmyk, tol=0.002):
    value = obj.get("non_stroking_color") or ()
    return isinstance(value, (tuple, list)) and len(value) == 4 \
        and near(value, cmyk, tol)


def check_exam_page(ref, page, check):
    spec = ref["m7"]
    background = [c * 0.01 for c in ref["colors_pct"]["COL33"]]
    rects = page.rects
    check("m7-shape", any(colour_is(r, background) and r["width"] > 637
                          and r["height"] > 799 for r in rects),
          "thiếu nền COL33 phủ toàn trang")
    box = spec["panel"]
    check("m7-shape", any(colour_is(r, (0, 0, 0, 0)) and near(
        (r["x0"], r["top"], r["x1"], r["bottom"]), box, 0.1) for r in rects),
        f"bảng trắng phải tại {box}")
    for want in spec["fraction_rules"]:
        # LuaTeX xuất vrule mảnh thành đường kẻ: so tâm nét
        found = [r for r in page.rects + page.lines
                 if r["height"] < 0.8 and 20 < r["width"] < 80
                 and abs((r["top"] + r["bottom"]) / 2 - want[1] - 0.25) < 0.3]
        check("m7-frac", any(abs(r["x0"] - want[0]) < 0.3
                             and abs(r["x1"] - want[2]) < 1.5 for r in found),
              f"gạch phân số {want}: {[(r['x0'], r['x1']) for r in found]}")


def check_shadow(ref, pdf_path, check):
    spec = ref["m7"]["shadow"]
    stem = pdf_path.with_name("exam-shadow")
    subprocess.run(["pdftoppm", "-r", "72", "-f", "2", "-l", "2", "-singlefile",
                    "-png", str(pdf_path), str(stem)], check=True)
    image = Image.open(str(stem) + ".png").convert("RGB")
    x1, y1 = ref["m7"]["panel"][2:]
    for name, spots in (("right", [(x1 + t + 0.5, 400) for t in range(12)]),
                        ("bottom", [(300, y1 + t + 0.5) for t in range(12)])):
        got = [image.getpixel((int(x), int(y)))[1] for x, y in spots]
        # điểm đầu của mép đáy lẫn khử răng cưa: bỏ qua
        skip = 1 if name == "bottom" else 0
        worst = max(abs(a - b) for a, b in
                    list(zip(got, spec[name]))[skip:])
        check("m7-shadow", worst <= spec["tolerance"],
              f"bóng mép {name}: lệch tối đa {worst}; {got}")


def audit_end(ref, pdf_path, log, check):
    with pdfplumber.open(pdf_path) as pdf:
        check_lines(pdf, {"20": 0, "21": 1}, check, "m7-line",
                    ref["tolerance"]["exact"])
        check_exam_page(ref, pdf.pages[1], check)
        check("m7-stress", len(pdf.pages) >= 5, f"{len(pdf.pages)} trang < 5")
        # trang tran: moi chu cua noi dung phai nam trong bang trang
        top, bottom = ref["m7"]["panel"][1], ref["m7"]["panel"][3]
        for number in (3, 4):
            out = [c["text"] for c in pdf.pages[number].chars
                   if 55 < c["top"] < 745 and c["text"].strip()
                   and not top < c["top"] < c["bottom"] < bottom]
            check("m7-stress", not out,
                  f"trang PDF {number + 1}: chu ngoai bang trang: {out[:12]}")
        summary = pdf.pages[2]
        bullets = [c for c in summary.chars if c["text"] == "•"]
        check("m7-stress", len(bullets) == 25, f"Summary: {len(bullets)}/25 mục")
        lows = [max((c["bottom"] for c in bullets if (c["x0"] < 300) == left),
                    default=0) for left in (True, False)]
        check("m7-stress", lows[0] - lows[1] > 100,
              f"hai cột Summary không được cân bằng: đáy {lows}")
    check("m7-stress", len(re.findall(r"\(ADR-16\)", log)) == 1,
          "ca 45 câu phải cảnh báo ADR-16 đúng một lần")
    check_shadow(ref, pdf_path, check)


def baseline_of(page, word):
    for line in page.extract_text_lines(return_chars=True):
        if word in line["text"].replace(" ", ""):
            return page.height - line["chars"][0]["matrix"][5]
    return None


def audit_batch(ref, pdf_path, check, key, module):
    """Các trang dựng thêm: so từng đoạn chữ; mỗi ngoại lệ phải CÒN lệch."""
    _, refs = module.build()
    if not refs:
        print(f"  [bỏ qua] không có PDF mẫu: không so được đợt {key}")
        return
    known, tol = ref[key]["line_exceptions"], ref["tolerance"]["exact"]
    used = set()
    folios = [str(f) for f in module.BUILDERS]
    with pdfplumber.open(pdf_path) as pdf:
        check(f"{key}-pages", len(pdf.pages) == len(folios),
              f"{len(pdf.pages)} trang != {len(folios)}")
        for page, folio in zip(pdf.pages, folios):
            for base, x, text in refs[folio]:
                if not ac.norm(text):
                    continue
                tag = f"{folio}@{base:.2f}@{x:.0f}"
                same = ac.segment_at(page, base, x, text, tol)
                if tag in known:
                    used.add(tag)
                    check(f"{key}-known", not same, f"{tag}: đã khớp, xoá ngoại lệ")
                else:
                    check(f"{key}-line", same, f"{tag}: đoạn khác mẫu")
    check(f"{key}-known", used == set(known),
          f"ngoại lệ thừa: {set(known) - used}")


def audit_pages8(ref, pdf_path, log, check):
    audit_batch(ref, pdf_path, check, "m8", gen8)


def audit_pages9(ref, pdf_path, log, check):
    audit_batch(ref, pdf_path, check, "m9", gen9)


def audit_pages10(ref, pdf_path, log, check):
    audit_batch(ref, pdf_path, check, "m10", gen10)


def audit_pages11(ref, pdf_path, log, check):
    audit_batch(ref, pdf_path, check, "m11", gen11)


def audit_pages12(ref, pdf_path, log, check):
    audit_batch(ref, pdf_path, check, "m12", gen12)


def audit_pages13(ref, pdf_path, log, check):
    audit_batch(ref, pdf_path, check, "m13", gen13)


def audit_math(ref, pdf_path, log, check):
    with pdfplumber.open(pdf_path) as pdf:
        check("m7-math", len(pdf.pages) == 6, f"{len(pdf.pages)} trang != 6")
        if len(pdf.pages) < 6:
            return
        first, figures, graphs, body, summary, exam = pdf.pages[:6]
        a, b = baseline_of(first, "FRACLINE"), baseline_of(first, "NEXTLINE")
        check("m7-math", a and b and abs(b - a - 17.67) < 0.05,
              f"phân số trong dòng làm đổi nhịp: {a} -> {b}")
        small = [c for c in first.chars if c["text"] in "34"
                 and abs(c["size"] - 5.78) < 0.02]
        check("m7-math", len(small) >= 2, "phân số trong dòng phải cỡ 5.78")
        # ADR-14: khoảng hẹp 1.2 cho cả lệnh lẫn ký tự U+202F gõ thẳng
        glyphs = [c for c in first.chars if c["text"].strip()]
        for pair in ("22000", "25m."):
            # theo glyph, không theo chỉ số chuỗi: "Th" là một glyph ghép
            starts = [i for i in range(len(glyphs) - len(pair))
                      if "".join(c["text"] for c in glyphs[i:i + len(pair)])
                      == pair]
            gap = (glyphs[starts[0] + 2]["x0"] - glyphs[starts[0] + 1]["x1"]
                   if starts else -1)
            check("m7-math", abs(gap - 1.2) < 0.05,
                  f"khoảng hẹp trong `{pair}': {gap:.2f} != 1.2")
        caps = sorted({round(figures.height - c["matrix"][5], 1)
                       for c in figures.chars if abs(c["size"] - 24) < 0.1})
        gaps = [round(q - p, 2) for p, q in zip(caps, caps[1:])]
        check("m7-math", len(caps) == 4 and all(abs(g - 36) < 0.15 for g in gaps),
              f"BODMAS: 4 dòng cách 36: {gaps}")
        text = figures.extract_text() or ""
        check("m7-math", "100" in text and "CAPTION" in text, "sàng số / chú thích")
        # hai đồ thị không được đè lên nhau
        grid = [o for o in graphs.lines + graphs.curves if o["height"] > 150]
        tops = sorted({round(o["top"]) for o in grid})
        bottoms = sorted({round(o["bottom"]) for o in grid})
        check("m7-math", len(tops) >= 2 and tops[-1] > bottoms[0],
              f"đồ thị đè nhau: top {tops}, bottom {bottoms}")
        # Ca 3: chương 12 dùng màu chu kỳ COL11, số hai chữ số
        want = [c * 0.01 for c in ref["colors_pct"]["COL11"]]
        for page, word in ((body, "12.1"), (summary, "Summary"),
                           (exam, "Examination")):
            joined = (page.extract_text() or "").replace(" ", "")
            first_char = word[0]
            coloured = [c for c in page.chars if c["text"] == first_char
                        and c["size"] > 12 and colour_is(c, want)]
            check("m7-ch12", word in joined and coloured,
                  f"chương 12: `{word}' phải có và mang màu COL11")
        check("m7-ch12", "Exercise12.1" in (body.extract_text() or "")
              .replace(" ", ""), "thiếu Exercise 12.1")


def audit_links(pdf_path, check, plain_pdf):
    with pdfplumber.open(pdf_path) as pdf:
        check("m7-links", pdf.pages[0].annots, "option links phải tạo liên kết")
        check("m7-links", "Outlines" not in pdf.doc.catalog,
              "không được tạo bookmark")
    with pdfplumber.open(plain_pdf) as pdf:
        check("m7-links", not any(p.annots for p in pdf.pages),
              "mặc định không được có annotation")


def audit_full(ref, pdf_path, log, check):
    """DoD 1: sample-full 0 lỗi, tối đa 5 overfull < 1 pt, không font fallback."""
    check("m7-full", not re.search(r"^! ", log, re.M), "có lỗi TeX")
    over = [float(v) for v in re.findall(r"Overfull \\hbox \(([\d.]+)pt", log)]
    check("m7-full", len(over) <= 5 and all(v < 1 for v in over),
          f"overfull: {over}")
    check("m7-full", not re.findall(r"Font shape `[^']*' (?:undefined|in size)|"
                                    r"Missing character", log), "font fallback")
    check("m7-full", "IGC-NOTE|thieu" not in log or not list(gen.RAW.glob("*.pdf")),
          "thiếu fixture")
    if not list(gen.RAW.glob("*.pdf")):
        return
    with pdfplumber.open(pdf_path) as pdf:
        check("m7-full", len(pdf.pages) == 27, f"{len(pdf.pages)} trang != 27")
        if len(pdf.pages) == 27:
            check_lines(pdf, {"20": 24, "21": 25}, check, "m7-full",
                        ref["tolerance"]["exact"])

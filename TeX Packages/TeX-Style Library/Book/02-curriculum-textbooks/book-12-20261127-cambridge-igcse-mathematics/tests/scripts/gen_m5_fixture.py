#!/usr/bin/env python3
"""gen_m5_fixture.py -- sinh out/m5-fixture.tex từ hai trang mở đầu chương mẫu.

Chữ của sách mẫu không lưu trong dự án; hình của mẫu không được trích (chỉ lấy
khung bao để đặt ô giữ chỗ). Mục trong hộp giữ ngắt dòng như mẫu; đoạn mở đầu
và tiêu đề chương được nối lại để TeX tự dàn.
"""
import re
from pathlib import Path

import pdfplumber

import gen_m3_fixture as m3

TESTS = Path(__file__).resolve().parent
RAW = TESTS.parent.parent / "raw"
OUT = TESTS / "out"
PAGES = {  # trang: (mẫu, số chương, mặt, chủ đề, đỉnh hộp learn, khung hình)
    "1": ("4.*page 1.pdf", 1, "Number", 410.23, (284.19, 251.85, 509.52, 589.81)),
    "22": ("4.*page 2.pdf", 2, "Algebra", 429.57, (199.87, 251.85, 575.53, 567.90)),
}


def tex(chars):
    text = m3.tex_runs(m3.clean_chars(chars))
    return text.replace("\ufb01", "fi").replace("\ufb02", "fl").strip()


def rows(page, keep):
    found = {}
    for c in page.chars:
        base = round(page.height - c["matrix"][5], 2)
        if 55 < base < 740 and abs(c["matrix"][1]) < 0.01 and keep(c, base):
            found.setdefault(base, []).append(c)
    out = []
    for base in sorted(found):
        chars = sorted(found[base], key=lambda c: c["x0"])
        visible = [c for c in chars if c["text"].strip()]
        if visible:
            out.append((base, visible[0]["x0"], chars))
    return out


def font_is(*names):
    return lambda c, b: c["fontname"].split("+")[-1] in names


def items(lines, bullets, extended_base=None):
    """Gộp dòng thành mục theo baseline của bullet (thấp hơn chữ 2.0)."""
    out = []
    for base, _, chars in lines:
        if any(abs(base + 2.0 - b) < 0.1 for b in bullets):
            out.append([base, [tex(chars)]])
        else:
            out[-1][1].append(tex(chars))
    result = []
    for base, texts in out:
        command = r"\extendeditem" if extended_base and base >= extended_base else r"\item"
        result.append("  %s %s" % (command, r"\igcbr ".join(texts)))
    return "\n".join(result)


def opener(page, key):
    _, chapter, topic, learn_top, figure = PAGES[key]
    side = page.width and (190 if key == "1" else 185)
    title = rows(page, lambda c, b: round(c["size"], 2) == 45.36)
    bullets = [b for b, _, cs in rows(page, lambda c, b: c["size"] > 17 and c["size"] < 19)]
    body = rows(page, lambda c, b: c["x0"] < side and round(c["size"]) == 9
                and "Dax-Regular" in c["fontname"])
    keywords = [r for r in body if r[0] < 405]
    learn = [r for r in body if r[0] > 405]
    heading = rows(page, lambda c, b: c["x0"] < side and round(c["size"]) == 11
                   and "Formata" in c["fontname"] and b > 405)
    caption = rows(page, font_is("MinionPro-Bold")) if key == "1" else []
    caption = rows(page, lambda c, b: c["x0"] > 195 and round(c["size"], 1) == 8.5)
    intro = rows(page, lambda c, b: c["x0"] > 195 and round(c["size"]) == 10 and b > 600)
    paragraphs, current, last = [], [], None
    for line in intro:
        if last is not None and line[0] - last > 13:
            paragraphs.append(current)
            current = []
        current.append(line)
        last = line[0]
    paragraphs.append(current)

    def joined(lines):
        text = m3.join(lines)
        return text.replace("\ufb01", "fi").replace("\ufb02", "fl")

    # đoạn mở: từ khoá màu COL-25 in đậm -> \keyword
    intro_tex = "\n\n".join(joined(p) for p in paragraphs)
    for c_run in keyword_runs(intro):
        intro_tex = intro_tex.replace(r"\textbf{%s}" % c_run, r"\keyword{%s}" % c_run)
    x0, y0, x1, y1 = figure
    options = "w=%.2fbp,h=%.2fbp,top=%.2fbp,x=%.2fbp,capgap=%.2fbp" % (
        x1 - x0, y1 - y0, y0, x0, caption[0][0] - y1)
    extended = max(b for b, _, _ in learn if any(abs(b + 2 - k) < 0.1 for k in bullets)) \
        if key == "22" else None
    out = [
        # trang trước phải xuất xong rồi mới đổi bộ đếm
        r"\clearpage\setcounter{chapter}{%d}\setcounter{page}{%s}" % (chapter - 1, key),
        r"\igcUnit{1}{%s}" % topic,
        r"\chapter{%s}" % " ".join(tex(cs) for _, _, cs in title),
        r"\begin{chapteropener}",
        "\\keywords{%\n" + items(keywords, bullets) + "}",
        "\\learnbox[top=%.2fbp,title={%s}]{%%\n%s}" % (
            learn_top, r"\igcbr ".join(tex(cs) for _, _, cs in heading),
            items(learn, bullets, extended)),
        r"\chapterfigure[%s]{}{%s}" % (options, joined(caption)),
        intro_tex,
        r"\end{chapteropener}",
    ]
    refs = []
    for group in (title, rows(page, lambda c, b: c["x0"] < side and b > 195
                              and round(c["size"]) in (9, 11)), caption, intro):
        for base, x, cs in group:
            refs.append((base, x, m3.plain(cs)))
    return "\n".join(out), refs


def keyword_runs(lines):
    runs = []
    for _, _, chars in lines:
        word = ""
        for c in chars:
            colour = c["non_stroking_color"]
            if "Bold" in c["fontname"] and len(colour) == 4 and colour[0] > 0.9:
                word += c["text"]
            elif word:
                runs.append(word.strip())
                word = ""
        if word:
            runs.append(word.strip())
    return runs


def build():
    """Trả (tex, refs); refs = {"1": [(baseline, x, chữ)], "22": [...]}."""
    parts, refs = [], {}
    for key, spec in PAGES.items():
        found = sorted(RAW.glob(spec[0]))
        if not found:
            return "", {}
        with pdfplumber.open(found[0]) as pdf:
            text, ref = opener(pdf.pages[0], key)
        parts.append(text)
        refs[key] = ref
    return "% SINH TỰ ĐỘNG từ PDF mẫu\n" + "\n\n".join(parts) + "\n\\clearpage\n", refs


def main():
    OUT.mkdir(exist_ok=True)
    data, refs = build()
    (OUT / "m5-fixture.tex").write_text(data, encoding="utf-8", newline="\n")
    # bản tách từng trang cho sample-full.tex (p.22 đứng sau p.21)
    mark = r"\clearpage\setcounter{chapter}"
    cut = data.rfind(mark)
    for name, part in (("m5-p1", data[:cut]), ("m5-p22", data[cut:])):
        (OUT / (name + ".tex")).write_text(part if data else "", encoding="utf-8",
                                           newline="\n")
    print("gen_m5_fixture.py:", "đã sinh" if refs else "không có PDF mẫu, fixture rỗng")


if __name__ == "__main__":
    main()

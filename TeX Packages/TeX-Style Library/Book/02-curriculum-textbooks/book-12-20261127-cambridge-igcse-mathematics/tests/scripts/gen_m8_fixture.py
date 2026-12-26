#!/usr/bin/env python3
"""gen_m8_fixture.py -- đợt 1 các trang còn lại: p.3, p.6, p.9 -> out/m8-p*.tex.

Dùng lại bộ sinh của M6 (gen_m6_fixture): cùng lệnh của lớp (exercise,
subparts, workedexample, tiêu đề, hộp lề). Mô tả BỐ CỤC ở dưới không chứa chữ
mẫu. Thêm hai thứ đọc từ hình vẽ của mẫu: dấu căn -> \\igcsqrt, nét gạch chân
-> \\igculine.
"""
import pdfplumber

import gen_m6_fixture as m6

OUT, RAW = m6.OUT, m6.RAW
INDEX = {3: 1, 6: 4, 9: 7}  # folio -> trang trong PDF Chapter content


def is_black(colour):
    return colour in (1.0, (1.0,), [1.0]) or (
        colour is not None and not isinstance(colour, float)
        and tuple(colour) == (0, 0, 0, 1))


class Page(m6.Page):
    """Trang mẫu có thêm dấu căn và gạch chân gắn vào ký tự."""

    MERGE = 1.2  # mẫu đặt dòng có dấu căn thấp hơn 1.0

    def __init__(self, pdf_page):
        super().__init__(pdf_page)
        self.dots(pdf_page)
        self.radicals(pdf_page)

    def dots(self, page):
        """Vài dấu chấm thập phân của mẫu là ô vuông đen, không phải chữ."""
        for o in page.rects:
            if o["width"] < 1.5 and o["height"] < 1.5                     and is_black(o.get("non_stroking_color")):
                near = [c for c in self.chars if c["size"] > 6.5
                        and abs(c["x1"] - o["x0"]) < 1.5
                        and 0 < c["base"] - o["top"] < 3]
                if near:
                    self.chars.append(dict(near[0], text=".", x0=o["x0"] - 0.6,
                                           x1=o["x1"] + 0.6))

    def radicals(self, page):
        """Mỗi hình dấu căn thay bằng một ký tự giả mang biểu thức dưới căn."""
        for o in page.curves:
            if o in getattr(self, "inside_keys", []):
                continue
            colour = o.get("non_stroking_color")
            if not (o.get("fill") and 8 < o["width"] < 120 and 8 < o["height"] < 28
                    and (is_black(colour) or (colour is not None and len(
                        colour) == 4 and colour[1] > 0.9 and colour[0] > 0.9))
                    and o["top"] > 55):
                continue

            def under(pool):
                return [c for c in pool if o["x0"] + 3 < c["x0"] < o["x1"]
                        and c["text"].strip()
                        and o["top"] + 3 < c["base"] < o["bottom"] + 1.5]
            # dấu căn nằm trong tử số của một phân số: thay ngay trong tử số
            host = None if o["height"] > 14 else next(
                (p for c in self.chars if "big" in c for p in c["big"]
                 if under(p)), None)
            if host is not None:
                inside = under(host)
                mark = radical_char(page, o, inside, inside[0]["base"])
                host[:] = sorted([c for c in host if c not in inside] + [mark],
                                 key=lambda c: c["x0"])
                continue
            inside = under(self.chars)
            if inside:
                base = inside[0]["base"]
                self.chars = [c for c in self.chars if c not in inside]
            else:  # dấu căn rỗng: baseline cách đáy hình ~0.6
                base = round(o["bottom"] - 0.6, 2)
            near = [c["base"] for c in self.chars
                    if abs(c["base"] - base) < 1.3]
            row = min(near, key=lambda b: abs(b - base)) if near else base
            self.chars.append(radical_char(page, o, inside, row, base))


def radical_char(page, o, inside, row, base=None):
    # chữ nhỏ dưới căn là chỉ số (hoặc phân số nhỏ xếp chồng)
    mains = sorted(c["base"] for c in inside if c["size"] > 6.5)
    if mains and any(c["size"] <= 6.5 for c in inside):
        main = mains[len(mains) // 2]
        inside = m6.fractions(sorted(
            (dict(c, script=main - c["base"]) if c["size"] <= 6.5 else c
             for c in inside), key=lambda c: c["x0"]))
    return dict(
        text="\x00", fontname="X+Radical", size=10.0, x0=o["x0"], x1=o["x1"],
        base=row, true_base=base or row, non_stroking_color=(1.0,),
        rad=sorted(inside, key=lambda c: c["x0"]),
        matrix=(1, 0, 0, 1, o["x0"], page.height - row))


def note(page, command, top, bottom, forced=False):
    """Hộp lề đặt tay tại đỉnh đo trên mẫu; forced = giữ ngắt dòng của mẫu."""
    start = top + (11 if command != "hint" else 0)
    rows = [ln for ln in page.lines(start, bottom, 40, 192)
            if any("Formata" in c["fontname"] for c in ln[1])]
    if forced:
        text, last = "", None
        for base, chars in rows:
            if last is not None:
                text += (r"\par\vskip%.2fbp\noindent " % (base - last - 10)
                         if base - last > 10.5 else r"\igcbr ")
            text += m6.tex(chars)
            last = base
    else:
        text = " ".join(m6.tex(cs) for _, cs in rows)
    return "\\igcSideAt{%.2fbp}\\%s{%s}%%" % (top, command, text)


def page3(page):
    w = m6.Writer()
    w.box = ""
    m6.heading(w, page.lines(75, 82, 195)[0], "l3")
    m6.exercise(w, page, 90, 160, 204.1, 1, start=3)
    m6.heading(w, page.lines(178, 188, 195)[0], "l2")
    m6.paragraph(w, page.lines(190, 212, 200))
    m6.paragraph(w, page.lines(220, 242, 200))
    m6.exercise(w, page, 260, 600, 204.1, 2)
    m6.heading(w, page.lines(620, 632, 150)[0], "l1")
    m6.paragraph(w, page.lines(636, 658, 200))
    m6.heading(w, page.lines(682, 692, 195)[0], "l2")
    m6.paragraph(w, page.lines(698, 720, 200))
    notes = [note(page, "hint", 277.9, 404.2, True),
             note(page, "hint", 440.19, 493.6, True)]
    return w, notes


def page6(page):
    w = m6.Writer()
    w.box = ""
    w.forced = {531.24}  # TeX dàn cả đoạn nên giữ thêm một từ ở dòng trước
    m6.heading(w, page.lines(75, 82, 195)[0], "l3")
    m6.paragraph(w, page.lines(88, 110, 195))
    m6.worked(w, page, 4, {"box": (48.44, 141.44, 583.69), "split": 231.09,
                           "right": 572.10, "labels": False,
                           "cells": [(167.34, 206.48)]})
    m6.exercise(w, page, 245, 370, 198.4, 6)
    m6.heading(w, page.lines(395, 405, 195)[0], "l3")
    m6.exercise(w, page, 410, 540, 198.4, 6, start=4)
    m6.heading(w, page.lines(562, 575, 150)[0], "l1")
    for top in (580, 598, 616):
        m6.paragraph(w, page.lines(top, top + 12, 195))
    m6.heading(w, page.lines(650, 660, 195)[0], "l2")
    m6.paragraph(w, page.lines(662, 700, 195))
    notes = [note(page, "fastforward", 261.52, 315.0),
             note(page, "hint", 393.4, 446.8)]
    return w, notes


def page9(page):
    w = m6.Writer()
    w.box = ""
    m6.exercise(w, page, 75, 130, 204.1, 8)
    m6.heading(w, page.lines(148, 158, 200)[0], "l2")
    m6.paragraph(w, page.lines(162, 185, 200))
    for number, top, split, cells in (
            (6, 220.95, 359.33, (247.84, 298.98)),
            (7, 354.98, 358.90, (381.87, 433.01))):
        m6.worked(w, page, number, {
            "box": (204.34, top, 589.36), "split": split, "right": 577.77,
            "labels": False, "column": True, "cell_x": 11.59,
            "cells": [cells]})
    m6.exercise(w, page, 470, 610, 204.1, 9)
    m6.heading(w, page.lines(625, 635, 200)[0], "l3")
    m6.exercise(w, page, 640, 735, 204.1, 9, start=3)
    notes = [note(page, "hint", 89.37, 142.7),
             note(page, "fastforward", 160.68, 236.0),
             note(page, "hint", 642.03, 715.4, True)]
    return w, notes


BUILDERS = {3: page3, 6: page6, 9: page9}


def refs_of(page):
    """[(baseline thật trên mẫu, x, chữ)]; dấu căn góp phần chữ dưới căn."""
    rows = []
    for base, chars in page.lines(60, 735, 192):
        plain = [c for c in chars if "script" not in c and "rad" not in c]
        if not any(c["text"].strip() for c in plain):
            continue
        for group in m6.segments(plain):
            text = m6.plain(group).replace("exampple", "example")  # K-9
            rows.append((group[0]["base"], group[0]["x0"], text))
    for base, chars in page.lines(60, 735, 40, 192):
        keep = [c for c in chars if "script" not in c and "rad" not in c]
        if any(c["text"].strip() for c in keep):
            rows.append((base, m6.first_x(keep), m6.plain(keep)))
    return rows


def build():
    """Trả ({folio: tex}, {folio: refs})."""
    found = sorted(RAW.glob("5.*.pdf"))
    if not found:
        return {}, {}
    out, refs = {}, {}
    with pdfplumber.open(found[0]) as pdf:
        for folio, builder in BUILDERS.items():
            page = Page(pdf.pages[INDEX[folio]])
            writer, notes = builder(page)
            out[folio] = "\n".join([
                "% SINH TỰ ĐỘNG từ PDF mẫu", r"\clearpage",
                r"\igcSetPageContext[chapter=1,unit=1]{body}",
                r"\setcounter{chapter}{1}\setcounter{section}{%d}"
                r"\setcounter{page}{%d}" % ({3: 1, 6: 2, 9: 3}[folio], folio),
                r"\igcFooterLabel{Unit 1: Number}"
                r"\igcRunningHead[1]{Reviewing number concepts}"]
                + notes + writer.out) + "\n\\clearpage\n"
            refs[str(folio)] = refs_of(page)
    return out, refs


def main():
    OUT.mkdir(exist_ok=True)
    out, refs = build()
    for folio in BUILDERS:
        (OUT / ("m8-p%d.tex" % folio)).write_text(out.get(folio, ""),
                                                  encoding="utf-8", newline="\n")
    print("gen_m8_fixture.py:", "đã sinh" if refs else "không có PDF mẫu, fixture rỗng")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""gen_m9_fixture.py -- đợt 2: p.10, p.12, p.16 -> out/m9-p*.tex.

Dùng lại bộ sinh của M6/M8 (cùng lệnh của lớp). Một số chỗ mẫu VẼ toán bằng
hình (không có trong lớp chữ): vài toán tử và bốn số dưới căn ở p.12 câu 7.
Chúng được khai ở VECTOR theo toạ độ. Gạch phân số lớn của mẫu được đọc từ
hình để gộp tử và mẫu thành \\igcexamfrac.
"""
import re

import pdfplumber

import gen_m6_fixture as m6
import gen_m7_fixture as m7
import gen_m8_fixture as m8

OUT, RAW = m6.OUT, m6.RAW
INDEX = {10: 8, 12: 10, 16: 14}  # folio -> trang trong PDF Chapter content
SECTION = {10: 3, 12: 4, 16: 5}  # số mục đã dùng trước trang

# {folio: [(x0, x1, baseline, chữ)]} -- phần toán mẫu vẽ bằng hình
VECTOR = {
    12: [(241.95, 250.95, 522.89, "25"), (348.04, 357.14, 522.89, "49"),
         (442.95, 452.05, 522.89, "64"), (524.10, 533.00, 522.89, "32"),
         (247.90, 253.10, 536.89, "+"), (351.10, 356.30, 536.89, "+"),
         (245.30, 250.40, 568.89, "×"), (351.90, 357.10, 568.89, "×")],
    16: [(491.80, 496.90, 327.60, "×"), (369.30, 374.60, 345.60, "+"),
         (240.20, 245.30, 599.70, "×"), (488.60, 493.90, 599.70, "−")],
}
# dấu căn mà mẫu vẽ rời (hình dấu + nét trên): (x0, x1, baseline)
VECTOR_ROOT = {
    12: [(235.45, 251.57, 522.89), (341.35, 357.94, 522.89),
         (436.35, 452.78, 522.89), (517.45, 533.72, 522.89),
         (255.50, 271.16, 536.89), (359.33, 371.25, 568.89)],
}


class Page(m8.Page):
    MERGE = 1.6  # hàng căn thức của p.12 lệch tới 1.5
    BAR = 9      # gạch phân số cỡ 10 rộng hơn mức này

    def __init__(self, pdf_page, folio):
        self.folio = folio
        super().__init__(pdf_page)

    def radicals(self, page):
        self.vectors()
        for x0, x1, base in VECTOR_ROOT.get(self.folio, []):
            inside = [c for c in self.chars if x0 + 3 < c["x0"] < x1
                      and c["size"] > 6.5 and c["text"].strip()
                      and abs(c["base"] - base) < 1.6]
            self.chars = [c for c in self.chars if c not in inside]
            shape = {"x0": x0, "x1": x1}
            self.chars.append(m8.radical_char(page, shape, inside, base))
        self.fractions_big(page)
        super().radicals(page)

    def vectors(self):
        for x0, x1, base, text in VECTOR.get(self.folio, []):
            step = (x1 - x0) / len(text)
            for i, ch in enumerate(text):
                self.chars.append(dict(
                    text=ch, vop=True, base=base, x0=x0 + i * step,
                    x1=x0 + (i + 1) * step, size=10.0,
                    fontname="X+SymbolStd" if ch in "+−×" else "X+MinionPro-Regular",
                    non_stroking_color=(1.0,),
                    matrix=(1, 0, 0, 1, x0 + i * step, 0)))

    def fractions_big(self, page):
        """Gạch đen rộng có chữ ở cả trên lẫn dưới = phân số cỡ 10."""
        for o in page.rects:
            if not (o["height"] < 0.8 and self.BAR < o["width"] < 120
                    and o["top"] > 60
                    and m8.is_black(o.get("non_stroking_color"))):
                continue

            def band(low, high):
                return [c for c in self.chars
                        if low < c["base"] - o["top"] < high and c["size"] > 6.5
                        and o["x0"] - 0.8 < c["x0"] < o["x1"] - 1]
            num, den = band(-8, -1), band(6, 14)
            if not (num and den):
                continue
            # số mũ trong tử / mẫu đi theo phần của nó
            for part in (num, den):
                main = max(c["base"] for c in part)
                extra = [dict(c, script=main - c["base"]) for c in self.chars
                         if c["size"] <= 6.5 and 2 < main - c["base"] < 6
                         and o["x0"] - 0.8 < c["x0"] < o["x1"] - 1]
                keys = {(e["x0"], e["base"]) for e in extra}
                self.chars = [c for c in self.chars
                              if (c["x0"], c["base"]) not in keys
                              or c["size"] > 6.5]
                part.extend(extra)
            used = num + den
            row = round(o["top"] + 2.85, 2)
            self.chars = [c for c in self.chars if c not in used]
            near = [c["base"] for c in self.chars if abs(c["base"] - row) < 1.3]
            if near:
                row = min(near, key=lambda b: abs(b - row))
            self.chars.append(dict(
                text="\x00", fontname="X+Fraction", size=10.0, x0=o["x0"],
                x1=o["x1"], base=row, big=(num, den), non_stroking_color=(1.0,),
                matrix=(1, 0, 0, 1, o["x0"], page.height - row)))


def flat(chars):
    """Chữ thật trong một dãy (mở dấu căn / phân số) để lập bảng so."""
    out = []
    for c in chars:
        if "rad" in c:
            out += flat(c["rad"])
        elif "big" not in c and "vop" not in c and "script" not in c:
            out.append(c)
    return out


def refs_of(page):
    rows = []
    for base, chars in page.lines(60, 735, 192):
        keep = [c for c in chars
                if "script" not in c and not any(k in c for k in
                                                 ("rad", "big", "vop"))]
        if not any(c["text"].strip() for c in keep):
            continue
        for group in m6.segments(keep):
            rows.append((group[0]["base"], group[0]["x0"], m6.plain(group)))
    for base, chars in page.lines(60, 735, 40, 192):
        keep = [c for c in chars
                if "script" not in c and not any(k in c for k in
                                                 ("rad", "big", "vop"))]
        if any(c["text"].strip() for c in keep):
            rows.append((base, m6.first_x(keep), m6.plain(keep)))
    return rows


def note(page, command, top, bottom, forced=True, family="Formata",
         nowrap=False):
    start = top + (11 if command != "hint" else 0)
    rows = [ln for ln in page.lines(start, bottom, 40, 192)
            if any(family in c["fontname"] or "Radical" in c["fontname"]
                   for c in ln[1])]
    text, last = "", None
    for base, chars in rows:
        if last is not None:
            if base - last > 10.5 and command == "hint":
                text += r"\par\vskip%.2fbp\noindent " % (base - last - 10)
            else:
                text += r"\igcbr " if forced else " "
        line = m6.spaced(chars)
        if command == "tip" or nowrap:  # không cho ngắt thêm trong dòng mẫu
            line = r"\rlap{%s}\strut{}" % line
        text += line
        last = base
    return "\\igcSideAt{%.2fbp}\\%s{%s}%%" % (top, command, text)


def page10(page):
    w = m6.Writer()
    w.box = ""
    w.tight = {625.66, 717.50}  # hai đoạn mẫu nén khoảng trắng
    first = page.lines(75, 85, 195)[0]
    w.add(r"\igcTopShift{%.2fbp}" % (first[0] - 79.35))
    m6.heading(w, first, "l2")
    m6.paragraph(w, page.lines(90, 112, 195))
    m6.paragraph(w, page.lines(118, 128, 195))
    m6.paragraph(w, page.lines(134, 144, 195))
    # danh sách dấu hiệu chia hết: số nhóm không liên tiếp, màu COL25
    for base, chars in page.lines(150, 265, 195):
        visible = [c for c in chars if c["text"].strip()]
        number = [c for c in visible if c["x0"] < 214]
        rest = chars[chars.index(visible[len(number)]):]
        w.add(r"\par\vskip%.2fbp\noindent\rlap{\kern%.2fbp\color{COL25}%s}"
              r"\kern%.2fbp %s\par" % (
                  base - w.prev - 17.67, number[0]["x0"] - 198.42,
                  m6.plain(number), rest[0]["x0"] - 198.42, m6.tex(rest)))
        w.prev = base
    m6.paragraph(w, page.lines(270, 296, 195))
    box = [m6.plain(g) for g in m6.segments(page.lines(312, 326, 195)[0][1], 6)]
    def inline(text, row, start):  # (a)(b)(c) ngay trên dòng đề câu 5
        if text:
            text = text.rstrip() + r"\igcbr "
        return text + m7.labelled(row, start)

    m6.exercise(w, page, 340, 560, 198.4, 10, numbox=(320.18, box),
                inline=inline)
    m6.heading(w, page.lines(580, 592, 150)[0], "l1")
    m6.heading(w, page.lines(605, 615, 195)[0], "l2")
    m6.paragraph(w, page.lines(620, 640, 195))
    m6.paragraph(w, page.lines(650, 670, 195))
    m6.heading(w, page.lines(697, 706, 195)[0], "l2")
    m6.paragraph(w, page.lines(712, 733, 195))
    notes = [note(page, "tip", 116.84, 197.0, family="Minion"),
             note(page, "rewind", 596.22, 660.0)]
    return w, notes


def page12(page):
    w = m6.Writer()
    w.box = ""
    w.forced = {367.55, 647.23}  # TeX giữ thêm một từ ở dòng trước
    m6.exercise(w, page, 70, 735, 198.4, 11)
    notes = [note(page, "hint", 173.96, 227.3), note(page, "hint", 498.18, 597.4)]
    return w, notes


def page16(page):
    w = m6.Writer()
    w.box = ""
    m6.exercise(w, page, 70, 450, 198.4, 14)
    m6.heading(w, page.lines(455, 475, 195)[0], "l2")
    m6.paragraph(w, page.lines(475, 505, 195))
    m6.exercise(w, page, 520, 735, 198.4, 15)
    notes = [note(page, "hint", 193.28, 266.6),
             note(page, "fastforward", 457.94, 522.0)]
    return w, notes


BUILDERS = {10: page10, 12: page12, 16: page16}


def build():
    """Trả ({folio: tex}, {folio: refs})."""
    found = sorted(RAW.glob("5.*.pdf"))
    if not found:
        return {}, {}
    out, refs = {}, {}
    with pdfplumber.open(found[0]) as pdf:
        for folio, builder in BUILDERS.items():
            page = Page(pdf.pages[INDEX[folio]], folio)
            writer, notes = builder(page)
            out[folio] = "\n".join([
                "% SINH TỰ ĐỘNG từ PDF mẫu", r"\clearpage",
                r"\igcSetPageContext[chapter=1,unit=1]{body}",
                r"\setcounter{chapter}{1}\setcounter{section}{%d}"
                r"\setcounter{page}{%d}" % (SECTION[folio], folio),
                r"\igcFooterLabel{Unit 1: Number}"
                r"\igcRunningHead[1]{Reviewing number concepts}"]
                + notes + writer.out) + "\n\\clearpage\n"
            refs[str(folio)] = refs_of(page)
    return out, refs


def main():
    OUT.mkdir(exist_ok=True)
    out, refs = build()
    for folio in BUILDERS:
        (OUT / ("m9-p%d.tex" % folio)).write_text(out.get(folio, ""),
                                                  encoding="utf-8", newline="\n")
    print("gen_m9_fixture.py:", "đã sinh" if refs else "không có PDF mẫu, fixture rỗng")


if __name__ == "__main__":
    main()

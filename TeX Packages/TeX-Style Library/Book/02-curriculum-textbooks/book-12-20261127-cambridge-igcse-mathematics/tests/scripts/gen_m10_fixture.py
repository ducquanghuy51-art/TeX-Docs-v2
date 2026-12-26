#!/usr/bin/env python3
"""gen_m10_fixture.py -- p.15, p.17 -> out/m10-p*.tex.

Thêm vào bộ sinh M9: bỏ glyph in chồng; ô Webdings -> \\igcblank; hình phím
máy tính -> \\calckey (nhãn đọc từ chữ nằm trong phím); hộp ví dụ nhiều cột
dựng bằng \\wecanvas: ô trắng đọc từ hình, chữ đặt theo toạ độ mẫu.
Toán tử và dấu căn mà mẫu vẽ bằng hình được khai ở VECTOR / VECTOR_ROOT.
"""
import pdfplumber

import gen_m6_fixture as m6
import gen_m8_fixture as m8
import gen_m9_fixture as m9

OUT, RAW = m6.OUT, m6.RAW
INDEX = {15: 13, 17: 15}
SECTION = {15: 6, 17: 6}
TAB_H = 19.88


def op(x, base, text, width=5.6):
    return (x, x + width, base, text)


# phần toán mẫu vẽ bằng hình: {folio: [(x0, x1, baseline, chữ)]}
VECTOR = {
    15: [op(296.51, 407.03, "−"), op(298.64, 421.28, "−"),
         op(436.78, 433.90, "+"),
         # ví dụ 11: toán tử, và các chữ số hàng đầu cột (b)
         op(370.6, 628.86, "+"), op(246.9, 659.42, "+"),
         op(253.7, 672.92, "+"), op(364.3, 659.65, "4", 4.7),
         op(370.0, 659.65, "+"), op(377.4, 659.65, "28", 9.4),
         op(393.6, 659.65, "÷"), op(405.2, 659.65, "17", 9.4),
         op(415.2, 659.65, "−"), op(421.4, 659.65, "9", 4.7),
         op(502.9, 676.86, "+"), op(495.6, 690.36, "+")],
    17: [op(base_x, base, sign)
         for base in (95.81, 110.80)
         for base_x, sign in ((343.2, "−"), (361.4, "÷"), (379.8, "="))]
    + [op(342.7, 125.80, "÷"), op(349.6, 125.80, "(", 3.2),
       op(381.6, 125.80, ")", 3.2), op(386.4, 125.80, "−"),
       op(345.6, 140.80, "+"), op(388.9, 140.80, "−"),
       # câu 4 bài 1.16
       op(249.2, 703.90, "×"), op(358.1, 703.90, "×"),
       op(475.6, 703.90, "+"), op(248.5, 718.15, "+"),
       op(348.2, 718.15, "+"), op(457.5, 718.15, "+")],
}
m9.VECTOR.update(VECTOR)
# dấu căn vẽ rời: (x0, x1, baseline)
m9.VECTOR_ROOT.update({
    15: [(488.7, 500.4, 676.86), (509.9, 526.8, 676.86)],
    17: [(257.4, 272.8, 703.90), (365.8, 377.9, 703.90)],
})


def dedupe(chars):
    """Mẫu in chồng cùng một glyph tại gần cùng một chỗ."""
    out, seen = [], []
    for c in chars:
        if c["text"].strip():
            if any(o["text"] == c["text"] and abs(o["x0"] - c["x0"]) < 1.2
                   and abs(o["base"] - c["base"]) < 0.4 for o in seen):
                continue
            seen.append(c)
        out.append(c)
    return out


class Page(m9.Page):
    MERGE = 1.2

    def radicals(self, page):
        self.chars = dedupe(self.chars)
        for c in self.chars:
            if "Webdings" in c["fontname"]:
                c["blank"] = True
                c["text"] = "\x00"
                c["x1"] = c["x0"] + 9.8
        self.keys(page)
        super().radicals(page)

    def key_label(self, page, label, roots, row_of):
        small = [c for c in label if c["size"] <= 6.5]
        big = [c for c in label if c["size"] > 6.5]
        if big and small:
            label = big + [dict(c, script=big[0]["base"] - c["base"])
                           for c in small]
        if roots:  # chỉ số căn (3) đi cùng dấu căn
            index = small  # chữ nhỏ duy nhất trên phím căn là chỉ số
            mark = m8.radical_char(page, roots[0], [], round(row_of, 2))
            mark["index"] = "".join(c["text"] for c in index)
            label = [mark]
        return label

    def keys(self, page):
        self.inside_keys = []
        found = []
        for o in page.curves:
            if abs(o["width"] - 21.45) < 0.1 and 11 < o["height"] < 12.6 \
                    and o["top"] > 55 and not any(
                        abs(o["x0"] - k["x0"]) < 1 and abs(o["top"] - k["top"]) < 1
                        for k in found):
                found.append(o)
        for o in found:
            label = [c for c in self.chars
                     if o["x0"] < (c["x0"] + c["x1"]) / 2 < o["x1"]
                     and o["top"] < c["base"] < o["bottom"] + 1
                     and c["text"].strip()]
            row = round(o["bottom"] - 2.0, 2)
            self.chars = [c for c in self.chars if c not in label]
            roots = [r for r in page.curves if r is not o and r.get("fill")
                     and 8 < r["height"] < 12 and 6 < r["width"] < 20
                     and o["x0"] < r["x0"] and r["x1"] < o["x1"]
                     and o["top"] - 1 < r["top"] and r["bottom"] < o["bottom"] + 1]
            # dấu căn trên vài phím là ảnh: coi như một hình dấu căn
            roots += [i for i in page.images
                      if o["x0"] < i["x0"] and i["x1"] < o["x1"]
                      and o["top"] - 1 < i["top"] and i["bottom"] < o["bottom"] + 1]
            label = self.key_label(page, label, roots[:1], row_of=o["bottom"] - 3)
            self.inside_keys.extend(roots)
            near = [c["base"] for c in self.chars if abs(c["base"] - row) < 1.3
                    and c["x0"] < o["x1"] + 120 and c["x1"] > o["x0"] - 120]
            if near:
                row = min(near, key=lambda b: abs(b - row))
            self.chars.append(dict(
                text="\x00", fontname="X+Key", size=10.0, x0=o["x0"],
                x1=o["x1"], base=row, key=sorted(label, key=lambda c: c["x0"]),
                non_stroking_color=(1.0,),
                matrix=(1, 0, 0, 1, o["x0"], page.height - row)))


SPECIAL = ("rad", "big", "vop", "key", "blank", "script")


def refs_of(page, skip=()):
    rows = []
    for area in ((192, 700), (40, 192)):
        for base, chars in page.lines(60, 735, *area):
            keep = [c for c in chars if not any(k in c for k in SPECIAL)]
            if not any(c["text"].strip() for c in keep):
                continue
            groups = m6.segments(keep) if area[0] > 100 else [
                [c for c in keep if c["text"].strip()]]
            for group in groups:
                if area[0] > 100:
                    text, first = m6.plain(group), group[0]
                else:
                    text, first = m6.plain(keep), group[0]
                rows.append((first["base"], first["x0"],
                             text.replace("exampple", "example")))
    return rows


def canvas(w, page, raw, number, box, option="[column]"):
    """Hộp ví dụ tự do: box = (x0, đỉnh, x1, đáy) đo trên mẫu."""
    x0, y0, x1, y1 = box
    w.add(r"\setcounter{igcWE}{%d}" % (number - 1))
    w.skip(y0 - TAB_H, 15.44)
    w.add(r"\begin{workedexample}%s" % option)
    cells = [r for r in raw.rects
             if r["x0"] > x0 and r["x1"] < x1 and y0 < r["top"] < y1
             and r.get("non_stroking_color") == (0.0, 0.0, 0.0, 0.0)
             and r["width"] > 30 and r["height"] > 12]
    # nét ngăn 3 bp giữa hai ô liền nhau
    cuts = [o["x0"] for o in raw.lines
            if o["width"] < 0.1 and y0 < o["top"] < y1]
    items = []
    for r in cells:
        left, right = r["x0"], r["x1"]
        if any(abs(left - c) < 0.5 for c in cuts):
            left += 1.5
        if any(abs(right - c) < 0.5 for c in cuts):
            right -= 1.5
        items.append(r"\webox{%.2fbp}{%.2fbp}{%.2fbp}{%.2fbp}" % (
            left - x0, r["top"] - y0, right - left, r["height"]))
    for base, chars in page.lines(y0, y1, x0, x1):
        visible = [c for c in chars if c["text"].strip()]
        if not visible:
            continue
        for group in m6.segments(chars, 7.0):
            a, b = chars.index(group[0]), chars.index(group[-1])
            part = chars[a:b + 1]
            own = next((c["base"] for c in part
                        if "script" not in c and c["text"].strip()), base)
            body = (m6.positional(part, "we", strut=False)
                    if m6.has_vector(part) or m6.loose(part)
                    else m6.tex(part, "we"))
            items.append(r"\weat{%.2fbp}{%.2fbp}{%s}" % (
                group[0]["x0"] - x0, own - y0, body))
    w.add("\\wecanvas{%.2fbp}{%%\n%s}" % (y1 - y0, "%\n".join(items)))
    w.add(r"\end{workedexample}")
    w.prev, w.after, w.box = y1, "box", "we"


def shifted(chars, left):
    """Dòng bắt đầu lệch khỏi mép cột: thêm đúng khoảng lệch của mẫu."""
    shift = m6.first_x(chars) - left
    lead = r"\kern%.2fbp " % shift if abs(shift) > 0.1 else ""
    body = (m6.positional(chars) if m6.has_vector(chars)
            else m6.spaced(chars))
    return lead + body


def display(w, base, text):
    """Một dòng đặt riêng cách baseline trước đúng như mẫu."""
    w.add(r"\par\vskip%.2fbp\noindent %s\par" % (base - w.prev - 17.67, text))
    w.prev, w.after = base, "text"


def bodmas(w, page):
    names = {(0.96, 0.95): "igcBodmasB", (0.0, 0.6): "igcBodmasO",
             (0.0, 0.92): "igcBodmasDM", (0.5, 1.0): "igcBodmasAS"}
    for base, chars in page.lines(95, 225, 195):
        out, index = "", 0
        vis = [c for c in chars if c["text"].strip()]
        while index < len(vis):
            c = vis[index]
            if "Times" in c["fontname"] and c["size"] > 20:
                colour = (round(c["non_stroking_color"][0], 2),
                          round(c["non_stroking_color"][1], 2))
                end = index + 1
                while end < len(vis) and "Times" in vis[end]["fontname"] \
                        and vis[end]["size"] < 20:
                    end += 1
                rest = "".join(o["text"] for o in vis[index + 1:end])
                out += r"\rlap{\kern%.2fbp\bodmasword[%s]{%s}{%s}}" % (
                    c["x0"] - 204.09, names[colour], c["text"], rest)
                index = end
            else:
                tail = chars[chars.index(c):]
                out += r"\rlap{\kern%.2fbp %s}" % (c["x0"] - 204.09,
                                                   m6.tex(tail))
                break
        display(w, base, out + r"\strut{}")


def page15(page, raw):
    w = m6.Writer()
    w.box = ""
    w.tight = {78.14, 374.73}  # hai dòng mẫu nén khoảng trắng cho vừa
    m6.paragraph(w, page.lines(72, 85, 200))
    bodmas(w, page)
    m6.paragraph(w, page.lines(230, 255, 200))
    m6.heading(w, page.lines(270, 282, 200)[0], "l2")
    m6.paragraph(w, page.lines(286, 310, 200))
    for base, chars in page.lines(312, 362, 200):
        display(w, base, shifted(chars, 204.09))
    m6.paragraph(w, page.lines(368, 380, 200))
    m6.paragraph(w, page.lines(386, 398, 200))
    # danh sách bullet của lớp; dòng có phân số giãn thêm
    w.add(r"\begin{igcbullet*}")
    previous = None
    for base, chars in page.lines(405, 455, 200):
        text = [c for c in chars if c["text"] != "•"]
        if not any(c["text"].strip() for c in text):
            continue
        # 20.49: khoảng mặc định của lớp từ đoạn trước tới mục đầu
        extra = (base - w.prev - 20.49 if previous is None
                 else base - previous - 14.83)
        if abs(extra) > 0.1:
            w.add(r"\par\vskip%.2fbp" % extra)
        body = (m6.positional(text) if m6.has_vector(text)
                else m6.tex(text))
        w.add(r"\item " + body)
        previous = base
    w.add(r"\end{igcbullet*}")
    w.prev, w.after = previous, "text"
    canvas(w, page, raw, 10, (204.34, 481.16, 589.36, 562.59))
    canvas(w, page, raw, 11, (204.34, 593.84, 589.36, 718.01))
    return w, []


def page17(page, raw):
    w = m6.Writer()
    w.box = ""
    m6.exercise(w, page, 70, 155, 204.1, 15, start=3)
    m6.heading(w, page.lines(162, 172, 200)[0], "l2")
    m6.paragraph(w, page.lines(176, 212, 200))
    m6.paragraph(w, page.lines(218, 242, 200))
    canvas(w, page, raw, 12, (204.34, 272.91, 589.36, 389.05))
    w.forced = {565.59}
    m6.exercise(w, page, 420, 740, 204.1, 16)
    notes = [m9.note(page, "hint", top, bottom, nowrap=True)
             for top, bottom in (
        (160.39, 253.8), (258.69, 322.1), (326.49, 405.9),
        (444.81, 548.2), (618.4, 691.8))]
    return w, notes


BUILDERS = {15: page15, 17: page17}


def build():
    """Trả ({folio: tex}, {folio: refs})."""
    found = sorted(RAW.glob("5.*.pdf"))
    if not found:
        return {}, {}
    out, refs = {}, {}
    with pdfplumber.open(found[0]) as pdf:
        for folio, builder in BUILDERS.items():
            raw = pdf.pages[INDEX[folio]]
            page = Page(raw, folio)
            writer, notes = builder(page, raw)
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
        (OUT / ("m10-p%d.tex" % folio)).write_text(out.get(folio, ""),
                                                   encoding="utf-8", newline="\n")
    print("gen_m10_fixture.py:", "đã sinh" if refs else "không có PDF mẫu, fixture rỗng")


if __name__ == "__main__":
    main()

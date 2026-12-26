#!/usr/bin/env python3
"""gen_m11_fixture.py -- p.18, p.14 -> out/m11-p*.tex.

Dùng lại bộ sinh M10. Toán mẫu vẽ bằng hình khai ở VECTOR / VECTOR_ROOT; giá
trị đồ thị nhiệt độ p.14 đọc trên hình (TEMPERATURE).
"""
import pdfplumber

import gen_m6_fixture as m6
import gen_m9_fixture as m9
import gen_m10_fixture as m10
import gen_m13_fixture as m13

OUT, RAW = m6.OUT, m6.RAW
INDEX = {14: 12, 18: 16}
SECTION = {14: 5, 18: 6}
op = m10.op

VECTOR = {18: [
    op(254.1, 81.34, "−"),
    op(251.4, 95.59, "+"),
    op(264.6, 95.59, "×"),
    op(352.1, 82.84, "−"),
    op(344.2, 97.09, "×"),
    op(442.2, 83.34, "−"),
    op(451.1, 97.59, "×"),
    op(257.5, 119.83, "×"),
    op(265.0, 134.08, "÷"),
    op(392.2, 119.83, "−"),
    op(413.1, 119.83, "+"),
    op(373.5, 134.08, "−"),
    op(250.6, 187.58, "+"),
    op(271.9, 187.58, "×"),
    op(449.2, 187.58, "−"),
    op(549.0, 187.58, "−"),
    op(379.2, 222.52, "×"),
    op(246.5, 239.37, "+"),
    op(254.6, 256.37, "−")]}
VECTOR_ROOT = {18: [(351.6, 367.3, 97.09), (264.8, 280.7, 119.83)]}
m9.VECTOR.update(VECTOR)
m9.VECTOR_ROOT.update(VECTOR_ROOT)

# đồ thị p.14: 15 ngày liên tiếp; khung dữ liệu trên trang mẫu
TEMPERATURE = [1, 0, 3, 2, -1, 1, -3, -3, 4, 2, 3, 7, 5, 4, 9]
GRAPH = {"x0": 279.09, "x1": 562.1, "top": 115.0, "bottom": 256.5}


class Page(m10.Page):
    MERGE = 1.7

    def __init__(self, pdf_page, folio):
        self.BAR = 5.6 if folio == 18 else 9  # p.18 có phân số một chữ số
        super().__init__(pdf_page, folio)


def graph(page, raw, anchor_x, anchor_base):
    """Đồ thị đặt theo toạ độ, gắn vào dòng đề tại (anchor_x, anchor_base)."""
    labels = []
    for base, chars in page.lines(99, 296, 190):
        for group in m6.segments(chars, 1.8):
            a, b = chars.index(group[0]), chars.index(group[-1])
            labels.append(
                r"\rlap{\kern%.2fbp\lower%.2fbp\hbox{\color{COL01}\igcTypFIG"
                r" %s}}" % (group[0]["x0"] - anchor_x,
                            group[0]["base"] - anchor_base,
                            m6.tex(chars[a:b + 1])))
    points = ",".join("%d/%d" % (i, v) for i, v in enumerate(TEMPERATURE))
    body = (r"\begin{igcgraph}[inline,w=%.2fbp,h=%.2fbp,xmax=14,ymin=-4,"
            r"ymax=10,xfine=0.2,yfine=0.4]\igcgridlines\igcpolyline{%s}"
            r"\igcdots{%s}\end{igcgraph}"
            % (GRAPH["x1"] - GRAPH["x0"], GRAPH["bottom"] - GRAPH["top"],
               points, points))
    # tiêu đề đồ thị trong mẫu là chữ đã đổi thành đường: vẽ lại từ đường
    outlines = [o for o in raw.curves
                if 98 < o["top"] < 115 and o["x0"] > 300 and o.get("fill")]
    labels.append(r"\rlap{\igcvector{%s}}" % m13.paths(
        outlines, anchor_x, anchor_base, glyphs=True))
    return (r"\rlap{\kern%.2fbp\lower%.2fbp\hbox{%s}}"
            % (GRAPH["x0"] - anchor_x, GRAPH["bottom"] - anchor_base, body)
            + "".join(labels))


def page14(page, raw):
    w = m6.Writer()
    w.box = ""
    m6.heading(w, page.lines(75, 85, 195)[0], "l3")
    figure = graph(page, raw, 212.6, 97.02)
    page.chars = [c for c in page.chars
                  if not (99 < c["base"] < 296 and c["x0"] > 190)]
    w.forced = {550.88}
    m6.exercise(w, page, 90, 610, 198.4, 13, start=2)
    for index, line in enumerate(w.out):
        if line.startswith(r"\item "):
            w.out[index] = r"\item \smash{%s}" % figure + line[6:]
            break
    m6.heading(w, page.lines(625, 640, 150)[0], "l1")
    w.forced = {662.56}
    m6.paragraph(w, page.lines(645, 690, 195))
    # mẫu đặt dòng cuối ở 733.9, dưới đáy khung chữ (731.34)
    w.add(r"\enlargethispage{6bp}")
    w.add(r"\begin{igcbullet*}")
    previous = None
    for base, chars in page.lines(695, 740, 195):
        text = [c for c in chars if c["text"] != "•"]
        if not any(c["text"].strip() for c in text):
            continue
        if previous is None:
            w.add(r"\par\vskip%.2fbp" % (base - w.prev - 20.49))
        w.add(r"\item " + m6.tex(text))
        previous = base
    w.add(r"\end{igcbullet*}")
    notes = [m9.note(page, "hint", 324.61, 368.0, nowrap=True)]
    return w, notes


def page18(page, raw):
    w = m6.Writer()
    w.box = ""
    for c in page.chars:  # câu 6(f): căn bậc ba cao hơn nhãn 3.0
        if abs(c["base"] - 254.37) < 0.3 and c["x0"] > 340:
            c["base"] = 257.37
        elif abs(c["base"] - 249.99) < 0.3 and c["x0"] > 340:
            c["base"] = 253.4  # chỉ số căn bậc ba đi cùng dấu căn
    m6.exercise(w, page, 60, 262, 198.4, 16, start=4)
    # câu 6(h) nằm CAO hơn 6(g): hai hàng một cột, (h) trước
    w.out.pop()  # \end{exercise}
    for base, chars in page.lines(262, 322, 197):
        letter = next(c["text"] for c in chars
                      if c["text"].strip() and c["text"].isalpha())
        x, gap, body = m6.split_parts(chars)[0]
        w.add(r"\igcSkipBefore{%.2fbp}" % (base - w.prev))
        w.add(r"\begin{subparts}[from=%d,tabs={%.2fbp/%.2fbp}]" % (
            ord(letter) - ord("a") + 1, x - 212.57, gap))
        w.add(r"\item " + body)
        w.add(r"\end{subparts}")
        w.prev = base
    w.add(r"\end{exercise}")
    m6.heading(w, page.lines(330, 342, 150)[0], "l1")
    w.tight = {354.04}  # mẫu nén khoảng trắng đoạn này
    m6.paragraph(w, page.lines(348, 395, 195))
    m6.paragraph(w, page.lines(400, 425, 195))
    m10.canvas(w, page, raw, 13, (48.44, 455.28, 583.69, 685.99), option="")
    notes = [m9.note(page, "fastforward", 193.11, 318.0)]
    return w, notes


BUILDERS = {14: page14, 18: page18}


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
            reference = m10.refs_of(Page(raw, folio))
            writer, notes = builder(page, raw)
            out[folio] = "\n".join([
                "% SINH TỰ ĐỘNG từ PDF mẫu", r"\clearpage",
                r"\igcSetPageContext[chapter=1,unit=1]{body}",
                r"\setcounter{chapter}{1}\setcounter{section}{%d}"
                r"\setcounter{page}{%d}" % (SECTION[folio], folio),
                r"\igcFooterLabel{Unit 1: Number}"
                r"\igcRunningHead[1]{Reviewing number concepts}"]
                + notes + writer.out) + "\n\\clearpage\n"
            refs[str(folio)] = reference
    return out, refs


def main():
    OUT.mkdir(exist_ok=True)
    out, refs = build()
    for folio in BUILDERS:
        (OUT / ("m11-p%d.tex" % folio)).write_text(out.get(folio, ""),
                                                   encoding="utf-8", newline="\n")
    print("gen_m11_fixture.py:", "đã sinh" if refs else "không có PDF mẫu, fixture rỗng")


if __name__ == "__main__":
    main()

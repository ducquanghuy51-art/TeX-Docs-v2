#!/usr/bin/env python3
"""gen_m12_fixture.py -- p.7, p.13 -> out/m12-p*.tex.

Sàng số (\\igcsieve), đồ thị log (igcgraph, toạ độ chấm ĐỌC từ hình của mẫu),
trục số (\\igcnumberline). Hai ảnh chụp p.13 không tái tạo (ô giữ chỗ, ART-FIG).
"""
import pdfplumber

import gen_m6_fixture as m6
import gen_m7_fixture as m7
import gen_m9_fixture as m9
import gen_m10_fixture as m10

OUT, RAW = m6.OUT, m6.RAW
INDEX = {7: 5, 13: 11}
SECTION = {7: 3, 13: 4}
# dấu trừ mẫu vẽ bằng hình ở bài 1.13 câu 1 (d), (m)
m9.VECTOR.update({13: [m10.op(254.6, 608.48, "−"), m10.op(254.0, 650.53, "−")]})
PRIMES = [n for n in range(2, 101)
          if all(n % d for d in range(2, int(n ** 0.5) + 1))]
# khung đồ thị log trên mẫu: năm 1955..2015, 10^2..10^8
LOG = {"x0": 286.1, "x1": 456.2, "top": 355.1, "bottom": 525.2}


def times(chars, size=""):
    return r"{\igcTypFIG%s %s}" % (size, m6.tex(chars))


def at(x, base, anchor_x, anchor_base, body):
    """Đặt body tại (x, base) của trang, gắn vào dòng ở (anchor_x, anchor_base)."""
    return r"\rlap{\kern%.2fbp\lower%.2fbp\hbox{%s}}" % (
        x - anchor_x, base - anchor_base, body)


def labels(page, top, bottom, left, anchor_x, anchor_base, gap=1.8):
    out = []
    for base, chars in page.lines(top, bottom, left):
        for group in m6.segments(chars, gap):
            a, b = chars.index(group[0]), chars.index(group[-1])
            out.append(at(group[0]["x0"], group[0]["base"], anchor_x,
                          anchor_base, r"\color{COL01}" + times(chars[a:b + 1])))
    return "".join(out)


def drop(page, top, bottom, left):
    page.chars = [c for c in page.chars
                  if not (top < c["base"] < bottom and c["x0"] > left)]


def page7(page, raw):
    w = m6.Writer()
    w.box = ""
    # sàng số ở đầu trang: đặt tuyệt đối, kèm cột chú giải bên phải
    crossed = ",".join(str(n) for n in range(1, 101) if n not in PRIMES)
    sieve = (r"\igcsieve[inline,cellw=28.41bp,cellh=17.07bp,size=11.5bp]{%s}{%s}"
             % (",".join(map(str, PRIMES)), crossed))
    notes_text = [r"\igc@abs{%.2fbp}{%.2fbp}{\hbox{%s}}" % (
        m6.first_x(chars), base, times(chars))
        for base, chars in page.lines(75, 240, 466)]
    frame = (r"\igc@abs{464.8bp}{242.1bp}{\hbox{\color{COL01}"
             r"\vrule width.5bp height171bp depth0bp\kern124bp"
             r"\vrule width.5bp height171bp depth0bp}}"
             r"\igc@abs{464.8bp}{242.1bp}{\hbox{\color{COL01}"
             r"\vrule width124.5bp height.25bp depth.25bp}}"
             r"\igc@abs{464.8bp}{71.4bp}{\hbox{\color{COL01}"
             r"\vrule width124.5bp height.25bp depth.25bp}}")
    w.add(r"\makeatletter\igc@topline\igc@absblock{\igc@abs{180.7bp}{71.4bp}"
          r"{%s}%s%s}\igc@nextbaseline{266.7bp}\makeatother"
          % (sieve, "".join(notes_text), frame))
    drop(page, 60, 250, 0)
    # đồ thị log gắn vào dòng cuối đoạn trên nó
    figure = labels(page, 325, 560, 190, 204.09, 314.7)
    drop(page, 325, 560, 190)
    dots = []
    for o in raw.curves:
        if o.get("fill") and tuple(o.get("non_stroking_color") or ())[:3:2] \
                == (0.0, 1.0) and LOG["top"] < o["top"] < LOG["bottom"]:
            year = ((o["x0"] + o["x1"]) / 2 - LOG["x0"]) \
                / (LOG["x1"] - LOG["x0"]) * 60
            power = 2 + (LOG["bottom"] - (o["top"] + o["bottom"]) / 2) \
                / (LOG["bottom"] - LOG["top"]) * 6
            dots.append("%.2f/%.3f" % (year, power))
    graph = (r"\begin{igcgraph}[inline,w=%.2fbp,h=%.2fbp,xmax=60,ymin=2,ymax=8,"
             r"xfine=10,yfine=1]\igcgridlines\igcdots[igcGraphLine]{%s}"
             r"\end{igcgraph}" % (LOG["x1"] - LOG["x0"],
                                  LOG["bottom"] - LOG["top"], ",".join(dots)))
    figure = at(LOG["x0"], LOG["bottom"], 204.09, 314.7, graph) + figure
    intro = page.lines(260, 320, 200)
    # đoạn này mẫu nén khoảng trắng: đặt từng mảnh; đồ thị gắn vào dòng cuối
    w.add(r"\noindent " + r"\igcbr ".join(
        m6.positional(cs) for _, cs in intro[:-1])
          + r"\igcbr \leavevmode\smash{%s}" % figure
          + m6.positional(intro[-1][1]) + r"\par")
    w.prev, w.after = intro[-1][0], "text"
    m6.paragraph(w, page.lines(570, 610, 200))

    def inline(text, row, start):  # (a) ngay trên dòng đề câu 3
        if text:
            text = text.rstrip() + r"\igcbr "
        return text + m7.labelled(row, start)

    # câu 3(b): nhãn riêng cách (a) 14.84 -> hàng câu con của lớp
    m6.exercise(w, page, 620, 685, 204.1, 7, inline=inline)
    w.out.pop()
    rows = page.lines(685, 710, 204)
    x, gap, body = m6.split_parts(rows[0][1])[0]
    body += r"\igcbr " + m6.tex(rows[1][1])
    w.add(r"\igcSkipBefore{%.2fbp}" % (rows[0][0] - w.prev))
    w.add(r"\begin{subparts}[from=2,tabs={%.2fbp/%.2fbp}]\item %s"
          r"\end{subparts}" % (x - 218.27, gap, body))
    w.prev = rows[1][0]
    w.add(r"\igcSkipBefore{%.2fbp}" % (721.65 - w.prev))
    w.add(r"\item " + m6.positional(
        [c for c in page.lines(715, 730, 214)[0][1] if c["x0"] > 214]))
    w.add(r"\end{exercise}")
    notes = [m9.note(page, "hint", 260.11, 303.6, nowrap=True),
             m9.note(page, "fastforward", 649.8, 702.0)]
    return w, notes


def page13(page, raw):
    w = m6.Writer()
    w.box = ""
    first = page.lines(80, 90, 150)[0]
    w.add(r"\igcTopShift{%.2fbp}" % (first[0] - 85.19))
    m6.heading(w, first, "l1")
    # ảnh chụp: ô giữ chỗ đúng khung, gắn vào dòng đầu của chú thích
    caption = page.lines(236, 262, 200)
    holders = "".join(at(
        im["x0"], im["bottom"], 204.09, caption[0][0],
        r"\color{black!12}\vrule width%.2fbp height%.2fbp depth0bp" % (
            im["width"], im["height"]))
        for im in raw.images if 90 < im["top"] < 120 and im["width"] > 60)
    for number, (base, chars) in enumerate(caption):
        head = r"\smash{%s}" % holders if number == 0 else ""
        m10.display(w, base, r"%s{\igcTypCAP %s}" % (
            head, m6.tex(chars).replace(r"\textbf", "")))
    w.forced = {310.92, 334.92}  # TeX giữ thêm chữ ở dòng trước
    m6.paragraph(w, page.lines(265, 340, 200))
    m6.exercise(w, page, 345, 450, 204.1, 12)
    m6.heading(w, page.lines(466, 476, 200)[0], "l2")
    intro = page.lines(480, 502, 200)
    ticks = page.lines(515, 530, 200)
    line = at(396.82, ticks[0][0], 204.09, intro[-1][0],
              r"\kern-142bp\igcnumberline{-10}{10}{14.2bp}")
    drop(page, 515, 530, 190)
    w.add(r"\par\noindent " + m6.tex(intro[0][1]) + r"\igcbr \smash{%s}" % line
          + m6.tex(intro[1][1]) + r"\par")
    w.prev, w.after = intro[-1][0], "text"
    bold = page.lines(545, 558, 200)[0]
    m10.display(w, bold[0], r"\kern%.2fbp{\igcTypCAP %s}" % (
        m6.first_x(bold[1]) - 204.09,
        m6.tex(bold[1]).replace(r"\textbf", "")))
    m6.exercise(w, page, 565, 735, 204.1, 13)
    notes = [hint_list(page, 95.49, 210.2), m9.note(
        page, "fastforward", 480.4, 532.6),
        m9.note(page, "hint", 587.95, 641.4, nowrap=True)]
    return w, notes


def hint_list(page, top, bottom):
    """Hộp lề có danh sách bullet (CMP-43 trong hộp Hint)."""
    lead, items = [], []
    for base, chars in page.lines(top, bottom, 40, 192):
        text = [c for c in chars if c["text"] != "•"]
        if not any(c["text"].strip() for c in text):
            continue
        x = m6.first_x(text)
        if x < 60 and not items:
            lead.append(r"\mbox{%s}" % m6.tex(text))
        elif any(abs(base + 3 - c["base"]) < 0.2 for c in page.chars
                 if c["text"] == "•"):
            items.append(r"\item \rlap{%s}\strut{}" % m6.tex(text))
        else:
            items[-1] += r"\igcbr \rlap{%s}\strut{}" % m6.tex(text)
    return "\\igcSideAt{%.2fbp}\\hint{%s\\begin{igcbullet}%s\\end{igcbullet}}%%" % (
        top, r"\igcbr ".join(lead), "".join(items))


BUILDERS = {7: page7, 13: page13}


def drawn(folio, row):
    """Chữ do hình dựng lại (số trong sàng, nhãn trục số): không so theo chữ."""
    base, x, _ = row
    if folio == 7:
        return base < 250 and x < 466
    return 515 < base < 530 and x > 190


def build():
    """Trả ({folio: tex}, {folio: refs})."""
    found = sorted(RAW.glob("5.*.pdf"))
    if not found:
        return {}, {}
    out, refs = {}, {}
    with pdfplumber.open(found[0]) as pdf:
        for folio, builder in BUILDERS.items():
            raw = pdf.pages[INDEX[folio]]
            page = m10.Page(raw, folio)
            reference = [row for row in m10.refs_of(m10.Page(raw, folio))
                         if not drawn(folio, row)]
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
        (OUT / ("m12-p%d.tex" % folio)).write_text(out.get(folio, ""),
                                                   encoding="utf-8", newline="\n")
    print("gen_m12_fixture.py:", "đã sinh" if refs else "không có PDF mẫu, fixture rỗng")


if __name__ == "__main__":
    main()

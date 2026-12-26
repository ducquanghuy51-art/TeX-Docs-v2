#!/usr/bin/env python3
"""gen_m13_fixture.py -- p.8, p.11 -> out/m13-p*.tex.

Hộp ví dụ và hộp lề đọc khung từ hình của mẫu. Cây thừa số, phép chia theo
cột, hình vuông, hình lập phương: ĐƯỜNG VẼ ĐỌC từ PDF mẫu tại chỗ rồi vẽ lại
bằng \\igcvector (không lưu trong dự án). Ngoặc nhọn dưới thừa số dùng
\\igcunderbrace theo bề rộng đo trên mẫu.
"""
import pdfplumber

import gen_m6_fixture as m6
import gen_m9_fixture as m9
import gen_m10_fixture as m10

OUT, RAW = m6.OUT, m6.RAW
INDEX = {8: 6, 11: 9}
SECTION = {8: 3, 11: 4}
HINT = (0.0, 0.03, 0.189, 0.0)
FRAME = (0.67, 0.41, 0.0, 0.0)


def colour_of(value):
    if isinstance(value, (int, float)):
        value = (value,)
    value = tuple(value or ())
    if len(value) == 1:  # xám một thành phần: 1.0 của mẫu là mực đen
        return "{black}", value
    if len(value) == 4:
        return "{rgb:black,0;white,1}", value
    return "{black}", value


def spec(value):
    """Màu của mẫu -> khai báo TikZ (cmyk giữ nguyên thành phần)."""
    if isinstance(value, (int, float)):
        value = (value,)
    if value is not None and len(value) == 4:
        return "{cmyk,1:cyan,%.3f;magenta,%.3f;yellow,%.3f;black,%.3f}" % value
    return "COL01"


def paths(objects, ox, oy, glyphs=False):
    """Lệnh TikZ vẽ lại các hình, toạ độ bp so với (ox, oy), y hướng xuống."""
    out = []
    for o in objects:
        steps = []
        for item in o.get("path") or []:
            op, points = item[0], item[1:]
            pts = ["(%.2f,%.2f)" % (p[0] - ox, p[1] - oy) for p in points]
            if op == "m":
                steps.append(pts[0])
            elif op == "l":
                steps.append("-- " + pts[0])
            elif op == "c":
                steps.append(".. controls %s and %s .. %s" % tuple(pts))
            elif op == "h":
                steps.append("-- cycle")
        if not steps:
            continue
        if glyphs:  # chữ đã đổi thành đường: gộp một path, tô chẵn-lẻ
            out.append(" ".join(steps) + " -- cycle")
            continue
        options = []
        if o.get("fill"):
            options.append("fill=" + spec(o.get("non_stroking_color")))
        if o.get("stroke"):
            options.append("draw=" + spec(o.get("stroking_color")))
            options.append("line width=%.2fbp" % (o.get("linewidth") or 0.5))
            if o.get("dash") and o["dash"][0]:
                options.append("dash pattern=on %.1fbp off %.1fbp" % (
                    o["dash"][0][0], o["dash"][0][-1]))
        if options:
            out.append(r"\path[%s] %s;" % (",".join(options), " ".join(steps)))
    if glyphs:
        return r"\path[fill=COL01,even odd rule] %s;" % " ".join(out)
    return "".join(out)


def same(value, want):
    value = tuple(value or ()) if not isinstance(value, float) else (value,)
    return len(value) == len(want) and all(
        abs(a - b) < 0.005 for a, b in zip(value, want))


def drawing(raw, box):
    """Mọi nét đen và đỏ (nhánh cây, vòng tròn, vạch chia) trong một khung."""
    x0, y0, x1, y1 = box
    picked = []
    for o in raw.lines + raw.curves:
        colour = o.get("stroking_color") if o.get("stroke") else None
        if colour is None or not (x0 < o["x0"] and o["x1"] < x1
                                  and y0 < o["top"] < y1):
            continue
        if isinstance(colour, float):
            colour = (colour,)
        black = len(colour) == 1 or (len(colour) == 4 and colour[0] < 0.1
                                     and colour[1] > 0.8)
        if black:
            picked.append(o)
    return picked


def boxes(raw, colour, filled):
    found = []
    for r in raw.rects:
        value = r.get("non_stroking_color" if filled else "stroking_color")
        if (r.get("fill") if filled else r.get("stroke")) and same(value, colour) \
                and r["width"] > 100:
            box = (r["x0"], r["top"], r["x1"], r["bottom"])
            if box not in found:
                found.append(box)
    return sorted(found, key=lambda b: b[1])


def hints(page, raw):
    return [m9.note(page, "hint", b[1], b[3] + 0.1, nowrap=True)
            for b in boxes(raw, HINT, True)]


def add_to_canvas(w, extra):
    """Chèn thêm lệnh \\weat vào lệnh \\wecanvas vừa sinh."""
    for index in range(len(w.out) - 1, -1, -1):
        if w.out[index].startswith("\\wecanvas"):
            w.out[index] = w.out[index][:-1] + "%\n" + extra + "}"
            return


def page8(page, raw):
    w = m6.Writer()
    w.box = ""
    # mẫu nén khoảng trắng ở câu 6 và đoạn "Every composite..."
    w.forced = {110.47, 122.47, 134.47, 264.81}
    w.tight = {110.47, 252.81}
    m6.exercise(w, page, 70, 200, 198.4, 7, start=4)
    m6.heading(w, page.lines(212, 222, 195)[0], "l2")
    m6.paragraph(w, page.lines(228, 240, 195))
    m6.paragraph(w, page.lines(244, 270, 195))
    box = boxes(raw, FRAME, False)[0]
    m10.canvas(w, page, raw, 5, box)
    add_to_canvas(w, r"\weat{0bp}{0bp}{\igcvector{%s}}" % paths(
        drawing(raw, box), box[0], box[1]))
    notes = [m9.note(page, "tip", 91.6, 169.0, family="Minion")]
    return w, notes + hints(page, raw)


def braces(raw, box):
    """Glyph ngoặc nhọn (không có mã chữ) -> lệnh igcunderbrace đúng bề rộng."""
    pieces = sorted((c for c in raw.chars if c["text"].startswith("(cid")
                     and box[1] < c["top"] < box[3] and c["x0"] < box[0] + 200),
                    key=lambda c: (round(raw.height - c["matrix"][5]), c["x0"]))
    groups = []
    for c in pieces:
        base = raw.height - c["matrix"][5]
        last = groups[-1] if groups else None
        if last and abs(last[2] - base) < 1 and c["x0"] - last[1] < 5:
            last[1] = max(last[1], c["x1"])
        else:
            groups.append([c["x0"], c["x1"], base])
    return [r"\weat{%.2fbp}{%.2fbp}{\igcunderbrace{%.2fbp}}" % (
        a - box[0], base - 1.6 - box[1], z - a) for a, z, base in groups]


def drawn_times(raw, box):
    """Dấu nhân mẫu vẽ bằng hình: ô đen cao 4.64; ô rộng chứa hai dấu."""
    out, size = [], 4.64
    for r in raw.rects:
        if box[1] < r["top"] < box[3] and r["x0"] < box[0] + 200                 and r.get("fill") and abs(r["height"] - size) < 0.05                 and same(r.get("non_stroking_color"), (0, 0, 0, 1)):
            spots = [r["x0"]]
            if r["width"] > 2 * size:
                spots.append(r["x1"] - size)
            out += [r"\weat{%.2fbp}{%.2fbp}{\igcop{×}}" % (
                x - box[0] - 0.1, r["bottom"] + 0.07 - box[1]) for x in spots]
    return out


def page11(page, raw):
    w = m6.Writer()
    w.box = ""
    # ngoặc nhọn là glyph không có mã chữ: dựng lại bằng \igcunderbrace
    page.chars = [c for c in page.chars if not c["text"].startswith("(cid")
                  # mảnh của ngoặc bị nhận nhầm là dấu chấm thập phân
                  and not (c["text"] == "." and c["base"] > 600 and c["x0"] < 250)]
    intro = page.lines(70, 98, 200)
    captions = page.lines(216, 240, 200)
    figure = drawing_all(raw, (200, 100, 560, 215))
    numbers = []
    for base, chars in page.lines(100, 215, 200):
        for group in m6.segments(chars, 3.0):
            numbers.append((group[0]["x0"], base, m6.plain(group)))
    page.chars = [c for c in page.chars
                  if not (100 < c["base"] < 215 and c["x0"] > 200)]
    anchor = intro[-1][0]
    art = r"\rlap{\kern-204.09bp\raisebox{%.2fbp}[0pt][0pt]{\igcvector{%s}}}" % (
        anchor, paths(figure, 0, 0))
    art += "".join(r"\rlap{\kern%.2fbp\lower%.2fbp\hbox{\igcTypFIG %s}}" % (
        x - 204.09, base - anchor, text) for x, base, text in numbers)
    for index, (base, chars) in enumerate(intro):
        body = m6.positional(chars) if m6.has_vector(chars) else m6.tex(chars)
        head = r"\leavevmode\smash{%s}" % art if index == len(intro) - 1 else ""
        if index == 0:
            w.add(r"\noindent " + body + r"\par")
            w.prev, w.after = base, "text"
        else:
            m10.display(w, base, head + body)
    for base, chars in captions:
        parts = []
        for group in m6.segments(chars, 25.0):
            a, b = chars.index(group[0]), chars.index(group[-1])
            text = m6.tex(chars[a:b + 1]).replace(r"\textbf", "")
            parts.append(r"\rlap{\kern%.2fbp\igcTypCAP %s}" % (
                group[0]["x0"] - 204.09, text))
        m10.display(w, base, r"\leavevmode " + "".join(parts) + r"\strut{}")
    m6.heading(w, page.lines(258, 272, 200)[0], "l2")
    w.add(r"\par\vskip2bp")
    for number, (base, chars) in enumerate(page.lines(275, 325, 200)):
        body = m6.positional(chars)
        if number == 0:
            w.add(r"\noindent " + body + r"\par")
            w.prev, w.after = base, "text"
        else:
            m10.display(w, base, body)
    first, second = boxes(raw, FRAME, False)[:2]
    m10.canvas(w, page, raw, 8, first)
    m10.canvas(w, page, raw, 9, second, option="")
    add_to_canvas(w, "%\n".join(braces(raw, second)
                                     + drawn_times(raw, second)))
    return w, hints(page, raw)


def drawing_all(raw, area):
    x0, y0, x1, y1 = area
    ordered = [o for o in raw.iter_layout_objects(raw.layout._objs)
               if o["object_type"] in ("rect", "line", "curve")]
    picked = [o for o in ordered
              if x0 < o["x0"] and o["x1"] < x1 and y0 < o["top"] < y1]
    return picked


BUILDERS = {8: page8, 11: page11}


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
            sample = m10.Page(raw, folio)
            reference = [row for row in m10.refs_of(sample)
                         if not drawn(folio, row)]
            if folio == 11:  # hộp ví dụ 9 trải cả cột lề: đọc theo dòng liền
                reference += wide_rows(sample, 540, 735)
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


def drawn(folio, row):
    """Chữ nằm trong hình dựng lại: không so theo đoạn."""
    base, x, _ = row
    if folio == 11 and row[2] == ".":  # mảnh ngoặc nhọn, không phải chữ
        return True
    return folio == 11 and (100 < base < 215 and x > 200 or base > 540
                            and base < 735)


def wide_rows(page, top, bottom):
    rows = []
    for base, chars in page.lines(top, bottom, 40):
        keep = [c for c in chars if not any(k in c for k in m10.SPECIAL)
                and not c["text"].startswith("(cid")]
        if any(c["text"].strip() for c in keep):
            for group in m6.segments(keep):
                if m6.plain(group) == ".":
                    continue
                rows.append((group[0]["base"], group[0]["x0"], m6.plain(group)))
    return rows


def main():
    OUT.mkdir(exist_ok=True)
    out, refs = build()
    for folio in BUILDERS:
        (OUT / ("m13-p%d.tex" % folio)).write_text(out.get(folio, ""),
                                                   encoding="utf-8", newline="\n")
    print("gen_m13_fixture.py:", "đã sinh" if refs else "không có PDF mẫu, fixture rỗng")


if __name__ == "__main__":
    main()

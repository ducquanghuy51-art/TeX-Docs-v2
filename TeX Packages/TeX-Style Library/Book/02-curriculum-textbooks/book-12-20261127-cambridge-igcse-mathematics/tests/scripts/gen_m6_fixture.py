#!/usr/bin/env python3
"""gen_m6_fixture.py -- dựng lại p.2, p.4, p.5 của mẫu -> out/m6-fixture.tex.

Chữ trích tại chỗ từ PDF trong ../../raw, không lưu trong dự án. PAGES chỉ mô
tả BỐ CỤC (khoảng toạ độ y của từng khối, tham số hộp), không chứa chữ mẫu.
Khoảng cách dọc: dùng mặc định của .sty; chỗ mẫu lệch mặc định quá 0.1 thì ghi
\\igcSkipBefore. Phân số xếp chồng (chữ 58% trên và dưới cùng chỗ) được gộp
thành \\igcfrac; chữ số của phân số không nằm trong phép so đoạn chữ.
"""
import re
from pathlib import Path

import pdfplumber

TESTS = Path(__file__).resolve().parent
RAW = TESTS.parent.parent / "raw"
OUT = TESTS / "out"
SPECIAL = {c: "\\" + c for c in "&%$#_{}"}
# (folio, trang PDF mẫu Chapter content, danh sách khối)
PAGES = [
    (2, 0), (4, 2), (5, 3),
]


class Page:
    MERGE = 0.6  # hai baseline lệch ít hơn mức này là cùng một dòng

    def __init__(self, pdf_page):
        self.page = pdf_page
        self.chars = []
        for c in pdf_page.chars:
            base = round(pdf_page.height - c["matrix"][5], 2)
            if 55 < base < 750 and "Wingdings" not in c["fontname"]:
                self.chars.append(dict(c, base=base))
        self.underline(pdf_page)

    def underline(self, page):
        """Nét gạch chân thừa số trong ô ví dụ -> thuộc tính của ký tự."""
        strokes = [o for o in page.lines
                   if o["height"] < 0.1 and o["width"] < 120
                   and o.get("stroking_color") in (1.0, (1.0,), [1.0])]
        for number, o in enumerate(strokes):
            for c in self.chars:
                if abs(o["top"] - c["base"] - 0.9) < 0.4 and o["x0"] - 0.3                         < (c["x0"] + c["x1"]) / 2 < o["x1"] + 0.3:
                    c["ul"] = number

    def lines(self, top, bottom, left, right=700):
        """Các dòng (kể cả chỉ số dưới / trên gộp vào dòng chính)."""
        picked = [c for c in self.chars if top < c["base"] < bottom
                  and left <= c["x0"] < right]
        main, scripts = {}, []
        for c in picked:
            if c["size"] < 6.5:
                scripts.append(c)
            else:
                main.setdefault(c["base"], []).append(c)
        # gộp các baseline lệch nhỏ (SymbolStd lệch tới 0.2)
        merged = []
        for base in sorted(main):
            if merged and base - merged[-1][0] < self.MERGE:
                merged[-1][1].extend(main[base])
            else:
                merged.append([base, list(main[base])])
        for c in scripts:
            near = [row for row in merged if abs(c["base"] - row[0]) < 5.0]
            if near:
                row = min(near, key=lambda r: abs(r[0] - c["base"]))
                row[1].append(dict(c, script=row[0] - c["base"]))
        for row in merged:
            bases = [c["base"] for c in row[1]
                     if "script" not in c and c["size"] > 6.5
                     and not any(k in c for k in ("rad", "big", "vop"))]
            if bases:
                row[0] = max(sorted(set(bases)), key=bases.count)
        out = []
        for base, chars in merged:
            chars = fractions(clean(chars))
            if any(c["text"].strip() for c in chars):
                out.append((base, chars))
        return out


def fractions(chars):
    """Gộp cụm chỉ số trên + dưới chồng nhau thành một ký tự giả mang phân số."""
    scripts = sorted((c for c in chars if "script" in c and c["text"].strip()),
                     key=lambda c: c["x0"])
    clusters = []
    for c in scripts:
        if clusters and c["x0"] < max(o["x1"] for o in clusters[-1]) + 0.3:
            clusters[-1].append(c)
        else:
            clusters.append([c])
    for group in clusters:
        low, high = min(c["base"] for c in group), max(c["base"] for c in group)
        if high - low < 3:
            continue
        num = [c for c in group if c["base"] - low < 1]
        den = [c for c in group if high - c["base"] < 1]
        x0, x1 = min(c["x0"] for c in group), max(c["x1"] for c in group)
        pseudo = dict(num[0], text="\x00", x0=x0, x1=x1, script=0,
                      frac=(num, den))
        chars = [c for c in chars if c not in group
                 and not (not c["text"].strip()
                          and x0 - 0.3 < (c["x0"] + c["x1"]) / 2 < x1 + 0.3)]
        chars = sorted(chars + [pseudo], key=lambda c: c["x0"])
    return chars


def frac_tex(c):
    def part(chars):
        kept = []  # mẫu in chồng một số glyph hai lần
        for o in sorted(chars, key=lambda o: o["x0"]):
            if not any(k["text"] == o["text"] and abs(k["x0"] - o["x0"]) < 1.2
                       for k in kept):
                kept.append(o)
        chars = kept
        text = "".join(o["text"] for o in chars)
        italic = chars[0]["fontname"].endswith("It")
        return r"\textit{%s}" % text if italic else text
    return r"\igcfrac{%s}{%s}" % tuple(part(p) for p in c["frac"])


FRAC_PAD = 0.52  # bằng token frac.pad


def tight_fractions(chars):
    """Dòng có từ ba phân số (ô bảng): mẫu giãn chữ tay, đặt từng mảnh theo x."""
    pieces, run = [], []
    for c in chars:
        if "frac" in c or not c["text"].strip():
            if run:
                pieces.append((run[0]["x0"], tex(run)))
                run = []
            if "frac" in c:
                pieces.append((c["x0"] - FRAC_PAD, frac_tex(c)))
        else:
            run.append(c)
    if run:
        pieces.append((run[0]["x0"], tex(run)))
    start = pieces[0][0]
    return "".join(r"\rlap{\kern%.2fbp %s}" % (x - start, t)
                   for x, t in pieces) + r"\strut{}"


def clean(chars):
    out = []
    for c in sorted(chars, key=lambda c: c["x0"]):
        if out and not c["text"].strip() and c["x0"] < out[-1]["x1"] - 0.5:
            continue
        out.append(c)
    # ký tự trắng "ảo": hai chữ hai bên sát nhau thì mẫu không có khoảng trắng
    kept = []
    for i, c in enumerate(out):
        if not c["text"].strip() and kept and kept[-1]["text"].strip():
            after = next((o for o in out[i + 1:] if o["text"].strip()), None)
            if after and after["x0"] - kept[-1]["x1"] < 0.6:
                continue
        kept.append(c)
    return kept


def plain(chars):
    return "".join(c["text"] for c in chars).strip()


def first_x(chars):
    return next(c["x0"] for c in chars if c["text"].strip())


def tex(chars, base_style=""):
    """Chuỗi TeX giữ đậm / nghiêng / từ khoá / chỉ số của một dãy ký tự."""
    runs = []
    underline = None
    for index, c in enumerate(chars):
        mark = c.get("ul", underline if not c["text"].strip() else None)
        if mark != underline:
            if underline is not None:
                runs.append(["raw", "}"])
            if mark is not None:
                runs.append(["raw", r"\igculine{"])
            underline = mark
        if "blank" in c:
            runs.append(["raw", r"\igcblank{}"])
            continue
        if "key" in c:  # phím máy tính: nhãn là chữ nằm trong phím
            runs.append(["raw", r"\calckey{%s}" % tex(c["key"])])
            continue
        if "big" in c:
            parts = []
            for part in c["big"]:
                part = sorted(part, key=lambda o: o["x0"])
                parts.append(boxed(part) if loose(part)
                             else r"\hbox{%s}" % tex(part))
            runs.append(["raw", r"\hbox to%.2fbp{\hss\igcexamfrac{%s}{%s}\hss}"
                         % (c["x1"] - c["x0"], parts[0], parts[1])])
            continue
        if "rad" in c:
            if c.get("index"):
                runs.append(["raw", r"\igcsqrt[%s]{\kern3.36bp }" % c["index"]])
                continue
            # biểu thức dưới căn bắt đầu đúng x của mẫu
            shift = c["rad"][0]["x0"] - c["x0"] - 6.7 if c["rad"] else 0
            if abs(shift) > 0.15:
                runs.append(["raw", r"\kern%.2fbp " % shift])
            inner = (boxed(c["rad"]) if loose(c["rad"]) else tex(c["rad"])) if c["rad"] else r"\kern%.2fbp " % max(
                0, c["x1"] - c["x0"] - 7.4)
            after = next((o for o in chars[index + 1:] if o["text"].strip()), None)
            if not c["rad"] and after and after["x0"] - c["x1"] > 1:
                runs.append(["raw", r"\rlap{\igcsqrt{%s}}\kern%.2fbp " %
                             (inner, after["x0"] - c["x0"])])
            else:
                piece = r"\igcsqrt{%s}" % inner
                follow = chars[index + 1] if index + 1 < len(chars) else None
                if c["rad"] and follow and follow["text"].strip():
                    # không có ký tự trắng: giữ vị trí ký tự sau như mẫu
                    width = c["rad"][-1]["x1"] - c["rad"][0]["x0"]
                    space = follow["x0"] - c["x0"] - width - 7.4
                    if space > 0.3:
                        piece += r"\kern%.2fbp " % space
                rise = c["base"] - c.get("true_base", c["base"])
                if abs(rise) > 1.7:  # căn nằm cao / thấp hơn hàng
                    piece = r"\raisebox{%.2fbp}[0pt][0pt]{%s}" % (rise, piece)
                runs.append(["raw", piece])
            continue
        if "frac" in c:
            piece = frac_tex(c)
            after = chars[index + 1] if index + 1 < len(chars) else None
            if after and after["text"] in ".,":
                piece += r"\kern%.2fbp " % (after["x0"] - c["x1"] - FRAC_PAD)
            runs.append(["raw", piece])
            continue
        if not c["text"].strip() and 0 < index < len(chars) - 1:
            before, after = chars[index - 1], chars[index + 1]
            gap = after["x0"] - before["x1"]
            # khoảng hẹp chuẩn của mẫu (ADR-14) -> lệnh của lớp
            if "MinionPro" in before["fontname"] and abs(before["size"] - 10)                     < 0.1 and before["text"].strip() and after["text"].strip()                     and 1.05 <= gap <= 1.35:
                runs.append(["raw", r"\igcthinsp{}"])
                continue
            if before["text"].isdigit() and after["text"].isdigit()                     and gap < 1.9:
                runs.append(["raw", r"\kern%.2fbp " % gap])
                continue
        font = c["fontname"].split("+")[-1]
        colour = c["non_stroking_color"]
        style = ""
        if "script" in c:
            style = r"\igcsub" if c["script"] < 0 else r"\igcsup"
        elif "SymbolStd" in font and c["text"].strip():
            style = r"\igcop"
        elif base_style == "we" and font == "Formata-Medium":
            style = r"\welabel"
        elif len(colour) == 4 and colour[0] > 0.9 and colour[1] > 0.4 \
                and colour[2] < 0.05 and colour[3] < 0.05:
            style = r"\keyword"
        elif font == "MinionPro-Bold" or (font == "Formata-Bold" and base_style == "we"):
            style = r"\textbf"
        elif font in ("MinionPro-It", "Formata-LightItalic", "Formata-Italic"):
            style = r"\textit"
        if not c["text"].strip() and runs and runs[-1][0] != "raw":
            style = runs[-1][0] if runs[-1][0] not in (r"\igcsub", r"\igcsup") else ""
        if runs and runs[-1][0] == style:
            runs[-1][1] += c["text"]
        else:
            runs.append([style, c["text"]])
    if underline is not None:
        runs.append(["raw", "}"])
    out = ""
    for style, text in runs:
        if style == "raw":
            out += text
            continue
        text = "".join(SPECIAL.get(ch, ch) for ch in text)
        text = text.replace("ﬁ", "fi").replace("ﬂ", "fl")
        text = text.replace("∴", r"\igctherefore{}")
        # ô vuông và dấu mũ trên phím: Formata không có glyph
        text = text.replace("◻", r"\igcblank{}").replace("∧", r"\textasciicircum{}")
        if style:
            body = text.rstrip()
            out += "%s{%s}%s" % (style, body, text[len(body):]) if body else text
        else:
            out += text
    return out.strip()


def segments(chars, gap=5.0):
    """Tách dòng tại khoảng trống rộng (cột tab)."""
    visible = [c for c in chars if c["text"].strip()]
    out = [[visible[0]]]
    for c in visible[1:]:
        if c["x0"] - out[-1][-1]["x1"] > gap:
            out.append([c])
        else:
            out[-1].append(c)
    return out


class Writer:
    """Sinh TeX, theo dõi baseline trước để chỉ ghi \\igcSkipBefore khi cần."""

    def __init__(self):
        self.out = []
        self.prev = None  # baseline (hoặc đáy khối) phía trước
        self.after = "text"
        self.tight = set()
        self.forced = set()  # baseline mẫu phải bắt đầu dòng mới

    def add(self, text):
        self.out.append(text)

    def skip(self, target, default):
        if self.prev is not None and abs(target - self.prev - default) > 0.1:
            self.out.append(r"\igcSkipBefore{%.2fbp}" % (target - self.prev))


def paragraph(w, lines):
    gap = None
    if w.prev is not None:
        gap = lines[0][0] - w.prev
    if gap is not None and w.after == "text" and abs(gap - 17.67) > 0.1:
        w.add(r"\par\vskip%.2fbp" % (gap - 17.67))
    if gap is not None and w.after == "heading" and abs(gap - w.expect) > 0.1:
        w.add(r"\par\vskip%.2fbp\prevdepth=0bp" % (gap - w.expect))
    if w.after == "box" and gap is not None:
        w.add(r"\par\vskip%.2fbp\prevdepth=0bp" % (gap - 17.67))
    text = ""
    # mẫu nén khoảng trắng để chữ vừa dòng (lớp không co khoảng trắng): đoạn
    # có dòng nằm trong w.tight được đặt từng mảnh theo x
    if any(base in w.tight for base, _ in lines):
        text = r"\igcbr ".join(positional(chars) for _, chars in lines)
        lines_left = []
    else:
        lines_left = lines
    for line_base, chars in lines_left:
        joint = r" \igcbr " if line_base in w.forced else " "
        text += (joint if text else "") + tex(chars)
    w.add(r"\noindent " if w.after != "text" else "")
    w.add(text + r"\par")
    w.prev, w.after = lines[-1][0], "text"


def heading(w, line, kind):
    base, chars = line
    command = {"l1": ("section", 36.4), "l2": ("subsection", 28),
               "l3": ("subsubsection", 28)}[kind]
    if w.prev is not None:
        w.skip(base, command[1])
    title = [c for c in chars if "Condensed" not in c["fontname"] and c["x0"] > 190]
    w.add(r"\%s{%s}" % (command[0], plain(title).replace("ﬁ", "fi")))
    w.prev, w.after = base, "heading"
    # khoảng mặc định tiêu đề -> thân của lớp (token title.to.text, sec.after.*)
    w.expect = {"l1": 17.67, "l2": 14.84, "l3": 17.67}[kind]


def exercise(w, page, top, bottom, left, number, numbox=None, start=0,
             inline=None):
    """Khối câu hỏi: số Formata ở cột chính, nhãn (a) in đậm."""
    lines = page.lines(top, bottom, left - 1)
    items = []  # ["q", base, [dòng]] | ["parts", base, [(base, [đoạn])]]
    for base, chars in lines:
        chars = [c for c in chars if not (c["fontname"].endswith("Dax-Bold")
                                          and c["size"] > 12)]
        if not any(c["text"].strip() for c in chars):
            continue
        lead = next(c for c in chars if c["text"].strip())
        if "Formata" in lead["fontname"] and abs(lead["x0"] - left) < 1:
            body = chars[chars.index(lead):]
            k = 0
            while k < len(body) and (body[k]["text"].isdigit()):
                k += 1
            items.append(["q", base, [(base, body[k:])]])
        elif (inline and items and items[-1][0] == "q"
              and plain(items[-1][2][0][1]).startswith("(")
              and base - items[-1][2][-1][0] < 12.5):
            items[-1][2].append((base, chars))
        elif re.match(r"\([a-z]\)", plain(chars)):
            if not items or items[-1][0] != "parts":
                items.append(["parts", base, []])
            items[-1][2].append((base, chars))
        else:
            items[-1][2].append((base, chars))
    w.add(r"\setcounter{igcExercise}{%d}" % (number - 1))
    w.add(r"\begin{exercise}")
    if start:  # bài tập đang dở: giữ số câu, không in lại tiêu đề
        w.add(r"\setcounter{igcQuestion}{%d}"
              r"\makeatletter\global\igc@exheadfalse\makeatother" % start)
    first, had_parts = True, False
    if numbox:  # (baseline hàng số, các số)
        w.skip(numbox[0], 23.66)
        w.add(r"\numberbox{%s}" % ",".join(numbox[1]))
        w.prev, w.after = numbox[0], "numbox"
    for kind, base, rows in items:
        if kind == "q":
            if first:
                default = {"we": 34.32, "table": 28.42}.get(w.after, 23.66)
                default = 34.32 if w.after == "box" and w.box == "we" else default
                default = 28.42 if w.after == "box" and w.box == "table" else default
            else:
                default = 17.67 if had_parts else 20.5
            w.skip(base, default)
            # đề bài nhiều đoạn: hai dòng cách quá 13 là đoạn mới trong câu
            text, last = "", rows[0][0]
            for row_base, row in rows:
                if row_base - last > 13:
                    text += r"\par\vskip%.2fbp\noindent " % (row_base - last - 12)
                elif text:
                    text += (r" ~igcbr ".replace("~", chr(92))
                             if row_base in w.forced else " ")
                lead = next(c for c in row if c["text"].strip())
                if lead["text"] == "(" and "Bold" in lead["fontname"] and inline:
                    text = inline(text, row, left + 14.17)
                else:
                    text += (positional(row) if any(b in w.tight for b, _ in rows)
                             else tex(row))
                last = row_base
            if first and w.prev is None and abs(base - 78.14) > 0.1:
                text = (r"\vrule width0bp height%.2fbp depth0bp{}"
                        % (10 + base - 78.14)) + text
            w.add(r"\item " + text)
            first, had_parts = False, False
            w.prev, w.after = rows[-1][0], "question"
            continue
        if w.prev is None:  # trang mở đầu bằng hàng câu con
            w.add(r"\noindent\mbox{}\par")
            w.prev = 78.14
        w.skip(base, 18.0)
        had_parts = True
        table, bases = [], []
        for row_base, chars in rows:
            cells = split_parts(chars)
            if cells:
                table.append(cells)
                bases.append([row_base, row_base])
            else:  # dòng nối: ghép vào mục ngay trước
                cx, g, body = table[-1][-1]
                table[-1][-1] = (cx, g, body + r"\igcbr " + spaced(chars))
                bases[-1][1] = row_base
        columns = max(len(r) for r in table)
        lead = next(c for c in rows[0][1] if c["text"].strip())
        letters = [c["text"] for c in rows[0][1]
                   if c["text"].strip() and c["x0"] > lead["x0"]]
        first_letter = letters[0] if letters else "a"
        offset = ord(first_letter) - ord("a") + 1             if "a" <= first_letter <= "z" else 1
        if columns == 1:
            x, gap = table[0][0][0], table[0][0][1]
            w.add(r"\begin{subparts}[from=%d,tabs={%.2fbp/%.2fbp}]"
                  % (offset, x - left - 14.17, gap))
        else:
            wide = next(r for r in table if len(r) == columns)
            tabs = ", ".join("%.2fbp/%.2fbp" % (cx - left - 14.17, g)
                             for cx, g, _ in wide)
            w.add(r"\begin{subparts}[from=%d,tabs={%s}]" % (offset, tabs))
        stops = ([(cx + g) for cx, g, _ in wide] if columns > 1
                 else [table[0][0][0] + table[0][0][1]])
        for index, cells in enumerate(table):
            fixed = []
            for number, (cx, g, body) in enumerate(cells):
                delta = cx + g - stops[number]
                if 0.12 < abs(delta) < 1.5:
                    body = r"\mbox{}\kern%.2fbp " % delta + body
                fixed.append((cx, g, body))
            line = " ".join(r"\item " + body for _, _, body in fixed)
            if index:
                extra = bases[index][0] - bases[index - 1][1] - 12
                if abs(extra) > 0.1:
                    line = r"\igcRowGap{%.2fbp}" % extra + line
            if index and columns > 1 and len(table[index - 1]) < columns:
                line = r"\igcRowBreak{}" + chr(10) + line
            w.add(line)
        w.add(r"\end{subparts}")
        w.prev, w.after = rows[-1][0], "question"
    w.add(r"\end{exercise}")


def split_parts(chars):
    """[(x nhãn, khoảng nhãn->chữ, chữ TeX)] theo các nhãn (a), (b)..."""
    visible = [c for c in chars if c["text"].strip()]
    starts = []
    for i, c in enumerate(visible[:-2]):
        if c["text"] == "(" and visible[i + 2]["text"] == ")" \
                and visible[i + 1]["text"].isalpha() \
                and "Bold" in c["fontname"] and "Bold" in visible[i + 1]["fontname"]:
            starts.append(i)
    out = []
    for n, i in enumerate(starts):
        end = starts[n + 1] if n + 1 < len(starts) else len(visible)
        body = visible[i + 3:end]
        a, b = chars.index(body[0]), chars.index(body[-1])
        out.append((visible[i]["x0"], body[0]["x0"] - visible[i]["x0"],
                    spaced(chars[a:b + 1])))
    return out


def worked(w, page, number, spec):
    """spec: top/bottom hộp, mép, vị trí cột, các hàng ô (đỉnh, đáy)."""
    x0, y0, x1 = spec["box"]
    column = spec.get("column", False)
    split, right = spec["split"], spec["right"]
    labels = spec["labels"]
    cell_x = (30.99 if labels else 11.59) if not column else spec["cell_x"]
    options = ["split=%.2fbp" % (split - x0), "right=%.2fbp" % (x1 - right)]
    if column:
        options.append("column")
        options.append("cellx=%.2fbp" % cell_x)
    stem = page.lines(y0, spec["cells"][0][0], x0, x1)
    gap = spec["cells"][0][0] - stem[-1][0]
    if abs(gap - 11) > 0.1:
        options.append("cellgap=%.2fbp" % gap)
    tab_top = y0 - 19.88
    w.add(r"\setcounter{igcWE}{%d}" % (number - 1))
    if w.prev is not None:
        w.skip(tab_top, 15.44)
    w.add(r"\begin{workedexample}[%s]" % ",".join(options))
    rows = []
    for _, chars in stem:
        groups = segments(chars, 4.0)
        if len(groups) == 2 and re.fullmatch(r"\([a-z]\)", plain(groups[0])):
            rest = chars[chars.index(groups[1][0]):]
            rows.append(r"\weitem{%s}{%s}" % (plain(groups[0]), tex(rest, "we")))
        else:
            rows.append(spaced(chars, "we"))
    text = rows[0]
    for (above, _), (below, _), row in zip(stem, stem[1:], rows[1:]):
        extra = below - above - 12
        text += (r"\par\vskip%.2fbp\noindent " % extra if extra > 0.5
                 else r"\igcbr ") + row
    w.add(r"\westem{%s}" % text)
    for top, bottom in spec["cells"]:
        left = page.lines(top, bottom, x0 + cell_x - 1, split - 1)
        other = page.lines(top, bottom, split - 1, right)
        label = page.lines(top, bottom, x0, x0 + cell_x - 1) if labels else []
        w.add(r"\wecell%s{%s}{%s}" % (
            "[%s]" % plain(label[0][1]) if label else "",
            cell_text(left, top), cell_text(other, top)))
    w.add(r"\end{workedexample}")
    w.prev, w.after, w.box = spec["cells"][-1][1] + 12.25, "box", "we"


def has_vector(chars):
    return any(k in c for c in chars
               for k in ("rad", "big", "vop", "key", "blank"))


def boxed(chars):
    """Như positional nhưng hộp có bề rộng thật (dưới dấu căn, trong phân số)."""
    width = max(c["x1"] for c in chars) - min(c["x0"] for c in chars)
    return r"\hbox to%.2fbp{%s\hss}" % (width, positional(chars, strut=False))


def loose(chars):
    return any(q["x0"] - p["x1"] > 0.35 for p, q in zip(chars, chars[1:]))


def positional(chars, style="", strut=True):
    """Dòng toán dựng tay của mẫu: mỗi mảnh liền nhau đặt đúng x của mẫu."""
    pieces, run = [], []
    for c in chars:
        special = any(k in c for k in ("rad", "big", "key", "blank"))
        gap = run and c["x0"] - run[-1]["x1"] > 0.35
        if run and (special or gap or not c["text"].strip()):
            pieces.append(run)
            run = []
        if special:
            pieces.append([c])
        elif c["text"].strip():
            run.append(c)
    if run:
        pieces.append(run)
    start = pieces[0][0]["x0"]
    return r"\leavevmode " + "".join(r"\rlap{\kern%.2fbp %s}" % (p[0]["x0"] - start,
                                               tex(p, style))
                   for p in pieces) + (r"\strut{}" if strut else "")


def spaced(chars, style=""):
    """Cụm cách xa nhau trong một dòng: đặt mỗi cụm ở đúng khoảng lệch x."""
    if has_vector(chars):
        return positional(chars, style)
    groups = segments(chars, 9.0)
    fine = segments(chars, 4.0)  # nhãn và số cũng đặt tuyệt đối
    if len(groups) == 1:
        return tex(chars, style)
    groups, start = fine, fine[0][0]["x0"]
    out = ""
    for group in groups:
        a, b = chars.index(group[0]), chars.index(group[-1])
        out += "\\rlap{\\kern%.2fbp %s}" % (group[0]["x0"] - start,
                                            tex(chars[a:b + 1], style))
    return out + r"\strut{}"


def cell_text(lines, top):
    """Nối các dòng trong ô; dòng trống giữa hai khối giữ bằng dòng rỗng."""
    out, expected = [], top + 11.14
    for base, chars in lines:
        while base - expected > 6:
            out.append(r"\strut")
            expected += 12
        out.append(spaced(chars, "we"))
        expected = base + 12
    return r"\igcbr ".join(out)


# hộp lề dàn tay: (lệnh, đỉnh hộp, đáy vùng chữ)
SIDE = {
    2: [("hint", 118.65, 182.0), ("fastforward", 188.0, 240.3),
        ("hint", 300.57, 343.93), ("fastforward", 418.89, 495.2),
        ("hint", 607.23, 670.58)],
    4: [("fastforward", 676.0, 728.3)],
    5: [("hint", 205.85, 230.53), ("hint", 240.44, 293.8),
        ("fastforward", 589.33, 665.0)],
}


FORCED = {(2, 607.23)}


def side_notes(page, folio):
    out = []
    for command, top, bottom in SIDE[folio]:
        rows = [ln for ln in page.lines(top + (11 if command != "hint" else 0),
                                        bottom, 40, 192)
                if "Formata" in ln[1][0]["fontname"]]
        # FORCED: hộp có ngắt dòng không tái lập được bằng độ rộng chung
        # (p.2 cần hộp hẹp hơn 0.6 bp so với p.5): ép ngắt như mẫu
        joiner = r"\igcbr " if (folio, top) in FORCED else " "
        text = joiner.join(tex(cs) for _, cs in rows)
        out.append("\\igcSideAt{%.2fbp}\\%s{%s}%%" % (top, command, text))
    return out


def table(w, page, spec):
    rows = []
    bounds = spec["rows"]
    for top, bottom in zip(bounds, bounds[1:]):
        cells = []
        for left, right in zip(spec["cols"], spec["cols"][1:]):
            lines = page.lines(top, bottom, left, right - 1)
            text, last = "", None
            for line_base, cs in lines:
                if last is not None:  # dòng chứa phân số được giãn thêm
                    text += (r"\par\vskip%.2fbp\noindent " % (line_base - last - 12)
                             if line_base - last > 13 else r"\igcbr ")
                many = sum("frac" in c for c in cs) >= 3
                text += tight_fractions(cs) if many else tex(cs)
                last = line_base
            # dòng đầu có phân số bị mẫu đẩy xuống: chèn dòng rỗng bù
            if lines:
                drop = lines[0][0] - (top + 12.77)
                if drop > 1:
                    text = (r"\leavevmode\par\vskip%.2fbp\noindent " % (drop - 12)
                            + text)
            cells.append(text)
        height = bottom - top
        auto = 12 * max(1, max(c.count(r"\igcbr") + 1 for c in cells)) + 6.27
        rows.append(["[%.2fbp]" % height if abs(height - auto) > 0.1 else ""]
                    + cells)
    head = page.lines(spec["top"], bounds[0], spec["cols"][0], 700)
    titles = [plain(s) for s in segments(head[0][1], 20)]
    if w.prev is not None:
        w.skip(spec["top"], 15.92)
    body = "\n".join(r"\defrow%s{%s}{%s}{%s}" % tuple(r) for r in rows)
    w.add(r"\definitiontable{%s}{%s}{%s}{%%" % tuple(titles) + "\n" + body + "}")
    w.prev, w.after, w.box = bounds[-1], "box", "table"


def page2(page):
    w = Writer()
    w.box = ""
    heading(w, page.lines(80, 90, 150)[0], "l1")
    paragraph(w, page.lines(95, 110, 198))
    table(w, page, {"top": 118.78, "cols": [198.4, 294.0, 486.9, 584],
                    "rows": [137.05, 179.32, 209.59, 239.86, 270.32, 300.59,
                             330.86, 385.13]})
    exercise(w, page, 405, 700, 198.4, 1)
    return w


def page4(page):
    w = Writer()
    w.box = ""
    worked(w, page, 1, {"box": (48.44, 90.46, 583.69), "split": 238.17,
                        "right": 569.98, "labels": True,
                        "cells": [(129.36, 180.50), (187.63, 214.77)]})
    exercise(w, page, 250, 465, 198.4, 3)
    heading(w, page.lines(480, 495, 195)[0], "l3")
    paragraph(w, page.lines(500, 525, 198))
    worked(w, page, 2, {"box": (48.44, 554.62, 583.69), "split": 245.43,
                        "right": 571.60, "labels": False,
                        "cells": [(580.52, 619.66)]})
    exercise(w, page, 655, 730, 198.4, 4)
    return w


def page5(page):
    w = Writer()
    w.box = ""
    exercise_tail(w, page)
    heading(w, page.lines(120, 135, 195)[0], "l2")
    paragraph(w, page.lines(130, 165, 204))
    worked(w, page, 3, {"box": (204.34, 196.08, 589.36), "split": 375.63,
                        "right": 577.77, "labels": True, "column": True,
                        "cell_x": 30.79,
                        "cells": [(239.97, 303.11), (310.24, 349.38),
                                  (356.51, 407.65)]})
    exercise(w, page, 440, 720, 204.1, 5)
    return w


def exercise_tail(w, page):
    """Câu 2 còn lại của bài tập trang trước ở đầu p.5."""
    lines = page.lines(70, 100, 203)
    body = []
    for _, chars in lines:  # mẫu ngắt dòng cưỡng bức trong câu này
        lead = next(c for c in chars if c["text"].strip())
        rest = chars[chars.index(lead) + 1:] if lead["text"].isdigit() else chars
        body.append(tex(rest))
    # trang này mẫu đặt dòng đầu thấp hơn mặc định 78.14
    strut = ""
    if abs(lines[0][0] - 78.14) > 0.1:  # thanh chống: baseline = đỉnh khung + cao
        strut = r"\vrule width0bp height%.2fbp depth0bp{}" % (10 + lines[0][0] - 78.14)
    w.add(r"\setcounter{igcExercise}{3}")
    w.add(r"\begin{exercise}\setcounter{igcQuestion}{1}"
          r"\makeatletter\global\igc@exheadfalse\makeatother")
    w.add(r"\item " + strut + r"\igcbr ".join(body))
    w.add(r"\end{exercise}")
    w.prev, w.after = lines[-1][0], "question"


BUILDERS = {2: page2, 4: page4, 5: page5}


def build():
    """Trả (tex, refs); refs[folio] = [(baseline, x, chữ)] của cột chính + hộp."""
    found = sorted(RAW.glob("5.*.pdf"))
    if not found:
        return "", {}
    out, refs = [], {}
    with pdfplumber.open(found[0]) as pdf:
        for folio, index in PAGES:
            page = Page(pdf.pages[index])
            writer = BUILDERS[folio](page)
            # hộp lề dàn tay: ghi ở đầu trang, đỉnh tuyệt đối
            writer.out[:0] = side_notes(page, folio)
            out.append("\n".join([
                r"\clearpage",
                r"\igcSetPageContext[chapter=1,unit=1]{body}",
                r"\setcounter{chapter}{1}\setcounter{section}{0}"
                r"\setcounter{page}{%d}" % folio,
                r"\igcFooterLabel{Unit 1: Number}"
                r"\igcRunningHead[1]{Reviewing number concepts}"] + writer.out))
            rows = []
            for base, chars in page.lines(60, 735, 192):
                for group in segments([c for c in chars if "script" not in c]):
                    rows.append((base, group[0]["x0"], plain(group)))
            for base, chars in page.lines(60, 735, 40, 192):
                rows.append((base, first_x(chars),
                             plain([c for c in chars if "script" not in c])))
            refs[str(folio)] = rows
    return "% SINH TỰ ĐỘNG từ PDF mẫu\n" + "\n".join(out) + "\n\\clearpage\n", refs


def main():
    OUT.mkdir(exist_ok=True)
    data, refs = build()
    (OUT / "m6-fixture.tex").write_text(data, encoding="utf-8", newline="\n")
    mark = r"\clearpage" + "\n" + r"\igcSetPageContext"
    cut = data.find(mark, data.find(mark) + 1)
    tail = "\n" + r"\clearpage" + "\n"
    for name, part in (("m6-p2", data[:cut] + tail), ("m6-p45", data[cut:])):
        (OUT / (name + ".tex")).write_text(part if data else "", encoding="utf-8",
                                           newline="\n")
    print("gen_m6_fixture.py:", "đã sinh" if refs else "không có PDF mẫu, fixture rỗng")


if __name__ == "__main__":
    main()

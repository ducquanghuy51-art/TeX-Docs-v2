#!/usr/bin/env python3
"""gen_m7_fixture.py -- dựng lại p.20 (Summary) và p.21 (Examination practice)
của mẫu -> out/m7-summary.tex, out/m7-exam.tex.

Chữ trích tại chỗ từ PDF trong ../../raw, không lưu trong dự án.
Summary: ngắt dòng để TeX TỰ dàn (không ép). Exam: mỗi dòng của mẫu thành một
lệnh; cụm tab đặt theo x của mẫu; khoảng dọc dùng mặc định, lệch quá 0.1 thì
ghi \\igcSkipBefore. Dấu căn và phân số trong mẫu là hình vẽ, được dựng bằng
\\igcsqrt, \\igcexamfrac.
"""
import re

import pdfplumber

import gen_m6_fixture as m6

OUT, RAW = m6.OUT, m6.RAW
TEXT_X = 104.88  # chữ câu hỏi trên trang exam mẫu (recto)
NUM_X = 87.87
EMPTY_RADICAL = 3.36  # dấu căn rỗng trong Summary rộng 10.76
RADICAL_TAIL = 1.38   # mẫu để dấu chấm sau dấu căn bậc hai xa thêm
# trang 20, baseline dòng ngay SAU chỗ ngắt: TeX dàn cả đoạn nên giữ được thêm
# một từ ở dòng trước; ép ngắt như mẫu (chỉ một chỗ)
FORCED = {413.72}


def sample(pattern):
    found = sorted(RAW.glob(pattern))
    return found[0] if found else None


def refs_of(lines):
    rows = []
    for base, chars in lines:
        for group in m6.segments([c for c in chars if "script" not in c]):
            rows.append((base, group[0]["x0"], m6.plain(group)))
    return rows


# ---------------- Summary ----------------
def summary_item(lines):
    """Nối các dòng của một mục, chèn dấu căn tại chỗ mẫu vẽ hình."""
    words = []
    for base, chars in lines:
        text = m6.tex(chars)
        # "căn bậc hai là √ ." : khoảng trống trước dấu chấm đứng riêng
        visible = [c for c in chars if c["text"].strip() and "script" not in c]
        if len(visible) > 1 and visible[-1]["text"] == "." \
                and visible[-1]["x0"] - visible[-2]["x1"] > 9:
            cube = any("script" in c and c["text"] == "3"
                       and c["x0"] > visible[-2]["x1"] - 1 for c in chars)
            if cube:
                text = re.sub(r"\s*(\\igc\w+\{3\})?\s*\.$", "", text)
                text += r" \igcsqrt[3]{\kern%.2fbp}." % EMPTY_RADICAL
            else:
                text = re.sub(r"\s*\.$", "", text)
                text += (r" \igcsqrt{\kern%.2fbp}\kern%.2fbp ."
                         % (EMPTY_RADICAL, RADICAL_TAIL))
        if base in FORCED and words:
            words[-1] += r" \igcbr"
        words.append(text)
    return " ".join(words)


def summary_column(page, left, right, drop=0):
    lines = page.lines(105, 700, left - 1, right)
    head, rest = lines[0], lines[1:]
    bullets = [c["base"] for c in page.chars
               if c["text"] == "•" and left - 1 <= c["x0"] < left + 5]
    body = [(b, [c for c in cs if c["text"] != "•"]) for b, cs in rest]
    body = [(b, cs) for b, cs in body if any(c["text"].strip() for c in cs)]
    items = []
    for base, chars in body:
        if any(abs(base + 2.0 - b) < 0.1 for b in bullets):
            items.append([])
        items[-1].append((base, chars))
    tex = "\\summarycolumn%s{%s}{%%\n%s}" % (
        "[%.1fbp]" % drop if drop else "", m6.plain(head[1]), "\n".join(r"\item " + summary_item(i) for i in items))
    return tex, refs_of([head] + body)


def build_summary():
    path = sample("6.*.pdf")
    if not path:
        return "", []
    with pdfplumber.open(path) as pdf:
        page = m6.Page(pdf.pages[0])
        first, refs1 = summary_column(page, 48.19, 340)
        # mau ha cot phai 6.4; lop mac dinh de hai cot ngang nhau
        second, refs2 = summary_column(page, 343.19, 600, drop=6.4)
    tex = "\n".join([r"\begin{chaptersummary}", first, second,
                     r"\end{chaptersummary}"])
    return tex, refs1 + refs2


# ---------------- Examination practice ----------------
def labelled(chars, start):
    """Nhãn (a), (iv)... và chữ sau nhãn đặt đúng x của mẫu (tính từ start)."""
    vis = [c for c in chars if c["text"].strip()]
    marks = []
    for i, c in enumerate(vis):
        if c["text"] != "(":
            continue
        close = next((j for j in range(i + 2, min(i + 6, len(vis)))
                      if vis[j]["text"] == ")"), None)
        if close and re.fullmatch(r"[a-h]|[iv]+", m6.plain(vis[i + 1:close]))                 and "Bold" in vis[i + 1]["fontname"]:
            marks.append((i, close))
    if not marks:
        return m6.spaced(chars)

    def piece(first, last):
        a, b = chars.index(vis[first]), chars.index(vis[last])
        return r"\rlap{\kern%.2fbp %s}" % (vis[first]["x0"] - start,
                                           m6.tex(chars[a:b + 1]))
    out = piece(0, marks[0][0] - 1) if marks[0][0] else ""
    for n, (i, close) in enumerate(marks):
        end = marks[n + 1][0] if n + 1 < len(marks) else len(vis)
        out += piece(i, close) + piece(close + 1, end - 1)
    return out + r"\strut{}"


def indented(chars):
    """Dòng bắt đầu tại x của mẫu (tính từ cột chữ câu hỏi)."""
    shift = m6.first_x(chars) - TEXT_X
    lead = r"\kern%.2fbp " % shift if abs(shift) > 0.1 else ""
    return lead + labelled(chars, m6.first_x(chars))


def part_cells(chars):
    """[(x nhãn, khoảng nhãn->chữ, TeX)] cho hàng (a) (b) (c) in đậm."""
    out = m6.split_parts(chars)
    return out


def dedupe(chars):
    """Mẫu in chồng cùng một glyph nhiều lần trong phân số."""
    out = []
    for c in sorted(chars, key=lambda c: c["x0"]):
        if c["text"].strip() and not any(
                o["text"] == c["text"] and abs(o["x0"] - c["x0"]) < 1.5 for o in out):
            out.append(c)
    return out


def fraction_texts(page):
    num = dedupe([c for c in page.chars if 671 < c["base"] < 674 and c["x0"] < 560])
    den = dedupe([c for c in page.chars if 685 < c["base"] < 688 and c["x0"] < 560])
    out = []
    for lo, hi in ((115, 185), (200, 275)):
        top = "".join(c["text"] for c in num if lo < c["x0"] < hi)
        parts = m6.segments([c for c in den if lo < c["x0"] < hi], 3.0)
        # toán tử + và × trong mẫu là hình vẽ, không có trong lớp chữ
        a, b, c = ["".join(ch["text"] for ch in g) for g in parts]
        # khoảng quanh toán tử hẹp hơn \, để gạch phân số rộng đúng như mẫu
        out.append((top, r"%s\kern1.15bp+\kern1.15bp %s\kern1.15bp\igcop{×}"
                         r"\kern1.15bp %s" % (a, b, c)))
    return out


def build_exam():
    path = sample("7.*.pdf")
    if not path:
        return "", []
    with pdfplumber.open(path) as pdf:
        page = m6.Page(pdf.pages[0])
        # radicand "400" lệch baseline 0.05: nhập vào dòng (iii)
        lines = page.lines(125, 710, 60)
        fractions = fraction_texts(page)
    lines = [(b, cs) for b, cs in lines if not (671 < b < 674 or 685 < b < 688)]
    w = m6.Writer()
    w.add(r"\begin{exampractice}")
    prev, after, past, index = None, "title", False, 0

    def skip(base, default):
        if prev is not None and abs(base - prev - default) > 0.1:
            w.add(r"\igcSkipBefore{%.2fbp}" % (base - prev))

    while index < len(lines):
        base, chars = lines[index]
        visible = [c for c in chars if c["text"].strip()]
        x = visible[0]["x0"]
        index += 1
        if visible[0]["size"] > 20:  # tiêu đề trang
            continue
        if visible[0]["size"] > 12:  # tiêu đề mục
            title = m6.plain(chars)
            if after != "title":
                skip(base, 27.0)
            past = title.startswith("Past")
            w.add(r"\examsection{%s}" % title)
            prev, after = base, "section"
        elif abs(x - NUM_X) < 0.5:  # câu hỏi mới
            body = [c for c in chars if c["x0"] >= TEXT_X - 0.5]
            skip(base, 14.84 if after == "section" else 19.0)
            if past:
                block = [(base, body)]
                while not (lines[index][1][0]["size"] < 9):
                    block.append(lines[index])
                    index += 1
                source = m6.plain(lines[index][1]).strip("[]")
                src_base = lines[index][0]
                index += 1
                marks, content, last = "", "", base
                for row_base, row in block:
                    mark = [c for c in row if c["x0"] > 550]
                    row = [c for c in row if c["x0"] <= 550]
                    if mark:
                        marks = m6.plain(mark).strip("[]")
                    labels = m6.plain(row)
                    if labels.replace(" ", "") == "(a)(b)":
                        piece = ""
                        for label, (num, den) in zip(("(a)", "(b)"), fractions):
                            lx = [c for c in row if c["text"] == "("][
                                ("(a)", "(b)").index(label)]["x0"]
                            fx = {"(a)": 121.89, "(b)": 210.27}[label]
                            piece += (r"\rlap{\kern%.2fbp\textbf{%s}}"
                                      r"\rlap{\kern%.2fbp\igcexamfrac{%s}{%s}}"
                                      % (lx - TEXT_X, label, fx - TEXT_X, num, den))
                        piece += r"\strut"
                    else:
                        piece = m6.tex(row)
                    if content:
                        content += r"\par\vskip%.2fbp\noindent " % (row_base - last - 12)
                    content += piece
                    last = row_base
                w.add(r"\pastpaper{%s}{%s}{%s}" % (content, source, marks))
                if abs(src_base - last - 20.5) > 0.1:
                    w.add("%% nguồn lệch mặc định: %.2f" % (src_base - last))
                prev, after = src_base, "question"
                continue
            # câu có nhãn (a)(b)(c) ngay trên dòng đầu: đặt theo x
            text = labelled(body, TEXT_X) if body[0]["text"] == "("                 else m6.tex(body)
            last = base
            while index < len(lines):
                nb, row = lines[index]
                first = next(c for c in row if c["text"].strip())
                stem_row = (abs(first["x0"] - TEXT_X) < 0.5 and nb - last < 12.5
                            and not (first["text"] == "(" and "(d)" in m6.plain(row)))
                if not stem_row:
                    break
                text += r"\igcbr " + (labelled(row, TEXT_X) if first["text"] == "("
                                      else m6.tex(row))
                last = nb
                index += 1
            w.add(r"\item " + text)
            prev, after = last, "question"
        elif re.match(r"\([a-h]\)", m6.plain(chars)):  # hàng câu con
            rows = [(base, chars)]
            while index < len(lines) and lines[index][0] - rows[-1][0] < 12.5 \
                    and re.match(r"\([a-h]\)", m6.plain(lines[index][1])):
                rows.append(lines[index])
                index += 1
            table = [part_cells(cs) for _, cs in rows]
            wide = max(table, key=len)
            tabs = ", ".join("%.2fbp/%.2fbp" % (cx - TEXT_X, g) for cx, g, _ in wide)
            skip(base, 18.0)
            w.add(r"\begin{subparts}[tabs={%s}]" % tabs)
            for cells in table:
                w.add(" ".join(r"\item " + body for _, _, body in cells))
            w.add(r"\end{subparts}")
            prev, after = rows[-1][0], "question"
        else:  # hàng (i)(ii) hoặc dòng toán đứng riêng
            if "(iii)" in m6.plain(chars).replace(" ", ""):
                row = [c for c in chars if not (c["text"] in "40" and 148 < c["x0"] < 164)]
                head = [c for c in row if c["x0"] < 142]
                tail = [c for c in row if c["x0"] > 270]
                text = (r"\kern%.2fbp\rlap{%s}\rlap{\kern%.2fbp\igcsqrt{400}}"
                        r"%s"
                        % (x - TEXT_X, m6.tex(head), 142.98 - x,
                           labelled(tail, x)))
            else:
                text = indented(chars)
            default = 17.67
            skip(base, default)
            w.add(r"\examdisplay{%s}" % text)
            prev, after = base, "question"
    w.add(r"\end{exampractice}")
    refs = []
    for base, chars in lines:
        if 685 < base < 688:
            continue
        keep = [c for c in chars if "script" not in c]
        if "(iii)" in m6.plain(keep).replace(" ", ""):
            keep = [c for c in keep if not (c["text"] in "40" and 148 < c["x0"] < 164)]
        refs += refs_of([(base, keep)])
    return "\n".join(w.out), refs


def context(folio):
    return "\n".join([
        r"\clearpage",
        r"\igcSetPageContext[chapter=1,unit=1]{body}",
        r"\setcounter{chapter}{1}\setcounter{page}{%d}" % folio,
        r"\igcFooterLabel{Unit 1: Number}"
        r"\igcRunningHead[1]{Reviewing number concepts}"])


def build():
    """Trả ({tên: tex}, {folio: refs})."""
    summary, refs20 = build_summary()
    exam, refs21 = build_exam()
    if not summary or not exam:
        return {}, {}
    head = "% SINH TỰ ĐỘNG từ PDF mẫu\n"
    return ({"m7-summary": head + context(20) + "\n" + summary + "\n",
             "m7-exam": head + exam + "\n"},
            {"20": refs20, "21": refs21})


def main():
    OUT.mkdir(exist_ok=True)
    data, refs = build()
    for name in ("m7-summary", "m7-exam"):
        (OUT / (name + ".tex")).write_text(data.get(name, ""), encoding="utf-8",
                                           newline="\n")
    print("gen_m7_fixture.py:", "đã sinh" if refs else "không có PDF mẫu, fixture rỗng")


if __name__ == "__main__":
    main()

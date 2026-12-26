#!/usr/bin/env python3
"""gen_m4_fixture.py -- sinh dữ liệu mục lục từ PDF mẫu trong ../../raw.

Tiêu đề trong mục lục là nội dung của sách mẫu: không lưu trong dự án. Mặc định
ghi vào out/toc-fixture.tex cho test. Dùng --out để tự tạo file dữ liệu của bạn:
    python gen_m4_fixture.py --out ../data/toc-data.tex
Ngắt dòng (\\igcbr) và cột lấy đúng theo mẫu; khoảng cách dọc do .sty tự tính.
"""
import argparse
import re
from pathlib import Path

import pdfplumber

TESTS = Path(__file__).resolve().parent
RAW = TESTS.parent.parent / "raw"
SPECIAL = {c: "\\" + c for c in "&%$#_{}"}


def clean(chars):
    """Bỏ khoảng trắng giả nằm trong lòng ký tự đứng trước."""
    out = []
    for c in sorted(chars, key=lambda c: c["x0"]):
        if out and not c["text"].strip() and c["x0"] < out[-1]["x1"] - 0.5:
            continue
        out.append(c)
    return out


def page_lines(page, pitch_split):
    """Danh sách dòng {base, x, x1, text, chars}; tách hai cột tại pitch_split."""
    rows, sups = {}, []
    for c in page.chars:
        base = round(page.height - c["matrix"][5], 2)
        if not 55 < base < 750:
            continue
        if c["size"] < 6:
            sups.append((base, c))
            continue
        rows.setdefault((base, c["x0"] >= pitch_split), []).append(c)
    for base, c in sups:  # số mũ: nhập vào dòng thấp hơn nó 2.99
        key = min((k for k in rows if k[1] == (c["x0"] >= pitch_split)),
                  key=lambda k: abs(k[0] - base - 2.99))
        rows[key].append(dict(c, sup=True))
    lines = []
    for (base, second), chars in rows.items():
        chars = clean(chars)
        visible = [c for c in chars if c["text"].strip()]
        if visible:
            lines.append({"base": base, "second": second, "chars": chars,
                          "x": visible[0]["x0"], "x1": visible[-1]["x1"],
                          "size": max(c["size"] for c in visible),
                          "font": visible[0]["fontname"].split("+")[-1],
                          "text": "".join(c["text"] for c in chars).strip()})
    return sorted(lines, key=lambda ln: (ln["base"], ln["second"]))


def tex(chars):
    out = ""
    for c in chars:
        text = SPECIAL.get(c["text"], c["text"])
        # chữ ghép trích ra dạng ký tự sẵn: trả về chữ thường, font tự ghép
        text = text.replace("ﬁ", "fi").replace("ﬂ", "fl")
        if c.get("sup"):
            out += r"\igcSup{%s}" % text
        elif c["fontname"].endswith("Dax-Italic"):
            out += r"\textit{%s}" % text
        else:
            out += text
    return out.strip()


def after(line, pattern):
    """Ký tự của dòng sau khi bỏ phần đầu khớp pattern."""
    flat = "".join(c["text"] for c in line["chars"])
    return line["chars"][re.match(pattern, flat).end():]


def chapter_options(column, page_lead):
    """{baseline dòng chương: "[gap=..,lead=..]"} cho chỗ mẫu dàn khác mặc định."""
    out = {}
    for i, ln in enumerate(column):
        if not re.match(r"\s*Chapter\s+\d+:", ln["text"]):
            continue
        keys = []
        if i and abs(ln["base"] - column[i - 1]["base"] - 16.67) > 0.4:
            keys.append("gap=%.2fbp" % (ln["base"] - column[i - 1]["base"]))
        for j in range(i + 1, len(column)):
            if re.match(r"\s*\d+\.\d+\s", column[j]["text"]):
                lead = column[j]["base"] - column[j - 1]["base"]
                if abs(lead - page_lead) > 0.4:
                    keys.append("lead=%.0fbp" % lead)
                break
        out[ln["base"]] = "[%s]" % ",".join(keys) if keys else ""
    return out


def unit_block(number, top, lines, page_lead, headgap_default=17.3):
    columns = [[ln for ln in lines if not ln["second"]],
               [ln for ln in lines if ln["second"]]]
    gap = columns[0][0]["base"] - top
    option = "" if abs(gap - headgap_default) <= 0.4 else "[%.2fbp]" % gap
    parts = []
    for column in columns:
        options = chapter_options(column, page_lead)
        entries = []  # [loại, số, [dòng tex], tuỳ chọn]
        for ln in column:
            chap = re.match(r"\s*Chapter\s+(\d+):", ln["text"])
            sec = re.match(r"\s*(\d+\.\d+)\s", ln["text"])
            if chap:
                entries.append(["chap", chap.group(1),
                                [tex(after(ln, r"\s*Chapter\s+\d+:\s*"))],
                                options[ln["base"]]])
            elif sec:
                entries.append(["sec", sec.group(1),
                                [tex(after(ln, r"\s*\d+\.\d+\s+"))], ""])
            else:
                entries[-1][2].append(tex(ln["chars"]))
        parts.append("\n".join(
            r"  \igc%sLine%s{%s}{%s}" % ("Chap" if kind == "chap" else "Sec",
                                         option_, num, r"\igcbr ".join(rows))
            for kind, num, rows, option_ in entries))
    return "\\igcUnitBlock%s{%s}{%%\n%s\n  \\igcColumnBreak\n%s}" % (
        option, number, parts[0], parts[1])


def toc_page(lines, extra, page_lead):
    """Chuyển các dòng của một trang thành lệnh dữ liệu."""
    out, index = [], 0
    units = [i for i, ln in enumerate(lines)
             if re.fullmatch(r"Unit \d", ln["text"])]
    exam = [ln for ln in lines
            if ln["text"].startswith("Examination practice") and extra == "iii"]
    for ln in lines[:units[0]] if units else []:
        if ln["size"] > 20:
            out.append(r"\igcTOCTitle{%s}" % ln["text"])
        else:
            out.append(r"\igcTOCFront{%s}" % tex(ln["chars"]))
    for n, index in enumerate(units):
        end = units[n + 1] if n + 1 < len(units) else len(lines)
        body = [ln for ln in lines[index + 1:end] if ln not in exam]
        out.append(unit_block(lines[index]["text"].split()[1],
                              lines[index]["base"], body, page_lead))
    out += [r"\igcTOCExam{%s}" % tex(ln["chars"]) for ln in exam]
    if not units:
        for ln in lines:
            if ln["x"] > 140:
                out.append(r"\igcTOCBackSub{%s}" % tex(ln["chars"]))
                continue
            body = tex(ln["chars"])
            body = re.sub(r"(\d–\d)$", r"\\igcTOCMedium{\1}", body)
            out.append(r"\igcTOCBack{%s}" % body)
    return "\n".join(out)


def build():
    """Trả (tex, refs); refs = [[dòng, ...] cho p.iii, iv, v]."""
    source = sorted(RAW.glob("1.*.pdf"))
    if not source:
        return "", []
    pages, refs = [], []
    with pdfplumber.open(source[0]) as pdf:
        for key, page, split, lead in zip(("iii", "iv", "v"), pdf.pages,
                                          (355, 350, 10000), ("iii", "iv", "iv")):
            lines = page_lines(page, split)
            refs.append(lines)
            pages.append("\\begin{igctocpage}[\\igcDim{toc.lead.%s}]\n%s\n"
                         "\\end{igctocpage}" % (
                             lead, toc_page(lines, key, 11 if lead == "iii" else 12)))
    first = "\\setcounter{page}{3}\\thispagestyle{chapter}\n" + pages[0]
    body = "\n\\clearpage\n".join([first] + pages[1:])
    return "% SINH TỰ ĐỘNG từ PDF mẫu\n" + body + "\n", refs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(TESTS / "out" / "toc-fixture.tex"))
    target = Path(ap.parse_args().out)
    data, refs = build()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(data, encoding="utf-8", newline="\n")
    print("gen_m4_fixture.py:", "đã sinh" if refs else "không có PDF mẫu, dữ liệu rỗng")


if __name__ == "__main__":
    main()

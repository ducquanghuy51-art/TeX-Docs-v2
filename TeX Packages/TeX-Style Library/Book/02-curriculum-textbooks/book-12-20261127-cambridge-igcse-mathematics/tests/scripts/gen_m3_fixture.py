#!/usr/bin/env python3
"""gen_m3_fixture.py -- sinh out/m3-fixture.tex từ PDF mẫu trong ../../raw.

Lời giới thiệu và khối ghi công là nội dung có bản quyền: KHÔNG lưu trong dự
án. Script trích tại chỗ vào tests/out/ chỉ để so bố cục. Cấu trúc trang (đoạn,
danh sách, hộp lề, dòng neo) được suy ra từ toạ độ; KHÔNG ép ngắt dòng: chữ
trong đoạn được nối lại để TeX tự dàn, rồi audit so từng dòng với mẫu.
Nếu không có PDF mẫu, script ghi fixture rỗng.
"""
import re
from pathlib import Path

import pdfplumber

TESTS = Path(__file__).resolve().parent
RAW = TESTS.parent.parent / "raw"
OUT = TESTS / "out"
STYLE = {"MinionPro-Bold": r"\textbf", "MinionPro-It": r"\textit",
         "Formata-LightItalic": r"\textit"}
SPECIAL = {c: "\\" + c for c in "&%$#_{}"}


def lines_of(page, keep):
    """[(baseline, x0, [ký tự])] của các ký tự thoả keep, theo thứ tự trên xuống."""
    rows = {}
    for c in page.chars:
        base = round(page.height - c["matrix"][5], 2)
        if 55 < base < 750 and keep(c, base):
            rows.setdefault(base, []).append(c)
    out = []
    for base in sorted(rows):
        cs = sorted(rows[base], key=lambda c: c["x0"])
        vis = [c for c in cs if c["text"].strip()]
        if vis:
            out.append((base, vis[0]["x0"], cs))
    return out


def clean_chars(cs):
    """Bỏ khoảng trắng giả nằm trong lòng chữ ghép (Th, fi, ff, ft) và mũi tên."""
    out = []
    for c in cs:
        if "Wingdings" in c["fontname"]:
            continue
        if out and not c["text"].strip() and c["x0"] < out[-1]["x1"] - 0.5:
            continue
        out.append(c)
    return out


def plain(cs):
    return "".join(c["text"] for c in clean_chars(cs)).strip()


def tex_runs(cs, base_font="MinionPro-Regular"):
    runs = []
    for c in cs:
        font = c["fontname"][7:]
        style = STYLE.get(font) if font != base_font else None
        if not c["text"].strip() and runs:
            style = runs[-1][0]
        if runs and runs[-1][0] == style:
            runs[-1][1] += c["text"]
        else:
            runs.append([style, c["text"]])
    out = ""
    for style, text in runs:
        text = "".join(SPECIAL.get(ch, ch) for ch in text)
        if style:
            body = text.rstrip()
            out += "%s{%s}%s" % (style, body, text[len(body):])
        else:
            out += text
    return out


def join(lines, anchors=None):
    """Nối các dòng thành một đoạn; chèn lệnh hộp lề trước dòng neo."""
    text, prev_raw = "", ""
    for base, _, cs in lines:
        cs = clean_chars(cs)
        if text:
            raw = prev_raw
            if raw.endswith(" "):
                text = text.rstrip() + " "
            elif raw.endswith(("-", "–")):
                pass
            else:  # mẫu ngắt giữa URL: cho phép ngắt, không thêm khoảng trắng
                text += r"\allowbreak{}"
        if anchors and base in anchors:
            text += anchors.pop(base)
        text += tex_runs(cs)
        prev_raw = "".join(c["text"] for c in cs)
    return text.strip()


def note_text(page, top, bottom):
    rows = lines_of(page, lambda c, b: top < b < bottom and c["x0"] < 195
                    and c["fontname"][7:].startswith(("Formata", "Minion", "Wing")))
    parts = []
    for _, _, cs in rows:
        cs = clean_chars(cs)
        if cs and cs[0]["x0"] < 195:
            base = cs[0]["fontname"][7:].replace("Italic", "")
            parts.append(tex_runs([c for c in cs if c["x0"] < 195],
                                  "Formata-Light" if base.startswith("Formata")
                                  else "MinionPro-Regular").strip())
    return " ".join(parts), [(b, plain(cs)) for b, _, cs in rows]


def main_lines(page, left):
    return lines_of(page, lambda c, b: c["x0"] >= left - 0.5 and b > 70
                    and not (b < 130 and c["size"] > 20))


def intro_vi(page):
    rw, rw_ref = note_text(page, 235, 256)
    ff, ff_ref = note_text(page, 295, 352)
    hint, hint_ref = note_text(page, 630, 660)
    anchors = {225.39: r"\rewind{%s}" % rw, 285.39: r"\fastforward{%s}" % ff,
               630.22: r"\hint{%s}" % hint}
    paras, cur, last = [], [], None
    for line in main_lines(page, 198.42):
        if last is not None and line[0] - last > 13:
            paras.append(cur)
            cur = []
        cur.append(line)
        last = line[0]
    paras.append(cur)
    out = []
    for para in paras:
        m = re.match(r"(Hints|Tip)\s*:", plain(para[0][2]))
        body = join(para, anchors)
        if m:
            prefix = anchor = ""
            a = re.match(r"(\\hint\{.*?\}(?=\\textbf))", body)
            if a:
                anchor, body = a.group(1), body[a.end():]
            body = re.sub(r"^\\textbf\{%s\}\s*:\s*" % m.group(1), "", body)
            body = prefix + r"\runin{%s}%s" % (m.group(1), anchor) + body
        out.append(body)
    refs = {"main": main_lines(page, 198.42), "notes": rw_ref + ff_ref + hint_ref}
    return "\n\n".join(out), refs


def intro_vii(page):
    tip, tip_ref = note_text(page, 95, 170)
    lines = main_lines(page, 204.1)
    bullets = {round(b - 2.0, 2) for b, x, cs in lines if plain(cs) == "•"}
    lines = [ln for ln in lines if plain(ln[2]) != "•"]
    blocks, last = [], None   # (loại, [dòng])
    for base, x, cs in lines:
        text = plain(cs)
        if any(abs(base - b) < 0.05 for b in bullets):
            kind = "item"
        elif text.startswith("–"):
            kind = "sub"
            cs = cs[next(i for i, c in enumerate(cs) if c["text"] == "–") + 1:]
            while cs and not cs[0]["text"].strip():
                cs = cs[1:]
        elif x > 210:
            kind = "cont"
        elif last is None or base - last > 13 or blocks[-1][0] != "par":
            kind = "par"
        else:
            kind = "cont"
        if kind == "cont":
            blocks[-1][1].append((base, x, cs))
        else:
            blocks.append((kind, [(base, x, cs)], base - last if last else 0))
        last = base
    out, depth = [], 0
    anchors = {78.14: r"\tip{%s}" % tip}
    for kind, content, gap in blocks:
        want = {"par": 0, "item": 1, "sub": 2}[kind]
        while depth > want:
            out.append(r"\end{igcbullet}")
            depth -= 1
        while depth < want:
            out.append(r"\begin{igcbullet}")
            depth += 1
        body = join(content, anchors)
        if kind == "par":
            if gap > 22:
                out.append(r"\igcParPad")
            out.append(body + "\n")
        else:
            out.append(r"\item " + body)
    while depth:
        out.append(r"\end{igcbullet}")
        depth -= 1
    return "\n".join(out), {"main": lines, "notes": tip_ref}


def ack_viii(page):
    lines = lines_of(page, lambda c, b: 140 < b < 320)
    lead = [ln for ln in lines if ln[0] < 165]
    note = [ln for ln in lines if 165 < ln[0] < 190]
    credits = [ln for ln in lines if ln[0] >= 190]
    lead_tex = re.sub(r"\\textbf\{(.*?)\}", r"\1", join(lead))
    tex = (r"\igcAckLead{%s}" % lead_tex + "\n" + r"\igcAckNote{%s}" % join(note)
           + "\n\\begin{igccredits}\n\\igcCredit{}{%s}\n\\end{igccredits}" % join(credits))
    return tex, {"main": lines, "notes": []}


def build():
    """Trả (tex, refs) ; refs[trang] = {'main': [(baseline, chuỗi)], 'notes': [...]}."""
    intro = sorted(RAW.glob("2.*.pdf"))
    ack = sorted(RAW.glob("3.*.pdf"))
    if not intro or not ack:
        return "", {}
    refs, parts = {}, []
    with pdfplumber.open(intro[0]) as pdf:
        for key, fn, page in (("vi", intro_vi, pdf.pages[0]),
                              ("vii", intro_vii, pdf.pages[1])):
            tex, ref = fn(page)
            parts.append((key, tex))
            refs[key] = ref
    with pdfplumber.open(ack[0]) as pdf:
        tex, refs["viii"] = ack_viii(pdf.pages[0])
        parts.append(("viii", tex))
    for ref in refs.values():
        ref["main"] = [(b, x, plain(cs)) for b, x, cs in ref["main"]]
    body = dict(parts)
    tex = "\n".join([
        "% SINH TU DONG tu PDF mau -- khong sua, khong luu vao du an",
        r"\igcSetPageContext{front}\setcounter{page}{6}",
        r"\igcFooterLabel{Introduction}\igcRunningHead{}",
        r"\thispagestyle{chapter}\igcPartTitle{Introduction}",
        body["vi"], r"\clearpage",
        r"\igcRunningHead{Introduction}", body["vii"], r"\clearpage",
        r"\igcFooterLabel{Acknowledgements}\igcRunningHead{}",
        r"\begin{acknowledgements}\thispagestyle{chapter}",
        body["viii"], r"\end{acknowledgements}", r"\clearpage", ""])
    return tex, refs


def main():
    OUT.mkdir(exist_ok=True)
    tex, refs = build()
    (OUT / "m3-fixture.tex").write_text(tex, encoding="utf-8", newline="\n")
    print("gen_m3_fixture.py:", "đã sinh" if refs else "không có PDF mẫu, fixture rỗng")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Đo header, tab, lề và hộp PDF của tests/test-m2-page.tex (M2.5).

Chế độ M5 (hộp nội dung): python tests/py/measure_drawings.py m5
Chế độ M6 (bài tập, checklist): python tests/py/measure_drawings.py m6

Chạy trong alevelpm1/ (script tự biên dịch hai biến thể bleed và nobleed):
    python tests/py/measure_drawings.py
Số chuẩn đọc từ tests/ref/spec.json; không gõ lại số đo trong script.
Mã thoát 0 khi mọi phép đo đạt dung sai 0,3 bp.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pymupdf

TOL = 0.3
ROOT = Path.cwd()
BUILD = ROOT / "build"
BOOK_TITLE = "Cambridge International AS & A Level Mathematics: Pure Mathematics 1"
# Thứ tự trang của file test: số trang in ra.
FOLIOS = (["1", "2", "3", "4", "5", "6", "i", "ii", "iii", "iv", "v", "1", "2",
           "30", "31", "100", "101", "286", "287", "288", "289",
           "301", "302", "303"])
FRONT = range(6, 11)      # chỉ số trang (từ 0) thuộc tiền truyện
OPENER = 19               # trang "288": cờ opener
LONGHEAD = (21, 22, 23)

failures = []
notes = []
checks = 0


def check(label, got, want, tol=TOL):
    global checks
    checks += 1
    if abs(got - want) > tol:
        failures.append(f"{label}: đo {got:.3f}, chuẩn {want:.3f}")


def expect(label, condition):
    global checks
    checks += 1
    if not condition:
        failures.append(label)


def roman_parity(folio):
    if folio.isdigit():
        return int(folio) % 2
    return {"i": 1, "ii": 0, "iii": 1, "iv": 0, "v": 1}[folio]


def compile_variant(job, opts):
    env = dict(os.environ,
               TEXINPUTS="./sty//" + os.pathsep,
               LUAINPUTS="./lua//" + os.pathsep)
    BUILD.mkdir(exist_ok=True)
    source = (r"\def\apmtestopts{%s}\input{tests/test-m2-page.tex}" % opts)
    cmd = ["lualatex", "-interaction=nonstopmode", "-halt-on-error",
           "-output-directory=build", f"-jobname={job}", source]
    for _ in range(2):  # marginpar/marginnote ổn định ở lượt 2
        run = subprocess.run(cmd, env=env, capture_output=True, timeout=600)
        if run.returncode:
            sys.exit(f"Biên dịch {job} lỗi; xem build/{job}.log")
    log = (BUILD / f"{job}.log").read_text(encoding="utf-8", errors="replace")
    return BUILD / f"{job}.pdf", log


def spans(page):
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            yield from line["spans"]


def find(page, needle):
    return [s for s in spans(page) if needle in s["text"]]


def fills(page):
    out = []
    for d in page.get_drawings():
        if d.get("fill"):
            out.append((d["rect"], tuple(round(c * 255) for c in d["fill"])))
    return out


def measure(pdf, bleed_on, spec):
    num = lambda k: spec[k]["number"]
    rgb = lambda k: tuple(int(spec[k]["value"][i:i + 2], 16) for i in (0, 2, 4))
    bleed = num("GEOonebleed") if bleed_on else 0.0
    trim_w, trim_h = num("GEOonetrimW"), num("GEOonetrimH")
    paper_w, paper_h = trim_w + 2 * bleed, trim_h + 2 * bleed
    teal, navy = rgb("COL01"), rgb("COL02")
    tag = "bleed" if bleed_on else "nobleed"

    doc = pymupdf.open(pdf)
    expect(f"[{tag}] số trang {len(doc)} = {len(FOLIOS)}", len(doc) == len(FOLIOS))

    for i, page in enumerate(doc):
        if i >= len(FOLIOS):
            break
        folio = FOLIOS[i]
        odd = roman_parity(folio) == 1
        p = f"[{tag}] trang {i + 1} (folio {folio})"

        # --- hộp PDF ---
        check(p + " Media rộng", page.mediabox.width, paper_w, 0.05)
        check(p + " Media cao", page.mediabox.height, paper_h, 0.05)
        for name, box, inset in (("Trim", page.trimbox, bleed), ("Bleed", page.bleedbox, 0.0)):
            check(f"{p} {name}Box x0", box.x0, inset, 0.01)
            check(f"{p} {name}Box y0", box.y0, inset, 0.01)
            check(f"{p} {name}Box x1", box.x1, paper_w - inset, 0.01)
            check(f"{p} {name}Box y1", box.y1, paper_h - inset, 0.01)

        # toạ độ PDF -> trim
        tx = lambda x: x - bleed
        ty = lambda y: y - bleed
        rects = fills(page)
        for r, _ in rects:
            if not bleed_on:
                expect(f"{p} hình tràn ngoài trim: {r}",
                       r.x0 >= -0.01 and r.y0 >= -0.01
                       and r.x1 <= trim_w + 0.01 and r.y1 <= trim_h + 0.01)

        # --- header ---
        header = sorted((r, c) for r, c in
                        ((tuple(r), c) for r, c in rects) if abs(ty(r[3]) - num("GEOninehdr")) <= TOL)
        if i == OPENER:
            expect(p + " opener không được có header", not header)
            expect(p + " opener không có chữ header", not find(page, "Mathematics"))
        elif odd:
            expect(f"{p} header lẻ = 1 dải teal (thấy {len(header)})",
                   len(header) == 1 and header[0][1] == teal)
            if header:
                r = header[0][0]
                check(p + " header x0", r[0], 0.0)
                check(p + " header x1", r[2], paper_w)
                check(p + " header y0", r[1], 0.0)
            head = [s for s in spans(page) if s["origin"][1] < bleed + num("GEOninehdr")]
            expect(f"{p} chữ header lẻ phải nằm trên một dòng",
                   len({round(s["origin"][1], 1) for s in head}) == 1)
            if head:
                check(p + " header lẻ mép phải", tx(max(s["bbox"][2] for s in head)),
                      num("GEOnineoddtextR"))
                check(p + " header baseline", ty(head[0]["origin"][1]), num("GEOninehdrbase"))
        else:
            expect(f"{p} header chẵn = 2 dải (thấy {len(header)})", len(header) == 2)
            if len(header) == 2:
                (a, ca), (b, cb) = header
                expect(p + " màu header chẵn navy | teal", ca == navy and cb == teal)
                dark = num("GEOninedarkF") if i in FRONT else num("GEOninedarkM")
                check(p + " navy x0", a[0], 0.0)
                check(p + " navy kết thúc", tx(a[2]), dark)
                check(p + " teal bắt đầu", tx(b[0]), dark)
                check(p + " teal x1", b[2], paper_w)
            head = find(page, "Cambridge")
            expect(p + " có tên sách", bool(head))
            if head:
                check(p + " header chẵn mép trái", tx(head[0]["origin"][0]), num("GEOsixouter"))
                check(p + " header baseline", ty(head[0]["origin"][1]), num("GEOninehdrbase"))
                expect(p + " nội dung tên sách",
                       " ".join(head[0]["text"].split()) == BOOK_TITLE)

        # --- tab ---
        tab_y = num("STRtabY")
        tab = [r for r, c in rects if c == teal and abs(ty(r.y0) - tab_y) <= TOL]
        expect(f"{p} đúng một tab (thấy {len(tab)})", len(tab) == 1)
        if tab:
            r = tab[0]
            check(p + " tab đáy", ty(r.y1), tab_y + num("STRtabH"))
            check(p + " tab rộng", r.width, num("STRtabvisW") + bleed)
            if odd:
                check(p + " tab lẻ x1", r.x1, paper_w)
            else:
                check(p + " tab chẵn x0", r.x0, 0.0)
        num_spans = [s for s in spans(page)
                     if abs(ty(s["origin"][1]) - tab_y - num("STRtabbase")) <= 1.0
                     and s["text"].strip() == folio
                     and abs(s["size"] - num("TYPsizetab")) < 0.05]
        expect(f"{p} có số '{folio}' trong tab", len(num_spans) == 1)
        if num_spans:
            s = num_spans[0]
            centre = tx((s["bbox"][0] + s["bbox"][2]) / 2)
            from_edge = trim_w - centre if odd else centre
            check(p + " tâm số cách mép ngoài", from_edge, num("STRtabcx"))
            check(p + " baseline số tab", ty(s["origin"][1]), tab_y + num("STRtabbase"))

        # --- lề gương và cột ghi chú (AUD-01) ---
        left = num("GEOsixinner") if odd else num("GEOsixouter")
        right = left + num("GEOeightmain")
        note = right + num("GEOeightgap")
        # Mép phải cột đo bằng đường kẻ rộng \textwidth: PyMuPDF tính FakeStretch
        # hai lần cho bbox của glyph serif cuối dòng nên không dùng bbox chữ.
        rule = [d["rect"] for d in page.get_drawings()
                if d.get("color") is not None and d["rect"].width > 300
                and d["rect"].height < 1]
        expect(p + " thấy đường kẻ cột chính", len(rule) == 1)
        if rule:
            check(p + " cột chính mép trái", tx(rule[0].x0), left)
            check(p + " cột chính mép phải", tx(rule[0].x1), right)
        for mark, attr, want in (("BODYMARK", 0, left),
                                 ("MPARMARK", 0, note), ("MNOTEMARK", 0, note)):
            found = find(page, mark)
            expect(f"{p} thấy {mark}", len(found) == 1)
            if found:
                check(f"{p} {mark}", tx(found[0]["bbox"][attr]), want)

        # --- đáy vùng chữ, không footer (HR-07) ---
        bottom = find(page, "BOTTOMMARK")
        expect(p + " thấy BOTTOMMARK", len(bottom) == 1)
        if bottom:
            check(p + " baseline đáy = B", ty(bottom[0]["origin"][1]), num("GEOsevenB"), 0.5)
        below = [w for w in page.get_text("words") if ty(w[1]) > num("GEOsevenB") + 1]
        expect(f"{p} không có chữ dưới đáy vùng chữ: {[w[4] for w in below]}", not below)


# =============================================================================
# M5: hộp (chạy: python tests/py/measure_drawings.py m5)
# So từng hộp với hộp cùng nhãn trên PDF mẫu, toạ độ TƯƠNG ĐỐI so với góc
# trên-trái của nhãn (không phụ thuộc vị trí hộp trên trang).
# =============================================================================
REF_PAGES = ROOT.parent / "raw" / "a-level-pure-mathematics-1_contents.pdf"


RECT = ("re", "llll", "lll")


def drawings(page):
    out = []
    for d in page.get_drawings():
        rgb = lambda c: c and tuple(round(v * 255) for v in c)
        out.append({"rect": d["rect"], "fill": rgb(d.get("fill")),
                    "color": rgb(d.get("color")), "width": d.get("width") or 0,
                    "dashes": d.get("dashes") or "", "type": d["type"],
                    "items": "".join(i[0] for i in d["items"])})
    return out


def text_lines(page):
    """Mọi span có chữ (bỏ watermark)."""
    return [s for s in spans(page) if s["text"].strip()
            and "Helvetica" not in s["font"] and s["size"] < 29]


def label_origin(page, text):
    """Góc trên-trái nền nhãn chứa chữ `text` -> (x, y, rect nền)."""
    hit = [s for s in text_lines(page) if " ".join(s["text"].split()) == text]
    if not hit:
        return None
    ox, oy = hit[0]["origin"]
    best = None
    for d in drawings(page):
        r = d["rect"]
        height = d["width"] if (r.height < 0.1 and d["type"] == "s") else r.height
        top = r.y0 - (height / 2 if r.height < 0.1 else 0)
        if (r.x0 < ox and r.x1 > ox and top < oy - 5 and top + height > oy
                and 17 < height < 25):
            box = pymupdf.Rect(r.x0, top, r.x1, top + height)
            if best is None or box.width < best.width:
                best = box
    return (best.x0, best.y0, best, hit[0]["origin"]) if best else None


def strokes(page, rgb, x0, y0, x1, y1, width=1.0):
    """Đường nét màu rgb, bề dày width, nằm trong vùng cho trước."""
    return [d for d in drawings(page)
            if d["color"] == rgb and abs(d["width"] - width) < 0.05
            and d["rect"].x0 >= x0 - 1 and d["rect"].y0 >= y0 - 1
            and d["rect"].x1 <= x1 + 1 and d["rect"].y1 <= y1 + 1]


def baseline_of(page, needle, y0, y1):
    """Baseline (y gốc) của dòng đầu tiên trong [y0, y1] bắt đầu bằng needle."""
    ys = sorted(s["origin"][1] for s in text_lines(page)
                if y0 <= s["origin"][1] <= y1
                and s["text"].strip().startswith(needle))
    return ys[0] if ys else None


def compare_label(tag, ref, ref_text, doc, our_text, fit_width=False,
                  height_tol=TOL):
    a = label_origin(ref, ref_text)
    b = label_origin(doc, our_text)
    expect(f"{tag} tìm thấy nhãn mẫu", a is not None)
    expect(f"{tag} tìm thấy nhãn bản dựng", b is not None)
    if not a or not b:
        return None
    check(f"{tag} nhãn cao", b[2].height, a[2].height, height_tol)
    if fit_width:
        notes.append(f"{tag} nhãn co theo chữ (ADR-17): rộng {b[2].width:.1f}, "
                     f"mẫu dàn tay {a[2].width:.1f}")
    else:
        check(f"{tag} nhãn rộng", b[2].width, a[2].width, 0.5)
    check(f"{tag} chữ nhãn thụt", b[3][0] - b[0], a[3][0] - a[0])
    check(f"{tag} chữ nhãn baseline", b[3][1] - b[1], a[3][1] - a[1])
    return a, b


def compare_frame(tag, ref, a, doc, b, rgb):
    def frame(page, o):
        found = [d for d in drawings(page)
                 if d["color"] == rgb and abs(d["width"] - 1.0) < 0.05
                 and d["items"] in RECT and abs(d["rect"].x0 - o[0] - 0.5) < 1
                 and -1 < d["rect"].y0 - o[2].y1 < 1]
        return found[0]["rect"] if found else None
    fa, fb = frame(ref, a), frame(doc, b)
    expect(f"{tag} khung 1,0 bp", fa is not None and fb is not None)
    if fa is None or fb is None:
        return None
    check(f"{tag} khung mép trái", fb.x0 - b[0], fa.x0 - a[0])
    check(f"{tag} khung mép phải", fb.x1 - b[0], fa.x1 - a[0])
    check(f"{tag} khung đỉnh", fb.y0 - b[1], fa.y0 - a[1])
    # Chiều cao phụ thuộc nội dung (M5.3 không quy định) -> chỉ ghi chú.
    notes.append(f"{tag} chiều cao khung: {fb.height:.1f} (mẫu {fa.height:.1f})")
    return fa, fb


def compare_baselines(tag, ref, a, doc, b, pairs, tol=0.5):
    """pairs: (nhãn, chuỗi đầu dòng trên mẫu, trên bản dựng, tol riêng)."""
    for item in pairs:
        name, rneedle, oneedle = item[:3]
        t = item[3] if len(item) > 3 else tol
        ry = baseline_of(ref, rneedle, a[1], a[1] + 420)
        oy = baseline_of(doc, oneedle, b[1], b[1] + 420)
        expect(f"{tag} thấy dòng '{name}'", ry is not None and oy is not None)
        if ry is not None and oy is not None:
            check(f"{tag} baseline {name}", oy - b[1], ry - a[1], t)


def comment_rects(page, o, ymax, spec):
    peach = tuple(int(spec["COL09"]["value"][i:i + 2], 16) for i in (0, 2, 4))
    w = spec["BOXcommentW"]["number"]
    return sorted((d["rect"] for d in drawings(page)
                   if d["fill"] == peach and abs(d["rect"].width - w) < 1
                   and o[1] < d["rect"].y0 < ymax), key=lambda r: r.y0)


def compare_comments(tag, ref, a, fa, doc, b, fb, spec, first_tol=0.5):
    ra = comment_rects(ref, a, fa.y1, spec)
    rb = comment_rects(doc, b, fb.y1, spec)
    expect(f"{tag} số ô lời bình {len(rb)} = {len(ra)}", len(ra) == len(rb))
    if not ra or not rb:
        return
    for r in rb:
        check(f"{tag} ô rộng", r.width, spec["BOXcommentW"]["number"])
        check(f"{tag} ô cách mép ngoài phải", fb.x1 + 0.5 - r.x1,
              spec["SPCnineright"]["number"])
    check(f"{tag} ô đầu: mép trái", rb[0].x0 - b[0], ra[0].x0 - a[0])
    if first_tol is None:
        notes.append(f"{tag} ô đầu cách đỉnh nhãn: {rb[0].y0 - b[1]:.1f} "
                     f"(mẫu {ra[0].y0 - a[1]:.1f}; dòng đề có phân số)")
    else:
        check(f"{tag} ô đầu: đỉnh", rb[0].y0 - b[1], ra[0].y0 - a[1], first_tol)
    check(f"{tag} ô 1 dòng cao", min(r.height for r in rb),
          spec["BOXcommentH"]["number"])
    # Từng ô phải cao như ô tương ứng trên mẫu hoặc là ô nhiều dòng.
    for i, (x, y) in enumerate(zip(ra, rb), 1):
        check(f"{tag} ô {i} cao", y.height, x.height)
    heights = ", ".join(f"{r.height:.1f}" for r in rb)
    pitch = ", ".join(f"{y.y0 - x.y0:.1f}" for x, y in zip(rb, rb[1:]))
    rpitch = ", ".join(f"{y.y0 - x.y0:.1f}" for x, y in zip(ra, ra[1:]))
    notes.append(f"{tag} ô cao: {heights}")
    notes.append(f"{tag} pitch đỉnh ô: {pitch} (mẫu {rpitch})")


def check_dots(doc, spec):
    peach_hex = spec["COL09"]["value"]
    page = doc[1]
    rows = {}
    for d in drawings(page):
        r = d["rect"]
        if d["fill"] and abs(r.width - spec["STRtendot"]["number"]) < 0.1 \
                and abs(r.height - r.width) < 0.1:
            rows.setdefault(round(r.y0, 1), []).append((r.x0, d["fill"], r))
    expect("[dots] có hàng chấm dẫn", bool(rows))
    longest = max(rows.values(), key=len, default=[])
    longest.sort(key=lambda t: t[0])
    expect(f"[dots] hàng dài nhất có >= 7 chấm (thấy {len(longest)})", len(longest) >= 7)
    for x, y in zip(longest, longest[1:]):
        check("[dots] bước", y[0] - x[0], spec["STRtenstep"]["number"], 0.05)
    greens = [f[1] for _, f, _ in longest]
    full = tuple(int(peach_hex[i:i + 2], 16) for i in (0, 2, 4))
    expect(f"[dots] 6 chấm đầu đậm dần: {greens[:7]}",
           len(greens) >= 7 and all(p > q for p, q in zip(greens[:5], greens[1:6]))
           and max(abs(x - y) for x, y in zip(longest[6][1], full)) <= 1)
    if longest:
        r = longest[-1][2]
        boxes = [d["rect"] for d in drawings(page)
                 if d["fill"] == full and d["rect"].width > 200
                 and d["rect"].y0 < (r.y0 + r.y1) / 2 < d["rect"].y1]
        expect("[dots] hàng chấm gặp ô lời bình", bool(boxes))
        if boxes:
            check("[dots] chui dưới ô", r.x1 - boxes[0].x0,
                  spec["STRtenunder"]["number"], 0.1)


def note_parts(page, rgb, label):
    o = label_origin(page, label)
    if not o:
        return None
    hdr = o[2]
    body = [d["rect"] for d in drawings(page)
            if d["color"] == rgb and abs(d["width"] - 1) < 0.05 and d["items"] in RECT
            and abs(d["rect"].x0 - hdr.x0 - 0.5) < 1 and -2 < d["rect"].y0 - hdr.y1 < 1]
    icon = [d["rect"] for d in drawings(page)
            if d["fill"] == rgb and set(d["items"]) == {"c"}
            and abs((d["rect"].x0 + d["rect"].x1) / 2 - hdr.x0) < 1.5
            and abs((d["rect"].y0 + d["rect"].y1) / 2 - (hdr.y0 + hdr.y1) / 2) < 2]
    if not body:
        return None
    texts = [s for s in text_lines(page)
             if hdr.x0 < s["origin"][0] < hdr.x1 and hdr.y1 < s["origin"][1] < body[0].y1]
    return {"o": o, "hdr": hdr, "body": body[0], "icon": icon[0] if icon else None,
            "lines": sorted({round(s["origin"][1], 2) for s in texts}),
            "textx": min((s["origin"][0] for s in texts), default=0)}


def check_note(tag, parts, spec):
    num = lambda k: spec[k]["number"]
    expect(f"{tag} thấy ghi chú", parts is not None)
    if not parts:
        return
    hdr, body = parts["hdr"], parts["body"]
    check(f"{tag} header rộng", hdr.width, num("GEOeightnote"))
    check(f"{tag} header cao", hdr.height, num("SPCeighthdr"))
    check(f"{tag} chữ nhãn thụt", parts["o"][3][0] - hdr.x0, num("BOXnotelabelx"))
    check(f"{tag} chữ nhãn baseline", parts["o"][3][1] - hdr.y0, num("BOXnotelabelbase"))
    expect(f"{tag} có icon", parts["icon"] is not None)
    if parts["icon"] is not None:
        check(f"{tag} icon đường kính", parts["icon"].width, num("STRelevenicon"), 0.5)
        check(f"{tag} tâm icon trên mép trái", (parts["icon"].x0 + parts["icon"].x1) / 2,
              hdr.x0, 0.4)
    if parts["lines"]:
        check(f"{tag} baseline đầu", parts["lines"][0] - hdr.y1, num("SPCeightfirst"))
        check(f"{tag} baseline cuối -> đáy", body.y1 + 0.5 - parts["lines"][-1],
              num("BOXnotelast"))
        check(f"{tag} chữ thụt", parts["textx"] - hdr.x0, num("BOXnoteindent"))
        for x, y in zip(parts["lines"], parts["lines"][1:]):
            check(f"{tag} leading", y - x, num("LEADnote"))


def measure_m5():
    spec = json.loads((ROOT / "tests/ref/spec.json").read_text(encoding="utf-8"))["tokens"]
    num = lambda k: spec[k]["number"]
    rgb = lambda k: tuple(int(spec[k]["value"][i:i + 2], 16) for i in (0, 2, 4))
    env = dict(os.environ, TEXINPUTS="./sty//" + os.pathsep,
               LUAINPUTS="./lua//" + os.pathsep)
    cmd = ["lualatex", "-interaction=nonstopmode", "-halt-on-error",
           "-output-directory=build", "-jobname=m5-measure", "tests/test-m5-boxes.tex"]
    for _ in range(3):
        run = subprocess.run(cmd, env=env, capture_output=True, timeout=600)
        if run.returncode:
            sys.exit("Biên dịch lỗi; xem build/m5-measure.log")
    log = (BUILD / "m5-measure.log").read_text(encoding="utf-8", errors="replace")
    doc = pymupdf.open(BUILD / "m5-measure.pdf")
    bleed = num("GEOonebleed")

    if REF_PAGES.exists():
        ref = pymupdf.open(REF_PAGES)
        # --- Explore 1.1 ---
        got = compare_label("[EX1.1]", ref[1], "EXPLORE 1.1", doc[0], "EXPLORE 1.1",
                            fit_width=True)
        if got:
            a, b = got
            compare_frame("[EX1.1]", ref[1], a, doc[0], b, rgb("COL10"))
            pa = strokes(ref[1], rgb("COL10"), a[0] + 5, a[1] + 25, a[0] + 250, a[1] + 70)
            pb = strokes(doc[0], rgb("COL10"), b[0] + 5, b[1] + 25, b[0] + 250, b[1] + 70)
            expect("[EX1.1] thấy pill", bool(pa and pb))
            if pa and pb:
                ra, rb = pa[0]["rect"], pb[0]["rect"]
                check("[EX1.1] pill trái", rb.x0 - b[0], ra.x0 - a[0])
                check("[EX1.1] pill đỉnh", rb.y0 - b[1], ra.y0 - a[1])
                check("[EX1.1] pill cao", rb.height, num("STRsixheightA"))
                notes.append(f"[EX1.1] pill rộng theo nội dung: {rb.width:.1f} "
                             f"(mẫu {ra.width:.1f})")
            compare_baselines("[EX1.1]", ref[1], a, doc[0], b, [
                ("sau pill", "This is Rosa", "This is Rosa"),
                ("viết tay 1", "Factorise", "Factorise"),
                ("viết tay 2", "Divide", "Divide", 1.5),
                ("viết tay 3", "Rearrange", "Rearrange", 1.5)])
        # --- Worked Example 1.1 (hẹp) ---
        got = compare_label("[WE1.1]", ref[1], "WORKED EXAMPLE 1.1",
                            doc[0], "WORKED EXAMPLE 1.1")
        if got:
            a, b = got
            frames = compare_frame("[WE1.1]", ref[1], a, doc[0], b, rgb("COL07"))
            compare_baselines("[WE1.1]", ref[1], a, doc[0], b, [
                ("đề", "Solve:", "Solve:"), ("Answer", "Answer", "Answer"),
                ("hàng đầu", "Write in", "Write in")])
            if frames:
                compare_comments("[WE1.1]", ref[1], a, frames[0], doc[0], b, frames[1], spec)
        # --- Worked Example 1.2 (rộng, trang chẵn) ---
        got = compare_label("[WE1.2]", ref[2], "WORKED EXAMPLE 1.2",
                            doc[1], "WORKED EXAMPLE 1.2")
        if got:
            a, b = got
            frames = compare_frame("[WE1.2]", ref[2], a, doc[1], b, rgb("COL07"))
            if frames:
                compare_comments("[WE1.2]", ref[2], a, frames[0], doc[1], b, frames[1],
                                 spec, None)
        # --- Worked Example 1.4 có hình ---
        got = compare_label("[WE1.4]", ref[3], "WORKED EXAMPLE 1.4",
                            doc[2], "WORKED EXAMPLE 1.4")
        if got:
            a, b = got
            compare_frame("[WE1.4]", ref[3], a, doc[2], b, rgb("COL07"))
            fig = lambda pg, o: [d["rect"] for d in drawings(pg)
                                 if d["color"] == rgb("COL01") and d["rect"].width > 70
                                 and o[1] < d["rect"].y0 < o[1] + 90]
            fa, fb = fig(ref[3], a), fig(doc[2], b)
            expect("[WE1.4] thấy hình", bool(fa and fb))
            if fa and fb:
                check("[WE1.4] hình rộng", fb[0].width, fa[0].width)
                check("[WE1.4] hình cao", fb[0].height, fa[0].height)
                check("[WE1.4] hình trái", fb[0].x0 - b[0], fa[0].x0 - a[0], 1.5)
                check("[WE1.4] hình đỉnh", fb[0].y0 - b[1], fa[0].y0 - a[1], 1.5)
        # --- M5.5 ca 1: nhịp ô lời bình và ô của hàng có phân số ---
        o = label_origin(doc[0], "WORKED EXAMPLE 1.1")
        if o:
            boxes = comment_rects(doc[0], o, 800, spec)
            for i, (x, y) in enumerate(zip(boxes[:3], boxes[1:3])):
                pitch = y.y0 - x.y0
                expect(f"[ca1] pitch ô {i + 1}: {pitch:.1f} trong 25,0..27,8",
                       24.95 <= pitch <= 27.85)
        o = label_origin(doc[2], "WORKED EXAMPLE 1.4")
        if o:
            boxes = comment_rects(doc[2], o, 800, spec)
            expect(f"[ca1] WE1.4 có 4 ô (thấy {len(boxes)})", len(boxes) == 4)
            if boxes:
                check("[ca1] ô của hàng phân số cao 28,8", boxes[-1].height,
                      num("BOXcommentfracH"))
        # --- Explore 1.2: ba pill ---
        got = compare_label("[EX1.2]", ref[3], "EXPLORE 1.2", doc[2], "EXPLORE 1.2",
                            fit_width=True, height_tol=0.6)
        if got:
            a, b = got
            compare_frame("[EX1.2]", ref[3], a, doc[2], b, rgb("COL10"))
            for key in ("COL10", "COL08", "COL18"):
                def pill(pg, o):
                    found = [d["rect"] for d in strokes(pg, rgb(key), o[0] + 5, o[1] + 24,
                                                        o[0] + 520, o[1] + 60)
                             if d["rect"].height < 30]
                    return found[0] if found else None
                ra, rb = pill(ref[3], a), pill(doc[2], b)
                expect(f"[EX1.2] pill {key}", ra is not None and rb is not None)
                if ra is not None and rb is not None:
                    check(f"[EX1.2] pill {key} cao", rb.height, num("STRsixheightB"))
                    check(f"[EX1.2] pill {key} đỉnh", rb.y0 - b[1], ra.y0 - a[1], 0.5)
        # --- Prerequisite ---
        def grid(page):
            lines = [d["rect"] for d in drawings(page)
                     if d["color"] == rgb("COL15") and abs(d["width"] - 0.5) < 0.05]
            horiz = sorted({round(r.y0, 1) for r in lines if r.height < 0.1})
            vert = sorted({round(r.x0, 1) for r in lines if r.width < 0.1})
            return merge(horiz), merge(vert)

        def merge(values):
            out = []
            for v in values:
                if not out or v - out[-1] > 1:
                    out.append(v)
            return out

        def bg(page, key):
            found = [d["rect"] for d in drawings(page)
                     if d["fill"] == rgb(key) and d["rect"].width > 500]
            return max(found, key=lambda r: r.height) if found else None

        (rh, rv), (oh, ov) = grid(ref[0]), grid(doc[3])
        expect(f"[PRE] 6 đường ngang (thấy {len(oh)})", len(oh) == len(rh) == 6)
        expect(f"[PRE] 4 đường dọc (thấy {len(ov)})", len(ov) == len(rv) == 4)
        ra, rb = bg(ref[0], "COL16"), bg(doc[3], "COL16")
        expect("[PRE] nền COL16", ra is not None and rb is not None)
        if ra is not None and rb is not None and len(oh) == 6 and len(ov) == 4:
            check("[PRE] hộp rộng", rb.width, num("GEOtenwide"))
            for i, (x, y) in enumerate(zip(ov, rv)):
                check(f"[PRE] đường dọc {i + 1}", x - rb.x0, y - ra.x0)
            check("[PRE] đỉnh bảng", oh[0] - rb.y0, rh[0] - ra.y0)
            check("[PRE] hàng tiêu đề cao", oh[1] - oh[0], rh[1] - rh[0])
            for i in range(1, 5):
                notes.append(f"[PRE] hàng {i} cao {oh[i + 1] - oh[i]:.2f} "
                             f"(mẫu {rh[i + 1] - rh[i]:.2f})")
                check(f"[PRE] hàng thân {i} cao (±1,0)", oh[i + 1] - oh[i],
                      rh[i + 1] - rh[i], 1.0)
            check("[PRE] đáy bảng -> đáy hộp", rb.y1 - oh[-1], ra.y1 - rh[-1])
        # --- Key Point ---
        got = compare_label("[KP]", ref[5], "KEY POINT 1.1", doc[4], "KEY POINT 1.1")
        if got:
            a, b = got
            body = lambda pg, o: [d["rect"] for d in drawings(pg)
                                  if d["fill"] == rgb("COL14") and d["rect"].width > 300
                                  and o[1] < d["rect"].y0 < o[1] + 30]
            fa, fb = body(ref[5], a), body(doc[4], b)
            expect("[KP] thân COL14", bool(fa and fb))
            if fa and fb:
                check("[KP] thân đỉnh", fb[0].y0 - b[1], fa[0].y0 - a[1])
                check("[KP] thân đáy", fb[0].y1 - b[1], fa[0].y1 - a[1])
                check("[KP] thân trái", fb[0].x0 - b[0], fa[0].x0 - a[0])
                check("[KP] thân phải", fb[0].x1 - b[0], fa[0].x1 - a[0])
            yb = max(s["origin"][1] for s in text_lines(doc[4])
                     if b[1] + 25 < s["origin"][1] < b[1] + 52 and s["size"] > 8)
            check("[KP] baseline công thức", yb - b[1],
                  max(s["origin"][1] for s in text_lines(ref[5])
                      if a[1] + 25 < s["origin"][1] < a[1] + 52 and s["size"] > 8) - a[1])
            icon = [d["rect"] for d in drawings(doc[4])
                    if d["fill"] == rgb("COL13") and set(d["items"]) == {"c"}
                    and abs(d["rect"].width - num("STRelevenicon")) < 0.6]
            expect("[KP] icon Ø 20,2", len(icon) == 1)
            if icon:
                check("[KP] tâm icon trên mép trái", (icon[0].x0 + icon[0].x1) / 2,
                      b[0], 0.4)
        # --- WE 1.5: nét đứt ---
        dashes = lambda pg: [d for d in drawings(pg) if d["color"] == rgb("COL08")
                             and abs(d["width"] - num("STRninerule")) < 0.02]
        da, db = dashes(ref[5]), dashes(doc[4])
        expect(f"[WE1.5] 3 nét đứt (thấy {len(db)})", len(db) == len(da) == 3)
        for d in db:
            m = re.findall(r"[\d.]+", d["dashes"])
            expect(f"[WE1.5] mẫu nét: {d['dashes']}", len(m) >= 2)
            if len(m) >= 2:
                check("[WE1.5] đoạn nét", float(m[0]), num("STRnineon"), 0.15)
                check("[WE1.5] đoạn hở", float(m[1]), num("STRnineoff"), 0.05)
        expect("[WE1.5] không có ô lời bình",
               not [d for d in drawings(doc[4]) if d["fill"] == rgb("COL09")])
        # --- Ghi chú lề trên trang mẫu ---
        for label, key in (("TIP", "COL11"), ("WEB LINK", "COL12")):
            parts = note_parts(ref[4], rgb(key), label)
            expect(f"[mẫu] đọc được {label}", parts is not None)
    else:
        notes.append("không có raw/: bỏ qua so với mẫu")

    check_dots(doc, spec)

    # --- Ghi chú xếp chồng: trang chẵn (6) rồi lẻ (7) ---
    for index, parity in ((5, "chẵn"), (6, "lẻ")):
        page = doc[index]
        expect(f"[note] trang {index + 1} là trang {parity}",
               (index + 1) % 2 == (0 if parity == "chẵn" else 1))
        tip = note_parts(page, rgb("COL11"), "TIP")
        web = note_parts(page, rgb("COL12"), "WEB LINK")
        check_note(f"[note {parity} TIP]", tip, spec)
        check_note(f"[note {parity} WEB]", web, spec)
        if tip and web:
            left = num("GEOsixinner") if parity == "lẻ" else num("GEOsixouter")
            want = left + num("GEOeightmain") + num("GEOeightgap")
            for t, parts in (("TIP", tip), ("WEB", web)):
                check(f"[note {parity}] {t} bên PHẢI cột chính",
                      parts["hdr"].x0 - bleed, want, 0.5)
            check(f"[note {parity}] khe xếp chồng", web["hdr"].y0 - tip["body"].y1,
                  num("SPCeightstack"))

    # --- Ghi chú sát đáy: đẩy lên, không vượt vùng chữ ---
    low = note_parts(doc[9], rgb("COL11"), "TIP")
    expect("[W03] thấy ghi chú bị đẩy lên", low is not None)
    if low:
        check("[W03] đáy ghi chú = đáy vùng chữ", low["body"].y1 + 0.5 - bleed,
              num("GEOsevenB"), 0.5)

    # --- Ô lời bình không được vượt ra ngoài khung hộp (mọi trang) ---
    peach, frame_rgb = rgb("COL09"), rgb("COL07")
    for n, page in enumerate(doc, 1):
        items = drawings(page)
        frames = [d["rect"] for d in items if d["color"] == frame_rgb
                  and abs(d["width"] - 1) < 0.05 and d["items"] in RECT]
        for d in items:
            if d["fill"] == peach and d["rect"].width > 200:
                r = d["rect"]
                expect(f"[khung] trang {n}: ô lời bình {tuple(round(v, 1) for v in r)} "
                       "nằm trong khung",
                       any(f.x0 <= r.x0 and r.x1 <= f.x1 and f.y0 + 2 <= r.y0
                           and r.y1 <= f.y1 - 2 for f in frames))

    # --- Key Point không đủ chỗ: chuyển trọn sang trang sau ---
    expect("[break] trang 8 không có Key Point",
           "KEY POINT" not in doc[7].get_text())
    moved = label_origin(doc[8], "KEY POINT 1.2")
    expect("[break] Key Point nằm ở trang 9", moved is not None)
    if moved:
        check("[break] Key Point ở đỉnh vùng chữ", moved[1] - bleed, num("GEOseventop"), 0.5)

    # --- Bộ đếm reset theo chương ---
    text = " ".join(" ".join(pg.get_text().split()) for pg in doc)
    for label in ("EXPLORE 1.1", "EXPLORE 1.2", "WORKED EXAMPLE 1.5", "WORKED EXAMPLE 2.1"):
        expect(f"[counter] có '{label}'", label in text)

    warnings = [l for l in log.splitlines() if "Warning" in l]
    codes = sorted(re.findall(r"APM-W\d+", " ".join(warnings)))
    expect(f"[log] chỉ có W03 và W10: {codes}", codes == ["APM-W03", "APM-W10"]
           and len(warnings) == 2)
    expect("[log] không Overfull/Underfull",
           not re.search(r"^(Over|Under)full", log, re.M))

    for note in notes:
        print(note)
    for line in failures:
        print("SAI", line)
    print(f"Kết quả M5: {checks - len(failures)}/{checks} phép đo đạt")
    return 1 if failures else 0


# =============================================================================
# M6: bài tập, Review, Cross-topic, Checklist
#     (chạy: python tests/py/measure_drawings.py m6)
# =============================================================================
REF_CHECK = ROOT.parent / "raw" / ("a-level-pure-mathematics-1_checklist-of-"
                                   "understanding-and-end-of-chapter-review-"
                                   "exercises.pdf")


def compile_job(source, job, passes=2, may_fail=False):
    env = dict(os.environ, TEXINPUTS="./sty//" + os.pathsep,
               LUAINPUTS="./lua//" + os.pathsep)
    cmd = ["lualatex", "-interaction=nonstopmode", "-halt-on-error",
           "-output-directory=build", f"-jobname={job}", source]
    for _ in range(passes):
        run = subprocess.run(cmd, env=env, capture_output=True, timeout=600)
        if run.returncode and not may_fail:
            sys.exit(f"Biên dịch lỗi; xem build/{job}.log")
    return (BUILD / f"{job}.log").read_text(encoding="utf-8", errors="replace")


def item_labels(page, y0, y1):
    """Nhãn TYP-ITEM (số câu, nhãn ý): [(chữ, x gốc, baseline)]."""
    out = []
    for sp in text_lines(page):
        x, y = sp["origin"]
        if ("Semibold" in sp["font"] and abs(sp["size"] - 10) < 0.1
                and y0 < y < y1):
            out.append((sp["text"].strip(), x, y))
    return sorted(out, key=lambda t: (round(t[2]), t[1]))


def main_baselines(page, lefts, y0, y1):
    """Baseline các dòng bắt đầu ở một trong các mép trái cho trước (x PDF)."""
    ys = [sp["origin"][1] for sp in text_lines(page)
          if y0 < sp["origin"][1] < y1 and 8.5 < sp["size"] < 10.6
          and any(abs(sp["origin"][0] - x) < 0.6 for x in lefts)]
    out = []
    for y in sorted(ys):
        if not out or y - out[-1] > 2:
            out.append(y)
    return out


def circles(page, rgbv, diameter):
    return [d["rect"] for d in drawings(page)
            if d["fill"] == rgbv and set(d["items"]) == {"c"}
            and abs(d["rect"].width - diameter) < 0.3]


def hrules(page, rgbv, width, min_len=300):
    out = []
    for d in drawings(page):
        r = d["rect"]
        if d["color"] == rgbv and abs(d["width"] - width) < 0.05 \
                and r.height < 0.1 and r.width > min_len:
            out.append((r.y0, r.x0, r.x1))
        elif d["fill"] == rgbv and abs(r.height - width) < 0.1 and r.width > min_len:
            out.append(((r.y0 + r.y1) / 2, r.x0, r.x1))
    return sorted(out)


def check_exercises(spec):
    num = lambda k: spec[k]["number"]
    rgb = lambda k: tuple(int(spec[k]["value"][i:i + 2], 16) for i in (0, 2, 4))
    log = compile_job("tests/test-m6-exercises.tex", "m6-ex")
    doc = pymupdf.open(BUILD / "m6-ex.pdf")
    bleed = num("GEOonebleed")
    paper_w = num("GEOonetrimW") + 2 * bleed
    expect(f"[ex] 9 trang (thấy {len(doc)})", len(doc) == 9)
    ref = pymupdf.open(REF_PAGES) if REF_PAGES.exists() else None
    rv = pymupdf.open(REF_CHECK) if REF_CHECK.exists() else None

    # ---------------------------------------------------------- Exercise 1A ---
    page = doc[0]
    orange = rgb("COL11")
    lab = label_origin(page, "EXERCISE 1A")
    expect("[ex1A] thấy nhãn", lab is not None)
    if lab:
        top = lab[1]
        check("[ex1A] nhãn cao", lab[2].height, num("STReightlabelH"))
        check("[ex1A] nhãn rộng", lab[2].width, num("STReightlabelW"))
        thin = hrules(page, orange, num("STReightrule"))
        expect(f"[ex1A] 2 rule mảnh (thấy {len(thin)})", len(thin) == 2)
        for y, x0, x1 in thin:
            check("[ex1A] rule dài", x1 - x0, num("STReightlength"))
            check("[ex1A] rule mép trái", x0 - bleed, num("GEOsixouter"))
        ours = item_labels(page, top + 25, top + 520)
        last = max(sp["origin"][1] for sp in text_lines(page)
                   if sp["origin"][1] < thin[-1][0])
        check("[ex1A] baseline cuối -> rule đóng", thin[-1][0] - last, num("EXEclose"))
        sec = [sp["origin"][1] for sp in text_lines(page)
               if "Completing" in sp["text"] and sp["size"] > 12]
        if sec:
            check("[ex1A] đáy rule đóng -> tiêu đề mục (26,0)",
                  sec[0] - thin[-1][0] - num("STReightrule") / 2,
                  num("SPCsixbeforerule"))
        left = bleed + num("GEOsixouter")
        for text, x, y in ours:
            if text.isdigit():
                check(f"[ex1A] số câu {text} thụt", x - left, num("GEOelevennum"))
            elif text == "a":
                check(f"[ex1A] nhãn ý {text} (cột 1) thụt", x - left,
                      num("GEOeleventxt"))
        mark = circles(page, rgb("COL17"), num("STRelevenmarker"))
        expect("[ex1A] một huy hiệu PS", len(mark) == 1)
        if mark:
            q7 = [y for t, x, y in ours if t == "7"]
            check("[ex1A] PS đường kính", mark[0].width, num("STRelevenmarker"), 0.1)
            check("[ex1A] PS mép trái = mép cột", mark[0].x0, left)
            if q7:
                check("[ex1A] PS tâm cao hơn baseline",
                      q7[0] - (mark[0].y0 + mark[0].y1) / 2, num("EXEmarkrise"))
        if ref:
            rl = label_origin(ref[4], "EXERCISE 1A")
            theirs = item_labels(ref[4], rl[1] + 25, rl[1] + 520)
            expect(f"[mẫu ex1A] số nhãn {len(ours)} = {len(theirs)}",
                   len(ours) == len(theirs))
            expect("[mẫu ex1A] thứ tự nhãn",
                   [t for t, _, _ in ours] == [t for t, _, _ in theirs])
            for (t, x, y), (rt, rx, ry) in zip(ours, theirs):
                check(f"[mẫu ex1A] {t}: baseline", y - top, ry - rl[1])
                # cột 2/3 của một số hàng trên mẫu lệch nhau ~1 bp (dàn tay)
                check(f"[mẫu ex1A] {t}: x", x, rx, 1.0)

    # --------------------------------------------------------------- Review ---
    magenta = rgb("COL15")
    rule_y = bleed + num("STRfifteenY")
    for index, label_expected in ((1, True), (2, False)):
        page = doc[index]
        tag = f"[review tr.{index + 1}]"
        rules = hrules(page, magenta, num("STRfifteenrule"), 600)
        rules = [r for r in rules if abs(r[0] - rule_y) < 1]
        expect(f"{tag} một rule lặp (thấy {len(rules)})", len(rules) == 1)
        if rules:
            check(f"{tag} rule y", rules[0][0], rule_y)
            check(f"{tag} rule tràn trái", rules[0][1], 0.0)
            check(f"{tag} rule tràn phải", rules[0][2], paper_w)
        lab = label_origin(page, "END-OF-CHAPTER REVIEW EXERCISE 1")
        expect(f"{tag} nhãn chỉ ở trang đầu", (lab is not None) == label_expected)
        if lab:
            check(f"{tag} nhãn rộng", lab[2].width, num("REVlabelW"))
            check(f"{tag} nhãn cao", lab[2].height, num("REVlabelH"))
            check(f"{tag} nhãn ở đỉnh vùng chữ", lab[1] - bleed, num("GEOseventop"))
        odd = index == 1           # trang 7 (lẻ), trang 8 (chẵn)
        left = bleed + (num("GEOsixinner") if odd else num("GEOsixouter"))
        labels = item_labels(page, rule_y, 770)
        first = min(y for _, _, y in labels)
        check(f"{tag} rule -> baseline đầu", first - rules[0][0],
              num("SPCtwelvefirst") if label_expected else num("SPCtwelvecont"))
        for text, x, y in labels:
            if text[:1].isdigit():
                check(f"{tag} số câu {text.split()[0]} căn trái", x - left,
                      num("GEOthirteennum"))
        edge = left + num("GEOsixfull")
        ends = [sp for sp in text_lines(page)
                if re.fullmatch(r"\[\d\]", sp["text"].strip())
                or sp["text"].strip().endswith(("2011", "2012"))]
        expect(f"{tag} có điểm / trích dẫn", bool(ends))
        for sp in ends:
            right = sp["bbox"][2]
            # PyMuPDF cộng FakeStretch hai lần ở glyph cuối của span serif
            tol = 0.3 if "Semi" in sp["font"] else 0.9
            check(f"{tag} '{sp['text'].strip()[-8:]}' căn phải mép ngoài",
                  right, edge, tol)
        marks = circles(page, rgb("COL08"), num("STRelevenmarker"))
        expect(f"{tag} marker past-paper (thấy {len(marks)})",
               len(marks) == (1 if label_expected else 2))
        for m in marks:
            check(f"{tag} marker mép trái = mép cột", m.x0, left)
            near = min((y for t, x, y in labels if t[:1].isdigit()),
                       key=lambda y: abs(y - m.y1))
            check(f"{tag} marker tâm cao hơn baseline",
                  near - (m.y0 + m.y1) / 2, num("REVmarkrise"))
        if rv and not label_expected:
            # Trang tiếp của Review: nội dung cùng cấu trúc dòng với mẫu.
            lefts = [left + num("GEOthirteennum"), left + num("GEOthirteentxt"),
                     left + num("GEOthirteenstem"), left + num("GEOthirteenfirst")]
            ys = main_baselines(page, lefts, rule_y, 760)
            rys = main_baselines(rv[2], [82.2, 98.5, 99.8, 100.5, 114.0, 115.5],
                                 rule_y, 760)
            cites = lambda pg: [sp["origin"][1] for sp in text_lines(pg)
                                if sp["text"].startswith("Cambridge")
                                and sp["origin"][1] > 100]
            a = sorted(ys + cites(page))
            b = sorted(rys + cites(rv[2]))
            expect(f"[mẫu review] số dòng {len(a)} = {len(b)}", len(a) == len(b))
            for i, (y, ry) in enumerate(zip(a, b), 1):
                check(f"[mẫu review] dòng {i}", y, ry)
        # Nhãn ý và nội dung ý (GEO-13).
        for text, x, y in labels:
            if text in ("a", "b", "c", "i", "ii", "iii") and x - left < 47:
                check(f"{tag} nhãn ý {text} thụt", x - left,
                      num("GEOthirteentxt"), 0.4)

    expect("[sau review] trang thường không còn rule",
           not hrules(doc[3], magenta, num("STRfifteenrule"), 600))

    # ---------------------------------------------------------- Cross-topic ---
    amber = rgb("COL21")
    for index in range(4, 8):
        rules = hrules(doc[index], amber, num("STRfifteenrule"), 600)
        expect(f"[cross tr.{index + 1}] rule COL21 (thấy {len(rules)})",
               len(rules) == 1 and abs(rules[0][0] - rule_y) < TOL)
        has = "CROSS-TOPIC REVIEW EXERCISE" in doc[index].get_text()
        expect(f"[cross tr.{index + 1}] nhãn chỉ ở trang đầu", has == (index == 4))
    expect("[cross] trang sau không còn rule",
           not hrules(doc[8], amber, num("STRfifteenrule"), 600))

    # ------------------------------------------------------ Hai marker (W12) ---
    expect("[W12] chỉ một marker (past)",
           len(circles(doc[8], rgb("COL08"), num("STRelevenmarker"))) == 1
           and not circles(doc[8], rgb("COL17"), num("STRelevenmarker")))
    warnings = [l for l in log.splitlines() if "Warning" in l]
    expect(f"[log bài tập] chỉ một APM-W12: {warnings}",
           len(warnings) == 1 and "APM-W12" in warnings[0])
    expect("[log bài tập] không Overfull/Underfull",
           not re.search(r"^(Over|Under)full", log, re.M))


def check_checklist(spec):
    num = lambda k: spec[k]["number"]
    rgb = lambda k: tuple(int(spec[k]["value"][i:i + 2], 16) for i in (0, 2, 4))
    log = compile_job("tests/test-m6-checklist.tex", "m6-ck")
    doc = pymupdf.open(BUILD / "m6-ck.pdf")
    bleed = num("GEOonebleed")
    paper_w = num("GEOonetrimW") + 2 * bleed
    paper_h = num("GEOonetrimH") + 2 * bleed
    expect(f"[ck] 3 trang (thấy {len(doc)})", len(doc) == 3)
    ref = pymupdf.open(REF_CHECK) if REF_CHECK.exists() else None

    def grid(page):
        lines = [d["rect"] for d in drawings(page)
                 if d["color"] == rgb("COL04")
                 and abs(d["width"] - num("STRfourteengrid")) < 0.05]
        merge = lambda v: [x for i, x in enumerate(v) if i == 0 or x - v[i - 1] > 1]
        return (merge(sorted({round(r.y0, 2) for r in lines if r.height < 0.1})),
                merge(sorted({round(r.x0, 2) for r in lines if r.width < 0.1})),
                lines)

    for index, parity in ((0, "chẵn"), (1, "lẻ")):
        page = doc[index]
        tag = f"[ck {parity}]"
        left = bleed + (num("GEOsixinner") if parity == "lẻ" else num("GEOsixouter"))
        bg = [d["rect"] for d in drawings(page)
              if d["fill"] == rgb("COL19") and d["rect"].width > 600]
        expect(f"{tag} một nền COL19", len(bg) == 1)
        if bg:
            check(f"{tag} nền từ đáy header", bg[0].y0, bleed + num("GEOsixteentop"))
            check(f"{tag} nền tràn đáy", bg[0].y1, paper_h)
            check(f"{tag} nền tràn ngang", bg[0].width, paper_w)
        panel = [d["rect"] for d in drawings(page)
                 if d["fill"] == rgb("COL20") and d["rect"].width > 500]
        expect(f"{tag} một panel", len(panel) == 1)
        horiz, _, lines = grid(page)
        if not panel:
            continue
        panel = panel[0]
        check(f"{tag} panel mép trái", panel.x0, left)
        check(f"{tag} panel rộng", panel.width, num("GEOfifteenW"))
        check(f"{tag} panel đỉnh = mẫu", panel.y0, 101.97)
        title = [sp for sp in text_lines(page) if sp["text"].startswith("Checklist")
                 and sp["size"] > 15]
        expect(f"{tag} có tiêu đề", bool(title))
        if title:
            check(f"{tag} tiêu đề baseline", title[0]["origin"][1], 92.0)
            check(f"{tag} tiêu đề mép trái", title[0]["origin"][0], left)
        expect(f"{tag} bảng 5 đường ngang (thấy {len(horiz)})", len(horiz) == 5)
        if len(horiz) == 5:
            check(f"{tag} đáy bảng -> đáy panel", panel.y1 - horiz[-1],
                  num("SPCelevenbottom"))
            x0 = min(r.x0 for r in lines)
            x1 = max(r.x1 for r in lines)
            check(f"{tag} bảng rộng (tâm nét)",
                  x1 - x0 - num("STRfourteengrid"), num("STRfourteentotal"))
            check(f"{tag} bảng thụt", x0 + num("STRfourteengrid") / 2 - panel.x0,
                  num("STRfourteenindent"), 0.5)
            check(f"{tag} hàng tiêu đề cao", horiz[1] - horiz[0],
                  num("STRfourteenheadH"))
            for i in range(1, 4):
                check(f"{tag} hàng thân {i} cao", horiz[i + 1] - horiz[i],
                      num("STRfourteenrowH"))
        bullets = [r for r in circles(page, rgb("COL01"), num("STRthirteendot"))
                   if abs(r.height - r.width) < 0.1]
        expect(f"{tag} 16 bullet tròn (thấy {len(bullets)})", len(bullets) == 16)
        base = main_baselines(page, [left + num("GEOfifteeninset"),
                                     left + num("GEOfifteeninset")
                                     + num("STRthirteenhang")], panel.y0, 506)
        # dòng cuối bắt đầu bằng công thức (lệch thêm mathsurround)
        extra = main_baselines(page, [left + num("GEOfifteeninset")
                                      + num("STRthirteenhang") + 1.2], panel.y0, 506)
        base = sorted(set(base) | set(extra))
        for r in bullets:
            check(f"{tag} bullet mép trái", r.x0 - panel.x0,
                  num("GEOfifteeninset") + 0.3, 0.4)
            near = min(base, key=lambda y: abs(y - (r.y0 + r.y1) / 2))
            check(f"{tag} tâm bullet cao hơn baseline",
                  near - (r.y0 + r.y1) / 2, num("STRthirteenrise"))
        if base:
            check(f"{tag} đỉnh panel -> baseline đầu", base[0] - panel.y0,
                  num("SPCeleventop"))
        if ref:
            rbase = main_baselines(ref[0], [66.6, 80.8], 101, 506)
            expect(f"{tag} số dòng {len(base)} = mẫu {len(rbase)}",
                   len(base) == len(rbase))
            for i, (y, ry) in enumerate(zip(base, rbase), 1):
                check(f"{tag} baseline dòng {i} = mẫu", y, ry)
            rhoriz = grid(ref[0])[0]
            for i, (y, ry) in enumerate(zip(horiz, rhoriz), 1):
                check(f"{tag} đường bảng {i} = mẫu", y, ry, 0.5)
        frac = [d["rect"] for d in drawings(page)
                if d["color"] == rgb("COL04") and abs(d["width"] - 0.5) < 0.02
                and d["rect"].height < 0.1 and 4 < d["rect"].width < 90
                and d["rect"].y0 < 500]
        expect(f"{tag} có thanh phân số 0,5", len(frac) >= 2)
        if frac:
            check(f"{tag} thanh công thức nghiệm",
                  max(r.width for r in frac), 60.37, 1.5)

    expect("[sau checklist] trang thường không còn nền",
           not [1 for d in drawings(doc[2])
                if d["fill"] == rgb("COL19") and d["rect"].width > 600])
    expect("[log checklist] không cảnh báo",
           not [l for l in log.splitlines() if "Warning" in l])
    expect("[log checklist] không Overfull/Underfull",
           not re.search(r"^(Over|Under)full", log, re.M))

    bad = compile_job(r"\def\apmtestoverflow{}\input{tests/test-m6-checklist.tex}",
                      "m6-ck-long", passes=1, may_fail=True)
    expect("[E06] checklist dài hơn một trang -> APM-E06", "[APM-E06]" in bad)


def measure_m6():
    spec = json.loads((ROOT / "tests/ref/spec.json").read_text(encoding="utf-8"))["tokens"]
    BUILD.mkdir(exist_ok=True)
    check_exercises(spec)
    check_checklist(spec)
    for note in notes:
        print(note)
    for line in failures[:60]:
        print("SAI", line)
    print(f"Kết quả M6: {checks - len(failures)}/{checks} phép đo đạt")
    return 1 if failures else 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] == ["m5"]:
        return measure_m5()
    if sys.argv[1:] == ["m6"]:
        return measure_m6()
    spec = json.loads((ROOT / "tests/ref/spec.json").read_text(encoding="utf-8"))["tokens"]
    for job, opts, bleed_on in (("m2-bleed", "bleed", True), ("m2-nobleed", "nobleed", False)):
        pdf, log = compile_variant(job, opts)
        measure(pdf, bleed_on, spec)
        warnings = [l for l in log.splitlines() if "Warning" in l]
        w05 = [l for l in warnings if "APM-W05" in l]
        expect(f"[{opts}] đúng một APM-W05 (thấy {len(w05)})", len(w05) == 1)
        expect(f"[{opts}] cảnh báo ngoài APM-W05: {[l for l in warnings if l not in w05]}",
               len(warnings) == len(w05))
        expect(f"[{opts}] có Overfull/Underfull",
               not re.search(r"^(Over|Under)full", log, re.M))
        for line in re.findall(r"APM-GEOM.*", log):
            print(f"{opts}: {line}")

    for line in failures[:60]:
        print("SAI", line)
    print(f"Kết quả: {checks - len(failures)}/{checks} phép đo đạt (dung sai {TOL} bp)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

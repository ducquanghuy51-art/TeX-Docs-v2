#!/usr/bin/env python3
"""Nghiệm thu M7. Chạy trong alevelpm1/:

    python tests/py/measure_spans.py toc | integration | demo | ssot

toc          mục lục iii-v so với PDF mẫu; biến thể WL-34
integration  mục lục tự sinh, liên kết, đánh số, 4 tổ hợp option, APM-E07, draft
demo         apm-demo.tex: 13 trang, font, so pixel với trang mẫu
ssot         không số trần (có đơn vị) ngoài sty/apm-tokens.sty
Mã thoát 0 khi mọi phép kiểm đạt.
"""
import glob
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pymupdf

ROOT = Path.cwd()
BUILD = ROOT / "build"
RAW = ROOT.parent / "raw"
PREFIX = "a-level-pure-mathematics-1_"
REF_TOC = RAW / (PREFIX + "toc.pdf")
REF_OPENER = RAW / (PREFIX + "chapter-page.pdf")
REF_CONTENT = RAW / (PREFIX + "contents.pdf")
REF_CHECK = RAW / (PREFIX + "checklist-of-understanding-and-end-of-chapter-review-"
                   "exercises.pdf")
TOL = 0.3

failures, notes = [], []
checks = 0


def expect(label, condition):
    global checks
    checks += 1
    if not condition:
        failures.append(label)


def check(label, got, want, tol=TOL):
    expect(f"{label}: đo {got:.3f}, chuẩn {want:.3f} (±{tol})", abs(got - want) <= tol)


def load_spec():
    return json.loads((ROOT / "tests/ref/spec.json").read_text(encoding="utf-8"))["tokens"]


def tex_env():
    return dict(os.environ, TEXINPUTS="./sty//" + os.pathsep,
                LUAINPUTS="./lua//" + os.pathsep)


def compile_tex(source, job, passes=3, may_fail=False):
    BUILD.mkdir(exist_ok=True)
    cmd = ["lualatex", "-interaction=nonstopmode", "-halt-on-error",
           "-output-directory=build", f"-jobname={job}", source]
    snapshots = []
    for _ in range(passes):
        run = subprocess.run(cmd, env=tex_env(), capture_output=True, timeout=900)
        if run.returncode:
            if may_fail:
                break
            sys.exit(f"Biên dịch lỗi; xem build/{job}.log")
        toc = BUILD / f"{job}.toc"
        snapshots.append(toc.read_bytes() if toc.exists() else b"")
    log = (BUILD / f"{job}.log").read_text(encoding="utf-8", errors="replace")
    return BUILD / f"{job}.pdf", log, snapshots


def warnings_in(log):
    return [l for l in log.splitlines() if "Warning" in l]


def clean_log(tag, log, allowed=()):
    extra = [l for l in warnings_in(log) if not any(a in l for a in allowed)]
    expect(f"{tag} cảnh báo ngoài danh sách: {extra[:4]}", not extra)
    expect(f"{tag} Overfull/Underfull", not re.search(r"^(Over|Under)full", log, re.M))
    expect(f"{tag} thiếu glyph", "Missing character" not in log)


def spans(page):
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            for span in line["spans"]:
                if span["text"].strip() and "Helvetica" not in span["font"]:
                    yield span


def folio(page):
    got = [s["text"].strip() for s in spans(page) if abs(s["size"] - 8.5) < 0.05]
    return got[0] if got else ""


# =============================================================================
# MỤC LỤC
# =============================================================================
def toc_rows(page):
    """Dòng mục lục: [(baseline, [span theo x])]; mũ và ° gộp vào dòng gần nhất."""
    base, small = [], []
    for s in spans(page):
        if s["origin"][1] < 55 or s["size"] > 31 or s["size"] < 6                 or abs(s["size"] - 8.5) < 0.05:       # số trong tab
            continue
        (base if s["size"] > 10.5 else small).append(s)
    rows = []
    for s in sorted(base, key=lambda s: s["origin"][1]):
        if rows and s["origin"][1] - rows[-1][0] < 3:
            rows[-1][1].append(s)
        else:
            rows.append((s["origin"][1], [s]))
    for s in small:
        near = min(rows, key=lambda r: abs(r[0] - s["origin"][1]))
        near[1].append(s)
    return [(y, sorted(r, key=lambda s: s["origin"][0])) for y, r in rows]


def right_edge(span, stretch):
    """Mép phải thật của span: PyMuPDF cộng FakeStretch hai lần ở glyph cuối."""
    page_x1 = span["bbox"][2]
    chars = max(len(span["text"].rstrip()), 1)
    last = (page_x1 - span["origin"][0]) / chars
    return page_x1 - last * (1 - 1 / stretch)


def check_toc():
    spec = load_spec()
    num = lambda k: spec[k]["number"]
    pdf, log, _ = compile_tex(r"\input{tests/test-m7-toc.tex}", "m7-toc")
    clean_log("[toc log]", log)
    doc = pymupdf.open(pdf)
    ref = pymupdf.open(REF_TOC) if REF_TOC.exists() else None
    bleed = num("GEOonebleed")
    color = lambda k: int(spec[k]["value"], 16)
    folios = ["iii", "iv", "v"]
    counts = [32, 31, 23]
    all_pitches = []
    for i in range(3):
        page = doc[i]
        tag = f"[toc {folios[i]}]"
        odd = i != 1
        left = bleed + (num("GEOsixinner") if odd else num("GEOsixouter"))
        edge = left + num("GEOseventeen")
        expect(f"{tag} số trang La Mã", folio(page) == folios[i])
        rows = toc_rows(page)
        expect(f"{tag} {len(rows)} dòng (chuẩn {counts[i]})", len(rows) == counts[i])
        body = rows[1:] if i == 0 else rows
        if i == 0:
            check(f"{tag} baseline 'Contents'", rows[0][0], 101.87)
            check(f"{tag} 'Contents' -> mục đầu", body[0][0] - rows[0][0],
                  num("SPCfifteentitle"))
            expect(f"{tag} running head 'Contents'",
                   any(s["text"].strip() == "Contents" and abs(s["size"] - 12) < 0.1
                       for s in spans(page)))
        for y, r in body:
            title, number = r[0], r[-1]
            head = title["size"] > 12.5
            name = " ".join(s["text"] for s in r[:-1])[:30]
            check(f"{tag} '{name}' mép trái", title["origin"][0], left)
            check(f"{tag} '{name}' số trang cùng baseline",
                  number["origin"][1], y, 0.02)
            stretch = num("CALstretchserifbold") if head else num("CALstretchseriftoc")
            check(f"{tag} '{name}' số trang căn phải", right_edge(number, stretch),
                  edge)
            if name.startswith("Cross-topic"):
                want = color("COL21")
            else:
                want = color("COL01") if head else color("COL04")
            expect(f"{tag} '{name}' màu", title["color"] == want
                   and number["color"] == want)
        for (y0, _), (y1, r1) in zip(body, body[1:]):
            head = r1[0]["size"] > 12.5
            all_pitches.append((head, y1 - y0))
        art = [d for d in page.get_drawings()
               if d["rect"].y0 > 55 and not (d["rect"].y0 > 380 and d["rect"].y1 < 420)]
        expect(f"{tag} không đường kẻ, không chấm dẫn", not art
               and "...." not in page.get_text())
        if ref:
            theirs = toc_rows(ref[i])
            expect(f"{tag} số dòng bằng mẫu {len(theirs)}", len(theirs) == len(rows))
            for (y, r), (ry, rr) in zip(rows, theirs):
                check(f"{tag} baseline = mẫu ({r[0]['text'][:20]})", y, ry)
    for head, pitch in all_pitches:
        want = num("LEADtocone") if head else num("LEADtoctwo")
        check("[toc] pitch " + ("cấp 1" if head else "cấp 2"), pitch, want, 0.1)
    check("[toc] trang iv kết thúc", toc_rows(doc[1])[-1][0], 682.0, 0.5)
    check("[toc] trang v kết thúc", toc_rows(doc[2])[-1][0], 553.1, 0.5)

    # Toán trong tiêu đề (TYP-TOC-MATH, ADR-21).
    rows = {" ".join(s["text"] for s in r)[:3]: (y, r) for p in (1, 2)
            for y, r in toc_rows(doc[p])}
    y, r = rows["6.1"]
    sup = [s for s in r if s["size"] < 9]
    expect("[toc toán] 6.1 có mũ n", len(sup) == 1)
    if sup:
        check("[toc toán] cỡ mũ", sup[0]["size"], 7.7, 0.2)
        check("[toc toán] độ nâng mũ", y - sup[0]["origin"][1], 4.18, 0.3)
    expect("[toc toán] ngoặc cùng font Times, cùng cỡ",
           all("Termes" in s["font"] and abs(s["size"] - 11) < 0.7
               for s in r if "(" in s["text"] or ")" in s["text"]))
    y, r = rows["5.1"]
    expect("[toc toán] dấu độ không nâng",
           all(abs(s["origin"][1] - y) < 0.1 for s in r if "°" in s["text"]))
    # WL-34: số hai chữ số, tiêu đề gập dòng.
    pdf, log, _ = compile_tex(r"\def\apmtestwl{}\input{tests/test-m7-toc.tex}",
                              "m7-toc-wl")
    clean_log("[WL-34 log]", log)
    page = pymupdf.open(pdf)[0]
    left = bleed + num("GEOsixinner")
    lines = {}
    for b in page.get_text("rawdict")["blocks"]:
        for ln in b.get("lines", []):
            for s in ln["spans"]:
                for c in s["chars"]:
                    if c["c"].strip() and 120 < c["origin"][1] < 260:
                        lines.setdefault(round(c["origin"][1], 1), []).append(
                            (c["origin"][0], c["c"]))
    text = [sorted(lines[y]) for y in sorted(lines)]
    expect(f"[WL-34] 3 dòng (thấy {len(text)})", len(text) == 3)
    if len(text) == 3:
        chap = next(x for x, c in text[0] if c == "A")
        check("[WL-34] chương 10: chữ ở +14,0", chap - left,
              num("GEOeighteenchap"))
        sec = next(x for x, c in text[1] if c == "A")
        check("[WL-34] mục 1.10: chữ ở +22,0", sec - left, num("GEOeighteensec"))
        check("[WL-34] dòng gập giữ hang", text[2][0][0] - left,
              num("GEOeighteensec"))
        digits = [x for x, c in text[0] if c in "10" and x < chap]
        notes.append(f"WL-34: khoảng từ gốc chữ số cuối của '10' tới chữ đầu "
                     f"tiêu đề = {chap - max(digits):.1f} bp (số 1 chữ số: ~14 - "
                     "bề rộng số); số hai chữ số trông sát")


# =============================================================================
# TÍCH HỢP
# =============================================================================
def check_integration():
    spec = load_spec()
    num = lambda k: spec[k]["number"]
    pdf, log, snaps = compile_tex(r"\input{tests/test-m7-integration.tex}",
                                  "m7-int")
    clean_log("[int log]", log)
    expect("[int] .toc ổn định giữa lượt 2 và 3", snaps[1] == snaps[2])
    doc = pymupdf.open(pdf)
    folios = [folio(p) for p in doc]
    mark = folios.index("1", 1)
    expect(f"[int] tiền truyện La Mã: {folios[:mark]}",
           folios[:mark] == ["i", "ii", "iii"])
    expect(f"[int] thân sách Ả Rập từ 1, liền mạch: {folios[mark:]}",
           folios[mark:] == [str(n) for n in range(1, len(doc) - mark + 1)])
    expect("[int] không trang trống ngoài trang giả",
           all(any(s["origin"][1] > 55 and abs(s["size"] - 8.5) > 0.05
                   for s in spans(p)) or p.number in (1, 2, 11, 14, 15)
               for p in doc))
    flat = [" ".join(p.get_text().split()) for p in doc]
    where = {}
    for i, t in enumerate(flat):
        if t.startswith("Chapter 2 ") or " Chapter 2 Series" in t:
            where.setdefault("ch2", i)
    expect("[int] chương 2 mở ở trang chẵn (GR-21)",
           "ch2" in where and int(folios[where["ch2"]]) % 2 == 0)

    # Mục lục tự sinh: số trang khớp trang thật của đích.
    outline = doc.get_toc()
    toc_text = flat[0]
    expected = ["Series introduction", "How to use this book", "1 Quadratics",
                "End-of-chapter review exercise 1", "2 Series",
                "End-of-chapter review exercise 2", "Cross-topic review exercise 1",
                "Practice exam-style paper", "Answers", "Glossary", "Index"]
    titles = [t[1] for t in outline]
    for name in expected:
        expect(f"[int] bookmark '{name}'", name in titles)
        entry = next((t for t in outline if t[1] == name), None)
        if entry:
            printed = folios[entry[2] - 1]
            expect(f"[int] mục lục ghi '{name}' ở trang {printed}",
                   re.search(re.escape(name.split(' ', 1)[-1]) + r".{0,3}?\b"
                             + printed + r"\b", toc_text) is not None)
    expect("[int] bookmark là chữ thuần",
           "2.1 Binomial expansion of (a + b)n" in titles
           and not any("\\" in t or "$" in t for t in titles))
    links = [l for l in doc[0].get_links() if l.get("page", -1) >= 0]
    targets = sorted({l["page"] for l in links})
    expect(f"[int] liên kết mục lục trỏ đúng trang của bookmark: {targets}",
           set(targets) <= {t[2] - 1 for t in outline} and len(links) >= 12)
    expect("[int] \\ref và \\pageref",
           any("Chapter 1 on page 1" in t for t in flat)
           and any("Worked example 1.1 and Section 1.1" in t for t in flat))
    expect("[int] Checklist không vào mục lục",
           "Checklist" not in toc_text)
    expect("[int] mục trong hậu truyện không đánh số",
           "An unnumbered back-matter section" in titles)
    expect("[int] bộ đếm theo chương", any("KEY POINT 2.1" in t for t in flat))

    # 4 tổ hợp option.
    bleed = num("GEOonebleed")
    for colour in ("screen", "print"):
        for trim in ("bleed", "nobleed"):
            tag = f"[{colour},{trim}]"
            pdf, log, _ = compile_tex(
                r"\def\apmtestopts{%s,%s}\input{tests/test-m7-integration.tex}"
                % (colour, trim), f"m7-int-{colour}-{trim}")
            clean_log(tag, log)
            d = pymupdf.open(pdf)
            width = num("GEOonetrimW") + (2 * bleed if trim == "bleed" else 0)
            check(tag + " khổ MediaBox", d[0].mediabox.width, width, 0.05)
            expect(tag + " số trang", len(d) == len(doc))
            streams = b"".join(d.xref_stream(x) for x in d[4].get_contents())
            expect(tag + " mực COL-04",
                   bool(re.search(rb"0 0 0 1 k", streams)) == (colour == "print"))

    # Gói bị cấm (APM-E07).
    for package in ("fancyhdr", "tocloft"):
        (BUILD / "e07.tex").write_text(
            r"\documentclass{alevelpm1}\usepackage{%s}\begin{document}x"
            r"\end{document}" % package, encoding="utf-8")
        _, log, _ = compile_tex("build/e07.tex", "e07", passes=1, may_fail=True)
        expect(f"[E07] nạp {package}", "[APM-E07]" in log)
    expect("[ADR-08] lớp không nạp fancyhdr/tocloft/sidenotes",
           not any(re.search(r"/%s\.sty" % p, (BUILD / "m7-int.log").read_text(
               encoding="utf-8", errors="replace"))
               for p in ("fancyhdr", "tocloft", "sidenotes")))

    # draft: đúng một cảnh báo danh sách giả định; debuggrid biên dịch được.
    pdf, log, _ = compile_tex(
        r"\def\apmtestopts{draft,debuggrid}\input{tests/test-m7-integration.tex}",
        "m7-int-draft")
    w = warnings_in(log)
    expect(f"[draft] đúng một APM-W14: {w}", len(w) == 1 and "APM-W14" in w[0])


# =============================================================================
# DEMO
# =============================================================================
DEMO_FOLIOS = ["iii", "iv", "v", "1", "2", "3", "4", "5", "6", "7",
               "30", "31", "32"]
# (PDF mẫu, trang) cho từng trang demo; loại chữ: "mẫu" = nội dung dựng theo dữ
# liệu mẫu, "thay thế" = có chữ hoặc ảnh khác bản mẫu.
DEMO_REF = ([(REF_TOC, i, "dữ liệu mẫu") for i in range(3)]
            + [(REF_OPENER, 0, "dữ liệu mẫu, ảnh trích tạm")]
            + [(REF_CONTENT, i, "một phần chữ lược/thay thế") for i in range(6)]
            + [(REF_CHECK, i, "chữ thay thế") for i in range(3)])


def pixel_stats(page, ref_page, dpi=144, threshold=48):
    a = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csRGB)
    b = ref_page.get_pixmap(dpi=dpi, colorspace=pymupdf.csRGB)
    if (a.width, a.height) != (b.width, b.height):
        return None
    sa, sb = a.samples, b.samples
    limit = int((a.height - 25 * dpi / 72)) * a.stride   # bỏ dòng bản quyền mẫu
    bad = 0
    for i in range(0, limit, 3):
        if (abs(sa[i] - sb[i]) > threshold or abs(sa[i + 1] - sb[i + 1]) > threshold
                or abs(sa[i + 2] - sb[i + 2]) > threshold):
            bad += 1
    return 100 * bad / (limit / 3)


def check_demo():
    spec = load_spec()
    num = lambda k: spec[k]["number"]
    source = r"\input{tests/apm-demo.tex}"
    if REF_OPENER.exists():
        ref = pymupdf.open(REF_OPENER)
        info = max(ref[0].get_image_info(xrefs=True),
                   key=lambda i: i["width"] * i["height"])
        pix = pymupdf.Pixmap(ref, info["xref"])
        if pix.colorspace.n != 3:
            pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
        pix.set_dpi(300, 300)
        BUILD.mkdir(exist_ok=True)
        pix.save(BUILD / "ref-opener-image.png")
        source = r"\def\apmdemoimage{build/ref-opener-image.png}" + source
    pdf, log, snaps = compile_tex(source, "m7-demo")
    clean_log("[demo log]", log)
    expect("[demo] .toc ổn định giữa lượt 2 và 3", snaps[1] == snaps[2])
    doc = pymupdf.open(pdf)
    expect(f"[demo] 13 trang (thấy {len(doc)})", len(doc) == 13)
    got = [folio(p) for p in doc]
    expect(f"[demo] số trang: {got}", got == DEMO_FOLIOS)
    bleed = num("GEOonebleed")
    for p in doc:
        check(f"[demo] TrimBox trang {p.number + 1}", p.trimbox.x0, bleed, 0.01)
        check(f"[demo] TrimBox rộng trang {p.number + 1}", p.trimbox.width,
              num("GEOonetrimW"), 0.02)
    text = " ".join(" ".join(p.get_text().split()) for p in doc)
    expect("[demo] không watermark", "Review Copy" not in text
           and "Redistribution" not in text)
    for label in ("EXPLORE 1.1", "EXPLORE 1.2", "WORKED EXAMPLE 1.5",
                  "KEY POINT 1.1", "EXERCISE 1A", "END-OF-CHAPTER REVIEW EXERCISE 1"):
        expect(f"[demo] bộ đếm: {label}", label in text)
    fonts = subprocess.run(["pdffonts", str(pdf)], capture_output=True,
                           timeout=120).stdout.decode("utf-8", "replace")
    rows = fonts.splitlines()[2:]
    expect("[GR-9] không Helvetica", "Helvetica" not in fonts)
    expect("[GR-9] không Type 3", "Type 3" not in fonts)
    expect("[GR-9] mọi font nhúng", rows and all(
        r.split()[-5] == "yes" for r in rows))
    if all(r.exists() for r, _, _ in DEMO_REF):
        refs = {}
        notes.append("so pixel 144 dpi (ngưỡng IV.2: < 5% mỗi trang; mẫu còn "
                     "watermark):")
        for i, (path, index, kind) in enumerate(DEMO_REF):
            refs.setdefault(path, pymupdf.open(path))
            percent = pixel_stats(doc[i], refs[path][index])
            expect(f"[pixel] trang demo {i + 1}: cùng khổ", percent is not None)
            if percent is None:
                continue
            notes.append(f"  trang {i + 1:2} ({DEMO_FOLIOS[i]:>3}): "
                         f"{percent:5.2f}%  [{kind}]")
            expect(f"[pixel] trang {i + 1}: {percent:.2f}% >= 5%", percent < 5.0)
    else:
        notes.append("không có raw/: bỏ qua so pixel")


# =============================================================================
# SSOT (GR-2, IV.1 #27)
# =============================================================================
LITERAL = re.compile(r"(?<![\d.#])(\d*\.?\d+)\s*(bp|pt|mm|cm|em|ex|in)(?![a-zA-Z])")
# Thành ngữ TeX, không phải số thiết kế.
IDIOMS = [
    r"-1000pt",                     # giá trị mốc của \prevdepth
    r"offset\{-1in\}",            # \setlength\hoffset{-1in}: gốc trang
    r"[xy]=1bp",                    # đơn vị toạ độ TikZ
    r"10pt(?=\])",                  # tuỳ chọn cỡ của lớp book
    r"lineskip=\s*\d+pt",           # giá trị mặc định của TeX
]


def check_ssot():
    files = sorted(glob.glob("sty/*.sty")) + ["alevelpm1.cls"]
    found = 0
    for name in files:
        if name.endswith("apm-tokens.sty"):
            continue
        for number, line in enumerate(Path(name).read_text(encoding="utf-8")
                                      .splitlines(), 1):
            code = re.sub(r"(?<!\\)%.*", "", line)
            code = re.sub("|".join(IDIOMS), "", code)
            for match in LITERAL.finditer(code):
                if float(match.group(1)) != 0:
                    found += 1
                    notes.append(f"[SSOT] vi phạm {name}:{number}: {match.group(0)}")
    expect(f"[SSOT] số trần ngoài apm-tokens: {found}", found == 0)
    notes.append("SSOT: quét giá trị có đơn vị; hệ số không đơn vị (vd. toạ độ "
                 "icon theo \\apmICONunit) không thuộc phép quét")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    modes = {"toc": check_toc, "integration": check_integration,
             "demo": check_demo, "ssot": check_ssot}
    if len(sys.argv) != 2 or sys.argv[1] not in modes:
        print(__doc__)
        return 2
    modes[sys.argv[1]]()
    for note in notes:
        print(note)
    for line in failures[:50]:
        print("SAI", line)
    print(f"Kết quả {sys.argv[1]}: {checks - len(failures)}/{checks} phép kiểm đạt")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

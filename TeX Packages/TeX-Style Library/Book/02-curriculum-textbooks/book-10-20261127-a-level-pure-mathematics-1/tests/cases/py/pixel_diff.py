#!/usr/bin/env python3
"""Nghiệm thu M3: so trang mở chương và nhịp dọc với PDF mẫu và spec.json.

Chạy trong alevelpm1/ (script tự biên dịch tests/test-m3-opener.tex):
    python tests/py/pixel_diff.py
Ảnh nền của trang mẫu được trích vào build/ chỉ để so pixel; không đưa vào dự án.
Không có raw/ thì bỏ qua các phép so với mẫu, chỉ so với spec.json.
Mã thoát 0 khi mọi phép kiểm đạt.
"""
import json
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import pymupdf

ROOT = Path.cwd()
BUILD = ROOT / "build"
REF_DIR = ROOT.parent / "raw"
REF_OPENER = REF_DIR / "a-level-pure-mathematics-1_chapter-page.pdf"
REF_CONTENT = REF_DIR / "a-level-pure-mathematics-1_contents.pdf"
TOL = 0.3
DPI = 144
PIXEL_THRESHOLD = 48       # chênh lệch kênh lớn nhất để coi là pixel khác
PIXEL_LIMIT = 5.0          # % pixel khác tối đa (M7/IV.1)

failures, notes = [], []
checks = 0


def check(label, got, want, tol=TOL):
    global checks
    checks += 1
    if abs(got - want) > tol:
        failures.append(f"{label}: đo {got:.2f}, chuẩn {want:.2f} (dung sai {tol})")


def expect(label, condition):
    global checks
    checks += 1
    if not condition:
        failures.append(label)


def compile_test(image):
    env = dict(os.environ, TEXINPUTS="./sty//" + os.pathsep,
               LUAINPUTS="./lua//" + os.pathsep)
    source = r"\input{tests/test-m3-opener.tex}"
    if image:
        source = r"\def\apmtestimage{%s}" % image + source
    cmd = ["lualatex", "-interaction=nonstopmode", "-halt-on-error",
           "-output-directory=build", "-jobname=m3-repro", source]
    for _ in range(2):
        run = subprocess.run(cmd, env=env, capture_output=True, timeout=600)
        if run.returncode:
            sys.exit("Biên dịch lỗi; xem build/m3-repro.log")
    return (pymupdf.open(BUILD / "m3-repro.pdf"),
            (BUILD / "m3-repro.log").read_text(encoding="utf-8", errors="replace"))


def extract_reference_image():
    doc = pymupdf.open(REF_OPENER)
    info = max(doc[0].get_image_info(xrefs=True), key=lambda i: i["width"] * i["height"])
    pix = pymupdf.Pixmap(doc, info["xref"])
    if pix.colorspace.n != 3:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    pix.set_dpi(300, 300)
    pix.save(BUILD / "ref-opener-image.png")
    return "build/ref-opener-image.png"


def chars(page):
    for block in page.get_text("rawdict")["blocks"]:
        for line in block.get("lines", []):
            for span in line["spans"]:
                if "Helvetica" in span["font"]:
                    continue
                for c in span["chars"]:
                    yield c, span


def baselines(page, y0, y1, size):
    """Baseline các dòng chữ cỡ `size` trong khoảng y (PDF).

    Với font co giãn ngang (FakeStretch), PyMuPDF báo cỡ lớn hơn đến ~4%,
    nên cho phép size .. size + 0,45.
    """
    ys = sorted(c["origin"][1] for c, s in chars(page)
                if y0 < c["origin"][1] < y1 and -0.2 < s["size"] - size < 0.45
                and c["c"].strip())
    out = []
    for y in ys:
        if not out or y - out[-1] > 1.0:
            out.append(y)
    return out


def line_chars(page, y, x_max=600.0):
    row = [(c["origin"][0], c["c"], s) for c, s in chars(page)
           if abs(c["origin"][1] - y) < 0.4 and c["c"].strip()
           and c["origin"][0] < x_max]
    return sorted(row, key=lambda r: r[0])


def line_ends(page, y):
    """Ba chữ cái cuối của dòng thân: đủ để so vị trí ngắt dòng."""
    text = "".join(c for _, c, s in line_chars(page, y) if s["size"] > 9)
    # NFKC: biến toán Unicode (U+1D465...) và ghép fi/fl về chữ thường.
    text = unicodedata.normalize("NFKC", text)
    return re.sub(r"[^a-z.]", "", text)[-4:]


def fills(page):
    return [(d["rect"], tuple(round(c * 255) for c in d["fill"]),
             d.get("fill_opacity")) for d in page.get_drawings() if d.get("fill")]


def check_opener(doc, spec, ref):
    num = lambda k: spec[k]["number"]
    bleed = num("GEOonebleed")
    page = doc[0]
    top = bleed + num("GEOfivebandtop")
    panel = bleed + num("GEOfivepaneltop")

    # --- baseline theo spec ---
    title = baselines(page, top, panel, num("TYPsizechtitle"))
    expect(f"[A] dải tối có 2 baseline cỡ 30 (thấy {len(title)})", len(title) == 2)
    if len(title) == 2:
        check("[A] baseline 'Chapter 1'", title[0] - top, num("SPCthreefirst"))
        check("[A] baseline tiêu đề", title[1] - title[0], num("SPCthreenext"))
        check("[A] tiêu đề -> đáy dải", panel - title[1], num("SPCthreebottom"))
    head = baselines(page, panel, panel + 30, num("TYPsizelohead"))
    expect("[A] có heading panel", len(head) == 1)
    items = baselines(page, panel + 30, 700, num("TYPsizebody"))
    expect(f"[A] danh sách có 9 dòng (thấy {len(items)})", len(items) == 9)
    if head and items:
        check("[A] đỉnh panel -> heading", head[0] - panel, num("SPCfourhead"))
        check("[A] heading -> mục 1", items[0] - head[0], num("SPCfourfirst"))

    # --- hình ---
    rects = fills(page)
    band = [r for r, c, a in rects if abs(r.y0 - top) < TOL and r.width > 600]
    expect("[A] có dải tối", len(band) == 1)
    if band:
        check("[A] dải tối đáy", band[0].y1, panel)
    veil = [(r, a) for r, c, a in rects if c == (255, 255, 255) and r.width > 600]
    expect("[A] có panel phủ trắng", len(veil) == 1)
    if veil:
        r, alpha = veil[0]
        check("[A] panel đỉnh", r.y0, panel)
        check("[A] alpha panel (COL-05)", alpha, num("COLfivealpha"), 0.03)
        if items:
            check("[A] mục cuối -> đáy panel", r.y1 - items[-1], num("SPCfourbottom"))
        check("[A] panel đáy (GEO-05)", r.y1, bleed + num("GEOfivepanelbottom"))
    size = num("STRthreesize")
    bullets = [r for r, c, a in rects if abs(r.width - size) < 0.1 and abs(r.height - size) < 0.1]
    expect(f"[A] 6 bullet vuông (thấy {len(bullets)})", len(bullets) == 6)
    for r in bullets:
        check("[A] bullet mép trái", r.x0 - bleed,
              num("GEOtwoaxis") + num("STRthreeoffset"))
    expect("[A] opener không có header",
           not [1 for c, s in chars(page) if c["origin"][1] < bleed + num("GEOninehdr")])

    if ref is None:
        return
    # --- so trực tiếp với trang mẫu ---
    rp = ref[0]
    for label, a, b, sz in (("dải tối", top, panel, 30.0), ("heading", panel, panel + 30, 10.5),
                            ("danh sách", panel + 30, 700, 10.0)):
        mine, theirs = baselines(page, a, b, sz), baselines(rp, a, b, sz)
        expect(f"[mẫu] {label}: số dòng {len(mine)} = {len(theirs)}", len(mine) == len(theirs))
        for i, (y, ry) in enumerate(zip(mine, theirs), 1):
            check(f"[mẫu] {label} dòng {i}", y, ry)
    mine = baselines(page, panel + 30, 700, 10.0)
    theirs = baselines(rp, panel + 30, 700, 10.0)
    for i, (y, ry) in enumerate(zip(mine, theirs), 1):
        a, b = line_ends(page, y), line_ends(rp, ry)
        expect(f"[mẫu] ngắt dòng {i}: '{a}' = '{b}'", a == b)
    ref_rects = [r for r, c, a in fills(rp) if r.width > 600]
    expect("[mẫu] dải tối trùng rect mẫu", bool(band) and any(
        max(abs(band[0].y0 - r.y0), abs(band[0].y1 - r.y1)) <= TOL for r in ref_rects))


def pixel_compare(doc, ref, spec):
    """So pixel theo vùng. Mẫu còn watermark 'Review Copy' (không tái tạo, GR-9)."""
    bleed = spec["GEOonebleed"]["number"]
    a = doc[0].get_pixmap(dpi=DPI, colorspace=pymupdf.csRGB)
    b = ref[0].get_pixmap(dpi=DPI, colorspace=pymupdf.csRGB)
    expect("[pixel] cùng kích thước", (a.width, a.height) == (b.width, b.height))
    if (a.width, a.height) != (b.width, b.height):
        return
    k = DPI / 72
    regions = {
        "ảnh phía trên": (0, bleed + spec["GEOfivebandtop"]["number"]),
        "dải tối": (bleed + spec["GEOfivebandtop"]["number"],
                    bleed + spec["GEOfivepaneltop"]["number"]),
        "panel mờ": (bleed + spec["GEOfivepaneltop"]["number"],
                     bleed + spec["GEOfivepanelbottom"]["number"]),
        "ảnh phía dưới": (bleed + spec["GEOfivepanelbottom"]["number"], a.height / k - 25),
    }
    sa, sb, n = a.samples, b.samples, a.n
    diff_img = bytearray(sa)

    def percent(y0, y1, x0=0.0, x1=a.width / k, mark=False):
        bad = total = 0
        for y in range(int(y0 * k) + 1, int(y1 * k) - 1):
            for x in range(int(x0 * k), int(x1 * k)):
                i = y * a.stride + x * n
                total += 1
                if max(abs(sa[i + j] - sb[i + j]) for j in range(3)) > PIXEL_THRESHOLD:
                    bad += 1
                    if mark:
                        diff_img[i:i + 3] = b"\xff\x00\xff"
        return 100 * bad / total

    # Theo vùng: chỉ để chẩn đoán (vùng có chữ chịu khác biệt hình glyph của
    # font thay thế).
    for name, (y0, y1) in regions.items():
        notes.append(f"pixel khác, {name}: {percent(y0, y1, mark=True):.2f}%")
    # Tiêu chí IV.1 của plan: dưới 5% trên MỖI TRANG.
    whole = percent(0, a.height / k - 25)
    notes.append(f"pixel khác, cả trang: {whole:.2f}%")
    expect(f"[pixel] cả trang {whole:.2f}% >= {PIXEL_LIMIT}%", whole < PIXEL_LIMIT)
    # Nền panel không có chữ: kiểm lớp phủ alpha trên ảnh (COL-05, IMG-04).
    y0, y1 = regions["panel mờ"]
    right = bleed + spec["GEOfourR"]["number"] + 16
    blank = percent(y0 + 1, y1 - 1, right, a.width / k)
    notes.append(f"pixel khác, nền panel không chữ: {blank:.2f}%")
    expect(f"[pixel] nền panel {blank:.2f}% >= 1%", blank < 1.0)
    pymupdf.Pixmap(pymupdf.csRGB, a.width, a.height, bytes(diff_img), False).save(
        BUILD / "m3-diff.png")


def check_variants(doc, spec, log, ref_content):
    num = lambda k: spec[k]["number"]
    bleed = num("GEOonebleed")
    pages = {}
    for i, page in enumerate(doc):
        flat = "".join(c["c"] for c, _ in chars(page)).replace(" ", "")
        pages[i] = flat

    def page_with(needle):
        found = [i for i, t in pages.items() if needle.replace(" ", "") in t]
        expect(f"tìm thấy '{needle}'", bool(found))
        return found[0] if found else 0

    def first_y(page, needle, size):
        for y in baselines(page, 55, 790, size):
            text = "".join(c for _, c, _ in line_chars(page, y)).replace("ﬁ", "fi")
            if needle.replace(" ", "") in text:
                return y
        expect(f"tìm thấy dòng '{needle}'", False)
        return 0.0

    # (B) mục và thân
    pb = doc[page_with("You already know")]
    body = num("TYPsizebodyc")
    sec = num("TYPsizesec")
    asc = bleed + num("GEOsevenasc")
    slope = num("GEOsevenslope")
    h1 = first_y(pb, "1.1Solving", sec)
    check("[B] mục ở đỉnh trang (GR-23)", h1, asc + slope * sec, 0.5)
    l1 = first_y(pb, "Youalreadyknow", body)
    l2 = first_y(pb, "quadraticequationsalgebraically", body)
    l3 = first_y(pb, "Thissectionconsolidates", body)
    check("[B] tiêu đề -> thân", l1 - h1, num("SPCsixafter"))
    check("[B] leading thân", l2 - l1, num("LEADbodyc"))
    check("[B] giữa hai đoạn", l3 - l2, num("LEADbodyc") + num("SPCfivegap"))
    h2 = first_y(pb, "1.2Completing", sec)
    m1 = first_y(pb, "Mid-pageheading", body)
    check("[B] tiêu đề giữa trang -> thân", m1 - h2, num("SPCsixafter"))
    sub = first_y(pb, "Anunnumbered", sec)
    check("[B] subsection* -> thân", first_y(pb, "Itusesthesametype", body) - sub,
          num("SPCsixafter"))
    why = first_y(pb, "Whydowestudy", sec)
    rule = [d["rect"] for d in pb.get_drawings()
            if d["rect"].width > 300 and d["rect"].height < 1 and d["rect"].y1 < why]
    expect("[B] thấy rule trước tiêu đề", bool(rule))
    if rule:
        bottom = max(r.y1 for r in rule)
        width = [d.get("width") or 0 for d in pb.get_drawings()
                 if d["rect"].y1 == bottom and d.get("type") == "s"]
        bottom += width[0] / 2 if width else 0
        check("[B] đáy rule -> tiêu đề (26,0)", why - bottom, num("SPCsixbeforerule"))
    if ref_content:
        rp = ref_content[1]
        ry = baselines(rp, 80, 100, sec)
        check("[mẫu] baseline mục đầu trang", h1, ry[0], 0.5)
        ours = line_chars(pb, h1)
        theirs = line_chars(rp, ry[0])
        check("[mẫu] số mục -> chữ đầu tiêu đề",
              next(x for x, c, _ in ours if c == "S") - ours[0][0],
              next(x for x, c, _ in theirs if c == "S") - theirs[0][0], 0.5)

    # Tiêu đề mồ côi phải sang trang cùng thân.
    expect("[B] tiêu đề cuối trang đi cùng thân",
           page_with("must not be orphaned") == page_with("Body after the moved"))

    # (C1) tiêu đề 2 dòng ở trang chẵn
    i = page_with("really must")
    p = doc[i]
    expect("[C1] chương mở ở trang chẵn", (i + 1) % 2 == 0)
    ys = baselines(p, 300, 490, num("TYPsizechtitle"))
    expect(f"[C1] 3 dòng cỡ 30 (thấy {len(ys)})", len(ys) == 3)
    band = [r for r, c, a in fills(p) if c == (0, 23, 34)]
    expect("[C1] có dải tối", len(band) == 1)
    if band:
        check("[C1] dải cao thêm một dòng", band[0].height,
              num("GEOfivepaneltop") - num("GEOfivebandtop") + num("SPCthreenext"))
        check("[C1] đáy dải giữ nguyên", band[0].y1 - bleed, num("GEOfivepaneltop"))
    if ys:
        check("[C1] trục chữ = lề ngoài trái (Q2: A)",
              line_chars(p, ys[0])[0][0] - bleed, num("GEOsixouter"))
    tab = [r for r, c, a in fills(p) if abs(r.height - num("STRtabH")) < TOL and r.width < 40]
    expect("[C1] tab bên trái, y cố định", len(tab) == 1 and tab[0].x0 < 1
           and abs(tab[0].y0 - bleed - num("STRtabY")) < TOL)
    expect("[C1] không header", not baselines(p, 0, bleed + num("GEOninehdr"), num("TYPsizehdr")))
    veil = [r for r, c, a in fills(p) if c == (255, 255, 255) and r.width > 600]
    expect("[C1] panel không dịch",
           bool(veil) and abs(veil[0].y0 - bleed - num("GEOfivepaneltop")) < TOL)

    # (C2) Chapter 10 và mục tiêu 3 dòng
    p = doc[page_with("Integration")]
    flat = pages[page_with("Integration")]
    expect("[C2] nhãn 'Chapter 10' (không đệm số 0)", "Chapter10" in flat and "Chapter010" not in flat)
    items = baselines(p, bleed + num("GEOfivepaneltop") + 30, 700, num("TYPsizebody"))
    expect(f"[C2] 4 dòng mục tiêu (thấy {len(items)})", len(items) == 4)
    hyphen = [y for y in items if line_chars(p, y)[-1][1] in "-‐"]
    expect("[C2] không gạch nối cuối dòng", not hyphen)

    # (C3) chương không mục tiêu: trang opener riêng, thân ở trang sau
    i = page_with("Series")
    expect("[C3] đoạn đầu ở trang sau opener",
           page_with("The first paragraph after") == i + 1)
    expect("[C3] không có panel",
           not [1 for r, c, a in fills(doc[i]) if c == (255, 255, 255) and r.width > 600])

    # Không dòng thân nào kết thúc bằng gạch nối.
    bad = []
    for n, page in enumerate(doc):
        for y in baselines(page, 55, 790, body):
            if line_chars(page, y)[-1][1] in "-‐":
                bad.append((n + 1, round(y, 1)))
    expect(f"[GR-14] dòng kết thúc gạch nối: {bad}", not bad)

    warnings = [l for l in log.splitlines() if "Warning" in l]
    expect(f"[log] không cảnh báo: {warnings}", not warnings)
    expect("[log] không Overfull/Underfull", not re.search(r"^(Over|Under)full", log, re.M))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    spec = json.loads((ROOT / "tests/ref/spec.json").read_text(encoding="utf-8"))["tokens"]
    BUILD.mkdir(exist_ok=True)
    have_ref = REF_OPENER.exists() and REF_CONTENT.exists()
    ref = pymupdf.open(REF_OPENER) if have_ref else None
    ref_content = pymupdf.open(REF_CONTENT) if have_ref else None
    doc, log = compile_test(extract_reference_image() if have_ref else None)

    check_opener(doc, spec, ref)
    check_variants(doc, spec, log, ref_content)
    if have_ref:
        pixel_compare(doc, ref, spec)
    else:
        notes.append("không có raw/: bỏ qua so với mẫu")

    for note in notes:
        print(note)
    for line in failures:
        print("SAI", line)
    print(f"Kết quả: {checks - len(failures)}/{checks} phép kiểm đạt")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""audit.py -- bộ khung kiểm chuẩn (M1..M7) và Definition of Done.

Dùng (từ thư mục bất kỳ):
    python audit.py --fontpath D:/duong/dan/font/
Tự sinh asset, biên dịch fontprobe.tex, test-m1-tokens.tex, test-m2-pages.tex,
test-m3-intro.tex, test-m4-toc.tex,
test-m5-chapter.tex, test-m6-content.tex,
test-m7-*.tex, sample-full.tex
vào tests/out/, rồi so với reference.json.
Cần: lualatex, pdftoppm, pdfplumber, Pillow.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pdfplumber

import audit_chapter
import audit_content
import audit_dod
import audit_end
import audit_layout
import audit_intro
import audit_pages
import audit_toc

TESTS = Path(__file__).resolve().parent
ROOT = TESTS.parent
OUT = TESTS / "out"
REF = json.loads((TESTS / "reference.json").read_text(encoding="utf-8"))
TOL = REF["tolerance"]
results = []  # (nhóm, ok, chi tiết)


def check(group, ok, detail=""):
    results.append((group, bool(ok), detail))


def compile_tex(name, fontpath):
    OUT.mkdir(exist_ok=True)
    env = dict(os.environ, max_print_line="10000",
               TEXINPUTS=str(ROOT) + os.pathsep)
    code = r"\def\igcFontPath{%s}\input{%s}" % (fontpath, name)
    proc = subprocess.run(
        ["lualatex", "-interaction=nonstopmode", "-halt-on-error",
         "-output-directory=out", "-jobname=" + Path(name).stem, code],
        cwd=TESTS, env=env, capture_output=True,
    )
    log_path = OUT / (Path(name).stem + ".log")
    log = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""
    check("compile", proc.returncode == 0, f"{name}: exit {proc.returncode}")
    if proc.returncode != 0:
        print(proc.stdout.decode("utf-8", "replace")[-3000:])
    return log, OUT / (Path(name).stem + ".pdf")


def lines(log, tag):
    return [l.split("|")[1:] for l in log.splitlines() if l.startswith(tag + "|")]


def check_log_health(name, log):
    check("log", not re.search(r"^! ", log, re.M), f"{name}: có lỗi TeX")
    check("log", "Overfull" not in log, f"{name}: có overfull")
    check("log", "Underfull \\vbox" not in log, f"{name}: có Underfull vbox")
    shape = re.findall(r"Font shape `[^']*' (?:undefined|in size)", log)
    check("log", not shape, f"{name}: {len(shape)} cảnh báo Font shape")
    missing = sorted(set(re.findall(r"Missing character: .*", log)))
    check("log", not missing, f"{name}: thiếu glyph: {missing[:5]}")
    for m in re.findall(r"Package igcse Warning: (.*)", log):
        print(f"  [cảnh báo] {name}: {m}")


def check_tokens(log):
    dumped = {k: v for k, v in lines(log, "IGC-TOKEN")}
    check("token", dumped, "không có dòng IGC-TOKEN")
    for key, want in REF["tokens"].items():
        got = dumped.get(key)
        m = re.fullmatch(r"(-?[\d.]+)bp", got or "")
        check("token", m and abs(float(m.group(1)) - want) <= TOL["token"],
              f"{key}: {got} != {want}bp")
    bad = [k for k, v in dumped.items() if not v.endswith("bp")]
    check("token", not bad, f"token không dùng bp: {bad[:5]}")


def check_typ(log):
    got = {r[0]: (float(r[1]), float(r[2])) for r in lines(log, "IGC-TYP")}
    check("typ", set(got) == set(REF["typ_size_lead"]),
          f"lệch tập TYP: {set(got) ^ set(REF['typ_size_lead'])}")
    for tid, (size, lead) in REF["typ_size_lead"].items():
        if tid not in got:
            continue
        gs, gl = got[tid]
        check("typ", abs(gs - size) <= TOL["typ"], f"{tid} cỡ {gs} != {size}")
        if lead is not None:
            check("typ", abs(gl - lead) <= TOL["typ"], f"{tid} leading {gl} != {lead}")


def check_colors(pdf_path):
    if not pdf_path.exists():
        check("color", False, "không có PDF")
        return
    with pdfplumber.open(pdf_path) as pdf:
        page = pdf.pages[0]
        swatches = [r for r in page.rects
                    if abs(r["width"] - 40) < 0.1 and abs(r["height"] - 14) < 0.1]
        swatches.sort(key=lambda r: (round(r["top"]), r["x0"]))
        check("color", len(swatches) == 36, f"đếm được {len(swatches)}/36 ô màu")
        for (name, want), rect in zip(REF["colors_pct"].items(), swatches):
            got = tuple(rect["non_stroking_color"] or ())
            ok = len(got) == 4 and all(
                abs(g - w / 100) <= TOL["cmyk"] for g, w in zip(got, want))
            check("color", ok, f"{name}: PDF {got} != {want}%")


def check_oracle(log):
    rows = lines(log, "IGC-ORACLE")
    check("oracle", len(rows) == 14, f"{len(rows)}/14 chuỗi")
    for tid, text, width, want in rows:
        w = float(width.split("=")[1])
        delta = w - float(want)
        print(f"  oracle {tid:5} {text:32} Width={w:8.2f} mẫu={float(want):7.2f} lệch={delta:+.2f}")
        check("oracle", abs(delta) <= TOL["oracle"], f"{text}: lệch {delta:+.2f}")


def check_fonts(log):
    rows = lines(log, "IGC-FONT")
    check("font", len(rows) == 16, f"{len(rows)}/16 face")
    for face, filename, psname, _version in rows:
        check("font", face == psname, f"{filename}: PostScript '{psname}' != '{face}'")
    for name, state in lines(log, "IGC-GLYPHFONT"):
        print(f"  glyph font {name:18} {state}")


def check_no_hardcode():
    """Kích thước chỉ được viết trong igcse-tokens.sty."""
    names = ["igcsemath.cls"] + sorted(
        p.name for p in ROOT.glob("*.sty") if p.name != "igcse-tokens.sty")
    for name in names:
        for no, line in enumerate((ROOT / name).read_text(encoding="utf-8").splitlines(), 1):
            code = re.split(r"(?<!\\)%", line)[0]
            code = re.sub(r"\b1[012]pt\b", "", code)  # tên class option
            code = re.sub(r"(?<![\d.])(0bp|1in)\b", "", code)  # số 0, gốc in của TeX
            hit = re.search(r"\d\s*(bp|pt|mm|cm|em|in)\b", code)
            check("hardcode", not hit, f"{name}:{no}: {line.strip()}")
    for path in ROOT.glob("*.sty"):
        n = len(path.read_text(encoding="utf-8").splitlines())
        check("size", n <= 350, f"{path.name}: {n} dòng > 350")


def expect_failure(name, fontpath, source, wanted):
    """Tệp phải KHÔNG biên dịch được và log phải nêu đúng lý do."""
    OUT.mkdir(exist_ok=True)
    env = dict(os.environ, max_print_line="10000",
               TEXINPUTS=str(ROOT) + os.pathsep)
    code = r"\def\igcFontPath{%s}\input{%s}" % (fontpath, source)
    proc = subprocess.run(
        ["lualatex", "-interaction=nonstopmode", "-halt-on-error",
         "-output-directory=out", "-jobname=fail-" + name, code],
        cwd=TESTS, env=env, capture_output=True)
    log = (OUT / ("fail-%s.log" % name)).read_text(encoding="utf-8",
                                                   errors="replace")
    # bỏ tiền tố dòng nối "(tên-gói)" của LaTeX rồi gộp khoảng trắng
    flat = re.sub(r"\n\((?:igcse[\w-]*)\)", " ", log)
    flat = re.sub(r"\s+", " ", flat)
    check("expected-fail", proc.returncode != 0, f"{name}: lẽ ra phải lỗi")
    for text in wanted:
        check("expected-fail", text in flat, f"{name}: log thiếu `{text}'")


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--fontpath", required=True)
    args = ap.parse_args()
    fontpath = args.fontpath.replace("\\", "/").rstrip("/") + "/"

    for script in ("assets/gen_header.py", "assets/gen_corner.py",
                   "tests/gen_m3_fixture.py", "tests/gen_m4_fixture.py",
                   "tests/gen_m5_fixture.py", "tests/gen_m6_fixture.py",
                   "tests/gen_m7_fixture.py", "tests/gen_m8_fixture.py", "tests/gen_m9_fixture.py", "tests/gen_m10_fixture.py", "tests/gen_m11_fixture.py",
                   "tests/gen_m12_fixture.py", "tests/gen_m13_fixture.py"):
        proc = subprocess.run([sys.executable, str(ROOT / script)])
        check("assets", proc.returncode == 0, script)
    check_no_hardcode()
    probe_log, probe_pdf = compile_tex("fontprobe.tex", fontpath)
    check_log_health("fontprobe", probe_log)
    check_fonts(probe_log)
    check_oracle(probe_log)

    tok_log, tok_pdf = compile_tex("test-m1-tokens.tex", fontpath)
    check_log_health("test-m1-tokens", tok_log)
    check_tokens(tok_log)
    check_typ(tok_log)
    check_colors(tok_pdf)
    checks = lines(tok_log, "IGC-CHECK")
    check("cycle", len(checks) >= 15, f"{len(checks)} IGC-CHECK")
    for row in checks:
        check("cycle", row[0] == "PASS", " ".join(row))

    page_log, page_pdf = compile_tex("test-m2-pages.tex", fontpath)
    check_log_health("test-m2-pages", page_log)
    if page_pdf.exists():
        audit_pages.audit(REF, page_pdf, OUT, check)

    intro_log, intro_pdf = compile_tex("test-m3-intro.tex", fontpath)
    check_log_health("test-m3-intro", intro_log)
    if intro_pdf.exists():
        audit_intro.audit(REF, intro_pdf, intro_log, check)

    toc_log, toc_pdf = compile_tex("test-m4-toc.tex", fontpath)
    check_log_health("test-m4-toc", toc_log)
    if toc_pdf.exists():
        audit_toc.audit(REF, toc_pdf, toc_log, check)

    ch_log, ch_pdf = compile_tex("test-m5-chapter.tex", fontpath)
    check_log_health("test-m5-chapter", ch_log)
    if ch_pdf.exists():
        audit_chapter.audit(REF, ch_pdf, ch_log, check)

    body_log, body_pdf = compile_tex("test-m6-content.tex", fontpath)
    check_log_health("test-m6-content", body_log)
    if body_pdf.exists():
        audit_content.audit(REF, body_pdf, body_log, check)

    for name, run in (("test-m7-end", audit_end.audit_end),
                      ("test-m7-math", audit_end.audit_math),
                      ("test-m8-pages", audit_end.audit_pages8),
                      ("test-m9-pages", audit_end.audit_pages9),
                      ("test-m10-pages", audit_end.audit_pages10),
                      ("test-m11-pages", audit_end.audit_pages11),
                      ("test-m12-pages", audit_end.audit_pages12),
                      ("test-m13-pages", audit_end.audit_pages13)):
        m7_log, m7_pdf = compile_tex(name + ".tex", fontpath)
        check_log_health(name, m7_log)
        if m7_pdf.exists():
            run(REF, m7_pdf, m7_log, check)

    link_log, link_pdf = compile_tex("test-m7-links.tex", fontpath)
    compile_tex("test-m7-links.tex", fontpath)  # lần hai: nhãn tham chiếu
    check_log_health("test-m7-links", link_log)
    if link_pdf.exists() and body_pdf.exists():
        audit_end.audit_links(link_pdf, check, body_pdf)

    full_log, full_pdf = compile_tex("sample-full.tex", fontpath)
    if full_pdf.exists():
        audit_end.audit_full(REF, full_pdf, full_log, check)

    # M7 / ADR-16: tràn mà không có [split] phải báo lỗi; ADR-15: examtint
    expect_failure("exam-overflow", fontpath, "test-m7-overflow.tex",
                   ["but the white sheet holds one (ADR-16)",
                    "has no effect: ADR-15"])
    # M1 Ca 3: đường dẫn font sai phải dừng và nêu tên tệp
    expect_failure("bad-fontpath", fontpath + "khong-co/", "fontprobe.tex",
                   ["Dax-Regular"])

    # BR-10: oneside không được hỗ trợ
    expect_failure("oneside", fontpath, "test-m1-oneside.tex",
                   ["Option `oneside' is not supported"])

    canon_log, canon_pdf = compile_tex("test-canon.tex", fontpath)
    check_log_health("test-canon", canon_log)
    if canon_pdf.exists():
        audit_dod.audit_canon(REF, canon_pdf, canon_log, check)
    # lớp tự dàn trang mới: không đè nhau, không tràn hộp
    layout_log, layout_pdf = compile_tex("test-layout.tex", fontpath)
    check_log_health("test-layout", layout_log)
    if layout_pdf.exists():
        audit_layout.audit_layout(REF, layout_pdf, layout_log, check)

    audit_dod.check_exceptions(REF, check)
    audit_dod.check_trace(REF, results, check)  # phải chạy SAU CÙNG

    waivers = REF["decisions"]["waivers"]
    print()
    failed = 0
    for group in dict.fromkeys(g for g, _, _ in results):
        rows = [(ok, d) for g, ok, d in results if g == group]
        bad = [d for ok, d in rows if not ok]
        waived = [d for d in bad if d in waivers.get(group, [])]
        real = [d for d in bad if d not in waived]
        failed += len(real)
        state = "FAIL" if real else ("MIỄN" if waived else "OK")
        print(f"{group:13} {len(rows) - len(bad):4}/{len(rows):<4} {state}")
        for d in real[:20]:
            print(f"            - {d}")
        for d in waived:
            print(f"            ~ miễn (người dùng duyệt): {d}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()

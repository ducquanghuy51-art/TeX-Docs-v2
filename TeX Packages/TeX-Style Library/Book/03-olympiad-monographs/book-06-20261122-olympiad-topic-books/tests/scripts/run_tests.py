#!/usr/bin/env python
"""Bộ chạy test vnolympiad.sty (Phase 0.A).

Dùng (từ thư mục gốc dự án):
    python -I tests/run_tests.py                       # pdflatex, so với golden
    python -I tests/run_tests.py --engines pdflatex,xelatex,lualatex
    python -I tests/run_tests.py --only geometry,grid  # lọc theo tên (tiền tố)
    python -I tests/run_tests.py --update-golden       # ghi golden từ kết quả hiện tại

Quy tắc:
  * Mỗi test biên dịch 2-3 lượt (nonstopmode; KHÔNG dùng -halt-on-error để
    lượt 1 có thể có tham chiếu chưa phân giải), chỉ phân tích log lượt cuối.
  * Test THẤT BẠI nếu log lượt cuối khớp một trong các luật ở FAIL_RULES
    (trừ khi được ghi trong tests/known-issues.txt).
  * Test trong tests/expected-red.txt PHẢI thất bại (XFAIL). Nếu lại xanh -> XPASS = lỗi,
    nhắc chuyển nó ra khỏi danh sách sau khi vá.
  * Dòng '%! expect-error: <regex>' trong tệp test: test chỉ đạt khi log khớp regex.
  * Engine khác pdflatex là "không chặn" (--blocking-engines để đổi).
"""
import argparse, concurrent.futures as cf, json, os, re, shutil, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TESTS = ROOT / "tests"
sys.path.insert(0, str(ROOT / "tools"))
import compare  # noqa: E402

# test -> {tên biến thể: giá trị \olopts}
VARIANTS = {
    "options": {
        "default": "",
        "theme-springer": "theme=springer",
        "theme-aops": "theme=aops",
        "theme-classicbw": "theme=classicbw",
        "mode-hintsonly": "mode=hintsonly",
        "mode-problemsonly": "mode=problemsonly",
        "mode-inline": "mode=inline",
        "nopagecolor": "nopagecolor",
        "spaces": "theme = aops, mode = inline",   # v2.0 lỗi (A2) -> expected-red
        "pagecolor-ivory": "pagecolor=true",
    },
    "theorems": {
        "default": "",
        "classicbw": "theme=classicbw",
        "thmbody-upright": "thmbody=upright",
    },
    "proof-claim": {
        "default": "",
        "classicbw": "theme=classicbw",
    },
    "geo-compat": {
        "tikz": "geo=tikz",
        "fastgeo": "geo=fastgeo",
    },
    "geo-class-article": {"tikz": "geo=tikz", "fastgeo": "geo=fastgeo"},
    "geo-class-report": {"tikz": "geo=tikz", "fastgeo": "geo=fastgeo"},
    "geo-class-book": {"tikz": "geo=tikz", "fastgeo": "geo=fastgeo"},
    "geo-theme": {
        "egmo": "geo=fastgeo",
        "springer": "geo=fastgeo,theme=springer",
        "aops": "geo=fastgeo,theme=aops",
        "classicbw": "geo=fastgeo,theme=classicbw",
    }
}

# Luật thất bại trên log lượt cuối: (tên, regex)
FAIL_RULES = [
    ("tex-error", re.compile(r"^! .*", re.M)),
    ("multiply-defined", re.compile(r"multiply[- ]defined", re.I)),
    ("pdf-string-token", re.compile(r"Token not allowed in a PDF string")),
    ("undefined-cs", re.compile(r"Undefined control sequence")),
    ("font-shape", re.compile(r"Font shape .* not available")),
    ("vnolympiad-warning", re.compile(r"Package vnolympiad Warning.*", re.I)),
    ("runaway", re.compile(r"Runaway|Emergency stop")),
    ("hyperref-dest", re.compile(r"destination with the same identifier")),
]
OVERFULL = re.compile(r"Overfull \\hbox \(([\d.]+)pt too wide\)")
OVERFULL_LIMIT = 1.0
# Cảnh báo "ồn" hợp lệ của lượt cuối được bỏ qua
IGNORE = [re.compile(p) for p in [r"Label\(s\) may have changed", r"rerunfilecheck"]]


def read_lines(path):
    out = []
    if path.exists():
        for ln in path.read_text(encoding="utf-8").splitlines():
            ln = ln.split("#", 1)[0].strip()
            if ln:
                out.append(ln)
    return out


def discover():
    tests = []
    for f in sorted((TESTS / "testfiles").glob("*.tex")):
        name = f.stem
        vs = VARIANTS.get(name)
        if vs:
            for vn, opt in vs.items():
                tests.append((f"{name}@{vn}", f, opt))
        else:
            tests.append((name, f, None))
    return tests


def expect_error_regex(f):
    for ln in f.read_text(encoding="utf-8").splitlines()[:15]:
        m = re.match(r"%!\s*expect-(?:error|warning):\s*(.+)", ln)
        if m:
            return re.compile(m.group(1).strip())
    return None


FASTGEO_DIR = os.environ.get("FASTGEO_DIR", "").strip()


def has_flag(f, flag):
    """Dòng '%! <flag>' trong 15 dòng đầu của tệp test (ví dụ '%! no-fastgeo')."""
    for ln in f.read_text(encoding="utf-8").splitlines()[:15]:
        if re.match(r"%!\s*" + re.escape(flag) + r"\b", ln):
            return True
    return False


def fastgeo_version():
    """Phiên bản fastgeo trong FASTGEO_DIR (đọc dòng \\ProvidesExplPackage), hoặc None."""
    if not FASTGEO_DIR:
        return None
    p = Path(FASTGEO_DIR) / "fastgeo.sty"
    if not p.exists():
        return None
    m = re.search(r"\\ProvidesExplPackage\s*\{fastgeo\}\s*\{([^}]*)\}\s*\{([^}]*)\}", p.read_text(encoding="utf-8", errors="replace")[:600])
    return f"{m.group(2)} ({m.group(1)})" if m else "?"


def run_engine(engine, tex, opt, outdir, with_fg=True):
    outdir.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    sep = os.pathsep
    dirs = [ROOT, TESTS / "common", TESTS / "testfiles"]
    if with_fg and FASTGEO_DIR:
        dirs.append(FASTGEO_DIR)        # thư mục GỐC của fastgeo, không đệ quy (kho có bản cũ trong tests/)
    env["TEXINPUTS"] = sep.join(str(p).replace("\\", "/") for p in dirs) + sep
    env["SOURCE_DATE_EPOCH"] = "1700000000"      # PDF tái lập được
    env["FORCE_SOURCE_DATE"] = "1"
    pre = "" if opt is None else "\\def\\olopts{%s}" % opt
    arg = pre + "\\input{%s}" % tex.name
    log = ""
    for p in range(1, 4):
        cmd = [engine, "-interaction=nonstopmode", "-jobname=main",
               f"-output-directory={outdir}", arg]
        try:
            subprocess.run(cmd, cwd=outdir, env=env, capture_output=True, timeout=300)
        except subprocess.TimeoutExpired:
            return "TIMEOUT"
        lp = outdir / "main.log"
        log = lp.read_text(encoding="utf-8", errors="replace") if lp.exists() else ""
        if p >= 2 and not re.search(r"Rerun to get|may have changed|Please \(re\)run", log):
            break
    return log


def analyse(log):
    findings = []
    for name, rx in FAIL_RULES:
        for m in rx.finditer(log):
            txt = m.group(0).strip()
            if any(i.search(txt) for i in IGNORE):
                continue
            findings.append(f"{name}: {txt[:140]}")
    for m in OVERFULL.finditer(log):
        if float(m.group(1)) > OVERFULL_LIMIT:
            findings.append(f"overfull-hbox: {m.group(0)}")
    # loại trùng, giữ thứ tự
    seen, out = set(), []
    for f in findings:
        if f not in seen:
            seen.add(f); out.append(f)
    return out


def render(outdir):
    pdf = outdir / "main.pdf"
    pages = outdir / "pages"
    if pages.exists():
        shutil.rmtree(pages)
    pages.mkdir()
    if not pdf.exists():
        return 0
    subprocess.run(["pdftoppm", "-r", "50", "-png", str(pdf), str(pages / "page")],
                   capture_output=True)
    # chuẩn hoá tên page-N.png (pdftoppm có thể đệm số 0)
    for p in sorted(pages.glob("page-*.png")):
        n = int(p.stem.split("-")[1])
        p.rename(pages / f"page-{n}.png")
    return len(list(pages.glob("page-*.png")))


def one(job, args, known, red):
    tid, tex, opt, engine = job
    outdir = TESTS / "build" / engine / tid.replace("@", "__")
    if outdir.exists():
        shutil.rmtree(outdir)
    t0 = time.time()
    res = {"id": tid, "engine": engine, "findings": [], "status": "", "msg": "", "pages": 0}
    no_fg = has_flag(tex, "no-fastgeo")
    if tid.startswith("geo-") and not no_fg and not FASTGEO_DIR:
        res.update(status="SKIP", msg="thiếu biến môi trường FASTGEO_DIR")
        return res
    log = run_engine(engine, tex, opt, outdir, with_fg=not no_fg)
    if log == "TIMEOUT":
        res.update(status="FAIL", msg="quá thời gian 300 s")
        return res
    findings = analyse(log)
    exp = expect_error_regex(tex)
    if exp is not None:
        # test chờ lỗi: chỉ đạt khi log khớp
        if exp.search(log):
            findings = [f for f in findings
                        if not f.startswith(("tex-error", "vnolympiad-warning"))]
        else:
            findings.append(f"expect-error/warning không xuất hiện trong log: /{exp.pattern}/")
    kept = []
    for f in findings:
        if any(re.search(rx, f) for (tid_k, eng_k, rx) in known
               if tid_k in ("*", tid) and eng_k in ("*", engine)):
            continue
        kept.append(f)
    res["findings"] = kept
    res["pages"] = render(outdir)
    if res["pages"] == 0 and not kept:
        kept.append("không có PDF")
        res["findings"] = kept
    gold = TESTS / "golden" / engine / tid.replace("@", "__")
    if args.update_golden and not kept and res["pages"]:
        if gold.exists():
            shutil.rmtree(gold)
        shutil.copytree(outdir / "pages", gold)
        (gold / "summary.json").write_text(json.dumps(
            {"pages": res["pages"], "known": True}, indent=1), encoding="utf-8")
        res["msg"] = "đã ghi golden"
    elif gold.exists() and res["pages"] and not kept:
        ok, msg = compare.compare_dirs(outdir / "pages", gold, args.threshold)
        res["msg"] = msg
        if not ok:
            kept.append("golden: " + msg)
    elif not kept:
        res["msg"] = "chưa có golden"
    failed = bool(kept)
    in_red = tid in red or f"{tid}:{engine}" in red
    if in_red and failed:
        res["status"] = "XFAIL"
    elif in_red and not failed:
        res["status"] = "XPASS"
        res["msg"] = "test expected-red đã xanh: chuyển ra khỏi tests/expected-red.txt"
    else:
        res["status"] = "FAIL" if failed else "PASS"
    res["secs"] = round(time.time() - t0, 1)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--engines", default="pdflatex")
    ap.add_argument("--blocking-engines", default="pdflatex")
    ap.add_argument("--only", default="")
    ap.add_argument("--update-golden", action="store_true")
    ap.add_argument("--threshold", type=float, default=0.002)
    ap.add_argument("--pair-threshold", type=float, default=0.004,
                    help="ngưỡng khác biệt ảnh giữa geo=tikz và geo=fastgeo cho geo-compat")
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()

    engines = [e for e in args.engines.split(",") if e]
    blocking = set(args.blocking_engines.split(","))
    only = [o for o in args.only.split(",") if o]
    known = []
    for ln in read_lines(TESTS / "known-issues.txt"):
        parts = [p.strip() for p in ln.split("|", 2)]
        if len(parts) == 3:
            known.append(tuple(parts))
    red = set(read_lines(TESTS / "expected-red.txt"))

    jobs = [(tid, tex, opt, e) for (tid, tex, opt) in discover() for e in engines
            if not only or any(tid.startswith(o) for o in only)]
    print(f"Chạy {len(jobs)} biên dịch ({', '.join(engines)}) ...", flush=True)
    results = []
    with cf.ThreadPoolExecutor(args.jobs) as ex:
        futs = [ex.submit(one, j, args, known, red) for j in jobs]
        for f in cf.as_completed(futs):
            r = f.result()
            results.append(r)
            print(f"  [{r['status']:5}] {r['engine']:9} {r['id']}", flush=True)
    results.sort(key=lambda r: (r["engine"], r["id"]))

    bad = 0
    print("\n=== BÁO CÁO ===")
    for r in results:
        mark = r["status"]
        blocking_eng = r["engine"] in blocking
        if mark in ("FAIL", "XPASS") and not blocking_eng:
            mark += "(không chặn)"
        elif mark in ("FAIL", "XPASS"):
            bad += 1
        line = f"{mark:6} {r['engine']:9} {r['id']:34} {r['pages']:>2} trang  {r['msg']}"
        print(line)
        if args.verbose or r["status"] in ("FAIL", "XFAIL"):
            for f in r["findings"][:6]:
                print("         -", f)
    counts = {}
    for r in results:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    # --- so song song hai backend: cùng mã nguồn geo-compat@tikz và geo-compat@fastgeo (kế hoạch 2.14)
    if FASTGEO_DIR:
        for e in engines:
            da = TESTS / "build" / e / "geo-compat__tikz" / "pages"
            db = TESTS / "build" / e / "geo-compat__fastgeo" / "pages"
            if not (da.exists() and db.exists()):
                continue
            pa, pb = compare.page_files(da), compare.page_files(db)
            if len(pa) != len(pb) or not pa:
                print(f"FAIL  geo-compat so song song ({e}): số trang khác {len(pa)} / {len(pb)}")
                if e in blocking:
                    bad += 1
                continue
            worst = max(compare.diff_ratio(x, y) for x, y in zip(pa, pb))
            ok = worst <= args.pair_threshold
            print(("PASS  " if ok else "FAIL  ") + f"geo-compat so song song tikz/fastgeo ({e}): khác biệt lớn nhất {worst:.4%} (ngưỡng {args.pair_threshold:.2%})")
            if not ok and e in blocking:
                bad += 1
    # --- kiểm hợp đồng front end của fastgeo (nếu có FASTGEO_DIR)
    if FASTGEO_DIR:
        print(f"\nfastgeo: {fastgeo_version()}  (FASTGEO_DIR={FASTGEO_DIR})")
        lint = Path(FASTGEO_DIR) / "qa" / "lint_frontend.py"
        if lint.exists():
            r = subprocess.run([sys.executable, "-I", str(lint), str(ROOT / "vnolympiad-geo.sty")],
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            ok = r.returncode == 0 and "0 private name" in r.stdout
            print(("PASS  " if ok else "FAIL  ") + "geo-lint (lint_frontend.py vnolympiad-geo.sty): " + (r.stdout.strip().splitlines() or ["?"])[-1])
            if not ok:
                bad += 1
                counts["FAIL"] = counts.get("FAIL", 0) + 1
        else:
            print("SKIP  geo-lint: không thấy qa/lint_frontend.py")
    print("\nTổng:", counts, "| lỗi chặn:", bad)
    (TESTS / "build").mkdir(exist_ok=True)
    (TESTS / "build" / "report.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

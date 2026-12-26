#!/usr/bin/env python3
"""calcet regression runner.

  python tests/regress/run.py                     build on both engines, run all checks
  python tests/regress/run.py --no-build          re-run the checks on the last build
  python tests/regress/run.py --update-env        record the environment fingerprint (deliberate act)
  python tests/regress/run.py --update-expected   record current outcomes as expected (deliberate act)
  python tests/regress/run.py snapshot NAME       render the last build at 150 dpi + extract text
  python tests/regress/run.py diff OLD NEW        list pages whose pixels or characters changed

Exit codes: 0 outcomes equal expected.json | 1 regression, unexpected pass or unmeasurable check
            2 environment differs from env.json | 3 usage / infrastructure error
"""
import argparse
import collections
import json
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
TESTS = ROOT / "tests"
BUILD = TESTS / "_build"
SNAPSHOTS = TESTS / "_snapshots"
sys.path.insert(0, str(HERE))

import pdflib  # noqa: E402
from checks import CHECKS  # noqa: E402

ENGINES = {"lua": "lualatex", "xe": "xelatex"}
MAX_PASSES = 6
NEGATIVE = {"t1-neg"}
# these are meant to compile only once their defect is fixed (each has its own check)
DEFECT_PROBES = {"p01_subsec_opt", "p03_defmath", "p37_focus_outside", "p42_exfigure_early"}


def test_files():
    main = sorted(p for p in TESTS.glob("t*.tex") if p.stem != "t4-data")
    return {"main": main, "probes": sorted((TESTS / "probes").glob("*.tex")),
            "hardcases": sorted((TESTS / "hardcases").glob("*.tex"))}


def sources():
    return sorted(ROOT.glob("calcet*.sty")) + [ROOT / "calcet.cls"]


def compile_document(program, folder, name):
    """Run the engine until .aux/.toc are stable.  latexmk is not used: parallel LuaLaTeX jobs rewrite the
    machine-wide luaotfload lookup cache, latexmk takes that for a changed input and gives up after 5 runs."""
    state = None
    for _ in range(MAX_PASSES):
        try:
            r = subprocess.run([program, "-interaction=nonstopmode", "-halt-on-error", "-file-line-error",
                                name + ".tex"], cwd=folder, capture_output=True, timeout=600)
        except subprocess.TimeoutExpired:
            r = None
        if r is None or r.returncode != 0:
            (folder / (name + ".pdf")).unlink(missing_ok=True)
            return "timeout" if r is None else r.returncode
        now = tuple((folder / (name + ext)).read_bytes() if (folder / (name + ext)).is_file() else b""
                    for ext in (".aux", ".toc"))
        log = (folder / (name + ".log")).read_text(encoding="utf-8", errors="replace")
        if now == state and "Rerun to get" not in log:
            return 0
        state = now
    return "unstable"


def build_engine(engine, jobs):
    out = BUILD / engine
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    groups = test_files()
    for f in sources() + groups["main"] + groups["probes"] + groups["hardcases"] + [TESTS / "t4-data.tex"]:
        shutil.copy(f, out / f.name)
    names = [f.stem for g in ("main", "probes", "hardcases") for f in groups[g]]

    def one(name):
        return name, compile_document(ENGINES[engine], out, name)

    one(names[0])  # warm the font caches before going parallel
    with ThreadPoolExecutor(jobs) as pool:
        results = dict(pool.map(one, names[1:]))
    results[names[0]] = one(names[0])[1]
    (out / "_exit_codes.json").write_text(json.dumps(results, indent=1, sort_keys=True), encoding="utf-8")
    return results


class Context:
    def __init__(self, engine, gold):
        self.root, self.build, self.gold = ROOT, BUILD / engine, gold
        self.tol = gold["tolerance"]
        codes = self.build / "_exit_codes.json"
        if not codes.is_file():
            raise SystemExit(f"no build for {engine}; run without --no-build")
        self.codes = json.loads(codes.read_text(encoding="utf-8"))
        groups = test_files()
        self.main_tests = [f.stem for f in groups["main"] if f.stem not in NEGATIVE]
        self.hardcases = [f.stem for f in groups["hardcases"]]
        self.all_tests = [f.stem for g in groups.values() for f in g]
        self._docs = {}

    def doc(self, name):
        if name not in self._docs:
            self._docs[name] = pdflib.Doc(self.build, name)
        return self._docs[name]

    def compiled(self, name):
        if name not in self.codes:
            raise pdflib.Missing(f"{name} was not part of the build")
        return self.codes[name] == 0

    def sources(self):
        return sources()

    def hardcode_count(self):
        """lines with a literal length outside calcet-tokens.sty and the declared places (tests/check_hardcode.py)"""
        sys.path.insert(0, str(TESTS))
        import check_hardcode
        return len(check_hardcode.scan(ROOT))

    def token(self, key):
        """value of an ACTIVE (not commented out) \\calcetset in the tokens file, else None"""
        for line in (ROOT / "calcet-tokens.sty").read_text(encoding="utf-8").splitlines():
            code = re.sub(r"(?<!\\)%.*", "", line)
            m = re.search(r"\\calcetset\{" + re.escape(key) + r"\}\{([^{}]*)\}", code)
            if m:
                return m.group(1)
        return None

    def close(self):
        for d in self._docs.values():
            d.close()


def fingerprint(engine):
    exe = "lualatex" if engine == "lua" else "xelatex"
    version = subprocess.run([exe, "--version"], capture_output=True, text=True).stdout.splitlines()[0]
    fonts = set()
    for pdf in sorted((BUILD / engine).glob("*.pdf")):
        fonts |= set(pdflib.pdf_fonts(str(pdf)))
    return {"engine": version, "fonts": sorted(fonts)}


def env_problems(engines, allow_new_fonts):
    path = HERE / "env.json"
    if not path.is_file():
        return ["env.json missing: run --update-env once on the reference machine"]
    ref = json.loads(path.read_text(encoding="utf-8"))
    out = []
    for e in engines:
        now = fingerprint(e)
        if now["engine"] != ref[e]["engine"]:
            out.append(f"{e}: engine '{now['engine']}' != '{ref[e]['engine']}'")
        new = sorted(set(now["fonts"]) - set(ref[e]["fonts"]))
        if new and not allow_new_fonts:
            out.append(f"{e}: fonts not in env.json: {new}")
    return out


def run_checks(engine, gold):
    ctx = Context(engine, gold)
    results = {}
    for cid, bug, fn in CHECKS:
        try:
            ok, detail = fn(ctx)
            status = "PASS" if ok else "FAIL"
        except pdflib.Missing as exc:
            status, detail = "ERROR", str(exc)
        except Exception as exc:  # a broken check must never look like an expected failure
            status, detail = "ERROR", f"{type(exc).__name__}: {exc}"
        results[cid] = {"status": status, "detail": detail, "bug": bug}
    ctx.close()
    return results


def cmd_check(args):
    gold = json.loads(Path(args.golden).read_text(encoding="utf-8"))
    engines = args.engines.split(",")
    if not args.no_build:
        for e in engines:
            print(f"building [{e}] ...", flush=True)
            codes = build_engine(e, args.jobs)
            odd = sorted(n for n, c in codes.items() if c != 0 and n not in NEGATIVE | DEFECT_PROBES)
            print(f"  {sum(c == 0 for c in codes.values())}/{len(codes)} compiled; unplanned failures: {odd}")
    if args.update_env:
        data = {e: fingerprint(e) for e in ENGINES if (BUILD / e).is_dir()}
        (HERE / "env.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print("env.json written")
    problems = env_problems(engines, args.allow_new_fonts)
    if problems:
        print("ENVIRONMENT MISMATCH:\n  " + "\n  ".join(problems))
        return 2
    results = {e: run_checks(e, gold) for e in engines}
    (BUILD / "results.json").write_text(json.dumps(results, indent=1, ensure_ascii=False, sort_keys=True),
                                        encoding="utf-8")
    expected_path = Path(args.expected)
    if args.update_expected:
        errors = [(e, c) for e in engines for c, r in results[e].items() if r["status"] == "ERROR"]
        if errors:
            for e, c in errors:
                print(f"ERROR [{e}] {c}: {results[e][c]['detail']}")
            print("expected.json NOT written: unmeasurable checks cannot be expected")
            return 1
        data = {e: {c: ("PASS" if r["status"] == "PASS" else "XFAIL") for c, r in results[e].items()}
                for e in engines}
        expected_path.write_text(json.dumps(data, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        print("expected.json written")
    expected = json.loads(expected_path.read_text(encoding="utf-8"))
    bad = 0
    for e in engines:
        tally = collections.Counter()
        for cid, r in results[e].items():
            want = expected[e].get(cid)
            if want is None:
                verdict = "UNREGISTERED"
            elif r["status"] == "ERROR":
                verdict = "ERROR"
            elif r["status"] == "PASS":
                verdict = "PASS" if want == "PASS" else "XPASS"
            else:
                verdict = "XFAIL" if want == "XFAIL" else "REGRESSION"
            tally[verdict] += 1
            if verdict not in ("PASS", "XFAIL"):
                bad += 1
            if args.verbose or verdict not in ("PASS", "XFAIL"):
                print(f"  [{e}] {verdict:12s} {cid:32s} {r['detail']}")
        for cid in set(expected[e]) - set(results[e]):
            print(f"  [{e}] VANISHED     {cid}")
            bad += 1
        print(f"[{e}] " + ", ".join(f"{k}={v}" for k, v in sorted(tally.items())))
    print("RESULT:", "OK (matches expected)" if not bad else f"NOT OK ({bad})")
    return 0 if not bad else 1


def cmd_snapshot(args):
    import pdfplumber
    target = SNAPSHOTS / args.name
    if target.exists():
        print(f"{target} exists; choose another name")
        return 3
    for e in ENGINES:
        for pdf in sorted((BUILD / e).glob("*.pdf")):
            out = target / e / pdf.stem
            out.mkdir(parents=True)
            subprocess.run(["pdftoppm", "-r", "150", "-png", str(pdf), str(out / "page")], check=True)
            with pdfplumber.open(pdf) as doc:
                text = ["".join(sorted(c["text"] for c in p.chars if c["text"].strip())) for p in doc.pages]
            (out / "chars.json").write_text(json.dumps(text, ensure_ascii=False), encoding="utf-8")
    print(f"snapshot written: {target}")
    return 0


def cmd_diff(args):
    from PIL import Image, ImageChops
    old, new = SNAPSHOTS / args.old, SNAPSHOTS / args.new
    changed = 0
    keys = sorted({p.parent.relative_to(old) for p in old.rglob("chars.json")} |
                  {p.parent.relative_to(new) for p in new.rglob("chars.json")})
    for key in keys:
        a, b = old / key, new / key
        if not a.exists() or not b.exists():
            print(f"{key}: only in {'old' if a.exists() else 'new'}")
            changed += 1
            continue
        pa, pb = sorted(a.glob("*.png")), sorted(b.glob("*.png"))
        pages = []
        if len(pa) != len(pb):
            pages.append(f"page count {len(pa)} -> {len(pb)}")
        for i, (x, y) in enumerate(zip(pa, pb), 1):
            ia, ib = Image.open(x).convert("RGB"), Image.open(y).convert("RGB")
            if ia.size != ib.size or ImageChops.difference(ia, ib).getbbox():
                pages.append(f"p{i}")
        ca = collections.Counter("".join(json.loads((a / "chars.json").read_text(encoding="utf-8"))))
        cb = collections.Counter("".join(json.loads((b / "chars.json").read_text(encoding="utf-8"))))
        lost, gained = ca - cb, cb - ca
        if pages or lost or gained:
            changed += 1
            print(f"{key}: {', '.join(pages) or 'same pixels'}; chars lost={sum(lost.values())} "
                  f"gained={sum(gained.values())}")
    print(f"{changed} document(s) changed")
    return 0 if not changed else 1


def main():
    if len(sys.argv) > 1 and sys.argv[1] in ("snapshot", "diff"):
        p = argparse.ArgumentParser()
        p.add_argument("cmd")
        if sys.argv[1] == "snapshot":
            p.add_argument("name")
            return cmd_snapshot(p.parse_args())
        p.add_argument("old")
        p.add_argument("new")
        return cmd_diff(p.parse_args())
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--engines", default="lua,xe")
    p.add_argument("--jobs", type=int, default=6)
    p.add_argument("--no-build", action="store_true")
    p.add_argument("--verbose", "-v", action="store_true")
    p.add_argument("--golden", default=str(HERE / "golden.json"))
    p.add_argument("--expected", default=str(HERE / "expected.json"))
    p.add_argument("--update-env", action="store_true")
    p.add_argument("--update-expected", action="store_true")
    p.add_argument("--allow-new-fonts", action="store_true",
                   help="for a batch that intentionally changes fonts; still fails on engine mismatch")
    return cmd_check(p.parse_args())


if __name__ == "__main__":
    sys.exit(main())

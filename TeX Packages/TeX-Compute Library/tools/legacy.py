#!/usr/bin/env python3
"""So gói mới với gói cũ từ hồ sơ <Gói>/oracle/legacy.py (Phụ lục C7, luật T8).

    python tools/legacy.py <Gói> [hạng-mục] [--time]
"""
import argparse
import importlib.util
import os
import random
import re
import statistics
import sys
import tempfile
import time
from pathlib import Path

import oracle
from texrun import LIBRARY, compile_tex, load_package, tex_env

OLD_ROOT = LIBRARY.parent / "TeX-Compute Packages"
TIME_RUNS = 3


def load_profile(pkg_root):
    """Đọc hồ sơ <Gói>/oracle/legacy.py."""
    path = Path(pkg_root) / "oracle" / "legacy.py"
    if not path.is_file():
        raise FileNotFoundError(f"không có hồ sơ {path}")
    spec = importlib.util.spec_from_file_location(f"tc_legacy_{Path(pkg_root).name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def parse_legacy_log(log):
    """Đọc các dòng LEGACY c<i>.<trường> = <giá trị>."""
    found = {}
    for key, val in re.findall(r"^LEGACY (c\d+\.[a-z0-9-]+) = (.*)$", log, re.M):
        found[key] = val.strip()
    return found


def compare_results(category, cases, old_map, new_map, profile):
    """So normalize(field, cũ) với giá trị mới; trả (errors, explained)."""
    known = getattr(profile, "KNOWN", {})
    normalize = getattr(profile, "normalize", lambda _f, t: t.strip())
    errors = []
    explained = []
    for i, (_old_tex, _inputs, fields) in enumerate(cases):
        case_key = f"{category}:{i}"
        for field in fields:
            ref = f"c{i}.{field}"
            raw_old = old_map.get(ref)
            new_val = new_map.get(ref)
            old_norm = normalize(field, raw_old) if raw_old is not None else None
            if old_norm != new_val:
                if case_key in known:
                    explained.append(
                        f"đã giải thích {case_key}.{field}: cũ={old_norm!r} mới={new_val!r} ({known[case_key]})"
                    )
                else:
                    errors.append(
                        f"[T8] {category}:{i}.{field}: cũ={old_norm!r} khác mới={new_val!r}"
                    )
    return errors, explained


def _build_old_tex(profile, cases):
    body = "\n".join(old_tex for old_tex, _inp, _fields in cases)
    return (
        "\\documentclass{article}\n"
        + profile.OLD_PREAMBLE
        + "\n\\begin{document}\n"
        + body
        + "\nx\n\\end{document}\n"
    )


def _find_object_module(pkg_root, category):
    path = Path(pkg_root) / "oracle" / f"{category}.py"
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location(f"tc_leg_obj_{category}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _build_new_tex(manifest, obj_mod, cases):
    name = manifest["name"]
    prefix = manifest["prefix"]
    obj = obj_mod.OBJECT
    lines = [
        "\\documentclass{article}",
        f"\\usepackage{{{name}}}",
        f"\\{prefix}Setup{{on-error = silent}}",
        "\\begin{document}",
    ]
    for i, (_old_tex, inputs, fields) in enumerate(cases):
        key_str = obj_mod.keys(inputs)
        if hasattr(obj_mod, "setup"):
            lines.extend(obj_mod.setup(f"c{i}", inputs))
        lines.append(f"\\{prefix}Solve{obj}{{id = c{i}, {key_str}}}")
        lines.append(r"\ExplSyntaxOn")
        for field in fields:
            lines.append(f"\\iow_log:e {{ ORACLE~c{i}.{field}~=~\\{prefix}Val{{c{i}.{field}}} }}")
        lines.append(r"\ExplSyntaxOff")
    lines += ["x", "\\end{document}", ""]
    return "\n".join(lines)


def _measure(source, env, runs=TIME_RUNS):
    samples = []
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        for _ in range(runs):
            start = time.perf_counter()
            compile_tex(work, source, env, engine="pdflatex")
            samples.append(time.perf_counter() - start)
    return statistics.median(samples)


def check_package(pkg_root, categories=None, time_mode=False):
    """Chạy so gói cũ cho một gói; trả (errors, explained, timings)."""
    pkg_root = Path(pkg_root).resolve()
    profile = load_profile(pkg_root)
    manifest = load_package(pkg_root)
    name = manifest["name"]
    old_dir = OLD_ROOT / profile.OLD_DIR
    if not old_dir.is_dir():
        return [], [f"[T8] bỏ qua {pkg_root.name}: không có gói cũ tại {old_dir}"], {}
    old_env = tex_env(
        max_print_line="10000",
        TEXINPUTS=os.pathsep.join([".", f"{(old_dir / 'src').as_posix()}//", f"{(old_dir / 'drivers').as_posix()}//", ""]),
    )
    unpacked = (pkg_root / "build" / "unpacked").as_posix()
    core = (LIBRARY / "core" / "build" / "unpacked").as_posix()
    new_env = tex_env(max_print_line="10000", TEXINPUTS=os.pathsep.join([".", unpacked, core, ""]))

    selected = categories or list(profile.CATEGORIES.keys())
    all_errors = []
    all_explained = []
    timings = {}

    for category in selected:
        gen, count = profile.CATEGORIES[category]
        rng = random.Random(getattr(profile, "SEED", oracle.SEED))
        cases = [gen(rng, i) for i in range(count)]
        obj_mod = _find_object_module(pkg_root, category)
        if obj_mod is None:
            all_errors.append(f"[T8] {pkg_root.name}/{category}: thiếu oracle/{category}.py")
            continue
        old_src = _build_old_tex(profile, cases)
        new_src = _build_new_tex(manifest, obj_mod, cases)
        with tempfile.TemporaryDirectory() as tmp:
            old_log = compile_tex(Path(tmp), old_src, old_env, engine="pdflatex")
        with tempfile.TemporaryDirectory() as tmp:
            new_log = compile_tex(Path(tmp), new_src, new_env, engine="pdflatex")
        old_map = parse_legacy_log(old_log)
        new_map = dict(re.findall(r"^ORACLE (c\d+\.[a-z0-9-]+) = (.*)$", new_log, re.M))
        new_map = {k: v.strip() for k, v in new_map.items()}
        errs, expl = compare_results(category, cases, old_map, new_map, profile)
        all_errors.extend(errs)
        all_explained.extend(expl)
        if time_mode:
            t_old = _measure(old_src, old_env)
            t_new = _measure(new_src, new_env)
            ratio = round(t_old / max(t_new, 1e-6), 2)
            timings[category] = (round(t_old, 3), round(t_new, 3), ratio)
    return all_errors, all_explained, timings


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("package", help="tên thư mục gói")
    parser.add_argument("category", nargs="?", help="một hạng mục cụ thể")
    parser.add_argument("--time", action="store_true", help="đo tốc độ G3 (trung vị 3 lượt)")
    args = parser.parse_args()

    root = Path(args.package) if Path(args.package).is_dir() else LIBRARY / args.package
    if not root.is_dir():
        sys.exit(f"không có gói `{args.package}`")
    cats = [args.category] if args.category else None
    errors, explained, timings = check_package(root, categories=cats, time_mode=args.time)
    for line in explained:
        print(line)
    for cat, (t_old, t_new, ratio) in timings.items():
        print(f"G3 {cat}: cũ={t_old}s mới={t_new}s tỉ lệ={ratio}x")
    if errors:
        for line in errors[:20]:
            print(line)
        print(f"Tổng sai khác chưa giải thích: {len(errors)}")
        sys.exit(1)
    print("legacy đạt")


if __name__ == "__main__":
    main()

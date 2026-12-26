#!/usr/bin/env python3
"""Physical performance benchmark runner (G2, G3, G4 / T9) for tsbook v2.

    python3 tools/tsbench.py check [--baseline bench/baseline.json] [--runs 5]
    python3 tools/tsbench.py update [--baseline bench/baseline.json] [--runs 5]
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tsrun  # noqa: E402

LIMITS_COLD = {
    "load": 0.25,       # G2 cold <= 0.25s
    "book-100p": 1.50,  # G3 cold <= 1.50s
    "live-block": 0.05, # G4 <= 50ms
}
LIMITS_FMT = {
    "load": 0.06,       # G2 fmt <= 0.06s
    "book-100p": 0.50,  # G3 fmt <= 0.50s
    "live-block": 0.05, # G4 <= 50ms
}
REGRESSION_RATIO = 1.10
REGRESSION_ABS = 0.05


def check_thresholds(
    measured: dict[str, float],
    limits: dict[str, float] = LIMITS_COLD,
    baseline: dict[str, float] | None = None,
) -> list[str]:
    """Check absolute G2-G4 limits and optional regression against baseline."""
    errors: list[str] = []
    for name, sec in sorted(measured.items()):
        limit = limits.get(name)
        if limit is not None and sec > limit:
            errors.append(f"perf {name}: {sec:.3f}s > limit {limit:.3f}s")
        if baseline and name in baseline:
            base = float(baseline[name])
            allowed = max(base * REGRESSION_RATIO, base + REGRESSION_ABS)
            if sec > allowed:
                errors.append(
                    f"perf {name}: regression {sec:.3f}s > {allowed:.3f}s (base {base:.3f}s)"
                )
    return errors


def measure_tex(
    tex_source: str,
    env: dict[str, str],
    runs: int = 5,
    timeout: int = 60,
) -> float:
    """Return median LuaLaTeX wall time (seconds) over `runs` invocations."""
    samples: list[float] = []
    with tempfile.TemporaryDirectory() as tmp:
        for _ in range(max(1, runs)):
            t0 = time.perf_counter()
            rc, _, _ = tsrun.compile_lualatex(
                tmp, tex_source, env=env, passes=1, timeout=timeout
            )
            dt = time.perf_counter() - t0
            if rc != 0:
                raise RuntimeError(f"benchmark compile failed with exit code {rc}")
            samples.append(dt)
    return statistics.median(samples)


def collect_benchmarks(
    library: Path = tsrun.LIBRARY,
    runs: int = 5,
    skip_failing: bool = False,
) -> dict[str, float]:
    bench_dir = library / "core" / "bench"
    env = tsrun.tex_env(library=library)
    results: dict[str, float] = {}
    for key, fname in (
        ("load", "load.tex"),
        ("book-100p", "book-100p.tex"),
        ("live-block", "live-block.tex"),
    ):
        path = bench_dir / fname
        if not path.is_file():
            continue
        src = path.read_text(encoding="utf-8")
        try:
            results[key] = round(measure_tex(src, env, runs=runs), 4)
        except RuntimeError:
            if not skip_failing:
                raise
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Benchmark tsbook v2 (G2/G3/G4).")
    parser.add_argument("action", choices=["check", "update"])
    parser.add_argument(
        "--baseline",
        default=str(tsrun.LIBRARY / "bench" / "baseline.json"),
    )
    parser.add_argument("--runs", type=int, default=5)
    parser.add_argument("--skip-failing", action="store_true")
    args = parser.parse_args(argv)

    base_path = Path(args.baseline)
    measured = collect_benchmarks(runs=args.runs, skip_failing=args.skip_failing)
    if args.action == "update":
        base_path.parent.mkdir(parents=True, exist_ok=True)
        base_path.write_text(json.dumps(measured, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(f"tsbench: updated {base_path} -> {measured}")
        return 0

    baseline: dict[str, float] = {}
    if base_path.is_file():
        baseline = json.loads(base_path.read_text(encoding="utf-8"))
    errors = check_thresholds(measured, LIMITS_COLD, baseline or None)
    print(f"tsbench: measured {json.dumps(measured, sort_keys=True)}")
    for k, v in sorted(measured.items()):
        print(f"  {k}: {v:.4f}s (limit {LIMITS_COLD.get(k, 0):.3f}s)")
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print("tsbench: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""So độ rộng 21 chuỗi CAL đo được với chuẩn trong tests/ref/spec.json.

Chạy từ thư mục gốc alevelpm1/ sau khi biên dịch tests/test-m1-tokens.tex:
    python tests/py/calibrate_fonts.py
Mã thoát 0 khi mọi dòng nằm trong dung sai, 1 khi có dòng vượt hoặc thiếu.
Với mỗi dòng vượt, in tỷ lệ co giãn cần có (chuẩn / đo).
"""
import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", default="tests/ref/spec.json")
    parser.add_argument("--metrics", default="build/metrics.json")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))["tokens"]
    metrics = json.loads(Path(args.metrics).read_text(encoding="utf-8"))
    widths = metrics["widths_bp"]
    tolerance = spec["CALtolerance"]["number"]

    print(f"fonts={metrics['fonts']}  dung sai ±{tolerance}%")
    print(f"{'ID':<8}{'kiểu':<10}{'chuẩn':>8}{'đo':>9}{'lệch %':>9}{'tỷ lệ':>8}  kết quả")
    failed = 0
    for n in range(1, 22):
        key = f"{n:02d}"
        cal = f"CAL-{key}"
        target = spec[f"CALwidth{key}"]["number"]
        style = spec[f"CALstyle{key}"]["value"]
        if cal not in widths:
            print(f"{cal:<8}{style:<10}{target:>8.1f}{'--':>9}  THIẾU")
            failed += 1
            continue
        got = widths[cal]
        delta = (got - target) / target * 100
        ok = abs(delta) <= tolerance
        failed += not ok
        print(f"{cal:<8}{style:<10}{target:>8.1f}{got:>9.2f}{delta:>+9.2f}"
              f"{target / got:>8.4f}  {'ĐẠT' if ok else 'VƯỢT'}")
    print(f"Kết quả: {21 - failed}/21 đạt")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Biên dịch ca kiểm thử trong tests/cases/ bằng latexmk từ gốc dự án (đầu ra vào build/).

Dùng: python tests/scripts/build_cases.py test-frame-pages [...]
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True

import measure_probes as mp

# Dòng log không được phép xuất hiện trong một lần biên dịch "sạch".
DIRTY_MARKERS = ("LaTeX Warning", "Package mcs Warning", "Class mcs Warning",
                 "Missing character", "Overfull \\hbox", "Overfull \\vbox", "Font Warning")


class BuildError(Exception):
    pass


def compile_case(name: str) -> tuple[Path, str]:
    source = mp.PROJECT / "tests" / "cases" / f"{name}.tex"
    if not source.is_file():
        raise BuildError(f"Không có ca kiểm thử {source}")
    command = ["latexmk", "-g", source.relative_to(mp.PROJECT).as_posix()]
    run = subprocess.run(stdin=subprocess.DEVNULL, args=command, cwd=mp.PROJECT, capture_output=True, text=True,
                         encoding="utf-8", errors="replace", timeout=180)
    pdf = mp.PROJECT / "build" / f"{name}.pdf"
    log_path = mp.PROJECT / "build" / f"{name}.log"
    log = log_path.read_text(encoding="utf-8", errors="replace") if log_path.is_file() else ""
    if run.returncode or not pdf.is_file():
        errors = [line for line in log.splitlines() if line.startswith("!") or ":error:" in line]
        raise BuildError("\n".join(errors[:12]) or (run.stdout + run.stderr)[-2000:])
    return pdf, log


def dirty_lines(log: str) -> list[str]:
    return [line for line in log.splitlines() if any(marker in line for marker in DIRTY_MARKERS)]


def main(argv: list[str]) -> int:
    status = mp.EXIT_PASS
    for name in argv:
        try:
            pdf, log = compile_case(name)
        except BuildError as error:
            print(f"[HỎNG] {name}\n{error}")
            status = mp.EXIT_FAIL
            continue
        noisy = dirty_lines(log)
        print(f"[{'ok' if not noisy else 'BẨN'}] {name} -> {pdf.relative_to(mp.PROJECT)}")
        for line in noisy[:10]:
            print("    " + line)
        if noisy:
            status = mp.EXIT_FAIL
    return status


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))

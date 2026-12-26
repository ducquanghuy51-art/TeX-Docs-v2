#!/usr/bin/env python3
"""Nghiệm thu mốc M11: tài liệu trình diễn và tài liệu tra cứu. Không cần raw/.

1. `latexmk examples/showcase.tex` chạy sạch (không lỗi, không cảnh báo, không tràn hộp).
2. Mọi lệnh và môi trường công khai trong src/ đều được dùng trong showcase.tex và được mô tả
   trong docs/api-reference.md; mọi khoá của các môi trường có khoá cũng được mô tả.
3. Hình học của ba thang đo CMP-30 trên ca thử nội dung tự viết.
4. Phụ lục trị số hiện hành của master-spec khớp src/def/.

Mã thoát: 0 đạt · 1 không đạt.
"""

from __future__ import annotations

import re
import subprocess
import sys

sys.dont_write_bytecode = True

import numpy as np
import pymupdf

import build_cases
import measure_probes as mp
import sync_spec

SHOWCASE = mp.PROJECT / "examples" / "showcase.tex"
API = mp.PROJECT / "docs" / "api-reference.md"
COMMAND = re.compile(r"\\(?:newcommand\*?|NewDocumentCommand|DeclareRobustCommand\*?|NewExpandableDocumentCommand)"
                     r"\s*\{?\\(mcs[A-Za-z]*|ng)(?![A-Za-z@])")
DEFINE = re.compile(r"\\(?:g|x)?def\\(mcs[A-Za-z]+)(?![A-Za-z@])")
ENVIRONMENT = re.compile(r"\\(?:NewDocumentEnvironment|newenvironment)\s*\{(mcs[a-z]*)\}")
KEY = re.compile(r"^\s*([a-z]+)\s+\.(?:tl_set:N|code:n)", re.M)
FAILURES: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    print(f"  [{'ok' if condition else 'HỎNG'}] {name}" + (f": {detail}" if detail else ""))
    if not condition:
        FAILURES.append(name)


def strip_comments(text: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*", "", line) for line in text.split("\n"))


def public_api() -> tuple[set[str], set[str], set[str]]:
    commands, environments, keys = set(), set(), set()
    for path in sorted((mp.PROJECT / "src").rglob("*.sty")) + [mp.PROJECT / "src" / "mcs.cls"]:
        code = strip_comments(path.read_text(encoding="utf-8"))
        commands |= set(COMMAND.findall(code)) | set(DEFINE.findall(code))
        environments |= set(ENVIRONMENT.findall(code))
        keys |= set(KEY.findall(code))
    return commands, environments, keys


def check_showcase() -> None:
    run = subprocess.run(["latexmk", "-g", SHOWCASE.relative_to(mp.PROJECT).as_posix()], cwd=mp.PROJECT,
                         stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                         errors="replace", timeout=400)
    log_path = mp.PROJECT / "build" / "showcase.log"
    log = log_path.read_text(encoding="utf-8", errors="replace") if log_path.is_file() else ""
    check("latexmk examples/showcase.tex chạy xong", run.returncode == 0, f"mã {run.returncode}")
    noisy = build_cases.dirty_lines(log)
    check("log của showcase sạch", bool(log) and not noisy, "; ".join(noisy[:4]))


def check_coverage() -> None:
    commands, environments, keys = public_api()
    used = strip_comments(SHOWCASE.read_text(encoding="utf-8"))
    described = API.read_text(encoding="utf-8") if API.is_file() else ""
    check("tìm thấy API công khai", len(commands) >= 55 and len(environments) >= 9,
          f"{len(commands)} lệnh, {len(environments)} môi trường, {len(keys)} khoá")

    def uses(name):
        return re.search(r"\\" + name + r"(?![A-Za-z])", used) is not None

    missing = sorted(c for c in commands if not uses(c))
    missing_env = sorted(e for e in environments if "\\begin{%s}" % e not in used)
    check("showcase dùng mọi lệnh công khai", not missing, ", ".join(missing))
    check("showcase dùng mọi môi trường công khai", not missing_env, ", ".join(missing_env))
    undocumented = sorted(c for c in commands if re.search(r"\\" + c + r"(?![A-Za-z])", described) is None)
    undocumented += sorted(e for e in environments if re.search(r"`" + e + r"(?![A-Za-z])", described) is None)
    check("api-reference mô tả mọi lệnh và môi trường", not undocumented, ", ".join(undocumented))
    unlisted = sorted(k for k in keys if re.search(r"`" + k + r"[`=<\[]", described) is None)
    check("api-reference mô tả mọi khoá", not unlisted, ", ".join(unlisted))


def extent(image, mask):
    rows, cols = np.nonzero(mask)
    if not len(rows):
        return None
    return int(cols.min()), int(rows.min()), int(cols.max()) + 1, int(rows.max()) + 1


def near(value, expected, tol=2) -> bool:
    return value is not None and abs(value - expected) <= tol


def check_scales() -> None:
    try:
        pdf, log = build_cases.compile_case("test-scales-sample")
    except build_cases.BuildError as error:
        check("biên dịch test-scales-sample", False, str(error))
        return
    check("biên dịch sạch test-scales-sample", not build_cases.dirty_lines(log))
    with pymupdf.open(pdf) as doc:
        image = mp.render_pdf_page(doc, 0).astype(int)
    green = np.abs(image - mp.hex_to_rgb("#B7DDC8")).sum(axis=2) <= 20
    red = np.abs(image - mp.hex_to_rgb("#BD2934")).sum(axis=2) <= 90
    dark = image.sum(axis=2) < 250

    dial = extent(image, green[250:410, 150:450])
    check("mặt đồng hồ: nửa đĩa bán kính 100 quanh (300, 400)",
          dial is not None and near(dial[0] + 150, 200) and near(dial[2] + 150, 400)
          and near(dial[1] + 250, 300) and near(dial[3] + 250, 400), str(dial))
    needle = extent(image, dark[322:390, 296:305])
    check("mặt đồng hồ: kim 90 độ chỉ thẳng lên, dài 70", needle is not None and near(needle[1] + 322, 330, 3),
          str(needle))

    column = extent(image, red[280:560, 600:690])
    check("nhiệt kế: cột đỏ cao 2,5 đơn vị trên vạch cuối",
          column is not None and near(column[1] + 280, 300 + 3 * 80 - 2.5 * 80)
          and near(column[3] + 280, 300 + 3 * 80 + 6), str(column))
    ticks = np.flatnonzero(dark[296:545, 602:607].all(axis=1)) + 296
    groups = np.split(ticks, np.flatnonzero(np.diff(ticks) > 1) + 1) if len(ticks) else []
    check("nhiệt kế: 31 vạch cách đều 8", len(groups) == 31
          and near(float(np.median(np.diff([g.mean() for g in groups]))), 8, 0.5), str(len(groups)))

    # nét 1,1U khử răng cưa nên nhạt hơn ngưỡng của chữ
    marks = (image.sum(axis=2) < 450)[801:804, 195:410].all(axis=0)
    starts = np.flatnonzero(np.diff(np.r_[0, marks.astype(int)]) == 1) + 195
    check("thước: 21 vạch cách đều 10 từ x=200", len(starts) == 21 and near(float(starts[0]), 200, 2)
          and near(float(np.median(np.diff(starts))), 10, 0.5), f"{len(starts)} vạch, đầu {starts[:1]}")
    pointer = extent(image, red[800:900, 190:420])
    check("thước: kim đỏ chỉ nửa khoảng đầu, đuôi tại (+100, -90)",
          pointer is not None and near(pointer[0] + 190, 250, 3) and near(pointer[3] + 800, 892, 4), str(pointer))


def main() -> int:
    print("1. Tài liệu trình diễn")
    check_showcase()
    print("2. Độ phủ API")
    check_coverage()
    print("3. Thang đo CMP-30")
    check_scales()
    print("4. Đặc tả")
    old, new = sync_spec.current()
    check("phụ lục trị số của master-spec khớp src/def/", old == new)
    if FAILURES:
        print(f"Kết luận: {len(FAILURES)} kiểm tra HỎNG.")
        return mp.EXIT_FAIL
    print("Kết luận: mọi kiểm tra tài liệu của M11 đạt.")
    return mp.EXIT_PASS


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

#!/usr/bin/env python3
"""Kiểm tra chính bộ đo: nó phải đạt khi đúng và PHẢI báo lỗi khi sai.

Phần A chạy trên ảnh tự vẽ, không cần raw/.
Phần B chạy trên trang gốc; thiếu raw/ thì bỏ qua và thoát mã 77.

Mã thoát: 0 mọi kiểm tra đạt · 1 có kiểm tra hỏng · 77 phần B bị bỏ qua (phần A đạt).
"""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True

import numpy as np
import pymupdf
from PIL import Image, ImageDraw

import compare_pages
import extract_refs
import measure_probes as mp
import verify_type

FAILURES: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    print(f"  [{'ok' if condition else 'HỎNG'}] {name}" + (f" ({detail})" if detail and not condition else ""))
    if not condition:
        FAILURES.append(name)


def run_cli(module, argv: list[str]) -> tuple[int, str]:
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code = module.main(argv)
    return code, buffer.getvalue()


def shifted(image: np.ndarray, dx: int, dy: int) -> np.ndarray:
    """Dịch nội dung sang phải dx, xuống dưới dy; phần hở lấy theo mép ảnh."""
    padded = np.pad(image, ((dy, 0), (dx, 0), (0, 0)), mode="edge")
    return padded[: image.shape[0], : image.shape[1]]


# ------------------------------------------------------------ phần A: ảnh tự vẽ

def synthetic_page() -> np.ndarray:
    canvas = Image.new("RGB", (mp.PAGE_W, mp.PAGE_H), "white")
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([100, 100, 499, 199], fill=(1, 85, 132))          # mảng màu x 100..500, y 100..200
    draw.ellipse([1030, 1361, 1080, 1411], fill=(1, 85, 132))        # đĩa Ø51
    draw.rectangle([600, 300, 601, 319], fill=(0, 0, 0))             # "chữ": hai nét đứng
    draw.rectangle([600, 318, 699, 319], fill=(0, 0, 0))             # chân chữ, baseline 320
    draw.rectangle([698, 300, 699, 319], fill=(0, 0, 0))
    draw.rectangle([800, 500, 803, 700], fill=(1, 85, 132))          # nét dọc 4U, tâm 802
    return np.array(canvas)


SYNTH = [
    {"id": "edge", "metric": "A1", "kind": "edge", "axis": "x", "at": 150, "from": 80, "to": 140,
     "side": "first", "color": "#015584"},
    {"id": "stroke", "metric": "A1", "kind": "run_center", "axis": "x", "at": 600, "from": 780, "to": 825,
     "color": "#015584"},
    {"id": "disc", "metric": "A2", "kind": "disc", "box": [1015, 1345, 1098, 1430], "color": "#015584"},
    {"id": "baseline", "metric": "A3", "kind": "baseline", "box": [580, 290, 720, 332]},
    {"id": "start", "metric": "A4", "kind": "line_start", "box": [580, 290, 720, 332]},
    {"id": "width", "metric": "A5", "kind": "line_width", "box": [580, 290, 720, 332]},
    {"id": "color", "metric": "A7", "kind": "color", "box": [200, 120, 240, 160]},
]
SYNTH_TRUTH = {"edge": 100.0, "stroke": 802.0, "baseline": 320.0, "start": 600.0, "width": 100.0,
               "color": "#015584", "disc": {"cx": 1055.5, "cy": 1386.5, "d": 51.0}}


def statuses(candidate: np.ndarray, reference: np.ndarray, probes: list[dict]) -> dict[str, str]:
    rows = compare_pages.evaluate_page(1, {"probes": probes}, reference, candidate)
    return {r["id"]: r["status"] for r in rows}


def part_a() -> None:
    print("A. Ảnh tự vẽ")
    page = synthetic_page()
    for probe in SYNTH:
        got = mp.measure(page, probe)
        check(f"đo đúng trị số đã biết: {probe['id']}", got == SYNTH_TRUTH[probe["id"]], f"đo {got}")

    check("tự so: mọi chỉ số đạt", set(statuses(page, page, SYNTH).values()) == {"PASS"})
    check("dịch 2 px (đúng ngưỡng): A1-A4 đạt",
          all(v == "PASS" for k, v in statuses(shifted(page, 2, 2), page, SYNTH).items() if k != "color"))
    moved = statuses(shifted(page, 3, 3), page, SYNTH)
    for key in ("edge", "stroke", "disc", "baseline", "start"):
        check(f"dịch 3 px: {key} báo lỗi", moved[key] == "FAIL", moved[key])

    blank = statuses(np.full_like(page, 255), page, SYNTH)
    check("trang trắng: không điểm đo nào đạt", "PASS" not in blank.values(), str(blank))

    tinted = np.where((page == (1, 85, 132)).all(axis=2, keepdims=True), np.uint8([1, 95, 132]), page)
    check("màu lệch 10 mức: A7 báo lỗi", statuses(tinted.astype(np.uint8), page, SYNTH)["color"] == "FAIL")

    wide = page.copy()
    wide[300:320, 698:703] = 0
    check("dòng dài hơn 3%: A5 báo lỗi", statuses(wide, page, SYNTH)["width"] == "FAIL")

    clipped = {"id": "clip", "metric": "A4", "kind": "line_start", "box": [600, 290, 720, 332]}
    try:
        mp.measure(page, clipped)
        check("đối tượng chạm mép cửa sổ: từ chối đo", False, "vẫn trả về số")
    except mp.MeasureError:
        check("đối tượng chạm mép cửa sổ: từ chối đo", True)
    check("điểm đo hỏng trên trang gốc tính là lỗi cấu hình",
          statuses(page, page, [clipped]) == {"clip": "CONFIG"})

    none = {"PASS": 0, "FAIL": 0, "CONFIG": 0, "NOSPEC": 3}
    check("không có điểm nào đạt thì không kết luận ĐẠT", compare_pages.exit_code(none) != mp.EXIT_PASS)

    judge = lambda *a: verify_type.judge_width(*a)[0]
    allow = {"max_abs_error": 0.034, "reason": "x"}
    check("A6: lệch 2% đạt, lệch 4% không đạt",
          judge("ch", 300, 306, None) == "PASS" and judge("ch", 300, 312, None) == "FAIL")
    check("A5 chặt hơn A6: Times lệch 1,5% không đạt", judge("body", 400, 406, None) == "FAIL")
    check("sàn 2U cho đoạn ngắn: dòng 40U lệch 1,9U đạt, lệch 2,1U không đạt",
          judge("body", 40, 41.9, None) == "PASS" and judge("body", 40, 42.1, None) == "FAIL")
    check("trong mức ngoại lệ: báo EXCEPTION, không báo PASS", judge("ch", 300, 310, allow) == "EXCEPTION")
    check("vượt mức ngoại lệ: vẫn không đạt", judge("ch", 300, 312, allow) == "FAIL")

    with tempfile.TemporaryDirectory() as tmp:
        bad = Path(tmp) / "bad.json"
        bad.write_text('{"pages":{"1":{"masks":[{"box":[0,0,200,200],"reason":"x","until":"M7"}],'
                       '"probes":[{"id":"p","metric":"A7","kind":"color","box":[10,10,20,20]}]}}}',
                       encoding="utf-8")
        try:
            mp.load_fixture(bad)
            check("điểm đo đè lên vùng che bị từ chối", False)
        except mp.ConfigError:
            check("điểm đo đè lên vùng che bị từ chối", True)

        missing = Path(tmp) / "khong-co.pdf"
        for label, module, argv in (
                ("extract_refs", extract_refs, ["--raw", str(missing), "--out", str(Path(tmp) / "r")]),
                ("compare_pages spec", compare_pages, ["--raw", str(missing), "spec"])):
            code, text = run_cli(module, argv)
            check(f"thiếu raw/: {label} báo BỎ QUA, mã 77, không báo ĐẠT",
                  code == mp.EXIT_SKIP and "BỎ QUA" in text and "ĐẠT" not in text, f"mã {code}: {text.strip()}")


# ------------------------------------------------------------ phần B: trang gốc

def pdf_from_image(image: np.ndarray, target: Path, dx_units: float = 0.0) -> None:
    """PDF khổ 210x275 mm, đặt ảnh trang neo mép trên: giả lập một bản dựng."""
    mm = 72 / 25.4
    width, height = 210 * mm, 275 * mm
    unit = width / mp.PAGE_W
    buffer = io.BytesIO()
    Image.fromarray(image).save(buffer, format="PNG")
    with pymupdf.open() as doc:
        page = doc.new_page(width=width, height=height)
        rect = pymupdf.Rect(dx_units * unit, 0, width + dx_units * unit, mp.PAGE_H * unit)
        page.insert_image(rect, stream=buffer.getvalue(), keep_proportion=False)
        doc.save(target)


def sensitive_axes(probe: dict) -> str:
    """Trục mà một điểm đo vị trí có nhiệm vụ phát hiện độ lệch."""
    return {"edge": probe.get("axis", ""), "run_center": "x", "line_start": "x",
            "baseline": "y", "disc": "xy"}.get(probe["kind"], "")


def part_b() -> None:
    print("B. Trang gốc")
    fixture = mp.load_fixture()
    numbers = sorted(int(k) for k in fixture["pages"])
    with tempfile.TemporaryDirectory() as tmp:
        refs = {n: mp.decode_image(p)
                for n, p in extract_refs.extract(numbers, mp.RAW_PDF, Path(tmp) / "ref", fixture).items()}

        self_rows, near_rows, far_rows, x_rows, y_rows = [], [], [], [], []
        for n in numbers:
            page = fixture["pages"][str(n)]
            self_rows += compare_pages.evaluate_page(n, page, refs[n], refs[n])
            near_rows += compare_pages.evaluate_page(n, page, refs[n], shifted(refs[n], 1, 1))
            far_rows += compare_pages.evaluate_page(n, page, refs[n], shifted(refs[n], 3, 3))
            x_rows += compare_pages.evaluate_page(n, page, refs[n], shifted(refs[n], 3, 0))
            y_rows += compare_pages.evaluate_page(n, page, refs[n], shifted(refs[n], 0, 3))

        gaps = [r.get("gap") for r in self_rows]
        check(f"tự so {len(self_rows)} điểm đo: tất cả đạt với độ lệch 0",
              all(r["status"] == "PASS" for r in self_rows) and all(g == 0 for g in gaps))

        positional = [r for r in far_rows if r["metric"] in ("A1", "A2", "A3", "A4")]
        escaped = [f"{r['page']}:{r['id']}" for r in positional if r["status"] != "FAIL"]
        check(f"dịch 3 px: cả {len(positional)} điểm đo vị trí báo lỗi", not escaped,
              f"{len(escaped)} lọt: {escaped[:12]}")

        # Dịch riêng từng trục: dịch chéo có thể che một điểm đo mù theo một hướng.
        probes = {(n, p["id"]): p for n in numbers for p in fixture["pages"][str(n)]["probes"]}
        for axis, rows in (("x", x_rows), ("y", y_rows)):
            wanted = [r for r in rows if axis in sensitive_axes(probes[r["page"], r["id"]])]
            blind = [f"{r['page']}:{r['id']}" for r in wanted if r["status"] != "FAIL"]
            check(f"chỉ dịch 3 px theo trục {axis}: cả {len(wanted)} điểm đo theo trục đó báo lỗi",
                  not blind, f"{len(blind)} lọt: {blind}")

        strict = [f"{r['page']}:{r['id']}" for r in near_rows
                  if r["metric"] in ("A1", "A2", "A3", "A4") and r["status"] != "PASS"]
        check("dịch 1 px: không điểm đo vị trí nào báo lỗi oan", not strict,
              f"{len(strict)}: {strict[:12]}")

        sample = refs[33]
        good, bad = Path(tmp) / "good.pdf", Path(tmp) / "bad.pdf"
        pdf_from_image(sample, good)
        pdf_from_image(sample, bad, dx_units=4)
        common = ["--ref-dir", str(Path(tmp) / "ref2"), "--out", str(Path(tmp) / "out")]
        code, text = run_cli(compare_pages, common + ["candidate", str(good), "--pages", "33"])
        check("đường PDF 210x275: bản đặt đúng thì đạt", code == mp.EXIT_PASS, text)
        check("xuất ảnh chồng và ảnh lệch",
              all((Path(tmp) / "out" / f"p033-{s}.png").is_file() for s in ("overlay", "diff")))
        code, text = run_cli(compare_pages, common + ["candidate", str(bad), "--pages", "33"])
        check("đường PDF 210x275: bản lệch 4U thì không đạt", code == mp.EXIT_FAIL, text)
        code, text = run_cli(compare_pages, common + ["candidate", str(good), "--pages", "33", "--only", "frame"])
        check("lọc nhóm: báo rõ số điểm đo bị bỏ qua", code == mp.EXIT_PASS and "bỏ qua" in text, text)
        code, _ = run_cli(compare_pages, common + ["candidate", str(good), "--pages", "33", "--only", "khong-co"])
        check("nhóm không tồn tại: lỗi cấu hình, không báo đạt", code == mp.EXIT_CONFIG)
        code, _ = run_cli(compare_pages, common + ["candidate", str(good), "--pages", "32,33"])
        check("số trang PDF sai: lỗi cấu hình", code == mp.EXIT_CONFIG)


def main() -> int:
    part_a()
    skipped = not mp.RAW_PDF.is_file()
    if skipped:
        print("B. BỎ QUA: không có tài liệu gốc trong raw/.")
    else:
        part_b()
    if FAILURES:
        print(f"Kết luận: {len(FAILURES)} kiểm tra HỎNG.")
        return mp.EXIT_FAIL
    if skipped:
        print("Kết luận: phần A đạt; phần B chưa chạy.")
        return mp.EXIT_SKIP
    print("Kết luận: mọi kiểm tra đạt.")
    return mp.EXIT_PASS


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

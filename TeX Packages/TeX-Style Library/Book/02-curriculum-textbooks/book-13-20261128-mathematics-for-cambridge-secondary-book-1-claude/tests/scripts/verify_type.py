#!/usr/bin/env python3
"""Nghiệm thu A5, A6: dựng chuỗi mẫu bằng chính class mcs rồi so bề rộng với trang gốc.

Ngoại lệ đã ghi nhận nằm ở tests/fixtures/type-exceptions.json. Ngoại lệ được đếm riêng,
không tính là đạt, và vẫn hỏng nếu lệch vượt mức đã ghi.

  python tests/scripts/verify_type.py             nghiệm thu
  python tests/scripts/verify_type.py --sheet     thêm tờ mẫu chữ trong build/specimen/

Mã thoát: 0 đạt (kể cả khi có ngoại lệ đã ghi) · 1 không đạt · 2 cấu hình sai · 77 bỏ qua.
"""

from __future__ import annotations

import argparse
import json
import sys

sys.dont_write_bytecode = True

import numpy as np
import pymupdf
from PIL import Image, ImageDraw

import build_cases
import measure_probes as mp
import measure_type as mt

EXCEPTIONS = mp.PROJECT / "tests" / "fixtures" / "type-exceptions.json"
A5_TYPES = {"body", "body-bold", "toc-sec", "index"}     # Times
EXTRA_TEX = {"body-bold": r"\bfseries "}

# Dựng bằng class thật, khổ 210x275; dải đo là góc trên trái 1000 x 120 U.
PREAMBLE = r"""\documentclass{mcs}
\newlength\U \AtBeginDocument{\setlength\U{\mcsU}}"""


def class_strips(items: list[tuple[str, str]]) -> list[np.ndarray]:
    """items: (kiểu chữ, chuỗi). Trả về dải 120 x 1000 px, 1 px = 1U."""
    bodies = [r"\normalfont\mcsType{%s}%s%s" % (name, EXTRA_TEX.get(name, ""), mt.tex_escape(text))
              for name, text in items]
    mt.WORK.mkdir(parents=True, exist_ok=True)
    pages = ["\\AddToHookNext{shipout/foreground}{\\put(0,0){\\raisebox{-%d\\U}[0pt][0pt]{"
             "\\hspace*{%d\\U}\\mbox{%s}}}}\\null\\clearpage" % (mt.BASELINE_Y, mt.ORIGIN_X, b) for b in bodies]
    source = "\n".join([PREAMBLE, r"\begin{document}", r"\pagestyle{empty}", *pages, r"\end{document}"])
    (mt.WORK / "classtype.tex").write_text(source, encoding="utf-8")
    log = mt.run_lualatex("classtype")
    noisy = build_cases.dirty_lines(log)
    if noisy:
        raise mp.ConfigError("log không sạch: " + "; ".join(noisy[:4]))
    with pymupdf.open(mt.WORK / "classtype.pdf") as doc:
        if len(doc) != len(items):
            raise mp.ConfigError(f"{len(doc)} trang cho {len(items)} mẫu")
        return [mp.render_pdf_page(doc, i)[:mt.STRIP_H, :mt.STRIP_W] for i in range(len(doc))]


def load_exceptions() -> dict:
    data = json.loads(EXCEPTIONS.read_text(encoding="utf-8"))["exceptions"]
    for item in data:
        if not item.get("reason") or not item.get("max_abs_error"):
            raise mp.ConfigError("mỗi ngoại lệ phải có 'reason' và 'max_abs_error'")
    return {(e["type"], e["page"], e["sample"]): e for e in data}


def judge_width(name: str, original: float, got: float, exception: dict | None) -> tuple[str, float]:
    error = (got - original) / original
    limit = max(mp.WIDTH_TOL["A5" if name in A5_TYPES else "A6"], mp.WIDTH_FLOOR / original)
    if abs(error) <= limit + 1e-9:
        return "PASS", error
    if exception and abs(error) <= exception["max_abs_error"] + 1e-9:
        return "EXCEPTION", error
    return "FAIL", error


def write_sheet(rows: list[dict]) -> list:
    """Mỗi mẫu một hàng: trang gốc, bản dựng, ảnh chồng (đỏ = chỉ gốc, xanh = chỉ bản dựng)."""
    out = mp.PROJECT / "build" / "specimen"
    out.mkdir(parents=True, exist_ok=True)
    files, per_sheet, scale = [], 14, 2
    for part, start in enumerate(range(0, len(rows), per_sheet), 1):
        chunk, tiles = rows[start:start + per_sheet], []
        for row in chunk:
            orig, new = row["orig_ink"].bitmap, row["new_ink"].bitmap
            h, w = max(orig.shape[0], new.shape[0]), max(orig.shape[1], new.shape[1])
            pad = lambda a: np.pad(a, ((0, h - a.shape[0]), (0, w - a.shape[1])))
            a, b = pad(orig), pad(new)
            gray = lambda c: np.dstack([255 * (1 - c)] * 3)
            both = np.dstack([255 * (1 - b), 255 * (1 - np.maximum(a, b)), 255 * (1 - a)])
            images = [Image.fromarray(x.astype(np.uint8)).resize((w * scale, h * scale), Image.LANCZOS)
                      for x in (gray(a), gray(b), both)]
            tiles.append((row, images))
        width = max(sum(i.width for i in images) + 120 for _, images in tiles)
        height = sum(images[0].height + 30 for _, images in tiles)
        sheet = Image.new("RGB", (max(width, 900), height), "white")
        draw, y = ImageDraw.Draw(sheet), 0
        for row, images in tiles:
            # Nhãn không dấu: font mặc định của Pillow không có chữ tiếng Việt.
            draw.text((6, y + 2), "%s  p%d  | original / build / overlay (red = original only, "
                      "blue = build only) | width %+.1f%%  %s" % (
                row["type"], row["page"], row["error"] * 100, row["status"]), fill=(150, 0, 150))
            x = 6
            for image in images:
                sheet.paste(image, (x, y + 18))
                x += image.width + 40
            y += images[0].height + 30
            draw.line((0, y - 4, sheet.width, y - 4), fill=(210, 210, 210))
        target = out / f"specimen-{part}.png"
        sheet.save(target)
        files.append(target)
    return files


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--sheet", action="store_true")
    args = parser.parse_args(argv)
    if not (mp.RAW_PDF.is_file() and mt.SAMPLES.is_file()):
        print("BỎ QUA: thiếu tài liệu gốc hoặc chuỗi mẫu trong raw/. Chưa đối chiếu gì.")
        return mp.EXIT_SKIP
    try:
        types = mt.load_samples()
        originals = mt.original_inks(types)
        exceptions = load_exceptions()
        items = [(n, s["text"]) for n, t in types.items() for s in t["samples"]]
        strips = class_strips(items)
        rows, index = [], 0
        for name, spec in types.items():
            for i, sample in enumerate(spec["samples"]):
                new = mt.measure_ink(strips[index])
                index += 1
                orig = originals[name][i]
                # pop: ngoại lệ không khớp mẫu nào sẽ còn lại và bị báo là lỗi thời.
                exception = exceptions.pop((name, sample["page"], i), None)
                status, error = judge_width(name, orig.width, new.width, exception)
                if status == "PASS" and exception:
                    exceptions[(name, sample["page"], i)] = exception
                rows.append({"type": name, "page": sample["page"], "sample": i, "status": status, "error": error,
                             "cap_error": (new.cap - orig.cap) / orig.cap, "orig_ink": orig, "new_ink": new})
    except (mp.ConfigError, mp.MeasureError) as error:
        print(f"LỖI CẤU HÌNH: {error}")
        return mp.EXIT_CONFIG

    counts = {s: sum(r["status"] == s for r in rows) for s in ("PASS", "EXCEPTION", "FAIL")}
    for metric, members in (("A5 (Times, 1%)", [r for r in rows if r["type"] in A5_TYPES]),
                            ("A6 (font thế, 3%)", [r for r in rows if r["type"] not in A5_TYPES])):
        errors = sorted(abs(r["error"]) for r in members)
        print(f"{metric}: {sum(r['status'] == 'PASS' for r in members)}/{len(members)} đạt; "
              f"lệch trung vị {errors[len(errors) // 2] * 100:.2f}%, lớn nhất {errors[-1] * 100:.2f}%")
    for r in rows:
        if r["status"] != "PASS":
            print(f"  {r['status']:9} {r['type']:10} trang {r['page']:<3} mẫu {r['sample']}  "
                  f"lệch rộng {r['error'] * 100:+.2f}%")
    stale = [k for k in exceptions]
    if stale:
        print(f"  Ngoại lệ không còn dùng đến (nên xoá): {stale}")
    print(" · ".join(f"{k}: {v}" for k, v in counts.items()))
    if args.sheet:
        for path in write_sheet(rows):
            print(f"Tờ mẫu: {path}")
    if counts["FAIL"] or stale:
        print("Kết luận: KHÔNG ĐẠT.")
        return mp.EXIT_FAIL
    print("Kết luận: ĐẠT" + (f", có {counts['EXCEPTION']} ngoại lệ đã ghi nhận (không tính là đạt)."
                             if counts["EXCEPTION"] else "."))
    return mp.EXIT_PASS


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

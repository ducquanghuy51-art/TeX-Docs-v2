#!/usr/bin/env python3
"""Đối chiếu bản dựng với trang gốc, hoặc đối chiếu đặc tả với trang gốc.

  python tests/scripts/compare_pages.py spec
      Đo lại trang gốc, so với trị số đặc tả ghi trong geometry.json.

  python tests/scripts/compare_pages.py candidate FILE --pages 3,4
      FILE là PDF (trang 1, 2... ứng với trang gốc 3, 4) hoặc một ảnh rộng 1104 px
      (khi chỉ có một trang). Đo A1-A7, xuất ảnh chồng và ảnh lệch (A8) để người xem duyệt.

Mã thoát: 0 đạt · 1 không đạt · 2 cấu hình sai · 77 bỏ qua vì không có raw/.
Điểm đo không đo được tính là KHÔNG ĐẠT, không bao giờ tính là đạt.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image

import measure_probes as mp
from extract_refs import extract


def evaluate_page(number: int, page: dict, reference: np.ndarray, candidate: np.ndarray) -> list[dict]:
    """So từng điểm đo của bản dựng với chính phép đo đó trên trang gốc."""
    rows = []
    for probe in page["probes"]:
        row = {"page": number, "id": probe["id"], "metric": probe["metric"]}
        try:
            target = mp.measure(reference, probe)
        except mp.MeasureError as error:
            # Không đo được trên trang gốc nghĩa là fixture sai.
            rows.append({**row, "status": "CONFIG", "note": f"trang gốc: {error}"})
            continue
        try:
            got = mp.measure(candidate, probe)
        except mp.MeasureError as error:
            rows.append({**row, "status": "FAIL", "ref": target, "note": f"bản dựng: {error}"})
            continue
        ok, gap, limit = mp.judge(probe, target, got)
        rows.append({**row, "status": "PASS" if ok else "FAIL",
                     "ref": target, "got": got, "gap": round(gap, 2), "limit": round(limit, 2)})
    return rows


def evaluate_spec(number: int, page: dict, reference: np.ndarray) -> list[dict]:
    rows = []
    for probe in page["probes"]:
        row = {"page": number, "id": probe["id"], "metric": probe["metric"], "spec": probe.get("spec")}
        try:
            got = mp.measure(reference, probe)
        except mp.MeasureError as error:
            rows.append({**row, "status": "CONFIG", "note": str(error)})
            continue
        if "expect" not in probe:
            # Đặc tả không có trị số: chỉ ghi số đo, không tính là đã kiểm chứng.
            rows.append({**row, "status": "NOSPEC", "got": got})
            continue
        ok, gap, limit = mp.judge_spec(probe, got)
        rows.append({**row, "status": "PASS" if ok else "FAIL",
                     "expect": probe["expect"], "got": got, "gap": round(gap, 2), "limit": limit})
    return rows


def write_visuals(number: int, page: dict, reference: np.ndarray, candidate: np.ndarray, out: Path) -> None:
    ref, new = reference.astype(int), candidate.astype(int)
    overlay = ((ref + new) // 2).astype(np.uint8)
    # Ảnh lệch: nền trắng, chỗ khác nhau càng nhiều càng đỏ.
    delta = np.clip(np.abs(ref - new).max(axis=2) * 3, 0, 255).astype(np.uint8)
    heat = np.dstack([np.full_like(delta, 255), 255 - delta, 255 - delta])
    for mask in page.get("masks", []):
        x0, y0, x1, y1 = mask["box"]
        overlay[y0:y1, x0:x1] = 160
        heat[y0:y1, x0:x1] = 160
    Image.fromarray(overlay).save(out / f"p{number:03d}-overlay.png")
    Image.fromarray(heat).save(out / f"p{number:03d}-diff.png")


def summarise(rows: list[dict]) -> dict[str, int]:
    return {status: sum(r["status"] == status for r in rows)
            for status in ("PASS", "FAIL", "CONFIG", "NOSPEC")}


def select_group(fixture: dict, pages: list[int], group: str) -> tuple[dict, int]:
    """Chỉ giữ điểm đo thuộc `group`. Trả về fixture đã lọc và số điểm đo bị bỏ qua."""
    selected, skipped = {"pages": {}}, 0
    for number in pages:
        page = fixture["pages"][str(number)]
        kept = [p for p in page["probes"] if group in p.get("groups", [])]
        if not kept:
            raise mp.ConfigError(f"Trang {number} không có điểm đo nào thuộc nhóm '{group}'")
        skipped += len(page["probes"]) - len(kept)
        selected["pages"][str(number)] = {**page, "probes": kept}
    return selected, skipped


def write_report(rows: list[dict], fixture: dict, title: str, out: Path, stem: str) -> dict[str, int]:
    counts = summarise(rows)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{stem}.json").write_text(
        json.dumps({"counts": counts, "rows": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    lines = [f"# {title}", "", " · ".join(f"{k}: {v}" for k, v in counts.items()), ""]
    masks = [(k, m) for k, p in fixture["pages"].items() for m in p.get("masks", [])
             if any(str(r["page"]) == k for r in rows)]
    if masks:
        lines += ["## Vùng che", ""] + [f"- Trang {k}: {m['box']}, {m['reason']} (đến {m['until']})"
                                         for k, m in masks] + [""]
    lines += ["| Trang | Điểm đo | Chỉ số | Kết quả | Chuẩn | Đo được | Lệch | Ghi chú |",
              "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        if r["status"] == "PASS":
            continue
        lines.append("| {page} | {id} | {metric} | {status} | {target} | {got} | {gap} | {note} |".format(
            **{**r, "target": r.get("expect", r.get("ref", "")), "got": r.get("got", ""),
               "gap": r.get("gap", ""), "note": r.get("note", r.get("spec") or "")}))
    (out / f"{stem}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return counts


def exit_code(counts: dict[str, int]) -> int:
    if counts["CONFIG"]:
        return mp.EXIT_CONFIG
    if counts["FAIL"]:
        return mp.EXIT_FAIL
    if not counts["PASS"]:
        return mp.EXIT_CONFIG   # không đo được gì thì không được coi là đạt
    return mp.EXIT_PASS


def load_candidates(path: Path, pages: list[int]) -> dict[int, np.ndarray]:
    if not path.is_file():
        raise mp.ConfigError(f"Không thấy bản dựng: {path}")
    if path.suffix.lower() == ".pdf":
        with pymupdf.open(path) as doc:
            if len(doc) != len(pages):
                raise mp.ConfigError(f"PDF có {len(doc)} trang nhưng --pages khai {len(pages)}")
            return {number: mp.render_pdf_page(doc, i) for i, number in enumerate(pages)}
    if len(pages) != 1:
        raise mp.ConfigError("Một ảnh chỉ ứng được với một trang")
    return {pages[0]: mp.fit_height(mp.decode_image(path), path.name)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--raw", type=Path, default=mp.RAW_PDF)
    parser.add_argument("--fixture", type=Path, default=mp.FIXTURE)
    parser.add_argument("--ref-dir", type=Path, default=mp.REF_DIR)
    parser.add_argument("--out", type=Path, default=mp.OUT_DIR)
    sub = parser.add_subparsers(dest="mode", required=True)
    sub.add_parser("spec")
    cand = sub.add_parser("candidate")
    cand.add_argument("file", type=Path)
    cand.add_argument("--pages", required=True, help="trang gốc, ví dụ 3,4")
    cand.add_argument("--only", help="chỉ đo nhóm này (ví dụ: frame); báo cáo ghi số điểm bị bỏ qua")
    args = parser.parse_args(argv)

    # Kiểm raw/ trước: ảnh cũ còn trong build/ref không được dùng thay.
    if not args.raw.is_file():
        print(f"BỎ QUA: không có tài liệu gốc ({args.raw}). Chưa đối chiếu gì.")
        return mp.EXIT_SKIP

    try:
        fixture = mp.load_fixture(args.fixture)
        if args.mode == "spec":
            pages = sorted(int(k) for k in fixture["pages"])
        else:
            pages = [int(p) for p in args.pages.split(",")]
            unknown = [p for p in pages if str(p) not in fixture["pages"]]
            if unknown:
                raise mp.ConfigError(f"Fixture không có trang {unknown}")
        refs = {n: mp.decode_image(p)
                for n, p in extract(pages, args.raw, args.ref_dir, fixture).items()}
        rows: list[dict] = []
        if args.mode == "spec":
            for number in pages:
                rows += evaluate_spec(number, fixture["pages"][str(number)], refs[number])
            counts = write_report(rows, fixture, "Đặc tả so với trang gốc", args.out, "spec-report")
        else:
            candidates = load_candidates(args.file, pages)
            scope, title = "", f"Bản dựng {args.file.name}"
            if args.only:
                fixture, skipped = select_group(fixture, pages, args.only)
                scope = f"CHỈ NHÓM '{args.only}': bỏ qua {skipped} điểm đo ngoài nhóm."
                title += f" · chỉ nhóm {args.only} (bỏ qua {skipped} điểm đo)"
            args.out.mkdir(parents=True, exist_ok=True)
            for number in pages:
                page = fixture["pages"][str(number)]
                rows += evaluate_page(number, page, refs[number], candidates[number])
                write_visuals(number, page, refs[number], candidates[number], args.out)
            counts = write_report(rows, fixture, title, args.out, "report")
            if scope:
                print(scope)
    except (mp.ConfigError, ValueError) as error:
        print(f"LỖI CẤU HÌNH: {error}")
        return mp.EXIT_CONFIG

    print(" · ".join(f"{k}: {v}" for k, v in counts.items()))
    for r in rows:
        if r["status"] in ("FAIL", "CONFIG"):
            print(f"  {r['status']:6} p{r['page']:<3} {r['id']:34} {r['metric']} "
                  f"chuẩn={r.get('expect', r.get('ref', '-'))} đo={r.get('got', '-')} {r.get('note', '')}")
    code = exit_code(counts)
    verdict = {mp.EXIT_PASS: "ĐẠT", mp.EXIT_FAIL: "KHÔNG ĐẠT", mp.EXIT_CONFIG: "LỖI CẤU HÌNH"}[code]
    print(f"Kết luận: {verdict}. Báo cáo: {args.out}")
    if args.mode == "candidate":
        print("A8 (ảnh chồng, ảnh lệch) cần người xem duyệt; không tính trong kết luận trên.")
    return code


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

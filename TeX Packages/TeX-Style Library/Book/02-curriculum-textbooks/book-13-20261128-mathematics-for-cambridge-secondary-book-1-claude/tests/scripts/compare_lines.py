"""So từng đoạn chữ của một trang dựng với trang gốc. Dùng chung cho các bài nghiệm thu trang.

Một "đoạn" là dict: page, column, slot, segment, label, window=(x0, y0, x1, y1), width (A5|A6|None),
edge ("start" | "end"), bottom (True: baseline đo theo đáy mực).
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import numpy as np
from scipy import ndimage

import build_cases
import measure_probes as mp
import measure_type as mt


def ink_bottom(image: np.ndarray, window, contrast: float = 150) -> float:
    """Đáy mực. Dùng cho đoạn không có nét thò xuống (số trang, dấu đầu dòng): cách đo theo
    hàng dày nhất không ổn định khi cả đoạn chỉ có một chữ số hoặc một hình tròn."""
    x0, y0, x1, y1 = window
    rows = np.flatnonzero(mp._ink_mask(image, {"box": list(window), "contrast": contrast}).any(axis=1))
    if rows[0] == 0 or rows[-1] == y1 - y0 - 1:
        raise mp.MeasureError("chữ chạm mép trên hoặc dưới của cửa sổ đo")
    return float(y0 + rows[-1] + 1)


# Mẩu chữ của dòng bên cạnh lọt vào khung đo: tối đa bấy nhiêu hàng.
STRAY_ROWS = 4


def drop_strays(region: np.ndarray) -> np.ndarray:
    """Tô nền lên mẩu chữ lạc: cụm hàng thấp, dính mép trên hoặc dưới, tách khỏi dòng đang đo.

    Các dòng cách nhau 24U trong khi một dòng cao ≈21U và được lệch ±2U, nên không có khung đo
    nào vừa chứa trọn dòng đang đo vừa chắc chắn không chạm dòng bên. Dòng đang đo mà chạm
    mép khung thì không bị loại, và phép đo vẫn bị từ chối như thường.
    """
    background = np.median(region.reshape(-1, 3), axis=0)
    ink = np.abs(region.astype(int) - background).sum(axis=2) > 150
    rows = np.flatnonzero(ink.any(axis=1))
    if not len(rows):
        return region
    clusters = np.split(rows, np.flatnonzero(np.diff(rows) > 1) + 1)
    main = max(range(len(clusters)), key=lambda i: ink[clusters[i]].sum())
    cleaned = region.copy()
    for i, cluster in enumerate(clusters):
        at_edge = cluster[0] == 0 or cluster[-1] == len(region) - 1
        if i != main and at_edge and len(cluster) <= STRAY_ROWS:
            # Xoá rộng thêm một hàng để bỏ cả viền khử răng cưa.
            cleaned[max(cluster[0] - 1, 0):cluster[-1] + 2] = background
    return cleaned


def isolate(image: np.ndarray, window) -> np.ndarray:
    x0, y0, x1, y1 = window
    copy = image.copy()
    copy[y0:y1, x0:x1] = drop_strays(image[y0:y1, x0:x1])
    return copy


def drop_foreign(image: np.ndarray, window, contrast: float) -> np.ndarray:
    """Tô nền lên mọi nét nằm phần lớn NGOÀI khung đo: chữ của đoạn bên, kẻ bảng, mép khung.
    Nét của đoạn đang đo, kể cả khi lệch vài px, vẫn nằm phần lớn trong khung nên được giữ."""
    x0, y0, x1, y1 = window
    reach = 40
    left, top = max(x0 - reach, 0), max(y0 - reach, 0)
    around = image[top:y1 + reach, left:x1 + reach].astype(int)
    background = np.median(image[y0:y1, x0:x1].reshape(-1, 3), axis=0)
    ink = np.abs(around - background).sum(axis=2) > contrast
    labels, count = ndimage.label(ink, structure=np.ones((3, 3)))
    inside = np.zeros_like(ink)
    inside[y0 - top:y1 - top, x0 - left:x1 - left] = True
    total = np.bincount(labels.ravel(), minlength=count + 1)
    within = np.bincount(labels[inside], minlength=count + 1)
    foreign = np.flatnonzero((within > 0) & (within < 0.5 * total))
    foreign = foreign[foreign > 0]
    if not len(foreign):
        return image
    # Xoá rộng thêm một px để bỏ cả viền khử răng cưa, nhưng không lấn vào nét được giữ.
    kill = ndimage.binary_dilation(np.isin(labels, foreign)) & inside & ~(ink & ~np.isin(labels, foreign))
    copy = image.copy()
    part = copy[top:y1 + reach, left:x1 + reach]
    part[kill] = background
    return copy


def measure_segment(image: np.ndarray, segment: dict) -> dict:
    x0, y0, x1, y1 = window = segment["window"]
    contrast = segment.get("contrast", 150)
    if segment.get("own_ink"):
        image = drop_foreign(image, window, contrast)
    image = isolate(image, window)
    box = {"box": list(window), "contrast": contrast}
    start = mp.measure_line_start(image, box)
    end = start + mp.measure_line_width(image, box)
    baseline = ink_bottom(image, window, contrast) if segment.get("bottom") else mp.measure_baseline(image, box)
    # Đoạn tự dò chứa cả nét nhạt, thứ mà phép đo độ phủ bỏ qua: đo bề rộng theo hai mép mực.
    by_coverage = segment.get("width") and not segment.get("own_ink")
    width = mt.measure_ink(image[y0:y1, x0:x1]).width if by_coverage else end - start
    return {"baseline": baseline, "start": start, "end": end, "width": width}


def compare(segments: list[dict], refs: dict, built: dict) -> list[dict]:
    rows = []
    for segment in segments:
        base = {k: segment[k] for k in ("page", "column", "slot", "segment", "label")}
        try:
            a = measure_segment(refs[segment["page"]], segment)
        except mp.MeasureError as error:
            rows.append({**base, "metric": "-", "status": "CONFIG", "note": f"trang gốc: {error}"})
            continue
        try:
            b = measure_segment(built[segment["page"]], segment)
        except mp.MeasureError as error:
            rows.append({**base, "metric": "-", "status": "FAIL", "note": f"bản dựng: {error}"})
            continue
        checks = [("A3", "baseline", mp.POSITION_TOL, None), ("A4", segment.get("edge", "start"), mp.POSITION_TOL, None)]
        if segment.get("width"):
            share = mp.WIDTH_TOL[segment["width"]] * a["width"]      # phần theo tỉ lệ, chưa áp sàn
            checks.append((segment["width"], "width", max(share, mp.WIDTH_FLOOR), share))
        for metric, key, limit, share in checks:
            gap = b[key] - a[key]
            row = {**base, "metric": metric, "status": "PASS" if abs(gap) <= limit + 1e-9 else "FAIL",
                   # Giữ đủ chữ số: làm tròn trước khi so lại từng làm đếm sai một đoạn.
                   "gap": float(gap), "limit": float(limit)}
            if share is not None:
                row["share"] = float(share)
            rows.append(row)
    return rows


def row_key(row: dict) -> tuple:
    return row["page"], row["column"], row["slot"], row["segment"], row["metric"]


def apply_exceptions(rows: list[dict], exceptions: list[dict]) -> list[tuple]:
    """Đổi FAIL thành EXCEPTION khi có ngoại lệ đúng chỗ và còn trong mức trần.

    Chỉ áp cho bề rộng (A5, A6). Trả về các ngoại lệ lỗi thời, để buộc phải xoá.
    """
    pending = {}
    for item in exceptions:
        if not item.get("reason") or not item.get("max_abs_gap"):
            raise ValueError("mỗi ngoại lệ phải có 'reason' và 'max_abs_gap'")
        pending[row_key(item)] = item
    for row in rows:
        if row["status"] != "FAIL" or row["metric"] not in ("A5", "A6"):
            continue
        item = pending.get(row_key(row))
        if item and abs(row["gap"]) <= item["max_abs_gap"]:
            row["status"] = "EXCEPTION"
            del pending[row_key(row)]
    return sorted(pending)


def check_exception_rules(check) -> None:
    def rows(gap):
        return [{"page": 3, "column": 2, "slot": 17, "segment": "number", "label": "x", "metric": "A6",
                 "status": "FAIL", "gap": gap, "limit": 2.0}]
    rule = [{"page": 3, "column": 2, "slot": 17, "segment": "number", "metric": "A6",
             "max_abs_gap": 3.2, "reason": "x"}]
    inside, outside = rows(-3.1), rows(-3.3)
    check("ngoại lệ: trong mức trần thì thành EXCEPTION, không thành PASS",
          apply_exceptions(inside, rule) == [] and inside[0]["status"] == "EXCEPTION")
    left = apply_exceptions(outside, rule)
    check("ngoại lệ: vượt mức trần thì vẫn không đạt", outside[0]["status"] == "FAIL" and len(left) == 1)
    check("ngoại lệ không còn dùng đến bị báo lỗi thời", len(apply_exceptions([], rule)) == 1)


def check_stray_rule(check) -> None:
    """Mẩu chữ lạc bị loại; dòng đang đo chạm mép vẫn bị từ chối."""
    page = np.full((60, 80, 3), 255, dtype=np.uint8)
    page[20:36, 10:60] = 0      # dòng đang đo, đáy tại 36
    page[40:42, 30:34] = 0      # mẩu đầu chữ của dòng dưới
    stray = {"window": (0, 12, 80, 42), "bottom": True}
    try:
        got = measure_segment(page, stray)["baseline"]
    except mp.MeasureError as error:
        got = str(error)
    check("mẩu chữ của dòng bên bị loại, baseline vẫn đúng", got == 36.0, str(got))
    try:
        measure_segment(page, {"window": (0, 12, 80, 36), "bottom": True})
        check("dòng đang đo chạm mép khung vẫn bị từ chối", False)
    except mp.MeasureError:
        check("dòng đang đo chạm mép khung vẫn bị từ chối", True)


def check_comparator(segments: list[dict], refs: dict, check) -> None:
    """Bộ so phải đạt khi so trang gốc với chính nó và phải báo lỗi khi ảnh bị dịch."""
    same = compare(segments, refs, refs)
    check(f"bộ so dòng: trang gốc so với chính nó đạt cả {len(same)} phép đo, lệch 0",
          all(r["status"] == "PASS" and r["gap"] == 0 for r in same))
    for axis, (dx, dy), metric in (("x", (3, 0), "A4"), ("y", (0, 3), "A3")):
        moved = {n: np.pad(a, ((dy, 0), (dx, 0), (0, 0)), mode="edge")[:a.shape[0], :a.shape[1]]
                 for n, a in refs.items()}
        members = [r for r in compare(segments, refs, moved) if r["metric"] in (metric, "-")]
        escaped = [f"p{r['page']} {r['label']} {r['segment']}" for r in members if r["status"] == "PASS"]
        check(f"bộ so dòng: dịch 3 px theo trục {axis} thì cả {len(members)} phép đo {metric} báo lỗi",
              not escaped, f"{len(escaped)} lọt: {escaped[:5]}" if escaped else "")


def source_noise(segments: list[dict], refs: dict) -> None:
    """Chuỗi giống hệt nhau in nhiều lần trên trang GỐC: độ phân tán là nhiễu của chính nguồn."""
    seen: dict[str, list[float]] = {}
    for segment in segments:
        if segment["segment"] == "title":
            x0, y0, x1, y1 = segment["window"]
            try:
                width = mt.measure_ink(refs[segment["page"]][y0:y1, x0:x1]).width
                seen.setdefault(segment["text"], []).append(width)
            except mp.MeasureError:
                pass
    repeated = [(t, w) for t, w in sorted(seen.items(), key=lambda kv: -len(kv[1])) if len(w) >= 10]
    if repeated:
        print("  Nhiễu của trang gốc (cùng một chuỗi in nhiều lần):")
    for text, widths in repeated:
        middle = float(np.median(widths))
        print(f"    «{text}» n={len(widths)}: lệch tối đa ±{max(abs(w - middle) for w in widths):.2f}U")


def judge_rows(rows: list[dict], exceptions_file: Path, report: Path, check) -> None:
    """Áp ngoại lệ, ghi báo cáo, chấm từng chỉ số và in mọi đoạn không phải PASS."""
    listed = (json.loads(exceptions_file.read_text(encoding="utf-8"))["exceptions"]
              if exceptions_file.is_file() else [])
    stale = apply_exceptions(rows, listed)
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    for metric in ("A3", "A4", "A5", "A6"):
        members = [r for r in rows if r["metric"] == metric]
        if not members:
            continue
        passed = sum(r["status"] == "PASS" for r in members)
        excepted = sum(r["status"] == "EXCEPTION" for r in members)
        gaps = sorted(abs(r["gap"]) for r in members)
        note = f", {excepted} ngoại lệ (không tính là đạt)" if excepted else ""
        check(f"từng dòng, {metric}: {passed}/{len(members)}{note}", passed + excepted == len(members),
              f"lệch trung vị {gaps[len(gaps) // 2]:.2f}U, lớn nhất {gaps[-1]:.2f}U")
    # Đoạn không đo được trên bản dựng mang chỉ số "-": nếu không chấm riêng thì nó không nằm
    # trong phép đếm nào ở trên và bài nghiệm thu vẫn đạt.
    lost = [r for r in rows if r["metric"] == "-" and r["status"] == "FAIL"]
    check("mọi đoạn đo được trên bản dựng", not lost,
          f"{len(lost)} đoạn không đo được: " + "; ".join(r["label"][:26] for r in lost[:8]) if lost else "")
    check("không có ngoại lệ lỗi thời", not stale, str(stale) if stale else "")
    broken = [r for r in rows if r["status"] == "CONFIG"]
    check("mọi cửa sổ đo được trên trang gốc", not broken, f"{len(broken)} hỏng")
    failed = [r for r in rows if r["status"] != "PASS"]   # gồm cả EXCEPTION để luôn nhìn thấy
    for r in failed[:40]:
        gap = f"{r['gap']:+.2f} ngưỡng={r['limit']:.2f}" if "gap" in r else "-"
        print(f"      {r['status']:9} p{r['page']} c{r['column']} d{r['slot']:<2} «{r['label'][:26]}» "
              f"{r['segment']:6} {r['metric']} lệch={gap} {r.get('note', '')}")
    if len(failed) > 40:
        print(f"      ... còn {len(failed) - 40} mục, xem {report}")


def compile_calibration(source: Path, text: str) -> tuple[Path, str]:
    """Nguồn chép nguyên văn nằm trong raw/calibration/, đầu ra trong build/."""
    source.write_text(text, encoding="utf-8", newline="\n")
    run = subprocess.run(stdin=subprocess.DEVNULL, args=["latexmk", "-g", source.relative_to(mp.PROJECT).as_posix()], cwd=mp.PROJECT,
                         capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
    pdf = mp.PROJECT / "build" / f"{source.stem}.pdf"
    log_path = mp.PROJECT / "build" / f"{source.stem}.log"
    log = log_path.read_text(encoding="utf-8", errors="replace") if log_path.is_file() else ""
    if run.returncode or not pdf.is_file():
        raise build_cases.BuildError("\n".join(l for l in log.splitlines() if l.startswith("!"))
                                     or run.stdout[-1500:])
    return pdf, log

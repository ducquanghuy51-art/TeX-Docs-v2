"""Đo chữ trên ảnh 1 px = 1U và dựng chữ mẫu bằng LuaLaTeX. Dùng chung cho khâu hiệu chỉnh font.

Chuỗi mẫu chép nguyên văn từ sách nằm ở raw/calibration/type-samples.json và không được commit.
"""

from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pymupdf
from scipy import ndimage

import measure_probes as mp

SAMPLES = mp.PROJECT / "raw" / "calibration" / "type-samples.json"
WORK = mp.PROJECT / "build" / "calib"

MIN_GLYPH_WIDTH = 6

# Trang dựng mẫu: 1000 x 120 U, gốc chữ tại (30, 80).
STRIP_W, STRIP_H, ORIGIN_X, BASELINE_Y = 1000, 120, 30, 80


@dataclass
class Ink:
    width: float
    cap: float          # chiều cao mực của glyph đầu tiên
    bitmap: np.ndarray  # độ phủ 0..1, cắt sát mực


def _extent(profile: np.ndarray, first: int, last: int) -> float:
    """Chiều dài dưới mức pixel: phần phủ > 0,5 cộng phần phủ lẻ ở hai đầu."""
    before = profile[first - 1] if first > 0 else 0.0
    after = profile[last + 1] if last + 1 < len(profile) else 0.0
    return float(last - first + 1 + before + after)


def measure_ink(region: np.ndarray) -> Ink:
    region = region.astype(float)
    background = np.median(region.reshape(-1, 3), axis=0)
    distance = np.abs(region - background).sum(axis=2)
    # Mức mực lấy từ riêng các điểm khác nền, để kết quả không phụ thuộc cỡ khung đo.
    inked = distance[distance > 60]
    if inked.size < 8 or np.percentile(inked, 95) < 120:
        raise mp.MeasureError("không thấy chữ trong khung đo")
    level = np.percentile(inked, 95)
    coverage = np.clip(distance / level, 0, 1)
    mask = coverage > 0.5

    # Chỉ giữ cụm hàng chính: dòng lân cận lọt vào khung đo bị loại.
    rows = np.flatnonzero(mask.any(axis=1))
    clusters = np.split(rows, np.flatnonzero(np.diff(rows) > 3) + 1)
    main = max(clusters, key=lambda c: mask[c].sum())
    top, bottom = int(main[0]), int(main[-1])
    band, band_mask = coverage[top:bottom + 1], mask[top:bottom + 1]

    columns = np.flatnonzero(band_mask.any(axis=0))
    left, right = int(columns[0]), int(columns[-1])
    if left == 0 or right == band.shape[1] - 1:
        raise mp.MeasureError("chữ chạm mép trái hoặc phải của khung đo")
    width = _extent(band.max(axis=0), left, right)

    # Glyph đầu: đoạn cột liền nhau đầu tiên. Nét mảnh (ví dụ thanh ngang chữ T) có thể
    # đứt thành mảnh vụn, nên gộp tiếp cho đến khi đủ rộng.
    ends = [int(columns[i]) for i in np.flatnonzero(np.diff(columns) > 1)] + [right]
    glyph_end = next((e for e in ends if e - left + 1 >= MIN_GLYPH_WIDTH), right)
    glyph_rows = np.flatnonzero(band_mask[:, left:glyph_end + 1].any(axis=1))
    full = np.pad(coverage[:, left:glyph_end + 1].max(axis=1), 1)
    cap = _extent(full, top + int(glyph_rows[0]) + 1, top + int(glyph_rows[-1]) + 1)
    return Ink(width, cap, band[:, left:right + 1])


def shape_score(original: Ink, candidate: Ink) -> float:
    """IoU của độ phủ sau khi đưa chữ mẫu về cùng khung với chữ gốc (1,0 = trùng khít)."""
    target = original.bitmap
    soft = ndimage.gaussian_filter(candidate.bitmap, 0.6)      # bắt chước độ nhoè JPEG
    factors = (target.shape[0] / soft.shape[0], target.shape[1] / soft.shape[1])
    resized = ndimage.zoom(soft, factors, order=1)
    pad_target, pad_resized = np.pad(target, 2), np.pad(resized, 2)
    best = 0.0
    for dy in range(-1, 2):
        for dx in range(-1, 2):
            moved = np.roll(pad_resized, (dy, dx), axis=(0, 1))
            union = np.maximum(pad_target, moved).sum()
            best = max(best, float(np.minimum(pad_target, moved).sum() / union))
    return best


def load_samples(path: Path = SAMPLES) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))["types"]


def original_inks(types: dict) -> dict:
    """{kiểu: [Ink của từng mẫu]} đo trên trang gốc."""
    cache: dict[int, np.ndarray] = {}
    result: dict[str, list[Ink]] = {}
    with pymupdf.open(mp.RAW_PDF) as doc:
        for name, spec in types.items():
            result[name] = []
            for sample in spec["samples"]:
                page = sample["page"]
                if page not in cache:
                    cache[page] = mp.fit_height(mp.decode_image(mp.raw_page_bytes(doc, page)), str(page))
                x0, y0, x1, y1 = sample["box"]
                try:
                    result[name].append(measure_ink(cache[page][y0:y1, x0:x1]))
                except mp.MeasureError as error:
                    raise mp.ConfigError(f"{name}, trang {page}, '{sample['text']}': {error}") from error
    return result


def tex_escape(text: str) -> str:
    for old, new in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"),
                     ("#", r"\#"), ("_", r"\_"), ("{", r"\{"), ("}", r"\}")):
        text = text.replace(old, new)
    return text


def render_strips(name: str, preamble: str, bodies: list[str]) -> list[np.ndarray]:
    """Mỗi phần tử của `bodies` (mã TeX chọn font + chữ) thành một dải ảnh 1 px = 1U."""
    WORK.mkdir(parents=True, exist_ok=True)
    pages = []
    for body in bodies:
        pages.append("\\AddToHookNext{shipout/foreground}{\\put(0,0){\\raisebox{-%d\\U}[0pt][0pt]{"
                     "\\hspace*{%d\\U}\\mbox{%s}}}}\\null\\clearpage" % (BASELINE_Y, ORIGIN_X, body))
    source = "\n".join([preamble, "\\begin{document}", "\\pagestyle{empty}", *pages, "\\end{document}"])
    tex = WORK / f"{name}.tex"
    tex.write_text(source, encoding="utf-8")
    run_lualatex(name)
    strips = []
    with pymupdf.open(WORK / f"{name}.pdf") as doc:
        if len(doc) != len(bodies):
            raise mp.ConfigError(f"{name}: {len(doc)} trang cho {len(bodies)} mẫu")
        for page in doc:
            zoom = STRIP_W / page.rect.width
            pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), colorspace=pymupdf.csRGB, alpha=False)
            strips.append(np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3).copy())
    return strips


def run_lualatex(name: str) -> str:
    """Biên dịch build/calib/<name>.tex. Trả về nội dung log; ném ConfigError nếu hỏng."""
    run = subprocess.run(stdin=subprocess.DEVNULL, args=["lualatex", "-interaction=nonstopmode", "-halt-on-error",
                          f"-output-directory={WORK.relative_to(mp.PROJECT).as_posix()}",
                          (WORK / f"{name}.tex").relative_to(mp.PROJECT).as_posix()],
                         cwd=mp.PROJECT, capture_output=True, text=True, encoding="utf-8",
                         errors="replace", timeout=600, env=_tex_env())
    log_path = WORK / f"{name}.log"
    log = log_path.read_text(encoding="utf-8", errors="replace") if log_path.is_file() else ""
    if run.returncode or "Missing character" in log:
        bad = [l for l in log.splitlines() if l.startswith("!") or "Missing character" in l]
        raise mp.ConfigError(f"không dựng được {name}: " + ("; ".join(bad[:5]) or run.stdout[-1500:]))
    return log


def _tex_env() -> dict:
    import os
    env = dict(os.environ)
    env["TEXINPUTS"] = os.pathsep.join(["./src//", ""])
    return env

"""Thư viện đo trên ảnh trang rộng 1104 px (1 px = 1U).

Dùng chung cho extract_refs.py, compare_pages.py và verify_harness.py.
Mọi phép đo không tìm được đối tượng, hoặc thấy đối tượng chạm mép cửa sổ đo,
đều ném MeasureError: không bao giờ trả về một số "tạm được".
"""

from __future__ import annotations

import io
import json
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image
from scipy import ndimage

PROJECT = Path(__file__).resolve().parents[2]
FIXTURE = PROJECT / "tests" / "fixtures" / "geometry.json"
RAW_PDF = PROJECT / "raw" / "Mathematics for Cambridge Secondary Book 1.pdf"
REF_DIR = PROJECT / "build" / "ref"
OUT_DIR = PROJECT / "build" / "compare"

PAGE_W = 1104
PAGE_H = 1444

EXIT_PASS, EXIT_FAIL, EXIT_CONFIG, EXIT_SKIP = 0, 1, 2, 77

# Ngưỡng nghiệm thu: mục 4 của plan-001.
POSITION_TOL = 2.0                      # A1-A4, đơn vị U
WIDTH_TOL = {"A5": 0.01, "A6": 0.03}    # tỉ lệ so với trang gốc
# Sàn dung sai bề rộng cho đoạn ngắn (plan-001, Q6): bằng ngưỡng vị trí. Cùng một chuỗi in nhiều
# lần trên trang gốc đã dao động tới ±0,76U, nên sàn 1U trước đây sát mức nhiễu của nguồn.
WIDTH_FLOOR = 2.0
COLOR_TOL = 6                           # A7, mức mỗi kênh

KIND_METRICS = {
    "edge": {"A1"},
    "run_center": {"A1"},
    "disc": {"A2"},
    "baseline": {"A3"},
    "line_start": {"A4"},
    "line_width": {"A5", "A6"},
    "color": {"A7"},
}


class MeasureError(Exception):
    """Không đo được một cách đáng tin."""


class ConfigError(Exception):
    """Fixture hoặc tham số sai."""


def hex_to_rgb(text: str) -> np.ndarray:
    text = text.lstrip("#")
    if len(text) != 6:
        raise ConfigError(f"Màu không hợp lệ: {text!r}")
    return np.array([int(text[i:i + 2], 16) for i in (0, 2, 4)], dtype=int)


def rgb_to_hex(rgb) -> str:
    return "#%02X%02X%02X" % tuple(int(round(float(v))) for v in rgb)


# ---------------------------------------------------------------- fixture

def probe_window(probe: dict) -> tuple[int, int, int, int]:
    """Cửa sổ (x0, y0, x1, y1) mà một điểm đo đọc tới."""
    if "box" in probe:
        return tuple(probe["box"])
    lo, hi, at = probe["from"], probe["to"], probe["at"]
    if probe["axis"] == "x":
        return (lo, at - 1, hi, at + 2)
    return (at - 1, lo, at + 2, hi)


def load_fixture(path: Path = FIXTURE) -> dict:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    seen: set[str] = set()
    for key, page in data["pages"].items():
        masks = page.get("masks", [])
        for mask in masks:
            if not mask.get("reason") or not mask.get("until"):
                raise ConfigError(f"Trang {key}: vùng che phải có 'reason' và 'until'")
        for probe in page["probes"]:
            pid = f"{key}:{probe['id']}"
            if pid in seen:
                raise ConfigError(f"Trùng mã điểm đo {pid}")
            seen.add(pid)
            kind = probe["kind"]
            if kind not in KIND_METRICS or probe["metric"] not in KIND_METRICS[kind]:
                raise ConfigError(f"{pid}: loại '{kind}' không đi với chỉ số {probe['metric']}")
            x0, y0, x1, y1 = probe_window(probe)
            if not (0 <= x0 < x1 <= PAGE_W and 0 <= y0 < y1 <= PAGE_H):
                raise ConfigError(f"{pid}: cửa sổ nằm ngoài trang")
            for mask in masks:
                mx0, my0, mx1, my1 = mask["box"]
                if x0 < mx1 and mx0 < x1 and y0 < my1 and my0 < y1:
                    raise ConfigError(f"{pid}: điểm đo đè lên vùng che '{mask['reason']}'")
    return data


# ---------------------------------------------------------------- nạp ảnh

def raw_page_bytes(doc: pymupdf.Document, number: int) -> bytes:
    """Ảnh quét duy nhất của trang PDF thứ `number` (đếm từ 1)."""
    images = doc[number - 1].get_images(full=True)
    if len(images) != 1:
        raise ConfigError(f"Trang {number}: cần đúng 1 ảnh, thấy {len(images)}")
    return doc.extract_image(images[0][0])["image"]


def decode_image(blob_or_path) -> np.ndarray:
    source = io.BytesIO(blob_or_path) if isinstance(blob_or_path, bytes) else blob_or_path
    with Image.open(source) as image:
        return np.array(image.convert("RGB"))


def fit_height(array: np.ndarray, label: str) -> np.ndarray:
    """Neo mép trên: cắt phần dư ở đáy. Từ chối ảnh sai tỉ lệ."""
    height, width = array.shape[:2]
    if width != PAGE_W:
        raise ConfigError(f"{label}: rộng {width}px, cần {PAGE_W}px")
    if abs(height - PAGE_H) > 5:
        raise ConfigError(f"{label}: cao {height}px, lệch tỉ lệ trang so với {PAGE_H}px")
    if height >= PAGE_H:
        return array[:PAGE_H]
    pad = np.full((PAGE_H - height, PAGE_W, 3), 255, dtype=array.dtype)
    return np.vstack([array, pad])


def render_pdf_page(doc: pymupdf.Document, index: int) -> np.ndarray:
    page = doc[index]
    zoom = PAGE_W / page.rect.width
    pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), colorspace=pymupdf.csRGB, alpha=False)
    array = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)
    # Làm tròn của bộ dựng ảnh có thể cho 1103 hoặc 1105 cột.
    if abs(pix.width - PAGE_W) == 1:
        array = array[:, :PAGE_W] if pix.width > PAGE_W else np.pad(
            array, ((0, 0), (0, 1), (0, 0)), mode="edge")
    return fit_height(array.copy(), f"trang PDF {index + 1}")


# ---------------------------------------------------------------- phép đo

def _color_mask(region: np.ndarray, color: str, tol: float) -> np.ndarray:
    return np.abs(region.astype(int) - hex_to_rgb(color)).sum(axis=-1) <= tol


def _runs(flags: np.ndarray, min_len: int) -> list[tuple[int, int]]:
    diff = np.diff(np.concatenate(([0], flags.astype(np.int8), [0])))
    return [(int(a), int(b)) for a, b in zip(np.flatnonzero(diff == 1), np.flatnonzero(diff == -1))
            if b - a >= min_len]


def _line_pixels(image: np.ndarray, probe: dict) -> np.ndarray:
    x0, y0, x1, y1 = probe_window(probe)
    region = image[y0:y1, x0:x1].astype(int)
    # Trung vị qua 3 px vuông góc để khử nhiễu JPEG.
    return np.median(region, axis=0 if probe["axis"] == "x" else 1)


def measure_edge(image: np.ndarray, probe: dict) -> float:
    line = _line_pixels(image, probe)
    runs = _runs(_color_mask(line, probe["color"], probe.get("tol", 60)), probe.get("min_run", 2))
    if not runs:
        raise MeasureError("không thấy màu cần tìm trên đường đo")
    side = probe["side"]
    if side == "first":
        position = runs[0][0]
        if position == 0:
            raise MeasureError("mép chạm đầu cửa sổ đo")
    elif side == "last":
        position = runs[-1][1]
        if position == len(line):
            raise MeasureError("mép chạm cuối cửa sổ đo")
    else:
        raise ConfigError(f"side không hợp lệ: {side}")
    return float(probe["from"] + position)


def measure_run_center(image: np.ndarray, probe: dict) -> float:
    line = _line_pixels(image, probe)
    runs = _runs(_color_mask(line, probe["color"], probe.get("tol", 90)), probe.get("min_run", 2))
    if len(runs) != 1:
        raise MeasureError(f"cần đúng 1 nét trong cửa sổ, thấy {len(runs)}")
    start, end = runs[0]
    if start == 0 or end == len(line):
        raise MeasureError("nét chạm mép cửa sổ đo")
    return probe["from"] + (start + end) / 2


def measure_disc(image: np.ndarray, probe: dict) -> dict:
    x0, y0, x1, y1 = probe["box"]
    mask = _color_mask(image[y0:y1, x0:x1], probe["color"], probe.get("tol", 90))
    labels, count = ndimage.label(mask, structure=np.ones((3, 3)))
    if not count:
        raise MeasureError("không thấy đĩa màu")
    sizes = ndimage.sum(mask, labels, range(1, count + 1))
    rows, cols = ndimage.find_objects(labels)[int(np.argmax(sizes))]
    if cols.start == 0 or rows.start == 0 or cols.stop == x1 - x0 or rows.stop == y1 - y0:
        raise MeasureError("đĩa chạm mép cửa sổ đo")
    width, height = cols.stop - cols.start, rows.stop - rows.start
    if min(width, height) < 10 or abs(width - height) > 4:
        raise MeasureError(f"vùng tìm được không phải đĩa ({width}x{height})")
    return {"cx": x0 + (cols.start + cols.stop) / 2,
            "cy": y0 + (rows.start + rows.stop) / 2,
            "d": (width + height) / 2}


def _ink_mask(image: np.ndarray, probe: dict) -> np.ndarray:
    x0, y0, x1, y1 = probe["box"]
    region = image[y0:y1, x0:x1].astype(int)
    background = np.median(region.reshape(-1, 3), axis=0)
    mask = np.abs(region - background).sum(axis=2) > probe.get("contrast", 150)
    if mask.sum() < 8:
        raise MeasureError("cửa sổ đo không có nét chữ")
    return mask


def measure_baseline(image: np.ndarray, probe: dict) -> float:
    mask = _ink_mask(image, probe)
    profile = mask.sum(axis=1)
    inked = np.flatnonzero(profile)
    if inked[0] == 0 or inked[-1] == len(profile) - 1:
        raise MeasureError("chữ chạm mép trên hoặc dưới của cửa sổ đo")
    dense = np.flatnonzero(profile >= 0.35 * profile.max())
    return float(probe["box"][1] + dense[-1] + 1)


def measure_line_start(image: np.ndarray, probe: dict) -> float:
    columns = np.flatnonzero(_ink_mask(image, probe).any(axis=0))
    if columns[0] == 0:
        raise MeasureError("chữ chạm mép trái cửa sổ đo")
    return float(probe["box"][0] + columns[0])


def measure_line_width(image: np.ndarray, probe: dict) -> float:
    mask = _ink_mask(image, probe)
    columns = np.flatnonzero(mask.any(axis=0))
    if columns[0] == 0 or columns[-1] == mask.shape[1] - 1:
        raise MeasureError("chữ chạm mép trái hoặc phải của cửa sổ đo")
    return float(columns[-1] + 1 - columns[0])


def measure_color(image: np.ndarray, probe: dict) -> str:
    x0, y0, x1, y1 = probe["box"]
    return rgb_to_hex(np.median(image[y0:y1, x0:x1].reshape(-1, 3), axis=0))


MEASURES = {
    "edge": measure_edge,
    "run_center": measure_run_center,
    "disc": measure_disc,
    "baseline": measure_baseline,
    "line_start": measure_line_start,
    "line_width": measure_line_width,
    "color": measure_color,
}


def measure(image: np.ndarray, probe: dict):
    return MEASURES[probe["kind"]](image, probe)


# ---------------------------------------------------------------- phán định

def _color_gap(a: str, b: str) -> int:
    return int(np.abs(hex_to_rgb(a) - hex_to_rgb(b)).max())


def judge(probe: dict, target, got) -> tuple[bool, float, float]:
    """So giá trị đo `got` với `target`. Trả về (đạt, độ lệch, ngưỡng)."""
    metric = probe["metric"]
    if metric == "A7":
        gap = _color_gap(target, got)
        return gap <= COLOR_TOL, float(gap), float(COLOR_TOL)
    if metric == "A2":
        gap = max(abs(got[k] - target[k]) for k in target)
        return gap <= POSITION_TOL, gap, POSITION_TOL
    gap = abs(got - target)
    if metric in WIDTH_TOL:
        limit = max(WIDTH_TOL[metric] * target, WIDTH_FLOOR)
    else:
        limit = POSITION_TOL
    return gap <= limit + 1e-9, gap, limit


def judge_spec(probe: dict, got) -> tuple[bool, float, float]:
    """So số đo trên trang gốc với trị số trong đặc tả (±2U; màu ±6 mức)."""
    expect = probe["expect"]
    if probe["metric"] == "A7":
        return judge(probe, expect, got)
    if probe["metric"] == "A2":
        gap = max(abs(got[k] - expect[k]) for k in expect)
    else:
        gap = abs(got - expect)
    return gap <= POSITION_TOL + 1e-9, gap, POSITION_TOL

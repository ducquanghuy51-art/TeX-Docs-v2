#!/usr/bin/env python3
"""Khảo sát font tự do: với mỗi ứng viên, khớp cỡ và độ giãn ngang cho từng kiểu chữ rồi chấm điểm.

Kết quả: build/calib/survey.json và bảng tóm tắt. Cần raw/ (mã 77 nếu thiếu).
"""

from __future__ import annotations

import json
import sys
from statistics import median

sys.dont_write_bytecode = True

import numpy as np
from scipy import ndimage

import measure_probes as mp
import measure_type as mt

# Ứng viên theo vai trò: nhãn -> tên file font (đều có giấy phép tự do trong TeX Live).
CANDIDATES = {
    "serif": {"TeX Gyre Termes": "texgyretermes-regular.otf"},
    "serif-bold": {"TeX Gyre Termes Bold": "texgyretermes-bold.otf"},
    "slab-bold": {"TeX Gyre Bonum Bold": "texgyrebonum-bold.otf", "Arvo Bold": "Arvo-Bold.ttf",
                  "Roboto Slab Bold": "RobotoSlab-Bold.otf", "TeX Gyre Schola Bold": "texgyreschola-bold.otf",
                  "Merriweather Bold": "Merriweather-Bold.otf", "IBM Plex Serif Bold": "IBMPlexSerif-Bold.otf",
                  "Bitter Bold": "Bitter-Bold.ttf", "Alfa Slab One": "AlphaSlabOne-Regular.otf"},
    "slab-regular": {"TeX Gyre Bonum": "texgyrebonum-regular.otf", "Arvo": "Arvo-Regular.ttf",
                     "Roboto Slab": "RobotoSlab-Regular.otf", "TeX Gyre Schola": "texgyreschola-regular.otf"},
    "sans-heavy": {"Libre Franklin ExtraBold": "LibreFranklin-ExtraBold.otf",
                   "Libre Franklin Black": "LibreFranklin-Black.otf", "Fira Sans ExtraBold": "FiraSans-ExtraBold.otf",
                   "TeX Gyre Heros Bold": "texgyreheros-bold.otf", "Source Sans Black": "SourceSansPro-Black.otf"},
    "sans-regular": {"Libre Franklin": "LibreFranklin-Regular.otf", "TeX Gyre Heros": "texgyreheros-regular.otf",
                     "Source Sans": "SourceSansPro-Regular.otf"},
    "sans-bold": {"Libre Franklin Bold": "LibreFranklin-Bold.otf", "TeX Gyre Heros Bold": "texgyreheros-bold.otf",
                  "Source Sans Bold": "SourceSansPro-Bold.otf"},
    "condensed": {"TeX Gyre Heros Condensed": "texgyreheroscn-regular.otf", "PT Sans Narrow": "PTN57F.ttf",
                  "Roboto Condensed": "RobotoCondensed-Regular.otf"},
    "rounded": {"QT VAGA Round Bold": "QTVagaRound-Bold.otf", "Comfortaa Bold": "Comfortaa-Bold.ttf"},
}
FIXED_STRETCH_ROLES = {"serif", "serif-bold"}   # Times khớp metric: không kéo giãn

PREAMBLE = r"""\documentclass{article}
\usepackage[paperwidth=%.6fmm,paperheight=%.6fmm,margin=0pt]{geometry}
\usepackage{fontspec}
\newlength\U \setlength\U{\dimexpr 210mm/1104\relax}""" % (mt.STRIP_W * 210 / 1104, mt.STRIP_H * 210 / 1104)


def body(font_file: str, size: float, stretch: float, text: str) -> str:
    return (r"\fontspec{%s}[FakeStretch=%.4f]\fontsize{%.3f\U}{%.3f\U}\selectfont %s"
            % (font_file, stretch, size, size * 1.2, mt.tex_escape(text)))


def density(ink, blur: float = 0.0) -> float:
    """Mật độ mực trong khung chữ: thước đo độ đậm nét."""
    bitmap = np.pad(ink.bitmap, 2)
    if blur:
        bitmap = ndimage.gaussian_filter(bitmap, blur)
    return float(bitmap.sum() / (ink.width * ink.cap))


def tolerance(role: str) -> float:
    return mp.WIDTH_TOL["A5" if role in FIXED_STRETCH_ROLES else "A6"]


def fit_role(role: str, label: str, font_file: str, types: dict, originals: dict) -> dict:
    """Khớp mọi kiểu chữ của một vai trò bằng một font."""
    names = [n for n, s in types.items() if s["role"] == role]
    params = {n: [float(types[n]["spec_size"]), 1.0] for n in names}
    fixed = role in FIXED_STRETCH_ROLES

    def render():
        bodies = [body(font_file, *params[n], s["text"]) for n in names for s in types[n]["samples"]]
        strips = mt.render_strips("survey", PREAMBLE, bodies)
        inks, index = {}, 0
        for n in names:
            count = len(types[n]["samples"])
            inks[n] = [mt.measure_ink(strip) for strip in strips[index:index + count]]
            index += count
        return inks

    for step in ("size", "stretch", "both", "both"):
        inks = render()
        for n in names:
            pairs = list(zip(originals[n], inks[n]))
            if fixed:
                params[n][0] *= median(o.width / c.width for o, c in pairs)
                continue
            if step in ("size", "both"):
                factor = median(o.cap / c.cap for o, c in pairs)
                params[n][0] *= factor
                # Đổi cỡ làm đổi bề rộng; bù ngay vào bước khớp độ giãn.
                params[n][1] *= median(o.width / (c.width * factor) for o, c in pairs) if step == "both" else 1.0
            else:
                params[n][1] *= median(o.width / c.width for o, c in pairs)

    inks = render()
    result = {}
    for n in names:
        samples = []
        for sample, orig, cand in zip(types[n]["samples"], originals[n], inks[n]):
            error = (cand.width - orig.width) / orig.width
            limit = max(tolerance(role), mp.WIDTH_FLOOR / orig.width)
            samples.append({"page": sample["page"], "width_error": error, "within": abs(error) <= limit + 1e-9,
                            "cap_error": (cand.cap - orig.cap) / orig.cap,
                            "shape": mt.shape_score(orig, cand),
                            "weight": density(orig) / density(cand, 0.6)})
        result[n] = {"size": params[n][0], "stretch": params[n][1], "samples": samples}
    return result


def summarise(fit: dict) -> dict:
    samples = [s for t in fit.values() for s in t["samples"]]
    return {"samples": len(samples), "within": sum(s["within"] for s in samples),
            "median_abs_width": median(abs(s["width_error"]) for s in samples),
            "shape": sum(s["shape"] for s in samples) / len(samples),
            "weight": median(s["weight"] for s in samples),
            "stretch_range": [min(t["stretch"] for t in fit.values()), max(t["stretch"] for t in fit.values())]}


def main() -> int:
    if not (mp.RAW_PDF.is_file() and mt.SAMPLES.is_file()):
        print("BỎ QUA: thiếu tài liệu gốc hoặc chuỗi mẫu trong raw/.")
        return mp.EXIT_SKIP
    types = mt.load_samples()
    originals = mt.original_inks(types)
    report: dict = {}
    neutral = None   # đối chứng: Times so Times; đặt từ vai trò đầu tiên ("serif")
    for role, fonts in CANDIDATES.items():
        report[role] = {}
        for label, font_file in fonts.items():
            try:
                fit = fit_role(role, label, font_file, types, originals)
            except (mp.ConfigError, mp.MeasureError) as error:
                print(f"{role:13} {label:28} LỖI: {error}")
                continue
            summary = summarise(fit)
            if neutral is None:
                neutral = summary["weight"]
            # >1: bản gốc đậm hơn font thế; <1: nhạt hơn. Đã trừ độ chệch của phép đo.
            summary["weight_vs_control"] = summary["weight"] / neutral
            report[role][label] = {"file": font_file, "summary": summary, "types": fit}
            print(f"{role:13} {label:28} giống {summary['shape']:.3f}  trong ngưỡng {summary['within']:>2}/"
                  f"{summary['samples']:<2}  lệch rộng trung vị {summary['median_abs_width']*100:4.1f}%  "
                  f"giãn {summary['stretch_range'][0]:.2f}..{summary['stretch_range'][1]:.2f}  "
                  f"độ đậm gốc/thế {summary['weight_vs_control']:.2f}")
    mt.WORK.mkdir(parents=True, exist_ok=True)
    (mt.WORK / "survey.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    return mp.EXIT_PASS


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

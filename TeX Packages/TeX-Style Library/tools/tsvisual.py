#!/usr/bin/env python3
"""Visual regression checker (G8 / T7) for TeX-Style Library.

    python3 tools/tsvisual.py --style <name> [--update] [--out-dir <dir>]
"""
from __future__ import annotations

import argparse
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tsrun  # noqa: E402

DPI = "72"
MIN_NON_BG_SHARE = 0.002   # 0.2%
MIN_DIFF_SHARE = 0.01      # 1.0%

PROBE_SETUP = (
    "\\ExplSyntaxOn\n"
    "\\ts_token_set_cycle:n { }\n"
    "\\ts_token_set_color:nn { accent.primary } { #EA580C }\n"
    "\\ts_token_set_color:nn { accent.secondary } { #2563EB }\n"
    "\\ts_token_set_color:nn { surface.highlight } { #DBEAFE }\n"
    "\\ExplSyntaxOff\n"
)


def read_ppm(path: Path | str) -> tuple[int, int, bytes]:
    """Read binary PPM P6 into (width, height, rgb_bytes)."""
    data = Path(path).read_bytes()
    fields: list[bytes] = []
    pos = 0
    while len(fields) < 4:
        while data[pos:pos + 1].isspace():
            pos += 1
        if data[pos:pos + 1] == b"#":
            while pos < len(data) and data[pos:pos + 1] != b"\n":
                pos += 1
            continue
        end = pos
        while end < len(data) and not data[end:end + 1].isspace():
            end += 1
        fields.append(data[pos:end])
        pos = end
    if fields[0] != b"P6":
        raise ValueError(f"Expected PPM P6, got {fields[0]!r}")
    return int(fields[1]), int(fields[2]), data[pos + 1:]


def dominant_bg(pixels: bytes) -> tuple[int, int, int]:
    """Estimate page background color from the four corner pixels."""
    if len(pixels) < 3:
        return (255, 255, 255)
    return (pixels[0], pixels[1], pixels[2])


def non_bg_share(
    pixels: bytes,
    bg: tuple[int, int, int] | None = None,
    tolerance: int = 4,
) -> float:
    """Fraction of pixels differing from background color."""
    if not pixels:
        return 0.0
    ref = bg if bg is not None else dominant_bg(pixels)
    diff = 0
    total = len(pixels) // 3
    for i in range(0, total * 3, 3):
        if (
            abs(pixels[i] - ref[0]) > tolerance
            or abs(pixels[i + 1] - ref[1]) > tolerance
            or abs(pixels[i + 2] - ref[2]) > tolerance
        ):
            diff += 1
    return diff / max(total, 1)


def diff_share(pixels_a: bytes, pixels_b: bytes, tolerance: int = 4) -> float:
    """Fraction of pixels differing between two equal-sized RGB buffers."""
    if len(pixels_a) != len(pixels_b):
        return 1.0
    diff = 0
    total = len(pixels_a) // 3
    for i in range(0, total * 3, 3):
        if (
            abs(pixels_a[i] - pixels_b[i]) > tolerance
            or abs(pixels_a[i + 1] - pixels_b[i + 1]) > tolerance
            or abs(pixels_a[i + 2] - pixels_b[i + 2]) > tolerance
        ):
            diff += 1
    return diff / max(total, 1)


def md5_file(path: Path | str) -> str:
    return hashlib.md5(Path(path).read_bytes()).hexdigest()


def parse_md5_sets(path: Path | str) -> dict[str, set[str]]:
    """Read figures.md5 -> dict {page_name: set_of_valid_md5s}."""
    result: dict[str, set[str]] = {}
    p = Path(path)
    if not p.is_file():
        return result
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 1)
        if len(parts) == 2:
            result.setdefault(parts[1].strip(), set()).add(parts[0].strip())
    return result


def format_md5_sets(entries: dict[str, set[str]]) -> str:
    lines: list[str] = []
    for name in sorted(entries):
        for digest in sorted(entries[name]):
            lines.append(f"{digest}  {name}")
    return ("\n".join(lines) + "\n") if lines else ""


def compare_pages(
    default_ppms: list[Path],
    probe_ppms: list[Path],
    default_pngs: list[Path],
    expected_md5: dict[str, set[str]],
    prefix: str,
) -> tuple[list[str], dict[str, str]]:
    """Validate blank-page, theme-sensitivity, and MD5 matching."""
    errors: list[str] = []
    entries: dict[str, str] = {}
    if not default_ppms:
        return [f"[T7] {prefix}: no rendered pages produced"], entries
    if len(default_ppms) != len(probe_ppms):
        errors.append(
            f"[T7] {prefix}: page count mismatch default={len(default_ppms)} "
            f"probe={len(probe_ppms)}"
        )

    for idx, (def_ppm, prb_ppm, def_png) in enumerate(
        zip(default_ppms, probe_ppms, default_pngs), start=1
    ):
        page_name = f"{prefix}-page-{idx:02d}.png"
        w, h, def_px = read_ppm(def_ppm)
        _, _, prb_px = read_ppm(prb_ppm)

        fg = non_bg_share(def_px)
        if fg < MIN_NON_BG_SHARE:
            errors.append(
                f"[T7] {page_name}: blank page ({w}x{h}, {fg:.2%} non-bg < 0.20%)"
            )
        changed = diff_share(def_px, prb_px)
        if changed < MIN_DIFF_SHARE:
            errors.append(
                f"[T7] {page_name}: insensitive to probe theme "
                f"({changed:.2%} changed < 1.00%)"
            )

        digest = md5_file(def_png)
        entries[page_name] = digest
        valid = expected_md5.get(page_name, set())
        if valid and digest not in valid:
            errors.append(
                f"[T7] {page_name}: md5 {digest} not in {sorted(valid)}"
            )
    return errors, entries


def _render_pdf(pdf_path: Path, out_dir: Path, stem: str) -> tuple[list[Path], list[Path]]:
    out_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["pdftoppm", "-r", DPI, str(pdf_path), str(out_dir / stem)],
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["pdftoppm", "-png", "-r", DPI, str(pdf_path), str(out_dir / stem)],
        check=True,
        capture_output=True,
    )
    ppms = sorted(out_dir.glob(f"{stem}-*.ppm"))
    pngs = sorted(out_dir.glob(f"{stem}-*.png"))
    return ppms, pngs


def _inject_probe(tex_src: str) -> str:
    marker = "\\begin{document}"
    if marker in tex_src:
        return tex_src.replace(marker, PROBE_SETUP + marker, 1)
    return PROBE_SETUP + tex_src


def check_style(
    style_name: str,
    *,
    update: bool = False,
    out_dir: Path | None = None,
    library: Path = tsrun.LIBRARY,
) -> list[str]:
    style_dir = library / "styles" / style_name
    if not style_dir.is_dir():
        return [f"visual: unknown style {style_name!r}"]

    md5_path = style_dir / "testfiles" / "figures.md5"
    expected = parse_md5_sets(md5_path)
    updated = {k: set(v) for k, v in expected.items()}
    errors: list[str] = []
    env = tsrun.tex_env(styles=[style_name], include_compute=True, library=library)

    targets = [
        ("conformance", style_dir / "examples" / "conformance.tex"),
        ("showcase", style_dir / "examples" / "showcase.tex"),
    ]
    for label, tex_file in targets:
        if not tex_file.is_file():
            continue
        tex_src = tex_file.read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            rc_d, log_d, pdf_d = tsrun.compile_lualatex(
                tpath / "def", tex_src, env=env, passes=2
            )
            if rc_d != 0 or not pdf_d.is_file():
                tail = "\n".join(log_d.splitlines()[-30:])
                errors.append(
                    f"[T7] {style_name}/{label}: default compile failed (rc={rc_d})\n{tail}"
                )
                continue
            rc_p, log_p, pdf_p = tsrun.compile_lualatex(
                tpath / "prb", _inject_probe(tex_src), env=env, passes=2
            )
            if rc_p != 0 or not pdf_p.is_file():
                tail = "\n".join(log_p.splitlines()[-30:])
                errors.append(
                    f"[T7] {style_name}/{label}: probe compile failed (rc={rc_p})\n{tail}"
                )
                continue

            def_ppms, def_pngs = _render_pdf(pdf_d, tpath / "img_def", label)
            prb_ppms, _ = _render_pdf(pdf_p, tpath / "img_prb", label)
            if out_dir is not None:
                out_dir.mkdir(parents=True, exist_ok=True)
                for idx, png in enumerate(def_pngs, start=1):
                    shutil.copy2(png, out_dir / f"{label}-page-{idx:02d}.png")

            errs, entries = compare_pages(
                def_ppms, prb_ppms, def_pngs,
                {} if update else expected,
                label,
            )
            errors.extend(errs)
            for k, v in entries.items():
                updated.setdefault(k, set()).add(v)
            _ = log_d

    if update and updated:
        md5_path.parent.mkdir(parents=True, exist_ok=True)
        md5_path.write_text(format_md5_sets(updated), encoding="utf-8")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Visual regression check for tsbook v2.")
    parser.add_argument("--style", required=True, help="Style directory name under styles/")
    parser.add_argument("--update", action="store_true", help="Update testfiles/figures.md5")
    parser.add_argument("--out-dir", default=None, help="Copy rendered PNG previews here")
    args = parser.parse_args(argv)

    out = Path(args.out_dir) if args.out_dir else None
    errors = check_style(args.style, update=args.update, out_dir=out)
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print(f"tsvisual ({args.style}): OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Isolated LuaLaTeX runner and shared path helpers for TeX-Style Library."""
from __future__ import annotations

import os
import re
import subprocess
import tomllib
from pathlib import Path
from typing import Iterable

LIBRARY: Path = Path(__file__).resolve().parents[1]
REPO_ROOT: Path = LIBRARY.parents[1]
COMPUTE_LIB: Path = REPO_ROOT / "TeX Packages" / "TeX-Compute Library"
CORE_DIR: Path = LIBRARY / "core"
STYLES_DIR: Path = LIBRARY / "styles"
TEMPLATES_DIR: Path = LIBRARY / "tools" / "templates"

_OVERFULL_HBOX_RE = re.compile(
    r"Overfull \\hbox \(([0-9]+(?:\.[0-9]+)?)pt too wide\)"
)
_UNDERFULL_VBOX_BAD_RE = re.compile(
    r"Underfull \\vbox \(badness 10000\)"
)
_WARNING_RE = re.compile(
    r"^(?:LaTeX|Package|Class)(?: [A-Za-z0-9@._-]+)? Warning:|"
    r"^Missing character:|"
    r"^pdfTeX warning|^\*\*\* Warning|^tagpdf warning",
    re.MULTILINE,
)
_ERROR_RE = re.compile(r"^!", re.MULTILINE)


def discover_styles(library: Path = LIBRARY) -> list[Path]:
    """Return all style directories containing style.toml, with 'plain' first."""
    styles_root = Path(library) / "styles"
    if not styles_root.is_dir():
        return []
    found = [
        p for p in styles_root.iterdir()
        if p.is_dir() and (p / "style.toml").is_file()
    ]
    return sorted(found, key=lambda p: (p.name != "plain", p.name))


def load_toml(path: Path) -> dict:
    """Load a UTF-8 TOML file."""
    return tomllib.loads(Path(path).read_text(encoding="utf-8"))


def load_version(library: Path = LIBRARY) -> tuple[str, str]:
    """Return (version, date) from Library/VERSION."""
    text = (Path(library) / "VERSION").read_text(encoding="utf-8").strip()
    parts = text.split()
    if len(parts) != 2:
        raise ValueError(f"VERSION must be '<semver> <YYYY-MM-DD>', got: {text!r}")
    return parts[0], parts[1]


def tex_env(
    extra_dirs: Iterable[Path | str] = (),
    *,
    include_compute: bool = False,
    library: Path = LIBRARY,
    compute_lib: Path = COMPUTE_LIB,
    styles: Iterable[str] | None = None,
) -> dict[str, str]:
    """Build an isolated environment dict with flat TEXINPUTS for LuaLaTeX."""
    dirs: list[str] = []
    lib = Path(library)
    for candidate in (
        lib / "build" / "unpacked",
        lib / "build" / "local",
        lib / "core" / "build" / "unpacked",
        lib / "core" / "build" / "local",
        lib / "core" / "src" / "lua",
    ):
        if candidate.is_dir():
            dirs.append(str(candidate))

    if styles is None:
        style_paths = discover_styles(lib)
    else:
        style_paths = [lib / "styles" / name for name in styles]
    for sp in style_paths:
        unpacked = sp / "build" / "unpacked"
        if unpacked.is_dir():
            dirs.append(str(unpacked))

    if include_compute:
        comp = Path(compute_lib)
        if comp.is_dir():
            for pkg in sorted(comp.iterdir()):
                if pkg.is_dir() and (pkg / "package.toml").is_file():
                    unpacked = pkg / "build" / "unpacked"
                    if unpacked.is_dir():
                        dirs.append(str(unpacked))

    for d in extra_dirs:
        p = Path(d)
        if p.exists():
            dirs.append(str(p))

    sep = os.pathsep
    existing = os.environ.get("TEXINPUTS", "")
    # Trailing separator ensures kpathsea continues searching default TeX Live tree.
    texinputs = sep.join(dirs + [existing]) if dirs else existing
    if dirs and not existing:
        texinputs = sep.join(dirs) + sep

    env = dict(os.environ)
    env["TEXINPUTS"] = texinputs
    env["LUAINPUTS"] = texinputs
    env["max_print_line"] = "10000"
    env["error_line"] = "254"
    env["half_error_line"] = "238"
    return env


def parse_log_issues(log_text: str, overfull_limit_pt: float = 0.5) -> dict[str, list[str]]:
    """Extract errors, warnings, bad overfull hboxes and severe underfull vboxes."""
    errors: list[str] = []
    warnings: list[str] = []
    overfull: list[str] = []
    underfull: list[str] = []

    for line in log_text.splitlines():
        if _ERROR_RE.match(line):
            errors.append(line.strip())
        elif _WARNING_RE.match(line):
            warnings.append(line.strip())
        m = _OVERFULL_HBOX_RE.search(line)
        if m and float(m.group(1)) > overfull_limit_pt:
            overfull.append(line.strip())
        if _UNDERFULL_VBOX_BAD_RE.search(line):
            underfull.append(line.strip())

    return {
        "errors": errors,
        "warnings": warnings,
        "overfull": overfull,
        "underfull": underfull,
    }


def compile_lualatex(
    work_dir: Path | str,
    tex_source: str,
    env: dict[str, str] | None = None,
    passes: int = 2,
    timeout: int = 60,
    jobname: str = "job",
) -> tuple[int, str, Path]:
    """Write job.tex into work_dir and run lualatex for the requested passes."""
    work = Path(work_dir)
    work.mkdir(parents=True, exist_ok=True)
    tex_path = work / f"{jobname}.tex"
    log_path = work / f"{jobname}.log"
    pdf_path = work / f"{jobname}.pdf"
    tex_path.write_text(tex_source, encoding="utf-8")

    cmd = [
        "lualatex",
        "-interaction=nonstopmode",
        "-halt-on-error",
        f"-jobname={jobname}",
        tex_path.name,
    ]
    run_env = env if env is not None else tex_env()
    returncode = 0
    for _ in range(max(1, passes)):
        done = subprocess.run(
            cmd,
            cwd=work,
            env=run_env,
            capture_output=True,
            timeout=timeout,
        )
        returncode = done.returncode
        if returncode != 0:
            break

    log_text = (
        log_path.read_text(encoding="utf-8", errors="replace")
        if log_path.is_file()
        else ""
    )
    return returncode, log_text, pdf_path

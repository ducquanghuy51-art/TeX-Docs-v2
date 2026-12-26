#!/usr/bin/env python3
"""Đóng gói phát hành chuẩn (.zip) cho một dự án vào thư mục dist/."""

import argparse
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST_DIR = ROOT / "dist"
INCLUDE_DIRS = ("src", "docs", "examples")
INCLUDE_FILES = ("README.md", "CHANGELOG.md", "LICENSE", "MANIFEST.md")
EXCLUDE_EXTS = {".aux", ".log", ".out", ".fls", ".fdb_latexmk", ".synctex.gz", ".xdv", ".toc"}


def package_project(proj_dir: Path, version: str) -> Path:
    if not proj_dir.is_dir():
        raise FileNotFoundError(f"Không tìm thấy dự án: {proj_dir}")

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    slug = proj_dir.name
    out_zip = DIST_DIR / f"{slug}-v{version}.zip"

    count = 0
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fn in INCLUDE_FILES:
            fp = proj_dir / fn
            if fp.is_file():
                zf.write(fp, arcname=f"{slug}/{fn}")
                count += 1

        for dname in INCLUDE_DIRS:
            dp = proj_dir / dname
            if not dp.is_dir():
                continue
            for fp in dp.rglob("*"):
                if not fp.is_file():
                    continue
                if any(p.lower() in {"build", "raw", ".git", "__pycache__"} for p in fp.parts):
                    continue
                if fp.suffix.lower() in EXCLUDE_EXTS:
                    continue
                zf.write(fp, arcname=f"{slug}/{fp.relative_to(proj_dir).as_posix()}")
                count += 1

    print(f"Đã đóng gói {count} tệp -> {out_zip}")
    return out_zip


def main() -> int:
    parser = argparse.ArgumentParser(description="Đóng gói dự án LaTeX vào dist/")
    parser.add_argument("project", help="Tên thư mục dự án (ví dụ: book-01-20261122-stewart-textbooks)")
    parser.add_argument("--version", default="1.0.0", help="Phiên bản phát hành (mặc định: 1.0.0)")
    args = parser.parse_args()

    package_project(ROOT / args.project, args.version)
    return 0


if __name__ == "__main__":
    sys.exit(main())

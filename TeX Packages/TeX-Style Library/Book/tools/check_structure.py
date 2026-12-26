#!/usr/bin/env python3
"""Kiểm tra nghiêm ngặt (Strict Mode) theo một cấu trúc chuẩn duy nhất cho mọi dự án Book."""

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_PATTERN = re.compile(r"^book-\d{2}-\d{8}-[a-z0-9-]+$")
EXPECTED_ROOT_FILES = {".gitattributes", ".gitignore", ".latexmkrc", "CHANGELOG.md", "README.md"}
EXPECTED_ROOT_DIRS = {"build", "design", "docs", "examples", "plans", "raw", "reviews", "src", "tests"}
REQUIRED_LEAF_DIRS = [
    "src/modules", "src/lua", "src/def", "src/assets",
    "docs/adr",
    "design/parts", "design/layouts",
    "plans", "reviews",
    "examples/parts", "examples/figures",
    "tests/cases", "tests/fixtures", "tests/expected", "tests/scripts",
    "build", "raw",
]
AUX_EXTS = {
    ".aux", ".log", ".out", ".fls", ".fdb_latexmk",
    ".xdv", ".toc", ".idx", ".ind", ".ilg", ".stdout", ".pubanchors"
}


def check_project(proj_dir: Path) -> list[str]:
    issues: list[str] = []
    name = proj_dir.name

    if not NAME_PATTERN.match(name):
        issues.append(f"Tên thư mục chưa đúng quy ước 'book-XX-YYYYMMDD-<slug>': {name}")

    if not (proj_dir / ".git").is_dir():
        issues.append("Thiếu thư mục .git/")

    actual_files = {p.name for p in proj_dir.iterdir() if p.is_file()}
    actual_dirs = {p.name for p in proj_dir.iterdir() if p.is_dir() and p.name != ".git"}

    missing_files = sorted(EXPECTED_ROOT_FILES - actual_files)
    extra_files = sorted(actual_files - EXPECTED_ROOT_FILES)
    missing_dirs = sorted(EXPECTED_ROOT_DIRS - actual_dirs)
    extra_dirs = sorted(actual_dirs - EXPECTED_ROOT_DIRS)

    if missing_files:
        issues.append(f"Thiếu tệp gốc: {', '.join(missing_files)}")
    if extra_files:
        issues.append(f"Thừa tệp ở gốc: {', '.join(extra_files)}")
    if missing_dirs:
        issues.append(f"Thiếu thư mục cấp 1: {', '.join(missing_dirs)}")
    if extra_dirs:
        issues.append(f"Thừa thư mục cấp 1: {', '.join(extra_dirs)}")

    missing_leaves = [d for d in REQUIRED_LEAF_DIRS if not (proj_dir / d).is_dir()]
    if missing_leaves:
        issues.append(f"Thiếu thư mục con chuẩn: {', '.join(missing_leaves)}")

    aux_leaks = 0
    for dirpath, dirnames, filenames in os.walk(proj_dir):
        rel = Path(dirpath).relative_to(proj_dir)
        parts_low = {p.lower() for p in rel.parts}
        if ".git" in parts_low or "raw" in parts_low or "build" in parts_low:
            dirnames[:] = []
            continue
        dirnames[:] = [d for d in dirnames if d.lower() not in {".git", "raw", "build", "__pycache__"}]
        for fn in filenames:
            ext = Path(fn).suffix.lower()
            if ext in AUX_EXTS or fn.endswith(".synctex.gz"):
                aux_leaks += 1
    if aux_leaks > 0:
        issues.append(f"Phát hiện {aux_leaks} tệp biên dịch tạm nằm ngoài build/")

    return issues


def main() -> int:
    projects = sorted(
        p for p in ROOT.iterdir()
        if p.is_dir() and p.name.startswith("book-")
    )
    print(f"Kiểm tra nghiêm ngặt {len(projects)} dự án tại: {ROOT}\n")

    failed = 0
    for proj in projects:
        issues = check_project(proj)
        if issues:
            failed += 1
            print(f"[WARN] {proj.name}")
            for issue in issues:
                print(f"   - {issue}")
        else:
            print(f"[PASS] {proj.name}")

    print(f"\nTổng kết: {len(projects) - failed}/{len(projects)} đạt chuẩn tuyệt đối, {failed} dự án cần lưu ý.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

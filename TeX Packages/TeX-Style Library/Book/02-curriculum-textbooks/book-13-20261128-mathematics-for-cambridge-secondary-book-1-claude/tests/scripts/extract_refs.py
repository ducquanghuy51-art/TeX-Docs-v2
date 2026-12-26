#!/usr/bin/env python3
"""Trích ảnh trang gốc từ raw/ vào build/ref/ (không bao giờ commit).

Mã thoát: 0 xong · 2 cấu hình sai hoặc sai nguồn · 77 bỏ qua vì không có raw/.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

import pymupdf
from PIL import Image

import measure_probes as mp


def extract(pages: list[int], raw: Path, out: Path, fixture: dict) -> dict[int, Path]:
    out.mkdir(parents=True, exist_ok=True)
    written: dict[int, Path] = {}
    with pymupdf.open(raw) as doc:
        for number in pages:
            blob = mp.raw_page_bytes(doc, number)
            digest = hashlib.sha256(blob).hexdigest()
            expected = fixture["pages"][str(number)].get("source_sha256")
            if expected and expected != digest:
                raise mp.ConfigError(
                    f"Trang {number}: ảnh nguồn khác bản đã dùng để lập fixture (sai file hoặc sai ấn bản)")
            array = mp.fit_height(mp.decode_image(blob), f"trang gốc {number}")
            target = out / f"p{number:03d}.png"
            Image.fromarray(array).save(target)
            written[number] = target
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, default=mp.RAW_PDF)
    parser.add_argument("--out", type=Path, default=mp.REF_DIR)
    parser.add_argument("--fixture", type=Path, default=mp.FIXTURE)
    args = parser.parse_args(argv)

    if not args.raw.is_file():
        print(f"BỎ QUA: không có tài liệu gốc ({args.raw}).")
        return mp.EXIT_SKIP
    try:
        fixture = mp.load_fixture(args.fixture)
        pages = sorted(int(k) for k in fixture["pages"])
        written = extract(pages, args.raw, args.out, fixture)
    except mp.ConfigError as error:
        print(f"LỖI CẤU HÌNH: {error}")
        return mp.EXIT_CONFIG
    print(f"Đã trích {len(written)} trang vào {args.out}")
    return mp.EXIT_PASS


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

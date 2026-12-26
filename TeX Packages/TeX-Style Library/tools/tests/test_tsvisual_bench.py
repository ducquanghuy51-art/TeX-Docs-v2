"""Unit tests for tools/tsvisual.py and tools/tsbench.py (no TeX invocation)."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tsbench  # noqa: E402
import tsvisual  # noqa: E402


def _write_ppm(path: Path, width: int, height: int, rgb: tuple[int, int, int]) -> None:
    header = f"P6\n{width} {height}\n255\n".encode("ascii")
    path.write_bytes(header + bytes(rgb) * (width * height))


class TestTsvisualBench(unittest.TestCase):
    def test_ppm_blank_and_diff(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p1 = Path(tmp) / "blank.ppm"
            p2 = Path(tmp) / "changed.ppm"
            _write_ppm(p1, 10, 10, (255, 255, 255))
            _write_ppm(p2, 10, 10, (234, 88, 12))
            w, h, px1 = tsvisual.read_ppm(p1)
            _, _, px2 = tsvisual.read_ppm(p2)
            self.assertEqual((w, h), (10, 10))
            self.assertEqual(tsvisual.non_bg_share(px1), 0.0)
            self.assertEqual(tsvisual.diff_share(px1, px2), 1.0)

    def test_md5_sets_roundtrip_multiple_digests(self) -> None:
        entries = {
            "showcase-page-01.png": {"aaa111", "bbb222"},
            "conformance-page-01.png": {"ccc333"},
        }
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "figures.md5"
            f.write_text(tsvisual.format_md5_sets(entries), encoding="utf-8")
            parsed = tsvisual.parse_md5_sets(f)
            self.assertEqual(parsed, entries)

    def test_bench_thresholds_and_regression(self) -> None:
        self.assertEqual(
            tsbench.check_thresholds({"load": 0.18, "live-block": 0.04}),
            [],
        )
        errs = tsbench.check_thresholds(
            {"load": 0.30, "book-100p": 1.20},
            baseline={"load": 0.15, "book-100p": 1.00},
        )
        self.assertTrue(any("limit" in e for e in errs))
        self.assertTrue(any("regression" in e for e in errs))


if __name__ == "__main__":
    unittest.main()

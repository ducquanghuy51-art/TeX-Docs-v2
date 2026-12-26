"""Unit tests for tools/tsgen.py (color math, WCAG validation, generation)."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tsgen  # noqa: E402
import tsrun  # noqa: E402


class TestTsgen(unittest.TestCase):
    def test_contrast_ratio_black_white(self) -> None:
        cr = tsgen.contrast_ratio("#111827", "#FFFFFF")
        self.assertAlmostEqual(cr, 17.74, delta=0.05)

    def test_print_cmyk_pure_black_for_ink_primary(self) -> None:
        c, m, y, k = tsgen.project_cmyk("#111827", "ink.primary")
        self.assertEqual((c, m, y, k), (0.0, 0.0, 0.0, 1.0))

    def test_print_cmyk_tac_limit(self) -> None:
        c, m, y, k = tsgen.project_cmyk("#1D4ED8", "accent.primary")
        self.assertLessEqual(c + m + y + k, 2.80 + 1e-6)

    def test_oklab_roundtrip(self) -> None:
        r, g, b = tsgen.parse_hex("#0B5E96")
        L, a, bk = tsgen.srgb_to_oklab(r, g, b)
        r2, g2, b2 = tsgen.oklab_to_srgb(L, a, bk)
        self.assertAlmostEqual(r, r2, delta=0.01)
        self.assertAlmostEqual(g, g2, delta=0.01)
        self.assertAlmostEqual(b, b2, delta=0.01)

    def test_dark_mode_accent_contrast(self) -> None:
        fg = tsgen.project_color_hex("#1D4ED8", "screen", "dark", "accent.primary")
        cr = tsgen.contrast_ratio(fg, "#1A202C")
        self.assertGreaterEqual(cr, 4.5)

    def test_build_outputs_clean_on_repo(self) -> None:
        outputs, errors = tsgen.build_outputs(tsrun.LIBRARY)
        self.assertEqual(errors, [])
        self.assertIn("core/src/tsbook.dtx", outputs)
        self.assertIn("core/src/tscore-api.dtx", outputs)
        self.assertIn("tsbook-schema.json", outputs)


if __name__ == "__main__":
    unittest.main()

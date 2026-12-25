"""Unit tests for tools/tscheck.py (fast static rules only, no TeX)."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tscheck  # noqa: E402
import tsrun  # noqa: E402


class TestTscheck(unittest.TestCase):
    def test_fast_passes_on_current_library(self) -> None:
        errors, elapsed = tscheck.run_fast(tsrun.LIBRARY)
        self.assertEqual(errors, [], msg="\n".join(errors))
        self.assertLess(elapsed, 1.5)

    def test_rule_A3_catches_forbidden_package(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            lib = Path(tmp)
            src = lib / "core" / "src"
            src.mkdir(parents=True)
            (src / "tscore-bad.dtx").write_text(
                "%<*code>\n%<@@=ts_bad>\n\\RequirePackage{tcolorbox}\n%</code>\n",
                encoding="utf-8",
            )
            errs = tscheck.rule_A3(lib)
            self.assertTrue(any("tcolorbox" in e for e in errs))

    def test_rule_A5_catches_explsyntaxoff_and_def(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            lib = Path(tmp)
            src = lib / "core" / "src"
            src.mkdir(parents=True)
            (src / "tscore-bad.dtx").write_text(
                "%<*code>\n%<@@=ts_bad>\n\\ExplSyntaxOff\n\\def\\foo{bar}\n%</code>\n",
                encoding="utf-8",
            )
            errs = tscheck.rule_A5(lib)
            self.assertEqual(len(errs), 2)

    def test_rule_T10_catches_bang_and_warning(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            lib = Path(tmp)
            tdir = lib / "core" / "testfiles"
            tdir.mkdir(parents=True)
            (tdir / "bad.tlg").write_text("ok\n! Error here\n", encoding="utf-8")
            (tdir / "warn.tlg").write_text("LaTeX Warning: test\n", encoding="utf-8")
            (tdir / "clean.tlg").write_text("ok\nTYPE=1\n", encoding="utf-8")
            errs = tscheck.rule_T10(lib)
            self.assertEqual(len(errs), 2)


if __name__ == "__main__":
    unittest.main()

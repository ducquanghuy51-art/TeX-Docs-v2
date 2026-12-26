"""Unit tests for tools/tsrun.py (no TeX invocation)."""
from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tsrun  # noqa: E402


class TestTsrun(unittest.TestCase):
    def test_library_paths_exist(self) -> None:
        self.assertTrue(tsrun.LIBRARY.is_dir())
        self.assertEqual(tsrun.LIBRARY.name, "TeX-Style Library")
        self.assertTrue((tsrun.LIBRARY / "VERSION").is_file())
        self.assertTrue(tsrun.COMPUTE_LIB.is_dir())

    def test_load_version(self) -> None:
        ver, date = tsrun.load_version()
        self.assertRegex(ver, r"^\d+\.\d+\.\d+$")
        self.assertRegex(date, r"^\d{4}-\d{2}-\d{2}$")

    def test_discover_styles_plain_first(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            lib = Path(tmp)
            for name in ("zebra", "plain", "alpha"):
                d = lib / "styles" / name
                d.mkdir(parents=True)
                (d / "style.toml").write_text(f'name = "{name}"\n', encoding="utf-8")
            (lib / "styles" / "not-a-style").mkdir(parents=True)
            names = [p.name for p in tsrun.discover_styles(lib)]
            self.assertEqual(names, ["plain", "alpha", "zebra"])

    def test_tex_env_sets_limits_and_paths(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            lib = Path(tmp)
            core_u = lib / "core" / "build" / "unpacked"
            core_u.mkdir(parents=True)
            plain_u = lib / "styles" / "plain" / "build" / "unpacked"
            plain_u.mkdir(parents=True)
            (lib / "styles" / "plain" / "style.toml").write_text('name = "plain"\n', encoding="utf-8")
            extra = lib / "extra"
            extra.mkdir()

            env = tsrun.tex_env([extra], library=lib)
            self.assertEqual(env["max_print_line"], "10000")
            self.assertEqual(env["error_line"], "254")
            self.assertEqual(env["half_error_line"], "238")
            parts = env["TEXINPUTS"].split(os.pathsep)
            self.assertIn(str(core_u), parts)
            self.assertIn(str(plain_u), parts)
            self.assertIn(str(extra), parts)

    def test_parse_log_issues(self) -> None:
        log = "\n".join([
            "This is LuaHBTeX, Version 1.22.0",
            "! Undefined control sequence.",
            "LaTeX Warning: Reference 'foo' undefined.",
            "Package fontspec Warning: Font not found.",
            "Overfull \\hbox (0.20pt too wide) in paragraph at lines 1--2",
            "Overfull \\hbox (1.75pt too wide) in paragraph at lines 5--6",
            "Underfull \\vbox (badness 10000) has occurred while \\output is active",
        ])
        issues = tsrun.parse_log_issues(log)
        self.assertEqual(len(issues["errors"]), 1)
        self.assertEqual(len(issues["warnings"]), 2)
        self.assertEqual(len(issues["overfull"]), 1)
        self.assertEqual(len(issues["underfull"]), 1)


if __name__ == "__main__":
    unittest.main()

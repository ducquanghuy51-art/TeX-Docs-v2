"""Unit test cho scripts/gen-ai-guides.py."""
from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("gen_ai_guides", ROOT / "scripts" / "gen-ai-guides.py")
assert SPEC and SPEC.loader
MOD = importlib.util.module_from_spec(SPEC)
sys.modules["gen_ai_guides"] = MOD
SPEC.loader.exec_module(MOD)


class GenAiGuidesTest(unittest.TestCase):
    def test_estimate_tokens_positive(self) -> None:
        self.assertGreater(MOD.estimate_tokens("hello world"), 0)

    def test_load_compute_packages_returns_9(self) -> None:
        pkgs = MOD.load_compute_packages()
        names = [d["name"] for _dir, d in pkgs]
        self.assertEqual(len(names), 9)
        self.assertIn("fastfunc", names)
        self.assertIn("fastgeo", names)
        self.assertNotIn("tccore", names)
        self.assertNotIn("fastsample", names)

    def test_style_core_auto_contains_all_55_components(self) -> None:
        block = MOD.build_style_core_auto()
        comps = MOD.load_toml(MOD.STYLE_LIB / "components.toml")["components"]
        for name in comps:
            self.assertIn(name, block, f"Thiếu thành phần {name}")

    def test_compute_card_auto_contains_prefix_and_objects(self) -> None:
        pkgs = dict((d["name"], d) for _dir, d in MOD.load_compute_packages())
        block = MOD.build_compute_card_auto(pkgs["fastfunc"])
        self.assertIn("CalcSolveFunction", block)
        self.assertIn("CalcSolveODE", block)


if __name__ == "__main__":
    unittest.main()

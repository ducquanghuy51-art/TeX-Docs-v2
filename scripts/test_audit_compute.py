"""Unit test cho scripts/audit-compute.py."""
from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("audit_compute", ROOT / "scripts" / "audit-compute.py")
assert SPEC and SPEC.loader
MOD = importlib.util.module_from_spec(SPEC)
sys.modules["audit_compute"] = MOD
SPEC.loader.exec_module(MOD)


class AuditComputeTest(unittest.TestCase):
    def test_collect_expected_api_counts_230(self) -> None:
        api = MOD.collect_expected_api()
        self.assertEqual(api["total"], 230)
        self.assertEqual(len(api["draw_commands"]), 43)
        self.assertEqual(len(api["global_commands"]), 7)
        self.assertEqual(len(api["envs"]), 10)
        self.assertEqual(len(api["packages"]), 10)

    def test_evaluate_check_modes(self) -> None:
        self.assertEqual(MOD.evaluate_check("  6  ", "6"), "PASS")
        self.assertEqual(MOD.evaluate_check("", "6"), "EMPTY")
        self.assertEqual(MOD.evaluate_check("5", "6"), "MISMATCH")
        self.assertEqual(MOD.evaluate_check("abc def", "NONEMPTY:value"), "PASS")
        self.assertEqual(MOD.evaluate_check("", "NONEMPTY:value"), "EMPTY")
        self.assertEqual(MOD.evaluate_check("{{2}{1}}{{1}{1}}", "CONTAINS:{2}{1}"), "PASS")
        self.assertEqual(MOD.evaluate_check("{{3}{1}}", "CONTAINS:{2}{1}"), "MISMATCH")

    def test_classify_draw_group_statuses(self) -> None:
        hardcoded = [
            {"theme": "audit-academic", "begin": ["begin window -3,4,-2,5"], "geom": ["curve curve x^2"]},
            {"theme": "audit-blueprint", "begin": ["begin window -3,4,-2,5"], "geom": ["curve curve x^2"]},
            {"theme": "audit-chalkboard", "begin": ["begin window -3,4,-2,5"], "geom": ["curve curve x^2"]},
        ]
        self.assertEqual(MOD.classify_draw_group(hardcoded)["status"], "HARDCODED_STUB")

        partial = [
            {"theme": "audit-academic", "begin": ["begin window -1,6,-3,3"], "geom": ["curve curve sin(x)"]},
            {"theme": "audit-blueprint", "begin": ["begin window -1,6,-2,2"], "geom": ["curve curve sin(x)"]},
            {"theme": "audit-chalkboard", "begin": ["begin window -1,6,-4,4"], "geom": ["curve curve sin(x)"]},
        ]
        self.assertEqual(MOD.classify_draw_group(partial)["status"], "PARTIAL_STUB")

        driven = [
            {"theme": "audit-academic", "begin": ["begin window -1,4,-1,5"], "geom": ["polygon line (0,0);(3,0);(0,4)"]},
            {"theme": "audit-blueprint", "begin": ["begin window -2,5,-1,3"], "geom": ["polygon line (-1,0);(4,0);(1,2)"]},
            {"theme": "audit-chalkboard", "begin": ["begin window -3,3,-3,3"], "geom": ["polygon line (-2,-2);(2,-1);(0,2)"]},
        ]
        self.assertEqual(MOD.classify_draw_group(driven)["status"], "DATA_DRIVEN")

        empty = [{"theme": "audit-academic", "begin": [], "geom": []}]
        self.assertEqual(MOD.classify_draw_group(empty)["status"], "NO_DRAW_OUTPUT")

    def test_parse_log_content_respects_expect_err(self) -> None:
        log = "\n".join([
            "AUDIT-CHECK | fastgeo | Triangle | A | area | GOT=6 | EXPECT=6",
            "AUDIT-CHECK | fastfunc | Function | A | asymptotes | GOT= | EXPECT=NONEMPTY:x=-1",
            "AUDIT-EXPECT-ERR-BEGIN | clear-check",
            "Package tccore Warning: unknown-id g1",
            "AUDIT-EXPECT-ERR-END | clear-check",
            "Package tccore Warning: real unexpected warning",
            "AUDIT-DRAW-BEGIN | GeoDrawTriangle | A | audit-academic",
            "draw begin window -1,4,-1,5",
            "draw polygon line (0,0);(3,0);(0,4)",
            "AUDIT-DRAW-END | GeoDrawTriangle | A | audit-academic",
            "AUDIT-DRAW-BEGIN | GeoDrawTriangle | B | audit-blueprint",
            "draw begin window -1,4,-1,5",
            "draw polygon line (0,0);(3,0);(0,4)",
            "AUDIT-DRAW-END | GeoDrawTriangle | B | audit-blueprint",
        ])
        parsed = MOD.parse_log_content("test", log)
        self.assertEqual(len(parsed["checks"]), 2)
        self.assertEqual(parsed["checks"][0]["status"], "PASS")
        self.assertEqual(parsed["checks"][1]["status"], "EMPTY")
        self.assertEqual(len(parsed["tccore_warnings"]), 1)
        self.assertEqual(len(parsed["expected_err_hits"]), 1)
        self.assertEqual(parsed["draws"]["GeoDrawTriangle"]["status"], "HARDCODED_STUB")

    def test_vietnamese_unknown_id_and_demo_draw_split(self) -> None:
        import json
        import tempfile

        log = "\n".join([
            "AUDIT-EXPECT-ERR-BEGIN | clear-id-check",
            "Package tccore Warning: Không có đối tượng 'csys'. Hãy tạo nó trước khi đọc.",
            "AUDIT-EXPECT-ERR-END | clear-id-check",
            "AUDIT-DRAW-BEGIN | ThemeAcademic | A | audit-academic",
            "draw begin window -1,4,-1,5",
            "draw line line (0,0);(1,1)",
            "AUDIT-DRAW-END | ThemeAcademic | A | audit-academic",
            "AUDIT-DRAW-BEGIN | LPDrawSystem | A | audit-academic",
            "draw begin window -1,4,-1,5",
            "draw line line (0,0);(1,1)",
            "AUDIT-DRAW-END | LPDrawSystem | A | audit-academic",
            "AUDIT-DRAW-BEGIN | LPDrawSystem | B | audit-blueprint",
            "draw begin window -2,3,-2,3",
            "draw line line (0,1);(2,0)",
            "AUDIT-DRAW-END | LPDrawSystem | B | audit-blueprint",
        ])
        parsed = MOD.parse_log_content("00-core-and-themes", log)
        self.assertEqual(parsed["unknown_id_in_expected"], 1)
        self.assertEqual(len(parsed["expected_err_hits"]), 1)
        self.assertEqual(parsed["draws"]["ThemeAcademic"]["status"], "HARDCODED_STUB")

        with tempfile.TemporaryDirectory() as td:
            tdir = Path(td)
            (tdir / "00-core-and-themes.log").write_text(log, encoding="utf-8")
            (tdir / "00-core-and-themes.exit").write_text("0\n", encoding="utf-8")
            out_md = tdir / "REPORT.md"
            out_json = tdir / "results.json"
            rc = MOD.analyze_build(tdir, out_md, out_json)
            self.assertEqual(rc, 0)
            data = json.loads(out_json.read_text(encoding="utf-8"))
            self.assertEqual(data["draws_analyzed"], 1)
            self.assertIn("LPDrawSystem", data["draws"])
            self.assertNotIn("ThemeAcademic", data["draws"])
            self.assertIn("ThemeAcademic", data["demo_draws"])
            self.assertIn("## 2b. Demo Theme & Override", out_md.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()

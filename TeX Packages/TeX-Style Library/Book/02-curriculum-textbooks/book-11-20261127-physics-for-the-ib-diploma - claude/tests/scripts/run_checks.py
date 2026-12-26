"""Chay moi script nghiem thu sau run_phase1.py; in dong cuoi va ma thoat cua tung script."""
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
CHECKS = ["compare.py", "check_grids.py", "compare_headers.py", "compare_rhythm.py",
          "check_behaviour.py", "compare_margin.py", "check_margin_behaviour.py",
          "compare_boxes.py", "check_box_behaviour.py",
          "compare_math.py", "check_math_behaviour.py",
          "compare_floats.py", "check_floats_behaviour.py",
          "check_marginbox.py", "compare_openers.py",
          "check_openers_behaviour.py", "compare_toc.py",
          "check_toc_behaviour.py", "compare_exam.py",
          "check_exam_behaviour.py", "compare_back.py",
          "check_back_behaviour.py", "check_names.py", "check_compat.py",
          "check_integration.py", "check_boxeq_behaviour.py", "check_tall_behaviour.py"]
bad = 0
for c in CHECKS:
    r = subprocess.run([sys.executable, c], cwd=HERE, capture_output=True, text=True,
                       errors="ignore")
    tail = [ln for ln in (r.stdout + r.stderr).splitlines() if ln.strip()][-2:]
    print("== %s -> exit %d" % (c, r.returncode))
    for ln in tail:
        print("   ", ln[:200])
    bad += r.returncode != 0
sys.exit(bad)

"""Rebuild every output of WP10 (STI institutions and public budgets).

    python empirics/code/sti_gov/run_all.py

Steps: 01 panels -> 02 estimates -> 03 report. Step 00 (GMD extract) is run by hand; its
output is committed (D-074).
"""
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = ["01_panel.py", "02_estimates.py", "03_report.py"]

if __name__ == "__main__":
    env = dict(os.environ, MPLBACKEND="Agg")
    for step in STEPS:
        print(step, flush=True)
        r = subprocess.run([sys.executable, str(HERE / step)], cwd=HERE, env=env)
        if r.returncode:
            raise SystemExit(f"{step} failed (exit {r.returncode})")
    print("done")

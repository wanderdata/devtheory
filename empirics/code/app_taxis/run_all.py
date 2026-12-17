"""Run the WP12 pipeline.

    python empirics/code/app_taxis/run_all.py [--microdata]

With --microdata, steps 1 and 2 rebuild the results from INEGI's files (not committed; pip install
pyshp pyproj pyarrow for step 1). Without it, only the comparison with WP11 and the report are rebuilt.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

if __name__ == "__main__":
    for s in (["01_prepare", "02_estimates"] if "--microdata" in sys.argv else []) + ["03_report"]:
        print(f"==== {s}", flush=True)
        subprocess.run([sys.executable, str(HERE / f"{s}.py")], check=True, cwd=HERE)

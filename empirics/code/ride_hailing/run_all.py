"""Run the WP11 pipeline.

    python empirics/code/ride_hailing/run_all.py [--microdata]

With --microdata, steps 1, 2, 2b and 2c rebuild the city aggregates from the ENOE zips fetched by
empirics/code/enoe/00_fetch.py --all-csv (not committed). Without it, the estimates, the model and
the report are rebuilt from the committed aggregates; this is what GitHub Actions does.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MICRO = ["01_extract", "02_panel", "02b_flows", "02c_histories"]
STEPS = ["03_estimates", "03b_diagnostics", "03c_searches", "03d_search_checks", "03e_histories", "03f_trends_space", "04_model", "05_report"]

if __name__ == "__main__":
    for s in (MICRO if "--microdata" in sys.argv else []) + STEPS:
        print(f"==== {s}", flush=True)
        subprocess.run([sys.executable, str(HERE / f"{s}.py")], check=True, cwd=HERE)

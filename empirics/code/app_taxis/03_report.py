"""WP12, step 3: comparison with the model of WP11 and the generated tables (results.md).

    python empirics/code/app_taxis/03_report.py

Uses only committed outputs; this is the step that GitHub Actions rebuilds.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from at_config import OUT, ROOT  # noqa: E402

SIGMAS = (1.5, 2.5, 5.0)            # values considered in WP11


def price_index_fall(share, sigma):
    """Fall in the price index of taxi rides (%) when a variety with this share of spending becomes
    available and the fare of the other does not change (CES; Feenstra 1994)."""
    return 100 * (1 - (1 - share) ** (1 / (sigma - 1)))


def table(d):
    c = d.map(lambda v: "" if pd.isna(v) else f"{v:.3f}".rstrip("0").rstrip(".") if isinstance(v, float) else str(v))
    return "\n".join(["| " + " | ".join(c.columns) + " |", "|" + "---|" * c.shape[1], *("| " + " | ".join(r) + " |" for r in c.to_numpy())])


def main():
    T = pd.read_csv(OUT / "totals.csv").set_index("measure")["est"]
    P = pd.read_csv(OUT / "propositions.csv").set_index("proposition")
    m = pd.read_csv(ROOT / "empirics" / "output" / "ride_hailing" / "model_main.csv").set_index("shock").loc["Foreign platform"]
    k = pd.read_csv(ROOT / "empirics" / "output" / "ride_hailing" / "calibration.csv").set_index("parameter")["value"]
    s = T["App share of spending on taxi trips, %"] / 100
    rows = [("App or platform fare relative to taxi fare", np.exp(P.loc["P64", "est"]), m["fare"] / (1 + m["taxi_fare_pct"] / 100))]
    taxi = (float(k["L_T"]) + m["taxi_per_1000"] / 1000 * m["jobs_share"]) * (1 + m["taxi_fare_pct"] / 100)
    plat = m["jobs_share"] * float(k["util"]) * m["fare"]
    rows.append(("App or platform share of spending on taxi rides, %", 100 * s, 100 * plat / (plat + taxi)))
    rows += [(f"Fall in the price index of rides at the observed share, sigma {v}, %", price_index_fall(s, v), np.nan) for v in SIGMAS]
    pd.DataFrame(rows, columns=["item", "survey_2017", "model_WP11"]).round(6).to_csv(OUT / "model_link.csv", index=False)
    text = ["# WP12: generated tables", "", "Written by `empirics/code/app_taxis/03_report.py`; do not edit.", ""]
    for f, t in (("propositions", "Propositions"), ("totals", "Totals and means"), ("groups", "App and other taxi trips by group"), ("grid", "Districts by socioeconomic level and transit penalty"),
                 ("model_link", "Comparison with the model of WP11"), ("regressions", "Regressions")):
        text += [f"## {t}", "", table(pd.read_csv(OUT / f"{f}.csv")), ""]
    (OUT / "results.md").write_text("\n".join(text), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())

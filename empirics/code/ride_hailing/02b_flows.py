"""WP11, step 2b: quarterly flows into and out of passenger driving by origin and destination
(plan, addendum 1).

    python empirics/code/ride_hailing/02b_flows.py

Links persons between consecutive quarters of 2010Q1-2019Q4 with the WP09 linking rule and writes
flows.csv (city x quarter; the quarter is that of the second interview).
"""
import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from rh_config import INTERIM, OUT, tindex  # noqa: E402
import enoe_link  # noqa: E402

KEY = ["cd_a", "ent", "con", "v_sel", "n_hog", "h_mud", "n_ren"]
STATES = ["F", "I", "U", "N"]            # formal, informal, unemployed, out of the labour force


def panel_module():
    spec = importlib.util.spec_from_file_location("rh_panel", Path(__file__).resolve().parent / "02_panel.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def load(y, q, pm):
    d = pd.read_parquet(INTERIM / f"q_{y}_{q}.parquet")
    f = pm.flags(d)
    d["state"] = np.select([f["formal"], f["informal"], f["unemp"]], ["F", "I", "U"], "N")
    d["driver"] = f["driver"]
    # start year of the current job (asked in first quarters): this year or the one before
    d["recent"] = d["p3r_anio"].between(y - 1, y)
    d["start_known"] = d["p3r_anio"].between(1930, y)
    return d[KEY + ["n_ent", "sex", "eda", "w", "state", "driver", "recent", "start_known"]]


def main():
    qs = [(y, q) for y in range(2010, 2020) for q in (1, 2, 3, 4)]
    if not all((INTERIM / f"q_{y}_{q}.parquet").exists() for y, q in qs):
        print("No extracts: step 2b skipped (the committed flows are used).")
        return 0
    pm, rows, diag, prev = panel_module(), [], [], None
    for y, q in qs:
        cur = load(y, q, pm)
        if prev is not None:
            m, dg = enoe_link.link(prev, cur, KEY)
            diag.append({"year": y, "q": q, **dg})
            for c, x in m.groupby("cd_a"):
                w = x["w_0"].to_numpy(float)
                d0, d1 = x["driver_0"].to_numpy(bool), x["driver_1"].to_numpy(bool)
                r = {"cd_a": int(c), "t": tindex(y, q), "n": len(x), "stay": 1000 * w[d0 & d1].sum() / w.sum()}
                for s in STATES:
                    r[f"in_{s}"] = 1000 * w[~d0 & d1 & (x["state_0"] == s).to_numpy()].sum() / w.sum()
                    r[f"out_{s}"] = 1000 * w[d0 & ~d1 & (x["state_1"] == s).to_numpy()].sum() / w.sum()
                if q == 1:                 # entries confirmed by a recent job start (audit finding 7, D-097)
                    k = ~d0 & d1 & x["recent_1"].to_numpy(bool)
                    for s in STATES:
                        r[f"rin_{s}"] = 1000 * w[k & (x["state_0"] == s).to_numpy()].sum() / w.sum()
                    r["rin_all"] = 1000 * w[k].sum() / w.sum()
                    r["entry_start_known"] = 1000 * w[~d0 & d1 & x["start_known_1"].to_numpy(bool)].sum() / w.sum()
                rows.append(r)
        prev = cur
    f = pd.DataFrame(rows)
    for k in ("in", "out"):
        f[f"{k}_all"] = f[[f"{k}_{s}" for s in STATES]].sum(axis=1)
    for s in [*STATES, "all"]:
        f[f"net_{s}"] = f[f"in_{s}"] - f[f"out_{s}"]
    f.round(6).to_csv(OUT / "flows.csv", index=False)
    pd.DataFrame(diag).round(6).to_csv(OUT / "link_diagnostics.csv", index=False)
    print(len(f), "city-quarters; match rate", round(pd.DataFrame(diag)["match_rate"].mean(), 3))
    return 0


if __name__ == "__main__":
    sys.exit(main())

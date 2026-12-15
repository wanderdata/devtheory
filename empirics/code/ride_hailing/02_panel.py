"""WP11, step 2: city x quarter aggregates and pre-entry calibration targets (plan, "Sample and
outcomes").

    python empirics/code/ride_hailing/02_panel.py

Input: quarterly extracts of step 1. Outputs (aggregates, committed): panel.csv, with one row per
city and quarter; halves.csv, the same rates computed on two random halves of the sampling units;
calibration_targets.csv.
"""
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from rh_config import INTERIM, OUT, PASSENGER, tindex  # noqa: E402

DRIVERS = {5520, 5521, 8342, 8344}      # CMO to 2012Q2, SINCO afterwards (D-092)
FREIGHT = 4840


def flags(d):
    """Indicators used by every aggregate. Persons aged 15+."""
    f = pd.DataFrame(index=d.index)
    emp = d["clase2"].eq(1)
    f["emp"], f["unemp"] = emp, d["clase2"].eq(2)
    f["formal"], f["informal"] = emp & d["emp_ppal"].eq(2), emp & d["emp_ppal"].eq(1)
    f["driver"] = emp & d["p4a"].eq(PASSENGER) & d["p3"].isin(DRIVERS)
    f["second"] = emp & d["p7c"].eq(PASSENGER) & d["p7a"].isin(DRIVERS) & ~f["driver"]
    f["ed12"] = d["anios_esc"].between(12, 30)
    f["app"] = (f["driver"] & f["ed12"]) | f["second"]
    f["own"] = d["pos_ocu"].eq(3)
    f["freight"] = emp & d["p4a"].eq(FREIGHT)
    two = (d["p4a"] // 100).fillna(0).astype(int)
    f["tradable"] = two.between(11, 21) | two.between(31, 33)
    f["formal_trad"] = f["formal"] & f["tradable"]
    f["woman"] = d["sex"].eq(2)
    h = d["hrsocup"].where(d["hrsocup"] > 0)
    inc = d["ingocup"].where(d["ingocup"] > 0)
    f["hours"], f["income"] = h, inc
    f["lnw"], f["lninc"] = np.log(inc / (h * 4.3)), np.log(inc)
    return f


def cell(d, f):
    w = d["w"].to_numpy(float)
    W = w.sum()
    rate = lambda m: 100 * w[m.to_numpy()].sum() / W
    share = lambda m, of: (100 * w[(m & of).to_numpy()].sum() / w[of.to_numpy()].sum()) if of.any() else np.nan

    def mean(x, of):
        k = (of & f[x].notna()).to_numpy()
        return float(np.average(f[x].to_numpy()[k], weights=w[k])) if k.any() else np.nan
    def sd(x, of):
        k = (of & f[x].notna()).to_numpy()
        v, u = f[x].to_numpy()[k], w[k]
        return float(np.sqrt(np.average((v - np.average(v, weights=u)) ** 2, weights=u))) if k.sum() > 1 else np.nan
    own_inf = f["informal"] & f["own"] & ~d["p4a"].between(4800, 4999)
    return {"n": len(d), "pop": W, "n_driver": int(f["driver"].sum()), "n_app": int(f["app"].sum()),
            "driver": rate(f["driver"]), "second": rate(f["second"]), "app": rate(f["app"]),
            "driver_ed12": share(f["ed12"], f["driver"]), "driver_own": share(f["own"], f["driver"]),
            "driver_hours": mean("hours", f["driver"]), "driver_lnw": mean("lnw", f["driver"]),
            "driver_lnw_lt12": mean("lnw", f["driver"] & ~f["ed12"]), "driver_lninc": mean("lninc", f["driver"]),
            "driver_lnw_sd": sd("lnw", f["driver"]),
            "driver_report": share(f["income"].notna(), f["driver"]),
            "emp": rate(f["emp"]), "formal": rate(f["formal"]), "informal": rate(f["informal"]),
            "informal_share": share(f["informal"], f["emp"]), "unemp": share(f["unemp"], f["emp"] | f["unemp"]),
            "emp_women": share(f["emp"], f["woman"]), "formal_trad": rate(f["formal_trad"]),
            "lnw": mean("lnw", f["emp"]), "lnw_own_informal": mean("lnw", own_inf),
            "freight": rate(f["freight"]), "freight_lnw": mean("lnw", f["freight"])}


def main():
    files = sorted(INTERIM.glob("q_*.parquet"), key=lambda f: tuple(map(int, f.stem.split("_")[1:])))
    if not files:
        print("No extracts: step 2 skipped (the committed panel is used).")
        return 0
    rows, halves, cal = [], [], []
    for fn in files:
        y, q = map(int, fn.stem.split("_")[1:])
        d = pd.read_parquet(fn)
        d["cd_a"] = d["cd_a"].astype(int)
        u = d["ent"].astype(int).astype(str) + "-" + d["upm"].astype(str)
        d["half"] = u.map({k: zlib.crc32(k.encode()) % 2 for k in u.unique()})
        f = flags(d)
        for c, i in d.groupby("cd_a").groups.items():
            x, g = d.loc[i], f.loc[i]
            rows.append({"cd_a": c, "year": y, "q": q, "t": tindex(y, q), **cell(x, g)})
            if 2010 <= y <= 2019:
                for h in (0, 1):
                    m = x["half"] == h
                    halves.append({"cd_a": c, "t": tindex(y, q), "half": h, **cell(x[m], g[m])})
        if (y, q) in ((2012, 3), (2012, 4), (2013, 1), (2013, 2)):
            cal.append(pd.concat([d[["cd_a", "w"]], f], axis=1))
        print(y, q, flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).sort_values(["cd_a", "t"]).round(6).to_csv(OUT / "panel.csv", index=False)
    keep = ["cd_a", "t", "half", "n", "driver", "second", "app", "driver_lnw", "emp", "formal", "informal", "emp_women",
            "unemp", "lnw_own_informal"]
    pd.DataFrame(halves)[keep].sort_values(["cd_a", "t", "half"]).round(6).to_csv(OUT / "halves.csv", index=False)
    targets(pd.concat(cal, ignore_index=True))
    return 0


def targets(x):
    """Pooled pre-entry means, 2012Q3-2013Q2, all persons 15+ in the cities of the panel."""
    w = x["w"].to_numpy(float)
    sh = lambda m: float(w[m.to_numpy()].sum() / w.sum())
    emp = x["emp"]
    act = {"F": x["formal"] & ~x["driver"], "T": x["driver"], "I": x["informal"] & ~x["driver"]}

    def inc(m):
        k = (m & x["income"].notna()).to_numpy()
        return float(np.average(x["income"].to_numpy()[k], weights=w[k]))
    yF = inc(act["F"])
    r = {"L_F": sh(act["F"]), "L_I": sh(act["I"]), "L_T": sh(act["T"]), "L_H": 1 - sh(emp),
         "x_share": sh(x["formal_trad"]) / sh(act["F"]), "y_I": inc(act["I"]) / yF, "y_T": inc(act["T"]) / yF,
         "income_F_pesos_month": yF, "driver_ed12": sh(x["driver"] & x["ed12"]) / sh(x["driver"]),
         "driver_formal": sh(x["driver"] & x["formal"]) / sh(x["driver"]),
         "driver_own": sh(x["driver"] & x["own"]) / sh(x["driver"]),
         "driver_hours": float(np.average(x.loc[x["driver"] & x["hours"].notna(), "hours"],
                                          weights=x.loc[x["driver"] & x["hours"].notna(), "w"])),
         "persons": float(len(x)), "drivers": float(x["driver"].sum())}
    pd.Series(r, name="value").rename_axis("target").round(6).to_csv(OUT / "calibration_targets.csv")


if __name__ == "__main__":
    sys.exit(main())

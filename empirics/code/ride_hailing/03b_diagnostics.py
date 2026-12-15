"""WP11, step 3b: analyses of addendum 1 to the plan, chosen after the main estimates were seen.

    python empirics/code/ride_hailing/03b_diagnostics.py

Outputs: origins.csv (effects on flows into and out of driving), origin_shares.csv,
earnings.csv, formal_diagnostics.csv.
"""
import importlib.util
import math
import sys
from pathlib import Path
from statistics import NormalDist

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import did_lib as dl  # noqa: E402
from rh_config import OUT, SEED, tindex  # noqa: E402

spec = importlib.util.spec_from_file_location("rh_est", Path(__file__).resolve().parent / "03_estimates.py")
es = importlib.util.module_from_spec(spec)
spec.loader.exec_module(es)
STATES = ["F", "I", "U", "N"]


def origins(p, recs):
    f = pd.read_csv(OUT / "flows.csv")
    cities, t, E, use = es.setup(p, recs)
    cols = [f"{k}_{s}" for k in ("in", "out", "net") for s in ["all", *STATES]]
    pans = [dl.Panel(es.wide(f, c, cities, t), E, use) for c in cols]
    stats = [dl.statistics(q) for q in pans]
    draws = dl.bootstrap(pans[0], es.REPS, SEED, extra=pans[1:])
    pre = t < tindex(2013, 3)
    ent = np.isfinite(E).any(1)
    rows = []
    for c, q, s, d in zip(cols, pans, stats, draws):
        r = es.summarise(s, d)
        rows.append({"flow": c, "base": float(np.nanmean(q.Y[ent][:, pre])), "est": r["main"][0], "se": r["main"][1],
                     "lo": r["main"][2], "hi": r["main"][3], "lead_4_1": r["lead_4_1"][0],
                     "lead_4_1_lo": r["lead_4_1"][2], "lead_4_1_hi": r["lead_4_1"][3],
                     "lead_8_5": r["lead_8_5"][0], "lead_8_5_lo": r["lead_8_5"][2], "lead_8_5_hi": r["lead_8_5"][3]})
    pd.DataFrame(rows).to_csv(OUT / "origins.csv", index=False)
    S, D = {c: s["main"] for c, s in zip(cols, stats)}, {c: d["main"] for c, d in zip(cols, draws)}
    base = {r["flow"]: r["base"] for r in rows}
    sh = []
    for s in STATES:
        lo, hi = dl.interval(D[f"in_{s}"] / D["in_all"])
        sh.append({"origin": s, "share_base_entries": base[f"in_{s}"] / base["in_all"],
                   "share_additional_entries": S[f"in_{s}"] / S["in_all"], "lo": lo, "hi": hi})
    pd.DataFrame(sh).to_csv(OUT / "origin_shares.csv", index=False)
    print(pd.DataFrame(rows).round(3).to_string(), "\n", pd.DataFrame(sh).round(3).to_string())


def origins_tenure(p, recs):
    """Entries into driving between a fourth and a first quarter whose job is reported to have begun
    in the current or the previous year. Added after the audit."""
    f = pd.read_csv(OUT / "flows.csv")
    cities, t, E, use = es.setup(p, recs)
    q1 = (t % 4 == 0) & (t > t[0])
    cols = ["rin_all", *[f"rin_{s}" for s in STATES], "in_all"]
    pans = [dl.Panel(es.wide(f, c, cities, t)[:, q1], E[:, q1], use[:, q1]) for c in cols]
    d = dl.bootstrap(pans[0], es.REPS, SEED, extra=pans[1:])
    pre, ent = t[q1] < tindex(2013, 3), np.isfinite(E).any(1)
    est = [dl.statistics(q) for q in pans]
    rows = []
    for k, c in enumerate(cols):
        lo, hi = dl.interval(d[k]["main"])
        r = {"flow": c, "base": float(np.nanmean(pans[k].Y[ent][:, pre])), "est": est[k]["main"], "lo": lo, "hi": hi}
        if c.startswith("rin_") and c != "rin_all":
            a, b = dl.interval(d[k]["main"] / d[0]["main"])
            r.update(share_base=r["base"] / rows[0]["base"], share_additional=est[k]["main"] / est[0]["main"], share_lo=a, share_hi=b)
        rows.append(r)
    pd.DataFrame(rows).to_csv(OUT / "origins_tenure.csv", index=False)
    print(pd.DataFrame(rows).round(3).to_string())


def earnings(p, recs):
    cities, t, E, use = es.setup(p, recs)
    rows = []
    for col in ("driver_lnw", "driver_lnw_lt12", "driver_lninc", "driver_lnw_sd", "driver_report"):
        pan = dl.Panel(es.wide(p, col, cities, t), E, use)
        r = es.summarise(dl.statistics(pan), dl.bootstrap(pan, es.REPS, SEED))
        base = float(np.nanmean(pan.Y[np.isfinite(E).any(1)][:, t < tindex(2013, 3)]))
        rows.append({"outcome": col, "base": base, "est": r["main"][0], "lo": r["main"][2], "hi": r["main"][3],
                     **{f"{k}{s}": r[k][i] for k in ("lead_4_1", "lead_8_5") for i, s in ((0, ""), (2, "_lo"), (3, "_hi"))}})
    d = {r["outcome"]: r for r in rows}
    share = -d["driver_report"]["est"] / d["driver_report"]["base"]
    sd = d["driver_lnw_sd"]["base"]
    z = NormalDist().inv_cdf(share)
    shift = sd * NormalDist().pdf(z) / (1 - share)
    m = d["driver_lnw"]
    # joint bootstrap: the shift is recomputed in each draw, so the interval reflects the uncertainty
    # of the reporting change as well
    A, R = (dl.Panel(es.wide(p, c, cities, t), E, use) for c in ("driver_lnw", "driver_report"))
    da, dr = dl.bootstrap(A, es.REPS, SEED, extra=[R])
    sh = np.clip(-dr["main"] / d["driver_report"]["base"], 1e-9, None)
    sf = np.array([sd * NormalDist().pdf(NormalDist().inv_cdf(v)) / (1 - v) for v in sh])
    low, high = dl.interval(da["main"] - sf), dl.interval(da["main"] + sf)
    rows.append({"outcome": "driver_lnw, extra non-reporters all from the bottom", "base": share, "est": m["est"] - shift,
                 "lo": low[0], "hi": low[1]})
    rows.append({"outcome": "driver_lnw, extra non-reporters all from the top", "base": share, "est": m["est"] + shift,
                 "lo": high[0], "hi": high[1]})
    pd.DataFrame(rows).to_csv(OUT / "earnings.csv", index=False)
    print(pd.DataFrame(rows).round(3).to_string())


def relative_to_last_year(pan):
    """Mean effect in event quarters 1-12 less the mean gap in quarters -4 to -1, with city and
    quarter effects fitted on quarters before -4 and on cities not entered."""
    E = np.nan_to_num(pan.E, nan=-9999.0)
    M = np.where(pan.use & (E < -4), pan.w, 0.0)
    a, g, _ = dl.fit_fe(pan.Y, M, np.zeros((pan.nc, pan.nt, 0)))
    R = np.where(pan.use, pan.Y - a[:, None] - g[None, :], np.nan)
    return dl.average(R, pan.E, pan.w, 1, 12) - dl.average(R, pan.E, pan.w, -4, -1)


def formal(p, recs):
    cities, t, E, use = es.setup(p, recs)
    tr = np.zeros((len(cities), len(t), len(cities)))
    for i in range(len(cities)):
        tr[i, :, i] = (t - t.mean()) / 40
    rows = []
    ent = np.isfinite(E).any(1)
    A, B = np.flatnonzero(ent), np.flatnonzero(~ent)
    for col in ("formal", "driver", "emp"):
        Y = es.wide(p, col, cities, t)
        pan = dl.Panel(Y, E, use, X=tr)
        r = es.summarise(dl.statistics(pan), dl.bootstrap(pan, es.REPS, SEED))
        rows.append({"outcome": col, "spec": "city linear trends", "est": r["main"][0], "lo": r["main"][2], "hi": r["main"][3],
                     "lead_4_1": r["lead_4_1"][0], "lead_4_1_lo": r["lead_4_1"][2], "lead_4_1_hi": r["lead_4_1"][3]})
        q = dl.Panel(Y, E, use)
        rng = np.random.default_rng(SEED)
        dr = np.array([relative_to_last_year(dl.subset(q, np.concatenate([rng.choice(A, len(A)), rng.choice(B, len(B))])))
                       for _ in range(es.REPS)])
        lo, hi = dl.interval(dr)
        rows.append({"outcome": col, "spec": "relative to the year before entry", "est": relative_to_last_year(q), "lo": lo, "hi": hi})
    pd.DataFrame(rows).to_csv(OUT / "formal_diagnostics.csv", index=False)
    print(pd.DataFrame(rows).round(3).to_string())


def main():
    p = pd.read_csv(OUT / "panel.csv")
    recs, _ = es.entry_records()
    assert math.isclose(es.T1 - es.T0 + 1, 40)
    origins(p, recs)
    origins_tenure(p, recs)
    earnings(p, recs)
    formal(p, recs)
    return 0


if __name__ == "__main__":
    sys.exit(main())

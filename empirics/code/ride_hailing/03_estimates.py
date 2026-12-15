"""WP11, step 3: effects of platform entry (pre-analysis plan).

    python empirics/code/ride_hailing/03_estimates.py

Inputs: the committed panel.csv and halves.csv and inputs/platform_entry.csv, so this step runs
without microdata. Outputs: estimates.csv, event_study.csv, robustness.csv, dose.csv, series.csv.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import did_lib as dl  # noqa: E402
from rh_config import INPUTS, OUT, SEED, tindex  # noqa: E402

REPS = 999
T0, T1 = tindex(2010, 1), tindex(2019, 4)
PRIMARY = {"driver": "P55", "driver_ed12": "P56", "driver_lnw": "P57", "formal": "P58", "emp": "P59", "emp_women": "P60"}
SECONDARY = ["app", "second", "driver_own", "driver_hours", "driver_report", "informal", "informal_share", "unemp",
             "lnw_own_informal", "lnw", "formal_trad"]
PLACEBO = ["freight", "freight_lnw"]
OIL = {18, 28}


def entry_records():
    """City -> (launch quarter, first quarter without service or None). NaN launch: never entered
    in the data."""
    e = pd.read_csv(INPUTS / "platform_entry.csv", dtype=str)

    def qt(s):
        if not isinstance(s, str) or not s:
            return np.nan
        y, m = int(s[:4]), int(s[5:7])
        return tindex(y, (m - 1) // 3 + 1)
    # a suspension in the last days of a quarter leaves that quarter in service
    out = {}
    for r in e.itertuples():
        stop = qt(r.exit)
        out[int(r.cd_a)] = (qt(r.entry), stop + 1 if np.isfinite(stop) else np.nan)
    return out, dict(zip(e["cd_a"].astype(int), e["city"]))


def build(records, t, t_last):
    """Event time (quarter 1 = first full quarter) and observations used, city x quarter. The launch
    quarter has event time 0 and is dropped; entries after t_last count as never entered."""
    E = np.full((len(records), len(t)), np.nan)
    use = np.ones_like(E, bool)
    for i, (a, stop) in enumerate(records):
        if np.isfinite(a) and a < t_last:
            E[i] = t - a
            use[i, t == a] = False
            if np.isfinite(stop):
                use[i, t >= stop] = False
        elif a == t_last:
            use[i, t == a] = False
    return E, use


def wide(p, col, cities, t):
    return p.pivot(index="cd_a", columns="t", values=col).reindex(index=cities, columns=t).to_numpy(float)


def setup(p, recs, t0=T0, t1=T1, drop=()):
    t = np.arange(t0, t1 + 1)
    full = p[p["t"].between(t0, t1)].groupby("cd_a")["t"].nunique()
    cities = [c for c in full.index[full == len(t)] if c not in drop]
    E, use = build([recs[c] for c in cities], t, t1)
    return cities, t, E, use


def summarise(s, d):
    r = {}
    for k in s:
        lo, hi = dl.interval(d[k])
        r[k] = (s[k], float(np.nanstd(d[k], ddof=1)), lo, hi)
    return r


def verdict(prop, est, lo, hi, leads_ok):
    if not leads_ok:
        return "not interpretable (pre-trend)"
    rules = {"P55": (1, 0.10), "P56": (1, 3.0), "P57": (-1, 0.05), "P58": (-1, 0.5), "P59": (1, 0.5), "P60": (1, 0.5)}
    s, thr = rules[prop]
    a, b = (lo, hi) if s > 0 else (-hi, -lo)
    return "supported" if a > 0 else "rejected" if b < thr else "inconclusive"


def main():
    p = pd.read_csv(OUT / "panel.csv")
    recs, names = entry_records()
    cities, t, E, use = setup(p, recs)
    print(len(cities), "cities;", int(np.isfinite(E).any(1).sum()), "entered")
    rows, ev, rob = [], [], []
    records = [recs[c] for c in cities]
    pre = (t < tindex(2013, 3))
    pvals = {}
    for col in [*PRIMARY, *SECONDARY, *PLACEBO]:
        Y = wide(p, col, cities, t)
        pan = dl.Panel(Y, E, use)
        s, d = dl.statistics(pan), dl.bootstrap(pan, REPS, SEED)
        r = summarise(s, d)
        leads_ok = all(r[k][2] <= 0 <= r[k][3] for k in ("lead_4_1", "lead_8_5"))
        base = float(np.nanmean(Y[np.isfinite(E).any(1)][:, pre]))
        row = {"outcome": col, "role": "primary" if col in PRIMARY else "placebo" if col in PLACEBO else "secondary",
               "proposition": PRIMARY.get(col, ""), "base": base, "est": r["main"][0], "se": r["main"][1],
               "lo": r["main"][2], "hi": r["main"][3], "mde": 2.49 * r["main"][1]}
        for k in ("year1", "year2", "year3", "lead_4_1", "lead_8_5"):
            row.update({k: r[k][0], f"{k}_lo": r[k][2], f"{k}_hi": r[k][3]})
        row["pretrend_ok"] = leads_ok
        if col in PRIMARY or col in PLACEBO:
            _, null, pv = dl.randomisation(Y, np.ones_like(Y), records, lambda en: build(en, t, T1), REPS, SEED)
            row["ri_p"] = pv
            if col in PRIMARY:
                pvals[col] = pv
                row["verdict"] = verdict(PRIMARY[col], row["est"], row["lo"], row["hi"], leads_ok)
        rows.append(row)
        ev += event_study(pan, d, col)
        print(f"{col:18s} base {base:8.3f} est {row['est']:8.3f} [{row['lo']:.3f}, {row['hi']:.3f}] leads "
              f"{row['lead_4_1']:.3f} {row['lead_8_5']:.3f} ok={leads_ok} ri={row.get('ri_p', np.nan):.3f} {row.get('verdict', '')}",
              flush=True)
    holm(rows, pvals)
    pd.DataFrame(rows).to_csv(OUT / "estimates.csv", index=False)
    pd.DataFrame(ev).to_csv(OUT / "event_study.csv", index=False)
    robustness(p, recs, rob)
    pd.DataFrame(rob).to_csv(OUT / "robustness.csv", index=False)
    dose(p, recs, names)
    series(p, cities, E)
    return 0


def holm(rows, pv):
    order = sorted(pv, key=pv.get)
    adj, run = {}, 0.0
    for i, k in enumerate(order):
        run = max(run, min(1.0, (len(order) - i) * pv[k]))
        adj[k] = run
    for r in rows:
        if r["outcome"] in adj:
            r["ri_p_holm"] = adj[r["outcome"]]


BINS = [(-12, -9), (-8, -5), (-4, -1), (1, 4), (5, 8), (9, 12)]


def event_study(pan, _, col):
    """Coefficients by year of event time: before entry from untreated observations (relative to
    more than three years before), after entry from the imputation; bootstrap intervals."""
    pre = [b for b in BINS if b[1] < 0]

    def stats(q):
        T, l = q.tau(pre)
        return np.concatenate([l, [dl.average(T, q.E, q.w, *b) for b in BINS if b[0] > 0]])
    rng = np.random.default_rng(SEED + 1)
    tr = np.isfinite(pan.E).any(1)
    A, B = np.flatnonzero(tr), np.flatnonzero(~tr)
    dr = np.array([stats(dl.subset(pan, np.concatenate([rng.choice(A, len(A)), rng.choice(B, len(B))])))
                   for _ in range(REPS)])
    est = stats(pan)
    return [{"outcome": col, "from": b[0], "to": b[1], "est": est[k], "lo": dl.interval(dr[:, k])[0],
             "hi": dl.interval(dr[:, k])[1]} for k, b in enumerate(BINS)]


def robustness(p, recs, rob):
    def run(label, setup_, w=None, X=None, shift=0):
        cities, t, E, use = setup_
        for col in PRIMARY:
            Y = wide(p, col, cities, t)
            pan = dl.Panel(Y, E, use, None if w is None else w(cities, t), None if X is None else X(cities, t))
            s, d = dl.statistics(pan), dl.bootstrap(pan, REPS, SEED)
            r = summarise(s, d)
            rob.append({"spec": label, "outcome": col, "cities": len(cities), "entered": int(np.isfinite(E).any(1).sum()),
                        "est": r["main"][0], "lo": r["main"][2], "hi": r["main"][3],
                        "lead_4_1": r["lead_4_1"][0], "lead_4_1_lo": r["lead_4_1"][2], "lead_4_1_hi": r["lead_4_1"][3]})
        print("robustness:", label, flush=True)
    pop0 = p[p["t"].between(tindex(2010, 1), tindex(2012, 4))].groupby("cd_a")["pop"].mean()
    weights = lambda c, t: np.repeat(pop0.reindex(c).to_numpy()[:, None], len(t), 1) / pop0.reindex(c).mean()
    trend = lambda c, t: ((np.log(pop0.reindex(c)) - np.log(pop0.reindex(c)).mean()).to_numpy()[:, None] * (t - t.mean())[None, :] / 40)[:, :, None]
    run("main", setup(p, recs))
    run("without Mexico City", setup(p, recs, drop={1}))
    run("sample from 2005", setup(p, recs, t0=0))
    run("weighted by population", setup(p, recs), w=weights)
    run("log population x time", setup(p, recs), X=trend)
    run("without oil cities", setup(p, recs, drop=OIL))
    run("ending 2018Q4", setup(p, recs, t1=tindex(2018, 4)))
    # placebo: entry moved 12 quarters earlier, observations from the true launch on removed
    cities, t, E, use = setup(p, recs)
    use2 = use & ~(np.nan_to_num(E, nan=-999) >= 0)
    run("placebo: entry 12 quarters earlier", (cities, t, E + 12, use2 & ~(E + 12 == 0)))


def city_effects(col, half, h, cities, t, E, use):
    """City-level mean effect over event quarters 1-12 in one half-sample."""
    Y = wide(half[half["half"] == h], col, cities, t)
    T = dl.Panel(Y, E, use).tau()
    T = np.where((np.nan_to_num(E, nan=-999) >= 1) & (np.nan_to_num(E, nan=-999) <= 12), T, np.nan)
    with np.errstate(all="ignore"):
        return np.array([np.nanmean(r) if np.isfinite(r).any() else np.nan for r in T])


def dose(p, recs, names):
    """Across entered cities, effects on labour-market outcomes against the effect on the proxy,
    with each half-sample's proxy instrumented by the other's."""
    half = pd.read_csv(OUT / "halves.csv")
    cities, t, E, use = setup(p, recs)
    x = [city_effects("app", half, h, cities, t, E, use) for h in (0, 1)]
    k = np.isfinite(x[0]) & np.isfinite(x[1])
    out, rng = [], np.random.default_rng(SEED + 2)
    boot = [rng.choice(np.flatnonzero(k), k.sum()) for _ in range(REPS)]

    def iv(y, x, i):
        num = den = 0.0
        for a, b in ((0, 1), (1, 0)):
            z = x[b][i] - x[b][i].mean()
            num += z @ (y[a][i] - y[a][i].mean())
            den += z @ (x[a][i] - x[a][i].mean())
        return num / den
    rel = float(np.corrcoef(x[0][k], x[1][k])[0, 1])
    for col in ["driver", "driver_lnw", "emp", "formal", "informal", "emp_women", "unemp", "lnw_own_informal"]:
        y = [city_effects(col, half, h, cities, t, E, use) for h in (0, 1)]
        i = np.flatnonzero(k & np.isfinite(y[0]) & np.isfinite(y[1]))
        lo, hi = dl.interval(np.array([iv(y, x, b) for b in boot]))
        out.append({"outcome": col, "slope_iv": iv(y, x, i), "lo": lo, "hi": hi, "cities": len(i), "split_half_r": rel})
    pd.DataFrame(out).to_csv(OUT / "dose.csv", index=False)
    Y = {c: dl.Panel(wide(p, c, cities, t), E, use).tau() for c in ("driver", "app", "emp", "formal")}
    m = (np.nan_to_num(E, nan=-999) >= 1) & (np.nan_to_num(E, nan=-999) <= 12)
    rows = []
    for j, c in enumerate(cities):
        a = recs[c][0]
        rows.append({"cd_a": c, "city": names[c], "entered": bool(np.isfinite(E[j]).any()),
                     "launch": "" if not np.isfinite(a) else f"{2005 + int(a) // 4}Q{int(a) % 4 + 1}",
                     **{f"effect_{v}": float(np.nanmean(np.where(m[j], T[j], np.nan))) if (m[j] & np.isfinite(T[j])).any() else np.nan
                        for v, T in Y.items()}})
    pd.DataFrame(rows).to_csv(OUT / "cities.csv", index=False)
    print(pd.DataFrame(out).round(3).to_string())


def series(p, cities, E):
    """Unweighted means by group of cities and quarter, all quarters, for figures."""
    ent = {c for c, e in zip(cities, E) if np.isfinite(e).any()}
    q = p[p["cd_a"].isin(cities)].assign(group=lambda d: np.where(d["cd_a"].isin(ent), "entered by 2019", "not entered by 2019"))
    cols = [*PRIMARY, "app", "second", "informal", "informal_share", "unemp", "freight"]
    q.groupby(["group", "year", "q", "t"])[cols].mean().reset_index().to_csv(OUT / "series.csv", index=False)


if __name__ == "__main__":
    sys.exit(main())

"""WP11, step 3c: searches for the platform's name by Mexican state (Google Trends), linked to one scale.

    python empirics/code/ride_hailing/03c_searches.py

Source: 17 unmodified downloads of 2026-12-15 in empirics/data/source/google_trends/ (D-098).
Trends compares at most five lines per download and scales each download to its own maximum, so the
32 states come in eight files that all contain Mexico City, and Mexico City links them.

Outputs (empirics/output/ride_hailing/):
  searches.csv          state x month, 2012-01 to 2026-11
  searches_links.csv    scale factor and fit of each file
  searches_arrival.csv  month of the largest rise in searches against the launch date, by state
  searches_checks.csv   summary of the comparison with launch dates and with the survey proxy

The index is a share of all searches in the state, not a number of searches: 100 is Mexico City in
July 2016. The comparisons are descriptive and were specified after the series had been seen.
"""
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from rh_config import INPUTS, OUT, ROOT, SEED  # noqa: E402
from states.gdp import STATES  # noqa: E402

SRC = ROOT / "empirics" / "data" / "source" / "google_trends"
# names used by Trends that differ from INEGI's short names in STATES
TRENDS_NAMES = {"Mexico City": 9, "State of Mexico": 15, "Michoacán": 16, "Nuevo Leon": 19, "San Luis Potosi": 24,
                "Yucatan": 31, "Querétaro": 22, "Coahuila": 5, "Veracruz": 30}
REF = 9
FIRST, LAST = "2012-01", "2026-11"     # December 2026 was incomplete on the day of the download
BELOW_ONE = 0.5                        # "<1" is a value between 0 and 1
MIN_LINK = {"rides": 10, "delivery": 1}   # months of the reference state used for the factor
COARSE = 2.0                           # one point of the file is worth more than this on the linked scale
WINDOW = 6                             # months on each side in the comparison with launch dates


def code(name):
    if name in TRENDS_NAMES:
        return TRENDS_NAMES[name]
    hit = [k for k, v in STATES.items() if v == name]
    if len(hit) != 1:
        raise ValueError(f"unknown state name: {name}")
    return hit[0]


def read(path):
    """One download: (term per column, values by month and column, mask of "<1")."""
    d = pd.read_csv(path, skiprows=2, dtype=str).set_index("Month")
    cols = [re.fullmatch(r"(.+): \((.+)\)", c).groups() for c in d.columns]
    below = d == "<1"
    v = d.mask(below, str(BELOW_ONE)).astype(float)
    months = pd.period_range(v.index[0], v.index[-1], freq="M").astype(str)
    if list(v.index) != list(months) or v.isna().any().any() or v.max().max() > 100:
        raise ValueError(f"{path.name}: months missing or values out of range")
    return [t for t, _ in cols], [code(s) for _, s in cols], v, below


def link(reference, own, floor):
    """Factor that puts a file on the reference scale: ratio of sums over months well above zero."""
    use = own.index[own >= floor]
    return reference[use].sum() / own[use].sum()


def build():
    terms, _, t, _ = read(SRC / "uber_terms_cdmx.csv")
    t.columns = terms
    refs = {"rides": t["uber -eats"], "delivery": t["uber eats"]}
    long, links = [], []
    for series, stem, label in (("rides", "uber_minus_eats_mx", "uber -eats"), ("delivery", "uber_eats_mx", "uber - eats")):
        seen = set()
        for b in range(1, 9):
            path = SRC / f"{stem}_b{b}.csv"
            terms, states, v, below = read(path)
            assert set(terms) == {label}, path.name
            v.columns = below.columns = states
            v, below = v.loc[FIRST:LAST], below.loc[FIRST:LAST]
            ref = refs[series].loc[FIRST:LAST]
            f = link(ref, v[REF], MIN_LINK[series])
            links.append({"series": series, "file": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                          "states": ";".join(str(s) for s in states if s != REF), "factor": f,
                          "reference_max_in_file": v[REF].max(), "max_abs_residual": (v[REF] * f - ref).abs().max(),
                          "coarse": f > COARSE})
            for s in states:
                if s == REF and REF in seen:
                    continue
                if s in seen:
                    raise ValueError(f"state {s} appears twice")
                seen.add(s)
                long.append(pd.DataFrame({"state": s, "month": v.index, "series": series, "value": (v[s] * f).to_numpy(),
                                          "below_one": below[s].to_numpy(), "coarse": f > COARSE}))
        assert seen == set(STATES), series
    d = pd.concat(long)
    w = d.pivot(index=["state", "month"], columns="series", values="value")
    w["rides_below_one"] = d[d.series == "rides"].set_index(["state", "month"])["below_one"]
    w["delivery_coarse"] = d[d.series == "delivery"].set_index(["state", "month"])["coarse"]
    w = w.reset_index()
    w.insert(1, "state_name", w["state"].map(STATES))
    return w[["state", "state_name", "month", "rides", "rides_below_one", "delivery", "delivery_coarse"]], pd.DataFrame(links)


def largest_rise(x):
    """Month t with the largest mean(t..t+5) - mean(t-6..t-1), July 2012 to July 2019; and that rise."""
    gain = x.rolling(WINDOW).mean().shift(-(WINDOW - 1)) - x.rolling(WINDOW).mean().shift(1)
    gain = gain.loc["2012-07":"2019-07"]
    return gain.idxmax(), gain.max()


def months(a, b):
    return (pd.Period(b, "M") - pd.Period(a, "M")).n


def launches():
    e = pd.read_csv(INPUTS / "platform_entry.csv", dtype={"states": str, "entry": str})
    e["state"] = e["states"].str.split(";").str[0].astype(int)
    return e


def arrival(w):
    first = launches().groupby("state")["entry"].min().str[:7]
    x = w.pivot(index="month", columns="state", values="rides")
    rows = []
    for s in STATES:
        t, g = largest_rise(x[s])
        e = first.get(s)
        served = isinstance(e, str) and e <= "2019-07"
        rows.append({"state": s, "state_name": STATES[s], "first_launch": e if isinstance(e, str) else "",
                     "launched_by_2019_07": served, "month_of_largest_rise": t, "rise": g,
                     "months_after_launch": months(e, t) if served else np.nan,
                     "mean_2018_2019": x.loc["2018-01":"2019-12", s].mean()})
    return pd.DataFrame(rows)


def proxy_by_state():
    """Rise of the survey proxy for app driving, 2010-2012 to 2018-2019, population-weighted over survey cities."""
    p = pd.read_csv(OUT / "panel.csv").merge(launches()[["cd_a", "state"]], on="cd_a")
    def level(a, b):
        q = p[p["year"].between(a, b)].dropna(subset=["app"])
        return (q["app"] * q["pop"]).groupby(q["state"]).sum() / q["pop"].groupby(q["state"]).sum()
    return (level(2018, 2019) - level(2010, 2012)).dropna()


def correlation(a, b, reps=1999):
    """Pearson and Spearman correlations with a 90% percentile interval for Pearson, resampling states."""
    d = pd.concat([a, b], axis=1, join="inner").dropna().to_numpy()
    rng = np.random.default_rng(SEED)
    draws = [np.corrcoef(d[rng.integers(0, len(d), len(d))].T)[0, 1] for _ in range(reps)]
    rank = pd.DataFrame(d).rank().to_numpy()
    return len(d), np.corrcoef(d.T)[0, 1], *np.nanquantile(draws, [0.05, 0.95]), np.corrcoef(rank.T)[0, 1]


def checks(w, a):
    x = w.pivot(index="month", columns="state", values="rides")
    _, _, t, _ = read(SRC / "uber_terms_cdmx.csv")
    t.columns = ["rides", "all", "delivery"]
    pre, post = t.loc[:"2016-08"], t.loc["2016-10":"2019-12"]
    rows = [("exclusion operator: mean of all minus rides, Mexico City, to 2016-08", (pre["all"] - pre["rides"]).mean(), len(pre)),
            ("exclusion operator: mean of all minus rides, 2016-10 to 2019-12", (post["all"] - post["rides"]).mean(), len(post)),
            ("exclusion operator: mean of delivery, 2016-10 to 2019-12", post["delivery"].mean(), len(post))]
    s = a[a["launched_by_2019_07"] & (a["state"] != 15)]     # the State of Mexico shares Mexico City's market
    lag = s["months_after_launch"]
    rows += [("timing: median months from launch to the largest rise", lag.median(), len(s)),
             ("timing: states with the largest rise within 3 months of launch", (lag.abs() <= 3).sum(), len(s)),
             ("timing: states with the largest rise within 6 months of launch", (lag.abs() <= 6).sum(), len(s)),
             ("size: median largest rise, states with a launch by 2019-07", s["rise"].median(), len(s))]
    u = a[~a["launched_by_2019_07"]]
    rows += [("size: median largest rise, states without a launch by 2019-07", u["rise"].median(), len(u)),
             ("size: largest rise among states without a launch by 2019-07", u["rise"].max(), len(u))]
    for name, st, m in (("suspension, Quintana Roo, 2017-12", 23, "2017-12"), ("return, Quintana Roo, 2019-06", 23, "2019-06"),
                        ("withdrawal, Campeche, 2017-12", 4, "2017-12"), ("blocked launch, Durango, 2016-08", 10, "2016-08"),
                        ("launch, Durango, 2019-04", 10, "2019-04")):
        k = list(x.index).index(m)
        before, after = x[st].iloc[k - WINDOW:k].mean(), x[st].iloc[k + 1:k + 1 + WINDOW].mean()
        rows += [(f"{name}: mean of 6 months before", before, WINDOW), (f"{name}: mean of 6 months after", after, WINDOW)]
    p = proxy_by_state().drop(15, errors="ignore").rename("proxy")
    m = a.set_index("state")["mean_2018_2019"]
    served = set(s["state"])
    for lab, q in (("all states", p), ("states with a launch by 2019-07", p[p.index.isin(served)])):
        n, r, lo, hi, rho = correlation(q, m)
        rows += [(f"proxy: Pearson correlation, {lab}", r, n), (f"proxy: 5th percentile, {lab}", lo, n),
                 (f"proxy: 95th percentile, {lab}", hi, n), (f"proxy: Spearman correlation, {lab}", rho, n)]
    return pd.DataFrame(rows, columns=["check", "value", "n"])


def main():
    w, links = build()
    a = arrival(w)
    c = checks(w, a)
    for d, f in ((w, "searches"), (links, "searches_links"), (a, "searches_arrival"), (c, "searches_checks")):
        d.round(6).to_csv(OUT / f"{f}.csv", index=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())

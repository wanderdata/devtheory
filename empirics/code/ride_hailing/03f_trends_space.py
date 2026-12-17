"""WP11, step 3f: departures from parallel trends and checks of space (addendum 4 to the plan, D-105).

    python empirics/code/ride_hailing/03f_trends_space.py

Outputs (empirics/output/ride_hailing/): trend_bounds.csv, space_checks.csv, moran.csv, map_cities.csv
"""
import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import did_lib as dl  # noqa: E402
from rh_config import INPUTS, OUT, SEED  # noqa: E402

spec = importlib.util.spec_from_file_location("rh_est", Path(__file__).resolve().parent / "03_estimates.py")
es = importlib.util.module_from_spec(spec)
spec.loader.exec_module(es)

YEARS = [(-12, -9), (-8, -5), (-4, -1)]
M_GRID = np.round(np.arange(0, 10.01, 0.05), 2)
NORTH = {2, 3, 26, 8, 5, 19, 28, 10, 25}
SOUTH = {12, 20, 7}


def relative(pan):
    """Mean effect of event quarters 1-12 measured from the year before entry, and D, the largest change
    between consecutive years before entry. City and quarter effects and the gaps of the three years
    before entry are fitted together on untreated observations, so effects and gaps share a reference."""
    E = np.nan_to_num(pan.E, nan=-9999.0)
    L = np.stack([((E >= a) & (E <= b)).astype(float) for a, b in YEARS], axis=2)
    a, g, s = dl.fit_fe(pan.Y, np.where(pan.use & (E < 0), pan.w, 0.0), L)
    T = np.where((E >= 0) & pan.use, pan.Y - a[:, None] - g[None, :], np.nan)
    return dl.average(T, pan.E, pan.w, 1, 12) - s[2], max(abs(s[1] - s[0]), abs(s[2] - s[1]))


def bounds(est, D, draws, M):
    """90% interval of the identified set when the gap may change by up to M x D a year: the lower
    quantile of (effect - 2MD) and the upper quantile of (effect + 2MD)."""
    e, d = draws[:, 0], draws[:, 1]
    return est - 2 * M * D, est + 2 * M * D, np.nanquantile(e - 2 * M * d, 0.05), np.nanquantile(e + 2 * M * d, 0.95)


def km(lat, lon):
    la, lo = np.radians(lat), np.radians(lon)
    h = np.sin((la[:, None] - la) / 2) ** 2 + np.cos(la[:, None]) * np.cos(la) * np.sin((lo[:, None] - lo) / 2) ** 2
    return 6371 * 2 * np.arcsin(np.sqrt(h))


def groups(D, limit):
    """Connected groups of cities linked by distances up to the limit (km)."""
    g = np.arange(len(D))
    for i in range(len(D)):
        for j in range(len(D)):
            if D[i, j] <= limit:
                g[g == g[j]] = g[i]
    return np.unique(g, return_inverse=True)[1]


def group_bootstrap(pan, g, reps, seed):
    """Bootstrap that draws groups of nearby cities. Draws without both kinds of city are redrawn."""
    rng = np.random.default_rng(seed)
    ever, k, out = np.isfinite(pan.E).any(1), g.max() + 1, []
    while len(out) < reps:
        i = np.concatenate([np.flatnonzero(g == c) for c in rng.choice(k, k)])
        if ever[i].any() and (~ever[i]).any():
            out.append(dl.statistics(dl.subset(pan, i)))
    return {s: np.array([d[s] for d in out]) for s in out[0]}


def moran(x, D, perms, seed):
    W = 1 / np.where(D > 0, D, np.inf)
    z = x - x.mean()
    stat = lambda v: len(v) / W.sum() * (v @ W @ v) / (v @ v)
    rng = np.random.default_rng(seed)
    obs, null = stat(z), np.array([stat(rng.permutation(z)) for _ in range(perms)])
    return obs, -1 / (len(z) - 1), (1 + (np.abs(null - null.mean()) >= abs(obs - null.mean())).sum()) / (perms + 1)


def main():
    p = pd.read_csv(OUT / "panel.csv")
    recs, names = es.entry_records()
    geo = pd.read_csv(INPUTS / "city_coordinates.csv").set_index("cd_a")
    cities, t, E, use = es.setup(p, recs)
    ever = np.isfinite(E).any(1)
    cs = np.array(cities)
    D = km(geo.loc[cities, "lat"].to_numpy(), geo.loc[cities, "lon"].to_numpy())
    ent = geo.loc[cities, "ent"].to_numpy()
    near = cs[~ever & (np.where(ever[None, :], D, np.inf).min(1) <= 100)]
    g = groups(D, 150)

    trend = []
    for col in es.PRIMARY:
        pan = dl.Panel(es.wide(p, col, cities, t), E, use)
        est, d = relative(pan)
        rng = np.random.default_rng(SEED)
        A, B = np.flatnonzero(ever), np.flatnonzero(~ever)
        dr = np.array([relative(dl.subset(pan, np.concatenate([rng.choice(A, len(A)), rng.choice(B, len(B))]))) for _ in range(es.REPS)])
        zero = [m for m in M_GRID if bounds(est, d, dr, m)[2] <= 0 <= bounds(est, d, dr, m)[3]]
        for m in (0.0, 0.5, 1.0, 2.0):
            lo, hi, a, b = bounds(est, d, dr, m)
            trend.append({"outcome": col, "M": m, "est": est, "largest_change_before": d, "bound_low": lo, "bound_high": hi, "lo": a, "hi": b,
                          "smallest_M_with_zero": zero[0] if zero else np.nan})
    trend = pd.DataFrame(trend)
    trend.to_csv(OUT / "trend_bounds.csv", index=False)
    print(trend.round(3).to_string())

    versions = {"a. without comparison cities within 100 km of a served city": set(near),
                "b. without northern cities": set(cs[np.isin(ent, list(NORTH))]),
                "c. without comparison cities in Guerrero, Oaxaca and Chiapas": set(cs[~ever & np.isin(ent, list(SOUTH))])}
    rows = []
    for label, drop in [*versions.items(), ("d. groups of nearby cities resampled", None)]:
        c, t_, E_, use_ = es.setup(p, recs, drop=drop or ())
        for col in es.PRIMARY:
            pan = dl.Panel(es.wide(p, col, c, t_), E_, use_)
            r = es.summarise(dl.statistics(pan), dl.bootstrap(pan, es.REPS, SEED) if drop is not None else group_bootstrap(pan, g, es.REPS, SEED))
            ok = all(r[k][2] <= 0 <= r[k][3] for k in ("lead_4_1", "lead_8_5"))
            n = int(np.isfinite(E_).any(1).sum())
            rows.append({"check": label, "outcome": col, "entered": n, "comparison": len(c) - n, "dropped": ";".join(names[x] for x in sorted(drop or ())),
                         "est": r["main"][0], "lo": r["main"][2], "hi": r["main"][3], "mde": 2.49 * r["main"][1], "pretrend_ok": ok,
                         "verdict": es.verdict(es.PRIMARY[col], r["main"][0], r["main"][2], r["main"][3], ok)})
    s = pd.DataFrame(rows)
    s.to_csv(OUT / "space_checks.csv", index=False)
    print(s.drop(columns=["dropped"]).round(3).to_string(), "\n", s.groupby("check")["dropped"].first().to_string(), "\ngroups", g.max() + 1)

    m, cmap = [], pd.DataFrame({"cd_a": cities, "city": [names[c] for c in cities], "lat": geo.loc[cities, "lat"].to_numpy(), "lon": geo.loc[cities, "lon"].to_numpy(),
                                "entered_by_2019": ever, "group": g})
    for col in es.PRIMARY:
        pan = dl.Panel(es.wide(p, col, cities, t), E, use)
        T = pan.tau()
        e = np.nan_to_num(E, nan=-999)
        eff = np.array([np.nanmean(T[i][(e[i] >= 1) & (e[i] <= 12)]) if ever[i] else np.nan for i in range(len(cities))])
        a, q, _ = dl.fit_fe(pan.Y, np.where(use & (e < -8), pan.w, 0.0), np.zeros((len(cities), len(t), 0)))
        R = np.where(use & (e >= -8) & (e <= -1), pan.Y - a[:, None] - q[None, :], np.nan)
        pre = np.array([np.nanmean(x) if np.isfinite(x).any() else np.nan for x in R])
        cmap[f"effect_{col}"] = eff
        # what the same average gives in comparison cities at the dates of the entered ones: the size of noise in one city
        a0, q0, _ = dl.fit_fe(pan.Y, np.where(use & (e < 0), pan.w, 0.0), np.zeros((len(cities), len(t), 0)))
        R0 = np.where(use, pan.Y - a0[:, None] - q0[None, :], np.nan)
        noise = [np.nanmean(R0[i][(e[j] >= 1) & (e[j] <= 12)]) for i in np.flatnonzero(~ever) for j in np.flatnonzero(ever)]
        cmap[f"noise_{col}"] = np.sqrt(np.mean(np.square(noise)))
        for lab, v in (("effect of entry", eff), ("gap in the two years before entry", pre)):
            k = np.isfinite(v)
            o, ex, pv = moran(v[k], D[np.ix_(k, k)], 999, SEED)
            m.append({"outcome": col, "variable": lab, "cities": int(k.sum()), "moran_i": o, "expected": ex, "p_value": pv})
    pd.DataFrame(m).to_csv(OUT / "moran.csv", index=False)
    cmap.round(5).to_csv(OUT / "map_cities.csv", index=False)
    print(pd.DataFrame(m).round(3).to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())

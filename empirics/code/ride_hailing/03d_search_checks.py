"""WP11, step 3d: checks of the estimates with the search series (addendum 2 to the plan, D-099).

    python empirics/code/ride_hailing/03d_search_checks.py

Outputs (empirics/output/ride_hailing/):
  search_robustness.csv  checks 1 (launch dates from searches) and 3 (delivery)
  search_dose.csv        check 2 (effects across cities against searches)
  search_dates.csv       launch and delivery quarters used, by city
  search_same_cells.csv  added after check 3 was seen (D-100): main specification averaged over the
                         city-quarters that check 3 keeps and over those it removes
"""
import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy.stats import t as student  # noqa: E402

import did_lib as dl  # noqa: E402
from rh_config import OUT, SEED, tindex  # noqa: E402


def _load(name):
    spec = importlib.util.spec_from_file_location(f"rh_dep_{name}", Path(__file__).resolve().parent / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


es, se = _load("03_estimates"), _load("03c_searches")
TOLUCA, DURANGO = 16, 26
F_MIN = 10
DOSE = ["app", "driver", "driver_ed12", "driver_lnw", "emp", "formal", "informal", "emp_women", "unemp", "lnw_own_informal"]


def qindex(month):
    return tindex(int(month[:4]), (int(month[5:7]) - 1) // 3 + 1)


def qlabel(t):
    return "" if not np.isfinite(t) else f"{2005 + int(t) // 4}Q{int(t) % 4 + 1}"


def first_sustained(x):
    """First month with a value above zero in which at least four of the six months from it are above zero."""
    on = (x > 0).to_numpy()
    for i in range(len(on) - 5):
        if on[i] and on[i:i + 6].sum() >= 4:
            return x.index[i]
    return None


def verdicts(rows, label, p, cities, t, E, use, cols):
    for col in cols:
        pan = dl.Panel(es.wide(p, col, cities, t), E, use)
        r = es.summarise(dl.statistics(pan), dl.bootstrap(pan, es.REPS, SEED))
        ok = all(r[k][2] <= 0 <= r[k][3] for k in ("lead_4_1", "lead_8_5"))
        T = pan.tau()
        e = np.nan_to_num(E, nan=-999)
        used = np.isfinite(T) & (e >= 1) & (e <= 12)
        rows.append({"spec": label, "outcome": col, "cities": len(cities), "entered": int(used.any(1).sum()),
                     "treated_obs": int(used.sum()), "est": r["main"][0], "lo": r["main"][2], "hi": r["main"][3],
                     "mde": 2.49 * r["main"][1],
                     **{f"{k}{s}": r[k][i] for k in ("lead_4_1", "lead_8_5") for i, s in ((0, ""), (2, "_lo"), (3, "_hi"))},
                     "pretrend_ok": ok,
                     "verdict": es.verdict(es.PRIMARY[col], r["main"][0], r["main"][2], r["main"][3], ok) if col in es.PRIMARY else ""})
    print(pd.DataFrame(rows).query("spec == @label").round(3).drop(columns=["spec"]).to_string(), flush=True)


def same_cells(p, cities, t, E, use, masks, cols):
    """Mean effect of event quarters 1-12 in the main specification, over the city-quarters each
    version of check 3 keeps and over those it removes, and the difference between the two."""
    e = np.nan_to_num(E, nan=-999)
    win = (e >= 1) & (e <= 12)
    A, B = np.flatnonzero(np.isfinite(E).any(1)), np.flatnonzero(~np.isfinite(E).any(1))
    rows = []
    for col in cols:
        pan = dl.Panel(es.wide(p, col, cities, t), E, use)

        def means(i):
            T = dl.subset(pan, i).tau()
            ok = np.isfinite(T) & win[i]
            out = []
            for m in masks.values():
                a, b = T[ok & m[i]], T[ok & ~m[i]]
                a, b = (a.mean() if a.size else np.nan), (b.mean() if b.size else np.nan)
                out += [a, b, b - a]
            return np.array(out)
        rng = np.random.default_rng(SEED)
        d = np.array([means(np.concatenate([rng.choice(A, len(A)), rng.choice(B, len(B))])) for _ in range(es.REPS)])
        x, T = means(np.arange(len(cities))), pan.tau()
        for k, (label, m) in enumerate(masks.items()):
            for j, part in enumerate(("kept", "removed", "removed less kept")):
                lo, hi = dl.interval(d[:, 3 * k + j])
                c = win & np.isfinite(T) & (m if j == 0 else ~m)
                rows.append({"check": label, "outcome": col, "city_quarters": part, "n": int(c.sum()) if j < 2 else "",
                             "mean_event_quarter": float(e[c].mean()) if j < 2 else np.nan, "est": x[3 * k + j], "lo": lo, "hi": hi})
    d = pd.DataFrame(rows)
    print(d.round(3).to_string())
    return d


def ols(y, x):
    """Slope, robust (HC1) standard error."""
    x = x - x.mean()
    b = x @ y / (x @ x)
    u = y - y.mean() - b * x
    n = len(y)
    return b, np.sqrt((x**2 * u**2).sum() * n / (n - 2)) / (x @ x)


def anderson_rubin(y, x, z, span=200.0, step=0.01):
    """90% Anderson-Rubin set for the slope of y on x with instrument z: the values b for which the
    robust t statistic of z in y - b x is below the Student critical value (n - 2 degrees of freedom).
    Ends are rounded outward to the grid. Returns (low, high, bounded)."""
    scale = np.std(y) / np.std(x)
    grid = np.arange(-span, span + step, step) * scale
    zc = z - z.mean()
    R = (y - y.mean())[:, None] - (x - x.mean())[:, None] * grid[None, :]
    g = zc @ R / (zc @ zc)
    U = R - zc[:, None] * g[None, :]
    n = len(y)
    s = np.sqrt(((zc**2)[:, None] * U**2).sum(0) * n / (n - 2)) / (zc @ zc)
    ok = np.abs(g / s) <= student.ppf(0.95, n - 2)
    if not ok.any():
        return np.nan, np.nan, True
    bounded = not (ok[0] or ok[-1])
    d = grid[1] - grid[0]
    return (grid[ok][0] - d, grid[ok][-1] + d, True) if bounded else (np.nan, np.nan, False)


def city_mean(T, E, lo, hi):
    m = (np.nan_to_num(E, nan=-999) >= lo) & (np.nan_to_num(E, nan=-999) <= hi) & np.isfinite(T)
    return np.array([np.mean(T[i][m[i]]) if m[i].any() else np.nan for i in range(len(T))])


def residuals_before(pan):
    """Gaps from city and quarter effects fitted on observations more than a year before entry."""
    E = np.nan_to_num(pan.E, nan=-9999.0)
    a, g, _ = dl.fit_fe(pan.Y, np.where(pan.use & (E < -4), pan.w, 0.0), np.zeros((pan.nc, pan.nt, 0)))
    return np.where(pan.use, pan.Y - a[:, None] - g[None, :], np.nan)


def dose(p, recs, state, w):
    cities, t, E, use = es.setup(p, recs)
    q = w.assign(t=w["month"].map(qindex)).groupby(["state", "t"])["rides"].mean().unstack()
    S = np.array([q.loc[state[c]].reindex(t).to_numpy() for c in cities])
    cal = (t >= tindex(2018, 1)) & (t <= tindex(2019, 4))
    measures = {"searches 2018-2019": S[:, cal].mean(1) / 10, "searches in event quarters 1-12": city_mean(S, E, 1, 12) / 10}
    keep = np.isfinite(E).any(1) & (np.array(cities) != TOLUCA)
    pans = {c: dl.Panel(es.wide(p, c, cities, t), E, use) for c in DOSE}
    eff = {c: city_mean(q_.tau(), E, 1, 12) for c, q_ in pans.items()}
    pre = {c: city_mean(residuals_before(q_), E, -4, -1) for c, q_ in pans.items()}
    rows = []
    for label, z0 in measures.items():
        k = np.flatnonzero(keep & np.isfinite(z0) & np.isfinite(eff["app"]))
        rng = np.random.default_rng(SEED + 4)
        draws = [rng.choice(k, len(k)) for _ in range(es.REPS)]
        fs, fse = ols(eff["app"][k], z0[k])
        F = (fs / fse) ** 2
        for c in DOSE:
            r = {"measure": label, "outcome": c, "cities": len(k), "slope": ols(eff[c][k], z0[k])[0]}
            r["lo"], r["hi"] = dl.interval(np.array([ols(eff[c][i], z0[i])[0] for i in draws]))
            j = k[np.isfinite(pre[c][k])]
            r["placebo_slope"] = ols(pre[c][j], z0[j])[0]
            r["placebo_lo"], r["placebo_hi"] = dl.interval(np.array([ols(pre[c][i], z0[i])[0] for i in draws]))
            r["first_stage_F"] = F
            if c != "app":
                zc = z0[k] - z0[k].mean()
                r["iv_slope"] = zc @ eff[c][k] / (zc @ eff["app"][k])
                r["iv_lo"], r["iv_hi"], r["iv_bounded"] = anderson_rubin(eff[c][k], eff["app"][k], z0[k])
                r["iv_informative"] = bool(F >= F_MIN)
            rows.append(r)
    d = pd.DataFrame(rows)
    print(d.round(3).to_string())
    return d


def main():
    p = pd.read_csv(OUT / "panel.csv")
    w = pd.read_csv(OUT / "searches.csv")
    a = pd.read_csv(OUT / "searches_arrival.csv").set_index("state")
    recs, names = es.entry_records()
    state = se.launches().set_index("cd_a")["state"].to_dict()
    cities, t, E, use = es.setup(p, recs)
    entered = [c for c, e in zip(cities, E) if np.isfinite(e).any()]
    search_q = {c: qindex(a.loc[state[c], "month_of_largest_rise"]) for c in entered if c != TOLUCA}
    va = {c: (search_q.get(c, recs[c][0]), recs[c][1]) for c in recs}
    vb = {c: (search_q[c], recs[c][1]) if c in search_q and recs[c][0] >= tindex(2016, 1) and c != DURANGO else recs[c] for c in recs}
    deliv = w.pivot(index="month", columns="state", values="delivery")
    first = {s: first_sustained(deliv[s]) for s in deliv}
    cut = {c: qindex(first[state[c]]) for c in cities}

    rows = []
    for label, r in (("1a. launch dates from searches", va), ("1b. launch dates from searches, launches from 2016", vb)):
        verdicts(rows, label, p, *es.setup(p, r), es.PRIMARY)
    use3 = use & np.array([t < cut[c] for c in cities])
    cols = [*es.PRIMARY, "informal", "informal_share"]
    verdicts(rows, "3a. without quarters from the arrival of delivery", p, cities, t, E, use3, cols)
    verdicts(rows, "3b. ending 2016Q2, before delivery", p, *es.setup(p, recs, t1=tindex(2016, 2)), cols)
    pd.DataFrame(rows).to_csv(OUT / "search_robustness.csv", index=False)

    masks = {"3a": np.array([t < cut[c] for c in cities]), "3b": np.repeat((t <= tindex(2016, 2))[None, :], len(cities), 0)}
    same_cells(p, cities, t, E, use, masks, cols).to_csv(OUT / "search_same_cells.csv", index=False)

    coarse = set(w.loc[w["delivery_coarse"], "state"])
    pd.DataFrame([{"cd_a": c, "city": names[c], "recorded_launch": qlabel(recs[c][0]), "launch_1a": qlabel(va[c][0]),
                   "launch_1b": qlabel(vb[c][0]), "first_month_of_delivery_searches": first[state[c]],
                   "delivery_coarse": state[c] in coarse} for c in cities]).to_csv(OUT / "search_dates.csv", index=False)
    dose(p, recs, state, w).to_csv(OUT / "search_dose.csv", index=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())

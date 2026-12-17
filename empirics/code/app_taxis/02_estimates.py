"""WP12, step 2: propositions P61 to P64, descriptive tables and district estimates (plan, D-106).

    python empirics/code/app_taxis/02_estimates.py

Needs step 1 (uncommitted microdata). Outputs (empirics/output/app_taxis/): propositions.csv,
regressions.csv, groups.csv, totals.csv, hours.csv, districts.csv, grid.csv.
"""
import sys
from math import erf, sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import svy  # noqa: E402
from at_config import CV_MAX, OUT, PREPARED, RAW, STRATA  # noqa: E402

PURPOSE = {"01": "Return home", "02": "Work", "03": "Study", "04": "Shopping", "05": "Social and leisure", "06": "Take or collect someone", "08": "Health"}
HOURS = [(22, 28, "Night, 22 to 4"), (5, 8, "5 to 8"), (9, 12, "9 to 12"), (13, 16, "13 to 16"), (17, 19, "17 to 19"), (20, 21, "20 and 21")]
AGES = [(6, 17, "6 to 17"), (18, 29, "18 to 29"), (30, 44, "30 to 44"), (45, 59, "45 to 59"), (60, 99, "60 and over")]


def label(d):
    d = d.copy()
    h = d["hour"].where(d["hour"] >= 5, d["hour"] + 24)
    d["hours"] = np.select([h.between(a, b) for a, b, _ in HOURS], [x for *_, x in HOURS], "Unknown")
    d["ages"] = np.select([d["age"].between(a, b) for a, b, _ in AGES], [x for *_, x in AGES], "Unknown")
    d["aim"] = d["purpose"].map(PURPOSE).fillna("Other")
    d["night"] = d["hours"] == HOURS[0][2]
    n = pd.to_numeric(d["school"], errors="coerce")
    d["schooling"] = np.select([n <= 3, n.between(4, 7), n.isin([8, 9])], ["Lower secondary or less", "Upper secondary or technical", "Higher"], "Unknown")
    d["place"] = d["state"].map({"09": "Mexico City", "15": "State of Mexico", "13": "Hidalgo"})
    d["sex"] = np.where(d["woman"], "Women", "Men")
    d["cars"] = np.where(d["home_car"], "Car in the household", "No car")
    d["day"] = np.where(d["weekday"], "Weekday", "Saturday")
    d["strat"] = d["level"].map(STRATA)
    return d


def dummies(d, cols):
    return pd.concat([pd.get_dummies(d[c], prefix=c, drop_first=True, dtype=float) for c in cols], axis=1)


def transit_penalty(d, design):
    """Origin-district effects on the log duration of public-transport trips of the same length."""
    x = d[d["weekday"] & d["transit"] & ~d["car"] & ~d["app"] & ~d["street"] & (d["o"] != d["d"]) & d["km"].notna() & d["duration"].between(1, 300)]
    D = pd.get_dummies(x["o"], dtype=float)
    Z = pd.concat([np.log(x["km"]).rename("lkm"), dummies(x, ["hours", "aim"])], axis=1)
    Z = Z - np.average(Z, axis=0, weights=x["w"])
    b, _ = svy.wls(np.log(x["duration"]), np.column_stack([D, Z]), x["w"], x["psu"], design)
    p = pd.Series(b[:D.shape[1]], index=D.columns)
    n = x["o"].value_counts()
    return p[n.reindex(p.index) >= 30], float(b[D.shape[1]]), len(x)


def regression(name, y, X, focus, d, design, keep):
    X = X.assign(const=1.0)
    b, V = svy.wls(y, X.to_numpy(float), d["w"], d["psu"], design)
    rows = [{"model": name, "term": c, **svy.line(np.eye(X.shape[1])[i], b, V), "n": len(d)} for i, c in enumerate(X.columns) if c in focus or keep]
    return pd.DataFrame(rows)


def verdict(r, sign, limit):
    if sign * (r["lo"] if sign > 0 else r["hi"]) > 0:
        return "supported"
    return "rejected" if (r["hi"] < limit if sign > 0 else r["lo"] > limit) else "inconclusive"


def pval(r):
    return 2 * (1 - 0.5 * (1 + erf(abs(r["est"] / r["se"]) / sqrt(2))))


def main():
    if not PREPARED.exists():
        print("No microdata: step 2 skipped (the committed results are used).")
        return 0
    d = label(pd.read_parquet(PREPARED))
    q = pd.read_parquet(RAW / "persons.parquet")
    design = svy.Design(q["EST_DIS"], q["UPM_DIS"])
    pen, elastic, n_pen = transit_penalty(d, design)
    tw = d.groupby("o")["w"].sum().reindex(pen.index)
    z = (pen - np.average(pen, weights=tw)) / np.sqrt(np.cov(pen, aweights=tw))
    d["penalty"], d["lcentre"] = d["o"].map(z), np.log1p(d["km_centre"])
    base = ["sex", "ages", "cars", "aim", "hours", "day"]
    ok = d["km_centre"].notna() & d["hour"].notna()

    regs, props = [], []
    # P61, P62: all trips
    x = d[ok & d["penalty"].notna()]
    X = pd.concat([pd.get_dummies(x["level"], prefix="level", dtype=float).drop(columns="level_1"), x[["penalty", "lcentre"]], dummies(x, base)], axis=1)
    x1 = d[ok]
    X1 = pd.concat([pd.get_dummies(x1["level"], prefix="level", dtype=float).drop(columns="level_1"), x1[["lcentre"]], dummies(x1, base)], axis=1)
    r61 = regression("App trips per 100 trips", 100.0 * x1["app"], X1, [], x1, design, True)
    r62 = regression("App trips per 100 trips, with transit penalty", 100.0 * x["app"], X, [], x, design, True)
    r62t = regression("Trips by any taxi per 100 trips, with transit penalty", 100.0 * (x["app"] | x["street"]), X, [], x, design, True)
    regs += [r61, r62, r62t]
    mean_app = svy.mean(100.0 * x["app"], x["w"], x["psu"], design)[0]
    # P63: taxi trips
    y = d[ok & (d["app"] | d["street"])]
    Y = pd.concat([y["woman"].astype(float), y["night"].astype(float), (y["woman"] & y["night"]).astype(float).rename("woman_night"),
                   pd.get_dummies(y["level"], prefix="level", dtype=float).drop(columns="level_1"), y[["lcentre"]], dummies(y, ["ages", "cars", "aim", "day"])], axis=1)
    plain = regression("App share of taxi trips, women and night", 100.0 * y["app"], Y[["woman", "night", "woman_night"]], [], y, design, True)
    r63 = regression("App share of taxi trips, adjusted", 100.0 * y["app"], Y, [], y, design, True)
    regs += [plain, r63]
    # P64: trips with one taxi stage and no other motorised stage
    u = d[d["single_taxi"] & (d["taxi_cost"] > 0) & (d["taxi_min"] > 0) & d["km"].notna() & d["hour"].notna()]
    U = pd.concat([u["app"].astype(float), np.log(u["km"]).rename("lkm"), np.log(u["taxi_min"]).rename("lmin"), dummies(u, ["hours", "day", "o"])], axis=1)
    r64 = regression("Log cost of a taxi trip", np.log(u["taxi_cost"]), U, ["app", "lkm", "lmin"], u, design, False)
    raw = regression("Log cost of a taxi trip, not adjusted", np.log(u["taxi_cost"]), U[["app"]], ["app"], u, design, False)
    regs += [raw, r64]
    inter = U.assign(app_lkm=U["app"] * (U["lkm"] - np.log(5.0)))
    regs.append(regression("Log cost of a taxi trip, by distance", np.log(u["taxi_cost"]), inter, ["app", "app_lkm", "lkm", "lmin"], u, design, False))
    R = pd.concat(regs, ignore_index=True)
    pick = lambda m, t: R[(R["model"] == m) & (R["term"] == t)].iloc[0]
    P = {"P61": ("High less low stratum, app trips per 100 trips", pick("App trips per 100 trips", "level_4"), 1, 0.25),
         "P62": ("One standard deviation of the transit penalty, app trips per 100 trips", pick("App trips per 100 trips, with transit penalty", "penalty"), 1, 0.1 * mean_app),
         "P63": ("Women less men, night less day, app share of taxi trips (points)", pick("App share of taxi trips, adjusted", "woman_night"), 1, 3.0),
         "P64": ("App less other taxi, log cost of a trip of the same length", pick("Log cost of a taxi trip", "app"), -1, -0.05)}
    for k, (text, r, sign, lim) in P.items():
        props.append({"proposition": k, "estimand": text, "est": r["est"], "lo": r["lo"], "hi": r["hi"], "se": r["se"], "p": pval(r), "limit": lim, "n": r["n"], "verdict": verdict(r, sign, lim)})
    props = pd.DataFrame(props)
    o = props["p"].argsort()
    adj = np.maximum.accumulate(np.minimum(1, props["p"].to_numpy()[o] * np.arange(len(o), 0, -1)))
    props.loc[o.to_numpy(), "p_holm"] = adj

    # descriptive groups
    rows = []
    taxi = d["app"] | d["street"]
    for col in ("strat", "schooling", "sex", "ages", "cars", "hours", "aim", "day", "place"):
        for g, k in d.groupby(col):
            a, sa = svy.mean(100.0 * k["app"], k["w"], k["psu"], design)
            s, ss = svy.mean(100.0 * k["street"], k["w"], k["psu"], design)
            m = k[taxi[k.index]]
            c, sc = svy.mean(100.0 * m["app"], m["w"], m["psu"], design)
            rows.append({"by": col, "group": g, "trips": len(k), "app_n": int(k["app"].sum()), "app_per_100": a, "app_se": sa, "street_per_100": s, "street_se": ss,
                         "app_share_of_taxi": c, "share_se": sc, "share_of_app_trips": 100 * k["w"][k["app"]].sum() / d["w"][d["app"]].sum(),
                         "share_of_street_trips": 100 * k["w"][k["street"]].sum() / d["w"][d["street"]].sum()})
    groups = pd.DataFrame(rows)

    wk = d[d["weekday"]]
    users = wk.groupby("person")["app"].any()
    q["user"] = q["ID_SOC"].map(users).fillna(False).astype(bool)
    q6 = q[q["EDAD"].astype(int).between(6, 97)]
    tot = [("App trips on a weekday, thousands", *[v / 1000 for v in total(wk, "app", design)], int(wk["app"].sum())),
           ("Street and rank taxi trips on a weekday, thousands", *[v / 1000 for v in total(wk, "street", design)], int(wk["street"].sum())),
           ("All trips on a weekday, thousands", wk["w"].sum() / 1000, np.nan, len(wk)),
           ("Persons 6+ who used an app taxi on the weekday, %", *svy.mean(100.0 * q6["user"], q6["FACTOR"].astype(float), q6["UPM_DIS"], design), int(q6["user"].sum())),
           ("App share of taxi trips, weekday, %", *svy.mean(100.0 * wk.loc[taxi, "app"], wk.loc[taxi, "w"], wk.loc[taxi, "psu"], design), int(taxi[wk.index].sum()))]
    spend = d[taxi & d["single_taxi"] & (d["taxi_cost"] > 0)]
    for lab, k in (("app", d["app"]), ("street", d["street"])):
        m, c = d[k], spend[spend[lab]]
        tot += [(f"Combined with public transport, % of {lab} trips", *svy.mean(100.0 * m["transit"], m["w"], m["psu"], design), len(m)),
                (f"Mean cost of a {lab} trip, pesos", *svy.mean(c["taxi_cost"], c["w"], c["psu"], design), len(c))]
        l = c[c["km"].notna() & (c["o"] != c["d"])]
        tot += [(f"Mean distance of {lab} trips between districts, km", *svy.mean(l["km"], l["w"], l["psu"], design), len(l))]
    tot += [("App share of spending on taxi trips, %", 100 * (spend["taxi_cost"] * spend["w"])[spend["app"]].sum() / (spend["taxi_cost"] * spend["w"]).sum(), np.nan, len(spend)),
            ("Public-transport trips in the transit penalty", n_pen, np.nan, n_pen), ("Elasticity of their duration to distance", elastic, np.nan, n_pen)]
    totals = pd.DataFrame(tot, columns=["measure", "est", "se", "n"])

    hrs = []
    for (wd, hour), k in d[d["hour"].notna()].groupby(["weekday", "hour"]):
        hrs.append({"day": "Weekday" if wd else "Saturday", "hour": int(hour), "app": k["w"][k["app"]].sum(), "street": k["w"][k["street"]].sum(), "all": k["w"].sum(), "app_n": int(k["app"].sum())})
    hours = pd.DataFrame(hrs)

    # districts of origin
    rows = []
    for o_, k in d.groupby("o"):
        m = k[k["app"] | k["street"]]
        a, sa = svy.mean(100.0 * k["app"], k["w"], k["psu"], design)
        e, se = svy.mean(100.0 * (k["app"] | k["street"]), k["w"], k["psu"], design)
        c, sc = svy.mean(100.0 * m["app"], m["w"], m["psu"], design) if len(m) > 1 else (np.nan, np.nan)
        rows.append({"district": o_, "trips": len(k), "taxi_n": len(m), "app_n": int(k["app"].sum()), "taxi_per_100": e, "taxi_cv": se / e if e else np.nan, "app_per_100": a,
                     "app_cv": sa / a if a else np.nan, "app_share_of_taxi": c, "share_cv": sc / c if c else np.nan, "penalty": z.get(o_, np.nan),
                     "mean_level": np.average(k["level"], weights=k["w"])})
    dist = pd.DataFrame(rows)
    dist = dist[~dist["district"].isin(["888", "999"])]
    for c, cv in (("taxi", "taxi_cv"), ("app", "app_cv"), ("share", "share_cv")):
        dist[f"{c}_shown"] = dist[cv] <= CV_MAX

    # three-by-three grid of districts
    g = dist.dropna(subset=["penalty"]).copy()
    g["level_class"], g["penalty_class"] = pd.qcut(g["mean_level"], 3, labels=[1, 2, 3]).astype(int), pd.qcut(g["penalty"], 3, labels=[1, 2, 3]).astype(int)
    dist = dist.merge(g[["district", "level_class", "penalty_class"]], on="district", how="left")
    cl = d.merge(g[["district", "level_class", "penalty_class"]], left_on="o", right_on="district")
    rows = []
    for (a, b), k in cl.groupby(["level_class", "penalty_class"]):
        m = k[k["app"] | k["street"]]
        e1, s1 = svy.mean(100.0 * k["app"], k["w"], k["psu"], design)
        e2, s2 = svy.mean(100.0 * (k["app"] | k["street"]), k["w"], k["psu"], design)
        e3, s3 = svy.mean(100.0 * m["app"], m["w"], m["psu"], design)
        rows.append({"level_class": a, "penalty_class": b, "districts": k["o"].nunique(), "trips": len(k), "app_n": int(k["app"].sum()), "app_per_100": e1, "app_se": s1,
                     "taxi_per_100": e2, "taxi_se": s2, "app_share_of_taxi": e3, "share_se": s3})
    grid = pd.DataFrame(rows)
    for f, n in ((props, "propositions"), (R, "regressions"), (groups, "groups"), (totals, "totals"), (hours, "hours"), (dist, "districts"), (grid, "grid")):
        f.round(6).to_csv(OUT / f"{n}.csv", index=False)
    pd.set_option("display.width", 220)
    print(props.round(4).to_string(), "\n\n", totals.round(3).to_string(), "\n\n", groups.round(2).to_string(), "\n\n", grid.round(2).to_string(), "\n\n",
          R[~R["term"].str.contains("ages|aim|hours|const")].round(3).to_string(), "\n\nshown", dist[["taxi_shown", "app_shown", "share_shown"]].sum().to_dict(), "penalty sd", np.sqrt(np.cov(pen, aweights=tw)).round(3), len(pen), "mean app", round(mean_app, 3))
    return 0


def total(d, col, design):
    s = (d["w"] * d[col]).to_numpy(float)
    return s.sum(), float(np.sqrt(design.variance(d["psu"], s[:, None])[0, 0]))


if __name__ == "__main__":
    sys.exit(main())

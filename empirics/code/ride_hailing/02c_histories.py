"""WP11, step 2c: linked histories of up to four quarters (plan, addendum 3).

    python empirics/code/ride_hailing/02c_histories.py

Needs the uncommitted extracts of step 1. Writes histories.csv (city x quarter aggregates, rates per
1,000 linked persons unless stated) and pay_change.csv. The second holds results and not city cells,
because cells of one or two movers would disclose individual answers; it is rebuilt only with microdata.
"""
import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import did_lib as dl  # noqa: E402
from rh_config import INTERIM, OUT, SEED, tindex  # noqa: E402
import enoe_link  # noqa: E402


def _load(name):
    spec = importlib.util.spec_from_file_location(f"rh_dep_{name}", Path(__file__).resolve().parent / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


KEY = ["cd_a", "ent", "con", "v_sel", "n_hog", "h_mud", "n_ren"]
STATES = ["F", "I", "U", "N"]
GROUPS = ["tradF", "tradI", "constr", "trade", "transp", "serv"]
PAY = ["pay1", "pay2", "pay3", "paynr"]


def industry(p4a, formal):
    two = (p4a // 100).fillna(0).astype(int)
    trad = two.between(11, 21) | two.between(31, 33)
    return np.select([trad & formal, trad, two.eq(23), two.isin([43, 46]), two.isin([48, 49])], GROUPS[:5], "serv")


def load(y, q, pm):
    d = pd.read_parquet(INTERIM / f"q_{y}_{q}.parquet").reset_index(drop=True)
    f = pm.flags(d)
    x = d[KEY + ["n_ent", "sex", "eda", "w"]].copy()
    x["state"] = np.select([f["formal"], f["informal"], f["unemp"]], STATES[:3], "N")
    x["driver"], x["second"], x["ed12"] = f["driver"], f["second"], f["ed12"]
    x["group"] = np.where(f["emp"], industry(d["p4a"], f["formal"]), "")
    for c in ("lnw", "lninc", "hours"):
        x[c] = f[c].where(f["emp"])
    x["t"] = tindex(y, q)
    return x


def terciles(quarters):
    """Cut-offs of log hourly pay by city and year, employed persons with reported pay, weighted."""
    a = pd.concat([x.loc[x["lnw"].notna(), ["cd_a", "t", "lnw", "w"]] for x in quarters])
    a["year"] = a["t"] // 4
    out = {}
    for k, g in a.groupby(["cd_a", "year"]):
        g = g.sort_values("lnw")
        s = g["w"].cumsum() / g["w"].sum()
        out[k] = [g["lnw"].to_numpy()[np.searchsorted(s, c)] for c in (1 / 3, 2 / 3)]
    return out


def per(mask, w):
    return 1000 * w[mask].sum() / w.sum()




def rates(h, weight="w_0"):
    """City rows of flows from a frame with suffixes _0, _1 (and _2, _3 where the person is linked)."""
    rows = []
    for c, x in h.groupby("cd_a"):
        r = {"cd_a": int(c), "n2": len(x)}
        w, d0, d1 = x[weight].to_numpy(float), x["driver_0"].to_numpy(bool), x["driver_1"].to_numpy(bool)
        s0, s1 = x["state_0"].to_numpy(), x["state_1"].to_numpy()
        e = ~d0 & d1
        job = np.isin(s0, ["F", "I"])
        r["in_all"] = per(e, w)
        r["in_job"] = per(e & job, w)
        for s in STATES:
            r[f"in_{s}"], r[f"out_{s}"] = per(e & (s0 == s), w), per(d0 & ~d1 & (s1 == s), w)
        g0 = x["group_0"].to_numpy()
        for g in GROUPS:
            r[f"in_{g}"] = per(e & (g0 == g), w)
        r["in_ed12"], r["in_lt12"] = per(e & x["ed12_0"].to_numpy(bool), w), per(e & ~x["ed12_0"].to_numpy(bool), w)
        for p in PAY:
            r[f"in_{p}"] = per(e & job & (x["pay_0"].to_numpy() == p), w)
        a0, a1 = d0 | x["second_0"].to_numpy(bool), d1 | x["second_1"].to_numpy(bool)
        ea = ~a0 & a1
        r["any_all"] = per(ea, w)
        for s in STATES:
            r[f"any_{s}"] = per(ea & (s0 == s), w)
        r["any_F_keep"] = per(ea & (s0 == "F") & (s1 == "F"), w)
        r["any_F_keep_second"] = per(ea & (s0 == "F") & (s1 == "F") & ~d1, w)
        r["any_F_leave"] = per(ea & (s0 == "F") & (s1 != "F"), w)
        k = x["driver_2"].notna().to_numpy()
        if k.any():
            y = x[k]
            w, d0, d1, d2 = y[weight].to_numpy(float), *(y[f"driver_{j}"].to_numpy(bool) for j in (0, 1, 2))
            s0, s1, g0 = y["state_0"].to_numpy(), y["state_1"].to_numpy(), y["group_0"].to_numpy()
            r["n3"] = len(y)
            r["c3_base"] = per(~d0 & d1, w)
            en, ex = ~d0 & d1 & d2, d0 & ~d1 & ~d2
            r["c3_in_all"], r["c3_out_all"] = per(en, w), per(ex, w)
            for s in STATES:
                r[f"c3_in_{s}"], r[f"c3_out_{s}"] = per(en & (s0 == s), w), per(ex & (s1 == s), w)
            for g in GROUPS:
                r[f"c3_in_{g}"] = per(en & (g0 == g), w)
            r["c3_in_ed12"] = per(en & y["ed12_0"].to_numpy(bool), w)
        k = x["driver_3"].notna().to_numpy()
        if k.any():                       # two quarters before and two after; dated later by the caller
            y = x[k]
            w, d = y[weight].to_numpy(float), [y[f"driver_{j}"].to_numpy(bool) for j in range(4)]
            en, ex = ~d[0] & ~d[1] & d[2] & d[3], d[0] & d[1] & ~d[2] & ~d[3]
            r["n4"], r["c4_in_all"], r["c4_out_all"] = len(y), per(en, w), per(ex, w)
            for s in STATES:
                r[f"c4_in_{s}"] = per(en & (y["state_1"].to_numpy() == s), w)
                r[f"c4_out_{s}"] = per(ex & (y["state_2"].to_numpy() == s), w)
        rows.append(r)
    return pd.DataFrame(rows)


def stocks(x):
    """Second-job drivers by formality of the main job, percent of persons 15+."""
    rows = []
    for c, g in x.groupby("cd_a"):
        w, s = g["w"].to_numpy(float), g["second"].to_numpy(bool)
        st = g["state"].to_numpy()
        em = np.isin(st, ["F", "I"])
        bench = {f"emp_{k}": 100 * w[g["group"].to_numpy() == k].sum() / w[em].sum() for k in GROUPS}      # percent of the employed
        bench["pop_ed12"] = per(g["ed12"].to_numpy(bool), w) / 10
        bench.update({f"pop_{k}": per(st == k, w) / 10 for k in STATES})
        rows.append({"cd_a": int(c), "n1": len(g), **bench, "second": per(s, w) / 10, "second_F": per(s & (st == "F"), w) / 10,
                     "second_I": per(s & (st == "I"), w) / 10, "any_driving": per(s | g["driver"].to_numpy(bool), w) / 10})
    return pd.DataFrame(rows)


def main():
    qs = [(y, q) for y in range(2010, 2020) for q in (1, 2, 3, 4)]
    if not all((INTERIM / f"q_{y}_{q}.parquet").exists() for y, q in qs):
        print("No extracts: step 2c skipped (the committed histories are used).")
        return 0
    pm = _load("02_panel")
    es = _load("03_estimates")
    p = pd.read_csv(OUT / "panel.csv")
    recs, _ = es.entry_records()
    cities, t, E, use = es.setup(p, recs)
    quarters = [load(y, q, pm) for y, q in qs]
    quarters = [x[x["cd_a"].isin(cities)].reset_index(drop=True) for x in quarters]
    cuts = terciles(quarters)
    for x in quarters:
        c = np.array([cuts[(a, x["t"].iloc[0] // 4)] for a in x["cd_a"]])
        x["pay"] = np.select([x["lnw"].isna(), x["lnw"] <= c[:, 0], x["lnw"] <= c[:, 1]], ["paynr", "pay1", "pay2"], "pay3")
    pan, _ = enoe_link.chain(quarters, KEY)
    del quarters
    by = {k: g.set_index("pid") for k, g in pan.groupby("pos")}
    del pan
    n = len(qs)
    cols = ["state", "driver", "second", "ed12", "group", "pay", "lnw", "lninc", "hours"]
    T0 = tindex(*qs[0])
    flows, four, stock, linkrate, pay = [], [], [], [], []
    for i in range(n):
        a = by[i]
        stock.append(stocks(a).assign(t=T0 + i))
        if i == n - 1:
            break
        h = a[["cd_a", "w", "n_ent", "sex", "eda", *cols]].rename(columns={c: f"{c}_0" for c in ["w", *cols]})
        nxt = by[i + 1]
        el = h[h["n_ent"] < 5]
        ok = el.index.isin(nxt.index)
        age = pd.cut(el["eda"], [14, 24, 34, 49, 64, 120], labels=False)
        cell = [el["cd_a"], el["sex"], age, el["state_0"], el["driver_0"]]
        rate = pd.Series(ok.astype(float), index=el.index).groupby([c.to_numpy() for c in cell]).transform("mean")
        h["wadj_0"] = (el["w_0"] / rate).reindex(h.index)
        for c, g in el.assign(ok=ok).groupby("cd_a"):
            dr = g["driver_0"].to_numpy(bool)
            linkrate.append({"cd_a": int(c), "t": T0 + i + 1, "link_all": 100 * np.average(g["ok"], weights=g["w_0"]),
                             "link_driver": 100 * np.average(g["ok"][dr], weights=g["w_0"][dr]) if dr.any() else np.nan})
        h = h.join(nxt[cols].add_suffix("_1"), how="inner")
        for j in (2, 3):
            if i + j < n:
                h = h.join(by[i + j][["driver", "state"]].add_suffix(f"_{j}"), how="left")
            else:
                h[f"driver_{j}"], h[f"state_{j}"] = np.nan, None
        r = rates(h)
        adj = rates(h, "wadj_0")[["cd_a", "in_all", *[f"in_{s}" for s in STATES]]]
        r = r.merge(adj.rename(columns={c: f"adj_{c}" for c in adj.columns[1:]}), on="cd_a")
        c4 = [c for c in r.columns if c.startswith("c4_") or c == "n4"]
        flows.append(r.drop(columns=c4).assign(t=T0 + i + 1))
        if c4:
            four.append(r[["cd_a", *c4]].assign(t=T0 + i + 2))       # date of the first quarter in the new status
        m = h[~h["driver_0"].astype(bool) & h["driver_1"].astype(bool) & h["state_0"].isin(["F", "I"])]
        pay.append(m[["cd_a", "w_0", "state_0", "driver_2", *[f"{c}_{k}" for c in ("lnw", "lninc", "hours") for k in (0, 1)]]].assign(t=T0 + i + 1))
    f = pd.concat(stock)
    for o in (pd.concat(flows), pd.concat(four), pd.DataFrame(linkrate)):
        f = f.merge(o, on=["cd_a", "t"], how="left")
    first = ["cd_a", "t"]
    f[first + [c for c in f.columns if c not in first]].sort_values(first).round(6).to_csv(OUT / "histories.csv", index=False)
    pay_change(pd.concat(pay, ignore_index=True), cities, t, E, use, es)
    print(len(f), "city-quarters")
    return 0


def pay_change(m, cities, t, E, use, es):
    """Change between the last quarter in the previous job and the first in driving: mean before entry,
    and effect of entry on the mean change (city-quarter means weighted by the movers' total weight)."""
    rows = []
    ent = [c for c, e in zip(cities, E) if np.isfinite(e).any()]
    ev = pd.DataFrame(E, index=cities, columns=t).stack().rename("e")
    for var, lab in (("lnw", "log hourly pay"), ("lninc", "log monthly pay"), ("hours", "weekly hours")):
        for grp in ("all", "F", "I", "confirmed"):
            g = m if grp == "all" else m[m["driver_2"].eq(True)] if grp == "confirmed" else m[m["state_0"] == grp]
            total = len(g)
            g = g.assign(d=g[f"{var}_1"] - g[f"{var}_0"]).dropna(subset=["d"])
            g = g.assign(wd=g["w_0"] * g["d"])
            s = g.groupby(["cd_a", "t"])[["w_0", "wd"]].sum()
            Y = (s["wd"] / s["w_0"]).unstack().reindex(index=cities, columns=t).to_numpy(float)
            W = s["w_0"].unstack().reindex(index=cities, columns=t).fillna(0).to_numpy(float)
            pan = dl.Panel(Y, E, use, W / W[W > 0].mean())
            r = es.summarise(dl.statistics(pan), dl.bootstrap(pan, es.REPS, SEED))
            pre = g[g["cd_a"].isin(ent) & (g["t"] < tindex(2013, 3))]
            e = g.join(ev, on=["cd_a", "t"])["e"]
            rows.append({"variable": lab, "movers_from": grp, "movers": total, "with_both": len(g), "mean_before_2013Q3": np.average(pre["d"], weights=pre["w_0"]),
                         "n_before_2013Q3": len(pre), "n_event_1_12": int(e.between(1, 12).sum()), "est": r["main"][0], "lo": r["main"][2], "hi": r["main"][3],
                         "mde": 2.49 * r["main"][1], "lead_4_1": r["lead_4_1"][0], "lead_4_1_lo": r["lead_4_1"][2], "lead_4_1_hi": r["lead_4_1"][3],
                         "lead_8_5": r["lead_8_5"][0], "lead_8_5_lo": r["lead_8_5"][2], "lead_8_5_hi": r["lead_8_5"][3]})
    d = pd.DataFrame(rows)
    d.round(6).to_csv(OUT / "pay_change.csv", index=False)
    print(d.round(3).to_string())


if __name__ == "__main__":
    sys.exit(main())

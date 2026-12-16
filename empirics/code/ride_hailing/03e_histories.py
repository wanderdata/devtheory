"""WP11, step 3e: confirmed moves, the job left behind, second jobs and attrition (plan, addendum 3).

    python empirics/code/ride_hailing/03e_histories.py

Input: the committed histories.csv (step 2c) and panel.csv. Outputs: histories_effects.csv (effect of
entry on each flow or stock) and histories_shares.csv (shares of the additional entries, with the
share before entry).
"""
import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import did_lib as dl  # noqa: E402
from rh_config import OUT, SEED, tindex  # noqa: E402

spec = importlib.util.spec_from_file_location("rh_est", Path(__file__).resolve().parent / "03_estimates.py")
es = importlib.util.module_from_spec(spec)
spec.loader.exec_module(es)

S = ["F", "I", "U", "N"]
G = ["tradF", "tradI", "constr", "trade", "transp", "serv"]
P = ["pay1", "pay2", "pay3", "paynr"]
# analysis -> (total, parts); shares are parts over total
SETS = {"all entries": ("in_all", [f"in_{s}" for s in S]),
        "confirmed entries": ("c3_in_all", [f"c3_in_{s}" for s in S]),
        "confirmed exits": ("c3_out_all", [f"c3_out_{s}" for s in S]),
        "entries, two quarters before and after": ("c4_in_all", [f"c4_in_{s}" for s in S]),
        "exits, two quarters before and after": ("c4_out_all", [f"c4_out_{s}" for s in S]),
        "persistence": ("c3_base", ["c3_in_all"]),
        "entries by previous industry": ("in_job", [f"in_{g}" for g in G]),
        "confirmed entries by previous industry": ("c3_in_job", [f"c3_in_{g}" for g in G]),
        "entries by schooling": ("in_all", ["in_ed12", "in_lt12"]),
        "entries by previous pay": ("in_job", [f"in_{p}" for p in P]),
        "entries into any driving": ("any_all", [f"any_{s}" for s in S]),
        "entries into any driving from a formal job": ("any_F", ["any_F_keep", "any_F_leave", "any_F_keep_second"]),
        "second-job drivers by main job": ("second", ["second_F", "second_I"]),
        "entries, weighted for attrition": ("adj_in_all", [f"adj_in_{s}" for s in S]),
        "linking rate": ("link_all", []), "linking rate of drivers": ("link_driver", [])}


def main():
    h = pd.read_csv(OUT / "histories.csv")
    h["c3_in_job"] = h["c3_in_F"] + h["c3_in_I"]
    for k in ("3", "4"):
        for s in [*S, "all"]:
            h[f"c{k}_net_{s}"] = h[f"c{k}_in_{s}"] - h[f"c{k}_out_{s}"]
    p = pd.read_csv(OUT / "panel.csv")
    recs, _ = es.entry_records()
    cities, t, E, use = es.setup(p, recs)
    pre, ent = t < tindex(2013, 3), np.isfinite(E).any(1)
    sets = {**SETS, "confirmed net entries": ("c3_net_all", [f"c3_net_{s}" for s in S]),
            "net entries, two quarters before and after": ("c4_net_all", [f"c4_net_{s}" for s in S])}
    cols = list(dict.fromkeys(c for tot, parts in sets.values() for c in (tot, *parts)))
    pans = {c: dl.Panel(es.wide(h, c, cities, t), E, use) for c in cols}
    stats = {c: dl.statistics(q) for c, q in pans.items()}
    draws = dict(zip(cols, dl.bootstrap(pans[cols[0]], es.REPS, SEED, extra=[pans[c] for c in cols[1:]])))
    base = {c: float(np.nanmean(q.Y[ent][:, pre])) for c, q in pans.items()}
    rows, shares, done = [], [], {}
    for c in cols:
        r = es.summarise(stats[c], draws[c])
        ok = all(r[k][2] <= 0 <= r[k][3] for k in ("lead_4_1", "lead_8_5"))
        done[c] = ok and (r["main"][2] > 0 or r["main"][3] < 0)
        rows.append({"variable": c, "base": base[c], "est": r["main"][0], "lo": r["main"][2], "hi": r["main"][3], "mde": 2.49 * r["main"][1],
                     **{f"{k}{s}": r[k][i] for k in ("lead_4_1", "lead_8_5") for i, s in ((0, ""), (2, "_lo"), (3, "_hi"))},
                     "pretrend_ok": ok, "detectable": done[c]})
    for name, (tot, parts) in sets.items():
        if "net" in name:
            continue
        for c in parts:
            lo, hi = dl.interval(draws[c]["main"] / draws[tot]["main"])
            shares.append({"analysis": name, "part": c, "total": tot, "share_before": base[c] / base[tot],
                           "share_additional": stats[c]["main"] / stats[tot]["main"], "lo": lo, "hi": hi, "total_detectable": done[tot]})
    e, s = pd.DataFrame(rows), pd.DataFrame(shares)
    # weight of each group in employment (industries) or in the population 15+ (status, schooling) before entry
    col = {**{f"{a}in_{g}": f"emp_{g}" for g in G for a in ("", "c3_")}, "in_ed12": "pop_ed12",
           **{f"{a}in_{x}": f"pop_{x}" for x in S for a in ("", "c3_", "c4_")}, **{f"any_{x}": f"pop_{x}" for x in S}}
    bench = {c: float(np.nanmean(es.wide(h, v, cities, t)[ent][:, pre])) / 100 for c, v in col.items()}
    s["weight_before"] = s["part"].map(bench)
    e.to_csv(OUT / "histories_effects.csv", index=False)
    s.to_csv(OUT / "histories_shares.csv", index=False)
    print(e.drop(columns=["mde"]).round(3).to_string(), "\n", s.round(3).to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())

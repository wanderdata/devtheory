"""WP11, step 4: calibrate and solve the model (papers/WP11_ride_hailing/01_theory.md).

    python empirics/code/ride_hailing/04_model.py

Inputs: calibration_targets.csv and panel.csv (step 2). Outputs: calibration.csv, shock_size.csv,
model_main.csv, model_incidence.csv, model_path.csv, model_policies.csv, model_sensitivity.csv,
model_growth.csv, model_grid.csv. Amounts per job are in units of the pre-entry formal wage
including the benefits workers value; a job is a full-time equivalent.
"""
import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

import platform_model as m  # noqa: E402
from rh_config import OUT, ROOT, tindex  # noqa: E402

TAXI_SHARE = 0.6              # share of passenger drivers who drive taxis (assumption; ENOE pools them with buses)
COMPANY_DRIVERS, HOURS, FULL_TIME = 250_000, 23.2, 45    # company count, late 2018; hours online in Mexico (IDB 2019); full week
PESOS_PER_USD_2013 = 12.77    # annual average (from memory, OQ-98); used only for the aggregate in aggregates()

# Illustrative economies. Employment structure and relative earnings are assumptions, chosen to
# span the region; only Mexico is measured.
SCENARIOS = {
    "Mexico (ENOE cities)": {},
    "Higher formality": {"L_F": 0.42, "L_I": 0.17, "y_I": 0.70, "x_share": 0.18, "tau": 0.25},
    "Lower formality": {"L_F": 0.18, "L_I": 0.42, "y_I": 0.45, "x_share": 0.20, "tau": 0.20},
    "Small service exporter": {"L_F": 0.38, "L_I": 0.20, "y_I": 0.65, "x_share": 0.35, "tau": 0.18},
}


def save(rows, name):
    """Write a table. Values that are zero up to solver noise are written as zero, so that the
    output is the same on every machine."""
    d = rows if isinstance(rows, pd.DataFrame) else pd.DataFrame(rows)
    for k in d.columns[[pd.api.types.is_float_dtype(t) for t in d.dtypes]]:
        d[k] = d[k].where(d[k].abs() > 1e-9, 0.0).where(d[k].notna())
    d.to_csv(OUT / name, index=False)


def take_home_share():
    """Take-home pay of a formal worker over the value of the job to the worker, (1-tau)/(1-tau(1-beta))."""
    d = m.DEFAULTS
    return (1 - d["tau"]) / (1 - d["tau"] * (1 - d["beta"]))


def targets():
    t = pd.read_csv(OUT / "calibration_targets.csv").set_index("target")["value"]
    taxi = TAXI_SHARE * t["L_T"]
    # ENOE records take-home pay; the model's unit is the formal wage including valued benefits
    k = take_home_share()
    return {"L_F": t["L_F"], "L_I": t["L_I"] + t["L_T"] - taxi, "L_T": taxi, "x_share": t["x_share"],
            "y_I": k * t["y_I"], "y_T": k * t["y_T"]}


def shock_size():
    """Platform drivers in full-time equivalents as a share of the population 15+ of entered cities."""
    spec = importlib.util.spec_from_file_location("rh_est4", Path(__file__).resolve().parent / "03_estimates.py")
    es = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(es)
    p = pd.read_csv(OUT / "panel.csv")
    recs, _ = es.entry_records()
    now = tindex(2018, 4)
    served = [c for c, (a, stop) in recs.items() if np.isfinite(a) and a <= now and not (np.isfinite(stop) and now >= stop)]
    x = p[(p["t"] == now) & p["cd_a"].isin(served)]
    pop = float(x["pop"].sum())
    head = COMPANY_DRIVERS / pop
    fte = head * HOURS / FULL_TIME
    pd.Series({"company_drivers": COMPANY_DRIVERS, "population_15_served_survey_cities": pop, "cities": len(x),
               "headcount_share": head, "weekly_hours": HOURS, "full_time_hours": FULL_TIME, "fte_share": fte},
              name="value").rename_axis("item").to_csv(OUT / "shock_size.csv")
    return round(fte, 5)


def changes(c, b, e, jobs):
    """Development variables: change per 1,000 full-time jobs or as a share of the base."""
    inc = m.incidence(c, b, e)
    g, path = m.growth_path(c, e, b)
    real = lambda o: o["GNI"] / o["PC"]
    emp = lambda o: 1 - o["L_H"]
    informal = lambda o: o["L_I"] + o["L_T"] + o["L_P"]
    per = lambda x: 1000 * x / jobs
    return {"welfare_per_job": inc["total"] / jobs, "welfare_pct_gni": 100 * inc["total"] / b["GNI"],
            "ride_gain_per_job": inc["rides"] / jobs,
            "employment_per_1000": per(emp(e) - emp(b)), "formal_per_1000": per(e["L_F"] - b["L_F"]),
            "informal_services_per_1000": per(e["L_I"] - b["L_I"]), "taxi_per_1000": per(e["L_T"] - b["L_T"]),
            "nonemployed_per_1000": per(e["L_H"] - b["L_H"]),
            "tradable_per_1000": per(e["tradable_emp"] - b["tradable_emp"]),
            "informality_rate_pp": 100 * (informal(e) / emp(e) - informal(b) / emp(b)),
            "real_gni_pct": 100 * (real(e) / real(b) - 1), "real_gni_per_job": (real(e) - real(b)) / jobs,
            "real_gni_per_worker_pct": 100 * (real(e) / emp(e) / (real(b) / emp(b)) - 1),
            "gdp_less_gni_per_job": ((e["GDP_affiliate"] - e["GNI"]) - (b["GDP_affiliate"] - b["GNI"])) / jobs,
            "taxi_earnings_pct": 100 * ((e["yT"] / e["PC"]) / (b["yT"] / b["PC"]) - 1),
            "taxi_earnings_nominal_pct": 100 * (e["yT"] / b["yT"] - 1), "taxi_fare_pct": 100 * (e["pT"] / b["pT"] - 1),
            "licence_rent_pct": 100 * (e["R"] / b["R"] - 1) if b["R"] > 0 else np.nan,
            "formal_wage_real_pct": 100 * ((e["vF"] / e["PC"]) / (b["vF"] / b["PC"]) - 1),
            "informal_earnings_real_pct": 100 * ((e["yI"] / e["PC"]) / (b["yI"] / b["PC"]) - 1),
            "services_price_pct": 100 * (e["P"] / b["P"] - 1), "cpi_pct": 100 * (e["PC"] / b["PC"] - 1),
            "treasury_per_job": inc["treasury"] / jobs, "leaves_country_per_job": (e["fee_out"] + e["plant_pi"] * (1 - c["p"]["t_pi"])) / jobs,
            "vehicle_imports_per_job": (e["vehicles"] - b["vehicles"]) / jobs,
            "learning_growth_pp_year": 100 * g, "formal_productivity_20y_pct": 100 * path[20],
            "platform_earnings": e["yP"], "fare": e["pP"]}, inc


def aggregates(main_rows):
    """National totals: per-job results times the company's drivers in full-time equivalents and the
    annual formal wage (with valued benefits) of the calibration year, against UN national accounts GDP. Shares
    of model income are not used because survey incomes cover only part of national income."""
    t = pd.read_csv(OUT / "calibration_targets.csv").set_index("target")["value"]
    u = pd.read_csv(ROOT / "empirics" / "data" / "interim" / "lac_lp" / "un_va_cur_usd.csv")
    gdp = float(u[(u["iso3"] == "MEX") & (u["target"] == "GDP") & (u["year"] == 2013)]["value"].iloc[0]) * PESOS_PER_USD_2013
    jobs, wage = COMPANY_DRIVERS * HOURS / FULL_TIME, 12 * t["income_F_pesos_month"] / take_home_share()
    out = []
    for r in main_rows:
        for k in ("welfare_per_job", "ride_gain_per_job", "leaves_country_per_job", "treasury_per_job", "vehicle_imports_per_job"):
            v = r[k] * jobs * wage
            out.append({"shock": r["shock"], "item": k.replace("_per_job", ""), "jobs_fte": jobs, "billion_pesos_2013": v / 1e9, "pct_gdp_2013": 100 * v / gdp})
    save(out, "model_aggregates.csv")


def matched_elasticity(base, s):
    """Demand elasticity of rides at which the net change in drivers per platform job equals the
    survey estimate (main estimate of P55 over the size of the shock). Chosen after the estimates
    were seen (D-095); the baseline keeps the planned value."""
    est = pd.read_csv(OUT / "estimates.csv").set_index("outcome").loc["driver"]
    net = {k: est[k] / 100 / s for k in ("est", "lo", "hi", "year1", "year3")}

    def gap(eps, target):
        c = m.calibrate(m.params(**base, eps=eps))
        b, e = m.solve(c), m.solve_entry(c, s)
        return 1 + (e["L_T"] - b["L_T"]) / s - target
    return float(brentq(gap, 1.1, 12, args=(net["est"],))), float(brentq(gap, 1.0001, 12, args=(net["lo"],))), net


def main():
    base = targets()
    s = shock_size()
    c = m.calibrate(m.params(**base))
    b = m.solve(c)
    p = c["p"]
    notes = {"L_F": "ENOE", "L_I": "ENOE; includes passenger drivers other than taxis", "L_T": "ENOE x assumed taxi share", "x_share": "ENOE",
             "y_I": "ENOE, take-home pay converted", "y_T": "ENOE, take-home pay converted", "psi": "solved: services market clears"}
    label = {"L_F": "Formal employment, share of population 15+", "L_I": "Informal services employment, share of population 15+",
             "L_T": "Taxi drivers, share of population 15+", "x_share": "Tradable share of formal employment",
             "y_I": "Informal earnings relative to the formal wage", "y_T": "Taxi drivers' earnings relative to the formal wage",
             "alpha": "Labour exponent of formal firms", "c_T": "Vehicle costs per taxi driver (formal wages)",
             "c_P": "Vehicle costs per platform driver (formal wages)", "rent0": "Licence rent per taxi (formal wages)",
             "util": "Utilisation relative to taxis", "eps": "Demand elasticity of rides", "sigma": "Substitution, taxi and platform rides",
             "e_part": "Participation elasticity", "e_mid": "Elasticity, formal against self-directed work", "e_low": "Elasticity within self-directed work",
             "psi": "Tradable share of spending other than rides", "tau": "Labour taxes and contributions, share of formal labour cost",
             "beta": "Share of contributions valued by workers", "t_P": "Taxes withheld, share of the fare", "ss_P": "Contribution on platform earnings",
             "t_pi": "Tax on the plant's profits", "fee": "Commission, share of the fare", "fee_cost": "Resource cost, share of the commission",
             "dom_spend": "Domestic services bought, share of the commission", "foreign": "Foreign owner",
             "learn": "Learning per unit of tradable formal employment", "share_N": "Learning weight of other formal employment"}
    pd.DataFrame([{"parameter": k, "description": label[k], "value": p[k], "basis": notes.get(k, "see paper, Table A1")} for k in p]).to_csv(
        OUT / "calibration.csv", index=False)

    # main comparison: foreign platform, the same platform with a domestic owner, a foreign formal plant
    rows, incs = [], []
    e = m.solve_entry(c, s)
    cd = m.calibrate(m.params(**base, foreign=False))
    variants = {"Foreign platform": (c, b, e), "Domestic platform": (cd, m.solve(cd), m.solve_entry(cd, s)),
                "Foreign tradable plant": (c, b, m.solve(c, LZ=s))}
    eps, eps_lo, net = matched_elasticity(base, s)
    cm = m.calibrate(m.params(**base, eps=eps))
    bm = m.solve(cm)
    variants["Foreign platform, survey-matched demand"] = (cm, bm, m.solve_entry(cm, s))
    cmd = m.calibrate(m.params(**base, eps=eps, foreign=False))
    variants["Domestic platform, survey-matched demand"] = (cmd, m.solve(cmd), m.solve_entry(cmd, s))
    pd.Series({"eps_matched": eps, "eps_at_lower_bound": eps_lo, **{f"net_drivers_per_job_{k}": v for k, v in net.items()},
               "net_drivers_per_job_baseline": 1 + (e["L_T"] - b["L_T"]) / s}, name="value").rename_axis("item").to_csv(
        OUT / "matched_elasticity.csv")
    for k, (cc, bb, ee) in variants.items():
        r, inc = changes(cc, bb, ee, s)
        rows.append({"shock": k, "jobs_share": s, **r})
        incs += [{"shock": k, "group": g, "per_job": v / s} for g, v in inc.items()]
    save(rows, "model_main.csv")
    aggregates(rows)
    save(incs, "model_incidence.csv")
    pd.DataFrame([{"shock": k, "year": y, "formal_productivity_pct": 100 * v} for k, (cc, bb, ee) in variants.items()
                  for y, v in enumerate(m.growth_path(cc, ee, bb)[1])]).to_csv(OUT / "model_growth.csv", index=False)

    # size of the shock
    path = []
    for z in np.round(np.linspace(0.0005, 0.008, 16), 5):
        ee = m.solve_entry(c, z)
        r, _ = changes(c, b, ee, z)
        path.append({"jobs_share": z, "licences_bind": ee["licences_bind"], "licence_rent": ee["R"], "yT": ee["yT"], "pT": ee["pT"],
                     "L_T": ee["L_T"], **r})
    save(path, "model_path.csv")

    # policies: ride quality (omega_P) held at its main value, so platform employment responds
    pol = []
    for label, kw in {"Baseline": {}, "Commission capped at 15%": {"fee": 0.15}, "Domestic owner": {"foreign": False},
                      "Social security contribution of 20% of net earnings": {"ss_P": 0.20}, "Taxes of 8% withheld on fares": {"t_P": 0.08},
                      "Commission of 35%": {"fee": 0.35}}.items():
        cp = m.calibrate(m.params(**base))
        cp["p"].update(kw)
        if "fee" in kw:                         # intermediation costs per unit of fare do not change with the commission
            f = p["fee"] / kw["fee"]
            cp["p"]["fee_cost"], cp["p"]["dom_spend"] = p["fee_cost"] * f, p["dom_spend"] * f
        ee = m.solve(cp, wP=e["omega_P"], guess=e["x"])
        pol.append({"policy": label, "jobs_share": ee["L_P"], "jobs_vs_baseline_pct": 100 * (ee["L_P"] / e["L_P"] - 1),
                    "platform_earnings_pct": 100 * (ee["yP"] / e["yP"] - 1), "fare_pct": 100 * (ee["pP"] / e["pP"] - 1),
                    "welfare_per_baseline_job": (ee["welfare"] - b["welfare"]) / s,
                    "treasury_per_baseline_job": (ee["T"] - b["T"]) / s,
                    "payroll_per_baseline_job": (ee["tax_payroll"] - b["tax_payroll"]) / s, "formal_per_1000": 1000 * (ee["L_F"] - b["L_F"]) / s, "leaves_country_per_baseline_job": ee["fee_out"] / s,
                    "platform_profit_share_of_fares": ee["fee"] / ee["fares"] - ee["cost"] / ee["fares"]})
    save(pol, "model_policies.csv")

    # gain from a domestic owner by the platform's profit margin (share of the fare), same commission
    own = []
    for margin in (0.0, 0.05, 0.10, 0.15, 0.20, 0.25):
        r = {}
        for foreign in (True, False):
            co = m.calibrate(m.params(**base, fee_cost=1 - margin / p["fee"], dom_spend=min(p["dom_spend"], 1 - margin / p["fee"]), foreign=foreign))
            r[foreign] = m.incidence(co, m.solve(co), m.solve_entry(co, s))["total"] / s
        own.append({"profit_margin_pct_fare": 100 * margin, "welfare_foreign": r[True], "welfare_domestic": r[False], "gain_domestic_owner": r[False] - r[True]})
    save(own, "model_ownership.csv")
    # residual demand elasticity facing the platform, and the profit-maximising margin it implies (Proposition 6,
    # riders' side only)
    sP = e["sh"]["P"] / (e["sh"]["P"] + e["sh"]["T"])
    er = p["sigma"] * (1 - sP) + p["eps"] * sP
    avg0, avg1 = b["yT"], (e["yT"] * e["L_T"] + e["yP"] * s) / (e["L_T"] + s)
    pd.Series({"platform_share_of_ride_spending": sP, "residual_elasticity": er, "implied_margin_pct_fare": 100 / er,
               "calibrated_margin_pct_fare": 100 * p["fee"] * (1 - p["fee_cost"]), "elasticity_needed": 1 / (p["fee"] * (1 - p["fee_cost"])),
               "taxi_and_platform_earnings_pct": 100 * (avg1 / avg0 - 1),
               "all_passenger_drivers_earnings_pct": 100 * ((avg1 * (e["L_T"] + s) + b["yT"] * (1 / TAXI_SHARE - 1) * b["L_T"])
                                                            / (e["L_T"] + s + (1 / TAXI_SHARE - 1) * b["L_T"]) / avg0 - 1)},
              name="value").rename_axis("item").to_csv(OUT / "model_consistency.csv")

    # sensitivity of the main results, one parameter at a time. With the number of platform jobs given,
    # utilisation only rescales the unit of platform rides, and the cost share of the commission
    # matters only with a domestic owner, so neither is listed.
    sens = []
    cases = [("sigma", "Substitution between taxi and platform rides", (1.5, 5.0)), ("eps", "Demand elasticity of rides", (0.8, 1.5)),
             ("rent0", "Licence rent before entry", (0.0, 0.3)),
             ("c_P", "Vehicle costs of platform drivers", (0.45, 0.75)),
             ("e_part", "Participation elasticity", (0.05, 0.45)), ("e_mid", "Formal versus self-directed supply elasticity", (1.0, 3.0)),
             ("alpha", "Labour exponent of formal firms", (0.5, 0.75)), ("t_P", "Taxes withheld on fares", (0.0, 0.08)),
             ("tau", "Labour tax wedge", (0.1, 0.3)), ("taxi_share", "Share of passenger drivers who drive taxis", (0.4, 0.8)),
             ("size", "Size of the shock", (0.5 * s, 2 * s))]
    for key, label, vals in cases:
        for v in vals:
            kw, z = dict(base), s
            if key == "size":
                z = v
            elif key == "taxi_share":
                tot = base["L_T"] / TAXI_SHARE
                kw["L_T"], kw["L_I"] = v * tot, base["L_I"] + (TAXI_SHARE - v) * tot
            else:
                kw[key] = v
            cc = m.calibrate(m.params(**kw))
            bb = m.solve(cc)
            r, inc = changes(cc, bb, m.solve_entry(cc, z), z)
            sens.append({"parameter": label, "value": v, **{k: r[k] for k in ("welfare_per_job", "formal_per_1000", "employment_per_1000",
                         "tradable_per_1000", "real_gni_pct", "treasury_per_job", "taxi_earnings_nominal_pct")}})
    save(sens, "model_sensitivity.csv")

    # grid for the app
    grid = []
    for name, kw in SCENARIOS.items():
        for sig in (1.5, 2.5, 5.0):
            for ela in (1.1, round(eps, 4)):
                for foreign in (True, False):
                    cc = m.calibrate(m.params(**{**base, **kw}, sigma=sig, eps=ela, foreign=foreign))
                    bb = m.solve(cc)
                    for z in (0.001, 0.002, 0.003, 0.004, 0.006, 0.008):
                        r, inc = changes(cc, bb, m.solve_entry(cc, z), z)
                        grid.append({"economy": name, "sigma": sig, "eps": ela, "foreign": foreign, "jobs_share": z, **r,
                                     **{f"inc_{k}": v / z for k, v in inc.items()}})
        cc = m.calibrate(m.params(**{**base, **kw}))
        bb = m.solve(cc)
        for z in (0.001, 0.002, 0.003, 0.004, 0.006, 0.008):
            r, inc = changes(cc, bb, m.solve(cc, LZ=z), z)
            grid.append({"economy": name, "sigma": np.nan, "eps": np.nan, "foreign": "plant", "jobs_share": z, **r,
                         **{f"inc_{k}": v / z for k, v in inc.items()}})
    save(grid, "model_grid.csv")
    print("shock", s)
    print(pd.DataFrame(rows).set_index("shock").T.round(3).to_string())
    print(pd.DataFrame(incs).pivot(index="group", columns="shock", values="per_job").round(3).to_string())
    print(pd.DataFrame(pol).round(3).to_string())
    print(pd.DataFrame(sens).round(3).to_string())
    print(pd.DataFrame(path)[["jobs_share", "licences_bind", "licence_rent", "taxi_earnings_nominal_pct", "taxi_per_1000", "formal_per_1000", "welfare_per_job"]].round(4).to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())

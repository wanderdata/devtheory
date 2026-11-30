"""Step 02: estimates for P52-P54 and descriptive tables (WP10), as specified in the plan.

Outputs (empirics/output/sti_gov/):
  p52_events.csv        STI-body budget events: change, noise band, classification
  p53_events.csv        R&D-funding events: difference-in-differences against controls, placebo rank
  p53_pooled.csv        pooled sign-aligned estimate, placebo quantiles, MDE (main and robustness samples)
  p54_regression.csv    country-mean regression on governance type (main and robustness)
  p54_country_means.csv the country means used in P54
  rd_by_model_year.csv  mean of measure 4 by governance type and year (country-year classification)
  rd_latest.csv         latest year with measure 4 per country
"""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

from config import (BODY_EVENTS, CONTROLS, EXCLUDE_R, MIN_GERD, MODELS, N_DRAWS, OUTPUT, PROCESSED, RD_EVENTS,
                    SEED, YEARS)


# ---------------------------------------------------------------- shared helpers
def window_change(series, pre, post):
    """Mean log level over the available post years minus the same over the pre years."""
    s = series.dropna()
    a, b = s[s.index.isin(pre)], s[s.index.isin(post)]
    if a.empty or b.empty:
        return np.nan
    return float(np.log(b).mean() - np.log(a).mean())


def main_sample(rd, include_all=False):
    m = rd.groupby("iso3")["gerd_gdp"].mean()
    keep = m.index if include_all else m[m >= MIN_GERD].index
    return [c for c in keep if c not in EXCLUDE_R]


# ---------------------------------------------------------------- P52
def p52(points):
    rows = []
    for label, iso, sign, perim, pre, post in BODY_EVENTS:
        s = points[(points["iso3"] == iso) & (points["perimeter"] == perim)].set_index("year")["value"].sort_index()
        if perim == "lead_body" and iso == "COL":
            s = s[points[(points["iso3"] == iso) & (points["perimeter"] == perim)].set_index("year")["unit"]
                  .reindex(s.index).eq("% of PGN")]
        delta = sign * window_change(s, pre, post)
        windows = set()
        for lab2, iso2, _, per2, pre2, post2 in BODY_EVENTS:
            if iso2 == iso and per2 == perim:
                yrs = pre2 + post2
                windows |= set(range(min(yrs), max(yrs) + 1))
        out = s[~s.index.isin(windows)]
        consec = [(y, y + 1) for y in out.index if y + 1 in out.index]
        if len(consec) >= 3:
            noise = float(np.std([np.log(out[b]) - np.log(out[a]) for a, b in consec], ddof=1))
            noise_rule = f"SD of {len(consec)} year-to-year log changes outside the event windows"
        else:
            pre_vals = np.log(s[s.index.isin(pre)])
            noise = float(pre_vals.std(ddof=1))
            noise_rule = f"SD of log levels in the {len(pre_vals)} pre years"
        pre_s = s[s.index.isin(pre)]
        slope = (float(np.polyfit(pre_s.index, np.log(pre_s.values), 1)[0]) if len(pre_s) >= 2 else np.nan)
        cls = "as predicted" if delta > noise else ("against" if delta < -noise else "within noise")
        rows.append(dict(event=label, iso3=iso, sign=sign, measure=perim,
                         pre_years=" ".join(map(str, [y for y in pre if y in s.index])),
                         post_years=" ".join(map(str, [y for y in post if y in s.index])),
                         pre_mean=float(pre_s.mean()), post_mean=float(s[s.index.isin(post)].mean()),
                         delta_signed=delta, noise=noise, noise_rule=noise_rule, pre_slope=slope,
                         classification=cls))
    ev = pd.DataFrame(rows)
    n_pred, n_against = (ev["classification"] == "as predicted").sum(), (ev["classification"] == "against").sum()
    n_noise = (ev["classification"] == "within noise").sum()
    if n_pred >= 2 and n_against == 0:
        verdict = "supported"
    elif n_pred == 0 and (n_against + n_noise) >= 2:
        verdict = "rejected"
    else:
        verdict = "inconclusive"
    ev["verdict_P52"] = verdict
    return ev


# ---------------------------------------------------------------- P53
def p53(rd, include_all=False):
    sample = main_sample(rd, include_all)
    y = rd[rd["iso3"].isin(sample)].pivot(index="year", columns="iso3", values="gov_rd_exp")
    controls = [c for c in CONTROLS if c in y.columns]
    if include_all:
        gov = pd.read_csv(PROCESSED / "governance_panel.csv")
        g = gov[gov["year"].isin(YEARS)].groupby("iso3")["model"].nunique()
        extra = [c for c in y.columns if c not in controls and g.get(c, 2) == 1
                 and c not in [e[1] for e in RD_EVENTS] and c != "BRA" and y[c].notna().sum() >= 8]
        controls += extra
    rows, plac = [], {}
    for label, iso, sign, pre, post in RD_EVENTS:
        ch = {c: window_change(y[c], pre, post) for c in controls}
        ch = {c: v for c, v in ch.items() if np.isfinite(v)}
        med = float(np.median(list(ch.values())))
        did = window_change(y[iso], pre, post) - med
        p = np.array([ch[c] - np.median([v for k, v in ch.items() if k != c]) for c in ch])
        plac[label] = p
        pre_s = y[iso][y.index.isin(pre)].dropna()
        rows.append(dict(event=label, iso3=iso, sign=sign, pre=" ".join(map(str, pre)), post=" ".join(map(str, post)),
                         treated_change=did + med, control_median_change=med, did=did, signed_did=sign * did,
                         n_controls=len(ch), placebo_share_below=float((sign * p < sign * did).mean()),
                         pre_slope=(float(np.polyfit(pre_s.index, np.log(pre_s.values), 1)[0])
                                    if len(pre_s) >= 2 else np.nan)))
    ev = pd.DataFrame(rows)
    pooled = float(ev["signed_did"].mean())
    rng = np.random.default_rng(SEED)
    draws = np.mean([sign * rng.choice(plac[label], N_DRAWS) for label, _, sign, _, _ in RD_EVENTS], axis=0)
    q50, q90 = float(np.median(draws)), float(np.quantile(draws, 0.90))
    mde = q90 - q50
    ups_pos = int(((ev["sign"] == 1) & (ev["did"] > 0)).sum())
    if pooled > q90 and ups_pos >= 3:
        verdict = "supported"
    elif pooled <= 0 and pooled + mde < 0.15:
        verdict = "rejected"
    else:
        verdict = "inconclusive"
    pooled_row = pd.DataFrame([dict(sample="all countries with data" if include_all else "main",
                                    pooled=pooled, placebo_median=q50, placebo_q90=q90, mde=mde,
                                    p_one_sided=float((draws >= pooled).mean()), upgrades_positive=ups_pos,
                                    n_controls=int(ev["n_controls"].iloc[0]), verdict_P53=verdict)])
    return ev.assign(sample=pooled_row["sample"].iloc[0]), pooled_row


# ---------------------------------------------------------------- P54
def p54(rd, include_all=False):
    sample = main_sample(rd, include_all)
    d = rd[rd["iso3"].isin(sample)].dropna(subset=["gov_rd_exp"])
    d = d[d["model"].isin(MODELS)]
    rows = []
    for iso, g in d.groupby("iso3"):
        counts = g["model"].value_counts()
        top = counts[counts == counts.max()].index
        # Tie between two statuses (Spain, five years each): take the status of the latest year (D-078).
        modal = top[0] if len(top) == 1 else g.sort_values("year")["model"].iloc[-1]
        rows.append(dict(iso3=iso, name=g["name"].iloc[0], model=modal, n_years=len(g),
                         gov_rd_exp=g["gov_rd_exp"].mean(), gov_rd_gdp=g["gov_rd_gdp"].mean(),
                         gdp_pc=g["gdp_pc"].mean()))
    cm = pd.DataFrame(rows)
    cm["log_y"] = np.log(cm["gov_rd_exp"])
    cm["log_gdp_pc"] = np.log(cm["gdp_pc"])
    cm["model"] = pd.Categorical(cm["model"], categories=MODELS)
    fit = smf.ols("log_y ~ C(model, Treatment('ministry')) + log_gdp_pc", data=cm).fit(cov_type="HC1")
    ci = fit.conf_int(alpha=0.10)
    out = []
    for name in fit.params.index:
        term = name.replace("C(model, Treatment('ministry'))[T.", "").replace("]", "")
        out.append(dict(term=term, coef=fit.params[name], se=fit.bse[name], ci90_low=ci.loc[name, 0],
                        ci90_high=ci.loc[name, 1]))
    reg = pd.DataFrame(out)
    c = reg.set_index("term").loc["centre_of_government"]
    verdict = ("supported" if c["ci90_low"] > -0.25 else "rejected" if c["ci90_high"] < 0 else "inconclusive")
    reg["n"] = int(fit.nobs)
    reg["sample"] = "all countries with data" if include_all else "main"
    reg["verdict_P54"] = verdict
    return reg, cm.assign(sample=reg["sample"].iloc[0])


def p54_leave_one_out(cm):
    """Post-result diagnostic (D-078, not in the plan): the centre_of_government coefficient
    with each country dropped in turn. The verdict stays on the pre-specified regression."""
    rows = []
    for iso in cm["iso3"]:
        d = cm[cm["iso3"] != iso]
        fit = smf.ols("log_y ~ C(model, Treatment('ministry')) + log_gdp_pc", data=d).fit(cov_type="HC1")
        name = "C(model, Treatment('ministry'))[T.centre_of_government]"
        ci = fit.conf_int(alpha=0.10).loc[name]
        rows.append(dict(dropped=iso, coef=fit.params[name], ci90_low=ci[0], ci90_high=ci[1], n=int(fit.nobs)))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- descriptives
def descriptives(rd):
    sample = main_sample(rd)
    d = rd[rd["iso3"].isin(sample) & rd["model"].isin(MODELS)].dropna(subset=["gov_rd_exp"])
    by = (d.groupby(["model", "year"]).agg(mean_gov_rd_exp=("gov_rd_exp", "mean"),
                                           median_gov_rd_exp=("gov_rd_exp", "median"),
                                           n=("iso3", "nunique"),
                                           countries=("iso3", lambda s: " ".join(sorted(s))))
          .reset_index())
    latest = (rd.dropna(subset=["gov_rd_exp"]).sort_values("year").groupby("iso3").tail(1)
              .sort_values("gov_rd_exp", ascending=False))
    return by, latest[["iso3", "name", "year", "model", "gerd_gdp", "gov_share", "gov_rd_gdp", "weo_govexp_gdp",
                       "gov_rd_exp"]]


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    rd = pd.read_csv(PROCESSED / "rd_panel.csv")
    points = pd.read_csv(PROCESSED / "body_points.csv")
    f = dict(index=False, float_format="%.6g")
    e52 = p52(points)
    e52.to_csv(OUTPUT / "p52_events.csv", **f)
    ev_m, pool_m = p53(rd)
    ev_a, pool_a = p53(rd, include_all=True)
    pd.concat([ev_m, ev_a]).to_csv(OUTPUT / "p53_events.csv", **f)
    pd.concat([pool_m, pool_a]).to_csv(OUTPUT / "p53_pooled.csv", **f)
    reg_m, cm_m = p54(rd)
    reg_a, cm_a = p54(rd, include_all=True)
    pd.concat([reg_m, reg_a]).to_csv(OUTPUT / "p54_regression.csv", **f)
    pd.concat([cm_m, cm_a]).to_csv(OUTPUT / "p54_country_means.csv", **f)
    loo = p54_leave_one_out(cm_m)
    loo.to_csv(OUTPUT / "p54_leave_one_out.csv", **f)
    print(loo.round(3).to_string(index=False))
    by, latest = descriptives(rd)
    by.to_csv(OUTPUT / "rd_by_model_year.csv", **f)
    latest.to_csv(OUTPUT / "rd_latest.csv", **f)
    print(e52[["event", "delta_signed", "noise", "classification"]].to_string(index=False))
    print("P52:", e52["verdict_P52"].iloc[0])
    print(ev_m[["event", "did", "placebo_share_below"]].to_string(index=False))
    print(pd.concat([pool_m, pool_a]).to_string(index=False))
    print(pd.concat([reg_m, reg_a])[["sample", "term", "coef", "ci90_low", "ci90_high", "n", "verdict_P54"]]
          .to_string(index=False))


if __name__ == "__main__":
    main()

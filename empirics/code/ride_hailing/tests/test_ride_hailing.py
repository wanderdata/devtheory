"""Tests for WP11: model identities and propositions, and the staggered-entry estimator on
synthetic data with known effects."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pytest

CODE = Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location(f"rh_{name}", CODE / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = m
    spec.loader.exec_module(m)
    return m


pm, dl = load("platform_model"), load("did_lib")


@pytest.mark.parametrize("kw", [{}, {"foreign": False}, {"rent0": 0.0}, {"sigma": 5.0}, {"ss_P": 0.2}])
def test_equilibrium_reproduces_targets_and_walras(kw):
    c = pm.calibrate(pm.params(**kw))
    b, e = pm.solve(c), pm.solve_entry(c, 0.004)
    for j in ("F", "I", "T"):
        assert b[f"L_{j}"] == pytest.approx(c["p"][f"L_{j}"], abs=1e-9)
    for o in (b, e):
        assert abs(o["walras"]) < 1e-9
        assert sum(o[f"L_{j}"] for j in "HFITP") == pytest.approx(1)
    assert e["L_P"] == pytest.approx(0.004, abs=1e-9)
    inc = pm.incidence(c, b, e)
    assert sum(v for k, v in inc.items() if k != "total") == pytest.approx(inc["total"], abs=1e-10)


def test_licences_bind_for_small_entry_and_not_for_large():
    c = pm.calibrate(pm.params())
    small, large = pm.solve_entry(c, 5e-4), pm.solve_entry(c, 0.006)
    assert small["licences_bind"] and small["L_T"] == pytest.approx(c["Lbar"]) and small["R"] < c["p"]["rent0"]
    assert not large["licences_bind"] and abs(large["R"]) < 1e-9 and large["L_T"] < c["Lbar"]


def test_regimes_fall_back_when_every_licence_used_has_no_root():
    calls = []

    def one(binding):
        calls.append(binding)
        if binding:
            raise RuntimeError("no equilibrium")
        return {"R": 0.0}
    assert pm._regimes(one) == {"R": 0.0} and calls == [True, False]


def test_case_that_needs_the_fallback_is_an_equilibrium_with_zero_rent():
    """Demand elasticity 0.8 at 0.356% (a sensitivity case of the paper): no root with every licence used."""
    c = pm.calibrate(pm.params(eps=0.8))
    e = pm.solve_entry(c, 0.00356)
    assert not e["licences_bind"] and abs(e["R"]) < 1e-9 and abs(e["walras"]) < 1e-9
    assert e["L_P"] == pytest.approx(0.00356, abs=1e-9) and e["L_T"] <= c["Lbar"] + 1e-12


@pytest.mark.parametrize("kw", [{}, {"foreign": False}, {"ss_P": 0.2}])
@pytest.mark.parametrize("policy", ["t_P", "fee", "ss_P"])
def test_proposition_1_wedge_formula(kw, policy):
    """The welfare change from a small policy change equals quantity changes valued at wedges."""
    c, c2 = pm.calibrate(pm.params(**kw)), pm.calibrate(pm.params(**kw))
    e = pm.solve_entry(c, 0.003)
    c2["p"][policy] += 1e-5
    e2 = pm.solve(c2, wP=e["omega_P"], guess=e["x"])
    assert e2["welfare"] - e["welfare"] == pytest.approx(sum(pm.wedge_formula(c, e, e2).values()), rel=1e-4)


def synthetic(effect=0.5, n_treated=24, n_never=12, nt=40, seed=1, trend=0.0):
    """Two-way effects plus noise; staggered entry with effects that grow with exposure."""
    rng = np.random.default_rng(seed)
    nc = n_treated + n_never
    start = np.full(nc, np.nan)
    start[:n_treated] = rng.integers(16, 34, n_treated)
    t = np.arange(nt)
    E = t[None, :] - start[:, None]
    ramp = np.clip(E, 0, 12) / 12 * effect
    Y = rng.normal(0, 2, nc)[:, None] + np.cumsum(rng.normal(0, .3, nt))[None, :] + rng.normal(0, .1, (nc, nt))
    Y = Y + np.nan_to_num(np.where(E >= 0, ramp, 0)) + trend * np.isfinite(start)[:, None] * t
    return Y, E, np.where(E >= 0, ramp, 0)


def test_imputation_recovers_heterogeneous_effects():
    Y, E, truth = synthetic()
    p = dl.Panel(Y, E)
    s = dl.statistics(p)
    true = dl.average(np.where(np.nan_to_num(E, nan=-9) >= 0, truth, np.nan), E, p.w, 1, 12)
    assert s["main"] == pytest.approx(true, abs=0.04)
    assert abs(s["lead_4_1"]) < 0.06 and abs(s["lead_8_5"]) < 0.06
    lo, hi = dl.interval(dl.bootstrap(p, 200, 3)["main"])
    assert lo < true < hi and lo > 0


def test_fast_fixed_effects_match_dummy_regression():
    """The reduced normal equations give the same fit and slopes as a regression on dummies, with
    weights, missing observations and a covariate."""
    Y, E, _ = synthetic(n_treated=8, n_never=4, nt=20, seed=7)
    rng = np.random.default_rng(0)
    M = rng.uniform(0.5, 2, Y.shape) * (rng.random(Y.shape) > 0.2)
    X = rng.normal(size=(*Y.shape, 2))
    a, g, s = dl.fit_fe(Y, M, X)
    c, t = np.nonzero(M)
    D = np.zeros((len(c), 12 + 20 + 2))
    D[np.arange(len(c)), c] = 1
    D[np.arange(len(c)), 12 + t] = 1
    D[:, 32:] = X[c, t]
    w = np.sqrt(M[c, t])
    b = np.linalg.lstsq(D * w[:, None], Y[c, t] * w, rcond=None)[0]
    assert np.allclose((a[:, None] + g[None] + X @ s)[c, t], D @ b, atol=1e-9) and np.allclose(s, b[32:], atol=1e-9)


def test_leads_detect_a_differential_trend():
    Y, E, _ = synthetic(effect=0.0, trend=0.03)
    assert dl.statistics(dl.Panel(Y, E))["lead_4_1"] > 0.15


def test_randomisation_p_value_is_small_with_effect_and_large_without():
    for eff, check in ((0.5, lambda p: p < 0.02), (0.0, lambda p: p > 0.05)):
        Y, E, _ = synthetic(effect=eff, seed=4)
        build = lambda en: (np.array(en), np.ones_like(Y, bool))
        _, _, p = dl.randomisation(Y, np.ones_like(Y), list(E), build, 199, 5)
        assert check(p)


def test_published_values():
    """Numbers quoted in the paper (changing one is a decision, see CLAUDE.md)."""
    import pandas as pd
    out = CODE.parents[2] / "empirics" / "output" / "ride_hailing"
    e = pd.read_csv(out / "estimates.csv").set_index("outcome")
    assert e.loc["driver", ["est", "lo", "hi"]].round(2).tolist() == [0.22, 0.14, 0.30]
    assert e.loc["driver_ed12", ["est", "lo", "hi"]].round(1).tolist() == [5.5, 3.1, 7.6]
    assert e.loc["driver_lnw", ["est", "lo", "hi"]].round(2).tolist() == [0.02, -0.02, 0.06]
    assert e["verdict"].dropna().tolist() == ["supported", "supported", "rejected", "not interpretable (pre-trend)",
                                              "inconclusive", "inconclusive"]
    s = pd.read_csv(out / "origin_shares.csv").set_index("origin")
    assert s.loc["F", ["share_additional_entries", "lo", "hi"]].astype(float).round(2).tolist() == [0.33, 0.21, 0.43]
    m = pd.read_csv(out / "model_main.csv").set_index("shock")["welfare_per_job"].round(2)
    assert m["Foreign platform"] == 1.52 and m["Domestic platform"] == 1.60 and m["Foreign platform, survey-matched demand"] == 1.40


def test_entry_records_are_complete():
    import pandas as pd
    d = pd.read_csv(CODE / "inputs" / "platform_entry.csv", dtype=str)
    assert len(d) == 39 and d["cd_a"].is_unique and d["source"].str.startswith("http").all()


def test_search_files_are_unmodified_and_link_to_one_scale():
    """The downloads match the hashes in the source README; Mexico City agrees across the eight files."""
    import hashlib
    se = load("03c_searches")
    readme = (se.SRC.parent / "README.md").read_text(encoding="utf-8")
    files = sorted(se.SRC.glob("*.csv"))
    assert len(files) == 17
    for f in files:
        assert f"`{hashlib.sha256(f.read_bytes()).hexdigest()}`" in readme, f.name
    w, links = se.build()
    assert len(w) == 32 * 179 and not w.duplicated(["state", "month"]).any() and w["rides"].notna().all()
    r = links[links["series"] == "rides"]
    assert (r["max_abs_residual"] < 1).all() and not r["coarse"].any()
    assert w.loc[w["state"] == 9, "rides"].max() == 100


def test_link_recovers_a_known_scale():
    import pandas as pd
    se = load("03c_searches")
    ref = pd.Series(np.linspace(0, 100, 60))
    own = (ref * 0.4).round()
    assert se.link(ref, own, 10) == pytest.approx(2.5, rel=0.01)


def test_largest_rise_finds_a_known_month():
    import pandas as pd
    se = load("03c_searches")
    i = pd.period_range("2012-01", "2019-12", freq="M").astype(str)
    x = pd.Series(np.where(i >= "2016-03", 40.0, 5.0), index=i)
    assert se.largest_rise(x) == ("2016-03", 35.0)


def test_published_search_checks():
    """Numbers quoted in the paper's annex and in D-098."""
    import pandas as pd
    c = pd.read_csv(CODE.parents[2] / "empirics" / "output" / "ride_hailing" / "searches_checks.csv").set_index("check")["value"]
    assert c["timing: median months from launch to the largest rise"] == 0
    assert c["timing: states with the largest rise within 3 months of launch"] == 15
    assert round(c["proxy: Pearson correlation, all states"], 2) == 0.65
    assert round(c["proxy: Pearson correlation, states with a launch by 2019-07"], 2) == 0.44


def test_first_sustained_month():
    import pandas as pd
    sc = load("03d_search_checks")
    i = pd.period_range("2016-01", periods=14, freq="M").astype(str)
    x = pd.Series([0, 3, 0, 0, 0, 0, 2, 0, 1, 1, 1, 1, 1, 1], index=i, dtype=float)      # one isolated month first
    assert sc.first_sustained(x) == "2016-07"
    assert sc.first_sustained(x * 0) is None


def test_anderson_rubin_covers_the_slope_and_is_unbounded_with_a_weak_instrument():
    sc = load("03d_search_checks")
    rng = np.random.default_rng(0)
    hits = 0
    for _ in range(2000):
        z, v = rng.normal(size=60), rng.normal(size=60)
        x = z + v
        lo, hi, ok = sc.anderson_rubin(2 * x + 0.8 * v + rng.normal(size=60), x, z, span=20, step=0.02)
        hits += ok and lo <= 2 <= hi
    assert 0.87 <= hits / 2000 <= 0.94
    assert not sc.anderson_rubin(rng.normal(size=60), rng.normal(size=60), rng.normal(size=60), span=20, step=0.02)[2]


def test_published_checks_with_searches():
    """Numbers quoted in section 5.5 of the paper."""
    import pandas as pd
    out = CODE.parents[2] / "empirics" / "output" / "ride_hailing"
    r = pd.read_csv(out / "search_robustness.csv")
    r["k"] = r["spec"].str[:2]
    r = r.set_index(["k", "outcome"])
    for k, v in {"1a": [0.27, 0.18, 0.36], "1b": [0.22, 0.15, 0.30], "3a": [0.18, 0.09, 0.26], "3b": [0.04, -0.09, 0.17]}.items():
        assert r.loc[(k, "driver"), ["est", "lo", "hi"]].astype(float).round(2).tolist() == v
    assert [r.loc[(k, "driver"), "verdict"] for k in ("1a", "1b", "3a", "3b")] == ["supported"] * 3 + ["inconclusive"]
    assert r.loc[("3b", "driver"), "treated_obs"] == 47
    d = pd.read_csv(out / "search_dose.csv")
    assert (d["first_stage_F"] < 1).all() and not d["iv_informative"].dropna().astype(bool).any()


def _history(states):
    """A frame of linked persons in one city from strings such as "FDD": status by quarter, D = driver."""
    import pandas as pd
    n = len(states)
    d = {"cd_a": [1] * n, "w_0": [1.0] * n, "ed12_0": [False] * n, "group_0": ["serv"] * n, "pay_0": ["pay1"] * n}
    for j in range(4):
        s = [x[j] if len(x) > j else None for x in states]
        d[f"driver_{j}"] = [np.nan if v is None else v == "D" for v in s]
        d[f"state_{j}"] = ["I" if v == "D" else v for v in s]
        if j < 2:
            d[f"second_{j}"] = [v == "f" for v in s]                 # f: formal main job, driving as a second job
            d[f"state_{j}"] = ["F" if v == "f" else v for v in d[f"state_{j}"]]
    return pd.DataFrame(d)


def test_confirmed_entries_and_second_jobs_on_known_histories():
    h = load("02c_histories")
    r = h.rates(_history(["FFDD", "FDDD", "FDFF", "DFFF", "DFDD", "Ff", "FD", "NNNN"])).iloc[0]
    assert r["in_all"] == pytest.approx(1000 * 3 / 8) and r["in_F"] == r["in_all"]       # FDDD, FDFF, FD
    assert r["n3"] == 6 and r["c3_in_all"] == pytest.approx(1000 / 6)                     # FDDD only
    assert r["c3_out_all"] == pytest.approx(1000 / 6)                                     # DFFF only
    assert r["c4_in_all"] == pytest.approx(1000 / 6) and r["c4_out_all"] == 0             # FFDD
    assert r["any_F"] == pytest.approx(1000 * 4 / 8) and r["any_F_keep_second"] == pytest.approx(1000 / 8)


def test_histories_reproduce_the_published_flows():
    import pandas as pd
    out = CODE.parents[2] / "empirics" / "output" / "ride_hailing"
    m = pd.read_csv(out / "histories.csv").merge(pd.read_csv(out / "flows.csv"), on=["cd_a", "t"], suffixes=("", "_old"))
    for c in ("in_all", "in_F", "out_I"):
        assert np.allclose(m[c], m[f"{c}_old"], atol=1e-5)


def test_published_histories():
    """Numbers quoted in section 5.3 of the paper."""
    import pandas as pd
    out = CODE.parents[2] / "empirics" / "output" / "ride_hailing"
    s = pd.read_csv(out / "histories_shares.csv").set_index(["analysis", "part"])
    q = lambda a, p: s.loc[(a, p), ["share_additional", "lo", "hi"]].astype(float).round(2).tolist()
    assert q("confirmed entries", "c3_in_F") == [0.21, 0.04, 0.38]
    assert q("entries, two quarters before and after", "c4_in_F") == [0.35, 0.09, 0.58]
    assert q("entries by previous industry", "in_tradF") == [0.19, 0.11, 0.38]
    assert q("entries into any driving from a formal job", "any_F_keep_second") == [0.21, 0.09, 0.39]
    p = pd.read_csv(out / "pay_change.csv").set_index(["variable", "movers_from"])
    assert p.loc[("log hourly pay", "all"), ["movers", "with_both"]].tolist() == [9220, 4931]


def test_bounds_and_groups_of_cities():
    ts = load("03f_trends_space")
    rng = np.random.default_rng(0)
    draws = np.column_stack([rng.normal(1.0, 0.1, 4000), np.full(4000, 0.2)])
    lo0, hi0, a0, b0 = ts.bounds(1.0, 0.2, draws, 0.0)
    lo1, hi1, a1, b1 = ts.bounds(1.0, 0.2, draws, 1.0)
    assert (lo0, hi0) == (1.0, 1.0) and (lo1, hi1) == pytest.approx((0.6, 1.4))
    assert a1 == pytest.approx(a0 - 0.4) and b1 == pytest.approx(b0 + 0.4)
    D = np.array([[0, 100, 240, 900], [100, 0, 140, 900], [240, 140, 0, 900], [900, 900, 900, 0]], float)
    g = ts.groups(D, 150)
    assert g[0] == g[1] == g[2] != g[3]
    assert ts.km(np.array([19.43, 20.68]), np.array([-99.13, -103.35]))[0, 1] == pytest.approx(460, abs=10)      # Mexico City to Guadalajara


def test_published_trend_and_space_checks():
    """Numbers quoted in section 5.6 of the paper."""
    import pandas as pd
    out = CODE.parents[2] / "empirics" / "output" / "ride_hailing"
    t = pd.read_csv(out / "trend_bounds.csv").set_index(["outcome", "M"])
    assert t.loc[("driver", 0.0), ["est", "lo", "hi"]].round(2).tolist() == [0.23, 0.16, 0.32]
    assert t.loc[("driver", 1.0), "smallest_M_with_zero"] == 1.15 and t.loc[("driver_ed12", 1.0), "smallest_M_with_zero"] == 0.70
    s = pd.read_csv(out / "space_checks.csv")
    assert (s.loc[s["outcome"].isin(["driver", "driver_ed12"]), "verdict"] == "supported").all()

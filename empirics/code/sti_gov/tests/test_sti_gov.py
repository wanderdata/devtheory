"""Checks for WP10 (STI institutions and public budgets): input integrity, estimators on
synthetic data with known answers, and reference values of the pre-specified results.
This project's modules import their own config.py; they are loaded with this folder first
on sys.path and any other project's 'config' set aside."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]
OUT = ROOT / "empirics" / "output" / "sti_gov"
PROC = ROOT / "empirics" / "data" / "processed" / "sti_gov"


@pytest.fixture(scope="module")
def mods():
    saved = sys.modules.pop("config", None)
    sys.path.insert(0, str(HERE))
    try:
        loaded = {}
        for name, f in [("panel", "01_panel.py"), ("est", "02_estimates.py")]:
            spec = importlib.util.spec_from_file_location(f"sti_gov_{name}", HERE / f)
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            loaded[name] = m
        loaded["config"] = sys.modules["config"]
        yield loaded
    finally:
        sys.path.remove(str(HERE))
        sys.modules.pop("config", None)
        if saved is not None:
            sys.modules["config"] = saved


# ------------------------------------------------------------------ inputs
def test_transcription_rows():
    r = pd.read_csv(HERE / "inputs" / "ricyt_edlc2024_annex.csv")
    assert set(r["status"]) <= {"ok", "flagged", "dropped", "blank"}
    assert r["year"].between(2013, 2022).all()
    ok = r[r["status"].isin(["ok", "flagged"])]
    g = ok[ok["indicator"] == "gerd_gdp"]["value"]
    s = ok[ok["indicator"] == "gov_share"]["value"]
    assert g.between(0.005, 4).all() and s.between(5, 100).all()
    # the three printing errors of D-075 are not used
    d = r[r["status"] == "dropped"]
    assert set(zip(d["iso3"], d["year"])) == {("CAN", 2019), ("CRI", 2019), ("TTO", 2019)}


def test_arg_composition_sums_to_100():
    a = pd.read_csv(HERE / "inputs" / "arg_fcyt_composition.csv")
    full = a[a["year"] < 2022]
    assert np.allclose(full.drop(columns="year").sum(axis=1), 100, atol=0.05)


def test_governance_periods_do_not_overlap(mods):
    p = mods["panel"].governance_panel()
    assert not p.duplicated(["iso3", "year"]).any()
    assert set(p["model"]) <= set(mods["config"].MODELS) | {"unclassified"}
    # spot checks of D-076 transition-year rules
    get = lambda iso, y: p[(p.iso3 == iso) & (p.year == y)]["model"].item()
    assert get("ARG", 2018) == "ministry" and get("ARG", 2019) == "unit_in_ministry"
    assert get("CHL", 2019) == "unit_in_ministry" and get("CHL", 2020) == "ministry"
    assert get("COL", 2019) == "agency" and get("COL", 2020) == "ministry"
    assert get("ARG", 2024) == "centre_of_government"


def test_measure4_identity():
    rd = pd.read_csv(PROC / "rd_panel.csv").dropna(subset=["gov_rd_exp"])
    assert np.allclose(rd["gov_rd_exp"], 100 * rd["gerd_gdp"] * rd["gov_share"] / 100 / rd["weo_govexp_gdp"],
                       rtol=1e-5)


def test_computed_shares():
    b = pd.read_csv(PROC / "body_points.csv")
    col = b[(b.iso3 == "COL") & (b.year == 2026)]["value"].item()
    assert col == pytest.approx(100 * 348567 / 546975199, rel=1e-6)


# ------------------------------------------------------------------ estimators
def test_window_change_recovers_known_log_change(mods):
    s = pd.Series(np.exp([1.0, 1.0, 1.0, 1.5, 1.5]), index=[2015, 2016, 2017, 2019, 2020])
    assert mods["est"].window_change(s, [2015, 2016, 2017], [2019, 2020]) == pytest.approx(0.5)


def test_p53_recovers_injected_effect(mods):
    """Synthetic panel: controls follow common year effects plus small noise; the treated
    countries get a known +0.4 log-point jump at their events. The DiD must recover it."""
    cfg, est = mods["config"], mods["est"]
    rng = np.random.default_rng(1)
    years = cfg.YEARS
    countries = cfg.CONTROLS + ["CHL", "COL", "ESP", "ARG"]
    common = {y: 0.02 * (y - 2013) for y in years}
    rows = []
    for c in countries:
        base = rng.normal(-0.5, 0.3)
        for y in years:
            v = base + common[y] + rng.normal(0, 0.01)
            if c == "CHL" and y >= 2020 or c == "COL" and y >= 2020 or c == "ESP" and y >= 2019:
                v += 0.4
            if c == "ARG" and y == 2019:
                v -= 0.4
            rows.append(dict(iso3=c, year=y, gov_rd_exp=np.exp(v), gerd_gdp=1.0))
    ev, pooled = est.p53(pd.DataFrame(rows))
    for label, iso, sign, *_ in cfg.RD_EVENTS:
        assert ev.set_index("event").loc[label, "signed_did"] == pytest.approx(0.4, abs=0.03)
    assert pooled["verdict_P53"].item() == "supported"


def test_p52_rules(mods):
    """With a large clean jump in each event the rule returns 'supported'."""
    cfg, est = mods["config"], mods["est"]
    rows = []
    for y in range(2001, 2023):
        v = 10 * (1 + 0.01 * (y % 2))
        if 2008 <= y <= 2018 or y >= 2020:
            v *= 2
        rows.append(dict(iso3="ARG", year=y, perimeter="within_sti", value=v, unit="%"))
    for y, v in [(2013, 0.1), (2015, 0.1), (2018, 0.1), (2020, 0.3), (2021, 0.3), (2022, 0.3)]:
        rows.append(dict(iso3="COL", year=y, perimeter="lead_body", value=v * (1 + 0.01 * (y % 2)),
                         unit="% of PGN"))
    ev = est.p52(pd.DataFrame(rows))
    assert (ev["classification"] == "as predicted").all()
    assert ev["verdict_P52"].iloc[0] == "supported"


# ------------------------------------------------------------------ reference values (D-078)
def test_reference_values():
    e52 = pd.read_csv(OUT / "p52_events.csv")
    assert e52["verdict_P52"].iloc[0] == "inconclusive"
    p53 = pd.read_csv(OUT / "p53_pooled.csv").set_index("sample")
    assert p53.loc["main", "pooled"] == pytest.approx(-0.0582, abs=5e-4)
    assert p53.loc["main", "verdict_P53"] == "rejected"
    r = pd.read_csv(OUT / "p54_regression.csv")
    c = r[(r["sample"] == "main") & (r["term"] == "centre_of_government")].iloc[0]
    assert c["coef"] == pytest.approx(-0.840, abs=5e-3)
    assert c["verdict_P54"] == "rejected"

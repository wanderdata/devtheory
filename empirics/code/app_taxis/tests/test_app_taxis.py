"""WP12: survey estimators on synthetic data, published numbers, and consistency of the outputs."""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

CODE = Path(__file__).resolve().parents[1]
OUT = CODE.parents[2] / "empirics" / "output" / "app_taxis"


def load(name):
    sys.path.insert(0, str(CODE))
    try:
        s = importlib.util.spec_from_file_location(f"at_{name}", CODE / f"{name}.py")
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
    finally:
        sys.path.remove(str(CODE))
    return m


def test_linearised_variance_of_a_mean_by_hand():
    svy = load("svy")
    d = svy.Design([1, 1, 2, 2], ["a", "b", "c", "d"])
    m, se = svy.mean([1.0, 3.0, 2.0, 6.0], [1.0, 1, 1, 1], ["a", "b", "c", "d"], d)
    # residuals -2, 0, -1, 3 over n = 4; each stratum: 2 x sum of squared deviations
    assert m == 3 and se == pytest.approx(np.sqrt(2 * 2 + 2 * 8) / 4)


def test_interval_coverage_with_clusters():
    """90% intervals for a slope with cluster effects in the regressor and the error."""
    svy, rng, hits = load("svy"), np.random.default_rng(0), 0
    psu = np.repeat(np.arange(120), 8)
    d = svy.Design(np.arange(120) // 4, np.arange(120))
    for _ in range(600):
        x = rng.normal(size=120)[psu] + rng.normal(size=960)
        y = 1 + 2 * x + rng.normal(size=120)[psu] + rng.normal(size=960)
        b, V = svy.wls(y, np.column_stack([np.ones(960), x]), np.ones(960), psu, d)
        r = svy.line(np.array([0.0, 1.0]), b, V)
        hits += r["lo"] <= 2 <= r["hi"]
    assert 0.85 <= hits / 600 <= 0.94


def test_price_index_formula():
    r = load("03_report")
    assert r.price_index_fall(0.5, 2.0) == pytest.approx(50) and r.price_index_fall(0.0, 2.5) == 0
    assert r.price_index_fall(0.2, 1.5) > r.price_index_fall(0.2, 5.0)


def test_published_numbers():
    """Numbers quoted in the paper."""
    p = pd.read_csv(OUT / "propositions.csv").set_index("proposition")
    assert p.loc["P61", ["est", "lo", "hi"]].astype(float).round(2).tolist() == [1.06, 0.84, 1.28]
    assert p.loc["P62", ["est", "lo", "hi"]].astype(float).round(3).tolist() == [0.051, 0.027, 0.075]
    assert p.loc["P64", ["est", "lo", "hi"]].astype(float).round(2).tolist() == [0.23, 0.21, 0.26]
    assert p["verdict"].tolist() == ["supported", "supported", "inconclusive", "rejected"]
    t = pd.read_csv(OUT / "totals.csv").set_index("measure")["est"]
    taxi = t["App trips on a weekday, thousands"] + t["Street and rank taxi trips on a weekday, thousands"]
    assert 1590 < taxi < 1680                              # INEGI publishes 1.6 million


def test_districts_match_the_map():
    g = {f["id"] for f in json.loads((OUT / "districts.geojson").read_text(encoding="utf-8"))["features"]}
    d = pd.read_csv(OUT / "districts.csv", dtype={"district": str})
    assert len(g) == 186 and g <= set(d["district"]) and d["district"].is_unique
    assert (d.loc[d["share_shown"], "share_cv"] <= 0.30).all()

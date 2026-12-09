"""Every page of the Caribbean PDP app loads, draws its charts, and quotes the outputs' numbers."""
import json
from pathlib import Path

import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

HERE = Path(__file__).resolve().parents[1]
APP = str(HERE / "app.py")
OUT = HERE.parents[1] / "empirics" / "output" / "carib_pdp" / "app"
PAGES = ["views/home.py", "views/mix.py", "views/finance.py", "views/institutions.py", "views/data.py"]


def run(page):
    at = AppTest.from_file(APP, default_timeout=180)
    at.run()
    at.switch_page(page).run()
    return at


@pytest.mark.parametrize("page", PAGES)
def test_page_loads_and_charts_have_data(page):
    at = run(page)
    assert not at.exception, at.exception[0].message if at.exception else ""
    for el in at.get("plotly_chart"):
        fig = json.loads(el.proto.spec)
        assert any(t.get("x") is not None or t.get("values") is not None for t in fig["data"]), f"{page}: empty chart"


def test_overview_numbers_match_outputs():
    h = pd.read_csv(OUT / "headline.csv").set_index("item")["value"]
    text = " ".join(m.value for m in run("views/home.py").markdown)
    for k in ("records", "domestic_public", "dfi_donor", "frag_bodies", "lv_external", "info_budget_found"):
        assert f"{int(float(h[k]))}" in text, k
    assert f"{float(h['donor_share_pct']):.1f} percent" in text
    assert int(float(h["evaluation_found"])) == 2                      # "neither of the two reports"


def test_wording_backed_by_outputs():
    b = pd.read_csv(OUT / "budget_usd_bands.csv")
    ext = b[b["funder"].isin(["Development bank or donor", "Regional body"])]["total"].sum()
    assert ext / b["total"].sum() > 0.9                                # "almost all financed by ... "
    m = pd.read_csv(OUT / "mix_vs_employment.csv")
    assert m.groupby("production_type")["initiatives_share_pct"].sum().round(0).eq(100).all()


def test_treemap_tables_match_summary():
    fi = pd.read_csv(OUT / "tm_field_instrument.csv")
    hl = pd.read_csv(OUT / "headline.csv").set_index("item")["value"]
    assert fi["initiatives"].sum() == int(float(hl["records"])) and fi["donor"].sum() == int(float(hl["dfi_donor"]))
    bo = pd.read_csv(OUT / "tm_bodies.csv")
    assert (len(bo), bo["initiatives"].sum(), int((bo["initiatives"] == 1).sum())) == (
        int(float(hl["frag_bodies"])), int(float(hl["frag_initiatives"])), int(float(hl["frag_single"])))
    lc = pd.read_csv(OUT / "tm_lender_country.csv")
    assert lc["initiatives"].sum() == int(float(hl["dfi_donor"]))


def test_explorer_hidden_by_default(monkeypatch):
    monkeypatch.delenv("CARIB_PDP_REGISTER", raising=False)
    at = AppTest.from_file(APP, default_timeout=180)
    at.run()
    with pytest.raises(ValueError):                                     # the page is not in the navigation
        at.switch_page("views/explorer.py")


def test_explorer_filters(monkeypatch):
    monkeypatch.setenv("CARIB_PDP_REGISTER", "1")
    reg = pd.read_csv(OUT / "register.csv")
    at = AppTest.from_file(APP, default_timeout=180)
    at.run()
    at.switch_page("views/explorer.py").run()
    assert not at.exception, at.exception[0].message if at.exception else ""
    at.multiselect(key="ex_country").set_value(["Jamaica"]).run()
    at.multiselect(key="ex_sector").set_value(["Horizontal"]).run()
    n = int(((reg["country"] == "Jamaica") & (reg["sector_label"] == "Horizontal")).sum())
    assert at.metric[0].value == str(n)
    assert not at.exception

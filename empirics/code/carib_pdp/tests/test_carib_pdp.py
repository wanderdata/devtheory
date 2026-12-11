"""Checks for the Caribbean PDP report figures (D-072): data identities, consistency of the
pooled decomposition with the lp pipeline, chart parts, and the tracked-change helper.
This project's modules import their own config.py; they are loaded with this folder first on
sys.path and any other project's 'config' set aside."""
import importlib
import importlib.util
import io
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from lxml import etree

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]
DATA = ROOT / "empirics" / "output" / "carib_pdp" / "data"
LOCAL = ["config", "charts", "specs", "texts", "inventory"]


@pytest.fixture(scope="module")
def mods():
    saved = {m: sys.modules.pop(m) for m in LOCAL if m in sys.modules}
    sys.path.insert(0, str(HERE))
    try:
        loaded = {m: importlib.import_module(m) for m in LOCAL}
        spec = importlib.util.spec_from_file_location("carib_pdp_insert", HERE / "05_insert_docx.py")
        ins = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ins)
        loaded["insert"] = ins
        yield loaded
    finally:
        sys.path.remove(str(HERE))
        for m in LOCAL:
            sys.modules.pop(m, None)
        sys.modules.update(saved)


def test_types_cover_caribbean16(mods):
    c = mods["config"]
    assert sorted(c.TYPE_OF) == sorted(c.CARIBBEAN16)
    assert sum(len(v) for v in c.TYPES.values()) == 16


def test_terms_add_up():
    g = pd.read_csv(DATA / "g1_decomposition.csv")
    assert np.allclose(g["within_pp"] + g["struct_pp"], g["growth_pp"], atol=1e-9)
    assert np.allclose(g["static_pp"] + g["dynamic_pp"], g["struct_pp"], atol=1e-9)


def test_country_terms_match_lp_outputs():
    g = pd.read_csv(DATA / "g1_decomposition.csv")
    lp = pd.read_csv(ROOT / "empirics" / "output" / "carib_lp" / "grid_A" / "main.csv")
    m = g[(g["unit"] == "country") & (g["base"] == "initial")].merge(lp, on=["iso3", "period"], suffixes=("", "_lp"))
    assert len(m) == 24
    assert np.allclose(m["struct_pp"], m["struct_pp_lp"]) and np.allclose(m["growth_pp"], m["growth_pp_lp"])


def test_single_country_pool_reproduces_country_terms(mods):
    """Pooling one country must give that country's own decomposition (initial-year prices)."""
    summ = mods["config"].load_lp("07_lac_summary")
    panel = summ.load_panel("A")
    lp = pd.read_csv(ROOT / "empirics" / "output" / "carib_lp" / "grid_A" / "main.csv").set_index(["iso3", "period"])
    for iso in ("JAM", "BHS", "GUY"):
        r, _ = summ.pooled_period(panel, [iso], 2000, 2019, "initial")
        assert r["struct"] == pytest.approx(lp.loc[(iso, "2000–2019"), "struct_pp"], abs=1e-9)
        assert r["growth"] == pytest.approx(lp.loc[(iso, "2000–2019"), "growth_pp"], abs=1e-9)


def test_cuba_never_pooled():
    g = pd.read_csv(DATA / "g1_decomposition.csv", keep_default_na=False)
    assert not g.loc[g["unit"] == "type", "members"].str.contains("CUB").any()
    s = pd.read_csv(DATA / "g2_sectors_types.csv")
    assert not s["members"].str.contains("CUB").any()


def test_sector_shares_and_relative_productivity():
    s = pd.read_csv(DATA / "g2_sectors_types.csv")
    assert np.allclose(s.groupby("type")["emp_share_pct"].sum(), 100)
    # employment-weighted mean of relative productivity is 1 by construction
    w = s.assign(x=s["emp_share_pct"] / 100 * s["rel_lp"]).groupby("type")["x"].sum()
    assert np.allclose(w, 1)


def test_texts_and_specs_build(mods):
    t = mods["texts"].figure_texts()
    assert t["graph1"]["title"].startswith("Caribbean (12 countries)")
    assert t["graph2"]["title"].startswith("Caribbean (11 countries)")
    p = mods["texts"].report_paragraphs()
    assert "34.5 percent" in p["3.2_after"][1]
    specs = mods["specs"].build_specs()
    for sp in specs.values():
        assert all(len(v) == len(sp.categories) for v in sp.series.values())


def test_word_chart_parts_are_schema_friendly(mods):
    specs = mods["specs"].build_specs()
    xml, xlsx = mods["charts"].word_chart_parts(specs["graph2b"])
    root = etree.fromstring(xml)
    c = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
    assert all(int(e.get("val")) >= 0 for e in root.iter(c + "axId"))
    assert root.find(f".//{c}valAx/{c}scaling/{c}logBase").get("val") == "10"
    assert root.find(f".//{c}catAx/{c}crossesAt").get("val") == "1.0"
    assert zipfile.ZipFile(io.BytesIO(xlsx)).testzip() is None


def test_tracked_replace(mods):
    ins = mods["insert"]
    W = ins.W
    p = etree.fromstring(f'<w:p xmlns:w="{ins.NS["w"]}"><w:r><w:t>Its database covers 20 countries, </w:t></w:r>'
                         '<w:r><w:t>against 367 in Brazil.</w:t></w:r></w:p>')
    ins.tracked_replace(p, "against 367 in Brazil.", "against 367 in Brazil (graph 4).", ins.Ids(0))
    assert p.find(f".//{W}del") is None                     # pure insertion: nothing deleted
    assert "".join(t.text for t in p.iter(W + "t")) == "Its database covers 20 countries, against 367 in Brazil (graph 4)."
    p = etree.fromstring(f'<w:p xmlns:w="{ins.NS["w"]}"><w:r><w:t>In an economy of 100 workers, five is five percent.</w:t></w:r></w:p>')
    ins.tracked_replace(p, "In an economy of 100 workers, five is five percent.", "In Saint Lucia, five is 0.1 percent.", ins.Ids(0))
    kept = "".join(t.text for t in p.iter(W + "t"))
    deleted = "".join(t.text for t in p.iter(W + "delText"))
    assert kept == "In Saint Lucia, five is 0.1 percent."
    assert deleted.strip() and "Saint" not in deleted


def test_box_numbers_hold_at_all_price_bases(mods):
    b = pd.read_csv(DATA / "box1_sectors.csv")
    s = b.groupby(["period", "base"])[["within_pp", "struct_pp"]].sum()
    g = pd.read_csv(DATA / "g1_decomposition.csv")
    pooled = g[(g["unit"] == "type") & (g["name"] == "Tourism and services economies")].set_index(["period", "base"])
    assert np.allclose(s["within_pp"], pooled.loc[s.index, "within_pp"])
    assert np.allclose(s["struct_pp"], pooled.loc[s.index, "struct_pp"])
    t = mods["texts"].box_texts()           # asserts the signs the box states
    assert "0.40 points a year" in t["paragraphs"][1]


def test_report_additions_build(mods):
    p = mods["texts"].report_paragraphs()
    for k in ("3.1_within", "3.3_resource", "3.3_guyana", "3.3_tourism", "3.3_food", "3.4_guyana", "4.8_measure",
              "4.9_caution", "6_nuance"):
        assert p[k].strip()
    assert "graph 1" not in " ".join(str(v) for v in p.values())


def test_inventory_tables_consistent(mods):
    """Section 5 numbers: totals add up across the summary tables copied from CaribbeanPDP."""
    inv = mods["inventory"]
    fi, ff, fin, fc, st, info, tot = inv.load()
    n = int(tot["records"])
    assert fi["total"].sum() == ff["total"].sum() == fin["total"].sum() == fc["records"].sum() == n
    assert int(st.set_index("production_type").loc["All", "total"]) == n
    assert fi[inv.INSTR].sum(axis=1).equals(fi["total"])
    known = int(tot["known_funder"])
    assert known == n - int(tot["not_found"])
    assert round(100 * int(tot["dfi_donor"]) / known, 1) == float(tot["donor_share_pct"])
    num = inv.numbers()
    assert num["top4"] / n > 2 / 3 and num["thin3"] / n < 0.1           # wording in section 5.4
    assert num["tax_dom"] == num["i_Tax incentives"] and num["inv_dom"] == num["f_investment_fdi"]
    five = [iso for iso in fc["iso3"] if iso != "REG" and float(fc.set_index("iso3").loc[iso, "donor_share_pct"]) >= 50]
    assert len(five) == num["half_n"]                                     # "in five countries half or more"
    # qualitative wording that the text keeps fixed while the numbers follow the tables
    assert num["i_Technical assistance and training"] >= num["i_Grants and subsidies"] >= \
        num["i_Credit, guarantees and equity"] >= num["i_Tax incentives"]  # order of instruments, section 5.4
    assert 3 * num["agr_dfi"] > num["s_AGR"]                              # "more than a third", section 3.3
    assert num["evaluation_found"] == 2                                   # "both monitoring reports", section 4.11
    assert sum(num[f"lv_{k}"] for k in ("national", "subnational", "regional", "external")) == n
    assert num["frag_single"] > num["frag_bodies"] / 2                    # "most of which run a single initiative"
    assert 0 < num["tenth_n"] and num["d_GUY"] < num["d_SUR"]             # graph 11 paragraph and summary
    s = inv.specs()
    assert max(map(max, s["graph9"].series.values())) <= s["graph9"].axis_max or \
        np.array(list(s["graph9"].series.values())).sum(axis=0).max() <= s["graph9"].axis_max


def test_tax_incentive_wording(mods):
    """Section 7: only one tax regime has R&D (STI) as its main field, and it is Trinidad and Tobago's allowance."""
    import pandas as pd
    num = mods["inventory"].numbers()
    reg = pd.read_csv(mods["inventory"].D / "register.csv", keep_default_na=False)
    t = reg[(reg["instrument_type"] == "tax_incentive") & (reg["field"] == "sti")]
    assert num["tax_sti"] == len(t) == 1 and t["iso3"].tolist() == ["TTO"]
    assert "research and development" in t["initiative_name"].iloc[0].lower()
    assert num["inv_tax"] > num["i_Tax incentives"] / 2                 # "most of them" investment regimes


def test_inventory_reference_values(mods):
    """Published numbers of the report (Draft 6, D-082). Changing them is a decision: update D-082's successor."""
    num = mods["inventory"].numbers()
    assert (num["records"], num["dfi_donor"], num["known_funder"]) == (335, 97, 306)
    assert (str(num["donor_share_pct"]), str(num["donor_or_regional_share_pct"])) == ("31.7", "35.9")
    assert (num["frag_initiatives"], num["frag_bodies"], num["frag_single"]) == (294, 164, 101)
    assert (num["lv_national"], num["lv_external"], num["f_finance"], num["fin_donor"]) == (269, 36, 91, 42)
    assert (num["bud_dfi_found"], num["bud_dfi_app"], num["bud_dom_found"], num["bud_dom_app"]) == (60, 97, 28, 139)


def test_inventory_specs(mods):
    inv = mods["inventory"]
    s = inv.specs()
    for key in ("graph10a", "graph10b"):
        tot = np.array(list(s[key].series.values())).sum(axis=0)
        assert np.allclose(tot, 100, atol=0.2)
    g11 = np.array(list(s["graph11"].series.values()))
    assert ((g11 > 0).sum(axis=0) <= 1).all()                             # one production type per country
    xml, _ = mods["charts"].word_chart_parts(s["graph9"])
    assert b"<c:grouping val=\"stacked\"/>" in xml and b'val="-' not in xml


def test_full_period_terms():
    """2000-2024 chained terms (D-088): year-weighted mean of the sub-periods; pooled ones also computed directly."""
    import pandas as pd
    from config import DATA
    g = pd.read_csv(DATA / "g1_decomposition.csv")
    f = pd.read_csv(DATA / "g1_full_period.csv")
    ch = g[g["base"] == "chained"].pivot_table(index=["unit", "name"], columns="period", values="growth_pp")
    exp = (19 * ch["2000–2019"] + 5 * ch["2019–2024"]) / 24
    got = f.set_index(["unit", "name"])["growth_pp"]
    assert (got - exp.loc[got.index]).abs().max() < 1e-9
    assert len(f) == len(ch)
    assert ((f["within_pp"] + f["struct_pp"] - f["growth_pp"]).abs() < 1e-6).all()

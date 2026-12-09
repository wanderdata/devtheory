"""Figures, table and numbers for section 5 of the report: the first inventory of productive
development initiatives in the Caribbean (DRIL pilot, repository wanderdata/CaribbeanPDP).

Inputs are the summary tables written by that repository's scripts/summarise.py, copied to
inputs/dril/ (see inputs/dril/README.md for the source commit). Graph numbers follow the
report: 9 (fields of action and instruments), 10 (main source of finance, two panels),
11 (share financed by development banks and donors, by country), 12 (information available),
and table 4 (target sector by production type). Counts are numbers of initiatives.
"""
import pandas as pd

from charts import COLOURS, NEUTRAL, Spec
from config import INPUTS

D = INPUTS / "dril"
SOURCE = ("Prepared by the author, on the basis of Economic Commission for Latin America and the Caribbean "
          "(ECLAC), Inventory of productive development policy initiatives in the Caribbean (DRIL pilot, "
          "protocol version 1.0), December 2026.")
PERIOD = "2021–2026"
SCOPE = "Caribbean (16 countries and regional bodies)"

FIELD_LABEL = {"sti": "Science, technology and innovation", "tech_extension": "Technology extension services",
               "digital": "Digital transformation", "entrepreneurship": "Entrepreneurship",
               "human_capital": "Human capital", "finance": "Financing over the business life cycle",
               "investment_fdi": "Investment, including FDI",
               "infrastructure_public_goods": "Specific infrastructure and public goods",
               "regulatory": "Specific regulatory agenda", "internationalization": "Internationalization",
               "foundations": "Clusters, territorial articulation and governance"}
INSTR = ["Grants and subsidies", "Credit, guarantees and equity", "Tax incentives",
         "Technical assistance and training", "Other instruments"]
FUNDER = ["Domestic public budget", "Regional body", "Development bank or donor", "Private or not found"]
TYPE_SHORT = {"Resource and energy economies": "Resource and energy", "Tourism and services economies":
              "Tourism and services", "Mixed economies": "Mixed", "Other Caribbean economies": "Other Caribbean",
              "Regional": "Regional bodies", "All": "All"}
SECTOR_COLS = {"horizontal": "Horizontal", "AGR": "Agriculture, forestry and fishing", "TOUR": "Tourism",
               "MAN": "Manufacturing", "MIU": "Mining and utilities", "OTH": "Other services"}


def _fields(name):
    """Field table with the framework's two foundations combined (governance has one record)."""
    t = pd.read_csv(D / f"{name}.csv")
    t["field"] = t["field"].replace({"territorial_clusters": "foundations", "governance": "foundations"})
    t = t.drop(columns="label").groupby("field", sort=False).sum().reset_index()
    t["label"] = t["field"].map(FIELD_LABEL)
    return t


def load():
    fi = _fields("field_instrument")
    ff = _fields("funder_by_field")
    fin = pd.read_csv(D / "funder_by_instrument.csv")
    fc = pd.read_csv(D / "funder_by_country.csv", keep_default_na=False)
    st = pd.read_csv(D / "sector_by_type.csv")
    info = pd.read_csv(D / "information.csv")
    tot = pd.read_csv(D / "totals.csv").set_index("item")["value"]
    return fi, ff, fin, fc, st, info, tot


def _pct(df, cols):
    return (100 * df[cols].div(df[cols].sum(axis=1), axis=0)).round(1)


def country_order(fc):
    """Countries grouped by production type, each group sorted by donor share (high to low)."""
    order = ["Resource and energy economies", "Tourism and services economies", "Mixed economies",
             "Other Caribbean economies", "Regional"]
    fc = fc.copy()
    fc["o"] = fc["production_type"].map({t: i for i, t in enumerate(order)})
    fc["share"] = pd.to_numeric(fc["donor_share_pct"])
    return fc.sort_values(["o", "share"], ascending=[True, False]), order


def specs():
    fi, ff, fin, fc, st, info, tot = load()
    cats9 = [f"{l} ({int(n)})" for l, n in zip(fi["label"], fi["total"])]
    s = {"graph9": Spec("graph9", cats9, {c: fi[c].astype(int).tolist() for c in INSTR}, stacked="stacked",
                        number_format="0", axis_min=0, axis_max=100, major_unit=10, height_in=3.9, gap=45)}
    pf = _pct(ff, FUNDER)
    s["graph10a"] = Spec("graph10a", [f"{l} ({int(n)})" for l, n in zip(ff["label"], ff["total"])],
                         {c: pf[c].tolist() for c in FUNDER}, stacked="stacked", number_format="0",
                         cell_format="0.0", axis_min=0, axis_max=100, major_unit=20, height_in=3.6, gap=45,
                         colours=COLOURS[:3] + [NEUTRAL])
    pi = _pct(fin, FUNDER)
    s["graph10b"] = Spec("graph10b", [f"{l} ({int(n)})" for l, n in zip(fin["instrument"], fin["total"])],
                         {c: pi[c].tolist() for c in FUNDER}, stacked="stacked", number_format="0",
                         cell_format="0.0", axis_min=0, axis_max=100, major_unit=20, height_in=2.2, gap=45,
                         colours=COLOURS[:3] + [NEUTRAL])
    fc, order = country_order(fc)
    cats = [f"{n} ({int(k)})" for n, k in zip(fc["name"], fc["known_funder"])]
    series = {}
    for t in order:
        series[TYPE_SHORT[t]] = [float(v) if pt == t else 0.0 for v, pt in zip(fc["share"], fc["production_type"])]
    s["graph11"] = Spec("graph11", cats, series, stacked="stacked", number_format="0", cell_format="0.0",
                        axis_min=0, axis_max=80, major_unit=10, height_in=4.2, gap=40)
    info2 = info.copy()
    s["graph12"] = Spec("graph12", [TYPE_SHORT[t] for t in info2["production_type"]],
                        {"Budget found (initiatives with a budget line)": info2["budget_found_pct"].tolist(),
                         "Start year found": info2["start_year_found_pct"].tolist(),
                         "Confirmed by an official source dated 2021 or later": info2["confidence_A_pct"].tolist()},
                        number_format="0", cell_format="0.0", axis_min=0, axis_max=100, major_unit=20,
                        height_in=3.6, gap=50)
    return s


def table4():
    st = pd.read_csv(D / "sector_by_type.csv")
    out = pd.DataFrame({"Production type": st["production_type"].map(TYPE_SHORT)})
    for k, v in SECTOR_COLS.items():
        out[v] = st[k].astype(int)
    out["Total"] = st["total"].astype(int)
    return out


def numbers():
    """Every number quoted in the section 5 text, from the summary tables."""
    fi, ff, fin, fc, st, info, tot = load()
    n = {k: (int(v) if str(v).isdigit() else v) for k, v in tot.items()}
    fi = fi.set_index("field")
    ff = ff.set_index("field")
    fin = fin.set_index("instrument")
    for f in fi.index:
        n[f"f_{f}"] = int(fi.loc[f, "total"])
    n["top4"] = sum(n[f"f_{f}"] for f in ("finance", "tech_extension", "entrepreneurship", "investment_fdi"))
    n["thin3"] = n["f_sti"] + n["f_digital"] + n["f_foundations"]
    for g in INSTR:
        n[f"i_{g}"] = int(fin.loc[g, "total"])
    n["fin_credit"] = int(fi.loc["finance", "Credit, guarantees and equity"])
    n["ext_ta"] = int(fi.loc["tech_extension", "Technical assistance and training"])
    n["inv_tax"] = int(fi.loc["investment_fdi", "Tax incentives"])
    n["tax_sti"] = int(fi.loc["sti", "Tax incentives"])                  # tax regimes whose main field is STI
    n["tax_fields"] = int((fi["Tax incentives"] > 0).sum())             # fields with at least one tax regime
    n["fields"] = len(fi)
    n["tax_dom"] = int(fin.loc["Tax incentives", "Domestic public budget"])
    n["inv_dom"] = int(ff.loc["investment_fdi", "Domestic public budget"])
    n["grant_donor"] = int(fin.loc["Grants and subsidies", "Development bank or donor"])
    n["credit_donor"] = int(fin.loc["Credit, guarantees and equity", "Development bank or donor"])
    n["ext_donor"] = int(ff.loc["tech_extension", "Development bank or donor"])
    n["fin_donor"] = int(ff.loc["finance", "Development bank or donor"])
    n["digital_donor"] = int(ff.loc["digital", "Development bank or donor"])
    n["sti_donor"] = int(ff.loc["sti", "Development bank or donor"])
    n["fnd_dom"] = int(ff.loc["foundations", "Domestic public budget"])
    c = fc.set_index("iso3")
    for iso in c.index:
        n[f"d_{iso}"] = c.loc[iso, "donor_share_pct"]
        n[f"r_{iso}"] = int(c.loc[iso, "records"])
        n[f"k_{iso}"] = int(c.loc[iso, "known_funder"])
    st = st.set_index("production_type")
    for k in ("horizontal", "AGR", "TOUR", "MAN", "MIU", "OTH"):
        n[f"s_{k}"] = int(st.loc["All", k])
    n["tour_tour"] = int(st.loc["Tourism and services economies", "TOUR"])
    n["tour_agr"] = int(st.loc["Tourism and services economies", "AGR"])
    n["tour_all"] = int(st.loc["Tourism and services economies", "total"])
    i = info.set_index("production_type")
    for col in ("budget_found", "budget_applicable", "budget_found_pct", "start_year_found",
                "start_year_found_pct", "confidence_A_pct"):
        n[f"info_{col}"] = i.loc["All", col]
    n["tour_A_pct"] = i.loc["Tourism and services economies", "confidence_A_pct"]
    lv = pd.read_csv(D / "level.csv").set_index("level")["records"]
    for k in lv.index:
        n[f"lv_{k}"] = int(lv[k])
    fr = pd.read_csv(D / "fragmentation.csv").set_index("item")["value"]
    n["frag_initiatives"], n["frag_bodies"], n["frag_single"] = (int(fr[k]) for k in
                                                                 ("initiatives", "bodies", "bodies_with_one"))
    bf = pd.read_csv(D / "budget_by_funder.csv").set_index("main_funder")
    for k, short in (("dfi_donor", "dfi"), ("domestic_public", "dom")):
        n[f"bud_{short}_found"] = int(bf.loc[k, "budget_found"])
        n[f"bud_{short}_app"] = int(bf.loc[k, "budget_applicable"])
    fs = pd.read_csv(D / "funder_by_sector.csv").set_index("sector")
    n["agr_dfi"] = int(fs.loc["AGR", "Development bank or donor"])
    cc = c.drop(index="REG")
    share = pd.to_numeric(cc["donor_share_pct"])
    n["half_n"] = int((share >= 50).sum())
    n["tenth_names"] = join_names(cc.loc[share < 10].sort_values("donor_share_pct", key=pd.to_numeric)["name"])
    n["tenth_n"] = int((share < 10).sum())
    return n


WORDS = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen".split()
TENS = {20: "twenty", 30: "thirty", 40: "forty", 50: "fifty", 60: "sixty", 70: "seventy", 80: "eighty", 90: "ninety"}


def word(k, cap=False):
    """Number in words, as the report writes small numbers at the start of a sentence or as counts of countries."""
    k = int(k)
    if k < len(WORDS):
        w = WORDS[k]
    elif k < 100:
        w = TENS[k - k % 10] + ("" if k % 10 == 0 else "-" + WORDS[k % 10])
    else:
        raise ValueError(k)
    return w.capitalize() if cap else w


def join_names(names):
    names = list(names)
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def texts():
    n = numbers()
    note_scope = (f"Initiatives aimed at firms or producers and active at any time between January 2021 and the "
                  f"search (December 2026), in the 16 countries of section 3.1 and in regional bodies. "
                  f"Counts are numbers of initiatives, not amounts spent.")
    return {
        "graph9": dict(label="Graph 9", title=f"{SCOPE}: productive development initiatives by field of action "
                       f"and type of instrument, {PERIOD}", unit="(Number of initiatives)", source=SOURCE,
                       notes=[("Note", note_scope + " Each initiative is classified by its main field of action and "
                               "main instrument; the number in brackets is the total for the field. Other "
                               "instruments: regulation and standards, facilities, information and promotion, and "
                               "coordination platforms. The framework's two foundations (territorial articulation "
                               "and clusters; governance, one initiative) are shown together.")]),
        "graph10": dict(label="Graph 10", title=f"{SCOPE}: productive development initiatives by main source of "
                        f"finance, {PERIOD}", unit="", source=SOURCE,
                        panels={"graph10a": "A. By field of action\n(Percentages of initiatives)",
                                "graph10b": "B. By type of instrument\n(Percentages of initiatives)"},
                        notes=[("Note", note_scope + " Main funder as recorded for each initiative; co-financing is "
                                "not shown. Development bank or donor: multilateral and bilateral development banks, "
                                "the European Union, United Nations agencies and bilateral donors, whether the "
                                "initiative is run by a national body or by the donor. Regional body: the Caribbean "
                                "Development Bank and other regional bodies financing from their own resources. "
                                f"Private or not found: one privately financed initiative and {n['not_found']} whose "
                                "funder could not be established. Numbers of initiatives in brackets.")]),
        "graph11": dict(label="Graph 11", title=f"{SCOPE}: share of productive development initiatives financed "
                        f"by development banks and donors, by country, {PERIOD}",
                        unit="(Percentages of initiatives whose main funder is known)", source=SOURCE,
                        notes=[("Note", "Initiatives financed by a development bank or donor as a share of initiatives "
                                "whose main funder was found; the number of such initiatives is in brackets. "
                                "Initiatives run by a national body with donor finance are counted under the "
                                "country. Regional bodies: programmes covering more than one country. Countries "
                                "are grouped by production type (section 3.1) and ordered within each group. The "
                                "inventory includes the loans, guarantees and fund investments of IDB Invest, the IFC "
                                "and Proparco through private financial intermediaries; those of other development "
                                "finance institutions are included where found, so the shares are lower bounds.")]),
        "graph12": dict(label="Graph 12", title=f"{SCOPE}: information available on productive development "
                        f"initiatives, by production type, {PERIOD}", unit="(Percentages of initiatives)",
                        source=SOURCE,
                        notes=[("Note", "Budget found: share of initiatives with a budget amount among those for which "
                                "a budget is applicable (tax incentives and regulations have no budget line). "
                                "Official source dated 2021 or later: confidence grade A in the inventory; the other "
                                "records rest on development bank or donor documents (grade B) or on press and other "
                                f"secondary sources only (grade C, {n['confidence_C']} records). A published "
                                f"evaluation or monitoring report was found for {n['evaluation_found']} of the "
                                f"{n['records']} initiatives.")]),
        "table4": dict(label="Table 5", title=f"{SCOPE}: productive development initiatives by target sector and "
                       f"production type, {PERIOD}", unit="(Number of initiatives)", source=SOURCE,
                       notes=[("Note", "Horizontal: open to firms in all or most sectors. No initiative targets "
                               "construction, trade, or transport and communications as a sector. Regional bodies: "
                               "programmes covering more than one country.")]),
    }

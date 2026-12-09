"""Step 04: tables for the Caribbean PDP app (apps/carib_pdp), written to empirics/output/carib_pdp/app/.

Inputs are the inventory summary tables copied from wanderdata/CaribbeanPDP (inputs/dril/, see its
README for the source commit) and Graph 2's employment shares (step 01). Counts are numbers of
initiatives. Shares of external finance use initiatives with a known main funder as denominator.

    headline.csv              totals quoted on the overview page
    country_profile.csv       one row per country and for regional bodies: funders, levels, fragmentation,
                              information available, lender concentration
    field_by_country.csv      initiatives by field of action and country (long)
    instrument_funder_by_country.csv  initiatives by instrument group, main funder and country (long)
    mix_vs_employment.csv     sector-targeted initiatives and employment, by sector and production type
    lender_instrument.csv, country_lender.csv  initiatives financed by development banks and donors, by
                              lender group (CaribbeanPDP C-020)
    budget_usd_bands.csv, budget_by_funder.csv  budget information (preliminary)
    register.csv              one row per initiative (CaribbeanPDP C-021), shown in the app only when enabled
    tm_field_instrument.csv, tm_lender_country.csv, tm_bodies.csv  data of the treemaps
    field_instrument.csv, funder_by_field.csv, funder_by_instrument.csv, sector_by_type.csv,
    information.csv           the report's graphs 9 to 12 and table 5, unchanged
"""
import shutil

import pandas as pd

from config import DATA, INPUTS, OUTPUT
import inventory as INV

D = INPUTS / "dril"
APP = OUTPUT / "app"
# Inventory sectors compared with the seven sectors of Graph 2. Tourism is read against trade, restaurants
# and hotels, the sector that contains it; construction, trade and transport are never targeted.
SECTOR_MAP = {"AGR": "AGR", "MIU": "MIU", "MAN": "MAN", "CON": "CON", "TOUR": "TRH", "TRH": "TRH", "TSC": "TSC",
              "OTH": "OTH"}
SECTOR_NAME = {"AGR": "Agriculture, forestry and fishing", "MIU": "Mining and utilities", "MAN": "Manufacturing",
               "CON": "Construction", "TRH": "Trade, restaurants and hotels (tourism)",
               "TSC": "Transport, storage and communications", "OTH": "Other services"}
FIELD_LABEL = dict(INV.FIELD_LABEL, territorial_clusters="Territorial articulation and clusters",
                   governance="Governance")


def country_profile():
    fc = pd.read_csv(D / "funder_by_country.csv", keep_default_na=False)
    cp = pd.read_csv(D / "country_profile.csv")
    cl = pd.read_csv(D / "country_lender.csv")
    p = fc.merge(cp.drop(columns="records"), on="iso3", how="left")
    p["donor_share_pct"] = pd.to_numeric(p["donor_share_pct"])
    p["donor_or_regional_share_pct"] = pd.to_numeric(p["donor_or_regional_share_pct"])
    p["single_body_pct"] = (100 * p["bodies_with_one"] / p["bodies"]).round(1)
    p["initiatives_per_body"] = (p["initiatives_own_bodies"] / p["bodies"]).round(2)
    p["budget_found_pct"] = (100 * p["budget_found"] / p["budget_applicable"]).round(1)
    p["confidence_A_pct"] = (100 * p["confidence_A"] / p["records"]).round(1)
    def lead(g):
        m = g["records"].max()
        return pd.Series(dict(lender_groups=len(g), top_lender=" / ".join(sorted(g.loc[g["records"] == m, "lender_group"])),
                              top_lender_records=m, donor_records=g["records"].sum()))
    top = cl.groupby("iso3")[["lender_group", "records"]].apply(lead)
    p = p.merge(top.reset_index(), on="iso3", how="left")
    p["top_lender_share_pct"] = (100 * p["top_lender_records"] / p["donor_records"]).round(1)
    assert (p["donor_records"].fillna(0) == p["dfi_donor"]).all()
    p["production_type"] = p["production_type"].replace({"Regional": "Regional bodies"})
    return p


def mix_vs_employment():
    st = pd.read_csv(D / "sector_by_type.csv")
    g2 = pd.read_csv(DATA / "g2_sectors_types.csv")
    rows = []
    for _, r in st.iterrows():
        t = r["production_type"]
        if t not in set(g2["type"]):
            continue
        counts = {}
        for k, s in SECTOR_MAP.items():
            counts[s] = counts.get(s, 0) + int(r[k])
        targeted = sum(counts.values())
        emp = g2[g2["type"] == t].set_index("sector")["emp_share_pct"]
        members = g2.loc[g2["type"] == t, "members"].iloc[0]
        for s, n in counts.items():
            rows.append(dict(production_type=t, sector=s, sector_name=SECTOR_NAME[s], initiatives=n,
                             targeted_total=targeted, horizontal=int(r["horizontal"]),
                             initiatives_share_pct=round(100 * n / targeted, 1) if targeted else None,
                             employment_share_pct=round(float(emp[s]), 1),
                             employment_countries=members))
    return pd.DataFrame(rows)


SECTOR_SHORT = {"horizontal": "Horizontal", "AGR": "Agriculture, forestry and fishing", "MIU": "Mining and utilities",
                "MAN": "Manufacturing", "CON": "Construction", "TOUR": "Tourism", "TRH": "Trade, restaurants and hotels",
                "TSC": "Transport, storage and communications", "OTH": "Other services"}


def register(names):
    r = pd.read_csv(D / "register.csv", keep_default_na=False, dtype=str)
    r["field_label"] = r["field"].map(FIELD_LABEL)
    r["sector_label"] = r["sector"].map(SECTOR_SHORT)
    r["production_type"] = r["iso3"].map(names["production_type"])
    r["country"] = r["iso3"].map(names["name"])
    return r


def treemaps(r):
    k = r.assign(known=r["main_funder"] != "NF", donor=r["main_funder"] == "dfi_donor")
    fi = k.groupby(["field_label", "instrument_group"], as_index=False).agg(
        initiatives=("record_id", "size"), donor=("donor", "sum"), known=("known", "sum"))
    fi["donor_share_pct"] = (100 * fi["donor"] / fi["known"]).round(1)
    lc = (r[r["main_funder"] == "dfi_donor"].groupby(["lender_group", "country"], as_index=False)
          .agg(initiatives=("record_id", "size")))
    own = r[~r["entity_id"].str.startswith("DON-")]
    bo = own.groupby(["production_type", "country", "entity_id", "entity_name"], as_index=False).agg(
        initiatives=("record_id", "size"))
    return fi, lc, bo


def main():
    APP.mkdir(parents=True, exist_ok=True)
    n = INV.numbers()
    keys = ["records", "countries_with_records", "known_funder", "domestic_public", "dfi_donor", "regional_body",
            "not_found", "donor_share_pct", "donor_or_regional_share_pct", "evaluation_found", "confidence_C",
            "info_budget_found", "info_budget_applicable", "info_budget_found_pct", "info_confidence_A_pct",
            "frag_initiatives", "frag_bodies", "frag_single", "lv_national", "lv_subnational", "lv_regional",
            "lv_external", "half_n", "s_horizontal"]
    pd.DataFrame({"item": keys, "value": [n[k] for k in keys]}).to_csv(APP / "headline.csv", index=False)
    prof = country_profile()
    prof.to_csv(APP / "country_profile.csv", index=False)
    names = prof.set_index("iso3")[["name", "production_type"]]
    cf = pd.read_csv(D / "country_field.csv").melt(id_vars="iso3", var_name="field", value_name="initiatives")
    cf = cf[cf["field"] != "total"].join(names, on="iso3")
    cf["field_label"] = cf["field"].map(FIELD_LABEL)
    cf.to_csv(APP / "field_by_country.csv", index=False)
    pd.read_csv(D / "country_instrument_funder.csv").join(names, on="iso3").to_csv(
        APP / "instrument_funder_by_country.csv", index=False)
    pd.read_csv(D / "country_lender.csv").join(names, on="iso3").to_csv(APP / "country_lender.csv", index=False)
    mix_vs_employment().to_csv(APP / "mix_vs_employment.csv", index=False)
    reg = register(names)
    reg.to_csv(APP / "register.csv", index=False)
    for name, t in zip(("tm_field_instrument", "tm_lender_country", "tm_bodies"), treemaps(reg)):
        t.to_csv(APP / f"{name}.csv", index=False)
    for f in ("lender_instrument", "budget_usd_bands", "budget_by_funder", "funder_by_instrument", "sector_by_type",
              "information", "level"):
        shutil.copyfile(D / f"{f}.csv", APP / f"{f}.csv")
    for f in ("field_instrument", "funder_by_field"):            # field labels as in the report
        t = pd.read_csv(D / f"{f}.csv")
        t["label"] = t["field"].map(FIELD_LABEL)
        t.to_csv(APP / f"{f}.csv", index=False)
    print("app tables written:", APP)


if __name__ == "__main__":
    main()

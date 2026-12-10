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
    circles.csv               nested circle layout: countries, the bodies in each, their initiatives (circlify)
    modern.csv                competitive and risk-capital schemes (inputs/modern_instruments.csv, D-087)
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


def circles(r):
    """Circle packing of countries (and regional programmes), the bodies that run initiatives in each, and the
    initiatives of each body (all of equal size). Coordinates in a unit circle; deterministic for given input."""
    import circlify
    order = {t: i for i, t in enumerate(["Resource and energy economies", "Tourism and services economies",
                                         "Mixed economies", "Other Caribbean economies", "Regional"])}
    data = []
    for iso, g in sorted(r.groupby("iso3"), key=lambda kv: (-len(kv[1]), kv[0])):
        ents = []
        for eid, e in sorted(g.groupby("entity_id"), key=lambda kv: (-len(kv[1]), kv[0])):
            kids = [{"id": f"{iso}|{eid}|{rid}", "datum": 1} for rid in sorted(e["record_id"])]
            ents.append({"id": f"{iso}|{eid}", "datum": len(e), "children": kids})
        data.append({"id": iso, "datum": len(g), "children": ents})
    out = circlify.circlify(data, show_enclosure=False, target_enclosure=circlify.Circle(x=0, y=0, r=1))
    rec = r.set_index("record_id")
    ent = r.drop_duplicates(["iso3", "entity_id"]).set_index(["iso3", "entity_id"])
    rows = []
    for c in out:
        parts = c.ex["id"].split("|")
        iso = parts[0]
        row = dict(level=c.level, iso3=iso, x=round(c.x, 6), y=round(c.y, 6), r=round(c.r, 6), initiatives=c.ex["datum"])
        if len(parts) >= 2:
            row.update(entity_id=parts[1], entity_name=ent.loc[(iso, parts[1]), "entity_name"],
                       donor_unit=parts[1].startswith("DON-"))
        if len(parts) == 3:
            x = rec.loc[parts[2]]
            row.update(record_id=parts[2], initiative_name=x["initiative_name"], funder_group=x["funder_group"],
                       field_label=x["field_label"])
        rows.append(row)
    c = pd.DataFrame(rows)
    names = r.drop_duplicates("iso3").set_index("iso3")
    c["country"] = c["iso3"].map(names["country"])
    c["production_type"] = c["iso3"].map(names["production_type"])
    return c.sort_values(["level", "iso3"]).reset_index(drop=True)


def main():
    APP.mkdir(parents=True, exist_ok=True)
    n = INV.numbers()
    keys = ["records", "countries_with_records", "known_funder", "domestic_public", "dfi_donor", "regional_body",
            "not_found", "donor_share_pct", "donor_or_regional_share_pct", "evaluation_found", "confidence_C",
            "info_budget_found", "info_budget_applicable", "info_budget_found_pct", "info_confidence_A_pct",
            "frag_initiatives", "frag_bodies", "frag_single", "lv_national", "lv_subnational", "lv_regional",
            "lv_external", "half_n", "s_horizontal"]
    vals = [n[k] for k in keys]
    reg0 = pd.read_csv(D / "register.csv", keep_default_na=False)
    mod0 = pd.read_csv(INPUTS / "modern_instruments.csv")
    mf = reg0.set_index("record_id").loc[mod0["record_id"], "main_funder"]
    rl = reg0[reg0["level"] == "regional"]
    extra = {"modern": len(mod0), "modern_dfi": int((mf == "dfi_donor").sum()),
             "modern_domestic": int((mf == "domestic_public").sum()), "modern_regional": int((mf == "regional_body").sum()),
             "modern_nf": int((mf == "NF").sum()), "tax": n["i_Tax incentives"], "tax_sti": n["tax_sti"],
             "tax_fields": n["tax_fields"], "inv_tax": n["inv_tax"], "f_finance": n["f_finance"],
             "fin_credit": n["fin_credit"], "f_tech_extension": n["f_tech_extension"],
             "f_entrepreneurship": n["f_entrepreneurship"], "f_sti": n["f_sti"], "f_digital": n["f_digital"],
             "ext_agr": int(((reg0["field"] == "tech_extension") & (reg0["sector"] == "AGR")).sum()),
             "s_targeted": n["records"] - n["s_horizontal"], "s_AGR": n["s_AGR"], "s_TOUR": n["s_TOUR"],
             "s_MAN": n["s_MAN"], "s_OTH": n["s_OTH"],
             "reg_records": int((reg0["iso3"] == "REG").sum()),
             "reg_regional_dfi": int((rl["main_funder"] == "dfi_donor").sum()),
             "reg_regional_own": int((rl["main_funder"] == "regional_body").sum()),
             "reg_bodies": int(rl["entity_id"].nunique())}
    pd.DataFrame({"item": keys + list(extra), "value": vals + list(extra.values())}).to_csv(APP / "headline.csv",
                                                                                           index=False)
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
    circles(reg).to_csv(APP / "circles.csv", index=False)
    mod = pd.read_csv(INPUTS / "modern_instruments.csv").merge(
        reg[["record_id", "country", "initiative_name", "funder_group", "funder_name", "field_label"]],
        on="record_id", how="left", validate="1:1")
    assert mod["country"].notna().all(), "modern_instruments.csv lists a record not in the register"
    mod.to_csv(APP / "modern.csv", index=False)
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

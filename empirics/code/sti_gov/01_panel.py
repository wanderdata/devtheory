"""Step 01: build the governance, R&D-funding and STI-body budget panels (WP10).

Outputs (empirics/data/processed/sti_gov/):
  governance_panel.csv  country-year classification of the lead STI body, 2000-2026
  rd_panel.csv          RICYT GERD, government-financed share, WEO expenditure, measure 4, 2013-2022
  body_points.csv       STI-body budget observations with shares (measures 1-3)
  arg_composition.csv   Argentina's Función Ciencia y Técnica by institution, long form
"""
import numpy as np
import pandas as pd

from config import GMD_EXTRACT, INPUTS, NAMES, PROCESSED, PWT, YEARS


def governance_panel():
    g = pd.read_csv(INPUTS / "governance_chronology.csv")
    rows = []
    for r in g.itertuples():
        for y in range(max(r.from_year, 2000), min(r.to_year, 2026) + 1):
            rows.append((r.iso3, y, r.model, r.lead_body, r.status))
    p = pd.DataFrame(rows, columns=["iso3", "year", "model", "lead_body", "source_status"])
    dup = p.duplicated(["iso3", "year"], keep=False)
    assert not dup.any(), p[dup]
    return p.sort_values(["iso3", "year"]).reset_index(drop=True)


def rd_panel(gov):
    r = pd.read_csv(INPUTS / "ricyt_edlc2024_annex.csv")
    r = r[r["status"].isin(["ok", "flagged"])]
    w = r.pivot_table(index=["iso3", "year"], columns="indicator", values="value").reset_index()
    flags = (r[r["status"] == "flagged"].groupby(["iso3", "year"])["note"]
             .apply(lambda s: "; ".join(s)).rename("flag").reset_index())
    w = w.merge(flags, on=["iso3", "year"], how="left")
    e = pd.read_csv(GMD_EXTRACT)[["iso3", "year", "weo_govexp_gdp"]]
    w = w.merge(e, on=["iso3", "year"], how="left")
    pwt = pd.read_excel(PWT, sheet_name="Data", usecols=["countrycode", "year", "rgdpe", "pop"])
    pwt = pwt.rename(columns={"countrycode": "iso3"})
    pwt["gdp_pc"] = pwt["rgdpe"] / pwt["pop"]
    w = w.merge(pwt[["iso3", "year", "gdp_pc"]], on=["iso3", "year"], how="left")
    w = w.merge(gov[["iso3", "year", "model"]], on=["iso3", "year"], how="left")
    w = w[w["year"].isin(YEARS)]
    w["gov_rd_gdp"] = w["gerd_gdp"] * w["gov_share"] / 100          # % of GDP
    w["gov_rd_exp"] = 100 * w["gov_rd_gdp"] / w["weo_govexp_gdp"]    # % of general-government expenditure
    w["name"] = w["iso3"].map(NAMES)
    cols = ["iso3", "name", "year", "model", "gerd_gdp", "gov_share", "gov_rd_gdp", "weo_govexp_gdp",
            "gov_rd_exp", "gdp_pc", "flag"]
    return w[cols].sort_values(["iso3", "year"]).reset_index(drop=True)


def body_points():
    b = pd.read_csv(INPUTS / "sti_body_budget_points.csv")
    computed = b["value"].isna() & b["amount_body"].notna() & b["amount_total"].notna()
    b.loc[computed, "value"] = 100 * b.loc[computed, "amount_body"] / b.loc[computed, "amount_total"]
    b["computed"] = computed
    assert b["value"].notna().all()
    arg = pd.read_csv(INPUTS / "arg_fcyt_composition.csv")
    within = arg[["year", "SECYT_MINCYT_ANPCYT"]].rename(columns={"SECYT_MINCYT_ANPCYT": "value"})
    within = within.assign(iso3="ARG", perimeter="within_sti",
                           body="SECyT/MINCyT and ANPCyT", unit="% of Función Ciencia y Técnica",
                           basis="credits approved by Congress",
                           source="Aristimuño (2023), Revista CTS 18(54), Cuadro 1, p. 243",
                           status="verified", computed=False)
    out = pd.concat([b, within], ignore_index=True)
    out["name"] = out["iso3"].map(NAMES)
    cols = ["iso3", "name", "year", "perimeter", "body", "value", "unit", "basis", "computed", "source", "status"]
    return out[cols].sort_values(["perimeter", "iso3", "year"]).reset_index(drop=True)


def arg_composition():
    a = pd.read_csv(INPUTS / "arg_fcyt_composition.csv")
    return a.melt(id_vars="year", var_name="institution", value_name="share").dropna()


def main():
    PROCESSED.mkdir(parents=True, exist_ok=True)
    gov = governance_panel()
    gov.to_csv(PROCESSED / "governance_panel.csv", index=False)
    rd = rd_panel(gov)
    rd.to_csv(PROCESSED / "rd_panel.csv", index=False, float_format="%.6g")
    body_points().to_csv(PROCESSED / "body_points.csv", index=False, float_format="%.6g")
    arg_composition().to_csv(PROCESSED / "arg_composition.csv", index=False)
    n = rd.dropna(subset=["gov_rd_exp"])
    print(f"governance {len(gov)} rows; R&D panel {len(rd)} rows, measure 4 for "
          f"{n['iso3'].nunique()} countries ({len(n)} country-years)")


if __name__ == "__main__":
    main()

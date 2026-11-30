import numpy as np
import plotly.graph_objects as go
import streamlit as st

from sti_lib import MODEL_COLOR, MODEL_LABEL, base_layout, footer, out, proc, show, verdict_chip

st.title("STI institutions and public budgets in Latin America and the Caribbean")
st.markdown("Paul Wander · Division of Production, Productivity and Management, UN-ECLAC · devtheory WP10 (first version, "
            "30 November 2026)")
st.markdown(
    "Governments in the region have repeatedly changed the rank of the body that leads science, technology and "
    "innovation (STI) policy. Argentina created a ministry in 2007, turned it into a secretariat inside the Ministry "
    "of Education in 2018, restored it in 2019 and moved its functions to the Cabinet Chief's office in 2023. Chile "
    "(2019) and Colombia (2020) created ministries, Mexico turned its council into a ministry-level secretariat in "
    "2025, and Uruguay has kept a coordinating secretariat in the Presidency. This dashboard asks how much these "
    "bodies weigh in public budgets, and whether ministerial rank goes with a larger budget than a council or office "
    "at the centre of government. The tests were written down before the comparisons were computed.")

pts = proc("body_points.csv")
e52 = out("p52_events.csv")
p53 = out("p53_pooled.csv").set_index("sample").loc["main"]
r54 = out("p54_regression.csv")
c54 = r54[(r54["sample"] == "main") & (r54["term"] == "centre_of_government")].iloc[0]
latest = out("rd_latest.csv")


def pt(iso, year, perim):
    r = pts[(pts.iso3 == iso) & (pts.year == year) & (pts.perimeter == perim)]
    return float(r["value"].iloc[0])


arg_within = pts[(pts.iso3 == "ARG") & (pts.perimeter == "within_sti") & pts.year.between(2013, 2022)]["value"]
comp = proc("arg_composition.csv")
conicet = comp[(comp.institution == "CONICET") & comp.year.between(2013, 2022)]["share"]
col_ev = e52[e52["iso3"] == "COL"].iloc[0]
lac = latest[~latest["iso3"].isin(["USA", "CAN", "ESP", "PRT", "VEN", "TTO", "GTM"])]

st.subheader("Main findings")
c1, c2 = st.columns(2)
with c1:
    st.markdown(
        f"The lead STI body is a small line in the budget. Colombia's Colciencias, and from 2020 Minciencias, "
        f"received {pt('COL', 2013, 'lead_body'):.2f}% of the national budget (PGN) in 2013 and "
        f"{pt('COL', 2026, 'lead_body'):.2f}% in 2026. Chile's Ministry of Science, including its funding agency "
        f"ANID, had {pt('CHL', 2023, 'lead_body'):.2f}% of the national budget in 2023 and "
        f"{pt('CHL', 2025, 'lead_body'):.2f}% in 2025. Mexico's Ramo 38 (CONACYT and its research centres) had "
        f"{pt('MEX', 2003, 'lead_body'):.2f}% of programmable federal spending in 2003 and "
        f"{pt('MEX', 2021, 'lead_body'):.2f}% in 2021. Brazil's MCTI accounted for {pt('BRA', 2024, 'lead_body'):.2f}% of "
        "federal payments in 2024. These figures come from different sources and bases (approved or executed), so "
        "comparisons between countries are approximate.")
    st.markdown(
        f"The lead body also controls only part of public STI money. In Argentina the ministry and its funding agency "
        f"held between {arg_within.min():.1f}% and {arg_within.max():.1f}% of the budget function for science and "
        f"technology in 2013–2022, against {conicet.min():.0f}% to {conicet.max():.0f}% for CONICET alone. Chile's ministry held "
        f"{pt('CHL', 2023, 'within_sti'):.0f}% of the public CTCI budget in 2023, and Mexico's CONACYT "
        f"{pt('MEX', 2010, 'within_sti'):.0f}% of federal science and technology spending in 2010. Most public STI "
        "money is spent by research councils, sectoral institutes, universities and other ministries, so coordinating "
        "them is a task for any governance form.")
with c2:
    st.markdown(
        f"Changes of rank did not show a budget effect. Pre-specified test P52 (a ministry raises the lead body's "
        f"budget share) is {verdict_chip(e52['verdict_P52'].iloc[0])}: of four events, only Argentina's 2020 "
        f"restoration moved the ministry's share by more than its usual year-to-year variation. Colombia's lead body "
        f"averaged {col_ev['post_mean']:.3f}% of the PGN in 2020–2022, against {col_ev['pre_mean']:.3f}% in the "
        f"observed years 2013–2018, a decline that had started before the ministry was created. For total "
        f"public R&D funding as a share of public spending, test P53 is {verdict_chip(p53['verdict_P53'])}: the pooled "
        f"change around five events, relative to countries without institutional change, was {p53['pooled']:+.2f} log "
        f"points, and an effect of 0.15 log points or more can be ruled out at the pre-specified level (minimum "
        f"detectable effect {p53['mde']:.2f}).", unsafe_allow_html=True)
    st.markdown(
        f"Across countries, the association runs the other way. Test P54 is {verdict_chip(c54['verdict_P54'])}: "
        f"conditional on GDP per head, countries whose lead body is a council or office at the centre of government "
        f"(Panama, Paraguay, Uruguay and the United States) fund R&D at a level about "
        f"{100 * (1 - np.exp(c54['coef'])):.0f}% lower relative to public spending than countries with a ministry "
        f"(coefficient {c54['coef']:+.2f} log points, 90% interval {c54['ci90_low']:+.2f} to {c54['ci90_high']:+.2f}, "
        f"{int(c54['n'])} countries). Together with the absence of a budget change when ranks change, the more likely "
        "reading is that countries with larger public research systems have created ministries, not that ministries "
        "enlarged the systems. With so few countries and events, this is an association.",
        unsafe_allow_html=True)

st.subheader("Government-financed R&D as a share of public spending, latest year")
d = latest[~latest["iso3"].isin(["VEN"])].sort_values("gov_rd_exp")
fig = go.Figure(go.Bar(
    x=d["gov_rd_exp"], y=d["name"], orientation="h", marker_color=[MODEL_COLOR.get(m, "#c3c2b7") for m in d["model"]],
    customdata=d[["year", "model"]].assign(model=d["model"].map(MODEL_LABEL)),
    hovertemplate="%{y} (%{customdata[0]})<br>%{x:.2f}% of general-government expenditure<br>%{customdata[1]}"
                  "<extra></extra>", showlegend=False))
for m in ["ministry", "unit_in_ministry", "centre_of_government", "agency", "unclassified"]:
    fig.add_trace(go.Bar(x=[None], y=[None], name=MODEL_LABEL[m], marker_color=MODEL_COLOR[m], orientation="h"))
base_layout(fig, xtitle="% of general-government total expenditure", height=560)
fig.update_yaxes(type="category", gridcolor="rgba(0,0,0,0)")
tab = d[["name", "year", "model", "gerd_gdp", "gov_share", "gov_rd_gdp", "weo_govexp_gdp", "gov_rd_exp"]].rename(
    columns={"name": "Country", "year": "Year", "model": "Lead STI body", "gerd_gdp": "GERD (% GDP)",
             "gov_share": "Government-financed (% of GERD)", "gov_rd_gdp": "Government-financed R&D (% GDP)",
             "weo_govexp_gdp": "General-government expenditure (% GDP)",
             "gov_rd_exp": "Government-financed R&D (% of expenditure)"})
show(fig, tab.round(3), caption=(
    f"Colour: form of the lead STI body in that year. In Latin America the share ranges from "
    f"{lac['gov_rd_exp'].min():.2f}% to {lac['gov_rd_exp'].max():.2f}% of public spending. Government-financed R&D "
    "is total R&D spending (GERD) times the share financed by government (RICYT); it covers all public R&D, not only "
    "the lead STI body. Some countries count public universities' own research funds as higher-education rather than "
    "government financing, which lowers their figure (OQ-93). Venezuela is omitted because its expenditure ratios "
    "after hyperinflation are not comparable."), key="home_bar")
footer()

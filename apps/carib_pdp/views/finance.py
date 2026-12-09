import plotly.graph_objects as go
import streamlit as st

from carib_lib import (FUNDER_COLOURS, FUNDERS, INSTR_COLOURS, INSTRUMENTS, bars_by_type, base_layout, footer,
                       headline, load, profile, show, stacked_h, table, treemap)
from carib_lib import C_CONTEXT, CATEGORICAL

h = headline()
st.title("Sources of finance")
st.markdown(
    "The main funder of each initiative is recorded as the domestic public budget, a regional body financing from "
    "its own resources, a development bank or donor, or a private funder. A programme run by a national agency with "
    "donor finance counts as donor-financed; co-financing is not recorded. Shares use initiatives whose main funder "
    f"is known ({h['known_funder']} of {h['records']}) as denominator. They are lower bounds for external finance, "
    "because the operations of development finance institutions other than IDB Invest, the IFC and Proparco were "
    "included only where they were found.")

st.subheader("Main funder by field of action and by instrument")
ff = load("funder_by_field")
fi = load("funder_by_instrument")
for d, col in ((ff, "label"), (fi, "instrument")):
    for k in FUNDERS:
        d[k + " %"] = (100 * d[k] / d["total"]).round(1)
    d["cat"] = d[col] + " (" + d["total"].astype(int).astype(str) + ")"
pc = {k + " %": v for k, v in FUNDER_COLOURS.items()}
c1, c2 = st.columns([3, 2])
with c1:
    fig = stacked_h(ff.sort_values("total", ascending=False), "cat", list(pc), pc, "percent of initiatives", pct=True)
    fig.for_each_trace(lambda t: t.update(name=t.name.replace(" %", "")))
    show(fig, ff[["label"] + FUNDERS + ["total"]], caption="By field of action (Graph 10A of the report).",
         key="fin_field")
with c2:
    fig = stacked_h(fi, "cat", list(pc), pc, "percent of initiatives", pct=True, height=330)
    fig.for_each_trace(lambda t: t.update(name=t.name.replace(" %", "")))
    show(fig, fi[["instrument"] + FUNDERS + ["total"]], caption="By instrument (Graph 10B of the report). All tax "
         "incentive regimes are financed domestically.", key="fin_instr")

st.subheader("Share financed by development banks and donors, by country")
p = profile()
p["cat"] = p["name"] + " (" + p["known_funder"].astype(int).astype(str) + ")"
fig = bars_by_type(p, "donor_share_pct", "percent of initiatives whose main funder is known",
                   "%{y}: %{x:.1f} percent (%{customdata[0]} of %{customdata[1]})", ["dfi_donor", "known_funder"])
show(fig, p[["name", "production_type", "dfi_donor", "known_funder", "donor_share_pct", "donor_or_regional_share_pct"]],
     caption="Graph 11 of the report. In brackets: initiatives with a known main funder; shares based on "
             "fewer than 10 initiatives rest on few observations.", key="fin_country")

st.subheader("Instruments and funders in one country")
name = st.selectbox("Country", list(p["name"]), index=list(p["name"]).index("Jamaica"), key="fin_one")
iso = p.loc[p["name"] == name, "iso3"].iloc[0]
x = load("instrument_funder_by_country")
x = x[x["iso3"] == iso].pivot_table(index="instrument", columns="funder", values="records", aggfunc="sum",
                                    fill_value=0).reindex(index=INSTRUMENTS, columns=FUNDERS, fill_value=0)
x = x.reset_index()
fig = stacked_h(x, "instrument", FUNDERS, FUNDER_COLOURS, "number of initiatives", height=330, order=INSTRUMENTS)
show(fig, x, caption=f"{name}: initiatives by main instrument and main funder.", key="fin_one_chart")

st.subheader("Which development banks and donors finance what")
li = load("lender_instrument")
li["cat"] = li["lender_group"] + " (" + li["total"].astype(int).astype(str) + ")"
fig = stacked_h(li, "cat", INSTRUMENTS, INSTR_COLOURS, "number of initiatives")
show(fig, li.drop(columns="cat"),
     caption="Initiatives whose main funder is a development bank or donor, by lender group (the group of the first "
             "funder named) and main instrument.", key="fin_lender")
st.markdown(
    "The treemap shows the same initiatives by lender group and country. Area is the number of initiatives; the five "
    "largest groups have their own colour and the others are grey. Click a group to see its countries.")
lc = load("tm_lender_country")
big = list(lc.groupby("lender_group")["initiatives"].sum().sort_values(ascending=False).index[:5])
col = {g: CATEGORICAL[i] for i, g in enumerate(big)}
fig = treemap(lc, ["lender_group", "country"], "initiatives", colour_of=lambda path: col.get(path[0], C_CONTEXT),
              height=520)
show(fig, lc.rename(columns={"lender_group": "lender group"}),
     caption="Initiatives whose main funder is a development bank or donor, by lender group and country.",
     key="fin_treemap")
st.markdown(
    "Concentration of external finance by country: the number of lender groups that finance initiatives in each "
    "country, and the share of donor-financed initiatives held by the largest group. With few donor-financed "
    "initiatives in most countries, these shares describe the current portfolio rather than a stable pattern.")
cc = p.loc[p["dfi_donor"] > 0, ["name", "dfi_donor", "lender_groups", "top_lender", "top_lender_share_pct"]]
table(cc.rename(columns={"name": "country", "dfi_donor": "donor-financed initiatives",
                         "lender_groups": "lender groups", "top_lender": "largest group (ties joined)",
                         "top_lender_share_pct": "largest group, percent"}))

st.subheader("Budgets (preliminary)")
st.warning("Preliminary. Budgets are recorded as published, in the currency, basis and period of the source, and "
           "are never converted or added up. The analysis below describes the information available and the size "
           "of published amounts; it is not an estimate of spending.")
bf = load("budget_by_funder").groupby("group", as_index=False)[["budget_found", "budget_applicable"]].sum()
bf = bf.set_index("group").reindex(FUNDERS).reset_index()
bf["percent found"] = (100 * bf["budget_found"] / bf["budget_applicable"]).round(1)
fig = go.Figure(go.Bar(y=bf["group"], x=bf["percent found"], orientation="h",
                       marker=dict(color=[FUNDER_COLOURS[k] for k in bf["group"]]),
                       customdata=bf[["budget_found", "budget_applicable"]],
                       hovertemplate="%{y}: %{x:.1f} percent (%{customdata[0]} of %{customdata[1]})<extra></extra>"))
base_layout(fig, xtitle="percent of initiatives with a budget line", height=280, legend=False)
fig.update_yaxes(autorange="reversed", type="category", gridcolor="rgba(0,0,0,0)")
fig.update_xaxes(range=[0, 100], showgrid=True, gridcolor="#e1e0d9")
show(fig, bf, caption="Initiatives for which a budget amount was found, by main funder. Project documents of "
         "development banks and donors state amounts; national budgets seldom identify individual programmes.",
     key="fin_budget_found")
b = load("budget_usd_bands")
bands = ["Under 1 million", "1 to 5 million", "5 to 20 million", "20 million or more"]
b["basis"] = b["budget_basis"].map({"allocated": "Allocated (annual or operation total)", "executed": "Executed",
                                    "multi_year_total": "Multi-year total"})
st.markdown(
    f"Published amounts in US dollars exist for {int(b['total'].sum())} initiatives, almost all financed by "
    "development banks, donors or regional bodies. Most are operation or multi-year totals rather than annual "
    "amounts, so they indicate the scale of individual operations, not annual spending.")
table(b[["basis", "funder"] + bands + ["total"]])
footer()

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from carib_lib import (C_CONTEXT, CATEGORICAL, FUNDER_COLOURS, FUNDERS, LEVELS, TYPE_COLOURS, base_layout, footer,
                       headline, load, show, table, word)

h = headline()
st.title("Productive development policy initiatives in the Caribbean: six findings")
st.markdown(
    f"The inventory records {h['records']} productive development initiatives active between 2021 and 2026 in "
    f"{h['countries_with_records']} Caribbean countries and in regional bodies, taken from published sources. The "
    "number is large partly because the scope is wide: it covers any programme, fund, incentive regime or "
    "coordination initiative aimed at firms or producers. The six findings below describe how these initiatives are "
    "organised, what they do and what is known about them. Counts are numbers of initiatives, not amounts, and the "
    "records have not yet been reviewed by the governments concerned.")

# ---------------------------------------------------------------- 1
st.header("1. Dispersion across bodies")
st.markdown(
    f"The {h['frag_initiatives']} initiatives run by national, subnational and regional bodies belong to "
    f"{h['frag_bodies']} bodies, and {h['frag_single']} of these run a single initiative. In the chart each large "
    "circle is a country (or the group of regional programmes), each circle inside it is a body that runs "
    "initiatives, and each dot is one initiative, coloured by its main funder. Bodies drawn with a dashed outline are "
    "development banks or donors running programmes directly. A country made of many small circles with one or two "
    "dots each has a dispersed toolkit.")
c = load("circles")
fig = go.Figure()
shapes = []
for _, r in c[c["level"] == 1].iterrows():
    col = TYPE_COLOURS.get(r["production_type"], C_CONTEXT)
    shapes.append(dict(type="circle", xref="x", yref="y", x0=r.x - r.r, x1=r.x + r.r, y0=r.y - r.r, y1=r.y + r.r,
                       line=dict(color=col, width=1.5), fillcolor=col, opacity=0.13, layer="below"))
for _, r in c[c["level"] == 2].iterrows():
    shapes.append(dict(type="circle", xref="x", yref="y", x0=r.x - r.r, x1=r.x + r.r, y0=r.y - r.r, y1=r.y + r.r,
                       line=dict(color="#6f6f6a", width=0.8, dash="dot" if r["donor_unit"] else "solid"),
                       fillcolor="#ffffff", layer="below"))
leaves = c[c["level"] == 3]
for f in FUNDERS:
    g = leaves[leaves["funder_group"] == f]
    fig.add_trace(go.Scatter(
        x=g["x"], y=g["y"], mode="markers", name=f,
        marker=dict(size=7, color=FUNDER_COLOURS[f], line=dict(color="#ffffff", width=0.5)),
        customdata=g[["initiative_name", "entity_name", "country", "field_label"]],
        hovertemplate="%{customdata[0]}<br>%{customdata[1]}<br>%{customdata[2]} · %{customdata[3]}<extra></extra>"))
bodies = c[c["level"] == 2]
fig.add_trace(go.Scatter(x=bodies["x"], y=bodies["y"] + bodies["r"] * 0.92, mode="markers", showlegend=False,
                         marker=dict(size=4, color="rgba(0,0,0,0)"),
                         customdata=bodies[["entity_name", "initiatives", "country"]],
                         hovertemplate="%{customdata[0]} (%{customdata[2]}): %{customdata[1]} initiative(s)"
                                       "<extra></extra>"))
for _, r in c[c["level"] == 1].iterrows():
    fig.add_annotation(x=r.x, y=r.y + r.r, text=f"{r['country']} ({int(r['initiatives'])})", showarrow=False,
                       yshift=8, font=dict(size=11, color="#3d3d3a"))
fig.update_layout(shapes=shapes, height=820, margin=dict(l=10, r=10, t=30, b=10),
                  paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                  legend=dict(orientation="h", yanchor="bottom", y=1.0, x=0, title=None),
                  font=dict(family="system-ui, -apple-system, Segoe UI, sans-serif", color="#3d3d3a"))
fig.update_xaxes(visible=False, range=[-1.05, 1.05])
fig.update_yaxes(visible=False, range=[-1.05, 1.1], scaleanchor="x", scaleratio=1)
st.plotly_chart(fig, width="stretch", key="f1_circles", config={"displaylogo": False})
st.caption("Circle sizes are proportional to the number of initiatives. Country circles are shaded by production "
           "type (blue: resource and energy; orange: tourism and services; green: mixed; yellow: other Caribbean; pink: "
           "regional programmes). Hover on a dot for the initiative, its body "
           "and its field; hover near the top of a body's circle for the body's name.")
st.page_link("views/institutions.py", label="Institutions and information: dispersion by country and level")

# ---------------------------------------------------------------- 2
st.header("2. Distribution across fields of action")
st.markdown(
    f"Three fields account for most initiatives. Financing over the business life cycle is the largest, with "
    f"{h['f_finance']} initiatives, {h['fin_credit']} of them credit lines, guarantees or equity; most of their records "
    "describe the beneficiaries as micro, small or medium enterprises. Technology extension follows with "
    f"{h['f_tech_extension']}, but {h['ext_agr']} of these are agricultural extension and advisory services, not "
    f"digital programmes. Entrepreneurship support adds {h['f_entrepreneurship']}, mostly grants and training for new "
    f"and small firms. The fields that would most change the productive structure are thin: science, technology and "
    f"innovation has {h['f_sti']} initiatives and digital transformation {h['f_digital']}.")
fi = load("field_instrument").sort_values("total", ascending=False)
hl = {"Science, technology and innovation", "Digital transformation"}
fig = go.Figure(go.Bar(y=fi["label"], x=fi["total"], orientation="h",
                       marker=dict(color=[CATEGORICAL[1] if l in hl else CATEGORICAL[0] for l in fi["label"]]),
                       hovertemplate="%{y}: %{x} initiatives<extra></extra>"))
base_layout(fig, xtitle="number of initiatives", height=430, legend=False)
fig.update_yaxes(autorange="reversed", type="category", gridcolor="rgba(0,0,0,0)")
show(fig, fi[["label", "total"]].rename(columns={"label": "field of action", "total": "initiatives"}),
     caption="Main field of action of each initiative. Science, technology and innovation and digital transformation "
             "are shown in a second colour.", key="f2_fields")
st.page_link("views/mix.py", label="Fields of action and instruments: by country and instrument")

# ---------------------------------------------------------------- 3
st.header("3. Sector targeting")
m = load("mix_vs_employment")
tour = m[(m["production_type"] == "Tourism and services economies")].set_index("sector")
st.markdown(
    f"Most initiatives are horizontal: {h['s_horizontal']} of {h['records']} are open to firms in all or most "
    f"sectors. Of the {h['s_targeted']} that target a sector, {h['s_AGR']} target agriculture, forestry and fishing, "
    f"{h['s_TOUR']} tourism, {h['s_MAN']} manufacturing and {h['s_OTH']} other services; none targets construction, "
    "trade or transport. Targeting is therefore weighted toward agriculture relative to its share of employment. In the tourism "
    f"and services economies, agriculture accounts for {tour.loc['AGR', 'initiatives_share_pct']:.1f} percent of the "
    f"sector-targeted initiatives and {tour.loc['AGR', 'employment_share_pct']:.1f} percent of employment, while other "
    f"services account for {tour.loc['OTH', 'initiatives_share_pct']:.1f} and "
    f"{tour.loc['OTH', 'employment_share_pct']:.1f} percent.")
st_ = pd.DataFrame({"sector": ["Agriculture, forestry and fishing", "Tourism", "Manufacturing", "Other services",
                               "Mining and utilities"],
                    "initiatives": [h["s_AGR"], h["s_TOUR"], h["s_MAN"], h["s_OTH"],
                                    h["s_targeted"] - h["s_AGR"] - h["s_TOUR"] - h["s_MAN"] - h["s_OTH"]]})
fig = go.Figure(go.Bar(y=st_["sector"], x=st_["initiatives"], orientation="h", marker=dict(color=CATEGORICAL[0]),
                       hovertemplate="%{y}: %{x} initiatives<extra></extra>"))
base_layout(fig, xtitle="number of sector-targeted initiatives", height=300, legend=False)
fig.update_yaxes(autorange="reversed", type="category", gridcolor="rgba(0,0,0,0)")
show(fig, st_, caption=f"Initiatives that target one sector ({h['s_targeted']} of {h['records']}); horizontal "
     "initiatives excluded.", key="f3_sectors")
st.page_link("views/mix.py", label="Fields of action and instruments: sector targeting and employment by production type")

# ---------------------------------------------------------------- 4
st.header("4. Evaluation and published information")
st.markdown(
    f"A published evaluation or monitoring report was found for {h['evaluation_found']} of the {h['records']} "
    "initiatives, and neither contains a causal estimate of effects. Information on cost is also scarce: a budget "
    f"amount was found for {h['info_budget_found']} of the {h['info_budget_applicable']} initiatives with a budget "
    f"line ({h['info_budget_found_pct']:.1f} percent), mostly for programmes financed by development banks and donors, "
    "whose project documents state amounts. National budgets seldom identify individual programmes.")
bf = load("budget_by_funder").groupby("group", as_index=False)[["budget_found", "budget_applicable"]].sum()
bf = bf.set_index("group").reindex(FUNDERS).reset_index()
bf["percent"] = (100 * bf["budget_found"] / bf["budget_applicable"]).round(1)
fig = go.Figure(go.Bar(y=bf["group"], x=bf["percent"], orientation="h",
                       marker=dict(color=[FUNDER_COLOURS[k] for k in bf["group"]]),
                       customdata=bf[["budget_found", "budget_applicable"]],
                       hovertemplate="%{y}: %{x:.1f} percent (%{customdata[0]} of %{customdata[1]})<extra></extra>"))
base_layout(fig, xtitle="percent of initiatives with a budget line for which an amount was found", height=260,
            legend=False)
fig.update_yaxes(autorange="reversed", type="category", gridcolor="rgba(0,0,0,0)")
fig.update_xaxes(range=[0, 100])
show(fig, bf, caption="Budget amount found, by main funder. Budget figures are preliminary.", key="f4_info")
st.page_link("views/institutions.py", label="Institutions and information: information available by country")

# ---------------------------------------------------------------- 5
st.header("5. Competitive grants, risk capital and tax incentives")
st.markdown(
    f"Schemes that allocate funds to firms through a competition (challenge funds, competitive or matching grants, "
    f"business plan and pitch competitions) or provide seed, equity or venture capital are few: {h['modern']} of the "
    f"{h['records']} initiatives. Development banks and donors finance {h['modern_dfi']} of them and national budgets "
    f"{h['modern_domestic']}. Tax incentives are three times as common, with {h['tax']} regimes, all financed "
    f"domestically. They appear in {word(h['tax_fields'])} fields of action, most often as general investment regimes "
    f"({h['inv_tax']}), but only {word(h['tax_sti'])} has research and development as its main purpose: the research "
    "and development allowance of Trinidad and Tobago, a deduction of 40 percent of R&D spending capped at TT$3 "
    "million. The count of competitive and risk-capital schemes is a lower bound, because the inventory does not code "
    "instrument design; it comes from a reading of the records' names and notes.".replace("$", "\\$"))
mod = load("modern")
pairs = pd.DataFrame([
    {"group": f"Competitive grants and risk capital ({h['modern']})",
     **{f: int((mod["funder_group"] == f).sum()) for f in FUNDERS}},
    {"group": f"Tax incentives ({h['tax']})", **{f: (h["tax"] if f == "Domestic public budget" else 0) for f in FUNDERS}}])
fig = go.Figure()
for f in FUNDERS:
    fig.add_trace(go.Bar(y=pairs["group"], x=pairs[f], name=f, orientation="h", marker=dict(color=FUNDER_COLOURS[f]),
                         hovertemplate="%{y}: %{x}<extra>" + f + "</extra>"))
base_layout(fig, xtitle="number of initiatives", height=240)
fig.update_layout(barmode="stack", legend=dict(traceorder="normal"))
fig.update_yaxes(autorange="reversed", type="category", gridcolor="rgba(0,0,0,0)")
show(fig, pairs, caption="Initiatives by type of scheme and main funder.", key="f5_modern")
with st.expander(f"The {h['modern']} competitive and risk-capital schemes"):
    table(mod[["country", "initiative_name", "design", "funder_group", "funder_name"]].rename(columns={
        "initiative_name": "initiative", "funder_group": "main funder", "funder_name": "funder named"}))

# ---------------------------------------------------------------- 6
st.header("6. Regional initiatives")
st.markdown(
    f"Programmes covering more than one country are present but a small share: {h['reg_records']} of {h['records']} "
    f"initiatives. Regional bodies run {h['lv_regional']} of them through {word(h['reg_bodies'])} institutions, among "
    "them the Caribbean Development Bank, Caribbean Export, the CARICOM Secretariat and the OECS Commission; "
    f"{h['reg_regional_dfi']} of these are financed by development banks and donors and {h['reg_regional_own']} from "
    "the regional bodies' own resources. The others are multi-country programmes run directly by development banks "
    f"and donors. National bodies run {h['lv_national']} initiatives, so the regional level remains a small part of the "
    "toolkit.")
lv = pd.DataFrame({"level": list(LEVELS.values()),
                   "initiatives": [h["lv_national"], h["lv_subnational"], h["lv_regional"], h["lv_external"]]})
fig = go.Figure(go.Bar(y=lv["level"], x=lv["initiatives"], orientation="h",
                       marker=dict(color=[C_CONTEXT, C_CONTEXT, CATEGORICAL[1], C_CONTEXT]),
                       hovertemplate="%{y}: %{x}<extra></extra>"))
base_layout(fig, xtitle="number of initiatives", height=260, legend=False)
fig.update_yaxes(autorange="reversed", type="category", gridcolor="rgba(0,0,0,0)")
show(fig, lv, caption="Initiatives by level of the body that runs them; regional bodies highlighted.", key="f6_levels")
st.page_link("views/explorer.py", label="Initiative explorer: select 'Regional bodies' to list them")
footer()

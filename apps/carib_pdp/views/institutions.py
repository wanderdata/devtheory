import plotly.graph_objects as go
import streamlit as st

from carib_lib import (CATEGORICAL, LEVELS, TYPE_COLOURS, bars_by_type, base_layout, footer, headline, load,
                       profile, show, stacked_h, treemap)

h = headline()
st.title("Institutions and information")
st.markdown(
    "Each initiative is recorded under the body that runs it, and the level of that body: national, subnational, "
    "regional, or a development bank or donor running the programme directly. The measures below describe how the "
    "initiatives are distributed across institutions and how much is published about them.")

st.subheader("Level of the body that runs the initiative")
p = profile()
lv = p.rename(columns=LEVELS)
lv["cat"] = lv["name"]
cols = list(LEVELS.values())
colours = dict(zip(cols, CATEGORICAL[:4]))
fig = stacked_h(lv, "cat", cols, colours, "number of initiatives")
show(fig, lv[["name"] + cols], caption=f"All countries: {h['lv_national']} initiatives run by national bodies, "
     f"{h['lv_subnational']} by subnational governments, {h['lv_regional']} by regional bodies and {h['lv_external']} "
     "directly by development banks and donors.", key="inst_levels")

st.subheader("Dispersion across bodies")
st.markdown(
    f"The {h['frag_initiatives']} initiatives run by national and regional bodies belong to {h['frag_bodies']} "
    f"bodies, and {h['frag_single']} of these run a single initiative. The chart shows, for each country, the share "
    "of bodies that run only one initiative; the table adds the number of bodies and initiatives per body. Small "
    "public administrations with many single-programme bodies face higher coordination costs, although a body that "
    "runs one large programme is not in itself a sign of fragmentation.")
p["cat"] = p["name"] + " (" + p["bodies"].astype(int).astype(str) + ")"
fig = bars_by_type(p, "single_body_pct", "percent of bodies running a single initiative",
                   "%{y}: %{x:.1f} percent (%{customdata[0]} of %{customdata[1]} bodies)", ["bodies_with_one", "bodies"])
show(fig, p[["name", "initiatives_own_bodies", "bodies", "bodies_with_one", "single_body_pct",
             "initiatives_per_body"]],
     caption="Bodies: national, subnational and regional bodies that run at least one initiative (number in "
             "brackets). Initiatives run directly by development banks and donors are excluded.", key="inst_frag")

st.markdown(
    "The treemap shows the same bodies inside their countries. Each small rectangle is one body, sized by the number "
    "of initiatives it runs; a country made of many rectangles of equal small size has a dispersed toolkit. Click a "
    "production type or a country to open it.")
bo = load("tm_bodies")
fig = treemap(bo, ["production_type", "country", "entity_name"], "initiatives",
              colour_of=lambda path: TYPE_COLOURS[path[0]], height=700)
show(fig, bo.drop(columns="entity_id").rename(columns={"entity_name": "body"}),
     caption="National, subnational and regional bodies, by production type and country. Initiatives run directly "
             "by development banks and donors are excluded.", key="inst_treemap")

st.subheader("Information available")
st.markdown(
    "Two measures of what is published: the share of initiatives with a budget line for which an amount was found, "
    "and the share confirmed by an official source dated 2021 or later (confidence grade A). The other records rest "
    f"on development bank or donor documents (grade B) or on press and other secondary sources only (grade C, "
    f"{h['confidence_C']} records). Low shares indicate how little is published, not how little exists.")
fig = go.Figure()
fig.add_trace(go.Bar(y=p["name"], x=p["budget_found_pct"], name="Budget amount found", orientation="h",
                     marker=dict(color=CATEGORICAL[0]), hovertemplate="%{y}: %{x:.1f} percent<extra>budget</extra>"))
fig.add_trace(go.Bar(y=p["name"], x=p["confidence_A_pct"], name="Official source dated 2021 or later",
                     orientation="h", marker=dict(color=CATEGORICAL[1]),
                     hovertemplate="%{y}: %{x:.1f} percent<extra>official source</extra>"))
base_layout(fig, xtitle="percent of initiatives", height=640)
fig.update_layout(barmode="group")
fig.update_yaxes(autorange="reversed", type="category", gridcolor="rgba(0,0,0,0)")
fig.update_xaxes(range=[0, 100], showgrid=True, gridcolor="#e1e0d9")
show(fig, p[["name", "budget_found", "budget_applicable", "budget_found_pct", "confidence_A", "records",
             "confidence_A_pct"]], caption="Budget found: share of initiatives with a budget line (tax incentives "
     "and regulations have none). Budget figures are preliminary.", key="inst_info")
footer()

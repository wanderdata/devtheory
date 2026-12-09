import plotly.graph_objects as go
import streamlit as st

from carib_lib import (CATEGORICAL, INSTR_COLOURS, INSTRUMENTS, TYPES, base_layout, footer, load, profile, show,
                       stacked_h, treemap)

st.title("Fields of action and instruments")
st.markdown(
    "Each initiative is classified by its main field of action, using the ten fields and two foundations of ECLAC's "
    "framework for productive development policies, and by its main instrument. The selection below restricts the "
    "counts to one production type or one country.")

p = profile()
opts = ["All countries and regional bodies"] + TYPES + list(p["name"])
sel = st.selectbox("Countries shown", opts, key="mix_sel")
if sel == opts[0]:
    isos = list(p["iso3"])
elif sel in TYPES:
    isos = list(p.loc[p["production_type"] == sel, "iso3"])
else:
    isos = list(p.loc[p["name"] == sel, "iso3"])

st.subheader("Initiatives by field of action and instrument")
f = load("field_by_country")
f = f[f["iso3"].isin(isos)].groupby("field_label", as_index=False)["initiatives"].sum()
f = f.sort_values("initiatives", ascending=False)
inst = load("instrument_funder_by_country")
inst = inst[inst["iso3"].isin(isos)]
c1, c2 = st.columns(2)
with c1:
    fig = go.Figure(go.Bar(y=f["field_label"], x=f["initiatives"], orientation="h",
                           marker=dict(color=CATEGORICAL[0]), hovertemplate="%{y}: %{x}<extra></extra>"))
    base_layout(fig, xtitle="number of initiatives", height=460, legend=False)
    fig.update_yaxes(autorange="reversed", type="category", gridcolor="rgba(0,0,0,0)")
    show(fig, f.rename(columns={"field_label": "field of action"}),
         caption=f"Main field of action, {sel.lower() if sel == opts[0] else sel}: {int(f['initiatives'].sum())} "
                 "initiatives.", key="mix_fields")
with c2:
    i = inst.groupby("instrument", as_index=False)["records"].sum()
    i = i.set_index("instrument").reindex(INSTRUMENTS).fillna(0).reset_index()
    fig = go.Figure(go.Bar(y=i["instrument"], x=i["records"], orientation="h",
                           marker=dict(color=[INSTR_COLOURS[k] for k in i["instrument"]]),
                           hovertemplate="%{y}: %{x}<extra></extra>"))
    base_layout(fig, xtitle="number of initiatives", height=300, legend=False)
    fig.update_yaxes(autorange="reversed", type="category", gridcolor="rgba(0,0,0,0)")
    show(fig, i.rename(columns={"records": "initiatives"}),
         caption="Main instrument. Other instruments: regulation and standards, facilities, information and "
                 "promotion, and coordination platforms.", key="mix_instr")

st.subheader("The whole toolkit in one view")
st.markdown(
    "Each rectangle is a field of action, divided by main instrument; its area is the number of initiatives. The "
    "colour shows the share of initiatives with a known main funder that development banks and donors finance, from "
    "light (domestic) to dark (external). Click a field to open it. Areas count initiatives, not money: a tax "
    "incentive regime and a small training scheme have the same weight.")
tm = load("tm_field_instrument")
fig = treemap(tm, ["field_label", "instrument_group"], "initiatives", colour=("donor", "known"),
              colourbar="Donor-<br>financed", height=600)
show(fig, tm.rename(columns={"field_label": "field of action", "instrument_group": "instrument",
                             "donor": "donor-financed", "known": "known funder",
                             "donor_share_pct": "donor-financed, percent of known"}),
     caption="All countries and regional bodies. Numbers on each rectangle: initiatives and percent financed by "
             "development banks and donors.", key="mix_treemap")

st.subheader("Field of action by instrument, all countries")
fi = load("field_instrument")
fi["label"] = fi["label"] + " (" + fi["total"].astype(int).astype(str) + ")"
fig = stacked_h(fi.sort_values("total", ascending=False), "label", INSTRUMENTS, INSTR_COLOURS,
                "number of initiatives")
show(fig, fi[["label"] + INSTRUMENTS + ["total"]],
     caption="Graph 9 of the report. Each initiative counted once, by its main field and main instrument.",
     key="mix_fi")

st.subheader("Sector targeting and the structure of employment")
m = load("mix_vs_employment")
t = st.radio("Production type", list(dict.fromkeys(m["production_type"])), horizontal=True, key="mix_type")
g = m[m["production_type"] == t]
iso_name = dict(zip(p["iso3"], p["name"]))


def join(isos):
    n = [iso_name[i] for i in isos.split()]
    return n[0] if len(n) == 1 else ", ".join(n[:-1]) + " and " + n[-1]

st.markdown(
    f"Of the initiatives in the {t.lower()}, {int(g['horizontal'].iloc[0])} are horizontal, open to firms in all or "
    f"most sectors, and {int(g['targeted_total'].iloc[0])} target a sector. The chart compares the distribution of "
    "the sector-targeted initiatives with the distribution of employment in 2024. Employment shares refer to "
    f"{join(g['employment_countries'].iloc[0])}, the members of the group with sector data; the "
    "initiatives cover all members. Tourism initiatives are compared with trade, restaurants and hotels, the sector "
    "that contains tourism in the national accounts. The comparison is descriptive: a sector's share of employment "
    "is not a benchmark for its share of policy, but large gaps show where policy attention and economic weight "
    "diverge.")
fig = go.Figure()
fig.add_trace(go.Bar(y=g["sector_name"], x=g["initiatives_share_pct"], name="Sector-targeted initiatives",
                     orientation="h", marker=dict(color=CATEGORICAL[0]),
                     hovertemplate="%{y}: %{x:.1f} percent<extra>initiatives</extra>"))
fig.add_trace(go.Bar(y=g["sector_name"], x=g["employment_share_pct"], name="Employment, 2024", orientation="h",
                     marker=dict(color=CATEGORICAL[1]), hovertemplate="%{y}: %{x:.1f} percent<extra>employment</extra>"))
base_layout(fig, xtitle="percent", height=380)
fig.update_layout(barmode="group")
fig.update_yaxes(autorange="reversed", type="category", gridcolor="rgba(0,0,0,0)")
show(fig, g[["sector_name", "initiatives", "initiatives_share_pct", "employment_share_pct"]],
     caption="Shares of sector-targeted initiatives (horizontal initiatives excluded) and of employment, by sector.",
     key="mix_emp")
footer()

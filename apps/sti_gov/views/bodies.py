import plotly.graph_objects as go
import streamlit as st

from sti_lib import CATEGORICAL, MUTED, base_layout, footer, proc, show

st.title("Budgets of STI bodies")
st.markdown(
    "This page shows what the lead STI bodies and the wider set of STI-specific bodies receive, relative to the "
    "national budget and to the public STI budget. The figures are sourced points rather than complete official "
    "series. The workspace that built this version could not reach the budget offices' data portals, so each figure "
    "comes from a budget law, an execution report or a secondary study that quotes one; the table gives the source "
    "and basis of each. Complete series have been requested (OQ-92).")

pts = proc("body_points.csv")
comp = proc("arg_composition.csv")

st.subheader("Colombia: Colciencias and Minciencias as a share of the national budget")
col = pts[(pts.iso3 == "COL") & (pts.perimeter == "lead_body")].sort_values("year")
fig = go.Figure(go.Scatter(x=col["year"], y=col["value"], mode="lines+markers", name="Colciencias / Minciencias",
                           line=dict(color=CATEGORICAL[0], width=2), marker=dict(size=9),
                           hovertemplate="%{x}: %{y:.3f}% of the PGN<extra></extra>"))
fig.add_vline(x=2019.5, line=dict(color=MUTED, width=1, dash="dot"))
fig.add_annotation(x=2019.5, y=col["value"].max(), text="Ministry from 2020", showarrow=False, xanchor="left",
                   font=dict(color=MUTED, size=11))
base_layout(fig, ytitle="% of the Presupuesto General de la Nación", height=360, legend=False)
fig.update_yaxes(rangemode="tozero")
show(fig, col[["year", "body", "value", "basis", "source"]].round(4), caption=(
    "Share computed from the body's amount and the PGN total of the same year. Amounts for 2015, 2018 and 2020 are as "
    "reported in the press without the basis (initial or current appropriation) being stated. The law creating the "
    "ministry required it to start without staff or general expenses beyond Colciencias' budget."), key="col")

st.subheader("Argentina: what the ministry controls within the science and technology budget")
order = ["CONICET", "INTA", "CNEA", "SECYT_MINCYT_ANPCYT", "CONAE", "INTI", "UUNN", "Otros"]
label = {"SECYT_MINCYT_ANPCYT": "SECyT / MINCyT and ANPCyT", "UUNN": "National universities (CyT part)",
         "Otros": "Others"}
d = comp[comp.year >= 2001]
fig = go.Figure()
for i, inst in enumerate(["CONICET", "INTA", "CNEA", "SECYT_MINCYT_ANPCYT"]):
    x = d[d.institution == inst]
    fig.add_trace(go.Scatter(x=x["year"], y=x["share"], mode="lines+markers", name=label.get(inst, inst),
                             line=dict(color=CATEGORICAL[i], width=2), marker=dict(size=8),
                             hovertemplate=label.get(inst, inst) + " %{x}: %{y:.1f}%<extra></extra>"))
for x0, x1, t in [(2007.5, 2018.5, "Ministry"), (2018.5, 2019.5, "Secretariat"), (2019.5, 2022.5, "Ministry")]:
    fig.add_vrect(x0=x0, x1=x1, fillcolor="#e1e0d9" if t == "Secretariat" else "rgba(0,0,0,0)", line_width=0,
                  layer="below")
    fig.add_annotation(x=(x0 + x1) / 2, y=40, text=t, showarrow=False, font=dict(color=MUTED, size=11))
base_layout(fig, ytitle="% of the Función Ciencia y Técnica", height=420)
fig.update_yaxes(range=[0, 42])
w = d.pivot(index="year", columns="institution", values="share")[order].rename(columns=label).reset_index()
show(fig, w, caption=(
    "Credits approved by Congress, % of the budget function Ciencia y Técnica. Source: Aristimuño (2023), Cuadro 1, "
    "from the Oficina Nacional de Presupuesto. The function as a whole fell from 1.9% of the national administration's "
    "budget in 2010 to 1.48% in 2015 and 1.11% in 2019, and from 0.30% of GDP in 2023 to 0.164% in 2025 "
    "(Grupo EPC-CIICTI)."), key="arg")

st.subheader("All sourced points")
st.dataframe(pts[["name", "year", "perimeter", "body", "value", "unit", "basis", "source", "status"]].round(4),
             width="stretch", hide_index=True)
st.caption("Perimeter: lead_body = the ministry, secretariat, council or agency leading STI policy, with the funding "
           "agencies grouped under it in the budget; sti_bodies = all bodies whose mandate is STI; within_sti = the lead "
           "body's share of the public STI budget. Status 'verified' means checked against the cited source in this "
           "session; several sources are secondary.")
footer()

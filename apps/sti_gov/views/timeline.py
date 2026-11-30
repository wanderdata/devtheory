import plotly.graph_objects as go
import streamlit as st

from sti_lib import MODEL_COLOR, MODEL_LABEL, MODELS, base_layout, chronology, footer, model_legend_traces, show

st.title("Who leads STI policy, and since when")
st.markdown(
    "The form of the body leading STI policy in each country, 2000–2026. A year takes the status that held for most "
    "of it. Finland and Korea are included as outside examples of the two models: Finland has no science ministry "
    "and coordinates through a Research and Innovation Council chaired by the Prime Minister, while Korea combines a "
    "Ministry of Science and ICT with a presidential council that deliberates the R&D budget.")

g = chronology()
g = g[g["to_year"] >= 2000].copy()
g["start"] = g["from_year"].clip(lower=2000)
g["end"] = g["to_year"].clip(upper=2026) + 1
order = g.groupby("iso3")["start"].min().index.tolist()
names = {"FIN": "Finland", "KOR": "Korea", "ESP": "Spain", "PRT": "Portugal", "USA": "United States",
         "CAN": "Canada"}
from empirics.common.countries import SHORT  # noqa: E402

names = {**SHORT, **names}
g["country"] = g["iso3"].map(names)
fig = go.Figure()
for _, r in g.iterrows():
    fig.add_trace(go.Bar(y=[r["country"]], x=[r["end"] - r["start"]], base=[r["start"]], orientation="h",
                         marker_color=MODEL_COLOR.get(r["model"], "#c3c2b7"), marker_line=dict(color="white", width=2),
                         showlegend=False,
                         hovertemplate=f"{r['country']}, {int(r['start'])}–{int(r['end']) - 1}<br>"
                                       f"{MODEL_LABEL.get(r['model'], r['model'])}<br>{r['lead_body']}<extra></extra>"))
model_legend_traces(fig, MODELS + ["unclassified"])
base_layout(fig, xtitle="Year", height=760)
fig.update_layout(barmode="overlay", bargap=0.35)
fig.update_xaxes(range=[2000, 2027], dtick=2)
fig.update_yaxes(type="category", categoryorder="category descending", gridcolor="rgba(0,0,0,0)")
show(fig, g[["country", "from_year", "to_year", "model", "lead_body", "event_date", "note", "source", "status"]],
     caption="Rows marked 'from-memory' in the table were not checked against a legal source in this session.",
     key="timeline")
footer()

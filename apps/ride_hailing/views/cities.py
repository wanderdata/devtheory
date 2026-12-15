import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from rh_lib import BLUE, MUTED, base_layout, entries, footer, num, out, show

st.title("Entry dates and estimates by city")
e, c = entries(), out("cities")
t = e[["cd_a", "city", "entry", "exit", "reentry", "precision", "source", "note"]].copy()
st.markdown(
    "Launch dates were compiled from company notices and the press, one source per city. The platform began in Mexico City and went first to large cities. In some states governments or taxi "
    "organisations delayed it: in Durango the service announced for August 2016 started in April 2019, after a court ruling.")
d = t.dropna(subset=["entry"]).copy()
d["date"] = pd.to_datetime(d["entry"].where(d["entry"].str.len() > 7, d["entry"] + "-15"))
d = d.sort_values("date")
fig = go.Figure(go.Scatter(x=d["date"].dt.strftime("%Y-%m-%d").tolist(), y=d["city"].tolist(), mode="markers", marker=dict(size=9, color=BLUE), showlegend=False,
                           hovertemplate="%{y}: %{x}<extra></extra>"))
base_layout(fig, xtitle="launch of the service", height=760, legend=False)
fig.update_yaxes(type="category", autorange="reversed", dtick=1)
fig.update_xaxes(type="date")
show(fig, key="dates", caption="Cities of the survey with a recorded launch. Dates known only by month are placed on the 15th. The estimates use entries up to 2019.")
st.dataframe(t.drop(columns="cd_a"), width="stretch", hide_index=True, column_config={"source": st.column_config.LinkColumn("source")})

st.subheader("Estimated effect on passenger drivers by city")
x = c[c["entered"]].sort_values("effect_driver", ascending=False)
fig = go.Figure(go.Bar(x=x["effect_driver"], y=x["city"], orientation="h", marker_color=BLUE, showlegend=False, customdata=x["launch"],
                       hovertemplate="%{y} (%{customdata}): %{x:.2f}<extra></extra>"))
base_layout(fig, xtitle="percentage points of the population 15+", height=620, legend=False)
fig.update_yaxes(type="category", autorange="reversed", dtick=1)
fig.update_xaxes(zeroline=True, zerolinecolor=MUTED)
show(fig, x.round(3), key="byc", caption=f"Mean of up to twelve full quarters. The estimate is positive in {int((x['effect_driver'] > 0).sum())} of {len(x)} cities. Estimates for single cities carry large "
     "sampling error and have no intervals; differences between cities should not be interpreted.")
footer()

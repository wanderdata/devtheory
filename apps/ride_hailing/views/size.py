import plotly.graph_objects as go
import streamlit as st

from rh_lib import BLUE, MUTED, base_layout, footer, num, out, show

st.title("Size of the platform and taxi incumbents")
d = out("model_path")
s = 100 * out("shock_size").set_index("item").loc["fte_share", "value"]
first = d[~d["licences_bind"]]["jobs_share"].min() * 100
st.markdown(
    f"The effect on incumbents changes in nature as the platform grows. While taxi licences earn a rent, entry lowers the rent and leaves the number of "
    f"taxis unchanged. In the baseline calibration rents are exhausted when platform jobs reach between {num(first - 0.05)}% and {num(first)}% of the population aged 15 and "
    f"over. From then on taxi drivers leave or earn less. The main simulation ({num(s)}%) uses the company's count of drivers at the end of 2018, converted to full-time jobs.")
opts = {"Licence rent per taxi (formal wages)": ("licence_rent", 1), "Nominal earnings of taxi drivers (% change)": ("taxi_earnings_nominal_pct", 1),
        "Taxi drivers (% of population 15+)": ("L_T", 100), "Taxi fare (% change)": ("taxi_fare_pct", 1), "Welfare per platform job (formal wages)": ("welfare_per_job", 1),
        "Formal employment (persons per 1,000 platform jobs)": ("formal_per_1000", 1), "Public revenue per platform job (formal wages)": ("treasury_per_job", 1)}
pick = st.selectbox("Variable", list(opts))
k, mult = opts[pick]
fig = go.Figure(go.Scatter(x=100 * d["jobs_share"], y=mult * d[k], mode="lines+markers", line=dict(color=BLUE, width=2.5), marker=dict(size=6),
                           hovertemplate="jobs %{x:.2f}%: %{y:.3f}<extra></extra>", showlegend=False))
fig.add_vline(x=s, line=dict(color=MUTED, dash="dot", width=1))
fig.add_annotation(x=s, y=1, yref="paper", text="main simulation", showarrow=False, xanchor="left", xshift=5, font=dict(size=11, color="#52514e"))
base_layout(fig, xtitle="platform jobs, % of population 15+", ytitle=pick, height=430, legend=False)
show(fig, d[["jobs_share", k]].round(5), key="size", caption="Baseline calibration for Mexican cities, foreign owner. Each point is a separate equilibrium.")

st.subheader("Sensitivity of the main simulation")
v = out("model_sensitivity").copy()
base = out("model_main").set_index("shock").loc["Foreign platform", "welfare_per_job"]
order = v.groupby("parameter")["welfare_per_job"].agg(lambda x: x.max() - x.min()).sort_values(ascending=False).index
fig = go.Figure()
for p in order:
    r = v[v["parameter"] == p].sort_values("welfare_per_job")
    fig.add_trace(go.Scatter(x=r["welfare_per_job"], y=[p, p], mode="lines+markers", line=dict(color=BLUE, width=3), marker=dict(size=8), showlegend=False,
                             customdata=r["value"], hovertemplate="%{y} = %{customdata:.3g}: %{x:.2f}<extra></extra>"))
fig.add_vline(x=base, line=dict(color=MUTED, dash="dot", width=1))
base_layout(fig, xtitle="welfare per platform job, annual formal wages", height=430, legend=False)
fig.update_yaxes(autorange="reversed", type="category")
show(fig, v.round(3), key="sens", caption=f"Each line joins the results at the lower and upper value of one parameter; the dotted line is the baseline ({num(base)}). The number of "
     "platform jobs is held at its main value, except in the row for the size of the shock, so a costlier service implies a more attractive one and a larger gain.")
footer()

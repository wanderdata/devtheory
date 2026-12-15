import plotly.graph_objects as go
import streamlit as st

from rh_lib import BLUE, GREEN, ORANGE, base_layout, footer, num, out, show

st.title("Ownership, commission and taxes")
p = out("model_policies").set_index("policy")
b, dom, cap, ss, tx = (p.loc[k] for k in ("Baseline", "Domestic owner", "Commission capped at 15%", "Social security contribution of 20% of net earnings",
                                          "Taxes of 8% withheld on fares"))
st.markdown(
    f"Policies are applied to a platform of given service quality, so the number of drivers responds. A domestic owner with the same costs raises welfare from "
    f"{num(b['welfare_per_baseline_job'])} to {num(dom['welfare_per_baseline_job'])} annual formal wages per job when the platform's profit is 5% of the fare. A commission of 15% "
    f"instead of 25% raises it to {num(cap['welfare_per_baseline_job'])}, but the platform would then operate at a loss under the assumed intermediation cost of 20% of the fare. "
    f"Untaxed, the platform changes public revenue by {num(b['treasury_per_baseline_job'])} per job. Withholding 8% of fares, close to the scheme in force since 2020, brings it to "
    f"{num(tx['treasury_per_baseline_job'])}, with {num(-tx['jobs_vs_baseline_pct'], 1)}% fewer platform jobs. A social security contribution of 20% brings it to "
    f"{num(ss['treasury_per_baseline_job'])}, with {num(-ss['jobs_vs_baseline_pct'], 1)}% fewer jobs.")
fig = go.Figure()
for k, n, c, m in (("welfare_per_baseline_job", "Welfare", BLUE, "circle"), ("leaves_country_per_baseline_job", "Leaves the country", ORANGE, "square"),
                   ("treasury_per_baseline_job", "Public revenue", GREEN, "diamond")):
    fig.add_trace(go.Scatter(x=p[k], y=p.index, mode="markers", name=n, marker=dict(size=12, color=c, symbol=m), hovertemplate="%{y}: %{x:.2f}<extra>" + n + "</extra>"))
base_layout(fig, xtitle="annual formal wages per baseline platform job", height=420)
fig.update_yaxes(autorange="reversed", type="category")
show(fig, key="pol", caption="Baseline calibration. Changes relative to the economy without a platform, divided by the number of platform jobs in the baseline.")
t = p.reset_index()[["policy", "jobs_vs_baseline_pct", "fare_pct", "platform_earnings_pct", "welfare_per_baseline_job", "treasury_per_baseline_job",
                     "leaves_country_per_baseline_job", "platform_profit_share_of_fares"]]
t["platform_profit_share_of_fares"] *= 100
st.dataframe(t.rename(columns={"policy": "Policy", "jobs_vs_baseline_pct": "Platform jobs (%)", "fare_pct": "Fare (%)", "platform_earnings_pct": "Drivers' net earnings (%)",
                               "welfare_per_baseline_job": "Welfare", "treasury_per_baseline_job": "Public revenue", "leaves_country_per_baseline_job": "Leaves the country",
                               "platform_profit_share_of_fares": "Platform profit (% of fares)"}).round(2), width="stretch", hide_index=True)
st.subheader("Gain from domestic ownership by the platform's profit margin")
o, q = out("model_ownership"), out("model_consistency").set_index("item")["value"]
fig = go.Figure(go.Scatter(x=o["profit_margin_pct_fare"], y=o["gain_domestic_owner"], mode="lines+markers", line=dict(color=BLUE, width=2.5), marker=dict(size=8), showlegend=False,
                           hovertemplate="margin %{x:.0f}% of the fare: %{y:.2f}<extra></extra>"))
base_layout(fig, xtitle="platform profit, % of the fare (commission of 25%)", ytitle="annual formal wages per job", height=340, legend=False)
show(fig, o.round(3), key="own", caption=f"The baseline assumes a margin of 5%. A platform that maximised current profit against the residual demand elasticity of the model ({num(q['residual_elasticity'], 1)}) "
     f"would charge a margin of about {q['implied_margin_pct_fare']:.0f}% of the fare, so the low margin reflects competition or pricing for growth, and may not last.")
st.caption("The cost of intermediation is not public. It decides whether a given cap is compatible with continued service.")
footer()

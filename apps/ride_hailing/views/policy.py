import plotly.graph_objects as go
import streamlit as st

from rh_lib import BLUE, GREEN, ORANGE, base_layout, footer, num, out, show

st.title("Ownership, commission and taxes")
p = out("model_policies").set_index("policy")
b, dom, cap, ss, no = (p.loc[k] for k in ("Baseline", "Domestic owner", "Commission capped at 15%", "Social security contribution of 20% of net earnings",
                                          "No tax withheld on fares"))
st.markdown(
    f"Policies are applied to a platform of given service quality, so the number of drivers responds. A domestic owner with the same costs raises real income from "
    f"{num(b['welfare_per_baseline_job'])} to {num(dom['welfare_per_baseline_job'])} formal wages per job, because only the platform's profit, assumed to be 5% of the fare, stays in "
    f"the country. A commission of 15% instead of 25% raises it to {num(cap['welfare_per_baseline_job'])}, but the platform would then operate at a loss under the assumed "
    f"intermediation cost of 20% of the fare. A social security contribution of 20% reduces platform jobs by {num(-ss['jobs_vs_baseline_pct'], 1)}% and raises public revenue by "
    f"{num(ss['treasury_per_baseline_job'] - b['treasury_per_baseline_job'])} per job. Without the taxes withheld on fares, the platform reduces public revenue "
    f"({num(no['treasury_per_baseline_job'])}).")
fig = go.Figure()
for k, n, c, m in (("welfare_per_baseline_job", "Real income", BLUE, "circle"), ("leaves_country_per_baseline_job", "Leaves the country", ORANGE, "square"),
                   ("treasury_per_baseline_job", "Public revenue", GREEN, "diamond")):
    fig.add_trace(go.Scatter(x=p[k], y=p.index, mode="markers", name=n, marker=dict(size=12, color=c, symbol=m), hovertemplate="%{y}: %{x:.2f}<extra>" + n + "</extra>"))
base_layout(fig, xtitle="annual formal take-home wages per baseline platform job", height=420)
fig.update_yaxes(autorange="reversed", type="category")
show(fig, key="pol", caption="Baseline calibration. Changes relative to the economy without a platform, divided by the number of platform jobs in the baseline.")
t = p.reset_index()[["policy", "jobs_vs_baseline_pct", "fare_pct", "platform_earnings_pct", "welfare_per_baseline_job", "treasury_per_baseline_job",
                     "leaves_country_per_baseline_job", "platform_profit_share_of_fares"]]
t["platform_profit_share_of_fares"] *= 100
st.dataframe(t.rename(columns={"policy": "Policy", "jobs_vs_baseline_pct": "Platform jobs (%)", "fare_pct": "Fare (%)", "platform_earnings_pct": "Drivers' net earnings (%)",
                               "welfare_per_baseline_job": "Real income", "treasury_per_baseline_job": "Public revenue", "leaves_country_per_baseline_job": "Leaves the country",
                               "platform_profit_share_of_fares": "Platform profit (% of fares)"}).round(2), width="stretch", hide_index=True)
st.caption("The cost of intermediation is not public. It decides whether a given cap is compatible with continued service.")
footer()

import plotly.graph_objects as go
import streamlit as st

from sti_lib import CATEGORICAL, MUTED, base_layout, footer, out, show, verdict_chip

st.title("Before and after institutional changes")
st.markdown(
    "If ministerial rank brings budget, the budget share of the lead body, or public R&D funding relative to public "
    "spending, should rise after an upgrade and fall after a downgrade. Both comparisons were specified before they "
    "were computed. Each compares up to three years before with up to three years after a change, leaving out the "
    "transition year. Events are few and coincide with other things (a new government, fiscal adjustment, the "
    "pandemic), so a change in either direction is not evidence of a causal effect by itself.")

e52 = out("p52_events.csv")
st.subheader("Budget share of the lead STI body (P52)")
st.markdown(f"Verdict under the pre-specified rule: {verdict_chip(e52['verdict_P52'].iloc[0])}.",
            unsafe_allow_html=True)
fig = go.Figure()
fig.add_trace(go.Bar(y=e52["event"], x=2 * e52["noise"], base=-e52["noise"], orientation="h", name="Noise band (±σ)",
                     marker_color="#e1e0d9", hoverinfo="skip"))
fig.add_trace(go.Scatter(y=e52["event"], x=e52["delta_signed"], mode="markers", name="Change in the predicted direction",
                         marker=dict(size=11, color=CATEGORICAL[0], line=dict(color="white", width=1.5)),
                         hovertemplate="%{y}<br>%{x:+.3f} log points<extra></extra>"))
fig.add_vline(x=0, line=dict(color=MUTED, width=1))
base_layout(fig, xtitle="Change in log share, signed so that the predicted direction is positive", height=320)
fig.update_yaxes(type="category", autorange="reversed", gridcolor="rgba(0,0,0,0)")
show(fig, e52[["event", "measure", "pre_years", "post_years", "pre_mean", "post_mean", "delta_signed", "noise",
               "noise_rule", "pre_slope", "classification"]].round(3), caption=(
    "Argentina: share of the ministry (or secretariat) and its funding agency in the Función Ciencia y Técnica. "
    "Colombia: share of Colciencias / Minciencias in the PGN. An event counts as moving as predicted when the signed "
    "change exceeds the noise band, the standard deviation of the measure's year-to-year changes outside the event "
    "windows (for Colombia, whose points are not consecutive, of its pre-event levels). Colombia's share was already "
    "falling before 2020 (pre-event slope in the table)."), key="p52")

e53 = out("p53_events.csv")
p53 = out("p53_pooled.csv")
m = p53[p53["sample"] == "main"].iloc[0]
st.subheader("Government-financed R&D relative to public spending (P53)")
st.markdown(
    f"Verdict under the pre-specified rule: {verdict_chip(m['verdict_P53'])}. The pooled change, signed so that the "
    f"predicted direction is positive and measured against the median of {int(m['n_controls'])} countries without "
    f"institutional change, is {m['pooled']:+.3f} log points. The 90th percentile of the placebo distribution is "
    f"{m['placebo_q90']:.3f}, so effects below about {m['mde']:.2f} log points (roughly {100 * m['mde']:.0f}%) could "
    "not be told apart from the variation among control countries.", unsafe_allow_html=True)
d = e53[e53["sample"] == "main"]
fig = go.Figure(go.Bar(y=d["event"], x=d["did"], orientation="h",
                       marker_color=[CATEGORICAL[0] if s > 0 else CATEGORICAL[1] for s in d["sign"]],
                       hovertemplate="%{y}<br>%{x:+.3f} log points relative to controls<extra></extra>",
                       showlegend=False))
fig.add_trace(go.Bar(x=[None], y=[None], name="Upgrade to a ministry", marker_color=CATEGORICAL[0], orientation="h"))
fig.add_trace(go.Bar(x=[None], y=[None], name="Downgrade", marker_color=CATEGORICAL[1], orientation="h"))
fig.add_vline(x=0, line=dict(color=MUTED, width=1))
base_layout(fig, xtitle="Difference-in-differences, log points (treated change minus median control change)",
            height=320)
fig.update_yaxes(type="category", autorange="reversed", gridcolor="rgba(0,0,0,0)")
show(fig, e53[["sample", "event", "pre", "post", "treated_change", "control_median_change", "did",
               "placebo_share_below", "pre_slope"]].round(3), caption=(
    "Unsigned differences: an upgrade predicts a positive value, a downgrade a negative one. Chile's and Colombia's "
    "post-event years include 2020–2021, when public spending rose with the pandemic; the control median nets out "
    "the common part of that rise. Controls: Canada, Costa Rica, El Salvador, the United States, Mexico, Panama, "
    "Paraguay, Portugal and Uruguay. The robustness sample adds Guatemala, whose R&D system is very small; there the "
    f"verdict is {p53[p53['sample'] != 'main']['verdict_P53'].iloc[0]}."), key="p53")
footer()

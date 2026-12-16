import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from rh_lib import BLUE, INK, MUTED, OUTCOMES, ORANGE, base_layout, ci, footer, interval_trace, num, out, show

st.title("Effects of platform entry in Mexican cities")
st.markdown(
    "Labour-market outcomes in cities with the platform are compared with their expected path without it, estimated from cities and quarters not yet entered. The identifying "
    "assumption is that, without entry, outcomes in entered cities would have moved in parallel with the others. The sample has 32 cities, 24 of them entered, for 2010–2019.")
e, v, r = out("estimates").set_index("outcome"), out("event_study"), out("robustness")
k = st.selectbox("Outcome", list(OUTCOMES), format_func=lambda o: f"{OUTCOMES[o][0]} ({e.loc[o, 'role']})")
name, unit, d = OUTCOMES[k]
x = e.loc[k]
pre = ("It passes the pre-specified test: the coefficients for the two years before entry include zero." if x["pretrend_ok"] else
       "It fails the pre-specified test: at least one coefficient for the two years before entry excludes zero, so the estimate should not be read as an effect of the platform.")
lead = v[(v["outcome"] == k) & (v["to"] < 0)]
if x["pretrend_ok"] and ((lead["lo"] > 0) | (lead["hi"] < 0)).any():
    pre += " Measured against more than three years before entry, as in the chart, at least one earlier year differs from zero, which weakens the comparison."
p = f" The randomisation p-value is {x['ri_p']:.3f}." if np.isfinite(x["ri_p"]) else ""
st.markdown(f"{name}: the mean effect over the first twelve full quarters is {num(x['est'], d)} ({unit}; 90% interval {ci(x, d)}), from a base of {num(x['base'], d)}. "
            f"The smallest effect the design could detect is {num(x['mde'], d)}.{p} {pre}")
z = v[v["outcome"] == k].reset_index(drop=True)
pos = np.array([-3, -2, -1, 1, 2, 3])
fig = go.Figure()
for m, n, c, s in ((pos < 0, "Before entry", MUTED, "circle"), (pos > 0, "After entry", BLUE, "square")):
    fig.add_trace(interval_trace(pos[m], z["est"][m], z["lo"][m], z["hi"][m], n, c, s))
fig.add_vline(x=0, line=dict(color=MUTED, dash="dot", width=1))
base_layout(fig, xtitle="year relative to entry", ytitle=unit, height=420)
fig.update_xaxes(tickvals=pos)
show(fig, z[["from", "to", "est", "lo", "hi"]].round(3).rename(columns={"from": "From quarter", "to": "To quarter", "est": "Estimate", "lo": "Low", "hi": "High"}), key="ev",
     caption="Bars are 90% intervals from a bootstrap over cities. Years before entry are measured against more than three years before; years after entry against the path estimated "
             "from quarters without the platform. The two sets have different reference periods.")

a = out("series")
if k in a.columns:
    st.subheader("Means by group of cities")
    fig = go.Figure()
    for (g, t), c, ds in zip(a.groupby("group"), (BLUE, ORANGE), ("solid", "dash")):
        fig.add_trace(go.Scatter(x=t["year"] + (t["q"] - 1) / 4, y=t[k].rolling(4).mean(), mode="lines", name=g.capitalize(), line=dict(color=c, width=2, dash=ds)))
    fig.add_vrect(x0=2013.75, x1=2019.25, fillcolor=MUTED, opacity=0.1, line_width=0)
    base_layout(fig, ytitle=unit, height=380)
    show(fig, a[["group", "year", "q", k]].round(3), key="ser", caption="Unweighted means of 24 and 8 cities, average of the last four available quarters, 2005 to 2026 (the second quarter of "
         "2020 was not collected). The shaded band is the period in which the 24 cities were entered. Several cities of the second group were entered from December 2019 on.")

q = r[r["outcome"] == k]
if len(q):
    st.subheader("Robustness")
    fig = go.Figure(interval_trace(q["spec"], q["est"], q["lo"], q["hi"], name, BLUE, horizontal=True))
    base_layout(fig, xtitle=unit, height=380, legend=False)
    fig.update_yaxes(autorange="reversed", type="category")
    fig.update_xaxes(zeroline=True, zerolinecolor=INK, zerolinewidth=1)
    show(fig, q.round(3), key="rob", caption="The last row moves entry twelve quarters earlier and removes the observations after true entry; an effect there would be spurious.")
s = out("search_robustness")
s = s[s["outcome"] == k]
if len(s):
    st.subheader("Checks with internet searches (added after the main estimates)")
    lab = {"1a": "Launch dates from searches, all cities", "1b": "Launch dates from searches, launches from 2016",
           "3a": "Without quarters from the arrival of delivery", "3b": "Ending 2016Q2, before delivery"}
    s = pd.concat([pd.DataFrame([{"label": "Main specification", "est": x["est"], "lo": x["lo"], "hi": x["hi"], "pretrend_ok": x["pretrend_ok"]}]),
                   s.assign(label=s["spec"].str[:2].map(lab))[["label", "est", "lo", "hi", "pretrend_ok", "treated_obs"]]], ignore_index=True)
    fig = go.Figure(interval_trace(s["label"], s["est"], s["lo"], s["hi"], name, BLUE, horizontal=True))
    base_layout(fig, xtitle=unit, height=320, legend=False)
    fig.update_yaxes(autorange="reversed", type="category")
    fig.update_xaxes(zeroline=True, zerolinecolor=INK, zerolinewidth=1)
    show(fig, s.round(3).rename(columns={"label": "Specification", "est": "Estimate", "lo": "Low", "hi": "High", "pretrend_ok": "Passes the pre-trend test",
                                         "treated_obs": "City-quarters after entry"}), key="srch",
         caption="Launch dates are the month of the largest rise in searches for the platform in the state (Google Trends). Delivery begins with the first month of sustained searches for it.")
    failed = s.loc[~s["pretrend_ok"].astype(bool), "label"].tolist()
    if failed:
        st.markdown("These specifications fail the pre-trend test and should not be read as effects of the platform: " + "; ".join(failed) + ".")
    c = out("search_same_cells")
    c = c[(c["outcome"] == k) & (c["check"] == "3b") & (c["city_quarters"] == "kept")].iloc[0]
    st.markdown(f"The sample that ends in 2016Q2 has {int(c['n'])} city-quarters after entry, with {num(c['mean_event_quarter'], 1)} quarters of service on average. "
                f"The main specification gives {num(c['est'], d)} ({ci(c, d)}) for the same city-quarters.")
if k in ("formal", "driver", "emp"):
    h = out("formal_diagnostics")
    h = h[h["outcome"] == k]
    note = " The specification with city trends fails its own pre-trend test." if k in ("driver", "emp") else ""
    st.markdown("Added after the main estimates: " + "; ".join(f"{s['spec']}, {num(s['est'], d)} ({ci(s, d)})" for _, s in h.iterrows()) + "." + note)
if k == "driver_lnw":
    st.subheader("Earnings under different assumptions (added after the main estimates)")
    w = out("earnings")
    w = w[w["outcome"].str.startswith("driver_ln") & ~w["outcome"].str.endswith("_sd")]
    lab = {"driver_lnw": "Hourly, all drivers", "driver_lnw_lt12": "Hourly, less than 12 years of schooling", "driver_lninc": "Monthly, all drivers",
           "driver_lnw, extra non-reporters all from the bottom": "Hourly, extra non-reporters all low earners",
           "driver_lnw, extra non-reporters all from the top": "Hourly, extra non-reporters all high earners"}
    fig = go.Figure(interval_trace(w["outcome"].map(lab), w["est"], w["lo"], w["hi"], name, BLUE, horizontal=True))
    base_layout(fig, xtitle="log points", height=300, legend=False)
    fig.update_yaxes(autorange="reversed", type="category")
    fig.update_xaxes(zeroline=True, zerolinecolor=INK, zerolinewidth=1)
    show(fig, key="earn", caption="The share of drivers who report earnings fell after entry. The last two rows are the extreme cases.")
footer()

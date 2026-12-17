import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from rh_lib import BLUE, INK, OUT, OUTCOMES, ORANGE, base_layout, ci, coords, entries, footer, geojson, interval_trace, map_layout, num, out, show

st.title("Maps and checks of space")
geo = geojson(str(OUT.parent / "enoe" / "states" / "states.geojson"))

st.subheader("Arrival of the platform and searches for it")
months = sorted(m for m in out("searches")["month"].unique() if m <= "2019-12")
quarters = sorted({f"{m[:4]} Q{(int(m[5:7]) - 1) // 3 + 1}" for m in months})
c1, c2 = st.columns([3, 2])
q = c1.select_slider("Quarter", quarters, value="2016 Q4")
kind = c2.radio("Searches for", ["rides", "delivery"], format_func={"rides": "The ride service", "delivery": "Its delivery service"}.get, horizontal=True)
end = f"{q[:4]}-{int(q[-1]) * 3:02d}"
s = out("searches").assign(quarter=lambda d: d["month"].str[:4] + " Q" + ((d["month"].str[5:7].astype(int) - 1) // 3 + 1).astype(str))
v = s[s["quarter"] == q].groupby(["state", "state_name"], as_index=False)[[kind, "delivery_coarse"]].mean()
top = float(s[s["month"] <= "2019-12"].groupby(["state", "quarter"])[kind].mean().quantile(0.99))
e = coords().merge(entries()[["cd_a", "entry", "exit", "reentry"]], on="cd_a")


def status(r):
    """Status at the end of the quarter shown."""
    if not isinstance(r["entry"], str) or r["entry"][:7] > end:
        return "Not served"
    if isinstance(r["exit"], str) and r["exit"][:7] <= end and not (isinstance(r["reentry"], str) and r["reentry"][:7] <= end):
        return "Suspended"
    return "Served"


e["status"] = e.apply(status, axis=1)
fig = go.Figure(go.Choroplethmap(geojson=geo, locations=v["state"].map("{:02d}".format), z=v[kind], featureidkey="id", zmin=0, zmax=top, colorscale=[[0, "#f5f4ef"], [1, "#8fbcf0"]],
                                 marker_line_color="#ffffff", marker_line_width=0.6, colorbar=dict(thickness=10, len=0.6, title="Searches"), customdata=v[["state_name"]],
                                 hovertemplate="%{customdata[0]}: %{z:.0f}<extra></extra>"))
for lab, col in (("Served", "#0d366b"), ("Suspended", ORANGE), ("Not served", "#898781")):
    x = e[e["status"] == lab]
    if len(x):
        fig.add_trace(go.Scattermap(lat=x["lat"], lon=x["lon"], mode="markers", name=f"{lab} ({len(x)})", marker=dict(size=11 if lab == "Served" else 9, color=col),
                                    text=x["city"], hovertemplate="%{text}<extra></extra>"))
map_layout(fig, 23.8, -102.3, 3.9, 480)
show(fig, v.merge(e.groupby("ent")["city"].apply(", ".join).rename("cities"), left_on="state", right_index=True, how="left")[["state_name", kind, "cities"]].round(1), key="arr",
     caption="The 39 survey cities with a known record, at the end of the quarter, over searches by state (share of all searches; 100 is Mexico City in July 2016). "
             "In seven states the delivery series is too coarse to show low levels.")

st.subheader("Change after entry, by city")
m = out("map_cities")
k = st.selectbox("Outcome", ["driver", "driver_ed12", "driver_lnw", "emp", "emp_women", "formal"], format_func=lambda o: f"{OUTCOMES[o][0]} ({OUTCOMES[o][1]})")
d = OUTCOMES[k][2]
x = m[m["entered_by_2019"]].assign(v=lambda t: t[f"effect_{k}"], noise=lambda t: 1.645 * t[f"noise_{k}"])
x["reading"] = np.where(x["v"].abs() <= x["noise"], "within noise", np.where(x["v"] > 0, "rise", "fall"))
base = [f["id"] for f in geo["features"]]
fig = go.Figure(go.Choroplethmap(geojson=geo, locations=base, z=[0] * len(base), featureidkey="id", colorscale=[[0, "#f1f0eb"], [1, "#f1f0eb"]], showscale=False, marker_line_color="#ffffff",
                                 marker_line_width=0.6, hoverinfo="skip"))
scale = x["v"].abs().max()
for lab, col in (("rise", BLUE), ("fall", ORANGE), ("within noise", "#b5b3ab")):
    y = x[x["reading"] == lab]
    if len(y):
        fig.add_trace(go.Scattermap(lat=y["lat"], lon=y["lon"], mode="markers", name=f"{lab.capitalize()} ({len(y)})", marker=dict(size=8 + 20 * y["v"].abs() / scale, color=col, opacity=0.85),
                                    text=[f"{c}: {num(a, d)}" for c, a in zip(y["city"], y["v"])], hovertemplate="%{text}<extra></extra>"))
map_layout(fig, 23.8, -102.3, 3.9, 480)
show(fig, x[["city", "v", "noise", "reading"]].round(3).rename(columns={"v": "change", "noise": "noise (90%)"}), key="eff",
     caption="Mean of the first twelve full quarters. Noise is the 90% range of the same average in comparison cities, at the dates of the cities entered. The estimate of one city is imprecise, "
             "and the map should not be read as a ranking.")
if k == "formal":
    st.markdown("Formal employment was already growing faster in the cities entered, so these changes should not be read as effects of the platform.")

st.subheader("Checks of space")
sp = out("space_checks")
sp = sp[sp["outcome"] == k]
r0 = out("estimates").set_index("outcome").loc[k]
lab = {"a": "Without comparison cities within 100 km of a served one", "b": "Without northern cities", "c": "Without comparison cities in Guerrero, Oaxaca and Chiapas", "d": "Groups of nearby cities resampled"}
y = pd.concat([pd.DataFrame([{"label": "Main specification", "est": r0["est"], "lo": r0["lo"], "hi": r0["hi"], "entered": 24, "comparison": 8}]),
               sp.assign(label=sp["check"].str[0].map(lab))[["label", "est", "lo", "hi", "entered", "comparison"]]], ignore_index=True)
fig = go.Figure(interval_trace(y["label"], y["est"], y["lo"], y["hi"], OUTCOMES[k][0], BLUE, horizontal=True))
base_layout(fig, xtitle=OUTCOMES[k][1], height=300, legend=False)
fig.update_yaxes(autorange="reversed", type="category")
fig.update_xaxes(zeroline=True, zerolinecolor=INK, zerolinewidth=1)
show(fig, y.round(3), key="space", caption="90% intervals. The checks were specified after the main estimates had been seen.")

st.subheader("How large a departure from parallel trends would change the result")
b = out("trend_bounds")
b = b[b["outcome"] == k]
z = float(b["smallest_M_with_zero"].iloc[0])
fig = go.Figure(interval_trace(b["M"], b["est"], b["lo"], b["hi"], OUTCOMES[k][0], BLUE))
base_layout(fig, xtitle="change allowed per year after entry, as a multiple of the largest yearly change before entry", ytitle=OUTCOMES[k][1], height=340, legend=False)
fig.update_yaxes(zeroline=True, zerolinecolor=INK, zerolinewidth=1)
show(fig, b.round(3), key="trend", caption="Effect measured from the year before entry; 90% intervals of the bounds. Simplified version of Rambachan and Roth (2023).")
if z == 0:
    st.markdown("The interval includes zero without any departure from parallel trends.")
else:
    st.markdown(f"The interval includes zero once the gap between cities may change, each year after entry, by {num(z)} times its largest yearly change before entry "
                f"({num(b['largest_change_before'].iloc[0], d)}). With a multiple of 1 the interval is {ci(b[b['M'] == 1].iloc[0], d)}.")
footer()

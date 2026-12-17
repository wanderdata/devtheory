import numpy as np
import plotly.graph_objects as go
import streamlit as st

from rh_lib import BLUE, ORANGE, TAXIS, base_layout, ci, credit, geojson, interval_trace, map_layout, num, show, taxis

st.title("App taxis in Mexico City")
t = taxis("totals").set_index("measure")["est"]
p = taxis("propositions").set_index("proposition")
g = taxis("groups")
st.markdown(
    "INEGI's travel survey of 2017 recorded the trips of residents of the Valley of Mexico on one weekday and one Saturday, and separated taxis requested through an internet application from street and rank taxis. "
    "It does not name the company. The survey describes use after more than three years of service; it does not measure an effect of the platform.")
a, s = t["App trips on a weekday, thousands"], t["Street and rank taxi trips on a weekday, thousands"]
st.markdown(
    f"On a weekday, residents made {a:,.0f} thousand trips by app taxi and {s:,.0f} thousand by other taxis. App taxis had {num(t['App share of taxi trips, weekday, %'], 0)}% of taxi trips on a weekday and, over both "
    f"days, {num(t['App share of spending on taxi trips, %'], 0)}% of spending on them. For trips of the same length, duration, hour and district of origin, an app trip cost "
    f"{100 * (np.exp(p.loc['P64', 'est']) - 1):.0f}% more ({100 * (np.exp(p.loc['P64', 'lo']) - 1):.0f}% to {100 * (np.exp(p.loc['P64', 'hi']) - 1):.0f}%).")

st.subheader("Map by district of origin")
d = taxis("districts")
OPT = {"app_share_of_taxi": ("App share of taxi trips, %", "share_shown"), "taxi_per_100": ("Taxi trips of any kind per 100 trips", "taxi_shown"), "app_per_100": ("App trips per 100 trips", "app_shown"),
       "penalty": ("Slowness of public transport, standard deviations", None)}
c = st.radio("Measure", list(OPT), format_func=lambda k: OPT[k][0], horizontal=True)
geo = geojson(str(TAXIS / "districts.geojson"))
names = {f["id"]: f["properties"]["name"] for f in geo["features"]}
d = d[d["district"].isin(names)].assign(name=lambda x: x["district"].map(names))
shown = d[c].notna() if OPT[c][1] is None else d[OPT[c][1]].astype(bool)
fig = go.Figure(go.Choroplethmap(geojson=geo, locations=d["district"], z=[0] * len(d), featureidkey="id", colorscale=[[0, "#dddbd4"], [1, "#dddbd4"]], showscale=False, marker_line_color="#ffffff",
                                 marker_line_width=0.4, text=d["name"], hovertemplate="%{text}: too few trips for an estimate<extra></extra>"))
x = d[shown]
lo = float(x[c].quantile(0.02)) if c == "penalty" else 0.0
fig.add_trace(go.Choroplethmap(geojson=geo, locations=x["district"], z=x[c], featureidkey="id", zmin=lo, zmax=float(x[c].quantile(0.98)),
                               colorscale=[[0, "#e6f0fd"], [0.35, "#6da7ec"], [0.65, "#2a78d6"], [1, "#0d366b"]], marker_line_color="#ffffff", marker_line_width=0.4, colorbar=dict(thickness=10, len=0.6),
                               text=x["name"], hovertemplate="%{text}: %{z:.1f}<extra></extra>"))
map_layout(fig, 19.5, -99.05, 8.6, 560)
show(fig, x[["district", "name", "trips", "app_n", c]].sort_values(c, ascending=False).round(2), key="dist",
     caption=f"{int(shown.sum())} of {len(d)} districts are coloured. The others, in grey, have a coefficient of variation above 30%. Slowness compares the duration of public-transport trips of the same length, "
             "hour and purpose. The airport and seven districts on the edge of the area have no polygon.")

st.subheader("Who uses them")
BY = {"strat": "Socioeconomic level", "schooling": "Schooling", "sex": "Sex", "ages": "Age", "cars": "Car in the household", "hours": "Hour of departure", "aim": "Purpose", "place": "State of residence"}
ORDER = {"strat": ["Low", "Lower middle", "Upper middle", "High"], "schooling": ["Lower secondary or less", "Upper secondary or technical", "Higher"],
         "ages": ["6 to 17", "18 to 29", "30 to 44", "45 to 59", "60 and over"], "hours": ["5 to 8", "9 to 12", "13 to 16", "17 to 19", "20 and 21", "Night, 22 to 4"]}
b = st.selectbox("By", list(BY), format_func=BY.get)
y = g[(g["by"] == b) & (g["group"] != "Unknown") & (g["trips"] >= 4000)]
y = y.set_index("group").loc[[o for o in ORDER.get(b, y["group"]) if o in set(y["group"])]].reset_index()
fig = go.Figure()
for col, se, lab, color, mk in (("app_per_100", "app_se", "App taxi", BLUE, "circle"), ("street_per_100", "street_se", "Street or rank taxi", ORANGE, "square")):
    fig.add_trace(interval_trace(y["group"], y[col], y[col] - 1.645 * y[se], y[col] + 1.645 * y[se], lab, color, mk))
base_layout(fig, ytitle="trips per 100 trips", height=380)
fig.update_xaxes(type="category")
fig.update_yaxes(rangemode="tozero")
show(fig, y[["group", "trips", "app_n", "app_per_100", "street_per_100", "app_share_of_taxi"]].round(2), key="who", caption="Weekday and Saturday trips, 90% intervals for the survey's design.")
r = taxis("grid").set_index(["level_class", "penalty_class"])["app_per_100"]
st.markdown(
    f"For people alike in sex, age, car ownership, purpose, hour and distance to the centre, app use is {num(p.loc['P61', 'est'])} trips per 100 higher in the high than in the low socioeconomic level ({ci(p.loc['P61'])}). "
    f"It is also higher where public transport is slower, by {num(p.loc['P62', 'est'])} trips per 100 for one standard deviation ({ci(p.loc['P62'])}). Most of that use is in better-off districts: where public transport is "
    f"slowest, there are {num(r[(3, 3)], 1)} app trips per 100 from the best-off third of districts and {num(r[(1, 3)], 1)} from the worst-off third.")
st.markdown("Paper, plan and code: [wanderdata/devtheory](https://github.com/wanderdata/devtheory/tree/main/papers/WP12_app_taxis_mexico_city).")
credit("Source: INEGI, Encuesta Origen-Destino en Hogares de la Zona Metropolitana del Valle de México 2017, microdata processed by the author; district polygons from a public repository, checked against the survey's catalogue. "
       "Method: analysis plan of 2026-12-17, in the same repository.")

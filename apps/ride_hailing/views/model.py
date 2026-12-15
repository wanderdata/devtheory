import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from rh_lib import BLUE, INK, ORANGE, base_layout, footer, num, out, show

st.title("Development variables by shock")
st.markdown(
    "The model is a small open economy in which people choose between formal jobs, informal services, taxi driving, platform driving and not "
    "working. Three shocks with the same number of jobs are compared: a foreign ride-hailing platform, the same platform with a domestic owner, "
    "and a foreign plant that sells tradables and pays the market wage. All results below were solved in advance for the options offered.")
g = out("model_grid")
c1, c2, c3, c4 = st.columns(4)
eco = c1.selectbox("Economy", list(g["economy"].unique()), help="Only Mexico is measured. The other three are illustrative employment structures.")
size = c2.select_slider("Jobs, % of population 15+", sorted(g["jobs_share"].unique()), value=0.003, format_func=lambda v: f"{100 * v:.1f}")
sig = c3.select_slider("Substitution, taxi and platform", sorted(g["sigma"].dropna().unique()), value=2.5)
elas = sorted(g["eps"].dropna().unique())
eps = c4.select_slider("Demand elasticity of rides", elas, value=elas[0], format_func=lambda v: f"{v:.2f}",
                       help="1.1 comes from experiments with riders in Mexico; the higher value matches the change in drivers seen in the survey.")
x = g[(g["economy"] == eco) & (g["jobs_share"] == size)]
p = x[(x["sigma"] == sig) & (x["eps"] == eps)]
own = p["foreign"].astype(str)
rows = {"Foreign platform": p[own == "True"].iloc[0], "Domestic platform": p[own == "False"].iloc[0],
        "Foreign tradable plant": x[x["foreign"].astype(str) == "plant"].iloc[0]}
STY = {"Foreign platform": (BLUE, "circle-open"), "Domestic platform": (ORANGE, "square"), "Foreign tradable plant": (INK, "diamond")}

f = rows["Foreign platform"]
st.markdown(
    f"With these settings one full-time platform job raises welfare by the equivalent of {num(f['welfare_per_job'])} annual formal wages. Riders gain "
    f"{num(f['inc_rides'])}, licence holders lose {num(-f['inc_licence_holders'])}, the treasury gains {num(f['inc_treasury'])}, and "
    f"{num(f['leaves_country_per_job'])} leaves the country. The same number of jobs in a foreign tradable plant raises welfare by the equivalent of "
    f"{num(rows['Foreign tradable plant']['welfare_per_job'])}, before any learning.")

st.subheader("Who gains: welfare per job")
LAB = [("rides", "Riders"), ("wages", "Wages, profits and services prices"), ("licence_holders", "Taxi licence holders"), ("treasury", "Treasury"),
       ("domestic_fee_income", "Domestic owner's profit"), ("total", "Total")]


def val(r, k):
    return r["inc_earnings"] + r["inc_services_prices"] + r["inc_formal_profits"] if k == "wages" else r[f"inc_{k}"]


fig = go.Figure()
for n, r in rows.items():
    fig.add_trace(go.Scatter(x=[val(r, k) for k, _ in LAB], y=[t for _, t in LAB], mode="markers", name=n,
                             marker=dict(size=17 if "open" in STY[n][1] else 10, color=STY[n][0], symbol=STY[n][1], line=dict(width=2.5 if "open" in STY[n][1] else 0)), hovertemplate="%{y}: %{x:.2f}<extra>" + n + "</extra>"))
base_layout(fig, xtitle="annual formal wages per full-time job", height=400)
fig.update_xaxes(zeroline=True, zerolinecolor=INK, zerolinewidth=1)
fig.update_yaxes(autorange="reversed", type="category")
show(fig, pd.DataFrame({"Group": [t for _, t in LAB], **{n: [round(val(r, k), 3) for k, _ in LAB] for n, r in rows.items()}}), key="inc",
     caption="A formal wage is annual take-home pay plus the benefits workers value, about 103,000 pesos of 2012-13. Wages, profits and services prices are combined because a lower "
             "price of services is a gain for buyers and a loss for sellers. Fares are untaxed, as before 2020.")

st.subheader("Where the workers come from and go: change in persons per 1,000 jobs")
EMP = [("formal_per_1000", "Formal employment"), ("tradable_per_1000", "of which tradables"), ("informal_services_per_1000", "Informal services"),
       ("taxi_per_1000", "Taxi drivers"), ("nonemployed_per_1000", "Not employed")]
fig = go.Figure()
for n, r in rows.items():
    fig.add_trace(go.Bar(y=[t for _, t in EMP], x=[r[k] for k, _ in EMP], name=n, orientation="h", marker_color=STY[n][0],
                         hovertemplate="%{y}: %{x:.0f}<extra>" + n + "</extra>"))
base_layout(fig, xtitle="persons per 1,000 full-time jobs", height=430)
fig.update_xaxes(zeroline=True, zerolinecolor=INK, zerolinewidth=1)
fig.update_yaxes(autorange="reversed", type="category")
show(fig, pd.DataFrame({"Group": [t for _, t in EMP], **{n: [round(r[k]) for k, _ in EMP] for n, r in rows.items()}}), key="emp",
     caption="Changes after prices and wages adjust. Formal employment includes the plant's own workers. Platform drivers are not shown: they are 1,000 by "
             "construction in the two platform columns.")

st.subheader("Full list of variables")
VAR = [("welfare_per_job", "Welfare per job (equivalent income, formal wages)", 2), ("real_gni_per_job", "Real national income per job (formal wages)", 2), ("employment_per_1000", "Employed persons per 1,000 jobs", 0),
       ("informality_rate_pp", "Informal share of employment (points)", 2), ("formal_wage_real_pct", "Real formal wage (%)", 2),
       ("informal_earnings_real_pct", "Real earnings in informal services (%)", 2), ("taxi_earnings_nominal_pct", "Nominal earnings of taxi drivers (%)", 1),
       ("taxi_fare_pct", "Taxi fare (%)", 1), ("services_price_pct", "Price of other services relative to tradables (%)", 2),
       ("treasury_per_job", "Public revenue per job (formal wages)", 2), ("leaves_country_per_job", "Leaves the country per job (formal wages)", 2),
       ("vehicle_imports_per_job", "Additional vehicle costs per job (formal wages)", 2), ("gdp_less_gni_per_job", "Change in GDP less GNI per job (formal wages)", 2),
       ("tradable_per_1000", "Formal tradable employment per 1,000 jobs", 0), ("formal_productivity_20y_pct", "Formal productivity after 20 years (%)", 2)]
st.dataframe(pd.DataFrame({"Variable": [t for _, t, _ in VAR], **{n: [num(float(r[k]), d) for k, _, d in VAR] for n, r in rows.items()}}), width="stretch",
             hide_index=True)
st.caption("The rise in tradable employment under the platform reflects balanced trade: commissions and vehicles have to be paid for with tradables. "
           "Platform driving itself is assumed to generate no learning, and the supplier links of the plant are left out.")
footer()

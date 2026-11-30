import numpy as np
import plotly.graph_objects as go
import streamlit as st

from sti_lib import MODEL_COLOR, MODEL_LABEL, MODELS, base_layout, footer, model_legend_traces, out, proc, show, \
    verdict_chip

st.title("Public R&D funding by governance type")
st.markdown(
    "This page uses total government-financed R&D, a wider measure than the budget of the lead STI body: it covers all "
    "public funding of R&D, including research councils, sectoral institutes and public universities' research. It is "
    "available for more countries and years than the body budgets, from RICYT's comparative indicators for "
    "2013–2022, and is expressed as a share of general-government total expenditure (IMF WEO).")

rd = proc("rd_panel.csv").dropna(subset=["gov_rd_exp"])
rd = rd[rd["iso3"] != "VEN"]
st.subheader("Time series by country")
opts = sorted(rd["name"].unique())
default = [n for n in ["Argentina", "Brazil", "Chile", "Colombia", "Mexico", "Uruguay", "Spain", "United States"]
           if n in opts]
sel = st.multiselect("Countries", opts, default=default)
fig = go.Figure()
for name in sel:
    x = rd[rd["name"] == name].sort_values("year")
    fig.add_trace(go.Scatter(x=x["year"], y=x["gov_rd_exp"], mode="lines", name=name, line=dict(color="#898781",
                                                                                                    width=1.5),
                             hovertemplate=name + " %{x}: %{y:.2f}%<extra></extra>", showlegend=False))
    fig.add_trace(go.Scatter(x=x["year"], y=x["gov_rd_exp"], mode="markers", showlegend=False,
                             marker=dict(size=8, color=[MODEL_COLOR[m] for m in x["model"]],
                                         line=dict(color="white", width=1)),
                             customdata=x["model"].map(MODEL_LABEL),
                             hovertemplate=name + " %{x}: %{y:.2f}%<br>%{customdata}<extra></extra>"))
    last = x.iloc[-1]
    fig.add_annotation(x=last["year"], y=last["gov_rd_exp"], text=name, showarrow=False, xanchor="left", xshift=6,
                       font=dict(size=11, color="#52514e"))
model_legend_traces(fig)
base_layout(fig, ytitle="% of general-government expenditure", height=480)
fig.update_xaxes(range=[2012.5, 2024.5], dtick=1)
show(fig, rd[rd["name"].isin(sel)][["name", "year", "model", "gerd_gdp", "gov_share", "gov_rd_gdp",
                                    "weo_govexp_gdp", "gov_rd_exp", "flag"]].round(3),
     caption="Marker colour: form of the lead STI body in that year. Flags mark values noted in the transcription "
             "(D-075); Costa Rica's financing series breaks in 2020, when business R&D entered the survey.",
     key="ts")

st.subheader("Across countries, conditional on income (P54)")
r = out("p54_regression.csv")
c = r[(r["sample"] == "main") & (r["term"] == "centre_of_government")].iloc[0]
cm = out("p54_country_means.csv")
cm = cm[cm["sample"] == "main"]
loo = out("p54_leave_one_out.csv")
st.markdown(
    f"Verdict under the pre-specified rule: {verdict_chip(c['verdict_P54'])}. In a regression of country means "
    f"(2013–2022) on governance type and log GDP per head, the coefficient for a council or office at the centre of "
    f"government, relative to a dedicated ministry, is {c['coef']:+.2f} log points (90% interval {c['ci90_low']:+.2f} "
    f"to {c['ci90_high']:+.2f}; {int(c['n'])} countries). Dropping one country at a time moves it between "
    f"{loo['coef'].min():+.2f} and {loo['coef'].max():+.2f} (a diagnostic added after the result). This is an "
    "association across fifteen countries. Countries with small public research systems may choose councils, and "
    "the within-country evidence on the previous page shows no budget gain when a council or agency became a "
    "ministry.", unsafe_allow_html=True)
fig = go.Figure()
for mdl in MODELS:
    x = cm[cm["model"] == mdl]
    fig.add_trace(go.Scatter(x=x["gdp_pc"], y=x["gov_rd_exp"], mode="markers+text", name=MODEL_LABEL[mdl],
                             text=x["iso3"], textposition="top center", textfont=dict(size=10, color="#52514e"),
                             marker=dict(size=11, color=MODEL_COLOR[mdl], line=dict(color="white", width=1.5)),
                             customdata=x["name"],
                             hovertemplate="%{customdata}<br>GDP per head %{x:,.0f}<br>%{y:.2f}% of expenditure"
                                           "<extra></extra>"))
base_layout(fig, xtitle="GDP per head, 2021 PPP dollars (PWT 11.0, mean 2013–2022)",
            ytitle="Government-financed R&D, % of expenditure (mean)", height=460)
fig.update_xaxes(type="log", tickvals=[10000, 20000, 40000, 70000], ticktext=["10k", "20k", "40k", "70k"])
fig.update_yaxes(type="log", tickvals=[0.1, 0.2, 0.5, 1, 2], ticktext=["0.1", "0.2", "0.5", "1", "2"])
show(fig, cm[["name", "model", "n_years", "gov_rd_exp", "gov_rd_gdp", "gdp_pc"]].round(3),
     caption="Both axes logarithmic. Classification: the status held in most years of 2013–2022 (Spain, five years "
             "each, takes its latest status). Main sample: mean GERD of at least 0.10% of GDP; Venezuela and Cuba "
             "excluded.", key="p54")
st.dataframe(r.round(3), width="stretch", hide_index=True)
footer()

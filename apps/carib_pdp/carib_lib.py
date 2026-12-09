"""Loaders and chart helpers for the Caribbean PDP inventory app.

The app only displays tables written by empirics/code/carib_pdp/04_app_tables.py (run_all.py); it
computes nothing beyond shares for display.
"""
import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from apps.common.theme import (C_CONTEXT, C_HIGHLIGHT, CATEGORICAL, MUTED, base_layout, credit, show)  # noqa: E402,F401

APP = ROOT / "empirics" / "output" / "carib_pdp" / "app"
REPO = "https://github.com/wanderdata/CaribbeanPDP"

FUNDERS = ["Domestic public budget", "Regional body", "Development bank or donor", "Private or not found"]
FUNDER_COLOURS = dict(zip(FUNDERS, CATEGORICAL[:3] + [C_CONTEXT]))
INSTRUMENTS = ["Grants and subsidies", "Credit, guarantees and equity", "Tax incentives",
               "Technical assistance and training", "Other instruments"]
INSTR_COLOURS = dict(zip(INSTRUMENTS, CATEGORICAL[:5]))
TYPES = ["Resource and energy economies", "Tourism and services economies", "Mixed economies",
         "Other Caribbean economies", "Regional bodies"]
TYPE_COLOURS = dict(zip(TYPES, CATEGORICAL[:5]))
LEVELS = {"national": "National bodies", "subnational": "Subnational governments", "regional": "Regional bodies",
          "external": "Development banks and donors directly"}


@st.cache_data
def load(name):
    return pd.read_csv(APP / f"{name}.csv", keep_default_na=False, na_values=[""])


def headline():
    h = load("headline")
    return {k: (int(float(v)) if float(v).is_integer() and "pct" not in k else float(v))
            for k, v in zip(h["item"], h["value"])}


WORDS = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen".split()


def word(k):
    return WORDS[int(k)] if int(k) < len(WORDS) else str(int(k))


def profile():
    p = load("country_profile")
    order = {t: i for i, t in enumerate(TYPES)}
    return p.assign(_o=p["production_type"].map(order)).sort_values(["_o", "name"]).drop(columns="_o")


def stacked_h(df, cat_col, series, colours, xtitle, height=None, pct=False, order=None):
    """Horizontal stacked bars, one trace per series, categories top to bottom in the given order."""
    cats = order if order is not None else list(df[cat_col])
    d = df.set_index(cat_col).reindex(cats)
    fig = go.Figure()
    for s in series:
        fig.add_trace(go.Bar(y=cats, x=d[s], name=s, orientation="h", marker=dict(color=colours[s]),
                             hovertemplate="%{y}: %{x:" + (".1f" if pct else ".0f") + "}" + (" percent" if pct else "")
                             + "<extra>" + s + "</extra>"))
    base_layout(fig, xtitle=xtitle, height=height or max(260, 28 * len(cats) + 90))
    fig.update_layout(barmode="stack", legend=dict(traceorder="normal"))
    fig.update_yaxes(autorange="reversed", type="category", gridcolor="rgba(0,0,0,0)")
    fig.update_xaxes(showgrid=True, gridcolor="#e1e0d9")
    return fig


def bars_by_type(p, value, xtitle, hover, custom, height=560):
    """Horizontal bars for countries coloured by production type, one legend entry per type."""
    fig = go.Figure()
    for t in TYPES:
        g = p[p["production_type"] == t]
        if len(g):
            fig.add_trace(go.Bar(y=g["cat"], x=g[value], name=t, orientation="h", marker=dict(color=TYPE_COLOURS[t]),
                                 customdata=g[custom], hovertemplate=hover + "<extra></extra>"))
    base_layout(fig, xtitle=xtitle, height=height)
    fig.update_layout(legend=dict(traceorder="normal"))
    fig.update_yaxes(autorange="reversed", type="category", categoryorder="array", categoryarray=list(p["cat"]),
                     gridcolor="rgba(0,0,0,0)")
    fig.update_xaxes(range=[0, 100], showgrid=True, gridcolor="#e1e0d9")
    return fig


def table(df):
    st.dataframe(df, hide_index=True, width="stretch", height=35 * (len(df) + 1) + 3)


def footer():
    credit("Source: Economic Commission for Latin America and the Caribbean (ECLAC), Inventory of productive "
           "development policy initiatives in the Caribbean (DRIL pilot, protocol version 1.0), December 2026, "
           f"records and summary tables at {REPO}. Employment shares: ILO modelled estimates and national accounts, "
           "as in the accompanying report. The records have not yet been reviewed by the governments concerned.")

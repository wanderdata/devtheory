"""Loaders and chart helpers for the STI institutions app (WP10).

The app only displays results computed by empirics/code/sti_gov/ (run_all.py); it estimates
nothing itself.
"""
import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from apps.common.theme import (AXIS, CATEGORICAL, C_CONTEXT, GRID, INK, INK2, MUTED,  # noqa: E402,F401
                               base_layout, credit, show)

OUT = ROOT / "empirics" / "output" / "sti_gov"
PROC = ROOT / "empirics" / "data" / "processed" / "sti_gov"
INPUTS = ROOT / "empirics" / "code" / "sti_gov" / "inputs"

MODELS = ["ministry", "unit_in_ministry", "centre_of_government", "agency"]
MODEL_LABEL = {"ministry": "Dedicated STI ministry",
               "unit_in_ministry": "Unit inside a broader ministry",
               "centre_of_government": "Council or office at the centre of government",
               "agency": "Agency outside the ministries",
               "unclassified": "Unclassified"}
# Fixed order from the validated palette (theme.CATEGORICAL), one colour per governance type.
MODEL_COLOR = dict(zip(MODELS, CATEGORICAL[:4])) | {"unclassified": C_CONTEXT}
VERDICT_COLORS = {"supported": "#8fd6b8", "rejected": "#f2a988", "inconclusive": "#e1e0d9"}


@st.cache_data
def out(name):
    return pd.read_csv(OUT / name)


@st.cache_data
def proc(name):
    return pd.read_csv(PROC / name)


@st.cache_data
def chronology():
    return pd.read_csv(INPUTS / "governance_chronology.csv")


def verdict_chip(v):
    c = VERDICT_COLORS.get(v, "#e1e0d9")
    return f"<span style='background:{c};color:#0b0b0b;padding:1px 8px;border-radius:10px;font-size:0.85em'>{v}</span>"


def footer():
    credit("Sources: OEI/RICYT, El Estado de la Ciencia 2024 (comparative annex, transcribed); IMF World Economic "
           "Outlook general-government expenditure as included in the Global Macro Database (Müller, Xu, Lehbib and "
           "Chen 2025); Penn World Table 11.0; national budget laws, execution reports and secondary sources listed "
           "row by row in the data tables; Aristimuño (2023). Method: devtheory WP10, pre-analysis plan of 2026-11-30.")


def model_legend_traces(fig, models=MODELS):
    for m in models:
        fig.add_trace(go.Scatter(x=[None], y=[None], mode="markers", name=MODEL_LABEL[m],
                                 marker=dict(size=10, color=MODEL_COLOR[m])))

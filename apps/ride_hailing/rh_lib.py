"""Loaders and chart helpers for the ride-hailing app (WP11). The app only displays results computed
by empirics/code/ride_hailing/ (run_all.py); it estimates and solves nothing itself."""
import json
import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from apps.common.theme import CATEGORICAL, INK, INK2, MUTED, base_layout, credit, show  # noqa: E402,F401

OUT = ROOT / "empirics" / "output" / "ride_hailing"
INPUTS = ROOT / "empirics" / "code" / "ride_hailing" / "inputs"
TAXIS = ROOT / "empirics" / "output" / "app_taxis"
BLUE, ORANGE, GREEN = CATEGORICAL[:3]


@st.cache_data
def _read(path, mtime):
    return pd.read_csv(path)


def out(name):
    """Cached by modification time, so a redeployment never shows old tables."""
    f = OUT / f"{name}.csv"
    return _read(str(f), f.stat().st_mtime)


def taxis(name, **kw):
    """Results of WP12 (app taxis in the Valley of Mexico)."""
    f = TAXIS / f"{name}.csv"
    d = _read(str(f), f.stat().st_mtime)
    return d.assign(district=d["district"].astype(str).str.zfill(3)) if "district" in d else d


@st.cache_data
def geojson(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def coords():
    f = INPUTS / "city_coordinates.csv"
    return _read(str(f), f.stat().st_mtime)


def map_layout(fig, lat, lon, zoom, height):
    """White background: the app draws its own boundaries and calls no tile server."""
    fig.update_layout(height=height, margin=dict(l=0, r=0, t=6, b=0), paper_bgcolor="rgba(0,0,0,0)", map=dict(style="white-bg", center=dict(lat=lat, lon=lon), zoom=zoom),
                      legend=dict(orientation="h", y=0.02, x=0.01, bgcolor="rgba(255,255,255,0.7)"))


def entries():
    f = INPUTS / "platform_entry.csv"
    return _read(str(f), f.stat().st_mtime)


def num(x, d=2):
    """Number with a true minus sign."""
    return f"{x:.{d}f}".replace("-", "−")


def ci(r, d=2, lo="lo", hi="hi"):
    return f"{num(r[lo], d)} to {num(r[hi], d)}"


OUTCOMES = {
    "driver": ("Passenger drivers", "% of population 15+", 2), "driver_ed12": ("Drivers with 12+ years of schooling", "% of drivers", 1),
    "driver_lnw": ("Hourly earnings of drivers", "log points", 2), "formal": ("Formal employment", "% of population 15+", 2),
    "emp": ("Employment", "% of population 15+", 2), "emp_women": ("Employment of women", "% of women 15+", 2),
    "app": ("App-type drivers (proxy)", "% of population 15+", 2), "second": ("Driving as a second job", "% of population 15+", 2),
    "driver_own": ("Own-account share of drivers", "% of drivers", 1), "driver_hours": ("Weekly hours of drivers", "hours", 1),
    "driver_report": ("Drivers who report earnings", "% of drivers", 1), "informal": ("Informal employment", "% of population 15+", 2),
    "informal_share": ("Informal share of employment", "% of employed", 2), "unemp": ("Unemployment rate", "% of labour force", 2),
    "lnw_own_informal": ("Hourly earnings, informal own-account work", "log points", 2), "lnw": ("Hourly earnings, all workers", "log points", 2),
    "formal_trad": ("Formal employment in tradables", "% of population 15+", 2),
    "freight": ("Road freight workers (placebo)", "% of population 15+", 2), "freight_lnw": ("Hourly earnings in road freight (placebo)", "log points", 2)}


def interval_trace(x, est, lo, hi, name, color, symbol="circle", horizontal=False, **kw):
    err = dict(type="data", symmetric=False, array=hi - est, arrayminus=est - lo, thickness=1.6, width=0, color=color)
    a, b = (est, x) if horizontal else (x, est)
    return go.Scatter(x=a, y=b, mode="markers", name=name, marker=dict(size=9, color=color, symbol=symbol),
                      **({"error_x": err} if horizontal else {"error_y": err}), **kw)


def footer():
    credit("Sources: INEGI, Encuesta Nacional de Ocupación y Empleo (ENOE), microdata processed by the author; launch dates from company "
           "notices and the press, listed on the page of entry dates; searches by state, Google Trends; model parameters in the paper, Table A1. Method: the working paper and its "
           "pre-analysis plan of 2026-12-15.")

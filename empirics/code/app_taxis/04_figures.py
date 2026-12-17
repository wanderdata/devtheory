"""WP12, step 4: figures of the paper (not part of run_all.py: PNG bytes depend on fonts).

    python empirics/code/app_taxis/04_figures.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.collections import PolyCollection  # noqa: E402
from matplotlib.colors import BoundaryNorm, LinearSegmentedColormap  # noqa: E402

from at_config import OUT, ROOT  # noqa: E402

FIG = ROOT / "papers" / "WP12_app_taxis_mexico_city" / "figures"
BLUE, ORANGE, GREY, INK = "#2a78d6", "#eb6834", "#898781", "#0b0b0b"
RAMP = LinearSegmentedColormap.from_list("b", ["#cde2fb", "#6da7ec", "#2a78d6", "#0d366b"])
plt.rcParams.update({"font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titlelocation": "left", "legend.frameon": False, "savefig.dpi": 300, "legend.fontsize": 7})


def maps():
    geo = json.loads((OUT / "districts.geojson").read_text(encoding="utf-8"))["features"]
    d = pd.read_csv(OUT / "districts.csv", dtype={"district": str}).set_index("district")
    d["always"] = d["penalty"].notna()
    panels = [("taxi_per_100", "taxi_shown", "Taxi trips of any kind, per 100 trips", [0, 3, 5, 7, 10, 17]), ("app_share_of_taxi", "share_shown", "App share of taxi trips, %", [0, 10, 20, 30, 40, 60]),
              ("penalty", "always", "Slowness of public transport (s.d.)", [-5, -1, -0.5, 0.5, 1, 3])]
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 3.3), layout="constrained")
    for a, l, (col, shown, title, edges) in zip(ax, "abc", panels):
        v = d[col].where(d[shown])
        lo, hi = v.min(), v.max()
        assert edges[0] <= lo and hi <= edges[-1], (col, lo, hi)
        norm = BoundaryNorm(edges, RAMP.N)
        polys, cols = [], []
        for f in geo:
            for part in f["geometry"]["coordinates"]:
                polys.append(np.array(part[0]))
                cols.append("#dddbd4" if pd.isna(v.get(f["id"], np.nan)) else RAMP(norm(v[f["id"]])))
        a.add_collection(PolyCollection(polys, facecolor=cols, edgecolor="white", lw=0.25))
        a.autoscale_view()
        a.set(xticks=[], yticks=[], aspect=1 / np.cos(np.radians(19.5)), title=f"{l}  {title}")
        a.spines[["left", "bottom"]].set_visible(False)
        b = fig.colorbar(plt.cm.ScalarMappable(norm, RAMP), ax=a, orientation="horizontal", shrink=0.85, aspect=22, pad=0.02, ticks=edges)
        b.outline.set_visible(False)
    fig.savefig(FIG / "F1_maps.png")
    plt.close(fig)


def who():
    g = pd.read_csv(OUT / "groups.csv")
    r = pd.read_csv(OUT / "grid.csv")
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.9), layout="constrained")
    x = g[g["by"] == "strat"].set_index("group").loc[["Low", "Lower middle", "Upper middle", "High"]]
    p = np.arange(4)
    for off, c, se, lab, col, mk in ((-0.1, "street_per_100", "street_se", "Street or rank taxi", ORANGE, "s"), (0.1, "app_per_100", "app_se", "App taxi", BLUE, "o")):
        ax[0].errorbar(p + off, x[c], yerr=1.645 * x[se], fmt=mk, color=col, ms=5, lw=1.3, label=lab)
    ax[0].set(xticks=p, xticklabels=x.index, ylim=(0, 7.5), ylabel="trips per 100 trips", xlabel="socioeconomic level of the dwelling", title="Use by socioeconomic level")
    ax[0].legend(loc="upper left", ncol=2)
    for k, (lev, lab, col, mk) in enumerate(((1, "Lower third of districts", "#86b6ef", "^"), (2, "Middle third", "#2a78d6", "o"), (3, "Upper third", "#0d366b", "s"))):
        y = r[r["level_class"] == lev]
        ax[1].errorbar(y["penalty_class"] + 0.06 * (k - 1), y["app_per_100"], yerr=1.645 * y["app_se"], fmt=mk + "-", color=col, ms=5, lw=1.3, label=lab)
    ax[1].set(xticks=[1, 2, 3], xticklabels=["Fastest third", "Middle", "Slowest third"], ylim=(0, 1.75), xlabel="public transport from the district", ylabel="app trips per 100 trips",
              title="App use by place of origin")
    ax[1].legend(loc="upper left", title="Socioeconomic level", title_fontsize=7, alignment="left")
    for a, l in zip(ax, "ab"):
        a.text(-0.13, 1.04, l, transform=a.transAxes, fontsize=10, fontweight="bold")
    fig.savefig(FIG / "F2_who_and_where.png")
    plt.close(fig)


def clock():
    h = pd.read_csv(OUT / "hours.csv")
    fig, ax = plt.subplots(figsize=(4.2, 2.6), layout="constrained")
    a = h.groupby("hour")[["app", "street"]].sum()
    for c, col, mk, lab in (("app", BLUE, "o", "App taxi"), ("street", ORANGE, "s", "Street or rank taxi")):
        ax.plot(a.index, 100 * a[c] / a[c].sum(), color=col, marker=mk, ms=3.5, lw=1.3, label=lab)
    ax.set(xticks=range(0, 24, 4), xlabel="hour of departure", ylabel="% of trips of each kind", title="Hours of taxi trips")
    ax.set_ylim(0, 10.5)
    ax.legend(loc="upper left")
    fig.savefig(FIG / "F3_hours.png")
    plt.close(fig)


if __name__ == "__main__":
    FIG.mkdir(parents=True, exist_ok=True)
    maps()
    who()
    clock()

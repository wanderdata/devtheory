"""WP11, step 6: figures of the paper (not part of run_all.py: PNG bytes depend on fonts).

    python empirics/code/ride_hailing/06_figures.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from rh_config import OUT, ROOT  # noqa: E402

FIG = ROOT / "papers" / "WP11_ride_hailing" / "figures"
BLUE, ORANGE, GREEN, GREY, INK = "#2a78d6", "#eb6834", "#1baf7a", "#898781", "#0b0b0b"
plt.rcParams.update({"font.size": 8, "axes.titlesize": 9, "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "legend.frameon": False,
                     "savefig.dpi": 300, "legend.fontsize": 7})


def event():
    d = pd.read_csv(OUT / "event_study.csv")
    panels = [("driver", "Passenger drivers", "% of population 15+"), ("driver_ed12", "Drivers with 12+ years of schooling", "% of drivers"),
              ("driver_lnw", "Hourly earnings of drivers", "log points"), ("freight", "Road freight workers (placebo)", "% of population 15+"),
              ("emp", "Employment", "% of population 15+"), ("formal", "Formal employment", "% of population 15+")]
    fig, ax = plt.subplots(2, 3, figsize=(7.2, 4.3), layout="constrained")
    for a, (k, title, unit) in zip(ax.flat, panels):
        x = d[d["outcome"] == k].reset_index(drop=True)
        pos = np.array([-3, -2, -1, 1, 2, 3])
        pre = pos < 0
        for m, c, mk in ((pre, GREY, "o"), (~pre, BLUE, "s")):
            a.errorbar(pos[m], x["est"][m], yerr=[x["est"][m] - x["lo"][m], x["hi"][m] - x["est"][m]], fmt=mk, color=c, ms=4, lw=1.2)
        a.axhline(0, color=INK, lw=0.6)
        a.axvline(0, color=GREY, lw=0.8, ls=":")
        a.set(title=title, ylabel=unit, xticks=pos)
        a.margins(0.08, 0.12)
    for a in ax[1]:
        a.set_xlabel("year relative to entry")
    fig.savefig(FIG / "F1_event_study.png")
    plt.close(fig)


def origins():
    o = pd.read_csv(OUT / "origins.csv").set_index("flow")
    lab = {"F": "Formal job", "I": "Informal job", "U": "Unemployed", "N": "Out of the\nlabour force"}
    fig, ax = plt.subplots(figsize=(5.2, 2.8), layout="constrained")
    y = np.arange(4)[::-1]
    for off, k, c, mk, name in ((0.22, "in", BLUE, "o", "Entries into driving, by origin"), (0, "out", ORANGE, "s", "Exits from driving, by destination"),
                                (-0.22, "net", INK, "D", "Net (entries less exits)")):
        r = o.loc[[f"{k}_{s}" for s in lab]]
        ax.errorbar(r["est"], y + off, xerr=[r["est"] - r["lo"], r["hi"] - r["est"]], fmt=mk, color=c, ms=4, lw=1.2, label=name)
    ax.plot([0, 0], [-0.5, 3.5], color=INK, lw=0.6)
    ax.set(yticks=y, yticklabels=lab.values(), xlabel="effect of entry, persons per 1,000 aged 15+ and quarter (90% interval)", ylim=(-0.5, 4.3))
    ax.legend(loc="upper center", ncols=2, fontsize=7)
    fig.savefig(FIG / "F2_origins.png")
    plt.close(fig)


def incidence():
    d = pd.read_csv(OUT / "model_incidence.csv").pivot(index="group", columns="shock", values="per_job")
    d.loc["wages"] = d.loc[["earnings", "services_prices", "formal_profits"]].sum()
    rows = [("rides", "Riders: cheaper and better rides"), ("wages", "Wages, profits and services prices"), ("licence_holders", "Taxi licence holders"),
            ("treasury", "Treasury"), ("domestic_fee_income", "Domestic owner's profit"), ("total", "Total")]
    cols = [("Foreign platform", BLUE, "o"), ("Foreign platform, survey-matched demand", GREEN, "^"), ("Domestic platform", ORANGE, "s"),
            ("Foreign tradable plant", INK, "D")]
    fig, ax = plt.subplots(figsize=(6.2, 3.3), layout="constrained")
    y = np.arange(len(rows))[::-1]
    for i, (c, col, mk) in enumerate(cols):
        ax.plot([d.loc[k, c] for k, _ in rows], y + 0.27 - 0.18 * i, mk, color=col, ms=5, label=c)
    for v in y[:-1]:
        ax.axhline(v - 0.5, color="#e1e0d9", lw=0.6)
    ax.plot([0, 0], [-0.6, 5.5], color=INK, lw=0.6)
    ax.set(yticks=y, yticklabels=[n for _, n in rows], xlabel="change in welfare per full-time job, in annual formal wages", ylim=(-0.6, 6.6))
    ax.legend(loc="upper center", ncols=2)
    fig.savefig(FIG / "F3_incidence.png")
    plt.close(fig)


def size():
    d = pd.read_csv(OUT / "model_path.csv")
    s = pd.read_csv(OUT / "shock_size.csv").set_index("item").loc["fte_share", "value"]
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.4), layout="constrained")
    x = 100 * d["jobs_share"]
    for a, (y, t, u) in zip(ax, ((d["licence_rent"], "Licence rent per taxi", "annual formal wages"),
                                 (d["taxi_earnings_nominal_pct"], "Earnings of taxi drivers", "% change"),
                                 (100 * d["L_T"], "Taxi drivers", "% of population 15+"))):
        a.plot(x, y, color=BLUE, lw=1.8)
        a.axvline(100 * s, color=GREY, ls=":", lw=1)
        a.set(title=t, ylabel=u, xlabel="platform jobs, % of population 15+")
    ax[0].annotate("main\nsimulation", (100 * s, 0.06), xytext=(6, 0), textcoords="offset points", color="#52514e", fontsize=7)
    fig.savefig(FIG / "F4_size.png")
    plt.close(fig)


def city_map():
    """Dates of arrival, and the estimate of each city against the noise expected in one city."""
    import json
    from matplotlib.collections import PolyCollection
    from rh_config import INPUTS
    geo = json.loads((OUT.parent / "enoe" / "states" / "states.geojson").read_text(encoding="utf-8"))
    polys = [np.array(r) for f in geo["features"] for part in (f["geometry"]["coordinates"] if f["geometry"]["type"] == "MultiPolygon" else [f["geometry"]["coordinates"]]) for r in part[:1]]
    e = pd.read_csv(INPUTS / "platform_entry.csv", dtype=str)
    c = pd.read_csv(OUT / "map_cities.csv")
    c["entry"] = c["cd_a"].astype(str).map(e.set_index("cd_a")["entry"])
    c["year"] = pd.to_numeric(c["entry"].str[:4]).where(c["entered_by_2019"])
    fig, ax = plt.subplots(2, 1, figsize=(5.2, 7.2), layout="constrained")
    for a in ax:
        a.add_collection(PolyCollection(polys, facecolor="#f1f0eb", edgecolor="white", lw=0.6))
        a.set(xlim=(-118, -86), ylim=(14.2, 33), xticks=[], yticks=[], aspect=1 / np.cos(np.radians(23)))
        a.spines[["left", "bottom"]].set_visible(False)
    groups = [((2013, 2015), "2013 to 2015", "#0d366b", "o"), ((2016, 2016), "2016", "#2a78d6", "s"), ((2017, 2019), "2017 to 2019", "#86b6ef", "^")]
    for (a0, a1), lab, col, mk in groups:
        x = c[c["year"].between(a0, a1)]
        ax[0].scatter(x["lon"], x["lat"], s=34, c=col, marker=mk, edgecolor="white", lw=0.6, label=f"{lab} ({len(x)})", zorder=3)
    x = c[~c["entered_by_2019"]]
    ax[0].scatter(x["lon"], x["lat"], s=34, facecolor="white", marker="D", edgecolor=ORANGE, lw=1.3, label=f"Comparison cities ({len(x)})", zorder=3)
    ax[0].set_title("Year of arrival of the platform")
    ax[0].legend(loc="lower left", title="First launch", title_fontsize=7, alignment="left")
    x = c[c["entered_by_2019"]]
    v, clear = x["effect_driver"], x["effect_driver"].abs() > 1.645 * x["noise_driver"]
    size = 25 + 260 * v.abs()
    for m, kw in ((clear, dict(alpha=0.9)), (~clear, dict(alpha=0.9))):
        col = np.where(v[m] > 0, BLUE, ORANGE)
        ax[1].scatter(x["lon"][m], x["lat"][m], s=size[m], facecolor=col if m is clear else "white", edgecolor=col, lw=1.3, zorder=3, **kw)
    from matplotlib.lines import Line2D
    h = [Line2D([], [], ls="", marker="o", mfc=BLUE, mec=BLUE, ms=8, label="Rise, larger than noise"), Line2D([], [], ls="", marker="o", mfc="white", mec=BLUE, ms=6, label="Rise, within noise"),
         Line2D([], [], ls="", marker="o", mfc="white", mec=ORANGE, ms=6, label="Fall, within noise")]
    ax[1].legend(handles=h, loc="lower left")
    ax[1].set_title("Change in passenger drivers after entry, by city")
    for a, l in zip(ax, "ab"):
        a.text(-0.01, 1.02, l, transform=a.transAxes, fontsize=10, fontweight="bold", ha="right")
    fig.savefig(FIG / "F5_maps.png")
    plt.close(fig)


if __name__ == "__main__":
    FIG.mkdir(parents=True, exist_ok=True)
    event()
    origins()
    incidence()
    size()
    city_map()

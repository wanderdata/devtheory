"""Settings for WP10: the budget weight of STI institutions and the ministry/coordinating-office choice.

    python empirics/code/sti_gov/run_all.py

Pre-analysis plan: papers/WP10_sti_governance/00_pre_analysis_plan.md (D-074 to D-077).
Inputs are hand-entered from sources (inputs/README.md) plus two committed source files:
the GMD extract of IMF WEO general-government expenditure and Penn World Table 11.0.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from empirics.common.countries import SHORT  # noqa: E402

HERE = Path(__file__).resolve().parent
INPUTS = HERE / "inputs"
SOURCE = ROOT / "empirics" / "data" / "source"
GMD_EXTRACT = SOURCE / "gmd" / "gmd_weo_govexp_gdp_extract.csv"
PWT = SOURCE / "pwt" / "pwt110.xlsx"
PROCESSED = ROOT / "empirics" / "data" / "processed" / "sti_gov"
OUTPUT = ROOT / "empirics" / "output" / "sti_gov"

COMPARATORS = {"ESP": "Spain", "PRT": "Portugal", "USA": "United States", "CAN": "Canada",
               "FIN": "Finland", "KOR": "Republic of Korea"}
NAMES = {**SHORT, **COMPARATORS, "LAC": "Latin America and the Caribbean (RICYT)", "IBE": "Ibero-America (RICYT)"}
SCOPE = sorted(set(SHORT) | set(COMPARATORS))

YEARS = list(range(2013, 2023))          # RICYT annex window
MODELS = ["ministry", "unit_in_ministry", "centre_of_government", "agency"]
MODEL_LABEL = {"ministry": "Dedicated STI ministry",
               "unit_in_ministry": "Unit inside a broader ministry",
               "centre_of_government": "Council or office at the centre of government",
               "agency": "Agency or administrative department outside the ministries",
               "unclassified": "Unclassified"}

# P53/P54 samples (plan): GERD >= 0.10% of GDP on average; VEN (expenditure ratios after
# hyperinflation, D-033) and CUB (no WEO series) excluded.
MIN_GERD = 0.10
EXCLUDE_R = ["VEN", "CUB"]
CONTROLS = ["CAN", "CRI", "SLV", "USA", "MEX", "PAN", "PRY", "PRT", "URY"]

# P53 events: (label, iso3, sign, pre years, post years) as written in the plan.
RD_EVENTS = [
    ("Chile: ministry (2020)", "CHL", +1, [2016, 2017, 2018], [2020, 2021]),
    ("Colombia: ministry (2020)", "COL", +1, [2017, 2018, 2019], [2020, 2021, 2022]),
    ("Spain: ministry (2019)", "ESP", +1, [2015, 2016, 2017], [2019, 2020, 2021]),
    ("Argentina: downgrade (2019)", "ARG", -1, [2015, 2016, 2017], [2019]),
    ("Argentina: ministry restored (2020)", "ARG", +1, [2019], [2020, 2021, 2022]),
]
# P52 events on the STI-body budget measures.
BODY_EVENTS = [
    ("Argentina: ministry created (2008)", "ARG", +1, "within_sti", [2004, 2005, 2006], [2008, 2009, 2010]),
    ("Argentina: downgrade (2019)", "ARG", -1, "within_sti", [2015, 2016, 2017], [2019]),
    ("Argentina: ministry restored (2020)", "ARG", +1, "within_sti", [2019], [2020, 2021, 2022]),
    ("Colombia: Colciencias to Minciencias (2020)", "COL", +1, "lead_body", [2013, 2015, 2018], [2020, 2021, 2022]),
]
SEED = 20261130
N_DRAWS = 10_000

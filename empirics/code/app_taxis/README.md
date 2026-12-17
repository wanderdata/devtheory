# App-based taxis in the Valley of Mexico (WP12)

Paper: [`papers/WP12_app_taxis_mexico_city/`](../../../papers/WP12_app_taxis_mexico_city/WP12_app_taxis_mexico_city.md). Plan: `00_pre_analysis_plan.md` there.

| File | What it does |
|---|---|
| `at_config.py`, `svy.py` | Paths and definitions; weighted regressions with Taylor-linearised standard errors |
| `01_prepare.py` | One row per trip from INEGI's files, distances, district boundaries for maps (microdata) |
| `02_estimates.py` | Propositions, groups, districts (microdata) |
| `03_report.py` | Comparison with the model of WP11 and `results.md`; rebuilt by GitHub Actions |
| `04_figures.py` | Figures of the paper |

The microdata are not in the repository. INEGI's files and the district polygons go in `empirics/data/raw/eod2017/`; names and SHA-256 hashes are in `empirics/data/source/README.md`.

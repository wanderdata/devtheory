# Ride-hailing platform: model and staggered-entry estimates (WP11)

| File | Content |
|---|---|
| `01_extract.py`, `02_panel.py`, `02b_flows.py`, `02c_histories.py` | ENOE microdata to city x quarter aggregates (need the zips fetched by `../enoe/00_fetch.py --all-csv`; run with `run_all.py --microdata`) |
| `03_estimates.py` | Pre-specified estimates from the committed aggregates |
| `03b_diagnostics.py` | Analyses of the plan's addendum 1 |
| `03c_searches.py` | Google Trends searches for the platform by state, linked to one scale, with checks against the launch dates and the survey proxy |
| `03d_search_checks.py` | Checks of addendum 2: launch dates from searches, effects against searches across cities, estimates without the delivery period |
| `03e_histories.py` | Analyses of addendum 3: confirmed moves, previous job, second jobs, attrition |
| `00_geo.py`, `03f_trends_space.py` | City coordinates (run once); checks of addendum 4: departures from parallel trends, nearby cities, regions, spatial correlation |
| `platform_model.py`, `04_model.py` | The model, its calibration and simulations |
| `05_report.py`, `06_figures.py` | Generated tables; figures of the paper |
| `did_lib.py` | Imputation estimator, city bootstrap, randomisation inference |
| `inputs/platform_entry.csv` | Launch dates by city with sources |
| `tests/` | Model identities, Proposition 1, estimator on synthetic data, reference values |

`python empirics/code/ride_hailing/run_all.py` rebuilds everything from the committed aggregates in about two minutes.

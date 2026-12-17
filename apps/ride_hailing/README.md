# A foreign-owned ride-hailing platform in a dual economy (WP11)

Streamlit app presenting WP11: a general-equilibrium model of a foreign-owned ride-hailing platform and tests of its labour-market effects in 32 Mexican cities. It displays results computed by `empirics/code/ride_hailing/` (`run_all.py`); it estimates and solves nothing itself.

Run locally: `streamlit run apps/ride_hailing/app.py`. Streamlit Community Cloud: repository `wanderdata/devtheory`, branch `main`, main file `apps/ride_hailing/app.py`, Python 3.12 or later (dependencies in this folder's `requirements.txt`).

| Section | Page | Content |
|---|---|---|
| Overview | Main results | Estimates, model results and verdicts, read from the outputs |
| The model | 1. Development variables by shock | Foreign platform, domestic platform and foreign tradable plant with the same number of jobs; choice of economy, size and two elasticities |
| | 2. Size of the platform | Licence rents, taxi earnings and other variables by size; sensitivity |
| | 3. Ownership, commission and taxes | Policy experiments |
| The evidence | 4. Effects of entry in Mexican cities | Event study, group means, robustness for every outcome; checks with internet searches |
| | 5. Where new drivers came from | Flows into and out of driving by origin and destination |
| | 6. Entry dates and city estimates | Launch dates with sources; estimates by city |
| | 7. Maps and checks of space | Arrival by quarter over searches by state; change by city; checks of space and of parallel trends |
| | 8. App taxis in Mexico City | Use, price and places of app and other taxis in 2017 (WP12, `empirics/output/app_taxis/`) |
| Method | Data, method and limits | Sources, estimator, parameters |

Tests: `apps/ride_hailing/tests/` (every page, chart and option). Shared theme: `apps/common/theme.py`.

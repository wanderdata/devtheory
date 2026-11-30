# STI institutions and public budgets (WP10)

Streamlit app presenting WP10: how much the bodies that lead science, technology and innovation policy weigh in public budgets in Latin America and the Caribbean, and whether a dedicated ministry goes with a larger budget than a council or office at the centre of government. It displays results computed by `empirics/code/sti_gov/` (`run_all.py`); it estimates nothing itself.

Run locally: `streamlit run apps/sti_gov/app.py`. Streamlit Community Cloud: repository `wanderdata/devtheory`, branch `main`, main file `apps/sti_gov/app.py`, Python 3.12 or later (dependencies in this folder's `requirements.txt`).

| Section | Page | Content |
|---|---|---|
| Overview | Findings at a glance | Main findings with the pre-specified verdicts, read from the outputs; government-financed R&D as a share of public spending, latest year, coloured by governance type |
| The evidence | 1. Budgets of STI bodies | Colciencias/Minciencias as % of the PGN; Argentina's science budget function by institution, with the ministry periods; all sourced points |
| | 2. Before and after institutional changes | P52 (lead-body share against a noise band) and P53 (difference-in-differences against nine control countries) |
| | 3. Public R&D funding by governance type | Time series by country (selectable); P54 country means against income |
| | 4. Who leads STI policy, and since when | Timeline of the form of the lead STI body, 2000–2026, with sources |
| Method | Data, method and caveats | Measures, sources, tests, limits, data requested |

Tests: `apps/sti_gov/tests/` (every page loads; charts have drawable axes). Shared theme: `apps/common/theme.py`.

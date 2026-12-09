# Caribbean PDP inventory app

Streamlit app presenting the first inventory of productive development policy initiatives in the Caribbean (DRIL pilot), which supports section 5 of the report *Productive Development Policy in the Caribbean* (Paul Wander, ECLAC). It displays tables written by [`empirics/code/carib_pdp/04_app_tables.py`](../../empirics/code/carib_pdp/04_app_tables.py) from the summary tables of [wanderdata/CaribbeanPDP](https://github.com/wanderdata/CaribbeanPDP); it computes nothing itself beyond display shares.

Run locally: `streamlit run apps/carib_pdp/app.py`. Streamlit Community Cloud: repository `wanderdata/devtheory`, branch `main`, main file `apps/carib_pdp/app.py`, Python 3.12 or later (dependencies in this folder's `requirements.txt`).

| Section | Page | Content |
|---|---|---|
| Overview | The inventory at a glance | Totals, main results, initiatives by country and main funder |
| Results | Fields of action and instruments | Fields and instruments for any production type or country; Graph 9; sector-targeted initiatives against the structure of employment |
| | Sources of finance | Graphs 10 and 11; instruments and funders in one country; lender groups by instrument; concentration of external finance; budgets (preliminary) |
| | Institutions and information | Level of the body that runs each initiative; dispersion across bodies; budget and source information by country |
| Method | Data and method | Unit, coverage, classification, information grades, limits |

The register of individual initiatives is withheld until governments have reviewed their records (D-083). Shared theme: [`apps/common/theme.py`](../common/theme.py).

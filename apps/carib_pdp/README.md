# Caribbean PDP inventory app

Streamlit app presenting the first inventory of productive development policy initiatives in the Caribbean (DRIL pilot), which supports section 5 of the report *Productive Development Policy in the Caribbean* (Paul Wander, ECLAC). It displays tables written by [`empirics/code/carib_pdp/04_app_tables.py`](../../empirics/code/carib_pdp/04_app_tables.py) from the summary tables of [wanderdata/CaribbeanPDP](https://github.com/wanderdata/CaribbeanPDP); it computes nothing itself beyond display shares.

Run locally: `streamlit run apps/carib_pdp/app.py`. Streamlit Community Cloud: repository `wanderdata/devtheory`, branch `main`, main file `apps/carib_pdp/app.py`, Python 3.12 or later (dependencies in this folder's `requirements.txt`).

| Section | Page | Content |
|---|---|---|
| Overview | The inventory at a glance | Totals, main results, initiatives by country and main funder |
| Results | Fields of action and instruments | Fields and instruments for any production type or country; treemap of fields by instrument coloured by donor share; Graph 9; sector-targeted initiatives against the structure of employment |
| | Sources of finance | Graphs 10 and 11; instruments and funders in one country; lender groups by instrument; treemap of lender groups by country; concentration of external finance; budgets (preliminary) |
| | Institutions and information | Level of the body that runs each initiative; dispersion across bodies, with a treemap of bodies within countries; budget and source information by country |
| | Initiative explorer (off by default) | Filters by country, sector, field and funder, text search; treemap and table of the selection with source links; CSV download; full record details |
| Method | Data and method | Unit, coverage, classification, information grades, limits |

The initiative explorer shows individual records and is switched off until governments have reviewed them (D-083, D-084). To switch it on, set the environment variable `CARIB_PDP_REGISTER=1` when running locally, or add `show_register = true` to the app's secrets on Streamlit Cloud. Shared theme: [`apps/common/theme.py`](../common/theme.py).

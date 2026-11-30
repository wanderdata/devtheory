import streamlit as st

from sti_lib import footer

st.title("Data, method and caveats")
st.markdown("""
### Measures

The lead-body budget share is the budget of the ministry, secretariat, council or agency that leads STI policy,
including the funding agencies grouped under it in the budget, as a percentage of the total central-government
budget. The STI-body share widens the perimeter to all bodies whose mandate is STI (for Argentina, the budget
function Ciencia y Técnica). The lead body's weight within the STI system is its share of that wider budget. Public R&D
funding is gross domestic expenditure on R&D (GERD) times the share financed by government, divided by
general-government total expenditure; it includes all public R&D funding, not only the lead body's.

### Sources

GERD and its financing come from RICYT's comparative indicators for 2013–2022, transcribed from the annex of
*El Estado de la Ciencia 2024* (OEI/RICYT) because RICYT's database could not be reached from the workspace. Three
printed values inconsistent with adjacent years were set to missing (D-075). General-government expenditure is the
IMF World Economic Outlook series as included in the Global Macro Database (D-074). GDP per head is from Penn World
Table 11.0. Budgets of STI bodies are sourced points from budget laws, execution reports and secondary studies,
listed with their basis on page 1 (D-077). The classification of governance forms, with its legal sources, is on
page 4 (D-076).

### Tests

The pre-analysis plan (`papers/WP10_sti_governance/00_pre_analysis_plan.md`) was committed before any comparison
was computed. Before writing it I had seen the raw inputs while transcribing them, but not the ratios or the
comparisons, so the tests are weaker than blind ones. P52 compares the lead body's share before and after four
changes of rank with a noise band from the country's own year-to-year variation. P53 compares public R&D funding
relative to public spending around five events with the median change of nine countries without institutional
change, and ranks the result in a placebo distribution. P54 regresses country means on governance type and income.
Choices made after the plan are recorded in D-078: a tie-break in the classification (made before seeing results)
and a leave-one-out diagnostic (after).

### What the evidence does not show

None of the comparisons identifies a causal effect. Institutional changes coincide with changes of government and
fiscal cycles, and the events are few. Budget shares are one dimension of what a ministry or a coordinating office
does. A coordinating office may change how money is divided among bodies, or the quality of instruments, without
changing totals, and none of these measures would show it. The RICYT financing shares follow national conventions
that differ, notably in whether public universities' own research funds count as government financing (OQ-93).

### Next data

Official yearly budget series by body for Argentina, Chile, Colombia, Mexico and Brazil (and Uruguay, Peru and Costa
Rica), the full RICYT export from 1990, and OECD figures for government budget allocations for R&D (GBARD) for
Korea, Finland, Israel and Japan have been requested (OQ-92). With them, the Chilean (2020) and Mexican (2025)
changes can be tested on a consistent perimeter, and the outside comparators can be added to the R&D series.
""")
footer()

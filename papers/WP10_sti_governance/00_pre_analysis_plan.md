# WP10 pre-analysis plan: the budget weight of STI institutions and the choice between a ministry and a coordinating office

Paul Wander, devtheory. Plan written 2026-11-30, before any outcome measure below was computed (D-074). Decisions D-074 to D-077; propositions P52 to P54.

## Question

How much do the public bodies whose mandate is science, technology and innovation (STI) weigh in public budgets in Latin America and the Caribbean, and in a few comparators outside the region? Does giving the lead STI body the rank of a ministry, rather than a council, secretariat or office at the centre of government, go with a larger or more stable budget for STI? This is the question the author set on 2026-11-30. After seeing the data plan the author made the budgets of ministries and other STI-specific bodies the main measure, with total public R&D funding as background.

## What was seen before this plan

Assembling the data meant reading the raw inputs. Before writing this plan I saw (i) the values of gross domestic expenditure on R&D (GERD) as a share of GDP and the government-financed share of GERD, 2013–2022, while transcribing the RICYT annex; (ii) the budget figures for individual STI bodies collected from budget documents and the press (listed in `empirics/code/sti_gov/inputs/sti_body_budget_points.csv`); (iii) Argentina's distribution of the Función Ciencia y Técnica by institution (Aristimuño 2023, Cuadro 1). I did not compute any ratio to public spending, any change around an institutional event or any comparison between governance types. The feasibility checks were limited to coverage (countries and years in each source) and the dates of institutional changes (the distribution of the treatment). Because the raw values were seen, the event tests below are weaker than in a plan written blind, and the report says so.

## Measures

1. Lead-body budget share (main measure). The budget of the lead STI body (ministry, secretariat, council or agency, including the funding agencies grouped under it in the budget) as a percentage of the total central-government budget, from budget laws or execution reports. Perimeter and basis (approved or executed) are recorded for each observation.
2. STI-body budget share. The budget of all bodies whose mandate is STI (for Argentina the Función Ciencia y Técnica; for Chile the public CTCI budget; for Mexico the federal STI budget), as a percentage of the total budget or of GDP, as available.
3. Lead-body weight within the STI system. The lead body's budget as a percentage of measure 2.
4. Public R&D funding (background). Government-financed GERD as a percentage of general-government total expenditure: GERD/GDP × government-financed share / (general-government expenditure/GDP). Sources: RICYT via OEI, *El Estado de la Ciencia 2024* (transcribed, D-075), and IMF WEO general-government expenditure as included in the Global Macro Database (D-074). Also government-financed GERD as a percentage of GDP.

## Governance classification

Each country-year is classified by the rank of the lead STI body for the larger part of the year (`inputs/governance_chronology.csv`, D-076): `ministry` (a ministry whose main portfolio is STI, possibly with ICT, telecommunications or higher education as a secondary portfolio); `unit_in_ministry` (a secretariat, vice-ministry or agency inside a ministry whose main portfolio is something else); `centre_of_government` (a council, secretariat or office attached to the presidency, the prime minister or the cabinet office, with a coordinating mandate and no line ministry of its own); `agency` (a decentralised agency or administrative department outside the line ministries that leads policy and funds research, such as CONACYT before 2025 or Colciencias before 2020).

## Propositions and decision rules

P52. Upgrading the lead STI body to a ministry raises its budget share (measure 1, or measure 3 where measure 1 is missing), and downgrading lowers it.

Events with data before and after: Colombia, Colciencias to Minciencias (first full year 2020; measure 1); Argentina, ministry to a secretariat in the Ministry of Education (status for most of 2019; measure 3) and back to a ministry (first full year 2020; measure 3); Argentina, creation of the ministry (first full year 2008; measure 3). Chile (2020) and Mexico (2025) lack enough budget observations on a consistent perimeter in the data in hand, and are described without a verdict until the official series arrive (OQ-92).

For each event e with sign s (+1 for an upgrade, −1 for a downgrade), Δe = s × (mean log share in up to three post years − mean log share in up to three pre years), with the transition year dropped. The noise band σe is the standard deviation of year-to-year log changes of the same measure in that country, over all available years outside the event windows (for Colombia, with uneven spacing, the standard deviation of log levels in the pre years). An event moves as predicted if Δe > σe, against if Δe < −σe, and within noise otherwise.

- Supported: at least two events move as predicted and none against.
- Rejected: no event moves as predicted and at least two are against or within noise.
- Inconclusive: any other pattern.

Pre-trend: for each event, the slope of the log share over the pre years is reported.

P53. Public R&D funding weighs more in public spending under a dedicated ministry (secondary, measure 4).

Events within 2013–2022: Chile (upgrade, first full year 2020, pre 2016–2018, post 2020–2021), Colombia (upgrade, 2020, pre 2017–2019, post 2020–2022), Spain (upgrade, first full year 2019, pre 2015–2017, post 2019–2021), Argentina (downgrade, 2019 against 2015–2017; upgrade, 2020–2022 against 2019). Control countries: those whose classification does not change in 2013–2022 and with complete measure 4 (Canada, Costa Rica, El Salvador, United States, Mexico, Panama, Paraguay, Portugal, Uruguay). Brazil is not a control (merger in 2016, split in 2020). For each event, the difference-in-differences in log measure 4 relative to the median control change over the same windows. Placebo distribution: the same statistic for each control country against the median of the remaining controls. Pooled estimate: mean of s × DiD over the five events; its placebo distribution draws one control per event (10,000 draws, seed 20261130).

- Supported: pooled estimate above the 90th percentile of its placebo distribution and at least three of the four upgrade events positive.
- Rejected: pooled estimate at or below zero, and pooled estimate plus the distance from the placebo median to its 90th percentile below 0.15 log points (an effect of about 16% or more can be ruled out at that level).
- Inconclusive otherwise. The minimum detectable effect is reported as the 90th percentile of the pooled placebo distribution minus its median.

Main sample: countries with mean GERD of at least 0.10% of GDP over 2013–2022 (very small R&D systems give erratic financing shares); Venezuela excluded (expenditure ratios after hyperinflation, as in D-033) and Cuba (no WEO series). Robustness: all countries with data.

P54. Countries whose lead STI body is a council or office at the centre of government do not have lower public R&D funding relative to public spending than countries with a dedicated ministry (descriptive association, measure 4).

Country means over 2013–2022 (main sample of P53, modal classification), regression of the log mean of measure 4 on governance-type dummies (reference: ministry) and log mean GDP per head (PWT 11.0, rgdpe/pop), HC1 standard errors.

- Supported: the 90% interval for centre_of_government lies above −0.25 log points.
- Rejected: the 90% interval lies below zero.
- Inconclusive otherwise. This is an association across about fifteen countries and identifies nothing.

Measure 3 (the lead body's weight within the STI system) is reported descriptively, without a proposition: the values seen while assembling the data already show its order of magnitude, so a test of it would be certain to pass (OQ-78).

## What the estimates do not measure

None of the comparisons is causal in a strong sense. Institutional changes coincide with changes of government and fiscal cycles (Argentina 2018 and Brazil 2016 came with fiscal adjustment; Colombia 2020 with the pandemic). Measuring budgets as a share of total spending nets out across-the-board cuts but not reallocations that a new government makes for other reasons. Budget weight is also only one dimension: a coordinating office may change how money is spent across bodies without changing totals, which none of these measures capture.

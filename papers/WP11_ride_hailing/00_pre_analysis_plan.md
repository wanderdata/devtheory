# WP11 pre-analysis plan: entry of a foreign ride-hailing platform in Mexican cities, 2013–2019

Paul Wander, devtheory. Plan written 2026-12-15, before any outcome below was computed (D-090). Decisions D-090 to D-093; propositions P55 to P60.

## Question

What does the arrival of a foreign-owned ride-hailing platform do to the variables that matter for economic development: employment and its formality, earnings, productivity, prices, national income, the external accounts, public revenue, and the employment from which learning comes? The theory ([`01_theory.md`](01_theory.md)) covers all of them. The survey can test only the labour-market part, and this plan concerns that part. The model, its six analytical propositions and its default parameters were written before this plan; its calibration targets come from pre-entry data (below).

## What was seen before this plan

From ENOE: the number of persons interviewed by city and quarter; which occupation and industry codes appear among workers in passenger transport; the share of industry 4850 in employment pooled over all cities for 2005–2012, before any entry; and the unweighted number of passenger-transport drivers in the first quarter of 2013. From the literature: published estimates for Brazil and the United States, among them no significant effect on city unemployment and lower monthly income of drivers in Brazilian capitals (Gesteira de Souza et al. 2025). No outcome was computed by city, by treatment status or after 2012.

## Treatment

The date on which the first foreign ride-hailing platform with private cars, Uber, began service in each city, compiled from company notices and the press ([`platform_entry.csv`](../../empirics/code/ride_hailing/inputs/platform_entry.csv), one source per city). Event quarter 1 is the first full quarter of service; the quarter of launch is dropped. After the service was withdrawn in Campeche (December 2017) and suspended in Cancún (December 2017), later quarters of those cities are dropped. Other platforms (Cabify, Easy Taxi, and DiDi from April 2018) are not coded, so the treatment is the arrival of the first large platform and what followed, including its competitors.

Entry was not random. The platform went first to large cities, and it stayed out of or was delayed in states whose governments or taxi organisations opposed it: in Durango it was announced for August 2016 together with Torreón and Saltillo, withdrawn after threats of arrest, and started in April 2019 after a court ruling. City effects absorb permanent differences. The identifying assumption is that, without entry, outcomes in entered cities would have followed the same path as in cities not yet entered.

## Sample and outcomes

ENOE, persons aged 15 and over in self-represented cities, 2010Q1–2019Q4. The panel has the 32 cities observed in every quarter. La Laguna, Ciudad Juárez, Mexicali, Reynosa, Coatzacoalcos, Ciudad del Carmen and Tapachula enter the survey too late. Twenty-four cities are entered in the window (Durango in 2019); Acapulco, Colima, Oaxaca, Pachuca, Tampico (December 2019), Tlaxcala, Tuxtla Gutiérrez and Veracruz are not entered before the last quarter. The median city has about 5,000 persons per quarter.

A passenger driver works in land passenger transport (ENOE industry 4850) with a driver's occupation (codes 5520 and 5521 to 2012Q2, 8342 and 8344 afterwards). ENOE does not identify app drivers, and bus drivers share the code of taxi drivers. All outcomes are survey-weighted.

Primary outcomes:

1. Passenger drivers, main job, percent of the population aged 15+.
2. Share of passenger drivers with 12 or more years of schooling, percent.
3. Mean log hourly earnings of passenger drivers with reported earnings.
4. Formal employment, percent of the population aged 15+.
5. Employment, percent of the population aged 15+.
6. Employment of women, percent of women aged 15+.

Secondary outcomes: informal employment rate; informal share of employment; unemployment rate; mean log hourly earnings of informal own-account workers outside transport, and of all workers; hours of passenger drivers; own-account share of passenger drivers; employment in manufacturing and agriculture that is formal (the learning-relevant employment of the model).

Placebo outcomes: employment and log hourly earnings in road freight (industry 4840), which the platform should not affect.

## A proxy for the size of the shock

Entry dates say when the shock began and not how large it was. No trip or driver counts by city are public. The survey offers an indirect measure: app drivers are known from company surveys to be more educated than taxi drivers and to combine driving with another job. App-type drivers are defined as passenger drivers in the main job with 12 or more years of schooling, plus persons whose second job is passenger driving. Their number as a percent of the population aged 15+ is the proxy. It is used in two ways. First, its own response to entry is reported next to outcome 1. Second, across entered cities, the change in each labour-market outcome is related to the change in the proxy. Because both come from the same sample, shared sampling error would create a correlation (D-067); the sample is therefore split into two halves by sampling unit, and the change in the proxy in one half instruments the change in the other. This second use is descriptive, since adoption responds to local conditions.

Two external measures would validate the proxy and are not in hand: Google Trends search intensity for the platform's name by state, used for the same purpose in the United States by Hall, Palsson and Price (2018), and the number of platform workers registered by state with the social security institute (IMSS) since July 2025.

## Estimator and inference

The imputation estimator of Borusyak, Jaravel and Spiess (2024): city and quarter effects are fitted on observations not yet treated, and effects are differences between observed and fitted outcomes. Cities are weighted equally. The main estimate averages event quarters 1 to 12; averages for quarters 1–4, 5–8 and 9–12 are also reported. Intervals are 90% percentile intervals from a bootstrap over cities (999 draws, stratified by whether the city is entered in the window, seed 20261215). As a check that does not rely on many clusters, entry records are reassigned between cities at random (999 draws) to obtain randomisation p-values, with Holm's adjustment across the six primary outcomes.

Pre-trends: coefficients for event quarters −4 to −1 and −8 to −5 relative to earlier quarters, estimated on untreated observations. If either 90% interval excludes zero, the verdict on that outcome is reported as not interpretable, whatever the estimate.

Robustness: dropping Mexico City; the sample from 2005; population weights; a linear trend in log city population interacted with time; excluding the oil cities (Villahermosa, Campeche); ending in 2018Q4, before the 2019 minimum wage and border policies; and dates moved 12 quarters earlier with post-entry data removed, as a placebo.

## Propositions and decision rules

Intervals are 90%. The minimum detectable effect, 2.49 times the bootstrap standard error (5% one-sided test, 80% power), is reported for each.

| | Proposition | Supported | Rejected |
|---|---|---|---|
| P55 | Entry raises the number of passenger drivers (manipulation check). | interval above 0 | upper end < 0.10 percentage points |
| P56 | Entry raises the share of passenger drivers with 12+ years of schooling. | interval above 0 | upper end < 3 points |
| P57 | Entry lowers hourly earnings of passenger drivers. | interval below 0 | lower end > −0.05 log points |
| P58 | Entry reduces formal employment. | interval below 0 | lower end > −0.5 points |
| P59 | Entry raises the employment rate. | interval above 0 | upper end < 0.5 points |
| P60 | Entry raises the employment rate of women. | interval above 0 | upper end < 0.5 points |

Anything else is inconclusive. The company reported about 230,000 active drivers in 35 cities in mid-2017 and 250,000 in 44 cities at the end of 2018, or roughly half a percent of the population aged 15+ of those cities, most of them part-time. An effect of that size on outcome 1 should be detectable. An effect on total or formal employment of at most one job per driver is at the edge of what 32 cities can show, so P58 to P60 may well end inconclusive, and a failure to reject is not evidence of no effect. If P55 is not supported, P56 to P60 are reported but not interpreted as effects of the platform.

## From the estimates to the model

Calibration targets are pooled means over the 32 cities for 2012Q3–2013Q2, before the first entry: employment shares of the five activities, the tradable share of formal employment, and relative hourly earnings times hours. The size of the shock in the main simulation is set from the company's counts converted to full-time equivalents, and not from the estimates, with a range from half to twice that size. The estimates for P55 and P58 are compared with the model's predictions per platform job. No parameter is adjusted to improve the fit; if the model and the estimates disagree, the paper says so.

## Addendum 1 (2026-12-15, after the estimates for outcomes 1 to 6 were seen)

Seen so far: P55 and P56 are supported; P57 is rejected under its rule; the pre-trend test fails for formal employment (P58); P59 and P60 are inconclusive. Earnings reporting among passenger drivers fell after entry (−3.8 points), which qualifies P57. None of the rules changes. The following analyses were chosen because of those results and are labelled as such in the paper. They were specified here before being computed (D-094).

1. Origin of new drivers. ENOE interviews each dwelling in five consecutive quarters. Persons aged 15+ are linked between consecutive quarters within 2010Q1–2019Q4 (same city, state, control, dwelling, household, move and person number, interview number one higher, same sex, and age change between −1 and +2 years, the linking rule of the WP09 studies). For each city and quarter the flows are, per 1,000 persons aged 15+: not driving in the first quarter and passenger driving in the second, by status in the first quarter (formal employment, informal employment, unemployed, out of the labour force), and the reverse flows by destination. The staggered-entry estimator, windows, bootstrap and pre-trend tests are those of the plan. The quantity of interest is the share of additional entries that come from formal employment, and the same share net of exits to it. No proposition is attached. Linked flows overstate mobility because occupation coding errors create spurious moves in both directions; the difference-in-differences removes the part that is constant over time.

2. Earnings of drivers. (a) Log hourly earnings of drivers with less than 12 years of schooling, the group closer to incumbent taxi and bus drivers. (b) Log monthly earnings. (c) Bounds for the fall in reporting: if the additional non-reporters all came from the bottom, or all from the top, of a normal distribution of log hourly earnings with the observed dispersion, the mean would shift by $\pm\sigma\,\varphi(z_p)/(1-p)$, with $p$ the reduction in the reporting rate relative to its base.

3. Formal employment. The same estimator with a linear trend for each city, fitted on untreated quarters, and the estimate relative to the four quarters before entry. Both are diagnostics of the failed pre-trend, and neither changes the verdict on P58.

## Addendum 2 (2026-12-16, after all estimates of the paper and the search series had been seen)

Seen so far: every estimate in the paper, including the robustness check that ends in 2018Q4; the monthly search series for the platform and for its delivery service by state (Google Trends, D-098); the month of the largest rise in searches in each state and its distance from the launch date; the correlation of searches in 2018–2019 with the rise of the survey proxy (0.65 across 31 states, 0.44 among 23 with a launch); and the first month of sustained delivery searches by state. Nothing that combines the searches with an estimated effect has been computed. The three checks below were specified before being run (D-099). The decision rules of the plan and the verdicts on P55 to P60 do not change; a check can only qualify them. The sample, estimator, windows, bootstrap and pre-trend tests are those of the plan unless stated.

1. Dates of entry. The launch quarter is replaced by the quarter that contains the month of the largest rise in searches in the city's state (largest difference between adjacent six-month means, July 2012 to July 2019). Toluca keeps its recorded date, because the State of Mexico shares the market of Mexico City, and withdrawal dates are unchanged. Version 1a applies this to the other 23 entered cities. It is known to misdate some of them: in the states served before 2016 interest grew gradually, and in Durango the largest rise belongs to the launch announced for 2016 and withdrawn. Version 1b, the preferred one, therefore keeps the recorded date for cities launched before January 2016 and for Durango. Reported for the six primary outcomes.

2. Size of the shock. Across entered cities, excluding Toluca, the effect on each outcome of the existing exercise (mean of event quarters 1 to 12, full sample) is related to mean searches in the state in 2018–2019, in units of 10 points. Two statistics are reported: the slope on searches, and the slope on the effect on the proxy with searches as its instrument. Sampling error in the survey does not enter the searches, so the second is free of the problem of shared sampling error (D-067). It is not an identification strategy: searches respond to local demand. Intervals for the first are from the bootstrap over cities; for the second, Anderson–Rubin intervals, which remain valid when the instrument is weak. If the first-stage F statistic (heteroskedasticity-robust) is below 10 the second is reported as uninformative whatever its value. As an alternative measure, mean searches over event quarters 1 to 12. As a placebo, the slope of each outcome's mean gap in event quarters −4 to −1 on searches; a slope whose interval excludes zero means that searches are related to what happened before entry, and the result for that outcome is not interpreted.

3. Delivery. The paper stated that its sample ends before delivery work. The search series contradicts this. Delivery is dated, by state, as the first month from January 2012 that has recorded searches for it and in which at least four of the six months beginning there have them. Version 3a removes the observations of each city from the quarter that contains that month. In the states of seven of the eight comparison cities (all but Tampico) the downloaded files are too coarse to show low levels, so the date may be late. Version 3b does not depend on those dates: the sample ends in 2016Q2, before the first month of sustained delivery searches in any state (September 2016), which leaves the cities launched by 2016Q1 as entered (13 of 24) and few quarters after entry for most of them. Reported for the primary outcomes and for informal employment and the informal share of employment.

Reading of checks 1 and 3: the result for an outcome holds if the verdict under the rules of the plan is the one in the paper. If it is not, the paper says so in the text of the results and not only in a table. A change that comes only from a wider interval is described as such, by comparing the point estimate with the interval of the main specification.

## Addendum 3 (2026-12-16, after all estimates of version 0.2 of the paper had been seen)

Seen so far: every estimate in version 0.2, including Table 2, in which formal jobs are the origin of 33% (21% to 43%) of the additional recorded entries into driving, and the effect on driving as a second job (0.02 points of the population, 0.01 to 0.04). For this addendum a feasibility check counted linked histories and looked at data quality, pooled over the 32 cities and 2010–2019, with no split by entry or period: 13,804 recorded entries into driving between consecutive quarters, of which 9,220 from a job; among persons seen in three consecutive quarters, 4,779 entries followed by a second quarter of driving and 4,348 followed by a quarter without it; 3,477 persons recorded as driver, not driver, driver; 1,437 entries with two quarters before and two after; industry of the previous job known in all cases, hourly pay known before and after in 4,931 of 9,220; and 3,400 person-quarters of passenger driving as a second job, 1,652 recorded entries into it and 231 confirmed ones. The analyses below were specified before any of them was computed by city, entry or period (D-101). No proposition is attached and the verdicts on P55 to P60 do not change. Estimator, windows, bootstrap, weights and pre-trend tests are those of the plan; flows are per 1,000 linked persons aged 15 and over.

1. Confirmed moves (robustness of Table 2). An entry is confirmed when a person who was not a passenger driver in one quarter is one in the next two; an exit when a driver in one quarter is not one in the next two. The base is persons linked over three consecutive quarters, and the date is that of the first quarter in the new status. A stricter version requires two quarters before and two after and persons linked over four quarters. Confirmation removes isolated coding errors and also true spells of one quarter, so it describes entries that last. Reported: effects by origin and destination, and the share of formal jobs in the additional confirmed entries. The finding of Table 2 holds if the effect on confirmed entries from formal jobs has an interval above zero and the share of formal jobs is between 21% and 43%. Persistence is the effect on confirmed entries divided by the effect on all entries observed in the same three-quarter base, compared with the same ratio before entry.

2. The job left behind (extension). Entries between consecutive quarters, and confirmed entries as a check, are split by the industry of the previous job: tradables (agriculture, mining and manufacturing) in formal and in informal jobs, construction, trade, transport and storage, and other services. The tradable formal group is the learning-relevant employment of the model. They are also split by schooling (12 or more years or fewer) and by position of previous hourly pay in the terciles of the city and year, with pay not reported as a fourth group. The quantity of interest is the share of the additional entries from each group, next to the group's share of employment before entry. Moves from transport are the most exposed to coding errors. Changes in log hourly pay, log monthly pay and weekly hours of those who move from a job into driving are compared before and after the arrival of the platform with the same estimator on city-quarter means weighted by the number of movers. This comparison describes who moves and is not the effect of moving: movers are self-selected, pay is missing for almost half of them and reporting changed after entry (Section 5.2). It is reported as indicative whatever its precision and is not used in the abstract.

3. Second jobs (extension). Stocks of persons who drive passengers as a second job, as a percent of the population 15+, by formality of the main job; and entries into any passenger driving, main or second job, from formal jobs, split by whether the person still holds a formal main job in the quarter of entry. The quantity of interest is the share of additional entrants from formal jobs who keep one. Confirmed second-job entries are too few to analyse.

4. Attrition. The survey follows dwellings, so persons who move are lost. The share of persons eligible for a following interview who are linked is used as an outcome, for all persons and for passenger drivers. If the interval for either excludes zero, the flows are re-estimated with weights equal to the inverse of the linking rate by city, quarter, sex, age group and status, and both versions are shown.

An effect on a flow is called detectable only if its interval excludes zero and its pre-trend test passes. Shares are reported only where the effect on the corresponding total is detectable.

## Addendum 4 (2026-12-17, after all estimates of version 0.3 of the paper had been seen)

Two groups of checks answer the first objection of OQ-102, that entry was not random and that comparison cities are few and in the south (D-105). They were specified before being computed. Verdicts on P55 to P60 do not change. No further analysis will be added to this paper after these, other than corrections. Distances are great-circle distances between the centroids of the main municipality of each city.

1. Departures from parallel trends, for the six primary outcomes. The effect is measured relative to the year before entry: the mean effect of years 1 to 3 less the mean gap in event quarters −4 to −1, so that earlier gaps count as evidence on trends. Let D be the largest change in absolute value between consecutive years in the gaps of years −3, −2 and −1. If the gap between entered and comparison cities could have changed by up to M times D a year after entry, the bias of the mean effect is at most 2MD. Bounds are reported for M of 0, 0.5, 1 and 2, with 90% intervals from the bootstrap over cities applied to each bound, and the smallest M at which the interval includes zero. This follows the idea of relative magnitudes in Rambachan and Roth (2023) and is a simplified version: their intervals correct for the estimation of D and these do not. A result is called robust if that M is 1 or more.

2. Space. (a) Comparison cities within 100 km of a city already served are dropped. (b) Entered cities in the northern states (Baja California, Baja California Sur, Sonora, Chihuahua, Coahuila, Nuevo León, Tamaulipas, Durango, Sinaloa) and Tampico are dropped, so that the centre and south are compared with each other. (c) Comparison cities in Guerrero, Oaxaca and Chiapas are dropped. (d) Intervals are recomputed by resampling groups of cities, where cities within 150 km of each other are linked into one group. (e) Moran's I of the city effects and of the city gaps in the two years before entry, with inverse-distance weights and 999 permutations. Reading of (a) to (d): as for checks 1 and 3 of addendum 2.

The maps that go with these checks (dates of arrival, effects by city with their intervals, searches by state) are descriptive.

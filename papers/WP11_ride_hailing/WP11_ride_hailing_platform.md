# A Foreign-Owned Ride-Hailing Platform in a Dual Economy: Model and Evidence from Mexican Cities

*Paul Wander. Working draft v0.1, 2026-12-15. Pre-analysis plan: [`00_pre_analysis_plan.md`](00_pre_analysis_plan.md). Model and proofs: [`01_theory.md`](01_theory.md). Generated tables: [`results.md`](../../empirics/output/ride_hailing/results.md). App: [`apps/ride_hailing/`](../../apps/ride_hailing/README.md).*

## Abstract

This paper studies what the arrival of a foreign-owned ride-hailing platform does to the variables that matter for economic development. A general-equilibrium model of a small open economy with formal, informal and taxi employment shows that aggregate gains come from the value of the service and from labour that moves into or out of taxed formal work, and not from the number of jobs created. The labour-market predictions are tested with the staggered arrival of the platform in 24 of 32 Mexican cities, using the labour-force survey for 2010–2019 and a plan written before the estimates. Entry raised the number of passenger drivers by 0.22 percentage points of the population aged 15 and over (90% interval 0.14 to 0.30), or 17% of the base, and the share of drivers with at least 12 years of schooling by 5.5 points (3.1 to 7.6). Mean hourly earnings of drivers did not fall (0.02 log points, −0.02 to 0.06), although fewer drivers reported their earnings after entry and the worst case allows a fall of 7%. About a third of the additional entries into driving came directly from formal jobs (21% to 43%), but additional exits to formal jobs were nearly as many. Effects on total and women's employment are not detectable; the sample could detect only changes of 1.1 and 1.3 points. The effect on formal employment cannot be identified, because formal employment was already growing faster in the cities the platform entered.

In the calibrated model, one full-time platform job raises real income by 1.7 to 1.9 annual formal take-home wages, almost all of it through cheaper and better rides, and eliminates the rents of taxi licences. The size of the gain depends on how closely riders substitute between taxis and the platform, which the data do not measure: it ranges from 0.9 to 4.7 over plausible values. Payments abroad are 0.38 wages per job, but a domestic owner with the same costs would add only 0.09. The platform creates services that are consumed at home and no learning or exports of its own, so its contribution is a one-time gain in the level of income.

## 1. Introduction

Ride-hailing platforms are among the most visible foreign investments of the last decade in Latin America. They bring little physical capital, employ few people directly, and organise the work of several hundred thousand drivers who are not their employees. Assessments tend to count the jobs, the commissions that leave the country or the losses of taxi owners. Each is one entry in a larger account. This paper sets out the account and measures the part that a labour-force survey can measure.

The question belongs to a wider one in this project: which activities raise income once, and which raise the capacity to grow ([WP01](../WP01_which_firms/WP01_which_firms_are_good_for_growth.md)), and who keeps the gains when the owner is foreign ([WP03](../WP03_foreign_firms/WP03_foreign_firms_rents_and_growth.md)). A platform is a useful case because its channels are separable. It improves a non-traded service, offers a job with free entry next to a large informal sector, competes with licensed incumbents, and charges a commission that is an import of services.

Research on high-income countries finds that platform drivers carry passengers for a larger part of their working time than taxi drivers (Cramer and Krueger 2016), value flexible hours (Chen, Chevalier, Rossi and Oehlsen 2017), and that entry lowered the hourly earnings of employed taxi drivers in the United States without reducing their number (Berger, Chen and Frey 2018). For Brazil, Gesteira de Souza et al. (2025) find no significant effect on unemployment in state capitals and a fall in the monthly income of drivers, with pre-trends they describe as not flat for some outcomes. In Mexico, Alvarez and Argente (2022, 2024) use experiments with the platform's riders and estimate a price elasticity of demand of about 1.1. This paper adds estimates for Mexican cities with a pre-specified design, evidence on which jobs the new drivers left, and a model that connects the labour market to national income, the external accounts, public revenue and growth.

## 2. Model

The full model, with proofs, is in the [theory appendix](01_theory.md). The economy is small and open. Formal firms produce tradables and services; informal workers produce services on their own account; taxis operate under a fixed number of licences, which earn a rent. The platform enters with a service that riders regard as a different and possibly better product than a taxi. Anyone can drive for it by bearing the cost of a vehicle. It keeps a commission, of which a part pays for real costs and the rest is profit that goes abroad when the owner is foreign. Labour taxes create a gap between what a formal worker produces and what the worker receives. People choose between formal work, informal services, taxi driving, platform driving and not working, with tastes that make these choices imperfect substitutes.

Six results follow. First, for a small shock the change in welfare is the value of the improvement in the service, plus the changes in the quantities that taxes or licences had distorted, less any increase in what is paid abroad per ride. The number of jobs does not appear: a driver adds the value of the rides net of the vehicle, the intermediation and the driver's next best use of time. Second, the losses of licence holders are a transfer to riders and drivers, and do not reduce aggregate income. Third, the fiscal balance improves only if fewer formal jobs are lost per platform job than a threshold, which equals the taxes collected per platform driver divided by those collected per formal worker. The threshold is zero when platform income is not taxed, as in Mexico before 2020. Fourth, foreign ownership costs the host country the platform's profit and not its commission, because a domestic platform would also have to pay for software, support and insurance. Fifth, payments abroad and imported vehicles must be financed with tradables, so a home-consumed service intermediated from abroad requires more exports or fewer imports elsewhere. Sixth, the commission combines market power over riders and over drivers.

The model is static. To connect it with growth, productivity of formal firms depends on employment in tradables and, with a lower weight, in other formal firms, using the learning equation of [WP04](../WP04_trap_model/WP04_segment_trap_model.md). Platform driving is assumed to generate no learning.

## 3. Data

The labour-market data come from Mexico's labour-force survey (ENOE), which represents 32 cities continuously over 2010Q1–2019Q4 with about 5,000 persons aged 15 and over per city and quarter. Passenger drivers are workers in land passenger transport with a driver's occupation. The survey does not distinguish taxis, buses and app drivers. In the year before the first entry (2012Q3–2013Q2), passenger drivers were 1.5% of the population aged 15 and over in the survey's cities, worked 62 hours a week, and 13% had a formal job.

Entry dates were compiled from company notices and the press for this paper, with one source per city ([`platform_entry.csv`](../../empirics/code/ride_hailing/inputs/platform_entry.csv)). The first large foreign platform, Uber, began in Mexico City in August 2013, reached Guadalajara, Tijuana and Monterrey in 2014, four more cities of the sample in 2015, and 16 between March 2016 and April 2019. Eight cities were not entered before the last quarter of 2019. The order reflects city size and politics. In Durango the service was announced for August 2016, withdrawn after threats of arrest, and started in April 2019 after a court ruling; in Campeche it was withdrawn in December 2017; in Cancún it was suspended from December 2017 to June 2019.

No public source gives trips or drivers by city. The paper therefore uses an indirect measure built from the survey: app-type drivers are passenger drivers with 12 or more years of schooling plus people whose second job is passenger driving. Before the first entry they were 0.38% of the population aged 15 and over in the cities later entered. For the size of the shock in the model, the company's count of 250,000 drivers at the end of 2018, with the 19 hours a week on average reported in a four-country survey of its drivers (Inter-American Development Bank 2019), gives 0.29% of the population aged 15 and over of the served cities in full-time equivalents.

## 4. Method

Effects are estimated with the imputation estimator of Borusyak, Jaravel and Spiess (2024). City and quarter effects are fitted on city-quarters without the platform, the fitted values are subtracted from the observed outcomes of city-quarters with the platform, and the differences are averaged over the first twelve full quarters of service. Cities have equal weight. Intervals are 90% intervals from a bootstrap over cities with 999 draws, and randomisation p-values come from reassigning entry records between cities. The identifying assumption is that outcomes in entered cities would otherwise have followed the same path as in cities not yet entered. It is examined with the two years before entry. The estimates are relative to other cities, and effects that reach all cities, for example through national prices, are not captured.

The plan fixed outcomes, decision rules and robustness checks before any outcome was computed. Three analyses were added after the main estimates had been seen, and are marked as such: the origin of new drivers, the checks on earnings, and the diagnostics for formal employment.

## 5. Results from the survey

### 5.1 Drivers

*Table 1. Effects of platform entry, mean of the first twelve full quarters*

| Outcome | Base | Effect | 90% interval | Randomisation p | Pre-trends | Detectable effect |
|---|---|---|---|---|---|---|
| Passenger drivers, % of population 15+ | 1.29 | 0.22 | 0.14 to 0.30 | 0.001 | pass | 0.12 |
| Drivers with 12+ years of schooling, % of drivers | 25.0 | 5.5 | 3.1 to 7.6 | 0.001 | pass | 3.4 |
| Log hourly earnings of drivers | 3.03 | 0.02 | −0.02 to 0.06 | 0.361 | pass | 0.06 |
| Formal employment, % of population 15+ | 32.6 | 0.92 | 0.12 to 1.76 | 0.095 | fail | 1.27 |
| Employment, % of population 15+ | 58.7 | 0.18 | −0.51 to 0.89 | 0.678 | pass | 1.08 |
| Employment of women, % of women 15+ | 46.0 | 0.07 | −0.74 to 0.91 | 0.880 | pass | 1.26 |
| App-type drivers, % of population 15+ | 0.38 | 0.14 | 0.10 to 0.19 | | pass | 0.07 |
| Own-account share of drivers, % | 26.7 | 7.1 | 4.2 to 10.0 | | pass | 4.5 |
| Road freight workers, % of population 15+ (placebo) | 0.50 | −0.00 | −0.05 to 0.05 | 0.958 | pass | 0.12 |

*32 cities, 24 entered, 2010Q1–2019Q4. Base: mean of entered cities before 2013Q3. Detectable effect: 2.49 standard errors. The first six rows are the pre-specified primary outcomes; p-values are unadjusted, and with Holm's adjustment the first two are 0.006 and the others 0.38 or higher.*

![Effects of entry by year](figures/F1_event_study.png)

*Figure 1. Effects of platform entry by year relative to entry, with 90% intervals. Grey: years before entry, relative to more than three years before. Blue: years after entry, from the imputation. The two sets have different reference periods and should not be read as one series.*

The number of passenger drivers rose by 0.13 points of the population in the first year, 0.22 in the second and 0.33 in the third, with no difference in the three years before entry. The added drivers have the profile expected of app drivers: they are more educated, more often work on their own account, and more of them drive as a second job. Employment in road freight, which shares most national shocks with passenger transport, did not change; hourly earnings in road freight did not change either (0.01, −0.03 to 0.05), although their pre-trend test fails. The estimate for drivers stays between 0.20 and 0.24 when Mexico City or the two oil cities are dropped, the sample starts in 2005 or ends in 2018, cities are weighted by population, or larger cities are allowed a different trend. Entry dates moved three years earlier, with later data removed, give 0.01 (−0.09 to 0.12), but in that exercise the coefficient for the year before the fictitious entry is positive (0.16, 0.08 to 0.26), a sign that the number of drivers in these cities was not flat in the more distant past. With a separate linear trend for each city, the estimate is 0.17 (0.03 to 0.29).

### 5.2 Earnings of drivers

Hourly earnings of passenger drivers did not fall. The estimate is 0.02 log points (−0.02 to 0.06) for all drivers and −0.01 (−0.04 to 0.03) for those with less than 12 years of schooling, who are closer to the incumbent taxi and bus drivers. Monthly earnings give the same picture.

One qualification matters. The share of drivers who report their earnings fell by 3.8 points after entry (−6.1 to −1.5) from 82%. If all the additional non-reporters were at the bottom of the distribution, the mean would have changed by −0.03 (−0.07 to 0.01). A fall of up to 7% therefore cannot be excluded under that assumption, which is extreme. ENOE also records what workers say they earn and not fares or vehicle costs, so a rise in costs borne by drivers would not necessarily appear.

### 5.3 Where new drivers came from

*Table 2. Effects of entry on quarterly flows into and out of passenger driving, persons per 1,000 aged 15 and over*

| Status before or after | Entries into driving | Exits from driving | Net |
|---|---|---|---|
| Formal job | 0.33 (0.17 to 0.47) | 0.28 (0.17 to 0.40) | 0.05 (−0.09 to 0.17) |
| Informal job | 0.26 (0.10 to 0.42) | 0.14 (−0.00 to 0.27) | 0.12 (0.05 to 0.20) |
| Unemployed | 0.20 (0.12 to 0.28) | 0.12 (0.04 to 0.20) | 0.08 (0.01 to 0.15) |
| Out of the labour force | 0.21 (0.12 to 0.29) | 0.14 (0.03 to 0.25) | 0.07 (0.00 to 0.13) |
| All | 1.00 (0.65 to 1.33) | 0.68 (0.37 to 1.02) | 0.31 (0.18 to 0.45) |

*Persons linked between consecutive quarters (92.5% of those eligible). Analysis added after the main estimates. 90% intervals. Pre-trend intervals include zero for every gross flow; they exclude zero for the net flow in total and for formal jobs, so the net column is less secure.*

Entries into driving rose by 1.0 per 1,000 persons and quarter, from a base of 2.1. A third of the additional entries came directly from a formal job (33%, 21% to 43%), about the same as the share of formal jobs among entries before the platform arrived (31%). Exits rose too, by 0.7, and the largest group of those leaving moved to a formal job. Net of exits, most of the increase in drivers is matched by informal work, unemployment and inactivity. Driving became a more frequent and shorter activity, which some people use between formal jobs.

### 5.4 Employment and formality

Total employment and the employment of women did not change detectably. These tests have little power. If every additional driver had been without work, total employment would have risen by about 0.2 points, and the sample can detect 1.1. The results exclude large effects and cannot distinguish a small gain from none. Among the secondary outcomes, the unemployment rate fell by 0.5 points (−0.8 to −0.1) from 5.6%. The coefficients before entry have the same sign and about half the size, with intervals that include zero, and the p-value is not adjusted for the number of outcomes, so this is at most suggestive. Informal employment and the informal share also fell, but fail the pre-trend test like formal employment.

The estimate for formal employment is positive, but formal employment had been rising in the cities the platform later entered for several years before entry (by 1.2 points in the year before, 0.6 to 1.8). It should not be read as an effect. Two diagnostics show how much depends on the treatment of that trend. Relative to the year before entry, the change is 0.50 (−0.20 to 1.16). With a linear trend for each city it is −0.70 (−1.32 to −0.10). The last figure is three times the total increase in drivers, so it cannot be explained by formal workers moving into driving, and probably reflects growth that was slowing in those cities for other reasons. The linked data, which observe moves directly, show no significant net loss of formal jobs to driving.

Across entered cities, the effect on the app-driver proxy and the effect on all drivers are related, with a slope of 1.5 (0.9 to 4.4) when one half of the sample instruments the other. For employment, formality and earnings the intervals of the same exercise are too wide to be informative.

### 5.5 Verdicts on the propositions

Under the rules of the plan, P55 (more passenger drivers) and P56 (a higher share of educated drivers) are supported. P57 (lower earnings of drivers) is rejected, since the interval excludes a fall of more than 5%; under the worst-case assumption about non-reporting it would be inconclusive. P58 (lower formal employment) is not interpretable because the pre-trend test fails. P59 (higher employment) and P60 (higher employment of women) are inconclusive.

## 6. Results from the model

### 6.1 Calibration

Employment shares, the tradable share of formal employment and relative earnings are those of the survey's cities in 2012Q3–2013Q2. Other parameters come from the literature or are assumptions, listed in Table A1. The platform is given the size described in Section 3, and the attractiveness of its service is set so that this number of drivers finds enough riders.

The baseline fails one comparison with the survey. It predicts that 84 taxi drivers leave for every 100 full-time platform jobs, so that the total number of drivers hardly rises. In the survey the total rises by about 76 per 100 (49 to 103), taking the company's count as the size of the shock. This suggests that the platform drew more of its rides from buses, private cars and trips not previously made than a demand elasticity of 1.1 implies. A variant with the elasticity at which the model matches the survey, 1.54, is shown next to the baseline. It was chosen after the estimates were seen.

### 6.2 Development variables

*Table 3. Effects of three shocks with the same number of jobs (0.29% of the population aged 15+)*

| Variable | Foreign platform, baseline | Foreign platform, survey-matched | Domestic platform, baseline | Foreign tradable plant |
|---|---|---|---|---|
| Real income per job (annual formal take-home wages) | 1.86 | 1.71 | 1.95 | 0.14 |
| of which riders' gain | 2.14 | 1.93 | 2.14 | −0.05 |
| Rent per taxi licence, % | −100 | −100 | −100 | 4 |
| Earnings of taxi drivers, nominal, % | −5.1 | −1.9 | −5.0 | 1.1 |
| Taxi fare, % | −13.8 | −12.0 | −13.7 | 1.1 |
| Taxi drivers, per 1,000 jobs | −838 | −241 | −836 | 0 |
| Informal services workers, per 1,000 jobs | −192 | −752 | −185 | −42 |
| Formal workers, per 1,000 jobs | 440 | 381 | 432 | 148 |
| Employed persons, per 1,000 jobs | 409 | 388 | 411 | 106 |
| Tradable formal employment, per 1,000 jobs | 332 | 423 | 288 | 246 |
| Public revenue per job | 0.13 | 0.11 | 0.14 | 0.27 |
| Leaves the country per job | 0.38 | 0.38 | 0.29 | 0.48 |
| Additional vehicle costs per job | 0.17 | 0.44 | 0.17 | 0 |

*Amounts per job in annual formal take-home wages of 2012–13 (about 92,000 pesos). The plant hires the same number of workers at the market wage, sells tradables and takes its after-tax profit abroad. Its gain excludes the learning effects discussed in the text.*

![Incidence by group](figures/F3_incidence.png)

*Figure 2. Change in real income per full-time job, by group. Wages, profits and services prices are combined because a lower price of services is a gain for buyers and a loss for the informal and formal workers who sell them.*

Riders receive the gain. One full-time platform job raises real income by 1.9 annual formal take-home wages in the baseline and by 1.7 in the survey-matched variant. Riders gain 1.9 to 2.1, of which about 0.5 is taken from the holders of taxi licences, whose rents disappear. For the country as a whole, the 250,000 drivers reported at the end of 2018, equivalent to about 106,000 full-time jobs, imply a gain of 17 to 18 billion pesos of 2013, or about 0.1% of GDP. Shares of model income would be larger, because incomes reported in the survey cover only part of national income.

Workers as a group gain mainly as riders. Entry into driving is free, so a driver earns roughly what the next best option pays, adjusted for the preference for flexible hours; most of the platform's value passes to prices. The model predicts a fall of 2% to 5% in the earnings of taxi drivers, within the survey's interval once non-reporting is allowed for. Figure 3 shows that the incumbents' losses change in nature with the size of the platform. Up to about 0.1% of the population, the number of taxis is unchanged and only the licence rent falls. Beyond that point rents are exhausted, and taxi drivers leave or earn less.

![Size of the shock](figures/F4_size.png)

*Figure 3. Taxi licence rents, earnings and employment by size of the platform, baseline calibration.*

Formal employment rises in the model. Cheaper rides raise the real value of wages, which brings people into work, and the payments abroad have to be met with additional tradable output. The effect is equivalent to 0.1% of the population, far below what the survey can detect, and depends on the assumption that labour supply responds to real wages. The survey neither confirms nor contradicts it.

### 6.3 Ownership, commissions and taxes

Payments abroad are 0.38 wages per job. Replacing the foreign owner by a domestic one with the same costs reduces them to 0.29 and raises national income by 0.09, because most of the commission pays for intermediation that a domestic firm would also have to buy. The case for domestic ownership on grounds of national income therefore rests on the platform's profit margin, here assumed to be 5% of the fare, or on lower costs. With a higher margin it would grow in proportion.

*Table 4. Policies applied to the platform at given service quality, baseline calibration*

| Policy | Platform jobs, % | Fare, % | Earnings of platform drivers, % | Real income per baseline job | Public revenue | Leaves the country |
|---|---|---|---|---|---|---|
| Baseline | 0 | 0 | 0 | 1.86 | 0.13 | 0.38 |
| Commission capped at 15% | 25.1 | −11.1 | 3.9 | 2.14 | 0.16 | 0.22 |
| Commission of 35% | −23.4 | 14.6 | −4.6 | 1.58 | 0.11 | 0.49 |
| Social security contribution of 20% | −8.9 | 5.0 | −1.6 | 1.82 | 0.19 | 0.36 |
| No tax withheld on fares | 19.8 | −9.2 | 3.0 | 1.93 | −0.01 | 0.41 |

*Amounts in annual formal take-home wages per baseline platform job. Intermediation costs per peso of fare are unchanged. Earnings of platform drivers are net of commission, taxes and vehicle costs and, for the contribution, include the part that workers value.*

A cap of 15%, a level that has been proposed in Mexico (El Imparcial 2026), would benefit riders and drivers as long as the platform continued to operate with the same quality. Under the assumed cost of 20% of the fare it would operate at a loss, so the result holds only if actual costs are below 15%. That cost is not public, and is the number a regulator would need. A social security contribution of 20% reduces platform jobs by 9% and real income by 0.04 per job, and raises public revenue by 0.06 per job; these costs are small because workers are assumed to value half of the contribution. Without the taxes withheld since 2020, the platform reduces public revenue slightly, as Proposition 3 implies when platform income is untaxed.

The present system illustrates the difficulty of extending coverage to part-time work. In August 2026, 199,454 of the 1.77 million platform workers (delivery included) covered by the reform, or 11%, earned enough in the month to be registered as holding a job with full social security (IMSS 2026).

### 6.4 Growth

The platform has no direct learning or export content. The plant used for comparison has both, yet in the model its net effect on tradable employment (246 per 1,000 jobs) is below that of the platform (332 to 423). The plant competes with other exporters for labour, while the platform's imported inputs must be paid for by exporting more. The second effect is an accounting consequence of balanced trade. It would be absent if the payments were financed by borrowing or remittances, and it is a cost that the country bears and not a contribution by the platform. With the learning rate of WP04, the implied change in formal productivity after twenty years is below 1% in every case, and the ranking should not be used to prefer a platform to a plant on grounds of growth. The model omits the supplier links and training through which foreign plants are found to raise productivity elsewhere (WP03), and which a platform largely lacks.

### 6.5 Sensitivity

The gain per job is most sensitive to the substitution between taxis and platform rides. It is 4.7 wages if they are poor substitutes (elasticity 1.5) and 0.9 if they are close ones (5.0). No source in hand measures this parameter for Mexico. Changing the demand elasticity, licence rents, vehicle costs, participation and labour-tax parameters one at a time within the ranges of the generated tables leaves the gain between 1.5 and 2.3, and doubling the size of the shock raises it to 2.8. In illustrative economies with higher or lower formality than Mexico, the gain per job hardly changes (1.7 to 1.9), since it depends on the ride market. The formal employment response is larger where informality is higher.

## 7. Limitations

The entry of the platform was a decision of the company and of state governments. The tests before entry support the comparison for drivers, and they reject it for formal employment. Twenty-four entered and eight comparison cities limit what can be learned about aggregate outcomes, and most of the comparison cities are in the south, with other economic conditions. The comparison is between cities and misses national effects. The treatment is the arrival of the first large platform and includes the competitors that followed it, some of which already operated in Mexico City.

App drivers are not identified in the survey, and the proxy counts any educated or part-time driver. Drivers whose second job is driving are probably under-recorded. The size of the shock rests on a count published by the company and on average hours taken from a survey commissioned in cooperation with it, for four countries and not for Mexico alone.

The model treats incomes as pooled and says nothing about inequality between individuals. It leaves out congestion, accidents, pollution, safety and the effect of easier travel on access to jobs, which could go in either direction. The share of passenger drivers who drive taxis, licence rents, vehicle costs and the cost of intermediation are assumptions. The estimates end in 2019, before the pandemic, delivery work and the 2020 and 2025 reforms.

## 8. Conclusions

A foreign ride-hailing platform gave Mexican cities a service that people value, and drew in workers who are more educated than the usual driver and who move in and out of driving often. It did not measurably lower what drivers report earning, and its effect on employment as a whole is too small to see in these data. In the model the gains are large per job and modest for the country, they go to riders, and the losses fall on the owners of taxi licences.

For development policy the comparison that matters is with activities that raise productivity over time. Nothing in the evidence suggests that ride-hailing does so. It raises income once, through a better non-traded service, as other foreign firms in consumer markets do. The terms on which it operates affect how the gain is divided: taxation of fares determines whether the treasury gains or loses, the commission determines what drivers and riders pay for intermediation, and ownership matters only to the extent that the platform earns profits above its costs. Three pieces of information would improve this assessment most: the platform's cost per ride, the number of trips and drivers by city, and the substitution between taxis, public transport and platform rides.

## Annex A. Calibration

*Table A1. Parameters*

| Parameter | Value | Basis |
|---|---|---|
| Formal, informal and taxi employment, % of population 15+ | 30.1, 27.3, 0.9 | ENOE 2012Q3–2013Q2; drivers × assumed taxi share of 0.6 |
| Tradable share of formal employment | 0.22 | ENOE (agriculture, mining, manufacturing) |
| Earnings relative to formal take-home pay: informal, drivers | 0.56, 0.77 | ENOE, monthly |
| Demand elasticity of point-to-point rides | 1.1 | Alvarez and Argente, experiments with riders in Mexico |
| Substitution between taxi and platform rides | 2.5 (1.5 to 5) | assumption |
| Utilisation relative to taxis | 1.3 | Cramer and Krueger (2016), 30% higher by time in US cities |
| Commission, % of fare | 25 | press and driver interviews (Expansión 2022) |
| Taxes withheld, % of fare | 8 | rounded from the 2.1% income tax and 8 points of VAT withheld since 2020, net of credits (assumption) |
| Resource cost of intermediation, % of commission | 80 | assumption |
| Vehicle costs per driver: taxi, platform (formal wages) | 0.45, 0.55 | assumption |
| Licence rent per taxi (formal wages) | 0.15 | assumption |
| Labour taxes and contributions, % of formal labour cost; share valued by workers | 20, 50 | approximate, from memory; WP04 |
| Labour exponent of formal firms | 0.65 | WP04 |
| Elasticities of participation, formal against self-directed work, and within self-directed work | 0.25, 1.5, 5 | assumptions |
| Learning per unit of tradable formal employment | 0.371 a year | WP04, at its calibrated productivity |

The baseline applies the taxes withheld since 2020 to a platform of the size reported in 2018; Table 4 shows the case without them. With the number of platform jobs given, relative utilisation only changes the unit in which platform rides are measured and has no effect on the results.

## Annex B. Implementation and departures from the plan

1. The analyses of Section 5.3, the checks on earnings in Section 5.2 and the diagnostics for formal employment in Section 5.4 were specified in an addendum after the main estimates were seen and before they were computed (D-094).
2. The survey-matched demand elasticity was introduced after the baseline model was compared with the estimates (D-095). The baseline keeps the planned value.
3. The plan said the shock would range from half to twice its main size; both are in the sensitivity table. It also said that the estimates for P55 and P58 would be compared with the model per platform job. This is done for P55; for P58 the comparison is not informative, because the estimate is not identified.
4. The standard deviation used for the bounds on earnings is the mean within-city standard deviation of log hourly earnings before entry (0.53).
5. Two external validations of the proxy remain to be done: internet searches for the platform's name by state, and the number of platform workers registered with IMSS by state (OQ-97).

## References

Alvarez, F. and Argente, D. (2022). On the effects of the availability of means of payments: the case of Uber. *Quarterly Journal of Economics*. [doi](https://doi.org/10.1093/qje/qjac008)

Alvarez, F. and Argente, D. (2024). Consumer surplus of alternative payment methods. *Review of Economic Studies*. [doi](https://doi.org/10.1093/restud/rdae112)

Berger, T., Chen, C. and Frey, C. B. (2018). Drivers of disruption? Estimating the Uber effect. *European Economic Review*. [doi](https://doi.org/10.1016/j.euroecorev.2018.05.006) (not read in full)

Borusyak, K., Jaravel, X. and Spiess, J. (2024). Revisiting event-study designs: robust and efficient estimation. *Review of Economic Studies*. [doi](https://doi.org/10.1093/restud/rdae007) (not read in full)

Chen, M. K., Chevalier, J., Rossi, P. and Oehlsen, E. (2017). The value of flexible work: evidence from Uber drivers. NBER Working Paper 23296. [doi](https://doi.org/10.3386/w23296) (not read in full)

Cramer, J. and Krueger, A. B. (2016). Disruptive change in the taxi business: the case of Uber. *American Economic Review*. [doi](https://doi.org/10.1257/aer.p20161002) (not read in full)

El Imparcial (2026). [La fiscalización laboral de la STPS dispara la seguridad social de los trabajadores en plataformas digitales](https://www.elimparcial.com/dinero/2026/09/07/la-fiscalizacion-laboral-de-la-stps-dispara-la-seguridad-social-de-los-trabajadores-en-plataformas-digitales-al-detectar-evasion-en-bonos-y-duplicar-el-registro-de-repartidores-ante-el-imss/), 7 September (search extract).

Expansión (2022). [¿Conviene trabajar en Uber o Didi?](https://expansion.mx/tecnologia/2022/06/06/cuanto-se-gana-uber-didi)

Gesteira de Souza, P., Pero, V., Razafindrakoto, M. et al. (2025). Driving toward freedom and precarity: assessing the impact of ride sharing apps on labor market outcomes in Brazil. *EconomiA*. [doi](https://doi.org/10.1108/econ-04-2025-0063)

Hall, J. D., Palsson, C. and Price, J. (2018). Is Uber a substitute or complement for public transit? *Journal of Urban Economics*. [doi](https://doi.org/10.1016/j.jue.2018.09.003) (not read in full)

IMSS (2026). Puestos de trabajo afiliados al Instituto Mexicano del Seguro Social, [communication 479/2026](https://www.imss.gob.mx/prensa/archivo/202609/479).

INEGI. Encuesta Nacional de Ocupación y Empleo (ENOE), microdata 2005–2026.

Inter-American Development Bank (2019). [¿Quiénes son los conductores que utilizan las plataformas de transporte en América Latina?](https://publications.iadb.org/publications/spanish/document/Qui%C3%A9nes_son_los_conductores_que_utilizan_las_plataformas_de_transporte_en_Am%C3%A9rica_Latina_Perfil_de_los_conductores_de_Uber_en_Brasil_Chile_Colombia_y_M%C3%A9xico.pdf) (not read in full; search extract)

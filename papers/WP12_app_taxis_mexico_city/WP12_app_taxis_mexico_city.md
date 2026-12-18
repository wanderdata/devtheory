# App-based and street taxis in the Valley of Mexico, 2017: users, places and prices

*Paul Wander. Working draft v0.3, 2026-12-17. Analysis plan: [`00_pre_analysis_plan.md`](00_pre_analysis_plan.md). Generated tables: [`results.md`](../../empirics/output/app_taxis/results.md). App: [`apps/ride_hailing/`](../../apps/ride_hailing/README.md), page 8.*

## Abstract

This paper describes who used taxis requested through internet applications in the metropolitan area of Mexico City in 2017, where, and at what price relative to street and rank taxis. It uses INEGI's household travel survey, which records 531,594 trips of residents, 2,739 of them with an app taxi and 25,835 with another taxi, under an analysis plan written after the overall counts had been seen and before any result by group or place. App taxis made 156 thousand trips on a weekday, 10% of taxi trips, and received 20% of spending on taxi trips. For people alike in sex, age, car ownership and trip, use is 1.06 trips per 100 higher in the high than in the low socioeconomic level (90% interval 0.84 to 1.28), against a mean of 0.57. Use is also higher where public transport is slower, by 0.05 trips per 100 for one standard deviation (0.03 to 0.08), but most of it occurs in better-off districts. An app trip cost 26% more (23% to 30%) than another taxi trip of the same length, duration, hour and origin. Whether women prefer apps to other taxis at night more than by day could not be established. The study covers one metropolitan area at one date, does not identify the company, and does not estimate what travellers would have done without the applications.

## 1. Introduction

[Wander (2026)](../WP11_ride_hailing/WP11_ride_hailing_platform.md) studies what the arrival of a ride-hailing platform did to labour markets in Mexican cities. It could not observe the use of the service. Riders receive most of the gain in its model, so who they are, where they travel and what they pay matters for its conclusions. This paper provides a direct description for the largest market in the country.

For development policy two questions are of interest. The first is whether such services improve access for people poorly served by public transport or add an option for those who already have several. The second is whether riders gain because rides are cheaper or because they value the service more at a higher price. The paper describes both. It does not estimate effects, since the survey took place after more than three years of service.

## 2. Data

The Encuesta Origen-Destino en Hogares de la Zona Metropolitana del Valle de México 2017 (INEGI 2017) is a probability sample of dwellings in Mexico City, the metropolitan municipalities of the State of Mexico and Tizayuca, Hidalgo. Residents aged six and over reported every trip made on one weekday and one Saturday: districts of origin and destination, hours, purpose, means of transport and, for each, time and spending. The questionnaire separates taxis requested through an internet application from street, rank and other taxis. It does not name the company, and several operated at the time.

An app trip has at least one stage by app taxi. Eight trips combine both kinds of taxi. Socioeconomic level is INEGI's classification of the sampled area in four classes. Distance is measured between the centroids of districts; within a district it is the mean distance between two points of a circle of the same area. District boundaries come from a public repository and were checked by code and name against the survey's catalogue: 186 of 194 districts match, and those missing are the airport and seven on the edge of the area. Trips that begin there, outside the area or in a district not recorded are 8% of all trips and 4% of app trips; they are left out of estimates that use distance or slowness.

The weighted number of weekday trips by taxi, 1.64 million, agrees with the 1.6 million published by INEGI. Spending is unknown for about 1% of taxi stages and zero for 10% of app and 14% of other stages, which may be trips paid by someone else; these are excluded from the comparison of prices.

## 3. Method

Estimates are weighted means and weighted linear regressions. Standard errors allow for the strata and sampling units of the survey, and intervals are 90%. The slowness of public transport is the effect of the district of origin on the logarithm of the duration of weekday trips between districts by public transport alone, given distance, hour and purpose (96,598 trips). It measures how much longer a trip of the same length takes from that district and is expressed in standard deviations, one of which is about 13% of duration. It is estimated, and the intervals do not include its own sampling error.

The plan states four hypotheses, each with the result that would support or reject it: app use rises with socioeconomic level (H1); app use is higher where public transport is slower (H2); relative to men, women prefer apps to other taxis at night more than by day (H3); and an app trip costs less than another taxi trip of the same length (H4).

## 4. Results

### 4.1 Size and price

On a weekday, residents made 156 thousand trips by app taxi (standard error 7 thousand) and 1,480 thousand (26 thousand) by other taxis, out of 34.6 million. On that day 0.6% of persons used an app taxi. App taxis had 9.6% of taxi trips. Their trips between districts are longer, 8.1 km against 5.8, and the mean amount paid is 87 pesos against 47, so that over both days they received 20% of spending on trips with a single taxi.

Part of the difference in price remains when trips are alike. Given distance, duration, hour, day and district of origin, an app trip cost 0.23 log points more (0.21 to 0.26), or 26%. The difference does not vary with distance (−0.01 per log point of distance, −0.04 to 0.02). App taxis were therefore not the cheaper option for riders in 2017. That they were used by people who could hail another taxi suggests that riders valued something else in them, such as safety, a known price or less search, which the survey does not record. Differences in vehicle size, in fares at times of high demand or in how well people remember a fare charged to a card may also contribute.

### 4.2 Users

*Table 1. App and other taxi trips per 100 trips, by group*

| Group | App | Street or rank | App share of taxi trips, % |
|---|---|---|---|
| Socioeconomic level: low | 0.13 (0.08) | 2.4 (0.5) | 5.2 (2.7) |
| Lower middle | 0.24 (0.02) | 4.5 (0.1) | 5.1 (0.4) |
| Upper middle | 0.74 (0.04) | 5.9 (0.1) | 11.2 (0.6) |
| High | 1.37 (0.09) | 4.9 (0.2) | 21.9 (1.3) |
| Schooling: lower secondary or less | 0.21 (0.01) | 4.8 (0.1) | 4.3 (0.3) |
| Upper secondary or technical | 0.50 (0.03) | 5.4 (0.1) | 8.4 (0.5) |
| Higher | 1.40 (0.06) | 4.8 (0.1) | 22.7 (0.9) |
| Women | 0.61 (0.03) | 6.0 (0.1) | 9.2 (0.4) |
| Men | 0.49 (0.02) | 3.8 (0.1) | 11.4 (0.5) |
| Aged 18 to 29 | 0.81 (0.05) | 4.7 (0.1) | 14.8 (0.8) |
| Aged 60 and over | 0.45 (0.04) | 7.0 (0.2) | 6.1 (0.5) |
| Car in the household | 0.66 (0.03) | 4.0 (0.1) | 14.1 (0.6) |
| No car | 0.46 (0.03) | 5.7 (0.1) | 7.6 (0.4) |
| Departure between 22:00 and 4:59 | 1.78 (0.17) | 9.7 (0.4) | 15.5 (1.3) |
| Resident of Mexico City | 0.81 (0.04) | 5.8 (0.1) | 12.2 (0.5) |
| Resident of the State of Mexico | 0.33 (0.02) | 4.2 (0.1) | 7.4 (0.4) |

*Weekday and Saturday trips. Standard errors in parentheses. The low level has 4,772 trips in the sample, six of them by app.*

Use rises steeply with socioeconomic level and schooling (Table 1). People in the high level made 34% of app trips and 14% of other taxi trips. The gradient is not due to age, car ownership, the purpose or hour of trips, or distance to the centre: with these held constant, use is 1.06 trips per 100 higher in the high than in the low level (0.84 to 1.28). The use of street and rank taxis varies much less, between 4.5 and 5.9 trips per 100 from the lower middle to the high level.

Women made 57% of app trips and 63% of other taxi trips. They use both kinds more than men, and the app share of their taxi trips is lower by 2.0 points (1.1 to 3.0) with other characteristics held constant. At night the app share of taxi trips is higher for both sexes, by 4.4 points for men (1.8 to 7.0). The additional difference for women at night is 1.2 points (−1.8 to 4.2), which neither supports nor excludes a preference for apps related to safety.

Public transport forms part of 8% of app trips and 22% of other taxi trips. Other taxis feed the network more often; app taxis more often cover the whole trip.

### 4.3 Places

![Figure 1](figures/F1_maps.png)

*Figure 1. Districts of origin. Grey: coefficient of variation above 30% (panels a and b). Panel c: effect of the district on the duration of public-transport trips of the same length, hour and purpose, in standard deviations; darker is slower.*

App taxis had a large share of taxi trips in a group of districts in the west and centre-west of Mexico City and the adjoining part of the State of Mexico (Figure 1b). Only 37 districts have enough trips for an estimate. The survey cannot show differences among the others, where app trips were few.

![Figure 2](figures/F2_who_and_where.png)

*Figure 2. App and other taxi trips by socioeconomic level of the dwelling (a), and app trips by socioeconomic level and slowness of public transport of the district of origin, in thirds of districts (b). 90% intervals.*

App use is higher where public transport is slower. With personal and trip characteristics and distance to the centre held constant, one standard deviation of slowness goes with 0.05 more app trips per 100 (0.03 to 0.08), 9% of the mean. For all taxi trips the difference is 0.27 (0.14 to 0.41), about 5% of the mean, so the relation is not particular to apps.

The relation holds within each third of districts by socioeconomic level, and the amounts differ (Figure 2b). From the third of districts with the slowest public transport, app trips are 1.28 per 100 in the best-off third and 0.26 in the worst-off. App taxis did fill gaps left by public transport, and mainly in better-off areas.

### 4.4 Comparison with a model of the platform's entry

The model of Wander (2026) assumes a substitution elasticity between taxis and platform rides of 2.5, and its platform is sized to the number of drivers reported for the country at the end of 2018. Two of its results can be compared with this survey. Its platform fare is 7% above the taxi fare after entry, against a difference of 26% here for similar trips. Its platform has 44% of spending on taxi rides, against 20% here, almost two years earlier and in one metropolitan area.

With constant elasticity of substitution, the gain to riders from a new option depends on its share of spending and on the elasticity, and not separately on its price (Feenstra 1994): a higher price at the same share means that riders value the service more. At a share of 20% and an unchanged taxi fare, the price index of rides falls by 14% with an elasticity of 2.5, by 37% with 1.5 and by 6% with 5.0. The survey thus fixes one of the two numbers that determine the gain. It does not provide the other, because the price and time of the option that was not chosen are not observed.

### 4.5 Verdicts on the hypotheses

*Table 2. Hypotheses*

| | Hypothesis | Estimate (90% interval) | Verdict |
|---|---|---|---|
| H1 | App use rises with socioeconomic level | 1.06 trips per 100 (0.84 to 1.28) | Supported |
| H2 | App use is higher where public transport is slower | 0.05 trips per 100 per s.d. (0.03 to 0.08) | Supported |
| H3 | Women prefer apps to other taxis at night more than by day, relative to men | 1.2 points (−1.8 to 4.2) | Inconclusive |
| H4 | An app trip costs less than another taxi trip of the same length | +0.23 log points (0.21 to 0.26) | Rejected |

*With Holm's adjustment for four tests, the p-values of H1, H2 and H4 are below 0.001.*

## 5. Limitations

The survey describes one metropolitan area in one year. It includes residents only, and not visitors. It does not identify the company or record waiting time, safety or vehicle quality. Trips by app are 0.5% of the sample, which limits what can be said about the low socioeconomic level and about most districts. The relation between app use and slow public transport is a comparison between places that differ in other ways, such as topography, car traffic and access to bank cards, and should not be read as the effect of improving public transport. Socioeconomic level refers to the area of the dwelling and not to the income of the person. The service has grown and prices may have changed since 2017.

## 6. Conclusions

More than three years after the first launch, app taxis in the Valley of Mexico were a service for better-off and more educated residents, at a price about a quarter higher than that of other taxis for the same trip. They were used more where public transport was slow, but the poorer areas with slow public transport used them little. Judged by its riders in 2017, the service raised the quality of travel for those who could pay for it, and the survey gives little sign that it improved access for those with the fewest options.

Two pieces of information would allow firmer conclusions: the fare and waiting time of both options at the moment of choice, which would identify how closely riders substitute between them, and a survey of the same design after 2017, which would show whether use spread to other groups as the service expanded.

## References

Feenstra, R. C. (1994). New product varieties and the measurement of international prices. *American Economic Review*, 84(1), 157–177. Cited from memory.

INEGI (2017). [Encuesta Origen-Destino en Hogares de la Zona Metropolitana del Valle de México (EOD) 2017](https://www.inegi.org.mx/programas/eod/2017/). Microdata and description of files.

Wander, P. (2026). [A Ride-Hailing Platform in a Dual Economy: Model and Evidence from Mexican Cities](../WP11_ride_hailing/WP11_ride_hailing_platform.md). Working paper, UN-ECLAC.

## Annex. Implementation and departures from the plan

1. The plan and the project's register number the hypotheses P61 to P64; they are H1 to H4 here.
2. The plan was committed after pooled counts had been seen and before any result by group, place or hour.
3. The comparison with the model (Section 4.4) follows the plan, which announced the comparison of size and price; the calculation of the price index was added after the results.
4. The figure for the app share of spending uses trips with a single taxi stage and no other motorised stage, for which the amount paid can be assigned to the taxi.
5. The app share of taxi trips is mapped for 37 districts, under the rule of the plan on precision. The grid of Figure 2b uses all 186 districts with a polygon.
6. The scale of slowness has a long lower tail: five districts on the edge of the area, where trips are long and roads open, lie between 2.9 and 4.8 standard deviations below the mean. The thirds of Figure 2b do not depend on those values.
7. The microdata are not in the repository. Names and hashes of the files are in [`empirics/data/source/README.md`](../../empirics/data/source/README.md).

# WP12. App-based taxis in the Valley of Mexico: analysis plan

*Paul Wander. 2026-12-17. Written before any result by group, place or hour was computed (D-106). Committed to the repository; not registered with a third party.*

## Question and data

WP11 could not observe the use of ride-hailing. INEGI's household travel survey of the Valley of Mexico (Encuesta Origen-Destino en Hogares 2017) records each trip of residents aged six and over on one weekday and one Saturday, with the districts of origin and destination, hours, purpose, every means of transport, the time in each and its cost, and separates taxis requested through an internet application from street and rank taxis. The survey took place in early 2017, after more than three years of service by the first platform. It does not name the company. The questions are who uses app taxis, where, for which trips, and at what price relative to other taxis. The study is descriptive. It has no period without the service, and none of its estimates is an effect of the platform.

## What has been seen

The structure of the files; counts pooled over the whole sample: 531,594 trips, 2,739 with an app taxi by 1,789 persons in 1,251 primary sampling units, 25,835 with a street or rank taxi, 8 with both; the weighted number of weekday trips by taxi (1.64 million, against 1.6 million published); missing data (cost unknown for 1.1% and 0.5% of taxi stages, zero for 10% and 14%; time unknown for 1.6%); median cost of a stage, 70 pesos by app and 30 by other taxis; median app trips per district of origin, 9; and the share of app trips within one district, 14%. District polygons (186 of 194 districts) were matched by code and name. Nothing was computed by socioeconomic level, sex, hour or place.

## Definitions

An app trip is a trip with at least one stage by app taxi; a taxi trip has at least one stage by either kind. Socioeconomic level is INEGI's four-class stratum of the dwelling. Night is a start between 22:00 and 04:59. Distance is between district centroids; within a district it is 0.905 times the radius of a circle of the same area. The centre is the district of the Centro Histórico. Public transport is colectivo, metro, buses, trolleybus, metrobús, light and suburban rail and cable car. Transit penalty: the origin-district effect in a regression of the log duration of weekday trips between districts made by public transport, without car or taxi, on log distance, start hour (six groups) and purpose, estimated with survey weights; it says how much longer a public-transport trip of the same length takes from that district. It is standardised over districts weighted by trips. Districts without a polygon enter the tables and not the regressions that use distance.

## Estimation

Weighted means and weighted linear regressions with standard errors from Taylor linearisation, for the survey's strata and primary sampling units. Intervals are 90%. Regressions on trips include weekdays and Saturdays with an indicator for the day.

- P61. App use rises with socioeconomic level. App trips per 100 trips, high less low stratum, adjusted for sex, age group, car in the household, purpose, hour and distance to the centre. Supported if the interval is above zero; rejected if its upper end is below 0.25.
- P62. App taxis fill gaps in public transport. Slope of app trips per 100 trips on the transit penalty of the district of origin (one standard deviation), adjusted for stratum, car in the household, sex, age group, purpose, hour and distance to the centre. Supported if above zero; rejected if the upper end is below 10% of the mean. The same slope for all taxi trips shows whether a relation is particular to apps.
- P63. Women prefer apps to other taxis at night. Among taxi trips, the difference in the app share between women and men at night less the same difference by day. Supported if above zero; rejected if the upper end is below 3 points.
- P64. An app trip costs less than another taxi trip of the same length. Among trips whose only motorised stage is one taxi and whose cost is known and positive, the difference in log cost, adjusted for log distance, log duration, hour, day and district of origin. Supported if the interval is below zero; rejected if its lower end is above −0.05.

Holm's adjustment is reported for the four. Descriptive tables, without verdicts: app and other taxi trips by stratum, schooling, sex, age, car ownership, hour, purpose and state; share of taxi trips combined with public transport (whether taxis feed the network); share of persons who used an app on the survey weekday.

## Maps

Trips by district of origin. A district is coloured only if the coefficient of variation of its estimate is 30% or less; others are grey. Since app trips are few, the main map is the app share of taxi trips, and a second one groups districts into the classes of a three-by-three grid of stratum and transit penalty. A map is not used to rank districts.

## What the study cannot show

It cannot say what people would have done without the platform, nor estimate the elasticity of substitution between taxis and apps that WP11 assumes (σ = 2.5): the price and time of the option not chosen are not observed, and prices differ across trips with quality and length. The share of app trips in taxi trips and the relative price are nevertheless a check on the size of the platform in the model, and will be compared with it.

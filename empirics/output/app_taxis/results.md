# WP12: generated tables

Written by `empirics/code/app_taxis/03_report.py`; do not edit.

## Propositions

| proposition | estimand | est | lo | hi | se | p | limit | n | verdict | p_holm |
|---|---|---|---|---|---|---|---|---|---|---|
| P61 | High less low stratum, app trips per 100 trips | 1.06 | 0.844 | 1.277 | 0.132 | 0 | 0.25 | 490991 | supported | 0 |
| P62 | One standard deviation of the transit penalty, app trips per 100 trips | 0.051 | 0.027 | 0.075 | 0.015 | 0 | 0.057 | 490991 | supported | 0.001 |
| P63 | Women less men, night less day, app share of taxi trips (points) | 1.245 | -1.756 | 4.247 | 1.825 | 0.495 | 3 | 26836 | inconclusive | 0.495 |
| P64 | App less other taxi, log cost of a trip of the same length | 0.234 | 0.209 | 0.259 | 0.015 | 0 | -0.05 | 17137 | rejected | 0 |

## Totals and means

| measure | est | se | n |
|---|---|---|---|
| App trips on a weekday, thousands | 156.429 | 6.912 | 1395 |
| Street and rank taxi trips on a weekday, thousands | 1480.033 | 25.776 | 13855 |
| All trips on a weekday, thousands | 34565.491 |  | 329580 |
| Persons 6+ who used an app taxi on the weekday, % | 0.576 | 0.024 | 1005 |
| App share of taxi trips, weekday, % | 9.562 | 0.406 | 15246 |
| Combined with public transport, % of app trips | 8.396 | 0.672 | 2739 |
| Mean cost of a app trip, pesos | 87.272 | 2.079 | 2171 |
| Mean distance of app trips between districts, km | 8.056 | 0.225 | 1641 |
| Combined with public transport, % of street trips | 22.166 | 0.517 | 25835 |
| Mean cost of a street trip, pesos | 46.691 | 0.568 | 16806 |
| Mean distance of street trips between districts, km | 5.842 | 0.083 | 9526 |
| App share of spending on taxi trips, % | 20.38 |  | 18977 |
| Public-transport trips in the transit penalty | 96598 |  | 96598 |
| Elasticity of their duration to distance | 0.534 |  | 96598 |

## App and other taxi trips by group

| by | group | trips | app_n | app_per_100 | app_se | street_per_100 | street_se | app_share_of_taxi | share_se | share_of_app_trips | share_of_street_trips |
|---|---|---|---|---|---|---|---|---|---|---|---|
| strat | High | 62726 | 861 | 1.375 | 0.089 | 4.893 | 0.206 | 21.938 | 1.328 | 33.931 | 13.496 |
| strat | Low | 4772 | 6 | 0.133 | 0.08 | 2.419 | 0.47 | 5.204 | 2.695 | 0.223 | 0.454 |
| strat | Lower middle | 301826 | 719 | 0.241 | 0.017 | 4.454 | 0.093 | 5.14 | 0.357 | 23.574 | 48.628 |
| strat | Upper middle | 162270 | 1153 | 0.741 | 0.042 | 5.866 | 0.13 | 11.217 | 0.6 | 42.272 | 37.422 |
| schooling | Higher | 112143 | 1473 | 1.399 | 0.065 | 4.768 | 0.114 | 22.706 | 0.905 | 55.779 | 21.245 |
| schooling | Lower secondary or less | 273547 | 566 | 0.213 | 0.014 | 4.751 | 0.087 | 4.283 | 0.268 | 19.431 | 48.539 |
| schooling | Unknown | 482 | 2 | 0.613 | 0.595 | 2.939 | 1.084 | 17.25 | 15.303 | 0.107 | 0.057 |
| schooling | Upper secondary or technical | 145422 | 698 | 0.497 | 0.031 | 5.431 | 0.117 | 8.382 | 0.498 | 24.684 | 30.158 |
| sex | Men | 255567 | 1171 | 0.49 | 0.024 | 3.792 | 0.07 | 11.449 | 0.532 | 42.629 | 36.872 |
| sex | Women | 276027 | 1568 | 0.609 | 0.026 | 6 | 0.096 | 9.222 | 0.377 | 57.371 | 63.128 |
| ages | 18 to 29 | 115150 | 871 | 0.815 | 0.047 | 4.697 | 0.114 | 14.786 | 0.783 | 31.782 | 20.481 |
| ages | 30 to 44 | 146639 | 891 | 0.662 | 0.039 | 4.562 | 0.1 | 12.668 | 0.69 | 33.293 | 25.661 |
| ages | 45 to 59 | 114259 | 458 | 0.421 | 0.031 | 4.971 | 0.113 | 7.805 | 0.547 | 16.387 | 21.642 |
| ages | 6 to 17 | 92068 | 251 | 0.28 | 0.027 | 4.401 | 0.128 | 5.978 | 0.561 | 8.727 | 15.341 |
| ages | 60 and over | 63478 | 268 | 0.453 | 0.041 | 6.973 | 0.198 | 6.103 | 0.541 | 9.81 | 16.875 |
| cars | Car in the household | 233193 | 1462 | 0.662 | 0.033 | 4.032 | 0.085 | 14.112 | 0.64 | 53.492 | 36.411 |
| cars | No car | 298401 | 1277 | 0.464 | 0.026 | 5.67 | 0.104 | 7.557 | 0.406 | 46.508 | 63.589 |
| hours | 13 to 16 | 136918 | 659 | 0.509 | 0.029 | 5.239 | 0.108 | 8.853 | 0.49 | 23.799 | 27.394 |
| hours | 17 to 19 | 83571 | 471 | 0.606 | 0.04 | 4.801 | 0.119 | 11.211 | 0.696 | 17.267 | 15.288 |
| hours | 20 and 21 | 31652 | 253 | 0.852 | 0.069 | 6.124 | 0.211 | 12.213 | 0.946 | 9.288 | 7.462 |
| hours | 5 to 8 | 139297 | 585 | 0.464 | 0.027 | 3.986 | 0.089 | 10.421 | 0.573 | 21.913 | 21.063 |
| hours | 9 to 12 | 124998 | 521 | 0.434 | 0.026 | 4.888 | 0.102 | 8.154 | 0.483 | 18.436 | 23.212 |
| hours | Night, 22 to 4 | 14776 | 244 | 1.78 | 0.166 | 9.707 | 0.375 | 15.507 | 1.331 | 9.025 | 5.5 |
| hours | Unknown | 382 | 6 | 2.162 | 2.121 | 5.81 | 1.622 | 27.123 | 20.572 | 0.272 | 0.082 |
| aim | Health | 5893 | 83 | 1.429 | 0.183 | 16.862 | 0.64 | 7.812 | 0.964 | 2.903 | 3.829 |
| aim | Other | 8682 | 71 | 0.85 | 0.134 | 6.9 | 0.407 | 11.012 | 1.654 | 2.507 | 2.273 |
| aim | Return home | 248938 | 1207 | 0.519 | 0.022 | 5.163 | 0.079 | 9.134 | 0.373 | 43.987 | 48.916 |
| aim | Shopping | 50675 | 125 | 0.265 | 0.03 | 3.495 | 0.125 | 7.049 | 0.782 | 4.554 | 6.712 |
| aim | Social and leisure | 40604 | 520 | 1.357 | 0.085 | 7.633 | 0.219 | 15.092 | 0.879 | 19.212 | 12.08 |
| aim | Study | 42724 | 152 | 0.378 | 0.039 | 3.817 | 0.134 | 9.011 | 0.884 | 5.455 | 6.156 |
| aim | Take or collect someone | 24891 | 57 | 0.245 | 0.038 | 4.648 | 0.223 | 5.015 | 0.76 | 2.087 | 4.418 |
| aim | Work | 109187 | 524 | 0.52 | 0.029 | 3.765 | 0.088 | 12.143 | 0.645 | 19.295 | 15.616 |
| day | Saturday | 202014 | 1344 | 0.713 | 0.034 | 6.004 | 0.108 | 10.619 | 0.484 | 49.339 | 46.428 |
| day | Weekday | 329580 | 1395 | 0.453 | 0.02 | 4.282 | 0.072 | 9.562 | 0.406 | 50.661 | 53.572 |
| place | Hidalgo | 3049 | 0 | 0 | 0 | 1.698 | 0.425 | 0 | 0 | 0 | 0.209 |
| place | Mexico City | 242825 | 1834 | 0.809 | 0.037 | 5.82 | 0.109 | 12.207 | 0.522 | 67.888 | 54.587 |
| place | State of Mexico | 285720 | 905 | 0.334 | 0.021 | 4.208 | 0.093 | 7.358 | 0.448 | 32.112 | 45.204 |

## Districts by socioeconomic level and transit penalty

| level_class | penalty_class | districts | trips | app_n | app_per_100 | app_se | taxi_per_100 | taxi_se | app_share_of_taxi | share_se |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 23 | 56787 | 56 | 0.114 | 0.02 | 4.03 | 0.25 | 2.835 | 0.518 |
| 1 | 2 | 22 | 50938 | 130 | 0.23 | 0.033 | 3.923 | 0.185 | 5.875 | 0.818 |
| 1 | 3 | 17 | 38485 | 89 | 0.26 | 0.042 | 4.954 | 0.206 | 5.244 | 0.819 |
| 2 | 1 | 20 | 47590 | 140 | 0.306 | 0.034 | 5.926 | 0.218 | 5.159 | 0.563 |
| 2 | 2 | 20 | 59483 | 279 | 0.494 | 0.045 | 5.978 | 0.18 | 8.271 | 0.724 |
| 2 | 3 | 22 | 57435 | 259 | 0.474 | 0.044 | 6.3 | 0.198 | 7.519 | 0.681 |
| 3 | 1 | 19 | 44905 | 256 | 0.574 | 0.058 | 5.932 | 0.223 | 9.673 | 0.905 |
| 3 | 2 | 20 | 59764 | 496 | 0.861 | 0.062 | 6.076 | 0.178 | 14.176 | 0.945 |
| 3 | 3 | 23 | 75893 | 911 | 1.285 | 0.074 | 6.467 | 0.173 | 19.87 | 1.051 |

## Comparison with the model of WP11

| item | survey_2017 | model_WP11 |
|---|---|---|
| App or platform fare relative to taxi fare | 1.263 | 1.065 |
| App or platform share of spending on taxi rides, % | 20.38 | 43.549 |
| Fall in the price index of rides at the observed share, sigma 1.5, % | 36.606 |  |
| Fall in the price index of rides at the observed share, sigma 2.5, % | 14.096 |  |
| Fall in the price index of rides at the observed share, sigma 5.0, % | 5.538 |  |

## Regressions

| model | term | est | se | lo | hi | n |
|---|---|---|---|---|---|---|
| App trips per 100 trips | level_2 | -0.015 | 0.092 | -0.165 | 0.136 | 490991 |
| App trips per 100 trips | level_3 | 0.353 | 0.1 | 0.189 | 0.517 | 490991 |
| App trips per 100 trips | level_4 | 1.06 | 0.132 | 0.844 | 1.277 | 490991 |
| App trips per 100 trips | lcentre | -0.346 | 0.032 | -0.399 | -0.293 | 490991 |
| App trips per 100 trips | sex_Women | 0.194 | 0.033 | 0.14 | 0.249 | 490991 |
| App trips per 100 trips | ages_30 to 44 | -0.161 | 0.061 | -0.261 | -0.061 | 490991 |
| App trips per 100 trips | ages_45 to 59 | -0.457 | 0.057 | -0.551 | -0.364 | 490991 |
| App trips per 100 trips | ages_6 to 17 | -0.461 | 0.057 | -0.556 | -0.366 | 490991 |
| App trips per 100 trips | ages_60 and over | -0.474 | 0.063 | -0.578 | -0.369 | 490991 |
| App trips per 100 trips | cars_No car | 0.036 | 0.047 | -0.042 | 0.113 | 490991 |
| App trips per 100 trips | aim_Other | -0.591 | 0.236 | -0.978 | -0.203 | 490991 |
| App trips per 100 trips | aim_Return home | -1.111 | 0.187 | -1.418 | -0.804 | 490991 |
| App trips per 100 trips | aim_Shopping | -1.176 | 0.19 | -1.488 | -0.864 | 490991 |
| App trips per 100 trips | aim_Social and leisure | -0.253 | 0.199 | -0.58 | 0.074 | 490991 |
| App trips per 100 trips | aim_Study | -0.917 | 0.195 | -1.237 | -0.597 | 490991 |
| App trips per 100 trips | aim_Take or collect someone | -1.235 | 0.188 | -1.543 | -0.926 | 490991 |
| App trips per 100 trips | aim_Work | -0.942 | 0.191 | -1.257 | -0.628 | 490991 |
| App trips per 100 trips | hours_17 to 19 | 0.092 | 0.049 | 0.012 | 0.172 | 490991 |
| App trips per 100 trips | hours_20 and 21 | 0.309 | 0.076 | 0.183 | 0.435 | 490991 |
| App trips per 100 trips | hours_5 to 8 | -0.036 | 0.045 | -0.11 | 0.038 | 490991 |
| App trips per 100 trips | hours_9 to 12 | -0.127 | 0.038 | -0.19 | -0.064 | 490991 |
| App trips per 100 trips | hours_Night, 22 to 4 | 1.326 | 0.176 | 1.036 | 1.615 | 490991 |
| App trips per 100 trips | day_Weekday | -0.158 | 0.034 | -0.214 | -0.103 | 490991 |
| App trips per 100 trips | const | 2.447 | 0.25 | 2.036 | 2.858 | 490991 |
| App trips per 100 trips, with transit penalty | level_2 | -0.016 | 0.092 | -0.166 | 0.135 | 490991 |
| App trips per 100 trips, with transit penalty | level_3 | 0.355 | 0.1 | 0.191 | 0.519 | 490991 |
| App trips per 100 trips, with transit penalty | level_4 | 1.055 | 0.131 | 0.839 | 1.271 | 490991 |
| App trips per 100 trips, with transit penalty | penalty | 0.051 | 0.015 | 0.027 | 0.075 | 490991 |
| App trips per 100 trips, with transit penalty | lcentre | -0.31 | 0.036 | -0.37 | -0.251 | 490991 |
| App trips per 100 trips, with transit penalty | sex_Women | 0.193 | 0.033 | 0.139 | 0.248 | 490991 |
| App trips per 100 trips, with transit penalty | ages_30 to 44 | -0.16 | 0.061 | -0.26 | -0.06 | 490991 |
| App trips per 100 trips, with transit penalty | ages_45 to 59 | -0.457 | 0.057 | -0.55 | -0.363 | 490991 |
| App trips per 100 trips, with transit penalty | ages_6 to 17 | -0.462 | 0.058 | -0.557 | -0.368 | 490991 |
| App trips per 100 trips, with transit penalty | ages_60 and over | -0.473 | 0.063 | -0.578 | -0.369 | 490991 |
| App trips per 100 trips, with transit penalty | cars_No car | 0.035 | 0.047 | -0.042 | 0.113 | 490991 |
| App trips per 100 trips, with transit penalty | aim_Other | -0.591 | 0.236 | -0.978 | -0.203 | 490991 |
| App trips per 100 trips, with transit penalty | aim_Return home | -1.107 | 0.187 | -1.414 | -0.8 | 490991 |
| App trips per 100 trips, with transit penalty | aim_Shopping | -1.176 | 0.19 | -1.488 | -0.864 | 490991 |
| App trips per 100 trips, with transit penalty | aim_Social and leisure | -0.253 | 0.199 | -0.58 | 0.074 | 490991 |
| App trips per 100 trips, with transit penalty | aim_Study | -0.916 | 0.194 | -1.236 | -0.596 | 490991 |
| App trips per 100 trips, with transit penalty | aim_Take or collect someone | -1.236 | 0.188 | -1.545 | -0.927 | 490991 |
| App trips per 100 trips, with transit penalty | aim_Work | -0.943 | 0.191 | -1.257 | -0.628 | 490991 |
| App trips per 100 trips, with transit penalty | hours_17 to 19 | 0.093 | 0.049 | 0.013 | 0.173 | 490991 |
| App trips per 100 trips, with transit penalty | hours_20 and 21 | 0.308 | 0.076 | 0.183 | 0.434 | 490991 |
| App trips per 100 trips, with transit penalty | hours_5 to 8 | -0.037 | 0.045 | -0.111 | 0.037 | 490991 |
| App trips per 100 trips, with transit penalty | hours_9 to 12 | -0.127 | 0.038 | -0.19 | -0.065 | 490991 |
| App trips per 100 trips, with transit penalty | hours_Night, 22 to 4 | 1.325 | 0.176 | 1.036 | 1.614 | 490991 |
| App trips per 100 trips, with transit penalty | day_Weekday | -0.159 | 0.034 | -0.215 | -0.103 | 490991 |
| App trips per 100 trips, with transit penalty | const | 2.353 | 0.254 | 1.936 | 2.77 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | level_2 | 2.319 | 0.483 | 1.524 | 3.114 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | level_3 | 3.998 | 0.499 | 3.178 | 4.819 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | level_4 | 4.139 | 0.541 | 3.248 | 5.029 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | penalty | 0.272 | 0.081 | 0.139 | 0.406 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | lcentre | -0.301 | 0.119 | -0.497 | -0.104 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | sex_Women | 2.542 | 0.104 | 2.371 | 2.714 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | ages_30 to 44 | -0.131 | 0.156 | -0.387 | 0.126 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | ages_45 to 59 | -0.001 | 0.162 | -0.267 | 0.266 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | ages_6 to 17 | -0.468 | 0.177 | -0.759 | -0.176 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | ages_60 and over | 1.653 | 0.242 | 1.254 | 2.052 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | cars_No car | 2.02 | 0.156 | 1.763 | 2.277 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | aim_Other | -10.576 | 0.788 | -11.872 | -9.28 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | aim_Return home | -12.901 | 0.661 | -13.988 | -11.815 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | aim_Shopping | -15.08 | 0.681 | -16.2 | -13.96 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | aim_Social and leisure | -9.712 | 0.698 | -10.86 | -8.565 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | aim_Study | -12.5 | 0.68 | -13.619 | -11.381 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | aim_Take or collect someone | -12.933 | 0.694 | -14.075 | -11.791 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | aim_Work | -13.101 | 0.678 | -14.216 | -11.986 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | hours_17 to 19 | -0.09 | 0.153 | -0.341 | 0.161 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | hours_20 and 21 | 1.597 | 0.252 | 1.182 | 2.012 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | hours_5 to 8 | -0.751 | 0.152 | -1.001 | -0.5 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | hours_9 to 12 | -0.86 | 0.146 | -1.1 | -0.62 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | hours_Night, 22 to 4 | 6.362 | 0.428 | 5.657 | 7.066 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | day_Weekday | -1.724 | 0.111 | -1.906 | -1.541 | 490991 |
| Trips by any taxi per 100 trips, with transit penalty | const | 14.671 | 0.939 | 13.127 | 16.215 | 490991 |
| App share of taxi trips, women and night | woman | -2.214 | 0.567 | -3.147 | -1.282 | 26836 |
| App share of taxi trips, women and night | night | 4.918 | 1.585 | 2.311 | 7.526 | 26836 |
| App share of taxi trips, women and night | woman_night | 1.135 | 1.913 | -2.011 | 4.282 | 26836 |
| App share of taxi trips, women and night | const | 11.279 | 0.549 | 10.375 | 12.182 | 26836 |
| App share of taxi trips, adjusted | woman | -2.046 | 0.557 | -2.962 | -1.13 | 26836 |
| App share of taxi trips, adjusted | night | 4.393 | 1.556 | 1.834 | 6.952 | 26836 |
| App share of taxi trips, adjusted | woman_night | 1.245 | 1.825 | -1.756 | 4.247 | 26836 |
| App share of taxi trips, adjusted | level_2 | -1.584 | 3.206 | -6.858 | 3.69 | 26836 |
| App share of taxi trips, adjusted | level_3 | 2.381 | 3.246 | -2.959 | 7.721 | 26836 |
| App share of taxi trips, adjusted | level_4 | 13.457 | 3.456 | 7.772 | 19.142 | 26836 |
| App share of taxi trips, adjusted | lcentre | -5.418 | 0.526 | -6.283 | -4.553 | 26836 |
| App share of taxi trips, adjusted | ages_30 to 44 | -1.981 | 0.967 | -3.571 | -0.39 | 26836 |
| App share of taxi trips, adjusted | ages_45 to 59 | -7.384 | 0.901 | -8.865 | -5.902 | 26836 |
| App share of taxi trips, adjusted | ages_6 to 17 | -8.06 | 0.962 | -9.642 | -6.479 | 26836 |
| App share of taxi trips, adjusted | ages_60 and over | -9.161 | 0.934 | -10.697 | -7.626 | 26836 |
| App share of taxi trips, adjusted | cars_No car | -4.558 | 0.752 | -5.796 | -3.32 | 26836 |
| App share of taxi trips, adjusted | aim_Other | 1.546 | 1.916 | -1.606 | 4.698 | 26836 |
| App share of taxi trips, adjusted | aim_Return home | -2.201 | 0.968 | -3.793 | -0.609 | 26836 |
| App share of taxi trips, adjusted | aim_Shopping | -3.034 | 1.227 | -5.053 | -1.015 | 26836 |
| App share of taxi trips, adjusted | aim_Social and leisure | 3.834 | 1.214 | 1.836 | 5.831 | 26836 |
| App share of taxi trips, adjusted | aim_Study | 0.458 | 1.368 | -1.792 | 2.708 | 26836 |
| App share of taxi trips, adjusted | aim_Take or collect someone | -5.004 | 1.222 | -7.015 | -2.994 | 26836 |
| App share of taxi trips, adjusted | aim_Work | 0.549 | 1.142 | -1.33 | 2.428 | 26836 |
| App share of taxi trips, adjusted | day_Weekday | -0.467 | 0.516 | -1.316 | 0.381 | 26836 |
| App share of taxi trips, adjusted | const | 31.579 | 3.835 | 25.271 | 37.888 | 26836 |
| Log cost of a taxi trip, not adjusted | app | 0.656 | 0.024 | 0.617 | 0.696 | 17137 |
| Log cost of a taxi trip | app | 0.234 | 0.015 | 0.209 | 0.259 | 17137 |
| Log cost of a taxi trip | lkm | 0.273 | 0.008 | 0.259 | 0.287 | 17137 |
| Log cost of a taxi trip | lmin | 0.537 | 0.01 | 0.521 | 0.554 | 17137 |
| Log cost of a taxi trip, by distance | app | 0.233 | 0.015 | 0.208 | 0.259 | 17137 |
| Log cost of a taxi trip, by distance | lkm | 0.275 | 0.009 | 0.26 | 0.289 | 17137 |
| Log cost of a taxi trip, by distance | lmin | 0.537 | 0.01 | 0.521 | 0.554 | 17137 |
| Log cost of a taxi trip, by distance | app_lkm | -0.012 | 0.018 | -0.042 | 0.018 | 17137 |

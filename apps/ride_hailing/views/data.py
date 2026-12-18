import streamlit as st

from rh_lib import footer, out

st.title("Data, method and limits")
st.markdown("""
The labour-market data come from INEGI's labour-force survey (ENOE): persons aged 15 and over in the 32 cities surveyed in every quarter of 2010–2019, about 5,000 per city and quarter. Passenger drivers
are workers in land passenger transport with a driver's occupation; the survey does not separate taxis, buses and app drivers. The app-driver proxy counts passenger drivers with 12 or more years of
schooling, plus persons whose second job is passenger driving, because app drivers are more educated than other drivers and often drive part time.

Formal and informal employment follow INEGI's classification in the survey. A job is informal if it gives no access to social security, or if it is in an unregistered household business, which for
the self-employed is identified mainly by the absence of accounting records. Until the reform in force from 2025, an app driver worked on their own account without social security and is classified as
informal, so a move from a formal job into app driving is a move from formal to informal employment.

Effects are estimated with the imputation estimator of Borusyak, Jaravel and Spiess (2024). Intervals are 90% intervals from a bootstrap over cities (999 draws). Randomisation p-values reassign launch
dates between cities at random. Outcomes, decision rules and robustness checks were fixed in a pre-analysis plan. The origin of new drivers, the earnings bounds, the diagnostics for formal employment and the
check of entries against job start dates and the survey-matched
demand elasticity were added after the main estimates had been seen. So were the checks with internet searches and the analyses of entries that last, previous jobs and second jobs. The plan and its four
addenda are dated in the public repository and are not registered with a third party. Intervals of secondary and added analyses are not adjusted for their number.

The model is a static general equilibrium of a small open economy with formal, informal, taxi and platform employment. Employment shares and relative earnings are those of the survey's cities in the year
before the first entry. Several parameters are assumptions, among them the substitution between taxis and platform rides, licence rents, vehicle costs and the cost of intermediation.

Searches for the platform and for its delivery service by state (Google Trends, share of all searches in the state) were added after the estimates. They are used to check the launch dates and to remove the
period in which delivery was present. Across entered cities they do not predict the effect of entry on the proxy, so they say nothing about differences in the size of the platform.

People are followed for up to five quarters, because each dwelling is visited five times, and those who move are lost. Pay before and after a move into driving is known for 53% of the people who left a job, so
changes in pay are reported in the paper as indicative only.

The estimates compare cities and miss effects common to all of them. The order of entry was a choice of the company and of state governments; the tests before entry support the comparison for drivers and
reject it for formal employment. The model leaves out congestion, accidents, pollution, safety, access to jobs and inequality between individuals.
""")
st.subheader("Model parameters")
st.dataframe(out("calibration")[["description", "value", "basis"]], width="stretch", hide_index=True)
st.markdown("Paper, plan, theory and code: [wanderdata/devtheory](https://github.com/wanderdata/devtheory/tree/main/papers/WP11_ride_hailing).")
footer()

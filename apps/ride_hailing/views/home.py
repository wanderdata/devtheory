import streamlit as st

from rh_lib import ci, footer, num, out

st.title("A ride-hailing platform in a dual economy: model and evidence from Mexican cities")
st.markdown("Paul Wander · Division of Production, Productivity and Management, UN-ECLAC · working paper, version 0.4, 17 December 2026")
st.markdown(
    "This dashboard presents a general-equilibrium model of what a ride-hailing platform does to the variables relevant for "
    "economic development, and tests of its labour-market side with the arrival of the platform in 24 of 32 Mexican cities between 2013 "
    "and 2019. The tests were written down before the estimates were computed. Analyses added later are marked.")

e = out("estimates").set_index("outcome")
m = out("model_main").set_index("shock")
s = out("origin_shares").set_index("origin")
o = out("origins").set_index("flow")
hs = out("histories_shares").set_index("part")
c, tr, tc = hs.loc["c3_in_F"], hs.loc["in_tradF"], hs.loc["c3_in_tradF"]
sr = out("search_robustness")
nd = sr[sr["spec"].str.startswith("3a") & (sr["outcome"] == "driver")].iloc[0]


def pct(r):
    return f"{100 * r['share_additional']:.0f}% ({100 * r['lo']:.0f}% to {100 * r['hi']:.0f}%)"


w = out("earnings").set_index("outcome")
v = out("model_sensitivity")
sig = v[v["parameter"].str.startswith("Substitution")].set_index("value")["welfare_per_job"]
d, f, g = e.loc["driver"], m.loc["Foreign platform"], m.loc["Foreign platform, survey-matched demand"]
dom = m.loc["Domestic platform"]
bottom = w.loc["driver_lnw, extra non-reporters all from the bottom"]

c1, c2 = st.columns(2)
with c1:
    st.subheader("Evidence from the survey")
    st.markdown(
        f"Entry raised the number of passenger drivers by {num(d['est'])} percentage points of the population aged 15 and over (90% interval "
        f"{ci(d)}), or {100 * d['est'] / d['base']:.0f}% of the base of {num(d['base'])}. The share of drivers with at least 12 years of schooling "
        f"rose by {num(e.loc['driver_ed12', 'est'], 1)} points ({ci(e.loc['driver_ed12'], 1)}). Without the quarters in which the platform's delivery service "
        f"was also present, the effect on drivers is {num(nd['est'])} ({ci(nd)}).")
    st.markdown(
        f"Mean hourly earnings of drivers did not fall: the estimate is {num(e.loc['driver_lnw', 'est'])} log points "
        f"({ci(e.loc['driver_lnw'])}). Fewer drivers reported their earnings after entry. If all the additional non-reporters had low "
        f"earnings, the interval would be {ci(bottom)}.")
    st.markdown(
        f"Of the additional recorded entries into driving, {100 * s.loc['F', 'share_additional_entries']:.0f}% came directly from formal jobs "
        f"({100 * s.loc['F', 'lo']:.0f}% to {100 * s.loc['F', 'hi']:.0f}%), and {100 * c['share_additional']:.0f}% ({100 * c['lo']:.0f}% to {100 * c['hi']:.0f}%) when only people still "
        f"driving in the next quarter are counted. Exits to formal jobs also rose, and the net flow from formal jobs was "
        f"{num(o.loc['net_F', 'est'])} per 1,000 persons and quarter ({ci(o.loc['net_F'])}). "
        "Part of the recorded moves are occupation-coding errors. "
        f"Formal jobs in agriculture, mining and manufacturing supplied {pct(tr)} of the additional recorded entrants who had a job, and {pct(tc)} of those still driving in the next quarter.")
    st.markdown(
        f"No effect on total employment ({num(e.loc['emp', 'est'])} points, {ci(e.loc['emp'])}) or on the employment of women is detected; the sample "
        f"could detect changes of {num(e.loc['emp', 'mde'], 1)} and {num(e.loc['emp_women', 'mde'], 1)} points. The effect on formal employment is "
        "not identified, because formal employment was already growing faster in the cities the platform entered. Total and women's employment were also somewhat "
        "higher in those cities two and three years before entry.")
with c2:
    st.subheader("Results from the model")
    st.markdown(
        f"One full-time platform job raises welfare by the equivalent of {num(f['welfare_per_job'], 1)} annual formal wages in the baseline calibration and by "
        f"{num(g['welfare_per_job'], 1)} in a variant matched to the survey. Riders gain {num(g['ride_gain_per_job'], 1)} to {num(f['ride_gain_per_job'], 1)}, "
        f"part of it from holders of taxi licences, whose rents disappear. The result depends on how closely riders substitute between taxis and the platform: "
        f"it is {num(sig.max(), 1)} if they are poor substitutes and {num(sig.min(), 1)} if they are close ones.")
    st.markdown(
        f"Payments abroad are {num(f['leaves_country_per_job'])} wages per job. With a domestic owner and the same costs they would be "
        f"{num(dom['leaves_country_per_job'])}, and welfare would be higher by {num(dom['welfare_per_job'] - f['welfare_per_job'])}, if the platform's profit is 5% of the "
        "fare as assumed. The gain from domestic ownership rises in proportion to that margin, which is not public.")
    st.markdown(
        "The platform has no learning or exports of its own, so its contribution is a change in the level of income and not in its growth. In the model "
        "tradable employment rises because payments abroad and vehicles have to be financed with tradables, which is a cost of the service.")

st.subheader("Main limits")
st.markdown(
    "The company and state governments chose where the platform entered, and only eight cities serve as comparison throughout. Passing the tests before entry does not prove that trends were parallel: a drift slightly "
    "faster than the largest seen before entry would make the effect on drivers indistinguishable from zero (page 7). App drivers are not observed in the survey, and internet searches do not confirm the differences between cities in the proxy used "
    "for them. App taxis cost more than other taxis in 2017 in Mexico City (page 8), so the gain to riders is not a lower fare. The welfare results depend on an assumed substitution between taxis and platform rides. Several analyses were added after earlier results had been seen.")
st.subheader("Verdicts on the pre-specified hypotheses")
t = e[e["role"] == "primary"].reset_index()
text = {"H1": "Entry raises the number of passenger drivers", "H2": "Entry raises the share of drivers with 12+ years of schooling",
        "H3": "Entry lowers hourly earnings of drivers", "H4": "Entry reduces formal employment", "H5": "Entry raises the employment rate",
        "H6": "Entry raises the employment rate of women"}
t["proposition"] = t["proposition"].map({"P55": "H1", "P56": "H2", "P57": "H3", "P58": "H4", "P59": "H5", "P60": "H6"})  # register codes to the paper's labels
t["Statement"] = t["proposition"].map(text)
t["Estimate (90% interval)"] = [f"{num(r['est'])} ({ci(r)})" for _, r in t.iterrows()]
st.dataframe(t[["proposition", "Statement", "Estimate (90% interval)", "verdict"]].rename(columns={"proposition": "Hypothesis", "verdict": "Verdict"}),
             width="stretch", hide_index=True)
st.caption("Estimates in percentage points, except H3 in log points. Decision rules are in the pre-analysis plan.")
footer()

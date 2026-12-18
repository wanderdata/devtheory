import plotly.graph_objects as go
import streamlit as st

from rh_lib import BLUE, INK, ORANGE, base_layout, ci, footer, interval_trace, num, out, show

st.title("Where new drivers came from")
o, s = out("origins").set_index("flow"), out("origin_shares").set_index("origin")
a, b, n = o.loc["in_all"], o.loc["out_all"], o.loc["net_all"]
st.markdown(
    f"ENOE interviews the same dwellings in five consecutive quarters, so it is possible to see what people did in the quarter before they started driving. Entry of the platform raised "
    f"entries into passenger driving by {num(a['est'])} per 1,000 persons aged 15 and over and quarter ({ci(a)}), from a base of {num(a['base'])}, and exits by {num(b['est'])} ({ci(b)}). "
    f"Formal jobs supplied {100 * s.loc['F', 'share_additional_entries']:.0f}% of the additional entries ({100 * s.loc['F', 'lo']:.0f}% to {100 * s.loc['F', 'hi']:.0f}%), close to their share before the platform "
    f"({100 * s.loc['F', 'share_base_entries']:.0f}%), but exits to formal jobs rose almost as much. App driving in this period is informal work in the survey's classification (no social security, own account), "
    f"so an entry from a formal job is a move from formal to informal employment. This analysis was specified after the main estimates had been seen.")
LAB = {"F": "Formal job", "I": "Informal job", "U": "Unemployed", "N": "Out of the labour force"}
fig = go.Figure()
for k, t, c, m in (("in", "Entries, by origin", BLUE, "circle"), ("out", "Exits, by destination", ORANGE, "square"), ("net", "Net", INK, "diamond")):
    r = o.loc[[f"{k}_{x}" for x in LAB]]
    off = {"in": -0.2, "out": 0, "net": 0.2}[k]
    fig.add_trace(interval_trace([i + off for i in range(4)], r["est"], r["lo"], r["hi"], t, c, m, horizontal=True))
base_layout(fig, xtitle="effect of entry, persons per 1,000 aged 15+ and quarter", height=430)
fig.update_yaxes(tickvals=list(range(4)), ticktext=list(LAB.values()), range=[3.5, -0.5], zeroline=False)
fig.update_xaxes(zeroline=True, zerolinecolor=INK, zerolinewidth=1)
show(fig, o.reset_index().round(3), key="or", caption="Mean effect over the first twelve full quarters, 90% intervals. Pre-trend intervals include zero for all entries and exits, and exclude zero for the net flow in "
     "total and from formal jobs, so the net estimates are less secure. Coding errors in occupation create moves in both directions; the comparison removes the part that does not change.")
z = out("origins_tenure").set_index("flow")
f = z.loc["rin_F"]
st.markdown(
    f"Occupation-coding errors are recorded as moves and rise with the number of drivers, so the flows above overstate turnover. Between a fourth and a first quarter the survey also asks when the "
    f"current job began. Counting only entries into jobs begun in the current or the previous year, the effect is {num(z.loc['rin_all', 'est'])} per 1,000 ({ci(z.loc['rin_all'])}) from a base of "
    f"{num(z.loc['rin_all', 'base'])}, and formal jobs supply {100 * f['share_additional']:.0f}% of the additional entries ({100 * f['share_lo']:.0f}% to {100 * f['share_hi']:.0f}%).")
st.subheader("Entries that last, previous jobs and second jobs (added later)")
h = out("histories_shares").set_index(["analysis", "part"])
g = out("histories_effects").set_index("variable")
pct = lambda r: f"{100 * r['share_additional']:.0f}% ({100 * r['lo']:.0f}% to {100 * r['hi']:.0f}%)"
c3, c4 = h.loc[("confirmed entries", "c3_in_F")], h.loc[("entries, two quarters before and after", "c4_in_F")]
st.markdown(
    f"About half of the recorded entries are not followed by a second quarter of driving; they are coding errors or short spells. Counting only people who are still driving in the next quarter, formal jobs "
    f"supply {pct(c3)} of the additional entries, and {pct(c4)} when two quarters are required before and after. The share of formal workers in the population before entry was "
    f"{100 * c3['weight_before']:.0f}%.")
IND = {"tradF": "Tradables, formal", "tradI": "Tradables, informal", "constr": "Construction", "trade": "Trade", "transp": "Transport and storage", "serv": "Other services"}
fig = go.Figure()
for a, pre, t, c, m, off in (("entries by previous industry", "in_", "Recorded entries", BLUE, "circle", -0.15),
                             ("confirmed entries by previous industry", "c3_in_", "Confirmed entries", ORANGE, "square", 0.15)):
    r = 100 * h.loc[[(a, pre + x) for x in IND], ["share_additional", "lo", "hi"]].astype(float)
    fig.add_trace(interval_trace([i + off for i in range(len(IND))], r["share_additional"], r["lo"], r["hi"], t, c, m, horizontal=True))
w = 100 * h.loc[[("entries by previous industry", "in_" + x) for x in IND], "weight_before"].astype(float)
fig.add_trace(go.Scatter(x=w, y=list(range(len(IND))), mode="markers", name="Share of employment before entry", marker=dict(size=11, color=INK, symbol="line-ns-open", line=dict(width=2))))
base_layout(fig, xtitle="% of the additional entrants who had a job", height=430)
fig.update_yaxes(tickvals=list(range(len(IND))), ticktext=list(IND.values()), range=[len(IND) - 0.5, -0.5], zeroline=False)
fig.update_xaxes(zeroline=True, zerolinecolor=INK, zerolinewidth=1)
show(fig, h.reset_index().round(3), key="ind", caption="Industry of the job held in the quarter before driving, 90% intervals. Tradables are agriculture, mining and manufacturing.")
k = h.loc[("entries into any driving from a formal job", "any_F_keep_second")]
st.markdown(
    f"Passenger driving as a second job rose by {num(g.loc['second', 'est'])} points of the population ({ci(g.loc['second'])}), most of it among people with a formal main job. Of the additional entrants from formal "
    f"jobs into driving as a main or second job, {pct(k)} kept a formal main job and drove besides it. Entry did not change the share of people who can be followed between interviews "
    f"({num(g.loc['link_all', 'est'], 1)} points, {ci(g.loc['link_all'], 1)}).")
footer()

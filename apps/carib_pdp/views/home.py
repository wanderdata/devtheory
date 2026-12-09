import streamlit as st

from carib_lib import FUNDER_COLOURS, FUNDERS, REPO, footer, headline, profile, show, stacked_h, word

h = headline()
st.title("Productive development policy initiatives in the Caribbean, 2021–2026: a first inventory")
st.markdown("Paul Wander · Division of Production, Productivity and Management, UN-ECLAC")
st.markdown(
    f"The inventory records the programmes, funds, incentive regimes and coordination initiatives aimed at firms or "
    f"producers that public and regional bodies ran or financed in {h['countries_with_records']} Caribbean countries "
    f"at any time between January 2021 and December 2026, together with programmes of regional bodies and those run "
    f"directly by development banks and donors. It contains {h['records']} initiatives. Each value was taken from a "
    "source opened during the search, and every search is logged, including those that found nothing. The records "
    "have not yet been reviewed by the governments concerned, so the inventory should be read as a first inventory "
    "rather than a census, and counts as numbers of initiatives rather than amounts spent.")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Initiatives", h["records"])
c2.metric("Financed by development banks and donors", f"{h['donor_share_pct']:.1f}%",
          help="Share of initiatives whose main funder is known.")
c3.metric("Budget amount found", f"{h['info_budget_found_pct']:.1f}%",
          help="Share of initiatives for which a budget is applicable (tax incentives and regulations excluded).")
c4.metric("With a published evaluation or monitoring report", h["evaluation_found"])

st.subheader("Main results")
st.markdown(
    f"Domestic public budgets finance {h['domestic_public']} of the {h['records']} initiatives, development banks "
    f"and donors {h['dfi_donor']} and regional bodies {h['regional_body']}; the main funder was not established for "
    f"{h['not_found']}. Among initiatives with a known funder, development banks and donors finance "
    f"{h['donor_share_pct']:.1f} percent ({h['donor_or_regional_share_pct']:.1f} percent with regional bodies), and "
    f"half or more in {word(h['half_n'])} countries. This share is a lower bound: the loans, guarantees and fund "
    "investments of IDB Invest, the IFC and Proparco through private intermediaries were searched country by "
    "country, but those of other development finance institutions are included only where they were found.")
st.markdown(
    f"The initiatives are dispersed across institutions: the {h['frag_initiatives']} run by national and regional "
    f"bodies belong to {h['frag_bodies']} bodies, {h['frag_single']} of which run a single initiative. "
    f"Of all initiatives, {h['lv_national']} are run by national bodies, {h['lv_subnational']} by subnational governments, "
    f"{h['lv_regional']} by regional bodies and {h['lv_external']} directly by development banks and donors. A budget "
    f"amount was found for {h['info_budget_found']} of the {h['info_budget_applicable']} initiatives with a budget "
    f"line, and a published evaluation or monitoring report for {h['evaluation_found']}; neither of the two reports "
    "found contains a causal estimate of effects.")

st.subheader("Initiatives by country and main source of finance")
p = profile().copy()
p["Domestic public budget"] = p["domestic_public"]
p["Regional body"] = p["regional_body"]
p["Development bank or donor"] = p["dfi_donor"]
p["Private or not found"] = p["private"] + p["not_found"]
p["label"] = p["name"]
fig = stacked_h(p, "label", FUNDERS, FUNDER_COLOURS, "number of initiatives")
show(fig, p[["name", "production_type", "records"] + FUNDERS],
     caption="Countries grouped by production type, as in the report; regional bodies: programmes covering more "
             "than one country. Counts of initiatives, not amounts.", key="home_countries")

st.info("Every initiative, with its source, can be consulted in the initiative explorer. The records have not yet "
        "been reviewed by the governments concerned; corrections and missing initiatives are welcome. The records, "
        f"sources and search logs are kept at {REPO}.")
footer()

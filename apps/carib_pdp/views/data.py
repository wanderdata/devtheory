import streamlit as st

from carib_lib import REPO, footer, headline

h = headline()
st.title("Data and method")
st.markdown(f"""
The inventory was built with the Deep Research on a Loop (DRIL) method: one research instrument applied to each unit
in a fixed list, with every value taken from a source opened during the search, every search recorded, and every
correction kept as a new version of the record. The protocol, codebook, records and search logs are at
[{REPO.replace('https://', '')}]({REPO}).

Unit of observation. An initiative (programme, instrument, fund, tax incentive regime or coordination initiative) run
or financed by a public or regional body, aimed at firms or producers, and active at some point between January 2021
and December 2026. Development bank and donor programmes are included whether a national body or the donor runs them,
as are loans, guarantees and fund investments through private financial intermediaries. Plans and strategies without
an instrument of their own, and technical cooperation that only builds an agency's own capacity, are excluded.

Coverage. Sixteen countries grouped by production type as in the accompanying report (resource and energy; tourism and
services; mixed; other Caribbean), regional bodies, and 21 development banks and donors. Searches were organised by
institution: 14 institutional roles were resolved to current bodies in each country before initiatives were searched.

Classification. One main field of action (the ten fields and two foundations of ECLAC's framework), one main
instrument, a target sector, the level of the body that runs the initiative, and the main funder. Lender groups for
development banks and donors follow the first funder named.

Information grades. A: confirmed by an official source dated 2021 or later; B: development bank or donor documents;
C: press or other secondary sources only ({h['confidence_C']} records).

Limits. The inventory counts initiatives, not money, and reflects what is published: governments that publish more,
and in English, are better covered. The share of external finance is a lower bound. Budgets are recorded as published,
in local currency, for about a third of initiatives with a budget line, and any analysis of them is preliminary. The
records have not yet been reviewed by the governments concerned. The initiative explorer shows every record with its
source so that governments and other readers can check them; corrections and missing initiatives will be added as new
versions of the records.
""")
footer()

import streamlit as st

from carib_lib import FUNDERS, TYPES, esc, footer, load, register_enabled, show, table, treemap

st.title("Initiative explorer")
if not register_enabled():
    st.info("The register of individual initiatives will be published after governments have reviewed their records.")
    st.stop()
st.warning("The records below have not yet been reviewed by the governments concerned. Each value comes from the "
           "source linked in the record; corrections and missing initiatives are welcome.")

r = load("register").fillna("")
countries = list(r.drop_duplicates("country").assign(
    _o=lambda d: d["production_type"].map({t: i for i, t in enumerate(TYPES)})).sort_values(["_o", "country"])["country"])
sectors = list(dict.fromkeys(r.sort_values("sector")["sector_label"]))
c1, c2, c3, c4 = st.columns(4)
sel_c = c1.multiselect("Country", countries, placeholder="All countries", key="ex_country")
sel_s = c2.multiselect("Target sector", sectors, placeholder="All sectors", key="ex_sector")
sel_f = c3.multiselect("Field of action", sorted(r["field_label"].unique()), placeholder="All fields", key="ex_field")
sel_u = c4.multiselect("Main funder", FUNDERS, placeholder="All funders", key="ex_funder")
q = st.text_input("Search names, institutions and notes", key="ex_q")

x = r
for col, sel in (("country", sel_c), ("sector_label", sel_s), ("field_label", sel_f), ("funder_group", sel_u)):
    if sel:
        x = x[x[col].isin(sel)]
if q:
    m = x[["initiative_name", "lead_institution", "funder_name", "notes"]].apply(
        lambda s: s.str.contains(q, case=False, regex=False)).any(axis=1)
    x = x[m]

known = (x["main_funder"] != "NF").sum()
donor = (x["main_funder"] == "dfi_donor").sum()
m1, m2, m3, m4 = st.columns(4)
m1.metric("Initiatives", len(x))
m2.metric("Financed by development banks and donors", f"{100 * donor / known:.1f}%" if known else "–",
          help="Share of initiatives in the selection whose main funder is known.")
m3.metric("Bodies running them", x.loc[~x["entity_id"].str.startswith("DON-"), "entity_id"].nunique())
m4.metric("Budget amount published", int((~x["budget_amount"].isin(["NA", "NF", ""])).sum()))
if x.empty:
    st.info("No initiative matches the selection.")
    footer()
    st.stop()

t = x.assign(n=1, donor=(x["main_funder"] == "dfi_donor").astype(int), known=(x["main_funder"] != "NF").astype(int))
fig = treemap(t, ["field_label", "instrument_group"], "n", colour=("donor", "known"), colourbar="Donor-<br>financed",
              height=420)
show(fig, None, caption="Initiatives in the selection by field of action and main instrument; colour: percent "
     "financed by development banks and donors.", key="ex_treemap")

st.subheader("Initiatives in the selection")
cols = {"country": "Country", "initiative_name": "Initiative", "lead_institution": "Lead institution",
        "field_label": "Field of action", "instrument_group": "Instrument", "sector_label": "Target sector",
        "funder_group": "Main funder", "funder_name": "Funder named", "start_year": "Start", "status": "Status",
        "confidence": "Grade", "source_url": "Source"}
st.dataframe(x[list(cols)].rename(columns=cols), hide_index=True, width="stretch", height=420,
             column_config={"Source": st.column_config.LinkColumn("Source", display_text="open")})
st.download_button("Download the selection (CSV)", x.drop(columns=["production_type"]).to_csv(index=False),
                   file_name="caribbean_pdp_initiatives.csv", mime="text/csv")

st.subheader("Record details")
pick = st.selectbox("Initiative", list(x["record_id"] + " · " + x["initiative_name"]), key="ex_pick")
d = x[x["record_id"] == pick.split(" · ")[0]].iloc[0]
budget = ("not applicable" if d["budget_amount"] == "NA" else "not found" if d["budget_amount"] == "NF" else
          f"{d['budget_currency']} {float(d['budget_amount']):,.0f} ({d['budget_basis'].replace('_', ' ')}, "
          f"{d['budget_year']}; preliminary, as published)")
st.markdown(f"#### {esc(d['initiative_name'])}")
table_rows = [("Country", d["country"]), ("Lead institution", d["lead_institution"]),
              ("Body in the inventory", f"{d['entity_name']} ({d['entity_id']})"),
              ("Field of action", d["field_label"]), ("Instrument", f"{d['instrument_group']} ({d['instrument_type']})"),
              ("Target sector", d["sector_label"]), ("Level", d["level"].capitalize()),
              ("Main funder", f"{d['funder_group']}: {d['funder_name'] or 'not named'}"),
              ("Start year", d["start_year"]), ("Status", d["status"].capitalize()), ("Budget", budget),
              ("Evaluation", d["evaluation"].replace("_", " ").capitalize()),
              ("Source", f"{d['source_url']} ({d['source_type'].replace('_', ' ')}, accessed {d['source_accessed']})"),
              ("Information grade", d["confidence"]), ("Record", f"{d['record_id']}, version {d['record_version']}")]
import pandas as pd  # noqa: E402
table(pd.DataFrame(table_rows, columns=["item", "value"]))
if d["notes"]:
    st.markdown("Notes from the record")
    st.caption(esc(d["notes"]))
footer()

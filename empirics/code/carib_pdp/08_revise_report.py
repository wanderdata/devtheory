"""Step 08 (run by hand): fourth revision of the report, on Draft 4 (output of step 07).

    python empirics/code/carib_pdp/08_revise_report.py DRAFT4_TRACKED.docx TRACKED5.docx CLEAN5.docx

Changes agreed with the author after an anticipated review from the Division's perspective
(D-081), in his order of priority: (1) a recommendations section with a table by field of
action; (2) the inventory presented as confirming the diagnosis of small, fragmented, weakly
linked and unevaluated efforts, with the breadth of its scope and examples; (3) a definition of
"fiscally light"; (4) the territorial foundation read through the principle of subsidiarity;
(5) candidate driving sectors by production type (new table 3); (6) clusters and productive
articulation; (7) a note on the method and a request for validation by governments; (8) the
Division's institutional position and an executive summary; (9) internationalization through
existing agreements; (10) smaller points. All edits are tracked under the author's name.
"""
import importlib.util
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("rev07", HERE / "07_revise_report.py")
R7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R7)
M, W = R7.M, R7.W
M.AUTHOR, M.DATE = "Paul Wander", "2026-12-01T23:00:00Z"
GEO = R7.GEO
INV = "(ECLAC, 2026d)"
REC = "ECLAC, 2025c"

# Fragmentation of the toolkit, from the summary tables of wanderdata/CaribbeanPDP (inputs/dril/fragmentation.csv):
# initiatives run by national and regional bodies (excluding those run directly by donors), the
# number of distinct bodies running them, and how many of those run a single initiative.
N, w = R7.N, R7.w
FRAG = dict(initiatives=N["frag_initiatives"], bodies=N["frag_bodies"], single=N["frag_single"])


def E(root, start, old, new, ids):
    R7.edit(root, start, old, new, ids)


def P(text, ids, like):
    return R7.body_para(text, ids, like)


def H(text, ids, like):
    return R7.heading_para(text, ids, like)


def table(rows, cols, widths, ids):
    t = M.word_table(pd.DataFrame(rows, columns=cols), ids, "0", first_cols=1, size=16)
    return R7.shape_table(t, widths, set(range(len(cols))), top=True)


def label_block(label, title, unit, ids):
    return M.heading_block(dict(label=label, title=title, unit=unit), ids)


def notes(source, note, ids):
    return M.notes_block(dict(source=source, notes=[("Note", note)] if note else []), ids)


# ------------------------------------------------------------------ (2) inventory confirms the diagnosis
def diagnosis(body, ids):
    E(body, "Existing PDP efforts in the region have been assessed", "The inventory in section 5 allows some of these "
      "judgements to be checked for the Caribbean. It supports the assessment of evaluation, since a published "
      f"evaluation or monitoring report was found for {N['evaluation_found']} of the {N['records']} initiatives in force, and that of centralism, since "
      f"{N['lv_national']} are run by national bodies, {N['lv_subnational']} by subnational governments and {N['lv_regional']} by regional bodies. On continuity the "
      f"evidence is indirect: in {w(N['half_n'])} countries half or more of the initiatives are financed by development banks and "
      "donors, whose programmes have fixed end dates (ECLAC, 2026d).",
      "The inventory in section 5 supports these judgements for the Caribbean. Initiatives are numerous, in part "
      "because the scope of the inventory is wide, but they are spread across many bodies: the "
      f"{FRAG['initiatives']} initiatives run by national and regional bodies belong to {FRAG['bodies']} of them, and "
      f"{FRAG['single']} of these run a single initiative. They are weakly linked ({N['f_foundations']} articulation or governance "
      f"initiatives), centralist ({N['lv_national']} are run by national bodies, {N['lv_subnational']} by subnational governments and {N['lv_regional']} by regional "
      f"bodies), largely unevaluated ({N['evaluation_found']} with any published monitoring or evaluation report) and, in {w(N['half_n'])} countries, "
      "financed half or more by development banks and donors whose programmes have fixed end dates "
      f"{INV}.", ids)
    E(body, f"The inventory contains {N['records']} initiatives:", "a range that reflects how much each government publishes as "
      "well as how many programmes it runs (section 5.9).",
      "a range that reflects how much each government publishes as well as how many programmes it runs (section 5.9). "
      "The total reflects the breadth of the definition, which covers any programme, fund, incentive regime or "
      "coordination initiative aimed at firms or producers, from hotel incentive regimes and a regional credit "
      "guarantee scheme to agricultural extension services and a fly-fishing support scheme. Most initiatives are "
      f"small in organizational terms: the {FRAG['initiatives']} run by national and regional bodies belong to "
      f"{FRAG['bodies']} bodies, and {FRAG['single']} of these run only one.", ids)
    E(body, "The first inventory of the initiatives in force qualifies", "The first inventory of the initiatives in force "
      "qualifies the assessment that PDP efforts in the region are marginal (ECLAC, 2025c). The Caribbean has a "
      f"substantial number of initiatives, {N['records']} in {N['countries_with_records']} countries and regional bodies, but few in the fields that would "
      f"change its productive structure, little published information on what they cost and achieve, and, in {w(N['half_n'])} "
      "countries, half or more of them financed by development banks and donors (ECLAC, 2026d).",
      "The inventory confirms the assessment that PDP efforts in the region are marginal (ECLAC, 2025c), and shows "
      f"what that means in the Caribbean. The count of {N['records']} initiatives in {N['countries_with_records']} countries and regional bodies is large "
      "partly because the scope is wide. It includes any programme, fund, incentive regime or coordination initiative "
      "aimed at firms or producers and active since 2021, which covers instruments as different as hotel incentive "
      "regimes under tourism development acts, the Eastern Caribbean partial credit guarantee scheme, a Cuban special "
      "development zone, agricultural extension services in Dominica, hospitality apprenticeships in Grenada, a "
      "tourism linkages network in Jamaica and a fly-fishing support scheme in The Bahamas. Many are single-agency "
      f"programmes of modest scale: the {FRAG['initiatives']} initiatives run by national and regional bodies belong "
      f"to {FRAG['bodies']} of them, and {FRAG['single']} of these run only one. Taken together, the toolkit is "
      "fragmented, concentrated in finance, firm support and tax incentives, weakly linked through coordination or "
      f"articulation instruments ({N['f_foundations']} initiatives), dependent on donor cycles in several countries, and almost entirely "
      f"unevaluated, with {N['evaluation_found']} of {N['records']} initiatives having any published monitoring or evaluation report {INV}. "
      f"Tax incentives show the same pattern: the {N['i_Tax incentives']} regimes appear in {w(N['tax_fields'])} "
      f"different fields of action, most of them as general investment regimes ({N['inv_tax']}), but only "
      f"{w(N['tax_sti'])}, the research and development allowance of Trinidad and Tobago, has research and "
      "development as its main purpose.", ids)
    E(body, "The inventory confirms the assessment that PDP efforts", "becomes a set of specific choices:",
      "becomes a set of specific choices, set out in section 6:", ids)


# ------------------------------------------------------------------ (3) fiscally light
def fiscal(body, ids):
    E(body, "This history sets the first design rule", "Caribbean PDPs must be fiscally light or fiscally neutral, at "
      "least initially.",
      "Caribbean PDPs must be fiscally light, at least initially. A fiscally light PDP is one whose net cost to the "
      "budget is small relative to the fiscal space available when it is adopted, and whose cost is made visible. In "
      "practice this means reallocating existing spending before adding to it, converting existing tax incentives "
      "into conditional ones, using regulation, public procurement and the balance sheets of development banks (with "
      "guarantees recorded as contingent liabilities), pooling fixed costs at the regional level, and starting with "
      "pilots that carry stop rules. A fiscally light design is a way to scale up PDPs within the fiscal constraint, "
      "not a reason to do less.", ids)


# ------------------------------------------------------------------ (4) subsidiarity
def subsidiarity(body, ids):
    E(body, "Note: In this paper, the territorial approach", "In this paper, the territorial approach shown at the base "
      "of Figure 1, and the fourth feature above, are read as a principle of deciding at the appropriate level. Some "
      "policy functions need the scale of a region to work, others belong with local decision makers, and the levels "
      "have to be articulated (see Section 2.2).",
      "The territorial foundation of the framework is read here through the principle of subsidiarity: each function "
      "is assigned to the lowest level of government that can perform it efficiently, given economies of scale, "
      "spillovers across jurisdictions and the information advantages of local actors (Oates, 1972). In small island "
      "States, economies of scale push many functions up to the regional level, while the information advantages of "
      "local actors keep place-based articulation (clusters, destination management, extension services) at the "
      "national and local levels, including in territories such as Tobago, the Family Islands of The Bahamas, "
      "Guyana's regions and Jamaica's parishes (see section 2.2).", ids)
    E(body, "The framework places a territorial approach", "The underlying rule is to match each policy instrument to the "
      "level best placed to deliver it, and to articulate the levels with one another.",
      "The underlying rule is subsidiarity: each instrument is assigned to the lowest level of government that can "
      "deliver it efficiently, and the levels are articulated with one another (Oates, 1972).", ids)
    E(body, "The framework places a territorial approach", "so for many instruments the appropriate level is the "
      "regional or subregional one.", "so for many instruments subsidiarity points to the regional or subregional "
      "level.", ids)
    E(body, "The framework places a territorial approach", "remain with national and local actors.",
      "remain with national and local actors. Territorial articulation remains a local task even in small States, "
      "where islands and regions such as Tobago, the Family Islands of The Bahamas, Guyana's regions and Jamaica's "
      "parishes have productive profiles and stakeholders of their own.", ids)
    E(body, "4.3 Governance, articulation and finding", "4.3 Governance, articulation and finding the appropriate level "
      "for instruments", "4.3 Governance, articulation and the assignment of functions across levels", ids)
    E(body, "Governance sits at the foundation", "Applying the appropriate-level principle means asking, for each policy "
      "function, which level has enough scale to perform it.",
      "Applying subsidiarity means asking, for each policy function, which is the lowest level with enough scale to "
      "perform it.", ids)
    R7.edit_all(body, "Appropriate level", "Level of delivery", ids)


# ------------------------------------------------------------------ (5) driving sectors, (6) clusters
SECTORS = [
    ("Resource and energy", "Supplier development for oil and gas",
     "Extraction has the highest productivity and employs few people (6.6 times the group average, 6.2 percent of "
     "employment; Graph 2)", "Local Content Act 2021 (Guyana)", "Common supplier standards and certification"),
    ("Resource and energy", "Energy transition", "Gas, solar and grid investment; high energy import costs elsewhere "
     "in the subregion (section 4.9)", "Renewable energy incentives for manufacturers and farms (Trinidad and Tobago); "
     "grid-tied solar and net billing (Guyana)", "Regional project aggregation and finance"),
    ("Resource and energy", "Agro-processing and fisheries", "Agricultural land and marine resources; food import "
     "dependence of the island economies (section 3.3)", "Agricultural Development Bank loans (Trinidad and Tobago); "
     "FISH4ACP seabob value chain (Guyana)", "Supply to the island markets under the CSME"),
    ("Tourism and services", "Sustainable tourism upgrading", "Tourism about 40 percent of GDP in the Eastern "
     "Caribbean; productivity within other services fell in 2000–2019 (Box 1)", "Small Hotel Investment Fund "
     "(Barbados); Work and Learn hospitality apprenticeships and Challenge Fund for Tourism (Grenada)",
     "Joint certification, market intelligence and scientific and educational tourism"),
    ("Tourism and services", "Blue economy", "The sea covers more than 91 percent of the insular Caribbean "
     "(section 4.8)", "OECS Regional MSME Matching Grant Programme; Blue Ocean Accelerator (The Bahamas)",
     "Marine spatial planning, monitoring and research platforms"),
    ("Tourism and services", "Modern services exports and creative industries", "Services already employ most "
     "workers (Graph 2); the region holds less than 2 percent of global modern services exports",
     "CDB Cultural and Creative Industries Innovation Fund; Technology Innovation Grant Programme (The Bahamas)",
     "Digital trade rules, payments and connectivity"),
    ("Tourism and services", "Agri-food linked to tourism demand", "Island economies depend structurally on food imports "
     "(section 3.3); 34 of 134 initiatives already target agriculture (Table 5)", "Small grants for agro-processors (Saint Vincent "
     "and the Grenadines)", "Regional supply programmes and food safety standards"),
    ("Mixed", "Agri-food and agro-processing", "Agriculture employs 14.4 percent of workers at 0.75 times average "
     "productivity (Graph 2)", "AgriConnect Jamaica; Tourism Linkages Network (Jamaica)",
     "Regional market under the CSME"),
    ("Mixed", "ICT-enabled services and creative industries", "Diaspora networks and an established creative sector "
     "(section 4.10)", "MSME digital transformation programme (Jamaica)", "Digital trade rules and skills"),
    ("Mixed", "Logistics", "Location on maritime routes; special economic zones", "Special economic zones regime "
     "(Jamaica)", "Maritime connectivity within the subregion"),
]


def sectors_and_clusters(pkg, body, ids):
    like = R7.find(body, "Prioritization is a feature of the new vision")
    E(body, "4.4 Clusters, strategic bets", "4.4 Clusters, strategic bets and coordinated prioritization",
      "4.4 Clusters, strategic bets and candidate driving sectors", ids)
    # (6) clusters: after the Compete Caribbean paragraph
    cc = R7.find(body, "Compete Caribbean has been a principal source")
    new = [P("The small number of registered cluster initiatives understates productive articulation in the "
             "Caribbean, because much of it takes place under other names. The inventory records a tourism linkages "
             "network that connects the tourism sector with local suppliers in Jamaica, value-chain grant windows for "
             "groups of firms in the blue economy of the OECS, cocoa cluster development in Dominica and the Compete "
             f"Caribbean+ cluster calls {INV}. What is missing is a programme that turns these instruments into a "
             "sustained policy.", ids, like),
           P("A regional cluster programme would combine cross-island clusters in sectors whose markets and supply "
             "chains cross borders, each anchored by a local node in the country where most of its firms are located "
             f"({REC}, recommendations 85 and 110); a shared regional facility for cluster management, training of "
             "cluster managers, diagnostics and the co-financing of strategic agendas (recommendation 82); and "
             "private-sector leadership of each initiative (recommendation 51). Linking tourism demand with agri-food "
             "supply is the natural first candidate, since both sectors are present in every Caribbean economy and "
             "the inventory already contains instruments on each side.", ids, like)]
    for e in reversed(new):
        cc.addnext(e)
    # (5) driving sectors: after the strategic bets box
    bets = R7.find(body, "Regional energy procurement and storage")
    tbl = bets
    while tbl.tag != W + "tbl":
        tbl = tbl.getparent()
    block = [P("Applying these criteria to the productive structures described in section 3 gives a short list of "
               "candidate driving sectors for each production type (Table 3). The list draws on the portfolio of "
               "driving sectors of the new vision and on the CARICOM ecosystems, and records for each candidate the "
               "asset or capability on which it rests, examples of initiatives already in force and its regional "
               "dimension. Three features stand out. In the resource and energy economies the candidates are linked to "
               "the resource sector, either upstream as suppliers or downstream through energy and processing. In the "
               "tourism and services economies, most candidates upgrade or extend existing services, which is "
               "consistent with the finding that their productivity problem lies within sectors (section 3.2). And "
               "agri-food appears in every group, which makes it the clearest case for a joint bet across countries.",
               ids, like)]
    block += label_block("Table 3", "Caribbean: candidate driving sectors by production type",
                         "(Proposals for discussion)", ids)
    block.append(table(SECTORS, ["Production type", "Candidate sector", "Basis in the productive structure",
                                 "Initiatives in force (examples)", "Regional dimension"],
                       [1250, 1550, 2500, 2310, 1750], ids))
    block += notes("Prepared by the author, on the basis of ECLAC (2024b), CARICOM (2026), sections 3 and 4 of this "
                   "paper and ECLAC (2026d).",
                   "Candidates are proposals for discussion with governments, not a ranking. The Dominican Republic, "
                   "Haiti and Cuba, whose productive structures differ from the three types, are not covered.", ids)
    for e in reversed(block):
        tbl.addnext(e)


# ------------------------------------------------------------------ (7) method note, validation
def footnote_at_end(pkg, p, note, ids):
    """Tracked footnote whose reference goes at the end of paragraph p."""
    from lxml import etree
    root = etree.fromstring(pkg.files["word/footnotes.xml"])
    fid = str(1 + max(int(f.get(W + "id")) for f in root.findall(W + "footnote")))
    fn = etree.SubElement(root, W + "footnote")
    fn.set(W + "id", fid)
    fp = etree.SubElement(fn, W + "p")
    etree.SubElement(etree.SubElement(fp, W + "pPr"), W + "pStyle").set(W + "val", "FootnoteText")
    r = etree.SubElement(fp, W + "r")
    etree.SubElement(etree.SubElement(r, W + "rPr"), W + "rStyle").set(W + "val", "FootnoteReference")
    etree.SubElement(r, W + "footnoteRef")
    ins = M.mark("ins", ids)
    ins.append(M.run(" " + note))
    fp.append(ins)
    pkg.files["word/footnotes.xml"] = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    ref = etree.Element(W + "r")
    etree.SubElement(etree.SubElement(ref, W + "rPr"), W + "rStyle").set(W + "val", "FootnoteReference")
    etree.SubElement(ref, W + "footnoteReference").set(W + "id", fid)
    wrap = M.mark("ins", ids)
    wrap.append(ref)
    last = [c for c in p if c.tag in (W + "r", W + "ins", W + "del")][-1]
    last.addnext(wrap)


def method_note(pkg, body, ids):
    val = R7.find(body, "Validation.")
    footnote_at_end(pkg, val,
                    "The inventory was built by an AI agent working under a published protocol: each value is taken "
                    "from a source opened during the search, each search is logged, including those that found "
                    "nothing, and corrections are appended as new versions of a record. The records are then checked "
                    "in a human review by ECLAC's Division of Production, Productivity and Management, which is "
                    "responsible for the database; the agent is a research tool. The protocol, codebook, records and "
                    "search logs are kept in a version-controlled repository.", ids)
    E(body, "The inventory reflects what is published rather than", "until governments have reviewed their records "
      "(Wander and Carrillo, 2026).",
      "until governments have reviewed their records (Wander and Carrillo, 2026). The records of each country will "
      "be sent to its government for review, and the database will not be published before that review.", ids)
    E(body, "Units. The countries are the 16", "with the donor as funder.",
      "with the donor as funder. Unlike the productivity analysis of section 3, which treats the Dominican Republic, "
      "Haiti and Cuba separately because of their scale and data, the inventory covers them in the same way as the "
      "other 13 countries.", ids)


# ------------------------------------------------------------------ (8) institutional position, summary
def institutional(body, ids):
    p = R7.find(body, "Existing PDP efforts in the region have been assessed")
    p.addnext(P("The reference point for this paper is ECLAC's assessment of productive development policies in the "
                "region and the 113 recommendations it has proposed for scaling them up and improving them, grouped "
                "in guidelines that range from governance, prioritization and instruments to evaluation, continuity "
                "and joint efforts between countries (ECLAC, 2025c). The paper applies them to the Caribbean: "
                "sections 3 and 4 identify where Caribbean conditions change their application, section 5 measures "
                "the current toolkit against them, and section 6 sets out what follows for Caribbean governments and "
                "regional bodies.", ids, p))


SUMMARY = [
    "This paper applies the new vision of productive development policy (Salazar-Xirinachs and Llinás, 2023) to 16 "
    "Caribbean economies, grouped by productive structure into resource and energy economies, tourism and services "
    "economies, mixed economies and other Caribbean economies. The framework holds in the Caribbean, but its "
    "implementation depends on three features of the subregion: high public debt and exposure to disasters, which "
    "make fiscal cost a design criterion; small scale, which moves many functions to the regional level; and a "
    "toolkit whose weight lies outside the fields most discussed in the regional policy debate.",
    "A decomposition of labour productivity growth in 12 economies shows that in 2000–2019 the reallocation of workers "
    "between sectors added to measured productivity growth in the tourism and services and the mixed economies (0.29 percentage "
    "points a year in the first group), while productivity within sectors fell (by 0.19 and 0.71 points a year). In "
    "the resource and energy economies, productivity growth of 1.91 percent a year came almost entirely from within "
    "sectors. The weakness lies in raising productivity within existing activities, above all in services.",
    "A first inventory of productive development initiatives, built with an AI-assisted method and pending review by "
    f"governments, identifies {N['records']} initiatives active since 2021 in the {N['countries_with_records']} countries and in regional bodies (ECLAC, "
    "2026d). The number reflects a wide definition. The initiatives are spread across "
    f"{FRAG['bodies']} national and regional bodies, most of which run a single initiative; they are concentrated in "
    f"finance, firm support and tax incentives, weakly linked, and almost never evaluated ({N['evaluation_found']} of {N['records']}). Development "
    f"banks and donors finance {N['donor_share_pct']} percent of initiatives whose funder is known, from less than a tenth in "
    f"{N['tenth_names']} to half or more in {w(N['half_n'])} countries, while tax "
    "incentives and investment attraction are financed entirely from domestic resources.",
    "The paper recommends fewer, larger and better-linked instruments; a fiscally light design that redirects existing "
    "resources and makes costs visible, beginning with tax expenditures; regional delivery of functions with high "
    "fixed costs, such as quality infrastructure, development finance and shared research facilities; a domestic or "
    "regional institutional home for donor-financed instruments before external financing ends; joint bets on a few "
    "driving sectors for each productive structure; and an evaluation plan and budget for every new instrument.",
]


def summary(body, ids):
    title_note = R7.find(body, "Draft narrative", exact=True)
    M.delete_runs(title_note, ids)
    intro = R7.find(body, "1. Introduction", exact=True)
    like = R7.find(body, "Latin America and the Caribbean faces three")
    intro.addprevious(H("Summary", ids, intro))
    for t in SUMMARY:
        intro.addprevious(P(t, ids, like))


# ------------------------------------------------------------------ (9) internationalization
def internationalization(body, ids):
    E(body, "Internationalization and integration", "and it depends on the regulatory and infrastructure fields of "
      "action above.",
      "and it depends on the regulatory and infrastructure fields of action above. Existing agreements give this "
      "agenda a starting point. The CARICOM Single Market and Economy provides the legal basis for the free movement "
      "of goods, services and skilled labour within the Community, and the gaps in its implementation, in particular "
      "in services and in the mutual recognition of standards and qualifications, are the first target for a PDP "
      "agenda on integration. CARICOM also has trade agreements with the Dominican Republic, Costa Rica, Cuba, "
      "Venezuela and Colombia, and with the European Union through the CARIFORUM-EU Economic Partnership Agreement, "
      "but the partners in the Latin American agreements received very small shares of CARICOM exports, from 0.30 "
      "percent (the Dominican Republic) to 0.01 percent (Costa Rica) (McLean and Khadan, 2015). Using these "
      "agreements, through export readiness programmes, certification against partners' standards and trade "
      "intelligence on their markets, is a fiscally light step that precedes any new negotiation.", ids)


# ------------------------------------------------------------------ (1) recommendations
REC_ROWS = [
    ("Governance", "One coordination body for productive development, STI and investment in each country, with a "
     "technical secretariat and TOPP capabilities; shared secretariat functions at regional level (recs. 36, 42, 54)",
     "National; regional secretariat", f"1 governance initiative; {N['lv_national']} of {N['records']} run by national bodies"),
    ("Clusters and territorial articulation", "Regional cluster programme with cross-island clusters and local nodes; "
     "co-financing of strategic agendas and cluster managers (recs. 51, 82, 85, 110)", "Regional facility; local "
     "nodes", "8"),
    ("Science, technology and innovation", "Diagnostic baseline, budget line and low-cost pilots; shared regional "
     "laboratories and data platforms; diaspora networks (rec. 29)", "Regional infrastructure; national funds", str(N["f_sti"])),
    ("Technology extension services", "Regional hubs with national delivery points, including hard technologies "
     "(rec. 16)", "Regional hubs; national delivery", f"{N['f_tech_extension']}, of which {N['ext_donor']} financed by donors"),
    ("Digital transformation", "Digital extension services; resilient connectivity; harmonized rules for digital trade "
     "(recs. 5, 46)", "Regional or international for connectivity; national", str(N["f_digital"])),
    ("Entrepreneurship", "Focus on firms with growth potential; simpler procedures to open and close firms (recs. 12, "
     "13)", "National", str(N["f_entrepreneurship"])),
    ("Human capital", "Regional tertiary and training systems; brain circulation through diaspora networks",
     "Regional; national", str(N["f_human_capital"])),
    ("Financing over the business life cycle", "Guarantee funds and co-financing through regional and national "
     "development banks, with contingent liabilities recorded (recs. 6, 7)", "Regional, with national windows",
     f"{N['f_finance']}, of which {N['fin_credit']} loans, guarantees or equity"),
    ("Investment, including FDI", "Incentives made conditional on priorities, supplier development and after-care; "
     "regional discipline on incentive competition (recs. 105-108)", "National administration; regional rules",
     f"{N['f_investment_fdi']}, of which {N['inv_tax']} tax incentives, all domestic"),
    ("Specific infrastructure and public goods", "Regional aggregation and finance of energy and resilient "
     "infrastructure; maritime connectivity", "Regional", str(N["f_infrastructure_public_goods"])),
    ("Specific regulatory agenda", "Quality infrastructure; mutual recognition of standards, licences and "
     "qualifications; simpler procedures (recs. 13, 22, 102)", "Regional harmonization; national enforcement", str(N["f_regulatory"])),
    ("Internationalization", "Use of the CSME, the Economic Partnership Agreement and the Latin American agreements; "
     "competition with imports at home (recs. 104, 109-111)", "Regional", str(N["f_internationalization"])),
    ("Evaluation and continuity", "Evaluation plan and budget in each instrument; institutional home before donor "
     "financing ends (recs. 58-61, 90-99)", "National; regional evaluation facility",
     f"{N['evaluation_found']} of {N['records']} with a monitoring report"),
]

CROSS = [
    "The recommendations below apply the 113 recommendations for scaling up and improving productive development "
    "policies in the region (ECLAC, 2025c) to the Caribbean, in light of the evidence in sections 3 to 5. Six are "
    "cross-cutting; Table 6 sets out the rest by field of action.",
    "First, consolidate and link existing instruments before creating new ones. With "
    f"{FRAG['initiatives']} initiatives run by {FRAG['bodies']} national and regional bodies, {FRAG['single']} of "
    "which run a single initiative, the first gains are likely to come from merging small programmes with overlapping "
    "targets, giving each a clear lead agency, and linking them through coordination bodies and articulation "
    f"instruments ({REC}, recommendations 36, 42 and 51).",
    "Second, design for a light fiscal footprint and make costs visible. Every new instrument should state its gross "
    "and net cost to the budget, including forgone revenue and contingent liabilities. Governments that do not publish "
    f"tax expenditure statements should start with the incentive regimes, which account for {N['i_Tax incentives']} of the initiatives in "
    "force and carry no recorded cost. Making unconditional incentives conditional on productive priorities, supplier "
    "development and technology transfer (recommendations 105 to 108) is the clearest fiscally light reform "
    "available.",
    "Third, deliver at the regional level the functions with high fixed costs. Quality infrastructure, shared research "
    "and testing facilities, guarantee funds, market intelligence and energy project preparation should be pooled "
    f"across countries through existing regional bodies, with national delivery points. Regional bodies already run {N['lv_regional']} "
    "initiatives, most of them financed by donors; what they lack is a stable mandate and budget for these functions.",
    f"Fourth, give donor-financed instruments an institutional home before external financing ends. In the {w(N['half_n'])} "
    "countries where development banks and donors finance half or more of the initiatives, each donor-financed "
    "instrument that shows results should have a national or regional agency, budget line and staff identified before "
    "its financing ends (recommendations 58 to 61).",
    "Fifth, make a few joint bets. Each country should select a small number of driving sectors among those in Table "
    "3, and pursue jointly with other countries those whose markets and supply chains cross borders, through "
    "coalitions of the willing with a lead country or institution, a budget and review points (recommendations 23 to "
    "28 and 109 to 111).",
    "Sixth, build evaluation into every instrument. Each new or renewed instrument should have an evaluation plan, "
    "baseline data and a budget for evaluation, and its results should be published (recommendations 90 to 99). A "
    "regional evaluation facility hosted by an existing regional body would allow small administrations to share "
    "methods and evaluators.",
]


def recommendations(body, ids):
    concl = R7.find(body, "6. Conclusion", exact=True)
    like_h = R7.find(body, "5. Productive Development Policies in Force")
    like_p = R7.find(body, "Latin America and the Caribbean faces three")
    out = [H("6. Recommendations", ids, like_h)] + [P(t, ids, like_p) for t in CROSS]
    out += label_block("Table 6", "Caribbean: recommendations by field of action and foundation of the framework",
                       "", ids)
    out.append(table(REC_ROWS, ["Field of action", "Recommendation for the Caribbean", "Level of delivery",
                                "Initiatives in force, 2021-2026"], [1800, 4060, 1800, 1700], ids))
    out += notes("Prepared by the author, on the basis of Economic Commission for Latin America and the Caribbean "
                 "(ECLAC) (2025c) and ECLAC (2026d).",
                 "Recommendation numbers refer to ECLAC (2025c). Initiatives in force: number of initiatives in the "
                 "inventory whose main field is the one shown.", ids)
    for e in out:
        concl.addprevious(e)
    E(body, "6. Conclusion", "6. Conclusion", "7. Conclusion", ids)
    E(body, "The paper is organized as follows.", f"Section 5 reports a first inventory of {N['records']} productive development "
      f"initiatives in force in {N['countries_with_records']} Caribbean countries and in regional bodies, and section 6 concludes.",
      f"Section 5 reports a first inventory of {N['records']} productive development initiatives in force in {N['countries_with_records']} Caribbean "
      "countries and in regional bodies, section 6 sets out recommendations, and section 7 concludes.", ids)


# ------------------------------------------------------------------ table numbers and references
def renumber(body, ids):
    E(body, "Table 3: Main Variables", "Table 3: Main Variables", "Table 4: Main Variables", ids)
    lab = next((p for p in R7.all_paras(body) if M.text_of(p) == "Table 4"), None)
    if lab is not None:          # step 07 run before inventory.py labelled the table "Table 5"
        M.tracked_replace(lab, "Table 4", "Table 5", ids)
        R7.unnest(lab)
    E(body, "Most initiatives are horizontal:", "sectors (Table 4).", "sectors (Table 5).", ids)


def references(body, ids):
    """Insert Oates (1972) in alphabetical order in the reference list."""
    import copy
    head = R7.find(body, "References", exact=True)
    kids = list(body)
    entries = [e for e in kids[kids.index(head) + 1:] if e.tag == W + "p" and M.text_of(e).strip()]
    nxt = next(e for e in entries if M.text_of(e).strip() > "Oates")
    pp = copy.deepcopy(nxt.find(W + "pPr"))
    for x in pp.findall(W + "rPr"):
        pp.remove(x)
    nxt.addprevious(M.para([M.run("Oates, W.E. (1972). Fiscal Federalism. New York: Harcourt Brace Jovanovich.")],
                           ids, ppr=pp))


# ------------------------------------------------------------------ structural term (OQ-96)
def structural_note(pkg, body, ids):
    """Footnote on what the structural term measures in the tourism and services economies (D-082)."""
    p = R7.find(body, "In 2000–2019, the reallocation of employment between sectors added")
    footnote_at_end(pkg, p, "In the tourism and services economies, the whole structural term comes from employment "
                    "moving into other services, a sector whose value added per worker includes imputed rents of "
                    "owner-occupied dwellings and public administration valued at cost; the term should be read as a "
                    "shift toward these services rather than toward more productive activities. Employment shares are "
                    "ILO modelled estimates.", ids)
    E(body, "The new vision applies to the Caribbean at the level of structure", "the reallocation of workers between "
      "sectors added to their productivity growth", "the reallocation of workers between sectors added to their "
      "measured productivity growth", ids)


def order_footnotes(pkg):
    """Renumber footnotes in order of reference, so that readers that number by id (LibreOffice) show the right text."""
    from lxml import etree
    root = etree.fromstring(pkg.files["word/footnotes.xml"])
    refs = pkg.doc.iter(W + "footnoteReference")
    order = list(dict.fromkeys(r.get(W + "id") for r in refs))
    new = {old: str(i + 1) for i, old in enumerate(order)}
    for r in pkg.doc.iter(W + "footnoteReference"):
        r.set(W + "id", new[r.get(W + "id")])
    notes = {f.get(W + "id"): f for f in root.findall(W + "footnote")}
    for old in order:
        root.remove(notes[old])
    for old in order:
        notes[old].set(W + "id", new[old])
        root.append(notes[old])
    pkg.files["word/footnotes.xml"] = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def main(src, tracked, clean):
    pkg = M.Package(src)
    body = pkg.doc.find(W + "body")
    ids = M.Ids(40000)
    renumber(body, ids)               # before new tables are added
    diagnosis(body, ids)
    fiscal(body, ids)
    subsidiarity(body, ids)
    sectors_and_clusters(pkg, body, ids)
    method_note(pkg, body, ids)
    institutional(body, ids)
    internationalization(body, ids)
    recommendations(body, ids)
    summary(body, ids)
    structural_note(pkg, body, ids)
    references(body, ids)
    order_footnotes(pkg)
    pkg.save(tracked)
    kept = R7.clean_copy(tracked, clean)
    print("tracked:", tracked, "\nclean:", clean, "\ncomments kept:", kept)


if __name__ == "__main__":
    main(*sys.argv[1:4])

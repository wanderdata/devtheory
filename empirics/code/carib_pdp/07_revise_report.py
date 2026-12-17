"""Step 07 (run by hand): third revision of the report on the author's draft v3.

    python empirics/code/carib_pdp/07_revise_report.py DRAFT_v3.docx TRACKED.docx CLEAN.docx

1. Authorship: tracked changes and comments made by the agent in earlier rounds are attributed
   to the author, who directs and signs the report (author's instruction, 1 December 2026).
2. Section 5 changes from a proposal to the results of the first inventory (DRIL pilot,
   repository wanderdata/CaribbeanPDP): graphs 9-12 as Word charts, table 4, revised table 3.
3. References to the inventory, and a style pass that follows the author's own edits to v3:
   descriptive headings, claims stated and cited instead of attributed ("ECLAC recommends ..."),
   fewer stock devices.
All edits are tracked under AUTHOR. The clean copy accepts every change and keeps only the
comments addressed to the Port of Spain office.
"""
import copy
import importlib.util
import re
import sys
from pathlib import Path

from lxml import etree

import inventory as INV

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ins05", HERE / "05_insert_docx.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
W, NS = M.W, M.NS
M.AUTHOR, M.DATE = "Paul Wander", "2026-12-01T19:00:00Z"
GEO = "ECLAC Commission on Geopolitics, Globalization and Development for Latin America and the Caribbean, 2026"
INVC = "(ECLAC, 2026d)"
N = INV.numbers()          # every inventory number quoted outside section 5
w = INV.word


# ------------------------------------------------------------------ helpers
def all_paras(root):
    return [p for p in root.iter(W + "p")]


def find(root, start, exact=False):
    start = M.plain(start)
    for p in all_paras(root):
        t = M.text_of(p).lstrip()
        if (t == start) if exact else t.startswith(start):
            return p
    raise ValueError(f"paragraph not found: {start[:70]!r}")


def unnest(p):
    """Move insertions nested in an earlier insertion out of it, splitting the outer one, so that
    the earlier tracked change keeps its text intact."""
    while True:
        inner = next((e for e in p.iter(W + "ins") if e.getparent().tag == W + "ins"), None)
        if inner is None:
            return
        outer = inner.getparent()
        after = list(outer)[outer.index(inner) + 1:]
        outer.remove(inner)
        outer.addnext(inner)
        if after:
            tail = copy.deepcopy(outer)
            for c in list(tail):
                tail.remove(c)
            for c in after:
                tail.append(c)
            inner.addnext(tail)
        if len(outer) == 0:
            outer.getparent().remove(outer)


def edit(root, start, old, new, ids):
    p = find(root, start)
    M.tracked_replace(p, old, new, ids)
    unnest(p)


def edit_all(root, exact_text, new, ids):
    n = 0
    for p in all_paras(root):
        if M.text_of(p) == M.plain(exact_text):
            M.tracked_replace(p, exact_text, new, ids)
            unnest(p)
            n += 1
    if not n:
        raise ValueError(f"no paragraph equal to {exact_text!r}")
    return n


def relabel(pkg):
    for name in list(pkg.files):
        if name.startswith("word/") and name.endswith(".xml"):
            b = pkg.files[name]
            b = b.replace(b'w:author="Claude"', b'w:author="Paul Wander"')
            b = b.replace(b'w:initials="C"', b'w:initials="PW"')
            pkg.files[name] = b
    pkg.doc = etree.fromstring(pkg.files["word/document.xml"])


def body_para(text, ids, like):
    pp = copy.deepcopy(like.find(W + "pPr")) if like.find(W + "pPr") is not None else None
    if pp is not None:
        for x in pp.findall(W + "rPr"):
            pp.remove(x)
    return M.para([M.run(text)], ids, ppr=pp)


def heading_para(text, ids, like):
    pp = copy.deepcopy(like.find(W + "pPr"))
    for x in pp.findall(W + "rPr"):
        pp.remove(x)
    return M.para([M.run(text)], ids, ppr=pp)


def add_footnote(pkg, p_after_text, anchor_text, note, ids):
    """Insert a tracked footnote reference after anchor_text (end of a run) in paragraph p."""
    root = etree.fromstring(pkg.files["word/footnotes.xml"])
    fid = str(1 + max(int(f.get(W + "id")) for f in root.findall(W + "footnote")))
    fn = etree.SubElement(root, W + "footnote")
    fn.set(W + "id", fid)
    fp = etree.SubElement(fn, W + "p")
    ppr = etree.SubElement(fp, W + "pPr")
    etree.SubElement(ppr, W + "pStyle").set(W + "val", "FootnoteText")
    r = etree.SubElement(fp, W + "r")
    etree.SubElement(etree.SubElement(r, W + "rPr"), W + "rStyle").set(W + "val", "FootnoteReference")
    etree.SubElement(r, W + "footnoteRef")
    ins = M.mark("ins", ids)
    ins.append(M.run(" " + note))
    fp.append(ins)
    pkg.files["word/footnotes.xml"] = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    # reference: split nothing; place after the run whose text ends with anchor_text
    for rr in p_after_text.iter(W + "r"):
        t = rr.find(W + "t")
        if t is not None and (t.text or "").endswith(M.plain(anchor_text)):
            ref = etree.Element(W + "r")
            etree.SubElement(etree.SubElement(ref, W + "rPr"), W + "rStyle").set(W + "val", "FootnoteReference")
            etree.SubElement(ref, W + "footnoteReference").set(W + "id", fid)
            wrap = M.mark("ins", ids)
            wrap.append(ref)
            anchor = rr.getparent() if rr.getparent().tag == W + "ins" else rr
            anchor.addnext(wrap)
            return
    raise ValueError("footnote anchor not found")


def shape_table(tbl, widths, left_cols, top=False):
    """Set column widths (twips) and left-align the text columns of a table built by word_table."""
    for gc, w_ in zip(tbl.find(W + "tblGrid").findall(W + "gridCol"), widths):
        gc.set(W + "w", str(w_))
    tbl.find(W + "tblPr").find(W + "tblW").set(W + "w", str(sum(widths)))
    for tr in tbl.findall(W + "tr"):
        for j, tc in enumerate(tr.findall(W + "tc")):
            tc.find(W + "tcPr").find(W + "tcW").set(W + "w", str(widths[j]))
            if j in left_cols:
                for jc in tc.iter(W + "jc"):
                    jc.set(W + "val", "left")
            if top:
                tc.find(W + "tcPr").find(W + "vAlign").set(W + "val", "top")
    return tbl


def set_comment_text(pkg, cid, text):
    root = etree.fromstring(pkg.files["word/comments.xml"])
    for c in root.findall(W + "comment"):
        if c.get(W + "id") == cid:
            ps = c.findall(W + "p")
            for extra in ps[1:]:
                c.remove(extra)
            p = ps[0]
            for r in p.findall(W + "r"):
                p.remove(r)
            r = etree.SubElement(p, W + "r")
            t = etree.SubElement(r, W + "t")
            t.text = text
            t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    pkg.files["word/comments.xml"] = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def comment_ids_near(body, label_text):
    for p in all_paras(body):
        if M.text_of(p).startswith(label_text):
            s = p.find(W + "commentRangeStart")
            if s is not None:
                return s.get(W + "id")
    return None


# ------------------------------------------------------------------ style and cross-reference edits
def style_edits(body, ids):
    E = lambda start, old, new: edit(body, start, old, new, ids)
    # 1. Introduction
    E("Latin America and the Caribbean is currently", "Latin America and the Caribbean is currently mired in three "
      "inter-related and mutually reenforcing development traps:",
      "Latin America and the Caribbean faces three interrelated and mutually reinforcing development traps:")
    E("The need for strong and smart", "The logic of the new vision holds in this setting: productivity gaps between "
      "firms and sectors are the central obstacle, and closing them takes deliberate, coordinated public policy. What "
      "changes is the scale at which each instrument works, the level at which it can be delivered, and the relevance "
      "of fiscal costs.",
      "The logic of the new vision carries over to this setting, since productivity gaps between firms and sectors are "
      "the central obstacle and closing them requires deliberate and coordinated public policy. Its application differs "
      "in the scale at which each instrument can work, the level of government that can deliver it, and the weight "
      "that fiscal cost carries in the choice of instruments.")
    E("The objective of this paper", "The objective of this paper is explain why and how ECLAC's new vision for "
      "Productive Development Policies should be deployed in the Caribbean context.",
      "This paper discusses how the new vision of productive development policy can be applied in the Caribbean, and "
      "reports a first inventory of the policies in force in the subregion.")
    # 2. Framework
    E("ECLAC also proposes an illustrative portfolio", "ECLAC also proposes an illustrative portfolio of 14 driving "
      "sectors in three groups:", "The framework is complemented by an illustrative portfolio of 14 driving sectors "
      "in three groups:")
    E("The framework places a territorial approach", "ECLAC's recommendations already allow for this division. They "
      "call for coordination bodies at the highest possible political levels across national, regional and local "
      "tiers, and for multilevel mechanisms adapted to existing institutional capabilities (ECLAC, 2025c, "
      "recommendations 36 and 42). The Commission on Geopolitics adds that regional initiatives will probably "
      "continue to occur mainly at the subregional level, and that integration requires variable geometry and "
      f"functional cooperation ({GEO}). The task in the Caribbean is to decide, function by function, which level "
      "delivers each instrument and how the levels connect.",
      "The regional policy guidelines already allow for this division, calling for coordination bodies at the highest "
      "possible political level across national, regional and local tiers, and for multilevel mechanisms adapted to "
      "existing institutional capabilities (ECLAC, 2025c, recommendations 36 and 42). Regional initiatives are likely "
      "to continue mainly at the subregional level, where integration advances through variable geometry and "
      f"functional cooperation ({GEO}). In the Caribbean, the practical question is which level can deliver each "
      "function at a cost the subregion can bear, and how decisions taken at different levels are kept consistent.")
    E("ECLAC holds that the institutions in charge", "ECLAC holds that the institutions in charge of PDPs need "
      "technical, operational, political and prospective (TOPP) capabilities (ECLAC, 2025c, recommendation 54). The "
      "2025 Panorama finds that 15 of 33 countries, mostly Caribbean islands, have science, technology and innovation "
      "(STI) policy bodies that share functions with other agendas and have no agency administering instruments, a "
      "limitation it attributes to smaller economies. It also finds that 13 countries, mainly in the Caribbean, have "
      "no formal STI coordination body (ECLAC, 2025b). The Geopolitics Commission applies the same four capabilities "
      "to regional integration and argues that agreements make little progress without them",
      "The institutions in charge of PDPs need technical, operational, political and prospective (TOPP) capabilities "
      "(ECLAC, 2025c, recommendation 54). In 15 of 33 countries of the region, mostly Caribbean islands, the science, "
      "technology and innovation (STI) policy body shares functions with other agendas and no agency administers "
      "instruments, a limitation associated with the small size of their economies; 13 countries, mainly in the "
      "Caribbean, have no formal STI coordination body (ECLAC, 2025b). The same four capabilities condition regional "
      "integration, and agreements make little progress where they are missing")
    E("ECLAC describes existing PDP efforts", "ECLAC describes existing PDP efforts in the region as marginal in "
      "relation to the productivity challenge, disjointed, discontinuous, centralist, insufficiently evaluated, poorly "
      "aligned with the new vision, and generally low-impact (ECLAC, 2025c). In the Caribbean, many of these critiques "
      "hold, and in some respects with greater force. In small island economies, the question of how to scale up and "
      "improve PDPs along these dimensions requires extending the existing analysis to the subregional context.",
      "Existing PDP efforts in the region have been assessed as marginal in relation to the productivity challenge, "
      "disjointed, discontinuous, centralist, insufficiently evaluated, poorly aligned with the new vision and "
      "generally of low impact (ECLAC, 2025c). The inventory in section 5 allows some of these judgements to be "
      "checked for the Caribbean. It supports the assessment of evaluation, since a published evaluation or monitoring "
      f"report was found for {N['evaluation_found']} of the {N['records']} initiatives in force, and that of centralism, since {N['lv_national']} are run by national "
      f"bodies, {N['lv_subnational']} by subnational governments and {N['lv_regional']} by regional bodies. On continuity the evidence is indirect: in "
      f"{w(N['half_n'])} countries half or more of the initiatives are financed by development banks and donors, whose programmes "
      f"have fixed end dates {INVC}.")
    # 3. Structure
    E("Scale also differs within these groups", "Scale also differs within these groups. ECLAC's classification of "
      "STI institutions places Barbados, Jamaica and Trinidad and Tobago among countries with shared-function policy "
      "bodies and at least one agency that administers instruments. The Bahamas, Belize, Guyana, Suriname and the OECS "
      "member States fall in the group with no administering agency",
      "Institutional capacity also differs within these groups. Barbados, Jamaica and Trinidad and Tobago have STI "
      "policy bodies that share functions with other agendas and at least one agency that administers instruments, "
      "while The Bahamas, Belize, Guyana, Suriname and the OECS member States have no administering agency")
    E("Labour productivity grows through two channels", "ECLAC applies this decomposition to Latin America and the "
      "Caribbean and finds that gains within sectors", "For Latin America and the Caribbean as a whole, gains within "
      "sectors")
    E("Labour productivity grows through two channels", "ECLAC's published decomposition covers the region as a whole.",
      "Published decompositions cover the region as a whole.")
    E("In resource and energy economies, extraction", "The exposure is visible in ECLAC's territorial data for the "
      "region:", "Territorial data for the region show this exposure:")
    E("In tourism and services economies, the central issue", "The answer depends on which services, and on whether "
      "they are tradable and productive enough. For island economies, a services-based path of structural transformation is "
      "therefore a relevant option.",
      "The answer depends on which services expand. Tradable services with room for productivity growth can play that "
      "role, while most personal and retail services cannot. For island economies with no realistic path into "
      "large-scale manufacturing, the composition of services growth is the main channel of structural transformation.")
    E("In tourism and services economies, the central issue", "and ECLAC's Commission on Geopolitics recommends "
      "improving local retention of rents and diversifying into higher-value forms such as scientific, academic, "
      "volunteer and educational tourism (", "and improving local retention of rents and diversifying into "
      "higher-value forms such as scientific, academic, volunteer and educational tourism are among the options "
      "identified for the subregion (")
    E("In mixed economies, and in most island economies", "ECLAC's definition of internationalization includes the "
      "ability", "Internationalization, as defined in the framework, includes the ability")
    E("In mixed economies, and in most island economies", "and 46.7 percent in Haiti (Graph 2; Table A.2).",
      "and 46.7 percent in Haiti (Graph 2; Table A.2). Agriculture, forestry and fishing is also the sector most often "
      f"targeted by the initiatives in force, with {N['s_AGR']} of the {N['records']} found in section 5, more than a third of them financed "
      f"by development banks and donors {INVC}.")
    edit(body, "3.4 Implications of scale", "3.4 Implications of scale", "3.4 Economic scale and concentration risk", ids)
    # 4.1
    E("ECLAC's Caribbean subregional office", "At the regional level, public debt is at levels last seen two decades "
      "ago and that high debt service", "At the regional level, public debt has returned to levels last seen two "
      "decades ago, and high debt service")
    E("This history sets the first design rule", "ECLAC's own recommendations are compatible with that rule. Its 2025 "
      "analysis of STI policy finds that impact depends on the quality of strategies, institutional design and "
      "coherence between instruments and objectives as well as on the volume of resources, and it recommends "
      "low-complexity instruments and pilots for countries at an early stage (ECLAC, 2025b). It adds that governance "
      "improvements demand political will, technical leadership and the ability to build consensus more than large "
      "budgets.",
      "The regional policy guidance is compatible with that rule. The impact of STI policy depends on the quality of "
      "strategies, on institutional design and on coherence between instruments and objectives as well as on the "
      "volume of resources; low-complexity instruments and pilots suit countries at an early stage, and governance "
      "improvements demand political will, technical leadership and the ability to build consensus more than large "
      "budgets (ECLAC, 2025b).")
    E("This history sets the first design rule", "and ECLAC's compilation of R&D tax incentives includes",
      "and the regional compilation of R&D tax incentives includes")
    E("This history sets the first design rule", "Loan guarantees carry contingent liabilities.",
      f"Loan guarantees carry contingent liabilities. Tax incentives are also common: they account for {N['i_Tax incentives']} of the {N['records']} "
      "initiatives in the inventory in section 5, all financed domestically, and none of the records reports their "
      "fiscal cost, which, where it is published at all, appears in tax expenditure statements and not in programme "
      f"budgets {INVC}.")
    E("Vulnerability represents an additional", "ECLAC's Commission on Geopolitics argues that climate shocks should be "
      "treated as recurring damage to productive structures and fiscal space and not as an environmental externality, "
      "and that resilience functions as economic protection.",
      "Climate shocks are better treated as recurring damage to productive structures and fiscal space than as an "
      f"environmental externality, so that resilience functions as economic protection ({GEO}).")
    E("Vulnerability represents an additional", "and ECLAC estimates that the region needs at least",
      "and the region is estimated to need at least")
    E("Vulnerability represents an additional", "The Geopolitics Commission recommends that access to finance depend on "
      "multidimensional vulnerability and not only on income per capita.",
      "This evidence supports making access to finance depend on multidimensional vulnerability as well as on income "
      f"per capita ({GEO}).")
    E("Disasters destroy productive capital", "ECLAC describes high Caribbean debt burdens as a reflection of economic "
      "and environmental vulnerabilities and a hindrance to development",
      "High Caribbean debt burdens reflect economic and environmental vulnerabilities and hinder development")
    # assessment boxes
    edit_all(body, "Instrument today.", "Current instruments.", ids)
    edit_all(body, "What must be true.", "Conditions for success.", ids)
    for p in all_paras(body):
        t = M.text_of(p)
        if t.startswith("Stress test:"):
            M.tracked_replace(p, "Stress test:", "Policy assessment:", ids)
            unnest(p)
    # 4.2
    edit(body, "4.2 The external setting", "4.2 The external setting", "4.2 The external environment: geopolitics and "
         "trade", ids)
    E("ECLAC's Commission on Geopolitics describes a move", "ECLAC's Commission on Geopolitics describes a move from a "
      "rules-based to a power-based world order, with globalization reshaped by security concerns and interdependence "
      f"used as a lever of power ({GEO}). Its recommendations include scaling up PDPs, strengthening regional "
      "integration, using diaspora networks, and avoiding rigid alignments by forming issue-specific coalitions. "
      "Furthermore, PDPs must be scaled up and improved, and in this context the discussion will increasingly turn on "
      "the sectors and technologies of countries and blocs. The climate agenda is an opportunity, and synergies at the "
      "regional level should be found and used (Llinás Vargas, 2026).",
      "The world order is moving from rules to power, with globalization reshaped by security concerns and "
      "interdependence used as a lever of power. The responses proposed for the region include scaling up PDPs, "
      "strengthening regional integration, using diaspora networks, and forming issue-specific coalitions in place of "
      f"rigid alignments ({GEO}). In this setting, policy debates will turn increasingly on the sectors and "
      "technologies in which countries and blocs choose to compete, and the climate agenda offers opportunities that "
      "are easier to seize with regional synergies than country by country (Llinás Vargas, 2026).")
    # 4.3
    E("Governance sits at the foundation", "ECLAC makes the scale argument for STI directly: regional coordination",
      "In STI, regional coordination")
    E("Governance sits at the foundation", "The mapping proposed in Section 5 would record, for each initiative, the "
      "level at which it is designed and the level at which it is delivered.",
      f"Practice does not yet follow this division. Of the {N['records']} initiatives in the inventory in section 5, {N['lv_national']} are run "
      f"by national bodies, {N['lv_subnational']} by subnational governments and {N['lv_regional']} by regional bodies, and development banks and donors "
      f"run another {N['lv_external']} directly {INVC}. Regional delivery remains the exception, including in finance and quality "
      "infrastructure, where its logic is strongest.")
    E("The Geopolitics Commission sets three requirements", "The Geopolitics Commission sets three requirements for "
      "regional cooperation that apply here. Arrangements should reduce", "Three requirements for regional cooperation "
      "apply here: arrangements should reduce")
    E("Three requirements for regional cooperation", "It cites the technical secretariats of Central American "
      "integration as an example of institutions", "The technical secretariats of Central American integration are an "
      "example of institutions")
    E("Three requirements for regional cooperation", "Guideline XIII of the 113 recommendations calls for joint efforts "
      "between countries, including regional value chains and collaboration between cluster initiatives in different "
      "countries", "Joint efforts between countries, including regional value chains and collaboration between cluster "
      "initiatives in different countries, are one of the guidelines of the regional recommendations")
    E("Three requirements for regional cooperation", "The levels and costs it shows are working hypotheses for the "
      "mapping in Section 5 to test.", "The levels and costs it shows are working hypotheses; the inventory in section "
      "5 documents the number of initiatives in each field and their sources of finance, but not yet the levels of "
      "design or the costs.")
    E("Table 1: The Ten Fields of Action", "(working hypotheses to be tested by the mapping in Section 5)",
      "(working hypotheses)")
    # 4.4
    E("ECLAC treats cluster initiatives", "ECLAC treats cluster initiatives as a concrete form of multilevel, "
      "multi-stakeholder governance. It defines productive coordination initiatives as strategic collaboration between "
      "firms and institutions with goals for productivity, a strategic approach and participatory governance, and it "
      "classifies them in five types (ECLAC, 2025a). Its database of 712",
      "Cluster initiatives are a concrete form of multilevel, multi-stakeholder governance. Productive coordination "
      "initiatives are defined as strategic collaboration between firms and institutions with goals for productivity, "
      "a strategic approach and participatory governance, and are classified in five types (ECLAC, 2025a). The "
      "regional database of 712")
    E("Cluster initiatives are a concrete form", "ECLAC notes that in the Caribbean there are ad hoc programmes of a "
      "multinational nature (ECLAC, 2025a).",
      "The Caribbean also has ad hoc programmes of a multinational nature (ECLAC, 2025a). The inventory in section 5, "
      "which uses a broader definition, finds nine initiatives whose main field is territorial articulation, clusters "
      "or governance, among them a tourism linkages network in Jamaica, cluster support in Dominica and the Compete "
      f"Caribbean+ cluster calls {INVC}.")
    E("A handful of registered initiatives", "A handful of registered initiatives and a donor-funded innovation fund. "
      "The CARICOM ecosystems are a prioritization framework whose operating instruments remain to be mapped.",
      "Few registered initiatives (Graph 4), nine cluster, territorial articulation or governance initiatives in the "
      f"inventory {INVC}, and a donor-funded innovation fund. The CARICOM ecosystems are a prioritization framework "
      "that does not yet have operating instruments of its own.")
    E("ECLAC proposes co-financing for strategic agendas", "ECLAC proposes co-financing for strategic agendas, a "
      "cluster manager and specific public goods (recommendation 82). This is likely to be among the least costly "
      "instruments to initiate, a hypothesis for the mapping to test.",
      "Co-financing for strategic agendas, a cluster manager and specific public goods (ECLAC, 2025c, recommendation "
      "82). This is likely to be among the least costly instruments to initiate, although budgets were found for too "
      "few initiatives in the inventory to confirm it.")
    E("Prioritization is a feature of the new vision", "ECLAC holds that countries should establish",
      "Countries should establish")
    E("Prioritization is a feature of the new vision", "It adds that there is no effective strategy without "
      "prioritization and no prioritization without trade-offs (ECLAC, 2025b).",
      "Effective strategy requires prioritization, and prioritization involves trade-offs (ECLAC, 2025b).")
    E("Two features of the Caribbean raise the stakes", "The Geopolitics Commission supports the method: it recommends "
      "coalitions of the willing built around specific areas of shared interest, with clear objectives, timelines, "
      "responsibilities and financing mechanisms, in preference to arrangements that require consensus among all "
      "members (", "Coalitions of the willing built around specific areas of shared interest, with clear objectives, "
      "timelines, responsibilities and financing mechanisms, suit such joint bets better than arrangements that "
      "require consensus among all members (")
    E("Two features of the Caribbean raise the stakes", "Ranking these by explicit criteria would be the natural second "
      "stage, and it would turn a framework of sectors into a set of bets.",
      "Ranking them by explicit criteria is the step that would turn a list of sectors into a set of bets.")
    E("Regional energy procurement and storage", "These are hypotheses for the mapping in Section 5 and are not "
      "recommendations.", "These are hypotheses for further analysis and not recommendations.")
    # 4.5
    E("ECLAC's data indicate a thin STI", "ECLAC's data indicate a thin STI policy landscape in the Caribbean. In its "
      "database of STI policy instruments,", "The STI policy landscape in the Caribbean is thin. In the regional "
      "database of STI policy instruments,")
    E("The STI policy landscape in the Caribbean", "ECLAC cautions that counts say nothing", "Counts say nothing")
    E("The STI policy landscape in the Caribbean", "ECLAC's wider finding is that STI strategies tend to be "
      "declaratory,", "Across the region, STI strategies tend to be declaratory,")
    E("The STI policy landscape in the Caribbean", "remain little used (ECLAC, 2025a).",
      f"remain little used (ECLAC, 2025a). The inventory in section 5 finds {N['f_sti']} initiatives whose main field is STI in "
      f"the {N['countries_with_records']} countries, {N['sti_donor']} of them financed by development banks or donors {INVC}. The difference from the counts "
      "in Graph 5 reflects definitions as well as coverage, since the inventory includes only initiatives aimed at "
      "firms or producers and excludes research funding for universities and public institutes.")
    E("Given a small research base", "ECLAC's guidance for countries at an early stage of STI policy is to build",
      "For countries at an early stage of STI policy, the recommended sequence is to build")
    E("Given a small research base", "The Geopolitics Commission recommends financing shared regional scientific "
      f"infrastructure and engaging diasporas for knowledge transfer ({GEO}). Both recommendations suit a small-state "
      "setting.", "Shared regional scientific infrastructure and diaspora networks for knowledge transfer extend the "
      f"same logic ({GEO}), since both pool capabilities that no single small State could build alone.")
    E("Few instruments. The Caribbean entries", "Few instruments. The Caribbean entries in ECLAC's database include",
      f"Few instruments: {N['f_sti']} STI initiatives for firms in the inventory {INVC}. The Caribbean entries in the regional "
      "database include")
    # 4.6
    E("ECLAC recommends aligning FDI attraction", "ECLAC recommends aligning FDI attraction with productive priorities, "
      "using cluster initiatives to resolve bottlenecks that deter investors, working with foreign firms to build "
      "local suppliers as part of after-care, and considering conditions",
      "An investment policy consistent with the new vision aligns FDI attraction with productive priorities, uses "
      "cluster initiatives to resolve bottlenecks that deter investors, works with foreign firms to build local "
      "suppliers as part of after-care, and considers conditions")
    E("An investment policy consistent with the new vision", "ECLAC's own evaluation material cites medical device "
      "clusters in Costa Rica among the productive transformation effects of cluster policy",
      "Medical device clusters in Costa Rica are among the documented productive transformation effects of cluster "
      "policy")
    E("In the Caribbean, foreign investment is already central", f"Tourism retains a limited share of rents locally "
      f"({GEO}).", f"Tourism retains a limited share of rents locally ({GEO}). Investment policy itself works mainly "
      f"through the tax system: {N['inv_tax']} of the {N['f_investment_fdi']} investment initiatives in the inventory in section 5 are tax incentive "
      f"regimes, and all {N['inv_dom']} are financed domestically {INVC}.")
    E("In the Caribbean, foreign investment is already central", "which the mapping should document before specific "
      "solutions are proposed.", "and documenting the terms of existing incentives across countries would be a first "
      "step toward such rules.")
    E("Incentive regimes, typically national", "Incentive regimes, typically national and delivered through the tax "
      "system, to be confirmed by the mapping.", f"National incentive regimes delivered through the tax system: {N['inv_tax']} of "
      f"{N['f_investment_fdi']} investment initiatives in the inventory {INVC}.")
    # 4.7
    E("ECLAC recommends coordinating digital transformation", "ECLAC recommends coordinating digital transformation "
      "efforts with productive development policies and scaling digital technology extension services (ECLAC, 2025c, "
      "recommendations 5 and 46). Its analysis of trade finds that the Latin American and Caribbean share of global "
      "modern services exports is below 2 percent and recommends reducing restrictions, harmonizing regulations, "
      "developing sectoral policies, advancing digital transformation and attracting FDI to build that trade",
      "Digital transformation efforts need to be coordinated with productive development policies, and digital "
      "technology extension services scaled up (ECLAC, 2025c, recommendations 5 and 46). The region accounts for less "
      "than 2 percent of global modern services exports; reducing restrictions, harmonizing regulations, developing "
      "sectoral policies, advancing digital transformation and attracting FDI are the main routes proposed to expand "
      "that trade")
    E("Three constraints are binding", "Three constraints are binding in the Caribbean context. For Caribbean small "
      "island States, the Geopolitics Commission puts resilient infrastructure first:",
      "Three constraints bind in the Caribbean. The first is resilient infrastructure:")
    E("Three constraints bind in the Caribbean", "(Alleyne and others, 2017).", "(Alleyne and others, 2017). Few "
      f"current instruments address the firm side of this agenda: digital transformation is the main field of {N['f_digital']} of the "
      f"{N['records']} initiatives in the inventory, mostly small grant and training programmes, {N['digital_donor']} of them financed by "
      f"development banks or donors {INVC}.")
    E("To be established by the mapping. ECLAC recommends harmonizing", "To be established by the mapping. ECLAC "
      "recommends harmonizing regulations and developing sectoral policies for modern services",
      f"{w(N['f_digital'], True)} initiatives in the inventory, mostly grant and training programmes {INVC}. Harmonized regulation and "
      "sectoral policies for modern services are the main regulatory proposals")
    # 4.8
    E("Tourism is the dominant activity", "(Box 1).", f"(Box 1). Of the {N['records']} initiatives in the inventory in section 5, "
      f"{N['s_TOUR']} target tourism, against {N['s_AGR']} that target agriculture, forestry and fishing; the tourism initiatives are mostly "
      f"hotel incentive regimes, training and small grant schemes {INVC}.")
    E("This concentration is a productivity question", "The Geopolitics Commission describes the Caribbean as one of "
      "the regions most vulnerable to these impacts", "The Caribbean is one of the regions most vulnerable to these "
      "impacts")
    E("Upgrading within tourism has two main routes", "The first is to retain more of the value locally. The "
      "Geopolitics Commission recommends improving local retention of rents and diversifying into",
      "The first is to retain more of the value locally, by improving local retention of rents and diversifying into")
    E("Read through the framework, the blue economy", "The World Bank notes that growth across tourism",
      "Growth across tourism")
    E("Read through the framework, the blue economy", "The Geopolitics Commission recommends technology transfer for "
      "ocean adaptation, including coral and mangrove restoration, early warning for marine heatwaves and sargassum, "
      "and coastal protection, together with blue finance and debt relief packages for small island developing States "
      "(", "Technology transfer for ocean adaptation, including coral and mangrove restoration, early warning for "
      "marine heatwaves and sargassum, and coastal protection, together with blue finance and debt relief packages for "
      "small island developing States, are among the measures proposed for the subregion (")
    E("To be established by the mapping. A World Bank programme", "To be established by the mapping. A World Bank "
      "programme supports the blue economy of the Eastern Caribbean (World Bank, 2020).",
      f"{w(N['s_TOUR'], True)} initiatives in the inventory target tourism, mostly hotel incentives, training and small grants "
      f"{INVC}. A World Bank programme supports the blue economy of the Eastern Caribbean (World Bank, 2020), "
      f"including matching grants for small firms in fisheries, coastal tourism and waste management {INVC}.")
    # 4.9
    E("The obstacles are largely problems of scale", "The Geopolitics Commission notes that, for Latin America and the "
      "Caribbean as a whole,", "For Latin America and the Caribbean as a whole,")
    E("For PDPs, energy belongs to the infrastructure", "Whether it does so depends on procurement and local-content "
      "rules, which the mapping should record.", "Whether it does so depends on procurement and local-content rules, "
      "which deserve separate review. The inventory records regional guarantee schemes for small-firm investment in "
      f"renewable energy and energy efficiency, and a regional project preparation facility {INVC}.")
    E("National utilities and regulators set tariffs", "The mapping would record which instruments link energy "
      "investment to local suppliers and skills.", "Regional guarantee schemes support small-firm investment in "
      f"renewable energy and efficiency {INVC}.")
    # 4.10
    E("Finance. The withdrawal of correspondent", "ECLAC recommends that development banks co-finance large strategic "
      "projects and use guarantee funds to reduce credit rationing (ECLAC, 2025c, recommendations 6 and 7).",
      "Development banks can co-finance large strategic projects and use guarantee funds to reduce credit rationing "
      "(ECLAC, 2025c, recommendations 6 and 7). Finance is already the most frequent field of action in the "
      f"inventory, with {N['f_finance']} initiatives, {N['fin_credit']} of them loans, credit lines, guarantees or equity and {N['fin_donor']} financed by "
      f"development banks or donors {INVC}.")
    E("The four instruments above build", "The four instruments above build firm-level capabilities.",
      "The instruments discussed in sections 4.4 to 4.7 build firm-level capabilities.")
    E("The instruments discussed in sections 4.4", "These fields receive less attention in the Panoramas but carry "
      "greater weight in small island economies.", "These fields receive less attention in the regional reviews of "
      "productive development policy (ECLAC, 2024b, 2025a) but carry greater weight in small island economies.")
    E("Infrastructure and public goods. Energy", "ECLAC's debt-for-climate-adaptation swap and resilience fund "
      "proposal treats", "the proposal of debt-for-climate-adaptation swaps and a regional resilience fund treats")
    E("Regulation. The specific regulatory agenda", "ECLAC calls for stronger quality assurance infrastructure "
      "(recommendation 22), reducing bureaucratic impediments to creating and closing firms (recommendation 13) and "
      "addressing sanitary and quality-standard bottlenecks to exports (recommendation 102).",
      "The priorities are stronger quality assurance infrastructure, fewer bureaucratic impediments to creating and "
      "closing firms, and the removal of sanitary and quality-standard bottlenecks to exports (ECLAC, 2025c, "
      "recommendations 13, 22 and 102).")
    E("Human talent and the diaspora", "The Geopolitics Commission describes the Caribbean diaspora as a highly skilled "
      "and affluent network of technical skills and business contacts that is sometimes overlooked, and recommends "
      f"moving from remittance management to brain circulation ({GEO}). Its proposals include diaspora business and "
      "knowledge networks inside export, innovation and investment frameworks.",
      "The Caribbean diaspora is a highly skilled and affluent network of technical skills and business contacts that "
      "is sometimes overlooked, and policy could move from managing remittances to promoting brain circulation, with "
      f"diaspora business and knowledge networks built into export, innovation and investment frameworks ({GEO}).")
    E("Internationalization and integration", "ECLAC defines internationalization as positioning",
      "Internationalization means positioning")
    E("Internationalization and integration", "which is the Geopolitics Commission's advice to avoid rigid alignments",
      "consistent with the advice to avoid rigid alignments")
    # 4.11, 4.12
    edit(body, "4.11 Evaluation, continuity", "4.11 Evaluation, continuity and Compete Caribbean",
         "4.11 Evaluation and continuity of programmes", ids)
    E("ECLAC's guidelines call for evaluation capacity", "ECLAC's guidelines call for evaluation capacity and a "
      "learning approach to evaluation (recommendations 93 to 99), for experimentalist governance (recommendations 90 "
      "to 92) and for continuity across political cycles (recommendations 58 to 61).",
      "Evaluation capacity and a learning approach to evaluation, experimentalist governance and continuity across "
      "political cycles are central to the regional policy guidelines (ECLAC, 2025c, recommendations 58 to 61 and 90 "
      "to 99).")
    E("Evaluation capacity and a learning approach", "The lesson is institutional: instruments that work need",
      "Instruments that prove useful therefore need")
    E("Evaluation capacity and a learning approach", "The mapping in Section 5 would show how many Caribbean PDP "
      "instruments have been evaluated, by what method, and what became of them afterwards.",
      "The evidence on results is thin. The inventory in section 5 found a published evaluation or monitoring report "
      f"for {N['evaluation_found']} of the {N['records']} initiatives, both monitoring reports without a causal estimate {INVC}. The searches covered "
      "donor project pages, where evaluations are usually posted, so the gap is unlikely to be only a matter of search "
      "coverage, although evaluations commissioned by governments are often not published.")
    edit(body, "4.12 Lessons from small-state", "4.12 Lessons from small-state experience",
         "4.12 Small-state comparators: Costa Rica and Mauritius", ids)
    # 6. Conclusion
    E("The new vision applies to the Caribbean", "And the instruments most visible in the current toolkit, clusters, "
      "STI, FDI attraction and digital programmes, are not the only fields in which policy carries weight: energy "
      "cost, resilient infrastructure, finance, regulation, skills and the regional market are fields of action in the "
      "same framework, and they are where a small island economy's competitiveness is most often decided.",
      "And the fields that dominate the regional policy discussion, clusters, STI and digital programmes, are thinly "
      "populated in the Caribbean, where the initiatives in force concentrate on finance, firm support and investment "
      "incentives (section 5); energy cost, resilient infrastructure, regulation, skills and the regional market "
      "belong to the same framework and are where a small island economy's competitiveness is most often decided.")
    E("ECLAC already describes PDP efforts", "ECLAC already describes PDP efforts in the region as marginal. The "
      "Caribbean evidence suggests the same, but it is partial, and it rests on databases that depend on what "
      "governments report. The mapping proposed in Section 5 would replace that partial picture with an inventory "
      "showing what exists, at what level, at what fiscal cost and with what evidence of results. Scaling up and "
      "improving PDPs in the Caribbean then becomes a set of specific choices: which instruments to enlarge, which "
      "functions to move to the regional level, and which fiscal costs to make explicit.",
      "The first inventory of the initiatives in force qualifies the assessment that PDP efforts in the region are "
      f"marginal (ECLAC, 2025c). The Caribbean has a substantial number of initiatives, {N['records']} in {N['countries_with_records']} countries and "
      "regional bodies, but few in the fields that would change its productive structure, little published "
      f"information on what they cost and achieve, and, in {w(N['half_n'])} countries, half or more of them financed by "
      f"development banks and donors {INVC}. Scaling up and improving PDPs in the Caribbean therefore becomes a set "
      "of specific choices: which instruments to enlarge, which functions to move to the regional level, which "
      "donor-financed programmes to take over with domestic or regional funds when external financing ends, and which "
      "fiscal costs, beginning with tax expenditures, to make explicit.")


def footnote_edits(pkg, ids):
    root = etree.fromstring(pkg.files["word/footnotes.xml"])
    E = lambda start, old, new: edit(root, start, old, new, ids)
    E("Other Caribbean economies, including", "Other Caribbean economies, including the Dominican Republic, Haiti and "
      "Cuba, face a different set of conditions and scale and are separated from this analysis.",
      "The other Caribbean economies, the Dominican Republic, Haiti and Cuba, differ in scale and conditions and are "
      "treated separately.")
    E("The other Caribbean economies", "Their Productive structures", "Their productive structures")
    E("The analysis in this section is principally", "(which is why we use pale bars in Graph 1)",
      "(shown as pale bars in Graph 1)")
    E("Indeed, this is a weakness", "Indeed, this is a weakness of labour productivity as an indicator. Data "
      "limitations are the main reason for using this approach.",
      "This is a weakness of labour productivity as an indicator: value added per worker in extraction reflects "
      "capital and natural-resource rents as well as the work of employees. It is used here because sector series of "
      "capital stocks are not available for Caribbean economies.")
    pkg.files["word/footnotes.xml"] = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


# ------------------------------------------------------------------ section 5
TABLE3 = [("Field of action", "Ten fields of the framework, and its two foundations (territorial articulation and "
           "clusters; governance)", "Position in the framework"),
          ("Instrument", "Grant or subsidy; loan, guarantee or equity; tax incentive; technical assistance or "
           "training; facility; information and promotion; regulation or standard; coordination platform",
           "Composition of the toolkit"),
          ("Target sector", "Horizontal, or one of eight sectors", "Horizontal and vertical efforts"),
          ("Level", "National, subnational or regional body, or development bank or donor acting directly",
           "Appropriate level"),
          ("Main funder", "Domestic public budget, regional body, development bank or donor, private",
           "Sources of finance"),
          ("Budget", "Amount, currency, year and basis as published; not converted",
           "Fiscal footprint, where reported"),
          ("Start year and status", "Year; active, closed or unknown", "Continuity"),
          ("Evaluation", "Impact evaluation, other evaluation, monitoring report, none found", "Evidence on results"),
          ("Source and confidence", "Address and date of access; grade A, B or C", "Traceability")]


def g11_list(n, low):
    """Countries below a tenth (low) or at half or more of donor finance, with their shares, as Graph 11 shows them."""
    import pandas as pd
    fc = pd.read_csv(INV.D / "funder_by_country.csv", keep_default_na=False)
    fc = fc[fc["iso3"] != "REG"].assign(s=lambda d: pd.to_numeric(d["donor_share_pct"]))
    fc = fc[fc["s"] < 10] if low else fc[fc["s"] >= 50]
    groups = []
    for v, g in fc.sort_values(["s", "name"], ascending=[low, True]).groupby("s", sort=False):
        names = INV.join_names(g["name"])
        groups.append((names, v, len(g)))
    parts = []
    for i, (names, v, k) in enumerate(groups):
        unit = " percent" if i == 0 else ""
        parts.append(f"{names} ({v:.1f}{unit}{' each' if k > 1 else ''})")
    return INV.join_names(parts)


def section5(pkg, body, ids):
    E = lambda start, old, new: edit(body, start, old, new, ids)
    n = INV.numbers()
    T = INV.texts()
    S = INV.specs()
    E("5. Mapping Current Productive", "5. Mapping Current Productive Development Policies: A Proposal Using DRIL",
      "5. Productive Development Policies in Force: A First Inventory")
    E("This section is a proposal.", "This section is a proposal. It describes how ECLAC's DRIL method could build an "
      "inventory of the PDPs now operating in the Caribbean, organized by field of action and by the level at which "
      "each policy is designed and delivered.",
      "This section reports a first inventory of the productive development initiatives in force in the 16 Caribbean "
      "countries of section 3 and in the regional bodies that serve them, built in December 2026 with an AI-assisted "
      f"research method, DRIL {INVC}. It describes the data gap that motivated the exercise and the method, and then "
      "reports five results: the composition of the toolkit, its sources of finance, the variation in external "
      "finance across countries, the sectors it targets, and the information available on budgets and results.")
    E("5.1 The data gap", "5.1 The data gap", "5.1 Data on productive development policies")
    E("Economic data are available for outcomes", "and ECLAC's 2024 quantification of PDP instruments covers",
      "and the 2024 regional quantification of PDP instruments covers")
    E("5.2 Deep Research on a Loop", "5.2 Deep Research on a Loop", "5.2 Method: Deep Research on a Loop")
    E("5.3 Proposed design for the Caribbean", "5.3 Proposed design for the Caribbean", "5.3 Application to the "
      "Caribbean")
    E("Units. Stage 1 would discover", "Stage 1 would discover initiatives. Its units are public entities: national "
      "ministries and agencies with productive development functions, tax authorities, development finance "
      "institutions, regional bodies such as the CARICOM Secretariat, the OECS Commission, the CDB and the Caribbean "
      "Export Development Agency, and the donor-financed windows that operate in the region, including Compete "
      "Caribbean. Stage 2 would characterize each initiative found, which becomes a new unit with its own record, "
      "following the supplier-development protocol (Wander and Carrillo, 2026). The country list would follow the "
      "Caribbean membership of ECLAC's Caribbean Development and Cooperation Committee.",
      "The countries are the 16 of section 3.1. A first stage identified, in each country, the public entity that "
      "fills each of 14 roles in productive development, among them the ministries responsible for industry, trade "
      "and agriculture, investment and export promotion agencies, development banks, tax incentive authorities, "
      "standards bodies and STI councils, together with 12 regional bodies, such as the CARICOM Secretariat, the OECS "
      "Commission, the CDB and the Caribbean Export Development Agency, and 21 development banks and donors. A second "
      "stage searched each entity for initiatives aimed at firms or producers that were active at any time between "
      "January 2021 and the search date. Each initiative is recorded once, under the body that executes it, so that a "
      "donor-financed programme run by a national agency appears under the agency, with the donor as funder.")
    E("Evidence rules. Official primary documents", "Official primary documents have priority: budgets and estimates of "
      "expenditure, tax expenditure statements, gazetted laws and regulations, and agency reports. Regional bodies and "
      "development bank project documents come next, which matters here because a large share of Caribbean PDP "
      "activity is donor-financed. Evaluations, press reports and secondary sources are last. Every datum carries a "
      "source, a verbatim citation and a date. A missing datum is recorded as missing, with the search that was made, "
      "and values are not imputed.",
      "Official documents of the lead institution or government have priority (laws, budgets, agency reports and "
      "websites), followed by documents of regional bodies and development banks, and then by press and other "
      "secondary sources. Every value comes from a source opened during the search and carries its address and date "
      "of access. Each record has a confidence grade: A when an official source dated 2021 or later confirms it, B "
      "when a development bank or donor document does, or an older official source with later evidence of activity, "
      "and C when only secondary sources were found. Missing values are coded as not found, budgets are recorded in "
      "the currency and on the basis of the source without conversion, and corrections are appended as new versions "
      "of a record.")
    E("Languages and coverage. The search must run", "The search must run in English, French, Dutch and Spanish to "
      "cover Haiti, Suriname, Cuba and the Dominican Republic as well as the English-speaking Caribbean. Missing data "
      "should be compared by country and language, because DRIL's authors warn that agents are biased toward "
      "English-language and international sources.",
      "Searches ran in the language of each country's official sources, including Spanish for Cuba and the Dominican "
      "Republic and French for Haiti. Every entity searched has a log entry, including the 133 of 310 searches that "
      "found nothing, so that coverage can be compared by country and language, given the bias of agents toward "
      "English-language and international sources (Wander and Carrillo, 2026).")
    E("Validation. Each government would receive", "Each government would receive its pre-filled records for review "
      "before publication. Small administrations have limited capacity to answer surveys, and reviewing a completed "
      "record is less burdensome than filling in a blank one. This also gives governments ownership, which Wander and "
      "Carrillo (2026) identify as a condition for the legitimacy of the database.",
      "The records have not yet been reviewed by governments. The next step is to send each government its "
      "pre-filled records: small administrations have limited capacity to answer surveys, reviewing a completed record "
      "is less burdensome than filling in a blank one, and review gives governments ownership, a condition for the "
      f"legitimacy of the database (Wander and Carrillo, 2026). A review of the {n['confidence_C']} records that rest "
      "on secondary sources only is under way.")
    validation = find(body, "Validation.")
    M.add_comment(pkg, validation, "Port of Spain office: could you review the records for your member States before "
                  "they are sent to governments? The records, with sources, can be sent as one spreadsheet per country.",
                  ids)
    E("Table 3: Proposed Codebook", "Table 3: Proposed Codebook for the Caribbean PDP Mapping (outline)",
      "Table 3: Main Variables of the Caribbean PDP Inventory")
    t3_title = find(body, "Table 3:")
    old_tbl = t3_title.getnext()
    while old_tbl.tag != W + "tbl":
        old_tbl = old_tbl.getnext()
    import pandas as pd
    new_tbl = M.word_table(pd.DataFrame(TABLE3, columns=["Variable group", "Values", "Use in the analysis"]),
                           ids, "0", first_cols=1, size=18)
    shape_table(new_tbl, [1900, 4860, 2600], {0, 1, 2}, top=True)
    old_tbl.addprevious(new_tbl)
    M.delete_table(old_tbl, ids)

    # delete the old 5.4 and 5.5 (and the placeholders of graphs 9 and 10), up to the conclusion
    h54 = find(body, "5.4 What the mapping would produce")
    concl = find(body, "6. Conclusion", exact=True)
    kids = list(body)
    for e in kids[kids.index(h54):kids.index(concl)]:
        if e.tag == W + "p":
            M.delete_runs(e, ids)
        elif e.tag == W + "tbl":
            M.delete_table(e, ids)
    like_h = h54
    like_p = find(body, "Economic data are available for outcomes")
    graph_n = [30]   # chart part numbers well above those in the draft

    def chart(key, descr):
        graph_n[0] += 1
        return M.figure_para(M.add_chart(pkg, S[key], graph_n[0], M.plain(descr)), ids)

    out = []
    H = lambda t: out.append(heading_para(t, ids, like_h))
    P = lambda t: out.append(body_para(t, ids, like_p))
    H("5.4 The policy mix: fields of action and instruments")
    P(f"The inventory contains {n['records']} initiatives: {n['records'] - n['r_REG']} recorded under individual "
      f"countries and {n['r_REG']} regional programmes that cover more than one country (Graph 9). The number per "
      f"country ranges from {n['r_CUB']} in Cuba to {n['r_TTO']} in Trinidad and Tobago, a range that reflects how "
      "much each government publishes as well as how many programmes it runs (section 5.9).")
    P(f"Four fields of action account for more than two thirds of the initiatives: financing over the business life "
      f"cycle ({n['f_finance']}), technology extension services ({n['f_tech_extension']}), entrepreneurship "
      f"({n['f_entrepreneurship']}) and investment, including FDI ({n['f_investment_fdi']}). Science, technology and "
      f"innovation ({n['f_sti']}), digital transformation ({n['f_digital']}) and the framework's foundations, "
      f"territorial articulation, clusters and governance ({n['f_foundations']}), together account for {n['thin3']}, "
      "less than a tenth. Each of the large fields relies on one dominant instrument: loans, credit lines, guarantees "
      f"and equity in finance ({n['fin_credit']} of {n['f_finance']}), technical assistance and training in extension "
      f"services ({n['ext_ta']} of {n['f_tech_extension']}), and tax incentives in investment attraction "
      f"({n['inv_tax']} of {n['f_investment_fdi']}). Across all fields, technical assistance and training "
      f"({n['i_Technical assistance and training']} initiatives) and grants and subsidies "
      f"({n['i_Grants and subsidies']}) are the most common instruments, followed by credit, guarantees and equity "
      f"({n['i_Credit, guarantees and equity']}) and tax incentives ({n['i_Tax incentives']}).")
    t = T["graph9"]
    out += M.heading_block(t, ids) + [chart("graph9", t["title"])] + M.notes_block(t, ids)
    P("The composition of the toolkit matches the diagnosis in section 3 more closely than might be expected. In the "
      "tourism and services and the mixed economies, productivity within sectors stagnated or fell in 2000–2019 while "
      "reallocation added to measured growth, and most of the initiatives in force address access to finance and the "
      "firm-level capabilities that determine productivity within existing activities. The same composition leaves "
      "little room for diversification. The instruments that would change what these economies produce, STI "
      "programmes, cluster initiatives and support for digitally traded services, are few, and the inventory contains "
      "no instrument created to implement the CARICOM industrial ecosystems (section 4.4).")
    H("5.5 Sources of finance")
    P(f"Domestic public budgets finance {n['domestic_public']} of the {n['records']} initiatives, development banks "
      f"and donors {n['dfi_donor']} and regional bodies {n['regional_body']}; one is privately financed, and the main "
      f"funder could not be established for {n['not_found']} (Graph 10). Among initiatives with a known funder, development "
      f"banks and donors finance {n['donor_share_pct']} percent, and {n['donor_or_regional_share_pct']} percent "
      "together with regional bodies.")
    fn_anchor = out[-1]
    P(f"Domestic and external finance support different instruments. All {n['tax_dom']} tax incentive regimes and "
      f"all {n['inv_dom']} investment-attraction initiatives are financed domestically. Development banks and donors "
      f"finance {n['grant_donor']} of the {n['i_Grants and subsidies']} grant programmes, {n['credit_donor']} of the "
      f"{n['i_Credit, guarantees and equity']} credit and guarantee instruments, and {n['ext_donor']} of the "
      f"{n['f_tech_extension']} technology extension programmes. Governments thus rely mainly on tax incentives, whose "
      "cost is forgone revenue that does not appear in the budget when they are adopted, while a large part of the "
      "direct support to firms, which requires budget lines and staff, depends on external finance. The division is "
      "consistent with the fiscal constraint described in section 4.1, and it means that much of the cost of the "
      "domestic toolkit is recorded, if at all, in tax expenditure statements and not in programme budgets.")
    t = T["graph10"]
    blk = M.heading_block(t, ids)
    for key in ("graph10a", "graph10b"):
        blk += M.panel_heading(t["panels"][key], ids)
        blk.append(chart(key, t["panels"][key].replace("\n", " ")))
    out += blk + M.notes_block(t, ids)
    H("5.6 External finance by country")
    g11_par = (f"Dependence on external finance varies widely between countries (Graph 11). Development banks and "
               f"donors finance less than a tenth of the initiatives with a known funder in {g11_list(n, low=True)}, "
               f"and half or more in {g11_list(n, low=False)}. Production type does not explain the pattern: the "
               "resource and energy group includes both Guyana and Suriname, and the tourism and services group both "
               "The Bahamas and Grenada. Fiscal space and administrative capacity are more plausible explanations, "
               "together with recent shocks such as hurricanes, but the inventory alone cannot test them, and in Cuba "
               f"and Haiti, with {n['k_CUB']} and {n['k_HTI']} initiatives whose funder is known, the shares rest on few "
               "observations.")
    P(g11_par)
    P("Where development banks and donors finance half or more of the toolkit, the continuity problem discussed in "
      "section 4.11 becomes structural: a large part of the instruments in force ends with the donor cycle unless a "
      "domestic or regional institution takes it over. Regional programmes depend on external finance even more, with "
      f"{n['d_REG']:.1f} percent of those with a known funder financed by development banks and donors.")
    t = T["graph11"]
    out += M.heading_block(t, ids) + [chart("graph11", t["title"])] + M.notes_block(t, ids)
    H("5.7 Sector targeting")
    P(f"Most initiatives are horizontal: {n['s_horizontal']} of the {n['records']} are open to firms in all or most "
      f"sectors (Table 4). Among those aimed at a sector, agriculture, forestry and fishing has {n['s_AGR']} "
      f"initiatives, tourism {n['s_TOUR']} and manufacturing {n['s_MAN']}; mining and utilities, mainly energy, has "
      f"{n['s_MIU']} and other services {n['s_OTH']}, and no initiative targets construction, trade, or transport and "
      "communications as a sector.")
    P(f"The sector pattern differs from the structure of employment described in section 3. In the tourism and "
      f"services economies, {n['tour_agr']} of {n['tour_all']} initiatives target agriculture, which employed 3.0 "
      "percent of workers in the four of these economies with sector data in 2024 (Graph 2), while "
      f"{n['tour_tour']} target tourism, the activity on which these economies depend. Several reasons are compatible "
      "with this pattern. Tourism firms can use horizontal programmes; food import substitution is a policy objective "
      "in its own right in economies that import most of their food (section 3.3); development banks and donors "
      "finance more than a third of the agricultural initiatives; and destination marketing, a large part of public "
      "support to tourism, is not counted in the inventory as an initiative aimed at firms. Even with these "
      "qualifications, few programmes aim at productivity in tourism relative to its weight in these economies, which "
      "is consistent with the fall in productivity within sectors described in Box 1.")
    t = T["table4"]
    out += M.heading_block(t, ids)
    out.append(shape_table(M.word_table(INV.table4(), ids, "0", first_cols=1, size=18),
                           [1800, 1100, 1150, 900, 1350, 1150, 1100, 810], {0}))
    out += M.notes_block(t, ids)
    H("5.8 Information on budgets and results")
    P(f"The records also show how little is published about the initiatives in force (Graph 12). A budget amount was "
      f"found for {n['info_budget_found']} of the {n['info_budget_applicable']} initiatives with a budget line "
      f"({n['info_budget_found_pct']} percent), a start year for {n['info_start_year_found']} of the {n['records']} "
      f"({n['info_start_year_found_pct']} percent), and a published evaluation or monitoring report for "
      f"{n['evaluation_found']}. Budgets were found more often for programmes financed by development banks and "
      f"donors ({n['bud_dfi_found']} of {n['bud_dfi_app']}) than for those financed by domestic budgets ({n['bud_dom_found']} of {n['bud_dom_app']}), since project documents state "
      "amounts while national budgets seldom identify individual programmes. Official sources dated 2021 or later "
      f"confirm {n['info_confidence_A_pct']} percent of the records; the share is lowest in the tourism and services "
      f"economies ({n['tour_A_pct']} percent), and {n['confidence_C']} records rest on press and other secondary "
      "sources only.")
    P("These gaps limit what can be said about fiscal footprint, which section 4.1 proposes as the first design "
      "criterion. With budgets for fewer than a third of initiatives, in several currencies and on different bases, "
      "and with no cost recorded for tax incentive regimes, the total cost of PDPs in the Caribbean cannot yet be "
      "estimated. A measure of fiscal footprint that adds budget lines, tax expenditures and contingent liabilities, "
      "and compares them with GDP and with interest payments, is the main extension of this work, and it requires tax "
      "expenditure statements and budget documents that governments would need to supply.")
    t = T["graph12"]
    out += M.heading_block(t, ids) + [chart("graph12", t["title"])] + M.notes_block(t, ids)
    H("5.9 Limits of the inventory")
    P("The inventory reflects what is published rather than what exists, and three limits matter for its "
      "interpretation. First, it counts initiatives, not money: a regional guarantee scheme with a portfolio of "
      "US$13.7 million and a single training programme have the same weight, and the shares in Graphs 10 and 11 are "
      "not shares of spending. Second, coverage depends on visibility. Governments that publish more, and in English, "
      "are better covered, and the range in the number of initiatives per country partly reflects publication. Third, "
      "the shares of external finance are lower bounds. The searches covered the loans, guarantees and fund "
      "investments of IDB Invest, the IFC and Proparco through private banks and other intermediaries, but those of "
      "other development finance institutions are recorded only where they were found. The database is therefore a first inventory and "
      "not a census, and it should be presented as such until governments have reviewed their records (Wander and "
      "Carrillo, 2026).")
    for e in out:
        concl.addprevious(e)
    add_footnote(pkg, fn_anchor, "together with regional bodies.",
                 "The shares count initiatives, not money. A donor-financed programme run by a national agency is "
                 "counted as donor-financed. Regional bodies are counted as funders only when they finance from their "
                 "own resources; programmes that regional bodies run with funds from the European Union, the World "
                 "Bank or bilateral donors are counted as donor-financed. Co-financing is not recorded.", ids)
    # graph 11 comment for Port of Spain
    lab = next(p for p in all_paras(body) if M.text_of(p) == "Graph 11")
    M.add_comment(pkg, lab, "Port of Spain office: do these shares match your knowledge of donor dependence in each "
                  "country? Corrections and missing programmes are welcome.", ids)


def references(body, ids):
    ref = find(body, "Economic Commission for Latin America and the Caribbean (2026a, 2026b, 2026c)")
    pp = copy.deepcopy(ref.find(W + "pPr"))
    for x in pp.findall(W + "rPr"):
        pp.remove(x)
    ref.addnext(M.para([M.run("Economic Commission for Latin America and the Caribbean (2026d). Inventory of "
                              "productive development policy initiatives in the Caribbean: DRIL pilot, protocol "
                              "version 1.0. Database, Division of Production, Productivity and Management, December "
                              "2026. Unpublished.")], ids, ppr=pp))


def intro_roadmap(body, ids):
    note = find(body, "Note: In this paper, the territorial approach")
    like = find(body, "The need for strong and smart")
    note.addnext(body_para("The paper is organized as follows. Section 2 summarizes the framework and the main "
                           "assessments of current policy in the region. Section 3 describes the productive structure "
                           "of Caribbean economies and the sources of their labour productivity growth since 2000. "
                           "Section 4 reads the fields of action against Caribbean conditions: debt and vulnerability, "
                           "the external environment, governance and the level of delivery, and the main instruments. "
                           f"Section 5 reports a first inventory of {N['records']} productive development initiatives in force in "
                           f"{N['countries_with_records']} Caribbean countries and in regional bodies, and section 6 concludes.", ids, like))


def comment_texts(pkg, body):
    new = {"Graph 6": "Port of Spain office: can you supply international tourism receipts (World Bank WDI or UN "
                      "Tourism) and tourism employment (WTTC or UN Tourism) by country?",
           "Graph 7": "Port of Spain office: can you supply average commercial electricity tariffs by country (CDB, "
                      "CARILEC or national regulators)?",
           "Graph 8": "Port of Spain office: can you supply emigration rates of the highly skilled (OECD DIOC, or "
                      "Mishra, 2006, table 1) and remittances as a share of GDP (World Bank WDI) by country?"}
    for label, text in new.items():
        cid = comment_ids_near(body, label + ":")
        if cid is None:
            raise ValueError(f"comment for {label} not found")
        set_comment_text(pkg, cid, text)


# ------------------------------------------------------------------ clean copy
KEEP_PREFIX = ("Port of Spain office", "Needs input from PoS", "Check that this was implemented")


def accept_all(root):
    """Accept every tracked change in a WordprocessingML part (insertions, deletions, paragraph marks, rows)."""
    for d in list(root.iter(W + "del")):
        par = d.getparent()
        if par is None:
            continue
        if par.tag == W + "rPr":       # deleted paragraph mark or deleted row marker
            continue
        if par.tag == W + "trPr":
            continue
        par.remove(d)
    # rows marked deleted
    for trpr in list(root.iter(W + "trPr")):
        if trpr.find(W + "del") is not None:
            tr = trpr.getparent()
            tr.getparent().remove(tr)
    for tbl in list(root.iter(W + "tbl")):
        if tbl.find(W + "tr") is None:
            tbl.getparent().remove(tbl)
    # paragraphs whose mark is deleted: drop if empty, otherwise merge with the next paragraph
    for p in list(root.iter(W + "p")):
        ppr = p.find(W + "pPr")
        rpr = ppr.find(W + "rPr") if ppr is not None else None
        if rpr is not None and rpr.find(W + "del") is not None:
            content = [c for c in p if c.tag != W + "pPr"]
            has_text = any((t.text or "").strip() for t in p.iter(W + "t")) or p.find(".//" + W + "drawing") is not None
            if not has_text:
                keep = [c for c in content if c.tag in (W + "commentRangeStart", W + "commentRangeEnd",
                                                       W + "bookmarkStart", W + "bookmarkEnd")]
                nxt = p.getnext()
                if keep and nxt is not None and nxt.tag == W + "p":
                    for c in keep:
                        nxt.insert(1 if nxt.find(W + "pPr") is not None else 0, c)
                p.getparent().remove(p)
            else:
                nxt = p.getnext()
                if nxt is not None and nxt.tag == W + "p":
                    for c in content:
                        nxt.insert(1 if nxt.find(W + "pPr") is not None else 0, c)
                    p.getparent().remove(p)
                else:
                    rpr.remove(rpr.find(W + "del"))
    for tag in ("ins",):
        for e in list(root.iter(W + tag)):
            par = e.getparent()
            if par.tag in (W + "rPr", W + "trPr"):
                par.remove(e)
                continue
            i = par.index(e)
            for c in list(e):
                par.insert(i, c)
                i += 1
            par.remove(e)
    for tag in ("rPrChange", "pPrChange", "tblPrChange", "trPrChange", "tcPrChange", "sectPrChange"):
        for e in list(root.iter(W + tag)):
            e.getparent().remove(e)
    return root


def clean_copy(src, dst):
    pkg = M.Package(src)
    doc = accept_all(pkg.doc)
    fn = accept_all(etree.fromstring(pkg.files["word/footnotes.xml"]))
    pkg.files["word/footnotes.xml"] = etree.tostring(fn, xml_declaration=True, encoding="UTF-8", standalone=True)
    croot = etree.fromstring(pkg.files["word/comments.xml"])
    present = {e.get(W + "id") for e in doc.iter(W + "commentReference")}
    keep, drop_para = set(), set()
    W14 = "{http://schemas.microsoft.com/office/word/2010/wordml}"
    for c in list(croot.findall(W + "comment")):
        text = "".join(t.text or "" for t in c.iter(W + "t"))
        cid = c.get(W + "id")
        if cid in present and text.startswith(KEEP_PREFIX):
            keep.add(cid)
        else:
            for p in c.iter(W + "p"):
                if p.get(W14 + "paraId"):
                    drop_para.add(p.get(W14 + "paraId"))
            croot.remove(c)
    for tag in ("commentRangeStart", "commentRangeEnd"):
        for e in list(doc.iter(W + tag)):
            if e.get(W + "id") not in keep:
                e.getparent().remove(e)
    for e in list(doc.iter(W + "commentReference")):
        if e.get(W + "id") not in keep:
            r = e.getparent()
            r.getparent().remove(r)
    pkg.files["word/comments.xml"] = etree.tostring(croot, xml_declaration=True, encoding="UTF-8", standalone=True)
    # companion comment parts: drop entries of removed comments (matched by paragraph id)
    for part, attr in (("word/commentsExtended.xml", "{http://schemas.microsoft.com/office/word/2012/wordml}paraId"),
                       ("word/commentsIds.xml", "{http://schemas.microsoft.com/office/word/2016/wordml/cid}paraId")):
        if part in pkg.files:
            r = etree.fromstring(pkg.files[part])
            for e in list(r):
                if e.get(attr) in drop_para:
                    r.remove(e)
            pkg.files[part] = etree.tostring(r, xml_declaration=True, encoding="UTF-8", standalone=True)
    pkg.doc = doc
    pkg.save(dst)
    return sorted(keep, key=int)


def main(src, tracked, clean):
    pkg = M.Package(src)
    relabel(pkg)
    body = pkg.doc.find(W + "body")
    ids = M.Ids(20000)
    style_edits(body, ids)
    footnote_edits(pkg, ids)
    intro_roadmap(body, ids)
    section5(pkg, body, ids)
    references(body, ids)
    comment_texts(pkg, body)
    pkg.save(tracked)
    kept = clean_copy(tracked, clean)
    print("tracked:", tracked, "\nclean:", clean, "\ncomments kept in clean copy:", kept)


if __name__ == "__main__":
    main(*sys.argv[1:4])

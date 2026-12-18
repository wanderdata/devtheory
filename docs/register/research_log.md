# Research log

One entry per work session, newest first.

---

## 2026-12-17 — Session 49: formality of app jobs and clarity for outside readers

**Prompt (user):** whether an app job is a formal job; then to make this clear and to make everything clear to readers not privy to the conversation.

**Done:** definition of formal and informal employment added to WP11 and the app, with the consequence that moves from formal jobs into app driving are moves into informal work; a full reading of WP11 as an outside reader, with undefined terms defined and labels replaced; WP12 lists its hypotheses (D-113).

**Key results:** none new; no estimate changed.

**What failed / open:** whether INEGI has changed the classification of platform workers in ENOE since the 2025 reform was not checked.

**Then:** the literature review reread as an outside reader and revised (v0.6); dev merged into main (D-114).

## 2026-12-17 — Session 48: recommendations for WP11 carried out (v0.5)

**Prompt (user):** to make recommendations for improving the paper and carry them out, doing first everything that needs no input.

**Done:** literature incorporated in WP11; hours for the size of the shock taken for Mexico from the IDB report (23.2 a week, not the four-country 19), with every model number in WP11, WP12 and the review updated from the rebuilt outputs and the reference tests changed (D-111); solver made to fall back to the zero-rent regime where the binding regime has no root, with two tests; propositions of the plans called hypotheses H1–H6 and H1–H4 in the papers and app, with their decision rules stated in WP11; register numbers removed from the annexes; "three addenda" corrected to four; review's annex removed (D-112).

**Key results:** welfare per full-time platform job 1.52 annual formal wages (baseline) and 1.40 (survey-matched), previously 1.42 and 1.33; gain for the country about 20 billion pesos of 2013 (0.12% of GDP). The baseline fall in taxi drivers' nominal earnings (5.9%) is now outside the survey interval for less-educated drivers; the text says so.

**What failed / open:** the 0.1% of the employed in the IDB report is not reconciled with the company's count (OQ-105). Papers still unread: Cunha, Nazareno, Angrist, Caldwell and Hall, Rambachan and Roth.

## 2026-12-17 — Session 47: literature review for WP11, first version

**Prompt (user):** to pause the empirical work and make a thorough review of the empirical, theoretical and policy literature on the subject, reading the papers, without invented citations, and to incorporate it into the paper once finished.

**Done:** sweep of Crossref, arXiv and the web; reference lists of ten close papers followed; DOIs checked against Crossref, with no retraction found; review written by theme (`papers/WP11_ride_hailing/02_literature_review.md`), with a list of seven changes for WP11; register rows L241 to L267 added and L225, L226, L229 and L230 corrected (D-108).

**Key results:** the loss of earnings of US taxi drivers is less certain than WP11 states; a study of Brazil reports a decline in formal employment after entry; in fare changes followed in US cities hourly earnings return to their earlier level through hours and idle time; evidence from Chile suggests that rules for independent workers raised coverage with no detectable change in hours. No study of foreign ownership of these platforms was found.

**What failed:** the papers by Cunha and Nazareno are on sites that do not allow automated access, and the NBER file of Angrist, Caldwell and Hall did not open; nineteen papers cited are known only by abstract or record. WP11 not changed yet (OQ-104).

**Correction in the same session:** the user pointed out that the review named the companion paper by its internal label (WP11), which outside readers cannot know. Labels replaced by titles and the list of changes moved to an annex (D-109).

**Second correction:** the user pointed out that foreign ownership was given more weight than it deserves, in the paper's title and in the review's treatment of it as a gap in the literature. Title, abstract, introduction, conclusions, app and the review's section changed, and the same check for internal labels applied to WP11, WP12 and the app (D-110).

**Third correction:** the user pointed out that the review explained its "(not read in full)" mark, which outside readers do not need. Note removed; the section on limits now states only the sources searched, and the record of how each paper was read stays in the literature register (rows L222 to L267) and in this entry: except for the three arXiv preprints, read in part in the original, papers were read through automatic summaries of their full text, and the last part of Azuara et al. 2025, Robles et al. 2023, Garin et al. 2024, Barrios et al. 2022, Chen et al. 2019 and Rosaia 2025 was not seen.

## 2026-12-17 — Session 46: maps, checks of space, and app taxis in Mexico City (WP11 v0.4, WP12 v0.1)

**Prompt (user):** to add map analysis, above all to the paper on ride-hailing; then, with the files of INEGI's travel survey of 2017, to start.

**Done:** addendum 4 to the plan of WP11 and plan of WP12, committed before their results (47736cc, D-105, D-106); city coordinates; bounds on departures from parallel trends, checks of space and Moran's I (`03f_trends_space.py`); WP12 with its own pipeline (`empirics/code/app_taxis/`), survey estimator and tests; two app pages with maps; Section 5.6 and Figure 5 of WP11; corrections to WP11 (D-107).

**Key results:** WP11: drivers +0.23 points from the year before entry (0.16 to 0.32), zero included from a drift of 1.15 times the largest before entry; educated drivers 0.70. Verdicts on drivers the same in the four checks of space. WP12: app taxis 9.6 percent of weekday taxi trips and 20 percent of spending; high less low socioeconomic level +1.06 trips per 100; slow public transport +0.05 per s.d.; app trips 26 percent dearer than other taxi trips alike in length, duration, hour and origin.

**What failed:** P63 (women at night) is inconclusive for lack of observations. Only 37 of 186 districts have a precise app share. The wording "cheaper and better rides" in WP11 was not supported by the fares observed. Eight districts have no polygon in the public file used.

---

## 2026-12-17 — Session 45: working papers as a website

**Prompt (user):** a way to view WP11 online as a paper; then, to publish all papers on GitHub Pages with fonts and text that look like an academic (LaTeX-style) publication.

**Done:** `scripts/build_site.py` (pandoc 3.1 to HTML with latex.css and MathJax; XeLaTeX PDFs for the 20 papers; index page grouping the WP09 studies under the synthesis) and the `papers-site` workflow (D-104). Built locally: 37 pages, 20 PDFs, no failures; WP04 equations, WP11 text and figures and the index checked in screenshots and PDF renders.

**Key results:** none (presentation only; no text or number in the papers changed).

**What failed:** a first rule for escaping currency also escaped the closing dollar of formulas such as `$\lambda_N$` and broke the WP04 PDF; narrowed to capital-letter codes followed by a digit. Path normalisation dropped the leading slash, so links first pointed to GitHub with a truncated path; fixed. Lists written directly under a paragraph (valid on GitHub) were run into the paragraph until the `lists_without_preceding_blankline` extension was enabled.

---

## 2026-12-17 — Session 44: structural change renamed structural transformation

**Prompt (user):** change the term structural change to structural transformation on GitHub and in the app, with an asterisk explaining it, following Rodrik if that makes sense; review first, then deploy.

**Done:** rename across apps, report scripts, papers and notes, with citation titles, quotations, paths and registers left as they were (D-103); definition note on six app pages, in the Graph 1 note and in WP05 and WP06; L236 added (McMillan, Rodrik and Sepúlveda 2017); carib_pdp and lp pipelines rerun.

**Key results:** 42 files changed; outputs differ from the previous commit only in labels; tests pass; AppTest runs the six pages without exceptions.

**What failed:** the first pass missed two occurrences split across source lines and renamed two cited titles (Ngai and Pissarides; Comin, Lashkari and Mestieri); both found in review and fixed before commit. The Word report (Draft 6, not in the repository) still uses the old term.

---

## 2026-12-16 — Session 43: histories of drivers before and after entry (WP11 v0.3)

**Prompt (user):** whether ENOE can follow workers across the arrival of the platform; then, confirmed moves as a robustness check, the previous job and second jobs as extensions, and a candid view of what would not pass at a good journal.

**Done:** pooled feasibility counts; addendum 3 to the plan, committed before any result by entry or period (7205c03, D-101); steps `02c_histories.py` and `03e_histories.py` with tests; Section 5.3, Tables B3 and B4, abstract and conclusions of the paper; app page on origins (D-102). List of expected objections in OQ-102.

**Key results:** 49 percent of the additional entrants are still driving in the next quarter (54 percent before). Confirmed entries +0.45 per 1,000 (0.28 to 0.60), from formal jobs +0.09 (0.02 to 0.17), share 21 percent (4 to 38). Formal tradables supply 19 percent (11 to 38) of additional recorded entrants with a previous job and 10 percent (0 to 21) of confirmed ones, about 0.2 percent of that workforce a quarter. Of additional entrants from formal jobs, 21 percent (9 to 39) kept a formal main job and drove besides it. No change in linking rates.

**What failed:** a check of the published version on the same day found the limitations listed in OQ-102 only partly stated in the paper and the app, and the app's front page without the estimate excluding delivery and the previous industry of drivers; both were completed with existing numbers. The share of formal jobs misses the range set for Table 2 to hold, by less than one point. Pay before and after is known for 53 percent of movers and several pre-trend tests fail, so the comparison of pay is indicative only. Nearly half of the additional entrants had not reported pay in the previous job, so their position in the distribution is unknown.

---

## 2026-12-16 — Session 42: checks of WP11 with the search series

**Prompt (user):** whether the search series can serve as a robustness check and what the next steps are; then, to carry out the proposed steps: addendum to the plan, three checks, update of the paper and the app.

**Done:** addendum 2 to the plan, committed before any estimate that combines searches and effects (f474702, D-099); step `03d_search_checks.py` with tests; Section 5.5, Table B2 and corrections in the paper (v0.2); checks shown on the app's page of effects (D-100).

**Key results:** drivers +0.22 points (0.15 to 0.30) with launch dates from searches for launches from 2016, and +0.18 (0.09 to 0.26) without the quarters with delivery; the share of educated drivers +4.9 and +4.8 points. In the sample that ends in 2016Q2, before delivery anywhere, drivers +0.04 (−0.09 to 0.17), from 47 city-quarters with a minimum detectable effect of 0.20; the main specification gives the same value for those city-quarters. Searches do not predict the rise of the proxy across entered cities (first-stage F 0.2), so the check on the size of the shock is uninformative.

**What failed:** the second check, for lack of a relation between searches and the proxy; this also limits what the correlation of 0.65 reported in D-098 can be taken to show, since it mostly separates served from unserved states. Version 0.1 of the paper wrongly stated that the sample ends before delivery work.

---

## 2026-12-15 — Session 41: searches for the platform by state (Google Trends)

**Prompt (user):** how to build a panel of searches for the platform by state while the IMSS site is down; then, with the final downloads, clean them and store them in the repository.

**Done:** 17 downloads stored unmodified with hashes in `empirics/data/source/google_trends/`; step `03c_searches.py` links the eight files of states through Mexico City and writes `searches.csv` (32 states, 2012-01 to 2026-11, rides and delivery); comparison with the launch dates and with the survey proxy; tests for the hashes, the link, the dating rule and the quoted numbers; annex C of WP11 updated (D-098).

**Key results:** the largest rise in searches is within three months of the launch in 15 of 23 states, with a median difference of zero months; its median size is 26.7 points in those 23 states and 5.5 in the eight states without a launch by July 2019. Correlation of the rise of the survey proxy with searches in 2018–2019: 0.65 across 31 states (90% interval 0.47 to 0.78) and 0.44 among those with a launch (0.08 to 0.69). In Quintana Roo searches fell from 27.5 to 16.1 after the suspension of December 2017 and did not recover in the six months after the return (16.2). In Durango they doubled, from 7.0 to 16.0, after the launch of April 2019.

**What failed:** the assistant first gave the exclusion operator with a space after the minus sign, and the first eight downloads returned delivery searches; found because Mexico City was zero from 2013 to August 2016. The date range set in the links did not take effect, so the files run to 2026. Searches do not measure the size of the service, as had been hoped: in Mexico City they fall after July 2016 while the proxy rises.

---

## 2026-12-15 — Session 40: WP11, a foreign-owned ride-hailing platform in a dual economy

**Prompt (user):** model the shock of ride-hailing jobs supplied through a foreign-owned company and what it does to the variables relevant for development, with theory and empirical tests; store theory and data in GitHub, the paper there, and the model and tests on Streamlit. Scope set by the author's answers: Mexico with LAC scenarios, ride-hailing only, the company named only where needed, and a creative proxy for the size of the shock (D-090).

**Done:** theory with six propositions and proofs (`papers/WP11_ride_hailing/01_theory.md`); a static general-equilibrium model whose welfare proposition is checked numerically; launch dates for 39 survey cities with a source each; pre-analysis plan committed before any outcome (commit f55a03b) and one addendum (commits 594bdfb and 03f6b40, before the analyses it covers); staggered-entry estimates on 32 ENOE cities, 2010–2019; origin of new drivers from linked interviews; paper, app with eight pages, and a CI step that rebuilds everything from committed aggregates.

**Key results:** entry raised passenger drivers by 0.22 points of the population 15+ (0.14 to 0.30; base 1.29) and the share with 12+ years of schooling by 5.5 points; hourly earnings of drivers +0.02 log points (−0.02 to 0.06); a third of additional entries came from formal jobs, with nearly as many additional exits to formal jobs; employment effects undetectable (MDE 1.1 points); the effect on formal employment is not identified. Model (after the audit): welfare equivalent to 1.3 to 1.4 annual formal wages per full-time job, 0.6 to 3.8 over the range of the taxi–platform substitution; a domestic owner would add 0.07 if the platform's profit is 5 percent of the fare.

**What failed:** the first version of the labour-supply block (one-level logit) implied that each platform job drew two to four people into work; replaced before the plan by a three-level nest. The first extraction ran out of time and memory and was rewritten to read only the needed columns. An independent audit agent reproduced the survey estimates and the tables and reported 19 findings, the main ones a post-2020 tax applied to a 2018 shock, undisclosed longer pre-trends, and coding noise in the flows; all were fixed (D-097). The baseline model overpredicts the displacement of taxi drivers (D-095). The pre-trend test fails for formal employment. The IDB driver surveys could not be opened, so average hours come from a search extract.

---

## 2026-12-11 — Session 39: presentation for Port of Spain (14 December 2026)

**Prompt (user):** a 10-minute presentation following Marco Llinás and Sheldon Mc Lean: a Caribbean productivity diagnostic and the PDP inventory; then 2000–2024 instead of 2000–2019 for the productivity slides.

**Done:** 12-slide PowerPoint deck built from the generated outputs (not committed; delivered to the author). Added a 2000–2024 decomposition table to the carib_pdp pipeline with an identity check (D-089).

**Key results:** 2000–2024, chained prices: resource and energy economies 3.07 percent a year, almost all Guyana (11.59); tourism and services 0.20; mixed −0.39; Dominican Republic and Haiti pooled 1.65; six of twelve economies negative. Reallocation adds at most 0.29 points, entirely through other services in the tourism economies.

**What failed:** the first draft of the deck said initiatives per country ranged from 11 to 44 (Cuba has 8) and that trade received no initiatives; both corrected before delivery.

---

## 2026-12-11 — Session 38: decomposition of output per working-age person written out in the productivity app

**Prompt (user):** after a discussion of an email thread in the Division on whether productive development should be defined by labour productivity alone or by output per working-age person, make the decomposition Y/PET = (Y/L)(L/PET), with Y/L expanded by sector, clear in the outward-facing app; decide between a note, a changed chart or a new one.

**Done:** the existing *Output per working-age person* page already charts within, structural and employment-rate terms and the horizon statistics, so no chart was added. The page now writes the identities in LaTeX and states the log rescaling of the shift-share terms as implemented; the *Ladder* page states that its area is Y/PET and links to the decomposition; the horizon heading is no longer a question (D-088). Checked with AppTest and browser screenshots of both pages.

**Key results (read from `empirics/output/lac_lp/ladder/horizon.csv`, all countries, pooled windows 1991–2024):** the productivity and employment-rate terms have opposite signs in 0.50 of 1-year windows and 0.41 of 20-year windows; the employment-rate term is the larger in 0.34 and 0.13; its share of the variance of growth of output per working-age person is 0.27 and 0.08; productivity rose while output per working-age person fell in 0.06 and 0.02.

**What failed:** nothing.

---

## 2026-12-10 — Session 37: findings page of the Caribbean PDP app

**Prompt (user):** a dashboard built around the messages of the note to Nicolo (dispersion, distribution across fields, evaluation, scarce modern instruments against common tax incentives, regional initiatives), plus a sector message; dispersion as nested circles of countries, bodies and initiatives, not a treemap.

**Done:** kept one app and added a landing page with six findings (D-087); circle-packing layout computed in step 04; reviewed list of competitive and risk-capital schemes with its rule; tests for every number quoted and for the geometry of the circles.

**Key results:** 16 competitive or risk-capital schemes (12 financed by development banks and donors, 3 by national budgets, 1 not established) against 49 tax incentive regimes, one aimed mainly at R&D. Technology extension is mostly agricultural (43 of 56). 198 of 335 initiatives are horizontal; of the 137 that target a sector, 75 target agriculture. 20 initiatives cover more than one country, 14 of them run by ten regional bodies.

**What failed:** the count of nine competitive schemes, all externally financed, given to the author on 9 December for an e-mail, was too low and partly wrong; a wider search of record text and a reading of each hit gave 16, three of them domestically financed. Corrected here (D-087). After deployment the findings page failed with a KeyError: Streamlit Cloud pulled the new code without restarting, and the cached tables were the old ones. The table cache is now keyed on each file's modification time.

---

## 2026-12-09 — Session 36: development-bank pass and Draft 6 of the Caribbean PDP report

**Prompt (user):** run the development-bank pass, add the structural-term footnote (outward facing), and propose a structure and analyses for an app before building it.

**Done:** in wanderdata/CaribbeanPDP, coded 21 operations of development finance institutions with private intermediaries (C-017) and added four summary tables (C-018), commits 5dc7de2 and 9108cc8, CI passed. Here: copied the tables to inputs/dril, made every inventory number in steps 07 and 08 follow the tables, added the 3.2 footnote, rebuilt Draft 6 (tracked and clean) and the workbook, and added tests (D-082).

**Key results:** 335 initiatives; donor share of initiatives with known funder 31.7 percent (26.7 in Draft 5), 35.9 with regional bodies; finance is the largest field with 91 initiatives, 42 of them donor-financed. The Dominican Republic (37.5 percent) and Jamaica (40.7) change most; only The Bahamas and Saint Kitts and Nevis remain below a tenth. Fragmentation figures are unchanged because the new operations are run directly by the lenders.

**Later in the session (user):** make CaribbeanPDP public (the author released it as is, C-019 there; the visibility switch is the author's step because repository settings cannot be written from the workspace); build the app with the register withheld and budgets preliminary. Built `apps/carib_pdp/` with five pages and step 04 of the pipeline (D-083); every page passes AppTest and was checked in a browser screenshot. Then (user): treemaps and a filterable initiative dashboard; added three treemaps and an explorer page that stays off until the author enables it (D-084). Record notes containing dollar signs were rendered as formulas by Streamlit; text from records is now escaped. The first Streamlit Cloud deployment failed at the first import, most likely because the dependencies did not install on a Python version below 3.12 (numpy 2.5.3 requires 3.12); the author was asked to redeploy with Python 3.12 or later. Finally (user), the explorer was made public (D-085), and a sentence on tax incentives and R&D was added to the conclusion (D-086).

**What failed:** LibreOffice displayed footnote texts by id rather than by reference order, so the new 3.2 footnote showed under the section 5.5 reference in the rendered PDF; Word files were correct. Footnotes are now renumbered in reference order. Several figures in search extracts did not match the operation pages and were not used.

---

## 2026-12-02 — Session 35: audit of one productivity figure in the Caribbean PDP report

**Prompt (user):** pick a random figure from the paper, preferably the productivity section, and check it rigorously.

**Done:** drew one of seven section 3 figures at random (seed 20261202): 'reallocation added between −0.01 and 0.29 percentage points a year in the four pooled groups, 2000–2019, chained prices'. Recomputed the McMillan-Rodrik terms with independent code from the processed panel; checked panel cells against the raw UN AMA files (Saint Lucia and The Bahamas, 2000 and 2019, other activities and MIU, current and constant prices) and against the ILOSTAT modelled employment file (Saint Lucia 2000, all sections, ISIC4 to seven-sector mapping); checked coverage (balanced, 2000–2019, all sectors); compared price bases; decomposed the tourism-group structural term by sector and compared modelled with survey employment for The Bahamas, Saint Lucia and Barbados.

**Key results:** the figure reproduces exactly (−0.0073 resource and energy; 0.2908 tourism and services; 0.2461 mixed; 0.1870 other Caribbean). Raw cells and the sector mapping match. The sign is robust to the price base (tourism group 0.24 final, 0.26 initial prices). Every 2000–2019 employment series in the tourism group is an ILO modelled estimate (source XA); with survey employment the structural term is similar (Saint Lucia 0.63 against 0.56; The Bahamas 0.12 against 0.15, initial prices, survey end years) but the within term changes substantially (Saint Lucia −0.37 against −0.82) because employment levels differ. The whole tourism-group structural gain comes from other services (+0.39 pp; all other sectors net −0.10), whose value added per worker includes imputed rents of owner-occupied dwellings and public administration; its relative productivity fell from 1.38 to 1.19 while its employment share rose from 35.8 to 41.6 percent. The Bahamas weighs 59–65 percent of the group's value added; three of four countries have a positive structural term of their own.

**What failed:** nothing; the caveats are recorded as OQ-96.

---

## 2026-12-01 — Session 34: anticipated review and fourth revision of the Caribbean PDP report

**Prompt (user):** comments a reviewer with Marco Llinás's agenda would make; then a prioritized list of changes, with the author's guidance (subsidiarity in economist's terms; 'fiscally light' only, defined; the inventory confirming small, unlinked, unevaluated efforts, with breadth of scope and examples; candidate sectors in depth; a note on the method and validation by governments; no firm-level analysis for now); then implement them as the author.

**Done:** `08_revise_report.py` applies the changes to Draft 4 as tracked edits (D-081): summary; institutional paragraph in 2.4; subsidiarity in the Figure 1 note, 2.2, 4.3 and table 1; fiscally light defined in 4.1; regional cluster programme and candidate driving sectors (table 3) in 4.4; internationalization through the CSME, the EPA and the Latin American agreements in 4.10; fragmentation measure and breadth of scope in 2.4, 5.4 and the conclusion; method footnote and government review in 5.3 and 5.9; new section 6 (six recommendations, table 6); conclusion renumbered 7; 'Draft narrative' removed; Oates (1972) added to the references. The workbook's inventory table becomes Table 5. The whole chain (v3 to Draft 4 to Draft 5) reruns from the author's v3 and passes the redline check.

**Key results:** the 294 initiatives run by national and regional bodies belong to 164 bodies, of which 101 run one initiative and 136 run one or two.

**What failed:** the first footnote anchor in 5.3 was split across runs by the earlier tracked edit; the reference is now placed at the end of the paragraph. Oates (1972) is cited from memory.

---

## 2026-12-01 — Session 33: inventory results in the Caribbean PDP report; style revision

**Prompt (user):** which analyses of the DRIL inventory to use in the report, with graphs; then, on the author's draft v3 (his own edits made without tracking), place analyses 1, 2, 3, 5 and 6 (not the executing-agency one) in the document with citations and notes; revise the writing following his edits (descriptive headings in World Bank or IDB style, claims stated and cited instead of 'ECLAC proposes', fewer signs of generated text); attribute all of the agent's comments to him; deliver a tracked Word file, a clean Word file with a few comments for the Port of Spain office, and an Excel file with the figures, one per sheet.

**Done**
- CaribbeanPDP: `scripts/summarise.py` and `data/summary/` (C-016 there), copied to `empirics/code/carib_pdp/inputs/dril/` (D-080).
- `inventory.py`: titles, notes, specifications of graphs 9-12, table 4 and every number in the new section 5; `charts.py` gains stacked bars and a colour override (fifth categorical colour and a neutral grey from the reference palette); workbook gains sheets Graph 9-12 and Table 4; tests for the inventory tables and specs.
- `07_revise_report.py` (run by hand on the draft): section 5 rewritten as results (5.1-5.9), table 3 replaced by the codebook as applied, a footnote on the definition of external finance, a reference entry for ECLAC (2026d), a roadmap paragraph in the introduction, cross-references to the inventory in sections 2.4, 3.3, 4.1, 4.3-4.11 and 6, about 90 tracked style edits, assessment boxes relabelled ('Policy assessment', 'Current instruments', 'Conditions for success'), comments on graphs 6-8 rewritten as requests to the Port of Spain office and two new ones (D-079). Earlier insertions are kept intact: new insertions inside them are moved out so the redline check against the draft passes.

**Key results:** 314 initiatives; four fields (finance 70, technology extension 56, entrepreneurship 51, investment 40) hold more than two thirds; STI, digital and clusters with governance 28. Development banks and donors finance 26.7 percent of initiatives with a known funder (31.2 with regional bodies); all 49 tax incentives and 40 investment initiatives are domestic; by country from 4.0 percent (The Bahamas) to 62.5 (Haiti), five countries at 50 or more. 177 horizontal; agriculture 75, tourism 26; in the tourism and services economies 34 of 134 initiatives target agriculture (3.0 percent of their employment) and 14 tourism. Budget found for 29.8 percent of initiatives with a budget line, start year for 48.7 percent, evaluation or monitoring report for 2.

**What failed:** the first redline check failed because the earlier tracked insertions, now attributed to the author, were edited in place; fixed by moving new insertions out of old ones. The first Table 3 used the numeric table layout (right-aligned text). The per-country donor shares first given in chat used all records as denominator (corrected, CaribbeanPDP C-016). The decision log has two entries numbered D-074 from earlier sessions; left as recorded.

---

## 2026-11-30 — Session 32: STI institutions and public budgets; ministry or coordinating office (WP10)

**Prompt (user):** find data and simple graphics on how much STI-related institutions weigh against public budgets in LAC countries, with a few extra-regional examples; deeper analysis; the main question is whether it is better to have a ministry dedicated to STI or an office in the executive that links the relevant institutions; do it in the repository with an app, using time series where possible. Mid-session the author redirected the main measure to the budgets of ministries and other STI-specific bodies, with R&D as background.

**Done**
- Data access: from the workspace only GitHub is reachable. Used the GMD repository on GitHub for IMF WEO general-government expenditure (D-074); transcribed RICYT's annex of *El Estado de la Ciencia 2024* through web fetch (D-075); built a dated classification of the lead STI body for 24 LAC and comparator countries with legal sources where verified (D-076); collected sourced budget points for lead STI bodies and Argentina's science budget function by institution (D-077). Asked the author for official series (OQ-92).
- Pre-analysis plan `papers/WP10_sti_governance/00_pre_analysis_plan.md` committed before any comparison (P52–P54). Pipeline `empirics/code/sti_gov/` (panels, estimates, report, tests including synthetic recovery of injected effects), CI step; app `apps/sti_gov/` (five pages, AppTest, screenshots checked); paper `WP10_sti_governance.md`.

**Key results:** lead STI bodies receive about 0.06–0.7% of national budgets in the sourced points (Colombia 0.23% of the PGN in 2013, 0.06% in 2026; Chile 0.67% in 2023; Mexico Ramo 38 0.42% of programmable spending in 2021; Brazil MCTI 0.36% of federal payments in 2024). Argentina's ministry and funding agency held 6.5–16.8% of the science budget function in 2013–2022 (CONICET 28–37%). P52 inconclusive (one of four events beyond noise: Argentina's 2020 restoration, +0.58 log points). P53 rejected: pooled DiD −0.058 log points, placebo q90 0.169, MDE 0.170 (inconclusive with Guatemala added). P54 rejected: centre-of-government coefficient −0.84 log points (90% interval −1.45 to −0.23, n = 15), leave-one-out −1.07 to −0.60. Government-financed R&D in Latin America, latest year, 0.10–1.34% of general-government expenditure.

**What failed:** RICYT, OECD, UIS, IMF, ECLAC and budget portals unreachable; web fetch refuses URLs not returned by search, so year-by-year budget pages (BCN, Portal da Transparência) could not be read; the Transparência page ignores the year parameter. The RICYT annex rows came without column positions; placement by blanks and three printing errors are documented (D-075). The first timeline chart drew invisible bars (grouped bars on a categorical axis); fixed with overlay. The P52 noise band was first drawn one-sided.

---

## 2026-12-01 — Session 32: review of the report's headings and sources; DRIL pilot set up

**Prompt (user):** proposals for informative section titles without strong references to ECLAC; explanation of graph 1's two panels; where the cluster and STI counts came from; review of four ECLAC documents (Panorama 2024; Panorama 2025, chapter II; Panorama 2026, chapter II) and of the technology extension and cluster platform files; options for mapping Caribbean PDP initiatives; then a DRIL pilot in a new repository.

**Done:** proposed headings (not applied; the author edits the document). Traced the counts of graphs 4 and 5 to the draft itself: they are not in the cited sources (OQ-90). Created `wanderdata/CaribbeanPDP` (private) with protocol draft 0.1, codebook, 236 units, stage instructions, seeds (93 technology extension and 14 cluster records for the Caribbean), validator, tests and CI (D-074).

**What failed:** the earlier sessions used counts from the draft for graphs 4 and 5 without checking them against the sources; the figures and notes were labelled as unchecked (OQ-90), but they should not have been drawn before the check. The graph 1 panel labels ("Decomposition", "Structural change") were unclear; better labels proposed, not yet applied.

---

## 2026-11-25 — Session 31: figures for the Caribbean productive development policy report

**Prompt (user):** whether the session has the project's productivity data and discussion, especially on the Caribbean; how to fill the gaps in the report *Productive Development Policy in the Caribbean* (draft narrative, October 2026, supplied as .docx) with the repository's analysis and other sources; then, working only with data in hand, insert the figures with ECLAC-style titles and notes as document text, figures as Excel charts where simple and SVG otherwise, no PNG; the Dominican Republic, Haiti and Cuba as "other Caribbean economies"; graph 2 relative to the group average instead of EU = 100; national figures in an annex where useful.

**Done**
- New project `empirics/code/carib_pdp/` (D-072): figure data from the lp outputs and lp's pooling function; graph 1 (decomposition by country and production type, 2000–2019 and 2019–2024, chained prices, with a detail panel for the structural term) as SVG; graphs 2 (employment shares and relative productivity by sector and type, 2024), 4 (cluster initiatives) and 5 (STI instruments) as native Excel charts; workbook with every graph's and annex table's data, titles, units, sources and notes; tests (identities, agreement with lp, single-country pooling, chart parts, tracked-change helper); added to CI.
- `05_insert_docx.py` (run by hand, report not committed): replaced the placeholders of graphs 1, 2, 4 and 5 with ECLAC-style text and Word charts or SVG; new bullet for other Caribbean economies (3.1); new lead and four paragraphs in 3.2; real employment figures in 3.4 instead of the illustrative example; in-text references to graphs 4 and 5; annex tables A.1–A.3; comments on graphs 3 and 6–10 saying what data they need. All changes tracked; validated against the OOXML schema and rendered in LibreOffice.
- `scripts/check_outputs.py` skips SVG like PNG; requirements gain XlsxWriter, python-pptx and lxml (pinned). Registers: D-072, OQ-90, OQ-91, L209–L210.

**Key results** (chained prices, pp/yr): in 2000–2019 the structural term of the four pooled groups ranged from −0.01 (resource and energy) to 0.29 (tourism and services); tourism and services productivity grew 0.10%/yr (structural 0.29, within −0.19); mixed economies −0.47%/yr (within −0.71); resource and energy 1.91%/yr, almost all within sectors (structural −0.26 at initial-year prices); other Caribbean (DOM, HTI) 1.84%/yr. Country structural terms 2000–2019 from −0.31 (Guyana) to 0.73 (Saint Lucia); sign depends on the price base in Barbados and the Dominican Republic. 2019–2024: Guyana 34.5%/yr chained (79.1 at initial-year prices); elsewhere growth from −4.9 (Suriname) to 4.7 (Belize). 2024: trade, restaurants and hotels plus other services employ 55–73% of workers across groups; mining and utilities has the highest relative productivity in every group (6.6 times the average in resource and energy economies, 6.2% of employment there). Seven of twelve economies with ILO estimates had fewer than 300,000 people employed in 2024.

**What failed:** the first SVG of graph 1 put the structural term on the same axis as total growth, where it could not be read; a detail panel was added. python-pptx writes negative chart axis ids, which fail the schema; replaced. The first tracked edits split deletions around the insertion and put "(graph 4)" in the wrong place; the helper now works on whole words and has a test. Value axes of the bar charts first sat at the top because categories run top-down; fixed in both renderers. Graphs 4 and 5 rest on counts cited in the draft, not checked against the sources (OQ-90).

**Second round (same session).** Prompt: given the numbers, which parts of the text need correction or larger change (listed for review, not applied); then the rule that results must not change the narrative but may qualify it; a box on productivity in tourism as a separate document; apply the changes as tracked edits.
- Revised draft rebuilt from the original with all changes tracked (D-073); Box 1 as a separate Word document with Graph B1 as a Word chart; workbook gains a "Box 1" sheet; tests for the box's sign claims and the new text.
- Key results for the box (tourism and services economies pooled, 2000–2019, chained): within-sector term −0.19 pp/yr, of which other services −0.40 and trade, restaurants and hotels +0.08; other services also give 0.39 of the 0.29 structural term; signs the same at initial-year and final-year prices. Real relative productivity of other services fell in all four economies (0.64 to 1.83 log points a year).
- What failed: in LibreOffice the box first moved whole to page 2 because of keep-with-next settings inside the one-cell table; removed.

---

## 2026-11-17 — Session 30: literature note on the allocation of innovative effort; data plan for the DENUE study

**Prompt (user):** discussion of Baumol (1990) — whether it is the cost-disease paper (it is not; that is Baumol 1967 and Baumol and Bowen 1966); the author's reading that innovation, his preferred term, takes non-economic forms with spillovers and that Roman inventions did not transfer to production; whether some innovation, such as an added supply-chain link, is neutral for growth; whether spending on it is multiplicative in a closed economy. Register the worthwhile points; then the data needed for the DENUE study.

**Done**
- Literature note 10 (`docs/literature/10_allocation_of_innovative_effort.md`): Baumol (1990); the author's views, attributed; adoption conditions (payoffs, relative prices, complementary capabilities, diffusion of knowledge); a classification of innovation by its effect on production possibilities (resource-saving, variety or quality, redistributive, destructive); intermediation and when it raises productivity; demand multipliers against growth, with the Lewis exception for informal retail.
- Theory note 04 §5.3: paragraph on intermediation margins in the static term.
- Follow-up request: cite how others have divided innovative activity and propose extensions. Added to note 10 a table of ten classifications by criterion (Schumpeter; Oslo Manual 2005 and 2018; Freeman–Perez; Bresnahan–Trajtenberg; Abernathy–Clark and related management taxonomies; growth-model channels including Garcia-Macia–Hsieh–Klenow and Akcigit–Kerr; Acemoglu–Restrepo; Lall, Comin–Hobijn, Cirera–Maloney; Baumol, Murphy–Shleifer–Vishny, Mankiw–Whinston, Cunningham–Ederer–Ma; Gault, von Hippel) and seven proposed extensions, none adopted (OQ-87 updated). Register L188–L208 (seven verified online: L190, L193, L198, L199, L200, L203, L206).
- Registers: OQ-87 (classification of innovative activity, left open at the author's request), OQ-88 (price-response test of resource-saving against redistributive innovation and intermediation), OQ-89 (opportunity cost of labour in informal retail); L179–L187 (all from memory).

**Key results:** none empirical. The classification of innovation types is deliberately not fixed.

**What failed:** nothing.

---

## 2026-11-16 — Session 29: theory note on unbalanced growth and the reallocation term; explainer page

**Prompt (user):** develop the theory of Baumol's cost disease and its relation to the McMillan–Rodrik decomposition, with extensions for developing economies, in the repository and in an interactive explainer tab of the app; keep the data list for a planned DENUE study of rents and innovation in Mexico.

**Done**
- Theory note 04 (`docs/theory/04_unbalanced_growth_and_reallocation.md`): three-sector model with markups, an informal wage gap and partial wage pass-through. Results: the relative-price slope of step 09 equals −1 plus the covariances of wage and markup growth with productivity growth over its variance, so −(1 − φ) with constant markups; the static term at initial-year prices weights employment changes by wages times markups, so it is zero in Baumol's case at chained prices, negative when informal employment grows, and positive when employment grows in high-markup sectors. Propositions P48–P51.
- Model code `apps/productivity/unbalanced.py` with tests of the identities (`apps/productivity/tests/test_unbalanced.py`) and a new page 'Unbalanced growth and the decomposition' in the productivity app (D-070), including an interaction test of the presets.
- Registers: D-070, D-071 (planned DENUE study), OQ-84–OQ-86, L173–L178 (two verified).

**Key results (illustrative parameters, not calibrated):** in Baumol's case the static term averages 0.000 points a year at chained prices and −0.19 at year-0 prices for the same economy; with ρ = 0.45 and φ = 0.5 the model reproduces a slope of −0.50, near the regional estimate of −0.48 (2000–2019).

**What failed:** browser automation could not operate Streamlit's dropdown for screenshots of the presets; presets were checked with AppTest instead.

---

## 2026-11-16 — Session 28: causal designs with the ENOE–PIBE panel; plan for study 9.8 (minimum-wage bite)

**Prompt (user):** asked for causal designs using the ENOE–PIBE link; chose the minimum-wage bite design.

**Done**
- Proposed six designs (minimum-wage bite 2019–2024; US tariffs on China 2018–19 as trade diversion; Chinese import competition in the 2000s; automotive plant openings; the 2014 oil collapse; Jóvenes Construyendo el Futuro). Chose the first, whose data are in hand.
- Verified the minimum-wage schedule 2016–2026 (L169).
- Feasibility check of the treatment only: 2018 bite across state × activity cells (national 12.8%; 479 cells with ≥ 100 workers; median 7.8%, IQR 3.7–15.9%).
- Pre-analysis plan for 9.8 written and committed before any outcome was computed (D-068, P44–P47, L170–L172).

**Key results (9.8 draft v0.1, per 10 points of bite, 2022–2024 vs 2018):** wages of wage employees +3.4% (2.5 to 4.4; pre-trend p = 0.016, mean reversion around 2018); informal wages +2.6% (1.5 to 3.7; p = 0.080); employment −1.5% (−3.6 to 0.7); formal share +0.5 pp (0.2 to 0.7); value added per worker +1.6% (0.0 to 2.8) with value added unchanged. P44 inconclusive, P45 rejected, P46 supported narrowly (mirrors employment; not robust), P47 inconclusive (pre-trend rule). With the 2017 bite, pre-trends pass and wage and formality results are smaller but similar.

**What failed:** the shared fixed-effects routine (QR without pivoting) gave wrong coefficients with three sets of fixed effects; fixed with pivoted QR; 9.4's state × quarter robustness row changes slightly, 9.5 unchanged (D-069).

---

## 2026-11-16 — Session 27: selection on the outcome; plan for study 9.7 (productivity by state and activity)

**Prompt (user):** summarise what has been learned about development; asked whether the exercise suffers from looking for causes of an outcome that rarely occurs; asked what else ENOE and PIBE can support; chose to start with productivity growth by state and activity.

**Done**
- Discussion recorded as OQ-80: national productivity barely moved, so WP09's null results are statements about prediction in a low-growth sample (selection on, or restricted range of, the outcome). Synthesis conclusions to be restated after 9.7.
- Checked the committed PIBE files: 41 activities by state, 2003–2024, constant and current prices with implicit price indices.
- Feasibility checks on ENOE only: the four-digit industry code (`p4a`) is complete and stable 2005–2025 at the level used; median state × fine-activity cell about 300 person-quarters a year, a fifth below 100.
- Found that INEGI publishes MEITEF (informal value added, jobs and pay by state, quarterly from 2005); requested from the user (OQ-81).
- Pre-analysis plan for study 9.7 written and committed before any productivity estimate (D-065, P41–P43, L164–L167).
- ENOE extracts for all 72 quarters (2005–2019, 2022–2024) built (step 1).
- MEITEF tabulados received from the user; release creation from this session is refused (403), so the user created the release `inegi-meitef` with the zip; `00_meitef.py` downloads it from there and verifies the hash (tested). A derived annual file and INEGI's file index are committed (D-066, L168). Plan addendum A1 fixes how MEITEF enters the formal–informal split, written before any productivity estimate.

**Key results (study 9.7, draft v0.1):** non-oil labour productivity grew 0.08 log points a year nationally (2005–2007 to 2017–2019); within −0.26, static +0.50, dynamic −0.16. Units range from 1.45 (Zacatecas) to −2.34 (Campeche); 13 of 31 grew, 12 distinguishably. P41 rejected, not robust (3 of 12; inconclusive at 2005–2007 prices, fine classification and hours). P42 supported (ρ = 0.71, 0.52 to 0.83; split-sample 0.58 and 0.53). P43 rejected (corrected pass-through 0.16, 0.06 to 0.24). In the Bajío, growth came from reallocation into machinery and transport equipment, whose measured productivity fell (OQ-82). Sampling error biases the dynamic term by about −0.16.

**What failed:** first feasibility script assumed `fac` exists in every year; files from 2021 have only `fac_tri`. First bootstrap was not calibrated to state population and overstated sampling error about sevenfold (D-067). ENOE codes oil extraction as 2110, not 2111 as the plan assumed; first run left oil workers in non-oil mining and was replaced. Allocating MEITEF informal value added at fine-activity level capped 13% of cells; the plan's group-level allocation caps 2%. A shell heredoc garbled a research-log line (fixed).

---

## 2026-11-16 — Session 26: independent audit of WP09, corrections, change of style, synthesis

**Prompt (user):** go ahead with the audit, register the changes, and take the opportunity to shift the style and tone: clear technical communication rather than headlines, for papers and all online content.

**Done**
- An agent that had not seen the work audited studies 9.1–9.6 against their plans, code and outputs from a frozen snapshot. Each finding was logged and either corrected or recorded as a disclosed departure (D-064).
- Style rules for papers and online content written into CLAUDE.md (D-062, D-063): argued prose, no bold lead-ins or emphasis, neutral titles, estimates with units, sample, interval and base, verdicts in a separate subsection.
- All six WP09 papers rewritten in that style (9.1 v0.3, 9.2 v0.2, 9.3 v0.2, 9.4 v0.3, 9.5 v0.2, 9.6 v0.2); app titles and results boxes rewritten; programme README retitled.
- New analyses after the audit: 9.1 manufacturing comparison conditional on the earnings-rank decile and decomposition without agricultural origins; 9.2 reweighting for earnings non-response (`profiles/06_reweight.py`); 9.4 comparison of existing and added sampling units in 2019 (`border_mw/07_units.py`).
- Synthesis of the programme drafted (`papers/WP09_jobs_mexico/00_synthesis.md`, v0.1).

**Key results:** the 9.1 manufacturing advantage in upward moves disappears with the rank control (−0.008 before, +0.027 n.s. after); excluding agricultural origins, size × formality still explains more than sector. Reweighting raises 9.2 profile heights (all 25.7% to 28.6%, formal 25.4% to 28.1%, informal 15.6% to 16.6%) without changing comparisons. The corrected 9.4 missing-jobs estimate fails the pre-trend test (p = 0.018) and is now reported as descriptive; the formal-only bound is −2.4 to −4.5. Status of P29 recorded as a departure from the literal rule.

**What failed / corrections:** numbers corrected after re-checking or the audit: 9.3 share of the within term (26%, not a fifth); 9.6 Coahuila rank, label of the 0.97 persistence figure, P40 upper bound 0.55; 9.5 micro share of informal entry jobs 42%; 9.2 formal reweighted difference 2.8; 9.1 coverage 37–71% and attrition changes up to 0.003. Two plan tests (P34, P38) could hardly have failed (OQ-78). Rewriting the literature CSV altered its line endings; restored and edited row by row.

---

## 2026-11-16 — Session 25: study 9.6 (where workers move up)

**Prompt (user):** continue; then supplied INEGI's state GDP (PIBE) open-data files and the national-accounts methodology book, asking that they be kept on GitHub.

**Done**
- Pre-analysis plan committed before state estimates (D-059, P38–P40), while the GDP file was requested.
- PIBE zips committed unmodified in `empirics/data/source/inegi/` with excerpts of the methodology (§4.3 PIBE, §4.4 informal economy); loader `states/gdp.py` (states add up to the national total); D-060. A GitHub release for the 41 MB book could not be created from this session.
- Code `empirics/code/enoe/states/` 00–04: state boundaries, extracts of all quarters, one-year panels (3.68 million people, 2.80 million linked), sparse LPMs with 32 state effects and clustered variances, signal and persistence, growth tests with bootstrap over states; tests; paper; app page 9.6.

**Key results:** adjusted one-year informal-to-formal rate 6.3% (Querétaro) to 19.1% (Guerrero), signal share 0.98 (P38 supported); correlation of state rankings 0.96 between 2005–2011 and 2012–2018 and 0.97 into 2022–2025 (P39 supported); rank correlation with growth of GDP per person 2012–2019 0.32 (0.01 to 0.55), 30 states (P40 supported, narrowly), 0.40 with non-oil GDP for 32 states, none over 2005–2019 as a whole. Mobility unrelated to the formal share (−0.01).

**What failed / corrections:** the draft paper overstated the disattenuation correction (0.04, actually 0.03) and gave an untested explanation for the effect of adjustment on M2 (replaced by the variance ratio, 3.7); P40's upper bound corrected from 0.56 to 0.55.

---

## 2026-11-13 — Session 24: study 9.5 (where careers start)

**Prompt (user):** take the next step.

**Done**
- Found that ENOE asks everyone not employed whether they have ever worked (P2H), with the same codes 2005–2026; defined first-job entrants from it.
- Literature checked (Cruces, Ham & Viollaz 2012; Conover, Khamis & Pearlman 2021; Donovan, Lu & Schoellman 2023).
- Pre-analysis plan committed before outcomes (D-057, P34–P37).
- Downloaded every CSV quarter (`00_fetch.py --all-csv`, 2.6 GB, uncommitted); code `empirics/code/enoe/first_jobs/` 01–04; tests; paper; app page 9.5.

**Key results:** 70 panels; 47,186 first-job entrants aged 15–24. 85% of first jobs informal (68% of all young workers' jobs): P34 supported. Informal first job vs still not working: +3.4 pp formal three quarters later, from 2.5%: P35 supported (a weak stepping stone). Formal vs informal first job: +34 pp: P36 supported. Informal wage job with premises vs own-account/unpaid: +4.2 pp: P37 rejected (below 10). Half of informal entrants and a third of formal entrants not working three quarters later.

**What failed / corrections:** INEGI renamed `ent` to `cve_ent` from 2025Q3 (reader fixed); a module-name collision between the 9.4 and 9.5 `01_extract.py` sent step 3 to the wrong folder; a constant control made a subsample singular; the clustered probit ran out of memory (simplified, D-058). The draft paper said 73 panels; corrected to 70.

---

## 2026-11-13 — Session 23: study 9.4 follow-up, why earnings reporting fell (OQ-70)

**Prompt (user):** next step.

**Done**
- Read ENOE's file description for the follow-up income question (P6C: below, equal to, or in ranges of the minimum wage read out by the interviewer; `ingocup` is zero for range answers).
- Addendum A1 to the 9.4 plan (H-A, H-B, corrected bins) committed before tabulating P6C by zone or period (D-056).
- Found and fixed: some 2016–2019 COE1/COE2/HOG/VIV files carry a UTF-8 byte-order mark that `enoe_io.read` left in the first column name; no earlier output used an affected column (output check unchanged).
- New step `06_ranges.py` (answer shares, range answers converted to income intervals with `salario`, corrected bins, DiD and event studies); test of the allocation; report, paper (v0.2) and app page updated.

**Key results:** of the 7.8-point fall in amounts reported, range answers +1.6 (−1.0 to +4.1) and refusals/don't know +6.3 (+1.6 to +10.4): H-A inconclusive. 'Equal to the minimum' +1.2 points (from 0.5%), 79% of the rise in range answers: H-B supported. Corrected bins: missing −5.6 per 100 people 15+ (−7.1 to −3.9), excess +3.5 (+2.2 to +5.4), corrected share below the minimum −11.8 points without a pre-trend (p = 0.18); missing jobs bounded at −2.6 to −5.6, excluding zero.

**What failed / corrections:** the byte-order mark (above). The bounds reported in v0.1 of the paper (−0.2 to −4.0) are superseded by the corrected bins.

---

## 2026-11-13 — Session 22: study 9.4 (the 2019 border minimum wage)

**Prompt (user):** do 9.4 now, before deploying the app; add municipality maps before, during and after the change ("the visual of a diff-in-diff with a discontinuity"), adapted to keep rigour.

**Done**
- Literature checked (Campos-Vázquez & Esquivel 2021; Alvarado Pérez et al. 2023; Cabrera-Hernandez & Duval-Hernández 2026; the tax decree).
- Design checks before the plan: municipalities identified by `mun`; ENOE's `zona` marks the zone from 2019; all 29 sampled zone municipalities are on the decree list. Found that INEGI enlarged the sample in the zone only, in 2019Q1 (sampling units 1,169 → 2,029).
- Pre-analysis plan committed before any outcome (D-054, P31–P33). Main sample: sampling units observed in 2016–2018.
- Code `empirics/code/enoe/border_mw/` 00–05: CONABIO/INEGI boundaries and distance to the zone's edge; persons and linked pairs 2016Q1–2020Q1 (linkage 91.5–93.2%); municipality × quarter cells; DiD with restricted wild cluster bootstrap (tested on synthetic panels, including size with few treated clusters); event studies; earnings bins; maps with empirical Bayes shrinkage; discontinuity plot.
- Paper, app page 9.4 (maps, distance plot, event studies, bins, flows, robustness).

**Key results:** employment rate +0.9 pp (−0.1 to +1.8); share of wage employees reporting below the new minimum −8.4 pp from 47%, with formal jobs shifting from just below to just above it; but earnings reporting fell 7.8 pp in the zone at the same time, matching most of the missing jobs (bounds −0.2 to −4.0 per 100 people 15+); log earnings +1.5% (not significant, pre-trend); informal → formal −1.2 pp a quarter (−5.0 to +1.6), so P32 rejected narrowly; P31 and P33 inconclusive under the plan's §6 rule.

**What failed / corrections:** first maps were blank (Plotly geo needs a base map from cdn.plot.ly, unreachable here; switched to MapLibre with the blank style, D-055); polygons reoriented clockwise for d3; distance-plot fits first extrapolated to ±200 km (now observed range only); two statements in the draft paper corrected against outputs (employment range across specifications; exceptions on the map).

---

## 2026-11-13 — Session 21: study 9.3 (a productivity ladder for Mexico with formal and informal steps)

**Prompt (user):** continue to the next study.

**Done**
- Pre-analysis plan (P26 for Mexico, P30) committed before estimation.
- ENOE aggregate cells for all quarters of 2005, 2008, 2019 and 2024 (year × quarter × sector × formality × size); value added split within sectors by labour income (θ 0.5–2, medians, size split); WP08 ladders, dominance verdicts and McMillan–Rodrik decompositions on segments (D-052).
- Paper `papers/WP09_jobs_mexico/9.3_productivity_ladder/01_paper.md`; app page "9.3 A productivity ladder for Mexico"; tests.
- Study 9.2 size labels corrected (D-053) and outputs regenerated.

**Key results:** no verdict changes in any period or specification (P26 rejected for Mexico). Between-segment reallocation within sectors, 2005–2019: +0.071 pp a year against a sector-level within term of −0.268 (26%), so P30 is supported narrowly at θ = 1 but not robustly (13% at θ = 0.5, 10% with the size split). In 2005–2008 the sector-level within gain (+0.23) was all formalisation. Safeguard rules not triggered (income ratios 0.34–0.70; reporting gaps < 20 pp).

**What failed / corrections:** the 9.2 size groups had been mislabelled as cut at 10 workers (D-053). The first draft of the paper's explanation of the unchanged verdicts was written before checking sector productivity changes; corrected against the data.

---

## 2026-11-13 — Session 20: WP09 as a programme; study 9.2 (experience–earnings profiles)

**Prompt (user):** take the ENOE ideas one at a time, organised hierarchically, with an app where warranted; start with the first (which jobs build skills).

**Done**
- Reorganised WP09 as a programme (D-050): papers per study, shared ENOE code with study subfolders, outputs per study, new app `apps/jobs_mexico/` (overview, 9.1, 9.2); the job-ladder page moved out of the productivity app.
- Study 9.2: pre-analysis plan (P28, P29) before estimation; 21 first-quarter cross-sections 2005–2025 (859,695 baseline observations); cross-sectional profiles with UPM bootstrap; HLT restriction; within-person synthetic profiles from the 9.1 panels; composition decomposition; exploratory diagnostics; paper and app page. Literature L148–L149; OQ-66, OQ-67.

**Key results:** height at 20–24 years 26% (formal 25%, informal 16%; rich countries ≈ 89% in Lagakos et al.); within manufacturing and commerce formal ≈ informal; sector range 15–36%; P28 and P29 rejected. Formal profiles flattened from 36% (2005–09) to 19% (2020–25); informal stable at about 15%.

**What failed / corrections:** five-year cohorts did not identify the HLT model (synthetic test), changed to single years before estimation; the dummy builder compared strings with integers, dropping year and cohort effects (caught by tests; first run discarded); the first full run ran out of memory (sparse normal equations instead); HLT gives negative profiles even on 2005–2018, so the minimum-wage explanation was wrong and the estimates are not used; within-person profiles too imprecise; `to_markdown` needed an unpinned package and was replaced.

---

## 2026-11-13 — Session 19: WP09 first results (ENOE job ladders)

**Prompt (user):** continue the ENOE work; data uploaded as release assets of `wanderdata/enoe_data` (all quarters 2005–2026Q2, four formats, one release).

**Done**
- Fetch step limited to the CSV zips of the ten study quarters; linking of both windows (match rates 0.88–0.93); flows, rates by cell, Shapley decomposition with UPM bootstrap, measurement-error variants, manufacturing-vs-services test, generated report (`empirics/output/enoe/results.md`); results note `papers/WP09_job_ladders_mexico/01_first_results.md`.
- Decisions D-047 (TIPO in the person key), D-048 (choices after seeing data); OQ-63 resolved, OQ-64 and OQ-65 opened.

**Key results:** P-RG3 inconclusive under the plan's rules: size × formality explains more than sector for upward transitions (all variants, including the employer-change version), but not for exits once transitions must be confirmed. Within size × formality cells, manufacturing jobs show more upward movement than service jobs but not lower exits. Same-employer size reports differ 34% of the time over a year; formality 8.7%. Cells explain 1–7% of individual variation.

**Later the same day:** reweighting for attrition (robustness; no change of substance), formality-alone decomposition (removes the advantage for upward moves), earnings growth and transition matrices, results note rewritten as an academic paper with an annex (new standing convention in CLAUDE.md), page 'Job ladders in Mexico' in the productivity app, checked in a browser. Bug fixed: stayers in merged small cells were classed as movers in the earnings table.

**What failed / corrections:** in 2023–24 files 10–13% of person keys were duplicated until TIPO was added; the visit number became text in a merge; 2018–19 files lack MES_CAL (month derived from D_SEM); the job-to-job rate was first computed among recent starters only (26–31%; corrected to 5.6–6.1%); the misreporting check first required the same start month, which is asked only of recent starters (n = 74; corrected to 2,300).

---

## 2026-11-12 — Session 18: defining productive development; ladder of the working-age population

**Prompt (user):** summarise and assess an internal email exchange on whether productive development should be defined by productivity alone or by output per working-age person; propose a definition; then integrate the discussion into the repository. Style instruction: papers and app text should be plain and technical, without dramatic phrasing.

**Done**
- Definition (D-042): productive development as a sustained improvement in the distribution of the working-age population over the productivity of their work, non-employed at zero. Concept note `docs/theory/03_defining_productive_development.md`; propositions P25–P27.
- Pipeline steps `08_ladder.py` (log decomposition of output per working-age person; horizon statistics; ladders; first- and second-order dominance at two price bases; incidence curves; threshold indices) and `09_baumol.py` (relative-price split by sector; cross-sector slope), both scopes, with `ladder.py` and tests on constructed cases plus reference results. Measurement choices in D-043. Existing outputs unchanged.
- Productivity app: pages *Output per working-age person* and *Ladder of the working-age population*; relative-price section on the reallocation page. Checked in a browser.
- WP08 draft. OQ-57 to OQ-62; literature L138–L144. CLAUDE.md: style rule for papers and app text.
- Requested from the user: ILOSTAT `POP_2POP_SEX_AGE_NB_A` and `EMP_2EMP_SEX_AGE_NB_A`.

**Key results:** employment-rate term's share of the variance of growth of output per working-age person falls from 27% (1-year windows) to 8% (20-year); opposite signs in 41–50% of windows at every horizon. 2000–19, grades A/B: 7 of 23 countries show an unambiguous improvement, 9 are ambiguous (including Brazil, whose mean rose); none in 2008–19. Baumol slope −0.48 (2000–19), interval [−0.62, −0.29].

**Later in the session:** the user supplied ILOSTAT total population, ILO employment by age and the WDI 65+ share. Employment by age has no 65+ band and population by age is no longer in the ILOSTAT bulk list, so the 65+ block is not possible from these sources (D-044). Total population now comes from the ILO (adds Cuba and 2024); WP08 numbers unchanged otherwise.

**Continued (user: "ok continue"):** WP08 next steps feasible with data in hand (D-045): PPP frontier line and average gap below 50% of US output per worker (frontier.csv; new section on the ladder page; WP08 §4.6); terms-of-trade term with the average deflator (little difference); Baumol slope between survey years with survey vs modelled employment (−0.30 vs −0.34, 2000–19). OQ-60 and OQ-62 closed. The user approved merging `dev` into `main` as needed.

**ENOE (WP09) preparation:** pre-analysis plan written before opening data (D-046); method details of Donovan, Lu & Schoellman read from the IZA conference version (quarterly flows, tenure-based job-to-job, matching rules, raking; no misclassification correction; Mexico 1995–2017 in their sample); ENOE file description read for keys and precoded variables (P3R_ANIO/P3R_MES give the start date with the current employer). Code in `empirics/code/enoe/` with tests on synthetic panels. Data route: release assets of `wanderdata/enoe_data` (README pushed so releases can be created). Corrected during the work: the first version of `chain` could join two people who share a key at different points of the rotation; rewritten to assign ids link by link, with a test.

**What failed / corrections:** at sector level the share of the population above a frontier line jumps when one large sector crosses it (Panama 5% → 33%), so the average gap is used as the summary. A year selector on the new section could be left with no valid end year; fixed before commit. Figures given in conversation before the pipeline existed used the sum of sector value added for the horizon statistics (25% and 7% of variance) and a 15+ population; the pipeline uses official total value added (27% and 8%). In conversation I said productive development should be measured "net of terms of trade"; volume measures already exclude price windfalls, so the terms-of-trade gain is reported beside the measure instead (concept note §3). The proposed 15–64 working-age definition was dropped (D-043). A "smallest gain across percentiles" statistic was replaced by the share of percentiles that gained, because the narrow top step dominated it. The first draft of the Baumol note stated the direction of measurement-error bias wrongly; corrected before commit. The new ladder page was renamed because the *Sectors* page already has a "productivity ladder" of employed workers.

---

## 2026-11-10 — Session 17: beyond sector shares; three papers to read and replicate

**Prompt (user):** after WP07, broad-sector tests look mistaken; how would one design tests of which jobs, firms, sectors and other levels let an economy grow? Then: choose three recent papers that best develop these ideas, to review, replicate and draw LAC implications from.

**Done**
- Diagnosis of WP07's limits: wrong unit (within-sector heterogeneity), shares are outcomes not causes, "motor" bundles distinct mechanisms. Proposed a six-study programme (external demand shocks; places; firms; jobs; production networks; segments); not yet written up as a plan.
- Selected three papers with criteria fixed in advance (D-041): Lane (2025, QJE), Diao, Ellis, McMillan & Rodrik (2025, WBER), Donovan, Lu & Schoellman (2023, QJE). Citations and abstracts checked on RePEc; Lane's data and design checked in the arXiv version; Donovan et al.'s replication package located (Harvard Dataverse). Note `papers/reading_group/RG01_three_papers.md` with design, replication route, LAC proposition (P-RG1–3) and reading questions per paper. Literature register L135–L137; OQ-54 to OQ-56.

**What failed / limits:** Harvard Dataverse is not reachable from the workspace, so neither replication package's contents could be inspected; whether Lane's package is public is unconfirmed. The papers have not yet been read in full: the note says so, and its magnitudes for Lane come from the arXiv introduction. The II PND sector list and three near-miss citations are from memory.

---

## 2026-11-09 — Session 16: WP07 estimation, dashboard and draft

**Prompt (user):** keep going as far as possible unless an essential piece is missing.

**Done**
- Hausman–Taylor implemented and validated (D-038); RE/FE/BE via `linearmodels`.
- Five- and ten-year panel for 185 countries, 1950–2020 (D-038).
- Replication of S&V in three samples; questions 1–4; specification curve (192 specifications, 4,032 estimates); 68 tests pass across the repository (including WP07 construction rules and reference results).
- Dashboard `apps/motors/` (eight pages), checked page by page in a browser; every factual sentence checked against the outputs.
- WP07 draft (`papers/WP07_development_motors/WP07_development_motors.md`).
- D-038 to D-040; OQ-48 and OQ-49 closed; OQ-51 to OQ-53 opened.

**Key results:** S&V's unconditional manufacturing effect does not replicate (main HT −0.047, p = 0.23, vs +0.045); their interactions replicate almost exactly without former planned economies (−0.240 vs −0.241; +0.038 vs +0.027) but reverse without commodity exporters, because the income-gap interaction rests on 13 Gulf observations. Since 1990 the manufacturing share predicts slower growth (robustly negative 1990–2005, leaning negative 2005–20). LAC is never robustly different from the rest. No sector share robustly predicts faster growth after 2005 except agriculture (room to reallocate); services, and finance/business/government/personal services, robustly negative. In the ETD, manufacturing's employment share (not output share) predicts growth; business and financial services are drags.

**After deployment:** the overview's headline chart rendered blank on Streamlit Cloud. Cause: legend-only traces added after the last visual check made Plotly type the y axis as numeric, hiding the sector rows. Fixed by declaring the axis categorical; a new test fails any chart without data points or with legend-only traces on an untyped categorical axis (verified to fail on the broken version). Lesson: re-run the visual check after every chart change.

**What failed on the way:** pyarrow string types in PWT and the latitude file; ratio splice producing shares above 100 and inconsistent UN rows (caught by a test); a module-name clash between the two apps' `lib.py` (caught by the test suite); the specification curve silently dropping all ten-year specifications (caught by the dashboard chart); seven errors in page and paper text found by checking every number against outputs (LAC significance with FE, Kaldor range, undervaluation sign, Gulf years, superseded coefficients, a p-value, and an inaccurate claim about the commodity super-cycle). All fixed.

---

## 2026-11-09 — Session 15: WP07 data and literature; pre-analysis plan

**Prompt (user):** update Szirmai & Verspagen ("Bart's paper"): find it, read it, check recent literature, replicate and improve, and present findings in a Streamlit dashboard on four questions (is manufacturing still a motor; was it ever in LAC; why only in some contexts; other candidate motors, especially services).

**Done**
- Source files committed with checksums and licences: PWT 11.0, ETD (2021 release), GGDC 10-Sector (2015 release), Barro–Lee v2.2 (15+, fetched from the dataset's GitHub repository).
- Read the published S&V paper in detail (specification, estimators, tables, thresholds, gaps); mapped the follow-up literature (manufacturing still special; services as motors; LAC); 15 register entries (L120–L134), most abstract-only and marked partly-verified.
- Pre-analysis plan (D-037): data mapping, replication criteria, tests and readings for each of the four questions, pre-specified moderators with predicted signs, specification curve, limits.
- Coverage checks: UN manufacturing shares for 185 countries in 1970 (220 later); GGDC 10-Sector before 1970 for 30 countries (14 back to the 1950s, six Latin American); PWT growth for 111 countries in 1960 and 158 in 1970.

**What failed:** the S&V working-paper PDF host is not reachable from the workspace; the published version on Verspagen's site was. Barro–Lee's current release (v3) has no 15+ file on GitHub; v2.2 has, and is the vintage S&V used.

**Open:** OQ-48 (temperate-climate instrument), OQ-49 (validate a Hausman–Taylor implementation), OQ-50 (tourism data).

---

## 2026-11-09 — Session 14: repository restructuring (on `dev`)

**Prompt (user):** organise GitHub and the visualisation by best practice before the motors project; work on a `dev` branch, move the dashboard, restructure first.

**Done (D-036)**
- `dev` branch created; `main` untouched until the user approves the merge.
- `empirics/code/carib_lp/` → `empirics/code/lp/`; `empirics/dashboard/` → `apps/productivity/`; links updated in READMEs, papers and the dev container (registers keep their historical wording).
- Shared modules `empirics/common/countries.py` and `apps/common/theme.py`; the pipeline config and the app library import from them instead of keeping their own lists and helpers.
- `run_all.py` (both scopes, about two minutes); pinned `requirements.txt` (root and app); `pytest.ini`; 54 tests (country definitions, decomposition identities in every output file, chained-vs-fixed equivalence on one-year periods, reference numbers, every app page in both regions); `scripts/check_outputs.py`; GitHub Actions workflow.
- `CITATION.cff`; licences of UN, ILO and PWT data checked and recorded in the source README.

**Verification:** after the moves, every output was rebuilt from the committed sources. All 77 data, table and figure files are byte-identical to the pre-restructuring versions; the 7 generated Markdown reports differ only in the line naming the code path.

**What failed on the way:** the first GitHub Actions run failed at test collection: plain `pytest` (used by CI) does not put the repository root on the import path, while `python -m pytest` (used for the local check) does, so the shared module could not be imported. Fixed with `pythonpath = .` in `pytest.ini`; the local check now reproduces CI exactly (fresh clone, clean virtual environment from `requirements.txt`, plain `pytest`). Second run passed. Runner image pinned to ubuntu-24.04; actions updated to checkout@v5 and setup-python@v6.

**Next:** user merges `dev` into `main` and changes the Streamlit app's main-file path to `apps/productivity/app.py`; then the motors project (WP07).

---

## 2026-11-09 — Session 13: WP06 (LAC write-up); price-base correction

**Prompt (user):** finish the LAC productivity part: check the dashboard is ready, then write up the results; next, update Szirmai–Verspagen.

**Done**
- Dashboard readiness pass (see Session 12, last bullet), pushed.
- `07_lac_summary.py`: pooled decompositions for LAC, Latin America and the Caribbean (plus Caribbean without Guyana, and without Guyana and the Dominican Republic) at three price bases; country distributions; price-base agreement; pooled sector shares and relative productivity; value-added weights; three figures. Output in `empirics/output/lac_lp/summary/`.
- `papers/WP06_lac_structural_change/` (D-034): data and method changes from WP05, results, robustness, what the evidence does and does not show, links to P2, P3, P7.
- Correction D-035: dashboard default back to initial-year prices, with a robustness verdict for each country-period.

**What failed on the way:** writing the paper showed chained prices are not better-founded than fixed bases, as D-032 had claimed: chaining accumulates annual sampling noise in employment shares (37 of 109 grade A/B country-periods fall more than 0.1 pp outside the fixed-base bracket; Bolivia 2000–19 −0.24 chained vs +0.46/+0.38). Smoothing employment (3- or 5-year moving averages) moved as many cases out of the bracket as into it. Checking every number in the draft against generated output caught five errors (ranges quoted from one or two price bases instead of three, a sector attributed to telecoms alone, and an unsupported claim that the 2000–08 boom raised GDP growth); all fixed.

**Key results:** pooled LAC productivity growth fell from 1.7–1.9%/yr (1991–2000) to 0.30–0.35% (2008–19), almost all within sectors; the pooled structural term is positive at all three price bases after 2000 (0.14–0.17 pp, 2000–19) and sign-ambiguous in the 1990s; static gains with eroding relative productivity in absorbing sectors (70% of countries static > 0, dynamic < 0); 20 of 109 country-period structural terms change sign with the price base; Mexico's productivity fell despite robustly positive reallocation; Caribbean excluding Guyana and the Dominican Republic lost 1.4–1.5%/yr of productivity in 2008–19.

**Next:** the development-motors project (WP07): read Szirmai & Verspagen (2015) and the follow-up literature.

---

## 2026-11-09 — Session 12: LAC extension of the productivity panel; data files on GitHub

**Prompt (user):** (1) attach the repo and work in it as the author; (2) today's project is development motors (Szirmai–Verspagen and successors), but first: extend the Caribbean productivity analysis to the whole of LAC using ECLAC's country definitions, keeping a Caribbean section with the same content; (3) keep the source files on GitHub.

**Done**
- Repository attached; commits authored as Paul Wander. Added `CLAUDE.md` with authorship, voice and register conventions.
- World source files committed unmodified in `empirics/data/source/` with checksums (D-029): UN AMA files 2 and 6, ILO employment by activity (modelled and national sources) and the five ILO labour-market series. Same vintage as the Caribbean work: 82 UN series and all Caribbean ILO values identical (only Haiti's 2012 survey source code relabelled).
- Pipeline made scope-aware (`LP_SCOPE=lac|carib`, D-030). Rebuilding the Caribbean from the world files reproduces every published number.
- LAC panel: 33 countries, 1970–2024 value added; sector employment for 29 (not Antigua and Barbuda, Dominica, Grenada, Saint Kitts and Nevis). Grade-A country-periods in grid A: 15 of 29 for 2000–19, 21 for 2019–24. Modelled vs survey structural term, grid A: corr. 0.90, median gap 0.13 pp/yr, 92% same sign (114 pairs, 26 countries).
- New data rule (D-031): survey years covering under 80% of national employment are not used (urban-only surveys: Argentina, early Mexico, Uruguay before 2006, Bolivia 1991–92, Suriname).
- Chained price base added beside initial- and final-year prices (D-032); dashboard toggle with an explanatory note; chained is the default.
- Dashboard: region selector (LAC default, Caribbean), scope-aware loaders that are safe with several users, period-decomposition page with the price toggle and a robustness chart across price bases. Tested every page under both regions and all setting combinations (Streamlit AppTest), and in headless Chrome.
- Readiness pass on every LAC page in headless Chrome: ranking and annual-change charts now scale with the number of countries (they skipped every other label at 29), the employment scatter uses ISO3 labels when crowded (names on hover), and the labour-market line charts no longer stretch to 2040.
- D-029 to D-033; OQ-42 to OQ-45.

**What failed on the way:** the first LAC run gave Uruguay 3.5%/yr productivity growth for 2000–19 against 1.4% official: telecoms volume rose 7.5-fold, so valuing the period at 2000 prices over-weights it. This exposed a general weakness of fixed-base period decompositions (D-032). ILO's coverage notes did not flag Argentina's urban survey consistently, so coverage is tested from totals instead (D-031). Venezuela's 2020-price US$ levels are unusable as levels (D-033). Testing found two crashes, both fixed: a pre-existing one when an economy has fewer than two survey years on grid B (Haiti, in the original Caribbean dashboard too), and the country profile with survey employment for countries whose only survey is now excluded (Argentina). The dashboard's coverage map now shows excluded (non-national) surveys in their own colour.

**Key results (first look, not yet interpreted):** the sign of the structural-change term depends on the price base for 11 of 74 grade-A LAC country-periods, so a finding about structural change in a given country should be read only where the three price bases agree. Bolivia 2000–19 is the starkest case: positive at initial-year prices (+0.46 pp/yr), negative chained (−0.24), with large static and dynamic terms of opposite sign.

**Next:** the development-motors project (Szirmai–Verspagen replication) once PWT, ETD and the GGDC 10-sector files arrive.

---

## 2026-11-05 — Session 11: dashboard

**Prompt (user):** add a dashboard, runnable on the user's Streamlit account, using an ECLAC chapter draft as the reference for chart types and analysis; improvements allowed but kept separate and flagged.

**Done**
- Read the reference (L119): 25 charts; regional productivity (I.3–I.10), employment (I.2, I.11–I.13), IDPE (I.14), country panels A–J.
- User supplied five ILO modelled series; `06_extract_labour.py` extracts them (12 countries; capped at 2025).
- Built `empirics/dashboard/` (Streamlit + Plotly): 4 reference pages and 4 extended pages. The palette is validated with the dataviz validator; there is one fixed colour per sector.
- Tests:
  - every page loads in headless Chromium with no exceptions;
  - every page runs under all grid/series combinations and an empty aggregate (Streamlit AppTest), with one bug fixed (negative bar width for tiny sectors);
  - dashboard decompositions match WP05 outputs exactly (DOM, JAM, GUY, LCA checks), and annual identity error is under 1e-11.
- D-027; L119; OQ-40, OQ-41.

---

## 2026-11-05 — Session 10: decomposition design, validation, WP05 methodology

**Prompt (user):** keep the coverage information in a methodology section; (1) choose periods balancing rigour and coverage depending on how good the modelled estimates are; (2) run grid A and grid B separately; (3) handle constant-price non-additivity rigorously.

**Done**
- `03b_build_panel5.py` (grid B employment, incl. ILO six-group survey years); `decompose.py` (McMillan–Rodrik with static/dynamic split, initial- or final-year prices); `04_validate.py` (modelled vs survey employment between survey years); `05_decompose.py` (main + 3 robustness runs per grid, generated `results.md`).
- Validation: structural term with modelled employment tracks survey-based term (grid A corr. 0.91, median gap 0.14 pp/yr; grid B 0.85, 0.11). Failures: Suriname, Haiti (survey-type switches), Belize grid A (ISIC merges), Cuba 1990s.
- Decisions D-024 (initial-year prices), D-025 (two grids), D-026 (modelled employment, fixed periods, anchoring grades). Grade-A coverage: 23 country-periods / 9 countries (A), 28 / 11 (B). Survey-endpoint robustness for grade A: corr. 0.95.
- Wrote `papers/WP05_caribbean_structural_change/` with the full methodology section. Results generated but not interpreted.
- Register L118; OQ-36 closed; OQ-37–OQ-39 opened.

---

## 2026-11-05 — Session 9: Caribbean data loaded, coverage report

**Prompt (user):** four files attached (UN AMA constant 2020 and current US$; ILO EMP_2EMP and EMP_TEMP); produce a coverage report before discussing outputs.

**Done**
- Ran carib_lp on the real files; report in `empirics/output/carib_lp/coverage.md` (generated).
- Value added: all 16 countries, 7 sectors, 1970–2024. Constant-price sectors add up only in 2020 (chain-linking); current prices add up exactly.
- Modelled employment: 12 countries, 1991–2025; not ATG, DMA, GRD, KNA. Share of modelled years backed by a usable survey year ranges from 3% (Haiti) to 74% (Dominican Republic).
- Survey employment: usable 7-sector years from 0 (Dominica, Saint Kitts and Nevis) to 25 (Dominican Republic).
- Problems found and handled (D-023): negative derived mining in KNA (fixed via deflator); Jamaica 2023 broken (dropped); Barbados 2004–14 construction merged with mining (unused); missing ISIC sections reported, worst for Trinidad and Tobago, Cuba, Belize (OQ-33, OQ-34).
- Sanity check of 2019 productivity levels: plausible ordering (Bahamas and Barbados highest, Haiti lowest; Guyana mining jumps to ~US$364k per worker in 2023 with oil).

**Next:** discuss outputs with the user (decomposition design, periods, which employment series as baseline).

---

## 2026-11-05 — Session 8: Phase 2 starts — Caribbean productivity data

**Prompt (user):** is output and employment by sector available for Caribbean states, to build labour productivity and analyse it McMillan–Rodrik style? Start with the member states of ECLAC's Port of Spain office; record the work on GitHub.

**Done**
- Checked sources: the GGDC/UNU-WIDER ETD (L115) covers no Caribbean country, nor did the GGDC 10-sector database. Panel to be built from UN AMA value added (L116) and ILO employment (L117).
- Country list from caribbean.eclac.org/about: 16 members, 13 associate members (D-019).
- Found the UN AMA constant-price series is now at 2020 prices (latest upload January 2026), not 2015.
- Built `empirics/code/carib_lp/` (config, sector concordance, download, extract, panel + coverage report); smoke-tested end to end on synthetic files shaped like the UN and ILO downloads. No real data yet.
- Workspace cannot reach the UN/ILO sites; asked the user to attach the four files (D-022).
- Decisions D-019 to D-022; open questions OQ-27 to OQ-32; register L115–L117.

**Next:** load the files, review coverage, then the decomposition.

---

## 2026-11-03 — Session 7: visualizing the model's conclusions

**Prompt (user):** best way to visualize the main conclusions; then build the figures and an interactive version.

**Done**
- `model/visuals.py`: V1 landscape map (drift arrows, ridge, policy paths, before and after reform); V2 fiscal loop as a 45° fixed-point diagram (modern equilibrium τ ≈ 0.16, tipping point τ ≈ 0.51, trap at the ceiling where the budget would need 0.77); V3 attribution dot chart; V4 commodity ratchet with point of no return (year 8 of a 12-year boom).
- trapmodel 0.1.1: `attractors`, `classify`, `ridge` (code only; ridge matches the E1 grid).
- WP04 v0.2: summary section with the four figures; **correction D-017**: the trap does not strictly need the fiscal loop (at a fixed wedge near 0.50 the capability and learning loops alone give two steady states); the fiscal loop sustains it.
- Interactive explorer: `model/explorer/index.html` plus `explorer_data.py` (45 settings × 3 starts × 5 shocks); published as an artifact (D-018).

**Design notes:** the first V2 design (curves against the formal share) failed because, after the reform, every fixed wedge gives the same formal share; replaced by the 45° fixed-point diagram. V1 labels moved from a legend to direct labels.

---

## 2026-11-03 — Session 6: WP04 and trapmodel 0.1.0

**Prompt (user):** build a simple, illustrative model of LAC and other countries stuck in a middle-income trap; identify the main mechanisms; integrate into the project so it can be fine-tuned.

**Done**
- `model/`: trapmodel.py (three segments, managers, two goods, payroll-financed state, rents, ownership, K and A dynamics, six switches), five scenarios, run.py CLI, experiments.py (E1–E5), 20 tests (all pass), README, calibration register, CHANGELOG.
- `papers/WP04_trap_model/`: paper, figures, tables, auto-generated results.md.
- Framework §3b maps ideas to model objects; propositions P13–P24 tabulated; README updated.
- Register L113–L114 (from memory); D-015, D-016; OQ-22–OQ-26; OQ-01 partly closed.

**Development notes (what failed on the way):** with fixed spending levels the wedge was always at its ceiling; with spending as a GDP share the fiscal loop was inert because Cobb–Douglas demand ties informal income to formal income; indexing to total GDP exaggerated the commodity ratchet. Fixes in CHANGELOG.

**Key results:** two steady states (u ≈ 0.72–0.77 vs 0.03; GNI 2.6× apart); fiscal loop creates the trap; faster learning in tradables also escapes; K and A are complements; commodity ratchet conditional on proximity to threshold; Idea 5 and the remittance hypothesis fail in v0.1.

---

## 2026-11-03 — Session 5: relation to the middle-income trap literature

User asked how the project relates to the MIT literature. Read/verified Eichengreen–Park–Shin (2013), Im & Rosenblatt (2013), Bulman–Eden–Nguyen, Pritchett & Summers (2014), Doner & Schneider (seminar version), Agénor & Canuto (2015); Schneider (2013) via summary. Wrote `docs/literature/09_middle_income_trap.md`. Register L104–L112; D-014; OQ-20, OQ-21.

---

## 2026-11-02 — Session 4: novelty check

User asked what is publishable. Searched for prior art on the two core framework ideas. Found Fentanes & Levy (2024), Bobba et al. (2021), Franco & Quintero (2025) — L101–L103. Framework Ideas 1 and 3 annotated with prior art. Assessment recorded as D-013.

---

## 2026-11-02 — Session 3: WP02 (informality) and WP03 (foreign firms)

**Prompt (user):** (1) is informality a drag on growth or a symptom of poor dynamism — investigate fully; (2) foreign firms such as Coca-Cola: jobs, consumer gains, but rents leave and reduce the multiplier — discuss the growth impact without implying they should be excluded.

**Done**
- `papers/WP02_informality/WP02_informality_drag_or_symptom.md`: three-type typology (structural / policy-induced / evasive); symptom evidence (cheap formalization fails, falls with development, buffer, Chile); drag channels (formality wedge, unfair competition, staying small, narrow tax base, no learning); enforcement evidence; segment-choice threshold model and three loops; policy; P13–P16.
- `papers/WP03_foreign_firms/WP03_foreign_firms_rents_and_growth.md` + `rent_leakage.py`: Coca-Cola system (rent via concentrate pricing, local bottlers); five profit components; jobs (Costa Rica premium; Mexico retail displacement); consumer gains (Mexico supermarkets); supplier spillovers (Costa Rica, Lithuania) vs. negative horizontal (Venezuela); leakage table; FX asymmetry between export and domestic-market FDI; counterfactuals; P17–P20.
- Register L079–L100 (19 verified, 3 partly verified). Decisions D-011, D-012. Open questions OQ-15 to OQ-19.

**Key insights**
- Informality is "a symptom that becomes a cause". Chile's low informality with stagnant TFP is the strongest single piece of evidence that informality is not the root problem.
- Domestic-market FDI earns pesos but remits dollars — the precise mechanism behind the "rents leave" concern, linking WP03 to WP01's external constraint.
- Domestic owners who move savings offshore leak nearly as much domestic demand as foreign owners in the illustration; about half of 2025 FDI inflows were reinvested earnings.

---

## 2026-11-02 — Session 2: WP01, "Which firms are good for growth?"

**Prompt (user):** back to basics — how does a firm contribute to growth in the accounts (exports, imports on both sides of the ledger, wages, distribution, jobs that raise consumption without an equal rise in imports), rooted in theory, with sharp examples; output a working paper on GitHub.

**Done**
- Wrote `papers/WP01_which_firms/WP01_which_firms_are_good_for_growth.md`: three ledgers (production / income-and-demand / capability); corrects the "imports reduce GDP" reading of the expenditure identity; opportunity-cost measure of a job's contribution; GDP vs GNI (Ireland, Chile); open-economy multiplier and distribution (Bhaduri–Marglin); Thirlwall's law and net foreign exchange; five capability channels; seven-firm worked example; six common errors.
- `ledger_examples.py` generates Table 1 (illustrative parameters, maquila DVA calibrated to ~21%).
- Added L072–L078 to the register (6 verified, 1 partly verified). Decisions D-009, D-010. Open questions OQ-12 to OQ-14.

**Key insight for the framework:** the supermarket vs. corner-shop example shows Idea 5 (absorption constraint) at firm level — retail productivity rises ~3.6×, aggregate gain is only the net of displaced workers' alternative, and the external balance worsens.

---

## 2026-11-02 — Session 1: setup, background reading, framework v0.1

**Done**
- Created repository structure, README, research questions (`docs/research_questions.md`), registers.
- Background reading across eight strands; 71 sources entered in `references/literature_register.csv` (24 verified and 2 partly verified against sources this session; the remaining 45 flagged *from-memory* per D-007).
- Wrote strand notes `docs/literature/01–08` and synthesis `00_synthesis.md` with a 13-item LAC fact base and five tensions.
- Drafted `docs/theory/01_framework.md` (five ideas) and `02_propositions.md` (P1–P12).

**Key things learned / verified this session**
- IMF (2025, L041): LA5 TFP ~52% of US; TFP growth ≈ −0.7%/yr 2000–19; weakness within surviving firms; imposing other regions' industry mix barely changes LA5 TFP growth. This was the trigger for Idea 1 (segments vs. sectors).
- Diao, McMillan & Rodrik (L019): LAC growth from within-sector gains, reallocation weak/negative — consistent with Idea 1.
- Lagakos et al. (L048): experience-wage profiles ~2× steeper in rich countries — basis for Idea 3.
- Eslava, Haltiwanger & Pinzón (L034), Levy (L033), World Bank (L040): firm-structure and social-contract facts — basis for Idea 4 loops 1–2.
- Fujiwara & Matsuyama (L022) and Huneeus & Rogerson (L023): premature deindustrialization can arise from technology gaps / slow agricultural catch-up, not only trade.
- ILO–World Bank (L054): GenAI exposure 26–38% of LAC jobs; gains skew to formal workers — new-technology dimension of unbundling.

**Decisions:** D-001 to D-008.

**Open:** OQ-01 to OQ-11. Next priorities: OQ-06 (verify F9 from full IMF text), OQ-01 (formal model of the low equilibrium), OQ-07 (reading list), OQ-10 (verify from-memory entries).

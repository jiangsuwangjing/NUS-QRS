# EDGAR-SCG: An Open, Point-in-Time US Customer–Supplier Disclosure Graph from SEC Filings, with a Threshold-Aware Temporal Link-Prediction Benchmark

**One-line pitch:** Release the first *open*, filing-date-stamped, full-universe US customer–supplier disclosure graph (core 2010–2025) built only from EDGAR, with a threshold-aware event schema, point-in-time entity resolution audited for survivorship, and a leakage-safe temporal link-prediction benchmark (edge birth and death).

**Area(s):** industry/firm analysis (primary); NLP/LLM alternative data (extraction and entity resolution).
**Contribution type:** (d) dataset/benchmark (primary), with a small (f) evaluation-pitfall component (metric inflation from random negatives and non-PIT graphs).

**Target venues + 2027 deadlines:**
- **CIKM 2027 Resource track. Primary target.** 2026 dates: abstract 30 May 2026, paper 6 Jun 2026 (official CIKM 2026 page, checked 2026-12-12). 2027 TBA, expect ~late May/early June 2027. Scope: resource + quality audit + T1.
- **ACM ICAIF 2027. Follow-up paper** (M&A task T2 and full spillover T3). The 2026 deadline was 9 Aug 2026 after an extension (organiser notice via WebSearch). 2027 TBA, expect ~early August 2027.
- **KDD 2028 Datasets & Benchmarks, Cycle 1. Alternative for the follow-up.** KDD 2027 D&B Cycle 2 (abstract 18 Jan 2027, verified on kdd2027.kdd.org) is too early. KDD 2028 Cycle 1 is TBA, expect ~late July 2027.
- NeurIPS E&D (May 2027) is dropped as too early.

## Problem & motivation

**Finance.** Customer–supplier links are a well-documented channel of slow information diffusion:
- customer returns predict supplier returns (Cohen & Frazzini 2008);
- returns are cross-predictable along industry supply chains (Menzly & Ozbas 2010);
- trade links predict mergers (Harford, Schonlau & Stanfield 2019).

This evidence rests on Compustat Segments [WRDS] or paid products (FactSet Revere; S&P Business Relationships Analytics with RedGraphs), none reproducible without a licence. Compustat also uses free-text names, drops unnamed customers, misses 10-Q/8-K disclosures and dates by fiscal year, not by when the market could read the filing.

**ML.** Finance graph-learning papers usually use a fixed, hindsight-built firm graph. Temporal graph benchmarks (TGB, EdgeBank critique) have no open financial-relations dataset with real timestamps. Here a known regulatory 10% threshold drives births and deaths, a clean test of whether temporal GNNs beat domain-informed heuristics.

## Gap in the literature

Each close work below lacks something this resource provides.

- **Yang & Zhang, [2607.15640](https://arxiv.org/abs/2607.15640).** LLM PIT network from 10-K/20-F, incl. anonymised counterparties; one 42-firm snapshot, no release. Follow-up [2608.09089](https://arxiv.org/abs/2608.09089): 24 firms, 2014–2025. Main scoop risk.
- **S&P Global / RedGraphs *Business Relationships Analytics*** (commercial product, [redgraphs.com](https://redgraphs.com); page confirmed 2026-12-13). Per the vendor, filing-sourced edges from 2005 with as-of stamping. So PIT stamping is *not* new; an **open**, auditable PIT graph is.
- **Ellis, Fee & Thomas, [JAR 2012](https://doi.org/10.1111/j.1475-679x.2012.00441.x).** Hand-collects 10-K customer disclosures and studies why firms withhold customer identities. Anonymised customers are therefore a known phenomenon. Our contribution is scale, release and an inference task with labels.
- **Li, Sylvester, [ICAIF 2026](https://doi.org/10.1145/3858063.3858732).** An open lifecycle-aware ER benchmark over GLEIF + EDGAR + Wikidata. It reports only 21–39% end-to-end Hits@1 for successor and rename resolution. This is evidence that our ER step is hard, and a baseline to compare against.
- **Temporal supply-chain link prediction exists as a task**: Xiang et al. [2508.12044](https://arxiv.org/abs/2508.12044) (88k firms, non-public data) and Chang et al. [2407.18772](https://arxiv.org/abs/2407.18772) (real transaction data plus the SupplySim simulator; AAAI-25 per arXiv comment). Neither uses EDGAR or public firm-level data.
- **Köse et al. [2605.15842](https://arxiv.org/abs/2605.15842)** (web text, one industry) and **Chung & Tanaka-Ishii ([ICAIF'23](https://doi.org/10.1145/3604237.3626862))** (embedding-similarity links) have no explicit, dated EDGAR edges.
- **Other open resources** lack dated supply edges: FinReflectKG [2508.17906](https://arxiv.org/abs/2508.17906), CompanyKG [2306.10649](https://arxiv.org/abs/2306.10649), SupplyGraph [2401.15299](https://arxiv.org/abs/2401.15299), Delpech [2609.11620](https://arxiv.org/abs/2609.11620), and Liu et al. [2605.23924](https://arxiv.org/abs/2605.23924) (segments, not customers).

**What is missing:** an open, full-universe, acceptance-timestamped EDGAR customer–supplier event list with explicit thresholds, survivorship-audited PIT entity resolution, whole-filing recall and leakage-safe splits.

## Proposed approach

**1. Corpus and timestamps.**
- Enumerate 10-K/10-K405/10-KSB filings from EDGAR `full-index/form.idx`.
- Edge timestamp = EDGAR **acceptance datetime**.
- Core v1: 2010–2025 (XBRL validation, better prices); 2001–2009 in v2.
- 10-Q/8-K: pilot 200 of each; include only if new-edge yield exceeds ~5% of 10-K edges.

**2. Candidate passages.**
- High-recall regex on Item 1, 1A, 7 and the concentration footnote: "accounted for X% of … sales", "largest/major customer", "Customer A", "sole supplier".
- Pilot FTS: 862 FY2024 10-Ks match "Customer A" + "10%".

**3. Extraction.**
- A 4-bit 7–8B open LLM with a JSON schema outputs {counterparty string, direction, share if stated, named/anonymised flag, verbatim evidence span}.

**4. Point-in-time entity resolution.**
- Resolve against a **dated name table**: for each CIK, the names valid at time t, built from `data.sec.gov/submissions` `formerNames` with from/to dates. Do *not* use `company_tickers.json`, which lists only current filers.
- Exhibit 21 subsidiaries are taken from the parent's filings *before* t.
- Retrieval uses n-gram + embedding search, then an LLM verifier that sees only PIT names, SIC codes and the filing year.
- Government, private and foreign counterparties become typed external nodes.

**5. Threshold-aware event schema.**
Each event is (src, dst, type, t_accept, share, named_flag, evidence_id, reason). Edge lifetimes work as follows:
- *birth* is the first disclosing 10-K;
- *death* is the first later 10-K of the same supplier that omits the edge;
- death is censored if the supplier stops filing.

Death **reason codes**:
- (i) last stated share was ≤12%, i.e. likely fell below the 10% threshold;
- (ii) switched from named to anonymised wording (matched on share and segment);
- (iii) the counterparty merged or delisted, using the PIT name table;
- (iv) unexplained.

"Disclosure ≠ relationship" is documented as a feature of the resource. Degree is bounded (≤9 customers can exceed 10%) and the graph is near-bipartite.

**6. De-anonymisation (secondary task).**
- **Labels:** supplier–years in which the *same* supplier names the customer in an adjacent year, or in an S-1/10-Q/8-K, with a matching share (±2 pp) or segment. These are the named↔anonymised switches.
- **Candidate filter (corrected):** supplier sales to the customer = supplier revenue × share. This can be at most the customer's total costs (COGS + SG&A + capex), taken from SEC Financial Statement Data Sets filed before t. This is only an **upper-bound filter**, not an identity.
- Rank by SIC/segment compatibility; report Hits@k and ECE on the switch labels; release only calibrated, flagged inferences.

**7. Benchmark T1 (TGB format).**
- Chronological 70/15/15 split.
- Random, historical and inductive negatives (Poursafaei et al. [2207.10128](https://arxiv.org/abs/2207.10128)).
- (a) Edge birth: MRR / Hits@10.
- (b) **Edge death within 12 months**, with the last stated share as a feature: AUPRC.
- (c) A *threshold-conditioned* variant that excludes deaths with reason (i)/(ii). This isolates relationship changes from threshold crossings.

**8. Pitfall study.** Measure metric inflation from (a) random vs historical negatives and (b) full-sample snapshot vs PIT graphs, including a non-PIT ER (resolution with current names).

**9. T3 sanity check only** (2010–2025, free prices, biases stated). Full T3 and T2 (M&A) move to the follow-up.

## Why this should work

- **Disclosure is mandated** (Reg S-K/ASC 280, >10% of revenue), so the thresholded signal exists for every filer.
- **Extraction is the easy part.** Sentences are short and formulaic, and pilot counts show hundreds of matching 10-Ks per year.
- **ER is hard, but narrower than Sylvester's setting.** Candidates are SEC filers at time t plus typed externals, and named major customers are mostly large, stable firms. Every edge carries a confidence score; benchmark edges must pass a threshold.
- **A threshold-driven process is informative for temporal-graph ML.** If a share-trend rule beats TGN on deaths, the reason codes explain *why*, which extends the EdgeBank critique rather than restating it.

## Novelty delta

| Work | Source | Universe / years | Timestamp | Unnamed customers | Open? | Benchmark |
|---|---|---|---|---|---|---|
| Cohen & Frazzini 2008 | Compustat Segments [WRDS] | US 1980–2004 | fiscal year | dropped | no | spillover |
| Ellis, Fee & Thomas 2012 | hand-collected 10-Ks | US sample | fiscal year | studied (why withheld) | no | none |
| S&P BRA / RedGraphs (product) | 10-K/10-Q/8-K + other | ~1.6M rel., 2005– (vendor) | as-of stamped (vendor) | not stated | **no (paid)** | none |
| Yang & Zhang 2607.15640 / 2608.09089 | 10-K/20-F, LLM agents | 42 firms; 24 firms 2014–25 | filing-based | resolved (snapshot) | no | none / crash risk |
| Xiang 2508.12044; Chang 2407.18772 | non-EDGAR transactions | 88k firms; product-level | period | n/a | no / simulator only | link prediction |
| Sylvester (ICAIF 2026) | GLEIF+EDGAR+Wikidata | entity lifecycle | dated | n/a | yes | ER only |
| **EDGAR-SCG (this)** | **10-K (+10-Q/8-K if pilot pays off)** | **all filers, 2010–2025 (v2: 2001–)** | **acceptance datetime** | **kept; labelled de-anonymisation** | **yes (CC-BY)** | **T1 birth/death, threshold-aware; PIT ER audit; pitfall study** |

## Data

Links checked 2026-12-12 and re-checked by the reviewer 2026-12-13 (all 200). Bulk crawling will use a **real contact User-Agent**, as SEC fair-access requires (not the placeholder used for link checks), at ≤10 req/s.

| Dataset | Use | Link | Licence / cost |
|---|---|---|---|
| EDGAR full-index + Archives | enumeration, text, timestamps | https://www.sec.gov/Archives/edgar/full-index/ | public domain, free |
| EDGAR full-text search (2001–) | discovery, audits | https://efts.sec.gov/LATEST/search-index?q=... | free |
| SEC submissions API | dated `formerNames`, SIC (PIT name table) | https://data.sec.gov/submissions/CIK##########.json | free |
| SEC Financial Statement Data Sets (2009–) | revenue/costs for the upper-bound filter | https://www.sec.gov/dera/data/financial-statement-data-sets | free |
| SEC Financial Statement **and Notes** Data Sets (monthly) | XBRL `ConcentrationRiskPercentage` with customer members, as a validation set [to verify] | https://www.sec.gov/dera/data/financial-statement-and-notes-data-set | free |
| TGB library | T1 loaders/evaluator | https://github.com/shenyangHuang/TGB | MIT |
| Stooq daily prices | T3 sanity check only | https://stooq.com/db/h/ | free; ticker-keyed; lacks most delisted firms |
| CRSP / Compustat Segments | full T3; coverage comparison | via WRDS | **[WRDS]**, optional |
| Hoberg–Phillips TNIC | follow-up T2 only | https://hobergphillips.tuck.dartmouth.edu/ | free; gvkey-keyed, no CIK crosswalk (reviewer-checked) |

**Without WRDS:** validate coverage with the whole-filing gold set, XBRL facts (if present) and published Cohen–Frazzini statistics. T3 stays a sanity check: EDGAR has no free historical CIK→ticker map.

## Experiments & evaluation

**Quality audit (headline of the resource paper).**
- **Passage gold set:** 500 passages, stratified by era/sector, dual-annotated (κ reported). Edge precision/recall with **Wilson 95% CIs**.
- **Whole-filing recall audit:** 100 randomly sampled 10-Ks read end to end. This measures *prefilter* recall, which the passage set cannot.
- **XBRL cross-check** (2011+): agreement on named customers and shares.
- **ER accuracy@1**, split by **survivor vs merged/delisted counterparty** and by era, with CIs. Sylvester's PIT name-resolution setup is run as a comparison baseline.
- **Leakage tests:** mask firm names in a 1k-passage subset for the **extractor and the ER verifier**, and compare outputs. Also compare PIT-name ER with current-name ER.
- **De-anonymisation:** Hits@k and ECE on the named↔anonymised switch labels.
- **Descriptives:** share at birth/death; fraction of deaths with last share ≤12%; reason codes; degrees.

**T1 baselines:**
- EdgeBank (∞, windowed);
- persistence;
- **share-trend rule** (predict death if last share <12% and falling);
- preferential attachment / common neighbours;
- JODIE, DyRep, TGN, GraphMixer, DyGFormer (DyGLib/TGB);
- PIT 10-K-embedding logistic regression.

Run 5 seeds, report mean ± sd, and use paired bootstrap over test events.

**T3 sanity check (2010–2025):**
- Customer-momentum long–short, EW/VW.
- Comparisons: SIC industry momentum, a Menzly–Ozbas industry cross-predictability baseline, a Chung–Tanaka-Ishii-style embedding-similarity graph, and a degree-preserving rewired graph.
- Newey–West t-stats; FF5 + momentum alphas.
- Costs: a size-dependent cost model and **break-even costs** (the old 10–30 bps grid is dropped).
- State explicitly that portfolios form at acceptance date, whereas Cohen–Frazzini use a fiscal-year-end lag.
- Holm correction across the EW/VW × baseline-graph family.
- Survivorship bias from missing delisted suppliers is stated.

**Leakage safeguards.**
- Every edge, name-table entry, feature and label is stamped by acceptance datetime.
- ER uses PIT names only.
- Splits are chronological; the test set is touched once.

## Expected results & what would count as failure

**Expected:**
- Precision ≥0.9; whole-filing recall ≥0.8, with CIs.
- ER accuracy clearly higher for survivors than for non-survivors. Reporting that gap is itself a contribution.
- ~25–40% of edges go to anonymised or non-SEC counterparties.
- Most deaths are of type (i)/(ii). On death prediction the share-trend rule matches or beats TGN. Learned models help mainly on births and on the threshold-conditioned variant.
- Edges/year will be measured; the earlier "3–6k/yr" guess is withdrawn as unsupported.

**Failure:**
- (a) ER accuracy@1 below 0.8 for named counterparties overall, or below 0.6 for non-survivors. Then release only high-confidence edges and reframe the paper around the ER audit.
- (b) Fewer than ~1k resolvable SEC-to-SEC edges per year, which makes T1 too sparse.
- (c) An open EDGAR panel appears first. Then pivot to the threshold/reason-code analysis, the PIT-ER audit and de-anonymisation.

A null T3 is not a failure.

## Risks & mitigations

| Risk | Likelihood | Mitigation |
|---|---|---|
| Scoop by Yang & Zhang or similar | medium | arXiv + GitHub v0 (2015–2025) by ~M4. Differentiate on openness, full universe, reason codes and the PIT-ER audit. |
| "Compustat re-derived" / "S&P already has PIT" | high | Claim only *open* PIT. Quantify anonymised, external-node and exact-timestamp edges. Add XBRL validation. |
| ER long tail and survivorship (Sylvester: 21–39% Hits@1) | high | PIT name table, Exhibit 21, confidence thresholds, and a survivor/non-survivor split reported openly. |
| Disclosure ≠ relationship | certain | Threshold-aware schema, reason codes and a conditioned T1 variant. |
| Solo timeline slip | high | Scope cut to 2010–2025 10-Ks plus T1. T2 and full T3 deferred. |

## Compute & timeline

**Compute.**
- 16 years × ~8k 10-Ks ≈ 130k filings. The prefilter keeps ~1–3% of passages.
- A 4-bit 7–8B model on vLLM (~10–30 passages/s) needs under 1 GPU-week, or ~2 weeks with 10-Qs added.
- ER and TGB baselines take hours to days. Storage is ~100–200 GB on an external disk.

| Month | Milestone |
|---|---|
| M1 (Jan 2027) | Crawler (real UA), form.idx, prefilter; PIT name table from `formerNames`; annotation protocol; 10-Q/8-K pilot |
| M2 (Feb) | Extraction on 2015–2025; 500-passage gold set; check the XBRL Notes zips |
| M3 (Mar) | ER v1 (PIT) + survivor audit; event schema and reason codes; **first result: T1 with EdgeBank/persistence/share-trend/TGN on 2015–2025** |
| M4 (Apr) | Extend to 2010–2014; whole-filing recall audit; masking tests; arXiv + GitHub v0 |
| M5 (May) | De-anonymisation labels/eval; pitfall study; T3 sanity check; datasheet; **CIKM 2027 Resource (~late May/June)** |
| M6–M7 (Jun–Jul) | 2001–2009 extension; T2 labels dated by announcement 8-K (Items 7.01/8.01), not DEFM14A/S-4; **ICAIF 2027 (~Aug) or KDD 2028 D&B (~late Jul)** |
| M8–M9 (Aug–Sep) | Revisions; Zenodo DOI; optional [WRDS] CRSP/Segments comparison |

## Skills to learn + reading list

Skills: EDGAR bulk access; PIT entity resolution; temporal-graph evaluation; datasheets.

1. Cohen & Frazzini, *Economic Links and Predictable Returns*, JF 2008.
2. Ellis, Fee & Thomas, *Proprietary Costs and the Disclosure of Information About Customers*, JAR 2012 ([doi](https://doi.org/10.1111/j.1475-679x.2012.00441.x)). Why identities are withheld.
3. Yang & Zhang, [2607.15640](https://arxiv.org/abs/2607.15640), then [2608.09089](https://arxiv.org/abs/2608.09089).
4. Li, *Sylvester* (ICAIF 2026, [doi](https://doi.org/10.1145/3858063.3858732)). Lifecycle-aware ER.
5. Poursafaei et al., [2207.10128](https://arxiv.org/abs/2207.10128). EdgeBank and negatives.
6. Huang et al., TGB, NeurIPS 2023 D&B ([doi](https://doi.org/10.52202/075280-0099)).
7. Chang et al., [2407.18772](https://arxiv.org/abs/2407.18772). Supply-chain temporal link prediction.
8. DeXposure, [2511.22314](https://arxiv.org/abs/2511.22314). The shape of an accepted finance-graph dataset paper.

## Scores

| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | Gap holds, but only as "first *open* PIT graph". S&P/RedGraphs has commercial PIT; anonymised customers are known (EFT 2012); T1 exists as a task. New: reason-coded threshold schema and PIT-ER audit. |
| Significance (×1) | 3 | Useful open resource, but T2/T3 are deferred, and disclosure-thresholded edges limit how far it substitutes for relationship data. |
| Feasibility (×1.5) | 4 | Free, verified inputs; scope now fits one solo semester; ER is hard (Sylvester), but the candidate set is narrower and the work is bounded by confidence thresholds. |
| Venue fit (×1) | 4 | CIKM Resource fits the rescoped paper; ICAIF/KDD D&B fit the follow-up. |
| Risk (×1, higher = lower) | 3 | Scoop risk and ER survivorship remain; XBRL validation is unverified. |
| Time to first result (×1) | 3 | First T1 numbers ~M3, after the crawl and PIT ER. |
| **Weighted total** | **25.0 / 37.5** | 3×2 + 3 + 4×1.5 + 4 + 3 + 3 |

Pre-review score: 26.0 → post-review: 25.0. Significance 4→3 (T2/T3 deferred; disclosure ≠ relationship limits substitution). Novelty stays 3 but narrower ("open" PIT only). Feasibility stays 4 only because of the scope cut; without it the reviewer's timeline and ER evidence would justify 3.

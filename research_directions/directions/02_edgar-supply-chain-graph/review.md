# Phase 5 review: 02 edgar-supply-chain-graph (EDGAR-SCG)

Reviewer 2 (fresh subagent, not the author). Venue: CIKM 2027 Resource track (secondary: KDD D&B). Date: 2026-12-13.

**No killing paper found.** The nearest new item is a commercial product, not a paper (see N3).

## Summary

The proposal is to build an open, filing-date-stamped US customer–supplier edge list for 2001–2025 from EDGAR 10-K, 10-Q and 8-K filings. The pipeline is:
- regex prefilter;
- 7–8B LLM span extraction;
- entity resolution (ER) to CIKs, keeping typed external and anonymised nodes;
- a "de-anonymisation" inference task.

Three benchmarks sit on top of the graph: T1 temporal link prediction in TGB format, T2 acquirer–target ranking, and T3 point-in-time customer-momentum spillover. A pitfall study measures how random negatives and non-PIT graphs inflate scores.

The contribution is a resource. Every method component already exists, and the proposal says so.

My verdict is that the resource gap is real, as far as I can find. As written, though, the proposal is too broad to land well at CIKM 2027:
- The graph measures *disclosure events*, not *relationships*. This is not addressed.
- T3 cannot be run credibly without CRSP.
- T2 is a second, unfunded project.

## Novelty attack

### Search log (independent of novelty_check.md; run 2026-12-13)

| # | Source | Query / action | Relevant result |
|---|---|---|---|
| R1 | OpenAlex (2015+) | `customer supplier relationships extracted from 10-K filings textual analysis dataset` | Nothing that builds an open edge list. Only disclosure-measure papers (supply-chain risk disclosure, customer-capital NBER). |
| R2 | OpenAlex (2018+) | `major customer disclosures SEC filings supply chain network construction public data` | JORS 2026 RAG mapping (already known); 2609.11620 (verified: Delpech, *A Training-Free, Alignment-Free Approach to Corporate Intelligence: Application to SEC Filings*, arXiv 2026, hashing embeddings over 10-K/10-Q/8-K text; no edges). Not a threat. |
| R3 | arXiv API, sort=submittedDate | `all:"supply chain" AND (all:EDGAR OR all:"10-K")` | HTTP 429. Not run. |
| R4 | WebSearch | `open source customer supplier network dataset built from SEC 10-K "major customer" disclosures github` | No open dataset. Apify actor (paid); S&P Business Relationships (paid); **RedGraphs / S&P "Business Relationships Analytics"** (see N3). |
| R5 | WebSearch | `supply chain knowledge graph SEC EDGAR filings LLM benchmark dataset 2026 arXiv customer concentration` | 2605.27845 (China), 2510.09735 (FactSet), JORS 2026. All already known. |
| R6 | WebSearch | `temporal link prediction supply chain graph benchmark dataset firms TGB financial relations` | **2407.18772** (verified: Chang et al., *Learning production functions for supply chains with graph neural networks*, arXiv 2024; AAAI 2025 AI for Social Impact per arXiv comment, confirmed Phase 7). It does temporal supply-chain link forecasting on real transaction data plus the open SupplySim simulator. SupplyGraph 2401.15299 (verified: Wasi et al., 2024) is FMCG planning. Neither is EDGAR or firm-level public. |
| R7 | WebSearch | `SSRN large language model extract customer supplier links all 10-K filings compare Compustat segment customer data coverage` | 2605.23924 (verified: Liu, Cheng, Lai, *Improving the Completeness and Comparability of Segment Disclosures: A Large Language Model Approach*, arXiv 2026). It covers business and geographic segments, not customers. 2604.19476 already known. |
| R8 | WebSearch | `"Compustat" customer segment file incomplete; supply chain links identified from 10-K text ...` | Fed FEDS Note 2019 [unverified; not used as evidence] (customer-name matching to Compustat; unnamed customers dropped) and Culot et al. JSCM 2023 critique. No open graph. |
| R9 | OpenAlex | `anonymous customer identification supplier filings major customer matching undisclosed customer` | Noise. Crossref then confirmed **Ellis, Fee & Thomas, "Proprietary Costs and the Disclosure of Information About Customers", JAR 2012, doi:10.1111/j.1475-679x.2012.00441.x**. It hand-collects 10-K customer disclosures and studies *why* identities are withheld. |
| R10 | OpenAlex (2025-06+) | `dynamic link prediction firm relationship network SEC point-in-time benchmark leakage` | **Sylvester** (Li, ICAIF 2026, doi:10.1145/3858063.3858732; abstract read). A public lifecycle-aware ER benchmark over GLEIF + SEC EDGAR + Wikidata. It reports Hits@1 of only 21–39% end to end for successor and rename resolution. |
| R11 | OpenAlex forward citations | 2607.15640 → 1 citer (2608.09089, known); 2608.09089 → 0; 2605.15842 → 4 (all known to the author) | Nothing new since 2026-12-12. |
| R12 | S2 | `supply chain network extraction from SEC filings large language models` | No output returned (rate-limited). |

Coverage: 4 sources (OpenAlex, WebSearch, arXiv pages/API, Crossref). There were 11 effective queries, and R2, R10 and R11 cover the last 6 months.

### Findings

- **N1. The gap holds.** I found no public, multi-year, full-universe EDGAR customer–supplier edge list, and no benchmark built on one. The Yang & Zhang threat (2607.15640 / 2608.09089) has no new forward citations.
- **N2. "Anonymised customers are new" is overstated.** The finance and accounting literature already studies withheld customer identities: Ellis, Fee & Thomas (JAR 2012) hand-collected them from 10-Ks. The anonymised-edge contribution has to be framed as *scale + release + inference task*, with this paper cited. It is not a discovery.
- **N3. "First point-in-time" is false for the commercial side.** RedGraphs/S&P *Business Relationships Analytics* (redgraphs.com page fetched 2026-12-13) advertises:
  - 10-K/10-Q/8-K-sourced supplier–customer edges from 2005 on;
  - explicit `validAsOf` / `networkAsOf` point-in-time stamping to avoid look-ahead;
  - ~1.6M relationships.

  So the novelty claim must be "first **open** PIT graph". The Novelty-delta table should add this product beside FactSet Revere. Reviewers who know S&P will raise it.
- **N4. ER is harder than the proposal states.** Sylvester (ICAIF 2026) is direct evidence that resolving renamed or merged SEC entities over time is hard (21–39% Hits@1 end to end). The proposal's line "Entity resolution is hard but bounded" and its failure threshold of ER accuracy ≥0.8 should be argued against this result. Sylvester also belongs in related work.
- **N5. T1 is not new as a task.** Temporal supply-chain link prediction already exists in 2508.12044 and 2407.18772. Novelty rests on the open data and the PIT protocol only, and novelty_check.md already concedes this. I agree with **novelty = medium, resource-only**.

## Evaluation attack

1. **Disclosure ≠ relationship: this is the central construct-validity problem, and the proposal ignores it.** Reg S-K/ASC 280 mandates disclosure only above a 10% revenue threshold. An edge "dies" when the customer's share falls below 10%, when the supplier switches to anonymised wording, or when its boilerplate changes. An edge is "born" when the share crosses 10%.
   - As a result, T1 births and deaths mostly predict *threshold crossings by the disclosing firm*.
   - Degree is capped by construction: at most 9 customers can each exceed 10%.
   - The graph is almost bipartite: small suppliers point to a few mega-customers (Walmart, DoD, Apple).

   The paper needs (a) the share-at-birth/death distribution, (b) the fraction of deaths where the last stated share was close to 10%, and (c) a T1 variant conditioned on this.
2. **T1 temporal granularity.** All of a firm's edges arrive at one 10-K acceptance time each year. An annual, bursty, threshold-driven process is exactly where EdgeBank and persistence win. "If learned models cannot beat EdgeBank, that is itself a finding" was already the finding of Poursafaei et al. (2207.10128). A CIKM reviewer will ask what new insight this graph adds. The edge-death sub-task with the share feature is more interesting than birth MRR.
3. **Look-ahead and survivorship inside ER.** This leakage channel is not in the safeguards list.
   - `company_tickers.json` lists *current* filers only. I checked this: the submissions API returns only the current ticker, e.g. `['AAPL']`, plus dated former names.
   - The LLM verifier knows post-hoc mergers and renames.
   - Counterparties that later merged or delisted will therefore resolve worse than survivors, and the 2001–2008 graph will be survivor-biased.

   Required fixes:
   - resolve against a PIT name table built from `formerNames` with their from/to dates;
   - report ER accuracy split by survivor vs. non-survivor counterparty;
   - extend the name-masking test to the ER verifier, not only the extractor.
4. **Recall is unmeasured where it matters.** The 500-passage gold set is drawn *after* the regex prefilter, so it cannot measure prefilter recall. A gold set of whole filings is needed: about 100 randomly sampled 10-Ks, read end to end. 500 passages spread over 3 eras and many sectors also gives wide confidence intervals, so report them. The target "~3–6k new edges/yr" is unsupported. My own FTS check found 345 2001 10-Ks containing "largest customer", in line with the author's 305–669 per year.
5. **The de-anonymisation method has a logic error and no labels.** "Supplier revenue × share ≈ customer's cost of goods" is wrong: a supplier's sales to one customer are a small fraction of that customer's COGS, so this gives an inequality, not an identity. The candidate set is therefore large and the task weakly identified. More importantly, calibrated confidence (ECE) needs ground truth. The obvious free label source is not mentioned: supplier–years where the *same* supplier names the customer in an adjacent year or in a 10-Q/8-K/S-1. Without such labels, ECE cannot be computed.
6. **T3 cannot be run as specified without CRSP.**
   - Stooq is ticker-keyed and largely lacks delisted firms.
   - EDGAR offers no free historical CIK→ticker history.
   - So 2001–2008 portfolios (the Cohen–Frazzini overlap split) cannot be formed reliably. Even 2010+ will drop delisted suppliers, which are exactly the small, illiquid firms that carry customer momentum.
   - Cohen–Frazzini also form portfolios with a lag after fiscal-year end. The proposal uses acceptance dates, which is better, but the comparison must state the difference.
   - The 10–30 bps cost grid is too low for small-cap suppliers. Use a size-dependent cost model or report break-even costs.
   - Testing 3 periods × EW/VW × 3 baseline graphs needs a multiple-testing note.
7. **T2 labels are noisy and their dates are wrong.**
   - 8-K Items 1.01/2.01 cover any material agreement or asset purchase, not just public M&A.
   - DEFM14A, S-4 and SC TO-T filings come *after* the announcement. The announcement 8-K (Item 7.01/8.01 press release) is what dates the event.
   - Under the stated PIT protocol, a label dated by a later filing lets features up to the proxy date leak.
   - TNIC is keyed by gvkey with no free CIK crosswalk (checked the Hoberg–Phillips page: no CIK mention), so the main T2 baseline is degraded without WRDS.
8. **Baselines.** T1 lacks a "share-trend" heuristic: predict death if last share is under 12% and falling. This trivial finance-informed baseline may beat TGN and must be included. T3 should add Menzly–Ozbas industry cross-predictability, as related work already promises, and the Chung & Tanaka-Ishii-style embedding-similarity graph.

## Feasibility attack

- **Data availability.** I re-checked the following on 2026-12-13 with `curl -sIL`:
  - all returned 200: EDGAR form.idx, company_tickers.json, the FSDS page and 2009q2.zip, EFTS (345 hits for 2001), EDGAR-CORPUS on Hugging Face, the Hoberg–Phillips TNIC page and the Stooq db page;
  - the SEC *Financial Statement and Notes* data sets also exist (monthly, e.g. `2026_10_notes.zip`, 92 MB).

  The core inputs are obtainable. The binding gaps are CRSP for T3 and gvkey↔CIK for T2.
- **Missed free validation source.** Since about 2011, XBRL-tagged 10-Ks often report `ConcentrationRiskPercentage` with major-customer dimension members, and the Notes data sets include dimensional facts. This would give a structured, free, machine-readable partial ground truth for named major customers and shares. It would also partly answer "Compustat re-derived" without WRDS. I did not open a zip, so whether these tags are present in the Notes data sets is **[to verify]**.
- **SEC access etiquette.** The proposal's User-Agent is `contact@example.com`. SEC fair-access asks for a real contact. Use a genuine address before bulk crawling about 600k 10-Qs plus 10-Ks.
- **10-Q/8-K value is assumed, not shown.** Interim filings rarely repeat major-customer disclosures. Pilot 200 10-Qs before committing 24k/year of crawl and LLM time, and drop them if the yield of new edges is low.
- **Compute.** 1–2 GPU-weeks for extraction is plausible. The 200–400 GB of storage is fine on an external disk.
- **Timeline is the main risk.** M1–M5 asks a solo undergrad in a final semester to deliver, by about late May 2027:
  - a full 2001–2025 crawl;
  - extraction plus a dual-annotated gold set;
  - ER v2 with Exhibit 21;
  - de-anonymisation;
  - T1, T3 and the pitfall study.

  That is not realistic. Experience with ER long tails suggests M3–M4 alone will slip. T2 in M6 is a separate paper.
- **Theory/skills.** Nothing here is beyond the profile. The risk is labour, not difficulty.

## Score & recommendation

**Score: 5/10. Weak reject as currently scoped.** It would rise to about 7, Weak accept at CIKM Resource, if rescoped as below.

- **Strengths:** a real open-data gap; free, verified sources; a clear PIT protocol; and a useful pitfall angle.
- **Weaknesses:**
  - construct validity (threshold-driven disclosure presented as relationships);
  - ER survivorship and look-ahead;
  - a de-anonymisation task with no labels and wrong arithmetic;
  - T3 infeasible without CRSP;
  - over-scoped for the timeline;
  - the PIT novelty claim needs restating against the S&P/RedGraphs product.

## Required changes

1. **Rescope the CIKM paper to resource + T1 + quality audit.**
   - Ship 2010–2025 first, with the threshold-aware event schema (share at birth/death, named/anonymised switch, reason codes).
   - Treat the "disclosure ≠ relationship" issue as a documented feature of the resource.
   - Move T2 to the ICAIF/KDD follow-up.
   - Keep T3 only as a 2010+ sanity check with its biases stated, or make it conditional on WRDS.
2. **Make ER point-in-time and audit it properly.**
   - Use a dated former-name table.
   - Report ER accuracy split by survivor vs. delisted or merged counterparty.
   - Apply the name-masking leakage test to the ER verifier.
   - Add a whole-filing recall audit, so that recall is not measured only on passages the regex already selected.
   - Cite and benchmark against Sylvester (ICAIF 2026) and Ellis–Fee–Thomas (JAR 2012).
3. **Build ground truth from free structured sources.**
   - Use XBRL concentration-risk facts (Notes data sets, [to verify]) as a validation set and for share values.
   - Use same-supplier named/anonymised switches across years and filings as labels for de-anonymisation.
   - Fix the revenue/COGS arithmetic so it is an upper-bound filter.
   - Restate novelty as "first *open* PIT graph", with S&P BRA/RedGraphs in the comparison table.

## Author response

All new citations were verified with `lit.py verify` on 2026-12-13: 2407.18772, 2401.15299, 2609.11620, 2605.23924, doi:10.1111/j.1475-679x.2012.00441.x and doi:10.1145/3858063.3858732. The RedGraphs product page was confirmed to exist by curl.

**Novelty attack**
- **N1 (gap holds).** Accepted. No change needed.
- **N2 (anonymised customers are not new).** Accepted. Changed in proposal Gap, Novelty-delta row and reading list #2. Ellis–Fee–Thomas (JAR 2012) is added to related_work #29 and the bib. The claim is now "scale + release + labelled inference task".
- **N3 (PIT is not new commercially).** Accepted. Changed in pitch, Gap and Novelty delta (new S&P BRA/RedGraphs row). The claim is now "first *open* PIT graph". Vendor figures (2005–, ~1.6M relationships, as-of fields) are attributed to the vendor and were not independently checked.
- **N4 (ER harder than stated).** Accepted. "Hard but bounded" is removed. Why-this-should-work now argues against Sylvester. Failure threshold (a) adds a non-survivor floor of 0.6. Sylvester is related_work #30 and is used as an ER comparison.
- **N5 (T1 not new as a task).** Accepted. Chang et al. 2407.18772 is added to Gap, Novelty delta and related_work #31. Novelty stays medium, resource-only.

**Evaluation attack**
1. **Disclosure ≠ relationship.** Accepted. Changed in Approach §5: threshold-aware schema (share, named flag) and death reason codes (i)–(iv). Experiments add share-at-birth/death distributions and the fraction of deaths with last share ≤12%. T1 gets a threshold-conditioned variant (c). The degree cap and near-bipartite structure are documented.
2. **T1 granularity / EdgeBank restatement.** Accepted. Edge death with the share feature (AUPRC) is now a headline sub-task. Why-this-should-work explains how reason codes extend, rather than restate, 2207.10128. Whether this will satisfy a CIKM reviewer is uncertain.
3. **ER look-ahead and survivorship.** Accepted. Changed in Approach §4: PIT name table from dated `formerNames`; `company_tickers.json` is no longer used for resolution; Exhibit 21 is taken only from filings before t. Experiments add ER accuracy by survivor vs merged/delisted counterparty, the masking test on the ER verifier, and a PIT-vs-current-name ER pitfall.
4. **Recall unmeasured.** Accepted. A 100-filing whole-filing recall audit is added, with Wilson CIs on all gold-set metrics. The "3–6k edges/yr" estimate is withdrawn as unsupported.
5. **De-anonymisation arithmetic and labels.** Accepted. Approach §6 now uses an upper-bound filter (supplier sales to customer ≤ customer's total costs) instead of the COGS identity. Labels come from same-supplier named↔anonymised switches across years and S-1/10-Q/8-K filings, so ECE can be computed. The task is demoted to secondary.
6. **T3 without CRSP.** Accepted. T3 is now a 2010–2025 sanity check only, with survivorship bias stated. Further changes: size-dependent costs and break-even costs replace the 10–30 bps grid; the acceptance-date vs fiscal-year-lag difference is stated; Holm correction is added; Menzly–Ozbas and an embedding-similarity graph are added as baselines. The full T3 is deferred to the follow-up or to WRDS.
7. **T2 labels and dating.** Accepted by deferral. T2 is removed from the CIKM paper. The timeline (M6–M7) notes that labels must be dated by the announcement 8-K (Items 7.01/8.01). The TNIC gvkey problem is listed in Data as follow-up only. Not yet solved: there is still no free gvkey↔CIK crosswalk.
8. **Baselines.** Accepted. The share-trend rule is added to T1. Menzly–Ozbas and a Chung–Tanaka-Ishii-style graph are added to T3.

**Feasibility attack**
- **Data availability.** Accepted. No change was required.
- **XBRL concentration-risk facts.** Accepted, conditionally. Financial Statement and Notes Data Sets are added to Data, the quality audit and M2. Whether the tags are present is still **[to verify]**. I did not open a zip in this revision, and Risks treats the source as optional.
- **User-Agent.** Accepted. Data now requires a real contact User-Agent for bulk crawling.
- **10-Q/8-K yield.** Accepted. A 200+200 pilot with a ~5% new-edge inclusion rule is added to Approach §1 and M1.
- **Timeline over-scoped.** Accepted. Scope is cut to 2010–2025 10-Ks + T1 + quality audit for CIKM. 2001–2009, T2 and full T3 move to M6–M7 (ICAIF 2027 / KDD 2028 D&B). NeurIPS E&D is dropped. Compute is re-estimated at under 1 GPU-week for 10-Ks.

**Required changes 1–3.** All accepted as detailed above.

**Score.** Re-scored in proposal: 26.0 → 25.0 / 37.5. Significance fell 4→3.

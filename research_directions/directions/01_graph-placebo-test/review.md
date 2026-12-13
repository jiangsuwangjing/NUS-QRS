# Phase 5 review: 01 graph-placebo-test

Reviewer 2, written for KDD 2027 (research track) with ICAIF 2027 as the alternative. Independent reviewer, not the author. Date: 2026-12-13.

**Not killed.** No paper found that does a formal null-graph test of graph value-added across published stock GNNs. One new close precedent outside finance (Campagne et al. 2026, arXiv 2610.35074) weakens the "general test for relational time-series models" framing.

## Summary
The proposal is a Monte Carlo permutation test for "graph value-added" in relational stock predictors. It uses a ladder of nulls (empty, Erdős–Rényi, configuration, sector-block, label-permutation) under a retrain-null design, plus a cheap swap-at-inference "reliance" screen. Other parts are a point-in-time (PIT) versus snapshot audit of Wikidata edges, and Holm/BH correction plus a model confidence set (MCS). It is applied to 6–8 published stock GNNs on NASDAQ/NYSE 2013–17, a US extension to 2018–25 and CSI300/800. The question matters, and the null ladder ("which graph property carries the value") is the most interesting idea. The statistics are textbook. As written, the confirmatory design **cannot reject anything** (see E1), so the expected headline ("most graphs fail to reject") would hold by construction.

## Novelty attack

### Search log (independent of novelty_check.md; 2026-12-12/13)
| # | Source | Query (paraphrase) | Hits | Relevant |
|---|---|---|---|---|
| R1 | arXiv API, date-sorted (re-run of the author's failed query 14) | `stock AND (relational OR graph) AND (placebo OR permutation OR shuffled OR "look-ahead")` | 9 | 0 (only 2602.05514, congressional trading, already known) |
| R2 | arXiv API, date-sorted | `"graph neural network" AND random AND adjacency AND forecasting AND test` | 0 | 0 |
| R3 | OpenAlex ≥2025-01 | does the relation graph help stock ranking null graph significance test | 1,299 (top 15 read) | 0 |
| R4 | OpenAlex ≥2025-06 (last 6 months weighted) | graph structure significance test permuted adjacency spatio-temporal forecasting | 139 (top 15) | 2 tangential, non-finance: "Classical baselines match ST-GNNs for groundwater…" (Sci. Rep. 2026, doi 10.1038/s41598-026-81682-9; Phase 7: verified via Crossref, Shehab 2026, full title "Classical baselines match spatio-temporal graph neural networks for groundwater quality index prediction under matched tuning budgets"); "Does a Station Graph Help? … PM2.5" (2026) [unverified] |
| R5 | WebSearch | stock GNN "random graph" OR "rewired graph" control, reproducibility 2026 | 10 | 0 new (BSIC blog, NGAT, DGDNN) |
| R6 | WebSearch | "null model" graph value hypothesis test, GNN input-graph informativeness, permutation | 10 | 1: Bechler-Speicher et al., *Graph Neural Networks Use Graphs When They Shouldn't* (arXiv 2309.04332, abs page fetched; page lists arXiv only) |
| R7 | WebSearch (SSRN-oriented) | firm network return predictability placebo randomized links | 10 | 1: arXiv 2606.29290 (abs page fetched): **withdrawn** (v2 10 Nov 2026). FinBERT + supply-chain KG factor; mentions placebo robustness; no GNNs. Not a threat. |
| R8 | WebSearch | benchmark stock GNN "random relations"/"no relation" ablation, unified evaluation 2025–26 | 10 | 0 (2510.10695, 2504.20058, 2604.10212: own ablations only) |
| R9 | WebSearch | Monte Carlo permutation test adjacency GNN forecasting degree-preserving rewiring | 10 | **1 close: arXiv 2610.35074** (abs page fetched) |
| R10 | lit.py `cites` (forward) on 2410.07216 and 2602.00888 + `verify` batch | — | — | **timed out (>120 s)**; author's OpenAlex forward-cite list from 2026-12-12 not re-confirmed |

Sources: arXiv API, OpenAlex, WebSearch, arXiv abs pages. That is 9 completed queries from 3 sources, 3 of them restricted or sorted to recent work.

### Findings
1. **Campagne, Amara-Ouali, Goude, Zehavi, Kalogeratos, *A Diagnostic Protocol for GNNs in Electricity Load Forecasting: Separating Parameter Sharing from Neighborhood Access* (arXiv 2610.35074, 26 Oct 2026; no venue listed).** I read the abstract and the method summary. It is a *protocol* that compares the GNN with a per-node model, a shared model without neighbours, the same GNN with no edges, and **degree-preserving rewiring**. On real datasets it finds that edges explain little of the GNN advantage, and it runs a synthetic study of when neighbours help. **It does not kill this proposal.** It covers electricity, not finance, and has no exact Monte Carlo p-values, no PIT audit and no model zoo. It does damage two parts of the pitch:
   - The "general tool for any relational time-series model" framing and the planned METR-LA side experiment are no longer new. Drop them, or cite this paper as the general precedent and position this proposal as the finance instance with formal inference and PIT.
   - It shows a missing control: **parameter sharing versus neighbourhood access**. In stock GNNs much of the "graph" gain over a per-stock LSTM may come from cross-sectional weight sharing. N0 (empty graph, same architecture) partly covers this, but the decomposition should be explicit.
2. **Bechler-Speicher et al. (arXiv 2309.04332)** show that GNNs overfit to graph structure even when it is uninformative. This is missing from related_work.md and bears directly on the design: under swap-at-inference, a trained model can show high "reliance" on a graph that carries no information. The swap null therefore cannot screen for value, which weakens its stated role of flagging "where retraining is worth the compute". Cite it and reframe the swap null.
3. The finance-specific gap the author claims still stands: no formal null-ladder test, no PIT audit, no cross-model zoo. **Novelty is medium-low for KDD research track.** The method is Besag–Clifford plus configuration models, with nothing new in the method itself. The contribution is the empirical audit. That fits ICAIF, CIKM applied, or KDD ADS / Datasets & Benchmarks better than the KDD research track.

## Evaluation attack
- **E1 (fatal as written): the multiple-testing plan can never reject.** With B=19 the smallest possible p is 0.05; with B=39 it is 0.025. Holm on the stated confirmatory family (N0, N2, N4 × 6–8 models × 2–3 legs, roughly 36–72 tests) needs a smallest p of about 0.0007–0.0014, so B must be at least about 700–1,400 *retrains per test*. Even three nulls per model alone need p ≤ 0.0167, so B ≥ 59. The expected result, "majority fail to reject", is therefore guaranteed and tells us nothing. Fixes:
  - Pre-register a small confirmatory family (e.g. one null, N2, per model, pooled over legs).
  - Or use a statistic pooled across seeds and periods with a fitted-tail approximation, stated as approximate.
  - Report **equivalence tests / confidence intervals on GVA** so that "no value" is a positive claim (e.g. GVA < δ RankIC at the 95% level), not a failure to reject.
- **E2: compute is underestimated by about an order of magnitude.** The paired multi-seed statistic uses R seeds for every null graph, so each null costs B×R trainings (e.g. 39×5 = 195), not B. Rolling annual retrains over 2018–25 multiply by about 8. Realistic totals are 10⁴–10⁵ trainings, not 1,800. Report a budget per test that is consistent with E1.
- **E3: hyperparameter asymmetry biases toward rejection.** Hyperparameters were tuned with G* (and, for several published models, effectively on the test years). Null graphs inherit them, so exchangeability under H0 fails in G*'s favour. Either tune each graph with the same validation budget or freeze untuned defaults for all graphs. State that tuning is part of T.
- **E4: the null ladder is underspecified for real graphs.**
  - RSR/HATS use **multi-relational, typed** edges (about 100 Wikidata relation types).
  - THGNN uses **weighted, daily-recomputed** correlation graphs.
  - HIST uses learned or implicit concepts on top of a predefined bipartite graph.
  - ER, configuration and sector-block samplers are defined for simple static graphs. Specify how each null preserves layers, weights, signs and time variation. Otherwise "N2" means something different for each model and the cross-model table is not comparable.
- **E5: the more useful null is missing.** A practitioner's question is "does the *paid* graph beat a *free* graph" (sector, or a correlation graph built from training-window returns), not "does it beat random". Add a free correlation-graph null and a complete or attention graph (MASTER-like) as rivals in the MCS.
- **E6: the PIT audit confounds look-ahead with density.** Wikidata in 2013 was far sparser than the 2018-era snapshot. T(G_snapshot) − T(G_PIT) mixes "future edges" with "more edges". Compare against a density-matched random subsample of the snapshot, and run N1/N2 on both graphs as already planned.
- **E7: conditioning and regimes.** Randomisation over graphs gives validity *conditional on the test window*. It says nothing about generalisation across periods. One 2017 test year (Feng split) is one draw. Make the rolling-window results primary, with p-values per period and one pooled across periods.
- **E8: power study calibration.** The planted-spillover synthetic market must use effect sizes at the scale of the published gains (ΔRankIC ≈ 0.005–0.02) and realistic seed variance taken from real replications. Otherwise the power claims will not carry over.
- **E9: realism.** 10 bp one-way is optimistic for NASDAQ small caps in the Feng universe. The Stooq US extension is survivorship-biased (current listings); flag it as a robustness leg only. Factor neutralisation should include momentum and short-term reversal, because graph signals often load on industry momentum.

## Feasibility attack (solo undergrad, one consumer GPU, no WRDS)
Link checks, 2026-12-13 (`curl -sIL` / GitHub API):
- Feng repo: 200; `data/` holds `relation.tar.gz`, NASDAQ/NYSE wiki and ticker files. Confirmed.
- HIST repo: 200, but the data are `csi300_stock2concept.npy` and `csi300_market_value_07to20.pkl`. **The concept graph is a single snapshot that appears to end in 2020.** The planned HIST leg for 2018–2025 has no public concept data. Concept membership after 2020 needs Tushare (credit-gated) or similar, and the existing file is itself not PIT.
- THGNN repo: 200, but `data/` has only an 11 KB sample `csi300.pkl` and empty folders. The user must build relations from Qlib data; that is feasible.
- HATS repo, investment_data releases, Wikidata API, Stooq: all 200.
- **SEC:** `data.sec.gov/submissions/CIK0000320193.json` with a declared User-Agent returns **200**, so the proposal's "403" applies only to anonymous clients. However, this endpoint gives the **current** SIC only. PIT SIC needs parsing each filing header from the EDGAR full-index. That is doable, but it is more work than stated.
- Wikidata PIT: the proposal only checked that the revision API returns timestamps. Rebuilding edges requires fetching *entity content* at the right revision (`action=query&prop=revisions&rvprop=content&rvstart=…`) for about 2,700 entities, then parsing claims. Doable, but plan 2–3 weeks.

Overall: the theory is within the profile. The main costs are porting TF1 RSR/HATS and the compute in E2. Months 1–5 to CIKM 2027 are tight but possible if the zoo is cut to about 4 models (GAT, HIST, THGNN, RSR) and the confirmatory family is cut as in E1. **The KDD 2027 deadline (25 Jan 2027) is not achievable**; the author already concedes this.

## Score & recommendation
**Score: 5/10. Weak reject** (KDD 2027 research track, as proposed). With E1–E5 fixed and the scope cut, I expect a 6–7 (weak accept) at ICAIF 2027 or CIKM 2027 applied, where an audit-style paper with a clean protocol is valued.

## Required changes
1. **Redesign the inference so it can reject and can affirm "no value".** Use a small pre-registered confirmatory family, a B consistent with Holm (or a pooled statistic), and equivalence tests or CIs on GVA. Recompute the compute budget with B×R×rolling windows.
2. **Make the nulls fair and well defined.** Use equal tuning budgets per graph (or frozen defaults). Specify the ladder for typed, weighted and dynamic graphs. Add free rivals (sector, training-window correlation graph, complete/attention graph) and the per-node versus shared-parameter decomposition from Campagne et al. (2610.35074).
3. **Re-scope and re-position.** Cite and differentiate 2610.35074 and Bechler-Speicher et al. (2309.04332); drop the "general relational-time-series test" and traffic side experiment, or demote them. Cut the zoo to about 4 models with working public data (drop the HIST 2018–25 leg unless PIT concept data are found). Make the PIT audit density-matched. Target ICAIF 2027 / CIKM 2027 rather than KDD 2027.

## Author response

**Novelty attack**
- Finding 1, Campagne et al. 2026 (2610.35074). **Accepted.** Verified with `lit.py verify`. Added to related_work.md (26a), references.bib and the novelty_check.md post-review note. In the proposal it appears in Problem & motivation, Gap (as the general precedent), the Novelty delta table (new row and a new "sharing vs neighbourhood" column) and the reading list (#2). The general relational-time-series framing and the METR-LA/NeurIPS D&B leg were removed. The per-node → shared/no-edge → free graph → G* decomposition was added to Proposed approach.
- Finding 2, Bechler-Speicher et al. (2309.04332). **Accepted.** Verified. Added to related_work.md (26b), references.bib, Motivation and the reading list. Swap-at-inference is reframed as a reliance diagnostic only. It no longer screens where to retrain.
- Finding 3, novelty medium-low and wrong venue for the KDD research track. **Accepted.** The contribution type is now "audit, not a new test". Venues were retargeted to ICAIF 2027 (primary), CIKM 2027 applied (early option) and KDD 2028 ADS/D&B (fallback). Novelty was rescored 3 → 2.5.

**Evaluation attack**
- E1, cannot reject. **Accepted.** The confirmatory family is pre-registered as 4 tests (one per model, N4, pooled over windows). Holm's smallest threshold is 0.0125, and B = 99 gives a minimum p of 0.01. A TOST equivalence arm (δ = 0.005 RankIC) with a test-inversion interval gives three labels: value / no material value / inconclusive. All other nulls are exploratory with BH. The "majority fail to reject" headline was removed.
- E2, compute. **Accepted.** Recounted as graphs × seeds × windows: about 4,650 trainings (call it 5,000), or about 170–420 GPU-hours (Compute & timeline). This is below the reviewer's 10⁴–10⁵ range only because of the cuts (4 models, one confirmatory null, R = 2). The per-run time of 2–5 min is still an estimate, to be measured in Month 2, with R = 1 / B = 79 fallbacks.
- E3, hyperparameter asymmetry. **Accepted.** Tuning is now graph-agnostic: an equal 8-config budget on validation years using an independent N4 draw, frozen for G* and all nulls, and stated as part of T. Published hyperparameters are a sensitivity arm.
- E4, nulls ill-defined for typed/weighted/dynamic graphs. **Accepted.** The confirmatory null is now N4 label permutation with one π across all layers, weights and time steps. It is defined identically for RSR, THGNN and HIST. N1–N3 are exploratory, layer-wise with weights carried on edges, and N2/N3 are restricted to static/bipartite graphs. HIST's learned implicit concepts are treated as architecture and left unpermuted (stated in Proposed approach).
- E5, free rivals missing. **Accepted.** Added a sector graph, a training-window correlation graph and a complete/attention graph, each with 10 seeds. They are included in the GVA intervals and the MCS.
- E6, PIT confounds density. **Accepted.** G_PIT is compared with 19 density-matched (per relation type) subsamples of G_snapshot. The density effect is reported separately.
- E7, one test year. **Accepted.** Rolling windows are primary (four 2-year windows 2018–2025, and HIST's 2017–18 and 2019–20). The Feng 2013–17 split is a replication/PIT leg only. p-values are reported per window and pooled. Conditional-on-window validity is stated explicitly.
- E8, power calibration. **Accepted.** The synthetic study uses ΔRankIC 0.005–0.02 and the seed SD measured in the Month-2 replications. It also checks equivalence-arm power.
- E9, realism. **Accepted.** US cost sensitivity is now 10/25/50 bp. Stooq is flagged as survivorship-biased, with P&L as a robustness leg only. I argue that the graph-vs-null comparison is within-universe and so less affected. Neutralisation now uses FF5 + momentum + short-term reversal.

**Feasibility attack**
- HIST concept data only to ~2020 and not PIT. **Accepted.** HIST is tested only on its original 2017–2020 test years, and the 2018–2025 HIST leg was dropped. That leg has no PIT concepts; this is a limitation, not something I can fix.
- THGNN sample-only data. **Accepted.** Relations are rebuilt from Qlib prices (Data table).
- SEC "403". **Accepted (correction).** The SEC row now says 200 with a declared User-Agent, but current SIC only. PIT SIC requires parsing full-index filing headers. It is optional, with Feng's sector snapshot as the labelled fallback.
- Wikidata PIT needs entity content at revision. **Accepted.** The method now specifies `rvprop=content` fetches for about 2,700 entities, planned at 2–3 weeks (Months 3–5).
- Zoo cut to about 4 models; KDD 2027 not achievable. **Accepted.** The zoo is RSR, GAT, THGNN and HIST. HATS, STHAN-SR, GAPNet, TNIC and CRSP were dropped. KDD 2027 was removed as a target.
- R10, forward-citation re-check timed out. **Not addressable here.** I did not re-run OpenAlex forward citations on 2410.07216 / 2602.00888 in this revision. The 2026-12-12 list in novelty_check.md stays unconfirmed by a second pass.

**Score:** proposal self-score 27.0 → 23.5 (see Scores).

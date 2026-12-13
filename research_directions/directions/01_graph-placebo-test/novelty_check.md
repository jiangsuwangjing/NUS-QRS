# Novelty check — graph-placebo-test (Phase 4, 2026-12-12)

Scope of the claim being checked: a **formal Monte Carlo permutation test of graph value-added** for relational stock prediction. It uses a ladder of matched null graphs (empty, Erdős–Rényi, configuration/degree-preserving, sector-block-preserving, label-permutation), **point-in-time vs snapshot edges** and multiple-testing control, applied across a **zoo of 6–8 published stock GNNs** on ≥2 markets. The learned edge-reliability gate from the screening note is **dropped**: GAPNet (2602.00888), HSCA (CIKM 2026, 10.1145/3799682.3841094) and LENS (CIKM 2026, 10.1145/3799682.3840912) cover it.

## Search log
Queries 1–12 are from Phase 3 screening (`02_screening/graph-placebo-test.md`), summarised; queries 13–22 were run today.

| # | date | source | query | hits | relevant |
|---|---|---|---|---|---|
| 1 | screening | arXiv API | `(GNN OR relational OR graph) AND stock AND (placebo OR "random graph" OR shuffled OR randomized OR "degree-preserving")` | 87 | 0 |
| 2 | screening | arXiv API | MTS/spatio-temporal graph AND ("random graph" OR "without graph" OR "do we need") | 265 | 0 |
| 3 | screening | OpenAlex ≥2023 | do GNNs really help stock prediction random graph baseline ablation | 422 | 0 |
| 4 | screening | WebSearch | GNN stock "random graph" / "shuffled edges" ablation | 10 | 2 (2604.10212, 2510.10775) |
| 5 | screening | arXiv API (by date) | stock AND relation AND (denois* OR noisy edges OR edge reliability OR structure learning) | 16 | 1 (2604.19476) |
| 6 | screening | OpenAlex ≥2025-06 | firm relation graph point-in-time look-ahead edges | 133 | 2 (2607.15640; FinMamba) |
| 7 | screening | arXiv API | stock GNN AND (look-ahead OR leakage OR point-in-time OR survivorship) | 0 | 0 |
| 8 | screening | arXiv API (by date) | stock GNN AND (benchmark OR evaluation OR revisit*) | 28 | 1 (2410.07216) |
| 9 | screening | arXiv API | spatio-temporal GNN AND ("random graph" OR identity) AND (rethinking OR simple) | 1 | 1 (STID 2208.05233) |
| 10 | screening | WebSearch | "Topology as a First-Class Object" … | 10 | 2 (GAPNet, ACT 2604.20204) |
| 11 | screening | WebSearch (SSRN) | firm networks placebo random links GNN | 10 | 2 (withdrawn 2606.29290; BSIC blog) |
| 12 | screening | OpenAlex | HSCA abstract lookup | 1 | 1 |
| 13 | **today** | WebSearch | graph neural network stock prediction permutation test random graph null degree-preserving 2026 | 10 | 0 (NGAT 2507.02018, DGDNN, OmniGNN: none tests graphs against nulls) |
| 14 | **today** | arXiv API (by date) | `stock AND (graph OR relational) AND (placebo OR permutation OR "random graph" OR shuffled OR look-ahead)` | — | **did not run: arXiv HTTP 429** (retried twice) |
| 15 | **today**, last 6 months | OpenAlex from 2026-06-01 | graph neural network stock prediction random graph placebo shuffled relations ablation | 8 | 0 (all off-topic) |
| 16 | **today**, last 6 months | OpenAlex from 2026-06-01 | permutation test graph structure value GNN null model degree-preserving rewiring | 347 (top 15 read) | 0 (generic GNN theory; nothing on testing graph value-added) |
| 17 | **today** | Semantic Scholar | stock graph neural network random graph baseline does the graph help | — | **did not run: S2 HTTP 429** |
| 18 | **today** | WebSearch | "stock" GNN "point-in-time" relations look-ahead bias relational graph benchmark 2026 | 10 | 1 tangential (2602.05514, PIT temporal graph for congressional trading, a different task) |
| 19 | **today** | WebSearch | do GNNs really help stock ranking reproducibility random relations CIKM KDD 2026 | 10 | 2: **BSIC "Trading the Network I"** (Sep 2026, student-club blog, random-graph GAT falsification, no formal tests; non-academic); **GraphNetz 2605.09099** (paired tests across GNN *models*, no graph nulls, no finance) |
| 20 | **today**, last 6 months | WebSearch | 2026 stock graph rethinking/revisiting MLP baseline matches GNN | 10 | 0 new (Relational Probing, GAPNet, NGAT, HATS) |
| 21 | **today**, last 6 months | WebSearch | ICAIF 2026 graph stock evaluation null graph configuration model / degree-preserving / edge rewiring | 10 | 0 new (2603.05917 reports +15% from a graph, no null) |
| 22 | **today** | WebSearch | spatio-temporal GNN "random adjacency" / "permuted adjacency" / "shuffled graph" 2026 | 10 | 1 background (Cini et al. 2205.13492: random adjacency competitive on traffic; ablation, no test) |
| 23 | **today** | OpenAlex forward cites of RSR (TOIS 2019), newest 25 of 707 | — | 25 | 0 threats; noted AEQUITAS (CIKM 2026 demo toolkit), LENS (CIKM 2026, reliability-weighted edges), MASTER-EXT25 (Computation 2026, CSI300/800 to 2025 benchmark) |

Sources used: arXiv API, OpenAlex, Semantic Scholar (failed), WebSearch (Google-style), OpenAlex citation graph. That is ≥3 sources and 10 new queries today, 4 of them limited to the last 6 months (15, 16, 20, 21).

## Forward / backward traversal on the 2 closest papers
**HSCA, *Topology as a First-Class Object* (CIKM 2026, 10.1145/3799682.3841094)**
- Backward (28 refs via OpenAlex): RSR (TOIS 2019), THGNN (CIKM 2022), Evaluating Financial Relational Graphs (ICAIF 2024), MASTER, StockMixer, FinGAT, DYCOR (CIKM 2025), MATCC (CIKM 2024), dynamic hypergraph attention, Qlib. None of them runs a null-graph test.
- Forward: 0 citations (published Nov 2026).

**Evaluating Financial Relational Graphs (ICAIF 2024, 2410.07216)**
- Forward (10): HSCA (CIKM 2026), Institutional holdings via node affinities (2607.12067), Relational Probing (2604.10212), GAPNet (2602.00888), NGAT (LNCS 2025), ICAIF 2025 asset-relation extraction, plus off-topic works. No forward citer proposes a placebo/permutation protocol.
- Backward (from screening): the classic relational-stock GNN papers; none has a placebo test.

**GAPNet (2602.00888)** as an extra check: forward cites 0 (OpenAlex). Full text read today (arXiv HTML): NASDAQ/NYSE, test year 2017 only, 5 runs, seed fixed at 2023, unnamed significance test, no costs, no PIT; random-init TPL gives IRR 0.488 vs 0.632 for the best graph in a single row. That supports the motivation.

## Closest 3–5 papers
| Paper | What it does | Null graphs? | Formal inference on graph value? | PIT edges? | Across a model zoo? |
|---|---|---|---|---|---|
| Niu et al. 2024, Evaluating Financial Relational Graphs (ICAIF) | scores graphs by co-movement explanation before prediction | no | no | no | no |
| GAPNet 2026 (arXiv) | learns/rewires task graph; one random-init row | 1 unmatched | no | no | 6 backbones, 1 year |
| HSCA 2026 (CIKM) | supervised topology calibrator, toxic-edge suppression; shuffles its own correction | own module only | no | no | no |
| Huang et al. 2026, LLM-Augmented Semantic Networks (arXiv) | LLM-built S&P 500 network vs random vs SIC | 1 random graph | no | partial | no (portfolio signal) |
| BSIC 2026 blog (non-academic) | MLP/GCN/GAT vs random-graph GAT on S&P 500 correlation graph | 1 unmatched | no (descriptive) | correlation graph is PIT | 3 models, survivorship-biased |

## Verdict: NOVEL (novelty: medium)
No academic paper gives a formal Monte Carlo test with a matched null ladder and PIT audit for graph value-added across published stock GNNs. The closest items are single random-graph controls (GAPNet, 2604.19476, BSIC) and learned edge-reliability methods (HSCA, LENS, GAPNet), which this direction no longer competes with. Novelty is **medium, not high**: shuffle/random-graph ablations are familiar, the statistics are textbook (Besag–Clifford MC tests, configuration models), and the BSIC blog shows that practitioners are already asking the same question. The contribution stands on rigour, breadth (model zoo × markets), PIT reconstruction via Wikidata revisions, and the "which property carries the value" decomposition. **No new killing threat found.** Two new near items to cite and differentiate: GraphNetz (2605.09099; statistical model-vs-model benchmarking, no graph nulls) and AEQUITAS (CIKM 2026 demo; pipeline standardisation, no graph tests).

**Gaps in this check:** arXiv API and Semantic Scholar returned 429 today, so date-sorted arXiv queries were not re-run (queries 14, 17). The Phase 5 reviewer should re-run query 14.

## Post-review note (Phase 5 author revision, 2026-12-13)
The reviewer's independent search (9 queries, 3 sources) found one close non-finance precedent, **Campagne et al. 2026** (arXiv 2610.35074, electricity-load GNN diagnostic protocol: per-node vs shared vs no-edge vs degree-preserving rewiring), and one missing design paper, **Bechler-Speicher et al.** (arXiv 2309.04332). Both were verified with `lit.py verify` today. The finance-specific gap still stands, but the verdict is lowered to **novelty: medium-low**. The general-test framing and the traffic side experiment were dropped, and the protocol is credited to Campagne et al.

## Phase 7 citation audit
(2026-12-13.) All 26 arXiv ids and 25 DOIs in the five files were run in two `lit.py verify` batches (arXiv API and Crossref; every call returned). Claims were checked against the full text with `lit.py text <id> <regex>` (arXiv HTML) or, for DOI-only papers, against the OpenAlex abstract. The non-arXiv URLs (GitHub repos, stooq.com, wikidata.org, Ken French library, bsic.it, the CIKM 2026 site) cannot be reached from this cloud sandbox (GitHub 403, other hosts blocked by the proxy), so the 2026-12-12 local link checks and the reviewer's 2026-12-13 `curl -sIL` checks are kept. None of them is marked failed.

| id | status | fix |
|---|---|---|
| 1608.00607, 1809.09441, 1811.05868, 1908.07999, 2009.11189, 2110.13716, 2208.05233, 2309.04332, 2410.07216, 2507.02018, 2510.10775, 2602.00888, 2602.05514, 2604.10212, 2604.19476, 2604.20204, 2605.09099, 2607.12067, 2607.15640, 2610.35074 | OK; title, authors and year match the bib and the text | none |
| 2205.13492 (Cini et al.) | OK; journal_ref "JMLR 24 (2023)" | related_work #23 venue "arXiv preprint, 2022" → "JMLR 24, 2023"; bib note added |
| 1912.09893 (Errica et al.) | OK; comment "extended version of the paper published at ICLR 2020" | related_work #25 venue → "ICLR 2020"; bib note added |
| 2603.05917 | OK; journal_ref IEEE Access 14 (2026) | bib title case ("Integrated with") and IEEE Access note |
| 2606.29290 | OK; comment confirms the withdrawal | none (already marked withdrawn; not evidence) |
| 2504.20058, 2510.10695 (review R8) | OK (Dukkipati et al. 2025; Chen et al. 2025); search log only | none (not in bib) |
| 10.1007/978-3-032-04555-3_17, 10.1080/07350015.1995.10524599, 10.1086/688176, 10.1093/biomet/76.4.633, 10.1111/1468-0262.00152, 10.1111/j.1540-6261.2008.01379.x, 10.1145/3269206.3269269, 10.1145/3309547, 10.1145/3511808.3557089, 10.1145/3677052.3698644, 10.1145/3799682.3840240, 10.1145/3799682.3840638, 10.1145/3799682.3841094, 10.1198/073500105000000063, 10.1609/aaai.v35i1.16127, 10.1609/aaai.v38i1.27767, 10.1609/aaai.v38i13.29381, 10.1609/aaai.v38i8.28681, 10.18653/v1/2020.emnlp-main.676, 10.2202/1544-6115.1585, 10.3390/computation14120309 | OK (Crossref); title, authors, year and venue match | none |
| 10.1093/rfs/hhv059 | OK (Crossref, online 2015) | none (bib year 2015) |
| 10.3982/ECTA5771 | OK (Crossref title, year and venue; Crossref lists no authors). OpenAlex confirms Hansen, Lunde, Nason | none |
| 10.1145/3799682.3840912 (LENS) | OK (Crossref). Its arXiv version 2611.04217 (comment "Accepted at CIKM 2026") was found in P2 and verified | arXiv link added to related_work #6; bib note |
| 10.1038/s41598-026-81682-9 (review R4) | OK (Crossref): Shehab, *Classical baselines match spatio-temporal GNNs for groundwater quality index prediction …*, Sci. Rep. 2026 | the "[unverified beyond OpenAlex record]" tag in review.md replaced with the verified title; search log only |
| bib `ngat2025arxiv`, `feng2019rsr` | arXiv spells the author "Poti"; RSR journal_ref gives Article 27, 30 pp. | author spelling normalised; pages added |
| "Does a Station Graph Help? … PM2.5" (review R4) | no id given; still [unverified] | none; search log only, not evidence |
| **Claim**, Problem & motivation: GAPNet random graph "remains highly competitive" (IRR 0.488 vs 0.632, **one run**, one test year, no costs) | Quote, IRRs (Table 5: random init 0.4876 vs 0.6319 for the best predefined init; CI-STHPAN backbone, NASDAQ), test year 2017 and "transaction costs are ignored" are confirmed in the full text. **"One run" is not supported**: Tables 3–4 are "averaged over 5 independent runs" and Table 5 gives no run count. The random graph is also only GAPNet's *initialisation*; GAPNet still learns its own edges | sentence reworded ("its learned graph, initialised at random … one ablation row"); Novelty-delta cell "1 random-init run" → "row" |
| **Claim**: "The NASDAQ/NYSE Wikidata relations used by RSR, HATS, STHAN-SR and GAPNet were collected after the 2013–2017 sample" | RSR text: "a recent dump of Wikidata (01/05/2018)", confirmed. GAPNet uses Feng's NASDAQ/NYSE Wiki relations (its Tables 1–2), confirmed. **HATS does not use the NASDAQ/NYSE set**: it uses its own S&P 500 set (431 firms, 2013–2019), with Wikidata relations collected "following Feng et al.". The text available for STHAN-SR (AAAI, no arXiv; abstract only) does not state its relation source | sentence corrected: RSR and GAPNet, January 2018 dump; "HATS built its S&P 500 graph the same way"; STHAN-SR dropped from the claim |
| **Claim**, Why this should work: "HATS's note that many relation types hurt" | HATS: "Information from some irrelevant relations even degraded prediction performance" | reworded to "some relation types degrade accuracy"; related_work #8 annotation corrected (S&P 500, 431 firms, 2013–2019) |
| related_work #9: STHAN-SR "hypergraph over industry/Wikidata relations" | relation source not stated in the abstract (the only text available) | annotation cut to what the abstract states (hypergraph, Hawkes attention, three markets, six years) |
| Claims on Campagne et al. (protocol; edges explain little; no MC p-values or equivalence bounds) | full text: "In none of the three datasets do the edges account for most of a GNN's advantage"; "the means are ranked without testing for significance" (seed std and node resampling only) | none |
| Bechler-Speicher et al. ("fit graph structure even when it is uninformative") | abstract: GNNs use the graph "even when a better solution can be obtained by ignoring it" | none |
| Niu et al. 2024 (scores graphs by co-movement before prediction) | sections 4.3–4.4 "Edge Factor Model: Explain Return / Volatility Correlation" | none |
| Huang et al. (one random-graph control, one signal) | Table 1 has a single "Random Network" row (random top-5 graph, Sharpe 0.541 vs 0.820) | none |
| Yang & Zhang (PIT edges; filing vs knowledge channel) | Table 4 ablations "filing channel only" / "knowledge channel only" | none |
| GraphNetz, NGAT, OmniGNN ("10 stocks"), Cini ("random adjacency often competitive"), 2603.05917 ("+15% from the graph"), MASTER-EXT25 (historical universes, Holm, Newey–West, paired seeds) | each confirmed in the text or abstract | none |
| BSIC blog URL | bsic.it blocked from the cloud | kept as fetched 2026-12-12; motivation only, labelled non-academic |
| Data URLs (Feng, Stooq, Qlib, investment_data, THGNN, HIST, Wikidata API, Ken French, SEC) and the CIKM 2026 dates page | not reachable from the cloud | earlier checks kept; Stooq licence stays "[licence unverified]" |
| 2610.34611 (new) | OK: Maru, Han, Mamidala, 25 Oct 2026 | added to proposal Gap, related_work 26c and bib |

**Counts:** 51 ids checked (26 arXiv, 25 DOIs), plus 2 new ids verified (2611.04217, 2610.34611). 15 claims checked against the text and 7 URLs attempted (all unreachable from the cloud; earlier checks kept). **0 citations failed; 0 removed.** 12 fixes: 2 venues, 3 bib metadata items, 1 review tag, 1 arXiv link, 3 proposal claims (GAPNet "one run", the Wikidata look-ahead list, the HATS wording) and the 2 matching related_work annotations (HATS, STHAN-SR). references.bib now has 48 entries and covers every paper cited as evidence. The only ids not in it are search-log items (2504.20058, 2510.10695, 10.1038/s41598-026-81682-9 and the tangential ids in the re-check below).

## Phase 7 novelty re-check
Window: 2026-06-13 → 2026-12-13. The arXiv API answered today (`lit.py arxiv … sort=submittedDate`), and hits were kept only if submitted on or after 2026-06-13.

| # | source | query | hits in window | relevant |
|---|---|---|---|---|
| P1 | arXiv API, by date | `stock AND (graph OR relational) AND (placebo OR permutation OR shuffled OR "random graph" OR rewiring OR "look-ahead")` | 4 | 0 (2608.09089 is Zhang & Yang on LLM disclosure networks for crash risk; no graph-value test) |
| P2 | arXiv API, by date | `(stock OR equity) AND (GNN OR "graph neural network") AND (ablation OR "null model" OR "empty graph" OR "graph-free" OR "without graph" OR benchmark OR reproducibility OR revisiting)` | 1 | 2611.04217 = LENS (known; arXiv link added) |
| P3 | arXiv API, by date (top 100) | `(stock OR equities OR "cross-sectional return") AND (graph OR relational OR hypergraph)` | 80 titles screened | 0 threats. 2611.34209 (graph-informed deep factor model for stat-arb) and 2609.08106 (Nyström vs full attention, cross-sectional) have no null-graph test |
| P4 | arXiv API, by date | `abs:(GNN OR hypergraph OR "relational graph") AND abs:(stock OR equity)` | 5 | LENS only |
| P5 | arXiv API, by date | `abs:stock AND abs:graph AND abs:(prediction OR forecasting OR ranking OR returns)` | 21 | 0 threats. 2608.14323 (ICAIF '26): an input-shuffled control of a *characteristic* graph, not a stock graph. 2607.19385 (STN-TGAT) and 2606.27670 (CryptoGAT): no random-graph control in the text |
| P6 | arXiv API, by date | `abs:(GNN) AND abs:("permutation test" OR "null model" OR "null graph" OR "degree-preserving" OR rewiring OR "random graph" OR "shuffled graph" OR placebo)` | 22 | 2610.35074 (known); **2610.34611 (new, below)**; the rest is rewiring for over-squashing or theory |
| P7 | arXiv API, by date | `abs:("parameter sharing" OR "neighborhood access" OR "does the graph" OR "graph matter" OR "graph help" OR "without the graph") AND abs:(forecasting OR "time series" OR spatiotemporal)` | 14 | 0 |
| P8 | arXiv API, by date | `abs:("point-in-time" OR "look-ahead" OR Wikidata) AND abs:(graph OR network OR relations) AND abs:(stock OR firm OR returns)` | 12 | 2607.15640 (known); 0 new |
| P9 | OpenAlex, from 2026-06-13 | stock graph neural network does the relation graph help random graph null permutation test | 109 (top 25 read) | 0 |
| F1 | `lit.py cites` 2610.35074 (Campagne et al., closest protocol) | — | 0 | none |
| F2 | `lit.py cites` 2410.07216 (Niu et al., closest finance paper) | — | 10 | the same 10 citers as in Phase 4 (HSCA, 2607.12067, 2604.10212, GAPNet, NGAT, two ICAIF 2025 papers, three off-topic); **closes review R10** |
| F3 | `lit.py cites` 2602.00888 (GAPNet) | — | 0 | **closes review R10** |
| F4 | `lit.py cites` 10.1145/3799682.3841094 (HSCA) | — | 0 | none |
| F5 | `lit.py cites` 2309.04332 (Bechler-Speicher et al.), all 56 citer titles screened | — | 56 | no stock-prediction paper. Non-finance "does the graph help" audits, all verified: 2610.28714 (GraphLLM gains vs simple baselines), doi:10.1007/s11063-026-11833-6 (Katsman, Lou, Gilbert, *When is the Graph Actually Necessary?*, NPL 2026), doi:10.3390/make8080224 (statistical audit of DHG-Bench); doi:10.18421/tem154-96 (GNNs vs tabular models for card fraud, not stock graphs) |

**New paper (verified, now cited):** **Maru, Han, Mamidala, *How Much Graph Is Too Much? Graph Construction and Exposure in Spatio-Temporal Forecasting* (arXiv 2610.34611, Oct 2026).** It is a diagnostic design for spatio-temporal GNNs on US state unemployment, traffic speed and electricity demand. It compares an own-history GRU with randomised-graph controls and separates graph construction from graph exposure. It uses 3 seeds and reports mean ± std, with no formal tests, no PIT audit and no stock models. Randomised graphs match the domain graph on unemployment. This makes it a **second non-finance precedent** next to Campagne et al. for "test the graph against random controls and a graph-free baseline". The protocol side is now more crowded, which reinforces the proposal's own framing ("the contribution is the finance audit, not the test").

**Verdict: no paper substantially does this direction.** Nothing in the window runs a pre-registered null-graph test (with p-values or equivalence) of graph value-added for published stock GNNs, and nothing does a PIT-versus-snapshot edge audit. Novelty stays **medium-low**, the finance-audit core is unchanged, and no score change is made here: Novelty 2.5 already prices in a general protocol precedent. The lead may consider 2.5 → 2 now that there are two such precedents.

## Phase 7 format check
| # | criterion | result | reason |
|---|---|---|---|
| 1 | Template headings, ≤2,800 words, Scores with weighted total | **pass** | all 12 template headings plus the 4 header fields are present; 2,797 words by `wc -w` after the Phase 7 edits; 2.5×2 + 3 + 3×1.5 + 4 + 3 + 4 = 23.5/37.5 checks arithmetically |
| 2 | ≥15 verified annotated papers incl. closest 3–5 | **pass** | 41 numbered entries (#32 holds two papers) plus one labelled non-academic blog; all verified in Phase 7; closest (2410.07216, 2602.00888, HSCA, 2604.19476, 2610.35074, 2610.34611) are in sections A/D |
| 3 | ≥8 queries, ≥3 sources, ≥2 in last 6 months, traversal on 2 closest, table, verdict | **pass** | queries 1–23, R1–R10 and P1–P9 over the arXiv API, OpenAlex, WebSearch and Semantic Scholar (429 in Phase 4); ≥13 restricted to the window; traversal on HSCA and 2410.07216 (Phase 4) plus F1–F5 (Phase 7); "Closest 3–5 papers" table and verdict present |
| 4 | Datasets exist, link opened, cost and licence stated, WRDS flagged | **pass, one caveat** | every Data row was opened in Phase 4–5 (reviewer `curl -sIL`, 2026-12-13); cost stated (all free); licences stated, except Stooq, which is marked "[licence unverified]" because stooq.com is unreachable from the cloud (check it locally); "No WRDS is needed" |
| 5 | Every citation passes; no [unverified] used as evidence | **pass** | 0 failures among 51 + 2 ids. The remaining [unverified] items (Stooq licence, the PM2.5 title in review R4) are not used as evidence. 3 overstated claims were corrected |
| 6 | Fresh review with an Author response that answers every required change (the task brief calls this criterion 2) | **pass** | review.md required changes 1–3 and findings 1–3, E1–E9 and the feasibility items are each answered (Accepted, with the location of the change). The one open item, R10 (forward cites of 2410.07216 and 2602.00888), was closed in Phase 7 (F2, F3) |
| 7 | Timeline to a 2027 submittable result on one consumer GPU | **pass** | Month 1 = Jan 2027; first result (HIST confirmatory test + power curves) in Month 2; CIKM 2027 optional in Month 5; ICAIF 2027 (~Aug) in Months 6–7; ~5,000 trainings ≈ 170–420 GPU-hours on one consumer GPU |

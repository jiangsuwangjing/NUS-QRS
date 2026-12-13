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

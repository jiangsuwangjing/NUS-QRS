# Does the Graph Matter? A Permutation-and-Equivalence Audit of Relational Stock Prediction

**One-line pitch:** A pre-registered Monte Carlo permutation test, with equivalence bounds, that says whether a published stock GNN's graph beats (a) label-permuted copies of itself, (b) free graphs and (c) plain parameter sharing, using point-in-time (PIT) edges. We apply it to 4 published models on US and Chinese data.

**Area(s):** Industry/firm analysis (firm-relation graphs) + statistics/methods (inference, backtest evaluation)
**Contribution type:** (f) evaluation / negative-result audit, with a small (e) protocol component. Not a new GNN and not a new test statistic.

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (primary): 2027 TBA, expect ~early August 2027 (ICAIF 2026 deadline was 2 Aug, extended to 9 Aug 2026).
- **CIKM 2027** applied research track (early option, only if the confirmatory runs are finished): 2027 TBA, expect ~mid/late May 2027 (CIKM 2026 full papers: abstract 16 May, paper 23 May 2026, per cikm2026.diag.uniroma1.it).
- Fallback: **KDD 2028 ADS / Datasets & Benchmarks**, cycle 1 expected ~late July 2027 (TBA). KDD 2027 research (25 Jan 2027) is dropped: too early, and method novelty too low.

## Problem & motivation
**Finance.** Since RSR (Feng et al., TOIS 2019), many papers add firm-relation graphs to stock predictors and report gains. Before paying for a graph feed, a quant team asks: *does this graph add out-of-sample information beyond the features, the architecture and a free graph?* The evidence is thin. GAPNet (2026) reports that its learned graph, initialised at random, "remains highly competitive" (IRR 0.488 vs 0.632 from the best predefined graph; one ablation row, one test year, no costs). A non-academic backtest (BSIC 2026) found a random-graph GAT beat the real one. The NASDAQ/NYSE Wikidata relations used by RSR and GAPNet come from a January 2018 dump, after the 2013–2017 sample, and HATS built its S&P 500 graph the same way, so some edges may be look-ahead.

**ML.** Bechler-Speicher et al. (arXiv 2023) show that GNNs fit graph structure even when it is uninformative, so "the model uses the graph" says nothing about whether the graph helps. Campagne et al. (arXiv 2026) give a diagnostic protocol for electricity-load GNNs that separates parameter sharing from neighbourhood access and finds edges explain little of the gain. Finance needs this answered with formal inference, PIT edges and the field's own models.

## Gap in the literature
- **Campagne et al. 2026** (2610.35074; electricity load) is the general precedent: per-node vs shared vs no-edge vs degree-preserving rewiring. **Maru et al. 2026** (2610.34611; unemployment, traffic, electricity) adds randomised-graph controls against an own-history GRU. Neither reports Monte Carlo p-values or equivalence bounds, has a PIT audit, or covers finance models. We adopt Campagne's decomposition and do not claim a general relational-time-series test.
- **Niu et al.** (ICAIF 2024) score graphs *before* prediction by co-movement fit; no null for predictive value-added.
- **GAPNet** (2602.00888), **HSCA** (CIKM 2026) and **LENS** (CIKM 2026) learn to rewire or reweight edges. Their random/shuffled ablations are single, unmatched controls of their own modules. This proposal does not compete with them.
- **Huang et al.** (2604.19476) uses one random-graph control for one hand-built signal. **Yang & Zhang** (2607.15640) builds PIT economic edges but does not ask whether published GNN gains survive PIT replacement.

**Missing:** for published stock GNNs, (i) a pre-registered test that can *reject* "the graph is exchangeable with its relabelled copies" and can *affirm* "graph value-added is below δ"; (ii) comparisons against free rivals (sector, training-window correlation, complete/attention) and the sharing vs neighbourhood decomposition; (iii) a density-matched PIT-versus-snapshot audit.

## Proposed approach
**Setup.** Universe of N stocks, features X, relational model f_θ(X, G) with hyperparameters h, trained with seed s per rolling window w. The score T(G) is mean daily out-of-sample RankIC, pooled over the W test windows and a fixed seed set S (|S| = R = 2), with the same S for every graph. The secondary score is net-of-cost long-short Sharpe.

**Confirmatory null: label permutation (N4).** G_π = P_π G* P_πᵀ, with one permutation π applied to every relation layer, every edge weight and every time step. N4 keeps the graph's exact shape (layers, weights, degrees, dynamics) and destroys only *which stock is where*. It is therefore defined in the same way for typed static graphs (RSR), weighted daily graphs (THGNN) and bipartite concept graphs (HIST). HIST's learned implicit concepts count as architecture and are left unpermuted. H0: T(G*) is exchangeable with T(G_π). With B draws,

p = (1 + #{b : T(G_πb) ≥ T(G*)}) / (B + 1)

is an exact Monte Carlo p-value (Besag & Clifford 1989; Phipson & Smyth 2010), conditional on the test windows.

**Pre-registered confirmatory family.** There are 4 tests (one per model, N4, primary T pooled over that model's windows), with Holm at α = 0.05. The smallest Holm threshold is 0.0125, so we use **B = 99** (minimum p = 0.01). Every other null and rival is exploratory and reported with BH q-values. (The earlier ~36–72 tests at B = 19–39 could never reject.)

**Equivalence ("no value" as a positive claim).** GVA = T(G*) − mean_b T(G_πb). A 90% interval for GVA comes from inverting the permutation test under a shift model, plus a seed-bootstrap check using 10 extra G* seeds. If the interval lies inside (−δ, δ), with δ = 0.005 RankIC, that is a TOST equivalence claim at 5%. Each model therefore gets one of three labels: *value* (Holm rejects), *no material value* (equivalent) or *inconclusive*.

**Fair hyperparameters.** h is chosen **graph-agnostically**: one validation-years search (equal budget, 8 configs) using an independent N4 draw that is not used in the test. The same h is then frozen for G* and all nulls, so tuning cannot favour G*. Published hyperparameters are a sensitivity arm. This tuning procedure is part of T.

**Exploratory ladder and rivals (B = 19, R = 1; descriptive).** N1 density-matched Erdős–Rényi, N2 configuration and N3 sector-block nulls, all applied layer-wise with weights attached to edges. N2 and N3 run only on static graphs (RSR, GAT) and HIST's bipartite incidence, using double-edge swaps (Fosdick et al. 2018). Free rivals, each with 10 seeds: a sector graph, a top-k training-window return-correlation graph, and a complete graph with attention (MASTER-like). **Decomposition (after Campagne et al.):** per-node model (no sharing) → shared model with no edges (N0) → free graph → G*. Each step gets a GVA interval.

**Swap-at-inference** (train once on G*, evaluate on 1,000 N4 draws) is kept only as a *reliance* diagnostic. Following Bechler-Speicher et al., high reliance is not evidence of value, and the screen does not gate the retrain tests.

**PIT audit (density-matched).** Wikidata edges for the Feng universe are rebuilt as of each training cut-off by fetching entity *content* at the relevant revision (`prop=revisions&rvprop=content&rvstart=…`) for about 2,700 entities and parsing claims. A 2013 graph is much sparser than the snapshot, so we compare G_PIT with 19 random subsamples of G_snapshot matched to |E_PIT| (per relation type). The difference then measures *which* edges, not *how many*. T(G_snapshot) − T(subsample) separately gives the density effect.

## Why this should work
- **It can now reject**, and the equivalence arm makes "no value" reportable.
- **Exactness.** Randomisation is over graphs, with h fixed independently of G* and seeds shared, so size is exact conditional on the windows. Time dependence affects power, not size. Rolling windows give per-window and pooled p-values.
- **Preliminary evidence:** GAPNet's random-init row, the BSIC result, HATS's finding that some relation types degrade accuracy, and Campagne et al.'s electricity finding all suggest some published gains will be "no material value". Graphs that survive N4 and beat the free rivals give a useful positive answer.

## Novelty delta
| | Null/placebo graphs | Shape-preserving null for typed/weighted/dynamic graphs | Formal p-value + equivalence | PIT edge audit (density-matched) | Sharing vs neighbourhood decomposition | Finance model zoo |
|---|---|---|---|---|---|---|
| Campagne et al. 2026 (arXiv, electricity) | no-edge + degree-preserving rewiring | no (simple graphs) | no | no | **yes** | no |
| Niu et al. 2024 (ICAIF) | no | no | no (descriptive) | no | no | graphs only |
| GAPNet 2026 (arXiv) | 1 random-init row | no | no | no | no | 6 backbones, 1 test year |
| HSCA 2026 (CIKM) | shuffled own correction | no | no | no | no | own model |
| Yang & Zhang 2026 (arXiv) | no | no | no | builds PIT graph | no | no |
| **This work** | **N4 (confirmatory) + N0–N3 + 3 free rivals** | **yes** | **yes (exact MC, Holm, TOST)** | **yes** | **yes** | **4 models × US/China** |

Method parts are textbook and the protocol follows Campagne et al.; the contribution is the finance audit.

## Data
| Dataset | Use | Licence / cost | Link check |
|---|---|---|---|
| Feng NASDAQ/NYSE + relations, 2013–2017 | replication; PIT audit | AGPL-3.0, free | [github.com/fulifeng/Temporal_Relational_Stock_Ranking](https://github.com/fulifeng/Temporal_Relational_Stock_Ranking): OK (`relation.tar.gz`, wiki and ticker files) |
| Stooq bulk daily US prices | US rolling windows 2018–2025 | free; terms [licence unverified] | [stooq.com/db/h/](https://stooq.com/db/h/): OK. **Survivorship-biased** (current listings): the graph comparison is within-universe, but trading P&L is a robustness leg only |
| Qlib + community A-share data (to Dec 2026) | CSI300 2018–2025 for THGNN; free rivals | MIT / Apache-2.0 | [microsoft/qlib](https://github.com/microsoft/qlib), [chenditc/investment_data](https://github.com/chenditc/investment_data): OK. Whether instrument files give PIT index membership is checked in Month 1 |
| THGNN code | THGNN | no licence stated | [TongjiFinLab/THGNN](https://github.com/TongjiFinLab/THGNN): OK, but `data/` holds only an 11 KB sample; relations are rebuilt from Qlib prices (PIT by construction if windows are correct) |
| HIST code + CSI300 stock-to-concept file | HIST, original data only | no licence file (research use) | [Wentao-Xu/HIST](https://github.com/Wentao-Xu/HIST): OK, but the concept file is a single snapshot that appears to end in 2020 and is not PIT. **HIST is tested only on its original 2017–2020 test years; no 2018–2025 HIST leg** |
| Wikidata revision API | PIT Wikidata edges | CC0 | [wikidata.org/w/api.php](https://www.wikidata.org/w/api.php): OK; entity-content fetching planned at 2–3 weeks |
| SEC EDGAR | PIT SIC for sector rival / N3 (optional) | public domain | `data.sec.gov/submissions` returns 200 with a declared User-Agent (reviewer check), but it gives **current** SIC only. PIT SIC needs parsing filing headers from the EDGAR full-index. Fallback: Feng's sector file (snapshot), labelled as such |
| Ken French data library | FF5 + momentum + short-term reversal for neutralisation | free | [data_library.html](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html): OK |

No WRDS is needed. HATS, STHAN-SR, TNIC and CRSP are dropped from the core plan.

## Experiments & evaluation
- **Model zoo (4):** RSR (typed Wikidata + sector, US), GAT in PyG on the same typed graph (US), THGNN (daily weighted correlation graph, CSI300), HIST (concept bipartite graph, original CSI300 data). **Graph-free baselines:** MLP, LightGBM, StockMixer, MASTER.
- **Windows:** primary results use rolling windows. These are four 2-year test windows, 2018–2025, for RSR, GAT and THGNN, and HIST's original 2017–2018 and 2019–2020 years. The Feng 2013–2017 split is a replication and PIT leg only.
- **Tests:** confirmatory N4 (B = 99, R = 2, Holm over 4); TOST at δ = 0.005; exploratory N0–N3 and rivals with BH; per-window and pooled p-values; Diebold–Mariano (Newey–West) on daily RankIC for G* vs N0; model confidence set over {G*, free rivals, N0, per-node, graph-free baselines}.
- **Trading:** top-k / decile long-short. One-way cost sensitivity is 10/25/50 bp for US and 15 bp plus stamp duty for A-shares. Turnover is reported. Alpha is neutralised on FF5 + momentum + short-term reversal.
- **Leakage:** PIT edges; universe fixed at training start; training-only standardisation; validation-only tuning.
- **Validating the test:** a synthetic market with planted spillovers at ΔRankIC 0.005–0.02, with seed variance set to the values measured in the Month-2 replications. It reports size under a planted null, power at B = 99 and R = 2, and the equivalence-arm power.

## Expected results & what would count as failure
- **Expected:** at least one model is labelled *no material value* against N4 or the free correlation graph. Most of the graph-model gain over a per-stock model comes from parameter sharing (per-node → N0). The density-matched PIT audit shows a small but measurable look-ahead effect for Wikidata edges. THGNN's correlation graph is the most likely survivor.
- **Failure:** (i) most models are *inconclusive*, because seed variance makes the GVA interval wider than 2δ. The synthetic study flags this in Month 2, and then R is raised for fewer models. (ii) Replications miss the published numbers badly; we report replication fidelity and treat it as a finding. (iii) A finance-specific systematic study appears first.

## Risks & mitigations
- **"Just an ablation" / low method novelty (high).** Accept it. Pitch the paper as an audit at ICAIF/CIKM applied, with pre-registration, equivalence and PIT as the selling points. Do not pitch it as a new test.
- **Scoop (medium).** Move fast; finance zoo + PIT is the defensible core.
- **Porting TF1 RSR.** Reimplement in PyG; GAT is the US fallback.
- **Wikidata PIT effort (2–3 weeks).** Cache locally; fallback: audit only the largest relation types.
- **Compute overrun.** If per-run time exceeds 5 min, use R = 1 (halving cost) before cutting B. B = 79 (minimum p = 0.0125) is the floor.

## Compute & timeline
**Recount (trainings = graphs × seeds × windows):**
- Confirmatory: 100 × 2 × 4 for each of RSR, GAT and THGNN, plus 100 × 2 × 2 for HIST, gives 2,800.
- Exploratory nulls: about 3 × 20 × 1 × 3.5 × 4 ≈ 840.
- Free rivals, N0 and per-node: 5 × 10 × 3.5 × 4 ≈ 700.
- Tuning: 8 configs × 4 models × windows ≈ 110.
- PIT audit and replication: about 200.
- **Total ≈ 4,650, call it 5,000.**

At 2–5 min each: ~170–420 GPU-hours (1–3 weeks on one consumer GPU). The earlier ~1,800 ignored seeds × windows.

| Month | Milestone |
|---|---|
| 1 (Jan 2027) | N4/N1–N3 samplers (layer- and weight-aware), MC/Holm/TOST harness, synthetic size study; check Qlib PIT membership. |
| 2 | Replicate GAT (Feng), HIST (original) and THGNN (Qlib-built relations). Measure per-run time and seed SD; power study calibrated with them. **First result:** HIST confirmatory test plus power curves. |
| 3 | Port RSR; graph-agnostic tuning; launch confirmatory runs in the background. Start Wikidata PIT reconstruction. |
| 4 | Finish confirmatory runs; exploratory ladder, free rivals, decomposition. |
| 5 (May 2027) | Density-matched PIT audit; costs and neutralisation; optional EDGAR PIT SIC. CIKM 2027 applied, if complete. |
| 6–7 | Robustness, release `graphperm` code and seeds, write-up for **ICAIF 2027** (~Aug). |

## Skills to learn + reading list
Skills: permutation/equivalence testing, random-graph nulls, PyG, Qlib, PIT discipline. Reading order:
1. Feng et al., *Temporal Relational Ranking for Stock Prediction* (TOIS 2019).
2. Campagne et al., *A Diagnostic Protocol for GNNs in Electricity Load Forecasting* (arXiv 2026), the protocol to adapt.
3. Bechler-Speicher et al., *Graph Neural Networks Use Graphs When They Shouldn't* (arXiv 2023).
4. Xu et al., *HIST* (2021); Xiang et al., *THGNN* (CIKM 2022).
5. Niu et al., *GAPNet* (2026), Table 5; *Topology as a First-Class Object* (CIKM 2026).
6. Besag & Clifford (1989); Phipson & Smyth (2010).
7. Fosdick et al., *Configuring Random Graph Models with Fixed Degree Sequences* (SIAM Review 2018).
8. Diebold & Mariano (1995); Hansen, Lunde & Nason, *The Model Confidence Set* (Econometrica 2011).
9. Yang & Zhang, *LLM Latent Edge Measurement* (2026), for PIT edges.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 2.5 | Finance gap still open, but Campagne et al. already give the protocol (sharing vs neighbourhood, rewiring) and the statistics are textbook. Novelty: medium-low |
| Significance | 3 | A clean answer for a widely cited CIKM/AAAI literature, now finance-only; no general-tool claim |
| Feasibility (×1.5) | 3 | Public data confirmed and zoo cut to 4, but about 5,000 trainings, RSR porting and Wikidata content reconstruction |
| Venue fit | 4 | ICAIF / CIKM applied value audit-style papers and published the tested models |
| Risk (higher = lower) | 3 | The test can now reject or affirm, but the equivalence arm may come out inconclusive if seed variance is large |
| Time to first result | 4 | Power curves and the HIST confirmatory test by Month 2 |
| **Weighted total** | **2.5×2 + 3 + 3×1.5 + 4 + 3 + 4 = 23.5 / 37.5** | |

Pre-review score: 27.0 → post-review: 23.5. Novelty 3→2.5 because Campagne et al. (2610.35074) pre-empt the protocol and the "general test" framing was dropped. Significance 4→3 because the generality claim and traffic leg were removed. Feasibility 4→3 because the original compute estimate (~1,800 trainings) ignored seeds × windows, and the Holm-consistent B plus the PIT content reconstruction roughly triple the work even after the cut to 4 models. Other scores unchanged.

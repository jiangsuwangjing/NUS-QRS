# Does the Graph Matter? A Monte Carlo Permutation Test for Relational Stock Prediction

**One-line pitch:** A formal, finite-sample-valid permutation test, using a ladder of matched null graphs and point-in-time (PIT) edges, that returns a p-value and an effect size for "graph value-added" in any relational stock model. We apply it to a zoo of 6–8 published stock GNNs on US and Chinese markets.

**Area(s):** Industry/firm analysis (firm-relation graphs) + statistics/methods (inference, backtest evaluation)
**Contribution type:** (f) evaluation / negative-result audit + (e) statistical methodology. A reusable test and protocol, not a new GNN.

**Target venues + 2027 deadlines:**
- **CIKM 2027** (full or applied research track; CIKM published RSR-era, THGNN and HSCA papers). 2027 TBA, expect ~mid/late May 2027 (CIKM 2026 full papers: abstract 16 May, paper 23 May 2026, per cikm2026.diag.uniroma1.it).
- **KDD 2027** research track, cycle 2: abstract **18 Jan 2027**, paper **25 Jan 2027** (AoE; verified 2026-12-12 on kdd2027.kdd.org/research-track-call-for-papers/). This is too early for the full study. **KDD 2028 cycle 1** (expect ~late July 2027) is realistic for the ADS or Datasets & Benchmarks track.
- **ACM ICAIF 2027**: 2027 TBA, expect ~early August 2027 (ICAIF 2026 deadline was 2 Aug, extended to 9 Aug 2026).
- Stretch: **NeurIPS 2027 Datasets & Benchmarks**, with a traffic/MTS side experiment showing the test is general: 2027 TBA, expect ~May 2027.

## Problem & motivation
**Finance.** Since Temporal Relational Ranking (RSR, Feng et al., TOIS 2019), dozens of papers have added firm-relation graphs (industry, Wikidata, supply chain, concepts, return correlations) to stock predictors and reported gains. In practice a quant team wants to know one thing before it pays for a graph data feed: *does the graph carry out-of-sample information beyond what the node features and the architecture already provide?* The evidence is thin. GAPNet (2026) reports that a **randomly initialised** graph "remains highly competitive" on NASDAQ (IRR 0.488 vs 0.632 for the best real graph, one run, one test year, no costs). An independent student-club backtest (BSIC 2026, non-academic) found that a random-graph GAT *beat* the real correlation graph at K=10 and 20 neighbours, and that an MLP beat both GNNs. Most benchmark graphs are also snapshots: the NASDAQ/NYSE Wikidata relations used by RSR, HATS, STHAN-SR and GAPNet were collected after the 2013–2017 sample, so some edges are look-ahead.

**ML.** Testing whether a structural input matters is a general problem for graph learning. Spatio-temporal forecasting has the same puzzle: identity embeddings (STID, CIKM 2022) and random adjacencies (Cini et al., arXiv 2022) often match "real" graphs. Benchmarking frameworks (GraphNetz 2026) add paired tests across *models*, but none tests the *graph* against a principled null. A clean, model-agnostic permutation test with known size gives the field a standard tool and a sanity check, much as Shchur et al. (2018) and Errica et al. (2020) did for GNN evaluation (both arXiv preprints).

## Gap in the literature
- **Evaluating Financial Relational Graphs** (Niu et al., ICAIF 2024) scores graphs *before* prediction by how well they explain co-movement. It gives no null distribution for predictive value-added and no PIT audit.
- **GAPNet** (2602.00888) and **HSCA / Topology as a First-Class Object** (CIKM 2026) learn to rewire or down-weight edges. Their random-initialisation and "shuffled correction" ablations are single, unmatched controls of *their own module*. **LENS** (CIKM 2026) weights LLM-extracted edges by reliability. All of these are constructive edge-reliability methods, so this proposal **drops the learned edge gate** and does not compete with them.
- **Cross-Stock Predictability via LLM-Augmented Semantic Networks** (2604.19476) uses one random-graph control for one hand-built signal. It has no degree- or sector-matched null and no model zoo.
- **LLM Latent Edge Measurement** (2607.15640) builds PIT economic edges but does not ask whether published GNN gains survive PIT replacement.
- **AEQUITAS** (CIKM 2026 demo) standardises stock-model comparison pipelines but does not test graph structure.
- **Finance economics** (e.g. Cohen & Frazzini 2008) uses placebo links for a single signal, never across ML architectures.

**Missing:** (i) a *formal* test, with a stated null hypothesis, exact Monte Carlo p-values and effect sizes, of whether a specific graph adds predictive value in a specific trained model; (ii) a *ladder* of nulls that says *which* graph property (identity, sector block structure, degree sequence, mere sparsity) carries the value; (iii) a PIT-versus-snapshot edge audit; (iv) all of this applied systematically across the published model zoo with costs and multiple-testing control.

## Proposed approach
**Setup.** Universe of N stocks, features X, a relational model f_θ(X, G) trained by a stochastic procedure (seed s) on a training window, and out-of-sample score T(G, s). The primary T is mean daily RankIC; secondary scores are net-of-cost long-short Sharpe and top-k return.

**Null ladder.** Each null model N_k defines a distribution over graphs that keeps the property set P_k of the real graph G* and randomises everything else:

| Null | Preserves | Removes | Sampler |
|---|---|---|---|
| N0 empty / self-loop | features + architecture | all edges | — |
| N1 Erdős–Rényi | edge count (density) | who connects to whom | G(N, m) |
| N2 configuration | degree sequence | identity beyond degree | double-edge-swap MCMC (Fosdick et al. 2018) |
| N3 sector-block | degrees + sector-to-sector edge counts | within-block identity | degree-corrected block swaps within GICS/SIC blocks |
| N4 label permutation | the exact graph shape (isomorphic) | which stock sits at which node | random permutation π, G_π = P_π G* P_πᵀ |

For hypergraphs (STHAN-SR, HIST concepts) we apply the same ladder to the bipartite stock–hyperedge incidence matrix, using bipartite degree-preserving swaps.

**Test (retrain null, the gold standard).** H0_k: G* is exchangeable with draws from N_k as far as out-of-sample performance is concerned. Draw G_1..G_B ~ N_k and fresh seeds s_0..s_B. Train and evaluate T_b = T(G_b, s_b) and T_0 = T(G*, s_0). Then

p_k = (1 + #{b : T_b ≥ T_0}) / (B + 1),

which is an exact Monte Carlo test (Besag & Clifford 1989; Phipson & Smyth 2010). Because the real graph and every null graph go through the same stochastic training, seed noise sits inside the null and the size is exact without asymptotics. To gain power from seed averaging, we use the *paired multi-seed* statistic T̄(G) = mean over R seeds, with the same seed set for every graph. **Effect size:** graph value-added GVA_k = T̄(G*) − median_b T̄(G_b), reported in RankIC units and in net Sharpe, with a percentile interval.

**Cheap screening null (swap-at-inference).** Train once on G*, then evaluate on B=1,000 null graphs without retraining. This tests *reliance* (does the trained model use the specific edges?), not value-added. It is cheap and flags where retraining is worth the compute.

**Reading the ladder.** p_4 small but p_3 large means the value comes from sector block structure, so a sector graph would do. p_2 small and p_3 small means there is information beyond sector. p_0 large means the GNN is no better than the same architecture with no edges.

**PIT audit.** For Wikidata-based graphs (RSR/HATS/STHAN-SR NASDAQ and NYSE data) we rebuild each edge as of the training cut-off from Wikidata **revision history** (public API; checked below). We then compare T(G_snapshot) − T(G_PIT) and run the null ladder on both graphs. For correlation graphs (THGNN-style) we verify that the window ends before each prediction date. Industry edges use SIC codes from EDGAR filing headers dated before the test window.

**Multiple testing.** Across models × markets × nulls we control FWER with Holm on the confirmatory family (N0, N2, N4 on the primary T) and report BH-adjusted q-values elsewhere. We also report a Hansen–Lunde–Nason model confidence set over {real, nulls, graph-free baselines}.

## Why this should work
- **Validity is by construction.** Monte Carlo permutation tests are exact under H0 for any B, even with heavy-tailed, serially dependent returns, because the randomisation is over graphs, not over time. Time dependence affects power, not size.
- **Preliminary evidence points to an interesting answer either way.** GAPNet's random-init result (one run) and the BSIC random-graph result suggest many published gains will not reject N1/N2. HATS itself reported that adding many relation types hurt. If some graphs (e.g. sparse supply-chain or sector graphs) do survive N3, that is a useful positive finding for practitioners.
- **Cheap per run.** Stock GNNs on 300–1,700 nodes train in minutes, so B=19–39 retrains per null is affordable.

## Novelty delta
| | Placebo/null graphs | Matched null ladder (degree / sector / isomorphic) | Formal p-value + effect size | PIT edge audit | Model zoo × markets | Costs + multiple testing |
|---|---|---|---|---|---|---|
| Niu et al. 2024 (ICAIF) Evaluating Fin. Relational Graphs | no | no | no (descriptive) | no | graphs only, no models | no |
| GAPNet 2026 (arXiv) | 1 random-init run | no | no | no | 6 backbones, 1 test year | no |
| HSCA 2026 (CIKM) | shuffled own correction | no | no | no | own model | partial |
| Huang et al. 2026 (2604.19476) | 1 random graph | no | no | no | 1 signal, S&P 500 | partial |
| Yang & Zhang 2026 (2607.15640) | no | no | no | **yes** (builds PIT graph) | no | no |
| **This work** | **yes, 5 nulls** | **yes** | **yes (exact MC)** | **yes (Wikidata revisions, EDGAR SIC)** | **6–8 models × 2–3 markets** | **yes** |

## Data
| Dataset | Use | Licence / cost | Link check 2026-12-12 |
|---|---|---|---|
| Feng et al. NASDAQ/NYSE prices + relations (sector-industry, Wikidata), 2013–2017 | direct replication of RSR / STHAN-SR / GAPNet setups | AGPL-3.0, free | [github.com/fulifeng/Temporal_Relational_Stock_Ranking](https://github.com/fulifeng/Temporal_Relational_Stock_Ranking): **OK** (repo `data/` lists `relation.tar.gz`, wiki and ticker files) |
| HIST CSI300 stock-to-concept graph | HIST hypergraph leg | repo has no licence file (research use) | [github.com/Wentao-Xu/HIST](https://github.com/Wentao-Xu/HIST): **OK** (`data/csi300_stock2concept.npy`) |
| Qlib framework + GATs/HIST benchmarks | model implementations, CSI300/CSI800 pipeline | MIT | [github.com/microsoft/qlib](https://github.com/microsoft/qlib): **OK** (updated 2026-12-09) |
| Community Qlib A-share data (daily, to Dec 2026) | extend China test to 2018–2025 | Apache-2.0 | [github.com/chenditc/investment_data](https://github.com/chenditc/investment_data): **OK** (latest release 2026-12-12) |
| THGNN code | THGNN model | repo, no licence stated | [github.com/TongjiFinLab/THGNN](https://github.com/TongjiFinLab/THGNN): **OK** (old URL github.com/finint/THGNN redirects) |
| HATS code | HATS model | no licence stated | [github.com/dmis-lab/hats](https://github.com/dmis-lab/hats): **OK** |
| Wikidata revision history API | PIT reconstruction of Wikidata edges | CC0 | [wikidata.org/w/api.php](https://www.wikidata.org/w/api.php?action=query&prop=revisions&titles=Q95&rvlimit=1&rvstart=2013-01-01T00:00:00Z&rvdir=older&rvprop=timestamp|ids&format=json): **OK** (returned a revision dated 2012-12-30); dumps at [dumps.wikimedia.org/wikidatawiki/entities](https://dumps.wikimedia.org/wikidatawiki/entities/): **OK** |
| SEC EDGAR filing headers (SIC per filing date) | PIT industry edges | public domain | [sec.gov EDGAR](https://www.sec.gov/edgar/sec-api-documentation): **FAIL (HTTP 403)** to an anonymous client. SEC fair-access rules require a declared User-Agent; expected to work with one, but not confirmed. Fallback: Feng's sector-industry file (snapshot) plus the N3 null, which needs only blocks. |
| Stooq bulk daily US prices | extend US test to 2018–2025 | free; terms [licence unverified] | [stooq.com/db/h/](https://stooq.com/db/h/): **OK**. Survivorship caveat (current listings) → [WRDS] CRSP optional for a delisting-corrected robustness check |
| Hoberg–Phillips TNIC | optional text-based industry graph | free download; keyed by gvkey → **[WRDS]** to link to returns | [hobergphillips.tuck.dartmouth.edu](https://hobergphillips.tuck.dartmouth.edu/tnic_basedata.html): **OK** |
| Ken French data library | factor returns to neutralise long-short portfolios | free | [mba.tuck.dartmouth.edu ... data_library.html](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html): **OK** |

Core plan needs **no WRDS**. TNIC and CRSP are optional robustness legs.

## Experiments & evaluation
- **Model zoo (6–8):** RSR (Feng 2019), HATS (2019), STHAN-SR (AAAI 2021), HIST (2021), THGNN (CIKM 2022), Qlib GAT, GAPNet-on-CI-STHPAN (if code is released; otherwise drop), and a plain GCN/GAT reference. **Graph-free baselines:** MLP, LightGBM, StockMixer (AAAI 2024), MASTER (AAAI 2024).
- **Markets / periods:** (a) NASDAQ and NYSE 2013–2017, the original splits, for faithful replication; (b) US extension 2018–2025 with rolling annual retrains; (c) CSI300/CSI800 2018–2025 with rolling retrains. Regime splits: 2020 COVID crash, 2022 rate shock, A-share 2015/2024 episodes.
- **Tests:** null ladder N0–N4, retrain null with B=19 (minimum p = 0.05) on the confirmatory set and B=39 where compute allows; swap-at-inference null with B=1,000 everywhere; Holm/BH; Diebold–Mariano on daily RankIC (real vs N0) with Newey–West errors; model confidence set.
- **Trading:** top-k / decile long-short, 10 bp (US) and 15 bp + stamp duty (A-share) one-way costs, turnover reported, factor-neutralised alpha with Fama–French factors.
- **Leakage safeguards:** PIT edges as above; universe fixed at each training start; features standardised on training data only; no hyperparameter tuning on test years (use original papers' hyperparameters, tuned only on validation years); all code and seeds released.
- **Sanity checks on the test itself:** (1) a synthetic market where the true graph drives returns (planted spillover) to show power; (2) a planted-null market to show the empirical size is close to nominal.

## Expected results & what would count as failure
- **Expected:** a majority of published graphs fail to reject N1/N2 on the primary metric after costs; sector-level structure (N3) explains most of the surviving value; snapshot-vs-PIT Wikidata edges inflate RankIC by a measurable amount. A few graphs (e.g. HIST concepts, sparse correlation graphs) may survive, which gives a constructive message about which relation types are worth paying for.
- **Failure:** (i) The test has too little power at feasible B and seed counts, so everything is inconclusive. Mitigation: the synthetic power study sets B and R in advance, and the swap-at-inference null still gives strong reliance evidence. (ii) Replications fail badly, so the original numbers cannot be reproduced and "graph value" is confounded with "broken replication". We report replication fidelity explicitly. (iii) A competing systematic placebo study appears; see Risks.

## Risks & mitigations
- **Scoop risk (medium).** The idea is natural, and HSCA/GAPNet show reviewers already accept shuffle ablations. Mitigation: move fast toward a CIKM 2027 submission, and lead with what an ablation lacks: the formal test, the null ladder and PIT.
- **"Just an ablation" reviewer critique.** Mitigation: present the method as a general test for relational time-series models with size/power theory and synthetic validation; add a traffic (METR-LA) side experiment for generality.
- **Porting cost.** Old TF1 code (RSR, HATS). Mitigation: reimplement in PyTorch Geometric and validate against the reported numbers; prioritise models with Qlib/PyTorch code (HIST, GAT, THGNN).
- **Wikidata PIT reconstruction effort.** ~2,700 entities × revision queries is rate-limited but small. Cache locally.
- **SEC 403.** Use a declared UA per SEC policy. If that is blocked, the N3 null needs only sector blocks, and Feng's sector file suffices.
- **Survivorship in US extension.** Flag it; CRSP robustness [WRDS] if access is confirmed.

## Compute & timeline
Compute: about 8 models × 3 market legs × (10 real-seed runs + 3 nulls × 19 + 10 empty) ≈ 1,800 trainings at ~2–5 min each ≈ 60–150 GPU-hours on one consumer GPU, plus cheap inference nulls. Feasible over a few weeks of background runs.

| Month | Milestone |
|---|---|
| 1 (Jan 2027) | Read core papers; implement null samplers (networkx double-edge swap, block swaps, bipartite swaps) and the MC test harness; synthetic planted-graph power/size study. **First result:** size/power curves. |
| 2 | Replicate RSR + GAT + HIST on Feng NASDAQ and Qlib CSI300; first real p-values (swap null plus retrain null on 2 models). |
| 3 | Port HATS, STHAN-SR, THGNN; full null ladder on 2013–2017 data. |
| 4 | Wikidata PIT reconstruction; snapshot-vs-PIT audit; EDGAR SIC. |
| 5 (May 2027) | Rolling 2018–2025 extensions (US and CSI800), costs, regime splits, multiple-testing tables. **Submit CIKM 2027** (expect ~late May). |
| 6–7 | Traffic/MTS generality experiment; open-source `graphperm` package; write-up for ICAIF 2027 (~Aug) or KDD 2028 cycle 1 (~Jul) if CIKM rejects. |

## Skills to learn + reading list
Skills: permutation/Monte Carlo testing; random-graph null models; PyTorch Geometric; Qlib; PIT data discipline; Newey–West / DM tests. Reading order:
1. Feng et al., *Temporal Relational Ranking for Stock Prediction* (TOIS 2019), the base setup and data.
2. Xu et al., *HIST* (2021) and Xiang et al., *THGNN* (CIKM 2022), two other graph families.
3. Niu et al., *GAPNet* (2026), especially Table 5 (random init), and *Topology as a First-Class Object* (CIKM 2026).
4. Besag & Clifford (1989), *Generalized Monte Carlo significance tests*; Phipson & Smyth (2010), *Permutation p-values should never be zero*.
5. Fosdick et al., *Configuring Random Graph Models with Fixed Degree Sequences* (SIAM Review 2018).
6. Shchur et al., *Pitfalls of Graph Neural Network Evaluation* (arXiv 2018); Errica et al., *A Fair Comparison of Graph Neural Networks for Graph Classification* (arXiv 2019/2020).
7. Shao et al., *STID* (CIKM 2022); Cini et al., *Sparse Graph Learning from Spatiotemporal Time Series* (arXiv 2022).
8. Diebold & Mariano (1995); Hansen, Lunde & Nason, *The Model Confidence Set* (Econometrica 2011).
9. Cohen & Frazzini, *Economic Links and Predictable Returns* (JF 2008), the finance placebo-link tradition.
10. Yang & Zhang, *LLM Latent Edge Measurement* (2026), for PIT edge thinking.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | No systematic, formal null-ladder plus PIT test exists, but shuffle/random ablations are familiar, so "novelty: medium". |
| Significance | 4 | Could reframe a large CIKM/KDD/AAAI literature and gives a reusable tool for any relational time-series model. |
| Feasibility (×1.5) | 4 | Public data and code, small GNNs, simple statistics; porting old code is the main cost. |
| Venue fit | 4 | CIKM/ICAIF are natural homes (they published the tested models); KDD ADS/D&B plausible. |
| Risk (higher = lower) | 3 | Scoop risk and the "only an ablation" critique; mitigated by formal test and PIT audit. |
| Time to first result | 4 | Synthetic size/power plus first replicated p-values in ~2 months. |
| **Weighted total** | **3×2 + 4 + 4×1.5 + 4 + 3 + 4 = 27.0 / 37.5** | |

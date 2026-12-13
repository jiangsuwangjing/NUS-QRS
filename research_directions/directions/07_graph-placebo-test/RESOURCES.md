# Resources — Does the Graph Matter? A Permutation-and-Equivalence Audit of Relational Stock Prediction

*Direction 07 of 10. A self-contained resource pack for whoever carries out this direction. Generated 2026-12-13 from
every file written for this idea in Phases 1–7 (landscape, screening, deep dive, review, verification).*

**Pitch.** A pre-registered Monte Carlo permutation test, with equivalence bounds, that says whether a published stock GNN's graph beats (a) label-permuted copies of itself, (b) free graphs and (c) plain parameter sharing, using point-in-time (PIT) edges. We apply it to 4 published models on US and Chinese data.

**Start here:** [proposal.md](proposal.md) (plan, method, evaluation, timeline) → [review.md](review.md) (what a hostile
reviewer attacked and how the plan changed) → [related_work.md](related_work.md) (annotated closest work) →
[novelty_check.md](novelty_check.md) (search logs you can re-run, Phase 7 citation audit) → [references.bib](references.bib).

Contents: 1. Reading list · 2. Closest prior work · 3. Datasets · 4. Code repositories · 5. Venues and deadlines ·
6. All papers cited in this direction (64) · 7. More papers found while screening this idea (0) · 8. Wider
context · 9. Tools for keeping the literature current · 10. Open checks before starting

## 1. Reading list and skills (in reading order)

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

## 2. Closest prior work (novelty delta)

These are the papers a reviewer will compare you against. Re-check them for new versions before submitting.

| | Null/placebo graphs | Shape-preserving null for typed/weighted/dynamic graphs | Formal p-value + equivalence | PIT edge audit (density-matched) | Sharing vs neighbourhood decomposition | Finance model zoo |
|---|---|---|---|---|---|---|
| Campagne et al. 2026 (arXiv, electricity) | no-edge + degree-preserving rewiring | no (simple graphs) | no | no | **yes** | no |
| Niu et al. 2024 (ICAIF) | no | no | no (descriptive) | no | no | graphs only |
| GAPNet 2026 (arXiv) | 1 random-init row | no | no | no | no | 6 backbones, 1 test year |
| HSCA 2026 (CIKM) | shuffled own correction | no | no | no | no | own model |
| Yang & Zhang 2026 (arXiv) | no | no | no | builds PIT graph | no | no |
| **This work** | **N4 (confirmatory) + N0–N3 + 3 free rivals** | **yes** | **yes (exact MC, Holm, TOST)** | **yes** | **yes** | **4 models × US/China** |

Method parts are textbook and the protocol follows Campagne et al.; the contribution is the finance audit.

## 3. Datasets

Copied from the proposal. "Link checked" notes come from alex's machine (2026-12-12/13); the cloud sandbox could not
open data hosts.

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

## 4. Code repositories

- https://github.com/TongjiFinLab/THGNN — mentioned in proposal.md
- https://github.com/Wentao-Xu/HIST — mentioned in proposal.md
- https://github.com/chenditc/investment_data — mentioned in proposal.md
- https://github.com/fulifeng/Temporal_Relational_Stock_Ranking — mentioned in 02_screening/graph-placebo-test.md, proposal.md
- https://github.com/microsoft/qlib — mentioned in 02_screening/graph-placebo-test.md, proposal.md

## 5. Venues and deadlines

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (primary): 2027 TBA, expect ~early August 2027 (ICAIF 2026 deadline was 2 Aug, extended to 9 Aug 2026).
- **CIKM 2027** applied research track (early option, only if the confirmatory runs are finished): 2027 TBA, expect ~mid/late May 2027 (CIKM 2026 full papers: abstract 16 May, paper 23 May 2026, per cikm2026.diag.uniroma1.it).
- Fallback: **KDD 2028 ADS / Datasets & Benchmarks**, cycle 1 expected ~late July 2027 (TBA). KDD 2027 research (25 Jan 2027) is dropped: too early, and method novelty too low.

## 6. All papers cited in this direction

Every arXiv id and DOI that appears in this folder. Titles come from the arXiv API and OpenAlex (2026-12-13); all
were checked with `lit.py verify` in Phase 7. "Cited in" names the file(s) to open for the annotation.

| Title | First author | Year | Link | Cited in |
|---|---|---|---|---|
| Graph-Informed Deep Factor Model for Statistical Arbitrage | Zhu et al. | 2026 | [arXiv:2611.34209](https://arxiv.org/abs/2611.34209) | novelty_check |
| LENS: Reliability-Aware Stock Prediction via LLM-Extracted Priors and News-Driven Semantic Graphs | Zhou et al. | 2026 | [arXiv:2611.04217](https://arxiv.org/abs/2611.04217) | novelty_check, references, related_work |
| A Diagnostic Protocol for GNNs in Electricity Load Forecasting: Separating Parameter Sharing from Neighborhood Access | Campagne et al. | 2026 | [arXiv:2610.35074](https://arxiv.org/abs/2610.35074) | novelty_check, proposal, references, related_work, review |
| How Much Graph Is Too Much? Graph Construction and Exposure in Spatio-Temporal Forecasting | Maru et al. | 2026 | [arXiv:2610.34611](https://arxiv.org/abs/2610.34611) | novelty_check, proposal, references, related_work |
| Big Claims, Small Margins: Do Reported GraphLLM Gains Survive Simple Baselines? | Podstawski | 2026 | [arXiv:2610.28714](https://arxiv.org/abs/2610.28714) | novelty_check |
| Nyström Attention Matches Full Attention for Cross-Sectional Stock Prediction | Guo | 2026 | [arXiv:2609.08106](https://arxiv.org/abs/2609.08106) | novelty_check |
| Dependence-Informed Sparse Neural Architecture for Stock Return Prediction | Lin et al. | 2026 | [arXiv:2608.14323](https://arxiv.org/abs/2608.14323) | novelty_check |
| Extreme Value Alpha and Crash Risk: Separating Structural Tails from Lottery Tails with LLM-Extracted Disclosure Networks | Zhang et al. | 2026 | [arXiv:2608.09089](https://arxiv.org/abs/2608.09089) | novelty_check |
| STN-TGAT: Top-K Portfolio Construction via Prior-Guided Graph Attention with Learnable Soft-Threshold Sparsification | Guo et al. | 2026 | [arXiv:2607.19385](https://arxiv.org/abs/2607.19385) | novelty_check |
| LLM Latent Edge Measurement: Point-in-Time Economic Graphs for Quantitative Investing from Corporate Disclosures | Yang et al. | 2026 | [arXiv:2607.15640](https://arxiv.org/abs/2607.15640) | novelty_check, proposal, references, related_work |
| Institutional Equity Holdings Prediction Using Node Affinities of Dynamic Graphs | Izadifar et al. | 2026 | [arXiv:2607.12067](https://arxiv.org/abs/2607.12067) | novelty_check, references |
| Supply Chain Propagation of Textual Signals: LLM Embeddings and Cross-Sectional Return Predictability | Yılkı | 2026 | [arXiv:2606.29290](https://arxiv.org/abs/2606.29290) | novelty_check, references, review |
| CryptoGAT: Are Time Series Models Effective for Cryptocurrency Forecasting? | Peng et al. | 2026 | [arXiv:2606.27670](https://arxiv.org/abs/2606.27670) | novelty_check |
| GraphNetz: Statistical Benchmarking of Graph Neural Networks with Paired Tests and Rank Aggregation | Costa et al. | 2026 | [arXiv:2605.09099](https://arxiv.org/abs/2605.09099) | novelty_check, references, related_work |
| ACT: Anti-Crosstalk Learning for Cross-Sectional Stock Ranking via Temporal Disentanglement and Structural Purification | Li et al. | 2026 | [arXiv:2604.20204](https://arxiv.org/abs/2604.20204) | novelty_check, references, related_work |
| Cross-Stock Predictability via LLM-Augmented Semantic Networks | Huang et al. | 2026 | [arXiv:2604.19476](https://arxiv.org/abs/2604.19476) | novelty_check, proposal, references, related_work |
| Relational Probing: LM-to-Graph Adaptation for Financial Prediction | Niu et al. | 2026 | [arXiv:2604.10212](https://arxiv.org/abs/2604.10212) | novelty_check, references, related_work, review |
| Stock Market Prediction Using Node Transformer Architecture Integrated with BERT Sentiment Analysis | Ridhawi et al. | 2026 | [arXiv:2603.05917](https://arxiv.org/abs/2603.05917) | novelty_check, references |
| Detecting Information Channels in Congressional Trading via Temporal Graph Learning | Roodman et al. | 2026 | [arXiv:2602.05514](https://arxiv.org/abs/2602.05514) | novelty_check, references, review |
| GAPNet: Plug-in Jointly Learning Task-Specific Graph for Dynamic Stock Relation | Niu et al. | 2026 | [arXiv:2602.00888](https://arxiv.org/abs/2602.00888) | novelty_check, proposal, references, related_work, review |
| Is There a Best Hypergraph Neural Network? A Significance-Aware Recomputation and Statistical Audit of DHG-Bench | Tynchenko et al. | 2026 | [doi:10.3390/make8080224](https://doi.org/10.3390/make8080224) — Machine Learning and Knowledge Extraction | novelty_check |
| A New Chinese A-Share Market Benchmark for Data-Driven Investment Management: MASTER-EXT25 and the CoSTER Stock-Ranking Model | Liu et al. | 2026 | [doi:10.3390/computation14120309](https://doi.org/10.3390/computation14120309) — Computation | novelty_check, references, related_work |
| Financial Security Knowledge Modeling versus Tabular Learning for Credit Card Fraud Detection: An Empirical Study of Graph Neural Networks in Financial Information Systems | Shannaq | 2026 | [doi:10.18421/tem154-96](https://doi.org/10.18421/tem154-96) — TEM Journal | novelty_check |
| Topology as a First-Class Object: Supervised Heterogeneous Attention for Robust Stock Ranking under Regime Shift | Wang et al. | 2026 | [doi:10.1145/3799682.3841094](https://doi.org/10.1145/3799682.3841094) — ACM International Conference on Information and Knowledge Management (CIKM) | novelty_check, references, related_work |
| LENS: Reliability-Aware Stock Prediction via LLM-Extracted Priors and News-Driven Semantic Graphs | Zhou et al. | 2026 | [doi:10.1145/3799682.3840912](https://doi.org/10.1145/3799682.3840912) — ACM International Conference on Information and Knowledge Management (CIKM) | novelty_check, references, related_work |
| FinMamba: Market-Aware Graph Enhanced Multi-Level Mamba for Stock Movement Prediction | Hu et al. | 2026 | [doi:10.1145/3799682.3840638](https://doi.org/10.1145/3799682.3840638) — ACM International Conference on Information and Knowledge Management (CIKM) | novelty_check, references, related_work |
| AEQUITAS: A Toolkit for Stock Market Prediction and Portfolio Evaluation | Pederzoli et al. | 2026 | [doi:10.1145/3799682.3840240](https://doi.org/10.1145/3799682.3840240) — ACM International Conference on Information and Knowledge Management (CIKM) | novelty_check, references, related_work |
| Classical baselines match spatio-temporal graph neural networks for groundwater quality index prediction under matched tuning budgets | Shehab | 2026 | [doi:10.1038/s41598-026-81682-9](https://doi.org/10.1038/s41598-026-81682-9) — Scientific Reports | novelty_check, review |
| Revisiting Graph Learning Benchmarks: When is the Graph Actually Necessary? | Katsman et al. | 2026 | [doi:10.1007/s11063-026-11833-6](https://doi.org/10.1007/s11063-026-11833-6) — Neural Processing Letters | novelty_check |
| Structure Over Signal: A Globalized Approach to Multi-relational GNNs for Stock Prediction | Li et al. | 2025 | [arXiv:2510.10775](https://arxiv.org/abs/2510.10775) | novelty_check, references, related_work |
| Stock Prediction via a Dual Relation Fusion Network incorporating Static and Dynamic Relations | Chen et al. | 2025 | [arXiv:2510.10695](https://arxiv.org/abs/2510.10695) | novelty_check, review |
| NGAT: A Node-level Graph Attention Network for Long-term Stock Prediction | Niu et al. | 2025 | [arXiv:2507.02018](https://arxiv.org/abs/2507.02018) | novelty_check, references, related_work |
| Predictive AI with External Knowledge Infusion: Datasets and Benchmarks for Stock Markets | Dukkipati et al. | 2025 | [arXiv:2504.20058](https://arxiv.org/abs/2504.20058) | novelty_check, review |
| NGAT: A Node-Level Graph Attention Network for Long-Term Stock Prediction | Niu et al. | 2025 | [doi:10.1007/978-3-032-04555-3_17](https://doi.org/10.1007/978-3-032-04555-3_17) — Lecture notes in computer science | novelty_check, references, related_work |
| Evaluating Financial Relational Graphs: Interpretation Before Prediction | Niu et al. | 2024 | [arXiv:2410.07216](https://arxiv.org/abs/2410.07216) | novelty_check, references, related_work, review |
| StockMixer: A Simple Yet Strong MLP-Based Architecture for Stock Price Forecasting | Fan et al. | 2024 | [doi:10.1609/aaai.v38i8.28681](https://doi.org/10.1609/aaai.v38i8.28681) — Proceedings of the AAAI Conference on Artificial Intelligence | novelty_check, references, related_work |
| MDGNN: Multi-Relational Dynamic Graph Neural Network for Comprehensive and Dynamic Stock Investment Prediction | Qian et al. | 2024 | [doi:10.1609/aaai.v38i13.29381](https://doi.org/10.1609/aaai.v38i13.29381) — Proceedings of the AAAI Conference on Artificial Intelligence | novelty_check, references, related_work |
| MASTER: Market-Guided Stock Transformer for Stock Price Forecasting | Li et al. | 2024 | [doi:10.1609/aaai.v38i1.27767](https://doi.org/10.1609/aaai.v38i1.27767) — Proceedings of the AAAI Conference on Artificial Intelligence | novelty_check, references, related_work |
| Evaluating Financial Relational Graphs: Interpretation Before Prediction | Niu et al. | 2024 | [doi:10.1145/3677052.3698644](https://doi.org/10.1145/3677052.3698644) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references, related_work |
| Graph Neural Networks Use Graphs When They Shouldn't | Bechler-Speicher et al. | 2023 | [arXiv:2309.04332](https://arxiv.org/abs/2309.04332) | novelty_check, references, related_work, review |
| Spatial-Temporal Identity: A Simple yet Effective Baseline for Multivariate Time Series Forecasting | Shao et al. | 2022 | [arXiv:2208.05233](https://arxiv.org/abs/2208.05233) | novelty_check, references, related_work |
| Sparse Graph Learning from Spatiotemporal Time Series | Cini et al. | 2022 | [arXiv:2205.13492](https://arxiv.org/abs/2205.13492) | novelty_check, references, related_work |
| Temporal and Heterogeneous Graph Neural Network for Financial Time Series Prediction | Xiang et al. | 2022 | [doi:10.1145/3511808.3557089](https://doi.org/10.1145/3511808.3557089) — ACM International Conference on Information and Knowledge Management (CIKM) | novelty_check, references, related_work |
| HIST: A Graph-based Framework for Stock Trend Forecasting via Mining Concept-Oriented Shared Information | Xu et al. | 2021 | [arXiv:2110.13716](https://arxiv.org/abs/2110.13716) | novelty_check, references, related_work |
| Stock Selection via Spatiotemporal Hypergraph Attention Network: A Learning to Rank Approach | Sawhney et al. | 2021 | [doi:10.1609/aaai.v35i1.16127](https://doi.org/10.1609/aaai.v35i1.16127) — Proceedings of the AAAI Conference on Artificial Intelligence | novelty_check, references, related_work |
| Qlib: An AI-oriented Quantitative Investment Platform | Yang et al. | 2020 | [arXiv:2009.11189](https://arxiv.org/abs/2009.11189) | novelty_check, references, related_work |
| Deep Attentive Learning for Stock Movement Prediction From Social Media Text and Company Correlations | Sawhney et al. | 2020 | [doi:10.18653/v1/2020.emnlp-main.676](https://doi.org/10.18653/v1/2020.emnlp-main.676) — Conference on Empirical Methods in Natural Language Processing (EMNLP) | novelty_check, references, related_work |
| A Fair Comparison of Graph Neural Networks for Graph Classification | Errica et al. | 2019 | [arXiv:1912.09893](https://arxiv.org/abs/1912.09893) | novelty_check, references, related_work |
| HATS: A Hierarchical Graph Attention Network for Stock Movement Prediction | Kim et al. | 2019 | [arXiv:1908.07999](https://arxiv.org/abs/1908.07999) | novelty_check, references, related_work |
| Temporal Relational Ranking for Stock Prediction | Feng et al. | 2019 | [doi:10.1145/3309547](https://doi.org/10.1145/3309547) — ACM Transactions on Information Systems | novelty_check, references, related_work |
| Pitfalls of Graph Neural Network Evaluation | Shchur et al. | 2018 | [arXiv:1811.05868](https://arxiv.org/abs/1811.05868) | novelty_check, references, related_work |
| Temporal Relational Ranking for Stock Prediction | Feng et al. | 2018 | [arXiv:1809.09441](https://arxiv.org/abs/1809.09441) | novelty_check, references, related_work |
| Incorporating Corporation Relationship via Graph Convolutional Neural Networks for Stock Price Prediction | Chen et al. | 2018 | [doi:10.1145/3269206.3269269](https://doi.org/10.1145/3269206.3269269) — ACM International Conference on Information and Knowledge Management (CIKM) | novelty_check, references, related_work |
| Configuring Random Graph Models with Fixed Degree Sequences | Fosdick et al. | 2016 | [arXiv:1608.00607](https://arxiv.org/abs/1608.00607) | novelty_check, references, related_work |
| Text-Based Network Industries and Endogenous Product Differentiation | Hoberg et al. | 2016 | [doi:10.1086/688176](https://doi.org/10.1086/688176) — Journal of Political Economy | novelty_check, references, related_work |
| … and the Cross-Section of Expected Returns | Harvey et al. | 2015 | [doi:10.1093/rfs/hhv059](https://doi.org/10.1093/rfs/hhv059) — Review of Financial Studies | novelty_check, references, related_work |
| The Model Confidence Set | Hansen et al. | 2011 | [doi:10.3982/ecta5771](https://doi.org/10.3982/ecta5771) — Econometrica | novelty_check, references, related_work |
| Permutation P-values Should Never Be Zero: Calculating Exact P-values When Permutations Are Randomly Drawn | Phipson et al. | 2010 | [doi:10.2202/1544-6115.1585](https://doi.org/10.2202/1544-6115.1585) — Statistical Applications in Genetics and Molecular Biology | novelty_check, references, related_work |
| Economic Links and Predictable Returns | Cohen et al. | 2008 | [doi:10.1111/j.1540-6261.2008.01379.x](https://doi.org/10.1111/j.1540-6261.2008.01379.x) — The Journal of Finance | novelty_check, references, related_work |
| A Test for Superior Predictive Ability | Hansen | 2005 | [doi:10.1198/073500105000000063](https://doi.org/10.1198/073500105000000063) — Journal of Business and Economic Statistics | novelty_check, references, related_work |
| A Reality Check for Data Snooping | White | 2000 | [doi:10.1111/1468-0262.00152](https://doi.org/10.1111/1468-0262.00152) — Econometrica | novelty_check, references, related_work |
| Comparing Predictive Accuracy | Diebold et al. | 1995 | [doi:10.1080/07350015.1995.10524599](https://doi.org/10.1080/07350015.1995.10524599) — Journal of Business and Economic Statistics | novelty_check, references, related_work |
| Generalized Monte Carlo Significance Tests | Besag et al. | 1989 | [doi:10.1093/biomet/76.4.633](https://doi.org/10.1093/biomet/76.4.633) — Biometrika | novelty_check, references, related_work |
| *(title not resolved by OpenAlex — see the citing file)* | | | [doi:10.1007/978-3-032-04555-3\_17](https://doi.org/10.1007/978-3-032-04555-3\_17) | references |

## 7. More papers found while screening this idea

Papers that appear in the screening notes for this idea ([graph-placebo-test](../../02_screening/graph-placebo-test.md)) but not in the final folder. They include the
papers that killed earlier versions of the idea, and adjacent work. Use them for related-work sections and for
avoiding ideas that are already taken.

| Title | First author | Year | Link | Screening note |
|---|---|---|---|---|
| *(none beyond section 6)* | | | | |

## 8. Wider context

- Area landscapes (state of the art 2023–26, open problems quoted from papers, weaknesses, public data, gaps): [industry_firm](../../00_landscape/industry_firm.md), [stats_methods](../../00_landscape/stats_methods.md), [asset_pricing](../../00_landscape/asset_pricing.md).
- Ideas near this one that were killed, with the killing papers: [02_screening/rejected.md](../../02_screening/rejected.md).
- How the whole search was run: [METHOD.md](../../METHOD.md); ranking: [03_selection/scores.md](../../03_selection/scores.md).

## 9. Tools for keeping the literature current

From the repo root: `python3 -I research_directions/tools/lit.py <cmd>` (no arguments prints help). It needs network
access to export.arxiv.org, api.openalex.org and api.crossref.org.
- `arxiv '<query>' sort=submittedDate max=20` for new arXiv papers on the core terms.
- `cites <arXiv id or DOI> n=25` for new papers citing the closest prior work (section 2); run monthly.
- `verify <id> ...` before adding any citation.
- The exact queries used so far are in the search-log tables of [novelty_check.md](novelty_check.md); re-run them in
  the month before submission.

## 10. Open checks before starting

Stooq data licence; that the 4 target models' code and relation data are still downloadable.

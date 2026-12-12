# seed-mcs-reevaluation — Novelty screening

**Idea:** Re-test about 10 published KDD/CIKM (and Qlib-zoo) stock-prediction models with seed accounting, model confidence sets (MCS) and e-value comparisons, and measure how many published model orderings survive. Clarification: the unit of analysis is the *published ordering* ("model A beats B"), and the test must account for seed variance, hyperparameter-search multiplicity and the serial dependence of daily IC / return series.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `all:"stock prediction" AND (all:reproducibility OR all:reproducible OR all:"random seeds")` | 4 | 0 |
| 2 | arXiv API | `(all:"stock movement prediction" OR all:"stock trend prediction" OR all:"stock return prediction") AND (all:"statistical significance" OR all:"model confidence set" OR all:"multiple testing" OR all:benchmark)` | 21 | 1 (QuantCrew 2612.08834, agentic replication, tangential) |
| 3 | OpenAlex (from 2023-01-01) | reproducibility deep learning stock prediction random seeds benchmark re-evaluation | 4956 | 2 (LOBCAST benchmark 10.1007/s10462-024-10715-4; FinBench KDD 2026 10.1145/3770855.3817595) |
| 4 | OpenAlex (from 2022-01-01) | are we really making progress stock movement prediction | 7257 | 0 |
| 5 | arXiv API (sort=submittedDate) | `(all:stock OR all:"asset return") AND (all:"model confidence set" OR all:"superior predictive ability") AND (deep learning / neural network / ML)` | 3 | 0 |
| 6 | arXiv API (sort=submittedDate) | `(all:stock OR all:quantitative OR all:alpha) AND all:benchmark AND (all:seed OR all:seeds OR all:variance OR all:"statistically significant")` | 434 (top 20 read) | 1 (2611.19530 LLM agents benchmark, tangential) |
| 7 | OpenAlex (from 2025-06-01) | reassessing deep learning stock prediction models statistical significance replication | 361 | 0 |
| 8 | Semantic Scholar | reproducibility study stock prediction deep learning models fail to replicate | HTTP 429 (failed) | n/a |
| 9 | arXiv API | `(all:"e-value" OR all:"anytime-valid") AND (all:"forecast comparison" OR all:"model comparison" OR all:"predictive accuracy")` | 3 | 0 (no finance) |
| 10 | WebSearch (Google-style) | stock prediction deep learning re-evaluation random seeds statistical significance "model confidence set" KDD CIKM benchmark reproducibility | 10 | 3 (LOBCAST 2308.01915; 918-experiment comparison 2603.16886; SPY benchmark 2608.26106) |
| 11 | WebSearch-OpenReview | site:openreview.net stock prediction reproducibility random seeds statistically significant revisiting evaluation | 10 | 1 (2505.07078, KDD 2026 D&B, LLM strategies) |
| 12 | arXiv API (sort=submittedDate) | `(all:qlib OR all:CSI300) AND (all:rethinking OR all:revisiting OR all:"fair comparison" OR all:reproduc* OR all:"re-evaluation")` | 9 | 0 |
| 13 | OpenAlex (from 2025-06-01) | fair comparison stock forecasting models seed variance hyperparameter tuning multiple comparisons Diebold-Mariano model confidence set | 48 | 0 |
| 14 | arXiv API (sharper version) | `(all:"post-publication" OR all:"after publication") AND (deep learning / ML) AND (stock OR return)` | 2 | 1 (2605.23905, post-publication decay of anomaly signals, not of DL models) |
| 15 | OpenAlex (from 2024-01-01, sharper version) | post-publication performance of machine learning stock prediction models published at conferences | 8941 (top 12) | 0 |

## Citation traversal
- **QuantBench (2504.18600)** — backward refs: Qlib, FinRL-Meta, GLUE (benchmark design); nothing on statistical model comparison. Forward cites (9): Quant-Arena, FactorBench, AlphaEval (KDD 2026), "Can LLM-based investing strategies outperform…" (KDD 2026), DeltaLag (ICAIF 2025), DeepFund. None re-tests published stock-prediction orderings with MCS/e-values.
- **LOBCAST (2308.01915 / Artificial Intelligence Review 2024)** — backward refs: reproducibility-in-AI reports, LOB robustness papers; forward cites (62, newest 15 read): several ICAIF 2026 LOB papers ("When does a crypto LOB model look predictive?", "Train often, deploy selectively"), a systematic LOB hyperparameter analysis; none applies MCS/e-values to cross-sectional KDD/CIKM models.
- **2603.16886 (918-experiment controlled comparison)** — forward cites (3) include *Simpler Is Sometimes Better: A Statistical Baseline Beats Neural Models and the Case for Shared-Condition Evaluation* (ICAIF 2026, 10.1145/3858063.3858830). This is the closest new find: a 10-paper audit (9/10 without seeding) plus a 5-seed shared-condition harness (HARBOR) over 10 generic models. It has no MCS/e-values and does not re-test the KDD/CIKM stock-specific models.

## Closest prior work
1. [QuantBench: Benchmarking AI Methods for Quantitative Investment](https://arxiv.org/abs/2504.18600) (arXiv preprint, 2025) — full-pipeline benchmark; 40-seed MLP-Mixer runs show large seed variance and recommend ensembling. — Shows the problem but does no formal test of which published models are distinguishable (no MCS, no e-values, no ordering-survival count).
2. [LOB-Based Deep Learning Models for Stock Price Trend Prediction: A Benchmark Study (LOBCAST)](https://doi.org/10.1007/s10462-024-10715-4) (Artificial Intelligence Review, 2024) — re-implements 15 LOB models and finds that reported performance does not generalise. — Limited to LOB mid-price models; no seed-aware MCS/e-value comparison and no cross-sectional KDD/CIKM models.
3. [A Controlled Comparison of Deep Learning Architectures for Multi-Horizon Financial Forecasting: Evidence from 918 Experiments](https://arxiv.org/abs/2603.16886) (arXiv preprint, 2026) — generic architectures (recurrent, transformer, MLP, conv) with seeds, Friedman/Nemenyi tests and variance decomposition. — Generic architectures, not the published stock-specific models; uses rank tests, not MCS / anytime-valid comparisons.
4. [Centering Drives Normalization Gains: Price-Offset Nuisances in Cross-Sectional Return Prediction](https://arxiv.org/abs/2609.07122) (arXiv preprint, 2026) — CSI300 with matched seeds, block bootstrap, Holm and TOST; shows that preprocessing drives the gains. — Studies one nuisance (normalisation) on generic encoders; does not audit published orderings.
5. [Simpler Is Sometimes Better: A Statistical Baseline Beats Neural Models and the Case for Shared-Condition Evaluation](https://doi.org/10.1145/3858063.3858830) (ICAIF, 2026) — audits 10 recent works (9/10 report no seeding) and runs 10 models (Holt's LES, xLSTM, Mamba, Jamba, GRU, MLP, …) under shared conditions with 5 seeds and 1,440 configurations; shows that a seed alone flips an MLP from worst to second-best. Abstract read via OpenAlex. — **Closest paper.** It uses generic architectures and descriptive seed spreads, not the published KDD/CIKM stock models, and has no MCS/e-value inference or ordering-survival count.
Also relevant (method): [Sequential model confidence sets](https://arxiv.org/abs/2404.18678) (arXiv preprint, 2024), not yet used in this setting.

## Delta statement
No paper takes the specific KDD/CIKM/Qlib stock-prediction models, re-runs them under shared conditions with seed × hyperparameter-search accounting, and uses (sequential) model confidence sets / e-values on dependent daily IC or return series to count how many *published pairwise orderings* survive.

## Verdict: INCREMENTAL
The "are we really making progress" genre is now crowded in finance in 2026: LOBCAST for LOB, 2603.16886 and 2609.07122 for generic architectures with seeds and multiple-testing control, QuantBench for seed variance, and the ICAIF 2026 shared-condition paper (10-paper seeding audit, seed-flip demonstration). The unique part (MCS/e-values on the named KDD/CIKM zoo, with an ordering-survival rate) is real but medium novelty, and a reviewer can say "another re-evaluation". **Sharper version (could become NOVEL):** a *post-publication survival audit*: score each published model only on data after its release date (a true holdout no author could tune on), with a sequential MCS / e-process leaderboard that updates daily, and a seed × HPO × period variance decomposition explaining why orderings flip. Extra queries 14–15 found this done only for anomaly signals (2605.23905), not for deep models.

## Feasibility
- **Data:** Qlib public CN data (CSI300/CSI800) via [microsoft/qlib](https://github.com/microsoft/qlib) ([benchmarks folder](https://github.com/microsoft/qlib/blob/main/examples/benchmarks) with configs for the model zoo; existence confirmed via search, the repo itself was not reachable from the sandbox). Second market: US daily prices from public sources (e.g. Stooq) or a crypto cross-section [links not checked]. No [WRDS] needed (CRSP would make the US leg cleaner: optional [WRDS]).
- **Compute:** about 10 models × 10 seeds × 2–3 HPO budgets × 2 markets; each run takes minutes to hours on one consumer GPU, so about 2–4 GPU-weeks in total. Feasible.
- **Effort:** about 4–5 person-months (porting models, which is the main risk because several KDD/CIKM repos are broken; statistics are light).
- **Skills gap:** MCS / e-process theory (Arnold et al., Choe & Ramdas) is new to the researcher but can be learnt; Qlib engineering.
- **Feasibility score: 4/5.**

## Venue fit
KDD (Datasets & Benchmarks track, or Applied Data Science), CIKM (resource/reproducibility track), NeurIPS D&B; ICAIF as fallback. The post-publication sharper version fits KDD ADS or ICAIF best.

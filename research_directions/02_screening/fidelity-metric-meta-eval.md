# fidelity-metric-meta-eval — Novelty screening

**Idea:** Meta-evaluate fidelity metrics for synthetic market data (stylized facts, MMD, signature distances) by how well they predict downstream decision error. (Gap GM-B8, which is G-GS-1 in `00_landscape/generative_simulation.md`.)
*Clarification:* the design is in the style of FID and BLEU critiques. Many generators and checkpoints are scored by about 20 fidelity metrics. Each metric is then correlated with decision regret on portfolio, VaR, hedging or strategy tasks evaluated on held-out real data.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(synthetic OR generative) AND "time series" AND ("evaluation metrics" OR "fidelity metrics" OR "stylized facts") AND (downstream OR utility OR correlat*)` | 26 | 2410.18897, 2411.02947 (generators that report metrics, no meta-evaluation) |
| 2 | arXiv API (sort=submittedDate) | `("stylized facts" OR signature OR MMD) AND ("synthetic financial" OR "market generator" OR "financial time series generation") AND (evaluation OR benchmark)` | 5 | 2605.27113, 2512.21791 (multi-criteria, no metric-validity analysis) |
| 3 | OpenAlex (from 2024) | `which metrics predict downstream utility synthetic time series generative evaluation meta-evaluation` | 4892 | "Beyond Aggregate Fidelity" (DSBDT 2026, generic time series); YOLO metric-validity study (vision analogue) |
| 4 | OpenAlex (from 2025-06-01) | `synthetic financial data realism diagnostic downstream portfolio risk evaluation generator ranking` | 73 | **2608.20842 (realism does not predict hedging performance)** |
| 5 | arXiv API (sort=submittedDate) | `(synthetic data OR generative) AND (metric*) AND ("rank correlation" OR "meta-evaluation" OR "metric validity" OR "do not correlate" OR agreement) AND ("time series" OR tabular)` | 8 | OmniSynth 2611.11888 (meta-evaluation for health data, not markets) |
| 6 | WebSearch-ACM | `site:dl.acm.org synthetic financial time series generator evaluation metrics downstream utility ICAIF 2025 2026 realism` | 10 | 2601.12990, 2512.21791, Fiaingen 2510.01169 |
| 7 | arXiv API (sort=submittedDate) | `"time series generation" AND (benchmark OR evaluation) AND metrics AND (consistency OR reliability OR disagree OR inconsistent OR "correlation between")` | 11 | 0 |
| 8 | arXiv API (sort=submittedDate) | `("deep hedging" OR portfolio OR "value at risk" OR VaR) AND (synthetic OR "scenario generator" OR "market generator") AND (realism OR fidelity) AND ("does not" OR predict OR "task-aware" OR decision)` | 8 | **2608.20842**; 2610.24544 (TimeGAN scenarios for Rachev portfolio) |
| 9 | WebSearch-OpenReview | `site:openreview.net evaluation metrics time series generation do metrics agree downstream performance benchmark meta-evaluation` | 10 | TSGBench 2309.03755 (generic, no validity analysis); MarathonTS 2611.18190 |
| 10 | arXiv API | `("synthetic time series" OR "time series generation" OR "financial time series") AND (corruption OR perturbation OR "controlled degradation" OR sensitivity) AND metric* AND evaluation` | 12 | 0 (for the sharper version) |
| 11 | OpenAlex (from 2025-06-01) | `decision-aware evaluation synthetic market data portfolio VaR regret metric correlation generators` | 13 | 0 (for the sharper version) |

## Citation traversal
- **Hashimoto et al. 2608.20842** (closest)
  - *Forward cites:* 0 so far.
  - *Backward refs (22):* "Get Real" realism metrics for LOB simulations (ICAIF 2020), CoFinDiff (IJCAI 2025), SigFormer, deep generators for commodity hedging. Nothing closer.
- **Beyond Visual Realism 2601.12990**
  - *Backward refs:* Quant GANs; "Deep Generative Modeling for Financial Time Series with Application in VaR: A Comparative Review" (2401.10370), which compares generators on VaR but does not test whether the metrics are valid.
  - *Forward cites (6):* **"When Synthetic Markets Look Real but Aren't: Cross-asset tail dependence as a realism diagnostic for financial data generators" (ICAIF 2026)**, which proposes one new diagnostic rather than a meta-evaluation. Nothing else closer.
- **Found while screening `sbi-misspecified-abm`:** [LOB-ID: Evaluating Synthetic Market Data by Inception Distances](https://arxiv.org/abs/2608.13082) (arXiv preprint, 2026; Bacalum et al.) proposes an FID-style metric for LOB data.
  - This is a further sign that new metrics keep appearing, which strengthens the case for a meta-evaluation.
  - Any meta-evaluation should include LOB-ID if it covers LOB data.

## Closest prior work
- [Rethinking Synthetic Scenario Realism: Compatibility, Not Fidelity, Drives Hedging Performance](https://arxiv.org/abs/2608.20842) (arXiv preprint, 2026; Hashimoto, Hirano, Ozaki, Imajo)
  - *What it does:* defines a decision-centric "compatibility gap" and bounds hedging regret with it. Using 4 generators (GBM, Merton jump, …) calibrated to Nikkei 225 and 8 realism distances (KS, kurtosis, Hill index, …), it shows that "statistical realism does not consistently predict hedging performance."
  - *Difference:* one task (deep hedging), 4 parametric-style generators and 8 simple metrics. It does not meta-evaluate MMD, signature or discriminative metrics across many deep generators and decision tasks.
- [When Synthetic Markets Look Real but Aren't: Cross-asset tail dependence as a realism diagnostic for financial data generators](https://doi.org/10.1145/3858063.3858873) (ICAIF 2026; Sit)
  - *What it does:* argues that standard realism checks miss cross-asset tail dependence and proposes that as a diagnostic.
  - *Difference:* it proposes one metric instead of measuring which metrics track decision error.
- [Beyond Visual Realism: Toward Reliable Financial Time Series Generation](https://arxiv.org/abs/2601.12990) (ICASSP 2026; Zhang et al.)
  - *What it does:* shows generators that reproduce stylized facts can still fail strategy backtests, and adds stylized-fact alignment to training.
  - *Difference:* a single case study, with no systematic correlation of metrics against decisions.
- [CTBench: Cryptocurrency Time Series Generation Benchmark](https://arxiv.org/abs/2508.02758) (arXiv preprint, 2025; Ang et al.)
  - *What it does:* benchmarks many time-series generators on crypto with fidelity and trading utility measures.
  - *Difference:* it reports both, but never asks which fidelity metric predicts utility.
- [Deep Generative Modeling for Financial Time Series with Application in VaR: A Comparative Review](https://arxiv.org/abs/2401.10370) (arXiv preprint, 2024; Ericson et al.)
  - *What it does:* compares historical simulation, GARCH, GANs, VAE and diffusion on VaR.
  - *Difference:* it ranks generators, not metrics.

## Delta statement
None of these papers runs a large, multi-task metric-validity study. That study would correlate a wide fidelity-metric suite (stylized facts, MMD, signature MMD, discriminative and predictive scores, tail dependence) with decision regret on held-out real data, across many generator families and controlled degradations. Each metric would then get a validity and sensitivity profile.

## Verdict: INCREMENTAL
- **Already shown:** that "realism ≠ decision usefulness" in finance has been demonstrated for deep hedging (2608.20842, Aug 2026), in a backtest case study (2601.12990), and in one new ICAIF '26 diagnostic. The headline claim is therefore no longer new.
- **Still open:** what remains is breadth and rigour, which is real but **medium** novelty.
- **Sharper version (could become NOVEL):** *"A FID-critique for finance, with these parts:*
  - *apply controlled, known degradations to strong generators (remove volatility clustering, thin tails, break cross-correlation, copy training windows);*
  - *measure each of about 20 metrics' sensitivity (does it detect the degradation?) and validity (rank correlation with decision regret on portfolio, VaR and hedging tasks) on held-out real data;*
  - *derive a small, decision-calibrated metric set with power analysis for the sample sizes typical in finance."*
- Queries 10–11 found no corruption-sensitivity study for financial or time-series generation metrics.
- **Natural combination:** this pairs with `generator-memorization`. Copying is one of the degradations, so one paper could cover both gaps.

## Feasibility
- **Data:** public daily data.
  - Kenneth French factor and industry portfolios (https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html).
  - Crypto klines (https://data.binance.vision).
  - ETFs via yfinance.
  - The links could not be checked from this sandbox (proxy block), but all are long-standing public sources.
  - No WRDS needed.
- **Code:** generators have open code (TimeGAN, Diffusion-TS, SigWGAN, Quant GAN, GARCH, block bootstrap). Signature MMD is available through `sigkernel`/`signatory`-type libraries [unverified exact package names].
- **Compute:** one GPU is fine; training about 10 generators × seeds × assets at daily frequency is cheap.
- **Effort:** about 4–5 person-months.
- **Skills gap:** rank-correlation inference with dependent samples (bootstrap over assets and periods), and familiarity with signature kernels. Both are moderate.
- **Feasibility score: 4.5/5.**

## Venue fit
- **ICAIF:** strongest fit, since it is the community that uses these metrics.
- **NeurIPS Datasets & Benchmarks or KDD Applied Data Science:** if packaged as an open evaluation toolkit with the validity results.
- **CIKM resource or full papers:** also plausible.
- **ICML main track:** unlikely without theory, for example extending the compatibility bound of 2608.20842 to IPM metrics.

# fidelity-metric-critique — Re-screening (sharpened from fidelity-metric-meta-eval)

**Sharpened idea:** A metric-critique study for synthetic financial time series, in the style of the FID critiques. It applies controlled, known degradations to several generators, including memorisation (copying training windows). It then measures how sensitive about 20 fidelity metrics are to each degradation, and how well each metric's ranking correlates with downstream decision error on portfolio, VaR and hedging tasks evaluated on held-out real data.

## Search log

All queries are new; none repeats the first screening. They target the sharpened delta: controlled degradations, memorisation, metric sensitivity, and finance decision tasks.

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (relevance) | `(memorization OR memorisation OR copying OR "training data copying") AND ("synthetic financial" OR "financial time series" OR "market generator" OR "time series generation")` | 4 | 0 (2606.05138 is a generator only) |
| 2 | arXiv API (sort=submittedDate) | `("evaluation metrics" OR "fidelity metrics" OR "realism metrics") AND ("time series" OR financial) AND (sensitivity OR degradation OR perturbation OR corruption OR "sanity check")` | 37 | 0 |
| 3 | OpenAlex (from 2024-01-01) | `evaluating evaluation metrics for synthetic time series generation controlled perturbations sensitivity memorization` | 1858 | 0 directly; medical-image "Metrics that matter" 2505.07175 is an analogue in another domain |
| 4 | OpenAlex (from 2025-06-01) | `synthetic financial data generators memorization training windows copying privacy evaluation metrics` | 168 | 0 (all tabular/LLM memorisation) |
| 5 | WebSearch (site:openreview.net) | `time series generation evaluation metrics flaws memorization sensitivity discriminative score context-FID critique` | 10 | GenTS 2605.17804 (flags DS/PS robustness as an open problem); Stein et al. 2306.04675 (vision FID critique); TSGBench 2309.03755 |
| 6 | arXiv API (relevance) | `("time series" OR "time-series") AND generative AND ("evaluation metrics" OR "Context-FID" OR "discriminative score") AND (flaw* OR unreliable OR pitfall* OR rethinking OR memoriz*)` | 3 | 0 |
| 7 | arXiv API (sort=submittedDate) | `memorization AND ("time series" OR "time-series") AND (diffusion OR generative OR synthetic)` | 23 | 0 for generation; 2603.24213 (membership inference on imputation models) is tangential |
| 8 | WebSearch (general) | `evaluating market generators which metrics detect failures signature MMD stylized facts power two-sample test synthetic financial time series ICAIF` | 10 | 0 new (2006.14498 and 2601.12990 were already known) |
| 9 | OpenAlex (from 2025-06-01) | `metric validity synthetic financial scenarios value-at-risk backtest portfolio downstream rank correlation fidelity measures generative models` | 24 | npj AI 2026 survey of financial time-series generation evaluation; LOB-Bench (ICML 2025). Neither is a metric-validity study |
| 10 | arXiv API (sort=submittedDate) | `("stylized facts" OR "volatility clustering" OR "heavy tails") AND (synthetic OR generator OR generative) AND (metric OR metrics OR evaluation) AND ("value at risk" OR portfolio OR hedging OR downstream)` | 22 | 0 direct; Cetingoz & Lehalle 2501.03993 (synthetic data for portfolios) is tangential |

Sources used: arXiv API, OpenAlex, and WebSearch (OpenReview-restricted and general). Queries 2, 4, 7, 9 and 10 are restricted to recent work. Semantic Scholar was not used. The WebSearch budget ran out during the second idea, so no SSRN-restricted query was run for this idea.

## Citation traversal

- **TSGBench 2309.03755, forward citations (filtered from the 100 most recent).** This traversal produced the decisive find.
  - **STEB 2505.21160** is a benchmark that ranks synthetic time-series evaluation measures by reliability under controlled, graded transformations.
  - Also found: "Assessing the robustness of evaluation metrics for synthetic ECG signal quality" (Comput. Biol. Med. 2026), the same design applied to another domain.
  - Also found: GenTS 2605.17804, MarathonTS 2611.18190, ConTSG-Bench (ICML 2026), and FinStressTS (KDD 2026, a forecasting benchmark rather than a generation benchmark).
  - TSGBench itself has a small §6.3 "Robustness Test for Evaluation Measures" on sine data.
- **STEB 2505.21160, backward references (47).**
  - Found: Meehan et al. "A Non-Parametric Test to Detect Data-Copying" (AISTATS 2020); α-precision/β-recall/authenticity (ICML 2022); Naeem et al. density and coverage; the Stenger et al. survey (J. Big Data 2024); Sig-MMD and PCF-GAN.
  - The only finance reference is Deep Hedging (SSRN). No decision-task references.
- **STEB, forward citations:** 1 (HyperNSDE, clinical). Nobody has yet applied STEB to finance.
- **Hashimoto et al. 2608.20842, forward citations:** still 0 (rechecked December 2026). Its backward references were traversed in the first screening.

## Closest prior work

1. [STEB: In Search of the Best Evaluation Approach for Synthetic Time Series](https://arxiv.org/abs/2505.21160) (Stenger, Leppich, Bauer, Kounev; arXiv preprint 2025).
   - *What it does:* uses 13 graded transformations on 10 datasets to compute reliability and consistency indicators for 41 measures (incl. Sig-MMD, Context-FID, discriminative and predictive score, α-precision, C_T).
     - The transformations include Gaussian noise, mode collapse and dropping, moving average and misalignment.
     - Two of them, "segment leaking" and "reverse substitution", leak real training series into the synthetic set, which is exactly the memorisation/copy degradation.
     - The datasets include Exchange rate and Google stock.
   - *How the sharpened idea differs:*
     - STEB's degradations are generic signal transformations rather than finance stylized-fact knockouts (removing volatility clustering, thinning tails, breaking the leverage effect or cross-asset dependence), and it applies them to real data, not to trained generators.
     - It has **no link to downstream decision error**. "Reliability" in STEB means only that the score worsens monotonically as the transformation grows.
2. [Rethinking Synthetic Scenario Realism: Compatibility, Not Fidelity, Drives Hedging Performance](https://arxiv.org/abs/2608.20842) (Hashimoto, Hirano, Ozaki, Imajo; arXiv preprint 2026).
   - *What it does:* shows that 8 realism distances do not consistently predict deep-hedging performance across 4 generators calibrated to the Nikkei 225, and proposes a decision-centric "compatibility gap".
   - *How it differs:* one task, simple metrics, no controlled degradations and no memorisation. The sharpened idea extends this to about 20 metrics and 3 tasks.
3. [Exposing flaws of generative model evaluation metrics and their unfair treatment of diffusion models](https://arxiv.org/abs/2306.04675) (Stein et al.; NeurIPS 2023).
   - *What it does:* the vision template. It tests metrics against human judgement and includes memorisation detection.
   - *How it differs:* it covers images only. The sharpened idea replaces human judgement with financial decision error as the ground truth.
4. [TSGBench: Time Series Generation Benchmark](https://arxiv.org/abs/2309.03755) (Ang, Huang, Bao, Tung, Huang; VLDB 2024).
   - *What it does:* benchmarks 10 generators with 12 measures and adds a small noise-robustness test of the measures on sine data.
   - *How it differs:* generic time series. It benchmarks generators, not metric validity against decisions.
5. [When Synthetic Markets Look Real but Aren't: Cross-asset tail dependence as a realism diagnostic for financial data generators](https://doi.org/10.1145/3858063.3858873) (Sit; ICAIF 2026).
   - *What it does:* proposes one new finance diagnostic that standard checks miss.
   - *How it differs:* it adds a metric rather than validating a suite. Its diagnostic would be one of the metrics under test.

Also relevant:
- [Assessing the robustness of evaluation metrics for synthetic ECG signal quality](https://doi.org/10.1016/j.compbiomed.2026.111824) (Russo et al.; Computers in Biology and Medicine 2026). This shows that "STEB for domain X" papers are being published.
- [Financial time-series generation: a systematic survey of taxonomy, evaluation, datasets, and open challenges](https://doi.org/10.1038/s44387-026-00166-3) (Zhang et al.; npj Artificial Intelligence 2026).
- [A Non-Parametric Test to Detect Data-Copying in Generative Models](https://arxiv.org/abs/2004.05675) (Meehan, Chaudhuri, Dasgupta; AISTATS 2020). This would serve as the memorisation metric.

## Delta statement

STEB already shows how to rank time-series metrics by sensitivity to controlled degradations, including leakage of training series. Hashimoto et al. already show that realism does not predict hedging. What is missing is a **finance-specific degradation suite** (stylized-fact knockouts plus window copying, applied to trained generators) that is **validated against decision error on several tasks** (portfolio, VaR backtest, hedging) on held-out real data. The study would report which metrics are both sensitive and decision-valid, with power at finance-scale sample sizes.

## Verdict: INCREMENTAL (novelty: medium)

- **Sensitivity half:** controlled degradations with copy/leakage, about 40 measures, and finance datasets included is essentially done for generic time series by STEB (2025).
- **Validity half:** "realism does not predict decision quality" is done for hedging by Hashimoto et al. (2026).
- **What remains:** combining the two with finance-specific degradations and three decision tasks is real and useful. A reviewer would still read it as "STEB for finance plus Hashimoto across more tasks", so it is a solid ICAIF paper but not a NOVEL contribution.
- **What could lift it:**
  - a headline dissociation result: metrics that are highly *sensitive* (STEB-reliable) are *not* decision-valid, or memorisation inflates the decision metrics while fidelity metrics reward it;
  - a small, decision-calibrated recommended metric set with power analysis.
- The paper must cite STEB and position against it explicitly.

## Feasibility

- **Data:** all public daily data, no WRDS needed.
  - Kenneth French factor and industry portfolios (https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html).
  - Binance klines (https://data.binance.vision).
  - ETF and index prices via yfinance.
  - Both hosts were blocked by this sandbox's proxy, so I could not open them. They are long-standing public sources.
- **Code:** STEB's measure implementations could be reused. Its code URL was not checked; flagged [unverified]. Open generators: TimeGAN, Diffusion-TS, SigWGAN/Quant GAN, GARCH and block bootstrap.
- **Compute:** one consumer GPU is sufficient at daily frequency.
- **Effort:** about 4–5 person-months.
- **Skills gap:** moderate. It needs dependent-data bootstrap for rank correlations, signature kernels, and VaR backtesting (Kupiec/Christoffersen tests, within reach from CFA L1 and the bank risk internship).
- **Feasibility score: 4.5/5.**

## Venue fit

- **ICAIF (primary):** this is where the competing metrics (Sit 2026; LOB-ID) and Hashimoto-style work appear.
- **KDD Applied Data Science, CIKM, or NeurIPS Datasets & Benchmarks:** possible if packaged as an open finance metric-validation toolkit.
- **ICML/NeurIPS main track:** unlikely without theory, for example a bound linking an IPM-metric's sensitivity to decision regret.

# post-publication-survival-audit — Re-screening (sharpened from seed-mcs-reevaluation)

**Sharpened idea:** Score each published deep stock-prediction model (from KDD, CIKM, AAAI and the Qlib model zoo) only on data dated after its publication, a holdout its authors could not have tuned on. Rank the models with a sequential model-confidence-set / e-process leaderboard and decompose the variance into seed × hyperparameter search × period. This is the ML analogue of McLean–Pontiff post-publication decay for anomalies.

## Search log
All queries are new and aimed at the delta: post-publication holdout for ML models, live or prospective benchmarks for stock models, and sequential MCS for forecasts. The first screening's 15 queries were not repeated.

| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API, sort=submittedDate | `(McLean OR "post-publication" OR "publication date" OR "after publication" OR "post-sample") AND ("machine learning" OR "deep learning" OR neural) AND (stock OR "return prediction" OR "asset pricing" OR "cross-section")` | 1 | 1 (2605.23905). Full text read: it covers 210 *anomaly* predictors, not ML models |
| 2 | arXiv API, relevance | `("out-of-sample" OR "true holdout" OR "live data" OR "fresh data") AND (qlib OR CSI300 OR "stock movement prediction" OR "stock trend") AND (replicat* OR revisit* OR decay OR reevaluat*)` | 0 | 0 |
| 3 | OpenAlex, from 2025-06-01 | `out-of-sample performance of published machine learning stock return prediction models after publication decay replication` | 697 (top 20 read) | 0. Two marginal systematic reviews with "evidence audits" (Research Square 2026) |
| 4 | OpenAlex, from 2024-01-01 | `sequential model confidence set forecast comparison e-values leaderboard time series` | 671 (top 15 read) | 0 finance. Generic: Leaderboard Illusion (NeurIPS 2025), ForecastBench (ICLR 2025, a live benchmark) |
| 5 | WebSearch (Google-style) | `deep learning stock prediction models evaluated on data after their publication date "post-publication" out-of-sample KDD AAAI models HIST MASTER StockMixer` | 10 | 0 new (LOBCAST, already known; 2603.01820, which maps TSF benchmarks to finance) |
| 6 | arXiv API, sort=submittedDate | `("living benchmark" OR "live benchmark" OR "rolling benchmark" OR "continual evaluation" OR "prospective evaluation") AND (stock OR "financial forecasting" OR "return prediction" OR "quantitative investment")` | 1 | 0 (from 2009, off-topic) |
| 7 | arXiv API, sort=submittedDate | `(HIST OR MASTER OR StockMixer OR FactorVAE OR DoubleAdapt OR Alpha158) AND (reproduc* OR revisit* OR robustness OR seed OR "fail to")` | 1715 | 0. Model names collide with physics and other terms; query too broad |
| 8 | arXiv API, sort=submittedDate | `cat:q-fin.* AND ("deep learning" OR neural) AND (stock OR return) AND (replication OR reproducibility OR "out-of-sample decay" OR "performance decay" OR "alpha decay")` | 32 | 0 |
| 9 | OpenAlex, from 2025-06-01 | `temporal holdout after publication date evaluation of published deep learning stock forecasting models ranking flips seeds hyperparameter` | 5 | 0 |
| 10 | arXiv API, sort=submittedDate | `(q-fin OR cs.LG) AND ("stock prediction" OR "stock forecasting" OR "stock selection" OR "return prediction") AND ("published models" OR "published methods" OR "state-of-the-art models") AND ("recent data" OR "new data" OR "extended period" OR "out-of-period" OR "temporal generalization")` | 0 | 0 |
| 11 | WebSearch (SSRN/OpenReview) | `site:papers.ssrn.com OR site:openreview.net "after publication" performance machine learning stock prediction models published at computer science conferences out-of-sample decay audit` | 10 | 2, both framing-only and about anomalies or strategies, not ML models: 2212.10317 (Chen, Lopez-Lira, Zimmermann); 2105.01380 (Falck, Rej, Thesmar) |

Sources: arXiv API, OpenAlex, WebSearch (Google-style, SSRN, OpenReview). Recent-only queries: #1, #6, #7, #8 and #10 (sorted by submission date) and #3 and #9 (from 2025-06-01).

## Citation traversal
- **Published Return Predictors from Machine Learning to Large Language Models (2605.23905).**
  - Forward citations (2): *Sealed Before the Open: A Verifiable Standard for Measuring AI Forecasts of Financial Markets* (SSRN 2026, V. Chernets; title only, abstract not read). It is a prospective, sealed protocol for AI forecasts, not a retrospective audit of published DL models. The other citation is a 13F benchmark paper (irrelevant).
  - Backward references: OpenAlex maps this arXiv id to an earlier version titled "AI-Driven Alpha Decay…" (28 references). Filtering for ML, deep, replication or decay found no ML-model post-publication study.
- **Simpler Is Sometimes Better (ICAIF 2026, doi:10.1145/3858063.3858830).**
  - Forward citations: 0.
  - Backward references (19): the "are we really making progress" genre, namely Zeng et al. (AAAI 2023), Makridakis et al. (PLoS ONE 2018), Dacrema et al. (RecSys 2019), Bailey et al. (probability of backtest overfitting) and FINSABER (KDD 2026). None uses the publication date as the holdout boundary.

## Closest prior work
1. [Simpler Is Sometimes Better: A Statistical Baseline Beats Neural Models and the Case for Shared-Condition Evaluation](https://doi.org/10.1145/3858063.3858830) (ICAIF 2026; L. I. Klinger). A 10-paper seeding audit plus a 5-seed shared-condition harness over generic models. *Differs:* it uses generic architectures and a common test window, not post-publication holdouts. It has no sequential MCS and does not test the published KDD/CIKM stock models.
2. [Published Return Predictors from Machine Learning to Large Language Models](https://arxiv.org/abs/2605.23905) (arXiv preprint, 2026; Meng & Chen). Updates McLean–Pontiff for 210 anomaly predictors through 2024 (pooled post-publication decline of 47%) and asks whether ML or LLM adoption sped up the decay. *Differs:* the unit is the anomaly signal, not the ML model. This is the finance template the idea transfers to ML models.
3. [Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?](https://arxiv.org/abs/2505.07078) (KDD 2026 Datasets & Benchmarks; Li, Kim, Cucuringu, Ma). Re-tests LLM strategies over longer, broader periods; their advantages fade. *Differs:* it covers LLM strategies, not deep prediction models, and has no publication-date split, sequential MCS or seed × HPO decomposition.
4. [QuantBench: Benchmarking AI Methods for Quantitative Investment](https://arxiv.org/abs/2504.18600) (arXiv preprint, 2025; S. Wang et al.). Shows large seed variance in the Qlib-style model zoo. *Differs:* it uses fixed in-period test windows and no formal model-set inference.
5. [Sequential model confidence sets](https://arxiv.org/abs/2404.18678) (arXiv preprint, 2024; Arnold, Gavrilopoulos, Schulz, Ziegel). The anytime-valid MCS method itself. *Differs:* not applied to stock-prediction models or to post-publication data.

Outside finance, the closest analogue is [Do ImageNet Classifiers Generalize to ImageNet?](https://arxiv.org/abs/1902.10811) (arXiv preprint, 2019; Recht et al.), which builds a fresh test set for published models. A post-publication time split is the time-series version of that idea and was not found for finance.

## Delta statement
No paper evaluates published deep stock-prediction models *only on data after each model's publication date*. None runs a sequential MCS or e-process leaderboard over those post-publication series, and none decomposes ranking variance into seed, HPO budget and period. The McLean–Pontiff design has so far been applied only to anomaly signals (2605.23905) and LLM strategies over longer windows (2505.07078).

## Verdict: NOVEL — novelty: medium
The publication-date holdout for ML models is new in every source and traversal searched, and it gives the paper a clean, quotable identification argument. Skeptical caveats:
- The wider "re-evaluate the zoo" genre is crowded (FINSABER, the ICAIF 2026 shared-condition paper, LOBCAST, QuantBench, the 918-experiment study). A reviewer may call this "just a later test window".
- The McLean–Pontiff mechanism (arbitrage capital) does not carry over: decay in ML models would come from overfitting or selection, or from regime change (China A-shares 2021–24), and the paper must separate the two.
- Post-publication windows for 2022–2024 papers are only 1–3 years. A finding of "everything is indistinguishable" is likely, and reviewers may find it unsurprising unless the decomposition explains *why* rankings flip.

## Feasibility
- **Data:**
  - Qlib CN data and model-zoo configs: [microsoft/qlib](https://github.com/microsoft/qlib) and its [benchmarks folder](https://github.com/microsoft/qlib/tree/main/examples/benchmarks). GitHub was not reachable from this sandbox, so this was not opened.
  - **Key risk:** the post-publication window needs prices through 2025–26. Whether the official Qlib CN data covers that is unverified, so a community-maintained or self-built A-share daily dataset may be needed [not checked].
  - US leg: free daily prices (Stooq or yfinance) for a large-cap universe [not checked].
  - Publication dates come from the DBLP or ACM pages of each model's paper.
  - **[WRDS]:** optional (CRSP would make the US leg cleaner).
- **Compute:** about 10–12 models × 10 seeds × 2–3 HPO budgets × 2 markets. Each run takes minutes to hours on one consumer GPU, about 2–4 GPU-weeks in total.
- **Effort:** about 5 person-months. Porting broken model repos is the main cost; then the sequential MCS and variance decomposition (about 1 month) and writing.
- **Skills gap:** sequential MCS and e-processes (new; the Arnold et al. paper and the `confseq` package help), Qlib engineering, and mixed-model variance decomposition.
- **Feasibility score: 4/5.** Data freshness is the main uncertainty.

## Venue fit
KDD (Applied Data Science or Datasets & Benchmarks): KDD published FINSABER, and a "post-publication audit of KDD/CIKM models" speaks directly to that community. CIKM (applied or reproducibility papers) is also a fit, and ICAIF is a strong fallback. NeurIPS Datasets & Benchmarks fits if the post-publication leaderboard is released as a living benchmark.

# analogue-context-tsfm — Novelty screening

**Idea:** Retrieval-augmented time-series foundation model (TSFM) forecasting that selects historical analogue regimes as context, evaluated at regime breaks (gap GM-F3).

Clarification: a frozen TSFM (Chronos, TimesFM, Moirai or Kronos) gets its context window filled with past episodes whose state (volatility level, macro variables, drawdown) matches today. Accuracy and calibration of volatility or return forecasts are measured in an event window around labelled breaks.

## Search log
Searches were run on 2026-12-12.

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `all:"retrieval" AND all:"time series" AND (all:"foundation model" OR all:"retrieval-augmented" OR all:"retrieval augmented") AND all:forecasting` | 68 | 10 (RAF 2411.08249; RAFT 2505.04163; TimeRAF 2412.20810; TS-RAG 2503.07649; SARAF 2606.04135; FinSeer 2502.05878; QuiZSF 2508.06915; RATD 2410.18712; 2603.14709; 2605.08217) |
| 2 | arXiv API | `all:retrieval AND (all:financial OR all:stock OR all:volatility OR all:market) AND (all:"time series" OR all:forecasting) AND (all:regime OR all:analog OR all:analogue OR all:"similar periods")` | 9 | 3 (**History Rhymes 2511.09754**; StockMem 2512.02720; episodic agent memory 2609.28771) |
| 3 | arXiv API (sort=submittedDate) | `(all:"foundation model" OR all:TimesFM OR all:Chronos OR all:Moirai) AND (all:financial OR all:volatility OR all:stock OR all:market) AND (all:regime OR all:"structural break" OR all:"context selection" OR all:retrieval OR all:crisis)` | 44 | 4 (TailDART 2611.09176; EXAONE Finance 2609.04239; Pretrained TSFMs for returns 2606.27100; SEER 2610.04109) |
| 4 | OpenAlex (from 2025-06-01) | `retrieval augmented time series foundation model financial regime shift analog` | 296 | 5 (TS-Memory KDD'26; History Rhymes; SteerCast 2610.11229; "Which Histories Matter?" 2608.23221; RAG-LLM cross-market equity, Research Square 2026) |
| 5 | WebSearch (arXiv / OpenReview / SSRN) | `time series foundation model historical analogue periods context retrieval regime break financial crisis forecasting` | 10 | 3 (History Rhymes; TS-Memory; 2605.08217 retrieval beats long context) |
| 6 | WebSearch-SSRN | `site:papers.ssrn.com similar historical market states analog forecasting nearest neighbor returns volatility "history" regimes` | 10 | 3 ("Regimes" JPM 2025 via AlphaArchitect / CXO; NN prediction IJF 2015; dynamic factor allocation 2410.14841) |
| 7 | WebSearch (general) | `Mulliner Harvey Xia Fang van Hemert "Regimes" similarity historical periods factor returns SSRN` | 10 | 2 (**Mulliner et al., "Regimes", JPM 2025**; Man Group note) |
| 8 | OpenAlex (title + author filter) | `title.search:regimes, raw_author_name.search:Mulliner` | 1 | 1 (doi:10.3905/jpm.2025.1.798) |
| 9 | OpenAlex (from 2025-06-01) | `time series foundation model zero-shot structural break financial crisis evaluation context length` | 727 | 3 (Generalisation bounds of zero-shot economic forecasting with TSFMs, MAKE 2025; TSFMs-in-finance survey, DECS 2025; zero-shot VaR/ES with conformal, 2026) |
| 10 | arXiv API (sort=submittedDate) | `(all:"foundation model" OR all:"in-context") AND (all:changepoint OR all:"change point" OR all:"structural break" OR all:"regime shift") AND (all:volatility OR all:financial OR all:stock) AND all:forecasting` | 9 | 3 (ICL Under Regime Change 2604.16988; History Rhymes; EXAONE Finance) |

Sources used: arXiv API, OpenAlex, WebSearch-SSRN, WebSearch (general, arXiv/OpenReview-scoped). Recent-only queries: #3, #4, #9, #10.

## Citation traversal
Closest two: (A) History Rhymes (arXiv 2511.09754, IEEE BigData 2025); (B) In-Context Learning Under Regime Change (arXiv 2604.16988, listed as ICML 2026 in the Phase 1 notes).
- **A, backward (16 refs):** mostly financial RAG for QA (FinDER, FinanceRAG) and FinSeer (2502.05878). Also Hamilton 1989 and Clements–Hendry on breaks. It cites no TSFM and no time-series RAG (TimeRAF, RAF, TS-RAG). Nothing closer.
- **A, forward (1):** "Reasoning Externalization for Faithful LLM Narratives of Stock Return Predictions" (2609.38869). Not closer.
- **B, forward (3):** ICAIF'26 "When Drift Does Not Warrant Retraining"; Mantis 2 (infectious-disease FM); "When Should an In-Context Learner Expand Its Hypothesis Space?" (2610.09471). None retrieves analogue regimes.
- **B, backward:** not run separately. B's own abstract shows it injects *change-point knowledge* (FOMC dates) into a pretrained FM for volatility, not retrieved analogues.

## Closest prior work
1. [History Rhymes: Macro-Contextual Retrieval for Robust Financial Forecasting](https://arxiv.org/abs/2511.09754) (IEEE BigData 2025; Khanna et al.). It retrieves historically analogous macro regimes (CPI, unemployment, yield spread, news sentiment) to ground forecasts under OOD regime shift. It trains on S&P 500 2007–2023 and tests on AAPL/XOM 2024. **Difference:** this is exactly "analogue regime retrieval for robustness", but with a bespoke model, not a TSFM context window. The evaluation is narrow (two stocks, one year), with no event-study at breaks and no volatility or calibration focus.
2. [Stationarity-Aware Retrieval-Augmented Time Series Forecasting (SARAF)](https://arxiv.org/abs/2606.04135) (KDD 2026; Zhou et al.). Its diversity-aware retrieval covers "heterogeneous historical regimes", modulated by stationarity, for non-stationary series. **Difference:** generic benchmarks, no finance, no break-time evaluation, no TSFM context.
3. [TimeRAF: Retrieval-Augmented Foundation model for Zero-shot Time Series Forecasting](https://arxiv.org/abs/2412.20810) (IEEE TKDE 2025 per OpenAlex; Zhang et al.), and [TS-Memory](https://arxiv.org/abs/2602.11550) (KDD 2026; Lyu et al.). They add retrieval or distilled kNN memory to TSFMs under distribution shift. **Difference:** general domains, retrieval by series similarity rather than regime state, and no evaluation at financial breaks.
4. [In-Context Learning Under Regime Change](https://arxiv.org/abs/2604.16988) (arXiv 2026; Dudley, Bi, Liu, Oymak). It gives theory for in-context change-point adaptation and injects change-point knowledge into a pretrained FM for FOMC volatility forecasting. **Difference:** it supplies *when* the break happened, not *which past episodes resemble* the new regime.
5. [Regimes](https://doi.org/10.3905/jpm.2025.1.798) (Journal of Portfolio Management, 2025; Mulliner, Harvey, Xia, Fang, Van Hemert). It finds historical dates whose economic state variables are most similar to today and uses their subsequent returns (and "anti-regimes") to time six equity factors. **Difference:** it is the finance version of analogue retrieval but uses no ML forecaster or TSFM; analogues directly give the forecast.

Also relevant: "Which Histories Matter for Time Series Forecasting?" ([2608.23221](https://arxiv.org/abs/2608.23221), arXiv 2026) shows that similar pasts often have different futures, so retrieval helps unevenly. That is a warning for this idea.

## Delta statement
No paper places *state-matched historical regime episodes* into a *frozen TSFM's* context window and measures forecast degradation and recovery latency in an event window around labelled financial breaks against change-point-informed context (ICL-RC) and jump-model/HMM baselines. Each ingredient exists separately.

## Verdict: INCREMENTAL
The core idea, analogue-regime retrieval for robust financial forecasting, was published by History Rhymes (BigData 2025), and analogue-period selection by macro similarity was published in JPM 2025. Retrieval-augmented TSFMs (TimeRAF, TS-RAG, TS-Memory, SARAF) are crowded at KDD 2025–26. What is new is the combination (TSFM, regime-state retrieval, break-centred evaluation), which reviewers may see as an application paper. Novelty is medium-low.

**Sharper version (medium):** "A break-centred benchmark for TSFMs in finance. Use synthetic known-break DGPs (contamination-free) plus post-pretraining-cutoff real breaks. Measure detection-free *recovery latency* and calibration of volatility forecasts, and compare four context policies: long context, change-point-truncated context (ICL-RC style), similarity retrieval (TimeRAF / TS-RAG style) and state-matched analogue retrieval (History-Rhymes / JPM-Regimes style)." Extra queries #9 and #10 found only one zero-shot macro-TSFM break study (MAKE 2025; macro indicators, no retrieval) and no financial break-latency benchmark, so the evaluation-centred version is less crowded than the method.

## Feasibility
- **Data (all public):**
  - Daily index and ETF prices and realised-volatility proxies. The Oxford-Man realised library is reportedly discontinued [unverified], so plan to use daily range-based RV estimators or compute RV from free intraday data.
  - [FRED](https://fred.stlouisfed.org/) macro state variables. The host was not reachable from this sandbox; it is well known but this run could not confirm the link.
  - Synthetic DGPs (GARCH or regime-switching) with known break dates.
- **Compute:** inference-only with small Chronos-Bolt, TimesFM or Moirai checkpoints on one consumer GPU. Cheap.
- **Effort:** about 4–5 person-months.
- **Skills gap:** TSFM APIs (easy), event-study design, and contamination controls (TSFM pretraining corpora may include 2008 and 2020, so real-event results need post-cutoff events or synthetic breaks).
- **Feasibility score: 4/5.**

## Venue fit
- CIKM or ICDM (applied TS / retrieval).
- KDD applied data-science track, if the benchmark is substantial.
- ICAIF is the safe fallback.
- A NeurIPS Datasets & Benchmarks track submission would need the synthetic-plus-real break benchmark released as a resource.

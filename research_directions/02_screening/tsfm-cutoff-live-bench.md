# tsfm-cutoff-live-bench — Novelty screening

**Idea:** A rolling benchmark that scores time-series foundation models (TSFMs) on returns and volatility only after each model's release date, with cross-asset leakage controls (no correlated-asset bleed) (gaps GM-A1, GM-F6).
*Clarification:* the benchmark would keep a registry of release and data-cutoff dates for each model. Test windows would be strictly post-release, refreshed daily or weekly, with classical baselines (HAR, GARCH, random walk) and finance metrics (QLIKE, directional accuracy, portfolio Sharpe).

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(live OR rolling OR "continuously updated" OR prospective OR "pre-registration") AND (benchmark OR leaderboard OR arena) AND ("time series foundation" OR "foundation models") AND forecasting` | 24 | **2512.20761 TS-Arena (KDD'26)**, **2608.17299 LiveHouse-TS**, 2603.08707 Impermanent, 2611.07784 EnergyBench, 2606.27100 |
| 2 | arXiv API | `(benchmark OR leaderboard OR evaluation) AND ("time series foundation" OR Chronos OR TimesFM OR Moirai) AND (stock OR financial OR volatility OR returns OR crypto)` (sort=submittedDate) | 52 | 2611.12141 (preregistered index futures), **2608.03259 FinVerse**, 2609.20554, 2607.12248, 2609.04239 (EXAONE Finance TSFM), 2611.09176 |
| 3 | OpenAlex | `live benchmark financial time series foundation models post-release evaluation` from 2025-06-01 | 10029 | 2608.17299, 2510.13654, 2611.35071, 2606.28670 (MACROCAST vintage-consistent) |
| 4 | Citation traversal (OpenAlex cites) | TS-Arena 2512.20761 | 13 | 2611.31619 (leaderboard resolution), 2611.07784, 2608.17299, 2607.02623 |
| 5 | OpenAlex (abstract) | Ta-Hoang & Pham, Finance Research Open (found as a citer of TSFMAudit in the `tsfm-membership-inference` screen) | 1 | **Scores 9 checkpoints only after each one's own release, on 61 equities and 12 crypto pairs for realised variance.** |
| 6 | WebSearch | `live leaderboard time series foundation models stock returns volatility after model release date benchmark 2026` | 20 | LiveHouse-TS, TS-Arena, 2510.13654, 2511.18578. No finance-specific live TSFM leaderboard. |
| 7 | WebSearch-SSRN | `site:papers.ssrn.com time series foundation models realized volatility release date out-of-sample post-training evaluation` | 10 | 2607.05291 (Brini, weights-date split), 2505.11163, 2511.18578, 2610.00589 |
| 8 | arXiv API (sharper version) | `("anytime-valid" OR "e-process" OR "e-values" OR sequential) AND ("forecast comparison" OR "comparing forecasters" OR leaderboard) AND (forecast OR "time series")` | 7 | 2603.08707. Nothing on finance TSFM leaderboards. |
| 9 | OpenAlex (sharper version) | `anytime-valid sequential comparison of forecasters e-values volatility` from 2021-01-01 | 215 | ICAIF'26 anytime-valid backtest promotion test (doi:10.1145/3858063.3858759), e-backtesting ES (2610.17681), inflation forecasts (2608.23064). None applied to TSFM post-release ranking. |
| 10 | arXiv API (sharper version) | `("model confidence set" OR "Diebold-Mariano" OR "superior predictive ability") AND ("foundation model" OR "time series foundation" OR Chronos OR TimesFM)` (sort=submittedDate) | 7 | 2607.05291, 2607.12248, 2609.27867. These are one-off DM/MCS comparisons, not leaderboard resolution. |

## Citation traversal
- **TS-Arena (2512.20761, KDD'26)**
  - *Forward* (13 citers): LiveHouse-TS (2608.17299), which is live and includes Binance BTCUSDT finance series; EnergyBench (2611.07784); Energy-Arena (EEM 2026); 2611.31619 (statistical resolution of TSFM leaderboards); 2607.02623 (contamination risk for electricity prices).
  - No citer is a finance-specific, release-date-aware TSFM leaderboard.
- **Ta-Hoang & Pham (doi:10.1016/j.finr.2026.100199)**
  - *Forward:* 0 citers.
  - *Backward* (32 refs): Diebold–Mariano, MCS, SPA, HAR, Patton's imperfect proxies, TSFMAudit, Rahimikia et al. 2511.18578, 2505.11163, and "Test of Time" (ACL 2026, LLM contamination). Nothing closer.

## Closest prior work
1. [Better on most days, worse on average: Zero-shot foundation models for realised variance volatility under a release-date control](https://doi.org/10.1016/j.finr.2026.100199) (Finance Research Open, 2026; Crossref year 2027)
   - *What it does:* nine TSFM checkpoints against HAR, GARCH and ML baselines on 61 equities and 12 crypto pairs, **each scored only after its own release**. It finds a lower median QLIKE but a higher mean, and no model beats HAR-log after counting all specifications.
   - *How it differs:* it is a one-off retrospective study, not a rolling benchmark. It covers only realised variance and has no cross-asset leakage analysis.
2. [LiveHouse-TS: An Open-world Living Benchmark for Time Series Foundation Models](https://arxiv.org/abs/2608.17299) (arXiv preprint, 2026)
   - *What it does:* a live, leakage-resistant streaming leaderboard covering 11 domains and 17 datasets, including Binance BTCUSDT series.
   - *How it differs:* it is general-purpose with only a few finance series. It has no finance metrics (QLIKE, portfolio) and no econometric baselines.
3. [TS-Arena — A Live Forecast Pre-Registration Platform](https://arxiv.org/abs/2512.20761) (KDD 2026)
   - *What it does:* forecasts are pre-registered before outcomes exist, which removes leakage by construction.
   - *How it differs:* it is a generic platform with no finance focus.
4. [Rethinking Evaluation in the Era of TSFMs: (Un)known Information Leakage Challenges](https://arxiv.org/abs/2510.13654) (arXiv preprint, 2025)
   - *What it does:* defines direct and indirect (correlated-series) leakage, shows it with stock indices, and calls for post-training test periods.
   - *How it differs:* it is the conceptual source of the "cross-asset bleed" control, but it is not a benchmark.
5. [FinVerse: Toward More Realistic Evaluation for Financial Time-Series Forecasting](https://arxiv.org/abs/2608.03259) (arXiv preprint, 2026)
   - *What it does:* a finance TSFM benchmark of 116,897 series with directional, ranking and portfolio metrics.
   - *How it differs:* it is static from 2020 onwards, and it says it "cannot completely rule out" pretraining contamination. That makes it the natural foil for a cutoff-aware version.
- *Also relevant:*
  - [Brini 2607.05291](https://arxiv.org/abs/2607.05291) (weights-date split for RV; notes post-release windows of only 83 days).
  - [Upadhyay 2611.12141](https://arxiv.org/abs/2611.12141) (preregistered TSFM index-futures evaluation).
  - [Sikder & Pillutla 2611.31619](https://arxiv.org/abs/2611.31619) (NeurIPS 2026 FMTS workshop oral: how few leaderboard places are statistically resolvable).

## Delta statement
What no existing work does is run a *continuously refreshed, finance-specific* TSFM leaderboard. It would score each model only after release on both returns and volatility, with finance metrics and econometric baselines. The core scientific comparison, however, has already been published for RV (Ta-Hoang & Pham). Live leaderboards already exist in general form (TS-Arena, LiveHouse-TS).

## Verdict: INCREMENTAL (low–medium)
- "Score only after each model's release" was published for realised variance on equities and crypto in 2026 (Ta-Hoang & Pham). Generic live TSFM leaderboards exist, one of them with finance series (TS-Arena at KDD'26, LiveHouse-TS). FinVerse supplies the finance metric suite.
- The "cross-asset leakage control" adds little in a strictly post-release design. Once every test window starts after release, no pretraining series can overlap it in time, so indirect leakage is removed automatically. The control only matters for pre-release or fine-tuned evaluations, and a reviewer will notice this.
- The real bottleneck is that post-release windows are short (83 days in Brini). Common shocks also make all assets fail together (Ta-Hoang & Pham), so naive leaderboards cannot statistically separate models.
- **Sharper version (medium novelty):** a post-release finance TSFM leaderboard whose main contribution is *statistical resolution under cross-sectional common shocks*. It would combine panel/cluster-robust forecast comparison with an anytime-valid e-process that tells you when a newly released TSFM has accumulated enough post-release days to be ranked against HAR/GARCH, and it would report minimum detectable QLIKE and Sharpe differences.
  - Extra queries #8–#10 found anytime-valid tests for backtests (ICAIF'26), for ES backtesting and for LLM leaderboards (2609.32248), plus resolution reporting for generic TSFM boards (2611.31619). None covers finance TSFM post-release ranking with common shocks.
  - Novelty is still only medium, because each ingredient exists.

## Feasibility
- **Data:**
  - Equities and ETFs: [yfinance](https://pypi.org/project/yfinance/) or [Stooq](https://stooq.com/db/).
  - Crypto OHLCV and trades for RV: [Binance public data](https://data.binance.vision/).
  - FRED for rates and FX: [fred.stlouisfed.org](https://fred.stlouisfed.org/).
  - Release dates from Hugging Face model cards for [Chronos](https://huggingface.co/amazon/chronos-t5-small), TimesFM, Moirai, Toto, Kronos.
- **Compute:** inference only. Small and base TSFMs run on one consumer GPU, and a daily refresh takes minutes.
- **Effort:** about 4 person-months for the benchmark plus statistics. The live part needs months of post-release data, so start collecting now.
- **Skills gap:** forecast-comparison econometrics (DM, MCS, HAC/cluster-robust errors) and e-values. These are learnable.
- **[WRDS]:** not needed.
- **Feasibility score:** 4/5.

## Venue fit
- NeurIPS Datasets & Benchmarks, or the KDD Datasets & Benchmarks / ADS track. TS-Arena got into KDD'26, so KDD is the most plausible.
- ICAIF main track is a safe fallback.
- The sharper statistical version could also fit KDD research or ICAIF. It is too incremental for NeurIPS main.

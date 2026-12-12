# hedging-reality-check — Novelty screening

**Idea:** A real-quote benchmark showing *when* deep or RL hedging beats cost-aware delta rules (Whalley–Wilmott, Leland, tuned no-trade bands), with block-bootstrap significance tests (gap GM-B4).
- Clarification: the contribution is a benchmark or evaluation protocol, not a new hedger. It has four parts: standardised real-data episodes, a common set of cost-aware classical baselines, regime-stratified splits, and statistically valid comparisons.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(ti:hedging OR abs:"deep hedging") AND (benchmark OR "empirical comparison" OR "horse race" OR "real data") AND (delta OR "Whalley" OR "Leland")` | 12 | 5 (2611.32790; 2608.29025; 2407.21138; 2512.12420; 2510.09247) |
| 2 | arXiv API (sort=submittedDate) | `(hedging AND option) AND (bootstrap OR "Diebold-Mariano" OR "model confidence set" OR "statistical significance")` | 5 | 1 (2603.10137, marginal) |
| 3 | OpenAlex (from 2019-01-01) | hedging with linear regressions and neural networks empirical option data benchmark | 3146 (top 12) | 3 (Ruf & Wang, JBES 2021; Chen & Li, ORL 2023; Ruf & Wang review) |
| 4 | OpenAlex (from 2025-06-01) | does deep hedging beat delta hedging real option market data transaction costs empirical evaluation | 64 (top 15) | 6 (2608.29025; Deep hedging 0DTE, JFS 2026; 2611.32790; 2611.10956; diffusion hedging ICAIF 2026; equity-futures hedge effectiveness, IJCA 2025) |
| 5 | arXiv API | `all:"Ruf" AND all:hedging AND all:"neural networks"` | 2 | 2 (2004.08891; 1911.05620) |
| 6 | WebSearch-OpenReview | site:openreview.net hedging benchmark real option data deep hedging delta transaction costs | 10 | 0 OpenReview hits; it returned arXiv papers already found (2504.06208, 2608.29025, 2605.21696, 2512.12420, 2510.09247) |
| 7 | WebSearch-SSRN | site:papers.ssrn.com "deep hedging" empirical evaluation real data "delta hedging" bootstrap outperform transaction costs 2025 OR 2026 | 10 | 0 new (same arXiv set plus 2603.10137) |
| 8 | arXiv API (sharper version) | `hedging AND ("statistical power" OR "minimum detectable" OR underpowered OR "multiple testing" OR "data snooping" OR "reality check")` | 3 | 0 |
| 9 | arXiv API (sort=submittedDate, sharper version) | `(benchmark OR dataset) AND ("option hedging" OR "deep hedging") AND (open OR public OR standardized)` | 2 | 1 (2608.29025); no benchmark resource exists |
| 10 | OpenAlex (from 2025-06-01, sharper version) | benchmark suite datasets baselines option hedging reinforcement learning real market | 209 (top 10) | 0 |

## Citation traversal
- **Deep Hedging Under Realistic Market Frictions … Bitcoin Options ([2608.29025](https://arxiv.org/abs/2608.29025))**
  - Backward (9 refs): classical only (Leland, WW, Buehler et al., Cao et al.).
  - Forward: none yet.
- **Hedging with Linear Regressions and Neural Networks ([2004.08891](https://arxiv.org/abs/2004.08891), JBES)**
  - Forward (58), the relevant ones:
    - FNUG (ICAIF 2026)
    - Data-driven hedging with generative models ([AOR 2025](https://doi.org/10.1007/s10479-025-06867-3))
    - Application of DRL to ATM S&P 500 Options Hedging ([2510.09247](https://arxiv.org/abs/2510.09247))
    - Deep hedging 0DTE (JFS 2026)
    - Enhancing BS delta hedging via DL (SSRN 2024)
  - None of these is a benchmark resource.
- **FNUG ([doi](https://doi.org/10.1145/3858063.3858697))**
  - Backward (27): moving-block bootstrap (Künsch 1989), Holm multiple testing, Empirical deep hedging ([QF 2022](https://doi.org/10.1080/14697688.2022.2136037)), Learning sequential option hedging models from market data ([JBF 2021](https://doi.org/10.1016/j.jbankfin.2021.106277)).
  - So real-data evaluation with block bootstrap and multiplicity control is already standard in the 2026 method papers.

## Closest prior work
1. [Deep Hedging Under Realistic Market Frictions: A Regime-Conditional Empirical Study of Dynamic Option Hedging on Bitcoin Options](https://arxiv.org/abs/2608.29025) (arXiv preprint, 2026)
   - What it does: Deribit BTC options. Three neural hedgers against BS-delta and WW, with block bootstrap and regime conditioning. WW wins on costs.
   - How it differs: one underlying and one test window with 16 sampled days. No data or benchmark release, no power analysis. The authors themselves call for multiple independent regime windows.
2. [FNUG: Factor-Neutral Update Gating for Anchored Option Hedging](https://doi.org/10.1145/3858063.3858697) (ACM ICAIF, 2026)
   - What it does: SPX 2018–25 with observed marks, spreads and costs. 27 liability–cost–seed settings with paired moving-block bootstrap.
   - How it differs: a method paper whose baselines are delta-vega and IV-grid hedges. It does not centre WW/Leland and is not a reusable benchmark.
3. [Hedging with Linear Regressions and Neural Networks](https://arxiv.org/abs/2004.08891) (J. Business & Economic Statistics, 2021; Ruf & Wang)
   - What it does: a real-data comparison on S&P 500 end-of-day and Euro Stoxx 50 tick data. Simple linear-regression hedges match neural nets on mean squared hedging error. It also warns about leakage through data cleaning.
   - How it differs: frictionless, local hedging error rather than cost-aware dynamic hedging; no crypto; no WW/Leland baselines.
4. [What Does Deep Hedging Actually Learn? Delta Corrections, Regime Fragility, and Symbolic Distillation](https://arxiv.org/abs/2605.21696) (arXiv preprint, 2026)
   - What it does: walk-forward TD3 against BS delta on SPX 2015–23. The learned "delta haircut" is regime-fragile (it fails in 2022). Code is released.
   - How it differs: the only baseline is BS delta, with no cost-aware rules; a single underlying; no data-snooping control.
5. [Empirical deep hedging](https://doi.org/10.1080/14697688.2022.2136037) (Quantitative Finance, 2022; Mikkilä & Kanniainen) and [Delta-Vega Hedging with DRL: From Simulation to Reality](https://arxiv.org/abs/2611.32790) (arXiv preprint, 2026)
   - What they do: DRL trained on, or tested against, real SPX quotes. Mixed significance: 2611.32790 halves P&L std but finds mean differences not significant.
   - How they differ: these are single-method studies, not benchmarks.

## Delta statement
None of these papers offers a reusable, multi-underlying, multi-regime real-quote hedging benchmark in which every learned hedger faces the same tuned cost-aware classical rules. None tests many hedgers jointly with data-snooping control (White Reality Check or Hansen SPA), and none reports a power or minimum-detectable-effect analysis of how many independent test months a claimed CVaR gain needs.

## Verdict: INCREMENTAL
- **As stated, the idea is crowded.** "Real quotes plus cost-aware baselines plus block bootstrap" is already the protocol of [2608.29025](https://arxiv.org/abs/2608.29025) and FNUG (ICAIF 2026). At least six 2025–26 empirical papers compare deep or RL hedging with delta on real SPX or BTC data.
- **What is not taken** is the *resource plus meta-science* angle (queries 8–10 found nothing):
  - a public benchmark;
  - joint data-snooping-robust testing;
  - a power analysis showing which published claims are underpowered;
  - a "when" map over cost level, moneyness, tenor and regime.
- **Sharper version (could become NOVEL, medium):** *"Hedging Reality Check"*. An open, rebuildable benchmark on Deribit BTC/ETH (optionally SPX via [WRDS]) with these parts:
  - at least 4 independent regime test windows;
  - tuned WW, Leland and no-trade-band baselines next to about 6 published deep/RL hedgers, including WW-NTBN;
  - a Hansen SPA / White Reality Check across all hedgers;
  - a block-bootstrap minimum-detectable-effect curve (test months needed to detect a 10% CVaR gain);
  - the headline result: most single-window claims in the literature are underpowered.

## Feasibility
- **Data:**
  - Deribit public trades endpoint ([docs](https://docs.deribit.com/api-reference/market-data/public-get_last_trades_by_currency_and_time.md)): per-trade `iv`, `mark_price` and `index_price`, enough to build daily surfaces and mark-to-market hedging episodes. How far back it goes for expired instruments still needs checking.
  - Tardis free first-of-month Deribit, OKX and Bybit option snapshots ([docs](https://docs.tardis.dev/historical-data-details/deribit)) for bid/ask.
  - SPX: OptionMetrics [WRDS].
  - Licence: Tardis data cannot be redistributed, so release *code that rebuilds* the benchmark rather than the data.
  - Open baselines: the pfhedge library and the released code of [2605.21696](https://arxiv.org/abs/2605.21696) and [2512.12420](https://arxiv.org/abs/2512.12420).
- **Compute:** about 6 hedgers × 4 windows × 5 seeds of small MLP/LSTM models fit on one consumer GPU in days.
- **Effort:** about 4–5 person-months. The pipeline and data cleaning dominate.
- **Skills gap:**
  - SPA/Reality-Check and stationary-bootstrap theory, learnable from three sources (all verified): [White 2000, Econometrica](https://doi.org/10.1111/1468-0262.00152), [Hansen 2005, JBES](https://doi.org/10.1198/073500105000000063) and [Politis & Romano 1994, JASA](https://doi.org/10.1080/01621459.1994.10476870).
  - Hedging P&L for inverse options.
  - Leakage-safe splits (Ruf & Wang's warning).
- **Feasibility score: 4/5.**

## Venue fit
- NeurIPS Datasets & Benchmarks, or the KDD/CIKM resource and applied tracks, *only* for the sharper benchmark-plus-SPA-plus-power version. These tracks reward rigorous negative or reality-check results.
- Otherwise ACM ICAIF. As a one-off empirical comparison it is ICAIF-level at best.

# pooled-episode-regime-conformal — Re-screening (sharpened from regime-conditional-conformal)

**Sharpened idea:** Regime-conditional online conformal risk forecasts (VaR/intervals) that pool the largely asynchronous stress episodes of about 90 national equity markets. The groups are soft, learned regime posteriors. The coverage guarantee's error shrinks with the number of pooled stress *episodes*, not observations. A matching lower bound shows that single-market regime-conditional coverage cannot be certified with about 13 episodes. Evaluation uses Basel traffic-light backtests.

## Search log
All queries are new and aimed at the sharpened delta: pooling across series or markets, soft or learned groups, lower bounds, and cross-country conformal VaR. The first screening's 10 queries were not repeated.

| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API, sort=submittedDate | `conformal AND ("multiple time series" OR panel OR "cross-series" OR "many series" OR "related time series" OR pooling OR pooled) AND ("conditional coverage" OR "group-conditional" OR "lower bound" OR regime OR episodes)` | 19 | 3: 2611.04223 (known); 2610.41696 (pooled-fleet vs per-cell coverage gap, hierarchically weighted CP); 2606.29403 (Self-Organized CP: learned groups, NeurIPS 2026) |
| 2 | arXiv API, relevance | `conformal AND ("soft group" OR fuzzy OR "probabilistic group" OR "membership weights" OR "weighted groups" OR "posterior weights" OR "mixture membership") AND (coverage OR multicalibration OR multivalid)` | 1 | 0 |
| 3 | arXiv API, sort=submittedDate | `conformal AND (impossibility OR "lower bound" OR minimax) AND ("conditional coverage" OR "local coverage" OR regime) AND ("time series" OR online OR sequential OR "non-exchangeable")` | 1 | 1 marginal (2611.12004, conditional coverage rates for multi-step forecasts) |
| 4 | OpenAlex, from 2025-06-01 | `conformal value-at-risk many countries equity indices panel crisis episodes regime coverage traffic light backtest` | 0 | 0 |
| 5 | OpenAlex, from 2025-06-01 | `conformal prediction value-at-risk international stock markets crisis coverage` | 811 (top 20 read) | 0 pooled. About 3 single-market regime/conformal VaR papers (CEE markets with TSFMs, regime-gated ACP, volatility-regime intervals); none pools across markets |
| 6 | OpenAlex, from 2025-06-01 | `online conformal prediction learned groups regime posterior multivalid coverage guarantee` | 4 | 0 |
| 7 | arXiv API, relevance | `conformal AND ("few-shot" OR "meta-learning" OR "auxiliary tasks" OR hierarchical OR "multi-environment" OR "multiple environments") AND ("time series" OR forecasting OR risk OR "small calibration")` | 32 | 2 (2411.13479, CP for hierarchical data; 2607.24562, hierarchical group-conditional conformal risk control) |
| 8 | arXiv API, sort=submittedDate | `conformal AND ("traffic light" OR Basel OR Kupiec OR Christoffersen) AND (VaR OR "value-at-risk")` | 1 | 1 (2602.03903, known) |
| 9 | OpenAlex (title lookup of a lead from the first screening) | `Geometric Stress Coordinates are not Universal Tail Predictors Soft Distributional Routing across Equity Markets` | 15 | 2 (SSRN 7375598 and companion SSRN 7377778 "Conditional Portability of Geometric Stress Coordinates"; F. Yang). Titles only; abstracts not available |
| 10 | arXiv API, relevance | `conformal AND ("temporal quantile adjustment" OR "cross-sectional" OR "multiple time series" OR "panel of time series") AND coverage AND (longitudinal OR "across time" OR "each time step" OR "time-indexed")` | 4 | 2 (2205.12940 CPTD; 2205.09940 TQA, which pool across many series for time-indexed coverage) |
| 11 | Semantic Scholar | `conformal prediction pooling across markets stress regimes conditional coverage lower bound` / retry `cross-market pooling conformal value-at-risk stress episodes` | HTTP 429, then 0 | 0 |
| 12 | WebSearch (OpenReview/SSRN) | two queries (title of SSRN 7375598; `site:papers.ssrn.com OR site:openreview.net conformal … pooling stress episodes across countries`) | **not run**: the shared web-search budget was exhausted | n/a |

Sources that returned results: arXiv API and OpenAlex. Semantic Scholar answered with 0 hits after one 429. WebSearch was blocked by the shared budget, so SSRN and OpenReview coverage for this idea is **weaker** than for the other two. Recent-only queries: #1, #3 and #8 (sorted by submission date) and #4, #5 and #6 (from 2025-06-01).

## Citation traversal
- **Self-Organized Conformal Prediction (2606.29403, NeurIPS 2026; learned groups).**
  - Forward citations: 0.
  - Backward references (32) surface the batch-setting machinery that pre-empts the "soft groups" part of the idea:
    - *Kandinsky Conformal Prediction* (2502.17264, ICML 2025 per OpenAlex): coverage over weighted, fractional group membership.
    - *Group-weighted conformal prediction* (Electronic Journal of Statistics 2026).
    - *Conformal prediction with conditional guarantees* (Gibbs, Cherian, Candès, JRSSB 2025).
    - *Class-Conditional Conformal Prediction with Many Classes* (NeurIPS 2023): pools rare classes by clustering, which is the "too few examples per group, so pool similar groups" idea.
    - *The limits of distribution-free conditional predictive inference* (Barber et al. 2020), the generic impossibility result.

  None is online, financial, or pools episodes across markets.
- **Aggregate Calibration Can Mask Stress-State Undercoverage (2611.04223).** Forward citations: still 0. Its backward references were covered in the first screening.
- Extra: 2610.41696 (battery fleet) shows empirically that pooled coverage of about 0.9 can coexist with worst-unit coverage near 0. This is the mirror image of the idea (pooling hides unit-level failure) and a warning that pooling across markets can mask per-market undercoverage.

## Closest prior work
1. [Aggregate Calibration Can Mask Stress-State Undercoverage](https://arxiv.org/abs/2611.04223) (arXiv preprint, Nov 2026; Han & Lin). Documents stress-state undercoverage of online conformal on one market with a fixed VIX state. *Differs:* no learned regimes, no cross-market pooling, no episode-level guarantee or lower bound.
2. [Kandinsky Conformal Prediction: Beyond Class- and Covariate-Conditional Coverage](https://arxiv.org/abs/2502.17264) (ICML 2025 per OpenAlex; Bairaktari, Wu, Wu). Gives coverage for weighted, fractional group memberships in the batch, exchangeable setting. *Differs:* it is not online, not time series, and its error scales with samples rather than with dependent episodes. It pre-empts "soft posteriors as groups" as a standalone contribution.
3. [Conformal Prediction Intervals with Temporal Dependence](https://arxiv.org/abs/2205.12940) (TMLR; Lin, Trivedi, Sun) and [Conformal Prediction with Temporal Quantile Adjustments](https://arxiv.org/abs/2205.09940) (arXiv preprint, 2022; same authors). Pool across many exchangeable time series to get per-series or time-indexed coverage. *Differs:* the series are assumed exchangeable, and there is no conditioning on rare regimes and no episode-count bound. Global crises break cross-market exchangeability.
4. [Parameter-Free and Group Conditional Online Conformal Prediction](https://arxiv.org/abs/2606.00419) (arXiv preprint, May 2026; Bharti et al.). Online group-conditional coverage for fixed, observable groups. *Differs:* the groups are hard and given, the guarantee is per group over the long run (vacuous with few episodes), and nothing is pooled across markets.
5. [Taming Tail Risk in Financial Markets: Conformal Calibration for Nonstationary Portfolio VaR](https://arxiv.org/abs/2602.03903) (arXiv preprint, 2026; Schmitt). Regime-weighted conformal VaR on one portfolio, evaluated with Kupiec/Christoffersen-type tests. *Differs:* hand-built regime map, marginal guarantee, single market.

Also crowding the space (titles verified, abstracts unread): "Geometric Stress Coordinates are not Universal Tail Predictors: Soft Distributional Routing across Equity Markets" (SSRN 7375598, 2026, F. Yang), which is cross-market and soft-routing, so it **must be read before committing**. [Group-weighted conformal prediction](https://doi.org/10.1214/26-ejs2506) (Electronic Journal of Statistics 2026; Bhattacharyya & Barber). [Class-Conditional Conformal Prediction with Many Classes](https://doi.org/10.52202/075280-2817) (NeurIPS 2023; Ding et al.).

## Delta statement
No paper gives an *online* regime-conditional coverage guarantee whose error shrinks with the number of stress episodes pooled across many markets, paired with a lower bound showing that single-market certification is impossible with few episodes. Soft-group coverage (Kandinsky) and cross-series pooling (CPTD/TQA, clustered CP) exist separately, but only in batch or exchangeable settings.

## Verdict: NOVEL — novelty: medium (borderline INCREMENTAL)
The exact package was not found: online, soft regimes, cross-market episode pooling, an episode-scaling bound plus a lower bound, and Basel evaluation. But re-screening weakened two of the three claimed novelties:
- "Soft posteriors as groups" is largely pre-empted by Kandinsky CP and group-weighted CP.
- The lower bound is a specialisation of Barber et al.'s known impossibility result.

What remains new is the *episode-level* pooling theory under cross-market dependence. Its empirical premise is shaky: the biggest stress episodes (2008, 2020, 2022) were global and synchronous, so the effective number of independent episodes may be far below 90 × 13. If the theory collapses to "apply Kandinsky/clustered CP to a stacked panel", it is INCREMENTAL. SSRN and OpenReview coverage was incomplete (no WebSearch), and SSRN 7375598 is unread.

## Feasibility
- **Data:**
  - Daily national market returns from the Jensen–Kelly–Pedersen global factor data ([Theis Jensen's data page](https://sites.google.com/view/theis-ingerslev-jensen/data); [tidyfinance `download_data_jkp`](https://rdrr.io/cran/tidyfinance/man/download_data_jkp.html)). Not opened here, and daily country coverage is unverified.
  - Fallback: daily country indices or country ETFs from Stooq or yfinance [not checked].
  - US portfolios from the [Ken French library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html). That host was **blocked from this sandbox**.
  - VIX from FRED [not checked].
  - **[WRDS]:** not needed.
- **Compute:** CPU only for HAR/GARCH/quantile-GBM base models and HMM or jump-model regimes. A GPU is needed only for an optional time-series-foundation-model base forecaster.
- **Effort:** about 5–6 person-months. The theory (dependent-episode concentration, soft-group online guarantee, lower bound) is most of it; the empirics take about 1.5 months.
- **Skills gap:** large. Online learning and multivalid conformal theory, mixing or episode-level concentration arguments, and minimax lower bounds are well beyond "basic probability". The CFA and bank-risk background covers the Basel traffic-light evaluation. A supervisor with conformal or statistics expertise is strongly advised.
- **Feasibility score: 2/5** for the theory version needed at NeurIPS/ICML; 4/5 for an empirical-only cross-market study, which fits ICAIF but is weak for A/A*.

## Venue fit
The theory version (episode-pooled online guarantee plus lower bound) fits NeurIPS or ICML. A method plus regulatory-evaluation paper fits KDD Research or ECML-PKDD. An empirical cross-market conformal-VaR study fits ICAIF.

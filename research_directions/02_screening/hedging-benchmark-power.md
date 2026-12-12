# hedging-benchmark-power — Re-screening (sharpened from hedging-reality-check)

**Sharpened idea:** An open, rebuildable benchmark of option hedging on real Deribit BTC/ETH quotes. It has at least 4 separate regime test windows. Tuned cost-aware classical baselines (Whalley–Wilmott, no-trade bands) are compared with about 6 published deep/RL hedgers. Hansen SPA / White Reality Check is run across all hedgers jointly, and a block-bootstrap power analysis shows how many test months are needed to detect a 10% CVaR gain.

## Search log
All queries are new and aimed at the delta (benchmark resource, joint data-snooping tests, power/MDE, Deribit multi-window). The first screen's queries were not repeated.

| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:hedging OR all:"hedging strategies") AND (all:"superior predictive ability" OR all:"reality check" OR all:"data snooping" OR all:"model confidence set" OR all:"multiple hypothesis")` | 1 | 0 (2302.00728 is about static hedging and has no SPA). |
| 2 | arXiv API (sort=**submittedDate**) | `all:Deribit AND (all:hedging OR all:"option pricing" OR all:"implied volatility")` | 11 | 2: 2608.29025 (already known); 2611.00958 (repair risk in crypto option surfaces, relevant for data cleaning). |
| 3 | arXiv API (sort=**submittedDate**) | `(all:"deep hedging" OR all:"reinforcement learning hedging" OR all:"neural hedging") AND (all:benchmark OR all:"open-source" OR all:reproducibility OR all:replication OR all:library)` | 16 | 4 candidate hedgers or comparisons: 2605.21696, 2512.12420, 2407.14736, 2609.34474 (deep kernel hedging). **No benchmark resource.** |
| 4 | arXiv API | `(cat:q-fin.* OR cat:stat.AP) AND (all:"statistical power" OR all:"minimum detectable" OR all:"sample size") AND (all:backtest OR all:"out-of-sample" OR all:hedging OR all:"trading strategy")` | 45 | 2 meta-evaluation analogues: 2608.27734 (leakage-safe, search-aware evaluation of LLM trading-strategy discovery); 2505.06383 (bias of IID-resampled backtests). **0 on hedging.** |
| 5 | OpenAlex (from **2025-06-01**) | `cryptocurrency options hedging Bitcoin Ethereum neural network delta hedging transaction costs empirical` | 20 | 1: a Concordia thesis (2026) on deep hedging applied to crypto markets. No benchmark. |
| 6 | OpenAlex (from 2010) | `superior predictive ability test comparison of hedging strategies options data snooping` | 271 | 0. SPA/RC appears only for technical-trading rules and commodity hedge ratios, never across learned option hedgers. |
| 7 | Semantic Scholar | `deep hedging benchmark real option data statistical significance delta hedging` | 4 | 2 already known (2608.29025, 2512.12420); one DRL-hedging review (Mathematics 2023). |
| 8 | OpenAlex (from **2025-06-01**) | `statistical power minimum detectable effect evaluation window length block bootstrap financial machine learning strategy comparison` | 940 | 2 generic: 2604.15531 (Spurious Predictability in Financial ML, an audit protocol); a Frontiers AI 2026 leakage audit. **None on hedging or CVaR power.** |
| 9 | arXiv API | `(all:"no-transaction band" OR all:"no-trade band" OR all:"Whalley-Wilmott" OR all:"Whalley and Wilmott") AND (all:neural OR all:"deep hedging" OR all:"reinforcement learning")` | 6 | 3 candidate entrants: 2103.01775 (NTBN); 2603.29994 (structural priors for NTB networks, 2026); 2603.10137 (uncertainty-aware deep hedging). |

The session's WebSearch budget ran out during the previous idea, so no SSRN, OpenReview or ACM queries via Google were possible here. Coverage instead comes from arXiv, OpenAlex and Semantic Scholar, which responded.

## Citation traversal
- **Mikkilä & Kanniainen, "Empirical deep hedging" (QF 2022), forward, 53 citers (newest 40 read).**
  - Comparison-type citers:
    - Neagu, Godin & Kosseim (2504.05521): 8 DRL algorithms compared on *simulated* GJR-GARCH paths against BS delta, with public code.
    - Huang & Lawryshyn (JRFM 2025): a comparison of DRL models with impact and transaction costs.
    - François et al. (FRL 2024, 2407.14736): is the deep-hedging-vs-delta difference a statistical arbitrage?
    - "Rethinking Synthetic Scenario Realism" (2608.20842).
  - Recent method papers, all single-method studies:
    - FNUG, diffusion-surface hedging, and "Conformal Trust Control for Learned Sequential Policies under Regime Shift" (all ICAIF 2026);
    - "X Hedging" (2611.25870);
    - Deep hedging 0DTE (JFS 2026);
    - Model-Free Deep Hedging with Transaction Costs (J. Derivatives 2026).
  - None is a benchmark, none runs SPA/RC across hedgers, and none reports power.
- **Kumar 2026 (2608.29025), forward:** still 0 citers. Its backward references, read in the first screen, are classical only.
- **Takeaway:** comparisons exist but are (i) simulated (Neagu et al.), (ii) pairwise (François et al.), or (iii) single real-data windows (Kumar; Zernikov 2605.21696). The joint-test-plus-power design remains unclaimed.

## Closest prior work
1. [Deep Hedging Under Realistic Market Frictions: A Regime-Conditional Empirical Study of Dynamic Option Hedging on Bitcoin Options](https://arxiv.org/abs/2608.29025) (arXiv preprint, 2026), by Kumar.
   - What it does: Deribit BTC; 3 neural hedgers against BS-delta and WW; block bootstrap; regime conditioning.
   - How the sharpened idea differs: Kumar has one test window and no ETH, no SPA/RC, no power analysis and no released benchmark. The sharpened idea is the multi-window, joint-test, power-calibrated version of exactly this study.
2. [FNUG: Factor-Neutral Update Gating for Anchored Option Hedging](https://doi.org/10.1145/3858063.3858697) (ACM ICAIF, 2026), by Zhong, Ouyang & Wu.
   - What it does: SPX real marks and costs, with paired moving-block bootstrap and Holm correction for its own method.
   - How the sharpened idea differs: FNUG is a method paper on SPX without WW/NTB baselines. The sharpened idea makes a reusable crypto benchmark and adds family-wise SPA plus power.
3. [Deep Reinforcement Learning Algorithms for Option Hedging](https://arxiv.org/abs/2504.05521) (arXiv preprint, 2025), by Neagu, Godin & Kosseim.
   - What it does: a horse race of 8 DRL algorithms on simulated GJR-GARCH data against BS delta, with public data and code.
   - How the sharpened idea differs: it uses real quotes, cost-aware classical rules, regime windows, and a joint test with a power analysis. This is the closest "many hedgers in one study" precedent.
4. [Is the difference between deep hedging and delta hedging a statistical arbitrage?](https://arxiv.org/abs/2407.14736) (Finance Research Letters 2024 per OpenAlex; arXiv 2024), by François, Gauthier, Godin & Pérez Mendoza.
   - What it does: a pairwise question about the statistical nature of the deep-hedging-minus-delta P&L.
   - How the sharpened idea differs: the sharpened idea controls data snooping across about 8 or more hedgers and asks how much data is needed. It does not test one pair.
5. [What Does Deep Hedging Actually Learn? Delta Corrections, Regime Fragility, and Symbolic Distillation](https://arxiv.org/abs/2605.21696) (arXiv preprint, 2026), by Zernikov.
   - What it does: walk-forward TD3 against BS delta on SPX, with a regime-fragility finding and released code.
   - How the sharpened idea differs: it has a single underlying, no cost-aware baselines and no multiplicity control. Its released code makes it a natural benchmark entrant.

## Delta statement
No paper provides a rebuildable multi-window real-quote hedging benchmark on which tuned WW/no-trade-band rules and about 6 published deep/RL hedgers are tested *jointly* with SPA or Reality Check. None quantifies, with a block-bootstrap power or minimum-detectable-effect analysis, how many independent test months a CVaR gain of a given size needs. Prior work is single-window and real-data (Kumar; Zernikov; FNUG), many-hedger but simulated (Neagu et al.), or pairwise (François et al.).

## Verdict: NOVEL (novelty: medium)
- Nine new queries over three sources and two traversals found no hedging benchmark resource and no SPA/RC across learned hedgers. No power or MDE analysis was found for hedging claims.
- The skeptical reading:
  - Each component is standard: block bootstrap and Holm are already in FNUG, WW against neural hedgers on Deribit is in Kumar, and SPA/RC is textbook.
  - The contribution is therefore *meta-scientific plus a resource*. Its value depends on two things:
    - (a) a surprising headline, e.g. "no published hedger beats tuned WW after SPA correction" or "detecting a 10% CVaR gain needs about N years of test months";
    - (b) a benchmark others can rebuild.
  - If the headline is null and the resource cannot be redistributed (the Tardis licence), reviewers may call it INCREMENTAL.

## Feasibility
- **Data:**
  - Deribit public market-data API ([docs](https://docs.deribit.com/api-reference/market-data/public-get_last_trades_by_currency_and_time.md)): per-trade `iv`, `mark_price` and `index_price`.
  - Tardis free first-of-month Deribit option snapshots ([docs](https://docs.tardis.dev/historical-data-details/deribit)) for bid/ask.
  - Neither host was re-opened this session.
  - Key risk 1: confirm how far back trades and quotes for *expired* instruments can be pulled for free. At least 4 regime windows means roughly 2019–2026 coverage.
  - Key risk 2: Tardis data cannot be redistributed, so release rebuild scripts rather than data.
  - SPX via OptionMetrics is optional [WRDS] and not needed for the core paper.
- **Baselines:**
  - Open code exists for NTBN (pfhedge), 2605.21696, 2512.12420 and 2504.05521.
  - The other published hedgers need re-implementation, which is the main time cost.
- **Compute:** about 8 hedgers × 4+ windows × 2 underlyings × 5 seeds of small MLP/LSTM/TD3 models. This fits one consumer GPU in about 1–2 weeks of wall-clock. SPA and bootstrap power simulations run on CPU.
- **Effort:** about 5 person-months. Data pipeline and inverse-option P&L about 2; re-implementations about 1.5; testing and power about 1; writing about 0.5.
- **Skills gap:**
  - The stationary/block bootstrap, SPA/RC and power simulation under dependence (learnable).
  - Inverse-option (coin-margined) hedging P&L.
  - Leakage-safe walk-forward tuning of the classical bands.
  - No deep theory is needed.
- **Feasibility score: 4/5.** It drops to 3/5 if free historical Deribit quotes for expired options turn out to be sparse.

## Venue fit
- **NeurIPS Datasets & Benchmarks** is the best fit if the benchmark is rebuildable and the power result is striking. D&B tracks reward reality-check and negative results.
- **KDD/CIKM resource or applied tracks** as alternatives.
- **ACM ICAIF** is the safe fallback, and the hedging literature already clusters there (FNUG and the diffusion-surface hedging paper at ICAIF 2026).

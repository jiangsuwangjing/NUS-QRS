# portfolio-cross-paradigm-bench — Novelty screening

**Idea:** A fair benchmark of DFL vs. DRL vs. classical portfolios, with costs and statistical tests, on free data.

**Clarification.** The benchmark would compare four families under one protocol:
- **Decision-focused / optimization-layer methods:** SPO+, DFL through MV/GMV layers, E2E covariance learning.
- **Direct end-to-end policies:** Sharpe- or utility-loss networks.
- **Model-free DRL:** PPO/SAC/EIIE-style agents.
- **Strong classical baselines:** 1/N, GMV with Ledoit–Wolf, risk parity, momentum, MVO.

The protocol would fix:
- survivorship-light free universes;
- rolling, regime-stratified splits;
- realistic costs;
- several mandates;
- many seeds;
- multiplicity-aware statistics (Ledoit–Wolf Sharpe tests, model confidence set, deflated Sharpe).

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(benchmark OR "comparative study" OR "systematic comparison" OR "horse race") AND portfolio AND "reinforcement learning" AND ("mean-variance" OR "decision-focused" OR "end-to-end" OR "equal weight*" OR "1/N")` | 15 | 2 (2602.17098 DRL vs MVO; 2612.04137 active-weight RL vs MVO) |
| 2 | arXiv API (sort=submittedDate) | `(TradeMaster OR PRUDEX OR FinRL OR "portfolio benchmark" OR "benchmark suite") AND portfolio AND (evaluation OR benchmark)` | 22 | 4 (2302.00586 PRUDEX-Compass; 2504.02281 FinRL Contests; 2603.21330 FinRL-X; 2603.29086 impact for RL envs) |
| 3 | OpenAlex (from 2024-01-01) | benchmark decision-focused learning reinforcement learning classical portfolio strategies transaction costs statistical tests reproducible | 725 (top 15) | 1 (DRL vs 1/N thesis, Turku 2025). 0 DFL benchmarks |
| 4 | OpenAlex (from 2025-06-01) | portfolio management benchmark deep learning reinforcement learning datasets evaluation protocol | 3679 (top 15) | 1 (**Unstable Gains: multiplicity-aware evaluation of financial DRL**, JFDS 2026) |
| 5 | arXiv API (sort=submittedDate) | `("end-to-end" OR "decision-focused" OR "predict-then-optimize" OR "deep learning") AND portfolio AND ("1/N" OR "equal weight*" OR "naive diversification") AND ("transaction cost*" OR "Sharpe ratio test" OR "multiple testing" OR Ledoit)` | 4 | 2 (2607.00475 E2E policies vs simple rules on futures; 2605.28853) |
| 6 | WebSearch (NeurIPS D&B) | NeurIPS datasets and benchmarks portfolio management benchmark reinforcement learning end-to-end optimization classical baselines transaction costs TradeMaster OR "portfolio benchmark" 2025 2026 | 10 | 4 (TradeMaster, NeurIPS 2023 D&B; **QuantBench 2504.18600**; FinWorld, KDD 2026; PortBench 2605.27887, LLM-only) |
| 7 | arXiv API | `ti:"Unstable Gains" OR (multiplicity AND "reinforcement learning" AND financ*)` and `"Decision by Supervised Learning"` | 86 / 4 | 1 (2503.13544 DSL, CIKM'25 workshop) |
| 8 | arXiv API | `(ti:benchmark OR ti:benchmarking OR ti:"empirical comparison" OR ti:comparative OR ti:evaluation) AND ("end-to-end" OR "decision-focused" OR "predict-then-optimize") AND portfolio` | 6 | 0 (all LLM-agent benchmarks) |
| 9 | Semantic Scholar | benchmark decision-focused learning versus deep reinforcement learning portfolio optimization | — | timed out (HTTP 429 retries); skipped |
| 10 | OpenAlex abstract checks | Sahu & Bhandari DRL vs classical by market-efficiency regime (Discover AI 2026); Gollart & Okhrin RL vs theoretical optimum (Annals OR 2025) | 2 | 2 (partial overlaps: DRL vs classical only) |

The Phase 1 landscape already lists PRUDEX-Compass, FinRL Contests, 2306.10950 and PyEPO / JAIR DFL benchmarks, all generic or RL-only. These were not re-searched beyond the queries above.

## Citation traversal
- **QuantBench (2504.18600)**
  - Covers factor mining, modelling, "end-to-end modeling", portfolio optimization and execution. Its portfolio stage names MVO and "deep learning models [that] directly generate portfolio allocations".
  - Forward (9): Quant-Arena (LLM agents); FactorBench (portfolio-aware factor mining); AlphaEval (KDD 2026); MARS (AAAI 2026, multi-agent RL PM); DeepFund (NeurIPS 2025, live LLM fund benchmark).
  - No DFL-vs-DRL-vs-classical benchmark among its citers.
- **Unstable Gains (JFDS 2026, DOI 10.1016/j.jfds.2026.100205)**
  - Backward (28): Deflated Sharpe Ratio (JPM 2014); DRL reproducibility (2017); overfitting in DRL; EIIE; POE portfolio environment for FinRL; DRL+MPT (ESWA 2023).
  - Forward (2): CapRL (LNCS 2026); an SSRN study on leakage and selection instability in retail ML equity portfolios.
  - Multiplicity-aware evaluation exists for DRL only, with no DFL or classical arm as a paradigm. Nothing closer.
- **PRUDEX-Compass (2302.00586):** covered in the Phase 1 landscape. It evaluates 8 FinRL methods on 6 axes and is RL-only.

## Closest prior work
1. [QuantBench: Benchmarking AI Methods for Quantitative Investment](https://arxiv.org/abs/2504.18600) (arXiv preprint, 2025; Wang et al.).
   - What it does: an industrial-grade full-pipeline benchmark, including end-to-end allocation models and portfolio optimization.
   - How it differs: no decision-focused optimization-layer methods, and no multiplicity-aware DFL-vs-DRL-vs-classical comparison. Its focus is the signal pipeline on Chinese/US stock data.
2. [Unstable Gains: Multiplicity-Aware Evaluation of Financial Deep Reinforcement Learning](https://doi.org/10.1016/j.jfds.2026.100205) (J. Finance and Data Science, 2026; Grądzki).
   - What it does: shows that DRL Sharpe ratios vary widely across seeds, and that leaderboard gaps vanish under permutation tests, FWER control and the deflated Sharpe ratio.
   - How it differs: DRL only, with no DFL or E2E-layer methods and no multi-mandate protocol. It supplies exactly the statistical toolkit this benchmark would adopt.
3. [PRUDEX-Compass: Towards Systematic Evaluation of Reinforcement Learning in Financial Markets](https://arxiv.org/abs/2302.00586) (arXiv preprint, 2023; Sun, Qin, Wang, An).
   - What it does: 6 axes and 17 measures for evaluating 8 FinRL methods on 4 markets, with a released portfolio environment.
   - How it differs: RL-only, and classical and DFL methods are not first-class arms.
4. [Deep Reinforcement Learning for Optimal Portfolio Allocation: A Comparative Study with Mean-Variance Optimization](https://arxiv.org/abs/2602.17098) (ICAPS 2023 FinPlan workshop; arXiv 2026; Sood, Papasotiriou, Vaiciulis, Balch).
   - What it does: a careful DRL-vs-MVO comparison with practical adjustments for both.
   - How it differs: two paradigms only, a single universe, no DFL, a workshop paper.
5. [End-to-End Parametric Portfolio Policies for Cross-Asset Futures Timing: When Do AI Models Beat Simple Rules?](https://arxiv.org/abs/2607.00475) (arXiv preprint, 2026; Pollok & Robik).
   - What it does: Sharpe-loss E2E policies vs. 1/N, risk parity and TSMOM on 16 CME futures. Rankings change once costs are applied.
   - How it differs: no DRL and no DFL, one asset class.

Also related:
- [Benchmarking DRL and classical models for portfolio optimization across market efficiency regimes](https://doi.org/10.1007/s44163-026-01869-x) (Discover AI, 2026): Nifty 50, DRL vs. 6 classical strategies.
- *TradeMaster: A Holistic Quantitative Trading Platform Empowered by Reinforcement Learning* (NeurIPS 2023 Datasets & Benchmarks; title and venue from the NeurIPS proceedings search result, authors not verified): an RL platform.
- [Smart Predict-then-Optimize in Real Markets](https://arxiv.org/abs/2601.04062) (arXiv preprint, 2026): DFL vs. PtO only.

## Delta statement
No benchmark found puts all four families (optimization-layer DFL, direct E2E policies, model-free DRL, strong classical baselines) under one protocol with:
- free, survivorship-light universes;
- several mandates;
- rolling and regime-stratified splits;
- cost-in-the-loop evaluation;
- seed distributions with multiplicity-aware tests.

So no one can yet say "which paradigm wins net of costs, under which mandate and regime".

## Verdict: NOVEL (medium)
- **The specific cross-paradigm gap is real:** each neighbour covers one or two paradigms.
  - RL-only: PRUDEX, TradeMaster, FinRL Contests, Unstable Gains.
  - DRL vs. MVO: Sood et al.; Sahu & Bhandari.
  - E2E vs. rules: 2607.00475.
  - DFL vs. PtO: 2601.04062.
  - Pipeline-level, without DFL: QuantBench.
- **Novelty is still medium, not high:**
  - benchmark papers are judged on rigor and on surprising findings;
  - the statistical methodology is borrowed (Unstable Gains, deflated Sharpe);
  - QuantBench or FinWorld could add a DFL arm at any time.
- **Sharper version:** *"A pre-registered, multi-mandate (long-only / long-short / cardinality / turnover-capped), regime-stratified benchmark in which performance is reported as a distribution over seeds and hyperparameter draws, with model-confidence-set and deflated-Sharpe tests. The headline question: does decision-focused training beat (a) cost-aware direct policies and (b) 1/N and Ledoit–Wolf GMV net of costs, and in which regimes?"* This is the version to pursue. The pre-registration plus mandate axis is what no neighbour has.

## Feasibility
- **Data (all free):**
  - [Ken French data library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html): 10/30/49 industry and 25/100 size–B/M portfolios. Survivorship-free and back to 1926.
  - Liquid ETFs from Yahoo/Stooq [link not checked].
  - Crypto top-N daily bars [link not checked].
  - [Qlib](https://github.com/microsoft/qlib) CSI300 for single stocks.
  - DFL baselines from [PyEPO](https://github.com/khalil-research/PyEPO) [link not checked]; DRL baselines from FinRL.
- **[WRDS]:** only for a survivorship-free US single-stock universe. This is optional; omitting it is defensible if stated.
- **Compute:** 10 methods × 4 universes × 4 mandates × ~10 seeds × rolling windows. That is a few GPU-weeks on one consumer GPU if the models stay small. Budget scope carefully.
- **Effort:** ~5–6 person-months, mostly engineering and careful protocol design.
- **Skills gap:** low on the ML side. Statistical testing (Ledoit–Wolf Sharpe test, MCS, DSR) is learnable, and the CFA L1 and risk-internship background fits.
- **Feasibility score: 4/5.**

## Venue fit
- **NeurIPS Datasets & Benchmarks** is the strongest fit for a rigorous, pre-registered resource. TradeMaster is the venue precedent.
- **KDD (ADS or benchmark-style), CIKM resource track or ICAIF** are safer alternatives.
- A negative headline (e.g. "net of costs, few learned methods beat Ledoit–Wolf GMV outside specific regimes") is publishable if the protocol is airtight.

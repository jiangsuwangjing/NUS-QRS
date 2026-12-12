# Which Paradigm Wins Net of Costs? A Pre-Registered, Multi-Mandate Benchmark of Decision-Focused, End-to-End, Deep-RL and Classical Portfolios

**One-line pitch:** One frozen protocol (survivorship-light free universes, rolling regime-stratified splits, cost-in-the-loop evaluation, four investment mandates, seed and hyperparameter distributions, MCS / SPA / deflated-Sharpe inference) that finally answers "does decision-focused or RL training beat 1/N and Ledoit–Wolf GMV *net of costs*, under which mandate and in which regime?"

**Area(s):** Portfolio construction and decision-focused learning (DFL); statistics/methods (backtest inference)
**Contribution type:** (d) benchmark / dataset / resource + (f) evaluation / negative-result audit

**Target venues + 2027 deadlines:**
- **NeurIPS 2027 Evaluations & Datasets track** (renamed from Datasets & Benchmarks in 2026; it explicitly treats evaluation as a scientific object). 2027 TBA, expect ~early May 2027 (NeurIPS 2026 E&D: abstract 4 May, paper 6 May 2026, aligned with the main track, per neurips.cc/Conferences/2026/CallForEvaluationsDatasets search result 2026-12-12). Primary target.
- **KDD 2027 Datasets & Benchmarks track, cycle 2:** abstract **18 Jan 2027**, paper **25 Jan 2027** (AoE; verified 2026-12-12 on kdd2027.kdd.org/datasets-and-benchmarks-track-call-for-papers/). Too early for the full study; **KDD 2028 cycle 1** (2028 TBA, expect ~late July 2027) is the realistic KDD slot.
- **ACM ICAIF 2027:** 2027 TBA, expect ~early August 2027 (ICAIF 2026 deadline was 2 Aug, extended to 9 Aug 2026, per the 01 deep dive). Safest fallback; finance-literate reviewers.
- **CIKM 2027** resource/applied track: 2027 TBA, expect ~mid/late May 2027.

## Problem & motivation
**Finance.** Practitioners must choose between four families of learned or classical allocation methods: (i) optimization-layer / decision-focused models that train a predictor *through* a mean-variance or minimum-variance problem (SPO+, cvxpylayers DFL, end-to-end covariance learning); (ii) direct end-to-end policies that map features to weights and maximise a Sharpe- or utility-type loss; (iii) model-free deep RL (PPO/SAC/EIIE-style agents); (iv) classical rules (1/N, Ledoit–Wolf GMV, risk parity, momentum, plug-in MVO). The classical literature has a famous warning: out of sample, 1/N is hard to beat once estimation error is counted ([DeMiguel, Garlappi & Uppal, RFS 2009](https://doi.org/10.1093/rfs/hhm075)). Recent ML evidence repeats it piecemeal: DRL agents do not significantly beat 1/N ([Kruthof & Müller, FRL 2025](https://doi.org/10.1016/j.frl.2025.106866)); seed-to-seed Sharpe variance swamps leaderboard gaps ([Grądzki, JFDS 2026](https://doi.org/10.1016/j.jfds.2026.100205)); E2E rankings flip once costs are applied ([Pollok & Robik 2026](https://arxiv.org/abs/2607.00475)). No study compares all four families on the same data, costs and constraints.

**ML.** DFL is a fast-growing ML topic (JAIR survey and benchmark, [Mandi et al. 2024](https://doi.org/10.1613/jair.1.15320)), but its portfolio papers compare almost only against two-stage predict-then-optimize (PtO) ([Wang & Hasuike 2026](https://arxiv.org/abs/2601.04062)). DRL portfolio papers compare almost only against other RL agents ([PRUDEX-Compass](https://arxiv.org/abs/2302.00586), [TradeMaster, NeurIPS 2023 D&B](https://proceedings.neurips.cc/paper_files/paper/2023/hash/b8f6f7f2ba4137124ac976286eacb611-Abstract-Datasets_and_Benchmarks.html)). So the two communities have never been placed on one leaderboard, and the question "is it better to differentiate through the optimizer, or to learn the policy directly, or neither?" is open. It is also a clean ML question: a controlled comparison of *where structure is injected* (in the loss, the layer, or the reward) for a sequential decision problem with an exact known objective.

## Gap in the literature
- **Benchmarks are single-paradigm.** PRUDEX-Compass (8 RL methods, 6 axes), TradeMaster (15 RL algorithms), FinRL Contests ([2504.02281](https://arxiv.org/abs/2504.02281)) and FinWorld (KDD 2026, [2508.02292](https://arxiv.org/abs/2508.02292)) are RL-centred; no optimization-layer DFL arm. QuantBench ([2504.18600](https://arxiv.org/abs/2504.18600)) covers the whole quant pipeline including "end-to-end" allocation and MVO, but has no DFL/optimization-layer methods, no mandate axis and no multiplicity-aware inference.
- **Comparisons are two-paradigm.** DRL vs MVO ([Sood et al., 2602.17098](https://arxiv.org/abs/2602.17098); [Sahu & Bhandari, Discover AI 2026](https://doi.org/10.1007/s44163-026-01869-x)); DRL vs 1/N ([Kruthof & Müller 2025](https://doi.org/10.1016/j.frl.2025.106866)); E2E vs rules on futures ([2607.00475](https://arxiv.org/abs/2607.00475)); SPO/DFL vs PtO ([2601.04062](https://arxiv.org/abs/2601.04062)).
- **Statistics exist only for DRL.** Unstable Gains applies permutation tests, FWER control and the deflated Sharpe ratio to DRL only.
- **Mandates are ignored.** [Abou Hamad et al. (2612.02021)](https://arxiv.org/abs/2612.02021) show long-only training gives zero direct gradient to most covariance entries and that mandate mismatch raises realised variance by ~30%; yet every benchmark uses one mandate.
- **Costs are bolted on.** A flat fee at backtest time ([2601.04062](https://arxiv.org/abs/2601.04062)) is the norm; costs are rarely in the training loss for all arms equally.

Missing: a single protocol that puts all four families on equal footing (same features, same cost model in training and evaluation, same tuning budget), across mandates and regimes, and reports distributions with multiplicity-aware tests.

## Proposed approach
**Arms (≈12 methods, 4 families), all receiving the same feature set** (past 60/120/252-day returns, realised vol, rolling covariances; optional Fama–French factor returns):
1. *Classical:* 1/N; GMV with Ledoit–Wolf shrinkage ([2004](https://doi.org/10.1016/S0047-259X(03)00096-4)); naive risk parity; 12-1 momentum top-k; plug-in MVO with sample/shrunk moments; PtO-MVO (MSE-trained predictor → MVO).
2. *Optimization-layer DFL:* MVO layer trained with the realised-utility loss via cvxpylayers ([Agrawal et al. 2019](https://arxiv.org/abs/1910.12430)); SPO+ surrogate (PyEPO, [2206.14234](https://arxiv.org/abs/2206.14234)); E2E covariance / GMV learning; DR E2E ([Costa & Iyengar, 2206.05134](https://arxiv.org/abs/2206.05134)) as a stretch arm.
3. *Direct E2E policies:* MLP / small LSTM mapping features to weights through a mandate-specific projection, trained on net-of-cost Sharpe or CRRA utility ([Uysal et al. 2023](https://doi.org/10.1007/s10479-023-05539-4) risk-budgeting E2E as a second arm).
4. *Model-free DRL:* PPO and SAC (Stable-Baselines3) with EIIE-style CNN policy ([Jiang et al. 2017](https://arxiv.org/abs/1706.10059)); reward = log net wealth growth.

**Mandates (the axis no neighbour has):** M1 long-only fully invested; M2 long-short dollar-neutral with gross ≤ 2; M3 long-only with cardinality ≤ k (k = 10); M4 long-only with turnover cap τ per rebalance. Each arm uses the same mandate projection; for DFL arms the mandate enters the optimization layer.

**Cost model (identical in training loss and evaluation):** $c_t = \sum_i \kappa_i |w_{i,t} - w^{-}_{i,t}|$ with $w^{-}$ the drifted pre-trade weight; κ per universe (5 bps industries/ETFs, 10 bps CSI300, 10 bps crypto taker), plus a cost-sweep {0, 5, 10, 25, 50 bps} for rank-flip curves.

**Splits:** expanding-window walk-forward with yearly refits; 1-year validation; test years never touched by tuning. Regimes labelled *ex post for reporting only* (NBER recessions, VIX terciles, high/low cross-sectional dispersion), never used as inputs.

**Fair tuning budget:** every learned arm gets the same number B of hyperparameter draws (e.g. B = 20, random search on validation), and is reported over S = 10 seeds × top-3 configs, so the result is a *distribution* of net Sharpe per (arm, universe, mandate). Classical arms get their own small grids (shrinkage target, lookback) with the same selection rule.

**Inference.**
- Pairwise: Ledoit–Wolf HAC-bootstrap Sharpe-difference test vs 1/N and vs LW-GMV ([Ledoit & Wolf 2008](https://doi.org/10.1016/j.jempfin.2008.03.002)).
- Family-wise: Hansen SPA ([2005](https://doi.org/10.1198/073500105000000063)) / White reality check ([2000](https://doi.org/10.1111/1468-0262.00152)) with the benchmark = best classical rule; Model Confidence Set ([Hansen, Lunde & Nason 2011](https://doi.org/10.3982/ECTA5771)) on net CE-utility losses.
- Selection-corrected: deflated Sharpe ([Bailey & López de Prado 2014](https://doi.org/10.3905/jpm.2014.40.5.094)) with the number of trials = all configs × seeds actually tried (logged).
- Paradigm-level effect: mixed model $\text{SR}_{a,u,m,s} = \mu + \beta_{\text{family}(a)} + \gamma_{u} + \delta_{m} + (\beta\delta)_{\text{family},m} + \varepsilon$, to answer "does the family effect depend on the mandate?" directly.

**Pre-registration.** Freeze arms, grids, metrics, tests and the hold-out period (2023-01 to 2026-12) in a public OSF/GitHub tag *before* any test-period run.

**Deliverable:** `pf-bench` (pip package: data loaders, cost-aware gym + differentiable env, mandate projections, the arms, the stats suite) + leaderboard + all per-seed return series.

## Why this should work
- The benchmark is well-posed: the objective (net utility) is known exactly, the data are public and survivorship-free (Ken French), and all methods exist in open code (PyEPO, cvxpylayers, SB3).
- Preliminary evidence that the answer is *interesting*, not obvious: 1/N wins against DRL in several studies; DFL beats PtO in others; mandates change what DFL learns (2612.02021); costs flip E2E rankings (2607.00475). The interaction "family × mandate × cost" is untested, so either outcome (a learned family robustly wins in some cell, or nothing beats LW-GMV net of costs) is a publishable finding.
- The statistics are mature econometrics; the novelty is applying them uniformly across ML paradigms, which ML venues rarely see.

## Novelty delta
| Work | Paradigms covered | Classical baselines | Mandates | Costs in training | Seeds / multiplicity stats | Free, survivorship-light data |
|---|---|---|---|---|---|---|
| QuantBench (2504.18600) | ML pipeline, E2E alloc., MVO; no DFL layer, RL marginal | some | 1 | no | no | partly (CN/US stocks) |
| Unstable Gains (JFDS 2026) | DRL only | 1/N-type benchmarks | 1 | reward only | **yes** (perm., FWER, DSR) | equities |
| Kruthof & Müller (FRL 2025) | DRL (SAC) vs 1/N | 1/N + low-turnover rules | 1 | no (0.1% at evaluation) | many datasets, no seed/multiplicity correction [from abstract] | 7 equity datasets |
| PRUDEX-Compass / TradeMaster | DRL only | few | 1 | reward only | partial (6 axes) | survivor lists |
| Sood et al. (2602.17098) | DRL vs MVO | MVO | 1 | yes | limited | single universe |
| Pollok & Robik (2607.00475) | E2E vs rules | 1/N, RP, TSMOM | 1 | yes | limited | 16 futures |
| **This work** | **DFL-layer + E2E + DRL + classical** | **6 rules incl. LW-GMV** | **4** | **all arms, same model** | **seeds × configs; SPA, MCS, DSR, mixed model** | **4 universes, pre-registered** |

## Data
| Dataset | Use | Access / licence | Link check |
|---|---|---|---|
| [Ken French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html): 49 industries daily (`49_Industry_Portfolios_daily_CSV.zip`), 100 size×BM daily, FF factors daily | U1/U2: survivorship-free, 1963–2026, core universes | Free, academic use | link checked 2026-12-12: OK (page and both zip files HTTP 200, 4.2 MB / 15.8 MB) |
| Liquid multi-asset ETFs (~20: equity, bond, commodity, REIT) via Yahoo chart API (`yfinance`) | U3: multi-asset, 2007–2026 | Free; unofficial API, Yahoo ToS; re-download script only, no redistribution | link checked 2026-12-12: OK (query1.finance.yahoo.com chart endpoint returns JSON). [Stooq](https://stooq.com/db/h/) fallback: FAIL for scripted download (JavaScript bot check), manual only |
| CSI300 point-in-time constituents + daily bars, Qlib format, [chenditc/investment_data](https://github.com/chenditc/investment_data/releases) | U4: single stocks with PIT index membership (survivorship-light) | Free, open repo; [Qlib](https://github.com/microsoft/qlib) MIT | link checked 2026-12-12: OK (latest release tag 2026-12-12; Qlib repo HTTP 200) |
| [Binance public data](https://data.binance.vision/) spot daily klines, top-20 by trailing volume, rebuilt monthly | U5 (optional): crypto, 2018–2026, 24/7, high cost | Free | link checked 2026-12-12: OK (BTCUSDT 1d monthly zip downloaded, 2.2 KB). Delisted pairs partly missing → "survivorship-light", stated |
| [FRED](https://fred.stlouisfed.org/) T-bill (DTB3), VIX (VIXCLS), USREC | risk-free rate, regime labels (reporting only) | Free | link checked 2026-12-12: OK (fred.stlouisfed.org HTTP 200) |
| Code: [PyEPO](https://github.com/khalil-research/PyEPO), [cvxpylayers](https://github.com/cvxgrp/cvxpylayers), [FinRL](https://github.com/AI4Finance-Foundation/FinRL), [TradeMaster](https://github.com/TradeMaster-NTU/TradeMaster) | arm implementations | open source | link checked 2026-12-12: OK (all HTTP 200) |

**[WRDS]:** only for an optional CRSP survivorship-free US single-stock universe (top-500 by cap). Not needed for the core paper; state the omission.

## Experiments & evaluation
- **Grid:** ~12 arms × 4 universes (U1–U4; U5 optional) × 4 mandates × 10 seeds × top-3 configs, walk-forward yearly refits. Classical arms are near-free; DFL/E2E/DRL arms dominate compute.
- **Metrics (all net of costs):** annualised Sharpe, CRRA certainty-equivalent (γ = 1, 5), max drawdown, CVaR 5%, turnover, effective N, mandate-violation rate (should be 0), training cost (GPU-hours). Also *gross* metrics, to show rank flips.
- **Tests:** described above (LW Sharpe-difference, SPA/RC, MCS at 90%, DSR with logged trial counts, mixed model with family × mandate interaction). Per-cell p-values corrected with Benjamini–Hochberg over the (universe × mandate) cells.
- **Leakage / look-ahead safeguards:** features use data ≤ t−1 close; trades at t close (or t+1 open as a robustness check); covariance windows strictly backward; CSI300 universe uses PIT constituents; regime labels never fed to models; test period sealed by pre-registration; hyperparameters chosen only on validation; one shared data-loader with unit tests that shift-by-one assertions fail if future data leak.
- **Splits:** train ≥ 10 years before first test year for U1/U2 (tests 1990–2026 decade-by-decade); U3 tests 2012–2026; U4 tests 2015–2026; final sealed hold-out 2023–2026 for all.
- **Ablations:** (a) costs in training vs evaluation only, per family; (b) same arm trained under M1 and deployed under M2 (mandate mismatch, extending 2612.02021 across families); (c) tuning budget B ∈ {5, 20, 50} to show how "wins" grow with search effort (and how DSR penalises them).

## Expected results & what would count as failure
**Expected:** On U1/U2 net of 5–10 bps, few learned arms beat LW-GMV in the MCS; DFL beats PtO but not LW-GMV in long-only; DRL has the widest seed spread and the worst deflated Sharpe; E2E policies with costs in the loss are the strongest learned family in turnover-capped mandates; family rankings change across mandates (significant family × mandate interaction). Any of these, confirmed or refuted with tests, is a finding.
**Failure:** (i) the protocol cannot separate arms at all (all CIs overlap, MCS includes everything) *and* the power analysis shows it never could — then the paper becomes a power/negative note (still ICAIF-able, weaker for NeurIPS); (ii) reviewers judge the DFL/DRL implementations weak (straw-man) — mitigated by reproducing published numbers first; (iii) compute forces cutting below 3 universes × 3 mandates.

## Risks & mitigations
| Risk | Mitigation |
|---|---|
| Straw-man implementations | Reproduce one headline number from each family's source paper (2601.04062 ETF setup, EIIE crypto, Uysal risk-budgeting) before running the benchmark; invite original authors' configs. |
| Scoop: QuantBench/FinWorld add a DFL arm | Move fast; the mandate axis + pre-registration + multiplicity stats are the defensible delta; release code early on arXiv. |
| "Just a benchmark, no insight" | Lead with the mixed-model family × mandate result and the cost-sweep rank-flip curves; add the tuning-budget ablation. |
| Compute blow-up | Small models (≤100k params), 49 industries rather than 500 stocks for DFL layers; DRL limited to PPO+SAC; GPU-vectorised envs. |
| Low power over ~15 test years | Report power (minimum detectable Sharpe difference) per cell; pool via the mixed model; use daily returns. |
| Yahoo API breaks | Ken French universes are the core; ETF universe is replaceable by FRED/Ken French factor portfolios. |

## Compute & timeline
Compute: DFL layer solves on 49 assets are ~ms each; one DFL arm × one universe × one mandate × 10 seeds ≈ 1–2 GPU-hours; DRL ≈ 2–4 GPU-hours. Full grid ≈ 12 × 4 × 4 × 10 ≈ 1,900 runs → ~2–3 GPU-weeks on one consumer GPU; fits a 9-month plan with free cloud credits as buffer.
- **M1 (Jan 2027):** data loaders (Ken French, Qlib CSI300, Yahoo ETFs), cost model, mandate projections, classical arms; reproduce DeMiguel-style 1/N vs MVO table.
- **M2 (Feb):** DFL arms (PyEPO SPO+, cvxpylayers MVO/GMV); reproduce 2601.04062-style DFL > PtO.
- **M3 (Mar):** E2E policy arms + DRL arms (SB3 PPO/SAC, EIIE); reproduction checks.
- **M4 (Apr):** stats suite (LW test, SPA, MCS, DSR, mixed model) with unit tests on synthetic returns; write pre-registration; tag release.
- **M5 (May):** full grid on U1/U2 → first submittable result; NeurIPS 2027 E&D submission if ready (~early May; tight) else continue.
- **M6 (Jun):** U3/U4, ablations (costs-in-loss, mandate mismatch, budget).
- **M7 (Jul):** sealed hold-out run; writing; **ICAIF 2027 (~Aug)** submission.
- **M8–9 (Aug–Sep):** extend, polish leaderboard; KDD 2028 cycle 1 D&B as alternative.

## Skills to learn + reading list
Skills: cvxpylayers / differentiable QP; SB3 RL training hygiene; HAC/bootstrapped Sharpe tests, SPA and MCS (R `MCS` or Python `arch`); pre-registration practice.
1. DeMiguel, Garlappi & Uppal, *Optimal Versus Naive Diversification* (RFS 2009) — the 1/N bar.
2. Ledoit & Wolf, *A well-conditioned estimator for large-dimensional covariance matrices* (JMVA 2004) and *Robust performance hypothesis testing with the Sharpe ratio* (JEF 2008).
3. Mandi et al., *Decision-Focused Learning: Foundations, State of the Art, Benchmark and Future Opportunities* (JAIR 2024), §§2–4.
4. Agrawal et al., *Differentiable Convex Optimization Layers* (NeurIPS 2019) + PyEPO paper (2206.14234).
5. Wang & Hasuike, SPO in real markets (2601.04062) and Abou Hamad et al. (2612.02021).
6. Jiang, Xu & Liang, EIIE (1706.10059); PRUDEX-Compass (2302.00586).
7. Grądzki, *Unstable Gains* (JFDS 2026) and Bailey & López de Prado, *Deflated Sharpe Ratio* (JPM 2014).
8. Hansen, SPA (JBES 2005); Hansen, Lunde & Nason, MCS (Econometrica 2011).
9. Pollok & Robik (2607.00475) for cost-aware E2E evaluation.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | Cross-paradigm + mandate + multiplicity combination is new, but each ingredient and the statistics are borrowed; "novelty: medium". |
| Significance | 4 | Settles a practitioner-relevant question and unifies two ML communities (DFL, financial RL); reusable leaderboard. |
| Feasibility (×1.5) | 4 | All data free and checked; all arms have open code; compute ~2–3 GPU-weeks; mostly engineering. |
| Venue fit | 4 | NeurIPS E&D / KDD D&B / ICAIF are natural benchmark homes (TradeMaster precedent). |
| Risk (higher = lower) | 3 | Straw-man critique and scoop risk from QuantBench/FinWorld; possible "nothing is significant" outcome. |
| Time to first result | 4 | Classical + DFL arms on Ken French industries in ~2 months. |
| **Weighted total** | **3×2 + 4 + 4×1.5 + 4 + 3 + 4 = 27.0 / 37.5** | |

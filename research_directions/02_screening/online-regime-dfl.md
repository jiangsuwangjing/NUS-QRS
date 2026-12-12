# online-regime-dfl — Novelty screening

**Idea:** Online DFL with a regime-adaptive learning rate or mixture of experts, for portfolios.

**Clarification.** A return/covariance predictor feeds a portfolio optimization layer (MV/GMV). The predictor is updated online, after each rebalance, on the realized decision loss rather than retrained offline on a fixed split. Adaptivity to regime shifts comes from one of two mechanisms:
- an adaptive step size (dynamic-regret style), or
- a gated mixture of regime experts.

Benchmarks are rolling retraining, OLPS algorithms and offline DFL.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("decision-focused" OR "predict-then-optimize" OR "end-to-end" OR "contextual optimization") AND (online OR "non-stationary" OR nonstationary OR regime OR "distribution shift" OR drift) AND portfolio` | 19 | 3 (2601.04062 offline SPO; DeePM regime-robust E2E; 2602.01877 autocorrelated OVE). None is online DFL |
| 2 | OpenAlex forward citations of Online DFL (2505.13564) | all 10 citers | 10 | 3 generic (BOCO 2511.20413; IGT-OMD 2605.12693, NeurIPS 2026; DFL TutORial). 0 portfolio |
| 3 | arXiv API | `("mixture of experts" OR "regime-switching" OR "regime-aware" OR "regime-adaptive") AND portfolio AND ("end-to-end" OR "decision-focused" OR differentiable OR "Sharpe ratio loss")` | 18 | 0 (stochastic-control regime switching only) |
| 4 | arXiv API (sort=submittedDate) | `("online learning" OR "continual learning" OR "test-time adaptation" OR "online gradient") AND portfolio AND ("decision-focused" OR "end-to-end" OR "predict-then-optimize" OR "neural network") AND (regret OR "concept drift" OR "non-stationary")` | 1 | 0 (2301.00790, tabular online learning) |
| 5 | OpenAlex (from 2025-06-01) | online decision-focused learning portfolio optimization regime shift adaptive | 5955 (top 15) | 2 (**ReCAP, KDD 2026**; PortRSMs, JRFM 2025) |
| 6 | WebSearch-OpenReview | site:openreview.net online decision-focused learning portfolio non-stationary regret mean-variance OR "online portfolio" predict-then-optimize | 10 | 1 (2505.13564 only; no portfolio version) |
| 7 | arXiv API (sort=submittedDate) | `(online OR sequential) AND ("contextual optimization" OR "decision-focused" OR "smart predict" OR "SPO+") AND (portfolio OR asset OR investment)` | 4 | 0 (solvers; multistage DF forecasting 2405.14719, energy) |
| 8 | arXiv API (sharper version) | `("switching cost*" OR "movement cost*" OR "smoothed online convex optimization" OR "transaction cost*") AND ("decision-focused" OR "predict-then-optimize" OR "learned predictions" OR "untrusted predictions" OR "machine-learned advice") AND (online OR regret)` | 3 | 0 (capacity scaling, carbon-aware scaling) |
| 9 | OpenAlex (from 2024-01-01, sharper version) | online portfolio selection with machine-learned predictions regret transaction costs decision-focused | 131 (top 12) | 2 (**Online Portfolio Selection with ML Predictions, NeurIPS 2025**; 2611.04826 safe portfolio learning from untrusted predictions) |
| 10 | OpenAlex (from 2023-01-01) / BOCO follow-up | Bayesian contextual optimization (2609.27534) abstract check | 1 | 0 portfolio |

(Semantic Scholar was not queried for this candidate.)

## Citation traversal
- **Online Decision-Focused Learning (2505.13564; ICLR 2026 per the Phase 1 landscape)**
  - Backward (72 refs): OCO classics (*Online convex programming and generalized infinitesimal gradient ascent*, ICML 2003; *Introduction to Online Convex Optimization*, 2016; *Adaptive Online Learning in Dynamic Environments*, NeurIPS 2018); SPO (Mgmt Sci); *Online portfolio selection: A survey* (ACM CSUR 2014). OLPS is cited as motivation but is not an experiment; the experiment is knapsack.
  - Forward (10): BOCO; IGT-OMD (delayed-feedback online DFL, NeurIPS 2026); FedRSPO+; conformal switching thresholds for PtO (PMLR 2026); a data-centre scheduling application; Jacobian rank collapse.
  - **No portfolio application.**
- **ReCAP, Regime-Adaptive Continual Learning for Portfolio Management (KDD 2026, DOI 10.1145/3770855.3817620)**
  - Backward (52): EIIE; DeepTrader; *Commission fee is not enough* (AAAI 2021); continual-RL reviews; OLPS classics (multiplicative updates, Newton, OLMAR, universal portfolios with transaction costs).
  - Forward (5): AllocFlow (2611.19937); *When Drift Does Not Warrant Retraining* (ICAIF 2026, adaptation vs. retraining); HQNN-CL; an agentic-trading survey.
  - None does online DFL through an optimization layer.

## Closest prior work
1. [Online Decision-Focused Learning](https://arxiv.org/abs/2505.13564) (arXiv preprint 2025; ICLR 2026 per the Phase 1 landscape; Capitaine, Haddouche, Moulines, Jordan, Boursier, Durmus).
   - What it does: the first online DFL algorithms (regularized and perturbed) with static and dynamic regret bounds for evolving objectives.
   - How it differs: knapsack experiments only. No portfolio, no turnover or switching costs, no regime gating.
2. [Regime-Adaptive Continual Learning for Portfolio Management (ReCAP)](https://doi.org/10.1145/3770855.3817620) (KDD 2026; Pan et al.).
   - What it does: regime detection, then a library of regime-specific policy vectors. A **regime gate** combines them during continual trading; only the gate and the current regime's vector are updated.
   - How it differs: a policy-learning approach (EIIE/RL lineage), with no optimization layer, no decision-focused predictor and no regret analysis. It already takes the "regime mixture-of-experts + online" portfolio slot at an A* venue.
3. [Online Portfolio Selection with ML Predictions](https://doi.org/10.52202/085713-2762) (NeurIPS 2025; Zhang, Zhao, Zomaya).
   - What it does: learning-augmented OLPS. The RAM portfolio provably captures a fraction of hindsight wealth with perfect forecasts while staying robust to adversarial ones.
   - How it differs: predictions come from an external model and are not trained decision-focused online.
4. [IGT-OMD: Implicit Gradient Transport for Decision-Focused Learning under Delayed Feedback](https://arxiv.org/abs/2605.12693) (NeurIPS 2026; Amoh, Parker, Marrero).
   - What it does: online DFL with delayed outcomes and sublinear regret for delayed bilevel optimization.
   - How it differs: tested on LQR, shortest-path and optimal transport, not portfolios. Holding-period delay in portfolios is an exact fit, but it is not tested.
5. [BOCO: Bayesian Online Contextual Optimization for Decision-Focused Online Learning](https://arxiv.org/abs/2511.20413) (arXiv preprint, 2025; Xie, Abdin, Fang).
   - What it does: particle-based decision-focused posteriors for evolving environments.
   - How it differs: knapsack and energy experiments, no portfolios.

Also related: [Safe Portfolio Learning from Untrusted Predictions](https://arxiv.org/abs/2611.04826) (arXiv preprint, 2026), with switching-regret certificates under delay for a Safe/Follow/Reverse controller. It is not DFL.

## Delta statement
No paper found updates a portfolio predictor online *through* a MV/GMV optimization layer on the realized decision loss. None does so with regret measured against a turnover-aware comparator, with feedback delayed by the holding period, or against both OLPS (RAM, universal portfolios) and regime-gated continual learning (ReCAP).

## Verdict: INCREMENTAL
- **Every ingredient exists:**
  - generic online DFL with regret (ICLR 2026), Bayesian (BOCO) and delayed (NeurIPS 2026) variants;
  - regime-gated continual portfolio learning at KDD 2026 (ReCAP);
  - learning-augmented OLPS at NeurIPS 2025.
- **The plain version is a transfer:** "online DFL + regime MoE on portfolios" would read as an application paper. Reviewers would cite ReCAP for the regime-MoE half.
- **Sharper version (could become NOVEL, medium):** *"Online decision-focused portfolio learning with switching costs and holding-period-delayed feedback: an online DFL algorithm whose regret is measured against a turnover-penalized dynamic comparator (smoothed-OCO style), with IGT-style correction for overlapping-horizon delays, benchmarked against RAM (NeurIPS'25), ReCAP (KDD'26), OLPS and rolling retraining."* Two extra queries (#8, #9) found no DFL work with switching costs.

## Feasibility
- **Data:**
  - [Ken French data library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) industry portfolios (daily or monthly, 1926 onward, many regimes).
  - Standard OLPS datasets (NYSE-O/N, TSE, SP500, DJIA) used in the OLPS literature [links not checked].
  - ETFs and crypto daily bars [links not checked].
  - No WRDS needed.
- **Compute:** small; online updates of a small predictor plus a 10–50-asset QP layer fit one GPU, or even a CPU.
- **Effort:**
  - empirical-first version: ~4 person-months;
  - with a dynamic-regret bound under switching costs: +2–3 months and a theory mentor.
- **Skills gap:** online convex optimization and regret proofs, which are well beyond basic probability. The empirical side is easy.
- **Feasibility score: 3/5.** 4/5 for the empirical-only version, which would only suit ICAIF.

## Venue fit
- **ICAIF** for an empirical-first comparison: online DFL vs. retraining vs. OLPS vs. ReCAP.
- **NeurIPS, ICML or IJCAI** only with the switching-cost and delay regret theory, a natural extension of the ICLR 2026 and NeurIPS 2026 online-DFL papers.
- **KDD** if framed as continual learning, but ReCAP sets the bar there.

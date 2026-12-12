# differentiable-backtester-apg — Novelty screening

**Idea:** Analytic policy gradients through a differentiable, cost-aware backtester as an alternative to portfolio DRL. Clarification: a price-taking investor does not move prices, so the market path is exogenous, and wealth, weights and costs are differentiable functions of the policy's actions. The policy network can therefore be trained by backpropagating realized (or simulated) P&L, including costs, through time. This replaces high-variance model-free policy gradients (PPO, DDPG) and value functions. The paper would compare sample efficiency and robustness against DRL.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("analytic policy gradient" OR "differentiable simulator" OR "differentiable simulation" OR "differentiable environment" OR "backpropagation through time") AND (portfolio OR trading OR hedging OR market)` | 29 (top 20) | 3 (2504.11116 PG-DPO; 2608.15667; 2608.17808, all Pontryagin/BPTT portfolio choice) |
| 2 | arXiv API | `("direct policy optimization" OR "direct policy search" OR "deep policy optimization" OR "policy gradient") AND portfolio AND ("wealth dynamics" OR differentiable OR Pontryagin OR backpropagat*)` | 5 | 4 (2504.11116; 2608.15667; 2412.13101 PG-DPO Merton; 2512.15175) |
| 3 | OpenAlex (from 2023-01-01) | differentiable backtest portfolio policy gradient through wealth dynamics transaction costs compared to deep reinforcement learning | 69 | 2 (**Direct Log-Utility Optimization … Exogenous Market Dynamics**, IJCNN 2026; 2507.01918) |
| 4 | arXiv API | `(exogenous OR "direct utility" OR "log-utility" OR "direct optimization") AND portfolio AND ("reinforcement learning" OR "policy gradient")` | 3 | 2 (2307.07694 DRL sample complexity; 2610.34153 reward alignment) |
| 5 | arXiv API | `ti:"deep learning for portfolio optimization" OR ("Sharpe ratio" AND "directly optimiz*" AND portfolio AND "neural network")` | 1 | 1 (2005.13665 Zhang–Zohren–Roberts, direct Sharpe optimization) |
| 6 | WebSearch-SSRN | site:papers.ssrn.com portfolio "differentiable" backtest "policy" gradient through returns transaction costs neural network versus reinforcement learning | 10 | 3 (**2112.02944 Deep differentiable RL and optimal trading**; 1706.10059 EIIE; 2005.13665) |
| 7 | WebSearch (Google-style) | "Direct Log-Utility Optimization for Portfolio Allocation under Exogenous Market Dynamics" Kurnosau Altahhan | 10 | 0 (no preprint found; abstract read via OpenAlex) |
| 8 | arXiv API (sort=submittedDate) | `("model-based" OR "first-order gradient" OR "pathwise gradient" OR reparameterization) AND portfolio AND ("reinforcement learning" OR policy) AND ("sample efficiency" OR variance OR "transaction cost*")` | 6 | 0 (continuous-time MV RL, not APG) |
| 9 | OpenAlex (from 2025-06-01) | direct policy optimization portfolio price-taker exogenous one-step supervised training instead of reinforcement learning | 285 (top 15) | 3 (IJCNN 2026 paper; DRL vs supervised crypto under costs, Research Square 2026; scenario-context rollout RL, KDD 2026) |
| 10 | arXiv API (sort=submittedDate, sharper version) | `("market impact" OR "price impact") AND (differentiable OR backpropagat* OR pathwise) AND (portfolio OR "multi-asset" OR execution) AND (policy OR "neural network")` | 5 | 0 portfolio-APG-with-impact |
| 11 | arXiv API (sort=submittedDate, sharper version) | `(generative OR diffusion OR "market simulator") AND portfolio AND ("train* policy" OR "policy learning" OR "end-to-end") AND (differentiable OR backpropagat* OR "synthetic paths")` | 7 | 1 (2607.00475 differentiable-Sharpe futures policies) |

(Semantic Scholar was not used for this candidate.)

## Citation traversal
- **Kurnosau & Altahhan, Direct Log-Utility Optimization … (IJCNN 2026, DOI 10.1109/ijcnn69854.2026.11729518)**
  - Backward (27): Moody & Saffell *Learning to trade via direct reinforcement* (IEEE TNN 2001); *Deep Direct RL for Financial Signal Representation and Trading* (TNNLS 2016); EIIE (1706.10059); DeepTrader (AAAI 2021); AlphaStock (KDD 2019); MetaTrader (CIKM 2022); Decision by Supervised Learning (2503.13544).
  - Forward: 0 citers.
  - The backward list shows that "direct" or recurrent RL with backpropagation through a differentiable trading reward is a 25-year-old line.
- **Broda, De Nard & Walker, Dynamic Asset Allocation with Direct Policy Optimization (JRFM 2026, DOI 10.3390/jrfm19110855)**
  - Backward (51): EIIE; Zhang et al. 2020 (JFDS); parametric portfolio policies (RFS 2009); DeepTrader; *High-dimensional multi-period portfolio allocation using DRL* (IREF 2025); *DRL vs MVO comparative study* (2602.17098).
  - Forward: 0.
  - Nothing closer.
- **Jaisson, Deep differentiable RL and optimal trading (2112.02944)**
  - Forward (25): an energy-storage DDRL application (IEEE PESGM 2024); *Safe RL using finite-horizon gradient-based estimation* (ICML 2024); optimal-execution RL theses.
  - No portfolio APG-vs-DRL benchmark beyond the two papers above.

## Closest prior work
1. [Direct Log-Utility Optimization for Portfolio Allocation under Exogenous Market Dynamics](https://doi.org/10.1109/ijcnn69854.2026.11729518) (IJCNN, 2026; Kurnosau & Altahhan).
   - What it does: argues that under price-taker exogenous dynamics, "trajectory rollouts and multi-step credit assignment used by policy-gradient trading agents … provide limited benefit". Trains a long-short policy by backpropagating log-utility on observed returns. Beats AlphaStock/DeepTrader-style RL and DSL baselines, with faster and more stable convergence.
   - How it differs: one-step objective only. No path-dependent costs, no gradient-variance analysis.
2. [Dynamic Asset Allocation with Direct Policy Optimization: Evidence from a US Public-Market Multi-Asset Universe](https://doi.org/10.3390/jrfm19110855) (JRFM, 2026; Broda, De Nard, Walker).
   - What it does: uses the same argument (time separability plus state independent of actions) to collapse multi-period RL into one-period direct policy optimization, "without value functions or policy-gradient rollouts". Walk-forward 2011–2026 on six ETF asset classes, net of 10 bp costs.
   - How it differs: six assets, flat costs, and no DRL head-to-head on sample efficiency.
3. [Deep differentiable reinforcement learning and optimal trading](https://arxiv.org/abs/2112.02944) (arXiv preprint, 2021; Jaisson).
   - What it does: defines "differentiable RL" for known, differentiable reward and transition functions. Finds it "more accurate and stable" than actor-critic for optimal trading with multi-scale alpha signals.
   - How it differs: single asset, known synthetic dynamics, no real-data portfolio backtest.
4. [Deep Learning for Portfolio Optimization](https://arxiv.org/abs/2005.13665) (arXiv preprint 2020; JFDS version per OpenAlex; Zhang, Zohren, Roberts).
   - What it does: an LSTM is trained by directly maximizing the portfolio Sharpe ratio through realized returns, with cost sensitivity analysis.
   - How it differs: no RL comparison framed as APG vs. model-free gradients. Costs are not path-dependent in training.
5. [Breaking the Dimensional Barrier: Pontryagin-Guided Direct Policy Optimization for Continuous-Time Multi-Asset Portfolio Choice](https://arxiv.org/abs/2504.11116) (arXiv preprint, 2025; Huh, Jeon, Koo, Lim).
   - What it does: backpropagation through time (BPTT) through simulated wealth dynamics plus PMP costates, for high-dimensional Merton problems.
   - How it differs: model-based continuous-time simulation, no real-data backtester, no DRL comparison.

Also: [A Deep RL Framework for the Financial Portfolio Management Problem](https://arxiv.org/abs/1706.10059) (arXiv preprint, 2017; Jiang, Xu, Liang). Its "fully exploiting and explicit reward" with commission is already a direct gradient through a cost-aware backtest. [Evaluation of Deep RL Algorithms for Portfolio Optimisation](https://arxiv.org/abs/2307.07694) (arXiv preprint, 2023; Lu) documents the "≈8,000 years of data" sample complexity of model-free DRL.

## Delta statement
The only thing left is narrow. With path-dependent costs (turnover or nonlinear impact), the one-step collapse used by papers 1–2 breaks. A paper could:
- quantify the bias–variance trade-off of full-horizon versus truncated BPTT against PPO/SAC on the same backtester;
- explain *when* multi-step credit assignment matters.

None of the papers above does this systematically.

## Verdict: TAKEN
- **The core idea is published:** backpropagate P&L through a differentiable, cost-aware backtest instead of running model-free DRL, because the market is exogenous. It goes back to direct-reinforcement trading (Moody & Saffell 2001) and EIIE (1706.10059), and to direct Sharpe optimization (2005.13665).
- **Explicit framing as the replacement for policy-gradient DRL:** made in 2026 by Kurnosau & Altahhan (IJCNN 2026, with DRL baselines) and Broda, De Nard & Walker (JRFM 2026).
- **Killing papers:** DOI 10.1109/ijcnn69854.2026.11729518 and DOI 10.3390/jrfm19110855, with 2112.02944 as the general "differentiable RL beats actor-critic" result.
- **Sharper version (INCREMENTAL at best):** *"When does multi-step credit assignment matter in portfolio learning? Truncation-horizon bias–variance analysis of analytic policy gradients under turnover and square-root impact costs, against PPO/SAC on the same differentiable backtester."* Two extra queries (#10, #11) found no direct overlap. This overlaps heavily with `cost-turnover-dfl` and should be merged into it.

## Feasibility
- **Data:**
  - [Ken French data library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) industry portfolios.
  - ETFs (Yahoo/Stooq) [link not checked].
  - Crypto daily bars (exchange public data) [link not checked].
  - No WRDS needed.
- **Compute:** trivial on one GPU. Small MLP or LSTM policies; BPTT over about 250 steps.
- **Effort:** ~3–4 person-months for the sharper version.
- **Skills gap:** low. The RL baselines can come from FinRL or SB3.
- **Feasibility score: 5/5** (engineering). Novelty is the blocker.

## Venue fit
- **ICAIF** is the only realistic venue for the sharper version, as an analysis paper.
- **NeurIPS, ICML or IJCAI** reviewers would see it as known (direct RL / deep hedging lineage) unless a real theoretical result on truncation bias is added.

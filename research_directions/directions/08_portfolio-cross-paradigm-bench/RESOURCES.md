# Resources — Which Paradigm Wins Net of Costs, and Under Which Mandate? A Frozen-Protocol, Power-Planned Benchmark of Decision-Focused, End-to-End, Deep-RL and Classical Portfolios

*Direction 08 of 10. A self-contained resource pack for whoever carries out this direction. Generated 2026-12-13 from
every file written for this idea in Phases 1–7 (landscape, screening, deep dive, review, verification).*

**Pitch.** One frozen protocol puts optimization-layer DFL, direct end-to-end (E2E) policies, deep RL and strong classical rules on the same data, costs and mandates, with date-unit inference and an ex-ante power plan, to answer "does any learned family beat nonlinear-shrinkage GMV net of costs, and does it depend on the mandate?"

**Start here:** [proposal.md](proposal.md) (plan, method, evaluation, timeline) → [review.md](review.md) (what a hostile
reviewer attacked and how the plan changed) → [related_work.md](related_work.md) (annotated closest work) →
[novelty_check.md](novelty_check.md) (search logs you can re-run, Phase 7 citation audit) → [references.bib](references.bib).

Contents: 1. Reading list · 2. Closest prior work · 3. Datasets · 4. Code repositories · 5. Venues and deadlines ·
6. All papers cited in this direction (78) · 7. More papers found while screening this idea (1) · 8. Wider
context · 9. Tools for keeping the literature current · 10. Open checks before starting

## 1. Reading list and skills (in reading order)

Skills: cvxpylayers; SB3; block bootstrap, SPA/MCS (`arch`); Sharpe-difference power analysis.
1. DeMiguel, Garlappi & Uppal (RFS 2009).
2. Ledoit & Wolf, nonlinear shrinkage (AoS 2020) and Sharpe test (JEF 2008).
3. Mandi et al., DFL survey (JAIR 2024) §§2–4; Geng et al., PtO/PnO benchmark (2311.07633).
4. Agrawal et al., cvxpylayers (NeurIPS 2019).
5. Wang & Hasuike, 2601.04062 and 2605.01176; Abou Hamad et al. (2612.02021).
6. Zhang, Cheng & Leung (2606.09420), for constrained-QP benchmarking.
7. Jiang et al., EIIE (1706.10059); Grądzki, *Unstable Gains* (JFDS 2026).
8. Hansen, SPA (JBES 2005); Hansen, Lunde & Nason, MCS (Econometrica 2011); Bailey & López de Prado, DSR (JPM 2014).

## 2. Closest prior work (novelty delta)

These are the papers a reviewer will compare you against. Re-check them for new versions before submitting.

| Work | Paradigms | Strong classical | Mandates | Costs in training | Inference unit / multiplicity | Real market data |
|---|---|---|---|---|---|---|
| Geng et al. 2311.07633 (NeurIPS'24 D&B) | 11 PtO/PnO (DFL) | none | 1 (budget) | no | regret only | 50 Quandl stocks, stylised |
| Zhang et al. 2606.09420 | 15 forecasters → QP (PtO) | decile/QP | constraints, 1 mandate | QP penalty | SMAA; MCS among forecasters only | CRSP 2018–24 |
| Ozechi et al. 2604.24486 | GNN, DRL, Transformer, AE | EW, 60/40, MVO | 1 | no | none | equities/ETFs/bonds |
| QuantBench 2504.18600 | pipeline, E2E, MVO; no DFL | some | 1 | no | none | CN/US stocks |
| Unstable Gains (JFDS 2026) | DRL only | unclear (abstract) | 1 | reward | seeds; perm., FWER, DSR | equities, crypto |
| **This work** | **DFL + E2E + DRL + classical** | **8 incl. NL-GMV, OLMAR** | **3 core + 1** | **all arms, same model** | **dates; 1 primary SPA/mandate; power-planned** | **US + ETFs (+CSI300)** |

## 3. Datasets

Copied from the proposal. "Link checked" notes come from alex's machine (2026-12-12/13); the cloud sandbox could not
open data hosts.

| Dataset | Use | Access / licence | Link check |
|---|---|---|---|
| [Ken French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html): 49 industries daily, 100 size×BM daily, FF factors | US market (+ robustness set) | Free; vintage pinned by hash; script, no redistribution | checked 2026-12-13: zips HTTP 200 (4.18 / 15.8 MB) |
| 12 rule-selected ETFs via Yahoo chart API (`yfinance`) | ETF market, 2007–2026 | Free; unofficial API; Yahoo ToS bars redistribution | checked 2026-12-13: HTTP 200 |
| CSI300 bars + membership, Qlib format, [chenditc/investment_data](https://github.com/chenditc/investment_data/releases) | secondary market | Free; [Qlib](https://github.com/microsoft/qlib) code MIT; data-repo licence to confirm in M1 | release tag 2026-12-12 (575 MB). **Dated membership in `instruments/csi300.txt` not yet verified**; if absent, CSI300 is dropped |
| [FRED](https://fred.stlouisfed.org/) DTB3, VIXCLS, USREC | risk-free; regime labels (reporting only) | Free; FRED terms (VIXCLS is Cboe data); scripts, no redistribution | checked 2026-12-12: OK |
| Code: [cvxpylayers](https://github.com/cvxgrp/cvxpylayers), [PyEPO](https://github.com/khalil-research/PyEPO) (reproduction only), SB3 | arms | open source | checked 2026-12-12: OK |

**[WRDS]:** not needed.

## 4. Code repositories

- https://github.com/chenditc/investment_data — mentioned in proposal.md
- https://github.com/cvxgrp/cvxpylayers — mentioned in proposal.md
- https://github.com/khalil-research/PyEPO — mentioned in 02_screening/portfolio-cross-paradigm-bench.md, proposal.md
- https://github.com/microsoft/qlib — mentioned in 02_screening/portfolio-cross-paradigm-bench.md, proposal.md

## 5. Venues and deadlines

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027 (primary).** 2027 TBA, expect ~early Aug 2027 (ICAIF 2026: 2 Aug, extended to 9 Aug). Its finance-literate reviewers value cost and mandate realism; a protocol-plus-package resource on existing public data fits ICAIF better than a D&B track.
- **NeurIPS 2027 Evaluations & Datasets:** 2027 TBA, expect ~early May 2027 (2026: 6 May). US-only, 2-mandate cut only.
- **KDD 2028 D&B cycle 1** (2028 TBA, expect ~late Jul 2027), after graduation, if a live leaderboard and datasheet are maintained. KDD 2027 D&B cycle 2 (paper 25 Jan 2027, verified 2026-12-12) is infeasible.

## 6. All papers cited in this direction

Every arXiv id and DOI that appears in this folder. Titles come from the arXiv API and OpenAlex (2026-12-13); all
were checked with `lit.py verify` in Phase 7. "Cited in" names the file(s) to open for the annotation.

| Title | First author | Year | Link | Cited in |
|---|---|---|---|---|
| Learning tilt intensity and direction in end-to-end portfolio optimization with dual-space governance | Wang et al. | 2026 | [arXiv:2612.12578](https://arxiv.org/abs/2612.12578) | novelty_check, references, related_work |
| Reinforcement Learning of Active Weights for Portfolio Optimization | Rosaler et al. | 2026 | [arXiv:2612.04137](https://arxiv.org/abs/2612.04137) | novelty_check |
| Does End-to-End Portfolio Optimization Always Need Constrained Decision-Focused Learning? | Hamad et al. | 2026 | [arXiv:2612.02021](https://arxiv.org/abs/2612.02021) | novelty_check, proposal, references, related_work, review |
| Benchmarking LLM Trading Agents on Multimodal Financial Data | Hou et al. | 2026 | [arXiv:2612.01126](https://arxiv.org/abs/2612.01126) | novelty_check |
| When the Benchmark Is the Decision: A Construction Audit for Matched-Benchmark Evaluation of Regularised Allocation Rules | Chen | 2026 | [arXiv:2611.40781](https://arxiv.org/abs/2611.40781) | novelty_check |
| Beyond Model Capacity: An Empirical Study of PPO for Portfolio Allocation | Lin et al. | 2026 | [arXiv:2611.35631](https://arxiv.org/abs/2611.35631) | novelty_check, references, related_work, review |
| Sequential Portfolio Optimizer (SPO-CPU and SPO-GPU): C++ Interior-Point Solvers and Differentiable Layers for Quadratic Cone Programs | Zhao et al. | 2026 | [arXiv:2611.34590](https://arxiv.org/abs/2611.34590) | novelty_check |
| Safe Portfolio Learning from Untrusted Predictions: Signed Trust, Abstention, and Cross-Universe Polarity Failure | MohammadpourAzari et al. | 2026 | [arXiv:2611.04826](https://arxiv.org/abs/2611.04826) | novelty_check |
| Decomposing Rank Reversals under Temporal Nonstationarity: Alignment, Aggressiveness, and Instability | Song et al. | 2026 | [arXiv:2611.04116](https://arxiv.org/abs/2611.04116) | novelty_check |
| Certifying Reward Alignment in Portfolio Reinforcement Learning | Tavakoli et al. | 2026 | [arXiv:2610.34153](https://arxiv.org/abs/2610.34153) | novelty_check |
| Quant-Arena: Benchmarking LLM Agents for Quantitative Trading Research | Qian et al. | 2026 | [arXiv:2610.30113](https://arxiv.org/abs/2610.30113) | novelty_check |
| Data-Driven Dynamic Portfolio Selection with Vine Copula Simulation and Reinforcement Learning | Gelissen et al. | 2026 | [arXiv:2610.20037](https://arxiv.org/abs/2610.20037) | novelty_check |
| FactorBench: A Portfolio-Aware Benchmark for Automated Factor Mining | Wang et al. | 2026 | [arXiv:2610.06947](https://arxiv.org/abs/2610.06947) | novelty_check, references, related_work |
| Scale or speed? When do path signatures improve volatility-regime forecasts? | Lyu et al. | 2026 | [arXiv:2610.06690](https://arxiv.org/abs/2610.06690) | novelty_check |
| Hierarchical Multi-Task Learning with Liquidity-Aware Signals for Stock Forecasting | Yang et al. | 2026 | [arXiv:2609.25617](https://arxiv.org/abs/2609.25617) | novelty_check |
| Simple Dynamic Stock/Bond/Gold Portfolios | Devanathan et al. | 2026 | [arXiv:2609.07946](https://arxiv.org/abs/2609.07946) | novelty_check |
| Artificial Intelligence in Equity and Crypto Markets: Progress, Profitability Evidence, and the Limits of Automated Investing | Zhu et al. | 2026 | [arXiv:2609.04917](https://arxiv.org/abs/2609.04917) | novelty_check, review |
| Fragility of Minimum-Variance Portfolios | Ovalle et al. | 2026 | [arXiv:2607.18624](https://arxiv.org/abs/2607.18624) | novelty_check |
| AlphaZeroBeta: Deep Reinforcement Learning for Market-Neutral Portfolios | Belyakov | 2026 | [arXiv:2607.18001](https://arxiv.org/abs/2607.18001) | novelty_check |
| Decision-focused Sparse Tangent Portfolio Optimization | Jeon et al. | 2026 | [arXiv:2607.00581](https://arxiv.org/abs/2607.00581) | novelty_check, proposal, references, related_work |
| End-to-End Parametric Portfolio Policies for Cross-Asset Futures Timing: When Do AI Models Beat Simple Rules? | Pollok et al. | 2026 | [arXiv:2607.00475](https://arxiv.org/abs/2607.00475) | novelty_check, proposal, references, related_work, review |
| CLQT: A Closed-Loop, Cost-Aware, Strategy-Consistent Benchmark for Diagnostic Evaluation of LLM Portfolio-Management Agents | Qu et al. | 2026 | [arXiv:2606.29771](https://arxiv.org/abs/2606.29771) | novelty_check |
| The Mathematics of Heuristic Portfolio Optimization (HPO) | Alonso | 2026 | [arXiv:2606.12612](https://arxiv.org/abs/2606.12612) | novelty_check, review |
| Benchmarking Deep Time Series Models for Equity Portfolios | Zhang et al. | 2026 | [arXiv:2606.09420](https://arxiv.org/abs/2606.09420) | novelty_check, proposal, references, related_work, review |
| Financially Guided Deep Portfolio Optimization | Fernandes et al. | 2026 | [arXiv:2605.28853](https://arxiv.org/abs/2605.28853) | novelty_check |
| Deep Reinforcement Learning Framework for Diversified Portfolio Management Across Global Equity Markets | Kashif et al. | 2026 | [arXiv:2605.17307](https://arxiv.org/abs/2605.17307) | novelty_check, review |
| SBCA: Cross-Modal BERT-driven Actor-Critic for Multi-Asset Portfolio Optimization | Pan et al. | 2026 | [arXiv:2605.01384](https://arxiv.org/abs/2605.01384) | novelty_check |
| Decision-Induced Ranking Explains Prediction Inflation and Excessive Turnover in SPO-Based Portfolio Optimization | Wang et al. | 2026 | [arXiv:2605.01176](https://arxiv.org/abs/2605.01176) | novelty_check, proposal, references, related_work, review |
| Comparative Evaluation of Modern Deep Learning Methodologies for Portfolio Optimization | Ozechi et al. | 2026 | [arXiv:2604.24486](https://arxiv.org/abs/2604.24486) | novelty_check, proposal, references, related_work, review |
| Realistic Market Impact Modeling for Reinforcement Learning Trading Environments | Abbade et al. | 2026 | [arXiv:2603.29086](https://arxiv.org/abs/2603.29086) | novelty_check |
| FinRL-X: An AI-Native Modular Infrastructure for Quantitative Trading | Yang et al. | 2026 | [arXiv:2603.21330](https://arxiv.org/abs/2603.21330) | novelty_check |
| Deep Reinforcement Learning for Optimal Portfolio Allocation: A Comparative Study with Mean-Variance Optimization | Sood et al. | 2026 | [arXiv:2602.17098](https://arxiv.org/abs/2602.17098) | novelty_check, proposal, references, related_work, review |
| Smart Predict--then--Optimize Paradigm for Portfolio Optimization in Real Markets | Yi et al. | 2026 | [arXiv:2601.04062](https://arxiv.org/abs/2601.04062) | novelty_check, proposal, references, related_work, review |
| FinWorld: An All-in-One Open-Source Platform for End-to-End Financial AI Research and Deployment | Zhang et al. | 2026 | [doi:10.1145/3770854.3785689](https://doi.org/10.1145/3770854.3785689) — ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD) | novelty_check, references, related_work |
| From Prediction to Implementation: The Role of Machine Learning in Modern Portfolio Optimization | Zhang | 2026 | [doi:10.11114/aef.v13i2.9548](https://doi.org/10.11114/aef.v13i2.9548) — Applied Economics and Finance | novelty_check |
| Training-Intensity-Aware Evaluation of Deep Reinforcement Learning for Portfolio Allocation | Guo | 2026 | [doi:10.1109/mlbdbi71498.2026.11808878](https://doi.org/10.1109/mlbdbi71498.2026.11808878) — International Conference on Machine Learning, Big Data and Business Intelligence (MLBDBI) | novelty_check, review |
| Unstable Gains: Multiplicity-Aware Evaluation of Financial Deep Reinforcement Learning | Grądzki | 2026 | [doi:10.1016/j.jfds.2026.100205](https://doi.org/10.1016/j.jfds.2026.100205) — The Journal of Finance and Data Science | novelty_check, proposal, references, related_work |
| Benchmarking deep reinforcement learning and classical models for portfolio optimization across market efficiency regimes | Sahu et al. | 2026 | [doi:10.1007/s44163-026-01869-x](https://doi.org/10.1007/s44163-026-01869-x) — Discover Artificial Intelligence | novelty_check, references, related_work |
| Reinforcement Learning in Financial Decision Making: A Systematic Review of Performance, Challenges, and Implementation Strategies | Hoque et al. | 2025 | [arXiv:2512.10913](https://arxiv.org/abs/2512.10913) | novelty_check, references, related_work |
| Optimal Portfolio Construction -- A Reinforcement Learning Embedded Bayesian Hierarchical Risk Parity (RL-BHRP) Approach | Kang et al. | 2025 | [arXiv:2508.11856](https://arxiv.org/abs/2508.11856) | novelty_check |
| Estimating Covariance for Global Minimum Variance Portfolio: A Decision-Focused Learning Approach | Kim et al. | 2025 | [arXiv:2508.10776](https://arxiv.org/abs/2508.10776) | novelty_check, review |
| FinWorld: An All-in-One Open-Source Platform for End-to-End Financial AI Research and Deployment | Zhang et al. | 2025 | [arXiv:2508.02292](https://arxiv.org/abs/2508.02292) | novelty_check, proposal, references, related_work, review |
| End-to-End Large Portfolio Optimization for Variance Minimization with Neural Networks through Covariance Cleaning | Bongiorno et al. | 2025 | [arXiv:2507.01918](https://arxiv.org/abs/2507.01918) | novelty_check, review |
| QuantBench: Benchmarking AI Methods for Quantitative Investment | Wang et al. | 2025 | [arXiv:2504.18600](https://arxiv.org/abs/2504.18600) | novelty_check, proposal, references, related_work, review |
| FinRL Contests: Benchmarking Data-driven Financial Reinforcement Learning Agents | Wang et al. | 2025 | [arXiv:2504.02281](https://arxiv.org/abs/2504.02281) | novelty_check, references, related_work |
| Decision by Supervised Learning with Deep Ensembles: A Practical Framework for Robust Portfolio Optimization | Kim et al. | 2025 | [arXiv:2503.13544](https://arxiv.org/abs/2503.13544) | novelty_check, references, related_work, review |
| Reinforcement-Learning Portfolio Allocation with Dynamic Embedding of Market Information | He et al. | 2025 | [arXiv:2501.17992](https://arxiv.org/abs/2501.17992) | novelty_check, review |
| Return Prediction for Mean-Variance Portfolio Selection: How Decision-Focused Learning Shapes Forecasting Models | Lee et al. | 2025 | [doi:10.1145/3768292.3770423](https://doi.org/10.1145/3768292.3770423) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references, related_work |
| Can deep reinforcement learning beat 1 N | Kruthof et al. | 2025 | [doi:10.1016/j.frl.2025.106866](https://doi.org/10.1016/j.frl.2025.106866) — Finance research letters | novelty_check, proposal, references, related_work |
| Guided Learning: Lubricating End-to-End Modeling for Multi-stage Decision-making | Guo et al. | 2024 | [arXiv:2411.10496](https://arxiv.org/abs/2411.10496) | novelty_check, review |
| Return Prediction for Mean-Variance Portfolio Selection: How Decision-Focused Learning Shapes Forecasting Models | Lee et al. | 2024 | [arXiv:2409.09684](https://arxiv.org/abs/2409.09684) | novelty_check, references, related_work |
| Decision-Focused Learning: Foundations, State of the Art, Benchmark and Future Opportunities | Mandi et al. | 2024 | [doi:10.1613/jair.1.15320](https://doi.org/10.1613/jair.1.15320) — Journal of Artificial Intelligence Research | novelty_check, proposal, references, related_work |
| PyEPO: a PyTorch-based end-to-end predict-then-optimize library for linear and integer programming | Tang et al. | 2024 | [doi:10.1007/s12532-024-00255-x](https://doi.org/10.1007/s12532-024-00255-x) — Mathematical Programming Computation | novelty_check, references, related_work |
| TaskMet: Task-Driven Metric Learning for Model Learning | Bansal et al. | 2023 | [arXiv:2312.05250](https://arxiv.org/abs/2312.05250) | novelty_check, review |
| Benchmarking PtO and PnO Methods in the Predictive Combinatorial Optimization Regime | Geng et al. | 2023 | [arXiv:2311.07633](https://arxiv.org/abs/2311.07633) | novelty_check, proposal, references, related_work, review |
| Benchmarking Robustness of Deep Reinforcement Learning approaches to Online Portfolio Management | Velay et al. | 2023 | [arXiv:2306.10950](https://arxiv.org/abs/2306.10950) | novelty_check, references, related_work |
| PRUDEX-Compass: Towards Systematic Evaluation of Reinforcement Learning in Financial Markets | Sun et al. | 2023 | [arXiv:2302.00586](https://arxiv.org/abs/2302.00586) | novelty_check, references, related_work |
| TradeMaster: A Holistic Quantitative Trading Platform Empowered by Reinforcement Learning | Sun et al. | 2023 | [doi:10.52202/075280-2576](https://doi.org/10.52202/075280-2576) — neural information processing systems | novelty_check, references, related_work |
| Benchmarking Robustness of Deep Reinforcement Learning approaches to Online Portfolio Management | Velay et al. | 2023 | [doi:10.1109/inista59065.2023.10310402](https://doi.org/10.1109/inista59065.2023.10310402) — International Conference on Innovations in Intelligent Systems and Applications (INISTA) | novelty_check, references, related_work |
| Distributionally robust end-to-end portfolio construction | Costa et al. | 2023 | [doi:10.1080/14697688.2023.2236148](https://doi.org/10.1080/14697688.2023.2236148) — Quantitative Finance | novelty_check, references, related_work |
| End-to-end risk budgeting portfolio optimization with neural networks | Uysal et al. | 2023 | [doi:10.1007/s10479-023-05539-4](https://doi.org/10.1007/s10479-023-05539-4) — Annals of Operations Research | novelty_check, references, related_work |
| FinRL-Meta: Market Environments and Benchmarks for Data-Driven Financial Reinforcement Learning | Liu et al. | 2022 | [arXiv:2211.03107](https://arxiv.org/abs/2211.03107) | novelty_check, references, related_work |
| PyEPO: A PyTorch-based End-to-End Predict-then-Optimize Library for Linear and Integer Programming | Tang et al. | 2022 | [arXiv:2206.14234](https://arxiv.org/abs/2206.14234) | novelty_check, references, related_work |
| Distributionally Robust End-to-End Portfolio Construction | Costa et al. | 2022 | [arXiv:2206.05134](https://arxiv.org/abs/2206.05134) | novelty_check, references, related_work |
| Deep Reinforcement Learning and Convex Mean-Variance Optimisation for Portfolio Management | Pretorius et al. | 2022 | [arXiv:2203.11318](https://arxiv.org/abs/2203.11318) | novelty_check, review |
| Analytical nonlinear shrinkage of large-dimensional covariance matrices | Ledoit et al. | 2020 | [doi:10.1214/19-aos1921](https://doi.org/10.1214/19-aos1921) — The Annals of Statistics | novelty_check, proposal, references, related_work |
| Differentiable Convex Optimization Layers | Agrawal et al. | 2019 | [arXiv:1910.12430](https://arxiv.org/abs/1910.12430) | novelty_check, proposal, references, related_work |
| A Deep Reinforcement Learning Framework for the Financial Portfolio Management Problem | Jiang et al. | 2017 | [arXiv:1706.10059](https://arxiv.org/abs/1706.10059) | novelty_check, proposal, references, related_work |
| The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting, and Non-Normality | Bailey et al. | 2014 | [doi:10.3905/jpm.2014.40.5.094](https://doi.org/10.3905/jpm.2014.40.5.094) — The Journal of Portfolio Management | novelty_check, proposal, references, related_work |
| On-Line Portfolio Selection with Moving Average Reversion | Li et al. | 2012 | [arXiv:1206.4626](https://arxiv.org/abs/1206.4626) | novelty_check, proposal, references, related_work |
| It’s All in the Timing: Simple Active Portfolio Strategies that Outperform Naïve Diversification | Kirby et al. | 2012 | [doi:10.1017/s0022109012000117](https://doi.org/10.1017/s0022109012000117) — Journal of Financial and Quantitative Analysis | novelty_check, proposal, references, related_work |
| The Model Confidence Set | Hansen et al. | 2011 | [doi:10.3982/ecta5771](https://doi.org/10.3982/ecta5771) — Econometrica | novelty_check, proposal, references, related_work |
| A Generalized Approach to Portfolio Optimization: Improving Performance by Constraining Portfolio Norms | DeMiguel et al. | 2009 | [doi:10.1287/mnsc.1080.0986](https://doi.org/10.1287/mnsc.1080.0986) — Management Science | novelty_check, proposal, references, related_work |
| Robust performance hypothesis testing with the Sharpe ratio | Ledoit et al. | 2008 | [doi:10.1016/j.jempfin.2008.03.002](https://doi.org/10.1016/j.jempfin.2008.03.002) — Journal of Empirical Finance | novelty_check, proposal, references, related_work |
| Optimal Versus Naive Diversification: How Inefficient is the 1/ N Portfolio Strategy? | DeMiguel et al. | 2007 | [doi:10.1093/rfs/hhm075](https://doi.org/10.1093/rfs/hhm075) — Review of Financial Studies | novelty_check, proposal, references, related_work |
| A Test for Superior Predictive Ability | Hansen | 2005 | [doi:10.1198/073500105000000063](https://doi.org/10.1198/073500105000000063) — Journal of Business and Economic Statistics | novelty_check, proposal, references, related_work |
| A Reality Check for Data Snooping | White | 2000 | [doi:10.1111/1468-0262.00152](https://doi.org/10.1111/1468-0262.00152) — Econometrica | novelty_check, references, related_work |
| *(title not resolved by OpenAlex — see the citing file)* | | | [doi:10.1016/s0047-259x(03](https://doi.org/10.1016/s0047-259x(03) | novelty_check, proposal, references, related_work |

## 7. More papers found while screening this idea

Papers that appear in the screening notes for this idea ([portfolio-cross-paradigm-bench](../../02_screening/portfolio-cross-paradigm-bench.md)) but not in the final folder. They include the
papers that killed earlier versions of the idea, and adjacent work. Use them for related-work sections and for
avoiding ideas that are already taken.

| Title | First author | Year | Link | Screening note |
|---|---|---|---|---|
| PortBench: A Correlation-Aware, Full-Pipeline Benchmark for LLM-Driven Portfolio Management | Zhao et al. | 2026 | [arXiv:2605.27887](https://arxiv.org/abs/2605.27887) | portfolio-cross-paradigm-bench |

## 8. Wider context

- Area landscapes (state of the art 2023–26, open problems quoted from papers, weaknesses, public data, gaps): [portfolio](../../00_landscape/portfolio.md), [stats_methods](../../00_landscape/stats_methods.md).
- Ideas near this one that were killed, with the killing papers: [02_screening/rejected.md](../../02_screening/rejected.md).
- How the whole search was run: [METHOD.md](../../METHOD.md); ranking: [03_selection/scores.md](../../03_selection/scores.md).

## 9. Tools for keeping the literature current

From the repo root: `python3 -I research_directions/tools/lit.py <cmd>` (no arguments prints help). It needs network
access to export.arxiv.org, api.openalex.org and api.crossref.org.
- `arxiv '<query>' sort=submittedDate max=20` for new arXiv papers on the core terms.
- `cites <arXiv id or DOI> n=25` for new papers citing the closest prior work (section 2); run monthly.
- `verify <id> ...` before adding any citation.
- The exact queries used so far are in the search-log tables of [novelty_check.md](novelty_check.md); re-run them in
  the month before submission.

## 10. Open checks before starting

CSI300 point-in-time membership source (secondary market); Ken French licence is no-redistribution (release code, not data).

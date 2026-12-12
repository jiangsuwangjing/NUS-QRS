# Portfolio Construction and Decision-Focused Learning — Landscape (Phase 1)

## Scope

This file covers learning methods that output portfolio weights, or that feed an optimizer which outputs them. That includes:

- Predict-then-optimize (PtO), smart predict-then-optimize (SPO) and decision-focused learning (DFL) for mean-variance, minimum-variance, tangent, risk-budgeting, cardinality-constrained and multi-period portfolios.
- Differentiable optimization layers (cvxpylayers, KKT or implicit differentiation, BPQP-style solvers, projection layers).
- Deep reinforcement learning (DRL) for portfolio management, and the evaluation and critique papers on it.
- Robust, distributionally robust (DRO) and conformal approaches combined with ML.
- Covariance estimation and shrinkage learned with neural networks.
- Learning that accounts for transaction costs and turnover.
- Benchmarks and evaluation protocols, including the 2025–2026 wave of benchmarks for LLM portfolio-management agents.

Out of scope: pure return prediction and alpha mining (covered by other landscape files), and execution and market making.

Frontier window: 2023 to December 2026. Venue and year come from the fetched arXiv page or the OpenAlex record (noted where OpenAlex is the only source). Anything not confirmed on a fetched page is tagged [unverified].

Process note: the shared WebFetch budget ran out after about 25 fetches. As a result, a few papers were checked only through their OpenAlex record or a search-result title and URL, not their arXiv abstract. These are marked "(OpenAlex record)" or "(search hit)". Phase 2 should read their full text before relying on them.

## Query log

| # | source | query | notable hits |
|---|---|---|---|
| 1 | OpenAlex | `search=decision-focused learning portfolio`, from 2023 | GMV covariance DFL (ICAIF'25); Lee et al. DFL MVO (ICAIF'25, 2409.09684); KKT-DFL (2609.21427); "Does E2E … need constrained DFL?" (2612.02021); DF sparse tangent (ICML'26, 2607.00581); DFL survey JAIR'24; DFL directional gradients (NeurIPS'24); Lagrangian-decomposition DFL (IJCAI'26); goal-based DFL (QF'26) |
| 2 | OpenAlex | `search=end-to-end portfolio optimization differentiable`, from 2023 | E2E risk budgeting (AOR'23); E2E cardinality-constrained (EJOR'24); E2E covariance cleaning (JFDS'26, 2507.01918); DR E2E portfolio (QF'23, 2206.05134); E2E conformal calibration (TMLR'25); Soft-Radial Projection (2602.03461); futures E2E policies (2607.00475) |
| 3 | WebSearch (arXiv) | `site:arxiv.org decision-focused learning portfolio optimization 2025` | SPO in real markets (2601.04062); DINN with LLMs (2502.00828); IPMO multi-period (2512.11273) |
| 4 | OpenAlex | `search=deep reinforcement learning portfolio management`, sorted by citations | Noise only: the global citation sort swamps the topic. Logged as a failed query. |
| 5 | WebSearch (arXiv) | `reinforcement learning portfolio management benchmark reproducibility critique overfitting backtest` | Benchmarking robustness of DRL OPM (2306.10950); FinRL Contests (2504.02281); FinRL-Meta (2211.03107) |
| 6 | OpenAlex | `filter=title.search:reinforcement learning portfolio`, from 2023, sorted by citations | 516 works. The top-cited ones are mostly ESWA, KBS, Neurocomputing and MDPI applied papers (e.g. DRL+MPT, ESWA'23; transformer DRL + Black-Litterman, NCA'24, 2402.16609) |
| 7 | OpenAlex | `title.search:robust portfolio` + `search=distributionally robust learning` | Cardinality-constrained DRO (EJOR'23); DR portfolios in high dimension (J. Econometrics'25, 2405.16989); Diffusion-augmented RL (2510.07099); Certified Wasserstein (2608.07032); Deep-ensemble DSL (2503.13544) |
| 8 | OpenAlex | `title.search:covariance` + `search=neural network portfolio covariance estimation shrinkage` | Neural nonlinear shrinkage (IJCNN'26, 2601.15597); DF covariance hybrid (2611.35766); decision geometry of GMV covariance under heavy tails (2606.27462); deep medium-term covariance (J. Forecasting'26, 2503.01581) |
| 9 | WebSearch (arXiv) | `transaction cost aware portfolio learning end-to-end turnover differentiable 2025` | IPMO (2512.11273); DeePM (2601.05975); Soft-Radial Projection (2602.03461) |
| 10 | WebSearch (OpenReview) | `site:openreview.net portfolio optimization decision-focused OR end-to-end OR reinforcement learning 2025` | Mostly arXiv mirrors (2601.04062, 2503.13544, 2502.00828). Few portfolio papers are visible on OpenReview, which suggests they are rare at ICLR, NeurIPS and ICML. |
| 11 | WebSearch (ACM DL) | `site:dl.acm.org ICAIF 2025 portfolio optimization learning` | Conditional autoencoders + uncertainty-aware factor selection (ICAIF'25, researchr) |
| 12 | WebSearch (arXiv) | `PRUDEX / TradeMaster / FinRL portfolio benchmark` | PRUDEX-Compass (2302.00586); MARS (2508.01173) |
| 13 | WebSearch (arXiv) | `DRL portfolio fails to beat equal-weight 1/N baseline critique transaction costs` | "Beyond Model Capacity" PPO study (2611.35631); Evaluation of DRL algorithms (2307.07694); WaveCorr (2109.07005) |
| 14 | WebSearch (arXiv) | `survey reinforcement learning portfolio management 2025 challenges` | RL in quant finance survey (2408.10932, ACM DOI); systematic review (2512.10913) |
| 15 | OpenAlex | `title_and_abstract.search:portfolio large language model`, from 2024 | FinCon (NeurIPS'24, 2407.06567); "Can ChatGPT improve investment decisions?" (FRL'24) |
| 16 | WebSearch (arXiv) | `conformal prediction portfolio optimization uncertainty set robust 2025` | Conformal Predictive Portfolio Selection (2410.16333); E2E conformal calibration (2409.20534); conformal uncertainty sets for RO (2105.14957) |
| 17 | WebSearch (arXiv) | `LLM agent portfolio allocation benchmark look-ahead bias 2025` | OpenPM (2608.09988); look-ahead mitigation "Summoning the Oracle" (2605.24564); MemTrial (2610.11732) |
| 18 | WebSearch (arXiv) | `cvxpylayers portfolio end-to-end differentiable convex optimization layer Markowitz` | BPQP (2411.19285); DCOL survey (2412.20679); norm-penalized MV (2112.07016); universal E2E (2111.09170) |
| 19 | WebSearch (arXiv) | `OpenPM point-in-time evaluation LLM portfolio-management agents` | OpenPM-Bench (HF dataset); CLQT (2606.29771); PortBench (2605.27887); BuySideFlow (2611.12966); NextFund (2607.11141) |
| 20 | WebSearch (arXiv) | `PyEPO / predict-then-optimize benchmark library` | PyEPO (2206.14234); DFL survey and benchmark (2307.13565) |
| 21 | WebSearch (arXiv) | `online portfolio selection benchmark deep learning survey` | OLPS survey (1212.2129); meta-learning OLPS mixtures (2505.03659); FinOL docs and PyPI |
| 22 | WebSearch (arXiv) | `diffusion model scenario generation portfolio optimization` | Factor-based conditional diffusion (2509.22088); score-based diffusion for dynamic portfolios (2507.09916) |
| 23 | WebSearch (arXiv / ICLR) | `decision-focused learning distribution shift / online / regret` | Online Decision-Focused Learning (ICLR 2026, 2505.13564) |
| 24 | arXiv abs (fetch) | 2306.10950, 2612.02021, 2409.09684, 2607.00475, 2512.11273, 2601.04062, 2302.00586, 2611.35631, 2307.07694, 2504.02281, 2507.01918, 2408.10932, 2512.10913, 2206.05134 | Limitation and finding quotes used below |

Sources used: OpenAlex API, WebSearch restricted to arXiv, OpenReview and ACM DL, and arXiv abstract and HTML pages.

## State of the art 2023–2026

| paper | venue/year | link | contribution |
|---|---|---|---|
| Mandi et al., *Decision-Focused Learning: Foundations, State of the Art, Benchmark and Future Opportunities* | JAIR 2024 | [arXiv 2307.13565](https://arxiv.org/abs/2307.13565) / [DOI](https://doi.org/10.1613/jair.1.15320) | Standard survey and benchmark of DFL gradient methods (differentiation through optimization, surrogate losses, perturbations). |
| Costa & Iyengar, *Distributionally Robust End-to-End Portfolio Construction* | Quantitative Finance 2023 (OpenAlex record) | [arXiv 2206.05134](https://arxiv.org/abs/2206.05134) | End-to-end pipeline whose decision layer is a minimax DRO problem; learns the risk tolerance and the "degree of robustness" from data via convex duality. |
| *End-to-end risk budgeting portfolio optimization with neural networks* | Annals of OR 2023 (OpenAlex record) | [arXiv 2107.04636](https://arxiv.org/abs/2107.04636) | Differentiable risk-budgeting layer trained on portfolio outcomes. |
| *End-to-end, decision-based, cardinality-constrained portfolio optimization* | EJOR 2024 (OpenAlex record) | [DOI](https://doi.org/10.1016/j.ejor.2024.08.030) | Extends end-to-end learning to cardinality (mixed-integer) constraints. |
| Lee, Jeon, Bae, Lee, *Return Prediction for Mean-Variance Portfolio Selection: How Decision-Focused Learning Shapes Forecasting Models* | ICAIF 2025 (DOI 10.1145/3768292.3770423) | [arXiv 2409.09684](https://arxiv.org/abs/2409.09684) | Shows the DFL gradient "tilt[s] the MSE-based prediction errors by the inverse covariance matrix", which biases forecasts towards assets the portfolio holds. |
| *Estimating Covariance for Global Minimum Variance Portfolio: A Decision-Focused Learning Approach* | ICAIF 2025 (OpenAlex record) | [DOI](https://doi.org/10.1145/3768292.3770378) | DFL applied to covariance estimation for GMV portfolios; no arXiv version found. |
| Bongiorno, Manolakis, Mantegna, *End-to-End Large Portfolio Optimization for Variance Minimization with Neural Networks through Covariance Cleaning* | J. Finance & Data Science 2026 (OpenAlex record) | [arXiv 2507.01918](https://arxiv.org/abs/2507.01918) | Network learns a cleaned covariance end-to-end. It transfers "without retraining, to one thousand US equities", beats nonlinear shrinkage, and is evaluated with realistic costs. |
| Abou Hamad et al., *Does End-to-End Portfolio Optimization Always Need Constrained Decision-Focused Learning?* | arXiv preprint, Dec 2026 | [arXiv 2612.02021](https://arxiv.org/abs/2612.02021) | 26 years of US equities, 1,000 stocks. Long-only training gives "zero direct gradient" to most covariance entries; unconstrained training "works across mandates". |
| *Decision-focused Sparse Tangent Portfolio Optimization* | ICML 2026 | [arXiv 2607.00581](https://arxiv.org/abs/2607.00581) / [ICML poster](https://icml.cc/virtual/2026/poster/64722) | DFL for sparse (cardinality-constrained) tangent portfolios. Abstract not read: the fetch budget ran out. |
| Linghu, Liu, Deng, *Integrated Prediction and Multi-period Portfolio Optimization* (IPMO) | arXiv preprint 2025 (v4 Nov 2026) | [arXiv 2512.11273](https://arxiv.org/abs/2512.11273) | Multi-period MV with turnover penalties. Its MDFP mirror-descent fixed-point scheme "avoids factorizing the KKT systems" and beats two-stage pipelines net of costs. |
| Wang & Hasuike, *Smart Predict–then–Optimize Paradigm for Portfolio Optimization in Real Markets* | arXiv preprint 2026 | [arXiv 2601.04062](https://arxiv.org/abs/2601.04062) | SPO and DFL variants vs PtO Markowitz on US ETFs 2015–2025, with a flat 0.005 proportional fee. |
| *Decision-Focused Learning for Mean-Variance Portfolio Optimization via KKT-Based Reformulation* | arXiv preprint 2026 (OpenAlex record) | [arXiv 2609.21427](https://arxiv.org/abs/2609.21427) | KKT reformulation of DFL for MVO. Abstract not read. |
| *Online Decision-Focused Learning* | ICLR 2026 | [arXiv 2505.13564](https://arxiv.org/abs/2505.13564) / [ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4e14a2a225d5d186b7eb1ecc7605bc2d-Abstract-Conference.html) | Generic DFL in an online, non-stationary setting. Not specialized to portfolios, which is the transfer opportunity. |
| *Scaling Decision-Focused Learning to Large Problems with Lagrangian Decomposition* | IJCAI 2026 (OpenAlex record) | [arXiv 2606.08797](https://arxiv.org/abs/2606.08797) | Makes DFL scale to large problems. Relevant to universes of 1,000+ assets. |
| *Decision-Focused Learning with Directional Gradients* | NeurIPS 2024 (OpenAlex record) | [arXiv 2402.03256](https://arxiv.org/abs/2402.03256) | Surrogate-loss DFL gradients. Generic. |
| *End-to-End Conformal Calibration for Optimization Under Uncertainty* | TMLR 2025 (OpenAlex record) | [arXiv 2409.20534](https://arxiv.org/abs/2409.20534) | Trains uncertainty sets with conformal guarantees end-to-end through a robust decision layer. |
| *Neural Nonlinear Shrinkage of Covariance Matrices for Minimum Variance Portfolio Optimization* | IJCNN 2026 (OpenAlex record) | [arXiv 2601.15597](https://arxiv.org/abs/2601.15597) | Neural network replaces the analytic nonlinear-shrinkage function, trained for minimum variance. |
| *Making distributionally robust portfolios feasible in high dimension* | J. Econometrics 2025 (OpenAlex record) | [arXiv 2405.16989](https://arxiv.org/abs/2405.16989) | High-dimensional DRO portfolios; the statistics-side baseline for ML-DRO work. |
| Pollok & Robik, *End-to-End Parametric Portfolio Policies for Cross-Asset Futures Timing: When Do AI Models Beat Simple Rules?* | arXiv preprint 2026 | [arXiv 2607.00475](https://arxiv.org/abs/2607.00475) | LSTM and transformer are equal gross of costs but diverge net of costs. Benchmarked against equal weight, risk parity and time-series momentum. |
| Lin, Yeh, Kao, *Beyond Model Capacity: An Empirical Study of PPO for Portfolio Allocation* | arXiv preprint, Nov 2026 | [arXiv 2611.35631](https://arxiv.org/abs/2611.35631) | Over 100 runs, a PPO Mixture-of-Experts agent "loses to buy-and-hold" and has no stock-selection edge over random portfolios. Blames optimization, not capacity. |
| Velay et al., *Benchmarking Robustness of DRL approaches to Online Portfolio Management* | INISTA 2023 | [arXiv 2306.10950](https://arxiv.org/abs/2306.10950) | "Most Deep Reinforcement Learning algorithms were not robust". |
| Sun, Qin, Wang, An, *PRUDEX-Compass: Towards Systematic Evaluation of RL in Financial Markets* | arXiv preprint 2023 | [arXiv 2302.00586](https://arxiv.org/abs/2302.00586) | Six axes and 17 measures for evaluating financial RL. |
| Wang et al., *FinRL Contests: Benchmarking Data-driven Financial RL Agents* | arXiv preprint 2025 | [arXiv 2504.02281](https://arxiv.org/abs/2504.02281) | GPU-parallel market environments and starter kits; 200+ participants. |
| Pippas, Ludvig, Turkay, *The Evolution of Reinforcement Learning in Quantitative Finance: A Survey* | ACM journal, DOI 10.1145/3733714 (2025) | [arXiv 2408.10932](https://arxiv.org/abs/2408.10932) | Recent RL-in-finance survey. |
| *An Overview of Machine Learning for Portfolio Optimization* | J. Portfolio Management 2024 (OpenAlex record) | [DOI](https://doi.org/10.3905/jpm.2024.1.639) | Practitioner-facing survey. |
| *OpenPM: Auditable Point-in-Time Evaluation for LLM Portfolio-Management Agents* | arXiv preprint 2026 (search hit) | [arXiv 2608.09988](https://arxiv.org/abs/2608.09988) / [HF dataset](https://huggingface.co/datasets/aslcai/OpenPM-Bench) | Point-in-time benchmark for LLM portfolio agents. Read in Phase 2. |
| *FinCon: A Synthesized LLM Multi-Agent System with Conceptual Verbal Reinforcement* | NeurIPS 2024 (OpenAlex record) | [arXiv 2407.06567](https://arxiv.org/abs/2407.06567) | Most-cited LLM multi-agent system for trading and portfolio decisions. |

Also relevant. Titles were seen in search results or OpenAlex records; abstracts were not read.

- *Decision by Supervised Learning with Deep Ensembles: A Practical Framework for Robust Portfolio Optimization* ([2503.13544](https://arxiv.org/abs/2503.13544))
- *Decision-informed Neural Networks with LLM Integration for Portfolio Optimization* ([2502.00828](https://arxiv.org/abs/2502.00828))
- *Soft-Radial Projection for Constrained End-to-End Learning* ([2602.03461](https://arxiv.org/abs/2602.03461))
- *BPQP: A Differentiable Convex Optimization Framework for Efficient End-to-End Learning* ([2411.19285](https://arxiv.org/abs/2411.19285))
- *Differentiable Convex Optimization Layers in Neural Architectures: Foundations and Perspectives* ([2412.20679](https://arxiv.org/abs/2412.20679))
- *Decision-Focused Covariance Hybrid for Portfolio Optimization* ([2611.35766](https://arxiv.org/abs/2611.35766))
- *The Decision Geometry of Covariance Estimation for the GMV Portfolio under Heavy Tails* ([2606.27462](https://arxiv.org/abs/2606.27462))
- *Conformal Predictive Portfolio Selection* ([2410.16333](https://arxiv.org/abs/2410.16333))
- *Factor-Based Conditional Diffusion Model for Portfolio Optimization* ([2509.22088](https://arxiv.org/abs/2509.22088))
- *Diffusion-Augmented RL for Robust Portfolio Optimization under Stress Scenarios* ([2510.07099](https://arxiv.org/abs/2510.07099))
- *DeePM: Regime-Robust Deep Learning for Systematic Macro Portfolio Management* ([2601.05975](https://arxiv.org/abs/2601.05975))
- *CLQT* cost-aware LLM-PM benchmark ([2606.29771](https://arxiv.org/abs/2606.29771))
- *PortBench* ([2605.27887](https://arxiv.org/abs/2605.27887))
- *Summoning the Oracle to Slay It: Mitigating Look-Ahead Bias in Financial Backtesting with LLMs* ([2605.24564](https://arxiv.org/abs/2605.24564))
- *End-to-End Portfolio Optimization under Drawdown Constraints via DFL* (Finance Research Letters 2026, [DOI](https://doi.org/10.1016/j.frl.2026.111224))
- *A decision-focused learning framework for goal-based investing* (Quantitative Finance 2026, [DOI](https://doi.org/10.1080/14697688.2025.2596917))
- *Cardinality-constrained distributionally robust portfolio optimization* (EJOR 2023, [2112.12454](https://arxiv.org/abs/2112.12454))
- *Online Portfolio Selection: A Survey* ([1212.2129](https://arxiv.org/abs/1212.2129); older, useful for baselines)

Count: 27 papers in the main table and 18 in the also-relevant list, 45 distinct papers in total.

## Open problems stated by authors

- "optimization under the training objective" is the open problem: a good policy's objective is lowered by exploration noise through extra trading, not by limited capacity. — [Lin, Yeh, Kao 2026, arXiv 2611.35631](https://arxiv.org/abs/2611.35631)
- "All stock panels are survivor sets, so absolute returns are optimistic." The authors also admit the momentum comparison rule was chosen knowing it worked on that window. — [arXiv 2611.35631](https://arxiv.org/abs/2611.35631)
- Sample complexity is "too high for applications using real data": the simplest setting needs "more than 2m steps to learn a good policy", which the author equates to almost 8,000 years of daily prices. — [Lu, arXiv 2307.07694](https://arxiv.org/abs/2307.07694)
- "most Deep Reinforcement Learning algorithms were not robust, with strategies generalizing poorly and degrading quickly during backtesting." — [Velay et al., INISTA 2023, arXiv 2306.10950](https://arxiv.org/abs/2306.10950)
- Evaluation of most FinRL methods "only focuses on profit-related measures and ignores many critical axes", and is "far from satisfactory for financial practitioners". — [PRUDEX-Compass, arXiv 2302.00586](https://arxiv.org/abs/2302.00586)
- Field-level blockers: "The non-stationarity of financial data, low signal-to-noise ratios, and various market frictions" and "the lack of standardized task definitions, real-time high-quality datasets". — [FinRL Contests, arXiv 2504.02281](https://arxiv.org/abs/2504.02281)
- Calls for "enhanced robustness in nonstationary environments" and "standardized benchmarking protocols". — [Hoque et al., arXiv 2512.10913](https://arxiv.org/abs/2512.10913)
- "existing end-to-end systems are not able to quantify and correct for the impact of model risk on the decision layer." — [Costa & Iyengar, arXiv 2206.05134](https://arxiv.org/abs/2206.05134)
- "the detailed mechanisms of how DFL modifies prediction models for MVO remain unexplored." — [Lee et al., ICAIF 2025, arXiv 2409.09684](https://arxiv.org/abs/2409.09684)
- With constrained (long-only) training, "most entries of the covariance matrix receive zero direct gradient during training", and long-only-trained networks raise long-short realized variance "by about 30%". — [Abou Hamad et al., arXiv 2612.02021](https://arxiv.org/abs/2612.02021)
- Architecture choice is invisible gross of costs but decisive net of costs: LSTM and transformer are similar gross of costs, while the transformer "trades much less" and only it "matches or exceeds equal weighting through moderate cost". — [Pollok & Robik, arXiv 2607.00475](https://arxiv.org/abs/2607.00475)

## Methodological weaknesses observed

1. **Survivorship and universe selection.** Survivor-only stock panels are admitted openly in [2611.35631](https://arxiv.org/abs/2611.35631). Many DRL portfolio papers use fixed lists of current large caps such as the DJIA-30 constituents. This is a common FinRL-style setup, inferred from the FinRL ecosystem ([FinRL-Meta 2211.03107](https://arxiv.org/abs/2211.03107)); individual papers need checking in Phase 2. ETF and futures universes ([2601.04062](https://arxiv.org/abs/2601.04062), [2607.00475](https://arxiv.org/abs/2607.00475)) reduce but do not remove this bias.
2. **Costs ignored in training, added only at evaluation.** SPO in real markets applies one flat 0.005 fee to every strategy at backtest time ([2601.04062](https://arxiv.org/abs/2601.04062)). IPMO explicitly notes that prior two-stage methods ignore transaction costs ([2512.11273](https://arxiv.org/abs/2512.11273)). The futures study shows rankings flip once costs are applied ([2607.00475](https://arxiv.org/abs/2607.00475)). The realistic cost model in [2507.01918](https://arxiv.org/abs/2507.01918) (auction orders, slippage, fees, financing) is the exception.
3. **Profit-only metrics and no statistical testing.** See PRUDEX-Compass ([2302.00586](https://arxiv.org/abs/2302.00586)). Results across 100 seeds ([2611.35631](https://arxiv.org/abs/2611.35631)) show how much single-seed DRL claims can mislead. Formal multiple-testing controls (deflated Sharpe, White reality check, Hansen SPA, model confidence sets) did not appear in any abstract read.
4. **Weak or missing simple baselines.** Equal weight (1/N), buy-and-hold, momentum and risk parity often beat DRL agents ([2611.35631](https://arxiv.org/abs/2611.35631), [2607.00475](https://arxiv.org/abs/2607.00475)). The most-cited DRL portfolio papers since 2023 appear mostly in applied journals: ESWA, KBS, Neurocomputing, MDPI (OpenAlex query 6). Their baseline choices are not audited here.
5. **Sample complexity versus data length.** Daily data gives a few thousand samples, while model-free DRL needs millions of steps ([2307.07694](https://arxiv.org/abs/2307.07694)). This mismatch is rarely acknowledged.
6. **Non-stationarity handled by a single train/test split.** Most DFL portfolio papers train offline and test once (e.g. 2015–2025 ETFs in [2601.04062](https://arxiv.org/abs/2601.04062)). Online or regime-adaptive DFL exists in generic form ([Online DFL, ICLR 2026](https://arxiv.org/abs/2505.13564)) but has not been tested on portfolios in the papers found.
7. **Training and deployment constraints mismatched.** Gradient sparsity from active constraints changes what the network learns ([2612.02021](https://arxiv.org/abs/2612.02021)). Most DFL papers train and test under a single mandate.
8. **Look-ahead and memorization leakage with LLMs.** A cluster of 2026 benchmarks exists specifically to enforce point-in-time evaluation ([OpenPM 2608.09988](https://arxiv.org/abs/2608.09988), [BuySideFlow 2611.12966](https://arxiv.org/abs/2611.12966), [look-ahead mitigation 2605.24564](https://arxiv.org/abs/2605.24564)). This implies earlier LLM portfolio results such as FinCon ([2407.06567](https://arxiv.org/abs/2407.06567)) may be contaminated; that is not verified per paper.
9. **Single market or period.** Examples: Taiwan only ([2611.35631](https://arxiv.org/abs/2611.35631)) and US ETFs only ([2601.04062](https://arxiv.org/abs/2601.04062)). Cross-market transfer is rarely tested. [2507.01918](https://arxiv.org/abs/2507.01918) is a positive exception: it transfers across universe sizes.

## Underused transfers

- **Differentiable simulation and analytic policy gradients** (robotics, physics-based control). Portfolio dynamics are mostly known and differentiable given prices: weights evolve, costs apply, wealth updates. Backpropagating through a differentiable backtester (multi-period DFL) avoids the high-variance model-free gradients that [2307.07694](https://arxiv.org/abs/2307.07694) and [2611.35631](https://arxiv.org/abs/2611.35631) blame. IPMO ([2512.11273](https://arxiv.org/abs/2512.11273)) is a first step for convex MV only.
- **Fenchel–Young, perturbation and SPO+ losses from structured prediction.** These are standard in generic DFL ([JAIR survey](https://arxiv.org/abs/2307.13565), [PyEPO](https://arxiv.org/abs/2206.14234)). The portfolio papers found mostly differentiate through KKT or QP layers instead. Perturbation-based losses would also handle non-differentiable cost and cardinality terms.
- **Conformal risk control and conformal decision-making.** E2E conformal calibration ([TMLR 2025](https://arxiv.org/abs/2409.20534)) and [conformal predictive portfolio selection](https://arxiv.org/abs/2410.16333) exist. None of the papers found combine conformal coverage with time-series exchangeability fixes (adaptive or weighted conformal) inside a DRO portfolio layer.
- **Online learning and test-time adaptation.** [Online DFL (ICLR 2026)](https://arxiv.org/abs/2505.13564) gives the tooling. Portfolios are the natural non-stationary testbed, with regret against a hindsight-optimal constant-rebalanced portfolio as in the classic OLPS literature ([1212.2129](https://arxiv.org/abs/1212.2129)).
- **Offline RL (CQL, IQL, decision transformers) with conservative objectives.** Portfolio RL trains on a fixed historical log, so it is offline RL by construction. Yet the main benchmarks use online-style replay environments ([FinRL Contests](https://arxiv.org/abs/2504.02281)). [unverified that offline-RL portfolio papers are rare; Phase 2 should search for them]
- **Permutation-equivariant and set architectures** (DeepSets, Set Transformer). Asset universes change through IPOs and delistings. Universe-size transfer in [2507.01918](https://arxiv.org/abs/2507.01918) suggests equivariance pays off; this directly attacks survivorship bias, since models can be trained on point-in-time universes.
- **Econometric evaluation tools** (SPA tests, model confidence sets, deflated Sharpe, block bootstrap). These are standard in empirical finance and almost absent from ML-venue portfolio papers. A cheap way to make a benchmark paper credible.
- **Generative scenario models feeding DRO or CVaR layers.** Diffusion work exists ([2509.22088](https://arxiv.org/abs/2509.22088), [2510.07099](https://arxiv.org/abs/2510.07099)). Training the generator decision-focused, for downstream CVaR rather than likelihood, appears unexplored. [unverified]
- **Scalable implicit differentiation** ([BPQP](https://arxiv.org/abs/2411.19285), [Lagrangian decomposition, IJCAI 2026](https://arxiv.org/abs/2606.08797), MDFP in [2512.11273](https://arxiv.org/abs/2512.11273)). These enable DFL on 1,000–3,000 asset universes on one GPU.

## Data and benchmark landscape

| resource | what | access / licence | notes |
|---|---|---|---|
| Kenneth French Data Library (`mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html`) [link not fetched this session] | Industry, size/BM and factor portfolios, daily and monthly, from 1926 | Free, academic use | Survivorship-free by construction. The standard testbed for 1/N vs. ML (e.g. 10/30/49 industries). Cannot test stock selection. |
| Open Source Asset Pricing (Chen–Zimmermann) [link not fetched this session] | 200+ firm characteristics | Free signals; returns need CRSP | Without WRDS only the signal side is usable. |
| CRSP/Compustat via WRDS | Point-in-time US equities with delistings | Institutional; **unconfirmed for this researcher** | Needed for credible stock-level work. Fall back to ETFs, futures or French portfolios if unavailable. |
| Yahoo Finance / Stooq daily prices | Stocks and ETFs | Free; terms of use restrict redistribution | Survivorship-biased: delisted names are missing. |
| FinRL / FinRL-Meta environments ([2211.03107](https://arxiv.org/abs/2211.03107)); FinRL Contests kits ([2504.02281](https://arxiv.org/abs/2504.02281)) | Gym-style market environments, GPU-parallel | Open source | Default DRL benchmark; inherits Yahoo survivorship and a simple cost model. |
| PRUDEX-Compass ([2302.00586](https://arxiv.org/abs/2302.00586)) | Evaluation protocol: 6 axes, 17 measures | Open | Evaluation only, not data. |
| FinOL ([docs](https://finol.readthedocs.io/en/latest/background.html), [PyPI](https://pypi.org/project/finol/0.2.9)) | Online portfolio selection benchmark and library | Open source | Associated paper not verified. [unverified] |
| PyEPO ([2206.14234](https://arxiv.org/abs/2206.14234)); JAIR DFL benchmark ([2307.13565](https://arxiv.org/abs/2307.13565)) | Generic PtO/DFL libraries and benchmarks | Open source | Portfolio instances are synthetic [unverified]; no real-market DFL benchmark found. |
| OpenPM-Bench ([HF](https://huggingface.co/datasets/aslcai/OpenPM-Bench), [2608.09988](https://arxiv.org/abs/2608.09988)); CLQT ([2606.29771](https://arxiv.org/abs/2606.29771)); PortBench ([2605.27887](https://arxiv.org/abs/2605.27887)) | Point-in-time LLM-PM agent benchmarks | Open (HF), licence not checked | For LLM agents, not for DFL or optimization-layer methods. |
| Crypto exchange public dumps (e.g. Binance) [link not fetched this session] | Minute or daily bars, many assets | Free | High turnover; useful for cost-sensitive studies. Delisted coins are still a problem. |

**What is missing:**

1. No public, survivorship-aware, cost-aware benchmark compares DFL/PtO methods, DRL agents and classical baselines (1/N, GMV with Ledoit–Wolf, risk parity, momentum) under one protocol with statistical tests.
2. No standard non-stationarity split (rolling, regime-stratified, crisis windows) for portfolio learning.
3. No multi-mandate suite (long-only, long-short, cardinality, leverage, turnover caps), even though [2612.02021](https://arxiv.org/abs/2612.02021) shows mandates change what is learned.

## Gaps

**G-PF-1: Fair cross-paradigm benchmark for learned portfolios (DFL vs DRL vs classical).**

- *Gap:* No public benchmark compares end-to-end DFL, deep RL and strong classical baselines under one protocol: point-in-time or survivorship-free universes, realistic costs, rolling non-stationary splits, many seeds and multiple-testing-aware statistics.
- *Evidence:*
  - DRL robustness failures ([2306.10950](https://arxiv.org/abs/2306.10950))
  - PPO loses to buy-and-hold ([2611.35631](https://arxiv.org/abs/2611.35631))
  - Profit-only evaluation ([2302.00586](https://arxiv.org/abs/2302.00586))
  - Calls for "standardized benchmarking protocols" ([2512.10913](https://arxiv.org/abs/2512.10913), [2504.02281](https://arxiv.org/abs/2504.02281))
  - Cost-induced rank flips ([2607.00475](https://arxiv.org/abs/2607.00475))
  - DFL papers benchmark against PtO only ([2601.04062](https://arxiv.org/abs/2601.04062))
- *Why A/A\*:* Fits the datasets-and-benchmarks tracks (NeurIPS D&B, KDD ADS/benchmark, CIKM resource). A negative or clarifying result ("which paradigm wins, net of costs, under which mandate") is publishable and highly citable.
- *Feasibility:* High. It is mostly engineering. French industry portfolios, ETFs, liquid futures or crypto give survivorship-light universes without WRDS. Models are small, so one GPU is enough. Main risk: scope creep. Fix about 10 methods and 4 universes.

**G-PF-2: Constraint-induced gradient degeneracy in portfolio DFL.**

- *Gap:* When the portfolio layer has active constraints (long-only, cardinality, box, turnover), DFL gradients become sparse or zero for most parameters. No principled fix has been benchmarked across mandates (perturbation or Fenchel–Young smoothing, soft projections, constraint curricula, train-unconstrained-then-project).
- *Evidence:*
  - "most entries of the covariance matrix receive zero direct gradient", and +30% variance from mandate mismatch ([2612.02021](https://arxiv.org/abs/2612.02021))
  - Projection-layer alternatives ([Soft-Radial Projection 2602.03461](https://arxiv.org/abs/2602.03461))
  - KKT reformulations ([2609.21427](https://arxiv.org/abs/2609.21427))
  - Cardinality DFL ([ICML 2026, 2607.00581](https://arxiv.org/abs/2607.00581); [EJOR 2024](https://doi.org/10.1016/j.ejor.2024.08.030))
  - Generic surrogate losses ([2307.13565](https://arxiv.org/abs/2307.13565), [2402.03256](https://arxiv.org/abs/2402.03256))
- *Why A/A\*:* Clean ML question with theory (gradient support analysis) plus experiments. Fits ICML, NeurIPS or IJCAI. The ICML 2026 acceptance of a portfolio DFL paper shows the venue is receptive.
- *Feasibility:* Medium-high. Uses cvxpylayers or qpth on 50–500 assets on one GPU. Needs some convex-optimization maturity. Must check the Phase 2 overlap with 2612.02021 and 2602.03461 carefully.

**G-PF-3: Online, regime-adaptive decision-focused portfolio learning.**

- *Gap:* Portfolio DFL is trained offline with a fixed split. Online DFL with regret guarantees exists generically but has not been studied for portfolios under regime shifts, with turnover-aware regret.
- *Evidence:*
  - Online DFL, ICLR 2026 ([2505.13564](https://arxiv.org/abs/2505.13564))
  - Offline DFL portfolio papers ([2601.04062](https://arxiv.org/abs/2601.04062), [2409.09684](https://arxiv.org/abs/2409.09684))
  - Non-stationarity named as the core blocker ([2504.02281](https://arxiv.org/abs/2504.02281), [2512.10913](https://arxiv.org/abs/2512.10913))
  - OLPS literature has regret tools but no learned predictors ([1212.2129](https://arxiv.org/abs/1212.2129))
- *Why A/A\*:* Connects three communities (DFL, online learning, OLPS). Allows a theory-plus-empirics paper for NeurIPS, ICML or KDD.
- *Feasibility:* Medium. The regret analysis may be hard for an undergraduate. An empirical-first version (online DFL vs. rolling retraining vs. OLPS baselines on public data) is feasible on one GPU.

**G-PF-4: Calibrated uncertainty sets learned decision-focused for robust portfolios.**

- *Gap:* End-to-end DRO portfolios learn a robustness radius ([2206.05134](https://arxiv.org/abs/2206.05134)). Conformal end-to-end calibration exists for generic robust optimization ([2409.20534](https://arxiv.org/abs/2409.20534)). No work found combines time-series-valid (adaptive or weighted) conformal coverage with a decision-focused DRO or CVaR portfolio layer evaluated under regime shift.
- *Evidence:*
  - Costa & Iyengar: "not able to quantify and correct for the impact of model risk"
  - Conformal predictive portfolio selection ([2410.16333](https://arxiv.org/abs/2410.16333)) is not end-to-end. [abstract unread; verify]
  - High-dimensional DRO in econometrics ([2405.16989](https://arxiv.org/abs/2405.16989))
- *Why A/A\*:* Coverage guarantees plus decision quality is a strong ML story. Fits NeurIPS, ICML, AISTATS-style venues or KDD.
- *Feasibility:* Medium-high. Small convex layers and public data. Requires care with exchangeability; use known adaptive conformal methods.

**G-PF-5: Cost- and turnover-aware end-to-end training, not just cost-aware evaluation.**

- *Gap:* Most learned-portfolio methods optimize gross single-period objectives and add costs only in the backtest. Multi-period, cost-in-the-loss training exists only for convex MV (IPMO). Nothing was found for covariance-learning DFL, DRL reward shaping vs. differentiable cost layers, or nonlinear (square-root) impact.
- *Evidence:*
  - Gross vs net rank flips ([2607.00475](https://arxiv.org/abs/2607.00475))
  - Exploration noise raising trading as the failure mode ([2611.35631](https://arxiv.org/abs/2611.35631))
  - IPMO turnover penalties ([2512.11273](https://arxiv.org/abs/2512.11273))
  - Flat-fee evaluation ([2601.04062](https://arxiv.org/abs/2601.04062))
  - Covariance DFL papers ([2507.01918](https://arxiv.org/abs/2507.01918), [ICAIF'25 GMV](https://doi.org/10.1145/3768292.3770378)): unverified whether turnover is in their training loss
- *Why A/A\*:* Practically important, and a clear method contribution: differentiable multi-period backtester with an L1 or impact cost term, compared against RL. Fits ICAIF or KDD; NeurIPS if paired with a gradient-variance analysis.
- *Feasibility:* High. Differentiable backtesting is easy in PyTorch, and public daily data is enough. The impact model needs only stylized parameters.

**G-PF-6: Analytic-gradient multi-period policies as the fix for failing portfolio DRL.**

- *Gap:* Portfolio DRL fails largely through optimization and sample complexity, not capacity. No study has systematically replaced model-free policy gradients with backpropagation through a differentiable market simulator (known wealth dynamics plus learned or bootstrapped returns) and compared sample efficiency and robustness.
- *Evidence:*
  - "optimization under the training objective" ([2611.35631](https://arxiv.org/abs/2611.35631))
  - About 8,000 years of data needed ([2307.07694](https://arxiv.org/abs/2307.07694))
  - Robustness failures ([2306.10950](https://arxiv.org/abs/2306.10950))
  - Multi-period DFL as precursor ([2512.11273](https://arxiv.org/abs/2512.11273))
- *Why A/A\*:* Transfers a mainstream robotics idea (analytic policy gradients) to a domain where it fits unusually well. It produces a clear "why DRL fails and what works" narrative for NeurIPS, ICML or IJCAI.
- *Feasibility:* High. A single GPU and small MLP or transformer policies are enough. Main risk: prior work under different names ("direct policy search", "deep hedging-style" portfolio policies) must be checked in Phase 2.

**G-PF-7: Leakage-controlled LLM views inside a decision-focused optimizer.**

- *Gap:* LLM-generated signals or views are fed into portfolios (DINN [2502.00828](https://arxiv.org/abs/2502.00828), FinCon [2407.06567](https://arxiv.org/abs/2407.06567)). They are rarely trained decision-focused, for example as Black–Litterman views with DFL-learned confidence. They are also rarely evaluated on point-in-time benchmarks that control for pretraining look-ahead.
- *Evidence:*
  - 2026 benchmark wave built to fix leakage ([OpenPM](https://arxiv.org/abs/2608.09988), [CLQT](https://arxiv.org/abs/2606.29771), [BuySideFlow](https://arxiv.org/abs/2611.12966), [2605.24564](https://arxiv.org/abs/2605.24564))
  - Transformer DRL with Black–Litterman ([2402.16609](https://arxiv.org/abs/2402.16609)), via the OpenAlex record
- *Why A/A\*:* Sits at ACL/EMNLP Findings and ICAIF, with an LLM-plus-optimization novelty angle.
- *Feasibility:* Medium. Running a 7–8B open LLM on one consumer GPU is possible with quantization. Point-in-time news data and LLM knowledge cut-offs are the hard part. Overlaps with the LLM/NLP landscape file.

**Recommended shortlist for this researcher:**

- G-PF-1, G-PF-5 and G-PF-6 are the most feasible solo, need no WRDS, and fit together: benchmark plus method.
- G-PF-2 and G-PF-4 carry higher novelty but need convex-optimization depth.

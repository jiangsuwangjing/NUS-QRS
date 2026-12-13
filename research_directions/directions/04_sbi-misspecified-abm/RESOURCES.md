# Resources — Where Do Market Simulators Break? A Ground-Truth Benchmark for Per-Summary Misspecification Diagnostics, with an Audit of Daily Financial Agent-Based Models

*Direction 04 of 10. A self-contained resource pack for whoever carries out this direction. Generated 2026-12-13 from
every file written for this idea in Phases 1–7 (landscape, screening, deep dive, review, verification).*

**Pitch.** Robust SBI claims to tell a modeller *which* summary a simulator cannot reproduce, but no benchmark checks this against ground truth (Kelly et al.'s 2025 review notes that misspecification benchmarks are missing). We build one on two daily market ABMs with pre-registered per-summary labels and compare three mechanisms: RNPE's spike-and-slab π_j, RSNL's Γ_j, and plain predictive p-values. We then audit which stylized facts each ABM misses on index and BTC/ETH data, with controls for non-stationarity.

**Start here:** [proposal.md](proposal.md) (plan, method, evaluation, timeline) → [review.md](review.md) (what a hostile
reviewer attacked and how the plan changed) → [related_work.md](related_work.md) (annotated closest work) →
[novelty_check.md](novelty_check.md) (search logs you can re-run, Phase 7 citation audit) → [references.bib](references.bib).

Contents: 1. Reading list · 2. Closest prior work · 3. Datasets · 4. Code repositories · 5. Venues and deadlines ·
6. All papers cited in this direction (67) · 7. More papers found while screening this idea (12) · 8. Wider
context · 9. Tools for keeping the literature current · 10. Open checks before starting

## 1. Reading list and skills (in reading order)

Skills: normalising flows and NPE; MCMC (NumPyro); SBC and coverage; posterior predictive checks; GARCH/HAR basics; JAX.
1. Cont (2001) — the summaries.
2. Dyer et al. (JEDC 2024) — SBI for ABMs.
3. Talts et al. (1804.06788) SBC; Hermans et al. (2110.06581).
4. Kelly et al. (2503.12315) — misspecification review.
5. Ward et al. (2210.06564) — RNPE.
6. Kelly et al. (2301.13368) RSNL; then PRNPE (2602.18004).
7. Frazier, Robert, Rousseau (1708.01974) — pseudo-true theory.
8. Schmitt et al. (2406.03154); Wang, Evans, Nott (2504.09475).
9. Majewski et al. (JEDC 2020) — extended Chiarella.
10. Shao et al. (2609.24012) — protocol to beat.

## 2. Closest prior work (novelty delta)

These are the papers a reviewer will compare you against. Re-check them for new versions before submitting.

| | Market ABM | Real market data | Robust/localisation arms | Per-summary labels defined operationally | Compares localisation *mechanisms* | Drift controls on real data |
|---|---|---|---|---|---|---|
| Stillman et al. 2311.11913 | ✓ ZI, Chiarella | ✓ one case | ✗ | ✗ | ✗ | ✗ |
| DF-NPE 2610.35442 / ANTR 2601.06920 | ✓ BH, PGPS | ANTR: fit only | ✗ | ✗ | ✗ | ✗ |
| Shao et al. 2609.24012 | ✗ LLM social sim | ✓ | PPC only | ✗ | ✗ | held-out audit |
| RNPE 2210.06564 / PRNPE 2602.18004 / RSNL 2301.13368 | ✗ | ✗ | ✓ (one mechanism each) | intended corruptions only | ✗ | ✗ |
| Schmitt et al. 2406.03154 / Wang–Evans–Nott 2504.09475 | ✗ | ✗ | detection / conflict, not per-summary | ✗ | ✗ | ✗ |
| Kelly et al. review 2503.12315 | ✗ | ✗ | survey | names benchmark gap | ✗ | ✗ |
| **This work** | ✓ BH + Chiarella | ✓ S&P/indices + BTC/ETH | ✓ RNPE, RSNL, p-values, MMD gate | ✓ pre-registered | ✓ | ✓ within-window + GARCH-t/HAR reference |

## 3. Datasets

Copied from the proposal. "Link checked" notes come from alex's machine (2026-12-12/13); the cloud sandbox could not
open data hosts.

All public and free; no [WRDS] needed. Licences: FRED SP500 is S&P Dow Jones Indices data (personal use, no redistribution); Binance data under Binance's terms; code is Apache-2.0 (sbi) or MIT (rnpe, robust-sbi).
- **S&P 500 daily:** FRED SP500 (https://fred.stlouisfed.org/series/SP500). The CSV **starts 2016-12-12** (checked by reviewer, 2026-12-13). Longer history (2000–2026) comes from the unofficial Yahoo chart API for ^GSPC (https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC, returned 200 on 2026-12-12). It can break without notice and its terms restrict redistribution, so it is **cached in month 1** and only code is released. Extra indices (^NDX, ^RUT, ^STOXX50E, ^N225) come from the same endpoint (all returned 200 on 2026-12-13).
- **Crypto BTCUSDT/ETHUSDT:** Binance public data (https://data.binance.vision), free.
  - Spot daily and 1-second/1-minute klines and spot trades: checked OK.
  - Futures **bookTicker exists only ~2023-06 → 2024-03-30** (reviewer: 2023-06-01 and 2024-01-15 OK; 2020–22, 2024-03-31 onward and all of 2025 return 404). It is used only in the PGPS/ZI appendix, and no regime claims are made for spread summaries.
- **Code:** sbi (https://github.com/sbi-dev/sbi), RNPE (https://github.com/danielward27/rnpe) and robust-sbi (https://github.com/huangdaolang/robust-sbi), all checked OK. RSNL and PRNPE are reimplemented in NumPyro if the official code is not found.

## 4. Code repositories

- https://github.com/danielward27/rnpe — mentioned in proposal.md
- https://github.com/huangdaolang/robust-sbi — mentioned in proposal.md
- https://github.com/sbi-dev/sbi — mentioned in proposal.md

## 5. Venues and deadlines

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (only primary target; Stillman et al. 2023 and Dyer et al.'s gradient-assisted calibration appeared there). 2027 TBA, expect ~early August 2027. ICAIF 2026's deadline was 2 Aug, extended to 9 Aug (CFP mailing-list post; icaif2026.org not opened).
- **Fallback:** KDD 2028 ADS cycle 1 (TBA, expect ~late July 2027) or a NeurIPS 2027 SBI/finance workshop. NeurIPS main track dropped (no method contribution).

## 6. All papers cited in this direction

Every arXiv id and DOI that appears in this folder. Titles come from the arXiv API and OpenAlex (2026-12-13); all
were checked with `lit.py verify` in Phase 7. "Cited in" names the file(s) to open for the annotation.

| Title | First author | Year | Link | Cited in |
|---|---|---|---|---|
| Shared Perception, Individual Decisions: A Controllable and Scalable Financial Market Simulation | Cao et al. | 2026 | [arXiv:2611.18613](https://arxiv.org/abs/2611.18613) | novelty_check |
| Simulation-Efficient Double-Flow Neural Posterior Estimation for Agent-Based Models | Zhang et al. | 2026 | [arXiv:2610.35442](https://arxiv.org/abs/2610.35442) | novelty_check, proposal, references, related_work, review |
| Temporal-Difference Calibration of Black-Box Simulators | Zeng et al. | 2026 | [arXiv:2610.35311](https://arxiv.org/abs/2610.35311) | novelty_check |
| Market Impact Estimation via Causal Foundation Models | Thumm et al. | 2026 | [arXiv:2610.12537](https://arxiv.org/abs/2610.12537) | novelty_check, references |
| Scalable Diffusion SBI for Compositional Inference under Simulator Misspecification | Zaballa et al. | 2026 | [arXiv:2609.36950](https://arxiv.org/abs/2609.36950) | novelty_check, references, related_work |
| Testing, not presuming, adequacy: calibrating generative social simulators against emergent network structure | Shao et al. | 2026 | [arXiv:2609.24012](https://arxiv.org/abs/2609.24012) | novelty_check, proposal, references, related_work, review |
| Simulation-based Criticism of Complex Biological Models with Neural Evidence Estimation | Chatha et al. | 2026 | [arXiv:2609.22563](https://arxiv.org/abs/2609.22563) | novelty_check, references, related_work |
| LOB-ID: Evaluating Synthetic Market Data by Inception Distances | Bacalum et al. | 2026 | [arXiv:2608.13082](https://arxiv.org/abs/2608.13082) | novelty_check, references |
| Persona-Trained Monte Carlo: Estimating Market-Outcome Distributions via Swarms of Persona-Conditioned Neural Policy Bots in a Limit Order Book | Ishbulatov | 2026 | [arXiv:2606.29556](https://arxiv.org/abs/2606.29556) | novelty_check, references |
| Learning the distance for ABC and localized neural posterior estimation | Wang et al. | 2026 | [arXiv:2606.22981](https://arxiv.org/abs/2606.22981) | novelty_check, references |
| Misspecification in amortized X-ray spectral inference: a detection benchmark, a gain shift three schemes cannot see, and marginalizing it out | Akbari | 2026 | [arXiv:2606.17098](https://arxiv.org/abs/2606.17098) | novelty_check, references |
| MA-SBI: Misspecification-Aware Simulation-Based Inference via Side-Channel Guidance | V et al. | 2026 | [arXiv:2606.16923](https://arxiv.org/abs/2606.16923) | novelty_check, references, related_work |
| Information-Preserving Domain Transfer with Unlabeled Data in Misspecified Simulation-Based Inference | Jang et al. | 2026 | [arXiv:2605.05652](https://arxiv.org/abs/2605.05652) | novelty_check, references, related_work |
| Preconditioned Robust Neural Posterior Estimation for Misspecified Simulators | Kelly et al. | 2026 | [arXiv:2602.18004](https://arxiv.org/abs/2602.18004) | novelty_check, proposal, references, related_work, review |
| Neural Network-Based Parameter Estimation of a Labour Market Agent-Based Model | Alves et al. | 2026 | [arXiv:2602.15572](https://arxiv.org/abs/2602.15572) | novelty_check, references, review |
| Minimum Distance Summaries for Robust Neural Posterior Estimation | Khoo et al. | 2026 | [arXiv:2602.09161](https://arxiv.org/abs/2602.09161) | novelty_check, proposal, references, related_work, review |
| Amortized Simulation-Based Inference in Generalized Bayes via Neural Posterior Estimation | Sun et al. | 2026 | [arXiv:2601.22367](https://arxiv.org/abs/2601.22367) | novelty_check, proposal, references, related_work |
| Adapting Neural Posterior Estimators for Simulation-Based Inference in Agent-Based Models | Zhang et al. | 2026 | [arXiv:2601.07413](https://arxiv.org/abs/2601.07413) | novelty_check, proposal, references, related_work, review |
| Calibrating Agent-Based Financial Markets Simulators with Pretrainable Automatic Posterior Transformation-Based Surrogates | Jiang et al. | 2026 | [arXiv:2601.06920](https://arxiv.org/abs/2601.06920) | novelty_check, proposal, references, related_work |
| Robust Methods for Simulation-based Inference under Model Misspecification | Kelly | 2026 | [doi:10.5204/thesis.eprints.266874](https://doi.org/10.5204/thesis.eprints.266874) — Queensland University of Technology | novelty_check, references |
| Assessing Parameter Identifiability in Agent-Based Models with Bayesian Amortized Inference | Renzini | 2026 | [doi:10.18564/jasss.6393](https://doi.org/10.18564/jasss.6393) — Journal of Artificial Societies and Social Simulation | novelty_check, review |
| EvoMarket: A scalable financial market simulator with self-correction | Zhong et al. | 2026 | [doi:10.1016/j.simpat.2026.103351](https://doi.org/10.1016/j.simpat.2026.103351) — Simulation Modelling Practice and Theory | novelty_check, references |
| Estimation of agent-based models using the Wasserstein distance | Manzan et al. | 2026 | [doi:10.1016/j.jedc.2026.105444](https://doi.org/10.1016/j.jedc.2026.105444) — Journal of Economic Dynamics and Control | novelty_check, references, related_work |
| Wealth, cost, and misperception: Empirical estimation of three interaction channels in a financial–macroeconomic agent-based model | Kukačka et al. | 2026 | [doi:10.1016/j.jebo.2026.107658](https://doi.org/10.1016/j.jebo.2026.107658) — Journal of Economic Behavior & Organization | novelty_check, references |
| Right Place, Right Time: Market Simulation-based RL for Execution Optimisation | Olby et al. | 2025 | [arXiv:2510.22206](https://arxiv.org/abs/2510.22206) | novelty_check, references, related_work |
| Flow Matching Calibration for Simulation-Based Inference under Model Misspecification | Ruhlmann et al. | 2025 | [arXiv:2509.23385](https://arxiv.org/abs/2509.23385) | novelty_check, references, related_work |
| Robust Amortized Simulation-Based Inference via Learned Error Models | O'Callaghan et al. | 2025 | [arXiv:2509.05724](https://arxiv.org/abs/2509.05724) | novelty_check, references, related_work, review |
| Automatic Differentiation of Agent-Based Models | Quera-Bofarull et al. | 2025 | [arXiv:2509.03303](https://arxiv.org/abs/2509.03303) | novelty_check, proposal, references, related_work |
| Robust Simulation Based Inference | Tomaselli et al. | 2025 | [arXiv:2508.02404](https://arxiv.org/abs/2508.02404) | novelty_check, references, related_work |
| Robust Bayesian methods using amortized simulation-based inference | Yuyan et al. | 2025 | [arXiv:2504.09475](https://arxiv.org/abs/2504.09475) | novelty_check, proposal, references, related_work, review |
| Towards Calibrating Financial Market Simulators with High-frequency Data | Yang et al. | 2025 | [arXiv:2504.00538](https://arxiv.org/abs/2504.00538) | novelty_check, proposal, references, related_work |
| Simulation-based Bayesian inference under model misspecification | Kelly et al. | 2025 | [arXiv:2503.12315](https://arxiv.org/abs/2503.12315) | novelty_check, proposal, references, related_work, review |
| Let's say we are not sure: model uncertainty in finance from a machine learning perspective | Limmer | 2025 | [doi:10.5287/ora-koqbarkqn](https://doi.org/10.5287/ora-koqbarkqn) — Oxford University Research Archive (ORA) (University of Oxford) | novelty_check, references |
| Interpretable Market Simulations via Optimal Transport: Power Law Decomposition and Implications for Market Design | Hashimoto et al. | 2025 | [doi:10.1145/3768292.3770338](https://doi.org/10.1145/3768292.3770338) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references |
| Tests for model misspecification in simulation-based inference: from local distortions to global model checks | Montel et al. | 2024 | [arXiv:2412.15100](https://arxiv.org/abs/2412.15100) | novelty_check, proposal, references, related_work |
| sbi reloaded: a toolkit for simulation-based inference workflows | Boelts et al. | 2024 | [arXiv:2411.17337](https://arxiv.org/abs/2411.17337) | novelty_check, references, related_work |
| MarS: a Financial Market Simulation Engine Powered by Generative Foundation Model | Li et al. | 2024 | [arXiv:2409.07486](https://arxiv.org/abs/2409.07486) | novelty_check, references |
| Alleviating Non-identifiability: a High-fidelity Calibration Objective for Financial Market Simulation with Multivariate Time Series Data | Wang et al. | 2024 | [arXiv:2407.16566](https://arxiv.org/abs/2407.16566) | novelty_check, proposal, references, related_work |
| Detecting Model Misspecification in Amortized Bayesian Inference with Neural Networks: An Extended Investigation | Schmitt et al. | 2024 | [arXiv:2406.03154](https://arxiv.org/abs/2406.03154) | novelty_check, proposal, references, related_work, review |
| Addressing Misspecification in Simulation-based Inference through Data-driven Calibration | Wehenkel et al. | 2024 | [arXiv:2405.08719](https://arxiv.org/abs/2405.08719) | novelty_check, references, related_work |
| Black-box Bayesian inference for agent-based models | Dyer et al. | 2024 | [doi:10.1016/j.jedc.2024.104827](https://doi.org/10.1016/j.jedc.2024.104827) — Journal of Economic Dynamics and Control | novelty_check, references, related_work |
| Detecting Model Misspecification in Amortized Bayesian Inference with Neural Networks | Schmitt et al. | 2024 | [doi:10.1007/978-3-031-54605-1_35](https://doi.org/10.1007/978-3-031-54605-1_35) — Lecture notes in computer science | novelty_check, references |
| Deep Calibration of Market Simulations using Neural Density Estimators and Embedding Networks | Stillman et al. | 2023 | [arXiv:2311.11913](https://arxiv.org/abs/2311.11913) | novelty_check, proposal, references, related_work, review |
| Learning Robust Statistics for Simulation-based Inference under Model Misspecification | Huang et al. | 2023 | [arXiv:2305.15871](https://arxiv.org/abs/2305.15871) | novelty_check, proposal, references, related_work |
| Bayesian calibration of differentiable agent-based models | Quera-Bofarull et al. | 2023 | [arXiv:2305.15340](https://arxiv.org/abs/2305.15340) | novelty_check, proposal, references, related_work, review |
| Generalized Bayesian Inference for Scientific Simulators via Amortized Cost Estimation | Gao et al. | 2023 | [arXiv:2305.15208](https://arxiv.org/abs/2305.15208) | novelty_check, references, related_work |
| Misspecification-robust Sequential Neural Likelihood for Simulation-based Inference | Kelly et al. | 2023 | [arXiv:2301.13368](https://arxiv.org/abs/2301.13368) | novelty_check, proposal, references, related_work, review |
| Deep Calibration of Market Simulations using Neural Density Estimators and Embedding Networks | Stillman et al. | 2023 | [doi:10.1145/3604237.3626881](https://doi.org/10.1145/3604237.3626881) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references, related_work |
| Gradient-Assisted Calibration for Financial Agent-Based Models | Dyer et al. | 2023 | [doi:10.1145/3604237.3626857](https://doi.org/10.1145/3604237.3626857) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references, related_work |
| Robust Neural Posterior Estimation and Statistical Model Criticism | Ward et al. | 2022 | [arXiv:2210.06564](https://arxiv.org/abs/2210.06564) | novelty_check, proposal, references, related_work, review |
| Investigating the Impact of Model Misspecification in Neural Simulation-based Inference | Cannon et al. | 2022 | [arXiv:2209.01845](https://arxiv.org/abs/2209.01845) | novelty_check, references, related_work |
| Understanding intra-day price formation process by agent-based financial market simulation: calibrating the extended chiarella model | Gao et al. | 2022 | [arXiv:2208.14207](https://arxiv.org/abs/2208.14207) | novelty_check, references, related_work |
| Detecting Model Misspecification in Amortized Bayesian Inference with Neural Networks | Schmitt et al. | 2021 | [arXiv:2112.08866](https://arxiv.org/abs/2112.08866) | novelty_check, references, related_work |
| A Trust Crisis In Simulation-Based Inference? Your Posterior Approximations Can Be Unfaithful | Hermans et al. | 2021 | [arXiv:2110.06581](https://arxiv.org/abs/2110.06581) | novelty_check, proposal, references, related_work |
| Estimation of agent-based models using Bayesian deep learning approach of BayesFlow | SHIONO | 2021 | [doi:10.1016/j.jedc.2021.104082](https://doi.org/10.1016/j.jedc.2021.104082) — Journal of Economic Dynamics and Control | novelty_check, references, related_work |
| Get real: realism metrics for robust limit order book market simulations | Vyetrenko et al. | 2020 | [doi:10.1145/3383455.3422561](https://doi.org/10.1145/3383455.3422561) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references, related_work |
| A Comparison of Economic Agent-Based Model Calibration Methods | Platt | 2019 | [arXiv:1902.05938](https://arxiv.org/abs/1902.05938) | novelty_check, references, related_work |
| Approximate Bayesian Computation with the Wasserstein Distance | Bernton et al. | 2019 | [doi:10.1111/rssb.12312](https://doi.org/10.1111/rssb.12312) — Journal of the Royal Statistical Society Series B (Statistical Methodology) | novelty_check, references, related_work |
| Co-existence of trend and value in financial markets: Estimating an extended Chiarella model | Majewski et al. | 2019 | [doi:10.1016/j.jedc.2019.103791](https://doi.org/10.1016/j.jedc.2019.103791) — Journal of Economic Dynamics and Control | novelty_check, references, related_work |
| Validating Bayesian Inference Algorithms with Simulation-Based Calibration | Talts et al. | 2018 | [arXiv:1804.06788](https://arxiv.org/abs/1804.06788) | novelty_check, proposal, references, related_work |
| Model Misspecification in ABC: Consequences and Diagnostics | Frazier et al. | 2017 | [arXiv:1708.01974](https://arxiv.org/abs/1708.01974) | novelty_check, proposal, references, related_work |
| Benchmark Dataset for Mid-Price Forecasting of Limit Order Book Data with Machine Learning Methods | Ntakaris et al. | 2017 | [arXiv:1705.03233](https://arxiv.org/abs/1705.03233) | novelty_check, references, related_work |
| Bayesian estimation of agent-based models | Grazzini et al. | 2017 | [doi:10.1016/j.jedc.2017.01.014](https://doi.org/10.1016/j.jedc.2017.01.014) — Journal of Economic Dynamics and Control | novelty_check, references, related_work |
| Estimation of ergodic agent-based models by simulated minimum distance | Grazzini et al. | 2014 | [doi:10.1016/j.jedc.2014.10.006](https://doi.org/10.1016/j.jedc.2014.10.006) — Journal of Economic Dynamics and Control | novelty_check, references, related_work |
| Multi-agent-based Order Book Model of financial markets | Preis et al. | 2006 | [doi:10.1209/epl/i2006-10139-0](https://doi.org/10.1209/epl/i2006-10139-0) — Europhysics Letters (EPL) | novelty_check, references, related_work |
| Empirical properties of asset returns: stylized facts and statistical issues | Cont | 2001 | [doi:10.1080/713665670](https://doi.org/10.1080/713665670) — Quantitative Finance | novelty_check, references, related_work |
| *(title not resolved by OpenAlex — see the citing file)* | | | [doi:10.1016/s0165-1889(98](https://doi.org/10.1016/s0165-1889(98) | novelty_check, references, related_work |

## 7. More papers found while screening this idea

Papers that appear in the screening notes for this idea ([sbi-misspecified-abm](../../02_screening/sbi-misspecified-abm.md), [sim2real-posterior-randomization](../../02_screening/sim2real-posterior-randomization.md)) but not in the final folder. They include the
papers that killed earlier versions of the idea, and adjacent work. Use them for related-work sections and for
avoiding ideas that are already taken.

| Title | First author | Year | Link | Screening note |
|---|---|---|---|---|
| Adversarial Training for Deep Hedging in Nonstationary Markets | Schneider et al. | 2026 | [arXiv:2610.07162](https://arxiv.org/abs/2610.07162) | sim2real-posterior-randomization |
| Can AI Make Money in Crypto? Measuring the Gap from Backtests to Real Markets | Yu et al. | 2026 | [arXiv:2609.34510](https://arxiv.org/abs/2609.34510) | sim2real-posterior-randomization |
| SAiFE-gym: Model-based Environments for Automated Market Making with Concentrated Liquidity | Chionas et al. | 2026 | [arXiv:2609.17788](https://arxiv.org/abs/2609.17788) | sim2real-posterior-randomization |
| Machine learning-assisted calibration of Agent-based Models: surrogate-based optimization with Genetic Algorithm and Particle Swarm Optimization | Habtemariam et al. | 2026 | [arXiv:2609.13247](https://arxiv.org/abs/2609.13247) | sbi-misspecified-abm |
| Deep Learning of Robust Market Making under Regime-Switching Order Flow | Moret et al. | 2026 | [arXiv:2609.11614](https://arxiv.org/abs/2609.11614) | sim2real-posterior-randomization |
| EvoMarket: A High-Fidelity and Scalable Financial Market Simulator | Zhong et al. | 2026 | [arXiv:2604.18046](https://arxiv.org/abs/2604.18046) | sbi-misspecified-abm |
| JaxMARL-HFT: GPU-Accelerated Large-Scale Multi-Agent Reinforcement Learning for High-Frequency Trading | Mohl et al. | 2025 | [arXiv:2511.02136](https://arxiv.org/abs/2511.02136) | sim2real-posterior-randomization |
| Distributional Adversarial Attacks and Training in Deep Hedging | He et al. | 2025 | [arXiv:2508.14757](https://arxiv.org/abs/2508.14757) | sim2real-posterior-randomization |
| Towards a fast and robust deep hedging approach | Schmid et al. | 2025 | [arXiv:2504.16436](https://arxiv.org/abs/2504.16436) | sim2real-posterior-randomization |
| BayesSimIG: Scalable Parameter Inference for Adaptive Domain Randomization with IsaacGym | Antonova et al. | 2021 | [arXiv:2107.04527](https://arxiv.org/abs/2107.04527) | sim2real-posterior-randomization |
| Robust deep hedging | Lütkebohmert et al. | 2021 | [arXiv:2106.10024](https://arxiv.org/abs/2106.10024) | sim2real-posterior-randomization |
| BayesSim: adaptive domain randomization via probabilistic inference for robotics simulators | Ramos et al. | 2019 | [arXiv:1906.01728](https://arxiv.org/abs/1906.01728) | sim2real-posterior-randomization |

## 8. Wider context

- Area landscapes (state of the art 2023–26, open problems quoted from papers, weaknesses, public data, gaps): [generative_simulation](../../00_landscape/generative_simulation.md), [stats_methods](../../00_landscape/stats_methods.md).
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

Cache Yahoo/Binance daily data early (sources can change); confirm sbi/NumPyro RNPE and RSNL implementations run.

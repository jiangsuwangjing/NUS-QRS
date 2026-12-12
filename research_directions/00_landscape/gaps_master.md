# Gaps master list (Phase 1 merge)

Merged from the 12 area files in this folder. Each merged gap (`GM-xx`) lists the area gaps it absorbs; the
evidence (citations, quotes, links) is in the area file under the original ID. Crowding notes come from the
area agents' query logs (Dec 2026).

Area files: [asset_pricing](asset_pricing.md) (AP) · [ts_forecasting](ts_forecasting.md) (TS) ·
[microstructure](microstructure.md) (MS) · [portfolio](portfolio.md) (PF) · [derivatives](derivatives.md) (DV) ·
[risk](risk.md) (RK) · [generative_simulation](generative_simulation.md) (GS) · [nlp_llm_altdata](nlp_llm_altdata.md) (NLP) ·
[llm_agents](llm_agents.md) (AG) · [industry_firm](industry_firm.md) (IF) · [market_integrity](market_integrity.md) (MI) ·
[stats_methods](stats_methods.md) (SM)

## Crowding map (where *not* to go head-on)
- Point-in-time / look-ahead-free **text** LLMs (ChronoBERT/ChronoGPT, DatedGPT, look-ahead benchmarks and detection tests): very crowded 2025–26 (NLP, SM).
- New LLM trading-agent **frameworks**; since mid-2026 also generic agent **audits/critiques** (AG).
- LLM collusion in Bertrand pricing games: ~70 arXiv papers, >15 in Sep–Dec 2026 (MI).
- Generative implied-volatility surface models (VAE/GAN/diffusion/flow) (DV).
- Conformal VaR papers (SM, RK); e-value gates for LLM alpha search (4+ papers Aug–Nov 2026) (SM).

---

## A. Validity: leakage, contamination and point-in-time data
| ID | Gap | Absorbs | Notes |
|---|---|---|---|
| GM-A1 | Time-series foundation models (TSFMs) are evaluated on financial series without any audit of pretraining-corpus overlap or post-cutoff test windows; contamination work in finance is almost all about text LLMs. | TS-1, SM-6, RK-1 (contamination part), TS-6 | Not crowded for TSFMs specifically. |
| GM-A2 | The "anonymize the firm" defence used by LLM fundamental-analysis papers has never been attacked: can LLMs re-identify firms from anonymized statements / snippets? | IF-6 | One flagship paper in this line was withdrawn (2407.17866). |
| GM-A3 | LLM look-ahead bias is measured only for US-English; non-English / Asian markets unmeasured. | NLP-1 | Core PIT area crowded; this angle not. |
| GM-A4 | Memorisation premium in agent / signal returns not identified causally (staggered model cutoffs as natural experiment). | AG-4, NLP-4, AP-1 | Close neighbours exist (see llm_agents.md). |
| GM-A5 | LLM market simulators validated on periods their LLMs may have memorised. | GS-3 | |
| GM-A6 | Macro nowcasting never combines point-in-time text with real-time data vintages (ALFRED) and density forecasts. | IF-5 | |

## B. Evaluation rigour, benchmarks and reproducibility
| ID | Gap | Absorbs | Notes |
|---|---|---|---|
| GM-B1 | No principled evaluation design for LLM-trading-agent benchmarks and live arenas: variance components, power, paired sequential tests. | AG-1 | Strongest stats candidate in AG. |
| GM-B2 | Deep stock-prediction claims (KDD/CIKM, Qlib zoo) not re-tested with model confidence sets / e-values / seed accounting. | SM-2, TS-7, AP-2 | QuantBench: seed noise ≈ reported gains. |
| GM-B3 | Relational (graph) stock prediction never placebo-tested (shuffled / degree-matched graphs, PIT edges). | IF-2 | |
| GM-B4 | Deep/RL hedging lacks a real-quote, cost-aware benchmark; deep hedgers lose to classical cost-aware rules on Deribit. | DV-1 | |
| GM-B5 | Learned portfolios: no fair DFL vs DRL vs classical benchmark with survivorship-free data and costs. | PF-1 | |
| GM-B6 | LOB forecasting has no shift-aware, cost-aware benchmark on redistributable data; FI-2010 flawed. | MS-1 | |
| GM-B7 | Multi-agent LLM trading never compared to a single agent at equal token budget, net of cost. | AG-2 | |
| GM-B8 | Which fidelity metrics for synthetic financial data predict downstream decision quality is unknown. | GS-1, DV-6 | |
| GM-B9 | Credit PD models (incl. tabular FMs) not evaluated out-of-time *and* under reject-inference sampling bias together. | RK-5 | |
| GM-B10 | Rubric / LLM-judge scores for financial-analysis agents not validated against realised outcomes. | AG-6 | |

## C. Uncertainty quantification and calibration
| ID | Gap | Absorbs | Notes |
|---|---|---|---|
| GM-C1 | No finite-sample FDR guarantee for the *set* of stocks selected, under factor dependence and serial dependence. | SM-1 | |
| GM-C2 | No anytime-valid online calibration/backtest targeting Expected Shortfall (not only VaR). | RK-2, TS-4 | Screen vs 2610.17681. |
| GM-C3 | Online conformal under-covers in stress states; no learned-regime conditional coverage. | SM-4, TS-4, AP-4 | Conformal VaR crowded. |
| GM-C4 | No distribution-free bands for neural IV surfaces that respect no-arbitrage shape constraints. | DV-5 | |
| GM-C5 | LOB forecast / fill-probability uncertainty under shift, and its use in quoting, almost unstudied. | MS-3 | |
| GM-C6 | Earnings / financial-statement forecasts: no public calibrated benchmark respecting accounting identities and delistings. | IF-4 | |
| GM-C7 | LLM text signals not calibrated / conformalised under temporal shift. | NLP-3 | |
| GM-C8 | Valid inference with LLM-generated text variables in finance panels (prediction-powered inference under dependence). | NLP-2 | |
| GM-C9 | Systemic-risk models ignore uncertainty from reconstructing unobserved interbank networks. | RK-7 | |

## D. Multiple testing and discovery
| ID | Gap | Absorbs | Notes |
|---|---|---|---|
| GM-D1 | LLM/AutoML factor mining lacks sequential FDR control under dependence and costs. | AP-3, SM-3 | Crowded since Aug 2026. |
| GM-D2 | Predictive multiplicity (Rashomon effect) of ML risk models not quantified as model risk / capital variance. | RK-8 | |

## E. Decision-focused and cost-aware learning
| ID | Gap | Absorbs | Notes |
|---|---|---|---|
| GM-E1 | Portfolio constraints give zero/degenerate gradients in decision-focused learning. | PF-2 | |
| GM-E2 | Costs and turnover enter only at evaluation, not training (except convex MV). | PF-5, MS-6 | |
| GM-E3 | Differentiable-backtester analytic policy gradients as an alternative to failing portfolio DRL, untested. | PF-6 | |
| GM-E4 | Hedgers over-trade; no inaction-biased (no-trade-band) policies trained on real data / offline RL. | DV-2 | |
| GM-E5 | No cost-aware rule for when to call the expensive LLM in a trading loop. | AG-3 | |
| GM-E6 | No leakage-free test of "calibrated LLM signal + classical sizing" vs end-to-end agents; LLM views in DFL. | AG-5, PF-7 | |
| GM-E7 | Online, regime-adaptive DFL for portfolios absent. | PF-3, PF-4 | |

## F. Non-stationarity, regimes and transfer
| ID | Gap | Absorbs | Notes |
|---|---|---|---|
| GM-F1 | Countries in global factor data unused as environments for invariant / DRO learning. | AP-6, SM-7 | Must beat KDD'26 baselines. |
| GM-F2 | No theory-backed retraining window + shift-triggered retraining for return models; economic cost of drift unmeasured. | SM-5, NLP-6 | |
| GM-F3 | TSFMs at regime breaks: degradation, retrieval of analogue periods as context. | TS-5 | |
| GM-F4 | Robust/adaptive hedging tested on synthetic perturbations, not real regime shifts. | DV-3 | |
| GM-F5 | Cross-underlying transfer for IV surfaces (liquid → illiquid) judged by downstream use. | DV-4 | Generative IV crowded. |
| GM-F6 | TSFMs vs Log-HAR for realized vol; multivariate TSFMs for spillovers. | TS-2, TS-3 | |
| GM-F7 | Regime-conditional generators not tested forward in time / on tail dependence. | GS-7 | |

## G. Generative models and simulators
| ID | Gap | Absorbs | Notes |
|---|---|---|---|
| GM-G1 | Memorisation / data copying by financial time-series generators unmeasured. | GS-2 | |
| GM-G2 | Generative LOB models not tested interventionally (impact shape and decay). | MS-2 | |
| GM-G3 | Market ABMs calibrated as if well-specified; no misspecification-aware calibration with posterior predictive checks. | GS-5 | |
| GM-G4 | Sim-to-real transfer of agents trained in simulators rarely tested. | GS-6 | |
| GM-G5 | No real-data benchmark for tail faithfulness of generative stress scenarios. | RK-3 | |
| GM-G6 | LLM trader populations not calibrated to real behaviour (13F); heterogeneity ↔ stylized facts unmeasured. | GS-4 | |
| GM-G7 | LLM stress narratives not tied to calibrated tail generators. | RK-4 | LLM direction. |

## H. Interpretability
| ID | Gap | Absorbs | Notes |
|---|---|---|---|
| GM-H1 | LOB foundation model internals barely studied. | MS-5 | Screen vs ICAIF'26 SSM interpretability paper. |
| GM-H2 | Deep factor model latents never labelled with the ~200 published anomaly signals (concept probes). | AP-7 | |
| GM-H3 | Attribution stability across regimes vs ground truth. | SM-8 | Weak A* fit. |

## I. Firms, industries and their data
| ID | Gap | Absorbs | Notes |
|---|---|---|---|
| GM-I1 | No public PIT supply-chain graph from EDGAR with dated edges + link prediction + spillover tasks. | IF-1 | |
| GM-I2 | No PIT industry classification / firm similarity scored on economic criteria vs GICS/SIC/TNIC. | IF-3 | |
| GM-I3 | No public M&A target / pair prediction benchmark (temporal link prediction from EDGAR). | IF-7 | |
| GM-I4 | No open PIT alternative-data panel for ML venues. | NLP-7 | |
| GM-I5 | Capital-allocation ML absent from ML venues (flagged by IF agent). | IF (note) | |

## J. Market integrity, AI ecology and market design
| ID | Gap | Absorbs | Notes |
|---|---|---|---|
| GM-J1 | Collusion detection for learning agents in *financial* markets with causal controls. | MI-1, MS-7 | |
| GM-J2 | LLM-induced correlated trading in real markets not identified with many events. | MI-2 | |
| GM-J3 | Decorrelating LLM agent populations without losing accuracy (information aggregation). | MI-3, AG-7 | |
| GM-J4 | Manipulation detectors lack real / adversarial ground truth. | MI-4 | |
| GM-J5 | Prediction-market manipulation (text + order flow) on Polymarket. | MI-5, NLP-8 | |
| GM-J6 | Market-level amplification of fake-news attacks when traders share a model. | MI-6 | |
| GM-J7 | AMM dynamic-fee designs not evaluated off-policy on logged on-chain data. | MI-7 | |
| GM-J8 | Mechanisms robust to miscalibrated, correlated LLM bidders. | MI-8 | Hard for solo undergrad. |

## K. Off-policy evaluation of trading policies
| ID | Gap | Absorbs | Notes |
|---|---|---|---|
| GM-K1 | Execution / market-making RL evaluated only in simulators; no OPE on historical data with explicit impact model. | MS-4 | |

## L. Credit and fairness
| ID | Gap | Absorbs | Notes |
|---|---|---|---|
| GM-L1 | Credit fairness measured only on accepted applicants; no partial-identification bounds. | RK-6 | |

# Market Microstructure, Limit Order Books, Execution and Market Making — Landscape (Phase 1)

*Compiled December 2026. Verification rule: every paper below was seen in a fetched page or a search result with its title and link. Where only the title and link were seen (abstract not read), the entry is marked "(title-level)". Venues come from the arXiv page, OpenAlex `primary_location`, Crossref or the proceedings page; "per OpenAlex" means OpenAlex's venue field, which should be double-checked before citing. The WebFetch budget ran out partway through, so LOBERT, MarS, JaxMARL-HFT, UQ-LOB and several 2026 RL papers are verified at the title/link level only. Their limitations sections were not read.*

## Scope

- **Forecasting from the limit order book (LOB):** mid-price and trend prediction (DeepLOB lineage, TLOB/MLPLOB), the LOBCAST benchmark and critiques of FI-2010, representation learning, fill-probability and survival models, and uncertainty-aware forecasting.
- **Generative and foundation models of order flow:** token-level autoregressive state-space models (LOBS5 and successors), LOBERT, MarS, TradeFM, diffusion and GAN generators, hybrid queue-reactive and Hawkes models, and how these are evaluated (LOB-Bench, LOB-Impact).
- **Simulation and RL for execution and market making:** JAX-LOB, JaxMARL-HFT, ABIDES-MARL and mbt-gym; PPO and deep-Q agents; robust and adversarial market making; multi-agent effects such as collusion and adverse selection.
- **Price impact and cross-impact:** metaorder impact, order-flow imbalance (OFI), and impact that emerges inside generative models.
- **Data:** FI-2010, LOBSTER (NASDAQ ITCH reconstruction), and crypto exchange feeds (Binance, Bybit, Tardis.dev).

Out of scope: DeFi automated market makers (AMMs) and LLM news-driven trading, except where they touch the order book.

## Query log

| # | Source | Query | Notable hits |
|---|---|---|---|
| 1 | OpenAlex | `search=limit order book deep learning`, from 2023, sorted by citations | Noise only (GPT-4 report, etc.). Free-text search plus citation sort is unusable here, so later queries switched to `title.search`. |
| 2 | WebSearch (arXiv) | `site:arxiv.org LOBCAST benchmark limit order book stock price trend forecasting` | LOBCAST 2308.01915; Springer journal version (DOI 10.1007/s10462-024-10715-4) |
| 3 | WebSearch (arXiv) | `site:arxiv.org generative limit order book foundation model 2025` | LOBERT 2511.12563 (NeurIPS 2025 virtual page); TradeFM 2602.23784; SSM interpretability 2610.28753 |
| 4 | OpenAlex | `filter=title.search:limit order book, from 2023`, sorted by citations (50 rows) | LOBS5 (ICAIF'23), JAX-LOB (ICAIF'23), microstructural guide (QF 2025), LOB-Bench, TLOB, SimLOB, LiT, diffusion LOB, queue-reactive and DL, neural Hawkes market making, Reality Gap 2603.24137 |
| 5 | arXiv html | TradeFM 2602.23784 | Limitations: spread modelling, model vs. simulator fidelity, downstream validation |
| 6 | arXiv abs | 2610.28753 | Probing and steering a Mamba-3 LOB foundation model |
| 7 | WebSearch (arXiv) | `site:arxiv.org reinforcement learning market making limit order book 2025` | 2509.12456, 2510.27334, 2608.18195 (multi-level market making), 2511.15262 |
| 8 | OpenAlex | `title.search:optimal execution reinforcement learning`, from 2023 | 2402.12049 (Appl. Math. Finance), ABIDES-MARL 2511.02016, collusion papers 2605.20348 and 2610.00619, 2411.06389 |
| 9 | OpenAlex | `title.search:market making`, from 2023 | Mostly DeFi AMM and behavioural noise, so discarded |
| 10 | arXiv html | LOBCAST 2308.01915v2 | FI-2010 critique, generalisation drop (verbatim quotes) |
| 11 | WebSearch (arXiv) | `site:arxiv.org crypto limit order book dataset benchmark deep learning Binance high-frequency` | 2506.05764 (Bybit BTC), OpenMarket 2607.26245, conditional-diffusion LOB forecasting 2610.25495 |
| 12 | arXiv abs | 2506.05764 | Simple models match DeepLOB on crypto LOB data |
| 13 | WebSearch (arXiv) | `site:arxiv.org price impact deep learning order flow metaorder 2024 2025` | LOB-Impact Benchmark 2610.27100, Modeling metaorder impact 2503.05254, explainable price–trade dynamics 2609.06085 |
| 14 | arXiv abs | LOB-Impact 2610.27100 | Emergent impact exponents 0.63–1.21; no impact decay observed |
| 15 | OpenAlex | `title.search:price impact`, from 2023 | Macro and energy noise, so discarded |
| 16 | arXiv abs | LOB-Bench 2502.09172 | Evaluation metrics for generated LOBSTER messages |
| 17 | WebSearch (OpenReview) | `site:openreview.net limit order book` | Returned arXiv mirrors: LOB simulation review 2402.17359, representation-learning benchmark 2505.02139 |
| 18 | arXiv abs | 2403.09267 | LOBFrame; accuracy does not equal tradability |
| 19 | WebSearch | `MarS financial market simulation engine generative foundation model ICLR 2025` | MarS 2409.07486, ICLR 2025 proceedings page |
| 20 | arXiv html | TLOB 2502.15757v3 | Predictability decay, label bias, spread-threshold labelling |
| 21 | WebSearch (ACM DL) | `site:dl.acm.org ICAIF 2025 limit order book` | DiffVolume (ICAIF'25, via Crossref), Painting the market 2509.05107 |
| 22 | Crossref API | 10.1145/3768292.3770413 | DiffVolume metadata (ICAIF '25, Singapore) |
| 23 | arXiv abs | 2603.24137 | Large-tick interactive simulator; latency and impact kernel |
| 24 | arXiv abs | 2509.12456 | PPO market maker in a non-stationary simulator |
| 25 | arXiv html | 2510.27334 | Adverse selection of TWAP by an RL market maker; limitations quoted |
| 26 | WebSearch (arXiv) | `site:arxiv.org deep reinforcement learning optimal execution ... sim-to-real historical replay market impact` | 2511.15262, 2411.06389, 2511.07434, 2507.06345 |
| 27 | WebSearch (arXiv) | `site:arxiv.org JAX GPU limit order book multi-agent reinforcement learning ... 2025` | JaxMARL-HFT 2511.02136, JAX-LOB 2308.13289 |
| 28 | WebSearch (arXiv) | `site:arxiv.org survey deep learning limit order book forecasting simulation 2024 2025` | 2402.17359 (review), 2501.08822, 2505.02139 |
| 29 | WebSearch (arXiv) | `site:arxiv.org large language model limit order book time series foundation model zero-shot` | MarketGPT 2411.16585 |
| 30 | WebSearch | `FI-2010 benchmark dataset ... critique data leakage normalization labels` | LOBCAST, BiN normalisation 2109.00983, 2609.01524 |
| 31 | WebSearch | `LOBSTER sample files ...; Tardis.dev free historical crypto order book data` | tardis.dev docs, LOBSTER access page at univie, cryptohftdata.com |
| 32 | WebSearch (arXiv) | `site:arxiv.org cross-asset order flow imbalance cross-impact deep learning` | Cross-Impact of OFI 2112.13213 (QF 2023 via RePEc) |
| 33 | WebSearch (arXiv) | `site:arxiv.org deep survival analysis fill probability limit orders` | 2306.05479, KANFormer 2512.05734 |
| 34 | WebSearch (arXiv) | `site:arxiv.org robust adversarial reinforcement learning market making ... 2024 2025 2026` | 2003.01820, 2607.08291, 2508.16589, 2510.19950 |
| 35 | WebSearch (arXiv) | `site:arxiv.org conformal prediction OR uncertainty quantification limit order book mid-price` | UQ-LOB 2609.31491, liquidity-withdrawal forecasting 2509.22985 |
| 36 | WebSearch (arXiv) | `site:arxiv.org LLM agents limit order book market simulation trading agents 2025` | 2504.10789 (title not shown) [unverified title] |

Sources used: OpenAlex API, arXiv abs/html pages, WebSearch with arXiv, OpenReview and ACM DL filters, and the Crossref API.

## State of the art 2023–2026

| Paper | Venue/year | Link | Contribution |
|---|---|---|---|
| LOB-Based Deep Learning Models for Stock Price Trend Prediction: A Benchmark Study (LOBCAST) | arXiv 2023; journal version on Springer, DOI 10.1007/s10462-024-10715-4 | [arXiv:2308.01915](https://arxiv.org/abs/2308.01915) | Benchmarks 15 deep learning LOB models. Most overfit FI-2010, and all degrade sharply on new LOBSTER data (6 NASDAQ stocks). Releases the LOBCAST framework. |
| Deep limit order book forecasting: a microstructural guide | Quantitative Finance 2025 (per OpenAlex) | [arXiv:2403.09267](https://arxiv.org/abs/2403.09267) | LOBFrame codebase. A stock's microstructure determines how predictable it is. High accuracy does not imply actionable signals, so the paper proposes a transaction-level evaluation. |
| TLOB: A Novel Transformer Model with Dual Attention for Price Trend Prediction with LOB Data | arXiv 2025 | [arXiv:2502.15757](https://arxiv.org/abs/2502.15757) | Dual (temporal and feature) attention transformer plus an MLP baseline (MLPLOB) that matches it. Uses spread-based label thresholds and reports a −6.68 F1 decline in predictability over time. Data: FI-2010, TSLA/INTC, and BTC perpetuals. |
| Representation Learning of Limit Order Book: A Comprehensive Study and Benchmarking | IEEE Trans. Big Data 2026 (per OpenAlex) | [arXiv:2505.02139](https://arxiv.org/abs/2505.02139) | Benchmark of LOB representation-learning methods (title-level). |
| Generative AI for End-to-End LOB Modelling: A Token-Level Autoregressive Generative Model of Message Flow Using a Deep State Space Network (LOBS5) | ACM ICAIF 2023 | [arXiv:2309.00638](https://arxiv.org/abs/2309.00638) / [DOI](https://doi.org/10.1145/3604237.3626898) | First token-level autoregressive state-space model of LOBSTER message streams. The basis for later LOB foundation models. |
| JAX-LOB: A GPU-Accelerated LOB Simulator to Unlock Large Scale RL for Trading | ACM ICAIF 2023 | [arXiv:2308.13289](https://arxiv.org/abs/2308.13289) / [DOI](https://doi.org/10.1145/3604237.3626880) | GPU-vectorised matching engine that makes large-batch RL for execution practical. |
| LOB-Bench: Benchmarking Generative AI for Finance — an Application to LOB Data | ICML 2025 (per OpenAlex) | [arXiv:2502.09172](https://arxiv.org/abs/2502.09172) | Standard evaluation of generated LOBSTER-format messages: distributional statistics, discriminator scores and impact metrics. Autoregressive SSMs beat (C)GAN and parametric models. |
| MarS: a Financial Market Simulation Engine Powered by Generative Foundation Model | ICLR 2025 | [arXiv:2409.07486](https://arxiv.org/abs/2409.07486) / [ICLR proc.](https://proceedings.iclr.cc/paper_files/paper/2025/hash/6261d3bc9e9326ddff055595aabd54e1-Abstract-Conference.html) | Order-level generative foundation model used as an interactive simulation engine (title-level; abstract not read). |
| LOBERT: Generative AI Foundation Model for Limit Order Book Messages | arXiv 2025; listed on the NeurIPS 2025 virtual site | [arXiv:2511.12563](https://arxiv.org/abs/2511.12563) / [NeurIPS page](https://neurips.cc/virtual/2025/132570) | Generative foundation model over LOB messages (title-level). |
| TradeFM: A Generative Foundation Model for Trade-flow and Market Microstructure | arXiv 2026 | [arXiv:2602.23784](https://arxiv.org/abs/2602.23784) | 524M-parameter decoder trained on more than 10B trade-event tokens from more than 9K US equities, with scale-invariant tokenisation. 2–3× lower distributional error than Compound Hawkes. Zero-shot transfer to Japanese and Chinese markets. |
| LOB-Impact Benchmark: Emergent Market Impact in Generative LOB Models | arXiv 2026 (an ACM DOI 10.1145/3858063.3858909 is listed) | [arXiv:2610.27100](https://arxiv.org/abs/2610.27100) | Injects metaorders into 5 autoregressive generators. They show emergent impact (exponents 0.63–1.21, against the square-root law's 0.5) but no relaxation or decay. Open source. |
| Understanding the Inner Workings of a State-Space Foundation Model for LOBs | arXiv 2026 (an ACM DOI 10.1145/3858063.3858862 is listed) | [arXiv:2610.28753](https://arxiv.org/abs/2610.28753) | Probes an 8.2M-parameter Mamba-3 model. OFI is linearly decodable (R²≈0.59), generalises to unseen stocks, and steering shifts predictions in a dose-dependent way. |
| Bridging the Reality Gap in Limit Order Book Simulation | arXiv 2026 | [arXiv:2603.24137](https://arxiv.org/abs/2603.24137) | Interactive large-tick simulator using spread/imbalance states, latency-calibrated timing and a power-law impact kernel. Strategy P&L is highly sensitive to execution parameters. |
| Deep Learning Meets Queue-Reactive: A Framework for Realistic LOB Simulation | arXiv 2025 | [arXiv:2501.08822](https://arxiv.org/abs/2501.08822) | Hybrid of a queue-reactive model and deep learning for realistic simulation (title-level). |
| Limit Order Book Simulations: A Review | arXiv/SSRN 2024 | [arXiv:2402.17359](https://arxiv.org/abs/2402.17359) | Survey of LOB simulators: stochastic, agent-based and deep generative. |
| JaxMARL-HFT: GPU-Accelerated Large-Scale Multi-Agent RL for High-Frequency Trading | arXiv 2025 | [arXiv:2511.02136](https://arxiv.org/abs/2511.02136) | Multi-agent extension of JAX-LOB (title-level). |
| Reinforcement Learning for Optimal Execution When Liquidity Is Time-Varying | Applied Mathematical Finance 2025 (per OpenAlex) | [arXiv:2402.12049](https://arxiv.org/abs/2402.12049) | RL execution under time-varying liquidity (title-level). |
| When AI Trading Agents Compete: Adverse Selection of Meta-Orders by RL-Based Market Making | arXiv 2025 | [arXiv:2510.27334](https://arxiv.org/abs/2510.27334) | PPO with self-imitation market maker in a compound-Hawkes simulator. A market maker aware of the TWAP adversely selects it on the buy side. |
| Cross-Impact of Order Flow Imbalance | Quantitative Finance 2023 (RePEc listing) | [arXiv:2112.13213](https://arxiv.org/abs/2112.13213) | Order-flow imbalance across assets (cross-impact); a baseline for multi-asset LOB models (title-level). |
| Deep Attentive Survival Analysis in Limit Order Books: Estimating Fill Probabilities with Convolutional-Transformers | arXiv 2023 | [arXiv:2306.05479](https://arxiv.org/abs/2306.05479) | Survival-analysis framing of limit-order fill probability. Follow-up: KANFormer [arXiv:2512.05734](https://arxiv.org/abs/2512.05734). |

Other relevant 2023–2026 work, verified by title and link:
- DiffVolume: Diffusion Models for Volume Generation in LOBs. ICAIF '25, [DOI 10.1145/3768292.3770413](https://doi.org/10.1145/3768292.3770413).
- Painting the market: generative diffusion models for financial LOB simulation and forecasting. [arXiv:2509.05107](https://arxiv.org/abs/2509.05107).
- SimLOB. IEEE TAI 2025 per OpenAlex, [arXiv:2406.19396](https://arxiv.org/abs/2406.19396).
- Event-Based LOB Simulation under a Neural Hawkes Process: Application in Market-Making. Appl. Math. Finance per OpenAlex, [arXiv:2502.17417](https://arxiv.org/abs/2502.17417).
- LOB dynamics and order size modelling using Compound Hawkes Process. FRL 2024 per OpenAlex, [arXiv:2312.08927](https://arxiv.org/abs/2312.08927).
- Conditional Generators for LOB Environments. ICAIF'23, [arXiv:2306.12806](https://arxiv.org/abs/2306.12806).
- Neural Stochastic Agent-Based LOB Simulation. AAMAS 2023 per OpenAlex, [arXiv:2303.00080](https://arxiv.org/abs/2303.00080).
- MarketGPT. [arXiv:2411.16585](https://arxiv.org/abs/2411.16585).
- Probabilistic LOB Forecasting with Conditional Diffusion Models. [arXiv:2610.25495](https://arxiv.org/abs/2610.25495).
- UQ-LOB: Uncertainty-Aware LOB Mid-Price Forecasting. [arXiv:2609.31491](https://arxiv.org/abs/2609.31491).
- Forecasting Liquidity Withdraw with ML Models. [arXiv:2509.22985](https://arxiv.org/abs/2509.22985).
- Exploring Microstructural Dynamics in Cryptocurrency LOBs: Better Inputs Matter More Than Stacking Another Hidden Layer. [arXiv:2506.05764](https://arxiv.org/abs/2506.05764).
- OpenMarket: A Synchronized Polymarket-Binance Dataset. [arXiv:2607.26245](https://arxiv.org/abs/2607.26245).
- ABIDES-MARL. [arXiv:2511.02016](https://arxiv.org/abs/2511.02016).
- Optimal Execution with RL in a Multi-Agent Market Simulator. [arXiv:2411.06389](https://arxiv.org/abs/2411.06389).
- RL in Queue-Reactive Models: Application to Optimal Execution. [arXiv:2511.15262](https://arxiv.org/abs/2511.15262).
- RL-Based Market Making as a Stochastic Control on Non-Stationary LOB Dynamics. [arXiv:2509.12456](https://arxiv.org/abs/2509.12456).
- Multi-Level Market Making with RL. [arXiv:2608.18195](https://arxiv.org/abs/2608.18195).
- Robustness in Sequential Decision Making under Evolving Uncertainty: Evidence from High-Frequency Market Making. [arXiv:2607.08291](https://arxiv.org/abs/2607.08291).
- ARL-Based Multi-Action Market Making with Hawkes Processes and Variable Volatility. [arXiv:2508.16589](https://arxiv.org/abs/2508.16589).
- Memory-Induced Supra-Competitive Outcomes in Optimal Trade Execution. [arXiv:2605.20348](https://arxiv.org/abs/2605.20348).
- Beyond Supra-Competitive Outcomes: Collusive Behaviour in Deep RL Execution Games. [arXiv:2610.00619](https://arxiv.org/abs/2610.00619).
- Modeling metaorder impact. [arXiv:2503.05254](https://arxiv.org/abs/2503.05254).
- Explainable Deep Learning for Price-Trade Dynamics. [arXiv:2609.06085](https://arxiv.org/abs/2609.06085).
- Detecting Multilevel Manipulation from LOB via Cascaded Contrastive Representation Learning. [arXiv:2508.17086](https://arxiv.org/abs/2508.17086).

## Open problems stated by authors

Quotes were taken from the fetched arXiv pages. Paraphrases are labelled as such.

- "all models exhibit a significant performance drop when exposed to new data" — [LOBCAST, arXiv:2308.01915](https://arxiv.org/abs/2308.01915)
- "current systems are inadequate in effectively handling the complexity of LOB data" — [LOBCAST, arXiv:2308.01915](https://arxiv.org/abs/2308.01915)
- "we empirically show how stock price predictability has declined over time" (−6.68 F1) — [TLOB, arXiv:2502.15757](https://arxiv.org/abs/2502.15757)
- "predictability must be considered in relation to transaction costs" … the result "underscores the complexity of translating trend classification into profitable trading strategies" — [TLOB, arXiv:2502.15757](https://arxiv.org/abs/2502.15757)
- On separating generative-model quality from closed-loop simulator fidelity: "Full disentanglement remains future work." — [TradeFM, arXiv:2602.23784](https://arxiv.org/abs/2602.23784)
- "Validating TradeFM's utility for these downstream applications remains a key priority." — [TradeFM, arXiv:2602.23784](https://arxiv.org/abs/2602.23784). Paraphrase from the same paper: bid-ask spreads are where Compound Hawkes still wins, and the authors suggest hybrid learned-flow plus explicit-spread models.
- No impact decay is observed after metaorders, which the authors tentatively attribute to "the still-short context windows of the models" — [LOB-Impact, arXiv:2610.27100](https://arxiv.org/abs/2610.27100)
- The test executor "does not mimic the difference in frequencies between MFT and HFT firms in the real world"; "Further training for fRL against the sell side TWAP agent is needed" — [arXiv:2510.27334](https://arxiv.org/abs/2510.27334)
- Paraphrase: high forecasting accuracy does not necessarily give actionable trading signals, and standard ML metrics are inadequate for LOB forecasts — [Briola et al., arXiv:2403.09267](https://arxiv.org/abs/2403.09267)
- Paraphrase: progress in generative financial modelling has been held back by the lack of an agreed evaluation method — [LOB-Bench, arXiv:2502.09172](https://arxiv.org/abs/2502.09172)
- Paraphrase: direct comparison with MarS is "infeasible" because the two use different inputs (full LOB vs. trades), different data and different asset coverage. Foundation models are not comparable across papers — [TradeFM, arXiv:2602.23784](https://arxiv.org/abs/2602.23784)

## Methodological weaknesses observed

1. **FI-2010 as the default benchmark.** FI-2010 is "already pre-processed (filtered, normalized, and labelled)", so the raw LOB cannot be reconstructed. Its labels are "prone to instability", and class balance changes sharply with horizon (stationary class 63% at k=1 vs. 25% at k=10). Most models overfit it ([LOBCAST](https://arxiv.org/abs/2308.01915)). Many 2024–2026 papers still headline FI-2010 results; TLOB itself notes the MLPLOB–TLOB gap on FI-2010 is minimal "due to the dataset's lower complexity" ([TLOB](https://arxiv.org/abs/2502.15757)).
2. **Label leakage and bias from smoothing.** With smoothed-mid-price labels, "the window length k coincides with the prediction horizon h. This can bias the labels" ([TLOB](https://arxiv.org/abs/2502.15757)). Labels built from future averaged prices also mix future and current information near the threshold.
3. **Ignored transaction costs and execution.** Accuracy or F1 is reported without the spread, fees or queue position. Accuracy does not imply tradability ([2403.09267](https://arxiv.org/abs/2403.09267)). TLOB's spread-threshold labelling is a partial fix only. The Reality Gap paper shows strategy profitability is "highly sensitive to execution parameters" such as latency ([2603.24137](https://arxiv.org/abs/2603.24137)).
4. **Non-stationarity ignored or under-tested.** LOBCAST's new-data test uses two two-week windows. TLOB documents predictability decaying over the years. Few papers use rolling or walk-forward splits across regimes, and RL market-making papers often build the non-stationarity into their own simulator ([2509.12456](https://arxiv.org/abs/2509.12456)) rather than testing on real regime shifts.
5. **Architecture race without strong simple baselines.** MLPLOB matches TLOB ([2502.15757](https://arxiv.org/abs/2502.15757)). Logistic regression and XGBoost with good preprocessing match DeepLOB on BTC LOB data ([2506.05764](https://arxiv.org/abs/2506.05764)). Gains are often due to preprocessing or labels, not architecture.
6. **Simulator-only RL evaluation.** Market-making and execution agents are trained and tested in simulators. Examples: a compound-Hawkes simulator with no real-data calibration reported and only 20 test episodes per side ([2510.27334](https://arxiv.org/abs/2510.27334)), and a PPO agent benchmarked against a closed-form policy in its own simulator ([2509.12456](https://arxiv.org/abs/2509.12456)). Sim-to-real is rarely measured.
7. **Generative models judged on marginals, not reactivity.** Distribution matching (LOB-Bench-style statistics) does not test whether the model responds correctly to an agent's orders. LOB-Impact finds overstated impact exponents and no decay ([2610.27100](https://arxiv.org/abs/2610.27100)). TradeFM notes that model quality and simulator fidelity are entangled.
8. **Small, non-redistributable universes.** Typical samples: 6 NASDAQ stocks (LOBCAST), 5 stocks (LOB-Impact), 8 stocks (Mamba-3 probing). TSLA/INTC data "cannot [be made] public for copyright reasons" (TLOB). Results are hard to replicate and to generalise to small-caps.
9. **No uncertainty or significance reporting.** Among the abstracts and pages read, only UQ-LOB and the conditional-diffusion paper target calibrated uncertainty. Seed variance and significance tests are rarely reported in the pages we read, which is weak evidence because we read abstracts only.

## Underused transfers

| Method (standard elsewhere) | Status in LOB/microstructure | Why it fits |
|---|---|---|
| **Adaptive or online conformal prediction** (time series, shift-robust coverage) | Very recent and sparse: UQ-LOB ([2609.31491](https://arxiv.org/abs/2609.31491)) and conditional diffusion ([2610.25495](https://arxiv.org/abs/2610.25495)) | Predictability drifts (TLOB) and models fail on new data (LOBCAST). Calibrated intervals map directly to market-maker quote widths and execution risk limits. Cheap to compute. |
| **Mechanistic interpretability** (probing, steering, sparse autoencoders, as in LLM work) | One paper: probing Mamba-3 for OFI ([2610.28753](https://arxiv.org/abs/2610.28753)) | Small LOB foundation models (8.2M parameters) are cheap to dissect. Probing for spread, queue depletion or adverse-selection features, and steering for scenario generation, are open. |
| **Off-policy evaluation and offline RL** (recommender systems, healthcare) | RL execution and market making are almost entirely simulator-based (JAX-LOB, ABIDES-MARL, Hawkes simulators) | Logged historical data and an explicit impact model would allow counterfactual evaluation of execution policies without trusting a full simulator. |
| **Test-time adaptation, continual learning, domain-generalisation splits** (WILDS-style shift benchmarks) | Not used as a protocol; LOBCAST and TLOB only document the drop | Split by stock, by venue (crypto vs. equities), by tick-size regime and by time, then evaluate adaptation methods. |
| **Decision-focused or predict-then-optimise learning** (operations research, energy) | Forecasters are trained on cross-entropy and judged on F1; trading use is a separate afterthought | Accuracy and actionability are misaligned (2403.09267, TLOB). Training directly on cost-aware P&L or transaction-level loss would close that gap. |
| **Scaling-law and data-centric studies** (NLP and vision) | TradeFM shows scale; there is no systematic study of small scale × tokenisation × context length | Context length is blamed for missing impact decay (LOB-Impact), so a controlled context-length and memory study is a clean NeurIPS/ICML-style contribution. |
| **Model-based RL with learned world models** (Dreamer-style) | Generative LOB models are called "world models" (2610.28753) but rarely used as RL environments with validated reactivity | Connects the generative and RL strands. LOB-Impact provides the needed validity test. |
| **Survival and time-to-event modelling, neural temporal point processes** | Present but niche: fill probabilities (2306.05479, KANFormer) and neural Hawkes market making (2502.17417) | Fill and queue dynamics drive market-making P&L. Standard survival-calibration metrics (Brier, IBS) are rarely used against crypto L2/L3 data. |

## Data and benchmark landscape

| Dataset or tool | Content | Access/licence | Notes |
|---|---|---|---|
| FI-2010 | 5 Finnish stocks, NASDAQ Nordic, 10 days in June 2010, pre-normalised with labels | Public, academic. Dataset URL not re-verified in this pass. | Heavily criticised ([LOBCAST](https://arxiv.org/abs/2308.01915)). Do not use as the main benchmark. |
| LOBSTER | NASDAQ ITCH message and order-book reconstruction (L3) | Commercial/academic subscription; an access page exists at [vdc.univie.ac.at](https://vdc.univie.ac.at/data-access/lobster). Free sample files are reported on the vendor site [unverified this pass]. | Used by LOBCAST, LOB-Bench, LOBS5, LOB-Impact. WRDS does not substitute for it. Check NUS access. |
| Crypto L2 snapshots and trades: Binance, Bybit | BTC/ETH perpetual and spot books | Exchange public data and Kaggle dumps (TLOB used a Binance BTCUSDT.P Kaggle dump; 2506.05764 used public Bybit data) | Free and redistributable in practice. 24/7, many regimes, and several venues for the same asset. |
| [Tardis.dev](https://tardis.dev/) | Tick-level L2/L3 order-book data and trades for many crypto venues | Paid; free sample data mentioned in docs [unverified detail] | Most complete crypto history. See also [cryptohftdata.com](https://www.cryptohftdata.com/cryptohftdata-vs-competitors), which advertises free L2 order books [unverified]. |
| OpenMarket ([arXiv:2607.26245](https://arxiv.org/abs/2607.26245)) | Synchronised Polymarket–Binance high-frequency data | Released with the paper (title-level) | Cross-market lead-lag and prediction-market microstructure. |
| LOBCAST / LOBFrame | Forecasting benchmark code | Open source (per papers) | Equity-only; LOBSTER needed for new data. |
| LOB-Bench / LOB-Impact | Evaluation of generative LOB models (distributional and interventional) | Open source (per papers) | Built around LOBSTER-format NASDAQ data. |
| JAX-LOB / JaxMARL-HFT / ABIDES-MARL / mbt-gym | RL simulators | Open source (per papers) | Realism and calibration to real data are the weak point. |

**Missing:**
- A redistributable, multi-venue, multi-year LOB forecasting benchmark with time-based splits and cost-aware metrics. Crypto is the natural candidate.
- An interventional (reactivity) benchmark on non-NASDAQ data.
- A standard sim-to-real protocol for execution and market-making agents.
- Public L3 (order-level) data with queue positions outside LOBSTER.
- Small-cap and illiquid-asset coverage.

## Gaps

**G-MS-1: There is no shift-aware, cost-aware LOB forecasting benchmark built on freely redistributable data.**
- *Evidence:*
  - FI-2010 is pre-normalised and unstable, and models overfit it ([LOBCAST](https://arxiv.org/abs/2308.01915)).
  - All models drop sharply on new data (LOBCAST), and predictability decays over time ([TLOB](https://arxiv.org/abs/2502.15757)).
  - Accuracy does not equal tradability ([2403.09267](https://arxiv.org/abs/2403.09267)).
  - Simple models match deep ones once preprocessing is good ([2506.05764](https://arxiv.org/abs/2506.05764)).
  - LOBSTER-based data cannot be redistributed.
- *Why A/A\*:* A datasets-and-benchmarks paper (NeurIPS D&B, KDD ADS, CIKM resource track) with rolling-origin and cross-venue splits, spread-aware labels, P&L and transaction-level metrics, and a reproduction of 10–15 models, including the finding that MLPs and gradient-boosted trees are competitive.
- *Feasibility:* High. Binance/Bybit public data and Kaggle dumps, and the LOBCAST codebase to extend. GPU needs are modest (DeepLOB-scale models).

**G-MS-2: Generative LOB models are rarely tested for interventional realism (impact and decay), and the effect of context length and memory on impact decay is untested.**
- *Evidence:*
  - LOB-Impact finds exponents 0.63–1.21 and no decay, which it attributes to "the still-short context windows of the models" ([2610.27100](https://arxiv.org/abs/2610.27100)).
  - TradeFM: "Full disentanglement remains future work." ([2602.23784](https://arxiv.org/abs/2602.23784))
  - Evaluation is mostly distributional ([LOB-Bench](https://arxiv.org/abs/2502.09172)).
- *Why A/A\*:* A controlled study (SSM vs. transformer, context length, explicit memory tokens, or a hybrid with a power-law impact kernel as in [2603.24137](https://arxiv.org/abs/2603.24137)) of whether the square-root law and decay emerge. This is a clean scientific question for NeurIPS/ICML/ICAIF and extends to crypto, where no interventional benchmark exists.
- *Feasibility:* Medium. Small autoregressive models (around 10M parameters, the Mamba-3 probe scale) are trainable on one GPU over a few weeks. Without LOBSTER, crypto L2 or trade data must be tokenised, which needs care because there are no order IDs.

**G-MS-3: Calibrated, shift-robust uncertainty for LOB forecasts and fill probabilities is almost unstudied, and so is its use in quoting decisions.**
- *Evidence:*
  - Only very recent papers target uncertainty: UQ-LOB ([2609.31491](https://arxiv.org/abs/2609.31491)) and conditional diffusion ([2610.25495](https://arxiv.org/abs/2610.25495)).
  - Fill-probability work is point-estimate survival modelling ([2306.05479](https://arxiv.org/abs/2306.05479), [2512.05734](https://arxiv.org/abs/2512.05734)).
  - Drift is documented (TLOB, LOBCAST).
- *Why A/A\*:* Adaptive conformal or online-calibrated prediction with coverage guarantees under drift, plugged into a market-making quote-width rule and compared against Avellaneda–Stoikov-style baselines. A methods-plus-application paper for KDD, CIKM, ICDM or ECML-PKDD.
- *Feasibility:* High. Lightweight models on public crypto data with a clear evaluation (coverage, interval width, downstream P&L after costs).

**G-MS-4: Execution and market-making RL is evaluated almost only inside simulators. Off-policy and offline evaluation on historical data with an explicit impact model is missing.**
- *Evidence:*
  - Hawkes simulator with no real-data calibration reported and 20 test episodes ([2510.27334](https://arxiv.org/abs/2510.27334)).
  - A self-built non-stationary simulator ([2509.12456](https://arxiv.org/abs/2509.12456)).
  - P&L is highly sensitive to execution parameters ([2603.24137](https://arxiv.org/abs/2603.24137)).
  - Simulator proliferation: [JAX-LOB](https://arxiv.org/abs/2308.13289), [ABIDES-MARL](https://arxiv.org/abs/2511.02016), [JaxMARL-HFT](https://arxiv.org/abs/2511.02136).
- *Why A/A\*:* Bringing OPE estimators (importance sampling, doubly robust, model-based) from recommender systems and healthcare into execution, with the impact model as the main source of uncertainty and bounds on sim-to-real error. Fits KDD, ICML or ICAIF.
- *Feasibility:* Medium. The method is mostly statistics and runs on CPU or GPU. The main risk is that crypto L2 lacks order IDs, so queue-position models must be assumed; this should be stated as a limitation.

**G-MS-5: The internals of LOB foundation models (mechanistic interpretability beyond OFI) are almost unexplored.**
- *Evidence:*
  - A single paper probes and steers a Mamba-3 LOB model for OFI, volume and volatility ([2610.28753](https://arxiv.org/abs/2610.28753)).
  - TradeFM is weak on spreads ([2602.23784](https://arxiv.org/abs/2602.23784)).
  - Foundation models are not comparable across papers (TradeFM vs. MarS).
- *Why A/A\*:* Sparse-autoencoder feature dictionaries, causal patching and probes for microstructure concepts (queue depletion, adverse selection, spread regime, tick-size effects), plus using steering vectors as controllable stress scenarios. Novel for NeurIPS/ICML interpretability tracks, and for ICAIF.
- *Feasibility:* High. Train a small open model (LOBS5-scale or about 8M parameters) on crypto messages and run standard interpretability tooling on one GPU. Clear, falsifiable hypotheses.

**G-MS-6: LOB classifiers are trained on proxy losses, and decision-focused (cost-aware, transaction-level) training is missing.**
- *Evidence:*
  - Accuracy does not equal tradability, and conventional metrics are inadequate ([2403.09267](https://arxiv.org/abs/2403.09267)).
  - TLOB: translating classification into profitable strategies is complex, and labels are biased when k=h ([2502.15757](https://arxiv.org/abs/2502.15757)).
- *Why A/A\*:* Differentiable P&L or transaction-level losses with spread and fees, compared with label-engineering baselines across stocks and regimes, plus an analysis of when microstructure (tick size, depth) makes decision-focused training help. Fits ECML-PKDD, ICDM or KDD.
- *Feasibility:* High. Small models and public data. Risk: reviewers may see it as incremental unless paired with G-MS-1's benchmark or a theoretical result.

**G-MS-7: Emergent strategic behaviour among learning execution and market-making agents (adverse selection, tacit collusion) is reported in simulators but not characterised systematically or checked for robustness.**
- *Evidence:*
  - Adverse selection of TWAP by a market maker that knows it is there ([2510.27334](https://arxiv.org/abs/2510.27334)).
  - Supra-competitive and collusive outcomes in RL execution games ([2605.20348](https://arxiv.org/abs/2605.20348), [2610.00619](https://arxiv.org/abs/2610.00619)).
  - GPU multi-agent simulators now make large sweeps cheap ([JaxMARL-HFT](https://arxiv.org/abs/2511.02136)).
- *Why A/A\*:* Game-theoretic characterisation (when collusion or adverse selection emerges as a function of memory, information and tick size), with detection tests usable by regulators. Fits ACM EC, IJCAI or AAMAS.
- *Feasibility:* Medium. JAX simulators run on one GPU, but the work needs some game theory and careful experimental design. The real-data link is weak, so frame it as mechanism and policy analysis.

*Lower-confidence leads, not developed into gaps:*
- Cross-market lead-lag between prediction markets and crypto LOBs using OpenMarket ([2607.26245](https://arxiv.org/abs/2607.26245)).
- Cross-asset OFI with graph models ([2112.13213](https://arxiv.org/abs/2112.13213)).
- LLM agents in LOB simulators ([2504.10789](https://arxiv.org/abs/2504.10789), [unverified title]).

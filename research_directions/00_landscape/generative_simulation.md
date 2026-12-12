# Generative Models and Market Simulation — Landscape (Phase 1)

*Compiled 12 December 2026.*

**How the citations were checked.** Every paper cited here was confirmed in one of three ways:
- `lit.py verify`, which queries the arXiv API or Crossref and returns the title, authors and date;
- an OpenAlex record (used for FTS-Diffusion, which has no arXiv version);
- a fetched page: the PMLR page for MarketSim, and the ACL Anthology PDF for the ACL Findings 2026 paper.

Venues come from the arXiv comment or journal-ref field, Crossref, OpenAlex, or the fetched page. "Per OpenAlex" means the venue comes only from OpenAlex's `primary_location` field and should be re-checked before citing. Verbatim quotes come from `lit.py text`, which reads the arXiv HTML full text, or from a fetched page. Where a claim rests only on an abstract or a table of contents, the text says so.

**Overlap with other area files.** Generative limit-order-book (LOB) models are also covered in `microstructure.md`: their impact realism is G-MS-2, offline (off-policy) evaluation of execution agents is G-MS-4, and strategic behaviour among learning agents is G-MS-7. LLM trading agents are covered in `llm_agents.md`: the memorisation premium in agent returns is G-AG-4, and behavioural monoculture is G-AG-7. The gaps below are written so they do not duplicate those.

## Scope

- **Synthetic financial time series:**
  - Generator families: GANs, diffusion and score models, Schrödinger bridges, VAEs, and signature- or kernel-feature-matching generators.
  - Model types: factor-structured high-dimensional return generators, and conditional or controllable generators (by regime, macro variable or text).
- **Evaluating synthetic market data:**
  - Fidelity: stylized facts, discriminative and two-sample tests.
  - Utility: train-on-synthetic-test-on-real (TSTR), backtests, and portfolio or risk tasks.
  - Privacy: membership inference and differential privacy.
  - Benchmarks: TSGBench, CTBench, LOB-Bench.
- **Agent-based and data-driven market simulators:**
  - ABIDES and its descendants, JAX-LOB, MarS, TRADES.
  - Calibration of agent-based models (ABMs) to data: surrogates, simulation-based inference (SBI) and neural posterior estimation (NPE).
- **LLM multi-agent market simulators:**
  - Simulators: StockAgent, ASFM, TwinMarket, Lopez-Lira's framework, MarketSim, SUM.
  - Their validation and failure modes: homogeneity, sensitivity, correlated behaviour and leakage.
- **Sim-to-real:** backtests versus paper trading, and adversarial post-training of generative simulators.

Out of scope here: LOB forecasting (see microstructure), and LLM trading agents evaluated as stand-alone traders rather than as simulated market participants (see `llm_agents`).

## Query log

| # | Source | Query | Notable hits |
|---|---|---|---|
| 1 | arXiv API | `all:"synthetic financial time series" AND (all:diffusion OR all:generative)`, sorted by date | 2605.27113 (GAN-diffusion), SBBTS 2604.07159, ProteuS 2509.11844, 2410.18897, 2407.19848 |
| 2 | arXiv API | `abs:"stylized facts" AND abs:generative AND (cat:q-fin.* OR cat:cs.LG)` | Beyond Visual Realism 2601.12990, Cetingoz & Lehalle 2501.03993, Time-Causal VAE 2411.02947, CoFinDiff 2503.04164, 2410.09850, M3 2608.19227 |
| 3 | arXiv API | `abs:synthetic AND (financial OR market) AND (evaluation OR benchmark) AND ("time series" OR tabular) AND abs:privacy` | 2602.09288 (privacy risks), New Money review 2510.26076, Potluru et al. 2401.00081, 2412.14730 |
| 4 | arXiv API | `abs:"large language model" AND ("stock market" OR "financial market") AND abs:simulat* AND abs:agent*` | 0 hits: the phrase query was too strict |
| 5 | arXiv API | `abs:LLM AND abs:agents AND abs:market AND abs:simulation`, restricted to q-fin, cs.MA and cs.AI | 2609.04373 (capability paradox), 2611.19311, 2611.37390 (RoleCast), 2609.34510 (backtest-to-live gap), 2609.19705 |
| 6 | arXiv API | `ti:"stock market" AND (LLM OR "language model") AND abs:agent` | 2602.07023 (trading-style switching), 2605.28359 |
| 7 | `lit.py verify` | 2504.10789, 2502.01506, 2407.18957, 2409.07486, 2308.13289, 2502.09172 | Confirmed Lopez-Lira, TwinMarket, StockAgent (ACM TIST), MarS (ICLR 2025), JAX-LOB, LOB-Bench (ICML 2025) |
| 8 | arXiv API | `abs:LLM AND ("agent-based" OR "multi-agent") AND ("stylized facts" OR "market simulation" OR "financial market simulation")` | 2510.12189 (LLM ABM with path dependence), 2606.29556, 2503.00320, 2604.17774 |
| 9 | OpenAlex forward citations | Papers citing TwinMarket 2502.01506 (93 in total) | MarketSim (ICML 2026), Beyond Behavioral Accuracy 2610.26524, Butterfly Effect 2610.28981, bias position paper 2602.14233, MILA 2609.15727, SUM 2611.18613 |
| 10 | OpenAlex forward citations | Papers citing Lopez-Lira 2504.10789 (69 in total) | LLM social simulations need a boundary 2506.19806 (ICML 2026 position), 2609.19705, 2612.04972 |
| 11 | OpenAlex search | `MarketSim Simulating Stock Markets with Large-Scale Generative Agents` | W7238716534 (ICML 2026, no DOI); M3; ICAIF 2024 RL simulation environment |
| 12 | arXiv API | `abs:calibration AND ("agent-based model" OR "market simulator") AND (SBI OR "neural posterior" OR Bayesian OR surrogate)` | ANTR 2601.06920, 2409.18760, 2302.11835, 2206.07570, 2112.03874 |
| 13 | arXiv API | `("financial market simulator" OR ABIDES) AND (calibrat* OR realism OR "sim-to-real" OR "reality gap")` | TRADES 2502.07071 (ECAI 2025), ReLOBGen 2609.35867, adversarial post-training 2610.25604 (ICAIF '26), ABIDES-Economist 2402.09563, 2210.09897 |
| 14 | arXiv API | `(signature OR "rough path") AND generat* AND financial AND "time series"` | 0 hits: the nested-parentheses query failed, so it was rerun as #16 |
| 15 | arXiv API | `(ti:benchmark OR ti:evaluation) AND abs:"time series generation"` | TSGBench 2309.03755 (VLDB 2024), CTBench 2508.02758, ConTSG-Bench 2603.04767, 2608.10891, Schrödinger-bridge evaluation 2503.02943 |
| 16 | arXiv API | `abs:signature AND abs:generative AND cat:q-fin.*` | Random convolutional features 2606.05138, 2604.05008, 2607.20343 |
| 17 | arXiv API | `(memorization OR "membership inference" OR "data copying") AND "time series" AND (generative OR diffusion OR synthetic)` | Only general or clinical time-series results (LBRM 2505.03490, 2603.24213). **No paper tests memorisation in market-data generators.** |
| 18 | OpenAlex search | `synthetic financial time series generative model train on synthetic test on real trading strategy`, from 2024 | FTS-Diffusion (ICLR 2024), macro-conditioned synthetic markets (ICAIF 2024), randomised signatures 2406.10214, VaR comparative review 2401.10370 |
| 19 | WebSearch | `"MarketSim" "Simulating Stock Markets with Large-Scale Generative Agents" ICML 2026` | PMLR v306 page and icml.cc poster |
| 20 | WebFetch | proceedings.mlr.press/v306/piao26b.html | MarketSim authors, abstract (more than 15,000 agents, more than 12k real documents, price-tracking MAPE of 3.48%) |
| 21 | WebSearch (OpenReview) | `site:openreview.net LLM agents stock market simulation stylized facts calibration` | ACL Findings 2026 PDF, 2311.15974, 2312.14903 |
| 22 | WebSearch (ACL Anthology) | `site:aclanthology.org LLM agents financial market simulation investors 2025` | 2510.12189, ASFM 2406.19966, ACL Findings 2026.findings-acl.2006 |
| 23 | WebFetch | aclanthology.org/2026.findings-acl.2006.pdf | 2602.07023 confirmed as ACL Findings 2026; limitation quote |
| 24 | arXiv API | `("look-ahead" OR lookahead OR "knowledge cutoff" OR memorization) AND LLM AND ("market simulation" OR backtest* OR "trading agent")` | Temporal leakage 2608.02985 (TMLR), audit of 91 papers 2611.18934, temporal self-knowledge 2611.06808, 2605.24564 |
| 25 | arXiv API | `(differentiable OR "simulation-based inference" OR "neural posterior estimation") AND ("agent-based" OR "order book")` | Double-flow NPE 2610.35442, SNPE adaptation 2601.07413, diffusion-in-finance survey 2608.12583, 2604.23975, labour-market NPE 2602.15572 |
| 26 | arXiv API | `("scenario generation" OR "stress test*" OR "text-conditioned" OR "text-to-time") AND (diffusion OR LLM OR generative) AND (financial OR market)` | Stress laws under extremal dependence 2608.13056, FlowLOB 2608.13096, 2606.31122, 2609.13402 |
| 27 | Semantic Scholar | `evaluating synthetic financial time series stylized facts discriminative metrics` | Timed out after 429 retries, so skipped |
| 28 | OpenAlex search | `CTBench cryptocurrency time series generation benchmark` | GenTS 2605.17804, MarathonTS 2611.18190 (venue unknown, so not cited as a venue) |
| 29 | OpenAlex forward citations | Papers citing Cetingoz & Lehalle 2501.03993 | Diffusion Factor Models (SSRN 2025 / 2504.06566), InterDiff (LNCS 2025), *Market Generators* chapter (Springer Finance 2025) |
| 30 | OpenAlex forward citations | Papers citing CTBench 2508.02758 | CMS-VAE (ICAIF 2025), QFRS reporting standards (AI Review 2026) |
| 31 | `lit.py text` (about 15 papers) | Regexes such as `limitation\|future work\|open` | Verbatim quotes in the open-problems section below |

Sources used: the arXiv API, OpenAlex (search and citations), Crossref (through `verify`), WebSearch filtered to OpenReview and the ACL Anthology, and WebFetch of PMLR and ACL Anthology pages. Semantic Scholar was tried but rate-limited.

## State of the art 2023–2026

| Paper | Venue/year | Link | Contribution |
|---|---|---|---|
| Potluru et al., *Synthetic Data Applications in Finance* | arXiv preprint, 2023 | [2401.00081](https://arxiv.org/abs/2401.00081) | Broad industry survey (Veloso, Balch et al.) of synthetic-data use cases in finance. The arXiv comment mentions "6 privacy levels". |
| Wang & Ventre, *Diffusion Models in Finance: A Survey* | arXiv preprint, 2026 | [2608.12583](https://arxiv.org/abs/2608.12583) | Taxonomy of diffusion and flow models by financial data type. Names benchmark and evaluation discipline "the most urgent open problem". |
| Huang, Chen, Qiao, *Generative Learning for Financial Time Series with Irregular and Scale-Invariant Patterns* (FTS-Diffusion) | ICLR 2024 (per OpenAlex) | [ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2024/hash/f90fc76b199fe6b0ec2a51aaf72c3277-Abstract-Conference.html) | Diffusion generator aimed at irregular, scale-invariant patterns in financial series. (Title-level: abstract not read in this pass.) |
| Chen, Xu, Xu, Zhang, *Diffusion Factor Models* | SSRN / arXiv, 2025 | [2504.06566](https://arxiv.org/abs/2504.06566) | Diffusion generator for high-dimensional returns with a latent factor structure, with error bounds and factor-portfolio experiments. |
| Acciaio, Eckstein, Hou, *Time-Causal VAE* | arXiv preprint, 2024 | [2411.02947](https://arxiv.org/abs/2411.02947) | Time-causal VAE generator designed for robustness. (Title-level: abstract not read in this pass.) |
| Mueller, Zozoulenko, Wood, Cass, Gonon, *Generating Financial Time Series by Matching Random Convolutional Features* | arXiv preprint, 2026 | [2606.05138](https://arxiv.org/abs/2606.05138) | Non-adversarial generator that matches random convolutional features instead of truncated signatures. Motivated by overfitting and memorisation when only one historical path exists. |
| Tanaka et al., *CoFinDiff* | arXiv preprint, 2025 | [2503.04164](https://arxiv.org/abs/2503.04164) | Controllable diffusion model for generating financial time series. (Title-level: the conditioning variables were not checked.) |
| Cetingoz & Lehalle, *Synthetic Data for Portfolios: A Throw of the Dice Will Never Abolish Chance* | arXiv preprint, 2025 | [2501.03993](https://arxiv.org/abs/2501.03993) | Theory and experiments showing that synthetic sample size cannot exceed the information in the original sample, and that generic losses fail for mean-variance portfolios. Proposes use-case benchmarks. |
| Zhang et al., *Beyond Visual Realism* | ICASSP 2026 | [2601.12990](https://arxiv.org/abs/2601.12990) | Shows that generators reproducing stylized facts can still collapse under trading backtests. Proposes a GAN that aligns stylized facts (asymmetry and tails). |
| Ang et al., *CTBench* | arXiv preprint, 2025 | [2508.02758](https://arxiv.org/abs/2508.02758) | First crypto time-series-generation benchmark, with two tasks (predictive utility and statistical arbitrage) and model rankings for each year from 2021 to 2024. The authors' earlier TSGBench is at VLDB 2024 ([2309.03755](https://arxiv.org/abs/2309.03755)). |
| Zuo et al., *Measuring Privacy Risks and Tradeoffs in Financial Synthetic Data Generation* | arXiv preprint, 2026 | [2602.09288](https://arxiv.org/abs/2602.09288) | DP-CTGAN and DP-TVAE on financial tabular data, measuring the utility–privacy trade-off with membership-inference attacks. |
| Li et al., *MarS* | ICLR 2025 | [2409.07486](https://arxiv.org/abs/2409.07486) | Order-level generative foundation model (LMM) that powers an interactive simulator. Reports scaling laws and frames simulators around realism, controllability and interactivity. |
| Berti, Prenkaj, Velardi, *TRADES* | ECAI 2025 | [2502.07071](https://arxiv.org/abs/2502.07071) | Diffusion "world agent" that generates LOB orders and supports counterfactual and market-impact experiments with injected agents. |
| Nagy et al., *LOB-Bench* | ICML 2025 | [2502.09172](https://arxiv.org/abs/2502.09172) | Standard distributional and conditional evaluation suite for generated LOB message streams. |
| Yang et al., *TwinMarket* | arXiv preprint, 2025 | [2502.01506](https://arxiv.org/abs/2502.01506) | Simulation of 1,000 LLM investor agents (belief–desire–intention structure, dynamic social network) in a China A-share setting. Reports emergent self-fulfilling prophecy and information propagation. |
| Lopez-Lira, *Can Large Language Models Trade?* | arXiv preprint, 2025 | [2504.10789](https://arxiv.org/abs/2504.10789) | Open-source persistent order book with heterogeneous LLM traders. Reports price discovery, bubbles and underreaction depending on the mix of agent types. |
| Piao et al., *MarketSim* | ICML 2026 (PMLR 306) | [PMLR](https://proceedings.mlr.press/v306/piao26b.html) | Hierarchical design that separates LLM strategic reasoning from high-frequency execution. More than 15,000 agents in a NASDAQ-like continuous double auction, grounded in more than 12k real documents. Reports price-tracking MAPE of 3.48%. |
| Ross, So, De Simone, Pozniak, Lo, *Why Better Models Can Create Riskier Systems* | arXiv preprint, 2026 | [2609.04373](https://arxiv.org/abs/2609.04373) | Agent-based market with LLM traders. More capable LLMs behave in a more correlated way, which creates a "non-diversifiable risk floor" (the "capability paradox"). |
| Wu et al., *LLM-Based Social Simulations Require a Boundary* | ICML 2026 (position track) | [2506.19806](https://arxiv.org/abs/2506.19806) | Identifies an "average persona" (low behavioural variance) problem. A review of 21 studies finds validation depth below what the research questions demand. |
| Jiang et al., *ANTR: calibrating agent-based financial market simulators with pretrainable APT surrogates* | arXiv preprint, 2026 | [2601.06920](https://arxiv.org/abs/2601.06920) | Amortised posterior estimator plus trust-region search for calibrating ABMs. Argues that matching in data space is not the same as recovering parameters. |

**Also relevant (all verified):**

*Synthetic time-series generators:*
- SBBTS, Schrödinger–Bass ([2604.07159](https://arxiv.org/abs/2604.07159)).
- Schrödinger-bridge robust generation and evaluation ([2503.02943](https://arxiv.org/abs/2503.02943)).
- Structured-noise and signature-MMD generator by Lu & Sester, *Statistics & Risk Modeling* 2025 per OpenAlex ([2407.19848](https://arxiv.org/abs/2407.19848)).
- Universal randomised signatures ([2406.10214](https://arxiv.org/abs/2406.10214)).
- GAN-diffusion hybrid ([2605.27113](https://arxiv.org/abs/2605.27113)).
- ProteuS, a concept-drift generator ([2509.11844](https://arxiv.org/abs/2509.11844)).
- Macro-conditioned synthetic markets, ICAIF 2024 ([10.1145/3677052.3698606](https://doi.org/10.1145/3677052.3698606)).
- CMS-VAE, ICAIF 2025 ([10.1145/3768292.3771253](https://doi.org/10.1145/3768292.3771253)).
- InterDiff, LNCS 2025 ([10.1007/978-3-032-06118-8_13](https://doi.org/10.1007/978-3-032-06118-8_13)).
- Horvath et al., *Market Generators*, Springer Finance 2025 ([10.1007/978-3-031-97239-3_4](https://doi.org/10.1007/978-3-031-97239-3_4)).
- Stress laws under extremal dependence ([2608.13056](https://arxiv.org/abs/2608.13056)).
- Comparative review for VaR ([2401.10370](https://arxiv.org/abs/2401.10370)).
- New Money systematic review ([2510.26076](https://arxiv.org/abs/2510.26076)).

*Generative LOB simulators:*
- FlowLOB ([2608.13096](https://arxiv.org/abs/2608.13096)), ReLOBGen ([2609.35867](https://arxiv.org/abs/2609.35867)) and M3 ([2608.19227](https://arxiv.org/abs/2608.19227)).
- Adversarial post-training of LOB foundation models, ICAIF '26 ([2610.25604](https://arxiv.org/abs/2610.25604)).
- JAX-LOB ([2308.13289](https://arxiv.org/abs/2308.13289)).
- ABIDES-Economist ([2402.09563](https://arxiv.org/abs/2402.09563)).

*LLM market simulators:*
- StockAgent, ACM TIST per arXiv comment ([2407.18957](https://arxiv.org/abs/2407.18957)).
- ASFM ([2406.19966](https://arxiv.org/abs/2406.19966)).
- LLM ABM with loss aversion and path dependence ([2510.12189](https://arxiv.org/abs/2510.12189)).
- SUM, which separates LLM perception from utility-based decisions ([2611.18613](https://arxiv.org/abs/2611.18613)).
- RoleCast, ICAIF 2026 workshop best paper, which trains LLM investor archetypes on 13F disclosures ([2611.37390](https://arxiv.org/abs/2611.37390)).
- Trading-style switching, ACL Findings 2026 ([2602.07023](https://arxiv.org/abs/2602.07023)).
- Two-regime evaluation of LLM-agent markets ([2611.19311](https://arxiv.org/abs/2611.19311)) and its non-LLM surrogate ([2611.19299](https://arxiv.org/abs/2611.19299)).

*Validation of LLM simulations:*
- Individual-level fidelity of LLM investor simulation ([2610.26524](https://arxiv.org/abs/2610.26524)).
- MILA ([2609.15727](https://arxiv.org/abs/2609.15727)).
- Butterfly-effect robustness audits ([2610.28981](https://arxiv.org/abs/2610.28981)).

*ABM calibration with neural posterior estimation:* [2601.07413](https://arxiv.org/abs/2601.07413), [2610.35442](https://arxiv.org/abs/2610.35442) and [2602.15572](https://arxiv.org/abs/2602.15572).

*Leakage and evaluation:*
- Temporal leakage in LLM backtests, TMLR 2026 ([2608.02985](https://arxiv.org/abs/2608.02985)).
- Bias position paper, ICML 2026 per OpenAlex ([2602.14233](https://arxiv.org/abs/2602.14233)).
- Audit of 91 LLM trading papers ([2611.18934](https://arxiv.org/abs/2611.18934)).
- Backtest-to-paper-trading gap ([2609.34510](https://arxiv.org/abs/2609.34510)).

## Open problems stated by authors

**Evaluation discipline**
- "The most urgent open problem is benchmark and evaluation discipline. ... Finance does not yet have an equivalent. Many papers use proprietary data, incompatible horizons, different preprocessing choices, weak or non-overlapping baselines, and downstream tasks that are difficult to compare." — [Diffusion Models in Finance: A Survey](https://arxiv.org/abs/2608.12583)
- "Existing benchmarks designed for financial time series ... primarily target traditional financial markets and predominantly emphasize forecasting tasks." — [CTBench](https://arxiv.org/abs/2508.02758)

**Fidelity versus utility**
- "we show why the following does not work: using a generative model trained under generic loss functions to construct mean-variance portfolios." The authors also write that "generating an excessive number of samples using the generative model does not necessarily improve the accuracy of the estimated statistic." — [Cetingoz & Lehalle](https://arxiv.org/abs/2501.03993)
- "these apparent successes break down under trading backtests: models like GANs or WGAN-GP frequently collapse, yielding extreme and unrealistic results that make the synthetic data unusable in practice." — [Beyond Visual Realism](https://arxiv.org/abs/2601.12990)
- "reproducing all the statistical properties of financial time series, commonly known as stylized facts, remains an open challenge for many existing general-purpose architectures." — [Masi, Coletta, Bartolini](https://arxiv.org/abs/2605.27113)

**Scarce data, memorisation and privacy**
- "With such scarce data, overfitting is hard to avoid, especially under adversarial training where a trained discriminator can memorize the training samples." Path signatures "can fail to capture relevant time series properties at tractable truncation depths." — [Mueller et al.](https://arxiv.org/abs/2606.05138)
- "a strong performance on such metrics may not necessarily correlate with strong privacy implications in real life." — [Zuo et al.](https://arxiv.org/abs/2602.09288)

**Simplified mechanics in LLM simulators**
- "We will address the limitations of the current study, which focuses on the unique context of the China A-share market and employs simplified mechanics such as a single daily call auction and a zero-sum environment." — [TwinMarket](https://arxiv.org/abs/2502.01506)
- "A main limitation of this study is that our framework does not include an order-matching mechanism." — [ACL Findings 2026, trading-style switching](https://aclanthology.org/2026.findings-acl.2006.pdf)

**Behavioural validity of LLM agents**
- The paper focuses "on the “average persona” phenomenon where LLMs exhibit insufficient behavioral variance". It also reports that "among papers that did check variance, the majority found LLM-generated behaviors exhibited lower variance than human populations". — [LLM-Based Social Simulations Require a Boundary](https://arxiv.org/abs/2506.19806)
- "we empirically show this convergence but leave future work to understand the mechanism behind it." Also: "Whether the same dynamics arise in other domains is an open empirical question." — [Ross et al.](https://arxiv.org/abs/2609.04373)
- "LLM social simulations can be sensitive to choices that are often treated as interchangeable or left unaudited." — [Butterfly Effect](https://arxiv.org/abs/2610.28981)
- Two of the paper's numbered findings: "Aggregate activity agreement masks temporal errors" and "Similar activity fidelity can coexist with divergent portfolio trajectories." — [Beyond Behavioral Accuracy](https://arxiv.org/abs/2610.26524)

**Calibration cost**
- "the calibration of a five-minute segment of per-second financial data may require thousands of simulator calls, with each call taking approximately 15 seconds, resulting in a total calibration time exceeding 240 minutes". — [ANTR](https://arxiv.org/abs/2601.06920), citing earlier work
- "reducing the number of trainable parameters does not necessarily reduce overall computational cost. SNPE-TTT still requires target simulations". — [Zhang, Li, Tang](https://arxiv.org/abs/2601.07413)

**Backtests versus live trading**
- "Among the methods advanced to paper trading, all eight ML methods were profitable in the 2025 historical backtest, whereas none of the six selected RL-, LLM-, or agent-based methods were. In paper trading, this pattern nearly reverses". — [Can AI Make Money in Crypto?](https://arxiv.org/abs/2609.34510)
- "We reviewed 164 papers from 2023 to 2025 and found that no single bias is discussed in more than 28 percent of studies." — [Kong et al.](https://arxiv.org/abs/2602.14233)

## Methodological weaknesses observed

1. **Realism is checked with a menu, not a protocol.** Generator papers each pick a subset of checks:
   - stylized facts (fat tails, volatility clustering, leverage effect);
   - a discriminative score;
   - a utility test.

   Preprocessing and horizons also differ across papers, so results do not add up across papers ([survey 2608.12583](https://arxiv.org/abs/2608.12583)). Nobody tests whether the fidelity metrics in use actually predict downstream usefulness. [Beyond Visual Realism](https://arxiv.org/abs/2601.12990) shows a case where they do not: stylized facts pass, but the backtest collapses.
2. **Synthetic data seen as a free lunch.** Papers augment small samples with many synthetic draws without accounting for the information limit of the original sample ([Cetingoz & Lehalle](https://arxiv.org/abs/2501.03993)).
3. **Memorisation is not tested.** Financial generators are typically trained on one historical path per asset ([2606.05138](https://arxiv.org/abs/2606.05138)). Yet query #17 found no paper that measures data copying or membership inference for market time-series generators; privacy work in finance is on tabular data ([2602.09288](https://arxiv.org/abs/2602.09288)). A generator that copies the test period inflates any train-on-synthetic-test-on-real (TSTR) or backtest utility score. This is a look-ahead channel that nobody checks.
4. **Non-stationarity is largely ignored.** Most generators are fitted on pooled history and evaluated in-sample, or with random rather than forward-in-time splits.
   - Exceptions are rare: regime or macro conditioning ([CoFinDiff](https://arxiv.org/abs/2503.04164), [ICAIF 2024 macro-conditioned](https://doi.org/10.1145/3677052.3698606)) and drift generators ([ProteuS](https://arxiv.org/abs/2509.11844)).
   - [CTBench](https://arxiv.org/abs/2508.02758) reports rankings separately for each year from 2021 to 2024 and advises users to "diagnose their market regime", which implies that the rankings are regime-dependent.
5. **Possible leakage in historical LLM market simulators.** LLM simulators replay real historical periods with real news: [MarketSim](https://proceedings.mlr.press/v306/piao26b.html) is grounded in more than 12k real documents and reports a price-tracking MAPE, and [TwinMarket](https://arxiv.org/abs/2502.01506) uses a China A-share setting. Meanwhile, LLMs are known to leak post-period information in backtests ([2608.02985](https://arxiv.org/abs/2608.02985), [2611.06808](https://arxiv.org/abs/2611.06808), [2602.14233](https://arxiv.org/abs/2602.14233)). *Caveat:* from the abstracts alone we could not tell whether these simulators evaluate only after the model's training cutoff. This needs a full-text check in Phase 3.
6. **LLM agents are too homogeneous and too fragile.**
   - Low behavioural variance, the "average persona" ([2506.19806](https://arxiv.org/abs/2506.19806)).
   - Correlation that rises with model capability ([2609.04373](https://arxiv.org/abs/2609.04373)).
   - Large sensitivity to persona representation and architecture ([2610.28981](https://arxiv.org/abs/2610.28981)).

   Yet macro realism claims are usually made from a single configuration. Individual-level fidelity checks against real investors are rare and rely on proprietary data ([2610.26524](https://arxiv.org/abs/2610.26524)).
7. **Market mechanics are oversimplified.** Examples are a daily call auction and a zero-sum environment (TwinMarket), or no order matching at all ([ACL Findings 2026](https://aclanthology.org/2026.findings-acl.2006.pdf)). Stylized facts that depend on continuous trading (intraday volatility clustering, spread dynamics) then cannot be assessed.
8. **Calibration is validated in a well-specified world.** ABM calibration papers mostly show they can recover parameters on textbook ABMs. ANTR's experiments, for example, are organised around the Brock–Hommes and PGPS models (seen in its table of contents). There is no evidence of misspecification checks against real data, such as posterior predictive checks or coverage under a wrong model ([2601.06920](https://arxiv.org/abs/2601.06920), [2601.07413](https://arxiv.org/abs/2601.07413)).
9. **Sim-to-real is not measured.**
   - Agents and strategies are developed against simulators or backtests, and the sim-to-real gap is rarely measured.
   - When it is measured, rankings reverse ([2609.34510](https://arxiv.org/abs/2609.34510)).
   - The audit of 91 LLM trading papers finds that 51% deduct no trading costs and that the median test window is 12 months ([2611.18934](https://arxiv.org/abs/2611.18934)).
   - Generative simulators post-trained against a critic can reward-hack. [2610.25604](https://arxiv.org/abs/2610.25604) has a section titled "Reward hacking"; we saw only the table of contents.
10. **Cost and reproducibility.** Large LLM-agent simulators need many API calls and are not deterministic. Distilled or hybrid surrogates are only beginning to appear ([SUM](https://arxiv.org/abs/2611.18613), [2611.19299](https://arxiv.org/abs/2611.19299)).

## Underused transfers

- **Memorisation and data-copying audits from image and LLM generative modelling.** Examples are nearest-neighbour distance-ratio tests, membership-inference attacks, and extraction attacks. Here they appear only in general time series ([LBRM 2505.03490](https://arxiv.org/abs/2505.03490)) and in tabular finance ([2602.09288](https://arxiv.org/abs/2602.09288)).
  - *Why it fits:* financial generators are trained on tiny effective samples of a single path, so copying is likely. Copying also inflates utility metrics in a way that is equivalent to look-ahead.
- **Meta-evaluation of metrics, as done for FID and BLEU.** That work correlates automatic metrics with a ground-truth target across many models.
  - *Why it fits:* here the target is downstream decision error (portfolio, VaR, strategy Sharpe ratio). This would tell the field which fidelity metrics to trust (see weakness 1).
- **Misspecification-robust simulation-based inference** (robust NPE, generalised-Bayes and power posteriors, posterior predictive checks), standard in cosmology and epidemiology.
  - *Why it fits:* every market ABM is misspecified. In finance, SBI is used mostly for parameter recovery in toy models ([2610.35442](https://arxiv.org/abs/2610.35442), [2601.07413](https://arxiv.org/abs/2601.07413), [2602.15572](https://arxiv.org/abs/2602.15572)).
- **Domain randomisation over a calibrated posterior, from robotics sim-to-real.**
  - *Why it fits:* an SBI posterior over simulator parameters, or an ensemble of generators, is exactly the distribution over environments that robust RL needs. It tackles the reversal seen in [2609.34510](https://arxiv.org/abs/2609.34510) without needing live trading.
- **Pluralistic or distributional alignment and persona steering, from LLM alignment.**
  - *Why it fits:* the "average persona" ([2506.19806](https://arxiv.org/abs/2506.19806)) is a distribution-matching failure. Methods that fit LLM action distributions to population data, such as RoleCast's use of 13F disclosures ([2611.37390](https://arxiv.org/abs/2611.37390)), are barely used in market simulation.
- **Knowledge distillation of LLM agents into small policies.**
  - *Why it fits:* this makes 10,000-agent markets feasible on one GPU and enables repeated-seed robustness audits. It is just starting here ([2611.19299](https://arxiv.org/abs/2611.19299), [SUM](https://arxiv.org/abs/2611.18613)).
- **Conformal and two-sample testing with signature or random-feature kernels as formal "realism tests"**, with error control instead of eyeballed plots.
  - *Why it fits:* the feature maps already exist ([2606.05138](https://arxiv.org/abs/2606.05138), [2406.10214](https://arxiv.org/abs/2406.10214)) but are used as training losses rather than as calibrated tests.

## Data and benchmark landscape

| Resource | What | Access / licence | Notes |
|---|---|---|---|
| Daily and intraday equity prices (yfinance / Yahoo, Stooq) | OHLCV for US and global equities | Free; Yahoo's terms of service restrict redistribution [unverified detail] | The default for synthetic-returns papers. Survivorship bias if delisted tickers are dropped. |
| Binance public data | Klines, trades and aggTrades for spot and futures; some L2 data | Free download [link not re-checked in this pass] | Basis of crypto benchmarks. Round-the-clock trading. |
| CTBench dataset ([2508.02758](https://arxiv.org/abs/2508.02758)) | Curated high-frequency crypto panel, with code for 2 tasks and many generators | The paper describes it as open-source | Closest existing benchmark for utility-aware generator evaluation. |
| TSGBench ([2309.03755](https://arxiv.org/abs/2309.03755)) | General time-series-generation benchmark (one stock dataset, one exchange-rate dataset) | Open-source | Weak on finance (CTBench's critique). |
| LOBSTER, FI-2010, crypto L2 | Message- and book-level data | LOBSTER is paid (sample files are free); FI-2010 is public | See `microstructure.md`. LOB-Bench ([2502.09172](https://arxiv.org/abs/2502.09172)) is the evaluation standard. |
| SEC 13F filings (EDGAR) | Quarterly institutional holdings | Free, public [link not re-checked] | Used by RoleCast ([2611.37390](https://arxiv.org/abs/2611.37390)) to ground LLM investor archetypes. The best public behavioural ground truth at portfolio level. |
| ABIDES / ABIDES-Economist ([2402.09563](https://arxiv.org/abs/2402.09563)), JAX-LOB ([2308.13289](https://arxiv.org/abs/2308.13289)), MarS ([2409.07486](https://arxiv.org/abs/2409.07486)), TRADES ([2502.07071](https://arxiv.org/abs/2502.07071)) | Simulators: agent-based, GPU-based, and generative | Public code [repository licences not checked] | JAX-LOB makes large calibration and RL sweeps feasible on one GPU. |
| Lopez-Lira framework ([2504.10789](https://arxiv.org/abs/2504.10789)), TwinMarket ([2502.01506](https://arxiv.org/abs/2502.01506)) | LLM market simulators | The Lopez-Lira paper describes its framework as open-source; TwinMarket's code was not checked [unverified] | Base for leakage and heterogeneity studies. |
| Individual investor trade records | Ground truth at the level of single investors | Proprietary (e.g., [2610.26524](https://arxiv.org/abs/2610.26524) uses a private dataset with privacy protection) | Not available to a solo undergraduate. |

**What is missing:**
1. A shared, forward-in-time benchmark of synthetic return generators with a fixed metric suite and decision-based targets.
2. Any memorisation or privacy benchmark for market time-series generators.
3. A protocol for validating LLM market simulators only after the model's training cutoff.
4. Public behavioural ground truth below the 13F level, such as retail flows.
5. A standard real-data calibration task for ABMs, with posterior predictive checks.

## Gaps

**G-GS-1: Nobody knows which fidelity metrics for synthetic financial data predict downstream decision quality. A meta-evaluation of metrics is missing.**
- *Evidence:*
  - The field lacks evaluation discipline, and results do not add up across papers ([2608.12583](https://arxiv.org/abs/2608.12583)).
  - Stylized facts pass while backtests collapse ([2601.12990](https://arxiv.org/abs/2601.12990)).
  - Generic losses fail for portfolios ([2501.03993](https://arxiv.org/abs/2501.03993)).
  - CTBench evaluates utility but does not ask which fidelity metric tracks it ([2508.02758](https://arxiv.org/abs/2508.02758)).
- *Why A/A\*:* Train about 10 generator families (GAN, diffusion, VAE, signature or random-feature matching, simple baselines such as a GARCH model and a block bootstrap) across assets and regimes. Correlate about 20 fidelity metrics with decision errors (minimum-variance and HRP portfolio error, VaR backtest exceptions, strategy Sharpe ratio gap). Report which metrics are valid and which mislead. This is a clean "metric validity" contribution in the style of FID and BLEU critiques, a good fit for KDD, CIKM resource tracks or NeurIPS Datasets & Benchmarks.
- *Feasibility:* High. Daily and hourly public data (equities and Binance), small models, one GPU. The main cost is engineering many generators, and CTBench and TSGBench code can be reused.

**G-GS-2: Memorisation and data copying in financial time-series generators have not been measured, and copying silently inflates utility and backtest scores.**
- *Evidence:*
  - Generators train on scarce single-path data where "a trained discriminator can memorize the training samples" ([2606.05138](https://arxiv.org/abs/2606.05138)).
  - Query #17 returned no finance market-data memorisation study. Membership-inference tools exist for general time series ([2505.03490](https://arxiv.org/abs/2505.03490)) and for financial tabular data ([2602.09288](https://arxiv.org/abs/2602.09288)).
  - Privacy is a stated motivation for synthetic financial data ([2401.00081](https://arxiv.org/abs/2401.00081)).
- *Why A/A\*:*
  - Define copy and novelty tests for multivariate return and order-flow paths (nearest-neighbour distance ratios in signature or random-feature space, membership inference, extraction of test windows).
  - Show how much reported TSTR or backtest utility vanishes once copying is controlled for.
  - Propose a novelty–fidelity frontier.

  This is a methods-plus-audit paper, a fit for KDD, ICDM or NeurIPS (privacy and evaluation).
- *Feasibility:* High. Public generators and data, cheap compute, and a crisp, falsifiable hypothesis.

**G-GS-3: LLM market simulators are validated on historical periods that their LLMs may have memorised. There is no protocol to separate emergent behaviour from leaked behaviour.**
- *Evidence:*
  - MarketSim grounds agents in more than 12k real documents and reports a price-tracking MAPE ([PMLR](https://proceedings.mlr.press/v306/piao26b.html)).
  - TwinMarket uses a China A-share setting ([2502.01506](https://arxiv.org/abs/2502.01506)).
  - LLMs leak post-period knowledge in backtests and do not know their own temporal boundaries ([2608.02985](https://arxiv.org/abs/2608.02985), [2611.06808](https://arxiv.org/abs/2611.06808)).
  - Look-ahead bias is rarely discussed in the field ([2602.14233](https://arxiv.org/abs/2602.14233)).
- *Why A/A\*:* A validation protocol with these parts:
  - windows after the training cutoff, using open-weight models with documented cutoffs;
  - anonymised and date-shifted replays (ticker and entity masking);
  - counterfactual news injections;
  - a "leakage gap" statistic for macro realism metrics.

  This fits ACL/EMNLP (evaluation) or ICAIF. It differs from G-AG-4, which concerns agents' trading returns; this gap concerns whether the simulator's realism claims hold.
- *Feasibility:* Medium-High. Small open LLMs (7–8B, quantised) on one GPU with hundreds of agents, or distilled surrogates. Lopez-Lira's open framework can serve as the market. The cost is in tokens and time, not data.

**G-GS-4: LLM trader populations are not calibrated to empirical behavioural distributions, and the effect of agent heterogeneity on emergent market statistics is unquantified.**
- *Evidence:*
  - The "average persona" and lower-than-human variance ([2506.19806](https://arxiv.org/abs/2506.19806)).
  - Correlation rises with capability ([2609.04373](https://arxiv.org/abs/2609.04373)).
  - Sensitivity to persona representation ([2610.28981](https://arxiv.org/abs/2610.28981)).
  - Aggregate fit masks individual-level errors ([2610.26524](https://arxiv.org/abs/2610.26524)).
  - RoleCast shows 13F holdings can supervise investor archetypes ([2611.37390](https://arxiv.org/abs/2611.37390)).
- *Why A/A\*:*
  - Fit LLM populations to the distributions of holdings changes in 13F data, using distributional or pluralistic alignment, LoRA, or persona steering.
  - Measure how heterogeneity (variance and correlation of actions) drives stylized facts: volume, volatility clustering, crash frequency.
  - Give a scaling law relating heterogeneity to realism.

  This fits NeurIPS, ICML or ACL. It overlaps with G-AG-7 (measuring monoculture). The new part here is calibrating to public data and the causal link from heterogeneity to stylized facts.
- *Feasibility:* Medium. 13F data is free but quarterly and coarse. Fine-tuning small LLMs is feasible on one GPU, while the market layer needs a cheap matching engine. There is a risk of a weak link between holdings data and intraday statistics, so stylized facts should be restricted to daily ones.

**G-GS-5: Market ABMs and generative simulators are calibrated as if the model were correct. Misspecification-aware calibration with posterior predictive validation on real data is missing.**
- *Evidence:*
  - SBI and surrogate calibration papers focus on parameter recovery and compute cost in textbook ABMs ([2601.06920](https://arxiv.org/abs/2601.06920), [2601.07413](https://arxiv.org/abs/2601.07413), [2610.35442](https://arxiv.org/abs/2610.35442)).
  - Matching in data space does not imply matching parameters (ANTR).
  - Calibration is expensive: more than 240 minutes for 5 minutes of data ([2601.06920](https://arxiv.org/abs/2601.06920)).
- *Why A/A\*:* Bring robust NPE, generalised Bayes and amortised posterior predictive checks to JAX-accelerated LOB or daily ABMs on real crypto or equity data. Report coverage under deliberate misspecification and which stylized facts each ABM can never match. This fits ICML, AISTATS-style ECML-PKDD, or ICAIF.
- *Feasibility:* Medium-High. JAX-LOB and simple ABMs (Brock–Hommes, Chiarella-type) run thousands of simulations per minute on one GPU. SBI libraries are mature. The required statistics background is moderate.

**G-GS-6: Trading agents developed in simulators or generators are rarely tested for sim-to-real transfer. Posterior or ensemble domain randomisation is an untested remedy.**
- *Evidence:*
  - Rankings reverse between backtest and paper trading ([2609.34510](https://arxiv.org/abs/2609.34510)).
  - Generative simulators can reward-hack under adversarial post-training ([2610.25604](https://arxiv.org/abs/2610.25604); table of contents seen only).
  - MarS and TRADES promote counterfactual training environments without measuring transfer ([2409.07486](https://arxiv.org/abs/2409.07486), [2502.07071](https://arxiv.org/abs/2502.07071)).
- *Why A/A\*:*
  - Train simple RL or allocation agents under three settings: (a) a point-calibrated simulator, (b) a posterior-randomised simulator (from G-GS-5), and (c) a generator ensemble.
  - Evaluate on held-out real periods with costs included.
  - Quantify the sim-to-real gap and propose a gap predictor (simulator disagreement), using robotics-style domain randomisation.

  This differs from G-MS-4, which is off-policy evaluation for execution. It fits KDD, ICAIF or ECML-PKDD.
- *Feasibility:* Medium. It builds on G-GS-5, and daily-frequency agents keep compute small. The real test is a historical holdout (no live capital), which must be stated as a limitation.

**G-GS-7: Conditional and regime-aware generators are not evaluated forward in time or on tail dependence. Whether they can extrapolate to an unseen regime is unknown.**
- *Evidence:*
  - Conditional generators ([CoFinDiff](https://arxiv.org/abs/2503.04164), [macro-conditioned ICAIF 2024](https://doi.org/10.1145/3677052.3698606)) and drift generators ([ProteuS](https://arxiv.org/abs/2509.11844)) exist.
  - CTBench reports rankings separately for each year ([2508.02758](https://arxiv.org/abs/2508.02758)).
  - Stress generation needs tail-dependence preservation ([2608.13056](https://arxiv.org/abs/2608.13056)).
  - Diffusion factor models add factor structure ([2504.06566](https://arxiv.org/abs/2504.06566)), but this pass did not check how they behave out of time under regime shifts.
- *Why A/A\*:* A leave-one-regime-out protocol (for example, train excluding 2020 or 2022 and condition on that period's macro or volatility descriptors). Measure tail-dependence and drawdown fidelity, and compare against strong parametric baselines such as DCC-GARCH with Student-t errors and a filtered historical bootstrap. This could be a benchmark or analysis paper for CIKM or ICDM.
- *Feasibility:* High. Public daily data, small models; FRED macro series are free.

*Lower-confidence leads, not developed into gaps:*
- Cheap, faithful LLM-agent markets through distillation into non-LLM surrogates ([2611.19299](https://arxiv.org/abs/2611.19299), [SUM](https://arxiv.org/abs/2611.18613)). This is an enabler for G-GS-3 and G-GS-4, not a paper on its own.
- Formal realism hypothesis tests using signature or random-feature kernels with error control ([2606.05138](https://arxiv.org/abs/2606.05138)). This could fold into G-GS-1.
- LLM-agent markets as "world models" with separable stages of information simulation and macro emergence ([2611.19311](https://arxiv.org/abs/2611.19311)).

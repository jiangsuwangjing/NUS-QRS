# Financial Time-Series Forecasting (Volatility, Regimes, Time-Series Foundation Models, Benchmarks) — Landscape (Phase 1)

*Compiled December 2026. Frontier = 2024–2026 work. Every paper listed below was seen in a fetched page or a search result with its real title and a working link. Tags used:*
- *[read]: the abstract or full text was fetched and read.*
- *[title-level]: the title and link were confirmed in search results, but the content was **not** read. Claims about these papers come only from their titles.*
- *[venue unverified]: the venue was not confirmed on a fetched page.*

*Tooling note: the shared WebFetch budget ran out partway through, and OpenAlex rate-limited 2 of its 4 calls. Some papers therefore stay at [title-level]. Before Phase 2, read the abstracts of the [title-level] items marked "priority".*

## Scope

This file covers:
- **Volatility forecasting.** Realized volatility (RV) and realized measures. HAR-family econometric baselines compared with deep and foundation models. Value-at-Risk (VaR) and quantile and tail forecasting.
- **Regime detection and regime-aware forecasting.** Statistical jump models, HMMs, and in-context learning under regime change.
- **Time-series foundation models (TSFMs) applied to financial series.**
  - General TSFMs: Chronos / Chronos-Bolt / Chronos-2, TimesFM, Moirai, Lag-Llama, TTM, Toto, Sundial, TiRex.
  - Finance-native FMs: Kronos, FinCast, the finance-pretrained TSFM vintages of Rahimikia et al.
  - How these models are evaluated: zero-shot, fine-tuned, and contamination and look-ahead issues.
- **Probabilistic forecasting.** CRPS and calibration, conformal methods, heavy tails.
- **Benchmarks and datasets.** FinTSB, FinTSBridge, FinStressTS, LOB benchmarks, VOLARE, and general TSFM benchmarks (GIFT-Eval, fev-bench).

Out of scope: LLM agents for trading, factor investing and cross-sectional asset pricing, and RL portfolio management. Other landscape files cover those. Text-based volatility prediction is touched on only where it bears on forecasting evaluation.

## Query log

| # | Source | Query | Notable hits |
|---|---|---|---|
| 1 | OpenAlex | `search=time series foundation model financial`, from 2023-06, sort by citations | Rate-limited twice. No result. |
| 2 | WebSearch (arXiv) | `site:arxiv.org FinTSB benchmark financial time series forecasting` | FinTSB (2502.18834), FinTSBridge (2503.06928), FinStressTS (2606.03184), FinCast (2508.19609) |
| 3 | WebSearch (arXiv) | `site:arxiv.org time series foundation models financial returns zero-shot evaluation TimesFM Chronos Moirai` | Re(Visiting) TSFMs in Finance (2511.18578), preregistered index-futures evaluation (2611.12141), Pretrained TSFMs for return forecasting (2606.27100), Kronos (2508.02739), RV with TSFMs (2607.05291), TimeRAF (2412.20810) |
| 4 | WebSearch (arXiv) | `site:arxiv.org realized volatility forecasting time series foundation models HAR benchmark` | TimesFM for RV (2505.11163), Brini RV-TSFM (2607.05291) |
| 5 | arXiv abs/html/pdf fetches (16 pages) | 2511.18578, 2607.05291 (2 parts), 2611.12141, 2508.19609, 2502.18834, 2503.06928, 2505.11163, 2606.27100, 2510.13654, 2609.20554, 2507.05470, 2602.03903, 2602.19732, 2410.11773, 2606.03184, 2507.18577, 2402.05272 | Limitations and future-work quotes (see below) |
| 6 | AAAI OJS | Kronos article page | Kronos is in AAAI-26, Vol. 40 No. 30, DOI 10.1609/aaai.v40i30.39730 |
| 7 | OpenAlex | `search=realized volatility forecasting deep learning`, sort by citations | Irrelevant. Search relevance broke down under citation sort. |
| 8 | OpenAlex | `title_and_abstract.search: realized volatility neural network`, from 2023, sort by citations | Intraday commonality (JFEC 2023), IRFA review 2024, NBEATSx-RV (ESWA 2023), GNN spillover RV (IJF 2024), RV review (Fin. Innovation 2026), ML stock-market volatility (IRFA 2024), hybrid ML (IREF 2025) |
| 9 | WebSearch (arXiv) | `site:arxiv.org market regime detection deep learning statistical jump model 2025` | JM downside-risk paper (2402.05272), JM extension (SSRN 4556048), regime-based factor and asset allocation (2410.14841, 2406.09578) |
| 10 | WebSearch (arXiv) | `site:arxiv.org survey foundation models financial time series forecasting 2025` | FFM survey (2507.18577), TSFM survey (2405.02358), FM fine-tuning for TS (2607.23146) |
| 11 | WebSearch (arXiv) | `site:arxiv.org look-ahead bias time series foundation models pretraining data leakage financial evaluation` | Leakage in TSFM evaluation (2510.13654), look-ahead bias with pretrained models (2609.20554), DatedGPT (2603.11838) |
| 12 | WebSearch (arXiv) | `site:arxiv.org conformal prediction financial volatility value-at-risk forecasting distribution shift 2025` | TCP (2507.05470), regime-weighted conformal VaR (2602.03903) |
| 13 | WebSearch | `DoubleAdapt meta-learning incremental learning stock trend forecasting KDD 2023 arxiv` | DoubleAdapt (2306.09862) |
| 14 | WebSearch (arXiv) | `site:arxiv.org time series foundation model Value-at-Risk quantile forecasting tail risk Chronos TimesFM` | TimesFM for VaR (2410.11773) |
| 15 | WebSearch | `VOLARE realized volatility dataset Cipollini open access` | VOLARE (2602.19732), Rough HAR (2609.21587), many realized measures (2411.17136) |
| 16 | WebSearch (arXiv) | `site:arxiv.org limit order book deep learning benchmark LOBCAST forecasting robustness` | LOB benchmark study (2308.01915; Springer DOI 10.1007/s10462-024-10715-4) |
| 17 | WebSearch (arXiv/ICML) | `site:arxiv.org regime-aware forecasting financial time series foundation model regime switching changepoint` | In-Context Learning Under Regime Change (ICML 2026; 2604.16988), Regime-switching S&P 500 vol (2510.03236), Dynamic windowing via regimes (2609.05460) |
| 18 | WebSearch (ACL Anthology) | `site:aclanthology.org volatility prediction earnings call language model 2024 2025` | Same Company, Same Signal (Findings ACL 2025) |
| 19 | WebSearch (ACM DL) | `site:dl.acm.org ICAIF time series foundation model financial forecasting 2025` | No direct ACM DL hits. Found TSFMs for multivariate financial TS (2507.07296) and Multivariate Chronos (2605.21504). |
| 20 | WebSearch (arXiv/OpenReview) | Chronos-2. Then `site:openreview.net GIFT-Eval ...` | Chronos-2 (2510.15821), GIFT-Eval (2410.10393), fev-bench (2509.26468) |
| 21 | WebSearch (arXiv) | `site:arxiv.org probabilistic forecasting financial returns diffusion model CRPS calibration heavy tails benchmark` | Neural Lévy SDE (2509.01041), DeepLévy (2605.10364), IV-surface latent diffusion (2608.22478), diffusion copulas (2605.19685) |
| 22 | WebSearch (arXiv/AAAI) | `site:arxiv.org test-time adaptation time series foundation models online non-stationary forecasting` | TTA for non-stationarity (AAAI; 2501.04970), Survey of post-training in TSFMs (2607.20002), Test Time Learning (2409.14012) |
| 23 | WebSearch (arXiv) | `site:arxiv.org decision-focused learning volatility forecasting portfolio loss` | Smart Predict-then-Optimize in real markets (2601.04062), decision-informed NN with LLM (2502.00828) |
| 24 | WebSearch | ICAIF 2025 volatility and regime detection (ACM DL) | No usable ACM DL hits. Re-found 2510.03236. |

Sources used: OpenAlex API, WebSearch (arXiv, OpenReview, ACL Anthology, ACM DL, AAAI OJS, ICML virtual site), and direct arXiv page fetches.

## State of the art 2023–2026

| Paper | Venue / year | Link | Contribution |
|---|---|---|---|
| Kronos: A Foundation Model for the Language of Financial Markets (Shi et al.) [read] | AAAI 2026 | [AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/39730), [arXiv](https://arxiv.org/abs/2508.02739) | Finance-native FM. Tokenises K-lines (OHLCV) and is autoregressively pretrained on >12B records from 45 exchanges. Claims +93% RankIC over the best TSFM zero-shot, and 9% lower volatility MAE. |
| FinCast: A Foundation Model for Financial Time-Series Forecasting [read] | arXiv preprint, 2025 | [arXiv](https://arxiv.org/abs/2508.19609) | Finance-specific TSFM that targets temporal non-stationarity, cross-domain shift (stocks vs commodities) and mixed resolutions. Claims SOTA zero-shot. |
| Re(Visiting) Time Series Foundation Models in Finance (Rahimikia, Ni, Wang) [read] | arXiv / SSRN, 2025 | [arXiv](https://arxiv.org/abs/2511.18578), DOI 10.2139/ssrn.5770562 | Large global daily excess-return study. Off-the-shelf TSFMs "generally perform poorly". Finance pretraining helps some settings, but TSFMs do not consistently beat strong benchmarks. Released finance-pretrained vintages. |
| Forecasting Realized Volatility with TSFMs: A Comparison with Econometric Benchmarks (Brini) [read] | arXiv preprint, 2026 | [arXiv](https://arxiv.org/abs/2607.05291) | 9 zero-shot TSFMs vs 8 HAR-type models on 50 assets (VOLARE) at 1-, 5- and 22-day horizons. As a class, TSFMs do not beat Log-HAR. Only TTM (<1M params) narrowly wins on QLIKE. A TTM + Log-HAR average enters the MCS for 98–100% of assets. |
| Do TSFMs Forecast Index-Futures Returns? A Preregistered Evaluation (Upadhyay) [read] | arXiv preprint, 2026 | [arXiv](https://arxiv.org/abs/2611.12141) | Preregistered, blind evaluation on intraday NQ/ES futures. 0/160 cells beat no-change (SPA p = 1.0). Shows that RankIC and price-level correlation are inflated by construction. |
| Pretrained TSFMs for Financial Return Forecasting (Noguer i Alonso, Franklin) [read] | arXiv preprint, 2026 | [arXiv](https://arxiv.org/abs/2606.27100) | Zero-shot TimesFM-2.5, Moirai-2.0, Chronos-2 and TimeGPT vs NBEATS, PatchTST and iTransformer on 5 large-cap stocks. Gains over a random walk are small and rarely significant. Calls TSFMs "practical priors", not alpha. |
| Foundation Time-Series AI Model for Realized Volatility Forecasting (Goel et al.) [read] | arXiv preprint, 2025 | [arXiv](https://arxiv.org/abs/2505.11163) | TimesFM for RV. Zero-shot is a "reasonable baseline". Incremental fine-tuning beats econometric models under DM and GW tests. |
| Time-Series Foundation AI Model for Value-at-Risk Forecasting (Goel, Pasricha, Kanniainen) [read] | arXiv preprint, 2024–25 | [arXiv](https://arxiv.org/abs/2410.11773) | TimesFM quantile forecasts for VaR on S&P 100 constituents, with 8.5 years out of sample. Fine-tuned it is comparable to GAS and better than GARCH. Zero-shot is not optimal. |
| Does Training on Future Data Pay? Look-Ahead Bias in Forecasting with Pretrained Models (Chen et al.) [read] | arXiv working paper, 2026 | [arXiv](https://arxiv.org/abs/2609.20554) | Uses annual-vintage finance TSFMs to show that post-origin training changes measured accuracy and certainty-equivalent return (median CER difference about −1.8 pp in the US). Look-ahead bias in TSFMs is measurable and sign-ambiguous. |
| Rethinking Evaluation in the Era of TSFMs: (Un)known Information Leakage Challenges (Meyer et al.) [read] | arXiv preprint, 2025–26 | [arXiv](https://arxiv.org/abs/2510.13654) | Separates direct (sample-overlap) leakage from indirect (temporally overlapping, correlated series) leakage. Demonstrates indirect leakage with stock indices, including the COVID crash. Requires strict global post-training test periods. |
| FinTSB: A Comprehensive and Practical Benchmark for Financial Time Series Forecasting (Hu et al.) [read] | arXiv 2025. Published in Frontiers of Computer Science (2026) per the publisher listing. | [arXiv](https://arxiv.org/abs/2502.18834), [publisher](https://journal.hep.com.cn/fcs/EN/10.1007/s11704-026-51064-5) | 20 anonymised datasets across 4 movement regimes (up, down, volatile, extreme). Ranking, portfolio and error metrics. TopK-Drop backtest with a 0.1% fee. |
| FinTSBridge: A New Evaluation Suite for Real-world Financial Prediction with Advanced Time Series Models [read] | arXiv preprint, 2025 | [arXiv](https://arxiv.org/abs/2503.06928) | 3 datasets (20 global indices, CSI 300 ETF options at minute frequency, BTC hourly). 16 TS models. New msIC/msIR metrics. A naive model has low error but no correlation. |
| FinStressTS: A Parametric Synthetic Benchmark for Time-Series Forecasting in Finance (Sun, Koa, …, Huang; NUS/NTU) [read] | KDD 2026 | [arXiv](https://arxiv.org/abs/2606.03184) | 30 synthetic environments with a known data-generating process (DGP): GARCH, HAR, heavy tails, regime switching, Hawkes jumps, zero-inflated. AR, HAR and DLinear beat Transformers on point accuracy. DeepAR is best on CRPS in 24/30. Neural models need 2–3× the data for comparable calibration. **No pretrained TSFMs were evaluated.** |
| VOLatility Archive for Realized Estimates (VOLARE) (Cipollini et al.) [read] | arXiv preprint, 2026 | [arXiv](https://arxiv.org/abs/2602.19732) | Public archive of realized measures (RV, BPV, semivariances, RK, realized covariances) for US stocks (from 2015), FX and futures (from 2009), with HAR and MEM baselines. |
| Volatility Forecasting with Machine Learning and Intraday Commonality | J. Financial Econometrics, 2023 | [DOI](https://doi.org/10.1093/jjfinec/nbad005) | Most-cited recent ML-for-RV paper in OpenAlex (138 citations). Cross-asset pooling and intraday commonality for ML volatility models. [title-level for content] |
| Forecasting realized volatility with spillover effects: Perspectives from graph neural networks | Int. J. Forecasting, 2024 | [DOI](https://doi.org/10.1016/j.ijforecast.2024.09.002) | GNN-based RV forecasting with cross-asset spillovers. [title-level for content] |
| Downside Risk Reduction Using Regime-Switching Signals: A Statistical Jump Model Approach (Shu, Yu, Mulvey) [read] | arXiv preprint, 2024 | [arXiv](https://arxiv.org/abs/2402.05272) | Statistical jump models vs HMMs for online bull/bear regimes on S&P 500, DAX and Nikkei (1990–2023 out of sample) with a 10 bp cost and a 1-day delay. Documents the gap between in-sample and online regime inference. |
| Taming Tail Risk in Financial Markets: Conformal Calibration for Nonstationary Portfolio VaR (Schmitt) [read] | arXiv preprint, 2026 | [arXiv](https://arxiv.org/abs/2602.03903) | Regime-weighted conformal calibration (time decay × kernel on RV and |return|) that wraps any quantile forecaster. Basel-style Kupiec, Christoffersen and DQ backtests on CRSP portfolios. |
| Temporal Conformal Prediction (TCP) (Aich et al.) [read] | arXiv preprint, 2025–26 | [arXiv](https://arxiv.org/abs/2507.05470) | Rolling split-conformal on top of GBM quantile forecasts, plus a Robbins-Monro coverage controller. S&P 500, BTC and gold VaR vs GARCH, historical simulation and ACI. |
| Advancing Financial Engineering with Foundation Models: Progress, Applications, and Challenges (Chen et al.) [read] — survey | arXiv 2025 (DOI 10.1016/j.eng.2025.11.029) | [arXiv](https://arxiv.org/abs/2507.18577) | Survey of financial FMs: language, time-series and vision-language. Names data availability, scalability and infrastructure as the challenges. |
| Advances in forecasting realized volatility: a review of methodologies — survey | Financial Innovation, 2026 | [DOI](https://doi.org/10.1186/s40854-025-00809-5) | Recent RV methodology review. [title-level for content] |
| Prediction of realized volatility and implied volatility indices using AI and machine learning: A review — survey | Int. Rev. Financial Analysis, 2024 | [DOI](https://doi.org/10.1016/j.irfa.2024.103221) | ML-for-volatility review (118 citations). [title-level for content] |

**Other relevant work, confirmed at title level (not read):**
- General TSFMs and benchmarks:
  - Chronos-2: From Univariate to Universal Forecasting ([arXiv 2510.15821](https://arxiv.org/abs/2510.15821v1))
  - GIFT-Eval ([arXiv 2410.10393](https://arxiv.org/pdf/2410.10393))
  - fev-bench: A Realistic Benchmark for Time Series Forecasting ([arXiv 2509.26468](https://arxiv.org/html/2509.26468))
  - Empowering Time Series Analysis with Foundation Models: A Comprehensive Survey ([arXiv 2405.02358](https://arxiv.org/html/2405.02358v3))
  - A Survey of Post-Training in Time Series Foundation Models ([arXiv 2607.20002](https://arxiv.org/pdf/2607.20002))
  - TimeRAF: Retrieval-Augmented Foundation model for Zero-shot TS Forecasting ([arXiv 2412.20810](https://arxiv.org/pdf/2412.20810))
- Finance-specific TSFM use:
  - Time Series Foundation Models for Multivariate Financial Time Series Forecasting ([arXiv 2507.07296](https://arxiv.org/abs/2507.07296v1))
  - Multivariate Financial Forecasting using the Chronos Time Series Foundation Models ([arXiv 2605.21504](https://arxiv.org/pdf/2605.21504))
- Non-stationarity and adaptation:
  - DoubleAdapt: A Meta-learning Approach to Incremental Learning for Stock Trend Forecasting ([arXiv 2306.09862](https://arxiv.org/abs/2306.09862); KDD 2023 [venue unverified])
  - Battling the Non-stationarity in Time Series Forecasting via Test-time Adaptation ([AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/33965); [arXiv 2501.04970](https://arxiv.org/html/2501.04970v1))
- Regimes:
  - In-Context Learning Under Regime Change ([ICML 2026](https://icml.cc/virtual/2026/71469); [arXiv 2604.16988](https://arxiv.org/abs/2604.16988)) **priority to read**
  - Improving S&P 500 Volatility Forecasting through Regime-Switching Methods ([arXiv 2510.03236](https://arxiv.org/abs/2510.03236))
  - Dynamic Windowing in Transformers via Regime Incorporation for Financial Time Series ([arXiv 2609.05460](https://arxiv.org/pdf/2609.05460))
  - Identifying Patterns in Financial Markets: Extending the Statistical Jump Model for Regime Identification ([SSRN 4556048](https://papers.ssrn.com/abstract=4556048))
  - Dynamic Factor Allocation Leveraging Regime-Switching Signals ([arXiv 2410.14841](https://arxiv.org/pdf/2410.14841))
- Econometric volatility models:
  - The "Rough" HAR Model ([arXiv 2609.21587](https://arxiv.org/pdf/2609.21587))
  - Financial Volatility and Risk Forecasting Incorporating a Larger Number of Realized Measures ([arXiv 2411.17136](https://arxiv.org/pdf/2411.17136))
  - Introducing NBEATSx to realized volatility forecasting ([ESWA 2023, DOI](https://doi.org/10.1016/j.eswa.2023.122802))
  - Machine-learning stock market volatility: Predictability, drivers, and economic value ([IRFA 2024, DOI](https://doi.org/10.1016/j.irfa.2024.103286))
- Probabilistic, heavy tails and options:
  - Neural Lévy SDE for State-Dependent Risk and Density Forecasting ([arXiv 2509.01041](https://arxiv.org/html/2509.01041v1))
  - DeepLévy: Learning Heavy-Tailed Uncertainty in Highly Volatile Time Series ([arXiv 2605.10364](https://arxiv.org/pdf/2605.10364))
  - Arbitrage-Aware Probabilistic Multi-Step Forecasting of Implied Volatility Surfaces … Latent Diffusion ([arXiv 2608.22478](https://arxiv.org/pdf/2608.22478))
- High-frequency and text:
  - LOB-Based Deep Learning Models for Stock Price Trend Prediction: A Benchmark Study ([arXiv 2308.01915](https://arxiv.org/abs/2308.01915v2); Springer DOI [10.1007/s10462-024-10715-4](https://link.springer.com/article/10.1007/s10462-024-10715-4))
  - Same Company, Same Signal: The Role of Identity in Earnings Call Transcripts ([Findings ACL 2025](https://aclanthology.org/2025.findings-acl.946)) **priority to read**: likely about identity shortcuts in text-based volatility prediction, not verified
- Leakage and decision-focused learning:
  - DatedGPT: Preventing Lookahead Bias in LLMs with Time-Aware Pretraining ([arXiv 2603.11838](https://arxiv.org/pdf/2603.11838))
  - Smart Predict-then-Optimize Paradigm for Portfolio Optimization in Real Markets ([arXiv 2601.04062](https://arxiv.org/html/2601.04062v3))

Count: 22 papers in the main table (19 read in full or abstract, 3 surveys and journal papers at title level), plus 25 more confirmed at title level. Total: 47 distinct papers.

## Open problems stated by authors

- "Contamination of the test series remains possible." ... "We carry contamination into the conclusion as a limitation." ([Brini, 2607.05291](https://arxiv.org/abs/2607.05291))
- "the weights date is an upper bound, so the earlier period can include data a model never saw" and "the period after the weights date is short for the latest releases, 83 trading days for TimesFM 2.5". This means clean post-cutoff test windows are too short. ([Brini, 2607.05291](https://arxiv.org/abs/2607.05291))
- "the results may not hold for other assets, frequencies or regimes". Also: "Part of Blind may predate the training data of some 2025 models; the hold-out does not, but it is short (39 days)." ([Upadhyay, 2611.12141](https://arxiv.org/abs/2611.12141))
- "Evaluation statistics can be predictable or inflated by construction". The paper recommends "never reporting within-period rank metrics across a single asset's origins without that null". ([Upadhyay, 2611.12141](https://arxiv.org/abs/2611.12141))
- "The benchmark, not the model, must guarantee separation." For future work it proposes "constantly newly sourced test data, synthetic test data, or fast-paced competitions". ([Meyer et al., 2510.13654](https://arxiv.org/abs/2510.13654))
- "Fourth, the paper evaluates forecast error rather than investment utility." Also: "A future large-universe benchmark should report adjusted p-values or family-level rank tests." ([Noguer i Alonso & Franklin, 2606.27100](https://arxiv.org/abs/2606.27100))
- "transaction costs have not been considered in this analysis". Also "we were unable to extensively tune hyperparameters to find the best configuration for every model" and "Future work will explore integrating large foundation models and agent-based systems". ([FinTSBridge, 2503.06928](https://arxiv.org/abs/2503.06928))
- "FinStressTS is a diagnostic benchmark rather than a full market simulator". Also "alternative DGPs (e.g., stochastic volatility) and parameter configurations may induce different learning dynamics". The authors also say, paraphrased, that the benchmark does not yet cover multi-step forecasting, online adaptation, or decision-aware evaluation. ([FinStressTS, KDD 2026](https://arxiv.org/abs/2606.03184))
- "Neglect of critical market structure factors, resulting in inflated performance metrics that lack practical applicability." Also: "The absence of unified assessment protocols undermines the validity of cross-study performance comparisons." ([FinTSB, 2502.18834](https://arxiv.org/abs/2502.18834))
- "We observe a latency of approximately half a month in detecting both the onset and conclusion of the market crash." The paper also warns about "the noted discrepancy between in-sample fitting and online inference". ([Shu, Yu, Mulvey, 2402.05272](https://arxiv.org/abs/2402.05272))
- The results "caution against uncritical AI adoption in finance". TSFMs "do not consistently beat strong benchmarks" (abstract, paraphrased by the fetch). ([Rahimikia et al., 2511.18578](https://arxiv.org/abs/2511.18578))
- "we do not claim global finite-sample validity for the full time series". Conformal guarantees under serial dependence remain open. ([TCP, 2507.05470](https://arxiv.org/abs/2507.05470))
- On the regime map used for calibration: it is "a fixed, observable feature transform", "not a latent regime label assumed known". Learning the regime map is left open. ([Schmitt, 2602.03903](https://arxiv.org/abs/2602.03903))

## Methodological weaknesses observed

1. **Pretraining contamination and look-ahead bias in TSFM evaluations.**
   - Most zero-shot TSFM studies test on periods that overlap the models' pretraining corpora. Brini and Upadhyay both flag this.
   - Chen et al. ([2609.20554](https://arxiv.org/abs/2609.20554)) show the bias is real and can change the sign of economic value (CER).
   - Meyer et al. ([2510.13654](https://arxiv.org/abs/2510.13654)) show indirect leakage through correlated assets that overlap in time. For example, pretraining on DAX/FTSE up to 2020 leaks information about the S&P 500 COVID crash. The usual fix of dropping the target series is therefore not enough.
2. **Inflated or invalid metrics.**
   - Price-level correlation above 0.9996 while a no-change forecast still wins. Within-day RankIC of about +0.35 for a trivial rule, about 95% of which a sign-randomised null reproduces ([2611.12141](https://arxiv.org/abs/2611.12141)).
   - FinTSBridge: a naive model gets low MSE and MAE but no correlation, so error metrics alone mislead ([2503.06928](https://arxiv.org/abs/2503.06928)).
   - Kronos headlines its results as RankIC gains ([AAAI-26](https://ojs.aaai.org/index.php/AAAI/article/view/39730)). Upadhyay finds that Kronos's daily rank signal replicates but "fails the trading test".
3. **Ignored or simplistic costs and market frictions.**
   - FinTSBridge has no transaction costs.
   - FinTSB uses a flat 0.1% fee. Its introduction calls for limit-up and short-sale rules, but the fetched body does not model them.
   - Brini's economic gain for TTM is "a few basis points a year … before trading costs".
4. **Selection and survivorship bias.**
   - Noguer i Alonso & Franklin evaluate on 5 mega-cap survivors (GOOG, AAPL, AMZN, JPM, META) chosen in 2026 using Yahoo Finance adjusted closes ([2606.27100](https://arxiv.org/abs/2606.27100)).
   - FinTSB anonymises ("tokenizes") stocks. This prevents external checks for survivorship or delisting ([2502.18834](https://arxiv.org/abs/2502.18834)).
   - Any study that uses current index constituents (for example "S&P 100 constituents" in [2410.11773](https://arxiv.org/abs/2410.11773)) should be checked for point-in-time membership. This was not verified here.
5. **Missing or weak classical baselines.**
   - FinStressTS cites evidence of a "stereotype bias against traditional statistical methods" in TS benchmarks. It finds AR, HAR and DLinear beat Transformers ([2606.03184](https://arxiv.org/abs/2606.03184)).
   - In RV forecasting, Log-HAR is the bar most TSFMs fail to clear ([2607.05291](https://arxiv.org/abs/2607.05291)).
   - Upadhyay: a model beats HAR at 5 minutes but not the causal EWMA already contained in its input.
   - Several FM papers (Kronos, FinCast) compare mainly against other deep or TS models. Whether HAR, EWMA and GARCH baselines were included was not verified.
6. **Short or non-representative test windows; multiple testing.**
   - FinTSB datasets are 250 trading days with a 7:1:2 split, so test segments are about 50 days.
   - The clean hold-out in Upadhyay is 39 days.
   - Noguer i Alonso report a single significant p = 0.0421 among many comparisons and themselves call for adjusted p-values.
   - Model Confidence Set and SPA testing is standard in econometrics (Brini, Upadhyay) but rare in ML-venue papers.
7. **Non-stationarity handled offline only.**
   - Regime models are tuned in-sample but deployed online, with about half a month of detection latency ([2402.05272](https://arxiv.org/abs/2402.05272)).
   - TimesFM for RV needed incremental fine-tuning to be competitive ([2505.11163](https://arxiv.org/abs/2505.11163)).
   - Yet most TSFM-in-finance studies evaluate a single frozen model.
8. **Point forecasts evaluated where risk needs distributions.**
   - Most return and RV TSFM studies report MAE, MSE or QLIKE on point forecasts.
   - Only a few test quantile calibration, for example the VaR backtests in [2410.11773](https://arxiv.org/abs/2410.11773).
   - FinStressTS shows neural models need 2–3× more data for comparable calibration.

## Underused transfers

| Method (standard elsewhere in ML) | Status in financial TS forecasting | Why it fits |
|---|---|---|
| **Conformal prediction for time series** (ACI, DtACI, weighted conformal) wrapped around **TSFM quantile heads** | Conformal VaR exists on GBM and quantile-regression forecasters ([2602.03903](https://arxiv.org/abs/2602.03903), [2507.05470](https://arxiv.org/abs/2507.05470)). Not found applied to Chronos, TimesFM or Kronos quantiles. | TSFMs already output quantiles, but zero-shot VaR is poorly calibrated ([2410.11773](https://arxiv.org/abs/2410.11773)). A conformal layer is cheap, model-agnostic, and maps directly to Basel backtests. |
| **Test-time adaptation / test-time learning** ([AAAI, 2501.04970](https://ojs.aaai.org/index.php/AAAI/article/view/33965); [2409.14012](https://arxiv.org/pdf/2409.14012)) | Finance work uses full incremental fine-tuning ([2505.11163](https://arxiv.org/abs/2505.11163)) or meta-learning (DoubleAdapt). TTA on TSFMs for vol or returns was not found. | Volatility regimes shift. TTA adapts with few parameters and no labels beyond the realised series, which suits one GPU. |
| **Parameter-efficient fine-tuning (LoRA, adapters)** and post-training of TSFMs ([survey 2607.20002](https://arxiv.org/pdf/2607.20002)) | Finance studies compare zero-shot, full fine-tuning and pretraining from scratch ([2511.18578](https://arxiv.org/abs/2511.18578)). PEFT with finance-specific losses (QLIKE, pinball at the 1% tail) is rare. | Fits consumer-GPU limits. Loss-aware PEFT is a clean ablation axis. |
| **Retrieval-augmented forecasting** ([TimeRAF 2412.20810](https://arxiv.org/pdf/2412.20810)) | Not seen for retrieving historical analogue regimes (for example past crashes) into a TSFM context window. | Regime change is the core failure mode. Retrieving past episodes with similar volatility state is a natural, interpretable in-context prior. In-context learning under regime change is now an ICML topic ([2604.16988](https://arxiv.org/abs/2604.16988)). |
| **Living / continuously refreshed benchmarks and preregistration** (fev-bench, GIFT-Eval; the competitions recommended in [2510.13654](https://arxiv.org/abs/2510.13654)) | Upadhyay ([2611.12141](https://arxiv.org/abs/2611.12141)) is a lone example of preregistration. No living finance TSFM leaderboard with model-specific cutoffs was found. | Finance produces fresh data daily, so post-cutoff evaluation is cheap. This addresses contamination directly. |
| **Time-aware ("dated") pretraining** (DatedGPT for LLMs, [2603.11838](https://arxiv.org/pdf/2603.11838)) | Annual TSFM vintages exist (Rahimikia et al., used in [2609.20554](https://arxiv.org/abs/2609.20554)). Systematic use for point-in-time backtests is rare. | Gives look-ahead-free backtests by construction, which makes evaluation honest. |
| **Synthetic, known-DGP diagnostics** (FinStressTS, [2606.03184](https://arxiv.org/abs/2606.03184)) applied to **pretrained** models | FinStressTS evaluated no pretrained TSFMs. | Synthetic series cannot appear in pretraining corpora, so they give a contamination-free test of what TSFMs have actually learnt (GARCH clustering, HAR persistence, jumps, regime switches). |
| **Forecast combination, MCS and SPA testing** (standard in econometrics) | Rare at KDD, CIKM and NeurIPS. Brini shows a TTM + Log-HAR average is the most robust choice. | Cheap, strong, statistically principled. Reviewers at ML venues reward rigorous significance testing. |
| **Decision-focused / predict-then-optimise learning** ([2601.04062](https://arxiv.org/html/2601.04062v3)) | Used for return-to-portfolio problems. Not seen for volatility forecasts feeding vol-targeting or VaR capital. | Vol-targeting and risk budgeting give a direct decision loss, so it aligns forecasts with economic value. |

## Data and benchmark landscape

| Dataset / benchmark | Content | Access / licence | Notes |
|---|---|---|---|
| **VOLARE** ([2602.19732](https://arxiv.org/abs/2602.19732)) | Realized measures (RV, BPV, RK, semivariances, quarticity, realized covariance) for US stocks (from 2015), 5 FX pairs (from 2009), futures (from 2009). Daily parquet files. | Bulk download plus web UI at volare.unime.it. The paper is CC BY 4.0. **Data licence not stated.** Built from Kibot raw data. | Best free RV source found. Used by Brini (50 assets). Known issues: odd lots excluded, FX timestamps are receipt times. |
| **FinTSB** ([2502.18834](https://arxiv.org/abs/2502.18834)) | 20 datasets × 300 anonymised stocks × 250 days in 4 movement regimes. Transfer test on CSI 300 (2024). | Code at github.com/TongjiFinLab/FinTSBenchmark. Licence not stated. | Anonymisation blocks survivorship checks and joining text or fundamentals. Short windows. |
| **FinTSBridge** ([2503.06928](https://arxiv.org/abs/2503.06928)) | GSMI (20 global indices, daily, about 2000–2024), OPTION (CSI 300 ETF options, minute, April–December 2024), BTCF (BTC spot and futures, hourly, 2020–2024). | Preprint. Release and licence not verified. | No transaction costs. |
| **FinStressTS** ([2606.03184](https://arxiv.org/abs/2606.03184), KDD 2026) | 30 synthetic environments (GARCH, HAR, heavy tails, regime switching, Hawkes, zero-inflated). N=50, T=2000. | Synthetic. Code availability not verified. | Contamination-free by design. Not yet run on TSFMs. One-step-ahead only. |
| **LOB benchmark** ([2308.01915](https://arxiv.org/abs/2308.01915v2)) | Deep LOB models for stock price trend prediction. | Datasets used not verified in this pass. | High-frequency microstructure forecasting. |
| **Kenneth French library, Goyal–Welch equity premium, FRED** (as used in [2609.20554](https://arxiv.org/abs/2609.20554)) | Monthly and daily factor and portfolio returns, macro predictors. | Free. | Survivorship-free portfolio-level data. Good for an honest low-frequency TSFM evaluation. |
| **Yahoo Finance daily prices** (as used in [2606.27100](https://arxiv.org/abs/2606.27100)) | Adjusted closes. | Free, but the terms of use are restrictive. | Survivorship-biased unless delisted tickers are handled. |
| **Databento CME futures, 1-minute** (as used in [2611.12141](https://arxiv.org/abs/2611.12141)) | Intraday OHLCV. | Paid. | Shows the cost barrier for intraday replication. |
| **General TSFM benchmarks**: GIFT-Eval ([2410.10393](https://arxiv.org/pdf/2410.10393)), fev-bench ([2509.26468](https://arxiv.org/html/2509.26468)) | Multi-domain. | Hugging Face (GIFT-Eval). | How much finance they contain was not verified. Likely little, and they are not cutoff-aware for finance. |
| **Kronos pretraining corpus** (12B K-line records, 45 exchanges) | — | Release not verified. | If unreleased, finance-native pretraining cannot be reproduced. |

**What's missing**
1. A free, **point-in-time, survivorship-free** equity panel. CRSP via WRDS is the standard but is not confirmed for this researcher. Free proxies are portfolio-level (French) or survivor-biased (Yahoo).
2. A **cutoff-aware, continuously refreshed** financial test stream that records each TSFM's training cutoff.
3. A **standard cost and friction model** (spread-based or square-root impact, short-sale constraints) shared across FinTS benchmarks.
4. **Free intraday data** with trade conditions. VOLARE helps for RV, but there is no free open LOB or quote data beyond small legacy sets.
5. A benchmark evaluating **distributional, tail forecasts** (VaR/ES backtests, CRPS) of TSFMs on real financial data.

## Gaps

### G-TS-1: A cutoff-aware, leakage-controlled benchmark for TSFMs on financial series
**Gap.** No public benchmark evaluates TSFMs on financial returns and volatility with test windows that are strictly after each model's training cutoff and that control indirect cross-asset leakage. Papers report contamination as an unresolved limitation instead.

**Evidence.**
- Brini: "Contamination of the test series remains possible", with clean post-cutoff windows as short as 83 days ([2607.05291](https://arxiv.org/abs/2607.05291)).
- Upadhyay: the hold-out is "short (39 days)" ([2611.12141](https://arxiv.org/abs/2611.12141)).
- Meyer et al.: "The benchmark, not the model, must guarantee separation", demonstrated on stock indices ([2510.13654](https://arxiv.org/abs/2510.13654)).
- Chen et al.: look-ahead bias changes measured CER ([2609.20554](https://arxiv.org/abs/2609.20554)).

**Why A/A\*.** This fits KDD Datasets & Benchmarks, NeurIPS D&B, or a CIKM resource paper. It is timely (2025–26 TSFM releases) and tackles a validity problem the community has named but not fixed. It complements FinStressTS (KDD'26, synthetic) with real data.

**Feasibility.** High.
- Inference only, on small or medium TSFMs (TTM, Chronos-Bolt-small, TimesFM, Moirai-small, Kronos-small) on one GPU.
- Data: VOLARE, French portfolios, FRED, and crypto exchange APIs, all free.
- Main work is engineering plus careful protocol design: per-model cutoff registry, cross-asset embargo, rolling refresh.

### G-TS-2: Making TSFMs reliably beat Log-HAR for realized volatility with cheap, loss-aware adaptation
**Gap.** Zero-shot TSFMs fail to beat Log-HAR as a class, and only TTM wins narrowly. Full incremental fine-tuning of TimesFM does win. Nobody has systematically studied *cheap* adaptation on a large public RV panel with MCS and net-of-cost economic evaluation. Options include HAR-residual learning, PEFT/LoRA with a QLIKE loss, test-time adaptation, realized-measure covariates (BPV, semivariance, RQ), and TSFM–HAR combination.

**Evidence.**
- Brini: only TTM beats Log-HAR, and the TTM + Log-HAR average enters the MCS for 98–100% of assets ([2607.05291](https://arxiv.org/abs/2607.05291)).
- Goel et al.: incremental fine-tuning is "essential" ([2505.11163](https://arxiv.org/abs/2505.11163)).
- Rahimikia et al.: configuration effects are mixed ([2511.18578](https://arxiv.org/abs/2511.18578)).
- TTA and PEFT are standard elsewhere ([AAAI 2501.04970](https://ojs.aaai.org/index.php/AAAI/article/view/33965), [2607.20002](https://arxiv.org/pdf/2607.20002)).

**Why A/A\*.** There is a clean empirical question and a simple, transferable method. Strong econometric baselines and statistical testing, which ML venues rarely see, would make it a stand-out ICAIF, CIKM or ECML-PKDD applied paper. A principled hybrid (for example a HAR-structured adapter) could reach KDD.

**Feasibility.** High. VOLARE gives 50+ assets of daily RV. Model sizes run from under 1M (TTM) to about 200M parameters. LoRA fits a consumer GPU. The undergrad's RL/VAE background is enough, and a CFA L1 and risk internship help with the economic evaluation (vol targeting, VaR).

### G-TS-3: Cross-asset in-context forecasting of volatility spillovers and realized covariance with multivariate TSFMs
**Gap.** Volatility TSFM studies forecast each asset univariately. Meanwhile, the ML-for-RV literature shows that cross-asset commonality and spillovers matter (GNNs, intraday commonality). Multivariate, covariate-aware TSFMs (Chronos-2) have not been tested against GNN-HAR or pooled-HAR on realized volatility or covariance.

**Evidence.**
- Brini evaluates TSFMs zero-shot, one asset at a time ([2607.05291](https://arxiv.org/abs/2607.05291)).
- Spillovers via GNNs ([IJF 2024](https://doi.org/10.1016/j.ijforecast.2024.09.002)) and intraday commonality ([JFEC 2023](https://doi.org/10.1093/jjfinec/nbad005)) are documented in journals.
- Chronos-2 adds multivariate and covariate support ([2510.15821](https://arxiv.org/abs/2510.15821v1)).
- Finance applications of multivariate TSFMs exist only as preprints ([2507.07296](https://arxiv.org/abs/2507.07296v1), [2605.21504](https://arxiv.org/pdf/2605.21504), [title-level]).
- VOLARE provides realized covariances ([2602.19732](https://arxiv.org/abs/2602.19732)).

**Why A/A\*.** It connects a hot ML topic (in-context, multivariate FMs) to an established finance phenomenon. A natural design is a "which-assets-to-put-in-context" retrieval or selection problem, which is ML-novel and suits KDD, CIKM or ICDM.

**Feasibility.** Medium-high. The data are free (VOLARE covariances). Chronos-2 inference fits one GPU. The covariance-matrix positive-definiteness constraint adds some maths, but this is manageable (Cholesky or log-matrix parameterisation).

### G-TS-4: Calibrated tail-risk forecasts from TSFMs via regime-weighted conformal calibration
**Gap.** TSFMs produce quantile forecasts, but zero-shot VaR is poorly calibrated, and conformal VaR methods have been tested only on GBM and quantile-regression base forecasters. Nobody has evaluated conformalised TSFM quantiles (VaR and Expected Shortfall) with Basel backtests across regimes.

**Evidence.**
- Goel et al.: zero-shot TimesFM "not optimal" for VaR, and fine-tuning is needed ([2410.11773](https://arxiv.org/abs/2410.11773)).
- Schmitt's RWC wraps "any conditional quantile forecaster", but its regime map is a fixed hand-designed transform ([2602.03903](https://arxiv.org/abs/2602.03903)).
- TCP: "we do not claim global finite-sample validity for the full time series" ([2507.05470](https://arxiv.org/abs/2507.05470)).
- FinStressTS: neural models need 2–3× more data for calibration ([2606.03184](https://arxiv.org/abs/2606.03184)).

**Why A/A\*.** Uncertainty quantification under non-stationarity is a core ML topic (NeurIPS, ICML, ECML-PKDD). Directions include learning the regime-weighting kernel from TSFM embeddings, and coverage guarantees under β-mixing. The regulatory backtests give finance credibility.

**Feasibility.** High. Daily returns are free (French portfolios, index data). Conformal layers cost almost nothing to compute. The theory part can be scoped down to an empirical paper if needed.

### G-TS-5: How TSFMs behave at regime breaks: detection latency, forecast degradation, regime-aware context selection
**Gap.** There is no systematic study of how TSFM forecasts and uncertainty degrade around financial regime changes, or of whether context-window selection or retrieval of analogue regimes reduces this compared with statistical jump models or HMMs evaluated online.

**Evidence.**
- Statistical jump models show about half a month of detection latency and a "discrepancy between in-sample fitting and online inference" ([2402.05272](https://arxiv.org/abs/2402.05272)).
- In-context learning under regime change is an ICML 2026 topic ([2604.16988](https://arxiv.org/abs/2604.16988), [title-level]).
- FinStressTS finds regime switching is the one mechanism where neural learning curves keep improving ([2606.03184](https://arxiv.org/abs/2606.03184)).
- Retrieval-augmented TSFMs exist (TimeRAF, [2412.20810](https://arxiv.org/pdf/2412.20810)) but have not been applied to regimes.
- Upadhyay: results "may not hold for other … regimes".

**Why A/A\*.** It combines a diagnostic (event-study around labelled breaks, including synthetic ones from FinStressTS-style DGPs where the break time is known) with a method (regime-retrieval context or adaptive context length). That is a two-part contribution that suits KDD, CIKM or ICDM.

**Feasibility.** Medium-high.
- Synthetic breaks give ground truth.
- Real events are public: 2008, 2020, the 2022 rate shock, the 2024–25 vol spikes.
- Jump-model baselines are simple to implement.

### G-TS-6: Testing pretrained TSFMs (zero-shot and adapted) on contamination-free synthetic financial DGPs
**Gap.** FinStressTS (KDD'26) built a known-DGP diagnostic benchmark but evaluated no pretrained TSFMs. Its authors name online adaptation, multi-step forecasting and decision-aware evaluation as missing. Running Chronos, TimesFM, Moirai, TTM and Kronos on it would show which stylised facts (vol clustering, HAR persistence, jumps, regime switching) these models have actually internalised. Synthetic series cannot be in their pretraining data.

**Evidence.**
- The FinStressTS model list contains only non-pretrained models, and it says it is "a diagnostic benchmark rather than a full market simulator" ([2606.03184](https://arxiv.org/abs/2606.03184)).
- Meyer et al. recommend "synthetic test data" to beat leakage ([2510.13654](https://arxiv.org/abs/2510.13654)).
- Kronos claims improved volatility MAE ([AAAI-26](https://ojs.aaai.org/index.php/AAAI/article/view/39730)), but this has not been tested on controlled DGPs.

**Why A/A\*.** It is a clean and fast extension of a KDD'26 benchmark, giving a mechanistic understanding of FMs, and adding stochastic-volatility and rough-vol DGPs addresses their stated limitation. It suits KDD, CIKM or ICAIF, or a NeurIPS D&B / workshop-to-main track.

**Feasibility.** Very high. Everything is synthetic, inference fits one GPU, and the code builds on a published benchmark. Note: the FinStressTS authors are at NUS and NTU, which may make them reachable local contacts. This is inferred from the affiliations on the fetched page.

### G-TS-7: A null-calibrated, cost-aware evaluation protocol for financial forecasting claims (metric audit and re-evaluation)
**Gap.** Common FinTS metrics can be inflated by construction or by trivial baselines, and benchmark suites omit or simplify costs. No standard protocol yet exists, with null-calibrated rank metrics, SPA/MCS, adjusted p-values and a common cost model, that re-evaluates published TSFM and finance-FM claims.

**Evidence.**
- RankIC of about +0.35 is about 95% reproduced by a sign-randomised null, and price-level correlation above 0.9996 still loses to no-change ([2611.12141](https://arxiv.org/abs/2611.12141)).
- A naive model has low error and no correlation ([2503.06928](https://arxiv.org/abs/2503.06928)).
- FinTSBridge omits costs, and FinTSB uses a 0.1% flat fee ([2502.18834](https://arxiv.org/abs/2502.18834)).
- There are calls for "adjusted p-values or family-level rank tests" ([2606.27100](https://arxiv.org/abs/2606.27100)).
- FinTSB: "absence of unified assessment protocols".
- Kronos headlines RankIC gains, and an independent test finds its rank signal "fails the trading test".

**Why A/A\*.** Rigorous "rethinking evaluation" papers do well at KDD, NeurIPS D&B and ICAIF. A re-evaluation of high-profile claims under a corrected protocol is high-impact if done carefully and respectfully.

**Feasibility.** High. The work is mostly re-running public checkpoints and statistics. Risk: results may be "everything is null". Frame the contribution as the protocol plus the diagnostic toolkit, not as a negative result alone.

---
*Notes for the lead:*
- *Before Phase 2, read the abstracts of "Same Company, Same Signal" (Findings ACL 2025) and "In-Context Learning Under Regime Change" (ICML 2026). Both could sharpen G-TS-5 and a text-volatility sub-gap.*
- *Also confirm whether Kronos and FinCast include HAR, EWMA or GARCH baselines.*
- *Check whether FinStressTS code and FinTSB data are public, and under which licences.*

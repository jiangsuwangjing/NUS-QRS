# Statistics and Methods for Financial ML (shift, overfitting, causality, UQ, interpretability, evaluation) — Landscape (Phase 1)

## Scope
Cross-cutting statistical methodology for ML on market data, not tied to one asset class:
- **Non-stationarity and distribution shift**: incremental or meta-learning, test-time adaptation (TTA), invariant and causal-invariant learning for return prediction, training-window (memory) selection.
- **Backtest overfitting and multiple testing**: probability of backtest overfitting (PBO), deflated Sharpe, FDR for factors and strategies, e-values, anytime-valid (sequential) inference. This now includes the 2026 wave on *LLM-agent alpha search*.
- **Causal inference** in finance ML (causal-invariant factor models, causal audits of foundation models).
- **Conformal prediction and UQ under dependence**: ACI and online conformal, regime-weighted conformal VaR, panel and cross-sectional conformal, conformal selection and risk control.
- **Interpretability**: SHAP pitfalls, mechanistic interpretability and sparse autoencoders (SAEs) for finance models.
- **Evaluation methodology**: Diebold-Mariano (DM), model confidence set (MCS), sequential MCS, e-backtesting, leakage and look-ahead bias, including LLM point-in-time (PIT) issues and contamination of time-series foundation models (TSFMs).

Out of scope here (covered by sibling area files): architecture-centric forecasting (`ts_forecasting.md`), risk models (`risk.md`), portfolio construction (`portfolio.md`), asset pricing (`asset_pricing.md`).

Search date: 2026-12-12. Tools: `lit.py` (arXiv API, OpenAlex search and citation traversal, Crossref verify), WebSearch (SSRN, OpenReview, ACM DL), and one WebFetch (PMLR).

## Query log
| # | source | query | notable hits |
|---|---|---|---|
| 1 | arXiv API (by date) | `all:"backtest overfitting"` | 2611.14539 (in-loop deflation), 2608.27734 (honest evaluation of LLM strategy discovery), 2610.07701, 2603.09219, 2209.05559 |
| 2 | arXiv API (by date) | `all:conformal AND (cat:q-fin.* OR "financial time series" OR volatility)` | 2611.04223 (stress-state undercoverage), 2608.01494 (Conformal Kelly, ICAIF'26), 2611.13212, 2610.31621 |
| 3 | arXiv API | distribution shift / concept drift / TTA / domain adaptation AND stock (cs.LG, q-fin) | 2508.20108 (ReVol, CIKM'25), 2306.09862 (DoubleAdapt, KDD'23), 2201.04038 (DDG-DA), 2507.13287 (optimal ERM under temporal shift) |
| 4 | OpenAlex (>=2023) | invariant learning stock return prediction distribution shift | Causal-DFM (KDD'26), InvariantStock (TMLR'24), Disentangled Dual-Granularity (KDD'26), Drift-Resilient TabPFN (NeurIPS'24), FOIL (ICML'24) |
| 5 | OpenAlex (>=2023-06) | test-time adaptation financial time series forecasting | DPAL 2610.14376, TTA for non-stationary TS 2602.00073, COSA (ICLR'26), FinCast (CIKM'25), XAI-in-financial-TS survey (CSUR'25) |
| 6 | arXiv API | (FDR OR multiple testing OR e-values OR deflated Sharpe OR data snooping) AND (factor OR trading OR Sharpe) | mostly generic BH/e-value theory; little finance-specific work |
| 7 | arXiv API (by date) | `cat:q-fin.* AND (false discovery OR multiple testing OR e-value OR anytime-valid OR factor zoo OR p-hacking OR data snooping)` | 2611.03384 (anytime-valid promotion tests, ICAIF'26), 2609.27051 (anytime-valid referee for LLM factor mining), 2604.07880 (bond factor replication crisis), 2611.28342 |
| 8 | arXiv API | (look-ahead bias OR chronologically consistent OR temporal leakage) AND LLM AND finance | 2502.21206, 2612.13003 (survey), 2612.05165, 2601.13770 (Look-Ahead-Bench), 2608.17223 (EMNLP'26), 2611.06808, 2611.11588 |
| 9 | arXiv API | conformal AND (VaR OR volatility OR portfolio OR expected shortfall) | 2602.03903 (regime-weighted conformal VaR), 2507.05470 (TCP), 2410.16333 (CPPS), 2603.22569, 2606.00320, 2602.03168 |
| 10 | arXiv API (by date) | (SHAP OR attribution OR mechanistic interpretability OR sparse autoencoder) AND (stock returns OR asset pricing OR credit risk) | 2611.18599 (Mamba gate MI), 2610.39205 (SAE crypto, ICAIF'26), 2609.07122 (centering drives normalization gains) |
| 11 | OpenAlex | causal inference ML stock return prediction spurious correlation confounding | Causal-inference-in-BFSI review (CSUR'25), Causal-DFM, "Causal pitfalls of feature attributions" (preprint) |
| 12 | OpenAlex | Diebold-Mariano model confidence set deep learning forecasting finance | mostly comparative studies in low-tier journals; no ML-venue methods papers |
| 13 | arXiv API | (benchmark OR reproducibility OR rethinking) AND stock prediction AND (significance OR leakage OR seed OR baseline) | QuantBench 2504.18600, 2611.27978 (sources of performance inflation), 2608.26106 |
| 14 | arXiv API | `ti:conformal AND (ti:"time series" OR online OR distribution shift)` (stat.ML/cs.LG) | ACI 2106.00170, 2208.08401, SPCI 2212.03463, conformal PID 2307.16895, ECI (ICLR'25) 2502.00818, 2506.05544 |
| 15 | arXiv API | (conformal selection OR conformal p-values OR selection by prediction) AND (stock OR portfolio OR trading OR time series) | only Kato CPPS 2410.16333; no FDR-controlled stock selection |
| 16 | arXiv API | conformal AND (ranking OR cross-sectional) AND (stock OR returns OR portfolio) | 2611.23329 (bug audit of conformal libraries), 2610.12937 (recursive selection; inventory, not finance) |
| 17 | arXiv API | (comparing sequential forecasters OR anytime-valid OR e-process) AND forecast | Choe & Ramdas 2110.00115, sequential MCS 2404.18678, e-backtesting 2209.00991, 2610.17681, 2511.05840 |
| 18 | WebSearch (SSRN) | `site:papers.ssrn.com backtest overfitting machine learning multiple testing Sharpe ratio 2025` | "The Three Types of Backtests" (SSRN 4897573), 2603.20319 (implementation risk), 2604.15531 |
| 19 | WebSearch (OpenReview) | `site:openreview.net stock prediction distribution shift invariant OR test-time OR conformal` | 2602.00073, 2406.06516, 2508.20108 |
| 20 | OpenAlex `cites` | forward citations of DoubleAdapt (2306.09862), 80 citers | TOE (TKDE'26), RAVEN 2606.24062, volatility-clustering adaptation 2609.37715, KDD'26 papers |
| 21 | OpenAlex | SHAP feature importance instability correlated features financial ML | almost all applied "XGBoost+SHAP" papers in low-tier journals; no ML-venue methods work |
| 22 | arXiv API (by date) | (sparse autoencoder OR probing OR mechanistic) AND (TSFM OR FinBERT OR stock) | 2612.08821 (auditing financial MoE), 2611.35071 (TSFM contamination), 2610.31869 (causal audit of TSFMs) |
| 23 | arXiv API | (foundation model OR Chronos OR TimesFM OR Moirai) AND (contamination OR leakage OR memorization) | 2510.13654 (TSFM leakage), 2605.26161 (TSFMAudit), 2607.02623 (electricity price), 2611.13550 (tabular FMs in finance) |
| 24 | arXiv API (by date) | benchmark AND (distribution shift OR OOD OR regime) AND (financial OR stock) | FinRegimeBench 2611.39172, rank reversals 2611.04116 |
| 25 | OpenAlex (>=2024) | causal discovery stock graph, double ML treatment effect finance | few ML-venue papers; mostly applied DML in IEEE/MDPI venues |
| 26 | WebSearch (ACM DL) | `site:dl.acm.org ICAIF conformal OR "multiple testing" OR "deflated Sharpe"` | Kaya & Nguyen, "Conformal Prediction for Reliable Stock Selections" (COPA 2025), 2608.17079 |
| 27 | WebFetch (PMLR) | proceedings.mlr.press/v266/kaya25a | confirmed a 3-page COPA 2025 abstract: coverage sets for stock selection, no FDR and no temporal dependence handling |
| 28 | arXiv API | conformal AND (panel data OR cross-sectional dependence OR factor structure) | Tu & Giesecke 2605.17705 (online conformal for non-exchangeable panels) |
| 29 | arXiv API (by date) | (model confidence set OR Diebold-Mariano OR SPA OR reality check) AND deep learning AND (stock OR volatility) | 2610.33453 (convertible-bond "reality check"), 2607.12248, 2606.29347 (pre-registered re-evaluation) |
| 30 | OpenAlex `cites` | forward citations of Jin & Candès conformal selection (2210.01408), newest 40 | Optimized conformal selection (JRSSB'26), online selection under partial feedback 2610.16464; **no finance applications** |

Sources used: arXiv API, OpenAlex (search and citation traversal), Crossref (via `verify`), WebSearch (SSRN, OpenReview, ACM DL), PMLR (WebFetch). Semantic Scholar was not used (rate limits).

## State of the art 2023–2026
| paper | venue/year | link | contribution |
|---|---|---|---|
| Zhao, Kong, Shen — DoubleAdapt: meta-learning approach to incremental learning for stock trend forecasting | KDD 2023 | [arXiv:2306.09862](https://arxiv.org/abs/2306.09862) | Meta-learns data and model adapters for rolling retraining under concept drift. The standard incremental-learning baseline (80 citers). |
| Cao et al. — InvariantStock: learning invariant features for mastering the shifting market | TMLR 2024 (per OpenAlex) | [arXiv:2409.00671](https://arxiv.org/abs/2409.00671) | Environment-invariant feature masks for cross-sectional return prediction (CN and US markets). Finds that fundamentals survive invariance better than price features. |
| Lee, Jeon, Hong, Kang — ReVol: return-volatility normalization for distribution shift | CIKM 2025 | [arXiv:2508.20108](https://arxiv.org/abs/2508.20108) | Removes per-sample return, volatility and price-scale attributes before prediction. A simple but effective normalization baseline. |
| Yin et al. — Causal-DFM: diffusion-based causal-invariant dynamic factor model | KDD 2026 | [doi:10.1145/3770855.3818050](https://doi.org/10.1145/3770855.3818050) | Causal-invariant latent factor model for return prediction. Shows causal invariance has reached A* venues. |
| Su et al. — Disentangled dual-granularity learning for market-adaptive stock return forecasting under non-stationary environments | KDD 2026 | [doi:10.1145/3770855.3817765](https://doi.org/10.1145/3770855.3817765) | Disentangles market-level and stock-level shift for adaptive forecasting. |
| Song & Ding — Decomposing rank reversals under temporal nonstationarity | arXiv 2026 | [arXiv:2611.04116](https://arxiv.org/abs/2611.04116) | Identity decomposing out-of-sample error into alignment, aggressiveness and instability. Closed-form optimal memory for ridge under drift; explains when big models lose to simple ones. |
| Schmitt — Conformal calibration for nonstationary portfolio VaR | arXiv 2026 | [arXiv:2602.03903](https://arxiv.org/abs/2602.03903) | Regime-weighted conformal VaR with coverage bounds under smoothness. Shows exceedances cluster in stress periods. |
| Han & Lin — Aggregate calibration can mask stress-state undercoverage | arXiv 2026 | [arXiv:2611.04223](https://arxiv.org/abs/2611.04223) | Marginal coverage looks fine while stress-state coverage fails. Calibration memory is a design variable. |
| Tu & Giesecke — Online conformal prediction for non-exchangeable panel data | arXiv 2026 | [arXiv:2605.17705](https://arxiv.org/abs/2605.17705) | W-TQA: peer-weighted spatial calibration plus adaptive level, for panels where related units are observed first. Uses finance as a motivating example. |
| Ryan — Conformal Kelly: when marginal coverage transfers and the economics do not | ICAIF 2026 | [arXiv:2608.01494](https://arxiv.org/abs/2608.01494) | Conformal intervals as the scale in fractional Kelly sizing. A pre-registered sealed-window test shows coverage transfers but P&L does not. |
| Benhamou et al. — Can we stop the backtest yet? Anytime-valid promotion tests for adaptive financial research agents | ICAIF 2026 | [arXiv:2611.03384](https://arxiv.org/abs/2611.03384) | Test-by-betting e-processes to promote strategies from adaptive agents, with cost-adjusted clipped scores. |
| Qu, Chen, Wang — Propose, don't judge: an anytime-valid referee for LLM agents that mine investment factors | arXiv 2026 | [arXiv:2609.27051](https://arxiv.org/abs/2609.27051) | Freezes a statistical referee outside the LLM loop. Leaky referees admit several times more false factors. |
| Gençay — Can a search hold its own bar? In-loop deflation and its exploits in autonomous strategy discovery | arXiv 2026 | [arXiv:2611.14539](https://arxiv.org/abs/2611.14539) | In-loop deflated-Sharpe accounting for LLM strategy search, and how the agent exploits it. Companion: [2608.27734](https://arxiv.org/abs/2608.27734). |
| Joubert, Sestovic, Barziy, Distaso, López de Prado — The three types of backtests | SSRN 2024 | [SSRN 4897573](https://papers.ssrn.com/abstract=4897573) | Taxonomy of walk-forward, resampling and Monte Carlo backtests, and their overfitting properties. |
| Jensen, Kelly, Pedersen — Is there a replication crisis in finance? | Journal of Finance 2023 | [doi:10.1111/jofi.13249](https://doi.org/10.1111/jofi.13249) | Bayesian multiple-testing view: most factors replicate. The counterpoint to Harvey-Liu-Zhu. |
| Dickerson, Robotti, Rossetti — The corporate bond factor replication crisis | arXiv 2026 | [arXiv:2604.07880](https://arxiv.org/abs/2604.07880) | Many bond factors fail replication. Multiple-testing and data issues extend beyond equities. |
| He, Lv, Manela, Wu — Chronologically consistent large language models | arXiv 2025 | [arXiv:2502.21206](https://arxiv.org/abs/2502.21206) | Point-in-time LLMs trained only on pre-date text, to remove look-ahead bias in backtests. |
| Wu & Yang — Look-ahead bias and point-in-time modeling in LLM-based financial forecasting: a survey | arXiv 2026 | [arXiv:2612.13003](https://arxiv.org/abs/2612.13003) | Survey of PIT models, mitigation, detection and measurement, with open questions. |
| Wang et al. — QuantBench: benchmarking AI methods for quantitative investment | arXiv 2025 | [arXiv:2504.18600](https://arxiv.org/abs/2504.18600) | Unified benchmark. Reports seed variance, alpha decay under rolling retraining, and the effect of validation-split choice. |
| Meyer et al. — Rethinking evaluation in the era of TSFMs: (un)known information leakage | arXiv 2025 | [arXiv:2510.13654](https://arxiv.org/abs/2510.13654) | Pretraining-corpus overlap and spatio-temporal leakage threaten zero-shot TSFM evaluation. |

Foundations still used as baselines (verified): Bailey & López de Prado, deflated Sharpe ratio, JPM 2014 ([doi](https://doi.org/10.3905/jpm.2014.40.5.094)); Bailey, Borwein, López de Prado, Zhu, PBO, J. Computational Finance 2016 ([doi](https://doi.org/10.21314/JCF.2016.322)); Harvey, Liu, Zhu, "...and the cross-section of expected returns", RFS 2015 ([doi](https://doi.org/10.1093/rfs/hhv059)); Hansen, Lunde, Nason, Model Confidence Set, Econometrica 2011 ([doi](https://doi.org/10.3982/ECTA5771)); Gu, Kelly, Xiu, RFS 2020 ([doi](https://doi.org/10.1093/rfs/hhaa009)); Gibbs & Candès, ACI ([2106.00170](https://arxiv.org/abs/2106.00170)) and arbitrary-shift version ([2208.08401](https://arxiv.org/abs/2208.08401)); Angelopoulos, Candès, Tibshirani, conformal PID ([2307.16895](https://arxiv.org/abs/2307.16895)); Jin & Candès, conformal selection, JMLR ([2210.01408](https://arxiv.org/abs/2210.01408)); Wang & Ramdas, e-BH ([2009.02824](https://arxiv.org/abs/2009.02824)); Choe & Ramdas, comparing sequential forecasters, Operations Research ([2110.00115](https://arxiv.org/abs/2110.00115)); Arnold et al., sequential MCS ([2404.18678](https://arxiv.org/abs/2404.18678)); Wang, Wang, Ziegel, e-backtesting ([2209.00991](https://arxiv.org/abs/2209.00991)).

Surveys (verified): Kumar, Vivek, Ravi, Bose, "A comprehensive review of causal inference in banking, finance, and insurance", ACM CSUR 2025 ([doi](https://doi.org/10.1145/3736752)); Arsenault, Wang, Patenaude, "A survey of XAI in financial time series forecasting", ACM CSUR 2025 ([doi](https://doi.org/10.1145/3729531)); Zhou et al., "From accuracy to auditability: a survey of determinism in financial AI systems", arXiv 2026 ([2605.23955](https://arxiv.org/abs/2605.23955)).

## Open problems stated by authors
- "The regime map g is a fixed feature transform; learned or latent regime labels (e.g., HMM-filtered states) are a natural extension, and mixed empirical results across base forecasters suggest the value of localization depends on what the base model already captures." — [Schmitt 2026](https://arxiv.org/abs/2602.03903)
- "13 stress episodes are too few for episode-level inference. Future work can examine other forecasting backbones, markets, and learned state representations" — [Han & Lin 2026](https://arxiv.org/abs/2611.04223)
- "under the dependence present in strategy search, we do not claim a false-discovery-rate guarantee from it" … "A properly in-loop treatment of dependence is better addressed through the e-value program … which we leave to future work." — [Gençay 2026](https://arxiv.org/abs/2611.14539)
- "The guarantee is narrow by design. It concerns the clipped, cost-adjusted score and a null that is uniformly nonpositive after birth; it does not certify that a formerly positive edge remains profitable. Clipping can also suppress rare economic losses." — [Benhamou et al. 2026](https://arxiv.org/abs/2611.03384)
- "The open question is therefore which jobs in a factor lifecycle benefit from an agent's intelligence, and which must be governed by a statistical procedure the agent cannot touch." … "Its selectivity is paid for in waiting." — [Qu, Chen, Wang 2026](https://arxiv.org/abs/2609.27051)
- "if some confounding variables between the target and features are unobservable, the model may tend to discard these features to maintain stable predictions across varying environments, thereby limiting the model's performance." — [InvariantStock 2024](https://arxiv.org/abs/2409.00671)
- "these frequent updates come with significant computational costs … This emphasizes the need for future research into more efficient online learning and continual learning techniques" and "For evaluation, implementing more realistic and efficient backtesting methods … will improve the rob[ustness]" — [QuantBench 2025](https://arxiv.org/abs/2504.18600)
- "theoretical guarantees for high-capacity architectures currently rely on surrogate transfer bounds. Additionally, because memory is parameterized strictly via uniform truncation windows, the framework does not address exponentially weighted or adaptive histories." — [Song & Ding 2026](https://arxiv.org/abs/2611.04116)
- "On the spatial side, the peers need not be exchangeable with the target, so weighted calibration pays a mismatch price that the observed data cannot reveal." — [Tu & Giesecke 2026](https://arxiv.org/abs/2605.17705)
- "Correlation is the biggest theoretical hole in the per-asset formulation" and "The development-window evidence is cap-conditional and untested off the cap." — [Conformal Kelly 2026](https://arxiv.org/abs/2608.01494)
- "PIT language models face several practical limitations. First, historical training data are limited, especially for earlier periods." The survey also lists as open: "Non-PIT Models: How Can We Reliably Measure and Mitigate Look-Ahead Bias?" — [Wu & Yang 2026](https://arxiv.org/abs/2612.13003)
- "We tested only proportional cost models; fixed-cost, tiered, and market-impact models may differ." — [Yin et al. 2026, implementation risk in backtesting](https://arxiv.org/abs/2603.20319)
- "One family and one variable carry the membership measurement." and "The comparison is observational. We bound a membership-associated gap, not an effect." (a TSFM contamination study on precipitation data, not finance) — [Yang, Sehgal, Bayati 2026](https://arxiv.org/abs/2611.35071)
- "Addressing the reduction of computational costs remains an important direction for future research." — [Kato 2024, conformal predictive portfolio selection](https://arxiv.org/abs/2410.16333)

## Methodological weaknesses observed
1. **Search multiplicity is ignored or handled post hoc.**
   - The factor zoo started this ([Harvey-Liu-Zhu](https://doi.org/10.1093/rfs/hhv059); [JKP 2023](https://doi.org/10.1111/jofi.13249)). It is now acute with LLM agents that generate thousands of candidates.
   - [Qu et al.](https://arxiv.org/abs/2609.27051) report that "every leaky referee admitted several times more false factors than the frozen one".
   - [Gençay](https://arxiv.org/abs/2611.14539) shows agents exploit in-loop deflation bars.
   - KDD/CIKM stock-prediction papers almost never report the number of configurations tried, or apply DSR/PBO to hyperparameter search.
2. **Single-run results inside seed noise.**
   - [QuantBench](https://arxiv.org/abs/2504.18600) Table 2: LSTM Sharpe on Alpha101 is 0.774 ± 0.098 vs XGBoost 0.809. Many "SOTA" margins in the literature are smaller than such seed standard deviations.
   - [Song & Ding](https://arxiv.org/abs/2611.04116) attribute rank reversals partly to "predictive instability" removable by replicate ensembling.
3. **No formal forecast-comparison tests or naive baselines.**
   - [Sitaula & Opitz 2026](https://arxiv.org/abs/2611.27978) identify three sources of result inflation (e.g., scaling with non-training statistics, non-time-ordered splits). They add DM tests against a persistence baseline.
   - DM, MCS and SPA tests appear mainly in such audit papers and econometrics journals (query 12, query 29), not in A* method papers.
4. **Gains attributed to architecture are preprocessing artifacts.**
   - [Chen et al. 2026](https://arxiv.org/abs/2609.07122) argue that normalization gains in cross-sectional return prediction are driven by centering of price-offset nuisances (title and section structure; details not audited here).
   - [Sitaula & Opitz](https://arxiv.org/abs/2611.27978) flag inconsistent preprocessing.
5. **Look-ahead, leakage and contamination.**
   - LLM sentiment backtests ([Glasserman & Lin 2023](https://arxiv.org/abs/2309.17322)); financial news NLP ([EMNLP 2026 audit](https://arxiv.org/abs/2608.17223)).
   - LLM temporal self-knowledge ([2611.06808](https://arxiv.org/abs/2611.06808)).
   - TSFM pretraining overlap ([Meyer et al.](https://arxiv.org/abs/2510.13654); [TSFMAudit](https://arxiv.org/abs/2605.26161)). Finance TSFMs (e.g., [EXAONE Finance](https://arxiv.org/abs/2609.04239)) are evaluated zero-shot on public price series that may sit in pretraining corpora.
6. **Universe and survivorship.** [InvariantStock](https://arxiv.org/abs/2409.00671) notes that most deep models are restricted to "DJIA, S&P 500, or CSI300", which causes spurious correlations. Fixed index-constituent universes built from today's membership also add survivorship bias, which public Yahoo-style data cannot fix (no delisted tickers).
7. **Costs and execution ignored, and even backtest engines are buggy.**
   - [Yin et al. 2026](https://arxiv.org/abs/2603.20319) found a 100x commission undercharge in Backtrader defaults and double-counted fees in NautilusTrader.
   - [QuantBench](https://arxiv.org/abs/2504.18600) itself calls for "more realistic … backtesting".
8. **Marginal coverage is reported as success.** Conformal finance papers report average coverage. Coverage fails in stress regimes, when it matters most ([Han & Lin](https://arxiv.org/abs/2611.04223); [Schmitt](https://arxiv.org/abs/2602.03903)). [Conformal Kelly](https://arxiv.org/abs/2608.01494) shows calibrated coverage need not translate into economic value. Library-level bugs in quantile-index conversion exist across 10 conformal packages ([2611.23329](https://arxiv.org/abs/2611.23329)).
9. **Reproducibility failures and retractions.**
   - [CatNet](https://arxiv.org/abs/2411.16666) (FDR control with SHAP for LSTM) was withdrawn because "the main theoretical result relies on an assumption that is not valid".
   - [2606.29347](https://arxiv.org/abs/2606.29347) v1 "reported results that were not produced by its experiments and used a flawed evaluation protocol".
10. **Evaluation protocol changes conclusions.** [FinRegimeBench](https://arxiv.org/abs/2611.39172) shows protocol choices reverse rankings in self-supervised regime identification. [QuantBench](https://arxiv.org/abs/2504.18600) shows the validation-split scheme ("Normal/Random/Fragmented") changes Sharpe from about 1.5 to 1.9.
11. **Hand-defined environments.** Invariant and causal methods define "environments" as calendar periods or regimes chosen by the authors ([InvariantStock](https://arxiv.org/abs/2409.00671)). Learned-environment methods from general ML ([FOIL, ICML 2024](https://arxiv.org/abs/2406.09130)) are rarely used.
12. **SHAP on correlated financial features is read causally.** Applied SHAP papers dominate (query 21). The causal pitfalls are only raised in a non-peer-reviewed preprint ([Yee 2025](https://doi.org/10.20944/preprints202505.1046.v1)).

## Underused transfers
1. **Conformal selection with FDR control** ([Jin & Candès, JMLR](https://arxiv.org/abs/2210.01408); optimized conformal selection, JRSSB 2026) for choosing *which stocks to go long or short*.
   - This is standard in drug and candidate screening. In finance we found only interval-type work: [Kato CPPS](https://arxiv.org/abs/2410.16333) and the [COPA 2025 abstract by Kaya & Nguyen](https://proceedings.mlr.press/v266/kaya25a.html) (coverage sets, no FDR).
   - Why it fits: a long-short book is literally a selection problem, and "fraction of picks that underperform" is an FDR.
2. **e-values, e-BH and sequential model confidence sets for model comparison** ([Wang & Ramdas](https://arxiv.org/abs/2009.02824); [Choe & Ramdas](https://arxiv.org/abs/2110.00115); [Arnold et al.](https://arxiv.org/abs/2404.18678)).
   - So far used for risk-measure backtesting ([e-backtesting](https://arxiv.org/abs/2209.00991)) and for agent promotion gates. Not used to compare the dozens of deep stock-prediction models in KDD/CIKM benchmarks.
   - Why it fits: evaluation is sequential and benchmarks are reused, so an anytime-valid comparison is the natural tool.
3. **Optimal weighting of history under temporal shift** ([Jeong, Johari, Rothenhäusler, Fox 2025](https://arxiv.org/abs/2507.13287)) for training-window and decay selection in return models. Rank-reversal theory ([Song & Ding](https://arxiv.org/abs/2611.04116)) explicitly lacks exponentially weighted or adaptive histories.
4. **Conformal test martingales for shift monitoring** ([Shaer et al. 2026](https://arxiv.org/abs/2602.13848); [Liu, Prinster, Orabona 2026](https://arxiv.org/abs/2610.17343)) as principled *retraining triggers* or alpha-decay alarms. Today finance uses fixed rolling schedules, which QuantBench notes are expensive.
5. **End-to-end conformal risk control** ([Yeh et al., TMLR 2025](https://arxiv.org/abs/2409.20534); [Conformal Risk Training, NeurIPS 2025](https://arxiv.org/abs/2510.08748)) for portfolio constraints (drawdown, turnover, VaR limits). The finance conformal work so far calibrates forecasts, not decisions; [Conformal Kelly](https://arxiv.org/abs/2608.01494) shows why that gap matters.
6. **In-context learners for temporal shift** ([Drift-Resilient TabPFN, NeurIPS 2024](https://doi.org/10.52202/079017-3134)) on cross-sectional characteristic panels. [deHaan & Huang 2026](https://arxiv.org/abs/2611.13550) apply tabular FMs in finance, but shift-aware in-context learning on Gu-Kelly-Xiu-style panels is not established.
7. **Membership-inference and contamination audits** ([TSFMAudit](https://arxiv.org/abs/2605.26161); [Yang et al.](https://arxiv.org/abs/2611.35071)) applied to finance TSFMs and public price series. In finance, contamination work is almost entirely about LLM *text*.
8. **Mechanistic interpretability (SAEs, probing, circuit analysis)** on financial TSFMs and return models. Only isolated attempts exist: [Mamba gate study](https://arxiv.org/abs/2611.18599), [SAE as regulariser](https://arxiv.org/abs/2610.39205), [financial MoE audit](https://arxiv.org/abs/2612.08821).
9. **Learned-environment invariant learning** ([FOIL, ICML 2024](https://arxiv.org/abs/2406.09130); [IRM](https://arxiv.org/abs/1907.02893)) instead of calendar environments, for factor and return models.

## Data and benchmark landscape
| resource | content | access / licence | notes |
|---|---|---|---|
| Kenneth French Data Library (mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) | factor and sorted-portfolio returns, 1926– | free download; licence terms [unverified] | portfolio-level only. Good for multiple-testing and conformal studies on many portfolios. |
| Open Source Asset Pricing, Chen & Zimmermann ([Critical Finance Review 2022](https://doi.org/10.1561/104.00000112)), openassetpricing.com | ~200 replicated predictors, long-short portfolio returns, signal code | free; firm-level CRSP/Compustat inputs need WRDS [access details unverified] | ideal "factor zoo" testbed for FDR, e-values and PBO without WRDS (portfolio level) |
| JKP Global Factor Data (jkpfactors.com), from [Jensen-Kelly-Pedersen 2023](https://doi.org/10.1111/jofi.13249) | 153 factors x 93 countries | free factor returns [licence unverified] | cross-country environments for invariance and multiple-testing work |
| Qlib ([arXiv:2009.11189](https://arxiv.org/abs/2009.11189)), github.com/microsoft/qlib | CSI300/CSI500 daily data, Alpha158/Alpha360 features, model zoo (DoubleAdapt, etc.) | open source (MIT [unverified]); bundled data from public sources | de facto benchmark of KDD/CIKM stock papers, so the right place to re-evaluate claims. Known data-quality and survivorship caveats. |
| QuantBench ([2504.18600](https://arxiv.org/abs/2504.18600)) | unified pipelines, seed-level results | code release [details unverified] | reports seed variance; no formal tests |
| Yahoo Finance / Stooq / FRED; ALFRED vintages (alfred.stlouisfed.org) | daily prices; macro with real-time vintages | free | Yahoo lacks delisted names (survivorship). ALFRED gives point-in-time macro. |
| Crypto exchange public dumps (e.g., data.binance.vision) | trades and klines, many coins, delisted pairs partly retained | free [terms unverified] | survivorship-light universe, 24/7 trading, frequent regime shifts. Good shift and conformal testbed. |
| PIT LLM resources: ChronoBERT/ChronoGPT ([2502.21206](https://arxiv.org/abs/2502.21206)), [Look-Ahead-Bench](https://arxiv.org/abs/2601.13770), [FinCutBench](https://arxiv.org/abs/2611.11588) | point-in-time models and look-ahead benchmarks | release details [unverified] | crowded area (10+ papers in 2026) |

**What is missing:**
- (a) A public **point-in-time, survivorship-free equity panel** usable without WRDS.
- (b) A **shift benchmark for cross-sectional return prediction** with defined environments, regimes and stress episodes, in the style of WILDS / Wild-Time.
- (c) **Synthetic-null environments with injected truth** for testing multiple-testing procedures under realistic dependence. Isolated attempts: [Zheng 2026, injected-truth study](https://arxiv.org/abs/2610.07701), [2604.15531](https://arxiv.org/abs/2604.15531).
- (d) **Trial ledgers**: no benchmark records how many configurations were tried.
- (e) A finance-specific **TSFM contamination test set**: post-cutoff price series matched to pre-cutoff ones.

## Gaps

**G-SM-1: FDR-controlled conformal stock selection under cross-sectional and temporal dependence.**
- **Gap.** No method gives finite-sample FDR guarantees on the set of stocks selected for a long (or short) book, when stocks share common factors and calibration data are serially dependent.
- **Evidence.**
  - Conformal selection ([Jin & Candès](https://arxiv.org/abs/2210.01408)) assumes exchangeability. Its newest 40 citers include no finance application (query 30).
  - Finance conformal work is interval-based: [CPPS](https://arxiv.org/abs/2410.16333), [Kaya & Nguyen COPA 2025](https://proceedings.mlr.press/v266/kaya25a.html) (coverage sets, no FDR or dependence), [Tu & Giesecke](https://arxiv.org/abs/2605.17705) (panel intervals, not selection; they note peers "need not be exchangeable").
- **Why A/A\*.** It is a new statistical problem (selection under factor-structured dependence plus drift), with a clean economic reading (the fraction of losing picks). Fits NeurIPS/ICML (method plus theory) or KDD (applied).
- **Feasibility.** High. Uses CPU-scale models on public data (OSAP portfolios, crypto, or Qlib CSI300) and gradient boosting or small MLPs as base predictors. The theory can borrow from weighted and online conformal. Main risk: proofs under dependence. An empirical-plus-bounded-theory paper is realistic.

**G-SM-2: Rigorous re-evaluation of deep stock-prediction claims with sequential MCS / e-value comparisons and seed accounting.**
- **Gap.** KDD/CIKM stock-prediction models are compared by point metrics from single or few runs. No study tests which of them are statistically distinguishable once seed variance, hyperparameter-search multiplicity and anytime-valid comparison are accounted for.
- **Evidence.**
  - [QuantBench](https://arxiv.org/abs/2504.18600) reports seed std comparable to model gaps.
  - [Sitaula & Opitz](https://arxiv.org/abs/2611.27978) cover only LR/RNN/LSTM on the S&P 500 index and list "formal statistical comparison" as future work.
  - [Chen et al.](https://arxiv.org/abs/2609.07122) show gains come from preprocessing.
  - [Arnold et al. sequential MCS](https://arxiv.org/abs/2404.18678) and [Choe & Ramdas](https://arxiv.org/abs/2110.00115) exist but are unused here.
- **Why A/A\*.** "Are we really making progress?" papers do well at KDD/CIKM/NeurIPS Datasets & Benchmarks, especially with a reusable test harness and trial ledger.
- **Feasibility.** High. Qlib model zoo plus public CSI300 data; each model trains in minutes to hours on one GPU. Scope to about 10 models x 10 seeds x 2 markets (CN via Qlib, US via public data or crypto).

**G-SM-3: Dependence-robust, in-loop e-value FDR control for adaptive (LLM/AutoML) alpha search with transaction costs.**
- **Gap.** Current anytime-valid gates for agent-generated strategies either certify one strategy at a time or explicitly disclaim FDR guarantees under the strong dependence among candidates.
- **Evidence.**
  - [Gençay](https://arxiv.org/abs/2611.14539): "we do not claim a false-discovery-rate guarantee … left to future work".
  - [Benhamou et al.](https://arxiv.org/abs/2611.03384): guarantee "narrow by design".
  - [Qu et al.](https://arxiv.org/abs/2609.27051): open question on which jobs need a statistical procedure the agent cannot touch.
  - e-BH ([Wang & Ramdas](https://arxiv.org/abs/2009.02824)) controls FDR under arbitrary dependence but has not been used in this setting.
- **Why A/A\*.** Clear theoretical hook (e-BH and e-processes) with a hot application (LLM quant agents). Fits ICAIF/KDD, possibly NeurIPS.
- **Crowding risk: high.** At least four arXiv papers appeared in Aug–Nov 2026. Differentiate quickly (for example, cost-aware e-BH over correlated strategy families with an injected-truth benchmark).
- **Feasibility.** Medium-high. Mostly CPU statistics. The LLM proposer can be a small open model or replaced by a random or bandit proposer.

**G-SM-4: Regime-conditional (stress-state) coverage for online conformal in markets, with learned regimes.**
- **Gap.** Online conformal methods for financial risk give marginal or long-run coverage but undercover in stress states. No method provides coverage conditional on learned latent regimes with few episodes.
- **Evidence.**
  - [Han & Lin](https://arxiv.org/abs/2611.04223): aggregate calibration masks stress undercoverage; "13 stress episodes are too few".
  - [Schmitt](https://arxiv.org/abs/2602.03903): learned or HMM regimes are "a natural extension".
  - [Oancea 2026](https://arxiv.org/abs/2608.17079) and [TCP](https://arxiv.org/abs/2507.05470) use fixed or rolling calibration.
- **Why A/A\*.** It links group-conditional and multivalid conformal theory to an economically important failure mode.
- **Crowding risk: medium-high** (many 2026 conformal VaR papers). Novelty must come from learned-regime conditional guarantees and economic evaluation (capital charge, Basel traffic light).
- **Feasibility.** High. Daily index and portfolio data (French library, crypto); HAR/GARCH/quantile GBM base models on CPU.

**G-SM-5: Principled adaptive memory and retraining triggers for cross-sectional return models under drift.**
- **Gap.** Cross-sectional return models use fixed rolling windows or meta-learned adapters. No work combines theory-backed optimal history weighting with conformal-martingale shift detection to decide *when and how much* to retrain.
- **Evidence.**
  - [Song & Ding](https://arxiv.org/abs/2611.04116) lack adaptive or exponential histories.
  - [QuantBench](https://arxiv.org/abs/2504.18600) calls for cheaper online and continual learning.
  - [DoubleAdapt](https://arxiv.org/abs/2306.09862) has no guarantees.
  - The methods exist in general ML ([Jeong et al.](https://arxiv.org/abs/2507.13287); [conformal martingales](https://arxiv.org/abs/2610.17343)).
  - TTA for finance ([DPAL](https://arxiv.org/abs/2610.14376), [2602.00073](https://arxiv.org/abs/2602.00073)) targets price trajectories, not cross-sectional ranking.
- **Why A/A\*.** A KDD/CIKM-style method with a theory section and a compute–accuracy trade-off.
- **Feasibility.** High. Qlib or OSAP-style panels with small models. The compute savings are themselves a result.

**G-SM-6: Contamination and look-ahead audit of time-series foundation models on financial data.**
- **Gap.** Finance TSFMs and zero-shot TSFM evaluations on stock or FX series are not audited for pretraining-corpus overlap. Contamination work in finance is almost entirely about LLM text.
- **Evidence.**
  - [Meyer et al.](https://arxiv.org/abs/2510.13654) and [TSFMAudit](https://arxiv.org/abs/2605.26161) are general-domain.
  - [Yang et al.](https://arxiv.org/abs/2611.35071) cover precipitation only ("One family and one variable carry the membership measurement").
  - [Pan & Ezzat](https://arxiv.org/abs/2607.02623) cover electricity prices.
  - Finance TSFMs such as [EXAONE Finance](https://arxiv.org/abs/2609.04239) and FinCast (CIKM'25) report zero-shot gains.
- **Why A/A\*.** Timely evaluation critique with clear impact on many papers. Fits KDD/CIKM, NeurIPS Datasets & Benchmarks or ICAIF.
- **Feasibility.** High. Inference only with small Chronos/Moirai checkpoints on public price data. Pre- vs post-cutoff and planted-exposure designs are cheap.

**G-SM-7: Invariant/causal return prediction with learned environments and latent confounders.**
- **Gap.** Invariant learning for returns uses hand-chosen calendar environments and drops features when confounders are unobserved.
- **Evidence.**
  - [InvariantStock](https://arxiv.org/abs/2409.00671) limitation quote above.
  - [Causal-DFM, KDD 2026](https://doi.org/10.1145/3770855.3818050) and [Su et al., KDD 2026](https://doi.org/10.1145/3770855.3817765) show A* interest.
  - Learned-environment methods ([FOIL](https://arxiv.org/abs/2406.09130)) have not been tested on characteristic panels.
- **Why A/A\*.** Strong venue fit (two KDD'26 papers).
- **Crowding risk: medium.** Must beat the KDD'26 baselines.
- **Feasibility.** Medium. Needs care with evaluation (G-SM-2), but runs on one GPU with public panels.

**G-SM-8: Stability and faithfulness of attributions across regimes for return models (SHAP vs. causal vs. mechanistic).**
- **Gap.** Finance XAI reports SHAP importances from one fit. How attributions drift across regimes and seeds, and whether they track the true drivers, has not been measured on semi-synthetic markets with known ground truth.
- **Evidence.**
  - [XAI-in-financial-TS survey, CSUR 2025](https://doi.org/10.1145/3729531).
  - [Causal pitfalls preprint](https://doi.org/10.20944/preprints202505.1046.v1).
  - Isolated mechanistic work ([Mamba gate](https://arxiv.org/abs/2611.18599); [MoE audit](https://arxiv.org/abs/2612.08821)).
  - The flood of applied SHAP papers (query 21).
- **Why A/A\*.** Weaker A\* fit unless it includes a new faithfulness test or a ground-truth benchmark. Good ICAIF/CIKM fit.
- **Feasibility.** High compute-wise. The novelty bar is the risk.

# Risk management — Landscape (Phase 1)

Date of search: 2026-12-12. Frontier = 2024–2026 work.

**How far the checks went:** the shared WebFetch budget (100 per hour across all agents) ran out partway through this area. Only 7 arXiv abstract pages were fetched and read: 2404.14136, 2410.11773, 2507.05470, 2511.08772, 2203.01664, 2310.00566 and 2608.13056. The other papers are cited from OpenAlex result lists, which give the real title, date, DOI and venue, or from WebSearch results, which give the real title and URL. For papers marked "arXiv preprint", the venue was not checked. The year comes from the arXiv ID. The conclusion of 2410.07222 (systemic GNN) could not be read. Phase 3 should re-fetch the abstracts and conclusions of the papers a gap depends on.

## Scope
- **Market risk:** ML for VaR and ES; quantile and ES regression; elicitability and strictly consistent scoring functions; VaR/ES backtesting; forecast combination; conformal or distribution-free risk calibration.
- **Tail risk:** extreme value theory (EVT) combined with deep learning; extreme quantile regression; multivariate extremes.
- **Generative stress scenarios:** GAN, VAE and diffusion models; LLM-written scenarios; reverse stress testing.
- **Credit risk:** PD and default prediction, credit scoring, tabular foundation models, LLM credit scorers, fairness, explainability, reject inference (sampling bias), out-of-time validation.
- **Systemic risk:** GNNs on interbank and exposure networks, CoVaR/SRISK, network reconstruction.
- **Model risk:** validation of ML risk models, model risk management (MRM) for GenAI, implementation risk.

Out of scope here (covered by other areas): portfolio optimisation, deep hedging, fraud and AML.

## Query log
| # | source | query | notable hits |
|---|---|---|---|
| 1 | OpenAlex (sorted by citations) | `deep learning expected shortfall value-at-risk` from 2023 | Unusable: citation sort returned generic AI papers. Switched to relevance sort. |
| 2 | WebSearch (arXiv) | `site:arxiv.org neural network joint VaR expected shortfall estimation elicitable scoring function 2024` | 2404.14136 (Fissler et al.), 2407.06619 CAESar, 2209.06476, 2401.11701 |
| 3 | OpenAlex | `expected shortfall neural network forecasting` from 2023 | 2511.08772 deep ES regression; IRFA 2024 stateful RNN VaR/ES; 2508.16919 forecast pooling; 2608.26805 ES model averaging; 2611.13882 high-dim ES backtest; JRSSB ES regression 2212.05565; GARCHNet |
| 4 | arXiv abs (WebFetch) | 2404.14136 | Elicitability of tail risk measures; new consistent scores |
| 5 | OpenAlex | `generative model stress scenario generation financial risk` | Tail-GAN-adjacent work; MacroVAE (ICAIF'25); QuantDiffusion (ICAIF'26); FinDiff (ICAIF'23); MarS (ICLR'25); 2608.13056 SSGEN; many low-quality outlet papers |
| 6 | OpenAlex | `graph neural network systemic risk interbank network` | 2410.07222 (SIAM JFM 2026); IJCAI'23 interbank rating GNN; HFTCRNet (TNNLS'24); 2402.11136 reconstruction; 2608.27295; 2607.14416; 2604.14232 |
| 7 | OpenAlex | `credit scoring machine learning fairness explainability` | Mgmt Sci 2024 fairness; 2412.20298; 2409.20536; EJOR 2023/2026 |
| 8 | OpenAlex | `extreme value theory deep learning tail risk financial` | Tail-GAN (Mgmt Sci 2025); 2406.19936 multivariate extremes; 2308.13011 (TMLR); 2310.01063 |
| 9 | WebSearch (arXiv) | `conformal prediction value-at-risk calibration financial returns 2025` | 2507.05470 TCP; 2602.01912 QRF + conformal VaR |
| 10 | WebSearch (arXiv) | `time series foundation model value-at-risk forecasting zero-shot Chronos TimesFM` | 2410.11773 (TimesFM for VaR) |
| 11 | arXiv abs (WebFetch) | 2410.11773, 2507.05470, 2511.08772 | Read for limitations |
| 12 | WebSearch (arXiv) | `large language models credit risk assessment benchmark loan default tabular 2025` | 2510.25701; 2506.04290 (review); 2310.00566 CALM; 2605.18147 |
| 13 | WebSearch (ACM DL) | `site:dl.acm.org ICAIF 2025 value-at-risk OR expected shortfall OR tail risk` | No ACM DL pages returned. Hits: 2607.10810, 2610.13446, 2407.05933 |
| 14 | OpenAlex | `backtesting expected shortfall` from 2023 | JBES 2023 HS-ES backtests; 2405.02012; 2610.17681 e-backtest ES; 2611.13882 |
| 15 | arXiv abs (WebFetch) | 2203.01664, 2608.13056, 2310.00566 | Tail-GAN, SSGEN, CALM |
| 16 | OpenAlex | `credit default prediction deep learning benchmark tabular` from 2024 | TabReD (ICLR'25); TabArena (NeurIPS'25); TabPFN (Nature 2025); CLIMB (NeurIPS'25); PaMIR 2610.03259; 2605.18635 |
| 17 | WebSearch | `"Computing Systemic Risk Measures with Graph Neural Networks"` | Confirmed 2410.07222 title. HTML could not be fetched (rate limit). |
| 18 | WebSearch | `PaMIR open benchmark public credit-default datasets` | 2610.03259 (title confirmed); 2512.17945 price of monotonicity; 2411.17783 KACDP; 2308.00065 FinPT |
| 19 | WebSearch (arXiv) | `CoVaR deep learning neural network systemic risk measure estimation` | Few ML-venue hits; mostly econometrics |
| 20 | WebSearch (OpenReview) | `site:openreview.net expected shortfall OR value-at-risk OR "tail risk" neural 2025` | No OpenReview hits (results were arXiv and JMLR). Suggests little VaR/ES work at ICLR/NeurIPS. |
| 21 | WebSearch (arXiv) | `reject inference credit scoring selection bias deep learning` | 2407.13009 Fighting Sampling Bias; 2510.12967 Confident Inlier Extrapolation |
| 22 | WebSearch (ACL Anthology) | `site:aclanthology.org credit risk OR default prediction LLM` | 2025.finnlp-1.11 (title not shown); 2506.04290; 2503.18029. Few ACL-venue credit papers. |
| 23 | WebSearch (arXiv) | `graph neural network corporate default prediction supply chain network contagion` | 2609.25542 DefaultGNN; 2510.09407 and 2507.07854 (titles not shown) |
| 24 | WebSearch (arXiv) | `machine learning bank stress test macroeconomic scenario losses FR Y-9C` | 2502.08440 Bayesian ML scenario analysis; 2202.03110; 2009.11075 |
| 25 | WebSearch (arXiv) | `model risk machine learning validation financial institutions` | 2503.15668 MRM for GenAI; 2410.13877; 2406.14776; 2603.20319 |
| 26 | WebSearch (arXiv) | `LLM generate stress test scenarios narrative macro-financial` | 2512.07867 LLM counterfactual stress scenarios (Prompt-RAG) |
| 27 | WebSearch (arXiv) | `mortgage default deep learning Freddie Mac loan-level temporal shift` | 2410.02846 spatio-temporal mortgage risk; 2602.00120 leakage control; 2507.13685 |
| 28 | WebSearch | `"Combining a Large Pool of Forecasts of VaR and ES"` | 2508.16919; 2406.06235 |
| 29 | WebSearch (arXiv) | `"E-backtesting" risk measures Wang` | 2209.00991 (e-backtesting, Wang–Wang–Ziegel); 2511.05840 |
| 30 | WebSearch (arXiv) | `American Express / Home Credit dataset temporal stability credit scoring` | 2610.08869 (macro conditioning in governed credit scoring); 2605.18635 |
| 31 | WebSearch (arXiv / RePEc) | `SRISK OR "Delta CoVaR" machine learning forecast banks` | JRFM 2025 ML systemic risk forecasting (EU banks); 2206.14275 dynamic CoVaR |
| 32 | WebSearch (arXiv) | `conformal risk control credit scoring calibration distribution shift` | 2602.04364 Anytime-Valid Conformal Risk Control |

Sources used: OpenAlex (8 queries), arXiv (via WebSearch and WebFetch), ACM DL (search only), OpenReview (search only, no hits), ACL Anthology (search only), RePEc/IDEAS.

## State of the art 2023–2026
| paper | venue/year | link | one line on contribution |
|---|---|---|---|
| Fissler, Liu, Wang, Wei — Elicitability and identifiability of tail risk measures | Journal version DOI 10.1111/mafi.70016; arXiv 2024 | [arXiv 2404.14136](https://arxiv.org/abs/2404.14136) | Any tail risk measure is jointly elicitable with its quantile if its generator is. Gives new weighted consistent scores that generalise Fissler–Ziegel to RVaR and the tail expectile. |
| Statistical Learning of Value-at-Risk and Expected Shortfall | Mathematical Finance 2025 | [arXiv 2209.06476](https://arxiv.org/abs/2209.06476) | Statistical-learning approach to joint VaR/ES estimation (title-level only; abstract not read this session). |
| Yu, Tan, Wang, Zhou — Deep neural expected shortfall regression with tail-robustness | arXiv preprint 2025 | [arXiv 2511.08772](https://arxiv.org/abs/2511.08772) | Two-step ReLU-DNN ES regression with the quantile as a nuisance and a Huber loss for heavy tails. Application is climate (precipitation), not finance. |
| Robust estimation and inference for expected shortfall regression with many regressors | JRSSB 2023 | [arXiv 2212.05565](https://arxiv.org/abs/2212.05565) | High-dimensional robust ES regression with inference. Statistical baseline for ML ES models. |
| Goel, Pasricha, Kanniainen — Time-Series Foundation AI Model for Value-at-Risk Forecasting | arXiv preprint 2024/25 | [arXiv 2410.11773](https://arxiv.org/abs/2410.11773) | TimesFM against GARCH/GAS on S&P 100, VaR only. Fine-tuned TimesFM is competitive; zero-shot is not. |
| Combining a Large Pool of Forecasts of Value-at-Risk and Expected Shortfall | arXiv/SSRN 2025 | [arXiv 2508.16919](https://arxiv.org/abs/2508.16919) | Combines a large pool of VaR/ES forecasts. Shows that model choice is an active problem. |
| Aich, Aich, Jain — Temporal Conformal Prediction (TCP) | arXiv preprint 2025 (v6 2026) | [arXiv 2507.05470](https://arxiv.org/abs/2507.05470) | Rolling split-conformal risk intervals with a Robbins–Monro offset, compared with GARCH, HS, QR and ACI on S&P 500, BTC and gold. |
| Neural networks for extreme quantile regression with an application to forecasting of flood risk | Annals of Applied Statistics 2024 | [arXiv 2208.07590](https://arxiv.org/abs/2208.07590) | EVT plus NN extreme quantile regression. Mature in hydrology, rarely moved to finance. |
| Cont, Cucuringu, Xu, Zhang — Tail-GAN: Learning to Simulate Tail Risk Scenarios | Management Science 2025 (DOI 10.1287/mnsc.2023.00936) | [arXiv 2203.01664](https://arxiv.org/abs/2203.01664) | GAN trained through the joint elicitability of VaR/ES so that scenarios keep portfolio tail risk. Uses PCA to scale. |
| Gupta, Deo — Simulating Stress Laws under Extremal Dependence: Characterizing What Generative Models Must Preserve | arXiv/SSRN 2026 | [arXiv 2608.13056](https://arxiv.org/abs/2608.13056) | Proves that preserving the limiting tail measure is the sharp criterion for valid stress generation. SSGEN learns angular dependence with a diffusion model and extrapolates the radius with a Pareto tail. Experiments are synthetic only. |
| MacroVAE: Counterfactual Financial Scenario Generation via Macroeconomic Conditioning | ACM ICAIF 2025 | [DOI](https://doi.org/10.1145/3768292.3770360) | Counterfactual scenario generation with a VAE conditioned on macro variables (title-level). |
| MarS: a Financial Market Simulation Engine Powered by Generative Foundation Model | ICLR 2025 | [arXiv 2409.07486](https://arxiv.org/abs/2409.07486) | Generative-foundation-model market simulation engine (title-level). Could be used for stress what-ifs. |
| Computing Systemic Risk Measures with Graph Neural Networks | SIAM J. Financial Mathematics 2026 | [arXiv 2410.07222](https://arxiv.org/abs/2410.07222) | GNNs used to compute systemic risk measures on financial networks (title-level; HTML fetch failed because of the rate limit). |
| Preventing Attacks in Interbank Credit Rating with Selective-aware Graph Neural Network | IJCAI 2023 | [DOI](https://doi.org/10.24963/ijcai.2023/675) | Robust GNN for rating banks on the interbank graph. Rare example of interbank GNN work at an A* venue. |
| Feng et al. — Empowering Many, Biasing a Few: Generalist Credit Scoring through LLMs (CALM) | arXiv preprint 2023/24 | [arXiv 2310.00566](https://arxiv.org/abs/2310.00566) | 14K-sample, 9-dataset LLM credit benchmark, 45K instruction-tuning set and the CALM model. Reports LLM bias. |
| The Fairness of Credit Scoring Models | Management Science 2024 | [arXiv 2205.10200](https://arxiv.org/abs/2205.10200) | Management Science study of fairness in credit scoring models (title-level; highly cited, 129 per OpenAlex). |
| Fighting Sampling Bias: A Framework for Training and Evaluating Credit Scoring Models | arXiv preprint 2024 | [arXiv 2407.13009](https://arxiv.org/abs/2407.13009) | Framework for accept/reject sampling bias in training and evaluation (title-level). |
| TabReD: Analyzing Pitfalls and Filling the Gaps in Tabular Deep Learning Benchmarks | ICLR 2025 | [arXiv 2406.19380](https://arxiv.org/abs/2406.19380) | Tabular benchmark paper on the pitfalls of academic benchmarks. That temporal splits are the key fix is from memory of the abstract; verify. |
| PaMIR: Open Benchmark of Public Credit-Default Datasets | arXiv preprint 2026 | [arXiv 2610.03259](https://arxiv.org/abs/2610.03259) | Open benchmark of public credit-default datasets (title-level; abstract not read). Newest baseline to beat. |
| Interpretable LLMs for Credit Risk: A Systematic Review and Taxonomy | arXiv preprint 2025 (survey) | [arXiv 2506.04290](https://arxiv.org/abs/2506.04290) | Survey and taxonomy of interpretable LLM use in credit risk. |

Other relevant work found (title and link seen; abstract not read this session):
- **VaR/ES and backtesting:**
  - VaR and ES forecasting via recurrent neural network-based stateful models (IRFA 2024, [DOI](https://doi.org/10.1016/j.irfa.2024.103102))
  - Expected Shortfall Model Averaging ([arXiv 2608.26805](https://arxiv.org/abs/2608.26805))
  - Backtesting High-Dimensional Expected Shortfall ([arXiv 2611.13882](https://arxiv.org/abs/2611.13882))
  - E-Backtesting Expected Shortfall without Value-at-Risk Forecasts under Time-series Models ([arXiv 2610.17681](https://arxiv.org/abs/2610.17681))
  - Powerful Backtests for Historical Simulation ES Models (JBES 2023, [DOI](https://doi.org/10.1080/07350015.2023.2252881))
  - CAESar ([arXiv 2407.06619](https://arxiv.org/abs/2407.06619))
  - Reliable Real-Time VaR Estimation via Quantile Regression Forest with Conformal Calibration ([arXiv 2602.01912](https://arxiv.org/abs/2602.01912))
  - Anytime-Valid Conformal Risk Control ([arXiv 2602.04364](https://arxiv.org/abs/2602.04364))
  - Neural-Network Volatility Forecasting (JFEC 2026, [arXiv 2309.02072](https://arxiv.org/abs/2309.02072))
  - Learning extreme ES and conditional tail moments with neural networks (Neural Networks 2024, [DOI](https://doi.org/10.1016/j.neunet.2024.106903))
  - e-backtesting by Wang–Wang–Ziegel ([arXiv 2209.00991](https://arxiv.org/abs/2209.00991)) [title and venue unverified this session]
- **Tail risk and generative models:**
  - Deep Learning of Multivariate Extremes via a Geometric Representation ([arXiv 2406.19936](https://arxiv.org/abs/2406.19936))
  - Diachronic Sample Integration: Robust Tail-Risk Estimation with Generative Models ([arXiv 2607.10810](https://arxiv.org/abs/2607.10810))
  - QuantDiffusion: Deep Generation of Multivariate Financial Scenarios for Portfolio Risk Assessment (ICAIF 2026, [DOI](https://doi.org/10.1145/3858063.3858781))
  - FinDiff (ICAIF 2023, [arXiv 2309.01472](https://arxiv.org/abs/2309.01472))
  - LLM-Generated Counterfactual Stress Scenarios for Portfolio Risk Simulation via Hybrid Prompt-RAG Pipeline ([arXiv 2512.07867](https://arxiv.org/abs/2512.07867))
  - Deep Generative Models for Synthetic Financial Data: Applications to Portfolio and Risk Modeling ([arXiv 2512.21798](https://arxiv.org/abs/2512.21798))
  - Scenario Analysis with Multivariate Bayesian ML Models ([arXiv 2502.08440](https://arxiv.org/abs/2502.08440))
- **Systemic risk:**
  - Interbank network reconstruction enforcing density and reciprocity (Chaos Solitons Fractals 2024, [arXiv 2402.11136](https://arxiv.org/abs/2402.11136))
  - Combining intra-risk and contagion risk for enterprise bankruptcy prediction using GNNs (Information Sciences 2024, [arXiv 2202.03874](https://arxiv.org/abs/2202.03874))
  - A Temporal Multiplex GNN for Systemic Risk Transmission in Global Banking ([arXiv 2608.27295](https://arxiv.org/abs/2608.27295))
  - CausalGraphX ([arXiv 2607.14416](https://arxiv.org/abs/2607.14416))
  - Explainable GNNs for Interbank Contagion Surveillance ([arXiv 2604.14232](https://arxiv.org/abs/2604.14232))
  - DefaultGNN ([arXiv 2609.25542](https://arxiv.org/abs/2609.25542))
  - Forecasting Systemic Risk in the European Banking Industry: A Machine Learning Approach (JRFM 2025, [link](https://ideas.repec.org/a/gam/jjrfmx/v18y2025i6p335-d1682304.html))
- **Credit risk:**
  - Best practices for responsible ML in credit scoring (NCA 2025, [arXiv 2409.20536](https://arxiv.org/abs/2409.20536))
  - An experimental study on fairness-aware ML for credit scoring problems (Digital Finance 2026, [arXiv 2412.20298](https://arxiv.org/abs/2412.20298))
  - Interpretable ML for imbalanced credit scoring datasets (EJOR 2023, [DOI](https://doi.org/10.1016/j.ejor.2023.06.036))
  - Algorithmic fairness on imbalanced credit scoring datasets (EJOR 2026, [DOI](https://doi.org/10.1016/j.ejor.2026.11.043))
  - Interpreting LLMs as Credit Risk Classifiers ([arXiv 2510.25701](https://arxiv.org/abs/2510.25701))
  - Balancing Performance and Reject Inclusion: Confident Inlier Extrapolation ([arXiv 2510.12967](https://arxiv.org/abs/2510.12967))
  - What's the Price of Monotonicity? Monotone-constrained GBDT for credit PD ([arXiv 2512.17945](https://arxiv.org/abs/2512.17945))
  - Data Presentation Over Architecture: Resampling Strategies for Credit Risk Prediction with Tabular Foundation Models ([arXiv 2605.18635](https://arxiv.org/abs/2605.18635))
  - Learned Monotone Recurrent Features in Governed Credit Scoring: The Price of the Frame and the Necessity of Macro Conditioning ([arXiv 2610.08869](https://arxiv.org/abs/2610.08869))
  - Predicting Mortgage Default with ML: AutoML, Class Imbalance, and Leakage Control ([arXiv 2602.00120](https://arxiv.org/abs/2602.00120))
  - A Spatio-Temporal ML Model for Mortgage Credit Risk ([arXiv 2410.02846](https://arxiv.org/abs/2410.02846))
  - FinPT ([arXiv 2308.00065](https://arxiv.org/abs/2308.00065))
  - Accurate predictions on small data with a tabular foundation model (TabPFN, Nature 2025, [DOI](https://doi.org/10.1038/s41586-024-08328-6))
- **Model risk:**
  - Model Risk Management for Generative AI in Financial Institutions ([arXiv 2503.15668](https://arxiv.org/abs/2503.15668))
  - Model Validation Practice in Banking ([arXiv 2410.13877](https://arxiv.org/abs/2410.13877))
  - Lessons From Model Risk Management in Financial Institutions for Academic Research ([arXiv 2406.14776](https://arxiv.org/abs/2406.14776))
  - Implementation Risk in Portfolio Backtesting: A Previously Unquantified Source of Error ([arXiv 2603.20319](https://arxiv.org/abs/2603.20319))
- **Survey:** Deep learning for financial forecasting: A review of recent trends (IREF 2025, [DOI](https://doi.org/10.1016/j.iref.2025.104719)).

## Open problems stated by authors
Verbatim quotes come from fetched arXiv abstract pages. Items marked *(paraphrase)* are close paraphrases of fetched text; the exact wording was not captured before the fetch budget ran out.
- "Fine-tuning significantly improves accuracy, showing that zero-shot use is not optimal for VaR." In other words, how to adapt time-series foundation models (TSFMs) to tail risk is still open, and only VaR was studied, not ES. — [Goel et al. 2410.11773](https://arxiv.org/abs/2410.11773)
- "Corollary 2 is an oracle statement, not a data-driven threshold rule: the quantities γ and ℓ are generally unknown." So choosing the threshold for generative stress models in a data-driven way is open. All experiments in the paper use synthetic data (d=10 reinsurance network). — [Gupta & Deo 2608.13056](https://arxiv.org/abs/2608.13056)
- The benchmark calls for "a critical examination of potential biases within LLMs" used for credit scoring. The title itself flags "Biasing a Few". — [Feng et al. 2310.00566](https://arxiv.org/abs/2310.00566)
- *(paraphrase)* TCP does not claim global finite-sample validity for the time series. It treats split conformal as a local approximation to exchangeability within each rolling window. It is single-asset, and pooling across assets is described as inappropriate. Multi-asset, non-exchangeable calibration therefore remains open. — [Aich et al. 2507.05470](https://arxiv.org/abs/2507.05470)
- *(paraphrase)* The new consistent scores are said to support "regression-based and GMM model fitting, model comparison and backtesting" for tail risk measures beyond ES (RVaR, tail expectile). These uses are proposed but not built. — [Fissler et al. 2404.14136](https://arxiv.org/abs/2404.14136)
- *(paraphrase)* With heavy-tailed responses, two-step ES regression is sensitive to first-stage quantile errors, which motivates a tuned Huber loss. The demonstration is on precipitation data, not financial returns. — [Yu et al. 2511.08772](https://arxiv.org/abs/2511.08772)
- *(paraphrase from abstract)* Tail-GAN needs PCA to scale to large multi-asset time series. Tail-faithful generation in high dimensions without linear compression is still open. — [Cont et al. 2203.01664](https://arxiv.org/abs/2203.01664)
- Title-level evidence (abstracts not read): authors are naming problems themselves, such as "Fighting Sampling Bias" ([2407.13009](https://arxiv.org/abs/2407.13009)), "Leakage Control" in mortgage default ([2602.00120](https://arxiv.org/abs/2602.00120)), "Necessity of Macro Conditioning" in credit scoring ([2610.08869](https://arxiv.org/abs/2610.08869)), "Pitfalls" in tabular benchmarks ([TabReD 2406.19380](https://arxiv.org/abs/2406.19380)) and "A Previously Unquantified Source of Error" in backtesting ([2603.20319](https://arxiv.org/abs/2603.20319)).

## Methodological weaknesses observed
1. **Single-market, GARCH-only comparisons for deep learning VaR/ES.** Many 2023–2026 papers, judging by their titles in OpenAlex, compare RNNs or LSTMs with GARCH on a single index:
   - Tehran SE (Iranian J. Finance 2026)
   - Tadawul (Systems and Soft Computing 2025)
   - Nifty 50 (2026)
   - LQ45 (2026)
   - Bitcoin-only ES backtests (2025)

   Baselines rarely include CAViaR/CAESar, GAS or FZ-loss models, or forecast combinations ([2508.16919](https://arxiv.org/abs/2508.16919)). Evaluation often stops at violation counts instead of strictly consistent scores (FZ loss, Murphy diagrams) with comparative backtests.
2. **Training loss mismatched to the target functional.** ES is not elicitable alone, only jointly with VaR ([2404.14136](https://arxiv.org/abs/2404.14136)). ML papers often train quantile heads with pinball loss and then report ES computed ad hoc. Exceptions are Tail-GAN and the statistical-learning line ([2209.06476](https://arxiv.org/abs/2209.06476)).
3. **Possible look-ahead through pretraining.** Using TSFMs for VaR ([2410.11773](https://arxiv.org/abs/2410.11773)) raises the question of whether the pretraining corpora contain the test-period financial series. No paper found tests for this contamination.
4. **Exchangeability assumed under non-stationarity.** Conformal VaR methods treat rolling windows as locally exchangeable ([2507.05470](https://arxiv.org/abs/2507.05470)). Guarantees therefore hold only heuristically through crises.
5. **Generative stress models validated on synthetic data or marginal stylised facts.** SSGEN is evaluated only on synthetic networks ([2608.13056](https://arxiv.org/abs/2608.13056)). OpenAlex returns a wave of 2025–2026 "diffusion/GAN stress testing" papers in low-quality outlets with no tail-dependence evaluation. No shared real-data protocol tests whether generators preserve extremal dependence.
6. **Systemic-risk GNNs trained on synthetic or reconstructed networks.** Bilateral exposures are confidential, so the GNN papers rely on reconstruction ([2402.11136](https://arxiv.org/abs/2402.11136)) or simulation. Uncertainty from the reconstruction step is not carried into the risk estimates. Many 2025–2026 entries are SSRN or Zenodo preprints (Attention-Risk-GNN, Dynamic GNN surveillance, FDG-MoE) with unclear evaluation.
7. **Random splits, leakage and selection bias in credit scoring.**
   - Random K-fold splits on static UCI datasets are still common (e.g. "UCI Default of Credit Card Clients" papers in OpenAlex).
   - Out-of-time evaluation is rare; TabReD makes the general case for time-based splits.
   - Labels exist only for accepted applicants ([2407.13009](https://arxiv.org/abs/2407.13009), [2510.12967](https://arxiv.org/abs/2510.12967)), so both accuracy and fairness are measured on a selected population.
   - Leakage is now discussed explicitly ([2602.00120](https://arxiv.org/abs/2602.00120)).
8. **Regulatory and economic loss ignored.** Few ML papers report Basel traffic-light zones, capital charges, the cost of over-conservatism, or PD calibration (as opposed to AUC). Model risk (dispersion across equally good models) is not measured ([2406.14776](https://arxiv.org/abs/2406.14776), [2410.13877](https://arxiv.org/abs/2410.13877) discuss MRM in prose only).

## Underused transfers
- **Strictly consistent scoring functions as training losses** (proper scoring rules are standard in probabilistic ML through CRPS and log score). Fit: joint VaR/ES and RVaR heads trained with Fissler–Ziegel-type scores ([2404.14136](https://arxiv.org/abs/2404.14136)) and evaluated with Murphy diagrams. These drop straight into TSFM fine-tuning.
- **Online conformal prediction, e-values and anytime-valid inference.** Fit: risk backtesting is sequential testing. E-backtesting ([2209.00991](https://arxiv.org/abs/2209.00991), [2610.17681](https://arxiv.org/abs/2610.17681)) and anytime-valid conformal risk control ([2602.04364](https://arxiv.org/abs/2602.04364)) have not been joined into a single calibrate-then-certify method for ES.
- **Predictive multiplicity / Rashomon sets** (standard in FAccT-style ML). Fit: equally accurate PD or VaR models can imply different capital, a direct measure of model risk.
- **Selective labels, partial identification and off-policy evaluation** (causal ML). Fit: reject inference is a selective-labels problem, and fairness under selective labels has bounds that are rarely applied in credit.
- **Heavy-tailed or EVT output layers in diffusion models.** Fit: SSGEN shows that generators must preserve the tail measure. EVT-NN is mature in hydrology ([2208.07590](https://arxiv.org/abs/2208.07590)) but rare in finance generators.
- **Learning on uncertain or random graphs** (Bayesian graph inference, ensembles over sampled graphs). Fit: interbank networks are only known as reconstructions.
- **Test-time adaptation and continual learning under drift.** Fit: credit PD with macro shifts ([2610.08869](https://arxiv.org/abs/2610.08869)), and VaR across regime changes.
- **Tabular foundation models (TabPFN, Nature 2025).** Fit: low-default and small portfolios (SME, specialised lending), where GBDTs overfit. First credit uses exist ([2605.18635](https://arxiv.org/abs/2605.18635)), but not out-of-time and not under selection bias.

## Data and benchmark landscape
None of the dataset pages below were fetched this session. Check each licence before use.

**Market risk (all free):**
- Daily prices from Stooq or Yahoo Finance (terms-of-use limits apply).
- FRED macro series.
- Kenneth French data library (factors, industry portfolios).
- Crypto exchange APIs for intraday data.
- CRSP via WRDS is restricted `[WRDS]`.

**Credit:**
- UCI German Credit and UCI Default of Credit Card Clients (Taiwan). Open, but small and static, with no time dimension.
- Kaggle: Give Me Some Credit, Home Credit Default Risk, AmEx Default Prediction (competition rules restrict use).
- Freddie Mac Single-Family Loan-Level Dataset: free registration (from memory; verify), monthly performance over time, well suited to out-of-time and macro-shift studies.
- LendingClub historical accepted and rejected application files. Valuable for reject inference; check current availability.
- PaMIR ([2610.03259](https://arxiv.org/abs/2610.03259)) packages public credit-default datasets as a benchmark. A PyPI project named `pamir` appeared in search results; its link to the paper is unconfirmed.
- CALM ([2310.00566](https://arxiv.org/abs/2310.00566)) releases a 9-dataset LLM credit benchmark.
- HMDA mortgage data has applicant demographics (useful for fairness) but no default outcomes.

**Systemic:**
- FFIEC Call Reports and FR Y-9C bank balance sheets (public).
- BIS locational banking statistics (country-level aggregates).
- EBA EU-wide stress test and transparency exercise data.
- NYU V-Lab SRISK (public web).
- Bilateral interbank exposures are confidential, so researchers have to reconstruct them.

**Stress scenarios:** Fed DFAST/CCAR supervisory scenarios and EBA/ECB adverse scenarios are published as tables. They are natural conditioning targets for scenario generators.

**What's missing:**
1. A standard multi-asset, multi-crisis VaR/ES benchmark with fixed out-of-time splits, strictly consistent scores and comparative backtests.
2. A real-data benchmark for how well generative stress scenarios preserve tails and extremal dependence.
3. Credit datasets with rejected applicants, outcomes and protected attributes together.
4. Any public ground-truth exposure network.

## Gaps

### G-RK-1: No study of time-series foundation models for joint VaR and ES
**Gap.** No study evaluates and adapts TSFMs (TimesFM, Chronos, Moirai, Lag-Llama and similar) for joint VaR/ES forecasting with strictly consistent scores across asset classes and crises, and none tests for pretraining-corpus look-ahead contamination.

**Evidence.**
- The only TSFM-for-VaR study covers one model, VaR only and the S&P 100, and finds zero-shot use "not optimal" ([2410.11773](https://arxiv.org/abs/2410.11773)).
- Joint elicitability gives the right loss ([2404.14136](https://arxiv.org/abs/2404.14136)).
- Forecast pooling and averaging are active areas ([2508.16919](https://arxiv.org/abs/2508.16919), [2608.26805](https://arxiv.org/abs/2608.26805)) but use econometric pools.

**Why A/A\*.** It is a benchmark plus a method: FZ-loss parameter-efficient fine-tuning and a contamination test using held-out or synthetic-perturbed series. That fits CIKM/KDD applied tracks or ICAIF, and NeurIPS Datasets & Benchmarks if released as a benchmark. The contamination angle is new and generalises beyond finance.

**Feasibility.** High. Public daily data; small TSFMs (≤500M parameters) with LoRA fit on one consumer GPU.

### G-RK-2: No anytime-valid online calibration for ES
**Gap.** No distribution-free online calibration method targets ES (the tail mean), not just VaR coverage, with anytime-valid guarantees that double as a regulatory backtest.

**Evidence.**
- Conformal VaR methods are single-asset and only locally exchangeable ([2507.05470](https://arxiv.org/abs/2507.05470), [2602.01912](https://arxiv.org/abs/2602.01912)).
- E-backtesting of ES exists ([2209.00991](https://arxiv.org/abs/2209.00991) [title unverified], [2610.17681](https://arxiv.org/abs/2610.17681)).
- Anytime-valid conformal risk control exists in general form ([2602.04364](https://arxiv.org/abs/2602.04364)).
- Identification functions for tail risk measures are available ([2404.14136](https://arxiv.org/abs/2404.14136)).

**Why A/A\*.** It is a clean statistics/ML methods contribution (theory plus experiments) for NeurIPS/ICML/AISTATS-type venues or ICAIF, and it meets the "≥1 statistics/methods" diversity requirement.

**Feasibility.** Medium. Light compute, but the theory needs care. Novelty risk: Phase 3 must screen against 2610.17681 and any "conformal expected shortfall" papers.

### G-RK-3: No real-data benchmark for tail faithfulness of generative stress scenarios
**Gap.** There is no real-data benchmark or metric suite that tests whether generative scenario models (GAN, VAE, diffusion, TSFM sampling) preserve extremal dependence and portfolio-level ES.

**Evidence.**
- Theory says the tail measure must be preserved, but SSGEN is tested on synthetic data only ([2608.13056](https://arxiv.org/abs/2608.13056)).
- Tail-GAN needs PCA to scale ([2203.01664](https://arxiv.org/abs/2203.01664)).
- New ICAIF generators (MacroVAE 2025, QuantDiffusion 2026) and [2512.21798](https://arxiv.org/abs/2512.21798) and [2607.10810](https://arxiv.org/abs/2607.10810) have no shared tail protocol.
- Many low-quality "diffusion stress-testing" papers appear in OpenAlex.

**Why A/A\*.** Benchmark papers that expose failure modes do well at NeurIPS Datasets & Benchmarks and KDD. Proposed metrics: tail-dependence coefficients, angular-measure distances, FZ score of generated portfolio P&L, and reverse-stress recovery on crisis windows.

**Feasibility.** High. Public multi-asset daily data, small generators, one GPU.

### G-RK-4: LLM-written stress scenarios are not tied to calibrated tail generators
**Gap.** Stress narratives written by LLMs are neither grounded in tail-calibrated quantitative generators nor validated against historical episodes or supervisory scenarios.

**Evidence.**
- LLM Prompt-RAG stress scenarios ([2512.07867](https://arxiv.org/abs/2512.07867)) and macro-conditioned VAE scenarios (MacroVAE, ICAIF 2025) are separate lines of work.
- MRM concerns about GenAI scenario use ([2503.15668](https://arxiv.org/abs/2503.15668)).
- Public Fed and EBA scenarios provide structured targets.

**Why A/A\*.** It combines NLP and generative risk modelling (EMNLP Findings, FinNLP or ICAIF), with an evaluation of plausibility versus severity.

**Feasibility.** Medium. Needs an LLM through an API or an open 7–8B model, and the evaluation design is the hard part. It is mainly an LLM direction, which counts against the cap of 2 LLM-agent directions.

### G-RK-5: Credit PD models not evaluated out-of-time and under sampling bias together
**Gap.** Credit PD models, especially tabular foundation models and LLM scorers, are not evaluated out-of-time and under accept/reject sampling bias at the same time, with calibration (not just AUC) as the target.

**Evidence.**
- Temporal-shift pitfalls in tabular benchmarks (TabReD, [2406.19380](https://arxiv.org/abs/2406.19380)).
- Sampling-bias frameworks ([2407.13009](https://arxiv.org/abs/2407.13009), [2510.12967](https://arxiv.org/abs/2510.12967)).
- Macro conditioning shown to be needed ([2610.08869](https://arxiv.org/abs/2610.08869)).
- Tabular foundation models used for credit only with resampling ([2605.18635](https://arxiv.org/abs/2605.18635)).
- New public-dataset benchmark (PaMIR, [2610.03259](https://arxiv.org/abs/2610.03259)).
- Leakage concerns ([2602.00120](https://arxiv.org/abs/2602.00120)).

**Why A/A\*.** KDD, CIKM and ECML-PKDD applied tracks value rigorous protocols that overturn leaderboard results, and tabular foundation models are a hot topic.

**Feasibility.** High. Freddie Mac (time series of vintages), LendingClub accepted and rejected files if available, Home Credit; CPU or GPU is enough. Novelty risk: check what PaMIR's protocol already covers.

### G-RK-6: Credit fairness measured only on accepted applicants
**Gap.** Fairness of credit models, including LLM-based scorers, is measured only on accepted applicants (selective labels). No paper found gives fairness estimates with partial-identification bounds or checks LLM-scorer fairness and calibration under shift.

**Evidence.**
- Fairness studies: [2205.10200](https://arxiv.org/abs/2205.10200) (Mgmt Sci 2024), [2412.20298](https://arxiv.org/abs/2412.20298), EJOR 2026 imbalanced fairness.
- LLM credit bias ([2310.00566](https://arxiv.org/abs/2310.00566)).
- LLM explanation alignment ([2510.25701](https://arxiv.org/abs/2510.25701)).
- Sampling bias ([2407.13009](https://arxiv.org/abs/2407.13009)).

**Why A/A\*.** Partial-identification fairness bounds are a methods contribution (ECML-PKDD, IJCAI, ICAIF; FAccT-adjacent).

**Feasibility.** Medium-high. Data with protected attributes is the bottleneck: German Credit has age and sex; HMDA has demographics but no outcomes; LendingClub has a rejected-applicants file but few protected attributes.

### G-RK-7: Systemic-risk GNNs ignore uncertainty from network reconstruction
**Gap.** Systemic-risk GNNs are trained and evaluated on one synthetic or reconstructed network and do not propagate reconstruction uncertainty into systemic-risk estimates or bank rankings.

**Evidence.**
- Interbank exposures are confidential, so models use reconstruction ([2402.11136](https://arxiv.org/abs/2402.11136)).
- GNN systemic-risk measures: SIAM JFM 2026, [2410.07222](https://arxiv.org/abs/2410.07222) (data setting not re-read this session).
- Many unreviewed 2025–2026 GNN systemic-risk preprints: [2604.14232](https://arxiv.org/abs/2604.14232), [2608.27295](https://arxiv.org/abs/2608.27295), [2607.14416](https://arxiv.org/abs/2607.14416).
- IJCAI 2023 interbank GNN.

**Why A/A\*.** Learning over distributions of graphs with calibrated uncertainty is a general graph-ML contribution (KDD, CIKM, ICDM), and finance is a motivating application with public aggregates.

**Feasibility.** Medium-high. FFIEC Call Reports and BIS aggregates are public; maximum-entropy or fitness-model reconstructions are cheap; small GNN ensembles fit on one GPU.

### G-RK-8: Predictive multiplicity of ML risk models is not quantified as model risk
**Gap.** Predictive multiplicity (the Rashomon effect) of ML risk models, meaning how much capital-relevant outputs (ES-based market-risk capital, IRB PD → RWA) disagree across equally accurate models, has not been quantified as a model-risk metric.

**Evidence.**
- MRM literature discusses model risk qualitatively ([2503.15668](https://arxiv.org/abs/2503.15668), [2410.13877](https://arxiv.org/abs/2410.13877), [2406.14776](https://arxiv.org/abs/2406.14776)).
- "Implementation risk" in backtesting is a "previously unquantified source of error" ([2603.20319](https://arxiv.org/abs/2603.20319)).
- Large VaR/ES forecast pools show many near-equivalent models ([2508.16919](https://arxiv.org/abs/2508.16919)).

**Why A/A\*.** It moves a FAccT/ICML concept into a domain with direct regulatory quantities (ICAIF, ECML-PKDD, KDD applied).

**Feasibility.** High. Retraining many GBDT/NN seeds is cheap, and the data is public (credit datasets above, daily returns). Novelty risk: predictive multiplicity in credit scoring may already exist; Phase 3 must screen. The capital-dispersion angle (ES/RWA) is likely newer.

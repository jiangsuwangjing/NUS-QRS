# Return Prediction and Empirical Asset Pricing — Landscape (Phase 1)

## Scope

This file covers machine learning for the cross-section of expected returns and for estimating the pricing kernel (stochastic discount factor, SDF). It includes:

- characteristic-based latent factor models (IPCA-style, conditional autoencoders, VAE dynamic factor models);
- deep SDF / no-arbitrage estimators;
- transformer and LLM-based cross-sectional models that let stocks attend to each other;
- the "factor zoo" (hundreds of published anomaly signals) and the replication debate around it;
- uncertainty quantification for ML return forecasts;
- look-ahead bias in LLM-based return prediction;
- public factor and characteristic data (Jensen-Kelly-Pedersen global factor data, Chen-Zimmermann Open Source Asset Pricing).

Two literatures are covered: the finance and econometrics line (JF, JFE, RFS, Management Science, NBER, SSRN) and the computer science line (KDD, CIKM, IJCAI, AAAI, WSDM, EMNLP, ICML).

Agentic or LLM "alpha mining" and time-series forecasting are touched on only where they meet cross-sectional pricing. Other landscape files cover them in depth.

**Process note.** The shared WebFetch budget ran out midway through this search. Because of that:

- most papers below are verified by their title and link from search or OpenAlex results;
- only 8 pages were read in full or in part, for limitations and quotes;
- claims about the internals of papers whose page was not read are marked [not verified].

## Query log

| # | source | query | notable hits |
|---|---|---|---|
| 1 | OpenAlex | `search=machine learning asset pricing cross-section returns`, from 2023, sorted by citations | Mostly noise. Hits: Deep Learning in Asset Pricing (Mgmt Sci); Can ChatGPT forecast stock price movements? (JFE 2026) |
| 2 | WebSearch (arXiv) | `deep learning stochastic discount factor asset pricing 2025` | 2402.06635 (Large and Deep Factor Models); 2509.04812 (Deep Learning for Conditional Asset Pricing Models); 1904.00745 |
| 3 | WebSearch (arXiv) | `transformer cross-sectional stock returns characteristics asset pricing 2024` | 2505.01575 (Asset Pricing in Transformer); 2611.19783 (Conditional Asset Pricing Transformer); NBER w33351 (AIPM) |
| 4 | OpenAlex | `title.search:asset pricing` + `deep learning neural machine learning`, from 2023-06 (158 results) | Uncertainty of ML Predictions; Research Design Choices (EFM); Neural Instrumented Factorization (CIKM 2025); Consensus-Bottleneck AP; Residual Learning in EAP; Uncertainty-Adjusted Sorting |
| 5 | arXiv abs | 2611.19783 | CAP-T details; no limitations section |
| 6 | NBER PDF | w33351 | AIPM: Sharpe 4.6 vs 3.9 (DKKM); future-work quotes |
| 7 | OpenAlex | `factor model stock return prediction variational autoencoder dynamic factor`, from 2023 | RSAP-DFM (IJCAI 2024); Causal-DFM (KDD 2026); FactorGCL (AAAI 2025); STORM (WSDM 2026); Market Irrationality Factors (KDD 2025); FToken; KAN autoencoders |
| 8 | WebSearch (arXiv) | `factor zoo replication machine learning anomalies out-of-sample 2025` | 2603.14288 (Beyond Prompting); 2604.18500 (QRAFTI); 2306.05568 (Maximally Machine-Learnable Portfolios) |
| 9 | WebSearch (ACM DL) | `ICAIF 2024 factor model cross-sectional stock returns` | RSAP-DFM (IJCAI 2024); PRISM-VQ (IJCAI 2026) |
| 10 | IJCAI proceedings PDF | IJCAI-26 paper 492 | PRISM-VQ: CSI 300 / S&P 500, test 2022–2024, RankIC 0.0646 / 0.0141 |
| 11 | arXiv abs | 2603.14288, 2503.00549 | Agentic factor investing (Sharpe 3.11); confidence intervals for NN return forecasts |
| 12 | WebSearch | `Jensen Kelly Pedersen "Is There a Replication Crisis in Finance"` | NBER w28432; CBS publisher's-version PDF |
| 13 | WebSearch | `look-ahead bias large language models stock return prediction chronologically consistent` | 2502.21206 (ChronoBERT/ChronoGPT); 2510.11677 |
| 14 | WebSearch | `Chen Zimmermann "Open Source Cross-Sectional Asset Pricing"` | Fed FEDS page; SSRN 3604626; Critical Finance Review 11(2); CRAN `OpenSourceAP.DownloadR` |
| 15 | WebSearch | `"Expected Returns and Large Language Models"` | arXiv 2409.11540; AFA listing |
| 16 | WebSearch (arXiv) | arXiv IDs plus asset pricing | 2507.23218 (Information Bottleneck AP); 2409.17266 (EAP with LLM Agents) |
| 17 | WebSearch | `non-standard errors machine learning return prediction design choices` | Practitioner summaries only (not cited); the EFM 2025 paper from query 4 covers this |
| 18 | WebSearch (arXiv) | `LLM alpha factor mining agent cross-sectional 2025` | AlphaAgent 2502.16789; Chain-of-Alpha 2508.06312; AlphaSeek 2608.13913; 2409.06289 |
| 19 | WebSearch (arXiv) | `instrumented principal component analysis IPCA extension nonlinear` | **Negative**: no new IPCA-extension papers surfaced (only CIKM 2025 NIF from query 7) |
| 20 | WebSearch (OpenReview) | `asset pricing stochastic discount factor neural network` | **Negative**: no OpenReview hits, which suggests SDF estimation is nearly absent from ICLR/NeurIPS |
| 21 | WebSearch | `"Machine Learning and the Implementable Efficient Frontier"` | SSRN 4187217; SFI WP 22-63 |
| 22 | WebSearch (arXiv) | `stock prediction distribution shift concept drift benchmark Qlib` | QuantBench 2504.18600; FinTSB 2502.18834 |
| 23 | WebSearch | `"The Virtue of Complexity in Return Prediction"` | J. Finance 79(1) 2024 (RePEc) |
| 24 | WebSearch (arXiv) | `conformal prediction OR uncertainty quantification cross-sectional stock returns` | 2410.16333; 2603.13252 (When Alpha Breaks); PMLR v266 (Conformal Prediction for Reliable Stock Selections) |
| 25 | WebSearch (arXiv) | `global factor data JKP characteristics international ML 2025` | 2611.41373 (KAN factor zoo); 2609.00731 (Agentic EAP); 2410.21858 (Conditional Moment Kernels); Machine Learning Goes Global |
| 26 | WebSearch | `"Financial Machine Learning" Kelly Xiu Foundations and Trends` | now publishers FIN-064; NBER w31502 |
| 27 | WebSearch (arXiv) | `foundation model pretrained financial time series stock returns zero-shot` | 2511.18578 (Re(Visiting) TSFMs); FinCast 2508.19609; 2611.12141 (preregistered TSFM test) |
| 28 | WebSearch | `Glasserman Lin "Assessing Look-Ahead Bias..."` | arXiv 2309.17322 |
| 29 | WebSearch (arXiv) | `graph neural network firm networks asset pricing SDF` | 2602.20856 (SDFs with Cross-Asset Spillovers); 2611.34209; 2606.29290 |
| 30 | WebSearch (arXiv) | `Lookahead bias in pretrained language models Sarkar Vafa` | ICML 2025 virtual page; 2510.11677 (Instruction Tuning Chronologically Consistent LMs) |
| 31 | WebSearch (arXiv) | `factor zoo deep learning sparse SDF high-dimensional` | 2604.04430 (Co-Pricing Factor Zoo); 2604.17166 (Virtue of Sparsity in Complexity) |
| 32 | WebSearch (ACL Anthology) | `stock return prediction LLM financial news cross-sectional` | EMNLP 2024 Industry 77 (Fine-Tuning LLMs ... Newsflow) |
| 33 | WebSearch (arXiv) | `diffusion model synthetic stock returns panel augmentation` | 2509.22088 (Factor-Based Conditional Diffusion) |
| 34 | arXiv HTML | 2502.21206v3; 2403.06779v1; 2504.18600v1; 2511.18578v1 | Quotes used in "Open problems" below |

Sources used: OpenAlex API, WebSearch over arXiv / ACM DL / OpenReview / ACL Anthology / SSRN / RePEc, arXiv HTML pages, NBER PDF, and IJCAI proceedings.

## State of the art 2023–2026

| paper | venue/year | link | contribution |
|---|---|---|---|
| Deep Learning in Asset Pricing | Management Science, 2023 (online) | [doi:10.1287/mnsc.2023.4695](https://doi.org/10.1287/mnsc.2023.4695) / [arXiv 1904.00745](https://arxiv.org/abs/1904.00745v1) | GAN-style deep SDF estimated from the no-arbitrage moment condition. Still the reference deep SDF baseline |
| Artificial Intelligence Asset Pricing Models (Kelly, Kuznetsov, Malamud, Xu) | NBER WP 33351, Jan 2025 | [NBER PDF](https://www.nber.org/system/files/working_papers/w33351/w33351.pdf) | Transformer inside the SDF with cross-asset attention. US 1968–2022, 132 characteristics. OOS Sharpe 4.6 vs 3.9 for prior nonlinear benchmark (DKKM) |
| Large and Deep Factor Models | arXiv preprint, 2024 | [arXiv 2402.06635](https://arxiv.org/abs/2402.06635v2) | Very wide/deep networks for the SDF, linked to kernel ("complexity") theory |
| The Virtue of Complexity in Return Prediction | Journal of Finance 79(1), 2024 | [RePEc](https://econpapers.repec.org/RePEc:bla:jfinan:v:79:y:2024:i:1:p:459-503) | Theory and evidence that over-parameterised predictors can beat simple ones OOS. Motivates "large" models |
| Conditional Asset Pricing Transformer (CAP-T) | arXiv preprint, Nov 2026 | [arXiv 2611.19783](https://arxiv.org/abs/2611.19783) | Two-stage transformer plus kernel-weighted PCA that splits returns into mispricing and factor-risk compensation, with generalisation bounds |
| Asset Pricing in Transformer | arXiv / SSRN, 2025 | [arXiv 2505.01575](https://arxiv.org/pdf/2505.01575) | Transformer-based cross-sectional pricing model [internals not verified] |
| Neural Instrumented Factorization | CIKM 2025 | [doi:10.1145/3746252.3761049](https://doi.org/10.1145/3746252.3761049) | Neural IPCA-style model: dynamic factors and loadings driven by characteristics. One of very few IPCA descendants at a CS venue |
| Learning Universal Multi-level Market Irrationality Factors to Improve Stock Return Forecasting | KDD 2025 | [doi:10.1145/3690624.3709328](https://doi.org/10.1145/3690624.3709328) / [arXiv 2502.04737](https://arxiv.org/abs/2502.04737) | Learns behavioural "irrationality" factors for return forecasting (CS-venue factor model) |
| RSAP-DFM: Regime-Shifting Adaptive Posterior Dynamic Factor Model | IJCAI 2024 | [IJCAI](https://www.ijcai.org/proceedings/2024/676) | VAE dynamic factor model with regime-adaptive posterior |
| FactorGCL: Hypergraph-Based Factor Model with Temporal Residual Contrastive Learning | AAAI 2025 | [doi:10.1609/aaai.v39i1.31993](https://doi.org/10.1609/aaai.v39i1.31993) / [arXiv 2502.05218](https://arxiv.org/abs/2502.05218) | Hypergraph factor model plus contrastive learning on residuals |
| Causal-DFM: Diffusion-Based Causal-Invariant Dynamic Factor Model | KDD 2026 | [doi:10.1145/3770855.3818050](https://doi.org/10.1145/3770855.3818050) | Brings causal invariance and diffusion to dynamic factor models, aimed at shift robustness |
| STORM: Spatio-Temporal Factor Model Based on Dual VQ-VAEs | WSDM 2026 | [doi:10.1145/3773966.3777972](https://doi.org/10.1145/3773966.3777972) / [arXiv 2412.09468](https://arxiv.org/abs/2412.09468) | Discrete latent factors via VQ-VAE for trading |
| PRISM-VQ (Vector-Quantized Discrete Latent Factors Meet Financial Priors) | IJCAI 2026 | [IJCAI PDF](https://www.ijcai.org/proceedings/2026/0492.pdf) | Prior factors plus VQ latent factors plus code-routed mixture of experts. CSI 300 / S&P 500, 2022–2024 test |
| Expected Returns and Large Language Models | arXiv preprint, 2024 | [arXiv 2409.11540](https://www.arxiv.org/abs/2409.11540) | LLM text representations used as return predictors in the cross-section |
| Can ChatGPT forecast stock price movements? Return predictability and LLMs | JFE, 2026 | [doi:10.1016/j.jfineco.2026.104335](https://doi.org/10.1016/j.jfineco.2026.104335) / [arXiv 2304.07619](https://arxiv.org/abs/2304.07619) | Canonical LLM-headline return predictability paper |
| Chronologically Consistent Large Language Models (He, Lv, Manela, Wu) | arXiv preprint, 2025 | [arXiv 2502.21206](https://arxiv.org/html/2502.21206v3) | ChronoBERT/ChronoGPT trained only on text available at each date, to measure and remove look-ahead bias |
| Lookahead Bias in Pretrained Language Models | ICML 2025 | [ICML](https://icml.cc/virtual/2025/48685) | Formalises look-ahead bias of pretrained LMs in forecasting |
| The Uncertainty of Machine Learning Predictions in Asset Pricing (Liao, Ma, Neuhierl, Schilling) | arXiv / SSRN, 2025 | [arXiv 2503.00549](https://arxiv.org/abs/2503.00549) | Closed-form standard errors and bootstrap for NN return forecasts, used for uncertainty-averse portfolios |
| Empirical Asset Pricing via Machine Learning: The Role of Research Design Choices | European Financial Management, 2025 | [doi:10.1111/eufm.70033](https://doi.org/10.1111/eufm.70033) | Shows ML-AP results are sensitive to researcher design choices ("non-standard errors") |
| QuantBench: Benchmarking AI Methods for Quantitative Investment | arXiv preprint, 2025 | [arXiv 2504.18600](https://arxiv.org/html/2504.18600v1) | Full-pipeline benchmark. Documents distribution shift, alpha decay, and weak gains from graphs |
| Re(Visiting) Time Series Foundation Models in Finance | arXiv preprint, 2025 | [arXiv 2511.18578](https://arxiv.org/html/2511.18578v1) | Off-the-shelf TSFMs underperform on daily excess returns; finance-pretrained TSFMs help |
| From Factor Models to Deep Learning: ML in Reshaping Empirical Asset Pricing (survey) | arXiv preprint, 2024 | [arXiv 2403.06779](https://arxiv.org/html/2403.06779v1) | Survey of factor models, return prediction and portfolio ML, with open challenges |
| Financial Machine Learning (Kelly, Xiu) (survey) | Foundations and Trends in Finance 13(3-4) | [now publishers](https://nowpublishers.com/article/Details/FIN-064) / [SSRN 4501707](https://papers.ssrn.com/abstract=4501707) | Reference survey of ML for return prediction and SDF estimation |

Other verified works used below (link and title seen):

- **Interpretable and bottleneck models:** [A Consensus-Bottleneck AP Model, arXiv 2512.16251](https://doi.org/10.2139/ssrn.5165817); [An Information Bottleneck AP Model, arXiv 2507.23218](https://arxiv.org/pdf/2507.23218); [KAN based Autoencoders for Factor Models, arXiv 2408.02694](https://arxiv.org/abs/2408.02694); [The Hidden Structure of the Factor Zoo: When AP Meets Kolmogorov-Arnold, arXiv 2611.41373](https://arxiv.org/pdf/2611.41373); [Interpretable ML for asset pricing, Econometrics & Statistics 2026](https://doi.org/10.1016/j.ecosta.2026.09.004)
- **Factor zoo, sparsity and SDF variants:** [The Co-Pricing Factor Zoo, arXiv 2604.04430](https://arxiv.org/pdf/2604.04430); [The Virtue of Sparsity in Complexity, arXiv 2604.17166](https://arxiv.org/pdf/2604.17166); [Residual Learning in EAP, arXiv 2610.09613](https://doi.org/10.2139/ssrn.7528558); [Deep Learning for Conditional AP Models, arXiv 2509.04812](https://arxiv.org/pdf/2509.04812); [Conditional Moment Kernels (unbalanced panels), arXiv 2410.21858](https://arxiv.org/pdf/2410.21858); [SDFs with Cross-Asset Spillovers, arXiv 2602.20856](https://arxiv.org/pdf/2602.20856)
- **Uncertainty and conformal methods:** [Uncertainty-Adjusted Sorting, arXiv 2601.00593](https://arxiv.org/abs/2601.00593v1); [When Alpha Breaks: Two-Level Uncertainty for Cross-Sectional Stock Rankers, arXiv 2603.13252](https://arxiv.org/abs/2603.13252); [Conformal Predictive Portfolio Selection, arXiv 2410.16333](https://arxiv.org/abs/2410.16333); [Conformal Prediction for Reliable Stock Selections, PMLR v266](https://proceedings.mlr.press/v266/kaya25a.html)
- **LLM-based return prediction and look-ahead control:** [Assessing Look-Ahead Bias in ... GPT Sentiment Analysis, arXiv 2309.17322](https://arxiv.org/abs/2309.17322); [Instruction Tuning Chronologically Consistent LMs, arXiv 2510.11677](https://arxiv.org/pdf/2510.11677); [Fine-Tuning LLMs for Stock Return Prediction Using Newsflow, EMNLP 2024 Industry](https://aclanthology.org/2024.emnlp-industry.77); [Synergy of Quantitative Factors and Newsflow Representations from LLMs, arXiv 2510.15691](https://arxiv.org/abs/2510.15691); [Integrating Stock Features and Global Information via LLMs, arXiv 2310.05627](https://arxiv.org/abs/2310.05627); [Supply Chain Propagation of Textual Signals: LLM Embeddings and Cross-Sectional Return Predictability, arXiv 2606.29290](https://arxiv.org/pdf/2606.29290); [FToken: Factors as Tokens, arXiv 2611.30112](https://arxiv.org/abs/2611.30112)
- **Agentic factor and alpha discovery:** [Beyond Prompting: Agentic Factor Investing, arXiv 2603.14288](https://arxiv.org/abs/2603.14288); [QRAFTI, arXiv 2604.18500](https://arxiv.org/pdf/2604.18500); [Agentic Empirical AP: Methodological Foundations, arXiv 2609.00731](https://arxiv.org/pdf/2609.00731); [EAP with LLM Agents, arXiv 2409.17266](https://arxiv.org/pdf/2409.17266); [AlphaAgent, arXiv 2502.16789](https://arxiv.org/html/2502.16789v2); [Chain-of-Alpha, arXiv 2508.06312](https://arxiv.org/pdf/2508.06312)
- **Costs, benchmarks and foundation models:** [ML and the Implementable Efficient Frontier, SSRN 4187217](https://papers.ssrn.com/abstract=4187217); [FinTSB benchmark, arXiv 2502.18834](https://arxiv.org/html/2502.18834v1); [FinCast, arXiv 2508.19609](https://arxiv.org/pdf/2508.19609); [Preregistered TSFM evaluation on index futures, arXiv 2611.12141](https://arxiv.org/pdf/2611.12141); [Factor-Based Conditional Diffusion for Portfolio Optimization, arXiv 2509.22088](https://arxiv.org/html/2509.22088v1); [Maximally Machine-Learnable Portfolios, arXiv 2306.05568](https://arxiv.org/pdf/2306.05568)
- **Other:** [Attention based dynamic GNN for asset pricing, Global Finance Journal 2023](https://doi.org/10.1016/j.gfj.2023.100900); [Machine Learning Goes Global (international cross-section)](https://open.icm.edu.pl/handle/123456789/24915) (venue not verified)

## Open problems stated by authors

- "due to the computational costs of training deep transformers, we leave further exploration for future research." — [Artificial Intelligence Asset Pricing Models (NBER w33351)](https://www.nber.org/system/files/working_papers/w33351/w33351.pdf)
- "we leave further parameter expansion to subsequent work" — [Artificial Intelligence Asset Pricing Models (NBER w33351)](https://www.nber.org/system/files/working_papers/w33351/w33351.pdf)
- "Lookahead bias is model and application-specific" — [Chronologically Consistent LLMs](https://arxiv.org/html/2502.21206v3). The authors also note that performance "begins to plateau" on harder benchmarks when training is restricted to time-stamped data. The paper also says misdated digitised documents could reintroduce leakage (paraphrase).
- "the real-time integration of this information into the model is still in its infancy." — [From Factor Models to Deep Learning (survey)](https://arxiv.org/html/2403.06779v1) (on alternative and text data)
- "Modeling structural changes, with online learning and meta-learning can be a step forward" — [same survey](https://arxiv.org/html/2403.06779v1)
- "Financial data are often proprietary, with limited access for academic researchers." — [same survey](https://arxiv.org/html/2403.06779v1)
- "An exciting avenue for future research could involve identifying the balance between interpretability and performance" — [same survey](https://arxiv.org/html/2403.06779v1)
- "The distribution shift problem in quant data leads to rapid model degradation" — [QuantBench](https://arxiv.org/html/2504.18600v1)
- "Incorporation of graph structures does not consistently yield performance improvements" — [QuantBench](https://arxiv.org/html/2504.18600v1)
- "Model ensembles show promise in mitigating overfitting issues caused by the low signal-to-noise ratio" — [QuantBench](https://arxiv.org/html/2504.18600v1)
- "In continuously evolving financial markets, alpha decay is a common phenomenon." — [QuantBench](https://arxiv.org/html/2504.18600v1)
- "The use of daily data inherently limits the analysis to a univariate setting" — [Re(Visiting) TSFMs in Finance](https://arxiv.org/html/2511.18578v1). The point is that characteristics are not available daily, so foundation models are not yet used in the characteristic cross-section.
- (Paraphrase of abstract) ML asset-pricing models usually report point forecasts of expected returns with no measure of their uncertainty — [The Uncertainty of ML Predictions in Asset Pricing](https://arxiv.org/abs/2503.00549)

## Methodological weaknesses observed

1. **Look-ahead and training-data leakage in LLM-based return predictors.** General-purpose LLMs have seen post-event text, so news-to-return regressions can be contaminated. [Glasserman & Lin (arXiv 2309.17322)](https://arxiv.org/abs/2309.17322), [Lookahead Bias in Pretrained LMs (ICML 2025)](https://icml.cc/virtual/2025/48685) and [Chronologically Consistent LLMs](https://arxiv.org/html/2502.21206v3) all document this, and the latter calls the bias "model and application-specific". Most CS-venue LLM-for-returns papers do not use time-consistent models [observation; not verified paper by paper].
2. **Very high headline Sharpe ratios without visible cost or capacity adjustment.** Examples:
   - AIPM reports OOS Sharpe 4.6 ([NBER w33351](https://www.nber.org/system/files/working_papers/w33351/w33351.pdf)).
   - The agentic factor system in [arXiv 2603.14288](https://arxiv.org/abs/2603.14288) reports Sharpe 3.11 and 59.53% annual return from a linear combination of LLM-generated signals.

   We did not verify how each treats trading costs, microcaps or shorting constraints. [ML and the Implementable Efficient Frontier](https://papers.ssrn.com/abstract=4187217) exists precisely because cost-blind ML portfolios are not implementable.
3. **Researcher degrees of freedom ("non-standard errors").** Results move with design choices such as sample filters, target definition, weighting and training window ([EFM 2025](https://doi.org/10.1111/eufm.70033)). Few CS papers report sensitivity across these choices.
4. **Short test windows, single markets, tiny effect sizes in CS-venue factor models.** PRISM-VQ ([IJCAI 2026](https://www.ijcai.org/proceedings/2026/0492.pdf)) tests on 2022–2024 only, with RankIC 0.0141 on the S&P 500. Three years of data cannot separate a model effect from a regime effect, and the paper reports no significance testing across regimes.
5. **Survivorship and constituent bias.** CS-venue papers often define the universe as current index members (CSI 300, S&P 500). Unless membership is point-in-time this induces survivorship bias [risk flagged; point-in-time handling not verified per paper]. Finance-venue work on CRSP and JKP handles delisting returns as standard.
6. **Baselines do not cross the field boundary.** Finance papers benchmark against finance baselines (e.g., AIPM against DKKM). KDD/IJCAI/AAAI factor-model papers (RSAP-DFM, FactorGCL, STORM, PRISM-VQ) benchmark mostly against deep forecasting models. Each side rarely includes the other's strongest baselines (IPCA, conditional autoencoder, GKX ensembles vs. FactorVAE/GAT-style models) [observation from abstracts; full baseline lists not read].
7. **Point forecasts without uncertainty.** This was the norm until [Liao et al. 2025](https://arxiv.org/abs/2503.00549) and [Uncertainty-Adjusted Sorting 2026](https://arxiv.org/abs/2601.00593v1). Portfolio sorts still treat noisy forecasts as exact.
8. **Non-stationarity handled by rolling retraining only.** QuantBench documents "rapid model degradation" and alpha decay ([arXiv 2504.18600](https://arxiv.org/html/2504.18600v1)). Explicit shift-robust methods appear only recently ([Causal-DFM KDD 2026](https://doi.org/10.1145/3770855.3818050), [RSAP-DFM](https://www.ijcai.org/proceedings/2024/676)).
9. **Multiple testing in automated factor discovery.** LLM agents can generate thousands of candidate signals ([AlphaAgent](https://arxiv.org/html/2502.16789v2), [Chain-of-Alpha](https://arxiv.org/pdf/2508.06312), [QRAFTI](https://arxiv.org/pdf/2604.18500)). Meanwhile the replication literature ([JKP, NBER w28432](https://nber.org/system/files/working_papers/w28432/w28432.pdf)) stresses proper inference for factor discovery. "Out-of-sample validation" in agent loops is reused many times, which is itself a form of data snooping.

## Underused transfers

- **Online and sequential false-discovery-rate control (alpha-investing, LORD-style) for agent-generated factors.** This is standard in statistics and A/B testing, and an agent loop proposes hypotheses sequentially. It would give LLM factor-mining papers a principled stopping and acceptance rule. We did not see it in the agentic papers found (abstracts only).
- **Adaptive / non-exchangeable conformal prediction (e.g., adaptive conformal inference, weighted conformal).** Standard in time-series UQ. It fits the cross-section because monthly returns are not exchangeable over time. Early finance uses exist ([2410.16333](https://arxiv.org/abs/2410.16333), [PMLR v266](https://proceedings.mlr.press/v266/kaya25a.html), [2603.13252](https://arxiv.org/abs/2603.13252)), but none wrap a deep SDF or a transformer pricing model [not verified exhaustively].
- **Domain generalization and invariant learning with countries as environments.** IRM-style and group-DRO methods are standard in ML robustness. The JKP global data naturally supply many countries, i.e. environments. Causal-DFM moves toward invariance but in a time-regime setting.
- **Test-time adaptation and meta-learning for regime shifts.** The survey calls for them explicitly ("online learning and meta-learning"), but they are rare in characteristic-based models.
- **Efficient attention (linear, low-rank, sparse) and set-equivariant architectures for cross-asset attention.** These are standard in long-context ML. AIPM cites compute as the limit, and the cross-section has variable N with missing characteristics. [Conditional Moment Kernels](https://arxiv.org/pdf/2410.21858) addresses unbalanced panels from the kernel side.
- **Concept bottlenecks and sparse dictionary learning (mechanistic interpretability) on learned SDF representations.** These come from interpretable ML and LLM interpretability. The published factor zoo (OSAP signals) is a ready-made concept dictionary for labelling latent directions. Bottleneck AP models ([2512.16251](https://doi.org/10.2139/ssrn.5165817), [2507.23218](https://arxiv.org/pdf/2507.23218)) are first steps.
- **Decision-focused learning (differentiable, cost-aware portfolio losses).** This comes from operations research and ML. CS-venue models train on MSE or RankIC and evaluate on portfolios. The implementable-frontier paper shows the value of cost-aware objectives in finance.
- **Tabular foundation models / in-context learning on characteristic panels.** Standard now in tabular ML (no specific citation gathered in this pass). Monthly characteristic data is exactly small-n, many-feature tabular data. [Re(Visiting) TSFMs](https://arxiv.org/html/2511.18578v1) shows the time-series variant needs finance pretraining; the tabular variant appears untested [not verified].

## Data and benchmark landscape

| resource | what | access / licence | link |
|---|---|---|---|
| Jensen-Kelly-Pedersen global factor data | Factor returns and characteristics for many countries; companion to "Is There a Replication Crisis in Finance?" | Factor returns free to download. Stock-level characteristics are built from CRSP/Compustat, so they need WRDS [access details from memory; verify] | Paper: [NBER w28432](https://nber.org/system/files/working_papers/w28432/w28432.pdf), [CBS page](https://research.cbs.dk/en/publications/is-there-a-replication-crisis-in-finance/); data portal URL not fetched this session |
| Chen-Zimmermann Open Source Asset Pricing (OSAP) | Code and data for ~200+ published cross-sectional signals and their portfolio returns | Open code; signal and portfolio data downloadable. Firm-level returns need CRSP [verify]. R package `OpenSourceAP.DownloadR` on CRAN | [Fed FEDS page](https://www.federalreserve.gov/econres/feds/open-source-cross-sectional-asset-pricing.htm), [SSRN 3604626](https://papers.ssrn.com/abstract=3604626), [Critical Finance Review 11(2)](https://www.emerald.com/cfr/article/11/2/207/1324917/Open-Source-Cross-Sectional-Asset-Pricing), [CRAN citation](https://cran.r-project.org/web/packages/OpenSourceAP.DownloadR/citation.html) |
| QuantBench | Full-pipeline benchmark for quant AI | arXiv; code status not checked | [arXiv 2504.18600](https://arxiv.org/html/2504.18600v1) |
| FinTSB | Financial time-series benchmark | arXiv | [arXiv 2502.18834](https://arxiv.org/html/2502.18834v1) |
| ChronoBERT / ChronoGPT | Time-stamped LMs for leakage-free text features | Released by authors [release terms not checked] | [arXiv 2502.21206](https://arxiv.org/html/2502.21206v3) |
| SEC EDGAR filings | Free, time-stamped firm text (10-K, 10-Q, 8-K) | Public domain [standard; URL not fetched] | — |
| Chinese A-share data via Qlib (Alpha158/Alpha360, CSI 300/500) | De facto CS-venue benchmark | Open source; survivorship and point-in-time handling vary | Used by QuantBench / FinTSB (Qlib repo not fetched) |

**What is missing:**

1. A free, survivorship-bias-free US stock-level return panel. CRSP via WRDS is the binding constraint for a solo researcher without WRDS. Portfolio-level JKP/OSAP data is the main public workaround.
2. A standard cost-aware evaluation protocol shared by finance and CS papers: pricing errors, OOS R², Sharpe after costs, turnover, and significance across regimes.
3. A leakage-controlled text-plus-characteristics benchmark with point-in-time text timestamps.
4. A shared harness that runs finance baselines (IPCA, conditional autoencoder, deep SDF) and CS baselines (FactorVAE-style, GNN, transformer) on the same data.

## Gaps

**G-AP-1 — A leakage-audited benchmark for LLM-based cross-sectional return prediction.**
- **Gap:** No benchmark measures how much of the reported LLM-text return predictability survives when general LLMs are swapped for chronologically consistent models, across horizons, firm sizes and text types.
- **Evidence:** Look-ahead bias is documented by [Glasserman & Lin](https://arxiv.org/abs/2309.17322), [ICML 2025](https://icml.cc/virtual/2025/48685) and [ChronoGPT](https://arxiv.org/html/2502.21206v3) ("model and application-specific"). Meanwhile LLM-return papers proliferate: [Expected Returns and LLMs](https://www.arxiv.org/abs/2409.11540), [JFE 2026](https://doi.org/10.1016/j.jfineco.2026.104335), [EMNLP 2024 Industry](https://aclanthology.org/2024.emnlp-industry.77), [2510.15691](https://arxiv.org/abs/2510.15691), [2606.29290](https://arxiv.org/pdf/2606.29290).
- **Why A/A\*:** A clean "how much is leakage?" study with a reusable protocol fits ACL/EMNLP (findings or main), KDD datasets & benchmarks, or NeurIPS D&B. It speaks to a live controversy.
- **Feasibility: high.** ChronoBERT-scale models run on one consumer GPU. Text from SEC EDGAR is free. Signals and portfolio returns come from OSAP/JKP. The main risk is stock-level returns without WRDS: use portfolio-level aggregation or a free-data universe with a stated survivorship caveat.

**G-AP-2 — A unified, cost-aware benchmark across the finance/CS divide for characteristic-based factor models.**
- **Gap:** CS-venue deep factor models and finance-venue SDF/IPCA/autoencoder models are never evaluated on the same public data with the same cost-aware, regime-robust protocol.
- **Evidence:**
  - Baselines do not cross the field boundary (weakness 6).
  - Short tests in [PRISM-VQ](https://www.ijcai.org/proceedings/2026/0492.pdf).
  - Design-choice sensitivity ([EFM 2025](https://doi.org/10.1111/eufm.70033)).
  - Cost-aware frontier ([SSRN 4187217](https://papers.ssrn.com/abstract=4187217)).
  - QuantBench's statements on distribution shift and alpha decay ([2504.18600](https://arxiv.org/html/2504.18600v1)).
- **Why A/A\*:** Benchmark and reproducibility papers are accepted at KDD / CIKM / NeurIPS D&B. A finding such as "X% of reported gains vanish under common evaluation" would be high-impact.
- **Feasibility: high.** Monthly data is small. Models are cheap to train. It is engineering-heavy but solo-friendly. Use JKP/OSAP portfolio or characteristic data. WRDS access would widen scope.

**G-AP-3 — Statistically valid automated factor discovery: online FDR control for LLM-agent factor mining.**
- **Gap:** Agentic and LLM factor-mining systems accept signals via repeated "out-of-sample" checks without formal multiple-testing or sequential FDR control. This recreates the factor-zoo problem at machine speed.
- **Evidence:**
  - Agentic systems: [AlphaAgent](https://arxiv.org/html/2502.16789v2), [Chain-of-Alpha](https://arxiv.org/pdf/2508.06312), [QRAFTI](https://arxiv.org/pdf/2604.18500), [Agentic EAP](https://arxiv.org/pdf/2609.00731), [Beyond Prompting](https://arxiv.org/abs/2603.14288) (Sharpe 3.11 claim).
  - Factor-zoo inference concerns: [JKP replication crisis](https://nber.org/system/files/working_papers/w28432/w28432.pdf), [Co-Pricing Factor Zoo](https://arxiv.org/pdf/2604.04430).
  - Absence of FDR control is judged from abstracts and must be confirmed in Phase 2.
- **Why A/A\*:** It combines a clean statistical method (alpha-investing/LORD adapted to dependent factor tests) with a timely LLM-agent application, and it has a natural ground truth. The OSAP zoo gives published signals with known post-publication decay, so the method can be tested for whether it would have rejected signals that later decayed. Fits KDD, NeurIPS, or ACM EC/ICAIF.
- **Feasibility: medium-high.** Only small LLM API or local-model calls plus monthly backtests on public OSAP/JKP data are needed. The statistics are the main intellectual load.

**G-AP-4 — Shift-robust uncertainty quantification for deep SDF and transformer pricing models.**
- **Gap:** Uncertainty quantification exists for simple NN return forecasts and sorts, but not as distribution-free, time-adaptive coverage for cross-asset-attention SDF models. Nobody has tested whether uncertainty-aware portfolios stay calibrated through regime breaks.
- **Evidence:** [Liao et al. 2025](https://arxiv.org/abs/2503.00549), [Uncertainty-Adjusted Sorting](https://arxiv.org/abs/2601.00593v1), [When Alpha Breaks](https://arxiv.org/abs/2603.13252), [Conformal Predictive Portfolio Selection](https://arxiv.org/abs/2410.16333), [PMLR v266](https://proceedings.mlr.press/v266/kaya25a.html). Point-forecast norm in [AIPM](https://www.nber.org/system/files/working_papers/w33351/w33351.pdf) and [CAP-T](https://arxiv.org/abs/2611.19783).
- **Why A/A\*:** Adaptive conformal methods for dependent panels, with an economic evaluation, suit ICML/NeurIPS (methodology) or KDD (applied).
- **Feasibility: high.** Wrapping existing models needs no large compute. Public portfolio-level panels suffice for a first version.

**G-AP-5 — Compute-efficient cross-asset attention SDFs: when does complexity pay?**
- **Gap:** Transformer SDFs with cross-asset attention report large gains, but their authors stop for compute reasons. Nobody has systematically studied efficient attention variants or a compute/sample-size "scaling" curve for SDF models.
- **Evidence:**
  - AIPM's own quotes on computational cost and parameter expansion ([NBER w33351](https://www.nber.org/system/files/working_papers/w33351/w33351.pdf)).
  - [Large and Deep Factor Models](https://arxiv.org/abs/2402.06635v2).
  - [Virtue of Complexity (JF 2024)](https://econpapers.repec.org/RePEc:bla:jfinan:v:79:y:2024:i:1:p:459-503) vs. [Virtue of Sparsity in Complexity](https://arxiv.org/pdf/2604.17166).
  - [CAP-T](https://arxiv.org/abs/2611.19783); [Asset Pricing in Transformer](https://arxiv.org/pdf/2505.01575).
- **Why A/A\*:** Scaling-behaviour papers with a clean empirical design are popular at NeurIPS/ICML. The finance angle (complexity vs. sparsity debate) gives novelty.
- **Feasibility: medium.** A monthly US panel (thousands of stocks × hundreds of months × ~150 characteristics) fits on one GPU. Stock-level data likely needs WRDS. Without WRDS, run on thousands of JKP/OSAP characteristic-managed portfolios as the "assets".

**G-AP-6 — Countries as environments: invariant and domain-generalising cross-sectional models.**
- **Gap:** Regime robustness in factor models is pursued with time-regime tricks. The multi-country structure of public global factor data has not been used as natural "environments" for invariant risk minimization, group-DRO or test-time adaptation.
- **Evidence:**
  - "rapid model degradation" ([QuantBench](https://arxiv.org/html/2504.18600v1)).
  - "online learning and meta-learning can be a step forward" ([survey](https://arxiv.org/html/2403.06779v1)).
  - Invariance via time regimes in [Causal-DFM](https://doi.org/10.1145/3770855.3818050) and [RSAP-DFM](https://www.ijcai.org/proceedings/2024/676).
  - International ML predictability in [Machine Learning Goes Global](https://open.icm.edu.pl/handle/123456789/24915) (venue not verified).
  - JKP global data ([NBER w28432](https://nber.org/system/files/working_papers/w28432/w28432.pdf)).
- **Why A/A\*:** A clean transfer of a mainstream ML robustness idea to a setting with real, labelled environments. Fits KDD/ECML-PKDD/ICDM. Out-of-country generalisation is an economically meaningful test.
- **Feasibility: high**, if country-level factor or portfolio returns are used (free). It is medium if stock-level international characteristics are needed (WRDS).

**G-AP-7 — Labelling learned SDF and latent factors with the factor zoo: concept-bottleneck and dictionary-learning interpretability.**
- **Gap:** Deep factor/SDF models remain black boxes. The roughly 200 documented anomalies could serve as a concept dictionary to decompose and label latent factors and attention heads, but nobody has used them that way.
- **Evidence:**
  - "identifying the balance between interpretability and performance" ([survey](https://arxiv.org/html/2403.06779v1)).
  - First bottleneck models: [Consensus-Bottleneck](https://doi.org/10.2139/ssrn.5165817), [Information Bottleneck](https://arxiv.org/pdf/2507.23218).
  - KAN interpretability: [2408.02694](https://arxiv.org/abs/2408.02694), [2611.41373](https://arxiv.org/pdf/2611.41373).
  - OSAP signal library: [Fed page](https://www.federalreserve.gov/econres/feds/open-source-cross-sectional-asset-pricing.htm).
- **Why A/A\*:** Interpretable ML with a credible ground-truth dictionary is attractive at KDD/CIKM/IJCAI. It also answers economists' "is it just known anomalies?" critique.
- **Feasibility: high.** Small models; public OSAP signals and portfolio returns; sparse-coding and probing are cheap.

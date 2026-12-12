# Related work — post-publication-survival-audit

All entries verified with `lit.py verify` on 2026-12-12 (arXiv ids that hit HTTP 429 were verified through their 10.48550 DOI via OpenAlex). Venue from the verify output or the screening notes; otherwise "arXiv preprint".

## A. Closest work (from screening + this deep dive)
1. [Simpler Is Sometimes Better: A Statistical Baseline Beats Neural Models and the Case for Shared-Condition Evaluation](https://doi.org/10.1145/3858063.3858830) (ICAIF, 2026; L. I. Klinger) — audits seeding in 10 papers and runs 10 generic models under shared conditions with 5 seeds; a seed alone flips rankings. — **Closest.** Generic architectures, one common test window, descriptive seed spreads; no publication-date holdout, no published stock-specific models, no formal ordering inference.
2. [Published Return Predictors from Machine Learning to Large Language Models](https://arxiv.org/abs/2605.23905) (arXiv preprint, 2026; S. Meng, X. Chen; OpenAlex lists an earlier version titled "AI-Driven Alpha Decay: Algorithmic Homogenization, Reflexive Signal Erosion, and the Paradox of Intelligent Markets") — McLean–Pontiff update for ~210 anomaly predictors through 2024. — The finance template; the unit is the anomaly signal, not the ML model.
3. [Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?](https://arxiv.org/abs/2505.07078) (KDD 2026 D&B per screening; W. W. Li, H. Kim, M. Cucuringu, T. Ma) — FINSABER: LLM strategies re-tested over longer, broader windows; advantages fade. — Same spirit, but LLM strategies, no publication-date split, no seeds × HPO decomposition.
4. [QuantBench: Benchmarking AI Methods for Quantitative Investment from a Full Pipeline Perspective](https://arxiv.org/abs/2504.18600) (arXiv preprint, 2025; S. Wang et al.) — full-pipeline benchmark; documents seed variance and alpha decay. — Fixed in-period windows, no formal set inference.
5. [Sequential model confidence sets](https://arxiv.org/abs/2404.18678) (arXiv preprint, 2024; S. Arnold, G. Gavrilopoulos, B. Schulz, J. F. Ziegel) — anytime-valid MCS. — Core inference tool; not applied to finance-model zoos.

## B. Post-publication decay and replication in finance
6. [Does Academic Research Destroy Stock Return Predictability?](https://doi.org/10.1111/jofi.12365) (Journal of Finance, 2016; R. D. McLean, J. Pontiff) — in-sample / out-of-sample / post-publication decomposition for anomalies. — The three-period design transferred here to ML models.
7. [Is There a Replication Crisis in Finance?](https://doi.org/10.1111/jofi.13249) (Journal of Finance, 2023; T. I. Jensen, B. Kelly, L. H. Pedersen) — Bayesian replication of factors across markets. — Framing for "what survives"; factors, not ML models.
8. [Open Source Cross-Sectional Asset Pricing](https://doi.org/10.1561/104.00000112) (Critical Finance Review, 2022; A. Y. Chen, T. Zimmermann) — open replication of ~200 predictors. — Reference data/practice for open replication.
9. […and the Cross-Section of Expected Returns](https://doi.org/10.1093/rfs/hhv059) (Review of Financial Studies, 2015; C. R. Harvey, Y. Liu, H. Zhu) — multiple-testing hurdles for factors. — Motivates multiplicity control over orderings.
10. [Does Peer-Reviewed Research Help Predict Stock Returns?](https://arxiv.org/abs/2212.10317) (arXiv preprint, 2022; A. Y. Chen, A. Lopez-Lira, T. Zimmermann) — compares published predictors with data-mined ones out-of-sample. — Framing for "does publication add information"; signals, not models.
11. [Why and how systematic strategies decay](https://arxiv.org/abs/2105.01380) (arXiv preprint, 2021; A. Falck, A. Rej, D. Thesmar) — determinants of post-publication strategy decay. — Mechanism ideas (crowding, complexity) for the decay analysis.

## C. The audited models and the platform
12. [Qlib: An AI-oriented Quantitative Investment Platform](https://arxiv.org/abs/2009.11189) (arXiv preprint, 2020; X. Yang, W. Liu, D. Zhou, J. Bian, T.-Y. Liu) — platform and model zoo; the de facto CS-venue benchmark. — Experimental substrate.
13. [HIST: A Graph-based Framework for Stock Trend Forecasting via Mining Concept-Oriented Shared Information](https://arxiv.org/abs/2110.13716) (arXiv preprint, 2021; W. Xu et al.) — audited model (release 2021-10-26).
14. [Learning Multiple Stock Trading Patterns with Temporal Routing Adaptor and Optimal Transport](https://arxiv.org/abs/2106.12950) (KDD 2021; H. Lin, D. Zhou, W. Liu, J. Bian) — TRA; audited model.
15. [DoubleAdapt: A Meta-learning Approach to Incremental Learning for Stock Trend Forecasting](https://arxiv.org/abs/2306.09862) (KDD 2023; L. Zhao, S. Kong, Y. Shen) — adaptive model; tests whether adaptation reduces decay.
16. [MASTER: Market-Guided Stock Transformer for Stock Price Forecasting](https://arxiv.org/abs/2312.15235) (AAAI 2024; T. Li et al.) — latest audited model (shortest post-publication window).
17. [FactorVAE: A Probabilistic Dynamic Factor Model Based on Variational Autoencoder for Predicting Cross-Sectional Stock Returns](https://doi.org/10.1609/aaai.v36i4.20369) (AAAI 2022; Y. Duan, L. Wang, Q. Zhang, J. Li) — audited model.
18. [DDG-DA: Data Distribution Generation for Predictable Concept Drift Adaptation](https://arxiv.org/abs/2201.04038) (AAAI 2022; W. Li, X. Yang, W. Liu, Y. Xia, J. Bian) — drift-adaptation model; audited.
19. [AdaRNN: Adaptive Learning and Forecasting of Time Series](https://arxiv.org/abs/2108.04443) (CIKM 2021; Y. Du et al.) — in Qlib zoo; audited.
20. [DoubleEnsemble: A New Ensemble Method Based on Sample Reweighting and Feature Selection for Financial Data Analysis](https://arxiv.org/abs/2010.01265) (ICDM 2020; C. Zhang et al.) — oldest treated model (longest post-publication window).
21. [Temporal Relational Ranking for Stock Prediction](https://arxiv.org/abs/1809.09441) (ACM TOIS, 2019; F. Feng et al.) — RSR; pre-period reference / optional control.

## D. Re-evaluation and benchmark critiques (ML and finance)
22. [Do ImageNet Classifiers Generalize to ImageNet?](https://arxiv.org/abs/1902.10811) (arXiv preprint, 2019; B. Recht et al.) — fresh test set for published models. — Non-finance analogue; we get the fresh set from time.
23. [Are we really making much progress? A worrying analysis of recent neural recommendation approaches](https://arxiv.org/abs/1907.06902) (RecSys 2019; M. Ferrari Dacrema, P. Cremonesi, D. Jannach) — reproducibility audit of published recommenders. — Genre template.
24. [Accounting for Variance in Machine Learning Benchmarks](https://arxiv.org/abs/2103.03098) (arXiv preprint, 2021; X. Bouthillier et al.) — seed/HPO/data-split variance in benchmarks. — Basis for the variance decomposition.
25. [The Leaderboard Illusion](https://arxiv.org/abs/2504.20879) (arXiv preprint, 2025; S. Singh et al.) — selective reporting distorts leaderboards. — Selection mechanism analogous to P2 decay.
26. [LOB-Based Deep Learning Models for Stock Price Trend Prediction: A Benchmark Study](https://arxiv.org/abs/2308.01915) (Artificial Intelligence Review, 2024; M. Prata et al.) — LOBCAST re-implements 15 LOB models; results do not generalise. — Re-evaluation in microstructure; no post-publication split.
27. [A Controlled Comparison of Deep Learning Architectures for Multi-Horizon Financial Forecasting: Evidence from 918 Experiments](https://arxiv.org/abs/2603.16886) (arXiv preprint, 2026; N. A. Saidd) — generic architectures with seeds and rank tests. — Generic, not published stock models.
28. [Centering Drives Normalization Gains: Price-Offset Nuisances in Cross-Sectional Return Prediction](https://arxiv.org/abs/2609.07122) (arXiv preprint, 2026; M. Chen, Q. Liu, Y. Lo, Y. Liu) — CSI300, matched seeds, block bootstrap, Holm/TOST. — Statistical rigour on CSI300 but one nuisance, not published orderings.
29. [How do standard time series forecasting benchmarks translate to finance? A broad study of risk adjusted performance](https://arxiv.org/abs/2603.01820) (Journal of Forecasting, accepted; arXiv 2026; A. Saly-Kaufmann, K. Wood, J.-P. Calliess, S. Zohren) — 16 architectures on futures; many lose to AR(1). — Generic TSF models, futures, no publication split.
30. [Rethinking Evaluation in the Era of Time Series Foundation Models: (Un)known Information Leakage Challenges](https://arxiv.org/abs/2510.13654) (arXiv preprint, 2025; M. Meyer et al.) — calls for newly sourced test data. — Supports the post-cutoff design.
31. [Do Time-Series Foundation Models Forecast Index-Futures Returns? A Preregistered Evaluation](https://arxiv.org/abs/2611.12141) (arXiv preprint, 2026; R. Upadhyay) — preregistered TSFM evaluation. — Preregistration practice we adopt.

## E. Prospective / live evaluation
32. [ForecastBench: A Dynamic Benchmark of AI Forecasting Capabilities](https://arxiv.org/abs/2409.19839) (ICLR 2025 per screening; E. Karger et al.) — continuously refreshed forecasting questions. — Living-benchmark design for the leaderboard extension.
33. [LiveTradeBench: Seeking Real-World Alpha with Large Language Models](https://arxiv.org/abs/2511.03628) (arXiv preprint, 2025; H. Yu, F. Li, J. You) — live LLM trading evaluation. — Prospective but LLM agents, not published DL predictors.
34. [Sealed Before the Open: A Verifiable Standard for Measuring AI Forecasts of Financial Markets](https://doi.org/10.2139/ssrn.7653679) (SSRN, 2026; V. Chernets) — sealed prospective protocol (title/metadata only; abstract not read). — Prospective protocol, not a retrospective audit.

## F. Inference tools
35. [The Model Confidence Set](https://doi.org/10.3982/ECTA5771) (Econometrica, 2011; P. R. Hansen, A. Lunde, J. M. Nason) — fixed-sample MCS. — Robustness check.
36. [Large-scale model comparison with fast model confidence sets](https://doi.org/10.1016/j.jeconom.2025.106123) (Journal of Econometrics, 2026; S. Barde) — scalable MCS. — Needed for 12 models × configs.
37. [Comparing Sequential Forecasters](https://arxiv.org/abs/2110.00115) (Operations Research; arXiv 2021; Y. J. Choe, A. Ramdas) — anytime-valid confidence sequences for forecast-score differences. — Pairwise ordering e-processes.
38. [Valid sequential inference on probability forecast performance](https://arxiv.org/abs/2103.08402) (arXiv preprint, 2021; A. Henzi, J. F. Ziegel) — e-values for forecast comparison. — Alternative pairwise test.
39. [Game-theoretic statistics and safe anytime-valid inference](https://arxiv.org/abs/2210.01948) (arXiv preprint, 2022; A. Ramdas, P. Grünwald, V. Vovk, G. Shafer) — review of e-values/testing by betting. — Background.
40. [Rank Confidence Sequences: Anytime-valid Leaderboards](https://arxiv.org/abs/2609.32211) (arXiv preprint, 2026; H. Khosravi, X. Huo) — anytime-valid rank sets via pairwise betting e-processes + closed testing. — Directly usable for the living leaderboard; generic, no finance. Method threat only if they add a finance application.
41. [Anytime-Valid Model Evaluation with Selective Queries: Top-K Identification and Target Qualification](https://arxiv.org/abs/2611.37108) (arXiv preprint, 2026; Q. Kuang, Y. Xia) — anytime-valid top-K identification. — Alternative leaderboard tool.
42. [Comparative e-backtesting](https://arxiv.org/abs/2511.05840) (arXiv preprint, 2025; Z. Jiao, Q. Wang, Y. Zhao) — e-values for comparing risk forecasts. — Finance-side e-value comparison precedent.
43. [Difference-in-Differences with multiple time periods](https://doi.org/10.1016/j.jeconom.2020.12.001) (Journal of Econometrics, 2021; B. Callaway, P. H. C. Sant'Anna) — staggered DiD. — Decay estimator.

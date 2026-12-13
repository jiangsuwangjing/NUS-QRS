# Resources — Do Published Stock-Prediction Models Survive Their Own Test Window? A Post-Selection Audit of the Qlib/CS-Venue Model Zoo

*Direction 03 of 10. A self-contained resource pack for whoever carries out this direction. Generated 2026-12-13 from
every file written for this idea in Phases 1–7 (landscape, screening, deep dive, review, verification).*

**Pitch.** Re-run 6–8 published deep stock-prediction models on A-share data from after each paper's own test window ended (now 3–6 years of data no author could tune on). Split the gap between the published number and today's performance into a *reproduction gap* (vendor and protocol) and a *post-selection decay*, both measured against an equally tuned LightGBM. Then test, with power stated up front, which published "A beats B" claims still hold.

**Start here:** [proposal.md](proposal.md) (plan, method, evaluation, timeline) → [review.md](review.md) (what a hostile
reviewer attacked and how the plan changed) → [related_work.md](related_work.md) (annotated closest work) →
[novelty_check.md](novelty_check.md) (search logs you can re-run, Phase 7 citation audit) → [references.bib](references.bib).

Contents: 1. Reading list · 2. Closest prior work · 3. Datasets · 4. Code repositories · 5. Venues and deadlines ·
6. All papers cited in this direction (56) · 7. More papers found while screening this idea (3) · 8. Wider
context · 9. Tools for keeping the literature current · 10. Open checks before starting

## 1. Reading list and skills (in reading order)

Skills: Qlib engineering; HAC/block-bootstrap testing; power analysis; randomization inference.
1. McLean & Pontiff, "Does Academic Research Destroy Stock Return Predictability?" (JF 2016).
2. Azevedo, Hoegner & Velikov, "The Expected Returns on Machine-Learning Strategies" (SSRN 4702406), the closest finance analogue.
3. Qlib (arXiv 2009.11189) + the benchmarks README; MASTER repo data notice.
4. HIST (2110.13716), TRA (2106.12950), DoubleAdapt (2306.09862), MASTER (2312.15235).
5. Bouthillier et al., "Accounting for Variance in Machine Learning Benchmarks" (2103.03098).
6. Hansen, Lunde & Nason, "The Model Confidence Set" (Econometrica 2011).
7. Klinger (ICAIF 2026), Meng & Chen (2605.23905), FinTSB (2502.18834).
8. Follow-up only: Choe & Ramdas (2110.00115); Arnold et al. (2404.18678); Khosravi & Huo (2609.32211).

## 2. Closest prior work (novelty delta)

These are the papers a reviewer will compare you against. Re-check them for new versions before submitting.

| | Unit audited | Holdout defined by | Reproduction gap separated | Claim vs architecture audit | Powered inference (MDE) |
|---|---|---|---|---|---|
| McLean & Pontiff (JF 2016); Meng & Chen (2605.23905) | anomaly signals | signal publication | n/a | n/a | t-tests |
| Azevedo, Hoegner & Velikov (SSRN 4702406) | finance ML strategies | publication of *input* anomalies | no | no | not stated [abstract-level only] |
| Klinger, ICAIF 2026 | generic architectures | none (shared window) | no | no | no |
| FINSABER, KDD 2026; FinTSB (2502.18834); QuantBench (2504.18600) | LLM strategies / unified benchmarks | none or longer window | no | no | no |
| **This work** | **published CS-venue architectures** | **end of each paper's own test window** | **yes** | **yes** | **yes, pre-registered** |

The inference tools are off-the-shelf. The novelty is the audit design and the empirical result (novelty: medium).

## 3. Datasets

Copied from the proposal. "Link checked" notes come from alex's machine (2026-12-12/13); the cloud sandbox could not
open data hosts.

- **A-share daily OHLCV + point-in-time index membership (Qlib bin):** [chenditc/investment_data releases](https://github.com/chenditc/investment_data/releases). Link checked 2026-12-12: OK (tag `2026-12-12`, `qlib_bin.tar.gz` 575,222,051 bytes; manifest `target_trade_date: 2026-12-11`; README documents historical membership intervals). The data are rebuilt daily from Tushare and other sources, so history may be revised. We **pin tag `2026-12-12` and publish its SHA-256**. Scripts are Apache-2.0. Raw-data redistribution is unclear, so only derived prediction panels and code are released. Free. The [Qlib README](https://github.com/microsoft/qlib) (checked: OK) confirms the official CN dataset is disabled.
- **Model code:** [Qlib benchmarks](https://github.com/microsoft/qlib/tree/main/examples/benchmarks), [MASTER](https://github.com/SJTU-DMTai/MASTER) (data notice read 2026-12-13) and [DoubleAdapt](https://github.com/SJTU-DMTai/DoubleAdapt): all OK.
- **Publication dates:** arXiv v1 via `lit.py verify`; proceedings dates via [DBLP](https://dblp.org/) (OK).
- US leg dropped from scope. A clean version would need CRSP **[WRDS]**.

## 4. Code repositories

- https://github.com/SJTU-DMTai/DoubleAdapt — mentioned in proposal.md
- https://github.com/SJTU-DMTai/MASTER — mentioned in proposal.md, related_work.md
- https://github.com/chenditc/investment_data — mentioned in proposal.md
- https://github.com/microsoft/qlib — mentioned in 02_screening/post-publication-survival-audit.md, 02_screening/seed-mcs-reevaluation.md, proposal.md

## 5. Venues and deadlines

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (primary). 2026 edition: deadline 2 Aug 2026, extended to 9 Aug (per CFP mailing-list post found via search); **2027 TBA, expect ~early Aug 2027**.
- **KDD 2028 Datasets & Benchmarks, cycle 1** (secondary, only if the living leaderboard is running at submission): **TBA, expect ~late Jul 2027**.
- **CIKM 2027** (stretch, applied track): CIKM 2026 full-paper deadline was 23 May 2026 (cikm2026.diag.uniroma1.it); **2027 TBA, expect ~late May 2027**.
- KDD 2027 D&B cycle 2 (paper 25 Jan 2027, verified on kdd2027.kdd.org) is **dropped**: Month 1 is calibration, so it cannot be met.

## 6. All papers cited in this direction

Every arXiv id and DOI that appears in this folder. Titles come from the arXiv API and OpenAlex (2026-12-13); all
were checked with `lit.py verify` in Phase 7. "Cited in" names the file(s) to open for the annotation.

| Title | First author | Year | Link | Cited in |
|---|---|---|---|---|
| QuantCrew: Multi-Agent Replication and Claim Verification in Quantitative Finance | Song et al. | 2026 | [arXiv:2612.08834](https://arxiv.org/abs/2612.08834) | novelty_check |
| Anytime-Valid Model Evaluation with Selective Queries: Top-K Identification and Target Qualification | Kuang et al. | 2026 | [arXiv:2611.37108](https://arxiv.org/abs/2611.37108) | novelty_check, references, related_work |
| Do Candlestick Charts Suffice? The Incremental Economic Value of Technical Indicators in Stock Return Prediction | Liu et al. | 2026 | [arXiv:2611.30584](https://arxiv.org/abs/2611.30584) | novelty_check |
| A Methodologically Rigorous Benchmark of Linear Regression,RNN, and LSTM for S&P 500 Forecasting:Identifying Sources of Performance Inflation in Financial DeepLearning | Sitaula et al. | 2026 | [arXiv:2611.27978](https://arxiv.org/abs/2611.27978) | novelty_check |
| LLM Trading Agents Earn Beta, Not Alpha: A Look-Ahead-Free Benchmark | Wang | 2026 | [arXiv:2611.19530](https://arxiv.org/abs/2611.19530) | novelty_check, references |
| Do Time-Series Foundation Models Forecast Index-Futures Returns? A Preregistered Evaluation of Models, Metrics, and Input Representations | Upadhyay | 2026 | [arXiv:2611.12141](https://arxiv.org/abs/2611.12141) | novelty_check, references, related_work |
| Adjustment-Anchor Dependence in Formulaic Alpha Languages: A Certified Grammar and a Re-Anchoring Audit | Tu et al. | 2026 | [arXiv:2611.07751](https://arxiv.org/abs/2611.07751) | novelty_check, references |
| Cross-Bond Panel Learning for Next-Day Price Forecasting of Chinese Convertible Bonds: A Reality Check | Zhong et al. | 2026 | [arXiv:2610.33453](https://arxiv.org/abs/2610.33453) | novelty_check |
| Rank Confidence Sequences:Anytime-valid Leaderboards | Khosravi et al. | 2026 | [arXiv:2609.32211](https://arxiv.org/abs/2609.32211) | novelty_check, proposal, references, related_work |
| Centering Drives Normalization Gains: Price-Offset Nuisances in Cross-Sectional Return Prediction | Chen et al. | 2026 | [arXiv:2609.07122](https://arxiv.org/abs/2609.07122) | novelty_check, references, related_work |
| Published Return Predictors from Machine Learning to Large Language Models | Meng et al. | 2026 | [arXiv:2605.23905](https://arxiv.org/abs/2605.23905) | novelty_check, proposal, references, related_work, review |
| A Controlled Comparison of Deep Learning Architectures for Multi-Horizon Financial Forecasting: Evidence from 918 Experiments | Saidd | 2026 | [arXiv:2603.16886](https://arxiv.org/abs/2603.16886) | novelty_check, references, related_work |
| How do standard time series forecasting benchmarks translate to finance? A broad study of risk adjusted performance | Saly-Kaufmann et al. | 2026 | [arXiv:2603.01820](https://arxiv.org/abs/2603.01820) | novelty_check, references, related_work |
| Short Windows, Unmodelled Costs, Unknown Cutoffs: A Pre-Registered Evidence Audit of 91 LLM Trading Papers | Zhang | 2026 | [doi:10.2139/ssrn.7687481](https://doi.org/10.2139/ssrn.7687481) — SSRN Electronic Journal | novelty_check, references |
| Sealed Before the Open: A Verifiable Standard for Measuring AI Forecasts of Financial Markets | Chernets | 2026 | [doi:10.2139/ssrn.7653679](https://doi.org/10.2139/ssrn.7653679) — SSRN Electronic Journal | novelty_check, references, related_work |
| The Illusion of Accuracy: Machine-Learning and GARCH Forecasts of UK Equity Index Prices | Bhatti et al. | 2026 | [doi:10.21203/rs.3.rs-11480555/v1](https://doi.org/10.21203/rs.3.rs-11480555/v1) — Research Square | novelty_check, references |
| Simpler Is Sometimes Better: A Statistical Baseline Beats Neural Models and the Case for Shared-Condition Evaluation | Klinger | 2026 | [doi:10.1145/3858063.3858830](https://doi.org/10.1145/3858063.3858830) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references, related_work |
| Can LLM-based Financial Investing Strategies Outperform the Market in Long Run? | Li et al. | 2026 | [doi:10.1145/3770854.3785702](https://doi.org/10.1145/3770854.3785702) — ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD) | novelty_check, references |
| Comparative e-backtesting | Jiao et al. | 2025 | [arXiv:2511.05840](https://arxiv.org/abs/2511.05840) | novelty_check, references, related_work |
| LiveTradeBench: Seeking Real-World Alpha with Large Language Models | Yu et al. | 2025 | [arXiv:2511.03628](https://arxiv.org/abs/2511.03628) | novelty_check, references, related_work |
| Rethinking Evaluation in the Era of Time Series Foundation Models: (Un)known Information Leakage Challenges | Meyer et al. | 2025 | [arXiv:2510.13654](https://arxiv.org/abs/2510.13654) | novelty_check, references, related_work |
| Can LLM-based Financial Investing Strategies Outperform the Market in Long Run? | Li et al. | 2025 | [arXiv:2505.07078](https://arxiv.org/abs/2505.07078) | novelty_check, references, related_work |
| The Leaderboard Illusion | Singh et al. | 2025 | [arXiv:2504.20879](https://arxiv.org/abs/2504.20879) | novelty_check, references, related_work |
| QuantBench: Benchmarking AI Methods for Quantitative Investment | Wang et al. | 2025 | [arXiv:2504.18600](https://arxiv.org/abs/2504.18600) | novelty_check, proposal, references, related_work, review |
| FinTSB: A Comprehensive and Practical Benchmark for Financial Time Series Forecasting | Hu et al. | 2025 | [arXiv:2502.18834](https://arxiv.org/abs/2502.18834) | novelty_check, proposal, references, related_work, review |
| Large-scale model comparison with fast model confidence sets | Barde | 2025 | [doi:10.1016/j.jeconom.2025.106123](https://doi.org/10.1016/j.jeconom.2025.106123) — Journal of Econometrics | novelty_check, references, related_work |
| ForecastBench: A Dynamic Benchmark of AI Forecasting Capabilities | Karger et al. | 2024 | [arXiv:2409.19839](https://arxiv.org/abs/2409.19839) | novelty_check, references, related_work |
| Sequential model confidence sets | Arnold et al. | 2024 | [arXiv:2404.18678](https://arxiv.org/abs/2404.18678) | novelty_check, proposal, references, related_work |
| The Expected Returns on Machine-Learning Strategies | Azevedo et al. | 2024 | [doi:10.2139/ssrn.4702406](https://doi.org/10.2139/ssrn.4702406) — SSRN Electronic Journal | novelty_check, references, related_work, review |
| MASTER: Market-Guided Stock Transformer for Stock Price Forecasting | Li et al. | 2023 | [arXiv:2312.15235](https://arxiv.org/abs/2312.15235) | novelty_check, proposal, references, related_work |
| LOB-Based Deep Learning Models for Stock Price Trend Prediction: A Benchmark Study | Prata et al. | 2023 | [arXiv:2308.01915](https://arxiv.org/abs/2308.01915) | novelty_check, references, related_work |
| DoubleAdapt: A Meta-learning Approach to Incremental Learning for Stock Trend Forecasting | Zhao et al. | 2023 | [arXiv:2306.09862](https://arxiv.org/abs/2306.09862) | novelty_check, proposal, references, related_work |
| Is There a Replication Crisis in Finance? | Jensen et al. | 2023 | [doi:10.1111/jofi.13249](https://doi.org/10.1111/jofi.13249) — The Journal of Finance | novelty_check, references, related_work |
| Does Peer-Reviewed Research Help Predict Stock Returns? | Chen et al. | 2022 | [arXiv:2212.10317](https://arxiv.org/abs/2212.10317) | novelty_check, references, related_work |
| Game-theoretic statistics and safe anytime-valid inference | Ramdas et al. | 2022 | [arXiv:2210.01948](https://arxiv.org/abs/2210.01948) | novelty_check, references, related_work |
| DDG-DA: Data Distribution Generation for Predictable Concept Drift Adaptation | Li et al. | 2022 | [arXiv:2201.04038](https://arxiv.org/abs/2201.04038) | novelty_check, references, related_work |
| FactorVAE: A Probabilistic Dynamic Factor Model Based on Variational Autoencoder for Predicting Cross-Sectional Stock Returns | Duan et al. | 2022 | [doi:10.1609/aaai.v36i4.20369](https://doi.org/10.1609/aaai.v36i4.20369) — Proceedings of the AAAI Conference on Artificial Intelligence | novelty_check, references, related_work |
| HIST: A Graph-based Framework for Stock Trend Forecasting via Mining Concept-Oriented Shared Information | Xu et al. | 2021 | [arXiv:2110.13716](https://arxiv.org/abs/2110.13716) | novelty_check, proposal, references, related_work |
| Comparing Sequential Forecasters | Choe et al. | 2021 | [arXiv:2110.00115](https://arxiv.org/abs/2110.00115) | novelty_check, proposal, references, related_work |
| AdaRNN: Adaptive Learning and Forecasting of Time Series | Du et al. | 2021 | [arXiv:2108.04443](https://arxiv.org/abs/2108.04443) | novelty_check, references, related_work |
| Learning Multiple Stock Trading Patterns with Temporal Routing Adaptor and Optimal Transport | Lin et al. | 2021 | [arXiv:2106.12950](https://arxiv.org/abs/2106.12950) | novelty_check, proposal, references, related_work |
| Why and how systematic strategies decay | Falck et al. | 2021 | [arXiv:2105.01380](https://arxiv.org/abs/2105.01380) | novelty_check, references, related_work |
| Valid sequential inference on probability forecast performance | Henzi et al. | 2021 | [arXiv:2103.08402](https://arxiv.org/abs/2103.08402) | novelty_check, references, related_work |
| Accounting for Variance in Machine Learning Benchmarks | Bouthillier et al. | 2021 | [arXiv:2103.03098](https://arxiv.org/abs/2103.03098) | novelty_check, proposal, references, related_work |
| Open Source Cross-Sectional Asset Pricing | Chen et al. | 2021 | [doi:10.1561/104.00000112](https://doi.org/10.1561/104.00000112) — Critical Finance Review | novelty_check, references, related_work |
| DoubleEnsemble: A New Ensemble Method Based on Sample Reweighting and Feature Selection for Financial Data Analysis | Zhang et al. | 2020 | [arXiv:2010.01265](https://arxiv.org/abs/2010.01265) | novelty_check, references, related_work |
| Qlib: An AI-oriented Quantitative Investment Platform | Yang et al. | 2020 | [arXiv:2009.11189](https://arxiv.org/abs/2009.11189) | novelty_check, proposal, references, related_work |
| Difference-in-Differences with multiple time periods | Callaway et al. | 2020 | [doi:10.1016/j.jeconom.2020.12.001](https://doi.org/10.1016/j.jeconom.2020.12.001) — Journal of Econometrics | novelty_check, references, related_work |
| Are We Really Making Much Progress? A Worrying Analysis of Recent Neural Recommendation Approaches | Dacrema et al. | 2019 | [arXiv:1907.06902](https://arxiv.org/abs/1907.06902) | novelty_check, references, related_work |
| Do ImageNet Classifiers Generalize to ImageNet? | Recht et al. | 2019 | [arXiv:1902.10811](https://arxiv.org/abs/1902.10811) | novelty_check, references, related_work |
| Temporal Relational Ranking for Stock Prediction | Feng et al. | 2018 | [arXiv:1809.09441](https://arxiv.org/abs/1809.09441) | novelty_check, references, related_work |
| Does Academic Research Destroy Stock Return Predictability? | McLean et al. | 2016 | [doi:10.1111/jofi.12365](https://doi.org/10.1111/jofi.12365) — The Journal of Finance | novelty_check, references, related_work |
| … and the Cross-Section of Expected Returns | Harvey et al. | 2015 | [doi:10.1093/rfs/hhv059](https://doi.org/10.1093/rfs/hhv059) — Review of Financial Studies | novelty_check, references, related_work |
| The Model Confidence Set | Hansen et al. | 2011 | [doi:10.3982/ecta5771](https://doi.org/10.3982/ecta5771) — Econometrica | novelty_check, references, related_work |
| Automatic Block-Length Selection for the Dependent Bootstrap | Politis et al. | 2004 | [doi:10.1081/etc-120028836](https://doi.org/10.1081/etc-120028836) — Econometric Reviews | novelty_check, references, related_work |
| A Simple, Positive Semi-Definite, Heteroskedasticity and Autocorrelation Consistent Covariance Matrix | Newey et al. | 1987 | [doi:10.2307/1913610](https://doi.org/10.2307/1913610) — Econometrica | novelty_check, references, related_work |

## 7. More papers found while screening this idea

Papers that appear in the screening notes for this idea ([seed-mcs-reevaluation](../../02_screening/seed-mcs-reevaluation.md), [post-publication-survival-audit](../../02_screening/post-publication-survival-audit.md)) but not in the final folder. They include the
papers that killed earlier versions of the idea, and adjacent work. Use them for related-work sections and for
avoiding ideas that are already taken.

| Title | First author | Year | Link | Screening note |
|---|---|---|---|---|
| A Statistical-Finance Benchmark for Same-Day Directional Stock Prediction: Walk-Forward Evidence from SPY | Chen | 2026 | [arXiv:2608.26106](https://arxiv.org/abs/2608.26106) | seed-mcs-reevaluation |
| FinBench: A Benchmarking Framework for Stock Market Prediction and Portfolio Allocation | Pederzoli et al. | 2026 | [doi:10.1145/3770855.3817595](https://doi.org/10.1145/3770855.3817595) — ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD) | seed-mcs-reevaluation |
| Lob-based deep learning models for stock price trend prediction: a benchmark study | Prata et al. | 2024 | [doi:10.1007/s10462-024-10715-4](https://doi.org/10.1007/s10462-024-10715-4) — Artificial Intelligence Review | seed-mcs-reevaluation |

## 8. Wider context

- Area landscapes (state of the art 2023–26, open problems quoted from papers, weaknesses, public data, gaps): [stats_methods](../../00_landscape/stats_methods.md), [asset_pricing](../../00_landscape/asset_pricing.md), [ts_forecasting](../../00_landscape/ts_forecasting.md).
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

Confirm the pinned Qlib/community A-share data covers 2025–26; confirm each model's released code still runs.

# generator-memorization — Novelty screening

**Idea:** Tests for data copying and memorisation in financial time-series generators (diffusion, GAN, and sampling from time-series foundation models (TSFMs)), showing that copying inflates "train-on-synthetic" (TSTR) backtests. (Gap GM-G1, which is G-GS-2 in `00_landscape/generative_simulation.md`.)
*Clarification:* copying the training window only inflates out-of-sample utility when the generator's training data overlaps the evaluation window, or when a TSFM's pretraining corpus contains the test period. So the idea is really about a **look-ahead channel through the generator**, not about privacy.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(memorization OR memorisation OR "data copying" OR "membership inference") AND (financial OR market OR returns) AND (synthetic OR generative OR diffusion OR GAN)` | 72 | 2606.05138 (motivation only); MemGuard-Alpha 2603.26797 (LLM forecasting, not generators) |
| 2 | arXiv API (sort=submittedDate) | `(memorization OR "data copying" OR "nearest neighbor" OR privacy) AND "time series" AND (diffusion OR generative) AND synthetic` | 82 | 2608.10891 (DCR/NNDR + TSTR, non-finance); 2602.10631 (clinical); 2512.21798 (finance generators, no copy test in abstract) |
| 3 | OpenAlex (from 2023) | `memorization data copying synthetic financial time series generator` | 575 | 2606.05138; tabular memorisation (AIES 2026, TMLR 2505.22322). None finance time series |
| 4 | arXiv API | `("synthetic data" OR "generated paths" OR "market generator") AND (backtest OR "train on synthetic" OR TSTR) AND (overfitting OR leakage OR memorization OR "look-ahead")` | 26 | 0 |
| 5 | arXiv API | `("time series foundation model" OR Chronos OR TimesFM OR Moirai) AND (memorization OR contamination OR leakage) AND (financial OR stock)` | 1 | 0 |
| 6 | OpenAlex (from 2025-06-01) | `membership inference attack time series generative model privacy` | 2579 | TimeGAN MIA (ICASSP 2026, 10.1109/icassp55912.2026.11464964); LBRM 2603.24213 |
| 7 | WebSearch (general) | `memorization synthetic financial time series generator diffusion GAN copying training data returns` | 10 | 2605.27113 (mentions memorising only as mode collapse); 2501.03993; 2601.12990 |
| 8 | WebSearch-OpenReview | `site:openreview.net memorization time series diffusion generative model data copying` | 10 | Generic diffusion memorisation (2310.02664, 2501.15785, 2407.21720); none time series in finance |
| 9 | arXiv API (sort=submittedDate) | `(cat:q-fin.* OR financial) AND (memorization OR "data copying" OR privacy OR "nearest neighbour") AND (generator OR "synthetic time series" OR "generative model")` | 287 | 0 (fraud/tabular/transcript privacy only) |
| 10 | WebSearch-SSRN | `site:papers.ssrn.com synthetic financial data generative model memorization overfitting backtest train on synthetic` | 10 | **2512.21791** (NN-distance test + membership inference attack (MIA) on S&P 500 generators); 2501.03993 |
| 11 | arXiv API (sort=submittedDate) | `("foundation model" AND "time series") AND ("data leakage" OR contamination OR memorization OR "pretraining overlap" OR "look-ahead")` | 30 | **TSFMAudit 2605.26161**, **2611.35071**, **2609.20554**, 2510.13654, 2607.02623 |
| 12 | OpenAlex (from 2025-06-01) | `time series foundation model memorization pretraining data leakage financial forecasting` | 327 | 2611.35071, 2510.13654, 2609.20554 (SSRN version) |
| 13 | arXiv API | `("synthetic data" OR "data augmentation" OR generative) AND (trading OR portfolio OR "stock prediction") AND ("temporal leakage" OR "information leakage" OR "data leakage" OR "look-ahead bias")` | 55 | 0 for generators (LLM leakage only: 2510.07920, 2608.27734) |
| 14 | OpenAlex (from 2023) | `generative data augmentation stock prediction leakage generator trained on test period inflated performance` | 21 | 0 |

## Citation traversal
- **Mueller et al. 2606.05138** (closest on motivation)
  - *Backward refs (72):* StyleGAN-ADA limited-data memorisation (NeurIPS 2020), TimeGAN, SigWGAN, PCF-GAN, Diffusion-TS. None measures copying on financial data.
  - *Forward cites (3):* an ICAIF '26 implied-volatility latent-diffusion paper and a robust-control paper. Nothing closer.
- **Beyond Visual Realism 2601.12990** (the fidelity-vs-utility failure case)
  - *Forward cites (6):* "When Synthetic Markets Look Real but Aren't: Cross-asset tail dependence as a realism diagnostic" (ICAIF 2026, 10.1145/3858063.3858873) is a fidelity diagnostic, not a copying test. Nothing closer on memorisation.
- *Extra check, full text of 2512.21791:* it has a section "5.6 Privacy leakage evaluation" with a nearest-neighbour distance test and an MIA on TimeGAN, VAE and ARIMA–GARCH for S&P 500 returns. It does **not** link copying to downstream utility inflation.

## Closest prior work
- [Synthetic Financial Data Generation for Enhanced Financial Modelling](https://arxiv.org/abs/2512.21791) (arXiv preprint, 2025; Hounwanou, Gaba, Ntakirutimana)
  - *What it does:* evaluates TimeGAN, VAE and ARIMA–GARCH on S&P 500 returns for fidelity, downstream utility, and privacy leakage (nearest-neighbour distance test and MIA).
  - *Difference:* privacy is a side metric on one index. There is no diffusion model or TSFM, no train/test-overlap design, and no causal link from copying to inflated TSTR or backtest results.
- [Generating Financial Time Series by Matching Random Convolutional Features](https://arxiv.org/abs/2606.05138) (arXiv preprint, 2026; Mueller, Zozoulenko, Wood, Cass, Gonon)
  - *What it does:* a non-adversarial generator, motivated by the claim that a discriminator "can memorize the training samples" when only one path exists.
  - *Difference:* it asserts the memorisation risk but never measures it.
- [Uncovering Privacy Risks in TimeGAN: Novel and Effective Membership Inference Attacks](https://doi.org/10.1109/icassp55912.2026.11464964) (ICASSP 2026; Zhang et al.)
  - *What it does:* membership inference attacks tailored to TimeGAN.
  - *Difference:* generic time series and the privacy framing only. No finance and no utility inflation.
- [TSFMAudit: Data Contamination Auditing in Forecasting Time Series Foundation Models](https://arxiv.org/abs/2605.26161) (arXiv preprint, 2026; Li et al.)
  - *What it does:* audits whether benchmark series are contained in TSFM pretraining data.
  - *Difference:* it covers forecasting, not sampling-based generation, and is not finance-specific.
  - *Related:* [2611.35071](https://arxiv.org/abs/2611.35071) quantifies how much contamination helps TSFMs, and [2609.20554](https://arxiv.org/abs/2609.20554) studies look-ahead bias of pretrained models in return forecasting. Together these largely cover the TSFM part of the idea.
- [Benchmarking Time Series Generation Methods for Privacy-Preserving Forecasting](https://arxiv.org/abs/2608.10891) (arXiv preprint, 2026; Amorim et al.)
  - *What it does:* measures the trade-off between TSTR forecasting utility and DCR/NNDR privacy across generators.
  - *Difference:* it uses M3, Tourism and M1 data rather than markets, and it treats copying as a privacy cost, not as a source of inflated utility.

## Delta statement
None of these papers shows *causally* that window-level copying by financial generators (GAN, diffusion, TSFM sampling) inflates TSTR or backtest metrics when generator training overlaps the evaluation period. None gives a copying-adjusted utility protocol for market generators.

## Verdict: INCREMENTAL
- **Already done:**
  - Membership and nearest-neighbour tests have been run on financial generators, though only as a side metric (2512.21791).
  - TSFM pretraining contamination and its look-ahead effect on financial forecasts are now actively studied (2605.26161, 2611.35071, 2609.20554).
- **Still open:** the link "copying causes inflated decision utility". Novelty is **medium**.
- **Sharper version (could become NOVEL):** *"Re-run a set of published financial-generator pipelines under (a) full-sample and (b) strictly pre-test generator training. Estimate the 'copying premium' in TSTR, VaR and backtest metrics. Show that it is predicted by a window-level memorisation score (NN distance ratio or MIA AUC on held-out future windows). Release a memorisation-aware evaluation protocol."*
  - Queries 13–14 found no paper doing this.
  - Its value depends on showing that published papers actually use overlapping splits. That needs an audit of about 20 papers' protocols, and it is a real risk: if most use clean splits, the premium is about zero and the paper weakens.

## Feasibility
- **Data:** all public.
  - Daily returns from Kenneth French's library (https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html).
  - Crypto klines from Binance public data (https://data.binance.vision).
  - Index or ETF prices via yfinance.
  - These links were not checked from this sandbox (the host is blocked by the proxy); all are long-standing public sources.
  - No WRDS needed.
- **Code and models:** open-source generators (TimeGAN, Diffusion-TS, SigWGAN, random-feature matching) and TSFMs (Chronos/TimesFM). One consumer GPU is enough at daily frequency.
- **Effort:** about 4–5 person-months, including the protocol audit of published papers.
- **Skills gap:** membership-inference methodology (shadow models, calibrated AUC) and careful experimental design. Both are learnable.
- **Feasibility score: 4/5.**

## Venue fit
- **ICAIF:** natural fit as an evaluation and pitfalls paper.
- **KDD Applied Data Science or CIKM:** if framed as an evaluation protocol plus a reproducibility audit.
- **NeurIPS Datasets & Benchmarks:** if released as a benchmark covering several generator families.
- **Main-track ICML/NeurIPS:** a stretch, unless the copying-premium estimator has theory behind it.
